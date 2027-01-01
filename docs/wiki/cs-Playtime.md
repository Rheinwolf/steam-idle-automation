# Herní doba ⏱

## Herní doba se skládá z bloků, na vlastní stránce (3.1.7)

Plán se skládá z bloků, které běží jeden po druhém. Každý blok říká, které hry, jak dlouho a v jakém pořadí.

- **Které hry?** Všechny hry / Placené hry / Hry zdarma
- **Jak dlouho?** Pevně: dokud každá hra nemá … hodin / Náhodně: každá hra vlastní hodiny od … do … / Každá hra … hodin, ať už má cokoli / Dokud není cena za hodinu dost nízká / Cena za hodinu, hry bez ceny pevně / Tak dlouho, jak trvá dohrání hry / Jen pár minut, aby žádná nezůstala „nikdy nehraná“ / Dokud to nezastavím
- **A potom?** Další blok, až když jsou všechny hotové / Další blok využije volná místa hned

- **Bloky místo dlouhého seznamu nastavení:** co běží, jak dlouho a v jakém pořadí, se teď nastavuje přímo na stránce Herní doba. Plán se skládá z bloků, které běží po sobě, třeba: nejdřív placené hry na 36 až 384 hodin, pak každá bezplatná hra na 10 hodin. Plánů můžete mít víc a přepínat mezi nimi.
- **Náhodné hodiny, které vypadají skutečně:** každá hra dostane vlastní cíl mezi dvěma čísly, která zvolíte, od 1 minuty do 1 milionu hodin. Hází ho malá neuronová síť, která se učila ze skutečných herních dob: většina her zůstane u spodní hranice, pár se jich stane oblíbenými. Zná i obvyklou herní dobu 4 623 her. Všechno je uvnitř programu, na internetu se na nic neptá.
- **Nové pořadí:** největší postup první, počítáno v procentech cíle.
- **Vaše nastavení se přestěhuje samo:** první spuštění z něj udělá plán, který dělá totéž co dřív. Starý soubor zůstane vedle jako `config.before-plans.json`. Každý účet Steam má vlastní kostky.
- **Android a iPhone:** stejné bloky se otevřou ze stránky Herní doba v aplikaci.

## Skryjte jednotlivé hry ve všech seznamech (3.2.2)

- **Sejde z očí:** klikněte na hru pravým tlačítkem a zvolte „Skrýt hru“. Zmizí ze seznamů a pár sekund ji jedno kliknutí vrátí. Řádek pod seznamem říká, kolik her je skrytých, a otevře stránku, kde jich skryjete nebo zobrazíte mnoho najednou.
- **Běží dál:** skrytá hra se dál idluje a dál se počítá do součtů. To je rozdíl proti seznamu vyloučených, který hru zastaví, ale dál ji ukazuje.
- **Výběr je na vás:** skrýt jen na některých místech (herní doba a achievementy; statistiky, zprávy a nástroje; uložené hry, screenshoty a Workshop; telefon, hlas a umělá inteligence), ukázat skrytou hru, dokud běží, nechat skryté hry úplně na pokoji, nebo je vyjmout ze součtů. Každý účet Steam má vlastní skryté hry.
- **Android a iPhone:** klepněte na hru, pak na „Skrýt hru“. Stránka *Seznamy* ukazuje, kolik je jich skrytých, a vrátí jednu nebo všechny.

## Jak to funguje

Pro každou hru program spustí malý neviditelný pomocný proces. Ten přes vlastní knihovnu Steamu oznámí „jsem hra 12345“ – Steam ukazuje hru jako *spuštěnou* a počítá herní dobu. Skutečná hra se nikdy nespustí, nic se nestahuje a hra ani nemusí být nainstalovaná.

Jako kabát na židli v kavárně: místo se počítá jako obsazené, i když nikdo nejí.

## Které hry běží?

Ve frontě je celá vaše knihovna – koupené hry, bezplatné licence, nainstalované aplikace a nástroje a AppID, která jste přidali ručně – **kromě**:

- her, které už dosáhly **cílové herní doby**,
- her na **seznamu vyloučených** (ve výchozím stavu hry pro více hráčů s ochranou proti podvádění),
- her, které se ještě dají **vrátit** (ochrana vrácení peněz, viz níže),
- her, které jste přeskočili pravým tlačítkem.

- **Záložky nad seznamem herní doby:** *Všechny*, *Otevřené*, *Hotové* a *Přeskočené*, každá s počtem her, stejně jako u Achievementů a Free Packages.
- **Vždy živě:** hra, která dosáhne cíle, se sama přesune z *Otevřené* do *Hotové*. Zvolené pořadí zůstává a Herní doba i Achievementy si každá pamatují vlastní záložku.

## Cíl a limity

| Nastavení | Význam |
|---|---|
| Cílová herní doba (`skip_above_hours`) | každá hra běží, dokud nemá tolik hodin (plus asi 6 minut rezervy), potom skončí. `0` = žádný cíl |
| Hodin na hru (`hours_per_game`) | horní mez pro jeden běh, `0` = bez limitu |
| Hry najednou (`max_parallel`) | 1–32, výchozí 30 |
| Pořadí (`playtime_order`) | nejdřív nejméně zbývajících hodin (výchozí), nejvíc zbývajících, název A–Z / Z–A, náhodně |
| Druh cíle (`target_mode`) | `hours` = jeden pevný cíl, `price` = každá hra, dokud její **cena za hodinu** nedosáhne cíle (od 0.8.3) |

