# Játékidő ⏱

## A játékidő építőkockákból áll össze, saját oldalon (3.1.7)

A terv blokkokból áll, amelyek egymás után futnak. Minden blokk megmondja, mely játékok, meddig és milyen sorrendben.

- **Mely játékok?** Minden játék / Fizetős játékok / Ingyenes játékok
- **Meddig?** Rögzített: amíg minden játékban ennyi óra nem lesz / Véletlen: minden játéknak saját órák, ettől eddig / Minden játék ennyi óra, bármennyi is van már benne / Amíg elég alacsony nem lesz az óránkénti ár / Ár óránként, az ár nélküli játékok rögzítve / Ameddig a játék befejezése tart / Csak néhány perc, hogy egyik se maradjon „soha nem játszott” / Amíg le nem állítom
- **És aztán?** Következő blokk csak akkor, ha mind befejeződött / A következő blokk azonnal használja a szabad helyeket

- **Építőkockák hosszú beállításlista helyett:** hogy mi fusson, meddig és milyen sorrendben, azt most magán a Játékidő oldalon adhatod meg. Egy terv egymás után futó kockákból áll, például: előbb a fizetős játékok 36–384 óráig, aztán minden ingyenes játék 10 óráig. Több tervet is tarthatsz, és válthatsz közöttük.
- **Véletlen órák, amelyek valódinak látszanak:** minden játék saját célt kap két általad választott szám között, 1 perctől 1 millió óráig. Egy kis neurális háló sorsolja ki, amely valódi játékidőkből tanult: a legtöbb játék az alsó határ közelében marad, néhányból kedvenc lesz. 4623 játék szokásos játékidejét is ismeri. Minden a programon belül van, semmit sem kérdez az interneten.
- **Új sorrend:** a legtöbb előrehaladás elöl, a cél százalékában számolva.
- **A beállításaid maguktól átköltöznek:** az első indítás olyan tervvé alakítja őket, amely ugyanazt teszi, mint addig. A régi fájl mellette marad `config.before-plans.json` néven. Minden Steam-fióknak saját kockája van.
- **Android és iPhone:** ugyanezek az építőkockák az alkalmazás Játékidő oldaláról nyílnak meg.

## Egyes játékok elrejtése minden listából (3.2.2)

- **Szem elől el:** kattints jobb gombbal egy játékra, és válaszd ezt: „Játék elrejtése”. Eltűnik a listákból, és néhány másodpercig egyetlen kattintás visszahozza. A lista alatti sor megmondja, hány játék van elrejtve, és megnyit egy oldalt, ahol egyszerre sokat rejthetsz el vagy hozhatsz vissza.
- **Fut tovább:** egy elrejtett játék továbbra is pörög, és továbbra is beleszámít az összegekbe. Ebben különbözik a kizárási listától, amely leállítja a játékot, de továbbra is megmutatja.
- **Te döntesz:** csak bizonyos helyeken rejtse el (játékidő és teljesítmények; statisztika, jelentések és eszközök; játékállások, képernyőképek és Műhely; telefon, hang és MI), mutassa meg futás közben, hagyja teljesen békén az elrejtett játékokat, vagy vegye ki őket az összegekből. Minden Steam-fióknak saját rejtett játékai vannak.
- **Android és iPhone:** koppints egy játékra, aztán erre: „Játék elrejtése”. A *Listák* oldal mutatja, hány van elrejtve, és visszahoz egyet vagy az összeset.

## Így működik

A program minden játékhoz egy kis láthatatlan segédfolyamatot indít. A segéd a Steam saját könyvtárán át azt mondja a Steamnek: „én vagyok az 12345-ös játék”, a Steam pedig *futónak* mutatja a játékot, és számolja a játékidőt. A valódi játék soha nem indul el, semmi sem töltődik le, a játéknak még telepítve sem kell lennie.

Mint egy kabát a kávéházi széken: a hely foglaltnak számít, pedig senki sem eszik ott.

## Mely játékok futnak?

A sorban az egész könyvtárad benne van (vásárolt játékok, ingyenes licencek, telepített alkalmazások/eszközök és a kézzel hozzáadott AppID-k), **kivéve**:

- azok a játékok, amelyek már elérték a **célzott játékidőt**,
- a **kizárási listán** lévő játékok (alapból csalásvédelmes/többjátékos),
- a még **visszatéríthető** játékok (visszatérítésvédelem, lásd lent),
- a jobb kattintással kihagyott játékok.

- **Lapok a játékidő listája fölött:** *Összes*, *Nyitott*, *Kész* és *Kihagyva*, mindegyik a játékai számával, ahogy a teljesítményeknél és a Free Packagesnél is.
- **Mindig élőben:** a célját elérő játék magától átkerül a *Nyitott* lapról a *Kész* lapra. A választott sorrend marad, és a Játékidő és a Teljesítmények külön-külön megjegyzi a saját lapját.

## Cél és korlátok

| Beállítás | Jelentés |
|---|---|
| Célzott játékidő (`skip_above_hours`) | minden játék addig fut, amíg ennyi órája nem lesz (plusz ~6 perc ráadás), aztán leáll. `0` = nincs cél |
| Óra játékonként (`hours_per_game`) | egy menet felső határa, `0` = nincs korlát |
| Játékok egyszerre (`max_parallel`) | 1–32, alapból 30 |
| Sorrend (`playtime_order`) | előbb a legkevesebb hátralévő óra (alapérték), a legtöbb hátralévő, név A–Z / Z–A, véletlen |
| Cél módja (`target_mode`) | `hours` = egy rögzített cél, `price` = játékonként addig, amíg az **óránkénti ára** el nem ér egy célt (0.8.3 óta) |

