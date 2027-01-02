# További eszközök

A pörgetés mellett a program egy kis szerszámosládát is hoz. A legtöbb a **⚙ Beállítások** alatt vagy a **🎁 Free Packages** lapon van.

## 🃏 Játékkártyák (0.7.1)
Azokat a játékokat pörgeti, amelyekből még eshet kártya, és 20 percenként megnézi a kitűzőid oldalát (`cards_check_minutes`). Alapból 4 játék egyszerre (`cards_parallel`). Kell hozzá a Free Packages bejelentkezése.

1.6.1: **Gyűjts kártyát a saját sorrendedben:** hét sorrend (a legkevesebb hátralévő kártya, a legkevesebbet játszott, véletlen …), és egy választható bemelegítés, amely előbb sok játékot futtat egymás mellett, amíg eshetnek a kártyáik.

### Az összes nyitott játékkártya egy menetben, üzenettel, ha megérkezett egy kártya (3.0.4)

- **Egyik a másik után:** a játékidőlista melletti „Játékkártyák” gomb sorra veszi az összes játékot, amelyben még van kártya. A 3 óra alatti játékok előbb együtt melegednek be, aztán mindegyik egyedül fut az utolsó kártyájáig, bezárul, és indul a következő. Ha több játék fut egyszerre, a Steam alig ad kártyát.
- **Látod, ha megjött egy kártya:** minden játéknál látszik, hány kártya van hátra, és körülbelül mikor jön a következő. Egy lista megőrzi, mi érkezett, névvel és időponttal, a telefonod pedig üzenetet kap: minden kártyáról, minden elkészült játékról, csak a végén, vagy soha. A telefonos alkalmazásban külön oldala van, ahonnan indítani és leállítani is lehet.
- **A játékidő és a teljesítmények addig várnak**, aztán maguktól folytatják, így közben nem gyűjtenek órákat. Ha ezt nem szeretnéd, kapcsold ki ezt: „A Játékidő és a Teljesítmények szüneteltetése közben”; a kártyák akkor lassabban jönnek.
- **A saját számaid maradnak:** ha korábban módosítottad a játékok számát vagy a bemelegítést, a „Saját számok” van kiválasztva. Mindenki más az „Egy menetben (ajánlott)” lehetőséget kapja a négy egyszerre futó játék helyett.

### Kártyafigyelő (3.3.1)

- Egy új játék gyakran kártyákat is hoz, és senki sem gyűjti be őket, amíg valaki meg nem nyomja az indítást. A Kártyafigyelő néhány óránként beolvassa a kitűzőid oldalát, és magától elindítja a gyűjtést. Webes bejelentkezés kell hozzá (sessionid és steamLoginSecure). Ha kézzel leállítod, azok a játékok békén maradnak, amíg újabb kártyák nem jönnek.
- **Ki van kapcsolva, amíg nem kéred:** megválaszthatod, milyen gyakran nézze meg, gyűjtsön-e vagy csak szóljon, minden nyitott kártya számítson-e vagy csak az újak, hánynak kell várnia, és hogy a futó játékidő élvezzen-e elsőbbséget.
- A kártyákhoz több mint két óra játékidő kell, és ezzel megszűnik a visszatérítés joga. Bekapcsolt visszatérítés-védelemnél a figyelő vár; kézi indításkor mindig minden játék sorra kerül.
- **Androidon és iPhone-on is:** a játékkártyák oldala megmondja, mikor nézte meg utoljára a PC, mikor nézi meg újra, és miért vár. Az összes beállítás is ott van.

## 🛒 Raktár és piac (1.6.1)
- **Raktár és piac** (a játékkártyák mellett): az összes Steam-tárgyad a legolcsóbb ajánlattal, azzal, amit a Steam díjai után kapsz, a drágakőértékével, és azzal, hogy az eladás vagy a drágakő hoz-e többet. A kitűzők mutatják, mely kártyák hiányoznak, és mennyibe kerülnek. A saját hirdetéseidet a legolcsóbb ajánlattal veti össze.
- **Hiányzó kártyák a cserebotnál:** a kitűzők listája mutatja, mely hiányzó kártyák vannak készleten a SteamCardExchange botjánál. Nyiss meg egy készletet, és minden hiányzó kártyánál látod a készletet és a kreditben megadott árat. Ezt csak mutatja és hivatkozza, az alkalmazás soha nem küld csereajánlatot. Egyetlen kérés lefedi az összes játékot, és 6 óráig megmarad. Csak akkor fut, ha kéred, bejelentkezés és fiókadatok nélkül. A szűrő, a korlátok és az automatikus lekérdezés állítható (`market_trade_*`). (1.9.1)
- **Eladás csak az igened után:** ki van kapcsolva, amíg nem engedélyezed. Utána látod a pontos listát az árakkal, és megerősíted, a Steam pedig még egyszer rákérdez a saját telefonos alkalmazásában. Minden tárgyból egy példány és minden fóliás kártya megmarad, a drága tárgyakat csak egyenként kínálja fel, van napi korlát, és azt az eladást, amelynek elveszett a válasza, soha nem ismétli meg.
- **Állítható:** árszabály, legalacsonyabb ár, szünetek, korlátok és még több (`market_*`, `cards_order`, `cards_warmup_*` a `config.json` fájlban). Mintaadatokkal kipróbálva, igazi eladással a Steamen még nem.

### További lehetőségek a kártyákhoz és a piachoz (1.8.9)
- **Legmagasabb vételi ajánlat:** a raktár mutatja, mennyit fizetne valaki most egy tárgyért. Az *Eladás vételi ajánlatra* azonnal elad ezen az áron, de csak a legolcsóbb ajánlat általad megadott arányától (alapból 70%).
- **Új árak a saját hirdetéseidhez:** a program az árszabályod szerint új árakat számol, és egymás mellett mutatja a régit és az újat. Csak az változik, amit megerősítesz. Te adod meg, mennyit eshet egy ár, milyen kortól és milyen eltéréstől nyúljon hozzá.
- **Bónuszcsomagok:** egy új lap mutatja, mely játékokhoz készíthetsz csomagot, hány drágakőbe kerül, és megéri-e. Előnézet és az igened után ott helyben készíthetsz és nyithatsz csomagokat. Mivel egyik sem vonható vissza, mindkettő ki van kapcsolva, amíg nem engedélyezed.
- **Csak mintaadatokkal kipróbálva:** ebből még semmit sem próbáltunk ki igazi Steam-fiókon. Kezdd egyetlen olcsó tárggyal.
- **„Nincs bejelentkezve”, pedig be vagy:** a Steam külön bejelentkezést ad a közösségi oldalaihoz. A program ezt most magától elhozza a bejelentkezési ablakán át; korábban az áruház bejelentkezését küldte, amelyet a Steam ott elutasít. A kártyagyűjtésnél és az eseménysegéd ingyenes akciós tárgyainak számolásánál ugyanez volt az ok. Ha a programnak még nincs elmentett bejelentkezési ablaka, jelentkezz be még egyszer.

### A raktár saját oldalként (1.9.3)
- **Minden egy listában:** a főablak új *Raktár* oldala az összes Steam-raktáradat együtt mutatja: kártyák, hátterek, hangulatjelek, bónuszcsomagok és a játékaid tárgyai. Mindegyik a Steam díjai utáni értékével, listában vagy játékonként összesítve, szűrőkkel játék, fajta, állapot és ár szerint.
- **Ürítsd ki az egészet:** a *Minden most látható eladása* mindent felkínál, amit a szűrőd meghagy. Előtte látsz minden tárgyat, a darabszámot és azt, mennyit kapsz a díjak után; az igened nélkül semmit sem ad el. A fióktól függően a Steam utána minden hirdetést megerősíttet a telefonos alkalmazásában. A program szól erről, de helyetted nem teheti meg.
- **A kedvencek biztonságban vannak:** a *Védelem be/ki* megóv egy tárgyat attól, hogy eladd, drágakővé alakítsd vagy kinyisd. A *Soha ne adjon el tárgyat ebből a játékból* egy egész játékot kihagy. A megadott ár fölötti tárgyakat (alapból 2) csak egyenként kínálja fel.
- **Saját szabályok:** a legalacsonyabb ár, a megmaradó példányok, a fajták, a napi korlátok, a szünetek, az oszlopok és a dupla kattintás közvetlenül az oldalon állítható. A piac ablaka megtartja a saját, óvatosabb szabályait. A lista CSV-fájlként menthető.
- **Csak mintaadatokkal kipróbálva:** ebből még semmit sem próbáltunk ki igazi Steam-fiókon. Kezdd egyetlen olcsó tárggyal.

### Az egész piac ártörténete (2.4.4)
- **„Az egész piac ártörténete” (alapból ki):** betölti, mennyibe került a körülbelül 460 000 tárgy mindegyike, amióta létezik: előbb a saját tárgyaid, lassan és a bejelentkezésed nélkül. Ez nagyjából hat-hét hét futási idő és körülbelül fél gigabájt; a program indulás előtt mindkettőt kiszámolja. Minden újraindítás után folytatja, szüneteltethető, és vár, amíg a raktárad vagy a piaci lista töltődik. A terjedelem, a sorrend, az időtartam, a tempó és a méret beállítható.
- **„Milyen gyakran frissítsen”:** a saját tárgyaidnak (naponta) és az egész piacnak (7 naponként, eddig 30 volt) most külön időköze van, naponkéntitől évenkéntiig vagy csak kézzel. Mielőtt az egész piac naponta töltődne, a program számokkal figyelmeztet: körülbelül havi 14 GB letöltés.
- **Egyszer betöltve, utána ingyen folytatva:** ezután a piaci lista minden frissítése hozzáadja az új árat. A piaci nézetben van 30 napos oszlop, és egy grafikon a Steam újabb lekérdezése nélkül nyílik meg.

### Fölösleges játékkártyák cseréje barátokkal (2.6.5)
- **„Kártyacserék” a raktárban:** az alkalmazás összeveti a felesleges kártyáidat a barátaid nyilvános raktáraival, és egy az egyben cseréket sorol fel, mindig ugyanabból a játékból és ugyanabból a fajtából. Másokat a cserehivatkozásukkal adhatsz hozzá.
- **Csak nézelődik:** az alkalmazás soha nem küld, fogad el vagy erősít meg ajánlatot. Megmutatja a pontos listát, és megnyitja a Steam csereoldalát a böngésződben; az ajánlatot te állítod össze, küldöd el és erősíted meg. A csevegésbe szánt üzenet másolásra kész.
- **„Kártyák cseréje” a beállításokban:** ki mit kaphat, hány példány maradjon, fóliás kártyák, kész kitűzők, árhatár, kihagyott játékok és a szünet két raktár között. Keskeny ablakban a raktár most listát mutat levágott lapok helyett.

### Figyelőlista árriasztóval a Steam Piachoz (2.6.1)
- **„Figyelőlista” a raktárban:** tegyél rá tárgyakat jobb kattintással, a raktáradból vagy az egész piacról, vagy egy piaci oldal hivatkozásával. Mindegyiknél választasz legalacsonyabb és legmagasabb kívánt árat, százalékos emelkedést vagy esést, időtartamot és saját időközt.
- **Csak szól:** a riasztó soha nem vesz vagy ad el semmit, és a bejelentkezésed nélkül kérdezi a Steamet. Egyszer szólal meg, újra készen áll, ha az ár visszament, és a PC-re és a telefonra is megérkezik. A csendes órákban megvárja a végüket.
- **„Árriasztó” a beállításokban:** milyen gyakran ellenőrizzen, melyik ár számítson, hány egymást követő ellenőrzés kell hozzá, emlékeztetők, csendes órák és a szünet két kérdés között. Nagy terhelésnél magától lelassul.

