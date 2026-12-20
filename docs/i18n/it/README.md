# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · **Italiano** · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ Questa è una traduzione. Fa fede la versione inglese.

Una cassetta degli attrezzi tutto-in-uno con interfaccia grafica per la **tua** libreria Steam: accumula ore di gioco, sblocca gli achievement al tuo ritmo (opzionale, disattivato di default), riscatta i pacchetti Steam gratuiti e offre molti altri strumenti per Steam, senza avviare davvero alcun gioco, senza terminale e senza modificare a mano i file di configurazione. È disponibile come due programmi indipendenti – Python/Tkinter (Windows, macOS Apple Silicon e Linux) e Flutter/Dart (Windows) – più un telecomando opzionale per smartphone (Android/iOS).

> ✅ **Release attuale ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 e Linux ARM64.** Pacchetti pronti per tutte e 4 le piattaforme (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), libreria locale/API, ore di gioco, achievement (7 ordini), Free Packages con mini-browser e cartella condivisa `Documents/Steam Idle Automation`.

## Due programmi indipendenti

Steam Idle Automation è disponibile come **due programmi indipendenti** che puoi installare, usare e aggiornare separatamente, oppure affiancati:

| | 🐍 **Python/Tkinter** | 🎯 **Flutter/Dart** |
|---|---|---|
| Nome | Steam Idle Automation vX.X (Python/Tkinter) | Steam Idle Automation vX.X (Flutter/Dart) |
| Windows | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` / `…-Flutter-Dart-Portable.zip` |
| macOS / Linux | `…-Python-Tkinter-macos-arm64.dmg` / `-Portable.zip`, `…-Python-Tkinter-linux-….tar.gz/.deb/-Portable.AppImage` | – |
| Registro | [CHANGELOG-Python.md](CHANGELOG-Python.md) | [CHANGELOG-Flutter.md](CHANGELOG-Flutter.md) |

**🧩 Entrambi insieme (Windows):** `…-Combo-Setup.exe` è UN unico Setup per entrambi i programmi. Installa o aggiorna ciascuno esattamente come il suo Setup: nome, cartella, collegamento, disinstallazione e controllo aggiornamenti propri. Togli la spunta a quello che non vuoi. Riavvialo più tardi per aggiornarli entrambi.

**🎒 Portable su Linux e Mac:** `…-Python-Tkinter-linux-x86_64-Portable.AppImage` (o `-arm64-`) è UN solo file: rendilo eseguibile (`chmod +x` o *Proprietà → Consenti l'esecuzione*) e fai doppio clic, niente da installare. Su Mac, estrai `…-Python-Tkinter-macos-arm64-Portable.zip` e avvia `SteamIdleAutomation.app` (la prima volta: clic destro → **Apri**, perché non è firmata da Apple).

Ogni release contiene entrambi i programmi con un numero di versione comune. Ogni programma cerca da sé gli aggiornamenti, mostra solo le proprie modifiche e scarica solo il proprio Setup. Impostazioni e progressi (`Documenti/Steam Idle Automation`) sono condivisi.

## Cosa fa

- Carica l'intera libreria Steam tramite la Steam Web API (`IPlayerService/GetOwnedGames`, inclusi i giochi free-to-play già avviati).
- Avvia un processo invisibile in background per ogni gioco. Il processo si registra su Steam con l'AppID del gioco tramite `steam_api64.dll` (Steamworks Flat API via `ctypes`), così Steam mostra il gioco come «in esecuzione» e conteggia il tempo di gioco.
- **Facoltativo:** sblocca tutti gli obiettivi del gioco (**disattivato per impostazione predefinita**).
- Tiene in esecuzione ogni gioco per un tempo regolabile (predefinito: 12 ore), poi lo chiude in modo pulito.
- Fino a 30 giochi contemporaneamente (il limite di Steam è 32), regolabile.
- Salta i giochi già completati (i progressi vengono salvati, quindi puoi interrompere e riprendere più tardi), i giochi oltre un limite di ore e una lista di esclusione (per impostazione predefinita giochi multigiocatore/con anti-cheat come CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege e GTA V).
- Finestra di log in tempo reale, riga di stato, impostazioni salvate in `config.json`, avvio con doppio clic su `start.bat`.

## Requisiti

- Windows 10 o 11
- [Python 3.10 o successivo](https://www.python.org/downloads/) (durante l'installazione spunta **«Add python.exe to PATH»**)
- Il client Steam, avviato e con accesso effettuato
- Una chiave Steam Web API e il tuo SteamID64 (vedi sotto)
- Una copia di `steam_api64.dll` (vedi sotto: **non** è inclusa in questo repository perché appartiene a Valve)

## Modalità locale (senza chiave API) vs chiave Steam Web API

| Aspetto | ⚡ Solo client Steam locale (senza chiave) | ✔ Chiave Steam Web API + cache locale *(consigliato)* |
|---|---|---|
| **Configurazione** | Nessuna – parte subito e rileva l'account da `loginusers.vdf` | Chiave gratuita su <https://steamcommunity.com/dev/apikey> |
| **Profilo Steam privato** | ✅ Funziona anche con *Dettagli dei giochi* privati | ❌ Richiede *Dettagli dei giochi → Pubblico* |
| **Libreria** | Tutti i giochi, licenze gratuite, app e strumenti in cache locale (`packageinfo.vdf` / `appinfo.vdf`) | Web API completa + cache locale combinati (nessun titolo escluso) |
| **Precisione ore di gioco** | Ore locali sincronizzate su **questo PC** (`localconfig.vdf`) | ✅ **Ore cloud** esatte su tutti i PC / Steam Deck |
| **Conteggio achievement anticipato** | Solo giochi già in cache in `appcache/stats/*.bin` (gli altri mostrano `?`) | ✅ `sbloccati / totali` esatti per **tutti** i giochi (~3 s), salta automaticamente i giochi al 100 % |
| **Idling e sblocco** | ✅ 100 % identico (tramite client Steam + `steam_api64.dll`) | ✅ 100 % identico (tramite client Steam + `steam_api64.dll`) |

## Installazione (passo dopo passo)

1. **Scaricare:** nella pagina del progetto fai clic sul pulsante verde **Code** → **Download ZIP**, oppure scarica lo ZIP più recente da [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases). Estrailo in una cartella a tua scelta.
2. **Procurarsi `steam_api64.dll`:** apri la cartella della libreria Steam (ad es. `C:\Program Files (x86)\Steam\steamapps\common`), cerca `steam_api64.dll` nella cartella di un gioco installato e **copiala** nella cartella dello strumento (accanto a `start.bat`).
3. **Ottenere la chiave API:** apri <https://steamcommunity.com/dev/apikey>, accedi, inserisci `localhost` come nome di dominio, accetta i termini e fai clic su **Registra**. Tieni segreta la chiave.
4. **Trovare il tuo SteamID64:** nel client Steam fai clic sul tuo nome (in alto a destra) → **Dettagli account**. Il numero di 17 cifre che inizia con `7656119…` è il tuo SteamID64.
5. **Avviare:** fai doppio clic su `start.bat`. Inserisci chiave API e SteamID64, fai clic su **Test (2 min)** per verificare che Steam mostri il gioco in esecuzione, poi su **Show list** per vedere quali giochi verranno elaborati e quanto tempo servirà, e infine su **Start**. Puoi chiudere la finestra in qualsiasi momento: i giochi in corso vengono chiusi in modo pulito e al prossimo avvio si riprende da dove eri rimasto. `test_worker.bat` resta disponibile per un test rapido senza interfaccia.

## 📱 Telecomando dal telefono (novità in 3.0.0)

Controlla entrambi i programmi dal browser del telefono – senza app store, senza account, senza cloud.

1. **Sul PC:** *Impostazioni → Telecomando dal telefono → Attiva*. Compaiono un codice QR e un codice di abbinamento di 8 caratteri.
2. **Sul telefono (stessa Wi-Fi):** inquadra il codice QR con la fotocamera. Al primo avvio Windows chiede del firewall – fai clic su *Consenti accesso*.
3. **Come un'app:** iPhone: *Condividi → Aggiungi alla schermata Home*; Android: *Installa app*.

Ottieni la panoramica con avanzamento e tempo rimanente, avvio/arresto di ⏱ Tempo di gioco, 🏆 Obiettivi e 🎁 Free Packages, le liste con ricerca, i singoli giochi con un tocco, il numero di giochi in parallelo, il registro e le notifiche (gioco ha raggiunto l'obiettivo, pacchetti aggiunti, esecuzione finita).

- **Fuori casa:** installa [Tailscale](https://tailscale.com/) su PC e telefono e usa l'indirizzo segnato *Tailscale* (100.x.x.x).
- **Sicurezza:** disattivato per impostazione predefinita. Ogni richiesta richiede il codice di abbinamento, 10 codici errati bloccano l'indirizzo per un minuto, *Nuovo codice* scollega tutti i telefoni. Gli obiettivi partono solo dopo una conferma sul telefono.
- **Cifratura (novità 3.2.1):** la connessione è HTTPS con un certificato creato dal PC; l'app ne controlla l'impronta dal QR, quindi nessuno in mezzo può ascoltare o fingersi il PC. *Nuovo certificato*: *mai*, *a ogni avvio* o *ogni X giorni/settimane* – i telefoni associati lo adottano da soli. Un browser avvisa una volta per certificato (autofirmato); è normale.
- **Sviluppatori:** l'API per una futura app nativa è descritta in [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 App per Android e iPhone (novità in 3.0.8)

Una vera app al posto della pagina web – le stesse funzioni, più scanner QR, più PC e notifiche in background. Un solo codice Flutter per entrambi i telefoni (`mobile/`); ogni release la include con lo stesso numero di versione dei programmi PC.

- **Android:** scarica `SteamIdleAutomation-vX.Y.Z-Android.apk` dalla release, aprilo e consenti una volta *Installa app sconosciute*. Gli aggiornamenti si installano sopra la versione precedente.
- **iPhone:** scarica `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` e installalo con [Sideloadly](https://sideloadly.io/) e il tuo Apple ID (gratis). Apple fa funzionare queste app per 7 giorni; Sideloadly le rinnova automaticamente finché è in esecuzione sul PC.
- **Associare:** sul PC attiva *Impostazioni → Telecomando del telefono*, nell'app tocca *Aggiungi PC → Scansiona codice QR*.

## 🤖 Assistenti IA (MCP) (novità in 3.5.3)

Chiedi a un'IA invece di scorrere liste: *«A che punto è la mia libreria?»*, *«Quali 10 giochi sono quasi finiti?»*, *«Perché Free Packages è in pausa?»*, *«Come funziona l'obiettivo di prezzo?»* – e, se lo permetti, *«Ferma il tempo di gioco»*.

Il programma parla **MCP** (Model Context Protocol), lo standard aperto che capiscono Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e molti altri. Un'unica interfaccia per ogni IA – nessuna ne ha bisogno di una propria.

1. *Impostazioni → Assistenti IA (MCP) → Consenti assistenti IA.*
2. Clicca **Collega Claude Desktop** – oppure **Altre app IA…**, scegli la tua app e copia il testo mostrato.
3. Chiudi completamente l'app di IA e riaprila. Chiedi: *«A che punto è Steam Idle Automation?»*

- **Sempre (sola lettura):** stato delle tre modalità con tempo residuo · ricerca nelle grandi liste (migliaia di giochi) per nome, stato, avanzamento, ore o obiettivi mancanti · statistiche di una lista · trovare un gioco ovunque · il registro (segreti filtrati) · eventi (ciclo finito, obiettivo raggiunto, pacchetti aggiunti) · questo manuale in 17 lingue.
- **Solo con *Consenti controllo*:** avviare/fermare Tempo di gioco, Obiettivi e Free Packages · ricaricare la libreria · giochi in contemporanea · avviare/fermare un gioco. Gli obiettivi richiedono inoltre il tuo *sì* in chat: l'IA deve chiedere prima.
- **Disattivato di default.** Il controllo è un secondo interruttore separato (chiede conferma).
- Ascolta **solo su 127.0.0.1** – niente nella tua rete o su Internet può raggiungerlo.
- Non consegna mai la chiave Steam Web API, i cookie di accesso, il codice del telefono o il suo segreto. Le righe del registro vengono filtrate.
- 📖 [Wiki: Assistenti IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude Skill](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-skill)


## Tabella di marcia

| Versione | Contenuto | Stato |
|---|---|---|
| 0.1.0 | Struttura del progetto, licenza, documentazione, traduzioni | ✅ |
| 0.2.0 | Processo in background (`steam_api64.dll` via `ctypes`, più versioni dell'SDK, obiettivi facoltativi) | ✅ |
| 0.3.0 | Interfaccia Tkinter, caricamento della libreria, filtri, coda, file dei progressi, `start.bat` | ✅ |
| 0.4.0 | Interfaccia scura moderna con panoramica dal vivo: giochi in corso, tempo rimanente, barre di avanzamento | ✅ |
| 0.5.0 | Tempo di gioco obiettivo: ogni gioco gira solo fino a superare l'obiettivo, i più brevi prima | ✅ |
| 0.6.0 | Modalità «Solo obiettivi»: sbloccare gli obiettivi senza accumulare tempo di gioco | ✅ |
| 0.7.0 | Libreria completa: licenze gratuite, app/strumenti installati, AppID propri, filtri, avanzamento globale | ✅ |
| 0.8.0 | Libreria locale Steam completa (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), rilevamento auto `steam_api64.dll`, `.exe` portatile e installer | ✅ |
| 0.9.0 | Ritmo achievement (max. per gioco e intervallo in sec.) e cartella dati condivisa selezionabile (`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | Panoramica completa achievement (`sbloccati / totali`, barre di avanzamento, giochi aperti e completati, aggiornamenti live) | ✅ |
| 0.11.0 | Limite separato di giochi contemporanei per gli achievement (predefinito 1) | ✅ |
| 0.12.0 | Chiave API facoltativa (modalità Steam locale immediata + confronto pro/contro, modalità ibrida con chiave) | ✅ |
| 0.13.0 | Pulizia automatica dei residui Steam (cartelle `shadercache` vuote e registro per giochi non installati), avviso UI e riavvio Steam con un clic | ✅ |
| 0.14.0 | **🎁 Free Packages & Pipeline automatica:** ricerca dettagliata e filtri (TUTTI / senza demo / achievement / import SteamDB) → aggiunta (ciclo 50/ora in background) → ricarica → achievement → ore di gioco | ✅ |
| 0.15.0 | **🎁 Panoramica live Free Packages e ordine per più achievement:** tabella live a 6 colonne con dettagli, `🏆 Più achievement prima`, fix CookieJar, test sessione e rilevamento cooldown affidabile | ✅ |
| 0.16.0 | **🎁 Free Packages in Panoramica, Impostazioni pulite e test automatico cooldown:** Vista compatta in Panoramica (`⏱` / `🏆` / `🎁`), sessione e pipeline spostate in Impostazioni, controllo automatico ogni 60 s e riavvio dall'inizio senza perdere giochi | ✅ |
| 0.17.0 | **Pool condiviso da 32 slot, avvio/arresto indipendenti, modalità `0 = disattivo` / infinita e streaming live di TUTTI i Free Packages + cache:** Avvio e stop separati con avviso `32/32`, rimossa vecchia spunta in Extra e cache `free_cache.json` senza limite `x/50` | ✅ |
| 0.18.0 | **ETA adattiva in tutte e 3 le modalità (`eta_stats.json`):** Durata residua e data/ora di fine per Tempo di gioco, Achievement e Free Packages (impara il ritmo reale su ore e giorni diventando sempre più precisa) + ETA scansione | ✅ |
| 0.19.0 | **Tabelle virtualizzate complete (`VirtualTable`, 60 FPS per 66.000+ righe):** Limite di 450 righe rimosso – tutti i Free Packages scorrevoli con colonna `#` e intervallo live + tabella libreria virtualizzata e cache `packageinfo.vdf` | ✅ |
| 0.20.0 | **Aggiornamento auto (avvio & live) + Modalità Standby:** Ricarica sempre all’avvio, aggiorna periodicamente (3 min default) e dopo i claim di Free Packages, restando in **⏸ Standby** in attesa di nuovi giochi fino allo Stop manuale | ✅ |
| 0.21.0 | **Scanner Free Packages resiliente al 100 %:** Ripresa automatica `HTTP 429` con conto alla rovescia e ritmo adattivo, più retry su `5xx` / `IncompleteRead` / pagine vuote per completare 10.000–66.000+ pacchetti senza interruzioni | ✅ |
| 0.22.0 | **Evidenziazione + Doppio clic Steam, Fix UTF-8 worker & Scan 100 %:** Clic evidenzia riga, doppio clic apre Steam; risolto crash `cp1252`; scansione deterministica `Released_DESC` senza duplicati + avviso sessione non bloccante | ✅ |
| 0.23.0 | **Mini-Browser Steam Login e rinnovo auto 24 h (`steam_login.py`):** Pulsante `🌐 Steam Login` che acquisisce e verifica `sessionid` + `steamLoginSecure` senza F12 + rinnovo silenzioso 24 h in background | ✅ |
| 0.23.1 | **Fix Edge Windows 11 per Mini-Browser:** Risolve annullamento precoce (`--edge-skip-compat-layer-relaunch`), monitoraggio CDP, chiusura pulita `Browser.close` senza orfani e redirect alla home Steam | ✅ |
| 0.24.0 | **Log di debug continuo (`debug_log.py`):** 3 livelli (**Disattivato** / **Solo importanti** / **Tutto** incl. `worker --debug`, HTTP/CDP/pool/eccezioni) in un `steam_idle.log` continuo con righe vuote a ogni riavvio, oscuramento segreti e barra rapida in **📜 Log** | ✅ |
| 0.25.0 | **Salto automatico dopo 3 rifiuti fuori cooldown e finestra «Saltati ↗» cliccabile:** Salta pacchetti bloccati/regionali dopo 3 rifiuti confermati (sonde rotanti), salva i motivi in `claimed_free.json` e rende cliccabile **`X saltati ↗`** sotto **Aggiunti** (filtro, ricerca, link Steam e **↻ Riprova**) | ✅ |
| 0.25.1 | **Barre di scorrimento sempre visibili e più grandi:** Altezza minima 10 % (`virtual_table.py`) anche su 25.000–100.000+ righe, stile blu acciaio permanente ~19 px con linee di presa, senza ritagli e barra fissa in **📜 Log** | ✅ |
| 0.26.0 | **Menu contestuale per saltare manualmente:** Clic destro su una riga di **🎁 Free Packages** per saltare/annullare, aprire Steam o copiare l'ID — attivo subito anche in cooldown e mostrato come **👤 Saltato manualmente** in **`X saltati ↗`** | ✅ |
| 0.26.1 | **Test casuale sull'intero catalogo contro blocchi di 3+ pacchetti bloccati:** Prima del cooldown dopo 3 `HTTP 500`, testa fino a 2 nuovi pacchetti casuali da tutta la lista (nessun blocco nemmeno con 10+ giochi bloccati di fila; sonde casuali) | ✅ |
| 1.0.0 | Rifinitura e manuale completo | ✅ |

## Comunità

[Codice di condotta](CODE_OF_CONDUCT.md) · [Contribuire](CONTRIBUTING.md) · [Politica di sicurezza](SECURITY.md) · [Accessibilità](ACCESSIBILITY.md) · [Supporto](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Home)

## Esclusione di responsabilità

Questo progetto è pensato solo per il **tuo** account Steam. Accumulare tempo di gioco in background e sbloccare obiettivi può essere contrario allo spirito dell'Accordo di sottoscrizione di Steam e alle regole di alcuni giochi. Non usarlo mai con giochi protetti da anti-cheat. Uso a proprio rischio. Questo progetto non è affiliato a Valve Corporation. Steam e il logo Steam sono marchi di Valve Corporation.

## Licenza

[MIT](../../../LICENSE) – solo il testo inglese della licenza è giuridicamente vincolante.
