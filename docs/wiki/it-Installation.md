# Installazione

## 1. Scegliere il file giusto

Apri [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) e scarica il file per il tuo sistema (`X.Y.Z` è la versione):

| Sistema | File | Cos'è |
|---|---|---|
| Windows – entrambi | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | un installer animato per entrambi i programmi e entrambe le architetture (x64/ARM64), spunta ciò che vuoi |
| Linux – entrambi i programmi | `…-Linux-Setup.run` | un Setup per entrambi i programmi: `sh <file>`, scegli Python, Flutter o entrambi; mostra nuova installazione o aggiornamento; animato, sceglie da solo x86_64 o ARM64 |
| macOS – entrambi i programmi | `…-macOS-Setup.dmg` | entrambe le app in un'immagine disco: trascina quella/e che vuoi in *Applicazioni* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | installer / un file, senza installazione |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | installer / un file, senza installazione |
| Windows ARM64 (es. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | finestra nativa ARM64; la parte Steam gira nell'emulazione x64 di Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | trascina in *Applicazioni* / decomprimi e avvia |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | pacchetto / archivio con `install.sh` / un file |
| Linux arm64 | lo stesso con `arm64` | |
| Android | `…-Android.apk` | app per telefono, vedi [Telecomando dal telefono](it-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | installa con Sideloadly |
| Codice sorgente | `steam-idle-automation-….zip` | avvia con `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | plugin per Decky Loader, non decomprimere, vedi [Steam Deck](it-Phone-Remote#steam-deck-435) |

**Setup o Portable?** Setup = installato come ogni programma, con voce nel menu Start e disinstallazione. Portable = un file da mettere ovunque (anche su chiavetta USB); lo cancelli ed è sparito.

## 2. Installare

- **Setup di Windows:** doppio clic, conferma la domanda di Windows (UAC), clicca *Avanti* fino a *Fine*. Un Setup più recente aggiorna semplicemente il programma: salta le pagine di licenza e cartella e mostra solo *Mantieni il collegamento sul desktop* (spuntata se il collegamento è sul desktop – togli la spunta per eliminarlo). Se il programma è in esecuzione, il Setup chiede prima e lo chiude (con delicatezza, con la forza dopo 6 secondi).
- **Setup Windows (animato):** `…-Windows-Setup.exe` mostra per ogni programma se viene installato da zero o aggiornato, chiude prima un programma in esecuzione e copia con un elenco di file in diretta. Se l'animazione non può avviarsi (o con `/VERYSILENT`) parte la procedura guidata classica. Tutti gli altri file della tabella – Setup singoli, Portable, macOS, Linux – sono in `…-All-Files.zip` nella pagina della release.
- **Pagina delle versioni più ordinata (3.9.4):** ogni piattaforma ha una riga con un riquadro Setup e uno Portable. Novità: un `…-Portable.zip` per piattaforma con entrambi i programmi. I file per Mac e iPhone seguono dopo il rilascio.
- **Setup Linux (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Dalla 4.0.3 un solo file per x86_64 e ARM64 con la stessa finestra animata di Windows. Senza desktop, o se la finestra non si apre, chiede un menu semplice (`--classic` lo usa sempre). Mostra per ogni programma nuova installazione o aggiornamento, chiede quale/i vuoi (finestra o menu testuale), chiude prima un programma in esecuzione e installa nella tua cartella utente (niente `sudo`). Senza domande: `--yes --all` (oppure `--python` / `--flutter`).
- **Portable Windows:** doppio clic sul `.exe`. SmartScreen può avvisare («autore sconosciuto») – *Ulteriori informazioni → Esegui comunque*.
- **macOS:** apri il `.dmg`, trascina l'app in *Applicazioni*. Primo avvio: clic destro → **Apri** (l'app non è firmata da Apple). Oppure nel Terminale: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** decomprimi, poi `./install.sh` (senza `sudo`).
- **Linux AppImage:** rendi eseguibile con `chmod +x` (o *Proprietà → Consenti esecuzione*), poi doppio clic.

## 3. Cos'altro serve

- Il **client Steam**, avviato e con accesso effettuato (per ore di gioco e obiettivi).
- Facoltativo: una **chiave Steam Web API** per ore cloud esatte – vedi [Primi passi](it-Getting-Started).
- Il programma usa **automaticamente** lo `steamclient64.dll` di Steam (`steamclient.so` / `steamclient.dylib`): non serve alcun gioco installato. Lo `steam_api64.dll` di un gioco è solo un'opzione di debug nelle impostazioni.

## Aggiornamenti

Ogni programma cerca una nuova release all'avvio (disattivabile: `check_updates`). Mostra prima le modifiche comuni ai due programmi, poi le proprie, e scarica solo i propri file.

**Dalla 3.6.8 – aggiornamento in pochi secondi, senza installer:** un aggiornamento trovato viene scaricato in background (`…-Update.zip`, impostazione `update_mode`). Poi compare **⟳ Update now**; un clic sostituisce i file del programma e riavvia l'app in pochi secondi. I giochi di Tempo di gioco e Obiettivi in corso continuano e vengono ripresi dalla nuova versione. Una copia portable passa in una cartella `Steam Idle Automation (Python)` / `(Flutter)` accanto al primo aggiornamento.

**Dalla 3.9.3 – anche se installato per tutti gli utenti (Programmi):** Windows chiede una volta se il programma può apportare modifiche; dopo *Sì* l'aggiornamento funziona allo stesso modo, senza Setup e con i giochi in corso. Una copia con i dati accanto al programma e una copia avviata dal codice sorgente usano ancora il Setup o la pagina di download.

**4.2.0 – Aggiornamenti automatici, come sul telefono:** **Tre livelli:** disattivati, solo scaricare e avvisarti (come prima) o installare da solo. I giochi in corso continuano; la finestra sparisce per qualche secondo e torna dov'era, oppure resta nascosta se lo era. **Un buon momento:** l'installazione automatica aspetta che tu non usi il programma da un po'. Puoi anche scegliere: nessuno al PC, nessun gioco in corso, solo subito dopo l'avvio o immediatamente, e solo a certe ore. Prima compare un avviso con *Più tardi*, e una versione che non ha funzionato non viene mai ritentata da sola. **Quando e quanto spesso cerca:** da ogni minuto a ogni qualche mese, oppure a un'ora e in un giorno fissi. Con intervalli brevi legge solo il numero dell'ultima versione, così il limite di GitHub non viene raggiunto. **Niente più domanda di Windows:** se il programma è installato per tutti gli utenti, puoi permettere gli aggiornamenti una volta nelle impostazioni. Un'attività dell'Utilità di pianificazione di Windows fa allora una sola cosa: scaricare da GitHub l'ultima versione completa di questo programma, controllarla e metterla al suo posto. Puoi revocare il permesso in qualsiasi momento, e il programma stesso continua a funzionare senza diritti di amministratore. **Un ultimo clic:** il passaggio alla 4.2.0 ha ancora bisogno di te. Tutte le opzioni sono in `config.json` (`update_mode`, `update_check_*`, `update_install_when` e altre).

**4.2.3 – Aggiornamenti automatici e Free Packages:** **Free Packages non blocca più gli aggiornamenti:** un Free Packages in corso contava come occupato anche quando aspettava solo la fine della pausa di Steam, che spesso dura ore. Un aggiornamento automatico quindi non aveva mai il suo turno. Ora si installa durante quella pausa; se si stanno riscattando pacchetti, aspetta al massimo dieci minuti. **Riprende da dove era:** dopo l'aggiornamento Free Packages continua da solo, con il resto della pausa e il numero di pacchetti già riscattati.

**4.2.4 – Free Packages dopo un aggiornamento:** **Continua anche senza accesso salvato:** se l'opzione per ricordare l'accesso a Steam era disattivata, Free Packages poteva restare spento dopo un aggiornamento, perché due parti del programma leggevano l'accesso dal mini-browser nello stesso momento e si ostacolavano. Ora una aspetta l'altra. **Un avvio lento non crea problemi:** l'app Flutter aspetta che ci siano la libreria e l'accesso invece di tralasciare Free Packages in silenzio.

**4.2.5 – Il tempo di gioco viene contato una sola volta:** **Dopo un aggiornamento:** i giochi che restano in esecuzione durante un aggiornamento mostrano di nuovo le ore giuste. Prima il tempo già giocato poteva essere contato due volte: un gioco mostrava 29,5 ore anche se ne aveva solo 22. I giochi sono sempre terminati al momento giusto, era sbagliata solo la visualizzazione. Nell'app Flutter riguardava solo i giochi avviati a 0 ore. **Dopo uno stop o una pausa:** una sessione non viene più sommata a ore che Steam ha già aggiornato. Prima questi giochi erano considerati finiti e venivano saltati all'avvio successivo, fino al riavvio del programma.

**4.2.6 – Un unico posto per tutte le cartelle:** **Ogni cartella al suo posto:** impostazioni e progressi, cache, immagini del negozio, copie dei salvataggi, screenshot e registri stanno in un'unica panoramica. Ognuna può avere un posto tutto suo, oppure tutto va in una sola cartella. *Predefinito* riporta indietro ciascuna in qualsiasi momento. **Copiare, confrontare e solo dopo eliminare:** scegli i nuovi posti e conferma. Il programma copia ogni file, confronta la copia con l'originale e solo dopo elimina l'originale. Se qualcosa va storto, tutto resta dov'era. Per impostazioni e cache il programma si riavvia una volta; i giochi in corso continuano. **Pronto per una reinstallazione:** se la cartella scelta contiene già impostazioni o cache del programma, chiede se usarle o metterle da parte. Così le cache su un'altra unità si possono riutilizzare dopo aver reinstallato Windows.

**4.1.6 – Il Setup aggiorna mentre i giochi sono in esecuzione:** **I giochi continuano:** puoi avviare un nuovo Setup per Windows o Linux mentre i giochi sono in esecuzione. Il programma cede i suoi giochi e chiude solo la finestra, il Setup sostituisce i file, poi il programma torna da solo nella nuova versione e riprende i giochi. **Ritorno sicuro:** se il programma non risponde o sono aperte due finestre, il Setup chiede e chiude prima il programma, come finora. Se il Setup viene annullato o si blocca, il programma torna comunque. **Dal prossimo aggiornamento:** il programma in esecuzione deve essere la 4.1.6 o più recente. Il passaggio alla 4.1.6 con il Setup lo chiude un'ultima volta.

**4.1.4 – Finestra di aggiornamento con tutto il registro delle modifiche:** Niente più aggiornamenti vuoti: una nuova versione è su GitHub da 10 a 30 minuti prima dei suoi file per Windows. In quel tempo il programma poteva offrire solo la pagina di download. Ora prende l’ultima versione completa, avvisa che ne è in preparazione una più recente e ricontrolla da solo. Finestra grande con tutte le versioni: prima tutte le versioni dalla tua in poi, sotto quelle più vecchie, con ricerca. Si apre anche senza aggiornamento (Impostazioni, «Registro delle modifiche»). Nella tua lingua: il testo viene dai registri tradotti su GitHub, in inglese dove manca una traduzione. Resta nella cartella della cache e si legge anche offline.

**4.2.8 – Gli aggiornamenti si annunciano (push):** **Essere avvisati invece di chiedere:** nuova scelta in *Impostazioni → Aggiornamenti → Durante l'esecuzione*: «Appena esce una versione (push)». Il programma tiene aperta una linea con il servizio gratuito ntfy.sh e viene avvisato appena una versione è pronta. Continua a guardare, scaricare e controllare tutto su GitHub, e guarda da solo una volta al giorno nel caso un messaggio vada perso. È spento finché non lo scegli, perché ntfy.sh vede il tuo indirizzo IP. **Ogni 5 minuti vuol dire ogni 5 minuti:** l'orario fisso con giorno, ora e minuto non c'è più. Se lo avevi scelto, ora vale l'intervallo impostato lì accanto. **Solo ciò che conta:** la finestra classica nasconde le opzioni di aggiornamento che non hanno effetto con la tua scelta.

**4.2.9 – La finestra torna com'era:** **Dopo un aggiornamento con la finestra ridotta a icona:** se la finestra era ridotta a icona quando si installava un aggiornamento, tornava piccola invece che ingrandita. Ora il programma ricorda com'era prima di essere ridotta a icona. **Spostata o nascosta:** una finestra ingrandita spostata su un altro monitor con Win + Maiusc + freccia si apre lì la volta successiva, e una finestra nascosta accanto all'orologio mantiene il suo ultimo posto.

**4.3.1 – Messaggi push sul telefono:** **Arriva anche con l'app del telefono chiusa:** un gioco ha raggiunto l'obiettivo, tutto è finito, qualcosa si è fermato, sono stati aggiunti nuovi pacchetti gratuiti. Il messaggio ora ti raggiunge anche fuori casa, senza che l'app sia in funzione. **Come funziona:** Apple non consente il push alle app installate con Sideloadly, perciò i messaggi li riceve l'app gratuita *ntfy* (iPhone e Android). Attiva, inserisci una volta il canale privato in ntfy, invia una prova. **Allarme quando il PC tace:** se il PC si blocca o perde corrente o Internet, il telefono suona dopo 30 minuti (regolabile). L'allarme è già pronto sul server e il PC continua a rimandarlo finché è vivo. **Anche dal telefono:** le app mobili hanno una nuova sezione che attiva il push, mostra e copia il canale e invia una prova. **Decidi tu:** disattivato per impostazione predefinita, perché i messaggi passano dal server ntfy. Puoi regolare che cosa viene segnalato, le ore di silenzio, il raggruppamento, l'importanza, un limite giornaliero, un server proprio e altro, anche nella modalità server senza finestra.

**4.3.5 – Stato dell'idle su Steam Deck:** **Direttamente in modalità Gioco:** un plugin per Decky Loader mostra nel menu di accesso rapido (pulsante …) cosa sta facendo il PC: tempo di gioco, achievement, pacchetti gratuiti, tempo rimanente e giochi in esecuzione. Può avviarli e fermarli e avvisa quando qualcosa è completato. **Cifrato come l'app per telefono:** lo stesso controllo del certificato del PC e gli stessi codici monouso. Confronti l'impronta una volta e scrivi il codice di 8 caratteri. **Come vuoi tu:** cosa viene mostrato, quali notifiche arrivano, ogni quanto controllare e la lingua si possono impostare, con valori consigliati. **Non ancora provato su un vero Steam Deck:** testato con la vera parte del programma per PC e una schermata di Steam imitata. Segnala cosa non va sul tuo Deck.

## Disinstallare

Windows: *Impostazioni → App → Steam Idle Automation (…) → Disinstalla*. Impostazioni e progressi in `Documenti/Steam Idle Automation` restano; cancella la cartella a mano se vuoi eliminare tutto.
