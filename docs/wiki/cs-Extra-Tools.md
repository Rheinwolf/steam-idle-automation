# Další nástroje

Kromě idlování si program nese malý kufřík s nářadím. Většina je v **⚙ Nastavení** nebo na záložce **🎁 Free Packages**.

## 🃏 Sběratelské karty (0.7.1)
Idluje hry, ze kterých ještě mohou padat karty, a každých 20 minut kontroluje stránku odznaků (`cards_check_minutes`). Ve výchozím stavu 4 hry najednou (`cards_parallel`). Potřebuje přihlášení pro Free Packages.

1.6.1: **Farmit karty ve vašem pořadí:** sedm pořadí (nejméně zbývajících karet, nejméně hrané, náhodně …) a volitelné zahřívání, které nejdřív nechá běžet mnoho her vedle sebe, dokud z nich nemohou karty padat.

### Všechny zbývající sběratelské karty jedním vrzem, se zprávou, když karta dorazí (3.0.4)

- **Jedna za druhou:** tlačítko „Sběratelské karty“ vedle seznamu herní doby projde všechny hry, které ještě mají karty. Hry pod 3 hodiny se nejdřív společně zahřejí, pak každá běží sama až do poslední karty, ukončí se a spustí se další. Když běží víc her najednou, Steam karty skoro nedává.
- **Vidíte, když karta dorazí:** u každé hry je vidět, kolik karet zbývá a kdy zhruba přijde další. Seznam uchovává, co dorazilo, s názvem a časem, a váš telefon dostane zprávu: za každou kartu, za každou dokončenou hru, jen na konci, nebo nikdy. Aplikace v telefonu na to má stránku, ze které lze celý průchod i spustit a zastavit.
- **Herní doba a Achievementy mezitím čekají** a potom samy pokračují, takže po tu dobu nesbírají žádné hodiny. Pokud to nechcete, vypněte „Herní dobu a Achievementy mezitím pozastavit“; karty pak přicházejí pomaleji.
- **Vaše vlastní čísla zůstanou:** pokud jste dřív změnili počet her nebo zahřívání, je vybráno „Moje vlastní čísla“. Všichni ostatní mají místo čtyř her najednou „V jednom tahu (doporučeno)“.

### Hlídač karet (3.3.1)

- Nová hra s sebou často přináší sběratelské karty a nikdo je nezíská, dokud někdo nestiskne Spustit. Hlídač karet čte každých pár hodin vaši stránku odznaků a sběr spouští sám. Potřebuje webové přihlášení (sessionid a steamLoginSecure). Když ho zastavíte ručně, nechá tyto hry na pokoji, dokud nepřibudou další karty.
- **Vypnutý, dokud ho nechcete:** zvolte, jak často se dívá, zda sbírá, nebo vám jen řekne, zda se počítají všechny otevřené karty, nebo jen nové, kolik jich musí čekat a zda má běžící herní doba přednost.
- Karty potřebují víc než dvě hodiny herní doby, a tím končí právo na vrácení peněz. Se zapnutou ochranou vrácení hlídač čeká; ruční spuštění bere vždy každou hru.
- **I na Androidu a iPhonu:** stránka sběratelských karet říká, kdy se PC dívalo naposledy, kdy se podívá znovu a proč čeká. Jsou tam i všechna nastavení.

## 🛒 Inventář a trh (1.6.1)
- **Inventář a trh** (vedle sběratelských karet): všechny vaše předměty na Steamu s nejlevnější nabídkou, částkou po odečtení poplatků Steamu, hodnotou v drahokamech a tím, jestli víc vynese prodej, nebo drahokamy. U odznaků je vidět, které karty chybějí a co stojí. Vaše vlastní nabídky se porovnávají s nejlevnější.
- **Chybějící karty u výměnného bota:** seznam odznaků ukazuje, které chybějící karty má bot SteamCardExchange na skladě. Otevřete sadu a u každé chybějící karty uvidíte zásobu i cenu v kreditech. Jen se to ukazuje a odkazuje, aplikace nikdy neposílá nabídku výměny. Jeden dotaz pokryje všechny hry a platí 6 hodin. Běží jen na vaše přání, bez přihlášení a údajů o účtu. Filtr, limity i automatické zjišťování lze upravit (`market_trade_*`). (1.9.1)
- **Prodej jen po vašem ano:** dokud ho nepovolíte, je vypnutý. Potom vidíte přesný seznam s cenami a potvrdíte ho a Steam se ještě jednou zeptá ve své aplikaci v telefonu. Jeden kus každého předmětu a všechny lesklé karty zůstanou, drahé předměty se nabízejí jen po jednom, existuje denní limit a prodej, jehož odpověď se ztratila, se nikdy neopakuje.
- **Nastavitelné:** cenové pravidlo, nejnižší cena, pauzy, limity a další (`market_*`, `cards_order`, `cards_warmup_*` v `config.json`). Vyzkoušeno na ukázkových datech, ještě ne se skutečným prodejem na Steamu.

### Víc pro karty a trh (1.8.9)
- **Nejvyšší nákupní objednávka:** inventář ukazuje, kolik by za předmět někdo zaplatil právě teď. *Prodat nákupním objednávkám* prodá za tuto cenu hned, ale jen od nastaveného podílu z nejlevnější nabídky (výchozí 70 %).
- **Nové ceny pro vaše nabídky:** program spočítá nové ceny podle vašeho cenového pravidla a ukáže staré a nové vedle sebe. Změní se jen to, co potvrdíte. Nastavíte, jak hluboko smí cena klesnout a od jakého stáří a rozdílu se na ni sahá.
- **Balíčky karet:** nová záložka ukazuje, pro které hry můžete balíčky vyrobit, kolik drahokamů stojí a jestli se to vyplatí. Balíčky vyrobíte a otevřete přímo tam, po náhledu a vašem ano. Protože ani jedno nejde vrátit, je obojí vypnuté, dokud to nepovolíte.
- **Vyzkoušeno jen na ukázkových datech:** nic z toho zatím nikdo nezkoušel na skutečném účtu Steam. Začněte jedním levným předmětem.
- **„Nejste přihlášeni“, i když jste:** Steam vydává pro stránky své komunity samostatné přihlášení. Program si ho teď vyzvedne sám přes své přihlašovací okno; dřív posílal přihlášení z obchodu, které tam Steam odmítá. Stejnou příčinu mělo i získávání karet a počet předmětů zdarma ve výprodeji u pomocníka pro akce. Pokud program ještě nemá uložené přihlašovací okno, přihlaste se jednou znovu.

### Inventář jako samostatná stránka (1.9.3)
- **Všechno v jednom seznamu:** nová stránka *Inventář* v hlavním okně ukazuje všechny vaše inventáře na Steamu pohromadě: karty, pozadí, emotikony, balíčky karet i předměty z vašich her. Každý s hodnotou po odečtení poplatků Steamu, jako seznam nebo sečtené podle her, s filtry podle hry, druhu, stavu a ceny.
- **Všechno vyklidit:** *Prodat vše zobrazené* nabídne to, co váš filtr ponechá. Předtím vidíte každý předmět, počet kusů a kolik dostanete po poplatcích; bez vašeho ano se nic neprodá. Podle účtu pak Steam chce každou nabídku potvrdit ve své aplikaci v telefonu. Program vám to řekne, udělat to za vás ale nemůže.
- **Oblíbené jsou v bezpečí:** *Chránit / zrušit ochranu* zabrání tomu, aby se předmět prodal, proměnil v drahokamy nebo otevřel. *Předměty z této hry nikdy neprodávat* vynechá celou hru. Předměty nad nastavenou cenou (výchozí 2) se nabízejí jen po jednom.
- **Vlastní pravidla:** nejnižší cena, kusy, které zůstanou, druhy, denní limity, pauzy, sloupce a dvojité kliknutí se nastavují přímo na stránce. Okno trhu má dál vlastní, opatrnější pravidla. Seznam lze uložit jako soubor CSV.
- **Vyzkoušeno jen na ukázkových datech:** nic z toho zatím nikdo nezkoušel na skutečném účtu Steam. Začněte jedním levným předmětem.

### Vývoj cen celého trhu (2.4.4)
- **„Vývoj cen celého trhu“ (ve výchozím stavu vypnuto):** načte, kolik každý z asi 460 000 předmětů stál od svého vzniku: nejdřív vaše vlastní, pomalu a bez vašeho přihlášení. Trvá to zhruba šest až sedm týdnů běhu a zabere to asi půl gigabajtu; obojí program spočítá předem. Po každém restartu pokračuje, lze ho pozastavit a čeká, když se načítá váš inventář nebo seznam trhu. Rozsah, pořadí, období, tempo a velikost lze nastavit.
- **„Jak často aktualizovat“:** vaše vlastní předměty (denně) a celý trh (každých 7 dní, dřív 30) teď mají každé svůj interval, od denního po roční nebo jen ručně. Než by se celý trh načítal každý den, program vás varuje čísly: asi 14 GB stahování za měsíc.
- **Jednou načteno, dál zadarmo:** potom každá aktualizace seznamu trhu přidá novou cenu. Zobrazení trhu má sloupec za 30 dní a graf se otevře bez dalšího dotazu na Steam.

### Vyměňte si přebytečné sběratelské karty s přáteli (2.6.5)
- **„Výměny karet“ v inventáři:** aplikace porovná vaše přebytečné karty s veřejnými inventáři vašich přátel a vypíše výměny jedna za jednu, vždy stejná hra a stejný druh. Další lidi přidáte jejich odkazem pro výměnu.
- **Jen se dívá:** aplikace nikdy neodesílá, nepřijímá ani nepotvrzuje nabídku. Ukáže přesný seznam a otevře v prohlížeči výměnnou stránku Steamu; nabídku sestavíte, odešlete a potvrdíte sami. Zpráva do chatu je připravená ke zkopírování.
- **„Vyměnit karty“ v nastavení:** co smí kdo z vás dostat, kolik kusů zůstane, lesklé karty, hotové odznaky, cenový limit, přeskočené hry a pauza mezi dvěma inventáři. V úzkém okně teď inventář ukazuje místo useknutých záložek seznam.

### Seznam sledovaných předmětů s cenovým alarmem pro trh Steamu (2.6.1)
- **„Sledované“ v inventáři:** předměty tam přidáte pravým tlačítkem, ze svého inventáře nebo z celého trhu, nebo odkazem na stránku trhu. U každého zvolíte nejnižší a nejvyšší vysněnou cenu, růst nebo pokles v procentech, období a vlastní interval.
- **Jen vám to řekne:** alarm nikdy nic nekupuje ani neprodává a Steamu se ptá bez vašeho přihlášení. Zazní jednou, znovu se připraví, když se cena vrátí, a dorazí na PC i do telefonu. V hodinách klidu počká, až skončí.
- **„Cenový alarm“ v nastavení:** jak často kontroluje, která cena platí, kolik kontrol po sobě je třeba, připomenutí, hodiny klidu a pauza mezi dvěma dotazy. Při velké zátěži sám zpomalí.

