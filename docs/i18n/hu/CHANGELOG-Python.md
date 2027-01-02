# Változásnapló – Steam Idle Automation (asztali alkalmazás)

> 🌍 [English](../../CHANGELOG-Python.md) · Magyar

Ha egy verzió itt hiányzik, abban ehhez a programhoz nem volt változás.

## [4.1.4] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Hozzáadva – A demók kint maradnak, és saját jelölőnégyzetük van
- **Alkalmazások, eszközök és demók külön:** mindenhol, ahol eddig együtt lehetett kiválasztani őket, most mindegyiknek saját jelölőnégyzete van. A demók alapból ki vannak kapcsolva, és egy kis megjegyzés jelenik meg, ha valami bekapcsolja őket.
- **Valódi ellenőrzés:** hogy mi demó, azt a Steam saját adatai mondják meg, nem a név. Amíg a demók ki vannak kapcsolva, egyik sem kap játékidőt, bárhogyan is indulna. Azok a címek is várnak, amelyeket a Steam nem sorol be, és látod, hány ilyen van.
- **Ingyenes csomagok:** hozzáadás előtt minden csomagról kiderül, hogy demó-e.
- **Tesztek:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Javítva – A program már nem fagy le
- **Nincs több leállás:** a v4.0.0 óta az élő csomó és a játékképek betöltése örökké várhatott egymásra. Az ablak lefagyott, a processzor közel 100 %-on dolgozott, a telefonos alkalmazás pedig offline-nak hitte a PC-t. Most már egyik sem vár a másikra.
- **Emiatt kapcsolta ki a csomót?** Újra bekapcsolhatja.
- **Tesztek:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Hozzáadva – Hiányzó kártyák megvétele: fejezd be a megkezdett szetteket, és nézd meg, mit ad a Steam-szintedhez
- **Előbb az, ami már elkezdődött:** a lista most csak azt mutatja, ami az egyes szettek következő kitűzőjéhez hiányzik, így a szettenkénti 22 kártyából egy maréknyi marad. A választott kitűzőszintig tartó számítás egy koppintásra van.
- **Rendezés kedved szerint:** legkevesebb hiányzó kártya, legolcsóbb, legtöbbet játszott vagy név szerint, most már a telefonon is.
- **Mit hoz:** az oldal megmondja, hány kitűző és nagyjából mennyi pénz kell a következő Steam-szinthez, és hány XP-t ad együtt az összes nyitott szett. A teljes szetteket és a még ingyen eshető kártyákat külön számolja.
- **Tesztek:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Hozzáadva – Élő csomó az áttekintésen
- **Egy pillantás megmutatja, mi fut:** minden futó játék egy fénypont, amely az acélszálakon vándorol, narancssárga az órákért, kék a teljesítményekért. Zöld pont van úton, amíg ingyenes csomagok kerülnek a fiókba. Amíg fut valami, maga a csomó is ringatózik a térben; ha semmi sem fut, hideg acélként áll, és nem használ számítási teljesítményt.
- **Az újdonság fényként érkezik:** minden új teljesítmény kék fénygyűrűt küld végig az egész csomón, minden új ingyenes csomag zöldet.
- **Te döntesz:** a beállításokban a „Dizájn” alatt a csomó mozoghat, állhat vagy ki is kapcsolható. Kis ablakban a „Most fut” csempére kerül, így a lista egyetlen sort sem veszít.
- **Tesztek:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Javítva – Hiányzó kártyák megvétele: a PC minden szett árát beolvassa
- **Mindet, nem csak az első tízet:** a PC mostantól apránként beolvassa az összes megfelelő szett árát, akár nyitva van a telefon, akár nem. Elég lassan kérdezi a Steamet, ezért egy hosszú lista néhány óráig tart. Újraindítás után ott folytatja, ahol abbahagyta.
- **A régi ár látható marad, dátummal:** korábban hat óra után eltűnt, és újra „ismeretlen ár” lett belőle. A kosár továbbra sem telik meg soha régi árak alapján; a PC előbb újra megkérdezi a Steamet.
- **Látod, hol tart:** a PC és a telefon például ezt mutatja: „120 / 507”, és megmondja, miért hiányzik még egy ár.
- **Tesztek:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Javítva – Az ablak elérhető marad, amikor a monitorok ki- és bekapcsolnak
- **Újra a helyén:** amikor monitorok kapcsolnak ki vagy be, a Windows ide-oda dobálja az ablakot. Körülbelül három másodperccel azután, hogy minden megnyugodott, a program visszateszi oda, ahol volt, ugyanarra a monitorra.
- **A címsor a képernyőn marad:** egyes oldalak a monitornál is magasabbra nyújtották az ablakot, és az felfelé nőtt, amíg a címsort már senki sem érte el. Ezt most már egyik oldal sem teheti meg.
- **A lenyomva tartott F11 egyszer számít:** korábban másodpercenként akár 31-szer váltott a teljes képernyő és az ablak között, és a tálca is vele villogott.
- **Tesztek:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Hozzáadva – Tizenkét apróság visszatért a régi ablakból
- **Kérdez, mielőtt fájna:** a „Bejelentkezési profil törlése” most előbb rákérdez. Ha pedig a Steam-katalógust törlöd, a kérdés előre megmondja, hogy az újbóli betöltés nagyjából fél óra.
- **Szól, ha baj van:** ha a beállításokat nem lehet menteni, egy üzenet kint marad, amíg nem sikerül, a program pedig percenként újra próbálja. A napló most megmondja, mikor megy egy futás készenlétbe, és miért vár még egy indítás az árakra vagy a végigjátszási időkre.
- **Free Packages:** kapcsold ki „A Steam áruházi keresés használata” lehetőséget a „Típusok” alatt, és csak a beillesztett SteamDB-listád kerül sorra. A lista alatt látod, mely sorok vannak a képernyőn.
- **Magyarázatok és egy billentyű:** visszatértek a súgószövegek az indítógombokra, a biztonsági mentésekhez, az áruházi keresésbe és a tálcaikon fölé. A Delete billentyű kivesz egy játékot a lejátszási listából, és a napló megint több változást jegyez fel.
- **Tesztek:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Hozzáadva – Te állítod be, hány véletlen csomagot próbáljon ki elutasítás után
- **Ennyi véletlen csomag próbája elutasítás után:** elutasítás után 1, 2, 3, 5 vagy 10 véletlen csomag dönt, vagy annyi, amennyi kell, amíg egy nem sikerül. Alapból 2. A Beállítások › Free Packages alatt találod.
- **Egy kapcsoló három helyett:** az „Amíg egy nem sikerül” a szünet alatt is tovább próbálkozik, egyre hosszabb, 1–10 perces időközökkel és mindig másik csomaggal. A várakozás alatti régi próbát, annak időközét és a sikertelenség utáni automatikus kihagyást váltja fel.
- **Tesztek:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Javítva – Egy elutasított csomag már nem tartja fel az összes többi ingyenes csomagot
- **Megint halad a sor:** ha a Steam elutasított egy csomagot, a program másodszor is megkérdezte az okát, egy bejelentkezési oldalon kötött ki, és azt a Steam aktiválási korlátjának vélte. Most a Steam első válasza számít. Elutasítás után két véletlen csomag dönt: ha az egyik átmegy, csak az elutasított csomag esik ki; ha nem, a program szünetet tart. Minden próba másokat sorsol.
- **Visszatértek a Steam saját szavai:** a csomag azt mutatja, amit a Steam valóban mondott. Ha hiányzik az alaptermék, a csomag azonnal a „Kihagyva” közé kerül, szünet nélkül.
- **Tesztek:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Javítva – A teljes képernyőnek látható kijárata van, és a második indítás nem nyit második programot
- **Ajtó kilinccsel:** F11 után a teljes méret gomb csak a teljes képernyő és a teljes méret között váltott. Most a címsorban ott áll: „Kilépés a teljes képernyőből”. Az Esc, a dupla kattintás, a teljes méret gomb és a címsor húzása is kivezet, vissza a korábbi méretbe.
- **Egy is elég:** ha a program már fut, egy újabb indítás előrehozza az ablakát, ahelyett hogy egy második programot nyitna, amely ugyanazokat a játékokat még egyszer elindítja. Ha épp bezárul, az új megvárja. A napló most megmondja, ki indította, és hogyan változik az ablak.
- **Nem zsugorodik többé:** egy teljes méretben bezárt ablak minden indításkor körülbelül 16 képpontot veszített. Most megtartja a méretét.
- **Tesztek:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Módosítva – Minden lista kitölti az ablakot, bármekkora is
- **Nincs több holt tér:** minden nagy lista az alsó szélig ér, a Játékidő, a Teljesítmények, a Free Packages és minden más oldalon, minden ablakméretben. Eddig a legzsúfoltabb oldal szabta meg a többi magasságát, és alattuk parlag terült el.
- **A nagyítás belül marad:** a nagyobb vagy kisebb csak a sorokat, a szöveget és a képeket változtatja. A lista kerete nem mozdul. A sorok továbbra sincsenek soha félbevágva.
- **Három lehetőséggel kevesebb:** az azonos magasság, az, hogy mely listák osztoznak rajta, és a rögzített sorszám megszűnt. A régi értékeknek a beállításaidban már nincs hatásuk.
- **Tesztek:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Javítva – A csendes frissítés megtartja az asztali parancsikont, a sikertelen Setup pedig szól
- **Az asztalod marad, ahogy van:** ha a windowsos Setup ablak nélkül fut, például szkriptből vagy csomagkezelőből, a frissítés már nem törli az asztali parancsikont. Az sem jön vissza, amelyet te magad töröltél. A programon belüli frissítéseknek soha nem volt ilyen hibájuk.
- **A kudarcot kudarcnak hívja:** ha a telepítés nem sikerül, az ablak nélküli windowsos Setup most hibakóddal ér véget, nem jelent sikert. A linuxos Setup ablaka ugyanezt teszi.

- **Tesztek:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Hozzáadva – A betűkocka: másik betűtípus néhány percenként, óránként, naponként, hetenként vagy havonként
- **Meglepetés menetrend szerint:** a „Betűtípusok” alatt a „Betűtípus véletlenszerű váltása” lehetőséggel az ablak 20 percenként, 3 naponként vagy havonta egyszer új betűtípust húz, ahogy szeretnéd. Ki van kapcsolva, amíg be nem kapcsolod.
- **A te szabályaid:** válaszd ki, mely betűtípusok vesznek részt (a beépítettek, a kedvencek, az ezen a PC-n lévők vagy mind), milyen fajták, és hogy minden változzon-e, csak a címek, vagy minden rész külön. Egy betűtípus sem jön kétszer, amíg mindegyik sorra nem került.
- **Mindig van visszaút:** a „Vissza a betűtípusomat” az üzenetben, a tálcaikon menüjében vagy a Ctrl+Shift+F azonnal visszahozza a sajátodat. Ezek a gombok mindig a szokásos betűtípussal íródnak, akkor is, ha a kocka hieroglifákat dobott.
- **Nem zavar:** csak olyan betűtípusok vesznek részt, amelyekkel leírható a nyelved, semmi sem töltődik le az internetről, és a váltás vár, amíg gépelsz, görgetsz vagy egy kérdésre válaszolsz. A pörgetés semmit sem vesz észre belőle.
- **Próbáld ki a saját szövegeddel:** a „Betűtípusok” alatt a próbaszöveged a lista minden sorában megjelenhet („A listában is”), kész mintákkal a betűkhöz és az összetéveszthető jelekhez, mint a 0 és az O. A legjobbakat jelöld meg csillaggal.
- **Saját oldalak:** a beállítások végén most a „Betűtípusok” és alatta a „Nyelvek” áll. A nyelveket ott helyben töltheted le és távolíthatod el, másik ablak nélkül, a nyelvjárások pedig saját listát kapnak.

- **Tesztek:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Hozzáadva – A nyelvek és betűtípusok csak a mappáikban laknak
- **Bedobod, és ott van:** tegyél egy nyelvi fájlt a `languages`, vagy egy betűtípust a `fonts` mappába, és a következő indítás után választhatod. Töröld, és eltűnt. Mást nem kell módosítani.
- **Ha hiányzik, nincs dráma:** ami hibás vagy nincs ott, azt szó nélkül átugorja, csak a napló jegyzi fel. Ha a választott nyelv hiányzik, a program angolul beszél, vagy bármelyik talált nyelven; ha a betűtípus hiányzik, a szokásosat veszi. Akkor is elindul, ha mindkét mappa üres.
- **Minden fájl magáért beszél:** egy nyelvi fájl maga mondja meg a nevét, az írásirányát és a számformátumát. A központi lista megszűnt, így egyetlen fájl nem gáncsolja el a többit.
- **A saját fájljaid megmaradnak:** a Setup, a frissítések és a letöltés békén hagyja őket. Ha a program egyik nyelvi fájlját módosítottad, a változatod az adatmappában megmarad, mielőtt egy frissítés lecseréli.
- **Egyenesen a mappába:** a „Nyelvek kezelése” ablakban új gomb van: „Mappa megnyitása”. A nyelvek most ábécérendben vannak, elöl az angollal.

- **Tesztek:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Hozzáadva – Böngészőbővítmény: piaci értékek a Steam oldalain
- **Mennyit érnek a dolgok:** a piaci keresésben és a raktáradban minden tárgyon egy kis jelzés mutatja, mennyit kapnál érte a díjak után, és hány van belőle. Az értékek abból jönnek, amit a program már tud, így egy teli oldal egyetlen kérdésébe sem kerül a Steamnek. A „≈” az egész piac listájából vett közelítő értéket jelöli.
- **Az a tárgy, amelynek nyitva van az oldala:** ár, mennyit kapsz a díjak után, hány van belőle, a változás 30 nap és egy év alatt, az elmúlt év sávja és az utolsó 24 óra eladásai.
- **A raktárad:** a raktár oldala mutatja, hány tárgyad van, és mennyit hoznak a díjak után.
- **Kitűzők:** egy kitűző oldalán egy kattintás lekérdezi, mennyibe kerülnek a következő szinthez és a legmagasabb szinthez hiányzó kártyák. A következő gomb a Steam saját vásárlási oldalát nyitja meg ezekkel a kártyákkal.
- **Csak nézelődik:** a bővítmény soha nem vesz, nem ad el és nem erősít meg semmit, azt te teszed meg a Steamen. Minden része kikapcsolható, és te választod meg, melyik összeget mutassák a jelzések, és milyen összegtől jelenjenek meg.

- **Tesztek:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Javítva – A nyelvek megmaradnak, a lecsatlakoztatott modok nem vesznek el, a programok megbízhatóan indulnak
- **A hibás nyelvi fájl félreáll:** a program ekkor a következő jót veszi, hézagok helyett. Egy sikertelen letöltés már nem tartja fel a többit, egy hibát egyszer jelent, nem újra és újra, és a képernyőn lévő nyelv eltávolítása már nem omlasztja össze az ablakot.
- **A „Programok a játékaidhoz” nem akad el:** egy program, amely nem akar elindulni, már nem állítja meg a többit, és amelyik épp bezárul, a következő játékhoz újra elindul. A törölt előzmények törölve maradnak. Linuxon a parancsikonok és egyszerű szkriptek is elindulnak.
- **A lecsatlakoztatott meghajtó nem eltűnés:** a „Műhely-modok” már nem jelenti elveszettnek a modjaidat csak azért, mert egy meghajtó hiányzik. Egyetlen mod, amely nem fér el vagy nem olvasható, már nem szakítja meg a többi másolását.
- **A „Betűtípusok” semmit sem felejt:** az aposztrófot tartalmazó nevű betűtípusok működnek, a lecsatlakoztatott meghajtón lévő betűtípus kijelölve marad, és egy megtelt lemez már nem viszi el a letöltött betűtípusok listáját.
- **A használatban lévő fájl csak használatban van:** ha a „Szégyenkupac”, a „Játéknapló”, a „Steam-letöltések” vagy a játékelőzmények egy pillanatra nem tudják olvasni a fájljukat, már nem tesznek a helyére régebbi mentést. Windowson az ablak ritkábban vár, amíg valami mentődik.

- **Tesztek:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Hozzáadva – Válassz betűtípust: 60 beépítve, több mint 1800 további igény szerint
- **Minden résznek a saját betűje:** a „Megjelenés” → „Betűtípusok” alatt kiválasztod, mivel íródjon a szöveg, a címek, a listák és a kód. Az ablak azonnal megváltozik, és egy kattintás visszahozza a szokásosat.
- **Lista, amely ezrekkel is elbír:** minden név a saját betűtípusával van írva, még mielőtt letöltenéd. Keress és szűrj fajta, származás és írás szerint, és próbáld ki a saját mondatodat bármilyen méretben.
- **Csak azt töltsd le, ami tetszik:** 60 betűcsalád a programmal érkezik. A Google Fonts több mint 1800 ingyenes betűcsaládja egyenként letölthető a „Letöltés” gombbal, mindig ellenőrizve és a licencével együtt.
- **A saját gyűjteményed:** a „Saját mappák” alatt megmutatod a programnak a betűtípusmappáidat. Csak olvassa őket, semmit sem módosít vagy másol bennük.
- **Nincsenek üres dobozok:** amit egy betűtípus nem tud leírni, például arabul, hindiül vagy japánul, azt egy megfelelő másik írja. 19 íráshoz kis Noto-betűtípusok is jönnek, ha a rendszeredben nem lenne.

- **Tesztek:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Javítva – A jegyzetek soha nem íródnak felül, és egyetlen indító sem veszíti el a játékait
- **Senki sem írja felül a jegyzetedet:** mielőtt a „Játékjegyzetek” ment, megnézi, mi van most a fájlban. Ha közben egy másik PC vagy a telefonod módosította a jegyzetet, a program szól, és a szöveged az ablakban marad.
- **Ami bezárult, az el van mentve:** egy jegyzet ablaka csak akkor zárul be, ha a jegyzet tényleg el van mentve. Egy pillanatra foglalt fájl vagy másik Steam-fiók már nem viszi el a szöveget, és az soha nem kerül rossz fiókhoz.
- **Az emlékeztetők jól számolnak:** az alvó mód és az átállított óra már nem rontja el a játékidőt, és az átírt jegyzet újra megjelenik.
- **Egy hibás fájl senkit sem állít meg:** ha egy indítónak van olvashatatlan fájlja, a „Más áruházak játékai” akkor is mindent megmutat a többi fájljából, a maradékot pedig megtartja a legutóbbiból. Eddig az indító összes játéka hiányozhatott.
- **Csak az újdonság újdonság:** egy első alkalommal beolvasott indító, másféle összevetés vagy egy második PC ugyanazzal a mappával már nem küld üzenetet olyan játékokról, amelyek évek óta megvannak.
- **A rejtett rejtve marad:** egy rejtett játék már nem bukkan fel a „Más áruházak játékai” között, ha csak a családi könyvtárból jön, vagy ha a könyvtárad még töltődik. Az órák egy tizedessel látszanak, így a fél óra már nem „0 óra”.

- **Tesztek:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Javítva – A Steam Cloudot tényleg lemásolja, és a játékosszámok tudják, mi a szokásos
- **A másolatok tényleg maguktól jönnek:** aki néhány naponta megnyitotta a „Játékállások a Steam-felhőben” ablakot, mindig tovább tolta az automatikus másolást. Hiba, leállítás vagy a program vége után pedig most néhány óra múlva vagy a következő indításkor folytatja, nem csak napokkal később.
- **Egy hibás oldal senkit sem állít meg:** ha a Steam nem tudja megmutatni egy játék fájljait, az összes többit akkor is lemásolja. Ha pedig a Steam átépíti az oldalát, a program már nem állítja, hogy teljes másolata van.
- **Két fiók, két mappa:** ha egy PC két fiókjának megvan ugyanaz a játék, mindegyik saját mappát kap. Eddig az egyik kiszoríthatta a másik mentéseit a régebbi változatok közül.
- **Furcsa nevek, mély mappák:** az ékezetes vagy szóközös című fájlok is megérkeznek, és a nagyon hosszú útvonalak is Windowson.
- **Nincs végtelen várakozás:** egy soha nem válaszoló hálózati meghajtó már nem tartja ébren a PC-t. Az a játék pedig, amelyet a Steam lekérdezése közben nyitsz meg, most üres lista helyett a fájljait mutatja.
- **A „Játékosszámok” akkor is tanul, ha ritkán néz rá:** öt naponkénti vagy ritkább lekérdezésnél a szokásos szám soha nem derült ki. A válasz nélküli játékok már nem tartják fel az összes többit, és a nulláról felébredő játék legfelül áll.
- **A ki az ki:** ha lekérdezés közben kikapcsolod a „Játékosszámok” lehetőséget, azonnal véget ér. A nagy könyvtárak már nem állítják meg az ablakot mentés közben, és kilépéskor semmi sem vész el.

- **Tesztek:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Javítva – Az indítási opciók épek maradnak, a jelszavak rejtve, és egyetlen DLC sem marad ki
- **A jelszavak a PC-n maradnak:** az „Indítási opciók” most akkor is elrejti őket a telefon elől, ha egyszeres idézőjelben, pontosvessző után vagy egy webcímben állnak.
- **A hozzáadás csak azt adja hozzá, ami hiányzik:** a `-novid -nojoy` sablon már nem írja be kétszer, hogy `-novid`. Az olyan változók, mint a `PROTON_LOG=1`, a legelején maradnak, különben a játék nem indult volna el.
- **Semmi sem törlődik tévedésből:** ha több, eltérő indítási opciójú játékot szerkesztesz, és az üres sornál OK-t nyomsz, mind olyan marad, amilyen volt. Ha kiveszel valamit, az már nem nyúl olyan játékokhoz, amelyekben soha nem volt benne.
- **Azonnal kész:** az indítási opciók a könyvtár betöltése előtt is megnyílnak. Amit magában a Steamben módosítasz, azt akkor is észreveszi, ha egy másik módosítás még várakozik.
- **„A játékaid DLC-i” egy kiszolgálón:** ablak nélkül az oldal mindig azt írta, hogy nincs kapcsolat a Steammel. Most ott is mutatja a DLC-idet.
- **Minden DLC számít:** az 500-nál több DLC-vel rendelkező játékok listája le volt vágva, a Train Simulatornak majdnem 900 van. Több ezer leárazásnál pedig az ablak már nem áll meg másodpercekre.
- **Nincs vaklárma:** ha megváltoztatod az áruház országát, már nem jelenti minden DLC-t új leárazásként. A lekérdezés közben módosított beállítás sem merül többé feledésbe.

- **Tesztek:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Javítva – A pörgetés letöltés után mindig visszajön, és a „Minden leállítása” minden Steam-lekérdezést elér
- **A félreállás mindig véget ér:** ha egy Steam-mappa nem válaszolt többé, például egy kikapcsolt hálózati meghajtó, a pörgetés végleg szünetelhetett. Most mindig az általad megadott leghosszabb idő számít.
- **A „Steam-letöltések” kevesebbet mulaszt el:** a két pillantás között kezdődő és végződő kis frissítés most megjelenik a listában. A figyelmen kívül hagyott játékok akkor is számítanak, amikor a program azt nézi, elfoglalt-e a Steam, és a visszaállított óra már nem zavarja meg a sebességet.
- **A beállítások azonnal hatnak:** a figyelés kikapcsolása a félreállást is befejezi, és nem tartja tovább ébren a PC-t. A lista megőrzési ideje rögtön érvényes, az „Ellenőrzés most” pedig kikapcsolt figyelésnél is megmutatja az eredményét.
- **A „Minden leállítása” mindent elér:** most a „Már nem kapható” lekérdezéseit is leállítja. Egy másik beállítás módosítása már nem indítja el újra a Steam-szinted lekérdezéseit. Fiókváltás közben vagy internet nélkül békén hagyja az áruházat.
- **A „Már nem kapható” kevesebbet kérdez:** ha az áruház kihagy egy játékot a válaszából, legkorábban egy óra múlva kérdezi újra, nem 30 másodpercenként. Azt az áruházat, amely csak néhány játékodat ismeri, már nem nézi megváltozottnak.
- **A feljegyzések megmaradnak:** ha egy játék rövid időre hiányzik a könyvtáradból, 90 napig megőrzi, melyik napon tűnt el az áruházból.

- **Tesztek:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Javítva – A „Trófeaszekrény” a teljesítménymód nélkül is megtelik, és a „Szégyenkupac” ismeri a valódi tempódat
- **A „Trófeaszekrény” már nem marad üres:** csak azokat a játékokat ismerte, amelyek teljesítményeit a teljesítménymód már megszámolta. Most minden játékra rákérdez, a nemrég játszottakra pedig minden alkalommal újra.
- **Az első is számít:** egy játék első teljesítménye, és minden egy most elkezdett játékban, most megjelenik a legújabbak között és az üzenetekben. Korábban csak azoknál a játékoknál, amelyekben már volt egy.
- **Kevesebb vaklárma:** egyetlen játék, amelyről a Steam nem mond semmit, már nem mutatja privátnak a profilodat. Az üres könyvtár nem üríti ki a szekrényt, és egy játék, amelynek ötven teljesítménye 0,0%-os, már nem rejti el a többit.
- **A „Minden leállítása” megmarad:** egy beállítás módosítása már nem indítja el újra a Steam lekérdezését. Amit a leállítás előtt beolvasott, arról még szól.
- **A „Szégyenkupac” külön tartja a fiókokat:** ha a lista beolvasása közben megváltoztatod a SteamID-t, az egyik fiók órái már nem kerülnek a másik feljegyzései közé.
- **Igazabb tempó:** amit Steam Decken vagy másik PC-n játszottál, az most számít a „Szégyenkupacnál”. Az újonnan bevont játékok azonnal megkapják a végigjátszási idejüket, és a lista beolvasása közben beírt idő már nem vész el.

- **Tesztek:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Javítva – A „Helyfelszabadítás” és a „Játéknapló” ugyanazt mondja, és semmi sem tűnik el kérdés nélkül
- **Mindenütt ugyanazok a valódi órák:** a „Helyfelszabadítás”, a „Játéknapló” és a „Mivel játsszak ma?” most ugyanúgy vonja le a pörgetést. A könyvtár betöltése óta pörgetett játéknak korábban túl kevés valódi órája volt, vagy úgy látszott, mintha épp most játszottál volna vele.
- **Előbb játszva, később pörgetve:** a Steam csak az utolsó dátumot őrzi meg. A „Helyfelszabadítás” most a naplótól kérdezi meg, mikor játszottál tényleg, így az ilyen játékot már nem ajánlja érintetlenként.
- **Mindig van előbb kérdés:** a telepített játékok mindkét listája most kérdez, mielőtt bármit küldene a Steamnek, akkor is, ha van biztonsági mentés. A hiányos játékállásmentés már nem számít annak. Utána a Steam maga is rákérdez.
- **A „Minden leállítása” megmarad:** a telefonon nyitva lévő oldal már nem indítja el rögtön újra a beolvasást. A tíz percnél régebbi listát újra beolvassa, amikor ránézel, és az a könyvtár, amelyet a Steam két néven ismer, egyszer számít.
- **A napló** akkor is megtalálja a fiókodat, ha az csak később derül ki, a túl régi meneteket azonnal elhagyja, és a könyvtár betöltése után rögtön megtelik.
- **Telefonok:** az a telefon, amelyik egy oldalt nem láthat, a gombjait sem nyomhatja meg. Ez a „Helyfelszabadítás”, a „Játéknapló”, a játékállások, a képernyőképek, a Steam-szint, a Steam-ellenőrzés, az árak és a kívánságlista oldalára vonatkozik.

