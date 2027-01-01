# Free Packages 🎁

A Steam rendszeresen ad ingyen játékokat, DLC-ket és eszközöket („ingyenes licencek”). A program megtalálja és a fiókodhoz adja őket, mint egy gyűjtő, aki végigsétál a bolton, és minden ingyenes mintát elvesz.

## Bejelentkezés

A begyűjtéshez Steam áruházi bejelentkezés kell (`sessionid` + `steamLoginSecure` süti).

1. 🎁 lap → **🌐 Steam-bejelentkezés**. Megnyílik egy kis böngészőablak (Edge/Chrome/Brave).
2. Jelentkezz be a szokásos módon (Steam Guarddal együtt). Az ablak magától bezárul.
3. A sütik a `config.json` fájlban tárolódnak, minden rendszeren AES-256-GCM titkosítással (az 1.3.6 óta; korábban a Windows a Hitelesítőadat-kezelőben tartotta őket), soha nem olvasható szövegként. Az *Emlékezz rám* 24 óránként megújítja őket a háttérben.
4. **Az 1.2.7 óta** a bejelentkezés a frissítéseket és újraindításokat is túléli: ha a program sütik nélkül indul, a háttérben kiolvassa őket a kis böngészőből (az megőrzi a saját Steam-bejelentkezését). A bejelentkezési ablak bezárása *megszakításnak* számít.
5. **Időben megújítva:** a Steam-bejelentkezés lejárta előtt legfeljebb három órával a program a háttérben frisset kér, a Free Packages megszakítása nélkül. Ehhez bejelentkezéskor egyszer pipáld be az *Emlékezz rám* négyzetet. A kis böngészőablak most rendesen bezárul, így a bejelentkezés tényleg megmarad. **Csak a Free Packages vár:** ha mégis újra be kell jelentkezned, a játékidő és a teljesítmények tovább futnak. Bejelentkezés után a Free Packages ugyanazzal a csomaggal folytatja. Egyetlen üzenet sem tartja fel többé az egész programot. (2.0.0)

## Keresés és szűrők

- Típusok: játékok, demók (alapból ki), DLC, szoftver, zenei albumok, modok.
- Csak teljesítményekkel (be), csak játékkártyákkal, keresőszó.
- **Csak ajándékok** (`free_only_promos`): csak határidős -100%-os ajánlatok, ingyenesen játszhatók nélkül.
- **Csak a kívánságlistáról**, a figyelmen kívül hagyott alkalmazások kihagyása, a már meglévők kihagyása.
- Illessz be egy SubID-listát a **SteamDB**-ről.

### Finomszűrő a Free Packageshez (1.5.1)

- **Szűrés értékelés, címkék és nyelv szerint:** a Free Packages szűkíthető a legalacsonyabb értékeléssel (a pozitív értékelések aránya, az értékelések legkisebb száma), kívánt és nem kívánt címkékkel és nyelvekkel, ha szeretnéd, csak teljes szinkronnal. Az önálló értékelés nélküli DLC-knél és demóknál az alapjáték értékelése számít. Semmit sem dob ki: lazíts a szűrőn, és a címek azonnal visszajönnek.
- **A játéktesztek külön típus:** alapból ki van kapcsolva. A nyitottakhoz közvetlenül csatlakozik, a zártakhoz csak akkor kér hozzáférést, ha engedélyezed. Nem számítanak bele a Steam aktiválási korlátjába.
- **A begyűjtés szünetel, amíg játszol:** ha olyan játék fut, amelyet nem a program indított, a begyűjtés vár, és a bezárása után folytatódik, ha szeretnéd, csak néhány további perc múlva. Alapból be van kapcsolva.
- **Frissítés után:** a katalógus egyszer lekérdezi a Steamtől minden cím nyelveit (körülbelül 25 perc a háttérben). Minden lehetőség a `config.json` fájlban van (`free_*`).

### Új ingyenes csomagok élőben a Steamről (1.8.4)

