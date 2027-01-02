# Käsurida ja serverirežiim ⌨️

Käivitage, peatage ja jälgige kõike käske kirjutades või laske programmil ilma aknata töötada, näiteks koduserveris. Steam peab seal töötama ja olema sisse logitud. Seda saab kasutada ainult see arvuti ja teie kasutajakonto.

Mõelge aknast kui auto armatuurlauast. Käsurida on puldivõti ja serverirežiim on sama mootor ilma armatuurlauata.

> Ainult Pythoni programm (alates 1.5.5), Windows, macOS ja Linux. See kasutab samu sätteid ja sama edenemist nagu aken.

## Kus käsk on?

*Sätted → Käsurida ja serverirežiim* näitab teie arvuti jaoks täpset rida. Üldiselt:

| | Käsk |
|---|---|
| Windows (programmi kaustas) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (lähtekoodist) | `python -m steam_idle.cli status` |

## Käsud

| Käsk | Mida see teeb |
|---|---|
| `steam-idle status` | näitab, mis käib, kui kaugel see on ja millal valmis saab |
| `steam-idle start playtime` | käivitab mänguaja |
| `steam-idle start achievements --yes` | alustab saavutuste avamist, ainult koos `--yes` valikuga |
| `steam-idle stop` | peatab ühe funktsiooni või kõik |
| `steam-idle game 220` | käivitab ühe mängu või peatab selle, kui see käib |
| `steam-idle slots 10` | idleb 10 mängu korraga |
| `steam-idle list` | loetleb mängud; ka `running`, `open`, `done`, `checked` |
| `steam-idle log` | näitab logi viimaseid ridu |
| `steam-idle remote on` | lülitab telefoni kaugjuhtimise sisse, näitab aadressi, koodi ja QR-koodi |
| `steam-idle relay show` | telefoni kaugjuhtimine teel olles; ka `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-kood, mis seob telefoni ükskõik kust (`--no-qr`: ainult link) |
| `steam-idle notify-test` | prooviteade Discordi, Telegrami, Home Assistanti või teie enda aadressile (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | loetleb seotud telefonid; ka `role`, `rename` ja `remove` ühe telefoni jaoks |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | loetleb sätted või muudab üht |
| `steam-idle check` | kontrollib Steami, sisselogimist ja andmekausta |
| `steam-idle quit` | lõpetab serverirežiimi ja suleb selle mängud puhtalt |

`--json` väljastab vastuse skriptidele, `--help` selgitab iga käsku.

## Väljumiskoodid skriptidele

| Kood | Tähendus |
|---|---|
| 0 | valmis |
| 1 | keelduti või tekkis viga |
| 2 | vale käsk |
| 3 | ei aken ega serverirežiim käi |
| 4 | Steami pole või keegi pole sisse logitud |
| 5 | programm juba käib |

## Serverirežiim: üldse ilma aknata

Steam peab selles arvutis olema lahti ja sisse logitud. Siis:

```bash
steam-idle serve playtime
```

Kõik muu tuleb sätetest; `steam-idle serve --help` loetleb valikud ühe käituse jaoks. Kui Steam sulgub või logib välja, teeb server pausi ja jätkab pärast ise. *Ctrl+C* või `steam-idle quit` lõpetab selle puhtalt.

`steam-idle serve playtime --playlist "Name"` käivitab esitusloendi nime järgi. `paid` võtab ainult tasulised mängud, `library` kogu teegi. (2.0.8) `free` võtab ainult tasuta mängud, `free-first` ja `paid-first` ühe liigi teise järel. `touch` mängib iga mängu paar minutit. (3.0.3)

Automaatne käivitumine Linuxis: salvestage see failina `~/.config/systemd/user/steam-idle.service` ja käivitage siis `systemctl --user enable --now steam-idle`.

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

1. Laadige alla [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) ja käivitage see käsuga `docker compose up -d`.
2. `docker compose logs` näitab brauseriakna parooli.
3. Avage `http://localhost:6080/vnc.html`, nõustuge Steami installimisega ja logige ise sisse, märkides „Remember me“. Programm ei tee neid samme kunagi teie eest ega näe kunagi teie parooli.
4. Edaspidi töötab see ise. Vaadake käsuga `docker compose exec steam-idle steam-idle status`.
5. Värskendamine: `docker compose pull && docker compose up -d`. Steam, sisselogimine ja edenemine jäävad andmeköitesse.

## Mis ei tööta

- **Päris kontoga proovimata:** käivitumine, Steami aken, sisselogimisleht ja puhas peatamine on konteineris proovitud. Sisselogimine ja idlemine seal mitte, sest arendajate testmasinas pole Steami kontot.
- Ilma Steamita ei tööta midagi: Steam ise peab käima ja olema sisse logitud, ka serveris. Mõnikord tahab Steam uut sisselogimist, siis on 3. samm jälle käes.
- Tasuta paketid ja kogumiskaardid vajavad akent, sest need kasutavad brauseris sisselogimist.
- Tõmmis vajab x86-64 protsessorit. Raspberry Pi ei saa seda käitada.
- Steam ehitab endale oma liivakasti, seepärast vajab konteiner valikut `seccomp=unconfined` (Ubuntu 24.04-s ka `apparmor=unconfined`). See teeb konteineri seinad veidi õhemaks.

## Ohutus

- Käsurida saavad kasutada ainult see arvuti ja teie kasutajakonto.
- Saavutuste avamine vajab iga kord valikut `--yes` ja selle saab sätetes täielikult keelata.
- Ärge avage porti 6080 kunagi internetti: kes sisse pääseb, istub teie Steami konto ees. Teisest arvutist kasutage käsku `ssh -L 6080:localhost:6080 user@server`.
- Võtmeid ja paroole ei näidata kunagi. Sisestage need käsuga `steam-idle config set KEY --stdin`, siis ei jää need käskude ajalukku.
