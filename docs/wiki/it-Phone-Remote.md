# Telecomando dal telefono 📱

Controlla il programma del PC dal telefono – niente cloud, niente account. Il telefono parla direttamente con il tuo PC.

## Due modi

| | Pagina del browser | App per telefono |
|---|---|---|
| Installazione | nulla – apri la pagina, *Aggiungi a Home* | `.apk` Android / `.ipa` iPhone dalla release |
| Più PC | no | sì |
| Notifiche in background | limitate | sì |

## Attivare (PC)

*Impostazioni → Telecomando dal telefono* (2.8.9)

**1. Attiva**

Guarda e controlla questo programma dal telefono. Tre passi e hai finito.

**2. Dove vuoi usare il telefono?**

- **Solo a casa:** Telefono e PC sono nello stesso Wi-Fi. Non c'è altro da configurare.
- **A casa e fuori:** A casa tutto continua a passare dal tuo Wi-Fi. Fuori si aggiunge la tua cassetta postale Cloudflare gratuita. Associ il telefono una sola volta, poi cambia strada da solo.

## Abbinare (telefono)

### Solo a casa

1. Il telefono deve essere nella stessa rete Wi-Fi di questo PC.  
2. Apri l'app, tocca «Aggiungi PC» e scansiona questo codice QR. Senza app: scansionalo con la fotocamera e apri il link nel browser.  
3. Se Windows chiede del firewall, fai clic su «Consenti accesso».  
Si fa una sola volta per telefono.  

### A casa e fuori

1. Apri l'app del telefono. Non importa dove sei, i dati mobili e una VPN non disturbano.  
2. Tocca «Aggiungi PC» e scansiona questo codice QR.  
Basta una volta per telefono. Poi cambia strada da solo: il tuo Wi-Fi a casa, la tua cassetta postale fuori.  
Non mostrare il codice ad altri, perché fa entrare un telefono.  

## Installare l'app