**Cena za hodinu (0.8.3):** hra, která stála 0,49 €, běží, dokud se 0,49 € ÷ hodiny nezaokrouhlí na 0,00 € → 98 h. Horní mez (`price_max_hours`) brání tomu, aby drahé hry potřebovaly tisíce hodin. Zdroje cen: běžná cena na Steamu, současná cena, historicky nejnižší cena (IsThereAnyDeal, vlastní bezplatný klíč) nebo vaše vlastní ceny (pravé tlačítko › *Nastavit vlastní cenu*, nebo import z CSV).

**Kombinovaně (1.0.8):** `target_mode` = `combo` idluje hry s cenou až k cíli ceny za hodinu a všechno bez ceny (hry zdarma, aplikace, nástroje) až do pevné cílové herní doby. S cílovou herní dobou 0 běží jen hry s cenou.

**Idlovat tak dlouho, jak lidem trvá hru dohrát (1.6.4, `target_mode` = `beat`):** každá hra běží, dokud nemá čas, který lidé potřebují k dohrání: příběh, příběh s vedlejším obsahem nebo 100 %. Upravíte to procentem, hodinami navíc a dolní a horní mezí. Z IGDB, herní databáze Twitche, s vlastním bezplatným klíčem, nebo od vás: pravé tlačítko na hře nebo import souboru CSV. Vaše vlastní časy mají vždy přednost. HowLongToBeat programům své časy číst nedovolí, a tak nabídka pravého tlačítka jen otevře jeho hledání v prohlížeči.

**Živá změna (1.0.8):** všechny čtyři druhy cíle (pevná herní doba, nekonečně s oběma hodnotami 0, cena za hodinu, kombinovaně) lze přepnout, i když Herní doba běží; program se nejdřív zeptá a potom restartuje jen ty běžící hry, kterým se změní zbývající čas.

## Sdílená místa (herní doba + achievementy) (1.6.6)

Herní doba zaplní každé místo. Když čekají hry s novými achievementy, pozastaví se tolik her s herní dobou, kolik je potřeba, achievementy se odemknou a místo se vrátí. Musí běžet oba režimy.

- **Ve výchozím stavu vypnuto, vše nastavitelné:** počet míst, která hra uvolní místo (výchozí je ta nejdál od cíle), od kolika čekajících her, ochrana téměř hotových her, jak brzy se místo vrátí, a zvláštní limit pro pomalé odemykání. Několik her s achievementy najednou si půjčí odpovídající počet míst. Pozastavené hry pokračují jako první (`slot_share*` v `config.json`).
- Pokud se čekající hra sama idluje, použije své vlastní místo.
- Všech 32 míst je obsazených: hra, kterou spustíte sami, nezapíše žádnou herní dobu. Snižte číslo nebo zapněte pauzu, když hrajete.

### Achievementům uvolní místo ta správná hra (2.2.7)

- **Téměř dokončená hra už nečeká:** když Herní doba půjčuje místa Achievementům, pozastaví se teď vždy hra, která má k cíli nejdál. Po restartu, třeba kvůli aktualizaci, mohla hra se zbývajícími pár minutami čekat, zatímco jiná s mnoha hodinami běžela dál. Teď si obě místo vymění a pozastavená hra pokračuje jako první, jakmile se místo uvolní. Hry, které jste spustili ručně, si místo nechají.
- **Výchozí volba pro všechny:** *Nejdál od svého cíle* je výchozí pro hru, která uvolní místo, i u nových instalací. Pokud jste v nastavení zvolili jinou hru nebo jiné pořadí, zůstane to tak a nic se nevyměňuje.

## Playlisty a jen placené hry (2.0.8)

Do playlistu se vejde až 32 oblíbených her. Spustí je jedno tlačítko a běží, dokud je nezastavíte. Steam nepočítá víc než 32 her najednou.

- **Playlisty:** dejte až 32 oblíbených her do pojmenovaného seznamu, stiskněte jedno tlačítko a poběží, dokud je nezastavíte. Seznamů může být, kolik chcete; hru do některého přidáte kliknutím pravým tlačítkem.
- **Jen placené hry:** Herní doba pak bere jen hry, které mají cenu, na Steamu nebo zadanou vámi. Hry zdarma, tituly bez ceny a hry půjčené od rodiny zůstanou mimo.
- **Podle vás:** místo běhu do zastavení může mít seznam i určený počet hodin na hru. Pořadí, počet her najednou a seznam vyloučených lze nastavit u každého seznamu. Přepínat můžete i za běhu her.
- **Co běží:** *Celá knihovna* / *Jen placené hry* / *Playlisty* → *Upravit playlisty …* → *Spustit to teď*
- **Jak dlouho:**
  - dokud to nezastavíte
  - dokud každá hra nemá X h
  - X h na hru, potom zastavit
  - cíl z nastavení