### A raktár mindenre emlékszik (2.3.8)
- **A tartalom és az árak megmaradnak:** a Raktár oldal azonnal azzal nyílik meg, amit legutóbb tudott, internet vagy bejelentkezés nélkül is. A régi árak eltűnés helyett elszürkülnek. Régi áron soha semmit nem ad el; előbb újra megkérdezi a Steamet.
- **„Ártörténet”:** kattints jobb gombbal egy tárgyra a grafikonjához az eladott darabszámmal, 30 napos trendoszloppal és CSV-exporttal. „Az érték alakulása” napról napra mutatja, mennyit ért a raktárad.
- **„Az egész piac” (alapból ki):** körülbelül 460 000 tárgyat tesz árral és ajánlatokkal a gyorsítótárba, és kereshetővé teszi őket. Lassan és a bejelentkezésed nélkül kérdez, megjegyzi, hol tart, és szüneteltethető. Minden korlát beállítható.

### Napló a raktárhoz (2.4.0)
- **Minden tárgynak van története (alapból ki):** bekapcsolva a raktár minden beolvasása dátummal és idővel feljegyzi, mi új, mi tűnt el, miből lett több vagy kevesebb, mi drágult vagy lett olcsóbb. Az a játék, amelynek raktárát a Steam nem adja ki, nem számít eltűntnek. A bekapcsolás előtti időt nem lehet pótolni.
- **„Előzmények”:** egy új nézet minden változást felsorol; a „Mi volt meg egy adott napon” megmutatja, mi volt a tiéd bármelyik napon, és akkor mennyit ért. Kattints jobb gombbal egy tárgyra, és válaszd a „Darabszám és ár az idő során” lehetőséget a grafikonjához, listájához és CSV-exportjához.
- **Te választod meg, meddig:** 3, 7, 14 vagy 30 nap, 3 vagy 6 hónap, 1 év, minden, vagy saját napszám; minden tárgyra vagy csak egyre. Rövidebb időnél a régebbi bejegyzések törlése előtt kérdez. A raktár 24 óránként magától is beolvasható, így egyetlen nap sem marad ki.
- **Az árak és értékek grafikonjai** most 3, 7 és 14 napot és 6 hónapot is kínálnak.

### Add el az egész raktárt a saját tempódban (3.2.5)

- **A tempót te szabod meg:** eladás előtt az előnézet megkérdezi, milyen gyakran hirdessen meg egy tárgyat: 5, 10, 15, 30 vagy 60 másodpercenként, vagy bármilyen szám 2 másodperctől 1 óráig (alapból 10). Rögtön megmutatja, mennyi ideig tart az egész, és mikor lesz kész.
- **Hogy a Steam Guard is bírja:** ha szeretnéd, tarts hosszabb szünetet adott számú tárgy után, várj, amíg túl sok hirdetés nincs még megerősítve, és válaszd meg a sorrendet (mint a listában, a legdrágább vagy a legolcsóbb elöl, játékonként). A megerősítés nálad marad, a Steam alkalmazásban.
- **Bármikor szünet:** egy sáv mutatja, mi van már meghirdetve, mikor jön a következő tárgy, és mennyi ideig tart még. Menet közben szüneteltetheted, folytathatod, leállíthatod, vagy megváltoztathatod a tempót. Ami már meg van hirdetve, az úgy marad.
- **Android és iPhone:** amíg a PC elad, a kezdőoldal ugyanezt mutatja szünettel, leállítással és tempóval. A telefon soha nem indít és soha nem erősít meg eladást.

## 🧩 Hiányzó kártyák megvétele (3.2.7)
Kiszámolja, hogy az egyes kártyákból mennyi kell még a választott kitűzőszintig, és a megfelelő számokkal kitöltve megnyitja a Steam oldalát. A gombot ott te magad nyomod meg; a program soha nem vásárol semmit.

- **Minden kártyából a megfelelő darabszám:** egy 5. szintű kitűzőhöz mindegyikből öt kell. Ha 10 kártyából 5 megvan, akkor minden hiányzóból ötöt, minden meglévőből négyet kapsz. A felesleges példányokat és a kitűződ már meglévő szintjeit levonja.
- **Egy készlet vagy sok egyszerre:** válaszd ki a készleteket kézzel, vagy fogadd el a javaslatot, például csak a megkezdett készleteket, csak adott óraszámú játékokat, csak ennyi készletet, vagy csak egy keretösszegig. Az egyetlen nagyon drága kártyát tartalmazó készletek kihagyhatók.
- A Steamen ellenőrizd az árakat, és ott nyomd meg a gombot. A Steam vételi ajánlatokat ad fel, és ehhez elég pénz kell a Steam Pénztárcádban. A megvett kártyák egy hétig nem adhatók el és nem cserélhetők. A még nyitott vételi ajánlatok itt nem számítanak bele.
- **Hol találod:** a „Hiányzó kártyák megvétele” gomb a raktárban, az ingyenes eszközök között és a *Raktár, kitűzők és piac* ablakban van. „A Steam kosarába” megnyitja a Steam oldalát mindennel kitöltve; ha nem fér egy oldalra, az oldalak egymás után jönnek.
- **Androidon és iPhone-on is:** „Hiányzó kártyák megvétele” a statisztikákban és a játékkártyák oldalán. A PC számol, a telefon a böngészőjében nyitja meg a Steam oldalát, ahol be kell jelentkezve lenned.
- **Mindet, nem csak az első tízet:** a PC mostantól apránként beolvassa az összes megfelelő szett árát, akár nyitva van a telefon, akár nem. Elég lassan kérdezi a Steamet, ezért egy hosszú lista néhány óráig tart. Újraindítás után ott folytatja, ahol abbahagyta. (3.9.8)
- **A régi ár látható marad, dátummal:** korábban hat óra után eltűnt, és újra „ismeretlen ár” lett belőle. A kosár továbbra sem telik meg soha régi árak alapján; a PC előbb újra megkérdezi a Steamet. (3.9.8)
- **Látod, hol tart:** a PC és a telefon például ezt mutatja: „120 / 507”, és megmondja, miért hiányzik még egy ár. (3.9.8)
- **Előbb az, ami már elkezdődött:** a lista most csak azt mutatja, ami az egyes szettek következő kitűzőjéhez hiányzik, így a szettenkénti 22 kártyából egy maréknyi marad. A választott kitűzőszintig tartó számítás egy koppintásra van. (4.0.1)
- **Rendezés kedved szerint:** legkevesebb hiányzó kártya, legolcsóbb, legtöbbet játszott vagy név szerint, most már a telefonon is. (4.0.1)
- **Mit hoz:** az oldal megmondja, hány kitűző és nagyjából mennyi pénz kell a következő Steam-szinthez, és hány XP-t ad együtt az összes nyitott szett. A teljes szetteket és a még ingyen eshető kártyákat külön számolja. (4.0.1)

## 🏅 A Steam-szinted és a legolcsóbb út felfelé (3.3.5)

- **Hol tartasz:** a Free Packages lapon lévő „Steam-szint” ablak mutatja a szintedet, az XP-det, és hogy mennyi hiányzik. Azt is elmondja, honnan származik az XP-d, és mit ad egy magasabb szint: több hely a barátlistán, tízszintenként egy új bemutató és gyakoribb bónuszcsomagok.
- **A legolcsóbb út felfelé:** válaszd a következő szintet, a következő kerek tízest vagy egy saját szintet. A program azokat a kitűzőket szedi össze, amelyek hiányzó kártyái a legkevesebbe kerülnek, előre teszi azokat, amelyeket a meglévő kártyáidból ingyen elkészíthetsz, és összeadja az árat.
- **A te szabályaid:** árkorlát egy kitűzőszintre és egy mindenre együtt, hogy meddig mehet fel egy kitűző, fóliás kártyákkal vagy nélkülük. Azok a játékok, amelyek még adnak kártyát, kimaradnak, hacsak nem kéred őket.
- **Semmit sem vásárol magától:** a Steam saját oldala nyílik meg a hiányzó kártyákkal, és ott te nyomod meg a gombot. A következő vásárlás előtt azt a készletet újra beolvassa, így semmit sem veszel meg kétszer.
- **Androidon és iPhone-on is:** a könyvtárban a „Steam-szint” oldal mutatja a szintet, a célt és a listát. Az irányítási jogú telefonok megkérhetik a PC-t, hogy kérdezze újra a Steamet, és keressen olcsóbb készleteket. A PC-n te választod ki, mely telefonok látják.
- Kell hozzá a Steam webes API-kulcsod és egy nyilvános profil, a kártyás úthoz pedig a bejelentkezésed a Steam weboldalán. Ha szeretnéd, a program rendszeresen megnézi, és minden új szintről szól; ez ki van kapcsolva, amíg be nem kapcsolod.
- **Nincs többé szó nélküli üres lista (3.7.5):** ha a következő szinthez vezető út semmit sem kínál, az asztali és a telefonos alkalmazás most megmondja, miért, és mi segít, például mert a kitűzőid készen vannak, vagy mert a játékokból még ingyen esik kártya. Ha a Steam megint átépíti az oldalt, azt is kiírják.

## 🩺 A Steam-ellenőrzés észreveszi, ha a Steam megváltoztat valamit (3.3.7)

- **Mit csinál:** a Steam néha szó nélkül átépíti az oldalait, és akkor ebben a programban üres marad egy lista. A Free Packages lapon lévő „Steam-ellenőrzés” ablak felteszi a Steamnek azt a 26 kérdést, amelyet a program amúgy is feltesz, és mindegyiknél megmutatja, hogy a válasz a várt-e, és minek van rá szüksége.
- **Megmondja, mi a baj valójában:** megváltoztatott valamit a Steam, lejárt a bejelentkezésed, nem fogadja el a webes API-kulcsodat, privát a profilod, vagy csak nem érhető el egy pillanatra a Steam? Minden sorhoz érthető magyarázat tartozik, és az is, mit tehetsz.
- **Másolható jelentés:** egyetlen gomb szövegként másolja az eredményt, így a javítás a megfelelő helyen kezdődhet. Nincs benne se kulcs, se fióknév, és semmi a válaszaidból.
- **Magától, ha szeretnéd:** a program rendszeresen megnézi, és szól, ha a Steam másképp válaszol, majd akkor is, ha újra működik. Csak akkor jelez, ha egy második pillantás ugyanazt találja, így egy rövid csuklás csendben marad. Ez ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on is:** a könyvtárban a „Steam-ellenőrzés” oldal minden sort megmutat, elöl azokkal, amelyekre rá kell nézni. Az irányítási jogú telefonok indíthatnak ellenőrzést. A PC-n te választod ki, mely telefonok látják.
- Csak olvas: semmit sem vásárol, ad el vagy módosít. Azok a kérdések, amelyekhez a kulcsod vagy a bejelentkezésed kell, kimaradnak, ha nincs ilyen, és mindegyik egyenként kikapcsolható.

## 💖 Kívánságlista és akcióriasztó (0.7.5)
*Kívánságlista …* a Free Packages lapon: a kívánságlistád a mai árakkal, kedvezményekkel és az akció végével. Az **akcióriasztó** N óránként ellenőriz (`wishlist_check_hours`), és naplósort ír, ha egy játék eléri a legkisebb kedvezményedet (`wishlist_min_discount`, alapból 50%) vagy az árkorlátodat (`wishlist_max_price`). Minden árat egyszer jelez.

