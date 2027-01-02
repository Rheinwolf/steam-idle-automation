# Herný čas ⏱

## Herný čas sa skladá z blokov, na vlastnej stránke (3.1.7)

Plán sa skladá z blokov, ktoré bežia jeden po druhom. Každý blok hovorí, ktoré hry, ako dlho a v akom poradí.

- **Ktoré hry?** Všetky hry / Platené hry / Bezplatné hry
- **Ako dlho?** Pevne: kým každá hra nemá … hodín / Náhodne: každá hra vlastné hodiny od … do … / Každá hra … hodín, nech má koľkokoľvek / Kým cena za hodinu nie je dosť nízka / Cena za hodinu, hry bez ceny pevne / Tak dlho, ako trvá hru dohrať / Len pár minút, aby žiadna nezostala „nikdy nehraná“ / Kým to nezastavím
- **A potom?** Ďalší blok až keď sú všetky hotové / Ďalší blok hneď využije voľné miesta

- **Bloky namiesto dlhého zoznamu nastavení:** čo beží, ako dlho a v akom poradí, sa teraz nastavuje priamo na stránke herného času. Plán sa skladá z blokov, ktoré idú jeden po druhom, napríklad: najprv platené hry do 36 až 384 hodín, potom každá bezplatná hra do 10 hodín. Plánov môžete mať viac a prepínať medzi nimi.
- **Náhodné hodiny, ktoré vyzerajú skutočne:** každá hra dostane vlastný cieľ medzi dvoma číslami, ktoré si zvolíte, od 1 minúty do 1 milióna hodín. Žrebuje ho malá neurónová sieť, ktorá sa učila zo skutočných herných časov: väčšina hier zostane pri dolnej hranici, pár sa stane obľúbenými. Pozná aj obvyklý herný čas 4 623 hier. Všetko je v programe, na internete sa nepýta na nič.
- **Nové poradie:** najprv najväčší postup, počítaný v percentách cieľa.
- **Vaše nastavenia sa presunú samy:** prvé spustenie z nich urobí plán, ktorý robí to isté čo predtým. Starý súbor zostane vedľa ako `config.before-plans.json`. Každý účet Steam má vlastné kocky.
- **Android a iPhone:** rovnaké bloky sa otvárajú zo stránky herného času v aplikácii.

## Skryte jednotlivé hry v každom zozname (3.2.2)

- **Zíde z očí:** kliknite na hru pravým a zvoľte „Skryť hru“. Zmizne zo zoznamov a pár sekúnd ju jedno kliknutie vráti. Riadok pod zoznamom hovorí, koľko hier je skrytých, a otvorí stránku, kde ich naraz skryjete alebo ukážete viac.
- **Beží ďalej:** skrytá hra ďalej idluje a počíta sa do súčtov. To je rozdiel oproti zoznamu výnimiek, ktorý hru zastaví, ale ďalej ju ukazuje.
- **Vaša voľba:** skryť len na niektorých miestach (herný čas a achievementy; štatistiky, správy a nástroje; uložené hry, snímky obrazovky a Workshop; telefón, hlas a AI), ukázať skrytú hru, kým beží, nechať skryté hry úplne na pokoji, alebo ich vyňať zo súčtov. Každý účet Steam má vlastné skryté hry.
- **Android a iPhone:** ťuknite na hru, potom na „Skryť hru“. Stránka *Zoznamy* ukazuje, koľko ich je skrytých, a vráti jednu alebo všetky.

## Ako to funguje

Pre každú hru program spustí malý neviditeľný pomocný proces. Ten cez vlastnú knižnicu Steamu povie Steamu „som hra 12345“ – Steam hru ukáže ako *spustenú* a počíta herný čas. Skutočná hra sa nikdy nespustí, nič sa nesťahuje a hra dokonca nemusí byť ani nainštalovaná.

Ako kabát na stoličke v kaviarni: miesto sa počíta ako obsadené, hoci nikto neje.

## Ktoré hry bežia?

Fronta obsahuje celú vašu knižnicu – kúpené hry, bezplatné licencie, nainštalované aplikácie/nástroje a AppID pridané ručne – **okrem**:

- hier, ktoré už dosiahli **cieľový herný čas**,
- hier v **zozname výnimiek** (predvolene anti-cheat/hry pre viac hráčov),
- hier, za ktoré ešte môžete dostať **peniaze späť** (ochrana vrátenia peňazí, pozrite nižšie),
- hier, ktoré ste preskočili pravým tlačidlom.

- **Karty nad zoznamom herného času:** *Všetko*, *Otvorené*, *Hotovo* a *Preskočené*, každá so svojím počtom hier, rovnako ako pri achievementoch a bezplatných balíkoch.
- **Vždy naživo:** hra, ktorá dosiahne cieľ, sa sama presunie z *Otvorené* do *Hotovo*. Zvolené poradie zostane a herný čas aj achievementy si pamätajú každý svoju kartu.

## Cieľ a limity

| Nastavenie | Význam |
|---|---|
| Cieľový herný čas (`skip_above_hours`) | každá hra beží, kým nemá toľkoto hodín (plus ~6 minút rezervy), potom sa zastaví. `0` = bez cieľa |
| Hodiny na hru (`hours_per_game`) | horný limit pre jeden beh, `0` = bez limitu |
| Hry naraz (`max_parallel`) | 1–32, predvolene 30 |
| Poradie (`playtime_order`) | najprv tie s najmenším zvyškom hodín (predvolené), s najväčším zvyškom, názov A–Z / Z–A, náhodne |
| Režim cieľa (`target_mode`) | `hours` = jeden pevný cieľ, `price` = pri každej hre, kým jej **cena za hodinu** nedosiahne cieľ (od verzie 0.8.3) |