- **Percek a következő keresés helyett:** a Steam nyilvános listát vezet mindenről, ami az áruházában változik. A program most ötpercenként elolvassa, és egy új ingyenes csomag a Free Packages sorának elejére kerül, a már várakozó ezrek elé. Eddig csak akkor bukkant fel, amikor újra végigkereste az egész listát.
- **Nincs bejelentkezés:** a listát névtelenül olvassa, a fiókod, neved és jelszavad nélkül. Csak a begyűjtéshez kell a Steam-bejelentkezésed, mint eddig.
- **Ingyenes, de még nem jelent meg:** az ilyen csomagokat megjegyzi, és hozzáadja, amint megjelentek. Ami zárt programnál kimaradt, azt a következő indításkor pótolja.
- **A Steam-katalógus is friss marad:** ugyanez a lista megnevez minden játékot, DLC-t és demót, amely most változott. Bekapcsolt Steam-katalógusnál a program megnézi őket az áruházban, és a válaszokat egyenesen a gyorsítótárba írja: ár, kedvezmény, megjelenés, értékelések, új címek. A katalógus rendszeres frissítése megmarad ahhoz, amit a Steam listája már nem fed le.
- **Te döntesz:** kilenc lehetőség az új *Élőben a Steamtől* dobozban, a Free Packages alatt: milyen gyakran, mi kerüljön előre, miről szóljon, azonnal begyűjtse-e a leleteket akkor is, ha a Free Packages nem fut (alapból ki), és meddig emlékezzen mindenre.

### Minden játék hozza magával az ingyenes DLC-it (2.4.6)

- **Előbb a játék, rögtön mögötte a DLC-k:** valahányszor bekerül egy játék, a program megkérdezi a Steamet, melyik DLC-je ingyenes, és a sor elejére teszi őket. Így az alapjáték már ott van, és nem jelenik meg többé, hogy „az alapjáték kell hozzá”.
- **A már meglévő játékaid:** a háttérben megy végig rajtuk, és 14 nap múlva újra. A találatok a teljesítményeik számával a listában állnak. Ami pénzbe kerül, azt kihagyja.
- **Ingyenes, de csak a Steamen át:** néhány ingyenes DLC-nek nincs csomagja a weben, ezért csak maga a Steam tudja hozzáadni. A lista a *kihagyva* alatt tartja őket, jobb kattintással megnyílnak a Steamben, és kérésre a program magától megteszi.
- **Te döntesz:** kilenc lehetőség az új *A játékaid ingyenes DLC-i* dobozban: mely játékok, mi kerüljön előre, mit adjon hozzá *Indítás* nélkül, üzenetek, és milyen gyakran nézze meg újra.

### „19 még nincs betöltve”, pedig minden ott volt (2.4.7)

- **Helyesen számolva:** az élő folyamból jövő csomagok és az ingyenes DLC-k benne voltak a listában, de a *betöltött* számban nem. Így az oldal olyan csomagokat kért, amelyeket egyetlen kattintás sem tölthetett be. Most minden számít, ami a listában van, és csak akkor hiányzik valami, ha a keresés tényleg nem fejeződött be.
- ***Az ÖSSZES betöltése* válaszol:** amíg csomagok kerültek be, vagy a program a Steamre várt, a gombra kattintva semmi sem látszott. Most egy rövid üzenet megmondja az eredményt.

### Az ablak állt, pedig csak a háttér volt elfoglalt (2.5.3)

- **Free Packages:** az oldal a Steam hosszú csomaglistáját újra és újra magában az ablakban olvasta. Most ez a háttérben történik, és csak akkor, ha a Steam módosította a listát.
- **Raktár és statisztika:** a díjak utáni árakat áranként egyszer számolja, nem soronként. A statisztikát az ablak mellett számolja.
- **Frissítéskor egyetlen játék sem vész el:** ha a Windows vagy egy takarítóprogram kiürítette az ideiglenes mappát, egyes játékokat nem lehetett átadni az új verziónak. A mappát most egyszerűen újra létrehozza.
- **A napló megnevezi a hibást:** ha az ablak 1,5 másodpercnél tovább nem válaszol, a napló azt is feljegyzi, a program melyik másik része volt elfoglalt.

## Ellenőrzések begyűjtés előtt (0.6.2)

A program megkérdezi a Steamet, mi van már meg neked, mi van a kívánságlistádon és a figyelmen kívül hagyottak listáján, és kihagyja azokat a csomagokat, amelyeket a Steam úgyis elutasítana (DLC alapjáték nélkül, nincs áruházi oldal). Időt és aktiválásokat spórol.