### Kívánt árak a kívánságlistádhoz (3.3.3)

- **Mondd meg az árad:** a kívánságlistád minden játéka kaphat saját árat, legkisebb kedvezményt, vagy azt, hogy csak a legalacsonyabb árán. Ha ez teljesül, szól. Az összes többi játékra az általános szabályaid érvényesek, és egyes játékok elnémíthatók.
- **Tényleg olcsó?** A lista a mai ár mellett a legalacsonyabb árat is mutatja. A saját ingyenes IsThereAnyDeal-kulcsoddal ez a Steam valaha volt legalacsonyabb ára; kulcs nélkül a program azokkal az árakkal számol, amelyeket maga látott.
- **Egyszer szól, és időben:** üzenet a PC-n, a telefonon és, ha szeretnéd, a Discordon és társain, minden ajánlatról egyszer. Kérésre emlékeztetőt is kapsz néhány órával egy ajánlat vége előtt. Eddig csak egy sor jelent meg a naplóban. A program soha nem vásárol semmit.
- **Androidon és iPhone-on is:** a könyvtárban a „Kívánságlista és akcióriasztó” oldal mutatja az árakat, a legalacsonyabb árakat és az ajánlatok végét, kereséssel és szűrőkkel. Az irányítási jogú telefonok ott kívánt árakat is megadhatnak. A PC-n te választod ki, mely telefonok látják a listát, és a telefon semmit sem őriz meg.

## 📅 Megjelenési naptár (2.8.1)
Megmutatja, mikor jelennek meg a Steam-kívánságlistád játékai, és előre szól. A Steam néhány játékhoz pontos napot ad meg, másokhoz csak hónapot, negyedévet vagy évet; azok a hónap alatt állnak, mert a naptár soha nem talál ki napot. Nem kell bejelentkezés, de a kívánságlistának nyilvánosnak kell lennie, vagy meg kell adni egy webes API-kulcsot.

- **A kívánságlistád naptárként:** a *Free Packages → Megjelenési naptár* minden játékot azon a napon mutat, amikor kijön, a képével, hónapról hónapra vagy listaként, visszaszámlálással. Egy kattintás megnyitja az áruházi oldalt.
- **Időben szól:** üzenetet kapsz az előző napon, ha megjelent egy játék, ha bejelentenek egy dátumot, és ha eltolják. A PC-n, a telefonon és, ha szeretnéd, a Discordon és társain. Egyes játékok elnémíthatók.
- **Soha nem talál ki napot:** ha a Steam csak hónapot, negyedévet vagy évet mond, a játék a hónap alatt áll, nem pedig egy kitalált napon.
- **Vidd magaddal:** minden pontos nap elmenthető naptárfájlként a Google Naptárba, az Outlookba vagy a telefonra. Bejelentkezés nem kell, de a kívánságlistának nyilvánosnak kell lennie, vagy webes API-kulcsot kell megadni.

## 📰 A játékaid hírei (3.2.4)
A játékaid készítőinek javításjegyzékei és hírei, úgy, ahogy a Steam közzéteszi őket. Sem bejelentkezés, sem kulcs nem kell. A Steam lekérdezése játékonként történik: gyakran azoknál, amelyekkel játszol, ritkán a többinél.

- **Egyetlen lista az összes játékodhoz:** „A játékaid hírei” gomb a *Statisztika* oldalon megmutatja a meglévő játékaid frissítési jegyzeteit és bejelentéseit, a legújabb elöl. Csak frissítési jegyzetek, csak olvasatlanok, csak csillagos játékok, vagy keresés. A szöveget közvetlenül az alkalmazásban olvashatod, a te nyelveden, ahol a készítők lefordították. Egy futó játékon a jobb kattintás a saját híreit nyitja meg.
- **Szól, ha szeretnéd:** adj csillagot a kedvenc játékaidnak, és üzenetet kapsz, ha valami új jelenik meg, a PC-n, a telefonon és, ha szeretnéd, a Discordon és társain. Több bejegyzést egyetlen üzenetbe gyűjt össze.
- **Kíméli a Steamet:** nem kell se bejelentkezés, se kulcs. Az alkalmazás játékonként kérdez, óránként legfeljebb 240-szer: gyakran ahhoz, amivel játszol, ritkán a többihez. Nagy könyvtárnál egy-két napba telik, amíg minden játék egyszer sorra kerül. Beállítható, milyen gyakran és mely játékoknál.
- **Android és iPhone:** ugyanez a lista az alkalmazás *Könyvtár* oldaláról nyílik meg, és minden játék oldaláról eljutsz a saját híreihez. Amit az egyik eszközön elolvastál, az mindegyiken olvasott.

## 🔑 Kulcsok beváltása (0.7.4)
Illeszd be egyszerre sok Steam-kulcsot; a program egyenként beváltja őket, és tiszteletben tartja a Steam korlátját. Az eredménylista (`keys_redeemed.json`) csak **kitakarva** tárolja a kulcsokat.

## 💾 Játékállások (0.7.8)
Felsorol minden játékot, amelynek ezen a PC-n Steam-felhős mentése van. Ments ZIP-be kiválasztott vagy minden játékot, tartsd meg játékonként a legújabb N mentést (`savegame_keep`), és állítsd vissza bármelyiket. Minden visszaállítás előtt előbb a mostani fájlok mentődnek el. Ha másik PC-re költöztetnéd a mentéseket: másold át a mentési mappát, válaszd ki ott, és állítsd vissza.

**Mentési helyek a Steam-felhőn túl (1.3.9):** a Ludusavi-adatbázissal (nyílt jegyzék, kérésre letöltve, gyorsítótárazva, hetente ETag alapján frissítve) az ablak az AppData, a Dokumentumok, a játékmappa és a beállításjegyzék mentéseit is megtalálja. Minden hely hordozható formában tárolódik (`<winAppData>/…`), így a visszaállítás másik PC-n is működik. Lehetőségek: mely játékok, mentési/beállítási helyek, más rendszerek, Proton, beállításjegyzék, biztonsági fékek, további játékmappák; alapnézet plusz „Speciális”. Licenc: Ludusavi Manifest MIT, adatok PCGamingWiki CC BY-NC-SA 3.0.

**Mentésszerkesztő (1.4.1):** a *✏ Mentés szerkesztése…* megnyitja a kiválasztott játék mentésfájljait, és egyes értékeket módosít: a JSON, INI/CFG, XML, plist, SQLite, a beállításjegyzékbeli Unity PlayerPrefs és a gzip/zlib-tömörített mentéseket a saját formátumukban, minden mást hexaként (számok és szöveg keresése, bájtok javítása). Csak a módosított értékeket írja, a többi bájtról bájtra megmarad. Minden mentés előtt a fájl a `savegames/editor/<AppID>/` mappába másolódik (a *Visszavonás* visszahozza); ha közben a játék módosította a fájlt, semmit sem ír. Előbb zárd be a játékot. 22 beállítás (`save_editor_*`).

**Új fő lap: *💾 Játékállások* (1.4.7):** a könyvtárad minden játéka egy listában, mellette az ezen a PC-n talált mentésekkel (a Steam-felhő mappái és a Ludusavi-helyek): forrás, fájlok, méret, utolsó változás és az eddigi biztonsági mentések. Keress név vagy AppID szerint, mutasd az összes játékot, csak a mentéssel rendelkezőket vagy csak a mentés nélkülieket, és rendezz név, utolsó változás, méret vagy AppID szerint, bármi is pörög éppen. A *✏ Mentés szerkesztése…*, a *💾 Biztonsági mentés most*, a *📂 Mappa megnyitása* és a *Helyek megjelenítése* a kiválasztott játékra vonatkozik; a *📄 Bármilyen fájl megnyitása…* olyan mentést nyit meg, amelyet a keresés nem talált meg. Korábban a Mentésszerkesztő négy kattintás mélyen volt: *Beállítások → Extrák → Játékállások*. A *✏ Mentés szerkesztése…* azonnal a játék szerkesztőjét nyitja, a *🗂 Játékállások …* pedig a biztonsági mentések ablakát, a játékkal már kiválasztva. Beállítható: automatikus keresés a lap megnyitásakor, a könyvtárban nem szereplő játékok mentéseinek felsorolása is, a biztonsági mentések megjelenítése, és hogy mit tegyen a dupla kattintás (szerkesztés, helyek megjelenítése, mappa megnyitása, biztonsági mentés). A `config.json` fájlban van (`savetab_*`).

**Játékállások közérthetően, csalásmenü és modok (1.5.7):**
- **Pénz krikszkraksz helyett:** a pénz, a tapasztalat, a sütik vagy a gömbök egyszerű értékként látszanak, gyorsgombokkal (+1 000 000, ×10, Max) és kész csalásokkal, például „minden megjavítása” vagy „minden képesség”. Az első játékok: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Csalások és érthető szöveg:** a Játékállások lap új gombja azokat a kódokat, konzolparancsokat és indítási opciókat is felsorolja, amelyeket maguk a játékok ismernek (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, összesen 20 játék), és egy kész játékállást is a helyére tesz (Tomb Raider 2013, Just Cause 2).
- **Modok a saját GitHub-tárhelyükről:** egy kattintással telepíthetők, frissíthetők és eltávolíthatók, elsőként a Buckshot Mod Menu. Egy telepítő csak akkor indul el, ha az ellenőrzőösszege egyezik azzal, amit a GitHub megad.
- **Csak offline:** az online játékok és a csalás elleni védelemmel ellátott játékok zárva maradnak. Minden mentésről másolat készül a módosítás előtt, és utána újra beolvassa. A kamionos értékeket valódi mentésekkel ellenőriztük, de futó játékban még nem. Lehetőségek: `cheats_*` a `config.json` fájlban, saját játékleírásokkal együtt.

**Nem Steames játékok mentései, biztonságosabb mentés a beállításjegyzékbe (2.5.5):**
- **Nem Steames játékok:** a *Játékállások* lap most azoknak a játékoknak a mentéseit is megtalálja, amelyeket te magad adtál a Steamhez, és amelyek általad megadott mappákban vannak. A Ludusavi adatbázisában keresi őket (körülbelül 2700 játék, amely nincs a Steamen, és azok, amelyek máshol is léteznek).
- **Saját játékok:** mindenhez, amit egyetlen lista sem ismer, írj be egy nevet, és válaszd ki a mappákat vagy fájlokat. A mentés és visszaállítás úgy működik, mint minden más játéknál. Egész meghajtókat és olyan mappákat, mint a Dokumentumok, visszautasít.
- **A beállításjegyzékbeli mentések biztonságos visszaállítása:** visszaállítás előtt most a jelenlegi beállításkulcsokról is mentés készül, és a kérdés felsorolja a kulcsokat. Csak azokat a kulcsokat írja, amelyeket az adatbázis ehhez a játékhoz rendel; a mentésben lévő minden más kimarad. Ha a mentés egyik része hibás, semmi sem változik.
- **Nincs több fél érték:** a Unity-játékok bizonyos számokat szokatlan alakban tárolnak, amelyet a mentések eddig kettévágtak. Most bájtról bájtra megmaradnak. Új lehetőségek: a minden felhasználóra érvényes kulcsok is, az újabb értékek megtartása vagy pontos visszaállítás, méretkorlát. A Linuxon Protonnal futó játékok beállításjegyzék-mentéseire ez még nem terjed ki.

### Maguktól mentett játékállások (3.3.4)

