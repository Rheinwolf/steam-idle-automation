# FAQ e risoluzione problemi

## Domande

**Posso essere bannato?**
Sì, può succedere. La sezione 4 del [Contratto di sottoscrizione a Steam](https://store.steampowered.com/subscriber_agreement/) vieta i programmi automatizzati e cita come esempio il tempo di gioco simulato. Valve può quindi limitare o chiudere un account, anche senza preavviso. Anche singoli giochi possono avere regole proprie. Usa perciò il programma solo con il **tuo** account e **mai con giochi che hanno una protezione anti-cheat**: lì può portare a un ban. Lo sblocco degli achievement è disattivato di serie.

**Il gioco deve essere installato?**
No. È utile solo *un* gioco installato, perché si prende in prestito il suo `steam_api64.dll` – e dalla 0.7.3 nemmeno quello serve più (`steamclient64.dll` di Steam).

**Posso giocare normalmente nel frattempo?**
Sì. Dalla 0.7.2 l'idle va in pausa mentre giochi. Gli amici potrebbero vedere il gioco in idle come «in gioco». Dalla 1.5.2 anche quando giochi su un altro dispositivo, ad es. uno Steam Deck.

**Posso usare più account Steam?**
Sì, dalla 1.5.9: *Impostazioni → Account Steam* passa senza password tra gli account che Steam ricorda già. È connesso un solo account alla volta, quindi solo uno fa idle alla volta.

**Perché 30 giochi e non di più?**
Steam ne consente 32 contemporanei per account. 30 ti lascia margine.

**Il PC deve restare acceso?**
Sì, le ore contano solo mentre il programma è in esecuzione. Fermati e riprendi quando vuoi – i progressi sono salvati.

**Il programma Flutter per PC è terminato**
La sua ultima versione è la v2.2.8 e resta disponibile su [una pagina dedicata](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Una copia installata continua a funzionare, ma non riceve più aggiornamenti. Impostazioni e progressi sono condivisi: installa il programma di questa versione e continua. Le app per telefono restano e arrivano con ogni versione.

**Dov'è finito il programma quando l'ho chiuso?**
Con *Pulsante X della finestra: continua accanto all'orologio* continua a fare idle e resta come piccola icona nell'area di notifica in basso a destra della barra delle applicazioni (forse dietro la freccia ^). Cliccala per la panoramica; il menu riapre la finestra o *Esci*. Si cambia in *Impostazioni → Extra*.

**Ho trovato un bug / un problema di sicurezza.**
Bug: scrivici, vedi [Aiuto e contatti](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/it/SUPPORT.md). Problemi di sicurezza: segnalali in privato, vedi la [politica di sicurezza](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/it/SECURITY.md).

**Posso chiedere lo stato a Claude, ChatGPT o un'altra IA?**
Sì: *Impostazioni → Assistenti IA (MCP)*, vedi [Assistenti IA](it-AI-Assistants).

**Quali lingue parla il programma?**
Il programma Python ne parla 17: inglese, tedesco, francese, spagnolo, italiano, portoghese (Brasile), olandese, polacco, russo, ucraino, turco, giapponese, cinese (semplificato e tradizionale), coreano, arabo e hindi (1.4.0). Con *Impostazioni → Lingua: Auto / System* segue la lingua di visualizzazione di Windows e usa l'inglese se quella lingua manca. Un cambio vale dopo un riavvio. **Cambia idea quando vuoi:** in «Impostazioni → Lingue → Gestisci lingue» scarichi altre lingue con un clic o togli quelle che non ti servono, senza un nuovo Setup e senza amministratore. Una lingua scelta ma mancante viene scaricata da sola; si può disattivare. (3.6.0) **35 lingue invece di 17:** il programma ora parla anche Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Lo stesso vale per le app per Android e iPhone e per l'estensione del browser, e ogni lingua ha il suo README. (3.6.3) **Lo metti dentro e c'è:** metti un file di lingua in `languages` o un carattere in `fonts` e potrai sceglierlo dal prossimo avvio. Se lo cancelli, sparisce. Non serve cambiare altro. (3.6.5)

## Problemi

| Problema | Soluzione |
|---|---|
| Due attività in tempo reale sull’iPhone, una è bloccata | Apri l’app una volta e la vecchia sparisce. (3.9.9) |
| Compra le carte mancanti: prezzo sconosciuto | Ora il PC legge poco a poco i prezzi di tutti i set adatti, che il telefono sia aperto o no. Interroga Steam abbastanza lentamente, quindi una lista lunga richiede alcune ore. Dopo un riavvio riprende da dove si era fermato. (3.9.8) |
| La finestra non si può spostare dopo l’accensione di un monitor | Torna da sola dopo circa tre secondi. In caso contrario: Esc, poi Windows + freccia sinistra. (3.9.4) |
| La finestra copre tutto lo schermo | **Esci da schermo intero** – Torna alla finestra: questo pulsante, F11, Esc, doppio clic sulla barra del titolo o trascina la barra del titolo. (3.7.7) |
| Il test non mostra nulla in Steam | Steam è avviato e con accesso? Stesso utente Windows? Guarda la scheda 📜 Registro. |
| «Steam init failed» (codice 3) | Steam non è avviato, oppure questo gioco rifiuta (alcuni giochi). Viene saltato. |
| «Problema DLL» (codice 2) | `steamclient64.dll` di Steam non trovato → controlla la cartella di Steam nelle impostazioni, oppure imposta `steam_library` su `game` e installa un piccolo gioco Steam. |
| Solo ~600 giochi invece di tutti | Aggiorna alla 0.5.4+ (nuovi frammenti appinfo di Steam). Aggiungi una chiave API per la massima precisione. |
| Ore di gioco mostrate troppo alte | Solo visualizzazione – corretto nella 0.7.9. Il numero di Steam è giusto. |
| Free Packages: «rate limited» | Limite di Steam (≈30 ogni 90 min). Il programma aspetta da solo. |
| Free Packages: HTTP 403 | Pacchetto bloccato per il tuo account/regione; viene saltato. Se falliscono *tutti*: accedi di nuovo. |
| La finestra di accesso si chiude subito | Aggiornamento di Edge/Chrome; riprova o usa un altro browser. |
| La finestra si blocca su *Cerca aggiornamenti* (Python, 1.2.5–1.4.3) | Corretto in 1.4.4. Installa 1.4.4 una volta con il Setup di Windows dalla pagina delle release (non dalla finestra di aggiornamento). |
| Il controllo del profilo Steam ricomincia sempre dalla mia libreria | Corretto in 1.4.6: le risposte restano valide almeno 7 giorni. *Temi e impostazioni → Cache e catalogo Steam* ③ mostra entrambe le fasi. |
| Numero di achievement troppo alto durante una sessione (Python, fino a 2.1.7) | Corretto nella 2.1.8. Era sbagliato solo il numero mostrato, non è stato sbloccato nulla in più. |
| La cache «Dettagli app» ha solo qualche decina di voci | Normale: si riempie solo al bisogno quando si riscattano pacchetti gratuiti, per le app a cui il catalogo Steam non sa rispondere. |
| Il telefono non si collega | Stessa Wi-Fi? Firewall consentito? Telecomando attivo? Indirizzo giusto (non 127.0.0.1)? Fuori casa: *Fuori casa: tramite Cloudflare (senza VPN)* / Tailscale. |
| Il browser avvisa del certificato | Normale (certificato autofirmato). Continua una volta. |
| Defender / SmartScreen / l'antivirus avvisa («Trojan», «Wacatac») | Falso allarme: il programma non è firmato ed è impacchettato con PyInstaller. Scarica solo dalla pagina Releases ufficiale e confronta lo SHA-256 mostrato. Poi *Consenti* in Sicurezza di Windows e segnalalo su [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: «l'app è danneggiata» | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Log

Scheda 📜 Registro → *Apri file di log*. Imposta il livello su *Tutto* (`debug_log_level: all`) per vedere ogni passo. I segreti sono nascosti in automatico, quindi puoi inviare estratti, vedi [Aiuto e contatti](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/it/SUPPORT.md).