**Ár óránként (0.8.3):** egy 0,49 €-s játék addig fut, amíg 0,49 € ÷ óra 0,00 €-ra nem kerekedik → 98 óra. Egy felső korlát (`price_max_hours`) megakadályozza, hogy drága játékokhoz több ezer óra kelljen. Árforrások: a szokásos Steam-ár, a mostani ár, a valaha volt legalacsonyabb ár (IsThereAnyDeal, saját ingyenes kulcs) vagy a saját áraid (jobb kattintás › saját ár megadása, vagy CSV-importálás).

**Kombinált (1.0.8):** a `target_mode` = `combo` az árral rendelkező játékokat az óránkénti ár céljáig pörgeti, minden ár nélkülit (ingyenes játékok, alkalmazások, eszközök) pedig a rögzített célzott játékidőig. 0 célzott játékidőnél csak az árral rendelkező játékok futnak.

**Addig pörget, ameddig az emberek végigjátszák a játékot (1.6.4, `target_mode` = `beat`):** minden játék addig fut, amíg össze nem jön az az idő, amennyi alatt az emberek végigjátszák: történet, történet extrákkal vagy 100%. Százalékkal, plusz órákkal, alsó és felső korláttal állítható. Az idők az IGDB-ről, a Twitch játékadatbázisából jönnek a saját ingyenes kulcsoddal, vagy tőled: jobb kattintás a játékra, vagy CSV-fájl importálása. A saját időid mindig elsőbbséget élveznek. A HowLongToBeat nem engedi, hogy programok kiolvassák az időit, ezért a jobb kattintásos menü csak a keresőjét nyitja meg a böngészőben.

**Módosítás menet közben (1.0.8):** mind a négy célfajta (rögzített játékidő, végtelen, ha mindkét érték 0, óránkénti ár, kombinált) váltható, miközben a játékidő fut; a program előbb rákérdez, aztán csak azokat a futó játékokat indítja újra, amelyek hátralévő ideje változik.

## Közös helyek (játékidő + teljesítmények) (1.6.6)

A játékidő minden helyet kitölt. Ha új teljesítményekkel rendelkező játékok várnak, annyi játékidős játék szünetel, amennyi kell, a teljesítmények feloldódnak, és a hely visszakerül. Mindkét módnak futnia kell.

- **Alapból ki van kapcsolva, minden állítható:** a helyek száma, melyik játék adjon helyet (alapból a céljától legtávolabbi), hány várakozó játéktól, védelem a majdnem kész játékoknak, milyen gyorsan kerüljön vissza a hely, és külön korlát a lassú feloldásokhoz. Több teljesítményjáték egyszerre annyi helyet kölcsönöz. A szüneteltetett játékok folytatják elsőként (`slot_share*` a `config.json` fájlban).
- Ha maga a várakozó játék is pörög, a saját helyét használja.
- Mind a 32 hely foglalt: egy játék, amelyet te indítasz, nem gyűjt játékidőt. Vedd lejjebb a számot, vagy kapcsold be a szünetet arra az időre, amíg játszol.

### A Teljesítményeknek a megfelelő játék ad helyet (2.2.7)

- **A majdnem kész játék már nem vár:** amíg a Játékidő helyeket ad kölcsön a Teljesítményeknek, most mindig a céljától legtávolabbi játék szünetel. Újraindítás, például frissítés után egy pár percre lévő játék várhatott, miközben egy sok órás tovább futott. Most a kettő helyet cserél, és amint felszabadul egy hely, elsőként a szüneteltetett játék folytatja. A kézzel indított játékok megtartják a helyüket.
- **Mindenkinél ez az alapbeállítás:** a helyet adó játéknál *A céljától legtávolabb álló* az alapbeállítás, új telepítéseknél is. Ha a beállításokban másik játékot vagy más sorrendet választottál, az marad, ahogy van, és semmi sem cserélődik.

## Lejátszási listák és csak a fizetős játékok (2.0.8)

Egy lejátszási listán legfeljebb 32 kedvenc fér el. Egyetlen gomb elindítja őket, és addig futnak, amíg le nem állítod. A Steam egyszerre 32-nél több játékot nem számol.

- **Lejátszási listák:** tegyél akár 32 kedvenc játékot egy elnevezett listába, nyomj meg egy gombot, és addig futnak, amíg le nem állítod őket. Annyi listád lehet, amennyit szeretnél; jobb kattintással egy játék bármelyikhez hozzáadható.
- **Csak a fizetős játékok:** a Játékidő ekkor csak azokat a játékokat veszi elő, amelyeknek van ára, a Steamen vagy általad megadva. Az ingyenes játékok, az ár nélküliek és a családtól kölcsönzöttek kimaradnak.
- **Te döntesz:** egy lista a leállításig futás helyett játékonként adott óraszámig is mehet. A sorrend, az egyszerre futó játékok száma és a kizárási lista listánként állítható. Futó játékok közben is válthatsz.
- **Mi fusson:** *Teljes könyvtár* / *Csak a fizetős játékok* / *Lejátszási listák* → *Lejátszási listák szerkesztése …* → *Ennek az indítása most*
- **Meddig:**
  - amíg le nem állítod
  - amíg minden játéknak X órája nem lesz
  - X óra játékonként, aztán leáll
  - a beállításokban lévő cél
- **A kizárási lista játékait is futtassa:** Vigyázz: azon a listán csalás elleni védelemmel ellátott online játékok vannak, például a Counter-Strike 2. Kimaradnak, hacsak te nem akarod másképp.

