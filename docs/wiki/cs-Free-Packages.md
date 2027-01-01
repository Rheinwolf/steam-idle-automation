# Free Packages 🎁

Steam pravidelně rozdává hry, DLC a nástroje zdarma („bezplatné licence“). Program je najde a přidá na váš účet – jako sběratel, který projde obchodem a vezme si každý vzorek zdarma.

## Přihlášení

Přidávání potřebuje přihlášení do obchodu Steam (cookies `sessionid` + `steamLoginSecure`).

1. Záložka 🎁 → **🌐 Přihlášení ke Steamu**. Otevře se malé okno prohlížeče (Edge/Chrome/Brave).
2. Přihlaste se jako obvykle (včetně Steam Guardu). Okno se zavře samo.
3. Cookies se ukládají v `config.json`, na každém systému zašifrované pomocí AES-256-GCM (od 1.3.6; dřív je Windows držel ve Správci přihlašovacích údajů), nikdy jako čitelný text. *Zapamatovat si mě* je na pozadí obnovuje každých 24 hodin.
4. **Od 1.2.7** přežije přihlášení i aktualizace a restarty: když program naběhne bez cookies, přečte je na pozadí z miniprohlížeče (ten si drží vlastní přihlášení ke Steamu). Zavření přihlašovacího okna se počítá jako *zrušeno*.
5. **Obnoveno včas:** až tři hodiny předtím, než přihlášení ke Steamu vyprší, si program na pozadí vyzvedne čerstvé, aniž by Free Packages přerušil. K tomu při přihlášení jednou zaškrtněte *Zapamatovat si mě*. Malé okno prohlížeče se teď zavírá pořádně, takže se přihlášení opravdu uchová. **Čekají jen Free Packages:** když se přece jen musíte přihlásit znovu, herní doba a achievementy běží dál. Po přihlášení pokračují Free Packages stejným balíčkem. Žádná hláška už nezdrží celý program. (2.0.0)

## Hledání a filtry

- Typy: hry, dema (ve výchozím stavu vypnuto), DLC, software, soundtracky, mody.
- Jen s achievementy (zapnuto), jen se sběratelskými kartami, hledaný výraz.
- **Jen rozdávané** (`free_only_promos`): jen časově omezené nabídky -100 %, žádné free-to-play.
- **Jen seznam přání**, přeskočit ignorované aplikace, přeskočit, co vlastníte.
- Vložte seznam SubID ze **SteamDB**.

### Jemný filtr pro Free Packages (1.5.1)

- **Filtrovat podle hodnocení, značek a jazyka:** Free Packages lze zúžit podle minimálního hodnocení (podíl kladných recenzí, minimální počet recenzí), žádoucích a nežádoucích značek a jazyků, na přání jen s plným dabingem. U DLC a dem bez vlastních recenzí platí hodnocení základní hry. Nic se nezahazuje: uvolněte filtr a tituly jsou hned zpátky.
- **Playtesty jsou samostatný druh:** ve výchozím stavu vypnuté. K otevřeným playtestům se program přidá přímo, o uzavřené jen požádá, pokud to povolíte. Do limitu aktivací Steamu se nepočítají.
- **Přidávání se pozastaví, když hrajete:** když běží hra, kterou program nespustil, přidávání čeká a pokračuje, až ji zavřete, na přání až po několika minutách navíc. Ve výchozím stavu zapnuto.
- **Po aktualizaci:** katalog se Steamu jednou zeptá na jazyky všech titulů (asi 25 minut na pozadí). Všechny možnosti jsou v `config.json` (`free_*`).

### Nové balíčky zdarma živě ze Steamu (1.8.4)

- **Minuty místo dalšího hledání:** Steam vede veřejný seznam všeho, co se v jeho obchodě mění. Program ho teď čte každých pět minut a nový balíček zdarma jde ve Free Packages do čela fronty, před tisíce těch, které už čekají. Dosud se objevil, až když se znovu prohledal celý seznam.
- **Bez přihlášení:** seznam se čte anonymně, bez vašeho účtu, jména nebo hesla. Přihlášení ke Steamu je jako dosud potřeba jen k přidání.
- **Zdarma, ale ještě nevyšlo:** takové balíčky se zapamatují a přidají, až vyjdou. Co uniklo, zatímco byl program zavřený, se dožene při příštím startu.
- **Čerstvý zůstává i katalog Steamu:** stejný seznam jmenuje každou hru, DLC a demo, které se právě změnily. Se zapnutým katalogem Steamu je program vyhledá v obchodě a odpovědi zapíše rovnou do mezipaměti: cenu, slevu, datum vydání, recenze, nové tituly. Pravidelná aktualizace katalogu zůstává zapnutá pro to, co už seznam Steamu nepokrývá.
- **Vy rozhodujete:** devět možností v novém poli *Živě ze Steamu* ve Free Packages: jak často, co jde do čela, co se hlásí, jestli se nálezy přidávají hned, i když Free Packages neběží (výchozí vypnuto), a jak dlouho se všechno pamatuje.