- **Spouštět i hry ze seznamu vyloučených:** Pozor: v tom seznamu jsou online hry s ochranou proti podvádění, například Counter-Strike 2. Zůstanou venku, pokud to nechcete jinak.

## Hry zdarma a placené hry idlují po sobě a první seznam vybíráte vy (3.0.3)

- **Dvě tabulky nad sebou:** pod „Co běží“ teď najdete „Nejdřív hry zdarma, potom placené“ a „Nejdřív placené hry, potom zdarma“. Každý druh má vlastní tabulku a nikdy se nemíchají. Spodní začne, až když je horní hotová. Zvolené pořadí, například nejblíž k cíli, platí uvnitř každé tabulky.
- **Jen jeden druh:** vedle „Jen placené hry“ je nově i „Jen hry zdarma“.
- **Každou hru na pár minut:** žádná hra nezůstane „Nikdy nehrané“. Každá běží, dokud nemá 5 minut, a pak se spustí další. Počet minut si určíte sami (1 až 600) pod Nastavení → Herní doba a funguje to jen pro hry zdarma, jen pro placené, nebo pro jeden druh po druhém.
- **Rovnou ten seznam, který chcete:** Nastavení → Obecné → „První seznam zobrazení“ určuje, která záložka je vybraná, když přepnete na Herní dobu, Achievementy nebo Free Packages. Výchozí je „Všechny“, zvolte „Otevřené“ a už nikdy nebudete překlikávat. Každé zobrazení může mít svůj a aplikace v telefonu se přizpůsobí.
- **Vaše vlastní pravidla:** zvolte, kam patří hry bez ceny a hry půjčené od rodiny a jestli smí spodní tabulka využít místa, která horní nechá volná. Dělicí čáru mezi tabulkami lze přetáhnout.

## Co budu dnes hrát? (2.8.0)

Kostka vybere něco z vaší vlastní knihovny, abyste si pro jednou zahráli a ne jen idlovali. Co smí padnout, určujete vy.

- **Rozhoduje kostka:** nové tlačítko na stránce Herní doba náhodně vytáhne jednu až šest her a ukáže obrázek, vlastní hodiny, dobu dohrání a recenze. Odtud hru spustíte nebo nainstalujete, otevřete stránku v obchodě, necháte ji idlovat nebo přidáte do playlistu. „Už nikdy“ hru natrvalo vyřadí.
- **Počítá se jen skutečné hraní:** doba, kterou tento program idloval, se odečte. Hra se 100 idlovanými hodinami, kterou jste nikdy neviděli, se tak pořád počítá jako „nikdy pořádně nehrané“.
- **Kostku si upravíte:** nové, rozehrané nebo zapomenuté hry, jednotlivě i dohromady, žánr, doba dohrání, recenze, nainstalované nebo ne. Pod „Pokročilé“ je, co padá častěji, jak dlouho se návrh nezopakuje a vlastní podmínky jako u pravidel kolekcí.
- **Dobré vědět:** doby dohrání vyžadují váš vlastní bezplatný klíč IGDB. Hry, u kterých chybějí údaje, se účastní jen na vyžádání. Odečíst lze jen idlování zaznamenané tímto programem, ne jinými nástroji.

## Režim sebezničení (2.6.6)

- **Celá knihovna najednou, doopravdy:** *Herní doba → Co běží → Režim sebezničení*, nebo červené tlačítko na první stránce aplikace v telefonu. Ohnivě červené varování ukáže, kolik her to u vás je, a „Spustit“ zůstane zamčené nejméně 120 sekund, na PC i v telefonu. Čas měří samo PC.
- **Protokol, který pád přežije:** každý řádek jde rovnou na disk: každá spuštěná hra a k tomu každou sekundu paměť, procesor a popisovače. Po pádu aplikace ukáže, jak dlouho vaše PC přežilo, kolik her běželo a která byla poslední.
- **Záchranná síť:** před startem aplikace zkopíruje nastavení, seznamy a databáze. „Zastavit vše“ funguje vždycky, i z telefonu. Režim se po pádu, restartu ani aktualizaci nikdy nespustí ani nepokračuje sám a neodemyká žádné achievementy.
- Tohle není simulace. Herní doba se možná uloží, ale PC může zamrznout nebo spadnout s modrou obrazovkou. NEŽ začnete, všechno si uložte a zavřete všechny ostatní programy. O Steamu je známo, že počítá 32 her najednou. Jestli jich počítá víc, není prokázáno. Hry, které jste vyloučili, máte půjčené nebo je ještě můžete vrátit, zůstávají mimo.

### Režim sebezničení: nainstalované hry doopravdy, a žádný telefon ho nesmí spustit (3.0.2)