## Az ingyenes és a fizetős játékok egymás után pörögnek, és te választod az első listát (3.0.3)

- **Két táblázat egymás fölött:** a „Mi fusson” alatt most ott van az „Előbb az ingyenes, aztán a fizetős játékok” és az „Előbb a fizetős, aztán az ingyenes játékok”. Mindkét fajtának saját táblázata van, soha nem keverednek. Az alsó csak akkor indul, ha a felső végzett. Az általad választott sorrend, például a célhoz legközelebbiek elöl, mindkét táblázaton belül érvényes.
- **Csak az egyik fajta:** a „Csak az ingyenes játékok” új, a „Csak a fizetős játékok” mellett.
- **Minden játék néhány percre:** egyetlen játék sem marad „soha nem játszott”. Mindegyik addig fut, amíg 5 perce nincs, aztán indul a következő. A perceket magad állíthatod be (1–600) itt: Beállítások → Játékidő, és csak az ingyenes vagy csak a fizetős játékokkal is megy, vagy egyik fajta a másik után.
- **Rögtön az a lista, amelyiket szeretnéd:** a Beállítások → Általános → „Egy nézet első listája” dönti el, melyik lap van kiválasztva, amikor a Játékidőre, a Teljesítményekre vagy a Free Packagesre váltasz. Alapból „Mind”, de ha a „Nyitott” lehetőséget választod, soha többé nem kell átkattintanod. Minden nézet lehet más, és a telefonos alkalmazás követi.
- **Saját szabályok:** megválaszthatod, hová tartozzanak az ár nélküli és a családtól kölcsönzött játékok, és hogy az alsó táblázat használhatja-e a felső üresen hagyott helyeit. A táblázatok közötti vonal húzható.

## Mivel játsszak ma? (2.8.0)

A kocka a saját könyvtáradból választ valamit, hogy egyszer játssz is, ne csak pörgess. Te döntöd el, mi jöhet ki.

- **A kocka dönt:** a Játékidő oldal új gombja véletlenül egy–hat játékot sorsol ki, és mutatja a képet, a saját óráidat, a végigjátszási időt és az értékeléseket. Onnan játszhatsz vagy telepíthetsz, megnyithatod az áruházi oldalt, pörgetheted a játékot, vagy lejátszási listára teheted. A „Soha többé” végleg kihagy egy játékot.
- **Csak az igazi játék számít:** azt az időt, amíg ez a program pörgetett, levonja. Így egy játék 100 pörgetett órával, amelyet soha nem is láttál, továbbra is „soha nem igazán játszott”.
- **Te cinkeled a kockát:** új, megkezdett vagy elfeledett játékok, külön vagy együtt, műfaj, végigjátszási idő, értékelések, telepítve vagy sem. A „Speciális” alatt van, mi jöjjön gyakrabban, meddig ne ismétlődjön egy javaslat, és a gyűjtemények szabályaihoz hasonló saját feltételek.
- **Jó tudni:** a végigjátszási időkhöz saját ingyenes IGDB-kulcs kell. A hiányos adatú játékok csak kérésre vesznek részt. Csak az a pörgetés vonható le, amelyet ez a program feljegyzett, más eszközöké nem.

## Önmegsemmisítő mód (2.6.6)

- **Az egész könyvtár egyszerre, igaziból:** *Játékidő → Mi fusson → Önmegsemmisítő mód*, vagy a piros gomb a telefonos alkalmazás első oldalán. Egy tűzpiros figyelmeztetés megmutatja, nálad hány játékról van szó, és az „Indítás” legalább 120 másodpercig zárva marad, a PC-n és a telefonon is. Az időt maga a PC méri.
- **Napló, amely túléli az összeomlást:** minden sor egyenesen a lemezre megy: minden elinduló játék, meg a memória, a processzor és a leírók másodpercenként. Összeomlás után az alkalmazás megmutatja, meddig bírta a PC-d, hány játék futott, és melyik volt az utolsó.
- **A védőháló:** indítás előtt az alkalmazás lemásolja a beállításokat, a listákat és az adatbázisokat. A „Minden leállítása” mindig működik, a telefonról is. A mód összeomlás, újraindítás vagy frissítés után soha nem indul el és nem folytatódik magától, és nem old fel teljesítményeket.
- Ez nem szimuláció. A játékidőd talán megmarad, de a PC lefagyhat, vagy kék képernyővel összeomolhat. Ments el mindent, és zárj be minden más programot, MIELŐTT elindítod. Azt tudjuk, hogy a Steam 32 játékot számol egyszerre. Hogy többet is számol-e, az nem bizonyított. A kizárt, a kölcsönzött és a még visszatéríthető játékok kimaradnak.

### Önmegsemmisítő mód: telepített játékok igaziból, és telefonról nem indítható (3.0.2)

- **Most már igaziból is:** „Az önmegsemmisítés fajtája” alatt választhatod ki, mi induljon: „A teljes könyvtár pörög” (mint eddig), „Az összes telepített játék valódiban” vagy „Mindkettő: a telepítettek valódiban, a többi pörög”. A valódi játékok ablakkal, grafikával és hanggal nyílnak meg. A leállítás bezárja őket, szükség esetén erővel: az el nem mentett előrehaladás odavész.
- **Telefonról nem indítható, még rendszergazda telefonról sem:** így érkezik. A piros figyelmeztetés helyett a telefon zöld oldalt mutat: „Hú, ezt megúsztad! Ezt a módot nem indíthatod el távolról. A PC-d tovább él.” Engedélyezni csak a PC-n lehet, itt: „Telefonok elindíthatják ezt a módot”. A leállítás mindig működik.
- **Ha engedélyezed, mindkettő figyelmeztet:** a piros figyelmeztetés a telefonon ugyanaz maradt. A PC is megmutatja, a telefon nevével, a visszaszámlálóval és egy „Hatástalanítás” gombbal.
- A „valódiban” azt jelenti: a Steam úgy indítja el a játékot, mintha a Játék gombra kattintottál volna. A programok, az eszközök és a még frissítésre váró játékok kimaradnak, ahogy minden, amit a védelmek távol tartanak. A más indítón keresztül futó játékokat lehet, hogy neked kell bezárnod.

