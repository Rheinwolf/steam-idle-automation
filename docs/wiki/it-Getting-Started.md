# Primi passi

## Il primo avvio in 4 passi

1. **Avvia Steam** ed effettua l'accesso.
2. **Avvia Steam Idle Automation.** Il tuo account viene trovato da solo (`loginusers.vdf`) e la libreria si carica dalla cache locale di Steam – senza chiave API.
3. **Prova:** clicca **Test (2 min)**. Nella lista amici di Steam dovresti vedere «Sta giocando a Spacewar» (AppID 480, il gioco di prova gratuito di Valve). Se sì, tutto funziona.
4. **Avvia:** scegli ⏱ **Ore di gioco** o 🏆 **Obiettivi** e clicca **▶ Avvia**.

Puoi chiudere la finestra quando vuoi. I giochi in corso si fermano in modo pulito e il prossimo avvio riprende da dove eri rimasto.

## Assistente di configurazione: le impostazioni più importanti, passo dopo passo (2.9.1)

- **Al primo avvio** fa una domanda alla volta, in nove brevi passi: lingua, account Steam, tempo di gioco, aspetto, telefono, IA, immagini e cosa succede chiudendo la finestra. I buoni suggerimenti sono già scelti o segnati come “consigliato”.
- **Niente è obbligatorio:** “Salta” lo chiude in qualsiasi momento e tutto si può cambiare più tardi nelle impostazioni. Chi usa già il programma non viene disturbato. Lo ritrovi quando vuoi nelle impostazioni, alla voce “Generale”.

## Le schede

| Scheda | Cosa contiene |
|---|---|
| 📊 Panoramica | liste di Ore di gioco e Obiettivi, avanzamento, tempo rimanente, avvio/stop |
| 🎁 Free Packages | cercare e riscattare pacchetti gratuiti, lista desideri, chiavi |
| ⚙ Impostazioni | tutto ciò che è regolabile, più strumenti (salvataggi, spazio su disco, collezioni …) |
| 📜 Registro | cosa sta facendo il programma, file di log, limiti del log |

## Con o senza chiave API?

| | senza chiave (locale) | con chiave *(consigliato)* |
|---|---|---|
| Configurazione | nessuna | chiave gratuita, 1 minuto |
| Profilo privato | funziona | *Dettagli dei giochi* devono essere pubblici |
| Ore di gioco | quelle sincronizzate su questo PC | ore cloud esatte da tutti i PC |
| Numero di obiettivi | solo giochi in cache di Steam | ogni gioco, subito |
| Idle / sblocco | identico | identico |

**Ottenere una chiave:** apri <https://steamcommunity.com/dev/apikey>, accedi, scrivi `localhost` come dominio, spunta la casella, clicca **Registra**. Copia la chiave di 32 caratteri in *Impostazioni → Chiave API*, clicca **Salva**. Il tuo SteamID64 di 17 cifre si compila da solo.

> 🔐 Tratta la chiave come una password: mai in chat né in uno screenshot.

## Buone impostazioni iniziali

- **Ore obiettivo:** quante ore deve raggiungere ogni gioco (es. 26). I giochi già oltre vengono saltati.
- **Giochi contemporanei:** fino a 30 (Steam ne permette 32 per account; il programma te ne lascia 2).
- **Lista di esclusione:** lascia dentro i giochi con anti-cheat.

Dettagli di ogni campo: [Riferimento impostazioni](it-Settings-Reference).

## Nodo vivo nella panoramica (4.0.0)

- **Uno sguardo dice che cosa è in corso:** ogni gioco attivo è un punto di luce che viaggia lungo i fili d’acciaio, arancione per le ore e blu per gli obiettivi. Un punto verde è in viaggio mentre si aggiungono pacchetti gratuiti. Finché qualcosa è in corso, il nodo stesso ondeggia nello spazio; altrimenti resta fermo, acciaio freddo, e non usa potenza di calcolo.
- **Le novità come luce:** ogni nuovo obiettivo manda un anello di luce blu attraverso tutto il nodo, ogni nuovo pacchetto gratuito uno verde.
- **Scegli tu:** nelle impostazioni, sotto “Design”, il nodo può muoversi, stare fermo o essere disattivato. In una finestra piccola passa nel riquadro “In corso ora”, così l’elenco non perde nessuna riga.

## La nuova finestra è fluida (2.0.7)

- **Temi e pagine:** un nuovo tema non blocca più la finestra. Ciò che vedi cambia subito, il resto segue. Pagine e menu si aprono senza animazioni lente, e i gruppi grandi di impostazioni si formano poco a poco.
- **Luce rotante:** una cometa lenta ora scorre in modo uniforme invece di procedere a scatti.
- **Elenchi:** tutti i giochi in corso sono verdi. Un clic nello spazio vuoto toglie la selezione, che resta sul suo gioco quando l’elenco si accorcia o si allunga. Invio apre il gioco selezionato, il menu del gioco segnala una licenza mancante e la copia di un AppID viene confermata.
