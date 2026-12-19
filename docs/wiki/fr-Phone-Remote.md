# Télécommande mobile 📱

Pilotez le programme du PC depuis votre téléphone – pas de cloud, pas de compte. Le téléphone parle directement à votre PC.

## Deux façons

| | Page navigateur | Application mobile |
|---|---|---|
| Installation | rien – ouvrir la page, *Ajouter à l'écran d'accueil* | `.apk` Android / `.ipa` iPhone de la version |
| Plusieurs PC | non | oui |
| Notifications en arrière-plan | limitées | oui |

## Activer (PC)

*Réglages → Télécommande mobile → Activer.* Un **QR code**, un **code d'appairage de 8 caractères** et les adresses du PC apparaissent. Première fois sous Windows : autorisez la question du pare-feu.

## Appairer (téléphone)

- **Navigateur :** scannez le QR code avec l'appareil photo (même Wi-Fi).
- **Application :** *Ajouter un PC → Scanner le QR code*.

## Installer l'application

- **Android :** téléchargez `SteamIdleAutomation-vX.Y.Z-Android.apk`, ouvrez-le, autorisez une fois *Installer des applis inconnues*. Les mises à jour s'installent par-dessus.
- **iPhone :** téléchargez `…-iOS-unsigned.ipa`, installez-le avec [Sideloadly](https://sideloadly.io/) et votre identifiant Apple gratuit. Apple laisse tourner ces apps 7 jours ; Sideloadly les renouvelle tant qu'il tourne sur le PC.

## Ce que vous pouvez faire

Vue d'ensemble avec progression et temps restant ; démarrer/arrêter Temps de jeu, Succès et Free Packages ; listes avec recherche ; lancer un seul jeu ; changer le nombre de jeux simultanés ; lire le journal ; recevoir des notifications (cible atteinte, paquets ajoutés, session terminée). Les succès ne démarrent qu'après confirmation sur le téléphone.

**Alarme hors ligne :** si un PC est injoignable pendant 30 minutes (15–240, réglable par PC), le téléphone vous prévient une fois, puis à nouveau quand il revient.

## Sécurité

- **Désactivée par défaut.**
- Chaque requête exige le code d'appairage ; 10 mauvais codes bloquent l'adresse une minute. *Nouveau code* déconnecte tous les téléphones.
- **Chiffrée (3.2.1) :** HTTPS avec un certificat créé par le PC. Le QR code contient son empreinte, l'application n'accepte donc que *votre* PC (épinglage) – personne sur le même Wi-Fi ne peut écouter. Depuis 3.2.6, le certificat est créé avec la bibliothèque éprouvée `cryptography`/OpenSSL.
- **Nouveau certificat :** jamais / à chaque démarrage (défaut) / tous les X jours ou semaines. Les téléphones appairés le reprennent tout seuls.
- Un navigateur avertit une fois par certificat (auto-signé) – c'est normal.

## En déplacement

Installez [Tailscale](https://tailscale.com/) sur le PC et le téléphone et utilisez l'adresse marquée *Tailscale* (100.x.x.x). N'ouvrez pas de port sur votre box.

Développeurs : l'API est décrite dans [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
