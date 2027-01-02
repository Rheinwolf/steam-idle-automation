# Riferimento impostazioni

Tutte le impostazioni sono salvate in `config.json` nella cartella dati. Il nome in `code` è la chiave nel file.

Su uno schermo largo la pagina Impostazioni mostra i gruppi su un massimo di tre colonne: Python da circa 2100 px di larghezza della finestra (due da 1300 px). Le finestre più strette mantengono una colonna.

## Generale
| Chiave | Predefinito | Significato |
|---|---|---|
| `api_key` | vuoto | chiave Steam Web API (facoltativa, 32 caratteri) |
| `steam_id` | auto | il tuo SteamID64 di 17 cifre |
| `language` | auto | lingua del programma: vuoto = lingua di sistema (altrimenti inglese), oppure uno tra `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; vale dopo un riavvio (1.4.0) |
| `language_autofetch` | sì | Scarica da sé le lingue mancanti. La lingua scelta, una non più attuale dopo un aggiornamento e quella di un telefono che la chiede. Se disattivato, solo quando lo dici tu. (3.6.0) |
| `setup_show` | `first` | Mostra l'assistente di configurazione: `first` (Solo la prima volta), `always` (A ogni avvio), `never` (Mai). Percorre passo dopo passo le impostazioni più importanti. Non si apre mai da solo all'avvio del computer o dopo un aggiornamento. (2.9.1) |
| `steam_path` | auto | cartella di Steam |
| `steam_library` | `steamclient` | `steamclient` = lo `steamclient64.dll` di Steam (consigliato); `game` = debug: lo `steam_api64.dll` di un gioco, altrimenti quello di Steam. Il vecchio `auto` diventa `steamclient` |
| `check_updates` | sì | `update_mode` = `off`: Cercare comunque nuove versioni e solo avvisarmi |
| `update_mode` | `load` | Aggiornamenti automatici: `off` = Disattivati, `load` = Solo scaricare e avvisarmi quando l'aggiornamento è pronto (consigliato), `auto` = Installare da solo, i giochi in corso continuano (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Cerca aggiornamenti all'avvio del programma / Mentre è in esecuzione, cerca aggiornamenti: `every` = A intervalli regolari (consigliato), `push` = Appena esce una versione (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Cerca ogni (1–999) / Unità: `minutes` = minuti, `hours` = ore, `days` = giorni, `weeks` = settimane, `months` = mesi (30 giorni) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: per sicurezza, cercare comunque ogni (ore) / Push: dopo il messaggio, attendere un tempo casuale fino a (secondi) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Momento adatto: `unused` = Quando non uso questo programma da un po' (consigliato), `away` = Quando nessuno è al PC (né mouse né tastiera), `no_games` = Quando qui non è in corso nessun gioco, `start` = Solo subito dopo l'avvio del programma, `now` = Subito, appena scaricato / Attendere questo tempo senza utilizzo (minuti) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Installare solo in certe ore del giorno / Dalle (ora, 0-23) / Alle (ora, 0-23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Preavviso (secondi, 0 = nessuno) / “Più tardi” significa: di nuovo dopo (ore) / Dirmi dopo che cosa è stato installato (1.7.7) |
| `qt_update_note` | `system` | Mostra gli avvisi di aggiornamento: `system` = Come notifica di Windows, `window` = Nella finestra del programma, `both` = Entrambi. Se Windows trattiene la notifica (disattivata, sessione di concentrazione), compare nella finestra. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Pulsante di aggiornamento nella barra del titolo / Pulsante delle novità nella barra del titolo (2.3.5) |
| `qt_title_click` | `now` | Clic su “Aggiorna a v…”: `now` = Aggiorna subito, `window` = Mostra prima le novità (2.3.5) |
| `qt_update_card` | true | Piccola scheda mentre la finestra è via per un aggiornamento. Dice che è in corso un aggiornamento. Non compare se la finestra era nascosta o ridotta a icona. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Installare solo versioni uscite da almeno (ore) / Lasciare almeno questo tempo tra due aggiornamenti automatici (ore) (1.7.7) |
| `update_unfinished` | `previous` | Quando l'ultima versione è ancora in preparazione: `previous` = Prendi l'ultima versione completa (consigliato), `wait` = Aspetta l'ultima versione, `early` = Prendila appena c'è il file per questo PC (1.7.1) |
| `update_pending_minutes` | 15 | Mentre una versione è in preparazione, ricontrolla ogni (minuti) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Lingua del registro delle modifiche ("" = Come il programma) / Registro: mostra anche l’app per telefono / Registro: mostra anche le righe sui nuovi test (1.7.1) |
| `update_back_updates` | "stay" | Aggiornamenti automatici dopo un ritorno indietro: `stay` = Disattivati, ma avvisami delle nuove versioni / `quiet` = Disattivati, senza cercare nuove versioni / `keep` = Lasciarli come sono (può tornare subito alla versione nuova) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Copia impostazioni ed elenchi prima di tornare indietro / Quante di queste copie tenere, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Un Setup avviato da te può aggiornare il programma mentre è in uso: i giochi continuano e il programma si riavvia da solo. Disattivato: il Setup chiede e chiude prima il programma, come finora. In quel caso i giochi si fermano. / Attendere il Setup al massimo (minuti), 1–60 (1.7.3) |
| `autostart` | no | avvia con il PC (una voce di accesso per edizione) |
| `autostart_resume` | sì | dopo un riavvio, riprendi le modalità in corso |
| `autostart_minimized` | sì | avvia ridotto a icona all'avvio con il PC |
| `autostart_delay` | 60 | secondi di attesa dopo l'accesso prima di riprendere (0–900); attende anche Steam |
| `start_order` | `staged` | `staged` = prima finestra e panoramica, il resto uno alla volta, `together` = tutto insieme (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: secondi di attesa dopo la panoramica (0–120) |
| `start_pause_seconds` | `2` | `staged`: secondi tra due parti (0–60) |
| `start_limit_seconds` | `90` | `staged`: continua senza la panoramica dopo questi secondi (10–600) |
| `start_pages` | `quiet` | Pagine dietro la panoramica: `quiet` = Prepararle in un momento tranquillo dopo l'avvio (consigliato) · `needed` = Solo quando le apro (risparmia memoria) · `together` = Tutte prima che appaia la finestra (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Riposo del mouse prima della pagina successiva (secondi) (0–30) (2.5.6) |
| `close_action` | chiedi | cosa fa la X della finestra: `ask` (chiedi), `tray` (continua accanto all'orologio) o `quit` (esci) |
| `minimize_to_tray` | off | anche il pulsante Riduci nasconde la finestra accanto all'orologio |
| `tray_always` | sì | Mostra sempre l'icona accanto all'orologio finché il programma è aperto (1.8.7) |
| `tray_keep_shown` | sì | Mantieni l'icona attiva nelle impostazioni della barra delle applicazioni (2.7.0) |
| `remember_window` | on | riapri sullo stesso monitor, nello stesso punto e della stessa dimensione, ingrandita/a schermo intero come l'ultima volta |
| `stop_all_buttons` | `both` | Pulsanti nella finestra (1.9.7): `both` = Entrambi (consigliato) / `stop` = Solo «Ferma tutto» / `quit` = Solo «Ferma tutto ed esci» / `none` = Nessuno (restano nel menu accanto all'orologio) |
| `stop_all_hold` | `manual` | Avvii automatici dopo: `manual` = Fermi finché non avvio qualcosa (consigliato) / `minutes` = Fermi per un tempo fisso / `none` = Subito permessi (una pianificazione può riavviare) |
| `stop_all_hold_minutes` | 60 | Minuti di pausa |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Cosa ferma «Ferma tutto»: `playtime` = Tempo di gioco / `achievements` = Achievement / `free` = Free Packages / `cards` = Carte collezionabili / `tools` = Mercato, codici e pulizia licenze / `events` = Assistente eventi / `pictures` = Caricamento immagini del negozio / `scans` = Ricerche (catalogo, lista gratis, prezzi, desideri) |
| `stop_all_ask` | `never` | Chiedi prima di fermare: `never` = Mai, basta un clic (consigliato) / `running` = Solo se c'è qualcosa in corso / `always` = Sempre |
| `stop_quit_ask` | `never` | Chiedi prima di fermare e uscire: `never` = Mai, basta un clic (consigliato) / `running` = Solo se c'è qualcosa in corso / `always` = Sempre |
| `stop_quit_wait_seconds` | 15 | Secondi concessi ai giochi per chiudersi bene |
| `stop_quit_resume` | on | Il prossimo avvio automatico riprende ciò che era in corso |
| `stop_quit_server` | on | Chiudi anche una modalità server in background |
| `ui_window` | `qt` | Python (da 1.5.8 a 2.2.7): quale finestra si apriva. Senza effetto dalla 2.2.8, c’è solo la finestra Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, colori personali e luce in movimento (posizione, stile, colori, velocità, larghezza …) |
| `rgb_sync` (2.0.9) | no | Python: Sincronizza l'illuminazione del PC con l'app. Sperimentale: non ancora provato con veri dispositivi RGB. Che funzioni o no, faccelo sapere con una issue su GitHub. |
| `rgb_source` | `auto` | Connessione: `auto` = Automatico: OpenRGB, altrimenti Windows, `openrgb` = Solo OpenRGB, `windows` = Solo l'illuminazione dinamica di Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Indirizzo del server OpenRGB / Porta del server OpenRGB |
| `rgb_effect` | `app` | Effetto: `app` = Come nella finestra, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Colori: `app` = Come nella finestra, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Come si distribuisce la luce: `device` = Ogni dispositivo mostra un giro completo, `chain` = Una luce attraversa tutti i dispositivi, `same` = Tutte le lampade dello stesso colore |
| `rgb_when` | `always` | Quando il PC si illumina: `always` = Sempre, `window` = Solo quando questa finestra è in primo piano, `games` = Solo mentre sono in corso dei giochi |
| `rgb_brightness` | 100 | Luminosità (percento), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Secondi per giro (0 = come nella finestra) / Immagini al secondo (30 consigliato) |
| `rgb_reverse` / `rgb_restore` | no / sì | Gira al contrario / Ripristina poi l'illuminazione precedente |
| `rgb_skip` | [] | Dispositivi che partecipano: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): scorrimento fluido, arresto su righe intere, righe per scatto della rotella, altezza delle righe, dimensione del testo |
| `qt_font` | `""` | Caratteri – Carattere del testo (3.6.1) |
| `qt_font_title` | `""` | Caratteri – Carattere dei titoli (3.6.1) |
| `qt_font_list` | `""` | Caratteri – Carattere degli elenchi (3.6.1) |
| `qt_font_mono` | `""` | Caratteri – Carattere di codice e cifre (3.6.1) |
| `font_folders` | `[]` | Caratteri – Cartelle proprie (3.6.1) |
| `font_web` | sì | Caratteri – Mostra i caratteri liberi da caricare (3.6.1) |
| `font_shuffle` | `false` | Caratteri – Cambia carattere a caso (3.6.6) |
| `font_shuffle_every` | `1` | Caratteri – Cambia ogni (3.6.6) |
| `font_shuffle_unit` | `"days"` | Caratteri – Unità (3.6.6) |
| `font_shuffle_from` | `"program"` | Caratteri – Tra quali caratteri (3.6.6) |
| `font_shuffle_parts` | `"one"` | Caratteri – Che cosa cambia (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Caratteri – Quali tipi (3.6.6) |
| `font_shuffle_start` | `false` | Caratteri – Anche a ogni avvio del programma (3.6.6) |
| `font_shuffle_fair` | `true` | Caratteri – Nessuno due volte prima che siano usciti tutti (3.6.6) |
| `font_shuffle_tell` | `true` | Caratteri – Indica brevemente qual è il carattere attuale (3.6.6) |
| `font_favourites` | `[]` | Caratteri – Preferiti (3.6.6) |
| `font_sample` | `""` | Caratteri – Il tuo testo di prova (3.6.6) |
| `font_sample_size` | `22` | Caratteri – Il tuo testo di prova (px) (3.6.6) |
| `font_sample_list` | `false` | Caratteri – Anche nell'elenco (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom degli elenchi e di tutta la finestra in percento, menu con i nomi |
| `qt_zoom_snap` | `true` | Gli scatti dello zoom si allineano a righe intere (consigliato) (3.0.5) |
| `qt_zoom_rows` | `1` | Righe in più o in meno per scatto di zoom (1 consigliato), 1–5 (3.0.5) |
| `review_top` | 8 | Riepilogo dell’anno: Giochi nell’elenco degli incarichi (3–12) (Python, 1.9.8) |
| `review_ach_runs` | sì | Riepilogo dell’anno: Conta le sessioni che sbloccano solo achievement (Python, 1.9.8) |
| `review_names` | sì | Riepilogo dell’anno: Mostra i nomi dei giochi (anche nelle immagini salvate) (Python, 1.9.8) |
| `review_humor` | sì | Riepilogo dell’anno: Referenze con una strizzata d’occhio (Python, 1.9.8) |
| `review_animate` | sì | Riepilogo dell’anno: Pagine e timbro animati (Python, 1.9.8) |
| `review_remind` | sì | Riepilogo dell’anno: Ricordalo intorno a Capodanno (Python, 1.9.8) |
| `review_steam` | sì | Riepilogo dell’anno: Pagina con i numeri di Steam Replay. Chiede a Steam il tuo Replay quando apri il riepilogo dell’anno. Non ne viene salvato nulla. (2.6.8) |
| `review_steam_compare` | sì | Riepilogo dell’anno: Mostra accanto i numeri dell’app (2.6.8) |
| `review_steam_months` | sì | Riepilogo dell’anno: Ore al mese, contate da Steam (2.6.8) |
| `review_steam_top` | 5 | Riepilogo dell’anno: Giochi più giocati, contati da Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Riepilogo dell’anno: Apri la pagina di Steam: `browser` = nel browser, `steam` = in Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / sì | Python: Sensazione dello scorrimento: `direct` = Parte subito, finisce dolcemente (consigliato), `soft` = Parte e finisce dolcemente / Tieni pronte le righe disegnate (scorrimento più fluido, consigliato) (1.7.2) |
| `row_numbers` | sì | Python: Numera le righe degli elenchi di giochi (solo un riferimento durante lo scorrimento, non ordina nulla) (1.7.6) |
| `test_appid` | 480 | gioco del pulsante di prova |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | sì / no / no | Chiedere prima di cambiare / Mostrare i nomi di accesso / Consentire anche account senza accesso memorizzato (Steam chiederà la password) |
| `account_after` | `none` (`same`, `last`) | Account Steam – Dopo il cambio: `none` = Non avviare nulla, `same` = Continuare ciò che era in esecuzione, `last` = Avviare ciò che girava per ultimo su quell'account |
| `account_parts` | `lists, free, targets, library` | Separato per ogni account: `lists` = Giochi completati, `free` = Cronologia dei Free Packages, `targets` = Impostazioni di tempo di gioco e achievement, `library` = Esclusioni e filtri della libreria |
| `account_start_steam` / `account_silent` / `account_go_online` | sì / sì / sì | Riavviare Steam dopo / Avviare Steam ridotto a icona / Disattivare la modalità offline di Steam per l'account |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | no / 60 / 120 / 10 | Terminare Steam forzatamente se non si chiude (i salvataggi cloud possono essere incompleti) / Secondi di attesa per la chiusura di Steam / Secondi di attesa per l'accesso / Copie da conservare (0 = tutte) |
| `shots_show` | `all` | Screenshot: `all` = Tutte le immagini, `local` = Solo quelle non caricate, `uploaded` = Solo quelle caricate, `unlisted` = Solo quelle assenti dall'elenco di Steam |
| `shots_sort` | `newest` | Screenshot – Ordine: `newest` = Prima le più recenti, `oldest` = Prima le più vecchie, `largest` = Prima le più grandi, `smallest` = Prima le più piccole |
| `shots_double` / `workshop_double` | `open` / `web` | Doppio clic: `open` = Apri, `folder` = Apri cartella, `steam` = Gestione screenshot di Steam / `web` = Pagina del Workshop, `steam` = Apri in Steam, `folder` = Apri cartella |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / sì / no | Larghezza dell'anteprima in pixel / Leggi all'apertura della pagina / Mostra tutti gli account Steam di questo PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / sì / sì | Esportazione: `zip` = Un file ZIP, `folder` = Una cartella / Nomina i file per gioco e data / Una cartella per gioco |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Aggiunta di immagini: `file` = Usa la data del file, `now` = Usa la data di oggi / Qualità JPG in percentuale / Lato più lungo in pixel (0 = il massimo consentito da Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Cartella dei backup / Backup da conservare (0 = tutti) |
| `workshop_show` / `workshop_titles` | `all` / sì | Workshop: `all` = Tutti gli elementi, `outdated` = Solo con aggiornamento in attesa, `problems` = Solo con un problema, `orphan` = Solo giochi non installati / Chiedi a Steam nomi e ultime versioni |
| `event_mode` | `remind` (`off`, `auto`) | Eventi di Steam – Che cosa può fare l'app: `off` = Niente, `remind` = Solo ricordarmelo (non cambia nulla su Steam), `auto` = Scorrere la lista e prendere gli oggetti gratuiti da sola |
| `event_queue_type` | `new` (`soon`, `releases`) | Eventi di Steam – Quale lista: `new` = Novità per te, `soon` = In arrivo, `releases` = Tutte le nuove uscite |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | sì / no / sì / sì / sì | Eventi di Steam – Scorri la lista delle scoperte quando i saldi danno qualcosa in cambio / Anche senza saldi (non dà nulla) / Prendi l'adesivo gratuito del giorno, se i saldi ne hanno uno / Messaggio su questo PC / Messaggio sul telefono |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Eventi di Steam – Ore tra due controlli [1–48] / Non prima di quest'ora del giorno (0–23) [0–23] / Numero massimo di liste al giorno [1–10] / Pausa per gioco in secondi [1–60] / Annuncia con questi giorni di anticipo (0 = solo all'inizio) [0–14] / Avvisa questi giorni prima della fine (0 = mai) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Eventi di Steam – Avvisami per: `sale` = Inizio di grandi saldi, `open` = Oggetti ancora da prendere oggi, `ending` = Fine dei saldi con oggetti mancanti, `awards` = Steam Awards, `nextfest` = Next Fest con demo gratuite, `fest` = Festival a tema |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | sì / sì / sì / sì / sì | Giochi gratis di altri negozi – Cerca giochi gratis di altri negozi / Ricontrolla poco dopo l'inizio di un gioco annunciato / Mostra anche i giochi annunciati / Messaggio su questo PC / Messaggio sul telefono |
| `gw_stores` | `epic, gog, prime` | Giochi gratis di altri negozi – Negozi: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Giochi gratis di altri negozi – Avvisami per: `new` = nuovi giochi gratis, `ending` = offerte in scadenza, `next` = giochi annunciati |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Giochi gratis di altri negozi – Controlla ogni (ore) [1–168] / "In scadenza" da (ore prima della fine) [1–72] |
| `gw_prime_days` | 34 | Giochi gratis di altri negozi – Tieni i giochi Prime nell'elenco per (giorni) [7–120]. Amazon indica solo il giorno di inizio di un gioco, mai la fine. Dopo questi giorni il gioco esce dall'elenco; potrebbe essere ancora disponibile. |
| `gw_extras` / `gw_hide_done` | no / no | Giochi gratis di altri negozi – Mostra anche i contenuti extra gratis (DLC) / Nascondi i giochi che ho già |
| `gw_country` | – | Giochi gratis di altri negozi – Paese del negozio. Due lettere, decide la valuta (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | sì / sì / sì / sì | Calendario delle uscite – Tenere d'occhio le date di uscita della lista dei desideri / Ricontrollare poco dopo l'ora di uscita prevista / Messaggio su questo PC / Messaggio sul telefono |
| `cal_tell` | `soon, out, moved, dated` | Calendario delle uscite – Avvisami per: `soon` = Uscita vicina, `out` = È uscito, `moved` = Data spostata, `dated` = Data annunciata |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Calendario delle uscite – Ricordamelo tanti giorni prima [1–60] / Promemoria aggiuntivo, giorni prima (0 = nessuno) [0–180] / Promemoria non prima delle (ora) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | sì / sì / sì / sì | Calendario delle uscite – Anche DLC, colonne sonore e software / Anche le uscite in accesso anticipato / Anche i giochi con solo mese, trimestre o anno / Anche i giochi senza alcuna data |
| `cal_hours` / `cal_past_days` | 12 / 30 | Calendario delle uscite – Controlla ogni (ore) [1–168] / Mostrare ancora i giochi usciti per (giorni) [0–365] |
| `cal_view` | `month` | Calendario delle uscite – Il calendario si apre come: `month` = Mese, `list` = Elenco |
| `cal_week` | `auto` | Calendario delle uscite – La settimana inizia di: `auto` = Come nel sistema, `monday` = Lunedì, `sunday` = Domenica |
| `gn_on` | sì | Novità dei tuoi giochi – Raccogli le novità dei miei giochi (3.2.4) |
| `gn_games` | `all` | Novità dei tuoi giochi – Guarda in: `all` = tutti i giochi della libreria / `played` = giochi a cui ho giocato / `recent` = giochi delle ultime due settimane (3.2.4) |
| `gn_notify` | `star` | Novità dei tuoi giochi – Avvisami delle novità di: `off` = nessun gioco / `star` = giochi con stella / `recent` = giochi delle ultime due settimane e con stella / `played` = tutti i giochi a cui ho giocato / `all` = tutti i giochi (3.2.4) |
| `gn_tell` | `patch, news` | Novità dei tuoi giochi – Avvisami per: `patch` = Note sulle patch / `news` = Novità / `press` = Stampa (3.2.4) |
| `gn_hours_recent` | 6 | Novità dei tuoi giochi – Giochi con stella e delle ultime due settimane: ogni (ore) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novità dei tuoi giochi – Altri giochi a cui ho giocato: ogni (ore) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novità dei tuoi giochi – Tutto il resto: ogni (ore) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novità dei tuoi giochi – Domande a Steam all'ora al massimo [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novità dei tuoi giochi – Pausa tra due domande (secondi) [1–60] (3.2.4) |
| `gn_each` | 5 | Novità dei tuoi giochi – Articoli più recenti per gioco [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novità dei tuoi giochi – Gli articoli lasciano l'elenco dopo (giorni) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novità dei tuoi giochi – Raccogli le novità in un messaggio (minuti, 0 = subito) [0–1440] (3.2.4) |
| `gn_press` | no | Novità dei tuoi giochi – Anche articoli della stampa (3.2.4) |
| `gn_guess` | sì | Novità dei tuoi giochi – Titoli come «Update 1.2» contano come note sulle patch, anche senza il segno di Steam (3.2.4) |
| `gn_translate` | sì | Novità dei tuoi giochi – Mostra il testo tradotto dove c'è (3.2.4) |
| `gn_open_reads` | sì | Novità dei tuoi giochi – Aprire un articolo lo segna come letto (3.2.4) |
| `gn_unread` | no | Novità dei tuoi giochi – Comincia solo con i non letti (3.2.4) |
| `gn_view` | `all` | Novità dei tuoi giochi – Mostra per primo: `all` = Tutto / `patch` = Note sulle patch / `news` = Novità / `press` = Stampa (3.2.4) |
| `gn_desktop` | sì | Novità dei tuoi giochi – Messaggio su questo PC (3.2.4) |
| `gn_phone` | sì | Novità dei tuoi giochi – Messaggio sul telefono (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | sì / sì / sì | Allarme – Controlla il tempo di gioco (consigliato) / Avvisa se Steam non aggiunge tempo di gioco / Avvisa se l'app e Steam mostrano ore diverse |
| `tripwire_minutes` | 120 | Allarme – Minuti senza nuovo tempo prima dell'avviso (30–1440, consigliato 120) |
| `tripwire_diff_hours` | 3 | Allarme – Differenza ammessa in ore (0,5–100, consigliato 3) |
| `tripwire_check_minutes` | 10 | Allarme – Chiedi a Steam ogni … minuti (5–120, consigliato 10) |
| `tripwire_confirm` | 3 | Allarme – Controlli di fila prima dell'avviso (1–20, consigliato 3) |
| `tripwire_repeat_hours` | 24 | Allarme – Ricorda lo stesso problema dopo … ore (0 = mai, consigliato 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | sì / sì / sì / sì | Allarme – Impara quanto tarda di solito Steam e aspetta di più se serve (consigliato) / Avvisa anche quando torna tutto a posto / Messaggio su questo PC / Messaggio sul telefono |
| `tripwire_restart` | sì | Allarme – Chiudi e riavvia un gioco che Steam non conta più (2.8.6) |
| `tripwire_catch_up` | sì | Allarme – Recupera il tempo che manca su Steam (2.8.6) |
| `tripwire_tries` | 2 | Allarme – Tentativi per gioco prima di rinunciare (2.8.6) |
| `tripwire_done_minutes` | 30 | Allarme – Giochi finiti: scarto ammesso in minuti (2.8.6) |
| `tripwire_ignore` | vuoto | Allarme – Non controllare mai questi giochi (AppID separati da virgole) |
| `dice_state` | `any` | A cosa gioco oggi? – Quali giochi (2.8.0): `any` = tutti, `new` = mai giocati davvero, `started` = iniziati, `forgotten` = dimenticati |
| `dice_players` | `any` | A cosa gioco oggi? – Chi gioca: `any` = indifferente, `solo` = da solo, `coop` = insieme (co-op), `couch` = sullo stesso divano, `multi` = multigiocatore |
| `dice_installed` / `dice_genres` | `any` / `[]` | A cosa gioco oggi? – Installati: `any`, `yes`, `no` / Genere |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | A cosa gioco oggi? – Finito in massimo … ore [0–500] / Finito in almeno … ore [0–500] / Almeno … % di recensioni positive [0–100]; 0 = indifferente |
| `dice_count` | 1 | A cosa gioco oggi? – Giochi per lancio [1–6] |
| `dice_weight` | `equal` | A cosa gioco oggi? – Esce più spesso: `equal` = tutti uguali, `new` = poco giocati, `reviews` = ben recensiti, `short` = veloci da finire, `forgotten` = fermi da tempo |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | A cosa gioco oggi? – “Mai giocato davvero” fino a … ore [0–100] / “Dimenticato” dopo … giorni senza giocare [1–3650] / Non ripetere le ultime … proposte [0–500] |
| `dice_real` / `dice_free` / `dice_family` | sì / sì / sì | A cosa gioco oggi? – Contare solo il gioco vero: togliere il tempo accumulato da questa app / Anche giochi gratuiti / Anche giochi della famiglia di Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | no / no / no / no / no / sì | A cosa gioco oggi? – Anche programmi / Anche strumenti / Anche demo / Anche colonne sonore e altri extra / Anche giochi di cui mancano i dati / Far rotolare il dado |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Calcolatore di rimonta – Le mie ore al giorno (3.0.8): `nonstop` = 24 ore su 24, `weeks` = come nelle ultime due settimane, `own` = numero personale [1–24] |
| `chase_lead` | 1 | Calcolatore di rimonta – Ore di vantaggio che valgono come sorpasso |
| `chase_still` / `chase_same` / `chase_nonstop` | sì / sì / sì | Calcolatore di rimonta – Mostra questi casi: Se si ferma / Se continua così / Se gioca 24 ore su 24 |
| `chase_sort` | `hours` | Calcolatore di rimonta – Ordine: `hours` = prima chi ha più ore, `soon` = prima chi superi prima |
| `chase_refresh_hours` | 12 | Calcolatore di rimonta – Rileggi i profili pubblici dopo … ore (0 = solo con il pulsante) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Calcolatore di rimonta – Cerca un gioco (AppID) / Giocatore |
| `dice_conds` / `dice_match` | `[]` / `all` | A cosa gioco oggi? – Condizioni personali / Un gioco corrisponde se soddisfa: `all` = tutte le condizioni, `any` = almeno una condizione |
| `dice_never` / `dice_last` | `[]` / `[]` | A cosa gioco oggi? – Mai proposti (AppIDs) / Non ripetere le ultime … proposte (AppIDs) |
| `awake_on` | sì | Sospensione del PC – Tieni il PC attivo finché qualcosa è in corso (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Sospensione del PC – Tieni attivo per: `playtime` = Tempo di gioco, `achievements` = Obiettivi, `free` = Pacchetti gratuiti, `cards` = Farm di carte |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | no / sì / no / no | Sospensione del PC – Lascia acceso anche lo schermo / Anche mentre qualcosa è solo in attesa (tuo gioco, orario, internet, Steam) / Anche mentre attende solo nuovi giochi / Anche a batteria |
| `awake_battery_min` | 30 | Sospensione del PC – A batteria solo fino a (%) [5–100] |
| `inv_on` | no | Invisibile agli amici – Nascondimi agli amici mentre i giochi girano (3.2.9) |
| `inv_status` | `invisible` | Invisibile agli amici – Stato nel frattempo: `invisible` = Invisibile, la chat resta attiva (consigliato) / `offline` = Offline, senza chat (3.2.9) |
| `inv_after` | `before` | Invisibile agli amici – Stato dopo: `before` = Come prima (consigliato) / `online` = Online / `away` = Assente / `busy` = Occupato / `nothing` = Restare nascosto (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Invisibile agli amici – Nascondimi durante: `playtime` = Tempo di gioco / `achievements` = Obiettivi / `cards` = Farm di carte (3.2.9) |
| `inv_paused` | sì | Invisibile agli amici – Restare nascosto durante le pause (3.2.9) |
| `inv_own` | no | Invisibile agli amici – Mostrami quando gioco io (3.2.9) |
| `inv_delay` | 60 | Invisibile agli amici – Ritorno dopo l'ultimo gioco (secondi) [0–3600] (3.2.9) |
| `inv_respect` | sì | Invisibile agli amici – Non toccare il mio stato se l'ho cambiato nel frattempo (3.2.9) |
| `inv_strict` | no | Invisibile agli amici – Avviare i giochi solo quando sono nascosto (3.2.9) |
| `inv_window` | no | Invisibile agli amici – Solo in certe ore (3.2.9) |
| `inv_from` | 8 | Invisibile agli amici – Dalle (ora) [0–23] (3.2.9) |
| `inv_to` | 18 | Invisibile agli amici – Alle (ora) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Invisibile agli amici – Avviso su PC e telefono: `trouble` = Solo se qualcosa va storto / `all` = Ogni volta / `none` = Mai (3.2.9) |
| `after_action` | `none` | Sospensione del PC – Quando tutto è finito: `none` = Restare acceso, `sleep` = Sospensione, `hibernate` = Ibernazione, `shutdown` = Arresto |
| `after_parts` | `playtime, achievements, free, cards` | Sospensione del PC – Devono essere finiti |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Sospensione del PC – Nessuno a mouse e tastiera da (minuti, 0 = ignora) [0–240] / Conto alla rovescia per annullare (secondi) [30–3600] / «Più tardi» attende (minuti) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | no / sì / no | Sospensione del PC – La fine della fascia oraria vale come finito / Attendi finché un altro programma tiene attivo il PC (film, download) / Ogni volta (altrimenti solo una volta, poi resta acceso) |
| `after_window` / `after_from` / `after_to` | no / 22 / 7 | Sospensione del PC – Solo in certe ore / Dalle (ora) / Alle (ora) |
| `after_desktop` / `after_phone` | sì / sì | Sospensione del PC – Messaggio su questo PC / Messaggio sul telefono |
| `cost_on` | sì | Costi dell'elettricità – Mostra i costi dell'elettricità (3.0.9) |
| `cost_watts` | 60 | Costi dell'elettricità – Consumo del PC durante l'idle (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Costi dell'elettricità – Prezzo per kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Costi dell'elettricità – Il PC sarebbe acceso comunque?: `never` = No, è acceso solo per l'idle, `hours` = Sì, in certe ore, `always` = Sì, sempre (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Costi dell'elettricità – Acceso comunque dalle (ora) / Acceso comunque fino alle (ora) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Costi dell'elettricità – In questi giorni: `0` = Lun, `1` = Mar, `2` = Mer, `3` = Gio, `4` = Ven, `5` = Sab, `6` = Dom (3.0.9) |
| `cost_extra_watts` | 5 | Costi dell'elettricità – Consumo in più dell'idle quando il PC è già acceso (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Costi dell'elettricità – Che cosa conta: `playtime` = Tempo di gioco, `achievements` = Obiettivi (3.0.9) |
| `cost_main` | `month` | Costi dell'elettricità – Numero grande: `today` = Oggi, `week` = Ultimi 7 giorni, `month` = Questo mese, `year` = Quest'anno, `all` = Tutto il registrato (3.0.9) |
| `cost_night` | no | Costi dell'elettricità – Secondo prezzo in certe ore (tariffa notturna) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Costi dell'elettricità – Secondo prezzo per kWh [0–10000] / Secondo prezzo dalle (ora) / Secondo prezzo fino alle (ora) (3.0.9) |
| `net_watch` | sì | Internet assente – Rileva quando manca internet (consigliato) (2.5.1) |
| `net_check_minutes` | 1 | Internet assente – Controlla internet ogni … minuti (1–60, consigliato 1) (2.5.1) |
| `net_compare` | sì | Internet assente – Confronta poi con Steam (consigliato) (2.5.1) |
| `net_compare_minutes` | 120 | Internet assente – Minuti concessi a Steam per aggiornare (30–720, consigliato 120) (2.5.1) |
| `net_catch_up` | sì | Internet assente – Recupera tempo di gioco e achievement mancanti (consigliato) (2.5.1) |
| `net_min_minutes` | 2 | Internet assente – Segnala solo interruzioni da … minuti (0–120, consigliato 2) (2.5.1) |
| `net_note_back` | sì | Internet assente – Avvisa quando torna internet (consigliato) (2.5.1) |
| `net_note_result` | sì | Internet assente – Avvisa con l'esito del confronto (consigliato) (2.5.1) |
| `net_board` | sì | Internet assente – Mostra una volta l'esito nell'app del telefono (consigliato) (2.5.1) |
| `net_desktop` | sì | Internet assente – Messaggio su questo PC (2.5.1) |
| `net_phone` | sì | Internet assente – Messaggio sul telefono (2.5.1) |
| `net_keep` | sì | Internet assente – Conserva una cronologia delle interruzioni di internet. Ogni interruzione finisce nel database della cache di questo PC con inizio, fine e durata, più l'esito del confronto con Steam. PC e telefono la mostrano in «Internet e indirizzi IP». (2.8.5) |
| `net_keep_days` | 365 | Internet assente – Conserva le interruzioni (giorni). 0 = per sempre. Restano al massimo le 5.000 interruzioni più recenti. (2.8.5) |
| `net_keep_short` | sì | Internet assente – Annota anche le interruzioni brevi senza avviso (2.8.5) |
| `net_public_ip` | sì | Internet assente – Trova l'indirizzo su internet. Chiede a Cloudflare da quale indirizzo arriva questo PC, solo quando qualcuno guarda il riepilogo sul PC o sul telefono. Non viene inviato altro. (2.8.5) |

## Libreria
| Chiave | Predefinito | Significato |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | sì | cosa conta come libreria |
| `include_demos` | no | Demo. Disattivato: nessuna demo riceve tempo di gioco, in qualunque modo venga avviata. È Steam a dire che cosa è una demo, non il nome. (4.0.6) |
| `include_unclear` | no | Titoli che Steam non classifica. Steam non dice se sono demo. Finché questa opzione è disattivata, non ricevono tempo di gioco. (4.0.6) |
| `extra_appids` | vuoto | AppID aggiunti a mano |
| `excluded` | giochi anti-cheat | mai avviati |
| `hidden_games` | `[]` | Giochi nascosti (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Nascondi in: `library` = Tempo di gioco e obiettivi, `tools` = Statistiche, rapporti e strumenti, `files` = Salvataggi, screenshot e Workshop, `phone` = App del telefono, voce e IA (3.2.2) |
| `hide_running` | off | Mostra un gioco nascosto mentre è in esecuzione (3.2.2) |
| `hide_alone` | off | Non accumulare ore e non sbloccare obiettivi nei giochi nascosti (3.2.2) |
| `hide_sums` | on | Conta i giochi nascosti nei totali e nei progressi (3.2.2) |
| `hide_note` | on | Mostra sotto l’elenco quanti giochi sono nascosti (3.2.2) |
| `auto_refresh_minutes` | 3 | ricarica la libreria durante l'esecuzione, 0 = no |
| `watch_for_new_games` | sì | attesa invece di terminare |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | sì / sì / sì | Immagini dei giochi – Mostra le immagini nell'elenco della libreria / Cerca su Steam l'immagine dei giochi recenti / Colma le lacune con SteamGridDB (1.6.8) |
| `sgdb_key` | vuoto | Chiave SteamGridDB. Gratis: accedi lì con Steam e copia la chiave dalla pagina API. Viene salvata cifrata. |
| `pic_sgdb_style` | `any` | Stile delle immagini SteamGridDB: `any` = Più votate, qualsiasi stile, `alternate` = Altra grafica, `blurred` = Sfondo sfocato, `white_logo` = Logo bianco, `material` = Piatto e semplice, `no_logo` = Senza logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | disattivato / disattivato | Consenti immagini scherzose / Consenti immagini contrassegnate per adulti |
| `pic_retry_days` | 14 | Cerca di nuovo le immagini mancanti dopo (giorni), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | sì / sì / 256 | Python: Carica in memoria tutte le immagini salvate dopo l'avvio (consigliato) / Scarica in background da Steam le immagini mancanti di tutta la libreria (consigliato) / Memoria per le immagini (MB, 256 consigliato), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | sì | Mostra le immagini anche nella ricerca nel negozio e nei Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | disattivato / disattivato | Immagini di tutto il negozio di Steam / Sospeso da te (1.7.4) |
| `spic_scope` | `store` | Quali immagini: `store` = Tutto il negozio (prima libreria e lista dei desideri), `library` = Solo la mia libreria, `wishlist` = Solo la mia lista dei desideri (1.7.4) |
| `spic_size` | `normal` | Dimensione delle immagini: `small` = Piccola, 231 x 87 (circa 12 KB l'una), `normal` = Normale, 460 x 215 (circa 42 KB l'una, consigliato), `large` = Grande, 920 x 430 (circa 95 KB l'una) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | sì / sì / sì / sì / sì / sì | Immagini dei giochi / Immagini dei DLC / Immagini delle demo / Immagini dei software / Tutto il resto (colonne sonore, video, mod, hardware) / Anche ciò che non è ancora uscito (1.7.4) |
| `spic_min_reviews` | 0 | Solo giochi con almeno queste recensioni (0 = tutti) (1.7.4) |
| `spic_folder` | "" | Dove si trovano queste immagini (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Spazio massimo per queste immagini (GB, 0 = nessun limite) / Lascia sempre libero sull'unità (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Immagini contemporaneamente (6 consigliato) / Immagini al secondo al massimo (20 consigliato, non affatica i server di Steam) / Limite di velocità (Mbit/s, 0 = nessuno) (1.7.4) |
| `spic_when` | `always` | Quando caricare: `always` = Sempre, in background (consigliato), `idle` = Solo quando l'app non fa altro, `window` = Solo in certe ore (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Dalle (ora, 0–23) / Alle (ora, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | sì / 90 | In pausa mentre gioco (consigliato) / Cerca immagini cambiate dopo (giorni, 0 = mai) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | sì / sì / sì / sì / sì | Famiglia di Steam (giochi in prestito) (1.6.9) – Leggi la famiglia di Steam / Famiglia (in prestito) / Elenca anche i giochi prestabili a cui non ho mai giocato / Mostra la colonna "Proprietario" nella libreria / Leggi chi ha giocato a cosa e quando |
| `family_idle` / `family_achievements` | no / no | Tieni attivi i giochi in prestito (tempo di gioco) / Sblocca gli achievement nei giochi in prestito |
| `family_quiet_days` | 14 | Lascia stare un gioco se altri ci hanno giocato negli ultimi … giorni (0 = off) [0–365] |
| `family_min_copies` | 1 | Solo giochi che la famiglia possiede almeno … volte [1–6] |
| `family_max_parallel` | 0 | Giochi in prestito contemporaneamente (0 = nessun limite proprio) [0–32] |
| `family_guard_own_days` | 0 | Lascia stare anche i miei giochi condivisi se altri ci hanno giocato negli ultimi … giorni (0 = off) [0–365] |
| `family_skip_members` | vuoto | Non tenere mai attivi i giochi di queste persone (Nomi o SteamID64, separati da virgole) |
| `family_refresh_hours` | 24 | Chiedi di nuovo a Steam dopo … ore [1–720] |

## Ore di gioco
| Chiave | Predefinito | Significato |
|---|---|---|
| `skip_above_hours` | 100 | ore obiettivo, 0 = nessun obiettivo |
| `hours_per_game` | 12 | limite per sessione, 0 = nessuno |
| `max_parallel` | 30 | giochi contemporanei (1–32) |
| `slot_share` | no | Usa i posti achievement liberi per il tempo di gioco |
| `slot_share_total` | 32 | Posti per entrambe le modalità insieme (1–32) |
| `slot_share_pick` | `most_left` | Quale gioco fa posto: `most_left` = Il più lontano dall'obiettivo / `least_left` = Il più vicino all'obiettivo / `newest` = Avviato per ultimo / `longest_run` = In esecuzione da più tempo |
| `slot_share_same_game` | sì | Se il gioco in attesa è già in esecuzione, usa il proprio posto |
| `playlist_active` | `""` | Cosa gira (2.0.8): `""` = Tutta la libreria / `@paid` = Solo giochi a pagamento / `@free` = Solo giochi gratuiti / `@free_first` = Prima i gratuiti, poi quelli a pagamento / `@paid_first` = Prima quelli a pagamento, poi i gratuiti / `@touch` = Avviare ogni gioco per pochi minuti (3.0.3) / `id` = Playlist |
| `playlists` | `[]` | Playlist: `name`, `games` (≤ 32), `goal` = `endless` (finché non lo fermi) / `total` (finché ogni gioco ha X h) / `each` (X h per gioco, poi stop) / `app` (obiettivo delle impostazioni), `hours`, `parallel` (Giochi insieme (0 = automatico)), `order` = `list` (come in questa lista) / `app` (come scelto sopra la libreria), `excluded` (Avvia anche i giochi della lista di esclusione) |
| `playlist_paid` | `goal: app` | Solo giochi a pagamento: `goal`, `hours`, `parallel`, `unsold` (Anche giochi che Steam non vende più (prezzo ignoto)) |
| `playlist_split` | `goal: app` | Prima i gratuiti, poi quelli a pagamento / Prima quelli a pagamento, poi i gratuiti / Solo giochi gratuiti: `goal`, `hours`, `parallel`, `fill` (La tabella in basso può usare i posti lasciati liberi da quella in alto), `unknown` (Giochi senza prezzo), `family` (Giochi in prestito dalla famiglia) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Avviare ogni gioco per pochi minuti: Minuti per gioco, 1–600 (3.0.3) |
| `touch_games` | `all` | Quali giochi: `all` = Tutti i giochi insieme / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minuti in più, 0–30. Steam conta minuti interi e con un po' di ritardo. Una piccola riserva garantisce l'obiettivo. (3.0.3) |
| `touch_parallel` | `0` | Avviare ogni gioco per pochi minuti: Giochi insieme (0 = automatico), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Quando salvi mentre i giochi girano: `all` = Ferma tutti i giochi, poi riparti / `needed` = Riavvia solo i giochi il cui tempo cambia. Per le impostazioni con il pulsante Salva. Il tempo trascorso conta in ogni caso. (3.1.6) |
| `plan_active` | `""` | Quale piano gira: `id` (3.1.7) |
| `plans` | `[]` | Un piano è fatto di blocchi che girano uno dopo l'altro. Ogni blocco dice quali giochi, per quanto e in quale ordine. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Primo elenco di una vista: `all` = Tutti / `open` = Aperti / `done` = Completati / `skipped` = Saltati (3.0.3) |
| `list_start_when` | `switch` | Quando selezionarlo: `switch` = A ogni cambio di vista / `start` = Solo all'avvio, poi ogni vista ricorda il suo elenco (3.0.3) |
| `list_start_playtime` | `""` | Primo elenco di una vista – Tempo di gioco: `""` = Come per tutte le viste (3.0.3) |
| `list_start_achievements` | `""` | Primo elenco di una vista – Obiettivi: `""` = Come per tutte le viste / `checked` = Controllati (3.0.3) |
| `list_start_free` | `""` | Primo elenco di una vista – Pacchetti gratuiti: `""` = Come per tutte le viste (3.0.3) |
| `slot_share_resume` | `first` | I giochi in pausa riprendono: `first` = per primi, prima di tutti gli altri / `queue` = nell'ordine normale |
| `slot_share_batch` | 1 | Fai posto quando attendono tanti giochi |
| `slot_share_wait_minutes` | 60 | … o dopo tanti minuti di attesa (0 = mai) |
| `slot_share_keep_minutes` | 5 | Non mettere in pausa i giochi che finiscono entro (minuti) |
| `slot_share_min_run_minutes` | 0 | Lascia in esecuzione ogni gioco almeno (minuti) |
| `slot_share_return_seconds` | 30 | Restituisci il posto dopo (secondi) |
| `slot_share_slow_minutes` | 30 | Lo sblocco è considerato lento da (minuti per gioco) |
| `slot_share_slow_max` | 0 | Sblocchi lenti contemporanei (0 = nessun limite proprio) |
| `playtime_order` | `least_left` | ordine |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0,00 / 0 / `DE` / vuoto | obiettivo prezzo all'ora |
| `paid_on` | no | Prezzi pagati – Leggere da solo la cronologia acquisti (3.3.0) |
| `paid_days` | 1 | Prezzi pagati – Rileggere dopo giorni [1–30] (3.3.0) |
| `paid_else` | `regular` | Prezzi pagati – Giochi senza un acquisto noto: `regular` = Usa il prezzo normale di Steam / `current` = Usa il prezzo Steam di oggi / `none` = Lasciarli fuori (3.3.0) |
| `paid_split` | `price` | Prezzi pagati – Più giochi in un acquisto: `price` = Ripartire in base ai prezzi normali / `even` = Ripartire in parti uguali (3.3.0) |
| `paid_dlc` | no | Prezzi pagati – Aggiungere DLC e colonne sonore al prezzo del gioco (3.3.0) |
| `paid_gifts` | sì | Prezzi pagati – Contare i regali ad altri come spesa (3.3.0) |
| `paid_ingame` | sì | Prezzi pagati – Contare gli acquisti nei giochi come spesa (3.3.0) |
| `paid_guard` | sì | Prezzi pagati – La protezione rimborso conta dal vero giorno d'acquisto (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Prezzi pagati – Avvisami per: `deadline` = Il periodo di rimborso sta per finire / `cheaper` = Un gioco ancora rimborsabile costa meno (3.3.0) |
| `paid_tell_days` | 2 | Prezzi pagati – Avvisa giorni prima della scadenza [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Prezzi pagati – Avvisa da questa % in meno [1–90] (3.3.0) |
| `paid_desktop` | sì | Prezzi pagati – Messaggio su questo PC (3.3.0) |
| `paid_phone` | sì | Prezzi pagati – Messaggio sul telefono (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | tempo per finire il gioco come obiettivo (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | accesso a IGDB, colonna della libreria, giorni prima di chiedere di nuovo a IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | sì / 14 / 2,0 | protezione rimborso |
| `licence_check` / `licence_retry_days` | sì / 7 | Escludi i giochi senza licenza / Chiedi di nuovo a Steam dopo (giorni) [1–365] (1.7.5) |
| `dlc_check` | sì | Saltare gli obiettivi dei DLC che non sono sull'account (2.4.5) |
| `dlc_archived` | sì | Saltare anche gli obiettivi archiviati (2.4.5) |
| `dlc_button` | sì | Mostrare "DLC mancanti" sopra la lista (2.4.5) |
| `dlc_prices` | sì | Cercare il prezzo dei DLC mancanti (2.4.5) |
| `dlc_retry_days` | 7 | Ricontrollare questi giochi dopo (giorni) (2.4.5) |
| `dlc_click_minutes` | 10 | Ricontrollare dopo aver aperto un DLC in Steam (minuti) (2.4.5) |
| `dlc_price_hours` | 24 | Conservare i prezzi dei DLC mancanti (ore) (2.4.5) |
| `achs_on` | sì | Pagina "Set" nella finestra degli obiettivi (2.5.9) |
| `achs_run` | sì | La modalità automatica rispetta i traguardi (2.5.9) |
| `achs_goal` | 100 | Traguardo per set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Traguardo per set di DLC (%) (2.5.9) |
| `achs_pick` | common | Quali per primi sotto il 100 %: `common` = Prima i più comuni (consigliato), `rare` = Prima i più rari, `order` = Nell'ordine del gioco, `random` = A caso (2.5.9) |
| `achs_sort` | steam | Ordine dei set: `steam` = Come su Steam, `name` = Per nome, `least` = Prima i meno avanzati, `most` = Prima i più avanzati, `size` = Prima il set più grande (2.5.9) |
| `achs_show` | all | Set mostrati all'apertura: `all` = Tutti i set, `open` = Da fare, `done` = Al traguardo, `closed` = Irraggiungibili (2.5.9) |
| `achs_single` | sì | Anche per i giochi con un solo set (2.5.9) |
| `achs_column` | sì | Colonna "Set" nell'elenco degli obiettivi (2.5.9) |
| `achs_english` | no | Nomi dei set in inglese (2.5.9) |
| `pause_when_playing` / `pause_ignore` | sì / vuoto | pausa mentre giochi |
| `limit_watch` | sì | Avvisami quando avvio io un gioco e tutti i posti di Steam sono occupati (1.9.9) |
| `limit_watch_action` | `room` | Cosa succede allora: `tell` = Solo avvisarmi / `room` = Avvisarmi, e un gioco in idle fa posto |
| `limit_watch_pick` | `most_left` | Quale gioco fa posto: `most_left` = Il più lontano dall'obiettivo / `least_left` = Il più vicino all'obiettivo / `newest` = Avviato per ultimo / `longest_run` = In esecuzione da più tempo |
| `limit_watch_total` | 32 | Pieno oltre questo numero di giochi (1–32) |
| `limit_watch_seconds` | 5 | Controlla ogni (secondi) |
| `limit_watch_after_seconds` | 0 | Solo quando il mio gioco è attivo da (secondi) |
| `limit_watch_repeat_minutes` | 0 | Ricorda ogni (minuti, 0 = una volta per gioco) |
| `limit_watch_desktop` | sì | Notifica su questo PC |
| `limit_watch_phone` | sì | Messaggio nell'app del telefono |
| `limit_watch_room_default` | sì | Il passaggio unico a `room` (2.1.7) è fatto |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | sì / `pause` (`notify`) / `playtime, achievements, cards` | Gioco su un altro dispositivo |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Secondi tra due controlli / Minuti di attesa dopo la fine del gioco / Riprendi dopo questi minuti senza risposta (0 = continua ad aspettare) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | sì / sì / no / vuoto | Chiedi ai miei dispositivi Steam collegati (accesso a Steam) / Chiedi al profilo Steam (chiave Web API) / Conta anche i giochi non Steam (solo elenco dispositivi) / Dispositivi che non contano |
| `rank_card` | sì | Mostra il cacciatore di classifica nella pagina delle statistiche (1.9.5) |
| `rank_cards_first` | sì | Mostrare le schede dei numeri sopra il cacciatore di classifica (3.0.1) |
| `rank_view` | `all` | Conto alla rovescia e traguardi per: `all` = Tutto / `paid` = Solo giochi a pagamento / `known` = Conta per Steam (2.4.9) |
| `rank_table` | sì | Mostra la tabella «tutto / solo giochi a pagamento» (2.4.9) |
| `rank_goal_mode` | `list` | Traguardi: `list` = da un elenco / `step` = ogni tot ore |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Elenco dei traguardi. Separati da punto e virgola, va bene anche 50k. Con un nome diventa un rivale: Amico = 40k. I rivali contano in entrambi i modi. |
| `rank_step_hours` | 2000 | Un traguardo ogni … ore |
| `rank_step_rows` | 5 | Quanti mostrarne |
| `rank_far_goal` | 100000 | Secondo obiettivo accanto, in ore (0–100000000). Un obiettivo lontano con un proprio conto alla rovescia, accanto a quello della prossima tappa. 0 lo disattiva; una volta raggiunto, sparisce. |
| `rank_stripes` | `rows` | Colorare in modo alternato l'elenco di posizioni e traguardi: `rows` = una riga sì e una no / `columns` = una colonna sì e una no / `both` = righe e colonne / `off` = per niente (3.0.1) |
| `rank_clock` | `seconds` | Conto alla rovescia: `seconds` = al secondo / `minutes` = al minuto / `days` = in giorni |
| `rank_titles` | sì | Mostra il mio titolo |
| `rank_decimals` | 3 | Decimali del tempo di gioco totale (0–20). Per il numero grande nella pagina delle statistiche e nell'app per telefono; le schede piccole restano brevi. Steam conta solo i minuti, il programma conta dal vivo tutto ciò che è più fine. Il suo orologio si ferma ai nanosecondi: ps, fs e as sono puro spettacolo. |
| `rank_split` | sì | Da 4 decimali in poi, dividere in ore, minuti, secondi, millisecondi e così via |
| `rank_live_rate` | 10 | Aggiornamenti al secondo quando è diviso (1–30) |
| `rank_days` | `total` | Convertire sotto il tempo di gioco totale in giorni: `total` = Giorni con un decimale (730,4 giorni) / `split` = Giorni, ore, minuti e secondi / `off` = Disattivato |
| `rank_pace` | `auto` | Ritmo: `auto` = automatico / `measured` = misurato dall'app / `two_weeks` = ultime due settimane secondo Steam / `plan` = caso migliore (tutti i posti giorno e notte) |
| `rank_window_days` | 7 | Misura sugli ultimi … giorni |
| `rank_min_hours` | 12 | Fidati della misura dopo … ore |
| `rank_history_days` | 0 | Conserva la cronologia misurata per … giorni. 0 = per sempre. La cronologia è un numero all'ora, poi uno al giorno. |
| `rank_count_free` | sì | Conta i giochi gratuiti |
| `rank_count_apps` | sì | Conta i programmi |
| `rank_count_tools` | sì | Conta gli strumenti (4.0.6) |
| `rank_count_family` | no | Conta i giochi presi in prestito dalla famiglia |
| `rank_paid_unsold` | no | Conta come a pagamento i giochi non più in vendita (2.4.9) |
| `rank_ladder` | no | Chiedi il mio posto a Steam Ladder. Invia il tuo ID Steam e la tua chiave a steamladder.com, nient'altro. Tutto il resto qui sopra funziona anche senza. (2.1.2) |
| `ladder_key` | `""` | Chiave di Steam Ladder. Viene dal tuo account su steamladder.com. Viene salvata cifrata. |
| `rank_ladder_area` | `country` | Mostra i rivali: `country` = del mio paese / `region` = della mia regione (3.0.0) / `world` = di tutto il mondo |
| `rank_ladder_minutes` | 10 | Ricarica i numeri da Steam Ladder ogni … minuti. 0 = solo con il pulsante. (3.0.0) |
| `rank_ladder_rows` | 5 | Quanti rivali mostrare |
| `rank_ladder_patron` | no | Sono un sostenitore di Steam Ladder su Patreon. Steam Ladder aggiorna allora il tuo profilo da solo ogni ora. L’app non lo avvia più, carica soltanto i numeri. (4.0.7) |
| `rank_ladder_refresh` | sì | Fai rileggere il mio profilo a Steam Ladder prima di chiedere. Altrimenti la tua posizione può basarsi su ore vecchie. Al massimo ogni 4 ore. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Fai rileggere le mie ore ogni … ore. A orari fissi, contati da mezzanotte. 4 = alle 0, 4, 8, 12, 16 e 20. Se Steam Ladder rifiuta, l'app riprova ogni minuto. (3.0.0) |
| `rank_places` | sì | Mostra le prossime posizioni, anche molto sotto la top 100 (2.9.2) |
| `rank_place_rows` | 5 | Quante prossime posizioni mostrare (2.9.2) |
| `rank_place_step` | 0 | Passi tra le posizioni. 1 = ogni singola posizione. 0 = automatico: numeri tondi adatti alla tua posizione. (2.9.2) |
| `rank_place_since` | `day` | Confronta la mia posizione con: `day` = il giorno prima, `week` = una settimana fa, `month` = un mese fa, `start` = la primissima lettura (2.9.2) |
| `party_on` | sì | Festeggia quando il tempo di gioco totale raggiunge un traguardo (3.0.7) |
| `party_goals` | `20000` | Traguardi da festeggiare. Separali con ; e dai loro un nome se vuoi: 20k; Metà strada = 50000 (3.0.7) |
| `party_source` | `own` | Festeggia: `own` = solo questi traguardi / `countdown` = i traguardi del conto alla rovescia / `both` = entrambi (3.0.7) |
| `party_view` | `all` | Il totale che conta: `all` = Tutto / `paid` = Solo giochi a pagamento / `known` = Conta per Steam (3.0.7) |
| `party_late_days` | 7 | Recupera una festa fino a … giorni dopo. Per i traguardi raggiunti prima che l'app potesse festeggiarli. 0 = mai. (3.0.7) |
| `party_show` | `note` | Sul PC: `note` = un piccolo avviso con un pulsante / `open` = subito l'immagine, se la finestra è in primo piano / `off` = niente, solo una riga nelle statistiche (3.0.7) |
| `party_animate` | sì | Lascia cadere un po' di coriandoli (3.0.7) |
| `party_wait_play` | sì | Aspetta mentre gioco (3.0.7) |
| `party_quiet` | sì | Aspetta durante le ore di silenzio (3.0.7) |
| `party_quiet_from` | 22 | Silenzio dalle (ora) (3.0.7) |
| `party_quiet_to` | 8 | Silenzio fino alle (ora) (3.0.7) |
| `party_phone` | sì | Avvisa anche l'app per telefono (3.0.7) |
| `party_humor` | sì | Una frase ironica sotto il numero (3.0.7) |
| `party_pic_form` | `wide` | Formato: `wide` = largo (1920 × 1080) / `square` = quadrato (1080 × 1080) / `story` = verticale (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Colori: `auto` = come la finestra / `dark` = scuro / `light` = chiaro (3.0.7) |
| `party_pic_name` | – | Nome sull'immagine. Lascia vuoto per un'immagine senza nome. (3.0.7) |
| `party_pic_date` | sì | Data sull'immagine (3.0.7) |
| `party_pic_days` | sì | Giorni senza sosta sull'immagine (3.0.7) |
| `party_pic_games` | sì | Numero di giochi sull'immagine (3.0.7) |

## Obiettivi
| Chiave | Predefinito | Significato |
|---|---|---|
| `achievements_max_parallel` | 1 | giochi contemporanei |
| `achievements_max` | 0 | massimo per gioco, 0 = tutti |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pausa tra obiettivi |
| `achievements_natural` | no | i comuni prima |
| `ach_pace_mode` | `manual` | Ordine e pause: `manual` = Manuale (pausa in secondi) / `global` = Dalle percentuali di sblocco mondiali / `friend` = Come il profilo pubblico di un amico |
| `ach_pace_basis` | `game` | Tempo indicato come `game` = ore per gioco / `achievement` = minuti medi per achievement |
| `ach_pace_hours` | 10 | Ore per tutti gli achievement di un gioco |
| `ach_pace_minutes` | 15 | Minuti per achievement (media) |
| `ach_pace_even_share` | 25 | Quota di tempo distribuita in modo uniforme (%) |
| `ach_pace_jitter` | 30 | Variazione casuale di ogni pausa (± %) |
| `ach_pace_min_gap_seconds` | 20 | Pausa più breve (secondi) |
| `ach_pace_max_gap_minutes` | 180 | Pausa più lunga (minuti, 0 = senza limite) |
| `ach_pace_first_delay_minutes` | 5 | Attesa prima del primo achievement (minuti) |
| `ach_pace_friend` | – | Amico (SteamID64, link del profilo o nome personalizzato) |
| `ach_pace_friend_speed` | 1 | Velocità (2 = il doppio dell'amico) |
| `ach_pace_missing` | `global` | Achievement che l'amico non ha: `global` = sbloccare dopo in base alla percentuale mondiale / `blend` = sbloccare in mezzo, dove si adatta la percentuale mondiale / `skip` = lasciarli bloccati |
| `ach_pace_fallback` | `global` | Se il profilo non mostra nulla per un gioco: `global` = usare le percentuali mondiali / `skip` = non toccare il gioco |
| `ach_pace_more` | – | Altri profili (separati da virgole) (2.5.4) |
| `ach_pace_pick` | `first` | Con più profili: `first` = usare il primo adatto / `most` = usare quello con più achievement (2.5.4) |
| `ach_pace_take` | `both` | Prendere dal profilo: `both` = ordine e pause / `order` = solo l'ordine (2.5.4) |
| `ach_pace_stretch` | `speed` | Durata di un gioco: `speed` = come nel profilo, modificata dalla velocità / `total` = allungare o accorciare al tempo impostato sotto (2.5.4) |
| `ach_pace_min_cover` | 20 | Achievement con orario che il profilo deve avere (%, 0 = indifferente) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Scartare un profilo se ne sono arrivati di più in una volta (%, 100 = mai) (2.5.4) |
| `ach_pace_keep_days` | 30 | Conservare i modelli (giorni, 0 = chiedere a Steam ogni volta) (2.5.4) |
| `ach_pace_night` | no | Non sbloccare nulla di notte (2.5.4) |
| `ach_pace_night_from` | 23 | Silenzio dalle (ora) (2.5.4) |
| `ach_pace_night_to` | 7 | Silenzio fino alle (ora) (2.5.4) |
| `ach_pace_night_spread` | 45 | Riprendere a caso fino a … minuti dopo la notte (2.5.4) |
| `ach_pace_games` | – | Profilo proprio per questo gioco (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100 % più rapidi: ordine (`effort`, `rarest`, `open`, `progress`, `hours`), massimo di achievement mancanti, percentuale minima, progresso minimo, giochi da escludere, peso di quelli rari |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Quanto restano valide le percentuali mondiali, giochi letti insieme, pausa tra due richieste |
| `ach_guide_*` | `steam` | Ricerca di guide: sito (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), indirizzo proprio, parole extra, frase esatta, ordine su Steam |
| `ach_chart_*` | 90, `day`, `auto` | Grafico: periodo in giorni (0 = tutto), barra per `day`/`week`/`month`/`year`, fonte, scala logaritmica, totale progressivo |
| `ach_count_library` | attivo | contare tutti gli obiettivi della libreria |
| `ach_count_steam` | attivo | contare come il profilo Steam (1.0.9) |
| `ach_table_on` | attivo | Mostra la tabella "libreria, pacchetti gratuiti, tutto Steam" nella scheda Obiettivi (2.2.1) |
| `ach_table_games` | attivo | Colonna con il numero di giochi (2.2.1) |
| `ach_table_have` | attivo | Colonna con quelli che hai già (2.2.1) |
| `ach_table_gone` | disattivato | Conta anche i giochi non più in vendita (2.2.1) |
| `ach_table_only_games` | disattivato | "Tutti i giochi su Steam": solo giochi veri, niente demo né software (2.2.1) |
| `perfect_on` | `true` | Tenere d'occhio i giochi al 100 % (3.2.0) |
| `perfect_hours` | `12` | Controlla ogni (ore) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Avvisami per: `new` Sono stati aggiunti nuovi obiettivi / `gone` Gli obiettivi sono stati azzerati / `back` Un gioco è di nuovo al 100 % (3.2.0) |
| `perfect_min` | `1` | Avvisa da tanti nuovi obiettivi in su (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Quando la modalità obiettivi sblocca i nuovi: `run` Alla prossima esecuzione / `wait` Solo dopo alcuni giorni / `hand` Solo quando lo dico io (3.2.0) |
| `perfect_wait_days` | `7` | Attendi tanti giorni (1–90) (3.2.0) |
| `perfect_family` | `false` | Anche i giochi presi in prestito dalla famiglia Steam (3.2.0) |
| `perfect_keep_days` | `365` | Tieni nell'elenco i giochi tornati al 100 % (giorni) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Messaggio su questo PC (3.2.0) |
| `perfect_phone` | `true` | Messaggio sul telefono (3.2.0) |
| `catalog_cache` | disattivato | mette in cache le risposte per ogni app di Steam, non solo la tua libreria (1.1.9) |
| `cache_dir` | vuoto | cartella propria per tutte le cache; vuoto = `<cartella dati>\cache` (1.1.9) |
| `log_dir` | vuoto | cartella propria per i registri; vuoto = cartella dei dati (1.8.3) |
| `move_compare` | `content` | come si confronta una copia spostata: `content` (contenuto) o `size` (dimensione) (1.8.3) |
| `move_originals` | `delete` | originali dopo lo spostamento: `delete` (eliminare) o `keep` (conservare) (1.8.3) |
| `connect_settings` | `old` | quali impostazioni contano quando si collega una vecchia cartella: `old` (quelle della cartella) o `new` (quelle di questo PC) (2.1.5) |
| `achievements_order` | `progress` | ordine |

## Free Packages
| Chiave | Predefinito | Significato |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | sì/no/sì/sì/no/no | tipi |
| `free_only_achievements` / `free_only_trading_cards` | sì / no | caratteristiche |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | sì | controlli prima del riscatto |
| `free_only_wishlist` / `free_only_promos` | no | restringere |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | sì / sì / sì / no | Finestra 🔄 Ricarica: cosa viene cancellato (l'ultima scelta viene ricordata) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | limite di attivazioni di Steam |
| `free_random_checks` | 2 | pacchetti a caso che decidono dopo un rifiuto, 0 = finché uno funziona |
| `free_request_delay` | 1,5 | secondi tra le richieste |
| `free_include_playtests` / `free_playtest_request` | no / no | playtest come tipo; chiedere l'accesso a quelli chiusi |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / no / sì | valutazione minima in %, numero minimo di recensioni, tenere i titoli senza recensioni, usare la valutazione del gioco base |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | ID dei tag Steam desiderati / indesiderati; `any` (uno) o `all` (tutti) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / no / sì | numeri di lingua Steam; `any` o `all`, solo con doppiaggio completo, tenere i titoli senza dati |
| `free_pause_when_playing` / `free_pause_resume_minutes` | sì / 0 | pausa del riscatto mentre giochi; minuti extra dopo la chiusura del gioco |
| `free_watch_hours` / `free_watch_claim` | 0 / sì | sentinella |
| `free_live` / `free_live_minutes` | sì / 5 | leggere l'elenco delle modifiche di Steam; minuti tra due letture (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | che cosa passa in testa / che cosa viene segnalato: `all`, `timed` (solo con data di fine), `off` |
| `free_live_claim` | no | aggiungere subito le scoperte, anche se Free Packages non è in funzione |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | sì / 6 / 30 | ricordare i pacchetti non ancora usciti; ricontrollarli ogni … ore; dimenticare una scoperta dopo … giorni |
| `free_live_catalog` | sì | scrivere i giochi modificati nel catalogo di Steam (richiede `catalog_cache`) |
| `free_dlc` | sì | Cerca i DLC gratuiti di ogni gioco (2.4.6) |
| `free_dlc_own` | sì | Anche i giochi che hai già (2.4.6) |
| `free_dlc_first` | new | In cima alla coda: `new` = DLC dei giochi appena aggiunti, `all` = Tutti i DLC gratuiti, `off` = Nessuno, mantieni l'ordine della lista (2.4.6) |
| `free_dlc_claim` | new | Aggiungi senza «Avvia»: `new` = Subito dopo l'aggiunta del gioco, `all` = Tutti, `off` = Mai, solo mentre Free Packages è in funzione (2.4.6) |
| `free_dlc_always` | sì | Anche se i DLC sono disattivati sopra (2.4.6) |
| `free_dlc_steam` | no | Apri in Steam i DLC che solo Steam può aggiungere (2.4.6) |
| `free_dlc_tell` | sì | Avvisami quando ne trova (2.4.6) |
| `free_dlc_days` | 14 | Ricontrolla un gioco dopo (giorni) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pausa tra due richieste (ms) (2.4.6) |
| `pipeline_loop` | sì | ciclo continuo: pacchetti successivi dopo l’attesa (gli altri passi della pipeline sono stati rimossi nella 1.0.5) |

## Strumenti
| Chiave | Predefinito | Significato |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | carte collezionabili |
| `cards_order` | fewest_drops | Ordine: `fewest_drops` prima quelli con meno carte rimaste, `most_drops` prima quelli con più carte rimaste, `least_played` prima i meno giocati, `most_played` prima i più giocati, `name` per nome, `appid` per AppID, `random` casuale (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Riscaldamento: avvia prima insieme i giochi sotto queste ore (0 = disattivato) / Giochi in contemporanea durante il riscaldamento (1.6.1) |
| `cards_mode` | `sweep` | Carte collezionabili – Come: `sweep` = In un colpo solo (consigliato) / `all` = Tutti insieme / `own` = Valori personalizzati (3.0.4) |
| `cards_sweep_hours` | 3.0 | Carte collezionabili – Ore necessarie prima delle carte (3.0.4) |
| `cards_quick_minutes` | 5 | Carte collezionabili – Cerca nuove carte ogni (minuti) (3.0.4) |
| `cards_skip_hours` | 6.0 | Carte collezionabili – Ore senza carte prima di passare agli altri (3.0.4) |
| `cards_hold_others` | sì | Carte collezionabili – Nel frattempo metti in pausa Tempo di gioco e Achievement (3.0.4) |
| `cards_tell` | `card` | Carte collezionabili – Messaggio al telefono: `card` = per ogni carta / `game` = per ogni gioco finito / `end` = solo alla fine di tutto / `off` = mai (3.0.4) |
| `cw_on` | no | Controllo carte – Cercare da solo le carte rimaste (3.3.1) |
| `cw_hours` | 12 | Controllo carte – Controllare ogni (ore) [1–168] (3.3.1) |
| `cw_do` | `start` | Controllo carte – Quando ci sono carte: `start` = Raccoglierle / `tell` = Avvisarmi soltanto (3.3.1) |
| `cw_which` | `all` | Controllo carte – Quali carte contano: `all` = Tutte le carte rimaste / `new` = Solo quelle aggiunte dall'ultimo controllo (3.3.1) |
| `cw_only` | no | Controllo carte – Solo i giochi con carte nuove (3.3.1) |
| `cw_min` | 1 | Controllo carte – Avviare solo da questo numero di carte [1–100] (3.3.1) |
| `cw_busy` | `now` | Controllo carte – Se tempo di gioco o obiettivi sono in corso: `now` = Avviare comunque le carte / `wait` = Attendere che finiscano (3.3.1) |
| `cw_refund` | sì | Controllo carte – Non toccare i giochi ancora rimborsabili (3.3.1) |
| `cw_desktop` | sì | Controllo carte – Messaggio su questo PC (3.3.1) |
| `cw_phone` | sì | Controllo carte – Messaggio sul telefono (3.3.1) |
| `market_sell_enabled` | off | Consenti la vendita (sempre con anteprima e domanda) (1.6.1) |
| `market_strategy` | lowest | Regola del prezzo: `lowest` come l'offerta più bassa, `undercut` appena sotto l'offerta più bassa, `median` mediana delle vendite recenti, `higher` il maggiore tra offerta e mediana (1.6.1) |
| `market_undercut` | 1 | Ribassa di (centesimi) (1.6.1) |
| `market_adjust_percent` | 0 | Aumenta o riduci il prezzo (%) (1.6.1) |
| `market_min_price` | 0.05 | Prezzo minimo pagato dall'acquirente (1.6.1) |
| `market_review_above` | 2 | Sopra questo prezzo solo uno alla volta (0 = disattivato) (1.6.1) |
| `market_keep_copies` | 1 | Copie di ogni oggetto che restano (1.6.1) |
| `market_keep_foil` | on | Non vendere mai le carte foil (1.6.1) |
| `market_kinds` | card | “Suggerisci” sceglie: `card` Carta, `foil` Carta foil, `booster` Pacchetto di espansione, `background` Sfondo, `emoticon` Emoticon, `gems` Gemme, `other` Altro (1.6.1) |
| `market_exclude` | "" | Non vendere mai oggetti di questi giochi (AppID) (1.6.1) |
| `market_daily_items` | 50 | Pezzi al giorno al massimo (0 = senza limite) (1.6.1) |
| `market_daily_value` | 0 | Importo al giorno al massimo (0 = senza limite) (1.6.1) |
| `market_price_pause` | 4 | Pausa tra i prezzi (secondi) (1.6.1) |
| `market_sell_pause` | 10 | Pausa tra le vendite (secondi) (1.6.1) |
| `market_sell_block` | 0 | Pausa più lunga dopo questo numero di oggetti (0 = mai) (3.2.5) |
| `market_sell_rest` | 5 | Durata di questa pausa (minuti) (3.2.5) |
| `market_sell_waiting` | 0 | Attendi finché ci sono tante offerte non confermate (0 = non controllare) (3.2.5) |
| `market_sell_order` | `list` | Ordine di vendita: `list` = come nell'elenco, `dear` = prima i più cari, `cheap` = prima i più economici, `game` = gioco per gioco (3.2.5) |
| `market_backoff_minutes` | 5 | Attesa dopo “troppe richieste” (minuti) (1.6.1) |
| `market_price_hours` | 12 | Usa un prezzo per (ore) (1.6.1) |
| `market_currency` | 3 | Valuta finché il portafoglio è sconosciuto (1.6.1) |
| `market_destroy_enabled` | off | Consenti gemme, medaglie e pacchetti (non annullabile) (1.6.1) |
| `market_orders_with_prices` | off | «Ottieni prezzi» chiede anche l’ordine d’acquisto più alto (1.8.9) |
| `market_order_min_percent` | 70 | Vendi a un ordine d’acquisto solo da questa quota dell’offerta più economica (%, 0 = sempre) (1.8.9) |
| `market_order_levels` | 1 | Quanti livelli di prezzo degli ordini d’acquisto usare (1.8.9) |
| `market_reprice_raise` | on | I nuovi prezzi possono anche salire (1.8.9) |
| `market_reprice_max_drop` | 50 | Non abbassare mai un prezzo di più di (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Ignora variazioni di prezzo più piccole (centesimi) (1.8.9) |
| `market_reprice_min_days` | 0 | Solo inserzioni vecchie almeno questi giorni (1.8.9) |
| `market_booster_keep` | 0 | Pacchetti di ogni gioco che restano chiusi (1.8.9) |
| `market_booster_gems_keep` | 0 | Gemme da conservare (1.8.9) |
| `market_booster_untradable` | off | Usa anche gemme che danno un pacchetto non scambiabile (1.8.9) |
| `market_booster_max` | 10 | Pacchetti creati in una volta al massimo (0 = senza limite) (1.8.9) |
| `market_trade_bot` | on | Mostra le carte mancanti presso il bot di scambio (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | L'elenco delle medaglie mostra: `all` tutte le medaglie, `some` solo con carte presso il bot, `complete` solo se il bot ha tutte le carte mancanti (1.9.1) |
| `market_trade_max_missing` | 0 | Con questo filtro: carte mancanti al massimo (0 = qualsiasi) (1.9.1) |
| `market_trade_max_credits` | 0 | Con questo filtro: crediti per carta al massimo (0 = qualsiasi) (1.9.1) |
| `market_trade_auto` | off | Controlla il bot a ogni caricamento delle medaglie (1.9.1) |
| `market_trade_details` | on | "Carte mancanti" legge anche la pagina del gioco presso il bot (1.9.1) |
| `market_trade_hours` | 6 | Usa le scorte del bot per (ore) (1.9.1) |
| `inventory_filter` | {} | Filtri (1.9.3) |
| `inventory_protect` | [] | Proteggi / sblocca (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | «Vendi tutto» comprende (1.9.3) |
| `inventory_keep_copies` | 0 | Copie di ogni oggetto che restano (1.9.3) |
| `inventory_keep_foil` | off | Non vendere mai le carte foil (1.9.3) |
| `inventory_min_price` | 0.03 | Prezzo minimo pagato dall'acquirente (1.9.3) |
| `inventory_review_above` | 2.0 | Sopra questo prezzo solo uno alla volta (0 = disattivato) (1.9.3) |
| `inventory_daily_items` | 0 | Pezzi al giorno al massimo (0 = senza limite) (1.9.3) |
| `inventory_daily_value` | 0.0 | Importo al giorno al massimo (0 = senza limite) (1.9.3) |
| `inventory_fresh_hours` | 6 | Prima di una vendita, richiedi di nuovo i prezzi più vecchi di (ore) (1.9.3) |
| `inventory_autoload` | on | Carica l'inventario all'apertura di questa pagina (1.9.3) |
| `inventory_autoprice` | off | Chiedi i prezzi subito dopo il caricamento (1.9.3) |
| `inventory_skip_games` | "" | Non caricare gli inventari di questi giochi (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pausa tra due inventari (secondi) (1.9.3) |
| `inventory_double` | market | Doppio clic (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Colonne (1.9.3) |
| `inventory_old_prices` | on | Continua a mostrare i vecchi prezzi (in grigio) finché non ce ne sono di nuovi (2.3.8) |
| `inventory_worth` | on | Annota una volta al giorno quanto vale l'inventario (2.3.8) |
| `inventory_history_auto` | off | Carica lo storico insieme ai prezzi (una domanda in più per oggetto) (2.3.8) |
| `inventory_update_days` | 1 | I miei oggetti (contenuto e prezzi) (2.4.4) |
| `inventory_history_hours` | 168 | Chiedi di nuovo uno storico dopo (ore) (2.3.8) |
| `inventory_history_days` | 0 | Giorni di storico da tenere per oggetto (0 = tutto) (2.3.8) |
| `inventory_log_keep` | off | Per quanto conservarla (2.4.0) |
| `inventory_log_own_days` | 60 | Numero di giorni a scelta (le voci più vecchie vengono eliminate) (2.4.0) |
| `inventory_log_counts` | on | Annota quando cambia la quantità (2.4.0) |
| `inventory_log_prices` | on | Annota quando cambia il prezzo (2.4.0) |
| `inventory_log_step` | change | Con quanta precisione seguire i prezzi (2.4.0) |
| `inventory_log_auto_hours` | 24 | Leggi l'inventario da solo ogni … ore (0 = solo premendo Carica) (2.4.0) |
| `inventory_log_auto_prices` | off | Chiedi allora anche i prezzi (una domanda per oggetto) (2.4.0) |
| `inventory_log_items` | {} | Conserva questo oggetto (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | allarme offerte |
| `wp_scope` | `all` | Lista dei desideri e allarme offerte – Avvisami per: `all` = tutti i giochi della lista / `own` = solo i giochi con un loro prezzo desiderato (3.3.3) |
| `wp_low` | `off` | Lista dei desideri e allarme offerte – Tutti i giochi: anche al prezzo più basso: `off` = no / `match` = quando viene raggiunto / `new` = solo quando viene battuto (3.3.3) |
| `wp_ends` | 0 | Lista dei desideri e allarme offerte – Ricorda … ore prima della fine di un'offerta (0 = no) [0–168] (3.3.3) |
| `wp_desktop` | sì | Lista dei desideri e allarme offerte – Messaggio su questo PC (3.3.3) |
| `wp_phone` | sì | Lista dei desideri e allarme offerte – Messaggio sul telefono (3.3.3) |
| `savegame_dir` / `savegame_keep` | cartella dati / 10 | salvataggi |
| `asv_on` | no | Backup automatico dei salvataggi – Backup dopo aver giocato (3.3.4) |
| `asv_keep` | 5 | Backup automatico dei salvataggi – Backup automatici per gioco (0 = tutti) [0–999] (3.3.4) |
| `asv_scope` | `all` | Backup automatico dei salvataggi – Quali giochi: `all` = Tutti quelli a cui gioco / `only` = Solo quelli dell'elenco / `except` = Tutti tranne quelli dell'elenco (3.3.4) |
| `asv_games` | `[]` | Backup automatico dei salvataggi – Elenco dei giochi (AppID) (3.3.4) |
| `asv_wait` | 20 | Backup automatico dei salvataggi – Secondi di attesa dopo la fine del gioco [5–600] (3.3.4) |
| `asv_start` | no | Backup automatico dei salvataggi – Backup anche all'avvio di un gioco (3.3.4) |
| `asv_every` | 0 | Backup automatico dei salvataggi – Anche mentre giochi, ogni … minuti (0 = no) [0–240] (3.3.4) |
| `asv_min` | 0 | Backup automatico dei salvataggi – Solo dopo almeno … minuti di gioco [0–120] (3.3.4) |
| `asv_days` | 0 | Backup automatico dei salvataggi – Elimina i backup automatici dopo … giorni (0 = mai) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Backup automatico dei salvataggi – Salta i giochi con salvataggi oltre … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Backup automatico dei salvataggi – Spazio per tutti i backup automatici in MB (0 = senza limite) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Backup automatico dei salvataggi – Messaggi sui backup automatici: `trouble` = Solo se qualcosa è andato storto / `all` = Dopo ogni backup / `none` = Mai (3.3.4) |
| `asv_desktop` | sì | Backup automatico dei salvataggi – Messaggio su questo PC (3.3.4) |
| `asv_phone` | sì | Backup automatico dei salvataggi – Messaggio sul telefono (3.3.4) |
| `lv_on` | no | Livello Steam – Controlla il mio livello regolarmente (3.3.5) |
| `lv_hours` | 12 | Livello Steam – Controlla ogni (ore) [1–168] (3.3.5) |
| `lv_goal` | `next` | Livello Steam – Obiettivo: `next` = Il prossimo livello / `ten` = La prossima decina (nuova vetrina) / `own` = Un livello scelto da me (3.3.5) |
| `lv_own` | 100 | Livello Steam – Il mio obiettivo: livello [1–5000] (3.3.5) |
| `lv_badge` | 5 | Livello Steam – Crea medaglie fino a questo livello [1–5] (3.3.5) |
| `lv_foil` | no | Livello Steam – Anche medaglie brillanti (costose) (3.3.5) |
| `lv_skip_drops` | sì | Livello Steam – Escludi i giochi che danno ancora carte gratis (3.3.5) |
| `lv_step` | 0 | Livello Steam – Massimo per un livello di medaglia (0 = nessun limite) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Livello Steam – Massimo in totale (0 = nessun limite) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Livello Steam – Calcola tanti set alla volta [1–200] (3.3.5) |
| `lv_tell` | `up` | Livello Steam – Avvisami: `up` = A ogni nuovo livello / `goal` = Solo quando raggiungo il mio obiettivo / `none` = Mai (3.3.5) |
| `lv_desktop` | sì | Livello Steam – Messaggio su questo PC (3.3.5) |
| `lv_phone` | sì | Livello Steam – Messaggio sul telefono (3.3.5) |
| `sc_on` | no | Controllo di Steam – Controlla Steam regolarmente (3.3.7) |
| `sc_tell` | `changed` | Controllo di Steam – Avvisami per: `changed` = Solo se Steam ha cambiato qualcosa / `all` = Anche per accesso scaduto, chiave errata o guasto / `none` = Mai (3.3.7) |
| `sc_hours` | 24 | Controllo di Steam – Controlla ogni (ore) [1–336] (3.3.7) |
| `sc_sure` | 2 | Controllo di Steam – Segnala solo dopo tanti controlli di fila [1–5] (3.3.7) |
| `sc_well` | sì | Controllo di Steam – Avvisa anche quando funziona di nuovo (3.3.7) |
| `sc_pause` | 1 | Controllo di Steam – Pausa tra due domande (secondi) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Controllo di Steam – Una risposta è lenta da (secondi, 0 = mai) [0–60] (3.3.7) |
| `sc_probes` | `all` | Controllo di Steam – Cosa chiedere a Steam: `price` = Prezzi del negozio / `dlcs` = DLC di un gioco (3.4.9) / `details` = Dettagli di un gioco / `page` = Pagina del negozio di un gioco / `search` = Ricerca di giochi gratuiti / `tags` = Nomi delle etichette / `rare` = Rarità degli achievement / `sets` = Elenco achievement con i set / `news` = Notizie di un gioco / `players` = Quanti giocano a un gioco (3.5.2) / `mods` = Versioni delle mod del Workshop (3.5.9) / `servers` = Elenco dei server Steam / `market` = Prezzi del mercato / `library` = I tuoi giochi e le ore / `counts` = I tuoi achievement per gioco / `trophies` = Quanto sono rari i tuoi achievement (3.4.3) / `level` = Il tuo livello e le medaglie / `profile` = Il tuo profilo / `wishes` = La tua lista dei desideri / `friends` = La tua lista amici / `owned` = Cosa possiede il tuo account / `licences` = Le tue licenze / `history` = La tua cronologia acquisti / `cloud` = File nello Steam Cloud (3.5.3) / `badges` = La tua pagina medaglie e carte / `inventory` = Il tuo inventario / `wallet` = Valuta e commissioni del portafoglio / `listings` = Le tue offerte sul mercato / `boosters` = Pagina per creare i booster / `family` = La tua famiglia Steam / `devices` = Dispositivi collegati a Steam (3.3.7) |
| `sc_desktop` | sì | Controllo di Steam – Messaggio su questo PC (3.3.7) |
| `sc_phone` | sì | Controllo di Steam – Messaggio sul telefono (3.3.7) |
| `ssg_on` | no | Copiare gli screenshot automaticamente – Copiare da solo i nuovi screenshot (3.3.8) |
| `ssg_dir` | `""` | Copiare gli screenshot automaticamente – Cartella per le copie. Vuoto = “Steam-Screenshots” nelle tue immagini. Se scegli una cartella sincronizzata dal tuo cloud, per esempio Proton Drive o OneDrive, le immagini arrivano lì da sole. (3.3.8) |
| `ssg_layout` | `game` | Copiare gli screenshot automaticamente – Come sono ordinate le copie: `game` = Una cartella per gioco / `game_year` = Gioco, poi anno / `year_game` = Anno, poi gioco / `month` = Una cartella per mese / `flat` = Tutto in una cartella (3.3.8) |
| `ssg_scope` | `all` | Copiare gli screenshot automaticamente – Quali giochi: `all` = Tutti quelli a cui gioco / `only` = Solo quelli dell'elenco / `except` = Tutti tranne quelli dell'elenco (3.3.8) |
| `ssg_games` | `[]` | Copiare gli screenshot automaticamente – Elenco dei giochi (AppID) (3.3.8) |
| `ssg_play` | sì | Copiare gli screenshot automaticamente – Controllare quando chiudo un gioco (3.3.8) |
| `ssg_wait` | 10 | Copiare gli screenshot automaticamente – Secondi di attesa dopo la fine del gioco [5–600] (3.3.8) |
| `ssg_every` | 60 | Copiare gli screenshot automaticamente – Controllare anche ogni … minuti (0 = no) [0–1440] (3.3.8) |
| `ssg_start` | sì | Copiare gli screenshot automaticamente – Controllare anche dopo l'avvio del programma (3.3.8) |
| `ssg_past` | sì | Copiare gli screenshot automaticamente – Copiare anche le immagini più vecchie (3.3.8) |
| `ssg_readable` | sì | Copiare gli screenshot automaticamente – Nomina i file per gioco e data (3.3.8) |
| `ssg_hidden` | no | Copiare gli screenshot automaticamente – Copiare anche le immagini dei giochi nascosti (3.3.8) |
| `ssg_accounts` | no | Copiare gli screenshot automaticamente – Le immagini di tutti gli account Steam di questo PC (3.3.8) |
| `ssg_free_mb` | 1000 | Copiare gli screenshot automaticamente – Lasciare almeno … MB liberi sull'unità (0 = non controllare) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Copiare gli screenshot automaticamente – Messaggi sugli screenshot copiati: `trouble` = Solo se qualcosa è andato storto / `all` = Ogni volta che è stato copiato qualcosa / `none` = Mai (3.3.8) |
| `ssg_desktop` | sì | Copiare gli screenshot automaticamente – Messaggio su questo PC (3.3.8) |
| `ssg_phone` | sì | Copiare gli screenshot automaticamente – Messaggio sul telefono (3.3.8) |
| `room_on` | no | Fare spazio sui dischi pieni – Controllare i dischi e avvisarmi quando uno è quasi pieno (3.4.0) |
| `room_mode` | `gb` | Fare spazio sui dischi pieni – Un disco è quasi pieno: `gb` = sotto un numero di GB / `percent` = sotto una quota del disco (3.4.0) |
| `room_gb` | 50 | Fare spazio sui dischi pieni – Avvisare sotto … GB liberi [1–100000] (3.4.0) |
| `room_percent` | 10 | Fare spazio sui dischi pieni – Avvisare sotto il … % libero [1–90] (3.4.0) |
| `room_goal` | 100 | Fare spazio sui dischi pieni – GB che devono restare liberi alla fine [1–100000]. Il programma segna solo i giochi necessari. Sui dischi piccoli chiede al massimo il 90 %. (3.4.0) |
| `room_order` | `mix` | Fare spazio sui dischi pieni – Proporre per primi: `mix` = Grandi e non giocati da tempo / `old` = Non giocati da più tempo / `size` = I più grandi / `hours` = Quelli con meno ore proprie (3.4.0) |
| `room_real` | sì | Fare spazio sui dischi pieni – Togliere prima il mio idle. Si possono togliere solo le sessioni annotate da questo programma. Senza questa opzione, un gioco in idle ieri vale come giocato ieri. (3.4.0) |
| `room_rest` | 90 | Fare spazio sui dischi pieni – Restano i giochi davvero giocati negli ultimi … giorni (0 = non importa) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Fare spazio sui dischi pieni – I giochi mai provati restano … giorni dopo installazione o aggiornamento [0–365] (3.4.0) |
| `room_hours` | 0 | Fare spazio sui dischi pieni – Restano i giochi con … ore proprie o più (0 = non importa) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Fare spazio sui dischi pieni – Non proporre giochi sotto … MB [0–1000000] (3.4.0) |
| `room_leftovers` | sì | Fare spazio sui dischi pieni – Contare prima ciò che Steam ha dimenticato. Cache degli shader, file del Workshop e download di giochi non più installati. Nella scheda dei resti finiscono nel cestino, così devono andare via meno giochi. (3.4.0) |
| `room_never` | `[]` | Fare spazio sui dischi pieni – Non proporre mai questi giochi. AppID separati da virgole. L'elenco nella finestra e l'app per telefono hanno un pulsante apposito. (3.4.0) |
| `room_skip` | `""` | Fare spazio sui dischi pieni – Lasciare stare questi dischi. Per esempio D: o /media/games, più dischi separati da punto e virgola. (3.4.0) |
| `room_every` | 60 | Fare spazio sui dischi pieni – Controllare ogni … minuti [5–1440] (3.4.0) |
| `room_again` | 7 | Fare spazio sui dischi pieni – Ricordare di nuovo dopo … giorni (0 = una volta sola) [0–365] (3.4.0) |
| `room_desktop` | sì | Fare spazio sui dischi pieni – Messaggio su questo PC (3.4.0) |
| `room_phone` | sì | Fare spazio sui dischi pieni – Messaggio sul telefono (3.4.0) |
| `diary_on` | sì | Diario di gioco – Tieni il diario (3.4.1) |
| `diary_min` | 3 | Diario di gioco – Le sessioni più brevi non contano (minuti) [0–120] (3.4.1) |
| `diary_gap` | 10 | Diario di gioco – Una pausa fino a … minuti è ancora la stessa sessione [0–240]. Per un riavvio o un crash. La pausa in sé non viene contata. (3.4.1) |
| `diary_break` | 0 | Diario di gioco – Ricordami una pausa dopo … minuti (0 = mai) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Diario di gioco – Avvisami quando ho giocato … minuti in un giorno (0 = mai) [0–1440] (3.4.1) |
| `diary_report` | `none` | Diario di gioco – Invia un riepilogo: `none` = Mai / `week` = Ogni settimana, il lunedì / `month` = Ogni mese, il primo (3.4.1) |
| `diary_max` | 24 | Diario di gioco – Le sessioni più lunghe non contano (ore) [0–168]. Qualcuno ha dimenticato di chiudere il gioco. 0 = ogni sessione conta. (3.4.1) |
| `diary_day` | 0 | Diario di gioco – Un giorno inizia alle ore … [0–12]. Con 5, una notte di gioco fino alle quattro appartiene alla sera prima. (3.4.1) |
| `diary_never` | `[]` | Diario di gioco – Non nel diario. AppID separati da virgole: per esempio programmi di Steam aperti tutto il giorno. (3.4.1) |
| `diary_keep` | 0 | Diario di gioco – Dimentica le sessioni dopo … giorni [0–36500]. 0 = conservale per sempre. Ciò che è dimenticato non si recupera. (3.4.1) |
| `diary_break_again` | 30 | Diario di gioco – … e di nuovo ogni … minuti (0 = una volta sola) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Diario di gioco – Riepilogo non prima delle ore … [0–23] (3.4.1) |
| `diary_desktop` | sì | Diario di gioco – Messaggio su questo PC (3.4.1) |
| `diary_phone` | sì | Diario di gioco – Messaggio sul telefono (3.4.1) |
| `trophy_own` | no | Bacheca dei trofei – Solo giochi senza l'aiuto di questo programma. Esclude ogni gioco in cui la modalità achievement è stata attiva o che ha completato, per quanto il programma ricordi. (3.4.3) |
| `trophy_on` | no | Bacheca dei trofei – Cerca i nuovi da solo (3.4.3) |
| `trophy_hours` | 24 | Bacheca dei trofei – Controlla ogni … ore [1–336] (3.4.3) |
| `trophy_tell` | `none` | Bacheca dei trofei – Avvisa quando ne arriva uno raro: `none` = Mai / `own` = Solo giochi senza l'aiuto di questo programma / `all` = Tutti i giochi (3.4.3) |
| `trophy_rare` | 5 | Bacheca dei trofei – Raro per un avviso: fino al … % dei giocatori [0.1–50] (3.4.3) |
| `trophy_secret` | sì | Bacheca dei trofei – Mostra il testo degli achievement nascosti (3.4.3) |
| `trophy_zero` | sì | Bacheca dei trofei – Conta gli achievement allo 0,0 %. Steam scrive 0,0 % anche quando un achievement è nuovissimo o i suoi numeri sono sbagliati. (3.4.3) |
| `trophy_per_game` | 0 | Bacheca dei trofei – Al massimo … per gioco nell'elenco [0–50]. 0 = i 50 più rari di ogni gioco. Le somme li contano sempre tutti. (3.4.3) |
| `trophy_most` | 0 | Bacheca dei trofei – Escludi i giochi con più di … achievement [0–10000]. 0 = nessun limite. Alcuni giochi ne regalano migliaia per niente. (3.4.3) |
| `trophy_skip` | `[]` | Bacheca dei trofei – Escludi questi giochi. AppID separati da virgole. Non contano né nell'elenco né nelle somme. (3.4.3) |
| `trophy_days` | 30 | Bacheca dei trofei – Rileggi le percentuali dopo … giorni [1–365]. Nel frattempo si chiede solo dei giochi con nuovi achievement. Con una libreria grande si risparmia molta attesa. (3.4.3) |
| `trophy_batch` | 50 | Bacheca dei trofei – Giochi per richiesta a Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Bacheca dei trofei – Pausa tra due richieste, secondi [0.5–30] (3.4.3) |
| `trophy_desktop` | sì | Bacheca dei trofei – Messaggio su questo PC (3.4.3) |
| `trophy_phone` | sì | Bacheca dei trofei – Messaggio sul telefono (3.4.3) |
| `pile_on` | sì | Pila della vergogna – Tieni d'occhio la pila. Guarda alcune volte al giorno e annota una volta al giorno quanto è alta la pila, per il grafico e i messaggi. A Steam non viene chiesto nulla. (3.4.4) |
| `pile_touch` | 15 | Pila della vergogna – Meno di … minuti giocati davvero = mai toccato [0–600] (3.4.4) |
| `pile_rest` | 60 | Pila della vergogna – Lasciato a metà dopo … giorni senza giocare [1–3650] (3.4.4) |
| `pile_time` | `main` | Pila della vergogna – Quale durata conta: `main` = Storia (consigliato) / `extra` = Storia con extra / `full` = Tutto (100 %). Se manca, si usa la più vicina. Le tue durate vincono sempre. (3.4.4) |
| `pile_done` | 100 | Pila della vergogna – Finito dal … % della durata [10–500]. Steam non dice se hai visto i titoli di coda, quindi devono bastare le ore. Se un gioco è sbagliato, impostalo a mano nell'elenco. (3.4.4) |
| `pile_full` | sì | Pila della vergogna – Tutti gli achievement = padroneggiato. Solo se li hai sbloccati tu. I giochi in cui questo programma ha sbloccato achievement non contano, e nemmeno quelli mai giocati. (3.4.4) |
| `pile_guess` | 0 | Pila della vergogna – Giochi senza durata nota: supponi … ore (0 = lascia aperto) [0–1000]. Vale per il tempo restante e per «finito». Queste durate hanno un ~. (3.4.4) |
| `pile_igdb` | sì | Pila della vergogna – Chiedi a IGDB le durate mancanti. Solo con la tua chiave IGDB gratuita, la stessa delle durate nella libreria. Senza, contano solo quelle salvate e le tue. (3.4.4) |
| `pile_going` | sì | Pila della vergogna – Anche i giochi a cui sto giocando ora sono nella pila (3.4.4) |
| `pile_free` | no | Pila della vergogna – Conta i giochi gratuiti (3.4.4) |
| `pile_family` | no | Pila della vergogna – Conta i giochi presi in prestito dalla famiglia di Steam (3.4.4) |
| `pile_never` | `[]` | Pila della vergogna – Non nella pila. AppID separati da virgole: per esempio benchmark e strumenti. (3.4.4) |
| `pile_order` | `near` | Pila della vergogna – Cosa finire dopo: `near` = Prima il più avanzato / `short` = Prima quello che finisce prima / `old` = Prima quello che aspetta da più tempo / `long` = Prima il più lungo (3.4.4) |
| `pile_next_max` | 0 | Pila della vergogna – Proponi solo giochi con al massimo … ore rimaste (0 = tutti) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Pila della vergogna – Gioco … ore a settimana (0 = calcola) [0–168]. Calcolato dal tuo diario di gioco, o dalle ultime due settimane di Steam finché il diario è giovane. L'idle non è giocare. (3.4.4) |
| `pile_pace_days` | 30 | Pila della vergogna – Calcola dagli ultimi … giorni [7–365] (3.4.4) |
| `pile_cheer` | no | Pila della vergogna – Avvisami quando ho finito un gioco (3.4.4) |
| `pile_report` | `none` | Pila della vergogna – Invia un riepilogo: `none` = Mai / `week` = Ogni settimana, il lunedì / `month` = Ogni mese, il primo (3.4.4) |
| `pile_hour` | 9 | Pila della vergogna – Riepilogo non prima delle ore … [0–23] (3.4.4) |
| `pile_desktop` | sì | Pila della vergogna – Messaggio su questo PC (3.4.4) |
| `pile_phone` | sì | Pila della vergogna – Messaggio sul telefono (3.4.4) |
| `gone_on` | sì | Non più in vendita – Tieni d'occhio il negozio da solo. Solo così si conosce il giorno in cui un gioco sparisce. Costa una richiesta a Steam ogni 200 giochi, senza chiave né accesso. (3.4.7) |
| `gone_tell` | `none` | Non più in vendita – Invia un messaggio: `none` = Mai / `gone` = Quando un gioco sparisce / `both` = Quando uno sparisce o torna (3.4.7) |
| `gone_order` | `newest` | Non più in vendita – Ordine dell'elenco: `newest` = Prima gli ultimi spariti / `name` = Per nome / `hours` = Prima i più giocati (3.4.7) |
| `gone_wishes` | no | Non più in vendita – Controlla anche la mia lista dei desideri. Ciò che sparisce da lì non puoi più comprarlo su Steam. Nell'elenco questi giochi hanno un cuore. (3.4.7) |
| `gone_elsewhere` | sì | Non più in vendita – Controlla se è ancora in vendita in un altro Paese. Chiede al negozio degli USA (negli USA a quello britannico) dei giochi mancanti. Ciò che lì è in vendita compare come "non nel tuo Paese". Il tuo Paese è quello impostato per la lista dei desideri. (3.4.7) |
| `gone_apps` / `gone_tools` | no / no | Non più in vendita – Anche programmi / Anche strumenti (4.0.6) |
| `gone_demos` | no | Non più in vendita – Anche demo e versioni di prova. Non sono mai stati venduti da soli. Se la pagina non c'è più, solo il nome dice che cos'era, per esempio "Playtest" o "Demo". (4.0.6) |
| `gone_family` | no | Non più in vendita – Conta i giochi presi in prestito dalla famiglia di Steam (3.4.7) |
| `gone_sure` | 12 | Non più in vendita – Ricontrolla dopo … ore prima di contarlo [0–72]. Il negozio di Steam ogni tanto ha una giornata storta. 0 = conta il primo controllo. (3.4.7) |
| `gone_hours` | 24 | Non più in vendita – Controlla ogni … ore [6–336] (3.4.7) |
| `gone_batch` | 200 | Non più in vendita – Giochi per richiesta a Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Non più in vendita – Pausa tra due richieste, secondi [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Non più in vendita – Escludi questi giochi. AppID separati da virgole. Non contano né nell'elenco né nelle somme. (3.4.7) |
| `gone_desktop` | sì | Non più in vendita – Messaggio su questo PC (3.4.7) |
| `gone_phone` | sì | Non più in vendita – Messaggio sul telefono (3.4.7) |
| `addon_on` | sì | DLC dei tuoi giochi – Tenere aggiornati i prezzi da solo. Una richiesta a Steam ogni 200 giochi e ogni 200 DLC, senza chiave né accesso. (3.4.9) |
| `addon_tell` | `none` | DLC dei tuoi giochi – Invia un messaggio: `none` = Mai / `sale` = Quando un DLC mancante è in offerta / `new` = Quando esce un nuovo DLC / `both` = Entrambi (3.4.9) |
| `addon_cut` | 50 | DLC dei tuoi giochi – Da questo sconto in % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC dei tuoi giochi – Solo fino a questo prezzo (0 = qualsiasi) [0–1000]. Nella valuta del tuo negozio. Vale solo per i messaggi, l'elenco mostra sempre tutto. (3.4.9) |
| `addon_order` | `cut` | DLC dei tuoi giochi – Ordine dell'elenco: `cut` = Prima lo sconto maggiore / `price` = Prima il più economico / `name` = Per nome / `game` = Per gioco / `newest` = Prima le uscite più recenti (3.4.9) |
| `addon_games_order` | `near` | DLC dei tuoi giochi – Ordine dei giochi: `near` = Prima dove manca meno / `cost` = Prima il più economico da completare / `name` = Per nome / `hours` = Prima i più giocati (3.4.9) |
| `addon_music` | sì | DLC dei tuoi giochi – Contare le colonne sonore (3.4.9) |
| `addon_soon` | no | DLC dei tuoi giochi – Mostrare anche i DLC annunciati (3.4.9) |
| `addon_off` | no | DLC dei tuoi giochi – Mostrare anche i DLC non in vendita. Non contano mai come mancanti, altrimenti nessuno potrebbe completare un gioco. (3.4.9) |
| `addon_family` | no | DLC dei tuoi giochi – Conta i giochi presi in prestito dalla famiglia di Steam (3.4.9) |
| `addon_played` | 0 | DLC dei tuoi giochi – Solo giochi con almeno … ore [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC dei tuoi giochi – Controlla ogni … ore [6–336] (3.4.9) |
| `addon_days` | 7 | DLC dei tuoi giochi – Cercare nuovi DLC ogni … giorni [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC dei tuoi giochi – Giochi per richiesta a Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC dei tuoi giochi – Pausa tra due richieste, secondi [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC dei tuoi giochi – Escludi questi giochi. AppID di giochi o singoli DLC, separati da virgole. Non contano né nell'elenco né nei totali. (3.4.9) |
| `addon_desktop` | sì | DLC dei tuoi giochi – Messaggio su questo PC (3.4.9) |
| `addon_phone` | sì | DLC dei tuoi giochi – Messaggio sul telefono (3.4.9) |
| `lo_on` | sì | Opzioni di avvio – Controllare da solo. Legge quell'unico file su questo PC. A Steam non viene chiesto nulla. (3.5.0) |
| `lo_auto` | sì | Opzioni di avvio – Scrivere le modifiche appena Steam è chiuso. Disattivato: aspettano finché premi «Scrivi ora». Steam non viene mai chiuso per questo. (3.5.0) |
| `lo_notice` | sì | Opzioni di avvio – Annotare ciò che viene cambiato fuori da questo programma. Senza questo non si può recuperare nulla di ciò che Steam ha dimenticato. (3.5.0) |
| `lo_order` | `name` | Opzioni di avvio – Ordine dell'elenco: `name` = Per nome / `hours` = Prima i più giocati / `changed` = Ultime modifiche per prime (3.5.0) |
| `lo_minutes` | 60 | Opzioni di avvio – Controllare ogni … minuti [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opzioni di avvio – Attendere … secondi dopo la chiusura di Steam [0–120] (3.5.0) |
| `lo_hints` | sì | Opzioni di avvio – Segnalare ciò che sembra una svista. Una virgoletta aperta, una parola doppia, %command% mancante. Solo indizi: cosa capisce un gioco lo sa solo lui. (3.5.0) |
| `lo_tools` | no | Opzioni di avvio – Anche ciò che non è nella tua libreria. I giochi rimborsati e gli strumenti lasciano spesso le loro opzioni. Steam qui ne indica solo il numero. (3.5.0) |
| `lo_keep` | 365 | Opzioni di avvio – Conservare le modifiche per … giorni (0 = sempre) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opzioni di avvio – Copie del file di Steam [1–50]. Se ne fa una prima di ogni scrittura. Se sono di più, la più vecchia viene eliminata. (3.5.0) |
| `lo_desktop` | sì | Opzioni di avvio – Messaggio su questo PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opzioni di avvio – Salva come modello (3.5.0) |
| `players_on` | sì | Numero di giocatori – Guarda da solo. Steam risponde per un solo gioco a domanda. Una libreria grande viene quindi interrogata a piccole porzioni durante il giorno, senza chiave né accesso. (3.5.2) |
| `players_hours` | 24 | Numero di giocatori – Controlla ogni … ore [3–336] (3.5.2) |
| `players_tell` | `none` | Numero di giocatori – Invia un messaggio: `none` = Mai / `wake` = Quando un gioco si risveglia / `fall` = Quando un gioco si addormenta / `both` = Entrambi (3.5.2) |
| `players_order` | `most` | Numero di giocatori – Ordine dell'elenco: `most` = Prima quelli con più giocatori / `least` = Prima quelli con meno giocatori / `change` = Prima la differenza maggiore / `name` = Per nome / `hours` = Prima i più giocati (3.5.2) |
| `players_tiny` | 20 | Numero di giocatori – Quasi nessuno: meno di … giocatori [2–1000] (3.5.2) |
| `players_big` | 10000 | Numero di giocatori – Affollato: da … giocatori [100–1000000] (3.5.2) |
| `players_rise` | 200 | Numero di giocatori – Si risveglia: almeno … % più del solito [20–5000] (3.5.2) |
| `players_fall` | 70 | Numero di giocatori – Si addormenta: almeno … % meno del solito [20–95] (3.5.2) |
| `players_least` | 50 | Numero di giocatori – … e di almeno tanti giocatori [1–100000]. Altrimenti passare da un giocatore a quattro sarebbe un assalto del 300 %. (3.5.2) |
| `players_days` | 14 | Numero di giocatori – Il solito è la mediana degli ultimi … giorni [3–60]. Al programma servono tre giorni di appunti prima di poter dire cosa è normale per un gioco. (3.5.2) |
| `players_sure` | 3 | Numero di giocatori – Conta solo se è ancora così dopo … ore [0–72]. Alle quattro del mattino ogni gioco è tranquillo. 0 = conta il primo sguardo. (3.5.2) |
| `players_played` | no | Numero di giocatori – Solo i giochi a cui ho giocato (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | no / no / no | Numero di giocatori – Anche programmi / Anche strumenti / Anche demo (4.0.6) |
| `players_family` | sì | Numero di giocatori – Conta i giochi presi in prestito dalla famiglia di Steam (3.5.2) |
| `players_skip` | `[]` | Numero di giocatori – Escludi questi giochi. AppID separati da virgole. Non contano né nell'elenco né nelle somme. (3.5.2) |
| `players_batch` | 200 | Numero di giocatori – Giochi per controllo [20–2000]. Un controllo automatico chiede di tanti giochi, i successivi seguono 15 minuti dopo. Il pulsante chiede di tutti. (3.5.2) |
| `players_pause` | 1.5 | Numero di giocatori – Pausa tra due richieste, secondi [0.5–30] (3.5.2) |
| `players_keep` | 60 | Numero di giocatori – Conserva i numeri giornalieri per … giorni [7–365] (3.5.2) |
| `players_desktop` | sì | Numero di giocatori – Messaggio su questo PC (3.5.2) |
| `players_phone` | sì | Numero di giocatori – Messaggio sul telefono (3.5.2) |
| `cl_on` | sì | Salvataggi nello Steam Cloud – Tenere aggiornato l'elenco. Serve l'accesso web dei pacchetti gratuiti e una sola richiesta a Steam ogni volta. (3.5.3) |
| `cl_days` | 3 | Salvataggi nello Steam Cloud – Controllare ogni … giorni [1–90] (3.5.3) |
| `cl_copy` | no | Salvataggi nello Steam Cloud – Copiare da solo i file nuovi e modificati. La prima volta può richiedere tempo: ogni gioco costa una richiesta, ogni file un download. (3.5.3) |
| `cl_dir` | `""` | Salvataggi nello Steam Cloud – Cartella per le copie. Vuoto = “Steam-Cloud” nei tuoi documenti. Ogni gioco riceve una cartella propria. (3.5.3) |
| `cl_scope` | `all` | Salvataggi nello Steam Cloud – Quali giochi: `all` = Tutti quelli con file nel cloud / `only` = Solo quelli dell'elenco / `except` = Tutti tranne quelli dell'elenco / `absent` = Solo i giochi non installati su questo PC (3.5.3) |
| `cl_games` | `[]` | Salvataggi nello Steam Cloud – Elenco dei giochi (AppID). Numeri separati da virgole, per esempio 620, 440. L'AppID si trova nell'indirizzo della pagina del negozio. (3.5.3) |
| `cl_hidden` | no | Salvataggi nello Steam Cloud – Copiare anche i file dei giochi nascosti. Il loro nome sarebbe allora visibile a tutti su una cartella. (3.5.3) |
| `cl_keep` | 3 | Salvataggi nello Steam Cloud – Versioni precedenti da tenere per file [0–50]. Si trovano nella cartella “_old” del gioco. 0 = la nuova versione sostituisce la vecchia. (3.5.3) |
| `cl_recheck` | 14 | Salvataggi nello Steam Cloud – Ricontrollare ogni gioco dopo … giorni [1–365]. L'elenco di Steam mostra solo il numero e la dimensione arrotondata. Così si trova anche un file cambiato senza crescere. (3.5.3) |
| `cl_file_mb` | 500 | Salvataggi nello Steam Cloud – Tralasciare i file oltre … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Salvataggi nello Steam Cloud – Lasciare almeno … MB liberi sull'unità (0 = non controllare) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Salvataggi nello Steam Cloud – Pausa tra due richieste, secondi [0.5–30] (3.5.3) |
| `cl_order` | `size` | Salvataggi nello Steam Cloud – Ordine dell'elenco: `size` = I più grandi prima / `name` = Per nome / `files` = Più file prima / `copied` = Copiati per ultimi prima (3.5.3) |
| `cl_tell` | `trouble` | Salvataggi nello Steam Cloud – Messaggi sui file copiati: `trouble` = Solo se qualcosa è andato storto / `all` = Ogni volta che è stato copiato qualcosa / `none` = Mai (3.5.3) |
| `cl_desktop` | sì | Salvataggi nello Steam Cloud – Messaggio su questo PC (3.5.3) |
| `cl_phone` | sì | Salvataggi nello Steam Cloud – Messaggio sul telefono (3.5.3) |
| `jot_tell` | `none` | Note sui giochi – Promemoria: `none` = Mai / `start` = All'avvio di un gioco / `stop` = Alla fine di un gioco / `both` = Entrambi. All'avvio di un gioco compare la sua nota, alla fine ti viene chiesto dove ti sei fermato. I giochi tenuti aperti da questo programma non contano. (3.5.5) |
| `jot_scale` | `stars` | Note sui giochi – Voti in: `stars` = Cinque stelle, anche mezze / `ten` = Da 1 a 10 / `hundred` = Da 1 a 100 (3.5.5) |
| `jot_order` | `changed` | Note sui giochi – Ordine dell'elenco: `changed` = Ultime modifiche prima / `name` = Per nome / `rating` = Voto migliore prima / `hours` = Prima i più giocati (3.5.5) |
| `jot_pinned` | no | Note sui giochi – Promemoria solo per i giochi fissati (3.5.5) |
| `jot_known` | no | Note sui giochi – Alla fine chiedere solo se il gioco ha già una nota (3.5.5) |
| `jot_after` | 10 | Note sui giochi – Chiedere solo dopo tanti minuti di gioco [0–600] (3.5.5) |
| `jot_again` | 60 | Note sui giochi – Mostrare di nuovo la stessa nota dopo almeno … minuti [0–1440] (3.5.5) |
| `jot_show` | 300 | Note sui giochi – Caratteri della nota in un messaggio [20–1000] (3.5.5) |
| `jot_never` | `[]` | Note sui giochi – Mai promemoria per questi giochi (AppID separati da virgole) (3.5.5) |
| `jot_desktop` | sì | Note sui giochi – Messaggio su questo PC (3.5.5) |
| `jot_phone` | no | Note sui giochi – Messaggio sul telefono. Il messaggio nomina il gioco e dice che c'è una nota. Quello che hai scritto non compare. (3.5.5) |
| `shops_on` | no | Giochi di altri negozi – Leggi gli elenchi da solo. Serve solo per i messaggi. Altrimenti i file vengono letti quando apri la pagina. (3.5.6) |
| `shops_hours` | 24 | Giochi di altri negozi – Controlla ogni … ore [1–336] (3.5.6) |
| `shops_tell` | `none` | Giochi di altri negozi – Invia un messaggio: `none` = Mai / `double` = Quando ho un gioco doppio / `wish` = Quando possiedo già altrove un desiderio / `both` = Entrambi (3.5.6) |
| `shops_order` | `name` | Giochi di altri negozi – Ordine dell'elenco: `name` = Per nome / `shop` = Per negozio / `hours` = Prima i più giocati (3.5.6) |
| `shops_epic` | sì | Giochi di altri negozi – Epic Games Launcher. Conosce i giochi installati e di solito anche il resto della tua libreria Epic. (3.5.6) |
| `shops_galaxy` | sì | Giochi di altri negozi – GOG Galaxy (3.5.6) |
| `shops_linked` | sì | Giochi di altri negozi – Anche ciò che è collegato a GOG Galaxy. Se in Galaxy hai collegato Epic, Xbox, Ubisoft o altri, compaiono anche i loro giochi. Steam resta fuori. (3.5.6) |
| `shops_heroic` | sì | Giochi di altri negozi – Heroic Games Launcher. Conosce Epic, GOG e Amazon, anche su Linux e Mac. (3.5.6) |
| `shops_amazon` | sì | Giochi di altri negozi – Amazon Games (3.5.6) |
| `shops_loose` | sì | Giochi di altri negozi – Ignora l'edizione nel confronto. "Ultimate Edition" o "GOTY" dopo il nome non conta. Queste corrispondenze hanno un "probabilmente". Le remaster restano giochi a sé. (3.5.6) |
| `shops_family` | no | Giochi di altri negozi – Conta i giochi presi in prestito dalla famiglia di Steam (3.5.6) |
| `shops_wishes` | sì | Giochi di altri negozi – Confronta con la mia lista dei desideri di Steam. Usa la lista dei desideri come letta l'ultima volta da questo programma; Steam non viene interrogato. (3.5.6) |
| `shops_apart` | `[]` | Giochi di altri negozi – Non confrontare mai questi giochi. Nomi separati da virgole, per giochi che si chiamano uguale per caso. Un clic destro nell'elenco fa lo stesso. (3.5.6) |
| `shops_desktop` | sì | Giochi di altri negozi – Messaggio su questo PC (3.5.6) |
| `shops_phone` | sì | Giochi di altri negozi – Messaggio sul telefono (3.5.6) |
| `comp_on` | sì | Programmi per i tuoi giochi – Avvia e chiudi i programmi da soli. Disattivato: non parte più nulla. Ciò che è aperto viene ancora chiuso dopo il gioco. (3.5.8) |
| `comp_linger` | 15 | Programmi per i tuoi giochi – Attendi dopo il gioco (secondi) [0–600]. Se un gioco va in crash o riparte in questo tempo, i programmi restano aperti. (3.5.8) |
| `comp_grace` | 10 | Programmi per i tuoi giochi – Tempo per chiudersi (secondi) [1–120]. Dopo vale come non chiuso. A forza solo dove l'hai scelto per il programma. (3.5.8) |
| `comp_keep` | 100 | Programmi per i tuoi giochi – Voci nella cronologia (0 = nessuna) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programmi per i tuoi giochi – Invia un messaggio: `none` = Mai / `trouble` = Solo se qualcosa va storto / `all` = A ogni avvio e chiusura (3.5.8) |
| `comp_never` | `[]` | Programmi per i tuoi giochi – Giochi che non avviano mai un programma (AppID separati da virgole) (3.5.8) |
| `comp_desktop` | sì | Programmi per i tuoi giochi – Messaggio su questo PC (3.5.8) |
| `comp_phone` | no | Programmi per i tuoi giochi – Messaggio sul telefono (3.5.8) |
| `mods_on` | sì | Mod del Workshop – Tieni d'occhio le mie mod. Una richiesta a Steam ogni 100 mod, senza chiave e senza accesso. (3.5.9) |
| `mods_hours` | 12 | Mod del Workshop – Controllare ogni … ore [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mod del Workshop – Conta come aggiornata di recente per … giorni [1–365] (3.5.9) |
| `mods_sure` | 6 | Mod del Workshop – Segnalare una mod sparita solo dopo … ore [0–72]. Nel frattempo un secondo controllo deve dire lo stesso. Alcuni autori nascondono una mod solo per un attimo mentre ci lavorano. (3.5.9) |
| `mods_skip` | `[]` | Mod del Workshop – Escludere le mod di questi giochi. Numeri separati da virgole, per esempio 620, 440. L'AppID si trova nell'indirizzo della pagina del negozio. (3.5.9) |
| `mods_copy` | no | Mod del Workshop – Copiare da solo le mod nuove e modificate. Serve altrettanto spazio quanto le mod stesse. L'elenco mostra quanto. (3.5.9) |
| `mods_dir` | `` | Mod del Workshop – Cartella per le copie. Vuoto = “Steam-Workshop” nei tuoi documenti. Dentro, una cartella per gioco e, in quella, una per mod. (3.5.9) |
| `mods_scope` | `all` | Mod del Workshop – Di quali giochi copiare le mod: `all` = Tutti i giochi con mod / `only` = Solo quelli dell'elenco / `except` = Tutti tranne quelli dell'elenco (3.5.9) |
| `mods_games` | `[]` | Mod del Workshop – Elenco dei giochi (AppID). Numeri separati da virgole, per esempio 620, 440. L'AppID si trova nell'indirizzo della pagina del negozio. (3.5.9) |
| `mods_gone_only` | no | Mod del Workshop – Copiare solo le mod sparite. Fa risparmiare molto spazio, ma Steam può essere più veloce ed eliminare i file prima che il programma se ne accorga. (3.5.9) |
| `mods_hidden` | no | Mod del Workshop – Copiare anche le mod dei giochi nascosti. Il loro nome sarebbe allora visibile a tutti su una cartella. (3.5.9) |
| `mods_keep` | 1 | Mod del Workshop – Versioni precedenti da tenere per mod [0–20]. Si trovano nella cartella “_old” del gioco: la via del ritorno quando un aggiornamento rompe il salvataggio. 0 = la nuova versione sostituisce la vecchia. (3.5.9) |
| `mods_item_mb` | 5000 | Mod del Workshop – Escludere le mod oltre … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mod del Workshop – Lasciare almeno … MB liberi sull'unità (0 = non controllare) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mod del Workshop – Ordine dell'elenco: `state` = Prima ciò che richiede attenzione / `changed` = Prima le ultime modificate / `name` = Per nome / `game` = Per gioco / `size` = I più grandi prima (3.5.9) |
| `mods_tell` | `none` | Mod del Workshop – Messaggi sulle mod: `none` = Mai / `gone` = Solo quando una è sparita / `update` = Solo per gli aggiornamenti / `both` = Per entrambi (3.5.9) |
| `mods_desktop` | sì | Mod del Workshop – Messaggio su questo PC (3.5.9) |
| `mods_phone` | sì | Mod del Workshop – Messaggio sul telefono (3.5.9) |
| `dl_on` | sì | Download di Steam – Tieni d'occhio i download di Steam. Legge ciò che Steam scrive comunque su questo PC e tiene un elenco di ciò che è finito. A Steam non viene chiesto nulla online. (3.4.6) |
| `dl_yield` | no | Download di Steam – L'idle si fa da parte per i download. Solo quando Steam trattiene un download a causa dell'idle. Tempo di gioco, achievement e carte si mettono in pausa finché tutto è scaricato, poi riprendono da soli. Se in Steam permetti i download mentre giochi, non serve. (3.4.6) |
| `dl_power` | `wait` | Download di Steam – Download e sospensione del PC: `off` = Non hanno nulla a che fare / `wait` = Il PC resta attivo finché tutto è scaricato (consigliato) / `alone` = … e anche i soli download possono spegnerlo alla fine. Cosa succede alla fine lo decidi in «Sospensione del PC»; finché lì non scegli nulla, il PC resta solo attivo. I download che hai messo in pausa o che Steam ha pianificato per dopo non contano. (3.4.6) |
| `dl_tell` | `none` | Download di Steam – Avvisa quando qualcosa è finito: `none` = Mai / `each` = Ogni gioco / `all` = Una volta, quando c'è tutto (3.4.6) |
| `dl_held` | no | Download di Steam – Avvisa quando Steam trattiene un download (3.4.6) |
| `dl_unit` | `bytes` | Download di Steam – Mostra la velocità in: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Download di Steam – Agire dopo … minuti di attesa [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Download di Steam – Farsi da parte per al massimo … minuti [5–1440]. Dopo l'idle riprende e si fa di nuovo da parte solo per un altro download. Se nonostante ciò non si scarica nulla, riprende dopo 15 minuti. (3.4.6) |
| `dl_yield_from` | 0 | Download di Steam – Farsi da parte solo dalle ore … [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Download di Steam – … fino alle ore … [0–23]. Due volte la stessa ora significa tutto il giorno. (3.4.6) |
| `dl_every` | 15 | Download di Steam – Finché c'è qualcosa in sospeso: guardare ogni … secondi [5–600] (3.4.6) |
| `dl_calm` | 60 | Download di Steam – Altrimenti: guardare ogni … secondi [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Download di Steam – Avvisa solo da … MB [0–1000000] (3.4.6) |
| `dl_tools` | no | Download di Steam – Conta gli strumenti di Steam (Proton, redistributable) (3.4.6) |
| `dl_never` | `[]` | Download di Steam – Ignora questi giochi. AppID separati da virgole. Né mostrati né segnalati, e l'idle non si fa da parte per loro. (3.4.6) |
| `dl_keep` | 365 | Download di Steam – Conserva l'elenco per … giorni (0 = per sempre) [0–3650] (3.4.6) |
| `dl_desktop` | sì | Download di Steam – Messaggio su questo PC (3.4.6) |
| `dl_phone` | sì | Download di Steam – Messaggio sul telefono (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | salvataggi (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Cerca anche i loro salvataggi (consigliato) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Giochi che hai aggiunto tu a Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Anche quelli nascosti in Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Mostrali anche se il percorso non è noto (2.5.5) |
| `savegame_nonsteam_match` | folder | Trova nel database (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Controlla anche i percorsi validi solo per la versione Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Cartelle con altri giochi (separate da ;) (2.5.5) |
| `savegame_own_games` | [] | Giochi personali (2.5.5) |
| `savegame_registry_machine` | true | Anche chiavi per tutti gli utenti del PC (il ripristino richiede diritti di amministratore) (2.5.5) |
| `savegame_registry_mode` | merge | Durante il ripristino (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Freno di sicurezza – massimo KB per gioco (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor dei salvataggi (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Salvataggi (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Salvataggi in chiaro, menu trucchi e mod (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | riordinare le collezioni |
| `collections_auto_rules` | [] | regole automatiche personali per le raccolte (1.5.3) |
| `collections_min_size` | 2 | raccolta più piccola delle regole integrate (1.5.3) |
| `store_search_facts_limit` | 200 | giochi interrogati per clic su “Carica tempi e ProtonDB” nella ricerca del negozio (1.9.0) |
| `proton_cache_days` | 30 | giorni prima di chiedere di nuovo a ProtonDB per un gioco (1.9.0) |
| `proton_pause_ms` | 300 | pausa tra due domande a ProtonDB in millisecondi (1.9.0) |
| `bundles_auto` | sì | Aggiorna automaticamente quando l'elenco è troppo vecchio (2.1.1) |
| `bundles_cache_hours` | 24 | Troppo vecchio dopo (ore) (2.1.1) |
| `bundles_full_days` | 14 | Ripassa tutti i numeri dopo (giorni) (2.1.1) |
| `bundles_pause_ms` | 500 | Pausa tra due domande (ms) (2.1.1) |
| `bundles_limit` | 5000 | Righe mostrate al massimo (0 = tutte, consigliato 5000) (2.1.1) |
| `bundles_double` | store | Doppio clic (2.1.1) |
| `cart_max_items` | 50 | Al massimo per clic (2.1.1) |
| `cart_batch` | 10 | Inviati insieme (2.1.1) |
| `cart_pause_ms` | 1000 | Pausa tra due invii (ms) (2.1.1) |
| `cart_confirm` | sì | Mostra prima l'elenco con i prezzi di oggi (2.1.1) |
| `cart_warn_total` | 50 | Chiedi ancora oltre (€, 0 = mai) (2.1.1) |
| `cart_unmark` | sì | Poi togli i segni (2.1.1) |
| `cart_open` | browser | Dopo (2.1.1) |
| `pkgs_on` | off | Metti in cache l'intero catalogo dei pacchetti (2.1.9) |
| `pkgs_scope` | hidden | Quanto (2.1.9) |
| `pkgs_stream` | sì | Aggiorna i pacchetti modificati dall'elenco delle modifiche di Steam (2.1.9) |
| `pkgs_minutes` | 5 | Guarda l'elenco delle modifiche ogni (minuti) (2.1.9) |
| `pkgs_full_days` | 30 | Ripercorri tutto dopo (giorni) (2.1.9) |
| `pkgs_recent` | 100000 | Numeri più recenti nel giro breve (2.1.9) |
| `pkgs_pause_ms` | 500 | Pausa tra due domande (ms) (2.1.9) |
| `pkgs_single` | off | Mostra anche i pacchetti con un solo gioco nella ricerca dei pacchetti (2.1.9) |
| `mkt_on` | off | Tieni tutto il mercato di Steam nella cache (2.3.8) |
| `mkt_scope` | all | Che cosa caricare (2.3.8) |
| `mkt_auto` | on | Aggiorna automaticamente (2.3.8) |
| `mkt_days` | 7 | Aggiorna ogni (giorni) (2.3.8) |
| `mkt_pause` | 5 | Pausa tra due domande (secondi) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pausa dopo «troppe richieste» (minuti, raddoppia ogni volta) (2.3.8) |
| `mkt_only` | "" | Solo questi giochi (AppID) (2.3.8) |
| `mkt_skip` | "" | Salta questi giochi (AppID) (2.3.8) |
| `mkt_points` | 60 | Prezzi precedenti da tenere per oggetto (2.3.8) |
| `mkt_results` | 1000 | Numero massimo di risultati mostrati (2.3.8) |
| `mkt_convert` | on | Converti i prezzi nella mia valuta (2.3.8) |
| `mh_on` | off | Carica l’andamento dei prezzi di tutti gli oggetti (2.4.4) |
| `mh_scope` | all | Che cosa caricare (2.4.4) |
| `mh_own_first` | on | I miei oggetti prima di tutto il resto (2.4.4) |
| `mh_order` | offers | Cosa viene prima (2.4.4) |
| `mh_days` | 0 | Chiedere di nuovo un andamento a Steam (2.4.4) |
| `mh_keep_days` | 0 | Quanto andamento conservare (2.4.4) |
| `mh_min_offers` | 0 | Solo oggetti con almeno queste offerte (2.4.4) |
| `mh_min_price` | 0.0 | Solo oggetti a partire da questo prezzo (dollari USA) (2.4.4) |
| `mh_only` | "" | Solo questi giochi (AppID) (2.4.4) |
| `mh_skip` | "" | Salta questi giochi (AppID) (2.4.4) |
| `mh_pause` | 8 | Pausa tra due domande (secondi) (2.4.4) |
| `mh_adapt` | on | Rallentare da solo dopo «troppe richieste» (2.4.4) |
| `mh_rest_minutes` | 5 | Pausa dopo «troppe richieste» (minuti, raddoppia ogni volta) (2.4.4) |
| `mh_cap_gb` | 10 | Dimensione massima di questo file (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Lascia sempre libero sull'unità (GB) (2.4.4) |
| `swap_need` | missing | Scambia carte – Ricevi (2.6.5) |
| `swap_fair` | missing | Scambia carte – L'altra persona riceve (2.6.5) |
| `swap_keep` | 1 | Scambia carte – Quante copie di ogni carta tieni (2.6.5) |
| `swap_max` | 20 | Scambia carte – Massimo di scambi per offerta (0 = tutti) (2.6.5) |
| `swap_foil` | on | Scambia carte – Scambia anche carte foil (solo foil con foil) (2.6.5) |
| `swap_skip_full` | on | Scambia carte – Salta le medaglie già al livello massimo (2.6.5) |
| `swap_keep_theirs` | 1 | Scambia carte – Quante copie di ogni carta tiene l'altra persona (2.6.5) |
| `swap_max_loss` | 0.0 | Scambia carte – La tua carta può valere al massimo questo in più (0 = non importa) (2.6.5) |
| `swap_skip_games` | – | Scambia carte – Salta questi giochi (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Scambia carte – Riserva le carte di un'offerta aperta per tanti giorni (0 = no) (2.6.5) |
| `swap_most` | 50 | Scambia carte – Massimo di persone per ricerca (0 = tutte) (2.6.5) |
| `swap_pause` | 8 | Scambia carte – Pausa tra due domande (secondi) (2.6.5) |
| `swap_login` | off | Scambia carte – Leggi con il tuo accesso (mostra anche gli inventari solo per amici) (2.6.5) |
| `swap_fill` | on | Scambia carte – Indica le carte nel link alla pagina di scambio (2.6.5) |
| `swap_only` | off | Scambia carte – Mostra solo persone con scambi possibili (2.6.5) |
| `swap_hours` | 12 | Scambia carte – Le carte degli amici valgono come attuali per tante ore (2.6.5) |
| `swap_people` | [] | Scambia carte – Aggiungi persona (2.6.5) |
| `swap_hidden` | [] | Scambia carte – Non chiedere mai a questa persona (2.6.5) |
| `buy_goal` | `set` | Compra le carte mancanti – Obiettivo: `set` = completa ogni set una volta / `level` = fino al livello di medaglia scelto (4.0.1) |
| `buy_level` | 5 | Compra le carte mancanti – Raccogli carte fino a questo livello di medaglia [1–5] (3.2.7) |
| `buy_foil` | no | Compra le carte mancanti – Anche medaglie brillanti (costose) (3.2.7) |
| `buy_min_have` | 1 | Compra le carte mancanti – Solo set con almeno questo numero di carte diverse (0 = anche quelli mai iniziati) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Compra le carte mancanti – Solo set completi almeno a questa percentuale [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Compra le carte mancanti – Solo giochi con almeno queste ore [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Compra le carte mancanti – Quanti set in una volta (0 = tutti) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Compra le carte mancanti – Quali set per primi: `fewest` = meno carte mancanti / `cheap` = più economici / `played` = prima i più giocati / `name` = per nome (3.2.7) |
| `buy_max_card` | 0 | Compra le carte mancanti – Escludi i set con una carta più cara di (0 = nessun limite) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Compra le carte mancanti – Escludi i set che costano in totale più di (0 = nessun limite) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Compra le carte mancanti – Non superare questo importo in una volta (0 = nessun limite) [0–100000] (3.2.7) |
| `buy_skip_drops` | no | Compra le carte mancanti – Escludi i giochi che danno ancora carte gratis (3.2.7) |
| `buy_skip_games` | – | Compra le carte mancanti – Salta questi giochi (AppID) (3.2.7) |
| `buy_again_days` | 1 | Compra le carte mancanti – Non riproporre un set aperto su Steam per questi giorni [0–60] (3.2.7) |
| `buy_per_page` | 15 | Compra le carte mancanti – Carte diverse in una pagina di Steam [1–100] (3.2.7) |
| `buy_open` | sì | Compra le carte mancanti – All'apertura della pagina leggi ciò che è troppo vecchio (3.2.7) |
| `buy_pause` | 3 | Compra le carte mancanti – Pausa tra due domande (secondi) [1–60] (3.2.7) |
| `buy_hours` | 6 | Compra le carte mancanti – Carte e prezzi valgono come aggiornati per queste ore [1–720] (3.2.7) |
| `buy_all` | sì | Compra le carte mancanti – Leggi a poco a poco in background i prezzi di tutti i set adatti (3.9.8) |
| `buy_all_pause` | 8 | Compra le carte mancanti – Pausa tra due domande in background (secondi) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Compra le carte mancanti – Rileggi i prezzi in background dopo questi giorni [1–90] (3.9.8) |
| `fc_by` | `total` | Confronta con gli amici – I posti contano: `total` = tutte le ore / `recent` = le ultime due settimane (3.1.2) |
| `fc_view` | `friends` | Confronta con gli amici – Mostra per primo: `friends` = Amici / `together` = Un amico / `games` = Gioco per gioco (3.1.2) |
| `fc_open` | sì | Confronta con gli amici – All'apertura della pagina leggi ciò che è troppo vecchio (3.1.2) |
| `fc_free` | sì | Confronta con gli amici – Conta i giochi gratuiti giocati (3.1.2) |
| `fc_private` | sì | Confronta con gli amici – Mostra anche gli amici senza ore visibili (3.1.2) |
| `fc_played` | no | Confronta con gli amici – Solo giochi giocati da entrambi (3.1.2) |
| `fc_min_hours` | 0 | Confronta con gli amici – Giochi: solo da queste ore in su (0 = tutti) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Confronta con gli amici – Salta questi giochi (AppID) (3.1.2) |
| `fc_most` | 0 | Confronta con gli amici – Al massimo questi amici alla volta (0 = tutti) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Confronta con gli amici – Pausa tra due domande (secondi) [0–60] (3.1.2) |
| `fc_hours` | 24 | Confronta con gli amici – Le ore degli amici valgono come attuali per queste ore [1–720] (3.1.2) |
| `fc_hidden` | [] | Confronta con gli amici – Non chiedere mai a questa persona (3.1.2) |
| `ng_kind` | `any` | Serata giochi – Che cosa permette: `any` = Tutti i giochi multigiocatore / `online` = Online / `coop` = Insieme (co-op) / `versus` = Uno contro l'altro / `couch` = Su un divano solo / `lan` = In rete locale (3.6.7) |
| `ng_show` | `any` | Serata giochi – Chi ce l'ha: `any` = Tutto ciò che si può / `all` = Ce l'hanno tutti / `share` = Basta una copia / `buy` = Manca a qualcuno (3.6.7) |
| `ng_sort` | `played` | Serata giochi – Ordine: `played` = Più ore insieme / `fresh` = Prima i meno giocati / `liked` = Prima le recensioni migliori / `name` = Per nome / `price` = Prima i più economici (3.6.7) |
| `ng_played` | `any` | Serata giochi – Giocato finora: `any` = Nuovi e conosciuti / `new` = Nuovo per tutti / `known` = Lo conoscono tutti (3.6.7) |
| `ng_missing` | 1 | Serata giochi – Proponi l'acquisto se il gioco manca al massimo a tante persone (0 = mai) [0–10] (3.6.7) |
| `ng_price` | 0 | Serata giochi – Proponi l'acquisto fino a questo prezzo a persona (0 = non importa) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Serata giochi – Recensioni: almeno questa percentuale di positive (0 = non importa) [0–100] (3.6.7) |
| `ng_share` | sì | Serata giochi – Conta i giochi con Remote Play Together, dove basta una copia (3.6.7) |
| `ng_free` | sì | Serata giochi – Mostra i giochi gratuiti che qualcuno deve ancora aggiungere (3.6.7) |
| `ng_most` | 2000 | Serata giochi – Chiedi al negozio al massimo di tanti giochi [100–20000] (3.6.7) |
| `ng_open` | sì | Serata giochi – Leggi ciò che manca appena il gruppo cambia (3.6.7) |
| `ng_names` | sì | Serata giochi – Scrivi nel testo copiato a chi manca un gioco (3.6.7) |
| `ng_skip` | – | Serata giochi – Salta questi giochi (AppID) (3.6.7) |
| `ng_hours` | 24 | Serata giochi – I dati del negozio valgono per tante ore [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Confronta gli obiettivi – I posti contano: `unlocked` = obiettivi sbloccati / `perfect` = giochi al 100 % / `average` = completamento medio (3.2.6) |
| `fa_view` | `friends` | Confronta gli obiettivi – Mostra per primo: `friends` = Amici / `together` = Un amico / `games` = Gioco per gioco (3.2.6) |
| `fa_show` | `all` | Confronta gli obiettivi – Di un amico, mostra: `all` = tutti i giochi / `theirs` = il tuo amico ne ha di più / `mine` = tu ne hai di più (3.2.6) |
| `fa_open` | sì | Confronta gli obiettivi – All'apertura della pagina leggi ciò che è troppo vecchio (3.2.6) |
| `fa_secret` | no | Confronta gli obiettivi – Mostra il testo degli obiettivi nascosti (3.2.6) |
| `fa_started` | no | Confronta gli obiettivi – Solo giochi iniziati da entrambi (3.2.6) |
| `fa_min_total` | 0 | Confronta gli obiettivi – Giochi: solo da questo numero di obiettivi (0 = tutti) [0–5000] (3.2.6) |
| `fa_unplayed` | no | Confronta gli obiettivi – Chiedi anche dei giochi senza tempo di gioco (più richieste a Steam) (3.2.6) |
| `fa_most` | 0 | Confronta gli obiettivi – Al massimo questi amici alla volta (0 = tutti) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Confronta gli obiettivi – Pausa tra due domande (secondi) [0–60] (3.2.6) |
| `fa_single` | 50 | Confronta gli obiettivi – Se Steam risponde solo gioco per gioco: al massimo questi giochi per amico (0 = nessuno) [0–500] (3.2.6) |
| `fa_hours` | 72 | Confronta gli obiettivi – Gli obiettivi degli amici valgono come attuali per queste ore [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Modalità autodistruzione – Timer di sicurezza (secondi, almeno 120) (2.6.6) |
| `boom_what` | `idle` | Modalità autodistruzione – Tipo di autodistruzione. "Davvero" significa: Steam avvia il gioco come se avessi cliccato Gioca. Restano fuori programmi, strumenti, giochi da aggiornare e tutto ciò che le protezioni escludono. I giochi che usano un altro launcher potresti doverli chiudere tu. `idle` = Tutta la libreria in idle / `real` = Tutti i giochi installati, davvero / `both` = Entrambi: installati davvero, il resto in idle (3.0.2) |
| `boom_phone` | off | Modalità autodistruzione – I telefoni possono avviare questa modalità. Spento (consigliato): nessun telefono può avviarla, nemmeno uno admin. Fermare funziona sempre. Si cambia solo qui sul PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Modalità autodistruzione – Giochi veri: pausa tra due (secondi) (3.0.2) |
| `boom_real_max` | 0 | Modalità autodistruzione – Giochi veri: al massimo (0 = tutti) (3.0.2) |
| `boom_real_grace` | 10 | Modalità autodistruzione – Giochi veri: tempo per chiudersi da soli (secondi) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Modalità autodistruzione – Cosa parte (2.6.6) |
| `boom_excluded` | off | Modalità autodistruzione – Avvia anche i giochi esclusi (2.6.6) |
| `boom_wave` | 10 | Modalità autodistruzione – Giochi per ondata (2.6.6) |
| `boom_wave_pause` | 1.0 | Modalità autodistruzione – Pausa tra due ondate (secondi) (2.6.6) |
| `boom_minutes` | 0 | Modalità autodistruzione – Termina dopo (minuti, 0 = finché non fermo) (2.6.6) |
| `boom_min_free_mb` | 0 | Modalità autodistruzione – Freno d'emergenza: termina sotto (MB di memoria liberi, 0 = spento) (2.6.6) |
| `boom_low_priority` | on | Modalità autodistruzione – Lascia prima il processore a Windows e al registro (2.6.6) |
| `boom_resume` | on | Modalità autodistruzione – Poi riprendi ciò che girava prima (2.6.6) |
| `boom_backup` | on | Modalità autodistruzione – Salva impostazioni e database prima dell'avvio (2.6.6) |
| `boom_beat_seconds` | 1.0 | Modalità autodistruzione – Registro: annota lo stato ogni (secondi) (2.6.6) |
| `boom_keep_logs` | 10 | Modalità autodistruzione – Registri da conservare (2.6.6) |
| `mw_on` | on | Avviso di prezzo – Controlla i prezzi della lista osservati (consigliato) (2.6.1) |
| `mw_minutes` | 30 | Avviso di prezzo – Controlla ogni … minuti (2.6.1) |
| `mw_desktop` | on | Avviso di prezzo – Messaggio su questo PC (2.6.1) |
| `mw_phone` | on | Avviso di prezzo – Messaggio sul telefono (2.6.1) |
| `mw_quiet` | off | Avviso di prezzo – Ore di silenzio: nessun avviso in questo periodo (2.6.1) |
| `mw_quiet_from` | 22 | Avviso di prezzo – Silenzio dalle (ora) (2.6.1) |
| `mw_quiet_to` | 8 | Avviso di prezzo – Silenzio fino alle (ora) (2.6.1) |
| `mw_quiet_do` | later | Avviso di prezzo – Avvisi delle ore di silenzio (2.6.1) |
| `mw_new_drop` | 10 | Avviso di prezzo – Avvisa quando scende del … % (0 = no) (2.6.1) |
| `mw_new_rise` | 0 | Avviso di prezzo – Avvisa quando sale del … % (0 = no) (2.6.1) |
| `mw_new_days` | 7 | Avviso di prezzo – La variazione conta entro (2.6.1) |
| `mw_new_once` | off | Avviso di prezzo – Avvisa una volta sola, poi disattiva (2.6.1) |
| `mw_source` | lowest | Avviso di prezzo – Quale prezzo conta (2.6.1) |
| `mw_confirm` | 1 | Avviso di prezzo – Avvisa solo dopo così tanti controlli di fila (2.6.1) |
| `mw_rearm` | 3 | Avviso di prezzo – Di nuovo pronto quando il prezzo è tornato indietro del … % (2.6.1) |
| `mw_more` | 10 | Avviso di prezzo – Avvisa ancora se il prezzo si muove di un altro … % (0 = no) (2.6.1) |
| `mw_repeat_hours` | 0 | Avviso di prezzo – Ricorda ogni … ore finché dura (0 = no) (2.6.1) |
| `mw_min_sold` | 0 | Avviso di prezzo – Avvisa solo se in 24 ore ne sono stati venduti almeno (2.6.1) |
| `mw_pause` | 8 | Avviso di prezzo – Pausa tra due domande (secondi) (2.6.1) |
| `mw_adapt` | on | Avviso di prezzo – Rallentare da solo dopo «troppe richieste» (2.6.1) |
| `mw_rest_minutes` | 5 | Avviso di prezzo – Pausa dopo «troppe richieste» (minuti, raddoppia ogni volta) (2.6.1) |
| `mw_log_most` | 200 | Avviso di prezzo – Quanti avvisi passati conservare (2.6.1) |
| `cleanup_steam_leftovers` | sì | residui di Steam |

## Telecomando dal telefono
| Chiave | Predefinito | Significato |
|---|---|---|
| `remote_enabled` | no | acceso/spento |
| `remote_port` | 8765 | porta |
| `remote_address` (2.2.3) | – | Indirizzo nel codice QR; vuoto = il primo (rete domestica) |
| `remote_tls` | sì | cifratura |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | rinnovo del certificato |
| `remote_relay` (2.1.6) | off | A casa e fuori |
| `remote_relay_url` | – | Indirizzo della cassetta postale |
| `remote_relay_access` / `remote_relay_key` | – | Le due chiavi della cassetta postale, salvate cifrate |
| `remote_relay_actions` | on | Comandare anche fuori casa (disattivato: solo guardare) |
| `remote_relay_login` | on | Accesso a Steam anche fuori casa |
| `remote_relay_log` | on | Mostrare il registro anche fuori casa |
| `remote_phones` (2.5.7) | – | I telefoni associati con chiavi e permessi, salvati cifrati |
| `remote_new_role` | `control` | Diritti dei telefoni appena associati (`read`, `control`) |
| `remote_relay_admin` | sì | I telefoni admin possono gestire i telefoni anche fuori casa |
| `remote_control_login` | sì | I telefoni con «Controllo» possono anche accedere a Steam |
| `remote_control_settings` (2.9.8) | sì | I telefoni con «Controllo» possono cambiare le impostazioni del programma. Le pagine su accesso, login e altri servizi richiedono sempre un telefono admin. |
| `remote_sync_phones` (3.1.5) | sì | I telefoni associati che possono cambiare le impostazioni condividono quelle di questo PC |
| `remote_friends` (3.2.1) | `all` | I telefoni possono vedere il confronto con gli amici: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. I nomi e le ore dei tuoi amici vanno allora da questo PC al telefono, sempre sulla linea cifrata. Il telefono non ne salva nulla. |
| `remote_friend_achievements` (3.2.6) | `same` | I telefoni possono vedere il confronto degli obiettivi: `same` = Come per le ore / `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. I nomi dei tuoi amici e i loro obiettivi vanno allora da questo PC al telefono, sempre sulla linea cifrata. Steam mostra comunque entrambi a tutti, e il telefono non ne salva nulla. |
| `remote_night` (3.6.7) | `same` | I telefoni possono vedere la serata giochi: `same` = Come per le ore / `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. I nomi dei tuoi amici e i giochi che hanno passano allora da questo PC al telefono, sempre sulla linea cifrata. Steam mostra comunque entrambi a tutti, e il telefono non ne salva nulla. |
| `remote_paid` (3.3.0) | `admin` | Quali telefoni possono vedere i prezzi pagati: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Ciò che hai comprato e quanto è costato va allora da questo PC a quei telefoni, solo sulla linea cifrata. Nessun dato di pagamento viene letto o inviato. |
| `remote_wishes` (3.3.3) | `all` | Quali telefoni possono vedere la lista dei desideri: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. La lista, i prezzi e i tuoi desideri vanno allora da questo PC a quei telefoni, solo sulla linea cifrata. Per cambiare un desiderio serve un telefono che può comandare. |
| `remote_saves` (3.3.4) | `all` | Quali telefoni possono vedere i backup dei salvataggi: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. A quei telefoni vanno solo i nomi dei giochi e la data e la dimensione dei backup, mai un file. Un telefono che può comandare può anche avviare un backup. |
| `remote_level` (3.3.5) | `all` | Quali telefoni possono vedere il livello Steam: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. A quei telefoni vanno il tuo livello, i tuoi XP e le medaglie della via più economica. Un telefono che può comandare può anche far chiedere di nuovo al PC. |
| `remote_steam_check` (3.3.7) | `all` | I telefoni possono vedere il controllo di Steam: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. La pagina mostra solo quali risposte sono come previsto, mai cosa contengono. |
| `remote_shots` (3.3.8) | `all` | Quali telefoni possono vedere quanti screenshot ci sono: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. A quei telefoni vanno solo i nomi dei giochi, numeri, date e dimensioni. Un telefono che può comandare può anche far copiare le nuove immagini. |
| `remote_shot_pics` (3.3.8) | `off` | Quali telefoni possono vedere le miniature degli screenshot: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Disattivato finché non lo attivi, perché negli screenshot si possono vedere chat o nomi. Viene inviata solo la miniatura di Steam, larga circa 200 pixel, tramite la connessione cifrata e solo quando apri un gioco nell'app. Il telefono non la salva. |
| `remote_room` (3.4.0) | `all` | Chi vede i dischi e i giochi installati: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve il nome breve di ogni disco, lo spazio libero e, per gioco, nome, dimensione, ore proprie, ultima partita ed età del backup dei salvataggi. Nessuna cartella. Dal telefono non si può disinstallare nulla. |
| `remote_diary` (3.4.1) | `all` | Chi vede il diario di gioco: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve quando e quanto hai giocato a ogni gioco, e le ore reali della tua libreria. Dal telefono non si può cambiare né eliminare nulla. |
| `remote_trophies` (3.4.3) | `all` | Bacheca dei trofei sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve i nomi dei tuoi achievement più rari con il gioco, i punti e le somme. I giochi nascosti restano fuori. |
| `remote_pile` (3.4.4) | `all` | Chi vede la pila della vergogna: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve i nomi dei tuoi giochi con il loro stato, le tue ore, la durata e quando hai giocato davvero l'ultima volta. Può anche impostare lo stato di un gioco. |
| `remote_gone` (3.4.7) | `all` | Giochi non più in vendita sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve i nomi di questi giochi, da quando sono spariti e le tue ore di gioco, su richiesta anche quelli della lista dei desideri. I giochi nascosti restano fuori. |
| `remote_addons` (3.4.9) | `all` | DLC dei tuoi giochi sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve i nomi e i prezzi dei DLC mancanti e quanti DLC hai per ogni gioco. I giochi nascosti restano fuori. |
| `remote_launch` (3.5.0) | `control` | Opzioni di avvio sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Solo in lettura: un'opzione di avvio può lanciare qualsiasi programma, quindi si cambiano solo sul PC. Password e chiavi sono oscurate, i giochi nascosti restano fuori. |
| `remote_players` (3.5.2) | `all` | Numero di giocatori sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve i nomi dei tuoi giochi, quante persone ci giocano e le tue ore. I giochi nascosti restano fuori. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. I telefoni vedono i giochi con numero e dimensione dei file, mai nomi o contenuti. Le copie vanno sempre sul PC. I giochi nascosti restano fuori. |
| `remote_jotter` (3.5.5) | `control` | Note sui giochi sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve tutto quello che hai scritto, i voti, gli stati e le tue ore, sempre cifrati. Non conserva nulla. I telefoni che possono comandare possono anche scrivere. I giochi nascosti restano fuori. |
| `remote_shops` (3.5.6) | `all` | Giochi di altri negozi sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve i nomi, i negozi, se un gioco è installato, le tue ore e la corrispondenza con Steam. Mai una cartella. I giochi nascosti restano fuori. |
| `remote_companions` (3.5.8) | `control` | Programmi per i giochi sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono vede i nomi dei programmi, se sono aperti e cosa è successo, mai un file o una cartella. I telefoni che possono comandare attivano o disattivano un programma, ma non ne aggiungono né avviano. |
| `remote_mods` (3.5.9) | `all` | Mod del Workshop sui telefoni: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. I telefoni vedono le mod con stato e dimensione, mai una cartella di questo PC. Le copie restano sempre sul PC. I giochi nascosti restano nascosti. |
| `remote_downloads` (3.4.6) | `all` | Chi vede i download di Steam: `all` = Tutti i telefoni associati / `control` = Solo telefoni con «Controllo» o «Admin» / `admin` = Solo telefoni admin / `off` = Nessun telefono, solo questo PC. Il telefono riceve nome e dimensione di ciò che Steam scarica e ha scaricato, la velocità e se l'idle si fa da parte. Nessuna cartella. Un telefono che può controllare può far spostare o riprendere l'idle. |
| `remote_read_log` | sì | I telefoni in «Solo lettura» possono vedere il registro |
| `remote_phone_note` | sì | Messaggio su questo PC quando viene associato un telefono |
| `remote_away_days` | 0 | Scollega i telefoni assenti da questi giorni (0 = mai) |
| `remote_patch_show` (2.9.4) | sì | Mostrare la data dell'aggiornamento di sicurezza dei telefoni Android |
| `remote_patch_days` | 90 | Segnala gli aggiornamenti di sicurezza più vecchi di questi giorni (0 = mai) |
| `remote_relay_pair` (2.7.2) | sì | Associa nuovi telefoni tramite la cassetta postale |
| `remote_invite_minutes` | 10 | Associazione da ovunque: minuti alla scadenza del codice QR |
| `remote_invite_phones` | 1 | Associazione da ovunque: telefoni ammessi da un codice QR |
| `chat_on` (2.5.8) | sì | Messenger tra questo PC e i telefoni |
| `chat_between` | sì | I telefoni possono scriversi tra loro |
| `chat_read_only` | sì | I telefoni in sola lettura possono scrivere |
| `chat_road` | sì | Anche fuori casa, tramite la tua casella Cloudflare |
| `chat_receipts` | sì | Mostra agli altri cosa ho letto |
| `chat_sound` | sì | Suono per i nuovi messaggi |
| `chat_secret` | no | Copri i nuovi messaggi (top secret) |
| `chat_enter` | sì | Invio spedisce, Maiusc + Invio va a capo |
| `chat_note` | `name` | Notifica per i nuovi messaggi (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | I nuovi messaggi si autodistruggono dopo la lettura (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Elimina i messaggi su questo dispositivo dopo (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | I messaggi non consegnati attendono (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nuova chiave delle lettere dopo (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Stesse impostazioni su tutti i dispositivi: Condiviso dal messenger (`note` = Notifica per i nuovi messaggi, `receipts` = Mostra agli altri cosa ho letto, `secret` = Copri i nuovi messaggi (top secret), `burn` = I nuovi messaggi si autodistruggono dopo la lettura, `keep` = Elimina i messaggi su questo dispositivo dopo, `keys` = Nuova chiave delle lettere dopo, `groups` = Modificare i gruppi da ogni dispositivo) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Stesse impostazioni su tutti i dispositivi: Condiviso dalle altre impostazioni (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Conserva una cronologia dei ping |
| `ping_keep_days` | 365 | Conserva i ping (giorni). 0 = per sempre. Si conservano al massimo le 4.000 misurazioni più recenti. |
| `nb_way` (2.9.6) | `calm` | Quando deve arrivare il messaggio? `calm` = Raggruppato, appena non arriva più nulla di nuovo (consigliato), `every` = Raggruppato, a intervalli fissi, `daily` = Raggruppato, una volta al giorno, `each` = Subito, uno per uno (molti messaggi) |
| `nb_kinds` | `free, game` | Che cosa viene raggruppato: `free` = Nuovi pacchetti gratuiti aggiunti, `game` = Un gioco ha raggiunto l'obiettivo, `other` = Tutto il resto (eventi di Steam, prezzi, interruzioni di Internet…) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nulla di nuovo da (minuti) / Ma attendi al massimo (minuti) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervallo (minuti) / A che ora (0–23) |
| `nb_names` | 5 | Quanti pacchetti o giochi nominare (0 = solo il numero) |
| `nb_ver_way` (4.0.2) | `pace` | Nuove versioni di questo programma: `pace` = La prima subito, le successive insieme (consigliato), `daily` = Raggruppato, una volta al giorno, `each` = Subito, uno per uno (molti messaggi) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Prossimo messaggio non prima di (ore) / A che ora (0–23) |
| `push_enabled` (1.8.8) | no | Invia messaggi al telefono |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Che cosa segnalare: `game` = Un gioco ha raggiunto l'obiettivo, `finished` = Tutto finito, `stopped` = Fermato con lavoro rimasto, `standby` = In attesa di nuovi giochi, `free` = Nuovi pacchetti gratuiti aggiunti, `notice` = Eventi di Steam (saldi, adesivi, date), `offline` = Allarme: il PC non è più raggiungibile, `started` = È stato avviato qualcosa |
| `push_topic` | – | Canale privato (tienilo segreto come una password) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Server ntfy / Token di accesso (facoltativo) |
| `push_offline_minutes` / `push_offline_running` | 30 / sì | Allarme offline dopo (minuti) / Allarme offline solo se qualcosa è in corso |
| `push_names` / `push_pc_name` | sì / no | Indica i nomi dei giochi / Indica il nome di questo PC |
| `push_collect_minutes` | 5 | Raggruppa i giochi finiti per (minuti, 0 = subito) |
| `push_priority` | 3 | Importanza (1 = senza suono, 5 = urgente) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | no / 22 / 8 | Ore di silenzio: arrivano senza suono / Silenzio dalle (ora) / Silenzio fino alle (ora) |
| `push_alarm_loud` | no | L'allarme offline può suonare anche allora |
| `push_day_max` | 100 | Numero massimo di messaggi al giorno |
| `push_click` | sì | Toccando un messaggio si apre la nostra app |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | no | Notizie su Discord, Telegram e altro – Invia qui le notizie (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Che cosa segnalare: `game` = Un gioco ha raggiunto l'obiettivo, `finished` = Tutto finito, `stopped` = Fermato con lavoro rimasto, `standby` = In attesa di nuovi giochi, `free` = Nuovi pacchetti gratuiti aggiunti, `event` = Eventi di Steam (saldi, adesivi, date), `check` = Allarme: controlla il tempo di gioco, `limit` = Tutti i posti di Steam sono occupati, `net` = Internet assente, `morning` = Rapporto del buongiorno, `price` = Avviso di prezzo, `giveaway` = Giochi gratis di altri negozi, `release` = Calendario delle uscite, `news` = Novità dei tuoi giochi, `power` = Sospensione del PC, `started` = È stato avviato qualcosa, `paid` = Prezzi pagati (3.3.0), `cards` = Controllo carte (3.3.1), `wish` = Lista dei desideri e allarme offerte (3.3.3), `saves` = Backup automatico dei salvataggi (3.3.4), `level` = Livello Steam (3.3.5), `steam` = Controllo di Steam (3.3.7), `shots` = Copiare gli screenshot automaticamente (3.3.8), `room` = Fare spazio sui dischi pieni (3.4.0), `diary` = Diario di gioco (3.4.1), `trophy` = Bacheca dei trofei (3.4.3), `pile` = Pila della vergogna (3.4.4), `download` = Download di Steam (3.4.6), `gone` = Non più in vendita (3.4.7), `addon` = DLC dei tuoi giochi (3.4.9), `players` = Numero di giocatori (3.5.2), `cloud` = Salvataggi nello Steam Cloud (3.5.3), `mods` = Mod del Workshop (3.5.9), `shops` = Giochi di altri negozi (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | sì | Indica i nomi dei giochi |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | no | Arrivano sempre senza suono |
| `out_discord_url` / `out_discord_card` | – / sì | Discord: URL del webhook (tienilo segreto) / Come scheda colorata invece di testo semplice |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token del tuo bot / Numero della chat o @canale / Argomento di un gruppo (numero, 0 = nessuno) |
| `out_home_way` | `panel` | Home Assistant: Arriva come: `panel` = Avviso in Home Assistant, `notify` = Messaggio a un dispositivo (notify), `event` = Evento per automazioni, `webhook` = Webhook (senza token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Indirizzo di Home Assistant / Token di accesso a lunga durata / Servizio, ad esempio mobile_app_mio_telefono / ID del webhook (tienilo segreto) |
| `out_web_url` / `out_web_token` | – | Un tuo indirizzo (webhook): Indirizzo (https://…) / Token di accesso (facoltativo, inviato come Bearer) |
| `out_web_form` | `json` | Formato: `json` = JSON con tutti i dettagli, `slack` = Slack (anche Mattermost, Rocket.Chat), `text` = Testo semplice |
| `out_home_alive` / `out_web_alive` | 0 | Segno di vita ogni (minuti, 0 = nessuno) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | no / 22 / 8 | Ore di silenzio: arrivano senza suono / Silenzio dalle (ora) / Silenzio fino alle (ora) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / no / 200 | Raggruppa i giochi finiti per (minuti, 0 = subito) / Indica il nome di questo PC / Numero massimo di messaggi al giorno |
| `phone_login` (2.0.3) | sì | Accesso a Steam con il telefono: Consenti l'accesso con il telefono |
| `phone_login_keep` | sì | Conserva questo accesso cifrato e rinnovalo da solo |
| `phone_login_notify` | sì | Avvisa il telefono quando serve un accesso |
| `phone_login_screen` | sì | Mostra il codice QR sullo schermo del PC |
| `phone_login_warn` | sì | Avvisa per tempo quando l'accesso non può più rinnovarsi da solo |
| `phone_login_minutes` | 5 | Attesa della conferma (minuti) (1–30) |
| `phone_login_name` | – | Nome che Steam mostra per questo PC (vuoto = automatico) |
| `morning_enabled` (1.9.6) | sì | Rapporto del buongiorno: Invia il rapporto |
| `morning_hour` / `morning_minute` | 8 / 0 | Ora (0–23) / Minuto (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | In questi giorni |
| `morning_late_hours` | 6 | PC spento: invialo ancora fino a queste ore dopo (0 = solo puntuale) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Cosa contiene: `hours` = Ore giocate, `games` = Giochi con più ore, `free` = Nuovi giochi gratis, `ach` = Nuovi achievement, `errors` = Errori, `now` = Cosa è in esecuzione adesso, `total` = Tempo di gioco totale, `joke` = Una battuta finale |
| `morning_top` | 3 | Numero massimo di nomi per riga |
| `morning_skip_empty` | no | Non inviare nulla se non è successo nulla |
| `morning_phone` / `morning_desktop` | sì / no | Messaggio sul telefono / Messaggio su questo PC |
| `morning_push_names` | no | Invia anche i nomi dei giochi tramite il server push esterno (ntfy) |

## Assistenti IA (MCP)
| Chiave | Predefinito | Significato |
|---|---|---|
| `ai_enabled` | no | assistenti IA sì/no |
| `ai_control` | no | consenti controllo (no = sola lettura) |
| `ai_port` | 8766 | porta (solo 127.0.0.1) |
| `ai_key` | – | chiave dell'interfaccia |
| `ai_blocked_tools` | `[]` | Cosa può usare un'IA: Togli una spunta e nessuna app IA la vede più. Tutto spuntato = consigliato. |
| `ai_max_page` | 200 | Voci massime per risposta (10–1000) |
| `ai_lock_tries` | 10 | Chiavi errate prima del blocco (3–100) |
| `ai_lock_seconds` | 60 | Durata del blocco in secondi (10–3600) |
| `ai_plugin_link` | no | L'estensione/il plugin di Claude trova da solo indirizzo e chiave (un file solo per il tuo account utente) |

## Estensione del browser (2.7.8)

Mostra sulle pagine di Steam nel browser a che punto è un gioco qui: ore, obiettivo, achievement, in corso o no. Un clic lo avvia o lo ferma.

| Chiave | Predefinito | Significato |
|---|---|---|
| `browser_enabled` | no | Fai entrare l'estensione del browser |
| `browser_control` | sì | L'estensione può avviare e fermare giochi. Disattivato: guarda soltanto. Non può mai sbloccare achievement e i giochi esclusi restano esclusi. |
| `browser_port` | 8767 | porta (solo 127.0.0.1) |
| `browser_key` | – | chiave dell'interfaccia |
| `browser_lock_tries` | 10 | Chiavi errate prima del blocco (3–100) |
| `browser_lock_seconds` | 60 | Durata del blocco in secondi (10–3600) |

## Riga di comando e modalità server (1.5.5)
| Chiave | Predefinito | Significato |
|---|---|---|
| `cli_enabled` | sì | Questa finestra risponde alla riga di comando (consigliato) |
| `cli_achievements` | sì | I comandi possono avviare lo sblocco degli obiettivi (ogni volta solo con --yes) |
| `server_start` | `playtime` | La modalità server avvia `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuti di attesa di Steam e dell'accesso all'avvio (0 = senza limite) |
| `server_check_seconds` | 60 | Secondi tra due controlli che Steam sia ancora attivo (0 = mai) |
| `server_status_minutes` | 30 | Minuti tra due righe di stato nel registro (0 = mai) |
| `server_exit_when_done` | no | Termina la modalità server quando non resta nulla da fare |
| `server_remote` | sì | La modalità server gestisce anche il telecomando dal telefono (se attivo) |
| `server_ai` | sì | La modalità server gestisce anche gli assistenti IA (se attivi) |