- **Teď i doopravdy:** pod „Druh sebezničení“ zvolíte, co se spustí: „Idluje se celá knihovna“ (jako dosud), „Všechny nainstalované hry doopravdy“, nebo „Obojí: nainstalované doopravdy, zbytek se idluje“. Skutečné hry se otevřou s okny, grafikou i zvukem. Zastavení je ukončí, v nouzi i násilím: neuložený postup je pryč.
- **Žádný telefon ho nesmí spustit, ani telefon správce:** tak je to od začátku. Místo červeného varování ukáže telefon zelenou stránku: „Uf, to jste měli štěstí! Tento režim na dálku spustit nemůžete. Vaše PC žije dál.“ Povolit to může jen PC, volbou „Telefony smějí tento režim spustit“. Zastavit ho lze vždycky.
- **Když to povolíte, varují oba:** červené varování v telefonu zůstává stejné. PC ho ukáže také, s názvem telefonu, časovačem a tlačítkem „Zneškodnit“.
- „Doopravdy“ znamená: Steam spustí hru, jako byste klikli na Hrát. Programy, nástroje a hry, které ještě potřebují aktualizaci, zůstávají mimo, stejně jako vše, co zadržují ochrany. Hry, které běží přes jiný launcher, možná budete muset zavřít sami.

## Sami spustíte 33. hru (1.9.9)

- **Sami spustíte 33. hru:** Steam počítá nejvýš 32 her najednou. Když je všechny využívá idlování a vy spustíte další, řekne vám to teď oznámení Windows, aplikace v telefonu i protokol, protože vaší hře se nemusí herní doba počítat.
- **Udělat místo (volitelné):** pokud chcete, ustoupí idlovaná hra, která má k cíli nejdál. Hodiny si nechá a pokračuje, jakmile svou hru zavřete. Která hra odejde, od kolika her, jak brzy a jak často se to dozvíte: vše lze nastavit.
- Steam počítá nejvýše 32 her najednou, takže se vaší hře nemusí započítat herní doba. Windows mohou zprávy zdržet, dokud běží hra na celou obrazovku; najdete je pak v centru oznámení.
- „Pozastavit, když sami hrajete“ je zapnuté: všechny idlované hry se pak stejně pozastaví.

### Zůstane u 32 her, když jednu spustíte sami (2.1.7)

- **Místo se udělá samo:** když spustíte hru, zatímco je obsazených všech 32 míst, ustoupí teď sama idlovaná hra, která má k cíli nejdál, obvykle během několika sekund. Vaše hra a idlované hry jsou dohromady zase 32 a seznam to ukazuje. Když svou hru zavřete, idlovaná hra pokračuje se svými hodinami. Pokud je zapnuto „Pozastavit, když sám hraji hru“, pozastaví se všechny idlované hry jako dřív.
- **Vaše nastavení se přizpůsobí:** dosud vám to program jen řekl, pokud jste to nezměnili. Při prvním startu se každá instalace jednou přepne na uvolnění místa. Pokud chcete raději jen zprávu, zvolte v nastavení *Jen mi to říct*; tato volba pak zůstane.
- **Po aktualizaci žádná 33. hra:** po restartu kvůli aktualizaci dala Herní doba místo stále běžící hry s achievementy jiné hře, takže chvíli běželo 33. Hry, které přes aktualizaci běží dál, si teď svá místa nechají.

## Hry z rodiny Steam (1.6.9)

- **Vidíte, čí hra to je:** hry, které vám půjčuje rodina Steam, se teď v knihovně objevují i s majitelem. Tabulka ukazuje, kdo kolik vlastní, sdílí a půjčuje si a které z vašich her rodina hrát nemůže a proč.
- **Idlování půjčených her je ve výchozím stavu vypnuté:** běžící půjčená hra zabírá v rodině jednu kopii. Po zapnutí nechává program na pokoji hry, které ostatní hráli v posledních 14 dnech, pokud není volná jiná kopie. Dny, kopie, počet her najednou i vynechané členy lze nastavit a achievementy mají vlastní přepínač (`family_*` v `config.json`).
- **Změněné chování:** půjčené hry, které jste měli nainstalované, dosud běžely nepozorovaně s ostatními. Teď čekají, dokud to nepovolíte. Ruční spuštění jednotlivé hry funguje vždycky.
- **Jen čte:** program nikoho nezve, nikoho neodebírá a nic neschvaluje. Potřebuje přihlášení ke Steamu a Steam neprozradí, kdo právě hraje. Zatím vyzkoušeno jen s napodobenými odpověďmi, ne se skutečnou rodinou.
- Achievementy a herní doba se počítají vašemu účtu, ne majiteli. Hry pro více hráčů s anti-cheatem nechte na pokoji: ban za podvádění zasáhne i majitele.
- Kopie se počítají: pokud rodina vlastní více kopií, než kolik lidí nedávno hrálo, jedna je volná a hra smí běžet.

## Za běhu

- Seznam ukazuje každou hru s údajem *hodin teď / cíl*, zbývajícím časem a stavem (běží, čeká, hotovo).
- **Automatické obnovování** (výchozí každé 3 minuty) znovu načte knihovnu, takže se nově přidané hry připojí samy.
- **Pohotovost:** když je všechno hotové, běh čeká na nové hry, místo aby skončil (`watch_for_new_games`).
- **Pauza, když hrajete** (0.7.2): když sami spustíte skutečnou hru, idlování se pozastaví a potom pokračuje.
- **Hraní na jiném zařízení** (1.5.2): idlování se pozastaví, když hra běží na vašem Steam Decku, notebooku nebo druhém PC, a pokračuje dvě minuty po jejím zavření. Hry, které idluje sám tento program, se nikdy nepočítají, i když je Steam také ukazuje jako „hraje“.
- **Pravé tlačítko** na hře: spustit jen tuto, přeskočit, otevřít stránku v obchodě, zkopírovat AppID, nastavit vlastní cenu.

