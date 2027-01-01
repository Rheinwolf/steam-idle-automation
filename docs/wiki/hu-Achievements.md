# Teljesítmények 🏆

> A teljesítmények **alapból ki vannak kapcsolva**. A feloldásuk a te döntésed: sok játékos csalásnak tartja a saját profiljában, és néhány játék reagál rá.

## Módok

- **Csak teljesítmények:** a program végigmegy a teljesítményekkel rendelkező játékokon, és feloldja őket, játékidő pörgetése nélkül (játékonként 5 másodperces munkamenet).
- **Teljesítménynézet játékonként** (0.6.7): jobb kattintás egy játékra › *Teljesítmények …*, és minden teljesítmény látszik a feloldási arányával. Oldj fel vagy **zárolj vissza** egyes teljesítményeket.
- **Természetes feloldás** (0.6.8): előbb a leggyakoribb teljesítmények (a világszintű feloldási arány szerint), köztük véletlen szünetekkel: igazi játéknak látszik, nem 50 trófeának egyetlen másodperc alatt.

## Beállítások

| Beállítás | Jelentés |
|---|---|
| Játékok egyszerre (`achievements_max_parallel`) | külön a játékidőtől, alapból 1 |
| Legtöbb játékonként (`achievements_max`) | `0` = mind |
| Szünet köztük (`achievements_delay_seconds`) | másodperc két teljesítmény között |
| Véletlen eddig (`achievements_delay_max_seconds`) | természetes feloldásnál: véletlen szünet a két érték között |
| Természetes sorrend (`achievements_natural`) | előbb a gyakoriak |
| Sorrend (`achievements_order`) | készültség, legtöbb/legkevesebb teljesítmény, legtöbb nyitott, név, véletlen |

## A feloldás tempója, mint egy végigjátszásnál (1.5.4)

A teljesítménymódhoz: a sorrend és a szünetek egy valódi végigjátszást követnek a másodpercek állandó száma helyett. Minden játék a teljes idejéig nyitva marad, és megtartja a helyét. Egyjátékos teljesítményekhez való, a saját fiókodon; a kizárási lista (többjátékos és csalásellenes játékok) továbbra is érvényes.

- **Sorrend és szünetek a világszintű feloldási arányokból:** előbb a gyakori teljesítmények, és minél ritkább a következő, annál hosszabb a szünet. Te adod meg a játékonkénti órákat vagy a teljesítményenkénti átlagos perceket.
- **Vagy mint egy barát nyilvános profilja:** ugyanaz a sorrend és ugyanazok a szünetek, mint a barát feloldási időpontjaiban, ha szeretnéd, gyorsabban. Azok a teljesítmények, amelyek a barátnak nincsenek meg, és azok a játékok, amelyeket a profil nem mutat, a világszintű arányokat követik, vagy zárva maradnak, ahogy választod.
- **Alapból ki van kapcsolva, minden érték állítható:** új beállításcsoport: *A feloldás tempója (mint egy végigjátszásnál)*, véletlen eltéréssel, a legrövidebb és leghosszabb szünettel és élő előnézettel (`ach_pace_*` a `config.json` fájlban). A kizárási lista továbbra is érvényes, a leállított futás később folytatódik, és a Steam mint mindig, a valódi feloldási dátumot mutatja.

## Feloldási tempó valódi profilok alapján (2.5.4)

- **Több profil:** akár öt nyilvános profil szolgálhat sablonként. Az alkalmazás az első megfelelőt veszi, vagy azt, amelyiknek a legtöbb teljesítménye van. Kihagyja azokat a profilokat, amelyek privátok, túl kevés feloldási időpontjuk van, vagy a legtöbb teljesítményt ugyanabban a pillanatban kapták.
- **Az idődhöz igazodik:** átveheted a sorrendet és a szüneteket, vagy csak a sorrendet, és az egész sablont a kívánt órákra nyújthatod vagy zsugoríthatod. A profilból hiányzó teljesítmények oda kerülhetnek közé, ahová a világszintű arányuk illik. Kérésre éjszaka semmit sem old fel.
- **Előnézet játékonként:** egy játék teljesítményeinél a „Temposablon” megmutatja a sorrendet, a szünetet és a várható időt, mielőtt bármi történne. Minden játéknak saját profilja lehet.
- **Keveset őriz meg:** csak a teljesítmények nevét és a köztük lévő másodperceket, se nevet, se SteamID-t, se dátumot. Egy szüneteltetett játék ugyanazzal a sablonnal folytatja, internet nélkül is (30 nap, állítható, a gyorsítótár oldalán törölhető).

