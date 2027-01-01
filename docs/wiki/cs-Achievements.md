# Achievementy 🏆

> Achievementy jsou **ve výchozím stavu vypnuté**. Jestli je odemykat, je vaše rozhodnutí – mnoho hráčů to považuje za podvádění ve vlastním profilu a některé hry na to reagují.

## Režimy

- **Jen achievementy:** program projde hry s achievementy a odemkne je, bez idlování herní doby (relace 5 sekund na hru).
- **Zobrazení achievementů každé hry** (0.6.7): pravé tlačítko na hře › *Achievementy …* ukáže každý achievement i s podílem hráčů, kteří ho mají. Jednotlivé achievementy odemknete nebo **znovu zamknete**.
- **Přirozené odemykání** (0.6.8): nejdřív ty nejběžnější achievementy (podle celosvětového podílu) s náhodnou pauzou mezi nimi – vypadá to jako skutečné hraní, ne jako 50 trofejí za jednu sekundu.

## Nastavení

| Nastavení | Význam |
|---|---|
| Hry najednou (`achievements_max_parallel`) | odděleně od herní doby, výchozí 1 |
| Maximum na hru (`achievements_max`) | `0` = všechny |
| Pauza mezi nimi (`achievements_delay_seconds`) | sekundy mezi dvěma achievementy |
| Náhodně až do (`achievements_delay_max_seconds`) | při přirozeném odemykání: náhodná pauza mezi oběma hodnotami |
| Přirozené pořadí (`achievements_natural`) | nejdřív běžné |
| Pořadí (`achievements_order`) | postup, nejvíc/nejméně achievementů, nejvíc zbývajících, název, náhodně |

## Tempo odemykání jako při hraní (1.5.4)

Pro režim Achievementy: pořadí a pauzy se řídí skutečným průchodem hrou místo pevného počtu sekund. Každá hra zůstane otevřená po celou svou dobu a drží si místo. Určeno pro achievementy her pro jednoho hráče na vašem vlastním účtu; seznam vyloučených (hry pro více hráčů a s anti-cheatem) platí dál.

- **Pořadí a pauzy podle celosvětových podílů odemčení:** nejdřív běžné achievementy a čím vzácnější je další, tím delší je pauza. Nastavíte hodiny na hru nebo průměrný počet minut na achievement.
- **Nebo jako veřejný profil přítele:** stejné pořadí a pauzy jako v časech odemčení přítele, na přání rychleji. Achievementy, které přítel nemá, a hry, které profil neukazuje, se řídí celosvětovými podíly, nebo zůstanou zamčené – jak si zvolíte.
- **Ve výchozím stavu vypnuto, každou hodnotu lze nastavit:** nová skupina nastavení *Tempo odemykání (jako při hraní)* s náhodným kolísáním, nejkratší a nejdelší pauzou a živým náhledem (`ach_pace_*` v `config.json`). Seznam vyloučených platí dál, zastavený běh pokračuje později a Steam jako vždy ukazuje skutečné datum odemčení.

## Tempo odemykání podle skutečných profilů (2.5.4)

- **Několik profilů:** jako šablona může sloužit až pět veřejných profilů. Aplikace vezme první vhodný, nebo ten s nejvíce achievementy. Přeskočí profily, které jsou soukromé, mají příliš málo časů odemčení nebo získaly většinu achievementů ve stejném okamžiku.
- **Přizpůsobí se vašemu času:** převezměte pořadí i pauzy, nebo jen pořadí, a celou šablonu roztáhněte nebo smrštěte na požadovaný počet hodin. Achievementy, které profil nemá, se mohou zařadit mezi ostatní tam, kam sedí jejich celosvětový podíl. Na přání se v noci nic neodemyká.
- **Náhled pro každou hru:** „Šablona tempa“ u achievementů hry ukáže pořadí, pauzu a očekávaný čas dřív, než se něco stane. Každá hra může mít vlastní profil.
- **Uchovává se málo:** jen názvy achievementů a sekundy mezi nimi, žádné jméno, žádné SteamID, žádné datum. Pozastavená hra pokračuje se stejnou šablonou, i offline (30 dní, lze nastavit, smazat lze na stránce mezipaměti).

