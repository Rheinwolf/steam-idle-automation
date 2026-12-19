# Telecomando dal telefono 📱

Controlla il programma del PC dal telefono – niente cloud, niente account. Il telefono parla direttamente con il tuo PC.

## Due modi

| | Pagina del browser | App per telefono |
|---|---|---|
| Installazione | nulla – apri la pagina, *Aggiungi a Home* | `.apk` Android / `.ipa` iPhone dalla release |
| Più PC | no | sì |
| Notifiche in background | limitate | sì |

## Attivare (PC)

*Impostazioni → Telecomando dal telefono → Attiva.* Compaiono un **codice QR**, un **codice di abbinamento di 8 caratteri** e gli indirizzi del PC. La prima volta su Windows: consenti la richiesta del firewall.

## Abbinare (telefono)

- **Browser:** inquadra il QR con la fotocamera (stessa Wi-Fi).
- **App:** *Aggiungi PC → Scansiona QR*.

## Installare l'app

- **Android:** scarica `SteamIdleAutomation-vX.Y.Z-Android.apk`, aprilo, consenti una volta *Installa app sconosciute*. Gli aggiornamenti si installano sopra.
- **iPhone:** scarica `…-iOS-unsigned.ipa` e installalo con [Sideloadly](https://sideloadly.io/) e il tuo ID Apple gratuito. Apple fa funzionare queste app 7 giorni; Sideloadly le rinnova finché gira sul PC.

## Cosa puoi fare

Panoramica con avanzamento e tempo rimanente; avvia/ferma Ore di gioco, Obiettivi e Free Packages; liste con ricerca; avvia un singolo gioco; cambia i giochi contemporanei; leggi il log; ricevi notifiche (obiettivo raggiunto, pacchetti aggiunti, sessione finita). Gli obiettivi partono solo dopo una conferma sul telefono.

**Allarme offline:** se un PC non è raggiungibile per 30 minuti (15–240, impostabile per PC), il telefono ti avvisa una volta, e di nuovo quando torna.

## Sicurezza

- **Disattivato per impostazione predefinita.**
- Ogni richiesta richiede il codice; 10 codici errati bloccano quell'indirizzo per un minuto. *Nuovo codice* disconnette tutti i telefoni.
- **Cifrato (3.2.1):** HTTPS con un certificato creato dal PC stesso. Il QR contiene la sua impronta, quindi l'app accetta solo il *tuo* PC (pinning) – nessuno sulla stessa Wi-Fi può ascoltare. Dalla 3.2.6 il certificato è creato con la collaudata libreria `cryptography`/OpenSSL.
- **Nuovo certificato:** mai / a ogni avvio (predefinito) / ogni X giorni o settimane. I telefoni abbinati lo adottano da soli.
- Un browser avvisa una volta per certificato (autofirmato) – è normale.

## Fuori casa

Installa [Tailscale](https://tailscale.com/) su PC e telefono e usa l'indirizzo segnato *Tailscale* (100.x.x.x). Non aprire porte sul router.

Sviluppatori: l'API è descritta in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
