# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-17-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · **Italiano** · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ Questa è una traduzione. Fa fede la versione inglese.

Una cassetta degli attrezzi tutto-in-uno con interfaccia grafica per la **tua** libreria Steam: accumula ore di gioco, sblocca gli achievement al tuo ritmo (opzionale, disattivato di default), riscatta i pacchetti Steam gratuiti e offre molti altri strumenti per Steam, senza avviare davvero alcun gioco, senza terminale e senza modificare a mano i file di configurazione. È un solo programma per Windows, macOS (Apple Silicon) e Linux, più un telecomando opzionale per smartphone (Android/iOS).

> ✅ **Release attuale ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 e Linux ARM64.** Pacchetti pronti per tutte e 4 le piattaforme (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), libreria locale/API, ore di gioco, achievement (7 ordini), Free Packages con mini-browser e cartella condivisa `Documents/Steam Idle Automation`.

<!-- tour:start -->
## 📸 Uno sguardo all'interno

<a href="../../../docs/screenshots/it/playtime.webp"><img src="../../../docs/screenshots/it/playtime.webp" alt="Tempo di gioco" width="100%"></a>

**Tempo di gioco:** Fino a 30 giochi attivi insieme. Le righe verdi sono in esecuzione, la barra mostra quanto manca all'obiettivo e i riquadri in alto dicono quando sarà tutto finito.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/it/achievements.webp"><img src="../../../docs/screenshots/it/achievements.webp" alt="Obiettivi" width="100%"></a><br>
<b>Obiettivi</b><br>
Guarda quanti obiettivi mancano a ogni gioco. Lo sblocco è disattivato per impostazione predefinita; ritmo e ordine li decidi tu.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/it/free-packages.webp"><img src="../../../docs/screenshots/it/free-packages.webp" alt="Pacchetti gratuiti" width="100%"></a><br>
<b>Pacchetti gratuiti</b><br>
Trova i pacchetti Steam gratuiti e li ottiene in background, entro il limite di Steam. I filtri a destra decidono che cosa ricevi.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/it/statistics.webp"><img src="../../../docs/screenshots/it/statistics.webp" alt="Statistiche" width="100%"></a><br>
<b>Statistiche</b><br>
Il tuo tempo di gioco totale con il conto alla rovescia per il prossimo traguardo, il tuo grado e la data in cui dovresti raggiungerlo.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/it/designs.webp"><img src="../../../docs/screenshots/it/designs.webp" alt="Design" width="100%"></a><br>
<b>Design</b><br>
Dieci design pronti o i tuoi colori. Basta un clic e la finestra cambia subito.
</td>
</tr>
</table>

<sub>Fai clic su un'immagine per ingrandirla. I giochi e i numeri nelle immagini sono inventati.</sub>
<!-- tour:end -->

## Un solo programma per il PC

Steam Idle Automation è **un solo programma** per Windows, macOS e Linux, con la stessa finestra ovunque.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Registro | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Solo i due file di aggiornamento `…-Python-Tkinter-…-Update.zip` hanno ancora il vecchio nome, così le versioni fino alla 5.0.8 trovano l'aggiornamento. Tkinter non c'è più dalla 4.7.0.

**🧩 Un Setup per sistema:** Windows `…-Windows-Setup.exe` (animato, sceglie da solo x64 o ARM64), Linux `…-Linux-Setup.run` (animato, sceglie da solo x86_64 o ARM64, avvio con `sh <file>`) e macOS `…-macOS-Setup.dmg`. Tutti i file singoli della tabella sopra (Setup, Portable, pacchetti) sono in `…-All-Files.zip` nella pagina della release.