**Cena za hodinu (0.8.3):** hra, ktorá stála 0,49 €, beží, kým sa 0,49 € ÷ hodiny nezaokrúhli na 0,00 € → 98 h. Horný limit (`price_max_hours`) zabráni tomu, aby drahé hry potrebovali tisíce hodín. Zdroje cien: bežná cena na Steame, aktuálna cena, historicky najnižšia cena (IsThereAnyDeal, vlastný bezplatný kľúč) alebo vaše vlastné ceny (pravé tlačidlo › *Zadať vlastnú cenu*, alebo import CSV).

**Kombinovaný (1.0.8):** `target_mode` = `combo` idluje hry s cenou až po cieľ ceny za hodinu a všetko bez ceny (bezplatné hry, aplikácie, nástroje) až po pevný cieľový herný čas. S cieľovým herným časom 0 bežia len hry s cenou.

**Idlovať tak dlho, ako ľudia potrebujú na dokončenie hry (1.6.4, `target_mode` = `beat`):** každá hra beží, kým nemá čas, ktorý ľudia potrebujú na jej dokončenie: príbeh, príbeh s extrami alebo 100 %. Upravia ho percento, hodiny navyše a dolný a horný limit. Z IGDB, databázy hier od Twitchu, s vaším vlastným bezplatným kľúčom, alebo od vás: pravým tlačidlom na hru alebo importom súboru CSV. Vaše vlastné časy majú vždy prednosť. HowLongToBeat nedovoľuje programom čítať jeho časy, preto ponuka pravého tlačidla len otvorí jeho hľadanie v prehliadači.

**Zmena naživo (1.0.8):** všetky štyri druhy cieľa (pevný herný čas, bez konca s oboma hodnotami 0, cena za hodinu, kombinovaný) sa dajú prepnúť, kým herný čas beží; program sa najprv opýta a potom reštartuje len bežiace hry, ktorým sa zmení zostávajúci čas.

## Spoločné miesta (herný čas + achievementy) (1.6.6)

Herný čas zaplní každé miesto. Keď čakajú hry s novými achievementmi, pozastaví sa toľko hier na herný čas, koľko treba, achievementy sa odomknú a miesto sa vráti. Musia bežať oba režimy.

- **Predvolene vypnuté, všetko sa dá nastaviť:** počet miest, ktorá hra uvoľní miesto (predvolene tá najďalej od cieľa), od koľkých čakajúcich hier, ochrana takmer hotových hier, ako skoro sa miesto vráti a limit navyše pre pomalé odomykanie. Viac hier s achievementmi naraz si požičia rovnaký počet miest. Pozastavené hry pokračujú ako prvé (`slot_share*` v `config.json`).
- Ak čakajúca hra sama idluje, použije vlastné miesto.
- Obsadených je všetkých 32 miest: hre, ktorú spustíte sami, sa herný čas nezapíše. Znížte počet alebo zapnite pauzu, kým hráte.

### Achievementom uvoľní miesto správna hra (2.2.7)

- **Takmer hotová hra už nečaká:** kým herný čas požičiava miesta achievementom, pauzu má teraz vždy hra najďalej od svojho cieľa. Po reštarte, napríklad kvôli aktualizácii, mohla hra s pár zostávajúcimi minútami čakať, kým iná s mnohými hodinami bežala ďalej. Teraz si obe vymenia miesto a pozastavená hra pokračuje ako prvá, hneď ako je miesto voľné. Hry, ktoré ste spustili ručne, si svoje miesto nechajú.
- **Predvolené pre všetkých:** *Najďalej od cieľa* je predvolená voľba pre hru, ktorá uvoľní miesto, aj pri nových inštaláciách. Ak ste v nastaveniach zvolili inú hru alebo iné poradie, zostane to, ako to je, a nič sa nevymieňa.

## Playlisty a len platené hry (2.0.8)

Playlist pojme až 32 obľúbených hier. Spustí ich jedno tlačidlo a bežia, kým ich nezastavíte. Steam naraz počíta najviac 32 hier.

- **Playlisty:** dajte až 32 obľúbených hier do zoznamu s názvom, stlačte jedno tlačidlo a bežia, kým ich nezastavíte. Playlistov, koľko chcete; pravým tlačidlom na hru ju do niektorého pridáte.
- **Len platené hry:** herný čas si potom vezme len hry, ktoré majú cenu, na Steame alebo zadanú vami. Bezplatné hry, tituly bez ceny a hry požičané z rodiny zostanú mimo.
- **Vaša voľba:** namiesto behu, kým ho nezastavíte, môže playlist ísť aj do určitého počtu hodín na hru. Poradie, počet hier naraz a zoznam výnimiek sa dajú nastaviť pre každý playlist. Prepínať môžete, aj kým hry bežia.
- **Čo beží:** *Celá knižnica* / *Len platené hry* / *Playlisty* → *Upraviť playlisty …* → *Spustiť teraz toto*
- **Ako dlho:**
  - kým to nezastavíte
  - kým každá hra nemá X h
  - X h na hru, potom koniec
  - cieľ z nastavení
- **Spúšťať aj hry zo zoznamu výnimiek:** Pozor: v tom zozname sú online hry s ochranou proti podvádzaniu, napríklad Counter-Strike 2. Zostávajú mimo, ak si neželáte inak.