- **Tesztek:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Javítva – Biztonságosabb képernyőkép-másolatok és kíméletesebb Steam-ellenőrzés
- **Soha semmit nem cserél le:** a másolat a helye mellé íródik, összeveti az eredetivel, és csak azután kapja meg a nevét. Ha ugyanabban a pillanatban egy másik program tesz oda ilyen nevű fájlt, mindkettő megmarad.
- **Egy rossz kép semmit sem állít meg:** egy olvashatatlan képernyőkép vagy egy játék, amelynek mappája nem fogad fájlokat, már nem tartja fel a többi játék képeit. Ha megtelt a meghajtó, azt most okként megnevezi.
- **A mappa:** „A hiányzók másolása újra” előbb meggyőződik róla, hogy a mappa elérhető, mielőtt bármit elfelejtene. A Steam saját mappáján belüli mappát akkor is felismeri, ha más néven szerepel, például egy hivatkozáson át.
- **A Steam-ellenőrzés kíméletesen kérdez:** bármely két kérés között szünet van. Ha a Steam azt mondja, hogy sok lesz, azt a címet 15 percig békén hagyja, akkor is, ha kézzel indítasz ellenőrzést.
- **A második pillantás** csak arra kérdez rá, ami kétséges volt, nem mindenre újra. A félúton leállított kérdés már nem számít annak, hogy „a Steam megváltoztatott valamit”.
- **A „Minden leállítása”** akkor is leállítva tartja a Steam-ellenőrzést, ha közvetlenül utána módosítod valamelyik beállítását.

- **Tesztek:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Javítva – Játékállások, amelyek biztonságban maradnak
- **Előbb ellenőrzi, aztán számít:** minden kész biztonsági mentést újra elolvas, mielőtt megtartja. Az üres vagy sérült már nem számít mentésnek, és megnevezi azokat a fájlokat, amelyeket nem tudott elolvasni.
- **A visszaállítás mindent vagy semmit:** előbb a mentést ellenőrzi, és a játékállásaidat csak akkor cseréli le, ha minden fájl készen áll. A megtelt lemez már nem hagy ott fél játékállást.
- **Rendrakás:** az épp elkészült mentés mindig megmarad, a hiányos mentések már nem szorítják ki a teljeseket, és egy PC két Steam-fiókja sem szorítja ki egymásét.
- **Kikapcsolás és költözés:** a PC csak akkor alszik el vagy kapcsol ki, ha az imént játszott játékról megvan a mentés, és amíg a mentések mappája új helyre költözik, az új mentések várnak.
- **A „Minden leállítása”** most a kézzel indított mentést is befejezi, az éppen soron lévő játék után. A Steam-szinted leállított lekérdezése fél perccel később már nem indul újra.
- **Kívánt árak:** az ajándékba kapható játékokról szól, az első ár előtt megadott kívánság megtartja az értékét, és országváltás után újra értesülsz az akciókról. A hosszú kívánságlisták minden játéknál megkapják a legalacsonyabb árat.
- **Steam-szint:** ha a Steam weboldalán másik fiók van bejelentkezve, annak a kártyái már nem keverednek a te szinteddel.

- **Tesztek:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Javítva – Ami leállt, az állva marad
- **Kártyafigyelő:** a kézzel vagy a „Minden leállítása” gombbal megállított játékok most tényleg pihennek, amíg újabb kártyák nem jönnek. Korábban a figyelő rögtön újraindíthatta őket.
- **A „Minden leállítása” és a kilépés** most az elveszett 100% ellenőrzését és a kifizetett árak beolvasását is befejezi. A félbeszakadt lekérdezést később pótolja, nem veszi elvégzettnek, és a visszatérítési határidőről szóló üzenet sem vész el többé.
- **Steam-fiók váltása:** az egyik fiók kifizetett árai és nyitott kártyái már nem jelennek meg a másikban, a barátaidnak mutatott állapotod pedig visszaáll, mielőtt a Steam bezárul.
- **Visszatérítési védelem:** ha a kártyafigyelő fiókváltás után folytatja, továbbra is békén hagyja azokat a játékokat, amelyeket visszaadhatsz.
- **Őszinte üzenet:** ha a kártyafigyelő kihagyott játékokat, már nem mondja, hogy minden kártya összegyűlt.

- **Tesztek:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Javítva – Az eladás már nem szakad félbe
- **A raktár eladása:** amíg a tárgyaidat hirdeti, a PC bekapcsolva marad, a frissítések várnak, és kilépés előtt kérdez. Mielőtt Steam-fiókot váltasz, az eladást rendben befejezi.
- **Az eladás hátralévő ideje:** megáll, amíg szünetelteted az eladást, vagy előbb hirdetéseket kell megerősítened. Korábban tovább fogyott.
- **A rejtett játékok kimaradnak az üzenetekből:** a hírek és az elveszett 100% már nem nevezi meg őket, és a gombokon lévő számok egyeznek a listákkal.
- **A barátok teljesítményei:** az óráikat elrejtő barátokat újra teljesen beolvassa, így megjelennek az új teljesítmények. A Steam üres válasza már nem azt jelenti, hogy „nincs teljesítmény”.
- **Hírek:** egy régi bejegyzés visszaállítható olvasatlanra, több ezer bejegyzésnél is.

- **Tesztek:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Javítva – A változásnapló újra a megfelelő szövegeket mutatja
- **Egy régi 5.x-ről váltás után:** a változásnapló ablaka olyan régebbi verziók szövegét mutatta, amelyeknek valaha ugyanaz volt a számuk. A program most magától észreveszi az ilyen maradékokat, és betölti a megfelelő szövegeket. Az automatikus frissítés sem marad kikapcsolva egy ottmaradt feljegyzés miatt.
- **Az „angolul látszik” megjegyzés** most csak azoknál a verzióknál jelenik meg, amelyeknél tényleg van valami angolul.
- **Új gomb: „Törlés és újraépítés”** a verziók listája alatt: csak a változásnapló elmentett szövegeit törli, és újra betölti őket. A beállításokhoz és a játékidőkhöz nem nyúl, és internet nélkül a régi szövegek maradnak.
- **Tesztek:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Hozzáadva – Böngészőbővítmény: ár és legalacsonyabb ár az áruházi oldalakon
- **Ár és legalacsonyabb ár:** egy még meg nem lévő játék áruházi oldalán a doboz mutatja a mai árat, a valaha volt legalacsonyabbat a napjával, és hogy milyen messze vannak egymástól. A legalacsonyabb árnál zöldre vált. Kell hozzá a saját ingyenes IsThereAnyDeal-kulcsod a program árbeállításaiban.
- **Kulcs nélkül:** a doboz a program által látott legalacsonyabb árat mutatja, és azt, mióta figyeli. Nem állítja, hogy ez volt a valaha volt legalacsonyabb.
- **Állítható:** kikapcsolható a programban vagy a bővítményben, megjeleníthető a már meglévő játékoknál is, és megadhatod, a legalacsonyabb árhoz milyen közel váltson zöldre a doboz.
- **Pénznemek:** a złotyban, frankban, kanadai dollárban és sok más pénznemben megadott árakat most felismeri, és nem nézi eurónak vagy amerikai dollárnak.
- **Tesztek:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Javítva – A játékidőtervek már nem akadnak el
- **Blokkok „ahogy a lejátszási lista mondja” beállítással:** ha a lejátszási lista óránkénti árra vagy egy játék végigjátszására célzott, a blokk örökké várt, és semmi sem indult el. Most fut, és a beállítások a hozzá illő lehetőségeket mutatják.
- **Az új cél minden játékra érvényes:** ha megemelted az órákat, tervet váltottál vagy újradobtál, a már végigment játékok „készen” maradtak. Most az új célig folytatják.
- **Régebbi telefonos alkalmazások és a parancssor:** az órák módosítása csak az órákat módosítja. Korábban egy blokkot másfajtává alakíthatott.
- **Ablak nélkül (kiszolgáló):** a telefonról küldött, árcélú terv most azonnal betölti az árait.
- **Felzárkózási kalkulátor:** elfogadja azokat a Steam-hivatkozásokat is, amelyekben „=” van.

- **Tesztek:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Biztonság – Biztonsági jelzések ellenőrizve, rések bezárva
- **Mappák (Linux):** az `XDG_CONFIG_HOME` vagy `XDG_DATA_HOME` változóban lévő relatív útvonalat most figyelmen kívül hagyja, ahogy a szabvány mondja. Korábban a beállítások és a kulcs abba a mappába kerülhettek, ahonnan a program elindult.
- **Kívülről jövő útvonalak:** a rendszerváltozókból vett mappák, a Steam mappája és a Steam-könyvtár most egy közös ellenőrzésen megy át, amely csak teljes útvonalat fogad el. Az adataid ott maradnak, ahol vannak.
- **Bejelentkezési böngésző (Linux, macOS):** bejelentkezés előtt csak ennek a programnak az ottmaradt bejelentkezési böngészőjét zárja be. Korábban egy másik programot is eltalálhatott, amelynek parancsában hasonló útvonal volt.
- **AppImage:** a parancssor csak igazi `.AppImage` fájlból indítja újra magát.
- **Steam Deck-bővítmény:** egy építőeszköz két jelzett rése be van zárva. Maga a bővítmény változatlan.

- **Tesztek:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Hozzáadva – Minden módban egyforma méretű listák, és csak egész sorok
- **Egyetlen méret:** a Játékidő, a Teljesítmények és a Free Packages listája most pontosan egyforma magas, így váltáskor semmi sem ugrik. Ha szeretnéd, ez minden nagy listás oldalra érvényes.
- **Bepattanó nagyítás:** minden fokozat pontosan egy sorral többet vagy kevesebbet mutat, és a sorok kitöltik a listát. Alul már egyetlen sor sincs félbevágva, bármekkora az ablak.
- **Sorról sorra:** a görgetés mindig egész sornál áll meg, most a görgetősáv húzása után is. A lista vége is egész sor.
- **Egy helyen állítható:** *Beállítások → Megjelenés → A listák mérete és az egész sorok*. Ott rögzített sorszámot is választhatsz minden módhoz, a nagyítási fokozatonkénti sorokat és a görgőfokonkénti sorokat.
- **Tesztek:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Módosítva – Ranglistavadász: helyezések és órák egy listában, a számkártyák pedig felül
- **Egy lista kettő helyett:** a következő helyezések és az órákban megadott célok egy listában állnak, órák szerint rendezve. Minden sor egymás mellett mutatja a helyezést és az órákat. Egy olyan célnál, mint a 20 000 óra, azt is látod, melyik helyezéshez vezet (≈ = becsült).
- **Könnyebb végigolvasni:** minden második sor árnyékolt, és az egér alatti sor kiemelkedik. A *Beállítások → Ranglistavadász → A helyezések és célok listájának árnyékolása* sorokat, oszlopokat, mindkettőt vagy egyiket sem kínálja.
- **Előbb az áttekintés:** a címek, a teljes játékidő, a fiókérték és a teljesítmények kártyái most a ranglistavadász fölött állnak. Ez kikapcsolható (*A számkártyák megjelenítése a ranglistavadász fölött*).
- **Jobb becslés:** a gyors vagy lassú emelkedés már nem torzítja a legjobb 100-hoz közeli helyezéseket, és minden sor a lista fölött látható tempót használja.
- **Tesztek:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Hozzáadva – Beállítási segéd: lépésről lépésre a legfontosabb beállításokon át
- **Az első indításkor** egyszerre egy kérdést tesz fel, kilenc rövid lépésben: nyelv, Steam-fiók, játékidő, megjelenés, telefon, MI, képek, és hogy mit tegyen az ablak bezárása. A jó javaslatok már ki vannak választva, vagy „ajánlott” jelzésük van.
- **Semmi sem kötelező:** a „Kihagyás” bármikor bezárja, és később minden módosítható a beállításokban. Akik már használják a programot, azokat nem zavarja. A beállításokban az „Általános” alatt bármikor újra megtalálod.
- **Arab:** a választókörök most jobb oldalon állnak, és a szövegük nincs többé levágva.
- **Tesztek:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Módosítva – Telefonos távirányító: minden egyetlen áttekinthető oldalon, egy QR-kóddal
- **Három lépés fentről lefelé:** kapcsold be, válaszd ki, hol szeretnéd használni a telefont, és párosítsd. A párosított telefonjaid rögtön alatta állnak. Minden ritkán kellő dolog a „Speciális” alatt van.
- **„Csak otthon” vagy „Otthon és útközben”:** a Cloudflare már nem egy második világ a Wi-Fi mellett, hanem ráadás. Otthon minden a Wi-Fi-n át megy tovább.
- **Egy QR-kód kettő helyett:** az oldal mindig azt mutatja, amelyik a választásodhoz illik. Az „Otthon és útközben” lehetőségnél egyszer olvasod be, utána a telefon magától vált a Wi-Fi és a postafiók között.

## [2.8.8] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Módosítva – Ranglistavadász: egyszerű visszaszámlálások, második cél és az összeg napokban
- **Visszaszámlálás csempék nélkül:** a következő célig hátralévő idő most úgy van írva, mint a teljes játékidő, egyetlen egyszerű sorban: 3 nap · 21 óra · 47 perc · 49 mp. Az egész rész tömörebb.
- **Két cél egyszerre:** a következő cél mellett egy második visszaszámlálás fut egy távoli célig, ez 100 000 óra, hacsak nem módosítod (*Beállítások → Ranglistavadász → Második cél mellette, órában*, 0 = ki). Keskeny ablakban a kettő egymás alatt áll.
- **Az összeg napokban:** a teljes játékidő alatt ezt olvasod: „= összesen 730,4 nap”. Ugyanaz az idő átváltva, nem kell hozzáadni. Ha szeretnéd, napokra, órákra, percekre és másodpercekre bontja, vagy kikapcsolható (*A teljes játékidő átváltása napokra alatta*).
- **Tesztek:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Hozzáadva – Böngészőbővítmény, amely a Steam oldalain mutatja, hol tart itt egy játék
- **Doboz a játék oldalán:** az áruházban, a közösségben és a játékkártyáknál látod az órákat, a célt, a teljesítményeket, és hogy fut-e a játék. Egy kattintás elindítja vagy leállítja. Ha rajta van az ingyenes listádon, a doboz megmondja.
- **Kis jelzések a képeken:** a keresésben, a listákban és a kezdőoldalon a könyvtárad minden játéka viseli az óráit. ▶ = fut, ✓ = elérte a célt.
- **Az ikon a böngészőben:** megmutatja, hány játék fut. Kattints rá, és látod őket, egyenként leállíthatod, és elindíthatod vagy leállíthatod a játékidőt.
- **Így jutsz hozzá:** a Beállítások → Böngészőbővítmény → „A bővítmény beállítása” megmutatja a három lépést. Chrome-ban, Edge-ben, Brave-ben, Operában, Vivaldiban és Firefoxban működik. A bővítmény még nincs fent a böngészők áruházaiban, ezért mappából töltöd be; a program frissítése után magától megújul. A Firefox bezáráskor elfelejti.
- **Privát:** csak az ugyanezen a PC-n futó programmal beszél, saját kulccsal. Sem jelszavakat, sem a Steam-bejelentkezésedet nem látja, és teljesítményt sem tud feloldani. Ha szeretnéd, csak nézhet.
- **Tesztek:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Javítva – A Setup már nem adja fel egy rég befejeződött program miatt
- **A maradékok nem állítják meg a Setupot:** a Windows néha a következő újraindításig a listáján tart egy befejeződött programot. A Setup megpróbálta bezárni, nem tudta, és változtatás nélkül leállt. Most észreveszi, hogy a program már véget ért, és folytatja.
- **A kudarc annak is látszik:** az utolsó oldal most keresztet mutat, „Kész” helyett azt írja, hogy „Nem sikerült”, és megmondja az okát és a teendőt.
- **Rövidebb fájlnevek:** a letöltések nevében már nincs benne, hogy „Python-Tkinter”. Csak a két frissítési fájl tartja meg, mert a régebbi verziók ezt keresik. A kiadási oldal nélküle mutatja őket.
- **Az új telepítések** a „Steam Idle Automation” mappába kerülnek. A meglévők ott maradnak, ahol vannak.
- **Tesztek:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Javítva – Egyetlen bejegyzés a Windows tálcáján és Start menüjében
- **Nincs több maradék a tálcabeállításokban:** az olyan bejegyzések, mint a „SteamIdleAutomation.exe.sia-old7”, eltűnnek. A régi ablak frissítéseiből származtak. Más programok bejegyzéseihez nem nyúl.
- **Az ikon bekapcsolva marad:** ha a tálcabeállításokban bekapcsoltad, és a Windows elfelejti, a program újra bekapcsolja. Ha kikapcsolod, kikapcsolva marad. Új beállítás: „Az ikon maradjon bekapcsolva a tálcabeállításokban”.
- **Egyetlen parancsikon, a neve „Steam Idle Automation”:** nincs több „Python/Tkinter” a Start menüben, az asztalon és a telepített alkalmazások között. A telepített példányok maguktól átnevezik magukat. Eltávolítani a telepített alkalmazások között tudod.
- **Tesztek:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Javítva – Önmegsemmisítő mód Macen
- **Visszajött a Mac memóriája:** a piros figyelmeztetés és a napló most Macen is mutatja a szabad és az összes memóriát és a processzor terhelését. Korábban csak egy vonás volt ott, és a „Vészfék” határa soha nem lépett életbe.
- **Összeomlás után:** az alkalmazás most Macen is észreveszi, hogy az egész számítógép indult-e újra, vagy csak az alkalmazás omlott össze.
- **Tesztek:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Hozzáadva – Steam Visszajátszás az Évvisszatekintőben
- **Hatodik oldal: „Steam Visszajátszás”:** az Évvisszatekintő most azt is mutatja, amit maga a Steam számolt: órák, játékok, teljesítmények, egymást követő napok, órák havonta és a legtöbbet játszott játékok, amellett, amit az alkalmazás feljegyzett.
- **Semmi becslés:** a Steam január 1-jétől december 14-éig számol minden eszközödön, az alkalmazás csak azt, amit ezen a PC-n indított. Ezt az oldal meg is mondja. Ha a Steam nem ad számokat, megírja, miért, és egy gomb megnyitja a visszajátszást a Steam saját oldalán.
- **Őszinte megjegyzés:** a beolvasást valódi, nyilvános visszajátszásokkal próbáltuk ki. Privát visszajátszáshoz kell a Steam-bejelentkezésed vagy a webes API-kulcsod; ezt eddig csak utánzott Steammel próbáltuk ki.
- **Tesztek:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Javítva – Hibás címsorok a beállításokban
- **Visszajöttek a helyes nevek:** a „Párosított telefonok” „Ártörténet” néven szerepelt, a „Steam-bejelentkezés a telefonnal” pedig „Lejátszási listák” néven, mindkettő rossz magyarázattal. Az alkalmazás két része ugyanazt a belső nevet használta különböző szövegekre.
- **Nem fordulhat elő újra:** egy új teszt megtalálja a kétszer használt belső neveket.
- **Önmegsemmisítő mód:** ha bezárod a piros figyelmeztetést, az indítókulcsa azonnal eldobódik. Eddig addig élt, amíg az ablak el nem halványult.
- **Tesztek:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Hozzáadva – Felesleges játékkártyák cseréje a barátokkal
- **„Kártyacserék” a raktárban:** az alkalmazás összeveti a felesleges kártyáidat a barátaid nyilvános raktáraival, és egy az egyben cseréket sorol fel, mindig ugyanabból a játékból és ugyanabból a fajtából. Másokat a cserehivatkozásukkal adhatsz hozzá.
- **Csak nézelődik:** az alkalmazás soha nem küld, fogad el vagy erősít meg ajánlatot. Megmutatja a pontos listát, és megnyitja a Steam csereoldalát a böngésződben; az ajánlatot te állítod össze, küldöd el és erősíted meg. A csevegésbe szánt üzenet másolásra kész.
- **„Kártyák cseréje” a beállításokban:** ki mit kaphat, hány példány maradjon, fóliás kártyák, kész kitűzők, árhatár, kihagyott játékok és a szünet két raktár között. Keskeny ablakban a raktár most listát mutat levágott lapok helyett.
- **Tesztek:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Javítva – Ritka összeomlás az ablak nyitásakor vagy zárásakor
- **A memória mindig a megfelelő helyen takarodik:** a 2.2.8 óta csak az ablakot rajzoló szál takarítja a memóriát, amíg az ablak nyitva van. Indulás és bezárás közben egy másik szál még megtehette, és szétszedhetett egy ablakot, amely nem az övé. Most a szabály az első ablaktól a legvégéig érvényes.
- **Miért fontos a frissítéseknél:** amíg a régi verzió bezárul, átadja a helyét az újnak. Egy abban a pillanatban történő összeomlás megakaszthatta az átadást.
- **Tesztek:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Hozzáadva – Figyelőlista árriasztóval a Steam Piachoz
- **„Figyelőlista” a raktárban:** tegyél rá tárgyakat jobb kattintással, a raktáradból vagy az egész piacról, vagy egy piaci oldal hivatkozásával. Mindegyiknél választasz legalacsonyabb és legmagasabb kívánt árat, százalékos emelkedést vagy esést, időtartamot és saját időközt.
- **Csak szól:** a riasztó soha nem vesz vagy ad el semmit, és a bejelentkezésed nélkül kérdezi a Steamet. Egyszer szólal meg, újra készen áll, ha az ár visszament, és a PC-re és a telefonra is megérkezik. A csendes órákban megvárja a végüket.
- **„Árriasztó” a beállításokban:** milyen gyakran ellenőrizzen, melyik ár számítson, hány egymást követő ellenőrzés kell hozzá, emlékeztetők, csendes órák és a szünet két kérdés között. Nagy terhelésnél magától lelassul.
- **Tesztek:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Teljesítménykészletek célokkal
- **„Készletek” lap:** jobb kattintás egy játékra → teljesítmények → „Készletek”. Minden frissítés, DLC vagy osztály, amelyet a Steam készletként tart nyilván, saját sort kap sávval, azzal, mi van még hátra, és mi nem érhető el.
- **Készletenként egy cél:** 50%, egy egyszerű szám vagy 0, ha egy készletet békén hagynál. A célig való feloldás pontosan ennyit old fel, alapból előbb a leggyakoribbakat.
- **A futás tartja magát hozzá:** ha minden készlet elérte a célját, a játék kipipálva, és a helye a következőé. Új cél megadásakor újra megnyílik.
- **Kézzel is:** a hiányzó DLC-k és az archivált teljesítmények 🧩 jelet kapnak, és kimaradnak, ha te magad oldasz fel, ahogy a futás eddig is tette.
- **Őszinte eredmény:** mentés után a program újra megnézi, és megmondja, mennyit hagyott ki, utasított vissza vagy vont vissza a Steam.
- **Tesztek:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Hozzáadva – Nem a Steamről származó játékok állásai, és biztonságosabb mentés a beállításjegyzékből
- **Nem Steames játékok:** a *Játékállások* lap most azoknak a játékoknak a mentéseit is megtalálja, amelyeket te magad adtál a Steamhez, és amelyek általad megadott mappákban vannak. A Ludusavi adatbázisában keresi őket (körülbelül 2700 játék, amely nincs a Steamen, és azok, amelyek máshol is léteznek).
- **Saját játékok:** mindenhez, amit egyetlen lista sem ismer, írj be egy nevet, és válaszd ki a mappákat vagy fájlokat. A mentés és visszaállítás úgy működik, mint minden más játéknál. Egész meghajtókat és olyan mappákat, mint a Dokumentumok, visszautasít.
- **A beállításjegyzékbeli mentések biztonságos visszaállítása:** visszaállítás előtt most a jelenlegi beállításkulcsokról is mentés készül, és a kérdés felsorolja a kulcsokat. Csak azokat a kulcsokat írja, amelyeket az adatbázis ehhez a játékhoz rendel; a mentésben lévő minden más kimarad. Ha a mentés egyik része hibás, semmi sem változik.
- **Nincs több fél érték:** a Unity-játékok bizonyos számokat szokatlan alakban tárolnak, amelyet a mentések eddig kettévágtak. Most bájtról bájtra megmaradnak. Új lehetőségek: a minden felhasználóra érvényes kulcsok is, az újabb értékek megtartása vagy pontos visszaállítás, méretkorlát. A Linuxon Protonnal futó játékok beállításjegyzék-mentéseire ez még nem terjed ki.
- **Tesztek:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Javítva – Az ablak állt, pedig csak a háttér volt elfoglalt
- **Free Packages:** az oldal a Steam hosszú csomaglistáját újra és újra magában az ablakban olvasta. Most ez a háttérben történik, és csak akkor, ha a Steam módosította a listát.
- **Raktár és statisztika:** a díjak utáni árakat áranként egyszer számolja, nem soronként. A statisztikát az ablak mellett számolja.
- **Frissítéskor egyetlen játék sem vész el:** ha a Windows vagy egy takarítóprogram kiürítette az ideiglenes mappát, egyes játékokat nem lehetett átadni az új verziónak. A mappát most egyszerűen újra létrehozza.
- **A napló megnevezi a hibást:** ha az ablak 1,5 másodpercnél tovább nem válaszol, a napló azt is feljegyzi, a program melyik másik része volt elfoglalt.
- **Tesztek:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Javítva – „19 még nincs betöltve”, pedig minden ott volt
- **Helyesen számolva:** az élő folyamból jövő csomagok és az ingyenes DLC-k benne voltak a listában, de a *betöltött* számban nem. Így az oldal olyan csomagokat kért, amelyeket egyetlen kattintás sem tölthetett be. Most minden számít, ami a listában van, és csak akkor hiányzik valami, ha a keresés tényleg nem fejeződött be.
- ***Az ÖSSZES betöltése* válaszol:** amíg csomagok kerültek be, vagy a program a Steamre várt, a gombra kattintva semmi sem látszott. Most egy rövid üzenet megmondja az eredményt.
- **Tesztek:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Új – Minden játék hozza magával az ingyenes DLC-it
- **Előbb a játék, rögtön mögötte a DLC-k:** valahányszor bekerül egy játék, a program megkérdezi a Steamet, melyik DLC-je ingyenes, és a sor elejére teszi őket. Így az alapjáték már ott van, és nem jelenik meg többé, hogy „az alapjáték kell hozzá”.
- **A már meglévő játékaid:** a háttérben megy végig rajtuk, és 14 nap múlva újra. A találatok a teljesítményeik számával a listában állnak. Ami pénzbe kerül, azt kihagyja.
- **Ingyenes, de csak a Steamen át:** néhány ingyenes DLC-nek nincs csomagja a weben, ezért csak maga a Steam tudja hozzáadni. A lista a *kihagyva* alatt tartja őket, jobb kattintással megnyílnak a Steamben, és kérésre a program magától megteszi.
- **Te döntesz:** kilenc lehetőség az új *A játékaid ingyenes DLC-i* dobozban: mely játékok, mi kerüljön előre, mit adjon hozzá *Indítás* nélkül, üzenetek, és milyen gyakran nézze meg újra.
- **Tesztek:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Javítva – Megállt 244-nél az 1001-ből: a többi egy DLC-hez tartozik
- **A futás továbblép:** a Steam nem oldja fel egy olyan DLC teljesítményeit, amely nincs a fiókodon, a program pedig mindegyiknél bekopogott. Most előbb megkérdezi a Steamet, kihagyja őket, a játékot kipipálja, ha minden más kész, és a helyét a következőnek adja. A fejlesztő által archivált teljesítmények is kimaradnak.
- **„Hiányzó DLC-k”:** a teljesítménylista fölötti gomb minden ilyen DLC-t megmutat a játékával, a teljesítmények számával és az árral. Az ingyenes egy kattintással megnyílik a Steamben; a program soha nem vesz vagy ad hozzá semmit magától.
- **Magától visszajön:** amint a DLC a fiókon van, 10 perccel azután, hogy megnyitottad a Steamben, vagy 7 nap múlva a játék újra nyitott. Mindez állítható vagy kikapcsolható.
- **Nincs szünet elutasítás után:** ha a Steam visszautasít egy teljesítményt, a program már nem vár a következő előtt.
- **Tesztek:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Hozzáadva – Az egész piac ártörténete
- **„Az egész piac ártörténete” (alapból ki):** betölti, mennyibe került a körülbelül 460 000 tárgy mindegyike, amióta létezik: előbb a saját tárgyaid, lassan és a bejelentkezésed nélkül. Ez nagyjából hat-hét hét futási idő és körülbelül fél gigabájt; a program indulás előtt mindkettőt kiszámolja. Minden újraindítás után folytatja, szüneteltethető, és vár, amíg a raktárad vagy a piaci lista töltődik. A terjedelem, a sorrend, az időtartam, a tempó és a méret beállítható.
- **„Milyen gyakran frissítsen”:** a saját tárgyaidnak (naponta) és az egész piacnak (7 naponként, eddig 30 volt) most külön időköze van, naponkéntitől évenkéntiig vagy csak kézzel. Mielőtt az egész piac naponta töltődne, a program számokkal figyelmeztet: körülbelül havi 14 GB letöltés.
- **Egyszer betöltve, utána ingyen folytatva:** ezután a piaci lista minden frissítése hozzáadja az új árat. A piaci nézetben van 30 napos oszlop, és egy grafikon a Steam újabb lekérdezése nélkül nyílik meg.
- **Tesztek:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Módosítva – Minden gyorsítótár-beállítás egy helyen
- **Minden itt van: Beállítások → „Gyorsítótár és Steam-katalógus”:** a raktár, az előzmények, a piaci árak, a játékcsomagok, a ProtonDB, a végigjátszási idők, a teljesítményarányok, a család, a ranglisták, a pingek és a képek beállításai más oldalakon és ablakokban voltak szétszórva. Ide költöztek, téma szerint rendezve; minden értéked maradt, ami volt.
- **Gyorsan megtalálható:** fent gombok ugranak az egyes témákhoz. A beállítások keresője a tárgyaid előzményeit is megtalálja, és a találat egyenesen a helyére visz.
- **Könnyebb betölteni az előzményeket:** a beállításai mellett gombok nyitják meg, olvassák be most a raktárat, és töltik be az ártörténeteket. A régi helyeken marad egy gomb, amely a gyorsítótár beállításaihoz vezet.
- **Tesztek:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Javítva – Lefagyások a raktár betöltése közben
- **Nem áll meg többé:** nagy raktárnál az ablak újra és újra másodpercekre megállhatott, amíg árak vagy ártörténetek töltődtek. A lista feltöltése a mérésünk szerint 1137 sornál most körülbelül 14-szer gyorsabb, és semmit sem számol, amíg másik oldal van nyitva.
- **A Steam Piac megmondja, miért vár:** szünetel, amíg a raktárad a Steamet kérdezi, de csak annyit mutatott, hogy megkérdezi a Steamet, mely játékoknak van piaca. Most kiírja, hogy vár, és hogy semmi sem vész el.
- **Újraindítás után rögtön tovább:** azonnal a megjegyzett helyen folytatja, a játéklista újbóli lekérése nélkül.
- **Tesztek:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Érthetőbb beállítások:** a minden önálló újratöltéséről szóló beállítás neve most „Automatikus frissítés”, a Steam Piacnál és a csomagoknál is. A frissítés ott semmit sem töröl. A hibás többes számok is a múlté. A piac kártyája azt is megmondja, melyik játékot olvassa; magával a Steammel kezdi.
- **Tesztek:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Hozzáadva – Napló a raktárhoz
- **Minden tárgynak van története (alapból ki):** bekapcsolva a raktár minden beolvasása dátummal és idővel feljegyzi, mi új, mi tűnt el, miből lett több vagy kevesebb, mi drágult vagy lett olcsóbb. Az a játék, amelynek raktárát a Steam nem adja ki, nem számít eltűntnek. A bekapcsolás előtti időt nem lehet pótolni.
- **„Előzmények”:** egy új nézet minden változást felsorol; a „Mi volt meg egy adott napon” megmutatja, mi volt a tiéd bármelyik napon, és akkor mennyit ért. Kattints jobb gombbal egy tárgyra, és válaszd a „Darabszám és ár az idő során” lehetőséget a grafikonjához, listájához és CSV-exportjához.
- **Te választod meg, meddig:** 3, 7, 14 vagy 30 nap, 3 vagy 6 hónap, 1 év, minden, vagy saját napszám; minden tárgyra vagy csak egyre. Rövidebb időnél a régebbi bejegyzések törlése előtt kérdez. A raktár 24 óránként magától is beolvasható, így egyetlen nap sem marad ki.
- **Az árak és értékek grafikonjai** most 3, 7 és 14 napot és 6 hónapot is kínálnak.