## Te magad indítod el a 33. játékot (1.9.9)

- **Te magad indítod el a 33. játékot:** a Steam legfeljebb 32 játékot számol egyszerre. Ha a pörgetés mindet használja, és elindítasz még egyet, most szól a Windows értesítése, a telefonos alkalmazás és a napló, mert lehet, hogy a saját játékod nem kap játékidőt.
- **Helyadás (nem kötelező):** ha szeretnéd, a céljától legtávolabbi pörgő játék félreáll. Megtartja az óráit, és folytatja, amint bezárod a játékodat. Hogy melyik játék menjen, hány játéktól, milyen gyorsan, és milyen gyakran szóljon: mind állítható.
- A Steam egyszerre legfeljebb 32 játékot számol, így a saját játékod esetleg nem kap játékidőt. A Windows visszatarthat üzeneteket, amíg egy teljes képernyős játék fut; ilyenkor az értesítési központban találod őket.
- A „Szünet, amíg én magam játszom” be van kapcsolva: akkor úgyis minden pörgő játék szünetel.

### Marad a 32 játék, ha te magad indítasz egyet (2.1.7)

- **Helyet ad magától:** ha akkor indítasz játékot, amikor mind a 32 hely foglalt, a céljától legtávolabbi pörgő játék most magától félreáll, többnyire néhány másodpercen belül. A játékod és a pörgő játékok együtt újra 32-t adnak ki, és a lista ezt mutatja. Ha bezárod a játékodat, a pörgő játék az óráival folytatja. Ha az „amíg én játszom, szüneteljen” beállítás be van kapcsolva, minden pörgő játék szünetel, mint eddig.
- **A beállításaid veled költöznek:** eddig a program csak szólt, hacsak nem módosítottad. Az első indításkor minden telepítés egyszer átáll a helyadásra. Ha jobban szereted, hogy csak üzenjen, válaszd a beállításokban ezt: *Csak szóljon*; ez a választás utána megmarad.
- **Frissítés után sincs 33:** a frissítés miatti újraindításkor a Játékidő egy még futó teljesítményjáték helyét másik játéknak adta, így egy ideig 33 futott. A frissítésen átívelő játékok most megtartják a helyüket.

## Játékok a Steam-családból (1.6.9)

- **Lásd, kié a játék:** a Steam-családod által kölcsönadott játékok most a tulajdonosukkal együtt megjelennek a könyvtárban. Egy táblázat mutatja, ki mennyit birtokol, oszt meg és kölcsönöz, és hogy mely játékaiddal nem játszhat a család, és miért.
- **A kölcsönzött játékok pörgetése alapból ki van kapcsolva:** egy futó kölcsönzött játék lefoglal egy példányt a családban. Bekapcsolva a program békén hagyja azokat a játékokat, amelyekkel mások az elmúlt 14 napban játszottak, hacsak nincs szabad példány. A napok, a példányok, az egyszerre futó játékok és a kihagyandó tagok állíthatók, a teljesítményeknek pedig külön kapcsolójuk van (`family_*` a `config.json` fájlban).
- **Megváltozott viselkedés:** a telepített kölcsönzött játékok eddig észrevétlenül együtt futottak a többivel. Most megvárják, amíg engedélyezed. Egyetlen játék kézi indítása mindig működik.
- **Csak olvas:** a program senkit sem hív meg, senkit sem távolít el, és semmit sem hagy jóvá. Kell hozzá a Steam-bejelentkezés, és a Steam nem árulja el, ki játszik éppen. Eddig csak utánzott válaszokkal próbáltuk ki, igazi családdal nem.
- A teljesítmények és a játékidő a te fiókodnak számítanak, nem a tulajdonosénak. Az anti-cheatet használó többjátékos játékokat hagyd békén: a csalásért járó kitiltás a tulajdonost is éri.
- A példányok számítanak: ha a családnak több van, mint ahányan nemrég játszottak vele, akkor egy szabad, és a játék futhat.

## Futás közben

- A lista minden játéknál mutatja a *mostani óra / cél* értékét, a hátralévő időt és az állapotot (fut, vár, kész).
- Az **automatikus frissítés** (alapból 3 percenként) újratölti a könyvtárat, így a frissen begyűjtött játékok maguktól beállnak a sorba.
- **Készenlét:** ha minden kész, a futó mód új játékokra vár ahelyett, hogy véget érne (`watch_for_new_games`).
- **Szünet, amíg te játszol** (0.7.2): ha te magad indítasz el egy valódi játékot, a pörgetés szünetel, utána pedig folytatódik.
- **Játék másik eszközön** (1.5.2): a pörgetés szünetel, ha egy játék a Steam Deckeden, laptopodon vagy másik PC-den fut, és két perccel a bezárása után folytatódik. A program által pörgetett játékok soha nem számítanak, pedig a Steam ezeket is játszottnak mutatja.A pörgetés szünetel, ha a Steam Deckeden, laptopodon vagy második PC-den játék fut, és két perccel a bezárása után folytatódik. Azok a játékok, amelyeket maga a program pörget, soha nem számítanak, pedig a Steam ezeket is játszottnak mutatja.
- **Jobb kattintás** egy játékra: csak ennek az indítása, kihagyás, áruházi oldal megnyitása, AppID másolása, saját ár megadása.

