# Ore di gioco ⏱

## Il tempo di gioco si compone di blocchi, sulla sua pagina (3.1.7)

Un piano è fatto di blocchi che girano uno dopo l'altro. Ogni blocco dice quali giochi, per quanto e in quale ordine.

- **Quali giochi?** Tutti i giochi / Giochi a pagamento / Giochi gratuiti
- **Per quanto?** Fisso: finché ogni gioco ha … ore / A caso: a ogni gioco le sue ore, da … a … / Ogni gioco … ore, qualunque cosa abbia / Finché il prezzo all'ora è abbastanza basso / Prezzo all'ora, fisso per i giochi senza prezzo / Quanto serve per finire il gioco / Solo pochi minuti, così nessuno resta «mai giocato» / Finché non fermo
- **E poi?** Blocco successivo solo quando tutti hanno finito / Il blocco successivo usa subito i posti liberi

- **Blocchi invece di un lungo elenco di impostazioni:** che cosa gira, per quanto e in quale ordine si sceglie ora direttamente nella pagina Tempo di gioco. Un piano è fatto di blocchi che girano uno dopo l'altro, per esempio: prima i giochi a pagamento fino a 36-384 ore, poi tutti quelli gratuiti fino a 10 ore. Puoi tenere più piani e passare dall'uno all'altro.
- **Ore a caso che sembrano vere:** ogni gioco riceve il suo obiettivo tra due numeri che scegli tu, da 1 minuto a 1 milione di ore. Lo estrae una piccola rete neurale che ha imparato da tempi di gioco reali: la maggior parte dei giochi resta vicina al valore basso, pochi diventano i preferiti. Conosce anche il tempo di gioco abituale di 4.623 giochi. Tutto è dentro il programma, su Internet non si chiede nulla.
- **Nuovo ordine:** prima il più avanzato, in percentuale dell'obiettivo.
- **Le tue impostazioni si spostano da sole:** il primo avvio le trasforma in un piano che fa le stesse cose di prima. Il vecchio file resta accanto come `config.before-plans.json`. Ogni account Steam ha i suoi dadi.
- **Android e iPhone:** gli stessi blocchi si aprono dalla pagina Tempo di gioco dell'app.

## Nascondere singoli giochi in tutti gli elenchi (3.2.2)

- **Lontano dagli occhi:** fai clic destro su un gioco e scegli «Nascondi gioco». Sparisce dagli elenchi e per qualche secondo un clic lo riporta indietro. Una riga sotto l'elenco dice quanti giochi sono nascosti e apre una pagina per nasconderne o mostrarne molti insieme.
- **Continua a girare:** un gioco nascosto accumula ancora ore e conta ancora nei totali. È la differenza rispetto all'elenco delle esclusioni, che ferma un gioco ma continua a mostrarlo.
- **Scegli tu:** nascondere solo in alcuni punti (tempo di gioco e obiettivi; statistiche, rapporti e strumenti; salvataggi, screenshot e Workshop; telefono, voce e IA), mostrare un gioco nascosto mentre è in esecuzione, lasciare del tutto in pace i giochi nascosti o toglierli dai totali. Ogni account Steam ha i propri giochi nascosti.
- **Android e iPhone:** tocca un gioco, poi «Nascondi gioco». La pagina *Elenchi* mostra quanti sono nascosti e ne riporta uno o tutti.

## Come funziona

Per ogni gioco il programma avvia un piccolo processo invisibile, che dice a Steam «sono il gioco 12345» tramite la libreria di Steam – Steam mostra il gioco *in esecuzione* e conta le ore. Il gioco vero non viene mai avviato, non si scarica nulla, il gioco non deve nemmeno essere installato.

Come una giacca su una sedia al bar: il posto risulta occupato anche se nessuno sta mangiando.

## Quali giochi partono?

La coda contiene tutta la tua libreria – giochi acquistati, licenze gratuite, app/strumenti installati e AppID aggiunti a mano – **tranne**:

- i giochi che hanno già raggiunto le **ore obiettivo**,
- i giochi nella **lista di esclusione** (anti-cheat/multigiocatore per impostazione predefinita),
- i giochi ancora **rimborsabili** (protezione rimborso, vedi sotto),
- i giochi saltati con il clic destro.

- **Schede sopra l'elenco del tempo di gioco:** *Tutti*, *Mancanti*, *Completati* e *Saltati*, ognuna con il numero di giochi, proprio come per Obiettivi e Free Packages.
- **Sempre in diretta:** un gioco che raggiunge l'obiettivo passa da solo da *Mancanti* a *Completati*. L'ordine scelto resta, e tempo di gioco e obiettivi ricordano ciascuno la propria scheda.

## Obiettivo e limiti

| Impostazione | Significato |
|---|---|
| Ore obiettivo (`skip_above_hours`) | ogni gioco gira finché ha queste ore (più ~6 minuti di margine), poi si ferma. `0` = nessun obiettivo |
| Ore per gioco (`hours_per_game`) | limite di una sessione, `0` = nessuno |
| Giochi contemporanei (`max_parallel`) | 1–32, predefinito 30 |
| Ordine (`playtime_order`) | meno ore rimanenti prima (predefinito), più rimanenti, nome A–Z / Z–A, casuale |
| Modalità obiettivo (`target_mode`) | `hours` = un obiettivo fisso, `price` = per gioco finché il **prezzo all'ora** raggiunge una soglia (dalla 0.8.3) |