### Javítva – Egy ritka összeomlás
- **Az akadás keresése összeomlást okozhatott:** a v2.3.9 óta a napló feljegyzi, hol akadt el az ablak. Ez a vizsgálat túl sokáig életben tarthatta az ablak egy félig megrajzolt részét, és a program összeomolhatott. Most csak vele olvas.
- **Tesztek:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Javítva – Az ablak a gyorsítótárra várt
- **Változásnapló szünet nélkül:** végig a gyorsítótárban volt, de a megnyitásának meg kellett várnia, amíg a program egy másik része befejezi egy nagy lista mentését, ami röviddel indulás után másodpercekig tarthatott. Most az ablak mellett olvassa be.
- **Az olvasás már nem áll sorba a mentés mögött:** ez a gyorsítótár minden listájára igaz, például az árakra, a csomagokra és a könyvtárra.
- **A napló megmondja, hol akadt el:** ha az ablak 1,5 másodpercnél tovább nem válaszol, a napló feljegyzi, mit csinált éppen.
- **Tesztek:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Hozzáadva – A raktár mindenre emlékszik
- **A tartalom és az árak megmaradnak:** a Raktár oldal azonnal azzal nyílik meg, amit legutóbb tudott, internet vagy bejelentkezés nélkül is. A régi árak eltűnés helyett elszürkülnek. Régi áron soha semmit nem ad el; előbb újra megkérdezi a Steamet.
- **„Ártörténet”:** kattints jobb gombbal egy tárgyra a grafikonjához az eladott darabszámmal, 30 napos trendoszloppal és CSV-exporttal. „Az érték alakulása” napról napra mutatja, mennyit ért a raktárad.
- **„Az egész piac” (alapból ki):** körülbelül 460 000 tárgyat tesz árral és ajánlatokkal a gyorsítótárba, és kereshetővé teszi őket. Lassan és a bejelentkezésed nélkül kérdez, megjegyzi, hol tart, és szüneteltethető. Minden korlát beállítható.
- **Tesztek:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Javítva – A mindennapi használat naplójában találtuk
- **A használatban lévő fájl már nem számít sérültnek:** ha egy víruskereső vagy szinkronizáló program egy pillanatra lefoglalt egy beállításfájlt, a program a régebbi biztonsági mentéshez nyúlt. Most röviden vár, és újra elolvassa a fájlt.
- **Játékok, amelyeket a Steam visszautasít:** ha a fiókodon nem volt hozzájuk licenc, minden futásnál hibával megbuktak. Ha a Steam kétszer visszautasít egyet, pedig elérhető, a program egy időre kihagyja, és később újra kérdez.
- **Raktár és piac:** ha a Steam Közösség nem ismeri a bejelentkezésedet, a raktár oldala most mutatja a gombot, amely odavisz. A program sem vár már újra és újra akár 20 másodpercet.
- **Eseménysegéd:** a felfedezési lista utolsó játéka után hagy a Steamnek egy pillanatot, hogy hozzáadja az akciós tárgyat, mielőtt aznapra megáll.
- **Tesztek:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Módosítva – Már csak egyetlen ablak
- **Eltűnt a klasszikus ablak:** Tkinterrel rajzolódott, és akadozott. Aki ezt használta, a frissítés után tennivaló nélkül megkapja az új ablakot (Qt); a beállítások és a futó játékok megmaradnak. Visszamenni a frissítési ablak régebbi verzióival vagy a búcsúkiadással lehet.
- **Most az új ablakban is:** gomb az ingyenes IsThereAnyDeal-kulcshoz, fent „32/32 tele”, figyelmeztetés a rossz hosszúságú API-kulcsra, üzenet a sikertelen mentésről, és több sor a naplóban.
- **Ritka összeomlás közvetlenül indulás után:** a memóriát most csak az ablakot rajzoló szál takarítja, és soha nem rajzolás közben. Ez volt a legvalószínűbb ok.
- **Tesztek:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Javítva – Csomagkeresés
- **A régi csomagok eltűnnek:** amikor a csomagkatalógus először lett teljes, a csomagkeresés tovább mutathatott elavult csomagokat. Most azonnal eltűnnek.
- **Tesztek:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Javítva
- **Beállítások az új ablakban:** a becsukott *Speciális* rész alatti lehetőségek vele együtt eltűntek, például a gyorsítótár-táblázat. Most újra látszanak.

- **Tesztek:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Hozzáadva – A játékidőlista szűrése
- **Lapok a játékidőlista fölött:** *Mind*, *Nyitott*, *Kész* és *kihagyva*, mindegyik a játékai számával, ahogy a Teljesítményeknél és a Free Packagesnél. A klasszikus és az új ablakban.
- **Mindig élőben:** a célját elérő játék magától átkerül a *Nyitott* lapról a *Kész* lapra. A választott sorrend marad, és a Játékidő és a Teljesítmények külön-külön megjegyzi a saját lapját.
- **Tesztek:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Hozzáadva – PC-világítás az ablak színeiben
- **Billentyűzet, egér, ventilátorok és memória is beszáll:** ugyanazokat a mozgó színeket mutatják, mint az ablak futófénye, vele egy ütemben. Egy lassú üstökös siklik lámpáról lámpára, nem ugrál.
- **Két út, semmit sem kell telepíteni:** az OpenRGB-n át, ha már használod (ott kapcsold be az „SDK Server” lehetőséget), különben a Windows dinamikus világításán át, amely csak akkor működik, ha az ablak elöl van.
- **A régi világítás visszajön:** ha kikapcsolod, ha a program bezárul, összeomlás után pedig a következő indításkor. A színeket soha nem írja az eszközök memóriájába.
- **Alapból ki van kapcsolva, sok lehetőséggel:** effektus, színek, irány, sebesség, fényerő, egyetlen fény az összes eszközön át vagy mindegyiken egy teljes kör, csak futó játékok közben, és egy pipa minden eszközhöz. Mindkét ablakban.
- Kísérleti: valódi RGB-eszközökkel még nincs kipróbálva. Akár működik nálad, akár nem, jelezd nekünk egy GitHub-bejegyzésben.
- **Tesztek:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Fejlesztve – Az új ablak simán fut
- **Dizájnok és oldalak:** egy új dizájn már nem fagyasztja le az ablakot. Ami látszik, azonnal megváltozik, a többi követi. Az oldalak és menük lassú animáció nélkül nyílnak meg, a nagy beállításcsoportok pedig részletekben épülnek fel.
- **Futófény:** egy lassú üstökös most egyenletesen siklik, nem rángatózva mozog.
- **Listák:** minden futó játék zöld. Az üres helyre kattintva megszűnik a kijelölés, és a kijelölés a játékán marad, ha a lista rövidebb vagy hosszabb lesz. Az Enter megnyitja a kijelölt játékot, a játék menüje megmondja, ha nincs licenc, és az AppID másolását visszajelzi.
- **Tesztek:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Fejlesztve – Előbb az ablak, minden más utána
- **Az ablak már nem akad el indulás után:** a rejtett beállítási oldal minden indításkor elrendeződött, és addig akadályozta az ablakot, amíg a könyvtár beolvasása tartott. Ez most akkor történik, amikor megnyitod az oldalt. Egy 8 másodperces könyvtárral végzett próbában a leghosszabb akadás 8 másodpercről fél másodpercre csökkent (Linux).
- **Egyik a másik után:** elöl a futó játékok és az áttekintés. A Steam-bejelentkezés, a Steam-katalógus és a profilellenőrzés egyesével követi. A könyvtár sem vár már akár 20 másodpercet a bejelentkezést megújító láthatatlan böngészőre. Választhatod a *Minden egyszerre* lehetőséget, és beállíthatod a szüneteket az „Általános” (új ablak) vagy az „Extrák” (klasszikus ablak) alatt.
- **Javítva – elveszett a közvetlenül frissítés előtti indítás:** ha az Indításra kattintottál, és a program frissítés miatt újraindult, miközben a könyvtár beolvasása még tartott, az új verzió nem tudott róla. Most elindítja a futást. Frissítés után a könyvtárat kétszer helyett egyszer olvassa be.
- **Javítva – a bezárt ablak most tényleg véget ér:** az egyik PC-n a klasszikus ablak programja bezárás után láthatatlanul ottmaradt, és órákig 2 GB-ot foglalt. Most mentés után rögtön véget ér, mint az új ablak.
- **Tesztek:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Javult – Negyedannyi memória
- **Sokkal kevesebb RAM:** a teljes Steam-katalógussal (317 000 alkalmazás) az ablaknak 1393 MB kellett, most 331 MB (Linuxon mérve).
- **Te döntesz:** a „Gyorsítótár és Steam-katalógus” alatt három lehetőség van: *Automatikus*, minden a RAM-ban, és csak az aktív rész (ugyanebben a próbában 210 MB). Az *Automatikus* 24 GB beépített RAM-tól mindent megtart; a határ és a megmaradó alkalmazások száma beállítható. Csak az aktív résszel a szűrős áruházi keresés néhány másodpercig tart.
- **Könnyebb játékfolyamatok:** az egyes játékok kis folyamata már nem tölti be a beállításokat. 32 egyidejű játéknál ez összeadódik.
- **Tesztek:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Javítva
- **Új ablak és kiszolgálómód:** a futó kiszolgálómód befejezéséről szóló kérdésre adott „Igen” semmit sem tett, csak azt állította, hogy befejezte. Most tényleg befejezi.

## [2.0.1] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Javítva – Qt
- **Az új ablak (Qt) sokkal ritkábban akad el:** a háttérmunka most félreáll, amíg az ablak rajzol.
- **Tesztek:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Hozzáadva – Évvisszatekintő
- **A PC-d személyi aktája:** a statisztikai oldal *Évvisszatekintő* gombja egy ötoldalas aktát nyit meg: blokkolókártya, műszakok, feladatok, kitüntetések, ajánlólevél. Minden oldal képként elmenthető.
- **Csak ami bizonyított:** a feljegyzett futásokat és a Steam feloldási időpontjait számolja, semmit sem becsül, és megmondja, melyik naptól vannak adatok. Az első indításkor a program saját naplójából olvassa ki a régebbi futásokat. Több Steam-fióknál ezt kihagyja, mert a napló nem mondja meg, kinek a futása volt.
- **Hat lehetőség:** például a listán lévő játékok száma, a játéknevek elrejtése, vagy egyszerű mondatok a kacsintás helyett.
- **Tesztek:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Javítva – A gyorsítótárak listája
- A gyorsítótárlistában a címkék nevére vagy *A Műhely nevei és verziói* sorra kattintva semmi helyett újra látszik, mire való a gyorsítótár.
- **Tesztek:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Javítva – Az ablak a monitorán marad
- **Kicsinyítve ért frissítés után:** egy kis ablak utána a fő monitoron nyílhatott meg. Most a helyére kerül, mielőtt összemegy.
- **Áthelyezve vagy elrejtve:** a Win + Shift + nyílbillentyűvel másik monitorra vitt teljes méretű ablak legközelebb ott nyílik meg, az óra mellé rejtett ablak pedig megtartja a legutóbbi helyét.
- **Tesztek:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Javítva – A játékidő egyszer számít
- **Leállítás vagy szünet után:** egy futást már nem ad hozzá olyan órákhoz, amelyeket a Steam már frissített. Korábban az ilyen játékokat késznek vette, és a következő indításkor kihagyta, amíg a program újra nem indult.
- **Tesztek:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Módosítva – Rendezett új ablak nagyítással
- **Minden munkának saját menüpontja van:** a *Játékidő*, a *Teljesítmények* és a *Free Packages* most egymás mellett áll, a *Pörgetés*, a játékok és az *Eredmények* szerint rendezve. A menü mutatja a neveit, és azt, hány játék fut.
- **A váltás az váltás:** a *Teljesítményekre* kattintva már nem marad ott a régi játékidőlista, amíg a program elfoglalt. A keresőmezők újra az oszlopaik fölött állnak.
- **Nagyítás:** a listákat a kereső melletti gombokkal, a Ctrl + egérgörgővel vagy a Ctrl + és Ctrl − billentyűkkel teheted nagyobbá vagy kisebbé (70–250%). Az egész ablak is nagyítható (80–200%, újraindítás után).
- **Beállítások, mint a Windowsban:** tömören, középen, öt területre rendezve, nem a teljes képernyőn szétnyújtva. A frissítéseknek saját oldaluk van.
- **Tesztek:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Új – Sorszámok minden játéklistában
- **Számok a bal szélen:** a *Játékidő* és a *Teljesítmények* listája most számozza a sorait, ahogy a Free Packages eddig is: egyszerű számok, amelyek görgetéskor mutatják, a lista melyik helyét nézed. Minden új sorrend, lap vagy keresés után újra 1-től indulnak.
- **Csak tájékozódásra:** a számok semmit sem rendeznek; a sorrend továbbra is a menüből jön. A „#” jelre kattintva semmi sem változik, és eltűnt fölötte a Free Packages haszontalan keresőmezője.
- **Kikapcsolható:** új lehetőség mindkét ablak beállításaiban, a `config.json` fájlban `row_numbers` néven tárolva.
- **Tesztek:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