## Elveszett 100%: befejezett játékok, amelyek új teljesítményeket kaptak (3.2.0)

Egy fejlesztő teljesítményeket ad egy játékhoz, amelyet te rég befejeztél, és a játék csendben 100% alá esik. A program megjegyzi a tökéletes játékaidat, összeveti őket a Steammel, és szól, ha ez történik. Webes API-kulccsal magát a Steamet kérdezi; nélküle csak a Steam-kliens fájljait olvassa ezen a PC-n, így néhány változás későn derül ki.

- **A program figyeli a tökéletes játékaidat:** ha egy fejlesztő új teljesítményeket ad egy régen befejezett játékodhoz, vagy visszaállít néhányat, a játék csendben 100% alá csúszik. Most üzenetet kapsz, és egy lista mutatja, melyik játékról van szó, mikor történt, és hány teljesítmény hiányzik.
- **Vissza a 100%-ra:** te választod meg, hogy a teljesítménymód azonnal elővegye-e az ilyen játékokat, várjon néhány napot, vagy rád hagyja őket. A listában egy gomb egy játékot vagy az összeset átadja, kérdés után.
- **Javítva:** egy egyszer befejezett játékra a teljesítménymód soha többé nem nézett rá, így a később érkező teljesítmények örökre zárva maradtak.
- **Minden állítható:** milyen gyakran nézze meg, mit jelezzen és hány új teljesítménytől, a Steam-család játékai, üzenetek a PC-n és a telefonon.
- **Android és iPhone:** ugyanez a lista ugyanezekkel a gombokkal, a Teljesítmények oldalon, és az első oldalon is, amint van nyitott játék.

## Leggyorsabb 100%, útmutatókeresés és teljesítmények az idő során (1.6.5)

