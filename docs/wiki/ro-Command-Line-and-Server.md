# Linie de comandă și mod server ⌨️

Pornește, oprește și urmărește totul scriind comenzi sau lasă programul să ruleze fără fereastră, de exemplu pe un server de acasă. Steam trebuie să ruleze acolo și să fie autentificat. Doar acest computer și contul tău de utilizator îl pot folosi.

Gândește-te la fereastră ca la bordul unei mașini. Linia de comandă este telecomanda de la cheie, iar modul server este același motor fără bord.

> Doar programul Python (din 1.5.5), pe Windows, macOS și Linux. Folosește aceleași setări și același progres ca fereastra.

## Unde este comanda?

*Setări → Linie de comandă și mod server* arată rândul exact pentru calculatorul tău. În general:

| | Comandă |
|---|---|
| Windows (în folderul programului) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (din codul sursă) | `python -m steam_idle.cli status` |

## Comenzi

| Comandă | Ce face |
|---|---|
| `steam-idle status` | arată ce rulează, cât de departe este și când va fi gata |
| `steam-idle start playtime` | pornește timpul de joc |
| `steam-idle start achievements --yes` | pornește deblocarea realizărilor, doar cu `--yes` |
| `steam-idle stop` | oprește o funcție sau totul |
| `steam-idle game 220` | pornește un singur joc sau îl oprește când rulează |
| `steam-idle slots 10` | ține în idle 10 jocuri deodată |
| `steam-idle list` | listează jocurile; și `running`, `open`, `done`, `checked` |
| `steam-idle log` | arată ultimele rânduri din jurnal |
| `steam-idle remote on` | pornește telecomanda de pe telefon, arată adresa, codul și codul QR |
| `steam-idle relay show` | telecomanda de pe telefon pe drum: și `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | cod QR care asociază un telefon de oriunde (`--no-qr`: doar linkul) |
| `steam-idle notify-test` | mesaj de probă spre Discord, Telegram, Home Assistant sau adresa ta (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | listează telefoanele asociate; și `role`, `rename` și `remove` pentru unul singur |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | listează setările sau schimbă una |
| `steam-idle check` | verifică Steam, conectarea și folderul de date |
| `steam-idle quit` | încheie modul server și îi închide curat jocurile |

`--json` scrie răspunsul pentru scripturi, `--help` explică fiecare comandă.

## Coduri de ieșire pentru scripturi

| Cod | Înțeles |
|---|---|
| 0 | gata |
| 1 | refuzat sau a apărut o eroare |
| 2 | comandă greșită |
| 3 | nu rulează nici fereastra, nici modul server |
| 4 | Steam nu este acolo sau nimeni nu este conectat |
| 5 | programul rulează deja |

## Modul server: fără nicio fereastră

Steam trebuie să fie deschis și conectat pe acest calculator. Apoi:

```bash
steam-idle serve playtime
```

Tot restul vine din setări; `steam-idle serve --help` listează opțiunile pentru o singură rulare. Dacă Steam se închide sau se deconectează, serverul ia pauză și continuă singur după aceea. *Ctrl+C* sau `steam-idle quit` îl încheie curat.

`steam-idle serve playtime --playlist "Name"` pornește o listă de jocuri după numele ei. `paid` ia doar jocurile plătite, `library` toată biblioteca. (2.0.8) `free` ia doar jocurile gratuite, `free-first` și `paid-first` un fel după celălalt. `touch` joacă fiecare joc câteva minute. (3.0.3)

Pornire de la sine pe Linux: salvează asta ca `~/.config/systemd/user/steam-idle.service`, apoi rulează `systemctl --user enable --now steam-idle`.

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

1. Descarcă [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) și pornește-l cu `docker compose up -d`.
2. `docker compose logs` arată parola ferestrei de browser.
3. Deschide `http://localhost:6080/vnc.html`, acceptă instalarea Steam și conectează-te tu însuți, cu „Ține-mă minte”. Programul nu face niciodată acești pași pentru tine și nu îți vede niciodată parola.
4. De acum merge singur. Uită-te cu `docker compose exec steam-idle steam-idle status`.
5. Actualizare: `docker compose pull && docker compose up -d`. Steam, conectarea și progresul rămân în volum.

## Ce nu funcționează

- **Netestat cu un cont adevărat:** pornirea, fereastra Steam, pagina de conectare și oprirea curată sunt testate în container. Conectarea și idle-ul de acolo nu, pentru că pe calculatorul de teste al dezvoltatorilor nu există un cont Steam.
- Fără Steam nu merge nimic: Steam însuși trebuie să ruleze și să fie conectat, și pe un server. Uneori Steam vrea o conectare nouă, atunci pasul 3 este din nou la rând.
- Pachetele gratuite și cartonașele de schimb au nevoie de fereastră, pentru că folosesc o conectare în browser.
- Imaginea are nevoie de un procesor x86-64. Un Raspberry Pi nu o poate rula.
- Steam își construiește propria cutie de nisip, așa că containerul are nevoie de `seccomp=unconfined` (pe Ubuntu 24.04 și de `apparmor=unconfined`). Asta face pereții containerului puțin mai subțiri.

## Siguranță

- Doar acest calculator și contul tău de utilizator pot folosi linia de comandă.
- Deblocarea realizărilor cere `--yes` de fiecare dată și poate fi interzisă complet în setări.
- Nu deschide niciodată portul 6080 spre internet: cine intră stă în fața contului tău Steam. De pe alt calculator folosește `ssh -L 6080:localhost:6080 user@server`.
- Cheile și parolele nu sunt arătate niciodată. Introdu una cu `steam-idle config set KEY --stdin`, ca să nu ajungă în istoricul comenzilor.