### Inventář si pamatuje všechno (2.3.8)
- **Obsah i ceny zůstávají:** stránka Inventář se otevře hned s tím, co věděla naposledy, i offline nebo bez přihlášení. Staré ceny zešednou, místo aby zmizely. Podle staré ceny se nikdy nic neprodá; nejdřív se znovu zeptáme Steamu.
- **„Vývoj ceny“:** pravé tlačítko na předmětu ukáže graf s prodanými kusy, sloupec trendu za 30 dní a export do CSV. „Hodnota v čase“ ukazuje, kolik váš inventář stál den po dni.
- **„Celý trh“ (ve výchozím stavu vypnuto):** uloží do mezipaměti asi 460 000 předmětů s cenou a nabídkami a umožní v nich hledat. Ptá se pomalu a bez vašeho přihlášení, pamatuje si, kde skončil, a lze ho pozastavit. Všechny limity jsou možnosti nastavení.

### Kniha záznamů pro inventář (2.4.0)
- **Každý předmět má historii (ve výchozím stavu vypnuto):** po zapnutí si každé čtení inventáře s datem a časem zapíše, co je nové, pryč, víc, míň, dražší nebo levnější. Hra, jejíž inventář Steam nevydá, se nepočítá jako pryč. Dobu před zapnutím nelze dohnat.
- **„Historie“:** nové zobrazení vypíše všechny změny; „Co tam určitý den bylo“ ukáže, co jste který den vlastnili a kolik to tehdy stálo. Klikněte na předmět pravým tlačítkem a zvolte „Počet a cena v čase“ pro graf, seznam a export do CSV.
- **Sami určíte, jak dlouho:** 3, 7, 14 nebo 30 dní, 3 nebo 6 měsíců, 1 rok, všechno, nebo vlastní počet dní; pro všechny předměty nebo pro jeden. U kratší doby se program zeptá, než starší záznamy smaže. Inventář se může sám číst každých 24 hodin, takže žádný den neunikne.
- **Grafy** cen a hodnoty teď nabízejí i 3, 7 a 14 dní a 6 měsíců.

### Prodejte celý inventář vlastním tempem (3.2.5)

- **Rychlost určujete vy:** než prodej začne, náhled se zeptá, jak často se předmět vystaví: každých 5, 10, 15, 30 nebo 60 sekund, nebo jakýkoli počet od 2 sekund do 1 hodiny (výchozí je 10). Hned ukáže, jak dlouho to celé potrvá a kdy bude hotovo.
- **Aby Steam Guard stíhal:** pokud chcete, dejte si po určitém počtu předmětů delší přestávku, čekejte, dokud je příliš mnoho nabídek nepotvrzených, a zvolte pořadí (jako v seznamu, nejdřív nejdražší nebo nejlevnější, hru po hře). Potvrzování zůstává na vás, v aplikaci Steam.
- **Kdykoli pozastavit:** ukazatel říká, co je vystavené, kdy přijde další předmět a jak dlouho to ještě potrvá. Uprostřed můžete pozastavit, pokračovat, zastavit nebo změnit rychlost. Co už je vystavené, vystavené zůstane.
- **Android a iPhone:** dokud PC prodává, ukazuje totéž úvodní stránka, s pozastavením, zastavením a rychlostí. Telefon prodej nikdy nespustí ani nepotvrdí.

## 🧩 Koupit chybějící karty (3.2.7)
Spočítá, kolik které karty ještě potřebujete do zvolené úrovně odznaku, a otevře stránku Steamu se správně vyplněnými počty. Tlačítko tam stisknete sami; program nikdy nic nekupuje.

- **Správný počet od každé karty:** na odznak úrovně 5 potřebujete každou pětkrát. S 5 z 10 karet dostanete pět od každé chybějící a čtyři od každé, kterou už máte. Karty navíc a úrovně, které váš odznak už má, se odečtou.
- **Jedna sada, nebo mnoho najednou:** vyberte sady ručně, nebo přijměte návrh, třeba jen sady, které jste začali, jen hry s určitým počtem hodin, jen tolik a tolik sad nebo jen do určitého rozpočtu. Sady s jednou velmi drahou kartou lze vynechat.
- Na Steamu zkontrolujte ceny a stiskněte tam tlačítko. Steam zadá nákupní objednávky a potřebuje dost peněz ve vaší peněžence Steam. Koupené karty nelze týden prodat ani vyměnit. Nákupní objednávky, které ještě čekají, se tu nepočítají.
- **Kde to najdete:** tlačítko „Koupit chybějící karty“ v inventáři, mezi nástroji zdarma a v okně *Inventář, odznaky a trh*. „Do košíku na Steamu“ otevře stránku Steamu se vším vyplněným; když se to nevejde na jednu, stránky následují jedna po druhé.
- **I na Androidu a iPhonu:** „Koupit chybějící karty“ ve statistikách a na stránce sběratelských karet. Počítá PC, telefon otevře stránku Steamu ve svém prohlížeči, kde musíte být přihlášení.
- **Všech, nejen prvních deseti:** počítač teď postupně načítá ceny všech vyhovujících sad, ať je telefon otevřený, nebo ne. Ptá se Steamu dost pomalu, takže dlouhý seznam trvá několik hodin. Po restartu pokračuje tam, kde skončil. (3.9.8)
- **Stará cena zůstává vidět, s datem:** dříve po šesti hodinách zmizela a byla z ní zase „cena neznámá“. Košík se dál nikdy neplní podle starých cen; počítač se Steamu nejdřív zeptá znovu. (3.9.8)
- **Vidíte, jak daleko to je:** počítač i telefon ukazují například „120 z 507“ a říkají, proč nějaká cena ještě chybí. (3.9.8)
- **Nejdřív dokončit, co je rozdělané:** seznam teď ukazuje jen to, co chybí k dalšímu odznaku každé sady, takže z 22 karet na sadu zbude hrstka. Výpočet až do zvolené úrovně odznaku je vzdálený jedno klepnutí. (4.0.1)
- **Řazení podle vás:** nejméně chybějících karet, nejlevnější, nejhranější nebo podle názvu, teď i v telefonu. (4.0.1)
- **Co to přinese:** stránka říká, kolik odznaků a zhruba kolik peněz stojí další úroveň na Steamu a kolik XP dají všechny otevřené sady dohromady. Kompletní sady a karty, které ještě mohou padnout zdarma, se počítají zvlášť. (4.0.1)

## 🏅 Vaše úroveň na Steamu a nejlevnější cesta nahoru (3.3.5)

- **Kde stojíte:** okno „Úroveň na Steamu“ na kartě Free Packages ukazuje vaši úroveň, vaše XP a kolik jich chybí. Řekne i to, odkud vaše XP pocházejí a co vám vyšší úroveň přinese: víc místa v seznamu přátel, každých deset úrovní novou vitrínu a častější balíčky karet.
- **Nejlevnější cesta nahoru:** zvolte další úroveň, další celou desítku nebo vlastní úroveň. Program vybere odznaky, jejichž chybějící karty stojí nejméně, dopředu dá ty, které vyrobíte zdarma z karet, jež už máte, a sečte cenu.
- **Vaše pravidla:** cenová hranice pro jednu úroveň odznaku a jedna pro všechno dohromady, jak vysoko smí odznak jít, s lesklými kartami, nebo bez nich. Hry, ze kterých vám ještě padají karty zdarma, se vynechávají, pokud je nechcete zahrnout.
- **Nic se nekoupí samo:** otevře se vlastní stránka Steamu s chybějícími kartami a tlačítko stisknete tam vy. Před dalším nákupem se ta sada načte znovu, takže se nic nekoupí dvakrát.
- **I na Androidu a iPhonu:** stránka „Úroveň na Steamu“ v knihovně ukazuje úroveň, cíl i seznam. Telefony, které smějí PC ovládat, ho mohou nechat znovu se zeptat Steamu a hledat levnější sady. Na PC vybíráte, které telefony ji vidí.
- Potřebuje váš klíč Steam Web API a veřejný profil a pro cestu s kartami i přihlášení na webu Steamu. Pokud chcete, program se pravidelně dívá a řekne vám o každé nové úrovni; je to vypnuté, dokud to nezapnete.
- **Konec prázdného seznamu beze slova (3.7.5):** když cesta na další úroveň nic nenabízí, program pro PC i aplikace v telefonu teď řeknou proč a co pomůže, například že jsou vaše odznaky hotové nebo že z her ještě padají karty zdarma. Když Steam stránku znovu přestaví, řeknou i to.

## 🩺 Kontrola Steamu si všimne, když Steam něco změní (3.3.7)

- **Co dělá:** Steam občas beze slova přestaví své stránky a pak v tomto programu zůstane nějaký seznam prázdný. Okno „Kontrola Steamu“ na kartě Free Packages položí Steamu 26 otázek, které program pokládá i jinak, a u každé ukáže, zda je odpověď podle očekávání a co ji potřebuje.
- **Řekne, co se opravdu děje:** změnil Steam něco, vypršelo vaše přihlášení, nebyl přijat váš klíč Web API, je váš profil soukromý, nebo má Steam jen chvilkový výpadek? Každý řádek má vysvětlení srozumitelnými slovy a co můžete udělat.
- **Zpráva ke zkopírování:** jedno tlačítko zkopíruje výsledek jako text, aby oprava mohla začít na správném místě. Neobsahuje žádný klíč, žádný název účtu ani nic z vašich odpovědí.
- **Sama, pokud chcete:** program se pravidelně dívá a řekne vám, když Steam odpovídá jinak, a znovu, když to zase funguje. Ozve se, až když druhý pohled najde totéž, takže krátké škytnutí zůstane tiché. Je to vypnuté, dokud to nezapnete.
- **I na Androidu a iPhonu:** stránka „Kontrola Steamu“ v knihovně ukazuje každý řádek, nejdřív ty, které stojí za pohled. Telefony, které smějí PC ovládat, mohou kontrolu spustit. Na PC vybíráte, které telefony ji vidí.
- Jen čte: nic se nekupuje, neprodává ani nemění. Otázky, které potřebují váš klíč nebo přihlášení, se bez nich vynechají a každou můžete vypnout.

