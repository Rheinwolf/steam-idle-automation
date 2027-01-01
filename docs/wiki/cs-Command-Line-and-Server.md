# Příkazová řádka a serverový režim ⌨️

Spouštějte, zastavujte a sledujte všechno psaním příkazů, nebo nechte program běžet bez okna, například na domácím serveru. Steam tam musí běžet a být přihlášený. Používat to může jen tento počítač a váš uživatelský účet.

Představte si okno jako palubní desku auta. Příkazová řádka je dálkový klíč a serverový režim je stejný motor bez palubní desky.

> Jen program v Pythonu (od 1.5.5), Windows, macOS i Linux. Používá stejné nastavení a stejný postup jako okno.

## Kde příkaz najdu?

*Nastavení → Příkazová řádka a serverový režim* ukazuje přesný řádek pro váš počítač. Obecně:

| | Příkaz |
|---|---|
| Windows (ve složce programu) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (ze zdrojového kódu) | `python -m steam_idle.cli status` |

## Příkazy

| Příkaz | Co se stane |
|---|---|
| `steam-idle status` | ukáže, co běží, jak je to daleko a kdy to bude hotové |
| `steam-idle start playtime` | spustí herní dobu |
| `steam-idle start achievements --yes` | spustí odemykání achievementů, jen s `--yes` |
| `steam-idle stop` | zastaví jednu funkci, nebo všechno |
| `steam-idle game 220` | spustí jednu hru, nebo ji zastaví, když běží |
| `steam-idle slots 10` | idluje 10 her najednou |
| `steam-idle list` | vypíše hry; také `running`, `open`, `done`, `checked` |
| `steam-idle log` | ukáže nejnovější řádky protokolu |
| `steam-idle remote on` | zapne ovládání z telefonu, ukáže adresu, kód a QR kód |
| `steam-idle relay show` | ovládání z telefonu na cestách: také `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR kód, který spáruje telefon odkudkoli (`--no-qr`: jen odkaz) |
| `steam-idle notify-test` | zkušební zpráva do Discordu, Telegramu, Home Assistantu nebo na vlastní adresu (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | vypíše spárované telefony; také `role`, `rename` a `remove` pro jeden z nich |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | vypíše nastavení, nebo jedno změní |
| `steam-idle check` | zkontroluje Steam, přihlášení a datovou složku |
| `steam-idle quit` | ukončí serverový režim a čistě zavře jeho hry |

`--json` vypíše odpověď pro skripty, `--help` vysvětlí každý příkaz.

## Návratové kódy pro skripty

| Kód | Význam |
|---|---|
| 0 | hotovo |
| 1 | odmítnuto, nebo nastala chyba |
| 2 | špatný příkaz |
| 3 | neběží okno ani serverový režim |
| 4 | Steam tu není nebo nikdo není přihlášený |
| 5 | program už běží |

## Serverový režim: úplně bez okna

Steam musí být na tomto počítači otevřený a přihlášený. Potom:

```bash
steam-idle serve playtime
```

Všechno ostatní se bere z nastavení; `steam-idle serve --help` vypíše možnosti pro jeden běh. Když se Steam zavře nebo odhlásí, server se pozastaví a potom sám pokračuje. *Ctrl+C* nebo `steam-idle quit` ho čistě ukončí.

`steam-idle serve playtime --playlist "Name"` spustí playlist podle názvu. `paid` bere jen placené hry, `library` celou knihovnu. (2.0.8) `free` bere jen hry zdarma, `free-first` a `paid-first` jeden druh po druhém. `touch` spustí každou hru na pár minut. (3.0.3)

Automatický start v Linuxu: uložte toto jako `~/.config/systemd/user/steam-idle.service` a potom spusťte `systemctl --user enable --now steam-idle`.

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

1. Stáhněte [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) a spusťte ho pomocí `docker compose up -d`.
2. `docker compose logs` ukáže heslo k oknu prohlížeče.
3. Otevřete `http://localhost:6080/vnc.html`, odsouhlaste instalaci Steamu a sami se přihlaste, s „Zapamatovat si mě“. Tyto kroky za vás program nikdy neudělá a vaše heslo nikdy neuvidí.
4. Od té chvíle to funguje samo. Podívejte se pomocí `docker compose exec steam-idle steam-idle status`.
5. Aktualizace: `docker compose pull && docker compose up -d`. Steam, přihlášení i postup zůstávají ve svazku.

## Co nefunguje

- **Nevyzkoušeno se skutečným účtem:** start, okno Steamu, přihlašovací stránka a čisté zastavení jsou v kontejneru vyzkoušené. Přihlášení a idlování tam ne, protože zkušební počítač vývojářů nemá účet Steam.
- Bez Steamu nefunguje nic: Steam sám musí běžet a být přihlášený, i na serveru. Někdy chce Steam nové přihlášení, pak je zase na řadě krok 3.
- Free Packages a sběratelské karty potřebují okno, protože používají přihlášení v prohlížeči.
- Obraz potřebuje procesor x86-64. Na Raspberry Pi nepoběží.
- Steam si staví vlastní sandbox, takže kontejner potřebuje `seccomp=unconfined` (v Ubuntu 24.04 i `apparmor=unconfined`). Stěny kontejneru jsou tím o trochu tenčí.

## Bezpečnost

- Příkazovou řádku může používat jen tento počítač a váš uživatelský účet.
- Odemykání achievementů potřebuje pokaždé `--yes` a v nastavení ho lze úplně zakázat.
- Nikdy neotevírejte port 6080 do internetu: kdo se dostane dovnitř, sedí u vašeho účtu Steam. Z jiného počítače použijte `ssh -L 6080:localhost:6080 user@server`.
- Klíče a hesla se nikdy neukazují. Zadávejte je pomocí `steam-idle config set KEY --stdin`, aby neskončily v historii příkazů.