## Botlódrót: a játékidő figyelése (1.9.4)

- **Magától észreveszi:** az alkalmazás 10 percenként megkérdezi a Steamtől a saját óráit. Szól, ha két órán át semmi sem adódik hozzá, pedig futnak játékok, ha egyes játékok kimaradnak, vagy ha az alkalmazás és a Steam több mint 3 órával eltér egymástól. Az üzenet a naplóba, a PC-re és a telefonra megy, és utána jön a megnyugtatás is.
- **Alig van vaklárma:** a Steam gyakran késve jelent. Ezért csak a valódi futási idő számít, egy riasztáshoz több egymást követő ellenőrzés kell, a szünet, az alvó PC vagy a Steam elmaradt válaszai elölről kezdik a várakozást, és az alkalmazás megtanulja, mennyit szokott késni a Steam.
- **Te döntesz:** minden határ a beállításokban van, a „Botlódrót” alatt. Steam webes API-kulcs kell hozzá; a családtól kölcsönzött játékok nem ellenőrizhetők.

### Botlódrót: mennyi hiányzik, miért, és hogyan javítható (2.8.6)

- **Nincs többé „valami nincs rendben”:** a botlódrót megnevez minden érintett játékot, az alkalmazásban lévő órákkal, a Steamen lévő órákkal, a kettő eltérésével és azzal az időponttal, amióta a Steam nem számol. Alatta a valószínű ok áll, például egy internetkimaradás az időpontjaival, a PC-n és a telefonon.
- **Javítás egy koppintással:** „A játék újraindítása” leállítja a játékot, újra elindítja, és pótolja a hiányzó időt. A „Javítsa meg magától” beállítással az alkalmazás ezt egyedül végzi el, játékonként legfeljebb kétszer; utána megmondja, mi segít még. Mindkettő kikapcsolható, és az oldal mutatja, mit javított, és újra számol-e a Steam.
- **Korábbi riasztás:** az alkalmazás frissítése már nem kezdi elölről a várakozást. Egy már véget ért játéknál 30 hiányzó perc is elég a riasztáshoz három óra helyett. Mindkét határ megtalálható a beállításokban.

## Internetkimaradás: tovább fut, utána összevet (2.5.1)

- **Megőrzi a nyugalmát:** ha kiesik az internet, az alkalmazás észreveszi, ahelyett hogy panaszkodna. A játékok és a teljesítmények futnak tovább, csak a Free Packages vár. Percenként egyszer (állítható, 1–60) megnézi, visszatért-e az internet.
- **Ellenőrző lista utána:** amint a PC újra a hálózaton van, az alkalmazás összeveti a Steammel, megérkezett-e a játékidő és a teljesítmények, és pótolja, ami hiányzik. Mér, ahelyett hogy ígérgetne: a Valve leírja, hogy a teljesítmények később is átmennek, a játékidőről viszont semmit sem mond.
- **Tábla a telefonon:** amikor legközelebb megnyitod a telefonos alkalmazást, egyszer egy tábla takarja el: mennyi ideig volt távol a PC, mi futott tovább, és mi érkezett meg. Egy üzenet szól, ha a PC visszatért, és hogyan végződött az összevetés.
- **Megszűnt a vaklárma:** kimaradás közben az alkalmazás a saját próbakapcsolatát egy általad indított játéknak nézte („Spacewar”), és percenként újraindított egy másik játékot.

### Internetkimaradások kipipálása, későbbi visszakeresése és az összes IP-cím (2.8.5)

- **Kipipálva, tehát eltűnt:** a kimaradásról szóló üzeneten van egy „Megjelölés olvasottként” gomb. Utána eltűnik az áttekintésből, a PC-n és minden telefonon. Korábban egy egész napig ott maradt.
- **A kimaradások előzményei:** a PC feljegyzi, mikor nem volt internet, mennyi ideig, és hogy utána minden megérkezett-e a Steamhez. A PC és a telefon az „Internet és IP-címek” alatt mutatja, a számukkal, az összes idővel és a leghosszabbal. Hogy meddig őrizze meg, számítsanak-e a rövid kimaradások, és egyáltalán feljegyezze-e, azt te döntöd el (*Beállítások → Gyorsítótár*).
- **Melyik eszköznek mi az IP-címe:** ugyanez az oldal felsorolja a PC és a telefonjaid címeit: otthoni hálózat, mobilhálózat, VPN, és az a cím, amelyet az internet lát, az országával együtt. Egy koppintás másolja. Az internetes cím a Cloudflare-től jön; ez kikapcsolható.

## Védelem

- **Visszatérítésvédelem** (0.6.3): a 14 napnál nem régebben vásárolt **és** 2 óránál kevesebbet játszott játékokhoz nem nyúl, így a pörgetés soha nem kerül a visszatérítési jogodba.
- **Kizárási lista:** csalásvédelmes játékok soha nem indulnak el.
- A Steam fiókonként egyszerre 32 játékot enged; a program soha nem megy ezen túl.

## PC alvása (2.7.9)

A PC nem alszik el magától, amíg valami fut. Ha minden befejeződött, kérésre alvó állapotba mehet.