## 💖 Seznam přání a alarm na slevy (0.7.5)
*Seznam přání …* na záložce Free Packages: váš seznam přání s dnešními cenami, slevami a koncem akce. **Alarm na slevy** kontroluje každých N hodin (`wishlist_check_hours`) a zapíše řádek do protokolu, když hra dosáhne vaší nejmenší slevy (`wishlist_min_discount`, výchozí 50 %) nebo cenového limitu (`wishlist_max_price`). Každá cena se ohlásí jednou.

### Vysněné ceny pro váš seznam přání (3.3.3)

- **Řekněte si cenu:** každá hra na vašem seznamu přání může mít vlastní cenu, nejmenší slevu nebo „jen na nejnižší ceně“. Když to vyhovuje, dozvíte se to. Všechny ostatní hry se řídí vašimi obecnými pravidly a jednotlivé hry lze ztlumit.
- **Je to opravdu levné?** Seznam ukazuje nejnižší cenu vedle dnešní. S vaším vlastním bezplatným klíčem IsThereAnyDeal je to nejnižší cena, jakou kdy Steam chtěl; bez něj program používá ceny, které sám viděl.
- **Řečeno jednou a včas:** zpráva na PC, v telefonu a pokud chcete, i na Discordu a podobně, každá nabídka jednou. Pokud chcete, dostanete i připomínku pár hodin před koncem nabídky. Dosud byl jen řádek v protokolu. Program nikdy nic nekupuje.
- **I na Androidu a iPhonu:** stránka „Seznam přání a hlášení slev“ v knihovně ukazuje ceny, nejnižší ceny a konec nabídky, s hledáním a filtry. Telefony, které smějí PC ovládat, tam mohou nastavit ceny na přání. Na PC vybíráte, které telefony seznam vidí, a telefon si nic nenechává.

## 📅 Kalendář vydání (2.8.1)
Ukazuje, kdy vycházejí hry z vašeho seznamu přání na Steamu, a dá vám vědět předem. U některých her Steam uvádí přesný den, u jiných jen měsíc, čtvrtletí nebo rok; ty stojí pod měsícem, protože kalendář si žádný den nevymýšlí. Přihlášení není potřeba, ale seznam přání musí být veřejný nebo musí být zadaný klíč Web API.

- **Váš seznam přání jako kalendář:** *Free Packages → Kalendář vydání* ukazuje každou hru v den, kdy vyjde, s obrázkem, měsíc po měsíci nebo jako seznam s odpočtem. Jedním kliknutím otevřete stránku v obchodě.
- **Ozve se včas:** zprávu dostanete den předem, když hra vyjde, když je oznámeno datum a když se posune. Na PC, v telefonu a na přání i na Discordu a podobně. Jednotlivé hry lze ztlumit.
- **Nikdy si den nevymýšlí:** když Steam uvádí jen měsíc, čtvrtletí nebo rok, je hra pod měsícem, ne na vymyšleném dni.
- **S sebou:** všechny přesné dny lze uložit jako soubor kalendáře pro Google Kalendář, Outlook nebo telefon. Přihlášení není potřeba, seznam přání ale musí být veřejný, nebo musí být zadaný klíč Web API.

## 📰 Novinky vašich her (3.2.4)
Poznámky k aktualizacím a novinky od tvůrců vašich her, jak je zveřejňuje Steam. Není potřeba přihlášení ani klíč. Steamu se program ptá hru po hře: často na to, co hrajete, zřídka na zbytek.

- **Jeden seznam pro všechny vaše hry:** tlačítko „Novinky o vašich hrách“ na stránce *Statistiky* ukazuje poznámky k aktualizaci a oznámení her, které vlastníte, nejnovější první. Jen poznámky k aktualizaci, jen nepřečtené, jen hry s hvězdičkou, nebo hledání. Text čtete přímo v aplikaci, ve svém jazyce, pokud ho tvůrci přeložili. Pravé tlačítko na běžící hře otevře její vlastní novinky.
- **Řekne vám to, když chcete:** dejte oblíbeným hrám hvězdičku a dostanete zprávu, když se objeví něco nového, na PC, v telefonu a pokud chcete, i na Discordu a podobně. Více příspěvků se shrne do jedné zprávy.
- **Šetrné ke Steamu:** žádné přihlášení a žádný klíč. Aplikace se ptá hru po hře, nejvýše 240krát za hodinu: často na to, co hrajete, zřídka na zbytek. U velké knihovny trvá den nebo dva, než přijde na každou hru jednou řada. Jak často a pro které hry, lze nastavit.
- **Android a iPhone:** stejný seznam se otevře ze stránky *Knihovna* v aplikaci a stránka každé hry vede k jejím vlastním novinkám. Co přečtete na jednom zařízení, je přečtené na všech.

## 🔑 Uplatnit klíče (0.7.4)
Vložte mnoho klíčů Steam najednou; program je uplatní jeden po druhém a respektuje limit Steamu. Seznam výsledků (`keys_redeemed.json`) ukládá klíče jen **zamaskované**.

## 💾 Uložené hry (0.7.8)
Vypíše každou hru s uloženými pozicemi v cloudu Steamu na tomto PC. Zálohujte vybrané nebo všechny hry jako ZIP, ponechte N nejnovějších na hru (`savegame_keep`), obnovte kteroukoli zálohu. Před každou obnovou se nejdřív zálohují současné soubory. Přenos pozic na jiné PC: zkopírujte složku se zálohami, tam ji vyberte a obnovte.

**Místa uložených her mimo cloud Steamu (1.3.9):** s databází Ludusavi (otevřený seznam, stahuje se na vyžádání, drží se v mezipaměti a týdně se obnovuje podle ETag) najde okno i pozice v AppData, v Dokumentech, ve složce hry a v registru. Každé místo se ukládá přenositelně (`<winAppData>/…`), takže obnova funguje i na jiném PC. Možnosti: které hry, místa pozic a nastavení, jiné systémy, Proton, registr, bezpečnostní brzdy, další složky her – základní pohled a k tomu „Pokročilé“. Licence: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Editor uložených her (1.4.1):** *✏ Upravit uloženou hru…* otevře soubory vybrané hry a mění jednotlivé hodnoty: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs v registru a pozice zabalené přes gzip/zlib v jejich vlastním formátu, všechno ostatní jako hex (hledání čísel a textu, přepis bajtů). Zapisují se jen změněné hodnoty, zbytek zůstává bajt po bajtu. Před každým uložením se soubor zkopíruje do `savegames/editor/<AppID>/` (*Vrátit zpět* ho vrátí); když ho hra mezitím změnila, nezapíše se nic. Nejdřív hru zavřete. 22 možností (`save_editor_*`).

**Nová hlavní záložka *💾 Uložené hry* (1.4.7):** každá hra vaší knihovny v jednom seznamu a vedle ní pozice nalezené na tomto PC (složky cloudu Steamu a místa z Ludusavi): zdroj, soubory, velikost, poslední změna a dosavadní zálohy. Hledejte podle názvu nebo AppID, zobrazte všechny hry, jen ty s pozicemi nebo jen ty bez nich a řaďte podle názvu, poslední změny, velikosti nebo AppID – bez ohledu na to, co se idluje. *✏ Upravit uloženou hru…*, *💾 Zálohovat teď*, *📂 Otevřít složku* a *Zobrazit místa* pracují s vybranou hrou; *📄 Otevřít libovolný soubor…* otevře pozici, kterou hledání nenašlo. Dřív byl editor čtyři kliknutí hluboko v *Nastavení → Doplňky → Uložené hry*. *✏ Upravit uloženou hru…* otevře editor té hry rovnou, *🗂 Uložené hry …* otevře okno záloh s už vybranou hrou. Možnosti: hledat samo při otevření záložky, vypisovat i pozice her, které v knihovně nejsou, ukazovat zálohy a co udělá dvojklik (upravit, zobrazit místa, otevřít složku, zálohovat). Ukládá se v `config.json` (`savetab_*`).

**Uložené hry srozumitelně, nabídka cheatů a mody (1.5.7):**
- **Peníze místo hatmatilky:** peníze, zkušenosti, sušenky nebo orby se ukazují jako obyčejné hodnoty s rychlými tlačítky (+1 000 000, ×10, Max) a hotovými cheaty jako „všechno opravit“ nebo „všechny dovednosti“. První hry: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheaty a srozumitelný text:** toto nové tlačítko v záložce Uložené hry vypíše i kódy, konzolové příkazy a možnosti spuštění, které hry samy mají (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, celkem 20 her), a umístí hotovou uloženou pozici (Tomb Raider 2013, Just Cause 2).
- **Mody z vlastního repozitáře na GitHubu:** instalace, aktualizace i odebrání jediným kliknutím, jako první Buckshot Mod Menu. Instalátor se spustí, jen když jeho kontrolní součet odpovídá tomu, který uvádí GitHub.
- **Jen offline:** online hry a hry s ochranou proti cheatům zůstávají zamčené. Každá uložená pozice se před změnou zálohuje a potom znovu načte. Hodnoty u kamionů jsou ověřené na skutečných pozicích, ještě ale ne v běžící hře. Možnosti: `cheats_*` v `config.json`, včetně vlastních popisů her.

**Uložené hry her mimo Steam, bezpečnější ukládání do registru (2.5.5):**
- **Hry mimo Steam:** záložka *Uložené hry* teď najde i pozice her, které jste do Steamu přidali sami, a her ve složkách, které uvedete. Vyhledává je v databázi Ludusavi (asi 2 700 her, které na Steamu nejsou, a k tomu ty, které existují i jinde).
- **Vlastní hry:** pro všechno, co žádný seznam nezná, zadejte název a vyberte složky nebo soubory. Zálohování i obnova fungují jako u každé jiné hry. Celé disky a složky jako Dokumenty se odmítnou.
- **Pozice v registru se obnovují bezpečně:** před obnovou se teď zálohují i současné klíče registru a dotaz je vypíše. Zapisují se jen klíče, které databáze přiřazuje této hře; všechno ostatní v záloze zůstane venku. Když je jedna část zálohy poškozená, nezmění se vůbec nic.
- **Žádné poloviční hodnoty:** hry v Unity ukládají některá čísla v neobvyklé podobě, kterou zálohy dřív usekly v půlce. Teď se uchovávají bajt po bajtu. Nové možnosti: i klíče pro všechny uživatele, ponechat novější hodnoty nebo obnovit přesně, limit velikosti. Pozice v registru u her běžících na Linuxu přes Proton zatím zahrnuté nejsou.

### Uložené hry se zálohují samy (3.3.4)

