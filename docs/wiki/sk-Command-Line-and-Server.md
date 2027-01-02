# Príkazový riadok a režim servera ⌨️

Všetko spúšťajte, zastavujte a sledujte písaním príkazov, alebo nechajte program bežať bez okna, napríklad na domácom serveri. Steam tam musí bežať a byť prihlásený. Používať to môže len tento počítač a váš používateľský účet.

Predstavte si okno ako palubnú dosku auta. Príkazový riadok je diaľkový kľúč a režim servera je ten istý motor bez palubnej dosky.

> Len program v Pythone (od verzie 1.5.5), Windows, macOS a Linux. Používa rovnaké nastavenia a rovnaký postup ako okno.

## Kde je príkaz?

*Nastavenia → Príkazový riadok a režim servera* ukazuje presný riadok pre váš počítač. Vo všeobecnosti:

| | Príkaz |
|---|---|
| Windows (v priečinku programu) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (zo zdrojového kódu) | `python -m steam_idle.cli status` |

## Príkazy

| Príkaz | Čo to urobí |
|---|---|
| `steam-idle status` | ukáže, čo beží, ako ďaleko to je a kedy to bude hotové |
| `steam-idle start playtime` | spustí herný čas |
| `steam-idle start achievements --yes` | spustí odomykanie achievementov, len s `--yes` |
| `steam-idle stop` | zastaví jednu funkciu alebo všetko |
| `steam-idle game 220` | spustí jednu hru, alebo ju zastaví, ak beží |
| `steam-idle slots 10` | idluje 10 hier naraz |
| `steam-idle list` | vypíše hry; aj `running`, `open`, `done`, `checked` |
| `steam-idle log` | ukáže najnovšie riadky protokolu |
| `steam-idle remote on` | zapne ovládanie z telefónu, ukáže adresu, kód a QR kód |
| `steam-idle relay show` | ovládanie z telefónu na cestách: aj `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR kód, ktorý spáruje telefón odkiaľkoľvek (`--no-qr`: len odkaz) |
| `steam-idle notify-test` | skúšobná správa na Discord, Telegram, Home Assistant alebo na vlastnú adresu (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | vypíše spárované telefóny; aj `role`, `rename` a `remove` pre jeden z nich |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | vypíše nastavenia alebo jedno zmení |
| `steam-idle check` | skontroluje Steam, prihlásenie a priečinok s údajmi |
| `steam-idle quit` | ukončí režim servera a čisto zatvorí jeho hry |

`--json` vypíše odpoveď pre skripty, `--help` vysvetlí každý príkaz.

## Návratové kódy pre skripty

| Kód | Význam |
|---|---|
| 0 | hotové |
| 1 | odmietnuté alebo nastala chyba |
| 2 | nesprávny príkaz |
| 3 | nebeží okno ani režim servera |
| 4 | Steam tu nie je alebo nikto nie je prihlásený |
| 5 | program už beží |

## Režim servera: úplne bez okna

Steam musí byť na tomto počítači otvorený a prihlásený. Potom:

```bash
steam-idle serve playtime
```

Všetko ostatné prichádza z nastavení; `steam-idle serve --help` vypíše možnosti pre jeden beh. Ak sa Steam zatvorí alebo odhlási, server sa pozastaví a potom pokračuje sám. *Ctrl+C* alebo `steam-idle quit` ho čisto ukončí.

`steam-idle serve playtime --playlist "Name"` spustí playlist podľa názvu. `paid` berie len platené hry, `library` celú knižnicu. (2.0.8) `free` berie len bezplatné hry, `free-first` a `paid-first` jeden druh po druhom. `touch` hrá každú hru pár minút. (3.0.3)

Automatické spustenie v Linuxe: uložte toto ako `~/.config/systemd/user/steam-idle.service` a potom spustite `systemctl --user enable --now steam-idle`.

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

1. Stiahnite [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) a spustite ho cez `docker compose up -d`.
2. `docker compose logs` ukáže heslo k oknu v prehliadači.
3. Otvorte `http://localhost:6080/vnc.html`, súhlaste s inštaláciou Steamu a sami sa prihláste, s voľbou „Zapamätať si ma“. Program tieto kroky nikdy neurobí za vás a vaše heslo nikdy neuvidí.
4. Odteraz to funguje samo. Pozriete sa cez `docker compose exec steam-idle steam-idle status`.
5. Aktualizácia: `docker compose pull && docker compose up -d`. Steam, prihlásenie aj postup zostanú v zväzku.

## Čo nefunguje

- **Nevyskúšané so skutočným účtom:** štart, okno Steamu, prihlasovacia stránka a čisté zastavenie sú v kontajneri vyskúšané. Prihlásenie a idlovanie tam nie, lebo testovací počítač vývojárov nemá účet Steam.
- Bez Steamu nefunguje nič: Steam sám musí bežať a byť prihlásený, aj na serveri. Niekedy chce Steam nové prihlásenie, vtedy treba zopakovať krok 3.
- Bezplatné balíky a zberateľské karty potrebujú okno, lebo používajú prihlásenie v prehliadači.
- Obraz potrebuje procesor x86-64. Na Raspberry Pi nepobeží.
- Steam si stavia vlastný sandbox, preto kontajner potrebuje `seccomp=unconfined` (v Ubuntu 24.04 aj `apparmor=unconfined`). Steny kontajnera sú tým o niečo tenšie.

## Bezpečnosť

- Príkazový riadok môže používať len tento počítač a váš používateľský účet.
- Odomykanie achievementov potrebuje zakaždým `--yes` a dá sa v nastaveniach úplne zakázať.
- Port 6080 nikdy neotvárajte do internetu: kto sa dostane dnu, sedí pred vaším účtom Steam. Z iného počítača použite `ssh -L 6080:localhost:6080 user@server`.
- Kľúče a heslá sa nikdy neukazujú. Zadajte ich cez `steam-idle config set KEY --stdin`, aby neskončili v histórii príkazov.