## Cache
**Tutto in Impostazioni → «Cache e catalogo Steam»:** le opzioni di inventario, cronologia, prezzi del mercato, pacchetti di giochi, ProtonDB, durata, percentuali degli achievement, famiglia, classifiche, ping e immagini erano sparse in altre pagine e finestre. Ora sono qui, ordinate per tema; tutti i tuoi valori restano com’erano. (2.4.3)

| Chiave | Predefinito | Significato |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = solo memoria, ricostruita a ogni avvio (1.3.1) |
| `catalog_memory` | `auto` | quanto del catalogo Steam sta nella RAM: `full` = tutto, `part` = solo la parte attiva, `auto` = in base alla RAM installata (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: tutto nella RAM a partire da questi GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: app i cui dati completi restano nella RAM (500–400000) |
| `cache_refresh` | `{}` | regola di aggiornamento per cache: `auto`, `never` o ogni N `minutes`/`hours`/`days` quando completa; minimo 60 min (catalogo, controllo del profilo, Free Packages) o 15 min (1.3.1) |
| `catalog_prices` | `false` | conservare il prezzo attuale e il minimo storico di ogni app a pagamento del catalogo, al massimo una volta al giorno (1.3.1) |
| `profile_scan_scope` | `catalog` | quali giochi copre il controllo del profilo Steam: `library` = solo la tua libreria, `catalog` = la tua libreria, poi il resto del catalogo Steam (consigliato); le sue risposte restano valide almeno 7 giorni, qualunque cosa dica `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | secondi tra due pagine dello store nel controllo del profilo Steam, 1–60 (1.4.6) |

## Pianificazioni di idle
| Chiave | Predefinito | Significato |
|---|---|---|
| `schedule_enabled` | `false` | pianificazioni sì/no (1.3.8) |
| `schedule_rules` | `[]` | fino a 50 regole: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = lunedì), `start`/`end` (`HH:MM`, fine prima dell'inizio = oltre la mezzanotte, uguale = tutto il giorno), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`AAAA-MM-GG[ HH:MM]`), `max_parallel` (0 = invariato) |
| `schedule_modes` | `{}` | per funzione: `outside` (`pause`, `stop`, `ignore`) e `auto_start` |
| `schedule_log` | `true` | scrivere ogni cambio nel registro |
| `schedule_apply_parallel` | `true` | le regole possono ridurre i giochi contemporanei |

## Registro
| Chiave | Predefinito | Significato |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dividi il log a questa dimensione, 0 = mai |
| `log_keep_files` | 3 | parti vecchie conservate, 0 = tutte |

## Editor di statistiche e obiettivi (1.3.7)
| Chiave | Predefinito | Significato |
|---|---|---|
| `stats_editor_enabled` | `true` | offri l'editor delle statistiche (clic destro → *Modifica statistiche*) |
| `stats_confirm` | `always` | chiedi prima di salvare: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | rispetta min./max. del gioco |
| `stats_respect_increment_only` | `true` | rispetta «può solo aumentare» (`false` = solo avviso) |
| `stats_respect_max_change` | `true` | avvisa di salti più grandi di quanto il gioco consente per salvataggio |
| `stats_edit_protected` | `false` | modifica comunque le statistiche protette |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | mostra statistiche protette / medie |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | avvisa da una modifica di questa percentuale / di questo valore, 0 = mai |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | backup prima di salvare / backup tenuti per gioco, 0 = tutti |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | mostra *Azzera tutto* / azzera anche gli obiettivi |
| `stats_save_wait_seconds` | 5 | secondi di attesa finché Steam ha salvato |
| `stats_float_decimals` | 2 | cifre decimali mostrate |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | chiedi prima di sbloccare/bloccare / carica le percentuali globali |
| `achv_default_filter` | `all` | filtro all'apertura: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | modifica comunque gli obiettivi protetti |
| `achv_allow_closed` | `false` | Prova anche gli obiettivi di DLC mancanti e quelli archiviati (2.5.9) |