**DLC, zenei albumok és modok (0.9.2):** az alapjáték a Steam áruházi adataiból jön, közösségi modoknál az áruházi oldalról. A Steam az ilyen csomagot alapjáték nélkül üres HTTP 500-zal utasítja el; a program ekkor megnézi az áruházat, végleg kihagyja a csomagot (*az alapjáték kell hozzá …*), és nem számítja a várakozás jelének.

**A katalógusból** (1.2.0): ha a teljes Steam-katalógus gyorsítótárazása be van kapcsolva, az alapjáték és a fizetős/ingyenes ellenőrzés először a katalógusból jön, és a katalógus azon ingyenes alkalmazásai, amelyek még nincsenek meg neked (0 € csomaggal, ingyenesen játszható), felkerülnek a listára.

**Free Packages: előbb az ingyenes alapjátékok, fizetős játékok, újrapróbáló gomb (0.9.3):**

- **Előbb az ingyenes alapjáték:** ha egy DLC-hez olyan alapjáték kell, amely maga is ingyenes (ingyenesen játszható vagy -100%-os ajándék), a program előbb az alapjátékot adja hozzá, aztán a DLC-t, ahelyett hogy a DLC-t végleg kihagyná. Néhány ingyenesen játszható játék (például a *Simutrans*) csak a Steam kliensben adható hozzá; ekkor a DLC ezt jelzi, és jobb kattintással az alapjáték a Steamben megnyílik egy telepítőablakban (csak zárd be, a játék a könyvtáradban marad).
- **A kihagyottak maguktól visszajönnek:** az alapjátékra váró DLC-k visszatérnek a *Nyitott* közé, amint megvan az alapjáték.
- **A fizetős játékokat már nem próbálja:** a Steam „ingyenes” keresése az ingyenes hétvégén vagy próbaidőn lévő játékokat is felsorolja (például *Battlefield 6*, 17,49 €). Ezeket most *pénzbe kerül* jelzéssel kihagyja, mielőtt a program egyáltalán licencet keresne.
- **Az újrapróbáló gomb javítva:** most menüt nyit: minden kihagyott csomag (a már meglévők és a kézzel kihagyottak kivételével) vagy egyféle kihagyás, mindegyik a számával. Korábban csak az „elutasított” csomagokat vette vissza, ezért úgy látszott, hogy semmit sem tesz. A pénzbe kerülő kihagyottakat egy hét múlva újra ellenőrzi.

**Védett teljesítmények újrapróbálása, a Free Packages valódi újratöltése, sorkiemelés (0.9.4):**

- **A 🔄 Újratöltés tényleg nulláról kezd:** egy rövid ablak megkérdezi, mit töröljön: a keresés gyorsítótárát (lista, összesítés, teljesítményszámok), az alkalmazásadatokét (árak, alapjátékok), az automatikus kihagyásokat (pénzbe kerül, hiányzó alapjáték, nincs ingyenes csomag …), és ha szeretnéd, a saját kézi kihagyásaidat. A választást megjegyzi. A már hozzáadott címek mindig maradnak. A számlálók 0-ról indulnak, és újra nőnek, amíg végigkeresi az egész áruházat. Az *⚡ ÖSSZES betöltése* ezzel szemben mindent megtart, és csak ott folytatja, ahol a legutóbbi keresés megállt.
- **A sorkiemelés eltűnik:** ha bárhová kattintasz a listán kívül (fölé, egy gombra, egy másik listába) vagy a lista üres részére, a kiemelt sor kiemelése most megszűnik. A jobb gombos menüből választva megmarad.

**Számlálók keresés közben, ablakok a megfelelő monitoron (0.9.7):**

- **Számlálók, amíg a keresés fut:** a *Betöltve / összesen* a Steam összesítését *~* jellel mutatja, amíg minden oldal be nem töltődött (a Steam csak becsüli), a nyitottak száma pedig csak a már betöltött címeket számolja, ugyanannyit, mint a *Nyitott* lap, például 10 530 nyitott · ~13 104 még nincs betöltve. Korábban a még be nem töltöttek is nyitottnak számítottak (23 634 a 10 530 helyett). Az előrehaladás sora: *Betöltve: 11 600 / ~24 704*.
- **Az ablakok a megfelelő monitoron nyílnak meg:** a külön ablakok (újratöltés, előzmények, licenctakarítás …) és az üzenetablakok a program ablaka fölött középen nyílnak meg, ugyanazon a monitoron. Korábban a Windows a fő monitor bal felső sarkába tette őket; ha a program egy második monitoron teljes képernyőn volt, ez összeomlásnak látszott.