- **Játszottál, leálltál, elmentve:** amikor abbahagysz egy játékot, a program lemásolja a játékállásait. Előbb összeveti őket a legutóbbi mentéssel, így semmit sem másol kétszer, ha nem változott semmi.
- **Maga után rendet rak:** játékonként öt automatikus mentés marad meg, vagy annyi, amennyit szeretnél. Kort és helykorlátot is megadhatsz. A legújabb mindig megmarad, a kézzel készített mentéseket pedig ez soha nem törli.
- **A te szabályaid:** minden játék, csak néhány, vagy néhány kivételével mind. Ha szeretnéd, játékindításkor vagy játék közben néhány percenként is ment. Az „Ami változott, mentése most” gomb egyszerre elvégzi az összes játéknál. Csak akkor hallasz róla, ha valami nem sikerül, minden mentés után, vagy soha.
- **Androidon és iPhone-on is:** a könyvtárban a „Játékállások” oldal mutatja, mely játékoknak van mentése, mikori és mekkora. Az irányítási jogú telefonok onnan mentést indíthatnak. Fájl soha nem kerül a telefonra, és mentést visszaállítani csak a PC-n lehet.
- Addig működik, amíg a program fut, olyan játékoknál, amelyeket a Steamen át indítasz. Macen a Steam nem mondja meg, melyik játék fut, ezért ott csak a gomb működik. Ki van kapcsolva, amíg be nem kapcsolod a beállításokban.

## 💽 Lemezterület és telepítések (0.7.6)
Minden Steam-könyvtármappa a szabad hellyel, minden telepített játék méret és utolsó játék dátuma szerint, *mappa megnyitása*, *Eltávolítás a Steamben*. A **maradékok** (árnyaló-gyorsítótár, műhelyfájlok, eltűnt játékok félbehagyott letöltései) csak a **lomtárba** kerülnek: véglegesen soha nem törli őket, játékmappához soha nem nyúl.

### Mely játékok mehetnek, ha megtelt egy meghajtó (3.4.0)

- **A pörgetés nem játék:** a Steam minden pörgetett játékhoz odaírja, hogy utoljára ma játszottál vele. A program előbb levonja a saját pörgetését, így látod, mihez nem nyúltál tényleg évek óta.
- **Csak annyi, amennyi kell:** te mondod meg, hány GB legyen szabad. A program pont elég játékot jelöl meg ehhez, elöl a nagyokat, amelyekkel rég nem játszottál, és előbb azt számolja bele, amit a Steam elfelejtett törölni.
- **Az eltávolítást a Steam végzi:** te választasz, a Steam játékonként még egyszer rákérdez. A lista mutatja, mely játékoknak van mentett játékállása, és egy gomb előbb elkészíti a hiányzókat. Egy játékot telepítés nélkül is pörgethetsz.
- **A te szabályaid:** figyelmeztetés adott számú GB vagy a meghajtó adott aránya alatt; elöl a legnagyobbak, a legrégebben játszottak vagy a legkevesebbet játszottak; a nemrég játszott, új és gyakran játszott játékok maradnak; egyes játékok és meghajtók végleg kihagyhatók.
- **Androidon és iPhone-on is:** a könyvtárban a „Helyfelszabadítás” oldal minden meghajtót és ugyanezt a listát mutatja. Az irányítási jogú telefonok megvédhetnek egy játékot. A telefonról semmit sem lehet eltávolítani.
- A lista a „Telepítés és lemezterület” ablak „Helyfelszabadítás” lapján van. A majdnem teli meghajtóról szóló üzenet ki van kapcsolva, amíg be nem kapcsolod a beállításokban, itt: „Helyfelszabadítás a teli meghajtókon”. Csak azt a pörgetést lehet levonni, amelyet ez a program feljegyzett.

## 🗂 Rend a gyűjteményekben (0.8.0, nem kötelező)
További Steam-gyűjteményeket épít a bepipált szabályok szerint: műfaj, játékidő-csoportok, telepített, ingyenes licencek, 100%-os teljesítmények. **Alapból semmi sem történik.** A saját gyűjteményeidhez soha nem nyúl: a program csak a saját névelőtagjával (`SIA · `) ír gyűjteményeket. A Steamnek zárva kell lennie; előbb biztonsági mentés készül, a *Biztonsági mentés visszaállítása* visszacsinálja.

### Gyűjtemények, amelyek szabályok szerint maguktól megtelnek (1.5.3)
- **„Minden demó”, „minden 100%-os teljesítményű”, „minden 90%-osra vagy jobbra értékelt”:** a *🏷 Gyűjtemények rendezése* alatt minden szabály egy Steam-gyűjteményt tart feltöltve, vagy egyet-egyet műfajonként, fő címkénként, értékelésenként, típusonként, megjelenési évenként vagy fejlesztőnként.
- **Sablonok és szabályszerkesztő:** 16 kész szabály a *Sablonból* alatt, vagy a sajátod 28 feltételből (típus, műfaj, címkék, értékelés, teljesítmények, játékidő, ár, Steam Deck, saját gyűjtemények …), „mind” vagy „legalább egy” kapcsolattal. A legkisebb méret, a „csak a 20 legjobb” és a kivételek a *Speciális* alatt vannak; az illő játékok száma élőben látszik.
- **Semmi előnézet és biztonsági mentés nélkül:** az előnézet megnevez minden játékot, amely bekerül (＋) vagy kikerül (−), csak a megváltozott gyűjtemények íródnak ki, és előbb a mentést összeveti az eredetivel. Amíg áruházi adatok hiányoznak, az írás zárva van. A saját gyűjteményeidhez soha nem nyúl.
- **A gyűjteményszabályokban (1.9.0):** a végigjátszási idő, az ebből lejátszott rész, az utolsó játék óta eltelt napok és a ProtonDB új feltételek, így a „Steam Decken ellenőrzött és 10 óránál rövidebb” egyetlen szabály. Az új sablonok között van a *Mesterien teljesített* (100%-os teljesítmények, és tovább játszva, mint amennyi egy végigjátszás) és a *Félbehagyott* (elkezdve, nem befejezve, hónapok óta érintetlen). A ProtonDB-t egyszerre egy játékról kérdezi, és csak azokról, amelyek minden más feltételt teljesítenek. A válaszok megmaradnak. Amíg hiányzik egy értékelés, a gyűjtemények írása zárolva marad, így egy játék sem esik ki tévedésből. A végigjátszási idők az IGDB-ről jönnek a saját ingyenes kulcsoddal, vagy az általad beírt időkből.

## 🧹 Steam-maradványok
Eltávolítja az üres `shadercache` mappákat és a nem telepített játékok árva beállításkulcsait (alapból be, `cleanup_steam_leftovers`). Gombok: *Steam-maradványok takarítása most* és *Steam újraindítása*.

## 👥 Steam-fiókok (1.5.9)
- **Egy kattintás bejelentkezés helyett:** a *Beállítások → Steam-fiókok* felsorolja azokat a fiókokat, amelyeket a Steam ezen a PC-n már megjegyzett. A program leállítja, ami fut, bezárja a Steamet, beállítja a másik fiókot, és újra elindítja a Steamet. Jelszót soha nem olvas, kér vagy tárol.
- **Minden fiók megtartja a sajátját:** a befejezett játékok, a Free Packages előzményei, a játékidő és a teljesítmények beállításai, a kizárások, a webes API-kulcs és az áruházi bejelentkezés egy fiókhoz tartozik, és visszajön, ha visszatérsz. Te választod meg, mi legyen külön. Ha az egyik program vált, a másik követi.
- **Semmi sem vész el:** a Steam két beállítását minden váltás előtt elmenti, és visszateszi, ha valami nem sikerül, az összeomlás miatt megszakadt váltást a következő indításkor befejezi, utána pedig a program ellenőrzi, ki jelentkezett be valójában.
- **Váltás után** alapból semmi sem indul el; ha szeretnéd, az, ami előtte futott, vagy ami azon a fiókon utoljára futott. A *Speciális* alatt: várakozási idők, a mentések száma, kapcsolat nélküli mód, a Steam kicsinyítve induljon, a bejelentkezési nevek mutatása (`account_*` a `config.json` fájlban).
- Fiók hozzáadása: a Steamben válaszd a „Fiókváltás” lehetőséget (ne a „Kijelentkezés”-t), jelentkezz be egyszer, és pipáld be az „Emlékezz rám” négyzetet.

## 🎪 Steam-események (1.6.2)
- **Mi zajlik, és mi van még hátra:** a *Beállítások → Steam-események* mutatja az aktuális Steam-leárazást, hogy az ingyenes tárgyaiból hány van már meg, mi történt ma, és a következő leárazások, fesztiválok és a Next Fest dátumait.
- **Előbb egy emlékeztető:** alapból a program csak szól, ezen a PC-n és a telefonon, és minden üzenet egyszer jön. Ha engedélyezed, minden nap végigmegy a felfedezési listádon, de csak addig, amíg a leárazás ad érte valamit, és minden játék után szünettel. A nap ingyenes matricáját is elveszi, ha a leárazásban van ilyen.
- **Soha nem pénz, pont vagy szavazat:** semmit sem vesz meg, pontot sem költ, és a Steam-díjak szavazata a tiéd marad. A felfedezési lista játékai utána megtekintettnek számítanak. Ha a Steam megváltoztat valamit, a program szól és megáll, ahelyett hogy találgatna.
- **Sok lehetőség** a *Speciális* alatt: melyik lista, naponta hányat, szünet, napszak, mely üzenetek, hány nappal előbb (`event_*` a `config.json` fájlban). A két program megosztja az előrehaladást, így semmi sem történik kétszer. Utánzott Steammel ellenőrizve; a bejelentkezést igénylő lépések igazi fiókon még nem futottak.
- A telefonon az alkalmazás 1.6.2-es verziója kell hozzá, és az üzenet a PC-s program nyelvén jelenik meg. A segéd mindkét program ablakában fut, kiszolgálómódban nem.

## 📸 Képernyőképek és műhelyfájlok egy ablakban (1.6.3)
- **A PC összes képernyőképe:** játék szerint rendezve, előnézettel, kereséssel, szűrőkkel és mérettel. A játéknevek a PC-dről jönnek, így internet nélkül is működik.
- **Törlés védőhálóval:** a Steamnek bezárva kell lennie, a program előbb kérdez, és minden kép egy biztonsági ZIP-be kerül. Egy kattintás mindent visszahoz, a Steam listájának bejegyzésével együtt.
- **Exportálás és hozzáadás:** mentsd a képeket ZIP-be vagy olvasható nevű mappába, vagy tedd a saját PNG- és JPG-képeidet a Steam képernyőképlistájába. A program semmit sem tölt fel és nem tesz közzé, azt te magad teszed meg a Steamben.
- **Műhely:** minden letöltött elem névvel, mérettel és állapottal: naprakész, újabb verzió vár, hiányzik, eltávolították a Műhelyből. A már nem telepített játékok maradékai kérdés után a lomtárba kerülnek.
- **Lehetőségek:** `shots_*` és `workshop_*` a `config.json` fájlban. Eddig csak kitalált Steam-mappákkal próbáltuk ki, igazival nem.

### A képernyőképek maguktól a saját mappádba másolódnak (3.3.8)

