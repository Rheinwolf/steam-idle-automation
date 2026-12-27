# Riga di comando e modalità server ⌨️

Avvia, ferma e controlla tutto con comandi di testo, oppure lascia girare il programma senza finestra, per esempio su un server di casa. Lì Steam deve essere aperto e con l'accesso eseguito. Possono usarlo solo questo computer e il tuo account utente.

Immagina la finestra come il cruscotto di un'auto. La riga di comando è il telecomando, e la modalità server è lo stesso motore senza cruscotto.

> Solo il programma Python (dalla 1.5.5), Windows, macOS e Linux. Usa le stesse impostazioni e gli stessi progressi della finestra.

## Dov'è il comando?

*Impostazioni → Riga di comando e modalità server* mostra la riga esatta per il tuo computer. In generale:

| | Comando |
|---|---|
| Windows (nella cartella del programma) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (dal codice sorgente) | `python -m steam_idle.cli status` |

## Comandi

| Comando | Cosa fa |
|---|---|
| `steam-idle status` | mostra cosa è in esecuzione, a che punto è e quando finirà |
| `steam-idle start playtime` | avvia il tempo di gioco |
| `steam-idle start achievements --yes` | avvia lo sblocco degli achievement, solo con `--yes` |
| `steam-idle stop` | ferma una funzione o tutto |
| `steam-idle game 220` | avvia un singolo gioco, o lo ferma se è in esecuzione |
| `steam-idle slots 10` | 10 giochi contemporaneamente |
| `steam-idle list` | elenca i giochi; anche `running`, `open`, `done`, `checked` |
| `steam-idle log` | mostra le ultime righe del registro |
| `steam-idle remote on` | attiva il telecomando del telefono, mostra indirizzo, codice e codice QR |
| `steam-idle relay show` | telecomando fuori casa: anche `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | codice QR che associa un telefono da ovunque (`--no-qr`: solo il link) |
| `steam-idle notify-test` | messaggio di prova a Discord, Telegram, Home Assistant o un tuo indirizzo (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | elenca i telefoni associati; anche `role`, `rename` e `remove` per uno solo |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | elenca le impostazioni o ne cambia una |
| `steam-idle check` | controlla Steam, l'accesso e la cartella dati |
| `steam-idle quit` | termina la modalità server e chiude correttamente i suoi giochi |

`--json` dà la risposta per gli script, `--help` spiega ogni comando.

## Codici di uscita per gli script

| Codice | Significato |
|---|---|
| 0 | fatto |
| 1 | rifiutato, o si è verificato un errore |
| 2 | comando errato |
| 3 | né la finestra né la modalità server sono in esecuzione |
| 4 | Steam non c'è o nessuno ha effettuato l'accesso |
| 5 | il programma è già in esecuzione |

## Modalità server: nessuna finestra

Steam deve essere aperto e connesso su questo computer. Poi:

```bash
steam-idle serve playtime
```

Tutto il resto viene dalle impostazioni; `steam-idle serve --help` elenca le opzioni per una singola esecuzione. Se Steam si chiude o si disconnette, il server va in pausa e poi continua da solo. *Ctrl+C* o `steam-idle quit` lo termina correttamente.

`steam-idle serve playtime --playlist "Name"` avvia una playlist con il suo nome. `paid` prende solo i giochi a pagamento, `library` tutta la libreria. (2.0.8) `free` prende solo i giochi gratuiti, `free-first` e `paid-first` un tipo dopo l'altro. `touch` avvia ogni gioco per pochi minuti. (3.0.3)

Avvio automatico su Linux: salva questo come `~/.config/systemd/user/steam-idle.service`, poi esegui `systemctl --user enable --now steam-idle`.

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

1. Scarica [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) e avvialo con `docker compose up -d`.
2. `docker compose logs` mostra la password della finestra del browser.
3. Apri `http://localhost:6080/vnc.html`, accetta l'installazione di Steam e accedi tu stesso, con «Ricordami». Il programma non fa mai questi passaggi al posto tuo e non vede mai la tua password.
4. Da qui in poi funziona da solo. Controlla con `docker compose exec steam-idle steam-idle status`.
5. Aggiornare: `docker compose pull && docker compose up -d`. Steam, accesso e progressi restano nel volume.

## Cosa non funziona

- **Non testato con un account reale:** avvio, finestra di Steam, pagina di accesso e arresto corretto sono testati nel container. L'accesso e l'accumulo di tempo no, perché la macchina di prova degli sviluppatori non ha un account Steam.
- Senza Steam non funziona nulla: Steam deve essere in esecuzione e connesso, anche su un server. A volte Steam chiede un nuovo accesso; allora ripeti il passo 3.
- Free Packages e carte collezionabili hanno bisogno della finestra, perché usano un accesso nel browser.
- L'immagine richiede un processore x86-64. Su un Raspberry Pi non funziona.
- Steam crea la propria sandbox, quindi il container ha bisogno di `seccomp=unconfined` (su Ubuntu 24.04 anche `apparmor=unconfined`). Le pareti del container diventano un po' più sottili.

## Sicurezza

- Solo questo computer e il tuo account utente possono usare la riga di comando.
- Sbloccare achievement richiede `--yes` ogni volta e si può vietare del tutto nelle impostazioni.
- Non aprire mai la porta 6080 a Internet: chi entra si trova davanti al tuo account Steam. Da un altro computer usa `ssh -L 6080:localhost:6080 user@server`.
- Chiavi e password non vengono mai mostrate. Inseriscile con `steam-idle config set KEY --stdin`, così non restano nella cronologia dei comandi.
