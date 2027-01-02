# Seznam změn – Steam Idle Automation (aplikace pro PC)

> 🌍 [English](../../CHANGELOG-Python.md) · Čeština

Verze, která tu chybí, neobsahuje žádné změny tohoto programu.

## [4.1.4] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Přidáno – Dema zůstávají venku a mají vlastní zaškrtávátko
- **Aplikace, nástroje a dema zvlášť:** všude, kde se dosud vybíraly společně, má teď každé své zaškrtávátko. Dema jsou od začátku vypnutá, a když je něco zapne, objeví se malá poznámka.
- **Opravdová kontrola:** co je demo, říkají data samotného Steamu, ne název. Dokud jsou dema vypnutá, žádné nedostane herní čas, ať by se spustilo jakkoli. Tituly, které Steam nezařadil, také čekají a vidíš, kolik jich je.
- **Balíčky zdarma:** každý balíček se před přidáním zkontroluje, zda nejde o demo.
- **Testy:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Opraveno – Program už nezamrzá
- **Konec zaseknutí:** od verze 4.0.0 na sebe živý uzel a načítání obrázků her mohly čekat donekonečna. Okno zamrzlo, procesor běžel téměř na 100 % a aplikace pro telefon považovala PC za offline. Teď už nikdo na nikoho nečeká.
- **Vypnuli jste kvůli tomu uzel?** Můžete ho zase zapnout.
- **Testy:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Přidáno – Koupit chybějící karty: dokončit rozdělané sady a vidět, co to udělá s úrovní na Steamu
- **Nejdřív dokončit, co je rozdělané:** seznam teď ukazuje jen to, co chybí k dalšímu odznaku každé sady, takže z 22 karet na sadu zbude hrstka. Výpočet až do zvolené úrovně odznaku je vzdálený jedno klepnutí.
- **Řazení podle vás:** nejméně chybějících karet, nejlevnější, nejhranější nebo podle názvu, teď i v telefonu.
- **Co to přinese:** stránka říká, kolik odznaků a zhruba kolik peněz stojí další úroveň na Steamu a kolik XP dají všechny otevřené sady dohromady. Kompletní sady a karty, které ještě mohou padnout zdarma, se počítají zvlášť.
- **Testy:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Přidáno – Živý uzel na přehledu
- **Jediný pohled ukáže, co běží:** každá běžící hra je světelný bod, který putuje po ocelových drátech, oranžový pro hodiny a modrý pro achievementy. Zelený bod je na cestě, dokud se přidávají balíčky zdarma. Dokud něco běží, pohupuje se v prostoru i samotný uzel; když neběží nic, stojí jako studená ocel a nespotřebuje žádný výpočetní výkon.
- **Novinky jako světlo:** každý nový achievement pošle celým uzlem modrý prstenec světla, každý nový balíček zdarma zelený.
- **Volba je na tobě:** v nastavení pod „Design“ se uzel může hýbat, stát nebo být úplně vypnutý. V malém okně se přesune na dlaždici „Právě běží“, takže seznam nepřijde o žádný řádek.
- **Testy:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Opraveno – Koupit chybějící karty: počítač načte ceny všech sad
- **Všech, nejen prvních deseti:** počítač teď postupně načítá ceny všech vyhovujících sad, ať je telefon otevřený, nebo ne. Ptá se Steamu dost pomalu, takže dlouhý seznam trvá několik hodin. Po restartu pokračuje tam, kde skončil.
- **Stará cena zůstává vidět, s datem:** dříve po šesti hodinách zmizela a byla z ní zase „cena neznámá“. Košík se dál nikdy neplní podle starých cen; počítač se Steamu nejdřív zeptá znovu.
- **Vidíte, jak daleko to je:** počítač i telefon ukazují například „120 z 507“ a říkají, proč nějaká cena ještě chybí.
- **Testy:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Opraveno – Okno zůstává na dosah, i když se monitory vypnou a zapnou
- **Zpátky na svém místě:** když se monitory vypnou nebo zapnou, Windows oknem hází sem a tam. Asi tři sekundy poté, co se vše uklidní, ho program vrátí tam, kde bylo, na stejný monitor.
- **Titulkový pruh zůstává na obrazovce:** některé stránky dělaly okno vyšší než monitor a to rostlo nahoru, dokud na titulkový pruh nikdo nedosáhl. Teď to žádná stránka nedokáže.
- **Podržená klávesa F11 se počítá jednou:** dřív přepínala až 31krát za sekundu mezi celou obrazovkou a oknem a hlavní panel blikal s ní.
- **Testy:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Přidáno – Dvanáct drobností ze starého okna je zpátky
- **Zeptá se, než to zabolí:** „Smazat přihlašovací profil“ se teď nejdřív zeptá. A když mažete katalog Steamu, otázka předem řekne, že nové načtení trvá asi půl hodiny.
- **Ozve se:** když se nastavení nedaří uložit, zpráva zůstane, dokud se to nepovede, a program to zkouší znovu každou minutu. Protokol teď říká, kdy běh přechází do pohotovosti a proč spuštění ještě čeká na ceny nebo doby dohrání.
- **Free Packages:** vypněte „Použít hledání v obchodě Steam“ v části „Typy“ a zpracuje se jen váš vložený seznam ze SteamDB. Pod seznamem vidíte, které řádky jsou právě na obrazovce.
- **Vysvětlivky a klávesa:** nápovědy jsou zpět u tlačítek spuštění, u záloh, v hledání v obchodě a nad ikonou vedle hodin. Klávesa Delete vyřadí hru z playlistu a protokol zase zapisuje víc změn.
- **Testy:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Přidáno – Sami určíte, kolik náhodných balíčků se zkusí po odmítnutí
- **Kolik náhodných balíčků zkusit po odmítnutí:** po odmítnutí rozhoduje 1, 2, 3, 5 nebo 10 náhodných balíčků, nebo tolik, kolik je třeba, než jeden projde. Začíná se na 2. Najdete to v Nastavení › Free Packages.
- **Jeden přepínač místo tří:** „Dokud jeden neprojde“ zkouší dál i během přestávky, se stále delšími odstupy od 1 do 10 minut a vždy s jiným balíčkem. Nahrazuje starou zkoušku během přestávky, její interval a automatické přeskočení po neúspěších.
- **Testy:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Opraveno – Jeden odmítnutý balíček už nezdržuje všechny ostatní balíčky zdarma
- **Fronta se zase hýbe:** když Steam balíček odmítl, program se na důvod zeptal podruhé, skončil na přihlašovací stránce a považoval to za aktivační limit Steamu. Teď platí první odpověď Steamu. Po odmítnutí rozhodnou dva náhodné balíčky: když jeden projde, vyřadí se jen ten odmítnutý; když ne, program si dá přestávku. Každá zkouška losuje jiné.
- **Slova samotného Steamu jsou zpět:** balíček ukazuje, co Steam opravdu řekl. Chybí-li základní produkt, balíček se hned přesune mezi „Přeskočené“, bez přestávky.
- **Testy:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Opraveno – Z celé obrazovky vede viditelná cesta ven a druhý start neotevře druhý program
- **Dveře s klikou:** po F11 tlačítko maximalizace přepínalo jen mezi celou obrazovkou a maximalizovaným oknem. Teď záhlaví ukazuje „Opustit celou obrazovku“. Ven vede i Esc, dvojité kliknutí, tlačítko maximalizace a tažení za záhlaví, zpět na předchozí velikost.
- **Jeden stačí:** když už program běží, další start přinese do popředí jeho okno, místo aby otevřel druhý program, který stejné hry spustí ještě jednou. Pokud se právě zavírá, nový počká. Protokol teď říká, kdo ho spustil a jak se okno mění.
- **Konec zmenšování:** okno zavřené v maximalizovaném stavu přišlo s každým startem asi o 16 pixelů. Teď si velikost drží.
- **Testy:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Změněno – Každý seznam vyplní okno, ať je jakkoli velké
- **Žádné mrtvé místo:** každý velký seznam teď sahá až k dolnímu okraji, v Herní době, Achievementech, Free Packages i na všech ostatních stránkách, při každé velikosti okna. Dosud určovala výšku ostatním nejplnější stránka a pod nimi leželo ladem prázdné pole.
- **Zvětšení zůstává uvnitř:** větší nebo menší mění jen řádky, text a obrázky. Rám seznamu se nehne. Řádky se stále nikdy neuříznou v půlce.
- **O tři možnosti méně:** stejná výška, které seznamy ji sdílejí a pevný počet řádků jsou pryč. Staré hodnoty ve vašem nastavení už nic nedělají.
- **Testy:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Opraveno – Tiché aktualizace nechají zástupce na ploše a nepovedená instalace to přizná
- **Vaše plocha zůstane, jak je:** když instalátor pro Windows běží bez okna, například ze skriptu nebo správce balíčků, aktualizace už nesmaže zástupce na ploše. Nevrátí se ani ten, kterého jste smazali sami. Aktualizace přímo z programu tuto chybu nikdy neměly.
- **Chyba se nazve chybou:** když se instalace nepovede, instalátor pro Windows bez okna teď skončí s chybovým kódem, místo aby hlásil úspěch. Okno instalátoru na Linuxu dělá totéž.

- **Testy:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Přidáno – Kostka písem: jiné písmo každých pár minut, hodin, dní, týdnů nebo měsíců
- **Překvapení podle plánu:** s volbou „Náhodně měnit písmo“ pod „Písma“ si okno vylosuje nové písmo každých 20 minut, každé 3 dny nebo jednou za měsíc, jak chcete. Dokud to nezapnete, je to vypnuté.
- **Vaše pravidla:** zvolte, která písma se účastní (přibalená, oblíbená, ta z tohoto PC, nebo všechna), které druhy a jestli se změní všechno, jen nadpisy, nebo každá část zvlášť. Žádné písmo nepřijde podruhé, dokud se nevystřídají všechna.
- **Vždy cesta zpět:** „Vrátit mé písmo“ v upozornění, v nabídce vedle hodin nebo Ctrl+Shift+F okamžitě vrátí vaše písmo. Tato tlačítka jsou vždy napsaná obvyklým písmem, i kdyby kostka vybrala hieroglyfy.
- **Nepřekáží:** účastní se jen písma, která umějí zapsat váš jazyk, nic se nenačítá z internetu a změna počká, když píšete, posouváte nebo odpovídáte na dotaz. Idlování si ničeho nevšimne.
- **Zkoušet písma na vlastním textu:** pod „Písma“ lze váš zkušební text ukázat v každém řádku seznamu („I v seznamu“), s hotovými ukázkami pro písmena a dvojníky jako 0 a O. Ta nejlepší si označte hvězdičkou.
- **Vlastní stránky:** nastavení teď končí stránkou „Písma“ a pod ní „Jazyky“. Jazyky se stahují i odebírají přímo tam, bez dalšího okna, a nářečí dostanou vlastní seznam.

- **Testy:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Přidáno – Jazyky a písma žijí jen ve svých složkách
- **Vložte soubor a je tu:** vložte soubor jazyka do `languages` nebo písmo do `fonts` a po dalším startu ho můžete zvolit. Smažte ho a je pryč. Nic dalšího se měnit nemusí.
- **Když něco chybí, není to drama:** co je poškozené nebo tu není, se beze slova přeskočí, jen protokol si udělá poznámku. Když chybí zvolený jazyk, mluví program anglicky, jinak jakýmkoli nalezeným jazykem; když chybí písmo, vezme standardní. Spustí se, dokonce i když jsou obě složky prázdné.
- **Každý soubor mluví za sebe:** soubor jazyka sám uvádí svůj název, směr psaní i formát čísel. Centrální seznam je pryč, takže jeden soubor nemůže podrazit nohy ostatním.
- **Vaše vlastní soubory zůstávají:** instalátor, aktualizace ani stahování se jich nedotknou. Pokud jste změnili soubor jazyka z programu, vaše verze se před nahrazením při aktualizaci uchová v datové složce.
- **Rovnou do složky:** „Spravovat jazyky“ má nové tlačítko „otevřít složku“. Jazyky jsou teď podle abecedy, na prvním místě je angličtina.

- **Testy:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Přidáno – Rozšíření prohlížeče: tržní hodnoty na stránkách Steamu
- **Kolik co stojí:** v hledání na trhu a ve vašem inventáři ukazuje malý štítek na každém předmětu, kolik byste za něj dostali po poplatcích a kolik jich máte. Hodnoty pocházejí z toho, co program už ví, takže plná stránka nestojí Steam ani jeden dotaz. „≈“ označuje přibližnou hodnotu ze seznamu celého trhu.
- **Předmět, jehož stránka je otevřená:** cena, kolik dostanete po poplatcích, kolik jich vlastníte, změna za 30 dní a za rok, rozpětí za poslední rok a prodeje za posledních 24 hodin.
- **Váš inventář:** stránka inventáře ukazuje, kolik předmětů máte a kolik vynesou po poplatcích.
- **Odznaky:** na stránce odznaku kliknutí zjistí, kolik stojí chybějící karty pro další a pro nejvyšší úroveň. Další tlačítko otevře s těmito kartami vlastní nákupní stránku Steamu.
- **Jen se dívá:** rozšíření nikdy nic nekupuje, neprodává ani nepotvrzuje, to děláte na Steamu vy. Každou část lze vypnout a zvolíte si, kterou částku štítky ukazují a od které částky se objeví.

- **Testy:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Opraveno – Jazyky zůstanou, odpojené mody se neztratí, programy se spouštějí spolehlivě
- **Poškozený soubor jazyka ustoupí stranou:** program pak vezme další dobrý, místo aby ukazoval mezery. Jedno nepovedené stažení už nezdržuje ostatní, chyba se ohlásí jednou a ne stále dokola a odebrání právě zobrazeného jazyka už neshodí okno.
- **„Programy k vašim hrám“ se nezaseknou:** program, který se nespustí, už nezastaví ostatní a ten, který se právě zavírá, se pro další hru spustí znovu. Vymazaná historie zůstane vymazaná. Na Linuxu se spouštějí i zástupci a jednoduché skripty.
- **Odpojený disk není zmizení:** „Mody z Workshopu“ už nehlásí vaše mody jako ztracené jen proto, že chybí disk. Jeden mod, který se nevejde nebo nejde přečíst, už neukončí kopírování ostatních.
- **„Písma“ nic nezapomenou:** písma s apostrofem v názvu fungují, písmo na odpojeném disku zůstane vybrané a plný disk vás už nepřipraví o seznam stažených písem.
- **Používaný soubor je jen používaný:** když „Hromada hanby“, „Herní deník“, „Stahování Steamu“ nebo historie běhů nemohou na chvíli přečíst svůj soubor, už na jeho místo nedají starší zálohu. Ve Windows okno při ukládání čeká méně často.

- **Testy:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Přidáno – Zvolte si písmo: 60 přibalených, přes 1 800 dalších na vyžádání
- **Každá část s vlastním písmem:** pod „Vzhled“ → „Písma“ zvolíte, čím se píše text, nadpisy, seznamy a kód. Okno se změní hned a jedno kliknutí vrátí obvyklé písmo.
- **Seznam, který zvládne tisíce:** každý název je napsaný vlastním písmem, ještě než ho stáhnete. Hledejte a filtrujte podle druhu, původu a písma (latinka, cyrilice …) a zkuste vlastní větu v libovolné velikosti.
- **Stahujte jen to, co se vám líbí:** s programem přichází 60 rodin písem. Přes 1 800 bezplatných z Google Fonts lze jednotlivě stáhnout tlačítkem „Stáhnout“, vždy zkontrolované a s licencí.
- **Vaše vlastní sbírka:** pod „Vlastní složky“ ukážete programu své složky s písmy. Jen se čtou, nic se v nich nemění ani nekopíruje.
- **Žádné prázdné čtverečky:** co některé písmo neumí, například arabštinu, hindštinu nebo japonštinu, napíše jiné vhodné. Pro 19 písemných soustav jsou přibalená malá písma Noto, kdyby váš systém žádné neměl.

- **Testy:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Opraveno – Poznámky se nikdy nepřepíšou a žádný obchod nepřijde o své hry
- **Vaši poznámku nikdo nepřepíše:** než „Poznámky ke hrám“ uloží, podívají se, co je v souboru teď. Pokud poznámku mezitím změnilo jiné PC nebo váš telefon, program to řekne a váš text zůstane v okně.
- **Zavřeno znamená uloženo:** okno poznámky se zavře, až když je poznámka opravdu uložená. Na chvíli používaný soubor nebo jiný účet Steam vás už nepřipraví o text a ten nikdy neskončí u špatného účtu.
- **Připomínky počítají správně:** režim spánku ani změněné hodiny už herní dobu nepokazí a přepsaná poznámka se ukáže znovu.
- **Jeden poškozený soubor nikoho nezastaví:** když má některý obchod nečitelný soubor, „Hry z jiných obchodů“ přesto ukážou všechno z jeho ostatních souborů a zbytek si nechají z minula. Dosud mohly chybět všechny hry z takového obchodu.
- **Novinka je jen to, co je nové:** obchod přečtený poprvé, jiný způsob porovnání nebo druhé PC se stejnou složkou už nepřinášejí zprávy o hrách, které máte roky.
- **Skryté zůstane skryté:** skrytá hra se už neobjeví v „Hrách z jiných obchodů“, když pochází jen z rodinné knihovny nebo když se vaše knihovna ještě načítá. Hodiny se ukazují s desetinným místem, takže půl hodiny už není „0 h“.

- **Testy:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Opraveno – Cloud Steamu se opravdu kopíruje a počty hráčů vědí, co je obvyklé
- **Kopie se opravdu dělají samy:** kdo každých pár dní otevřel „Uložené hry v cloudu Steamu“, stále odsouval automatické kopírování. A po chybě, zastavení nebo konci programu se teď pokračuje po několika hodinách nebo při dalším startu, ne až za několik dní.
- **Jedna rozbitá stránka nikoho nezastaví:** když Steam nemůže ukázat soubory jedné hry, všechny ostatní se přesto zkopírují. A když Steam svou stránku přestaví, program už netvrdí, že má úplnou kopii.
- **Dva účty, dvě složky:** když stejnou hru vlastní dva účty na jednom PC, dostane každý vlastní složku. Dosud mohl jeden vytlačit uložené hry druhého ze starších verzí.
- **Zvláštní názvy, hluboké složky:** dorazí i soubory s háčky a čárkami nebo mezerami v adrese, stejně jako velmi dlouhé cesty ve Windows.
- **Žádné nekonečné čekání:** síťový disk, který nikdy neodpoví, už nedrží PC zapnuté. A hra, kterou otevřete, zatímco se Steamu ještě ptáme, teď ukáže své soubory místo prázdného seznamu.
- **„Počty hráčů“ se učí, i když se dívají zřídka:** při pohledu každých pět dní nebo méně často se obvyklý počet nikdy nezjistil. Hry bez odpovědi už nezdržují všechny ostatní a hra, která se probudí z nuly, stojí nahoře.
- **Vypnuto znamená vypnuto:** když „Počty hráčů“ vypnete během pohledu, skončí hned. Velké knihovny už při ukládání nezastaví okno a při ukončení se nic neztratí.

- **Testy:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Opraveno – Možnosti spuštění zůstanou celé, hesla skrytá a žádné DLC nechybí
- **Hesla zůstávají na PC:** „Možnosti spuštění“ je teď telefonu skryjí i tehdy, když stojí v jednoduchých uvozovkách, za středníkem nebo uvnitř webové adresy.
- **Přidání doplní jen to, co chybí:** šablona s `-novid -nojoy` už tam `-novid` nedá dvakrát. Proměnné jako `PROTON_LOG=1` zůstávají úplně vpředu, jinak by se hra nespustila.
- **Nic se nesmaže omylem:** když upravíte několik her s různými možnostmi spuštění a na prázdném řádku stisknete OK, zůstanou všechny, jak jsou. Odebrání něčeho už nesahá na hry, které to nikdy neměly.
- **Hned připravené:** možnosti spuštění se otevřou i dřív, než se načte vaše knihovna. Čeho se dotknete přímo ve Steamu, toho si program všimne, i když ještě čeká jiná změna.
- **„DLC vašich her“ na serveru:** bez okna stránka vždy tvrdila, že není spojení se Steamem. Teď vaše DLC ukazuje i tam.
- **Každé DLC se počítá:** hry s více než 500 DLC byly useknuté, Train Simulator jich má skoro 900. A při tisících slev už okno nestojí celé sekundy.
- **Žádný planý poplach:** když změníte zemi obchodu, už se každé DLC nehlásí jako nová sleva. Možnost změněná během pohledu se už nezapomene.

- **Testy:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Opraveno – Idlování se po stahování vždy vrátí a „Zastavit vše“ dosáhne na každý dotaz na Steam
- **Uvolnění místa vždy skončí:** když přestala odpovídat složka Steamu, například vypnutý síťový disk, mohlo idlování zůstat pozastavené navždy. Teď vždy platí nejdelší doba, kterou jste nastavili.
- **„Stahování Steamu“ přehlédne méně:** malá aktualizace, která začala i skončila mezi dvěma pohledy, se teď v seznamu objeví. Hry, které ignorujete, se při zjišťování, jestli má Steam práci, přesto počítají a hodiny posunuté zpět už nezmatou rychlost.
- **Možnosti platí hned:** vypnutí sledování ukončí i uvolňování místa a už nedrží PC vzhůru. Jak dlouho se seznam uchovává, platí okamžitě a „Podívat se teď“ ukáže výsledek, i když je sledování vypnuté.
- **„Zastavit vše“ dosáhne na všechno:** teď zastaví i dotazy pro „Už se neprodává“. Změna jiné možnosti už znovu nespustí dotazy na vaši úroveň na Steamu. Když přepínáte účty nebo jste offline, obchod má klid.
- **„Už se neprodává“ se ptá méně:** když obchod některou hru v odpovědi vynechá, ptáme se na ni znovu nejdřív za hodinu místo každých 30 sekund. Obchod, který zná jen několik vašich her, se už nepovažuje za změněný.
- **Poznámky zůstávají:** když hra na krátkou dobu chybí ve vaší knihovně, den, kdy zmizela z obchodu, se uchová 90 dní.

- **Testy:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Opraveno – „Vitrína trofejí“ se plní i bez režimu achievementů a „Hromada hanby“ zná vaše skutečné tempo
- **„Vitrína trofejí“ už nezůstává prázdná:** znala jen hry, jejichž achievementy předtím spočítal režim achievementů. Teď se ptá na každou hru a na nedávno hrané hry znovu při každém pohledu.
- **I první se počítá:** první achievement ve hře a všechno v právě rozehrané hře se teď objeví mezi nejnovějšími i ve zprávách. Dřív to platilo jen pro hry, které už nějaký měly.
- **Méně planých poplachů:** jediná hra, o které Steam nic neřekne, už nevzbudí dojem, že je váš profil soukromý. Prázdná knihovna už vitrínu nevyprázdní a hra s padesáti achievementy na 0,0 % už neskryje své ostatní.
- **„Zastavit vše“ platí dál:** změna možnosti už dotazy na Steam znovu nespustí. Co se přečetlo před zastavením, se přesto ohlásí.
- **„Hromada hanby“ drží účty od sebe:** když změníte SteamID během čtení seznamu, hodiny jednoho účtu už neskončí v poznámkách druhého.
- **Věrnější tempo:** co jste odehráli na Steam Decku nebo jiném PC, se teď do „Hromady hanby“ počítá. Nově zařazené hry dostanou dobu dohrání hned a čas, který zadáte během čtení seznamu, se už neztratí.

- **Testy:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Opraveno – „Uvolnit místo“ a „Herní deník“ říkají totéž a nic neodejde bez dotazu
- **Všude stejné skutečné hodiny:** „Uvolnit místo“, „Herní deník“ a „Co budu dnes hrát?“ teď odečítají idlování stejně. Hra, která se idlovala od načtení knihovny, měla dřív příliš málo skutečných hodin, nebo vypadala jako právě hraná.
- **Nejdřív hráno, potom idlováno:** Steam si pamatuje jen poslední datum. „Uvolnit místo“ se teď zeptá deníku, kdy jste opravdu hráli, takže se taková hra už nenavrhuje jako nedotčená.
- **Vždy nejdřív dotaz:** oba seznamy nainstalovaných her se teď zeptají, než něco pošlou Steamu, i když existuje záloha. Neúplná záloha uložených her se už za zálohu nepočítá. Steam se potom zeptá ještě sám.
- **„Zastavit vše“ platí dál:** otevřená stránka v telefonu už čtení hned znovu nespustí. Seznam starší než deset minut se při pohledu načte znovu a knihovna, kterou Steam zná pod dvěma názvy, se počítá jednou.
- **Deník** najde váš účet, i když je známý až později, příliš staré relace hned odstraní a naplní se, jakmile je načtená knihovna.
- **Telefony:** telefon, který nesmí vidět některou stránku, už nemůže ani mačkat její tlačítka. To platí pro „Uvolnit místo“, „Herní deník“, uložené hry, screenshoty, úroveň na Steamu, Kontrolu Steamu, ceny a seznam přání.

