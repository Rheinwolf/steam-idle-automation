# Dati e privacy

## Dove sono i miei dati?

Per impostazione predefinita in **`Documenti/Steam Idle Automation`** – condivisa da tutte le versioni. *Impostazioni → Cartella dati* permette di passare a: accanto al programma (portable), la cartella dati delle app del sistema o qualsiasi cartella. I file esistenti vengono copiati, nulla viene cancellato.

## File

| File | Contenuto |
|---|---|
| `config.json` | tutte le impostazioni |
| `done.json` / `achievements_done.json` | giochi finiti (per fermarsi e riprendere) |
| `claimed_free.json` | pacchetti gratuiti riscattati e saltati, contatore attivazioni |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cache dei dati del negozio Steam; `free_cache.json` e `appdetails_cache.json` vengono salvati leggibili, una voce per riga (0.9.5) |
| `steam_catalog.json` (1.1.9) | tutte le cache, in una cartella propria (predefinita `<cartella dati>\cache`, modificabile nelle impostazioni); novità 1.1.9: `steam_catalog.json` = ogni app di Steam con il suo numero di obiettivi |
| `steam_cache.db` (1.3.1) | tutte le cache in un file SQLite nella cartella cache (catalogo, controllo del profilo, ricerca Free Packages, dettagli store, prezzi, tag, tipi di licenza); le cache JSON sopra vengono riprese una volta e poi eliminate. *Impostazioni → Gestione cache*: aggiorna, elimina, esporta come JSON, solo memoria |
| `store_pictures.db` (2.1.4) | Immagini dei giochi (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Elenco dei giochi, Famiglia di Steam, Lista dei desideri, Inventario, Prezzi del mercato, Scorte del bot di scambio, Ultime versioni delle mod |
| `ping_history` / `steam_cache.db` (2.3.3) | Cronologia dei ping. Quanto hanno impiegato telefono e PC a rispondersi. L'app del telefono lo mostra. Esiste solo qui: «Aggiorna» non cambia nulla ed eliminarlo è definitivo. |
| `net_history` / `steam_cache.db` (2.8.5) | Interruzioni di internet: inizio, fine, durata ed esito del confronto con Steam. Esistono solo qui, quindi eliminarle è definitivo. |
| `store_pictures.db` (1.7.4) | Immagini di tutto il negozio di Steam, solo se le hai attivate |
| `family.json` (1.6.9) | Famiglia di Steam: membri, giochi condivisi, ultime partite |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Registro delle modifiche, caricato da GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catalogo dei pacchetti: tutti i pacchetti di Steam: nome, prezzo, contenuto, anche fuori dal negozio. Aggiorna chiede prezzi e modifiche e non elimina nulla. |
| `price_history` / `steam_cache.db` (2.3.8) | Storici dei prezzi: quanto costavano gli oggetti e quanto valeva il tuo inventario. Aggiorna li segna come vecchi e alla prossima occhiata si chiede di nuovo a Steam; non si perde nulla. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Cronologia dell'inventario: Quanti ne avevi di ogni oggetto e quando, con i prezzi. Esiste solo qui: «Aggiorna» non cambia nulla e l'eliminazione è definitiva. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Mercato di Steam: ogni oggetto del mercato di Steam con prezzo e offerte. Aggiorna ripercorre il mercato e non elimina nulla. |
| `market_history.db` (2.4.4) | Andamenti dei prezzi del mercato: Quanto costava prima ogni oggetto del mercato di Steam, in un file a parte (market_history.db). Aggiornare continua a caricare ciò che manca. |
| `card_swaps` / `steam_cache.db` (2.6.5) | La tua lista amici e le carte delle persone con cui hai confrontato. |
| `friend_hours` / `steam_cache.db` (3.1.2) | La tua lista amici e le ore dei tuoi amici nei loro giochi, come Steam le mostra a tutti. I nomi e le ore dei tuoi amici vanno allora da questo PC al telefono, sempre sulla linea cifrata. Il telefono non ne salva nulla. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Quanti obiettivi hanno i tuoi amici nei loro giochi, così come Steam li mostra a tutti. I nomi dei tuoi amici e i loro obiettivi vanno allora da questo PC al telefono, sempre sulla linea cifrata. Steam mostra comunque entrambi a tutti, e il telefono non ne salva nulla. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | I tuoi gruppi salvati per la serata giochi: un nome e gli SteamID degli amici che ne fanno parte, e chi era spuntato l'ultima volta. Ciò che il negozio dice di un gioco viene conservato per qualche ora. Resta su questo PC. I nomi dei tuoi amici e i giochi che hanno passano allora da questo PC al telefono, sempre sulla linea cifrata. Steam mostra comunque entrambi a tutti, e il telefono non ne salva nulla. |
| `purchases.json` (3.3.0) | I tuoi acquisti su Steam: giorno, nome, prezzo e numero della transazione, e quale gioco hai scelto per un nome. Nessun dato di pagamento. Resta su questo PC. |
| `card_watch.json` (3.3.1) | Per ogni account Steam: quando si è guardato l'ultima volta, quali giochi avevano ancora carte e quali hai fermato a mano. Resta su questo PC. |
| `wish_prices.json` (3.3.3) | Per ogni account Steam: i tuoi prezzi desiderati, i prezzi più bassi dei giochi della lista e le offerte già segnalate. Resta su questo PC. |
| `steam_level.json` (3.3.5) | Per ogni account Steam: il tuo livello, i tuoi XP giorno per giorno e quante medaglie hai. Resta su questo PC. |
| `steam_check.json` (3.3.7) | Che fine ha fatto ogni domanda a Steam, quanto è durata la risposta, quando è andata bene l'ultima volta e per quale account Steam. Mai il contenuto delle risposte. Resta su questo PC. |
| `shot_guard.json` (3.3.8) | Quali screenshot sono stati copiati, con quali nomi, e la cartella di ogni gioco. Nessuna immagine. Resta su questo PC. |
| `room_guard.json` (3.4.0) | Quali dischi sono stati segnalati come quasi pieni, e quando. Resta su questo PC. |
| `play_diary.json` (3.4.1) | A quali giochi hai giocato tu, da quando a quando. Resta su questo PC; i telefoni associati possono vederlo finché non lo disattivi. |
| `trophies.json` (3.4.3) | I tuoi achievement sbloccati con nome e rarità, un elenco per account Steam. Resta su questo PC; i telefoni associati possono vederlo finché non lo disattivi. |
| `shame_pile.json` (3.4.4) | Gli stati che hai impostato a mano e l'altezza della pila ogni giorno, per account Steam. Resta su questo PC; i telefoni abbinati possono vedere la pila finché non lo disattivi. |
| `gone_games.json` (3.4.7) | Che cosa ha detto per ultimo il negozio di Steam su ognuno dei tuoi giochi, da quando un gioco manca e gli ultimi cambiamenti, per account Steam. Resta su questo PC; i telefoni abbinati possono vedere l'elenco finché non lo disattivi. |
| `addons.json` (3.4.9) | I DLC dei tuoi giochi, i loro ultimi prezzi noti, quali possiedi e quali sono nuovi, per account Steam. Resta su questo PC; i telefoni associati possono vedere gli elenchi, a meno che tu non lo disattivi. |
| `launch_options.json` (3.5.0) | Le opzioni di avvio di Steam come il programma le ha lette l'ultima volta, ciò che attende di essere scritto e le modifiche dell'ultimo anno, per account Steam. La cartella `launch_backups` accanto contiene copie del file di Steam di prima di ogni scrittura. Entrambi possono contenere password se ne hai messe in un'opzione. Restano su questo PC. |
| `players_now.json` (3.5.2) | Quante persone giocavano a ciascuno dei tuoi giochi: l'ultimo numero, il migliore di ogni giorno, il massimo visto e i relativi avvisi. A Steam si chiede solo il numero di un gioco, mai con il tuo account. |
| `cloud_saves.json` (3.5.3) | Quali dei tuoi giochi hanno file nello Steam Cloud, quanti e quanto grandi, e quali sono stati copiati e quando. Le copie stesse sono nella cartella che hai scelto. Il programma interroga la pagina di Steam con il tuo accesso web, e nessun altro lo viene a sapere. |
| `jotter.json` (3.5.5) | Che cosa hai scritto di ogni gioco, il tuo voto, se è fissato e quando l'hai cambiato l'ultima volta. Delle note eliminate resta solo l'ora, così una copia vecchia non le riporta indietro. Nulla di tutto ciò va a Steam o altrove. |
| `other_shops.json` (3.5.6) | I giochi degli altri negozi come sono stati letti l'ultima volta: nome, negozio, se installato, le tue ore lì e le corrispondenze già segnalate. Nessuna cartella e nessuna credenziale. Niente di tutto ciò va a Steam, ai negozi o altrove. |
| `companions.json` (3.5.8) | I programmi che hai aggiunto: nome, file, opzioni di avvio, cartella, giochi e che cosa succede alla fine, più la cronologia di avvii e chiusure. Resta su questo PC; i telefoni ricevono solo nomi e stati. |
| `mod_watch.json` (3.5.9) | Le tue mod del Workshop: numero, nome, gioco, dimensione, ultima modifica, da quando una è sparita e quali hanno una copia. Resta su questo PC; a Steam vengono inviati solo i numeri delle mod. Le copie sono nella cartella che hai scelto. |
| `languages/` (3.6.0) | Lingue scaricate in seguito. Il programma le carica da GitHub. Puoi metterci anche file di lingua tuoi, gli aggiornamenti non li toccano (3.6.5). |
| `downloads.json` (3.4.6) | Quali giochi ha scaricato Steam, con dimensione, durata e velocità, per un anno se non scegli altro. Resta su questo PC; i telefoni associati possono vederlo se non lo disattivi. |
| `friend_status.json` (3.2.9) | Il tuo stato di Steam prima della sessione, per ogni account Steam, così torna anche dopo un blocco. Resta su questo PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Le tue medaglie, le loro carte e quanto costano sul mercato quelle mancanti. |
| `game_news` / `steam_cache.db` (3.2.4) | titoli e prime parole degli ultimi articoli sui tuoi giochi. Se svuotata, si riempie da sola; i segni di lettura e le stelle restano. |
| `market_watch.json` (2.6.1) | Lista osservati / Avviso di prezzo |
| `own_games.json` (1.7.2) | i tuoi giochi degli ultimi minuti, così il programma successivo non li scambia per un altro dispositivo |
| `eta_stats.json` | ciò che la stima dei tempi ha imparato |
| `window_python.json` | dov'era la finestra l'ultima volta (monitor, posizione, dimensione, ingrandita/schermo intero) |
| `first_seen.json` | quando un gioco è comparso la prima volta (protezione rimborso) |
| `own_prices.json` | i tuoi prezzi (obiettivo prezzo all'ora) |
| `own_times.json` (1.6.4) | i tuoi tempi per finire un gioco |
| `rank_hunter.json` (1.9.5) | tempo di gioco totale misurato e ultima risposta di Steam Ladder; il tuo posto a ogni controllo (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | memoria della sentinella e dell'allarme offerte |
| `release_calendar.json` (2.8.1) | date del calendario delle uscite, avvisi già dati, giochi silenziati |
| `news_marks.json` (3.2.4) | Novità dei tuoi giochi: quali articoli hai letto, giochi con la stella e giochi nascosti |
| `perfect_games.json` (3.2.0) | giochi al 100 % con il numero di obiettivi, e quali l'hanno perso |
| `free_live.json` (1.8.4) | scoperte in diretta e pacchetti gratuiti non ancora usciti (elenco delle modifiche di Steam) |
| `phone_push.json` (1.8.8) | messaggi push in attesa, conteggio di oggi e ora dell'allarme offline |
| `morning_report.json` (1.9.6) | Immagine della tua libreria per il rapporto del buongiorno e l'ultimo rapporto |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: chiavi e chat di questo PC, cifrate, e lettere sigillate che aspettano ancora il destinatario |
| `rgb_restore.json` (2.0.9) | La precedente illuminazione del PC, per poterla ripristinare; presente solo finché il programma la controlla |
| `steam_login_profile/phone_login.json` (2.0.3) | Accesso a Steam con il telefono: Conserva questo accesso cifrato e rinnovalo da solo |
| `keys_redeemed.json` | chiavi riscattate, **mascherate** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificato del telecomando |
| `steam_idle.log` (+ parti) | file di log |
| `self_destruct_….log` (2.6.6) | Modalità autodistruzione: registri dei crash, uno per ogni avvio |
| `self_destruct_backup/` (2.6.6) | Modalità autodistruzione: copie di impostazioni, liste e database prima degli ultimi tre avvii |
| `accounts/` (1.5.9) | liste e impostazioni degli account non in uso, una cartella per account, segreti cifrati; `steam_backup/` contiene i backup delle impostazioni di Steam. Il pacchetto di trasferimento contiene solo i dati di accesso dell'account in uso |
| `version_backups/`, `version_back_*.json` (2.2.0) | Ritorno a una versione precedente: Copia impostazioni ed elenchi prima di tornare indietro |
| `screenshots/` (1.6.3) | backup degli screenshot eliminati (`shots_backup_dir` cambia la cartella). I nomi degli elementi del Workshop vengono chiesti a Steam senza il tuo account e messi in cache |
| `control_….json` (1.5.5) | come la riga di comando trova il programma in esecuzione (porta e chiave monouso, leggibile solo da te, eliminato alla chiusura) |
| `savegames/`, `collections_backup/` | copie di sicurezza, anche quelle automatiche (3.3.4) |
| `location.json` (per utente) | quale cartella dati è attiva |

## File leggibili e ordinati (1.1.7)

Tutti i file JSON vengono salvati leggibili, una voce per riga, ordinate dalla A alla Z e da 0 a infinito (AppID per valore: 9, 10, 100). Una nuova voce, per esempio un gioco appena controllato, va al suo posto invece che in fondo. Gli elenchi il cui ordine conta (regole delle raccolte, risultati di ricerca, cronologie) mantengono il loro ordine. Il file di log non viene modificato.

## Salvataggio sicuro e ripristino (1.0.2)

- Ogni file viene prima scritto in un file temporaneo con nome univoco, verificato e solo allora sostituito. Un crash, un blackout o un disco pieno lasciano intatta la versione precedente.
- Prima di ogni salvataggio l'ultima versione valida resta come `<file>.bak` (una copia per file). Se all'avvio un file è danneggiato, il programma lo ripristina automaticamente da `.bak`, conserva quello danneggiato come `<file>.corrupt` e te lo segnala.
- Se il salvataggio non riesce (disco pieno, nessun permesso di scrittura) compare un messaggio chiaro: non viene mai mostrato come salvato.

## Cosa va dove

- Il programma parla **solo** con Steam (negozio, community, Web API) e – se lo usi – con IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder e GitHub (controllo aggiornamenti).
- Se scegli il push per gli aggiornamenti (1.8.5), anche con ntfy.sh: vede il tuo indirizzo IP e la versione del programma. Dal programma non riceve altro.
- Nessuna telemetria, nessun account da noi, nessun cloud.
- Telecomando: telefono ↔ PC direttamente, cifrato.
- Telecomando fuori casa (2.1.6, solo se lo configuri): i messaggi sigillati passano dal tuo account Cloudflare. Cloudflare vede indirizzi internet, ora e dimensione, ma non il contenuto.
- Internet e indirizzi IP (2.8.5): Chiede a Cloudflare da quale indirizzo arriva questo PC, solo quando qualcuno guarda il riepilogo sul PC o sul telefono. Non viene inviato altro.
- Notifiche – direttamente dall'app del telefono (2.3.7): Le notifiche sono facoltative. L'app chiede da sola le novità al tuo PC. Solo se metti una chiave push di Apple nella tua casella Cloudflare, quella casella conserva l'indirizzo push di questo iPhone e Apple consegna un breve messaggio generico, senza nomi di giochi. L'app separata ntfy è un'altra via, con le sue regole.
- Messenger (2.5.8): Ogni messaggio viene sigillato sul dispositivo di chi lo invia e si apre solo da chi lo riceve (HPKE con X25519 e AES-256, firmato con Ed25519). Né Cloudflare né, fra due telefoni, il PC nel mezzo possono leggerlo. Il PC vede chi scrive a chi, quando e più o meno quanto. Cloudflare vede solo che passa qualcosa.
- Le impostazioni del programma sul telefono (2.9.8): **Ancora solo sul PC:** tabelle, login, pulsanti, l'aspetto e alcune cose che potrebbero chiuderti fuori. Password e chiavi non viaggiano mai, il telefono vede solo se ce n'è una salvata. Il resto arriverà poco a poco.
- Messenger (2.9.5): Con le stesse impostazioni ovunque, i dispositivi che partecipano si comunicano le impostazioni, sigillate come ogni messaggio. Nessuno partecipa senza un sì sul dispositivo stesso. Chi partecipa può anche cambiare le impostazioni degli altri, per esempio quando si eliminano i vecchi messaggi.
- Notizie su Discord, Telegram, Home Assistant o un tuo indirizzo (2.6.0, solo se le configuri): il messaggio parte direttamente dal tuo PC. Discord e Telegram possono leggerlo e vedono il tuo indirizzo IP. I nomi dei giochi si possono omettere.
- Giochi gratis su Epic, GOG e Prime Gaming (2.6.4, disattivabile): l'app legge pagine pubbliche di Epic, GOG e Amazon, senza accesso e senza cookie. I negozi vedono il tuo indirizzo IP; Epic e GOG ricevono anche le due lettere del tuo paese.
- Steam Replay (2.6.8, disattivabile): quando apri il riepilogo dell’anno, l’app chiede a Steam il tuo Replay con il tuo accesso a Steam o la tua chiave Web API. La richiesta va solo a Steam e nulla della risposta viene salvato.
- Caricare un carattere (3.6.1): solo quando premi “Carica” il programma prende il file da Google (fonts.gstatic.com, e fonts.google.com se si è spostato). Google vede allora il tuo indirizzo IP e di quale carattere si tratta. Senza quel clic non viene interpellato nessuno.

## Segreti

- **Password di Steam:** mai necessaria, mai salvata.
- **Tutti gli altri segreti** (chiave API, abbinamento del telefono, chiave IA, chiave IsThereAnyDeal/SteamGridDB, accesso Steam memorizzato): in `config.json`, cifrati con AES-256-GCM (`sia1:…`). La chiave principale sta nella cassaforte del sistema (Windows DPAPI, portachiavi di macOS, Secret Service di Linux) oppure, senza, in un file di chiave leggibile solo da te (`master_key.json`). Il registro nasconde automaticamente chiavi, cookie e codici.
- **Nuovo PC o account (1.3.6):** *Impostazioni → Cifratura e trasloco → Crea pacchetto di trasloco*, scegli una password, copia la cartella dei dati e il pacchetto, poi *Importa pacchetto di trasloco* sul nuovo PC.
- Non condividere `config.json` né screenshot delle impostazioni.

## Cancellare tutto

Disinstalla il programma, poi elimina `Documenti/Steam Idle Automation` e la cartella della chiave principale: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (più la voce del portachiavi `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Guardare dentro steam_cache.db (1.3.1)

`steam_cache.db` è un normale file SQLite che qualsiasi visualizzatore SQLite può aprire. Il gratuito [DB Browser for SQLite](https://sqlitebrowser.org) va benissimo:

1. Installa DB Browser for SQLite e scegli *File → Apri database in sola lettura…*, poi `steam_cache.db` nella tua cartella cache (*Impostazioni → Cartella cache → Apri*). La sola lettura è sicura anche con l'app in esecuzione.
2. Scheda *Naviga nei dati*, tabella `docs`: `doc` è la cache (per esempio `steam_catalog`), `key` la voce (spesso un AppID), `value` la voce in JSON. Scrivi nella riga filtro sopra una colonna per cercare, per esempio `steam_catalog` sotto `doc` e `620` sotto `key`.
3. La tabella `doc_info` mostra quando ogni cache è cambiata l'ultima volta, la tabella `meta` la versione del formato e l'ora dell'ultimo aggiornamento di ogni cache.
4. La scheda *Esegui SQL* risponde alle domande, per esempio `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Preferisci un file semplice? *Impostazioni → Gestione cache → Esporta come JSON* scrive la cache scelta in `<cartella cache>\export\<cache>.json`. Non modificare il database mentre l'app è in esecuzione.