- **Nincs több elbóbiskolás:** amíg játékidő, teljesítmények, ingyenes csomagok vagy játékkártyák futnak, a PC nem alszik el magától. A képernyő ettől még kikapcsolhat, és abban a pillanatban, amikor a munka véget ér, a PC a szokásos módon alhat. Akkumulátorról ez ki van kapcsolva.
- **Az eladás is számít (3.2.8):** amíg a raktárad a piacra kerül, a PC nem alszik el, és nem is kapcsol ki.
- **Aztán villanyoltás, kérésre:** ha minden kész, a PC alvó állapotba mehet, hibernálhat vagy leállhat. Alapból ki van kapcsolva (*Beállítások → PC alvása*), és egy alkalom után újra kikapcsolja magát, hacsak nem szeretnéd minden alkalommal.
- **Semmi sem vész el:** előbb 10 percig senki nem érhet az egérhez és a billentyűzethez, aztán egy mindent eltakaró ablak számol vissza 2 percről: mégse, később vagy most. Egyetlen programot sem zár be erővel; ha valami nincs elmentve, a Windows rákérdez, és a PC bekapcsolva marad.
- **Figyelmes:** vár, amíg játszol, amíg egy másik program ébren tartja a PC-t (film, letöltés), és ha szeretnéd, bizonyos órákban is. Az általad leállított futások nem számítanak késznek. A „Minden leállítása” a telefonon ezt is megszakítja.
- **Jó tudni:** ha lecsukod a fedelet, vagy te választod az alvást, az mindig működik. Linuxon a leállítás csak GNOME és KDE alatt megy, mert a többi asztali környezet nem kérdezi meg előbb a nyitott programokat; a macOS-nek nincs hibernálása.

## Láthatatlan a barátoknak (3.2.9)

- Amíg a játékok pörögnek, a Steam offline-nak mutat a barátaidnak. Utána visszajön a régi állapotod. A profilodon semmi sem változik: az órák és a legutóbb játszott játékok ott láthatók maradnak, az adatvédelmi beállításaid szerint.
- **Elrejtve, mielőtt az első játék elindul:** előbb az állapotod változik meg, a játékok utána jönnek. Az utolsó játék után visszajön a régi állapotod, akkor is, ha a program közben összeomlott vagy bezárták.
- **Ki van kapcsolva, amíg be nem kapcsolod:** *Beállítások → Láthatatlan a barátoknak*. Megválaszthatod, hogy láthatatlan vagy offline legyél, mi legyen az állapot utána, mely módoknál és mely órák között. Amelyik állapotot magad állítod át, az marad.
- A „Mint előtte” csak akkor működik, ha a Steam elárulja a programnak az állapotodat. Ha nem, semmi sem lesz elrejtve, és a napló ezt jelzi. Egy rögzített állapot mindig működik.
- **Androidon és iPhone-on is:** a játékidő és a teljesítmények oldala mutatja, hogy rejtve vagy-e, a „Megmutatás most” vagy az „Elrejtés újra” pedig erre a futásra átállítja. Az összes beállítás a telefonon is megvan.
- Különben az első játék legfeljebb 12 másodpercet vár, és akkor is elindul, ha a Steam nem működik együtt. (*A játékok csak akkor induljanak, ha már rejtve vagyok*)

## Kifizetett árak (3.3.0)

- Beolvassa a saját vásárlási előzményeidet a Steamről, hogy az óránkénti ár azzal számoljon, amit tényleg kifizettél. Webes bejelentkezés kell hozzá (sessionid és steamLoginSecure). A program csak olvas: soha nem vesz és nem küld vissza semmit, és a lista ezen a PC-n marad.
- **Az óránkénti ár végre a te pénzeddel számol:** válaszd árforrásnak ezt: „Amit tényleg kifizettem (vásárlási előzmények)”, és a cél meg a statisztikák a teljes ár helyett azzal számolnak, amit az akcióban fizettél. Ha a program nem ismer fel egy nevet, egyszer megmondod neki, melyik játék az.
- A Steam csak a kosár végösszegét mutatja. A program elosztja, és az ilyen árakat becslésként jelöli (≈).
- **A visszatérítés szem előtt:** a Steam 14 napon belül és 2 óránál kevesebb játékidővel visszavesz egy játékot. A lista mutatja az utolsó napot, a program pedig szól, mielőtt lejár, vagy ha egy ilyen játék sokkal olcsóbb lett. Te döntesz, és a Steamben te kattintasz.
- **Androidon és iPhone-on is:** a könyvtárban a „Kifizetett árak” oldal mutatja az összegeket, a vásárlásokat és a határidőket, kereséssel és szűrőkkel. Csak a rendszergazda telefonok látják, hacsak a PC-n mást nem választasz, és a telefon semmit sem őriz meg.

## Mennyi áramba kerül a pörgetés (3.0.9)

- **Egyszerű összeg megérzés helyett:** a PC statisztikai oldala és a telefon *Játékidő* oldala mutatja, mennyibe kerül a pörgetés ma, 7 nap alatt, ebben a hónapban, ebben az évben és összesen. A már feljegyzett órák is számítanak. Sok játék egyszerre is csak egy PC, ezért a fogyasztása csak egyszer számít.
- **Becslés, és annak is van jelölve:** a program nem tudja megmérni a fogyasztást. Jellemző értékekkel indul (60 W, 0,373 € per kWh), és ezt meg is mondja, amíg be nem írod a sajátjaidat. Ha módosítasz egy értéket, a múltat is újraszámolja.
- **Ha a PC amúgy is be van kapcsolva:** akkor csak a pörgetés néhány plusz wattja számít, mindig, vagy a választott órákban és napokon. Külön ár adható meg az éjszakai áramra, és 30 pénznem közül választhatsz.

## Egyetlen gomb mindent leállít (1.9.7)