- **Testy:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Opraveno – Bezpečnější kopie screenshotů a šetrnější Kontrola Steamu
- **Nikdy se nic nenahradí:** kopie se zapíše vedle svého místa, porovná s originálem a teprve potom dostane název. Když tam jiný program ve stejnou chvíli uloží soubor se stejným názvem, zůstanou oba.
- **Jeden špatný obrázek nic nezastaví:** screenshot, který nejde přečíst, nebo hra, jejíž složka odmítá soubory, už nezdrží obrázky ostatních her. Plný disk se teď uvede jako důvod.
- **Složka:** „Zkopírovat chybějící znovu“ se nejdřív ujistí, že je složka dostupná, než něco zapomene. Složka uvnitř vlastní složky Steamu se pozná, i když má jiný název, například přes odkaz.
- **Kontrola Steamu se ptá šetrně:** mezi každými dvěma dotazy je pauza. Když Steam řekne, že je toho moc, má tato adresa 15 minut klid, i když kontrolu spustíte ručně.
- **Druhý pohled** se ptá jen na to, co bylo nejisté, ne znovu na všechno. Dotaz zastavený v půlce se už nepočítá jako „Steam něco změnil“.
- **„Zastavit vše“** nechá Kontrolu Steamu zastavenou, i když hned potom změníte některou její možnost.

- **Testy:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Opraveno – Uložené hry, které zůstanou v bezpečí
- **Zkontrolováno, než se započítá:** každá hotová záloha se před uložením znovu přečte. Prázdná nebo poškozená se už za zálohu nevydává a soubory, které nešlo přečíst, se vyjmenují.
- **Obnova je všechno, nebo nic:** nejdřív se zkontroluje záloha a vaše uložené hry se nahradí, až když jsou připravené všechny soubory. Plný disk vás už nenechá s polovinou uložené hry.
- **Úklid:** právě vytvořená záloha vždy zůstane, neúplné zálohy už nevytlačí úplné a dva účty Steam na jednom PC si zálohy navzájem nevytlačují.
- **Vypínání a stěhování:** PC usne nebo se vypne, až když je právě hraná hra zálohovaná, a dokud se složka záloh stěhuje jinam, nové zálohy počkají.
- **„Zastavit vše“** teď ukončí i ručně spuštěnou zálohu, po hře, u které právě je. Zastavený pohled na vaši úroveň na Steamu už po půl minutě nezačne znovu.
- **Vysněné ceny:** hry rozdávané zdarma se hlásí, přání zadané před první cenou si hodnotu nechá a po změně země se o nabídkách zase dozvíte. Dlouhé seznamy přání dostanou nejnižší cenu pro každou hru.
- **Úroveň na Steamu:** když je na webu Steamu přihlášený jiný účet, jeho karty se už nemíchají s vaší úrovní.

- **Testy:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Opraveno – Zastaveno zůstane zastaveno
- **Hlídač karet:** hry, které jste zastavili ručně nebo přes „Zastavit vše“, teď opravdu odpočívají, dokud nepřijdou další karty. Dřív je hlídač mohl hned spustit znovu.
- **„Zastavit vše“ a ukončení programu** teď ukončí i kontrolu ztracených 100 % a čtení zaplacených cen. Přerušený pohled se později dožene, místo aby se počítal jako hotový, a zpráva o lhůtě pro vrácení se už neztratí.
- **Změna účtu Steam:** zaplacené ceny a zbývající karty jednoho účtu se už neobjeví u druhého a váš stav u přátel se vrátí dřív, než se Steam zavře.
- **Ochrana vrácení peněz:** když Hlídač karet po změně účtu pokračuje, stále nechává na pokoji hry, které můžete vrátit.
- **Poctivá zpráva:** když Hlídač karet některé hry vynechal, už netvrdí, že jsou nasbírané všechny karty.

- **Testy:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Opraveno – Prodej se už nepřeruší
- **Prodej inventáře:** zatímco se vaše věci nabízejí, zůstane PC zapnuté, aktualizace čekají a ukončení se nejdřív zeptá. Před změnou účtu Steam se prodej řádně ukončí.
- **Zbývající čas prodeje:** stojí, když prodej pozastavíte nebo musíte nejdřív potvrdit nabídky. Dřív běžel dál.
- **Skryté hry zůstávají mimo zprávy:** novinky a ztracených 100 % je už nejmenují a čísla na tlačítkách odpovídají seznamům.
- **Achievementy přátel:** přátelé, kteří skrývají své hodiny, se zase čtou úplně, takže se nové achievementy objeví. Prázdná odpověď Steamu se už nepočítá jako „bez achievementů“.
- **Novinky:** starý příspěvek lze vrátit mezi nepřečtené, i při tisících příspěvků.

- **Testy:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Opraveno – Seznam změn zase ukazuje správné texty
- **Po přechodu ze staré 5.x:** okno seznamu změn ukazovalo texty starších verzí, které kdysi měly stejné číslo. Program si teď takových zbytků všimne sám a načte správné texty. Ani automatické aktualizace už nezůstanou vypnuté kvůli zapomenuté poznámce.
- **Poznámka „zobrazeno anglicky“** se teď objeví jen u verzí, kde je něco opravdu anglicky.
- **Nové tlačítko „Smazat a sestavit znovu“** pod seznamem verzí: smaže jen uložené texty seznamu změn a načte je znovu. Nastavení ani herních dob se nedotkne a bez internetu zůstanou staré texty.
- **Testy:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Přidáno – Rozšíření prohlížeče: cena a nejnižší cena na stránkách obchodu
- **Cena a nejnižší cena:** na stránce hry, kterou ještě nemáte, ukazuje rámeček dnešní cenu, nejnižší cenu v historii i s jejím dnem a jak daleko jsou od sebe. Při nejnižší ceně zezelená. Potřebuje k tomu váš vlastní bezplatný klíč IsThereAnyDeal v cenovém nastavení programu.
- **Bez klíče:** rámeček ukazuje nejnižší cenu, kterou viděl sám program, a odkdy ji sleduje. Netvrdí, že to bylo nejméně v historii.
- **Nastavitelné:** vypněte ho v programu nebo v rozšíření, ukazujte ho i u her, které vlastníte, a zvolte, jak blízko nejnižší ceně rámeček zezelená.
- **Měny:** ceny ve zlotých, francích, kanadských dolarech a mnoha dalších se teď poznají správně, místo aby se považovaly za eura nebo americké dolary.
- **Testy:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Opraveno – Plány herní doby se už nezaseknou
- **Bloky s volbou „jak říká playlist“:** když playlist mířil na cenu za hodinu nebo na dohrání hry, blok čekal navěky a nic se nespustilo. Teď běží a nastavení ukazuje odpovídající možnosti.
- **Nový cíl platí pro každou hru:** po zvýšení hodin, přepnutí plánu nebo novém hodu kostkou zůstaly už hotové hry na „Hotovo“. Teď pokračují až k novému cíli.
- **Starší aplikace v telefonu a příkazová řádka:** změna hodin mění jen hodiny. Dřív mohla blok proměnit v jiný druh.
- **Bez okna (server):** plán z telefonu s cenou jako cílem teď hned načte své ceny.
- **Kalkulačka dohánění:** odkazy na Steam, ve kterých je „=“, se přijímají.

- **Testy:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Zabezpečení – Bezpečnostní nálezy prověřeny a mezery uzavřeny
- **Složky (Linux):** relativní cesta v `XDG_CONFIG_HOME` nebo `XDG_DATA_HOME` se teď ignoruje, jak říká standard. Dřív mohly nastavení i klíč skončit v té složce, ze které byl program zrovna spuštěn.
- **Cesty zvenčí:** složky ze systémových proměnných, složka Steamu i knihovna Steamu teď procházejí jednou společnou kontrolou, která přijímá jen úplné cesty. Vaše data zůstávají, kde jsou.
- **Přihlašovací prohlížeč (Linux, macOS):** před přihlášením se zavře jen zapomenutý přihlašovací prohlížeč tohoto programu. Dřív to mohlo zasáhnout i jiný program s podobnou cestou v příkazu.
- **AppImage:** příkazová řádka sama sebe spustí znovu jen ze skutečného souboru `.AppImage`.
- **Zásuvný modul pro Steam Deck:** dvě nahlášené mezery v nástroji pro sestavení jsou uzavřené. Samotný modul se nezměnil.

- **Testy:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Přidáno – Seznamy stejně velké v každém režimu a jen celé řádky
- **Jedna velikost:** seznamy Herní doby, Achievementů a Free Packages mají teď přesně stejnou výšku, takže při přepnutí nic neposkočí. Pokud chcete, platí to pro všechny stránky s velkým seznamem.
- **Zvětšení, které zaklapne:** každý krok ukáže přesně o řádek víc nebo méně a řádky vyplní seznam. Dole už není žádný řádek uříznutý v půlce, ať je okno jakkoli velké.
- **Řádek po řádku:** posouvání se vždy zastaví na celém řádku, teď i po tažení posuvníku. Celý řádek je i na konci seznamu.
- **Nastaveno na jednom místě:** *Nastavení → Vzhled → Velikost seznamů a celé řádky*. Tam také zvolíte pevný počet řádků pro všechny režimy, řádky na krok zvětšení a řádky na zub kolečka.
- **Testy:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Změněno – Lovec příček: příčky a hodiny v jednom seznamu a karty s čísly nahoře
- **Jeden seznam místo dvou:** další příčky i cíle v hodinách jsou v jednom seznamu, seřazeném podle hodin. Každý řádek ukazuje příčku i hodiny vedle sebe. U cíle jako 20 000 h vidíte i to, na kterou příčku vede (≈ = odhad).
- **Čte se to snáz:** každý druhý řádek je podbarvený a řádek pod myší vystupuje. *Nastavení → Lovec příček → Podbarvit seznam příček a cílů* nabízí řádky, sloupce, obojí, nebo nic.
- **Nejdřív přehled:** karty s tituly, celkovou herní dobou, hodnotou účtu a achievementy jsou teď nad Lovcem příček. Lze to vypnout (*Ukazovat karty s čísly nad Lovcem příček*).
- **Lepší odhad:** rychlé nebo pomalé stoupání už nezkresluje příčky těsně pod první stovkou a každý řádek používá tempo uvedené nad seznamem.
- **Testy:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Přidáno – Průvodce nastavením: krok za krokem nejdůležitějšími nastaveními
- **Při prvním startu** položí vždy jednu otázku, v devíti krátkých krocích: jazyk, účet Steam, herní doba, vzhled, telefon, AI, obrázky a co dělá zavření okna. Dobré návrhy jsou už vybrané nebo označené „doporučeno“.
- **Nic není povinné:** „Přeskočit“ ho kdykoli zavře a všechno lze později změnit v nastavení. Kdo už program používá, toho neobtěžuje. Kdykoli ho znovu najdete v nastavení pod „Obecné“.
- **Arabština:** kroužky voleb jsou teď vpravo a jejich text už není useknutý.
- **Testy:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Změněno – Ovládání z telefonu: všechno na jedné přehledné stránce, s jedním QR kódem
- **Tři kroky shora dolů:** zapněte, zvolte, kde chcete telefon používat, a spárujte ho. Vaše spárované telefony jsou hned pod tím. Všechno méně běžné je pod „Pokročilé“.
- **„Jen doma“ nebo „Doma i na cestách“:** Cloudflare už není druhý svět vedle vaší Wi-Fi, je to něco navíc k ní. Doma jde všechno dál přes Wi-Fi.
- **Jeden QR kód místo dvou:** stránka ukazuje vždy ten, který odpovídá vaší volbě. S „Doma i na cestách“ ho naskenujete jednou a telefon pak mezi Wi-Fi a schránkou přepíná sám.

## [2.8.8] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Změněno – Lovec příček: prosté odpočty, druhý cíl a celek ve dnech
- **Odpočet bez dlaždic:** čas do dalšího cíle je teď napsaný jako celková herní doba, v jednom prostém řádku: 3 dny · 21 h · 47 min · 49 s. Celá oblast je úspornější.
- **Dva cíle najednou:** vedle dalšího cíle běží druhý odpočet ke vzdálenému, 100 000 hodin, pokud to nezměníte (*Nastavení → Lovec příček → Druhý cíl vedle něj, v hodinách*, 0 = vypnuto). V úzkém okně jsou oba pod sebou.
- **Celek ve dnech:** pod celkovou herní dobou čtete „= celkem 730,4 dne“. Je to stejná doba, jen převedená, nic k přičtení. Na přání se rozdělí na dny, hodiny, minuty a sekundy, nebo se vypne (*Pod celkovou herní dobou ji převést na dny*).
- **Testy:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Přidáno – Rozšíření prohlížeče, které na stránkách Steamu ukáže, jak daleko hra tady je
- **Rámeček na stránce hry:** v obchodě, v komunitě i u sběratelských karet vidíte hodiny, cíl, achievementy a jestli hra běží. Jedno kliknutí ji spustí nebo zastaví. Pokud je na vašem seznamu zdarma, rámeček to řekne.
- **Malé štítky na obrázcích:** v hledání, v seznamech i na úvodní stránce má každá hra z vaší knihovny své hodiny. ▶ = běží, ✓ = cíl dosažen.
- **Ikona v prohlížeči:** ukazuje, kolik her běží. Kliknutím je uvidíte, jednotlivé zastavíte a spustíte nebo zastavíte herní dobu.
- **Jak ho získat:** Nastavení → Rozšíření prohlížeče → „Nastavit rozšíření“ ukáže tři kroky. Funguje v Chromu, Edgi, Bravu, Opeře, Vivaldi a Firefoxu. V obchodech prohlížečů rozšíření zatím není, takže ho načtete ze složky; po aktualizaci programu se obnoví samo. Firefox na něj při zavření zapomene.
- **Soukromé:** mluví jen s programem na stejném PC, s vlastním klíčem. Nevidí hesla ani vaše přihlášení ke Steamu a neumí odemykat achievementy. Pokud chcete, smí se jen dívat.
- **Testy:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Opraveno – Instalátor už to nevzdá kvůli programu, který dávno skončil
- **Zbytky instalaci nezastaví:** Windows si někdy nechají ukončený program v seznamu až do dalšího restartu. Instalátor se ho pokusil zavřít, nešlo to a skončil, aniž by něco změnil. Teď si všimne, že program už skončil, a pokračuje.
- **Neúspěch vypadá jako neúspěch:** poslední stránka teď ukáže křížek, místo „Hotovo“ řekne „Selhalo“ a uvede důvod i co dělat.
- **Kratší názvy souborů:** soubory ke stažení už nemají v názvu „Python-Tkinter“. Nechávají si ho jen dva soubory aktualizace, protože ho hledají starší verze. Stránka vydání je ukazuje bez něj.
- **Nové instalace** jdou do složky „Steam Idle Automation“. Stávající zůstávají, kde jsou.
- **Testy:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Opraveno – Jeden záznam na hlavním panelu a v nabídce Start ve Windows
- **Žádné zbytky v nastavení hlavního panelu:** záznamy jako „SteamIdleAutomation.exe.sia-old7“ se odstraní. Pocházely z aktualizací starého okna. Záznamů jiných programů se to netýká.
- **Ikona zůstane zapnutá:** pokud jste ji v nastavení hlavního panelu zapnuli a Windows na to zapomenou, program ji zase zapne. Když ji vypnete, zůstane vypnutá. Nové nastavení: „Držet ikonu v nastavení hlavního panelu zapnutou“.
- **Jeden zástupce jménem „Steam Idle Automation“:** žádné „Python/Tkinter“ v nabídce Start, na ploše ani v „Nainstalovaných aplikacích“. Nainstalované kopie se přejmenují samy. Odinstalujete přes „Nainstalované aplikace“.
- **Testy:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Opraveno – Režim sebezničení na Macu
- **Paměť Macu je zpátky:** červené varování i protokol teď i na Macu ukazují volnou a celkovou paměť a vytížení procesoru. Dřív tam byla jen pomlčka a hranice „Nouzová brzda“ nikdy nezabrala.
- **Po pádu:** aplikace teď i na Macu pozná, jestli se restartoval celý počítač, nebo spadla jen aplikace.
- **Testy:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Přidáno – Steam Replay v Ohlédnutí za rokem
- **Šestá stránka, „Steam Replay“:** Ohlédnutí za rokem teď ukazuje i to, co napočítal sám Steam: hodiny, hry, achievementy, dny v řadě, hodiny po měsících a nejhranější hry, vedle toho, co zaznamenala aplikace.
- **Nic odhadnutého:** Steam počítá od 1. ledna do 14. prosince na všech vašich zařízeních, aplikace jen to, co spustila na tomto PC. Stránka to říká. Když Steam čísla nedá, dozvíte se proč a tlačítko otevře Replay na vlastní stránce Steamu.
- **Upřímná poznámka:** čtení je vyzkoušené na skutečných veřejných Replay. Soukromé Replay potřebuje vaše přihlášení ke Steamu nebo váš klíč Web API; to je zatím vyzkoušené jen na simulovaném Steamu.
- **Testy:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Opraveno – Špatné nadpisy v nastavení
- **Správné názvy jsou zpátky:** „Spárované telefony“ se jmenovaly „Vývoj ceny“ a „Přihlášení ke Steamu telefonem“ se jmenovalo „Playlisty“, obojí se špatným vysvětlením. Dvě části aplikace používaly stejný vnitřní název pro různé texty.
- **Už se to nestane:** nový test hledá vnitřní názvy použité dvakrát.
- **Režim sebezničení:** když zavřete červené varování, jeho startovací klíč se hned zahodí. Dosud platil, dokud se okno úplně nerozplynulo.
- **Testy:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Přidáno – Vyměňte si přebytečné sběratelské karty s přáteli
- **„Výměny karet“ v inventáři:** aplikace porovná vaše přebytečné karty s veřejnými inventáři vašich přátel a vypíše výměny jedna za jednu, vždy stejná hra a stejný druh. Další lidi přidáte jejich odkazem pro výměnu.
- **Jen se dívá:** aplikace nikdy neodesílá, nepřijímá ani nepotvrzuje nabídku. Ukáže přesný seznam a otevře v prohlížeči výměnnou stránku Steamu; nabídku sestavíte, odešlete a potvrdíte sami. Zpráva do chatu je připravená ke zkopírování.
- **„Vyměnit karty“ v nastavení:** co smí kdo z vás dostat, kolik kusů zůstane, lesklé karty, hotové odznaky, cenový limit, přeskočené hry a pauza mezi dvěma inventáři. V úzkém okně teď inventář ukazuje místo useknutých záložek seznam.
- **Testy:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Opraveno – Vzácný pád při otevírání nebo zavírání okna
- **Paměť se uklízí na správném místě, vždycky:** od 2.2.8 uklízí paměť při otevřeném okně jen vlákno, které okno kreslí. Během startu a zavírání to ale ještě mohlo udělat jiné vlákno a rozebrat okno, které mu nepatří. Teď pravidlo platí od prvního okna až do úplného konce.
- **Proč na tom záleží u aktualizací:** když se stará verze zavírá, předává práci nové. Pád v tu chvíli mohl předání zastavit.
- **Testy:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Přidáno – Seznam sledovaných předmětů s cenovým alarmem pro trh Steamu
- **„Sledované“ v inventáři:** předměty tam přidáte pravým tlačítkem, ze svého inventáře nebo z celého trhu, nebo odkazem na stránku trhu. U každého zvolíte nejnižší a nejvyšší vysněnou cenu, růst nebo pokles v procentech, období a vlastní interval.
- **Jen vám to řekne:** alarm nikdy nic nekupuje ani neprodává a Steamu se ptá bez vašeho přihlášení. Zazní jednou, znovu se připraví, když se cena vrátí, a dorazí na PC i do telefonu. V hodinách klidu počká, až skončí.
- **„Cenový alarm“ v nastavení:** jak často kontroluje, která cena platí, kolik kontrol po sobě je třeba, připomenutí, hodiny klidu a pauza mezi dvěma dotazy. Při velké zátěži sám zpomalí.
- **Testy:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Sady achievementů s cíli
- **Záložka „Sady“:** klikněte pravým tlačítkem na hru → achievementy → „Sady“. Každá aktualizace, DLC nebo třída, kterou Steam vede jako sadu, má vlastní řádek s ukazatelem, co ještě zbývá a co je mimo dosah.
- **Cíl pro každou sadu:** 50 %, prosté číslo, nebo 0, když má sada zůstat na pokoji. „Odemknout až k cíli“ odemkne přesně tolik, ve výchozím stavu nejdřív ty nejběžnější.
- **Běh se toho drží:** jakmile je každá sada u cíle, hra se odškrtne a její místo dostane další. Nový cíl ji znovu otevře.
- **I ručně:** achievementy chybějícího DLC a archivované jsou označené 🧩 a při ručním odemykání se vynechají, jak to běh dělal už dřív.
- **Poctivý výsledek:** program se po uložení podívá znovu a řekne, kolik jich Steam vynechal, odmítl nebo vzal zpátky.
- **Testy:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Přidáno – Uložené hry her mimo Steam, bezpečnější ukládání do registru
- **Hry mimo Steam:** záložka *Uložené hry* teď najde i pozice her, které jste do Steamu přidali sami, a her ve složkách, které uvedete. Vyhledává je v databázi Ludusavi (asi 2 700 her, které na Steamu nejsou, a k tomu ty, které existují i jinde).
- **Vlastní hry:** pro všechno, co žádný seznam nezná, zadejte název a vyberte složky nebo soubory. Zálohování i obnova fungují jako u každé jiné hry. Celé disky a složky jako Dokumenty se odmítnou.
- **Pozice v registru se obnovují bezpečně:** před obnovou se teď zálohují i současné klíče registru a dotaz je vypíše. Zapisují se jen klíče, které databáze přiřazuje této hře; všechno ostatní v záloze zůstane venku. Když je jedna část zálohy poškozená, nezmění se vůbec nic.
- **Žádné poloviční hodnoty:** hry v Unity ukládají některá čísla v neobvyklé podobě, kterou zálohy dřív usekly v půlce. Teď se uchovávají bajt po bajtu. Nové možnosti: i klíče pro všechny uživatele, ponechat novější hodnoty nebo obnovit přesně, limit velikosti. Pozice v registru u her běžících na Linuxu přes Proton zatím zahrnuté nejsou.
- **Testy:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Opraveno – Okno stálo, i když pracovalo jen pozadí
- **Free Packages:** stránka četla dlouhý seznam balíčků Steamu stále znovu přímo v okně. Teď se to děje na pozadí a jen tehdy, když Steam seznam změnil.
- **Inventář a statistiky:** ceny po poplatcích se počítají jednou pro každou cenu, ne jednou pro každý řádek. Statistiky se počítají vedle okna.
- **Při aktualizaci se neztratí žádná hra:** když Windows nebo úklidový program vyprázdnily dočasnou složku, nešlo některé hry předat nové verzi. Složka se teď prostě znovu vytvoří.
- **Protokol jmenuje viníka:** když okno neodpovídá déle než 1,5 sekundy, protokol zapíše i to, která jiná část programu měla práci.
- **Testy:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Opraveno – „19 ještě nenačteno“, i když bylo všechno tu
- **Správně spočítáno:** balíčky z živého datového proudu a DLC zdarma byly v seznamu, ale ne v čísle *načteno*. Stránka tak žádala o balíčky, které žádné kliknutí načíst nemohlo. Teď se počítá všechno v seznamu a něco chybí, jen když je hledání opravdu nedokončené.
- ***Načíst VŠE* odpovídá:** když se přidávaly balíčky nebo program čekal na Steam, kliknutí neukázalo vůbec nic. Teď výsledek řekne krátká zpráva.
- **Testy:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nové – Každá hra s sebou přinese svá DLC zdarma
- **Nejdřív hra, DLC hned za ní:** pokaždé, když se přidá hra, zeptá se program Steamu, která její DLC jsou zdarma, a zařadí je hned za ni. Základní hra tu tak už je a „potřebuje základní hru“ se u nich nestává.
- **Hry, které už máte:** projdou se na pozadí a znovu po 14 dnech. Co se najde, je v seznamu i s počtem achievementů. Cokoli stojí peníze, se zahodí.
- **Zdarma, ale jen přes Steam:** některá DLC zdarma nemají na webu balíček, takže je může přidat jen samotný Steam. Seznam je drží pod *Přeskočené*, pravé tlačítko je otevře ve Steamu a na přání to program udělá sám.
- **Podle vás:** devět možností v novém poli *DLC zdarma k vašim hrám*: které hry, co jde do čela, co se přidá bez *Spustit*, zprávy a jak často se dívat znovu.
- **Testy:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Opraveno – Zaseknuto na 244 z 1001: zbytek patří k DLC
- **Běh pokračuje:** Steam neodemkne achievementy DLC, které není na vašem účtu, a program přesto klepal u každého z nich. Teď se nejdřív zeptá Steamu, vynechá je, hru odškrtne, jakmile je všechno ostatní hotové, a její místo dá další. Vynechají se i achievementy, které vývojář archivoval.
- **„Chybějící DLC“:** tlačítko nad seznamem achievementů ukáže každé takové DLC s hrou, počtem achievementů a cenou. To, které je zdarma, otevřete jedním kliknutím ve Steamu; program sám nikdy nic nekoupí ani nepřidá.
- **Vrátí se sama:** jakmile je DLC na účtu, 10 minut po jeho otevření ve Steamu nebo po 7 dnech, je hra zase otevřená. Vše lze upravit nebo vypnout.
- **Po odmítnutí žádná pauza:** když Steam některý achievement odmítne, program už před dalším nečeká.
- **Testy:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Přidáno – Vývoj cen celého trhu
- **„Vývoj cen celého trhu“ (ve výchozím stavu vypnuto):** načte, kolik každý z asi 460 000 předmětů stál od svého vzniku: nejdřív vaše vlastní, pomalu a bez vašeho přihlášení. Trvá to zhruba šest až sedm týdnů běhu a zabere to asi půl gigabajtu; obojí program spočítá předem. Po každém restartu pokračuje, lze ho pozastavit a čeká, když se načítá váš inventář nebo seznam trhu. Rozsah, pořadí, období, tempo a velikost lze nastavit.
- **„Jak často aktualizovat“:** vaše vlastní předměty (denně) a celý trh (každých 7 dní, dřív 30) teď mají každé svůj interval, od denního po roční nebo jen ručně. Než by se celý trh načítal každý den, program vás varuje čísly: asi 14 GB stahování za měsíc.
- **Jednou načteno, dál zadarmo:** potom každá aktualizace seznamu trhu přidá novou cenu. Zobrazení trhu má sloupec za 30 dní a graf se otevře bez dalšího dotazu na Steam.
- **Testy:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Změněno – Všechna nastavení mezipaměti na jednom místě
- **Všechno pod Nastavení → „Mezipaměť a katalog Steamu“:** možnosti pro inventář, historii, tržní ceny, balíčky her, ProtonDB, dobu dohrání, podíly achievementů, rodinu, žebříčky, pingy a obrázky byly rozházené po jiných stránkách a oknech. Přestěhovaly se sem, seřazené podle témat; všechny vaše hodnoty zůstaly.
- **Rychle k nalezení:** tlačítka nahoře skočí ke každému tématu. „Hledat nastavení“ najde i historii vašich předmětů a výsledek vede rovnou na místo.
- **Historie se načítá snáz:** vedle jejích možností jsou tlačítka, která ji otevřou, načtou teď inventář a načtou vývoj cen. Na starých místech zůstává tlačítko, které vede do nastavení mezipaměti.
- **Testy:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Opraveno – Zamrzání při načítání inventáře
- **Konec stání na místě:** u velkého inventáře se mohlo okno znovu a znovu na několik sekund zastavit, když se načítaly ceny nebo jejich vývoj. Naplnění seznamu je teď v našem měření s 1 137 řádky asi 14krát rychlejší a nic se nepočítá, když je otevřená jiná stránka.
- **Trh Steamu řekne, proč čeká:** když se Steamu ptá váš inventář, pozastaví se, ukazoval ale jen „Ptám se Steamu, které hry mají trh …“. Teď řekne, že čeká a že se nic neztratilo.
- **Po restartu rovnou dál:** pokračuje hned na uloženém místě, aniž by znovu žádal o seznam her.
- **Testy:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Jasnější nastavení:** „Samo všechno načíst znovu“ se teď jmenuje „Aktualizovat automaticky“, pro trh Steamu i pro balíčky. Aktualizace tam nic nemaže. Minulostí je i „Předměty z 1 her“. Karta trhu také říká, kterou hru čte: začíná samotným Steamem.
- **Testy:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Přidáno – Kniha záznamů pro inventář
- **Každý předmět má historii (ve výchozím stavu vypnuto):** po zapnutí si každé čtení inventáře s datem a časem zapíše, co je nové, pryč, víc, míň, dražší nebo levnější. Hra, jejíž inventář Steam nevydá, se nepočítá jako pryč. Dobu před zapnutím nelze dohnat.
- **„Historie“:** nové zobrazení vypíše všechny změny; „Co tam určitý den bylo“ ukáže, co jste který den vlastnili a kolik to tehdy stálo. Klikněte na předmět pravým tlačítkem a zvolte „Počet a cena v čase“ pro graf, seznam a export do CSV.
- **Sami určíte, jak dlouho:** 3, 7, 14 nebo 30 dní, 3 nebo 6 měsíců, 1 rok, všechno, nebo vlastní počet dní; pro všechny předměty nebo pro jeden. U kratší doby se program zeptá, než starší záznamy smaže. Inventář se může sám číst každých 24 hodin, takže žádný den neunikne.
- **Grafy** cen a hodnoty teď nabízejí i 3, 7 a 14 dní a 6 měsíců.