- **Tesztek:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Javítva – Az új ablak sima, és mutatja a listáit
- **A szűrők újra mutatják a játékaikat:** a *Nyitott*, a *Kész* és a többi szűrő a Teljesítményekben kattintás után üres maradt. A *Free Packages*, a tárhelykezelő és a piac ugyanígy hibás volt. Egy váltás most néhány századmásodperc.
- **Újjáépített görgetés:** egyetlen siklás, amely azonnal követi a görgőt, és soha nem tart tovább, ha a program elfoglalt. Az érintőpadok és a szabadon forgó görgők is siklanak. A sorok egyszer rajzolódnak ki, és utána csak mozognak.
- **A képek előtted ott vannak:** a teljes könyvtár elmentett képei indulás után a memóriába kerülnek. A hiányzókat csendben lekéri a Steamtől.
- **A Játékidő és a Teljesítmények azonnal vált,** és a Steam lassú válasza egy sikertelen játék után már nem tartja fel az ablakot.
- **Állítható:** a siklás érzete, a megrajzolt sorok, az előreolvasás, az előre letöltés és a képek memóriája (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` a `config.json` fájlban).
- **Tesztek:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Javítva – Kis ablakok
- **Új ablak:** keskeny ablakban a gombsorok egy második sorban folytatódnak, a szűrőpanel becsukódik, és a játéknevek olvashatók maradnak, nem zsugorodnak három betűre.
- **Klasszikus ablak:** az alsó állapotsor és a SteamDB-import gombjai kiszorultak a képből, most újra látszanak. A gombsorok egy második sorban folytatódnak, és alacsony ablakban a *Free Packages* szűrői egy sorra csukódnak (a címre kattintva megnyílnak).
- **Parancssor és kiszolgáló:** a módosított családi és célbeállításokat a könyvtár betöltése közben is észreveszi.
- **Tesztek:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Módosítva – Új ablak (Qt)
- **Sima és modern:** a program új ablakkal nyílik meg. A listák simán görögnek, és egész soroknál állnak meg, a kinézet pedig Windowson, macOS-en és Linuxon ugyanaz. Minden oldal és minden lehetőség átköltözött.
- **Dizájnok és futófény:** kész dizájnok vagy saját színek, és egy színes fény, amely körbefut az ablakon, a kártyákon vagy a táblázaton. Mindez állítható és kikapcsolható.
- **Nincs grafikus átfedés:** az ablak Direct3D és OpenGL nélkül rajzol, így az MSI Afterburner és a RivaTuner kimarad belőle.
- **A klasszikus ablak egyelőre marad:** bal alul a klasszikus ablak gombja azzal indítja újra a programot, annak beállításaiban pedig egy gomb visszavisz az új ablakhoz (Qt). A futó játékok futnak tovább.
- **Jó tudni:** a letöltés nagyobb, mert a Qt is benne van. Ahol az új ablak nem tud megnyílni (például a 14-esnél régebbi macOS-en), magától a klasszikus nyílik meg.
- **Javítva – szünet után:** ha a program azért szünetelt, mert játszottál, másik eszközt használtál, vagy egy időzítés így rendelte, a szüneteltetett játékok az újraindítás után rögtön befejeződtek, és kiestek a futásból. Most folytatják.
- **Tesztek:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Javítva – Újraindítás frissítés után
- **Az ablak azonnal használható:** az áruházi katalógus és az árlista a háttérben töltődik be. Korábban a program indulás után körülbelül tíz másodpercig „nem válaszol” jelzést mutathatott.
- **A futó játékok már nem látszanak leállítottnak:** amíg az új verzió át nem vette őket, azt írja, hogy átvétel alatt állnak. Az *Indítás* addig zárva marad, hogy egy játék se fusson kétszer.
- **A megfelelő monitor:** a teljes méretű ablak azon a monitoron nyílik meg, amelyiken volt, nem a fő monitoron.
- **Tesztek:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Hozzáadva – Parancssor és kiszolgálómód
- **Gépelés kattintás helyett:** a `steam-idle status`, `start`, `stop`, `list`, `log`, `config` és további parancsok irányítják a futó programot, szkriptekhez `--json` kapcsolóval és kilépési kódokkal.
- **Kiszolgálómód:** a `steam-idle serve` ablak nélkül fut, ugyanazokkal a beállításokkal, időzítésekkel, szünetekkel, telefonos távirányítóval és MI-hozzáféréssel. Megvárja a Steamet, szünetel, ha a Steam eltűnik, és tisztán áll le.
- **Docker-lemezkép:** `ghcr.io/rheinwolf/steam-idle-automation:server`, Steammel és egy böngészőablakkal a bejelentkezéshez. Te magad jelentkezel be. A konténeren belüli bejelentkezést és pörgetést még nem próbáltuk ki igazi fiókkal.
- **Állítható:** új beállításcsoport: *Parancssor és kiszolgálómód* (`cli_*`, `server_*` a `config.json` fájlban). A teljesítményekhez minden alkalommal kell a `--yes`.
- **Tesztek:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Javítva – Az egérgörgő két ablakot görgetett egyszerre
- **Csak az egér alatti ablak gördül:** nyitott *Beállítások* lapnál az egérgörgő egy második ablakban (játékállások, teljesítmények, listák, bármilyen párbeszédablak) a mögötte lévő beállítási oldalt is görgette. A beállítási oldal az egész program minden görgőeseményére figyelt. Most csak akkor görög, ha az egér maga az oldal fölött van; az oldalon belüli szövegmező vagy lista, amely még görgethető, megtartja a görgőt, a legördülő lista vagy számmező pedig már nem mozgatja az oldalt, miközben az értéke változik.
- **Tesztek:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Javítva – Az ablak lefagyott a „Frissítés keresése” közben
- **Nincs több lefagyás:** ha a Windows nem engedi, hogy a program a saját mappájába írjon (jellemzően a Program Files mappában, minden felhasználónak telepítve), a *Frissítés keresése*, és a 6 óránkénti automatikus ellenőrzés is, lefagyasztotta az egész ablakot, amint új verziót talált. A pörgő játékok a háttérben a program bezárásáig futottak tovább. Az ok a beépített frissítő írási próbája volt: a Windows azt válaszolja, hogy „hozzáférés megtagadva”, a Python ideiglenes fájlt készítő függvénye pedig ezt úgy érti, hogy „ez a név foglalt”, és megpróbálja a következő nevet, akár körülbelül kétmilliárdszor. A próba most egyetlen egyszerű fájlt ír, és azonnal válaszol.
- **Fontos az 1.3.8–1.4.3 verziókhoz:** telepítsd az 1.4.4-et egyszer a kiadási oldalon lévő `…-Windows-Setup.exe` fájllal; a régi verzió frissítési ablaka újra lefagyna.
- **Tesztek:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Hozzáadva – A program 17 nyelven beszél
- **15 új nyelv:** a francia, spanyol, olasz, portugál (Brazília), holland, lengyel, orosz, ukrán, török, japán, kínai (egyszerűsített), kínai (hagyományos), koreai, arab és hindi csatlakozik az angolhoz és a némethez: a program összes, nagyjából 1530 szövege, ugyanazokkal a helyőrzőkkel (egy teszt mindegyiket ellenőrzi).
- **Követi a rendszer nyelvét:** a *Beállítások → Nyelv* az automatikus értéken indul (ajánlott). A program ekkor a Windows megjelenítési nyelvét használja (macOS-en/Linuxon a rendszer nyelvi beállítását), és angolra vált, ha ez nincs a 17 között. Kézzel bármelyik nyelv választható; a `config.json` `language` néven tárolja (üres = automatikus). A módosítás újraindítás után érvényes, és a program ezt meg is mondja.
- **Számok és Steam-szövegek összhangban:** azok a nyelvek, amelyek 1,5-öt írnak, tizedesvesszőt kapnak, a Steam-oldalakat és a teljesítmények neveit pedig a választott nyelven kéri (a hindi angolt használ, mert a Steamen nincs hindi).
- Az arab balról jobbra jelenik meg, mert a Tkinterben nincs jobbról balra elrendezés. A Flutter program továbbra is angolul és németül beszél.
- **Tesztek:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Nincs egyedi változás, lásd a [közös változásnaplót](CHANGELOG.md).
- **Tesztek:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Hozzáadva – Az egész Steam-katalógus a gyorsítótárban, a gyorsítótárak saját mappában
- **Az egész Steam-katalógus (nem kötelező, alapból ki):** a *Beállítások* alatti lehetőség betölti **a Steam összes alkalmazásának** listáját és teljesítményszámát (webes API-kulcs + SteamID64), és minden teljesítményes játéknál lefuttatja a Steam-profil ellenőrzését („A Steam még ismerkedik ezzel a játékkal”), elöl a saját játékaiddal. Egy új játék így már ismert, amikor megérkezik. 0-tól ∞-ig rendezve, a `steam_catalog.json` fájlban tárolva.
- **Frissítés vagy újraépítés:** a *Katalógus frissítése* csak az új és megváltozott alkalmazásokra kérdez rá (naponta egyszer magától is); a *Katalógus újraépítése …* kérdés után törli a `steam_catalog.json` és a `profile_features_cache.json` fájlt, és nulláról indul. Az első teljes profilellenőrzés körülbelül két nap a háttérben (2,5 másodpercenként egy áruházi oldal), utána csak az új játékok jönnek hozzá.
- **A Free Packages** a katalógus teljesítményszámait használja, és nem kérdezi le őket többé a Steamtől.
- **A gyorsítótár mappája:** minden gyorsítótár most saját mappában van, külön a beállításoktól és az előrehaladástól; alapból `<data folder>\cache`, de a beállításokban bármely más mappa választható. A meglévő gyorsítótárak egyszer odaköltöznek, semmi sem íródik felül vagy töltődik le újra; az alkalmazás frissítései soha nem nyúlnak hozzájuk. Mindkét program ugyanazt a mappát használja (`cache_dir` kulcs a `config.json` fájlban).
- **Tesztek:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Hozzáadva – Natív letöltések Windows ARM64-re
- **Windows ARM64:** új letöltések ARM-os laptopokra (például Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Az ablak natív ARM64-kódként fut, nem a Windows x64-emulációjában.
- **A Steames rész x64 marad:** a Valve csak x64-re adja ki a Steam könyvtárát (`steam_api64.dll`), és egy ARM64-program nem tudja betölteni. Ezért a játékonkénti kis folyamat x64 marad, és a Windows emulációjában fut, ahogy ARM-os laptopokon maga a Steam is. Az ARM64-es letöltésben `steam_worker_x64.exe` néven van benne.
- **A frissítések ARM64-ek maradnak:** az ARM64-es verzió csak ARM64-fájlokra frissít, az x64-es soha nem választja őket.
- **Tesztek:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), A CI mindkét programot igazi Windows ARM64-gépen építi

## [1.1.7] – 2026-12-20

### Módosítva – Minden JSON-fájl olvasható és rendezett
- **A-tól Z-ig, 0-tól végtelenig rendezve:** a program által írt minden adatfájl (beállítások, a befejezett játékok listái, a Steam-profil ellenőrzése, áruházi gyorsítótárak, árak …) most olvasási sorrendben sorolja fel a bejegyzéseit: a neveket ábécérendben, az AppID-ket érték szerint (9 a 10 előtt, az a 100 előtt). Egy újonnan ellenőrzött játék a helyére kerül, nem a végére.
- **Mindenütt olvasható:** minden JSON-fájl most az áttekinthető elrendezést használja, soronként egy bejegyzéssel, egyik sem egyetlen végtelen sor. A naplófájl marad, ahogy van.
- **A jelentéssel bíró sorrend megmarad:** azok a listák, amelyeknél számít a sorrend (gyűjteményszabályok, keresési sorrend, idővonalak), megtartják. Az AppID-listák (kizárási lista, további AppID-k, szünetkivételek) rendezve mentődnek.
- **Ugyanaz mindkét alkalmazásban:** a Python és a Flutter pontosan ugyanazt a fájlt írja. A meglévő fájlok a következő mentéskor rendeződnek.
- **Tesztek:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` bővítve

## [1.1.6] – 2026-12-20

### Hozzáadva – Minden kiadásnak van csomagja
- **Csomag minden kiadáshoz:** a telepítési bejegyzést készítő munkafolyamat most azt is ellenőrzi, hogy a verziónak megvan-e a csomagja a ghcr.io-n. Ha hiányzik, egyszer megépíti az adott verzió címkéjéből, és közzéteszi. Csak a 0.0.3 hiányzott; minden más kiadásnak már volt.
- **Telepítési bejegyzés minden kiadáshoz:** a 0.0.3-tól az 1.1.4-ig mind a 111 kiadás szerepel most a GitHubon olyan telepítési bejegyzésként, amely a kiadási oldalára hivatkozik.
- **Tesztek:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Módosítva – A Microsoft Defender már nem nézi kártevőnek a windowsos .exe fájlokat
- **Saját indítóprogram:** a Microsoft Defender gépi tanulása a v1.1.4 Portable változatát „trójainak” nevezte: vaklárma. Az ok a kész PyInstaller-indító (az .exe elején lévő kis kicsomagoló), amelyen több ezer kártevőminta bájtról bájtra osztozik. Most minden kiadás forrásból fordítja a saját indítóját, és egy ellenőrzés megállítja a kiadást, ha a gyári visszacsúszna.
- **Fájladatok:** minden windowsos .exe most megnevezi a kiadóját (Rheinwolf), a terméket, a verziót és a szerzői jogot (jobb kattintás → *Tulajdonságok* → *Részletek*).
- **GYIK:** mit tegyél, ha a Defender vagy egy másik víruskereső jelzi a programot.
- **Tesztek:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Hozzáadva – Teljes ütemterv, és minden kiadás telepítési bejegyzés lesz
- **Az ütemterv újra teljes:** a README ütemterve (angolul és mind a 16 fordításban) újra minden megjelent verziót felsorol, a 0.0.2-től az 1.1.4-ig. Egy új teszt gondoskodik róla, hogy egy verzió se jelenhessen meg az ütemtervbeli sora nélkül.
- **Telepítési bejegyzések:** minden kész kiadás most bekerül a GitHubra telepítési bejegyzésként (környezet: *release*), amely a kiadási oldalára hivatkozik, de csak akkor, ha minden fájl felkerült. A régebbi verziókat egy új munkafolyamattal lehet pótolni.
- **Tesztek:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Hozzáadva – A Steam-profil ellenőrzése: magyarázat a beállításokban és újrakezdés
- **A beállítások mutatják az ellenőrzést:** a *Mint a Steam-profil* alatt egy élő sor megmondja, hol tart (például: 2600 játékból 1514 ellenőrizve, fut, legfeljebb körülbelül 45 perc van hátra; ha kész: hány számít, hányat hagy ki a Steam, és hánynak nincs áruházi oldala), egy egyszerű magyarázat pedig leírja, miért indul a szám becslésként, és miért lesz játékról játékra pontos.
- **Az *Ellenőrzés újrakezdése …*** (előbb kérdez) teljesen törli a `profile_features_cache.json` fájlt a biztonsági mentésével együtt, és minden játékot újra ellenőriz, arra az esetre, ha a szám hibásnak látszik, vagy az ellenőrzés hibával állt le. Egy még futó ellenőrzés leáll, és nem írhatja vissza a régi fájlt.
- **Javítva – túl magas szám a Steam-profilnál:** a „több mint 100 teljesítmény” és a „Steam Játékkártyák” rövidítés „számít a profilon” eredményt adott, ami régebbi játékoknál hibás („18+”: 5000 teljesítmény, „Deuterium Wars”: kártyák, mindkettőt kihagyja a Steam). Most minden játék áruházi oldalát elolvassa; a régi gyorsítótárak egyszer elfelejtik a „számít” válaszaikat, és újra ellenőrzik őket.
- **Tesztek:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Hozzáadva – Tovább fut az óra mellett, és az ablak emlékezete
- **Mit tesz az X:** *Beállítások → Extrák*, az ablak X gombja: kérdezzen minden alkalommal, fusson tovább az óra mellett, vagy lépjen ki. A kérdésben megjegyeztetheted a választásodat.
- **Ikon az óra mellett (értesítési terület):** bal kattintás = kis áttekintés az alkalmazás színeiben (Játékidő, Teljesítmények, Free Packages állapottal, sávval, számokkal és hátralévő idővel), dupla kattintás = ablak megnyitása, jobb kattintás = menü az állapottal, az *Ablak megnyitása* ponttal, a Játékidő és a Teljesítmények indításával/leállításával és a *Kilépés* ponttal. A buboréksúgó egysoros összefoglalót mutat. Ha szeretnéd, a kicsinyítés gomb is oda rejt. Közvetlenül a Windowszal beszél, további csomagok nélkül.
- **Az ablak emlékezete:** a monitor, a hely, a méret és a teljes méret/teljes képernyő (**F11**) a következő indításkor visszajön. Ha az a monitor eltűnt, az ablak a fő monitoron nyílik meg, nem a képernyőn kívül.
- **A *kicsinyítve* indulás** az óra mellé megy, ha az ikon használatban van.
- **Tesztek:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Javítva – A *Claude Desktop csatlakoztatása* az újabb Claude Desktop-verziókkal
- **Újra a megfelelő fájl:** az újabb Claude Desktop-verziók az adataikat ide költöztették: `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. A gomb még a régi mappába írt, ahol csak egy „elköltözött” feljegyzés maradt, így a Claude soha nem látta a programot. Most megtalálja az új mappát (közvetlenül vagy a feljegyzésen át), és oda ír; ha a Claude már elköltözött, a régi mappákat békén hagyja.
- **A „Csatlakoztatva” igazat mond:** egy régi bejegyzés olyan mappában, amelyet a Claude már nem olvas, nem számít többé csatlakoztatottnak.
- 🔒 Továbbra is csak a `claude_desktop_config.json` nevű fájlok, egy `Claude` mappában vagy a `Claude-Data` mappán belüli `claude_<id>` mappában. A feljegyzésből csak a mappa nevét veszi át, útvonalat soha.
- **Tesztek:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Hozzáadva – MI-asszisztensek (MCP)
- **MI-asszisztensek (MCP):** a program beszéli az **MCP-t** (Model Context Protocol), azt a nyílt szabványt, amelyet a Claude, a ChatGPT/Codex, a Gemini CLI, a Cursor, a VS Code, a Windsurf, az LM Studio és sok más is ért. Egyetlen felület minden MI-nek, egyiknek sem kell külön.
- *Beállítások → MI-asszisztensek (MCP)*, ott engedélyezed őket. Kattints erre: **Claude Desktop csatlakoztatása**, vagy a **Más MI-alkalmazások…** gombra, válaszd ki az alkalmazásodat, és másold ki a megjelenő szöveget.
- **Mindig (csak olvasás):** mindhárom mód állapota a hátralévő idővel · keresés a nagy listákban (több ezer játék) név, állapot, előrehaladás, órák vagy nyitott teljesítmények szerint · egy lista statisztikája · egy játék megkeresése mindenütt · a napló (a titkok kiszűrve) · események (futás vége, elért cél, hozzáadott csomagok) · ez a kézikönyv 17 nyelven.
- **Csak ha az irányítást is engedélyezed:** a Játékidő, a Teljesítmények és a Free Packages indítása/leállítása · a könyvtár újratöltése · az egyidejű játékok száma · egyetlen játék indítása/leállítása. A teljesítményekhez ezenfelül kell egy *igen* tőled a csevegésben: az MI-nek előbb meg kell kérdeznie.
- 🔒 **Csak a 127.0.0.1** címen figyel, a hálózatodról vagy az internetről semmi sem érheti el. **Saját kulcs** kell hozzá (nem a telefonos kód). 10 hibás kulcs egy percre zárolja. Soha nem adja ki a Steam webes API-kulcsát, a bejelentkezési sütiket, a telefonos kódot vagy annak titkát. A napló sorait kiszűri.
- **Tesztek:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Hozzáadva – Teljesítményszám, mint a Steam-profilon
- **Két szám, mindkettő külön kapcsolható:** a *Teljes könyvtár* minden játékod minden teljesítményét összeadja (mint eddig). A *Mint a Steam-profil* kihagyja azokat a játékokat, amelyek áruházi oldalán az áll: „A Steam még ismerkedik ezzel a játékkal”; ezeket a Steam nem számolja bele a profil teljesítményeibe és befejezett játékaiba, ezért mutatott a profil kevesebbet. Mindkét kapcsoló a Beállításokban van, a természetes feloldás mellett; a *Miért van két szám?* részletesen elmagyarázza.
- **Honnan tudja az alkalmazás:** a több mint 100 teljesítmény vagy a Steam Játékkártyák mindig számítanak; különben egyszer elolvassa az áruházi oldalt (2 másodpercenként egyet, így a Steam soha nem tilt le), és megjegyzi a `profile_features_cache.json` fájlban (a két program közösen használja).
- **Tesztek:** 9 új teszt (`test_profile_features.py`), 579 összesen.

## [1.0.8] – 2026-12-20

### Hozzáadva – Kombinált cél: a fizetős játékok ár szerint, minden más játékidő szerint
- **Új célmód: kombinált:** az árral rendelkező játékok az óránkénti árcélig pörögnek (például 0,00 €/óra), míg az ingyenes játékok, ingyenes licencek, alkalmazások, eszközök és ár nélküli játékok a rögzített játékidőcélig, mindkettő egy futásban.
- **Biztonságos indulás:** amíg az árak még töltődnek, semmi sem indul el; 0 játékidőcélnál csak az árral rendelkező játékok pörögnek.
- **Célváltás futás közben:** ha a Játékidő futása alatt rögzített játékidő, végtelen, óránkénti ár és kombinált között váltasz (vagy módosítod az órákat vagy a €/óra célt), most előbb kérdez. Igen után a sor újraépül, és azok a futó játékok, amelyeknek a hátralévő ideje megváltozik, azonnal az új hátralévő idővel indulnak újra; a már lefutott idő beleszámít.
- **Tesztek:** 6 új teszt (`test_price_target.py`, `test_live_retarget.py`), 570 összesen.

## [1.0.7] – 2026-12-20

### Hozzáadva – Teljes hátralévő idő mindhárom módhoz
- **Egyetlen befejezési idő mindenhez:** az Áttekintés tetején az új *Teljes hátralévő idő (minden mód)* sáv megmondja, meddig tart, amíg a Free Packages mindent begyűjt, minden teljesítmény feloldódik, és minden játék eléri a célóráit. A módok egymás mellett futnak, így ez nem a három idő összege, hanem az a pillanat, amikor a leglassabb mód is kész: a *szűk keresztmetszet*, amelyet közvetlenül a dátum mellett megnevez.
- **Szándékosan párhuzamos:** a begyűjtött játékok a Free Packages mért sebességével érkeznek, a teljesítményes játék előbb feloldódik, és utána pörög, a Teljesítmények és a Játékidő megtartja a saját korlátját, és osztozik a Steam 32 helyén. A napi ritmusod a futási időből valódi dátumot csinál. Ha semmi sem fut, a Free Packages bejelölt lépéseinek előnézetét mutatja. Vidd fölé az egeret a lépésenkénti számításért.
- **Tesztek:** 13 új teszt (`test_total_eta.py`, eset közös a Flutter programmal), 564 összesen.

## [1.0.6] – 2026-12-20

### Módosítva – a Beállítások oldal kihasználja a nagy képernyők szélességét
- **Legfeljebb három oszlop:** széles ablakban (körülbelül 2100 képponttól, például egy 32"-os képernyőn teljes képernyőben) a Beállítások lap három oszlopban mutatja a csoportjait, körülbelül 1300 képponttól kettőben, az alatt egyben, mint eddig. Hogy melyik csoport melyik oszlopban van, az rögzített, így semmi sem ugrál.
- **A sorok törnek, nem vágódnak le:** a keskenyebb oszlopba már be nem férő gomb- és mezősorok a következő sorban folytatódnak, a hosszú magyarázatok pedig az oszlop szélességéhez igazodnak.
- **Tesztek:** 3 új teszt (`test_settings_layout.py`), 551 összesen.

## [1.0.5] – 2026-12-19

### Javítva – „lejárt munkamenet”, pedig be voltál jelentkezve
- **Nincs több hamis „lejárt munkamenet”:** néhány perc alatt körülbelül 30 begyűjtés után a Steam a következőket a bejelentkezési oldalára küldte, pedig maga a bejelentkezés rendben volt (az ellenőrzés minden alkalommal azt mondta, hogy *be van jelentkezve*). Az alkalmazás ezt lejárt munkamenetnek vette, újra és újra megújította, végül új sütiket kért. Most ellenőrzi a bejelentkezést: ha be van jelentkezve, mégis a bejelentkezési oldalra kerül, az a Steam aktiválási korlátja, ezért a szokásos várakozás indul, és a munkamenetet békén hagyja.

### Módosítva – A Free Packages csak csomagokat gyűjt be
- **Nincs több automatikus láncolat:** az *Indítás* a Free Packagesben most csak csomagokat gyűjt be, várakozással és, ha be van kapcsolva, a végtelen ismétléssel, amely a várakozás után hozza a következő csomagokat. A *Könyvtár újratöltése*, a teljesítmények feloldása és a játékidő pörgetése kapcsoló megszűnt: a Teljesítmények és a Játékidő a saját lapján indul, és a Free Packages már nem veszi át őket. A régi beállítások automatikusan kikapcsolnak.
- **Tesztek:** 7 új teszt (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 összesen.

## [1.0.4] – 2026-12-19

### Javítva – Minden kiadás pontosan a saját verzióját tartalmazza
- **A kiadás a megfelelő commitot építi:** egy kiadás minden építési feladata most pontosan azt a commitot veszi elő, amelyik elindította. Korábban egy feladat azt vette, amire a `main` az indulásakor mutatott, így az építés közben egyesített pull request az előző verziószám alá kerülhetett, vagy kimaradt egy verzió (a v1.0.0 így nem kapott letöltéseket).
- **Tesztek:** 3 új teszt (`test_release_workflow.py`), 541 összesen.

## [1.0.3] – 2026-12-19

### Javítva – a csomagok abban a sorrendben kerülnek be, ahogy a lista mutatja
- **Előbb a lista látható teteje:** ha az áruház beolvasása a legújabbakkal kezdődött, a lista pedig teljesítmények szerint volt rendezve, a begyűjtő a legújabb címeket vette (gyakran ismert teljesítményszám nélkül, tehát messze lent a listában), miközben a lista teteje meg sem mozdult. Most pontosan a lista sorrendjében veszi a csomagokat: a legfelső címet ellenőrzi, hozzáadja, az eltűnik a *Nyitott* listából, és a következő feljebb lép.
- **Tesztek:** 3 új teszt (`test_claim_follows_view.py`), 538 összesen.

## [1.0.2] – 2026-12-19

### Javítva – Összeomlásbiztos mentés, mindkét program egyszerre
- **Nincs több elveszett vagy félig kiírt fájl:** minden adatfájl (beállítások, befejezett játékok, az ingyenes csomagok előzményei, gyorsítótárak, a telefonos távirányító tanúsítványa …) egy egyedi nevű ideiglenes fájlba íródik, ellenőrzi, és csak azután cseréli be. Összeomlás, áramszünet vagy megtelt lemez esetén az előző változat megmarad.
- **Automatikus javítás:** az utolsó jó változat `<file>.bak` néven megmarad. A sérült fájlt induláskor ebből állítja helyre, a sérültet `<file>.corrupt` néven megtartja, és a program szól.
- **Python és Flutter egyszerre:** a mentés csak az általad módosított beállításokat írja ki, és megtartja, amit közben a másik program módosított (azonos beállításnál a későbbi mentés nyer); a befejezett játékok listái összefésülődnek.
- **A sikertelen mentés látszik:** megtelt lemeznél vagy hiányzó írási jognál most világos üzenet jön, nem marad csendben.
- **Több titok rejtve a naplóban:** a telefonos távirányító titka és párosítókódja, valamint az IsThereAnyDeal kulcsa is ki van takarva.
- **Kiadás csak zöld tesztekkel:** egy kiadás csak azután épül, hogy minden Python- és Flutter-teszt sikeres volt.
- **Dokumentáció:** a README bevezetője, fejléce és címei mind a 17 nyelven kijavítva; a wiki *Adatok és adatvédelem* oldala elmagyarázza a biztonságos mentést.
- **Tesztek:** 35 új teszt (biztonságos mentés, a beállítások összeférhetősége a Flutter programmal közös tesztadatokkal, felületi szövegek, a Setup AppId-jei), 535 összesen.

## [1.0.1] – 2026-12-19

### Módosítva – Design Alpha: a másolt fájlok listája a forgó jel helyett
- **Design Alpha Setup, élő fájllista:** a telepítés oldalán a Design Alpha Setup most egy vele görgő listában mutatja minden épp átmásolt fájlt, számlálóval (például *123 fájl átmásolva*). A körbefutó üstökös megszűnt. A szokásos Setup változatlan.
- **Tesztek:** A Setup-tesztek frissítve, 500 összesen.

## [1.0.0] – 2026-12-19

### Javítva – Fel nem ismert korai hozzáférés és téves várakozás
- **A korai hozzáférést most felismeri:** a 0.9.8 az Idle Medieval Tavernnél még azt írta, hogy nincs ingyenes SubID. Az ok: minden áruházi Steam-oldalon van egy stílusszabály, amely megemlíti a vásárlási dobozt, akkor is, ha az oldalon nincs is ilyen, és az ellenőrzés ezt annak nézte. Most csak igazi vásárlási doboz számít, így a lista azt írja, hogy korai hozzáférés vásárlási lehetőség nélkül, új játékosoknak már nem adják. Ha az `/api/appdetails` semmit sem tud egy alkalmazásról (kivezetett játékok), most magát az áruházi oldalt is elolvassa, ahelyett hogy azt írná, a fiókodhoz nincs áruházi oldal.
- **Zárt játéktesztek:** a Gridiron, a NightSpawn és a hasonló oldalak csak hozzáférés kérését kínálják; a lista most azt írja, hogy zárt játékteszt, csak az áruházi oldalon lévő kéréssel.
- **A korlátról a Steam dönt, nem a számlálónk:** a saját számláló (90 percenként körülbelül 30) csak találgatja a Steam korlátját; a kézi hozzáadás és a másik alkalmazás miatt előreszaladhat (32/30-at mutatott, miközben kézzel még ment a hozzáadás). Ha azt mondja, „tele”, a következő csomagot akkor is megpróbálja: ha a Steam elfogadja, onnantól a Steam dönt, amíg maga nem jelzi a korlátot; csak akkor indul a várakozás.
- **Tesztek:** 8 új teszt (`test_store_page_reason_real.py`), 500 összesen.

## [0.9.9] – 2026-12-19

### Módosítva – Okosabb Setup, választható új külső
- **A futó programot előbb bezárja:** telepítés előtt a windowsos Setup megnézi, fut-e a program a telepítési mappájából, és megkérdezi, bezárja-e. Előbb kíméletesen zárja be (mint az X, így a pörgetés tisztán áll le), és határozottan, ha 6 másodperc múlva még fut. A máshol lévő Portable példányok futnak tovább.
- **Asztali parancsikon frissítéskor:** a frissítés most mutatja *Az asztali parancsikon megtartása* négyzetet, bejelölve, ha a parancsikon az asztalodon van. Vedd ki a pipát, és a parancsikon eltűnik. A közös Setup mindkét programnál ugyanezt teszi.
- **Design Alpha:** egy külön Setup, `…-Setup-Design-Alpha.exe`, új, sötét külsővel (háttérkép, üdvözlőoldal, beúszás, animáció telepítés közben). Pontosan ugyanazt a programot telepíti.
- **Tesztek:** 5 új Setup-teszt (`test_combo_installer.py`), 492 összesen; a windowsos próbafutás most a bezárást és a parancsikont is ellenőrzi.

## [0.9.8] – 2026-12-19

### Módosítva – Világos ok minden címhez, amelynek nincs ingyenes licence
- **Világos okok a „nincs ingyenes SubID” helyett:** ha egy áruházi oldal semmi hozzáadhatót nem kínál, a lista most megmondja, miért: *pénzbe kerül (17,49€, -75%)* a csak leárazott vagy ingyenes hétvégén lévő játékoknál, korai hozzáférés vásárlási lehetőség nélkül (új játékosoknak már nem adják), levették az árusításból, még nem jelent meg (hamarosan), csak a Steam klienssel játszható ingyen, vagy nincs vásárlási lehetőség az áruházi oldalon (kivezették, vagy a régiódban nem árulják). A fizetős címek a *pénzbe kerül* csoportba kerülnek, és egy hét múlva újra ellenőrzi őket. A korábban kihagyott bejegyzések megtartják a régi szövegüket, amíg újra nem próbálod a kihagyottakat.
- **Tesztek:** 10 új teszt (`test_no_free_sub_reason.py`), 487 összesen.

## [0.9.7] – 2026-12-19

### Javítva – Számlálók keresés közben, ablakok a megfelelő monitoron
- **Számlálók, amíg a keresés fut:** a *Betöltve / összesen* a Steam összesítését *~* jellel mutatja, amíg minden oldal be nem töltődött (a Steam csak becsüli), a nyitottak száma pedig csak a már betöltött címeket számolja, ugyanannyit, mint a *Nyitott* lap, például 10 530 nyitott · ~13 104 még nincs betöltve. Korábban a még be nem töltöttek is nyitottnak számítottak (23 634 a 10 530 helyett). Az előrehaladás sora: *Betöltve: 11 600 / ~24 704*.
- **Az ablakok a megfelelő monitoron nyílnak meg:** a külön ablakok (újratöltés, előzmények, licenctakarítás …) és az üzenetablakok a program ablaka fölött középen nyílnak meg, ugyanazon a monitoron. Korábban a Windows a fő monitor bal felső sarkába tette őket; ha a program egy második monitoron teljes képernyőn volt, ez összeomlásnak látszott.
- **Tesztek:** 8 új teszt (`test_dialog_place_and_counts.py`), 477 összesen.

## [0.9.6] – 2026-12-19

### Módosítva – Védett teljesítmények újrapróbálása
- **Az újrapróbáló gomb elköltözött:** már nem ül a Teljesítmények lapjai között, mintha külön lap lenne. Csak az ellenőrzött, védett játékok lapján jelenik meg, elkülönítve és szám nélkül: a *🔁 Újra próbálás ▾* menüt nyit, benne az összes védett címmel. Egyetlen cím jobb kattintással kerül vissza a *Nyitott* közé: *🔁 Ennek a védett címnek az újrapróbálása*.
- **Tesztek:** 4 új teszt (`test_retry_protected_menu.py`), 469 összesen.

## [0.9.5] – 2026-12-19

### Módosítva – A Free Packages gyorsítótára olvasható
- **Olvasható gyorsítótárfájlok:** a `free_cache.json` (Free Packages-keresés) és az `appdetails_cache.json` (árak, alapjátékok) most rendezett listaként mentődik: behúzással, soronként egy bejegyzéssel, nem egyetlen végtelen sorként. Bármilyen szövegszerkesztőben megnyithatod és végiggörgetheted. A meglévő fájlok a következő mentéskor lesznek olvashatók (bármilyen keresés vagy *🔄 Újratöltés*). A program mindkét elrendezést olvassa.
- **Tesztek:** 3 új teszt (`test_readable_json.py`), 465 összesen.

## [0.9.4] – 2026-12-19

### Hozzáadva – Védett teljesítmények újrapróbálása, igazi újratöltés a Free Packagesben, sorkiemelés
- **A védettek újrapróbálása:** a Teljesítmények lapjain új gomb van, hasonló ahhoz, amellyel a Free Packagesben a kihagyottakat próbálhatod újra. Minden védett címet visszaküld a *Nyitott* közé, és a következő teljesítményfutás újra összeveti őket a Steam jelenlegi listájával. Azokat a teljesítményeket, amelyeket a Steam védettnek jelöl (csak kiszolgáló), továbbra sem tudja feloldani egyetlen eszköz sem; az újrapróbálás akkor segít, ha egy játék frissült, vagy korábban valami nem sikerült.
- **A 🔄 Újratöltés tényleg nulláról kezd:** egy rövid ablak megkérdezi, mit töröljön: a keresés gyorsítótárát (lista, összesítés, teljesítményszámok), az alkalmazásadatokét (árak, alapjátékok), az automatikus kihagyásokat (pénzbe kerül, hiányzó alapjáték, nincs ingyenes csomag …), és ha szeretnéd, a saját kézi kihagyásaidat. A választást megjegyzi. A már hozzáadott címek mindig maradnak. A számlálók 0-ról indulnak, és újra nőnek, amíg végigkeresi az egész áruházat. Az *⚡ ÖSSZES betöltése* ezzel szemben mindent megtart, és csak ott folytatja, ahol a legutóbbi keresés megállt.
- **A sorkiemelés eltűnik:** ha bárhová kattintasz a listán kívül (fölé, egy gombra, egy másik listába) vagy a lista üres részére, a kiemelt sor kiemelése most megszűnik. A jobb gombos menüből választva megmarad.
- **A frissítési hibák újra látszanak:** ha egy frissítés letöltése nem sikerült, az ablak most a Steam Idle Automation hibaüzenetét mutatja, nem omlik össze szó nélkül.
- **Tesztek:** 12 új teszt (`test_retry_protected_reload.py`), 462 összesen.

## [0.9.3] – 2026-12-19

### Javítva – Free Packages: ingyenes alapjátékok, fizetős játékok, újrapróbáló gomb
- **Előbb az ingyenes alapjáték:** ha egy DLC-hez olyan alapjáték kell, amely maga is ingyenes (ingyenesen játszható vagy -100%-os ajándék), a program előbb az alapjátékot adja hozzá, aztán a DLC-t, ahelyett hogy a DLC-t végleg kihagyná. Néhány ingyenesen játszható játék (például a *Simutrans*) csak a Steam kliensben adható hozzá; ekkor a DLC ezt jelzi, és jobb kattintással az alapjáték a Steamben megnyílik egy telepítőablakban (csak zárd be, a játék a könyvtáradban marad).
- **A kihagyottak maguktól visszajönnek:** az alapjátékra váró DLC-k visszatérnek a *Nyitott* közé, amint megvan az alapjáték.
- **A fizetős játékokat már nem próbálja:** a Steam „ingyenes” keresése az ingyenes hétvégén vagy próbaidőn lévő játékokat is felsorolja (például *Battlefield 6*, 17,49 €). Ezeket most *pénzbe kerül* jelzéssel kihagyja, mielőtt a program egyáltalán licencet keresne.
- **Az újrapróbáló gomb javítva:** most menüt nyit: minden kihagyott csomag (a már meglévők és a kézzel kihagyottak kivételével) vagy egyféle kihagyás, mindegyik a számával. Korábban csak az „elutasított” csomagokat vette vissza, ezért úgy látszott, hogy semmit sem tesz. A pénzbe kerülő kihagyottakat egy hét múlva újra ellenőrzi.
- **Tesztek:** 13 új teszt (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Javítva – DLC-k és modok az alapjátékuk nélkül
- **Az alapjátékot rendesen felismeri:** a közösségi modokat (például *Turok 2: Rok Match*) most is ellenőrzi; a Steam áruházi adatai nem neveznek meg hozzájuk alapjátékot, ezért a program az áruházi oldalról olvassa ki. Ha a Steam alkalmazásadat-szolgáltatása túlterhelt (körülbelül 200 kérés 5 percenként), helyette az áruházi oldalt kérdezi, így egy DLC sem csúszik át.
- **A puszta HTTP 500 már nem „lehetséges várakozás”:** a Steam az alapjáték nélküli DLC-t üres HTTP 500-zal utasítja vissza. A program most azonnal megnézi az áruházat; ha hiányzik az alapjáték, a csomagot végleg kihagyja (megírja, melyik alapjáték kell hozzá, és hogy a Steam visszautasította), és ez nem számít bele a várakozás találgatásába. Ha a Steam saját mondatot küld, azt szó szerint mutatja.
- **A kihagyott kihagyva marad:** a kihagyottként mentett csomagok az elutasítottak újrapróbálása után már nem jelennek meg a *Nyitott* lap tetején régi *Hiba* felirattal. Egyetlen csomag kézi begyűjtése ugyanezeket az ellenőrzéseket használja.
- **Tesztek:** 13 új teszt (`test_dlc_base_game.py`), 437 összesen.

## [0.9.1] – 2026-12-19

### Hozzáadva – Indulás a PC-vel, és folytatás újraindítás után
- **Automatikus indulás:** a *Beállítások* alatti lehetőség bejelentkezési bejegyzést készít ehhez a kiadáshoz (Windows beállításjegyzék, *Run*; Linux automatikus indítási mappa; macOS LaunchAgent; rendszergazdai jogok nélkül). Lehetőségek: *aztán pörgetés folytatása* (be) megvárja, amíg a Steam fut, meg egy türelmi időt (60 mp, állítható), és újraindítja a Játékidőt és/vagy a Teljesítményeket, ha az újraindítás előtt futottak; *kis méretben* (be). A leállító gomb törli a feljegyzést (`resume.json`, a két kiadás közösen használja); az ablak bezárása nem, így egy áramszünet vagy a Windows-frissítés újraindítása már nem vet véget egy hosszú pörgetésnek.
- **Tesztek:** 13 új teszt (`test_autostart.py`), 424 összesen.

## [0.9.0] – 2026-12-19

### Dokumentáció – Teljes wiki
- **12 wikioldal 17 nyelven:** telepítés, első lépések, játékidő, teljesítmények, Free Packages, további eszközök, telefonos távirányító, beállítások (minden beállítás az alapértékével), adatok és adatvédelem, GYIK és hibaelhárítás, fejlesztői útmutató.
- **Mindig naprakész:** egy funkció vagy beállítás minden változása ugyanabban a pull requestben frissíti a wikit; egy új teszt (`tests/test_wiki.py`) ellenőrzi, hogy minden oldal minden nyelven létezik, és hogy a wiki hivatkozásai működnek.
- **Magában a programban semmi sem változik.**

## [0.8.9] – 2026-12-19

### Javítva – A Free Packages internetkimaradás után is megy tovább
- **Nincs több hamis hiba:** ha elmegy az internet, a csomagok már nem kapnak hibás jelzést („hálózati hiba az áruházi oldalnál”). A program észreveszi, hogy a Steam egyáltalán nem érhető el, kiírja, hogy „📡 Nincs internet 0:12:34”, és vár.
- **Magától folytatja:** 10–60 másodpercenként ellenőriz, és ugyanazzal a csomaggal folytatja, amint visszajött a kapcsolat; a napló megmondja, mikor ment el és mikor jött vissza. A kimaradás már nem számít a Steam elutasításának, így sem várakozást nem színlelhet, sem jó csomagokat nem hagyathat ki.
- **Áruház beolvasása:** a kimaradás már nem fogyasztja el a beolvasás újrapróbálási keretét; a beolvasás szünetel, és ott folytatja, ahol megállt.
- **Tesztek:** 10 új teszt (`test_offline_resume.py`), 406 összesen.

## [0.8.8] – 2026-12-19

### Dokumentáció – A wiki egyelőre visszavonva
- **Túl korán jött:** a v0.8.7 wikije egyelőre kikerült, hogy előbb a v0.8.9 jöhessen. A v0.9.0-ban teljesen visszatér.
- **Magában a programban semmi sem változik.**

## [0.8.7] – 2026-12-19

### Dokumentáció – Teljes wiki
- **12 wikioldal 17 nyelven:** telepítés, első lépések, játékidő, teljesítmények, Free Packages, további eszközök, telefonos távirányító, beállítások (minden beállítás az alapértékével), adatok és adatvédelem, GYIK és hibaelhárítás, fejlesztői útmutató.
- **Mindig naprakész:** egy funkció vagy beállítás minden változása ugyanabban a pull requestben frissíti a wikit; egy új teszt (`tests/test_wiki.py`) ellenőrzi, hogy minden oldal minden nyelven létezik, és hogy a wiki hivatkozásai működnek.
- **Magában a programban semmi sem változik.**

## [0.8.6] – 2026-12-19

### Dokumentáció – Közösségi szabályok és wiki
- **Közösségi fájlok:** új magatartási kódex, közreműködési útmutató, biztonsági szabályzat (hogyan jelenthetsz egy sebezhetőséget bizalmasan), akadálymentességi nyilatkozat és támogatási oldal, mind 17 nyelven.
- **GitHub-sablonok:** űrlapok hibajelentéshez és ötletekhez, hivatkozás a bizalmas biztonsági jelentéshez, és ellenőrzőlista a pull requestekhez.
- **Wiki:** kezdőoldal, telepítés és GYIK 17 nyelven; az oldalak a `docs/wiki/` mappában vannak, és minden feltöltéskor automatikusan átmásolódnak a GitHub wikijébe.
- **Magában a programban semmi sem változik.**

## [0.8.5] – 2026-12-19

### Hozzáadva – Statisztikai áttekintés
- **Új Statisztika oldal:** címek, játszott és soha el nem indított játékok, teljes játékidő, átlag és medián játszott játékonként, a játékidő eloszlásának grafikonja és a legtöbbet játszott játékaid. Teljesítmények: feloldva az összesből, tökéletes játékok, elkezdett játékok és átlagos teljesítettség.
- **Fiókérték, mint a SteamDB-n:** a könyvtárad értéke teljes áron, mai áron és a valaha volt legalacsonyabb áron (IsThereAnyDeal-kulccsal), a soha nem játszott játékok értéke, az összesített óránkénti ár, hány játék kerekül már 0,00 €/órára, és két lista: a legdrágább órák és a majdnem 0,00 €/órás játékok. Az *Árak betöltése* API-kulcs nélkül hozza az áruházi árakat; a saját árak mindig nyernek.
- **Tesztek:** 6 új teszt (`test_stats_dashboard.py`), 396 összesen.

## [0.8.4] – 2026-12-19

### Biztonság – Biztonságosabb frissítések és telefonos távirányító
- **Ellenőrzött frissítések:** a beépített frissítő csak a GitHubról tölt le HTTPS-en, ellenőrzi az SHA-256 ellenőrzőösszeget, amelyet a GitHub minden kiadási fájlhoz közzétesz, és visszautasítja a nem egyező fájlt, még mielőtt a Setup rendszergazdai jogokkal elindulna. A letöltések most egy friss, privát ideiglenes mappába kerülnek, és egy fájlnév már nem mutathat azon kívülre.
- **Telefonos távirányító:** a hibaválaszok már nem tartalmaznak belső hibaszöveget (elárulhatta a PC mappaneveit), és a hibás kódos próbálkozások listája korlátozott, így sok találgató cím sem töltheti meg a memóriát.
- **A kódvizsgálat átnézve:** a GitHub kódvizsgálójának (CodeQL) mind a 118 találatát megnéztük. Vaklármák: az „ellenőrizetlen” útvonalak a saját beállításaidból, környezeti változókból, tesztekből és építő szkriptekből jönnek, a programok pedig mindig parancsértelmező nélkül indulnak. Az egyetlen, amelyet érdemes volt megerősíteni, ki van javítva: a linuxos AppImage helyét csak akkor fogadja el, ha tényleg egy `.AppImage` fájlra mutat.
- **Tesztek:** 6 új teszt a frissítések letöltéséhez (hibás ellenőrzőösszeg, idegen kiszolgálók, átirányítások, nem biztonságos fájlnevek).

## [0.8.3] – 2026-12-19

### Hozzáadva – Pörgetési cél: „óránkénti ár”
- **Új cél játékonként:** egyetlen rögzített játékidőcél helyett minden játék addig futhat, amíg az óránkénti ára el nem ér egy célt (Beállítások › Cél). Az alapértelmezett cél 0,00 €: a játék addig fut, amíg az ár ÷ órák 0,00 €-ra nem kerekül (0,005 € alatt), például 0,49 € → 98 óra, 1,79 € → 358 óra. Egy választható felső határ megakadályozza, hogy a drága játékokhoz több ezer óra kelljen. Az ingyenes és az ár nélküli játékok kimaradnak.
- **Négy árforrás:** a szokásos Steam-ár (alapértelmezett), a mai ár leárazással, a valaha volt legalacsonyabb Steam-ár (IsThereAnyDeal, saját ingyenes kulcs kell hozzá; nélküle a szokásos árat használja), vagy csak a saját áraid. Az áruházi árak API-kulcs nélkül jönnek, és egy napig a `prices_cache.json` fájlban maradnak.
- **Saját árak:** kattints jobb gombbal egy játékra, és adj meg saját árat, vagy importálj CSV-t (`AppID;price` vagy `name;price`). A saját ár mindig nyer, és az `own_prices.json` fájlba mentődik, amelyet a két alkalmazás közösen használ. Az áttekintés minden játéknál a saját célját mutatja (például 12,3 / 98).
- **Tesztek:** 8 új teszt (`test_price_target.py`), 384 összesen.

## [0.8.2] – 2026-12-19

### Biztonság – Tanúsítványok bevált könyvtárakból
- **Nincs többé saját titkosítási matematika:** a telefonos távirányító kulcsát és tanúsítványát most a `cryptography` csomag (OpenSSL) készíti a saját görbeszámításunk helyett.
- **Neked semmi sem változik:** ugyanazok a fájlok, a párosított telefonok tovább működnek, az ujjlenyomat csak akkor változik, ha amúgy is új tanúsítvány esedékes.
- **Forráskódból futtatva:** a `start.bat` / `start.sh` magától telepíti a `cryptography` csomagot, ha hiányzik; nélküle a távirányító titkosítatlanul fut, és ezt a naplóban jelzi.
- **Tesztek:** a tanúsítványtesztek újraírva (OpenSSL-lel ellenőrizve), 376 összesen.

## [0.8.1] – 2026-12-19

### Módosítva – Okosabb időbecslések
- **Free Packages szakaszokban:** a becslés most a nyitott listát várható begyűjtésekre és gyors kihagyásokra bontja (a futásaidból tanulja), és a Steam valódi korlátjából indul, körülbelül 30 licenc 90 percenként (≈ 20 óránként), nem az alkalmazás saját számlálójának beállításából. Utána a mért sebességedre vált; az utóbbi napok többet számítanak, mint a régiek.
- **Napi ritmus:** a program megtanulja, mely órákban fut valójában. A befejezési idő most igazi naptári dátum, nem az, hogy „ha a PC soha nem alszik”.
- **Magyarázat az egér alatt:** mutass egy időkártyára, és minden szakaszt látsz: nyitott csomagok, várható begyűjtések és kihagyások, mért sebesség, tiszta futási idő, a ritmusod és egy reális sáv (ettől–eddig).
- **Játékidő és Teljesítmények:** amíg a Free Packages fut, a kártya azt is mutatja, meddig tart a még érkező játékokkal együtt. A Teljesítmények a befejezett játékokból megtanulja az indulási időt és a teljesítményenkénti másodperceket (egy apró lineáris modell, egyetlen mesterséges neuron).
- **Közös tanulófájl:** mindkét program ugyanazt az `eta_stats.json` fájlt (2. változat) olvassa és írja, és megtartja a másik adatait.
- **Tesztek:** 5 új teszt, 376 összesen.

## [0.8.0] – 2026-12-19

### Hozzáadva – Választható könyvtárrendezés, okosabb takarítás az ingyenes licencek között
- **Gyűjtemények rendezése (nem kötelező):** egy új gomb a Beállításokban az általad bejelölt szabályokból további Steam-gyűjteményeket épít: fő áruházi műfaj, játékidő (soha / 1 óra alatt / 1–10 óra / 10 óra fölött), ezen a PC-n telepítve, ingyenes licencek / alkalmazások, és 100% teljesítmény. Alapból semmi sem történik. A saját gyűjteményeidhez és rendezésedhez soha nem nyúl: az alkalmazás csak az általa létrehozott gyűjteményeket írja és távolítja el (névelőtag jelöli őket). A Steamnek bezárva kell lennie, minden írás előbb biztonsági mentést készít, és a *Biztonsági mentés visszaállítása* visszahozza.
- **Az ingyenes licencek takarítása tudja, mi egy csomag:** új *Típus* oszlop (játék, demó, DLC, szoftver, egyéb) és *Teljesítmények* oszlop, a Steam áruházából olvasva és 30 napig eltárolva, meg egy típusszűrő, például csak *Demó*.
- **A teljesítményes játékok védettek:** a *teljesítményt adó játékok védelme* alapból be van kapcsolva. Az ilyen licencek szürkék, nem jelölhetők ki, és kimaradnak az eltávolításból, így az ingyenes, teljesítményes játékok maradnak, a demók pedig mehetnek.
- **Tesztek:** 12 új teszt (`test_collections_tidy.py, test_license_cleanup.py`), 371 összesen.

## [0.7.9] – 2026-12-19

### Javítva – A futó játékok órái túl magasnak látszottak
- **A futó játékok órái:** amíg egy játék pörgött, az áttekintés a teljes futási időt hozzáadta a Steam számához. A könyvtár azonban néhány percenként frissül, és a Steam száma már tartalmazza a futás egy részét, így a futás kétszer számított. Egy játék például 30,8 / 26 órát mutatott, pedig valójában 25,9 órája volt, és úgy látszott, hogy a célnál való megállás nem működik. Maga a megállás mindig helyes volt (minden játék csak a célig + 6 percig fut). Most a lista az *induláskori órák + lefutott idő* értéket mutatja (a Steam száma csak akkor nyer, ha magasabb).
- **Tesztek:** 3 új teszt (`test_live_hours.py`), 348 összesen.

## [0.7.8] – 2026-12-19

### Hozzáadva – Játékálláskezelő
- **Játékállások:** egy új gomb a Beállításokban felsorol minden játékot, amelynek ezen a PC-n Steam Cloud-mentése van (fájlok, méret, utolsó változás). Mentsd a kijelölt vagy az összes játékot ZIP-fájlként egy általad választott mappába, tartsd meg játékonként a legújabb N-et, és állítsd vissza bármelyiket. Ha másik PC-re vinnéd a mentéseket, másold át a mentési mappát, válaszd ki ott, és állítsd vissza. Mindkét alkalmazás ugyanazt a ZIP-formátumot használja.
- **Biztonságos visszaállítás:** minden visszaállítás előtt a jelenlegi fájlokról készül mentés (ezeket a biztonsági másolatokat soha nem ritkítja), a mentésben nem szereplő fájlokhoz nem nyúl, a ZIP-ben lévő nem biztonságos útvonalakat visszautasítja, és az alkalmazás figyelmeztet, ha a Steam még fut.
- **Javítva:** az adatmappa melletti megnyitó gomb a v0.7.6 óta a tárhely gombjának szövegét mutatta.
- **Tesztek:** 12 új teszt (`test_savegames.py`), 345 összesen.

## [0.7.7] – 2026-12-19

### Biztonság – Titkosított telefonos távirányító
- **HTTPS a PC saját tanúsítványával:** a telefonos távirányító most titkosítva (TLS) fut. A program az első induláskor elkészíti a saját tanúsítványát; a két program közösen használja (`remote_tls_cert.pem` a `config.json` mellett).
- **Rögzítés:** a QR-kód hordozza a tanúsítvány ujjlenyomatát. A telefonos alkalmazás csak ezt a tanúsítványt fogadja el, így ugyanazon a Wi-Fi-n senki sem hallgathat bele, és senki sem adhatja ki magát a PC-dnek. A *Beállítások → Telefonos távirányító* mutatja az ujjlenyomatot.
- **Új tanúsítvány, ahogy szeretnéd:** *soha*, *a program minden indulásakor* (alapértelmezett) vagy néhány naponként/hetenként. A párosított telefonok maguktól átveszik az újat, a QR-kódból származó titokkal biztosítva, új beolvasás nélkül.
- **Böngésző:** a webes távirányító tanúsítványonként egyszer figyelmeztetést mutat (saját készítésű, nem hatóságtól való); ez így van rendjén. A titkosítás kikapcsolható.
- **Tesztek:** 11 új teszt, 344 összesen.

## [0.7.6] – 2026-12-19

### Hozzáadva – Tárhely és telepítések
- **Tárhely és telepítések:** egy új gomb a Beállításokban ablakot nyit, benne minden Steam-könyvtármappa (szabad hely és telítettségi sáv), minden telepített játék méret szerint az utolsó játék dátumával, egy *mappa megnyitása* és egy *Eltávolítás a Steamben* gomb (az eltávolítást a Steam végzi).
- **Maradékok:** a már nem telepített játékok árnyékoló-gyorsítótára és Műhely-fájljai, meg a félbehagyott letöltések és ideiglenes mappák, a méretükkel. A kijelölt maradékok csak a lomtárba kerülnek (Windows Lomtár, macOS Kuka, Linux kuka), soha nem törli végleg őket, és játékmappát soha.
- **Tesztek:** 7 új teszt (`test_storage.py`), 333 összesen.

## [0.7.5] – 2026-12-19

### Hozzáadva – Kívánságlista és akcióriasztó
- **Kívánságlista:** a Free Packages lap új *Kívánságlista …* gombja a Steam-kívánságlistádat mutatja a mai árakkal, kedvezményekkel és azzal, mikor ér véget az egyes akció; elöl a legnagyobb kedvezmény. Dupla kattintással megnyílik az áruházi oldal.
- **Akcióriasztó:** adj meg legkisebb kedvezményt (alapból 50%) és/vagy árhatárt, és hogy milyen gyakran ellenőrizzen (óra, 0 = ki). Az új akciók áranként egyszer a naplóba kerülnek; ha egy akció véget ér, a játékot elfelejti, így a következőről újra szól (`wishlist_alerts.json`). A Free Packages bejelentkezése nélkül is működik; a kívánságlistának nyilvánosnak kell lennie, vagy meg kell adni egy webes API-kulcsot.
- **Tesztek:** 8 új teszt (`test_wishlist.py`), 326 összesen.

## [0.7.4] – 2026-12-19

### Hozzáadva – Sok Steam-kulcs beváltása egyszerre
- **Kulcsok beváltása:** a Free Packages lap új *Kulcsok beváltása …* gombja ablakot nyit. Illessz be bármilyen szöveget (levelet, csomagoldalt, listát); az alkalmazás megtalál benne minden Steam-kulcsot, és a Free Packages bejelentkezésével egymás után, néhány másodperces szünetekkel beváltja őket a fiókodon.
- Minden kulcs mutatja az eredményét (beváltva, már megvan, érvénytelen, már felhasznált, hiányzó alapjáték, régiózáras …). Ha eléri a Steam óránkénti korlátját, az alkalmazás megáll, és a többi *vár* állapotban marad. A `keys_redeemed.json` előzményfájl csak rövidítve őrzi a kulcsokat (`ABCDE-*****-*****`).
- **Tesztek:** 8 új teszt (`test_key_redeem.py`), 318 összesen.

## [0.7.3] – 2026-12-19

### Hozzáadva – A Steam saját steamclient64.dll fájlja
- **A Steam saját könyvtára:** egy játék `steam_api64.dll` fájlja mellett az alkalmazás most a Steam kliens saját `steamclient64.dll` fájlján át is tud beszélni a Steammel (ahogy a Steam Achievement Manager). Mindig illik a Steam-verziódhoz, és egyáltalán nem kell hozzá telepített játék.
- Az *Automatikus* (alapértelmezett) továbbra is egy játék `steam_api64.dll` fájlját használja, és csak akkor vált a Steam saját könyvtárára, ha ilyet nem talál. A Beállításokban megadható, hogy mindig a Steam sajátját használja.
- **Tesztek:** 8 új teszt (`test_steamclient.py`), 310 összesen.

## [0.7.2] – 2026-12-19

### Hozzáadva – Szünet, amíg te magad játszol
- **Szünet, amíg te magad játszol:** az alkalmazás 10 másodpercenként megnézi, mely Steam-alkalmazások futnak (Windowson a beállításjegyzék, Linuxon a registry.vdf). Ha olyan játék fut, amelyet nem ez az alkalmazás indított, a Játékidő, a Teljesítmények és a kártyagyűjtés szünetel: a játékaik leállnak, a félbeszakadtak pedig a már lefutott idejükkel visszakerülnek a sor elejére.
- Körülbelül 20 másodperccel a játékod bezárása után minden magától folytatódik. Az állandóan futó eszközök (Wallpaper Engine, SteamVR, terjeszthető csomagok, linuxos futtatókörnyezetek) nem számítanak; további AppID-ket a *Nem számít játéknak* alatt adhatsz meg. Alapból be van kapcsolva, a Beállításokban kikapcsolható.
- **Tesztek:** 8 új teszt (`test_play_detect.py`), 302 összesen.

## [0.7.1] – 2026-12-19

### Hozzáadva – Játékkártyák gyűjtése
- **Játékkártyák gyűjtése:** a Játékidő nézet új *Játékkártyák* gombja beolvassa a kitűzőid oldalát a steamcommunity.com címen (a Free Packages lap bejelentkezésével), és felsorol minden játékot, amelyből még eshet kártya, elöl a legkevesebb hátralévővel.
- A *Gyűjtés indítása* ezekből egyszerre legfeljebb N játékot pörget (alapból 4), néhány percenként újra megnézi a kitűzők oldalát (alapból 20), leállítja azokat, amelyeknek elfogytak a kártyáik, és indítja a következőket, amíg marad. A kizárt játékok kimaradnak; a gyűjtés a többi móddal közösen használja a Steam 32 játékos korlátját.
- **Tesztek:** 10 új teszt (`test_card_farming.py`), 294 összesen.

## [0.7.0] – 2026-12-19

### Hozzáadva – Ingyenes licencek rendbetétele
- **Ingyenes licencek rendbetétele:** a Free Packages lap új gombja felsorolja a Steam-fiókod azon ingyenes licenceit, amelyeket a Steam eltávolítani enged, ugyanazt a listát, mint a Steamen a fiók licencoldala, kereséssel és szűrővel: *csak azok, amelyeket ez a program gyűjtött be*.
- Jelölj ki sorokat, erősítsd meg, és egyenként, rövid szünettel eltávolítja őket. Magától semmit sem távolít el. Az eltávolított csomagokat sem a Free Packages, sem a figyelő nem gyűjti be újra; visszaszerezni csak addig lehet egyet, amíg még ingyenes.
- **Tesztek:** 6 új teszt (`test_license_cleanup.py`), 289 összesen.

## [0.6.9] – 2026-12-19

### Hozzáadva – Figyelő a határidős ajándékokhoz
- **Figyelő:** a Free Packages lap új sora néhány óránként (te adod meg, mennyi, 0 = ki) megkérdezi a Steam áruházát, mely fizetős játékok kaphatók most 100% kedvezménnyel, végleg megtarthatóan, és az újakat magától begyűjti, amíg az alkalmazás nyitva van. Az ingyenesen játszható címek kimaradnak.
- Tiszteletben tartja az aktiválási korlátodat, átugorja, ami már megvan, be van gyűjtve vagy ki van hagyva, és csak jelzi a találatokat, ha az automatikus begyűjtés ki van kapcsolva, vagy nem vagy bejelentkezve. Az *Ellenőrzés most* azonnal lefuttatja; a sor mutatja a következő és az utolsó ellenőrzést. Alapból ki van kapcsolva; a két alkalmazás közösen használja a free_watch.json fájlt.
- **Tesztek:** 7 új teszt (`test_free_watch.py`), 283 összesen.

## [0.6.8] – 2026-12-19

### Hozzáadva – Természetes teljesítményfeloldás
- **Természetes feloldás:** egy új kapcsoló a beállításokban előbb a leggyakoribb teljesítményeket oldja fel, aszerint rendezve, hány játékosnak van meg világszerte, így a profilod úgy telik, mint egy igazi játékosé, nem a játék belső sorrendjében.
- **Véletlen szünetek:** a *Késleltetés* mellett most van egy felső határ mező is. Ha ez nagyobb a késleltetésnél, a két teljesítmény közti minden szünet véletlen hosszúságú a kettő között (például 5–30 perc). Az előnézet és a megerősítés ezt jelzi. Alapból mindkettő ki van kapcsolva; a régi működés változatlan.
- **Tesztek:** 4 új teszt (`test_natural_unlock.py`), 276 összesen.

## [0.6.7] – 2026-12-19

### Hozzáadva – Teljesítménynézet minden játékhoz (egyes teljesítmények feloldása vagy zárolása)
- **Jobb kattintás egy játékra, és a teljesítmények megjelenítése:** egy ablak felsorolja a játék minden teljesítményét az állapotával, leírásával, a feloldás dátumával, és azzal, hány játékosnak van meg világszerte. Keresővel és mind / feloldott / zárolt szűrővel. A szövegek a Steam kliensed nyelvén jönnek.
- **Pontosan azt oldd fel vagy zárold vissza, amit kijelölsz,** megerősítéssel, azonnal a Steamre mentve. A visszazárolás (mint a Steam Achievement Managerben) a feloldás dátumát is törli. A védett 🔒 teljesítmények (csak a játék kiszolgálója módosíthatja őket) kimaradnak. Az automatikus futások továbbra sem nyúlnak maguktól teljesítményekhez.
- **Így működik:** a háttérfolyamatnak két új módja van, a `--list-achievements`, valamint az `--unlock` / `--lock` a teljesítmények nevével; a Steam néhány másodpercig futónak mutatja a játékot, amíg olvas vagy ment.
- **Tesztek:** 8 új teszt (`test_achievement_view.py`), 272 összesen.

## [0.6.6] – 2026-12-19

### Hozzáadva – Free Packages: csak ajándékok, és a demók tényleg kikapcsolva
- **Csak ajándékok (−100%):** egy új szűrő kihagyja a mindig ingyenes (ingyenesen játszható) játékokat, és csak a határidős ajándékokat tartja meg, amelyek begyűjtés után örökre a tieid. Az alkalmazás közvetlenül a begyűjtés előtt megkérdezi a Steam áruházát (a válaszok egy hétig az `appdetails_cache.json` fájlban maradnak).
- **A demók tényleg kikapcsolva:** kikapcsolt *Demók* mellett most azokat a demókat is felismeri az áruházi adataikból, amelyek átcsúsznak a Steam keresésén, és kihagyja őket. Mindkét szűrő csak elrejti a csomagokat, és soha nem menti kihagyottként, így kikapcsolva minden visszajön.
- **Tesztek:** 5 új teszt (`test_cost_filter.py`), 264 összesen.

## [0.6.4] – 2026-12-19

### Biztonság – A Steam bejelentkezési sütijei a Windows Hitelesítőadat-kezelőjében
- **Nincs több süti olvasható szövegként:** Windowson a Free Packages két Steam-sütije (`sessionid`, `steamLoginSecure`) most a Windows Hitelesítőadat-kezelőjében van (*Vezérlőpult › Hitelesítőadat-kezelő › Windows rendszerbeli hitelesítő adatok*, bejegyzés: `SteamIdleAutomation/FreePackagesCookies`), a Windows-bejelentkezéseddel titkosítva. A `config.json` csak üres mezőket tart, így egy másolt vagy szinkronizált adatmappa már nem viszi magával a Steam-bejelentkezésedet.
- **Automatikusan átköltözik:** ha egy régebbi verzió sütiket hagyott a `config.json` fájlban, azok a következő indításkor átkerülnek, és a fájlból törlődnek. A két program közösen használja a bejegyzést, így elég egyszer bejelentkezni. A sütik mentésének kikapcsolása törli. macOS-en és Linuxon egyelőre marad a régi működés.
- **Tesztek:** 7 új teszt (`test_credstore.py`), 259 összesen.

## [0.6.3] – 2026-12-19

### Hozzáadva – Védett teljesítmények és visszatérítési védelem
- **A védett teljesítményeket átugorja:** néhány teljesítményt csak a játék saját kiszolgálója adhat meg (a Steam Achievement Manager *protected* néven jelöli őket). Az alkalmazás a Steam helyi gyorsítótárából olvassa ki őket (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), már nem próbálja feloldani, és befejezettnek számít egy játékot, ha csak védettek maradtak. A listában így látszanak: `🔒 n`.
- **Visszatérítési védelem:** a Steam a vásárlástól számított 14 napon belül, 2 óránál kevesebb játékidővel visszatéríti a játék árát. Az először látott játékokat az alkalmazás most békén hagyja, amíg el nem telik 14 nap, vagy össze nem jön 2 óra, így a pörgetés soha nem eszi meg a visszatérítési lehetőségedet. Megjegyzi, mikor látta először az egyes játékokat (`first_seen.json`, a két program közösen használja); a legelső indításkor minden játék réginek számít, így semmit sem tart vissza. Az ingyenes licencek nem számítanak, és egy játék kézi indítása továbbra is működik. Beállítás: *Visszatérítési védelem* (be), a napok és órák állíthatók.
- **Tesztek:** 8 új teszt (`test_refund_protected.py`), 252 összesen.

## [0.6.2] – 2026-12-19

### Hozzáadva – Free Packages: ellenőrzés begyűjtés előtt
- **A meglévő játékok egyenesen a Steam-fiókodból:** egyetlen kérés a Steamhez (`/dynamicstore/userdata`) felsorolja minden alkalmazásodat és csomagodat, a kívánságlistádat és a figyelmen kívül hagyottakat. A már meglévő csomagokat meg sem próbálja többé. A hozzá tartozó beállítás alapból be van kapcsolva.
- **Előellenőrzés:** begyűjtés előtt az alkalmazás megkérdezi a Steam áruházát, hogy a csomag olyan DLC vagy filmzene-e, amelynek az alapjátéka nincs meg neked, vagy nincs-e áruházi oldala a fiókodhoz (régiózár, eltávolítva). Ezeket azonnal kihagyja, és az okkal együtt menti, így egyet sem fogyasztanak el a 90 percenkénti ~30 aktiválásból. A válaszokat egy hétig tárolja (`appdetails_cache.json`). Beállítás: *Előellenőrzés* (be).
- **Új szűrők:** *A figyelmen kívül hagyott játékok maradjanak ki* (be) és *Csak a kívánságlistáról* (ki). Csak elrejtik a csomagokat, és nem mentik kihagyottként, így kikapcsolva minden visszajön.
- **Tesztek:** 9 új teszt (`test_store_userdata.py`), 244 összesen.

## [0.6.1] – 2026-12-19

### Hozzáadva – Portable változatok Linuxra és macOS-re
- **Linuxos AppImage:** minden kiadásban van most `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` és `…-linux-arm64-Portable.AppImage`: egy fájl, `chmod +x`, dupla kattintás. Semmi sem települ; a `.tar.gz` és a `.deb` marad, mint eddig.
- **macOS Portable ZIP:** a `…-Python-Tkinter-macos-arm64-Portable.zip` ugyanazt az alkalmilag aláírt `SteamIdleAutomation.app` alkalmazást tartalmazza, mint a `.dmg`, meg egy rövid útmutatót az első indításhoz. Csomagold ki, tartsd bárhol, indítsd el (első alkalommal jobb kattintás → megnyitás).
- **Adatmappa az AppImage mellett:** egy AppImage olyan ideiglenes mappából fut, amely minden indításkor változik. A program most az `.AppImage` fájlt tartalmazó mappát tekinti a sajátjának, így működik a program melletti *Adatmappa* és a mellé tett `libsteam_api.so` is.
- **Minden pull requestben ellenőrizve:** egy új ellenőrzés megépíti és röviden kipróbálja az AppImage-et (x86_64 + ARM64) és a macOS ZIP-et. 4 új teszt (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Javítva – Free Packages: a Steam valódi korlátja és érthető hibaüzenetek
- **Nincs több bejelentkezési hurok:** a Steam HTTP 403 válasza most azt jelenti, hogy *ez a csomag le van tiltva a fiókodnál* (régiózár vagy kivezetve), nem azt, hogy *kijelentkezett*. Korábban egyetlen ilyen csomag (például a 105502-es SubID) miatt az alkalmazás több ezerszer megújította a bejelentkezést. Egy vészfék is megállítja a láncolatot 10 percen belül 3 munkamenet-megújítás után.
- **A Steam valódi korlátja:** körülbelül 30 ingyenes licenc 90 percenként, nem 50 óránként. Az alkalmazás számolja a saját aktiválásait (a két program közösen), és magától szünetel, mielőtt a Steam visszautasítaná. Beállítások: *Steam-korlát: aktiválások legfeljebb*, és hogy hány percenként, 0 = ki, szabadon állítható. Az új telepítések 30 / 90 értékkel indulnak; a meglévők 50 / 60-nál maradnak, amíg nem módosítod.
- **A Steam mind a 84 eredménykódja:** minden választ előbb a száma szerint sorol be (megvan, korlát, hiányzó alapjáték, nem elérhető, átmeneti, fiók), a megjegyzés oszlop pedig az alkalmazás nyelvén mutatja a Steam üzenetét, szó szerint, ha a Steam hibaoldalt küld. Az alapjátékot igénylő vagy régiózáras csomagokat azonnal kihagyja, nem próbálja újra.
- **Kisebb napló:** 10 MB fölött a naplófájl `.1` nevet kap (legfeljebb 3 régi fájl marad meg).
- **Saját naplókorlátok (Napló lap):** oszd fel a naplót bármekkora méretnél vagy soha, és tarts meg bármennyi régi részt (0 = mind, a legrégebbi megy először). Egy megjegyzés elmagyarázza, hogy felosztás nélkül semmi sem törlődik magától, és csak a fájl ürítése szabadít fel helyet. Az ürítés most a régi részeket is eltávolítja; a naplózási szint a Beállításokból a Napló lapra költözött.
- **Tesztek:** 21 új teszt (`test_claim_limits.py`), 231 összesen.

## [0.5.9] – 2026-12-18

### Hozzáadva – keresőmező minden oszlopban
- **Keresés oszloponként:** minden táblázatban most közvetlenül az oszlopfejeknél van egy sor keresőmező. Írj a *Név*, *AppID*, *Játékidő*, *Állapot* … mezőbe, és csak az illő sorok maradnak. Több mező együtt is működik.
- **Kis keresőnyelv:** egyszerű szöveg (a kis- és nagybetű és a szórend nem számít), a `!demo` elrejti a találatokat, a `>20`, `<5`, `>=`, `<=`, `=` és `5..10` a cella első számát hasonlítja (órák, %, teljesítmények), az `a | b` bármelyiket megtalálja. Az *Esc* kiüríti a mezőt; az aktív mezők kiemelve látszanak.
- **Hol:** a könyvtár táblázatában (⏱ Játékidő / 🏆 teljesítmények) és a 🎁 Free Packages táblázatában. A futó játékok szűrés közben is frissülnek; a *#* oszlop a teljes listában elfoglalt helyet tartja meg.
- **Tesztek:** 10 új teszt (`test_column_filter.py`), 209 összesen.

## [0.5.8] – 2026-12-18

### Hozzáadva – Közös Setup Windowsra
- **Egy Setup mindkét programhoz:** az új `SteamIdleAutomation-v…-Combo-Setup.exe` egyszerre telepíti a Python/Tkinter és a Flutter/Dart változatot. Mindegyik program megkapja a saját nevét, mappáját, Start menübeli bejegyzését, eltávolítóját és frissítéskeresését; a közös Setup csak egymás után, csendben lefuttatja a két szokásos Setupot.
- **Frissítő is:** ismét elindítva a már telepített programokat frissíti, a meglévő mappájukban és ugyanazoknak a felhasználóknak. A *kész* oldal megmutatja, mi történik, például *frissítés: 0.5.7 → 0.5.8* vagy *új telepítés*.
- **Válassz:** mindkettő be van jelölve; vedd ki a pipát annál, amelyik nem kell. Az asztali ikonok és a telepítés utáni indítás nem kötelező.
- **Minden Setup egyben frissítő is:** a Python/Tkinter és a Flutter/Dart Setup most észreveszi a meglévő telepítést, és csak azt kérdezi, ami kell; nem jön újra licenc-, mappa-, Start menü- vagy feladatoldal. Megtartja a mappát, a parancsikonokat és a telepítés módját, bezárja a futó programot, és helyben frissítés előtt kiírja, hogy *Frissítés: 0.5.7 → 0.5.8*. A beállítások és az előrehaladás megmaradnak.
- **Minden pull requestben ellenőrizve:** egy windowsos teszt helyettesítő Setupokkal megépíti a közös Setupot, kétszer lefuttatja (telepítés, frissítés), és ellenőrzi, hogy két külön program van két mappában.

## [0.5.7] – 2026-12-18

### Hozzáadva – Telefonos távirányító
- **Irányítás a telefonról:** *Beállítások → Telefonos távirányító*. Kapcsold be, olvasd be a QR-kódot, és a telefon böngészője mutatja az áttekintést: előrehaladás, hátralévő idő, futó játékok, és indítás/leállítás a ⏱ Játékidőhöz, a 🏆 teljesítményekhez és a 🎁 Free Packageshez.
- **Mint egy alkalmazás a kezdőképernyőn:** iPhone-on a megosztás menüjében a főképernyőhöz adás, Androidon az alkalmazás telepítése. Sötét Steam-külső, angolul és németül.
- **Listák és egyes játékok:** Játékidő, Teljesítmények és Free Packages kereséssel és szűrőkkel; indíts vagy állíts le egy játékot egy koppintással; módosítsd az egyidejű játékok számát; olvasd a naplót.
- **Értesítések:** futás elindult, befejeződött vagy leállt, egy játék elérte a célját, csomagok kerültek be.
- **Biztonságos:** alapból ki van kapcsolva. Minden kéréshez kell a 8 karakteres párosítókód; 10 hibás kód egy percre zárolja az adott címet; az *Új kód* minden telefont leválaszt. A teljesítmények csak a telefonon adott megerősítés után indulnak. Útközben: Tailscale.
- **Egyetlen távirányító mindkét programhoz:** a Python/Tkinter és a Flutter/Dart ugyanazt az oldalt és ugyanazt az API-t szolgálja ki.
- **Felkészülve egy natív alkalmazásra:** dokumentált, verziózott API (`docs/REMOTE_API.md`) képességlistával, eseményfolyammal a push értesítésekhez, és egy alkalmazás által olvasható QR-formátummal.
- **Tesztek:** 13 új teszt (`test_remote_server.py`), 191 összesen.

## [0.5.6] – 2026-12-18

### Javítva – Egyetlen lista indítási sorrendben, és állapotlapok a Teljesítményekhez
- **Nincs rejtett játék induláskor:** játékidőcélnál csak a Steam valódi órái döntik el, mi van kész. A `done.json` fájlban egy korábbi futásból szereplő játékok nyitottnak látszottak, de induláskor szó nélkül kimaradtak (például 30 játék 25,x óránál a 26-ból).
- **Egyetlen lista, fentről lefelé haladva:** a ⏱ Játékidőben a futó, várakozó és nyitott játékok egy listában vannak, a választott sorrendben. Egy futó játék már nem ugrik egy felső tömbbe; ott áll, ahová az órái teszik, és élőben mászik feljebb.
- **A Teljesítmények lapjai:** mind, nyitott, kész, ellenőrzött (védett) és kihagyott a táblázat fölött, mint a Free Packages lapjai. Kiváltják a külön *Lista megjelenítése* ablakot.
- **Free Packages:** a *kihagyva* hivatkozás külön ablak helyett a kihagyottak lapját nyitja meg; az elutasítottak újrapróbálása a lapok mellett van.
- **Tesztek:** 178 összesen.

## [0.5.5] – 2026-12-18

### Hozzáadva és javítva – A játékidő sorrendje és megbízható megállás a célnál
- **Sorrend a ⏱ Játékidőhöz:** új sorrendmező a táblázat fölött: *A legkevesebb hátralévő idő elöl* (alapértelmezett, a célhoz legközelebbi játékok indulnak először), *A legtöbb hátralévő idő elöl*, név A → Z / Z → A, és *véletlen* (újrakeveréssel). A táblázatot és az indítási sort ugyanúgy rendezi, és `playtime_order` néven mentődik.
- **A várakozó játékok a valódi indítási sorrendben látszanak:** a táblázat név szerint sorolta fel őket, így a következők véletlennek látszottak. A következőnek induló játék most mindig legfelül van.
- **Az új játékok tartják a sorrendet:** az automatikus frissítés által talált játékok a választott sorrendbe illeszkednek be, nem a végére kerülnek.
- **Soha nem megy a cél fölé:** a várakozó játékok minden frissítéskor friss játékidőt kapnak, így az a játék, amely máshol szerzett játékidőt, nem indul újra a régi, túl hosszú hátralévő idejével. A célt már elérő játékok kiesnek, és soha nem indulnak el.
- **Tesztek:** 12 új teszt (`test_playtime_order.py`), 175 összesen.

## [0.5.4] – 2026-12-18

### Javítva – újra megtalálja az egész könyvtárat (1500+ cím a ~600 helyett)
- **Új Steam-gyorsítótárformátum:** az újabb Steam kliensek a helyi alkalmazáslistát már nem egyetlen fájlban (`appcache/appinfo.vdf`), hanem 256 kis fájlban tartják (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Az alkalmazás nem ismerte ezt a formátumot, nem talált helyi címeket, és csak azt mutatta, amit a Steam webes API-ja visszaad (körülbelül 600 meglévő és játszott játék). Visszajöttek a helyi Steam kliens ingyenes licencei, soha nem játszott ingyenes játékai, eszközei és szoftverei.
- Az egyetlen fájlt használó régebbi Steam kliensek továbbra is működnek.
- **Tesztek:** 2 új teszt, 163 összesen.

## [0.5.3] – 2026-12-18

### Hozzáadva – önálló program saját névvel, változásnaplóval és frissítéskereséssel
- **Egyértelmű név mindenütt:** az ablak címében, a Windows alkalmazáslistájában, a Start menüben és az asztali parancsikonon most ez áll: *Steam Idle Automation v0.5.3 (Python/Tkinter)*. A régi, *(Python)* nevű parancsikonokat frissítéskor lecseréli.
- **Saját változásnapló:** ez a fájl. A Flutter/Dart programnak sajátja van (`CHANGELOG-Flutter.md`).
- **Frissítéskeresés:** az alkalmazás induláskor újabb kiadást keres, és csak ennek a programnak a változásait mutatja. A *Frissítés most* letölti és elindítja a saját Setupját; a Portable példányok a letöltési oldalt nyitják meg. A Beállításokban megadható, hogy induláskor keressen-e újabb verziót, és azonnal is kereshetsz.
- **Új fájlnevek:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tesztek:** 7 új teszt (`test_updater.py`), 161 összesen.

## [0.5.2] – 2026-12-16

### Javítva – tiszta windowsos csomagok, valódi teljesítményszámok és a helyes verziószám
- **A Python és a Flutter már nem írja felül egymást:** mindkét windowsos telepítő ugyanazt az AppId-t, mappát és parancsikonnevet használta, így az egyik telepítése lecserélte a másikat, és a parancsikon rossz alkalmazást indíthatott. A Python-kiadásnak most saját AppId-je, mappája és *Steam Idle Automation (Python)* nevű parancsikonja van; a Flutter-kiadás *Steam Idle Automation (Flutter)* néven települ, és eltávolítja a mappájából a régi Python-maradékokat.
- **Egyértelmű fájlnevek:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` és `…-Python-Portable.exe`.
- **A teljesítményszámok az egész könyvtárhoz betöltődnek:** a Flutter alkalmazás játékonként egyszer kérdezte a Steamet (körülbelül 1800 kérés egyszerre); a Steam a legtöbbet visszafogta, és ezek a játékok *nyitott (?)* állapotban maradtak. Most kérésenként 100 játékra kérdez rá, mint a Python alkalmazás, a visszafogott kéréseket növekvő szünetekkel újrapróbálja, a teljesítmény nélküli játékokat (dedikált kiszolgálók, eszközök) pedig annak ismeri fel.
- **Mindenütt a helyes verzió:** az ablak címe és az oldalsáv rögzített *v2.2* / *v2.3* értéket mutatott; a verzió most egyetlen állandóból jön.
- **Tesztek:** 2 új Flutter-teszt (`ach_counts_test.dart`), 43 összesen.

## [0.5.0] – 2026-12-15

### Hozzáadva – Python alkalmazás: listasorrend, állapotlapok és kattintható csempék a Free Packageshez
- **Listasorrend** ugyanazzal a 8 választással, mint a Flutter alkalmazásban: teljesítmények (legtöbb/legkevesebb elöl), név A–Z / Z–A, AppID (legújabb/legrégebbi elöl), állapot és véletlen. Csak a már betöltötteket rendezi újra, nem olvassa be újra az áruházat.
- **Állapotlapok** a Free Packages táblázata fölött: *Mind*, *Nyitott*, *Hozzáadva* és *kihagyva*, mindegyik a számával.
- **Kattintható csempék:** a találatoké mindent mutat, a *Hozzáadva* a hozzáadottakhoz ugrik, a *Hátralévő idő* a nyitottakhoz.
- **Külön sorrend az áruház beolvasásához** (relevancia, legújabb, legjobb értékelések), `free_store_sort_by` néven mentve. A régi beállítások automatikusan átkerülnek, így a `free_sort_by` értékét most mindkét alkalmazás ugyanúgy olvassa (listasorrend).
- **A mentés megtartja a másik alkalmazás beállításait:** a Python alkalmazás a `config.json` mentésekor már nem dobja el azokat a kulcsokat, amelyeket csak a Flutter alkalmazás ismer.
- **Tesztek:** 8 új teszt (`test_free_view.py`), 154 Python-teszt összesen.

## [0.4.1] – 2026-12-14

### Javítva
- **Átkattintás a teljes méretű ablak bezárógombján Windows 10/11 alatt HiDPI-s és többmonitoros gépeken (`src/steam_idle/app.py`):**
  - A `tk.Tk()` létrehozása előtt bekapcsolva a Windows natív **monitoronkénti V2 DPI-kezelése** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` tartalékkal), az ablakméret és a táblázatsorok magassága pedig tisztán a `get_ui_scale()` segítségével méreteződik. Ez megszünteti a Windows 10/11 vegyes DPI-jű találati hibáját, amelynél a teljes méretű ablak jobb felső **X** gombjára kattintva a kattintás átmehetett, és bezárhatta a mögötte lévő teljes méretű ablakot (például egy böngészőt), a felületet pedig élessé teszi 4K-s/HiDPI-s kijelzőkön.
  - Újrabelépés elleni védelem (`_closing`) és 50 ms-mal késleltetett `root.destroy()` az `on_close()` függvényben, hogy a Windows mindig befejezze a `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` eseménykört az ablakunkon, mielőtt eltünteti.

## [0.4.0] – 2026-12-14

### Hozzáadva és javítva
- **Valós idejű élő átadás: Free Packages → Játékidő és Teljesítmények (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Minden csomag, amelyet a **🎁 Free Packages** szála sikeresen begyűjt, akár a folyamatos láncolatból, akár a várakozás korai feloldásának próbájából, akár egyetlen csomag jobb kattintásos begyűjtéséből, most **azonnal, valós időben (0 ms)** közvetlenül a `self.games` listába, valamint a **⏱ Játékidő** és a **🏆 teljesítmények** áttekintő táblázatába, számlálóiba és időbecsléseibe kerül (akkor is, ha a Játékidő/Teljesítmények nem fut, kézi újratöltés vagy a Steam webes API-jának gyorsítótára nélkül).
  - A futó **⏱ Játékidő** és **🏆 teljesítmények** ütemezője az újonnan begyűjtött játékot közvetlenül az élő sorába kapja (a teljesítmények aktív rendezése szerint); a **⏸ Készenlét** állapotú ütemezők rövid, 2,5 másodperces licencvárakozás után maguktól felébrednek, hogy a helyi Steam kliens a `SteamAPI_Init` előtt nyilvántartásba vegye az új licencet.
  - A `_merge_live_library()` megőrzi a frissen átadott, valós idejű játékokat a Steam webes API-jának késő válaszai közben is, így egy most begyűjtött játék soha nem villan el, a csak SubID-t tartalmazó importok pedig maguktól beütemeznek egy háttérben futó könyvtáregyeztetést.

## [0.3.9] – 2026-12-14

### Hozzáadva és javítva
- **Sötét Windows 10/11-címsor, amely fókusz nélkül is sötét marad (`src/steam_idle/app.py`):**
  - Natív Windows DWM-attribútumok (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) a főablakon és minden párbeszédablakon (`tk.Toplevel`), így eltűnt a világosfehér felső sáv, ha az ablak elveszíti a fókuszt.
- **Tiszta legördülő választás ott ragadó kék kiemelés nélkül (`src/steam_idle/app.py`):**
  - A `TCombobox` `selectbackground` / `selectforeground` színe a sötét mezőtémához igazítva, a szövegkijelölés pedig `<<ComboboxSelected>>` után minden legördülőben magától megszűnik (a teljesítmények sorrendje, a Free Packages rendezése, Beállítások, hibakeresési szint stb.).
- **Egyetlen elem indítása és begyűjtése jobb kattintással mindhárom módban (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Játékidő:** jobb kattintás bármely játékra → **▶ A játék pörgetése most** (egyetlen játékra szóló futást indít, vagy az `enqueue_games(..., front=True)` segítségével egy aktív játékidősor legelejére teszi).
  - **🏆 teljesítmények:** jobb kattintás bármely játékra → **🏆 A játék teljesítményeinek feloldása most** (azonnal indul, vagy egy aktív teljesítménysor elejére kerül).
  - **🎁 Free Packages:** jobb kattintás bármely csomagra → **➕ A csomag hozzáadása most** (ha kell, kikeresi a SubID-t, közvetlenül a háttérben begyűjti, frissíti az élő táblázatot és a `claimed_free.json` fájlt, és felébreszti a futó Játékidőt/Teljesítményeket).

## [0.3.8] – 2026-12-14

### Hozzáadva – Az első stabil többplatformos kiadás (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 és ARM64)
- **Teljes macOS Apple Silicon (ARM64) és Linux (x86_64 + ARM64) támogatás:**
  - **Steamworks-keresés minden platformon (`src/steam_idle/steamworks.py`):** magától megkeresi és ellenőrzi a gép rendszeréhez és processzorához illő natív Steamworks-könyvtárakat: **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (tisztán bejárva az `.app` és a Unity `.bundle` mappafáit), és **Linux** ELF64 (`x86_64` és `aarch64`) `libsteam_api.so`.
  - **Steam-mappák, beállítások és takarítás minden platformon (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Magától megtalálja a Steamet **macOS-en** (`~/Library/Application Support/Steam`) és **Linuxon** (natív `~/.steam/steam`, `~/.local/share/Steam`, valamint **Flatpak**- és **Snap**-telepítések).
    - A rendszer saját beállítási útvonalai (`~/Library/Application Support/Steam Idle Automation` macOS-en, `$XDG_CONFIG_HOME/steam-idle-automation` Linuxon, a macOS `.app` csomagot ismerő `app_dir()`).
    - A Steam kliens felismerése minden platformon (`pgrep`), és kíméletes **Steam-újraindítás** macOS-en (`Steam.app`) és Linuxon (natív és Flatpak).
    - Bővített Chromium/Chrome/Edge/Brave/Vivaldi-keresés a kis böngészőhöz macOS-en és Linuxon, és az elavult profilok biztonságos POSIX-takarítása.
  - **A Tkinter-felület csiszolása macOS-en és Linuxon (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Natív jobb kattintás macOS-en (`<Button-2>` és `Ctrl+Click`), sima érintőpados görgetés macOS-en és egérgörgő Linux X11 alatt (`<Button-4>`/`<Button-5>`) mindenütt, a rendszerhez illő betűtípusok, PNG-ablakikonok (`root.iconphoto`), platformfüggetlen `dll_missing` üzenetek, és egy végrehajtható `start.sh` indító a forráskódhoz.
- **Automatikus csomagolás több platformra és CI 4 rendszeren (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Csak a szabványos könyvtárat használó ikonkészítő, amely létrehozza az `assets/icon.ico`, `assets/icon.png` (256×256) és az Apple-féle `assets/icon.icns` (16–512 képpont) fájlt.
  - Minden kiadás most **8 fájlt** épít, próbál ki és tesz közzé 4 natív GitHub Actions-futtatón (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` és `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (alkalmilag aláírt `.app` csomag + `Applications` hivatkozás + útmutató az első indításhoz)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (hordozható + `install.sh` / `uninstall.sh` / `.desktop`) és `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (hordozható + `install.sh` / `uninstall.sh` / `.desktop`) és `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Forráskód-ZIP és GHCR-csomag:** `steam-idle-automation-0.3.8.zip` és `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Javítva
- **A teljesítmények táblázata és az indítási sor most 1:1 egyezik (nem ugrik az Indításra kattintva) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Korábban azok a játékok, amelyek már szerepeltek az `achievements_done.json` fájlban, de még maradtak kiszolgáló által védett / DLC-teljesítményeik (például `244 / 1001`), az Indítás előtt még **`○ nyitott`** jelzéssel látszottak a **🏆 teljesítmények** táblázat tetején, aztán az Indításra kattintva kimaradtak, így az egész lista egészen más játékokra ugrott, leállításkor pedig vissza.
  - Ezek a már feldolgozott címek most saját, egyértelmű **`✔ ellenőrizve (védett)`** (`ROW_CHECKED`) állapotot kapnak közvetlenül a valóban nyitott címek alatt, így az Indítás előtt látható nyitott sorok 1:1 egyeznek a `select_achievement_games()` eredményével (pontosan a választott sorrendben), és indításkor vagy leállításkor soha nem ugranak el, a **Kész** csempe pedig a pontos hátralévő számhoz igazodik.
- **Jobb kattintásos menü az áttekintő táblázatban (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Egy **`✔ ellenőrizve (védett)`** / **`✔ kész`** játékra jobb gombbal kattintva a **🏆 teljesítmények** alatt megjelenik a **↻ Teljesítmények újbóli ellenőrzése** (kiveszi az `achievements_done.json` fájlból, és élőben beállítja a sorba, ha a teljesítményfutás aktív), mellette pedig a **🌐 Az áruházi oldal megnyitása** és a **📋 AppID másolása**.

## [0.3.6] – 2026-12-14

### Hozzáadva
- **Beállítható feloldási és áttekintési sorrend a teljesítményekhez (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Új **Sorrend** legördülő közvetlenül a **🏆 teljesítmények** táblázata fölött (és vele összehangolva a **Beállítások → Extrák** alatt), a `config.json` fájlban `achievements_order` néven mentve, **7 rendezési móddal**:
    - **📈 Készültség (a 100%-hoz legközelebbi elöl)** *(alapértelmezett)*
    - **🏆 A legtöbb teljesítmény elöl (sok → kevés)**: a játékonkénti összes trófea szerint, a legtöbbtől a legkevesebbig
    - **🏆 A legkevesebb teljesítmény elöl (kevés → sok)**
    - **🎯 A legtöbb nyitott teljesítmény elöl**
    - **🔤 Név (A → Z)** és **🔤 Név (Z → A)**
    - **🎲 Véletlenszerű**: frissítéskor nem változik, a külön **🔀 Újrakeverés** gomb kattintásra új véletlen sorrendet ad
  - **A sor átrendezése élőben és pontos egyezés a táblázattal:** a sorrend módosítása (vagy a **🔀 Újrakeverés** gomb) azonnal frissíti az áttekintő táblázatot, a sor előnézeti ablakát és bármely **éppen futó** teljesítménysort (`Scheduler.reorder_pending`) az aktív játékok megszakítása nélkül; az újonnan begyűjtött vagy felfedezett játékok maguktól a választott sorrendbe illeszkednek, a várakozó sorok pedig pontosan a végrehajtás sorrendjében látszanak.

## [0.3.5] – 2026-12-14

### Javítva
- **A sikertelen véletlen ellenőrző próbák és várakozási próbák azonnal visszatérnek az eredeti helyükre (nincs több ott ragadt zöld sor) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Korábban a `run_deep_sanity_probe()` véletlen ellenőrző próbái `CLAIM_CLAIMING` jelzést adtak (ez zölddel a **🎁 Free Packages** lista tetejére tűzte a csomagot), és sikertelen próbánál soha nem állították vissza, így az elutasított véletlen próbák a várakozási körökön át végleg felgyűltek a lista tetején.
  - A sikertelen véletlen ellenőrző próbák (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) és a katalógus mélyéről vett sikertelen háttérpróbák várakozás közben most azonnal `"waiting"` jelzést adnak, így minden elutasított próba rögtön visszaugrik a pontos eredeti helyére (`○ Vár`), és nem marad a lista tetejére tűzve.
  - Megszűnt egy versenyhelyzet a háttérfolyamat és a felület között az `_upsert_free_row(..., update_state=False)` hívásban, így egy sorban álló `CLAIM_CLAIMING` rajzolás soha nem írhat felül olyan állapotot, amelyet a háttérfolyamat már `"waiting"` értékre állított; a várakozás utáni újraindításkor vagy a láncolat leállításakor pedig eltűnik minden ott maradt `CLAIM_CHECKING` / `CLAIM_CLAIMING` állapot.
- **Egyértelműbb állapotszínek a Free Packages táblázatában (`src/steam_idle/app.py`):**
  - A folyamatban lévő kérések (`⏳ Ellenőrzés…` / `▶ Hozzáadás…`) most **meleg borostyánszínűek (`#f0b429`)**, a **zöld (`#a4d007`)** pedig szigorúan azoké a csomagoké, amelyek **tényleg bekerültek** (`✔ Hozzáadva`), így a folyamatban lévő próbák nem tűnnek hozzáadott csomagnak.

## [0.3.4] – 2026-12-14

### Javult
- **Véletlen ellenőrző próba az egész katalógusból, ha 3 vagy több letiltott ingyenes csomag torlódik egymás után (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - A Steam 3 egymást követő elutasítása (`HTTP 500`) után, mielőtt az 50/óra várakozásba lépne, a begyűjtő most legfeljebb **2 friss, véletlen csomagot** is kipróbál a **teljes** hátralévő katalógusból (minden kísérletnél vadonatúj véletlen csomagot választ, a már próbáltakat soha nem ismétli).
  - Ha egy véletlen csomag sikerül (`CLAIM_OK`), 100%-ig biztos, hogy a Steam **nincs** várakozásban: mind a 3 egymást követő hiba azonnal beleszámít a 3×-os automatikus kihagyási korlátba, és a begyűjtés hamis várakozás nélkül folytatódik, akkor is, ha a katalógus legtetején 3, 10 vagy még több régiózáras vagy korhatáros csomag áll egymás mögött (és akkor is, ha az 1. véletlen próba balszerencsére megint egy letiltottba fut!).
  - A várakozás közbeni automatikus próbák is véletlenszerűen válogatnak a teljes függő katalógusból, így az elején torlódó csomagok soha nem akadályozhatják meg, hogy korán kiderüljön a várakozás vége.
- **Tisztább beállítás-összegzés a `debug_log.py` fájlban:** finomítva a `sessionid=` / `steamLoginSecure=` kitakarásának reguláris kifejezése, így az olyan, már megtisztított helyőrzőket, mint a `free_sessionid=<set len=24>`, nem írja át kétszer, a valódi hitelesítő adatokat viszont továbbra is mind kitakarja.

## [0.3.3] – 2026-12-14

### Hozzáadva
- **Kézi kihagyás jobb kattintásos menüből a Free Packagesben (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - A **🎁 Free Packages** bármely sorára jobb gombbal kattintva a sor azonnal kijelölődik, és megnyílik egy sötét, Steam-stílusú menü: **⏭ Csomag kihagyása** (vagy **↻ Kihagyás visszavonása**, ha már ki van hagyva), **🌐 Az áruházi oldal megnyitása** és **📋 AppID / SubID másolása**.
  - **Aktív várakozás közben is élőben működik:** egy szálbiztos élő réteg a kézi kihagyásokat közvetlenül átadja a futó Free Packages-láncolatnak és a várakozás közbeni próbáknak, így egy beragadt csomag már a következő próbánál kimarad, leállítás és újraindítás nélkül.
  - **Saját „👤 Kézzel kihagyva” kategória (`SKIP_CAT_MANUAL`):** a `claimed_free.json` fájlba mentve, a fő táblázatban pontosan *Kihagyva – Kézzel kihagyva* formában látszik (újraindítás után is), a kattintható **`X kihagyva ↗`** részletező ablakban pedig saját színkódú kategóriája és szűrője van (egykattintásos **↻ A kijelöltek újra** gombbal).

## [0.3.2] – 2026-12-14

### Javult
- **Mindig látható, nagyobb, kontrasztos görgetősávok az óriási katalógusokhoz (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Legalább 10%-os csúszka (`MIN_THUMB_FRACTION = 0.10`):** a húzható csúszka a **🎁 Free Packages** 25 000–100 000+ soránál is jó nagy marad (~35–45 képpont magas), és nem zsugorodik mikroszkopikus, 1–2 képpontos csíkká, miközben az 1. sortól a legutolsóig egyenletesen leképezi az egész listát.
  - **Állandó, szélesebb (~19 képpont), kontrasztos megjelenés:** acélkék csúszka (`#5a84ab`, 3 fogóvonallal, rámutatáskor és húzáskor `#7cc7f4` / `#66c0f4` színre világosodik) sötét `#12161d` sávon; soha nem olvad bele a panelbe, és nem tűnik el magától.
  - **Sehol sem vágódik le:** a függőleges görgetősávok előbb kapnak helyet (`side="right"`) a `VirtualTable` táblázatban, a Beállításokban, a kihagyottak ablakában és a sor ablakaiban, a Napló lap magától eltűnő, natív `ScrolledText`-görgetősávját pedig ugyanaz az állandó `ttk.Scrollbar` váltja ki.

## [0.3.1] – 2026-12-14

### Hozzáadva
- **A nem begyűjthető / régiózáras ingyenes csomagok automatikus kihagyása 3 igazolt elutasítás után (`src/steam_idle/freepackages.py`):**
  - Ha egyetlen ingyenes csomag **3-szor** egymagában elbukik egy Steam-hibával (például `HTTP 500` regionális korlátozás, korhatár vagy hibás licenc miatt), magától kimarad, és a `claimed_free.json` fájlba kerül, így többé nem állja el a sor elejét. A szám a **Beállítások → Free Packages** alatt, a hibák utáni automatikus kihagyásnál állítható (`0 = ki`).
  - **100%-ig biztos várakozás közben is:** az elutasításokat **csak** akkor számolja, ha ugyanabban a futásban egy későbbi begyűjtés sikerül (`CLAIM_OK`), ami bizonyítja, hogy a Steam nincs 50/óra várakozásban; a valódi várakozás alatt együtt elutasított érvényes csomagok soha nem maradnak ki tévesen. Az egyszer elbukottak újrapróbálása biztonságosan a működő csomagok közé keveredik, a várakozás közbeni próbák pedig továbblépnek a korábban elbukottakon, így egyetlen hibás csomag sem akadályozhatja meg, hogy korán kiderüljön a várakozás vége.
- **Kattintható „Kihagyva ↗” részletező ablak a „Hozzáadva” alatt (`src/steam_idle/app.py`):**
  - A **🎁 Free Packages** **Hozzáadva** csempéje alatt az **`X kihagyva ↗`** feliratra kattintva kereshető, kategória szerint szűrhető áttekintés nyílik **minden** kihagyott csomagról az AppID/SubID-vel, a kategóriával (**✖ Elutasítva (3×)**, **🔒 Alapjáték kell**, **– Nincs ingyenes SubID**, **● Már megvan**), a pontos okkal és az időponttal.
  - **Dupla kattintás / `Enter`** megnyitja a csomag Steam áruházi oldalát, és van egykattintásos **↻ A kijelöltek újra** és **↻ Minden elutasított újra** gomb is.

## [0.3.0] – 2026-12-14

### Hozzáadva
- **Beállítható, folyamatos hibakeresési napló (`src/steam_idle/debug_log.py`):**
  - **Három naplózási szint**, a **Beállítások → Extrák** alatt és közvetlenül a **📜 Napló** lap eszköztárában választható (azonnal érvényes, és a `config.json` fájlban megmarad):
    - **Ki (`off`):** semmit sem ír a lemezre (naplófájl sem jön létre).
    - **Csak a fontosak (`important`, alapértelmezett):** rögzíti a munkamenet kezdetét és végét, a beállítások és a tárolás változásait, a könyvtár betöltéseit, az indításokat, leállításokat, készenlétet és összegzéseket, a figyelmeztetéseket, hibákat és a nem kezelt kivételeket.
    - **Minden (`all`):** teljes diagnosztikai nyomvonal minden részről (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` áruházi HTTP/újrapróbálások/429/SubID/begyűjtés/várakozási próbák, `cleanup`, `crash`/`tk` kivételkezelők).
  - **Egyetlen folyamatos fájl, üres sorokkal a munkamenetek között:** minden napló folyamatosan a `steam_idle.log` végére íródik (újraindításkor soha nem íródik felül); minden új indítás **3 üres sort** és egy egyértelmű munkamenet-fejlécet szúr be (verzió, PID, rendszer, Python, szint, adatmappa).
  - **A titkok automatikus kitakarása:** a Steam webes API-kulcsai, a `sessionid`, a `steamLoginSecure` és a nyers Steam-tokenek mindig kitakarva (`<REDACTED>`) kerülnek a lemezre és a felületre.
  - **Bővített eszköztár a 📜 Napló lapon:** élő szintváltó, választható **Hibakeresési részletek megjelenítése itt** jelölőnégyzet (a `[DEBUG/...]` nyomvonalak ablakon belüli követéséhez), élőben látható fájlútvonal és -méret, valamint egykattintásos **📄 Naplófájl megnyitása**, **📂 Mappa megnyitása**, **🧹 Ablak ürítése** és **🗑 Fájl ürítése** gomb.

## [0.2.9] – 2026-12-14

### Javítva
- **A kis böngésző bejelentkezési sütijeinek átvétele Windows 11-es Microsoft Edge alatt (`src/steam_idle/steam_login.py`):**
  - Windows 11 alatt az Edge kompatibilitási réteg miatti újraindítója létrehozott egy gyermekfolyamatot (`--edge-skip-compat-layer-relaunch`), és ~0,3 mp után kilépett az eredeti PID-ből, ezért a `capture_steam_login()` azt jelezte, hogy „megszakítva”, miközben a bejelentkezési ablak nyitva maradt, és bejelentkezés után soha nem vette át a sütiket.
  - Most átadja az `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` és `--no-service-autorun` kapcsolót, a kis böngésző életjeleit a CDP-n (`/json/list` és WebSocket) figyeli az indító PID-je helyett, az elkülönített példányt kíméletesen, a CDP `Browser.close` parancsával zárja be (nem marad árva folyamat, és a sütik rendesen kiíródnak), indítás előtt feloldja a `steam_login_profile` esetleg ott maradt zárolását, és automatikus bezárás előtt az `/account/licenses/` helyett a Steam áruház szokásos kezdőlapját nyitja meg.

## [0.2.8] – 2026-12-14

### Hozzáadva
- **Beépített Steam-bejelentkezés a kis böngészőben és automatikus 24 órás munkamenet-megújítás (`src/steam_idle/steam_login.py`):**
  - **Egykattintásos `🌐 Steam-bejelentkezés` gomb** közvetlenül a **🎁 Free Packages** lapon és a **Beállítások → Free Packages** alatt: többé nem kell kézzel kiásni a `sessionid` és a `steamLoginSecure` értékét a böngésző fejlesztői eszközeiből (F12)!
  - Letisztult, keret nélküli kis böngészőablakot nyit (a Windowsra előre telepített Microsoft Edge-dzsel, vagy Chrome/Brave böngészővel) közvetlenül a Valve hivatalos `store.steampowered.com/login/` oldalán, elkülönített profillal (`Documents\Steam Idle Automation\steam_login_profile`). Jelszóval, Steam Guarddal és a Steam mobil QR-kódjával is működik; mindkét sütit magától átveszi és ellenőrzi a csak helyben elérhető CDP-n, majd a kis böngésző magától bezárul.
  - **A 24 órás sütik automatikus éjszakai megújítása:** ha a kis böngészőben egyszer bepipálod a Steam *„Emlékezz rám”* négyzetét, a Free Packages láncolata a lejárt 24 órás `steamLoginSecure` tokeneket csendben, a háttérben (`--headless=new`) megújítja, és megszakítás nélkül fut a nap 24 órájában. A Beállításokban van egy **✖ Bejelentkezési profil törlése** gomb is, amellyel bármikor tisztán kijelentkezhetsz.

## [0.2.7] – 2026-12-14

### Hozzáadva
- **Az egész sor kiemelése kijelöléskor, és dupla kattintásra a Steam áruház minden áttekintő táblázatban (`VirtualTable`):**
  - A **🎁 Free Packages**, a **⏱ Játékidő** vagy a **🏆 teljesítmények** bármely sorára kattintva az egész sor balról jobbra kiemelődik (`#2e5c8a`), és a kijelölés pontosan azon a játékon marad görgetés vagy élő újrarendezés közben is.
  - Dupla kattintás egy sorra (vagy `Enter`) közvetlenül megnyitja a játék vagy csomag Steam áruházi oldalát a böngésződben (`store.steampowered.com/app/<appid>/` vagy `/sub/<subid>/`).

### Javítva
- **A háttérfolyamat `UnicodeEncodeError: 'charmap'` összeomlása a csomagolt `.exe` fájlban (`entry.py` és `worker.py`):** kényszerített UTF-8 `errors="replace"` beállítással az `stdout`/`stderr` kimeneten, UTF-8 pufferes tartalék a `say()` függvényben, és védett `--worker` indítás, így a nem latin betűs vagy emojis teljesítménynevek soha többé nem váltanak ki PyInstaller-hibaablakot.
- **Teljes, 100%-os Free Packages-katalógus (`29,082 / 29,082` a `20,704 / 29,082` helyett):** a relevancia és a legtöbb teljesítmény szerinti beolvasás lapozása a Valve kiszámítható `Released_DESC` sorrendjére váltott (ez megszünteti a Steam folyton mozgó relevancia-indexéből eredő, oldalak közti ~15–35%-os ismétlődést), a hiányos régi gyorsítótár-bejegyzések pedig maguktól kiegészülnek, az összes tárolt teljesítményszám megtartásával.
- **A Steam-munkamenet éjszakai lejárta nem akaszt meg semmit, és a `sessionid` magától frissül:** mielőtt `CLAIM_AUTH_ERROR` miatt leállna, a `claim_free_license` most egyszer újra lefuttatja a `verify_session()` ellenőrzést, hogy frissítse a lecserélt `sessionid` sütit, vagy kizárjon egy átmeneti zavart; ha a sütik éjjel tényleg lejárnak (~24 órás Steam-korlát), a Free Packages egy helyben megjelenő állapotjelzéssel figyelmeztet, és nem fagyasztja le a felületet egy felugró ablakkal, miközben a Játékidő és a Teljesítmények tovább fut.

## [0.2.6] – 2026-12-14

### Javítva
- **A Free Packages beolvasója már nem áll le néhány ezer elem után (`src/steam_idle/freepackages.py`):**
  - **Türelmes, automatikus folytatás `HTTP 429` után, élő visszaszámlálással:** a Valve áruházi keresője ~20–30 oldal után 1–3 percre visszafogja a gyors kéréseket (ez korábban túllépte a 30 mp-es várakozási határt, és megszakította a beolvasást). A beolvasó most azonnal menti a gyorsítótárat, rugalmasan lassítja az oldalak ütemét (alapból `0,4 mp`, 429 után óvatosan növelve), magától kivárja a Valve korlátját (`15 mp → 30 mp → 60 mp …`) élő visszaszámlálással, és zökkenőmentesen folytatja, amíg 100%-os nem lesz (vagy kézzel nem szünetelteted).
  - **Átmeneti hálózati hibák, `IncompleteRead` és a katalógus közepén érkező üres oldalak kezelése:** most elkapja a `http.client.HTTPException` hibát (például `IncompleteRead`), magától újrapróbálja az `5xx`, időtúllépéses és csonka JSON-válaszokat, a katalógus közepén kapott üres oldalakat is újrakéri, és nem jelöli tévesen késznek a beolvasást, a felület szálában pedig minden váratlan beolvasási kivételt elkap, így a beolvasás soha nem áll le szó nélkül.

## [0.2.5] – 2026-12-14

### Hozzáadva
- **Automatikus frissítés indításkor és futás közben, plusz Készenlét / figyelő mód az új játékokhoz:**
  - **Friss könyvtár indításkor:** a **▶ Indítás** a **⏱ Játékidő** vagy a **🏆 teljesítmények** alatt most mindig előbb lekéri a legfrissebb Steam-könyvtáradat (a Teljesítményeknél a naprakész állással együtt), így az újonnan hozzáadott játékok azonnal sorra kerülnek.
  - **Rendszeres élő frissítés (`auto_refresh_minutes`, alapból `3 perc`, `0 = ki`):** amíg a Játékidő vagy a Teljesítmények fut vagy Készenlétben van, a könyvtár magától frissül a háttérben (biztonságos összefésüléssel, így az előrehaladás soha nem számít duplán, és nem ugrál visszafelé), és az újonnan felfedezett játékok azonnal a futó ütemezőkbe kerülnek.
  - **A Free Packages azonnal ébreszt:** ha a **🎁 Free Packages** új játékokat gyűjt be, egy összevont háttérfrissítés magától felébreszti a **🏆 teljesítményeket** és a **⏱ Játékidőt**, így az új játékok zökkenőmentesen feloldódnak és pörögnek.
  - **Készenlét / szünet mód (`watch_for_new_games`, alapból be):** ha a Játékidő vagy a Teljesítmények végzett minden nyitott játékkal (vagy 0 nyitott játékkal indul), **⏸ Készenlétben** marad (borostyánszínű jelzés a fejlécben, élő visszaszámlálás a következő ellenőrzésig), és várja az új játékokat, amíg kézzel rá nem kattintasz a **■ Leállítás** gombra. Az **Újratöltés** most futás és Készenlét közben is működik.

## [0.2.4] – 2026-12-14

### Hozzáadva
- **Virtualizált táblázatok a teljes katalógushoz (`src/steam_idle/virtual_table.py`): MINDEN csomag görgethető 60 FPS-sel:**
  - **🎁 Free Packages:** teljesen eltűnt a régi, 450 soros megjelenítési korlát (`active`/`pending`/`done`). Minden egyes betöltött és importált csomag (10 000–66 000+ bejegyzés) a görgethető listában van (aktív → minden nyitott/várakozó → minden hozzáadott/kihagyott → minden már meglévő), új **`#`** sorszámoszloppal és a látható tartomány élő jelzésével (`1–18. sor, összesen 66 122`).
  - **⏱ Játékidő és 🏆 teljesítmények:** a könyvtár áttekintő táblázata is a `VirtualTable` alapjára került, így a 10 000+ címes könyvtárak is akadás nélkül gördülnek.
  - **Gyors, gyorsítótárazott tulajdon-ellenőrzés:** a helyi Steam `packageinfo.vdf` tulajdonadatai gyorsítótárba kerülnek (30 mp-ig érvényesek, a könyvtár újratöltésekor elavulnak), így 66 000+ csomag valós idejű betöltése soha nem akasztja meg a felület szálát.

## [0.2.3] – 2026-12-14

### Hozzáadva
- **Alkalmazkodó becslés mind a 3 módhoz (`src/steam_idle/eta.py` + tartós `eta_stats.json`):**
  - **⏱ Játékidő:** előre és futás közben élőben is mutatja a hátralévő időt és a várható befejezés napját és idejét (`Ma HH:MM`, `Holnap HH:MM`, a hét napja vagy dátum), figyelembe véve a közös, 32 helyes készletet és a háttérfolyamat kimért többletidejét (vagy `∞` végtelen módban).
  - **🏆 teljesítmények:** a játékonként ismert nyitott teljesítményszámokból, a beállított késleltetésből és a Steam kliens megtanult, játékonkénti többletidejéből számol; mutatja a becsült időtartamot, a befejezés időpontját, a játék/óra ütemet és a pontosság fokát (`durva` → `tanul` → `precíz`).
  - **🎁 Free Packages:** külön **Várható vége (minden nyitott)** csempe, indításkor azonnali durva becsléssel, kiugrás elleni védelemmel az 50/óra időablak első 90 másodpercében, és empirikus Bayes-becsléssel, amely órákon és több napos futásokon át igazodik a valódi ütemhez, és a `Documents\Steam Idle Automation\eta_stats.json` fájlban megmarad (így 2+ nap futás után a becslés újraindításokon át is a pontos, hosszú távú ütemedet tükrözi), plusz élő **beolvasási becslés** az `⚡ ÖSSZES betöltése` közben.

## [0.2.2] – 2026-12-13

### Hozzáadva
- **Közös, 32 helyes Steam-készlet (`SteamSlotPool`) és teljesen független Indítás / Leállítás:**
  - A **⏱ Játékidő**, a **🏆 teljesítmények** és a **🎁 Free Packages** most teljesen függetlenül indítható és állítható le: az egyik leállítása már nem állítja le a többit, a Játékidő és a Teljesítmények pedig egyszerre is futhat, AppID-ütközés nélkül osztozva a Valve szigorú, 32 folyamatos korlátján.
  - Élő **32 helyes figyelmeztetés** a Beállításokban és a felső fejlécjelzésben is, amint az együttes kiosztás eléri a `32 / 32` értéket (például `31 Játékidő + 1 Teljesítmények`): figyelmeztet, hogy a Steamen ekkor indított további valódi játék nem gyűjt játékidőt.
- **Korlátlan óra menetenként (`hours_per_game = 0`) és végtelen mód:**
  - Ha a menetenkénti legtöbb óra `0`, nincs menetenkénti korlát, csak a **kívánt játékidő** számít (minden játék egyenesen a célig fut + 6 perc).
  - Ha a menetenkénti legtöbb óra és a **kívánt játékidő** is `0`, a pörgetés végtelen (`∞`) a Leállításig; a Beállításokban egyértelmű figyelmeztetés jelzi, hogy a játékok ekkor nem váltják egymást maguktól.
- **Az ÖSSZES ingyenes csomag betöltése valós időben + tartós gyorsítótár a lemezen (`Documents\Steam Idle Automation\free_cache.json`):**
  - **Minden** illő ingyenes csomagot betölt (nincs 250 elemes korlát!), 100-as oldalakban, élő teljesítménylekéréssel, közvetlenül a táblázatban élő csökkenő újrarendezéssel, ahogy a több teljesítménnyel rendelkező címek megérkeznek, újraindításkor és szűrőváltáskor azonnali gyorsítótáras feltöltéssel, valamint szüneteltetéssel és folytatással (`⚡ ÖSSZES betöltése` / `🔄 Újrakeresés`).
  - A begyűjtés most folyamatosan fut (alapból `free_batch_size = 0`), egyenesen az élőben rendezett katalógusból, miközben az új oldalak még érkeznek; az `x/50` adagjelzőt az összes illő csomagra vonatkozó teljes folyamatsáv váltja ki.

### Módosítva
- **Megszűnt a régi teljesítményfeloldó jelölőnégyzet a Beállítások → Extrák alatt:** a játékidő pörgetése és a teljesítmények feloldása most 100%-ban külön van választva, saját áttekintő alnézetekkel.

## [0.2.1] – 2026-12-13

### Hozzáadva
- **Automatikus próba várakozás közben (`free_cooldown_probe_enabled`, alapból 60 mp-enként):**
  - A **Beállítások → 🎁 Free Packages** automatikus láncolatról és várakozásról szóló részében állítható: a Valve gördülő 50/óra várakozása közben N másodpercenként (alapból 60 mp) kipróbálja az első elutasított csomagot. Ha korábban felszabadul hely (például mert előtte böngészőben vagy a SteamDB-n adtál hozzá csomagokat), a begyűjtés azonnal folytatódik, és nem várja ki a teljes 61 percet.
- **Veszteségmentes újrakezdés elölről a várakozás után (`probe_cooldown_ready` és `rejected_items`):**
  - Minden csomag, amelyet a várakozás alatt vagy közvetlenül előtte utasítottak el (akár kifejezett korlát, akár egymást követő HTTP 500-as elutasítások miatt), megmarad, és a várakozás végén a 0. helytől, a teljesítmények csökkenő sorrendjében újra sorra kerül: egyetlen játék sem marad le soha.

### Módosítva
- **A 🎁 Free Packages 3. alnézetként az Áttekintésbe költözött (`⏱ Játékidő` | `🏆 teljesítmények` | `🎁 Free Packages`):**
  - Tisztább felső navigáció (`Áttekintés`, `Beállítások`, `Napló`), és egy karcsú, tömör Free Packages-áttekintő kereső- és szűrőrésszel, amely a lehető legtöbb helyet hagyja az élő, 6 oszlopos táblázatnak.
- **A webes munkamenet és az automatikus láncolat beállításai a Beállításokba kerültek:**
  - A `sessionid` / `steamLoginSecure`, a `✔ Munkamenet ellenőrzése`, a sütik tárolása, az adag-, várakozási és késleltetési korlátok, az automatikus próba időköze és a láncolat lépései most rendezetten a **Beállítások** alatt vannak, egy kattintással elérhetően a **⚙ Munkamenet és lépések** gombbal.

## [0.2.0] – 2026-12-13

### Hozzáadva
- **Részletes élő áttekintés a 🎁 Free Packages lapon:**
  - Teljes, 6 oszlopos, színkódolt áttekintő táblázat (`Játék / csomag`, `App / SubID`, `🏆 teljesítmények`, `Forrás`, `Állapot`, `Részlet / ok`), amely helyben, élőben frissül (`○ Vár` → `⏳ Ellenőrzés…` → `▶ Hozzáadás…` → `✔ Hozzáadva` / `● Megvan` / `⏸ Várakozás` / `– Kihagyva` / `✖ Hiba`), adagonkénti folyamatsávval és jól látható visszaszámláló sávval várakozáskor.
- **🏆 Rendezés a legtöbb teljesítmény szerint (`achievements_desc`, a teljesítményes előbeállításoknál alapértelmezett):**
  - A még meg nem lévő ingyenes csomagok pontos teljesítményszámát ~2 mp alatt lekéri (`IPlayerService/GetTopAchievementsForGames/v1` 100-as adagokban API-kulccsal, vagy párhuzamosan a nyilvános `GetGlobalAchievementPercentagesForApp/v2` kulcs nélkül), és szigorúan csökkenő sorba rendezi a jelölteket, így előbb a legtöbb teljesítményt adó játékokat gyűjti be.
- **✔ Munkamenet ellenőrzése gomb és automatikus ellenőrzés induláskor (`verify_session`):** a `sessionid` és a `steamLoginSecure` sütit a `store.steampowered.com/account/licenses/` oldalon ellenőrzi, megmutatja a bejelentkezett fiók nevét, és magától frissíti a `g_sessionID` értékét.

### Javítva
- **CookieJar-alapú munkamenet-kezelés (megszünteti azt a 302-es átirányítási hurkot, amely miatt minden áruházi oldal kimaradt):** a `SteamWebSession` most valódi `http.cookiejar.CookieJar` tárolót használ, így a Steam `Set-Cookie` átirányításai tisztán lefutnak, és minden bejelentkezve megnyitott, ingyenesen játszható áruházi oldal kiadja a pontos `AddFreeLicense(subid)` értékét.
- **A Steam 50/óra várakozásának pontos felismerése:** várakozásként ismeri fel a HTTP 429-et, a JSON `success == 84` értéket, a `purchaseresultdetail` / `purchase_result_detail == 53` értéket, az angol és német korlátüzeneteket, valamint 3 egymást követő elutasítást (például HTTP 500), és a korlát miatt visszautasított vagy hibás elemeket soha nem temeti el végleg a `claimed_free.json` fájlban.

## [0.1.9] – 2026-12-13

### Hozzáadva
- **🎁 Free Packages és automatikus láncolat lap (folyamatosan fut a háttérben, soha nem áll meg úgy, mint egy böngészőlap):**
  - **Részletes Steam áruházi keresés ingyenes csomagokra, szűrőkkel:**
    - Egykattintásos előbeállítások: **📦 MINDEN csomag** (~66 ezer+), **🎮 Minden, demók nélkül** (~29 ezer+), **🏆 Demók nélkül + teljesítmények** (~10 ezer+) és **🎯 Játékok + teljesítmények** (~7600+).
    - Részletes típusjelölők (`Játékok`, `Demók`, `DLC-k`, `Szoftver / eszközök`, `Zenei albumok`, `Modok`), tulajdonságszűrők (`Csak Steam-teljesítményekkel`, `Csak játékkártyákkal`, `A már meglévők kihagyása`), választható kulcsszavas keresés, rendezés (`Relevancia`, `A legújabbak elöl`, `Legjobbra értékelt`) és élő előnézeti táblázat.
  - **SteamDB- / SubID-import:** illeszd be a SubID-ket vagy a `https://steamdb.info/freepackages/` oldalon lévő szkriptet; tisztán kiemeli a SubID-ket, és a már meglévő csomagokat közvetlenül az `appcache/packageinfo.vdf` alapján átugorja (<10 ms).
  - **A korlátot ismerő `AddFreeLicense`-begyűjtő:** tiszteletben tartja a Valve óránkénti 50 ingyenes csomagos korlátját, állítható adagmérettel (alapból 45), várakozással (alapból 61 perc) és kéréskésleltetéssel, kezeli a HTTP 429-et, és a `claimed_free.json` fájlban megjegyzi az állást.
  - **Automatikus láncolat elejétől a végéig:** zökkenőmentesen összefűzi a lépéseket: **1. Ingyenes csomagok hozzáadása → 2. Könyvtár újratöltése → 3. Teljesítmények feloldása → 4. Játékidő pörgetése**, választható **folyamatos ismétléssel**, amely a háttérben kivárja az óránkénti várakozást, és magától elhozza a következő adagot.
  - **Adatvédelem az első helyen a Steam webes munkamenetnél:** a `sessionid` és a `steamLoginSecure` alapból csak a memóriában marad (soha nem kerül naplóba, és a `config.json` fájlba is csak akkor, ha a sütik mentését te magad kapcsolod be).

## [0.1.8] – 2026-12-13

### Hozzáadva
- **Steam-maradványok automatikus takarítása (`cleanup_steam_leftovers`, alapból be):**
  - Miután egy háttérfolyamat végzett egy **nem telepített** játékkal (egyetlen Steam-könyvtárban sincs hozzá `appmanifest_<appid>.acf`), az alkalmazás magától eltakarítja az üres `steamapps/shadercache/<appid>` mappavázat (0 fájl) és a Steam által létrehozott, árva `HKCU\Software\Valve\Steam\Apps\<appid>` beállításkulcsot; a valóban telepített játékokhoz és a nem üres gyorsítótárakhoz soha nem nyúl.
- **Egykattintásos Steam-karbantartó gombok a Beállításokban:**
  - A **🧹 Steam-maradványok takarítása most** minden Steam-könyvtárban eltakarítja a korábban felgyűlt üres árnyaló-gyorsítótár-mappákat és árva beállításkulcsokat.
  - A **🔄 Steam újraindítása** kíméletesen újraindítja a Steam klienst (`steam.exe -shutdown` → újraindítás kijelentkezés nélkül), hogy azonnal eltűnjön a Steam memóriájában ragadt, „telepített” jelzés.
- Egyértelmű tipp a felületen (az áttekintésben, a Beállításokban és futás után a naplóban), amely elmagyarázza, hogy a Steamen ideiglenesen „telepítettként” megjelenő, nem telepített játékok 0 bájtot foglalnak a lemezen, és a Steam újraindításakor azonnal visszaállnak.

### Módosítva
- A háttérfolyamatok már nem állítják be a `SteamOverlayGameId` változót, így a Steam átfedése nem kapaszkodik fölöslegesen az ablak nélküli háttérfolyamatba.

## [0.1.7] – 2026-12-13

### Hozzáadva
- **Nem kötelező API-kulcs és SteamID64 (beállítás nélkül, azonnal működik):**
  - Ha nincs megadva Steam webes API-kulcs, az alkalmazás magától felismeri az aktív Steam-fiókot a `config/loginusers.vdf` fájlból (tartalékként a `userdata/` mappából), az egész könyvtárat közvetlenül a helyi Steam kliens gyorsítótárából tölti be, a helyben tárolt teljesítményszámokat pedig egy gyors, átugró elemzővel olvassa ki az `appcache/stats/*.bin` fájlokból (több száz játéknál is <1 mp).
  - Ha van megadva API-kulcs, az **vegyes módban** aktív marad (Steam webes API + helyi gyorsítótár), így minden eszköz felhős játékideje teljes, és a teljesítményszámok előre, 100%-ban megvannak.
- Élő **Aktív mód** jelzés és **ℹ️ Előnyök és hátrányok** összehasonlító ablak a **Beállítások** Steam-fiókról szóló (nem kötelező) részében, valamint részletes összehasonlító táblázat a `README.md` fájlban.

### Módosítva
- Az első indítás API-kulcs nélkül már nem kényszeríti ki a Beállítások lapot: a könyvtár azonnal betöltődik a helyi Steam kliensből.

## [0.1.6] – 2026-12-13

### Hozzáadva
- Külön **Játékok egyszerre (1–32)** beállítás a Teljesítmények módhoz (`achievements_max_parallel`, alapból **1**), teljesen függetlenül a játékidő pörgetésének párhuzamos korlátjától.
- Az ütem élő előnézete, a megerősítő ablak és a **Most fut** csempe (`0 / 1` a Teljesítmények nézetben, `0 / 30` a Játékidőben) most a Teljesítmények saját párhuzamos korlátját tükrözi.

## [0.1.5] – 2026-12-13

### Javítva
- Az **Indítás** gomb a **🏆 teljesítmények** áttekintőjében most közvetlenül a Teljesítmények módot indítja (és nem vált vissza a Játékidőre), a gomb felirata pedig magától igazodik (**▶ Indítás (Játékidő)** / **▶ Indítás (Teljesítmények)**).
- Élő, közérthető előnézet került a **Beállítások → Teljesítmények üteme** alá, így egy pillantásra világos a különbség a `Max. játékonként (0 = mind)` és a `Köz (mp)` között.
- A teljesítményekkel együtt futó játékidő-pörgetés most nem kérdezi le azoknak a játékoknak az adatait, amelyeknek nincs nyitott teljesítményük, és a kiszolgáló által védett teljesítmények már nem tartanak egy játékot örökre befejezetlennek.

## [0.1.4] – 2026-12-13

### Hozzáadva
- Teljes **teljesítmény-áttekintő** a játékidő-áttekintő mellett, közvetlenül az Áttekintés lapon váltható (**⏱ Játékidő** | **🏆 teljesítmények**):
  - A könyvtárad minden címét mutatja (elöl a futó játékok, aztán a nyitott teljesítményekkel rendelkezők, a 100%-hoz legközelebbiekkel kezdve, majd a kész (100%-os), a teljesítmény nélküli, a kizárt és a szűrt címek) `feloldott / összes` számmal, játékonkénti folyamatsávval és állapottal.
  - A teljesítmények összesített folyamatsávja minden beszámított, teljesítményekkel rendelkező játékra: mutatja a kész játékokat és az összes `feloldott / összes` teljesítményt is.
  - A teljesítményszámok automatikus háttérbetöltése az egész könyvtárra a Steam csoportos API-jával (`IPlayerService/GetTopAchievementsForGames/v1/`), valamint élő táblázat- és folyamatfrissítés minden feloldott teljesítménynél.
- A **Lista megjelenítése** most az aktív áttekintő módhoz igazodik (vagy a játékidősort mutatja, vagy a nyitott teljesítményekkel rendelkező játékokat a hátralévő számokkal).

### Módosítva
- A **🏆 Csak teljesítmények** magától átugorja a már 100%-os (és a 0 teljesítményes) játékokat, fölösleges háttérfolyamat indítása nélkül, előre veszi a 100%-hoz legközelebbieket, és az áttekintőt **🏆 teljesítményekre** váltja.

## [0.1.3] – 2026-12-13

### Hozzáadva
- A teljesítmények ütemének beállításai (a **Csak teljesítmények** módhoz és a játékidő pörgetéséhez is):
  - **Max. játékonként** (`--achievements-max`, `0 = mind`): korlátozza, hány teljesítmény oldódhat fel játékonként egy futásban. Azok a játékok, amelyeknek még maradtak zárolt teljesítményeik, nem kerülnek késznek jelölve az `achievements_done.json` fájlba, így a következő futás tisztán folytatja.
  - **Köz (mp)** (`--achievements-delay`, `0 = azonnal`): a beállított számú másodpercet vár két feloldott teljesítmény között, és minden egyes feloldás után meghívja a `StoreStats()` függvényt, így a Steam külön időpontokat jegyez fel, a Leállítás pedig továbbra is azonnal reagál.
- Választható közös **Adatmappa** a Beállításokban (alapból `Documents\Steam Idle Automation`, közös a telepített változatnak, a Portable `.exe` fájlnak és a forráskódból indításnak), váltható a közös Dokumentumok mappa, **A program mellett (hordozható)**, **AppData** és **Saját mappa…** között, **Tallózás…** és megnyitó gombbal. A meglévő `config.json` / `done.json` / `achievements_done.json` fájlok az első indításkor maguktól átkerülnek, az eredetik törlése nélkül.

### Módosítva
- A Beállítások lap most görgethető, így a mentés és a visszaállítás kisebb képernyőn vagy nagy Windows DPI-méretezésnél is elérhető marad.

## [0.1.2] – 2026-12-13

### Javítva
- A teljesítmények most az 1.35–1.49-es SDK olyan `steam_api64.dll` példányaival is működnek, amelyek nem exportálják a `SteamAPI_SteamUserStats_v011` vagy a `SteamUserStats()` függvényt: a burkoló most a `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` úton éri el az `ISteamUserStats` felületet, pontosan a DLL exportjaiból felismert ABI-verzióval (így nincs vtable-eltérés).
- A `load_stats()` most megvárja, amíg a felhasználó teljesítményállapota tényleg megérkezik a Steamtől (nem csak a sémában szereplő szám), ha kell, a visszahívások feldolgozása után egyszer újrapróbálja a `StoreStats()` hívást, és az automatikus DLL-keresésnél átugorja az 1.24 előtti, ősrégi, lapos teljesítményexport nélküli DLL-eket.

## [0.1.1] – 2026-12-13

### Javítva
- A windowsos kiadási munkafolyamat a futtatható fájlok próbáit most a `python packaging/build.py --smoke-test` paranccsal (`subprocess.run`) futtatja PowerShell helyett, így a Portable `.exe` és a Setup `.exe` megbízhatóan felkerül a GitHub-kiadásokba.

## [0.1.0] – 2026-12-13

### Hozzáadva
- A helyi Steam kliens könyvtárának beolvasója (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` és `userdata/<id>/config/localconfig.vdf`): megtalálja az ingyenes licenceket, a kevés játékidejű vagy soha nem játszott játékokat, és azokat a meglévő alkalmazásokat és eszközöket, amelyeket a Steam webes API-ja kihagy, a valódi helyi játékidejükkel és teljesítményjelzőikkel együtt.
- Azonnal használható windowsos futtatható fájlok, Python telepítése nélkül:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): egyetlen önálló `.exe`, amely közvetlenül maga mellett tárolja a beállításokat, az előrehaladást és a naplókat.
  - **Telepítő** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup telepítő Start menübeli bejegyzéssel, választható asztali parancsikonnal, eltávolítóval és rendezett adattárolással a `%APPDATA%\Steam Idle Automation` mappában.
- A `steam_api64.dll` automatikus megkeresése a telepített Steam-játékaidban (előnyben a modern, 64 bites, teljesítményeket támogató DLL; a kézzel a program mellé tett DLL továbbra is elsőbbséget élvez).
- Alkalmazásikon (`assets/icon.ico`), helyi építőszkript (`packaging/build.py`) és automatikus windowsos kiadásépítés a GitHub Actionsben.

### Módosítva
- A csomagolt futtatható fájlok a háttérfolyamatokat a `--worker` kapcsolóval indítják a `python -m steam_idle.worker` helyett.
- A könyvtár összegzése a naplóban most minden helyben felfedezett alkalmazást és eszközt számol, nem csak a telepítetteket.

## [0.0.9] – 2026-12-13

### Hozzáadva
- Több forrás: ingyenes licencek (`include_free_sub`), a Valve által még nem ellenőrzött címek, bármely Steam-könyvtármappába telepített összes alkalmazás, eszköz és szoftver, valamint a saját AppID-id.
- Szűrők az áttekintőben: Játékok, Ingyenes, Alkalmazások és eszközök, Saját AppID-k, meg névkeresés. Csak a szűrőkön átmenő címek pörögnek.
- 🔄 Újratöltés gomb; a könyvtár az ablak megnyitásakor magától betöltődik.

### Módosítva
- Az áttekintő mindig az egész könyvtárat mutatja: típus, órák (játszott / cél), készültség százalékban és állapot (fut, várakozik, nyitott, kész, kizárt, kiszűrt) minden címhez. A futó címek állnak elöl.
- Az összesített folyamatsáv most az egész könyvtárra vonatkozik (a kizárt és kiszűrt címek nem számítanak).

### Javítva
- A könyvtár betöltésekor fellépő hibaüzenet összeomlaszthatta az ablakot ahelyett, hogy megjelent volna.

## [0.0.8] – 2026-12-13

### Hozzáadva
- „🏆 Csak teljesítmények” gomb: minden olyan játék összes teljesítményét feloldja, amelynek van, játékidő pörgetése nélkül. Minden játék csak néhány másodpercig van nyitva, egyszerre legfeljebb a beállított számú. A kizárási lista továbbra is érvényes; a teljesítmény nélküli játékok kimaradnak.
- Külön állásfájl, az `achievements_done.json`; a készek listája játékonként mutatja a feloldott teljesítményeket, a napló pedig a futás összesítését.
- A háttérfolyamat `--achievements-only` kapcsolója.

## [0.0.7] – 2026-12-13

### Módosítva
- Az ennél hosszabban játszott játékok átugrása most a **kívánt játékidő**: minden játék csak addig fut, amíg épp túl nem ér a célon (+6 perc ráhagyás), például 12,5 óra játszva, 13 óra a cél → 0,6 órát fut. Az „óra játékonként” most egy futás felső határa.
- A sor a célhoz legközelebbi játékokkal kezdődik. A listanézet mutatja, meddig fog futni az egyes játék, a hátralévő idő becslése pedig minden játék saját futásidejével számol.
- A felső határ miatt félbehagyott játék nem lesz késznek jelölve, így a következő futás folytatja.

## [0.0.6] – 2026-12-13

### Hozzáadva
- Élő áttekintő: a futó játékok táblázata állapottal, lefutott és hátralévő idővel és folyamatsávval; csempék a futó, várakozó, kész játékokhoz és a teljes hátralévő időhöz; összesített folyamatsáv; listák a következő és az ebben a futásban befejezett játékokról.
- Modern, sötét dizájn lapokkal (Áttekintés, Beállítások, Napló).

### Módosítva
- A beállítások csoportosítva és elmagyarázva; a próba-AppID mezőjén egyértelműen látszik, hogy csak a próbagombhoz kell, az áttekintő pedig jelzi, hogy az Indítás magától betölti az egész könyvtárat.

## [0.0.5] – 2026-12-13

### Hozzáadva
- Grafikus felület (`start.bat`): mezők az API-kulcshoz (rejtve), a SteamID64-hez, a játékonkénti órákhoz, az egyidejű játékokhoz, a játékidőkorláthoz, a kizárási listához, a teljesítményekhez és a nyelvhez; gombok a próbához, a lista megjelenítéséhez, az indításhoz, a leállításhoz és a készek listájának törléséhez; élő napló és állapotsor.
- A könyvtár betöltése az `IPlayerService/GetOwnedGames` segítségével, a játszott ingyenes játékokkal együtt, érthető üzenettel hibás kulcs vagy privát profil esetén.
- Sor legfeljebb 32 párhuzamos játékkal, a kész, kizárt és régóta játszott játékok átugrásával; az állás a `done.json`, a beállítások a `config.json` fájlban.
- Becsült teljes időtartam a listanézetben.
- Minden játék tiszta leállítása a Leállításkor és az ablak bezárásakor.
- Naplófájlok: `steam_idle.log` (felület) és `test_worker.log` (próbaszkript).

## [0.0.4] – 2026-12-13

### Hozzáadva
- A `steam_idle.worker` háttérfolyamat: a `steam_api64.dll` segítségével (ctypes) egy játék AppID-jével jelentkezik be a Steamnél, a megadott ideig fut, majd tisztán leáll.
- Különböző SDK-verziók támogatása (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 és a régi elérő; nem kötelező `RequestCurrentStats`).
- Minden teljesítmény választható feloldása (`--achievements`, alapból ki).
- Leállítás leállítófájllal, a szülőfolyamat figyelésével vagy Ctrl+C-vel.
- `test_worker.bat`: próba dupla kattintással a 480-as AppID-vel (Spacewar), 2 percig.
- Automatizált tesztek hamis Steam-könyvtárakkal és egy teszt-munkafolyamat.

## [0.0.3] – 2026-12-13

### Javítva
- A kiadási munkafolyamat most sima gittel veszi elő a kódot, mert az `actions/checkout` nem támogatja az SHA-256-os tárhelyeket.

## [0.0.2] – 2026-12-13

### Hozzáadva
- A projekt váza: README, MIT licenc, `.gitignore`, változásnapló.
- Automatikus kiadási és csomagolási munkafolyamat (GitHub Actions).
- Telepítési útmutató és ütemterv.
- A README és a változásnapló fordítása 16 nyelvre (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Hozzáadva
- Az első commit: a tárhely a README-jével.
