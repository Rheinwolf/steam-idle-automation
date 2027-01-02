# Registro delle modifiche – Steam Idle Automation (App desktop)

> 🌍 [English](../../CHANGELOG-Python.md) · Italiano

Una versione assente qui non contiene modifiche a questo programma.

## [4.1.4] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Novità – Le demo restano fuori e hanno una casella tutta loro
- **App, strumenti e demo separati:** ora ognuno ha la propria casella, ovunque prima si sceglievano insieme. Le demo sono disattivate di serie, e una piccola nota appare quando qualcosa le attiva.
- **Un controllo vero:** sono i dati di Steam a dire che cosa è una demo, non il nome. Finché le demo sono disattivate, nessuna riceve tempo di gioco, in qualunque modo venga avviata. Anche i titoli che Steam non classifica aspettano, e vedi quanti sono.
- **Pacchetti gratuiti:** prima di essere aggiunto, ogni pacchetto viene controllato per capire se è una demo.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Corretto – Il programma non si blocca più
- **Niente più blocchi:** dalla v4.0.0 il nodo vivo e il caricamento delle immagini dei giochi potevano aspettarsi a vicenda all’infinito. La finestra si bloccava, il processore lavorava quasi al 100 % e l’app per telefono considerava il PC offline. Ora nessuno dei due aspetta l’altro.
- **Hai disattivato il nodo per questo?** Puoi riattivarlo.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Novità – Compra le carte mancanti: completare i set iniziati e vedere quanto valgono per il livello di Steam
- **Prima si finisce ciò che è iniziato:** ora la lista mostra solo ciò che manca alla prossima medaglia di ogni set, così 22 carte per set diventano una manciata. Il conto fino al livello di medaglia scelto è a un tocco di distanza.
- **Ordina come vuoi:** meno carte mancanti, più economici, più giocati o per nome, ora anche sul telefono.
- **Che cosa porta:** la pagina dice quante medaglie, e circa quanto denaro, servono per il prossimo livello di Steam e quanti XP danno insieme tutti i set aperti. I set completi e le carte che possono ancora arrivare gratis sono contati a parte.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Novità – Nodo vivo nella panoramica
- **Uno sguardo dice che cosa è in corso:** ogni gioco attivo è un punto di luce che viaggia lungo i fili d’acciaio, arancione per le ore e blu per gli obiettivi. Un punto verde è in viaggio mentre si aggiungono pacchetti gratuiti. Finché qualcosa è in corso, il nodo stesso ondeggia nello spazio; altrimenti resta fermo, acciaio freddo, e non usa potenza di calcolo.
- **Le novità come luce:** ogni nuovo obiettivo manda un anello di luce blu attraverso tutto il nodo, ogni nuovo pacchetto gratuito uno verde.
- **Scegli tu:** nelle impostazioni, sotto “Design”, il nodo può muoversi, stare fermo o essere disattivato. In una finestra piccola passa nel riquadro “In corso ora”, così l’elenco non perde nessuna riga.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Corretto – Compra le carte mancanti: il PC legge i prezzi di tutti i set
- **Tutti, non solo i primi dieci:** ora il PC legge poco a poco i prezzi di tutti i set adatti, che il telefono sia aperto o no. Interroga Steam abbastanza lentamente, quindi una lista lunga richiede alcune ore. Dopo un riavvio riprende da dove si era fermato.
- **Un vecchio prezzo resta visibile, con la data:** prima spariva dopo sei ore e tornava «prezzo sconosciuto». Il carrello continua a non essere mai riempito con prezzi vecchi: prima il PC chiede di nuovo a Steam.
- **Vedi a che punto è:** PC e telefono mostrano per esempio «120 di 507» e dicono perché un prezzo manca ancora.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Corretto – La finestra resta a portata quando i monitor si spengono e si accendono
- **Di nuovo al suo posto:** quando i monitor si spengono o si accendono, Windows sbalza la finestra di qua e di là. Circa tre secondi dopo che tutto si è calmato, il programma la rimette dov’era, sullo stesso monitor.
- **La barra del titolo resta sullo schermo:** alcune pagine rendevano la finestra più alta del monitor, e cresceva verso l’alto finché nessuno poteva più raggiungere la barra del titolo. Ora nessuna pagina può farlo.
- **F11 tenuto premuto conta una volta:** prima passava fino a 31 volte al secondo tra schermo intero e finestra, e la barra delle applicazioni sfarfallava insieme.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Novità – Dodici piccole cose della vecchia finestra sono tornate
- **Prima chiede:** «Cancella profilo di accesso» ora chiede conferma. E se elimini il catalogo Steam, la domanda avvisa che ricaricarlo richiede circa mezz’ora.
- **Non tace più:** se le impostazioni non si possono salvare, un avviso resta finché non funziona, e il programma riprova ogni minuto. Il log ora dice quando un’esecuzione va in standby e perché un avvio aspetta ancora i prezzi o i tempi per finire.
- **Pacchetti gratuiti:** disattiva «Usa la ricerca dello Steam Store» sotto «Tipi» e viene elaborato solo il tuo elenco SteamDB incollato. Sotto l’elenco vedi quali righe sono sullo schermo.
- **Spiegazioni e un tasto:** tornano i suggerimenti sui pulsanti di avvio, per i backup, nella ricerca dello Store e sopra l’icona nell’area di notifica. Il tasto Canc toglie un gioco da una lista, e il log annota di nuovo più modifiche.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Novità – Scegli tu quanti pacchetti a caso vengono provati dopo un rifiuto
- **Pacchetti a caso da provare dopo un rifiuto:** dopo un rifiuto decidono 1, 2, 3, 5 o 10 pacchetti a caso, oppure quanti ne servono finché uno funziona. Il valore iniziale è 2. Si trova nelle impostazioni dei pacchetti gratuiti.
- **Un’impostazione invece di tre:** “Finché uno funziona” continua a provare anche durante la pausa, a intervalli sempre più lunghi, da 1 a 10 minuti, e sempre con un altro pacchetto. Sostituisce la vecchia prova durante l’attesa, il suo intervallo e il salto automatico dopo errori.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Corretto – Un pacchetto rifiutato non blocca più tutti gli altri pacchetti gratuiti
- **La fila si muove di nuovo:** se Steam rifiutava un pacchetto, il programma chiedeva il motivo una seconda volta, finiva su una pagina di accesso e la scambiava per il limite di attivazioni di Steam. Ora conta la prima risposta di Steam. Dopo un rifiuto decidono due pacchetti a caso: se uno passa, viene scartato solo quello rifiutato, altrimenti il programma fa una pausa. Ogni controllo ne estrae altri.
- **Tornano le parole di Steam:** il pacchetto mostra ciò che Steam ha detto davvero. Se manca il prodotto base, il pacchetto finisce subito tra quelli saltati, senza pausa.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Corretto – Lo schermo intero ha un’uscita visibile, e un secondo avvio non apre un secondo programma
- **Una porta con la maniglia:** dopo F11 il pulsante di ingrandimento passava solo da schermo intero a ingrandita. Ora la barra del titolo mostra «Esci da schermo intero». Anche Esc, un doppio clic, il pulsante di ingrandimento e trascinare la barra del titolo portano fuori, alla dimensione di prima.
- **Uno basta:** se il programma è già aperto, un altro avvio porta la sua finestra in primo piano invece di aprire un secondo programma che avvia di nuovo gli stessi giochi. Se si sta chiudendo, quello nuovo aspetta. Il log ora dice chi l’ha avviato e come cambia la finestra.
- **Non si restringe più:** una finestra chiusa ingrandita perdeva circa 16 pixel a ogni avvio. Ora mantiene la sua dimensione.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Modificato – Ogni elenco riempie la finestra, qualunque sia la sua dimensione
- **Basta spazio morto:** ogni grande elenco arriva ora fino al bordo inferiore, in Tempo di gioco, Achievement, Free Packages e in tutte le altre pagine, con qualsiasi dimensione della finestra. Finora la pagina più piena dettava l’altezza alle altre, e sotto restava terra incolta.
- **Lo zoom resta dentro:** più grande o più piccolo cambia solo righe, testo e immagini. La cornice dell’elenco non si muove. Le righe continuano a non essere mai tagliate.
- **Tre opzioni in meno:** stessa altezza, quali elenchi la condividono e il numero fisso di righe non ci sono più. I vecchi valori nelle tue impostazioni non fanno più nulla.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Corretto – Gli aggiornamenti silenziosi mantengono il collegamento sul desktop, un Setup fallito lo dice
- **Il tuo desktop resta com'è:** quando il Setup di Windows viene eseguito senza finestra, ad esempio da uno script o da un gestore di pacchetti, un aggiornamento non elimina più il collegamento sul desktop. Neanche quello che hai eliminato tu ritorna. Gli aggiornamenti dall'interno del programma non hanno mai avuto questo errore.
- **Un fallimento si chiama fallimento:** se l'installazione non riesce, il Setup di Windows senza finestra ora termina con un codice di errore invece di segnalare un successo. La finestra del Setup su Linux fa lo stesso.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Novità – Il dado dei caratteri: un altro carattere ogni pochi minuti, ore, giorni, settimane o mesi
- **Una sorpresa programmata:** con “Cambia carattere a caso” in “Caratteri” la finestra estrae un nuovo carattere ogni 20 minuti, ogni 3 giorni o una volta al mese, come vuoi. In partenza è spento.
- **Le tue regole:** scegli quali caratteri partecipano (inclusi, preferiti, quelli su questo PC o tutti), quali tipi, e se cambia tutto, solo i titoli o ogni parte per conto suo. Nessuno torna prima che siano usciti tutti.
- **Sempre una via di ritorno:** “Ripristina il mio carattere” nell'avviso, nel menu dell'area di notifica o Ctrl+Maiusc+F ripristina subito il tuo carattere. Quei pulsanti sono sempre scritti con il carattere abituale, anche se il dado pesca dei geroglifici.
- **Non disturba:** partecipano solo i caratteri che sanno scrivere la tua lingua, da Internet non si scarica nulla, e un cambio aspetta mentre scrivi, scorri o rispondi a una domanda. L'idling non se ne accorge.
- **Prova i caratteri con il tuo testo:** in “Caratteri” il tuo testo di prova può comparire in ogni riga dell'elenco (“Anche nell'elenco”), con esempi pronti per lettere e sosia come 0 e O. Ai migliori dai una stella.
- **Pagine dedicate:** le impostazioni finiscono ora con “Caratteri” e, sotto, “Lingue”. Lì scarichi e rimuovi le lingue direttamente, senza un'altra finestra, e i dialetti avranno un elenco tutto loro.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Novità – Lingue e caratteri dipendono solo dalle loro cartelle
- **Lo metti dentro e c'è:** metti un file di lingua in `languages` o un carattere in `fonts` e potrai sceglierlo dal prossimo avvio. Se lo cancelli, sparisce. Non serve cambiare altro.
- **Se manca qualcosa non è un dramma:** ciò che è rovinato o assente viene saltato senza una parola, lo annota solo il registro. Se manca la lingua scelta, il programma parla inglese, altrimenti una che trova; se manca il carattere, usa quello standard. Parte perfino con le due cartelle vuote.
- **Ogni file parla per sé:** un file di lingua dice il suo nome, la direzione di scrittura e come scrive i numeri. L'elenco centrale non c'è più, quindi un file non può far inciampare gli altri.
- **I tuoi file restano:** Setup, aggiornamenti e download non li toccano. Se hai modificato un file di lingua del programma, la tua versione viene conservata nella cartella dei dati prima che un aggiornamento la sostituisca.
- **Dritto alla cartella:** “Gestisci lingue” ha il nuovo pulsante “Apri cartella”. Le lingue ora sono in ordine alfabetico, con l'inglese per primo.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Aggiunto – Estensione del browser: valori di mercato sulle pagine di Steam
- **Quanto valgono le cose:** nella ricerca del mercato e nel tuo inventario, una piccola etichetta su ogni oggetto mostra quanto ne ricaveresti dopo le commissioni e quanti ne hai. I valori vengono da ciò che il programma sa già, quindi una pagina piena non costa a Steam nemmeno una richiesta. «≈» indica un valore approssimativo dall'elenco dell'intero mercato.
- **L'oggetto di cui è aperta la pagina:** prezzo, quanto ricevi dopo le commissioni, quanti ne hai, la variazione in 30 giorni e in un anno, l'intervallo dell'ultimo anno e le vendite delle ultime 24 ore.
- **Il tuo inventario:** la pagina dell'inventario mostra quanti oggetti hai e quanto rendono dopo le commissioni.
- **Medaglie:** sulla pagina di una medaglia, un clic recupera il costo delle carte mancanti per il livello successivo e per quello massimo. Il pulsante successivo apre la pagina di acquisto di Steam con quelle carte.
- **Solo guardare:** l'estensione non compra, non vende e non conferma mai nulla, lo fai tu su Steam. Ogni parte si può disattivare, e scegli tu quale importo mostrano le etichette e da quale importo in su compaiono.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Corretto – Le lingue restano, le mod scollegate non sono perse, i programmi partono sempre
- **Un file di lingua rovinato si fa da parte:** il programma prende il successivo che funziona invece di mostrare dei vuoti. Un download fallito non blocca più gli altri, un errore viene segnalato una volta e non di continuo, e togliere la lingua visualizzata non fa più chiudere la finestra.
- **“Programmi per i tuoi giochi” non si blocca:** un programma che non vuole partire non ferma più gli altri, e uno che si sta chiudendo riparte per il gioco successivo. Una cronologia svuotata resta vuota. Su Linux partono anche i collegamenti e gli script semplici.
- **Scollegato non vuol dire sparito:** “Mod del Workshop” non segnala più le tue mod come sparite solo perché manca un'unità. Una mod che non ci sta o non si può leggere non interrompe più la copia delle altre.
- **“Caratteri” non dimentica nulla:** i caratteri con un apostrofo nel nome funzionano, un carattere su un'unità scollegata resta scelto, e un disco pieno non ti costa più l'elenco dei caratteri caricati.
- **Occupato vuol dire solo occupato:** se “Pila della vergogna”, “Diario di gioco”, “Download di Steam” o la cronologia di gioco non riescono a leggere il loro file per un attimo, non mettono più al suo posto una copia più vecchia. Su Windows la finestra aspetta meno spesso mentre si salva qualcosa.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Novità – Il carattere che vuoi: 60 inclusi, oltre 1.800 altri con un clic
- **A ogni parte il suo carattere:** in “Aspetto” → “Caratteri” scegli con che cosa si scrivono testo, titoli, elenchi e codice. La finestra cambia subito, e un clic riporta il carattere abituale.
- **Un elenco che ne regge migliaia:** ogni nome è scritto nel proprio carattere, anche prima di caricarlo. Cerca, filtra per tipo, provenienza e scrittura, e prova una tua frase in qualsiasi dimensione.
- **Carica solo quello che ti piace:** 60 famiglie sono incluse. Oltre 1.800 libere di Google Fonts si caricano una alla volta con “Carica”, sempre controllate e con la loro licenza.
- **La tua collezione:** con “Cartelle proprie” mostri al programma le tue cartelle di caratteri. Vengono solo lette, dentro non viene cambiato né copiato nulla.
- **Niente caselle vuote:** quello che un carattere non sa scrivere, come arabo, hindi o giapponese, lo scrive un altro adatto. Per 19 scritture ci sono piccoli caratteri Noto, se il tuo sistema non ne ha.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Corretto – Le note non vengono mai sovrascritte e nessun launcher perde i suoi giochi
- **Nessuno sovrascrive la tua nota:** prima di salvare, “Note sui giochi” guarda che cosa c'è nel file in quel momento. Se nel frattempo un altro PC o il telefono ha cambiato la nota, il programma te lo dice e il tuo testo resta nella finestra.
- **Chiuso vuol dire salvato:** la finestra di una nota si chiude solo quando la nota è davvero al sicuro. Un file occupato per un attimo o un altro account Steam non ti costano più il testo, che non finisce mai nell'account sbagliato.
- **I promemoria contano giusto:** la sospensione e un orologio cambiato non falsano più il tempo di gioco, e una nota riscritta viene mostrata di nuovo.
- **Un file rovinato non ferma nessuno:** se un file di un launcher non è leggibile, “Giochi di altri negozi” mostra comunque tutto quello che c'è negli altri e conserva il resto dell'ultima volta. Finora potevano mancare tutti i giochi di quel launcher.
- **Solo il nuovo è nuovo:** un launcher letto per la prima volta, un altro modo di confrontare o un secondo PC con la stessa cartella non portano più messaggi su giochi che hai da anni.
- **Nascosto resta nascosto:** un gioco nascosto non compare più in “Giochi di altri negozi” quando viene solo dalla libreria di famiglia o la tua libreria si sta ancora caricando. Le ore hanno un decimale: mezz'ora non è più “0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Corretto – Lo Steam Cloud viene copiato davvero e il numero di giocatori sa cos'è normale
- **Le copie arrivano davvero da sole:** chi apriva «Salvataggi nello Steam Cloud» ogni pochi giorni rimandava sempre la copia automatica. E dopo un errore, uno stop o la chiusura del programma ora riprende dopo qualche ora o al prossimo avvio, non giorni dopo.
- **Una pagina guasta non ferma nessuno:** se Steam non riesce a mostrare i file di un gioco, tutti gli altri vengono copiati lo stesso. E se Steam rifà la sua pagina, il programma non sostiene più che la copia sia completa.
- **Due account, due cartelle:** se due account su un PC hanno lo stesso gioco, ognuno riceve la propria cartella. Finora uno poteva spingere i salvataggi dell'altro fuori dalle versioni precedenti.
- **Nomi strani, cartelle profonde:** i file con accenti o spazi nell'indirizzo arrivano, e così i percorsi molto lunghi su Windows.
- **Nessuna attesa infinita:** un'unità di rete che non risponde mai non tiene più acceso il PC. E un gioco aperto mentre Steam viene ancora interrogato ora mostra i suoi file invece di un elenco vuoto.
- **«Numero di giocatori» impara anche guardando di rado:** con un controllo ogni cinque giorni o meno, il valore normale non era mai noto. I giochi senza risposta non bloccano più gli altri, e un gioco che si risveglia da zero sta in cima.
- **Spento vuol dire spento:** se disattivi «Numero di giocatori» durante un controllo, finisce subito. Le librerie grandi non fermano più la finestra durante il salvataggio, e alla chiusura non si perde nulla.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Corretto – Le opzioni di avvio restano intatte, le password nascoste e non manca più nessun DLC
- **Le password restano sul PC:** «Opzioni di avvio» ora le nasconde per il telefono anche tra virgolette singole, dopo un punto e virgola o dentro un indirizzo web.
- **Si aggiunge solo ciò che manca:** un modello con `-novid -nojoy` non scrive più `-novid` due volte. Le variabili come `PROTON_LOG=1` restano in testa, altrimenti il gioco non sarebbe partito.
- **Niente si cancella per sbaglio:** se modifichi più giochi con opzioni diverse e premi OK sulla riga vuota, tutto resta com'è. Togliere qualcosa non tocca più i giochi che non l'hanno mai avuto.
- **Pronto subito:** le opzioni di avvio si aprono anche prima che la libreria sia caricata. Ciò che cambi in Steam viene notato anche mentre un'altra modifica è in attesa.
- **«DLC dei tuoi giochi» su un server:** senza finestra la pagina diceva sempre che mancava la connessione a Steam. Ora i tuoi DLC compaiono anche lì.
- **Ogni DLC conta:** i giochi con più di 500 DLC venivano tagliati, Train Simulator ne ha quasi 900. E con migliaia di offerte la finestra non resta più ferma per secondi.
- **Nessun falso allarme:** se cambi il paese del negozio, non ogni DLC viene più segnalato come nuova offerta. Un'opzione cambiata durante un controllo non va più persa.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Corretto – L'idle torna sempre dopo un download, e «Ferma tutto» raggiunge ogni domanda a Steam
- **Farsi da parte finisce sempre:** se una cartella di Steam non rispondeva più, per esempio un'unità di rete spenta, l'idle poteva restare in pausa per sempre. Ora la durata massima impostata vale in ogni caso.
- **A «Download di Steam» sfugge meno:** un piccolo aggiornamento iniziato e finito tra due controlli compare ora nell'elenco. I giochi ignorati contano comunque per capire se Steam è occupato, e un orologio spostato indietro non confonde più la velocità.
- **Le opzioni valgono subito:** disattivando il controllo finisce anche la pausa dell'idle e il PC non resta più sveglio per questo. Il tempo di conservazione dell'elenco vale subito, e un controllo a mano mostra il risultato anche con il controllo automatico spento.
- **«Ferma tutto» raggiunge tutto:** si fermano anche le domande per «Non più in vendita». Cambiare un'altra opzione non fa più ripartire quelle sul tuo livello Steam. Mentre cambi account o sei offline, il negozio viene lasciato in pace.
- **«Non più in vendita» chiede meno:** se il negozio omette un gioco nella risposta, si chiede di nuovo non prima di un'ora, invece che ogni 30 secondi. Un negozio che conosce solo pochi dei tuoi giochi non viene più scambiato per uno cambiato.
- **Gli appunti restano:** se un gioco manca per poco dalla tua libreria, il giorno in cui è sparito dal negozio viene conservato per 90 giorni.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Corretto – «Bacheca dei trofei» si riempie senza la modalità obiettivi, e «Pila della vergogna» conosce il tuo vero ritmo
- **«Bacheca dei trofei» non resta più vuota:** conosceva solo i giochi di cui la modalità obiettivi aveva già contato gli obiettivi. Ora chiede di ogni gioco, e a ogni controllo richiede quelli giocati di recente.
- **Conta anche il primo:** il primo obiettivo di un gioco, e tutto ciò che viene da un gioco appena iniziato, compare ora tra gli ultimi e nei messaggi. Prima succedeva solo con giochi che ne avevano già uno.
- **Meno falsi allarmi:** un solo gioco di cui Steam non dice nulla non fa più sembrare privato il tuo profilo. Una libreria vuota non svuota più la bacheca, e un gioco con cinquanta obiettivi allo 0,0 % non nasconde più gli altri.
- **«Ferma tutto» vale:** cambiare un'opzione non fa più ripartire le domande a Steam. Quello che è stato letto prima dello stop viene comunque segnalato.
- **«Pila della vergogna» tiene separati gli account:** se cambi SteamID mentre l'elenco viene letto, le ore di un account non finiscono più negli appunti dell'altro.
- **Un ritmo più vero:** quello che hai giocato su Steam Deck o su un altro PC ora conta per «Pila della vergogna». I giochi appena inclusi ricevono subito la loro durata, e una durata inserita durante la lettura non va più persa.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Corretto – «Fare spazio» e «Diario di gioco» dicono la stessa cosa, e niente se ne va senza chiedere
- **Ovunque le stesse ore reali:** «Fare spazio», «Diario di gioco» e «A cosa gioco oggi?» tolgono ora l'idling allo stesso modo. Un gioco in idling dopo il caricamento della libreria aveva prima troppo poche ore reali, o sembrava appena giocato.
- **Prima giocato, poi in idling:** Steam conserva solo l'ultima data. «Fare spazio» chiede ora al diario quando hai giocato davvero, e un gioco così non viene più proposto come dimenticato.
- **Sempre prima una domanda:** entrambi gli elenchi dei giochi installati chiedono prima di passare qualcosa a Steam, anche se c'è un backup. Un backup incompleto dei salvataggi non conta più. Steam continua a chiedere dopo.
- **«Ferma tutto» vale:** una pagina aperta sul telefono non fa più ripartire subito la lettura. Un elenco più vecchio di dieci minuti viene riletto quando lo guardi, e una libreria che Steam conosce con due nomi conta una volta.
- **Il diario** trova il tuo account anche se diventa noto più tardi, toglie subito le sessioni troppo vecchie e si riempie appena la libreria è caricata.
- **Telefoni:** un telefono che non può vedere una pagina non può più nemmeno premerne i pulsanti. Vale per «Fare spazio», «Diario di gioco», salvataggi, screenshot, livello Steam, controllo di Steam, prezzi e lista dei desideri.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Corretto – Copie degli screenshot più sicure e un controllo di Steam più discreto
- **Niente viene mai sostituito:** una copia viene scritta accanto al suo posto, confrontata con l'originale e solo allora riceve il suo nome. Se nello stesso momento un altro programma mette lì un file con quel nome, restano entrambi.
- **Un'immagine rovinata non ferma nulla:** uno screenshot illeggibile, o un gioco la cui cartella rifiuta i file, non blocca più le immagini degli altri giochi. Un disco pieno viene ora indicato come motivo.
- **La cartella:** «Copia di nuovo ciò che manca» si assicura prima che la cartella sia raggiungibile, e solo dopo dimentica qualcosa. Una cartella dentro quella di Steam viene riconosciuta anche con un altro nome, per esempio tramite un collegamento.
- **Il controllo di Steam chiede con garbo:** tra due richieste c'è sempre una pausa. Se Steam dice che è troppo, quell'indirizzo viene lasciato in pace per 15 minuti, anche se avvii il controllo a mano.
- **Il secondo sguardo** chiede solo ciò che era in dubbio, non tutto da capo. Una domanda interrotta a metà non conta più come «Steam ha cambiato qualcosa».
- **«Ferma tutto»** tiene fermo il controllo di Steam anche se subito dopo cambi una delle sue opzioni.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Corretto – Salvataggi che restano al sicuro
- **Controllata prima di contare:** ogni copia finita viene riletta prima di essere conservata. Una vuota o danneggiata non passa più per una copia, e i file illeggibili vengono indicati.
- **Ripristino tutto o niente:** prima si controlla la copia, e i tuoi salvataggi vengono sostituiti solo quando ogni file è pronto. Un disco pieno non lascia più mezzo salvataggio.
- **Pulizia:** la copia appena fatta resta sempre, quelle incomplete non scacciano più quelle complete e due account Steam sullo stesso PC non si scacciano più a vicenda.
- **Spegnere e spostare:** il PC va in sospensione o si spegne solo quando il gioco appena chiuso è stato copiato. Mentre la cartella delle copie cambia posto, le nuove aspettano.
- **«Ferma tutto»** ora termina anche una copia avviata a mano, dopo il gioco a cui è arrivata. Una lettura interrotta del tuo livello Steam non ricomincia più mezzo minuto dopo.
- **Prezzi desiderati:** i giochi regalati vengono segnalati, un desiderio impostato prima del primo prezzo noto mantiene il suo valore e dopo un cambio di paese senti di nuovo delle offerte. Le liste lunghe ricevono il prezzo più basso di ogni gioco.
- **Livello Steam:** se sul sito di Steam è connesso un altro account, le sue carte non si mescolano più con il tuo livello.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Corretto – Ciò che è fermo resta fermo
- **Controllo carte:** i giochi fermati a mano o con «Ferma tutto» ora riposano davvero finché non arrivano altre carte. Prima poteva riavviarli subito.
- **«Ferma tutto» e l'uscita** fermano ora anche il controllo dei 100 % persi e la lettura dei prezzi pagati. Un passaggio interrotto viene recuperato più tardi invece di contare come fatto, e l'avviso su una scadenza di rimborso non va più perso.
- **Cambio di account Steam:** i prezzi pagati e le carte di un account non compaiono più nell'altro, e il tuo stato presso gli amici viene ripristinato prima che Steam si chiuda.
- **Protezione del rimborso:** se il controllo carte prosegue dopo un cambio di account, continua a lasciare in pace i giochi che puoi ancora restituire.
- **Un messaggio onesto:** se il controllo carte ha tralasciato dei giochi, non dice più che tutte le carte sono raccolte.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Corretto – Una vendita non viene più interrotta
- **Vendere l'inventario:** mentre i tuoi oggetti vengono messi in vendita, il PC resta acceso, gli aggiornamenti aspettano e all'uscita arriva una domanda. Prima di un cambio di account Steam, la vendita viene chiusa correttamente.
- **Tempo rimanente di una vendita:** resta fermo mentre metti in pausa la vendita o devi prima confermare gli annunci. Prima continuava a scendere.
- **I giochi nascosti restano fuori dai messaggi:** le notizie e i 100 % persi non li nominano più, e i numeri sui pulsanti corrispondono agli elenchi.
- **Obiettivi degli amici:** gli amici che nascondono le ore vengono riletti per intero, così compaiono i nuovi obiettivi. Una risposta vuota di Steam non conta più come «nessun obiettivo».
- **Notizie:** un vecchio articolo può tornare da leggere, anche con migliaia di articoli.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Corretto – Il registro delle modifiche mostra di nuovo i testi giusti
- **Dopo il passaggio da una vecchia 5.x:** la finestra mostrava i testi di versioni precedenti che un tempo avevano lo stesso numero. Ora il programma riconosce da solo questi resti e carica i testi giusti. Anche gli aggiornamenti automatici non restano più disattivati per una vecchia nota.
- **L'avviso «mostrata in inglese»** appare solo per le versioni in cui qualcosa è davvero in inglese.
- **Nuovo pulsante «Elimina e ricrea»** sotto l'elenco delle versioni: elimina solo i testi salvati del registro e li ricarica. Impostazioni e tempi di gioco non vengono toccati, e senza Internet restano i vecchi testi.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Aggiunto – Estensione del browser: prezzo e prezzo più basso nel negozio
- **Prezzo e prezzo più basso:** sulla pagina del negozio di un gioco che non hai ancora, il riquadro mostra il prezzo di oggi, il più basso di sempre con la data e la differenza. Al prezzo più basso diventa verde. Serve la tua chiave gratuita di IsThereAnyDeal nelle impostazioni dei prezzi del programma.
- **Senza chiave:** il riquadro mostra il prezzo più basso visto dal programma stesso e da quando lo osserva. Non sostiene che sia il più basso di sempre.
- **Regolabile:** disattivalo nel programma o nell'estensione, mostralo anche per i giochi che possiedi e scegli quanto vicino al prezzo più basso diventa verde.
- **Valute:** i prezzi in zloty, franchi, dollari canadesi e molte altre valute vengono ora riconosciuti, invece di essere presi per euro o dollari USA.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Corretto – I piani del tempo di gioco non si bloccano più
- **Blocchi con «Come dice la playlist»:** se la playlist puntava a un prezzo all'ora o a finire il gioco, il blocco aspettava per sempre e non partiva nulla. Ora funziona e le impostazioni mostrano le opzioni giuste.
- **Un nuovo obiettivo vale per ogni gioco:** dopo aver aumentato le ore, cambiato piano o tirato di nuovo i dadi, i giochi già passati restavano «finiti». Ora proseguono fino al nuovo obiettivo.
- **App mobili più vecchie e riga di comando:** cambiare le ore cambia solo le ore. Prima il blocco poteva diventare di un altro tipo.
- **Senza finestra (server):** un piano inviato dal telefono con un prezzo come obiettivo ora carica subito i prezzi.
- **Calcolo della rimonta:** i link di Steam che contengono «=» vengono accettati.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Sicurezza – Segnalazioni di sicurezza controllate e falle chiuse
- **Cartelle (Linux):** un percorso relativo in `XDG_CONFIG_HOME` o `XDG_DATA_HOME` ora viene ignorato, come prevede lo standard. Prima le impostazioni e la chiave potevano finire nella cartella da cui era stato avviato il programma.
- **Percorsi dall'esterno:** le cartelle delle variabili di sistema, la cartella di Steam e la libreria di Steam passano ora da un controllo comune che accetta solo percorsi completi. I tuoi dati restano dove sono.
- **Browser di accesso (Linux, macOS):** prima dell'accesso viene chiuso solo un browser di accesso rimasto aperto da questo programma. Prima poteva essere colpito anche un altro programma con un percorso simile nel comando.
- **AppImage:** la riga di comando si riavvia solo da un vero file `.AppImage`.
- **Plugin per Steam Deck:** chiuse due falle segnalate in uno strumento di compilazione. Il plugin in sé non cambia.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Novità – Elenchi della stessa dimensione in ogni modalità, e solo righe intere
- **Una sola dimensione:** gli elenchi di tempo di gioco, achievement e pacchetti gratuiti hanno ora esattamente la stessa altezza, e nulla salta quando cambi modalità. Se vuoi, vale per tutte le pagine con un elenco grande.
- **Zoom che si allinea:** ogni scatto mostra esattamente una riga in più o in meno, e le righe riempiono l'elenco. In basso nessuna riga viene più tagliata, qualunque sia la dimensione della finestra.
- **Riga per riga:** lo scorrimento si ferma sempre su una riga intera, ora anche dopo aver trascinato la barra. Anche la fine dell'elenco è una riga intera.
- **In un solo posto:** *Impostazioni → Aspetto → Dimensione degli elenchi e righe intere*. Lì scegli anche un numero fisso di righe per tutte le modalità, le righe per scatto di zoom e le righe per scatto della rotella.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Modificato – Cacciatore di classifica: posizioni e ore in un solo elenco, schede dei numeri in alto
- **Un elenco invece di due:** le prossime posizioni e i traguardi in ore stanno in un solo elenco ordinato per ore. Ogni riga mostra posizione e ore una accanto all'altra. Per un traguardo come 20.000 h vedi anche a quale posizione porta (≈ = stimato).
- **Più facile da leggere fino in fondo:** una riga sì e una no è colorata e la riga sotto il mouse risalta. *Impostazioni → Cacciatore di classifica → Colorare in modo alternato l'elenco di posizioni e traguardi* offre righe, colonne, entrambe o niente.
- **Prima il riepilogo:** le schede con titoli, tempo di gioco totale, valore dell'account e achievement sono ora sopra il cacciatore di classifica. Si può disattivare (*Mostrare le schede dei numeri sopra il cacciatore di classifica*).
- **Stima migliore:** una salita veloce o lenta non altera più le posizioni vicine alla top 100, e ogni riga usa il ritmo indicato sopra l'elenco.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Aggiunto – Assistente di configurazione: le impostazioni più importanti, passo dopo passo
- **Al primo avvio** fa una domanda alla volta, in nove brevi passi: lingua, account Steam, tempo di gioco, aspetto, telefono, IA, immagini e cosa succede chiudendo la finestra. I buoni suggerimenti sono già scelti o segnati come “consigliato”.
- **Niente è obbligatorio:** “Salta” lo chiude in qualsiasi momento e tutto si può cambiare più tardi nelle impostazioni. Chi usa già il programma non viene disturbato. Lo ritrovi quando vuoi nelle impostazioni, alla voce “Generale”.
- **Arabo:** i cerchi delle scelte ora sono a destra e il loro testo non viene più tagliato.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Modificato – Telecomando dal telefono: tutto in una pagina chiara, con un solo codice QR
- **Tre passi dall'alto in basso:** attivare, scegliere dove usare il telefono, associarlo. Subito sotto ci sono i telefoni associati. Tutto ciò che serve di rado è ordinato in «Avanzate».
- **«Solo a casa» o «A casa e fuori»:** Cloudflare non è più un secondo mondo accanto al tuo Wi-Fi, ma si aggiunge. A casa tutto continua a passare dal Wi-Fi.
- **Un codice QR invece di due:** la pagina mostra sempre quello adatto alla tua scelta. Con «A casa e fuori» lo scansioni una volta, poi il telefono passa da solo dal Wi-Fi alla cassetta postale.