**Világos ok a „nincs ingyenes SubID” helyett (0.9.8):**

- **Világos okok a „nincs ingyenes SubID” helyett:** ha egy áruházi oldal semmi hozzáadhatót nem kínál, a lista most megmondja, miért: *pénzbe kerül (17,49€, -75%)* a csak leárazott vagy ingyenes hétvégén lévő játékoknál, *korai hozzáférés vásárlási lehetőség nélkül (új játékosoknak már nem adják)*, *levették az árusításból*, *még nem jelent meg (hamarosan)*, *csak a Steam klienssel játszható ingyen* vagy *nincs vásárlási lehetőség az áruházi oldalon (kivezették, vagy a régiódban nem árulják)*. A fizetős címek a *pénzbe kerül* csoportba kerülnek, és egy hét múlva újra ellenőrzi őket.
- A korábban kihagyott bejegyzések megtartják a régi szövegüket, amíg meg nem nyomod a *Kihagyottak újra* gombot.

**Korai hozzáférés, zárt játéktesztek, a korlátról a Steam dönt (1.0.0):**

- **A korai hozzáférést most felismeri:** a 0.9.8 az Idle Medieval Tavernnél még azt írta, hogy nincs ingyenes SubID. Az ok: minden áruházi Steam-oldalon van egy stílusszabály, amely megemlíti a vásárlási dobozt, akkor is, ha az oldalon nincs is ilyen, és az ellenőrzés ezt annak nézte. Most csak igazi vásárlási doboz számít, így a lista azt írja, hogy korai hozzáférés vásárlási lehetőség nélkül, új játékosoknak már nem adják. Ha az `/api/appdetails` semmit sem tud egy alkalmazásról (kivezetett játékok), most magát az áruházi oldalt is elolvassa, ahelyett hogy azt írná, a fiókodhoz nincs áruházi oldal.
- **Zárt játéktesztek:** a Gridiron, a NightSpawn és a hasonló oldalak csak hozzáférés kérését kínálják; a lista most azt írja, hogy zárt játékteszt, csak az áruházi oldalon lévő kéréssel.
- **A korlátról a Steam dönt, nem a számlálónk:** a saját számláló (90 percenként körülbelül 30) csak találgatja a Steam korlátját; a kézi hozzáadás és a másik alkalmazás miatt előreszaladhat (32/30-at mutatott, miközben kézzel még ment a hozzáadás). Ha azt mondja, „tele”, a következő csomagot akkor is megpróbálja: ha a Steam elfogadja, onnantól a Steam dönt, amíg maga nem jelzi a korlátot; csak akkor indul a várakozás.

**Begyűjtési sorrend = a lista sorrendje (1.0.3):**

- **Előbb a lista látható teteje:** ha az áruház beolvasása a legújabbakkal kezdődött, a lista pedig teljesítmények szerint volt rendezve, a begyűjtő a legújabb címeket vette (gyakran ismert teljesítményszám nélkül, tehát messze lent a listában), miközben a lista teteje meg sem mozdult. Most pontosan a lista sorrendjében veszi a csomagokat: a legfelső címet ellenőrzi, hozzáadja, az eltűnik a *Nyitott* listából, és a következő feljebb lép.

**Bejelentkezési oldal bejelentkezve = aktiválási korlát (1.0.5):**

- **Nincs több hamis „lejárt munkamenet”:** néhány perc alatt körülbelül 30 begyűjtés után a Steam a következőket a bejelentkezési oldalára küldte, pedig maga a bejelentkezés rendben volt (az ellenőrzés minden alkalommal azt mondta, hogy *be van jelentkezve*). Az alkalmazás ezt lejárt munkamenetnek vette, újra és újra megújította, végül új sütiket kért. Most ellenőrzi a bejelentkezést: ha be van jelentkezve, mégis a bejelentkezési oldalra kerül, az a Steam aktiválási korlátja, ezért a szokásos várakozás indul, és a munkamenetet békén hagyja.