## Nástražný drát: hlídat herní dobu (1.9.4)

- **Všimne si sama:** každých 10 minut se aplikace ptá Steamu na své vlastní hodiny. Ozve se, když dvě hodiny nic nepřibývá, i když hry běží, když jsou vynechané jednotlivé hry, nebo když se aplikace a Steam liší o víc než 3 hodiny. Zpráva jde do protokolu, na PC i do telefonu a potom následuje odvolání poplachu.
- **Skoro žádný planý poplach:** Steam se často hlásí pozdě. Proto se počítá jen skutečná doba běhu, poplach vyžaduje několik kontrol po sobě, pauza, spící PC nebo chybějící odpovědi Steamu spustí čekání znovu a aplikace se učí, jak velké zpoždění Steam obvykle má.
- **Vaše volba:** všechny meze jsou v nastavení pod „Nástražný drát“. Potřebuje klíč Steam Web API; hry půjčené z rodiny zkontrolovat nejde.

### Nástražný drát: kolik chybí, proč a jak to napravit (2.8.6)

- **Konec hlášky „něco je špatně“:** nástražný drát vyjmenuje každou postiženou hru, s hodinami v aplikaci, hodinami na Steamu, rozdílem mezi nimi a dobou, odkdy Steam nepočítá. Pod tím je pravděpodobná příčina, například výpadek internetu s časy, na PC i v telefonu.
- **Oprava jediným klepnutím:** „Restartovat hru“ hru ukončí, znovu spustí a dožene chybějící čas. S volbou „Opravovat automaticky“ to aplikace dělá sama, nejvýš dvakrát na hru; potom poradí, co dalšího pomůže. Obojí lze vypnout a stránka ukazuje, co bylo opraveno a jestli Steam zase počítá.
- **Dřívější poplach:** aktualizace aplikace už nespustí čekání znovu od začátku. U hry, která už skončila, stačí k poplachu 30 chybějících minut místo tří hodin. Obě hranice jsou v nastavení.

## Výpadek internetu: běžet dál a potom porovnat (2.5.1)

- **Zachová klid:** když internet vypadne, aplikace si toho všimne, místo aby si stěžovala. Hry a achievementy běží dál, čeká jen Free Packages. Jednou za minutu (lze nastavit, 1–60) se podívá, jestli je internet zpátky.
- **Potom kontrolní seznam:** jakmile je PC zase online, aplikace porovná se Steamem, jestli herní doba a achievementy dorazily, a dožene, co chybí. Měří, místo aby slibovala: Valve uvádí, že se achievementy odešlou později, o herní době ale nic neříká.
- **Informační tabule v telefonu:** až příště otevřete aplikaci v telefonu, jednou se přes ni zobrazí tabule: jak dlouho bylo PC pryč, co běželo dál a co dorazilo. Zpráva vám řekne, kdy je PC zpátky a jak porovnání dopadlo.
- **Planý poplach je pryč:** během výpadku považovala aplikace vlastní zkušební spojení za hru, kterou jste spustili („Spacewar“), a každou minutu restartovala jinou hru.

### Odškrtněte výpadky internetu, dohledejte je později a uvidíte všechny IP adresy (2.8.5)

- **Odškrtnuto znamená pryč:** upozornění na výpadek má tlačítko „Označit jako přečtené“. Potom zmizí z přehledu, na PC i ve všech telefonech. Dřív tam zůstávalo celý den.
- **Historie výpadků:** PC si zapisuje, kdy byl internet pryč, na jak dlouho a jestli potom všechno dorazilo na Steam. PC i telefon to ukazují pod „Internet a IP adresy“, s počtem, celkovou dobou a nejdelším výpadkem. Jak dlouho se to uchovává, jestli se počítají krátké výpadky a jestli se to vůbec zapisuje, je na vás (*Nastavení → Mezipaměť*).
- **Které zařízení má kterou IP:** stejná stránka vypisuje adresy PC a vašich telefonů: domácí síť, mobilní síť, VPN a adresu, kterou vidí internet, i se zemí. Klepnutím ji zkopírujete. Adresa na internetu pochází od Cloudflare; lze to vypnout.

## Ochrana

- **Ochrana vrácení peněz** (0.6.3): hry koupené před méně než 14 dny **a** hrané méně než 2 hodiny se nechají na pokoji, takže vás idlování nikdy nepřipraví o právo na vrácení.
- **Seznam vyloučených:** hry s ochranou proti podvádění se nikdy nespustí.
- Steam dovolí 32 her najednou na účet; přes to program nikdy nejde.

## Spánek PC (2.7.9)

PC samo neusne, dokud něco běží. Když je všechno hotové, může se na přání uspat.

