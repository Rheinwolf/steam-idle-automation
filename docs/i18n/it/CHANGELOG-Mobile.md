# Registro delle modifiche – Steam Idle Remote (app per telefono, Android + iPhone)

> 🌍 [English](../../../CHANGELOG-Mobile.md) · Italiano

L'app condivide il numero di versione dei programmi PC e viene ricompilata a ogni release. Una versione assente qui non contiene modifiche all'app.

## [3.0.8] – 2026-12-19

### Aggiunto – L'app per Android e iPhone
- **Una app per entrambi i telefoni:** scritta in Flutter (`mobile/`), così Android e iPhone hanno sempre le stesse funzioni e la stessa versione. Riusa codice del programma Flutter desktop (regole del codice di associazione, versione API, regole di ricerca).
- **Associazione:** scansiona il codice QR di *Impostazioni → Telecomando del telefono* o inserisci link / indirizzo e codice. Più PC sono possibili; indirizzo, porta e codice restano nella cassaforte del telefono (Android Keystore / Portachiavi iPhone).
- **Tutto ciò che fa il telecomando web:** panoramica con avanzamento e tempo restante, avvio/arresto di Tempo di gioco, Obiettivi (con conferma) e Pacchetti gratuiti, ricarica della libreria, elenchi con filtri e ricerca (stesse regole delle tabelle del PC: `>20`, `!demo`, `a | b`, `5..10`), avvio/arresto di singoli giochi con un tocco, giochi contemporanei, il registro. I pulsanti compaiono solo per ciò che il PC offre.
- **Notifiche:** controlla ogni PC circa ogni 15 minuti in background e segnala esecuzioni finite o fermate, giochi arrivati all'obiettivo e nuovi pacchetti gratuiti.
- **17 lingue**, lo stile scuro Steam dei programmi PC.
- **Download in ogni release:** `…-Android.apk` (firmato con la chiave del progetto, gli aggiornamenti si installano sopra) e `…-iOS-unsigned.ipa` (da installare con Sideloadly e il tuo Apple ID).
- **Test:** 18 test, 3 dei quali contro il vero server remoto Python (`mobile/tool/fake_pc.py`); hanno trovato e corretto un `Content-Length` mancante nei comandi.