## Bezplatné a platené hry idlujú po sebe a prvý zoznam si zvolíte vy (3.0.3)

- **Dve tabuľky nad sebou:** v časti „Čo beží“ je teraz „Najprv bezplatné hry, potom platené“ a „Najprv platené hry, potom bezplatné“. Každý druh má vlastnú tabuľku, nikdy sa nemiešajú. Spodná začne, až keď je horná hotová. Poradie, ktoré ste zvolili, napríklad najprv najbližšie k cieľu, platí v každej tabuľke.
- **Len jeden druh:** „Len bezplatné hry“ je novinka vedľa „Len platené hry“.
- **Zahrať každú hru pár minút:** žiadna hra nezostane „Nikdy nehrané“. Každá beží, kým nemá 5 minút, potom sa spustí ďalšia. Minúty si nastavíte sami (1 až 600) v časti Nastavenia → Herný čas a funguje to pre samotné bezplatné či platené hry alebo jeden druh po druhom.
- **Zoznam, ktorý chcete hneď:** Nastavenia → Všeobecné → „Prvý zoznam zobrazenia“ určuje, ktorá karta je vybratá, keď prepnete na Herný čas, Achievementy alebo Bezplatné balíky. Začína na „Všetko“; zvoľte „Otvorené“ a už nikdy nemusíte preklikávať. Každé zobrazenie môže mať iný a aplikácia v telefóne sa tým riadi.
- **Vaše pravidlá:** zvoľte, kam patria hry bez ceny a hry požičané z rodiny a či smie spodná tabuľka použiť miesta, ktoré horná nechá voľné. Čiara medzi tabuľkami sa dá posunúť.

## Čo si dnes zahrám? (2.8.0)

Kocka vyberie niečo z vašej vlastnej knižnice, aby ste si raz aj zahrali, nielen idlovali. Čo môže padnúť, určujete vy.

- **Rozhodne kocka:** nové tlačidlo na stránke herného času náhodne vyžrebuje jednu až šesť hier a ukáže obrázok, vlastné hodiny, čas prejdenia a recenzie. Odtiaľ môžete hrať alebo inštalovať, otvoriť stránku v obchode, hru idlovať alebo ju dať do playlistu. „Už nikdy“ hru vyradí natrvalo.
- **Počíta sa len skutočné hranie:** čas, ktorý tento program idloval, sa odpočíta. Hra so 100 idlovanými hodinami, ktorú ste nikdy nevideli, sa tak stále ráta ako „nikdy poriadne nehrané“.
- **Kocku si zaťažíte sami:** nové, rozohrané alebo zabudnuté hry, samé či spolu, žáner, čas prejdenia, recenzie, nainštalované alebo nie. V časti „Rozšírené“ je, čo padá častejšie, ako dlho sa návrh neopakuje, a vlastné podmienky ako pri pravidlách kolekcií.
- **Dobré vedieť:** časy prejdenia potrebujú váš vlastný bezplatný kľúč IGDB. Hry, pri ktorých chýbajú podrobnosti, sa zapoja len na požiadanie. Odpočítať sa dá len idlovanie zaznamenané týmto programom, nie inými nástrojmi.

## Režim sebazničenia (2.6.6)

- **Celá knižnica naraz, naozaj:** *Herný čas → Čo beží → Režim sebazničenia* alebo červené tlačidlo na prvej stránke aplikácie v telefóne. Ohnivočervené varovanie ukáže, koľko hier to u vás je, a „Spustiť“ zostane zamknuté najmenej 120 sekúnd, na PC aj v telefóne. Čas meria samotný PC.
- **Protokol, ktorý pád prežije:** každý riadok ide rovno na disk: každá spustená hra a k tomu každú sekundu pamäť, procesor a popisovače. Po páde aplikácia ukáže, ako dlho váš PC vydržal, koľko hier bežalo a ktorá bola posledná.
- **Záchranná sieť:** pred štartom aplikácia skopíruje nastavenia, zoznamy a databázy. „Zastav všetko“ funguje vždy, aj z telefónu. Režim sa po páde, reštarte ani aktualizácii nikdy sám nespustí ani nepokračuje a neodomyká achievementy.
- Toto nie je simulácia. Váš herný čas sa možno uloží, ale PC môže zamrznúť alebo spadnúť s modrou obrazovkou. PRED spustením všetko uložte a zatvorte všetky ostatné programy. Je známe, že Steam počíta 32 hier naraz. Či ich počíta viac, nie je dokázané. Hry, ktoré ste vylúčili, požičané hry a hry, ktoré by ste ešte mohli vrátiť, zostávajú mimo.

### Režim sebazničenia: nainštalované hry naozaj a žiadny telefón ho nesmie spustiť (3.0.2)