- **Nyomd meg az F12-t, játssz tovább, és találd meg újra:** a Steam olyan mappákba rejti a képernyőképeket, amelyeknek szám a nevük. Amikor abbahagyod a játékot, a program minden új képről másolatot tesz a mappádba, olvasható névvel, például „Half-Life 2 2026-12-28 21-04-10.jpg”, játékonként egy mappával.
- **Mellékesen biztonsági mentés a felhődbe:** válassz egy mappát, amelyet a Proton Drive, a OneDrive vagy más szolgáltatás szinkronban tart, és a képek oda is eljutnak. Maga a program semmit sem tölt fel.
- **Az eredetiek maradnak, ahogy vannak:** a Steam mappáját csak olvassa, a te mappádban pedig soha semmit nem töröl vagy cserél le. Ami már ott van, azt nem másolja kétszer, és amelyik másolatot kidobod, az nem jön vissza.
- **A te szabályaid:** minden játék, csak néhány, vagy néhány kivételével mind; játék, év vagy hónap szerint rendezve; a már meglévő képek is, vagy csak az újak. A program helyet hagy a meghajtón, alapból 1000 MB-ot, és csak akkor szól, ha valami nem sikerül.
- **Androidon és iPhone-on is:** a könyvtárban a „Képernyőképek” oldal mutatja, hány képe van az egyes játékoknak, és hánynak van másolata. Az irányítási jogú telefonok elindíthatják az újak másolását. A kis előnézeti képek a telefonon ki vannak kapcsolva, amíg a PC-n nem engedélyezed őket, mert a képernyőképeken csevegések vagy nevek is látszhatnak.
- Addig működik, amíg a program fut, és ki van kapcsolva, amíg be nem kapcsolod a beállításokban, itt: „A képernyőképek automatikus másolása”, vagy a „Képernyőképek és Műhely” ablakban. A rejtett játékok képei kimaradnak, hacsak nem kéred őket.

## 🖼️ Az egész Steam áruház képei előre (1.7.4)
- **Az egész áruház a lemezeden:** a Beállítások egyik lehetősége a Steam összes áruházi oldalának képét egyetlen fájlba tölti. Az Áruházi keresés és a Free Packages ekkor azonnal mutatja a képeit, internet nélkül is. Alapból ki van kapcsolva.
- **Indítás előtt tudod a méretet:** a program betölt néhány valódi képet, és megmondja, mennyi hely és idő kell a többihez. 2026 decemberében az egész áruházra mérve: körülbelül 12 GB normál, 3 GB kis és 25 GB nagy méretben, több óra a háttérben.
- **Te döntesz:** az egész áruház, csak a könyvtárad vagy csak a kívánságlistád; játékok, DLC-k, demók és egyebek; képméret, mappa, korlát GB-ban, sebesség és napszak (`spic_*`). Szünetel, amíg te magad játszol.
- **Megállás és folytatás:** bármikor szüneteltethető, újraindítás után ott folytatja, ahol abbahagyta. A két program közösen használja a fájlt, és soha nem tölti be kétszer ugyanazt a képet. Törlés előtt mindig kérdez.
- **Több memória a képeknek:** 256 MB a 64 helyett, legfeljebb 8 GB (`qt_pic_memory_mb`).

## 🗃️ Évvisszatekintő (1.9.8)
- **A PC-d személyi aktája:** a statisztikai oldal *Évvisszatekintő* gombja egy ötoldalas aktát nyit meg: blokkolókártya, műszakok, feladatok, kitüntetések, ajánlólevél. Minden oldal képként elmenthető.
- **Csak ami bizonyított:** a feljegyzett futásokat és a Steam feloldási időpontjait számolja, semmit sem becsül, és megmondja, melyik naptól vannak adatok. Az első indításkor a program saját naplójából olvassa ki a régebbi futásokat. Több Steam-fióknál ezt kihagyja, mert a napló nem mondja meg, kinek a futása volt.
- **Mindkét program feljegyzi:** hogy melyik játék mikor futott, és mikor gyűjtött be egy ingyenes csomagot, az most végleg megmarad, évente egy kis fájlban az adatmappában (`play_history_2026.json`). A számítógépeden marad.
- **Hat lehetőség:** például a listán lévő játékok száma, a játéknevek elrejtése, vagy egyszerű mondatok a kacsintás helyett.

**Steam Visszajátszás (2.6.8)**

- **Hatodik oldal: „Steam Visszajátszás”:** az Évvisszatekintő most azt is mutatja, amit maga a Steam számolt: órák, játékok, teljesítmények, egymást követő napok, órák havonta és a legtöbbet játszott játékok, amellett, amit az alkalmazás feljegyzett.
- **Semmi becslés:** a Steam január 1-jétől december 14-éig számol minden eszközödön, az alkalmazás csak azt, amit ezen a PC-n indított. Ezt az oldal meg is mondja. Ha a Steam nem ad számokat, megírja, miért, és egy gomb megnyitja a visszajátszást a Steam saját oldalán.
- **Őszinte megjegyzés:** a beolvasást valódi, nyilvános visszajátszásokkal próbáltuk ki. Privát visszajátszáshoz kell a Steam-bejelentkezésed vagy a webes API-kulcsod; ezt eddig csak utánzott Steammel próbáltuk ki.

## 🏆 Trófeaszekrény a legritkább teljesítményeiddel (3.4.3)

- **A legritkábbak elöl:** a Steam csak játékonként mutatja meg, milyen ritka egy teljesítmény. A „Trófeaszekrény” az egész könyvtárad feloldott teljesítményeit egyetlen listába teszi, azzal az aránnyal, ahány játékosnak az adott teljesítmény megvan.
- **Pontok:** minél ritkább, annál több: 1 pont azért, ami mindenkinek megvan, 100 pont 1%-nál, 1000 pont 0,1%-nál és alatta. Azt is látod, hány van meg legfeljebb 1%-os, 5%-os, 10%-os, 25%-os és 100%-os.
- **Három lista:** a teljesítmények, a játékok a pontjaikkal és a legritkább teljesítményükkel, valamint a legutóbb hozzáadottak. Kereshetsz bennük, és CSV-táblázatként mentheted őket.
- **A program segítsége nélkül, ha szeretnéd:** a „Csak a program segítsége nélküli játékok” kapcsoló kihagy minden játékot, amelyben futott a teljesítménymód. Ami marad, azért tényleg megdolgoztál.
- **Üzenet egy ritkaságról, ha szeretnéd:** te választod meg, hány százaléktól, és hogy minden játéknál vagy csak a segítség nélkülieknél. Ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on is:** a könyvtárban a „Trófeaszekrény” oldal ugyanezeket a listákat és a kapcsolót mutatja. A telefon semmit sem ment el belőle.
- A „Trófeaszekrény” gombbal nyithatod meg a „Statisztika” oldalon. Kell hozzá a webes API-kulcsod, és a játékadatoknak nyilvánosnak kell lenniük a Steamen. Egy nagy könyvtárat apránként, szünetekkel kérdez le; később már csak az új teljesítményeket kapott játékokat. Egyes játékokat és a több ezer teljesítményt tartalmazókat ki lehet hagyni.

## 📚 Dolgozd le a szégyenkupacodat (3.4.4)

- **Mi vár még:** a „Szégyenkupac” az egész könyvtáradat ezekbe a csoportokba rendezi: Soha nem nyúltál hozzá, Most játszom, Félbehagyott, Kész, Mesterien teljesített, Feladva, Soha nem ér véget.
- **Csak az számít, amit tényleg játszottál:** a pörgetést levonja, és a program által feloldott teljesítmények nem számítanak. Egy 100%-os játék, amellyel soha senki nem játszott, a kupacon marad.
- **Mit fejezz be legközelebb:** a játékok az általad választott sorrendben, mindegyik a hátralévő idővel. Azt is látod, hány órát igényel az egész kupac, és mikor tűnik el a saját tempódban.
- **A te szavad számít:** kézzel is megadhatod egy játék állapotát és végigjátszási idejét, kihagyhatsz egyes játékokat, és CSV-táblázatként mentheted a listákat.
- **Üzenetek csak akkor, ha szeretnéd:** ha befejeztél egy játékot, és hetente vagy havonta egyszer arról, hogy áll a kupac. Mindkettő ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on is:** a könyvtárban a „Szégyenkupac” oldal ugyanezeket a listákat mutatja. Egy irányítási jogú telefon a játékok állapotát is beállíthatja. A telefon semmit sem ment el belőle.
- A „Szégyenkupac” gombbal nyithatod meg a „Statisztika” oldalon. Ehhez semmit sem kérdez a Steamtől. A végigjátszási idők az IGDB-ből jönnek a saját ingyenes kulcsoddal, vagy tőled; nélkülük is megmutatja, mihez nem nyúltál soha.

## 📥 A Steam letöltései egy pillantásra (3.4.6)

- **Mi töltődik, mi vár, és miért:** a „Steam-letöltések” minden nem naprakész játékot megmutat azzal, hogy hol tart, a sebességgel és a hátralévő idővel, és listát vezet arról, ami elkészült.
- **A pörgetés már nem akadályozza a frissítéseidet:** hacsak a Steamben nem engedélyezed, játék közben nem tölt le, és a Steam szemében egy pörgetett játék is futó játék. „A pörgetés helyet ad a letöltéseknek” beállítással a játékidő, a teljesítmények és a játékkártyák szünetelnek, amíg minden le nem töltődött, utána maguktól folytatják. Ki van kapcsolva, amíg be nem kapcsolod; az „Adjon helyet most” gomb egyszer teszi meg.
- **A PC ébren marad hozzá:** nem alszik el, amíg a Steam nem végzett. Hogy utána mi történik, azt a „PC alvása” alatt döntöd el; ha szeretnéd, a letöltések egyedül is kikapcsolhatják.
- **Üzenetek csak akkor, ha szeretnéd:** minden elkészült játéknál, vagy egyszer, amikor minden megvan, és akkor, ha a Steam visszatart egy letöltést.
- **Androidon és iPhone-on is:** a könyvtárban a „Steam-letöltések” oldal ugyanezt mutatja. Egy irányítási jogú telefon félreállíthatja vagy továbbengedheti a pörgetést. A telefon semmit sem ment el belőle.
- A „Steam-letöltések” gombbal nyithatod meg a „Statisztika” oldalon. A Steam fájljait csak olvassa, a beállításait soha nem módosítja, és ehhez semmit sem kérdez a Steamtől az interneten. Hogy milyen szorosan követi, az attól függ, milyen gyakran írja a Steam ezeket a fájlokat.

## 🪦 Nézd meg, mely játékaidat nem lehet már megvenni (3.4.7)

- **Mi tűnt el a boltból:** a „Már nem kapható” felsorolja a könyvtárad azon játékait, amelyeket a Steam már nem árul, három csoportban: Már nem kapható, Az áruházi oldal eltűnt, Nem a te országodban. Ezek a tieid maradnak, és tovább játszhatsz velük.
- **Mióta:** a Steam nem mondja meg, mikor tűnt el egy játék. Ezért a program naponta egyszer magától megnézi, és feljegyzi a napot. Ami már az első pillantás előtt eltűnt, annál a lista azt írja, hogy az adott nap „előtt”.
- **Nincs vaklárma:** egy játék csak akkor számít, ha 12 órával később, a második pillantásnál is hiányzik. Ha az áruház azt állítja, hogy egyszerre tűnt el a játékaid többsége, semmit sem jegyez fel.
- **Üzenetek csak akkor, ha szeretnéd:** ha eltűnik egy játék, vagy akkor is, ha visszatér. A kívánságlistád is figyelhető, mert ami ott eltűnik, azt a Steamtől már nem lehet megvenni. Mindkettő ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on is:** a könyvtárban a „Már nem kapható” oldal ugyanezt a listát mutatja. A telefon semmit sem ment el belőle.
- A „Már nem kapható” gombbal nyithatod meg a „Statisztika” oldalon. 200 játékonként egy kérésbe kerül a Steamnél, kulcs és bejelentkezés nélkül. A demók, tesztverziók és eszközök kimaradnak, hacsak nem szeretnéd látni őket. A lista CSV-táblázatként menthető.