**Prezzo all'ora (0.8.3):** un gioco da 0,49 € gira finché 0,49 € ÷ ore si arrotonda a 0,00 € → 98 h. Un limite massimo (`price_max_hours`) evita che i giochi costosi richiedano migliaia di ore. Fonti di prezzo: prezzo Steam normale, prezzo attuale, prezzo minimo storico (IsThereAnyDeal, chiave gratuita propria) o i tuoi prezzi (clic destro › *Imposta il mio prezzo*, o importazione CSV).

**Combinata (1.0.8):** `target_mode` = `combo` fa girare i giochi con un prezzo fino all'obiettivo di prezzo all'ora e tutto ciò che non ha prezzo (giochi gratuiti, app, strumenti) fino al tempo di gioco obiettivo fisso. Con tempo obiettivo 0 girano solo i giochi con un prezzo.

**Idle per il tempo che serve a finire il gioco (1.6.4, `target_mode` = `beat`):** Ogni gioco resta attivo finché raggiunge il tempo che serve per finirlo: storia, storia con extra o 100 %. Si regola con una percentuale, ore aggiuntive e un limite minimo e massimo. Da IGDB, il database di giochi di Twitch, con la tua chiave gratuita, oppure da te: clic destro su un gioco o importazione CSV. I tuoi tempi vincono sempre. HowLongToBeat non permette ai programmi di leggere i suoi tempi, quindi il menu del clic destro apre solo la sua ricerca nel browser.