**🎒 Portable su Linux e Mac:** `…-linux-x86_64-Portable.AppImage` (o `-arm64-`) è UN solo file: rendilo eseguibile (`chmod +x` o *Proprietà → Consenti l'esecuzione*) e fai doppio clic, niente da installare. Su Mac, estrai `…-macos-arm64-Portable.zip` e avvia `SteamIdleAutomation.app` (la prima volta: clic destro → **Apri**, perché non è firmata da Apple).

Il programma cerca da solo gli aggiornamenti. Dalla 3.6.8 si aggiorna in pochi secondi senza Setup: scarica `…-Update.zip` in background e **⟳ Update now** lo sostituisce mentre i giochi continuano.

**Il programma Flutter per PC è terminato:** la sua ultima versione è la v4.7.0 e resta disponibile su [una pagina dedicata](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app). Una copia installata continua a funzionare, ma non riceve più aggiornamenti. Impostazioni e progressi sono condivisi: installa il programma di questa versione e continua. Le app per telefono restano e arrivano con ogni versione.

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

Controlla il programma dal browser del telefono – senza app store, senza account, senza cloud.

1. **Sul PC:** *Impostazioni → Telecomando dal telefono → Attiva*. Compaiono un codice QR e un codice di abbinamento di 8 caratteri.
2. **Sul telefono (stessa Wi-Fi):** inquadra il codice QR con la fotocamera. Al primo avvio Windows chiede del firewall – fai clic su *Consenti accesso*.
3. **Come un'app:** iPhone: *Condividi → Aggiungi alla schermata Home*; Android: *Installa app*.

Ottieni la panoramica con avanzamento e tempo rimanente, avvio/arresto di ⏱ Tempo di gioco, 🏆 Obiettivi e 🎁 Free Packages, le liste con ricerca, i singoli giochi con un tocco, il numero di giochi in parallelo, il registro e le notifiche (gioco ha raggiunto l'obiettivo, pacchetti aggiunti, esecuzione finita).

- **Fuori casa:** installa [Tailscale](https://tailscale.com/) su PC e telefono e usa l'indirizzo segnato *Tailscale* (100.x.x.x).
- **Sicurezza:** disattivato per impostazione predefinita. Ogni richiesta richiede il codice di abbinamento, 10 codici errati bloccano l'indirizzo per un minuto, *Nuovo codice* scollega tutti i telefoni. Gli obiettivi partono solo dopo una conferma sul telefono.
- **Cifratura (novità 3.2.1):** la connessione è HTTPS con un certificato creato dal PC; l'app ne controlla l'impronta dal QR, quindi nessuno in mezzo può ascoltare o fingersi il PC. *Nuovo certificato*: *mai*, *a ogni avvio* o *ogni X giorni/settimane* – i telefoni associati lo adottano da soli. Un browser avvisa una volta per certificato (autofirmato); è normale.
- **Sviluppatori:** l'API per una futura app nativa è descritta in [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 App per Android e iPhone (novità in 3.0.8)

Una vera app al posto della pagina web – le stesse funzioni, più scanner QR, più PC e notifiche in background. Un'app nativa per ogni telefono: Kotlin con Material 3 Expressive di Google su Android, SwiftUI con Liquid Glass su iPhone (`mobile/`); ogni release la include con lo stesso numero di versione del programma PC.

- **Android:** scarica `SteamIdleAutomation-vX.Y.Z-Android.apk` dalla release, aprilo e consenti una volta *Installa app sconosciute*. Gli aggiornamenti si installano sopra la versione precedente.
- **iPhone:** scarica `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` e installalo con [Sideloadly](https://sideloadly.io/) e il tuo Apple ID (gratis). Apple fa funzionare queste app per 7 giorni; Sideloadly le rinnova automaticamente finché è in esecuzione sul PC.
- **Associare:** sul PC attiva *Impostazioni → Telecomando del telefono*, nell'app tocca *Aggiungi PC → Scansiona codice QR*.
- **Notifiche – direttamente dall'app del telefono (4.7.5):** L'app del telefono tiene una propria linea con il PC, a casa direttamente e fuori casa tramite la tua casella. Android mostra per questo un piccolo messaggio silenzioso che puoi nascondere. Scegli tu che cosa viene segnalato. Il vero push richiede un account sviluppatore Apple a pagamento e una chiave nella tua casella Cloudflare. Fino ad allora è iOS a decidere quando l'app può controllare, quindi un messaggio può arrivare tardi.
- **Messaggi push sul telefono (4.3.1):** un gioco ha raggiunto l'obiettivo, tutto è finito, qualcosa si è fermato, sono stati aggiunti nuovi pacchetti gratuiti. Il messaggio ora ti raggiunge anche fuori casa, senza che l'app sia in funzione. Apple non consente il push alle app installate con Sideloadly, perciò i messaggi li riceve l'app gratuita *ntfy* (iPhone e Android). Attiva, inserisci una volta il canale privato in ntfy, invia una prova.

## 🤖 Assistenti IA (MCP) (novità in 3.5.3)

Chiedi a un'IA invece di scorrere liste: *«A che punto è la mia libreria?»*, *«Quali 10 giochi sono quasi finiti?»*, *«Perché Free Packages è in pausa?»*, *«Come funziona l'obiettivo di prezzo?»* – e, se lo permetti, *«Ferma il tempo di gioco»*.

Il programma parla **MCP** (Model Context Protocol), lo standard aperto che capiscono Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e molti altri. Un'unica interfaccia per ogni IA – nessuna ne ha bisogno di una propria.

1. *Impostazioni → Assistenti IA (MCP) → Consenti assistenti IA.*
2. Fai clic su **Connetti Claude** → **Apri l'estensione in Claude** e conferma *Installa* in Claude. Altra app di IA: **Altre app di IA…**, sceglila e copia il testo mostrato.
3. La finestra mostra tre spie; la terza diventa verde appena Claude è passato. Chiedi a Claude: *«A che punto è la mia libreria di Steam?»*

- **Sempre (sola lettura):** stato delle tre modalità con tempo residuo · ricerca nelle grandi liste (migliaia di giochi) per nome, stato, avanzamento, ore o obiettivi mancanti · statistiche di una lista · trovare un gioco ovunque · il registro (segreti filtrati) · eventi (ciclo finito, obiettivo raggiunto, pacchetti aggiunti) · questo manuale in 17 lingue.
- **Solo con *Consenti controllo*:** avviare/fermare Tempo di gioco, Obiettivi e Free Packages · ricaricare la libreria · giochi in contemporanea · avviare/fermare un gioco. Gli obiettivi richiedono inoltre il tuo *sì* in chat: l'IA deve chiedere prima.
- **Disattivato di default.** Il controllo è un secondo interruttore separato (chiede conferma).
- Ascolta **solo su 127.0.0.1** – niente nella tua rete o su Internet può raggiungerlo.
- Non consegna mai la chiave Steam Web API, i cookie di accesso, il codice del telefono o il suo segreto. Le righe del registro vengono filtrate.
- 📖 [Wiki: Assistenti IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Riga di comando e modalità server (novità in 3.9.8)

Avvia, ferma e controlla tutto con comandi di testo, oppure lascia girare il programma senza finestra, per esempio su un server di casa. Lì Steam deve essere aperto e con l'accesso eseguito. Possono usarlo solo questo computer e il tuo account utente.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Immagine Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` con Steam e una finestra del browser per accedere. L'accesso lo fai tu. Accesso e accumulo di tempo nel container non sono ancora stati testati con un account reale.
- 📖 [Wiki: Riga di comando e modalità server](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Command-Line-and-Server)

## Tabella di marcia

| Versione | Contenuto | Stato |
|---|---|---|
| 0.1.0 | Struttura del progetto, licenza, documentazione, traduzioni | ✅ |
| 0.1.1 | Correzione: workflow di rilascio per il repository SHA-256 | ✅ |
| 0.2.0 | Processo in background (`steam_api64.dll` via `ctypes`, più versioni dell'SDK, obiettivi facoltativi) | ✅ |
| 0.3.0 | Interfaccia Tkinter, caricamento della libreria, filtri, coda, file dei progressi, `start.bat` | ✅ |
| 0.4.0 | Interfaccia scura moderna con panoramica dal vivo: giochi in corso, tempo rimanente, barre di avanzamento | ✅ |
| 0.5.0 | Tempo di gioco obiettivo: ogni gioco gira solo fino a superare l'obiettivo, i più brevi prima | ✅ |
| 0.6.0 | Modalità «Solo obiettivi»: sbloccare gli obiettivi senza accumulare tempo di gioco | ✅ |
| 0.7.0 | Libreria completa: licenze gratuite, app/strumenti installati, AppID propri, filtri, avanzamento globale | ✅ |
| 0.8.0 | Libreria locale Steam completa (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), rilevamento auto `steam_api64.dll`, `.exe` portatile e installer | ✅ |
| 0.8.1 | Correzione: test rapido del rilascio Windows in GitHub Actions | ✅ |
| 0.8.2 | Correzione: obiettivi con le DLL dello Steam SDK 1.35–1.49 (tramite ISteamClient) | ✅ |
| 0.9.0 | Ritmo achievement (max. per gioco e intervallo in sec.) e cartella dati condivisa selezionabile (`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | Panoramica completa achievement (`sbloccati / totali`, barre di avanzamento, giochi aperti e completati, aggiornamenti live) | ✅ |
| 0.10.1 | Pulsante Avvia che conosce la modalità attuale, anteprima del ritmo degli obiettivi | ✅ |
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
| 0.26.2 | I test casuali falliti tornano al loro posto originale (niente righe verdi bloccate), colori della tabella più chiari | ✅ |
| 0.27.0 | Ordine degli obiettivi selezionabile (7 modalità + rimescolamento dal vivo) | ✅ |
| 0.27.1 | La tabella degli obiettivi corrisponde 1:1 alla coda di avvio, clic destro «ricontrolla» | ✅ |
| 1.0.0 | Versione stabile multipiattaforma: Windows x64, macOS Apple Silicon, Linux x86_64 e ARM64 | ✅ |
| 1.1.0 | Barra del titolo di Windows scura, menu a tendina puliti, avvio/aggiunta di singoli elementi con clic destro | ✅ |
| 1.2.0 | I Free Packages inviano i nuovi giochi dal vivo a Tempo di gioco e Obiettivi | ✅ |
| 1.2.1 | Correzione: chiudere una finestra ingrandita non clicca più sulla finestra dietro | ✅ |
| 2.0.0 | Nuova edizione: app desktop nativa Flutter/Dart | ✅ |
| 2.1.0 | Edizione Flutter: tutte le funzioni dell'app Python, più test di regressione | ✅ |
| 2.2.0 | Edizione Flutter: tutte le impostazioni, cache delle copertine, log di debug completo e installer per Windows | ✅ |
| 2.3.0 | Free Packages: statistiche dal vivo, impostazioni della scansione sul posto, 8 ordinamenti | ✅ |
| 2.3.1 | Elenco Free Packages corretto: obiettivi, ordinamento, motivi di pausa, nomi, AppID e selezione | ✅ |
| 2.4.0 | Flutter: le impostazioni che venivano solo salvate ora funzionano davvero, domande di sicurezza, «Mostra elenco» e «Prova sessione» | ✅ |
| 2.5.0 | Flutter: menu del clic destro, elenco completo degli saltati, spiegazioni, cartella dati propria, ordine della scansione del negozio | ✅ |
| 2.6.0 | App Flutter in inglese e tedesco con selettore della lingua | ✅ |
| 2.7.0 | App Python: ordine dell'elenco Free Packages, schede di stato e riquadri cliccabili | ✅ |
| 2.7.1 | I giochi rifiutati da Steam vengono saltati durante la sessione Obiettivi | ✅ |
| 2.7.2 | Installer separati per Python e Flutter, numeri di versione corretti | ✅ |
| 2.8.0 | Python/Tkinter e Flutter/Dart diventano due programmi separati | ✅ |
| 2.8.1 | L'intera libreria viene di nuovo trovata (nuova cache appinfo suddivisa di Steam) | ✅ |
| 2.9.0 | Ordine del tempo di gioco (meno tempo rimanente prima) e stop affidabile all'obiettivo | ✅ |
| 2.9.1 | Un solo elenco in ordine di avvio, schede Obiettivi, Flutter Portable come un unico EXE | ✅ |
| 3.0.0 | 📱 Telecomando dal telefono per entrambi i programmi | ✅ |
| 3.0.1 | Setup combinato per entrambi i programmi; ogni Setup è anche l'aggiornamento | ✅ |
| 3.0.2 | Una casella di ricerca in ogni colonna della tabella | ✅ |
| 3.0.3 | Il vero limite di licenze gratuite di Steam, correzione HTTP 403, tutti gli 84 codici di risultato | ✅ |
| 3.0.4 | Versioni portable per Linux (AppImage) e macOS (ZIP) | ✅ |
| 3.0.5 | Giochi posseduti dall'account Steam, controllo prima dell'aggiunta, filtri ignorati/lista desideri | ✅ |
| 3.0.6 | Gli obiettivi protetti vengono saltati, protezione del rimborso | ✅ |
| 3.0.7 | Cookie di accesso a Steam nella Gestione credenziali di Windows | ✅ |
| 3.0.8 | 📱 App per telefono per Android e iPhone | ✅ |
| 3.0.9 | Free Packages: solo omaggi, demo davvero disattivate | ✅ |
| 3.1.0 | Vista obiettivi per gioco: sbloccare o bloccare singoli obiettivi | ✅ |
| 3.1.1 | Sblocco naturale: prima i più comuni, pause casuali | ✅ |
| 3.1.2 | Modalità sentinella: riscatta automaticamente gli omaggi a tempo limitato | ✅ |
| 3.1.3 | Pulire le licenze gratuite | ✅ |
| 3.1.5 | Farmare le carte collezionabili | ✅ |
| 3.1.6 | Il farming va in pausa mentre giochi tu | ✅ |
| 3.1.7 | Usa lo steamclient64.dll di Steam | ✅ |
| 3.1.8 | Riscattare molte chiavi Steam in una volta | ✅ |
| 3.1.9 | Lista desideri e allarme offerte | ✅ |
| 3.2.0 | Spazio su disco e installazioni | ✅ |
| 3.2.1 | Telecomando dal telefono cifrato (TLS con pinning del certificato) | ✅ |
| 3.2.2 | Gestore dei salvataggi | ✅ |
| 3.2.3 | I giochi in esecuzione non mostrano più due volte la sessione attuale | ✅ |
| 3.2.4 | Riordino facoltativo della libreria, pulizia più intelligente delle licenze gratuite | ✅ |
| 3.2.5 | Stima del tempo rimanente in più fasi che impara il tuo ritmo | ✅ |
| 3.2.6 | Certificati da librerie collaudate (nessuna crittografia propria) | ✅ |
| 3.2.7 | Obiettivo di farming «prezzo all'ora» | ✅ |
| 3.2.8 | Aggiornamenti verificati, telecomando più sicuro, scansione del codice rivista | ✅ |
| 3.2.9 | Pannello statistiche con il valore dell'account | ✅ |
| 3.3.0 | Standard della community, modelli e wiki in 17 lingue | ✅ |
| 3.3.1 | I Free Packages proseguono dopo un'interruzione di Internet | ✅ |
| 3.3.3 | Wiki completa: 12 pagine in 17 lingue | ✅ |
| 3.3.4 | Avvio automatico con il PC, ripresa dopo il riavvio, allarme offline sul telefono | ✅ |
| 3.3.5 | DLC e mod senza il gioco base vengono riconosciuti | ✅ |
| 3.3.6 | Prima i giochi base gratuiti, giochi a pagamento saltati, «Riprova saltati» corretto | ✅ |
| 3.3.7 | Riprova obiettivi protetti, finestra di ricaricamento dei Free Packages | ✅ |
| 3.3.8 | Cache dei Free Packages salvata leggibile (una voce per riga) | ✅ |
| 3.3.9 | Riprova obiettivi protetti da un menu nella sua scheda | ✅ |
| 3.4.0 | Contatori onesti durante la ricerca, le finestre di dialogo si aprono sopra la finestra dell'app | ✅ |
| 3.4.1 | Un motivo chiaro per ogni pagina del negozio senza licenza gratuita | ✅ |
| 3.4.2 | Il Setup chiude prima il programma in esecuzione, mantiene il collegamento sul desktop, aspetto Design Alpha | ✅ |
| 3.4.3 | Accesso anticipato riconosciuto, Steam decide sul limite di attivazione | ✅ |
| 3.4.4 | Il Setup Design Alpha mostra un elenco dal vivo dei file copiati | ✅ |
| 3.4.5 | Salvataggio a prova di crash in entrambe le app, blocco del rilascio | ✅ |
| 3.4.6 | I pacchetti vengono aggiunti nell'ordine mostrato dall'elenco | ✅ |
| 3.4.7 | Ogni rilascio compila esattamente il commit che lo ha avviato | ✅ |
| 3.4.8 | Niente più falso «sessione scaduta» al limite di Steam | ✅ |
| 3.4.9 | Pagina delle impostazioni fino a tre colonne sugli schermi larghi | ✅ |
| 3.5.0 | Tempo rimanente totale per tutte e tre le modalità | ✅ |
| 3.5.1 | Obiettivo combinato, cambiare l'obiettivo dal vivo durante una sessione | ✅ |
| 3.5.2 | Conteggio obiettivi come nel profilo Steam (disattivabile) | ✅ |
| 3.5.3 | 🤖 Assistenti IA (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … possono leggere e (facoltativamente) controllare il programma | ✅ |
| 3.5.4 | «Collega Claude Desktop» trova la nuova cartella dati di Claude | ✅ |
| 3.5.5 | Continua a funzionare accanto all'orologio (icona con panoramica), ricorda la finestra | ✅ |
| 3.5.6 | Controllo del profilo Steam spiegato nelle impostazioni e riavviabile; numero del profilo corretto | ✅ |
| 3.5.7 | Roadmap di nuovo completa, ogni rilascio diventa un deployment GitHub | ✅ |
| 3.5.8 | .exe di Windows con bootloader proprio e dettagli del file (editore Rheinwolf), meno falsi allarmi di Defender | ✅ |
| 3.5.9 | Ogni rilascio riceve anche il suo pacchetto; vecchi rilasci registrati come deployment | ✅ |
| 3.6.0 | Ogni file JSON leggibile e ordinato A–Z / 0–∞, nuove voci inserite al loro posto | ✅ |
| 3.6.1 | Download nativi Windows ARM64 per entrambi i programmi (il worker Steam resta x64) | ✅ |
| 3.6.2 | Mettere in cache l'intero catalogo Steam (aggiorna / ricostruisci) e cartella cache propria | ✅ |
| 3.6.3 | Il catalogo indicizza ogni app (demo, DLC, mod …) con dati del negozio e finestra di statistiche | ✅ |
| 3.6.4 | Un unico registro comune: modifiche condivise scritte una volta | ✅ |
| 3.6.5 | Abbinamento cifrato con Windows, codici monouso, PC ritrovato, password TOTP personale, schermata iniziale dell'app | ✅ |
| 3.6.6 | Correzione Flutter: la cifratura delle vecchie impostazioni non blocca più config.json | ✅ |
| 3.6.7 | Un unico Setup Windows animato per entrambi i programmi (x64/ARM64), file singoli in uno ZIP | ✅ |
| 3.6.8 | Aggiornamento in pochi secondi senza installer: download in background, un clic, i giochi continuano | ✅ |
| 3.6.9 | Programma Flutter su Linux e macOS, un Setup per Linux (.run) e uno per macOS (.dmg) | ✅ |
| 3.7.0 | L'accesso a Steam sopravvive agli aggiornamenti, chiudere la finestra non blocca più il pulsante | ✅ |
| 3.7.1 | Il controllo del profilo Steam copre di nuovo tutto il catalogo (prima i numeri, 429 rallenta) | ✅ |
| 3.7.2 | Lo steamclient64.dll di Steam è il predefinito ovunque (DLL del gioco = opzione di debug) | ✅ |
| 3.7.3 | Ogni deployment indica la sua versione, niente più buchi | ✅ |
| 3.7.4 | Tutte le cache in un unico file SQLite (steam_cache.db), gestione cache nelle impostazioni | ✅ |
| 3.7.5 | Versione Windows completa della 3.7.4 (test Flutter anche su Windows) | ✅ |
| 3.7.6 | Sempre lo SQLite più recente in entrambi i programmi, versione nella gestione cache | ✅ |
| 3.7.7 | Gestione cache in tempo reale e corretta, cache Free Packages con tutti i tipi | ✅ |
| 3.7.8 | Setup di Windows di anteprima per ogni pull request (provare prima del rilascio) | ✅ |
| 3.7.9 | Cifratura AES-256 di tutti i segreti su ogni sistema + pacchetto di trasloco (Argon2id) | ✅ |
| 3.8.0 | Editor di statistiche e obiettivi (modificare valori come SAM/SGI, backup, 20 opzioni) | ✅ |
| 3.8.1 | Pianificazioni di idle: quando può girare ogni funzione (regole, per funzione, periodo) | ✅ |
| 3.8.2 | Percorsi dei salvataggi fuori da Steam Cloud dal database Ludusavi | ✅ |
| 3.8.3 | Interfaccia Python in 17 lingue, segue la lingua di sistema | ✅ |
| 3.8.4 | Editor dei salvataggi (JSON/INI/XML/plist/SQLite/registro/hex, copia prima di ogni modifica, 22 opzioni) | ✅ |
| 3.8.5 | App iPhone nativa con Liquid Glass (iOS 26), nuove icone, 26 opzioni di aspetto | ✅ |
| 3.8.6 | Interfaccia Flutter in 17 lingue, segue la lingua di sistema | ✅ |
| 3.8.7 | Correzione: la finestra Python si bloccava su «Cerca aggiornamenti» | ✅ |
| 3.8.8 | Fix: Free Packages non elenca più giochi non usciti («Prossimamente») | ✅ |
| 3.8.9 | Cache e catalogo Steam in un unico posto, il controllo del profilo non riparte più dalla libreria | ✅ |
| 3.9.0 | Scheda Salvataggi: cerca in tutta la libreria, modifica, fai il backup o apri i salvataggi con un clic; clic destro → Modifica salvataggio | ✅ |
| 3.9.1 | Correzione: la rotella scorreva anche la finestra dietro una finestra di dialogo | ✅ |
| 3.9.2 | Scheda Ricerca nello Store: tutto il catalogo Steam, filtri, preset, nascondi giochi posseduti | ✅ |
| 3.9.3 | La finestra di aggiornamento mostra le modifiche comuni; aggiornamento con un clic per le installazioni per tutti gli utenti | ✅ |
| 3.9.4 | Free Packages: filtro fine per valutazione, tag e lingua, playtest, pausa mentre giochi | ✅ |
| 3.9.5 | L'idle va in pausa mentre giochi su un altro dispositivo (es. Steam Deck) | ✅ |
| 3.9.6 | Le raccolte si riempiono da sole in base a regole (demo, 100 %, genere, tag, valutazione …), con anteprima e backup | ✅ |
| 3.9.7 | Ritmo di sblocco come una vera partita: ordine e pause dalle percentuali mondiali o dal profilo pubblico di un amico | ✅ |
| 3.9.8 | Riga di comando e modalità server senza finestra, più un'immagine Docker con Steam | ✅ |
| 3.9.9 | Assistenti IA anche nel programma Flutter; vero plugin per Claude in ogni versione; finestra di connessione con spie | ✅ |
| 4.0.0 | Salvataggi in chiaro, menu trucchi per 20 giochi, mod dal proprio repository GitHub (solo giochi offline) | ✅ |
| 4.0.1 | Nuova finestra Python (Qt) con design, luce in movimento e scorrimento fluido; la finestra classica resta disponibile | ✅ |
| 4.0.2 | Passare da un proprio account Steam all'altro senza password; ogni account con le sue liste e impostazioni | ✅ |
| 4.0.3 | Un Setup animato per Linux: entrambi i programmi, x86_64 e ARM64 in un solo file | ✅ |
| 4.0.4 | Carte collezionabili, inventario e mercato della comunità in un'unica finestra: prezzi, valore in gemme, carte mancanti, vendita solo dopo il tuo sì | ✅ |
| 4.0.5 | Assistente per gli eventi di Steam: cosa regalano i saldi, cosa manca, date e promemoria; elenco delle scoperte su richiesta | ✅ |
| 4.0.6 | Gestire screenshot (backup, ripristino, esportazione, aggiunta) e file del Workshop, compresi i resti dei giochi disinstallati | ✅ |
| 4.0.7 | Obiettivo «quanto serve per finire il gioco» (IGDB o tempi propri) con colonna nella libreria | ✅ |
| 4.0.8 | 100 % più rapidi della libreria, ricerca di una guida per ogni achievement, grafico dei tuoi sblocchi | ✅ |
| 4.0.9 | Usa i posti achievement liberi per il tempo di gioco | ✅ |
| 4.1.0 | Programma Flutter: utilizzabile subito dopo un aggiornamento, giochi in esecuzione sempre visibili, finestra sul monitor giusto | ✅ |
| 4.1.1 | Immagini mancanti dei giochi da Steam e SteamGridDB, immagini nell'elenco della libreria Python | ✅ |
| 4.1.2 | Famiglia di Steam: giochi in prestito con il proprietario e regole prudenti per l’idle | ✅ |
| 4.1.3 | Tutte le nuove funzioni provate insieme: posti condivisi, finestre piccole e testi tedeschi rimasti corretti | ✅ |
| 4.1.4 | Finestra di aggiornamento con tutto il registro delle modifiche nella tua lingua; le versioni incomplete vengono saltate | ✅ |
| 4.1.5 | Nuova finestra: scorrimento fluido, filtri senza attesa, immagini caricate in anticipo; i giochi restano attivi al cambio di finestra | ✅ |
| 4.1.6 | Il Setup aggiorna mentre i giochi sono in esecuzione | ✅ |
| 4.1.7 | Le immagini di tutto il negozio di Steam in anticipo, se vuoi: dimensione misurata prima, pausa e ripresa | ✅ |
| 4.1.8 | I giochi senza licenza valgono come verificati invece di restare aperti per sempre | ✅ |
| 4.1.9 | Numeri di riga a sinistra in ogni elenco di giochi, solo come riferimento durante lo scorrimento | ✅ |
| 4.2.0 | Aggiornamenti automatici: disattivati, solo scaricare o installare da solo, con i tuoi orari e senza domanda di Windows | ✅ |
| 4.2.1 | Le immagini del negozio si caricano di nuovo dopo il trasloco del server delle immagini di Steam, e gli errori dicono il vero motivo | ✅ |
| 4.2.2 | La nuova finestra è ordinata e compatta: voci di menu proprie, impostazioni centrate, zoom degli elenchi e della finestra | ✅ |
| 4.2.3 | Gli aggiornamenti automatici non aspettano più Free Packages, che poi riprende da dove era | ✅ |
| 4.2.4 | Free Packages continua dopo un aggiornamento anche quando l'accesso a Steam non è salvato | ✅ |
| 4.2.5 | Il tempo di gioco viene contato una sola volta: ore giuste dopo aggiornamento, stop e pausa | ✅ |
| 4.2.6 | Tutte le cartelle in una panoramica: ognuna in un posto suo, copiata e confrontata in sicurezza | ✅ |
| 4.2.7 | I nuovi pacchetti gratuiti arrivano in diretta dall'elenco delle modifiche di Steam e passano in testa alla coda | ✅ |
| 4.2.8 | Gli aggiornamenti possono annunciarsi via push invece di essere cercati; l'orario fisso di ricerca non c'è più | ✅ |
| 4.2.9 | Dopo un aggiornamento la finestra torna ingrandita e sul suo monitor, anche se era ridotta a icona | ✅ |
| 4.3.0 | L'icona accanto all'orologio c'è sempre finché il programma è aperto | ✅ |
| 4.3.1 | Messaggi push sul telefono, anche con l'app chiusa, e un allarme quando il PC non dà più segni di vita | ✅ |
| 4.3.2 | Mercato delle carte: ordine d'acquisto più alto, nuovi prezzi per le proprie offerte, creare e aprire pacchetti di carte, accesso alla comunità riparato | ✅ |
| 4.3.3 | Durata, Steam Deck e ProtonDB nella ricerca del negozio e nelle regole delle raccolte, modelli “Padroneggiati” e “Abbandonati” | ✅ |
| 4.3.4 | Le medaglie mostrano quali carte mancanti ha il bot di SteamCardExchange, con link (non viene inviata alcuna offerta di scambio) | ✅ |
| 4.3.5 | Steam Deck: un plugin Decky mostra lo stato dell'idle in modalità Gioco e avvia o ferma il PC | ✅ |
| 4.3.6 | L'inventario come pagina principale: filtrare, proteggere e vendere tutto ciò che non usi mai | ✅ |
| 4.3.7 | Allarme: l'app si accorge da sola se Steam non aggiunge tempo di gioco o mostra ore diverse | ✅ |
| 4.3.8 | Cacciatore di classifica nella pagina delle statistiche: tempo di gioco totale, conto alla rovescia in diretta fino al prossimo obiettivo, titolo personale | ✅ |
| 4.3.9 | Ogni mattina un rapporto sul telefono: ore, nuovi giochi gratis, achievement ed errori da ieri | ✅ |
| 4.4.0 | Un pulsante ferma tutto, un secondo chiude anche davvero il programma | ✅ |
| 4.4.1 | Riepilogo dell'anno: il fascicolo personale del tuo PC con ore, turni e lettera di referenze, solo da dati registrati | ✅ |
| 4.4.2 | Avviso quando avvii tu un 33º gioco; un gioco in idle può fare posto | ✅ |
| 4.4.3 | L'accesso a Steam si rinnova in tempo; se scade, aspetta solo Free Packages | ✅ |
| 4.4.4 | Cacciatore di classifica anche nella finestra classica, un solo tempo di gioco totale ovunque, il limite di Steam spiegato nella tua lingua | ✅ |
| 4.4.5 | Molta meno memoria: il catalogo Steam sta nella RAM una volta sola, o solo la sua parte attiva se vuoi | ✅ |
| 4.4.6 | Accedere a Steam dal telefono: un tocco apre l'app di Steam e Free Packages riprende | ✅ |
| 4.4.7 | Avvio più rapido del programma Python: prima finestra, panoramica e giochi in corso, il resto uno alla volta | ✅ |
| 4.4.8 | App per iPhone: ogni scheda e ogni gioco apre una pagina, design iOS 27, attività in tempo reale, widget, Siri; stesse pagine su Android | ✅ |
| 4.4.9 | L'app per iPhone ora si chiama *Idle Remote*, demo senza PC, pronta per TestFlight e AltStore PAL | ✅ |
| 4.5.0 | Nuova finestra fluida del programma Python: temi, pagine ed elenchi rispondono subito, i giochi in corso sono verdi | ✅ |
| 4.5.1 | Playlist con al massimo 32 giochi preferiti che girano finché non le fermi, e una modalità solo per giochi a pagamento | ✅ |
| 4.5.2 | Illuminazione del PC (RGB): tastiera, mouse e ventole mostrano la luce rotante della finestra | ✅ |
| 4.5.3 | Elenco del tempo di gioco con le schede Tutti, Mancanti, Completati e Saltati, sempre in diretta | ✅ |
| 4.5.4 | Ricerca di pacchetti di giochi economici con il prezzo per gioco nuovo; i giochi segnati vanno insieme nel carrello di Steam | ✅ |
| 4.5.5 | Steam Ladder nel cacciatore di classifica: la tua posizione nel mondo, nella regione e nel paese, e chi supererai dopo | ✅ |
| 4.5.6 | Spostamento cartelle: la barra avanza sempre; le finestre si aprono dove si trova il programma; registro delle modifiche completo offline | ✅ |
| 4.5.7 | Un solo archivio di immagini per tutte le finestre; giochi, lista dei desideri, inventario e prezzi visibili subito all'avvio; tutte le cache in una tabella | ✅ |
| 4.5.8 | Collegare una vecchia cartella dei dati dopo un nuovo Windows: riconosciuta e unita, niente viene sovrascritto | ✅ |
| 4.5.9 | Telecomando fuori casa senza VPN: tramite una cassetta postale nel tuo account Cloudflare gratuito; Tailscale resta come opzione con guida passo passo | ✅ |
| 4.6.0 | I giochi in idle fanno posto da soli quando avvii un gioco e restano 32; niente 33 giochi dopo un aggiornamento | ✅ |
| 4.6.1 | Gli achievement sono contati una sola volta durante una sessione; tempo di gioco e riga di stato seguono la vista aperta; la finestra classica si ridisegna senza scatti | ✅ |
| 4.6.2 | Catalogo dei pacchetti: ogni pacchetto di Steam nel database della cache, aggiornato dall'elenco delle modifiche di Steam | ✅ |
| 4.6.3 | Registro delle modifiche: le versioni non finite sono segnate e ogni versione precedente si può recuperare | ✅ |
| 4.6.4 | Tabella nella scheda Obiettivi: libreria, pacchetti gratuiti e tutti i giochi su Steam, con ciò che conta il profilo Steam | ✅ |
| 4.6.5 | Telecomando: l'elenco degli indirizzi spiega Cloudflare e dice se è configurato | ✅ |
| 4.6.6 | Telecomando: una scheda per casa e fuori casa, indirizzo fisso e via in uso | ✅ |
| 4.6.7 | App per telefono: si apre subito sul PC principale, elenco dei PC disattivabile, percorso della connessione visibile | ✅ |
| 4.6.8 | App per telefono: pulsante Ping con i millisecondi di andata e ritorno al PC, novità toccando la versione dell'app | ✅ |
| 4.6.9 | Posti condivisi: va in pausa il gioco più lontano dal suo traguardo, uno quasi finito non aspetta più dopo un riavvio | ✅ |
| 4.7.0 | Una sola finestra per il programma PC, quella in Qt; la finestra classica e il programma Flutter per PC ricevono una versione d’addio | ✅ |
| 4.7.1 | Un solo programma per il PC: il programma Flutter non è più incluso, le app per telefono restano | ✅ |
| 4.7.2 | Cronologia dei ping: ogni misura è conservata sul PC, in entrambe le direzioni, e mostrata nell'app del telefono | ✅ |
| 4.7.3 | Aggiornamenti ben visibili: pulsanti nella barra del titolo, notifica di Windows con conto alla rovescia e una scheda mentre la finestra è via | ✅ |
| 4.7.4 | Difetti dell’uso quotidiano: file in uso, giochi rifiutati da Steam e accesso al mercato | ✅ |
| 4.7.5 | Notifiche direttamente dall'app del telefono, senza ntfy: subito su Android, preparate per l'iPhone | ✅ |
| 4.7.6 | Inventario conservato per sempre: contenuto, prezzi, andamento e, se vuoi, tutto il mercato di Steam | ✅ |
| 4.7.7 | La finestra non si blocca più quando apri il registro delle modifiche | ✅ |
| 4.7.8 | Cronologia di ogni oggetto dell’inventario: quanti ne avevi, quanto costava e quando | ✅ |
| 4.7.9 | Restano solo due nomi: app desktop e app per telefono | ✅ |
| 4.8.0 | La finestra non si blocca più mentre l’inventario si carica; il mercato di Steam dice che cosa aspetta | ✅ |
| 4.8.1 | Tutte le impostazioni della cache dell’app sono ordinate in un unico posto nelle impostazioni | ✅ |
| 4.8.2 | Se vuoi, l’andamento dei prezzi di ogni oggetto del mercato di Steam, e intervalli di aggiornamento separati per i tuoi oggetti e per tutto il mercato | ✅ |
| 4.8.3 | Gli obiettivi di un DLC mancante non bloccano più la sessione, e il programma mostra quale DLC contiene il resto e quanto costa | ✅ |
| 4.8.4 | Free Packages cerca i DLC gratuiti di ogni gioco e li aggiunge subito dopo | ✅ |
| 4.8.5 | Free Packages conta di nuovo bene: niente più pacchetti «non ancora caricati» che sono già nell'elenco | ✅ |
| 4.8.6 | App per telefono: il registro come mini terminale | ✅ |
| 4.8.7 | Cacciatore di classifiche: confrontare solo i giochi a pagamento, ore in diretta su iPhone | ✅ |
| 4.8.8 | App Android: rifatta da zero nello stile Pixel | ✅ |
| 4.8.9 | Internet assente: i giochi continuano, poi l'app confronta con Steam e un pannello sul telefono mostra il risultato | ✅ |
| 4.9.0 | L'app Android si aggiorna da sola, proprio accanto alle novità; l'app iPhone avvisa quando c'è una nuova versione | ✅ |
| 4.9.1 | Meno blocchi: Free Packages, inventario e statistiche non fermano più la finestra | ✅ |
| 4.9.2 | Ritmo di sblocco secondo profili reali: più profili, anteprima e profilo proprio per gioco, notti tranquille | ✅ |
| 4.9.3 | Salvataggi di giochi non di Steam e backup più sicuri dei salvataggi nel registro di Windows | ✅ |
| 4.9.4 | Avvio lampo: la finestra si apre appena la panoramica è pronta, le altre pagine seguono in un momento tranquillo | ✅ |
| 4.9.5 | Gestire i telefoni: elenco di tutti i telefoni associati, permessi per ognuno (sola lettura, controllo, admin), scollegarne uno solo | ✅ |
| 4.9.6 | Messenger tra il PC e i telefoni: chat singole e di gruppo, cifrate end-to-end | ✅ |
| 4.9.7 | Set di obiettivi con barre e traguardo proprio; lo sblocco a mano salta ciò che è irraggiungibile | ✅ |
| 4.9.8 | Notizie su Discord, Telegram, Home Assistant o un tuo indirizzo, ognuno con la propria scelta di messaggi e un pulsante di prova | ✅ |
| 4.9.9 | Una lista osservati per gli oggetti del mercato di Steam con avviso di prezzo su PC e telefono | ✅ |
| 5.0.0 | Niente più raro arresto all'apertura o alla chiusura della finestra | ✅ |
| 5.0.1 | App per iPhone: il messenger funziona nella demo e avvisa quando il portachiavi è chiuso | ✅ |
| 5.0.2 | Mostra e segnala i giochi gratis su Epic, GOG e Prime Gaming, con data di fine e link al negozio | ✅ |
| 5.0.3 | Scambiare carte doppie una a una con gli amici | ✅ |
| 5.0.4 | Modalità autodistruzione: tutta la libreria insieme | ✅ |
| 5.0.5 | Corretto: Titoli sbagliati nelle impostazioni | ✅ |
| 5.0.6 | Riepilogo dell’anno con una pagina Steam Replay: i numeri di Steam accanto a quelli dell’app | ✅ |
| 5.0.7 | Corretto: Modalità autodistruzione su Mac | ✅ |
| 5.0.8 | Corretto: Una sola voce nella barra delle applicazioni e nel menu Start di Windows | ✅ |
| 5.0.9 | Corretto: Il Setup non si arrende più per un programma già terminato | ✅ |
| 5.1.0 | Associare un telefono da ovunque, con i dati mobili e con una VPN attiva | ✅ |
| 5.1.1 | L'iPhone mostra il proprio nome e i decimali scelti valgono ovunque | ✅ |
| 5.1.2 | Il log sul telefono è dal vivo e lungo quanto vuoi | ✅ |
| 5.1.3 | App Android: ritorno a una versione precedente, e un nuovo nome | ✅ |
| 5.1.4 | Tempo di gioco totale con fino a 20 decimali, diviso fino all'attosecondo | ✅ |
| 5.1.5 | Il riepilogo dell'anno ora c'è anche sul telefono | ✅ |
| 5.1.6 | Un’estensione del browser mostra sulle pagine di Steam a che punto è un gioco qui | ✅ |
| 5.1.7 | Il PC resta attivo durante l'idle e può andare a dormire quando tutto è finito | ✅ |
| 5.1.8 | Un dado sceglie dalla tua libreria a cosa giochi oggi | ✅ |
| 5.1.9 | Un calendario delle uscite mostra quando escono i giochi della tua lista dei desideri | ✅ |
| 5.2.0 | App per telefono: Android 7.0 raggiunge di nuovo GitHub | ✅ |
| 5.2.1 | App per telefono: Il log non si interrompe più durante il caricamento | ✅ |
| 5.2.2 | Cacciatore di classifiche: conti alla rovescia semplici, un secondo obiettivo e il totale in giorni | ✅ |
| 5.2.3 | Spuntare le interruzioni di internet, rivederle dopo e vedere tutti gli indirizzi IP | ✅ |
| 5.2.4 | Allarme: quanto manca, perché e come rimediare | ✅ |
| 5.2.5 | App per telefono: I telefoni Android mostrano il loro modello | ✅ |
| 5.2.6 | Un telefono può abbinarne un altro | ✅ |
| 5.2.7 | Telecomando dal telefono: tutto in una pagina chiara, con un solo codice QR | ✅ |
| 5.2.8 | App Android: demo senza PC, pronta per Google Play | ✅ |
| 5.2.9 | Assistente di configurazione: le impostazioni più importanti, passo dopo passo | ✅ |

## Comunità

[Codice di condotta](CODE_OF_CONDUCT.md) · [Contribuire](CONTRIBUTING.md) · [Politica di sicurezza](SECURITY.md) · [Firma del codice](CODE_SIGNING.md) · [Accessibilità](ACCESSIBILITY.md) · [Supporto](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Home)

## Esclusione di responsabilità

Questo progetto è pensato solo per il **tuo** account Steam. Accumulare tempo di gioco in background e sbloccare obiettivi può essere contrario allo spirito dell'Accordo di sottoscrizione di Steam e alle regole di alcuni giochi. Non usarlo mai con giochi protetti da anti-cheat. Uso a proprio rischio. Questo progetto non è affiliato a Valve Corporation. Steam e il logo Steam sono marchi di Valve Corporation.

## Licenza

[MIT](../../../LICENSE) – solo il testo inglese della licenza è giuridicamente vincolante.

Il programma Python pronto contiene anche PySide6 (LGPLv3) e PySide6-Fluent-Widgets (GPLv3) e viene quindi distribuito secondo i termini della GPLv3. Il codice sorgente in questo repository resta MIT. QR: [qrcodegen](../../../third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
