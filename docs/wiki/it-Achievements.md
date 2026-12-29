# Obiettivi 🏆

> Gli obiettivi sono **disattivati per impostazione predefinita**. Sbloccarli è una tua scelta – molti giocatori lo considerano barare sul proprio profilo, e alcuni giochi reagiscono.

## Modalità

- **Solo obiettivi:** il programma scorre i giochi con obiettivi e li sblocca, senza accumulare ore (sessione di 5 secondi per gioco).
- **Vista obiettivi per gioco** (0.6.7): clic destro su un gioco › *Obiettivi …* mostra ogni obiettivo con la sua percentuale di sblocco. Sblocca o **riblocca** singoli obiettivi.
- **Sblocco naturale** (0.6.8): prima gli obiettivi più comuni (percentuale mondiale), con pause casuali – sembra un gioco reale e non 50 trofei in un secondo.

## Impostazioni

| Impostazione | Significato |
|---|---|
| Giochi contemporanei (`achievements_max_parallel`) | separato dalle ore di gioco, predefinito 1 |
| Massimo per gioco (`achievements_max`) | `0` = tutti |
| Pausa tra due (`achievements_delay_seconds`) | secondi tra due obiettivi |
| Casuale fino a (`achievements_delay_max_seconds`) | con sblocco naturale: pausa casuale tra i due valori |
| Ordine naturale (`achievements_natural`) | i comuni prima |
| Ordine (`achievements_order`) | avanzamento, più/meno obiettivi, più aperti, nome, casuale |

## Ritmo di sblocco come una vera partita (1.5.4)

Per la modalità Achievement: ordine e pause seguono una vera partita invece di un numero fisso di secondi. Ogni gioco resta aperto per tutto il tempo e occupa il suo posto. Pensato per achievement in single player sul tuo account; la lista di esclusione (giochi multiplayer e con anti-cheat) resta valida.

- **Ordine e pause in base alle percentuali di sblocco mondiali:** prima gli achievement comuni, e più raro è il successivo, più lunga è la pausa. Scegli tu le ore per gioco o i minuti medi per achievement.
- **Oppure come il profilo pubblico di un amico:** lo stesso ordine e le stesse pause delle sue date di sblocco, più veloce se vuoi. Gli achievement che l'amico non ha e i giochi che il profilo non mostra seguono le percentuali mondiali o restano bloccati: decidi tu.
- **Disattivato di default, ogni valore regolabile:** nuovo gruppo *Ritmo di sblocco (come una partita)* nelle impostazioni con variazione casuale, pausa minima e massima e anteprima dal vivo (`ach_pace_*` in `config.json`). L'elenco delle esclusioni resta valido, un'esecuzione fermata continua più tardi e Steam mostra come sempre la vera data di sblocco.

## Ritmo di sblocco secondo profili reali (2.5.4)

- **Più profili:** Fino a cinque profili pubblici possono fare da modello. L'app usa il primo adatto o quello con più achievement. Scarta i profili privati, quelli con troppo pochi orari e quelli che hanno ricevuto la maggior parte degli achievement nello stesso momento.
- **Adatto al tuo tempo:** Prendi ordine e pause o solo l'ordine, e allunga o accorcia tutto il modello alle ore che vuoi. Gli achievement che mancano al profilo possono andare in mezzo, dove si adatta la loro percentuale mondiale. A richiesta di notte non si sblocca nulla.
- **Anteprima per gioco:** «Modello di ritmo» negli achievement di un gioco mostra ordine, pausa e ora prevista prima che succeda qualcosa. Ogni gioco può avere il proprio profilo.
- **Si conserva poco:** Solo i nomi degli achievement e i secondi tra l'uno e l'altro, nessun nome, nessuno SteamID, nessuna data. Un gioco in pausa continua con lo stesso modello, anche offline (30 giorni, regolabile, eliminabile nella pagina della cache).

## 100 % persi: giochi finiti che hanno ricevuto nuovi obiettivi (3.2.0)

Uno sviluppatore aggiunge obiettivi a un gioco finito da tempo, e il gioco scende in silenzio sotto il 100 %. Il programma ricorda i tuoi giochi perfetti, li confronta con Steam e ti avvisa. Con una chiave Web API viene interrogato direttamente Steam; senza, si leggono solo i file del client Steam su questo PC e alcune modifiche si notano tardi.

- **Il programma tiene d'occhio i tuoi giochi perfetti:** quando uno sviluppatore aggiunge obiettivi a un gioco finito da tempo, o alcuni vengono azzerati, il gioco scende in silenzio sotto il 100 %. Ora ricevi un messaggio, e un elenco mostra quale gioco è, quando è successo e quanti obiettivi mancano.
- **Di nuovo al 100 %:** scegli se la modalità Obiettivi prende subito questi giochi, aspetta qualche giorno o li lascia a te. Un pulsante nell'elenco le affida un gioco o tutti, dopo una domanda.
- **Corretto:** la modalità Obiettivi non guardava mai più un gioco finito una volta, quindi gli obiettivi successivi restavano bloccati per sempre.
- **Tutto regolabile:** ogni quanto controlla, che cosa viene segnalato e da quanti nuovi obiettivi in poi, giochi della famiglia Steam, messaggi sul PC e sul telefono.
- **Android e iPhone:** lo stesso elenco con gli stessi pulsanti, nella pagina Obiettivi e nella prima pagina appena un gioco è aperto.

