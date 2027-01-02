# Plán vývoje

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · **Čeština** · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Zpět na hlavní stránku](README.md)

Každá verze a co přinesla. Podrobnosti jsou v [seznamu změn](CHANGELOG.md).

| Verze | Obsah | Stav |
|---|---|---|
| 0.0.1 | První commit: repozitář se svým README | ✅ |
| 0.0.2 | Kostra projektu, licence, dokumentace, překlady | ✅ |
| 0.0.3 | Oprava: postup vydávání pro repozitář SHA-256 | ✅ |
| 0.0.4 | Pracovní proces na pozadí (`steam_api64.dll` přes `ctypes`, více verzí SDK, volitelně achievementy) | ✅ |
| 0.0.5 | Rozhraní v Tkinteru, načítání knihovny, filtry, fronta, soubor postupu, `start.bat` | ✅ |
| 0.0.6 | Moderní tmavé rozhraní s živým přehledem: běžící hry, zbývající čas, ukazatele postupu | ✅ |
| 0.0.7 | Cílová herní doba: každá hra běží jen těsně za cíl, nejkratší první | ✅ |
| 0.0.8 | Režim „Jen achievementy“: odemykat achievementy bez idlování herní doby | ✅ |
| 0.0.9 | Celá knihovna: bezplatné licence, nainstalované aplikace a nástroje, vlastní AppID, filtry, postup za celou knihovnu | ✅ |
| 0.1.0 | Úplná místní knihovna Steamu (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatická `steam_api64.dll`, přenosná verze a instalátor `.exe` | ✅ |
| 0.1.1 | Oprava: rychlý test vydání pro Windows v GitHub Actions | ✅ |
| 0.1.2 | Oprava: achievementy s knihovnami DLL Steam SDK 1.35–1.49 (přes ISteamClient) | ✅ |
| 0.1.3 | Tempo achievementů (nejvýše na hru + prodleva v sekundách) a volitelná sdílená složka dat (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Úplný přehled achievementů (`odemčeno / celkem`, ukazatele postupu, otevřené a hotové hry, živé aktualizace) | ✅ |
| 0.1.5 | Tlačítko Spustit, které zná aktuální režim, náhled tempa achievementů | ✅ |
| 0.1.6 | Vlastní počet současných her pro achievementy (`Her současně`, výchozí 1), nezávislý na idlování herní doby | ✅ |
| 0.1.7 | Volitelný klíč API (okamžitý režim s místním klientem Steam + srovnání výhod a nevýhod, kombinovaný režim s API zůstává) | ✅ |
| 0.1.8 | Automatický úklid zbytků po Steamu (prázdná mezipaměť shaderů a osiřelé položky registru po odinstalovaných hrách), tip v rozhraní a restart Steamu jedním kliknutím | ✅ |
| 0.1.9 | **🎁 Free Packages a automatický řetěz:** podrobné hledání a filtry balíčků zdarma (ALL / No Demos / Achievements / import ze SteamDB) → přidání (smyčka na pozadí, 50/h) → načtení → achievementy → herní doba | ✅ |
| 0.2.0 | **🎁 Živý přehled Free Packages a řazení podle nejvíce achievementů:** barevná živá tabulka o 6 sloupcích, pořadí `🏆 Nejvíc achievementů první`, oprava relace v CookieJar, `✔ Vyzkoušet relaci` a spolehlivé rozpoznání přestávky 50/h | ✅ |
| 0.2.1 | **🎁 Free Packages v přehledu, úklid nastavení a samočinná zkouška přestávky:** úsporný pohled na Free Packages v Přehledu (`⏱` / `🏆` / `🎁`), nastavení relace a řetězu přesunuto do Nastavení, nastavitelná samočinná zkouška přestávky po 60 s a bezztrátový restart odpředu | ✅ |
| 0.2.2 | **Společných 32 míst, nezávislé spouštění a zastavování, `0 = vypnuto` / nekonečný režim a živý proud VŠECH balíčků zdarma s mezipamětí:** nezávislé běhy herní doby / achievementů / Free Packages s upozorněním `32/32`, odebráno staré zaškrtávátko achievementů v Extras, živé načítání a mezipaměť `free_cache.json` na disku pro VŠECHNY balíčky zdarma bez dávek `x/50` | ✅ |
| 0.2.3 | **Odhad zbývajícího času, který se učí, ve všech 3 režimech (`eta_stats.json`):** doba do konce i s datem a hodinou u herní doby, achievementů a Free Packages (učí se vícedenní rytmus, odolává výkyvům a časem se zpřesňuje) + živý odhad pro hledání | ✅ |
| 0.2.4 | **Virtuální tabulky celého katalogu (`VirtualTable`, 60 FPS u 66 000+ řádků):** zrušen limit 450 zobrazených řádků, takže lze posouvat úplně všemi načtenými balíčky zdarma, se sloupcem pořadí `#` a živým ukazatelem rozsahu (`Řádky 1–18 z 66 122`), k tomu virtuální tabulky herní doby a achievementů a mezipaměť pro dotazy do `packageinfo.vdf` | ✅ |
| 0.2.5 | **Automatické obnovení (při spuštění i za běhu) + pohotovost / hlídání:** knihovna se obnoví vždy při spuštění, pravidelně za běhu (nastavitelné, výchozí 3 min) a automaticky, když Free Packages přidá nové hry – hotové běhy herní doby a achievementů zůstávají v **⏸ pohotovosti** a čekají na nové hry až do ručního zastavení | ✅ |
| 0.2.6 | **Odolné hledání balíčků zdarma na 100 %:** trpělivé automatické pokračování po `HTTP 429` s živým odpočtem a přizpůsobivým tempem, automatické opakování při `5xx` / vypršení času / `IncompleteRead` a prázdných stránkách uprostřed katalogu, takže hledání 10 000 až 66 000+ položek doběhne až na 100 % a neskončí dřív | ✅ |
| 0.2.7 | **Zvýraznění řádku + odkazy na Steam dvojklikem, oprava UTF-8 v pracovním procesu a jednoznačné hledání na 100 %:** kliknutí zvýrazní řádek přes všechny sloupce a dvojklik (`Enter`) otevře stránku v obchodě Steam; opraven pád pracovního procesu na `cp1252` u názvů achievementů v Unicode; jednoznačné hledání v katalogu podle `Released_DESC` (žádných ~30 % duplicit podle relevance) + neblokující upozornění na relaci, která přes noc vyprší | ✅ |
| 0.2.8 | **Vestavěné přihlášení ke Steamu v miniprohlížeči a automatické obnovení relace každých 24 h (`steam_login.py`):** vyskakovací okno `🌐 Přihlášení ke Steamu` na jedno kliknutí (Edge/Chrome/Brave) samo zachytí a ověří `sessionid` + `steamLoginSecure` bez nástrojů F12, k tomu tiché obnovení cookies na pozadí každých 24 h, když je zapnuté „Zapamatovat si mě“ | ✅ |
| 0.2.9 | **Oprava miniprohlížeče při restartu Edge ve Windows 11:** opravuje předčasné zrušení, které způsobovalo opětovné spuštění vrstvou kompatibility Edge (`--edge-skip-compat-layer-relaunch`), sleduje přes CDP, zda prohlížeč žije, čistě ho zavírá pomocí `Browser.close` bez osiřelých procesů a místo `/account/licenses/` přesměruje na úvodní stránku obchodu Steam | ✅ |
| 0.3.0 | **Nastavitelný souvislý protokol (`debug_log.py`):** 3 volitelné úrovně souboru protokolu (**Vypnuto** / **Jen důležité** / **Všechno**, úplný záznam včetně `worker --debug` a háčků HTTP/CDP/fondu/pádů), připisuje se do jediného souvislého `steam_idle.log` s prázdným řádkem při restartu, tajné údaje se samy začerní, a rychlá lišta na kartě **📜 Protokol** | ✅ |
| 0.3.1 | **Automatické přeskočení po 3 pokusech odolné vůči přestávce a klikací okno s podrobnostmi:** jednotlivé balíčky zdarma, které nejdou přidat nebo jsou regionálně omezené, se samy přeskočí po 3 potvrzených odmítnutích mimo přestávku (zkoušky přestávky se střídají, aby nic nestálo), přesné důvody se ukládají do `claimed_free.json` a **`přeskočeno X ↗`** pod **Přidáno** je klikací s filtrem důvodů, hledáním, odkazem do obchodu Steam a **↻ Zkusit znovu** | ✅ |
| 0.3.2 | **Vždy viditelné, větší a kontrastní posuvníky:** nejmenší výška jezdce 10 % (`virtual_table.py`), takže se u seznamů s 25 000 až 100 000+ řádky nikdy nescvrkne na 1 px, všechny posuvníky mají stálý ocelově modrý styl Steamu o ~19 px s rýhami, umisťují se jako první, aby se nikdy neořízly, a nahrazují samoskrývací posuvník na kartě Protokol | ✅ |
| 0.3.3 | **Ruční přeskočení balíčků zdarma pravým tlačítkem:** pravým tlačítkem na řádek balíček přeskočíte (nebo přeskočení vrátíte), otevřete jeho stránku na Steamu nebo zkopírujete AppID/SubID — platí hned, i během přestávky, a objeví se pod **👤 Přeskočeno ručně** v klikacím okně **`přeskočeno X ↗`** | ✅ |
| 0.3.4 | **Náhodná zkouška z celého katalogu proti shlukům 3+ zablokovaných:** než se po 3 odpovědích `HTTP 500` za sebou ohlásí přestávka, vyzkouší se až 2 čerstvé náhodné balíčky z celého katalogu — čistě to rozbije zaseknutí i s 10+ regionálně omezenými hrami za sebou nahoře (a náhodně se vybírají i zkoušky přestávky) | ✅ |
| 0.3.5 | **Úklid po nepovedených náhodných zkouškách a jasnější barvy tabulky:** nepovedené náhodné zkoušky i zkoušky přestávky se hned vrátí do stavu `"waiting"` na své původní místo (žádné zaseknuté zelené řádky) a rozhraní se aktualizuje bez souběhů; teplá jantarová pro odeslané požadavky, zelená výhradně pro přidané balíčky | ✅ |
| 0.3.6 | **Nastavitelné pořadí odemykání a přehledu achievementů (7 režimů + živé míchání):** výběr pořadí v **🏆 Achievementy** a v Nastavení (`Postup`, `Nejvíc achievementů první`, `Nejméně první`, `Nejvíc otevřených první`, `Název A→Z`, `Název Z→A`, `Náhodně + míchat`), fronta se přeřadí za běhu | ✅ |
| 0.3.7 | **Tabulka achievementů 1:1 s frontou a opětovné zařazení pravým tlačítkem:** už zkontrolované tituly s achievementy chráněnými na serveru stojí přehledně jako `✔ zkontrolováno (chráněno)` pod skutečně otevřenými hrami (při spuštění a zastavení nic neposkakuje), s volbou **↻ Zkontrolovat achievementy znovu** pod pravým tlačítkem | ✅ |
| 0.3.8 | **Stabilní vydání pro více systémů (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 a ARM64):** plné Steamworks pro macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 a `libsteam_api.so` ELF64), složky Steamu (včetně Flatpaku a Snapu), doladěné rozhraní pro macOS/Linux, balíčky `.dmg` / `.tar.gz` / `.deb` a sestavování i vydávání na 4 systémech | ✅ |
| 0.3.9 | **Tmavá lišta okna ve Windows i bez zaměření, čisté rozbalovací nabídky a spuštění či přidání jedné položky pravým tlačítkem:** nativní tmavá titulková lišta DWM ve Windows 10/11, která zůstane tmavá i bez zaměření, v rozbalovacích nabídkách už nezůstává modře označený text a jednu hru či balíček spustíte nebo přidáte pravým tlačítkem ve všech 3 režimech (**⏱ Herní doba**, **🏆 Achievementy**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | Free Packages předává nové hry živě do herní doby a achievementů | ✅ |
| 0.4.1 | Oprava: zavření maximalizovaného okna už neproklikne do okna za ním | ✅ |
| 0.4.2 | Nová edice: nativní aplikace pro PC ve Flutteru/Dartu | ✅ |
| 0.4.3 | Edice Flutter: všechny funkce aplikace v Pythonu, k tomu regresní testy | ✅ |
| 0.4.4 | Edice Flutter: všechna nastavení, mezipaměť obrázků, úplný protokol a instalátor pro Windows | ✅ |
| 0.4.5 | Free Packages: živé statistiky, nastavení hledání přímo na místě, 8 způsobů řazení | ✅ |
| 0.4.6 | Opravený seznam Free Packages: achievementy, řazení, důvody pauzy, názvy, AppID a výběr | ✅ |
| 0.4.7 | Flutter: nastavení, která se jen ukládala, teď opravdu fungují, bezpečnostní otázky, „Zobrazit seznam“ a „Vyzkoušet relaci“ | ✅ |
| 0.4.8 | Flutter: nabídky pravého tlačítka, celý seznam přeskočených, vysvětlivky, vlastní složka dat, pořadí hledání v obchodě | ✅ |
| 0.4.9 | Aplikace Flutter v angličtině a němčině s přepínačem jazyka | ✅ |
| 0.5.0 | Aplikace v Pythonu: pořadí seznamu Free Packages, karty stavů a klikací dlaždice | ✅ |
| 0.5.1 | Hry, které Steam odmítne, se při běhu achievementů přeskočí | ✅ |
| 0.5.2 | Oddělené instalátory pro Python a Flutter, správné označení verzí | ✅ |
| 0.5.3 | Z Python/Tkinter a Flutter/Dart jsou dva samostatné programy | ✅ |
| 0.5.4 | Zase se najde celá knihovna (nová rozdělená mezipaměť appinfo ve Steamu) | ✅ |
| 0.5.5 | Pořadí herní doby (nejméně zbývajícího času první) a spolehlivé zastavení na cíli | ✅ |
| 0.5.6 | Jeden seznam v pořadí spouštění, karty achievementů, přenosná verze Flutter jako jediné EXE | ✅ |
| 0.5.7 | 📱 Ovládání z telefonu pro oba programy | ✅ |
| 0.5.8 | Společný instalátor pro oba programy; každý instalátor umí i aktualizovat | ✅ |
| 0.5.9 | Vyhledávací pole v každém sloupci tabulky | ✅ |
| 0.6.0 | Skutečný limit Steamu pro bezplatné licence, oprava HTTP 403, všech 84 kódů výsledků | ✅ |
| 0.6.1 | Přenosné verze pro Linux (AppImage) a macOS (ZIP) | ✅ |
| 0.6.2 | Vlastněné hry z účtu Steam, kontrola před přidáním, filtry ignorovaných a seznamu přání | ✅ |
| 0.6.3 | Chráněné achievementy se přeskakují, ochrana vrácení peněz | ✅ |
| 0.6.4 | Přihlašovací cookies Steamu ve Správci přihlašovacích údajů systému Windows | ✅ |
| 0.6.5 | 📱 Aplikace do telefonu pro Android a iPhone | ✅ |
| 0.6.6 | Free Packages: jen rozdávané hry, dema opravdu vypnutá | ✅ |
| 0.6.7 | Pohled na achievementy každé hry: odemknout nebo zamknout jednotlivé | ✅ |
| 0.6.8 | Přirozené odemykání achievementů: nejběžnější první, náhodné pauzy | ✅ |
| 0.6.9 | Režim hlídače: časově omezené rozdávání přidává automaticky | ✅ |
| 0.7.0 | Úklid bezplatných licencí | ✅ |
| 0.7.1 | Sbírání sběratelských karet | ✅ |
| 0.7.2 | Idlování se pozastaví, když hrajete sami | ✅ |
| 0.7.3 | Používá vlastní steamclient64.dll Steamu | ✅ |
| 0.7.4 | Uplatnit najednou mnoho klíčů Steam | ✅ |
| 0.7.5 | Seznam přání a hlášení slev | ✅ |
| 0.7.6 | Místo na disku a instalace | ✅ |
| 0.7.7 | Šifrované ovládání z telefonu (TLS s připnutým certifikátem) | ✅ |
| 0.7.8 | Správce uložených pozic | ✅ |
| 0.7.9 | Běžící hry už neukazují aktuální běh dvakrát | ✅ |
| 0.8.0 | Volitelný úklid knihovny, chytřejší úklid bezplatných licencí | ✅ |
| 0.8.1 | Chytřejší vícestupňový odhad zbývajícího času, který se učí váš rytmus | ✅ |
| 0.8.2 | Certifikáty z osvědčených knihoven (žádná vlastní kryptografie) | ✅ |
| 0.8.3 | Cíl idlování „cena za hodinu“ | ✅ |
| 0.8.4 | Ověřené aktualizace, bezpečnější ovládání z telefonu, prošlá kontrola kódu | ✅ |
| 0.8.5 | Statistiky s hodnotou účtu | ✅ |
| 0.8.6 | Standardy pro komunitu, šablony a wiki v 17 jazycích | ✅ |
| 0.8.7 | Úplná wiki: 12 stránek v 17 jazycích | ✅ |
| 0.8.8 | Wiki prozatím stažena | ✅ |
| 0.8.9 | Free Packages po výpadku internetu pokračuje | ✅ |
| 0.9.0 | Úplná wiki: 12 stránek v 17 jazycích | ✅ |
| 0.9.1 | Automatické spuštění s PC, pokračování po restartu, alarm v telefonu při odpojení | ✅ |
| 0.9.2 | Rozpoznání DLC a modů bez základní hry | ✅ |
| 0.9.3 | Bezplatné základní hry první, placené hry se přeskakují, oprava „Zkusit přeskočené znovu“ | ✅ |
| 0.9.4 | Zkusit znovu chráněné achievementy, okno pro načtení Free Packages | ✅ |
| 0.9.5 | Mezipaměť Free Packages se ukládá čitelně (jedna položka na řádek) | ✅ |
| 0.9.6 | Chráněné achievementy zkusit znovu z nabídky na vlastní kartě | ✅ |
| 0.9.7 | Poctivá počítadla při hledání, okna se otevírají nad oknem aplikace | ✅ |
| 0.9.8 | Jasný důvod u každé stránky v obchodě bez bezplatné licence | ✅ |
| 0.9.9 | Instalátor nejdřív zavře běžící program, zachová zástupce na ploše, vzhled Design Alpha | ✅ |
| 1.0.0 | Rozpoznání předběžného přístupu, o limitu aktivací rozhoduje Steam | ✅ |
| 1.0.1 | Instalátor Design Alpha ukazuje živý seznam kopírovaných souborů | ✅ |
| 1.0.2 | Ukládání odolné vůči pádu v obou aplikacích, závora před vydáním | ✅ |
| 1.0.3 | Balíčky se přidávají v pořadí, které ukazuje seznam | ✅ |
| 1.0.4 | Každé vydání sestaví přesně ten commit, který ho spustil | ✅ |
| 1.0.5 | Žádné falešné „relace vypršela“ při limitu Steamu | ✅ |
| 1.0.6 | Stránka nastavení na širokých obrazovkách až ve třech sloupcích | ✅ |
| 1.0.7 | Celkový zbývající čas pro všechny tři režimy | ✅ |
| 1.0.8 | Kombinovaný cíl, změna cíle za běhu | ✅ |
| 1.0.9 | Počet achievementů jako v profilu na Steamu (přepínatelné) | ✅ |
| 1.1.0 | 🤖 Asistenti s umělou inteligencí (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … umí program číst a (volitelně) ovládat | ✅ |
| 1.1.1 | „Připojit Claude Desktop“ najde novou složku dat Claude | ✅ |
| 1.1.2 | Běží dál vedle hodin (ikona na hlavním panelu s přehledem), pamatuje si okno | ✅ |
| 1.1.3 | Kontrola profilu na Steamu je v nastavení vysvětlená a umí začít znovu; opravené číslo profilu | ✅ |
| 1.1.4 | Zase úplný plán vývoje, z každého vydání se stane nasazení na GitHubu | ✅ |
| 1.1.5 | Soubor .exe pro Windows s vlastním zavaděčem a údaji o souboru (vydavatel Rheinwolf), méně falešných poplachů Defenderu | ✅ |
| 1.1.6 | Každé vydání dostane i svůj balíček; stará vydání zaznamenána jako nasazení | ✅ |
| 1.1.7 | Každý soubor JSON čitelný a seřazený A–Z / 0–∞, nové položky se zařadí na místo | ✅ |
| 1.1.8 | Nativní soubory pro Windows ARM64 u obou programů (pracovní proces Steamu zůstává x64) | ✅ |
| 1.1.9 | Uložit celý katalog Steamu do mezipaměti (aktualizovat / sestavit znovu) a vlastní složka mezipaměti | ✅ |
| 1.2.0 | Katalog eviduje každou aplikaci (dema, DLC, mody …) s údaji z obchodu a oknem statistik | ✅ |
| 1.2.1 | Jeden společný seznam změn: společné změny napsané jednou | ✅ |
| 1.2.2 | Párování telefonu šifrované systémem Windows, jednorázové kódy, PC se zase najde, vlastní heslo TOTP, úvodní obrazovka aplikace | ✅ |
| 1.2.3 | Oprava Flutteru: šifrování starých nastavení už neblokuje config.json | ✅ |
| 1.2.4 | Jeden animovaný instalátor Windows pro oba programy (x64/ARM64), jednotlivé soubory v jednom ZIPu | ✅ |
| 1.2.5 | Aktualizace během sekund bez instalátoru: stažení na pozadí, jedno kliknutí, běžící hry jedou dál | ✅ |
| 1.2.6 | Program Flutter na Linuxu a macOS, po jednom instalátoru pro Linux (.run) a macOS (.dmg) | ✅ |
| 1.2.7 | Přihlášení ke Steamu přežije aktualizace, zavření přihlašovacího okna už nezablokuje tlačítko | ✅ |
| 1.2.8 | Kontrola profilu na Steamu zase projde celý katalog (nejdřív počty, 429 zpomaluje) | ✅ |
| 1.2.9 | Vlastní steamclient64.dll Steamu je všude výchozí (DLL hry = ladicí možnost) | ✅ |
| 1.3.0 | Každé nasazení uvádí svou verzi, žádné mezery | ✅ |
| 1.3.1 | Všechny mezipaměti v jednom souboru SQLite (steam_cache.db), správa mezipaměti v nastavení | ✅ |
| 1.3.2 | Úplné vydání 1.3.1 pro Windows (testy Flutteru i ve Windows) | ✅ |
| 1.3.3 | V obou programech vždy nejnovější SQLite, verze se ukazuje ve správě mezipaměti | ✅ |
| 1.3.4 | Správa mezipaměti živá a správná, mezipaměť Free Packages se všemi druhy | ✅ |
| 1.3.5 | Zkušební instalátor Windows pro každý pull request (vyzkoušet před vydáním) | ✅ |
| 1.3.6 | Šifrování AES-256 pro všechny tajné údaje na každém systému + přenosový balíček (Argon2id) | ✅ |
| 1.3.7 | Editor statistik a achievementů (úprava hodnot jako SAM/SGI, zálohy, 20 možností) | ✅ |
| 1.3.8 | Rozvrhy idlování: kdy smí která funkce běžet (pravidla, podle funkce, rozsah dat) | ✅ |
| 1.3.9 | Místa uložených pozic mimo Steam Cloud z databáze Ludusavi | ✅ |
| 1.4.0 | Rozhraní v Pythonu v 17 jazycích, řídí se jazykem systému | ✅ |
| 1.4.1 | Editor uložených pozic (JSON/INI/XML/plist/SQLite/registr/hex, záloha před každou změnou, 22 možností) | ✅ |
| 1.4.2 | Nativní aplikace pro iPhone s Liquid Glass (iOS 26), nové ikony aplikací, 26 možností vzhledu | ✅ |
| 1.4.3 | Rozhraní Flutter v 17 jazycích, řídí se jazykem systému | ✅ |
| 1.4.4 | Oprava: okno Pythonu zamrzlo při „Hledat aktualizace“ | ✅ |
| 1.4.5 | Oprava: Free Packages už neuvádí nevydané hry („Již brzy“) | ✅ |
| 1.4.6 | Mezipaměť a katalog Steamu na jednom místě, kontrola profilu už nezačíná znovu u knihovny | ✅ |
| 1.4.7 | Vlastní karta Uložené hry: prohledat celou knihovnu, upravit, zálohovat nebo otevřít pozice jedním kliknutím; pravé tlačítko → Upravit uloženou pozici | ✅ |
| 1.4.8 | Oprava: kolečko myši posouvalo i okno za dialogem | ✅ |
| 1.4.9 | Karta hledání v obchodě: celý katalog Steamu, filtry, předvolby, skrytí vlastněných her | ✅ |
| 1.5.0 | Okno aktualizace ukazuje společné změny; aktualizace jedním kliknutím i u instalací pro všechny uživatele | ✅ |
| 1.5.1 | Free Packages: jemný filtr podle hodnocení, značek a jazyka, playtesty, pauza, když hrajete | ✅ |
| 1.5.2 | Idlování se pozastaví, když hrajete na jiném zařízení (např. Steam Deck) | ✅ |
| 1.5.3 | Kolekce se samy plní podle pravidel (dema, 100 %, žánr, značky, hodnocení …), s náhledem a zálohou | ✅ |
| 1.5.4 | Tempo odemykání jako při hraní: pořadí a pauzy podle celosvětové míry nebo veřejného profilu přítele | ✅ |
| 1.5.5 | Příkazová řádka a serverový režim bez okna, k tomu obraz Docker se Steamem | ✅ |
| 1.5.6 | Asistenti s umělou inteligencí i v programu Flutter; skutečný plugin pro Claude v každém vydání; okno připojení s kontrolkami | ✅ |
| 1.5.7 | Uložené pozice srozumitelnými slovy, nabídka cheatů pro 20 her, mody z jejich vlastních repozitářů na GitHubu (jen offline hry) | ✅ |
| 1.5.8 | Nové okno Pythonu (Qt) s designy, běžícím světlem a plynulým posouváním; klasické okno zůstává k dispozici | ✅ |
| 1.5.9 | Přepínání mezi vlastními účty Steam bez hesla; každý účet s vlastními seznamy a nastavením | ✅ |
| 1.6.0 | Jeden animovaný instalátor pro Linux: oba programy, x86_64 i ARM64 v jediném souboru | ✅ |
| 1.6.1 | Sběratelské karty, inventář a komunitní trh v jednom okně: ceny, hodnoty v drahokamech, chybějící karty, prodej až po vašem souhlasu | ✅ |
| 1.6.2 | Pomocník pro události Steamu: co výprodej dává zdarma, co ještě zbývá, termíny a připomínky; fronta objevů na přání | ✅ |
| 1.6.3 | Správa screenshotů (zálohovat, obnovit, exportovat, přidat) a souborů z Workshopu, včetně zbytků po odinstalovaných hrách | ✅ |
| 1.6.4 | Cíl idlování „tak dlouho, jak lidem trvá hru dohrát“ (IGDB nebo vlastní časy) se sloupcem v knihovně | ✅ |
| 1.6.5 | Nejrychlejších 100 % ve vaší knihovně, hledání návodů ke každému achievementu, graf vašich odemčení v čase | ✅ |
| 1.6.6 | Využít volná místa achievementů pro herní dobu | ✅ |
| 1.6.7 | Program Flutter: použitelný hned po aktualizaci, běžící hry zůstávají vidět, okno se otevře na správném monitoru | ✅ |
| 1.6.8 | Chybějící obrázky her doplněné ze Steamu a SteamGridDB, obrázky v seznamu knihovny v Pythonu | ✅ |
| 1.6.9 | Rodina Steam: půjčené hry s majitelem a opatrná pravidla pro jejich idlování | ✅ |
| 1.7.0 | Všechny nové funkce vyzkoušené společně: opraveno sdílení míst, malá okna a zapomenuté německé texty | ✅ |
| 1.7.1 | Okno aktualizace s celým seznamem změn ve vašem jazyce; nedokončená vydání se přeskakují | ✅ |
| 1.7.2 | Nové okno: plynulé posouvání, filtry bez čekání, obrázky načtené dopředu; hry běží dál, i když přepnete okno | ✅ |
| 1.7.3 | Instalátor aktualizuje, i když hry běží | ✅ |
| 1.7.4 | Obrázky celého obchodu Steam dopředu, pokud chcete: nejdřív se změří velikost, lze pozastavit a pokračovat | ✅ |
| 1.7.5 | Hry bez licence se počítají jako zkontrolované, místo aby zůstaly navždy otevřené | ✅ |
| 1.7.6 | Čísla řádků úplně vlevo v každém seznamu her, jen jako vodítko při posouvání | ✅ |
| 1.7.7 | Automatické aktualizace: vypnuto, jen načíst, nebo samy nainstalovat, s vlastními časy hledání a bez otázky Windows | ✅ |
| 1.7.8 | Obrázky z obchodu se zase načítají poté, co Steam přestěhoval server s obrázky, a chyby uvádějí skutečný důvod | ✅ |
| 1.7.9 | Nové okno je uspořádané a úsporné: vlastní položky nabídky, nastavení uprostřed, zvětšení pro seznamy i okno | ✅ |
| 1.8.0 | Automatické aktualizace už nečekají na Free Packages, které pak pokračuje tam, kde bylo | ✅ |
| 1.8.1 | Free Packages pokračuje po aktualizaci, i když přihlášení ke Steamu není uložené | ✅ |
| 1.8.2 | Herní doba se počítá jednou: správné hodiny po aktualizaci, zastavení i pauze | ✅ |
| 1.8.3 | Všechny složky v jednom přehledu: každou přesunete na vlastní místo, bezpečně zkopírovanou a porovnanou | ✅ |
| 1.8.4 | Nové balíčky zdarma přicházejí živě ze seznamu změn Steamu a jdou na začátek fronty | ✅ |
| 1.8.5 | Aktualizace lze ohlašovat push zprávou místo hledání; pevný čas hledání zmizel | ✅ |
| 1.8.6 | Po aktualizaci se okno vrátí maximalizované a na svém monitoru, i když bylo minimalizované | ✅ |
| 1.8.7 | Ikona vedle hodin je tam, dokud program běží | ✅ |
| 1.8.8 | Push zprávy do telefonu, i když je aplikace zavřená, k tomu alarm, když PC utichne | ✅ |
| 1.8.9 | Trh s kartami: nejvyšší nákupní objednávka, nové ceny pro vlastní nabídky, výroba a otevírání balíčků karet, opravené přihlášení ke komunitě | ✅ |
| 1.9.0 | Doba dohrání, Steam Deck a ProtonDB v hledání v obchodě a v pravidlech kolekcí, šablony „Zvládnuto“ a „Vzdáno“ | ✅ |
| 1.9.1 | Odznaky ukazují, které chybějící karty má bot SteamCardExchange na skladě, s odkazem (žádné nabídky výměny se neposílají) | ✅ |
| 1.9.2 | Steam Deck: plugin pro Decky ukazuje v herním režimu stav idlování a spouští nebo zastavuje PC | ✅ |
| 1.9.3 | Inventář jako hlavní stránka: filtrovat, chránit a prodat všechno, co nikdy nepoužijete | ✅ |
| 1.9.4 | Nástražný drát: aplikace sama pozná, když Steam nepřičítá herní dobu nebo ukazuje jiné hodiny | ✅ |
| 1.9.5 | Lovec příček na stránce statistik: celková herní doba, živý odpočet k dalšímu cíli, vlastní název příčky | ✅ |
| 1.9.6 | Každé ráno zpráva do telefonu: hodiny, nové hry zdarma, achievementy a chyby od včerejška | ✅ |
| 1.9.7 | Jedno tlačítko zastaví všechno, druhé navíc program úplně ukončí | ✅ |
| 1.9.8 | Ohlédnutí za rokem: osobní spis vašeho PC s hodinami, směnami a pracovním posudkem, jen ze zaznamenaných dat | ✅ |
| 1.9.9 | Upozornění, když sami spustíte 33. hru; idlovaná hra může uvolnit místo | ✅ |
| 2.0.0 | Přihlášení ke Steamu se včas samo obnoví; pokud přece vyprší, čeká jen Free Packages | ✅ |
| 2.0.1 | Lovec příček i v klasickém okně, všude jedna celková herní doba, limit Steamu vysvětlený ve vašem jazyce | ✅ |
| 2.0.2 | Mnohem méně paměti: katalog Steamu leží v RAM jen jednou, nebo jen jeho aktivní část, pokud chcete | ✅ |
| 2.0.3 | Přihlášení ke Steamu z telefonu: jedno klepnutí otevře aplikaci Steam, Free Packages pokračuje | ✅ |
| 2.0.4 | Rychlejší start programu v Pythonu: nejdřív okno, přehled a běžící hry, zbytek postupně | ✅ |
| 2.0.5 | Aplikace pro iPhone: každá karta a každá hra otevře stránku, design iOS 27, živá aktivita, widgety, Siri; stejné stránky na Androidu | ✅ |
| 2.0.6 | Aplikace pro iPhone se teď jmenuje *Idle Remote*, demo bez PC, připraveno pro TestFlight a AltStore PAL | ✅ |
| 2.0.7 | Plynulé nové okno programu v Pythonu: designy, stránky a seznamy reagují hned, běžící hry jsou zelené | ✅ |
| 2.0.8 | Playlisty až s 32 oblíbenými hrami, které běží, dokud je nezastavíte, a režim jen pro placené hry | ✅ |
| 2.0.9 | Osvětlení PC (RGB): klávesnice, myš a ventilátory ukazují běžící světlo okna | ✅ |
| 2.1.0 | Seznam herní doby s kartami Vše, Otevřené, Hotové a Přeskočené, vždy živý | ✅ |
| 2.1.1 | Hledání levných herních balíčků v obchodě s cenou za novou hru a označené hry jdou do košíku Steamu společně | ✅ |
| 2.1.2 | Steam Ladder v lovci příček: vaše místo ve světě, v regionu a v zemi a koho předběhnete příště | ✅ |
| 2.1.3 | Přesouvání složek: ukazatel běží celou dobu; okna se otevírají tam, kde je program; celý seznam změn i bez internetu | ✅ |
| 2.1.4 | Jedno úložiště obrázků pro všechna okna; seznam her, seznam přání, inventář a ceny jsou po startu hned tady; všechny mezipaměti v jedné tabulce | ✅ |
| 2.1.5 | Připojení staré složky dat po nové instalaci Windows: rozpozná se a sloučí, nic se nepřepíše | ✅ |
| 2.1.6 | Ovládání z telefonu na cestách bez VPN: přes schránku ve vašem vlastním bezplatném účtu Cloudflare; Tailscale zůstává jako možnost s návodem krok za krokem | ✅ |
| 2.1.7 | Idlované hry samy uvolní místo, když spustíte hru, takže zůstane u 32; žádných 33 her po aktualizaci | ✅ |
| 2.1.8 | Achievementy se za běhu počítají jednou; herní doba a stavový řádek se řídí otevřeným pohledem; klasické okno se překresluje bez zasekávání | ✅ |
| 2.1.9 | Katalog balíčků: každý balíček na Steamu v databázi mezipaměti, čerstvý díky seznamu změn Steamu | ✅ |
| 2.2.0 | Okno seznamu změn: nedokončené verze jsou označené a každou starší verzi lze vrátit | ✅ |
| 2.2.1 | Tabulka na kartě Achievementy: knihovna, balíčky zdarma a každá hra na Steamu, u každé to, co počítá profil na Steamu | ✅ |
| 2.2.2 | Ovládání z telefonu: seznam adres říká, jak do toho zapadá Cloudflare a zda je nastavený | ✅ |
| 2.2.3 | Ovládání z telefonu: jedna karta pro domov i cesty, pevná adresa a která cesta se právě používá | ✅ |
| 2.2.4 | Aplikace v telefonu: otevře se rovnou s hlavním PC, přehled lze vypnout, ukazuje se cesta spojení | ✅ |
| 2.2.5 | Nové README: odznaky, ikona aplikace a obrázky | ✅ |
| 2.2.6 | Aplikace v telefonu: tlačítko ping s milisekundami do PC a zpět, seznam změn klepnutím na verzi aplikace | ✅ |
| 2.2.7 | Sdílená místa: pozastaví se hra, která má k cíli nejdál, skoro hotová už po restartu nečeká | ✅ |
| 2.2.8 | Jedno okno pro program na PC, to v Qt; klasické okno a program Flutter pro PC dostávají vydání na rozloučenou | ✅ |
| 2.2.9 | Jeden program pro PC, část 1: program Flutter se už nesestavuje | ✅ |
| 2.3.0 | Jeden program pro PC, část 2: zdrojový kód odebrán | ✅ |
| 2.3.1 | Jeden program pro PC, část 3: odebrán i zbytek | ✅ |
| 2.3.2 | Jeden program pro PC: program Flutter už není součástí, aplikace do telefonu zůstávají | ✅ |
| 2.3.3 | Historie pingu: každé měření zůstává na PC, v obou směrech, a ukazuje se v aplikaci v telefonu | ✅ |
| 2.3.4 | Nové obrázky v README: jeden program pro PC | ✅ |
| 2.3.5 | Aktualizace na očích: tlačítka v záhlaví okna, oznámení Windows s odpočtem a karta, když je okno pryč | ✅ |
| 2.3.6 | Chyby z každodenního používání: používané soubory, hry, které Steam odmítá, a přihlášení k trhu | ✅ |
| 2.3.7 | Oznámení přímo z aplikace v telefonu, bez ntfy: na Androidu hned, pro iPhone připraveno | ✅ |
| 2.3.8 | Inventář uložený natrvalo: obsah, ceny, vývoj cen a celý trh Steamu, pokud chcete | ✅ |
| 2.3.9 | Okno už nezamrzne, když otevřete seznam změn | ✅ |
| 2.4.0 | Historie každého předmětu v inventáři: kolik jste jich měli, kolik stál a kdy | ✅ |
| 2.4.1 | Zbývají jen dva názvy: aplikace pro PC a aplikace v telefonu | ✅ |
| 2.4.2 | Okno už nezamrzá, když se načítá inventář; trh Steamu říká, na co čeká | ✅ |
| 2.4.3 | Všechna nastavení mezipaměti celé aplikace seřazená na jednom místě v nastavení | ✅ |
| 2.4.4 | Vývoj cen každého předmětu na trhu Steamu, pokud chcete, a oddělené intervaly aktualizace pro vlastní předměty a celý trh | ✅ |
| 2.4.5 | Achievementy chybějícího DLC už běh nezablokují a program ukáže, které DLC zbytek obsahuje a kolik stojí | ✅ |
| 2.4.6 | Free Packages hledá bezplatná DLC ke každé hře a přidá je hned za ní | ✅ |
| 2.4.7 | Free Packages zase počítá správně: žádné další balíčky „ještě nenačteno“, které už v seznamu jsou | ✅ |
| 2.4.8 | Aplikace v telefonu: protokol jako miniterminál | ✅ |
| 2.4.9 | Lovec příček: porovnání jen placených her, živé hodiny na iPhonu | ✅ |
| 2.5.0 | Aplikace pro Android: postavená od základů znovu ve vzhledu Pixelu | ✅ |
| 2.5.1 | Výpadek internetu: hry běží dál, potom aplikace porovná stav se Steamem a informační tabule v telefonu ukáže výsledek | ✅ |
| 2.5.2 | Aplikace pro Android se aktualizuje sama, hned vedle seznamu změn; aplikace pro iPhone řekne, když je nová verze | ✅ |
| 2.5.3 | Méně zamrzání: Free Packages, inventář a statistiky už okno nezdržují | ✅ |
| 2.5.4 | Tempo odemykání podle skutečných profilů: více profilů, náhled pro každou hru, vlastní profil pro každou hru, klidné noci | ✅ |
| 2.5.5 | Uložené pozice her, které nejsou ze Steamu, a bezpečnější zálohy pozic v registru Windows | ✅ |
| 2.5.6 | Rychlý start: okno se otevře, jakmile je hotový přehled, ostatní stránky následují v klidné chvíli | ✅ |
| 2.5.7 | Správa telefonů: seznam všech spárovaných telefonů, práva pro každý (jen se dívat, ovládat, správce), odhlášení jednotlivých telefonů | ✅ |
| 2.5.8 | Messenger mezi PC a telefony: soukromé i skupinové chaty, šifrované od konce ke konci | ✅ |
| 2.5.9 | Sady achievementů s ukazateli a vlastním cílem; ruční odemykání přeskočí, co je mimo dosah | ✅ |
| 2.6.0 | Novinky na Discord, Telegram, Home Assistant nebo vlastní adresu, každá s vlastním výběrem zpráv a zkušebním tlačítkem | ✅ |
| 2.6.1 | Seznam sledovaných předmětů na trhu Steamu s cenovým alarmem na PC i v telefonu | ✅ |
| 2.6.2 | Žádný další vzácný pád při otevírání nebo zavírání okna | ✅ |
| 2.6.3 | Aplikace pro iPhone: messenger funguje v demu a řekne, když je Klíčenka zavřená | ✅ |
| 2.6.4 | Ukazuje a hlásí hry zdarma na Epicu, GOG a Prime Gaming, s datem konce a odkazem na stránku obchodu | ✅ |
| 2.6.5 | Výměna přebytečných sběratelských karet s přáteli jedna za jednu | ✅ |
| 2.6.6 | Režim sebezničení: celá knihovna najednou | ✅ |
| 2.6.7 | Opraveno: špatné nadpisy v nastavení | ✅ |
| 2.6.8 | Ohlédnutí za rokem se stránkou Steam Replay: vlastní čísla Steamu vedle čísel aplikace | ✅ |
| 2.6.9 | Opraveno: režim sebezničení na Macu | ✅ |
| 2.7.0 | Opraveno: jediná položka na hlavním panelu a v nabídce Start ve Windows | ✅ |
| 2.7.1 | Opraveno: instalátor už to nevzdá kvůli programu, který mezitím skončil | ✅ |
| 2.7.2 | Párování telefonu odkudkoli, přes mobilní data i se zapnutou VPN | ✅ |
| 2.7.3 | iPhone ukazuje svůj vlastní název a zvolená desetinná místa platí všude | ✅ |
| 2.7.4 | Protokol v telefonu je živý a tak dlouhý, jak chcete | ✅ |
| 2.7.5 | Aplikace pro Android: zpět na starší verzi a nový název | ✅ |
| 2.7.6 | Celková herní doba až na 20 desetinných míst, rozepsaná až na attosekundy | ✅ |
| 2.7.7 | Ohlédnutí za rokem je teď i v telefonu | ✅ |
| 2.7.8 | Rozšíření prohlížeče, které na stránkách Steamu ukazuje, jak daleko hra tady je | ✅ |
| 2.7.9 | PC zůstane při idlování vzhůru a může usnout, když je všechno hotové | ✅ |
| 2.8.0 | Kostka vybere z vaší vlastní knihovny, co budete dnes hrát | ✅ |
| 2.8.1 | Kalendář vydání ukazuje, kdy vyjdou hry z vašeho seznamu přání | ✅ |
| 2.8.2 | Aplikace v telefonu: Android 7.0 se zase dostane na GitHub | ✅ |
| 2.8.3 | Aplikace v telefonu: protokol se při načítání už nepřeruší | ✅ |
| 2.8.4 | Lovec příček: prosté odpočty, druhý cíl a součet ve dnech | ✅ |
| 2.8.5 | Odškrtávání výpadků internetu, jejich pozdější dohledání a přehled všech IP adres | ✅ |
| 2.8.6 | Nástražný drát: kolik chybí, proč a jak to napravit | ✅ |
| 2.8.7 | Aplikace v telefonu: telefony s Androidem ukazují svůj model | ✅ |
| 2.8.8 | Telefon může přivést další telefon | ✅ |
| 2.8.9 | Ovládání z telefonu: všechno na jedné přehledné stránce s jediným QR kódem | ✅ |
| 2.9.0 | Aplikace pro Android: demo bez PC, připraveno pro Google Play | ✅ |
| 2.9.1 | Průvodce nastavením: krok za krokem nejdůležitějšími nastaveními | ✅ |
| 2.9.2 | Lovec příček: každé další místo, i hluboko pod první stovkou | ✅ |
| 2.9.3 | Aplikace v telefonu: dlouhé hodnoty už text nerozmáčknou | ✅ |
| 2.9.4 | Seznam telefonů: jak stará je bezpečnostní aktualizace Androidu? | ✅ |
| 2.9.5 | Messenger: stejná nastavení na všech zařízeních | ✅ |
| 2.9.6 | Oznámení: jedna zpráva místo 29 a uklizenější nastavení | ✅ |
| 2.9.7 | Stejná nastavení na všech zařízeních, nejen v messengeru | ✅ |
| 2.9.8 | Nastavení programu v telefonu | ✅ |
| 2.9.9 | Aplikace v telefonu: demo se už neplete s vaším skutečným PC | ✅ |
| 3.0.0 | Znovu se zeptat Steam Ladder jedním klepnutím, v telefonu i na PC | ✅ |
| 3.0.1 | Lovec příček: místa a hodiny v jednom seznamu a karty s čísly nahoře | ✅ |
| 3.0.2 | Režim sebezničení: nainstalované hry doopravdy a žádný telefon ho nesmí spustit | ✅ |
| 3.0.3 | Bezplatné a placené hry se idlují po sobě a vy určíte, který seznam začne | ✅ |
| 3.0.4 | Všechny otevřené sběratelské karty na jeden zátah, se zprávou, když karta dorazí | ✅ |
| 3.0.5 | Seznamy stejné velikosti v každém režimu a jen celé řádky | ✅ |
| 3.0.6 | Jedno číslo pro každou změnu a stránka pro pomoc a kontakt | ✅ |
| 3.0.7 | Malá oslava, když vaše celková herní doba dosáhne cíle, na PC i v telefonu | ✅ |
| 3.0.8 | Kalkulačka dohánění pro žebříček herní doby jedné hry | ✅ |
| 3.0.9 | Kolik idlování stojí na elektřině | ✅ |
| 3.1.0 | Android: widget na plochu | ✅ |
| 3.1.1 | Řekněte svému PC, co má dělat: hlasové příkazy v aplikaci v telefonu | ✅ |
| 3.1.2 | Porovnejte svou herní dobu s přáteli na Steamu | ✅ |
| 3.1.3 | iPhone: widget dohání Android | ✅ |
| 3.1.4 | Aplikace pro Android a iPhone na stejné úrovni | ✅ |
| 3.1.5 | Nastavení telefonu v novém pořadí, od začátku všude stejná | ✅ |
| 3.1.6 | Tlačítko Uložit místo okamžitých změn | ✅ |
| 3.1.7 | Herní doba se skládá z bloků na vlastní stránce | ✅ |
| 3.1.8 | Bezpečnostní nálezy prověřeny a mezery uzavřeny | ✅ |
| 3.1.9 | Opravy plánů herní doby a aplikací v telefonu | ✅ |
| 3.2.0 | Ztracených 100 %: dokončené hry, které dostaly nové achievementy | ✅ |
| 3.2.1 | Porovnání herní doby s přáteli i v telefonu | ✅ |
| 3.2.2 | Skrytí jednotlivých her ve všech seznamech | ✅ |
| 3.2.3 | Rozšíření prohlížeče: cena a nejnižší cena na stránkách obchodu | ✅ |
| 3.2.4 | Novinky a poznámky k aktualizaci vašich vlastních her | ✅ |
| 3.2.5 | Prodej celého inventáře vlastním tempem | ✅ |
| 3.2.6 | Porovnejte své achievementy s přáteli na Steamu | ✅ |
| 3.2.7 | Nákup chybějících sběratelských karet v jednom balíku | ✅ |
| 3.2.8 | Opravy prodeje, přátel, novinek a skrytých her | ✅ |
| 3.2.9 | Neviditelnost pro přátele | ✅ |
| 3.3.0 | Zaplacené ceny | ✅ |
| 3.3.1 | Hlídač karet | ✅ |
| 3.3.2 | Opravy hlídače karet, zastavování a změny účtu | ✅ |
| 3.3.3 | Ceny na přání pro váš seznam přání | ✅ |
| 3.3.4 | Uložené pozice se zálohují samy | ✅ |
| 3.3.5 | Vaše úroveň na Steamu a nejlevnější cesta nahoru | ✅ |
| 3.3.6 | Bezpečnější zálohy uložených pozic, opravy cen na přání a úrovně na Steamu | ✅ |
| 3.3.7 | Kontrola Steamu pozná, když Steam něco změní | ✅ |
| 3.3.8 | Screenshoty se samy kopírují do vaší vlastní složky | ✅ |
| 3.3.9 | Bezpečnější kopie screenshotů a šetrnější Kontrola Steamu | ✅ |
| 3.4.0 | Které hry mohou pryč, když je disk plný | ✅ |
| 3.4.1 | Deník toho, co jste opravdu hráli | ✅ |
| 3.4.2 | „Uvolnit místo“ a „Herní deník“ říkají totéž a nic nezmizí bez otázky | ✅ |
| 3.4.3 | Vitrína trofejí s vašimi nejvzácnějšími achievementy | ✅ |
| 3.4.4 | Zbavte se své hromady hanby | ✅ |
| 3.4.5 | „Vitrína trofejí“ se plní i bez režimu achievementů a „Hromada hanby“ zná vaše skutečné tempo | ✅ |
| 3.4.6 | Stahování Steamu na jeden pohled | ✅ |
| 3.4.7 | Zjistěte, které z vašich her už se nedají koupit | ✅ |
| 3.4.8 | Idlování se po stahování vždy vrátí a „Zastavit vše“ dosáhne na každou otázku pro Steam | ✅ |
| 3.4.9 | Zjistěte, která DLC vašim hrám chybí a kolik stojí | ✅ |
| 3.5.0 | Prohlížejte, měňte a vracejte možnosti spuštění všech svých her | ✅ |
| 3.5.1 | Možnosti spuštění zůstanou celé, hesla skrytá a žádné DLC se nevynechá | ✅ |
| 3.5.2 | Kolik lidí právě teď hraje vaše hry | ✅ |
| 3.5.3 | Prohlédněte si uložené pozice ve svém cloudu Steamu a zkopírujte si je do PC | ✅ |
| 3.5.4 | Cloud Steamu se opravdu kopíruje a počty hráčů vědí, co je obvyklé | ✅ |
| 3.5.5 | Vlastní poznámky, hodnocení a stavy pro každou hru | ✅ |
| 3.5.6 | Vaše hry z jiných obchodů, porovnané se Steamem | ✅ |
| 3.5.7 | Poznámky se nikdy nepřepíšou a žádný launcher nepřijde o své hry | ✅ |
| 3.5.8 | Programy, které se spouštějí a ukončují s vašimi hrami | ✅ |
| 3.5.9 | Hlídejte a ukládejte své mody z Workshopu | ✅ |
| 3.6.0 | Každý jazyk je vlastní soubor | ✅ |
| 3.6.1 | Vyberte si písmo: 60 je součástí, přes 1 800 dalších na vyžádání | ✅ |
| 3.6.2 | Jazyky zůstávají, odpojené mody se neztratí, programy se spouštějí spolehlivě | ✅ |
| 3.6.3 | Pět nových jazyků: indonéština, vietnamština, thajština, bengálština a urdština | ✅ |
| 3.6.4 | Rozšíření prohlížeče: tržní hodnoty na stránkách Steamu | ✅ |
| 3.6.5 | Jazyky a písma bydlí jen ve svých složkách | ✅ |
| 3.6.6 | Kostka písem: každých pár minut, hodin, dní, týdnů nebo měsíců jiné písmo | ✅ |
| 3.6.7 | Herní večer s přáteli ze Steamu | ✅ |
| 3.6.8 | Tiché aktualizace zachovají zástupce na ploše, nepovedený instalátor to řekne | ✅ |
| 3.6.9 | Tři nářečí: bavorština, dolnoněmčina a švýcarská němčina | ✅ |
| 3.7.0 | Herní večer zná nové přátele, prohlížeč se ptá v klidu, systémy v nářečí dostanou němčinu | ✅ |
| 3.7.1 | Celá aplikace v telefonu v reálném čase | ✅ |
| 3.7.2 | Oba časy v telefonu: pro hry, které máte teď, i se všemi balíčky zdarma | ✅ |
| 3.7.3 | Přihlášení ke Steamu telefonem zase funguje, s varováním dřív, než skončí | ✅ |
| 3.7.4 | Nová úvodní stránka na GitHubu, čitelná na jeden pohled | ✅ |
| 3.7.5 | Úroveň na Steamu a sběratelské karty zase najdou vaše odznaky | ✅ |
| 3.7.6 | Každý seznam vyplní okno, ať je jakkoli velké | ✅ |
| 3.7.7 | Celá obrazovka má viditelnou cestu ven a druhé spuštění neotevře druhý program | ✅ |
| 3.7.8 | Nový banner: nekonečný uzel z ocelového drátu | ✅ |
| 3.7.9 | Odznaky na úvodní stránce jsou zase srovnané | ✅ |
| 3.8.0 | Banner se teď hýbe | ✅ |
| 3.8.1 | Nářečí se stěhují z úvodní stránky do wiki | ✅ |
| 3.8.2 | Nový jazyk: španělština (Latinská Amerika) | ✅ |
| 3.8.3 | Jeden odmítnutý balíček už nezdržuje všechny ostatní balíčky zdarma | ✅ |
| 3.8.4 | Sami určíte, kolik náhodných balíčků se zkusí po odmítnutí | ✅ |
| 3.8.5 | Dvanáct drobností ze starého okna je zpátky | ✅ |
| 3.8.6 | Nový jazyk: portugalština (Portugalsko) | ✅ |
| 3.8.7 | Nový jazyk: malajština | ✅ |
| 3.8.8 | Nový jazyk: čeština | ✅ |
| 3.8.9 | Nový jazyk: maďarština | ✅ |
| 3.9.0 | Nový jazyk: rumunština | ✅ |
| 3.9.1 | Nový jazyk: švédština | ✅ |
| 3.9.2 | Nový jazyk: řečtina | ✅ |
| 3.9.3 | Nový jazyk: bulharština | ✅ |
| 3.9.4 | Okno zůstává na dosah, i když se monitory vypnou a zapnou | ✅ |
| 3.9.5 | Nový jazyk: dánština | ✅ |
| 3.9.6 | Nový jazyk: finština | ✅ |
| 3.9.7 | Nový jazyk: norština (bokmål) | ✅ |
| 3.9.8 | Koupit chybějící karty: počítač načte ceny všech sad | ✅ |
| 3.9.9 | Na iPhonu už jen jedna živá aktivita na každé PC | ✅ |
| 4.0.0 | Živý uzel na přehledu a nová ikona aplikace | ✅ |
| 4.0.1 | Koupit chybějící karty: dokončit rozdělané sady a vidět, co to udělá s úrovní na Steamu | ✅ |
| 4.0.2 | Mobilní aplikace hlásí nové verze | ✅ |
| 4.0.3 | Otočením telefonu se už nic neztratí | ✅ |
| 4.0.4 | 404: novinky nenalezeny | ✅ |
| 4.0.5 | Program už nezamrzá | ✅ |
| 4.0.6 | Dema zůstávají venku a mají vlastní zaškrtávátko | ✅ |
| 4.0.7 | Steam Ladder: přepínač pro podporovatele a celý žebříček | ✅ |
| 4.0.8 | Nový jazyk: chorvatština | ✅ |
| 4.0.9 | Nový jazyk: slovenština | ✅ |
| 4.1.0 | Nový jazyk: litevština | ✅ |
| 4.1.1 | Nový jazyk: slovinština | ✅ |
| 4.1.2 | Nový jazyk: lotyština | ✅ |
| 4.1.3 | Nový jazyk: estonština | ✅ |
| 4.1.4 | Nový jazyk: irština | ✅ |
