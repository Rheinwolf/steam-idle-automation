# Naredbeni redak i način poslužitelja ⌨️

Pokreći, zaustavljaj i prati sve upisivanjem naredbi ili pusti program da radi bez prozora, na primjer na kućnom poslužitelju. Steam ondje mora raditi i biti prijavljen. Koristiti ga mogu samo ovo računalo i tvoj korisnički račun.

Zamisli prozor kao kontrolnu ploču automobila. Naredbeni redak je daljinski ključ, a način poslužitelja isti motor bez kontrolne ploče.

> Samo Python program (od verzije 1.5.5), Windows, macOS i Linux. Koristi iste postavke i isti napredak kao prozor.

## Gdje je naredba?

*Postavke → Naredbeni redak i način poslužitelja* pokazuje točan redak za tvoje računalo. Općenito:

| | Naredba |
|---|---|
| Windows (u mapi programa) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (iz izvornog koda) | `python -m steam_idle.cli status` |

## Naredbe

| Naredba | Što radi |
|---|---|
| `steam-idle status` | pokazuje što radi, dokle je stiglo i kad će biti gotovo |
| `steam-idle start playtime` | pokreće vrijeme igranja |
| `steam-idle start achievements --yes` | pokreće otključavanje postignuća, samo uz `--yes` |
| `steam-idle stop` | zaustavlja jednu funkciju ili sve |
| `steam-idle game 220` | pokreće jednu igru ili je zaustavlja ako radi |
| `steam-idle slots 10` | idla 10 igara istodobno |
| `steam-idle list` | navodi igre; također `running`, `open`, `done`, `checked` |
| `steam-idle log` | pokazuje zadnje retke zapisnika |
| `steam-idle remote on` | uključuje telefonski daljinski upravljač, pokazuje adresu, kod i QR kod |
| `steam-idle relay show` | telefonski daljinski upravljač u pokretu: također `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR kod koji uparuje telefon s bilo kojeg mjesta (`--no-qr`: samo poveznica) |
| `steam-idle notify-test` | probna poruka na Discord, Telegram, Home Assistant ili vlastitu adresu (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | navodi uparene telefone; također `role`, `rename` i `remove` za pojedini |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | navodi postavke ili mijenja jednu |
| `steam-idle check` | provjerava Steam, prijavu i mapu s podacima |
| `steam-idle quit` | završava način poslužitelja i uredno zatvara njegove igre |

`--json` ispisuje odgovor za skripte, `--help` objašnjava svaku naredbu.

## Izlazni kodovi za skripte

| Kod | Značenje |
|---|---|
| 0 | gotovo |
| 1 | odbijeno ili je došlo do pogreške |
| 2 | pogrešna naredba |
| 3 | ne radi ni prozor ni način poslužitelja |
| 4 | Steama nema ili nitko nije prijavljen |
| 5 | program već radi |

## Način poslužitelja: potpuno bez prozora

Steam mora biti otvoren i prijavljen na ovom računalu. Zatim:

```bash
steam-idle serve playtime
```

Sve ostalo dolazi iz postavki; `steam-idle serve --help` navodi opcije za pojedini prolaz. Ako se Steam zatvori ili odjavi, poslužitelj pauzira i poslije sam nastavlja. *Ctrl+C* ili `steam-idle quit` uredno ga završava.

`steam-idle serve playtime --playlist "Name"` pokreće popis za idlanje prema nazivu. `paid` uzima samo plaćene igre, `library` cijelu biblioteku. (2.0.8) `free` uzima samo besplatne igre, `free-first` i `paid-first` jednu vrstu za drugom. `touch` svaku igru igra nekoliko minuta. (3.0.3)

Automatsko pokretanje na Linuxu: spremi ovo kao `~/.config/systemd/user/steam-idle.service`, zatim pokreni `systemctl --user enable --now steam-idle`.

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

1. Preuzmi [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) i pokreni ga s `docker compose up -d`.
2. `docker compose logs` pokazuje lozinku prozora u pregledniku.
3. Otvori `http://localhost:6080/vnc.html`, pristani na instalaciju Steama i osobno se prijavi, uz „Zapamti me”. Program te korake nikad ne radi umjesto tebe i nikad ne vidi tvoju lozinku.
4. Odsad radi samo. Pogledaj s `docker compose exec steam-idle steam-idle status`.
5. Ažuriranje: `docker compose pull && docker compose up -d`. Steam, prijava i napredak ostaju u volumenu.

## Što ne radi

- **Nije isprobano s pravim računom:** pokretanje, prozor Steama, stranica za prijavu i uredno zaustavljanje isprobani su u kontejneru. Prijava i idlanje ondje nisu, jer računalo za testiranje nema Steam račun.
- Bez Steama ništa ne radi: sam Steam mora raditi i biti prijavljen, i na poslužitelju. Steam ponekad želi novu prijavu, i tada ponovno slijedi 3. korak.
- Besplatnim paketima i kolekcionarskim karticama treba prozor jer koriste prijavu u pregledniku.
- Slika treba procesor x86-64. Raspberry Pi je ne može pokrenuti.
- Steam gradi vlastiti zaštićeni prostor, pa kontejner treba `seccomp=unconfined` (na Ubuntuu 24.04 i `apparmor=unconfined`). Zbog toga su zidovi kontejnera malo tanji.

## Sigurnost

- Naredbeni redak može koristiti samo ovo računalo i tvoj korisnički račun.
- Otključavanje postignuća svaki put treba `--yes` i može se potpuno zabraniti u postavkama.
- Nikad ne otvaraj port 6080 prema internetu: tko uđe, sjedi pred tvojim Steam računom. S drugog računala koristi `ssh -L 6080:localhost:6080 user@server`.
- Ključevi i lozinke nikad se ne prikazuju. Unesi ih s `steam-idle config set KEY --stdin`, pa ne završe u povijesti naredbi.
