# Első lépések

## Az első indítás 4 lépésben

1. **Indítsd el a Steamet**, és jelentkezz be.
2. **Indítsd el a Steam Idle Automationt.** A fiókodat magától megtalálja (`loginusers.vdf`), a könyvtárad pedig a Steam helyi gyorsítótárából töltődik be, API-kulcs nem kell hozzá.
3. **Próba:** kattints a **Teszt (2 perc)** gombra. A Steam-barátlistádon most azt kell látnod, hogy a Spacewarral játszol (AppID 480, a Valve ingyenes tesztjátéka). Ha igen, minden működik.
4. **Indítás:** válaszd a ⏱ **Játékidő** vagy a 🏆 **Teljesítmények** lapot, és kattints az **▶ Indítás** gombra.

Az ablakot bármikor bezárhatod. A futó játékok rendesen leállnak, a következő indítás pedig ott folytatja, ahol abbahagytad.

## Beállítási segéd: lépésről lépésre a legfontosabb beállításokon át (2.9.1)

- **Az első indításkor** egyszerre egy kérdést tesz fel, kilenc rövid lépésben: nyelv, Steam-fiók, játékidő, megjelenés, telefon, MI, képek, és hogy mit tegyen az ablak bezárása. A jó javaslatok már ki vannak választva, vagy „ajánlott” jelzésük van.
- **Semmi sem kötelező:** a „Kihagyás” bármikor bezárja, és később minden módosítható a beállításokban. Akik már használják a programot, azokat nem zavarja. A beállításokban az „Általános” alatt bármikor újra megtalálod.

## A lapok

| Lap | Mi van ott |
|---|---|
| 📊 Áttekintés | a játékidő és a teljesítmények listái, előrehaladás, hátralévő idő, indítás/leállítás |
| 🎁 Free Packages | ingyenes csomagok keresése és begyűjtése, kívánságlista, kulcsok |
| ⚙ Beállítások | minden, ami állítható, és az eszközök (játékállások, lemezterület, gyűjtemények …) |
| 📜 Napló | mit csinál éppen a program, naplófájl, naplókorlátok |

## API-kulccsal vagy nélküle?

| | kulcs nélkül (helyi) | kulccsal *(ajánlott)* |
|---|---|---|
| Beállítás | nincs | ingyenes kulcs, 1 perc |
| Privát profil | működik | a *játékadatoknak* nyilvánosnak kell lenniük |
| Játékidők | az ezen a PC-n szinkronizáltak | pontos felhős játékidők az összes PC-ről |
| Teljesítményszámok | csak azok a játékok, amelyeket a Steam eltárolt | minden játék, egyszerre |
| Pörgetés / feloldás | ugyanaz | ugyanaz |

**Így szerzel kulcsot:** nyisd meg a <https://steamcommunity.com/dev/apikey> oldalt, jelentkezz be, a tartományhoz írd be, hogy `localhost`, pipáld be a négyzetet, és kattints a **Register** gombra. Másold a 32 karakteres kulcsot a *Beállítások → API-kulcs* mezőbe, és kattints a **Mentés** gombra. A 17 számjegyű SteamID64-edet magától kitölti.

> 🔐 Bánj a kulccsal úgy, mint egy jelszóval: soha ne tedd csevegésbe vagy képernyőképre.

## Jó kezdő beállítások

- **Célzott játékidő:** hány órát érjen el minden játék (például 26). Az ennél többel rendelkező játékok kimaradnak.
- **Játékok egyszerre:** legfeljebb 30 (a Steam fiókonként 32-t enged; a program 2-t szabadon hagy neked).
- **Kizárási lista:** hagyd benne a csalásvédelmes játékokat.

Minden mező részletei: [Beállítások leírása](hu-Settings-Reference).

## Élő csomó az áttekintésen (4.0.0)

- **Egy pillantás megmutatja, mi fut:** minden futó játék egy fénypont, amely az acélszálakon vándorol, narancssárga az órákért, kék a teljesítményekért. Zöld pont van úton, amíg ingyenes csomagok kerülnek a fiókba. Amíg fut valami, maga a csomó is ringatózik a térben; ha semmi sem fut, hideg acélként áll, és nem használ számítási teljesítményt.
- **Az újdonság fényként érkezik:** minden új teljesítmény kék fénygyűrűt küld végig az egész csomón, minden új ingyenes csomag zöldet.
- **Te döntesz:** a beállításokban a „Dizájn” alatt a csomó mozoghat, állhat vagy ki is kapcsolható. Kis ablakban a „Most fut” csempére kerül, így a lista egyetlen sort sem veszít.

## Az új ablak simán fut (2.0.7)

- **Dizájnok és oldalak:** egy új dizájn már nem fagyasztja le az ablakot. Ami látszik, azonnal megváltozik, a többi követi. Az oldalak és menük lassú animáció nélkül nyílnak meg, a nagy beállításcsoportok pedig részletekben épülnek fel.
- **Futófény:** egy lassú üstökös most egyenletesen siklik, nem rángatózva mozog.
- **Listák:** minden futó játék zöld. Az üres helyre kattintva megszűnik a kijelölés, és a kijelölés a játékán marad, ha a lista rövidebb vagy hosszabb lesz. Az Enter megnyitja a kijelölt játékot, a játék menüje megmondja, ha nincs licenc, és az AppID másolását visszajelzi.
