# Komandų eilutė ir serverio režimas ⌨️

Viską paleiskite, sustabdykite ir stebėkite rašydami komandas arba leiskite programai veikti be lango, pavyzdžiui, namų serveryje. Steam ten turi veikti ir būti prisijungusi. Naudotis gali tik šis kompiuteris ir jūsų naudotojo paskyra.

Langas yra lyg automobilio prietaisų skydelis. Komandų eilutė – nuotolinis raktelis, o serverio režimas – tas pats variklis be skydelio.

> Tik Python programa (nuo 1.5.5), Windows, macOS ir Linux. Naudojami tie patys nustatymai ir ta pati pažanga kaip lange.

## Kur yra komanda?

*Nustatymai → Komandų eilutė ir serverio režimas* rodo tikslią eilutę jūsų kompiuteriui. Apskritai:

| | Komanda |
|---|---|
| Windows (programos aplanke) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (iš pirminio kodo) | `python -m steam_idle.cli status` |

## Komandos

| Komanda | Kas nutinka |
|---|---|
| `steam-idle status` | rodo, kas veikia, kiek pasistūmėjo ir kada bus baigta |
| `steam-idle start playtime` | paleidžia žaidimo laiką |
| `steam-idle start achievements --yes` | pradeda atrakinti pasiekimus, tik su `--yes` |
| `steam-idle stop` | sustabdo vieną funkciją arba viską |
| `steam-idle game 220` | paleidžia vieną žaidimą arba sustabdo, jei jis veikia |
| `steam-idle slots 10` | vienu metu idlina 10 žaidimų |
| `steam-idle list` | išvardija žaidimus; taip pat `running`, `open`, `done`, `checked` |
| `steam-idle log` | rodo naujausias žurnalo eilutes |
| `steam-idle remote on` | įjungia valdymą telefonu, rodo adresą, kodą ir QR kodą |
| `steam-idle relay show` | valdymas telefonu ne namuose: taip pat `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR kodas, susiejantis telefoną iš bet kur (`--no-qr`: tik nuoroda) |
| `steam-idle notify-test` | bandomoji žinutė į Discord, Telegram, Home Assistant ar jūsų adresą (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | išvardija susietus telefonus; vienam telefonui taip pat `role`, `rename` ir `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | išvardija nustatymus arba pakeičia vieną |
| `steam-idle check` | patikrina Steam, prisijungimą ir duomenų aplanką |
| `steam-idle quit` | baigia serverio režimą ir tvarkingai uždaro jo žaidimus |

`--json` išveda atsakymą scenarijams, `--help` paaiškina kiekvieną komandą.

## Užbaigimo kodai scenarijams

| Kodas | Reikšmė |
|---|---|
| 0 | atlikta |
| 1 | atsisakyta arba įvyko klaida |
| 2 | neteisinga komanda |
| 3 | neveikia nei langas, nei serverio režimas |
| 4 | Steam nėra arba niekas neprisijungęs |
| 5 | programa jau veikia |

## Serverio režimas: visai be lango

Steam šiame kompiuteryje turi būti atidaryta ir prisijungta. Tada:

```bash
steam-idle serve playtime
```

Visa kita imama iš nustatymų; `steam-idle serve --help` išvardija vienos eigos parinktis. Jei Steam užsidaro ar atsijungia, serveris pristoja, o paskui pats tęsia. *Ctrl+C* arba `steam-idle quit` jį tvarkingai užbaigia.

`steam-idle serve playtime --playlist "Name"` paleidžia grojaraštį pagal pavadinimą. `paid` ima tik pirktus žaidimus, `library` – visą biblioteką. (2.0.8) `free` ima tik nemokamus žaidimus, `free-first` ir `paid-first` – vieną rūšį po kitos. `touch` kiekvieną žaidimą žaidžia kelias minutes. (3.0.3)

Savaiminis paleidimas sistemoje Linux: įrašykite tai kaip `~/.config/systemd/user/steam-idle.service`, tada paleiskite `systemctl --user enable --now steam-idle`.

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

1. Atsisiųskite [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) ir paleiskite su `docker compose up -d`.
2. `docker compose logs` rodo naršyklės lango slaptažodį.
3. Atidarykite `http://localhost:6080/vnc.html`, sutikite įdiegti Steam ir prisijunkite patys, pažymėję „Remember me“. Programa šių žingsnių už jus niekada neatlieka ir jūsų slaptažodžio niekada nemato.
4. Nuo šiol veikia savaime. Pažiūrėkite su `docker compose exec steam-idle steam-idle status`.
5. Naujinimas: `docker compose pull && docker compose up -d`. Steam, prisijungimas ir pažanga lieka tome.

## Kas neveikia

- **Neišbandyta su tikra paskyra:** paleidimas, Steam langas, prisijungimo puslapis ir tvarkingas sustabdymas konteineryje išbandyti. Prisijungimas ir idlinimas ten – ne, nes kūrėjų bandomasis kompiuteris neturi Steam paskyros.
- Be Steam niekas neveikia: pati Steam turi veikti ir būti prisijungusi, serveryje taip pat. Kartais Steam nori naujo prisijungimo, tada vėl ateina 3 žingsnio eilė.
- Nemokamiems paketams ir kolekcinėms kortelėms reikia lango, nes jie naudoja prisijungimą naršyklėje.
- Atvaizdui reikia x86-64 procesoriaus. Raspberry Pi jo paleisti negali.
- Steam pati susikuria smėliadėžę, todėl konteineriui reikia `seccomp=unconfined` (sistemoje Ubuntu 24.04 ir `apparmor=unconfined`). Dėl to konteinerio sienos šiek tiek plonesnės.

## Sauga

- Komandų eilutę naudoti gali tik šis kompiuteris ir jūsų naudotojo paskyra.
- Pasiekimams atrakinti kiekvieną kartą reikia `--yes`, o nustatymuose tai galima visai uždrausti.
- Niekada neatverkite 6080 prievado internetui: kas pro jį įeis, sėdės prie jūsų Steam paskyros. Iš kito kompiuterio naudokite `ssh -L 6080:localhost:6080 user@server`.
- Raktai ir slaptažodžiai niekada nerodomi. Įveskite juos su `steam-idle config set KEY --stdin`, kad neliktų komandų istorijoje.