- **Hrát, skončit, zálohováno:** když přestanete hru hrát, program zkopíruje její uložené pozice. Nejdřív je porovná s poslední zálohou, takže se nic nekopíruje dvakrát, když se nic nezměnilo.
- **Uklízí si po sobě:** zůstává pět automatických záloh na hru, nebo kolik jich chcete. Nastavit můžete i stáří a limit místa, které zaberou. Nejnovější zůstane vždy a zálohy, které jste udělali ručně, se tím nikdy nesmažou.
- **Vaše pravidla:** všechny hry, jen některé, nebo všechny až na některé. Pokud chcete, zálohuje i při spuštění hry nebo každých pár minut během hraní. Tlačítko „Zálohovat, co se změnilo“ to udělá hned pro všechny hry. Dozvíte se o tom, jen když se něco nepovede, po každé záloze, nebo nikdy.
- **I na Androidu a iPhonu:** stránka „Uložené hry“ v knihovně ukazuje, které hry mají zálohy, z kdy a jak velké. Telefony, které smějí PC ovládat, tam mohou zálohu spustit. Do telefonu nikdy nejde žádný soubor a zálohy se vracejí jen na PC.
- Funguje to, dokud program běží, pro hry, které spouštíte přes Steam. Na Macu Steam neříká, která hra běží, takže tam funguje jen tlačítko. Je to vypnuté, dokud to v nastavení nezapnete.

## 💽 Místo na disku a instalace (0.7.6)
Každá složka knihovny Steamu s volným místem, každá nainstalovaná hra podle velikosti a data posledního hraní, *Otevřít složku*, *Odinstalovat ve Steamu*. **Zbytky** (mezipaměť shaderů, soubory z Workshopu, opuštěná stahování her, které jsou pryč) jdou jen do **koše** – nikdy se nemažou natrvalo a nikdy ne složka hry.

### Které hry mohou pryč, když je disk plný (3.4.0)

- **Idlování není hraní:** Steam píše „naposledy hráno: dnes“ ke každé hře, která se idlovala. Program nejdřív odečte vlastní idlování, takže uvidíte, čeho jste se opravdu roky nedotkli.
- **Jen tolik, kolik je potřeba:** řeknete, kolik GB má být volných. Program označí právě dost her, nejdřív velké, které jste dlouho nehráli, a ještě předtím započítá to, co Steam zapomněl smazat.
- **Odinstaluje Steam:** vy vyberete, Steam se u každé hry ještě jednou zeptá. Seznam ukazuje, které hry mají zálohu uložených pozic, a jedno tlačítko nejdřív vytvoří ty chybějící. Hru můžete idlovat i bez instalace.
- **Vaše pravidla:** varovat pod určitým počtem GB nebo podílem disku; navrhovat nejdřív největší, nejdéle nehrané nebo nejméně hrané; nedávno hrané, nové a často hrané hry zůstávají; jednotlivé hry a disky lze natrvalo vynechat.
- **I na Androidu a iPhonu:** stránka „Uvolnit místo“ v knihovně ukazuje každý disk a stejný seznam. Telefony, které smějí PC ovládat, mohou hru ochránit. Z telefonu nelze nic odinstalovat.
- Seznam je v okně „Instalace a místo na disku“ na kartě „Uvolnit místo“. Zpráva o skoro plném disku je vypnutá, dokud ji nezapnete, v nastavení v části „Uvolnit místo na plných discích“. Odečíst lze jen idlování, které si tento program zapsal.

## 🗂 Uklidit kolekce (0.8.0, volitelné)
Vytvoří další kolekce Steamu podle pravidel, která zaškrtnete: žánr, skupiny herní doby, nainstalované, bezplatné licence, 100 % achievementů. **Samo od sebe se nestane nic.** Vašich kolekcí se nikdy nedotkne – program zapisuje jen kolekce s vlastní předponou (`SIA · `). Steam musí být zavřený; nejdřív vznikne záloha a *Obnovit zálohu* všechno vrátí.

### Kolekce, které se samy plní podle pravidel (1.5.3)
- **„Všechna dema“, „všechno se 100 % achievementů“, „všechno s hodnocením 90 % a lepším“:** v *🏷 Uklidit kolekce* udržuje každé pravidlo naplněnou jednu kolekci na Steamu – nebo jednu pro každý žánr, hlavní značku, hodnocení, druh, rok vydání či vývojáře.
- **Šablony a editor pravidel:** 16 hotových pravidel pod *Ze šablony*, nebo vlastní z 28 podmínek (typ, žánr, značky, hodnocení, achievementy, herní doba, cena, Steam Deck, vlastní kolekce …), spojených přes „všechny“ nebo „aspoň jedna“. Nejmenší velikost, „jen 20 nejlepších“ a výjimky jsou pod *Pokročilé*; počet odpovídajících her se ukazuje živě.
- **Nic bez náhledu a zálohy:** náhled jmenuje každou hru, která přibude (＋) nebo ubude (−), zapisují se jen změněné kolekce a záloha se nejdřív porovná s originálem. Dokud chybějí údaje z obchodu, je zápis zamčený. Vašich vlastních kolekcí se to nikdy nedotkne.
- **V pravidlech kolekcí (1.9.0):** nové podmínky jsou doba dohrání, jaký podíl z ní máte odehraný, dny od posledního hraní a ProtonDB, takže „ověřeno pro Steam Deck a pod 10 hodin“ je jedno pravidlo. K novým šablonám patří *Zvládnuto na 100 %* (100 % achievementů a odehráno déle, než trvá dohrání) a *Opuštěné* (rozehrané, nedokončené a měsíce nedotčené). ProtonDB se ptáme na jednu hru po druhé a jen u her, které splní všechny ostatní podmínky. Odpovědi zůstávají uložené. Dokud hodnocení chybí, je zápis kolekcí zamčený, takže žádná hra nevypadne omylem. Doby dohrání pocházejí z IGDB s vaším vlastním bezplatným klíčem nebo z časů, které jste zadali.

## 🧹 Zbytky po Steamu
Odstraní prázdné složky `shadercache` a osiřelé klíče registru odinstalovaných her (ve výchozím stavu zapnuto, `cleanup_steam_leftovers`). Tlačítka *Uklidit teď zbytky po Steamu* a *Restartovat Steam*.

## 👥 Účty Steam (1.5.9)
- **Jedno kliknutí místo přihlašování:** *Nastavení → Účty Steam* vypíše účty, které si Steam na tomto PC už pamatuje. Program zastaví, co běží, zavře Steam, nastaví druhý účet a Steam znovu spustí. Hesla se nikdy nečtou, nikdo se na ně neptá a neukládají se.
- **Každý účet má své věci:** dokončené hry, historie Free Packages, nastavení herní doby a achievementů, vyloučení, klíč Web API i přihlášení do obchodu patří jednomu účtu a vrátí se, když se vrátíte vy. Co se odděluje, si zvolíte. Když přepne jeden program, druhý ho následuje.
- **Nic se neztratí:** obě nastavení Steamu se před každým přepnutím zálohují a při chybě vrátí, přepnutí přerušené pádem se dokončí při dalším startu a program nakonec zkontroluje, kdo se doopravdy přihlásil.
- **Po přepnutí** se ve výchozím stavu nespustí nic; pokud chcete, spustí se to, co běželo předtím, nebo co na tom účtu běželo naposledy. Pod *Pokročilé*: doby čekání, počet záloh, offline režim, spustit Steam minimalizovaný, ukazovat přihlašovací jména (`account_*` v `config.json`).
- Přidání účtu: ve Steamu zvolte „Změnit účet“ (ne „Odhlásit se“), jednou se přihlaste a zaškrtněte „Zapamatovat si mě“.

## 🎪 Akce na Steamu (1.6.2)
- **Co běží a co ještě zbývá:** *Nastavení → Akce na Steamu* ukazuje aktuální výprodej, kolik jeho předmětů zdarma už máte, co je dnes hotové, a termíny příštích výprodejů, festivalů a Next Festu.
- **Nejdřív připomenutí:** ve výchozím stavu vám program jen dá vědět, na tomto PC i v telefonu, a každá zpráva přijde jednou. Pokud to povolíte, projde každý den vaši frontu objevů, ale jen dokud za ni výprodej něco dává, a s pauzou po každé hře. Vezme i samolepku dne zdarma, pokud ji výprodej má.
- **Nikdy peníze, body ani hlasy:** nic se nekupuje, neutrácejí se žádné body a hlas v Cenách služby Steam zůstává váš. Hry z fronty se potom počítají jako zobrazené. Když Steam něco změní, program to řekne a skončí, místo aby hádal.
- **Mnoho možností** pod *Pokročilé*: která fronta, kolik denně, pauza, denní doba, které zprávy, kolik dní předem (`event_*` v `config.json`). Oba programy sdílejí postup, takže se nic nedělá dvakrát. Zkontrolováno na simulovaném Steamu; kroky, které vyžadují přihlášení, ještě na skutečném účtu neběžely.
- Telefon potřebuje aplikaci verze 1.6.2 a ukazuje zprávu v jazyce programu na PC. Pomocník běží v oknech obou programů, ne v serverovém režimu.

## 📸 Screenshoty a soubory z Workshopu v jednom okně (1.6.3)
- **Každý screenshot na tomto PC:** seřazené podle her, s náhledem, hledáním, filtry a velikostí. Názvy her pocházejí z vašeho PC, takže to funguje i offline.
- **Mazání se záchrannou sítí:** Steam musí být zavřený, program se nejdřív zeptá a každý obrázek jde do záložního ZIPu. Jediným kliknutím se všechno vrátí, i se záznamem v seznamu Steamu.
- **Exportovat a přidat:** uložte obrázky jako ZIP nebo složku s čitelnými názvy, nebo vložte vlastní obrázky PNG a JPG do seznamu screenshotů Steamu. Program nic nenahrává ani nezveřejňuje, to děláte sami ve Steamu.
- **Workshop:** každá stažená položka s názvem, velikostí a stavem: aktuální, čeká novější verze, chybí, odebráno z Workshopu. Zbytky po hrách, které už nejsou nainstalované, jdou po dotazu do koše.
- **Možnosti:** `shots_*` a `workshop_*` v `config.json`. Zatím vyzkoušeno jen s vymyšlenými složkami Steamu, ne se skutečnou.

### Screenshoty se samy kopírují do vaší vlastní složky (3.3.8)