## 100 % più rapidi, ricerca di guide e achievement nel tempo (1.6.5)

- **Quale gioco è quasi finito?** *100 % più rapidi …* nella panoramica e nelle statistiche ordina i tuoi giochi incompleti in base a quanto manca, secondo le percentuali di sblocco mondiali degli achievement che ti mancano. Lo sforzo è un punteggio per confrontare i giochi, non un numero di ore.
- **Una guida per ogni achievement:** *Cerca una guida* apre una ricerca proprio di questo achievement su Steam, Google, DuckDuckGo, Bing, YouTube o a un tuo indirizzo.
- **Achievement nel tempo:** un grafico a barre nelle statistiche mostra i tuoi sblocchi per giorno, settimana, mese o anno, con il giorno migliore e i giorni di fila. Con una chiave API le date arrivano da Steam, senza chiave dai file del client Steam su questo PC. Tutte le opzioni sono nelle impostazioni (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Liste

Schede **Tutti / Aperti / Finiti / Controllati / Saltati**. *Controllati* sono giochi in cui non si è potuto sbloccare nulla (es. obiettivi protetti dal server).

- **Riprova protetti:** le schede Obiettivi hanno un nuovo pulsante *🔁 Riprova protetti (n)*, come *Riprova saltati* in Free Packages. Rimanda ogni titolo da *Verificati* ad *Aperti*, e il prossimo giro Obiettivi lo ricontrolla con l'elenco attuale di Steam. Gli obiettivi che Steam segna come protetti (solo server) restano impossibili da sbloccare con qualsiasi strumento – riprovare aiuta se un gioco è stato aggiornato o qualcosa è andato storto prima. (0.9.4) Dalla 0.9.6 il pulsante *🔁 Riprova ▾* compare solo nella scheda *Verificati*, distanziato e senza numero; il suo menu offre tutti i titoli protetti, un singolo titolo si riprova con clic destro.
- **Nessuna licenza:** Dopo un fine settimana gratuito, un rimborso o un prestito il gioco resta nell'elenco, ma Steam non lo avvia più. Questi giochi valgono come verificati invece di fallire a ogni sessione e tornano da soli appena li possiedi. (1.7.5)
- **La sessione prosegue:** Steam non sblocca gli obiettivi di un DLC che non è sul tuo account, eppure il programma bussava a ogni porta. Ora chiede prima a Steam, li salta, spunta il gioco appena tutto il resto è fatto e cede il posto al prossimo. Saltati anche gli obiettivi archiviati dallo sviluppatore. (2.4.5)
- **«DLC mancanti»:** un pulsante sopra l’elenco degli obiettivi mostra ogni DLC con il gioco, il numero di obiettivi e il prezzo. Uno gratuito si apre in Steam con un clic; il programma non compra né aggiunge mai nulla da solo. (2.4.5)
- **Torna da solo:** appena il DLC è sull’account, 10 minuti dopo averlo aperto in Steam o dopo 7 giorni, il gioco è di nuovo aperto. Tutto si può regolare o disattivare. (2.4.5)
- **Nessuna pausa dopo un rifiuto:** se Steam rifiuta un obiettivo, il programma non aspetta più prima del successivo. (2.4.5)
- **Numeri di riga:** il numero all'estrema sinistra mostra il posto nell'elenco così come è visualizzato ora. È solo un riferimento durante lo scorrimento e non ordina nulla; l'ordine viene dal menu. Disattivabile nelle impostazioni. (1.7.6)

## Obiettivi protetti

Alcuni giochi tengono gli obiettivi sui propri server. Il programma legge lo schema di Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) e li salta invece di riprovare all'infinito. I giochi rifiutati da Steam (es. errore di init) vengono saltati per la sessione corrente.

## Conteggi in anticipo

Con una chiave API vedi *sbloccati / totali* per ogni gioco subito, e i giochi al 100 % vengono saltati in automatico. Senza chiave, mostrano i conteggi solo i giochi già in cache di Steam.

**Due conteggi degli obiettivi** (1.0.9): *Intera libreria* conta ogni obiettivo di ogni gioco posseduto. *Come il profilo Steam* esclude i giochi segnati "Steam is learning about this game" nel negozio: Steam non li conta nella vetrina degli obiettivi né nei giochi completati. Ogni conteggio si attiva o disattiva nelle Impostazioni accanto a *Sblocco naturale*. Il primo controllo legge una pagina del negozio ogni 2 secondi e viene poi memorizzato (`profile_features_cache.json`). I giochi senza pagina del negozio non si possono controllare e vengono contati. Dalla 1.1.3 le impostazioni mostrano a che punto è questo controllo (*x di y giochi controllati*) e *Ricomincia il controllo …* cancella completamente la cache e ricontrolla tutti i giochi.