- **Minden leállítása:** egy kattintással véget vet minden futó munkának: játékok, teljesítmények, Free Packages, játékkártyák, keresések és letöltések. A program nyitva marad, az automatikus indítások pedig pihennek, amíg te magad el nem indítasz valamit.
- **Minden leállítása és kilépés:** mindent tisztán befejez, ment, aztán végleg bezárja a programot, mindennel együtt, ami a háttérben van. Az X-szel ellentétben soha nem csak az óra mellé költözik.
- **Te döntesz:** mi álljon le, kérdezzen-e előbb, meddig pihenjenek az automatikus indítások, és mennyi idejük legyen a játékoknak bezárulni. Mindkét gomb az óra melletti ikon menüjében is megvan.

## 🏆 Ranglistavadász (1.9.5)

- **Összes játékidő élő visszaszámlálással:** a statisztikai oldal internet nélkül összeadja az egész könyvtárad óráit, és másodpercre pontosan visszaszámol a következő célig: 10 000, 20 000, 50 000 … vagy 2000 óránként egy, ahogy szeretnéd. A visszaszámlálás csak addig halad, amíg játékok futnak.
- **A valódi tempód:** a program megméri, hány óra jön össze naponta tényleg, ahelyett hogy éjjel-nappal 32 játékkal számolna. Ha a játékidőcélod a következő cél előtt teljesül, azt megmondja. Rang is jár hozzá, az „Újonc”-tól „Az órák urá”-ig.
- **A helyezésed a Steam Ladderen (2.1.2):** saját Steam Ladder-kulccsal a világ-, régió- és országos helyezésedet is látod, és hogy kit előzöl meg legközelebb, és mikor. Kulcs nélkül minden más ugyanúgy működik. A kulcs a steamladder.com-fiókodból jön, titkosítva tárolódik, és sehová máshová nem megy. Magától a program 10 percenként kérdez (állítható, 3.0.0), gyakrabban csak a gombbal, és a számok mellett hivatkozik a steamladder.com oldalra.
- **Ranglistavadász: minden következő helyezés, messze a 100. hely alatt is (2.9.2):** Minden nap haladás: az alkalmazás minden ránézésnél megjegyzi a helyezésedet a Steam Ladderen. Az ország, a régió és a világ mellett látod, hány helyet javítottál az előző nap óta (vagy egy hét, egy hónap, a legelső ránézés óta). A következő helyezések: egy táblázat mutatja a közvetlenül fölötted lévő helyezéseket, hány óra kell hozzájuk, és nagyjából mikor éred el őket. A lépésköz, a sorok száma és az összevetés beállítható, akár minden egyes helyezésre lebontva. Számok nevek helyett: a Steam Ladder csak a legjobb 100 nevét árulja el az alkalmazásnak. Az alattuk lévő helyezések óráit eleinte becsüli, és körülbelül egy nap után a valódi emelkedésedet követi. Hogy a helyezésed tényleg mozogjon, az alkalmazás ránézés előtt megkéri a Steam Laddert, hogy olvassa be újra a profilodat, legfeljebb 4 óránként; ez kikapcsolható.
- **Kis ünneplés, ha az összes játékidőd eléri a célt, a PC-n és a telefonon (3.0.7):** 20 000 óra csak egyszer van az életben: ha az összes játékidőd elér egy célt, a PC és a telefonos alkalmazás szól. Minden célt pontosan egyszer ünnepel, újraindítás után is. Ha legfeljebb 7 nappal e frissítés előtt érted el, az ünneplést bepótolja. Nem áll az utadba: egy kis üzenet „Kép megjelenítése” gombbal, semmi több. Vár, amíg te magad játszol, éjszaka pedig reggelig. Kép, amelyet megoszthatsz: az óráid, a megszakítás nélküli napok, a dátum és a játékok száma, fekvő, négyzetes vagy álló formában. A PC-n elmented vagy másolod, a telefonon megosztod. Addig az eszközödön marad. Az összes elért cél az Elért célok alatt van. A te céljaid: a 20 000 óra csak a kezdet. Itt: Beállítások → Ranglistavadász → Ünneplés egy célnál annyit írhatsz be, amennyit szeretnél, névvel is, vagy a visszaszámlálás céljait ünnepelheted. A konfetti, a csendes órák, a színek és a kép tartalma is beállítható.
- **A Steam Ladder újbóli lekérdezése egy koppintással, a telefonon és a PC-n (3.0.0):** Gomb közvetlenül a számoknál: „A Steam Ladder megkérdezése újra” a telefonon az Összes óra alatt, a PC ablakában a helyezéseid alatt van. A telefon átadja a PC-nek, a kulcs ott marad. Ország, régió és világ egyszerre: a PC 10 percenként mindhármat betölti. A következő helyezéseknél új kérdés nélkül válthatsz közöttük. Új órák rögzített időpontokban: 0, 4, 8, 12, 16 és 20 órakor az alkalmazás megkéri a Steam Laddert, hogy olvassa be újra a profilodat. Ha nemet mond, az alkalmazás percenként újra próbálja. Az első alkalom megvárja a következő ilyen időpontot. Mindkét időköz beállítható. A korlát szem előtt: legalul látod, hányat használt fel ez az alkalmazás az óránkénti 1000 kérésből, és mikortól tud a Steam Ladder új órákat beolvasni. Az alkalmazás a saját kéréseit számolja, mert a Steam Ladder nem árulja el. Ha túl sok volt a kérés, egy órára szünetet tart.
- **Felzárkózási kalkulátor egy játék játékidő-ranglistájához (3.0.8):** Mikor kit előzöl meg: írd be más játékosok óráit, akár többet is egyszerre. Az alkalmazás megmutatja, mennyi ideig tart, és melyik napon kerülsz elé: ha abbahagyják, ha úgy folytatják, mint eddig, és ha éjjel-nappal futtatják. A saját óráid már ott vannak. Hivatkozás gépelés helyett: illeszd be egy nyilvános Steam-profil hivatkozását, és a PC magától a Steamtől kéri le az órákat és az utolsó két hét tempóját. A beírt óráknál az alkalmazás akkor számolja ki a tempót, ha egy nappal később újra beírod őket. Azt is megmondja, hogy „soha”: egy játéknál naponta legfeljebb 24 óra számít, ezért aki éjjel-nappal futtatja, az nem érhető utol. Az alkalmazás arra is figyelmeztet, ha a célidőd ennél hamarabb leállítaná a játékot. Hol találod: jobb kattintás egy játékra a játékidőlistában → „Felzárkózás a ranglistán …”, vagy a „Felzárkózási kalkulátor” gomb a statisztikai oldalon. A telefon a játék oldalán mutatja az eredményt. Az alkalmazás nem olvassa be az egyes játékok ranglistáit a steamladder.com oldalról; egy hivatkozás megnyitja őket.
- **Ranglistavadász: helyezések és órák egy listában, a számkártyák pedig felül (3.0.1):** Egy lista kettő helyett: a következő helyezések és az órákban megadott célok egy listában állnak, órák szerint rendezve. Minden sor egymás mellett mutatja a helyezést és az órákat. Egy olyan célnál, mint a 20 000 óra, azt is látod, melyik helyezéshez vezet (≈ = becsült). Könnyebb végigolvasni: minden második sor árnyékolt, és az egér alatti sor kiemelkedik. A Beállítások → Ranglistavadász → A helyezések és célok listájának árnyékolása sorokat, oszlopokat, mindkettőt vagy egyiket sem kínálja. Előbb az áttekintés: a címek, a teljes játékidő, a fiókérték és a teljesítmények kártyái most a ranglistavadász fölött állnak. Ez kikapcsolható (A számkártyák megjelenítése a ranglistavadász fölött). Jobb becslés: a gyors vagy lassú emelkedés már nem torzítja a legjobb 100-hoz közeli helyezéseket, és minden sor a lista fölött látható tempót használja.

