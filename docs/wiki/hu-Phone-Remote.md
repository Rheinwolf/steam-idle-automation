# Telefonos távirányító 📱

Irányítsd a PC-s programot a telefonodról, felhő és fiók nélkül. A telefon közvetlenül a PC-ddel beszél.

## Két út

| | Böngészős oldal | Telefonos alkalmazás |
|---|---|---|
| Telepítés | semmi: nyisd meg az oldalt, és add hozzá a kezdőképernyőhöz | androidos `.apk` / iPhone-os `.ipa` a kiadásból |
| Több PC | nem | igen |
| Értesítések a háttérben | korlátozott | igen |

## Bekapcsolás (PC)

*Beállítások → Telefonos távirányító* (2.8.9)

**1. Bekapcsolás**

Nézd és irányítsd ezt a programot a telefonodról. Három lépés, és kész is vagy.

**2. Hol szeretnéd használni a telefonodat?**

- **Csak otthon:** A telefon és a PC ugyanazon a Wi-Fi-n van. Nincs több beállítanivaló.
- **Otthon és útközben:** Otthon minden továbbra is a Wi-Fi-den át megy. Útközben a saját ingyenes Cloudflare-postafiókod segít be. A telefont csak egyszer kell párosítani, és magától vált a kettő között.

## Párosítás (telefon)

### Csak otthon

1. A telefonnak ugyanazon a Wi-Fi-n kell lennie, mint ennek a PC-nek.  
2. Nyisd meg a telefonos alkalmazást, koppints a „PC hozzáadása” gombra, és olvasd be ezt a QR-kódot. Alkalmazás nélkül: olvasd be a kamerával, és nyisd meg a hivatkozást a böngészőben.  
3. Ha a Windows a tűzfalról kérdez, kattints a „Hozzáférés engedélyezése” gombra.  
Ezt telefononként csak egyszer kell megtenni.  

### Otthon és útközben

1. Nyisd meg a telefonos alkalmazást. Mindegy, hol vagy, a mobiladat és a VPN is jó.  
2. Koppints a „PC hozzáadása” gombra, és olvasd be ezt a QR-kódot.  
Telefononként egyszer elég. Utána magától vált: otthon a Wi-Fi-d, útközben a postafiókod.  
Senki másnak ne mutasd meg a kódot, mert beenged egy telefont.  

## Az alkalmazás telepítése

