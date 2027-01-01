# Parancssor és kiszolgálómód ⌨️

Indíts, állíts le és figyelj mindent begépelt parancsokkal, vagy hagyd a programot ablak nélkül futni, például egy otthoni kiszolgálón. Ott a Steamnek futnia kell, bejelentkezve. Csak ez a számítógép és a te felhasználói fiókod használhatja.

Gondolj az ablakra úgy, mint egy autó műszerfalára. A parancssor a távirányítós kulcs, a kiszolgálómód pedig ugyanaz a motor műszerfal nélkül.

> Csak a Python-program (az 1.5.5 óta), Windowson, macOS-en és Linuxon. Ugyanazokat a beállításokat és ugyanazt az előrehaladást használja, mint az ablak.

## Hol van a parancs?

A *Beállítások → Parancssor és kiszolgálómód* mutatja a te gépedre illő pontos sort. Általában:

| | Parancs |
|---|---|
| Windows (a program mappájában) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (forráskódból) | `python -m steam_idle.cli status` |

## Parancsok

| Parancs | Mit csinál |
|---|---|
| `steam-idle status` | megmutatja, mi fut, hol tart, és mikor lesz kész |
| `steam-idle start playtime` | elindítja a játékidőt |
| `steam-idle start achievements --yes` | elindítja a teljesítmények feloldását, csak `--yes` kapcsolóval |
| `steam-idle stop` | leállít egy funkciót vagy mindent |
| `steam-idle game 220` | elindít egyetlen játékot, vagy leállítja, ha fut |
| `steam-idle slots 10` | egyszerre 10 játékot pörget |
| `steam-idle list` | felsorolja a játékokat; így is: `running`, `open`, `done`, `checked` |
| `steam-idle log` | megmutatja a legutóbbi naplósorokat |
| `steam-idle remote on` | bekapcsolja a telefonos távirányítót, mutatja a címet, a kódot és a QR-kódot |
| `steam-idle relay show` | telefonos távirányító útközben: így is: `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-kód, amely bárhonnan párosít egy telefont (`--no-qr`: csak a hivatkozás) |
| `steam-idle notify-test` | próbaüzenet a Discordra, a Telegramra, a Home Assistantnek vagy a saját címedre (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | felsorolja a párosított telefonokat; egyesével így is: `role`, `rename` és `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | felsorolja a beállításokat, vagy módosít egyet |
| `steam-idle check` | ellenőrzi a Steamet, a bejelentkezést és az adatmappát |
| `steam-idle quit` | befejezi a kiszolgálómódot, és tisztán bezárja a játékait |

A `--json` szkripteknek való választ ír ki, a `--help` minden parancsot elmagyaráz.

## Kilépési kódok szkriptekhez

| Kód | Jelentés |
|---|---|
| 0 | kész |
| 1 | visszautasítva, vagy hiba történt |
| 2 | hibás parancs |
| 3 | sem az ablak, sem a kiszolgálómód nem fut |
| 4 | a Steam nincs ott, vagy senki sincs bejelentkezve |
| 5 | a program már fut |

## Kiszolgálómód: egyáltalán nincs ablak

A Steamnek nyitva kell lennie ezen a gépen, bejelentkezve. Aztán:

```bash
steam-idle serve playtime
```

Minden más a beállításokból jön; a `steam-idle serve --help` felsorolja az egyetlen futásra szóló lehetőségeket. Ha a Steam bezárul vagy kijelentkezik, a kiszolgáló szünetet tart, és utána magától folytatja. A *Ctrl+C* vagy a `steam-idle quit` tisztán befejezi.

A `steam-idle serve playtime --playlist "Name"` a neve alapján indít el egy lejátszási listát. A `paid` csak fizetős játékokat vesz, a `library` az egész könyvtárat. (2.0.8) A `free` csak ingyenes játékokat vesz, a `free-first` és a `paid-first` egyik fajtát a másik után. A `touch` minden játékot néhány percig játszik. (3.0.3)

Magától induljon Linuxon: mentsd ezt `~/.config/systemd/user/steam-idle.service` néven, majd futtasd: `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Töltsd le a [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) fájlt, és indítsd el: `docker compose up -d`.
2. A `docker compose logs` megmutatja a böngészőablak jelszavát.
3. Nyisd meg a `http://localhost:6080/vnc.html` címet, fogadd el a Steam telepítését, és jelentkezz be te magad, az „Emlékezz rám” bepipálásával. A program ezeket a lépéseket soha nem teszi meg helyetted, és a jelszavadat soha nem látja.
4. Innentől magától működik. Nézd meg: `docker compose exec steam-idle steam-idle status`.
5. Frissítés: `docker compose pull && docker compose up -d`. A Steam, a bejelentkezés és az előrehaladás a kötetben marad.

## Mi nem működik

- **Valódi fiókkal nem próbáltuk ki:** az indítás, a Steam ablaka, a bejelentkezési oldal és a tiszta leállítás ki van próbálva a konténerben. A bejelentkezés és az ottani pörgetés nincs, mert a fejlesztők próbagépén nincs Steam-fiók.
- Steam nélkül semmi sem működik: magának a Steamnek kell futnia, bejelentkezve, kiszolgálón is. Néha a Steam új bejelentkezést kér, ilyenkor megint a 3. lépés következik.
- A Free Packages és a játékkártyák az ablakot igénylik, mert a böngészőben történő bejelentkezést használják.
- A lemezképhez x86-64-es processzor kell. Raspberry Pi nem tudja futtatni.
- A Steam saját homokozót épít, ezért a konténernek `seccomp=unconfined` kell (Ubuntu 24.04-en `apparmor=unconfined` is). Ez kicsit vékonyabbá teszi a konténer falait.

## Biztonság

- Csak ez a számítógép és a te felhasználói fiókod használhatja a parancssort.
- A teljesítmények feloldásához minden alkalommal `--yes` kell, és a beállításokban teljesen meg is tiltható.
- Soha ne nyisd meg a 6080-as portot az internet felé: aki bejut, a Steam-fiókod előtt ül. Másik számítógépről használd ezt: `ssh -L 6080:localhost:6080 user@server`.
- A kulcsok és jelszavak soha nem látszanak. A `steam-idle config set KEY --stdin` paranccsal add meg őket, így nem kerülnek a parancselőzményekbe.