- **Stisknout F12, hrát dál, zase najít:** Steam schovává screenshoty do složek, které se jmenují číslem. Když přestanete hrát, program uloží kopii každého nového do vaší složky, s čitelným názvem jako „Half-Life 2 2026-12-28 21-04-10.jpg“ a s jednou složkou na hru.
- **Cestou i záloha ve vašem cloudu:** zvolte složku, kterou synchronizuje Proton Drive, OneDrive nebo jiná služba, a obrázky skončí i tam. Program sám nic nenahrává.
- **Vaše originály zůstávají, jak jsou:** složka Steamu se jen čte a ve vaší složce se nikdy nic nemaže ani nenahrazuje. Obrázek, který už tam je, se nekopíruje dvakrát a kopie, kterou vyhodíte, se nevrátí.
- **Vaše pravidla:** všechny hry, jen některé, nebo všechny až na některé; řazeno podle hry, roku nebo měsíce; i obrázky, které už máte, nebo jen nové. Program nechává na disku místo, 1000 MB, pokud nezvolíte jinak, a ozve se, jen když se něco nepovede.
- **I na Androidu a iPhonu:** stránka „Screenshoty“ v knihovně ukazuje, kolik obrázků která hra má a kolik z nich má kopii. Telefony, které smějí PC ovládat, mohou nechat nové zkopírovat. Malé náhledy v telefonu jsou vypnuté, dokud je na PC nepovolíte, protože na screenshotech mohou být chaty nebo jména.
- Funguje to, dokud program běží, a je to vypnuté, dokud to nezapnete, v nastavení v části „Kopírovat screenshoty automaticky“ nebo v okně „Screenshoty a Workshop“. Obrázky skrytých her se vynechávají, pokud je nechcete.

## 🖼️ Obrázky celého obchodu Steam předem (1.7.4)
- **Celý obchod na vašem disku:** volba v Nastavení načte obrázky všech stránek v obchodě Steam do jednoho souboru. Hledání v obchodě i Free Packages pak ukazují obrázky hned, i bez internetu. Ve výchozím stavu vypnuto.
- **Velikost znáte předem:** program načte pár skutečných obrázků a řekne, kolik místa a času bude zbytek potřebovat. Naměřeno v prosinci 2026 pro celý obchod: asi 12 GB v normální velikosti, 3 GB v malé, 25 GB ve velké, několik hodin na pozadí.
- **Výběr je na vás:** celý obchod, jen vaše knihovna nebo jen seznam přání; hry, DLC, dema a další; velikost obrázků, složka, limit v GB, rychlost a denní doba (`spic_*`). Když sami hrajete, načítání se pozastaví.
- **Zastavit a pokračovat:** pozastavit lze kdykoli, po restartu se pokračuje tam, kde se skončilo. Oba programy sdílejí jeden soubor a nikdy nenačítají stejný obrázek dvakrát. Před mazáním se program vždy zeptá.
- **Víc paměti pro obrázky:** 256 MB místo 64, až 8 GB (`qt_pic_memory_mb`).

## 🗃️ Ohlédnutí za rokem (1.9.8)
- **Osobní spis vašeho PC:** tlačítko *Ohlédnutí za rokem* na stránce statistik otevře spis s pěti stránkami: Docházka, Směny, Služby, Vyznamenání, Posudek. Každou stránku lze uložit jako obrázek.
- **Jen to, co je doložené:** počítá zaznamenané běhy a časy odemčení ze Steamu, nic neodhaduje a řekne, od kterého dne data má. Při prvním startu přečte starší běhy z vlastního protokolu programu. Při více účtech Steam to vynechá, protože protokol neříká, čí běh to byl.
- **Oba programy si to zapisují:** která hra kdy běžela a kdy byl přidán balíček zdarma, se teď trvale uchovává v malém souboru za každý rok v datové složce (`play_history_2026.json`). Zůstává ve vašem počítači.
- **Šest možností:** například počet her v seznamu, skrytí názvů her nebo prosté věty místo mrknutí oka.

**Steam Replay (2.6.8)**

- **Šestá stránka, „Steam Replay“:** Ohlédnutí za rokem teď ukazuje i to, co napočítal sám Steam: hodiny, hry, achievementy, dny v řadě, hodiny po měsících a nejhranější hry, vedle toho, co zaznamenala aplikace.
- **Nic odhadnutého:** Steam počítá od 1. ledna do 14. prosince na všech vašich zařízeních, aplikace jen to, co spustila na tomto PC. Stránka to říká. Když Steam čísla nedá, dozvíte se proč a tlačítko otevře Replay na vlastní stránce Steamu.
- **Upřímná poznámka:** čtení je vyzkoušené na skutečných veřejných Replay. Soukromé Replay potřebuje vaše přihlášení ke Steamu nebo váš klíč Web API; to je zatím vyzkoušené jen na simulovaném Steamu.

## 🏆 Vitrína trofejí s vašimi nejvzácnějšími achievementy (3.4.3)

- **Nejvzácnější první:** Steam ukazuje, jak vzácný achievement je, jen hru po hře. „Vitrína trofejí“ dá odemčené achievementy celé vaší knihovny do jednoho seznamu, s podílem hráčů, kteří je mají.
- **Body:** čím vzácnější, tím víc: 1 bod za to, co mají všichni, 100 bodů při 1 %, 1000 bodů při 0,1 % a méně. Uvidíte i to, kolik jich máte do 1 %, 5 %, 10 %, 25 % a 100 %.
- **Tři seznamy:** achievementy, hry s jejich body a nejvzácnějším kouskem a co přibylo naposledy. Lze v nich hledat a uložit je jako tabulku CSV.
- **Bez pomoci tohoto programu, pokud chcete:** přepínač „Jen hry bez pomoci tohoto programu“ vynechá každou hru, ve které běžel režim achievementů. Co zbude, jste si opravdu zasloužili.
- **Zpráva o vzácném, pokud chcete:** určíte, od kolika procent a zda pro všechny hry, nebo jen pro ty bez pomoci. Je vypnutá, dokud ji nezapnete.
- **I na Androidu a iPhonu:** stránka „Vitrína trofejí“ v knihovně ukazuje stejné seznamy i přepínač. Telefon si nic z toho neukládá.
- Otevřete ji tlačítkem „Vitrína trofejí“ na stránce „Statistiky“. Potřebuje váš klíč Web API a „Podrobnosti o hrách“ musí být na Steamu veřejné. Na velkou knihovnu se ptá kousek po kousku s pauzami; později už jen na hry s novými achievementy. Jednotlivé hry a ty s tisíci achievementů lze vynechat.

## 📚 Zpracujte svou hromadu hanby (3.4.4)

- **Co ještě čeká:** „Hromada hanby“ třídí celou vaši knihovnu do těchto skupin: Nikdy nespuštěno, Právě hraju, Zůstalo ležet, Dohráno, Zvládnuto na 100 %, Vzdáno, Nikdy nekončí.
- **Počítá se jen to, co jste opravdu hráli:** idlování se odečítá a achievementy odemčené tímto programem se nepočítají. Hra na 100 %, kterou nikdo nikdy nehrál, zůstává na hromadě.
- **Co dohrát příště:** hry v pořadí, které zvolíte, každá se zbývajícím časem. Uvidíte i to, kolik hodin celá hromada zabere a kdy bude při vašem vlastním tempu pryč.
- **Platí vaše slovo:** stav a dobu dohrání hry můžete nastavit ručně, jednotlivé hry vynechat a seznamy uložit jako tabulku CSV.
- **Zprávy jen, pokud chcete:** když hru dohrajete a jednou týdně nebo měsíčně, jak se hromadě daří. Obojí je vypnuté, dokud to nezapnete.
- **I na Androidu a iPhonu:** stránka „Hromada hanby“ v knihovně ukazuje stejné seznamy. Telefon, který smí ovládat, může nastavit i stav hry. Telefon si nic z toho neukládá.
- Otevřete ji tlačítkem „Hromada hanby“ na stránce „Statistiky“. Steamu se kvůli tomu na nic neptá. Doby dohrání pocházejí z IGDB s vaším vlastním bezplatným klíčem, nebo od vás; bez nich pořád ukazuje, čeho jste se nikdy nedotkli.

## 📥 Stahování Steamu na jeden pohled (3.4.6)

- **Co se stahuje, co čeká a proč:** „Stahování Steamu“ ukazuje každou hru, která není aktuální, s tím, jak daleko je, s rychlostí a zbývajícím časem, a vede seznam dokončených.
- **Idlování už neblokuje vaše aktualizace:** pokud to ve Steamu nepovolíte, nestahuje, dokud běží hra, a idlovaná hra je pro Steam běžící hra. S volbou „Idlování uvolňuje místo stahování“ se herní doba, achievementy a sběratelské karty pozastaví, dokud není všechno stažené, a pak samy pokračují. Je vypnutá, dokud ji nezapnete; tlačítko „Uvolnit místo teď“ to udělá jednou.
- **PC kvůli tomu zůstane vzhůru:** neusne dřív, než Steam skončí. Co se stane potom, rozhodujete v části „Spánek PC“; pokud chcete, mohou ho vypnout i samotná stahování.
- **Zprávy jen, pokud chcete:** pro každou hotovou hru, nebo jednou, když je všechno tady, a když Steam stahování zdržuje.
- **I na Androidu a iPhonu:** stránka „Stahování Steamu“ v knihovně ukazuje totéž. Telefon, který smí ovládat, může nechat idlování uvolnit místo nebo pokračovat. Telefon si nic z toho neukládá.
- Otevřete ho tlačítkem „Stahování Steamu“ na stránce „Statistiky“. Soubory Steamu se jen čtou, jeho nastavení se nikdy nemění a Steamu se kvůli tomu online na nic neptá. Jak přesně to sleduje, závisí na tom, jak často Steam ty soubory zapisuje.

## 🪦 Zjistěte, které z vašich her už se nedají koupit (3.4.7)

- **Co zmizelo z obchodu:** „Už se neprodává“ uvádí hry z vaší knihovny, které Steam už neprodává, ve třech skupinách: Už se neprodává, Stránka v obchodě je pryč, Ne ve vaší zemi. Vám zůstanou a hrát je můžete dál.
- **Od kdy:** Steam neříká, kdy hra zmizela. Proto se program jednou denně sám podívá a den si zapíše. U všeho, co bylo pryč už před prvním pohledem, píše seznam „před“ tímto dnem.
- **Žádný planý poplach:** hra se počítá, až když chybí i při druhém pohledu o 12 hodin později. Když obchod tvrdí, že je naráz pryč většina vašich her, nic se nezapíše.
- **Zprávy jen, pokud chcete:** když hra zmizí, nebo i když se některá vrátí. Hlídat lze i váš seznam přání, protože co zmizí tam, už se na Steamu koupit nedá. Obojí je vypnuté, dokud to nezapnete.
- **I na Androidu a iPhonu:** stránka „Už se neprodává“ v knihovně ukazuje stejný seznam. Telefon si nic z toho neukládá.
- Otevřete ho tlačítkem „Už se neprodává“ na stránce „Statistiky“. Stojí to jednu otázku na Steam za každých 200 her, bez klíče i přihlášení. Dema, zkušební verze a nástroje jsou vynechané, pokud je nechcete vidět. Seznam lze uložit jako tabulku CSV.