- **Teraz aj naozaj:** v časti „Druh sebazničenia“ zvolíte, čo sa spustí: „Idluje celá knižnica“ (ako doteraz), „Všetky nainštalované hry naozaj“ alebo „Oboje: nainštalované naozaj, ostatné idlujú“. Skutočné hry sa otvoria s oknami, grafikou a zvukom. Zastavenie ich zatvorí, v prípade potreby násilím: neuložený postup je preč.
- **Žiadny telefón ho nesmie spustiť, ani telefón správcu:** tak to príde. Namiesto červeného varovania ukáže telefón zelenú stránku: „Uf, to bolo šťastie! Tento režim sa na diaľku spustiť nedá. Váš PC žije ďalej.“ Povoliť to môže len PC, voľbou „Telefóny smú spustiť tento režim“. Zastavenie funguje vždy.
- **Ak to povolíte, varujú oba:** červené varovanie v telefóne zostalo, aké bolo. PC ho ukáže tiež, s názvom telefónu, odpočtom a tlačidlom „Zneškodniť“.
- „Naozaj“ znamená: Steam spustí hru, akoby ste klikli na Hrať. Programy, nástroje a hry, ktoré ešte potrebujú aktualizáciu, zostávajú mimo, rovnako ako všetko, čo zadržia ochrany. Hry, ktoré bežia cez iný launcher, možno budete musieť zatvoriť sami.

## Sami spustíte 33. hru (1.9.9)

- **Sami spustíte 33. hru:** Steam počíta najviac 32 hier naraz. Ak ich idlovanie využíva všetky a vy spustíte ďalšiu, teraz vám to povie hlásenie Windows, aplikácia v telefóne aj protokol, lebo vaša vlastná hra by nemusela dostať herný čas.
- **Uvoľniť miesto (voliteľné):** ak chcete, idlovaná hra najďalej od svojho cieľa ustúpi. Hodiny si nechá a pokračuje, hneď ako svoju hru zatvoríte. Ktorá hra pôjde, od koľkých hier, ako skoro a ako často sa vám to povie: všetko sa dá nastaviť.
- Steam počíta najviac 32 hier naraz, takže vaša vlastná hra nemusí dostať herný čas. Windows môže správy zadržať, kým beží hra na celej obrazovke; potom ich nájdete v centre oznámení.
- „Pozastaviť, keď sám hrám hru“ je zapnuté: všetky idlované hry sa vtedy aj tak pozastavia.

### Zostane pri 32 hrách, keď sami nejakú spustíte (2.1.7)

- **Miesto samo od seba:** ak spustíte hru, kým je všetkých 32 miest obsadených, idlovaná hra najďalej od svojho cieľa teraz sama ustúpi, zvyčajne do pár sekúnd. Vaša hra a idlované hry sú spolu opäť 32 a zoznam to ukáže. Keď svoju hru zatvoríte, idlovaná pokračuje vo svojich hodinách. Ak je zapnuté „Pozastaviť, kým sám hrám hru“, pozastavia sa všetky idlované hry ako doteraz.
- **Vaše nastavenia sa presunú s tým:** doteraz vám to program len povedal, ak ste to nezmenili. Pri prvom spustení sa každá inštalácia raz prepne na uvoľnenie miesta. Ak máte radšej len správu, zvoľte v nastaveniach *Len mi povedať*; táto voľba potom zostane.
- **Žiadnych 33 po aktualizácii:** po reštarte kvôli aktualizácii dal herný čas miesto ešte bežiacej hry s achievementmi inej hre, takže chvíľu bežalo 33 hier. Hry, ktoré cez aktualizáciu pokračujú, si teraz svoje miesta nechajú.

## Hry z Rodiny Steam (1.6.9)

- **Pozrite sa, čia je to hra:** hry, ktoré vám požičiava vaša Rodina Steam, sa teraz objavia v knižnici aj s vlastníkom. Tabuľka ukazuje, kto koľko vlastní, zdieľa a požičiava si a ktoré z vašich hier rodina hrať nemôže a prečo.
- **Idlovanie požičaných hier je predvolene vypnuté:** bežiaca požičaná hra obsadí v rodine jednu kópiu. Po zapnutí nechá program na pokoji hry, ktoré ostatní hrali za posledných 14 dní, pokiaľ nie je voľná kópia. Dni, kópie, hry naraz aj členovia na vynechanie sa dajú nastaviť a achievementy majú vlastný prepínač (`family_*` v `config.json`).
- **Zmenené správanie:** požičané hry, ktoré ste mali nainštalované, doteraz nenápadne bežali s ostatnými. Teraz počkajú, kým to dovolíte. Ručné spustenie jednej hry funguje vždy.
- **Len na čítanie:** program nikoho nepozýva, neodstraňuje a nič neschvaľuje. Potrebuje prihlásenie do Steamu a Steam neprezradí, kto práve hrá. Zatiaľ vyskúšané len s napodobnenými odpoveďami, nie so skutočnou rodinou.
- Achievementy a herný čas sa počítajú vášmu účtu, nie vlastníkovi. Hry pre viac hráčov s ochranou proti podvádzaniu nechajte na pokoji: zákaz za podvádzanie postihne aj vlastníka.
- Kópie sa počítajú: ak rodina vlastní viac kópií, než koľko iných ľudí nedávno hralo, jedna je voľná a hra smie bežať.

## Kým to beží

- Zoznam ukazuje každú hru s *hodinami teraz / cieľom*, zostávajúcim časom a stavom (beží, čaká, hotovo).
- **Automatická obnova** (predvolene každé 3 minúty) znova načíta knižnicu, takže novo získané hry sa pridajú samy.
- **Pohotovosť:** keď je všetko hotové, program čaká na nové hry, namiesto toho, aby skončil (`watch_for_new_games`).
- **Pauza, kým hráte** (0.7.2): ak sami spustíte skutočnú hru, idlovanie sa pozastaví a potom pokračuje.
- **Hranie na inom zariadení** (1.5.2): Idlovanie sa pozastaví, keď beží hra na vašom Steam Decku, notebooku alebo druhom PC, a pokračuje dve minúty po jej zatvorení. Hry, ktoré idluje sám tento program, sa nikdy nepočítajú, hoci ich Steam tiež ukazuje ako „Práve hrám“.
- **Pravým tlačidlom** na hru: spustiť len túto, preskočiť, otvoriť stránku v obchode, kopírovať AppID, zadať vlastnú cenu.