### Opraveno – Vzácný pád
- **Hledání záseku mohlo způsobit pád:** od v2.3.9 si protokol zapisuje, kde se okno zaseklo. Tento pohled mohl napůl nakreslenou část okna držet při životě příliš dlouho a program mohl spadnout. Teď už jen tiše čte.
- **Testy:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Opraveno – Okno čekalo na mezipaměť
- **Seznam změn bez čekání:** celou dobu byl v mezipaměti, ale jeho otevření muselo počkat, až jiná část programu uloží velký seznam, což krátce po startu mohlo trvat sekundy. Teď se čte vedle okna.
- **Čtení už nečeká ve frontě za ukládáním:** platí to pro každý seznam v mezipaměti, například ceny, balíčky a knihovnu.
- **Protokol řekne, kde to vázlo:** když okno neodpovídá déle než 1,5 sekundy, protokol zapíše, co právě dělalo.
- **Testy:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Přidáno – Inventář si pamatuje všechno
- **Obsah i ceny zůstávají:** stránka Inventář se otevře hned s tím, co věděla naposledy, i offline nebo bez přihlášení. Staré ceny zešednou, místo aby zmizely. Podle staré ceny se nikdy nic neprodá; nejdřív se znovu zeptáme Steamu.
- **„Vývoj ceny“:** pravé tlačítko na předmětu ukáže graf s prodanými kusy, sloupec trendu za 30 dní a export do CSV. „Hodnota v čase“ ukazuje, kolik váš inventář stál den po dni.
- **„Celý trh“ (ve výchozím stavu vypnuto):** uloží do mezipaměti asi 460 000 předmětů s cenou a nabídkami a umožní v nich hledat. Ptá se pomalu a bez vašeho přihlášení, pamatuje si, kde skončil, a lze ho pozastavit. Všechny limity jsou možnosti nastavení.
- **Testy:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Opraveno – Nalezeno v protokolu z každodenního provozu
- **Používaný soubor se už nepočítá jako poškozený:** když soubor nastavení na chvíli držel antivirus nebo synchronizační program, sáhl program po starší záloze. Teď krátce počká a soubor přečte znovu.
- **Hry, které Steam odmítá:** bez licence na vašem účtu končily v každém běhu chybou. Když Steam některou odmítne dvakrát, i když je online, na chvíli se teď vynechá a zeptáme se na ni později.
- **Inventář a trh:** když komunita Steam nezná vaše přihlášení, ukáže teď stránka inventáře tlačítko, které vás k němu dovede. Program už také nečeká znovu a znovu až 20 sekund.
- **Pomocník pro akce:** po poslední hře z fronty dá Steamu chvíli na přidání předmětu z výprodeje, než pro ten den skončí.
- **Testy:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Změněno – Už jen jedno okno
- **Klasické okno je pryč:** kreslilo se pomocí Tkinter a to zadrhávalo. Kdo ho používal, dostane po aktualizaci bez jakéhokoli zásahu nové okno (Qt); nastavení i běžící hry zůstávají. Vrátit se můžete ke starším verzím v okně aktualizace, nebo k vydání na rozloučenou.
- **Teď i v novém okně:** tlačítko pro bezplatný klíč IsThereAnyDeal, nahoře „32/32 plno“, upozornění na klíč API se špatnou délkou, zpráva, když se ukládání nepovede, a víc řádků v protokolu.
- **Vzácný pád hned po startu:** paměť teď uklízí jen vlákno, které kreslí okno, a nikdy uprostřed kreslení. To byla nejpravděpodobnější příčina.
- **Testy:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Opraveno – Hledání balíčků
- **Staré balíčky zmizí:** když byl katalog balíčků poprvé úplný, mohlo hledání dál ukazovat zastaralé balíčky. Teď zmizí hned.
- **Testy:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Opraveno
- **Nastavení v novém okně:** možnosti pod sbaleným blokem *Pokročilé* zmizely s ním, například tabulka mezipaměti. Zase jsou vidět.

- **Testy:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Přidáno – Filtrovat seznam herní doby
- **Záložky nad seznamem herní doby:** *Všechny*, *Otevřené*, *Hotové* a *Přeskočené*, každá s počtem her, stejně jako u Achievementů a Free Packages. V klasickém i novém okně.
- **Vždy živě:** hra, která dosáhne cíle, se sama přesune z *Otevřené* do *Hotové*. Zvolené pořadí zůstává a Herní doba i Achievementy si každá pamatují vlastní záložku.
- **Testy:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Přidáno – Osvětlení PC v barvách okna
- **Klávesnice, myš, ventilátory i paměti se přidají:** ukazují stejné pohyblivé barvy jako běžící světlo okna a ve stejném rytmu. Pomalá kometa klouže od diody k diodě, místo aby skákala.
- **Dvě cesty, nic k instalaci:** přes OpenRGB, pokud ho už používáte (zapněte tam „SDK Server“), jinak přes Dynamické osvětlení Windows, které funguje jen, když je okno v popředí.
- **Staré osvětlení se vrátí:** když to vypnete, když se program zavře, a po pádu při dalším startu. Barvy se nikdy nezapisují do paměti zařízení.
- **Ve výchozím stavu vypnuto, s mnoha možnostmi:** efekt, barvy, směr, rychlost, jas, jedno světlo přes všechna zařízení nebo celé kolo na každém, jen když běží hry, a zaškrtávátko pro každé zařízení. V obou oknech.
- Experimentální: zatím nezkoušeno se skutečnými RGB zařízeními. Ať vám to funguje, nebo ne, dejte nám prosím vědět v issue na GitHubu.
- **Testy:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Vylepšeno – Nové okno běží plynule
- **Vzhledy a stránky:** nový vzhled už nezmrazí okno. Co vidíte, se změní hned, zbytek následuje. Stránky a nabídky se otevírají bez pomalé animace a velké skupiny nastavení se skládají postupně.
- **Běžící světlo:** pomalá kometa teď klouže rovnoměrně, místo aby sebou škubala.
- **Seznamy:** všechny běžící hry jsou zelené. Kliknutí do prázdna zruší označení a označení zůstává u své hry, i když se seznam zkrátí nebo prodlouží. Enter otevře označenou hru, nabídka hry řekne, když chybí licence, a zkopírování AppID se potvrdí.
- **Testy:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Vylepšeno – Nejdřív okno, všechno ostatní potom
- **Okno už po startu nevázne:** skrytá stránka nastavení se dřív skládala při každém startu a blokovala okno po celou dobu čtení knihovny. Teď se to děje, až když stránku otevřete. V testu s osmisekundovou knihovnou klesl nejdelší zásek z 8 sekund na půl sekundy (Linux).
- **Jedno po druhém:** nejdřív běžící hry a přehled. Přihlášení ke Steamu, katalog Steamu a kontrola profilu následují postupně. Knihovna už také nečeká až 20 sekund na neviditelný prohlížeč, který obnovuje přihlášení. Můžete zvolit *Všechno najednou* a pauzy nastavit pod „Obecné“ (nové okno) nebo „Doplňky“ (klasické okno).
- **Opraveno – start těsně před aktualizací se ztratil:** když jste stiskli Spustit a program se kvůli aktualizaci restartoval, zatímco se knihovna ještě četla, nová verze o tom nevěděla. Teď běh spustí. Po aktualizaci se knihovna čte jednou místo dvakrát.
- **Opraveno – zavřené okno teď opravdu skončí:** na jednom PC zůstával program klasického okna po zavření neviditelně běžet a hodiny si držel 2 GB. Teď skončí hned po uložení, stejně jako nové okno.
- **Testy:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Vylepšeno – Čtvrtina paměti
- **Mnohem méně RAM:** s celým katalogem Steamu (317 000 aplikací) potřebovalo okno 1 393 MB, teď 331 MB (měřeno na Linuxu).
- **Volba je na vás:** pod „Mezipaměť a katalog Steamu“ jsou *Automaticky*, *Všechno v RAM* a *Jen aktivní část* (210 MB ve stejném testu). *Automaticky* drží od 24 GB vestavěné RAM všechno; hranici i počet aplikací, které zůstanou, lze nastavit. S volbou *Jen aktivní část* trvá hledání v obchodě s filtry několik sekund.
- **Lehčí herní procesy:** malý proces každé hry už nenačítá nastavení. Při 32 hrách najednou se to sečte.
- **Testy:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Opraveno
- **Nové okno a serverový režim:** odpověď „Ano“ na ukončení běžícího serverového režimu jen tvrdila, že skončil. Teď skončí doopravdy.

## [2.0.1] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Opraveno – Qt
- **Nové okno (Qt) vázne mnohem méně:** práce na pozadí teď ustoupí, když se okno kreslí.
- **Testy:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Přidáno – Ohlédnutí za rokem
- **Osobní spis vašeho PC:** tlačítko *Ohlédnutí za rokem* na stránce statistik otevře spis s pěti stránkami: Docházka, Směny, Služby, Vyznamenání, Posudek. Každou stránku lze uložit jako obrázek.
- **Jen to, co je doložené:** počítá zaznamenané běhy a časy odemčení ze Steamu, nic neodhaduje a řekne, od kterého dne data má. Při prvním startu přečte starší běhy z vlastního protokolu programu. Při více účtech Steam to vynechá, protože protokol neříká, čí běh to byl.
- **Šest možností:** například počet her v seznamu, skrytí názvů her nebo prosté věty místo mrknutí oka.
- **Testy:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Opraveno – Seznam mezipamětí
- Kliknutí na *Názvy značek* nebo *Názvy a verze z Workshopu* v seznamu mezipamětí zase ukáže, k čemu mezipaměť slouží, místo ničeho.
- **Testy:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Opraveno – Okno zůstane na svém monitoru
- **Po aktualizaci v minimalizovaném stavu:** malé okno se potom mohlo otevřít na hlavním monitoru. Teď se nejdřív umístí na své místo a teprve pak minimalizuje.
- **Přesunuté nebo skryté:** maximalizované okno přesunuté na jiný monitor pomocí Win + Shift + šipka se tam příště otevře a okno skryté vedle hodin si pamatuje poslední místo.
- **Testy:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Opraveno – Herní doba se počítá jednou
- **Po zastavení nebo pauze:** běh se už nepřičítá k hodinám, které Steam mezitím aktualizoval. Dřív se takové hry považovaly za hotové a při dalším startu se vynechávaly, dokud se program nerestartoval.
- **Testy:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Změněno – Uklizené nové okno se zvětšením
- **Každý úkol má vlastní položku v nabídce:** *Herní doba*, *Achievementy* a *Free Packages* teď stojí vedle sebe, roztříděné pod *Idlování*, *Hry* a *Výsledky*. Nabídka ukazuje jejich názvy a kolik her běží.
- **Přepnutí je přepnutí:** kliknutí na *Achievementy* už nenechá stát starý seznam herní doby, když má program práci. Vyhledávací pole jsou zase nad svými sloupci.
- **Zvětšení:** seznamy zvětšíte nebo zmenšíte tlačítky vedle hledání, pomocí Ctrl + kolečko myši nebo Ctrl + a Ctrl − (70–250 %). Zvětšit lze i celé okno (80–200 %, po restartu).
- **Nastavení jako ve Windows:** úsporné, uprostřed a roztříděné do pěti oblastí místo roztažení přes celou obrazovku. Aktualizace mají vlastní stránku.
- **Testy:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nové – Čísla řádků v každém seznamu her
- **Čísla úplně vlevo:** seznamy *Herní doba* a *Achievementy* teď číslují řádky, jako to už uměly Free Packages: prostá čísla, která při posouvání ukazují, na kterém místě seznamu jste. Po každém novém řazení, záložce nebo hledání začínají znovu od 1.
- **Jen pro orientaci:** čísla nic neřadí; pořadí dál určuje nabídka. Kliknutí na „#“ nic nemění a vyhledávací pole nad ním ve Free Packages, které k ničemu nebylo, je pryč.
- **Lze vypnout:** nová možnost v nastavení obou oken, uložená jako `row_numbers` v `config.json`.
- **Testy:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

