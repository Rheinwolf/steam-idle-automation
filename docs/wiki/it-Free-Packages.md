# Free Packages 🎁

Steam regala spesso giochi, DLC e strumenti («licenze gratuite»). Il programma li trova e li aggiunge al tuo account – come un collezionista che gira per il negozio e prende ogni campione omaggio.

## Accesso

Per riscattare serve l'accesso al negozio Steam (cookie `sessionid` + `steamLoginSecure`).

1. Scheda 🎁 → **🌐 Accesso Steam**. Si apre una piccola finestra del browser (Edge/Chrome/Brave).
2. Accedi come al solito (Steam Guard incluso). La finestra si chiude da sola.
3. I cookie sono salvati in `config.json`, cifrati con AES-256-GCM su ogni sistema (dalla 1.3.6; prima Windows li teneva in Gestione credenziali), mai in chiaro. *Ricordami* li rinnova ogni 24 ore in background.
4. **Dalla 1.2.7** l'accesso sopravvive anche ad aggiornamenti e riavvii: se il programma parte senza cookie, li legge in background dal mini-browser (che mantiene il proprio accesso a Steam). Chiudere la finestra conta come *annullato*.
5. **Rinnovato in tempo:** fino a tre ore prima che l'accesso a Steam scada, il programma ne ottiene uno nuovo in background, senza interrompere Free Packages. Per questo, spunta una volta *Ricordami* quando accedi. La piccola finestra del browser ora viene chiusa correttamente, così l'accesso resta davvero salvato. **Aspetta solo Free Packages:** se devi comunque accedere di nuovo, tempo di gioco e achievement continuano. Dopo l'accesso Free Packages riprende dallo stesso pacchetto. Nessun messaggio blocca più tutto il programma. (2.0.0)

## Ricerca e filtri

- Tipi: giochi, demo (disattivate per impostazione predefinita), DLC, software, colonne sonore, mod.
- Solo con obiettivi (attivo), solo con carte, termine di ricerca.
- **Solo omaggi** (`free_only_promos`): solo offerte -100 % a tempo, niente free-to-play.
- **Solo lista desideri**, salta gli ignorati, salta ciò che possiedi.
- Incolla un elenco di SubID da **SteamDB**.

### Filtro fine per Free Packages (1.5.1)

- **Filtra per valutazione, tag e lingua:** Free Packages si può restringere per valutazione minima (quota di recensioni positive, numero minimo di recensioni), tag desiderati e indesiderati e lingue, volendo solo con doppiaggio completo. Per DLC e demo senza recensioni proprie conta la valutazione del gioco base. Nulla viene buttato: allenta il filtro e i titoli tornano subito.
- **I playtest sono un tipo a sé:** disattivato per impostazione predefinita. Il programma entra direttamente nei playtest aperti; per quelli chiusi chiede l'accesso solo se lo permetti. Non contano per il limite di attivazioni di Steam.
- **Il riscatto va in pausa mentre giochi:** se è in esecuzione un gioco non avviato dal programma, il riscatto aspetta e riprende appena lo chiudi, volendo dopo qualche minuto in più. Attivo per impostazione predefinita.
- **Dopo l'aggiornamento:** il catalogo chiede una volta a Steam le lingue di tutti i titoli (circa 25 minuti in background). Tutte le opzioni sono in `config.json` (`free_*`).

### Nuovi pacchetti gratuiti in diretta da Steam (1.8.4)

- **Minuti invece della prossima ricerca:** Steam tiene un elenco pubblico di tutto ciò che cambia nel suo negozio. Ora il programma lo legge ogni cinque minuti e un nuovo pacchetto gratuito passa in testa alla coda in Free Packages, prima delle migliaia già in attesa. Finora compariva solo rifacendo la ricerca su tutto l'elenco.
- **Senza accesso:** l'elenco viene letto in modo anonimo, senza il tuo account, il tuo nome o la tua password. Solo per ottenere i pacchetti serve l'accesso a Steam, come prima.
- **Gratis, ma non ancora uscito:** questi pacchetti vengono ricordati e aggiunti appena escono. Ciò che è successo a programma chiuso viene recuperato al prossimo avvio.
- **Anche il catalogo di Steam resta aggiornato:** lo stesso elenco nomina ogni gioco, DLC e demo appena modificati. Con il catalogo di Steam attivo, il programma li consulta nel negozio e scrive le risposte direttamente nella cache: prezzo, sconto, data di uscita, recensioni, nuovi titoli. Il normale aggiornamento del catalogo resta attivo per ciò che l'elenco di Steam non copre più.
- **Decidi tu:** nove opzioni nel nuovo riquadro *In diretta da Steam* di Free Packages: ogni quanto, che cosa passa in testa, che cosa viene segnalato, se le scoperte vengono prese subito anche quando Free Packages non è in funzione (disattivato di norma) e per quanto tempo tutto viene ricordato.

