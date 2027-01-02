# Ütemterv

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · **Magyar** · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Vissza a kezdőoldalra](README.md)

Minden verzió, és amit hozott. A részletek a [változásnaplóban](CHANGELOG.md) vannak.

| Verzió | Tartalom | Állapot |
|---|---|---|
| 0.0.1 | Első commit: a tárhely a README-vel | ✅ |
| 0.0.2 | Projektváz, licenc, dokumentáció, fordítások | ✅ |
| 0.0.3 | Javítás: kiadási folyamat az SHA-256-os tárhelyhez | ✅ |
| 0.0.4 | Háttérmunkás (`steam_api64.dll` a `ctypes` segítségével, több SDK-verzió, választható teljesítmények) | ✅ |
| 0.0.5 | Tkinter felület, könyvtár betöltése, szűrők, várólista, előrehaladás-fájl, `start.bat` | ✅ |
| 0.0.6 | Modern sötét felület élő áttekintéssel: futó játékok, hátralévő idő, folyamatjelzők | ✅ |
| 0.0.7 | Célidő: minden játék csak a cél utánig fut, a legrövidebb elöl | ✅ |
| 0.0.8 | „Csak teljesítmények” mód: teljesítmények feloldása játékidő pörgetése nélkül | ✅ |
| 0.0.9 | Teljes könyvtár: ingyenes licencek, telepített alkalmazások/eszközök, saját AppID-k, szűrők, az egész könyvtár előrehaladása | ✅ |
| 0.1.0 | Teljes helyi Steam-könyvtár (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatikus `steam_api64.dll`, hordozható és telepítős `.exe` | ✅ |
| 0.1.1 | Javítás: a windowsos kiadás füstpróbája a GitHub Actionsben | ✅ |
| 0.1.2 | Javítás: teljesítmények az 1.35–1.49-es Steam SDK DLL-jeivel (ISteamClienten át) | ✅ |
| 0.1.3 | Teljesítmények tempója (legfeljebb ennyi játékonként + késleltetés másodpercben) és választható közös adatmappa (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Teljes teljesítmény-áttekintés (`feloldva / összes`, folyamatjelzők, nyitott és kész játékok, élő frissítés) | ✅ |
| 0.1.5 | Az Indítás gomb ismeri az aktuális módot, a teljesítmények tempójának előnézete | ✅ |
| 0.1.6 | A teljesítmények külön egyidejűsége (`Játékok egyszerre`, alapból 1), függetlenül a játékidő pörgetésétől | ✅ |
| 0.1.7 | Nem kötelező API-kulcs (azonnali helyi mód a Steam klienssel + előnyök és hátrányok összevetése, a vegyes API-mód megmaradt) | ✅ |
| 0.1.8 | A Steam-maradványok automatikus takarítása (üres árnyaló-gyorsítótár és eltávolított játékok árva beállításkulcsai), tipp a felületen és a Steam újraindítása egy kattintással | ✅ |
| 0.1.9 | **🎁 Free Packages és automatikus lánc:** részletes keresés és szűrők az ingyenes csomagokhoz (ALL / No Demos / Achievements / SteamDB-import) → hozzáadás (háttérhurok, 50/h) → újratöltés → teljesítmények → játékidő | ✅ |
| 0.2.0 | **🎁 A Free Packages élő áttekintése és a legtöbb teljesítmény elöl:** 6 oszlopos, színkódolt élő táblázat, `🏆 Legtöbb teljesítmény elöl` rangsor, a CookieJar munkamenet javítása, `✔ Munkamenet próbája`, és az 50/h korlát megbízható felismerése | ✅ |
| 0.2.1 | **🎁 Free Packages az Áttekintésben, rendbe tett Beállítások és a várakozás önműködő próbája:** tömör Free Packages nézet az Áttekintésen belül (`⏱` / `🏆` / `🎁`), a munkamenet és a lánc beállításai a Beállításokba kerültek, beállítható 60 mp-es önműködő próba várakozáskor, és veszteségmentes újraindítás az elejéről | ✅ |
| 0.2.2 | **Közös 32 hely, független indítás és leállítás, `0 = ki` / végtelen mód, és az ÖSSZES Free Packages élő folyama gyorsítótárral:** egymástól független játékidő, teljesítmények és Free Packages `32/32` figyelmeztetéssel, a régi teljesítmény-jelölőnégyzet eltávolítva az Extrák közül, valós idejű folyam és `free_cache.json` gyorsítótár az ÖSSZES ingyenes csomaghoz, `x/50` adagkorlát nélkül | ✅ |
| 0.2.3 | **Tanuló időbecslés mindhárom módban (`eta_stats.json`):** a befejezés időtartama, napja és órája a játékidőnél, a teljesítményeknél és a Free Packagesnél (többnapos ritmustanulással, amely idővel egyre pontosabb) + élő becslés a kereséshez | ✅ |
| 0.2.4 | **Virtualizált táblázatok a teljes katalógushoz (`VirtualTable`, 60 FPS 66 000+ sornál):** megszűnt a 450 soros korlát, így minden betöltött ingyenes csomag görgethető, `#` rangoszloppal és élő tartománykijelzővel (`1–18. sor / 66 122`), továbbá virtualizált játékidő- és teljesítménytáblázatok és gyorsítótárazott `packageinfo.vdf`-lekérdezés | ✅ |
| 0.2.5 | **Automatikus frissítés (induláskor és élőben) + készenlét / figyelő mód:** a könyvtár mindig frissül induláskor, futás közben időnként (beállítható, alapból 3 perc), és magától, amikor a Free Packages új játékot gyűjt be – a kész játékidő- és teljesítményfuttatók **⏸ Készenlét** állapotban várnak új játékokra a kézi leállításig | ✅ |
| 0.2.6 | **Kitartó 100%-os Free Packages keresés:** türelmes folytatás `HTTP 429` után élő visszaszámlálással és igazodó tempóval, automatikus új próbák `5xx` / időtúllépés / `IncompleteRead` és a katalógus közepén lévő üres oldalak esetén, így a 10 000–66 000+ tételes keresések idő előtti leállás nélkül elérik a 100%-ot | ✅ |
| 0.2.7 | **Sorkiemelés + Steam-hivatkozás dupla kattintásra, a munkás UTF-8 javítása és kiszámítható 100%-os keresés:** egy kattintás az egész sort kiemeli, a dupla kattintás (`Enter`) megnyitja a Steam áruházi oldalát; javítva a munkás `cp1252` összeomlása Unicode teljesítményneveknél; kiszámítható `Released_DESC` katalóguskeresés (nincs kb. 30% ismétlődés a relevancia miatt) + nem akadályozó figyelmeztetés, ha éjszaka lejár a munkamenet | ✅ |
| 0.2.8 | **Beépített kis böngésző a Steam-bejelentkezéshez és a munkamenet automatikus 24 órás megújítása (`steam_login.py`):** egy kattintásra keret nélküli `🌐 Steam-bejelentkezés` ablak (Edge/Chrome/Brave), amely magától átveszi és ellenőrzi a `sessionid` + `steamLoginSecure` sütiket F12 fejlesztői eszközök nélkül, és a háttérben csendben 24 óránként megújítja őket, ha az „Emlékezz rám” be van kapcsolva | ✅ |
| 0.2.9 | **A kis böngésző javítása az Edge újraindításához Windows 11-en:** megszűnt a korai megszakadás, amelyet az Edge kompatibilitási újraindítója okozott (`--edge-skip-compat-layer-relaunch`), a böngésző életjeleit CDP-n át figyeli, a `Browser.close` paranccsal tisztán, árva folyamatok nélkül zár be, és az `/account/licenses/` helyett a Steam áruház kezdőoldalára visz | ✅ |
| 0.3.0 | **Beállítható folyamatos hibakereső napló (`debug_log.py`):** 3 választható szint (**Ki** / **Csak a fontos** / **Minden**, teljes nyomkövetés a `worker --debug`, HTTP/CDP/pool/összeomlás részekkel együtt), egyetlen folyamatos `steam_idle.log` fájl üres sorral az újraindításoknál, a titkok automatikus kitakarása és gyors eszköztár a **📜 Napló** lapon | ✅ |
| 0.3.1 | **Várakozástól védett 3×-os automatikus kihagyás és kattintható részletek a kihagyottakról:** magától kihagyja az egyes nem begyűjthető / régiózáras ingyenes csomagokat 3 igazolt, nem várakozás miatti elutasítás után (váltakozó próbákkal, hogy semmi ne akadjon el), a pontos okokat a `claimed_free.json` fájlba menti, és a **Hozzáadva** alatti **`X kihagyva ↗`** kattintható: szűrő okok szerint, keresés, hivatkozás a Steam áruházba és **↻ Újra** | ✅ |
| 0.3.2 | **Mindig látható, nagyobb, kontrasztos görgetősávok:** a fogantyú magassága legalább 10% (`virtual_table.py`), így a 25 000–100 000+ soros listák soha nem zsugorítják 1 képpontra; minden görgetősáv állandó, kb. 19 képpontos acélkék Steam-stílust kapott barázdákkal, elsőként kerülnek a helyükre, hogy soha ne vágódjanak le, és a Napló lap magától eltűnő görgetősávja is lecserélődött | ✅ |
| 0.3.3 | **Kézi kihagyás jobb kattintással a Free Packages listában:** jobb kattintás bármelyik csomag sorára: kihagyás (vagy visszavonása), a Steam-oldal megnyitása, vagy az AppID/SubID másolása — élőben, még várakozás alatt is hat, és a kattintható **`X kihagyva ↗`** ablakban a **👤 Kézzel kihagyva** alatt jelenik meg | ✅ |
| 0.3.4 | **Véletlen próba a teljes katalógusból 3+ letiltott csomag ellen:** mielőtt 3 egymást követő `HTTP 500` után várakozást állapítana meg, legfeljebb 2 friss, véletlen csomagot próbál ki az egész katalógusból — így 10+ egymást követő régiózáras játéknál sem akad el a lista eleje (és a várakozás próbái is véletlenszerűek) | ✅ |
| 0.3.5 | **A sikertelen véletlen próbák takarítása és érthetőbb táblázatszínek:** a sikertelen próbák azonnal visszaállnak `"waiting"` állapotra az eredeti helyükön (nincsenek beragadt zöld sorok), versenyhelyzet nélküli felületfrissítéssel; meleg borostyán a folyamatban lévő kéréseknek, zöld kizárólag a hozzáadott csomagoknak | ✅ |
| 0.3.6 | **A teljesítmények beállítható feloldási és áttekintési sorrendje (7 mód + élő keverés):** választható sorrend a **🏆 Teljesítmények** lapon és a Beállításokban (`Előrehaladás`, `Legtöbb teljesítmény elöl`, `Legkevesebb elöl`, `Legtöbb nyitott elöl`, `Név A→Z`, `Név Z→A`, `Véletlen + keverés`), a várólista élőben átrendeződik | ✅ |
| 0.3.7 | **A teljesítménytáblázat és a várólista 1:1 egyezése, visszasorolás jobb kattintással:** a már ellenőrzött, kiszolgáló által védett teljesítményű játékok tisztán a valóban nyitottak alatt, `✔ ellenőrizve (védett)` jelöléssel állnak (indításkor és leállításkor semmi sem ugrál), jobb kattintásra **↻ Teljesítmények újbóli ellenőrzése** | ✅ |
| 0.3.8 | **Stabil kiadás több rendszerre (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 és ARM64):** teljes Steamworks macOS-en és Linuxon (`libsteam_api.dylib` Universal2/ARM64 és `libsteam_api.so` ELF64), Steam-mappák (Flatpak/Snap is), csiszolt felület macOS-en és Linuxon, `.dmg` / `.tar.gz` / `.deb` csomagolás és 4 rendszeres CI- és kiadási folyamat | ✅ |
| 0.3.9 | **Sötét címsor háttérben lévő Windows-ablaknál is, letisztult legördülők és egyetlen tétel indítása jobb kattintással:** natív sötét DWM-címsor Windows 10/11-en, amely akkor is sötét marad, ha az ablak nincs elöl, nincs beragadt kék kijelölés a legördülőkben, és jobb kattintásra egyetlen játék vagy csomag indítása és begyűjtése mindhárom módban (**⏱ Játékidő**, **🏆 Teljesítmények**, **🎁 Free Packages**) | ✅ |
| 0.4.0 | A Free Packages az új játékokat élőben átadja a játékidőnek és a teljesítményeknek | ✅ |
| 0.4.1 | Javítás: egy teljes méretű ablak bezárása már nem kattint át a mögötte lévő ablakba | ✅ |
| 0.4.2 | Új kiadás: natív asztali alkalmazás Flutterben/Dartban | ✅ |
| 0.4.3 | Flutter kiadás: a Python-alkalmazás minden funkciója, plusz regressziós tesztek | ✅ |
| 0.4.4 | Flutter kiadás: minden beállítás, borító-gyorsítótár, teljes hibakereső napló és windowsos telepítő | ✅ |
| 0.4.5 | Free Packages: élő statisztika, keresési beállítások a helyükön, 8 rendezési sorrend | ✅ |
| 0.4.6 | Javított Free Packages lista: teljesítmények, rendezés, a szünet okai, nevek, AppID és kijelölés | ✅ |
| 0.4.7 | Flutter: a csak elmentett beállítások most tényleg működnek, biztonsági kérdések, „Lista megjelenítése” és „Munkamenet próbája” | ✅ |
| 0.4.8 | Flutter: jobb gombos menük, teljes kihagyási lista, magyarázatok, saját adatmappa, az áruházi keresés sorrendje | ✅ |
| 0.4.9 | A Flutter alkalmazás angolul és németül, nyelvváltóval | ✅ |
| 0.5.0 | Python-alkalmazás: a Free Packages lista sorrendje, állapotlapok és kattintható csempék | ✅ |
| 0.5.1 | A Steam által elutasított játékok kimaradnak a teljesítményfuttatásból | ✅ |
| 0.5.2 | Külön telepítők a Pythonhoz és a Flutterhez, helyes verziócímkék | ✅ |
| 0.5.3 | A Python/Tkinter és a Flutter/Dart két külön program lett | ✅ |
| 0.5.4 | Az egész könyvtár újra megtalálható (a Steam új, szétosztott appinfo gyorsítótára) | ✅ |
| 0.5.5 | A játékidő sorrendje (a legkevesebb hátralévő idő elöl) és megbízható leállás a célnál | ✅ |
| 0.5.6 | Egyetlen lista indítási sorrendben, lapok a teljesítményekhez, a hordozható Flutter egyetlen EXE-ként | ✅ |
| 0.5.7 | 📱 Telefonos távirányító mindkét programhoz | ✅ |
| 0.5.8 | Közös telepítő mindkét programhoz; minden telepítő egyben frissítő is | ✅ |
| 0.5.9 | Keresőmező minden táblázatoszlopban | ✅ |
| 0.6.0 | A Steam valódi korlátja az ingyenes licencekre, a HTTP 403 javítása, mind a 84 eredménykód | ✅ |
| 0.6.1 | Hordozható változatok Linuxra (AppImage) és macOS-re (ZIP) | ✅ |
| 0.6.2 | A Steam-fiókban meglévő játékok, ellenőrzés begyűjtés előtt, szűrők a mellőzöttekhez és a kívánságlistához | ✅ |
| 0.6.3 | A védett teljesítmények kimaradnak, visszatérítés-védelem | ✅ |
| 0.6.4 | A Steam-bejelentkezés sütijei a Windows Hitelesítőadat-kezelőben | ✅ |
| 0.6.5 | 📱 Telefonos alkalmazás Androidra és iPhone-ra | ✅ |
| 0.6.6 | Free Packages: csak ajándékok, a demók tényleg kikapcsolva | ✅ |
| 0.6.7 | Teljesítménynézet minden játékhoz: egyes teljesítmények feloldása vagy zárolása | ✅ |
| 0.6.8 | Természetes feloldás: a leggyakoribbak elöl, véletlen szünetekkel | ✅ |
| 0.6.9 | Figyelő mód: magától begyűjti az időkorlátos ajándékokat | ✅ |
| 0.7.0 | Ingyenes licencek rendbetétele | ✅ |
| 0.7.1 | Játékkártyák gyűjtése | ✅ |
| 0.7.2 | A pörgetés szünetel, amíg te játszol | ✅ |
| 0.7.3 | A Steam saját steamclient64.dll fájlját használja | ✅ |
| 0.7.4 | Sok Steam-kulcs beváltása egyszerre | ✅ |
| 0.7.5 | Kívánságlista és akcióriasztó | ✅ |
| 0.7.6 | Lemezterület és telepítések | ✅ |
| 0.7.7 | Titkosított telefonos távirányító (TLS rögzített tanúsítvánnyal) | ✅ |
| 0.7.8 | Játékálláskezelő | ✅ |
| 0.7.9 | A futó játékok már nem mutatják kétszer a mostani futást | ✅ |
| 0.8.0 | Választható könyvtárrendezés, okosabb takarítás az ingyenes licencek között | ✅ |
| 0.8.1 | Okosabb, többlépcsős időbecslés, amely megtanulja a ritmusodat | ✅ |
| 0.8.2 | Tanúsítványok bevált könyvtárakból (nincs saját kriptográfia) | ✅ |
| 0.8.3 | „Ár óránként” pörgetési cél | ✅ |
| 0.8.4 | Ellenőrzött frissítések, biztonságosabb telefonos távirányító, átnézett kódvizsgálat | ✅ |
| 0.8.5 | Statisztikai oldal a fiók értékével | ✅ |
| 0.8.6 | Közösségi szabályok, sablonok és wiki 17 nyelven | ✅ |
| 0.8.7 | Teljes wiki: 12 oldal 17 nyelven | ✅ |
| 0.8.8 | A wiki egyelőre visszavonva | ✅ |
| 0.8.9 | A Free Packages internetkimaradás után is folytatja | ✅ |
| 0.9.0 | Teljes wiki: 12 oldal 17 nyelven | ✅ |
| 0.9.1 | Indulás a PC-vel együtt, folytatás újraindítás után, riasztás a telefonon, ha a PC eltűnik | ✅ |
| 0.9.2 | Felismeri a DLC-ket és modokat, amelyekhez hiányzik az alapjáték | ✅ |
| 0.9.3 | Előbb az ingyenes alapjátékok, a fizetősek kimaradnak, javítva a „Kihagyottak újra” | ✅ |
| 0.9.4 | A védett teljesítmények újrapróbálása, a Free Packages újratöltési ablaka | ✅ |
| 0.9.5 | A Free Packages gyorsítótára olvashatóan mentve (soronként egy bejegyzés) | ✅ |
| 0.9.6 | A védett teljesítmények újrapróbálása egy menüből, saját lapon | ✅ |
| 0.9.7 | Őszinte számlálók keresés közben, az ablakok az alkalmazás ablaka fölött nyílnak meg | ✅ |
| 0.9.8 | Érthető ok minden ingyenes licenc nélküli áruházi oldalhoz | ✅ |
| 0.9.9 | A telepítő előbb bezárja a futó programot, megtartja az asztali parancsikont, Design Alpha kinézet | ✅ |
| 1.0.0 | Felismeri a korai hozzáférést, az aktiválási korlátról a Steam dönt | ✅ |
| 1.0.1 | A Design Alpha telepítő élőben listázza a másolt fájlokat | ✅ |
| 1.0.2 | Összeomlásbiztos mentés mindkét alkalmazásban, kiadási kapu | ✅ |
| 1.0.3 | A csomagok begyűjtése abban a sorrendben, amelyet a lista mutat | ✅ |
| 1.0.4 | Minden kiadás pontosan abból a commitból épül, amely elindította | ✅ |
| 1.0.5 | Nincs hamis „lejárt a munkamenet” a Steam korlátjánál | ✅ |
| 1.0.6 | A Beállítások oldal széles képernyőn akár három oszlopban | ✅ |
| 1.0.7 | Az összes hátralévő idő mindhárom módhoz | ✅ |
| 1.0.8 | Összetett cél, a cél futás közben is módosítható | ✅ |
| 1.0.9 | A teljesítmények száma úgy, mint a Steam-profilban (átkapcsolható) | ✅ |
| 1.1.0 | 🤖 MI-asszisztensek (MCP): a Claude, a ChatGPT/Codex, a Gemini CLI, a Cursor … olvashatja és (ha engeded) irányíthatja a programot | ✅ |
| 1.1.1 | A „Claude Desktop csatlakoztatása” megtalálja a Claude új adatmappáját | ✅ |
| 1.1.2 | Tovább fut az óra mellett (tálcaikon áttekintéssel), megjegyzi az ablakot | ✅ |
| 1.1.3 | A Steam-profil ellenőrzése magyarázattal a beállításokban, és elölről is kezdhető; javított profilszám | ✅ |
| 1.1.4 | Újra teljes az ütemterv, minden kiadásból GitHub-telepítés lesz | ✅ |
| 1.1.5 | Windowsos .exe saját rendszerbetöltővel és fájladatokkal (kiadó: Rheinwolf), kevesebb téves riasztás a Defendertől | ✅ |
| 1.1.6 | Minden kiadás megkapja a csomagját is; a régi kiadások telepítésként rögzítve | ✅ |
| 1.1.7 | Minden JSON-fájl olvasható és rendezett A–Z / 0–∞, az új bejegyzések a helyükre kerülnek | ✅ |
| 1.1.8 | Natív Windows ARM64 letöltések mindkét programhoz (a Steam-munkás x64 marad) | ✅ |
| 1.1.9 | Az egész Steam-katalógus gyorsítótárazása (frissítés / újraépítés) és saját gyorsítótár-mappa | ✅ |
| 1.2.0 | A katalógus minden alkalmazást nyilvántart (demók, DLC-k, modok …) áruházi adatokkal és statisztikaablakkal | ✅ |
| 1.2.1 | Egy közös változásnapló: a közös változások egyszer leírva | ✅ |
| 1.2.2 | A telefonpárosítás a Windowsszal titkosítva, egyszeri kódok, a PC újra megtalálása, saját TOTP-jelszó, az alkalmazás kezdőképernyője | ✅ |
| 1.2.3 | Flutter-javítás: a régi beállítások titkosítása már nem akasztja meg a config.json fájlt | ✅ |
| 1.2.4 | Egyetlen animált windowsos telepítő mindkét programhoz (x64/ARM64), az egyes fájlok egy ZIP-ben | ✅ |
| 1.2.5 | Frissítés másodpercek alatt telepítő nélkül: letöltés a háttérben, egy kattintás, a futó játékok mennek tovább | ✅ |
| 1.2.6 | Flutter program Linuxon és macOS-en, egy-egy telepítő Linuxra (.run) és macOS-re (.dmg) | ✅ |
| 1.2.7 | A Steam-bejelentkezés túléli a frissítéseket, a bejelentkezési ablak bezárása már nem ragasztja be a gombot | ✅ |
| 1.2.8 | A Steam-profil ellenőrzése újra az egész katalógust lefedi (előbb a számok, a 429 lassít) | ✅ |
| 1.2.9 | A Steam saját steamclient64.dll fájlja mindenhol az alapértelmezett (a játék DLL-je = hibakeresési lehetőség) | ✅ |
| 1.3.0 | Minden telepítés megnevezi a verzióját, nincs több hézag | ✅ |
| 1.3.1 | Minden gyorsítótár egyetlen SQLite-fájlban (steam_cache.db), kezelés a beállításokban | ✅ |
| 1.3.2 | Az 1.3.1 teljes windowsos kiadása (Flutter tesztek Windowson is) | ✅ |
| 1.3.3 | Mindig a legújabb SQLite mindkét programban, a verzió látszik a gyorsítótár kezelésénél | ✅ |
| 1.3.4 | A gyorsítótár kezelése élő és pontos, a Free Packages gyorsítótára minden fajtával | ✅ |
| 1.3.5 | Előzetes windowsos telepítő minden pull requesthez (kipróbálás a kiadás előtt) | ✅ |
| 1.3.6 | Minden titok AES-256 titkosítása minden rendszeren + költöztető csomag (Argon2id) | ✅ |
| 1.3.7 | Statisztika- és teljesítményszerkesztő (értékek szerkesztése, mint a SAM/SGI, biztonsági mentések, 20 beállítás) | ✅ |
| 1.3.8 | Pörgetési időzítések: mikor melyik funkció futhat (szabályok, funkciónként, időszak) | ✅ |
| 1.3.9 | Mentési helyek a Steam-felhőn túl a Ludusavi-adatbázisból | ✅ |
| 1.4.0 | A Python felülete 17 nyelven, követi a rendszer nyelvét | ✅ |
| 1.4.1 | Mentésszerkesztő (JSON/INI/XML/plist/SQLite/beállításjegyzék/hex, biztonsági mentés minden módosítás előtt, 22 beállítás) | ✅ |
| 1.4.2 | Natív iPhone-alkalmazás Liquid Glass kinézettel (iOS 26), új alkalmazásikonok, 26 megjelenési beállítás | ✅ |
| 1.4.3 | A Flutter felülete 17 nyelven, követi a rendszer nyelvét | ✅ |
| 1.4.4 | Javítás: a Python ablaka lefagyott a „Frissítés keresése” gombra | ✅ |
| 1.4.5 | Javítás: a Free Packages már nem sorolja fel a meg nem jelent („Hamarosan”) játékokat | ✅ |
| 1.4.6 | A gyorsítótár és a Steam-katalógus egy helyen, a profilellenőrzés már nem kezdi elölről a könyvtárral | ✅ |
| 1.4.7 | Saját Játékállások lap: keresés az egész könyvtárban, szerkesztés, biztonsági mentés vagy megnyitás egy kattintással; jobb kattintás → Mentés szerkesztése | ✅ |
| 1.4.8 | Javítás: az egérgörgő egy párbeszédablak mögött az ablakot is görgette | ✅ |
| 1.4.9 | Áruházi keresés lap: az egész Steam-katalógus, szűrők, kész keresések, a meglévő játékok elrejtése | ✅ |
| 1.5.0 | A frissítési ablak a közös változásokat is mutatja; egykattintásos frissítés a minden felhasználónak szóló telepítéseknél | ✅ |
| 1.5.1 | Free Packages: finom szűrő értékelés, címkék és nyelv szerint, játéktesztek, szünet, amíg játszol | ✅ |
| 1.5.2 | A pörgetés szünetel, amíg egy másik eszközön (pl. Steam Decken) játszol | ✅ |
| 1.5.3 | A gyűjtemények szabályok szerint maguktól megtelnek (demók, 100%, műfaj, címkék, értékelés …), előnézettel és biztonsági mentéssel | ✅ |
| 1.5.4 | A feloldás tempója, mint egy végigjátszásnál: sorrend és szünetek a világszintű arányokból vagy egy barát nyilvános profiljából | ✅ |
| 1.5.5 | Parancssor és kiszolgálómód ablak nélkül, valamint egy Docker-kép Steammel | ✅ |
| 1.5.6 | MI-asszisztensek a Flutter programban is; valódi Claude-bővítmény minden kiadásban; csatlakoztató ablak lámpákkal | ✅ |
| 1.5.7 | Mentések érthető szavakkal, csalásmenü 20 játékhoz, modok a saját GitHub-tárhelyükről (csak offline játékok) | ✅ |
| 1.5.8 | Új Python-ablak (Qt) dizájnokkal, futófénnyel és sima görgetéssel; a klasszikus ablak megmarad | ✅ |
| 1.5.9 | Váltás a saját Steam-fiókjaid között jelszó nélkül; minden fiók saját listákkal és beállításokkal | ✅ |
| 1.6.0 | Egyetlen animált telepítő Linuxra: mindkét program, x86_64 és ARM64 egy fájlban | ✅ |
| 1.6.1 | Játékkártyák, raktár és Közösségi Piac egy ablakban: árak, drágakőértékek, hiányzó kártyák, eladás csak az igened után | ✅ |
| 1.6.2 | Steam-eseménysegéd: mit ad ingyen a leárazás, mi van még hátra, időpontok és emlékeztetők; kérésre a felfedezési lista | ✅ |
| 1.6.3 | Képernyőképek kezelése (biztonsági mentés, visszaállítás, exportálás, hozzáadás) és Műhely-fájlok, az eltávolított játékok maradékaival együtt | ✅ |
| 1.6.4 | Pörgetési cél: „ameddig az embereknek a végigjátszáshoz kell” (IGDB vagy saját idők), külön könyvtároszloppal | ✅ |
| 1.6.5 | A leggyorsabb 100% a könyvtáradban, útmutatókeresés minden teljesítményhez, grafikon a feloldásaidról | ✅ |
| 1.6.6 | A teljesítmények szabad helyeit használja a játékidő | ✅ |
| 1.6.7 | Flutter program: frissítés után azonnal használható, a futó játékok láthatók maradnak, az ablak a megfelelő monitoron nyílik | ✅ |
| 1.6.8 | A hiányzó játékképek pótlása a Steamről és a SteamGridDB-ről, képek a Python könyvtárlistájában | ✅ |
| 1.6.9 | Steam-család: kölcsönzött játékok a tulajdonosukkal és óvatos szabályok a pörgetésükhöz | ✅ |
| 1.7.0 | Az összes új funkció együtt kipróbálva: közös helyek, kis ablakok és bent maradt német szövegek javítva | ✅ |
| 1.7.1 | Frissítési ablak a teljes változásnaplóval a te nyelveden; a befejezetlen kiadások kimaradnak | ✅ |
| 1.7.2 | Új ablak: sima görgetés, szűrők várakozás nélkül, előre beolvasott képek; a játékok ablakváltáskor is futnak tovább | ✅ |
| 1.7.3 | A Setup akkor is frissít, amikor játékok futnak | ✅ |
| 1.7.4 | Az egész Steam áruház képei előre, ha szeretnéd: előbb a méret megmérése, szünet és folytatás | ✅ |
| 1.7.5 | A licenc nélküli játékok ellenőrzöttnek számítanak, és nem maradnak örökre nyitva | ✅ |
| 1.7.6 | Sorszámok minden játéklista bal szélén, csak görgetési segítségként | ✅ |
| 1.7.7 | Automatikus frissítés: ki, csak letöltés vagy önálló telepítés, saját keresési időkkel és Windows-kérdés nélkül | ✅ |
| 1.7.8 | Az áruház képei újra betöltődnek, miután a Steam elköltöztette a képkiszolgálóját, és a hibák a valódi okot írják | ✅ |
| 1.7.9 | Az új ablak rendezett és tömör: saját menüpontok, középre zárt beállítások, nagyítás a listákhoz és az ablakhoz | ✅ |
| 1.8.0 | Az automatikus frissítés már nem vár a Free Packagesre, amely utána ott folytatja, ahol abbahagyta | ✅ |
| 1.8.1 | A Free Packages frissítés után akkor is folytatja, ha a Steam-bejelentkezés nincs elmentve | ✅ |
| 1.8.2 | A játékidő egyszer számít: helyes órák frissítés, leállítás vagy szünet után | ✅ |
| 1.8.3 | Minden mappa egy áttekintésben: mindegyiket saját helyre költöztetheted, biztonságos másolással és összevetéssel | ✅ |
| 1.8.4 | Az új ingyenes csomagok élőben érkeznek a Steam változáslistájából, és a sor elejére kerülnek | ✅ |
| 1.8.5 | A frissítésekről push értesítés jöhet keresés helyett; megszűnt a rögzített keresési időpont | ✅ |
| 1.8.6 | Frissítés után az ablak teljes méretben, a saját monitorán jön vissza, akkor is, ha le volt kicsinyítve | ✅ |
| 1.8.7 | Az óra melletti ikon ott van, amíg a program fut | ✅ |
| 1.8.8 | Push üzenetek a telefonra, zárt alkalmazásnál is, és riasztás, ha a PC elnémul | ✅ |
| 1.8.9 | Kártyapiac: legmagasabb vételi ajánlat, új árak a saját hirdetésekhez, bónuszcsomagok készítése és kinyitása, megjavított közösségi bejelentkezés | ✅ |
| 1.9.0 | Végigjátszási idő, Steam Deck és ProtonDB az áruházi keresésben és a gyűjtemények szabályaiban, „Mesterien teljesített” és „Félbehagyott” sablon | ✅ |
| 1.9.1 | A kitűzők mutatják, mely hiányzó kártyák vannak készleten a SteamCardExchange botjánál, hivatkozással (csereajánlatot nem küld) | ✅ |
| 1.9.2 | Steam Deck: egy Decky-bővítmény játékmódban mutatja a pörgetés állapotát, és indítja vagy leállítja a PC-t | ✅ |
| 1.9.3 | A raktár önálló oldalként: szűrd, védd, és add el mindazt, amit sosem használsz | ✅ |
| 1.9.4 | Botlódrót: az alkalmazás magától észreveszi, ha a Steam nem ír jóvá játékidőt, vagy más órákat mutat | ✅ |
| 1.9.5 | Ranglistavadász a statisztikai oldalon: összes játékidő, élő visszaszámlálás a következő célig, saját rang | ✅ |
| 1.9.6 | Minden reggel jelentés a telefonodon: órák, új ingyenes játékok, teljesítmények és hibák tegnap óta | ✅ |
| 1.9.7 | Az egyik gomb mindent leállít, a másik végleg be is zárja a programot | ✅ |
| 1.9.8 | Évvisszatekintő: a PC-d személyi aktája órákkal, műszakokkal és munkáltatói ajánlással, kizárólag rögzített adatokból | ✅ |
| 1.9.9 | Figyelmeztetés, ha te magad indítod el a 33. játékot; egy pörgő játék helyet adhat | ✅ |
| 2.0.0 | A Steam-bejelentkezés időben megújul; ha mégis lejár, csak a Free Packages vár | ✅ |
| 2.0.1 | A ranglistavadász a klasszikus ablakban is, mindenhol ugyanaz az összes játékidő, a Steam korlátja a te nyelveden elmagyarázva | ✅ |
| 2.0.2 | Sokkal kevesebb memória: a Steam-katalógus csak egyszer van a RAM-ban, vagy ha szeretnéd, csak az aktív része | ✅ |
| 2.0.3 | Steam-bejelentkezés a telefonról: egy koppintás megnyitja a Steam alkalmazást, a Free Packages megy tovább | ✅ |
| 2.0.4 | Gyorsabban induló Python-program: előbb az ablak, az áttekintés és a futó játékok, a többi egymás után | ✅ |
| 2.0.5 | iPhone-alkalmazás: minden kártya és minden játék oldalt nyit, iOS 27 kinézet, élő tevékenység, widgetek, Siri; ugyanezek az oldalak Androidon | ✅ |
| 2.0.6 | Az iPhone-alkalmazás neve mostantól *Idle Remote*, demó PC nélkül, előkészítve a TestFlighthoz és az AltStore PAL-hoz | ✅ |
| 2.0.7 | A Python-program sima új ablaka: a dizájnok, oldalak és listák azonnal reagálnak, a futó játékok zöldek | ✅ |
| 2.0.8 | Lejátszási listák akár 32 kedvenc játékkal, amelyek addig futnak, amíg le nem állítod őket, és külön mód csak a fizetős játékokhoz | ✅ |
| 2.0.9 | PC-világítás (RGB): a billentyűzet, az egér és a ventilátorok az ablak futófényét mutatják | ✅ |
| 2.1.0 | Játékidőlista Összes, Nyitott, Kész és Kihagyva lappal, mindig élőben | ✅ |
| 2.1.1 | Olcsó játékcsomagok keresése az áruházban az új játékonkénti árral, és a megjelölt játékok együtt kerülnek a Steam kosárba | ✅ |
| 2.1.2 | Steam Ladder a ranglistavadászban: a helyezésed a világban, a régióban és az országban, és hogy kit előzöl meg következőnek | ✅ |
| 2.1.3 | Mappák költöztetése: a sáv végig mozog; a felugró ablakok ott nyílnak, ahol a program van; a teljes változásnapló internet nélkül is megvan | ✅ |
| 2.1.4 | Egyetlen képtár minden ablakhoz; a játéklista, a kívánságlista, a raktár és az árak indulás után azonnal ott vannak; minden gyorsítótár egy táblázatban | ✅ |
| 2.1.5 | Régi adatmappa csatlakoztatása új Windows után: felismeri és összefésüli, semmit nem ír felül | ✅ |
| 2.1.6 | Telefonos távirányító útközben VPN nélkül: a saját ingyenes Cloudflare-fiókodban lévő postafiókon át; a Tailscale választható marad, lépésenkénti segítséggel | ✅ |
| 2.1.7 | A pörgő játékok maguktól helyet adnak, ha elindítasz egyet, így marad a 32; frissítés után sincs 33 játék | ✅ |
| 2.1.8 | A teljesítményeket futás közben egyszer számolja; a játékidő és az állapotsor a nyitott nézetet követi; a klasszikus ablak akadás nélkül rajzol | ✅ |
| 2.1.9 | Csomagkatalógus: a Steam összes csomagja a gyorsítótár adatbázisában, a Steam változáslistája frissen tartja | ✅ |
| 2.2.0 | A változásnapló ablaka: a befejezetlen verziók jelölve vannak, és minden régebbi verzió visszahozható | ✅ |
| 2.2.1 | Táblázat a Teljesítmények lapon: könyvtár, ingyenes csomagok és a Steam összes játéka, mindegyiknél azzal, amit a Steam-profil számol | ✅ |
| 2.2.2 | Telefonos távirányító: a címlista elárulja, hogyan illik bele a Cloudflare, és hogy be van-e állítva | ✅ |
| 2.2.3 | Telefonos távirányító: egy kártya otthonra és útközbenre, állandó cím, és hogy melyik út van használatban | ✅ |
| 2.2.4 | Telefonos alkalmazás: egyenesen a fő PC-vel nyílik, az áttekintés kikapcsolható, a kapcsolat útja látszik | ✅ |
| 2.2.5 | Új README: jelvények, alkalmazásikon és képek | ✅ |
| 2.2.6 | Telefonos alkalmazás: ping gomb a PC-ig és vissza mért ezredmásodpercekkel, változásnapló az alkalmazás verziójára koppintva | ✅ |
| 2.2.7 | Közös helyek: a céljától legtávolabbi játék szünetel, a majdnem kész pedig újraindítás után már nem vár | ✅ |
| 2.2.8 | Egyetlen ablak a PC-s programhoz, a Qt-s; a klasszikus ablak és a PC-s Flutter program búcsúkiadást kap | ✅ |
| 2.2.9 | Egyetlen program a PC-re, 1. rész: a Flutter program már nem épül | ✅ |
| 2.3.0 | Egyetlen program a PC-re, 2. rész: a forráskód eltávolítva | ✅ |
| 2.3.1 | Egyetlen program a PC-re, 3. rész: a maradék eltávolítva | ✅ |
| 2.3.2 | Egyetlen program a PC-re: a Flutter program már nincs benne, a telefonos alkalmazások maradnak | ✅ |
| 2.3.3 | Ping-előzmények: a PC minden mérést megőriz, mindkét irányban, és a telefonos alkalmazás megmutatja | ✅ |
| 2.3.4 | Új képek a README-ben: egyetlen program a PC-re | ✅ |
| 2.3.5 | Frissítések szem előtt: gombok a címsorban, Windows-értesítés visszaszámlálással, és kártya, amíg az ablak nincs elöl | ✅ |
| 2.3.6 | Hibák a hétköznapokból: használatban lévő fájlok, a Steam által elutasított játékok és a piaci bejelentkezés | ✅ |
| 2.3.7 | Értesítések egyenesen a telefonos alkalmazásból, ntfy nélkül: Androidon azonnal, iPhone-ra előkészítve | ✅ |
| 2.3.8 | A raktár végleg megőrizve: tartalom, árak, ártörténet, és ha szeretnéd, az egész Steam Piac | ✅ |
| 2.3.9 | Az ablak már nem fagy le a változásnapló megnyitásakor | ✅ |
| 2.4.0 | Minden raktári tárgy története: mennyi volt belőle, mennyibe került, és mikor | ✅ |
| 2.4.1 | Csak két név marad: asztali alkalmazás és telefonos alkalmazás | ✅ |
| 2.4.2 | Az ablak már nem fagy le a raktár betöltésekor; a Steam Piac elárulja, mire vár | ✅ |
| 2.4.3 | Az egész alkalmazás összes gyorsítótár-beállítása rendezve, egy helyen a beállításokban | ✅ |
| 2.4.4 | Ha szeretnéd, a Steam Piac minden tárgyának ártörténete, külön frissítési időközzel a saját tárgyaidhoz és az egész piachoz | ✅ |
| 2.4.5 | Egy hiányzó DLC teljesítményei már nem akasztják meg a futást, és a program megmutatja, melyik DLC rejti a többit, és mennyibe kerül | ✅ |
| 2.4.6 | A Free Packages minden játékhoz megkeresi az ingyenes DLC-ket, és közvetlenül utána hozzáadja őket | ✅ |
| 2.4.7 | A Free Packages újra helyesen számol: nincs több „még be nem töltött” csomag, amely már a listában van | ✅ |
| 2.4.8 | Telefonos alkalmazás: a napló mini terminálként | ✅ |
| 2.4.9 | Ranglistavadász: összevetés csak fizetős játékokkal, élő órák az iPhone-on | ✅ |
| 2.5.0 | Androidos alkalmazás: az alapoktól újraépítve, Pixel-kinézettel | ✅ |
| 2.5.1 | Internetkimaradás: a játékok futnak tovább, utána az alkalmazás összeveti a Steammel, és a telefonon egy tábla mutatja az eredményt | ✅ |
| 2.5.2 | Az androidos alkalmazás magát frissíti, közvetlenül a változásnapló mellett; az iPhone-alkalmazás szól, ha van új verzió | ✅ |
| 2.5.3 | Kevesebb lefagyás: a Free Packages, a raktár és a statisztikák már nem tartják fel az ablakot | ✅ |
| 2.5.4 | Feloldási tempó valódi profilok alapján: több profil, előnézet játékonként, saját profil játékonként, csendes éjszakák | ✅ |
| 2.5.5 | Nem Steames játékok játékállásai, és biztonságosabb mentés a Windows beállításjegyzékében lévő állásokról | ✅ |
| 2.5.6 | Gyors indulás: az ablak megnyílik, amint az áttekintés kész, a többi oldal egy nyugodt pillanatban követi | ✅ |
| 2.5.7 | Telefonok kezelése: lista minden párosított telefonról, jogok egyenként (csak nézés, irányítás, rendszergazda), egyes telefonok kijelentkeztetése | ✅ |
| 2.5.8 | Üzenetküldő a PC és a telefonok között: egyéni és csoportos csevegés, végpontok közötti titkosítással | ✅ |
| 2.5.9 | Teljesítménykészletek sávokkal és saját céllal; a kézi feloldás kihagyja, ami nem érhető el | ✅ |
| 2.6.0 | Hírek a Discordra, a Telegramra, a Home Assistantba vagy saját címre, mindegyik saját üzenetválogatással és próbagombbal | ✅ |
| 2.6.1 | Figyelőlista a Steam Piac tárgyaihoz, árriasztóval a PC-n és a telefonon | ✅ |
| 2.6.2 | Nincs többé ritka összeomlás az ablak nyitásakor vagy zárásakor | ✅ |
| 2.6.3 | iPhone-alkalmazás: az üzenetküldő a demóban is működik, és szól, ha a kulcskarika zárva van | ✅ |
| 2.6.4 | Megmutatja és jelzi az Epic, a GOG és a Prime Gaming ingyenes játékait, a lejárat dátumával és az áruházi oldal hivatkozásával | ✅ |
| 2.6.5 | Felesleges játékkártyák cseréje barátokkal, egyet egyért | ✅ |
| 2.6.6 | Önmegsemmisítő mód: az egész könyvtár egyszerre | ✅ |
| 2.6.7 | Javítva: hibás címek a beállításokban | ✅ |
| 2.6.8 | Évvisszatekintő Steam Visszajátszás oldallal: a Steam saját számai az alkalmazáséi mellett | ✅ |
| 2.6.9 | Javítva: önmegsemmisítő mód Macen | ✅ |
| 2.7.0 | Javítva: egyetlen bejegyzés a Windows tálcáján és Start menüjében | ✅ |
| 2.7.1 | Javítva: a Setup már nem adja fel egy olyan program miatt, amely közben véget ért | ✅ |
| 2.7.2 | Telefon párosítása bárhonnan, mobilneten és bekapcsolt VPN-nel is | ✅ |
| 2.7.3 | Az iPhone a saját nevét mutatja, és a választott tizedesjegyek mindenhol érvényesek | ✅ |
| 2.7.4 | A napló a telefonon élő, és olyan hosszú, amilyenre állítod | ✅ |
| 2.7.5 | Androidos alkalmazás: vissza egy régebbi verzióra, és új név | ✅ |
| 2.7.6 | Összes játékidő akár 20 tizedesjeggyel, egészen attoszekundumokra bontva | ✅ |
| 2.7.7 | Az évvisszatekintő most már a telefonon is megvan | ✅ |
| 2.7.8 | Böngészőbővítmény, amely a Steam oldalain megmutatja, hol tart itt egy játék | ✅ |
| 2.7.9 | A PC ébren marad pörgetés közben, és elalhat, ha minden kész | ✅ |
| 2.8.0 | Egy kocka a saját könyvtáradból sorsolja ki, mivel játszol ma | ✅ |
| 2.8.1 | Megjelenési naptár mutatja, mikor jönnek ki a kívánságlistád játékai | ✅ |
| 2.8.2 | Telefonos alkalmazás: az Android 7.0 újra eléri a GitHubot | ✅ |
| 2.8.3 | Telefonos alkalmazás: a napló betöltése már nem szakad meg | ✅ |
| 2.8.4 | Ranglistavadász: egyszerű visszaszámlálások, második cél és az összeg napokban | ✅ |
| 2.8.5 | Internetkimaradások kipipálása, későbbi visszakeresése és az összes IP-cím | ✅ |
| 2.8.6 | Botlódrót: mennyi hiányzik, miért, és hogyan javítható | ✅ |
| 2.8.7 | Telefonos alkalmazás: az androidos telefonok mutatják a típusukat | ✅ |
| 2.8.8 | Egy telefon behozhat egy másikat | ✅ |
| 2.8.9 | Telefonos távirányító: minden egyetlen áttekinthető oldalon, egyetlen QR-kóddal | ✅ |
| 2.9.0 | Androidos alkalmazás: demó PC nélkül, készen a Google Playre | ✅ |
| 2.9.1 | Beállítási segéd: lépésről lépésre a legfontosabb beállításokon át | ✅ |
| 2.9.2 | Ranglistavadász: minden következő helyezés, messze a 100. hely alatt is | ✅ |
| 2.9.3 | Telefonos alkalmazás: a hosszú értékek már nem nyomják össze a szöveget | ✅ |
| 2.9.4 | Telefonlista: milyen régi az Android biztonsági frissítése? | ✅ |
| 2.9.5 | Üzenetküldő: ugyanazok a beállítások minden eszközön | ✅ |
| 2.9.6 | Értesítések: egy üzenet 29 helyett, és rendezettebb beállítások | ✅ |
| 2.9.7 | Ugyanazok a beállítások minden eszközön, nem csak az üzenetküldőben | ✅ |
| 2.9.8 | A program beállításai a telefonon | ✅ |
| 2.9.9 | Telefonos alkalmazás: a demó már nem keveredik az igazi PC-ddel | ✅ |
| 3.0.0 | A Steam Ladder újbóli lekérdezése egy koppintással, a telefonon és a PC-n | ✅ |
| 3.0.1 | Ranglistavadász: helyezések és órák egy listában, a számkártyák pedig felül | ✅ |
| 3.0.2 | Önmegsemmisítő mód: telepített játékok igaziból, és telefonról nem indítható | ✅ |
| 3.0.3 | Az ingyenes és a fizetős játékok egymás után pörögnek, és te választod az első listát | ✅ |
| 3.0.4 | Az összes nyitott játékkártya egy menetben, üzenettel, ha megérkezett egy kártya | ✅ |
| 3.0.5 | Egyforma méretű listák minden módban, és csak egész sorok | ✅ |
| 3.0.6 | Egy szám minden változáshoz, és egy oldal a segítséghez és a kapcsolathoz | ✅ |
| 3.0.7 | Kis ünneplés, ha az összes játékidőd eléri a célt, a PC-n és a telefonon | ✅ |
| 3.0.8 | Felzárkózási kalkulátor egy játék játékidő-ranglistájához | ✅ |
| 3.0.9 | Mennyi áramba kerül a pörgetés | ✅ |
| 3.1.0 | Android: widget a kezdőképernyőre | ✅ |
| 3.1.1 | Mondd meg a PC-dnek, mit tegyen: hangparancsok a telefonos alkalmazásban | ✅ |
| 3.1.2 | Hasonlítsd össze a játékidődet a Steam-barátaidéval | ✅ |
| 3.1.3 | iPhone: a widget utoléri az androidosat | ✅ |
| 3.1.4 | Az androidos és az iPhone-alkalmazás egy szinten | ✅ |
| 3.1.5 | A telefon beállításai új sorrendben, mindenhol ugyanúgy az első perctől | ✅ |
| 3.1.6 | Mentés gomb ahelyett, hogy minden azonnal megváltozna | ✅ |
| 3.1.7 | A játékidő építőkockákból áll össze, saját oldalon | ✅ |
| 3.1.8 | Biztonsági jelzések átnézve, rések bezárva | ✅ |
| 3.1.9 | Javítások a játékidőtervekhez és a telefonos alkalmazásokhoz | ✅ |
| 3.2.0 | Elveszett 100%: befejezett játékok, amelyek új teljesítményeket kaptak | ✅ |
| 3.2.1 | Hasonlítsd össze a játékidődet a barátaiddal a telefonon is | ✅ |
| 3.2.2 | Egyes játékok elrejtése minden listából | ✅ |
| 3.2.3 | Böngészőbővítmény: ár és legalacsonyabb ár az áruházi oldalakon | ✅ |
| 3.2.4 | Hírek és frissítési jegyzetek a saját játékaidhoz | ✅ |
| 3.2.5 | Add el az egész raktárt a saját tempódban | ✅ |
| 3.2.6 | Hasonlítsd össze a teljesítményeidet a Steam-barátaidéval | ✅ |
| 3.2.7 | Hiányzó játékkártyák vásárlása egyetlen csomagban | ✅ |
| 3.2.8 | Javítások az eladáshoz, a barátokhoz, a hírekhez és az elrejtett játékokhoz | ✅ |
| 3.2.9 | Láthatatlan a barátoknak | ✅ |
| 3.3.0 | Kifizetett árak | ✅ |
| 3.3.1 | Kártyafigyelő | ✅ |
| 3.3.2 | Javítások a Kártyafigyelőhöz, a leállításhoz és a fiókváltáshoz | ✅ |
| 3.3.3 | Kívánt árak a kívánságlistádhoz | ✅ |
| 3.3.4 | Maguktól mentett játékállások | ✅ |
| 3.3.5 | A Steam-szinted és a legolcsóbb út felfelé | ✅ |
| 3.3.6 | Biztonságosabb mentés a játékállásokról, javítások a kívánt árakhoz és a Steam-szinthez | ✅ |
| 3.3.7 | A Steam-ellenőrzés észreveszi, ha a Steam megváltoztat valamit | ✅ |
| 3.3.8 | A képernyőképek maguktól a saját mappádba másolódnak | ✅ |
| 3.3.9 | Biztonságosabb képernyőkép-másolás és kíméletesebb Steam-ellenőrzés | ✅ |
| 3.4.0 | Mely játékok mehetnek, ha megtelt egy meghajtó | ✅ |
| 3.4.1 | Napló arról, amivel tényleg játszottál | ✅ |
| 3.4.2 | A „Helyfelszabadítás” és a „Játéknapló” ugyanazt mondja, és semmi sem tűnik el kérdés nélkül | ✅ |
| 3.4.3 | Trófeaszekrény a legritkább teljesítményeiddel | ✅ |
| 3.4.4 | Dolgozd le a szégyenkupacodat | ✅ |
| 3.4.5 | A „Trófeaszekrény” a teljesítménymód nélkül is megtelik, a „Szégyenkupac” pedig ismeri a valódi tempódat | ✅ |
| 3.4.6 | A Steam letöltései egy pillantásra | ✅ |
| 3.4.7 | Nézd meg, mely játékaidat nem lehet már megvenni | ✅ |
| 3.4.8 | A pörgetés letöltés után mindig visszatér, a „Minden leállítása” pedig minden Steamhez intézett kérdést elér | ✅ |
| 3.4.9 | Nézd meg, mely DLC-k hiányoznak a játékaidhoz, és mennyibe kerülnek | ✅ |
| 3.5.0 | Az összes játékod indítási opcióinak megtekintése, módosítása és visszaállítása | ✅ |
| 3.5.1 | Az indítási opciók épek maradnak, a jelszavak rejtve, és egyetlen DLC sem marad ki | ✅ |
| 3.5.2 | Hányan játszanak éppen a játékaiddal | ✅ |
| 3.5.3 | Nézd meg a Steam-felhődben lévő játékállásokat, és másold őket a PC-dre | ✅ |
| 3.5.4 | A Steam-felhő tényleg átmásolódik, a játékosszámok pedig tudják, mi a szokásos | ✅ |
| 3.5.5 | Saját jegyzetek, értékelések és állapotok minden játékhoz | ✅ |
| 3.5.6 | Más áruházakból származó játékaid összevetve a Steammel | ✅ |
| 3.5.7 | A jegyzetek soha nem íródnak felül, és egyik indítóprogram sem veszíti el a játékait | ✅ |
| 3.5.8 | Programok, amelyek a játékaiddal együtt indulnak és állnak le | ✅ |
| 3.5.9 | Figyeld és mentsd a Műhely-modjaidat | ✅ |
| 3.6.0 | Minden nyelv külön fájl | ✅ |
| 3.6.1 | Válassz betűtípust: 60 jár hozzá, további 1800-nál is több kérésre | ✅ |
| 3.6.2 | A nyelvek maradnak, a kihúzott modok nem vesznek el, a programok megbízhatóan indulnak | ✅ |
| 3.6.3 | Öt új nyelv: indonéz, vietnámi, thai, bengáli és urdu | ✅ |
| 3.6.4 | Böngészőbővítmény: piaci értékek a Steam oldalain | ✅ |
| 3.6.5 | A nyelvek és a betűtípusok csak a saját mappájukban laknak | ✅ |
| 3.6.6 | A betűtípuskocka: néhány percenként, óránként, naponta, hetente vagy havonta más betűtípus | ✅ |
| 3.6.7 | Játékest a Steam-barátaiddal | ✅ |
| 3.6.8 | A csendes frissítés megtartja az asztali parancsikont, a sikertelen Setup pedig szól | ✅ |
| 3.6.9 | Három nyelvjárás: bajor, alnémet és svájci német | ✅ |
| 3.7.0 | A játékest ismeri az új barátokat, a böngésző nyugodtan kérdez, a nyelvjárási rendszerek németet kapnak | ✅ |
| 3.7.1 | Az egész telefonos alkalmazás valós időben | ✅ |
| 3.7.2 | Mindkét idő a telefonon: a mostani játékaidra, és az összes ingyenes csomaggal | ✅ |
| 3.7.3 | A Steam-bejelentkezés a telefonnal újra működik, figyelmeztetéssel a lejárat előtt | ✅ |
| 3.7.4 | Új kezdőoldal a GitHubon, amely egy pillantással olvasható | ✅ |
| 3.7.5 | A Steam-szint és a játékkártyák újra megtalálják a kitűzőidet | ✅ |
| 3.7.6 | Minden lista kitölti az ablakot, bármekkora is | ✅ |
| 3.7.7 | A teljes képernyőből látszik a kiút, és a második indítás nem nyit második programot | ✅ |
| 3.7.8 | Új banner: végtelen csomó acéldrótból | ✅ |
| 3.7.9 | A kezdőoldal jelvényei újra rendben vannak | ✅ |
| 3.8.0 | A banner most már mozog | ✅ |
| 3.8.1 | A nyelvjárások a főoldalról a wikibe költöznek | ✅ |
| 3.8.2 | Új nyelv: spanyol (Latin-Amerika) | ✅ |
| 3.8.3 | Egy elutasított csomag már nem tartja fel az összes többi ingyenes csomagot | ✅ |
| 3.8.4 | Te állítod be, hány véletlen csomagot próbáljon ki elutasítás után | ✅ |
| 3.8.5 | Tizenkét apróság visszatért a régi ablakból | ✅ |
| 3.8.6 | Új nyelv: portugál (Portugália) | ✅ |
| 3.8.7 | Új nyelv: maláj | ✅ |
| 3.8.8 | Új nyelv: cseh | ✅ |
| 3.8.9 | Új nyelv: magyar | ✅ |
| 3.9.0 | Új nyelv: román | ✅ |
| 3.9.1 | Új nyelv: svéd | ✅ |
| 3.9.2 | Új nyelv: görög | ✅ |
| 3.9.3 | Új nyelv: bolgár | ✅ |
| 3.9.4 | Az ablak elérhető marad, amikor a monitorok ki- és bekapcsolnak | ✅ |
| 3.9.5 | Új nyelv: dán | ✅ |
| 3.9.6 | Új nyelv: finn | ✅ |
| 3.9.7 | Új nyelv: norvég (bokmål) | ✅ |
| 3.9.8 | Hiányzó kártyák megvétele: a PC minden szett árát beolvassa | ✅ |
| 3.9.9 | PC-nként csak egy élő tevékenység az iPhone-on | ✅ |
| 4.0.0 | Élő csomó az áttekintésen és új alkalmazásikon | ✅ |
| 4.0.1 | Hiányzó kártyák megvétele: fejezd be a megkezdett szetteket, és nézd meg, mit ad a Steam-szintedhez | ✅ |
| 4.0.2 | A mobilalkalmazás jelzi az új verziókat | ✅ |
| 4.0.3 | A telefon elforgatásakor többé semmi sem vész el | ✅ |
| 4.0.4 | 404: az újdonságok nem találhatók | ✅ |
| 4.0.5 | A program már nem fagy le | ✅ |
| 4.0.6 | A demók kint maradnak, és saját jelölőnégyzetük van | ✅ |
| 4.0.7 | Steam Ladder: kapcsoló a támogatóknak és a teljes ranglista | ✅ |
| 4.0.8 | Új nyelv: horvát | ✅ |
| 4.0.9 | Új nyelv: szlovák | ✅ |
| 4.1.0 | Új nyelv: litván | ✅ |
| 4.1.1 | Új nyelv: szlovén | ✅ |
| 4.1.2 | Új nyelv: lett | ✅ |
| 4.1.3 | Új nyelv: észt | ✅ |
| 4.1.4 | Új nyelv: ír | ✅ |
