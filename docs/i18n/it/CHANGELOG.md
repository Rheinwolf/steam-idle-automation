# Registro delle modifiche

> 🌍 [English](../../../CHANGELOG.md) · Italiano

Tutte le modifiche rilevanti a questo progetto sono documentate in questo file. Il formato segue [Keep a Changelog](https://keepachangelog.com/it-IT/1.1.0/) e il progetto usa il [Versionamento Semantico](https://semver.org/lang/it/).

## [2.7.2] – 2026-12-16

### Corretto – pacchetti Windows puliti, conteggi reali degli obiettivi e numero di versione corretto
- **Python e Flutter non si sovrascrivono più:** entrambi gli installer usavano lo stesso AppId, cartella e nome del collegamento; installarne uno sostituiva l'altro e il collegamento poteva avviare l'app sbagliata. L'edizione Python ha ora un proprio AppId, cartella e collegamento *Steam Idle Automation (Python)*; l'edizione Flutter si installa come *Steam Idle Automation (Flutter)* e rimuove i resti Python dalla sua cartella.
- **Nomi dei file chiari:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` e `…-Python-Portable.exe`.
- **I conteggi degli obiettivi si caricano per tutta la libreria:** l'app Flutter interrogava Steam gioco per gioco (circa 1.800 richieste insieme); Steam ne limitava la maggior parte e quei giochi restavano *aperto (?)*. Ora chiede 100 giochi per richiesta come l'app Python, ritenta le richieste limitate con pausa e riconosce i giochi senza obiettivi (server dedicati, strumenti).
- **Versione corretta ovunque:** titolo della finestra e barra laterale mostravano *v2.2* / *v2.3* fissi; ora la versione viene da un'unica costante.
- **Test:** 2 nuovi test Flutter (`ach_counts_test.dart`), 43 in totale.

## [2.7.1] – 2026-12-16

### Corretto – il passaggio degli obiettivi si bloccava su un gioco rifiutato da Steam
- Se Steam rifiuta di avviare un gioco per gli obiettivi (es. *SteamAPI_InitFlat failed (code=1)*), l'app Flutter non lo riprova più all'infinito. Viene saltato per il resto del passaggio, la coda passa al gioco successivo e un messaggio chiaro spiega i motivi tipici (gioco aperto, prestato tramite Condivisione familiare o licenza non posseduta).

## [2.7.0] – 2026-12-15

### Aggiunto – App Python: ordine dell'elenco, schede di stato e riquadri cliccabili per i Free Packages
- **Ordine dell'elenco** con le stesse 8 scelte dell'app Flutter: obiettivi (più/meno prima), nome A–Z / Z–A, AppID (più recente/più vecchio prima), stato e casuale. Riordina solo ciò che è già caricato – nessuna nuova scansione dello Store.
- **Schede di stato** sopra la tabella Free Packages: *Tutti*, *Aperti*, *Aggiunti* e *Saltati*, ognuna con il proprio numero.
- **Riquadri cliccabili:** *Risultati* mostra tutto, *Aggiunti* passa agli aggiunti, *Tempo residuo* agli aperti.
- **Ordine di scansione dello Store separato** (rilevanza, più recenti, migliori recensioni), salvato come `free_store_sort_by`. Le vecchie impostazioni vengono trasferite automaticamente, così entrambe le app leggono `free_sort_by` allo stesso modo (ordine dell'elenco).
- **Il salvataggio mantiene le impostazioni dell'altra app:** l'app Python non elimina più le chiavi note solo all'app Flutter quando salva `config.json`.
- **Test:** 8 nuovi test (`test_free_view.py`), 154 test Python in totale.

## [2.6.0] – 2026-12-15

### Aggiunto – app Flutter in inglese e tedesco con scelta della lingua
- **Scelta della lingua** in Impostazioni › Temi: *Automatico (sistema)*, *Deutsch* o *English*. Il cambio vale subito, senza riavvio, ed è salvato come `language` in `config.json` (stessa chiave dell'app Python).
- **Automatico** segue la lingua di sistema come l'app Python: sistema tedesco → tedesco, qualsiasi altra lingua → inglese.
- **Tutto tradotto:** circa 430 testi – menu, pulsanti, tabelle, finestre di dialogo, messaggi, righe di stato, testi esplicativi e la finestra pro e contro. Anche gli stati dei pacchetti salvati in tedesco e i messaggi della scansione dello Store appaiono nella lingua scelta.
- **Test:** 6 nuovi test (`l10n_test.dart`), tra cui l'intera app in inglese su tutte le schede senza overflow e il ritorno al tedesco nelle impostazioni.

## [2.5.0] – 2026-12-15

### Aggiunto – Flutter: menu contestuali, elenco completo degli ignorati, testi esplicativi, cartella dati propria e ordine della scansione dello Store
- **Menu tasto destro** nelle tabelle tempo di gioco, obiettivi e Free Packages: avvia / ferma ora, sblocca obiettivi ora (con conferma), rimetti in coda, riscatta ora, ignora / non ignorare più, apri pagina Steam, copia AppID/SubID.
- **Elenco ignorati come nell'app Python:** categorie (manuale, rifiutato, gioco base mancante, nessun SubID gratuito, già posseduto), ricerca per nome/AppID/SubID, apri pagina Steam, sblocca e **Riprova tutti i rifiutati**.
- **Testi esplicativi:** modalità libreria attiva (chiave API o locale), finestra **Pro e contro** delle due modalità, testo live per la modalità tempo di gioco (obiettivo / per passaggio / infinito) e anteprima del ritmo degli obiettivi.
- **Cartella dati propria:** la scelta della posizione (Documenti, AppData, Portable, **cartella propria**) ora funziona davvero ed è condivisa con l'app Python (`location.json`). Al cambio vengono copiati configurazione, progressi, cronologia Free Packages e cache; gli originali restano.
- **Scansione dello Store:** ordine separato (rilevanza, più recenti, più votati) e termine di ricerca facoltativo (`free_search_term`, stessa chiave dell'app Python).
- **Test:** 8 nuovi test (`stage2_test.dart`) più controlli dell'interfaccia per menu contestuale, elenco ignorati e finestra pro/contro.

## [2.4.0] – 2026-12-15

### Risolto – Flutter: le impostazioni che venivano solo salvate ora funzionano davvero (pipeline, batch, pause, standby, aggiornamento automatico, pulizia) + conferme, «Mostra elenco» e «Verifica sessione»
- **La coda del tempo di gioco prosegue:** quando i giochi finiscono, i successivi in coda partono automaticamente finché la coda è vuota (prima l'esecuzione poteva fermarsi dopo il primo giro). I giochi che hanno già raggiunto l'obiettivo vengono segnati come completati invece di girare all'infinito.
- **«Standby / attendi nuovi giochi»** ora viene rispettato: attivo = attende nuovi giochi, disattivo = l'esecuzione termina quando tutto è fatto.
- **Aggiornamento automatico (min)** ricarica la libreria Steam in background durante un'esecuzione; i nuovi giochi entrano in coda, quelli in corso non vengono mai interrotti (anche salvando le impostazioni).
- **Pulizia automatica dei residui di Steam** ora viene eseguita al termine di un'esecuzione di tempo di gioco o di obiettivi.
- **Pipeline Free Packages:** Riscatta → Ricarica → Obiettivi → Tempo di gioco → Ciclo segue ora i 5 interruttori; **Dimensione batch** (0 = senza sosta), **Pausa tra richieste** e **Cooldown (min)** sostituiscono i valori fissi; la riga informativa mostra motivo e conto alla rovescia tra i giri.
- **Conferme** prima di sbloccare obiettivi, azzerare i progressi, riavviare Steam e chiudere l'app mentre i giochi sono in esecuzione.
- **«Mostra elenco»** (schede tempo di gioco e obiettivi) mostra tutti i giochi aperti con tempo di gioco/durata o obiettivi aperti e la durata totale stimata.
- **«Verifica sessione»** nelle impostazioni Free Packages controlla se i cookie di accesso Steam sono ancora validi.
- **Test:** 10 nuovi test (`run_control_test.dart`) più controlli dell'interfaccia per elenco e conferma.

## [2.3.1] – 2026-12-15

### Risolto – elenco Free Packages: obiettivi, ordinamento, motivo della pausa, nomi, AppID e selezione
- **Numero di obiettivi invece dei trattini:** i numeri sconosciuti vengono completati automaticamente in background – con chiave API tramite la rapida richiesta cumulativa, senza chiave tramite l'endpoint pubblico di Steam per gioco. I giochi senza risposta vengono ricontrollati invece di essere salvati con un falso `0`. `…` = in caricamento, `—` = davvero nessun obiettivo.
- **Ordinamento rigoroso:** tutte le 8 opzioni ordinano esattamente come scelto (nessun riordino nascosto «aperti prima»); i nomi ignorano maiuscole e virgolette/simboli iniziali; i numeri sconosciuti vanno sempre in fondo.
- **Motivo della pausa:** la riga informativa sopra l'elenco spiega perché la scansione dello Store (limite HTTP 429, errore di server o rete) o l'Auto-Claim (limite Steam di circa 50 nuove licenze gratuite all'ora, login scaduto) è in pausa, con conto alla rovescia.
- **Nomi puliti:** entità HTML come `&amp;`, `&quot;` e `&#39;` vengono decodificate e riparate una volta in `free_cache.json`.
- **Colonna AppID e selezione:** nuova colonna AppID (SubID come tooltip); un clic evidenzia subito la riga, il doppio clic apre la pagina dello Steam Store, un clic su barra laterale, barra superiore o impostazioni rimuove l'evidenziazione.
- **CI:** i test Flutter ora vengono eseguiti anche a ogni pull request (fine riga dei sorgenti Flutter riportati a LF).

## [2.3.0] – 2026-12-15

### Aggiunto – Statistiche live Free Packages, filtri di scansione sopra la lista e 8 ordinamenti
- **Impostazioni di scansione e preset direttamente sopra la lista Free Packages (`main.dart`, `free_packages.dart`):** Preset rapidi, 6 filtri di tipo e 3 opzioni (**Solo achievement**, **Solo carte**, **Nascondi già posseduti**) in una barra comprimibile salvata in tempo reale e inviata allo Steam Store.
- **Panoramica e statistiche live:** Schede KPI cliccabili (**Caricati**, **Aperti**, **Aggiunti**, **Saltati**, **ETA**), barra di avanzamento globale (`%` + fase) e filtri di stato.
- **8 opzioni di ordinamento + evidenziazione riga:** Ordinamento live (Achievement ↓/↑, Nome A–Z/Z–A, AppID ↓/↑, Stato, Casuale + mescola), salvato in `free_sort_by`.

## [2.2.0] – 2026-12-15

### Aggiunto – Cache copertine in Documenti, log di debug completo, tutte le impostazioni e installer Windows Flutter
- **Cache copertine persistente in `Documents/Steam Idle Automation/cover_cache/`:** 3 modalità (**Off** · **Solo giochi posseduti** · **Tutti incl. Pacchetti gratuiti**), statistiche live e pulsante **🔄 Aggiorna immagini bloccate**.
- **Log di debug completo a 3 livelli (`debug_log.dart`):** hook globali per crash con oscuramento segreti, riepilogo impostazioni nell'intestazione, opzione **DEBUG nella finestra**, apri cartella e copia.
- **Parità 100 % con tutte le impostazioni classiche + installer Windows (`flutter-setup.exe`) e ZIP portatile automatici su GitHub Releases.**

## [2.1.0] – 2026-12-15

### Parità completa di funzionalità e suite di test di regressione per Flutter + Dart
- **Stop indipendente Playtime/Achievements + ⏸ Standby + avviso pool 32/32:** `stopOwner()` isola i due modi con risveglio automatico dopo 2,5 s.
- **Supporto VDF locale completo senza API key (`appinfo.vdf`, `loginusers.vdf`, `localconfig.vdf`):** nomi e ore di gioco reali.
- **Tutti i 7 ordinamenti Obiettivi + motore Free Packages completo + ETA adattivi + Log a 3 livelli + Pulizia/Riavvio Steam + Barra titolo Win11 sempre scura:** sonda casuale profonda + auto-skip 3×, importazione SubID SteamDB, pulsante sblocca, rinnovo headless 24h, oscuramento segreti e 12 test di regressione automatici.

## [2.0.0] – 2026-12-15

### Aggiunto – Edizione Desktop nativa 100 % Flutter + Dart (`flutter_preview/`)
- **Interfaccia Flutter moderna con 3 temi commutabili dal vivo:** **Steam Neon**, **Arcade Trophy** e **Minimal Studio**, tabelle compatte da 38 px con cache locale delle copertine Steam (`cover_cache.dart`), **MSI Afterburner OSD-Safe-Zone** e animazioni ambientali in pausa automatica in background.
- **Motore Steam 100 % Dart (`steam_worker.exe`):** Worker nativo `dart:ffi` per tempo di gioco e obiettivi (`ISteamUserStats`) con pool da 32 slot, libreria Steam Web API + `packageinfo.vdf` con progressi reali, Pacchetti gratuiti con scansione live, push in tempo reale, login Mini-Browser CDP, pulizia Steam e piena compatibilità con `Documents/Steam Idle Automation`.

## [1.2.1] – 2026-12-14

### Risolto
- **Click-through sul pulsante Chiudi (X) a schermo intero su Windows 10/11 HiDPI e multi-monitor (`src/steam_idle/app.py`):**
  - Abilitato **Per-Monitor V2 DPI Awareness** nativo di Windows prima di `tk.Tk()` con scalatura pulita di geometria e altezze delle righe (`get_ui_scale()`), eliminando il bug Windows 10/11 per cui cliccare **X** in alto a destra poteva chiudere la finestra massimizzata dietro (es. il browser) e rendendo nitida la UI su schermi 4K.
  - Aggiunti protezione da rientro (`_closing`) e `root.destroy()` differito di 50 ms in `on_close()` così Windows completa `WM_NCLBUTTONUP` prima di chiudere la finestra.

## [1.2.0] – 2026-12-14

### Aggiunto e migliorato
- **Invio in tempo reale da Pacchetti gratuiti a Tempo di gioco e Obiettivi (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Ogni pacchetto riscattato con successo dal thread **🎁 Free Packages** (pipeline continua, sonda anticipata di cooldown o riscatto singolo con clic destro) viene inviato **immediatamente in tempo reale (0 ms)** nelle tabelle, nei contatori e negli ETA di **⏱ Playtime** e **🏆 Achievements**, anche quando sono inattivi senza attendere la cache dell'API Web di Steam.
  - Gli scheduler attivi inseriscono subito il nuovo gioco nelle code live (rispettando l'ordinamento attivo degli Obiettivi), mentre quelli in **⏸ Standby** si risvegliano automaticamente dopo una breve attesa di 2,5 s per la sincronizzazione locale della licenza Steam.
  - `_merge_live_library()` preserva i giochi aggiunti in tempo reale in caso di ritardo dell'API Web di Steam, e le importazioni solo SubID pianificano una riconciliazione in background.

## [1.1.0] – 2026-12-14

### Aggiunto e Migliorato
- **Barra del titolo Windows 10/11 scura anche senza focus (`src/steam_idle/app.py`):** Attributi DWM nativi (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) su finestra principale e dialoghi.
- **Menu a tendina puliti senza evidenziazione blu persistente (`src/steam_idle/app.py`):** Colori di selezione `TCombobox` uniformati e pulizia automatica dopo la scelta.
- **Avvio / aggiunta singola con clic destro in tutte e 3 le modalità (`app.py`, `scheduler.py`):** **⏱ Ore di gioco**, **🏆 Achievement** e **🎁 Free Packages** (*Aggiungi questo pacchetto ora*).

## [1.0.0] – 2026-12-14

### Aggiunto – Prima release stabile multipiattaforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 e ARM64)
- **Supporto completo per macOS Apple Silicon (ARM64) e Linux (x86_64 + ARM64):**
  - **Rilevamento Steamworks multipiattaforma (`steamworks.py`):** individua e valida automaticamente `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2 anche nei bundle `.app`/`.bundle`) e `libsteam_api.so` (Linux ELF64 `x86_64` e `aarch64`).
  - **Cartelle Steam, configurazione, pulizia e login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** supporto macOS (`~/Library/Application Support/Steam`) e Linux (nativo, Flatpak e Snap), riavvio di Steam su macOS/Linux e pulizia POSIX del mini-browser.
  - **Rifinitura UI macOS e Linux (`virtual_table.py`, `app.py`, `start.sh`):** clic destro macOS (`<Button-2>` / `Ctrl+Clic`), scorrimento fluido trackpad & X11, icona PNG e script `start.sh`.
- **Packaging multipiattaforma e CI su 4 OS:** genera `.ico`/`.png`/`.icns` e pubblica **8 asset** a ogni release: Windows (`.exe` portatile e installer), macOS ARM64 (`.dmg`), Linux x86_64 e ARM64 (`.tar.gz` + `install.sh` e `.deb`), ZIP sorgente e pacchetto GHCR.

## [0.27.1] – 2026-12-14

### Corretto
- **Tabella Achievement e coda di avvio ora coincidono 1:1 (nessun salto all'avvio) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - In precedenza i giochi già in `achievements_done.json` con achievement protetti/DLC residui comparivano in cima come **`○ aperto`** prima dell'avvio e venivano poi saltati allo start, facendo cambiare bruscamente la lista.
  - Ora ricevono lo stato dedicato **`✔ verificato (protetto)`** (`ROW_CHECKED`) sotto i veri giochi aperti, così l'ordine in tabella corrisponde esattamente alla coda di avvio.
- **Menu contestuale con clic destro nella tabella (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Clic destro su un gioco verificato/completato in **🏆 Achievement** offre **↻ Ricontrolla achievement** (rimettendolo in coda dal vivo), oltre ad aprire la pagina Steam e copiare l'AppID.

## [0.27.0] – 2026-12-14

### Aggiunto
- **Ordine configurabile per panoramica e sblocco degli achievement (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nuovo menu **Ordine** subito sopra la tabella **🏆 Achievement** (sincronizzato in **Impostazioni → Extra**), salvato come `achievements_order` in `config.json`, con **7 modalità**:
    - **📈 Avanzamento (più vicini al 100 %)** *(predefinito)*
    - **🏆 Più achievement prima (dal più alto al più basso)**
    - **🏆 Meno achievement prima (dal più basso al più alto)**
    - **🎯 Più achievement aperti prima**
    - **🔤 Nome (A → Z)** e **🔤 Nome (Z → A)**
    - **🎲 Casuale** – stabile tra gli aggiornamenti con pulsante **🔀 Rimescola**
  - **Riordino dal vivo e sincronizzazione esatta:** Cambiare ordine aggiorna subito la tabella, l'anteprima e qualsiasi coda achievement **già attiva** (`Scheduler.reorder_pending`) senza interrompere i giochi in corso.

## [0.26.2] – 2026-12-14

### Corretto
- **I test casuali e di cooldown falliti tornano subito alla posizione originale (niente più righe verdi bloccate) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - In precedenza i test casuali in `run_deep_sanity_probe()` impostavano `CLAIM_CLAIMING` (fissati in cima in verde) senza ripristinare lo stato in caso di errore, accumulando righe bloccate in cima alla lista.
  - Ora i test casuali falliti (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) e le sonde di cooldown in background emettono subito `waiting`, riportando ogni pacchetto esattamente al proprio rango ordinato originale (`○ In attesa`).
  - Risolta una race condition tra thread worker e UI in `_upsert_free_row(..., update_state=False)`, con pulizia automatica di eventuali stati `CLAIM_CHECKING` / `CLAIM_CLAIMING` residui al riavvio post-cooldown o allo stop.
- **Colori di stato più chiari nella tabella Free Packages (`src/steam_idle/app.py`):**
  - **Ambra (`#f0b429`)** identifica ora le richieste in corso (`⏳ Controllo…` / `▶ Aggiunta…`), mentre il **Verde (`#a4d007`)** è riservato solo ai pacchetti **realmente aggiunti** (`✔ Aggiunto`).

## [0.26.1] – 2026-12-14

### Migliorato
- **Test casuale sull'intero catalogo contro blocchi di 3+ pacchetti bloccati (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Prima di dichiarare cooldown dopo 3 rifiuti `HTTP 500` consecutivi, testa fino a **2 nuovi pacchetti casuali da tutta la lista** (se uno riesce, conferma che non c'è cooldown e fa avanzare il salto automatico 3×); anche le sonde di cooldown scelgono pacchetti casuali.

## [0.26.0] – 2026-12-14

### Aggiunto
- **Menu contestuale con clic destro per saltare pacchetti manualmente (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Clic destro su qualsiasi riga di **🎁 Free Packages** per **⏭ Salta pacchetto** (o annulla), aprire la pagina Steam o copiare AppID/SubID; ha effetto immediato anche durante un cooldown e appare come **👤 Saltato manualmente** in **`X saltati ↗`**.

## [0.25.1] – 2026-12-14

### Migliorato
- **Barre di scorrimento sempre visibili, più grandi e ad alto contrasto (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Altezza minima del 10 % del cursore anche con 25.000–100.000+ righe, larghezza permanente ~19 px blu acciaio con linee di presa, layout protetto da ritagli e sostituzione della barra a scomparsa nella scheda **📜 Log**.

## [0.25.0] – 2026-12-14

### Aggiunto
- **Salto automatico dei pacchetti gratuiti non riscattabili dopo 3 rifiuti confermati (`src/steam_idle/freepackages.py`):**
  - Se un singolo pacchetto fallisce 3 volte fuori da un cooldown reale (confermato da un altro riscatto riuscito, es. blocco regionale `HTTP 500`, configurabile in **Impostazioni → Free Packages**), viene saltato automaticamente e i test di cooldown ruotano per evitare blocchi.
- **Link cliccabile «X saltati ↗» sotto «Aggiunti» (`src/steam_idle/app.py`):**
  - Apre l'elenco dettagliato dei pacchetti saltati con motivo, categoria, ricerca, doppio clic sulla pagina Steam e pulsanti **↻ Riprova**.

## [0.24.0] – 2026-12-14

### Aggiunto
- **Log di debug continuo configurabile (`src/steam_idle/debug_log.py`):**
  - **Tre livelli di registrazione** selezionabili in **Impostazioni → Extra** e direttamente nella barra della scheda **📜 Log** (`off` nessun file, `important` predefinito per eventi principali/errori, e `all` con traccia completa di tutti i sottosistemi inclusi `worker --debug`, HTTP, CDP, pool 32 slot e hook per eccezioni).
  - **File unico continuo con righe vuote a ogni riavvio:** Tutti i log vengono accodati a `steam_idle.log` senza mai sovrascrivere, inserendo **3 righe vuote** e un banner di sessione a ogni avvio.
  - **Oscuramento automatico dei segreti** (chiave API, `sessionid`, `steamLoginSecure`) e nuova barra strumenti in **📜 Log** (apri file/cartella, mostra dettagli debug nella finestra, dimensione live, svuota).

## [0.23.1] – 2026-12-14

### Risolto
- **Acquisizione cookie del Mini-Browser con Microsoft Edge su Windows 11 (`src/steam_idle/steam_login.py`):**
  - Risolve l’annullamento prematuro causato dal compat-layer di Edge (`--edge-skip-compat-layer-relaunch`), monitora la finestra via CDP, chiude in modo pulito con `Browser.close` (zero processi orfani) e reindirizza alla home di Steam Store invece di `/account/licenses/`.

## [0.23.0] – 2026-12-14

### Aggiunto
- **Mini-Browser integrato per login Steam e rinnovo automatico 24 h (`src/steam_idle/steam_login.py`):**
  - **Pulsante one-click `🌐 Steam Login`** in **🎁 Free Packages** e **Impostazioni** – basta copiare manualmente `sessionid` e `steamLoginSecure` da F12!
  - Apre un mini-browser pulito (Edge/Chrome/Brave) su `store.steampowered.com/login/` con profilo isolato (`steam_login_profile`), acquisisce e verifica automaticamente i due cookie e si chiude da solo.
  - **Rinnovo automatico notturno 24 h:** Con «Ricordami» attivo, la pipeline rinnova in background (`--headless=new`) i cookie scaduti senza fermarsi. Include pulsante per eliminare il profilo.

## [0.22.0] – 2026-12-14

### Aggiunto
- **Evidenziazione riga al clic e doppio clic per aprire la pagina Steam (`VirtualTable`):**
  - Cliccare una riga in **🎁 Free Packages**, **⏱ Tempo di gioco** o **🏆 Obiettivi** evidenzia l’intera riga (`#2e5c8a`) mantenendo la selezione legata al titolo anche durante scorrimento e riordino live.
  - Doppio clic (o `Invio`) apre direttamente la pagina Steam Store (`/app/<appid>/` o `/sub/<subid>/`).

### Risolto
- **Crash `UnicodeEncodeError: 'charmap'` del worker nell’`.exe` (`entry.py` & `worker.py`):** Forza UTF-8 (`errors="replace"`) su `stdout`/`stderr` così gli obiettivi con caratteri Unicode/emoji non causano più popup di errore.
- **Copertura catalogo Free Packages al 100 %:** Usa l’ordinamento deterministico `Released_DESC` eliminando il 15–35 % di duplicati della ricerca per Rilevanza e aggiorna automaticamente le vecchie cache incomplete.
- **Avviso non bloccante per sessione scaduta di notte e refresh automatico di `sessionid`:** Riesegue `verify_session()` prima di fermarsi e mostra un avviso inline senza bloccare l’interfaccia.

## [0.21.0] – 2026-12-14

### Risolto
- **La scansione di Free Packages non si ferma più dopo poche migliaia di elementi (`src/steam_idle/freepackages.py`):**
  - **Ripresa automatica dopo `HTTP 429` con conto alla rovescia:** Salva subito la cache, rallenta il ritmo in modo adattivo (`0,4 s` base), attende il rate-limit di Steam (`15 s → 30 s → 60 s …`) con conto alla rovescia live e prosegue automaticamente fino al 100 %.
  - **Ripristino da `5xx`, `IncompleteRead` e pagine vuote:** Gestisce `http.client.HTTPException`, ritenta automaticamente errori temporanei di rete/JSON e pagine vuote a metà catalogo senza mai interrompere silenziosamente la scansione.

## [0.20.0] – 2026-12-14

### Aggiunto
- **Aggiornamento automatico (all’avvio e in esecuzione) + Modalità Standby / Pausa per nuovi giochi:**
  - **Libreria aggiornata all’avvio:** Cliccare **▶ Avvia** in **⏱ Tempo di gioco** o **🏆 Obiettivi** ricarica sempre la libreria Steam (incluso lo stato aggiornato degli obiettivi).
  - **Aggiornamento periodico live (`auto_refresh_minutes`, predefinito `3 min`, `0 = disattivo`):** Durante l’esecuzione o in standby aggiorna la libreria in background e accoda subito i nuovi giochi.
  - **Risveglio immediato da Free Packages:** Quando **🎁 Free Packages** riscatta nuovi giochi, un aggiornamento automatico risveglia subito **🏆 Obiettivi** e **⏱ Tempo di gioco**.
  - **Modalità Standby / Pausa (`watch_for_new_games`, attiva di default):** Terminati i giochi aperti, resta in **⏸ Standby** (badge ambra + conto alla rovescia) in attesa di nuovi giochi fino allo **■ Stop** manuale. **Ricarica** funziona anche dal vivo.

## [0.19.0] – 2026-12-14

### Aggiunto
- **Tabelle virtualizzate complete (`src/steam_idle/virtual_table.py`) – TUTTI i pacchetti scorrevoli a 60 FPS:**
  - **🎁 Free Packages:** Rimosso completamente il vecchio limite di 450 righe visibili. Ogni singolo pacchetto caricato e importato (10.000–66.000+ elementi) è ora presente nell’elenco scorrevole – Attivi → tutti In attesa → tutti Aggiunti/Saltati → tutti Già posseduti – con nuova colonna **`#`** e indicatore live dell’intervallo visibile.
  - **⏱ Tempo di gioco e 🏆 Obiettivi:** Anche la tabella della libreria usa ora `VirtualTable`, restando fluida oltre 10.000 titoli.
  - **Cache della proprietà locale:** Le letture di `packageinfo.vdf` restano in cache per 30 s così lo streaming in tempo reale di oltre 66.000 pacchetti non rallenta mai l’interfaccia.

## [0.18.0] – 2026-12-14

### Aggiunto
- **ETA adattiva in tutte e 3 le modalità (`eta.py` + `eta_stats.json`):**
  - **⏱ Tempo di gioco:** Durata residua e data/ora prevista prima e durante l'esecuzione, tenendo conto del pool da 32 slot (o `∞` in modalità infinita).
  - **🏆 Achievement:** Stima basata sugli achievement aperti, sul ritardo impostato e sull'overhead reale appreso (`grezza` → `in apprendimento` → `precisa`).
  - **🎁 Free Packages:** Scheda **ETA** con stima iniziale, protezione contro il picco dei primi 90 s e apprendimento del ritmo su più giorni salvato in `eta_stats.json` + ETA di scansione dal vivo.

## [0.17.0] – 2026-12-13

### Aggiunto
- **Pool condiviso da 32 slot (`SteamSlotPool`) e avvio/arresto indipendenti:** **⏱ Tempo di gioco**, **🏆 Achievement** e **🎁 Free Packages** ora si avviano e fermano separatamente, con avviso in tempo reale a `32 / 32` che eventuali altri giochi reali non registreranno tempo.
- **Ore max per sessione `0 = disattivo` e modalità infinita (`∞`):** Impostando `0` vale solo l'obiettivo ore; con entrambi a `0` continua all'infinito fino a Stop (con avviso chiaro).
- **Streaming live di TUTTI i Free Packages + cache su disco (`free_cache.json`):** Nessun limite a 250 né `x/50`: carica e ordina in tempo reale tutti i pacchetti nella tabella salvando la cache in Documenti.

### Modificato
- **Rimossa la vecchia casella «Sblocca achievement» da Extra:** Tempo di gioco e Achievement sono ora del tutto separati.

## [0.16.0] – 2026-12-13

### Aggiunto
- **Controllo automatico del cooldown (`free_cooldown_probe_enabled`, ogni 60 s predefinito):**
  - Testa periodicamente il primo pacchetto rifiutato durante il limite mobile di 50/ora di Steam per riprendere subito appena si liberano slot invece di attendere 61 minuti.
- **Riavvio dall'inizio senza perdite dopo il cooldown:** Tutti i titoli rifiutati durante il cooldown vengono conservati e ritentati dall'inizio della lista in ordine decrescente di achievement.

### Modificato
- **🎁 Free Packages spostato dentro Panoramica (`⏱` / `🏆` / `🎁`):** Panoramica e filtri di ricerca più compatti; sessione web e opzioni della pipeline spostati in **Impostazioni** (con pulsante rapido **⚙ Session & Pipeline**).

## [0.15.0] – 2026-12-13

### Aggiunto
- **Panoramica live dettagliata in 🎁 Free Packages:** tabella a 6 colonne con colori e motivo/dettaglio, barra di avanzamento e banner di cooldown.
- **Ordine `🏆 Più achievement prima`:** recupera il conteggio esatto degli achievement e ordina in modo decrescente.
- **Pulsante ✔ Testa sessione:** verifica `sessionid` e `steamLoginSecure` su `store.steampowered.com/account/licenses/`.

### Risolto
- **Gestione `CookieJar` reale:** risolve il loop 302 che saltava le pagine dello store Steam e ora rileva ogni `AddFreeLicense(subid)`.
- **Rilevamento cooldown affidabile (50/ora):** riconosce HTTP 429, codici 53/84 e 3 rifiuti consecutivi senza salvare gli errori in `claimed_free.json`.

## [0.14.0] – 2026-12-13

### Aggiunto
- **Scheda 🎁 Free Packages & Pipeline automatica (gira in background senza mai sospendersi come una scheda browser):**
  - Ricerca dettagliata su Steam Store con preset (**TUTTI**, **Tutti senza demo**, **Senza demo + achievement**, **Giochi + achievement**), filtri per tipo, parola chiave e anteprima live.
  - Importazione di liste/script **SteamDB** (`steamdb.info/freepackages/`) saltando i pacchetti già posseduti da `packageinfo.vdf`.
  - Collega **1. Aggiunta Free Packages (limite 50/ora + cooldown automatico) → 2. Ricarica libreria → 3. Achievement → 4. Ore di gioco** con ciclo continuo opzionale; cookie solo in RAM per default.

## [0.13.0] – 2026-12-13

### Aggiunto
- **Pulizia automatica dei residui Steam (`cleanup_steam_leftovers`, attiva per impostazione predefinita):** rimuove al termine di ogni gioco non installato la cartella vuota `steamapps/shadercache/<appid>` (0 file) e la chiave di registro orfana `HKCU\Software\Valve\Steam\Apps\<appid>`, senza mai toccare i giochi installati.
- **Pulsanti di manutenzione nelle Impostazioni:** **🧹 Pulisci ora i residui Steam** e **🔄 Riavvia Steam** (riavvio pulito senza disconnessione per azzerare lo stato temporaneo «installato»).
- Avviso chiaro in dashboard, impostazioni e registro sul fatto che i giochi non installati occupano 0 byte e tornano subito «non installati» riavviando Steam.

### Modificato
- I worker non impostano più `SteamOverlayGameId`, evitando l'aggancio inutile di Steam Overlay.

## [0.12.0] – 2026-12-13

### Aggiunto
- **Chiave API e SteamID64 facoltativi (funziona subito senza configurazione):**
  - Senza chiave Steam Web API, l'app rileva automaticamente l'account attivo da `config/loginusers.vdf` (o `userdata/`), carica la libreria dal client Steam locale e legge gli achievement in cache da `appcache/stats/*.bin` in meno di 1 s.
  - Con chiave API inserita, resta attiva in **modalità ibrida** (Web API + cache locale) per ore cloud complete su tutti i dispositivi e conteggio totale degli achievement.
- Indicatore **Modalità attiva**, finestra **ℹ️ Pro e contro** nelle Impostazioni e tabella comparativa in `README.md`.

### Modificato
- Al primo avvio senza chiave API non viene più forzata la scheda Impostazioni: la libreria locale si carica subito.

## [0.11.0] – 2026-12-13

### Aggiunto
- Impostazione separata **Giochi contemporaneamente (1–32)** per la modalità achievement (`achievements_max_parallel`, predefinito: **1**), del tutto indipendente dal limite del tempo di gioco.
- L'anteprima dal vivo, la finestra di conferma e la scheda **In esecuzione** mostrano ora il limite dedicato agli achievement.

## [0.10.1] – 2026-12-13

### Corretto
- Cliccando su **Avvia (Start)** nella vista **🏆 Achievement** ora si avvia direttamente la modalità achievement (invece di tornare al tempo di gioco) e l'etichetta del pulsante si adatta automaticamente.
- Aggiunta un'anteprima dal vivo in **Impostazioni → Ritmo achievement** per chiarire subito `Max. per gioco (0 = tutti)` e `Intervallo (sec.)`.
- La modalità tempo di gioco con achievement attivi ora salta i giochi senza achievement aperti e gli achievement protetti dal server non bloccano più il completamento.

## [0.10.0] – 2026-12-13

### Aggiunto
- **Panoramica completa degli achievement** accanto a quella delle ore di gioco, commutabile direttamente (**⏱ Tempo di gioco** | **🏆 Achievement**):
  - Mostra tutta la libreria (in esecuzione, con achievement aperti, completati al 100 %, senza achievement, esclusi e filtrati) con `sbloccati / totali`, barra di avanzamento per gioco e stato.
  - Barra di avanzamento globale degli achievement caricata in background tramite l'API batch di Steam (`GetTopAchievementsForGames`), con aggiornamenti in tempo reale a ogni sblocco.
- **Mostra elenco** ora si adatta alla vista attiva (coda delle ore o giochi con achievement aperti).

### Modificato
- **🏆 Solo achievement** ora salta automaticamente i giochi già al 100 % (e quelli con 0 achievement) senza avviare worker inutili e passa automaticamente alla vista **🏆 Achievement**.

## [0.9.0] – 2026-12-13

### Aggiunto
- Ritmo configurabile degli achievement (sia per **Solo achievement** sia per il tempo di gioco):
  - **Max. per gioco** (`--achievements-max`, `0 = tutti`): limita quanti achievement sbloccare per gioco in una sessione; i giochi con achievement ancora bloccati non vengono segnati come completati in `achievements_done.json`.
  - **Intervallo (sec.)** (`--achievements-delay`, `0 = istantaneo`): attende i secondi impostati tra uno sblocco e l'altro chiamando `StoreStats()` dopo ogni singolo achievement per ottenere timestamp separati, con arresto immediato.
- **Cartella dati** condivisa e selezionabile nelle Impostazioni (predefinita: `Documents\Steam Idle Automation`, condivisa tra installer, `.exe` portatile e sorgenti), scegliendo tra **Documenti (condivisa)**, **Accanto al programma (portatile)**, **AppData** e **Cartella personalizzata…** con pulsanti **Sfoglia** e **Apri** e importazione automatica iniziale.

### Modificato
- La scheda Impostazioni è ora scorrevole così Salva e Ripristina restano sempre raggiungibili anche su schermi piccoli o con DPI elevato.

## [0.8.2] – 2026-12-13

### Corretto
- Gli achievement ora funzionano anche con copie di `steam_api64.dll` dell'SDK 1.35–1.49 che non esportano `SteamAPI_SteamUserStats_v011` né `SteamUserStats()`: il wrapper ora ottiene `ISteamUserStats` tramite `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` con la versione ABI esatta rilevata dagli export della DLL.
- `load_stats()` ora attende che lo stato reale degli achievement dell'utente arrivi da Steam (non solo il conteggio), ritenta `StoreStats()` una volta se necessario e salta le vecchissime DLL senza API flat durante la ricerca automatica.

## [0.8.1] – 2026-12-13

### Corretto
- Il workflow di rilascio per Windows ora esegue lo smoke test degli eseguibili tramite `python packaging/build.py --smoke-test` (`subprocess.run`) invece di PowerShell, assicurando il caricamento affidabile del `.exe` portatile e del `Setup.exe` su GitHub Releases.

## [0.8.0] – 2026-12-13

### Aggiunto
- Lettore locale della cache del client Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` e `userdata/<id>/config/localconfig.vdf`): trova licenze gratuite, giochi mai avviati o con pochi minuti e app/strumenti posseduti che la Steam Web API omette, con il tempo di gioco locale reale e i dati sugli achievement.
- Eseguibili Windows pronti all'uso – senza bisogno di installare Python:
  - **Portatile (Portable)** (`SteamIdleAutomation-v0.8.0-portable.exe`): un singolo `.exe` autonomo che salva impostazioni, avanzamento e log nella stessa cartella.
  - **Programma di installazione (Installer)** (`SteamIdleAutomation-v0.8.0-setup.exe`): installer Inno Setup con voce nel menu Start, collegamento opzionale sul desktop, disinstallazione e dati salvati in `%APPDATA%\Steam Idle Automation`.
- Rilevamento automatico di `steam_api64.dll` nei giochi Steam installati (preferendo una DLL moderna a 64 bit con supporto achievement; una DLL copiata manualmente accanto al programma ha comunque la priorità).
- Icona dell'app (`assets/icon.ico`), script di build locale (`packaging/build.py`) e build automatiche per Windows su GitHub Actions.

### Modificato
- Gli eseguibili pacchettizzati avviano i worker in background tramite `--worker` anziché `python -m steam_idle.worker`.
- Il riepilogo della libreria nel log ora conta tutte le app e gli strumenti rilevati localmente, non solo quelli installati.

## [0.7.0] – 2026-12-13

### Aggiunto
- Più fonti: licenze gratuite (`include_free_sub`), titoli non ancora verificati da Valve, tutte le app/strumenti/programmi installati in qualsiasi cartella della libreria Steam e i tuoi AppID.
- Filtri nella panoramica: Giochi, Gratis, App e strumenti, AppID propri, più una ricerca per nome. Vengono avviati solo i titoli che superano i filtri.
- Pulsante 🔄 Ricarica; la libreria si carica automaticamente all'apertura della finestra.

### Modificato
- La panoramica mostra sempre l'intera libreria: tipo, ore (giocate / obiettivo), avanzamento in percentuale e stato (in corso, in attesa, aperto, completato, escluso, filtrato) per ogni titolo. I titoli in corso sono in cima.
- La barra di avanzamento complessiva ora copre l'intera libreria (i titoli esclusi e filtrati non contano).

### Corretto
- Un messaggio di errore durante il caricamento della libreria poteva far chiudere la finestra invece di essere mostrato.

## [0.6.0] – 2026-12-13

### Aggiunto
- Pulsante «🏆 Solo obiettivi»: sblocca tutti gli obiettivi di ogni gioco che ne ha, senza accumulare tempo di gioco. Ogni gioco resta aperto solo pochi secondi, fino al numero impostato in contemporanea. La lista di esclusione resta valida; i giochi senza obiettivi vengono saltati.
- File di avanzamento separato `achievements_done.json`; l'elenco dei completati mostra gli obiettivi sbloccati per gioco e il registro il totale della sessione.
- Opzione del worker `--achievements-only`.

## [0.5.0] – 2026-12-13

### Modificato
- «Salta oltre» è ora il **tempo di gioco obiettivo**: ogni gioco gira solo finché supera di poco l'obiettivo (+6 minuti di margine), ad es. 12,5 h giocate e obiettivo 13 h → gira 0,6 h. «Ore per gioco» è ora il limite per una sessione.
- La coda inizia dai giochi più vicini all'obiettivo. L'elenco mostra quanto girerà ogni gioco e la stima del tempo rimanente usa la durata di ciascun gioco.
- Un gioco interrotto dal limite non viene segnato come completato e riprende alla sessione successiva.

## [0.4.0] – 2026-12-13

### Aggiunto
- Panoramica dal vivo: tabella dei giochi in corso con stato, tempo trascorso, tempo rimanente e barra di avanzamento; schede per in corso, in attesa, completati e tempo rimanente totale; barra di avanzamento complessiva; elenchi “Prossimi” e “Completati in questa sessione”.
- Design scuro moderno con schede (Panoramica, Impostazioni, Registro).

### Modificato
- Le impostazioni sono raggruppate e spiegate; il campo AppID di test è chiaramente indicato come solo per il pulsante Test, e la panoramica spiega che Avvia carica automaticamente l'intera libreria.

## [0.3.0] – 2026-12-13

### Aggiunto
- Interfaccia grafica (`start.bat`): campi per chiave API (nascosta), SteamID64, ore per gioco, giochi contemporanei, limite di ore, lista di esclusione, obiettivi e lingua; pulsanti Test, Mostra elenco, Avvia, Ferma e Azzera elenco completati; log in tempo reale e riga di stato.
- Caricamento della libreria tramite `IPlayerService/GetOwnedGames`, inclusi i giochi free-to-play avviati, con messaggi chiari per chiave errata o profilo privato.
- Coda fino a 32 giochi contemporanei che salta i giochi completati, esclusi e molto giocati; progressi salvati in `done.json`, impostazioni in `config.json`.
- Durata totale stimata nella vista elenco.
- Chiusura pulita di tutti i giochi con Ferma e alla chiusura della finestra.
- File di log `steam_idle.log` (interfaccia) e `test_worker.log` (script di test).

## [0.2.0] – 2026-12-13

### Aggiunto
- Processo in background `steam_idle.worker`: si registra su Steam con l'AppID di un gioco tramite `steam_api64.dll` (ctypes), resta attivo per un tempo stabilito e si chiude in modo pulito.
- Supporto per diverse versioni dell'SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e il vecchio accesso; `RequestCurrentStats` facoltativo).
- Sblocco facoltativo di tutti gli obiettivi (`--achievements`, disattivato per impostazione predefinita).
- Arresto tramite file di stop, controllo del processo padre o Ctrl+C.
- `test_worker.bat`: test con doppio clic con l'AppID 480 (Spacewar) per 2 minuti.
- Test automatici con librerie Steam simulate e un workflow di test.

## [0.1.1] – 2026-12-13

### Corretto
- Il workflow di rilascio ora scarica il codice con git direttamente, perché `actions/checkout` non supporta i repository SHA-256.

## [0.1.0] – 2026-12-13

### Aggiunto
- Struttura del progetto: README, licenza MIT, `.gitignore`, registro delle modifiche.
- Workflow automatico di rilascio e pacchetto (GitHub Actions).
- Guida all'installazione e tabella di marcia.
- Traduzioni di README e registro delle modifiche in 16 lingue (`docs/i18n/`).