## 🧩 Zjistěte, která DLC vašim hrám chybí a kolik stojí (3.4.9)

- **Co chybí:** „DLC vašich her“ uvádí DLC k vašim hrám, která na svém účtu nemáte, s dnešní cenou, slevou a dnem, kdy výprodej končí. Přepínat lze mezi: Všechna chybějící, Ve slevě, Zdarma, Nové, Hry.
- **Jak úplná každá hra je:** hry ukazují, kolik svých DLC mají u vás a kolik stojí ta chybějící dohromady, dnes i bez slev.
- **Nehádá:** co vlastníte, je v seznamu licencí Steamu na tomto PC. Když chybí, stránka to řekne, místo aby všechno označila za chybějící.
- **Zprávy jen, pokud chcete:** když k některé z vašich her vyjde nové DLC nebo když je nějaké ve slevě, od zvolené slevy a do zvolené ceny. Každá nabídka se hlásí jednou. Vypnuto, dokud to nezapnete.
- **I na Androidu a iPhonu:** stránka „DLC vašich her“ v knihovně ukazuje stejné seznamy. Telefon si nic z toho neukládá.
- Otevřete je tlačítkem „DLC vašich her“ na stránce „Statistiky“. Stojí to jednu otázku na Steam za každých 200 her a každých 200 DLC, bez klíče i přihlášení. Program nikdy nic nekupuje: dvojklik jen otevře stránku v obchodě. Seznamy lze uložit jako tabulku CSV.

## 🚀 Prohlédněte si, změňte a vraťte možnosti spuštění všech svých her (3.5.0)

- **Všechno v jednom seznamu:** Steam schovává možnosti spuštění jako `-novid` ve vlastnostech každé jednotlivé hry. „Možnosti spuštění“ je ukazují pro celou vaši knihovnu, s hledáním a jako tabulka CSV.
- **Mění se jen při zavřeném Steamu:** Steam svůj soubor při ukončení zapisuje sám a každou změnu by zrušil. Proto změna čeká a zapíše se, jakmile se Steam zavře. Program kvůli tomu Steam nikdy nezavírá a předtím si udělá kopii souboru.
- **Nic se už neztratí:** možnosti spuštění nejsou v cloudu Steamu. Když na tomto PC zmizí, třeba po nové instalaci Steamu, „Vrátit, co se ztratilo“ je dá zpátky. Program si zapisuje každou změnu i s dnem.
- **Mnoho her najednou:** vyberte několik her a něco přidejte, něco odeberte nebo použijte vlastní šablonu. Co vypadá jako překlep, je označené: neuzavřená uvozovka, slovo dvakrát, chybějící `%command%`.
- **Na Androidu i iPhonu jen ke čtení:** možnost spuštění může spustit jakýkoli program, takže žádný telefon ji nemůže změnit. Hesla a klíče v nich se začerní dřív, než je PC pošle.
- Otevřete je tlačítkem „Možnosti spuštění“ na stránce „Statistiky“. Steamu se na nic neptá, všechno se odehrává v jediném souboru na tomto PC.

## 👥 Kolik lidí právě hraje vaše hry (3.5.2)

- **Pohled do každé lobby:** „Počty hráčů“ ukazují pro celou vaši knihovnu, kolik lidí má v tuto chvíli kterou hru spuštěnou, s hledáním, filtrem a jako tabulka CSV.
- **Od přeplněných po opuštěné:** u každé hry je řečeno, jak je živá. Hry bez živé duše jsou označené a stejně tak ty, ve kterých je vaše idlující PC celou komunitou. Když Steam hru nepočítá, píše se to, místo aby se ukázala nula.
- **Co je obvyklé:** Steam říká vždy jen aktuální číslo. Program si proto zapisuje nejlepší číslo každého dne a po třech dnech ukazuje, zda hraje víc nebo méně lidí než obvykle, a nejvyšší číslo, které viděl.
- **Když se hra probudí nebo usne:** pokud chcete, dostanete zprávu na PC, do telefonu nebo na Discord. Platí, až když druhý pohled o pár hodin později říká totéž, protože ve čtyři ráno je klid v každé hře. Vypnuto, dokud to nezapnete.
- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtrem, také v demu. Skryté hry zůstávají stranou.
- Otevřete je tlačítkem „Počty hráčů“ na stránce „Statistiky“. Není potřeba klíč ani přihlášení. Steam odpovídá na otázku vždy k jedné hře, takže se na velkou knihovnu ptá po malých dávkách rozložených do celého dne; jak často a jak rychle, je na vás.

## ☁️ Prohlédněte si uložené hry ve svém cloudu Steamu a zkopírujte si je na PC (3.5.3)

- **Pohled do cloudu:** „Uložené hry v cloudu Steamu“ ukazují, pro které hry má Steam vaše soubory, kolik a jak velké, i u her, které nejsou nainstalované. S hledáním, filtrem a jako tabulka CSV a ke každé hře seznam jejích souborů.
- **Kopie doma:** jedno tlačítko uloží kopie do složky na vašem PC, každou hru do vlastní. Potom se stahují jen nové a změněné soubory. Pokud chcete, dělá to program sám; je to vypnuté, dokud to nezapnete.
- **Starší verze zůstávají:** když se uložená pozice změní, vaše předchozí kopie se zachovají, ve výchozím stavu tři od každého souboru. Co zmizí z cloudu, na vašem PC zůstane.
- **Jen čte:** v cloudu se nic nemění, nemaže ani nenahrává. Když je disk příliš plný, kopírování se včas zastaví a řekne vám to.
- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtrem, také v demu, a tlačítko, po kterém PC zkopíruje jednu hru nebo všechny. Kopie vždy skončí na PC a telefon nevidí žádné názvy souborů.
- Otevřete je tlačítkem „Uložené hry v cloudu Steamu“ na stránce „Statistiky“. Používají webové přihlášení, které jste už nastavili pro balíčky zdarma. Pohled stojí jednu otázku na Steam; kopírování stojí další za každou hru s něčím novým.

## 📌 Vlastní poznámky, hodnocení a stavy ke každé hře (3.5.5)

- **Kde jsem to vlastně skončil?** „Poznámky ke hrám“ si ke každé hře nechávají poznámku: kde jste přestali, co bude dál, které dveře už nikdy nemáte otevřít. S hledáním v názvech i textech, filtry, připnutými hrami nahoře a jako tabulka CSV.
- **Vaše hodnocení, váš verdikt:** pět hvězd s polovinami, 1 až 10 nebo 1 až 100; stupnici můžete kdykoli změnit a nic se neztratí. Na stejném místě řeknete, zda je hra dohraná, odložená nebo vzdaná, a „Hromada hanby“ to hned ví. Seznam ukazuje, co jste dohráli, ale nikdy neohodnotili.
- **Připomínka v pravou chvíli:** pokud chcete, objeví se poznámka, když hru spustíte, a na konci se vás zeptá, kde jste přestali. Idlované hry se nepočítají. Vypnuto, dokud to nezapnete.
- **Soukromé:** poznámky zůstávají ve složce programu. Steam je nikdy neuvidí, nezapisují se do protokolu a zprávy do telefonu jen říkají, že poznámka existuje, ne co v ní je.
- **Na Androidu i iPhonu:** čtěte, pište, hodnoťte a připínejte na gauči, také v demu. Pokud se poznámka mezitím změnila na PC, nic se nepřepíše; místo toho se to dozvíte. Telefon si nenechává kopii a vy rozhodujete, které telefony smějí poznámky vidět.
- Otevřete je tlačítkem „Poznámky ke hrám“ na stránce „Statistiky“, nebo volbou „Poznámka a hodnocení“ v nabídce hry. Připomínky potřebují vědět, která hra běží; kde to Steam neříká, fungují poznámky i tak.

## 🛍️ Vaše hry z jiných obchodů, porovnané se Steamem (3.5.6)

- **Kde co vlastním?** „Hry z jiných obchodů“ uvádí, co vlastníte na Epicu, GOG a Amazonu, načtené z Epic Games Launcheru, GOG Galaxy, Heroic a Amazon Games. Pokud jste v GOG Galaxy propojili Xbox, Ubisoft nebo jiné účty, jsou v něm i jejich hry. S hledáním, filtry, vašimi hodinami a jako tabulka CSV.
- **Nekupujte to dvakrát:** seznam označuje, co máte i na Steamu a co je na vašem seznamu přání na Steamu, i když to už vlastníte jinde.
- **Poctivě ke jménům:** porovnává se podle názvů. Když se liší jen edice, třeba „Ultimate Edition“, píše se „asi“ a remastery zůstávají samostatnými hrami. Když mají dvě hry společný jen název, porovnání ukončí pravé tlačítko.
- **Zpráva, pokud chcete:** když vlastníte hru dvakrát nebo když přání už vlastníte jinde. Vypnuto, dokud to nezapnete.
- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtry, také v demu. Složky se nikdy neposílají, skryté hry zůstávají stranou a vy rozhodujete, které telefony to smějí vidět.
- Otevřete je tlačítkem „Hry z jiných obchodů“ na stránce „Statistiky“. Čtou se jen soubory, které launchery mají na tomto PC: žádné přihlášení, žádný internet a nic se tam nemění. Launcher, který není nainstalovaný, se prostě přeskočí.

## 🤝 Programy, které se spustí a skončí s vašimi hrami (3.5.8)

- **Vaši pomocníci jdou s vámi:** OBS, Discord, správce modů nebo vlastní skript se spustí samy, když začnete hrát, a zase se zavřou, když skončíte. Po hře se chvilku počká, aby pád nestáhl všechno s sebou.
- **Každý program má vlastní plán:** pro všechny hry, pro všechny až na některé, nebo jen pro určité; společně se hrou, nebo po ní (dobré pro zálohu); s prodlevou, možnostmi spuštění, vlastní složkou a minimalizovaně (Windows).
- **Zavírá se slušně:** nechat otevřený, požádat o zavření, nebo v nouzi zavřít násilím. Program, který běžel už předtím, se nikdy nezavře.
- **Počítá se jen skutečné hraní:** hry, které se jen idlují, nespouštějí nic.
- **Na Androidu i iPhonu:** vidíte, které programy jsou otevřené a co se stalo naposledy, také v demu, a každý můžete zapnout nebo vypnout. Telefon nemůže program přidat ani spustit a nikdy nevidí soubor ani složku.
- Otevřete je tlačítkem „Programy k vašim hrám“ na stránce „Statistiky“; „Spustit s touto hrou“ v nabídce hry přiřadí program rychle. Program, který žádá o práva správce, se nespustí; historie to řekne.