## Ztracených 100 %: dohrané hry, kterým přibyly achievementy (3.2.0)

Vývojář přidá achievementy do hry, kterou jste dávno dokončili, a ta potichu spadne pod 100 %. Program si vaše dokonalé hry pamatuje, porovnává je se Steamem a řekne vám, když se to stane. S klíčem Web API se ptá přímo Steamu; bez něj čte jen soubory klienta Steam na tomto PC, takže se některé změny ukážou pozdě.

- **Program hlídá vaše dokonalé hry:** když vývojář přidá achievementy do hry, kterou jste dávno dokončili, nebo některé vynuluje, hra potichu spadne pod 100 %. Teď dostanete zprávu a seznam ukazuje, která hra to byla, kdy se to stalo a kolik achievementů chybí.
- **Zpět na 100 %:** zvolíte, zda režim achievementů takové hry vezme hned, počká pár dní, nebo je nechá na vás. Tlačítko v seznamu po otázce předá jednu hru nebo všechny.
- **Opraveno:** na hru, která byla jednou hotová, se režim achievementů už nikdy nepodíval, takže pozdější achievementy zůstaly navždy zamčené.
- **Všechno nastavitelné:** jak často se dívá, co se hlásí a od kolika nových achievementů, hry z rodiny Steam, zprávy na PC i v telefonu.
- **Android a iPhone:** stejný seznam se stejnými tlačítky, na stránce Achievementy a na první stránce, jakmile je nějaká hra otevřená.

## Nejrychlejších 100 %, hledání návodů a achievementy v čase (1.6.5)