## [2.8.8] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Modificato – Cacciatore di classifiche: conti alla rovescia semplici, un secondo obiettivo e il totale in giorni
- **Conto alla rovescia senza riquadri:** il tempo fino alla prossima tappa è ora scritto come il tempo di gioco totale, in una riga semplice: 3 giorni · 21 h · 47 min · 49 s. Tutta la zona è più compatta.
- **Due obiettivi insieme:** accanto alla prossima tappa, un secondo conto alla rovescia va verso un obiettivo lontano, 100.000 ore se non lo cambi (*Impostazioni → Cacciatore di classifica → Secondo obiettivo accanto, in ore*, 0 = spento). In una finestra stretta stanno uno sotto l'altro.
- **Il totale in giorni:** sotto il tempo di gioco totale si legge «= 730,4 giorni in totale». È lo stesso tempo convertito, niente da sommare. Volendo è diviso in giorni, ore, minuti e secondi, oppure disattivato (*Convertire sotto il tempo di gioco totale in giorni*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Aggiunto – Un’estensione del browser mostra sulle pagine di Steam a che punto è un gioco qui
- **Un riquadro sulla pagina del gioco:** nel negozio, nella community e tra le carte collezionabili vedi ore, obiettivo, achievement e se il gioco è in corso. Un clic lo avvia o lo ferma. Se è nella tua lista gratuita, il riquadro dice anche questo.
- **Piccoli segni sulle immagini:** nella ricerca, negli elenchi e nella pagina iniziale ogni gioco della tua libreria porta le sue ore. ▶ = in corso, ✓ = obiettivo raggiunto.
- **L’icona nel browser:** mostra quanti giochi sono in corso. Con un clic li vedi, ne fermi uno solo e avvii o fermi il tempo di gioco.
- **Come averla:** Impostazioni → Estensione del browser → «Configura l'estensione» mostra i tre passaggi. Funziona in Chrome, Edge, Brave, Opera, Vivaldi e Firefox. Non è ancora negli store dei browser, quindi la carichi da una cartella; dopo un aggiornamento del programma si rinnova da sola. Firefox la dimentica alla chiusura.
- **Privata:** parla solo con il programma sullo stesso PC, con una chiave propria. Non vede né password né il tuo accesso a Steam e non può sbloccare achievement. Se vuoi, può solo guardare.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Corretto – Il Setup non si arrende più per un programma già terminato
- **I residui non fermano più il Setup:** a volte Windows tiene un programma terminato nel suo elenco fino al riavvio successivo. Il Setup provava a chiuderlo, non ci riusciva e si fermava senza cambiare nulla. Ora si accorge che il programma è terminato e prosegue.
- **Un errore si vede:** l'ultima pagina mostra una croce, dice «Non riuscito» invece di «Fatto» e indica il motivo e cosa fare.
- **Nomi di file più corti:** i download non hanno più «Python-Tkinter» nel nome. Lo tengono solo i due file di aggiornamento, perché le versioni più vecchie lo cercano. La pagina della versione li mostra senza.
- **Le nuove installazioni** vanno nella cartella «Steam Idle Automation». Quelle esistenti restano dove sono.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Corretto – Una sola voce nella barra delle applicazioni e nel menu Start di Windows
- **Niente più residui nelle impostazioni della barra delle applicazioni:** voci come “SteamIdleAutomation.exe.sia-old7” vengono rimosse. Venivano dagli aggiornamenti della vecchia finestra. Le voci di altri programmi non vengono toccate.
- **L’icona resta attiva:** se l’hai attivata nelle impostazioni della barra delle applicazioni e Windows lo dimentica, il programma la riattiva. Se la disattivi, resta disattivata. Nuova impostazione: “Mantieni l'icona attiva nelle impostazioni della barra delle applicazioni”.
- **Un solo collegamento, “Steam Idle Automation”:** niente più “Python/Tkinter” nel menu Start, sul desktop e in “App installate”. Le copie installate si rinominano da sole. Si disinstalla da “App installate”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Corretto – Modalità autodistruzione su Mac
- **La memoria del Mac ora c’è:** l’avviso rosso e il registro mostrano anche su Mac la memoria libera e totale e il carico del processore. Prima c’era solo un trattino e il limite «Freno d'emergenza» non interveniva mai.
- **Dopo un arresto anomalo:** l’app riconosce anche su Mac se è stato riavviato tutto il computer o se si era bloccata solo l’app.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Aggiunto – Steam Replay nel riepilogo dell’anno
- **Una sesta pagina, «Steam Replay»:** il riepilogo dell’anno mostra anche ciò che ha contato Steam: ore, giochi, achievement, giorni di fila, ore al mese e giochi più giocati, accanto a ciò che ha registrato l’app.
- **Niente stime:** Steam conta dal 1° gennaio al 14 dicembre su tutti i tuoi dispositivi, l’app solo ciò che ha avviato su questo PC. La pagina lo dice. Se Steam non dà numeri, spiega il perché, e un pulsante apre il Replay sulla pagina di Steam.
- **Nota onesta:** la lettura è stata provata con veri Replay pubblici. Un Replay privato richiede il tuo accesso a Steam o la tua chiave Web API; finora è stato provato solo con uno Steam simulato.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Corretto – Titoli sbagliati nelle impostazioni
- **Tornano i nomi giusti:** «Telefoni associati» si chiamava «Storico prezzi» e «Accesso a Steam con il telefono» si chiamava «Playlist», con la spiegazione sbagliata. Due parti dell’app usavano lo stesso nome interno per testi diversi.
- **Non succederà più:** un nuovo test trova i nomi interni usati due volte.
- **Modalità autodistruzione:** quando chiudi l’avviso rosso, la sua chiave di avvio viene eliminata subito. Finora restava valida finché la finestra non era svanita.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Aggiunto – Scambiare carte doppie con gli amici
- **«Scambio carte» nell’inventario:** il programma confronta le tue carte doppie con gli inventari pubblici dei tuoi amici ed elenca scambi uno a uno, sempre stesso gioco e stesso tipo. Puoi aggiungere altre persone con il loro link di scambio.
- **Guarda soltanto:** il programma non invia, accetta o conferma mai un’offerta. Mostra la lista esatta e apre la pagina di scambio di Steam nel browser; componi l’offerta, la invii e la confermi tu. Un messaggio per la chat è pronto da copiare.
- **«Scambia carte» nelle impostazioni:** cosa può ricevere ognuno, quante copie restano, carte foil, medaglie finite, limite di prezzo, giochi saltati e la pausa tra due inventari. In una finestra stretta l’inventario mostra ora un elenco invece di schede tagliate.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Corretto – Raro arresto all'apertura o alla chiusura della finestra
- **La memoria viene sempre ripulita nel posto giusto:** Dalla 2.2.8, a finestra aperta, solo il thread che la disegna ripulisce la memoria. All'avvio e alla chiusura poteva ancora farlo un altro thread e smontare una finestra non sua. Ora la regola vale dalla prima finestra fino alla fine.
- **Perché conta per gli aggiornamenti:** Mentre la vecchia versione si chiude, passa il testimone alla nuova. Un arresto in quel momento avrebbe potuto impedirlo.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Aggiunto – Una lista osservati con avviso di prezzo per il mercato di Steam
- **«Lista osservati» nell’inventario:** aggiungi oggetti con il clic destro, dal tuo inventario o da tutto il mercato, oppure con il link di una pagina del mercato. Per ognuno scegli un prezzo desiderato minimo e massimo, una variazione in percentuale, il periodo e un intervallo proprio.
- **Avvisa soltanto:** l’avviso non compra e non vende mai nulla e interroga Steam senza il tuo accesso. Si fa sentire una volta, è di nuovo pronto quando il prezzo è tornato indietro e arriva su PC e telefono. Nelle ore di silenzio aspetta che finiscano.
- **«Avviso di prezzo» nelle impostazioni:** ogni quanto controlla, quale prezzo conta, quanti controlli di fila servono, promemoria, ore di silenzio e la pausa tra due domande. Se è troppo per Steam, rallenta da solo.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Set di obiettivi con traguardi
- **Scheda «Set»:** Clic destro su un gioco → obiettivi → «Set». Ogni aggiornamento, DLC o classe che Steam elenca come set ha la sua riga con una barra, ciò che manca e ciò che è irraggiungibile.
- **Un traguardo per set:** 50%, un numero o 0 per non toccarlo. «Sblocca fino al traguardo» sblocca esattamente quella quantità, di norma prima i più comuni.
- **La modalità automatica lo rispetta:** Quando tutti i set sono al traguardo, il gioco è spuntato e il posto passa al prossimo. Un nuovo traguardo lo riapre.
- **Anche a mano:** Gli obiettivi di un DLC mancante e quelli archiviati hanno il segno 🧩 e vengono saltati quando sblocchi a mano, come già faceva la modalità automatica.
- **Un risultato onesto:** Dopo il salvataggio il programma ricontrolla e dice quanti ne ha saltati, rifiutati o annullati Steam.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Aggiunto – Salvataggi di giochi non di Steam, registro più sicuro
- **Giochi non di Steam:** La scheda dei salvataggi ora trova anche quelli dei giochi che hai aggiunto tu a Steam e dei giochi nelle cartelle che indichi. Li cerca nel database Ludusavi (circa 2.700 giochi che non sono su Steam, più quelli che esistono anche altrove).
- **Giochi personali:** Per tutto ciò che nessuna lista conosce, inserisci un nome e scegli le cartelle o i file. Backup e ripristino funzionano come per ogni altro gioco. Unità intere e cartelle come Documenti vengono rifiutate.
- **Registro ripristinato in sicurezza:** Prima di un ripristino ora viene salvato anche lo stato attuale delle chiavi di registro, e la domanda mostra le chiavi. Vengono scritte solo le chiavi che il database assegna a questo gioco; tutto il resto di un backup resta fuori. Se una parte del backup è danneggiata, non viene modificato nulla.
- **Niente più valori a metà:** I giochi Unity salvano alcuni numeri in una forma insolita che i backup tagliavano a metà. Ora restano identici byte per byte. Nuove opzioni: chiavi per tutti gli utenti, mantenere i valori più recenti o ripristinare esattamente, limite di dimensione. I salvataggi nel registro dei giochi avviati con Proton su Linux non sono ancora inclusi.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Corretto – La finestra restava ferma anche se lavorava solo lo sfondo
- **Free Packages:** La pagina rileggeva di continuo il lungo elenco di pacchetti di Steam nella finestra stessa. Ora avviene in background e solo quando Steam ha modificato l'elenco.
- **Inventario e statistiche:** I prezzi al netto delle commissioni vengono calcolati una volta per prezzo invece che una volta per riga. Le statistiche vengono contate accanto alla finestra.
- **Nessun gioco perso durante un aggiornamento:** Se Windows o un programma di pulizia aveva svuotato la cartella temporanea, singoli giochi non potevano passare alla nuova versione. Ora la cartella viene semplicemente ricreata.
- **Il registro indica il colpevole:** Se la finestra non risponde per più di 1,5 secondi, il registro annota anche quale altra parte del programma era occupata.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Corretto – «19 non ancora caricati» anche se c'era tutto
- **Conteggio corretto:** I pacchetti del flusso in diretta e i DLC gratuiti erano nell'elenco, ma non nel numero dei *caricati*. La pagina chiedeva quindi pacchetti che nessun clic poteva caricare. Ora conta tutto ciò che è nell'elenco, e manca qualcosa solo finché la ricerca non è davvero finita.
- ***Carica TUTTO* risponde:** Mentre si aggiungevano pacchetti o il programma aspettava Steam, un clic non mostrava nulla. Ora un breve messaggio indica il risultato.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Novità – Ogni gioco porta con sé i suoi DLC gratuiti
- **Prima il gioco, subito dopo i DLC:** ogni volta che si aggiunge un gioco, il programma chiede a Steam quali dei suoi DLC sono gratuiti e li mette subito dopo. Il gioco base c’è già, e «serve il gioco base» per loro non succede più.
- **I giochi che hai già:** vengono controllati in background, e di nuovo dopo 14 giorni. Ciò che si trova sta nell’elenco con il numero di obiettivi. Ciò che costa denaro viene scartato.
- **Gratuito, ma solo tramite Steam:** alcuni DLC gratuiti non hanno un pacchetto sul web e solo Steam può aggiungerli. Restano tra i saltati, un clic destro li apre in Steam e, se vuoi, il programma lo fa da solo.
- **Decidi tu:** nove opzioni nel nuovo riquadro *DLC gratuiti dei tuoi giochi*: quali giochi, cosa va davanti, cosa si aggiunge senza avviare, avvisi e ogni quanto ricontrollare.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Corretto – Fermo a 244 su 1001: il resto appartiene a un DLC
- **La sessione prosegue:** Steam non sblocca gli obiettivi di un DLC che non è sul tuo account, eppure il programma bussava a ogni porta. Ora chiede prima a Steam, li salta, spunta il gioco appena tutto il resto è fatto e cede il posto al prossimo. Saltati anche gli obiettivi archiviati dallo sviluppatore.
- **«DLC mancanti»:** un pulsante sopra l’elenco degli obiettivi mostra ogni DLC con il gioco, il numero di obiettivi e il prezzo. Uno gratuito si apre in Steam con un clic; il programma non compra né aggiunge mai nulla da solo.
- **Torna da solo:** appena il DLC è sull’account, 10 minuti dopo averlo aperto in Steam o dopo 7 giorni, il gioco è di nuovo aperto. Tutto si può regolare o disattivare.
- **Nessuna pausa dopo un rifiuto:** se Steam rifiuta un obiettivo, il programma non aspetta più prima del successivo.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Aggiunto – L’andamento dei prezzi di tutto il mercato
- **«Andamento dei prezzi di tutto il mercato» (disattivato di base):** carica quanto è costato ognuno dei circa 460.000 oggetti da quando esiste: prima i tuoi, lentamente e senza il tuo accesso. Servono circa sei-sette settimane di funzionamento e mezzo gigabyte; il programma calcola entrambi prima di iniziare. Riprende dopo ogni riavvio, si può mettere in pausa e aspetta mentre si carica il tuo inventario o l’elenco del mercato. Ambito, ordine, periodo, ritmo e dimensione sono regolabili.
- **«Ogni quanto aggiornare»:** i tuoi oggetti (ogni giorno) e tutto il mercato (ogni 7 giorni, prima 30) hanno ora ciascuno il proprio intervallo, da ogni giorno a ogni anno o solo a mano. Prima di caricare tutto il mercato ogni giorno, il programma avvisa con i numeri: circa 14 GB di download al mese.
- **Caricato una volta, continuato gratis:** poi ogni aggiornamento dell’elenco del mercato aggiunge il nuovo prezzo. La vista del mercato ha una colonna a 30 giorni e un grafico si apre senza chiedere di nuovo a Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Modificato – Tutte le impostazioni della cache in un unico posto
- **Tutto in Impostazioni → «Cache e catalogo Steam»:** le opzioni di inventario, cronologia, prezzi del mercato, pacchetti di giochi, ProtonDB, durata, percentuali degli achievement, famiglia, classifiche, ping e immagini erano sparse in altre pagine e finestre. Ora sono qui, ordinate per tema; tutti i tuoi valori restano com’erano.
- **Veloce da trovare:** i pulsanti in alto portano a ogni tema. La ricerca trova anche la cronologia dei tuoi oggetti, e un risultato porta direttamente al punto giusto.
- **La cronologia si carica più facilmente:** accanto alle sue opzioni ci sono pulsanti per vederla, leggere l’inventario ora e caricare la cronologia dei prezzi. Nei vecchi posti resta un pulsante che porta alle impostazioni della cache.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Corretto – Blocchi durante il caricamento dell’inventario
- **Niente più fermate:** con un inventario grande la finestra poteva fermarsi per secondi, più e più volte, mentre si caricavano prezzi o cronologie. Nella nostra misurazione con 1.137 righe l’elenco si riempie ora circa 14 volte più in fretta, e non si calcola nulla mentre è aperta un’altra pagina.
- **Il mercato di Steam dice perché aspetta:** fa una pausa mentre il tuo inventario interroga Steam, ma mostrava solo che chiedeva quali giochi hanno un mercato. Ora dice che sta aspettando e che non va perso nulla.
- **Subito avanti dopo un riavvio:** riprende immediatamente dal punto salvato, senza chiedere di nuovo l’elenco dei giochi.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Impostazioni più chiare:** “Ricarica tutto da solo” ora si chiama “Aggiorna automaticamente”, per il mercato di Steam e per i pacchetti. Nel mercato di Steam non viene cancellato nulla. La scheda del mercato dice anche quale gioco sta leggendo: comincia da Steam stesso.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Aggiunto – Un diario di bordo per l’inventario
- **Ogni oggetto ha una cronologia (disattivata di base):** una volta attivata, ogni lettura dell’inventario annota con data e ora che cosa è nuovo, sparito, di più, di meno, più caro o più economico. Se Steam non consegna l’inventario di un gioco, non conta come sparito. Il periodo precedente non si può recuperare.
- **«Cronologia»:** una nuova vista elenca tutti i cambiamenti; «Che cosa c'era un certo giorno» mostra che cosa avevi in un giorno qualsiasi e quanto valeva allora. Clic destro su un oggetto e «Quantità e prezzo nel tempo» mostra il grafico, l’elenco e l’esportazione in CSV.
- **Scegli tu per quanto:** 3, 7, 14 o 30 giorni, 3 o 6 mesi, 1 anno, tutto oppure un numero di giorni a scelta; per tutti gli oggetti o per uno solo. Con un periodo più corto si chiede prima di eliminare le voci più vecchie. L’inventario si può leggere da solo ogni 24 ore, così non manca nessun giorno.
- **I grafici** di prezzi e valore offrono ora anche 3, 7 e 14 giorni e 6 mesi.

### Corretto – Un raro arresto anomalo
- **Cercare un blocco poteva causare un arresto anomalo:** Dalla v2.3.9 il registro annota dove la finestra si è bloccata. Il controllo poteva tenere in vita troppo a lungo una parte della finestra disegnata a metà e il programma poteva chiudersi. Ora si limita a leggere.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Corretto – La finestra aspettava la cache
- **Registro delle modifiche senza pause:** era già nella cache, ma per aprirlo bisognava aspettare che un’altra parte del programma finisse di salvare un grande elenco, anche per secondi subito dopo l’avvio. Ora viene letto a parte rispetto alla finestra.
- **La lettura non aspetta più il salvataggio:** vale per tutti gli elenchi nella cache, come prezzi, pacchetti e libreria.
- **Il registro dice dove si è bloccato:** se la finestra non risponde per più di 1,5 secondi, il registro annota che cosa stava facendo.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Aggiunto – L’inventario ricorda tutto
- **Contenuto e prezzi restano:** la pagina Inventario si apre subito con l’ultimo stato noto, anche senza internet o senza accesso. I prezzi vecchi diventano grigi invece di sparire. Non si vende mai in base a un prezzo vecchio; prima si chiede di nuovo a Steam.
- **«Storico prezzi»:** il clic destro su un oggetto mostra il suo grafico con i pezzi venduti; in più ci sono una colonna con la tendenza a 30 giorni e l’esportazione in CSV. «Valore nel tempo» mostra quanto valeva il tuo inventario giorno per giorno.
- **«Tutto il mercato» (disattivato di base):** mette circa 460.000 oggetti con prezzo e offerte nella cache e li rende ricercabili. Chiede lentamente e senza il tuo accesso, ricorda il punto e si può mettere in pausa. Tutti i limiti sono regolabili.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Corretto – Trovato nel registro dell’uso quotidiano
- **Un file in uso non conta più come danneggiato:** quando un antivirus o un programma di sincronizzazione teneva occupato per un attimo un file di impostazioni, il programma usava la copia di sicurezza più vecchia. Ora aspetta un momento e rilegge il file.
- **Giochi rifiutati da Steam:** senza licenza sul tuo account fallivano con un errore a ogni esecuzione. Se Steam ne rifiuta uno due volte pur essendo online, ora viene lasciato fuori per un po’ e richiesto più tardi.
- **Inventario e mercato:** se la Comunità di Steam non riconosce il tuo accesso, la pagina dell’inventario mostra ora il pulsante che ti porta lì. Inoltre il programma non aspetta più di continuo fino a 20 secondi.
- **Assistente eventi:** dopo l’ultimo gioco della lista lascia a Steam un momento per aggiungere l’oggetto dei saldi prima di fermarsi per quel giorno.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Modificato – Una sola finestra
- **La finestra classica non c’è più:** era disegnata con Tkinter e andava a scatti. Chi la usava ottiene la nuova finestra (Qt) dopo l’aggiornamento senza fare nulla; impostazioni e giochi in corso restano. Si può tornare indietro con le versioni precedenti nella finestra degli aggiornamenti o con la versione d’addio.
- **Ora anche nella nuova finestra:** un pulsante per la chiave gratuita di IsThereAnyDeal, «32/32 pieno» in alto, un avviso se una chiave API ha la lunghezza sbagliata, un messaggio se il salvataggio non riesce e più righe nel registro.
- **Raro arresto subito dopo l’avvio:** la memoria viene ora ripulita solo nel thread che disegna la finestra, mai a metà del disegno. Era la causa più probabile.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Corretto – Ricerca dei pacchetti
- **I vecchi pacchetti spariscono:** Quando il catalogo dei pacchetti era completo per la prima volta, la ricerca poteva mostrare ancora pacchetti superati. Ora spariscono subito.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Corretto
- **Impostazioni nella nuova finestra:** le opzioni sotto un blocco *Avanzate* chiuso sparivano con esso, per esempio la tabella delle cache. Ora sono di nuovo visibili.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Novità – Filtrare l'elenco del tempo di gioco
- **Schede sopra l'elenco del tempo di gioco:** *Tutti*, *Mancanti*, *Completati* e *Saltati*, ognuna con il numero di giochi, proprio come per Obiettivi e Free Packages. Nella finestra classica e in quella nuova.
- **Sempre in diretta:** un gioco che raggiunge l'obiettivo passa da solo da *Mancanti* a *Completati*. L'ordine scelto resta, e tempo di gioco e obiettivi ricordano ciascuno la propria scheda.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Novità – L'illuminazione del PC nei colori della finestra
- **Tastiera, mouse, ventole e memoria partecipano:** mostrano gli stessi colori in movimento della luce rotante della finestra, allo stesso ritmo. Una cometa lenta scivola da una lampada all'altra invece di saltare.
- **Due strade, niente da installare:** tramite OpenRGB se lo usi già (attiva lì «SDK Server»), altrimenti tramite l'illuminazione dinamica di Windows, che funziona solo quando la finestra è in primo piano.
- **Torna l'illuminazione precedente:** quando la disattivi, quando chiudi il programma e, dopo un arresto anomalo, all'avvio successivo. I colori non vengono mai scritti nella memoria dei dispositivi.
- **Disattivata di serie, con molte opzioni:** effetto, colori, direzione, velocità, luminosità, una luce attraverso tutti i dispositivi o un giro completo su ognuno, solo mentre sono in corso dei giochi e una casella per ogni dispositivo. In entrambe le finestre.
- Sperimentale: non ancora provato con veri dispositivi RGB. Che funzioni o no, faccelo sapere con una issue su GitHub.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Migliorato – La nuova finestra è fluida
- **Temi e pagine:** un nuovo tema non blocca più la finestra. Ciò che vedi cambia subito, il resto segue. Pagine e menu si aprono senza animazioni lente, e i gruppi grandi di impostazioni si formano poco a poco.
- **Luce rotante:** una cometa lenta ora scorre in modo uniforme invece di procedere a scatti.
- **Elenchi:** tutti i giochi in corso sono verdi. Un clic nello spazio vuoto toglie la selezione, che resta sul suo gioco quando l’elenco si accorcia o si allunga. Invio apre il gioco selezionato, il menu del gioco segnala una licenza mancante e la copia di un AppID viene confermata.
- **Test:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Migliorato – Prima la finestra, poi il resto
- **La finestra non si blocca più dopo l'avvio:** la pagina delle impostazioni, invisibile, veniva costruita a ogni avvio e bloccava la finestra mentre si leggeva la libreria. Ora succede quando apri la pagina. In un test con una libreria da 8 secondi il blocco più lungo è sceso da 8 secondi a mezzo secondo (Linux).
- **Uno dopo l'altro:** prima vengono i giochi in corso e la panoramica. Accesso a Steam, catalogo di Steam e controllo del profilo seguono uno alla volta. La libreria non aspetta più nemmeno fino a 20 secondi il browser invisibile che rinnova l'accesso. Nelle impostazioni generali puoi scegliere *Tutto insieme* e regolare le pause.
- **Corretto – un avvio subito prima di un aggiornamento andava perso:** se premevi Avvia e il programma ripartiva per un aggiornamento mentre leggeva ancora la libreria, la nuova versione non ne sapeva nulla. Ora avvia lei i giochi. Dopo un aggiornamento la libreria viene letta una volta invece di due.
- **Corretto – la finestra chiusa ora termina davvero:** su un PC il programma della finestra classica restava invisibile dopo la chiusura e teneva riservati 2 GB per ore. Ora termina subito dopo il salvataggio, come la nuova finestra.
- **Test:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Migliorato – Un quarto della memoria
- **Molta meno RAM:** con l'intero catalogo Steam (317.000 app) la finestra occupava 1.393 MB, ora 331 MB (misurato su Linux).
- **Scegli tu:** in «Cache e catalogo Steam» ci sono *Automatico*, *Tutto nella RAM* e *Solo la parte attiva* (210 MB nello stesso test). *Automatico* tiene tutto da 24 GB di RAM installata in su; il limite e il numero di app che restano si possono impostare. Con *Solo la parte attiva* una ricerca con filtri nel negozio richiede qualche secondo.
- **Processi di gioco più leggeri:** il piccolo processo di ogni gioco non carica più le impostazioni. Con 32 giochi insieme si sente.
- **Test:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Corretto
- **Nuova finestra e modalità server:** rispondendo «Sì» per terminare una modalità server attiva veniva solo detto che era terminata. Ora termina davvero.

## [2.0.1] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Corretto – Qt
- **La nuova finestra (Qt) si blocca molto meno spesso:** il lavoro in background si fa da parte mentre la finestra viene disegnata.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Novità – Riepilogo dell'anno
- **Il fascicolo personale del tuo PC:** il pulsante *Riepilogo dell’anno* nella pagina delle statistiche apre un fascicolo di cinque pagine: Cartellino, Turni, Incarichi, Encomi, Referenze. Ogni pagina può essere salvata come immagine.
- **Solo ciò che è provato:** conta le sessioni registrate e gli orari di sblocco di Steam, non stima nulla e dice da quale giorno ci sono dati. Al primo avvio legge le sessioni più vecchie dal registro del programma. Con più account Steam non lo fa, perché il registro non dice di chi era una sessione.
- **Sei opzioni:** per esempio il numero di giochi nell'elenco, nascondere i nomi dei giochi o frasi sobrie invece della strizzata d'occhio.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Corretto – Elenco delle cache
- Un clic sui nomi dei tag o del Workshop nell'elenco delle cache mostra di nuovo a cosa serve la cache, invece di niente.
- **Test:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Corretto – La finestra resta sul suo monitor
- **Dopo un aggiornamento con la finestra ridotta a icona:** una finestra piccola poteva poi aprirsi sul monitor principale. Ora viene messa al suo posto prima di essere ridotta a icona.
- **Spostata o nascosta:** una finestra ingrandita spostata su un altro monitor con Win + Maiusc + freccia si apre lì la volta successiva, e una finestra nascosta accanto all'orologio mantiene il suo ultimo posto.
- **Test:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Corretto – Il tempo di gioco viene contato una sola volta
- **Dopo uno stop o una pausa:** una sessione non viene più sommata a ore che Steam ha già aggiornato. Prima questi giochi erano considerati finiti e venivano saltati all'avvio successivo, fino al riavvio del programma.
- **Test:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Modificato – Una nuova finestra ordinata e con zoom
- **Ogni attività ha la sua voce di menu:** tempo di gioco, obiettivi e *Pacchetti gratuiti* stanno ora uno accanto all’altro, ordinati sotto *Idle*, *Giochi* e *Risultati*. Il menu mostra i nomi e quanti giochi sono in corso.
- **Cambiare vista funziona davvero:** dopo un clic sugli obiettivi la vecchia lista del tempo di gioco non resta più lì mentre il programma è occupato. I campi di ricerca stanno di nuovo sopra le loro colonne.
- **Zoom:** ingrandisci o riduci gli elenchi con i pulsanti accanto alla ricerca, Ctrl + rotellina o Ctrl + e Ctrl − (70–250 %). Si può ingrandire anche tutta la finestra (80–200 %, dopo un riavvio).
- **Impostazioni come in Windows:** compatte, al centro e ordinate in cinque aree invece di stese su tutto lo schermo. Gli aggiornamenti hanno una pagina propria.
- **Test:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Novità – Numeri di riga in ogni elenco di giochi
- **Numeri all'estrema sinistra:** gli elenchi *Tempo di gioco* e *Obiettivi* ora contano le loro righe, come faceva già Free Packages: semplici numeri che mostrano a che punto dell'elenco ti trovi mentre scorri. Ripartono da 1 dopo ogni nuovo ordine, scheda o ricerca.
- **Solo un riferimento:** i numeri non ordinano nulla; l'ordine viene sempre dal menu. Un clic su «#» non cambia nulla, e l'inutile campo di ricerca sopra di esso in Free Packages è sparito.
- **Disattivabile:** nuova opzione nelle impostazioni di entrambe le finestre, salvata come `row_numbers` in `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

- **Test:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Corretto – La nuova finestra è fluida e mostra le sue liste
- **I filtri mostrano di nuovo i loro giochi:** *Ancora aperti*, *Completati* e gli altri filtri degli obiettivi restavano vuoti al clic. *Free Packages*, la gestione dello spazio e il mercato avevano lo stesso difetto. Un cambio richiede ora pochi centesimi di secondo.
- **Scorrimento rifatto:** un unico movimento che segue subito la rotella e non dura di più quando il programma è occupato. Scorrono così anche i touchpad e le rotelle libere. Le righe vengono disegnate una volta e poi solo spostate.
- **Le immagini ci sono già:** le immagini salvate di tutta la libreria vengono caricate in memoria dopo l'avvio. Quelle mancanti arrivano da Steam in background.
- **Tempo di gioco e obiettivi cambiano subito,** e una risposta lenta di Steam dopo un gioco fallito non blocca più la finestra.
- **Regolabile:** sensazione dello scorrimento, righe disegnate, lettura anticipata, download anticipato e memoria per le immagini (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` in `config.json`).
- **Test:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Corretto – Finestre piccole
- **Nuova finestra:** in una finestra stretta le file di pulsanti continuano su una seconda riga, il pannello dei filtri si richiude e i nomi dei giochi restano leggibili invece di ridursi a tre lettere.
- **Finestra classica:** la riga di stato in basso e i pulsanti dell'importazione SteamDB finivano fuori dall'immagine e sono di nuovo visibili. Le file di pulsanti continuano su una seconda riga e i filtri dei *Free Packages* si richiudono in una riga in una finestra bassa (un clic sul titolo li apre).
- **Riga di comando e server:** le impostazioni di famiglia e obiettivo modificate vengono notate anche durante il caricamento della libreria.
- **Test:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Modificato – Nuova finestra (Qt)
- **Fluida e moderna:** il programma si apre con una nuova finestra. Gli elenchi scorrono in modo fluido e si fermano su righe intere, e l'aspetto è lo stesso su Windows, macOS e Linux. Tutte le pagine e tutte le opzioni sono state trasferite.
- **Design e luce in movimento:** design pronti o colori personali, e una luce colorata che gira intorno alla finestra, alle schede o alla tabella. Tutto è regolabile e disattivabile.
- **Nessun overlay grafico:** la finestra viene disegnata senza Direct3D e OpenGL, quindi MSI Afterburner e RivaTuner restano fuori.
- **La finestra classica per ora resta:** *Finestra classica* in basso a sinistra riavvia il programma con essa, *Nuova finestra (Qt)* nelle sue impostazioni riporta indietro. I giochi in corso continuano.
- **Buono a sapersi:** il download è più grande perché include Qt. Dove la nuova finestra non può aprirsi (per esempio su macOS prima della 14), si apre da sola quella classica.
- **Corretto – dopo una pausa:** quando il programma era in pausa perché stavi giocando, un altro dispositivo era in uso o lo chiedeva una pianificazione, i giochi in pausa si chiudevano subito dopo il riavvio e uscivano dalla sessione. Ora proseguono.
- **Test:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Corretto – Riavvio dopo un aggiornamento
- **La finestra è subito utilizzabile:** il catalogo del negozio e il listino prezzi vengono letti in background. Prima il programma poteva mostrare «non risponde» per circa dieci secondi dopo l'avvio.
- **I giochi in esecuzione non appaiono più come fermati:** finché la nuova versione non li ha presi in carico, il programma lo indica. *Avvia* resta bloccato nel frattempo, così nessun gioco parte due volte.
- **Monitor giusto:** una finestra ingrandita si apre sul monitor in cui si trovava, non su quello principale.
- **Test:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Aggiunto – Riga di comando e modalità server
- **Scrivere invece di cliccare:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` e altri controllano il programma in esecuzione, con `--json` e codici di uscita per gli script.
- **Modalità server:** `steam-idle serve` funziona senza alcuna finestra, con le stesse impostazioni, pianificazioni, pause, telecomando e accesso IA. Aspetta Steam, va in pausa quando Steam non c'è e si ferma correttamente.
- **Immagine Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` con Steam e una finestra del browser per accedere. L'accesso lo fai tu. Accesso e accumulo di tempo nel container non sono ancora stati testati con un account reale.
- **Regolabile:** nuovo gruppo *Riga di comando e modalità server* (`cli_*`, `server_*` in `config.json`). Gli achievement richiedono `--yes` ogni volta.
- **Test:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Corretto – La rotella scorreva due finestre insieme
- **Scorre solo la finestra sotto il mouse:** con la scheda *Impostazioni* aperta, la rotella in una seconda finestra (salvataggi, obiettivi, elenchi, qualsiasi finestra di dialogo) faceva scorrere anche la pagina delle impostazioni dietro. La pagina ascoltava ogni evento della rotella dell'intero programma. Ora scorre solo quando il mouse è sopra di essa; una casella di testo o un elenco nella pagina che può ancora scorrere tiene la rotella, e un menu a tendina o un campo numerico non spostano più la pagina mentre cambia il valore.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Corretto – La finestra si bloccava su «Cerca aggiornamenti»
- **Niente più blocchi:** quando Windows non permette al programma di scrivere nella propria cartella (di solito un'installazione per tutti gli utenti in Programmi), *Cerca aggiornamenti* – e il controllo automatico ogni 6 ore – bloccava l'intera finestra appena trovava una nuova versione. I giochi continuavano in background fino alla chiusura del programma. La causa era il test di scrittura dell'aggiornamento integrato: Windows risponde «accesso negato» e la funzione di Python per i file temporanei lo interpreta come «nome già usato» e prova il nome successivo, fino a circa due miliardi di volte. Ora il test scrive un solo file di prova e risponde subito.
- **Importante per 1.3.8–1.4.3:** installa 1.4.4 una volta con il `…-Windows-Setup.exe` dalla pagina delle release; la finestra di aggiornamento della vecchia versione si bloccherebbe di nuovo.
- **Test:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Aggiunto – Il programma parla 17 lingue
- **15 nuove lingue:** francese, spagnolo, italiano, portoghese (Brasile), olandese, polacco, russo, ucraino, turco, giapponese, cinese (semplificato), cinese (tradizionale), coreano, arabo e hindi si aggiungono a inglese e tedesco – tutti i circa 1.530 testi del programma, con gli stessi segnaposto (un test li controlla uno per uno).
- **Segue la lingua di sistema:** *Impostazioni → Lingua* parte da *Auto / System* (consigliato). Il programma usa allora la lingua di visualizzazione di Windows (su macOS/Linux la localizzazione di sistema) e torna all'inglese se quella lingua non è tra le 17. Ogni lingua si può anche scegliere a mano; `config.json` la salva come `language` (vuoto = automatico). Un cambio vale dopo un riavvio, e il programma lo dice.
- **Numeri e testi di Steam coerenti:** le lingue che scrivono 1,5 usano la virgola decimale, e le pagine di Steam e i nomi degli obiettivi sono richiesti nella lingua scelta (l'hindi usa l'inglese, perché Steam non ha l'hindi).
- L'arabo è mostrato da sinistra a destra, perché Tkinter non ha un layout da destra a sinistra. Il programma Flutter parla ancora inglese e tedesco.
- **Test:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Nessuna modifica propria – vedi il [registro comune](CHANGELOG.md).
- **Test:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Aggiunto – Mettere in cache l'intero catalogo Steam, cache in una cartella propria
- **Intero catalogo Steam (opzionale, disattivato per impostazione predefinita):** *Impostazioni → Metti in cache l'intero catalogo Steam* carica l'elenco delle app e il numero di obiettivi di **tutte le app di Steam** (chiave Web API + SteamID64) ed esegue il controllo del profilo Steam («Steam is learning about this game») per ogni gioco con obiettivi – prima i tuoi giochi. Un nuovo gioco è così già noto quando arriva. Salvato, ordinato da 0 a ∞, in `steam_catalog.json`.
- **Aggiornare o ricostruire:** *Aggiorna catalogo* chiede solo le app nuove o modificate (anche automaticamente una volta al giorno); *Ricostruisci catalogo …* elimina, dopo conferma, `steam_catalog.json` e `profile_features_cache.json` e ricomincia da zero. Il primo controllo completo del profilo dura circa due giorni in background (una pagina dello store ogni 2,5 secondi), poi si aggiungono solo i giochi nuovi.
- **Free Packages** riutilizza il numero di obiettivi del catalogo e non lo chiede più a Steam.
- **Cartella cache:** tutte le cache ora stanno in una cartella propria, separate da impostazioni e progressi – predefinita `<cartella dati>\cache`, qualsiasi altra cartella è selezionabile nelle impostazioni. Le cache esistenti vi vengono spostate una volta, nulla viene sovrascritto o ricaricato; gli aggiornamenti non le toccano mai. Entrambi i programmi usano la stessa cartella (chiave `cache_dir` di `config.json`).
- **Test:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Aggiunto – Download nativi Windows ARM64
- **Windows ARM64:** nuovi download per i portatili ARM (es. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. La finestra gira come codice ARM64 nativo invece che nell'emulazione x64 di Windows.
- **La parte Steam resta x64:** Valve fornisce la libreria di Steam (`steam_api64.dll`) solo per x64 e un programma ARM64 non può caricarla. Per questo il piccolo worker per gioco resta x64 e gira nell'emulazione di Windows, proprio come Steam stesso sui portatili ARM. È incluso nel download ARM64 come `steam_worker_x64.exe`.
- **Gli aggiornamenti restano ARM64:** la versione ARM64 si aggiorna solo con file ARM64, la versione x64 non li sceglie mai.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Modificato – Ogni file JSON è leggibile e ordinato
- **Ordinato dalla A alla Z e da 0 a infinito:** ogni file di dati scritto dal programma (impostazioni, elenchi dei giochi completati, controllo del profilo Steam, cache dello store, prezzi …) elenca ora le voci in ordine di lettura: nomi in ordine alfabetico, AppID per valore (9 prima di 10 prima di 100). Un gioco appena controllato viene inserito al suo posto invece di essere aggiunto in fondo.
- **Leggibile ovunque:** tutti i file JSON usano ora il formato leggibile con una voce per riga; nessuno è più una riga infinita. Il file di log resta com'è.
- **L'ordine che ha un significato resta:** gli elenchi il cui ordine conta (regole delle raccolte, ordine di ricerca, cronologie) lo mantengono. Gli elenchi di AppID (elenco esclusioni, AppID aggiuntivi, eccezioni della pausa) vengono salvati ordinati.
- **Uguale in entrambe le app:** Python e Flutter scrivono esattamente lo stesso file. I file esistenti vengono ordinati al prossimo salvataggio.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Aggiunto – Ogni rilascio ha un pacchetto
- **Pacchetti per ogni rilascio:** il workflow *Record a deployment* ora controlla anche che la versione abbia il suo pacchetto su ghcr.io. Se manca, lo crea una volta dal tag di quella versione e lo pubblica. Mancava solo quello della 0.0.3; tutti gli altri rilasci ne avevano già uno.
- **Deployment per ogni rilascio:** tutti i 111 rilasci, da 0.0.3 a 1.1.4, sono ora registrati come deployment GitHub con un link alla loro pagina di rilascio.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Modificato – I file .exe di Windows non sembrano più malware a Microsoft Defender
- **Bootloader proprio:** l'apprendimento automatico di Microsoft Defender ha scambiato il Portable della v1.1.4 per un «trojan»: un falso allarme. La causa è il bootloader PyInstaller già pronto (il piccolo estrattore all'inizio dell'.exe), identico byte per byte in migliaia di malware. Ogni release ora compila il proprio bootloader dai sorgenti e un controllo blocca la release se torna quello standard.
- **Dettagli del file:** ogni .exe di Windows ora indica editore (Rheinwolf), prodotto, versione e copyright (clic destro → *Proprietà* → *Dettagli*).
- **FAQ:** cosa fare quando Defender o un altro antivirus segnala il programma.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Aggiunto – Roadmap completa, ogni rilascio diventa un deployment
- **Roadmap di nuovo completa:** la roadmap nel README (inglese e tutte le 16 traduzioni) elenca di nuovo ogni versione pubblicata, da 0.0.2 a 1.1.4. Un nuovo test garantisce che nessuna versione esca senza la sua riga.
- **Deployment:** ogni rilascio completato viene ora registrato come deployment GitHub (ambiente *release*) con un link alla sua pagina di rilascio, solo quando tutti i file sono caricati. Le versioni precedenti si possono registrare con il nuovo workflow *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Aggiunto – Controllo del profilo Steam: spiegato nelle impostazioni + ricomincia
- **Le impostazioni mostrano il controllo:** sotto *Come il profilo Steam* una riga in tempo reale dice a che punto è (es. *1.514 di 2.600 giochi controllati – in corso, al massimo circa 45 min*; alla fine: quanti contano, quanti Steam esclude, quanti non hanno una pagina nello store), con una spiegazione semplice del perché il numero parte come stima e diventa esatto gioco dopo gioco.
- **Ricomincia il controllo …** (chiede prima) cancella completamente `profile_features_cache.json`, copia di sicurezza compresa, e ricontrolla tutti i giochi – utile se il numero sembra sbagliato o il controllo si è fermato con errori. Un controllo ancora in corso si ferma e non può riscrivere il vecchio file.
- **Corretto – numero del profilo Steam troppo alto:** le scorciatoie «più di 100 obiettivi» e «carte collezionabili Steam» valevano come «conta per il profilo», sbagliato per i giochi più vecchi («18+»: 5.000 obiettivi, «Deuterium Wars»: carte, entrambi esclusi da Steam). Ora si legge la pagina dello store di ogni gioco; le vecchie cache dimenticano una volta le risposte «conta» e le ricontrollano.
- **Test:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Aggiunto – Continua accanto all'orologio + memoria della finestra
- **Cosa fa la X:** *Impostazioni → Extra → Pulsante X della finestra*: chiedi ogni volta, continua accanto all'orologio o esci. La domanda ha *Ricorda la scelta*.
- **Icona accanto all'orologio (area di notifica):** clic sinistro = piccola panoramica nei colori dell'app (Tempo di gioco, Obiettivi, Free Packages con stato, barra di avanzamento, numeri e tempo rimanente), doppio clic = apri finestra, clic destro = menu con lo stato, *Apri finestra*, avvia/ferma Tempo di gioco e Obiettivi, *Esci*. Il tooltip mostra un riepilogo. Opzionale: anche il pulsante Riduci la nasconde lì. Parla direttamente con Windows, senza pacchetti aggiuntivi.
- **Memoria della finestra:** monitor, posizione, dimensione e ingrandita/schermo intero (**F11**) tornano al prossimo avvio. Se quel monitor non c'è più, la finestra si apre sul monitor principale invece che fuori schermo.
- **Avvio automatico *ridotto*** va accanto all'orologio quando l'icona è in uso.
- **Test:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Corretto – *Collega Claude Desktop* con le versioni recenti di Claude Desktop
- **Di nuovo il file giusto:** le versioni recenti di Claude Desktop hanno spostato i dati in `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Il pulsante scriveva ancora nella vecchia cartella, dove resta solo una nota di «trasloco», quindi Claude non vedeva mai il programma. Ora trova la nuova cartella (direttamente o tramite la nota) e scrive lì; dopo il trasloco le vecchie cartelle non vengono toccate.
- **«Collegato» dice il vero:** una vecchia voce in una cartella che Claude non legge più non conta più come collegata.
- 🔒 Sempre e solo file chiamati `claude_desktop_config.json`, in una cartella `Claude` o in una cartella `claude_<id>` direttamente dentro `Claude-Data`. Dalla nota si prende solo il nome della cartella, mai un percorso.
- **Test:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Aggiunto – Assistenti IA (MCP)
- **Assistenti IA (MCP):** Il programma parla **MCP** (Model Context Protocol), lo standard aperto che capiscono Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio e molti altri. Un'unica interfaccia per ogni IA – nessuna ne ha bisogno di una propria.
- *Impostazioni → Assistenti IA (MCP) → Consenti assistenti IA.* Clicca **Collega Claude Desktop** – oppure **Altre app IA…**, scegli la tua app e copia il testo mostrato.
- **Sempre (sola lettura):** stato delle tre modalità con tempo residuo · ricerca nelle grandi liste (migliaia di giochi) per nome, stato, avanzamento, ore o obiettivi mancanti · statistiche di una lista · trovare un gioco ovunque · il registro (segreti filtrati) · eventi (ciclo finito, obiettivo raggiunto, pacchetti aggiunti) · questo manuale in 17 lingue.
- **Solo con *Consenti controllo*:** avviare/fermare Tempo di gioco, Obiettivi e Free Packages · ricaricare la libreria · giochi in contemporanea · avviare/fermare un gioco. Gli obiettivi richiedono inoltre il tuo *sì* in chat: l'IA deve chiedere prima.
- 🔒 Ascolta **solo su 127.0.0.1** – niente nella tua rete o su Internet può raggiungerlo. Richiede una **propria chiave** (non il codice del telefono). 10 chiavi errate lo bloccano per un minuto. *Nuova chiave* scollega le app che usano l'URL; quelle collegate via `--mcp` leggono la chiave da sole. Non consegna mai la chiave Steam Web API, i cookie di accesso, il codice del telefono o il suo segreto. Le righe del registro vengono filtrate.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Aggiunto – Conteggio degli obiettivi come il profilo Steam
- **Due conteggi, ognuno attivabile o disattivabile:** *Intera libreria* somma ogni obiettivo di ogni gioco che possiedi (come prima). *Come il profilo Steam* esclude i giochi la cui pagina del negozio riporta "Steam is learning about this game": Steam non li conta nei numeri di obiettivi e giochi completati del profilo, ecco perché il profilo ne mostrava meno. Entrambi gli interruttori sono nelle Impostazioni accanto a *Sblocco naturale*; *Perché due numeri?* lo spiega nel dettaglio.
- **Come lo scopre l'app:** più di 100 obiettivi o le carte collezionabili di Steam contano sempre; altrimenti la pagina del negozio viene letta una volta (una pagina ogni 2 secondi, così Steam non blocca mai) e memorizzata in `profile_features_cache.json` (condiviso da entrambi i programmi).
- **Test:** 9 nuovi test (`test_profile_features.py`), 579 in totale.

## [1.0.8] – 2026-12-20

### Aggiunto – Obiettivo combinato: giochi a pagamento per prezzo, il resto per tempo di gioco
- **Nuova modalità obiettivo *Combinata*:** i giochi con un prezzo restano attivi fino al loro obiettivo di prezzo all'ora (ad esempio 0,00 €/h), i giochi gratuiti, le licenze gratuite, le app, gli strumenti e i giochi senza prezzo fino al tempo di gioco obiettivo fisso – entrambi in un'unica sessione.
- **Avvio sicuro:** finché i prezzi si caricano non parte nulla; con un tempo obiettivo di 0 girano solo i giochi con un prezzo.
- **Cambiare l'obiettivo durante una sessione:** passare tra tempo fisso, infinito, prezzo all'ora e combinato (o cambiare le ore o l'obiettivo €/h) mentre Playtime è attivo ora chiede prima conferma. Dopo un sì la coda viene ricostruita e i giochi in corso il cui tempo rimanente cambia ripartono subito con il nuovo tempo – il tempo già trascorso conta.
- **Test:** 6 nuovi test (`test_price_target.py`, `test_live_retarget.py`), 570 in totale.

## [1.0.7] – 2026-12-20

### Aggiunto – Tempo rimanente totale per tutte e tre le modalità
- **Un solo orario di fine per tutto:** Una nuova striscia *Tempo rimanente totale (tutte le modalità)* in cima alla panoramica ti dice quanto manca finché Free Packages non ha preso tutto, tutti gli obiettivi sono sbloccati e ogni gioco ha raggiunto le sue ore obiettivo. Le modalità girano in parallelo, quindi non è la somma dei tre ETA ma il momento in cui finisce la modalità più lenta – il *collo di bottiglia*, indicato accanto alla data.
- **Calcolato in parallelo:** i giochi presi arrivano alla velocità misurata di Free Packages, un gioco con obiettivi viene prima sbloccato e poi idlato, Obiettivi e Tempo di gioco mantengono i propri limiti e condividono i 32 posti di Steam. Il tuo ritmo quotidiano trasforma il tempo di esecuzione in una data reale. Se non gira nulla, mostra un'anteprima dei passi di Free Packages spuntati. Passaci sopra col mouse per il calcolo passo per passo.
- **Test:** 13 nuovi test (`test_total_eta.py`, casi condivisi con il programma Flutter), 564 in totale.

## [1.0.6] – 2026-12-20

### Modificato – la pagina Impostazioni sfrutta la larghezza degli schermi grandi
- **Fino a tre colonne:** in una finestra larga (da circa 2100 px, ad es. uno schermo da 32" a schermo intero) la scheda Impostazioni mostra i gruppi su tre colonne, da circa 1300 px su due, sotto su una come prima. La colonna di ogni gruppo è fissa, così nulla salta da una parte all'altra.
- **Le righe vanno a capo invece di essere tagliate:** le file di pulsanti e campi che non entrano più in una colonna più stretta continuano sulla riga successiva, e i testi di aiuto lunghi si adattano alla larghezza della colonna.
- **Test:** 3 nuovi test (`test_settings_layout.py`), 551 in totale.

## [1.0.5] – 2026-12-19

### Corretto – «sessione scaduta» anche se eri connesso
- **Basta falsi «sessione scaduta»:** dopo circa 30 pacchetti in pochi minuti Steam rispondeva ai successivi mandandoli alla sua pagina di accesso, anche se l’accesso era valido (il controllo diceva *connesso* ogni volta). L’app lo prendeva per una sessione scaduta, la rinnovava di continuo e alla fine chiedeva nuovi cookie. Ora controlla l’accesso: connesso ma mandato alla pagina di accesso = limite di attivazioni di Steam, parte la normale attesa e la sessione resta com’è.

### Modificato – Free Packages aggiunge solo pacchetti
- **Niente più pipeline automatica:** *Avvia* in Free Packages ora aggiunge solo pacchetti, con l’attesa (cooldown) e, se attivo, il ciclo continuo che prende i pacchetti successivi dopo l’attesa. Gli interruttori *Ricarica libreria*, *Sblocca obiettivi* e *Accumula tempo di gioco* spariscono: Obiettivi e Tempo di gioco si avviano nelle loro schede e Free Packages non li gestisce più. Le vecchie impostazioni vengono disattivate da sole.
- **Test:** 7 nuovi test (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 in totale.

## [1.0.4] – 2026-12-19

### Corretto – Ogni release contiene esattamente la propria versione
- **La release compila il commit giusto:** ogni passo di build di una release ora prende esattamente il commit che l'ha avviata. Prima prendeva ciò a cui puntava `main` all'avvio, quindi una pull request unita durante la build poteva finire sotto il numero di versione precedente, oppure una versione veniva saltata (v1.0.0 così non ha avuto download).
- **Test:** 3 nuovi test (`test_release_workflow.py`), 541 in totale.

## [1.0.3] – 2026-12-19

### Corretto – i pacchetti vengono aggiunti nell’ordine mostrato dalla lista
- **Prima la parte visibile in alto:** con *ricerca Store: più recenti* e la lista ordinata per obiettivi, l’app prendeva i titoli più nuovi (spesso senza numero di obiettivi noto, quindi molto in basso) mentre la cima della lista restava ferma. Ora prende i pacchetti esattamente nell’ordine mostrato: il primo titolo viene controllato, aggiunto ed esce da *Aperti*, poi sale il successivo.
- **Test:** 3 nuovi test (`test_claim_follows_view.py`), 538 in totale.

## [1.0.2] – 2026-12-19

### Corretto – Salvataggio a prova di crash, entrambi i programmi insieme
- **Niente più file persi o scritti a metà:** ogni file di dati (impostazioni, giochi completati, cronologia dei pacchetti gratuiti, cache, certificato del telecomando …) viene scritto in un file temporaneo con nome univoco, verificato e solo allora sostituito. Un crash, un blackout o un disco pieno mantengono la versione precedente.
- **Riparazione automatica:** l'ultima versione valida resta come `<file>.bak`. Un file danneggiato viene ripristinato all'avvio, quello danneggiato resta come `<file>.corrupt` e il programma te lo segnala.
- **Python e Flutter insieme:** il salvataggio scrive solo le impostazioni cambiate e conserva ciò che l'altro programma ha modificato nel frattempo (stessa impostazione: vince il salvataggio più recente); gli elenchi dei giochi completati vengono uniti.
- **I salvataggi falliti vengono mostrati:** disco pieno o permessi di scrittura mancanti producono ora un messaggio chiaro invece di un errore silenzioso.
- **Più segreti nascosti nel log:** anche il token e il codice di abbinamento del telecomando e la chiave IsThereAnyDeal vengono mascherati.
- **Release solo con test verdi:** una release viene costruita solo dopo che tutti i test Python e Flutter sono stati superati.
- **Documentazione:** introduzione, banner e titoli del README corretti in tutte le 17 lingue; la pagina wiki *Dati e privacy* spiega il salvataggio sicuro.
- **Test:** 35 nuovi test (salvataggio sicuro, compatibilità delle impostazioni con il programma Flutter tramite dati di test comuni, testi dell'interfaccia, AppId dei Setup), 535 in totale.

## [1.0.1] – 2026-12-19

### Modificato – Design Alpha: elenco dei file copiati al posto dell'animazione
- **Setup Design Alpha – elenco file in tempo reale:** nella pagina di installazione il Setup Design Alpha mostra ora ogni file appena copiato, in un elenco che scorre da solo, con un contatore (*123 file copiati*). La cometa rotante è sparita. Il Setup normale non cambia.
- **Test:** test del Setup aggiornati, 500 in totale.

## [1.0.0] – 2026-12-19

### Corretto – L'accesso anticipato non veniva riconosciuto, un cooldown sbagliato
- **L'accesso anticipato viene riconosciuto:** la 0.9.8 scriveva ancora «nessun SubID gratuito» per Idle Medieval Tavern. Il motivo: ogni pagina dello store di Steam contiene una regola di stile che nomina il riquadro d'acquisto, anche quando la pagina non ne ha, e il controllo la scambiava per uno. Ora conta solo un vero riquadro d'acquisto, quindi l'elenco dice *Accesso anticipato senza opzione d'acquisto – non più venduto ai nuovi giocatori*. Quando `/api/appdetails` non sa nulla di un'app (giochi ritirati), viene letta anche la pagina dello store invece di «nessuna pagina dello store per il tuo account».
- **Playtest chiusi:** Gridiron, NightSpawn e pagine simili offrono solo *Richiedi accesso* – l'elenco ora dice *playtest chiuso – solo tramite «Richiedi accesso» nella pagina dello store*.
- **Il limite lo decide Steam, non il nostro contatore:** il contatore interno (circa 30 ogni 90 minuti) stima soltanto il limite di Steam; le aggiunte manuali e l'altra app possono farlo correre avanti (mostrava 32/30 mentre l'aggiunta manuale funzionava ancora). Quando dice «pieno», il pacchetto successivo viene provato comunque: se Steam lo accetta, da lì decide Steam finché non segnala lui stesso il limite – solo allora inizia il cooldown.
- **Test:** 8 nuovi test (`test_store_page_reason_real.py`), 500 in totale.

## [0.9.9] – 2026-12-19

### Modificato – Setup più furbo, nuovo look opzionale
- **Il programma in esecuzione viene chiuso prima:** prima di installare, il Setup di Windows controlla se il programma è in esecuzione dalla sua cartella di installazione e chiede se chiuderlo. Prima lo chiude con delicatezza (come cliccando sulla X, così l'idle si ferma in modo pulito), poi con la forza se dopo 6 secondi è ancora aperto. Le copie Portable altrove continuano a funzionare.
- **Collegamento sul desktop durante l'aggiornamento:** un aggiornamento mostra ora la casella *Mantieni il collegamento sul desktop*, spuntata se il collegamento è sul tuo desktop. Togli la spunta e il collegamento viene eliminato. Il Setup combinato fa lo stesso per entrambi i programmi.
- **Design Alpha:** un Setup aggiuntivo `…-Setup-Design-Alpha.exe` con un nuovo look scuro (immagine di sfondo, pagina di benvenuto, dissolvenza, animazione durante l'installazione). Installa esattamente lo stesso programma.
- **Test:** 5 nuovi test del Setup (`test_combo_installer.py`), 492 in totale; la prova a secco su Windows controlla anche la chiusura e il collegamento.

## [0.9.8] – 2026-12-19

### Modificato – Un motivo chiaro per ogni titolo senza licenza gratuita
- **Motivi chiari invece di «nessun SubID gratuito»:** quando una pagina dello store non offre nulla da aggiungere, l'elenco ora dice perché: *a pagamento (17,49€, -75%)* per giochi solo scontati o con weekend gratuito, *Accesso anticipato senza opzione d'acquisto – non più venduto ai nuovi giocatori*, *ritirato dalla vendita*, *non ancora uscito (in arrivo)*, *free-to-play solo tramite il client Steam* o *nessuna opzione d'acquisto nella pagina – rimosso o non venduto nella tua regione*. I titoli a pagamento finiscono nel gruppo *a pagamento* e vengono ricontrollati dopo una settimana. Le voci saltate in precedenza mantengono il vecchio testo finché non usi *Riprova i saltati*.
- **Test:** 10 nuovi test (`test_no_free_sub_reason.py`), 487 in totale.

## [0.9.7] – 2026-12-19

### Corretto – Contatori durante la ricerca, finestre sul monitor giusto
- **Contatori durante la ricerca:** *Caricati / Totale* mostra il totale di Steam con una *~* finché non sono caricate tutte le pagine (Steam lo stima soltanto), e *aperti* conta solo i titoli già caricati – lo stesso numero della scheda *Aperti*, ad es. *10.530 aperti · ~13.104 non ancora caricati*. Prima i titoli non ancora caricati contavano come aperti (23.634 invece di 10.530). La riga di avanzamento dice *Caricati: 11.600 / ~24.704*.
- **Le finestre si aprono sul monitor giusto:** le finestre aggiuntive (finestra Ricarica, cronologia, pulizia licenze …) e i messaggi si aprono centrati sopra la finestra del programma, sullo stesso monitor. Prima Windows li metteva in alto a sinistra sul monitor principale – con il programma a schermo intero su un secondo monitor sembrava un crash.
- **Test:** 8 nuovi test (`test_dialog_place_and_counts.py`), 477 in totale.

## [0.9.6] – 2026-12-19

### Modificato – Riprova obiettivi protetti
- **Pulsante spostato:** *Riprova protetti* non sta più tra le schede Obiettivi come se fosse un'altra scheda. Compare solo nella scheda *Controllato – protetto*, distanziato e senza numero: *🔁 Riprova ▾* apre un menu con *Tutti i titoli protetti (n)*. Un singolo titolo torna in *Aperti* con clic destro › *🔁 Riprova questo titolo protetto*.
- **Test:** 4 nuovi test (`test_retry_protected_menu.py`), 469 in totale.

## [0.9.5] – 2026-12-19

### Modificato – La cache dei Free Packages è leggibile
- **File di cache leggibili:** `free_cache.json` (ricerca Free Packages) e `appdetails_cache.json` (prezzi, giochi base) ora vengono salvati come un elenco ordinato: rientrato, una voce per riga, invece di un'unica riga infinita. Puoi aprirli in qualsiasi editor di testo e scorrere verso il basso. I file esistenti diventano leggibili al prossimo salvataggio (qualsiasi ricerca o *🔄 Ricarica*). Il programma legge entrambi i formati.
- **Test:** 3 nuovi test (`test_readable_json.py`), 465 in totale.

## [0.9.4] – 2026-12-19

### Aggiunto – Riprova obiettivi protetti, vero ricaricamento dei Free Packages, evidenziazione
- **Riprova protetti:** le schede Obiettivi hanno un nuovo pulsante *🔁 Riprova protetti (n)*, come *Riprova saltati* in Free Packages. Rimanda ogni titolo da *Controllato – protetto* ad *Aperti*, e il prossimo giro Obiettivi lo ricontrolla con l'elenco attuale di Steam. Gli obiettivi che Steam segna come protetti (solo server) restano impossibili da sbloccare con qualsiasi strumento – riprovare aiuta se un gioco è stato aggiornato o qualcosa è andato storto prima.
- **🔄 Ricarica riparte davvero da zero:** una piccola finestra chiede cosa cancellare: cache di ricerca (elenco, totale, numero di obiettivi), cache dei dettagli app (prezzi, giochi base), saltati automatici (a pagamento, gioco base mancante, nessun pacchetto gratis …) e, se vuoi, i tuoi saltati manuali. La scelta viene ricordata. I titoli già aggiunti restano sempre. I contatori ripartono da 0 e crescono di nuovo mentre si scorre tutto lo Store. *⚡ Carica TUTTO* invece tiene tutto e continua solo da dove si era fermata l'ultima ricerca.
- **L'evidenziazione sparisce:** un clic fuori da un elenco (sopra, su un pulsante, in un altro elenco) o su una parte vuota dell'elenco ora toglie la riga evidenziata. Scegliere una voce dal menu del tasto destro la mantiene.
- **Errori di aggiornamento di nuovo visibili:** se il download di un aggiornamento fallisce, la finestra mostra il messaggio d'errore invece di bloccarsi in silenzio.
- **Test:** 12 nuovi test (`test_retry_protected_reload.py`), 462 in totale.

## [0.9.3] – 2026-12-19

### Corretto – Free Packages: giochi base gratuiti, giochi a pagamento, pulsante Riprova
- **Prima il gioco base gratuito:** se un DLC richiede un gioco base a sua volta gratuito (free-to-play o regalo al -100 %), il programma aggiunge prima il gioco base e poi il DLC, invece di saltare il DLC per sempre. Alcuni free-to-play (es. *Simutrans*) si aggiungono solo dal client Steam – il DLC lo segnala e clic destro › *Aggiungi gioco base in Steam (client)* apre la finestra di installazione di Steam (chiudila, il gioco resta in libreria).
- **Gli elementi saltati tornano da soli:** i DLC in attesa di un gioco base tornano in *Aperti* appena possiedi il gioco base.
- **Niente più tentativi su giochi a pagamento:** la ricerca «gratis» di Steam elenca anche giochi in weekend gratuito o prova (es. *Battlefield 6* a 17,49 €). Ora vengono saltati come *A pagamento* prima ancora di cercare una licenza.
- **Pulsante Riprova sistemato:** *Riprova saltati ▾* apre un menu: tutti i pacchetti saltati (tranne quelli già posseduti e saltati a mano) o un tipo di motivo, ciascuno con il numero. Prima riprendeva solo i «rifiutati» e sembrava non fare nulla. Gli «a pagamento» vengono ricontrollati dopo una settimana.
- **Test:** 13 nuovi test (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Corretto – DLC e mod senza il gioco base
- **Gioco base riconosciuto correttamente:** ora vengono controllate anche le mod della community (ad es. *Turok 2: Rok Match*): i dati dello store di Steam non indicano un gioco base per loro, quindi il programma lo legge dalla pagina dello store. Se il servizio app-details di Steam è sovraccarico (circa 200 richieste ogni 5 minuti), viene interrogata la pagina dello store: un DLC non sfugge più.
- **Un HTTP 500 vuoto non è più un «possibile cooldown»:** Steam rifiuta un DLC senza gioco base con un HTTP 500 vuoto. Il programma controlla subito lo store; se manca il gioco base, il pacchetto viene saltato definitivamente (*needs the base game … – Steam refused the claim*) e non conta per l'ipotesi di cooldown. Se Steam invia una propria frase, viene mostrata parola per parola.
- **Saltato resta saltato:** i pacchetti salvati come saltati non ricompaiono più in cima alla scheda *Aperti* con una vecchia etichetta *Errore* dopo *Riprova tutti i rifiutati*. Il riscatto manuale di un singolo pacchetto usa gli stessi controlli.
- **Test:** 13 nuovi test (`test_dlc_base_game.py`), 437 in totale.

## [0.9.1] – 2026-12-19

### Aggiunto – Avvio con il PC e ripresa dopo un riavvio
- **Avvio automatico:** *Impostazioni › Avvia con il PC* aggiunge una voce di accesso per questa edizione (registro di Windows *Run*, cartella autostart di Linux, LaunchAgent di macOS; senza diritti di amministratore). Opzioni: *poi continua l'idle* (attivo) attende che Steam sia in esecuzione più un margine (60 s, regolabile) e riavvia Tempo di gioco e/o Obiettivi se erano attivi prima del riavvio; *ridotto a icona* (attivo). Il pulsante Stop cancella il promemoria (`resume.json`, condiviso dalle due edizioni); chiudere la finestra no, quindi un blackout o un riavvio di Windows Update non interrompe più una lunga sessione.
- **Test:** 13 nuovi test (`test_autostart.py`), 424 in totale.

## [0.9.0] – 2026-12-19

### Documentazione – Wiki completo
- **12 pagine wiki in 17 lingue:** installazione, primi passi, tempo di gioco, obiettivi, Free Packages, strumenti extra, telecomando da telefono, riferimento impostazioni (ogni impostazione con il suo valore predefinito), dati e privacy, FAQ e risoluzione problemi, guida per sviluppatori.
- **Sempre aggiornato:** ogni modifica a una funzione o impostazione aggiorna il wiki nella stessa pull request; un nuovo test (`tests/test_wiki.py`) verifica che ogni pagina esista in tutte le lingue e che i link del wiki funzionino.
- **Nel programma stesso non cambia nulla.**

## [0.8.9] – 2026-12-19

### Corretto – Free Packages prosegue dopo un'interruzione di Internet
- **Niente più errori falsi:** quando cade Internet, i pacchetti non vengono più segnati come falliti («store page network error»). Il programma capisce che Steam non è raggiungibile, mostra «📡 Nessuna connessione 0:12:34» e attende.
- **Riparte da solo:** controlla ogni 10–60 secondi e continua con lo stesso pacchetto appena torna la connessione; il registro dice quando è sparita e quando è tornata. Un'interruzione non conta più come rifiuto di Steam, quindi non può simulare un cooldown né saltare pacchetti validi.
- **Scansione dello Store:** un'interruzione non consuma più i tentativi della scansione: si mette in pausa e riprende da dove si era fermata.
- **Test:** 10 nuovi test (`test_offline_resume.py`), 406 in totale.

## [0.8.8] – 2026-12-19

### Documentazione – Wiki ritirato per ora
- **Arrivato troppo presto:** il wiki della v0.8.7 è stato tolto per il momento, così la v0.8.9 può uscire prima. Torna completo nella v0.9.0.
- **Nel programma stesso non cambia nulla.**

## [0.8.7] – 2026-12-19

### Documentazione – Wiki completo
- **12 pagine wiki in 17 lingue:** installazione, primi passi, tempo di gioco, obiettivi, Free Packages, strumenti extra, telecomando da telefono, riferimento impostazioni (ogni impostazione con il suo valore predefinito), dati e privacy, FAQ e risoluzione problemi, guida per sviluppatori.
- **Sempre aggiornato:** ogni modifica a una funzione o impostazione aggiorna il wiki nella stessa pull request; un nuovo test (`tests/test_wiki.py`) verifica che ogni pagina esista in tutte le lingue e che i link del wiki funzionino.
- **Nel programma stesso non cambia nulla.**

## [0.8.6] – 2026-12-19

### Documentazione – Standard della comunità e wiki
- **File della comunità:** nuovo codice di condotta, guida per contribuire, politica di sicurezza (come segnalare una vulnerabilità in privato), dichiarazione di accessibilità e pagina di supporto – tutti in 17 lingue.
- **Modelli GitHub:** moduli per bug e richieste di funzioni, un link per segnalazioni di sicurezza private e una checklist per le pull request.
- **Wiki:** home, installazione e FAQ in 17 lingue; le pagine sono in `docs/wiki/` e vengono copiate automaticamente nel wiki di GitHub a ogni push.
- **Nel programma non cambia nulla.**

## [0.8.5] – 2026-12-19

### Aggiunto – Dashboard delle statistiche
- **Nuova pagina Statistiche:** titoli, giocati vs. mai avviati, tempo di gioco totale, media e mediana per gioco giocato, un grafico della distribuzione del tempo di gioco e i giochi più giocati. Obiettivi: sbloccati sul totale, giochi perfetti, giochi iniziati e completamento medio.
- **Valore dell'account come SteamDB:** valore della libreria a prezzo normale, prezzo attuale e prezzo più basso di sempre (chiave IsThereAnyDeal), valore dei giochi mai giocati, il tuo prezzo all'ora complessivo, quanti giochi arrotondano già a 0,00 €/h e due elenchi: ore più care e giochi quasi a 0,00 €/h. *Carica prezzi* scarica i prezzi dello store senza chiave API; i prezzi personali vincono sempre.
- **Test:** 6 nuovi test (`test_stats_dashboard.py`), 396 in totale.

## [0.8.4] – 2026-12-19

### Sicurezza – Aggiornamenti e telecomando più sicuri
- **Aggiornamenti verificati:** l'aggiornamento integrato scarica solo da GitHub via HTTPS, controlla il checksum SHA-256 che GitHub pubblica per ogni file e rifiuta un file che non corrisponde, prima che il Setup parta con i diritti di amministratore. I download finiscono in una cartella temporanea nuova e privata e un nome file non può più puntare fuori da essa.
- **Telecomando dal telefono:** le risposte di errore non contengono più il testo interno dell'errore (poteva rivelare nomi di cartelle del PC) e l'elenco dei tentativi con codice errato è limitato, così molti indirizzi non riempiono la memoria.
- **Scansione del codice verificata:** sono stati esaminati tutti i 118 avvisi del code scanning di GitHub (CodeQL). Sono falsi allarmi: i percorsi «non controllati» provengono dalle tue impostazioni, variabili d'ambiente, test e script di build, e i programmi vengono sempre avviati senza shell. L'unico punto da rafforzare è stato corretto: la posizione dell'AppImage Linux è accettata solo se punta davvero a un file `.AppImage`.
- **Test:** 6 nuovi test per il download degli aggiornamenti (checksum errato, host estranei, reindirizzamenti, nomi file non sicuri).

## [0.8.3] – 2026-12-19

### Aggiunto – Obiettivo di idle «prezzo all'ora»
- **Nuovo obiettivo per gioco:** invece di un tempo di gioco fisso, ogni gioco può girare finché il suo prezzo all'ora raggiunge un obiettivo (Impostazioni › Obiettivo). Predefinito 0,00 €: il gioco gira finché prezzo ÷ ore si arrotonda a 0,00 € (sotto 0,005 €), ad es. 0,49 € → 98 h, 1,79 € → 358 h. Un limite massimo facoltativo evita che i giochi costosi richiedano migliaia di ore. I giochi gratuiti e senza prezzo restano esclusi.
- **Quattro fonti di prezzo:** prezzo Steam normale (predefinito), prezzo attuale con saldi, prezzo Steam più basso di sempre (IsThereAnyDeal, serve la tua chiave gratuita; senza, vale il prezzo normale) oppure solo i tuoi prezzi. I prezzi dello store non richiedono chiave API e restano in cache un giorno in `prices_cache.json`.
- **Prezzi personali:** clic destro su un gioco › *Inserisci il mio prezzo* o importa un CSV (`AppID;prezzo` o `nome;prezzo`). Un prezzo personale vince sempre ed è salvato in `own_prices.json`, condiviso dalle due app. La panoramica mostra l'obiettivo di ogni gioco (ad es. 12,3 / 98).
- **Test:** 8 nuovi test (`test_price_target.py`), 384 in totale.

## [0.8.2] – 2026-12-19

### Sicurezza – Certificati da librerie collaudate
- **Niente più crittografia fatta in casa:** chiave e certificato del telecomando da telefono ora li crea il pacchetto `cryptography` (OpenSSL) invece dei nostri calcoli sulla curva.
- **Per te non cambia nulla:** stessi file, i telefoni associati continuano a funzionare, l'impronta cambia solo quando è comunque previsto un nuovo certificato.
- **Avvio dai sorgenti:** `start.bat` / `start.sh` installano `cryptography` da soli se manca; senza, il telecomando funziona senza cifratura e lo segnala nel registro.
- **Test:** test dei certificati riscritti (verificati con OpenSSL), 376 in totale.

## [0.8.1] – 2026-12-19

### Modificato – Stima dei tempi più intelligente (ETA)
- **Free Packages a stadi:** la stima divide l'elenco aperto in riscatti previsti e salti rapidi (appresi dalle tue esecuzioni) e parte dal vero limite di Steam di circa 30 licenze ogni 90 minuti (≈ 20 all'ora) invece dell'impostazione del contatore dell'app. Poi passa alla tua velocità misurata; i giorni recenti contano di più.
- **Ritmo giornaliero:** il programma impara in quali ore gira davvero. L'ora di fine è ora una vera data di calendario invece di «se il PC non dorme mai».
- **Spiegato al passaggio del mouse:** punta una scheda ETA per vedere ogni stadio: pacchetti aperti, riscatti e salti previsti, velocità misurata, tempo puro, il tuo ritmo e un intervallo realistico.
- **Tempo di gioco e obiettivi:** mentre Free Packages è attivo, la scheda mostra anche il tempo includendo i giochi ancora in arrivo. Gli obiettivi imparano il tempo di avvio e i secondi per obiettivo (un minuscolo modello lineare – un neurone artificiale).
- **File di apprendimento condiviso:** entrambi i programmi leggono e scrivono lo stesso `eta_stats.json` (versione 2) e conservano i dati dell'altro.
- **Test:** 5 nuovi test, 376 in totale.

## [0.8.0] – 2026-12-19

### Aggiunto – Riordino facoltativo della libreria, pulizia più furba delle licenze gratuite
- **Riordina raccolte (facoltativo):** un nuovo pulsante nelle Impostazioni crea raccolte Steam aggiuntive secondo le regole spuntate: genere principale nello store, tempo di gioco (mai / meno di 1 h / 1–10 h / oltre 10 h), installato su questo PC, licenze gratuite / app e obiettivi al 100 %. Di default non succede nulla. Le tue raccolte e il tuo ordine non vengono mai toccati: l'app scrive e rimuove solo le raccolte create da lei (riconoscibili da un prefisso). Steam deve essere chiuso, ogni scrittura fa prima un backup e *Ripristina backup* lo rimette.
- **La pulizia delle licenze gratuite sa cosa contiene un pacchetto:** nuove colonne *Tipo* (gioco, demo, DLC, software, altro) e *Obiettivi*, lette dallo store di Steam e memorizzate per 30 giorni, più un filtro per tipo, ad es. solo *Demo*.
- **I giochi con obiettivi sono protetti:** *Proteggi i giochi con obiettivi* è attivo di default. Queste licenze sono in grigio, non si possono selezionare e vengono escluse dalla rimozione: i giochi gratuiti con obiettivi restano, le demo possono sparire.
- **Test:** 12 nuovi test (`test_collections_tidy.py, test_license_cleanup.py`), 371 in totale.

## [0.7.9] – 2026-12-19

### Corretto – Ore dei giochi in esecuzione mostrate troppo alte
- **Ore dei giochi in esecuzione:** mentre un gioco era in idle, la panoramica sommava l'intero tempo di esecuzione al numero di Steam. Ma la libreria viene ricaricata ogni pochi minuti e il numero di Steam contiene già parte della sessione, che veniva quindi contata due volte. Un gioco mostrava ad es. 30,8 / 26 h mentre in realtà ne aveva 25,9, e sembrava che lo stop all'obiettivo non funzionasse. Lo stop è sempre stato corretto (ogni gioco gira solo fino all'obiettivo + 6 min). Ora l'elenco mostra *ore all'avvio + tempo trascorso* (il numero di Steam vince solo se è più alto).
- **Test:** 3 nuovi test (`test_live_hours.py`), 348 in totale.

## [0.7.8] – 2026-12-19

### Aggiunto – Gestore dei salvataggi
- **Salvataggi:** un nuovo pulsante nelle Impostazioni elenca ogni gioco con salvataggi Steam Cloud su questo PC (file, dimensione, ultima modifica). Esegui il backup dei giochi scelti o di tutti come file ZIP in una cartella a tua scelta, conserva i N più recenti per gioco e ripristina qualsiasi backup. Per passare a un altro PC copia la cartella, sceglila lì e ripristina. Entrambe le app usano lo stesso formato ZIP.
- **Ripristino sicuro:** prima di ogni ripristino viene salvato lo stato attuale (queste copie di sicurezza non vengono mai eliminate), i file non presenti nel backup restano dove sono, i percorsi pericolosi in uno ZIP vengono rifiutati e l'app avvisa se Steam è ancora in esecuzione.
- **Corretto:** il pulsante *Apri* accanto alla cartella dei dati mostrava dalla v0.7.6 il testo del pulsante dello spazio su disco.
- **Test:** 12 nuovi test (`test_savegames.py`), 345 in totale.

## [0.7.7] – 2026-12-19

### Sicurezza – Telecomando da telefono cifrato
- **HTTPS con certificato del PC:** il telecomando da telefono ora è cifrato (TLS). Il programma crea il proprio certificato al primo avvio; entrambi i programmi lo condividono (`remote_tls_cert.pem` accanto a `config.json`).
- **Pinning:** il codice QR contiene l'impronta del certificato. L'app accetta solo quel certificato, quindi nessuno sulla stessa Wi-Fi può ascoltare o fingersi il tuo PC. *Impostazioni → Telecomando da telefono* mostra l'impronta.
- **Nuovo certificato – scegli tu:** *mai*, *a ogni avvio* (predefinito) o *ogni X giorni/settimane*. I telefoni associati adottano quello nuovo da soli, protetti da un segreto del QR – senza nuova scansione.
- **Browser:** il telecomando web avvisa una volta per certificato (autofirmato); è normale. La cifratura si può disattivare.
- **Test:** 11 nuovi test, 344 in totale.

## [0.7.6] – 2026-12-19

### Aggiunto – Spazio su disco e installazioni
- **Spazio e installazioni:** un nuovo pulsante nelle Impostazioni apre una finestra con ogni cartella della libreria Steam (spazio libero e barra di riempimento), ogni gioco installato per dimensione con la data dell'ultima partita, e i pulsanti *Apri cartella* e *Disinstalla in Steam* (la disinstallazione la fa Steam).
- **Residui:** cache degli shader e file del Workshop di giochi non più installati, più download abbandonati e cartelle temporanee, con le dimensioni. I residui selezionati finiscono solo nel cestino (Windows, macOS, Linux): mai eliminati per sempre e mai una cartella di gioco.
- **Test:** 7 nuovi test (`test_storage.py`), 333 in totale.

## [0.7.5] – 2026-12-19

### Aggiunto – Lista dei desideri e allarme offerte
- **Lista dei desideri:** un nuovo pulsante *Lista dei desideri …* nella scheda Free Packages mostra la tua lista dei desideri di Steam con i prezzi di oggi, gli sconti e la fine di ogni offerta, con lo sconto maggiore in cima. Il doppio clic apre la pagina del negozio.
- **Allarme offerte:** imposta uno sconto minimo (predefinito 50 %) e/o un prezzo limite e ogni quanto controllare (ore, 0 = spento). Le nuove offerte vengono scritte nel registro una volta per prezzo; quando un'offerta finisce il gioco viene dimenticato, così la successiva viene segnalata di nuovo (`wishlist_alerts.json`). Funziona senza l'accesso di Free Packages: la lista deve essere pubblica o va inserita una chiave Web API.
- **Test:** 8 nuovi test (`test_wishlist.py`), 326 in totale.

## [0.7.4] – 2026-12-19

### Aggiunto – Riscattare molte chiavi Steam in una volta
- **Riscatta chiavi:** un nuovo pulsante *Riscatta chiavi …* nella scheda Free Packages apre una finestra. Incolla qualsiasi testo (mail, pagina di un bundle, elenco): l'app trova ogni chiave Steam e le riscatta una dopo l'altra sul tuo account, a pochi secondi di distanza, con l'accesso di Free Packages.
- Ogni chiave mostra il suo esito (riscattata, già posseduta, non valida, già usata, manca il gioco base, bloccata per regione …). Raggiunto il limite orario di Steam l'app si ferma e il resto resta *in attesa*. Il file di cronologia `keys_redeemed.json` conserva le chiavi solo abbreviate (`ABCDE-*****-*****`).
- **Test:** 8 nuovi test (`test_key_redeem.py`), 318 in totale.

## [0.7.3] – 2026-12-19

### Aggiunto – La steamclient64.dll di Steam
- **La libreria di Steam:** oltre allo `steam_api64.dll` di un gioco, l'app ora può parlare con Steam tramite lo `steamclient64.dll` del client Steam stesso (come Steam Achievement Manager). Corrisponde sempre alla tua versione di Steam e non richiede alcun gioco installato.
- *Automatico* (predefinito) continua a usare lo `steam_api64.dll` di un gioco e passa alla libreria di Steam solo se non ne trova nessuno. *Sempre quella di Steam* (Impostazioni) la usa ogni volta.
- **Test:** 8 nuovi test (`test_steamclient.py`), 310 in totale.

## [0.7.2] – 2026-12-19

### Aggiunto – Pausa quando giochi tu
- **Pausa quando giochi tu:** ogni 10 secondi l'app controlla quali app di Steam sono in esecuzione (registro di Windows, registry.vdf su Linux). Se gira un gioco che l'app non ha avviato, Tempo di gioco, Obiettivi e il farm di carte vanno in pausa: i loro giochi si fermano e quelli interrotti tornano in testa alla coda con il tempo già fatto.
- Circa 20 secondi dopo la chiusura del tuo gioco tutto riparte da solo. Gli strumenti sempre attivi (Wallpaper Engine, SteamVR, redistributable, runtime Linux) non contano; aggiungi altri AppID in *Non conta come giocare*. Attivo di default, disattivabile nelle impostazioni.
- **Test:** 8 nuovi test (`test_play_detect.py`), 302 in totale.

## [0.7.1] – 2026-12-19

### Aggiunto – Farmare le carte collezionabili
- **Farmare le carte collezionabili:** un nuovo pulsante *Carte collezionabili* nella vista Tempo di gioco legge la tua pagina delle medaglie su steamcommunity.com (con l'accesso della scheda Free Packages) ed elenca ogni gioco che ha ancora carte da ottenere, prima quelli con meno carte.
- *Avvia il farm* fa girare fino a N di questi giochi insieme (4 di default), rilegge la pagina delle medaglie ogni pochi minuti (20 di default), ferma i giochi senza carte rimaste e avvia i successivi finché non ne restano più. I giochi esclusi vengono saltati; il farm condivide il limite di 32 giochi di Steam con le altre modalità.
- **Test:** 10 nuovi test (`test_card_farming.py`), 294 in totale.

## [0.7.0] – 2026-12-19

### Aggiunto – Pulizia delle licenze gratuite
- **Pulisci licenze gratuite:** un nuovo pulsante *Pulisci licenze gratuite …* nella scheda Free Packages elenca le licenze gratuite del tuo account Steam che Steam permette di rimuovere – la stessa lista di Steam › Account › Licenze – con ricerca e il filtro *solo quelle riscattate da questa app*.
- Seleziona le righe, conferma, e vengono rimosse una alla volta con una breve pausa. Niente viene rimosso da solo. I pacchetti rimossi non vengono più riscattati da Free Packages né dalla sentinella; riaverne uno è possibile solo finché è ancora gratis.
- **Test:** 6 nuovi test (`test_license_cleanup.py`), 289 in totale.

## [0.6.9] – 2026-12-19

### Aggiunto – Sentinella per i giochi gratis a tempo
- **Sentinella:** una nuova riga nella scheda Free Packages chiede allo Steam Store ogni poche ore (scegli tu ogni quante, 0 = spento) quali giochi a pagamento sono ora scontati del 100 % – gratis per sempre – e riscatta da sola quelli nuovi finché l'app è aperta. I free-to-play restano fuori.
- Rispetta il tuo limite di attivazioni, salta ciò che possiedi, hai già riscattato o saltato, e si limita a segnalare le scoperte se il riscatto automatico è spento o non hai effettuato l'accesso. *Controlla ora* la avvia subito; la riga mostra il prossimo e l'ultimo controllo. Spenta di default; le due app condividono il file free_watch.json.
- **Test:** 7 nuovi test (`test_free_watch.py`), 283 in totale.

## [0.6.8] – 2026-12-19

### Aggiunto – Sblocco naturale degli obiettivi
- **Sblocca in modo naturale:** un nuovo interruttore nelle impostazioni sblocca prima gli obiettivi più comuni – ordinati in base a quanti giocatori nel mondo li hanno – così il tuo profilo si riempie come quello di un giocatore vero e non nell'ordine interno del gioco.
- **Pause casuali:** accanto a *Ritardo* ora c'è un campo *fino a*. Se è maggiore del ritardo, ogni pausa tra due obiettivi ha una durata casuale tra i due valori (es. 5–30 minuti). L'anteprima e la conferma lo indicano. Entrambe le opzioni sono disattivate di default; il comportamento di prima resta uguale.
- **Test:** 4 nuovi test (`test_natural_unlock.py`), 276 in totale.

## [0.6.7] – 2026-12-19

### Aggiunto – Vista obiettivi per gioco (sbloccare o ribloccare singoli obiettivi)
- **Clic destro su un gioco → Mostra obiettivi:** una finestra elenca tutti gli obiettivi di quel gioco con stato, descrizione, la data in cui l'hai sbloccato e quanti giocatori nel mondo lo hanno. Con ricerca e filtro *Tutti / Sbloccati / Bloccati*. I testi arrivano nella lingua del tuo client Steam.
- **Sblocca o riblocca esattamente ciò che selezioni** – con conferma, salvato subito su Steam. Ribloccare (come Steam Achievement Manager) cancella anche la data di sblocco. Gli obiettivi protetti 🔒 (solo il server del gioco può cambiarli) vengono esclusi. Le esecuzioni automatiche continuano a non toccare mai gli obiettivi da sole.
- **Come funziona:** il worker ha due nuove modalità, `--list-achievements` e `--unlock` / `--lock` con i nomi degli obiettivi; Steam mostra il gioco in esecuzione per qualche secondo durante lettura o salvataggio.
- **Test:** 8 nuovi test (`test_achievement_view.py`), 272 in totale.

## [0.6.6] – 2026-12-19

### Aggiunto – Free Packages: solo promozioni gratuite, demo davvero escluse
- **Solo promozioni gratuite (−100 %):** un nuovo filtro esclude i giochi sempre gratuiti (free to play) e tiene solo le promozioni gratuite a tempo limitato, quelle che conservi per sempre dopo l'attivazione. L'app chiede allo Steam Store subito prima dell'attivazione (risposte salvate per una settimana in `appdetails_cache.json`).
- **Demo davvero escluse:** con *Demo* disattivato, le demo che sfuggono alla ricerca di Steam ora vengono riconosciute dai dati del negozio ed escluse anch'esse. Entrambi i filtri nascondono solo i pacchetti senza salvarli come saltati; disattivarli riporta tutto.
- **Test:** 5 nuovi test (`test_cost_filter.py`), 264 in totale.

## [0.6.4] – 2026-12-19

### Sicurezza – Cookie di accesso Steam nel Gestione credenziali di Windows
- **Niente più cookie in chiaro:** su Windows i due cookie Steam per i Free Packages (`sessionid`, `steamLoginSecure`) ora stanno nel Gestione credenziali di Windows (*Pannello di controllo › Gestione credenziali › Credenziali di Windows*, voce `SteamIdleAutomation/FreePackagesCookies`), cifrati con il tuo accesso a Windows. `config.json` contiene solo campi vuoti, quindi una cartella dati copiata o sincronizzata non porta più con sé il tuo accesso Steam.
- **Spostati in automatico:** i cookie lasciati in `config.json` da una versione precedente vengono spostati lì al prossimo avvio e rimossi dal file. I due programmi condividono la voce, basta accedere una volta. Disattivare *Salva cookie* la elimina. macOS e Linux per ora mantengono il comportamento precedente.
- **Test:** 7 nuovi test (`test_credstore.py`), 259 in totale.

## [0.6.3] – 2026-12-19

### Aggiunto – Obiettivi protetti e protezione del rimborso
- **Gli obiettivi protetti vengono saltati:** alcuni obiettivi possono essere assegnati solo dal server del gioco (Steam Achievement Manager li chiama *protetti*). L'app li legge dalla cache locale di Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), non prova più a sbloccarli e considera un gioco finito quando restano solo quelli protetti. L'elenco li mostra come `🔒 n`.
- **Protezione del rimborso:** Steam rimborsa un gioco entro 14 giorni dall'acquisto se è stato giocato meno di 2 ore. I giochi che l'app vede per la prima volta ora restano intatti finché non passano 14 giorni o si arriva a 2 ore, così l'idle non ti fa mai perdere il rimborso. L'app ricorda quando ha visto ogni gioco per la prima volta (`first_seen.json`, condiviso da entrambi i programmi); al primissimo avvio ogni gioco conta come vecchio, quindi nulla viene trattenuto. Le licenze gratuite non contano e avviare un gioco a mano funziona ancora. Impostazione: *Protezione del rimborso* (attiva), giorni e ore regolabili.
- **Test:** 8 nuovi test (`test_refund_protected.py`), 252 in totale.

## [0.6.2] – 2026-12-19

### Aggiunto – Free Packages: controlli prima dell'attivazione
- **Giochi posseduti direttamente dal tuo account Steam:** una sola richiesta a Steam (`/dynamicstore/userdata`) elenca tutte le app e i pacchetti che possiedi, più lista dei desideri e lista degli ignorati. Ciò che hai già non viene più tentato. Impostazione: *Possesso dall'account Steam* (attiva).
- **Controllo preliminare:** prima di un'attivazione l'app chiede allo Steam Store se il pacchetto è un DLC o una colonna sonora di cui non possiedi il gioco base, oppure se non ha una pagina negozio per il tuo account (blocco regionale, rimosso). Questi vengono saltati subito e salvati con il motivo, quindi non consumano nessuna delle ~30 attivazioni ogni 90 minuti. Le risposte restano in memoria una settimana (`appdetails_cache.json`). Impostazione: *Controllo preliminare* (attiva).
- **Nuovi filtri:** *Escludi giochi ignorati* (attivo) e *Solo lista dei desideri* (disattivo). Nascondono solo i pacchetti senza salvarli come saltati; disattivarli riporta tutto.
- **Test:** 9 nuovi test (`test_store_userdata.py`), 244 in totale.

## [0.6.1] – 2026-12-19

### Aggiunto – versioni portable per Linux e macOS
- **AppImage Linux:** ogni release ora contiene `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` e `…-linux-arm64-Portable.AppImage`: un file, `chmod +x`, doppio clic. Non si installa nulla; `.tar.gz` e `.deb` restano come prima.
- **ZIP portable macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` contiene la stessa `SteamIdleAutomation.app` con firma ad hoc del `.dmg`, più una breve nota *First Launch*. Estrai, tienila dove vuoi, avviala (la prima volta: clic destro → *Apri*).
- **Cartella dati accanto all'AppImage:** un'AppImage gira da una cartella temporanea che cambia a ogni avvio. Il programma ora usa come propria la cartella che contiene il file `.AppImage`, quindi *Cartella dati → Accanto al programma* e una `libsteam_api.so` messa lì accanto funzionano.
- **Verificato in ogni pull request:** un nuovo controllo compila e testa l'AppImage (x86_64 + ARM64) e lo ZIP macOS. 4 nuovi test (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Corretto – Free Packages: il vero limite di Steam e messaggi di errore chiari
- **Niente più ciclo di riaccesso:** un HTTP 403 di Steam ora significa *questo pacchetto è bloccato per il tuo account* (blocco regionale o ritirato), non *disconnesso*. Prima un solo pacchetto del genere (ad es. SubID 105502) faceva rinnovare l'accesso migliaia di volte. Inoltre un freno d'emergenza ferma la pipeline dopo 3 rinnovi di sessione in 10 minuti.
- **Il vero limite di Steam:** circa 30 licenze gratuite ogni 90 minuti, non 50 all'ora. L'app conta le proprie attivazioni (condivise dai due programmi) e si mette in pausa da sola prima che Steam rifiuti. Impostazioni: *Limite Steam: attivazioni max.* e *ogni (min)*, 0 = disattivato, liberamente regolabile. Le nuove installazioni partono con 30 / 90; quelle esistenti mantengono 50 / 60 finché non lo cambi.
- **Tutti gli 84 codici di risultato di Steam:** ogni risposta viene prima classificata in base al numero (posseduto, limite, gioco base mancante, non disponibile, temporaneo, account) e la colonna Nota mostra il messaggio di Steam nella lingua dell'app, parola per parola quando Steam invia una pagina di errore. I pacchetti che richiedono un gioco base o sono bloccati per regione vengono saltati subito invece di essere ritentati.
- **Registro più piccolo:** oltre 10 MB il file di registro viene rinominato in `.1` (si conservano al massimo 3 file vecchi).
- **Limiti del registro a scelta (scheda Registro):** dividere il registro a qualsiasi dimensione o mai, conservare quante parti vecchie si vuole (0 = tutte, la più vecchia va per prima). Un avviso spiega che senza divisione nulla viene eliminato automaticamente e solo «Svuota file» libera spazio. «Svuota file» ora elimina anche le parti vecchie; il livello di registro è passato dalle Impostazioni alla scheda Registro.
- **Test:** 21 nuovi test (`test_claim_limits.py`), 231 in totale.

## [0.5.9] – 2026-12-18

### Aggiunto – una casella di ricerca in ogni colonna
- **Ricerca per colonna:** ogni tabella ha ora una riga di caselle di ricerca accanto alle intestazioni: scrivi in *Nome*, *AppID*, *Tempo di gioco*, *Stato* … e restano solo le righe corrispondenti. Più caselle si combinano.
- **Piccolo linguaggio di ricerca:** testo normale (maiuscole e ordine delle parole non contano), `!demo` nasconde i risultati, `>20`, `<5`, `>=`, `<=`, `=` e `5..10` confrontano il primo numero della cella (ore, %, obiettivi), `a | b` trova l'uno o l'altro. *Esc* svuota una casella; le caselle attive sono evidenziate.
- **Dove:** la tabella della libreria (⏱ Tempo di gioco / 🏆 Obiettivi) e la tabella 🎁 Free Packages. I giochi in corso continuano ad aggiornarsi con un filtro attivo; la colonna *#* mantiene la posizione nell'elenco completo.
- **Test:** 10 nuovi test (`test_column_filter.py`), 209 in totale.

## [0.5.8] – 2026-12-18

### Aggiunto – Setup combinato per Windows
- **Un Setup per entrambi i programmi:** il nuovo `SteamIdleAutomation-v…-Combo-Setup.exe` installa Python/Tkinter e Flutter/Dart in un colpo solo. Ogni programma mantiene nome, cartella, voce nel menu Start, disinstallazione e controllo aggiornamenti propri: il Setup combinato esegue solo i due Setup normali uno dopo l'altro, in silenzio.
- **Anche aggiornamento:** se riavviato aggiorna i programmi già installati nella loro cartella e per gli stessi utenti. La pagina *Pronto* mostra cosa succede, ad es. *aggiorna 0.5.7 → 0.5.8* o *nuova installazione*.
- **A scelta:** entrambi sono spuntati; togli la spunta a quello che non vuoi. Icone sul desktop e *Avvia dopo l'installazione* sono facoltative.
- **Ogni Setup è anche l'aggiornamento:** i Setup Python/Tkinter e Flutter/Dart ora riconoscono un'installazione esistente e chiedono solo il necessario: niente più pagine di licenza, cartella, menu Start o attività. Mantengono cartella, collegamenti e modalità di installazione, chiudono il programma in esecuzione e mostrano *Aggiornamento 0.5.7 → 0.5.8* prima di aggiornare sul posto. Impostazioni e progressi restano.
- **Verificato in ogni pull request:** un test Windows crea il Setup combinato con Setup sostitutivi, lo esegue due volte (installazione, aggiornamento) e controlla due programmi separati in due cartelle.

## [0.5.7] – 2026-12-18

### Aggiunto – Telecomando dal telefono
- **Controllo dal telefono:** *Impostazioni → Telecomando dal telefono*. Attivalo, inquadra il codice QR e il browser del telefono mostra la panoramica: avanzamento, tempo rimanente, giochi in corso e avvio/arresto per ⏱ Tempo di gioco, 🏆 Obiettivi e 🎁 Free Packages.
- **Come un'app nella schermata Home:** iPhone *Condividi → Aggiungi alla schermata Home*, Android *Installa app*. Look Steam scuro, inglese e tedesco.
- **Liste e singoli giochi:** Tempo di gioco, Obiettivi e Free Packages con ricerca e filtri; avvia o ferma un gioco con un tocco; cambia il numero di giochi in parallelo; leggi il registro.
- **Notifiche:** esecuzione avviata, finita o fermata, gioco ha raggiunto l'obiettivo, pacchetti aggiunti.
- **Sicuro:** disattivato per impostazione predefinita. Ogni richiesta richiede il codice di 8 caratteri; 10 codici errati bloccano l'indirizzo per un minuto; *Nuovo codice* scollega tutti i telefoni. Gli obiettivi partono solo dopo conferma sul telefono. Fuori casa: Tailscale.
- **Un telecomando per entrambi i programmi:** Python/Tkinter e Flutter/Dart offrono la stessa pagina e la stessa API.
- **Pronto per un'app nativa:** API documentata e versionata (`docs/REMOTE_API.md`) con elenco delle funzionalità, flusso di eventi per le notifiche push e un formato QR leggibile da un'app.
- **Test:** 13 nuovi test (`test_remote_server.py`), 191 in totale.

## [0.5.6] – 2026-12-18

### Corretto – Un solo elenco nell'ordine di avvio e schede per gli obiettivi
- **Nessun gioco nascosto all'avvio:** con un obiettivo di tempo di gioco decidono solo le ore reali di Steam cosa è finito. I giochi in `done.json` di un'esecuzione precedente apparivano aperti ma venivano saltati in silenzio all'avvio (ad es. 30 giochi a 25,x su 26 h).
- **Un elenco, dall'alto in basso:** in ⏱ Tempo di gioco, i giochi in corso, in attesa e aperti condividono un elenco nell'ordine scelto. Un gioco in corso non salta più in un blocco in cima; sta dove lo mettono le sue ore e sale in diretta.
- **Schede obiettivi:** *Tutti / Aperti / Finiti / Verificati – protetti / Saltati* sopra la tabella, come per i Free Packages. Sostituiscono la finestra separata *Mostra elenco*.
- **Free Packages:** il link *Saltati* apre la scheda *Saltati* invece di una finestra separata; *Riprova rifiutati* è accanto alle schede.
- **Test:** 178 in totale.

## [0.5.5] – 2026-12-18

### Aggiunto e corretto – Ordine del tempo di gioco e arresto affidabile all'obiettivo
- **Ordine per ⏱ Tempo di gioco:** nuovo campo *Ordine* sopra la tabella: *meno tempo rimanente prima* (predefinito – partono prima i giochi più vicini all'obiettivo), *più tempo rimanente prima*, *nome A → Z / Z → A* e *casuale* (con *Rimescola*). Ordina allo stesso modo tabella e coda di avvio e viene salvato come `playtime_order`.
- **Giochi in attesa nel vero ordine di avvio:** la tabella li elencava per nome, così i giochi successivi sembravano casuali. Ora il prossimo gioco da avviare è sempre in cima.
- **I nuovi giochi mantengono l'ordine:** i giochi trovati dall'aggiornamento automatico si inseriscono nell'ordine scelto invece di finire in fondo.
- **Mai oltre l'obiettivo:** i giochi in attesa ricevono il tempo di gioco aggiornato a ogni aggiornamento, quindi un gioco che ha accumulato tempo altrove non riparte più con il vecchio tempo rimanente, troppo lungo. I giochi che hanno già raggiunto l'obiettivo vengono scartati e mai avviati.
- **Test:** 12 nuovi test (`test_playtime_order.py`), 175 in totale.

## [0.5.4] – 2026-12-18

### Corretto – l'intera libreria viene di nuovo trovata (oltre 1.500 titoli invece di ~600)
- **Nuovo formato della cache di Steam:** i client Steam recenti non salvano più l'elenco locale delle app in un unico file (`appcache/appinfo.vdf`), ma in 256 piccoli file (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). L'app non conosceva questo formato, non trovava titoli locali e mostrava solo ciò che restituisce la Steam Web API (circa 600 giochi acquistati e giocati). Tornano le licenze gratuite, i free-to-play mai avviati, gli strumenti e i software del client Steam locale.
- I client Steam più vecchi con il file unico continuano a funzionare.
- **Test:** 2 nuovi test, 163 in totale.

## [0.5.3] – 2026-12-18

### Aggiunto – programma autonomo con nome, registro e controllo aggiornamenti propri
- **Nome chiaro ovunque:** titolo della finestra, *App e funzionalità* di Windows, menu Start e collegamento sul desktop riportano *Steam Idle Automation v0.5.3 (Python/Tkinter)*. I vecchi collegamenti «(Python)» vengono sostituiti durante l'aggiornamento.
- **Registro proprio:** questo file. Il programma Flutter/Dart ha il suo (`CHANGELOG-Flutter.md`).
- **Controllo aggiornamenti:** all'avvio l'app cerca una versione più recente e mostra solo le modifiche di questo programma. *Aggiorna ora* scarica e avvia il proprio Setup; le copie portable aprono la pagina di download. Impostazioni: *Cerca una nuova versione all'avvio* e *Cerca aggiornamenti ora*.
- **Nuovi nomi dei file:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Test:** 7 nuovi test (`test_updater.py`), 161 in totale.

## [0.5.2] – 2026-12-16

### Corretto – pacchetti Windows puliti, conteggi reali degli obiettivi e numero di versione corretto
- **Python e Flutter non si sovrascrivono più:** entrambi gli installer usavano lo stesso AppId, cartella e nome del collegamento; installarne uno sostituiva l'altro e il collegamento poteva avviare l'app sbagliata. L'edizione Python ha ora un proprio AppId, cartella e collegamento *Steam Idle Automation (Python)*; l'edizione Flutter si installa come *Steam Idle Automation (Flutter)* e rimuove i resti Python dalla sua cartella.
- **Nomi dei file chiari:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` e `…-Python-Portable.exe`.
- **I conteggi degli obiettivi si caricano per tutta la libreria:** l'app Flutter interrogava Steam gioco per gioco (circa 1.800 richieste insieme); Steam ne limitava la maggior parte e quei giochi restavano *aperto (?)*. Ora chiede 100 giochi per richiesta come l'app Python, ritenta le richieste limitate con pausa e riconosce i giochi senza obiettivi (server dedicati, strumenti).
- **Versione corretta ovunque:** titolo della finestra e barra laterale mostravano *v2.2* / *v2.3* fissi; ora la versione viene da un'unica costante.
- **Test:** 2 nuovi test Flutter (`ach_counts_test.dart`), 43 in totale.

## [0.5.0] – 2026-12-15

### Aggiunto – App Python: ordine dell'elenco, schede di stato e riquadri cliccabili per i Free Packages
- **Ordine dell'elenco** con le stesse 8 scelte dell'app Flutter: obiettivi (più/meno prima), nome A–Z / Z–A, AppID (più recente/più vecchio prima), stato e casuale. Riordina solo ciò che è già caricato – nessuna nuova scansione dello Store.
- **Schede di stato** sopra la tabella Free Packages: *Tutti*, *Aperti*, *Aggiunti* e *Saltati*, ognuna con il proprio numero.
- **Riquadri cliccabili:** *Risultati* mostra tutto, *Aggiunti* passa agli aggiunti, *Tempo residuo* agli aperti.
- **Ordine di scansione dello Store separato** (rilevanza, più recenti, migliori recensioni), salvato come `free_store_sort_by`. Le vecchie impostazioni vengono trasferite automaticamente, così entrambe le app leggono `free_sort_by` allo stesso modo (ordine dell'elenco).
- **Il salvataggio mantiene le impostazioni dell'altra app:** l'app Python non elimina più le chiavi note solo all'app Flutter quando salva `config.json`.
- **Test:** 8 nuovi test (`test_free_view.py`), 154 test Python in totale.

## [0.4.1] – 2026-12-14

### Risolto
- **Click-through sul pulsante Chiudi (X) a schermo intero su Windows 10/11 HiDPI e multi-monitor (`src/steam_idle/app.py`):**
  - Abilitato **Per-Monitor V2 DPI Awareness** nativo di Windows prima di `tk.Tk()` con scalatura pulita di geometria e altezze delle righe (`get_ui_scale()`), eliminando il bug Windows 10/11 per cui cliccare **X** in alto a destra poteva chiudere la finestra massimizzata dietro (es. il browser) e rendendo nitida la UI su schermi 4K.
  - Aggiunti protezione da rientro (`_closing`) e `root.destroy()` differito di 50 ms in `on_close()` così Windows completa `WM_NCLBUTTONUP` prima di chiudere la finestra.

## [0.4.0] – 2026-12-14

### Aggiunto e migliorato
- **Invio in tempo reale da Pacchetti gratuiti a Tempo di gioco e Obiettivi (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Ogni pacchetto riscattato con successo dal thread **🎁 Free Packages** (pipeline continua, sonda anticipata di cooldown o riscatto singolo con clic destro) viene inviato **immediatamente in tempo reale (0 ms)** nelle tabelle, nei contatori e negli ETA di **⏱ Playtime** e **🏆 Achievements**, anche quando sono inattivi senza attendere la cache dell'API Web di Steam.
  - Gli scheduler attivi inseriscono subito il nuovo gioco nelle code live (rispettando l'ordinamento attivo degli Obiettivi), mentre quelli in **⏸ Standby** si risvegliano automaticamente dopo una breve attesa di 2,5 s per la sincronizzazione locale della licenza Steam.
  - `_merge_live_library()` preserva i giochi aggiunti in tempo reale in caso di ritardo dell'API Web di Steam, e le importazioni solo SubID pianificano una riconciliazione in background.

## [0.3.9] – 2026-12-14

### Aggiunto e Migliorato
- **Barra del titolo Windows 10/11 scura anche senza focus (`src/steam_idle/app.py`):** Attributi DWM nativi (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) su finestra principale e dialoghi.
- **Menu a tendina puliti senza evidenziazione blu persistente (`src/steam_idle/app.py`):** Colori di selezione `TCombobox` uniformati e pulizia automatica dopo la scelta.
- **Avvio / aggiunta singola con clic destro in tutte e 3 le modalità (`app.py`, `scheduler.py`):** **⏱ Ore di gioco**, **🏆 Achievement** e **🎁 Free Packages** (*Aggiungi questo pacchetto ora*).

## [0.3.8] – 2026-12-14

### Aggiunto – Prima release stabile multipiattaforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 e ARM64)
- **Supporto completo per macOS Apple Silicon (ARM64) e Linux (x86_64 + ARM64):**
  - **Rilevamento Steamworks multipiattaforma (`steamworks.py`):** individua e valida automaticamente `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2 anche nei bundle `.app`/`.bundle`) e `libsteam_api.so` (Linux ELF64 `x86_64` e `aarch64`).
  - **Cartelle Steam, configurazione, pulizia e login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** supporto macOS (`~/Library/Application Support/Steam`) e Linux (nativo, Flatpak e Snap), riavvio di Steam su macOS/Linux e pulizia POSIX del mini-browser.
  - **Rifinitura UI macOS e Linux (`virtual_table.py`, `app.py`, `start.sh`):** clic destro macOS (`<Button-2>` / `Ctrl+Clic`), scorrimento fluido trackpad & X11, icona PNG e script `start.sh`.
- **Packaging multipiattaforma e CI su 4 OS:** genera `.ico`/`.png`/`.icns` e pubblica **8 asset** a ogni release: Windows (`.exe` portatile e installer), macOS ARM64 (`.dmg`), Linux x86_64 e ARM64 (`.tar.gz` + `install.sh` e `.deb`), ZIP sorgente e pacchetto GHCR.

## [0.3.7] – 2026-12-14

### Corretto
- **Tabella Achievement e coda di avvio ora coincidono 1:1 (nessun salto all'avvio) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - In precedenza i giochi già in `achievements_done.json` con achievement protetti/DLC residui comparivano in cima come **`○ aperto`** prima dell'avvio e venivano poi saltati allo start, facendo cambiare bruscamente la lista.
  - Ora ricevono lo stato dedicato **`✔ verificato (protetto)`** (`ROW_CHECKED`) sotto i veri giochi aperti, così l'ordine in tabella corrisponde esattamente alla coda di avvio.
- **Menu contestuale con clic destro nella tabella (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Clic destro su un gioco verificato/completato in **🏆 Achievement** offre **↻ Ricontrolla achievement** (rimettendolo in coda dal vivo), oltre ad aprire la pagina Steam e copiare l'AppID.

## [0.3.6] – 2026-12-14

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

## [0.3.5] – 2026-12-14

### Corretto
- **I test casuali e di cooldown falliti tornano subito alla posizione originale (niente più righe verdi bloccate) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - In precedenza i test casuali in `run_deep_sanity_probe()` impostavano `CLAIM_CLAIMING` (fissati in cima in verde) senza ripristinare lo stato in caso di errore, accumulando righe bloccate in cima alla lista.
  - Ora i test casuali falliti (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) e le sonde di cooldown in background emettono subito `waiting`, riportando ogni pacchetto esattamente al proprio rango ordinato originale (`○ In attesa`).
  - Risolta una race condition tra thread worker e UI in `_upsert_free_row(..., update_state=False)`, con pulizia automatica di eventuali stati `CLAIM_CHECKING` / `CLAIM_CLAIMING` residui al riavvio post-cooldown o allo stop.
- **Colori di stato più chiari nella tabella Free Packages (`src/steam_idle/app.py`):**
  - **Ambra (`#f0b429`)** identifica ora le richieste in corso (`⏳ Controllo…` / `▶ Aggiunta…`), mentre il **Verde (`#a4d007`)** è riservato solo ai pacchetti **realmente aggiunti** (`✔ Aggiunto`).

## [0.3.4] – 2026-12-14

### Migliorato
- **Test casuale sull'intero catalogo contro blocchi di 3+ pacchetti bloccati (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Prima di dichiarare cooldown dopo 3 rifiuti `HTTP 500` consecutivi, testa fino a **2 nuovi pacchetti casuali da tutta la lista** (se uno riesce, conferma che non c'è cooldown e fa avanzare il salto automatico 3×); anche le sonde di cooldown scelgono pacchetti casuali.

## [0.3.3] – 2026-12-14

### Aggiunto
- **Menu contestuale con clic destro per saltare pacchetti manualmente (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Clic destro su qualsiasi riga di **🎁 Free Packages** per **⏭ Salta pacchetto** (o annulla), aprire la pagina Steam o copiare AppID/SubID; ha effetto immediato anche durante un cooldown e appare come **👤 Saltato manualmente** in **`X saltati ↗`**.

## [0.3.2] – 2026-12-14

### Migliorato
- **Barre di scorrimento sempre visibili, più grandi e ad alto contrasto (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Altezza minima del 10 % del cursore anche con 25.000–100.000+ righe, larghezza permanente ~19 px blu acciaio con linee di presa, layout protetto da ritagli e sostituzione della barra a scomparsa nella scheda **📜 Log**.

## [0.3.1] – 2026-12-14

### Aggiunto
- **Salto automatico dei pacchetti gratuiti non riscattabili dopo 3 rifiuti confermati (`src/steam_idle/freepackages.py`):**
  - Se un singolo pacchetto fallisce 3 volte fuori da un cooldown reale (confermato da un altro riscatto riuscito, es. blocco regionale `HTTP 500`, configurabile in **Impostazioni → Free Packages**), viene saltato automaticamente e i test di cooldown ruotano per evitare blocchi.
- **Link cliccabile «X saltati ↗» sotto «Aggiunti» (`src/steam_idle/app.py`):**
  - Apre l'elenco dettagliato dei pacchetti saltati con motivo, categoria, ricerca, doppio clic sulla pagina Steam e pulsanti **↻ Riprova**.

## [0.3.0] – 2026-12-14

### Aggiunto
- **Log di debug continuo configurabile (`src/steam_idle/debug_log.py`):**
  - **Tre livelli di registrazione** selezionabili in **Impostazioni → Extra** e direttamente nella barra della scheda **📜 Log** (`off` nessun file, `important` predefinito per eventi principali/errori, e `all` con traccia completa di tutti i sottosistemi inclusi `worker --debug`, HTTP, CDP, pool 32 slot e hook per eccezioni).
  - **File unico continuo con righe vuote a ogni riavvio:** Tutti i log vengono accodati a `steam_idle.log` senza mai sovrascrivere, inserendo **3 righe vuote** e un banner di sessione a ogni avvio.
  - **Oscuramento automatico dei segreti** (chiave API, `sessionid`, `steamLoginSecure`) e nuova barra strumenti in **📜 Log** (apri file/cartella, mostra dettagli debug nella finestra, dimensione live, svuota).

## [0.2.9] – 2026-12-14

### Risolto
- **Acquisizione cookie del Mini-Browser con Microsoft Edge su Windows 11 (`src/steam_idle/steam_login.py`):**
  - Risolve l’annullamento prematuro causato dal compat-layer di Edge (`--edge-skip-compat-layer-relaunch`), monitora la finestra via CDP, chiude in modo pulito con `Browser.close` (zero processi orfani) e reindirizza alla home di Steam Store invece di `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Aggiunto
- **Mini-Browser integrato per login Steam e rinnovo automatico 24 h (`src/steam_idle/steam_login.py`):**
  - **Pulsante one-click `🌐 Steam Login`** in **🎁 Free Packages** e **Impostazioni** – basta copiare manualmente `sessionid` e `steamLoginSecure` da F12!
  - Apre un mini-browser pulito (Edge/Chrome/Brave) su `store.steampowered.com/login/` con profilo isolato (`steam_login_profile`), acquisisce e verifica automaticamente i due cookie e si chiude da solo.
  - **Rinnovo automatico notturno 24 h:** Con «Ricordami» attivo, la pipeline rinnova in background (`--headless=new`) i cookie scaduti senza fermarsi. Include pulsante per eliminare il profilo.

## [0.2.7] – 2026-12-14

### Aggiunto
- **Evidenziazione riga al clic e doppio clic per aprire la pagina Steam (`VirtualTable`):**
  - Cliccare una riga in **🎁 Free Packages**, **⏱ Tempo di gioco** o **🏆 Obiettivi** evidenzia l’intera riga (`#2e5c8a`) mantenendo la selezione legata al titolo anche durante scorrimento e riordino live.
  - Doppio clic (o `Invio`) apre direttamente la pagina Steam Store (`/app/<appid>/` o `/sub/<subid>/`).

### Risolto
- **Crash `UnicodeEncodeError: 'charmap'` del worker nell’`.exe` (`entry.py` & `worker.py`):** Forza UTF-8 (`errors="replace"`) su `stdout`/`stderr` così gli obiettivi con caratteri Unicode/emoji non causano più popup di errore.
- **Copertura catalogo Free Packages al 100 %:** Usa l’ordinamento deterministico `Released_DESC` eliminando il 15–35 % di duplicati della ricerca per Rilevanza e aggiorna automaticamente le vecchie cache incomplete.
- **Avviso non bloccante per sessione scaduta di notte e refresh automatico di `sessionid`:** Riesegue `verify_session()` prima di fermarsi e mostra un avviso inline senza bloccare l’interfaccia.

## [0.2.6] – 2026-12-14

### Risolto
- **La scansione di Free Packages non si ferma più dopo poche migliaia di elementi (`src/steam_idle/freepackages.py`):**
  - **Ripresa automatica dopo `HTTP 429` con conto alla rovescia:** Salva subito la cache, rallenta il ritmo in modo adattivo (`0,4 s` base), attende il rate-limit di Steam (`15 s → 30 s → 60 s …`) con conto alla rovescia live e prosegue automaticamente fino al 100 %.
  - **Ripristino da `5xx`, `IncompleteRead` e pagine vuote:** Gestisce `http.client.HTTPException`, ritenta automaticamente errori temporanei di rete/JSON e pagine vuote a metà catalogo senza mai interrompere silenziosamente la scansione.

## [0.2.5] – 2026-12-14

### Aggiunto
- **Aggiornamento automatico (all’avvio e in esecuzione) + Modalità Standby / Pausa per nuovi giochi:**
  - **Libreria aggiornata all’avvio:** Cliccare **▶ Avvia** in **⏱ Tempo di gioco** o **🏆 Obiettivi** ricarica sempre la libreria Steam (incluso lo stato aggiornato degli obiettivi).
  - **Aggiornamento periodico live (`auto_refresh_minutes`, predefinito `3 min`, `0 = disattivo`):** Durante l’esecuzione o in standby aggiorna la libreria in background e accoda subito i nuovi giochi.
  - **Risveglio immediato da Free Packages:** Quando **🎁 Free Packages** riscatta nuovi giochi, un aggiornamento automatico risveglia subito **🏆 Obiettivi** e **⏱ Tempo di gioco**.
  - **Modalità Standby / Pausa (`watch_for_new_games`, attiva di default):** Terminati i giochi aperti, resta in **⏸ Standby** (badge ambra + conto alla rovescia) in attesa di nuovi giochi fino allo **■ Stop** manuale. **Ricarica** funziona anche dal vivo.

## [0.2.4] – 2026-12-14

### Aggiunto
- **Tabelle virtualizzate complete (`src/steam_idle/virtual_table.py`) – TUTTI i pacchetti scorrevoli a 60 FPS:**
  - **🎁 Free Packages:** Rimosso completamente il vecchio limite di 450 righe visibili. Ogni singolo pacchetto caricato e importato (10.000–66.000+ elementi) è ora presente nell’elenco scorrevole – Attivi → tutti In attesa → tutti Aggiunti/Saltati → tutti Già posseduti – con nuova colonna **`#`** e indicatore live dell’intervallo visibile.
  - **⏱ Tempo di gioco e 🏆 Obiettivi:** Anche la tabella della libreria usa ora `VirtualTable`, restando fluida oltre 10.000 titoli.
  - **Cache della proprietà locale:** Le letture di `packageinfo.vdf` restano in cache per 30 s così lo streaming in tempo reale di oltre 66.000 pacchetti non rallenta mai l’interfaccia.

## [0.2.3] – 2026-12-14

### Aggiunto
- **ETA adattiva in tutte e 3 le modalità (`eta.py` + `eta_stats.json`):**
  - **⏱ Tempo di gioco:** Durata residua e data/ora prevista prima e durante l'esecuzione, tenendo conto del pool da 32 slot (o `∞` in modalità infinita).
  - **🏆 Achievement:** Stima basata sugli achievement aperti, sul ritardo impostato e sull'overhead reale appreso (`grezza` → `in apprendimento` → `precisa`).
  - **🎁 Free Packages:** Scheda **ETA** con stima iniziale, protezione contro il picco dei primi 90 s e apprendimento del ritmo su più giorni salvato in `eta_stats.json` + ETA di scansione dal vivo.

## [0.2.2] – 2026-12-13

### Aggiunto
- **Pool condiviso da 32 slot (`SteamSlotPool`) e avvio/arresto indipendenti:** **⏱ Tempo di gioco**, **🏆 Achievement** e **🎁 Free Packages** ora si avviano e fermano separatamente, con avviso in tempo reale a `32 / 32` che eventuali altri giochi reali non registreranno tempo.
- **Ore max per sessione `0 = disattivo` e modalità infinita (`∞`):** Impostando `0` vale solo l'obiettivo ore; con entrambi a `0` continua all'infinito fino a Stop (con avviso chiaro).
- **Streaming live di TUTTI i Free Packages + cache su disco (`free_cache.json`):** Nessun limite a 250 né `x/50`: carica e ordina in tempo reale tutti i pacchetti nella tabella salvando la cache in Documenti.

### Modificato
- **Rimossa la vecchia casella «Sblocca achievement» da Extra:** Tempo di gioco e Achievement sono ora del tutto separati.

## [0.2.1] – 2026-12-13

### Aggiunto
- **Controllo automatico del cooldown (`free_cooldown_probe_enabled`, ogni 60 s predefinito):**
  - Testa periodicamente il primo pacchetto rifiutato durante il limite mobile di 50/ora di Steam per riprendere subito appena si liberano slot invece di attendere 61 minuti.
- **Riavvio dall'inizio senza perdite dopo il cooldown:** Tutti i titoli rifiutati durante il cooldown vengono conservati e ritentati dall'inizio della lista in ordine decrescente di achievement.

### Modificato
- **🎁 Free Packages spostato dentro Panoramica (`⏱` / `🏆` / `🎁`):** Panoramica e filtri di ricerca più compatti; sessione web e opzioni della pipeline spostati in **Impostazioni** (con pulsante rapido **⚙ Session & Pipeline**).

## [0.2.0] – 2026-12-13

### Aggiunto
- **Panoramica live dettagliata in 🎁 Free Packages:** tabella a 6 colonne con colori e motivo/dettaglio, barra di avanzamento e banner di cooldown.
- **Ordine `🏆 Più achievement prima`:** recupera il conteggio esatto degli achievement e ordina in modo decrescente.
- **Pulsante ✔ Testa sessione:** verifica `sessionid` e `steamLoginSecure` su `store.steampowered.com/account/licenses/`.

### Risolto
- **Gestione `CookieJar` reale:** risolve il loop 302 che saltava le pagine dello store Steam e ora rileva ogni `AddFreeLicense(subid)`.
- **Rilevamento cooldown affidabile (50/ora):** riconosce HTTP 429, codici 53/84 e 3 rifiuti consecutivi senza salvare gli errori in `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Aggiunto
- **Scheda 🎁 Free Packages & Pipeline automatica (gira in background senza mai sospendersi come una scheda browser):**
  - Ricerca dettagliata su Steam Store con preset (**TUTTI**, **Tutti senza demo**, **Senza demo + achievement**, **Giochi + achievement**), filtri per tipo, parola chiave e anteprima live.
  - Importazione di liste/script **SteamDB** (`steamdb.info/freepackages/`) saltando i pacchetti già posseduti da `packageinfo.vdf`.
  - Collega **1. Aggiunta Free Packages (limite 50/ora + cooldown automatico) → 2. Ricarica libreria → 3. Achievement → 4. Ore di gioco** con ciclo continuo opzionale; cookie solo in RAM per default.

## [0.1.8] – 2026-12-13

### Aggiunto
- **Pulizia automatica dei residui Steam (`cleanup_steam_leftovers`, attiva per impostazione predefinita):** rimuove al termine di ogni gioco non installato la cartella vuota `steamapps/shadercache/<appid>` (0 file) e la chiave di registro orfana `HKCU\Software\Valve\Steam\Apps\<appid>`, senza mai toccare i giochi installati.
- **Pulsanti di manutenzione nelle Impostazioni:** **🧹 Pulisci ora i residui Steam** e **🔄 Riavvia Steam** (riavvio pulito senza disconnessione per azzerare lo stato temporaneo «installato»).
- Avviso chiaro in dashboard, impostazioni e registro sul fatto che i giochi non installati occupano 0 byte e tornano subito «non installati» riavviando Steam.

### Modificato
- I worker non impostano più `SteamOverlayGameId`, evitando l'aggancio inutile di Steam Overlay.

## [0.1.7] – 2026-12-13

### Aggiunto
- **Chiave API e SteamID64 facoltativi (funziona subito senza configurazione):**
  - Senza chiave Steam Web API, l'app rileva automaticamente l'account attivo da `config/loginusers.vdf` (o `userdata/`), carica la libreria dal client Steam locale e legge gli achievement in cache da `appcache/stats/*.bin` in meno di 1 s.
  - Con chiave API inserita, resta attiva in **modalità ibrida** (Web API + cache locale) per ore cloud complete su tutti i dispositivi e conteggio totale degli achievement.
- Indicatore **Modalità attiva**, finestra **ℹ️ Pro e contro** nelle Impostazioni e tabella comparativa in `README.md`.

### Modificato
- Al primo avvio senza chiave API non viene più forzata la scheda Impostazioni: la libreria locale si carica subito.

## [0.1.6] – 2026-12-13

### Aggiunto
- Impostazione separata **Giochi contemporaneamente (1–32)** per la modalità achievement (`achievements_max_parallel`, predefinito: **1**), del tutto indipendente dal limite del tempo di gioco.
- L'anteprima dal vivo, la finestra di conferma e la scheda **In esecuzione** mostrano ora il limite dedicato agli achievement.

## [0.1.5] – 2026-12-13

### Corretto
- Cliccando su **Avvia (Start)** nella vista **🏆 Achievement** ora si avvia direttamente la modalità achievement (invece di tornare al tempo di gioco) e l'etichetta del pulsante si adatta automaticamente.
- Aggiunta un'anteprima dal vivo in **Impostazioni → Ritmo achievement** per chiarire subito `Max. per gioco (0 = tutti)` e `Intervallo (sec.)`.
- La modalità tempo di gioco con achievement attivi ora salta i giochi senza achievement aperti e gli achievement protetti dal server non bloccano più il completamento.

## [0.1.4] – 2026-12-13

### Aggiunto
- **Panoramica completa degli achievement** accanto a quella delle ore di gioco, commutabile direttamente (**⏱ Tempo di gioco** | **🏆 Achievement**):
  - Mostra tutta la libreria (in esecuzione, con achievement aperti, completati al 100 %, senza achievement, esclusi e filtrati) con `sbloccati / totali`, barra di avanzamento per gioco e stato.
  - Barra di avanzamento globale degli achievement caricata in background tramite l'API batch di Steam (`GetTopAchievementsForGames`), con aggiornamenti in tempo reale a ogni sblocco.
- **Mostra elenco** ora si adatta alla vista attiva (coda delle ore o giochi con achievement aperti).

### Modificato
- **🏆 Solo achievement** ora salta automaticamente i giochi già al 100 % (e quelli con 0 achievement) senza avviare worker inutili e passa automaticamente alla vista **🏆 Achievement**.

## [0.1.3] – 2026-12-13

### Aggiunto
- Ritmo configurabile degli achievement (sia per **Solo achievement** sia per il tempo di gioco):
  - **Max. per gioco** (`--achievements-max`, `0 = tutti`): limita quanti achievement sbloccare per gioco in una sessione; i giochi con achievement ancora bloccati non vengono segnati come completati in `achievements_done.json`.
  - **Intervallo (sec.)** (`--achievements-delay`, `0 = istantaneo`): attende i secondi impostati tra uno sblocco e l'altro chiamando `StoreStats()` dopo ogni singolo achievement per ottenere timestamp separati, con arresto immediato.
- **Cartella dati** condivisa e selezionabile nelle Impostazioni (predefinita: `Documents\Steam Idle Automation`, condivisa tra installer, `.exe` portatile e sorgenti), scegliendo tra **Documenti (condivisa)**, **Accanto al programma (portatile)**, **AppData** e **Cartella personalizzata…** con pulsanti **Sfoglia** e **Apri** e importazione automatica iniziale.

### Modificato
- La scheda Impostazioni è ora scorrevole così Salva e Ripristina restano sempre raggiungibili anche su schermi piccoli o con DPI elevato.

## [0.1.2] – 2026-12-13

### Corretto
- Gli achievement ora funzionano anche con copie di `steam_api64.dll` dell'SDK 1.35–1.49 che non esportano `SteamAPI_SteamUserStats_v011` né `SteamUserStats()`: il wrapper ora ottiene `ISteamUserStats` tramite `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` con la versione ABI esatta rilevata dagli export della DLL.
- `load_stats()` ora attende che lo stato reale degli achievement dell'utente arrivi da Steam (non solo il conteggio), ritenta `StoreStats()` una volta se necessario e salta le vecchissime DLL senza API flat durante la ricerca automatica.

## [0.1.1] – 2026-12-13

### Corretto
- Il workflow di rilascio per Windows ora esegue lo smoke test degli eseguibili tramite `python packaging/build.py --smoke-test` (`subprocess.run`) invece di PowerShell, assicurando il caricamento affidabile del `.exe` portatile e del `Setup.exe` su GitHub Releases.

## [0.1.0] – 2026-12-13

### Aggiunto
- Lettore locale della cache del client Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` e `userdata/<id>/config/localconfig.vdf`): trova licenze gratuite, giochi mai avviati o con pochi minuti e app/strumenti posseduti che la Steam Web API omette, con il tempo di gioco locale reale e i dati sugli achievement.
- Eseguibili Windows pronti all'uso – senza bisogno di installare Python:
  - **Portatile (Portable)** (`SteamIdleAutomation-v0.1.0-portable.exe`): un singolo `.exe` autonomo che salva impostazioni, avanzamento e log nella stessa cartella.
  - **Programma di installazione (Installer)** (`SteamIdleAutomation-v0.1.0-setup.exe`): installer Inno Setup con voce nel menu Start, collegamento opzionale sul desktop, disinstallazione e dati salvati in `%APPDATA%\Steam Idle Automation`.
- Rilevamento automatico di `steam_api64.dll` nei giochi Steam installati (preferendo una DLL moderna a 64 bit con supporto achievement; una DLL copiata manualmente accanto al programma ha comunque la priorità).
- Icona dell'app (`assets/icon.ico`), script di build locale (`packaging/build.py`) e build automatiche per Windows su GitHub Actions.

### Modificato
- Gli eseguibili pacchettizzati avviano i worker in background tramite `--worker` anziché `python -m steam_idle.worker`.
- Il riepilogo della libreria nel log ora conta tutte le app e gli strumenti rilevati localmente, non solo quelli installati.

## [0.0.9] – 2026-12-13

### Aggiunto
- Più fonti: licenze gratuite (`include_free_sub`), titoli non ancora verificati da Valve, tutte le app/strumenti/programmi installati in qualsiasi cartella della libreria Steam e i tuoi AppID.
- Filtri nella panoramica: Giochi, Gratis, App e strumenti, AppID propri, più una ricerca per nome. Vengono avviati solo i titoli che superano i filtri.
- Pulsante 🔄 Ricarica; la libreria si carica automaticamente all'apertura della finestra.

### Modificato
- La panoramica mostra sempre l'intera libreria: tipo, ore (giocate / obiettivo), avanzamento in percentuale e stato (in corso, in attesa, aperto, completato, escluso, filtrato) per ogni titolo. I titoli in corso sono in cima.
- La barra di avanzamento complessiva ora copre l'intera libreria (i titoli esclusi e filtrati non contano).

### Corretto
- Un messaggio di errore durante il caricamento della libreria poteva far chiudere la finestra invece di essere mostrato.

## [0.0.8] – 2026-12-13

### Aggiunto
- Pulsante «🏆 Solo obiettivi»: sblocca tutti gli obiettivi di ogni gioco che ne ha, senza accumulare tempo di gioco. Ogni gioco resta aperto solo pochi secondi, fino al numero impostato in contemporanea. La lista di esclusione resta valida; i giochi senza obiettivi vengono saltati.
- File di avanzamento separato `achievements_done.json`; l'elenco dei completati mostra gli obiettivi sbloccati per gioco e il registro il totale della sessione.
- Opzione del worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Modificato
- «Salta oltre» è ora il **tempo di gioco obiettivo**: ogni gioco gira solo finché supera di poco l'obiettivo (+6 minuti di margine), ad es. 12,5 h giocate e obiettivo 13 h → gira 0,6 h. «Ore per gioco» è ora il limite per una sessione.
- La coda inizia dai giochi più vicini all'obiettivo. L'elenco mostra quanto girerà ogni gioco e la stima del tempo rimanente usa la durata di ciascun gioco.
- Un gioco interrotto dal limite non viene segnato come completato e riprende alla sessione successiva.

## [0.0.6] – 2026-12-13

### Aggiunto
- Panoramica dal vivo: tabella dei giochi in corso con stato, tempo trascorso, tempo rimanente e barra di avanzamento; schede per in corso, in attesa, completati e tempo rimanente totale; barra di avanzamento complessiva; elenchi “Prossimi” e “Completati in questa sessione”.
- Design scuro moderno con schede (Panoramica, Impostazioni, Registro).

### Modificato
- Le impostazioni sono raggruppate e spiegate; il campo AppID di test è chiaramente indicato come solo per il pulsante Test, e la panoramica spiega che Avvia carica automaticamente l'intera libreria.

## [0.0.5] – 2026-12-13

### Aggiunto
- Interfaccia grafica (`start.bat`): campi per chiave API (nascosta), SteamID64, ore per gioco, giochi contemporanei, limite di ore, lista di esclusione, obiettivi e lingua; pulsanti Test, Mostra elenco, Avvia, Ferma e Azzera elenco completati; log in tempo reale e riga di stato.
- Caricamento della libreria tramite `IPlayerService/GetOwnedGames`, inclusi i giochi free-to-play avviati, con messaggi chiari per chiave errata o profilo privato.
- Coda fino a 32 giochi contemporanei che salta i giochi completati, esclusi e molto giocati; progressi salvati in `done.json`, impostazioni in `config.json`.
- Durata totale stimata nella vista elenco.
- Chiusura pulita di tutti i giochi con Ferma e alla chiusura della finestra.
- File di log `steam_idle.log` (interfaccia) e `test_worker.log` (script di test).

## [0.0.4] – 2026-12-13

### Aggiunto
- Processo in background `steam_idle.worker`: si registra su Steam con l'AppID di un gioco tramite `steam_api64.dll` (ctypes), resta attivo per un tempo stabilito e si chiude in modo pulito.
- Supporto per diverse versioni dell'SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 e il vecchio accesso; `RequestCurrentStats` facoltativo).
- Sblocco facoltativo di tutti gli obiettivi (`--achievements`, disattivato per impostazione predefinita).
- Arresto tramite file di stop, controllo del processo padre o Ctrl+C.
- `test_worker.bat`: test con doppio clic con l'AppID 480 (Spacewar) per 2 minuti.
- Test automatici con librerie Steam simulate e un workflow di test.

## [0.0.3] – 2026-12-13

### Corretto
- Il workflow di rilascio ora scarica il codice con git direttamente, perché `actions/checkout` non supporta i repository SHA-256.

## [0.0.2] – 2026-12-13

### Aggiunto
- Struttura del progetto: README, licenza MIT, `.gitignore`, registro delle modifiche.
- Workflow automatico di rilascio e pacchetto (GitHub Actions).
- Guida all'installazione e tabella di marcia.
- Traduzioni di README e registro delle modifiche in 16 lingue (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Aggiunto
- Primo commit: il repository con il suo README.