## Nástražný drôt: strážiť herný čas (1.9.4)

- **Všimne si to sama:** každých 10 minút sa aplikácia opýta Steamu na svoje vlastné hodiny. Ozve sa, keď dve hodiny nič nepribudlo, hoci hry bežia, keď sú vynechané jednotlivé hry, alebo keď sa aplikácia a Steam rozchádzajú o viac než 3 hodiny. Správa ide do protokolu, na PC aj do telefónu a potom nasleduje odvolanie poplachu.
- **Takmer žiadny falošný poplach:** Steam často hlási neskoro. Preto sa počíta len skutočný čas behu, poplach potrebuje viac kontrol za sebou, pauza, spiaci PC alebo chýbajúce odpovede Steamu spustia čakanie odznova a aplikácia sa učí, ako neskoro Steam zvyčajne hlási.
- **Vaša voľba:** všetky hranice sú v nastaveniach v časti „Nástražný drôt“. Treba kľúč Steam Web API; hry požičané z rodiny sa skontrolovať nedajú.

### Nástražný drôt: koľko chýba, prečo a ako to napraviť (2.8.6)

- **Koniec „niečo nie je v poriadku“:** nástražný drôt pomenuje každú postihnutú hru, s hodinami v aplikácii, hodinami na Steame, rozdielom medzi nimi a časom, odkedy Steam už nepočíta. Pod tým je pravdepodobná príčina, napríklad výpadok internetu s jeho časmi, na PC aj v telefóne.
- **Oprava jedným ťuknutím:** „Reštartovať hru“ hru ukončí, spustí znova a dobehne chýbajúci čas. S „Opravovať samo“ to aplikácia robí sama, najviac dvakrát na hru; potom povie, čo ešte pomáha. Oboje sa dá vypnúť a stránka ukazuje, čo sa opravilo a či Steam znova počíta.
- **Skorší poplach:** aktualizácia aplikácie už nespúšťa čakanie úplne odznova. Pri hre, ktorá sa už skončila, stačí na poplach 30 chýbajúcich minút namiesto troch hodín. Obe hranice sú v nastaveniach.

## Výpadok internetu: bežať ďalej, porovnať potom (2.5.1)

- **Zachová pokoj:** keď vypadne internet, aplikácia si to všimne, namiesto toho, aby sa sťažovala. Hry a achievementy bežia ďalej, čakajú len Bezplatné balíky. Raz za minútu (dá sa nastaviť, 1–60) sa pozrie, či je internet späť.
- **Potom kontrolný zoznam:** hneď ako je PC znova online, aplikácia porovná so Steamom, či dorazil herný čas a achievementy, a dobehne, čo chýba. Meria, nesľubuje: Valve píše, že achievementy sa posielajú dodatočne, o hernom čase však nehovorí nič.
- **Informačná tabuľa v telefóne:** keď aplikáciu v telefóne nabudúce otvoríte, raz cez ňu bude tabuľa: ako dlho bol PC preč, čo bežalo ďalej a čo dorazilo. Správa vám povie, keď je PC späť a ako porovnanie dopadlo.
- **Falošný poplach je preč:** počas výpadku aplikácia považovala vlastné skúšobné spojenie za hru, ktorú ste spustili („Spacewar“), a každú minútu reštartovala ďalšiu hru.

### Odškrtnite výpadky internetu, pozrite si ich neskôr a majte prehľad o všetkých IP adresách (2.8.5)

- **Odškrtnuté znamená preč:** oznam o výpadku má tlačidlo „Označiť ako prečítané“. Potom zmizne z prehľadu, na PC aj v každom telefóne. Predtým zostával celý deň.
- **História výpadkov:** PC si zapíše, kedy bol internet preč, ako dlho a či potom všetko dorazilo na Steam. PC aj telefón to ukazujú v časti „Internet a IP adresy“, s počtom, celkovým časom a najdlhším z nich. Ako dlho sa to uchováva, či sa počítajú krátke výpadky a či sa to vôbec zapisuje, je na vás (*Nastavenia → Vyrovnávacia pamäť*).
- **Ktoré zariadenie má ktorú IP:** rovnaká stránka uvádza adresy PC aj vašich telefónov: domáca sieť, mobilná sieť, VPN a adresa, ktorú vidí internet, s jej krajinou. Ťuknutie ju skopíruje. Adresa na internete pochádza od Cloudflare; môžete to vypnúť.

## Ochrana

- **Ochrana vrátenia peňazí** (0.6.3): hry kúpené pred menej než 14 dňami **a** hrané menej než 2 hodiny zostanú na pokoji, takže vás idlovanie nikdy nepripraví o právo na vrátenie peňazí.
- **Zoznam výnimiek:** hry s anti-cheatom sa nikdy nespustia.
- Steam dovoľuje 32 hier naraz na účet; program to nikdy neprekročí.

## Spánok PC (2.7.9)

Kým niečo beží, PC samo nezaspí. Keď je všetko hotové, môže sa na želanie uspať.