### Ogni gioco porta con sé i suoi DLC gratuiti (2.4.6)

- **Prima il gioco, subito dopo i DLC:** ogni volta che si aggiunge un gioco, il programma chiede a Steam quali dei suoi DLC sono gratuiti e li mette subito dopo. Il gioco base c’è già, e «serve il gioco base» per loro non succede più.
- **I giochi che hai già:** vengono controllati in background, e di nuovo dopo 14 giorni. Ciò che si trova sta nell’elenco con il numero di obiettivi. Ciò che costa denaro viene scartato.
- **Gratuito, ma solo tramite Steam:** alcuni DLC gratuiti non hanno un pacchetto sul web e solo Steam può aggiungerli. Restano tra i saltati, un clic destro li apre in Steam e, se vuoi, il programma lo fa da solo.
- **Decidi tu:** nove opzioni nel nuovo riquadro *DLC gratuiti dei tuoi giochi*: quali giochi, cosa va davanti, cosa si aggiunge senza avviare, avvisi e ogni quanto ricontrollare.

### «19 non ancora caricati» anche se c'era tutto (2.4.7)

- **Conteggio corretto:** I pacchetti del flusso in diretta e i DLC gratuiti erano nell'elenco, ma non nel numero dei *caricati*. La pagina chiedeva quindi pacchetti che nessun clic poteva caricare. Ora conta tutto ciò che è nell'elenco, e manca qualcosa solo finché la ricerca non è davvero finita.
- ***Carica TUTTO* risponde:** Mentre si aggiungevano pacchetti o il programma aspettava Steam, un clic non mostrava nulla. Ora un breve messaggio indica il risultato.

### La finestra restava ferma anche se lavorava solo lo sfondo (2.5.3)

- **Free Packages:** La pagina rileggeva di continuo il lungo elenco di pacchetti di Steam nella finestra stessa. Ora avviene in background e solo quando Steam ha modificato l'elenco.
- **Inventario e statistiche:** I prezzi al netto delle commissioni vengono calcolati una volta per prezzo invece che una volta per riga. Le statistiche vengono contate accanto alla finestra.
- **Nessun gioco perso durante un aggiornamento:** Se Windows o un programma di pulizia aveva svuotato la cartella temporanea, singoli giochi non potevano passare alla nuova versione. Ora la cartella viene semplicemente ricreata.
- **Il registro indica il colpevole:** Se la finestra non risponde per più di 1,5 secondi, il registro annota anche quale altra parte del programma era occupata.

## Controlli prima del riscatto (0.6.2)

Il programma chiede a Steam cosa possiedi già, cosa c'è in lista desideri e ignorati, e salta i pacchetti che Steam rifiuterebbe comunque (DLC senza gioco base, senza pagina del negozio). Risparmia tempo e attivazioni.

**DLC, colonne sonore e mod (0.9.2):** il gioco base arriva dai dati dello store di Steam o, per le mod della community, dalla pagina dello store. Steam rifiuta un pacchetto del genere senza il gioco base con un HTTP 500 vuoto; il programma controlla allora lo store, salta il pacchetto definitivamente (*needs the base game …*) e non lo considera un segnale di cooldown.

**Dal catalogo** (1.2.0): con *Metti in cache l'intero catalogo Steam* il gioco base e il controllo a pagamento/gratis arrivano prima dal catalogo, e le app gratuite del catalogo che non possiedi ancora (0 € con pacchetto, free to play) vengono aggiunte alla lista.

**Free Packages: giochi base gratuiti, giochi a pagamento, pulsante Riprova (0.9.3):**

- **Prima il gioco base gratuito:** se un DLC richiede un gioco base a sua volta gratuito (free-to-play o regalo al -100 %), il programma aggiunge prima il gioco base e poi il DLC, invece di saltare il DLC per sempre. Alcuni free-to-play (es. *Simutrans*) si aggiungono solo dal client Steam – il DLC lo segnala e clic destro › *Aggiungi gioco base in Steam (client)* apre la finestra di installazione di Steam (chiudila, il gioco resta in libreria).
- **Gli elementi saltati tornano da soli:** i DLC in attesa di un gioco base tornano in *Aperti* appena possiedi il gioco base.
- **Niente più tentativi su giochi a pagamento:** la ricerca «gratis» di Steam elenca anche giochi in weekend gratuito o prova (es. *Battlefield 6* a 17,49 €). Ora vengono saltati come *A pagamento* prima ancora di cercare una licenza.
- **Pulsante Riprova sistemato:** *Riprova saltati ▾* apre un menu: tutti i pacchetti saltati (tranne quelli già posseduti e saltati a mano) o un tipo di motivo, ciascuno con il numero. Prima riprendeva solo i «rifiutati» e sembrava non fare nulla. Gli «a pagamento» vengono ricontrollati dopo una settimana.