**Cambio dal vivo (1.0.8):** i quattro tipi di obiettivo (tempo fisso, infinito con entrambi i valori a 0, prezzo all'ora, combinato) si possono cambiare mentre Playtime è attivo; il programma chiede prima e riavvia solo i giochi in corso il cui tempo rimanente cambia.

## Posti condivisi (tempo di gioco + achievement) (1.6.6)

Il tempo di gioco occupa tutti i posti. Se ci sono giochi con nuovi achievement in attesa, si mettono in pausa i giochi necessari, gli achievement vengono sbloccati e il posto torna libero. Entrambe le modalità devono essere attive.

- **Disattivato di default, tutto regolabile:** numero di posti, quale gioco fa posto (di default il più lontano dall'obiettivo), da quanti giochi in attesa, protezione per i giochi quasi finiti, quando il posto torna indietro e un limite a parte per gli sblocchi lenti. Più giochi achievement insieme prendono in prestito altrettanti posti. I giochi in pausa riprendono per primi (`slot_share*` in `config.json`).
- Se il gioco in attesa è già in esecuzione, usa il proprio posto.
- Tutti i 32 posti sono occupati: un gioco avviato da te non conta tempo. Abbassa il numero o attiva la pausa mentre giochi.

### Il gioco giusto fa posto agli obiettivi (2.2.7)

- **Un gioco quasi finito non aspetta più:** finché il tempo di gioco presta posti agli obiettivi, ora va sempre in pausa il gioco più lontano dal suo traguardo. Dopo un riavvio, per esempio per un aggiornamento, un gioco a cui mancavano pochi minuti poteva aspettare mentre uno con molte ore davanti continuava. Ora i due si scambiano il posto, e il gioco in pausa riprende per primo appena si libera un posto. I giochi avviati a mano tengono il loro posto.
- **Il valore predefinito per tutti:** *Il più lontano dall'obiettivo* è il valore predefinito per il gioco che fa posto, anche nelle nuove installazioni. Se nelle impostazioni hai scelto un altro gioco o un altro ordine, resta così e non viene scambiato nulla.

## Playlist e solo giochi a pagamento (2.0.8)

Una playlist contiene fino a 32 giochi preferiti. Un pulsante li avvia e girano finché non li fermi. Steam non conta più di 32 giochi insieme.

- **Playlist:** metti fino a 32 giochi preferiti in una lista con un nome, premi un pulsante e girano finché non li fermi. Quante liste vuoi; con un clic destro su un gioco lo aggiungi a una.
- **Solo giochi a pagamento:** il tempo di gioco prende allora solo i giochi che hanno un prezzo, su Steam o inserito da te. I giochi gratuiti, i titoli senza prezzo e quelli in prestito dalla famiglia restano fuori.
- **Decidi tu:** invece di girare finché non la fermi, una lista può anche arrivare a un numero di ore per gioco. Ordine, giochi contemporanei e lista di esclusione si regolano per ogni lista. Puoi cambiare mentre i giochi girano.
- **Cosa gira:** *Tutta la libreria* / *Solo giochi a pagamento* / *Playlist* → *Modifica playlist …* → *Avvia adesso*
- **Quanto a lungo:**
  - finché non lo fermi
  - finché ogni gioco ha X h
  - X h per gioco, poi stop
  - obiettivo delle impostazioni
- **Avvia anche i giochi della lista di esclusione:** Attenzione: quella lista contiene giochi online con anti-cheat, come Counter-Strike 2. Restano fuori se non decidi diversamente.

## Giochi gratuiti e a pagamento uno dopo l'altro, e scegli tu il primo elenco (3.0.3)

- **Due tabelle, una sopra l'altra:** in «Cosa gira» ora ci sono «Prima i gratuiti, poi quelli a pagamento» e «Prima quelli a pagamento, poi i gratuiti». Ogni tipo ha la propria tabella e non si mescolano mai. Quella in basso parte solo quando quella in alto ha finito. L'ordine scelto, per esempio prima il più vicino all'obiettivo, vale in ogni tabella.
- **Un solo tipo:** «Solo giochi gratuiti» è nuovo, accanto a «Solo giochi a pagamento».
- **Avviare ogni gioco per pochi minuti:** nessun gioco resta «mai giocato». Ognuno gira finché ha 5 minuti, poi tocca al successivo. I minuti li imposti tu (da 1 a 600) in Impostazioni → Tempo di gioco, e funziona anche solo per i gratuiti o quelli a pagamento, o un tipo dopo l'altro.
- **Subito l'elenco giusto:** Impostazioni → Generale → «Primo elenco di una vista» decide quale scheda è selezionata quando passi a tempo di gioco, achievement o pacchetti gratuiti. All'inizio è «Tutti», con «Aperti» non devi più cambiare. Ogni vista può essere diversa e l'app del telefono la segue.
- **Le tue regole:** scegli dove vanno i giochi senza prezzo e quelli presi in prestito dalla famiglia, e se la tabella in basso può usare i posti lasciati liberi da quella in alto. La linea tra le tabelle si può trascinare.

## A cosa gioco oggi? (2.8.0)

Il dado sceglie qualcosa dalla tua libreria, così per una volta giochi invece di accumulare solo ore. Decidi tu cosa può uscire.

- **Decide il dado:** il nuovo pulsante della pagina Tempo di gioco estrae a caso da uno a sei giochi e mostra immagine, ore, durata e recensioni. Da lì giochi o installi, apri la pagina del negozio, avvii l'idle o lo metti in una playlist. «Mai più» tiene fuori un gioco per sempre.
- **Conta solo il gioco vero:** il tempo accumulato da questo programma viene tolto. Un gioco con 100 ore di idle che non hai mai visto resta quindi «mai giocato davvero».
- **Il dado lo trucchi tu:** giochi nuovi, iniziati o dimenticati, da solo o insieme, genere, durata, recensioni, installato o no. In «Avanzate» trovi cosa esce più spesso, per quanto una proposta non si ripete e condizioni personali come nelle regole delle collezioni.
- **Buono a sapersi:** le durate richiedono la tua chiave IGDB gratuita. I giochi senza dati partecipano solo su richiesta. Si possono togliere solo le sessioni registrate da questo programma, non quelle di altri strumenti.

## Modalità autodistruzione (2.6.6)

- **Tutta la libreria in un colpo solo, per davvero:** *Tempo di gioco → Cosa gira → Modalità autodistruzione*, o il pulsante rosso nella prima pagina dell’app per telefono. Un avviso rosso fuoco mostra quanti giochi sono nel tuo caso, e «Avvia» resta bloccato per almeno 120 secondi, sul PC e sul telefono. Il tempo lo misura il PC stesso.
- **Un registro che sopravvive al crash:** ogni riga finisce subito sul disco: ogni gioco avviato e, ogni secondo, memoria, processore e handle. Dopo un crash l’app mostra quanto ha resistito il PC, quanti giochi giravano e quale è stato l’ultimo.
- **La rete di sicurezza:** prima dell’avvio l’app copia impostazioni, liste e database. «Ferma tutto» funziona sempre, anche dal telefono. La modalità non parte e non riprende mai da sola dopo un crash, un riavvio o un aggiornamento, e non sblocca obiettivi.
- Questa non è una simulazione. Forse il tempo di gioco verrà salvato, ma il PC può bloccarsi o andare in schermata blu. Salva tutto e chiudi gli altri programmi PRIMA di avviare. È noto che Steam conta 32 giochi insieme. Che ne conti di più non è dimostrato. I giochi esclusi, in prestito o ancora rimborsabili restano fuori.

### Modalità autodistruzione: i giochi installati davvero, e nessun telefono può avviarla (3.0.2)

- **Ora anche davvero:** in «Tipo di autodistruzione» scegli cosa parte: «Tutta la libreria in idle» (come prima), «Tutti i giochi installati, davvero» o «Entrambi: installati davvero, il resto in idle». I giochi veri si aprono con finestre, grafica e audio. Fermando vengono chiusi, se serve con la forza: i progressi non salvati vanno persi.
- **Nessun telefono può avviarla, nemmeno uno admin:** è così di fabbrica. Al posto dell'avviso rosso il telefono mostra una pagina verde: «Fiuu, che fortuna! Non puoi avviare questa modalità da lontano. Il tuo PC vive ancora.» Solo il PC può consentirlo, con «I telefoni possono avviare questa modalità». Fermare funziona sempre.
- **Se lo consenti, avvisano entrambi:** l'avviso rosso sul telefono resta com'era. Anche il PC lo mostra, con il nome del telefono, il timer e un pulsante «Disinnesca».
- "Davvero" significa: Steam avvia il gioco come se avessi cliccato Gioca. Restano fuori programmi, strumenti, giochi da aggiornare e tutto ciò che le protezioni escludono. I giochi che usano un altro launcher potresti doverli chiudere tu.

## Avvii tu un 33º gioco (1.9.9)

- **Avvii tu un 33º gioco:** Steam conta al massimo 32 giochi alla volta. Se l'idle li occupa tutti e ne avvii un altro, ora ti avvisano una notifica di Windows, l'app del telefono e il registro, perché il tuo gioco potrebbe non ricevere tempo di gioco.
- **Fare posto (facoltativo):** se vuoi, il gioco in idle più lontano dal suo obiettivo fa posto. Conserva le sue ore e riprende appena chiudi il tuo gioco. Quale gioco si ferma, da quanti giochi in poi, quanto presto e quanto spesso vieni avvisato: tutto regolabile.
- Steam conta al massimo 32 giochi alla volta, quindi il tuo gioco potrebbe non ricevere tempo di gioco. Con i giochi a schermo intero Windows può trattenere i messaggi; li trovi nel centro notifiche.
- «Metti in pausa mentre gioco io» è attivo: in quel caso si fermano comunque tutti i giochi in idle.

### Restano 32 giochi quando ne avvii uno tu (2.1.7)

- **Il posto si libera da solo:** se avvii un gioco mentre tutti i 32 posti sono occupati, il gioco in idle più lontano dal suo obiettivo ora fa posto da solo, di solito in pochi secondi. Il tuo gioco e quelli in idle sono di nuovo 32 in tutto, e l'elenco lo mostra. Quando chiudi il tuo gioco, quello in idle riprende con le sue ore. Se «Metti in pausa mentre gioco io» è attivo, si fermano come prima tutti i giochi in idle.
- **Le tue impostazioni si aggiornano:** finora il programma si limitava ad avvisarti, a meno che tu non l'avessi cambiato. Al primo avvio ogni installazione passa una sola volta a fare posto. Se preferisci solo il messaggio, scegli *Solo avvisarmi* nelle impostazioni; la scelta poi resta.
- **Niente 33 dopo un aggiornamento:** dopo il riavvio per un aggiornamento, il tempo di gioco dava a un altro gioco il posto di un gioco per obiettivi ancora in corso, e per un po' ne giravano 33. I giochi che continuano durante un aggiornamento ora tengono il loro posto.

## Giochi della famiglia di Steam (1.6.9)

- **Vedere di chi è un gioco:** i giochi che la tua famiglia di Steam ti presta compaiono ora nella libreria con il proprietario. Una tabella mostra quanto ciascuno possiede, condivide e prende in prestito, e quali tuoi giochi la famiglia non può usare e perché.
- **L’idle dei giochi in prestito è spento di base:** un gioco in prestito in esecuzione occupa una copia della famiglia. Una volta attivato, il programma lascia in pace i giochi usati da altri negli ultimi 14 giorni, a meno che una copia sia libera. Giorni, copie, giochi contemporanei e membri esclusi sono regolabili, e gli achievement hanno un interruttore proprio (`family_*` in `config.json`).
- **Comportamento cambiato:** finora i giochi in prestito installati venivano eseguiti senza che si notasse. Ora aspettano il tuo permesso. Avviare a mano un singolo gioco funziona sempre.
- **Sola lettura:** il programma non invita e non rimuove nessuno e non approva nulla. Serve l’accesso a Steam, e Steam non dice chi sta giocando in questo momento. Finora provato solo con risposte simulate, non con una famiglia vera.
- Achievement e tempo di gioco valgono per il tuo account, non per il proprietario. Evita i giochi multigiocatore con anti-cheat: un ban colpisce anche il proprietario.
- Contano le copie: se la famiglia ne possiede più di quante altri ne abbiano usate di recente, una è libera e il gioco può partire.

## Durante l'esecuzione

- La lista mostra ogni gioco con *ore attuali / obiettivo*, tempo rimanente e stato (in corso, in attesa, finito).
- **Aggiornamento automatico** (ogni 3 minuti per impostazione predefinita): ricarica la libreria, i nuovi giochi si aggiungono da soli.
- **Attesa:** quando tutto è finito, il programma aspetta nuovi giochi invece di terminare (`watch_for_new_games`).
- **Pausa mentre giochi** (0.7.2): se avvii tu un gioco vero, l'idle si mette in pausa e poi riprende.
- **Gioco su un altro dispositivo** (1.5.2): L'idle va in pausa quando un gioco è in esecuzione sul tuo Steam Deck, portatile o secondo PC e riprende due minuti dopo la chiusura. I giochi in idle di questo programma non contano mai, anche se Steam li mostra come «in gioco».
- **Clic destro** su un gioco: avvia solo questo, salta, apri la pagina del negozio, copia l'AppID, imposta un prezzo.

## Allarme: controlla il tempo di gioco (1.9.4)

- **Se ne accorge da sola:** ogni 10 minuti l'app chiede a Steam le sue ore. Avvisa se per due ore non si aggiunge nulla con i giochi attivi, se singoli giochi restano a secco o se la differenza con Steam supera le 3 ore. Il messaggio arriva nel registro, sul PC e sul telefono, poi segue il cessato allarme.
- **Quasi nessun falso allarme:** Steam spesso aggiorna in ritardo. Perciò conta solo il vero tempo di esecuzione, servono più controlli sospetti di fila, una pausa, un PC in sospensione o le mancate risposte di Steam fanno ripartire l'attesa, e l'app impara quanto tarda di solito Steam.
- **Decidi tu:** tutti i limiti sono nelle impostazioni sotto «Allarme». Serve la chiave Steam Web API; i giochi in prestito dalla famiglia non si possono controllare.

### Allarme: quanto manca, perché e come rimediare (2.8.6)

- **Basta con «qualcosa non va»:** l'allarme nomina ogni gioco interessato, con le ore nell'app, le ore su Steam, lo scarto tra le due e il momento da cui Steam non conta più. Sotto c'è la causa probabile, per esempio un'interruzione di internet con gli orari, sul PC e sul telefono.
- **Riparare con un tocco:** «Riavvia il gioco» chiude il gioco, lo riavvia e recupera il tempo mancante. Con «Ripara da sola» l'app lo fa da sola, al massimo due volte per gioco; poi dice cos'altro può aiutare. Entrambe le cose si possono disattivare, e la pagina mostra che cosa è stato riparato e se Steam conta di nuovo.
- **Allarme anticipato:** un aggiornamento dell'app non fa più ripartire l'attesa da capo. Per un gioco già terminato bastano 30 minuti mancanti per un avviso invece di tre ore. Entrambi i limiti sono nelle impostazioni.

## Internet assente: continuare, poi confrontare (2.5.1)

- **Mantiene la calma:** Quando internet cade, l'app se ne accorge invece di lamentarsi. Giochi e achievement continuano, solo Free Packages aspetta. Una volta al minuto (regolabile, 1–60) controlla se internet è tornato.
- **Lista di controllo dopo:** Quando il PC è di nuovo online, l'app confronta con Steam se tempo di gioco e achievement sono arrivati e recupera ciò che manca. Misura invece di promettere: Valve documenta che gli achievement vengono inviati più tardi, ma non dice nulla sul tempo di gioco.
- **Pannello sul telefono:** Alla prossima apertura dell'app per telefono compare una sola volta un pannello: per quanto tempo il PC è mancato, che cosa ha continuato e che cosa è arrivato. Un messaggio avvisa quando il PC è tornato e com'è finito il confronto.
- **Falso allarme eliminato:** Durante un'interruzione l'app scambiava la propria connessione di prova per un gioco avviato da te («Spacewar») e riavviava un altro gioco ogni minuto.

### Spuntare le interruzioni di internet, rivederle dopo e vedere tutti gli indirizzi IP (2.8.5)

- **Spuntato, quindi sparito:** l'avviso di un'interruzione ha un pulsante «Segna come letto». Poi sparisce dalla panoramica, sul PC e su ogni telefono. Prima restava per un giorno intero.
- **Cronologia delle interruzioni:** il PC annota quando mancava internet, per quanto tempo e se poi è arrivato tutto a Steam. PC e telefono la mostrano in «Internet e indirizzi IP», con il numero, la durata totale e la più lunga. Quanto conservarla, se contano quelle brevi e se scriverla lo decidi tu (*Impostazioni → Cache*).
- **Quale dispositivo ha quale IP:** la stessa pagina elenca gli indirizzi del PC e dei tuoi telefoni: rete di casa, rete mobile, VPN e l'indirizzo visto da internet con il suo paese. Un tocco lo copia. L'indirizzo su internet viene da Cloudflare; si può disattivare.

## Protezione

- **Protezione rimborso** (0.6.3): i giochi comprati da meno di 14 giorni **e** giocati meno di 2 ore non vengono toccati, così non perdi mai il diritto al rimborso.
- **Lista di esclusione:** i giochi con anti-cheat non vengono mai avviati.
- Steam consente 32 giochi contemporanei per account; il programma non li supera mai.

## Sospensione del PC (2.7.9)

Il PC non va in sospensione da solo finché qualcosa è in corso. Quando tutto è finito, può andare a dormire se vuoi.

- **Basta colpi di sonno:** finché girano tempo di gioco, obiettivi, pacchetti gratuiti o carte, il PC non va in sospensione da solo. Lo schermo può comunque spegnersi e, appena il lavoro finisce, il PC può dormire come al solito. A batteria è disattivato.
- **Conta anche una vendita (3.2.8):** mentre il tuo inventario viene messo in vendita sul mercato, il PC non si addormenta e non si spegne.
- **E poi, se vuoi, luci spente:** quando tutto è finito, il PC può sospendersi, ibernarsi o spegnersi. Disattivato in partenza (*Impostazioni → Sospensione del PC*); dopo una volta si disattiva da solo, a meno che tu non lo voglia sempre.
- **Non si perde nulla:** prima nessuno deve toccare mouse e tastiera per 10 minuti, poi una finestra davanti a tutto conta 2 minuti: annulla, più tardi o adesso. Nessun programma viene chiuso a forza; con lavoro non salvato Windows chiede e il PC resta acceso.
- **Rispettoso:** aspetta mentre giochi, mentre un altro programma tiene attivo il PC (film, download) e, se vuoi, certe ore. Ciò che fermi tu non conta come finito. Anche «Ferma tutto» sul telefono lo annulla.
- **Buono a sapersi:** chiudere il coperchio o sospendere a mano funziona sempre. Su Linux lo spegnimento va solo con GNOME e KDE, perché gli altri desktop non chiedono prima ai programmi aperti; macOS non ha l'ibernazione.

## Invisibile agli amici (3.2.9)

- Mentre i giochi girano, Steam ti mostra offline agli amici. Poi torna il tuo stato precedente. Il profilo non cambia: le ore e i giochi recenti restano visibili lì, secondo le tue impostazioni di privacy.
- **Nascosto prima che parta il primo gioco:** prima cambia il tuo stato, poi partono i giochi. Dopo l'ultimo gioco torna il tuo stato di prima, anche se nel frattempo il programma si è bloccato o è stato chiuso.
- **Disattivato finché non lo attivi:** *Impostazioni → Invisibile agli amici*. Scegli invisibile o offline, lo stato successivo, per quali modalità e tra quali ore. Uno stato cambiato da te resta com'è.
- «Come prima» funziona solo se Steam comunica il tuo stato al programma. Altrimenti non viene nascosto nulla e il registro lo dice. Uno stato fisso funziona sempre.
- **Anche su Android e iPhone:** le pagine del tempo di gioco e degli achievement mostrano se sei nascosto, e «Mostrami ora» o «Nascondimi di nuovo» lo cambia per questa sessione. Tutte le impostazioni ci sono anche sul telefono.
- Altrimenti il primo gioco aspetta al massimo 12 secondi e parte anche se Steam non collabora. (*Avviare i giochi solo quando sono nascosto*)

## Prezzi pagati (3.3.0)

- Legge la tua cronologia acquisti di Steam, così il prezzo all'ora conta con quanto hai pagato davvero. Serve l'accesso web (sessionid e steamLoginSecure). Il programma legge soltanto: non compra e non restituisce nulla, e l'elenco resta su questo PC.
- **Il prezzo all'ora conta finalmente con i tuoi soldi:** scegli «Quanto ho pagato davvero (cronologia acquisti)» come fonte dei prezzi, e l'obiettivo e le statistiche usano quello che hai pagato in saldo invece del prezzo pieno. Se il programma non riconosce un nome, gli dici una volta di quale gioco si tratta.
- Steam mostra solo il totale di un carrello. Il programma lo ripartisce e segna questi prezzi come stima (≈).
- **I rimborsi sott'occhio:** Steam riprende un gioco entro 14 giorni e con meno di 2 ore di gioco. L'elenco mostra l'ultimo giorno, e il programma ti avvisa prima che passi o quando un gioco così costa molto meno. Decidi e fai clic tu su Steam.
- **Anche su Android e iPhone:** la pagina «Prezzi pagati» nella libreria mostra totali, acquisti e scadenze, con ricerca e filtri. La vedono solo i telefoni amministratore finché non scegli altro sul PC, e il telefono non conserva nulla.

## Quanto costa l'idle in elettricità (3.0.9)

- **Un importo semplice invece di una sensazione:** la pagina delle statistiche sul PC e quella del tempo di gioco sul telefono mostrano quanto costa l'idle oggi, in 7 giorni, questo mese, quest'anno e in totale. Contano anche le ore già registrate. Molti giochi insieme restano un solo PC, quindi la sua corrente si conta una volta sola.
- **Una stima, e c'è scritto:** il programma non può misurare il consumo. Parte da valori tipici (60 W, 0,373 € per kWh) e lo dice finché non inserisci i tuoi. Se cambi un valore, il passato viene ricalcolato.
- **Se il PC è acceso comunque:** allora contano solo i pochi watt in più dell'idle, sempre o nelle ore e nei giorni che scegli. È possibile un secondo prezzo per la tariffa notturna, e ci sono 30 valute.

## Un solo pulsante ferma tutto (1.9.7)

- **Ferma tutto:** termina con un clic tutto ciò che è in corso: giochi, achievement, Free Packages, carte collezionabili, ricerche e download. Il programma resta aperto e gli avvii automatici restano fermi finché non avvii qualcosa tu.
- **Ferma tutto ed esci:** termina tutto in modo pulito, salva e poi chiude davvero il programma, con tutto ciò che è in background. A differenza della X, non finisce mai semplicemente accanto all'orologio.
- **Scegli tu:** che cosa viene fermato, se chiedere prima, per quanto tempo restano fermi gli avvii automatici e quanto tempo hanno i giochi per chiudersi. I due pulsanti sono anche nel menu dell'icona accanto all'orologio.

## 🏆 Cacciatore di classifica (1.9.5)

- **Tempo di gioco totale con conto alla rovescia in diretta:** la pagina delle statistiche somma offline le ore di tutta la tua libreria e conta al secondo quanto manca al prossimo obiettivo: 10.000, 20.000, 50.000 … oppure uno ogni 2.000 ore, come preferisci. Il conto alla rovescia avanza solo mentre i giochi sono in esecuzione.
- **Il tuo ritmo reale:** il programma misura quante ore al giorno si accumulano davvero invece di supporre 32 giochi giorno e notte. Se il tuo obiettivo di tempo di gioco viene raggiunto prima della prossima tappa, te lo dice. C'è anche un titolo, da “Nuovo arrivato” a “Signore degli orologi”.
- **La tua posizione su Steam Ladder (2.1.2):** con la tua chiave Steam Ladder vedi anche la tua posizione nel mondo, nella regione e nel paese, e chi supererai dopo e quando. Senza chiave tutto il resto funziona allo stesso modo. La chiave viene dal tuo account su steamladder.com, viene salvata cifrata e non va da nessun'altra parte. Da solo il programma chiede ogni 10 minuti (regolabile, 3.0.0), più spesso solo con il pulsante, e accanto ai numeri c'è un link a steamladder.com.
- **Cacciatore di classifiche: ogni prossimo posto, anche molto sotto la top 100 (2.9.2):** Progressi ogni giorno: l'app ricorda il tuo posto su Steam Ladder a ogni controllo. Accanto a paese, regione e mondo vedi quanti posti hai guadagnato dal giorno prima (o da una settimana, un mese, il primissimo controllo). I prossimi posti: una tabella mostra i posti subito sopra il tuo, quante ore richiedono e quando ci arriverai all'incirca. Passi, numero di righe e confronto si possono regolare, fino a ogni singolo posto. Numeri al posto dei nomi: Steam Ladder comunica all'app solo i nomi dei migliori 100. Le ore per i posti sotto sono stimate all'inizio e seguono la tua vera salita dopo circa un giorno. Perché il tuo posto si muova davvero, l'app chiede a Steam Ladder di rileggere il tuo profilo prima di un controllo, al massimo ogni 4 ore; si può disattivare.
- **Una piccola festa quando il tuo tempo di gioco totale raggiunge un traguardo, sul PC e sul telefono (3.0.7):** 20.000 ore capitano una volta sola: quando il tuo tempo di gioco totale raggiunge un traguardo, il PC e l'app per telefono te lo dicono. Ogni traguardo si festeggia esattamente una volta, anche dopo un riavvio. Se l'hai superato fino a 7 giorni prima di questo aggiornamento, la festa viene recuperata. Non disturba: un piccolo avviso con il pulsante «Mostra immagine», nient'altro. Aspetta mentre giochi tu, e di notte fino al mattino. Un'immagine da condividere: le tue ore, i giorni di fila, la data e il numero di giochi, in formato largo, quadrato o verticale. Sul PC la salvi o la copi, sul telefono la condividi. Fino ad allora resta sul tuo dispositivo. Tutti i traguardi raggiunti sono in Traguardi raggiunti. I tuoi traguardi: 20.000 ore sono solo l'inizio. In Impostazioni → Cacciatore di classifica → Festa per un traguardo ne inserisci quanti vuoi, anche con un nome, oppure festeggi le tappe del conto alla rovescia. Anche coriandoli, ore di silenzio, colori e contenuto dell'immagine sono regolabili.
- **Interrogare di nuovo Steam Ladder con un tocco, sul telefono e sul PC (3.0.0):** Un pulsante accanto ai numeri: «Chiedi di nuovo a Steam Ladder» si trova sul telefono in Ore totali e nella finestra del PC sotto i tuoi posti. Il telefono passa la richiesta al PC, la chiave resta lì. Paese, regione e mondo insieme: ogni 10 minuti il PC li carica tutti e tre. Nei prossimi posti passi dall'uno all'altro senza una nuova richiesta. Nuove ore a orari fissi: alle 0, 4, 8, 12, 16 e 20 l'app chiede a Steam Ladder di rileggere il tuo profilo. Se rifiuta, riprova ogni minuto. La prima volta aspetta il prossimo di questi orari. Entrambi gli intervalli sono regolabili. Il limite in vista: in basso vedi quante delle 1.000 richieste all'ora ha usato questa app e da quando Steam Ladder può leggere nuove ore. L'app conta le proprie richieste, perché Steam Ladder non lo dice. Dopo «troppe richieste» fa una pausa di un'ora.
- **Calcolatore di rimonta per la classifica del tempo di gioco di un gioco (3.0.8):** Quando superi chi: inserisci le ore di altri giocatori, anche più di uno alla volta. L'app mostra quanto ci vuole e in che giorno passi davanti: se l'altro si ferma, se continua così e se gioca 24 ore su 24. Le tue ore ci sono già. Un link invece di scrivere: incolla il link a un profilo Steam pubblico e il PC prende le ore e il ritmo delle ultime due settimane direttamente da Steam. Per le ore scritte a mano l'app calcola il ritmo appena le inserisci di nuovo un giorno dopo. Dice anche «mai»: un gioco conta al massimo 24 ore al giorno, quindi chi lo tiene sempre acceso non si può raggiungere. L'app avvisa anche quando il tuo tempo di gioco obiettivo fermerebbe il gioco prima. Dove si trova: clic destro su un gioco nell'elenco del tempo di gioco → «Rimonta in classifica …», oppure il pulsante «Calcolatore di rimonta» nella pagina delle statistiche. Il telefono mostra il risultato nella pagina del gioco. L'app non legge le classifiche dei singoli giochi su steamladder.com; un link le apre.
- **Cacciatore di classifica: posizioni e ore in un solo elenco, schede dei numeri in alto (3.0.1):** Un elenco invece di due: le prossime posizioni e i traguardi in ore stanno in un solo elenco ordinato per ore. Ogni riga mostra posizione e ore una accanto all'altra. Per un traguardo come 20.000 h vedi anche a quale posizione porta (≈ = stimato). Più facile da leggere fino in fondo: una riga sì e una no è colorata e la riga sotto il mouse risalta. Impostazioni → Cacciatore di classifica → Colorare in modo alternato l'elenco di posizioni e traguardi offre righe, colonne, entrambe o niente. Prima il riepilogo: le schede con titoli, tempo di gioco totale, valore dell'account e achievement sono ora sopra il cacciatore di classifica. Si può disattivare (Mostrare le schede dei numeri sopra il cacciatore di classifica). Stima migliore: una salita veloce o lenta non altera più le posizioni vicine alla top 100, e ogni riga usa il ritmo indicato sopra l'elenco.

### Confrontare solo i giochi a pagamento, ore in diretta su iPhone (2.4.9)

- **Due totali uno sotto l'altro:** Il cacciatore di classifiche mostra una tabella con tutta la libreria e con i soli giochi a pagamento: ore, giochi, cosa è in corso, ritmo e prossimo traguardo. Entrambi avanzano ogni secondo.
- **Un solo interruttore:** Il numero grande, il conto alla rovescia e la tabella dei traguardi passano da *Tutto* a *Solo giochi a pagamento*. Decidi tu se i giochi non più in vendita contano come a pagamento.
- **(2.7.3) Nuova vista del tempo di gioco totale: «Conta per Steam».** Esclude i giochi che Steam sta ancora imparando a conoscere, sul PC e nelle app per telefono, con il proprio conto alla rovescia e i propri obiettivi. Sul telefono si cambia toccando una riga.
- **(2.7.6) Tempo di gioco totale con fino a 20 decimali:** dal quarto in poi è diviso in ore, minuti, secondi, millisecondi e così via fino all'attosecondo. Conta dal vivo, sul PC e nelle app per telefono.
- **Uno scherzo onesto:** Steam conta solo i minuti, da lì in poi conta il programma. Il suo orologio si ferma ai nanosecondi. I tre livelli sotto sono puro spettacolo, e l'impostazione lo dice.
- **(2.8.4) Conto alla rovescia senza riquadri:** il tempo fino alla prossima tappa è ora scritto come il tempo di gioco totale, in una riga semplice: 3 giorni · 21 h · 47 min · 49 s. Tutta la zona è più compatta.
- **(2.8.4) Due obiettivi insieme:** accanto alla prossima tappa, un secondo conto alla rovescia va verso un obiettivo lontano, 100.000 ore se non lo cambi (*Impostazioni → Cacciatore di classifica → Secondo obiettivo accanto, in ore*, 0 = spento). In una finestra stretta stanno uno sotto l'altro.
- **(2.8.4) Il totale in giorni:** sotto il tempo di gioco totale si legge «= 730,4 giorni in totale». È lo stesso tempo convertito, niente da sommare. Volendo è diviso in giorni, ore, minuti e secondi, oppure disattivato (*Convertire sotto il tempo di gioco totale in giorni*).
- **App per iPhone:** Le ore totali hanno due decimali e avanzano in diretta, con lo stesso interruttore per i giochi a pagamento.

## Tempo stimato (ETA)

Il programma impara quanto è veloce davvero e quando il tuo PC è di solito acceso. L'orario di fine è una data reale. Passa il mouse sulla scheda ETA per vedere il calcolo.

**Tempo rimanente totale (tutte le modalità)** (1.0.7): la striscia in cima alla panoramica unisce Free Packages, Obiettivi e Tempo di gioco. Girano in parallelo, quindi il totale è il momento in cui finisce la modalità più lenta – il *collo di bottiglia* – non la somma. I giochi presi vengono prima sbloccati e poi idlati; Obiettivi e Tempo di gioco condividono i 32 posti di Steam. Se non gira nulla, mostra un'anteprima dei passi di Free Packages spuntati.