## A Steam korlátja

A Steam körülbelül **90 percenként 30 aktiválást** enged (gördülő időablak). A program maga számolja őket (`free_window_limit` / `free_window_minutes`, állítható), és a várakozás alatt (alapból 91 perc) vár, ahelyett hogy a Steamet ostromolná.

## A hibák magyarázata

A Steam minden válasza (mind a 84 vásárlási eredménykód) érthető szavakkal, csoportosítva jelenik meg (korlát, már megvan, régiózár …). **HTTP 403 érvényes bejelentkezéssel** = ez a csomag le van tiltva, kimarad. Ha egy csomagot elutasítanak, véletlenszerű mások döntenek (`free_random_checks`, alapból 2): ha az egyik átmegy, az elutasított csomag kimarad, különben a program szünetet tart. Jobb kattintás › *Kihagyás* / *Újra* kézzel.

**Nincs internet (0.8.9):** ha a Steam egyáltalán nem érhető el, az nem számít elutasításnak. A program a *nincs internet* jelzést mutatja, megvárja, amíg visszajön a kapcsolat, aztán ugyanazt a csomagot próbálja újra. A kimaradások így soha nem indítanak várakozást vagy automatikus kihagyást.

## Csak begyűjtés (1.0.5 óta)

Az *Indítás* csak csomagokat gyűjt be. Bekapcsolt végtelen ciklusnál (`pipeline_loop`) a következő csomagok a várakozás után maguktól jönnek. A teljesítményeket és a játékidőt külön, a saját lapjukon indítod; a korábbi automatikus láncolat (könyvtár újratöltése → teljesítmények → játékidő) az 1.0.5-ben megszűnt.

## Figyelő (0.6.9)

N óránként új ajándékokat keres (`free_watch_hours`, 0 = ki), és begyűjti (vagy csak jelzi) őket.

## Ingyenes licencek rendbetétele (0.7.0)

Felsorolja a fiókod ingyenes licenceit típussal (játék, demó, DLC, szoftver) és teljesítményekkel. Távolítsd el, ami nem kell (például az összes demót). A **teljesítményekkel rendelkező játékok védettek** alapból.

**Miért mutatott a Free Packages hirtelen ~29 000 bejegyzést ~24 700 helyett?** Az 1.4.4-ig a teljes Steam-katalógus körülbelül 4600 bejelentett, de még meg nem jelent (*Hamarosan*) játékot is hozzátett, amelyeket a Steam ingyenesnek nevez. Demók nem kerültek bele. Az 1.4.5 óta a gyorsítótárban maradnak, és csak a megjelenés után látszanak.

## Ingyenes játékok más áruházakban (2.6.4)

Megnézi, mit ad ingyen az Epic, a GOG és a Prime Gaming, és szól neked. Ezekbe az áruházakba nem kell bejelentkezni, és semmit sem szerez meg helyetted: a gomb megnyitja az áruház oldalát, a többi a te dolgod. A Prime-hoz fizetős Amazon Prime-tagság kell, és az Amazon nem közöl befejező dátumot.

- **Egy lista három áruházhoz:** a *Free Packages → Epic, GOG, Prime* mutatja, mit ad most ingyen az Epic, a GOG és a Prime Gaming, meddig, és mit jelentettek be. Egy kattintás megnyitja az áruházi oldalt.
- **Időben szól:** az új ingyenes játékokról szól a PC-n, a telefonon és, ha szeretnéd, a Discordon és társain. A „Speciális” alatt emlékeztetőt kérhetsz a vége elé, és a bejelentett játékokról is. Amit kipipálsz, azt soha többé nem említi.
- **Nincs bejelentkezés, nincs begyűjtés:** az alkalmazás csak az áruházak nyilvános oldalait olvassa. A játékot elhozni a te dolgod marad; képzeld úgy, mint azt a barátot, aki azt kiabálja, hogy „ingyen pizza”, de haza nem cipeli helyetted.
- **Őszintén a Prime-ról:** az Amazon csak azt a napot árulja el, amikor egy játék kezdődik, a végét soha, ezért a lista azt írja: „a vége nincs megadva”. A Prime-játékokhoz fizetős Amazon Prime-tagság kell.