- **Melyik játék van majdnem kész?** A *Leggyorsabb 100%* az áttekintésben és a statisztikákban aszerint rangsorolja a befejezetlen játékaidat, mennyi áll még az útban, a még hiányzó teljesítmények világszintű feloldási arányából. A ráfordítás pontszám a játékok összevetéséhez, nem óraszám.
- **Útmutató minden teljesítményhez:** az *Útmutató keresése* pontosan erre a teljesítményre keres rá a Steamen, a Google-ben, a DuckDuckGóban, a Bingben, a YouTube-on vagy egy általad megadott címen.
- **Teljesítmények az idő során:** a statisztikákban oszlopdiagram mutatja a feloldásaidat naponta, hetente, havonta vagy évente, a legjobb nappal és az egymást követő napokkal. API-kulccsal az időpontok a Steamtől jönnek, nélküle a Steam kliens ezen a PC-n lévő fájljaiból. Minden lehetőség a beállításokban van (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listák

Lapok: **Mind / Nyitott / Kész / Ellenőrizve / Kihagyva**. Az *ellenőrzött* játékokban semmit sem lehetett feloldani (például kiszolgáló által védett teljesítmények).

- **A védettek újrapróbálása:** a Teljesítmények lapjainál új gomb van a védettek újrapróbálásához, mint a kihagyottaké a Free Packagesben. Minden címet visszaküld az *Ellenőrizve* lapról a *Nyitott* lapra, és a következő teljesítményfutás újra megnézi a Steam mostani listája alapján. A Steam által védettként (csak kiszolgálóról adhatóként) jelölt teljesítményeket továbbra sem tudja semmilyen eszköz feloldani; az újrapróbálás akkor segít, ha egy játék frissült, vagy korábban valami nem sikerült. (0.9.4) A 0.9.6 óta az *🔁 Újra próbálás ▾* gomb csak az *Ellenőrizve* lapon jelenik meg, elkülönítve és szám nélkül; a menüje az összes védett címet kínálja, egyetlen címet jobb kattintással lehet újrapróbálni.
- **Nincs licenc:** egy ingyenes hétvége, visszatérítés vagy kölcsönzés után a játék a listában marad, de a Steam már nem indítja el. Az ilyen játékok ellenőrzöttnek számítanak, és nem hibáznak minden futásban; maguktól visszajönnek, ha megvan a licencük. (1.7.5)
- **A futás továbblép:** a Steam nem oldja fel az olyan DLC teljesítményeit, amely nincs a fiókodon, a program mégis mindegyiknél bekopogott. Most előbb megkérdezi a Steamet, kihagyja őket, kipipálja a játékot, ha minden más kész, és átadja a helyét a következőnek. A fejlesztő által archivált teljesítmények is kimaradnak. (2.4.5)
- **„Hiányzó DLC-k”:** a teljesítménylista fölötti gomb minden ilyen DLC-t megmutat a játékával, a teljesítmények számával és az árral. Az ingyenes egy kattintással megnyílik a Steamen; a program magától soha semmit sem vesz meg és nem ad hozzá. (2.4.5)
- **Magától visszajön:** amint a DLC a fiókon van, 10 perccel azután, hogy megnyitottad a Steamen, vagy 7 nap múlva a játék újra nyitott. Mindez állítható vagy kikapcsolható. (2.4.5)
- **Nincs szünet elutasítás után:** ha a Steam visszautasít egy teljesítményt, a program már nem vár a következő előtt. (2.4.5)
- **Sorszámok:** a bal szélen álló szám az éppen látható lista szerinti helyet mutatja. Csak tájékozódásra való görgetés közben, semmit sem rendez; a sorrend a menüből jön. A beállításokban kikapcsolható. (1.7.6)

## Védett teljesítmények

Néhány játék a saját kiszolgálóin tartja a teljesítményeit. A program elolvassa a Steam sémáját (`appcache/stats/UserGameStatsSchema_<id>.bin`), és átugorja őket ahelyett, hogy újra meg újra próbálkozna. A Steam által elutasított játékok (például indítási hiba) az adott futásból kimaradnak.

## Számok előre

API-kulccsal minden játéknál azonnal látod a *feloldott / összes* számot, és a 100%-os játékok maguktól kimaradnak. Kulcs nélkül csak azoknál a játékoknál látszik szám, amelyeket a Steam már eltárolt.

**Kétféle teljesítményszámlálás** (1.0.9): a *Teljes könyvtár* minden meglévő játékod minden teljesítményét számolja. A *Mint a Steam-profil* kihagyja azokat a játékokat, amelyeket az áruház a „Steam is learning about this game” felirattal jelöl; ezeket a Steam nem számolja a profil teljesítmény-bemutatójában és a befejezett játékok között. Mindkettő be- és kikapcsolható a Beállításokban, a természetes feloldás mellett. Az első ellenőrzés 2 másodpercenként egy áruházi oldalt olvas, és utána megjegyzi (`profile_features_cache.json`). Azokat a játékokat, amelyeknek már nincs áruházi oldaluk, nem lehet ellenőrizni, ezért beszámítanak. Az 1.1.3 óta a beállítások mutatják, hol tart ez az ellenőrzés, az *Ellenőrzés újrakezdése …* pedig teljesen törli a gyorsítótárat, és minden játékot újra megnéz. Az 1.1.3 óta minden játék áruházi oldalát elolvassa; a „100-nál több teljesítmény” vagy a játékkártyák nem bizonyítják, hogy egy játék számít.

**A teljes Steam-katalógus** (1.1.9): ha a teljes Steam-katalógus tárolása be van kapcsolva, az alkalmazás nem csak a könyvtáradat ellenőrzi, hanem a Steam minden alkalmazását, előbb a saját játékaidat, aztán a többit. Az új játékok így már ismertek, mire megérkeznek. A *Katalógus frissítése* csak az új és megváltozott alkalmazásokat kérdezi le (naponta egyszer magától is), a *Katalógus újraépítése …* törli a `steam_catalog.json` és a `profile_features_cache.json` fájlt, és nulláról kezdi. Az első teljes futás körülbelül két napig tart a háttérben. Kell hozzá a webes API-kulcsod és a SteamID64-ed.

**Minden a katalógusban** (1.2.0): a katalógus minden alkalmazás áruházi adatait is megőrzi: fajta (játék, demó, DLC, mod, szoftver, filmzene …), ár, kedvezmény, és hogy van-e teljesítménye vagy játékkártyája. Teljesítményszámot és Steam-profil-ellenőrzést csak a teljesítményekkel rendelkező alkalmazásokhoz kér. A *Katalógusstatisztika* mutatja az összesítést.

**A Steam-profil ellenőrzése újra az egész katalógusra kiterjed (előbb a számok, 429-nél lassít)** (1.2.8): az áruházban *Steam-teljesítményekkel* jelölt játékokat akkor is ellenőrzi, ha a pontos számuk még ismeretlen, és az egész katalógust beveszi, amint megvannak a számok, nem várja meg az áruházi adatokat.

**A teljesítmények lehetőségei** (1.2.0): a Teljesítmények lap most azt is mutatja, hány teljesítményed lehetne, ha minden ingyenes csomagot beváltanál, és azokban minden teljesítményt feloldanál (*Lehetőségek …*: a teljesítményeid, a még hiányzó ingyenes csomagok, azok teljesítményei, az összeg, ami még nyitott, és a legtöbb teljesítményt adó ingyenes csomagok). A már meglévő alkalmazások egyszer számítanak.

**Táblázat: mi lehetséges az egész Steamen** (2.2.1): **Minden egy pillantásra:** a Teljesítmények lapon egy kis táblázat három sora: *Könyvtár*, *Az összes ingyenes csomaggal* és *A Steam összes játéka*. Mindegyik mutatja a játékokat, a teljesítményeiket, ami már megvan, és a *Steam számolja* alatt azt a részt, amely a profilodon látszik. Minden sor magában foglalja a fölötte lévőt. **Nincsenek kitalált számok:** az utolsó sorhoz a tárolt Steam-katalógus kell; addig ezt írja ki, nem nullát mutat. Amíg vannak ellenőrizetlen játékok, a *≥* azt jelenti: „legalább”. A már nem árult játékok kimaradnak, és egy megjegyzés mondja meg, hány teljesítményről van szó. **Állítható:** a *Táblázat* gomb összecsukja, az oszlopok, a már nem árult játékok és a demók a beállításokban kapcsolhatók. Alacsony ablakban a lista van elöl, a gombra kattintva a táblázat akkor is megjelenik.

## Statisztika- és teljesítményszerkesztő (1.3.7)

Jobb kattintás egy játékra, és a statisztikák szerkesztése megnyitja a játék minden statisztikáját: név, jelenlegi érték, alapérték és a játék által szabott határok. Koppints egy sorra, írj be új értéket (`1 000`, `1,5` és `1.5` is működik), és nyomd meg a *Mentés* gombot. Mielőtt bármi a Steamhez kerülne, a program ellenőrzi a játék szabályait: a legkisebb alatti, a legnagyobb fölötti, vagy csak növelhető statisztikánál a korábbinál kisebb értéket letiltja; ha az ugrás nagyobb, mint amit a játék mentésenként enged, vagy nagyon nagy a módosítás, figyelmeztet. A 🔒 a védett statisztikákat jelöli (csak a játék kiszolgálója módosíthatja), a ⌀ az átlagértékeket (csak olvasható).

Minden mentés előtt a régi értékek az adatmappa `stats_backups/<AppID>/` mappájába kerülnek; a *Biztonsági mentés …* visszateszi őket. A minden visszaállítása (előbb a beállításokban kell bekapcsolni) minden statisztikát alaphelyzetbe állít, kérésre minden teljesítményt is; ezt a Steam nem tudja visszacsinálni. Minden lehetőség itt van: *Beállítások → Statisztika- és teljesítményszerkesztő*; lásd a [beállítások leírását](hu-Settings-Reference).

## Teljesítménykészletek célokkal (2.5.9)

- **„Készletek” lap:** jobb kattintás egy játékra → teljesítmények → „Készletek”. Minden frissítés, DLC vagy osztály, amelyet a Steam készletként tart nyilván, saját sort kap sávval, azzal, mi van még hátra, és mi nem érhető el.
- **Készletenként egy cél:** 50%, egy egyszerű szám vagy 0, ha egy készletet békén hagynál. A célig való feloldás pontosan ennyit old fel, alapból előbb a leggyakoribbakat.
- **A futás tartja magát hozzá:** ha minden készlet elérte a célját, a játék kipipálva, és a helye a következőé. Új cél megadásakor újra megnyílik.
- **Kézzel is:** a hiányzó DLC-k és az archivált teljesítmények 🧩 jelet kapnak, és kimaradnak, ha te magad oldasz fel, ahogy a futás eddig is tette.
- **Őszinte eredmény:** mentés után a program újra megnézi, és megmondja, mennyit hagyott ki, utasított vissza vagy vont vissza a Steam.