- **Už žádné klimbání:** dokud běží herní doba, Achievementy, balíčky zdarma nebo sběratelské karty, PC samo neusne. Obrazovka se vypnout smí a jakmile práce skončí, smí PC spát jako obvykle. Při napájení z baterie je to vypnuté.
- **Počítá se i prodej (3.2.8):** dokud se váš inventář vystavuje na trh, PC také neusne ani se samo nevypne.
- **A potom zhasnout, na přání:** když je všechno hotové, může se PC uspat, přejít do hibernace nebo vypnout. Ve výchozím stavu vypnuto (*Nastavení → Spánek PC*) a po jednom použití se to samo zase vypne, pokud to nechcete pokaždé.
- **Nic se neztratí:** nejdřív se 10 minut nikdo nesmí dotknout myši ani klávesnice, pak okno přes všechno odpočítává od 2 minut: zrušit, později, nebo teď. Žádný program se nikdy neukončuje násilím; pokud je něco neuložené, Windows se zeptají a PC zůstane zapnuté.
- **Ohleduplné:** čeká, když hrajete, když jiný program drží PC vzhůru (film, stahování) a na přání i v určitých hodinách. Běhy, které jste zastavili sami, se nepočítají jako dokončené. Zruší to i „Zastavit vše“ v telefonu.
- **Dobré vědět:** zavřít víko nebo sami zvolit spánek lze vždycky. Na Linuxu funguje vypnutí jen v GNOME a KDE, protože jiná prostředí se otevřených programů předem neptají; macOS hibernaci nemá.

## Neviditelní pro přátele (3.2.9)

- Zatímco se hry idlují, Steam vás přátelům ukazuje jako offline. Potom se vrátí váš původní stav. Na vašem profilu to nic nemění: hodiny a nedávno hrané hry tam zůstávají vidět, jak dovoluje vaše nastavení soukromí.
- **Skryto dřív, než se spustí první hra:** nejdřív se změní váš stav, hry následují. Po poslední hře se vrátí váš původní stav, i když program mezitím spadl nebo byl zavřený.
- **Vypnuto, dokud to nezapnete:** *Nastavení → Neviditelnost pro přátele*. Zvolíte neviditelný nebo offline, stav potom, pro které režimy a mezi kterými hodinami. Stav, který změníte sami, zůstane.
- „Jako předtím“ funguje, jen když Steam programu řekne váš stav. Pokud ne, nic se neskryje a protokol to uvede. Pevně zvolený stav funguje vždy.
- **I na Androidu a iPhonu:** stránky herní doby a achievementů ukazují, zda jste skrytí, a „Ukázat mě teď“ nebo „Znovu mě skrýt“ to pro tento běh změní. V telefonu jsou i všechna nastavení.
- Jinak první hra počká nejvýš 12 sekund a spustí se, i když Steam nespolupracuje. (*Spouštět hry, až když jsem skrytý*)

## Zaplacené ceny (3.3.0)

- Načte vaši vlastní historii nákupů ze Steamu, takže cena za hodinu počítá s tím, co jste opravdu zaplatili. Potřebuje webové přihlášení (sessionid a steamLoginSecure). Program jen čte: nikdy nic nekoupí ani nevrátí a seznam zůstává na tomto PC.
- **Cena za hodinu konečně počítá s vašimi penězi:** jako zdroj cen zvolte „Co jsem opravdu zaplatil(a) (historie nákupů)“ a cíl i statistiky použijí místo plné ceny to, co jste zaplatili ve výprodeji. Když program název nepozná, jednou mu řeknete, která hra to je.
- Steam ukazuje jen celkovou částku košíku. Program ji rozdělí a takové ceny označí jako odhad (≈).
- **Vrácení peněz na očích:** Steam vezme hru zpět do 14 dnů a s méně než 2 hodinami herní doby. Seznam ukazuje poslední den a program vám dá vědět, než uplyne nebo když taková hra výrazně zlevnila. Rozhodujete a ve Steamu klikáte vy sami.
- **I na Androidu a iPhonu:** stránka „Zaplacené ceny“ v knihovně ukazuje součty, nákupy a lhůty, s hledáním a filtry. Vidí ji jen telefony správců, pokud na PC nezvolíte jinak, a telefon si nic nenechává.

## Kolik stojí idlování na elektřině (3.0.9)

- **Prostá částka místo pocitu:** stránka statistik na PC a stránka *Herní doba* v telefonu ukazují, kolik idlování stojí dnes, za 7 dní, tento měsíc, letos a celkem. Počítají se i hodiny, které už jsou zaznamenané. Mnoho her najednou je pořád jedno PC, takže se jeho příkon počítá jen jednou.
- **Odhad, a tak i označený:** program neumí spotřebu změřit. Začíná s typickými hodnotami (60 W, 0,373 € za kWh) a říká to, dokud nezadáte vlastní. Když hodnotu změníte, minulost se přepočítá.
- **Když je PC zapnuté tak jako tak:** pak se počítá jen těch pár wattů navíc za idlování, vždy, nebo v hodinách a dnech, které zvolíte. Možná je i druhá cena pro noční sazbu a 30 měn.

## Jedno tlačítko zastaví všechno (1.9.7)

