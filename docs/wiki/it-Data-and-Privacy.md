# Dati e privacy

## Dove sono i miei dati?

Per impostazione predefinita in **`Documenti/Steam Idle Automation`** – condivisa da entrambi i programmi e da tutte le versioni. *Impostazioni → Cartella dati* permette di passare a: accanto al programma (portable), la cartella dati delle app del sistema o qualsiasi cartella. I file esistenti vengono copiati, nulla viene cancellato.

## File

| File | Contenuto |
|---|---|
| `config.json` | tutte le impostazioni |
| `done.json` / `achievements_done.json` | giochi finiti (per fermarsi e riprendere) |
| `claimed_free.json` | pacchetti gratuiti riscattati e saltati, contatore attivazioni |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cache dei dati del negozio Steam; `free_cache.json` e `appdetails_cache.json` vengono salvati leggibili, una voce per riga (3.3.8) |
| `eta_stats.json` | ciò che la stima dei tempi ha imparato |
| `first_seen.json` | quando un gioco è comparso la prima volta (protezione rimborso) |
| `own_prices.json` | i tuoi prezzi (obiettivo prezzo all'ora) |
| `free_watch.json`, `wishlist_alerts.json` | memoria della sentinella e dell'allarme offerte |
| `keys_redeemed.json` | chiavi riscattate, **mascherate** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificato del telecomando |
| `steam_idle.log` (+ parti) | file di log |
| `savegames/`, `collections_backup/` | backup |
| `location.json` (per utente) | quale cartella dati è attiva |

## Cosa va dove

- Il programma parla **solo** con Steam (negozio, community, Web API) e – se lo usi – con IsThereAnyDeal e GitHub (controllo aggiornamenti).
- Nessuna telemetria, nessun account da noi, nessun cloud.
- Telecomando: telefono ↔ PC direttamente, cifrato.

## Segreti

- **Password di Steam:** mai necessaria, mai salvata.
- **Cookie del negozio:** su Windows in Gestione credenziali; altrove in `config.json` solo se *Ricordami* è attivo.
- **Chiave API:** in `config.json`. Il log nasconde automaticamente chiavi, cookie e codici.
- Non condividere `config.json` né screenshot delle impostazioni.

## Cancellare tutto

Disinstalla il programma, poi cancella `Documenti/Steam Idle Automation`. Su Windows rimuovi la voce `SteamIdleAutomation/FreePackagesCookies` da Gestione credenziali.