### Každá hra si přinese svá DLC zdarma (2.4.6)

- **Nejdřív hra, DLC hned za ní:** pokaždé, když se přidá hra, zeptá se program Steamu, která její DLC jsou zdarma, a zařadí je hned za ni. Základní hra tu tak už je a „potřebuje základní hru“ se u nich nestává.
- **Hry, které už máte:** projdou se na pozadí a znovu po 14 dnech. Co se najde, je v seznamu i s počtem achievementů. Cokoli stojí peníze, se zahodí.
- **Zdarma, ale jen přes Steam:** některá DLC zdarma nemají na webu balíček, takže je může přidat jen samotný Steam. Seznam je drží pod *Přeskočené*, pravé tlačítko je otevře ve Steamu a na přání to program udělá sám.
- **Podle vás:** devět možností v novém poli *DLC zdarma k vašim hrám*: které hry, co jde do čela, co se přidá bez *Spustit*, zprávy a jak často se dívat znovu.

### „19 ještě nenačteno“, i když už tam všechno bylo (2.4.7)

- **Správně spočítáno:** balíčky z živého datového proudu a DLC zdarma byly v seznamu, ale ne v čísle *načteno*. Stránka tak žádala o balíčky, které žádné kliknutí načíst nemohlo. Teď se počítá všechno v seznamu a něco chybí, jen když je hledání opravdu nedokončené.
- ***Načíst VŠE* odpovídá:** když se přidávaly balíčky nebo program čekal na Steam, kliknutí neukázalo vůbec nic. Teď výsledek řekne krátká zpráva.

### Okno stálo, i když mělo práci jen pozadí (2.5.3)

- **Free Packages:** stránka četla dlouhý seznam balíčků Steamu stále znovu přímo v okně. Teď se to děje na pozadí a jen tehdy, když Steam seznam změnil.
- **Inventář a statistiky:** ceny po poplatcích se počítají jednou pro každou cenu, ne jednou pro každý řádek. Statistiky se počítají vedle okna.
- **Při aktualizaci se neztratí žádná hra:** když Windows nebo úklidový program vyprázdnily dočasnou složku, nešlo některé hry předat nové verzi. Složka se teď prostě znovu vytvoří.
- **Protokol jmenuje viníka:** když okno neodpovídá déle než 1,5 sekundy, protokol zapíše i to, která jiná část programu měla práci.

## Kontroly před přidáním (0.6.2)

Program se Steamu zeptá, co už vlastníte a co je na vašem seznamu přání a seznamu ignorovaných, a přeskočí balíčky, které by Steam stejně odmítl (DLC bez základní hry, žádná stránka v obchodě). Šetří čas i aktivace.

**DLC, soundtracky a mody (0.9.2):** základní hra pochází z údajů obchodu Steam, u komunitních modů ze stránky v obchodě. Takový balíček bez základní hry Steam odmítne prázdným HTTP 500; program pak zkontroluje obchod, balíček přeskočí natrvalo (*potřebuje základní hru …*) a nepočítá to jako známku přestávky.

**Z katalogu** (1.2.0): se zapnutým *Ukládat celý katalog Steamu* se základní hra i kontrola placené/zdarma berou nejdřív z katalogu a aplikace zdarma z katalogu, které ještě nevlastníte (0 € s balíčkem, free to play), se přidají do seznamu.

**Free Packages: základní hry zdarma, placené hry, tlačítko pro nový pokus (0.9.3):**

- **Nejdřív základní hra zdarma:** když DLC potřebuje základní hru, která je sama zdarma (zdarma ke hraní nebo rozdávaná s -100 %), přidá program nejdřív základní hru a potom DLC, místo aby DLC navždy přeskočil. Některé hry zdarma (např. *Simutrans*) lze přidat jen v klientu Steam – DLC to pak řekne a pravé tlačítko › *Přidat základní hru ve Steamu (klient)* otevře instalační okno Steamu (stačí ho zavřít, hra v knihovně zůstane).
- **Přeskočené se vracejí samy:** DLC, která čekají na základní hru, se vrátí do *Otevřené*, jakmile základní hru vlastníte.
- **Placené hry se už nezkoušejí:** hledání „zdarma“ na Steamu vypisuje i hry ve víkendu zdarma nebo ve zkušební verzi (např. *Battlefield 6* za 17,49 €). Teď se přeskočí jako *Stojí peníze*, ještě než program začne hledat licenci.
- **Opravené tlačítko pro nový pokus:** *Zkusit přeskočené znovu ▾* otevře nabídku: všechny přeskočené balíčky (kromě už vlastněných a ručně přeskočených) nebo jeden druh přeskočení, každý se svým počtem. Dřív vracelo jen „odmítnuté“ balíčky, takže to vypadalo, že nic nedělá. Přeskočení „stojí peníze“ se po týdnu kontrolují znovu.