**Riprova obiettivi protetti, vero ricaricamento dei Free Packages, evidenziazione (0.9.4):**

- **🔄 Ricarica riparte davvero da zero:** una piccola finestra chiede cosa cancellare: cache di ricerca (elenco, totale, numero di obiettivi), cache dei dettagli app (prezzi, giochi base), saltati automatici (a pagamento, gioco base mancante, nessun pacchetto gratis …) e, se vuoi, i tuoi saltati manuali. La scelta viene ricordata. I titoli già aggiunti restano sempre. I contatori ripartono da 0 e crescono di nuovo mentre si scorre tutto lo Store. *⚡ Carica TUTTO* invece tiene tutto e continua solo da dove si era fermata l'ultima ricerca.
- **L'evidenziazione sparisce:** un clic fuori da un elenco (sopra, su un pulsante, in un altro elenco) o su una parte vuota dell'elenco ora toglie la riga evidenziata. Scegliere una voce dal menu del tasto destro la mantiene.

**Contatori durante la ricerca, finestre sul monitor giusto (0.9.7):**

- **Contatori durante la ricerca:** *Caricati / Totale* mostra il totale di Steam con una *~* finché non sono caricate tutte le pagine (Steam lo stima soltanto), e *aperti* conta solo i titoli già caricati – lo stesso numero della scheda *Aperti*, ad es. *10.530 aperti · ~13.104 non ancora caricati*. Prima i titoli non ancora caricati contavano come aperti (23.634 invece di 10.530). La riga di avanzamento dice *Caricati: 11.600 / ~24.704*.
- **Le finestre si aprono sul monitor giusto:** le finestre aggiuntive (finestra Ricarica, cronologia, pulizia licenze …) e i messaggi si aprono centrati sopra la finestra del programma, sullo stesso monitor. Prima Windows li metteva in alto a sinistra sul monitor principale – con il programma a schermo intero su un secondo monitor sembrava un crash.

**Un motivo chiaro invece di «nessun SubID gratuito» (0.9.8):**

- **Motivi chiari invece di «nessun SubID gratuito»:** quando una pagina dello store non offre nulla da aggiungere, l'elenco ora dice perché: *a pagamento (17,49€, -75%)* per giochi solo scontati o con weekend gratuito, *Accesso anticipato senza opzione d'acquisto – non più venduto ai nuovi giocatori*, *ritirato dalla vendita*, *non ancora uscito (in arrivo)*, *free-to-play solo tramite il client Steam* o *nessuna opzione d'acquisto nella pagina – rimosso o non venduto nella tua regione*. I titoli a pagamento finiscono nel gruppo *a pagamento* e vengono ricontrollati dopo una settimana.
- Le voci saltate in precedenza mantengono il vecchio testo finché non usi *Riprova i saltati*.

**Accesso anticipato, playtest chiusi, Steam decide il limite (1.0.0):**

- **L'accesso anticipato viene riconosciuto:** la 0.9.8 scriveva ancora «nessun SubID gratuito» per Idle Medieval Tavern. Il motivo: ogni pagina dello store di Steam contiene una regola di stile che nomina il riquadro d'acquisto, anche quando la pagina non ne ha, e il controllo la scambiava per uno. Ora conta solo un vero riquadro d'acquisto, quindi l'elenco dice *Accesso anticipato senza opzione d'acquisto – non più venduto ai nuovi giocatori*. Quando `/api/appdetails` non sa nulla di un'app (giochi ritirati), viene letta anche la pagina dello store invece di «nessuna pagina dello store per il tuo account».
- **Playtest chiusi:** Gridiron, NightSpawn e pagine simili offrono solo *Richiedi accesso* – l'elenco ora dice *playtest chiuso – solo tramite «Richiedi accesso» nella pagina dello store*.
- **Il limite lo decide Steam, non il nostro contatore:** il contatore interno (circa 30 ogni 90 minuti) stima soltanto il limite di Steam; le aggiunte manuali e l'altra app possono farlo correre avanti (mostrava 32/30 mentre l'aggiunta manuale funzionava ancora). Quando dice «pieno», il pacchetto successivo viene provato comunque: se Steam lo accetta, da lì decide Steam finché non segnala lui stesso il limite – solo allora inizia il cooldown.

**Ordine di aggiunta = ordine della lista (1.0.3):**