- **Koniec driemania:** kým beží herný čas, achievementy, bezplatné balíky alebo zberateľské karty, PC sám nezaspí. Obrazovka sa smie vypnúť a hneď ako práca skončí, PC môže spať ako zvyčajne. Pri napájaní z batérie je to vypnuté.
- **Počíta sa aj predaj (3.2.8):** kým sa váš inventár dáva na trh, PC nezaspí ani sa samo nevypne.
- **A potom zhasnúť, na požiadanie:** keď je všetko hotové, PC sa môže uspať, hibernovať alebo vypnúť. Predvolene je to vypnuté (*Nastavenia → Spánok PC*) a po jednom raze sa to samo opäť vypne, ak to nechcete zakaždým.
- **Nič sa nestratí:** najprv sa 10 minút nesmie nikto dotknúť myši ani klávesnice, potom okno pred všetkým odpočítava 2 minúty: zrušiť, neskôr alebo hneď. Žiadny program sa nikdy nezatvorí násilím; ak niečo nie je uložené, Windows sa opýta a PC zostane zapnutý.
- **Ohľaduplné:** čaká, kým hráte, kým iný program drží PC hore (film, sťahovanie) a ak chcete, aj v určitých hodinách. Behy, ktoré ste zastavili sami, sa nepočítajú ako hotové. Zruší to aj „Zastav všetko“ v telefóne.
- **Dobré vedieť:** zatvoriť veko alebo zvoliť spánok ručne funguje vždy. V Linuxe funguje vypnutie len v GNOME a KDE, lebo iné prostredia sa najprv nepýtajú otvorených programov; macOS nemá hibernáciu.

## Neviditeľnosť pre priateľov (3.2.9)

- Kým sa hry idlujú, Steam vás priateľom ukazuje ako offline. Potom sa vráti váš starý stav. Na profile sa nič nemení: hodiny a nedávno hrané hry tam zostávajú viditeľné tak, ako to dovoľujú vaše nastavenia súkromia.
- **Skryté, skôr než sa spustí prvá hra:** najprv sa zmení váš stav, potom prídu hry. Po poslednej hre sa vráti váš starý stav, aj keď program medzitým spadol alebo bol zatvorený.
- **Vypnuté, kým to nezapnete:** *Nastavenia → Neviditeľnosť pre priateľov*. Zvolíte neviditeľný alebo offline, stav potom, pre ktoré režimy a medzi ktorými hodinami. Stav, ktorý zmeníte sami, zostane.
- „Ako predtým“ funguje, len ak Steam programu váš stav povie. Ak nie, nič sa neskryje a protokol to uvedie. Pevný stav funguje vždy.
- **Aj v Androide a v iPhone:** stránky herného času a achievementov ukazujú, či ste skrytí, a „Ukázať ma teraz“ alebo „Znova ma skryť“ to pre tento beh zmení. V telefóne sú aj všetky nastavenia.
- Inak prvá hra čaká najviac 12 sekúnd a spustí sa, aj keď Steam nespolupracuje. (*Spúšťať hry, až keď som skrytý*)

## Zaplatené ceny (3.3.0)

- Číta zo Steamu vašu vlastnú históriu nákupov, aby cena za hodinu počítala s tým, čo ste naozaj zaplatili. Potrebuje webové prihlásenie (sessionid a steamLoginSecure). Program len číta: nikdy nič nekúpi ani nevráti a zoznam zostáva na tomto PC.
- **Cena za hodinu konečne počíta s vašimi peniazmi:** zvoľte ako zdroj ceny „Čo som naozaj zaplatil (história nákupov)“ a cieľ aj štatistiky použijú to, čo ste zaplatili vo výpredaji, namiesto plnej ceny. Ak program niektorý názov nepozná, raz mu poviete, ktorá hra to je.
- Steam ukazuje len súčet košíka. Program ho rozdelí a takéto ceny označí ako odhad (≈).
- **Vrátenia na očiach:** Steam vezme hru späť do 14 dní a pri menej než 2 hodinách herného času. Zoznam ukazuje posledný deň a program vám povie, skôr než uplynie, alebo keď taká hra výrazne zlacnela. Rozhodnete a kliknete v Steame vy sami.
- **Aj v Androide a v iPhone:** stránka „Zaplatené ceny“ v knižnici ukazuje súčty, nákupy a lehoty, s hľadaním a filtrami. Vidia ju len telefóny správcu, ak na PC nezvolíte inak, a telefón si nič nenecháva.

## Koľko stojí idlovanie na elektrine (3.0.9)

- **Obyčajná suma namiesto pocitu:** stránka štatistík na PC a stránka *Herný čas* v telefóne ukazujú, koľko idlovanie stojí dnes, za 7 dní, tento mesiac, tento rok a spolu. Počítajú sa aj hodiny, ktoré už sú zaznamenané. Mnoho hier naraz je stále jeden PC, takže jeho spotreba sa počíta len raz.
- **Odhad, a tak je aj označený:** program nevie spotrebu zmerať. Začína typickými hodnotami (60 W, 0,373 € za kWh) a hovorí to, kým nezadáte vlastné. Ak hodnotu zmeníte, prepočíta sa aj minulosť.
- **Ak je PC zapnutý aj tak:** potom sa počíta len tých pár wattov navyše za idlovanie, vždy alebo v hodinách a dňoch, ktoré si zvolíte. Možná je aj druhá cena pre nočnú sadzbu a 30 mien.

## Jedno tlačidlo zastaví všetko (1.9.7)