### Összevetés csak fizetős játékokkal, élő órák az iPhone-on (2.4.9)

- **Két összeg egymás alatt:** a ranglistavadász most táblázatot mutat az egész könyvtáraddal és csak a fizetős játékokkal: órák, játékok, mi fut, tempó és a következő cél. Mindkettő másodpercenként számol.
- **Egy kapcsoló mindenre:** a főcím, a visszaszámlálás és a célok táblázata a *Minden* és a *Csak a fizetős játékok* között vált. Hogy a már nem kapható játékok fizetősnek számítanak-e, azt te döntöd el.
- **(2.7.3) Az összes új nézete: „Steam számolja”.** Kihagyja azokat a játékokat, amelyekkel a Steam még ismerkedik, a PC-n és a telefonos alkalmazásokban is, saját visszaszámlálással és célokkal. A telefonon koppints egy sorra a váltáshoz.
- **(2.7.6) Összes játékidő akár 20 tizedesjeggyel:** a negyediktől órára, percre, másodpercre, ezredmásodpercre és így tovább bomlik, egészen az attoszekundumig. Élőben számol, a PC-n és a telefonos alkalmazásokban.
- **Őszintén a viccről:** a Steam csak perceket számol, a program onnan számol tovább. Az órája a nanoszekundumnál véget ér. Az az alatti három lépés tiszta műsor, és a beállítás ezt meg is mondja.
- **(2.8.4) Visszaszámlálás csempék nélkül:** a következő célig hátralévő idő most úgy jelenik meg, mint az összes játékidő, egyetlen egyszerű sorban: 3 nap · 21 ó · 47 p · 49 mp. Az egész rész tömörebb.
- **(2.8.4) Két cél egyszerre:** a következő cél mellett egy második visszaszámlálás egy távoli felé tart, ez 100 000 óra, hacsak meg nem változtatod (*Beállítások → Ranglistavadász → Második cél mellette, órában*, 0 = ki). Keskeny ablakban a kettő egymás alatt áll.
- **(2.8.4) Az összes napokban:** az összes játékidő alatt ezt olvasod: „= összesen 730,4 nap”. Ugyanaz az idő átváltva, nem kell hozzáadni semmihez. Ha szeretnéd, napokra, órákra, percekre és másodpercekre bomlik, vagy kikapcsolható (*A teljes játékidő átváltása napokra alatta*).
- **iPhone-alkalmazás:** az összes óra két tizedesjeggyel látszik és élőben számol, ugyanazzal a kapcsolóval a fizetős játékokhoz.

## Becsült idő (ETA)

A program megtanulja, milyen gyorsan dolgozik valójában, és mikor szokott bekapcsolva lenni a PC-d. A befejezés ideje valódi dátum. Vidd az egeret a hátralévő idő kártyája fölé, és látod, hogyan jött ki.

**Teljes hátralévő idő (minden mód)** (1.0.7): az Áttekintés tetején lévő sáv összefogja a Free Packagest, a teljesítményeket és a játékidőt. Egymás mellett futnak, ezért az összes az a pillanat, amikor a leglassabb mód, a *szűk keresztmetszet* elkészül, nem pedig az összegük. A begyűjtött játékok teljesítményei előbb feloldódnak, utána jön a pörgetésük; a teljesítmények és a játékidő közösen használják a Steam 32 helyét. Ha semmi sem fut, a Free Packages bepipált lépéseinek előnézetét mutatja.