## 🧩 Sledujte a zálohujte své mody z Workshopu (3.5.9)

- **Podívejte se, co vaše mody vyvádějí:** „Mody z Workshopu“ uvádí každý mod ze Steam Workshopu na tomto PC: který má aktualizaci, který se změnil od chvíle, co jste naposledy hráli, a který z Workshopu zmizel. S hledáním, filtry, velikostí a jako tabulka CSV.
- **Nechte si, co by se ztratilo:** když autor mod smaže, Steam ho dřív nebo později odstraní i z vašeho PC. Na přání program předtím zkopíruje vaše mody do složky, kterou si vyberete: všechny, jen ty od určitých her, nebo jen ty, které právě zmizely.
- **Cesta zpět po špatné aktualizaci:** nechte si až 20 starších verzí každého modu pro den, kdy aktualizace rozbije vaši uloženou pozici.
- **Žádný planý poplach:** zmizelý mod se hlásí až po druhém pohledu, a když Steam tvrdí, že naráz zmizelo několik modů, a s nimi všechny, které máte, program mu nevěří. Zprávy o zmizelých modech nebo aktualizacích jsou vypnuté, dokud je nezapnete.
- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtry, také v demu. Odtud můžete spustit nový pohled nebo kopii; soubory vždy zůstávají na PC a složky se nikdy neposílají.
- Otevřete je tlačítkem „Mody z Workshopu“ na stránce „Statistiky“. Není potřeba žádný klíč ani přihlášení. Program kopíruje jen to, co Steam už stáhl, a ve složkách Steamu nic nemění.

## 📔 Deník toho, co jste opravdu hráli (3.4.1)

- **Bez idlování:** Steam sčítá hraní i idlování, takže jeho hodiny tu mnoho neřeknou. Deník si zapisuje každou hru, která běží, aniž by ji spustil tento program, se začátkem i koncem.
- **Vaše skutečné hodiny, od prvního dne:** seznam „Skutečné hodiny knihovny“ odečítá od hodin Steamu idlování, o kterém tento program ví, u každé hry i u celé knihovny.
- **Čtyři seznamy a graf:** hry, dny, jednotlivá hraní a skutečné hodiny, za dnešek, 7 dní, 30 dní, rok nebo všechno, vedle stejného období předtím. Lze v nich hledat a uložit je jako tabulku CSV.
- **Vaše pravidla:** hraní příliš krátká, nebo tak dlouhá, že jste hru zapomněli zavřít, se nepočítají; krátké přestávky k hraní patří; prohraná noc může patřit k předchozímu večeru; jednotlivé hry zůstanou stranou. Jednotlivá hraní můžete smazat nebo nechat stará zapomenout.
- **Zprávy, pokud chcete:** připomínka přestávky, slovo, když dosáhnete svého denního limitu, a souhrn každý týden nebo měsíc. Jsou vypnuté, dokud je nezapnete.
- **I na Androidu a iPhonu:** stránka „Herní deník“ v knihovně ukazuje stejné seznamy. Telefon si z něj nic nenechává a nemůže nic smazat.
- Otevřete ho tlačítkem „Herní deník“ na stránce „Statistiky“; možnosti jsou v nastavení v části „Herní deník“. Hraní se zapisuje ve Windows a na Linuxu, dokud program běží. Na Macu Steam neříká, která hra běží, takže tam fungují jen skutečné hodiny. O idlování z doby, než si program začal vést záznamy, se neví a počítá se jako hraní.

## 👥 Porovnat s přáteli (3.1.2)
Vaše herní doba vedle herní doby vašich přátel na Steamu: všechny hodiny, poslední dva týdny a každá hra, kterou máte společnou. Aplikace vidí jen to, co Steam ukazuje všem; uzavřené profily jsou uvedené jako soukromé. Co přečte, zůstává na tomto PC.

- **Tři pohledy:** „Přátelé“ uvádí všechny podle hodin, s vaším místem a s tím, kdo je těsně před vámi a za vámi. „Jeden přítel“ postaví vás vedle jednoho člověka, hru po hře. „Hru po hře“ ukazuje vaše místo mezi všemi přáteli, kteří mají stejnou hru.
- **Stejné pravidlo pro všechny:** na vaše vlastní hodiny se ptá stejně jako na hodiny přátel, takže nikdo nemá náskok. Dokud hry běží, vaše hodiny v seznamu dál rostou.
- **Kde to najdete:** tlačítko „Porovnat s přáteli“ na stránce *Statistiky*. Aplikace se ptá na jednoho přítele po druhém, nejvýše jednou denně, pokud to nechcete dřív. Jednotlivé lidi lze vynechat, jednotlivé hry také.

## 🏅 Porovnat achievementy (3.2.6)
Vaše achievementy vedle achievementů vašich přátel na Steamu: všechny dohromady, přítel po příteli a hra po hře, až k jednotlivému achievementu. Aplikace vidí jen to, co Steam ukazuje všem. Co přečte, zůstává na tomto PC; kromě něj to mohou zobrazit jen vaše spárované telefony.

- **Tři pohledy:** „Přátelé“ seřadí všechny podle odemčených achievementů, her na 100 % nebo průměrného dokončení. „Jeden přítel“ postaví vás vedle jednoho člověka, hru po hře, a umí ukázat jen hry, kde má jeden z vás víc. „Hru po hře“ ukazuje vaše místo v každé hře a kdo má nejvíc.
- **Až k jednotlivému achievementu:** dvojklikem na hru uvidíte každý achievement, co se pro něj dělá, jak je celosvětově vzácný a od kdy ho kdo z vás má. Co má jen váš přítel, je první. Texty skrytých achievementů zůstávají skryté, pokud je nechcete vidět.
- **Šetrné ke Steamu:** jedna otázka pokryje až 100 her a později se ptá znovu jen na hry s novou herní dobou, nejvýše každé tři dny, pokud to nechcete dřív. Pauzu, počet přátel i stáří lze nastavit.
- **Kde to najdete:** tlačítko „Porovnat achievementy“ na stránce *Statistiky*. Přátelé a hry, které jste vynechali z porovnání hodin, jsou vynechaní i tady.
- **I na Androidu a iPhonu:** „Porovnat achievementy“ na stránce statistik v aplikaci a na stránce každé hry: pořadí, jeden přítel a každý achievement hry s datem. Na PC rozhodujete, které telefony to smějí vidět (`remote_friend_achievements`): jako u hodin, všechny, ty s právem „Ovládat“, jen telefony správců, nebo žádný. Cestou je to šifrované a telefon si nic z toho neukládá.

## 🎲 Herní večer s přáteli ze Steamu (3.6.7)

- **Co můžeme dnes večer hrát všichni?** Zaškrtněte, kdo se přidá, a „Herní večer“ ukáže hry pro více hráčů z celé skupiny: kdo je má, kolik hodin máte dohromady, hodnocení a cenu. Skupinu uložte a příště stačí jedno kliknutí.
- **Nejen to, co mají všichni:** hry s Remote Play Together potřebují jediný kus pro vás všechny. Uvedené jsou i hry zdarma a hry, které chybí jen jednomu z vás, i s tím, komu chybí a kolik stojí. Program nikdy nic nekupuje.
- **Na míru vašemu večeru:** online, v kooperaci, proti sobě, na jednom gauči nebo v místní síti; nové pro všechny, nebo známé všem; podle hodin, hodnocení, názvu nebo ceny. Když se ani pak neshodnete, rozhodne los a seznam jde do vašeho chatu jako text.
- **Nikdo se neodhaduje:** kdo své hry na Steamu skrývá, je jmenován, ale nepočítá se. Obchodu se ptá na hry, nikdy na lidi. Steam neříká, kolik lidí se do hry vejde, takže se před společnou instalací podívejte na stránku v obchodě.
- **Na Androidu i iPhonu:** stejné skupiny, filtry i los, také v demu. Na PC rozhodujete, které telefony to smějí vidět (`remote_night`): jako u hodin, všechny, ty s právem „Ovládat“, jen telefony správců, nebo žádný. Jména cestují šifrovaně a telefon si nic z toho neukládá.
- Otevřete ho tlačítkem „Herní večer“ na stránce „Statistiky“. Používá váš bezplatný klíč Steam Web API. Lidé a hry, které jste vynechali z porovnání s přáteli, zůstávají stranou i tady.

## 🔎 Hledání v obchodě (1.4.9)
Vlastní hlavní záložka za **📊 Statistiky**: prohledá celý uložený katalog Steamu (asi 200 000 aplikací) bez připojení. Filtrujte podle typu, ceny, slevy, achievementů, hodnocení recenzí, data vydání, platforem, Steam Decku, značek, kategorií, vývojáře a vydavatele – nebo napište hledací řádek jako `trophies>=5000 price<=2`. **Skrýt vlastněné hry** je ve výchozím stavu zapnuté. Předvolby: *5000+ achievementů*, *nejlevnější hry do počtu her* (skutečné placené hry, žádné free-to-play, seřazené podle ceny), *dobře hodnocené a levné* a další; uložte si i vlastní. Sloupce, řazení a limit výsledků jsou v *Možnostech zobrazení*; export do CSV. Napoprvé si katalog jednou stáhne údaje navíc (asi 25 minut na pozadí).

**V hledání v obchodě (1.9.0):** dva nové sloupce, *Doba dohrání* a *ProtonDB* (jak dobře hra běží v Linuxu a na Steam Decku). Obojí lze řadit, filtrovat ve formuláři i psát do hledacího řádku, například `deck:verified beat<=10` nebo `proton:gold`. Tlačítko *Načíst doby dohrání a ProtonDB* se zeptá na hry z aktuálního hledání.

- **Balíky vedle Her v hledání v obchodě:** každý balík a balíček na Steamu (asi 49 500) s počtem her, kolik z nich je pro vás nových a cenou za jednu novou hru. Včetně hotových hledání jako *Nejlevnější na hru* nebo *Vše do 1 €*, filtrů a řazení. První načtení trvá asi deset minut, potom je seznam hned po ruce. (2.1.1)
- **Označit a sebrat:** zaškrtněte hry a balíčky v obou seznamech, třeba všechny za 49 centů, a *Vložit do košíku* je společně vloží do vašeho košíku na Steamu. Předtím uvidíte seznam s dnešními cenami. Co vlastníte, co už je v košíku nebo v označeném balíčku, se vynechá.
- **Program nikdy neplatí:** jen naplní košík. Nákup dokončíte sami na stránce Steamu.
- **Upřímná poznámka:** načítání balíčků a cen je vyzkoušené na skutečném Steamu. Plnění košíku přihlášeného účtu je zatím vyzkoušené jen na napodobeném Steamu.