## 🧩 Nézd meg, mely DLC-k hiányoznak a játékaidhoz, és mennyibe kerülnek (3.4.9)

- **Mi hiányzik:** „A játékaid DLC-i” felsorolja a játékaidhoz tartozó DLC-ket, amelyek nincsenek a fiókodban, a mai árral, a kedvezménnyel és az akció utolsó napjával. Ezek között válthatsz: Az összes hiányzó, Leárazva, Ingyenes, Új, Játékok.
- **Mennyire teljes egy játék:** a játékoknál látszik, hány DLC-jük van meg neked, és a hiányzók együtt mennyibe kerülnek, ma és a kedvezmények nélkül.
- **Nem találgat:** hogy mi a tiéd, az a Steam licenclistájában áll ezen a PC-n. Ha az hiányzik, az oldal ezt megmondja, ahelyett hogy mindent hiányzónak nevezne.
- **Üzenetek csak akkor, ha szeretnéd:** ha új DLC jelenik meg egyik játékodhoz, vagy ha valamelyik akciós, az általad választott kedvezménytől és legfeljebb a megadott árig. Minden ajánlatról egyszer szól. Ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on is:** a könyvtárban „A játékaid DLC-i” oldal ugyanezeket a listákat mutatja. A telefon semmit sem ment el belőle.
- „A játékaid DLC-i” gombbal nyithatod meg a „Statisztika” oldalon. 200 játékonként és 200 DLC-nként egy kérésbe kerül a Steamnél, kulcs és bejelentkezés nélkül. A program soha nem vásárol semmit: a dupla kattintás csak az áruházi oldalt nyitja meg. A listák CSV-táblázatként menthetők.

## 🚀 Az összes játékod indítási opcióinak megtekintése, módosítása és visszaállítása (3.5.0)

- **Minden egy listában:** a Steam az olyan indítási opciókat, mint a `-novid`, minden egyes játék tulajdonságai közé rejti. Az „Indítási opciók” az egész könyvtáradhoz megmutatja őket, kereséssel és CSV-táblázatként.
- **Csak akkor módosít, ha a Steam be van zárva:** a Steam kilépéskor maga írja a fájlját, és minden változtatást visszacsinálna. Ezért a módosítás vár, és azonnal bekerül, amint a Steam bezárult. A program emiatt soha nem zárja be a Steamet, és előtte másolatot készít a fájlról.
- **Semmi sem vész el többé:** az indítási opciók nincsenek benne a Steam-felhőben. Ha ezen a PC-n eltűnnek, például a Steam újratelepítése után, „Az elveszettek visszahozása” visszateszi őket. A program minden változást feljegyez a napjával együtt.
- **Sok játék egyszerre:** jelölj ki több játékot, hogy hozzáadj valamit, kivegyél valamit, vagy saját sablont használj. Ami elírásnak tűnik, meg van jelölve: lezáratlan idézőjel, kétszer szereplő szó, hiányzó `%command%`.
- **Androidon és iPhone-on csak olvasásra:** egy indítási opció bármilyen programot elindíthat, ezért telefonról nem módosítható. A bennük lévő jelszavakat és kulcsokat a PC kitakarja, mielőtt elküldi.
- Az „Indítási opciók” gombbal nyithatod meg a „Statisztika” oldalon. A Steamet semmiről sem kérdezi, minden egyetlen fájlban történik ezen a PC-n.

## 👥 Hányan játszanak éppen a játékaiddal (3.5.2)

- **Pillantás minden váróterembe:** a „Játékosszámok” az egész könyvtáradhoz megmutatja, hány embernél fut most az adott játék, kereséssel, szűrővel és CSV-táblázatként.
- **A zsúfolttól a kihaltig:** minden játék elárulja, mennyire él. Meg vannak jelölve azok, amelyekben egy lélek sincs, és azok is, amelyekben a pörgető PC-d a teljes közösség. Ha a Steam egy játékot nem számol, azt írja ki, nem pedig nullát.
- **Mi a szokásos:** a Steam mindig csak a pillanatnyi számot mondja meg. A program ezért feljegyzi minden nap legjobb számát, és három nap után megmutatja, hogy a szokásosnál többen vagy kevesebben játszanak-e, meg a valaha látott legmagasabb számot.
- **Amikor egy játék felébred vagy elalszik:** ha szeretnéd, üzenetet kapsz a PC-n, a telefonon vagy a Discordon. Csak akkor számít, ha néhány órával később egy második pillantás is ugyanezt mondja, mert hajnali négykor minden játék csendes. Ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrővel, a demóban is. A rejtett játékok kimaradnak.
- A „Játékosszámok” gombbal nyithatod meg a „Statisztika” oldalon. Nem kell hozzá se kulcs, se bejelentkezés. A Steam kérdésenként egy játékra válaszol, ezért egy nagy könyvtárat kis adagokban, a napra elosztva kérdez le; hogy milyen gyakran és milyen gyorsan, azt te döntöd el.

## ☁️ Nézd meg a Steam-felhődben lévő játékállásokat, és másold őket a PC-dre (3.5.3)

- **Pillantás a felhőbe:** a „Játékállások a Steam-felhőben” megmutatja, mely játékokhoz őriz fájlokat neked a Steam, hányat és mekkorát, a nem telepített játékoknál is. Kereséssel, szűrővel és CSV-táblázatként, minden játékhoz a fájlok listájával.
- **Másolatok otthonra:** egyetlen gomb másolatokat tesz a PC-d egyik mappájába, minden játékot a sajátjába. Utána már csak az új és módosult fájlokat tölti le. Ha szeretnéd, a program magától csinálja; ez ki van kapcsolva, amíg be nem kapcsolod.
- **A régebbi változatok maradnak:** ha egy játékállás megváltozik, az előző másolataid megmaradnak, alapból fájlonként három. Ami a felhőből eltűnik, a PC-den marad.
- **Csak olvas:** a felhőben semmit sem módosít, töröl vagy tölt fel. Ha a meghajtó túlságosan megtelik, a másolás időben megáll, és szól.
- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrővel, a demóban is, és egy gomb, amellyel a PC egy játékot vagy az összeset átmásolja. A másolatok mindig a PC-re kerülnek, és a telefon nem lát fájlneveket.
- A „Játékállások a Steam-felhőben” gombbal nyithatod meg a „Statisztika” oldalon. Azt a webes bejelentkezést használja, amelyet az ingyenes csomagokhoz már beállítottál. A megnézés egy kérésbe kerül a Steamnél; a másolás minden újdonságot tartalmazó játéknál még egybe.

## 📌 Saját jegyzetek, értékelések és állapotok minden játékhoz (3.5.5)

- **Hol is tartottam?** A „Játékjegyzetek” minden játékhoz őriz egy jegyzetet: hol hagytad abba, mi következik, melyik ajtót ne nyisd ki soha többé. Keresés nevekben és szövegekben, szűrők, kitűzött játékok legfelül, és CSV-táblázatként is.
- **A te értékelésed, a te ítéleted:** öt csillag felekkel, 1-től 10-ig vagy 1-től 100-ig; a skálát bármikor átállíthatod, semmi sem vész el. Ugyanitt adhatod meg, hogy egy játék kész, szünetel vagy abbahagytad, és a „Szégyenkupac” azonnal tud róla. Egy lista megmutatja, mit játszottál végig, de sosem értékeltél.
- **Emlékeztető a jó pillanatban:** ha szeretnéd, a jegyzet megjelenik egy játék indításakor, a végén pedig megkérdezi, hol hagytad abba. A pörgetett játékok nem számítanak. Ki van kapcsolva, amíg be nem kapcsolod.
- **Magánügy:** a jegyzetek a program mappájában maradnak. A Steam soha nem látja őket, a naplóba sem kerülnek be, a telefonra küldött üzenetek pedig csak annyit mondanak, hogy van jegyzet, azt nem, hogy mi áll benne.
- **Androidon és iPhone-on:** olvasás, írás, értékelés és kitűzés a kanapéról, a demóban is. Ha a jegyzet közben a PC-n megváltozott, semmit sem ír felül, hanem szól. A telefon nem őriz másolatot, és te döntöd el, mely telefonok láthatják a jegyzeteket.
- A „Játékjegyzetek” gombbal nyithatod meg a „Statisztika” oldalon, vagy egy játék menüjében ezzel: „Jegyzet és értékelés”. Az emlékeztetőkhöz tudni kell, melyik játék fut; ahol a Steam ezt nem mondja meg, a jegyzetek akkor is működnek.

## 🛍️ Más áruházakból származó játékaid összevetve a Steammel (3.5.6)

- **Hol mim van meg?** A „Más áruházak játékai” felsorolja, mid van az Epicnél, a GOG-nál és az Amazonnál, az Epic Games Launcherből, a GOG Galaxyból, a Heroicból és az Amazon Gamesből olvasva. Ha a GOG Galaxyban Xbox-, Ubisoft- vagy más fiókot is összekapcsoltál, azok játékai is benne vannak. Kereséssel, szűrőkkel, az óráiddal és CSV-táblázatként.
- **Ne vedd meg kétszer:** a lista megjelöli, mi van meg neked a Steamen is, és mi van a Steam-kívánságlistádon, pedig máshol már a tiéd.
- **Őszinte a nevekkel:** az összevetés név szerint megy. Ha csak a kiadás más, például „Ultimate Edition”, azt írja, hogy „valószínűleg”, a felújított változatok pedig önálló játékok maradnak. Ha két játéknak csak a neve közös, egy jobb kattintás véget vet az összevetésnek.
- **Üzenet, ha szeretnéd:** ha egy játék kétszer is megvan neked, vagy ha egy kívánságod máshol már a tiéd. Ki van kapcsolva, amíg be nem kapcsolod.
- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrőkkel, a demóban is. Mappákat soha nem küld el, a rejtett játékok kimaradnak, és te döntöd el, mely telefonok láthatják.
- A „Más áruházak játékai” gombbal nyithatod meg a „Statisztika” oldalon. Csak olyan fájlokat olvas, amelyeket az indítóprogramok ezen a PC-n tárolnak: nincs bejelentkezés, nincs internet, és ott semmit sem módosít. A nem telepített indítóprogram egyszerűen kimarad.

## 🤝 Programok, amelyek a játékaiddal együtt indulnak és állnak le (3.5.8)

- **A segítőid veled tartanak:** az OBS, a Discord, egy modkezelő vagy a saját szkripted magától elindul, amikor játszani kezdesz, és bezárul, ha végeztél. Játék után van egy rövid várakozás, hogy egy összeomlás ne rántson magával mindent.
- **Minden programnak saját terve van:** minden játékhoz, néhány kivételével mindhez, vagy csak bizonyosakhoz; a játékkal együtt vagy utána (jó biztonsági mentéshez); késleltetéssel, indítási opciókkal, saját mappával és kis méretben (Windows).
- **Udvariasan zár be:** nyitva hagyja, megkéri, hogy záruljon be, vagy szükség esetén erővel zárja be. Azt a programot, amely már előtte is futott, soha nem zárja be.
- **Csak az igazi játék számít:** a csak pörgő játékok semmit sem indítanak el.
- **Androidon és iPhone-on:** látod, mely programok vannak nyitva, és mi történt utoljára, a demóban is, és mindegyiket be- vagy kikapcsolhatod. Telefonról nem lehet programot hozzáadni vagy elindítani, és a telefon soha nem lát fájlt vagy mappát.
- A „Programok a játékaidhoz” gombbal nyithatod meg a „Statisztika” oldalon; egy játék menüjében az „Indítás ezzel a játékkal” gyorsan hozzárendel egyet. Az olyan programot, amely rendszergazdai jogot kér, nem indítja el; az előzmények megírják.