- **Android:** scarica `SteamIdleAutomation-vX.Y.Z-Android.apk`, aprilo, consenti una volta *Installa app sconosciute*. Gli aggiornamenti si installano sopra.
- **iPhone:** scarica `…-iOS-unsigned.ipa` e installalo con [Sideloadly](https://sideloadly.io/) e il tuo ID Apple gratuito. Apple fa funzionare queste app 7 giorni; Sideloadly le rinnova finché gira sul PC.

## Cosa puoi fare

Panoramica con avanzamento e tempo rimanente; avvia/ferma Ore di gioco, Obiettivi e Free Packages; liste con ricerca; avvia un singolo gioco; cambia i giochi contemporanei; leggi il log; ricevi notifiche (obiettivo raggiunto, pacchetti aggiunti, sessione finita). Gli obiettivi partono solo dopo una conferma sul telefono.

**Allarme offline:** se un PC non è raggiungibile per 30 minuti (15–240, impostabile per PC), il telefono ti avvisa una volta, e di nuovo quando torna.

## Sicurezza

- **Disattivato per impostazione predefinita.**
- Ogni richiesta richiede il codice; 10 codici errati bloccano quell'indirizzo per un minuto. *Nuovo codice* disconnette tutti i telefoni.
- **Cifrato (0.7.7):** HTTPS con un certificato creato dal PC stesso. Il QR contiene la sua impronta, quindi l'app accetta solo il *tuo* PC (pinning) – nessuno sulla stessa Wi-Fi può ascoltare. Dalla 0.8.2 il certificato è creato con la collaudata libreria `cryptography`/OpenSSL.
- **Nuovo certificato:** mai / a ogni avvio (predefinito) / ogni X giorni o settimane. I telefoni abbinati lo adottano da soli.
- Un browser avvisa una volta per certificato (autofirmato) – è normale.

## Resta abbinato (1.2.2)

- Codice di abbinamento, password di abbinamento, chiave API di Steam, chiave IsThereAnyDeal e chiave IA sono salvati **cifrati** in `config.json` (DPAPI di Windows: solo il tuo account Windows su questo PC può aprirli). I valori in chiaro delle versioni precedenti vengono cifrati al primo avvio. Dopo il riavvio dell'app o del PC il telefono si ricollega semplicemente.
- L'app del telefono conserva gli abbinamenti nella memoria sicura del telefono (Keystore / Keychain).
- **Nuovo indirizzo IP?** L'app cerca il suo PC nella rete di casa (tramite un ID ricavato dalla password di abbinamento) e prende da sola il nuovo indirizzo. iPhone: le app installate in sideloading potrebbero non poter inviare questa ricerca – inserisci il nuovo indirizzo una volta.

## Codici monouso (1.2.2)

- L'app non invia più il codice fisso ma un **codice monouso di 8 cifre** (TOTP, RFC 6238, HMAC-SHA256) che cambia ogni 30 secondi e nasce dalla password di abbinamento. Un codice intercettato non vale nulla mezzo minuto dopo.
- Un nuovo abbinamento riceve una **password casuale di 128 caratteri**. *🔑 Password per i codici monouso …* ne crea una nuova o usa la tua (16–128 caratteri visibili). Cambiarla scollega tutti i telefoni – scansiona di nuovo il codice QR.
- Gli orologi di telefono e PC possono differire un po'; l'app corregge da sola. La pagina del browser continua a usare il codice di abbinamento.

## Impostazioni dell'app (1.2.2)

Ingranaggio nell'app: **Schermata iniziale** – automatica (direttamente al PC se ne è mostrato uno solo), sempre la panoramica, l'ultimo PC aperto o un PC fisso. **PC mostrati** – nascondi i PC che non usi; restano abbinati.

## App per telefono: subito al PC principale (2.2.4)

- **L'elenco dei PC si può disattivare:** Se disattivato, l'app si apre sempre sul tuo PC principale e la freccia in alto a sinistra sparisce. Gli altri PC e l'aggiunta di un PC si trovano allora nella scheda delle impostazioni. L'opzione è in cima alle impostazioni dell'app, nella schermata iniziale, dove si sceglie anche il PC principale.
- **Il percorso è visibile:** Sotto il nome del PC ora vedi come è connesso il telefono: rete domestica, Tailscale o Cloudflare.

## App per telefono: ping e novità (2.2.6)

- **Pulsante Ping:** Nella panoramica, sotto le schede. Premi, aspetta e compaiono i millisecondi dell'intero viaggio dal telefono al PC e ritorno, insieme al percorso seguito. Un tocco sulla scheda mostra le ultime misurazioni, che cosa si misura e le opzioni.
- **Novità nell'app:** Tocca la versione dell'app nelle impostazioni: tutte le versioni, la più recente per prima, nella tua lingua, con ricerca e segni per la versione sul telefono e sul PC. Una copia resta sul telefono, quindi si legge anche senza internet.

## App per telefono: cronologia dei ping (2.3.3)

- **Ogni ping viene conservato:** Il PC annota ogni misura nel database della cache e il telefono carica la cronologia da lì, per un giorno, una settimana o tutto. Un telefono nuovo o un'app reinstallata mostra subito le vecchie misure. Sul PC puoi disattivarlo o scegliere per quanto conservarli.
- **Due direzioni:** Dal telefono al PC cronometra il telefono, dal PC al telefono il PC. Entrambe sono andata e ritorno, perché per la sola andata servirebbero due orologi uguali al millisecondo.

## App per telefono: il registro come mini terminale (2.4.8)

- **Caricamento da film di hacker:** Apri *Registro* e il vero registro del PC scorre riga per riga. Ogni riga di stato è misurata: la via verso il PC, la crittografia, la rapidità della risposta del PC e quante righe sono arrivate, in numero e in percentuale.
- **Resta in diretta:** Le nuove righe compaiono in basso da sole. Scorri in su per leggere con calma e un tocco ti riporta alla riga più recente. Si può copiare tutto il registro. Dopo un riavvio del programma il PC mostra anche le ultime righe di prima.
- **Niente più «vuoto» per errore:** La pagina diceva «Il registro è vuoto» anche mentre caricava o quando il PC non rispondeva. Ora dice che cosa succede e perché. Su iPhone lo sfondo riempie di nuovo tutta la larghezza.
- **Tutto regolabile:** Velocità (o nessuno spettacolo), una volta per visita o sempre, verde, ambra, bianco o il colore dell'app, numero di righe, dimensione del testo e a capo automatico.

### Il log sul telefono è dal vivo e lungo quanto vuoi (2.7.4)

- **In tempo reale:** una nuova riga appare sul telefono nel momento in cui il PC la scrive, anche fuori casa tramite la tua casella Cloudflare. Finora arrivavano interi pacchetti di righe ogni pochi secondi.
- **Quante righe vuoi:** scegli 100, 200, 500, 1000, 2000, 5000 o tutto il file di log, in alto nella pagina del log. Tutto scorre veloce, e anche un file enorme è presto sullo schermo.
- **L'intero file di log:** il telefono mostra ora ciò che il PC scrive nel suo file di log, non solo le righe nella finestra del programma. Puoi tornare indietro e scegliere dal vivo, ogni 3, 5 o 15 secondi, o solo a mano.
- **Che cosa serve:** PC e app a partire da questa versione. Con un PC più vecchio la pagina cerca nuove righe ogni 3 secondi.

### Il log non si interrompe più durante il caricamento (2.8.3)

- **Arriva davvero tutto:** con «Tutto» il log poteva fermarsi dopo qualche migliaio di righe, perché una sola risposta persa terminava tutto il caricamento. Con i dati mobili, una VPN o la tua casella Cloudflare succede facilmente. Ora l'app richiede da sola e continua esattamente dalla stessa riga, senza buchi né doppioni.
- **Si adatta alla linea:** i pezzi crescono con una connessione veloce e si riducono con una cattiva. Se la connessione manca più a lungo, tutto ciò che è già caricato resta, e si continua da soli appena torna, oppure con «Continua a caricare». Solo l'app del telefono deve essere nuova.

## Di' al tuo PC cosa fare: comandi vocali nell'app del telefono (3.1.1)

- **Dirlo o scriverlo:** un pulsante con il microfono nella panoramica apre la pagina. «Avvia Portal 2», «Ferma tutto» e «12 giochi contemporaneamente» funzionano, e il PC trova il gioco anche se il nome è stato capito a metà.
- **Prima si vede, poi si esegue:** vedi cosa è stato sentito e cosa farebbe il PC, e solo il tuo tocco lo esegue. Se vuoi, parte dopo 3 secondi o chiede solo in caso di dubbio. Sbloccare gli obiettivi richiede sempre un tocco a parte.
- **Nessun nuovo servizio, nessun costo:** ascolta il riconoscimento vocale del telefono e il tuo PC capisce la frase, in 38 lingue. L'app Android non ha accesso al microfono; l'iPhone chiede una volta.
- **iPhone: anche con Siri e Comandi Rapidi:** «Comando per GAMING-PC» chiede la frase, ripete ciò che ha capito e poi lo esegue.

## App Android: rifatta da zero nello stile Pixel (2.5.0)

- **I mattoncini di Google:** L'app Android usa ora il design più recente di Google, Material 3 Expressive: i colori del tuo sfondo, numeri grandi, onde di avanzamento animate e vere immagini dei giochi. Appare e si muove come le app di un Pixel.
- **C'è di nuovo tutto:** Ogni pagina, avviso e impostazione è arrivata, in più le ore totali in diretta con due decimali e un riquadro per le impostazioni rapide. Il download scende da 58 MB a meno di 4 MB.
- **Da associare ancora una volta:** Installala sopra la vecchia app e scansiona di nuovo il codice QR del PC. L'app te lo ricorda. Sul PC non cambia nulla. Android 17 chiede inoltre se l'app può parlare con i dispositivi della rete di casa.
- **Due app vere:** Entrambe le app sono ora scritte nel linguaggio del loro telefono, il codice Flutter comune non c'è più. Il file iPhone aggiuntivo per iOS precedenti a 17 finisce quindi con la v2.4.9.

## Il riepilogo dell'anno ora c'è anche sul telefono (2.7.7)

- **Il fascicolo personale del tuo PC da sfogliare con il dito:** copertina, cartellino, turni, incarichi, encomi e lettera di referenze, con gli stessi numeri dell'app desktop. Anche qui il timbro cala con forza, e lo senti.
- **Con Steam Replay:** i numeri di Steam stanno accanto a quelli del tuo PC. È il PC a chiedere a Steam, quindi il tuo accesso resta sul PC.
- **Dove si trova:** tutto l'anno nella pagina «Libreria» e, intorno a Capodanno, subito nella prima pagina dell'app per telefono. Puoi rivedere anche gli anni precedenti.
- **Le scelte fatte sul PC valgono anche qui:** nomi nascosti, lettera sobria e pagina di Steam Replay vengono ripresi. PC e app per telefono richiedono questa versione o una più recente.

## Pannello informativo dopo un'interruzione di internet (2.5.1)

- **Pannello sul telefono:** Alla prossima apertura dell'app per telefono compare una sola volta un pannello: per quanto tempo il PC è mancato, che cosa ha continuato e che cosa è arrivato. Un messaggio avvisa quando il PC è tornato e com'è finito il confronto.

### Spuntare le interruzioni di internet, rivederle dopo e vedere tutti gli indirizzi IP (2.8.5)

- **Spuntato, quindi sparito:** l'avviso di un'interruzione ha un pulsante «Segna come letto». Poi sparisce dalla panoramica, sul PC e su ogni telefono. Prima restava per un giorno intero.
- **Cronologia delle interruzioni:** il PC annota quando mancava internet, per quanto tempo e se poi è arrivato tutto a Steam. PC e telefono la mostrano in «Internet e indirizzi IP», con il numero, la durata totale e la più lunga. Quanto conservarla, se contano quelle brevi e se scriverla lo decidi tu (*Impostazioni → Cache*).
- **Quale dispositivo ha quale IP:** la stessa pagina elenca gli indirizzi del PC e dei tuoi telefoni: rete di casa, rete mobile, VPN e l'indirizzo visto da internet con il suo paese. Un tocco lo copia. L'indirizzo su internet viene da Cloudflare; si può disattivare.
- **Cloudflare resta Cloudflare:** l'app del telefono diceva a volte «rete di casa» anche se era collegata tramite Cloudflare. Scambiava «non ancora noto» per «a casa». Ora mostra la via presa davvero dall'ultima risposta, e nulla finché non ce n'è una.

### Allarme: quanto manca, perché e come rimediare (2.8.6)

- **Basta con «qualcosa non va»:** l'allarme nomina ogni gioco interessato, con le ore nell'app, le ore su Steam, lo scarto tra le due e il momento da cui Steam non conta più. Sotto c'è la causa probabile, per esempio un'interruzione di internet con gli orari, sul PC e sul telefono.
- **Riparare con un tocco:** «Riavvia il gioco» chiude il gioco, lo riavvia e recupera il tempo mancante. Con «Ripara da sola» l'app lo fa da sola, al massimo due volte per gioco; poi dice cos'altro può aiutare. Entrambe le cose si possono disattivare, e la pagina mostra che cosa è stato riparato e se Steam conta di nuovo.
- **Allarme anticipato:** un aggiornamento dell'app non fa più ripartire l'attesa da capo. Per un gioco già terminato bastano 30 minuti mancanti per un avviso invece di tre ore. Entrambi i limiti sono nelle impostazioni.

## L'app Android si aggiorna da sola (2.5.2)

- **Aggiornamenti automatici (Android):** L'app cerca una nuova versione su GitHub, la scarica e la installa. Permettile una volta di installare app; da Android 12 in poi non chiede più. Sui telefoni più vecchi Android chiede ogni volta. Il pulsante per farlo subito è in cima alle novità.
- **Come preferisci:** Installa da sola, scarica e chiedi, solo avvisa oppure disattivato. In «Avanzate»: ogni quanto controlla, solo con il Wi-Fi, quando può installare, solo durante la ricarica.
- **Controllato prima di installare:** L'app confronta la somma di controllo del file con quella di GitHub e la firma con la propria. Un file che non corrisponde viene eliminato.
- **iPhone:** Apple non permette a un'app installata da un computer di sostituirsi da sola. L'app avvisa quando c'è una nuova versione e porta al file.

## App Android: ritorno a una versione precedente, e un nuovo nome (2.7.5)

- **Ritorno a una versione precedente:** apri una versione precedente nel registro delle modifiche dell'app Android e tocca il pulsante per tornare indietro. Un avviso dice cosa può andare storto e cosa perdi. «Continua» resta bloccato per 10 secondi. L'app verifica il file di GitHub prima di usarlo.
- **Dalla v2.7.5 resta tutto:** queste versioni si sostituiscono in entrambe le direzioni, con PC abbinati, impostazioni e messaggi. L'app annota prima le impostazioni e al ritorno ripristina ciò che la vecchia versione ha perso.
- **Prima della v2.7.5:** Android lo consente solo dopo la disinstallazione, che cancella PC abbinati, impostazioni e messaggi sul telefono. L'app mette il file verificato in «Download» e mostra i tre passaggi mancanti. Sul PC non cambia nulla.
- **Aggiornamenti automatici dopo:** di norma l'app segnala soltanto le nuove versioni e non risale da sola. Si sceglie nelle impostazioni avanzate degli aggiornamenti dell'app.
- **Nuovo nome:** l'app per telefono ora si chiama *SIA: Remote Control* su Android e iPhone, in breve *SIA Remote* sotto l'icona. SIA sta per Steam Idle Automation. I PC abbinati restano. Su iPhone il ritorno non esiste, perché Apple non lo consente.

## Android: un widget per la schermata iniziale (3.1.0)

- **Il tuo PC sulla schermata iniziale:** il widget mostra avanzamento, tempo rimanente e i giochi in corso con la copertina, che si riempie di colore man mano che l'obiettivo si avvicina. Si adatta alle sue dimensioni, dalla striscia sottile all'elenco intero. Un tocco apre la pagina giusta o il gioco, un pulsante chiede di nuovo, un altro avvia o ferma. Il widget può solo fermare gli obiettivi, perché l'app chiede conferma prima di sbloccarli.
- **Ogni widget con le proprie impostazioni:** quale PC, tempo di gioco, obiettivi, pacchetti gratuiti o tutto a colpo d'occhio, chiaro o scuro, trasparenza, dimensione del testo, numero e ordine dei giochi e molto altro. Aggiungilo nelle impostazioni dell'app o tenendo premuto un punto libero della schermata iniziale; da Android 12 tieni premuto il widget per modificarlo.
- **Risparmia la batteria, anche fuori casa:** chiede ogni 30 minuti (regolabile, o solo al tocco), si mette in pausa con la batteria scarica e funziona anche tramite la tua casella Cloudflare. Finché l'app o «Avvisa subito» è attiva, si limita ad ascoltare. Se il PC non è raggiungibile, restano gli ultimi numeri con la loro ora. Nella demo mostra solo il PC inventato.
- **Android: «Mostra copertine dei giochi» si può disattivare:** allora né l'app né il widget caricano immagini da Steam. L'informativa sulla privacy prometteva già questo interruttore, ma finora lo aveva solo l'app per iPhone.

## iPhone: il widget raggiunge Android (3.1.3)

- **Versione grande, tempo rimanente e pulsanti:** ora il widget esiste anche grande, e extra grande su iPad, con l'elenco dei giochi in corso la cui copertina si riempie di colore. Mostra il tempo rimanente. Un pulsante chiede di nuovo, un altro avvia o ferma, senza aprire l'app. Gli obiettivi lì si possono solo fermare, perché l'app chiede conferma prima di sbloccarne.
- **Ogni widget con le proprie impostazioni:** tienilo premuto e scegli «Modifica widget». Quale PC, quale area o tutto a colpo d'occhio, chiaro o scuro, colore, dimensione del testo, numero e ordine dei giochi, ogni quanto chiede e molto altro.
- **Interroga il PC da solo:** ogni 30 minuti o come preferisci, anche tramite la tua casella Cloudflare. In risparmio energetico fa una pausa. Se il PC non è raggiungibile, restano gli ultimi numeri con la loro ora.
- **Un widget vuoto dice perché:** un tocco porta a una nuova pagina dell'app con il motivo, le istruzioni e un'anteprima. Il file per iPhone ora indica lo spazio comune di app e widget, così AltStore e SideStore possono crearlo. Con Sideloadly e un ID Apple gratuito il widget probabilmente resterà vuoto.

## Impostazioni del telefono riordinate, uguali ovunque fin dall'inizio (3.1.5)

- **Tutte le impostazioni del PC in un posto solo:** in fondo alla pagina del PC nell'app c'è ora la voce «Tutte le impostazioni del PC». Contiene anche la pagina del design del PC, e molti pulsanti funzionano da lì, per esempio un nuovo controllo o un messaggio di prova. Ciò che si può fare solo sul PC, come inserire chiavi, accedere ed eliminare, è elencato lì per nome invece di mancare e basta.
- **Le stesse impostazioni ovunque, attivo fin dall'inizio:** subito sopra scegli se e cosa condividere. Il PC e i suoi telefoni ora si accordano da soli. Il telefono lo dice una volta, e un tocco annulla tutto e riporta le sue impostazioni. Chi ha già detto no viene lasciato in pace.
- **Nuovo interruttore sul PC:** «Sincronizza anche i telefoni» nelle impostazioni del telecomando, attivo fin dall'inizio. I telefoni che non possono cambiare le impostazioni restano fuori.
- **Ancora mai condivisi:** design, colori e tutto ciò che è segreto. Ciò con cui un telefono potrebbe chiudersi fuori si cambia ancora solo sul PC.

## Le app per Android e iPhone allo stesso livello (3.1.4)

- **Android, senza aprire l'app:** l'avanzamento dal vivo si può limitare a tempo di gioco, obiettivi o pacchetti gratuiti, ferma tutto con un pulsante e mostra un conto alla rovescia fino al prossimo gioco finito. Tenendo premuta l'icona compaiono stato, tempo di gioco, pacchetti gratuiti e stop.
- **Android, nell'app:** avvia e ferma un gioco direttamente dall'elenco, condividi la sua pagina del negozio, filtra gli obiettivi e guarda quando li hai sbloccati. Nuove impostazioni: ogni quanto si aggiornano i numeri, domanda prima di fermare, vibrazione e anteprima nascosta nel selettore delle app (da Android 13).
- **iPhone:** gli elenchi continuano a caricarsi da soli quando arrivi in fondo. Se iOS blocca la fotocamera o le notifiche, l'app ora lo dice e porta all'impostazione giusta invece di mostrare un'immagine nera o niente.
- **Di pari passo:** queste impostazioni ora viaggiano tra Android e iPhone, anche quali ore contano per la classifica. Colori e design restano propri di ogni dispositivo. Ciò che permette un solo sistema resta lì, per esempio l'aggiornamento automatico su Android.

## Un pulsante Salva invece di cambiare tutto subito (3.1.6)

- **Pulsante Salva:** le impostazioni che ricostruiscono l'elenco in corso (minuti per gioco, obiettivo, ordine, esclusioni e altro) ora aspettano finché non premi «Salva». Salvando, tutti i giochi in corso si fermano e si riparte con le nuove impostazioni. Il tempo trascorso conta.
- **Android e iPhone:** le stesse impostazioni hanno lì lo stesso pulsante. Più modifiche arrivano insieme al PC.

## Confronta gli obiettivi (3.2.6)

- **Anche su Android e iPhone:** «Confronta gli obiettivi» nella pagina delle statistiche dell'app e nella pagina di ogni gioco: la classifica, un amico e ogni achievement di un gioco con la data. Sul PC decidi quali telefoni possono vederlo (`remote_friend_achievements`): come per le ore, tutti, quelli con «Controllo», solo i telefoni amministratore o nessuno. In viaggio è cifrato e il telefono non salva nulla.

## Tutta l'app per telefono in tempo reale (3.7.1)

- **Quello che succede sul PC è subito sul telefono:** ogni pagina che mostra qualcosa del tuo PC si aggiorna da sola, fino a una volta al secondo. Vale per la panoramica, gli elenchi, le statistiche, i download e tutte le altre. Finora ogni pagina chiedeva di nuovo ogni pochi secondi.
- **Viaggiano solo le modifiche:** il PC aspetta che qualcosa sia diverso e poi invia soltanto quella parte. Finché non succede nulla, non si invia quasi niente.
- **Gratis anche fuori casa:** attraverso la tua cassetta postale Cloudflare l'app tiene ora aperta una linea finché la guardi. Cloudflare vi conta venti messaggi come una richiesta. Anche il PC tiene il conto: dopo molte ore nello stesso giorno invia più di rado, ogni 5 e poi ogni 30 secondi, così il limite gratuito basta.
- **Configura di nuovo la cassetta postale, una volta:** la linea aperta ha bisogno della sua nuova versione. Il PC ti avvisa, bastano pochi clic e nessun telefono va associato di nuovo. Fino ad allora, fuori casa l'app chiede ogni pochi secondi come prima.
- **Android e iPhone:** entrambe le app lo sanno fare. Nelle impostazioni dell'app, «Aggiornamenti in tempo reale» offre «Sempre», «Solo per la via diretta» e «No». Su un vero iPhone non è ancora stato provato.

## Una serata giochi con i tuoi amici di Steam (3.6.7)

- **Su Android e iPhone:** gli stessi gruppi, filtri ed estrazione, anche nella demo. Sul PC decidi quali telefoni possono vederla (`remote_night`): come per le ore, tutti, quelli con «Controllo», solo i telefoni amministratore o nessuno. I nomi viaggiano cifrati e il telefono non ne salva nulla.
- I nomi dei tuoi amici e i giochi che hanno passano allora da questo PC al telefono, sempre sulla linea cifrata. Steam mostra comunque entrambi a tutti, e il telefono non ne salva nulla.

## Confronta il tempo di gioco con gli amici anche sul telefono (3.2.1)

- **Android e iPhone:** il confronto con i tuoi amici di Steam si apre ora dalla pagina delle statistiche dell'app: il tuo posto, chi è appena sopra e appena sotto, tutti in ordine e ogni gioco accanto all'amico che ci ha giocato di più. Tutte le ore o le ultime due settimane, con la ricerca.
- **Un amico:** tocca un nome per vedere fianco a fianco ogni gioco che avete entrambi, tutti o solo quelli in cui uno di voi è avanti. «Leggi di nuovo» chiede ancora a Steam, tramite il PC.
- **I nomi restano in mano tua:** vanno solo ai telefoni associati e solo sulla linea cifrata, e il telefono non ne salva nulla. Sul PC scegli quali telefoni possono vederli: tutti, quelli che possono comandare, solo i telefoni admin o nessuno (`remote_friends`).

## Entrambi i tempi sul telefono: per i giochi attuali e con tutti i pacchetti gratuiti (3.7.2)

- **Metà strada, ma onestamente:** finché Free Packages è in funzione, la pagina Tempo di gioco del telefono mostra due tempi, ciascuno con la sua percentuale, su Android come su iPhone: fino a quando i giochi attuali sono finiti e fino a quando è finito anche tutto ciò che Free Packages deve ancora portare. Sotto c’è scritto quanti pacchetti devono ancora arrivare e quando tutto dovrebbe essere finito. Lo mostra anche la pagina nel browser.
- **Una sola stima per tutti:** l’app desktop, i telefoni e la pagina nel browser ora calcolano con gli stessi numeri. Finora i telefoni non sapevano che Free Packages continua ad aggiungere giochi, né che gli achievement tolgono posti al tempo di gioco.

## L’accesso a Steam con il telefono funziona di nuovo, con un avviso prima della scadenza (3.7.3)

- **Steam vuole vederlo con i propri occhi:** l’app di Steam non accetta più un link di accesso aperto da un’altra app, pretende la scansione. Perciò il PC ora mostra il codice QR in grande davanti a tutto, e l’app del telefono porta allo scanner di Steam, su Android come su iPhone. Se l’app di Steam è su un secondo dispositivo, il telefono può mostrare il codice da solo.
- **Avvisati prima che si spenga la luce:** se l’accesso non può più rinnovarsi da solo, per esempio dopo un nuovo Windows, PC e telefono lo dicono finché è ancora valido, con le ore rimaste. Finora si fermava semplicemente un giorno dopo. Entrambi si possono disattivare.

## Il tempo di gioco si compone di blocchi, sulla sua pagina (3.1.7)

- **Blocchi invece di un lungo elenco di impostazioni:** che cosa gira, per quanto e in quale ordine si sceglie ora direttamente nella pagina Tempo di gioco. Un piano è fatto di blocchi che girano uno dopo l'altro, per esempio: prima i giochi a pagamento fino a 36-384 ore, poi tutti quelli gratuiti fino a 10 ore. Puoi tenere più piani e passare dall'uno all'altro.
- **Android e iPhone:** gli stessi blocchi si aprono dalla pagina Tempo di gioco dell'app.

## Controllo carte (3.3.1)

- **Anche su Android e iPhone:** la pagina delle carte dice quando il PC ha guardato, quando guarderà di nuovo e che cosa aspetta. Ci sono anche tutte le impostazioni.

## Tenere d'occhio e salvare le mod del Workshop (3.5.9)

- **Su Android e iPhone:** lo stesso elenco con ricerca e filtri, anche nella demo. Da lì puoi avviare un nuovo controllo o una copia; i file restano sempre sul PC e le cartelle non vengono mai inviate.
- I telefoni vedono le mod con stato e dimensione, mai una cartella di questo PC. Le copie restano sempre sul PC. I giochi nascosti restano nascosti.

## Programmi che iniziano e finiscono con i tuoi giochi (3.5.8)

- **Su Android e iPhone:** vedi quali programmi sono aperti e che cosa è successo per ultimo, anche nella demo, e puoi attivare o disattivare ciascuno. Un telefono non può aggiungere né avviare programmi e non vede mai file o cartelle.
- Il telefono vede i nomi dei programmi, se sono aperti e cosa è successo, mai un file o una cartella. I telefoni che possono comandare attivano o disattivano un programma, ma non ne aggiungono né avviano.

## I tuoi giochi di altri negozi, confrontati con Steam (3.5.6)

- **Su Android e iPhone:** lo stesso elenco con ricerca e filtri, anche nella demo. Le cartelle non vengono mai inviate, i giochi nascosti restano fuori e decidi tu quali telefoni lo vedono.
- Il telefono riceve i nomi, i negozi, se un gioco è installato, le tue ore e la corrispondenza con Steam. Mai una cartella. I giochi nascosti restano fuori.

## Note, voti e stati tuoi per ogni gioco (3.5.5)

- **Su Android e iPhone:** leggere, scrivere, votare e fissare dal divano, anche nella demo. Se nel frattempo la nota è stata cambiata sul PC, nulla viene sovrascritto e vieni avvisato. Il telefono non ne tiene copia, e decidi tu quali telefoni vedono le note.
- Il telefono riceve tutto quello che hai scritto, i voti, gli stati e le tue ore, sempre cifrati. Non conserva nulla. I telefoni che possono comandare possono anche scrivere. I giochi nascosti restano fuori.

## Vedere i salvataggi nel tuo Steam Cloud e copiarli sul PC (3.5.3)

- **Su Android e iPhone:** lo stesso elenco con ricerca e filtro, anche nella demo, e un pulsante con cui il PC copia un gioco o tutti. Le copie finiscono sempre sul PC, e il telefono non vede nomi di file.
- I telefoni vedono i giochi con numero e dimensione dei file, mai nomi o contenuti. Le copie vanno sempre sul PC. I giochi nascosti restano fuori.

## Quante persone stanno giocando ai tuoi giochi in questo momento (3.5.2)

- **Su Android e iPhone:** lo stesso elenco con ricerca e filtro, anche nella demo. I giochi nascosti restano fuori.
- Il telefono riceve i nomi dei tuoi giochi, quante persone ci giocano e le tue ore. I giochi nascosti restano fuori.

## Vedere, cambiare e recuperare le opzioni di avvio di tutti i tuoi giochi (3.5.0)

- **Su Android e iPhone, solo in lettura:** un'opzione di avvio può avviare qualsiasi programma, quindi nessun telefono può cambiarla. Il PC oscura password e chiavi prima di inviarle.
- Solo in lettura: un'opzione di avvio può lanciare qualsiasi programma, quindi si cambiano solo sul PC. Password e chiavi sono oscurate, i giochi nascosti restano fuori.

## Vedere quali DLC mancano ai tuoi giochi e quanto costano (3.4.9)

- **Anche su Android e iPhone:** la pagina “DLC dei tuoi giochi” nella libreria mostra gli stessi elenchi. Il telefono non ne salva nulla.
- Il telefono riceve i nomi e i prezzi dei DLC mancanti e quanti DLC hai per ogni gioco. I giochi nascosti restano fuori.

## Vedere quali dei tuoi giochi non si possono più comprare (3.4.7)

- **Anche su Android e iPhone:** la pagina «Non più in vendita» nella libreria mostra lo stesso elenco. Il telefono non ne salva nulla.
- Il telefono riceve i nomi di questi giochi, da quando sono spariti e le tue ore di gioco, su richiesta anche quelli della lista dei desideri. I giochi nascosti restano fuori.

## I download di Steam a colpo d'occhio (3.4.6)

- **Anche su Android e iPhone:** la pagina «Download di Steam» nella libreria mostra le stesse cose. Un telefono che può controllare può far spostare l'idle o farlo riprendere. Il telefono non ne salva nulla.
- Il telefono riceve nome e dimensione di ciò che Steam scarica e ha scaricato, la velocità e se l'idle si fa da parte. Nessuna cartella. Un telefono che può controllare può far spostare o riprendere l'idle.

## Smaltire la pila della vergogna (3.4.4)

- **Anche su Android e iPhone:** la pagina «Pila della vergogna» nella libreria mostra gli stessi elenchi. Un telefono che può comandare può anche impostare lo stato di un gioco. Il telefono non ne salva nulla.
- Il telefono riceve i nomi dei tuoi giochi con il loro stato, le tue ore, la durata e quando hai giocato davvero l'ultima volta. Può anche impostare lo stato di un gioco.

## Una bacheca con i tuoi achievement più rari (3.4.3)

- **Anche su Android e iPhone:** la pagina «Bacheca dei trofei» nella libreria mostra gli stessi elenchi e l'interruttore. Il telefono non salva nulla.
- Il telefono riceve i nomi dei tuoi achievement più rari con il gioco, i punti e le somme. I giochi nascosti restano fuori.

## Un diario di ciò che hai giocato davvero (3.4.1)

- **Anche su Android e iPhone:** la pagina «Diario di gioco» nella libreria mostra gli stessi elenchi. Il telefono non ne conserva nulla e non può eliminare niente.
- Il telefono riceve quando e quanto hai giocato a ogni gioco, e le ore reali della tua libreria. Dal telefono non si può cambiare né eliminare nulla.

## Quali giochi possono andarsene quando un disco è pieno (3.4.0)

- **Anche su Android e iPhone:** la pagina «Fare spazio» nella libreria mostra ogni disco e lo stesso elenco. I telefoni che possono comandare il PC possono proteggere un gioco. Dal telefono non si può disinstallare nulla.
- Il telefono riceve il nome breve di ogni disco, lo spazio libero e, per gioco, nome, dimensione, ore proprie, ultima partita ed età del backup dei salvataggi. Nessuna cartella. Dal telefono non si può disinstallare nulla.

## Gli screenshot si copiano da soli nella tua cartella (3.3.8)

- **Anche su Android e iPhone:** la pagina “Screenshot” nella libreria mostra quante immagini ha ogni gioco e quante sono copiate. I telefoni che possono controllare il PC possono far copiare quelle nuove. Le miniature sul telefono sono disattivate finché non le permetti sul PC, perché negli screenshot si possono vedere chat o nomi.
- A quei telefoni vanno solo i nomi dei giochi, numeri, date e dimensioni. Un telefono che può comandare può anche far copiare le nuove immagini.
- Disattivato finché non lo attivi, perché negli screenshot si possono vedere chat o nomi. Viene inviata solo la miniatura di Steam, larga circa 200 pixel, tramite la connessione cifrata e solo quando apri un gioco nell'app. Il telefono non la salva.

## Il controllo di Steam nota quando Steam cambia qualcosa (3.3.7)

- **Anche su Android e iPhone:** la pagina «Controllo di Steam» nella libreria mostra ogni riga, con in cima ciò che richiede attenzione. I telefoni che possono controllare il PC possono avviare un controllo. Sul PC scegli quali telefoni la vedono.
- La pagina mostra solo quali risposte sono come previsto, mai cosa contengono.

## Il tuo livello Steam e la via più economica per salire (3.3.5)

- **Anche su Android e iPhone:** la pagina «Livello Steam» nella libreria mostra livello, obiettivo ed elenco. I telefoni che possono controllare il PC possono fargli chiedere di nuovo a Steam e cercare set più economici. Sul PC scegli quali telefoni la vedono.
- A quei telefoni vanno il tuo livello, i tuoi XP e le medaglie della via più economica. Un telefono che può comandare può anche far chiedere di nuovo al PC.

## I salvataggi si copiano da soli (3.3.4)

- **Anche su Android e iPhone:** la pagina «Salvataggi» nella libreria mostra quali giochi hanno copie, di quando sono e quanto pesano. I telefoni che possono controllare il PC possono avviare lì una copia. Sul telefono non arriva mai alcun file, e il ripristino si fa solo sul PC.
- A quei telefoni vanno solo i nomi dei giochi e la data e la dimensione dei backup, mai un file. Un telefono che può comandare può anche avviare un backup.

## Prezzi desiderati per la tua lista dei desideri (3.3.3)

- **Anche su Android e iPhone:** la pagina «Lista dei desideri e allarme offerte» nella libreria mostra prezzi, prezzi più bassi e fine delle offerte, con ricerca e filtri. I telefoni che possono controllare il PC possono impostare lì i prezzi desiderati. Sul PC scegli quali telefoni vedono l'elenco, e il telefono non conserva nulla.
- La lista, i prezzi e i tuoi desideri vanno allora da questo PC a quei telefoni, solo sulla linea cifrata. Per cambiare un desiderio serve un telefono che può comandare.

## Compra le carte mancanti (3.2.7)

- **Anche su Android e iPhone:** «Compra le carte mancanti» nelle statistiche e nella pagina delle carte. Il PC fa i conti, il telefono apre la pagina di Steam nel suo browser, dove devi aver effettuato l'accesso.
- Su Steam controlla i prezzi e premi lì il pulsante. Steam crea ordini di acquisto e serve abbastanza credito nel Portafoglio di Steam. Le carte comprate non si possono vendere né scambiare per una settimana. Gli ordini di acquisto ancora aperti qui non sono contati.
- **Tutti, non solo i primi dieci:** ora il PC legge poco a poco i prezzi di tutti i set adatti, che il telefono sia aperto o no. Interroga Steam abbastanza lentamente, quindi una lista lunga richiede alcune ore. Dopo un riavvio riprende da dove si era fermato. (3.9.8)
- **Un vecchio prezzo resta visibile, con la data:** prima spariva dopo sei ore e tornava «prezzo sconosciuto». Il carrello continua a non essere mai riempito con prezzi vecchi: prima il PC chiede di nuovo a Steam. (3.9.8)
- **Vedi a che punto è:** PC e telefono mostrano per esempio «120 di 507» e dicono perché un prezzo manca ancora. (3.9.8)
- **Prima si finisce ciò che è iniziato:** ora la lista mostra solo ciò che manca alla prossima medaglia di ogni set, così 22 carte per set diventano una manciata. Il conto fino al livello di medaglia scelto è a un tocco di distanza. (4.0.1)
- **Ordina come vuoi:** meno carte mancanti, più economici, più giocati o per nome, ora anche sul telefono. (4.0.1)
- **Che cosa porta:** la pagina dice quante medaglie, e circa quanto denaro, servono per il prossimo livello di Steam e quanti XP danno insieme tutti i set aperti. I set completi e le carte che possono ancora arrivare gratis sono contati a parte. (4.0.1)

## Invisibile agli amici (3.2.9)

- **Anche su Android e iPhone:** le pagine del tempo di gioco e degli achievement mostrano se sei nascosto, e «Mostrami ora» o «Nascondimi di nuovo» lo cambia per questa sessione. Tutte le impostazioni ci sono anche sul telefono.
- Mentre i giochi girano, Steam ti mostra offline agli amici. Poi torna il tuo stato precedente. Il profilo non cambia: le ore e i giochi recenti restano visibili lì, secondo le tue impostazioni di privacy.

## Prezzi pagati (3.3.0)

- **Anche su Android e iPhone:** la pagina «Prezzi pagati» nella libreria mostra totali, acquisti e scadenze, con ricerca e filtri. La vedono solo i telefoni amministratore finché non scegli altro sul PC, e il telefono non conserva nulla.
- Ciò che hai comprato e quanto è costato va allora da questo PC a quei telefoni, solo sulla linea cifrata. Nessun dato di pagamento viene letto o inviato.

## Vendere tutto l'inventario al proprio ritmo (3.2.5)

- **Android e iPhone:** mentre il PC vende, la pagina iniziale mostra lo stesso con pausa, stop e ritmo. Il telefono non avvia mai una vendita e non ne conferma nessuna.
- **Perché Steam Guard tenga il passo:** se vuoi, una pausa più lunga dopo un certo numero di oggetti, un'attesa finché troppe offerte non sono confermate e l'ordine a scelta (come nell'elenco, prima i più cari o i più economici, gioco per gioco). A confermare resti tu, nell'app di Steam.

## Nascondere singoli giochi in tutti gli elenchi (3.2.2)

- **Android e iPhone:** tocca un gioco, poi «Nascondi gioco». La pagina *Elenchi* mostra quanti sono nascosti e ne riporta uno o tutti.
- **Continua a girare:** un gioco nascosto accumula ancora ore e conta ancora nei totali. È la differenza rispetto all'elenco delle esclusioni, che ferma un gioco ma continua a mostrarlo.

## App Android: provarla senza PC (2.9.0)

- **Demo:** *Prova la demo* nella pagina iniziale vuota (o in fondo alle impostazioni dell'app) apre un PC inventato con giochi inventati. Ogni pagina si può aprire e usare, non viene inviato nulla. L'app per iPhone lo offre già da tempo.
- **Cosa fa l'app, in un solo posto:** In fondo alle impostazioni dell'app trovi ora a cosa serve, cosa dicono le regole di Steam, l'informativa sulla privacy e il codice sorgente.
- **Pronta per Google Play:** Ogni versione contiene ora anche il file per lo store (`Google-Play.aab`). L'app al suo interno non ha un aggiornamento proprio, perché lì ci pensa Google Play. L'app da GitHub continua ad aggiornarsi da sola.
- **Nella demo vedi solo la demo:** finché è aperta, le notifiche, il messaggio permanente, il riquadro e i widget riguardano solo il PC inventato. Il tuo vero PC continua a lavorare, ma il telefono non ne parla. Quando esci dalla demo torna da solo, e il tempo nella demo non conta come un'interruzione. Se lasci la demo aperta e metti via il telefono, il tuo PC torna a farsi sentire dopo circa un'ora. (2.9.9)
- **Android: «Avanzamento in diretta» si spegne subito:** l'avanzamento nella barra di stato restava fino a quattro minuti dopo averlo disattivato, perché il telefono aspettava ancora una risposta del PC. Ora sparisce subito e non torna, nemmeno disattivando e riattivando le notifiche. Il piccolo messaggio silenzioso appartiene a «Avvisa subito»; Android lo richiede finché la linea è aperta. (2.9.9)

## Gestire i telefoni: ognuno con chiave e permessi propri (2.5.7)

- **Ogni telefono per sé:** *Impostazioni → Telecomando dal telefono* elenca tutti i telefoni associati con nome, dispositivo, ultima visita e percorso. Ognuno si può rinominare e scollegare da solo, gli altri restano associati.
- **Permessi:** Sola lettura, Controllo o Admin per ogni telefono. Solo un telefono admin può gestire gli altri. Il PC controlla i permessi a ogni singola richiesta; l'app nasconde soltanto ciò che non è permesso.
- **Scollegato vuol dire fuori, anche in viaggio:** Ogni telefono ha ora una chiave propria per il PC e per la casella Cloudflare. Finora un nuovo codice non chiudeva la casella ai vecchi telefoni. Il PC chiede di configurare ancora una volta una casella più vecchia; i telefoni non se ne accorgono.
- **Nessuna nuova associazione:** I telefoni già associati continuano come prima e con la nuova app prendono la chiave da soli. Un telefono scollegato lo dice con gentilezza e propone di associarlo di nuovo.
- **Anche senza finestra:** `steam-idle phones` fa lo stesso dalla riga di comando, un telefono admin nell'app.

## Le impostazioni del programma sul telefono (2.9.8)

- **Quasi ogni interruttore, numero e scelta del programma per PC è ora sul telefono:** in *Impostazioni → Impostazioni del programma*, con le stesse pagine della finestra. Ciò che cambi vale subito sul PC, a casa e fuori.
- **Cercare invece di scorrere:** una ricerca passa per tutte le pagine. Ogni impostazione dice cosa fa e cosa è consigliato, e un tocco ripristina il valore consigliato.
- **Decidi tu chi può:** i telefoni in sola lettura guardano soltanto. *I telefoni con «Controllo» possono cambiare le impostazioni del programma* si può disattivare. Le pagine su accesso, login e altri servizi richiedono sempre un telefono admin.
- **Ancora solo sul PC:** tabelle, login, pulsanti, l'aspetto e alcune cose che potrebbero chiuderti fuori. Password e chiavi non viaggiano mai, il telefono vede solo se ce n'è una salvata. Il resto arriverà poco a poco.

## Nome di questo dispositivo (2.7.3)

- **Basta con l'«iPhone» senza nome:** il PC ora mostra da solo il modello esatto, per esempio «iPhone 17 Pro». I telefoni già associati lo comunicano al prossimo contatto con il PC, senza associarli di nuovo.
- **Il nome dalle Impostazioni dell'iPhone:** Apple lo nasconde alle app. L'app Comandi Rapidi può leggerlo e passarlo: *Impostazioni → Nome di questo dispositivo* nell'app per telefono mostra i quattro passaggi. Con un'automazione resta aggiornato da solo.
- **Oppure un nome tuo:** nello stesso punto puoi scriverne uno o mostrare sempre il modello. Un nome dato sul PC ha la precedenza.

### I telefoni Android mostrano il loro modello (2.8.7)

- **«Galaxy S24 Ultra» invece di «SM-S928B»:** nell'elenco dei telefoni, un telefono Android compare ora da solo con il nome del modello con cui è venduto. L'app contiene oltre 12.000 telefoni e tablet dell'elenco pubblico di Google, non cerca nulla online.
- **Decidi tu:** *Impostazioni dell'app → Nome di questo dispositivo* offre il modello (consigliato), il nome dalle impostazioni di Android o uno tuo. Un nome dato sul PC ha la precedenza.
- **Con il produttore, se vuoi:** un nuovo interruttore trasforma «Pixel 8» in «Google Pixel 8» e «iPhone 17 Pro» in «Apple iPhone 17 Pro». C'è su Android e su iPhone, all'inizio è disattivato.
- **Nessun nuovo abbinamento:** i telefoni già abbinati lo comunicano la prossima volta che raggiungono il PC. D'ora in poi comunicano anche un nuovo nome o una nuova versione di Android.
- **iPhone: l'interruttore del produttore in bella vista:** «Mostra il produttore prima del modello» ora si trova direttamente in *Impostazioni dell'app*, non solo dietro «Nome di questo dispositivo». Se il telefono usa un nome proprio, l'interruttore dice che al momento non cambia nulla. Lo dice anche Android. (2.9.3)

## Messenger tra PC e telefoni, cifrato end-to-end (2.5.8)

- **Scrivetevi:** La nuova pagina *Messenger* manda messaggi dal PC al telefono e viceversa. Con più telefoni ci sono chat singole e gruppi, anche da telefono a telefono. A casa con il Wi-Fi, fuori casa con la tua casella Cloudflare.
- **Cifrato end-to-end:** Il dispositivo del mittente sigilla ogni messaggio e solo i destinatari possono aprirlo. Non lo leggono né Cloudflare né, tra due telefoni, il PC in mezzo. Le vecchie chiavi vengono buttate regolarmente, e un telefono scollegato non riceve nuovi messaggi.
- **Top secret:** Copri i messaggi finché qualcuno non li tocca, falli autodistruggere dopo la lettura, confronta un numero di sicurezza di 60 cifre o distruggi tutto con un pulsante.
- **Decidi tu:** Cosa rivela una notifica, se gli altri vedono che hai letto, quanto restano i messaggi e ogni quanto cambiano le chiavi. «Cosa è protetto» dice nell'app che cosa è sicuro e che cosa no.

**Cosa è protetto**

- Ogni messaggio viene sigillato sul dispositivo di chi lo invia e si apre solo da chi lo riceve (HPKE con X25519 e AES-256, firmato con Ed25519). Né Cloudflare né, fra due telefoni, il PC nel mezzo possono leggerlo.
- Il PC vede chi scrive a chi, quando e più o meno quanto. Cloudflare vede solo che passa qualcosa.
- Le chiavi delle lettere vengono sostituite regolarmente e buttate. Ciò che qualcuno registra oggi fra qualche settimana non si apre più, nemmeno con un dispositivo rubato.
- Non protetto: un dispositivo sbloccato o infetto, gli screenshot, chi ti guarda da sopra la spalla. Finché non confronti il numero di sicurezza, la prima chiave è accettata sulla fiducia. I futuri computer quantistici potrebbero aprire lettere registrate.
- Con le stesse impostazioni ovunque, i dispositivi che partecipano si comunicano le impostazioni, sigillate come ogni messaggio. Nessuno partecipa senza un sì sul dispositivo stesso. Chi partecipa può anche cambiare le impostazioni degli altri, per esempio quando si eliminano i vecchi messaggi.
- Nessun esperto esterno ha verificato questo messenger. Per i veri codici nucleari continua a usare il telefono rosso.

**Messenger: le stesse impostazioni su tutti i dispositivi (2.9.5)**

- **Un interruttore e tutti i dispositivi sono d'accordo:** attiva «Stesse impostazioni su tutti i dispositivi» nelle impostazioni del messenger. Se cambi qualcosa su un dispositivo, per esempio per quanto tempo restano i messaggi, cambia anche sul PC e su ogni telefono che partecipa, nelle chat a due come nei gruppi.
- **Una sola domanda, poi mai più:** ogni altro dispositivo mostra la domanda una volta, e lì non cambia nulla prima del tuo sì. Poi funziona da solo, anche fuori casa. Un dispositivo rimasto spento recupera tutto appena torna online.
- **Anche i gruppi:** puoi rinominare un gruppo e cambiare chi ne fa parte da ogni dispositivo che partecipa, non solo da quello che l'ha creato.
- **Decidi tu cosa condividere:** in «Cosa condivide questo dispositivo con gli altri» ogni dispositivo può tenere per sé singole impostazioni o uscire in qualsiasi momento. Le impostazioni viaggiano sigillate come ogni messaggio. Tutti i dispositivi hanno bisogno di questa versione.

**Le stesse impostazioni su tutti i dispositivi, non solo nel messenger (2.9.7)**

- **Una modifica, e vale ovunque:** «Stesse impostazioni su tutti i dispositivi» ha ora una pagina propria nelle impostazioni del PC e dei telefoni. Oltre al messenger comprende gli argomenti delle notifiche, il registro, il ping, le novità delle versioni, gli aggiornamenti, la strada verso il PC e altro. Il PC partecipa con le impostazioni che ha in comune con i telefoni.
- **Cosa resta a ogni dispositivo:** aspetto, colori, dimensione del testo, accessi, chiavi e cartelle non vengono mai condivisi. In «Condiviso dalle altre impostazioni» ogni dispositivo può anche escludere interi argomenti.
- **Era già attivo?** Allora ogni dispositivo chiede ancora una volta se possono partecipare anche le altre impostazioni. Fino al tuo sì viene condiviso solo il messenger. Tutti i dispositivi hanno bisogno di questa versione.

## App iPhone con Liquid Glass (1.4.2)

- Dalla 1.4.2 l'app per iPhone è nativa (SwiftUI). Su **iOS 26** appare nel *Liquid Glass* di Apple, su iOS 17–18 in vetro smerigliato. Installa `…-iOS-unsigned.ipa` con Sideloadly come prima: i PC associati restano.
- **Impostazioni → Aspetto** sceglie lo stile (automatico, Liquid Glass, vetro smerigliato, schede piene), vetro trasparente o normale, colore di accento, sfondo (aurora, sfumatura, copertina, tinta unita), scuro/chiaro e vibrazione. **Avanzate** apre raggio, spazio, fusione, barra delle schede e di stato (iOS 26), copertine, anello o barra, aggiornamento, dimensione del registro e *chiedi prima di fermare*. I valori consigliati sono indicati.
- L'icona segue la schermata Home: chiara, scura, colorata e su iOS 26 vetro trasparente o colorato. Gli iPhone sotto iOS 17 possono usare la build Flutter classica (`…-iOS-Flutter-classic.ipa` nello ZIP All-Files della v2.4.9, l'ultima).

## App per iPhone con tutti i dettagli e un nuovo design (2.0.5)

- **Ogni scheda si apre:** Tempo di gioco, obiettivi, Free Packages, libreria, ore totali, allarme ed eventi Steam hanno ora ciascuno la propria pagina. Anche ogni gioco, con prezzo, durata, ProtonDB e i suoi obiettivi. Quelli segreti restano coperti finché non li tocchi. L'app Android ha le stesse pagine.
- **Nuovo aspetto per iOS 27:** Le copertine si riempiono di colore dal basso fino all'obiettivo, i numeri grandi mostrano a colpo d'occhio che cosa succede, schede e pulsanti sono in Liquid Glass. Gli iPhone meno recenti, da iOS 17, hanno il vetro satinato.
- **Anche fuori dall'app:** Attività in tempo reale sulla schermata di blocco e nella Dynamic Island, widget, comandi nel Centro di Controllo, Siri e Comandi Rapidi, vibrazione. Tutto si può disattivare o regolare nelle impostazioni.
- **In tutta onestà:** Installati con Sideloadly, i widget mostreranno probabilmente solo un avviso invece dei numeri, perché al file non firmato manca il permesso di Apple per una cartella condivisa. Finora gli extra hanno girato solo nel simulatore di Apple, non su un vero iPhone.

## App per iPhone: nome, demo e AltStore (2.0.6)

- **Nuovo nome sull'iPhone:** l'app ora si chiama *Idle Remote*. Non è un prodotto ufficiale di Valve. Il programma per PC e l'app Android mantengono il nome e i tuoi PC associati restano.
- **Provarla senza PC:** la demo, nella schermata iniziale o in *Informazioni*, apre tutte le pagine con un PC e giochi inventati. Un banner lo dice, nulla va a Steam e un secondo vale un minuto.
- **TestFlight e AltStore PAL sono pronti, ma non ancora aperti.** Servono un account Apple a pagamento e il controllo di ogni versione da parte di Apple. Fino ad allora installa con Sideloadly come prima. AltStore PAL esiste solo nell'UE, in Giappone e in Brasile.

## Notifiche – direttamente dall'app del telefono (2.3.7)

- **Android: subito, senza una seconda app:** L'app del telefono tiene una propria linea con il PC, a casa direttamente e fuori casa tramite la tua casella. Android mostra per questo un piccolo messaggio silenzioso che puoi nascondere. Scegli tu che cosa viene segnalato.
- **iPhone: preparato, non ancora finito:** Il vero push richiede un account sviluppatore Apple a pagamento e una chiave nella tua casella Cloudflare. Fino ad allora è iOS a decidere quando l'app può controllare, quindi un messaggio può arrivare tardi.
- **Pulsante di prova:** Sul PC e nell'app del telefono. L'app ntfy resta un'altra via, ma non serve più.
- **Se usi la casella:** Configurala ancora una volta sul PC, poi i messaggi arrivano subito anche fuori casa. I telefoni restano associati.

**L’app per il telefono segnala le nuove versioni (4.0.2)**

- **Il telefono ti avvisa quando c’è una nuova versione:** la notifica indica la versione e dice in una riga che cosa c’è di nuovo, nella lingua dell’app. Un tocco apre l’elenco delle novità.
- **Nessuna nuova valanga:** la prima versione viene segnalata subito, tutto ciò che segue entro sei ore arriva insieme in una sola notifica. È possibile anche una volta al giorno, ognuna da sola oppure mai.
- **Android e iPhone:** lo sanno fare entrambe le app. Senza il push di Apple è iOS a decidere quando un iPhone può controllare, quindi lì la notifica può arrivare ore dopo. L’app lo dice accanto all’interruttore.
- **È il tuo PC a trovare la versione:** l’app desktop la comunica appena i file sono pronti, anche se si è appena aggiornata. Per questo la sua ricerca di aggiornamenti deve essere attiva.

**Notifiche: un messaggio invece di 29 e impostazioni più ordinate (2.9.6)**

- **Un messaggio invece di 29:** i nuovi pacchetti gratis e i giochi finiti vengono raccolti e arrivano insieme, per esempio «29 nuovi pacchetti gratis 💸», con i primi nomi sotto. Ora vengono contati anche i pacchetti che il programma aggiunge da solo appena compaiono.
- **Prima che cosa, poi quando:** la pagina delle notifiche dell'app del telefono ora chiede in quest'ordine di che cosa vuoi essere avvisato e quando: appena c'è calma, a intervalli fissi, una volta al giorno o subito. Il «quando» vale per tutti i telefoni di questo PC e si cambia sul telefono e sul PC.
- **Per gli amici dello spam:** un messaggio per ogni pacchetto esiste ancora, come «Subito, uno per uno (molti messaggi)». Solo che non è più il valore predefinito.
- **ntfy passa in secondo piano:** l'app aggiuntiva è ripiegata e spiegata meglio. Su Android non serve a nessuno, l'app del telefono avvisa da sola. Aiuta solo su iPhone, se i messaggi devono arrivare subito.

## Push sul telefono (1.8.8)

Arriva anche se l'app del telefono è chiusa o sei fuori casa. L'app gratuita ntfy mostra i messaggi. Passano dal suo server, che può leggerli e vede l'indirizzo Internet di questo PC.

1. Installa l'app gratuita ntfy sul telefono (App Store o Google Play).
2. Tocca + e inserisci il nome del canale qui sotto.
3. Invia una prova.

- **Come funziona:** Apple non consente il push alle app installate con Sideloadly, perciò i messaggi li riceve l'app gratuita *ntfy* (iPhone e Android). Attiva, inserisci una volta il canale privato in ntfy, invia una prova.
- **Allarme quando il PC tace:** se il PC si blocca o perde corrente o Internet, il telefono suona dopo 30 minuti (regolabile). L'allarme è già pronto sul server e il PC continua a rimandarlo finché è vivo.
- **Anche dal telefono:** le app mobili hanno una nuova sezione che attiva il push, mostra e copia il canale e invia una prova.
- **Decidi tu:** disattivato per impostazione predefinita, perché i messaggi passano dal server ntfy. Puoi regolare che cosa viene segnalato, le ore di silenzio, il raggruppamento, l'importanza, un limite giornaliero, un server proprio e altro, anche nella modalità server senza finestra.
- ntfy.sh limita i messaggi per indirizzo Internet e giorno. Dietro una VPN li condividi con estranei. Con un account ntfy gratuito e il suo token hai una quota tua.

## Rapporto del buongiorno (1.9.6)

Un breve messaggio ogni mattina: ore aggiunte dall'ultimo rapporto, nuovi giochi gratis, achievement ed errori. Ciò che passa da un server push esterno contiene solo numeri, a meno che tu non consenta lì i nomi dei giochi.

- **Ogni mattina sul telefono:** quante ore si sono aggiunte dall'ultimo rapporto e per quali giochi, nuovi giochi gratis, achievement, errori e che cosa è in esecuzione adesso. Il rapporto arriva nell'app del telefono e anche tramite ntfy se i messaggi push sono attivi.
- **Niente viene contato due volte:** il programma ricorda un'immagine della tua libreria e la confronta la mattina dopo. Arresti, pause e aggiornamenti nel frattempo non cambiano nulla.
- **Poco esce da casa tua:** ciò che passa dal server ntfy contiene solo numeri. I nomi dei giochi ci vanno solo se lo attivi tu.
- **Decidi tu:** ora e giorni, contenuto, quanti nomi, con quanto ritardo può arrivare se il PC era spento, nessun messaggio se non è successo nulla. Un pulsante mostra il rapporto in qualsiasi momento.

## Accesso a Steam con il telefono (2.0.3)

Quando Free Packages ha bisogno di un nuovo accesso, un tocco nell'app del telefono lo avvia. Il PC mostra un codice QR, lo scansioni con l'app ufficiale di Steam e confermi lì. Nessuna password passa da questo programma. Richiede il telecomando cifrato.

- **Avviare sul telefono, scansionare al PC:** quando l’accesso a Steam è scaduto, l’app del telefono mostra quale PC lo chiede. Un tocco e quel PC mostra un codice QR, lo scansioni e confermi nell’app ufficiale di Steam, e Free Packages riprende da dove si era fermato.
- **La password resta a Steam:** Non passa mai da questo programma. Il link viaggia solo sulla connessione cifrata verso il telefono, mai tramite ntfy e mai nel registro. Conferma solo se hai appena toccato tu.
- **Si rinnova da solo:** Il PC conserva l'accesso confermato cifrato con AES-256 e lo rinnova senza browser. Si può disattivare. Si regolano anche l'avviso al telefono, il tempo di attesa e il nome mostrato da Steam.
- **In tutta onestà:** La richiesta del link a Steam è stata provata davvero. Tutto ciò che segue la conferma è stato provato finora solo con uno Steam simulato.

## Steam Deck (1.9.2)

Un plugin per [Decky Loader](https://decky.xyz/) mostra lo stato dell'idle in modalità Gioco. Il Deck guarda e dà comandi; l'idle avviene sempre sul PC.

1. **Procurarsi Decky:** installa Decky Loader in modalità Desktop, se non lo hai già.
2. **Scaricare il plugin:** sempre in modalità Desktop, scarica `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` dalla release. Non decomprimerlo.
3. **Installare:** tornato in modalità Gioco, pulsante **…** → Decky (icona della spina) → ingranaggio. Attiva la modalità sviluppatore nelle impostazioni generali, poi *Developer → Install Plugin from ZIP File → Browse*.
4. **Abbinare:** attiva il telecomando dal telefono sul PC. Nel plugin scegli *Cerca nella rete di casa* o scrivi l'indirizzo, confronta l'impronta con quella sul PC e scrivi il codice di 8 caratteri.

- **Mostra:** tempo di gioco, achievement e pacchetti gratuiti con avanzamento e tempo rimanente, i giochi in esecuzione e perché qualcosa è in pausa. Un punto sull'icona lo riassume: verde = attivo, giallo = in attesa, grigio = spento, rosso = PC non raggiungibile.
- **Notifiche:** obiettivo raggiunto, tutto completato, pacchetti aggiunti, fermato; il resto in *Impostazioni*, altre opzioni in *Avanzate*.
- **Sicurezza:** stessa cifratura, stesso controllo del certificato e stessi codici monouso dell'app per telefono. L'abbinamento è salvato sul Deck in un file leggibile solo dall'utente del Deck; il file in sé non è cifrato. *Nuovo codice* o una nuova password sul PC esclude un Deck smarrito.
- **Aggiornamenti:** Decky non aggiorna da solo i plugin installati da ZIP. Installa il nuovo ZIP allo stesso modo; l'abbinamento resta.
- **Onestamente:** finora testato senza un vero Steam Deck. Uso con il controller, tastiera su schermo e standby sono i punti dove una sorpresa è più probabile.

## Fuori casa

### Telecomando fuori casa (senza VPN) (2.1.6)

Raggiungi questo PC da ovunque. Telefono e PC si incontrano in una cassetta postale nel tuo account Cloudflare gratuito. Cloudflare trasporta solo lettere sigillate: sono cifrate, e la chiave ce l'hanno solo questo PC e i tuoi telefoni associati.

1. Crea un account gratuito su Cloudflare (o usa quello che hai).
2. Apri la pagina del token. È già tutto compilato: «Continue to summary», poi «Create Token», e copialo.
3. Incollalo qui e configura. Il programma usa il token una sola volta e non lo conserva.
4. Poi associa il telefono con il codice QR. Basta una volta, per casa e per fuori.

- **Il tuo PC raggiungibile ovunque:** telefono e PC si incontrano in una piccola cassetta postale nel tuo account Cloudflare gratuito. Si configura una volta con pochi clic nelle impostazioni, gruppo del telecomando. Le app imparano la strada da sole alla prossima apertura in casa, senza nuovo codice QR. In casa continuano a parlare direttamente con il PC.
- **Nessuno legge:** ogni messaggio viene sigillato con AES-256 prima di lasciare il PC o il telefono. Cloudflare trasporta solo buste chiuse. Nel router non si apre nessuna porta e decidi tu se fuori casa il telefono può comandare, accedere a Steam e vedere il registro, oppure solo guardare.
- **Provato con un vero iPhone:** la via attraverso Cloudflare funziona su rete mobile, anche con PC e telefono ciascuno nella propria VPN (Proton VPN). La VPN può restare attiva su entrambi i dispositivi.
- **Una scheda invece di due:** il Wi-Fi a casa e Cloudflare fuori casa ora stanno insieme, con spiegazioni più semplici. Quando la cassetta postale è configurata, i passaggi di configurazione spariscono.
- **L'indirizzo resta:** il programma ricorda l'indirizzo nel codice QR. Un altro vale solo dopo la tua conferma. I telefoni già associati non sono interessati.
- **Quale via usa adesso?** La scheda mostra se il telefono è collegato tramite Wi-Fi, Tailscale o Cloudflare, oppure quando lo era l'ultima volta. In tutte e tre le finestre del PC.
- Di norma si lascia così. Un altro indirizzo serve solo per Tailscale o una seconda rete, e il programma chiede prima di cambiare. Cloudflare non è nell'elenco perché il telefono trova quella via da solo. (2.2.3)

### Associa un telefono da ovunque (2.7.2)

- **Senza rete di casa:** *Impostazioni → Telecomando → A casa e fuori* mostra un codice QR. Scansionalo con l'app, con i dati mobili, in un altro Wi-Fi o con una VPN attiva. Finora un telefono doveva essere una volta nello stesso Wi-Fi.
- **Un invito, non un passe-partout:** il codice QR fa entrare un telefono, per 10 minuti, e non può fare altro. Entrambi i numeri si possono impostare. Il codice di associazione comune non c'è. Il telefono riceve subito una chiave propria: puoi dargli diritti e disconnetterlo come ogni altro.
- **La VPN viene chiamata per nome:** se il PC non risponde e una VPN è attiva, l'app lo dice e spiega cosa aiuta, invece di un semplice «non raggiungibile».
- **Cosa serve:** la cassetta postale nel tuo account Cloudflare. Se la tua è troppo vecchia e va configurata di nuovo, te lo dice il PC.

### Un telefono può abbinarne un altro (2.8.8)

- **Nessuno deve essere al PC:** un telefono amministratore mostra un codice QR in *Gestisci telefoni → Associa un altro telefono*. L'altro telefono lo scansiona, oppure glielo mandi come link. Funziona da ovunque, tramite la tua casella Cloudflare.
- **Decidi tu cosa può fare quello nuovo:** solo guardare o controllare, per quanto vale il codice QR e quanti telefoni fa entrare. Non crea mai un amministratore; lo fai dopo nell'elenco. Se il telefono che invita perde i diritti di amministratore, il suo codice QR non vale più da subito.
- **Cosa serve:** questa versione sul PC e sul telefono amministratore, più la casella. Il nuovo telefono richiede la versione 2.7.2 o successiva.

### Elenco dei telefoni: a quando risale l'aggiornamento di sicurezza Android? (2.9.4)

- **La vera età di un telefono Android:** un Pixel dice sempre solo “Android 17”, anche dopo grandi aggiornamenti. L'elenco dei telefoni associati sul PC ora mostra anche la data dell'aggiornamento di sicurezza. L'app per telefono la invia solo al tuo PC, e di nuovo dopo ogni aggiornamento.
- **I ritardatari si notano:** se l'aggiornamento ha più di 90 giorni, compare un ⚠. Puoi impostare il numero di giorni (“Segnala gli aggiornamenti di sicurezza più vecchi di questi giorni”) o nascondere la data (“Mostrare la data dell'aggiornamento di sicurezza dei telefoni Android”), nella parte avanzata delle impostazioni del telecomando. Anche l'app sul telefono deve avere questa versione.

### L'altra strada: Tailscale (VPN)

Installa [Tailscale](https://tailscale.com/) su PC e telefono e usa l'indirizzo segnato *Tailscale* (100.x.x.x). Non aprire porte sul router.

**Proton VPN e simili qui non aiutano:** portano il telefono su internet, non ai tuoi dispositivi, e Android consente una sola VPN alla volta. Tailscale (gratis per uso privato) collega i tuoi dispositivi direttamente e in modo cifrato.

Sviluppatori: l'API è descritta in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Una piccola festa quando il tuo tempo di gioco totale raggiunge un traguardo, sul PC e sul telefono (3.0.7)

- **20.000 ore capitano una volta sola:** quando il tuo tempo di gioco totale raggiunge un traguardo, il PC e l'app per telefono te lo dicono. Ogni traguardo si festeggia esattamente una volta, anche dopo un riavvio. Se l'hai superato fino a 7 giorni prima di questo aggiornamento, la festa viene recuperata.
- **Non disturba:** un piccolo avviso con il pulsante «Mostra immagine», nient'altro. Aspetta mentre giochi tu, e di notte fino al mattino.
- **Un'immagine da condividere:** le tue ore, i giorni di fila, la data e il numero di giochi, in formato largo, quadrato o verticale. Sul PC la salvi o la copi, sul telefono la condividi. Fino ad allora resta sul tuo dispositivo. Tutti i traguardi raggiunti sono in *Traguardi raggiunti*.