**Intero catalogo Steam** (1.1.9): con *Metti in cache l'intero catalogo Steam* l'app controlla non solo la tua libreria ma ogni app di Steam – prima i tuoi giochi, poi il resto. I giochi nuovi sono così già noti quando arrivano. *Aggiorna catalogo* chiede solo le app nuove o modificate (anche da solo una volta al giorno), *Ricostruisci catalogo …* elimina `steam_catalog.json` e `profile_features_cache.json` e ricomincia da zero. Il primo passaggio completo dura circa due giorni in background. Servono chiave Web API e SteamID64.

**Tutto nel catalogo** (1.2.0): il catalogo conserva anche i dati del negozio di ogni app – tipo (gioco, demo, DLC, mod, software, colonna sonora …), prezzo, sconto e se ha obiettivi o carte collezionabili. Il numero di obiettivi e il controllo del profilo vengono chiesti solo per le app con obiettivi. *Statistiche del catalogo …* mostra i totali.

**Il controllo del profilo Steam copre di nuovo tutto il catalogo (prima i numeri, 429 rallenta)** (1.2.8): i giochi con *Obiettivi di Steam* nello store vengono controllati anche se il numero esatto manca ancora, e il controllo include tutto il catalogo appena arrivano i numeri, senza aspettare i dettagli dello store.

**Potenziale di obiettivi** (1.2.0): la scheda Obiettivi mostra anche quanti obiettivi avresti con ogni free package riscattato e ogni obiettivo sbloccato (*Potenziale …*: i tuoi obiettivi, i free package che non possiedi ancora, i loro obiettivi, il totale, quanto resta aperto e i free package con più obiettivi). Le app che possiedi già contano una volta sola.

**Tabella: cosa è possibile su tutto Steam** (2.2.1): **Tutto a colpo d'occhio:** una piccola tabella nella scheda Obiettivi ha tre righe: *Libreria*, *Con tutti i pacchetti gratuiti* e *Tutti i giochi su Steam*. Ognuna mostra i giochi, i loro obiettivi, quelli che hai già e, sotto *Conta per Steam*, la parte che compare nel tuo profilo. Ogni riga contiene quella sopra. **Nessun numero inventato:** l'ultima riga richiede il catalogo di Steam in cache; fino ad allora lo dice invece di mostrare uno zero. Finché ci sono giochi non controllati, *≥* significa "almeno". I giochi non più in vendita restano fuori, e una nota dice quanti obiettivi sono. **Regolabile:** il pulsante *Tabella* la richiude; colonne, giochi non più in vendita e demo si cambiano nelle impostazioni. In una finestra bassa viene prima l'elenco, un clic sul pulsante mostra comunque la tabella.

## Editor di statistiche e obiettivi (1.3.7)

Clic destro su un gioco → *Modifica statistiche (cambia valori) …* apre tutte le statistiche del gioco: nome, valore attuale, valore predefinito e i limiti fissati dal gioco. Tocca una riga, scrivi un nuovo valore (`1 000`, `1,5` e `1.5` funzionano) e premi *Salva*. Prima di inviare qualcosa a Steam il programma controlla le regole del gioco: sotto il minimo, sopra il massimo o più basso di prima per una statistica che può solo aumentare viene bloccato; un salto più grande di quanto il gioco consente o una modifica molto grande mostra un avviso. 🔒 indica le statistiche protette (solo il server del gioco può modificarle), ⌀ le medie (sola lettura).

Prima di ogni salvataggio i vecchi valori finiscono in `stats_backups/<AppID>/` nella cartella dati; *Backup …* li ripristina. *Azzera tutto …* (da attivare prima nelle impostazioni) azzera ogni statistica e, se si vuole, ogni obiettivo: Steam non può annullarlo. Tutte le opzioni sono in *Impostazioni → Editor di statistiche e obiettivi*; vedi il [riferimento impostazioni](it-Settings-Reference).

## Set di obiettivi con traguardi (2.5.9)

- **Scheda «Set»:** Clic destro su un gioco → obiettivi → «Set». Ogni aggiornamento, DLC o classe che Steam elenca come set ha la sua riga con una barra, ciò che manca e ciò che è irraggiungibile.
- **Un traguardo per set:** 50%, un numero o 0 per non toccarlo. «Sblocca fino al traguardo» sblocca esattamente quella quantità, di norma prima i più comuni.
- **La modalità automatica lo rispetta:** Quando tutti i set sono al traguardo, il gioco è spuntato e il posto passa al prossimo. Un nuovo traguardo lo riapre.
- **Anche a mano:** Gli obiettivi di un DLC mancante e quelli archiviati hanno il segno 🧩 e vengono saltati quando sblocchi a mano, come già faceva la modalità automatica.
- **Un risultato onesto:** Dopo il salvataggio il programma ricontrolla e dice quanti ne ha saltati, rifiutati o annullati Steam.
