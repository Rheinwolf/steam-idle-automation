# Strumenti extra

Oltre all'idle, il programma offre una piccola cassetta degli attrezzi, soprattutto in **⚙ Impostazioni** o nella scheda **🎁 Free Packages**.

## 🃏 Carte collezionabili (0.7.1)
Mette in idle i giochi che hanno ancora carte da ottenere e controlla la pagina delle medaglie ogni 20 minuti (`cards_check_minutes`). 4 giochi contemporanei per impostazione predefinita (`cards_parallel`). Richiede l'accesso Free Packages.

1.6.1: **Ottieni le carte nell'ordine che vuoi:** sette ordini (meno carte rimaste, meno giocato, casuale …) e un riscaldamento facoltativo che prima avvia molti giochi insieme finché le loro carte possono uscire.

### Tutte le carte rimaste in un colpo solo, con un messaggio quando ne arriva una (3.0.4)

- **Uno dopo l'altro:** il pulsante “Carte collezionabili” accanto alla lista del tempo di gioco passa per tutti i giochi che hanno ancora carte. I giochi sotto le 3 ore si scaldano prima insieme, poi ognuno gira da solo fino alla sua ultima carta, viene chiuso e parte il successivo. Con più giochi insieme Steam non dà quasi carte.
- **Vedi quando una carta è arrivata:** ogni gioco mostra quante carte mancano e quando arriva all'incirca la prossima. Una lista conserva ciò che è arrivato, con nome e ora, e il telefono riceve un messaggio: a ogni carta, a ogni gioco finito, solo alla fine o mai. L'app per telefono ha una pagina apposita che avvia e ferma anche.
- **Tempo di gioco e achievement aspettano intanto** e poi riprendono da soli, quindi in quel tempo non raccolgono ore. Se non lo vuoi, disattiva “Nel frattempo metti in pausa Tempo di gioco e Achievement”; le carte arrivano allora più lentamente.
- **I tuoi numeri restano:** se avevi già cambiato il numero di giochi o il riscaldamento, è scelto “Valori personalizzati”. Tutti gli altri hanno “In un colpo solo (consigliato)” invece di quattro giochi insieme.

### Controllo carte (3.3.1)

- Un gioco nuovo porta spesso delle carte, e nessuno le raccoglie finché qualcuno non preme avvia. Il controllo legge la tua pagina delle medaglie ogni poche ore e avvia la raccolta da solo. Serve l'accesso web (sessionid e steamLoginSecure). Se lo fermi a mano, quei giochi restano in pace finché non arrivano altre carte.
- **Spento finché non lo vuoi:** scegli ogni quanto guarda, se raccoglie o avvisa soltanto, se contano tutte le carte o solo quelle nuove, quante devono essere e se il tempo di gioco in corso ha la precedenza.
- Le carte richiedono spesso più di due ore di gioco, e con ciò il rimborso è perso. Con la protezione rimborsi attiva il controllo aspetta; l'avvio a mano prende sempre tutti i giochi.
- **Anche su Android e iPhone:** la pagina delle carte dice quando il PC ha guardato, quando guarderà di nuovo e che cosa aspetta. Ci sono anche tutte le impostazioni.

## 🛒 Inventario e mercato (1.6.1)
- **Inventario e mercato** (accanto alle carte collezionabili): tutti i tuoi oggetti Steam con l'offerta più economica, quanto ricevi dopo le commissioni di Steam, il valore in gemme e se rende di più vendere o ottenere gemme. Le medaglie mostrano quali carte mancano e quanto costano. Le tue offerte vengono confrontate con la più economica.
- **Carte mancanti presso il bot di scambio:** l'elenco delle medaglie mostra quali carte mancanti ha il bot di SteamCardExchange. Aprendo un set, ogni carta mancante mostra la disponibilità e il prezzo in crediti. Viene solo mostrato e collegato, il programma non invia mai un'offerta di scambio. una sola richiesta vale per tutti i giochi e dura 6 ore. Parte solo quando lo chiedi, senza accesso né dati dell'account. Filtro, limiti e controllo automatico sono regolabili (`market_trade_*`). (1.9.1)
- **Si vende solo dopo il tuo sì:** è disattivato finché non lo permetti. Poi vedi l'elenco esatto con i prezzi e lo confermi, e Steam chiede ancora una volta nella propria app per telefono. Restano una copia di ogni oggetto e tutte le carte foil, gli oggetti costosi vengono offerti solo uno alla volta, c'è un limite giornaliero e una vendita la cui risposta è andata persa non viene mai ripetuta.
- **Regolabile:** regola del prezzo, prezzo minimo, pause, limiti e altro (`market_*`, `cards_order`, `cards_warmup_*` in `config.json`). Provato con dati di esempio, non ancora con una vera vendita su Steam.

### Di più per carte e mercato (1.8.9)
- **Ordine d'acquisto più alto:** l'inventario mostra quanto qualcuno pagherebbe subito per un oggetto. *Vendi agli ordini d’acquisto* vende subito a quel prezzo, ma solo da una quota dell'offerta più economica che stabilisci tu (70 % di base).
- **Nuovi prezzi per le tue offerte:** il programma calcola nuovi prezzi secondo la tua regola e mostra il vecchio e il nuovo fianco a fianco. Cambia solo ciò che confermi. Stabilisci di quanto un prezzo può scendere e da quale età e quale differenza viene toccato.
- **Pacchetti di carte:** una nuova scheda mostra per quali giochi puoi creare pacchetti, quante gemme costano e se conviene. Si creano e si aprono lì, dopo un'anteprima e il tuo sì. Poiché nulla di ciò si può annullare, è disattivato finché non lo permetti.
- **Provato solo con dati di esempio:** niente di tutto questo è stato ancora provato su un vero account Steam. Comincia con un oggetto economico.
- **«Accesso non effettuato» anche se lo è:** Steam rilascia un accesso proprio per le pagine della comunità. Ora il programma se lo procura da solo tramite la sua finestra di accesso; prima inviava quello del negozio, che lì Steam rifiuta. La raccolta di carte e il conteggio degli oggetti dei saldi nell'aiuto per gli eventi avevano la stessa causa. Se il programma non ha ancora una finestra di accesso salvata, accedi ancora una volta.

### L'inventario ha una pagina tutta sua (1.9.3)
- **Tutto in un elenco:** la nuova pagina *Inventario* della finestra principale riunisce tutti i tuoi inventari di Steam: carte, sfondi, emoticon, pacchetti di carte e gli oggetti dei tuoi giochi. Con il valore al netto delle commissioni di Steam, come elenco o sommato per gioco, e con filtri per gioco, tipo, stato e prezzo.
- **Fare piazza pulita:** *Vendi tutto ciò che è mostrato* mette in vendita ciò che il filtro lascia. Prima vedi ogni oggetto, il numero di pezzi e quanto ricevi al netto delle commissioni; senza il tuo sì non si vende nulla. A seconda dell'account, Steam chiede poi di confermare ogni offerta nella sua app per telefono. Il programma te lo dice, ma non può farlo al posto tuo.
- **I preferiti restano:** *Proteggi / sblocca* impedisce che un oggetto venga venduto, trasformato in gemme o aperto. *Non vendere mai oggetti di questo gioco* esclude un gioco intero. Ciò che supera un prezzo scelto da te (2 come impostazione iniziale) viene offerto solo uno alla volta.
- **Regole proprie:** prezzo minimo, copie che restano, tipi, limiti giornalieri, pause, colonne e doppio clic si impostano direttamente nella pagina. La finestra del mercato mantiene le proprie regole, più prudenti. L'elenco si può salvare come file CSV.
- **Provato solo con dati di esempio:** niente di tutto questo è stato ancora provato su un vero account Steam. Comincia con un oggetto economico.

### L’andamento dei prezzi di tutto il mercato (2.4.4)
- **«Andamento dei prezzi di tutto il mercato» (disattivato di base):** carica quanto è costato ognuno dei circa 460.000 oggetti da quando esiste: prima i tuoi, lentamente e senza il tuo accesso. Servono circa sei-sette settimane di funzionamento e mezzo gigabyte; il programma calcola entrambi prima di iniziare. Riprende dopo ogni riavvio, si può mettere in pausa e aspetta mentre si carica il tuo inventario o l’elenco del mercato. Ambito, ordine, periodo, ritmo e dimensione sono regolabili.
- **«Ogni quanto aggiornare»:** i tuoi oggetti (ogni giorno) e tutto il mercato (ogni 7 giorni, prima 30) hanno ora ciascuno il proprio intervallo, da ogni giorno a ogni anno o solo a mano. Prima di caricare tutto il mercato ogni giorno, il programma avvisa con i numeri: circa 14 GB di download al mese.
- **Caricato una volta, continuato gratis:** poi ogni aggiornamento dell’elenco del mercato aggiunge il nuovo prezzo. La vista del mercato ha una colonna a 30 giorni e un grafico si apre senza chiedere di nuovo a Steam.

### Scambiare carte doppie con gli amici (2.6.5)
- **«Scambio carte» nell’inventario:** il programma confronta le tue carte doppie con gli inventari pubblici dei tuoi amici ed elenca scambi uno a uno, sempre stesso gioco e stesso tipo. Puoi aggiungere altre persone con il loro link di scambio.
- **Guarda soltanto:** il programma non invia, accetta o conferma mai un’offerta. Mostra la lista esatta e apre la pagina di scambio di Steam nel browser; componi l’offerta, la invii e la confermi tu. Un messaggio per la chat è pronto da copiare.
- **«Scambia carte» nelle impostazioni:** cosa può ricevere ognuno, quante copie restano, carte foil, medaglie finite, limite di prezzo, giochi saltati e la pausa tra due inventari. In una finestra stretta l’inventario mostra ora un elenco invece di schede tagliate.

### Una lista osservati con avviso di prezzo per il mercato di Steam (2.6.1)
- **«Lista osservati» nell’inventario:** aggiungi oggetti con il clic destro, dal tuo inventario o da tutto il mercato, oppure con il link di una pagina del mercato. Per ognuno scegli un prezzo desiderato minimo e massimo, una variazione in percentuale, il periodo e un intervallo proprio.
- **Avvisa soltanto:** l’avviso non compra e non vende mai nulla e interroga Steam senza il tuo accesso. Si fa sentire una volta, è di nuovo pronto quando il prezzo è tornato indietro e arriva su PC e telefono. Nelle ore di silenzio aspetta che finiscano.
- **«Avviso di prezzo» nelle impostazioni:** ogni quanto controlla, quale prezzo conta, quanti controlli di fila servono, promemoria, ore di silenzio e la pausa tra due domande. Se è troppo per Steam, rallenta da solo.