- **Zastavit vše:** jediným kliknutím ukončí veškerou běžící práci: hry, achievementy, Free Packages, sběratelské karty, hledání i stahování. Program zůstane otevřený a automatické starty odpočívají, dokud něco sami nespustíte.
- **Zastavit vše a ukončit:** všechno čistě ukončí, uloží a pak program úplně zavře, i se vším na pozadí. Na rozdíl od X se nikdy jen neschová vedle hodin.
- **Podle vás:** co se zastaví, jestli se program nejdřív zeptá, jak dlouho automatické starty odpočívají a kolik času hry dostanou na zavření. Obě tlačítka jsou i v nabídce ikony vedle hodin.

## 🏆 Lovec příček (1.9.5)

- **Celková herní doba s živým odpočtem:** stránka statistik sečte hodiny celé vaší knihovny, offline, a na sekundu přesně odpočítává do dalšího cíle: 10 000, 20 000, 50 000 … nebo každých 2 000 hodin, jak chcete. Odpočet se hýbe, jen když běží hry.
- **Vaše skutečné tempo:** program měří, kolik hodin denně se opravdu sejde, místo aby předpokládal 32 her nepřetržitě. Pokud dosáhnete cílové herní doby dřív než dalšího cíle, řekne to. K tomu patří titul, od „Nováček“ po „Pán hodin“.
- **Vaše místo na Steam Ladder (2.1.2):** s vlastním klíčem Steam Ladder vidíte i své pořadí ve světě, v regionu a v zemi a koho předběhnete jako dalšího a kdy. Bez klíče funguje všechno ostatní stejně. Klíč pochází z vašeho účtu na steamladder.com, ukládá se zašifrovaný a nikam jinam nejde. Program se sám ptá každých 10 minut (nastavitelné, 3.0.0), častěji jen tlačítkem, a vedle čísel odkazuje na steamladder.com.
- **Lovec příček: každé další místo, i hluboko pod nejlepší stovkou (2.9.2):** Pokrok každý den: aplikace si při každém pohledu pamatuje vaše místo na Steam Ladder. Vedle země, regionu a světa vidíte, o kolik míst jste si polepšili od předchozího dne (nebo za týden, měsíc, od úplně prvního pohledu). Další místa: tabulka ukazuje místa hned nad vaším, kolik hodin stojí a zhruba kdy se tam dostanete. Kroky, počet řádků i srovnání lze nastavit, až po každé jednotlivé místo. Čísla místo jmen: Steam Ladder aplikaci prozradí jen jména nejlepších 100. Hodiny pro místa pod nimi se nejdřív odhadují a asi po dni sledují váš skutečný vzestup. Aby se vaše místo opravdu hýbalo, požádá aplikace Steam Ladder před pohledem o nové přečtení vašeho profilu, nejvýš každé 4 hodiny; to lze vypnout.
- **Malá oslava, když vaše celková herní doba dosáhne cíle, na PC i v telefonu (3.0.7):** 20 000 hodin přijde jen jednou: když vaše celková herní doba dosáhne cíle, PC i aplikace v telefonu to řeknou. Každý cíl se slaví přesně jednou, i po restartu. Pokud jste ho překročili až 7 dní před touto aktualizací, oslava se dožene. Nepřekáží: malé upozornění s tlačítkem „Zobrazit obrázek“, nic víc. Čeká, dokud sami hrajete, a v noci až do rána. Obrázek ke sdílení: vaše hodiny, dny bez přestávky, datum a počet her, na šířku, čtvercový nebo na výšku. Na PC ho uložíte nebo zkopírujete, v telefonu sdílíte. Do té doby zůstává na vašem zařízení. Všechny dosažené cíle se drží pod Dosažené cíle. Vaše cíle: 20 000 hodin je jen začátek. V Nastavení → Lovec příček → Oslava u cíle jich zadáte, kolik chcete, i s názvy, nebo slavte cíle odpočtu. Nastavit lze i konfety, klidové hodiny, barvy a co je na obrázku.
- **Zeptejte se Steam Ladder znovu jedním klepnutím, v telefonu i na PC (3.0.0):** Tlačítko přímo u čísel: „Zeptat se Steam Ladder znovu“ je v telefonu pod Celkové hodiny a v okně na PC pod vašimi místy. Telefon to předá PC, klíč zůstává tam. Země, region a svět najednou: každých 10 minut PC načte všechny tři. U dalších míst mezi nimi přepínáte bez nového dotazu. Nové hodiny v pevných časech: v 0, 4, 8, 12, 16 a 20 hodin aplikace požádá Steam Ladder o nové přečtení vašeho profilu. Když odmítne, zkouší to aplikace znovu každou minutu. Napoprvé počká na nejbližší z těchto časů. Oba intervaly lze nastavit. Limit na očích: dole vidíte, kolik z 1 000 dotazů za hodinu tato aplikace využila a odkdy může Steam Ladder přečíst nové hodiny. Aplikace počítá své vlastní dotazy, protože Steam Ladder to neřekne. Po „příliš mnoho dotazů“ si dá hodinu pauzu.
- **Kalkulačka dohánění pro žebříček herní doby jedné hry (3.0.8):** Kdy koho předběhnete: napište hodiny ostatních hráčů, klidně několika najednou. Aplikace ukáže, jak dlouho to potrvá a který den budete vepředu: pokud přestanou, pokud budou pokračovat jako dosud a pokud to poběží 24/7. Vaše vlastní hodiny už tam jsou. Odkaz místo psaní: vložte odkaz na veřejný profil na Steamu a PC si hodiny i tempo posledních dvou týdnů vezme přímo ze Steamu. U napsaných hodin aplikace tempo dopočítá, jakmile je o den později napíšete znovu. Řekne i „nikdy“: hra počítá nejvýš 24 hodin denně, takže kdo ji nechává běžet nepřetržitě, toho dohnat nejde. Aplikace vás také varuje, když by cílová herní doba hru zastavila dřív. Kde to najdete: pravé tlačítko na hře v seznamu herní doby → „Dohnat v žebříčku …“, nebo tlačítko „Kalkulačka dohánění“ na stránce statistik. Telefon ukazuje výsledek na stránce hry. Žebříčky jednotlivých her na steamladder.com aplikace nečte; otevře je odkaz.
- **Lovec příček: místa a hodiny v jednom seznamu a karty s čísly nahoře (3.0.1):** Jeden seznam místo dvou: další místa a cíle v hodinách stojí v jednom seznamu, seřazené podle hodin. Každý řádek ukazuje místo i hodiny vedle sebe. U cíle jako 20 000 h vidíte i to, ke kterému místu vede (≈ = odhad). Lépe se čte napříč: každý druhý řádek je podbarvený a řádek pod myší vystoupí. Nastavení → Lovec příček → Podbarvit seznam míst a cílů nabízí řádky, sloupce, obojí nebo nic. Nejdřív přehled: karty s tituly, celkovou herní dobou, hodnotou účtu a achievementy teď stojí nad Lovcem příček. To lze vypnout (Ukazovat karty s čísly nad Lovcem příček). Lepší odhad: rychlý nebo pomalý vzestup už nezkresluje místa blízko nejlepší stovky a každý řádek používá tempo uvedené nad seznamem.