- **Prima la parte visibile in alto:** con *ricerca Store: più recenti* e la lista ordinata per obiettivi, l’app prendeva i titoli più nuovi (spesso senza numero di obiettivi noto, quindi molto in basso) mentre la cima della lista restava ferma. Ora prende i pacchetti esattamente nell’ordine mostrato: il primo titolo viene controllato, aggiunto ed esce da *Aperti*, poi sale il successivo.

**Pagina di accesso pur essendo connessi = limite di attivazioni (1.0.5):**

- **Basta falsi «sessione scaduta»:** dopo circa 30 pacchetti in pochi minuti Steam rispondeva ai successivi mandandoli alla sua pagina di accesso, anche se l’accesso era valido (il controllo diceva *connesso* ogni volta). L’app lo prendeva per una sessione scaduta, la rinnovava di continuo e alla fine chiedeva nuovi cookie. Ora controlla l’accesso: connesso ma mandato alla pagina di accesso = limite di attivazioni di Steam, parte la normale attesa e la sessione resta com’è.

## Il limite di Steam

Steam consente circa **30 attivazioni ogni 90 minuti** (finestra mobile). Il programma le conta da sé (`free_window_limit` / `free_window_minutes`, regolabili) e attende durante la pausa (91 minuti predefiniti) invece di bombardare Steam.

## Errori spiegati

Ogni risposta di Steam (tutti gli 84 codici di risultato d'acquisto) è mostrata in parole semplici, raggruppata (limite, già posseduto, blocco regionale, …). **HTTP 403 con accesso valido** = pacchetto bloccato, viene saltato. Se un pacchetto viene rifiutato, decidono altri a caso (`free_random_checks`, di base 2): se uno passa, quello rifiutato viene saltato, altrimenti il programma fa una pausa. Clic destro › *Salta* / *Riprova* a mano.

**Nessuna connessione (0.8.9):** se Steam non è raggiungibile, non conta come rifiuto. Il programma mostra *Nessuna connessione*, attende il ritorno della rete e poi riprova lo stesso pacchetto. Un'interruzione non provoca quindi mai una pausa né un salto automatico.

## Solo aggiunta di pacchetti (dalla 1.0.5)

*Avvia* aggiunge solo pacchetti. Con il ciclo continuo (`pipeline_loop`) attivo, i pacchetti successivi vengono presi automaticamente dopo l’attesa. Obiettivi e Tempo di gioco si avviano separatamente nelle loro schede; la vecchia catena automatica (ricarica libreria → obiettivi → tempo di gioco) è stata rimossa nella 1.0.5.

## Sentinella (0.6.9)

Controlla ogni N ore se ci sono nuovi omaggi (`free_watch_hours`, 0 = disattivata) e li riscatta (o li segnala soltanto).

## Pulire le licenze gratuite (0.7.0)

Elenca le licenze gratuite del tuo account con tipo (gioco, demo, DLC, software) e obiettivi. Rimuovi quelle che non vuoi (es. tutte le demo). **I giochi con obiettivi sono protetti** per impostazione predefinita.

**Perché Free Packages mostrava all'improvviso ~29.000 voci invece di ~24.700?** Fino alla 1.4.4 il catalogo completo di Steam aggiungeva circa 4.600 giochi annunciati ma non usciti (*Prossimamente*) che Steam definisce gratuiti. Nessuna demo. Dalla 1.4.5 restano nella cache e compaiono solo all'uscita.

## Giochi gratis di altri negozi (2.6.4)

Guarda cosa regalano Epic, GOG e Prime Gaming e te lo dice. Non serve accedere a questi negozi e nulla viene riscattato al posto tuo: il pulsante apre la pagina del negozio, il resto tocca a te. Prime richiede un abbonamento Amazon Prime a pagamento, e Amazon non indica una data di fine.

- **Un elenco per tre negozi:** *Pacchetti gratuiti → Epic, GOG, Prime* mostra cosa regalano ora Epic, GOG e Prime Gaming, fino a quando, e cosa è stato annunciato. Un clic apre la pagina del negozio.
- **Avvisa in tempo:** i nuovi giochi gratis vengono segnalati sul PC, sul telefono e, se vuoi, su Discord e simili. In «Avanzate» puoi aggiungere un promemoria prima della fine e i giochi annunciati. Ciò che spunti non viene più nominato.
- **Nessun accesso, nessun riscatto:** l'app legge solo pagine pubbliche. Prendere il gioco tocca a te; è l'amico che urla «pizza gratis!», ma non te la porta a casa.
- **Sincera su Prime:** Amazon indica solo il giorno di inizio, mai la fine, perciò l'elenco dice «fine non indicata». I giochi Prime richiedono un abbonamento Amazon Prime a pagamento.