### L’inventario ricorda tutto (2.3.8)
- **Contenuto e prezzi restano:** la pagina Inventario si apre subito con l’ultimo stato noto, anche senza internet o senza accesso. I prezzi vecchi diventano grigi invece di sparire. Non si vende mai in base a un prezzo vecchio; prima si chiede di nuovo a Steam.
- **«Storico prezzi»:** il clic destro su un oggetto mostra il suo grafico con i pezzi venduti; in più ci sono una colonna con la tendenza a 30 giorni e l’esportazione in CSV. «Valore nel tempo» mostra quanto valeva il tuo inventario giorno per giorno.
- **«Tutto il mercato» (disattivato di base):** mette circa 460.000 oggetti con prezzo e offerte nella cache e li rende ricercabili. Chiede lentamente e senza il tuo accesso, ricorda il punto e si può mettere in pausa. Tutti i limiti sono regolabili.

### Un diario di bordo per l’inventario (2.4.0)
- **Ogni oggetto ha una cronologia (disattivata di base):** una volta attivata, ogni lettura dell’inventario annota con data e ora che cosa è nuovo, sparito, di più, di meno, più caro o più economico. Se Steam non consegna l’inventario di un gioco, non conta come sparito. Il periodo precedente non si può recuperare.
- **«Cronologia»:** una nuova vista elenca tutti i cambiamenti; «Che cosa c'era un certo giorno» mostra che cosa avevi in un giorno qualsiasi e quanto valeva allora. Clic destro su un oggetto e «Quantità e prezzo nel tempo» mostra il grafico, l’elenco e l’esportazione in CSV.
- **Scegli tu per quanto:** 3, 7, 14 o 30 giorni, 3 o 6 mesi, 1 anno, tutto oppure un numero di giorni a scelta; per tutti gli oggetti o per uno solo. Con un periodo più corto si chiede prima di eliminare le voci più vecchie. L’inventario si può leggere da solo ogni 24 ore, così non manca nessun giorno.
- **I grafici** di prezzi e valore offrono ora anche 3, 7 e 14 giorni e 6 mesi.

### Vendere tutto l'inventario al proprio ritmo (3.2.5)