### Porovnat jen placené hry, hodiny živě na iPhonu (2.4.9)

- **Dva součty pod sebou:** Lovec příček teď ukazuje tabulku s celou knihovnou a jen s placenými hrami: hodiny, hry, co běží, tempo a další cíl. Oba se počítají každou sekundu.
- **Jeden přepínač na všechno:** nadpis, odpočet i tabulka cílů se přepínají mezi *Všechno* a *Jen placené hry*. Jestli se hry, které se už neprodávají, počítají jako placené, je na vás.
- **(2.7.3) Nový pohled na součet: „Počítá Steam“.** Vynechá hry, o kterých se Steam teprve učí, na PC i v aplikacích v telefonu, s vlastním odpočtem a cíli. V telefonu se přepíná klepnutím na řádek.
- **(2.7.6) Celková herní doba až na 20 desetinných míst:** od čtvrtého se dělí na hodiny, minuty, sekundy, milisekundy a tak dál až po attosekundy. Počítá živě, na PC i v aplikacích v telefonu.
- **Ten vtip přiznáváme:** Steam počítá jen minuty, program od nich počítá dál. Jeho hodiny končí u nanosekund. Tři stupně pod nimi jsou čistá show a nastavení to také říká.
- **(2.8.4) Odpočet bez dlaždic:** čas do dalšího cíle se teď píše jako celková herní doba, jedním prostým řádkem: 3 dny · 21 h · 47 min · 49 s. Celá oblast je úspornější.
- **(2.8.4) Dva cíle najednou:** vedle dalšího cíle běží druhý odpočet ke vzdálenému, 100 000 hodin, pokud to nezměníte (*Nastavení → Lovec příček → Druhý cíl vedle něj, v hodinách*, 0 = vypnuto). V úzkém okně stojí oba pod sebou.
- **(2.8.4) Součet ve dnech:** pod celkovou herní dobou čtete „= 730,4 dne celkem“. Je to stejný čas, jen přepočítaný, nic se nepřičítá. Když chcete, rozdělí se na dny, hodiny, minuty a sekundy, nebo ho vypnete (*Přepočítat celkovou herní dobu pod ní na dny*).
- **Aplikace pro iPhone:** celkové hodiny ukazují dvě desetinná místa a počítají se živě, se stejným přepínačem pro placené hry.

## Odhadovaný čas (ETA)

Program se učí, jak rychle opravdu pracuje a kdy bývá vaše PC zapnuté. Čas dokončení je skutečné datum. Najeďte na kartu ETA a uvidíte, jak se spočítal.

**Celkový odhad (všechny režimy)** (1.0.7): proužek nahoře v Přehledu spojuje Free Packages, Achievementy a Herní dobu. Běží vedle sebe, takže celek je chvíle, kdy skončí nejpomalejší režim – *úzké hrdlo* –, ne součet. U přidaných her se nejdřív odemykají achievementy a potom se idlují; Achievementy a Herní doba se dělí o 32 míst Steamu. Když nic neběží, ukazuje předem kroky Free Packages, které jste zaškrtli.
