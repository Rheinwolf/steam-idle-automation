# GYIK és hibaelhárítás

## Kérdések

**Kitilthatnak?**
Igen, ez előfordulhat. A [Steam Előfizetői Szerződés](https://store.steampowered.com/subscriber_agreement/) 4. pontja tiltja az automatizált programokat, és példaként a megtévesztő játékidőt említi. A Valve ezért korlátozhat vagy megszüntethet egy fiókot, akár figyelmeztetés nélkül is. Egyes játékoknak saját szabályaik is lehetnek. A programot ezért csak a **saját** fiókoddal használd, és **soha ne csalásellenes védelemmel ellátott játékokkal**: ott kitiltás lehet a vége. A teljesítmények feloldása alapból ki van kapcsolva.

**Telepítve kell lennie a játéknak?**
Nem. Csak *egy* telepített játék hasznos, mert a `steam_api64.dll` fájlját kölcsönveszi, és a 0.7.3 óta már ez sem kell (a Steam saját `steamclient64.dll` fájlja).

**Játszhatok közben rendesen?**
Igen. A 0.7.2 óta a pörgetés szünetel, amíg te magad játszol. A Steam a barátoknak „játszik” jelzéssel mutathatja a pörgetett játékot. Az 1.5.2 óta akkor is szünetel, ha másik eszközön játszol, például Steam Decken.

**Használhatok több Steam-fiókot?**
Igen, az 1.5.9 óta: a *Beállítások → Steam-fiókok* jelszó nélkül vált azok között a fiókok között, amelyekre a Steam már emlékszik. Egyszerre csak egy fiók van bejelentkezve, így egyszerre csak egy pörög.

**Miért 30 játék, és miért nem több?**
A Steam fiókonként egyszerre 32-t enged. A 30 helyet hagy neked.

**Bekapcsolva kell maradnia a PC-nek?**
Igen, a játékidő csak addig számít, amíg a program fut. Bármikor leállíthatod és folytathatod, az előrehaladás mentve van.

**A PC-s Flutter-program véget ért**
Az utolsó verziója a v2.2.8, és [saját oldalán](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) elérhető marad. A telepített példány tovább működik, de nem kap több frissítést. A beállítások és az előrehaladás közösek: telepítsd az ebben a kiadásban lévő programot, és folytasd. A telefonos alkalmazások maradnak, és minden kiadással jönnek.

**Hová tűnt a program, amikor bezártam?**
Ha az ablak X gombja úgy van beállítva, hogy a program az óra mellett fusson tovább, akkor tovább pörget, és kis ikonként ül a tálca jobb alsó értesítési területén (talán a ^ nyíl mögött). Kattints rá az áttekintésért, a menüből pedig újra megnyithatod az ablakot, vagy választhatod a *Kilépés* pontot. Módosítás: *Beállítások → Extrák*.

**Hibát / biztonsági problémát találtam.**
Hibák: írj nekünk, lásd [Segítség és kapcsolat](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/hu/SUPPORT.md). Biztonsági problémák: jelentsd őket bizalmasan, lásd a [biztonsági szabályzatot](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/hu/SECURITY.md).

**Megkérdezhetem Claude-ot, a ChatGPT-t vagy más MI-t arról, hol tart?**
Igen: *Beállítások → MI-asszisztensek (MCP)*, lásd [MI-asszisztensek](hu-AI-Assistants).

**Milyen nyelveken beszél a program?**
A Python-program 17 nyelven beszél: angol, német, francia, spanyol, olasz, portugál (Brazília), holland, lengyel, orosz, ukrán, török, japán, kínai (egyszerűsített és hagyományos), koreai, arab és hindi (1.4.0). Ha a *Beállítások* alatt a nyelv automatikus, a Windows megjelenítési nyelvét követi, és angolt használ, ha az a nyelv hiányzik. A módosítás újraindítás után érvényes. **Bármikor meggondolhatod magad:** a „Beállítások → Nyelvek → Nyelvek kezelése” alatt egy kattintással további nyelveket tölthetsz le, vagy eltávolíthatod, ami nem kell, új Setup és rendszergazda nélkül. A kiválasztott, de hiányzó nyelvet a program magától letölti; ez kikapcsolható. (3.6.0) **35 nyelv 17 helyett:** a program most Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা és اردو nyelven is beszél. Az androidos és iPhone-os alkalmazás és a böngészőbővítmény is, és minden nyelvnek saját README-je van. (3.6.3) **Dobd be, és ott van:** tegyél egy nyelvi fájlt a `languages` vagy egy betűtípust a `fonts` mappába, és a következő indítás után kiválaszthatod. Töröld, és eltűnik. Semmi mást nem kell módosítani. (3.6.5)

## Problémák

| Probléma | Megoldás |
|---|---|
| Két élő tevékenység az iPhone-on, az egyik befagyott | Nyissa meg egyszer az alkalmazást, és a régi eltűnik. (3.9.9) |
| Hiányzó kártyák megvétele: ismeretlen ár | A PC mostantól apránként beolvassa az összes megfelelő szett árát, akár nyitva van a telefon, akár nem. Elég lassan kérdezi a Steamet, ezért egy hosszú lista néhány óráig tart. Újraindítás után ott folytatja, ahol abbahagyta. (3.9.8) |
| Az ablak nem mozgatható egy monitor bekapcsolása után | Körülbelül három másodperc múlva magától visszajön. Ha nem: Esc, majd Windows + balra nyíl. (3.9.4) |
| Az ablak az egész képernyőt elfoglalja | **Kilépés a teljes képernyőből**: vissza az ablakhoz: ez a gomb, F11, Esc, dupla kattintás a címsorra, vagy húzd el a címsort. (3.7.7) |
| A próba semmit sem mutat a Steamben | Fut a Steam, és be vagy jelentkezve? Ugyanaz a Windows-felhasználó? Nézd meg a 📜 Napló lapot. |
| „Steam init failed” (3-as kilépési kód) | A Steam nem fut, vagy ez a játék elutasítja (néhány játék ilyen). Kimarad. |
| DLL-probléma (2-es kilépési kód) | Nem található a Steam `steamclient64.dll` fájlja → ellenőrizd a Steam mappáját a Beállításokban, vagy állítsd a `steam_library` értékét `game` értékre, és telepíts egy kis Steam-játékot. |
| Csak ~600 játék az összes helyett | Frissíts a 0.5.4-re vagy újabbra (a Steam új, darabolt appinfo fájljai). A teljes pontossághoz adj meg API-kulcsot. |
| A játékidők túl soknak látszanak | Csak a kijelzés volt hibás, a 0.7.9-ben javítva. A Steam saját száma a helyes. |
| Free Packages: elérte a korlátot | A Steam korlátja (≈30 90 percenként). A program magától vár. |
| Free Packages: HTTP 403 | A csomag le van tiltva a fiókodnál/régiódban; kimarad. Ha *mind* hibázik: jelentkezz be újra. |
| A bejelentkezési ablak azonnal bezárul | Edge-/Chrome-frissítés; próbáld újra, vagy használj másik böngészőt. |
| Az ablak lefagy a *Frissítés keresése* közben (Python, 1.2.5–1.4.3) | Az 1.4.4-ben javítva. Telepítsd egyszer az 1.4.4-et a kiadási oldal windowsos Setupjával (ne a frissítési ablakból). |
| A Steam-profil ellenőrzése újra meg újra a könyvtáramnál kezdődik | Az 1.4.6-ban javítva: a válaszok legalább 7 napig frissek maradnak. A témák és beállítások között a gyorsítótár és a Steam-katalógus ③ része mindkét szakaszt mutatja. |
| Túl magas teljesítményszám futás közben (Python, 2.1.7-ig) | A 2.1.8-ban javítva. A hibás szám csak a kijelzőn volt, semmi sem oldódott fel pluszban. |
| Az alkalmazásadatok gyorsítótárában csak néhány tucat bejegyzés van | Ez normális: csak szükség szerint telik, ingyenes csomagok begyűjtésekor, azoknál az alkalmazásoknál, amelyekre a Steam-katalógus nem tud válaszolni. |
| A telefon nem tud csatlakozni | Ugyanaz a Wi-Fi? A tűzfal engedi? Be van kapcsolva a távirányító? Jó a cím (nem 127.0.0.1)? Útközben: a Cloudflare-en át (VPN nélkül) / Tailscale. |
| A böngésző a tanúsítványra figyelmeztet | Ez várható (saját készítésű tanúsítvány). Lépj tovább egyszer. |
| A Defender / SmartScreen / vírusirtó figyelmeztet („Trojan”, „Wacatac”) | Téves riasztás: a programnak nincs kódaláírása, és PyInstallerrel van csomagolva. Csak a hivatalos kiadási oldalról töltsd le, és vesd össze az ott látható SHA-256 értéket. Aztán a Windows biztonsági alkalmazásában válaszd az *Engedélyezés* lehetőséget, és jelentsd itt: [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „az alkalmazás sérült” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Naplók

📜 Napló lap → a naplófájl megnyitása. Állítsd a szintet *Minden* értékre (`debug_log_level: all`), hogy minden lépést láss. A titkok maguktól rejtve vannak, így naplórészleteket is küldhetsz, lásd [Segítség és kapcsolat](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/hu/SUPPORT.md).