- **Il ritmo lo decidi tu:** prima di una vendita, l'anteprima chiede ogni quanto mettere in vendita un oggetto: ogni 5, 10, 15, 30 o 60 secondi, oppure qualsiasi numero da 2 secondi a 1 ora (10 di base). Vedi subito quanto dura tutto e quando finisce.
- **Perché Steam Guard tenga il passo:** se vuoi, una pausa più lunga dopo un certo numero di oggetti, un'attesa finché troppe offerte non sono confermate e l'ordine a scelta (come nell'elenco, prima i più cari o i più economici, gioco per gioco). A confermare resti tu, nell'app di Steam.
- **In pausa quando vuoi:** una barra mostra cosa è in vendita, quando arriva il prossimo oggetto e quanto manca. Puoi mettere in pausa, riprendere, fermare o cambiare ritmo a metà. Ciò che è già in vendita resta in vendita.
- **Android e iPhone:** mentre il PC vende, la pagina iniziale mostra lo stesso con pausa, stop e ritmo. Il telefono non avvia mai una vendita e non ne conferma nessuna.

## 🧩 Compra le carte mancanti (3.2.7)
Calcola quante copie di ogni carta ti mancano fino al livello di medaglia scelto e apre la pagina di Steam con le quantità giuste. Il pulsante lì lo premi tu; il programma non compra mai nulla.

- **Il numero giusto di ogni carta:** una medaglia di livello 5 richiede cinque copie di ogni carta. Con 5 carte su 10 ne servono cinque di ogni mancante e quattro di ognuna che hai già. I doppioni e i livelli già raggiunti vengono sottratti.
- **Un set o molti insieme:** scegli i set a mano o prendi il suggerimento, per esempio solo set iniziati, solo giochi con un certo numero di ore, solo un certo numero di set o solo fino a un budget. I set con una carta molto cara si possono escludere.
- Su Steam controlla i prezzi e premi lì il pulsante. Steam crea ordini di acquisto e serve abbastanza credito nel Portafoglio di Steam. Le carte comprate non si possono vendere né scambiare per una settimana. Gli ordini di acquisto ancora aperti qui non sono contati.
- **Dove si trova:** il pulsante «Compra le carte mancanti» nell'inventario, tra gli strumenti gratuiti e nella finestra *Inventario, medaglie e mercato*. «Nel carrello su Steam» apre la pagina di Steam già compilata; se non entra tutto in una pagina, le pagine arrivano una dopo l'altra.
- **Anche su Android e iPhone:** «Compra le carte mancanti» nelle statistiche e nella pagina delle carte. Il PC fa i conti, il telefono apre la pagina di Steam nel suo browser, dove devi aver effettuato l'accesso.
- **Tutti, non solo i primi dieci:** ora il PC legge poco a poco i prezzi di tutti i set adatti, che il telefono sia aperto o no. Interroga Steam abbastanza lentamente, quindi una lista lunga richiede alcune ore. Dopo un riavvio riprende da dove si era fermato. (3.9.8)
- **Un vecchio prezzo resta visibile, con la data:** prima spariva dopo sei ore e tornava «prezzo sconosciuto». Il carrello continua a non essere mai riempito con prezzi vecchi: prima il PC chiede di nuovo a Steam. (3.9.8)
- **Vedi a che punto è:** PC e telefono mostrano per esempio «120 di 507» e dicono perché un prezzo manca ancora. (3.9.8)
- **Prima si finisce ciò che è iniziato:** ora la lista mostra solo ciò che manca alla prossima medaglia di ogni set, così 22 carte per set diventano una manciata. Il conto fino al livello di medaglia scelto è a un tocco di distanza. (4.0.1)
- **Ordina come vuoi:** meno carte mancanti, più economici, più giocati o per nome, ora anche sul telefono. (4.0.1)
- **Che cosa porta:** la pagina dice quante medaglie, e circa quanto denaro, servono per il prossimo livello di Steam e quanti XP danno insieme tutti i set aperti. I set completi e le carte che possono ancora arrivare gratis sono contati a parte. (4.0.1)

## 🏅 Il tuo livello Steam e la via più economica per salire (3.3.5)

- **A che punto sei:** la finestra «Livello Steam» nella scheda Free Packages mostra il tuo livello, i tuoi XP e quanti ne mancano. Dice anche da dove vengono i tuoi XP e cosa porta un livello più alto: più posto nella lista amici, una nuova vetrina ogni dieci livelli e bustine più spesso.
- **La via più economica:** scegli il prossimo livello, la prossima decina o un livello tuo. Il programma sceglie le medaglie le cui carte mancanti costano meno, parte da quelle che puoi creare gratis con le carte che hai già e somma il prezzo.
- **Le tue regole:** un limite di prezzo per un livello di medaglia e uno per tutto insieme, fin dove può salire una medaglia, con o senza carte foil. I giochi che ti danno ancora carte restano fuori, a meno che tu non li voglia.
- **Niente si compra da solo:** si apre la pagina di Steam con le carte mancanti e lì premi tu il pulsante. Prima del prossimo acquisto quel set viene riletto, così nulla si compra due volte.
- **Anche su Android e iPhone:** la pagina «Livello Steam» nella libreria mostra livello, obiettivo ed elenco. I telefoni che possono controllare il PC possono fargli chiedere di nuovo a Steam e cercare set più economici. Sul PC scegli quali telefoni la vedono.
- Servono la tua chiave Steam Web API e un profilo pubblico, e per la via con le carte il tuo accesso al sito di Steam. Se vuoi, il programma controlla regolarmente e ti avvisa a ogni nuovo livello; all'inizio è disattivato.
- **Basta liste vuote senza una parola (3.7.5):** se la strada verso il prossimo livello non offre nulla, l’app desktop e l’app per telefono ora dicono perché e che cosa aiuta, per esempio perché le tue medaglie sono complete o perché alcuni giochi danno ancora carte gratis. Se Steam rifà di nuovo la pagina, dicono anche questo.

## 🩺 Il controllo di Steam nota quando Steam cambia qualcosa (3.3.7)

- **Cosa fa:** a volte Steam rifà le sue pagine senza dire nulla, e allora un elenco di questo programma resta vuoto. La finestra «Controllo di Steam» nella scheda Free Packages fa a Steam le 26 domande che il programma fa anche di solito e mostra per ognuna se la risposta è quella attesa e a cosa serve.
- **Ti dice cosa non va davvero:** Steam ha cambiato qualcosa, il tuo accesso è scaduto, la tua chiave Web API non è accettata, il tuo profilo è privato o Steam ha un guasto momentaneo? Ogni riga ha una spiegazione semplice e cosa puoi fare.
- **Un rapporto da copiare:** un pulsante copia il risultato come testo, così una riparazione parte dal punto giusto. Non contiene chiavi, nomi di account né nulla delle tue risposte.
- **Da solo, se vuoi:** il programma controlla regolarmente e ti avvisa quando Steam risponde in modo diverso, e di nuovo quando torna a funzionare. Parla solo se un secondo controllo trova la stessa cosa; un piccolo singhiozzo resta in silenzio. All'inizio è disattivato.
- **Anche su Android e iPhone:** la pagina «Controllo di Steam» nella libreria mostra ogni riga, con in cima ciò che richiede attenzione. I telefoni che possono controllare il PC possono avviare un controllo. Sul PC scegli quali telefoni la vedono.
- Legge soltanto: nulla viene comprato, venduto o modificato. Le domande che richiedono la tua chiave o il tuo accesso vengono saltate se mancano, e puoi deselezionarle una per una.

## 💖 Lista desideri e allarme offerte (0.7.5)
*Lista desideri …* nella scheda Free Packages: la tua lista con prezzi di oggi, sconti e fine dell'offerta. L'**allarme offerte** controlla ogni N ore (`wishlist_check_hours`) e scrive una riga di log quando un gioco raggiunge lo sconto minimo (`wishlist_min_discount`, predefinito 50 %) o il prezzo massimo (`wishlist_max_price`). Ogni prezzo viene segnalato una volta.

### Prezzi desiderati per la tua lista dei desideri (3.3.3)

- **Di' quanto può costare:** ogni gioco della lista dei desideri può avere un prezzo suo, uno sconto minimo o «solo al prezzo più basso». Quando succede, lo vieni a sapere. Gli altri giochi seguono le regole generali, e puoi silenziare singoli giochi.
- **È davvero conveniente?** L'elenco mostra il prezzo più basso accanto a quello di oggi. Con la tua chiave gratuita di IsThereAnyDeal è il prezzo più basso mai visto su Steam; senza, il programma usa i prezzi che ha visto da solo.
- **Avvisato una volta, e in tempo:** un messaggio sul PC, sul telefono e, se vuoi, su Discord e simili, una sola volta per offerta. Se vuoi, arriva anche un promemoria qualche ora prima della fine. Finora c'era solo una riga nel registro. Il programma non compra mai nulla.
- **Anche su Android e iPhone:** la pagina «Lista dei desideri e allarme offerte» nella libreria mostra prezzi, prezzi più bassi e fine delle offerte, con ricerca e filtri. I telefoni che possono controllare il PC possono impostare lì i prezzi desiderati. Sul PC scegli quali telefoni vedono l'elenco, e il telefono non conserva nulla.

## 📅 Calendario delle uscite (2.8.1)
Mostra quando escono i giochi della tua lista dei desideri di Steam e ti avvisa prima. Per alcuni giochi Steam indica il giorno esatto, per altri solo il mese, il trimestre o l'anno; questi stanno sotto il mese, perché il calendario non inventa mai un giorno. Non serve accedere, ma la lista deve essere pubblica o va inserita una chiave Web API.

- **La lista dei desideri come calendario:** *Pacchetti gratuiti → Calendario delle uscite* mostra ogni gioco con la sua immagine nel giorno in cui esce, mese per mese o come lista con conto alla rovescia. Un clic apre la pagina del negozio.
- **Avvisa in tempo:** ricevi un messaggio il giorno prima, quando un gioco è uscito, quando viene annunciata una data e quando viene spostata. Sul PC, sul telefono e, se vuoi, su Discord e simili. I singoli giochi si possono silenziare.
- **Non inventa mai un giorno:** se Steam indica solo un mese, un trimestre o un anno, il gioco sta sotto il mese e non in una data immaginaria.
- **Da portare via:** tutti i giorni esatti si possono salvare come file di calendario per Google Calendar, Outlook o il telefono. Non serve accedere, ma la lista deve essere pubblica o va inserita una chiave Web API.

## 📰 Novità dei tuoi giochi (3.2.4)
Note sulle patch e novità dei produttori dei tuoi giochi, così come le pubblica Steam. Non servono né accesso né chiave. A Steam si chiede gioco per gioco: spesso per quelli a cui giochi, di rado per gli altri.

- **Un solo elenco per tutti i tuoi giochi:** il pulsante «Novità dei tuoi giochi» nella pagina *Statistiche* mostra le note sulle patch e gli annunci dei giochi che possiedi, prima i più recenti. Solo note sulle patch, solo non letti, solo giochi con la stella, oppure con la ricerca. Il testo si legge direttamente nell'app, nella tua lingua dove gli sviluppatori l'hanno tradotto. Un clic destro su un gioco in corso apre le sue novità.
- **Ti avvisa se vuoi:** dai una stella ai tuoi giochi preferiti e ricevi un messaggio quando c'è qualcosa di nuovo, sul PC, sul telefono e, se vuoi, su Discord e simili. Più articoli vengono raccolti in un solo messaggio.
- **Con riguardo per Steam:** senza accesso e senza chiave. L'app chiede gioco per gioco, al massimo 240 volte l'ora: spesso per ciò che giochi, di rado per il resto. Con una libreria grande servono uno o due giorni perché ogni gioco sia stato chiesto una volta. Quanto spesso e per quali giochi si può impostare.
- **Android e iPhone:** lo stesso elenco si apre dalla pagina *Libreria* dell'app, e ogni pagina di gioco porta alle sue novità. Ciò che leggi su un dispositivo risulta letto su tutti.

## 🔑 Riscattare chiavi (0.7.4)
Incolla molte chiavi Steam in una volta; il programma le riscatta una alla volta rispettando il limite di Steam. L'elenco dei risultati (`keys_redeemed.json`) salva le chiavi solo **mascherate**.

## 💾 Salvataggi (0.7.8)
Elenca ogni gioco con salvataggi Steam Cloud su questo PC. Fai il backup dei giochi scelti o di tutti come ZIP, conserva i N più recenti per gioco (`savegame_keep`), ripristina qualsiasi backup. Prima di ogni ripristino i file attuali vengono salvati. Per spostarli su un altro PC: copia la cartella dei backup, sceglila lì e ripristina.

**Salvataggi fuori da Steam Cloud (1.3.9):** con il database Ludusavi (manifesto aperto, scaricato su richiesta, in cache, aggiornato ogni settimana via ETag) la finestra trova anche salvataggi in AppData, Documenti, cartella del gioco e registro. Ogni posizione è salvata in forma portabile (`<winAppData>/…`). Opzioni: giochi, posizioni, altri sistemi, Proton, registro, freni di sicurezza – vista base più «Avanzate». Licenza: Ludusavi Manifest MIT, dati PCGamingWiki CC BY-NC-SA 3.0.

**Editor dei salvataggi (1.4.1):** *✏ Modifica salvataggio…* apre i file di salvataggio del gioco scelto e cambia singoli valori: JSON, INI/CFG, XML, plist, SQLite, PlayerPrefs di Unity nel registro e salvataggi gzip/zlib nel loro formato, il resto in esadecimale (ricerca di numeri e testo, modifica di byte). Vengono scritti solo i valori modificati, il resto resta identico byte per byte. Prima di ogni salvataggio il file viene copiato in `savegames/editor/<AppID>/` (*Annulla* lo ripristina); se il gioco ha cambiato il file nel frattempo non viene scritto nulla. Chiudi prima il gioco. 22 opzioni (`save_editor_*`).

**Nuova scheda principale *💾 Salvataggi* (1.4.7):** ogni gioco della libreria in un elenco, accanto ai salvataggi trovati su questo PC (cartelle Steam Cloud e percorsi Ludusavi): origine, file, dimensione, ultima modifica e backup già fatti. Cerca per nome o AppID, mostra tutti i giochi, solo quelli con o senza salvataggi, e ordina per nome, ultima modifica, dimensione o AppID, qualunque cosa sia in idle. *✏ Modifica salvataggio…*, *💾 Backup ora*, *📂 Apri cartella* e *Mostra percorsi* valgono per il gioco scelto; *📄 Apri un file qualsiasi…* apre un salvataggio che la ricerca non ha trovato. Prima l'editor era a quattro clic sotto *Impostazioni → Extra → Salvataggi*. *✏ Modifica salvataggio…* apre subito l'editor per quel gioco, *🗂 Salvataggi …* apre la finestra dei backup con il gioco già selezionato. cerca automaticamente all'apertura della scheda, elenca anche i salvataggi di giochi fuori libreria, mostra i backup e cosa fa il doppio clic (modifica, percorsi, cartella, backup). Salvate in `config.json` (`savetab_*`).

**Salvataggi in chiaro, menu trucchi e mod (1.5.7):**
- **Denaro invece di geroglifici:** denaro, esperienza, biscotti o sfere appaiono come valori semplici, con pulsanti rapidi (+1.000.000, ×10, Max) e trucchi pronti come «ripara tutto» o «tutte le abilità». Primi giochi: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Trucchi e testo chiaro:** questo nuovo pulsante nella scheda dei salvataggi mostra anche i codici, i comandi della console e le opzioni di avvio dei giochi stessi (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 giochi in tutto) e inserisce un salvataggio completato (Tomb Raider 2013, Just Cause 2).
- **Mod dal proprio repository GitHub:** installate, aggiornate e rimosse con un clic, per prima il Buckshot Mod Menu. Un programma di installazione parte solo se il suo checksum corrisponde a quello di GitHub.
- **Solo offline:** i giochi online o con anti-cheat restano bloccati. Ogni salvataggio viene copiato prima di una modifica e riletto dopo. I valori dei camion sono stati verificati con salvataggi reali, ma non ancora nel gioco in esecuzione. Opzioni: `cheats_*` in `config.json`, comprese descrizioni di giochi proprie.

**Salvataggi di giochi non di Steam, registro più sicuro (2.5.5):**
- **Giochi non di Steam:** La scheda dei salvataggi ora trova anche quelli dei giochi che hai aggiunto tu a Steam e dei giochi nelle cartelle che indichi. Li cerca nel database Ludusavi (circa 2.700 giochi che non sono su Steam, più quelli che esistono anche altrove).
- **Giochi personali:** Per tutto ciò che nessuna lista conosce, inserisci un nome e scegli le cartelle o i file. Backup e ripristino funzionano come per ogni altro gioco. Unità intere e cartelle come Documenti vengono rifiutate.
- **Registro ripristinato in sicurezza:** Prima di un ripristino ora viene salvato anche lo stato attuale delle chiavi di registro, e la domanda mostra le chiavi. Vengono scritte solo le chiavi che il database assegna a questo gioco; tutto il resto di un backup resta fuori. Se una parte del backup è danneggiata, non viene modificato nulla.
- **Niente più valori a metà:** I giochi Unity salvano alcuni numeri in una forma insolita che i backup tagliavano a metà. Ora restano identici byte per byte. Nuove opzioni: chiavi per tutti gli utenti, mantenere i valori più recenti o ripristinare esattamente, limite di dimensione. I salvataggi nel registro dei giochi avviati con Proton su Linux non sono ancora inclusi.

### I salvataggi si copiano da soli (3.3.4)

- **Giochi, smetti, al sicuro:** quando chiudi un gioco, il programma copia i suoi salvataggi. Prima li confronta con l'ultima copia, così non copia nulla due volte se non è cambiato niente.
- **Fa ordine da solo:** restano cinque copie automatiche per gioco, o quante ne vuoi. Puoi anche fissare un'età massima e un limite di spazio. La più recente resta sempre, e le copie fatte a mano non vengono mai eliminate da questa pulizia.
- **Le tue regole:** tutti i giochi, solo alcuni o tutti tranne alcuni. Se vuoi, copia anche all'avvio di un gioco o ogni pochi minuti mentre giochi. Il pulsante «Backup di ciò che è cambiato» lo fa subito per tutti i giochi. Ti avvisa solo se qualcosa va storto, dopo ogni copia oppure mai.
- **Anche su Android e iPhone:** la pagina «Salvataggi» nella libreria mostra quali giochi hanno copie, di quando sono e quanto pesano. I telefoni che possono controllare il PC possono avviare lì una copia. Sul telefono non arriva mai alcun file, e il ripristino si fa solo sul PC.
- Funziona mentre il programma è in esecuzione, per i giochi avviati tramite Steam. Su Mac Steam non dice quale gioco è aperto, quindi lì funziona solo il pulsante. All'inizio è disattivato; si attiva nelle impostazioni.

## 💽 Spazio su disco e installazioni (0.7.6)
Ogni cartella di libreria Steam con spazio libero, ogni gioco installato per dimensione e ultima partita, *Apri cartella*, *Disinstalla in Steam*. Gli **avanzi** (cache degli shader, file workshop, download abbandonati di giochi non più presenti) finiscono solo nel **cestino** – mai cancellati definitivamente, mai una cartella di gioco.

### Quali giochi possono andarsene quando un disco è pieno (3.4.0)

- **Lasciarlo acceso non è giocare:** Steam scrive «ultima partita: oggi» su ogni gioco lasciato in esecuzione. Il programma toglie prima il proprio tempo, e vedi cosa non tocchi davvero da anni.
- **Solo quanti ne servono:** dici quanti GB devono restare liberi. Il programma segna giusto i giochi necessari, prima quelli grandi che non giochi da tempo, e prima ancora conta ciò che Steam ha dimenticato di cancellare.
- **A disinstallare è Steam:** tu scegli, Steam chiede ancora una volta per ogni gioco. L'elenco mostra quali giochi hanno un backup dei salvataggi, e un pulsante crea prima quelli mancanti. Per lasciarlo in esecuzione un gioco non deve essere installato.
- **Le tue regole:** avviso sotto un numero di GB o una quota del disco; prima i più grandi, i più trascurati o i meno giocati; quelli recenti, nuovi o molto giocati restano; singoli giochi e dischi si possono escludere per sempre.
- **Anche su Android e iPhone:** la pagina «Fare spazio» nella libreria mostra ogni disco e lo stesso elenco. I telefoni che possono comandare il PC possono proteggere un gioco. Dal telefono non si può disinstallare nulla.
- L'elenco è nella finestra «Installazione e spazio su disco», scheda «Fare spazio». Il messaggio sul disco quasi pieno è disattivato finché non lo attivi in «Fare spazio sui dischi pieni» nelle impostazioni. Si può togliere solo il tempo annotato da questo programma.

## 🗂 Riordinare le collezioni (0.8.0, facoltativo)
Crea collezioni Steam aggiuntive secondo le regole che spunti: genere, fasce di ore, installati, licenze gratuite, obiettivi al 100 %. **Per impostazione predefinita non succede nulla.** Le tue collezioni non vengono mai toccate – il programma scrive solo collezioni con il proprio prefisso (`SIA · `). Steam deve essere chiuso; prima si fa un backup, *Ripristina backup* annulla.

### Raccolte che si riempiono da sole in base a regole (1.5.3)
- **«Tutte le demo», «tutti i giochi al 100 % di achievement», «tutto ciò che ha almeno il 90 % di recensioni positive»:** in *🏷 Riordina raccolte* ogni regola tiene piena una raccolta di Steam – oppure una per genere, tag principale, valutazione, tipo, anno di uscita o sviluppatore.
- **Modelli ed editor di regole:** 16 regole pronte in *Da modello*, oppure le tue con 28 condizioni (tipo, genere, tag, valutazione, achievement, tempo di gioco, prezzo, Steam Deck, raccolte proprie …), unite con «tutte» o «almeno una». Dimensione minima, «solo i 20 migliori» ed eccezioni sono in *Avanzate*; il numero di giochi adatti si vede in tempo reale.
- **Niente senza anteprima e backup:** l'anteprima nomina ogni gioco che entra (＋) o esce (−), vengono scritte solo le raccolte cambiate e il backup viene prima confrontato con l'originale. Finché mancano dati dello Store, la scrittura è bloccata. Le tue raccolte non vengono mai toccate.
- **Nelle regole delle raccolte (1.9.0):** il tempo per finire, la parte già giocata, i giorni dall'ultima partita e ProtonDB sono nuove condizioni: “verificato su Steam Deck e sotto le 10 ore” è una sola regola. Tra i nuovi modelli ci sono *Padroneggiati* (100 % degli achievement e più tempo giocato di quanto serva per finirlo) e *Abbandonati* (iniziato, non finito e fermo da mesi). ProtonDB viene interrogato un gioco alla volta e solo per i giochi che soddisfano tutte le altre condizioni. Le risposte restano salvate. Finché manca un voto, la scrittura delle raccolte resta bloccata, così nessun gioco esce per sbaglio. I tempi arrivano da IGDB con la tua chiave gratuita o dai tempi inseriti da te.

## 🧹 Residui di Steam
Rimuove cartelle `shadercache` vuote e chiavi di registro orfane di giochi disinstallati (attivo per impostazione predefinita, `cleanup_steam_leftovers`). Pulsanti *Pulisci residui di Steam* e *Riavvia Steam*.

## 👥 Account Steam (1.5.9)
- **Un clic invece dell'accesso:** *Impostazioni → Account Steam* mostra gli account che Steam ricorda già su questo PC. Il programma ferma ciò che è in corso, chiude Steam, imposta l'altro account e riavvia Steam. Le password non vengono mai lette, chieste o salvate.
- **Ogni account conserva le sue cose:** giochi finiti, cronologia dei Free Packages, impostazioni di tempo di gioco e achievement, esclusioni, chiave Web API e accesso al negozio appartengono a un account e tornano con lui. Scegli tu cosa tenere separato. Se un programma cambia account, l'altro lo segue.
- **Nulla va perso:** le due impostazioni di Steam vengono salvate prima di ogni cambio e ripristinate in caso di errore, un cambio interrotto da un crash viene completato al prossimo avvio, e poi il programma controlla chi ha davvero effettuato l'accesso.
- **Dopo il cambio** di norma non parte nulla; se vuoi, ciò che era in corso prima o ciò che girava per ultimo su quell'account. In *Avanzate*: tempi di attesa, numero di backup, modalità offline, avvio di Steam ridotto a icona, nomi di accesso (`account_*` in `config.json`).
- Aggiungere un account: in Steam scegli “Cambia account” (non “Esci”), accedi una volta e spunta “Ricordami”.

## 🎪 Eventi di Steam (1.6.2)
- **Cosa c'è e cosa manca:** *Impostazioni → Eventi di Steam* mostra i saldi di Steam in corso, quanti dei loro oggetti gratuiti hai già, cosa è stato fatto oggi e le date dei prossimi saldi, dei festival e del Next Fest.
- **Prima solo un promemoria:** di norma il programma ti avvisa soltanto, su questo PC e sul telefono, e ogni messaggio arriva una volta sola. Se lo permetti, scorre ogni giorno il tuo elenco delle scoperte, ma solo finché i saldi danno qualcosa in cambio e con una pausa dopo ogni gioco. Prende anche l'adesivo gratuito del giorno, se c'è.
- **Mai soldi, punti o voti:** non si compra nulla, non si spendono punti e il tuo voto agli Steam Awards resta tuo. I giochi dell'elenco risultano poi già visti. Se Steam cambia qualcosa, il programma lo dice e si ferma invece di indovinare.
- **Molte opzioni** in *Avanzate*: quale elenco, quanti al giorno, pausa, ora, quali messaggi, quanti giorni prima (`event_*` in `config.json`). I due programmi condividono i progressi, nulla viene fatto due volte. Verificato con uno Steam simulato; i passaggi con accesso non sono ancora stati eseguiti su un account reale.
- Il telefono ha bisogno dell'app 1.6.2 e mostra il messaggio nella lingua del programma sul PC. L'assistente funziona nelle finestre di entrambi i programmi, non in modalità server.

## 📸 Screenshot e file del Workshop in un'unica finestra (1.6.3)
- **Tutti gli screenshot di questo PC:** ordinati per gioco, con anteprima, ricerca, filtri e dimensione. I nomi dei giochi vengono dal tuo PC, quindi funziona anche offline.
- **Eliminare con rete di sicurezza:** Steam deve essere chiuso, il programma chiede prima e ogni immagine finisce in un backup ZIP. Un clic riporta tutto, compresa la voce nell'elenco di Steam.
- **Esportare e aggiungere:** salva le immagini come ZIP o cartella con nomi leggibili, oppure metti le tue immagini PNG e JPG nell'elenco screenshot di Steam. Il programma non carica e non pubblica nulla, lo fai tu in Steam.
- **Workshop:** ogni elemento scaricato con nome, dimensione e stato: aggiornato, versione più recente in attesa, mancante, rimosso dal Workshop. I resti di giochi non più installati vanno nel cestino dopo una domanda.
- **Opzioni:** `shots_*` e `workshop_*` in `config.json`. Finora provato solo con cartelle Steam inventate, non con una vera.

### Gli screenshot si copiano da soli nella tua cartella (3.3.8)

- **Premi F12, continua a giocare, ritrovalo:** Steam nasconde gli screenshot in cartelle che hanno solo numeri come nome. Quando smetti di giocare, il programma mette una copia di ogni nuovo screenshot nella tua cartella, con un nome leggibile come “Half-Life 2 2026-12-28 21-04-10.jpg” e una cartella per gioco.
- **Intanto, un backup nel tuo cloud:** scegli una cartella sincronizzata da Proton Drive, OneDrive o un altro servizio e le immagini arrivano anche lì. Il programma da solo non carica nulla.
- **I tuoi originali restano come sono:** la cartella di Steam viene solo letta e nella tua non viene mai eliminato o sostituito nulla. Un'immagine già presente non viene copiata due volte e una copia che butti via non ritorna.
- **Le tue regole:** tutti i giochi, solo alcuni o tutti tranne alcuni; ordinate per gioco, anno o mese; anche le immagini che hai già o solo quelle nuove. Il programma lascia spazio libero sull'unità, 1000 MB se non scegli altro, e si fa sentire solo quando qualcosa va storto.
- **Anche su Android e iPhone:** la pagina “Screenshot” nella libreria mostra quante immagini ha ogni gioco e quante sono copiate. I telefoni che possono controllare il PC possono far copiare quelle nuove. Le miniature sul telefono sono disattivate finché non le permetti sul PC, perché negli screenshot si possono vedere chat o nomi.
- Funziona mentre il programma è in esecuzione ed è disattivato finché non lo attivi, in “Copiare gli screenshot automaticamente” nelle impostazioni o nella finestra “Screenshot e Workshop”. Le immagini dei giochi nascosti restano fuori, a meno che tu non le voglia.

## 🖼️ Le immagini di tutto il negozio di Steam in anticipo (1.7.4)
- **Tutto il negozio sul tuo disco:** un'opzione nelle impostazioni carica le immagini di tutte le pagine del negozio di Steam in un unico file. La ricerca nel negozio e i Free Packages mostrano poi le immagini subito, anche senza internet. Disattivato di fabbrica.
- **Conosci la dimensione prima di iniziare:** il programma carica alcune immagini vere e dice quanto spazio e tempo serve per il resto. Misurato a dicembre 2026 per tutto il negozio: circa 12 GB in dimensione normale, 3 GB piccola, 25 GB grande, diverse ore in background.
- **Scegli tu:** tutto il negozio, solo la tua libreria o solo la tua lista dei desideri; giochi, DLC, demo e altro; dimensione delle immagini, cartella, limite in GB, velocità e orario (`spic_*`). Fa una pausa mentre giochi tu.
- **Fermare e riprendere:** metti in pausa quando vuoi, dopo un riavvio continua da dove si era fermato. I due programmi condividono il file e non caricano mai due volte la stessa immagine. Prima di eliminare viene sempre chiesto.
- **Più memoria per le immagini:** 256 MB invece di 64, fino a 8 GB (`qt_pic_memory_mb`).

## 🗃️ Riepilogo dell’anno (1.9.8)
- **Il fascicolo personale del tuo PC:** il pulsante *Riepilogo dell’anno* nella pagina delle statistiche apre un fascicolo di cinque pagine: Cartellino, Turni, Incarichi, Encomi, Referenze. Ogni pagina può essere salvata come immagine.
- **Solo ciò che è provato:** conta le sessioni registrate e gli orari di sblocco di Steam, non stima nulla e dice da quale giorno ci sono dati. Al primo avvio legge le sessioni più vecchie dal registro del programma. Con più account Steam non lo fa, perché il registro non dice di chi era una sessione.
- **Entrambi i programmi prendono nota:** quale gioco era in esecuzione e quando, e quando è stato riscattato un pacchetto gratuito, ora resta per sempre in un piccolo file all'anno nella cartella dei dati (`play_history_2026.json`). Rimane sul tuo computer.
- **Sei opzioni:** per esempio il numero di giochi nell'elenco, nascondere i nomi dei giochi o frasi sobrie invece della strizzata d'occhio.

**Steam Replay (2.6.8)**

- **Una sesta pagina, «Steam Replay»:** il riepilogo dell’anno mostra anche ciò che ha contato Steam: ore, giochi, achievement, giorni di fila, ore al mese e giochi più giocati, accanto a ciò che ha registrato l’app.
- **Niente stime:** Steam conta dal 1° gennaio al 14 dicembre su tutti i tuoi dispositivi, l’app solo ciò che ha avviato su questo PC. La pagina lo dice. Se Steam non dà numeri, spiega il perché, e un pulsante apre il Replay sulla pagina di Steam.
- **Nota onesta:** la lettura è stata provata con veri Replay pubblici. Un Replay privato richiede il tuo accesso a Steam o la tua chiave Web API; finora è stato provato solo con uno Steam simulato.

## 🏆 Una bacheca con i tuoi achievement più rari (3.4.3)

- **Prima i più rari:** Steam mostra quanto è raro un achievement solo gioco per gioco. «Bacheca dei trofei» mette gli achievement sbloccati di tutta la tua libreria in un elenco, con la quota di giocatori che ha ciascuno.
- **Punti:** più è raro, più ne dà: 1 punto per ciò che hanno tutti, 100 punti all'1 %, 1000 punti allo 0,1 % e sotto. Vedi anche quanti ne hai fino all'1 %, 5 %, 10 %, 25 % e 100 %.
- **Tre elenchi:** gli achievement, i giochi con i loro punti e il loro pezzo più raro, e gli ultimi arrivati. Puoi cercarci dentro e salvarli come tabella CSV.
- **Senza l'aiuto di questo programma, se vuoi:** l'interruttore «Solo giochi senza l'aiuto di questo programma» lascia fuori ogni gioco in cui ha girato la modalità achievement. Quello che resta l'hai guadagnato davvero.
- **Un avviso per un pezzo raro, se vuoi:** scegli da quale percentuale, e se per tutti i giochi o solo per quelli senza aiuto. È spento finché non lo accendi.
- **Anche su Android e iPhone:** la pagina «Bacheca dei trofei» nella libreria mostra gli stessi elenchi e l'interruttore. Il telefono non salva nulla.
- Si apre con il pulsante «Bacheca dei trofei» nella pagina «Statistiche». Serve la tua chiave Web API, e i «dettagli di gioco» devono essere pubblici su Steam. Una libreria grande viene chiesta poco per volta, con pause; poi solo i giochi con nuovi achievement. Puoi lasciare fuori singoli giochi e quelli con migliaia di achievement.

## 📚 Smaltire la pila della vergogna (3.4.4)

- **Che cosa aspetta ancora:** «Pila della vergogna» divide tutta la libreria in questi gruppi: Mai toccato, In corso, Lasciato a metà, Finito, Padroneggiato, Abbandonato, Senza fine.
- **Conta solo ciò che hai giocato davvero:** l'idling viene tolto e gli achievement sbloccati da questo programma non contano. Un gioco al 100 % che nessuno ha mai giocato resta nella pila.
- **Che cosa finire dopo:** i giochi nell'ordine che scegli, ognuno con il tempo che manca. Vedi anche quante ore richiede tutta la pila e quando sparisce al tuo ritmo.
- **La tua parola conta:** puoi impostare a mano lo stato e la durata di un gioco, escludere singoli giochi e salvare gli elenchi come tabella CSV.
- **Messaggi solo se vuoi:** quando hai finito un gioco, e una volta alla settimana o al mese come va la pila. Entrambi sono spenti finché non li attivi.
- **Anche su Android e iPhone:** la pagina «Pila della vergogna» nella libreria mostra gli stessi elenchi. Un telefono che può comandare può anche impostare lo stato di un gioco. Il telefono non ne salva nulla.
- Si apre con il pulsante «Pila della vergogna» nella pagina «Statistiche». A Steam non viene chiesto nulla. Le durate arrivano da IGDB con la tua chiave gratuita, oppure da te; anche senza vedi che cosa non hai mai toccato.

## 📥 I download di Steam a colpo d'occhio (3.4.6)

- **Che cosa scarica, che cosa aspetta e perché:** «Download di Steam» mostra ogni gioco non aggiornato con l'avanzamento, la velocità e il tempo rimasto, e tiene un elenco di ciò che è finito.
- **L'idle non blocca più i tuoi aggiornamenti:** se non lo permetti in Steam, non scarica mentre un gioco è in esecuzione, e per Steam un gioco in idle è in esecuzione. Con «L'idle si fa da parte per i download» tempo di gioco, achievement e carte si fermano finché tutto è scaricato e poi riprendono da soli. È spento finché non lo attivi; il pulsante «Fatti da parte ora» lo fa una volta.
- **Il PC resta sveglio per questo:** non va in sospensione prima che Steam abbia finito. Che cosa succede dopo lo decidi in «Sospensione del PC»; se vuoi, anche i soli download possono spegnerlo.
- **Messaggi solo se vuoi:** per ogni gioco finito o una volta quando c'è tutto, e quando Steam trattiene un download.
- **Anche su Android e iPhone:** la pagina «Download di Steam» nella libreria mostra le stesse cose. Un telefono che può controllare può far spostare l'idle o farlo riprendere. Il telefono non ne salva nulla.
- Si apre con il pulsante «Download di Steam» nella pagina «Statistiche». I file di Steam vengono solo letti, le sue impostazioni mai cambiate, e online non si chiede nulla a Steam. Quanto segue da vicino dipende da quanto spesso Steam scrive quei file.

## 🪦 Vedere quali dei tuoi giochi non si possono più comprare (3.4.7)

- **Che cosa è sparito dal negozio:** «Non più in vendita» elenca i giochi della tua libreria che Steam non vende più, in tre gruppi: Non più venduto, Pagina sparita, Non nel tuo Paese. Restano tuoi e puoi continuare a giocarci.
- **Da quando:** Steam non dice quando un gioco è sparito. Perciò il programma guarda da solo una volta al giorno e annota il giorno. Per ciò che mancava già prima del primo controllo, l'elenco dice «prima» di quel giorno.
- **Nessun falso allarme:** un gioco conta solo se manca ancora a un secondo controllo 12 ore dopo. Se il negozio sostiene che la maggior parte dei tuoi giochi è sparita di colpo, non viene annotato nulla.
- **Messaggi solo se vuoi:** quando un gioco sparisce, o anche quando uno torna. Si può tenere d'occhio anche la lista dei desideri, perché ciò che sparisce da lì non si può più comprare su Steam. Entrambe le cose sono spente finché non le attivi.
- **Anche su Android e iPhone:** la pagina «Non più in vendita» nella libreria mostra lo stesso elenco. Il telefono non ne salva nulla.
- Si apre con il pulsante «Non più in vendita» nella pagina «Statistiche». Serve una domanda a Steam ogni 200 giochi, senza chiave e senza accesso. Demo, versioni di prova e strumenti restano fuori, a meno che tu non voglia vederli. L'elenco si può salvare come tabella CSV.

## 🧩 Vedere quali DLC mancano ai tuoi giochi e quanto costano (3.4.9)

- **Che cosa manca:** “DLC dei tuoi giochi” elenca i DLC dei tuoi giochi che non sono sul tuo account, con il prezzo di oggi, lo sconto e il giorno in cui finisce l'offerta. Puoi passare da un elenco all'altro: Tutti i mancanti, In offerta, Gratis, Nuovi, Giochi.
- **Quanto è completo ogni gioco:** per ogni gioco vedi quanti dei suoi DLC hai e quanto costano insieme quelli che mancano, oggi e senza sconti.
- **Niente supposizioni:** ciò che possiedi è nell'elenco delle licenze di Steam su questo PC. Se manca, la pagina lo dice invece di segnare tutto come mancante.
- **Avvisi solo se vuoi:** quando esce un nuovo DLC per uno dei tuoi giochi o quando uno è in offerta, da uno sconto e fino a un prezzo a tua scelta. Ogni offerta viene segnalata una volta. Disattivato finché non lo attivi.
- **Anche su Android e iPhone:** la pagina “DLC dei tuoi giochi” nella libreria mostra gli stessi elenchi. Il telefono non ne salva nulla.
- Si apre con il pulsante “DLC dei tuoi giochi” nella pagina “Statistiche”. Serve una richiesta a Steam ogni 200 giochi e ogni 200 DLC, senza chiave e senza accesso. Il programma non compra mai nulla: un doppio clic apre solo la pagina del negozio. Gli elenchi si possono salvare come tabella CSV.

## 🚀 Vedere, cambiare e recuperare le opzioni di avvio di tutti i tuoi giochi (3.5.0)

- **Tutto in un elenco:** Steam nasconde le opzioni di avvio come `-novid` nelle proprietà di ogni singolo gioco. «Opzioni di avvio» le mostra per tutta la tua libreria, con una ricerca e come tabella CSV.
- **Si cambia solo a Steam chiuso:** Steam scrive da sé il suo file quando si chiude e annullerebbe ogni modifica. Perciò una modifica aspetta e viene scritta appena Steam è chiuso. Il programma non chiude mai Steam per questo e prima fa una copia del file.
- **Non si perde più nulla:** le opzioni di avvio non sono nello Steam Cloud. Se spariscono da questo PC, per esempio dopo una nuova installazione di Steam, «Recupera quelle perse» le rimette. Il programma annota ogni modifica con il giorno.
- **Molti giochi insieme:** scegli più giochi per aggiungere qualcosa, togliere qualcosa o usare un tuo modello. Ciò che sembra una svista viene segnalato: una virgoletta aperta, una parola doppia, un `%command%` mancante.
- **Su Android e iPhone, solo in lettura:** un'opzione di avvio può avviare qualsiasi programma, quindi nessun telefono può cambiarla. Il PC oscura password e chiavi prima di inviarle.
- La apri con il pulsante «Opzioni di avvio» nella pagina «Statistiche». A Steam non si chiede nulla, tutto avviene in un file di questo PC.

## 👥 Quante persone stanno giocando ai tuoi giochi in questo momento (3.5.2)

- **Uno sguardo in ogni lobby:** «Numero di giocatori» mostra per tutta la tua libreria quante persone hanno aperto ogni gioco in questo momento, con ricerca, filtro e come tabella CSV.
- **Da affollato a deserto:** ogni gioco dice quanto è vivo. I giochi senza anima viva sono segnati, così come quelli in cui il tuo PC è l'intera comunità. Se Steam non conta un gioco, c'è scritto, al posto di uno zero.
- **Che cosa è abituale:** Steam dice solo il numero attuale. Perciò il programma annota il numero migliore di ogni giorno e dopo tre giorni mostra se gioca più o meno gente del solito, insieme al massimo che ha visto.
- **Quando un gioco si risveglia o si addormenta:** se vuoi ricevi un avviso, sul PC, sul telefono o su Discord. Conta solo se un secondo controllo ore dopo dice lo stesso, perché alle quattro del mattino ogni gioco è silenzioso. Spento di fabbrica.
- **Su Android e iPhone:** lo stesso elenco con ricerca e filtro, anche nella demo. I giochi nascosti restano fuori.
- Si apre con il pulsante «Numero di giocatori» nella pagina «Statistiche». Non servono né chiave né accesso. Steam risponde per un solo gioco a domanda, quindi una libreria grande viene interrogata a piccole porzioni durante il giorno; quanto spesso e quanto in fretta lo decidi tu.

## ☁️ Vedere i salvataggi nel tuo Steam Cloud e copiarli sul PC (3.5.3)

- **Uno sguardo nella nuvola:** «Salvataggi nello Steam Cloud» mostra per quali giochi Steam conserva file tuoi, quanti e quanto grandi, anche per i giochi non installati. Con ricerca, filtro e come tabella CSV, e per ogni gioco l'elenco dei suoi file.
- **Copie a casa:** un pulsante mette le copie in una cartella del tuo PC, ogni gioco nella propria. Dopo vengono presi solo i file nuovi o modificati. Se vuoi, il programma lo fa da solo; di fabbrica è spento.
- **Le versioni precedenti restano:** quando un salvataggio cambia, le tue copie precedenti vengono conservate, di fabbrica tre per file. Ciò che sparisce dal cloud resta sul tuo PC.
- **Legge soltanto:** nel cloud non viene modificato, eliminato o caricato nulla. Se l'unità diventa troppo piena, la copia si ferma in tempo e te lo dice.
- **Su Android e iPhone:** lo stesso elenco con ricerca e filtro, anche nella demo, e un pulsante con cui il PC copia un gioco o tutti. Le copie finiscono sempre sul PC, e il telefono non vede nomi di file.
- Si apre con il pulsante «Salvataggi nello Steam Cloud» nella pagina «Statistiche». Usa l'accesso web che hai già impostato per i pacchetti gratuiti. Guardare costa una richiesta a Steam, copiare una in più per ogni gioco con novità.

## 📌 Note, voti e stati tuoi per ogni gioco (3.5.5)

- **Dov'ero rimasto?** «Note sui giochi» conserva una nota per ogni gioco: dove ti sei fermato, che cosa viene dopo e quale porta non aprire mai più. Con ricerca in nomi e testi, filtri, giochi fissati in alto e come tabella CSV.
- **Il tuo voto, il tuo verdetto:** cinque stelle con le mezze, da 1 a 10 o da 1 a 100; puoi cambiare scala in ogni momento senza perdere nulla. Nello stesso punto dici se un gioco è finito, in pausa o abbandonato, e «Pila della vergogna» lo sa subito. Un elenco mostra ciò che hai finito ma mai votato.
- **Un promemoria al momento giusto:** se vuoi, la nota appare quando avvii un gioco e alla fine ti viene chiesto dove ti sei fermato. I giochi in idle non contano. Spento di fabbrica.
- **Privato:** le note restano nella cartella del programma. Steam non le vede mai, non finiscono nel registro e i messaggi al telefono dicono solo che c'è una nota, non che cosa contiene.
- **Su Android e iPhone:** leggere, scrivere, votare e fissare dal divano, anche nella demo. Se nel frattempo la nota è stata cambiata sul PC, nulla viene sovrascritto e vieni avvisato. Il telefono non ne tiene copia, e decidi tu quali telefoni vedono le note.
- Si apre con il pulsante «Note sui giochi» nella pagina «Statistiche» o con «Nota e voto» nel menu di un gioco. Per i promemoria bisogna sapere quale gioco è in esecuzione; dove Steam non lo dice, le note funzionano lo stesso.

## 🛍️ I tuoi giochi di altri negozi, confrontati con Steam (3.5.6)

- **Che cosa ho, e dove?** «Giochi di altri negozi» elenca ciò che possiedi su Epic, GOG e Amazon, letto da Epic Games Launcher, GOG Galaxy, Heroic e Amazon Games. Se in GOG Galaxy hai collegato Xbox, Ubisoft o altri account, ci sono anche i loro giochi. Con ricerca, filtri, le tue ore e come tabella CSV.
- **Non comprare due volte:** l'elenco segnala ciò che hai anche su Steam e ciò che è nella tua lista dei desideri di Steam anche se lo possiedi già altrove.
- **Onesto con i nomi:** il confronto va per nome. Se cambia solo l'edizione, per esempio «Ultimate Edition», c'è scritto «probabilmente», e le remaster restano giochi a sé. Se due giochi hanno lo stesso nome solo per caso, un clic destro chiude il confronto.
- **Un avviso, se vuoi:** quando hai un gioco doppio o quando possiedi già altrove un desiderio. Disattivato di fabbrica.
- **Su Android e iPhone:** lo stesso elenco con ricerca e filtri, anche nella demo. Le cartelle non vengono mai inviate, i giochi nascosti restano fuori e decidi tu quali telefoni lo vedono.
- Si apre con il pulsante «Giochi di altri negozi» nella pagina «Statistiche». Vengono letti solo i file che i launcher tengono su questo PC: nessun accesso, niente internet, e lì non si cambia nulla. Un launcher non installato viene semplicemente saltato.

## 🤝 Programmi che iniziano e finiscono con i tuoi giochi (3.5.8)

- **I tuoi aiutanti vengono con te:** OBS, Discord, un gestore di mod o il tuo script si avviano da soli quando inizi a giocare e si chiudono quando hai finito. Dopo il gioco c'è una breve attesa, così un crash non chiude tutto.
- **Un piano per ogni programma:** per tutti i giochi, tutti tranne alcuni o solo certi; insieme al gioco o dopo (comodo per un backup); con ritardo, opzioni di avvio, una cartella propria e ridotto a icona (Windows).
- **Chiude con educazione:** lasciarlo aperto, chiedergli di chiudersi o forzarlo se serve. Un programma già aperto prima non viene mai chiuso.
- **Conta solo il gioco vero:** i giochi soltanto in idle non avviano nulla.
- **Su Android e iPhone:** vedi quali programmi sono aperti e che cosa è successo per ultimo, anche nella demo, e puoi attivare o disattivare ciascuno. Un telefono non può aggiungere né avviare programmi e non vede mai file o cartelle.
- Si apre con il pulsante «Programmi per i tuoi giochi» nella pagina «Statistiche»; «Avvia con questo gioco» nel menu di un gioco ne assegna uno rapidamente. Un programma che chiede i diritti di amministratore non viene avviato; la cronologia lo indica.

## 🧩 Tenere d'occhio e salvare le mod del Workshop (3.5.9)

- **Vedi che cosa fanno le tue mod:** «Mod del Workshop» elenca ogni mod del Workshop di Steam su questo PC: quale ha un aggiornamento, quale è cambiata dall'ultima partita e quale è sparita dal Workshop. Con ricerca, filtri, dimensione e come tabella CSV.
- **Conserva ciò che andrebbe perso:** quando un autore elimina una mod, prima o poi Steam la toglie anche dal tuo PC. Se vuoi, il programma copia prima le tue mod in una cartella a scelta: tutte, solo quelle di certi giochi o solo quelle appena sparite.
- **La via del ritorno dopo un brutto aggiornamento:** conserva fino a 20 versioni precedenti di ogni mod, per il giorno in cui un aggiornamento rovina il tuo salvataggio.
- **Nessun falso allarme:** una mod sparita viene segnalata solo dopo un secondo controllo, e se Steam sostiene che più mod, cioè tutte quelle che hai, sono sparite in un colpo solo, il programma non ci crede. I messaggi su mod sparite o aggiornamenti sono spenti finché non li attivi.
- **Su Android e iPhone:** lo stesso elenco con ricerca e filtri, anche nella demo. Da lì puoi avviare un nuovo controllo o una copia; i file restano sempre sul PC e le cartelle non vengono mai inviate.
- Si apre con il pulsante «Mod del Workshop» nella pagina «Statistiche». Non servono chiavi né accesso. Il programma copia solo ciò che Steam ha già scaricato e non cambia nulla nelle cartelle di Steam.

## 📔 Un diario di ciò che hai giocato davvero (3.4.1)

- **Senza l'idle:** Steam somma gioco e idle, quindi le sue ore qui dicono poco. Il diario annota ogni gioco in esecuzione che non è stato avviato da questo programma, con inizio e fine.
- **Le tue ore reali, dal primo giorno:** l'elenco «Ore reali della libreria» toglie dalle ore di Steam l'idle che questo programma conosce, per ogni gioco e per tutta la libreria.
- **Quattro elenchi e un grafico:** giochi, giorni, sessioni e ore reali, per oggi, 7 giorni, 30 giorni, un anno o tutto, accanto allo stesso periodo precedente. Puoi cercare negli elenchi e salvarli come tabella CSV.
- **Le tue regole:** non contano le sessioni troppo brevi, né quelle così lunghe che avrai dimenticato di chiudere il gioco; le pause brevi fanno parte della sessione; una notte di gioco può appartenere alla sera prima; singoli giochi restano fuori. Puoi eliminare sessioni o far dimenticare quelle vecchie.
- **Messaggi, se vuoi:** un promemoria per la pausa, un avviso quando raggiungi il tuo limite del giorno e un riepilogo ogni settimana o ogni mese. Sono disattivati finché non li attivi.
- **Anche su Android e iPhone:** la pagina «Diario di gioco» nella libreria mostra gli stessi elenchi. Il telefono non ne conserva nulla e non può eliminare niente.
- Si apre con il pulsante «Diario di gioco» nella pagina «Statistiche»; le opzioni sono in «Diario di gioco» nelle impostazioni. Le sessioni vengono annotate su Windows e Linux mentre il programma è aperto. Su Mac Steam non dice quale gioco è in esecuzione, quindi lì funzionano solo le ore reali. L'idle precedente alle note del programma non è noto e conta come giocato.

## 👥 Confronta con gli amici (3.1.2)
Il tuo tempo di gioco accanto a quello dei tuoi amici di Steam: tutte le ore, le ultime due settimane e ogni gioco in comune. L'app vede solo ciò che Steam mostra a tutti; i profili chiusi compaiono come privati. Ciò che legge resta su questo PC.

- **Tre viste:** «Amici» ordina tutti per ore, con il tuo posto e chi è subito davanti e dietro di te. «Un amico» ti mette accanto a una persona, gioco per gioco. «Gioco per gioco» mostra il tuo posto tra tutti gli amici che possiedono lo stesso gioco.
- **La stessa regola per tutti:** le tue ore vengono chieste nello stesso modo di quelle dei tuoi amici, così nessuno parte in vantaggio. Mentre i giochi sono in esecuzione, le tue ore continuano a crescere nell'elenco.
- **Dove si trova:** il pulsante «Confronta con gli amici» nella pagina *Statistiche*. L'app interroga un amico dopo l'altro, al massimo una volta al giorno, a meno che tu non lo voglia prima. Si possono escludere singole persone e singoli giochi.

## 🏅 Confronta gli obiettivi (3.2.6)
I tuoi obiettivi accanto a quelli dei tuoi amici di Steam: tutti insieme, amico per amico e gioco per gioco, fino al singolo obiettivo. L'app vede solo ciò che Steam mostra a tutti. Ciò che legge resta su questo PC; oltre al PC, solo i tuoi telefoni associati possono mostrarlo.

- **Tre viste:** «Amici» ordina tutti per obiettivi sbloccati, per giochi al 100 % o per completamento medio. «Un amico» ti mette accanto a una persona, gioco per gioco, e può mostrare solo i giochi in cui uno di voi ne ha di più. «Gioco per gioco» mostra il tuo posto in ogni gioco e chi ne ha di più.
- **Fino al singolo obiettivo:** un doppio clic su un gioco mostra ogni obiettivo, cosa bisogna fare, quanto è raro nel mondo e da quando ciascuno ce l'ha. Quelli che ha solo il tuo amico vengono per primi. Il testo degli obiettivi nascosti resta nascosto finché non vuoi vederlo.
- **Leggero per Steam:** una richiesta copre fino a 100 giochi, e in seguito si chiede solo dei giochi con nuovo tempo di gioco, al massimo ogni tre giorni a meno che tu non lo voglia prima. Pausa, numero di amici ed età dei dati sono regolabili.
- **Dove si trova:** il pulsante «Confronta gli obiettivi» nella pagina *Statistiche*. Gli amici e i giochi esclusi dal confronto delle ore mancano anche qui.
- **Anche su Android e iPhone:** «Confronta gli obiettivi» nella pagina delle statistiche dell'app e nella pagina di ogni gioco: la classifica, un amico e ogni achievement di un gioco con la data. Sul PC decidi quali telefoni possono vederlo (`remote_friend_achievements`): come per le ore, tutti, quelli con «Controllo», solo i telefoni amministratore o nessuno. In viaggio è cifrato e il telefono non salva nulla.

## 🎲 Una serata giochi con i tuoi amici di Steam (3.6.7)

- **A cosa possiamo giocare tutti stasera?** Spunta chi partecipa e «Serata giochi» mostra i giochi multigiocatore di tutto il gruppo: chi li ha, quante ore avete insieme, le recensioni e il prezzo. Salva il gruppo e la prossima volta basterà un clic.
- **Non solo quello che hanno tutti:** con Remote Play Together basta una copia per tutti. Nell'elenco ci sono anche i giochi gratuiti e quelli che mancano a uno solo di voi, con nome e prezzo. Il programma non compra mai nulla.
- **Su misura per la serata:** online, in co-op, uno contro l'altro, su un divano o in rete locale; nuovo per tutti o noto a tutti; per ore, recensioni, nome o prezzo. Se ancora non siete d'accordo, decide l'estrazione, e l'elenco va come testo nella vostra chat.
- **Niente supposizioni:** chi nasconde i propri giochi su Steam viene nominato, ma non contato. Al negozio si chiede dei giochi, mai delle persone. Steam non dice quante persone può ospitare un gioco: guarda la pagina del negozio prima che lo installino tutti.
- **Su Android e iPhone:** gli stessi gruppi, filtri ed estrazione, anche nella demo. Sul PC decidi quali telefoni possono vederla (`remote_night`): come per le ore, tutti, quelli con «Controllo», solo i telefoni amministratore o nessuno. I nomi viaggiano cifrati e il telefono non ne salva nulla.
- Si apre con il pulsante «Serata giochi» nella pagina «Statistiche». Usa la tua chiave gratuita della Steam Web API. Le persone e i giochi esclusi dal confronto con gli amici restano fuori anche qui.

## 🔎 Ricerca nello Store (1.4.9)
Scheda principale dopo **📊 Statistiche**: cerca offline in tutto il catalogo Steam in cache (~200.000 app). Filtri per tipo, prezzo, sconto, obiettivi, recensioni, data di uscita, piattaforme, Steam Deck, tag, categorie, sviluppatore ed editore, oppure una riga di ricerca come `trofei>=5000 prezzo<=2`. **Nascondi i giochi in libreria** è attivo per impostazione predefinita. Preset: *5000+ obiettivi*, *giochi più economici per il conteggio giochi* (veri giochi a pagamento, niente free-to-play, ordinati per prezzo), *ben recensiti ed economici* e altri; puoi salvarne di tuoi. Colonne, ordinamento e limite in *Opzioni di visualizzazione*; esportazione CSV. La prima volta il catalogo scarica una sola volta i campi aggiuntivi (circa 25 minuti in background).

**Nella ricerca del negozio (1.9.0):** due nuove colonne, il tempo per finire un gioco e *ProtonDB* (quanto bene gira un gioco su Linux e Steam Deck). Si possono ordinare, filtrare nel modulo e scrivere nella riga di ricerca, per esempio `deck:verified beat<=10` o `proton:gold`. Il pulsante *Carica tempi e ProtonDB* interroga i giochi della ricerca attuale.

- **Pacchetti accanto a Giochi nella ricerca del negozio:** tutti i bundle e i pacchetti di Steam (circa 49.500) con il numero di giochi, quanti sono nuovi per te e il prezzo per gioco nuovo. Con ricerche già pronte come *I più economici per gioco* o *Tutto fino a 1 €*, filtri e ordinamento. Il primo caricamento dura circa dieci minuti, poi l'elenco è subito pronto. (2.1.1)
- **Segnare e raccogliere:** spunta giochi e pacchetti in entrambi gli elenchi, per esempio tutti quelli da 49 centesimi, e *Metti nel carrello* li mette insieme nel tuo carrello di Steam. Prima vedi l'elenco con i prezzi di oggi. Ciò che possiedi, che è già nel carrello o in un pacchetto segnato resta fuori.
- **Il programma non paga mai:** riempie solo il carrello. L'acquisto lo completi tu sulla pagina di Steam.
- **Nota onesta:** il caricamento di pacchetti e prezzi è stato provato con il vero Steam. Riempire il carrello di un account connesso finora è stato provato solo con uno Steam simulato.

- **Catalogo dei pacchetti:** nelle opzioni della cache c'è un nuovo blocco sotto il catalogo di Steam. *Metti in cache l'intero catalogo dei pacchetti* chiede a Steam ogni numero di pacchetto esistente e conserva le risposte in `steam_cache.db`: nome, prezzo, contenuto e sconto di tutto ciò che è nel negozio, più quello che Steam rivela sui pacchetti fuori dal negozio. Di molti di questi Steam dice solo che esistono. (2.1.9)
- **Al tuo ritmo:** lo avvii, lo metti in pausa e lo aggiorni separatamente da tutto il resto. Il primo passaggio dura circa cinque o sei ore; dopo una pausa o un riavvio riprende dallo stesso punto. È spento finché non lo accendi, e scegli tu quanto caricare.
- **Resta aggiornato da solo:** i pacchetti citati dall'elenco delle modifiche di Steam vengono richiesti di nuovo entro pochi minuti. In più ci sono passaggi brevi secondo la regola nella tabella delle cache e uno completo ogni 30 giorni. Aggiornare non cancella mai nulla.
- **Ricerca dei pacchetti inclusa:** finché il catalogo è acceso, la ricerca dei pacchetti usa il suo elenco e non ne carica più uno proprio.

## 🔎 Ricerca in ogni colonna (0.5.9)
Ogni tabella ha un campo di ricerca per colonna: testo, `!parola` (senza), `>20`, `<5`, `5..10`, `a | b` (oppure).

## Notizie su Discord, Telegram e altro (2.6.0)

Tutto è spento finché non lo attivi e usi i tuoi accessi; non c'è alcun servizio comune in mezzo. Discord e Telegram possono leggere ciò che viene inviato lì. Indirizzi e token sono salvati cifrati e non compaiono mai nel registro.

- **Quattro nuovi posti per le notizie:** Discord, Telegram, Home Assistant e qualsiasi tuo webhook (n8n, Node-RED, Slack …). Giochi finiti, arresti, pacchetti gratuiti, eventi Steam, interruzioni di internet e il rapporto del mattino arrivano lì, anche senza telefono.
- **Ognuno usa i propri accessi:** non c'è alcun servizio comune in mezzo e tutto è spento finché non lo attivi. Indirizzi e token sono salvati cifrati e oscurati nel registro.
- **Ogni posto ha le sue regole:** quali messaggi, con o senza nomi dei giochi, silenziosi o no. Ore di silenzio, raccolta e limite giornaliero valgono per tutti. Home Assistant e il tuo indirizzo possono ricevere anche un segno di vita regolare.
- **Prima provare, poi fidarsi:** ogni posto ha un pulsante di prova e dice chiaramente che cosa non va. La chat di Telegram si trova con un clic. Se un servizio si blocca, gli altri e i giochi continuano.

### Discord

1. In Discord: clic destro sul tuo canale → Modifica canale → Integrazioni → Webhook → Nuovo webhook.
2. Copia l'URL del webhook e incollalo qui sopra.
3. Invia una prova, poi attiva.

### Telegram

1. In Telegram scrivi /newbot a @BotFather, scegli un nome e incolla il token qui sopra.
2. Apri il tuo nuovo bot, tocca Avvia e scrivigli qualcosa.
3. Premi «Trova la mia chat», invia una prova, poi attiva.

### Home Assistant

1. In Home Assistant apri il tuo profilo → Sicurezza → crea un token di accesso a lunga durata e incollalo qui sopra. La via «webhook» non richiede token, solo l'ID del trigger webhook.
2. Invia una prova, poi attiva.
Come evento (steam_idle_message) o webhook, le tue automazioni possono reagire a kind, title e text.

### Un tuo indirizzo (webhook)

Per tutto il resto che accetta un webhook, come n8n, Node-RED, Slack, Mattermost o un tuo script. Fuori dalla rete di casa l'indirizzo deve iniziare con https.

## 🌐 Un’estensione del browser mostra sulle pagine di Steam a che punto è un gioco qui (2.7.8)

- **Un riquadro sulla pagina del gioco:** nel negozio, nella community e tra le carte collezionabili vedi ore, obiettivo, achievement e se il gioco è in corso. Un clic lo avvia o lo ferma. Se è nella tua lista gratuita, il riquadro dice anche questo.
- **Piccoli segni sulle immagini:** nella ricerca, negli elenchi e nella pagina iniziale ogni gioco della tua libreria porta le sue ore. ▶ = in corso, ✓ = obiettivo raggiunto.
- **Prezzo e prezzo più basso (3.2.3):** sulla pagina del negozio di un gioco che non hai ancora, il riquadro mostra il prezzo di oggi, il più basso di sempre con la data e la differenza. Al prezzo più basso diventa verde. Serve la tua chiave gratuita di IsThereAnyDeal nelle impostazioni dei prezzi del programma.
- **Senza chiave:** il riquadro mostra il prezzo più basso visto dal programma stesso e da quando lo osserva. Non sostiene che sia il più basso di sempre.
- **Regolabile:** disattivalo nel programma o nell'estensione, mostralo anche per i giochi che possiedi e scegli quanto vicino al prezzo più basso diventa verde.
- **Quanto valgono le cose (3.6.4):** nella ricerca del mercato e nel tuo inventario, una piccola etichetta su ogni oggetto mostra quanto ne ricaveresti dopo le commissioni e quanti ne hai. I valori vengono da ciò che il programma sa già, quindi una pagina piena non costa a Steam nemmeno una richiesta. «≈» indica un valore approssimativo dall'elenco dell'intero mercato.
- **L'oggetto di cui è aperta la pagina:** prezzo, quanto ricevi dopo le commissioni, quanti ne hai, la variazione in 30 giorni e in un anno, l'intervallo dell'ultimo anno e le vendite delle ultime 24 ore.
- **Il tuo inventario:** la pagina dell'inventario mostra quanti oggetti hai e quanto rendono dopo le commissioni.
- **Medaglie:** sulla pagina di una medaglia, un clic recupera il costo delle carte mancanti per il livello successivo e per quello massimo. Il pulsante successivo apre la pagina di acquisto di Steam con quelle carte.
- **Solo guardare:** l'estensione non compra, non vende e non conferma mai nulla, lo fai tu su Steam. Ogni parte si può disattivare, e scegli tu quale importo mostrano le etichette e da quale importo in su compaiono.
- **L’icona nel browser:** mostra quanti giochi sono in corso. Con un clic li vedi, ne fermi uno solo e avvii o fermi il tempo di gioco.
- **Come averla:** Impostazioni → Estensione del browser → «Configura l'estensione» mostra i tre passaggi. Funziona in Chrome, Edge, Brave, Opera, Vivaldi e Firefox. Non è ancora negli store dei browser, quindi la carichi da una cartella; dopo un aggiornamento del programma si rinnova da sola. Firefox la dimentica alla chiusura.
- **Privata:** parla solo con il programma sullo stesso PC, con una chiave propria. Non vede né password né il tuo accesso a Steam e non può sbloccare achievement. Se vuoi, può solo guardare.

## 🔤 Il carattere che vuoi: 60 inclusi, oltre 1.800 altri con un clic (3.6.1)

- **A ogni parte il suo carattere:** in “Aspetto” → “Caratteri” scegli con che cosa si scrivono testo, titoli, elenchi e codice. La finestra cambia subito, e un clic riporta il carattere abituale.
- **Un elenco che ne regge migliaia:** ogni nome è scritto nel proprio carattere, anche prima di caricarlo. Cerca, filtra per tipo, provenienza e scrittura, e prova una tua frase in qualsiasi dimensione.
- **Carica solo quello che ti piace:** 60 famiglie sono incluse. Oltre 1.800 libere di Google Fonts si caricano una alla volta con “Carica”, sempre controllate e con la loro licenza.
- **La tua collezione:** con “Cartelle proprie” mostri al programma le tue cartelle di caratteri. Vengono solo lette, dentro non viene cambiato né copiato nulla.
- **Niente caselle vuote:** quello che un carattere non sa scrivere, come arabo, hindi o giapponese, lo scrive un altro adatto. Per 19 scritture ci sono piccoli caratteri Noto, se il tuo sistema non ne ha.

## 🎲 Il dado dei caratteri: un altro carattere ogni pochi minuti, ore, giorni, settimane o mesi (3.6.6)

- **Una sorpresa programmata:** con “Cambia carattere a caso” in “Caratteri” la finestra estrae un nuovo carattere ogni 20 minuti, ogni 3 giorni o una volta al mese, come vuoi. In partenza è spento.
- **Le tue regole:** scegli quali caratteri partecipano (inclusi, preferiti, quelli su questo PC o tutti), quali tipi, e se cambia tutto, solo i titoli o ogni parte per conto suo. Nessuno torna prima che siano usciti tutti.
- **Sempre una via di ritorno:** “Ripristina il mio carattere” nell'avviso, nel menu dell'area di notifica o Ctrl+Maiusc+F ripristina subito il tuo carattere. Quei pulsanti sono sempre scritti con il carattere abituale, anche se il dado pesca dei geroglifici.
- **Non disturba:** partecipano solo i caratteri che sanno scrivere la tua lingua, da Internet non si scarica nulla, e un cambio aspetta mentre scrivi, scorri o rispondi a una domanda. L'idling non se ne accorge.
- **Prova i caratteri con il tuo testo:** in “Caratteri” il tuo testo di prova può comparire in ogni riga dell'elenco (“Anche nell'elenco”), con esempi pronti per lettere e sosia come 0 e O. Ai migliori dai una stella.
- **Pagine dedicate:** le impostazioni finiscono ora con “Caratteri” e, sotto, “Lingue”. Lì scarichi e rimuovi le lingue direttamente, senza un'altra finestra, e i dialetti avranno un elenco tutto loro.