- **Android:** töltsd le a `SteamIdleAutomation-vX.Y.Z-Android.apk` fájlt, nyisd meg, és egyszer engedélyezd az ismeretlen alkalmazások telepítését. A frissítések a régi verzióra települnek.
- **iPhone:** töltsd le a `…-iOS-unsigned.ipa` fájlt, és telepítsd a [Sideloadlyval](https://sideloadly.io/) és az ingyenes Apple ID-ddel. Az Apple az ilyen alkalmazásokat 7 napig engedi futni; a Sideloadly megújítja őket, amíg fut a PC-n.

## Mire képes

Áttekintés előrehaladással és hátralévő idővel; játékidő, teljesítmények és Free Packages indítása és leállítása; listák keresővel; egyes játékok indítása; az egyszerre futó játékok számának módosítása; a napló olvasása; értesítések (cél elérve, csomagok hozzáadva, menet kész). A teljesítmények csak a telefonon adott megerősítés után indulnak.

**Elérhetetlenségi riasztás:** ha egy PC 30 percig (15–240, PC-nként állítható) nem érhető el, a telefon egyszer szól, és még egyszer, amikor visszatért.

## Biztonság

- **Alapból ki van kapcsolva.**
- Minden kéréshez kell a párosítókód; 10 hibás kód egy percre zárolja az adott címet. Az *Új kód* minden telefont lekapcsol.
- **Titkosítva (0.7.7):** HTTPS olyan tanúsítvánnyal, amelyet a PC maga készít. A QR-kódban benne van az ujjlenyomata, így az alkalmazás csak a *te* PC-det fogadja el (rögzítés), ugyanazon a Wi-Fi-n senki sem hallgathat bele. A 0.8.2 óta a tanúsítvány a jól bevált `cryptography`/OpenSSL könyvtárral készül.
- **Új tanúsítvány:** soha / minden indításkor (alapérték) / X naponta vagy hetente. A párosított telefonok maguktól átveszik.
- A böngésző tanúsítványonként egyszer figyelmeztet (saját készítésű); ez várható.

## Párosítva marad (1.2.2)

- A párosítókód, a párosítási jelszó, a Steam API-kulcs, az IsThereAnyDeal-kulcs és az MI-kulcs **titkosítva** van a `config.json` fájlban (Windows DPAPI: csak a te Windows-fiókod tudja megnyitni őket ezen a PC-n). A régebbi verziók nyílt értékei az első indításkor titkosítódnak. Az alkalmazás vagy a PC újraindítása után a telefon egyszerűen újra csatlakozik.
- A telefonos alkalmazás a párosításait a telefon biztonságos tárolójában őrzi (Keystore / Keychain).
- **Új IP-cím?** Az alkalmazás megkérdezi az otthoni hálózaton, hol a PC-je (a párosítási jelszóból készült azonosítóval), és magától átveszi az új címet. iPhone: a Sideloadlyval telepített alkalmazások talán nem küldhetik ki ezt a keresést; ekkor írd be egyszer az új címet.

## Egyszeri kódok (1.2.2)

- Az alkalmazás már nem az állandó kódot küldi, hanem egy **8 számjegyű egyszeri kódot** (TOTP, RFC 6238, HMAC-SHA256), amely 30 másodpercenként változik, és a párosítási jelszóból készül. Egy elcsípett kód fél perc múlva semmit sem ér.
- Az új párosítás véletlen, **128 karakteres jelszót** kap. *🔑 Jelszó az egyszeri kódokhoz …* újat készít, vagy a sajátodat veszi át (16–128 látható karakter). A módosítása minden telefont lekapcsol; olvasd be újra a QR-kódot.
- A telefon és a PC órája eltérhet egy kicsit; az alkalmazás ezt magától helyesbíti. A böngészős oldal továbbra is a párosítókódot használja.

## Az alkalmazás beállításai (1.2.2)

Fogaskerék az alkalmazásban: **Kezdőképernyő**: automatikus (egyenesen a PC-hez, ha csak egy látszik), mindig az áttekintés, a legutóbb megnyitott PC vagy egy rögzített PC. **Megjelenített PC-k**: rejtsd el a nem használt PC-ket; párosítva maradnak.

## Telefonos alkalmazás: egyenesen a fő PC-hez (2.2.4)

- **Az áttekintés kikapcsolható:** kikapcsolva az alkalmazás mindig a fő PC-ddel nyílik, és eltűnik a bal felső nyíl. A többi PC-d és a „PC hozzáadása” ekkor a Beállítások lapon van. Az alkalmazás beállításainak tetején találod, a *Kezdőképernyő* alatt, és a fő PC-t is ott választhatod ki.
- **Látszik az út:** a PC neve alatt most látod, hogyan csatlakozik a telefon: otthoni hálózat, Tailscale vagy Cloudflare.

## Telefonos alkalmazás: ping és változásnapló (2.2.6)

- **Ping gomb:** az áttekintésen, a kártyák alatt. Nyomd meg, várj, és megjelenik, hány ezredmásodpercig tart a teljes út a telefontól a PC-ig és vissza, azzal együtt, melyik úton ment. Egy koppintás a kártyára megmutatja az utolsó méréseket, azt, hogy mit mér, és a lehetőségeket.
- **Változásnapló az alkalmazásban:** koppints a beállításokban az alkalmazás verziójára: minden verzió, a legújabb elöl, a te nyelveden, kereséssel, megjelölve a telefonon és a PC-n lévő verziót. Egy másolat a telefonon marad, így internet nélkül is olvasható.

## Telefonos alkalmazás: ping-előzmények (2.3.3)

- **Minden ping megmarad:** a PC minden mérést a gyorsítótár adatbázisába ír, a telefon pedig onnan tölti be az előzményeket, egy napra, egy hétre vagy mindenre. Egy új telefon vagy újratelepített alkalmazás azonnal mutatja a régi méréseket. A PC-n kikapcsolhatod, vagy megadhatod, meddig őrizze meg a pingeket.
- **Két irány:** a telefontól a PC-ig tartót a telefon méri, a PC-től a telefonig tartót a PC. Mindkettő oda-vissza út, mert az egyirányú időhöz két, ezredmásodpercre egyező óra kellene.

## Telefonos alkalmazás: a napló mini terminálként (2.4.8)

- **Úgy tölt, mint egy hackerfilmben:** nyisd meg a *Napló* oldalt, és a PC valódi naplója sorról sorra átszáguld. Minden állapotsor mért adat: a PC-hez vezető út, a titkosítás, milyen gyorsan válaszolt a PC, és hány sor van már meg, számmal és százalékban.
- **Élő marad:** az új sorok maguktól jelennek meg alul. Görgess fel, ha nyugodtan olvasnál, és egy koppintás visszavisz a legújabb sorhoz. Az egész napló másolható. A program újraindítása után a PC a korábbi utolsó sorokat is mutatja.
- **Nincs többé téves „üres”:** az oldal akkor is azt írta, hogy a napló üres, amikor még töltött, vagy a PC nem válaszolt. Most megmondja, mi történik és miért. iPhone-on a háttér is újra kitölti a teljes szélességet.
- **Minden állítható:** sebesség (vagy egyáltalán ne legyen műsor), látogatásonként egyszer vagy mindig, zöld, borostyán, fehér vagy az alkalmazás színe, a sorok száma, betűméret és sortörés.

### A napló a telefonon élő, és olyan hosszú, amilyenre állítod (2.7.4)

- **Valós időben:** egy új sor abban a pillanatban a telefonon van, amikor a PC leírja, útközben is, a Cloudflare-postafiókodon át. Eddig néhány másodpercenként egész sorcsomagok érkeztek.
- **Annyi sor, amennyit szeretnél:** válassz 100, 200, 500, 1000, 2000, 5000 sort vagy mindent a naplófájlból, rögtön a naplóoldal tetején. Minden átszáguld, és még egy hatalmas fájl is gyorsan a képernyőn van.
- **A teljes naplófájl:** a telefon most azt mutatja, amit a PC a naplófájljába ír, nem csak a program ablakának sorait. Vissza is válthatsz, és választhatsz: élő, 3, 5 vagy 15 másodpercenként, vagy csak kézzel.
- **Mi kell hozzá:** a PC-n és a telefonon is ez vagy újabb verzió. Régebbi PC-nél az oldal 3 másodpercenként keres új sorokat.

### A napló betöltés közben már nem szakad meg (2.8.3)

- **Tényleg minden megérkezik:** a „Mind” választásánál a napló néhány ezer sor után megállhatott, mert egyetlen elveszett válasz az egész betöltést leállította. Mobilneten, VPN-en vagy a Cloudflare-postafiókodon át ez könnyen megesik. Most az alkalmazás magától újra kérdez, és pontosan ugyanannál a sornál folytatja, semmi sem hiányzik és semmi sincs kétszer.
- **Alkalmazkodik a vonalhoz:** gyors kapcsolatnál nagyobbak, rossznál kisebbek a darabok. Ha a kapcsolat hosszabb időre kiesik, minden eddig betöltött rész megmarad, és a napló magától folytatódik, amint visszatért, vagy a „Betöltés folytatása” gombbal. Ehhez csak a telefonos alkalmazásnak kell újnak lennie.

## Mondd meg a PC-dnek, mit tegyen: hangparancsok a telefonos alkalmazásban (3.1.1)

- **Mondd ki, vagy írd be:** az áttekintésen egy mikrofongomb nyitja meg az oldalt. Működik például az „Indítsd el: Portal 2”, az „Állíts le mindent” és a „12 játék egyszerre”, és a PC akkor is megtalálja a játékot, ha a nevét csak félig értette.
- **Előbb megmutatja, aztán végrehajtja:** látod, mit hallott, és mit tenne a PC, és csak a koppintásodra indul el. Ha szeretnéd, 3 másodperc múlva magától lefut, vagy csak akkor kérdez, ha bizonytalan. A teljesítmények feloldásához mindig külön koppintás kell.
- **Nincs új szolgáltatás, nincs költség:** a telefon beszédfelismerése hallgat, a mondatot a PC-d érti meg, 38 nyelven. Az androidos alkalmazás nem kap hozzáférést a mikrofonhoz; az iPhone egyszer megkérdez.
- **iPhone: Sirivel és Parancsokkal is:** a „Parancs ehhez: GAMING-PC” bekéri a mondatot, megismétli, amit megértett, aztán megteszi.

## Androidos alkalmazás: az alapoktól újraépítve, Pixel-kinézettel (2.5.0)

- **A Google saját építőelemei:** az androidos alkalmazás most a Google legújabb dizájnját, a Material 3 Expressive-et használja: a háttérképed színei, nagy számok, mozgó előrehaladás-hullámok és igazi játékborítók. Úgy néz ki és úgy mozog, mint egy Pixel telefon alkalmazásai.
- **Minden megint megvan:** minden oldal, üzenet és beállítás átjött, mellettük az összes óra élőben, két tizedesjeggyel, és egy csempe a gyorsbeállításokhoz. A letöltés 58 MB-ról 4 MB alá zsugorodik.
- **Párosítsd még egyszer:** telepítsd a régi alkalmazás fölé, és olvasd be újra a PC-d QR-kódját. Az alkalmazás emlékeztet rá. A PC-n semmi sem változik. Az Android 17 azt is megkérdezi, beszélhet-e az alkalmazás az otthoni hálózatod eszközeivel.
- **Két igazi alkalmazás:** mindkét telefonos alkalmazás most a saját telefonja nyelvén íródott, a közös Flutter-kód eltűnt. A 17-nél régebbi iOS-hez készült külön iPhone-fájl ezért a v2.4.9 verzióval véget ér.

## Az évvisszatekintő most már a telefonon is megvan (2.7.7)

- **A PC-d személyi aktája, lapozhatóan:** borító, jelenléti ív, műszakok, feladatok, kitüntetések és munkáltatói ajánlás, ugyanazokkal a számokkal, mint az asztali alkalmazásban. A pecsét itt is lecsap, és érezni is lehet.
- **Steam Visszajátszással:** a Steam saját számai a PC-déi mellett állnak. A PC kérdezi meg a Steamet, így a bejelentkezésed a PC-n marad.
- **Hol találod:** a „Könyvtár” oldalon egész évben, újév táján pedig rögtön a telefonos alkalmazás első oldalán. A korábbi éveket is visszanézheted.
- **A PC-n hozott döntéseid itt is érvényesek:** az elrejtett nevek, a józan levél és a Steam Visszajátszás oldala átkerül. A PC-n és a telefonon ez vagy újabb verzió kell.

## Tábla internetkimaradás után (2.5.1)

- **Tábla a telefonon:** amikor legközelebb megnyitod a telefonos alkalmazást, egyszer egy tábla takarja el: mennyi ideig volt távol a PC, mi futott tovább, és mi érkezett meg. Egy üzenet szól, ha a PC visszatért, és hogyan végződött az összevetés.

### Internetkimaradások kipipálása, későbbi visszakeresése és az összes IP-cím (2.8.5)

- **Kipipálva, tehát eltűnt:** a kimaradásról szóló üzeneten van egy „Megjelölés olvasottként” gomb. Utána eltűnik az áttekintésből, a PC-n és minden telefonon. Korábban egy egész napig ott maradt.
- **A kimaradások előzményei:** a PC feljegyzi, mikor nem volt internet, mennyi ideig, és hogy utána minden megérkezett-e a Steamhez. A PC és a telefon az „Internet és IP-címek” alatt mutatja, a számukkal, az összes idővel és a leghosszabbal. Hogy meddig őrizze meg, számítsanak-e a rövid kimaradások, és egyáltalán feljegyezze-e, azt te döntöd el (*Beállítások → Gyorsítótár*).
- **Melyik eszköznek mi az IP-címe:** ugyanez az oldal felsorolja a PC és a telefonjaid címeit: otthoni hálózat, mobilhálózat, VPN, és az a cím, amelyet az internet lát, az országával együtt. Egy koppintás másolja. Az internetes cím a Cloudflare-től jön; ez kikapcsolható.
- **A Cloudflare az Cloudflare marad:** a telefonos alkalmazás néha „otthoni hálózatot” írt, pedig a Cloudflare-en át csatlakozott. A „még nem ismert” állapotot „otthon”-nak vette. Most azt az utat mutatja, amelyen az utolsó válasz tényleg jött, és semmit, amíg egy sem érkezett.

### Botlódrót: mennyi hiányzik, miért, és hogyan javítható (2.8.6)

- **Nincs többé „valami nincs rendben”:** a botlódrót megnevez minden érintett játékot, az alkalmazásban lévő órákkal, a Steamen lévő órákkal, a kettő eltérésével és azzal az időponttal, amióta a Steam nem számol. Alatta a valószínű ok áll, például egy internetkimaradás az időpontjaival, a PC-n és a telefonon.
- **Javítás egy koppintással:** „A játék újraindítása” leállítja a játékot, újra elindítja, és pótolja a hiányzó időt. A „Javítsa meg magától” beállítással az alkalmazás ezt egyedül végzi el, játékonként legfeljebb kétszer; utána megmondja, mi segít még. Mindkettő kikapcsolható, és az oldal mutatja, mit javított, és újra számol-e a Steam.
- **Korábbi riasztás:** az alkalmazás frissítése már nem kezdi elölről a várakozást. Egy már véget ért játéknál 30 hiányzó perc is elég a riasztáshoz három óra helyett. Mindkét határ megtalálható a beállításokban.

## Az androidos alkalmazás magát frissíti (2.5.2)

- **Magától frissül (Android):** az alkalmazás új verziót keres a GitHubon, letölti és telepíti. Egyszer engedélyezd neki, hogy alkalmazásokat telepítsen; Android 12-től utána már nem kérdez. A régebbi telefonok minden alkalommal megmutatják az Android kérdését. Az azonnali frissítés gombja a „Mi az új” tetején van.
- **Ahogy neked tetszik:** önálló telepítés, letöltés és kérdés, csak jelzés, vagy ki. A „Speciális” alatt: milyen gyakran keressen, csak Wi-Fi-n, mikor telepíthet, csak töltés közben.
- **Telepítés előtt ellenőrzi:** az alkalmazás összeveti a fájl ellenőrzőösszegét a GitHubéval, az aláírását pedig a sajátjával. Ami nem egyezik, azt törli.
- **iPhone:** az Apple nem engedi, hogy egy számítógépről telepített alkalmazás lecserélje saját magát. Az alkalmazás szól, ha van új verzió, és elvezet a fájlhoz.

## Androidos alkalmazás: vissza egy régebbi verzióra, és új név (2.7.5)

- **Vissza egy régebbi verzióra:** nyiss meg egy régebbi verziót az androidos alkalmazás változásnaplójában, és koppints a visszaváltás gombjára. Egy figyelmeztetés elmondja, mi sülhet el rosszul, és mit veszítesz. A „Tovább” 10 másodpercig zárva marad. Az alkalmazás használat előtt ellenőrzi a GitHubról származó fájlt.
- **A v2.7.5 verziótól minden megmarad:** ezek a verziók mindkét irányban lecserélik egymást, a párosított PC-iddel, a beállításokkal és az üzenetekkel együtt. Az alkalmazás előbb feljegyzi a beállításaidat, és visszatéréskor pótolja, amit a régi verzió elhagyott.
- **A v2.7.5-nél régebbi:** az Android ezt csak eltávolítás után engedi, az pedig törli a telefonról a párosított PC-ket, a beállításokat és az üzeneteket. Az alkalmazás az ellenőrzött fájlt a „Letöltések” mappába teszi, és megmutatja a maradék három lépést. A PC-n semmi sem változik.
- **Automatikus frissítés utána:** alapból az alkalmazás csak szól az új verziókról, így nem mászik fel újra magától. Ezt itt választhatod ki: *Az alkalmazás beállításai → Alkalmazásfrissítések → Speciális*.
- **Új név:** a telefonos alkalmazás neve mostantól *SIA: Remote Control* Androidon és iPhone-on, az ikon alatt röviden *SIA Remote*. A SIA a Steam Idle Automation rövidítése. A párosított PC-id megmaradnak. Visszaút iPhone-on nincs, mert az Apple nem engedi.

## Android: widget a kezdőképernyőre (3.1.0)

- **A PC-d a kezdőképernyőn:** a widget mutatja az előrehaladást, a hátralévő időt és a futó játékokat a borítójukkal, amelyek egyre jobban megtelnek színnel, ahogy közelednek a célhoz. Alkalmazkodik a méretéhez, a keskeny csíktól az egész listáig. Egy koppintás a megfelelő oldalt vagy a játékot nyitja meg, az egyik gomb újra kérdez, a másik indít vagy leállít. A widget a teljesítményeket csak leállítani tudja, mert az alkalmazás kérdez, mielőtt bármit feloldana.
- **Minden widget saját beállításokkal:** melyik PC, játékidő, teljesítmények, Free Packages vagy minden egy pillantásra, világos vagy sötét, átlátszóság, szövegméret, a játékok száma és sorrendje, és még sok más. Az alkalmazás beállításaiban vagy a kezdőképernyő egy szabad helyét nyomva tartva adhatod hozzá; Android 12-től a widgetet nyomva tartva módosíthatod.
- **Kíméli az akkumulátort, otthonon kívül is:** 30 percenként kérdez (állítható, vagy csak koppintásra), alacsony töltöttségnél szünetel, és a Cloudflare-postafiókodon át is működik. Amíg az alkalmazás vagy a „Szóljon azonnal” be van kapcsolva, egyszerűen belehallgat. Ha a PC nem érhető el, az utolsó számok az időpontjukkal együtt megmaradnak. A demóban csak a kitalált PC-t mutatja.
- **Android: a „Játékképek megjelenítése” kikapcsolható:** ekkor sem az alkalmazás, sem a widget nem tölt be képeket a Steamről. Az adatvédelmi tájékoztató ezt a kapcsolót már ígérte, de eddig csak az iPhone-alkalmazásban volt meg.

## iPhone: a widget utoléri az androidosat (3.1.3)

- **Nagy változat, hátralévő idő és gombok:** a widget most nagy méretben is kapható, iPaden extra nagyban is, a futó játékok listájával, amelyek borítója megtelik színnel. Mutatja a hátralévő időt. Az egyik gomb újra kérdez, a másik indít vagy leállít, mindkettő az alkalmazás megnyitása nélkül. A teljesítményeket ott csak leállítani lehet, mert az alkalmazás kérdez, mielőtt bármit feloldana.
- **Minden widget saját beállításokkal:** tartsd nyomva, és válaszd ezt: „Widget szerkesztése”. Melyik PC, melyik terület vagy minden egy pillantásra, világos vagy sötét, szín, szövegméret, a játékok száma és sorrendje, milyen gyakran kérdezzen, és még sok más.
- **Magától kérdezi a PC-t:** 30 percenként, hacsak mást nem választasz, a Cloudflare-postafiókodon át is. Alacsony fogyasztású módban szünetel. Ha a PC nem érhető el, az utolsó számok az időpontjukkal együtt megmaradnak.
- **Az üres widget megmondja, miért az:** egy koppintás az alkalmazás új oldalára vezet az okkal, útmutatóval és előnézettel. Az iPhone-fájl most megnevezi azt a fiókot, amelyen az alkalmazás és a widgetek osztoznak, így az AltStore és a SideStore be tudja állítani. Sideloadlyval és ingyenes Apple ID-val a widget valószínűleg továbbra is üres marad.

## A telefon beállításai új sorrendben, mindenhol ugyanúgy az első perctől (3.1.5)

- **A PC összes beállítása egy helyen:** a telefonos alkalmazásban a PC oldalának legalján most van egy „Minden PC-s beállítás” pont. Benne van a PC dizájnoldala is, és sok gomb onnan is működik, például egy új ellenőrzés vagy egy próbaüzenet. Ami csak a PC-n megy, például a kulcsok megadása, a bejelentkezés és a törlés, az ott név szerint fel van sorolva, ahelyett hogy egyszerűen hiányozna.
- **Mindenhol ugyanazok a beállítások, az első perctől:** közvetlenül fölötte választhatod ki, hogy megosszák-e, és mit. A PC-d és a telefonjai most maguktól egyeztetnek. A telefon egyszer szól róla, és egy koppintás visszavonja, és visszahozza a saját beállításait. Aki korábban nemet mondott, azt békén hagyja.
- **Új kapcsoló a PC-n:** „A telefonok is vegyenek részt a szinkronizálásban” a telefonos távirányító beállításaiban, az első perctől bekapcsolva. Azok a telefonok, amelyek nem módosíthatnak beállításokat, kimaradnak.
- **Amit továbbra sem oszt meg soha:** a dizájn, a színek és minden titkos adat. Amivel egy telefon saját magát zárhatná ki, az továbbra is csak a PC-n módosítható.

## Az androidos és az iPhone-alkalmazás egy szinten (3.1.4)

- **Android, az alkalmazás megnyitása nélkül:** az élő előrehaladás leszűkíthető a játékidőre, a teljesítményekre vagy az ingyenes csomagokra, egyetlen gombbal mindent leállít, és visszaszámlálást mutat a következő elkészülő játékig. Ha nyomva tartod az alkalmazás ikonját, ezeket kínálja: állapot, játékidő, ingyenes csomagok és leállítás.
- **Android, az alkalmazásban:** indíts és állíts le egy játékot közvetlenül a listából, oszd meg az áruházi oldalát, szűrd a teljesítményeit, és nézd meg, mikor oldottad fel őket. Új beállítások: milyen gyakran frissüljenek a számok, kérdés leállítás előtt, rezgés, és rejtett előnézet az alkalmazásváltóban (Android 13 és újabb).
- **iPhone:** a listák maguktól töltődnek tovább, amikor a végükre érsz. Ha az iOS letiltja a kamerát vagy az értesítéseket, az alkalmazás ezt most megmondja, és a megfelelő beállításhoz vezet, ahelyett hogy fekete képet vagy semmit mutatna.
- **Egy ritmusban:** ezek a beállítások most az Android és az iPhone között is átkerülnek, azzal együtt, hogy a rangsor mely órákat számolja. A színek és a dizájn minden eszközön külön maradnak. Amit csak az egyik rendszer enged, az ott marad, például az önálló frissítés Androidon.

## Mentés gomb ahelyett, hogy minden azonnal megváltozna (3.1.6)

- **Mentés gomb:** azok a beállítások, amelyek újraépítik a futási listát (percek játékonként, cél, sorrend, kizárások és egyebek), most megvárják, hogy megnyomd a „Mentés” gombot. A mentés leállítja az összes futó játékot, és az új beállításokkal indul újra. A már lefutott idő számít.
- **Android és iPhone:** ugyanezeknél a beállításoknál ott is ugyanez a gomb van. Több változtatás együtt megy a PC-re.

## Teljesítmények összehasonlítása (3.2.6)

- **Androidon és iPhone-on is:** „Teljesítmények összehasonlítása” az alkalmazás statisztikai oldalán és minden játék oldalán: a rangsor, egy barát, és egy játék minden teljesítménye a dátummal. A PC-n te döntöd el, mely telefonok láthatják (`remote_friend_achievements`): ugyanúgy, mint az órákat, az összes, az „Irányítás” jogúak, csak a rendszergazda telefonok vagy egyik sem. Útközben titkosítva van, és a telefon semmit sem tárol belőle.

## Az egész telefonos alkalmazás valós időben (3.7.1)

- **Ami a PC-n történik, az rögtön a telefonon van:** minden oldal, amely a PC-dről mutat valamit, magától követi az eseményeket, akár másodpercenként egyszer. Ez érvényes az áttekintésre, a listákra, a statisztikákra, a letöltésekre és az összes többire. Eddig minden oldal néhány másodpercenként újra kérdezett.
- **Csak az utazik, ami változott:** a PC megvárja, amíg valami más lesz, és akkor is csak azt a részt küldi el. Amíg nem történik semmi, szinte semmi sem megy át.
- **Útközben is ingyen:** a Cloudflare-postafiókodon át az alkalmazás most egyetlen vonalat tart nyitva, amíg nézed. A Cloudflare húsz ezen érkező üzenetet számol egy kérésnek. A PC is számol: ha egy nap sok óra gyűlik össze, ritkábban küld, előbb 5, később 30 másodpercenként, hogy az ingyenes keret kitartson.
- **Állítsd be még egyszer a postafiókodat:** a nyitott vonalhoz az új változata kell. A PC szól, néhány kattintás az egész, és egyetlen telefont sem kell újra párosítani. Addig az alkalmazás útközben néhány másodpercenként kérdez, mint eddig.
- **Android és iPhone:** mindkét alkalmazás tudja. Az alkalmazás beállításaiban a „Valós idejű frissítés” ezeket kínálja: „Mindig”, „Csak a közvetlen úton” és „Ki”. Igazi iPhone-on még nem próbáltuk ki.

## Játékest a Steam-barátaiddal (3.6.7)

- **Androidon és iPhone-on:** ugyanazok a csoportok, szűrők és sorsolás, a demóban is. A PC-n te döntöd el, mely telefonok láthatják (`remote_night`): ugyanúgy, mint az órákat, az összes, az „Irányítás” jogúak, csak a rendszergazda telefonok vagy egyik sem. A nevek titkosítva utaznak, és a telefon semmit sem tárol belőlük.
- A barátaid neve és az, hogy mely játékaik vannak meg, ilyenkor erről a PC-ről a telefonra kerül, mindig a titkosított vonalon át. A Steam mindkettőt amúgy is mindenkinek mutatja, a telefon pedig semmit sem tárol belőle.

## Hasonlítsd össze a játékidődet a barátaiddal a telefonon is (3.2.1)

- **Android és iPhone:** a Steam-barátaiddal való összehasonlítás most az alkalmazás statisztikai oldaláról nyílik: a helyezésed, ki van közvetlenül fölötted és alattad, mindenki sorrendben, és minden játék azzal a baráttal, aki a legtöbbet játszott vele. Az összes óra vagy az utolsó két hét, kereséssel.
- **Egy barát:** koppints egy névre, és egymás mellett látod minden közös játékotokat, az összeset, vagy csak azokat, ahol valamelyikőtök előrébb jár. A „Beolvasás újra” a PC-n át újra megkérdezi a Steamet.
- **A nevek a te kezedben maradnak:** csak párosított telefonokra kerülnek, csak a titkosított vonalon, és a telefon semmit sem tárol belőlük. Hogy mely telefonok láthatják, a PC-n állítható be: az összes, az „Irányítás” jogúak, csak a rendszergazda telefonok vagy egyik sem (`remote_friends`).

## Mindkét idő a telefonon: a mostani játékaidra, és az összes ingyenes csomaggal (3.7.2)

- **Félidő, őszintén bevallva:** amíg a Free Packages fut, a telefon Játékidő oldala két időt mutat, mindegyiket a maga százalékával, Androidon és iPhone-on egyaránt: mikor lesznek kész a mostani játékaid, és mikor lesz kész minden, amit a Free Packages még hoz. Alatta az áll, hány csomag van még hátra, és mikorra várható az egész vége. A böngészős oldal is mutatja.
- **Egyetlen becslés mindenhol:** az asztali alkalmazás, a telefonok és a böngészős oldal most ugyanazokkal a számokkal számol. Eddig a telefonok nem tudták, hogy a Free Packages folyamatosan új játékokat hoz, sem azt, hogy a teljesítmények helyeket vesznek el a játékidőtől.

## A Steam-bejelentkezés a telefonnal újra működik, figyelmeztetéssel a lejárat előtt (3.7.3)

- **A Steam a saját szemével akarja látni:** a Steam alkalmazás már nem fogadja el, ha egy másik alkalmazás nyit meg egy bejelentkezési hivatkozást, ragaszkodik a beolvasáshoz. Ezért a PC most nagyban, minden más előtt mutatja a QR-kódot, a telefonos alkalmazás pedig a Steam beolvasójához vezet, Androidon és iPhone-on egyaránt. Ha a Steam alkalmazás egy másik eszközön van, a telefon maga is megmutathatja a kódot.
- **Figyelmeztetés, mielőtt kialszik a fény:** ha a bejelentkezés már nem tud magától megújulni, például új Windows után, a PC és a telefon szól, amíg még működik, a hátralévő órákkal együtt. Eddig egyszerűen megállt egy nappal később. Mindkettő kikapcsolható.

## A játékidő építőkockákból áll össze, saját oldalon (3.1.7)

- **Építőkockák hosszú beállításlista helyett:** hogy mi fusson, meddig és milyen sorrendben, azt most magán a Játékidő oldalon adhatod meg. Egy terv egymás után futó kockákból áll, például: előbb a fizetős játékok 36–384 óráig, aztán minden ingyenes játék 10 óráig. Több tervet is tarthatsz, és válthatsz közöttük.
- **Android és iPhone:** ugyanezek az építőkockák az alkalmazás Játékidő oldaláról nyílnak meg.

## Kártyafigyelő (3.3.1)

- **Androidon és iPhone-on is:** a játékkártyák oldala megmondja, mikor nézte meg utoljára a PC, mikor nézi meg újra, és miért vár. Az összes beállítás is ott van.

## Figyeld és mentsd a Műhely-modjaidat (3.5.9)

- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrőkkel, a demóban is. Onnan új ellenőrzést vagy másolást is indíthatsz; a fájlok mindig a PC-n maradnak, és mappákat soha nem küld el.
- A telefonok a modokat az állapotukkal és a méretükkel látják, ennek a PC-nek egyetlen mappáját sem. A másolatok mindig a PC-re kerülnek. A rejtett játékok rejtve maradnak.

## Programok, amelyek a játékaiddal együtt indulnak és állnak le (3.5.8)

- **Androidon és iPhone-on:** látod, mely programok vannak nyitva, és mi történt utoljára, a demóban is, és mindegyiket be- vagy kikapcsolhatod. Telefonról nem lehet programot hozzáadni vagy elindítani, és a telefon soha nem lát fájlt vagy mappát.
- A telefon a programok nevét látja, azt, hogy nyitva vannak-e, és hogy mi történt utoljára; fájlt vagy mappát soha. Az irányításra jogosult telefonok be- és kikapcsolhatnak egy programot. Hozzáadni vagy elindítani egyiket sem tudják.

## Más áruházakból származó játékaid összevetve a Steammel (3.5.6)

- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrőkkel, a demóban is. Mappákat soha nem küld el, a rejtett játékok kimaradnak, és te döntöd el, mely telefonok láthatják.
- A telefon megkapja a neveket, az áruházakat, hogy telepítve van-e egy játék, az óráidat és az egyezést a Steammel. Mappát soha nem kap. A rejtett játékok kimaradnak.

## Saját jegyzetek, értékelések és állapotok minden játékhoz (3.5.5)

- **Androidon és iPhone-on:** olvasás, írás, értékelés és kitűzés a kanapéról, a demóban is. Ha a jegyzet közben a PC-n megváltozott, semmit sem ír felül, hanem szól. A telefon nem őriz másolatot, és te döntöd el, mely telefonok láthatják a jegyzeteket.
- A telefon mindent megkap, amit írtál, az értékeléseidet, az állapotokat és az óráidat, mindig titkosítva. Semmit sem őriz meg belőle. Az irányításra jogosult telefonok írni is tudnak. A rejtett játékok kimaradnak.

## Nézd meg a Steam-felhődben lévő játékállásokat, és másold őket a PC-dre (3.5.3)

- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrővel, a demóban is, és egy gomb, amellyel a PC egy játékot vagy az összeset átmásolja. A másolatok mindig a PC-re kerülnek, és a telefon nem lát fájlneveket.
- A telefonok a játékokat látják a fájljaik számával és méretével, a fájlneveket és a tartalmat soha. A másolatok mindig a PC-re kerülnek. A rejtett játékok kimaradnak.

## Hányan játszanak éppen a játékaiddal (3.5.2)

- **Androidon és iPhone-on:** ugyanaz a lista kereséssel és szűrővel, a demóban is. A rejtett játékok kimaradnak.
- A telefon megkapja a játékaid nevét, hányan játszanak velük, és a saját óráidat. A rejtett játékok kimaradnak.

## Az összes játékod indítási opcióinak megtekintése, módosítása és visszaállítása (3.5.0)

- **Androidon és iPhone-on csak olvasásra:** egy indítási opció bármilyen programot elindíthat, ezért telefonról nem módosítható. A bennük lévő jelszavakat és kulcsokat a PC kitakarja, mielőtt elküldi.
- Csak olvasásra: az indítási opciók bármilyen programot elindíthatnak, ezért csak a PC-n módosíthatók. A bennük lévő jelszavak és kulcsok ki vannak takarva, a rejtett játékok kimaradnak.

## Nézd meg, mely DLC-k hiányoznak a játékaidhoz, és mennyibe kerülnek (3.4.9)

- **Androidon és iPhone-on is:** a könyvtárban „A játékaid DLC-i” oldal ugyanezeket a listákat mutatja. A telefon semmit sem ment el belőle.
- A telefon megkapja a hiányzó DLC-k nevét és árát, és hogy az egyes játékokhoz hány DLC-d van. A rejtett játékok kimaradnak.

## Nézd meg, mely játékaidat nem lehet már megvenni (3.4.7)

- **Androidon és iPhone-on is:** a könyvtárban a „Már nem kapható” oldal ugyanezt a listát mutatja. A telefon semmit sem ment el belőle.
- A telefon megkapja ezeknek a játékoknak a nevét, mióta tűntek el, és hány órád van bennük, kérésre a kívánságlistád játékaiét is. A rejtett játékok kimaradnak.

## A Steam letöltései egy pillantásra (3.4.6)

- **Androidon és iPhone-on is:** a könyvtárban a „Steam-letöltések” oldal ugyanezt mutatja. Egy irányítási jogú telefon félreállíthatja vagy továbbengedheti a pörgetést. A telefon semmit sem ment el belőle.
- A telefon megkapja, mit tölt és mit töltött le a Steam, névvel és mérettel, továbbá a sebességet, és azt, hogy a pörgetés helyet ad-e. Mappákat nem. Az irányításra jogosult telefon megállíthatja vagy folytathatja a pörgetést.

## Dolgozd le a szégyenkupacodat (3.4.4)

- **Androidon és iPhone-on is:** a könyvtárban a „Szégyenkupac” oldal ugyanezeket a listákat mutatja. Egy irányítási jogú telefon a játékok állapotát is beállíthatja. A telefon semmit sem ment el belőle.
- A telefon megkapja a játékaid nevét az állapotukkal, a saját óráidat, a végigjátszási időt, és hogy mikor játszottál utoljára tényleg. Egy játék állapotát is beállíthatja.

## Trófeaszekrény a legritkább teljesítményeiddel (3.4.3)

- **Androidon és iPhone-on is:** a könyvtárban a „Trófeaszekrény” oldal ugyanezeket a listákat és a kapcsolót mutatja. A telefon semmit sem ment el belőle.
- A telefon megkapja a legritkább teljesítményeid nevét a játékokkal, a pontokat és az összegeket. A rejtett játékok kimaradnak.

## Napló arról, amivel tényleg játszottál (3.4.1)

- **Androidon és iPhone-on is:** a könyvtárban a „Játéknapló” oldal ugyanezeket a listákat mutatja. A telefon semmit sem őriz meg belőle, és törölni sem tud.
- A telefon megkapja, mikor melyik játékot játszottad és mennyi ideig, meg a könyvtárad valódi óráit. A telefonról semmi sem módosítható vagy törölhető.

## Mely játékok mehetnek, ha megtelt egy meghajtó (3.4.0)

- **Androidon és iPhone-on is:** a könyvtárban a „Helyfelszabadítás” oldal minden meghajtót és ugyanezt a listát mutatja. Az irányítási jogú telefonok megvédhetnek egy játékot. A telefonról semmit sem lehet eltávolítani.
- A telefon megkapja minden meghajtó rövid nevét, a szabad helyét, és minden játék nevét, méretét, saját óráit, utolsó játékát és a játékállás biztonsági mentésének korát. Mappákat nem. A telefonról semmi sem távolítható el.

## A képernyőképek maguktól a saját mappádba másolódnak (3.3.8)

- **Androidon és iPhone-on is:** a könyvtárban a „Képernyőképek” oldal mutatja, hány képe van az egyes játékoknak, és hánynak van másolata. Az irányítási jogú telefonok elindíthatják az újak másolását. A kis előnézeti képek a telefonon ki vannak kapcsolva, amíg a PC-n nem engedélyezed őket, mert a képernyőképeken csevegések vagy nevek is látszhatnak.
- Csak a játékok neve, számok, dátumok és méretek jutnak el ezekre a telefonokra. Az irányításra jogosult telefon az új képek másolását is kérheti.
- Ki van kapcsolva, amíg te be nem kapcsolod, mert a képernyőképeken csevegések vagy nevek is lehetnek. Csak a Steam kis előnézete megy el, nagyjából 200 képpont szélesen, a titkosított vonalon, és csak akkor, ha az alkalmazásban megnyitsz egy játékot. A telefon nem tárolja el.

## A Steam-ellenőrzés észreveszi, ha a Steam megváltoztat valamit (3.3.7)

- **Androidon és iPhone-on is:** a könyvtárban a „Steam-ellenőrzés” oldal minden sort megmutat, elöl azokkal, amelyekre rá kell nézni. Az irányítási jogú telefonok indíthatnak ellenőrzést. A PC-n te választod ki, mely telefonok látják.
- Az oldal csak azt mutatja, mely válaszok olyanok, amilyennek lenniük kell, azt soha, hogy mi áll bennük.

## A Steam-szinted és a legolcsóbb út felfelé (3.3.5)

- **Androidon és iPhone-on is:** a könyvtárban a „Steam-szint” oldal mutatja a szintet, a célt és a listát. Az irányítási jogú telefonok megkérhetik a PC-t, hogy kérdezze újra a Steamet, és keressen olcsóbb készleteket. A PC-n te választod ki, mely telefonok látják.
- A szinted, az XP-d és a legolcsóbb út kitűzői jutnak el ezekre a telefonokra. Az irányításra jogosult telefon azt is kérheti, hogy a PC újra megkérdezze a Steamet.

## Maguktól mentett játékállások (3.3.4)

- **Androidon és iPhone-on is:** a könyvtárban a „Játékállások” oldal mutatja, mely játékoknak van mentése, mikori és mekkora. Az irányítási jogú telefonok onnan mentést indíthatnak. Fájl soha nem kerül a telefonra, és mentést visszaállítani csak a PC-n lehet.
- Csak a játékok neve, valamint a mentések dátuma és mérete jut el ezekre a telefonokra, fájl soha. Az irányításra jogosult telefon mentést is indíthat.

## Kívánt árak a kívánságlistádhoz (3.3.3)

- **Androidon és iPhone-on is:** a könyvtárban a „Kívánságlista és akcióriasztó” oldal mutatja az árakat, a legalacsonyabb árakat és az ajánlatok végét, kereséssel és szűrőkkel. Az irányítási jogú telefonok ott kívánt árakat is megadhatnak. A PC-n te választod ki, mely telefonok látják a listát, és a telefon semmit sem őriz meg.
- A lista, az árai és a kívánságaid ekkor erről a PC-ről ezekre a telefonokra jutnak, csak a titkosított vonalon. Egy kívánság módosításához irányításra jogosult telefon kell.

## Hiányzó kártyák megvétele (3.2.7)

- **Androidon és iPhone-on is:** „Hiányzó kártyák megvétele” a statisztikákban és a játékkártyák oldalán. A PC számol, a telefon a böngészőjében nyitja meg a Steam oldalát, ahol be kell jelentkezve lenned.
- A Steamen ellenőrizd az árakat, és ott nyomd meg a gombot. A Steam vételi ajánlatokat ad fel, és ehhez elég pénz kell a Steam Pénztárcádban. A megvett kártyák egy hétig nem adhatók el és nem cserélhetők. A még nyitott vételi ajánlatok itt nem számítanak bele.
- **Mindet, nem csak az első tízet:** a PC mostantól apránként beolvassa az összes megfelelő szett árát, akár nyitva van a telefon, akár nem. Elég lassan kérdezi a Steamet, ezért egy hosszú lista néhány óráig tart. Újraindítás után ott folytatja, ahol abbahagyta. (3.9.8)
- **A régi ár látható marad, dátummal:** korábban hat óra után eltűnt, és újra „ismeretlen ár” lett belőle. A kosár továbbra sem telik meg soha régi árak alapján; a PC előbb újra megkérdezi a Steamet. (3.9.8)
- **Látod, hol tart:** a PC és a telefon például ezt mutatja: „120 / 507”, és megmondja, miért hiányzik még egy ár. (3.9.8)
- **Előbb az, ami már elkezdődött:** a lista most csak azt mutatja, ami az egyes szettek következő kitűzőjéhez hiányzik, így a szettenkénti 22 kártyából egy maréknyi marad. A választott kitűzőszintig tartó számítás egy koppintásra van. (4.0.1)
- **Rendezés kedved szerint:** legkevesebb hiányzó kártya, legolcsóbb, legtöbbet játszott vagy név szerint, most már a telefonon is. (4.0.1)
- **Mit hoz:** az oldal megmondja, hány kitűző és nagyjából mennyi pénz kell a következő Steam-szinthez, és hány XP-t ad együtt az összes nyitott szett. A teljes szetteket és a még ingyen eshető kártyákat külön számolja. (4.0.1)

## Láthatatlan a barátoknak (3.2.9)

- **Androidon és iPhone-on is:** a játékidő és a teljesítmények oldala mutatja, hogy rejtve vagy-e, a „Megmutatás most” vagy az „Elrejtés újra” pedig erre a futásra átállítja. Az összes beállítás a telefonon is megvan.
- Amíg a játékok pörögnek, a Steam offline-nak mutat a barátaidnak. Utána visszajön a régi állapotod. A profilodon semmi sem változik: az órák és a legutóbb játszott játékok ott láthatók maradnak, az adatvédelmi beállításaid szerint.

## Kifizetett árak (3.3.0)

- **Androidon és iPhone-on is:** a könyvtárban a „Kifizetett árak” oldal mutatja az összegeket, a vásárlásokat és a határidőket, kereséssel és szűrőkkel. Csak a rendszergazda telefonok látják, hacsak a PC-n mást nem választasz, és a telefon semmit sem őriz meg.
- Ilyenkor a vásárlásaid és az áraik erről a PC-ről azokra a telefonokra kerülnek, csak a titkosított vonalon. Fizetési adatot nem olvas és nem küld.

## Add el az egész raktárt a saját tempódban (3.2.5)

- **Android és iPhone:** amíg a PC elad, a kezdőoldal ugyanezt mutatja szünettel, leállítással és tempóval. A telefon soha nem indít és soha nem erősít meg eladást.
- **Hogy a Steam Guard is bírja:** ha szeretnéd, tarts hosszabb szünetet adott számú tárgy után, várj, amíg túl sok hirdetés nincs még megerősítve, és válaszd meg a sorrendet (mint a listában, a legdrágább vagy a legolcsóbb elöl, játékonként). A megerősítés nálad marad, a Steam alkalmazásban.

## Egyes játékok elrejtése minden listából (3.2.2)

- **Android és iPhone:** koppints egy játékra, aztán erre: „Játék elrejtése”. A *Listák* oldal mutatja, hány van elrejtve, és visszahoz egyet vagy az összeset.
- **Fut tovább:** egy elrejtett játék továbbra is pörög, és továbbra is beleszámít az összegekbe. Ebben különbözik a kizárási listától, amely leállítja a játékot, de továbbra is megmutatja.

## Androidos alkalmazás: próbáld ki PC nélkül (2.9.0)

- **Demó:** az üres kezdőoldalon (vagy az alkalmazás beállításainak alján) *A demó kipróbálása* kitalált PC-t nyit meg kitalált játékokkal. Minden oldal megnyitható és használható, semmit sem küld el. Az iPhone-alkalmazásban ez már egy ideje megvan.
- **Mit csinál az alkalmazás, egy helyen:** az alkalmazás beállításainak alján most megtalálod, mire való az alkalmazás, mit mondanak róla a Steam szabályai, az adatvédelmi tájékoztatót és a forráskódot.
- **Készen a Google Playre:** minden kiadásban benne van az áruházba szánt fájl is (`Google-Play.aab`). A benne lévő alkalmazásnak nincs saját frissítője, mert ott ezt a Google Play intézi. A GitHubról származó alkalmazás továbbra is magát frissíti.
- **A demóban csak a demót látod:** amíg nyitva van, az értesítések, az állandó üzenet, a csempe és a widgetek csak a kitalált PC-ről szólnak. Az igazi PC-d tovább pörget, de a telefon nem számol be róla. Ha kilépsz a demóból, magától visszatér, és a demóban töltött idő nem számít kimaradásnak. Ha nyitva hagyod a demót, és leteszed a telefont, a PC-d körülbelül egy óra múlva újra jelentkezik. (2.9.9)
- **Android: az „Élő előrehaladás” azonnal kialszik:** az állapotsori előrehaladás a kikapcsolás után eddig akár négy percig is ott maradt, mert a telefon még a PC válaszára várt. Most rögtön eltűnik, és nem is tér vissza, az értesítések ki- és bekapcsolása után sem. A kis néma üzenet a „Szóljon azonnal” beállításhoz tartozik; az Android megköveteli, amíg a vonal nyitva van. (2.9.9)

## Telefonok kezelése: minden telefon saját kulccsal és jogokkal (2.5.7)

- **Minden telefon külön:** a *Beállítások → Telefonos távirányító* felsorolja az összes párosított telefont névvel, eszközzel, azzal, hogy mikor és melyik úton járt itt utoljára. Mindegyik átnevezhető és egyenként kijelentkeztethető, a többi párosítva marad.
- **Jogok:** telefononként Csak nézés, Irányítás vagy Rendszergazda. Csak rendszergazda telefon kezelheti a többit. A PC minden egyes kérésnél ellenőrzi a jogokat; az alkalmazás csupán elrejti, ami nem megengedett.
- **A kijelentkeztetett kint van, útközben is:** minden telefonnak saját kulcsa van a PC-hez és a Cloudflare-postafiókhoz. Eddig egy új kód nem zárta ki a régi telefonokat a postafiókból. A PC megkér, hogy egy régebbi postafiókot állíts be még egyszer; a telefonok ebből semmit sem vesznek észre.
- **Nem kell újra párosítani:** a már párosított telefonok ugyanúgy mennek tovább, és az új alkalmazással maguktól elhozzák a kulcsukat. Egy kijelentkeztetett telefon ezt kedvesen megmondja, és felajánlja az újbóli párosítást.
- **Ablak nélkül is:** a `steam-idle phones` ugyanezt teszi a parancssorban, egy rendszergazda telefon pedig a telefonos alkalmazásban.

## A program beállításai a telefonon (2.9.8)

- **A PC-s program szinte minden kapcsolója, száma és választása a telefonon is megvan:** itt: *Beállítások → A program beállításai*, ugyanazokkal az oldalakkal, mint az ablakban. Amit módosítasz, az a PC-n azonnal érvényes, otthon és útközben is.
- **Keresés görgetés helyett:** egyetlen keresés végigmegy minden oldalon. Minden beállítás mutatja, mit csinál és mi az ajánlott, és egy koppintás visszahozza az ajánlottat.
- **Te döntöd el, ki teheti:** a „Csak nézés” jogú telefonok csak néznek. *Az „Irányítás” jogú telefonok módosíthassák a program beállításait* kapcsoló kikapcsolható. A hozzáférésről, bejelentkezésekről és más szolgáltatásokról szóló oldalakhoz mindig rendszergazda telefon kell.
- **Továbbra is csak a PC-n:** a táblázatok, bejelentkezések, gombok, a dizájn és néhány dolog, amellyel kizárhatnád magad. Jelszavak és kulcsok soha nem utaznak, a telefon csak azt látja, hogy van-e eltárolva. Lépésről lépésre több is jön majd.

## Az eszköz neve (2.7.3)

- **Nincs több névtelen „iPhone”:** a PC most magától mutatja a pontos típust, például „iPhone 17 Pro”. A már párosított telefonok akkor jelentik, amikor legközelebb elérik a PC-t, senkinek sem kell újra párosítania.
- **A név az iPhone beállításaiból:** az Apple elrejti az alkalmazások elől. A Parancsok alkalmazás kiolvashatja és átadhatja: a telefonos alkalmazásban a *Beállítások → Az eszköz neve* mutatja a négy lépést. Automatizálással magától naprakész marad.
- **Vagy egy saját név:** ugyanitt beírhatsz egyet, vagy mindig a típust mutathatod. A PC-n adott név az első.

### Az androidos telefonok megmutatják a modelljüket (2.8.7)

- **„Galaxy S24 Ultra” az „SM-S928B” helyett:** a telefonok listájában egy androidos telefon most magától azon a modellnéven jelenik meg, amelyen árulják. Az alkalmazás több mint 12 000 telefont és táblagépet hoz magával a Google nyilvános eszközlistájából, semmit sem keres az interneten.
- **Te döntesz:** *Az alkalmazás beállításai → Az eszköz neve* felajánlja a modellt (ajánlott), az Android beállításaiban szereplő nevet vagy egy sajátot. A PC-n adott név az első.
- **A gyártó elöl, ha szeretnéd:** egy új kapcsoló a „Pixel 8”-ból „Google Pixel 8”-at, az „iPhone 17 Pro”-ból „Apple iPhone 17 Pro”-t csinál. Androidon és iPhone-on is megvan, és eleinte ki van kapcsolva.
- **Nem kell újra párosítani:** a már párosított telefonok akkor jelentik, amikor legközelebb elérik a PC-t. Mostantól az új nevet vagy az új Android-verziót is jelentik.
- **iPhone: a gyártó kapcsolója szem előtt:** „A gyártó megjelenítése a modell előtt” most közvetlenül *Az alkalmazás beállításai* között van, nem csak „Az eszköz neve” mögött. Ha a telefonod saját néven szerepel, a kapcsoló megmondja, hogy most semmit sem változtat. Az Android is szól erről. (2.9.3)

## Üzenetküldő a PC és a telefonok között, végpontok közötti titkosítással (2.5.8)

- **Írjatok egymásnak:** az új *Üzenetküldő* oldal a PC-ről a telefonra és vissza küld üzeneteket. Több telefonnál egyéni csevegések és csoportok is vannak, telefonról telefonra is. Otthon Wi-Fi-n, útközben a saját Cloudflare-postafiókodon át.
- **Végpontok között titkosítva:** a küldő eszköz minden üzenetet lezár, és csak a címzettek tudják kinyitni. Sem a Cloudflare, sem – két telefon között – a középen álló PC nem tudja elolvasni. A régi kulcsokat rendszeresen eldobja, és egy kijelentkeztetett telefon nem kap új üzeneteket.
- **Szigorúan titkos:** takard el az üzeneteket, amíg valaki rájuk nem koppint, semmisüljenek meg olvasás után, vessetek össze egy 60 jegyű biztonsági számot, vagy semmisíts meg mindent egyetlen gombbal.
- **Te döntesz:** mit árul el egy értesítés, lássák-e mások, hogy elolvastál valamit, meddig maradjanak meg az üzenetek, és milyen gyakran változzanak a kulcsok. Az alkalmazásban a „Mi van védve” megmondja, mi biztonságos, és mi nem.

**Mi van védve**

- Minden üzenetet a küldő eszköz pecsétel le, és csak a fogadó eszközökön nyílik ki (HPKE, X25519 és AES-256, Ed25519 aláírással). Sem a Cloudflare nem tudja elolvasni, sem – két telefon között – a közbülső PC.
- A PC látja, ki kinek, mikor és nagyjából mennyit ír. A Cloudflare csak annyit lát, hogy valami áthalad.
- A levélkulcsok rendszeresen cserélődnek, és a régiek megsemmisülnek. Amit ma valaki rögzít, azt néhány hét múlva már nem lehet kinyitni, még ellopott eszközzel sem.
- Nincs védve: a feloldott vagy fertőzött eszköz, a képernyőképek, és ha valaki a vállad fölött néz. Amíg nem hasonlítod össze a biztonsági számot, az első kulcs bizalmi alapon számít. A jövő kvantumszámítógépei kinyithatják a rögzített leveleket.
- Ha minden eszközön azonosak a beállítások, a részt vevők megmondják egymásnak a beállításaikat, lepecsételve, mint minden üzenetet. Senki sem vesz részt az adott eszközön adott igen nélkül. Aki részt vesz, a többiekét is módosíthatja, például hogy mikor törlődnek a régi üzenetek.
- Ezt az üzenetküldőt egyetlen külső szakértő sem vizsgálta meg. Valódi indítókódokhoz kérlek, továbbra is a vörös telefont használd.

**Üzenetküldő: ugyanazok a beállítások minden eszközön (2.9.5)**

- **Egy kapcsoló, és minden eszköz egyetért:** kapcsold be az „Azonos beállítások minden eszközön” lehetőséget az üzenetküldő beállításaiban. Ha az egyik eszközön módosítasz valamit, például azt, meddig maradjanak meg az üzenetek, a PC-n és minden részt vevő telefonon megváltozik, a kettesben folytatott és a csoportos csevegésekben egyaránt.
- **Egyszer kérdez, aztán soha többé:** minden más eszköz egyszer megmutatja a kérdést, és semmi sem változik ott, amíg igent nem mondasz. Utána magától megy, útközben is. Egy kikapcsolt eszköz akkor zárkózik fel, amikor legközelebb újra kapcsolatban van.
- **A csoportoknál is:** minden részt vevő eszközről átnevezhetsz egy csoportot, és módosíthatod a tagjait, nem csak arról, amelyik létrehozta.
- **Te döntöd el, mi közös:** az „Amit ez az eszköz megoszt a többivel” alatt minden eszköz megtarthat magának egyes beállításokat, vagy bármikor kiléphet. A beállítások ugyanúgy lezárva utaznak, mint minden üzenet. Minden eszközön ez a verzió kell.

**Ugyanazok a beállítások minden eszközön, nem csak az üzenetküldőben (2.9.7)**

- **Egy változtatás, és mindenhol érvényes:** az „Azonos beállítások minden eszközön” most saját oldalt kapott a PC és a telefonok beállításaiban. Az üzenetküldőn kívül ide tartozik az is, miről kapsz értesítést, a napló, a ping, a változásnapló, a frissítések, a PC-hez vezető út és még több. A PC azokkal a beállításokkal vesz részt, amelyek a telefonokkal közösek.
- **Ami minden eszközön saját marad:** a dizájn, a színek, a szövegméretek, a bejelentkezések, a kulcsok és a mappák soha nem kerülnek megosztásra. „A többi beállításból megosztva” alatt minden eszköz egész témákat is kihagyhat.
- **Már be van kapcsolva?** Akkor minden eszköz még egyszer megkérdezi, hogy a többi beállítás is csatlakozhat-e. Amíg igent nem mondasz, csak az üzenetküldő közös. Minden eszközön ez a verzió kell.

## iPhone-alkalmazás Liquid Glass kinézettel (1.4.2)

- Az 1.4.2 óta az iPhone-alkalmazás natív (SwiftUI). **iOS 26-on** az Apple *Liquid Glass* kinézetével rajzolódik, iOS 17–18-on tejüveggel. Telepítsd a `…-iOS-unsigned.ipa` fájlt Sideloadlyval, mint eddig; a párosított PC-id megmaradnak.
- A **Beállítások → Dizájn** alatt választasz kinézetet (automatikus, Liquid Glass, tejüveg, tömör kártyák), tiszta vagy szokásos üveget, kiemelőszínt, hátteret (sarki fény, színátmenet, játékborító, egyszínű), sötét/világos módot és rezgést. A **Speciális** kinyitja a sarkok lekerekítését, a térközöket, az átfolyást, a lapsávot és az állapotsávot (iOS 26), a borítókat, a gyűrűt vagy sávot, a frissítési időközt, a napló méretét és a *kérdezzen rá leállítás előtt* lehetőséget. Az ajánlott értékek meg vannak jelölve.
- Az alkalmazás ikonja a kezdőképernyőt követi: világos, sötét, színezett, iOS 26-on átlátszó vagy színezett üveg. Az iOS 17-nél régebbi iPhone-ok a klasszikus Flutter-változatot használhatják (`…-iOS-Flutter-classic.ipa` a v2.4.9, az utolsó ilyen verzió All-Files ZIP fájljában).

## iPhone-alkalmazás minden részlettel és új dizájnnal (2.0.5)

- **Minden kártya megnyílik:** a játékidőnek, a teljesítményeknek, a Free Packagesnek, a könyvtárnak, az összes órának, a botlódrótnak és a Steam-eseményeknek is saját oldala van. Minden játéknak szintén, árral, végigjátszási idővel, ProtonDB-vel és a teljesítményeivel. A titkosak takarva maradnak, amíg rájuk nem koppintasz. Az androidos alkalmazásban ugyanezek az oldalak vannak.
- **Új kinézet az iOS 27-hez:** a borítók alulról telnek meg színnel, amíg el nem érik a célt, a nagy számok egy pillantásra elárulják, mi történik, a kártyák és gombok pedig Liquid Glassból vannak. A régebbi iPhone-ok iOS 17-től tejüveget kapnak.
- **Az alkalmazáson kívül is:** élő tevékenység a zárolási képernyőn és a Dynamic Islandben, widgetek, kapcsolók a Vezérlőközpontban, Siri és Parancsok, meg rezgés. Minden kikapcsolható vagy módosítható a beállításokban.
- **Őszinte megjegyzés:** Sideloadlyval telepítve a widgetek valószínűleg számok helyett csak egy megjegyzést mutatnak, mert az aláíratlan fájlból hiányzik az Apple engedélye a közös mappához. Az extrák eddig csak az Apple szimulátorában futottak, igazi iPhone-on nem.

## iPhone-alkalmazás: név, demó és AltStore (2.0.6)

- **Új név az iPhone-on:** az alkalmazás neve mostantól *Idle Remote*. Nem a Valve hivatalos terméke. A PC-s program és az androidos alkalmazás megtartja a nevét, a párosított PC-id pedig megmaradnak.
- **Próbáld ki PC nélkül:** *A demó kipróbálása* a kezdőképernyőn vagy a *Névjegy* alatt minden oldalt megnyit egy kitalált PC-vel és kitalált játékokkal. Egy sáv ezt jelzi, semmi sem megy a Steamhez, és egy másodperc egy percnek számít.
- **A TestFlight és az AltStore PAL elő van készítve, de még nem nyitott.** Ezekhez fizetős Apple-fiók kell, és az, hogy az Apple minden verziót ellenőrizzen. Addig telepítsd Sideloadlyval, mint eddig. Az AltStore PAL csak az EU-ban, Japánban és Brazíliában érhető el.

## Értesítések – egyenesen a telefonos alkalmazásból (2.3.7)

- **Android: azonnal, második alkalmazás nélkül:** a telefonos alkalmazás saját vonalat tart a PC-hez, otthon közvetlenül, útközben a saját postafiókodon át. Az Android ehhez egy kis néma üzenetet mutat, amelyet elrejthetsz. Te választod ki, miről szóljon.
- **iPhone: előkészítve, nem kész:** az igazi push értesítéshez fizetős Apple fejlesztői fiók és egy kulcs kell a saját Cloudflare-postafiókodban. Addig az iOS dönti el, mikor nézhet rá az alkalmazás, így egy üzenet késhet.
- **Próbagomb:** a PC-n és a telefonos alkalmazásban. Az ntfy alkalmazás másik útként megmarad, de már nincs rá szükség.
- **Ha használod a postafiókot:** állítsd be még egyszer a PC-n, és az üzenetek útközben is azonnal megérkeznek. A telefonok párosítva maradnak.

**A mobilalkalmazás jelzi az új verziókat (4.0.2)**

- **A telefon szól, ha megjelent egy új verzió:** az értesítés megnevezi a verziót, és egy sorban elmondja, mi az újdonság, az alkalmazás nyelvén. Koppintásra megnyílik a változásnapló.
- **Nincs újabb értesítésáradat:** az első verzióról azonnal szól, minden, ami a következő hat órában megjelenik, együtt, egyetlen értesítésben érkezik. Lehet naponta egyszer, mindegyikről külön vagy egyáltalán nem is.
- **Android és iPhone:** mindkét alkalmazás tudja. Az Apple push szolgáltatása nélkül az iOS dönti el, mikor nézhet utána az iPhone, ezért ott az értesítés órákkal később is érkezhet. Az alkalmazás ezt a kapcsoló mellett meg is mondja.
- **A verziót a számítógéped találja meg:** az asztali alkalmazás továbbítja, amint készen vannak a fájlok, akkor is, ha épp most frissítette magát. Ehhez ott be kell kapcsolni a frissítések keresését.

**Értesítések: egy üzenet 29 helyett, és rendezettebb beállítások (2.9.6)**

- **Egy üzenet 29 helyett:** az új ingyenes csomagokat és az elkészült játékokat összegyűjti, és együtt érkeznek, például „29 új ingyenes csomag érkezett 💸”, alatta az első nevekkel. Most már azok a csomagok is számítanak, amelyeket a program a megjelenésükkor magától ad hozzá.
- **Előbb a mi, aztán a mikor:** a telefonos alkalmazás értesítési oldala most ebben a sorrendben kérdezi meg, miről szeretnél hallani és mikor: amint nyugalom van, rögzített időközönként, naponta egyszer vagy azonnal. A „Mikor” a PC minden telefonjára érvényes, és a telefonon meg a PC-n is módosítható.
- **A levélszemét barátainak:** továbbra is kérhető minden csomagról külön üzenet, így: „Azonnal, minden egyes darabról (sok üzenet)”. Csak már nem ez az alapbeállítás.
- **Az ntfy hátrébb került:** a külön alkalmazás össze van csukva, és érthetőbb a magyarázata. Androidon senkinek sincs rá szüksége, a telefonos alkalmazás magától szól. Csak az iPhone-on segít, ha az üzeneteknek azonnal meg kell érkezniük.

## Leküldéses értesítések a telefonra (1.8.8)

Akkor is eléri a telefont, ha a telefonos alkalmazás be van zárva, vagy nem vagy otthon. Az üzeneteket az ingyenes ntfy alkalmazás mutatja. A kiszolgálóján mennek át, amely elolvashatja őket, és látja ennek a PC-nek az internetcímét.

1. Telepítsd a telefonra az ingyenes ntfy alkalmazást (App Store vagy Google Play).
2. Koppints ott a + jelre, és írd be a lenti csatornanevet.
3. Küldj egy próbát.

- **Így működik:** az Apple nem enged push értesítést a Sideloadlyval telepített alkalmazásoknak, ezért az üzeneteket az ingyenes *ntfy* alkalmazás fogadja (iPhone és Android). Kapcsold be, írd be egyszer az ntfy-be a privát csatornát, és küldj egy próbát.
- **Riasztás, ha a PC elnémul:** ha a PC lefagy, vagy elmegy az áram vagy az internet, a telefon 30 perc múlva jelez (állítható). A riasztás készen vár a kiszolgálón, és a PC addig tolja maga előtt, amíg él.
- **A telefonról is:** a telefonos alkalmazásokban új rész van, amely bekapcsolja a push értesítést, megmutatja és másolja a csatornát, és próbát küld.
- **Te döntesz:** alapból ki van kapcsolva, mert az üzenetek az ntfy kiszolgálóján mennek át. Beállítható, miről szóljon, a csendes órák, az összegyűjtés, a fontosság, a napi korlát, saját kiszolgáló és még több, ablak nélkül, kiszolgálómódban is.
- Az ntfy.sh internetcímenként és naponta korlátozott számú üzenetet enged. VPN mögött idegenekkel osztozol rajta. Egy ingyenes ntfy-fiókkal és a tokenjével saját kereted van.

## Jóreggelt-jelentés (1.9.6)

Egy rövid üzenet minden reggel: hány óra jött össze az utolsó jelentés óta, új ingyenes játékok, teljesítmények és hibák. Ami idegen leküldéses kiszolgálón át jut a telefonodra, abban csak számok vannak, hacsak nem engedélyezed ott a játékneveket.

- **Minden reggel a telefonodon:** hány óra jött össze az utolsó jelentés óta, és mely játékoknál, új ingyenes játékok, teljesítmények, hibák, és hogy mi fut most. A jelentés a telefonos alkalmazásba érkezik, és ntfy-n át is, ha a push üzenetek be vannak kapcsolva.
- **Semmi sem számít kétszer:** a program megjegyzi a könyvtárad pillanatképét, és másnap reggel összeveti. A közbeeső leállítások, szünetek és frissítések semmit sem változtatnak rajta.
- **Keveset visz ki az otthonodból:** ami az ntfy kiszolgálóján átmegy, az csak számokat tartalmaz. Játéknevek csak akkor kerülnek oda, ha te magad bekapcsolod.
- **Te döntesz:** időpont és napok, mi legyen benne, hány név, milyen későn jöhet még, ha a PC ki volt kapcsolva, és ne jöjjön üzenet, ha semmi sem történt. Egy gomb bármikor megmutatja a jelentést.

## Steam-bejelentkezés a telefonnal (2.0.3)

Ha a Free Packageshez új bejelentkezés kell, a telefonos alkalmazásban egy koppintás elindítja. A PC megmutat egy QR-kódot, te beolvasod a hivatalos Steam alkalmazással, és ott jóváhagyod. Jelszó nem megy át ezen a programon. A titkosított telefonos távirányító kell hozzá.

- **Indítás a telefonon, beolvasás a PC-nél:** ha a Steam-bejelentkezés lejárt, a telefonos alkalmazás megmutatja, melyik PC kérdez. Egy koppintás, és az a PC QR-kódot mutat; te beolvasod és jóváhagyod a hivatalos Steam alkalmazásban, a Free Packages pedig ott folytatja, ahol megállt.
- **A jelszavad a Steamnél marad:** soha nem megy át ezen a programon. A hivatkozás csak a telefonodhoz vezető titkosított kapcsolaton utazik, ntfy-n át soha, és a naplóba sem kerül be. Csak akkor hagyd jóvá, ha épp te magad koppintottál.
- **Magától megújul:** a PC a jóváhagyott bejelentkezést AES-256 titkosítással őrzi, és böngésző nélkül újítja meg. Ez kikapcsolható, és beállítható a telefonra küldött üzenet, a várakozási idő és a Steam által mutatott név is.
- **Őszinte megjegyzés:** a hivatkozás lekérését a Steamtől élesben próbáltuk ki. Mindent, ami a jóváhagyás után jön, eddig csak utánzott Steammel.

## Steam Deck (1.9.2)

A [Decky Loaderhez](https://decky.xyz/) készült bővítmény Játék módban mutatja a pörgetés állapotát. A Deck csak néz és parancsokat ad; maga a pörgetés továbbra is a PC-n történik.

1. **Decky beszerzése:** telepítsd a Decky Loadert Asztali módban, ha még nincs meg.
2. **A bővítmény letöltése:** még mindig Asztali módban töltsd le a kiadásból a `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` fájlt. Ne csomagold ki.
3. **Telepítés:** vissza Játék módban nyomd meg a **…** gombot → Decky (csatlakozó ikon) → fogaskerék. A *General* alatt kapcsold be a *Developer mode* lehetőséget, aztán válaszd ezt: *Developer → Install Plugin from ZIP File → Browse*.
4. **Párosítás:** kapcsold be a PC-n a telefonos távirányítót. A bővítményben válaszd a *Keresés az otthoni hálózaton* gombot, vagy írd be a címet, vesd össze az ujjlenyomatot a PC-n láthatóval, és írd be a 8 karakteres kódot.

- **Ezt mutatja:** játékidő, teljesítmények és Free Packages előrehaladással és hátralévő idővel, a most futó játékok, és hogy miért szünetel valami. Egy pont az ikonon egy pillantásra megmutatja: zöld = fut, sárga = vár, szürke = ki, piros = a PC nem érhető el.
- **Üzenetek:** cél elérve, minden kész, csomagok hozzáadva, leállt; továbbiak a *Beállítások* alatt, további lehetőségek a *Speciális* alatt.
- **Biztonság:** ugyanaz a titkosítás, tanúsítvány-ellenőrzés és egyszeri kódok, mint a telefonos alkalmazásban. A párosítás a Decken egy olyan fájlban van, amelyet csak a Deck felhasználója olvashat; maga a fájl nincs titkosítva. Egy *Új kód* vagy új jelszó a PC-n kizárja az elveszett Decket.
- **Frissítések:** a Decky a ZIP fájlból telepített bővítményeket nem frissíti magától. Telepítsd ugyanígy az új ZIP-et; a párosításod megmarad.
- **Őszintén:** eddig valódi Steam Deck nélkül lett kipróbálva. Meglepetés leginkább a kontrolleres kijelölésnél, a képernyő-billentyűzetnél és az alvó módnál jöhet.

## Útközben

### Telefonos távirányító útközben (VPN nélkül) (2.1.6)

Érd el ezt a PC-t bárhonnan. A telefon és a PC egy postafióknál találkozik a saját ingyenes Cloudflare-fiókodban. A Cloudflare csak lepecsételt leveleket visz: titkosítva vannak, és csak ennek a PC-nek és a párosított telefonjaidnak van kulcsuk hozzájuk.

1. Hozz létre egy ingyenes fiókot a Cloudflare-nél (vagy használd a meglévőt).
2. Nyisd meg a token oldalát. Ott már minden ki van töltve: „Continue to summary”, aztán „Create Token”, és másold ki.
3. Illeszd be ide, és végezd el a beállítást. A program egyszer használja a tokent, és nem őrzi meg.
4. Utána párosítsd a telefonodat a QR-kóddal. Egyszer elég, otthonra és útközbenre is.

- **Érd el a PC-det bárhonnan:** a telefon és a PC egy kis postafióknál találkozik a saját ingyenes Cloudflare-fiókodban. Egyszer kell beállítani néhány kattintással a Beállításokban, a Telefonos távirányító csoportban. A telefonos alkalmazások maguktól megtanulják az utat, amikor legközelebb otthon megnyitod őket, új QR-kód nélkül. Otthon továbbra is közvetlenül a PC-vel beszélnek.
- **Senki sem olvas bele:** minden üzenetet AES-256 zár le, mielőtt elhagyja a PC-t vagy a telefont. A Cloudflare csak lezárt borítékokat szállít. A routereden nem nyílik port, és te döntöd el, hogy a telefon útközben irányíthat-e, bejelentkezhet-e a Steambe és láthatja-e a naplót, vagy csak nézhet.
- **Igazi iPhone-on kipróbálva:** a Cloudflare-en át vezető út mobilneten működik, még akkor is, ha a PC és a telefon külön-külön saját VPN-ben van (Proton VPN). A VPN mindkét eszközön bekapcsolva maradhat.
- **Egy kártya kettő helyett:** a Wi-Fi otthonra és a Cloudflare útközbenre most együtt áll, egyszerűbb magyarázatokkal. Amint a postafiók be van állítva, a beállítás lépései eltűnnek.
- **A cím marad:** a QR-kódban lévő címet megjegyzi. Másikat csak akkor használ, ha megerősíted. A már párosított telefonokat ez nem érinti.
- **Melyik utat használja?** A kártya mutatja, hogy a telefonod most Wi-Fi-n, Tailscale-en vagy Cloudflare-en át csatlakozik-e, vagy mikor járt itt utoljára. Mindhárom PC-s ablakban.
- Ezt általában hagyd így. Másik cím csak a Tailscale-hez vagy egy második hálózathoz kell, és a program rákérdez, mielőtt megváltozna. A Cloudflare azért nincs ebben a listában, mert azt az utat a telefon magától megtalálja. (2.2.3)

### Telefon párosítása bárhonnan (2.7.2)

- **Nem kell otthoni hálózat:** a *Beállítások → Telefonos távirányító → Otthon és útközben* QR-kódot mutat. Olvasd be a telefonos alkalmazással, mobiladattal, másik Wi-Fi-n vagy bekapcsolt VPN-nel. Eddig a telefonnak egyszer ugyanazon a Wi-Fi-n kellett lennie.
- **Meghívó, nem mesterkulcs:** a QR-kód egyetlen telefont enged be, 10 percig, és semmi másra nem képes. Mindkét szám beállítható. A közös párosítókód nincs benne. A telefon rögtön saját kulcsot kap, így ugyanúgy adhatsz neki jogokat és kijelentkeztetheted, mint bármelyik másikat.
- **A VPN-t a nevén nevezi:** ha a PC nem válaszol, és VPN van bekapcsolva, a telefonos alkalmazás most ezt mondja meg, és azt is, mi segít, nem csak annyit, hogy nem érhető el.
- **Mi kell hozzá:** a postafiók a saját Cloudflare-fiókodban. A PC szól, ha a tiéd túl régi, és még egyszer be kell állítani.

### Egy telefon behozhat egy másikat (2.8.8)

- **Senkinek sem kell a PC-nél lennie:** egy rendszergazda telefon QR-kódot mutat itt: *Telefonok kezelése → Másik telefon párosítása*. A másik telefon beolvassa, vagy hivatkozásként elküldöd. Bárhonnan működik, a saját Cloudflare-postafiókodon át.
- **Te döntöd el, mit tehet az új:** csak nézés vagy irányítás, meddig érvényes a QR-kód, és hány telefont enged be. Rendszergazdát soha nem csinál belőle; ezt utána a listában teheted meg. Ha a meghívó telefon elveszíti a rendszergazdai jogát, a QR-kódja azonnal érvénytelen.
- **Mi kell hozzá:** ez a verzió a PC-n és a rendszergazda telefonon, meg a postafiók. Az új telefonon a 2.7.2-es vagy újabb verzió kell.

### Telefonlista: milyen régi az Android biztonsági frissítése? (2.9.4)

- **Egy androidos telefon valódi kora:** a Pixelek mindig csak annyit mondanak, hogy „Android 17”, nagy frissítések után is. A PC-n a párosított telefonok listája most a biztonsági frissítés dátumát is mutatja. A telefonos alkalmazás csak a PC-dnek küldi el, és minden frissítés után újra.
- **A lemaradt telefonok kitűnnek:** ha a frissítés több mint 90 napos, ⚠ jelenik meg mellette. Beállíthatod a napok számát („Az ennyi napnál régebbi biztonsági frissítések megjelölése”), vagy kikapcsolhatod a dátumot („A biztonsági frissítés dátumának megjelenítése az Android-telefonoknál”), mindkettőt itt: *Telefonos távirányító → Speciális*. Ehhez a telefonon is ez a verzió kell.

### A másik út: Tailscale (VPN)

Telepítsd a [Tailscale-t](https://tailscale.com/) a PC-re és a telefonra, és használd a *Tailscale* jelölésű címet (100.x.x.x). Ne nyiss portot az útválasztódon.

**A Proton VPN és társai itt nem segítenek:** ezek az internetre viszik a telefonodat, nem a saját eszközeidhez, és az Android egyszerre csak egy VPN-t futtat. A Tailscale (magáncélra ingyenes) közvetlenül és titkosítva köti össze a saját eszközeidet.

Fejlesztőknek: az API leírása a [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md) fájlban van.

## Kis ünneplés, ha az összes játékidőd eléri a célt, a PC-n és a telefonon (3.0.7)

- **20 000 óra csak egyszer van az életben:** ha az összes játékidőd elér egy célt, a PC és a telefonos alkalmazás szól. Minden célt pontosan egyszer ünnepel, újraindítás után is. Ha legfeljebb 7 nappal e frissítés előtt érted el, az ünneplést bepótolja.
- **Nem áll az utadba:** egy kis üzenet „Kép megjelenítése” gombbal, semmi több. Vár, amíg te magad játszol, éjszaka pedig reggelig.
- **Kép, amelyet megoszthatsz:** az óráid, a megszakítás nélküli napok, a dátum és a játékok száma, fekvő, négyzetes vagy álló formában. A PC-n elmented vagy másolod, a telefonon megosztod. Addig az eszközödön marad. Az összes elért cél az *Elért célok* alatt van.