## 🧩 Figyeld és mentsd a Műhely-modjaidat (3.5.9)

- **Lásd, mit művelnek a modjaid:** a „Műhely-modok” felsorolja a PC összes modját a Steam Műhelyből: melyikhez van frissítés, melyik változott, mióta utoljára játszottál, és melyik tűnt el a Műhelyből. Kereséssel, szűrőkkel, mérettel és CSV-táblázatként.
- **Őrizd meg, ami elveszne:** ha egy szerző töröl egy modot, a Steam előbb-utóbb a PC-dről is eltávolítja. Kérésre a program előtte átmásolja a modjaidat egy választott mappába: az összeset, csak bizonyos játékokéit, vagy csak azokat, amelyek most tűntek el.
- **Visszaút egy rossz frissítés után:** minden modból akár 20 régebbi verziót is megtarthatsz arra a napra, amikor egy frissítés tönkreteszi a játékállásodat.
- **Nincs vaklárma:** egy eltűnt modot csak egy második pillantás után jelez, és ha a Steam azt állítja, hogy egyszerre több mod tűnt el, velük együtt az összes, ami neked van, a program nem hiszi el. Az eltűnt modokról és a frissítésekről szóló üzenetek ki vannak kapcsolva, amíg be nem kapcsolod őket.
- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrőkkel, a demóban is. Onnan új ellenőrzést vagy másolást is indíthatsz; a fájlok mindig a PC-n maradnak, és mappákat soha nem küld el.
- A „Műhely-modok” gombbal nyithatod meg a „Statisztika” oldalon. Nem kell hozzá se kulcs, se bejelentkezés. A program csak azt másolja, amit a Steam már letöltött, és a Steam mappáiban semmit sem módosít.

## 📔 Napló arról, amivel tényleg játszottál (3.4.1)

- **A pörgetés nélkül:** a Steam összeadja a játékot és a pörgetést, ezért az órái itt keveset mondanak. A napló minden olyan játékot feljegyez, amely úgy fut, hogy nem ez a program indította, a kezdetével és a végével.
- **A valódi óráid, az első naptól:** „A könyvtár valódi órái” lista a Steam óráiból levonja azt a pörgetést, amelyről ez a program tud, minden játéknál és az egész könyvtáradnál.
- **Négy lista és egy grafikon:** játékok, napok, menetek és valódi órák, a mai napra, 7 napra, 30 napra, egy évre vagy mindenre, az előző ugyanilyen időszak mellett. Kereshetsz bennük, és CSV-táblázatként mentheted őket.
- **A te szabályaid:** a túl rövid menetek nem számítanak, és azok sem, amelyek olyan hosszúak, hogy biztosan elfelejtetted bezárni a játékot; a rövid szünetek a menethez tartoznak; egy átjátszott éjszaka számíthat az előző estéhez; egyes játékok kimaradnak. A meneteket törölheted, vagy a régieket elfeledtetheted.
- **Üzenetek, ha szeretnéd:** emlékeztető a szünetre, egy szó, ha elérted a napi keretedet, és összegzés minden héten vagy hónapban. Ki vannak kapcsolva, amíg be nem kapcsolod őket.
- **Androidon és iPhone-on is:** a könyvtárban a „Játéknapló” oldal ugyanezeket a listákat mutatja. A telefon semmit sem őriz meg belőle, és törölni sem tud.
- A „Játéknapló” gombbal nyithatod meg a „Statisztika” oldalon; a lehetőségek a beállításokban a „Játéknapló” alatt vannak. A meneteket Windowson és Linuxon jegyzi fel, amíg a program fut. Macen a Steam nem mondja meg, melyik játék fut, ezért ott csak a valódi órák működnek. Az a pörgetés, amely még a feljegyzések előtt történt, nem ismert, és játéknak számít.

## 👥 Összehasonlítás barátokkal (3.1.2)
A játékidőd a Steam-barátaidé mellett: az összes óra, az utolsó két hét és minden közös játékotok. Az alkalmazás csak azt látja, amit a Steam mindenkinek megmutat; a zárt profilok privátként szerepelnek. Amit beolvas, ezen a PC-n marad.

- **Három nézet:** a „Barátok” mindenkit órák szerint sorol fel, a helyezéseddel, és azzal, hogy ki van közvetlenül előtted és mögötted. Az „Egy barát” egyvalaki mellé állít téged, játékról játékra. A „játékonként” a helyezésedet mutatja az összes olyan barátod között, akinek megvan ugyanaz a játék.
- **Mindenkire ugyanaz a szabály:** a saját óráidat ugyanúgy kérdezi le, mint a barátaidéit, így senki sem indul előnnyel. Amíg játékok futnak, az óráid a listában is tovább nőnek.
- **Hol találod:** az „Összehasonlítás barátokkal” gomb a *Statisztika* oldalon van. Az alkalmazás egyik barátot a másik után kérdezi le, legfeljebb naponta egyszer, hacsak nem szeretnéd hamarabb. Egyes embereket és egyes játékokat is ki lehet hagyni.

## 🏅 Teljesítmények összehasonlítása (3.2.6)
A teljesítményeid a Steam-barátaidéi mellett: mind együtt, barátonként és játékonként, egészen az egyes teljesítményekig. A program csak azt látja, amit a Steam mindenkinek mutat. Amit beolvas, az ezen a PC-n marad; rajta kívül csak a párosított telefonjaid mutathatják meg.

- **Három nézet:** a „Barátok” mindenkit rangsorol a feloldott teljesítmények, a 100%-os játékok vagy az átlagos teljesítés szerint. Az „Egy barát” egyvalaki mellé állít téged, játékról játékra, és azt is tudja, hogy csak azokat a játékokat mutassa, ahol valamelyikőtöknek több van. A „játékonként” megmutatja, hányadik vagy az egyes játékokban, és kinek van a legtöbb.
- **Egészen az egyes teljesítményekig:** kattints duplán egy játékra, és látod az összes teljesítményét, mit kell tenni érte, milyen ritka világszerte, és mióta van meg egyikőtöknek vagy másikotoknak. Elöl az áll, ami csak a barátodnak van meg. A rejtett teljesítmények szövege rejtve marad, hacsak nem szeretnéd látni.
- **Kíméli a Steamet:** egy kérdés akár 100 játékot lefed, később pedig csak az új játékidejű játékokat kérdezi le újra, legfeljebb háromnaponta, hacsak nem szeretnéd hamarabb. A szünet, a barátok száma és az adatok kora beállítható.
- **Hol találod:** a „Teljesítmények összehasonlítása” gomb a *Statisztika* oldalon van. Azok a barátok és játékok, amelyeket az órák összehasonlításából kihagytál, itt is kimaradnak.
- **Androidon és iPhone-on is:** „Teljesítmények összehasonlítása” az alkalmazás statisztikai oldalán és minden játék oldalán: a rangsor, egy barát, és egy játék minden teljesítménye a dátummal. A PC-n te döntöd el, mely telefonok láthatják (`remote_friend_achievements`): ugyanúgy, mint az órákat, az összes, az „Irányítás” jogúak, csak a rendszergazda telefonok vagy egyik sem. Útközben titkosítva van, és a telefon semmit sem tárol belőle.

## 🎲 Játékest a Steam-barátaiddal (3.6.7)

- **Mivel játszhatunk ma este mindannyian?** Jelöld be, kik vannak benne, és a „Játékest” megmutatja az egész csoport többjátékos játékait: kinek van meg, hány órátok van összesen, az értékeléseket és az árat. Mentsd el a csoportot, és legközelebb egy kattintás elég.
- **Nem csak az, ami mindenkinek megvan:** a Remote Play Together funkciós játékokból egyetlen példány is elég mindannyiótoknak. Az ingyenes játékok és azok is szerepelnek, amelyek csak egyikőtöknek hiányoznak, azzal együtt, hogy kinek hiányoznak, és mennyibe kerülnek. A program soha nem vásárol semmit.
- **Az estédre szabva:** interneten, együttműködve, egymás ellen, egy kanapén vagy helyi hálózaton; mindenkinek új vagy mindenkinek ismerős; órák, értékelések, név vagy ár szerint. Ha így sem tudtok megegyezni, a sorsolás dönt, a lista pedig szövegként mehet a csevegésetekbe.
- **Senkiről nem találgat:** aki elrejti a játékait a Steamen, az név szerint szerepel, de nem számít bele. Az áruházat a játékokról kérdezi, emberekről soha. A Steam nem mondja meg, hányan férnek bele egy játékba, ezért nézd meg az áruházi oldalt, mielőtt mindannyian telepítitek.
- **Androidon és iPhone-on:** ugyanazok a csoportok, szűrők és sorsolás, a demóban is. A PC-n te döntöd el, mely telefonok láthatják (`remote_night`): ugyanúgy, mint az órákat, az összes, az „Irányítás” jogúak, csak a rendszergazda telefonok vagy egyik sem. A nevek titkosítva utaznak, és a telefon semmit sem tárol belőlük.
- A „Játékest” gombbal nyithatod meg a „Statisztika” oldalon. Az ingyenes Steam webes API-kulcsodat használja. Azok az emberek és játékok, amelyeket kihagytál a barátokkal való összehasonlításból, itt is kimaradnak.

## 🔎 Áruházi keresés (1.4.9)
Saját fő lap a **📊 Statisztikák** után: a teljes tárolt Steam-katalógusban (~200 000 alkalmazás) keres, internet nélkül is. Szűrj típus, ár, kedvezmény, teljesítmények, értékelési pontszám, megjelenés, platform, Steam Deck, címkék, kategóriák, fejlesztő és kiadó szerint, vagy írj be egy keresősort, például `trophies>=5000 price<=2`. **A meglévő játékok elrejtése** alapból be van kapcsolva. Kész keresések: *5000+ teljesítmény*, *a legolcsóbb játékok a játékszámhoz* (valódi fizetős játékok, ingyenesen játszhatók nélkül, ár szerint), *jól értékelt és olcsó* és továbbiak; mentsd el a sajátjaidat. Az oszlopok, a rendezés és a találatok korlátja a megjelenítési beállítások között van; exportálás CSV-be. Az első alkalommal a katalógus egyszer lekéri a további mezőket (körülbelül 25 perc a háttérben).

**Az áruházi keresésben (1.9.0):** két új oszlop, a *Végigjátszási idő* és a *ProtonDB* (mennyire jól fut egy játék Linuxon és Steam Decken). Mindkettő rendezhető, szűrhető az űrlapon, és beírható a keresősorba, például `deck:verified beat<=10` vagy `proton:gold`. A *Végigjátszási idők és ProtonDB betöltése* gomb a mostani keresés játékaihoz kéri le őket.

- **Csomagok a játékok mellett az áruházi keresésben:** a Steam minden gyűjtőcsomagja és csomagja (körülbelül 49 500) a játékai számával, azzal, hány új belőlük neked, és az új játékonkénti árral. Kész keresések, mint *A legolcsóbb játékonként* vagy *Minden 1 €-ig*, szűrőkkel és rendezéssel. Az első betöltés körülbelül tíz perc, utána a lista azonnal ott van. (2.1.1)
- **Megjelölés és gyűjtés:** jelölj be játékokat és csomagokat mindkét listában, például az összes 49 centest, és a *Kosárba rakás* együtt teszi őket a Steam kosaradba. Előtte látod a listát a mai árakkal. Ami már a tiéd, ami már a kosárban vagy egy megjelölt csomagban van, az kimarad.
- **A program soha nem fizet:** csak a kosarat tölti meg. A vásárlást te magad fejezed be a Steam oldalán.
- **Őszinte megjegyzés:** a csomagok és árak betöltését az igazi Steammel próbáltuk ki. Egy bejelentkezett fiók kosarának megtöltését eddig csak utánzott Steammel.

