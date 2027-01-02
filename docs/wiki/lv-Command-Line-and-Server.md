# Komandrinda un servera režīms ⌨️

Sāciet, apturiet un vērojiet visu, rakstot komandas, vai ļaujiet programmai darboties bez loga, piemēram, mājas serverī. Steam tur jādarbojas un jābūt pierakstītam. To var lietot tikai šis dators un jūsu lietotāja konts.

Iztēlojieties logu kā automašīnas paneli. Komandrinda ir tālvadības atslēga, bet servera režīms ir tas pats motors bez paneļa.

> Tikai Python programma (kopš 1.5.5), Windows, macOS un Linux. Tā lieto tos pašus iestatījumus un to pašu progresu, ko logs.

## Kur ir komanda?

*Iestatījumi → Komandrinda un servera režīms* rāda precīzo rindu jūsu datoram. Vispārīgi:

| | Komanda |
|---|---|
| Windows (programmas mapē) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (no pirmkoda) | `python -m steam_idle.cli status` |

## Komandas

| Komanda | Ko tas dara |
|---|---|
| `steam-idle status` | rāda, kas darbojas, cik tālu tas ir un kad būs gatavs |
| `steam-idle start playtime` | sāk spēles laiku |
| `steam-idle start achievements --yes` | sāk atbloķēt sasniegumus, tikai ar `--yes` |
| `steam-idle stop` | aptur vienu funkciju vai visu |
| `steam-idle game 220` | sāk vienu spēli vai to aptur, ja tā darbojas |
| `steam-idle slots 10` | idlo 10 spēles reizē |
| `steam-idle list` | uzskaita spēles; arī `running`, `open`, `done`, `checked` |
| `steam-idle log` | rāda jaunākās žurnāla rindas |
| `steam-idle remote on` | ieslēdz tālvadību no tālruņa, rāda adresi, kodu un QR kodu |
| `steam-idle relay show` | tālvadība no tālruņa ceļā: arī `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR kods, kas savieno tālruni no jebkurienes (`--no-qr`: tikai saite) |
| `steam-idle notify-test` | pārbaudes ziņa uz Discord, Telegram, Home Assistant vai jūsu pašu adresi (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | uzskaita savienotos tālruņus; arī `role`, `rename` un `remove` vienam tālrunim |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | uzskaita iestatījumus vai vienu maina |
| `steam-idle check` | pārbauda Steam, pierakstīšanos un datu mapi |
| `steam-idle quit` | beidz servera režīmu un tīri aizver tā spēles |

`--json` izvada atbildi skriptiem, `--help` paskaidro katru komandu.

## Izejas kodi skriptiem

| Kods | Nozīme |
|---|---|
| 0 | gatavs |
| 1 | noraidīts, vai radās kļūda |
| 2 | nepareiza komanda |
| 3 | nedarbojas ne logs, ne servera režīms |
| 4 | Steam nav, vai neviens nav pierakstījies |
| 5 | programma jau darbojas |

## Servera režīms: pavisam bez loga

Šajā datorā Steam jābūt atvērtam un pierakstītam. Tad:

```bash
steam-idle serve playtime
```

Viss pārējais nāk no iestatījumiem; `steam-idle serve --help` uzskaita opcijas vienai izpildei. Ja Steam aizveras vai izrakstās, serveris pauzē un pēc tam pats turpina. *Ctrl+C* vai `steam-idle quit` to tīri beidz.

`steam-idle serve playtime --playlist "Name"` sāk spēlēšanas sarakstu pēc tā nosaukuma. `paid` ņem tikai maksas spēles, `library` visu bibliotēku. (2.0.8) `free` ņem tikai bezmaksas spēles, `free-first` un `paid-first` vienu veidu pēc otra. `touch` katru spēli paspēlē dažas minūtes. (3.0.3)

Lai operētājsistēmā Linux sāktos pats: saglabājiet šo kā `~/.config/systemd/user/steam-idle.service`, tad izpildiet `systemctl --user enable --now steam-idle`.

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

1. Lejupielādējiet [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) un palaidiet ar `docker compose up -d`.
2. `docker compose logs` rāda pārlūka loga paroli.
3. Atveriet `http://localhost:6080/vnc.html`, piekrītiet Steam instalēšanai un pierakstieties paši, ar “Remember me”. Programma šos soļus nekad neveic jūsu vietā un jūsu paroli nekad neredz.
4. No šī brīža tas darbojas pats. Apskatiet ar `docker compose exec steam-idle steam-idle status`.
5. Atjaunināšana: `docker compose pull && docker compose up -d`. Steam, pierakstīšanās un progress paliek sējumā.

## Kas nedarbojas

- **Nav pārbaudīts ar īstu kontu:** starts, Steam logs, pierakstīšanās lapa un tīra apturēšana konteinerā ir pārbaudīti. Pierakstīšanās un idlošana tur nav, jo izstrādātāju testa datoram nav Steam konta.
- Bez Steam nedarbojas nekas: arī serverī pašam Steam jādarbojas un jābūt pierakstītam. Dažreiz Steam prasa pierakstīties no jauna, tad jāatkārto 3. solis.
- Bezmaksas pakotnēm un kolekcijas kārtīm vajag logu, jo tās lieto pierakstīšanos pārlūkā.
- Attēlam vajag x86-64 procesoru. Raspberry Pi to palaist nevar.
- Steam būvē savu smilškasti, tāpēc konteineram vajag `seccomp=unconfined` (Ubuntu 24.04 arī `apparmor=unconfined`). Konteinera sienas tāpēc kļūst mazliet plānākas.

## Drošība

- Komandrindu var lietot tikai šis dators un jūsu lietotāja konts.
- Sasniegumu atbloķēšanai katru reizi vajag `--yes`, un iestatījumos to var aizliegt pavisam.
- Nekad neatveriet portu 6080 internetam: kas tur tiek iekšā, tas sēž pie jūsu Steam konta. No cita datora lietojiet `ssh -L 6080:localhost:6080 user@server`.
- Atslēgas un paroles nekad netiek rādītas. Ievadiet tās ar `steam-idle config set KEY --stdin`, lai tās nepaliktu komandu vēsturē.