- **Která hra je skoro hotová?** *Nejrychlejších 100 % …* v přehledu a ve statistikách seřadí vaše nedokončené hry podle toho, kolik ještě stojí v cestě, z celosvětových podílů odemčení achievementů, které vám chybějí. Náročnost je počet bodů k porovnání her, ne počet hodin.
- **Návod ke každému achievementu:** *Hledat návod* otevře hledání přesně tohoto achievementu na Steamu, Googlu, DuckDuckGo, Bingu, YouTube nebo na vlastní adrese.
- **Achievementy v čase:** sloupcový graf ve statistikách ukazuje vaše odemčení za den, týden, měsíc nebo rok, s nejlepším dnem a počtem dní v řadě. S klíčem API pocházejí časy ze Steamu, bez něj ze souborů klienta Steam na tomto PC. Všechny možnosti jsou v nastavení (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Seznamy

Záložky **Všechny / Otevřené / Hotové / Zkontrolované / Přeskočené**. *Zkontrolované* jsou hry, u kterých nešlo nic odemknout (např. achievementy chráněné serverem).

- **Zkusit chráněné znovu:** záložky Achievementů mají nové tlačítko *🔁 Zkusit chráněné znovu (n)*, jako *Zkusit přeskočené znovu* ve Free Packages. Vrátí každý titul ze *Zkontrolované* do *Otevřené* a příští běh Achievementů ho zkontroluje znovu podle aktuálního seznamu Steamu. Achievementy, které Steam označuje jako chráněné (jen pro server), dál neodemkne žádný nástroj – nový pokus pomůže, když se hra aktualizovala nebo dřív něco selhalo. (0.9.4) Od 0.9.6 se tlačítko *🔁 Zkusit znovu ▾* objeví jen na záložce *Zkontrolované*, stranou a bez čísla; jeho nabídka nabízí všechny chráněné tituly a jednotlivý titul zkusíte znovu pravým tlačítkem.
- **Žádná licence:** po víkendu zdarma, vrácení peněz nebo vypůjčení zůstane hra v seznamu, ale Steam ji už nespustí. Takové hry se počítají jako zkontrolované, místo aby selhaly v každém běhu, a vrátí se samy, jakmile je vlastníte. (1.7.5)
- **Běh pokračuje:** Steam neodemkne achievementy DLC, které není na vašem účtu, a program přesto klepal u každého z nich. Teď se nejdřív zeptá Steamu, vynechá je, hru odškrtne, jakmile je všechno ostatní hotové, a její místo dá další. Vynechají se i achievementy, které vývojář archivoval. (2.4.5)
- **„Chybějící DLC“:** tlačítko nad seznamem achievementů ukáže každé takové DLC s hrou, počtem achievementů a cenou. To, které je zdarma, otevřete jedním kliknutím ve Steamu; program sám nikdy nic nekoupí ani nepřidá. (2.4.5)
- **Vrátí se sama:** jakmile je DLC na účtu, 10 minut po jeho otevření ve Steamu nebo po 7 dnech, je hra zase otevřená. Vše lze upravit nebo vypnout. (2.4.5)
- **Po odmítnutí žádná pauza:** když Steam některý achievement odmítne, program už před dalším nečeká. (2.4.5)
- **Čísla řádků:** číslo úplně vlevo ukazuje místo v seznamu tak, jak se právě zobrazuje. Je jen pro orientaci při posouvání a nic neřadí; pořadí určuje nabídka. Lze vypnout v nastavení. (1.7.6)

## Chráněné achievementy

Některé hry drží achievementy na svých serverech. Program čte schéma Steamu (`appcache/stats/UserGameStatsSchema_<id>.bin`) a přeskakuje je, místo aby to zkoušel znovu a znovu. Hry, které Steam odmítne (např. chyba při spuštění), se v aktuálním běhu přeskočí.

## Počty předem

S klíčem API vidíte *odemčeno / celkem* u každé hry hned a hry na 100 % se přeskakují samy. Bez klíče ukazují počty jen hry, které má Steam už v mezipaměti.

**Dva počty achievementů** (1.0.9): *Celá knihovna* počítá každý achievement každé hry, kterou vlastníte. *Jako profil Steam* vynechá hry, u kterých obchod píše „Steam se o této hře učí“ – ty Steam nepočítá do vitríny achievementů na profilu ani do dohraných her. Každý z nich zapnete nebo vypnete v Nastavení vedle *Přirozeného odemykání*. První kontrola čte jednu stránku obchodu každé 2 sekundy a potom si ji pamatuje (`profile_features_cache.json`). Hry, které už stránku v obchodě nemají, zkontrolovat nejde a počítají se. Od 1.1.3 nastavení ukazuje, jak daleko kontrola je (*zkontrolováno x z y her*), a *Spustit kontrolu od začátku …* mezipaměť úplně smaže a zkontroluje každou hru znovu. Od 1.1.3 se čte stránka obchodu každé hry; „víc než 100 achievementů“ ani sběratelské karty nedokazují, že se hra počítá.

**Celý katalog Steamu** (1.1.9): se zapnutým *Ukládat celý katalog Steamu* aplikace kontroluje nejen vaši knihovnu, ale každou aplikaci na Steamu – nejdřív vaše hry, potom zbytek. Nové hry jsou pak známé už ve chvíli, kdy přijdou. *Aktualizovat katalog* se ptá jen na nové a změněné aplikace (jednou denně i samo), *Sestavit katalog znovu …* smaže `steam_catalog.json` a `profile_features_cache.json` a začne od nuly. První úplný průchod trvá na pozadí asi dva dny. Potřebuje váš klíč Web API a SteamID64.

**V katalogu je všechno** (1.2.0): katalog drží i údaje obchodu o každé aplikaci – druh (hra, demo, DLC, mod, software, soundtrack …), cenu, slevu a jestli má achievementy nebo sběratelské karty. Na počty achievementů a kontrolu profilu Steam se ptá jen u aplikací s achievementy. *Statistiky katalogu …* ukážou součty.

**Kontrola profilu Steam zase pokrývá celý katalog (nejdřív počty, 429 zpomalí)** (1.2.8): hry, které obchod označuje *Steam Achievements*, se kontrolují, i když jejich přesný počet ještě není známý, a kontrola vezme celý katalog, jakmile dorazí počty, místo aby čekala na údaje obchodu.

**Potenciál achievementů** (1.2.0): záložka Achievementy teď ukazuje i to, kolik achievementů byste mohli mít, kdybyste přidali každý balíček zdarma a odemkli v něm každý achievement (*Potenciál …*: vaše achievementy, balíčky zdarma, které ještě nemáte, jejich achievementy, součet, co ještě zbývá a balíčky zdarma s nejvíc achievementy). Aplikace, které už vlastníte, se počítají jednou.

**Tabulka: co je možné na celém Steamu** (2.2.1): **Všechno na jeden pohled:** malá tabulka na záložce Achievementy má tři řádky: *Knihovna*, *Se všemi balíčky zdarma* a *Všechny hry na Steamu*. Každý ukazuje hry, jejich achievementy, co už máte, a pod *Počítá Steam* tu část, která se ukáže na vašem profilu. Každý řádek obsahuje ten nad ním. **Žádná vymyšlená čísla:** poslední řádek potřebuje uložený katalog Steamu; do té doby to řekne, místo aby ukázal nulu. Dokud některé hry nejsou zkontrolované, znamená *≥* „nejméně“. Hry, které se už neprodávají, se vynechávají a poznámka řekne, kolik achievementů to je. **Nastavitelné:** tlačítko *Tabulka* ji složí a v nastavení lze přepnout sloupce, už neprodávané hry i dema. V nízkém okně má přednost seznam, kliknutí na tlačítko tabulku přesto ukáže.

## Editor statistik a achievementů (1.3.7)

Pravé tlačítko na hře → *Upravit statistiky (změnit hodnoty) …* otevře každou statistiku hry: název, současnou hodnotu, výchozí a meze, které hra určuje. Klepněte na řádek, napište novou hodnotu (`1 000`, `1,5` i `1.5` fungují) a stiskněte *Uložit*. Než cokoli odejde na Steam, program zkontroluje pravidla hry: hodnota pod minimem, nad maximem nebo nižší než dřív u statistiky, která smí jen růst, se zablokuje; větší skok, než hra na jedno uložení dovolí, nebo velmi velká změna ukáže varování. 🔒 označuje chráněné statistiky (měnit je smí jen server hry), ⌀ průměrné hodnoty (jen ke čtení).

Před každým uložením se staré hodnoty zapíšou do `stats_backups/<AppID>/` v datové složce; *Záloha …* je vrátí. *Vynulovat všechno …* (nejdřív zapněte v nastavení) vynuluje každou statistiku, na přání i každý achievement – to Steam vzít zpátky neumí. Všechny možnosti jsou v *Nastavení → Editor statistik a achievementů*; viz [přehled nastavení](cs-Settings-Reference).

## Sady achievementů s cíli (2.5.9)

- **Záložka „Sady“:** klikněte pravým tlačítkem na hru → achievementy → „Sady“. Každá aktualizace, DLC nebo třída, kterou Steam vede jako sadu, má vlastní řádek s ukazatelem, co ještě zbývá a co je mimo dosah.
- **Cíl pro každou sadu:** 50 %, prosté číslo, nebo 0, když má sada zůstat na pokoji. „Odemknout až k cíli“ odemkne přesně tolik, ve výchozím stavu nejdřív ty nejběžnější.
- **Běh se toho drží:** jakmile je každá sada u cíle, hra se odškrtne a její místo dostane další. Nový cíl ji znovu otevře.
- **I ručně:** achievementy chybějícího DLC a archivované jsou označené 🧩 a při ručním odemykání se vynechají, jak to běh dělal už dřív.
- **Poctivý výsledek:** program se po uložení podívá znovu a řekne, kolik jich Steam vynechal, odmítl nebo vzal zpátky.
