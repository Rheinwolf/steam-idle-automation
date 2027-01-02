# Plán vývoja

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · **Slovenčina** · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Späť na hlavnú stránku](README.md)

Každá verzia s tým, čo priniesla. Podrobnosti sú v [zozname zmien](CHANGELOG.md).

| Verzia | Obsah | Stav |
|---|---|---|
| 0.0.1 | Prvý commit: repozitár so svojím README | ✅ |
| 0.0.2 | Kostra projektu, licencia, dokumentácia, preklady | ✅ |
| 0.0.3 | Oprava: proces vydávania pre repozitár SHA-256 | ✅ |
| 0.0.4 | Pracovný proces na pozadí (`steam_api64.dll` cez `ctypes`, viac verzií SDK, voliteľné achievementy) | ✅ |
| 0.0.5 | Rozhranie Tkinter, načítanie knižnice, filtre, fronta, súbor s postupom, `start.bat` | ✅ |
| 0.0.6 | Moderné tmavé rozhranie so živým prehľadom: bežiace hry, zostávajúci čas, pruhy postupu | ✅ |
| 0.0.7 | Cieľový herný čas: každá hra beží len tesne za cieľ, najkratšie ako prvé | ✅ |
| 0.0.8 | Režim „Len achievementy“: odomykanie achievementov bez idlovania herného času | ✅ |
| 0.0.9 | Celá knižnica: bezplatné licencie, nainštalované aplikácie a nástroje, vlastné AppID, filtre, postup celej knižnice | ✅ |
| 0.1.0 | Úplná miestna knižnica Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatická `steam_api64.dll`, `.exe` ako Portable aj inštalátor | ✅ |
| 0.1.1 | Oprava: skúšobný beh vydania pre Windows v GitHub Actions | ✅ |
| 0.1.2 | Oprava: achievementy s DLL zo Steam SDK 1.35–1.49 (cez ISteamClient) | ✅ |
| 0.1.3 | Tempo achievementov (najviac na hru + odstup v sekundách) a voliteľný spoločný priečinok s údajmi (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Úplný prehľad achievementov (`unlocked / total`, pruhy postupu, otvorené a hotové hry, živé aktualizácie) | ✅ |
| 0.1.5 | Tlačidlo Spustiť, ktoré pozná súčasný režim, a náhľad tempa achievementov | ✅ |
| 0.1.6 | Samostatný počet hier pre achievementy (`Games at once`, predvolene 1), nezávislý od herného času | ✅ |
| 0.1.7 | Voliteľný kľúč API (okamžitý miestny režim klienta Steam + porovnanie výhod a nevýhod, hybridný režim s API zostáva) | ✅ |
| 0.1.8 | Automatické upratanie zvyškov Steamu (prázdna vyrovnávacia pamäť shaderov a osirelé záznamy v registroch po odinštalovaných hrách), tip v rozhraní a reštart Steamu jedným kliknutím | ✅ |
| 0.1.9 | **🎁 Bezplatné balíky a automatická reťaz:** podrobné hľadanie a filtre bezplatných balíkov (VŠETKO / bez diem / achievementy / import zo SteamDB) → vyzdvihnutie (50/h v slučke na pozadí) → načítanie → achievementy → herný čas | ✅ |
| 0.2.0 | **🎁 Živý prehľad bezplatných balíkov a radenie podľa počtu achievementov:** farebná živá tabuľka so 6 stĺpcami, poradie `🏆 Most Achievements first`, oprava relácie cez CookieJar, `✔ Test session` a spoľahlivé rozpoznanie čakania pri 50/h | ✅ |
| 0.2.1 | **🎁 Bezplatné balíky v prehľade, upratané nastavenia a automatické skúšanie čakania:** úsporné zobrazenie bezplatných balíkov v prehľade (`⏱` / `🏆` / `🎁`), nastavenia relácie a reťaze presunuté do Nastavení, nastaviteľný automatický test čakania po 60 s a nový štart od začiatku bez strát | ✅ |
| 0.2.2 | **Spoločných 32 miest, nezávislé spúšťanie a zastavovanie, `0 = off` / nekonečný režim a živý prúd VŠETKÝCH bezplatných balíkov + vyrovnávacia pamäť:** nezávislý beh herného času, achievementov a bezplatných balíkov s varovaním pri `32/32`, staré zaškrtávacie políčko achievementov v časti Extra odstránené, prúd v reálnom čase a vyrovnávacia pamäť `free_cache.json` na disku pre VŠETKY bezplatné balíky bez stropu dávky `x/50` | ✅ |
| 0.2.3 | **Učiaci sa odhad času vo všetkých 3 režimoch (`eta_stats.json`):** trvanie a dátum s časom dokončenia pre herný čas, achievementy a bezplatné balíky (učenie rytmu cez viac dní, chránené pred nárazmi, časom čoraz presnejšie) + živý odhad prehľadávania | ✅ |
| 0.2.4 | **Virtualizované tabuľky celého katalógu (`VirtualTable`, 60 FPS pri 66 000+ riadkoch):** limit 450 riadkov zmizol, takže sa dá prerolovať každý načítaný bezplatný balík, so stĺpcom poradia `#` a živým ukazovateľom rozsahu (`Rows 1–18 of 66,122`), k tomu virtualizované tabuľky herného času a achievementov a uložené vyhľadávanie v `packageinfo.vdf` | ✅ |
| 0.2.5 | **Automatické obnovovanie (pri spustení a za behu) + pohotovosť / strážny režim:** knižnicu obnoví vždy pri spustení, pravidelne za behu (nastaviteľné, predvolene 3 min) a automaticky, keď bezplatné balíky vyzdvihnú nové hry – hotový herný čas a achievementy zostávajú v **⏸ Pohotovosti** a čakajú na nové hry, kým ich ručne nezastavíte | ✅ |
| 0.2.6 | **Odolné prehľadávanie bezplatných balíkov na 100 %:** trpezlivé automatické pokračovanie po `HTTP 429` so živým odpočtom a prispôsobeným tempom, automatické opakovanie pri `5xx` / vypršaní času / `IncompleteRead` a prázdnych stránkach uprostred katalógu, takže prehľadávanie 10 000 až 66 000+ položiek dobehne až na 100 % a neskončí skôr | ✅ |
| 0.2.7 | **Zvýraznenie riadka + odkazy na Steam dvojklikom, oprava UTF-8 pracovného procesu a predvídateľné prehľadávanie na 100 %:** kliknutím sa zvýrazní celý riadok cez všetky stĺpce a dvojklikom (`Enter`) sa otvorí jeho stránka v obchode Steam; opravený pád pracovného procesu v `cp1252` pri názvoch achievementov v Unicode; predvídateľné prehľadávanie katalógu podľa `Released_DESC` (bez ~30 % duplicít pri radení podľa relevantnosti) + varovanie o nočnom vypršaní relácie, ktoré nič neblokuje | ✅ |
| 0.2.8 | **Zabudované prihlásenie do Steamu v miniprehliadači a automatické obnovenie relácie každých 24 h (`steam_login.py`):** okno bez líšt jedným kliknutím na `🌐 Steam Login` (Edge/Chrome/Brave) samo zachytí a overí `sessionid` + `steamLoginSecure` bez nástrojov F12 a pri zapnutom „Zapamätať si ma“ potichu na pozadí obnovuje súbory cookie každých 24 h | ✅ |
| 0.2.9 | **Oprava opätovného spustenia Edge v miniprehliadači vo Windows 11:** opravuje predčasné zrušenie spôsobené spúšťačom kompatibilnej vrstvy Edge (`--edge-skip-compat-layer-relaunch`), cez CDP sleduje, či prehliadač žije, čisto ho zatvára cez `Browser.close` bez osirelých procesov a presmeruje na úvod obchodu Steam namiesto `/account/licenses/` | ✅ |
| 0.3.0 | **Nastaviteľný priebežný ladiaci protokol (`debug_log.py`):** 3 úrovne protokolu v súbore (**Vypnuté** / **Len dôležité** / **Všetko** s úplným záznamom vrátane `worker --debug` a háčikov pre HTTP/CDP/miesta/pády), všetko pribúda do jedného priebežného `steam_idle.log` s prázdnymi riadkami pri reštarte, tajné údaje sa začierňujú samy a karta **📜 Protokol** má rýchly panel | ✅ |
| 0.3.1 | **Automatické preskočenie po 3 pokusoch, bezpečné pri čakaní, a klikateľné podrobnosti o preskočených:** jednotlivé balíky, ktoré sa nedajú vyzdvihnúť alebo sú regionálne zamknuté, sa po 3 potvrdených odmietnutiach mimo čakania preskočia samy (pokusy o čakanie sa striedajú, aby nič neuviazlo), presný dôvod sa uloží do `claimed_free.json` a **`X skipped ↗`** v časti **Pridané** sa dá rozkliknúť, s filtrom kategórií, hľadaním, odkazom na obchod Steam a **↻ Skúsiť znova** | ✅ |
| 0.3.2 | **Vždy viditeľné, väčšie a kontrastné posuvníky:** jazdec má najmenej 10 % výšky (`virtual_table.py`), takže sa pri zoznamoch s 25 000 až 100 000+ riadkami nikdy nescvrkne na 1 px, všetky posuvníky dostali stály, asi 19 px široký oceľovo modrý štýl Steamu s ryhami, umiestňujú sa ako prvé, aby sa nikdy neorezali, a nahrádzajú samoskrývací systémový posuvník na karte protokolu | ✅ |
| 0.3.3 | **Ponuka pravého tlačidla na ručné preskočenie bezplatných balíkov:** kliknite pravým na ktorýkoľvek riadok a balík preskočte (alebo to vráťte), otvorte jeho stránku na Steame alebo skopírujte jeho AppID/SubID – platí to hneď, aj počas čakania, a objaví sa to ako **👤 Ručne preskočené** v klikateľnom okne **`X skipped ↗`** | ✅ |
| 0.3.4 | **Náhodná skúška z celého katalógu proti zhlukom 3+ zablokovaných:** skôr než sa po 3 `HTTP 500` za sebou vyhlási čakanie, vyskúšajú sa až 2 čerstvé náhodné balíky z celého katalógu – čisto to rozbije uviaznutie aj pri 10+ regionálne zamknutých hrách za sebou na začiatku (a náhodné sú aj skúšky čakania) | ✅ |
| 0.3.5 | **Upratanie po nevydarených náhodných skúškach a jasnejšie farby tabuľky:** nevydarené náhodné skúšky a skúšky čakania sa hneď vrátia na `"waiting"` na svoje pôvodné miesto (žiadne zaseknuté zelené riadky) a rozhranie sa aktualizuje bez súbehov; teplá jantárová pre prebiehajúce žiadosti, zelená výhradne pre pridané balíky | ✅ |
| 0.3.6 | **Nastaviteľné poradie odomykania a prehľadu achievementov (7 režimov + živé premiešanie):** výber poradia na karte **🏆 achievementy** a v Nastaveniach (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`), fronta sa preradí za behu | ✅ |
| 0.3.7 | **Tabuľka achievementov presne ako fronta a znovuzaradenie pravým tlačidlom:** už skontrolované tituly s achievementmi chránenými serverom sú prehľadne ako `✔ checked (protected)` pod skutočne otvorenými hrami (nič neskáče pri spustení ani zastavení), s **↻ Znova preveriť achievementy** pod pravým tlačidlom | ✅ |
| 0.3.8 | **Stabilné vydanie pre viac systémov (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 a ARM64):** plné Steamworks pre macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 a `libsteam_api.so` ELF64), priečinky Steamu (vrátane Flatpaku a Snapu), doladené rozhranie pre macOS/Linux, balenie `.dmg` / `.tar.gz` / `.deb` a zostavovanie aj vydávanie na 4 systémoch | ✅ |
| 0.3.9 | **Tmavý záhlavný pruh Windows aj bez zamerania, čisté výberové ponuky a spustenie či vyzdvihnutie jednej položky pravým tlačidlom:** natívny tmavý pruh DWM vo Windows 10/11, ktorý zostane tmavý aj v neaktívnom okne, žiadne zaseknuté modré zvýraznenie textu vo výberoch a spustenie či vyzdvihnutie jednotlivej hry alebo balíka pravým tlačidlom vo všetkých 3 režimoch (**⏱ Herný čas**, **🏆 achievementy**, **🎁 Bezplatné balíky**) | ✅ |
| 0.4.0 | Bezplatné balíky posielajú nové hry naživo do herného času a achievementov | ✅ |
| 0.4.1 | Oprava: zatvorenie maximalizovaného okna už neklikne do okna za ním | ✅ |
| 0.4.2 | Nové vydanie: natívna aplikácia pre PC vo Flutteri/Darte | ✅ |
| 0.4.3 | Vydanie Flutter: všetky funkcie aplikácie v Pythone, k tomu regresné testy | ✅ |
| 0.4.4 | Vydanie Flutter: všetky nastavenia, uložené obaly, úplný ladiaci protokol a inštalátor pre Windows | ✅ |
| 0.4.5 | Bezplatné balíky: živá štatistika, nastavenia prehľadávania na mieste, 8 spôsobov radenia | ✅ |
| 0.4.6 | Opravený zoznam bezplatných balíkov: achievementy, radenie, dôvody pauzy, názvy, AppID a výber | ✅ |
| 0.4.7 | Flutter: nastavenia, ktoré sa len ukladali, teraz naozaj fungujú, bezpečnostné otázky, „Ukázať zoznam“ a „Otestovať reláciu“ | ✅ |
| 0.4.8 | Flutter: ponuky pravého tlačidla, úplný zoznam preskočených, vysvetlenia, vlastný priečinok s údajmi, poradie prehľadávania obchodu | ✅ |
| 0.4.9 | Aplikácia Flutter po anglicky a nemecky s prepínačom jazyka | ✅ |
| 0.5.0 | Aplikácia v Pythone: poradie zoznamu bezplatných balíkov, karty stavu a klikateľné dlaždice | ✅ |
| 0.5.1 | Hry, ktoré Steam odmietne, sa pri behu achievementov preskočia | ✅ |
| 0.5.2 | Samostatné inštalátory pre Python a Flutter, správne označenia verzií | ✅ |
| 0.5.3 | Z Python/Tkinter a Flutter/Dart sú dva samostatné programy | ✅ |
| 0.5.4 | Celá knižnica sa opäť nájde (nová rozdelená vyrovnávacia pamäť appinfo v Steame) | ✅ |
| 0.5.5 | Poradie herného času (najprv najmenej zostávajúceho) a spoľahlivé zastavenie v cieli | ✅ |
| 0.5.6 | Jeden zoznam v poradí spustenia, karty achievementov, Flutter Portable ako jediné EXE | ✅ |
| 0.5.7 | 📱 Ovládanie z telefónu pre oba programy | ✅ |
| 0.5.8 | Spoločný Setup pre oba programy; každý Setup je zároveň aktualizátor | ✅ |
| 0.5.9 | Vyhľadávacie pole v každom stĺpci tabuľky | ✅ |
| 0.6.0 | Skutočný limit bezplatných licencií Steamu, oprava HTTP 403, všetkých 84 kódov výsledku | ✅ |
| 0.6.1 | Prenosné verzie pre Linux (AppImage) a macOS (ZIP) | ✅ |
| 0.6.2 | Vlastnené hry z účtu Steam, kontrola pred vyzdvihnutím, filtre ignorovaných a zoznamu želaní | ✅ |
| 0.6.3 | Chránené achievementy sa preskakujú, ochrana vrátenia peňazí | ✅ |
| 0.6.4 | Súbory cookie prihlásenia do Steamu uložené v Správcovi poverení Windows | ✅ |
| 0.6.5 | 📱 Aplikácia do telefónu pre Android a iPhone | ✅ |
| 0.6.6 | Bezplatné balíky: len darované hry, demá naozaj vypnuté | ✅ |
| 0.6.7 | Zobrazenie achievementov pri každej hre: odomknúť alebo zamknúť jednotlivé achievementy | ✅ |
| 0.6.8 | Prirodzené odomykanie achievementov: najbežnejšie prvé, náhodné pauzy | ✅ |
| 0.6.9 | Strážny režim: časovo obmedzené darované hry vyzdvihne automaticky | ✅ |
| 0.7.0 | Upratať bezplatné licencie | ✅ |
| 0.7.1 | Zbieranie zberateľských kariet | ✅ |
| 0.7.2 | Idlovanie sa pozastaví, kým hráte sami | ✅ |
| 0.7.3 | Používa vlastnú steamclient64.dll od Steamu | ✅ |
| 0.7.4 | Uplatnenie mnohých kľúčov Steam naraz | ✅ |
| 0.7.5 | Zoznam želaní a alarm zliav | ✅ |
| 0.7.6 | Miesto na disku a inštalácie | ✅ |
| 0.7.7 | Šifrované ovládanie z telefónu (TLS s pripnutým certifikátom) | ✅ |
| 0.7.8 | Správca uložených hier | ✅ |
| 0.7.9 | Bežiace hry už neukazujú súčasný beh dvakrát | ✅ |
| 0.8.0 | Voliteľné upratanie knižnice, múdrejšie čistenie bezplatných licencií | ✅ |
| 0.8.1 | Múdrejší viacstupňový odhad zostávajúceho času, ktorý sa učí váš rytmus | ✅ |
| 0.8.2 | Certifikáty z overených knižníc (žiadna vlastná kryptografia) | ✅ |
| 0.8.3 | Cieľ idlovania „cena za hodinu“ | ✅ |
| 0.8.4 | Overené aktualizácie, bezpečnejšie ovládanie z telefónu, prejdená kontrola kódu | ✅ |
| 0.8.5 | Panel štatistík s hodnotou účtu | ✅ |
| 0.8.6 | Štandardy komunity, šablóny a wiki v 17 jazykoch | ✅ |
| 0.8.7 | Úplná wiki: 12 stránok v 17 jazykoch | ✅ |
| 0.8.8 | Wiki zatiaľ stiahnutá späť | ✅ |
| 0.8.9 | Bezplatné balíky po výpadku internetu pokračujú | ✅ |
| 0.9.0 | Úplná wiki: 12 stránok v 17 jazykoch | ✅ |
| 0.9.1 | Automatické spustenie s PC, pokračovanie po reštarte, alarm v telefóne pri výpadku | ✅ |
| 0.9.2 | DLC a mody bez základnej hry sa rozpoznajú | ✅ |
| 0.9.3 | Najprv bezplatné základné hry, platené hry sa preskočia, „Skúsiť preskočené znova“ opravené | ✅ |
| 0.9.4 | Skúsiť chránené achievementy znova, okno na načítanie bezplatných balíkov | ✅ |
| 0.9.5 | Vyrovnávacia pamäť bezplatných balíkov uložená čitateľne (jeden záznam na riadok) | ✅ |
| 0.9.6 | Skúsiť chránené achievementy znova z ponuky na vlastnej karte | ✅ |
| 0.9.7 | Poctivé počítadlá pri hľadaní, dialógy sa otvárajú nad oknom aplikácie | ✅ |
| 0.9.8 | Jasný dôvod pri každej stránke obchodu bez bezplatnej licencie | ✅ |
| 0.9.9 | Setup najprv zatvorí bežiaci program, ponechá odkaz na ploche, vzhľad Design Alpha | ✅ |
| 1.0.0 | Rozpoznaný predbežný prístup, o limite aktivácií rozhoduje Steam | ✅ |
| 1.0.1 | Setup Design Alpha ukazuje živý zoznam kopírovaných súborov | ✅ |
| 1.0.2 | Ukladanie odolné proti pádu v oboch aplikáciách, brána pred vydaním | ✅ |
| 1.0.3 | Balíky sa vyzdvihujú v poradí, aké ukazuje zoznam | ✅ |
| 1.0.4 | Každé vydanie zostaví presne ten commit, ktorý ho spustil | ✅ |
| 1.0.5 | Žiadne falošné „relácia vypršala“ pri limite Steamu | ✅ |
| 1.0.6 | Stránka nastavení na širokých obrazovkách až v troch stĺpcoch | ✅ |
| 1.0.7 | Celkový zostávajúci čas pre všetky tri režimy | ✅ |
| 1.0.8 | Kombinovaný cieľ, zmena cieľa priamo za behu | ✅ |
| 1.0.9 | Počítanie achievementov ako v profile Steam (prepínateľné) | ✅ |
| 1.1.0 | 🤖 Asistenti AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … vedia program čítať a (voliteľne) ovládať | ✅ |
| 1.1.1 | „Pripojiť Claude Desktop“ nájde nový priečinok s údajmi Claude | ✅ |
| 1.1.2 | Beží ďalej vedľa hodín (ikona v paneli s prehľadom), pamätá si okno | ✅ |
| 1.1.3 | Kontrola profilu Steam vysvetlená v nastaveniach a dá sa začať odznova; číslo z profilu opravené | ✅ |
| 1.1.4 | Plán vývoja je opäť úplný, z každého vydania je nasadenie na GitHube | ✅ |
| 1.1.5 | .exe pre Windows s vlastným zavádzačom a podrobnosťami súboru (vydavateľ Rheinwolf), menej falošných poplachov Defendera | ✅ |
| 1.1.6 | Každé vydanie dostane aj svoj balík; staré vydania zaznamenané ako nasadenia | ✅ |
| 1.1.7 | Každý súbor JSON čitateľný a zoradený A–Z / 0–∞, nové záznamy sa zaradia na miesto | ✅ |
| 1.1.8 | Natívne súbory Windows ARM64 pre oba programy (pracovný proces Steamu zostáva x64) | ✅ |
| 1.1.9 | Celý katalóg Steamu vo vyrovnávacej pamäti (aktualizovať / vytvoriť nanovo) a vlastný priečinok pre ňu | ✅ |
| 1.2.0 | Katalóg eviduje každú aplikáciu (demá, DLC, mody …) s údajmi z obchodu a má okno štatistík | ✅ |
| 1.2.1 | Jeden spoločný zoznam zmien: spoločné zmeny zapísané raz | ✅ |
| 1.2.2 | Párovanie telefónu šifrované cez Windows, jednorazové kódy, PC sa znova nájde, vlastné heslo TOTP, úvodná obrazovka aplikácie | ✅ |
| 1.2.3 | Oprava Flutteru: šifrovanie starých nastavení už neblokuje config.json | ✅ |
| 1.2.4 | Jeden animovaný Setup pre Windows pre oba programy (x64/ARM64), jednotlivé súbory v jednom ZIPe | ✅ |
| 1.2.5 | Aktualizácia za pár sekúnd bez inštalátora: načítanie na pozadí, jedno kliknutie, bežiace hry pokračujú | ✅ |
| 1.2.6 | Program Flutter na Linuxe a macOS, po jednom Setupe pre Linux (.run) a macOS (.dmg) | ✅ |
| 1.2.7 | Prihlásenie do Steamu prežije aktualizácie, zatvorenie prihlasovacieho okna už nezasekne tlačidlo | ✅ |
| 1.2.8 | Kontrola profilu Steam opäť prejde celý katalóg (najprv počty, 429 ju spomalí) | ✅ |
| 1.2.9 | Vlastná steamclient64.dll od Steamu je všade predvolená (DLL z hry = ladiaca možnosť) | ✅ |
| 1.3.0 | Každé nasadenie nesie názov svojej verzie, už žiadne medzery | ✅ |
| 1.3.1 | Všetky vyrovnávacie pamäte v jednom súbore SQLite (steam_cache.db), ich správa v nastaveniach | ✅ |
| 1.3.2 | Úplné vydanie 1.3.1 pre Windows (testy Flutteru aj vo Windows) | ✅ |
| 1.3.3 | V oboch programoch vždy najnovšie SQLite, verzia sa ukazuje v správe vyrovnávacej pamäte | ✅ |
| 1.3.4 | Správa vyrovnávacej pamäte naživo a správne, pamäť bezplatných balíkov so všetkými druhmi | ✅ |
| 1.3.5 | Skúšobný Setup pre Windows ku každému pull requestu (vyskúšať pred vydaním) | ✅ |
| 1.3.6 | Šifrovanie všetkých tajných údajov cez AES-256 v každom systéme + prenosový balík (Argon2id) | ✅ |
| 1.3.7 | Editor štatistík a achievementov (úprava hodnôt ako SAM/SGI, zálohy, 20 možností) | ✅ |
| 1.3.8 | Časové plány idlovania: kedy smie ktorá funkcia bežať (pravidlá, zvlášť pre každú funkciu, rozsah dátumov) | ✅ |
| 1.3.9 | Miesta uložených hier aj mimo Steam Cloudu z databázy Ludusavi | ✅ |
| 1.4.0 | Rozhranie v Pythone v 17 jazykoch, riadi sa jazykom systému | ✅ |
| 1.4.1 | Editor uložených hier (JSON/INI/XML/plist/SQLite/registre/hex, záloha pred každou zmenou, 22 možností) | ✅ |
| 1.4.2 | Natívna aplikácia pre iPhone s Liquid Glass (iOS 26), nové ikony, 26 možností vzhľadu | ✅ |
| 1.4.3 | Rozhranie Flutter v 17 jazykoch, riadi sa jazykom systému | ✅ |
| 1.4.4 | Oprava: okno v Pythone zamrzlo pri „Vyhľadať aktualizácie“ | ✅ |
| 1.4.5 | Oprava: bezplatné balíky už neuvádzajú nevydané hry („Už čoskoro“) | ✅ |
| 1.4.6 | Vyrovnávacia pamäť a katalóg Steamu na jednom mieste, kontrola profilu už nezačína znova od knižnice | ✅ |
| 1.4.7 | Vlastná karta Uložené hry: prehľadať celú knižnicu, upraviť, zálohovať alebo otvoriť jedným kliknutím; pravé tlačidlo → Upraviť uloženú hru | ✅ |
| 1.4.8 | Oprava: koliesko myši posúvalo aj okno za dialógom | ✅ |
| 1.4.9 | Karta hľadania v obchode: celý katalóg Steamu, filtre, predvoľby, skrytie vlastnených hier | ✅ |
| 1.5.0 | Okno aktualizácie ukazuje spoločné zmeny; aktualizácia jedným kliknutím aj pri inštalácii pre všetkých používateľov | ✅ |
| 1.5.1 | Bezplatné balíky: jemný filter podľa hodnotenia, značiek a jazyka, herné testy, pauza počas hrania | ✅ |
| 1.5.2 | Idlovanie sa pozastaví, kým hráte na inom zariadení (napr. Steam Deck) | ✅ |
| 1.5.3 | Kolekcie sa plnia samy podľa pravidiel (demá, 100 %, žáner, značky, hodnotenie …), s náhľadom a zálohou | ✅ |
| 1.5.4 | Tempo odomykania ako pri hraní: poradie a pauzy podľa celosvetových podielov alebo verejného profilu priateľa | ✅ |
| 1.5.5 | Príkazový riadok a režim servera bez okna, k tomu obraz Docker so Steamom | ✅ |
| 1.5.6 | Asistenti AI aj v programe Flutter; skutočný plugin Claude v každom vydaní; okno pripojenia s kontrolkami | ✅ |
| 1.5.7 | Uložené hry zrozumiteľnými slovami, ponuka cheatov pre 20 hier, mody z ich vlastného repozitára na GitHube (len offline hry) | ✅ |
| 1.5.8 | Nové okno v Pythone (Qt) s dizajnmi, bežiacim svetlom a plynulým rolovaním; klasické okno zostáva k dispozícii | ✅ |
| 1.5.9 | Prepínanie medzi vlastnými účtami Steam bez hesla; každý účet s vlastnými zoznamami a nastaveniami | ✅ |
| 1.6.0 | Jeden animovaný Setup pre Linux: oba programy, x86_64 aj ARM64 v jedinom súbore | ✅ |
| 1.6.1 | Zberateľské karty, inventár a komunitný trh v jednom okne: ceny, hodnoty v drahokamoch, chýbajúce karty, predaj až po vašom áno | ✅ |
| 1.6.2 | Pomocník pri udalostiach Steam: čo výpredaj rozdáva zadarmo, čo je ešte otvorené, termíny a pripomienky; fronta objavov na požiadanie | ✅ |
| 1.6.3 | Správa snímok obrazovky (zálohovať, obnoviť, exportovať, pridať) a súborov z Workshopu vrátane zvyškov odinštalovaných hier | ✅ |
| 1.6.4 | Cieľ idlovania „tak dlho, ako ľudia potrebujú na dohranie hry“ (IGDB alebo vlastné časy) so stĺpcom v knižnici | ✅ |
| 1.6.5 | Najrýchlejších 100 % vo vašej knižnici, hľadanie návodov ku každému achievementu, graf vašich odomknutí v čase | ✅ |
| 1.6.6 | Využiť voľné miesta achievementov na herný čas | ✅ |
| 1.6.7 | Program Flutter: použiteľný hneď po aktualizácii, bežiace hry zostávajú viditeľné, okno sa otvorí na správnom monitore | ✅ |
| 1.6.8 | Chýbajúce obrázky hier doplnené zo Steamu a SteamGridDB, obrázky aj v zozname knižnice v Pythone | ✅ |
| 1.6.9 | Rodina Steam: požičané hry s ich majiteľom a opatrné pravidlá pre ich idlovanie | ✅ |
| 1.7.0 | Všetky nové funkcie otestované spolu: opravené spoločné miesta, malé okná a zabudnuté nemecké texty | ✅ |
| 1.7.1 | Okno aktualizácie s celým zoznamom zmien vo vašom jazyku; nedokončené vydania sa preskakujú | ✅ |
| 1.7.2 | Nové okno: plynulé rolovanie, filtre bez čakania, obrázky načítané vopred; hry bežia ďalej aj pri zmene okna | ✅ |
| 1.7.3 | Setup aktualizuje, kým hry bežia | ✅ |
| 1.7.4 | Obrázky celého obchodu Steam vopred, ak chcete: najprv sa zmeria veľkosť, dá sa pozastaviť a pokračovať | ✅ |
| 1.7.5 | Hry bez licencie sa počítajú ako skontrolované, namiesto toho, aby zostali navždy otvorené | ✅ |
| 1.7.6 | Čísla riadkov úplne vľavo v každom zozname hier, len ako orientácia pri rolovaní | ✅ |
| 1.7.7 | Automatické aktualizácie: vypnuté, len načítať alebo inštalovať samo, s vlastnými časmi hľadania a bez otázky Windows | ✅ |
| 1.7.8 | Obrázky z obchodu sa po presune obrázkového servera Steamu opäť načítajú a chyby uvádzajú skutočný dôvod | ✅ |
| 1.7.9 | Nové okno je upratané a úsporné: vlastné položky ponuky, vycentrované nastavenia, priblíženie zoznamov aj okna | ✅ |
| 1.8.0 | Automatické aktualizácie už nečakajú na bezplatné balíky, tie potom pokračujú tam, kde boli | ✅ |
| 1.8.1 | Bezplatné balíky po aktualizácii pokračujú, aj keď prihlásenie do Steamu nie je uložené | ✅ |
| 1.8.2 | Herný čas sa počíta raz: správne hodiny po aktualizácii, zastavení aj pauze | ✅ |
| 1.8.3 | Všetky priečinky v jednom prehľade: každý presuniete na vlastné miesto, bezpečne skopírovaný a porovnaný | ✅ |
| 1.8.4 | Nové bezplatné balíky prichádzajú naživo zo zoznamu zmien Steamu a idú na začiatok fronty | ✅ |
| 1.8.5 | Aktualizácie sa dajú ohlasovať cez push namiesto hľadania; pevný čas hľadania zmizol | ✅ |
| 1.8.6 | Po aktualizácii sa okno vráti maximalizované a na svojom monitore, aj keď bolo minimalizované | ✅ |
| 1.8.7 | Ikona vedľa hodín je tam, kým program beží | ✅ |
| 1.8.8 | Push správy do telefónu, aj keď je aplikácia zatvorená, a alarm, keď sa PC odmlčí | ✅ |
| 1.8.9 | Trh s kartami: najvyššia nákupná objednávka, nové ceny vlastných ponúk, výroba a otváranie balíčkov kariet, opravené prihlásenie do komunity | ✅ |
| 1.9.0 | Čas prejdenia, Steam Deck a ProtonDB v hľadaní v obchode aj v pravidlách kolekcií, šablóny „Zvládnuté“ a „Opustené“ | ✅ |
| 1.9.1 | Odznaky ukazujú, ktoré chýbajúce karty má bot SteamCardExchange na sklade, s odkazom (žiadne ponuky na výmenu sa neposielajú) | ✅ |
| 1.9.2 | Steam Deck: plugin pre Decky ukazuje stav idlovania v hernom režime a spúšťa alebo zastavuje PC | ✅ |
| 1.9.3 | Inventár ako hlavná stránka: filtrovať, chrániť a predávať všetko, čo nikdy nepoužívate | ✅ |
| 1.9.4 | Nástražný drôt: aplikácia si sama všimne, keď Steam nepridáva herný čas alebo ukazuje iné hodiny | ✅ |
| 1.9.5 | Lovec rebríčkov na stránke štatistík: celkový herný čas, živý odpočet k ďalšiemu cieľu, vlastný titul | ✅ |
| 1.9.6 | Každé ráno správa v telefóne: hodiny, nové bezplatné hry, achievementy a chyby od včera | ✅ |
| 1.9.7 | Jedno tlačidlo zastaví všetko, druhé program aj úplne zatvorí | ✅ |
| 1.9.8 | Ohliadnutie za rokom: osobný spis vášho PC s hodinami, zmenami a pracovným posudkom, len zo zaznamenaných údajov | ✅ |
| 1.9.9 | Upozornenie, keď sami spustíte 33. hru; idlujúca hra môže uvoľniť miesto | ✅ |
| 2.0.0 | Prihlásenie do Steamu sa včas obnoví samo; ak predsa vyprší, čakajú len bezplatné balíky | ✅ |
| 2.0.1 | Lovec rebríčkov aj v klasickom okne, všade jeden celkový herný čas, limit Steamu vysvetlený vo vašom jazyku | ✅ |
| 2.0.2 | Oveľa menej pamäte: katalóg Steamu leží v RAM len raz, alebo ak chcete, len jeho aktívna časť | ✅ |
| 2.0.3 | Prihlásenie do Steamu z telefónu: jedno ťuknutie otvorí aplikáciu Steam a bezplatné balíky pokračujú | ✅ |
| 2.0.4 | Rýchlejší štart programu v Pythone: najprv okno, prehľad a bežiace hry, zvyšok postupne | ✅ |
| 2.0.5 | Aplikácia pre iPhone: každá karta a každá hra otvorí stránku, dizajn iOS 27, živá aktivita, widgety, Siri; rovnaké stránky v Androide | ✅ |
| 2.0.6 | Aplikácia pre iPhone sa teraz volá *Idle Remote*, demo bez PC, pripravená na TestFlight a AltStore PAL | ✅ |
| 2.0.7 | Plynulé nové okno programu v Pythone: dizajny, stránky a zoznamy reagujú hneď, bežiace hry sú zelené | ✅ |
| 2.0.8 | Playlisty až s 32 obľúbenými hrami, ktoré bežia, kým ich nezastavíte, a režim len pre platené hry | ✅ |
| 2.0.9 | Osvetlenie PC (RGB): klávesnica, myš a ventilátory ukazujú bežiace svetlo okna | ✅ |
| 2.1.0 | Zoznam herného času s kartami Všetko, Otvorené, Hotové a Preskočené, vždy naživo | ✅ |
| 2.1.1 | Hľadanie lacných balíkov hier v obchode s cenou za novú hru a označené hry idú do košíka Steamu spolu | ✅ |
| 2.1.2 | Steam Ladder v lovcovi rebríčkov: vaše miesto vo svete, v regióne a v krajine a koho predbehnete ako ďalšieho | ✅ |
| 2.1.3 | Presúvanie priečinkov: pruh beží celý čas; okná sa otvárajú tam, kde je program; celý zoznam zmien uložený offline | ✅ |
| 2.1.4 | Jeden sklad obrázkov pre všetky okná; zoznam hier, zoznam želaní, inventár a ceny sú po štarte hneď k dispozícii; všetky vyrovnávacie pamäte v jednej tabuľke | ✅ |
| 2.1.5 | Pripojenie starého priečinka s údajmi po novej inštalácii Windows: rozpoznaný a zlúčený, nič sa neprepíše | ✅ |
| 2.1.6 | Ovládanie z telefónu na cestách bez VPN: cez schránku vo vlastnom bezplatnom účte Cloudflare; Tailscale zostáva ako možnosť s návodom krok za krokom | ✅ |
| 2.1.7 | Idlujúce hry samy uvoľnia miesto, keď spustíte hru, takže zostane pri 32; po aktualizácii už žiadnych 33 hier | ✅ |
| 2.1.8 | Achievementy sa počas behu počítajú raz; herný čas a stavový riadok sa riadia otvoreným zobrazením; klasické okno sa prekresľuje bez zasekávania | ✅ |
| 2.1.9 | Katalóg balíkov: každý balík na Steame v databáze, aktuálny vďaka zoznamu zmien Steamu | ✅ |
| 2.2.0 | Okno zoznamu zmien: nedokončené verzie sú označené a každá staršia verzia sa dá vrátiť | ✅ |
| 2.2.1 | Tabuľka na karte Achievementy: knižnica, bezplatné balíky a každá hra na Steame, pri každej to, čo počíta profil Steam | ✅ |
| 2.2.2 | Ovládanie z telefónu: zoznam adries hovorí, ako doň zapadá Cloudflare a či je nastavený | ✅ |
| 2.2.3 | Ovládanie z telefónu: jedna karta pre domov aj cesty, pevná adresa a ktorá cesta sa práve používa | ✅ |
| 2.2.4 | Aplikácia v telefóne: otvorí sa rovno s hlavným PC, prehľad sa dá vypnúť, ukazuje sa cesta spojenia | ✅ |
| 2.2.5 | Nové README: štítky, ikona aplikácie a obrázky | ✅ |
| 2.2.6 | Aplikácia v telefóne: tlačidlo ping s milisekundami do PC a späť, zoznam zmien po ťuknutí na verziu aplikácie | ✅ |
| 2.2.7 | Spoločné miesta: pozastaví sa hra najďalej od cieľa, takmer hotová už po reštarte nečaká | ✅ |
| 2.2.8 | Jedno okno pre program na PC, a to Qt; klasické okno a program Flutter pre PC dostanú vydanie na rozlúčku | ✅ |
| 2.2.9 | Jeden program pre PC, časť 1: Program Flutter sa už nezostavuje | ✅ |
| 2.3.0 | Jeden program pre PC, časť 2: Zdrojový kód odstránený | ✅ |
| 2.3.1 | Jeden program pre PC, časť 3: Odstránený zvyšok | ✅ |
| 2.3.2 | Jeden program pre PC: program Flutter už nie je súčasťou, aplikácie do telefónu zostávajú | ✅ |
| 2.3.3 | História pingov: každé meranie zostáva na PC, v oboch smeroch, a ukazuje sa v aplikácii v telefóne | ✅ |
| 2.3.4 | Nové obrázky v README: Jeden program pre PC | ✅ |
| 2.3.5 | Aktualizácie na očiach: tlačidlá v záhlaví, upozornenie Windows s odpočtom a karta, kým je okno preč | ✅ |
| 2.3.6 | Chyby z každodenného používania: používané súbory, hry, ktoré Steam odmieta, a prihlásenie na trh | ✅ |
| 2.3.7 | Upozornenia priamo z aplikácie v telefóne, bez ntfy: v Androide hneď, pre iPhone pripravené | ✅ |
| 2.3.8 | Inventár uložený natrvalo: obsah, ceny, história cien a ak chcete, celý trh Steamu | ✅ |
| 2.3.9 | Okno už nezamrzne, keď otvoríte zoznam zmien | ✅ |
| 2.4.0 | História každého predmetu v inventári: koľko ste ich mali, koľko stál a kedy | ✅ |
| 2.4.1 | Zostali len dva názvy: aplikácia pre PC a aplikácia v telefóne | ✅ |
| 2.4.2 | Okno už nezamrzne pri načítaní inventára; trh Steamu hovorí, na čo čaká | ✅ |
| 2.4.3 | Všetky nastavenia vyrovnávacej pamäte celej aplikácie sú zoradené na jednom mieste v nastaveniach | ✅ |
| 2.4.4 | Ak chcete, história cien každého predmetu na trhu Steamu a samostatné intervaly pre vlastné predmety a celý trh | ✅ |
| 2.4.5 | Achievementy chýbajúceho DLC už neblokujú beh a program ukáže, ktoré DLC má zvyšok a koľko stojí | ✅ |
| 2.4.6 | Bezplatné balíky hľadajú bezplatné DLC ku každej hre a pridajú ich hneď po nej | ✅ |
| 2.4.7 | Bezplatné balíky opäť počítajú správne: už žiadne balíky „ešte nenačítané“, ktoré už v zozname sú | ✅ |
| 2.4.8 | Aplikácia v telefóne: protokol ako miniterminál | ✅ |
| 2.4.9 | Lovec rebríčkov: porovnávať len platené hry, živé hodiny v iPhone | ✅ |
| 2.5.0 | Aplikácia pre Android: postavená úplne nanovo vo vzhľade Pixel | ✅ |
| 2.5.1 | Výpadok internetu: hry bežia ďalej, aplikácia sa potom porovná so Steamom a tabuľa v telefóne ukáže výsledok | ✅ |
| 2.5.2 | Aplikácia pre Android sa aktualizuje sama, hneď vedľa zoznamu zmien; aplikácia pre iPhone povie, keď je nová verzia | ✅ |
| 2.5.3 | Menej zamŕzania: bezplatné balíky, inventár a štatistiky už nebrzdia okno | ✅ |
| 2.5.4 | Tempo odomykania podľa skutočných profilov: viac profilov, náhľad pri každej hre, vlastný profil pre hru, tiché noci | ✅ |
| 2.5.5 | Uložené hry aj z hier mimo Steamu a bezpečnejšie zálohy tých, ktoré sú v registroch Windows | ✅ |
| 2.5.6 | Rýchly štart: okno sa otvorí, hneď ako je pripravený prehľad, ostatné stránky prídu v pokojnej chvíli | ✅ |
| 2.5.7 | Spravovať telefóny: zoznam všetkých spárovaných telefónov, práva pre každý (len pozerať, ovládanie, správca), odhlásenie jednotlivých telefónov | ✅ |
| 2.5.8 | Messenger medzi PC a telefónmi: súkromné aj skupinové čety, šifrované od konca po koniec | ✅ |
| 2.5.9 | Sady achievementov s pruhmi a vlastným cieľom; ručné odomykanie preskočí, čo je mimo dosahu | ✅ |
| 2.6.0 | Novinky do Discordu, Telegramu, Home Assistanta alebo na vlastnú adresu, každé s vlastným výberom správ a skúšobným tlačidlom | ✅ |
| 2.6.1 | Zoznam sledovaných predmetov na trhu Steamu s cenovým alarmom na PC aj v telefóne | ✅ |
| 2.6.2 | Už žiadny zriedkavý pád pri otváraní či zatváraní okna | ✅ |
| 2.6.3 | Aplikácia pre iPhone: messenger funguje v deme a povie, keď je Kľúčenka zamknutá | ✅ |
| 2.6.4 | Ukazuje a hlási bezplatné hry na Epic, GOG a Prime Gaming, s dátumom konca a odkazom na stránku v obchode | ✅ |
| 2.6.5 | Výmena nadbytočných zberateľských kariet s priateľmi jedna za jednu | ✅ |
| 2.6.6 | Režim sebazničenia: celá knižnica naraz | ✅ |
| 2.6.7 | Opravené: Zlé nadpisy v nastaveniach | ✅ |
| 2.6.8 | Ohliadnutie za rokom so stránkou Steam Replay: čísla samotného Steamu vedľa čísel aplikácie | ✅ |
| 2.6.9 | Opravené: Režim sebazničenia na Macu | ✅ |
| 2.7.0 | Opravené: Jedna položka na paneli úloh a v ponuke Štart vo Windows | ✅ |
| 2.7.1 | Opravené: Setup sa už nevzdá kvôli programu, ktorý už skončil | ✅ |
| 2.7.2 | Spárujte telefón odkiaľkoľvek, cez mobilné dáta aj so zapnutou VPN | ✅ |
| 2.7.3 | iPhone ukazuje svoj vlastný názov a zvolené desatinné miesta platia všade | ✅ |
| 2.7.4 | Protokol v telefóne je živý a taký dlhý, ako chcete | ✅ |
| 2.7.5 | Aplikácia pre Android: späť na staršiu verziu a nový názov | ✅ |
| 2.7.6 | Celkový herný čas až s 20 desatinnými miestami, rozdelený až na attosekundy | ✅ |
| 2.7.7 | Ohliadnutie za rokom je teraz aj v telefóne | ✅ |
| 2.7.8 | Rozšírenie prehliadača, ktoré na stránkach Steamu ukazuje, ako ďaleko tu hra je | ✅ |
| 2.7.9 | PC pri idlovaní zostane hore a keď je všetko hotové, môže ísť spať | ✅ |
| 2.8.0 | Kocka vyberie z vašej vlastnej knižnice, čo dnes budete hrať | ✅ |
| 2.8.1 | Kalendár vydaní ukazuje, kedy vyjdú hry z vášho zoznamu želaní | ✅ |
| 2.8.2 | Aplikácia v telefóne: Android 7.0 sa opäť dostane na GitHub | ✅ |
| 2.8.3 | Aplikácia v telefóne: Protokol sa už pri načítaní nepreruší | ✅ |
| 2.8.4 | Lovec rebríčkov: jednoduché odpočty, druhý cieľ a súčet v dňoch | ✅ |
| 2.8.5 | Odškrtnite výpadky internetu, pozrite si ich neskôr a majte prehľad o všetkých IP adresách | ✅ |
| 2.8.6 | Nástražný drôt: koľko chýba, prečo a ako to napraviť | ✅ |
| 2.8.7 | Aplikácia v telefóne: Telefóny s Androidom ukazujú svoj model | ✅ |
| 2.8.8 | Telefón môže priviesť ďalší telefón | ✅ |
| 2.8.9 | Ovládanie z telefónu: všetko na jednej prehľadnej stránke, s jedným QR kódom | ✅ |
| 2.9.0 | Aplikácia pre Android: demo bez PC, pripravená na Google Play | ✅ |
| 2.9.1 | Sprievodca nastavením: krok za krokom cez najdôležitejšie nastavenia | ✅ |
| 2.9.2 | Lovec rebríčkov: každé ďalšie miesto, aj hlboko pod prvou stovkou | ✅ |
| 2.9.3 | Aplikácia v telefóne: dlhé hodnoty už nestláčajú text | ✅ |
| 2.9.4 | Zoznam telefónov: aká stará je bezpečnostná aktualizácia Androidu? | ✅ |
| 2.9.5 | Messenger: rovnaké nastavenia na všetkých zariadeniach | ✅ |
| 2.9.6 | Upozornenia: jedna správa namiesto 29 a upratanejšie nastavenia | ✅ |
| 2.9.7 | Rovnaké nastavenia na všetkých zariadeniach, nielen v messengeri | ✅ |
| 2.9.8 | Nastavenia programu v telefóne | ✅ |
| 2.9.9 | Aplikácia v telefóne: demo sa už nemieša s vaším skutočným PC | ✅ |
| 3.0.0 | Opýtajte sa Steam Ladder znova jedným ťuknutím, v telefóne aj na PC | ✅ |
| 3.0.1 | Lovec rebríčkov: miesta a hodiny v jednom zozname a karty s číslami hore | ✅ |
| 3.0.2 | Režim sebazničenia: nainštalované hry naozaj a žiadny telefón ho nesmie spustiť | ✅ |
| 3.0.3 | Bezplatné a platené hry idlujú po sebe a prvý zoznam si zvolíte vy | ✅ |
| 3.0.4 | Každá otvorená zberateľská karta pri jednej obchôdzke, so správou, keď karta príde | ✅ |
| 3.0.5 | Rovnako veľké zoznamy v každom režime a len celé riadky | ✅ |
| 3.0.6 | Jedno číslo pre každú zmenu a stránka s pomocou a kontaktom | ✅ |
| 3.0.7 | Malá oslava, keď váš celkový herný čas dosiahne cieľ, na PC aj v telefóne | ✅ |
| 3.0.8 | Kalkulačka dobiehania pre rebríček herného času jednej hry | ✅ |
| 3.0.9 | Koľko stojí idlovanie na elektrine | ✅ |
| 3.1.0 | Android: widget na plochu | ✅ |
| 3.1.1 | Povedzte svojmu PC, čo má robiť: hlasové príkazy v aplikácii v telefóne | ✅ |
| 3.1.2 | Porovnajte svoj herný čas s priateľmi na Steame | ✅ |
| 3.1.3 | iPhone: widget doháňa Android | ✅ |
| 3.1.4 | Aplikácie pre Android a iPhone na rovnakej úrovni | ✅ |
| 3.1.5 | Nastavenia telefónov v novom poradí, od začiatku všade rovnaké | ✅ |
| 3.1.6 | Tlačidlo Uložiť namiesto toho, aby sa všetko menilo hneď | ✅ |
| 3.1.7 | Herný čas sa skladá z blokov, na vlastnej stránke | ✅ |
| 3.1.8 | Preverené bezpečnostné nálezy a zaplátané medzery | ✅ |
| 3.1.9 | Opravy plánov herného času a aplikácií v telefóne | ✅ |
| 3.2.0 | Stratené 100 %: dokončené hry, ktoré dostali nové achievementy | ✅ |
| 3.2.1 | Porovnajte svoj herný čas s priateľmi aj v telefóne | ✅ |
| 3.2.2 | Skryte jednotlivé hry v každom zozname | ✅ |
| 3.2.3 | Rozšírenie prehliadača: cena a najnižšia cena na stránkach obchodu | ✅ |
| 3.2.4 | Novinky a poznámky k aktualizáciám vašich vlastných hier | ✅ |
| 3.2.5 | Predajte celý inventár vlastným tempom | ✅ |
| 3.2.6 | Porovnajte svoje achievementy s priateľmi na Steame | ✅ |
| 3.2.7 | Kúpte chýbajúce zberateľské karty ako jednu zásielku | ✅ |
| 3.2.8 | Opravy predaja, priateľov, noviniek a skrytých hier | ✅ |
| 3.2.9 | Neviditeľnosť pre priateľov | ✅ |
| 3.3.0 | Zaplatené ceny | ✅ |
| 3.3.1 | Strážca kariet | ✅ |
| 3.3.2 | Opravy strážcu kariet, zastavovania a zmeny účtu | ✅ |
| 3.3.3 | Želané ceny pre váš zoznam želaní | ✅ |
| 3.3.4 | Uložené hry, ktoré sa zálohujú samy | ✅ |
| 3.3.5 | Vaša úroveň Steam a najlacnejšia cesta nahor | ✅ |
| 3.3.6 | Bezpečnejšie zálohy uložených hier, opravy želaných cien a úrovne Steam | ✅ |
| 3.3.7 | Kontrola Steamu si všimne, keď Steam niečo zmení | ✅ |
| 3.3.8 | Snímky obrazovky sa samy kopírujú do vášho vlastného priečinka | ✅ |
| 3.3.9 | Bezpečnejšie kópie snímok obrazovky a šetrnejšia Kontrola Steamu | ✅ |
| 3.4.0 | Ktoré hry môžu ísť preč, keď je disk plný | ✅ |
| 3.4.1 | Denník toho, čo ste naozaj hrali | ✅ |
| 3.4.2 | „Uvoľniť miesto“ a „Herný denník“ hovoria to isté a nič nezmizne bez otázky | ✅ |
| 3.4.3 | Vitrína trofejí s vašimi najvzácnejšími achievementmi | ✅ |
| 3.4.4 | Odpracujte svoju hromadu hanby | ✅ |
| 3.4.5 | „Vitrína trofejí“ sa plní aj bez režimu achievementov a „Hromada hanby“ pozná vaše skutočné tempo | ✅ |
| 3.4.6 | Sťahovania Steamu na jeden pohľad | ✅ |
| 3.4.7 | Pozrite sa, ktoré z vašich hier sa už nedajú kúpiť | ✅ |
| 3.4.8 | Idlovanie sa po sťahovaní vždy vráti a „Zastaviť všetko“ dosiahne na každú otázku pre Steam | ✅ |
| 3.4.9 | Pozrite sa, ktoré DLC vašim hrám chýbajú a koľko stoja | ✅ |
| 3.5.0 | Pozrite si, zmeňte a vráťte možnosti spustenia všetkých svojich hier | ✅ |
| 3.5.1 | Možnosti spustenia zostávajú celé, heslá skryté a žiadne DLC sa nevynechá | ✅ |
| 3.5.2 | Koľko ľudí práve hrá vaše hry | ✅ |
| 3.5.3 | Pozrite si uložené hry vo svojom Steam Cloude a skopírujte ich do PC | ✅ |
| 3.5.4 | Steam Cloud sa naozaj skopíruje a počty hráčov vedia, čo je obvyklé | ✅ |
| 3.5.5 | Vlastné poznámky, hodnotenia a stavy pre každú hru | ✅ |
| 3.5.6 | Vaše hry z iných obchodov v porovnaní so Steamom | ✅ |
| 3.5.7 | Poznámky sa nikdy neprepíšu a žiadny launcher nestratí svoje hry | ✅ |
| 3.5.8 | Programy, ktoré sa spúšťajú a končia s vašimi hrami | ✅ |
| 3.5.9 | Strážte a zálohujte svoje mody z Workshopu | ✅ |
| 3.6.0 | Každý jazyk je vlastný súbor | ✅ |
| 3.6.1 | Vyberte si písmo: 60 je súčasťou, vyše 1 800 ďalších na požiadanie | ✅ |
| 3.6.2 | Jazyky zostávajú, mody na odpojenom disku sa nestratia, programy sa spúšťajú spoľahlivo | ✅ |
| 3.6.3 | Päť nových jazykov: indonézština, vietnamčina, thajčina, bengálčina a urdčina | ✅ |
| 3.6.4 | Rozšírenie prehliadača: trhové hodnoty na stránkach Steamu | ✅ |
| 3.6.5 | Jazyky a písma bývajú len vo svojich priečinkoch | ✅ |
| 3.6.6 | Kocka písiem: iné písmo každých pár minút, hodín, dní, týždňov alebo mesiacov | ✅ |
| 3.6.7 | Herný večer s priateľmi zo Steamu | ✅ |
| 3.6.8 | Tiché aktualizácie nechajú odkaz na ploche na mieste a neúspešný Setup to povie | ✅ |
| 3.6.9 | Tri nárečia: bavorčina, dolnonemčina a švajčiarska nemčina | ✅ |
| 3.7.0 | Herný večer pozná nových priateľov, prehliadač sa pýta pokojne, systémy v nárečí dostanú nemčinu | ✅ |
| 3.7.1 | Celá aplikácia v telefóne v reálnom čase | ✅ |
| 3.7.2 | Oba časy v telefóne: pre hry, ktoré máte teraz, aj so všetkými bezplatnými balíkmi | ✅ |
| 3.7.3 | Prihlásenie do Steamu telefónom opäť funguje, s varovaním skôr, než vyprší | ✅ |
| 3.7.4 | Nová titulná stránka na GitHube, čitateľná na jeden pohľad | ✅ |
| 3.7.5 | Úroveň Steam a zberateľské karty opäť nájdu vaše odznaky | ✅ |
| 3.7.6 | Každý zoznam vyplní okno, nech je akokoľvek veľké | ✅ |
| 3.7.7 | Celá obrazovka má viditeľnú cestu von a druhé spustenie neotvorí druhý program | ✅ |
| 3.7.8 | Nový banner: nekonečný uzol z oceľového drôtu | ✅ |
| 3.7.9 | Štítky na titulnej stránke sú opäť v poriadku | ✅ |
| 3.8.0 | Banner sa teraz hýbe | ✅ |
| 3.8.1 | Nárečia sa sťahujú z úvodnej stránky do wiki | ✅ |
| 3.8.2 | Nový jazyk: španielčina (Latinská Amerika) | ✅ |
| 3.8.3 | Jeden odmietnutý balík už nezdržiava všetky ostatné bezplatné balíky | ✅ |
| 3.8.4 | Sami určíte, koľko náhodných balíkov sa skontroluje po odmietnutí | ✅ |
| 3.8.5 | Vrátilo sa dvanásť drobností zo starého okna | ✅ |
| 3.8.6 | Nový jazyk: portugalčina (Portugalsko) | ✅ |
| 3.8.7 | Nový jazyk: malajčina | ✅ |
| 3.8.8 | Nový jazyk: čeština | ✅ |
| 3.8.9 | Nový jazyk: maďarčina | ✅ |
| 3.9.0 | Nový jazyk: rumunčina | ✅ |
| 3.9.1 | Nový jazyk: švédčina | ✅ |
| 3.9.2 | Nový jazyk: gréčtina | ✅ |
| 3.9.3 | Nový jazyk: bulharčina | ✅ |
| 3.9.4 | Okno zostane na dosah, keď sa monitory vypínajú a zapínajú | ✅ |
| 3.9.5 | Nový jazyk: dánčina | ✅ |
| 3.9.6 | Nový jazyk: fínčina | ✅ |
| 3.9.7 | Nový jazyk: nórčina (bokmal) | ✅ |
| 3.9.8 | Kúpiť chýbajúce karty: PC číta ceny každej sady | ✅ |
| 3.9.9 | Na iPhone len jedna živá aktivita na jeden PC | ✅ |
| 4.0.0 | Živý uzol na prehľade a nová ikona aplikácie | ✅ |
| 4.0.1 | Kúpiť chýbajúce karty: dokončite začaté sady a pozrite sa, čo to prinesie vašej úrovni Steamu | ✅ |
| 4.0.2 | Aplikácia v telefóne vám povie o nových verziách | ✅ |
| 4.0.3 | Otočením telefónu sa už nič nestratí | ✅ |
| 4.0.4 | 404: nové funkcie sa nenašli | ✅ |
| 4.0.5 | Program už nezamŕza | ✅ |
| 4.0.6 | Demá zostávajú mimo a majú vlastné políčko | ✅ |
| 4.0.7 | Steam Ladder: prepínač pre podporovateľov na Patreone a celý rebríček | ✅ |
| 4.0.8 | Nový jazyk: chorvátčina | ✅ |
| 4.0.9 | Nový jazyk: slovenčina | ✅ |
| 4.1.0 | Nový jazyk: litovčina | ✅ |
| 4.1.1 | Nový jazyk: slovinčina | ✅ |
| 4.1.2 | Nový jazyk: lotyština | ✅ |
| 4.1.3 | Nový jazyk: estónčina | ✅ |
| 4.1.4 | Nový jazyk: írčina | ✅ |