- **Zastaviť všetko:** jedným kliknutím ukončí všetku bežiacu prácu: hry, achievementy, bezplatné balíky, zberateľské karty, hľadania aj sťahovania. Program zostane otvorený a automatické spúšťanie odpočíva, kým sami niečo nespustíte.
- **Zastaviť všetko a skončiť:** všetko čisto ukončí, uloží a potom program naozaj zatvorí, so všetkým na pozadí. Na rozdiel od X sa nikdy len nepresunie vedľa hodín.
- **Vaša voľba:** čo sa zastaví, či sa najprv opýta, ako dlho odpočíva automatické spúšťanie a koľko času dostanú hry na zatvorenie. Obe tlačidlá sú aj v ponuke ikony vedľa hodín.

## 🏆 Lovec rebríčkov (1.9.5)

- **Celkový herný čas s odpočtom naživo:** stránka štatistík spočíta hodiny celej vašej knižnice, offline, a na sekundu odpočítava do ďalšieho cieľa: 10 000, 20 000, 50 000 … alebo jeden každých 2 000 hodín, ako chcete. Odpočet sa hýbe, len kým bežia hry.
- **Vaše skutočné tempo:** program meria, koľko hodín denne sa naozaj nazbiera, namiesto toho, aby predpokladal 32 hier vo dne v noci. Ak sa váš cieľový herný čas dosiahne skôr než ďalší cieľ, povie to. K tomu patrí titul v rebríčku, od „Nováčik“ po „Pán hodín“.
- **Vaše miesto na Steam Ladder (2.1.2):** s vlastným kľúčom Steam Ladder vidíte aj svoje miesto vo svete, v regióne a v krajine a koho a kedy predbehnete ako ďalšieho. Bez kľúča funguje všetko ostatné rovnako. Kľúč získate vo svojom účte na steamladder.com, ukladá sa šifrovane a nejde nikam inam. Program sa sám pýta každých 10 minút (nastaviteľné, 3.0.0), častejšie len tlačidlom, a vedľa čísel odkazuje na steamladder.com.
- **Lovec rebríčkov: každé ďalšie miesto, aj hlboko pod prvou stovkou (2.9.2):** Postup každý deň: aplikácia si pri každom pohľade zapamätá vaše miesto na Steam Ladder. Vedľa krajiny, regiónu a sveta vidíte, koľko miest ste získali oproti predchádzajúcemu dňu (alebo týždňu, mesiacu, úplne prvému pohľadu). Ďalšie miesta: tabuľka ukazuje miesta hneď nad vaším, koľko hodín na ne treba a približne kedy tam budete. Kroky, počet riadkov aj porovnanie sa dajú nastaviť, až po každé jednotlivé miesto. Čísla namiesto mien: Steam Ladder prezradí aplikácii mená len najlepších 100. Hodiny pre miesta nižšie sa najprv odhadujú a asi po dni sa riadia vaším skutočným stúpaním. Aby sa vaše miesto naozaj pohlo, aplikácia pred pohľadom požiada Steam Ladder, aby váš profil prečítal znova, najviac každé 4 hodiny; dá sa to vypnúť.
- **Malá oslava, keď váš celkový herný čas dosiahne cieľ, na PC aj v telefóne (3.0.7):** 20 000 hodín sa stane len raz: keď váš celkový herný čas dosiahne cieľ, PC aj aplikácia v telefóne to povedia. Každý cieľ sa oslávi presne raz, aj po reštarte. Ak ste ho prekročili do 7 dní pred touto aktualizáciou, oslava sa dobehne. Neprekáža: malý lístok s tlačidlom „Ukázať obrázok“, nič viac. Počká, kým sami hráte, a v noci do rána. Obrázok na zdieľanie: vaše hodiny, dni bez prestávky, dátum a počet hier, na šírku, štvorec alebo na výšku. Na PC ho uložíte alebo skopírujete, v telefóne zdieľate. Dovtedy zostáva vo vašom zariadení. Všetky dosiahnuté ciele nájdete v časti Dosiahnuté ciele. Vaše ciele: 20 000 hodín je len začiatok. V časti Nastavenia → Lovec rebríčkov → Oslava cieľa zadáte, koľko ich chcete, aj s názvami, alebo oslávite ciele odpočtu. Nastaviť sa dajú aj konfety, tiché hodiny, farby a to, čo je na obrázku.
- **Opýtajte sa Steam Ladder znova jedným ťuknutím, v telefóne aj na PC (3.0.0):** Tlačidlo priamo pri číslach: „Opýtať sa Steam Ladder znova“ je v telefóne v časti Hodiny spolu a v okne na PC pod vašimi miestami. Telefón to odovzdá PC, kľúč zostáva tam. Krajina, región aj svet naraz: PC každých 10 minút načíta všetky tri. Prepínate medzi nimi pri ďalších miestach, bez novej otázky. Nové hodiny v pevných časoch: o 0., 4., 8., 12., 16. a 20. hodine aplikácia požiada Steam Ladder, aby váš profil prečítal znova. Ak odmietne, aplikácia to skúša každú minútu. Prvýkrát sa čaká na najbližší z týchto časov. Oba intervaly sa dajú nastaviť. Limit na očiach: dole vidíte, koľko z 1 000 otázok za hodinu táto aplikácia použila a odkedy môže Steam Ladder prečítať nové hodiny. Aplikácia počíta vlastné otázky, lebo Steam Ladder to neprezradí. Po „priveľa otázok“ má hodinovú pauzu.
- **Kalkulačka dobiehania pre rebríček herného času jednej hry (3.0.8):** Kedy koho predbehnete: napíšte hodiny iných hráčov, ak chcete, viacerých naraz. Aplikácia ukáže, ako dlho to potrvá a ktorý deň ste vpredu: ak prestanú, ak pôjdu ďalej ako doteraz a ak im hra beží nepretržite. Vaše vlastné hodiny tam už sú. Odkaz namiesto písania: vložte odkaz na verejný profil Steam a PC zistí hodiny aj tempo posledných dvoch týždňov priamo zo Steamu. Pri napísaných hodinách aplikácia tempo vypočíta, hneď ako ich o deň neskôr napíšete znova. Povie aj „nikdy“: hre sa započíta najviac 24 hodín denne, takže koho hra beží vo dne v noci, toho nedobehnete. Aplikácia vás upozorní aj na to, keď by cieľový herný čas hru zastavil skôr. Kde to nájdete: pravé tlačidlo na hre v zozname herného času → „Dobehnúť v rebríčku …“, alebo tlačidlo „Kalkulačka dobiehania“ na stránke štatistík. Telefón ukazuje výsledok na stránke hry. Rebríčky jednotlivých hier na steamladder.com aplikácia nečíta; otvorí ich odkaz.
- **Lovec rebríčkov: miesta a hodiny v jednom zozname a karty s číslami hore (3.0.1):** Jeden zoznam namiesto dvoch: ďalšie miesta aj ciele v hodinách sú v jednom zozname, zoradené podľa hodín. Každý riadok ukazuje miesto aj hodiny vedľa seba. Pri cieli ako 20 000 h tak vidíte aj to, na ktoré miesto vedie (≈ = odhad). Ľahšie sa číta naprieč: každý druhý riadok je tieňovaný a riadok pod myšou vynikne. Nastavenia → Lovec rebríčkov → Tieňovať zoznam miest a cieľov ponúka riadky, stĺpce, oboje alebo nič. Najprv prehľad: karty s počtom titulov, celkovým herným časom, hodnotou účtu a achievementmi sú teraz nad lovcom rebríčkov. Dá sa to vypnúť (Ukazovať karty s číslami nad lovcom rebríčkov). Lepší odhad: rýchle či pomalé stúpanie už neskresľuje miesta blízko prvej stovky a každý riadok používa tempo uvedené nad zoznamom.