- **Katalog balíčků:** možnosti mezipaměti mají pod katalogem Steamu nový blok. *Ukládat celý katalog balíčků* se Steamu zeptá na každé číslo balíčku, které existuje, a odpovědi uchová v `steam_cache.db`: název, cenu, obsah a slevu všeho v obchodě a k tomu to, co Steam prozradí o balíčcích mimo obchod. O mnoha z nich Steam řekne jen to, že existují. (2.1.9)
- **Vlastním tempem:** spouštíte, pozastavujete i obnovujete ho odděleně od všeho ostatního. První průchod trvá asi pět až šest hodin; po pauze nebo restartu pokračuje na stejném místě. Je vypnutý, dokud ho nezapnete, a zvolíte si, kolik se načte.
- **Sám zůstává čerstvý:** na balíčky, které uvádí seznam změn Steamu, se ptá znovu během minut. K tomu přidává krátké průchody podle pravidla v tabulce mezipaměti a každých 30 dní jeden úplný. Obnovení nikdy nic nesmaže.
- **Zahrnuje i hledání balíčků:** dokud je katalog zapnutý, používá hledání balíčků jeho seznam a vlastní už nenačítá.

## 🔎 Hledání v každém sloupci (0.5.9)
Každá tabulka má hledací pole pro každý sloupec: text, `!word` (bez), `>20`, `<5`, `5..10`, `a | b` (nebo).

## Zprávy do Discordu, Telegramu a dalších (2.6.0)

Vše je vypnuté, dokud to nezapnete, a používáte vlastní účty; mezi tím není žádná společná služba. Discord a Telegram si mohou přečíst, co se tam posílá. Adresy a tokeny se ukládají šifrovaně a v protokolu se nikdy neobjeví.

- **Další čtyři místa pro novinky:** Discord, Telegram, Home Assistant a libovolný vlastní webhook (n8n, Node-RED, Slack …). Dokončené hry, zastavení, balíčky zdarma, akce na Steamu, výpadky internetu a ranní zpráva chodí tam, i bez telefonu.
- **Každý používá vlastní přístup:** mezi tím není žádná společná služba a všechno je vypnuté, dokud to nezapnete. Adresy a tokeny se ukládají zašifrované a v protokolu jsou začerněné.
- **Každé místo má vlastní pravidla:** které zprávy, s názvy her, nebo bez nich, potichu, nebo ne. Hodiny klidu, sbírání a denní limit platí pro všechna. Home Assistant a vaše vlastní adresa mohou navíc dostávat pravidelnou známku života.
- **Nejdřív vyzkoušet, pak věřit:** každé místo má zkušební tlačítko a srozumitelně řekne, co je špatně. Chat v Telegramu se najde stisknutím tlačítka. Když jedna služba vázne, ostatní i hry běží dál.

### Discord

1. V Discordu: pravé tlačítko na váš kanál → Upravit kanál → Integrace → Webhooky → Nový webhook.
2. Zkopírujte adresu URL webhooku a vložte ji nahoře.
3. Pošlete zkoušku a potom to zapněte.

### Telegram

1. V Telegramu napište /newbot uživateli @BotFather, zvolte jméno a token vložte nahoře.
2. Otevřete svého nového bota, klepněte na Start a cokoli mu napište.
3. Stiskněte „Najít můj chat“, pošlete zkoušku a potom to zapněte.

### Home Assistant

1. V Home Assistantu otevřete svůj profil → Zabezpečení → vytvořte dlouhodobý přístupový token a vložte ho nahoře. Cesta „webhook“ token nepotřebuje, jen ID spouštěče webhooku.
2. Pošlete zkoušku a potom to zapněte.
Jako událost (steam_idle_message) nebo webhook mohou vaše automatizace reagovat na druh, nadpis a text.

### Vlastní adresa (webhook)

Pro vše ostatní, co přijímá webhooky, například n8n, Node-RED, Slack, Mattermost nebo vlastní skript. Mimo domácí síť musí adresa začínat https.

## 🌐 Rozšíření do prohlížeče, které na stránkách Steamu ukáže, jak daleko hra tady je (2.7.8)

- **Rámeček na stránce hry:** v obchodě, v komunitě i u sběratelských karet vidíte hodiny, cíl, achievementy a jestli hra běží. Jedno kliknutí ji spustí nebo zastaví. Pokud je na vašem seznamu zdarma, rámeček to řekne.
- **Malé štítky na obrázcích:** v hledání, v seznamech i na úvodní stránce má každá hra z vaší knihovny své hodiny. ▶ = běží, ✓ = cíl dosažen.
- **Cena a nejnižší cena (3.2.3):** na stránce hry v obchodě, kterou ještě nevlastníte, ukáže rámeček dnešní cenu, historicky nejnižší cenu i s dnem a jak daleko jsou od sebe. Na nejnižší ceně zezelená. Potřebuje to váš vlastní bezplatný klíč IsThereAnyDeal v nastavení cen programu.
- **Bez klíče:** rámeček ukazuje nejnižší cenu, kterou viděl sám program, a odkdy ji sleduje. Netvrdí, že to bylo nejméně v historii.
- **Nastavitelné:** vypněte ho v programu nebo v rozšíření, ukazujte ho i u her, které vlastníte, a zvolte, jak blízko nejnižší ceně rámeček zezelená.
- **Kolik co stojí (3.6.4):** v hledání na trhu a ve vašem inventáři ukazuje malá značka na každém předmětu, kolik byste za něj dostali po poplatcích a kolik jich máte. Hodnoty vycházejí z toho, co program už ví, takže ani plná stránka nestojí Steam jediný dotaz. „≈“ označuje přibližnou hodnotu ze seznamu celého trhu.
- **Předmět, jehož stránka je otevřená:** cena, kolik dostanete po poplatcích, kolik jich vlastníte, změna za 30 dní a za rok, rozpětí za poslední rok a prodeje za posledních 24 hodin.
- **Váš inventář:** stránka inventáře ukazuje, kolik předmětů máte a kolik vynesou po poplatcích.
- **Odznaky:** na stránce odznaku kliknutí zjistí, kolik stojí chybějící karty pro další a pro nejvyšší úroveň. Další tlačítko otevře s těmito kartami vlastní nákupní stránku Steamu.
- **Jen se dívá:** rozšíření nikdy nic nekupuje, neprodává ani nepotvrzuje, to děláte na Steamu vy. Každou část lze vypnout a zvolíte si, kterou částku štítky ukazují a od které částky se objeví.
- **Ikona v prohlížeči:** ukazuje, kolik her běží. Kliknutím je uvidíte, jednotlivé zastavíte a spustíte nebo zastavíte herní dobu.
- **Jak ho získat:** Nastavení → Rozšíření prohlížeče → „Nastavit rozšíření“ ukáže tři kroky. Funguje v Chromu, Edgi, Bravu, Opeře, Vivaldi a Firefoxu. V obchodech prohlížečů rozšíření zatím není, takže ho načtete ze složky; po aktualizaci programu se obnoví samo. Firefox na něj při zavření zapomene.
- **Soukromé:** mluví jen s programem na stejném PC, s vlastním klíčem. Nevidí hesla ani vaše přihlášení ke Steamu a neumí odemykat achievementy. Pokud chcete, smí se jen dívat.

## 🔤 Vyberte si písmo: 60 přibalených, přes 1 800 dalších na vyžádání (3.6.1)

- **Každá část s vlastním písmem:** pod „Vzhled“ → „Písma“ zvolíte, čím se píše text, nadpisy, seznamy a kód. Okno se změní hned a jedno kliknutí vrátí obvyklé písmo.
- **Seznam, který zvládne tisíce:** každý název je napsaný vlastním písmem, ještě než ho stáhnete. Hledejte a filtrujte podle druhu, původu a písma (latinka, cyrilice …) a zkuste vlastní větu v libovolné velikosti.
- **Stahujte jen to, co se vám líbí:** s programem přichází 60 rodin písem. Přes 1 800 bezplatných z Google Fonts lze jednotlivě stáhnout tlačítkem „Stáhnout“, vždy zkontrolované a s licencí.
- **Vaše vlastní sbírka:** pod „Vlastní složky“ ukážete programu své složky s písmy. Jen se čtou, nic se v nich nemění ani nekopíruje.
- **Žádné prázdné čtverečky:** co některé písmo neumí, například arabštinu, hindštinu nebo japonštinu, napíše jiné vhodné. Pro 19 písemných soustav jsou přibalená malá písma Noto, kdyby váš systém žádné neměl.

## 🎲 Kostka na písma: jiné písmo každých pár minut, hodin, dnů, týdnů nebo měsíců (3.6.6)

- **Překvapení podle plánu:** s volbou „Náhodně měnit písmo“ pod „Písma“ si okno vylosuje nové písmo každých 20 minut, každé 3 dny nebo jednou za měsíc, jak chcete. Dokud to nezapnete, je to vypnuté.
- **Vaše pravidla:** zvolte, která písma se účastní (přibalená, oblíbená, ta z tohoto PC, nebo všechna), které druhy a jestli se změní všechno, jen nadpisy, nebo každá část zvlášť. Žádné písmo nepřijde podruhé, dokud se nevystřídají všechna.
- **Vždy cesta zpět:** „Vrátit mé písmo“ v upozornění, v nabídce vedle hodin nebo Ctrl+Shift+F okamžitě vrátí vaše písmo. Tato tlačítka jsou vždy napsaná obvyklým písmem, i kdyby kostka vybrala hieroglyfy.
- **Nepřekáží:** účastní se jen písma, která umějí zapsat váš jazyk, nic se nenačítá z internetu a změna počká, když píšete, posouváte nebo odpovídáte na dotaz. Idlování si ničeho nevšimne.
- **Zkoušet písma na vlastním textu:** pod „Písma“ lze váš zkušební text ukázat v každém řádku seznamu („I v seznamu“), s hotovými ukázkami pro písmena a dvojníky jako 0 a O. Ta nejlepší si označte hvězdičkou.
- **Vlastní stránky:** nastavení teď končí stránkou „Písma“ a pod ní „Jazyky“. Jazyky se stahují i odebírají přímo tam, bez dalšího okna, a nářečí dostanou vlastní seznam.
