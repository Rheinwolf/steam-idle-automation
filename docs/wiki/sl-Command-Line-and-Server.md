# Ukazna vrstica in strežniški način ⌨️

Vse zaganjajte, ustavljajte in opazujte z vtipkanimi ukazi ali pa naj program teče brez okna, na primer na domačem strežniku. Steam mora tam teči in biti prijavljen. Uporabljata ga lahko samo ta računalnik in vaš uporabniški račun.

Okno si predstavljajte kot armaturno ploščo avtomobila. Ukazna vrstica je daljinski ključ, strežniški način pa isti motor brez armaturne plošče.

> Samo program Python (od 1.5.5), Windows, macOS in Linux. Uporablja iste nastavitve in isti napredek kot okno.

## Kje je ukaz?

*Nastavitve → Ukazna vrstica in strežniški način* pokaže natančno vrstico za vaš računalnik. Na splošno:

| | Ukaz |
|---|---|
| Windows (v mapi programa) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (iz izvorne kode) | `python -m steam_idle.cli status` |

## Ukazi

| Ukaz | Kaj naredi |
|---|---|
| `steam-idle status` | pokaže, kaj teče, kako daleč je in kdaj bo končano |
| `steam-idle start playtime` | zažene čas igranja |
| `steam-idle start achievements --yes` | začne odklepati dosežke, samo z `--yes` |
| `steam-idle stop` | ustavi eno funkcijo ali vse |
| `steam-idle game 220` | zažene posamezno igro ali jo ustavi, če teče |
| `steam-idle slots 10` | idla 10 iger hkrati |
| `steam-idle list` | našteje igre; tudi `running`, `open`, `done`, `checked` |
| `steam-idle log` | pokaže zadnje vrstice dnevnika |
| `steam-idle remote on` | vklopi upravljanje s telefonom, pokaže naslov, kodo in kodo QR |
| `steam-idle relay show` | upravljanje s telefonom na poti: tudi `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | koda QR, ki telefon seznani od koderkoli (`--no-qr`: samo povezava) |
| `steam-idle notify-test` | preizkusno sporočilo na Discord, Telegram, Home Assistant ali vaš naslov (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | našteje seznanjene telefone; tudi `role`, `rename` in `remove` za posameznega |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | našteje nastavitve ali spremeni eno |
| `steam-idle check` | preveri Steam, prijavo in podatkovno mapo |
| `steam-idle quit` | konča strežniški način in čisto zapre njegove igre |

`--json` odgovor izpiše za skripte, `--help` pojasni vsak ukaz.

## Izhodne kode za skripte

| Koda | Pomen |
|---|---|
| 0 | končano |
| 1 | zavrnjeno ali pa se je zgodila napaka |
| 2 | napačen ukaz |
| 3 | ne teče ne okno ne strežniški način |
| 4 | Steama ni ali pa ni nihče prijavljen |
| 5 | program že teče |

## Strežniški način: čisto brez okna

Steam mora biti na tem računalniku odprt in prijavljen. Nato:

```bash
steam-idle serve playtime
```

Vse drugo pride iz nastavitev; `steam-idle serve --help` našteje možnosti za posamezen tek. Če se Steam zapre ali odjavi, strežnik naredi premor in nato sam nadaljuje. *Ctrl+C* ali `steam-idle quit` ga čisto konča.

`steam-idle serve playtime --playlist "Name"` zažene igralni seznam po imenu. `paid` vzame samo plačljive igre, `library` vso knjižnico. (2.0.8) `free` vzame samo brezplačne igre, `free-first` in `paid-first` eno vrsto za drugo. `touch` vsako igro igra nekaj minut. (3.0.3)

Samodejni zagon v Linuxu: to shranite kot `~/.config/systemd/user/steam-idle.service` in nato zaženite `systemctl --user enable --now steam-idle`.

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

1. Prenesite [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) in ga zaženite z `docker compose up -d`.
2. `docker compose logs` pokaže geslo okna v brskalniku.
3. Odprite `http://localhost:6080/vnc.html`, soglašajte z namestitvijo Steama in se prijavite sami, z »Remember me«. Program teh korakov nikoli ne naredi namesto vas in vašega gesla nikoli ne vidi.
4. Od zdaj naprej deluje sam. Pogledate z `docker compose exec steam-idle steam-idle status`.
5. Posodobitev: `docker compose pull && docker compose up -d`. Steam, prijava in napredek ostanejo v nosilcu.

## Kaj ne deluje

- **Ni preizkušeno s pravim računom:** zagon, okno Steam, stran za prijavo in čista ustavitev so v vsebniku preizkušeni. Prijava in idlanje tam nista, ker preizkusni računalnik razvijalcev nima računa Steam.
- Brez Steama ne deluje nič: Steam sam mora teči in biti prijavljen, tudi na strežniku. Včasih Steam želi novo prijavo, takrat je spet na vrsti 3. korak.
- Brezplačni paketi in zbirateljske karte potrebujejo okno, ker uporabljajo prijavo v brskalniku.
- Slika potrebuje procesor x86-64. Raspberry Pi je ne more zagnati.
- Steam zgradi svoj peskovnik, zato vsebnik potrebuje `seccomp=unconfined` (v Ubuntuju 24.04 tudi `apparmor=unconfined`). Stene vsebnika so zato nekoliko tanjše.

## Varnost

- Ukazno vrstico lahko uporabljata samo ta računalnik in vaš uporabniški račun.
- Odklepanje dosežkov vsakič potrebuje `--yes` in ga je v nastavitvah mogoče povsem prepovedati.
- Vrat 6080 nikoli ne odpirajte v internet: kdor pride noter, sedi pred vašim računom Steam. Z drugega računalnika uporabite `ssh -L 6080:localhost:6080 user@server`.
- Ključi in gesla se nikoli ne pokažejo. Vnesete jih s `steam-idle config set KEY --stdin`, da ne ostanejo v zgodovini ukazov.