- **Testy:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Opraveno – Nové okno je plynulé a ukazuje své seznamy
- **Filtry zase ukazují své hry:** *Otevřené*, *Hotové* a další filtry v Achievementech zůstaly po kliknutí prázdné. Stejnou chybu měly *Free Packages*, správa úložiště i trh. Přepnutí teď trvá několik setin sekundy.
- **Posouvání postavené znovu:** jeden skluz, který hned sleduje kolečko a netrvá déle, ani když má program práci. Klouzají i touchpady a volnoběžná kolečka. Řádky se nakreslí jednou a potom se jen posouvají.
- **Obrázky jsou tu dřív než vy:** uložené obrázky celé knihovny se po startu načtou do paměti. Chybějící se potichu stáhnou ze Steamu.
- **Herní doba a Achievementy se přepínají okamžitě** a pomalá odpověď Steamu po nepovedené hře už okno nezdrží.
- **Nastavitelné:** pocit ze skluzu, nakreslené řádky, čtení dopředu, stahování dopředu a paměť pro obrázky (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` v `config.json`).
- **Testy:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Opraveno – Malá okna
- **Nové okno:** v úzkém okně pokračují řady tlačítek na druhém řádku, panel filtrů se složí a názvy her zůstanou čitelné, místo aby se smrskly na tři písmena.
- **Klasické okno:** stavový řádek dole a tlačítka importu ze SteamDB byly vytlačené z obrazu a zase jsou vidět. Řady tlačítek pokračují na druhém řádku a filtry *Free Packages* se v nízkém okně složí na jeden řádek (kliknutí na nadpis je otevře).
- **Příkazová řádka a server:** změněné nastavení rodiny a cíle se zaznamená i během načítání knihovny.
- **Testy:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Změněno – Nové okno (Qt)
- **Plynulé a moderní:** program se otevře s novým oknem. Seznamy se posouvají plynule a zastaví na celých řádcích a na Windows, macOS i Linuxu to vypadá stejně. Přestěhovala se každá stránka i každá možnost.
- **Vzhledy a běžící světlo:** hotové vzhledy nebo vlastní barvy a barevné světlo, které obíhá okolo okna, karet nebo tabulky. Všechno lze upravit i vypnout.
- **Žádný grafický overlay:** okno kreslí bez Direct3D a OpenGL, takže se do něj MSI Afterburner a RivaTuner nepletou.
- **Klasické okno zatím zůstává:** *Klasické okno* vlevo dole restartuje program s ním, *Nové okno (Qt)* v jeho nastavení vede zpátky. Běžící hry běží dál.
- **Dobré vědět:** stahovaný soubor je větší, protože je v něm i Qt. Kde se nové okno otevřít nedá (například na macOS před verzí 14), otevře se samo klasické.
- **Opraveno – po pauze:** když se program pozastavil, protože jste hráli, používalo se jiné zařízení nebo to určil rozvrh, skončily pozastavené hry hned po restartu znovu a vypadly z běhu. Teď pokračují.
- **Testy:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Opraveno – Restart po aktualizaci
- **Okno lze používat hned:** katalog obchodu a ceník se čtou na pozadí. Dřív mohl program asi deset sekund po startu ukazovat „neodpovídá“.
- **Běžící hry se už neukazují jako zastavené:** dokud je nová verze nepřevezme, stojí tam „přebírá se“. *Spustit* zůstává tak dlouho zamčené, aby žádná hra neběžela dvakrát.
- **Správný monitor:** maximalizované okno se otevře na monitoru, na kterém bylo, ne na hlavním.
- **Testy:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Přidáno – Příkazová řádka a serverový režim
- **Psát místo klikání:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` a další ovládají běžící program, s `--json` a návratovými kódy pro skripty.
- **Serverový režim:** `steam-idle serve` běží úplně bez okna, se stejným nastavením, rozvrhy, pauzami, ovládáním z telefonu i přístupem pro AI. Čeká na Steam, pozastaví se, když Steam zmizí, a končí čistě.
- **Obraz pro Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` se Steamem a oknem prohlížeče pro přihlášení. Přihlásíte se sami. Přihlášení a idlování v kontejneru zatím nejsou vyzkoušené se skutečným účtem.
- **Nastavitelné:** nová skupina nastavení *Příkazová řádka a serverový režim* (`cli_*`, `server_*` v `config.json`). Achievementy potřebují pokaždé `--yes`.
- **Testy:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Opraveno – Kolečko myši posouvalo dvě okna najednou
- **Posouvá se jen okno pod myší:** když byla otevřená záložka *Nastavení*, posouvalo otáčení kolečka v druhém okně (uložené hry, achievementy, seznamy, jakýkoli dialog) i stránku nastavení za ním. Stránka nastavení poslouchala každý pohyb kolečka v celém programu. Teď se posouvá jen, když je myš nad ní samotnou; textové pole nebo seznam uvnitř stránky, který se ještě může posouvat, si kolečko nechá a rozbalovací seznam nebo číselné pole už stránkou nehýbe, když se mění jejich hodnota.
- **Testy:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Opraveno – Okno zamrzlo při „Hledat aktualizace“
- **Konec zamrzání:** když Windows nedovolí programu zapisovat do vlastní složky (typicky při instalaci pro všechny uživatele v Program Files), zmrazilo *Hledat aktualizace* – i automatická kontrola každých 6 hodin – celé okno, jakmile se našla nová verze. Idlované hry běžely na pozadí dál, dokud se program nezavřel. Příčinou byla zkouška zápisu ve vestavěné aktualizaci: Windows odpoví „přístup odepřen“, a funkce Pythonu pro dočasné soubory to čte jako „tento název je obsazený“ a zkouší další – až asi dvě miliardykrát. Zkouška teď zapíše jeden obyčejný zkušební soubor a odpoví hned.
- **Důležité pro 1.3.8–1.4.3:** nainstalujte jednou 1.4.4 pomocí souboru `…-Windows-Setup.exe` ze stránky vydání; okno aktualizace staré verze by zamrzlo znovu.
- **Testy:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Přidáno – Program mluví 17 jazyky
- **15 nových jazyků:** k angličtině a němčině se přidávají francouzština, španělština, italština, portugalština (Brazílie), nizozemština, polština, ruština, ukrajinština, turečtina, japonština, čínština (zjednodušená), čínština (tradiční), korejština, arabština a hindština – všech zhruba 1 530 textů programu se stejnými zástupnými znaky (test kontroluje každý z nich).
- **Řídí se jazykem systému:** *Nastavení → Jazyk* začíná na *Automaticky / systém* (doporučeno). Program pak používá jazyk zobrazení Windows (na macOS a Linuxu jazyk systému) a vrátí se k angličtině, když ten jazyk není jedním ze 17. Každý jazyk lze zvolit i ručně; `config.json` ho ukládá jako `language` (prázdné = automaticky). Změna platí po restartu a program to řekne.
- **Čísla i texty Steamu ladí:** jazyky, které píšou 1,5, dostanou desetinnou čárku a stránky Steamu i názvy achievementů se žádají ve zvoleném jazyce (hindština používá angličtinu, protože ji Steam nemá).
- Arabština se zobrazuje zleva doprava, protože Tkinter neumí rozvržení zprava doleva. Program ve Flutteru dál mluví anglicky a německy.
- **Testy:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Žádné samostatné změny – viz [společný seznam změn](CHANGELOG.md).
- **Testy:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Přidáno – Ukládat celý katalog Steamu, mezipaměti ve vlastní složce
- **Celý katalog Steamu (volitelné, ve výchozím stavu vypnuto):** *Nastavení → Ukládat celý katalog Steamu* načte seznam aplikací a počty achievementů **každé aplikace na Steamu** (klíč Web API + SteamID64) a spustí kontrolu profilu Steam („Steam se o této hře učí“) pro každou hru s achievementy – nejdřív pro vaše. Nová hra je pak známá už ve chvíli, kdy přijde. Ukládá se seřazené od 0 do ∞ v `steam_catalog.json`.
- **Aktualizovat, nebo postavit znovu:** *Aktualizovat katalog* se ptá jen na nové a změněné aplikace (i samo jednou denně); *Sestavit katalog znovu …* po dotazu smaže `steam_catalog.json` a `profile_features_cache.json` a začne od nuly. První úplná kontrola profilu trvá na pozadí asi dva dny (jedna stránka obchodu každých 2,5 sekundy), potom se přidávají jen nové hry.
- **Free Packages** používá počty achievementů z katalogu a už se na ně Steamu neptá.
- **Složka mezipaměti:** každá mezipaměť teď bydlí ve vlastní složce, odděleně od nastavení a postupu – výchozí je `<data folder>\cache`, v nastavení lze zvolit jakoukoli jinou. Stávající mezipaměti se tam jednou přestěhují, nic se nepřepíše ani nenačítá znovu; aktualizace aplikace se jich nikdy nedotknou. Oba programy používají stejnou složku (klíč `cache_dir` v `config.json`).
- **Testy:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Přidáno – Nativní soubory ke stažení pro Windows ARM64
- **Windows ARM64:** nové soubory ke stažení pro notebooky s ARM (např. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Okno běží jako nativní kód ARM64 místo v emulaci x64 ve Windows.
- **Část pro Steam zůstává x64:** Valve dodává knihovnu Steamu (`steam_api64.dll`) jen pro x64 a program ARM64 ji načíst neumí. Malý pracovní proces pro každou hru proto zůstává x64 a běží v emulaci Windows, stejně jako sám Steam na noteboocích s ARM. Ve stahovaném souboru pro ARM64 je jako `steam_worker_x64.exe`.
- **Aktualizace zůstávají ARM64:** verze ARM64 se aktualizuje jen na soubory ARM64, verze x64 po nich nikdy nesáhne.
- **Testy:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI sestavuje oba programy na skutečném počítači s Windows ARM64

## [1.1.7] – 2026-12-20

### Změněno – Každý soubor JSON je čitelný a seřazený
- **Seřazeno od A do Z, od 0 do nekonečna:** každý datový soubor, který program zapisuje (nastavení, seznamy hotových her, kontrola profilu Steam, mezipaměti obchodu, ceny …), teď vypisuje záznamy v pořadí pro čtení: názvy podle abecedy, AppID podle hodnoty (9 před 10 před 100). Nově zkontrolovaná hra se zařadí na své místo, místo aby se přilepila na konec.
- **Čitelné všude:** všechny soubory JSON teď mají čitelné rozvržení s jedním záznamem na řádek, žádný už není jediný nekonečný řádek. Soubor protokolu zůstává, jak je.
- **Pořadí, které něco znamená, zůstává:** seznamy, u kterých na pořadí záleží (pravidla kolekcí, pořadí hledání, časové osy), si ho nechávají. Seznamy AppID (seznam vyloučených, další AppID, výjimky z pauzy) se ukládají seřazené.
- **V obou aplikacích stejně:** Python i Flutter zapisují úplně stejný soubor. Stávající soubory se seřadí při příštím uložení.
- **Testy:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` rozšířeno

## [1.1.6] – 2026-12-20

### Přidáno – Každé vydání má svůj balíček
- **Balíčky pro každé vydání:** postup *Record a deployment* teď také kontroluje, jestli má verze svůj balíček na ghcr.io. Když chybí, jednou ho sestaví z tagu té verze a zveřejní. Chyběla jen 0.0.3; všechna ostatní vydání už ho měla.
- **Nasazení pro každé vydání:** všech 111 vydání, od 0.0.3 do 1.1.4, je teď na GitHubu zapsaných jako nasazení, která odkazují na stránku vydání.
- **Testy:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Změněno – Soubory .exe pro Windows už Microsoft Defenderu nepřipadají jako malware
- **Vlastní zavaděč:** strojové učení v Microsoft Defenderu označilo přenosnou verzi v1.1.4 za „trojského koně“ – falešný poplach. Příčinou je hotový zavaděč PyInstalleru (malý rozbalovač na začátku souboru .exe), který má bajt po bajtu stejný tisíce vzorků malwaru. Každé vydání si teď překládá vlastní zavaděč ze zdrojového kódu a kontrola vydání zastaví, kdyby se ten hotový vloudil zpátky.
- **Údaje o souboru:** každý .exe pro Windows teď uvádí vydavatele (Rheinwolf), produkt, verzi a autorská práva (pravé tlačítko → *Vlastnosti* → *Podrobnosti*).
- **Časté otázky:** co dělat, když Defender nebo jiný antivirus program nahlásí.
- **Testy:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Přidáno – Úplný plán vývoje, z každého vydání je nasazení
- **Plán vývoje je zase úplný:** plán vývoje v README (anglicky i ve všech 16 překladech) zase vypisuje každou vydanou verzi, od 0.0.2 do 1.1.4. Nový test hlídá, aby žádná verze nevyšla bez svého řádku v plánu.
- **Nasazení:** každé hotové vydání se teď zapíše na GitHubu jako nasazení (prostředí *release*), které odkazuje na stránku vydání – až když jsou nahrané všechny soubory. Starší verze lze zapsat novým postupem *Record a deployment*.
- **Testy:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Přidáno – Kontrola profilu Steam: vysvětlená v nastavení + začít znovu
- **Nastavení kontrolu ukazuje:** pod *Jako profil Steam* říká živý řádek, jak je daleko (např. *1 514 z 2 600 her zkontrolováno – běží, zbývá nejvýš asi 45 min*; po dokončení: kolik se jich počítá, kolik Steam vynechává a kolik nemá stránku obchodu), a k tomu prosté vysvětlení, proč číslo začíná jako odhad a hru od hry se zpřesňuje.
- **Spustit kontrolu od začátku …** (nejdřív se zeptá) úplně smaže `profile_features_cache.json` i se zálohou a zkontroluje každou hru znovu – pro případ, že číslo vypadá špatně nebo se kontrola zastavila s chybami. Kontrola, která ještě běží, skončí a starý soubor už zapsat nemůže.
- **Opraveno – příliš vysoké číslo profilu Steam:** zkratky „víc než 100 achievementů“ a „sběratelské karty Steamu“ se braly jako „počítá se na profilu“ – u starších her špatně („18+“: 5 000 achievementů, „Deuterium Wars“: karty, obojí Steam vynechává). Teď se čte stránka obchodu každé hry; staré mezipaměti jednou zapomenou odpovědi „počítá se“ a zkontrolují je znovu.
- **Testy:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Přidáno – Běžet dál vedle hodin + paměť okna
- **Co dělá X:** *Nastavení → Doplňky → Tlačítko X okna*: pokaždé se zeptat, běžet dál vedle hodin, nebo ukončit. Dotaz má *Zapamatovat si volbu*.
- **Ikona vedle hodin (oznamovací oblast):** levé tlačítko = malý přehled v barvách aplikace (Herní doba, Achievementy, Free Packages se stavem, ukazatelem, čísly a zbývajícím časem), dvojklik = otevřít okno, pravé tlačítko = nabídka se stavem, *Otevřít okno*, spuštěním a zastavením Herní doby a Achievementů a *Ukončit*. Bublina ukazuje shrnutí v jednom řádku. Volitelně se tam schová i tlačítko minimalizovat. S Windows mluví přímo, bez dalších balíčků.
- **Paměť okna:** monitor, poloha, velikost a maximalizace nebo celá obrazovka (**F11**) se při příštím startu vrátí. Když ten monitor zmizel, okno se otevře na hlavním místo mimo obraz.
- **Automatické spuštění *minimalizovaně*** jde vedle hodin, když se ikona používá.
- **Testy:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Opraveno – *Připojit Claude Desktop* s novějšími verzemi Claude Desktop
- **Zase správný soubor:** novější verze Claude Desktop přestěhovaly svá data do `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Tlačítko dál zapisovalo do staré složky, kde zbyl jen lístek „přestěhováno“, takže Claude program nikdy neviděl. Teď novou složku najde (přímo nebo přes lístek) a zapíše tam; jakmile se Claude přestěhoval, zůstanou staré složky na pokoji.
- **„Připojeno“ mluví pravdu:** starý záznam ve složce, kterou Claude už nečte, se už nepočítá jako připojený.
- 🔒 Dál jen soubory jménem `claude_desktop_config.json`, ve složce `Claude` nebo ve složce `claude_<id>` přímo uvnitř `Claude-Data`. Z lístku se bere jen název složky, nikdy cesta.
- **Testy:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Přidáno – Asistenti AI (MCP)
- **Asistenti AI (MCP):** program mluví **MCP** (Model Context Protocol), otevřeným standardem, kterému rozumí Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio a mnoho dalších. Jedno rozhraní pro každou AI – žádná nepotřebuje vlastní.
- *Nastavení → Asistenti AI (MCP) → Povolit asistenty AI.* Klikněte na **Připojit Claude Desktop** – nebo na **Další aplikace AI…**, vyberte svou aplikaci a zkopírujte text, který se ukáže.
- **Vždy (jen čtení):** stav všech tří režimů se zbývajícím časem · hledání ve velkých seznamech (tisíce her) podle názvu, stavu, postupu, hodin nebo zbývajících achievementů · statistika seznamu · najít jednu hru všude · protokol (tajné údaje odfiltrované) · události (běh dokončen, cíl dosažen, balíčky přidány) · tato příručka v 17 jazycích.
- **Jen s *Povolit ovládání*:** spustit a zastavit Herní dobu, Achievementy a Free Packages · znovu načíst knihovnu · hry najednou · spustit a zastavit jednu hru. Achievementy navíc potřebují vaše *ano* v chatu: AI se musí nejdřív zeptat.
- 🔒 Poslouchá **jen na 127.0.0.1** – nedostane se k ní nic z vaší sítě ani z internetu. Potřebuje **vlastní klíč** (ne kód telefonu). 10 špatných klíčů ji na minutu zamkne. Nikdy nevydá klíč Steam Web API, přihlašovací cookies, kód telefonu ani jeho tajemství. Řádky protokolu se filtrují.
- **Testy:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Přidáno – Počet achievementů jako na profilu Steam
- **Dva počty, každý lze zapnout nebo vypnout:** *Celá knihovna* sečte každý achievement každé hry, kterou vlastníte (jako dřív). *Jako profil Steam* vynechá hry, na jejichž stránce obchodu stojí „Steam se o této hře učí“ – Steam je do achievementů a dohraných her na profilu nepočítá, proto profil ukazoval méně. Oba přepínače jsou v nastavení vedle *Přirozeného odemykání*; *Proč dvě čísla?* to podrobně vysvětlí.
- **Jak to aplikace zjistí:** víc než 100 achievementů nebo sběratelské karty Steamu se počítají vždy; jinak se jednou přečte stránka obchodu (jedna stránka každé 2 sekundy, aby Steam nikdy nezablokoval) a zapamatuje se v `profile_features_cache.json` (sdílený oběma programy).
- **Testy:** 9 nových testů (`test_profile_features.py`), 579 celkem.

## [1.0.8] – 2026-12-20

### Přidáno – Kombinovaný cíl: placené hry podle ceny, všechno ostatní podle herní doby
- **Nový režim cíle *Kombinovaný*:** hry s cenou se idlují, dokud nedosáhnou cíle ceny za hodinu (například 0,00 €/h), zatímco hry zdarma, bezplatné licence, aplikace, nástroje a hry bez ceny se idlují do pevné cílové herní doby – obojí v jednom běhu.
- **Bezpečný start:** dokud se ceny ještě načítají, nic se nespustí; s cílovou herní dobou 0 se idlují jen hry s cenou.
- **Změna cíle během běhu:** přepnutí mezi pevnou herní dobou, nekonečným během, cenou za hodinu a kombinovaným cílem (nebo změna hodin či cíle v €/h) se při běžící Herní době teď nejdřív zeptá. Po souhlasu se fronta postaví znovu a běžící hry, u kterých se zbývající čas změní, se hned restartují s novým časem – doba, po kterou už běžely, se počítá.
- **Testy:** 6 nových testů (`test_price_target.py`, `test_live_retarget.py`), 570 celkem.

## [1.0.7] – 2026-12-20

### Přidáno – Celková doba do konce pro všechny tři režimy
- **Jeden čas konce pro všechno:** nový pruh *Celková doba do konce (všechny režimy)* nahoře v Přehledu řekne, jak dlouho potrvá, než Free Packages všechno přidá, každý achievement bude odemčený a každá hra dosáhne cílových hodin. Režimy běží vedle sebe, takže to není součet tří časů, ale chvíle, kdy skončí nejpomalejší režim – *úzké hrdlo*, uvedené hned vedle data.
- **Záměrně souběžně:** přidané hry přibývají naměřenou rychlostí Free Packages, hra s achievementy se nejdřív odemkne a potom idluje, Achievementy a Herní doba si drží vlastní limity a dělí se o 32 míst Steamu. Váš denní rytmus promění dobu běhu ve skutečné datum. Když nic neběží, ukazuje předem zaškrtnuté kroky Free Packages. Najetím myší uvidíte výpočet krok za krokem.
- **Testy:** 13 nových testů (`test_total_eta.py`, případů sdílených s programem ve Flutteru), 564 celkem.

## [1.0.6] – 2026-12-20

### Změněno – stránka Nastavení využívá šířku velkých obrazovek
- **Až tři sloupce:** v širokém okně (asi od 2100 px, např. obrazovka 32" přes celou plochu) ukazuje záložka Nastavení skupiny ve třech sloupcích, asi od 1300 px ve dvou, pod tím v jednom jako dřív. Která skupina je ve kterém sloupci, je pevně dané, takže nic neposkakuje.
- **Řádky se zalomí, místo aby se usekly:** řady tlačítek a polí, které se do užšího sloupce nevejdou, pokračují na dalším řádku a dlouhé nápovědy se zalamují podle šířky sloupce.
- **Testy:** 3 nových testů (`test_settings_layout.py`), 551 celkem.

## [1.0.5] – 2026-12-19

### Opraveno – „relace vypršela“, i když jste byli přihlášení
- **Konec falešného „relace vypršela“:** asi po 30 přidáních během několika minut odpovídal Steam na další tím, že je poslal na přihlašovací stránku – přitom přihlášení bylo v pořádku (kontrola pokaždé řekla *přihlášeno*). Aplikace to brala jako vypršelou relaci, obnovovala ji znovu a znovu a nakonec chtěla nové cookies. Teď přihlášení zkontroluje: přihlášeno, a přesto posláno na přihlašovací stránku = limit aktivací Steamu, takže začne obvyklá přestávka a relace zůstane na pokoji.

### Změněno – Free Packages jen přidává balíčky
- **Konec automatického řetězce:** *Spustit* ve Free Packages teď jen přidává balíčky – s přestávkou a, pokud je zapnutá, s nekonečnou smyčkou, která po přestávce načte další. Přepínače *Znovu načíst knihovnu*, *Odemykat achievementy* a *Idlovat herní dobu* jsou pryč: Achievementy a Herní doba se spouštějí na vlastních záložkách a Free Packages je už nepřebírá. Stará nastavení se vypnou sama.
- **Testy:** 7 nových testů (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 celkem.

## [1.0.4] – 2026-12-19

### Opraveno – Každé vydání obsahuje přesně svou verzi
- **Vydání sestaví správný commit:** každá úloha sestavení teď bere přesně ten commit, který ji spustil. Dřív si vzala to, na co `main` ukazoval při jejím startu, takže pull request sloučený během sestavení mohl skončit pod předchozím číslem verze, nebo se verze přeskočila (v1.0.0 tak zůstala bez souborů ke stažení).
- **Testy:** 3 nových testů (`test_release_workflow.py`), 541 celkem.

## [1.0.3] – 2026-12-19

### Opraveno – balíčky se přidávají v pořadí, které ukazuje seznam
- **Nejdřív se bere viditelný začátek:** s *Prohledání obchodu: nejnovější* a seznamem seřazeným podle achievementů bral program nejnovější tituly (často bez známého počtu achievementů, tedy hluboko v seznamu), zatímco začátek seznamu se ani nehnul. Teď bere balíčky přesně v pořadí, které seznam ukazuje: titul nahoře se zkontroluje, přidá a opustí seznam *Otevřené*, pak se posune další.
- **Testy:** 3 nových testů (`test_claim_follows_view.py`), 538 celkem.

## [1.0.2] – 2026-12-19

### Opraveno – Ukládání odolné proti pádu, oba programy najednou
- **Konec ztracených a napůl zapsaných souborů:** každý datový soubor (nastavení, hotové hry, historie bezplatných balíčků, mezipaměti, certifikát ovládání z telefonu …) se zapíše do dočasného souboru s jedinečným názvem, zkontroluje a teprve pak vymění. Pád, výpadek proudu nebo plný disk nechá předchozí verzi být.
- **Automatická oprava:** poslední dobrá verze zůstává jako `<file>.bak`. Poškozený soubor se z ní při startu obnoví, poškozený se uschová jako `<file>.corrupt` a program vám to řekne.
- **Python a Flutter zároveň:** ukládání zapisuje jen nastavení, která jste změnili, a nechává to, co mezitím změnil druhý program (stejné nastavení: platí pozdější uložení); seznamy hotových her se slučují.
- **Nepovedené uložení je vidět:** plný disk nebo chybějící právo zápisu teď dá jasnou zprávu místo tichého selhání.
- **V protokolu je skryto víc tajných údajů:** maskuje se i token a párovací kód ovládání z telefonu a klíč IsThereAnyDeal.
- **Vydání jen se zelenými testy:** vydání se sestaví až poté, co projdou všechny testy v Pythonu i Flutteru.
- **Dokumentace:** úvod README, banner a nadpisy opravené ve všech 17 jazycích; wiki *Data a soukromí* vysvětluje bezpečné ukládání.
- **Testy:** 35 nových testů (bezpečné ukládání, slučitelnost nastavení s programem ve Flutteru na společných testovacích datech, texty rozhraní, AppId instalátoru), 535 celkem.

## [1.0.1] – 2026-12-19

### Změněno – Design Alpha: seznam zkopírovaných souborů místo točícího se kolečka
- **Instalátor Design Alpha – živý seznam souborů:** na stránce Instalace teď instalátor Design Alpha ukazuje každý soubor, který právě zkopíroval, v seznamu, který se posouvá s ním, a s počitadlem (*123 souborů zkopírováno*). Kroužící kometa je pryč. Obyčejný instalátor je beze změny.
- **Testy:** Testy instalátoru aktualizovány, 500 celkem.

## [1.0.0] – 2026-12-19

### Opraveno – Předběžný přístup se nepoznal, špatná přestávka
- **Předběžný přístup se teď pozná:** 0.9.8 u Idle Medieval Tavern dál psala „žádné bezplatné SubID“. Důvod: každá stránka obchodu Steam nese stylové pravidlo, které zmiňuje nákupní rámeček, i když na stránce žádný není, a kontrola ho za něj považovala. Teď se počítá jen skutečný nákupní rámeček, takže seznam říká *předběžný přístup bez možnosti nákupu – novým hráčům se už neprodává*. Když `/api/appdetails` o aplikaci nic neví (hry stažené z prodeje), přečte se i samotná stránka obchodu místo „pro váš účet není stránka obchodu“.
- **Uzavřené playtesty:** Gridiron, NightSpawn a podobné stránky nabízejí jen *Požádat o přístup* – seznam teď říká *uzavřený playtest – jen přes „Požádat o přístup“ na stránce obchodu*.
- **O limitu rozhoduje Steam, ne naše počitadlo:** vlastní počitadlo (asi 30 za 90 minut) limit Steamu jen odhaduje; ruční přidání a druhá aplikace ho mohou předběhnout (ukazovalo 32/30, a přitom ruční přidávání ještě šlo). Když řekne „plno“, zkusí se další balíček i tak: když ho Steam přijme, rozhoduje od té chvíle Steam, dokud limit sám nenahlásí; teprve pak začne přestávka.
- **Testy:** 8 nových testů (`test_store_page_reason_real.py`), 500 celkem.

## [0.9.9] – 2026-12-19

### Změněno – Chytřejší instalátor, volitelný nový vzhled
- **Běžící program se nejdřív zavře:** před instalací instalátor pro Windows zkontroluje, jestli program běží ze své instalační složky, a zeptá se, jestli ho zavřít. Nejdřív ho zavře šetrně (jako kliknutím na X, aby idlování skončilo čistě), a důrazně, když po 6 sekundách ještě běží. Přenosné kopie jinde běží dál.
- **Zástupce na ploše při aktualizaci:** aktualizace teď ukazuje políčko *Ponechat zástupce na ploše*, zaškrtnuté, když zástupce na ploše máte. Zrušte zaškrtnutí a zástupce se odstraní. Společný instalátor dělá totéž pro oba programy.
- **Design Alpha:** další instalátor `…-Setup-Design-Alpha.exe` v novém tmavém vzhledu (obrázek na pozadí, uvítací stránka, plynulé objevení, animace při instalaci). Nainstaluje úplně stejný program.
- **Testy:** 5 nové testy instalátoru (`test_combo_installer.py`), 492 celkem; zkušební běh na Windows teď kontroluje i zavření a zástupce.

## [0.9.8] – 2026-12-19

### Změněno – Jasný důvod u každého titulu bez bezplatné licence
- **Jasné důvody místo „žádné bezplatné SubID“:** když stránka obchodu nenabízí nic k přidání, seznam teď řekne proč: *stojí peníze (17,49€, -75%)* u her, které jsou jen ve slevě nebo ve víkendu zdarma, *předběžný přístup bez možnosti nákupu – novým hráčům se už neprodává*, *staženo z prodeje*, *ještě nevyšlo (již brzy)*, *zdarma hrát jen přes klienta Steam* nebo *na stránce obchodu není možnost nákupu – staženo nebo se ve vašem regionu neprodává*. Placené tituly skončí ve skupině *stojí peníze* a po týdnu se zkontrolují znovu. Dřív přeskočené záznamy si nechají starý text, dokud nepoužijete *Zkusit přeskočené znovu*.
- **Testy:** 10 nových testů (`test_no_free_sub_reason.py`), 487 celkem.

## [0.9.7] – 2026-12-19

### Opraveno – Počitadla během hledání, okna na správném monitoru
- **Počitadla během hledání:** *Načteno / Celkem* ukazuje součet Steamu se znakem *~*, dokud nejsou načtené všechny stránky (Steam ho jen odhaduje), a *otevřené* počítá jen tituly, které už jsou načtené – stejné číslo jako záložka *Otevřené*, např. *10 530 otevřených · ~13 104 ještě nenačteno*. Dřív se ještě nenačtené tituly počítaly jako otevřené (23 634 místo 10 530). Řádek postupu zní *Načteno: 11 600 / ~24 704*.
- **Okna se otevírají na správném monitoru:** další okna (dialog načítání, historie, úklid licencí …) a hlášení se otevírají uprostřed nad oknem programu, na stejném monitoru. Dřív je Windows daly na hlavní monitor vlevo nahoru – s programem přes celou obrazovku na druhém monitoru to vypadalo jako pád.
- **Testy:** 8 nových testů (`test_dialog_place_and_counts.py`), 477 celkem.

## [0.9.6] – 2026-12-19

### Změněno – Zkusit chráněné achievementy znovu
- **Tlačítko se přestěhovalo:** *Zkusit chráněné znovu* už nestojí mezi záložkami Achievementů jako další záložka. Objeví se jen na záložce *Zkontrolováno – chráněno*, stranou a bez čísla: *🔁 Zkusit znovu ▾* otevře nabídku s *Všechny chráněné tituly (n)*. Jednotlivý titul vrátíte do *Otevřené* pravým tlačítkem › *🔁 Zkusit tento chráněný titul znovu*.
- **Testy:** 4 nových testů (`test_retry_protected_menu.py`), 469 celkem.

## [0.9.5] – 2026-12-19

### Změněno – Mezipaměť Free Packages je čitelná
- **Čitelné soubory mezipaměti:** `free_cache.json` (hledání Free Packages) a `appdetails_cache.json` (ceny, základní hry) se teď ukládají jako uklizený seznam: odsazené, jeden záznam na řádek, místo jednoho nekonečného řádku. Otevřete je v jakémkoli textovém editoru a můžete posouvat dolů. Stávající soubory budou čitelné při příštím uložení (jakékoli hledání nebo *🔄 Načíst znovu*). Program čte obě rozvržení.
- **Testy:** 3 nových testů (`test_readable_json.py`), 465 celkem.

## [0.9.4] – 2026-12-19

### Přidáno – Zkusit chráněné achievementy znovu, opravdové nové načtení Free Packages, zvýraznění řádku
- **Zkusit chráněné znovu:** záložky Achievementů mají nové tlačítko *🔁 Zkusit chráněné znovu (n)*, jako *Zkusit přeskočené znovu* ve Free Packages. Vrátí každý titul ze *Zkontrolováno – chráněno* do *Otevřené* a příští běh Achievementů ho zkontroluje znovu podle aktuálního seznamu Steamu. Achievementy, které Steam označuje jako chráněné (jen pro server), dál neodemkne žádný nástroj – nový pokus pomůže, když se hra aktualizovala nebo dřív něco selhalo.
- **🔄 Načíst znovu začne opravdu od nuly:** krátký dialog se zeptá, co vymazat: mezipaměť hledání (seznam, součet, počty achievementů), mezipaměť údajů o aplikacích (ceny, základní hry), automatická přeskočení (stojí peníze, chybí základní hra, žádný bezplatný balíček …) a na přání i vaše ruční přeskočení. Volba se zapamatuje. Už přidané tituly zůstávají vždy. Počitadla začnou na 0 a znovu rostou, zatímco se prohledává celý obchod. *⚡ Načíst VŠE* naopak všechno nechá a jen pokračuje tam, kde poslední hledání skončilo.
- **Zvýraznění řádku zmizí:** kliknutí kamkoli mimo seznam (nad něj, na tlačítko, do jiného seznamu) nebo na jeho prázdnou část teď zvýraznění řádku zruší. Výběr z nabídky pravého tlačítka ho ponechá.
- **Chyby aktualizace jsou zase vidět:** když se stažení aktualizace nepovedlo, okno teď ukáže chybové hlášení Steam Idle Automation, místo aby tiše spadlo.
- **Testy:** 12 nových testů (`test_retry_protected_reload.py`), 462 celkem.

## [0.9.3] – 2026-12-19

### Opraveno – Free Packages: základní hry zdarma, placené hry, tlačítko pro nový pokus
- **Nejdřív základní hra zdarma:** když DLC potřebuje základní hru, která je sama zdarma (zdarma ke hraní nebo rozdávaná s -100 %), přidá program nejdřív základní hru a potom DLC, místo aby DLC navždy přeskočil. Některé hry zdarma (např. *Simutrans*) lze přidat jen v klientu Steam – DLC to pak řekne a pravé tlačítko › *Přidat základní hru ve Steamu (klient)* otevře instalační okno Steamu (stačí ho zavřít, hra v knihovně zůstane).
- **Přeskočené se vracejí samy:** DLC, která čekají na základní hru, se vrátí do *Otevřené*, jakmile základní hru vlastníte.
- **Placené hry se už nezkoušejí:** hledání „zdarma“ na Steamu vypisuje i hry ve víkendu zdarma nebo ve zkušební verzi (např. *Battlefield 6* za 17,49 €). Teď se přeskočí jako *Stojí peníze*, ještě než program začne hledat licenci.
- **Opravené tlačítko pro nový pokus:** *Zkusit přeskočené znovu ▾* otevře nabídku: všechny přeskočené balíčky (kromě už vlastněných a ručně přeskočených) nebo jeden druh přeskočení, každý se svým počtem. Dřív vracelo jen „odmítnuté“ balíčky, takže to vypadalo, že nic nedělá. Přeskočení „stojí peníze“ se po týdnu kontrolují znovu.
- **Testy:** 13 nových testů (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Opraveno – DLC a mody bez základní hry
- **Základní hra se pozná správně:** kontrolují se teď i komunitní mody (např. *Turok 2: Rok Match*) – údaje obchodu Steam u nich základní hru neuvádějí, takže ji program čte ze stránky obchodu. Když je služba Steamu s údaji o aplikacích vytížená (asi 200 dotazů za 5 minut), zeptá se místo ní stránky obchodu, takže DLC už neproklouzne.
- **Samotné HTTP 500 už není „možná přestávka“:** Steam odmítá DLC bez základní hry prázdným HTTP 500. Program teď hned zkontroluje obchod; když základní hra chybí, balíček se přeskočí natrvalo (*potřebuje základní hru … – Steam přidání odmítl*) a do odhadu přestávky se nepočítá. Když Steam pošle vlastní větu, ukáže se doslova.
- **Přeskočené zůstane přeskočené:** balíčky uložené jako přeskočené se už po *Zkusit všechny odmítnuté znovu* neobjevují nahoře na záložce *Otevřené* se starým štítkem *Chyba*. Ruční přidání jednoho balíčku používá stejné kontroly.
- **Testy:** 13 nových testů (`test_dlc_base_game.py`), 437 celkem.

## [0.9.1] – 2026-12-19

### Přidáno – Spustit s počítačem a po restartu pokračovat
- **Automatické spuštění:** *Nastavení › Spustit s počítačem* přidá pro tuto edici položku po přihlášení (registr Windows *Run*, složka automatického spouštění v Linuxu, LaunchAgent v macOS; bez práv správce). Možnosti: *potom pokračovat v idlování* (zapnuto) počká, až Steam poběží, a k tomu rezervu (60 s, nastavitelné), a znovu spustí Herní dobu nebo Achievementy, pokud před restartem běžely; *minimalizovaně* (zapnuto). Tlačítko Zastavit poznámku smaže (`resume.json`, sdílený oběma edicemi); zavření okna ne, takže výpadek proudu ani restart kvůli aktualizaci Windows už dlouhý běh neukončí.
- **Testy:** 13 nových testů (`test_autostart.py`), 424 celkem.

## [0.9.0] – 2026-12-19

### Dokumentace – Kompletní wiki
- **12 stránek wiki v 17 jazycích:** instalace, první kroky, herní doba, achievementy, Free Packages, další nástroje, ovládání z telefonu, přehled nastavení (každé nastavení s výchozí hodnotou), data a soukromí, časté otázky a řešení potíží, příručka pro vývojáře.
- **Vždy aktuální:** každá změna funkce nebo nastavení aktualizuje wiki ve stejném pull requestu; nový test (`tests/test_wiki.py`) kontroluje, že každá stránka existuje ve všech jazycích a že odkazy ve wiki fungují.
- **V samotném programu se nic nemění.**

## [0.8.9] – 2026-12-19

### Opraveno – Free Packages pokračují po výpadku internetu
- **Konec falešných chyb:** když vypadne internet, balíčky se už neoznačí jako nepovedené („síťová chyba stránky obchodu“). Program pozná, že Steam není dosažitelný vůbec, ukáže „📡 Bez internetu 0:12:34“ a čeká.
- **Pokračuje samo:** kontroluje každých 10–60 sekund a pokračuje stejným balíčkem, jakmile je spojení zpátky; protokol řekne, kdy zmizelo a kdy se vrátilo. Výpadek se už nepočítá jako odmítnutí Steamem, takže nemůže předstírat přestávku ani sám přeskočit dobré balíčky.
- **Prohledání obchodu:** výpadek už nespotřebuje pokusy, které má hledání k dispozici – hledání se pozastaví a pokračuje tam, kde skončilo.
- **Testy:** 10 nových testů (`test_offline_resume.py`), 406 celkem.

## [0.8.8] – 2026-12-19

### Dokumentace – Wiki zatím stažená zpátky
- **Přišla moc brzy:** wiki z v0.8.7 je prozatím zase pryč, aby mohla nejdřív vyjít v0.8.9. Kompletní se vrátí ve v0.9.0.
- **V samotném programu se nic nemění.**

## [0.8.7] – 2026-12-19

### Dokumentace – Kompletní wiki
- **12 stránek wiki v 17 jazycích:** instalace, první kroky, herní doba, achievementy, Free Packages, další nástroje, ovládání z telefonu, přehled nastavení (každé nastavení s výchozí hodnotou), data a soukromí, časté otázky a řešení potíží, příručka pro vývojáře.
- **Vždy aktuální:** každá změna funkce nebo nastavení aktualizuje wiki ve stejném pull requestu; nový test (`tests/test_wiki.py`) kontroluje, že každá stránka existuje ve všech jazycích a že odkazy ve wiki fungují.
- **V samotném programu se nic nemění.**

## [0.8.6] – 2026-12-19

### Dokumentace – Pravidla komunity a wiki
- **Soubory pro komunitu:** nový kodex chování, průvodce pro přispěvatele, bezpečnostní zásady (jak soukromě nahlásit zranitelnost), prohlášení o přístupnosti a stránka podpory – všechno v 17 jazycích.
- **Šablony pro GitHub:** formuláře pro hlášení chyb a návrhy funkcí, odkaz na soukromá bezpečnostní hlášení a kontrolní seznam pro pull request.
- **Wiki:** úvodní stránka, instalace a časté otázky v 17 jazycích; stránky bydlí v `docs/wiki/` a při každém nahrání se samy kopírují do wiki na GitHubu.
- **V samotném programu se nic nemění.**

## [0.8.5] – 2026-12-19

### Přidáno – Přehled statistik
- **Nová stránka Statistiky:** tituly, hrané a nikdy nespuštěné, celková herní doba, průměr a medián na hranou hru, graf rozložení herní doby a vaše nejhranější hry. Achievementy: odemčené z celku, perfektní hry, rozehrané hry a průměrné dokončení.
- **Hodnota účtu jako na SteamDB:** hodnota vaší knihovny za běžnou, současnou a historicky nejnižší cenu (klíč IsThereAnyDeal), hodnota her, které jste nikdy nehráli, vaše celková cena za hodinu, kolik her se už zaokrouhlí na 0,00 €/h, a dva seznamy: nejdražší hodiny a hry těsně před 0,00 €/h. *Načíst ceny* stáhne ceny obchodu bez klíče API; vlastní ceny mají vždy přednost.
- **Testy:** 6 nových testů (`test_stats_dashboard.py`), 396 celkem.

## [0.8.4] – 2026-12-19

### Zabezpečení – Bezpečnější aktualizace a ovládání z telefonu
- **Ověřené aktualizace:** vestavěná aktualizace stahuje jen z GitHubu přes HTTPS, kontroluje součet SHA-256, který GitHub zveřejňuje pro každý soubor vydání, a soubor, který nesedí, odmítne – dřív než se instalátor spustí s právy správce. Stahuje se teď do čerstvé soukromé dočasné složky a název souboru už nemůže ukazovat mimo ni.
- **Ovládání z telefonu:** chybové odpovědi už neobsahují vnitřní text chyby (mohl prozradit názvy složek na PC) a seznam pokusů se špatným kódem má strop, aby mnoho hádajících adres nezaplnilo paměť.
- **Kontrola kódu prověřená:** prošli jsme všech 118 nálezů kontroly kódu GitHubu (CodeQL). Jsou to falešné poplachy: „nekontrolované“ cesty pocházejí z vašeho vlastního nastavení, z proměnných prostředí, testů a sestavovacích skriptů a programy se vždy spouštějí bez shellu. Jediný, u kterého stálo za to přitvrdit, je opravený: umístění AppImage v Linuxu se věří jen tehdy, když opravdu ukazuje na soubor `.AppImage`.
- **Testy:** 6 nových testů stahování aktualizací (špatný kontrolní součet, cizí servery, přesměrování, nebezpečné názvy souborů).

## [0.8.3] – 2026-12-19

### Přidáno – Cíl idlování „cena za hodinu“
- **Nový cíl pro každou hru:** místo jedné pevné cílové herní doby může každá hra běžet, dokud její cena za hodinu nedosáhne cíle (Nastavení › Cíl). Výchozí cíl 0,00 €: hra běží, dokud se cena ÷ hodiny nezaokrouhlí na 0,00 € (pod 0,005 €), např. 0,49 € → 98 h, 1,79 € → 358 h. Volitelný horní limit zabrání tomu, aby drahé hry potřebovaly tisíce hodin. Hry zdarma a hry bez ceny se vynechávají.
- **Čtyři zdroje ceny:** běžná cena na Steamu (výchozí), současná cena se slevou, historicky nejnižší cena na Steamu (IsThereAnyDeal, potřebuje vlastní bezplatný klíč; bez něj platí běžná cena) nebo jen vaše vlastní ceny. Ceny obchodu přicházejí bez klíče API a den se drží v mezipaměti v `prices_cache.json`.
- **Vlastní ceny:** pravé tlačítko na hře › *Nastavit vlastní cenu*, nebo import CSV (`AppID;price` nebo `name;price`). Vlastní cena má vždy přednost a ukládá se v `own_prices.json`, sdíleném oběma aplikacemi. Přehled ukazuje vlastní cíl každé hry (např. 12,3 / 98).
- **Testy:** 8 nových testů (`test_price_target.py`), 384 celkem.

## [0.8.2] – 2026-12-19

### Zabezpečení – Certifikáty z osvědčených knihoven
- **Už žádná vlastní kryptografie:** klíč a certifikát ovládání z telefonu teď vytváří balíček `cryptography` (OpenSSL) místo naší vlastní matematiky s křivkami.
- **Pro vás se nic nemění:** stejné soubory, spárované telefony fungují dál, otisk se změní, jen když je tak jako tak na řadě nový certifikát.
- **Spuštění ze zdrojového kódu:** `start.bat` / `start.sh` si `cryptography` nainstalují samy, když chybí; bez něj běží ovládání nešifrovaně a protokol to řekne.
- **Testy:** testy certifikátů přepsané (ověřené pomocí OpenSSL), 376 celkem.

## [0.8.1] – 2026-12-19

### Změněno – Chytřejší odhady času (ETA)
- **Free Packages po etapách:** odhad teď dělí otevřený seznam na očekávaná přidání a rychlá přeskočení (naučená z vašich běhů) a vychází ze skutečného limitu Steamu, asi 30 licencí za 90 minut (≈ 20 za hodinu), místo z nastavení vlastního počitadla aplikace. Potom přejde na vaši naměřenou rychlost; poslední dny váží víc než staré.
- **Denní rytmus:** program se učí, ve kterých hodinách opravdu běží. Čas konce je teď skutečné datum v kalendáři místo „kdyby PC nikdy nespalo“.
- **Vysvětlení po najetí myší:** ukažte na kartu s časem a uvidíte každou etapu: otevřené balíčky, očekávaná přidání a přeskočení, naměřenou rychlost, čistou dobu běhu, váš rytmus a realistické rozmezí (od – do).
- **Herní doba a achievementy:** zatímco běží Free Packages, karta ukazuje i to, jak dlouho to potrvá včetně her, které teprve přibývají. Achievementy se z hotových her učí dobu spuštění a sekundy na achievement (drobný lineární model – jeden umělý neuron).
- **Společný soubor pro učení:** oba programy teď čtou a zapisují stejný `eta_stats.json` (verze 2) a nechávají si navzájem data.
- **Testy:** 5 nových testů, 376 celkem.

## [0.8.0] – 2026-12-19

### Přidáno – Volitelný úklid knihovny, chytřejší úklid bezplatných licencí
- **Uklidit kolekce (volitelné):** nové tlačítko v nastavení vytvoří další kolekce Steamu podle pravidel, která zaškrtnete: hlavní žánr z obchodu, herní doba (nikdy / pod 1 h / 1–10 h / přes 10 h), nainstalováno na tomto PC, bezplatné licence / aplikace a 100 % achievementů. Samo od sebe se nestane nic. Vašich vlastních kolekcí a řazení se to nikdy nedotkne: aplikace zapisuje a odstraňuje jen kolekce, které sama vytvořila (označené předponou v názvu). Steam musí být zavřený, před každým zápisem vznikne záloha a *Obnovit zálohu* ji vrátí.
- **Úklid bezplatných licencí ví, co balíček je:** nový sloupec *Typ* (hra, demo, DLC, software, jiné) a sloupec *Achievementy*, přečtené z obchodu Steam a na 30 dní uložené v mezipaměti, a k tomu filtr podle typu, např. jen *Demo*.
- **Hry s achievementy jsou chráněné:** *Chránit hry s achievementy* je ve výchozím stavu zapnuté. Takové licence jsou šedé, nejdou vybrat a z odstranění se vynechají, takže hry zdarma s achievementy zůstanou a dema můžou jít.
- **Testy:** 12 nových testů (`test_collections_tidy.py, test_license_cleanup.py`), 371 celkem.

## [0.7.9] – 2026-12-19

### Opraveno – Příliš vysoké hodiny běžících her
- **Hodiny běžících her:** zatímco se hra idlovala, přičítal přehled celou dobu běhu k číslu ze Steamu. Jenže knihovna se obnovuje každých pár minut a číslo Steamu už část běhu obsahuje – běh se tak počítal dvakrát. Hra ukazovala např. 30,8 / 26 h, i když měla ve skutečnosti 25,9 h, a vypadalo to, že zastavení v cíli nefunguje. Samotné zastavení bylo vždy správně (každá hra běží jen do cíle + 6 min). Teď seznam ukazuje *hodiny na začátku + dobu běhu* (číslo Steamu má přednost, jen když je vyšší).
- **Testy:** 3 nových testů (`test_live_hours.py`), 348 celkem.

## [0.7.8] – 2026-12-19

### Přidáno – Správce uložených her
- **Uložené hry:** nové tlačítko v nastavení vypíše každou hru s uloženými pozicemi v cloudu Steamu na tomto PC (soubory, velikost, poslední změna). Vybrané hry nebo všechny zálohujete jako soubory ZIP do zvolené složky, ponecháte N nejnovějších na hru a obnovíte kteroukoli zálohu. Pozice na jiné PC přenesete zkopírováním složky se zálohami; tam ji vyberte a obnovte. Obě aplikace používají stejný formát ZIP.
- **Bezpečná obnova:** před každou obnovou se nejdřív zálohují současné soubory (tyto pojistné kopie se nikdy neprobírají), soubory, které v záloze nejsou, zůstanou na pokoji, nebezpečné cesty v ZIP se odmítnou a aplikace varuje, když Steam ještě běží.
- **Opraveno:** tlačítko *Otevřít* vedle složky s daty ukazovalo od v0.7.6 text tlačítka pro místo na disku.
- **Testy:** 12 nových testů (`test_savegames.py`), 345 celkem.

## [0.7.7] – 2026-12-19

### Zabezpečení – Šifrované ovládání z telefonu
- **HTTPS s vlastním certifikátem PC:** ovládání z telefonu teď běží šifrovaně (TLS). Program si při prvním startu vytvoří vlastní certifikát; oba programy ho sdílejí (`remote_tls_cert.pem` vedle `config.json`).
- **Připnutí:** QR kód nese otisk certifikátu. Aplikace v telefonu přijme jen tento certifikát, takže nikdo na stejné Wi-Fi nemůže poslouchat ani se vydávat za vaše PC. *Nastavení → Ovládání z telefonu* otisk ukazuje.
- **Nový certifikát – volba je na vás:** *nikdy*, *při každém startu programu* (výchozí) nebo *každých X dní/týdnů*. Spárované telefony nový převezmou samy, zajištěné tajemstvím z QR kódu – skenovat znovu není třeba.
- **Prohlížeč:** webové ovládání ukáže u každého certifikátu jednou varování (vlastní výroba, ne od autority); to je v pořádku. Šifrování lze vypnout.
- **Testy:** 11 nových testů, 344 celkem.

## [0.7.6] – 2026-12-19

### Přidáno – Místo na disku a instalace
- **Místo na disku a instalace:** nové tlačítko v nastavení otevře okno s každou složkou knihovny Steamu (volné místo a ukazatel zaplnění), každou nainstalovanou hrou podle velikosti s datem posledního hraní, tlačítkem *Otevřít složku* a tlačítkem *Odinstalovat ve Steamu* (odinstaluje Steam).
- **Zbytky:** mezipaměť shaderů a soubory z Workshopu her, které už nainstalované nejsou, a k tomu opuštěná stahování a dočasné složky, i s velikostmi. Vybrané zbytky jdou jen do koše (koš Windows, macOS i Linuxu) – nikdy se nemažou natrvalo a nikdy ne složka hry.
- **Testy:** 7 nových testů (`test_storage.py`), 333 celkem.

## [0.7.5] – 2026-12-19

### Přidáno – Seznam přání a alarm na slevy
- **Seznam přání:** nové tlačítko *Seznam přání …* na záložce Free Packages ukazuje váš seznam přání na Steamu s dnešními cenami, slevami a koncem každé akce – největší sleva první. Dvojklik otevře stránku obchodu.
- **Alarm na slevy:** nastavte nejmenší slevu (výchozí 50 %) nebo cenový limit, případně obojí, a jak často kontrolovat (hodiny, 0 = vypnuto). Nové nabídky se zapíšou do protokolu jednou pro každou cenu; když akce skončí, hra se zapomene, takže příští sleva se ohlásí znovu (`wishlist_alerts.json`). Funguje i bez přihlášení pro Free Packages – seznam přání musí být veřejný, nebo musí být zadaný klíč Web API.
- **Testy:** 8 nových testů (`test_wishlist.py`), 326 celkem.

## [0.7.4] – 2026-12-19

### Přidáno – Uplatnit mnoho klíčů Steam najednou
- **Uplatnit klíče:** nové tlačítko *Uplatnit klíče …* na záložce Free Packages otevře okno. Vložte jakýkoli text (e-mail, stránku balíku, seznam) – aplikace v něm najde každý klíč Steam a uplatní je na vašem účtu jeden po druhém, s odstupem několika sekund, přes přihlášení pro Free Packages.
- U každého klíče vidíte výsledek (uplatněno, už vlastníte, neplatný, už použitý, chybí základní hra, zamčeno pro region …). Když se dosáhne hodinového limitu Steamu, aplikace přestane a zbytek zůstane *čeká*. Soubor historie `keys_redeemed.json` uchovává klíče jen zkrácené (`ABCDE-*****-*****`).
- **Testy:** 8 nových testů (`test_key_redeem.py`), 318 celkem.

## [0.7.3] – 2026-12-19

### Přidáno – Vlastní steamclient64.dll Steamu
- **Vlastní knihovna Steamu:** kromě `steam_api64.dll` hry teď aplikace umí mluvit se Steamem přes vlastní `steamclient64.dll` klienta Steam (jako to dělá Steam Achievement Manager). Vždy odpovídá vaší verzi Steamu a nepotřebuje vůbec žádnou nainstalovanou hru.
- *Automaticky* (výchozí) dál používá `steam_api64.dll` některé hry a na vlastní knihovnu Steamu přejde, jen když žádnou nenajde. *Vždy vlastní od Steamu* (Nastavení) ji použije pokaždé.
- **Testy:** 8 nových testů (`test_steamclient.py`), 310 celkem.

## [0.7.2] – 2026-12-19

### Přidáno – Pauza, když hrajete sami
- **Pauza, když hrajete sami:** aplikace se každých 10 sekund podívá, které aplikace Steamu běží (registr Windows, v Linuxu registry.vdf). Když běží hra, kterou tahle aplikace nespustila, Herní doba, Achievementy i farmení karet se pozastaví – jejich hry skončí a ty přerušené se vrátí na začátek fronty i s dobou, po kterou už běžely.
- Jakmile je vaše hra asi 20 sekund zavřená, všechno samo pokračuje. Nástroje, které běží pořád (Wallpaper Engine, SteamVR, redistribuovatelné balíčky, běhová prostředí pro Linux), se nepočítají; další AppID přidáte do *Nepočítá se jako hraní*. Ve výchozím stavu zapnuto, lze vypnout v nastavení.
- **Testy:** 8 nových testů (`test_play_detect.py`), 302 celkem.

## [0.7.1] – 2026-12-19

### Přidáno – Farmit sběratelské karty
- **Farmit sběratelské karty:** nové tlačítko *Sběratelské karty* v zobrazení Herní doba přečte vaši stránku odznaků na steamcommunity.com (s přihlášením ze záložky Free Packages) a vypíše každou hru, které ještě zbývají karty, nejdřív ty s nejmenším počtem.
- *Spustit farmení* idluje až N takových her najednou (výchozí 4), každých pár minut (výchozí 20) se znovu podívá na stránku odznaků, zastaví hry, ze kterých už karty vypadly, a spustí další, dokud nezbývá nic. Vyloučené hry se vynechávají; farmení se s ostatními režimy dělí o limit 32 her Steamu.
- **Testy:** 10 nových testů (`test_card_farming.py`), 294 celkem.

## [0.7.0] – 2026-12-19

### Přidáno – Uklidit bezplatné licence
- **Uklidit bezplatné licence:** nové tlačítko *Uklidit bezplatné licence …* na záložce Free Packages vypíše bezplatné licence na vašem účtu Steam, které vám Steam dovolí odstranit – stejný seznam jako Steam › Účet › Licence – s hledáním a filtrem *jen ty, které přidala tato aplikace*.
- Vyberte řádky, potvrďte a odstraní se jedna po druhé s krátkou pauzou. Samo od sebe se neodstraní nic. Odstraněné balíčky už běh Free Packages ani hlídač znovu nepřidá; zpátky je získáte, jen dokud jsou ještě zdarma.
- **Testy:** 6 nových testů (`test_license_cleanup.py`), 289 celkem.

## [0.6.9] – 2026-12-19

### Přidáno – Hlídač časově omezeného rozdávání
- **Hlídač:** nový řádek na záložce Free Packages se každých pár hodin (kolik, určíte vy, 0 = vypnuto) zeptá obchodu Steam, které placené hry jsou právě se slevou 100 % – zdarma napořád – a ty nové sám přidá, dokud je aplikace otevřená. Tituly zdarma ke hraní se vynechávají.
- Respektuje váš limit aktivací, přeskakuje, co vlastníte, už jste přidali nebo přeskočili, a nálezy jen ohlásí, když je automatické přidávání vypnuté nebo nejste přihlášení. *Zkontrolovat teď* ho spustí hned; řádek ukazuje příští i poslední kontrolu. Ve výchozím stavu vypnuto; obě aplikace sdílejí soubor free_watch.json.
- **Testy:** 7 nových testů (`test_free_watch.py`), 283 celkem.

## [0.6.8] – 2026-12-19

### Přidáno – Přirozené odemykání achievementů
- **Odemykat přirozeně:** nový přepínač v nastavení odemyká nejdřív ty nejběžnější achievementy – seřazené podle toho, kolik hráčů na světě je má – takže se váš profil plní jako u skutečného hráče, ne ve vnitřním pořadí hry.
- **Náhodné pauzy:** vedle *Prodleva* je teď pole *až*. Když je větší než prodleva, má každá pauza mezi dvěma achievementy náhodnou délku někde mezi (např. 5–30 minut). Náhled i potvrzení to řeknou. Obojí je ve výchozím stavu vypnuté; staré chování zůstává stejné.
- **Testy:** 4 nových testů (`test_natural_unlock.py`), 276 celkem.

## [0.6.7] – 2026-12-19

### Přidáno – Zobrazení achievementů každé hry (odemknout nebo zamknout jednotlivé)
- **Pravé tlačítko na hře → Zobrazit achievementy:** okno vypíše každý achievement té hry se stavem, popisem, datem odemčení a tím, kolik hráčů na světě ho má. Hledání a filtr *Všechny / Odemčené / Zamčené* nechybí. Texty přicházejí v jazyce vašeho klienta Steam.
- **Odemkněte nebo znovu zamkněte přesně to, co vyberete** – s potvrzením, na Steamu se to uloží hned. Opětovné zamčení (jako Steam Achievement Manager) odstraní i datum odemčení. Chráněné achievementy 🔒 (měnit je smí jen server hry) se vynechávají. Automatické běhy dál na achievementy samy od sebe nesahají.
- **Jak to funguje:** pracovní proces má dva nové režimy, `--list-achievements` a `--unlock` / `--lock` s názvy achievementů; Steam ukazuje hru několik sekund jako běžící, zatímco se čte nebo ukládá.
- **Testy:** 8 nových testů (`test_achievement_view.py`), 272 celkem.

## [0.6.6] – 2026-12-19

### Přidáno – Free Packages: jen rozdávání, dema opravdu vypnutá
- **Jen rozdávání (−100 %):** nový filtr vynechá hry, které jsou zdarma vždy (zdarma ke hraní), a nechá jen časově omezené rozdávání – to, co vám po přidání zůstane navždy. Aplikace se obchodu Steam zeptá těsně před přidáním (odpovědi jsou týden v mezipaměti v `appdetails_cache.json`).
- **Dema opravdu vypnutá:** když je *Dema* vypnuté, poznají se teď podle údajů obchodu i dema, která hledáním Steamu proklouznou, a vynechají se také. Oba filtry balíčky jen skrývají a nikdy se neukládají jako přeskočené, takže po vypnutí je všechno zpátky.
- **Testy:** 5 nových testů (`test_cost_filter.py`), 264 celkem.

## [0.6.4] – 2026-12-19

### Zabezpečení – Přihlašovací cookies Steamu ve Správci přihlašovacích údajů Windows
- **Konec cookies v prostém textu:** ve Windows teď obě cookies Steamu pro Free Packages (`sessionid`, `steamLoginSecure`) bydlí ve Správci přihlašovacích údajů Windows (*Ovládací panely › Správce přihlašovacích údajů › Přihlašovací údaje systému Windows*, položka `SteamIdleAutomation/FreePackagesCookies`), zašifrované vaším přihlášením k Windows. V `config.json` zůstávají jen prázdná pole, takže zkopírovaná nebo synchronizovaná složka s daty už vaše přihlášení ke Steamu nenese.
- **Přestěhováno samo:** cookies, které v `config.json` nechala starší verze, se při příštím startu přestěhují tam a ze souboru se odstraní. Oba programy položku sdílejí, takže stačí přihlásit se jednou. Vypnutí *Ukládat cookies* ji smaže. macOS a Linux zatím zůstávají při starém.
- **Testy:** 7 nových testů (`test_credstore.py`), 259 celkem.

## [0.6.3] – 2026-12-19

### Přidáno – Chráněné achievementy a ochrana vrácení peněz
- **Chráněné achievementy se přeskakují:** některé achievementy může udělit jen vlastní server hry (Steam Achievement Manager jim říká *protected*). Aplikace je čte z místní mezipaměti Steamu (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), už se je nepokouší odemknout a hru počítá jako hotovou, když zbývají jen chráněné. Seznam je ukazuje jako `🔒 n`.
- **Ochrana vrácení peněz:** Steam vrací peníze za hru do 14 dnů od nákupu, pokud má odehráno méně než 2 hodiny. Hry, které aplikace vidí poprvé, teď zůstanou na pokoji, dokud neuplyne 14 dní nebo nemají 2 hodiny, takže vám idlování nikdy neukousne lhůtu na vrácení. Aplikace si pamatuje, kdy kterou hru viděla poprvé (`first_seen.json`, sdílený oběma programy); při úplně prvním startu se každá hra počítá jako stará, takže se nic nezdrží. Bezplatné licence se nepočítají a ruční spuštění hry funguje dál. Nastavení: *Ochrana vrácení peněz* (zapnuto), dny i hodiny lze upravit.
- **Testy:** 8 nových testů (`test_refund_protected.py`), 252 celkem.

## [0.6.2] – 2026-12-19

### Přidáno – Free Packages: kontroly před přidáním
- **Vlastněné hry přímo z vašeho účtu Steam:** jediný dotaz na Steam (`/dynamicstore/userdata`) vypíše každou aplikaci a každý balíček, které vlastníte, a k tomu seznam přání a seznam ignorovaných. Balíčky, které už máte, se ani nezkoušejí. Nastavení: *Vlastněné podle účtu Steam* (zapnuto).
- **Předběžná kontrola:** před přidáním se aplikace zeptá obchodu Steam, jestli je balíček DLC nebo soundtrack, k němuž nevlastníte základní hru, nebo jestli pro váš účet nemá stránku obchodu (zámek regionu, odstraněno). Takové se hned přeskočí a uloží i s důvodem, takže nestojí žádnou z asi 30 aktivací za 90 minut. Odpovědi jsou týden v mezipaměti (`appdetails_cache.json`). Nastavení: *Předběžná kontrola* (zapnuto).
- **Nové filtry:** *Vynechat ignorované hry* (zapnuto) a *Jen seznam přání* (vypnuto). Balíčky jen skrývají a neukládají se jako přeskočené, takže po vypnutí je všechno zpátky.
- **Testy:** 9 nových testů (`test_store_userdata.py`), 244 celkem.

## [0.6.1] – 2026-12-19

### Přidáno – Přenosné verze pro Linux a macOS
- **AppImage pro Linux:** každé vydání teď má `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` a `…-linux-arm64-Portable.AppImage` – jeden soubor, `chmod +x`, dvojklik. Nic se neinstaluje; `.tar.gz` a `.deb` zůstávají jako dřív.
- **Přenosný ZIP pro macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` obsahuje stejnou ad hoc podepsanou `SteamIdleAutomation.app` jako `.dmg` a k tomu krátkou poznámku *First Launch*. Rozbalte ho, uložte kamkoli a spusťte (poprvé: pravé tlačítko → *Otevřít*).
- **Složka s daty vedle AppImage:** AppImage běží z dočasné složky, která je při každém startu jiná. Program teď za vlastní složku bere tu, ve které leží soubor `.AppImage`, takže funguje *Datová složka → Vedle programu* i `libsteam_api.so` položená vedle něj.
- **Zkontrolováno v každém pull requestu:** nová kontrola sestaví a krátce vyzkouší AppImage (x86_64 + ARM64) i ZIP pro macOS. 4 nové testy (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Opraveno – Free Packages: skutečný limit Steamu a jasná chybová hlášení
- **Konec smyčky nového přihlašování:** HTTP 403 od Steamu teď znamená *tento balíček je pro váš účet blokovaný* (zámek regionu nebo vyřazený), ne *odhlášeno*. Dřív jediný takový balíček (např. SubID 105502) přiměl aplikaci obnovit přihlášení tisíckrát. Nouzová brzda navíc řetězec zastaví po 3 obnoveních relace během 10 minut.
- **Skutečný limit Steamu:** asi 30 bezplatných licencí za 90 minut, ne 50 za hodinu. Aplikace počítá vlastní aktivace (společně pro oba programy) a sama se pozastaví dřív, než Steam odmítne. Nastavení: *Limit Steamu: max. aktivací* a *za (min)*, 0 = vypnuto, volně nastavitelné. Nové instalace začínají na 30 / 90; stávající si nechají 50 / 60, dokud to nezměníte.
- **Všech 84 výsledkových kódů Steamu:** každá odpověď se nejdřív třídí podle čísla (vlastněno, limit, chybí základní hra, nedostupné, dočasné, účet) a sloupec poznámky ukazuje zprávu Steamu v jazyce aplikace – doslova, když Steam pošle chybovou stránku. Balíčky, které potřebují základní hru nebo mají zámek regionu, se přeskočí hned, místo aby se zkoušely znovu.
- **Menší protokol:** po 10 MB se soubor protokolu přejmenuje na `.1` (zůstávají nejvýš 3 staré soubory).
- **Limity protokolu podle vás (záložka Protokol):** rozdělujte protokol při jakékoli velikosti nebo nikdy, ponechte libovolný počet starých částí (0 = všechny, nejstarší jde první). Nápověda vysvětluje, že bez dělení se nic nemaže samo a místo uvolní jen „Vyprázdnit soubor“. „Vyprázdnit soubor“ teď odstraní i staré části; úroveň protokolu se přestěhovala z Nastavení na záložku Protokol.
- **Testy:** 21 nových testů (`test_claim_limits.py`), 231 celkem.

## [0.5.9] – 2026-12-18

### Přidáno – vyhledávací pole v každém sloupci
- **Hledání podle sloupců:** každá tabulka má teď řadu vyhledávacích polí přímo u záhlaví sloupců – pište do *Název*, *AppID*, *Herní doba*, *Stav* … a zůstanou jen řádky, které odpovídají. Více polí funguje společně.
- **Malý jazyk hledání:** prostý text (na velikosti písmen a pořadí slov nezáleží), `!demo` shody skryje, `>20`, `<5`, `>=`, `<=`, `=` a `5..10` porovnávají první číslo v buňce (hodiny, %, achievementy), `a | b` najde jedno nebo druhé. *Esc* pole vyprázdní; aktivní pole jsou zvýrazněná.
- **Kde:** tabulka knihovny (⏱ Herní doba / 🏆 Achievementy) a tabulka 🎁 Free Packages. Běžící hry se aktualizují i s nastaveným filtrem; sloupec *#* si nechává pozici z celého seznamu.
- **Testy:** 10 nových testů (`test_column_filter.py`), 209 celkem.

## [0.5.8] – 2026-12-18

### Přidáno – Společný instalátor pro Windows
- **Jeden instalátor pro oba programy:** nový `SteamIdleAutomation-v…-Combo-Setup.exe` nainstaluje Python/Tkinter i Flutter/Dart najednou. Každý program má dál vlastní název, složku, položku v nabídce Start, odinstalaci i kontrolu aktualizací – společný instalátor jen spustí oba obyčejné jeden po druhém, potichu.
- **Zároveň aktualizuje:** když ho spustíte znovu, aktualizuje programy, které už nainstalované jsou, v jejich složce a pro stejné uživatele. Stránka *Připraveno* ukazuje, co se stane, např. *aktualizace 0.5.7 → 0.5.8* nebo *nová instalace*.
- **Vyberte si:** zaškrtnuté jsou oba; ten, který nechcete, odškrtněte. Ikony na ploše a *Spustit po instalaci* jsou volitelné.
- **Každý instalátor zároveň aktualizuje:** instalátory Python/Tkinter i Flutter/Dart si teď všimnou stávající instalace a ptají se jen na to, co je třeba – už žádná licence, složka, nabídka Start ani stránky úloh. Složku, zástupce i způsob instalace ponechají, běžící program zavřou a před aktualizací na místě ukážou *Aktualizace 0.5.7 → 0.5.8*. Nastavení a postup zůstávají.
- **Zkontrolováno v každém pull requestu:** test na Windows sestaví společný instalátor s náhradními instalátory, spustí ho dvakrát (instalace, aktualizace) a ověří dva oddělené programy ve dvou složkách.

## [0.5.7] – 2026-12-18

### Přidáno – Ovládání z telefonu
- **Ovládejte z telefonu:** *Nastavení → Ovládání z telefonu*. Zapněte ho, naskenujte QR kód a prohlížeč v telefonu ukáže přehled: postup, zbývající čas, běžící hry a spuštění či zastavení ⏱ Herní doby, 🏆 Achievementů a 🎁 Free Packages.
- **Jako aplikace na ploše telefonu:** iPhone *Sdílet → Přidat na plochu*, Android *Nainstalovat aplikaci*. Tmavý vzhled Steamu, anglicky a německy.
- **Seznamy a jednotlivé hry:** Herní doba, Achievementy a Free Packages s hledáním a filtry; spusťte nebo zastavte hru klepnutím; změňte počet her najednou; čtěte protokol.
- **Upozornění:** běh začal, skončil nebo byl zastaven, hra dosáhla cíle, balíčky přidány.
- **Bezpečné:** ve výchozím stavu vypnuto. Každý požadavek potřebuje párovací kód s 8 znaky; 10 špatných kódů adresu na minutu zamkne; *Nový kód* odpojí všechny telefony. Achievementy se spustí jen po potvrzení v telefonu. Na cestách: Tailscale.
- **Jedno ovládání pro oba programy:** Python/Tkinter i Flutter/Dart poskytují stejnou stránku a stejné API.
- **Připraveno pro nativní aplikaci:** zdokumentované API s verzemi (`docs/REMOTE_API.md`) se seznamem schopností, proudem událostí pro upozornění a formátem QR, který umí přečíst aplikace.
- **Testy:** 13 nových testů (`test_remote_server.py`), 191 celkem.

## [0.5.6] – 2026-12-18

### Opraveno – Jeden seznam v pořadí spouštění a záložky stavu pro Achievementy
- **Na začátku žádné skryté hry:** s cílovou herní dobou rozhodují o tom, co je hotové, jen skutečné hodiny Steamu. Hry zapsané v `done.json` z dřívějšího běhu se ukazovaly jako otevřené, ale na začátku se tiše přeskočily (například 30 her s 25,x z 26 h).
- **Jeden seznam, zpracovaný shora dolů:** v ⏱ Herní době mají běžící, čekající i otevřené hry společný seznam ve zvoleném pořadí. Běžící hra už neskáče do bloku nahoře; sedí tam, kam ji řadí její hodiny, a živě stoupá.
- **Záložky Achievementů:** *Všechny / Otevřené / Hotové / Zkontrolováno – chráněno / Přeskočené* nad tabulkou, jako záložky Free Packages. Nahrazují samostatné okno *Zobrazit seznam*.
- **Free Packages:** odkaz *Přeskočené* otevře záložku *Přeskočené* místo samostatného okna; *Zkusit odmítnuté znovu* je vedle záložek.
- **Testy:** 178 celkem.

## [0.5.5] – 2026-12-18

### Přidáno a opraveno – Pořadí herní doby a spolehlivé zastavení v cíli
- **Pořadí pro ⏱ Herní dobu:** nové pole *Pořadí* nad tabulkou: *nejdřív nejméně zbývajícího času* (výchozí – začínají hry nejblíž cíli), *nejdřív nejvíc zbývajícího času*, *název A → Z / Z → A* a *náhodně* (s tlačítkem *Zamíchat znovu*). Řadí stejně tabulku i frontu a ukládá se jako `playtime_order`.
- **Čekající hry se ukazují ve skutečném pořadí spouštění:** tabulka je vypisovala podle názvu, takže další hry vypadaly náhodně. Hra, která začne jako další, je teď vždy nahoře.
- **Nové hry drží pořadí:** hry, které najde automatická obnova, se zařadí do zvoleného pořadí, místo aby se přidaly na konec.
- **Nikdy za cíl:** čekající hry dostanou při každé obnově čerstvou herní dobu, takže hra, která si hodiny přidala jinde, se už nespustí se starým, příliš dlouhým zbývajícím časem. Hry, které už cíle dosáhly, vypadnou a nikdy se nespustí.
- **Testy:** 12 nových testů (`test_playtime_order.py`), 175 celkem.

## [0.5.4] – 2026-12-18

### Opraveno – zase se najde celá knihovna (přes 1 500 titulů místo ~600)
- **Nový formát mezipaměti Steamu:** novější klienti Steam už nedrží místní seznam aplikací v jednom souboru (`appcache/appinfo.vdf`), ale ve 256 malých souborech (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Aplikace tento formát neznala, nenašla žádné místní tituly a ukazovala jen to, co vrací Steam Web API (asi 600 vlastněných a hraných her). Bezplatné licence, nehrané hry zdarma, nástroje a software z místního klienta Steam jsou zpátky.
- Starší klienti Steam s jedním souborem fungují dál.
- **Testy:** 2 nových testů, 163 celkem.

## [0.5.3] – 2026-12-18

### Přidáno – samostatný program s vlastním názvem, seznamem změn a kontrolou aktualizací
- **Jasný název všude:** titulek okna, *Aplikace a funkce* ve Windows, nabídka Start i zástupce na ploše teď říkají *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Staří zástupci jménem *(Python)* se při aktualizaci nahradí.
- **Vlastní seznam změn:** tento soubor. Program Flutter/Dart má svůj (`CHANGELOG-Flutter.md`).
- **Kontrola aktualizací:** při startu aplikace hledá novější vydání a ukáže jen změny tohoto programu. *Aktualizovat teď* stáhne a spustí jeho vlastní instalátor; přenosné kopie otevřou stránku ke stažení. Nastavení: *Při startu hledat novější verzi* a *Hledat aktualizace teď*.
- **Nové názvy souborů:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testy:** 7 nových testů (`test_updater.py`), 161 celkem.

## [0.5.2] – 2026-12-16

### Opraveno – čisté balíčky pro Windows, skutečné počty achievementů a správné číslo verze
- **Python a Flutter se už navzájem nepřepisují:** oba instalátory pro Windows používaly stejné AppId, stejnou složku i název zástupce, takže instalace jednoho nahradila druhý a zástupce mohl spustit špatnou aplikaci. Edice v Pythonu teď má vlastní AppId, složku a zástupce *Steam Idle Automation (Python)*; edice ve Flutteru se instaluje jako *Steam Idle Automation (Flutter)* a staré zbytky Pythonu ze své složky odstraní.
- **Jasné názvy souborů:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` a `…-Python-Portable.exe`.
- **Počty achievementů se načtou pro celou knihovnu:** aplikace ve Flutteru se ptala Steamu na každou hru zvlášť (asi 1 800 dotazů najednou); Steam většinu přibrzdil a ty hry zůstaly *otevřené (?)*. Teď se ptá na 100 her v jednom dotazu jako aplikace v Pythonu, přibrzděné dotazy opakuje s rostoucím odstupem a hry bez achievementů (dedikované servery, nástroje) jako takové pozná.
- **Správná verze všude:** titulek okna a postranní panel ukazovaly napevno *v2.2* / *v2.3*; verze teď pochází z jediné konstanty.
- **Testy:** 2 nových testů ve Flutteru (`ach_counts_test.dart`), 43 celkem.

## [0.5.0] – 2026-12-15

### Přidáno – Aplikace v Pythonu: pořadí seznamu, záložky stavu a klikací dlaždice pro Free Packages
- **Pořadí seznamu** se stejnými 8 volbami jako v aplikaci ve Flutteru: achievementy (nejdřív nejvíc / nejméně), název A–Z / Z–A, AppID (nejdřív nejnovější / nejstarší), stav a náhodně. Přeřadí jen to, co už je načtené – žádné nové prohledání obchodu.
- **Záložky stavu** nad tabulkou Free Packages: *Všechny*, *Otevřené*, *Přidané* a *Přeskočené*, každá se svým počtem.
- **Klikací dlaždice:** *Shody* ukážou všechny, *Přidané* skočí na přidané, *Zbývající čas* na otevřené.
- **Samostatné pořadí prohledání obchodu** (relevance, nejnovější, nejlepší recenze) uložené jako `free_store_sort_by`. Staré nastavení se přestěhuje samo, takže obě aplikace teď čtou `free_sort_by` stejně (pořadí seznamu).
- **Ukládání nechává nastavení druhé aplikace:** aplikace v Pythonu už při ukládání `config.json` nezahazuje klíče, které zná jen aplikace ve Flutteru.
- **Testy:** 8 nových testů (`test_free_view.py`), 154 testů v Pythonu celkem.

## [0.4.1] – 2026-12-14

### Opraveno
- **Kliknutí skrz tlačítko zavření maximalizovaného okna ve Windows 10/11 s HiDPI a více monitory (`src/steam_idle/app.py`):**
  - Zapnuto nativní **rozpoznávání DPI pro každý monitor V2** ve Windows (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` s náhradní cestou) ještě před vytvořením `tk.Tk()`; rozměry okna a výšky řádků tabulek se čistě škálují přes `get_ui_scale()`. Tím zmizel nesoulad Windows 10/11 při různém DPI, kdy kliknutí na **X** vpravo nahoře u maximalizovaného okna mohlo projít skrz a zavřít maximalizované okno za ním (např. prohlížeč), a na displejích 4K/HiDPI je rozhraní navíc ostré.
  - Přidána pojistka proti opětovnému vstupu (`_closing`) a `root.destroy()` odložené o 50 ms v `on_close()`, aby Windows vždy dokončily cyklus událostí `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` na našem okně dřív, než zmizí.

## [0.4.0] – 2026-12-14

### Přidáno a vylepšeno
- **Free Packages předávají hry živě do Herní doby a Achievementů (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Každý balíček, který vlákno **🎁 Free Packages** úspěšně přidá – ať z průběžného řetězce dávek, ze zkoušky předčasného konce přestávky, nebo přidáním jednoho balíčku pravým tlačítkem – se teď předá **okamžitě v reálném čase (0 ms)** přímo do `self.games` a do přehledů **⏱ Herní doba** i **🏆 Achievementy**, počitadel a časů (i když Herní doba a Achievementy nepracují, bez čekání na ruční načtení nebo na mezipaměť Steam Web API).
  - Běžící plánovače **⏱ Herní doby** a **🏆 Achievementů** dostanou nově přidanou hru přímo do živé fronty (a dodrží zvolené pořadí Achievementů); plánovače v **⏸ pohotovosti** se samy probudí po krátké prodlevě 2,5 s, aby místní klient Steam novou licenci zaznamenal dřív než `SteamAPI_Init`.
  - `_merge_live_library()` drží čerstvě předané hry i přes opožděné odpovědi Steam Web API, takže nově přidaná hra nikdy neblikne pryč, a importy jen s SubID si samy naplánují srovnání knihovny na pozadí.

## [0.3.9] – 2026-12-14

### Přidáno a vylepšeno
- **Tmavý titulkový pruh ve Windows 10/11, který zůstane tmavý i bez zaměření (`src/steam_idle/app.py`):**
  - Na hlavní okno i každý dialog (`tk.Toplevel`) se použijí nativní atributy DWM ve Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`), takže zmizel zářivě bílý pruh nahoře, když okno ztratilo zaměření.
- **Čistý výběr v rozbalovacích seznamech bez ulpělého modrého zvýraznění (`src/steam_idle/app.py`):**
  - Barvy `selectbackground` / `selectforeground` pro `TCombobox` teď ladí s tmavým vzhledem polí a označení textu se po `<<ComboboxSelected>>` samo zruší v každém rozbalovacím seznamu (pořadí Achievementů, řazení Free Packages, Nastavení, úroveň protokolu atd.).
- **Spustit a přidat jednu položku pravým tlačítkem ve všech 3 režimech (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Herní doba:** pravé tlačítko na kterékoli hře → **▶ Idlovat teď tuto hru** (spustí běh jen s touto hrou, nebo ji přes `enqueue_games(..., front=True)` posune úplně dopředu v běžící frontě herní doby).
  - **🏆 Achievementy:** pravé tlačítko na kterékoli hře → **🏆 Odemknout teď achievementy této hry** (začne hned, nebo ji posune dopředu v běžící frontě achievementů).
  - **🎁 Free Packages:** pravé tlačítko na kterémkoli balíčku → **➕ Přidat teď tento balíček** (podle potřeby zjistí SubID, přidá přímo na pozadí, aktualizuje živou tabulku i `claimed_free.json` a probudí běžící Herní dobu a Achievementy).

## [0.3.8] – 2026-12-14

### Přidáno – První stabilní vydání pro více systémů (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 a ARM64)
- **Plná podpora macOS Apple Silicon (ARM64) a Linuxu (x86_64 + ARM64):**
  - **Hledání Steamworks na všech systémech (`src/steam_idle/steamworks.py`):** sám najde a ověří nativní knihovny Steamworks podle systému a architektury procesoru — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (čistě sestoupí do stromů `.app` a Unity `.bundle`) a **Linux** ELF64 (`x86_64` a `aarch64`) `libsteam_api.so`.
  - **Složky Steamu, nastavení a úklid na všech systémech (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Sám najde Steam na **macOS** (`~/Library/Application Support/Steam`) i na **Linuxu** (nativní `~/.steam/steam`, `~/.local/share/Steam` a k tomu instalace přes **Flatpak** a **Snap**).
    - Nativní cesty k nastavení podle systému (`~/Library/Application Support/Steam Idle Automation` na macOS, `$XDG_CONFIG_HOME/steam-idle-automation` na Linuxu, `app_dir()` s ohledem na balík `.app` na macOS).
    - Rozpoznání klienta Steam na všech systémech (`pgrep`) a šetrné **Restartovat Steam** na macOS (`Steam.app`) i Linuxu (nativní a Flatpak).
    - Rozšířené hledání Chromia, Chromu, Edge, Brave a Vivaldi pro miniprohlížeč na macOS a Linuxu a bezpečný úklid starých profilů v systémech POSIX.
  - **Vyladěné rozhraní Tkinter na macOS a Linuxu (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Nativní pravé tlačítko na macOS (`<Button-2>` a `Ctrl+Click`), plynulé posouvání touchpadem na macOS a kolečkem myši v Linuxu X11 (`<Button-4>`/`<Button-5>`) všude, písma odpovídající systému, ikony okna v PNG (`root.iconphoto`), hlášení `dll_missing` nezávislá na systému a spustitelný `start.sh` pro start ze zdrojového kódu.
- **Automatické sestavení pro více systémů a CI na 4 systémech (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Generátor ikon čistě ze standardní knihovny, který vytváří `assets/icon.ico`, `assets/icon.png` (256×256) a pro Apple `assets/icon.icns` (16–512 px).
  - Každé vydání teď sestaví, krátce vyzkouší a zveřejní **8 souborů** na 4 nativních strojích GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` a `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc podepsaný balík `.app` + symbolický odkaz `Applications` + poznámka k prvnímu spuštění)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (přenosná verze + `install.sh` / `uninstall.sh` / `.desktop`) a `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (přenosná verze + `install.sh` / `uninstall.sh` / `.desktop`) a `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP se zdrojovým kódem a balíček GHCR:** `steam-idle-automation-0.3.8.zip` a `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Opraveno
- **Tabulka Achievementů a fronta teď sedí 1:1 (po kliknutí na Spustit nic neposkočí) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Hry už zapsané v `achievements_done.json`, kterým zbývaly achievementy chráněné serverem nebo patřící k DLC (např. `244 / 1001`), se dřív před kliknutím na Spustit ukazovaly nahoře v tabulce **🏆 Achievementy** jako **`○ otevřené`** — a po kliknutí se přeskočily, takže celý seznam skočil na úplně jiné hry a při zastavení zase zpátky.
  - Tyto už zpracované tituly teď mají vlastní jasný stav **`✔ zkontrolováno (chráněno)`** (`ROW_CHECKED`) hned pod opravdu otevřenými, takže otevřené řádky před spuštěním odpovídají `select_achievement_games()` 1:1 (přesně ve zvoleném pořadí) a při spuštění ani zastavení neskáčou a karta **Hotovo** odpovídá přesnému zbývajícímu počtu.
- **Nabídka pravého tlačítka v tabulce přehledu (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Pravé tlačítko na hře **`✔ zkontrolováno (chráněno)`** / **`✔ hotovo`** v **🏆 Achievementech** nabízí **↻ Zkontrolovat achievementy znovu** (odstraní ji z `achievements_done.json` a při běžících Achievementech ji živě zařadí), vedle **🌐 Otevřít stránku v obchodě Steam** a **📋 Kopírovat AppID**.

## [0.3.6] – 2026-12-14

### Přidáno
- **Nastavitelné pořadí odemykání i přehledu Achievementů (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nový rozbalovací seznam **Pořadí** přímo nad tabulkou **🏆 Achievementy** (a sladěný v **Nastavení → Doplňky**), uložený jako `achievements_order` v `config.json`, se **7 způsoby řazení**:
    - **📈 Postup (nejblíž 100 %)** *(výchozí)*
    - **🏆 Nejdřív nejvíc achievementů (sestupně)** — od her s nejvíc trofejemi k těm s nejméně
    - **🏆 Nejdřív nejméně achievementů (vzestupně)**
    - **🎯 Nejdřív nejvíc zbývajících achievementů**
    - **🔤 Název (A → Z)** a **🔤 Název (Z → A)**
    - **🎲 Náhodně** — při obnovování stálé, s vlastním tlačítkem **🔀 Zamíchat znovu**, které kliknutím vytvoří nové náhodné pořadí
  - **Přeřazení živé fronty a přesně sladěná tabulka:** změna pořadí (nebo kliknutí na **🔀 Zamíchat znovu**) hned aktualizuje tabulku přehledu, náhled fronty i **právě běžící** frontu Achievementů (`Scheduler.reorder_pending`), aniž by přerušila aktivní hry; nově přidané a nalezené hry se samy zařadí do zvoleného pořadí a čekající řádky se ukazují přesně v pořadí zpracování.

## [0.3.5] – 2026-12-14

### Opraveno
- **Nepovedené náhodné zkoušky během přestávky se hned vrátí na své místo (žádné zaseknuté zelené řádky) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Náhodné zkoušky v `run_deep_sanity_probe()` dřív vyslaly `CLAIM_CLAIMING` (a balíček zeleně připnuly nahoru v seznamu **🎁 Free Packages**) a po neúspěchu ho nikdy nevrátily, takže se odmítnuté náhodné zkoušky napříč přestávkami natrvalo hromadily nahoře v seznamu.
  - Nepovedené náhodné zkoušky (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) i nepovedené zkoušky na pozadí během přestávky z hloubi katalogu teď hned vyšlou `"waiting"`, takže každý odmítnutý balíček skočí zpátky přesně na své původní místo (`○ Čeká`) a nepřipne se nahoru.
  - Odstraněn souběh mezi pracovním vláknem a oknem v `_upsert_free_row(..., update_state=False)`, takže čekající překreslení `CLAIM_CLAIMING` už nemůže přepsat stav, který vlákno mezitím vrátilo na `"waiting"`; po přestávce nebo při zastavení řetězce se vyčistí i zbylé stavy `CLAIM_CHECKING` / `CLAIM_CLAIMING`.
- **Jasnější barvy stavu v tabulce Free Packages (`src/steam_idle/app.py`):**
  - **Teplá jantarová (`#f0b429`)** teď patří rozběhnutým požadavkům (`⏳ Kontroluje se…` / `▶ Přidává se…`), zatímco **zelená (`#a4d007`)** je vyhrazená jen balíčkům, které byly **opravdu přidané** (`✔ Přidáno`) — rozběhnuté zkoušky tak nevypadají jako přidané balíčky.

## [0.3.4] – 2026-12-14

### Vylepšeno
- **Náhodná zkouška z celého katalogu proti shlukům 3 a více blokovaných bezplatných balíčků (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Než program po 3 odmítnutích Steamu za sebou (`HTTP 500`) přejde do přestávky 50/h, vyzkouší teď až **2 čerstvé náhodné balíčky** z **celého** zbývajícího katalogu (při každém pokusu úplně nový, nikdy ne už zkoušený).
  - Když náhodný balíček projde (`CLAIM_OK`), je na 100 % dokázané, že Steam v přestávce **není**: všechny 3 neúspěchy za sebou se hned započítají do limitu 3× pro automatické přeskočení a přidávání pokračuje bez falešné přestávky — i když na samém začátku katalogu stojí za sebou 3, 10 nebo víc balíčků se zámkem regionu nebo věku (a i když náhodná zkouška č. 1 smolně trefí další blokovaný!).
  - Automatické zkoušky během přestávky také vybírají náhodně z celého zbývajícího katalogu, takže žádný shluk na začátku nemůže zdržet předčasné rozpoznání konce přestávky.
- **Čistší souhrn nastavení v `debug_log.py`:** zpřesněn regulární výraz pro skrývání `sessionid=` / `steamLoginSecure=`, takže už vyčištěné zástupné texty jako `free_sessionid=<set len=24>` se nepřepisují dvakrát a každá skutečná hodnota zůstává skrytá.

## [0.3.3] – 2026-12-14

### Přidáno
- **Ruční přeskočení z nabídky pravého tlačítka pro Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Pravé tlačítko na kterémkoli řádku v **🎁 Free Packages** ho hned vybere a otevře tmavou nabídku ve stylu Steamu s **⏭ Přeskočit balíček** (nebo **↻ Zrušit přeskočení**, když už je přeskočený), **🌐 Otevřít stránku v obchodě Steam** a **📋 Kopírovat AppID / SubID**.
  - **Funguje živě i během přestávky:** ruční přeskočení se bezpečně mezi vlákny předá přímo do běžícího řetězce Free Packages i do smyčky zkoušek, takže se zaseknutý balíček přeskočí hned při další zkoušce, bez zastavení a restartu.
  - **Vlastní kategorie „👤 Ručně přeskočeno“ (`SKIP_CAT_MANUAL`):** ukládá se do `claimed_free.json`, v hlavní tabulce se správně ukazuje jako *Přeskočeno – Ručně přeskočeno* (i po restartu) a v podrobnostech, které otevře kliknutí na **`X přeskočeno ↗`**, má vlastní barvu a filtr (s **↻ Zkusit vybrané znovu** na jedno kliknutí).

## [0.3.2] – 2026-12-14

### Vylepšeno
- **Vždy viditelné, větší a kontrastnější posuvníky pro obří katalogy (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Úchyt nejméně 10 % (`MIN_THUMB_FRACTION = 0.10`):** i s 25 000–100 000+ řádky v **🎁 Free Packages** zůstává úchyt posuvníku pohodlně velký (~35–45 px na výšku), místo aby se scvrkl na mikroskopický proužek 1–2 px, a přitom lineárně pokrývá celý seznam od řádku č. 1 až po úplně poslední.
  - **Trvalý, širší (~19 px) a kontrastní vzhled:** ocelově modrý úchyt (`#5a84ab` se 3 rýhami, při najetí a tažení se rozjasní na `#7cc7f4` / `#66c0f4`) na tmavé dráze `#12161d` — nikdy nesplyne s panelem ani se sám neschová.
  - **Rozvržení, které nic neusekne:** svislé posuvníky se ve `VirtualTable`, v Nastavení, v okně přeskočených i v oknech fronty umisťují jako první (`side="right"`) a samoskrývací posuvník `ScrolledText` na záložce Protokol nahradil stejný trvalý `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Přidáno
- **Automaticky přeskočit bezplatné balíčky, které nejdou přidat nebo mají zámek regionu, po 3 potvrzených odmítnutích (`src/steam_idle/freepackages.py`):**
  - Když jeden bezplatný balíček sám selže s chybou Steamu (např. `HTTP 500` kvůli omezení regionu, věkové hranici nebo rozbité licenci) **3krát** (nastavitelné jako `Auto-skip after failures`, `0 = off` v **Nastavení → Free Packages**), sám se přeskočí a uloží do `claimed_free.json`, takže už neblokuje začátek fronty.
  - **Na 100 % bezpečné vůči přestávce:** odmítnutí se započítá **jen** tehdy, když další přidání ve stejném běhu projde (`CLAIM_OK`), což dokazuje, že Steam není v přestávce 50/h — dobré balíčky odmítnuté společně během skutečné přestávky se nikdy falešně nepřeskočí. Nové pokusy po jediném neúspěchu se bezpečně prokládají fungujícími balíčky a zkoušky během přestávky obcházejí dřív nepovedené, takže žádný rozbitý balíček nezdrží předčasné rozpoznání konce.
- **Klikací podrobnosti „Přeskočeno ↗“ pod „Přidáno“ (`src/steam_idle/app.py`):**
  - Kliknutí na **`X přeskočeno ↗`** přímo pod kartou **Přidáno** v **🎁 Free Packages** otevře přehled s hledáním a filtrem podle kategorií, který vypíše **každý** přeskočený balíček s AppID/SubID, kategorií (**✖ Odmítnuto (3×)**, **🔒 Potřebuje základní hru**, **– Žádné bezplatné SubID**, **● Už vlastníte**), přesným důvodem a časem.
  - Nechybí **dvojklik / `Enter`** pro otevření stránky balíčku v obchodě Steam ani tlačítka **↻ Zkusit vybrané znovu** a **↻ Zkusit všechny odmítnuté znovu** na jedno kliknutí.

## [0.3.0] – 2026-12-14

### Přidáno
- **Nastavitelný průběžný protokol (`src/steam_idle/debug_log.py`):**
  - **Tři úrovně protokolu** k výběru v **Nastavení → Doplňky** i přímo na liště záložky **📜 Protokol** (platí hned a ukládají se do `config.json`):
    - **Vypnuto (`off`):** na disk nezapisuje vůbec nic (soubor protokolu nevznikne).
    - **Jen důležité (`important`, výchozí):** zapisuje začátek a konec relace, změny nastavení a úložiště, načtení knihovny, spuštění, zastavení, pohotovost a souhrny, varování, chyby a nezachycené výjimky.
    - **Všechno (`all`):** úplná diagnostická stopa napříč všemi částmi (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` s HTTP obchodu, opakováním, 429, SubID, přidáváním a zkouškami přestávky, `cleanup`, zachytávání výjimek `crash`/`tk`).
  - **Jeden souvislý soubor s relacemi oddělenými prázdnými řádky:** všechno se průběžně připisuje do `steam_idle.log` (při restartu se nikdy nepřepíše); každé nové spuštění vloží **3 prázdné řádky** a jasnou hlavičku relace (verze, PID, systém, Python, úroveň, složka s daty).
  - **Automatické skrývání tajných údajů:** klíče Steam Web API, `sessionid`, `steamLoginSecure` a surové tokeny Steamu se před zápisem na disk i zobrazením v okně vždy vyčistí (`<REDACTED>`).
  - **Vylepšená lišta záložky 📜 Protokol:** živé přepínání úrovně, volitelné políčko **Ukazovat podrobnosti ladění tady** (pro sledování stop `[DEBUG/...]` přímo v okně), živá cesta a velikost souboru a k tomu tlačítka na jedno kliknutí: **📄 Otevřít soubor protokolu**, **📂 Otevřít složku**, **🧹 Vyčistit okno** a **🗑 Vyprázdnit soubor**.

## [0.2.9] – 2026-12-14

### Opraveno
- **Zachycení cookies při přihlášení v miniprohlížeči s Microsoft Edge ve Windows 11 (`src/steam_idle/steam_login.py`):**
  - Ve Windows 11 spouštěl Edge kvůli vrstvě kompatibility podřízený proces (`--edge-skip-compat-layer-relaunch`) a původní PID asi po 0,3 s ukončil, takže `capture_steam_login()` hlásila „zrušeno“, i když přihlašovací okno zůstalo otevřené, a cookies po přihlášení nikdy nezachytila.
  - Teď předává `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` a `--no-service-autorun`, sleduje, jestli miniprohlížeč žije, přes CDP (`/json/list` a WebSocket), místo aby věřila PID spouštěče, oddělenou instanci zavírá šetrně přes CDP `Browser.close` (nezůstanou osiřelé procesy a cookies se čistě uloží), před spuštěním uvolní případný starý zámek `steam_login_profile` a před automatickým zavřením otevře obyčejnou úvodní stránku obchodu Steam místo `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Přidáno
- **Vestavěné přihlášení ke Steamu v miniprohlížeči a automatické obnovení 24hodinové relace (`src/steam_idle/steam_login.py`):**
  - **Tlačítko `🌐 Steam Login` na jedno kliknutí** přímo v **🎁 Free Packages** a v **Nastavení → Free Packages** – už žádné ruční lovení `sessionid` a `steamLoginSecure` ve vývojářských nástrojích prohlížeče (F12)!
  - Otevře čisté okno miniprohlížeče bez lišt (s Microsoft Edge, který je ve Windows už nainstalovaný, nebo s Chromem či Bravem) přímo na oficiální stránce Valve `store.steampowered.com/login/` s odděleným profilem (`Documents\Steam Idle Automation\steam_login_profile`). Funguje s heslem, Steam Guardem i QR kódem mobilní aplikace Steam; obě cookies sám zachytí a ověří přes CDP dostupné jen z vlastního počítače a miniprohlížeč sám zavře.
  - **Automatické noční obnovení 24hodinových cookies:** když v miniprohlížeči jednou zaškrtnete políčko Steamu *„Zapamatovat si mě“*, řetězec Free Packages prošlé 24hodinové tokeny `steamLoginSecure` sám a tiše obnovuje na pozadí (`--headless=new`) a běží nepřetržitě 24 hodin 7 dní v týdnu. V Nastavení je i tlačítko **✖ Smazat přihlašovací profil**, kterým se kdykoli čistě odhlásíte.

## [0.2.7] – 2026-12-14

### Přidáno
- **Zvýraznění celého řádku a dvojklik na stránku obchodu Steam ve všech tabulkách přehledu (`VirtualTable`):**
  - Kliknutí na kterýkoli řádek v **🎁 Free Packages**, **⏱ Herní době** nebo **🏆 Achievementech** zvýrazní celý řádek zleva doprava (`#2e5c8a`) a označení zůstane přilepené přesně na té hře i při posouvání a živém přeřazování.
  - Dvojklik na řádek (nebo `Enter`) otevře stránku hry či balíčku v obchodě Steam přímo ve vašem prohlížeči (`store.steampowered.com/app/<appid>/` nebo `/sub/<subid>/`).

### Opraveno
- **Pád pracovního procesu `UnicodeEncodeError: 'charmap'` v zabaleném `.exe` (`entry.py` a `worker.py`):** pro `stdout`/`stderr` je vynucené UTF-8 s `errors="replace"`, `say()` má náhradní cestu přes vyrovnávací paměť UTF-8 a start `--worker` je ošetřený, takže názvy achievementů s jiným písmem nebo emoji už nikdy nevyvolají okno s výjimkou PyInstalleru.
- **Úplné pokrytí katalogu Free Packages na 100 % (`29,082 / 29,082` místo `20,704 / 29,082`):** stránkování celého katalogu pro hledání podle relevance a nejvíc achievementů přešlo na pevné řazení Valve `Released_DESC` (tím zmizelo ~15–35 % duplicit mezi stránkami kvůli pohyblivému indexu relevance) a neúplné starší záznamy v mezipaměti se samy doplní, přičemž všechny uložené počty achievementů zůstanou.
- **Noční vypršení relace Steamu, které nic neblokuje, a automatické obnovení `sessionid`:** než se `claim_free_license` zastaví na `CLAIM_AUTH_ERROR`, ještě jednou zavolá `verify_session()`, aby obnovila vyměněné cookies `sessionid` nebo vyloučila přechodný výpadek; když cookies přes noc opravdu vyprší (limit Steamu ~24 h), ukážou Free Packages varování přímo v řádku stavu místo okna, které by zmrazilo rozhraní, a Herní doba i Achievementy běží dál.

## [0.2.6] – 2026-12-14

### Opraveno
- **Hledání Free Packages už neskončí po pár tisících položek (`src/steam_idle/freepackages.py`):**
  - **Trpělivé pokračování po `HTTP 429` s živým odpočtem:** hledání v obchodě Valve po ~20–30 rychlých stránkách na 1–3 minuty přibrzdí (dřív to přesáhlo strop 30 s a hledání se zrušilo). Teď se hned uloží mezipaměť, tempo stránek se přizpůsobí (základ `0.4 s`, po 429 se mírně zpomalí), program limit Valve sám přečká (`15 s → 30 s → 60 s …`) s živým odpočtem a plynule pokračuje až do 100 % (nebo do ruční pauzy).
  - **Zotavení z přechodných výpadků sítě, `IncompleteRead` a prázdných stránek uprostřed katalogu:** zachytává se `http.client.HTTPException` (např. `IncompleteRead`), odpovědi `5xx`, vypršení času a useknutý JSON se samy zkusí znovu, prázdné stránky uprostřed katalogu se zopakují, místo aby hledání falešně prohlásily za hotové, a každá nečekaná výjimka se zachytí v pracovním vlákně okna, takže hledání nikdy neskončí potichu.

## [0.2.5] – 2026-12-14

### Přidáno
- **Automatická obnova při spuštění i za běhu + pohotovost pro nové hry:**
  - **Čerstvá knihovna při spuštění:** kliknutí na **▶ Spustit** v **⏱ Herní době** nebo **🏆 Achievementech** teď vždy nejdřív stáhne nejnovější knihovnu Steamu (u Achievementů i s aktuálním postupem), takže se nově přidané hry hned zařadí.
  - **Živá pravidelná obnova (`auto_refresh_minutes`, výchozí `3 min`, `0 = off`):** zatímco Herní doba nebo Achievementy pracují nebo jsou v pohotovosti, obnovuje se knihovna sama na pozadí (s bezpečným slučováním rozdílů, takže se postup nikdy nepočítá dvakrát ani neskáče zpátky) a nově nalezené hry se hned řadí do běžících plánovačů.
  - **Okamžité probuzení z Free Packages:** když **🎁 Free Packages** přidají nové hry, obnova na pozadí s krátkou prodlevou sama probudí **🏆 Achievementy** i **⏱ Herní dobu**, takže se nové hry plynule odemykají a idlují.
  - **Pohotovost (`watch_for_new_games`, ve výchozím stavu zapnuto):** když Herní doba nebo Achievementy dokončí všechny otevřené hry (nebo začnou s 0 otevřenými), zůstanou připravené v **⏸ pohotovosti** (jantarový štítek v záhlaví + živý odpočet do další kontroly) a čekají na nové hry, dokud ručně nekliknete na **■ Zastavit**. **Načíst znovu** teď funguje živě i za běhu a v pohotovosti.

## [0.2.4] – 2026-12-14

### Přidáno
- **Virtuální tabulky celého katalogu (`src/steam_idle/virtual_table.py`) – VŠECHNY balíčky k posouvání při 60 snímcích za sekundu:**
  - **🎁 Free Packages:** starý strop 450 zobrazených řádků (limity `active`/`pending`/`done`) je úplně pryč. V seznamu je teď každý načtený i importovaný balíček (10 000–66 000+ záznamů) – v pořadí aktivní → všechny otevřené a čekající → všechny přidané a přeskočené → všechny už vlastněné – s novým sloupcem pořadí **`#`** a živým údajem o zobrazeném rozsahu (`Rows 1–18 of 66,122`).
  - **⏱ Herní doba a 🏆 Achievementy:** i tabulka přehledu knihovny teď stojí na `VirtualTable`, takže knihovny s 10 000+ tituly zůstávají plynulé.
  - **Rychlé ověření vlastnictví z mezipaměti:** ověření vlastnictví z místního `packageinfo.vdf` Steamu se drží v mezipaměti (30 s, zahodí se při načtení knihovny), takže živý příval 66 000+ balíčků nikdy nezdrží vlákno okna.

## [0.2.3] – 2026-12-14

### Přidáno
- **Přizpůsobivý odhad konce ve všech 3 režimech (`src/steam_idle/eta.py` + trvalý `eta_stats.json`):**
  - **⏱ Herní doba:** ukazuje zbývající čas i očekávané datum a čas konce (`Today HH:MM`, `Tomorrow HH:MM`, den v týdnu nebo datum) předem i živě za běhu a počítá se společnými 32 místy i naměřenou režií procesů (nebo `∞` v nekonečném režimu).
  - **🏆 Achievementy:** vychází ze známého počtu zbývajících achievementů na hru + nastavené prodlevy + naučené režie klienta Steam pro každou hru a ukazuje odhadovanou dobu, čas konce, počet her za hodinu a stupeň přesnosti (`rough` → `learning` → `precise`).
  - **🎁 Free Packages:** vlastní karta **Čas do konce (všechny otevřené)** s hrubým odhadem hned na začátku, ochranou proti úvodnímu náporu v prvních 90 sekundách okna 50/h a postupným zpřesňováním rytmu (empirický Bayes) přes hodiny i vícedenní běhy, uloženým v `Documents\Steam Idle Automation\eta_stats.json` (po 2 a více dnech tak odhad odpovídá přesně vašemu dlouhodobému rytmu i přes restarty), a k tomu živý **čas do konce hledání** během `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Přidáno
- **Společných 32 míst Steamu (`SteamSlotPool`) a úplně nezávislé spouštění a zastavování:**
  - **⏱ Herní dobu**, **🏆 Achievementy** i **🎁 Free Packages** teď lze spouštět a zastavovat úplně nezávisle – zastavení jednoho už nezastaví ostatní a Herní doba s Achievementy mohou běžet souběžně, dělí se o pevný limit Valve 32 procesů a AppID se jim nesrazí.
  - Živé **varování před 32 místy** v Nastavení i ve štítku nahoře, kdykoli společné přidělení dosáhne `32 / 32` (např. `31 Playtime + 1 Achievements`): žádné další skutečné hře spuštěné ve Steamu se pak herní doba nepočítá.
- **Neomezené hodiny na průchod (`hours_per_game = 0`) a nekonečný režim:**
  - Nastavení **Max. hodin na průchod** na `0` strop vypne, takže platí jen **Cílová herní doba** (každá hra běží rovnou do cíle + 6 min).
  - Nastavení **Max. hodin na průchod** i **Cílové herní doby** na `0` zapne nekonečné idlování (`∞`) až do zastavení, s jasným varováním v Nastavení, že se hry nebudou samy střídat.
- **Načíst VŠECHNY Free Packages v reálném čase + trvalá mezipaměť na disku (`Documents\Steam Idle Automation\free_cache.json`):**
  - Postupně načítá **všechny** odpovídající bezplatné balíčky (žádný strop 250 položek!) po stránkách se 100 položkami, s živým zjišťováním achievementů a živým sestupným řazením přímo v tabulce, jak přicházejí tituly s víc achievementy, s okamžitým naplněním z mezipaměti po restartu nebo změně filtru a s možností pozastavit a pokračovat (`⚡ Load ALL` / `🔄 Rescan`).
  - Přidávání teď běží nepřetržitě (`free_batch_size = 0` jako výchozí) přímo z živě seřazeného katalogu, zatímco přibývají nové stránky, a místo `Batch x/50` je tu celkový ukazatel přes všechny odpovídající balíčky.

### Změněno
- **Odstraněno staré políčko „Odemykat achievementy“ z Nastavení → Doplňky:** idlování herní doby a odemykání achievementů jsou teď na 100 % čistě oddělené vlastními pohledy v Přehledu.

## [0.2.1] – 2026-12-13

### Přidáno
- **Automatická zkouška během přestávky (`free_cooldown_probe_enabled`, ve výchozím stavu každých 60 s):**
  - Nastavíte ji v **Nastavení → 🎁 Free Packages – automatický řetězec a přestávka**: během klouzavé přestávky Valve 50/hodinu zkouší každých N sekund (výchozí 60 s) první odmítnutý balíček. Když se místa uvolní dřív (např. po dřívějším přidání v prohlížeči nebo přes SteamDB), přidávání hned pokračuje, místo aby čekalo celých 61 minut.
- **Nový začátek od čela po přestávce beze ztrát (`probe_cooldown_ready` a `rejected_items`):**
  - Každý balíček odmítnutý během přestávky nebo těsně před ní (ať výslovným limitem, nebo odmítnutími HTTP 500 za sebou) se uchová a po konci přestávky se zkusí od indexu 0 sestupně podle achievementů – žádná hra nezůstane pozadu.

### Změněno
- **🎁 Free Packages přesunuty do Přehledu jako 3. pohled (`⏱ Herní doba` | `🏆 Achievementy` | `🎁 Free Packages`):**
  - Čistší hlavní navigace (`Overview`, `Settings`, `Log`) a úsporný přehled Free Packages s hledáním a filtry, který nechává co nejvíc místa živé tabulce se 6 sloupci.
- **Nastavení webové relace a automatického řetězce přesunuto do Nastavení:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, ukládání cookies, limity dávek, přestávky a prodlevy, interval automatických zkoušek i kroky řetězce teď přehledně bydlí v **Nastavení**, na jedno kliknutí přes **⚙ Relace a řetězec**.

## [0.2.0] – 2026-12-13

### Přidáno
- **Podrobný živý přehled na záložce 🎁 Free Packages:**
  - Barevně odlišená tabulka se 6 sloupci (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), která se živě mění na místě (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), s ukazatelem dávky a výrazným odpočtem přestávky.
- **🏆 Řazení nejdřív nejvíc achievementů (`achievements_desc`, výchozí pro předvolby s achievementy):**
  - Zjistí přesné celkové počty achievementů u nevlastněných bezplatných balíčků za ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` po 100 s klíčem API, nebo souběžně veřejné `GetGlobalAchievementPercentagesForApp/v2` bez klíče) a řadí kandidáty přísně sestupně, takže se hry s nejvíc achievementy přidávají první.
- **Tlačítko ✔ Vyzkoušet relaci a automatické ověření při startu (`verify_session`):** ověří vaše cookies `sessionid` + `steamLoginSecure` na `store.steampowered.com/account/licenses/`, ukáže název přihlášeného účtu a sám obnoví `g_sessionID`.

### Opraveno
- **Relace přes CookieJar (opravuje smyčku přesměrování 302, kvůli které se přeskočily všechny stránky obchodu):** `SteamWebSession` teď používá skutečný `http.cookiejar.CookieJar`, takže přesměrování Steamu s `Set-Cookie` čistě projdou a každá stránka hry zdarma s přihlášením vydá své přesné `AddFreeLicense(subid)`.
- **Přesné rozpoznání přestávky Steamu 50/hodinu:** jako přestávku pozná HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, anglická i německá hlášení o limitu a 3 odmítnutí za sebou (např. HTTP 500) – a položky s limitem nebo chybou nikdy natrvalo nepohřbí v `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Přidáno
- **Záložka 🎁 Free Packages a automatický řetězec (běží na pozadí nepřetržitě – nikdy se neuspí jako záložka prohlížeče):**
  - **Podrobné hledání bezplatných balíčků v obchodě Steam s filtry:**
    - Předvolby na 1 kliknutí: **📦 VŠECHNY balíčky** (~66 tis.+), **🎮 Všechno bez dem** (~29 tis.+), **🏆 Bez dem + achievementy** (~10 tis.+) a **🎯 Hry + achievementy** (~7,6 tis.+).
    - Jemná políčka typů (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filtry vlastností (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), volitelné hledání slovem, řazení (`Relevance`, `Newest first`, `Best rated`) a tabulka s živým náhledem.
  - **Import ze SteamDB a podle SubID:** vložte SubID nebo skript z `https://steamdb.info/freepackages/` – SubID se čistě vytáhnou a už vlastněné balíčky se přeskočí přímo podle `appcache/packageinfo.vdf` (<10 ms).
  - **Přidávání přes `AddFreeLicense` s ohledem na limity:** respektuje limit Valve 50 bezplatných balíčků za hodinu s nastavitelnou velikostí dávky (výchozí 45), přestávkou (výchozí 61 min), prodlevou mezi požadavky, zpracováním HTTP 429 a ukládáním do `claimed_free.json`.
  - **Automatický řetězec od začátku do konce:** plynule spojuje **1. Přidat Free Packages → 2. Znovu načíst knihovnu → 3. Odemknout achievementy → 4. Idlovat herní dobu**, na přání s **nepřetržitou smyčkou**, která na pozadí přečká hodinovou přestávku a sama vezme další dávku.
  - **Webová relace Steamu s ohledem na soukromí:** `sessionid` a `steamLoginSecure` zůstávají ve výchozím stavu jen v RAM (nikdy v protokolu a nikdy v `config.json`, pokud výslovně nezapnete *Ukládat cookies*).

## [0.1.8] – 2026-12-13

### Přidáno
- **Automatický úklid zbytků po Steamu (`cleanup_steam_leftovers`, ve výchozím stavu zapnuto):**
  - Když pracovní proces dokončí **nenainstalovanou** hru (v žádné knihovně Steamu není `appmanifest_<appid>.acf`), aplikace sama uklidí prázdnou kostru složky `steamapps/shadercache/<appid>` (0 souborů) a osiřelý klíč registru `HKCU\Software\Valve\Steam\Apps\<appid>`, které vytvořil Steam – opravdu nainstalovaných her a neprázdných mezipamětí se nikdy nedotkne.
- **Tlačítka údržby Steamu na jedno kliknutí v Nastavení:**
  - **🧹 Uklidit teď zbytky po Steamu** uklidí všechny dřív nahromaděné prázdné složky mezipaměti shaderů a osiřelé klíče registru ve všech knihovnách Steamu.
  - **🔄 Restartovat Steam** šetrně restartuje klienta Steam (`steam.exe -shutdown` → nové spuštění bez odhlášení), aby hned zmizelo falešné „nainstalováno“, které si Steam drží v paměti.
- Jasná rada v okně (na nástěnce, v Nastavení i v protokolu po běhu): nenainstalované hry, které se ve Steamu dočasně ukazují jako „nainstalované“, zabírají na disku 0 bajtů a po restartu Steamu se hned vrátí do pořádku.

### Změněno
- Pracovní procesy už nenastavují `SteamOverlayGameId`, takže se herní překryv Steamu zbytečně nezachytává na proces bez okna na pozadí.

## [0.1.7] – 2026-12-13

### Přidáno
- **Volitelný klíč API a SteamID64 (funguje hned, bez nastavování):**
  - Když není zadaný žádný klíč Steam Web API, aplikace sama pozná aktivní účet Steam z `config/loginusers.vdf` (náhradně z `userdata/`), načte celou knihovnu přímo z místní mezipaměti klienta Steam a místně uložené počty achievementů přečte z `appcache/stats/*.bin` rychlým přeskakujícím čtením (<1 s pro stovky her).
  - Když je klíč API nastavený, zůstává aktivní v **hybridním režimu** (Steam Web API + místní mezipaměť) s úplnou herní dobou z cloudu napříč všemi zařízeními a od začátku na 100 % úplnými počty achievementů.
- Živý údaj **Aktivní režim** a srovnávací okno **ℹ️ Výhody a nevýhody** v **Nastavení → Účet Steam (volitelné)** a k tomu podrobná srovnávací tabulka v `README.md`.

### Změněno
- První spuštění bez klíče API už nevnucuje záložku Nastavení – knihovna se načte hned z místního klienta Steam.

## [0.1.6] – 2026-12-13

### Přidáno
- Samostatné nastavení **Hry najednou (1–32)** pro režim Achievementů (`achievements_max_parallel`, výchozí: **1**), úplně nezávislé na limitu souběžných her při idlování herní doby.
- Živý náhled tempa, potvrzovací okno i karta **Právě běží** (`0 / 1` v Achievementech oproti `0 / 30` v Herní době) teď odpovídají vlastnímu limitu Achievementů.

## [0.1.5] – 2026-12-13

### Opraveno
- Kliknutí na **Spustit** v přehledu **🏆 Achievementy** teď spustí přímo režim Achievementů (místo přepnutí zpátky na Herní dobu) a nápis na tlačítku se sám přizpůsobí (**▶ Spustit (Herní doba)** / **▶ Spustit (Achievementy)**).
- Přidán živý textový náhled v **Nastavení → Tempo achievementů**, takže rozdíl mezi `Max. per game (0 = all)` a `Delay (sec.)` je jasný na první pohled.
- Idlování herní doby se zapnutými achievementy se teď neptá na statistiky her, které žádné zbývající achievementy nemají, a achievementy chráněné serverem už nedrží hry navždy nedokončené.

## [0.1.4] – 2026-12-13

### Přidáno
- Kompletní **přehled achievementů** vedle přehledu herní doby, s přepínáním přímo na záložce Přehled (**⏱ Herní doba** | **🏆 Achievementy**):
  - Ukazuje každý titul vaší knihovny – nejdřív běžící hry, potom hry se zbývajícími achievementy (nejdřív nejblíž 100 %), hotové hry (100 %), hry bez achievementů, vyloučené a odfiltrované tituly – s `unlocked / total`, ukazatelem a stavem každé hry.
  - Celkový ukazatel achievementů přes všechny započítané hry s achievementy, který ukazuje hotové hry i celkový počet `unlocked / total`.
  - Automatické načítání počtů achievementů celé knihovny na pozadí přes hromadné API Steamu (`IPlayerService/GetTopAchievementsForGames/v1/`) a živé změny v tabulce i ukazatelích při každém odemčení.
- **Zobrazit seznam** se teď přizpůsobí aktivnímu přehledu (ukazuje buď frontu herní doby, nebo hry se zbývajícími achievementy a jejich počtem).

### Změněno
- **🏆 Jen achievementy** samy přeskočí hry, které už mají 100 % (a hry s 0 achievementy), bez zbytečného spouštění procesů, dají přednost hrám nejblíž 100 % a přepnou přehled na **🏆 Achievementy**.

## [0.1.3] – 2026-12-13

### Přidáno
- Nastavení tempa achievementů (pro **Jen achievementy** i pro idlování herní doby):
  - **Max. na hru** (`--achievements-max`, `0 = all`): strop pro počet achievementů odemčených na hru v jednom běhu. Hry se zbývajícími zamčenými achievementy se v `achievements_done.json` neoznačí jako hotové, takže příští běh čistě pokračuje.
  - **Prodleva (s)** (`--achievements-delay`, `0 = instant`): mezi jednotlivými odemčeními počká nastavený počet sekund a po každém zavolá `StoreStats()`, takže Steam zaznamená různé časy a Zastavit přitom zareaguje okamžitě.
- Volitelná společná **Datová složka** v Nastavení (výchozí: `Documents\Steam Idle Automation` – společná pro instalátor, přenosný `.exe` i spuštění ze zdrojového kódu), s přepínáním mezi **Dokumenty (společné)**, **Vedle programu (přenosné)**, **AppData** a **Vlastní složka…** a s tlačítky **Procházet…** a **Otevřít**. Stávající soubory `config.json` / `done.json` / `achievements_done.json` se při prvním startu samy převezmou a originály se nesmažou.

### Změněno
- Záložku Nastavení teď lze posouvat, takže Uložit a Obnovit zůstávají dosažitelné i na menších obrazovkách a při velkém měřítku DPI ve Windows.

## [0.1.2] – 2026-12-13

### Opraveno
- Achievementy teď fungují i s kopiemi `steam_api64.dll` ze SDK 1.35–1.49, které nevyvážejí `SteamAPI_SteamUserStats_v011` ani `SteamUserStats()`: obálka si `ISteamUserStats` opatří přes `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` s přesnou verzí ABI rozpoznanou z exportů DLL (což brání záměně tabulek funkcí).
- `load_stats()` teď čeká, až ze Steamu opravdu dorazí stav achievementů uživatele (ne jen jejich počet ze schématu), v případě potřeby po zpracování zpětných volání jednou zopakuje `StoreStats()` a při automatickém hledání DLL přeskakuje prastaré verze před 1.24 bez plochých exportů pro achievementy.

## [0.1.1] – 2026-12-13

### Opraveno
- Postup vydání pro Windows teď spouští zkoušky hotového programu přes `python packaging/build.py --smoke-test` (`subprocess.run`) místo PowerShellu, takže se přenosný `.exe` i instalační `.exe` spolehlivě nahrají do GitHub Releases.

## [0.1.0] – 2026-12-13

### Přidáno
- Čtení knihovny z místního klienta Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` a `userdata/<id>/config/localconfig.vdf`): najde bezplatné licence, málo hrané i nehrané hry a vlastněné aplikace a nástroje, které Steam Web API vynechává, i s jejich skutečnou místní herní dobou a příznaky achievementů.
- Hotové programy pro Windows – Python není třeba instalovat:
  - **Přenosná verze** (`SteamIdleAutomation-v0.1.0-portable.exe`): jediný samostatný `.exe`, který ukládá nastavení, postup i protokoly hned vedle sebe.
  - **Instalátor** (`SteamIdleAutomation-v0.1.0-setup.exe`): instalátor Inno Setup s položkou v nabídce Start, volitelným zástupcem na ploše, odinstalací a čistě uloženými uživatelskými daty v `%APPDATA%\Steam Idle Automation`.
- Automatické hledání `steam_api64.dll` ve vašich nainstalovaných hrách ze Steamu (přednost má moderní 64bitová DLL s podporou achievementů; ručně položená DLL vedle programu má dál přednost).
- Ikona aplikace (`assets/icon.ico`), místní sestavovací skript (`packaging/build.py`) a automatické sestavení vydání pro Windows v GitHub Actions.

### Změněno
- Zabalené programy spouštějí pracovní procesy na pozadí přes `--worker` místo `python -m steam_idle.worker`.
- Souhrn knihovny v protokolu teď počítá všechny místně nalezené aplikace a nástroje, nejen nainstalované.

## [0.0.9] – 2026-12-13

### Přidáno
- Víc zdrojů: bezplatné licence (`include_free_sub`), tituly, které Valve ještě neposoudilo, každá aplikace, nástroj a software nainstalovaný v kterékoli složce knihovny Steamu a vaše vlastní AppID.
- Filtry v přehledu: Hry, Zdarma, Aplikace a nástroje, Vlastní AppID a k tomu hledání podle názvu. Idlují se jen tituly, které filtry projdou.
- Tlačítko 🔄 Načíst znovu; knihovna se načte sama při otevření okna.

### Změněno
- Přehled vždy ukazuje celou knihovnu: typ, hodiny (odehrané / cíl), postup v procentech a stav (běží, čeká, otevřeno, hotovo, vyloučeno, odfiltrováno) každého titulu. Běžící tituly jsou první.
- Celkový ukazatel teď zahrnuje celou knihovnu (vyloučené a odfiltrované tituly se nepočítají).

### Opraveno
- Chybové hlášení při načítání knihovny mohlo okno shodit, místo aby se ukázalo.

## [0.0.8] – 2026-12-13

### Přidáno
- Tlačítko „🏆 Jen achievementy“: odemkne všechny achievementy každé hry, která nějaké má, bez idlování herní doby. Každá hra je otevřená jen pár sekund, najednou jich je až nastavený počet. Seznam vyloučených dál platí; hry bez achievementů se přeskočí.
- Samostatný soubor postupu `achievements_done.json`; seznam hotových ukazuje odemčené achievementy na hru a protokol součet za běh.
- Volba pracovního procesu `--achievements-only`.

## [0.0.7] – 2026-12-13

### Změněno
- „Přeskočit hry nad“ je teď **cílová herní doba**: každá hra běží jen do chvíle těsně za cílem (+6 minut rezerva), např. 12,5 h odehráno a cíl 13 h → běží 0,6 h. „Hodiny na hru“ jsou teď horní limit jednoho běhu.
- Fronta začíná hrami nejblíž cíli. Seznam ukazuje, jak dlouho která hra poběží, a odhad zbývajícího času počítá s vlastní dobou každé hry.
- Hra zkrácená horním limitem se neoznačí jako hotová, takže ji příští běh dokončí.

## [0.0.6] – 2026-12-13

### Přidáno
- Živý přehled: tabulka běžících her se stavem, dobou běhu, zbývajícím časem a ukazatelem; karty pro běžící, čekající, hotové a celkový zbývající čas; celkový ukazatel; seznamy „Na řadě“ a „Dokončeno v tomto běhu“.
- Moderní tmavý vzhled se záložkami (Přehled, Nastavení, Protokol).

### Změněno
- Nastavení jsou seskupená a vysvětlená; pole zkušebního AppID je jasně označené jako určené jen pro tlačítko Test a přehled říká, že Spustit načte celou knihovnu samo.

## [0.0.5] – 2026-12-13

### Přidáno
- Grafické rozhraní (`start.bat`): pole pro klíč API (skrytý), SteamID64, hodiny na hru, hry najednou, limit herní doby, seznam vyloučených, achievementy a jazyk; tlačítka Test, Zobrazit seznam, Spustit, Zastavit a Vynulovat seznam hotových; živý protokol a stavový řádek.
- Načtení knihovny přes `IPlayerService/GetOwnedGames` včetně hraných her zdarma, s jasnými hlášeními při špatném klíči nebo soukromém profilu.
- Fronta až s 32 hrami najednou, která přeskakuje hotové, vyloučené a dlouho hrané hry; postup se ukládá do `done.json`, nastavení do `config.json`.
- Odhadovaná celková doba v zobrazení seznamu.
- Čisté ukončení všech her při zastavení i při zavření okna.
- Soubory protokolu `steam_idle.log` (rozhraní) a `test_worker.log` (zkušební skript).

## [0.0.4] – 2026-12-13

### Přidáno
- Pracovní proces na pozadí `steam_idle.worker`: přihlásí se u Steamu pod AppID hry přes `steam_api64.dll` (ctypes), běží po nastavenou dobu a čistě skončí.
- Podpora různých verzí SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 i starý přístup; volitelné `RequestCurrentStats`).
- Volitelné odemčení všech achievementů (`--achievements`, ve výchozím stavu vypnuto).
- Zastavení souborem stop, hlídáním nadřazeného procesu nebo Ctrl+C.
- `test_worker.bat`: zkouška dvojklikem s AppID 480 (Spacewar) na 2 minuty.
- Automatické testy s napodobenými knihovnami Steamu a testovací postup.

## [0.0.3] – 2026-12-13

### Opraveno
- Postup vydání teď stahuje kód obyčejným gitem, protože `actions/checkout` nepodporuje repozitáře SHA-256.

## [0.0.2] – 2026-12-13

### Přidáno
- Kostra projektu: README, licence MIT, `.gitignore`, seznam změn.
- Automatický postup pro vydání a balíček (GitHub Actions).
- Návod k instalaci a plán vývoje.
- Překlady README a seznamu změn do 16 jazyků (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Přidáno
- První commit: repozitář s README.