### Porovnanie len platených hier, živé hodiny v iPhone (2.4.9)

- **Dva súčty pod sebou:** lovec rebríčkov teraz ukazuje tabuľku s celou vašou knižnicou a len s platenými hrami: hodiny, hry, čo beží, tempo a ďalší cieľ. Oboje počíta každú sekundu.
- **Jeden prepínač na všetko:** nadpis, odpočet aj tabuľka cieľov sa prepínajú medzi *Všetko* a *Len platené hry*. Či sa hry, ktoré sa už nepredávajú, počítajú ako platené, je na vás.
- **(2.7.3) Nový pohľad na súčet: „Steam počíta“.** Vynechá hry, ktoré Steam ešte spoznáva, na PC aj v aplikáciách v telefóne, s vlastným odpočtom a cieľmi. V telefóne prepnete ťuknutím na riadok.
- **(2.7.6) Celkový herný čas až na 20 desatinných miest:** od štvrtého sa delí na hodiny, minúty, sekundy, milisekundy a tak ďalej až po attosekundy. Počíta naživo, na PC aj v aplikáciách v telefóne.
- **Úprimne o tom vtipe:** Steam počíta len minúty, odtiaľ počíta program. Jeho hodiny končia pri nanosekundách. Tri stupne pod nimi sú čistá šou a nastavenie to aj hovorí.
- **(2.8.4) Odpočet bez dlaždíc:** čas do ďalšieho cieľa je teraz napísaný ako celkový herný čas, v jednom obyčajnom riadku: 3 dni · 21 h · 47 min · 49 s. Celá oblasť je úspornejšia.
- **(2.8.4) Dva ciele naraz:** vedľa ďalšieho cieľa beží druhý odpočet k vzdialenému, 100 000 hodín, ak ho nezmeníte (*Nastavenia → Lovec rebríčkov → Druhý cieľ vedľa neho, v hodinách*, 0 = vypnuté). V úzkom okne stoja pod sebou.
- **(2.8.4) Súčet v dňoch:** pod celkovým herným časom čítate „= 730,4 dňa spolu“. Je to ten istý čas po prepočte, nič sa nepripočítava. Na želanie sa rozdelí na dni, hodiny, minúty a sekundy, alebo sa vypne (*Prepočítať pod ním celkový herný čas na dni*).
- **Aplikácia pre iPhone:** hodiny spolu ukazujú dve desatinné miesta a počítajú naživo, s rovnakým prepínačom pre platené hry.

## Odhadovaný čas (ETA)

Program sa učí, ako rýchlo naozaj pracuje a kedy je váš PC zvyčajne zapnutý. Čas konca je skutočný dátum. Podržte myš nad kartou odhadu a uvidíte, ako sa vypočítal.

**Celkový odhad (všetky režimy)** (1.0.7): pruh v hornej časti prehľadu spája bezplatné balíky, achievementy a herný čas. Bežia vedľa seba, takže celok je chvíľa, keď skončí ten *najpomalší* režim, nie súčet. Získané hry sa najprv odomknú a potom idlujú; achievementy a herný čas sa delia o 32 miest Steamu. Keď nič nebeží, ukáže vopred kroky bezplatných balíkov, ktoré ste zaškrtli.