**Zkusit chráněné achievementy znovu, skutečné nové načtení Free Packages, zvýraznění řádku (0.9.4):**

- **🔄 Načíst znovu začne opravdu od nuly:** krátký dialog se zeptá, co vymazat: mezipaměť hledání (seznam, součet, počty achievementů), mezipaměť údajů o aplikacích (ceny, základní hry), automatická přeskočení (stojí peníze, chybí základní hra, žádný bezplatný balíček …) a na přání i vaše ruční přeskočení. Volba se zapamatuje. Už přidané tituly zůstávají vždy. Počitadla začnou na 0 a znovu rostou, zatímco se prohledává celý obchod. *⚡ Načíst VŠE* naopak všechno nechá a jen pokračuje tam, kde poslední hledání skončilo.
- **Zvýraznění řádku zmizí:** kliknutí kamkoli mimo seznam (nad něj, na tlačítko, do jiného seznamu) nebo na jeho prázdnou část teď zvýraznění řádku zruší. Výběr z nabídky pravého tlačítka ho ponechá.

**Počítadla během hledání, okna na správném monitoru (0.9.7):**

- **Počitadla během hledání:** *Načteno / Celkem* ukazuje součet Steamu se znakem *~*, dokud nejsou načtené všechny stránky (Steam ho jen odhaduje), a *otevřené* počítá jen tituly, které už jsou načtené – stejné číslo jako záložka *Otevřené*, např. *10 530 otevřených · ~13 104 ještě nenačteno*. Dřív se ještě nenačtené tituly počítaly jako otevřené (23 634 místo 10 530). Řádek postupu zní *Načteno: 11 600 / ~24 704*.
- **Okna se otevírají na správném monitoru:** další okna (dialog načítání, historie, úklid licencí …) a hlášení se otevírají uprostřed nad oknem programu, na stejném monitoru. Dřív je Windows daly na hlavní monitor vlevo nahoru – s programem přes celou obrazovku na druhém monitoru to vypadalo jako pád.

**Jasný důvod místo „žádné SubID zdarma“ (0.9.8):**

- **Jasné důvody místo „žádné SubID zdarma“:** když stránka v obchodě nenabízí nic k přidání, seznam teď řekne proč: *stojí peníze (17,49€, -75%)* u her, které jsou jen zlevněné nebo mají víkend zdarma, *předběžný přístup bez možnosti koupě – novým hráčům se už neprodává*, *staženo z prodeje*, *ještě nevyšlo (již brzy)*, *free to play jen přes klienta Steam* nebo *na stránce v obchodě není možnost koupě – staženo nebo se ve vašem regionu neprodává*. Placené tituly skončí ve skupině *stojí peníze* a po týdnu se zkontrolují znovu.
- Dřív přeskočené záznamy si starý text nechají, dokud nepoužijete *Zkusit přeskočené znovu*.

**Předběžný přístup, uzavřené testy, o limitu rozhoduje Steam (1.0.0):**

- **Předběžný přístup se teď pozná:** 0.9.8 u Idle Medieval Tavern dál psala „žádné bezplatné SubID“. Důvod: každá stránka obchodu Steam nese stylové pravidlo, které zmiňuje nákupní rámeček, i když na stránce žádný není, a kontrola ho za něj považovala. Teď se počítá jen skutečný nákupní rámeček, takže seznam říká *předběžný přístup bez možnosti nákupu – novým hráčům se už neprodává*. Když `/api/appdetails` o aplikaci nic neví (hry stažené z prodeje), přečte se i samotná stránka obchodu místo „pro váš účet není stránka obchodu“.
- **Uzavřené playtesty:** Gridiron, NightSpawn a podobné stránky nabízejí jen *Požádat o přístup* – seznam teď říká *uzavřený playtest – jen přes „Požádat o přístup“ na stránce obchodu*.
- **O limitu rozhoduje Steam, ne naše počitadlo:** vlastní počitadlo (asi 30 za 90 minut) limit Steamu jen odhaduje; ruční přidání a druhá aplikace ho mohou předběhnout (ukazovalo 32/30, a přitom ruční přidávání ještě šlo). Když řekne „plno“, zkusí se další balíček i tak: když ho Steam přijme, rozhoduje od té chvíle Steam, dokud limit sám nenahlásí; teprve pak začne přestávka.

**Pořadí přidávání = pořadí v seznamu (1.0.3):**

