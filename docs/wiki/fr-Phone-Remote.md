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

## Reste appairé (3.6.5)

- Code d'appairage, mot de passe d'appairage, clé API Steam, clé IsThereAnyDeal et clé IA sont stockés **chiffrés** dans `config.json` (DPAPI de Windows : seul votre compte Windows sur ce PC peut les ouvrir). Les valeurs en clair des anciennes versions sont chiffrées au premier démarrage. Après un redémarrage de l'application ou du PC, le téléphone se reconnecte simplement.
- L'application garde ses appairages dans le stockage sécurisé du téléphone (Keystore / Keychain).
- **Nouvelle adresse IP ?** L'application demande son PC sur le réseau domestique (via un identifiant dérivé du mot de passe d'appairage) et reprend la nouvelle adresse toute seule. iPhone : les apps installées par sideloading ne peuvent peut-être pas envoyer cette recherche – saisissez la nouvelle adresse une fois.

## Codes à usage unique (3.6.5)

- L'application n'envoie plus le code fixe mais un **code à usage unique à 8 chiffres** (TOTP, RFC 6238, HMAC-SHA256) qui change toutes les 30 secondes et provient du mot de passe d'appairage. Un code intercepté ne vaut plus rien une demi-minute plus tard.
- Un nouvel appairage reçoit un **mot de passe aléatoire de 128 caractères**. *🔑 Mot de passe des codes à usage unique …* en crée un nouveau ou prend le vôtre (16 à 128 caractères visibles). Le changer déconnecte tous les téléphones – rescannez le code QR.
- Les horloges du téléphone et du PC peuvent un peu différer ; l'application corrige d'elle-même. La page du navigateur continue d'utiliser le code d'appairage.

## Réglages de l'application (3.6.5)

Roue dentée dans l'application : **Écran de démarrage** – automatique (directement au PC si un seul est affiché), toujours la vue d'ensemble, le dernier PC ouvert ou un PC fixe. **PC affichés** – masquez les PC que vous n'utilisez pas ; ils restent appairés.

## App iPhone avec Liquid Glass (3.8.5)

- Depuis la 3.8.5, l'app iPhone est native (SwiftUI). Sur **iOS 26** elle s'affiche en *Liquid Glass* d'Apple, sur iOS 17–18 en verre dépoli. Installez `…-iOS-unsigned.ipa` avec Sideloadly comme avant – vos PC appairés restent.
- **Réglages → Apparence** choisit le style (automatique, Liquid Glass, verre dépoli, cartes pleines), verre transparent ou normal, couleur d'accent, fond (aurore, dégradé, image de jeu, uni), sombre/clair et vibration. **Avancé** déplie arrondi, espacement, fusion, barre d'onglets et barre d'état (iOS 26), images, anneau ou barre, actualisation, taille du journal et *confirmer l'arrêt*. Les valeurs recommandées sont signalées.
- L'icône suit l'écran d'accueil : claire, sombre, teintée et, sur iOS 26, verre transparent ou teinté. Les iPhone sous iOS 17 peuvent utiliser la version Flutter classique (`…-iOS-Flutter-classic.ipa` dans le ZIP All-Files).

## Push vers le téléphone (4.3.1)

Arrive même quand l'application du téléphone est fermée ou que vous êtes en déplacement. L'application gratuite ntfy affiche les messages. Ils passent par son serveur, qui peut les lire et voit l'adresse Internet de ce PC.

1. Installez l'application gratuite ntfy sur le téléphone (App Store ou Google Play).
2. Touchez + et saisissez le nom du canal ci-dessous.
3. Envoyez un test.

- **Comment ça marche :** Apple n'autorise pas le push pour les applications installées avec Sideloadly, c'est donc l'application gratuite *ntfy* (iPhone et Android) qui reçoit les messages. Activez, saisissez une fois le canal privé dans ntfy, envoyez un test.
- **Alarme quand le PC ne répond plus :** si le PC se bloque ou perd le courant ou Internet, le téléphone sonne après 30 minutes (réglable). L'alarme attend sur le serveur, et le PC la repousse sans cesse tant qu'il est en vie.
- **Depuis le téléphone aussi :** les applications mobiles ont une nouvelle section qui active le push, affiche et copie le canal et envoie un test.
- **À vous de choisir :** désactivé par défaut, car les messages passent par le serveur ntfy. Ce qui est signalé, les heures calmes, le regroupement, l'importance, une limite par jour, votre propre serveur et d'autres points sont réglables, aussi en mode serveur sans fenêtre.
- ntfy.sh limite le nombre de messages par adresse Internet et par jour. Derrière un VPN, vous le partagez avec des inconnus. Un compte ntfy gratuit et son jeton vous donnent votre propre quota.

## Rapport du matin (4.3.9)

Un court message chaque matin : heures gagnées depuis le dernier rapport, nouveaux jeux gratuits, succès et erreurs. Ce qui passe par un serveur push externe ne contient que des chiffres, sauf si vous y autorisez les noms de jeux.

- **Chaque matin sur votre téléphone :** combien d'heures se sont ajoutées depuis le dernier rapport et pour quels jeux, les nouveaux jeux gratuits, les succès, les erreurs et ce qui tourne en ce moment. Le rapport arrive dans l'application mobile, et aussi par ntfy si les messages push sont activés.
- **Rien n'est compté deux fois :** le programme garde une image de votre bibliothèque et la compare le lendemain matin. Les arrêts, pauses et mises à jour entre-temps n'y changent rien.
- **Peu de choses quittent votre maison :** ce qui passe par le serveur ntfy ne contient que des chiffres. Les noms de jeux n'y vont que si vous l'activez vous-même.
- **C'est vous qui décidez :** heure et jours, contenu, nombre de noms, retard permis quand le PC était éteint, aucun message quand rien ne s'est passé. Un bouton affiche le rapport à tout moment.

## En déplacement

Installez [Tailscale](https://tailscale.com/) sur le PC et le téléphone et utilisez l'adresse marquée *Tailscale* (100.x.x.x). N'ouvrez pas de port sur votre box.

**Proton VPN & co. n'aident pas ici :** ils mènent le téléphone vers internet, pas vers vos propres appareils, et Android n'autorise qu'un VPN à la fois. Tailscale (gratuit pour un usage privé) relie vos appareils directement et de façon chiffrée.

Développeurs : l'API est décrite dans [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