- **Csomagkatalógus:** a gyorsítótár beállításaiban új rész van a Steam-katalógus alatt. *A teljes csomagkatalógus gyorsítótárazása* minden létező csomagszámról megkérdezi a Steamet, és a válaszokat a `steam_cache.db` fájlban őrzi: minden áruházi csomag neve, ára, tartalma és kedvezménye, plusz amit a Steam az áruházon kívüli csomagokról elárul. Sokról ezek közül a Steam csak annyit mond, hogy létezik. (2.1.9)
- **A te tempódban:** minden mástól külön indítható, szüneteltethető és frissíthető. Az első menet körülbelül öt-hat óra; szünet vagy újraindítás után ugyanott folytatja. Ki van kapcsolva, amíg be nem kapcsolod, és te választod meg, mennyit töltsön be.
- **Magától friss marad:** azokat a csomagokat, amelyeket a Steam változáslistája említ, perceken belül újra lekérdezi. Ezenfelül vannak rövid menetek a gyorsítótár-táblázat szabálya szerint, és 30 naponta egy teljes. A frissítés soha nem töröl semmit.
- **A csomagkeresés is használja:** amíg a katalógus be van kapcsolva, a csomagkeresés ennek a listáját használja, és nem tölti be a sajátját.

## 🔎 Keresés minden oszlopban (0.5.9)
Minden táblázatban oszloponként van egy keresőmező: szöveg, `!szó` (nélküle), `>20`, `<5`, `5..10`, `a | b` (vagy).

## Hírek a Discordra, a Telegramra és máshová (2.6.0)

Minden ki van kapcsolva, amíg be nem kapcsolod, és a saját fiókjaidat használod; nincs közbeiktatott közös szolgáltatás. A Discord és a Telegram elolvashatja, ami oda megy. A címek és tokenek titkosítva vannak tárolva, és soha nem jelennek meg a naplóban.

- **Négy új hely a híreknek:** Discord, Telegram, Home Assistant és bármilyen saját webhook (n8n, Node-RED, Slack …). Az elkészült játékok, leállások, ingyenes csomagok, Steam-események, internetkimaradások és a reggeli jelentés oda mennek, telefon nélkül is.
- **Mindenki a saját hozzáférését használja:** nincs közös szolgáltatás közbeiktatva, és minden ki van kapcsolva, amíg be nem kapcsolod. A címek és tokenek titkosítva vannak tárolva, a naplóban pedig kitakarva.
- **Minden helynek saját szabályai vannak:** mely üzenetek, játéknevekkel vagy nélkülük, némán vagy sem. A csendes órák, az összegyűjtés és a napi korlát mindegyikre érvényes. A Home Assistant és a saját címed rendszeres életjelet is kaphat.
- **Próbáld ki, mielőtt megbízol benne:** minden helynek van próbagombja, amely érthetően megmondja, mi a baj. A Telegram-csevegést egyetlen gombnyomásra megtalálja. Ha az egyik szolgáltatás elakad, a többi és a játékok mennek tovább.

### Discord

1. Discordon: jobb kattintás a csatornádra → a csatorna szerkesztése → integrációk → webhookok → új webhook.
2. Másold ki a webhook URL-jét, és illeszd be fent.
3. Küldj egy próbaüzenetet, aztán kapcsold be.

### Telegram

1. Telegramon írd @BotFathernek, hogy /newbot, válassz nevet, és illeszd be fent a tokent.
2. Nyisd meg az új botodat, koppints az indításra, és írj neki bármit.
3. Nyomd meg „A csevegésem megkeresése” gombot, küldj egy próbaüzenetet, aztán kapcsold be.

### Home Assistant

1. A Home Assistantben nyisd meg a profilod → biztonság, hozz létre egy hosszú élettartamú hozzáférési tokent, és illeszd be fent. A „webhook” úthoz nem kell token, csak a webhook-eseményindító azonosítója.
2. Küldj egy próbaüzenetet, aztán kapcsold be.
Eseményként (steam_idle_message) vagy webhookként az automatizmusaid reagálhatnak a fajtára, a címre és a szövegre.

### Saját cím (webhook)

Minden máshoz, ami webhookot fogad, például n8n, Node-RED, Slack, Mattermost vagy egy saját szkript. Az otthoni hálózaton kívül a címnek https-sel kell kezdődnie.

## 🌐 Böngészőbővítmény, amely a Steam oldalain megmutatja, hol tart itt egy játék (2.7.8)

- **Doboz a játék oldalán:** az áruházban, a közösségben és a játékkártyáknál látod az órákat, a célt, a teljesítményeket, és hogy fut-e a játék. Egy kattintás elindítja vagy leállítja. Ha rajta van az ingyenes listádon, a doboz megmondja.
- **Kis jelzések a képeken:** a keresésben, a listákban és a kezdőoldalon a könyvtárad minden játéka viseli az óráit. ▶ = fut, ✓ = elérte a célt.
- **Ár és legalacsonyabb ár (3.2.3):** egy olyan játék áruházi oldalán, amely még nincs meg neked, a doboz mutatja a mai árat, a valaha volt legalacsonyabb árat a napjával, és hogy mekkora a különbség. A legalacsonyabb árnál zöldre vált. Ehhez a saját ingyenes IsThereAnyDeal-kulcsod kell a program árbeállításaiban.
- **Kulcs nélkül:** a doboz a program által látott legalacsonyabb árat mutatja, és azt, mióta figyeli. Nem állítja, hogy ez volt a valaha volt legalacsonyabb.
- **Állítható:** kikapcsolható a programban vagy a bővítményben, megjeleníthető a már meglévő játékoknál is, és megadhatod, a legalacsonyabb árhoz milyen közel váltson zöldre a doboz.
- **Mennyit érnek a dolgok (3.6.4):** a piaci keresésben és a raktáradban minden tárgyon kis jelzés mutatja, mennyit kapnál érte a díjak után, és hány van belőle. Az értékek abból jönnek, amit a program már tud, így egy teljes oldal egyetlen kérdést sem jelent a Steamnek. A „≈” durva értéket jelöl, az egész piac listájából.
- **Az a tárgy, amelynek nyitva van az oldala:** ár, mennyit kapsz a díjak után, hány van belőle, a változás 30 nap és egy év alatt, az elmúlt év sávja és az utolsó 24 óra eladásai.
- **A raktárad:** a raktár oldala mutatja, hány tárgyad van, és mennyit hoznak a díjak után.
- **Kitűzők:** egy kitűző oldalán egy kattintás lekérdezi, mennyibe kerülnek a következő szinthez és a legmagasabb szinthez hiányzó kártyák. A következő gomb a Steam saját vásárlási oldalát nyitja meg ezekkel a kártyákkal.
- **Csak nézelődik:** a bővítmény soha nem vesz, nem ad el és nem erősít meg semmit, azt te teszed meg a Steamen. Minden része kikapcsolható, és te választod meg, melyik összeget mutassák a jelzések, és milyen összegtől jelenjenek meg.
- **Az ikon a böngészőben:** megmutatja, hány játék fut. Kattints rá, és látod őket, egyenként leállíthatod, és elindíthatod vagy leállíthatod a játékidőt.
- **Így jutsz hozzá:** a Beállítások → Böngészőbővítmény → „A bővítmény beállítása” megmutatja a három lépést. Chrome-ban, Edge-ben, Brave-ben, Operában, Vivaldiban és Firefoxban működik. A bővítmény még nincs fent a böngészők áruházaiban, ezért mappából töltöd be; a program frissítése után magától megújul. A Firefox bezáráskor elfelejti.
- **Privát:** csak az ugyanezen a PC-n futó programmal beszél, saját kulccsal. Sem jelszavakat, sem a Steam-bejelentkezésedet nem látja, és teljesítményt sem tud feloldani. Ha szeretnéd, csak nézhet.

## 🔤 Válassz betűtípust: 60 jár hozzá, további 1800-nál is több kérésre (3.6.1)

- **Minden résznek a saját betűje:** a „Megjelenés” → „Betűtípusok” alatt kiválasztod, mivel íródjon a szöveg, a címek, a listák és a kód. Az ablak azonnal megváltozik, és egy kattintás visszahozza a szokásosat.
- **Lista, amely ezrekkel is elbír:** minden név a saját betűtípusával van írva, még mielőtt letöltenéd. Keress és szűrj fajta, származás és írás szerint, és próbáld ki a saját mondatodat bármilyen méretben.
- **Csak azt töltsd le, ami tetszik:** 60 betűcsalád a programmal érkezik. A Google Fonts több mint 1800 ingyenes betűcsaládja egyenként letölthető a „Letöltés” gombbal, mindig ellenőrizve és a licencével együtt.
- **A saját gyűjteményed:** a „Saját mappák” alatt megmutatod a programnak a betűtípusmappáidat. Csak olvassa őket, semmit sem módosít vagy másol bennük.
- **Nincsenek üres dobozok:** amit egy betűtípus nem tud leírni, például arabul, hindiül vagy japánul, azt egy megfelelő másik írja. 19 íráshoz kis Noto-betűtípusok is jönnek, ha a rendszeredben nem lenne.

## 🎲 A betűtípuskocka: néhány percenként, óránként, naponta, hetente vagy havonta más betűtípus (3.6.6)

- **Meglepetés menetrend szerint:** a „Betűtípusok” alatt a „Betűtípus véletlenszerű váltása” lehetőséggel az ablak 20 percenként, 3 naponként vagy havonta egyszer új betűtípust húz, ahogy szeretnéd. Ki van kapcsolva, amíg be nem kapcsolod.
- **A te szabályaid:** válaszd ki, mely betűtípusok vesznek részt (a beépítettek, a kedvencek, az ezen a PC-n lévők vagy mind), milyen fajták, és hogy minden változzon-e, csak a címek, vagy minden rész külön. Egy betűtípus sem jön kétszer, amíg mindegyik sorra nem került.
- **Mindig van visszaút:** a „Vissza a betűtípusomat” az üzenetben, a tálcaikon menüjében vagy a Ctrl+Shift+F azonnal visszahozza a sajátodat. Ezek a gombok mindig a szokásos betűtípussal íródnak, akkor is, ha a kocka hieroglifákat dobott.
- **Nem zavar:** csak olyan betűtípusok vesznek részt, amelyekkel leírható a nyelved, semmi sem töltődik le az internetről, és a váltás vár, amíg gépelsz, görgetsz vagy egy kérdésre válaszolsz. A pörgetés semmit sem vesz észre belőle.
- **Próbáld ki a saját szövegeddel:** a „Betűtípusok” alatt a próbaszöveged a lista minden sorában megjelenhet („A listában is”), kész mintákkal a betűkhöz és az összetéveszthető jelekhez, mint a 0 és az O. A legjobbakat jelöld meg csillaggal.
- **Saját oldalak:** a beállítások végén most a „Betűtípusok” és alatta a „Nyelvek” áll. A nyelveket ott helyben töltheted le és távolíthatod el, másik ablak nélkül, a nyelvjárások pedig saját listát kapnak.
