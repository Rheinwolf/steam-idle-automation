# Kommandorad och serverläge ⌨️

Starta, stoppa och följ allt genom att skriva kommandon, eller låt programmet köra utan fönster, till exempel på en hemserver. Steam måste köras där och vara inloggat. Bara den här datorn och ditt användarkonto kan använda det.

Tänk på fönstret som instrumentbrädan i en bil. Kommandoraden är fjärrnyckeln, och serverläget är samma motor utan instrumentbräda.

> Bara Python-programmet (sedan 1.5.5), Windows, macOS och Linux. Det använder samma inställningar och samma framsteg som fönstret.

## Var finns kommandot?

*Inställningar → Kommandorad och serverläge* visar exakt den rad som gäller för din dator. I allmänhet:

| | Kommando |
|---|---|
| Windows (i programmappen) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (från källkoden) | `python -m steam_idle.cli status` |

## Kommandon

| Kommando | Vad det gör |
|---|---|
| `steam-idle status` | visar vad som körs, hur långt det har kommit och när det är klart |
| `steam-idle start playtime` | startar speltid |
| `steam-idle start achievements --yes` | börjar låsa upp prestationer, bara med `--yes` |
| `steam-idle stop` | stoppar en funktion eller allt |
| `steam-idle game 220` | startar ett enskilt spel, eller stoppar det om det körs |
| `steam-idle slots 10` | idlar 10 spel samtidigt |
| `steam-idle list` | listar spelen; också `running`, `open`, `done`, `checked` |
| `steam-idle log` | visar de senaste loggraderna |
| `steam-idle remote on` | slår på telefonfjärrkontrollen, visar adress, kod och QR-kod |
| `steam-idle relay show` | telefonfjärrkontrollen på språng: också `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-kod som kopplar en telefon var som helst ifrån (`--no-qr`: bara länken) |
| `steam-idle notify-test` | testmeddelande till Discord, Telegram, Home Assistant eller en egen adress (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | listar de kopplade telefonerna; också `role`, `rename` och `remove` för en enskild |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | listar inställningar, eller ändrar en |
| `steam-idle check` | kontrollerar Steam, inloggning och datamapp |
| `steam-idle quit` | avslutar serverläget och stänger dess spel rent |

`--json` skriver ut svaret för skript, `--help` förklarar varje kommando.

## Slutkoder för skript

| Kod | Betydelse |
|---|---|
| 0 | klart |
| 1 | vägrat, eller så uppstod ett fel |
| 2 | fel kommando |
| 3 | varken fönstret eller serverläget körs |
| 4 | Steam är inte där eller ingen är inloggad |
| 5 | programmet körs redan |

## Serverläge: inget fönster alls

Steam måste vara öppet och inloggat på den här datorn. Sedan:

```bash
steam-idle serve playtime
```

Allt annat kommer från inställningarna; `steam-idle serve --help` listar valen för en enskild körning. Om Steam stängs eller loggar ut pausar servern och fortsätter sedan av sig själv. *Ctrl+C* eller `steam-idle quit` avslutar den rent.

`steam-idle serve playtime --playlist "Name"` startar en spellista efter dess namn. `paid` tar bara köpta spel, `library` hela biblioteket. (2.0.8) `free` tar bara gratisspel, `free-first` och `paid-first` det ena slaget efter det andra. `touch` spelar varje spel i några minuter. (3.0.3)

Start av sig självt på Linux: spara detta som `~/.config/systemd/user/steam-idle.service` och kör sedan `systemctl --user enable --now steam-idle`.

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

1. Hämta [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) och starta den med `docker compose up -d`.
2. `docker compose logs` visar lösenordet till webbläsarfönstret.
3. Öppna `http://localhost:6080/vnc.html`, godkänn installationen av Steam och logga in själv, med ”Kom ihåg mig”. Programmet gör aldrig de här stegen åt dig och ser aldrig ditt lösenord.
4. Från och med nu fungerar det av sig självt. Titta med `docker compose exec steam-idle steam-idle status`.
5. Uppdatera: `docker compose pull && docker compose up -d`. Steam, inloggning och framsteg stannar i volymen.

## Vad som inte fungerar

- **Inte testat med ett verkligt konto:** start, Steam-fönster, inloggningssida och rent stopp är testade i containern. Att logga in och idla där är det inte, eftersom utvecklarnas testmaskin inte har något Steam-konto.
- Utan Steam fungerar ingenting: Steam självt måste vara igång och inloggat, även på en server. Ibland vill Steam ha en ny inloggning, då är det dags för steg 3 igen.
- Free Packages och samlarkort behöver fönstret, eftersom de använder en inloggning i webbläsaren.
- Avbilden kräver en x86-64-processor. En Raspberry Pi kan inte köra den.
- Steam bygger sin egen sandlåda, så containern behöver `seccomp=unconfined` (på Ubuntu 24.04 också `apparmor=unconfined`). Det gör containerns väggar lite tunnare.

## Säkerhet

- Bara den här datorn och ditt användarkonto kan använda kommandoraden.
- Att låsa upp prestationer kräver `--yes` varje gång och går att förbjuda helt i inställningarna.
- Öppna aldrig port 6080 mot internet: den som kommer in sitter framför ditt Steam-konto. Från en annan dator använder du `ssh -L 6080:localhost:6080 user@server`.
- Nycklar och lösenord visas aldrig. Ange ett med `steam-idle config set KEY --stdin`, så hamnar det inte i kommandohistoriken.