- **Nejdřív se bere viditelný začátek:** s *Prohledání obchodu: nejnovější* a seznamem seřazeným podle achievementů bral program nejnovější tituly (často bez známého počtu achievementů, tedy hluboko v seznamu), zatímco začátek seznamu se ani nehnul. Teď bere balíčky přesně v pořadí, které seznam ukazuje: titul nahoře se zkontroluje, přidá a opustí seznam *Otevřené*, pak se posune další.

**Přihlašovací stránka, i když jste přihlášení = limit aktivací (1.0.5):**

- **Konec falešného „relace vypršela“:** asi po 30 přidáních během několika minut odpovídal Steam na další tím, že je poslal na přihlašovací stránku – přitom přihlášení bylo v pořádku (kontrola pokaždé řekla *přihlášeno*). Aplikace to brala jako vypršelou relaci, obnovovala ji znovu a znovu a nakonec chtěla nové cookies. Teď přihlášení zkontroluje: přihlášeno, a přesto posláno na přihlašovací stránku = limit aktivací Steamu, takže začne obvyklá přestávka a relace zůstane na pokoji.

## Limit Steamu

Steam dovolí asi **30 aktivací za 90 minut** (klouzavé okno). Program si je počítá sám (`free_window_limit` / `free_window_minutes`, upravitelné) a během přestávky čeká (výchozí 91 minut), místo aby do Steamu bušil.

## Vysvětlení chyb

Každá odpověď Steamu (všech 84 kódů výsledku nákupu) se ukazuje srozumitelně a po skupinách (limit, už vlastníte, regionální zámek, …). **HTTP 403 s platným přihlášením** = tento balíček je zablokovaný, přeskočí se. Když je balíček odmítnut, rozhodnou náhodné jiné (`free_random_checks`, výchozí 2): když jeden projde, odmítnutý balíček se přeskočí, jinak si program dá přestávku. Ručně přes pravé tlačítko › *Přeskočit* / *Zkusit znovu*.

**Bez internetu (0.8.9):** když se na Steam vůbec nedá dostat, nepočítá se to jako odmítnutí. Program ukáže *Bez internetu*, počká, až se spojení vrátí, a potom zkusí stejný balíček znovu. Výpadky tak nikdy nespustí přestávku ani automatické přeskočení.

## Jen přidávání (od 1.0.5)

*Spustit* jen přidává balíčky. Se zapnutou nekonečnou smyčkou (`pipeline_loop`) se další balíčky vyzvednou samy po přestávce. Achievementy a Herní doba se spouštějí zvlášť na vlastních záložkách; dřívější automatický řetězec (znovu načíst knihovnu → achievementy → herní doba) byl v 1.0.5 odebrán.

## Hlídač (0.6.9)

Každých N hodin hledá nová rozdávání (`free_watch_hours`, 0 = vypnuto) a přidá je (nebo je jen ohlásí).

## Uklidit bezplatné licence (0.7.0)

Vypíše bezplatné licence na vašem účtu s typem (hra, demo, DLC, software) a achievementy. Odeberte ty, které nechcete (např. všechna dema). **Hry s achievementy jsou ve výchozím stavu chráněné**.

**Proč Free Packages najednou ukazovaly asi 29 000 záznamů místo asi 24 700?** Do 1.4.4 přidával katalog celého Steamu asi 4 600 ohlášených, ale ještě nevydaných her (*Již brzy*), kterým Steam říká zdarma. Žádná dema nepřibyla. Od 1.4.5 zůstávají v mezipaměti a ukážou se až po vydání.

## Hry zdarma v jiných obchodech (2.6.4)

Podívá se, co rozdávají Epic, GOG a Prime Gaming, a řekne vám to. Přihlášení k těmto obchodům není potřeba a nic se nepřidává za vás: tlačítko otevře stránku obchodu, zbytek je na vás. Prime vyžaduje placené členství Amazon Prime a Amazon neuvádí datum konce.

- **Jeden seznam pro tři obchody:** *Free Packages → Epic, GOG, Prime* ukazuje, co Epic, GOG a Prime Gaming právě rozdávají, do kdy a co je oznámené. Jedním kliknutím otevřete stránku v obchodě.
- **Ozve se včas:** nové hry zdarma se hlásí na PC, v telefonu a na přání i na Discordu a podobně. Pod „Pokročilé“ můžete přidat připomenutí před koncem a oznámené hry. Co odškrtnete, o tom už nikdy neuslyšíte.
- **Bez přihlášení, bez přidávání:** aplikace jen čte veřejné stránky obchodů. Vyzvednout hru zůstává na vás; berte ji jako kamaráda, který zakřičí „pizza zdarma“, ale domů vám ji neodnese.
- **Poctivě o Prime:** Amazon uvádí jen den, kdy hra začíná, nikdy konec, proto je v seznamu „konec neuveden“. Hry z Prime vyžadují placené členství Amazon Prime.
