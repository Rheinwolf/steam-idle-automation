# Télécommande mobile 📱

Pilotez le programme du PC depuis votre téléphone – pas de cloud, pas de compte. Le téléphone parle directement à votre PC.

## Deux façons

| | Page navigateur | Application mobile |
|---|---|---|
| Installation | rien – ouvrir la page, *Ajouter à l'écran d'accueil* | `.apk` Android / `.ipa` iPhone de la version |
| Plusieurs PC | non | oui |
| Notifications en arrière-plan | limitées | oui |

## Activer (PC)

*Réglages → Télécommande mobile* (2.8.9)

**1. Activer**

Voyez et commandez ce programme depuis votre téléphone. Trois étapes et c'est prêt.

**2. Où voulez-vous utiliser votre téléphone ?**

- **Seulement à la maison:** Le téléphone et le PC sont sur le même Wi-Fi. Rien d'autre à configurer.
- **À la maison et en déplacement:** À la maison, tout continue de passer par votre Wi-Fi. En déplacement, votre propre boîte aux lettres Cloudflare gratuite s'y ajoute. Vous n'associez le téléphone qu'une fois, ensuite il change de chemin tout seul.

## Appairer (téléphone)

### Seulement à la maison

1. Le téléphone doit être sur le même Wi-Fi que ce PC.  
2. Ouvrez l'application, touchez « Ajouter un PC » et scannez ce QR code. Sans l'application : scannez-le avec l'appareil photo et ouvrez le lien dans le navigateur.  
3. Si Windows pose une question sur le pare-feu, cliquez sur « Autoriser l'accès ».  
À faire une seule fois par téléphone.  

### À la maison et en déplacement

1. Ouvrez l'application du téléphone. Peu importe où vous êtes, les données mobiles et un VPN ne gênent pas.  
2. Touchez « Ajouter un PC » et scannez ce QR code.  
Une seule fois par téléphone suffit. Ensuite il change de chemin tout seul : votre Wi-Fi à la maison, votre boîte aux lettres en déplacement.  
Ne montrez le code à personne d'autre, car il laisse entrer un téléphone.  

## Installer l'application

- **Android :** téléchargez `SteamIdleAutomation-vX.Y.Z-Android.apk`, ouvrez-le, autorisez une fois *Installer des applis inconnues*. Les mises à jour s'installent par-dessus.
- **iPhone :** téléchargez `…-iOS-unsigned.ipa`, installez-le avec [Sideloadly](https://sideloadly.io/) et votre identifiant Apple gratuit. Apple laisse tourner ces apps 7 jours ; Sideloadly les renouvelle tant qu'il tourne sur le PC.

## Ce que vous pouvez faire

Vue d'ensemble avec progression et temps restant ; démarrer/arrêter Temps de jeu, Succès et Free Packages ; listes avec recherche ; lancer un seul jeu ; changer le nombre de jeux simultanés ; lire le journal ; recevoir des notifications (cible atteinte, paquets ajoutés, session terminée). Les succès ne démarrent qu'après confirmation sur le téléphone.

**Alarme hors ligne :** si un PC est injoignable pendant 30 minutes (15–240, réglable par PC), le téléphone vous prévient une fois, puis à nouveau quand il revient.

## Sécurité

- **Désactivée par défaut.**
- Chaque requête exige le code d'appairage ; 10 mauvais codes bloquent l'adresse une minute. *Nouveau code* déconnecte tous les téléphones.
- **Chiffrée (0.7.7) :** HTTPS avec un certificat créé par le PC. Le QR code contient son empreinte, l'application n'accepte donc que *votre* PC (épinglage) – personne sur le même Wi-Fi ne peut écouter. Depuis 0.8.2, le certificat est créé avec la bibliothèque éprouvée `cryptography`/OpenSSL.
- **Nouveau certificat :** jamais / à chaque démarrage (défaut) / tous les X jours ou semaines. Les téléphones appairés le reprennent tout seuls.
- Un navigateur avertit une fois par certificat (auto-signé) – c'est normal.

## Reste appairé (1.2.2)

- Code d'appairage, mot de passe d'appairage, clé API Steam, clé IsThereAnyDeal et clé IA sont stockés **chiffrés** dans `config.json` (DPAPI de Windows : seul votre compte Windows sur ce PC peut les ouvrir). Les valeurs en clair des anciennes versions sont chiffrées au premier démarrage. Après un redémarrage de l'application ou du PC, le téléphone se reconnecte simplement.
- L'application garde ses appairages dans le stockage sécurisé du téléphone (Keystore / Keychain).
- **Nouvelle adresse IP ?** L'application demande son PC sur le réseau domestique (via un identifiant dérivé du mot de passe d'appairage) et reprend la nouvelle adresse toute seule. iPhone : les apps installées par sideloading ne peuvent peut-être pas envoyer cette recherche – saisissez la nouvelle adresse une fois.

## Codes à usage unique (1.2.2)

- L'application n'envoie plus le code fixe mais un **code à usage unique à 8 chiffres** (TOTP, RFC 6238, HMAC-SHA256) qui change toutes les 30 secondes et provient du mot de passe d'appairage. Un code intercepté ne vaut plus rien une demi-minute plus tard.
- Un nouvel appairage reçoit un **mot de passe aléatoire de 128 caractères**. *🔑 Mot de passe des codes à usage unique …* en crée un nouveau ou prend le vôtre (16 à 128 caractères visibles). Le changer déconnecte tous les téléphones – rescannez le code QR.
- Les horloges du téléphone et du PC peuvent un peu différer ; l'application corrige d'elle-même. La page du navigateur continue d'utiliser le code d'appairage.

## Réglages de l'application (1.2.2)

Roue dentée dans l'application : **Écran de démarrage** – automatique (directement au PC si un seul est affiché), toujours la vue d'ensemble, le dernier PC ouvert ou un PC fixe. **PC affichés** – masquez les PC que vous n'utilisez pas ; ils restent appairés.

## Application mobile : directement au PC principal (2.2.4)

- **La liste des PC peut être désactivée :** Si désactivé, l'application s'ouvre toujours sur votre PC principal et la flèche en haut à gauche disparaît. Vos autres PC et l'ajout d'un PC se trouvent alors dans l'onglet des réglages. L'option se trouve tout en haut des réglages de l'application, à l'écran de démarrage, où l'on choisit aussi le PC principal.
- **Le chemin est affiché :** Sous le nom du PC, vous voyez maintenant comment le téléphone est connecté : réseau domestique, Tailscale ou Cloudflare.

## Application mobile : ping et nouveautés (2.2.6)

- **Bouton Ping :** Dans la vue d'ensemble, sous les cartes. Appuyez, attendez, et les millisecondes du trajet complet entre le téléphone et le PC, aller et retour, s'affichent avec le chemin emprunté. Un appui sur la carte montre les dernières mesures, ce qui est mesuré et les options.
- **Nouveautés dans l'application :** Touchez la version de l'application dans les réglages : toutes les versions, la plus récente d'abord, dans votre langue, avec recherche et repères pour la version du téléphone et celle du PC. Une copie reste sur le téléphone, lisible aussi sans Internet.

## Application mobile : historique des pings (2.3.3)

- **Chaque ping est conservé :** Le PC note chaque mesure dans sa base de cache et le téléphone charge l'historique de là, pour un jour, une semaine ou tout. Un nouveau téléphone ou une app réinstallée montre aussitôt les anciennes mesures. Sur le PC, vous pouvez le désactiver ou choisir la durée de conservation.
- **Deux sens :** Du téléphone vers le PC, c'est le téléphone qui chronomètre ; du PC vers le téléphone, c'est le PC. Les deux sont des allers-retours, car un aller simple demanderait deux horloges d'accord à la milliseconde près.

## Application mobile : le journal en mini-terminal (2.4.8)

- **Un chargement digne d'un film de hackers :** Ouvrez *Journal* et le vrai journal du PC défile ligne par ligne. Chaque ligne d'état est mesurée : le chemin vers le PC, le chiffrement, la rapidité de la réponse du PC et le nombre de lignes déjà arrivées, en chiffres et en pourcentage.
- **Toujours en direct :** Les nouvelles lignes apparaissent d'elles-mêmes en bas. Remontez pour lire tranquillement, un appui vous ramène à la dernière ligne. Tout le journal peut être copié. Après un redémarrage du programme, le PC montre aussi les dernières lignes d'avant.
- **Plus de « vide » à tort :** La page disait « Le journal est vide » même pendant le chargement ou quand le PC ne répondait pas. Elle dit maintenant ce qui se passe et pourquoi. Sur l'iPhone, l'arrière-plan remplit de nouveau toute la largeur.
- **Tout est réglable :** Vitesse (ou aucun spectacle), une fois par visite ou à chaque fois, vert, ambre, blanc ou la couleur de l'app, nombre de lignes, taille du texte et retour à la ligne.

### Le journal sur le téléphone est en direct et aussi long que vous voulez (2.7.4)

- **En temps réel :** une nouvelle ligne apparaît sur le téléphone au moment où le PC l'écrit, aussi en déplacement via votre boîte aux lettres Cloudflare. Jusqu'ici, des paquets entiers de lignes arrivaient toutes les quelques secondes.
- **Autant de lignes que vous voulez :** choisissez 100, 200, 500, 1000, 2000, 5000 ou tout le fichier journal, en haut de la page du journal. Tout défile, et même un fichier énorme est vite à l'écran.
- **Le fichier journal entier :** le téléphone montre maintenant ce que le PC écrit dans son fichier journal, pas seulement les lignes de la fenêtre du programme. Vous pouvez revenir en arrière et choisir en direct, toutes les 3, 5 ou 15 secondes, ou seulement à la main.
- **Ce qu'il faut :** le PC et l'application à partir de cette version. Avec un PC plus ancien, la page cherche de nouvelles lignes toutes les 3 secondes.

### Le journal ne s'interrompt plus pendant le chargement (2.8.3)

- **Tout arrive vraiment :** avec « Tout », le journal pouvait s'arrêter après quelques milliers de lignes, car une seule réponse perdue mettait fin au chargement. En données mobiles, par un VPN ou votre boîte aux lettres Cloudflare, cela arrive facilement. L'application redemande maintenant d'elle-même et continue exactement à la même ligne, sans trou ni doublon.
- **Il s'adapte à la connexion :** les morceaux grandissent quand elle est rapide et rétrécissent quand elle est mauvaise. Si la connexion reste absente plus longtemps, tout ce qui est chargé reste, et la suite arrive d'elle-même dès son retour, ou avec « Continuer le chargement ». Seule l'application du téléphone doit être à jour.

## Dites à votre PC quoi faire : commandes vocales dans l'app mobile (3.1.1)

- **Dire ou taper :** un bouton micro dans l'aperçu ouvre la page. « Lance Portal 2 », « Arrête tout » et « 12 jeux en même temps » fonctionnent, et le PC trouve le jeu même si le nom n'a été compris qu'à moitié.
- **Montrer d'abord, exécuter ensuite :** vous voyez ce qui a été entendu et ce que le PC ferait, et seul votre appui l'exécute. Au choix, la commande part après 3 secondes ou ne demande qu'en cas de doute. Débloquer des succès exige toujours un appui à part.
- **Aucun nouveau service, aucun coût :** la reconnaissance vocale du téléphone écoute, votre PC comprend la phrase, en 41 langues. L'app Android n'a pas accès au micro ; l'iPhone demande une fois.
- **iPhone : aussi avec Siri et Raccourcis :** « Commande pour GAMING-PC » demande la phrase, répète ce qui a été compris, puis l'exécute.

## Application Android : entièrement refaite dans le style Pixel (2.5.0)

- **Les briques de Google :** L'application Android utilise maintenant le design le plus récent de Google, Material 3 Expressive : les couleurs de votre fond d'écran, de grands chiffres, des vagues de progression animées et de vraies images de jeux. Elle ressemble aux applications d'un Pixel et bouge comme elles.
- **Tout est de nouveau là :** Chaque page, message et réglage a suivi, avec en plus le total des heures en direct à deux décimales et une tuile pour les réglages rapides. Le téléchargement passe de 58 Mo à moins de 4 Mo.
- **À associer une nouvelle fois :** Installez-la par-dessus l'ancienne et scannez à nouveau le code QR de votre PC. L'application vous le rappelle. Rien ne change sur le PC. Android 17 demande aussi si l'application peut parler aux appareils de votre réseau domestique.
- **Deux vraies applications :** Les deux applications sont maintenant écrites dans le langage de leur téléphone, le code Flutter commun a disparu. Le fichier iPhone supplémentaire pour iOS avant 17 s'arrête donc avec la v2.4.9.

## Le bilan de l’année est maintenant aussi sur le téléphone (2.7.7)

- **Le dossier personnel de votre PC, à feuilleter du doigt :** couverture, pointage, horaires, missions, mérites et certificat de travail, avec les mêmes chiffres que dans l'application de bureau. Le tampon tombe ici aussi, et vous le sentez.
- **Avec Steam Replay :** les chiffres de Steam figurent à côté de ceux de votre PC. C'est le PC qui interroge Steam, votre connexion reste donc sur le PC.
- **Où le trouver :** toute l'année sur la page « Bibliothèque », et autour du Nouvel An dès la première page de l'application mobile. Vous pouvez aussi revoir les années précédentes.
- **Vos choix sur le PC s'appliquent ici :** noms masqués, certificat sobre et page Steam Replay sont repris. Le PC et l'application mobile ont besoin de cette version ou d'une plus récente.

## Panneau d'information après une panne d'internet (2.5.1)

- **Panneau sur le téléphone :** À la prochaine ouverture de l'application mobile, un panneau s'affiche une fois : combien de temps le PC était absent, ce qui a continué et ce qui est arrivé. Un message indique quand le PC est revenu et comment la comparaison s'est terminée.

### Cocher les pannes d'internet, les revoir plus tard et voir toutes les adresses IP (2.8.5)

- **Coché, donc parti :** le message sur une panne a un bouton « Marquer comme lu ». Il disparaît alors de l'aperçu, sur le PC et sur chaque téléphone. Avant, il restait une journée entière.
- **Historique des pannes :** le PC note quand internet a manqué, combien de temps, et si tout est arrivé chez Steam ensuite. PC et téléphone l'affichent sous « Internet et adresses IP », avec le nombre, la durée totale et la plus longue. La durée de conservation, les coupures brèves et l'enregistrement lui-même se règlent (*Paramètres → Cache*).
- **Quel appareil a quelle IP :** la même page donne les adresses du PC et de vos téléphones : réseau domestique, réseau mobile, VPN et l'adresse vue par internet avec son pays. Un appui la copie. L'adresse sur internet vient de Cloudflare ; cela peut être désactivé.
- **Cloudflare reste Cloudflare :** l'app du téléphone affichait parfois « réseau domestique » alors qu'elle passait par Cloudflare. Elle prenait « pas encore connu » pour « à la maison ». Elle montre maintenant la voie réellement prise par la dernière réponse, et rien tant qu'il n'y en a pas.

### Fil d'alerte : combien il manque, pourquoi, et comment réparer (2.8.6)

- **Fini le « quelque chose ne va pas » :** le fil d'alerte nomme chaque jeu concerné, avec les heures dans l'application, les heures chez Steam, l'écart entre les deux et le moment depuis lequel Steam ne compte plus. En dessous figure la cause probable, par exemple une coupure d'internet avec ses horaires, sur le PC et sur le téléphone.
- **Réparer d'un seul geste :** « Relancer le jeu » ferme le jeu, le relance et rattrape le temps manquant. Avec « Réparer automatiquement », l'application le fait seule, au plus deux fois par jeu ; ensuite, elle dit ce qui peut encore aider. Les deux peuvent être désactivés, et la page montre ce qui a été réparé et si Steam compte à nouveau.
- **Alerte plus tôt :** une mise à jour de l'application ne relance plus l'attente depuis le début. Pour un jeu déjà terminé, 30 minutes manquantes suffisent pour une alerte au lieu de trois heures. Les deux limites se trouvent dans les réglages.

## L'app Android se met à jour elle-même (2.5.2)

- **Mises à jour automatiques (Android) :** L'app cherche une nouvelle version sur GitHub, la télécharge et l'installe. Autorise-la une fois à installer des apps ; à partir d'Android 12, elle ne demande plus rien ensuite. Sur les téléphones plus anciens, Android demande à chaque fois. Le bouton pour le faire tout de suite se trouve en haut des nouveautés.
- **Comme tu veux :** Installer toute seule, télécharger et demander, seulement prévenir ou désactivé. Sous « Avancé » : la fréquence, seulement en Wi-Fi, quand installer, seulement pendant la charge.
- **Vérifié avant l'installation :** L'app compare la somme de contrôle du fichier avec celle de GitHub et sa signature avec la sienne. Un fichier qui ne correspond pas est supprimé.
- **iPhone :** Apple ne permet pas à une app installée depuis un ordinateur de se remplacer elle-même. L'app signale une nouvelle version et mène au fichier.

## App Android : retour à une ancienne version, et un nouveau nom (2.7.5)

- **Retour à une ancienne version :** ouvrez une ancienne version dans le journal des modifications de l'app Android et touchez le bouton de retour. Un avertissement dit ce qui peut mal tourner et ce que vous perdez. « Continuer » reste bloqué 10 secondes. L'app vérifie le fichier de GitHub avant de l'utiliser.
- **À partir de la v2.7.5, tout reste :** ces versions se remplacent dans les deux sens, avec vos PC associés, réglages et messages. L'app note d'abord vos réglages et rétablit au retour ce que l'ancienne version a perdu.
- **Avant la v2.7.5 :** Android ne le permet qu'après désinstallation, ce qui efface les PC associés, réglages et messages du téléphone. L'app place le fichier vérifié dans « Téléchargements » et montre les trois étapes restantes. Rien ne change sur le PC.
- **Mises à jour automatiques ensuite :** par défaut, l'app signale seulement les nouvelles versions et ne remonte pas d'elle-même. Vous le choisissez dans les réglages avancés des mises à jour de l'app.
- **Nouveau nom :** l'app mobile s'appelle désormais *SIA: Remote Control* sur Android et iPhone, en bref *SIA Remote* sous l'icône. SIA signifie Steam Idle Automation. Vos PC associés restent. Le retour n'existe pas sur l'iPhone, car Apple ne le permet pas.

## Android : un widget pour l'écran d'accueil (3.1.0)

- **Votre PC sur l'écran d'accueil :** le widget montre la progression, le temps restant et les jeux en cours avec leur jaquette, qui se remplit de couleur à l'approche de l'objectif. Il s'adapte à sa taille, de la bande étroite à la liste entière. Un appui ouvre la page correspondante ou le jeu, un bouton redemande les chiffres, un autre démarre ou arrête. Le widget peut seulement arrêter les succès, car l'app demande confirmation avant d'en débloquer.
- **Chaque widget a ses propres réglages :** quel PC, temps de jeu, succès, packs gratuits ou tout en un coup d'œil, clair ou sombre, transparence, taille du texte, nombre et ordre des jeux et bien plus. Ajoutez-le dans les réglages de l'app ou en maintenant le doigt sur un endroit libre de l'écran d'accueil ; à partir d'Android 12, maintenez le widget pour le modifier.
- **Ménage la batterie, même en déplacement :** il demande toutes les 30 minutes (réglable, ou seulement à l'appui), fait une pause quand la batterie est faible et passe aussi par votre boîte aux lettres Cloudflare. Tant que l'app ou « Prévenir aussitôt » est active, il écoute simplement. Si le PC est injoignable, les derniers chiffres restent avec leur heure. Dans la démo, il ne montre que le PC inventé.
- **Android : « Afficher les images des jeux » peut être désactivé :** ni l'app ni le widget ne chargent alors d'images de Steam. La politique de confidentialité promettait déjà ce réglage, mais seule l'app iPhone l'avait.

## iPhone : le widget rattrape Android (3.1.3)

- **Grand format, temps restant et boutons :** le widget existe maintenant aussi en grand, et en très grand sur iPad, avec la liste des jeux en cours dont la jaquette se remplit de couleur. Il montre le temps restant. Un bouton interroge à nouveau, un autre démarre ou arrête, sans ouvrir l'app. Les succès peuvent seulement y être arrêtés, car l'app demande confirmation avant d'en débloquer.
- **Chaque widget a ses réglages :** maintenez-le et choisissez « Modifier le widget ». Quel PC, quel domaine ou tout d'un coup d'œil, clair ou sombre, couleur, taille du texte, nombre et ordre des jeux, fréquence des demandes et bien plus.
- **Il interroge lui-même le PC :** toutes les 30 minutes ou selon votre choix, aussi par votre boîte aux lettres Cloudflare. En mode économie d'énergie, il fait une pause. Si le PC est injoignable, les derniers chiffres restent avec leur heure.
- **Un widget vide dit pourquoi :** un toucher mène à une nouvelle page de l'app avec la raison, un mode d'emploi et un aperçu. Le fichier iPhone indique désormais l'espace commun à l'app et aux widgets, pour qu'AltStore et SideStore puissent le créer. Avec Sideloadly et un identifiant Apple gratuit, le widget restera probablement vide.

## Réglages du téléphone réorganisés, identiques partout dès le départ (3.1.5)

- **Tous les réglages du PC au même endroit :** tout en bas de la page du PC dans l'app se trouve maintenant l'entrée « Tous les réglages du PC ». Elle contient aussi la page de design du PC, et de nombreux boutons fonctionnent de là, par exemple une nouvelle vérification ou un message d'essai. Ce qui n'est possible que sur le PC, comme saisir des clés, se connecter et supprimer, y est nommé au lieu de simplement manquer.
- **Les mêmes réglages partout, activé dès le départ :** juste au-dessus, vous choisissez si et quoi partager. Votre PC et ses téléphones se mettent maintenant d'accord tout seuls. Le téléphone le dit une fois, et un appui annule tout et ramène ses propres réglages. Qui a déjà dit non reste tranquille.
- **Nouvel interrupteur sur le PC :** « Synchroniser aussi les téléphones » dans les réglages de la télécommande, activé dès le départ. Les téléphones qui ne peuvent pas modifier les réglages restent à part.
- **Toujours jamais partagés :** le design, les couleurs et tout ce qui est secret. Ce qui pourrait bloquer l'accès d'un téléphone se change toujours uniquement sur le PC.

## Les apps Android et iPhone au même niveau (3.1.4)

- **Android, sans ouvrir l'app :** la progression en direct peut se limiter au temps de jeu, aux succès ou aux packs gratuits, arrête tout avec un bouton et affiche un compte à rebours jusqu'au prochain jeu terminé. Un appui long sur l'icône propose l'état, le temps de jeu, les packs gratuits et l'arrêt.
- **Android, dans l'app :** démarrez et arrêtez un jeu depuis la liste, partagez sa page de la boutique, filtrez ses succès et voyez quand vous les avez débloqués. Nouveaux réglages : fréquence d'actualisation, question avant l'arrêt, vibration et aperçu masqué dans le sélecteur d'apps (à partir d'Android 13).
- **iPhone :** les listes se chargent toutes seules quand vous arrivez à la fin. Si iOS bloque l'appareil photo ou les notifications, l'app le dit maintenant et mène au bon réglage au lieu de montrer une image noire ou rien.
- **Au même pas :** ces réglages passent maintenant entre Android et iPhone, y compris les heures prises en compte par le classement. Les couleurs et le design restent propres à chaque appareil. Ce qu'un seul système permet y reste, par exemple la mise à jour automatique sur Android.

## Un bouton Enregistrer au lieu de tout changer aussitôt (3.1.6)

- **Bouton Enregistrer :** les réglages qui reconstruisent la liste en cours (minutes par jeu, objectif, ordre, exclusions et autres) attendent maintenant que vous appuyiez sur « Enregistrer ». L'enregistrement arrête tous les jeux en cours et recommence avec les nouveaux réglages. Le temps déjà passé compte.
- **Android et iPhone :** les mêmes réglages y ont le même bouton. Plusieurs modifications partent ensemble vers le PC.

## Comparer les succès (3.2.6)

- **Aussi sur Android et iPhone :** « Comparer les succès » sur la page de statistiques de l'application et sur la page de chaque jeu : le classement, un ami et chaque succès d'un jeu avec sa date. Vous décidez sur le PC quels téléphones peuvent le voir (`remote_friend_achievements`) : comme pour les heures, tous, ceux avec « Contrôle », seulement les téléphones administrateurs ou aucun. Le trajet est chiffré et le téléphone n'en enregistre rien.

## Toute l'app mobile en temps réel (3.7.1)

- **Ce qui se passe sur le PC s'affiche aussitôt sur le téléphone :** chaque page qui montre quelque chose de votre PC suit toute seule, jusqu'à une fois par seconde. Cela vaut pour l'aperçu, les listes, les statistiques, les téléchargements et toutes les autres. Jusqu'ici, chaque page redemandait toutes les quelques secondes.
- **Seuls les changements voyagent :** le PC attend que quelque chose soit différent, puis n'envoie que cette partie. Tant qu'il ne se passe rien, presque rien n'est envoyé.
- **Gratuit en déplacement aussi :** par votre boîte aux lettres Cloudflare, l'app garde maintenant une ligne ouverte tant que vous la regardez. Cloudflare y compte vingt messages comme une seule requête. Le PC compte aussi de son côté : après de longues heures dans une même journée, il envoie moins souvent, toutes les 5 puis toutes les 30 secondes, pour que la limite gratuite suffise.
- **Configurez la boîte aux lettres une fois de plus :** la ligne ouverte a besoin de sa nouvelle version. Le PC vous prévient, il suffit de quelques clics, et aucun téléphone n'est à associer de nouveau. D'ici là, en déplacement, l'app redemande toutes les quelques secondes comme avant.
- **Android et iPhone :** les deux apps savent le faire. Dans les réglages de l'app, « Mises à jour en temps réel » propose « Toujours », « Seulement par la voie directe » et « Désactivé ». Ce n'est pas encore essayé sur un vrai iPhone.

## Une soirée jeux avec vos amis Steam (3.6.7)

- **Sur Android et iPhone :** les mêmes groupes, filtres et tirage au sort, aussi dans la démo. Vous décidez sur le PC quels téléphones peuvent le voir (`remote_night`) : comme pour les heures, tous, ceux avec « Contrôle », seulement les téléphones administrateurs ou aucun. Les noms voyagent chiffrés et le téléphone n'en enregistre rien.
- Les noms de tes amis et leurs jeux vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Steam montre de toute façon les deux à tout le monde, et le téléphone n'en enregistre rien.

## Comparer aussi son temps de jeu avec ses amis sur le téléphone (3.2.1)

- **Android et iPhone :** la comparaison avec vos amis Steam s'ouvre maintenant depuis la page des statistiques de l'app : votre place, qui est juste au-dessus et juste en dessous, tout le monde dans l'ordre, et chaque jeu à côté de l'ami qui y a le plus joué. Toutes les heures ou les deux dernières semaines, avec une recherche.
- **Un ami :** touchez un nom pour voir côte à côte chaque jeu que vous avez tous les deux, tous ou seulement ceux où l'un de vous est devant. « Relire » interroge de nouveau Steam, par le PC.
- **Les noms restent entre vos mains :** ils ne vont qu'aux téléphones associés et uniquement par la ligne chiffrée, et le téléphone n'en enregistre rien. Le PC décide quels téléphones peuvent les voir : tous, ceux qui peuvent commander, seulement les téléphones admin ou aucun (`remote_friends`).

## Les deux durées sur le téléphone : pour les jeux actuels et avec tous les paquets gratuits (3.7.2)

- **La mi-temps, honnêtement :** tant que Free Packages tourne, la page Temps de jeu du téléphone affiche deux durées, chacune avec son pourcentage, sur Android comme sur iPhone : jusqu’à ce que les jeux actuels soient terminés, et jusqu’à ce que tout ce que Free Packages apporte encore le soit aussi. En dessous figurent le nombre de paquets encore à venir et la fin prévue de l’ensemble. La page du navigateur l’affiche aussi.
- **Une seule estimation pour tous :** l’application de bureau, les téléphones et la page du navigateur calculent désormais avec les mêmes chiffres. Jusqu’ici, les téléphones ignoraient que Free Packages ajoute sans cesse des jeux et que les succès prennent des places au temps de jeu.

## La connexion à Steam avec le téléphone fonctionne à nouveau, avec un avertissement avant la fin (3.7.3)

- **Steam veut le voir de ses propres yeux :** l’application Steam n’accepte plus un lien de connexion ouvert par une autre application, elle exige un scan. Le PC affiche donc maintenant le code QR en grand au premier plan, et l’application du téléphone mène au scanner de Steam, sur Android comme sur iPhone. Si l’application Steam est sur un deuxième appareil, le téléphone peut afficher le code lui-même.
- **Prévenu avant la panne de lumière :** si la connexion ne peut plus se renouveler seule, par exemple après un nouveau Windows, le PC et le téléphone le disent tant qu’elle est encore valable, avec les heures restantes. Jusqu’ici, elle s’arrêtait simplement un jour plus tard. Les deux se désactivent.

## Le temps de jeu se compose de blocs, sur sa propre page (3.1.7)

- **Des blocs au lieu d'une longue liste de réglages :** ce qui tourne, combien de temps et dans quel ordre se règle maintenant sur la page Temps de jeu elle-même. Un plan se compose de blocs qui passent l'un après l'autre, par exemple : d'abord les jeux payants jusqu'à 36 à 384 heures, puis tous les jeux gratuits jusqu'à 10 heures. Vous pouvez garder plusieurs plans et passer de l'un à l'autre.
- **Android et iPhone :** les mêmes blocs s'ouvrent depuis la page Temps de jeu de l'application.

## Veille des cartes (3.3.1)

- **Aussi sur Android et iPhone :** la page des cartes indique quand le PC a regardé, quand il regardera de nouveau et ce qu'il attend. Tous les réglages y sont aussi.

## Surveiller et sauvegarder tes mods du Workshop (3.5.9)

- **Sur Android et iPhone :** la même liste avec recherche et filtres, aussi dans la démo. Tu peux y lancer un nouveau contrôle ou une copie ; les fichiers restent toujours sur le PC et aucun dossier n'est envoyé.
- Les téléphones voient les mods avec leur état et leur taille, jamais un dossier de ce PC. Les copies restent toujours sur le PC. Les jeux masqués restent masqués.

## Des programmes qui démarrent et se ferment avec tes jeux (3.5.8)

- **Sur Android et iPhone :** tu vois quels programmes sont ouverts et ce qui s'est passé en dernier, aussi dans la démo, et tu peux activer ou désactiver chacun. Un téléphone ne peut ni ajouter ni lancer un programme et ne voit jamais de fichier ni de dossier.
- Le téléphone voit le nom des programmes, s'ils sont ouverts et les derniers événements, jamais un fichier ni un dossier. Un téléphone autorisé à commander peut activer ou désactiver un programme, pas en ajouter ni en lancer.

## Tes jeux d'autres boutiques, comparés à Steam (3.5.6)

- **Sur Android et iPhone :** la même liste avec recherche et filtres, aussi dans la démo. Aucun dossier n'est envoyé, les jeux masqués n'y sont pas, et tu décides quels téléphones la voient.
- Le téléphone reçoit les noms, les boutiques, si un jeu est installé, tes heures et la correspondance avec Steam. Jamais un dossier. Les jeux masqués restent en dehors.

## Tes propres notes, évaluations et états pour chaque jeu (3.5.5)

- **Sur Android et iPhone :** lire, écrire, évaluer et épingler depuis le canapé, aussi dans la démo. Si la note a été modifiée entre-temps sur le PC, rien n'est écrasé et tu en es informé. Le téléphone ne garde aucune copie, et tu choisis quels téléphones voient les notes.
- Le téléphone reçoit tout ce que tu as écrit, tes évaluations, les états et tes heures, toujours chiffrés. Il n'en garde rien. Les téléphones autorisés à commander peuvent aussi écrire. Les jeux masqués restent en dehors.

## Voir les sauvegardes de ton Steam Cloud et les copier sur ton PC (3.5.3)

- **Sur Android et iPhone :** la même liste avec recherche et filtre, aussi dans la démo, et un bouton pour que le PC copie un jeu ou tous. Les copies arrivent toujours sur le PC, et le téléphone ne voit aucun nom de fichier.
- Les téléphones voient les jeux avec le nombre et la taille des fichiers, jamais leurs noms ni leur contenu. Les copies vont toujours sur le PC. Les jeux masqués restent exclus.

## Combien de personnes jouent à tes jeux en ce moment (3.5.2)

- **Sur Android et iPhone :** la même liste avec recherche et filtre, aussi dans la démo. Les jeux masqués n'y figurent pas.
- Le téléphone reçoit les noms de tes jeux, le nombre de joueurs et tes heures. Les jeux masqués restent en dehors.

## Voir, modifier et récupérer les options de lancement de tous vos jeux (3.5.0)

- **Sur Android et iPhone, en lecture seule :** une option de lancement peut démarrer n'importe quel programme, donc aucun téléphone ne peut en modifier. Le PC noircit les mots de passe et les clés avant l'envoi.
- En lecture seule : une option de lancement peut démarrer n'importe quel programme, on ne les modifie donc que sur le PC. Les mots de passe et clés sont noircis, les jeux masqués restent exclus.

## Voir quels DLC manquent à tes jeux et combien ils coûtent (3.4.9)

- **Aussi sur Android et iPhone :** la page « DLC de tes jeux » de la bibliothèque montre les mêmes listes. Le téléphone n'en enregistre rien.
- Le téléphone reçoit les noms et les prix des DLC manquants, et combien de DLC tu as par jeu. Les jeux masqués restent exclus.

## Voir lesquels de vos jeux ne sont plus en vente (3.4.7)

- **Aussi sur Android et iPhone :** la page « Plus en vente » dans la bibliothèque montre la même liste. Le téléphone n'en garde rien.
- Le téléphone reçoit les noms de ces jeux, la date de leur disparition et tes heures de jeu, sur demande aussi ceux de ta liste de souhaits. Les jeux masqués restent exclus.

## Les téléchargements de Steam en un coup d'œil (3.4.6)

- **Aussi sur Android et iPhone :** la page « Téléchargements Steam » dans la bibliothèque montre la même chose. Un téléphone autorisé à piloter peut faire céder la place à l'idle ou le faire reprendre. Le téléphone n'en garde rien.
- Le téléphone reçoit le nom et la taille de ce que Steam télécharge et a téléchargé, la vitesse, et si l'idle cède la place. Aucun dossier. Un téléphone autorisé à commander peut faire céder la place à l'idle ou le relancer.

## Venir à bout de la pile de la honte (3.4.4)

- **Aussi sur Android et iPhone :** la page « Pile de la honte » dans la bibliothèque montre les mêmes listes. Un téléphone autorisé à piloter peut aussi fixer l'état d'un jeu. Le téléphone n'en garde rien.
- Le téléphone reçoit les noms de tes jeux avec leur état, tes propres heures, la durée de jeu et la dernière fois que tu as vraiment joué. Il peut aussi définir l'état d'un jeu.

## Une vitrine avec vos succès les plus rares (3.4.3)

- **Aussi sur Android et iPhone :** la page « Vitrine à trophées » de la bibliothèque montre les mêmes listes et l'option. Le téléphone n'en garde rien.
- Le téléphone reçoit les noms de tes succès les plus rares avec leur jeu, les points et les totaux. Les jeux masqués restent exclus.

## Un journal de ce à quoi tu as vraiment joué (3.4.1)

- **Aussi sur Android et iPhone :** la page « Journal de jeu » de la bibliothèque montre les mêmes listes. Le téléphone n'en garde rien et ne peut rien supprimer.
- Le téléphone reçoit quand et combien de temps tu as joué à quel jeu, et les heures réelles de ta bibliothèque. Rien ne peut être modifié ou supprimé depuis le téléphone.

## Quels jeux peuvent partir quand un disque est plein (3.4.0)

- **Aussi sur Android et iPhone :** la page « Faire de la place » de la bibliothèque montre chaque disque et la même liste. Les téléphones autorisés à commander le PC peuvent protéger un jeu. Rien ne peut être désinstallé depuis le téléphone.
- Le téléphone reçoit le nom court de chaque disque, l'espace libre et, par jeu, le nom, la taille, les heures jouées, la dernière partie et l'âge de la copie des sauvegardes. Aucun dossier. Rien ne peut être désinstallé depuis le téléphone.

## Les captures d'écran se copient toutes seules dans ton dossier (3.3.8)

- **Aussi sur Android et iPhone :** la page « Captures d'écran » de la bibliothèque montre combien d'images a chaque jeu et combien sont copiées. Les téléphones autorisés à commander le PC peuvent faire copier les nouvelles. Les miniatures sur le téléphone restent désactivées tant que tu ne les autorises pas sur le PC, car une capture peut montrer des discussions ou des noms.
- Seuls les noms des jeux, les nombres, les dates et les tailles vont à ces téléphones. Un téléphone qui peut commander peut aussi faire copier les nouvelles images.
- Désactivé tant que tu ne l'actives pas, car une capture peut montrer des discussions ou des noms. Seule la petite miniature de Steam est envoyée, large d'environ 200 pixels, par la liaison chiffrée et seulement quand tu ouvres un jeu dans l'app. Le téléphone ne l'enregistre pas.

## Le contrôle Steam remarque quand Steam change quelque chose (3.3.7)

- **Aussi sur Android et iPhone :** la page « Contrôle de Steam » dans la bibliothèque montre chaque ligne, avec d'abord ce qui mérite un coup d'œil. Les téléphones autorisés à piloter le PC peuvent lancer un contrôle. Sur le PC, vous choisissez quels téléphones la voient.
- La page montre seulement quelles réponses sont conformes, jamais leur contenu.

## Votre niveau Steam et le chemin le moins cher pour monter (3.3.5)

- **Aussi sur Android et iPhone :** la page « Niveau Steam » dans la bibliothèque montre le niveau, l'objectif et la liste. Les téléphones autorisés à piloter le PC peuvent lui faire réinterroger Steam et chercher des séries moins chères. Sur le PC, vous choisissez quels téléphones la voient.
- Votre niveau, vos XP et les badges du chemin le moins cher vont à ces téléphones. Un téléphone qui peut commander peut aussi faire réinterroger Steam par le PC.

## Les sauvegardes de jeu se copient toutes seules (3.3.4)

- **Aussi sur Android et iPhone :** la page « Sauvegardes » dans la bibliothèque montre quels jeux ont des copies, de quand elles datent et leur taille. Les téléphones autorisés à piloter le PC peuvent y lancer une copie. Aucun fichier ne va sur le téléphone, et la restauration se fait seulement sur le PC.
- Seuls les noms des jeux, la date et la taille des copies vont à ces téléphones, jamais un fichier. Un téléphone qui peut commander peut aussi lancer une copie.

## Prix souhaités pour votre liste de souhaits (3.3.3)

- **Aussi sur Android et iPhone :** la page « Liste de souhaits et alerte bonnes affaires » dans la bibliothèque montre les prix, les prix les plus bas et la fin des offres, avec recherche et filtres. Les téléphones autorisés à piloter le PC peuvent y fixer des prix souhaités. Vous choisissez sur le PC quels téléphones voient la liste, et le téléphone ne garde rien.
- La liste, ses prix et vos souhaits vont alors de ce PC à ces téléphones, uniquement par la liaison chiffrée. Pour changer un souhait, le téléphone doit pouvoir commander.

## Acheter les cartes manquantes (3.2.7)

- **Aussi sur Android et iPhone :** « Acheter les cartes manquantes » dans les statistiques et sur la page des cartes. Le PC calcule, le téléphone ouvre la page de Steam dans son navigateur, où vous devez être connecté.
- Chez Steam, vérifiez les prix puis appuyez sur le bouton. Steam place des ordres d'achat et il faut assez d'argent dans votre porte-monnaie Steam. Les cartes achetées ne peuvent être ni vendues ni échangées pendant une semaine. Les ordres d'achat encore ouverts ne sont pas comptés ici.
- **Toutes, pas seulement les dix premières :** le PC lit désormais peu à peu les prix de toutes les séries qui conviennent, que le téléphone soit ouvert ou non. Il interroge Steam assez lentement, donc une longue liste prend quelques heures. Après un redémarrage, il reprend là où il s’était arrêté. (3.9.8)
- **Un ancien prix reste visible, avec sa date :** avant, il disparaissait au bout de six heures et redevenait « prix inconnu ». Le panier n’est toujours jamais rempli avec d’anciens prix : le PC redemande d’abord à Steam. (3.9.8)
- **Vous voyez où il en est :** le PC et le téléphone affichent par exemple « 120 sur 507 » et disent pourquoi un prix manque encore. (3.9.8)
- **Terminer d’abord ce qui est commencé :** la liste ne montre plus que ce qui manque au prochain badge de chaque série. De 22 cartes par série, il n’en reste qu’une poignée. Le calcul jusqu’au niveau de badge choisi reste à portée d’un geste. (4.0.1)
- **Trier à votre façon :** le moins de cartes manquantes, le moins cher, le plus joué ou par nom, maintenant aussi sur le téléphone. (4.0.1)
- **Ce que cela apporte :** la page indique combien de badges, et environ combien d’argent, demande le prochain niveau Steam, et combien d’XP donnent toutes les séries ouvertes ensemble. Les séries complètes et les cartes encore gratuites sont comptées à part. (4.0.1)

## Invisible pour les amis (3.2.9)

- **Aussi sur Android et iPhone :** les pages du temps de jeu et des succès montrent si vous êtes caché, et « Me montrer maintenant » ou « Me cacher à nouveau » le change pour cette session. Tous les réglages sont aussi sur le téléphone.
- Pendant que des jeux tournent, Steam vous montre hors ligne à vos amis. Ensuite, votre ancien statut revient. Votre profil ne change pas : les heures et les jeux récents y restent visibles, selon vos réglages de confidentialité.

## Prix payés (3.3.0)

- **Aussi sur Android et iPhone :** la page « Prix payés » dans la bibliothèque montre les totaux, les achats et les délais, avec recherche et filtres. Seuls les téléphones admin la voient tant que vous n'en décidez pas autrement sur le PC, et le téléphone ne garde rien.
- Vos achats et leurs prix vont alors de ce PC à ces téléphones, uniquement par la liaison chiffrée. Aucune donnée de paiement n'est lue ni envoyée.

## Vendre tout l'inventaire à votre rythme (3.2.5)

- **Android et iPhone :** pendant que le PC vend, la page d'accueil montre la même chose avec pause, arrêt et rythme. Le téléphone ne lance jamais une vente et n'en confirme aucune.
- **Pour que Steam Guard suive :** si vous le souhaitez, une pause plus longue après un certain nombre d'objets, une attente tant que trop d'offres ne sont pas confirmées, et l'ordre au choix (comme dans la liste, les plus chers ou les moins chers d'abord, jeu par jeu). C'est toujours vous qui confirmez, dans l'application Steam.

## Masquer certains jeux dans toutes les listes (3.2.2)

- **Android et iPhone :** touchez un jeu, puis « Masquer le jeu ». La page *Listes* indique combien sont masqués et en ramène un ou tous.
- **Il continue à tourner :** un jeu masqué tourne et compte toujours dans les totaux. C'est la différence avec la liste d'exclusion, qui arrête un jeu mais continue à l'afficher.

## App Android : l'essayer sans PC (2.9.0)

- **Démo:** *Essayer la démo* sur la page d'accueil vide (ou tout en bas des réglages de l'app) ouvre un PC inventé avec des jeux inventés. Chaque page s'ouvre et s'utilise, rien n'est envoyé. L'app iPhone le propose depuis un moment.
- **Ce que fait l'app, au même endroit:** Tout en bas des réglages de l'app se trouvent maintenant l'utilité de l'app, ce qu'en disent les règles de Steam, la politique de confidentialité et le code source.
- **Prête pour Google Play:** Chaque version contient désormais aussi le fichier pour la boutique (`Google-Play.aab`). L'app qu'il contient n'a pas de mise à jour intégrée, car Google Play s'en charge. L'app de GitHub continue à se mettre à jour elle-même.
- **Dans la démo, vous ne voyez que la démo :** tant qu'elle est ouverte, les notifications, le message permanent, la tuile et les widgets ne concernent que le PC inventé. Votre vrai PC continue de tourner, mais le téléphone n'en dit rien. Quand vous quittez la démo, il revient tout seul, et le temps passé dans la démo ne compte pas comme une panne. Si vous laissez la démo ouverte et posez le téléphone, votre PC se manifeste de nouveau après environ une heure. (2.9.9)
- **Android : « Progression en direct » s'arrête aussitôt :** la progression dans la barre d'état restait jusqu'à quatre minutes après la désactivation, car le téléphone attendait encore une réponse du PC. Elle disparaît maintenant tout de suite et ne revient pas, même si vous désactivez puis réactivez les notifications. Le petit message silencieux appartient à « Prévenir aussitôt » ; Android l'exige tant que la liaison est ouverte. (2.9.9)

## Gérer les téléphones : chacun avec sa clé et ses droits (2.5.7)

- **Chaque téléphone à part :** *Réglages → Télécommande mobile* liste tous les téléphones associés avec leur nom, l'appareil, la dernière visite et le chemin utilisé. Chacun peut être renommé et déconnecté seul, les autres restent associés.
- **Droits :** Lecture seule, Commande ou Admin pour chaque téléphone. Seul un téléphone admin peut gérer les autres. Le PC vérifie les droits à chaque requête ; l'application ne fait que masquer ce qui n'est pas permis.
- **Déconnecté veut dire dehors, même en déplacement :** Chaque téléphone a désormais sa propre clé pour le PC et pour la boîte aux lettres Cloudflare. Jusqu'ici, un nouveau code ne fermait pas la boîte aux anciens téléphones. Le PC demande de réinstaller une fois une boîte plus ancienne ; les téléphones ne remarquent rien.
- **Pas de nouvel appairage :** Les téléphones déjà associés continuent et vont chercher leur clé d'eux-mêmes avec la nouvelle application. Un téléphone déconnecté le dit gentiment et propose un nouvel appairage.
- **Sans fenêtre aussi :** `steam-idle phones` fait la même chose en ligne de commande, et un téléphone admin dans l'application mobile.

## Les réglages du programme sur le téléphone (2.9.8)

- **Presque chaque interrupteur, nombre et choix du programme PC est maintenant sur le téléphone :** sous *Réglages → Réglages du programme*, avec les mêmes pages que dans la fenêtre. Ce que vous changez s'applique aussitôt sur le PC, à la maison comme en déplacement.
- **Chercher au lieu de faire défiler :** une recherche parcourt toutes les pages. Chaque réglage dit ce qu'il fait et ce qui est recommandé, et une touche rétablit la recommandation.
- **Vous décidez qui a le droit :** les téléphones en lecture seule ne font que regarder. *Les téléphones avec « Commande » peuvent modifier les réglages du programme* peut être désactivé. Les pages sur l'accès, les connexions et les autres services exigent toujours un téléphone admin.
- **Encore réservé au PC :** les tableaux, les connexions, les boutons, l'apparence et quelques points qui pourraient vous bloquer l'accès. Les mots de passe et les clés ne voyagent jamais, le téléphone voit seulement s'il y en a un. La suite viendra peu à peu.

## Nom de cet appareil (2.7.3)

- **Fini l'« iPhone » anonyme :** le PC affiche maintenant de lui-même le modèle exact, par exemple « iPhone 17 Pro ». Les téléphones déjà associés l'annoncent dès leur prochain contact avec le PC, sans nouvelle association.
- **Le nom des Réglages de l'iPhone :** Apple le cache aux apps. L'app Raccourcis peut le lire et le transmettre : *Réglages → Nom de cet appareil* dans l'app mobile montre les quatre étapes. Avec une automatisation, il reste à jour tout seul.
- **Ou un nom à vous :** au même endroit, vous pouvez en saisir un ou toujours afficher le modèle. Un nom donné sur le PC est prioritaire.

### Les téléphones Android affichent leur modèle (2.8.7)

- **« Galaxy S24 Ultra » au lieu de « SM-S928B » :** dans la liste des téléphones, un téléphone Android apparaît maintenant de lui-même sous le nom de modèle sous lequel il est vendu. L'application contient pour cela plus de 12 000 téléphones et tablettes de la liste publique de Google, rien n'est cherché en ligne.
- **À vous de choisir :** *Réglages de l'app → Nom de cet appareil* propose le modèle (recommandé), le nom des paramètres d'Android ou un nom à vous. Un nom donné sur le PC est prioritaire.
- **Avec le fabricant, si vous voulez :** un nouvel interrupteur transforme « Pixel 8 » en « Google Pixel 8 » et « iPhone 17 Pro » en « Apple iPhone 17 Pro ». Il existe sur Android et sur l'iPhone, et il est désactivé au départ.
- **Pas de nouvel appairage :** les téléphones déjà appairés le signalent la prochaine fois qu'ils joignent le PC. Désormais, ils signalent aussi un nouveau nom ou une nouvelle version d'Android.
- **iPhone : l'option du fabricant bien visible :** « Afficher le fabricant avant le modèle » se trouve maintenant directement dans *Réglages de l'app*, et plus seulement derrière « Nom de cet appareil ». Si votre téléphone porte son propre nom, l'option indique qu'elle ne change rien pour le moment. Android l'indique aussi. (2.9.3)

## Messagerie entre le PC et les téléphones, chiffrée de bout en bout (2.5.8)

- **Écrivez-vous :** La nouvelle page *Messagerie* envoie des messages du PC au téléphone et inversement. Avec plusieurs téléphones, il y a des discussions à deux et des groupes, aussi de téléphone à téléphone. À la maison par le Wi-Fi, en déplacement par votre propre boîte aux lettres Cloudflare.
- **Chiffrée de bout en bout :** L'appareil de l'expéditeur scelle chaque message et seuls les destinataires peuvent l'ouvrir. Ni Cloudflare ni, entre deux téléphones, le PC au milieu ne peuvent le lire. Les anciennes clés sont jetées régulièrement, et un téléphone déconnecté ne reçoit plus de nouveaux messages.
- **Top secret :** Masquez les messages jusqu'à ce qu'on les touche, laissez-les se détruire après lecture, comparez un numéro de sécurité à 60 chiffres ou détruisez tout d'un seul bouton.
- **Vous décidez :** Ce qu'une notification révèle, si les autres voient que vous avez lu, combien de temps les messages restent et à quelle fréquence les clés changent. « Ce qui est protégé » dit dans l'app ce qui est sûr et ce qui ne l'est pas.

**Ce qui est protégé**

- Chaque message est scellé sur l'appareil de l'expéditeur et ne s'ouvre que chez le destinataire (HPKE avec X25519 et AES-256, signé avec Ed25519). Ni Cloudflare ni, entre deux téléphones, le PC au milieu ne peuvent le lire.
- Le PC voit qui écrit à qui, quand, et à peu près combien. Cloudflare voit seulement que quelque chose passe.
- Les clés des lettres sont remplacées régulièrement puis jetées. Ce que quelqu'un enregistre aujourd'hui ne s'ouvre plus quelques semaines plus tard, même avec un appareil volé.
- Non protégé : un appareil déverrouillé ou infecté, les captures d'écran, quelqu'un qui regarde par-dessus votre épaule. Tant que le numéro de sécurité n'est pas comparé, la première clé est crue sur parole. De futurs ordinateurs quantiques pourraient ouvrir des lettres enregistrées.
- Avec les mêmes réglages partout, les appareils participants s'échangent leurs réglages, scellés comme chaque message. Aucun ne participe sans votre accord sur l'appareil même. Un participant peut aussi modifier les réglages des autres, par exemple quand les anciens messages sont supprimés.
- Aucun expert externe n'a vérifié cette messagerie. Pour de vrais codes nucléaires, gardez le téléphone rouge.

**Messagerie : les mêmes réglages sur tous les appareils (2.9.5)**

- **Un interrupteur, et tous les appareils sont d'accord :** activez « Mêmes réglages sur tous les appareils » dans les réglages de la messagerie. Ce que vous changez sur un appareil, par exemple la durée de conservation des messages, change aussi sur le PC et sur chaque téléphone participant, pour les discussions à deux comme pour les groupes.
- **Une seule question, puis plus jamais :** chaque autre appareil pose la question une fois, et rien n'y change avant votre oui. Ensuite tout se fait tout seul, même en déplacement. Un appareil éteint rattrape son retard dès qu'il est de nouveau en ligne.
- **Les groupes aussi :** vous pouvez renommer un groupe et changer ses membres depuis chaque appareil participant, pas seulement depuis celui qui l'a créé.
- **Vous décidez de ce qui est partagé :** sous « Ce que cet appareil partage avec les autres », chaque appareil peut garder certains réglages pour lui ou se retirer à tout moment. Les réglages voyagent scellés comme chaque message. Tous les appareils ont besoin de cette version.

**Les mêmes réglages sur tous les appareils, pas seulement dans la messagerie (2.9.7)**

- **Un changement, et il vaut partout :** « Mêmes réglages sur tous les appareils » a maintenant sa propre page dans les réglages du PC et des téléphones. En plus de la messagerie, cela comprend le choix des notifications, le journal, le ping, l'historique des versions, les mises à jour, le chemin vers le PC et d'autres choses. Le PC participe avec les réglages qu'il a en commun avec les téléphones.
- **Ce qui reste propre à chaque appareil :** l'apparence, les couleurs, la taille du texte, les connexions, les clés et les dossiers ne sont jamais partagés. Sous « Partagé depuis les autres réglages », chaque appareil peut aussi laisser de côté des thèmes entiers.
- **Déjà activé ?** Alors chaque appareil demande encore une fois si les autres réglages peuvent participer. Jusqu'à votre oui, seule la messagerie est partagée. Tous les appareils ont besoin de cette version.

## App iPhone avec Liquid Glass (1.4.2)

- Depuis la 1.4.2, l'app iPhone est native (SwiftUI). Sur **iOS 26** elle s'affiche en *Liquid Glass* d'Apple, sur iOS 17–18 en verre dépoli. Installez `…-iOS-unsigned.ipa` avec Sideloadly comme avant – vos PC appairés restent.
- **Réglages → Apparence** choisit le style (automatique, Liquid Glass, verre dépoli, cartes pleines), verre transparent ou normal, couleur d'accent, fond (aurore, dégradé, image de jeu, uni), sombre/clair et vibration. **Avancé** déplie arrondi, espacement, fusion, barre d'onglets et barre d'état (iOS 26), images, anneau ou barre, actualisation, taille du journal et *confirmer l'arrêt*. Les valeurs recommandées sont signalées.
- L'icône suit l'écran d'accueil : claire, sombre, teintée et, sur iOS 26, verre transparent ou teinté. Les iPhone sous iOS 17 peuvent utiliser la version Flutter classique (`…-iOS-Flutter-classic.ipa` dans le ZIP All-Files de la v2.4.9, la dernière).

## Application iPhone avec tous les détails et un nouveau design (2.0.5)

- **Chaque carte s'ouvre:** Temps de jeu, succès, Free Packages, bibliothèque, heures totales, fil d'alerte et événements Steam ont désormais chacun leur page. Chaque jeu aussi, avec prix, durée de jeu, ProtonDB et ses succès. Les succès secrets restent cachés jusqu'à ce que vous les touchiez. L'application Android a les mêmes pages.
- **Nouvelle apparence pour iOS 27:** Les jaquettes se remplissent de couleur depuis le bas jusqu'à l'objectif, de grands chiffres montrent d'un coup d'œil ce qui se passe, cartes et boutons sont en Liquid Glass. Les iPhone plus anciens, à partir d'iOS 17, ont du verre dépoli.
- **En dehors de l'application aussi:** Activité en direct sur l'écran verrouillé et dans la Dynamic Island, widgets, boutons du centre de contrôle, Siri et Raccourcis, vibrations. Tout se désactive ou se règle dans les paramètres.
- **En toute franchise:** Installés avec Sideloadly, les widgets n'afficheront probablement qu'une indication au lieu des chiffres, car le fichier non signé n'a pas l'autorisation d'Apple pour un dossier partagé. Les extras n'ont tourné que dans le simulateur d'Apple, pas sur un vrai iPhone.

## App iPhone : nom, démo et AltStore (2.0.6)

- **Nouveau nom sur l'iPhone :** l'app s'appelle désormais *Idle Remote*. Ce n'est pas un produit officiel de Valve. Le programme PC et l'app Android gardent leur nom, vos PC associés restent.
- **Essayer sans PC :** la démo, sur l'écran de départ ou dans *À propos*, ouvre toutes les pages avec un PC et des jeux inventés. Une bannière le signale, rien ne part vers Steam, et une seconde compte pour une minute.
- **TestFlight et AltStore PAL sont préparés, mais pas encore ouverts.** Il faut un compte Apple payant et le contrôle de chaque version par Apple. D'ici là, installez avec Sideloadly comme avant. AltStore PAL n'existe que dans l'UE, au Japon et au Brésil.

## Notifications – directement depuis l'application du téléphone (2.3.7)

- **Android : tout de suite, sans deuxième application :** L'application garde sa propre ligne vers le PC, directement à la maison et par votre propre boîte aux lettres en déplacement. Android affiche pour cela un petit message muet que vous pouvez masquer. Vous choisissez ce qui est signalé.
- **iPhone : préparé, pas encore terminé :** Le vrai push demande un compte développeur Apple payant et une clé dans votre propre boîte aux lettres Cloudflare. D'ici là, iOS décide quand l'application peut regarder ; un message peut donc arriver en retard.
- **Bouton de test :** Sur le PC et dans l'application mobile. L'application ntfy reste un autre moyen, mais n'est plus nécessaire.
- **Si vous utilisez la boîte aux lettres :** Configurez-la une fois de plus sur le PC, et les messages arrivent tout de suite en déplacement aussi. Les téléphones restent associés.

**L’app mobile signale les nouvelles versions (4.0.2)**

- **Votre téléphone vous prévient quand une nouvelle version est là :** la notification nomme la version et dit en une ligne ce qui est nouveau, dans la langue de l’app. Touchez-la pour ouvrir la liste des nouveautés.
- **Pas de nouvelle avalanche :** la première version est annoncée aussitôt, tout ce qui suit dans les six heures arrive en une seule notification. Une fois par jour ou chacune séparément, c’est possible aussi, ou pas du tout.
- **Android et iPhone :** les deux apps savent le faire. Sans le push d’Apple, c’est iOS qui décide quand un iPhone peut regarder, et la notification peut y arriver des heures plus tard. L’app le dit à côté de l’interrupteur.
- **C’est votre PC qui trouve la version :** l’application de bureau la transmet dès que les fichiers sont prêts, même si elle vient de se mettre à jour. Sa recherche de mises à jour doit être activée.

**Notifications : un message au lieu de 29, et des réglages mieux rangés (2.9.6)**

- **Un message au lieu de 29 :** les nouveaux packs gratuits et les jeux terminés sont regroupés et arrivent ensemble, par exemple « 29 nouveaux packs gratuits 💸 », avec les premiers noms en dessous. Les packs que le programme ajoute tout seul dès leur apparition sont désormais comptés aussi.
- **D'abord quoi, puis quand :** la page des notifications de l'application demande maintenant dans cet ordre de quoi vous voulez être informé et quand : dès que tout est calme, à intervalle fixe, une fois par jour ou tout de suite. Le « quand » vaut pour tous les téléphones de ce PC et se change sur le téléphone comme sur le PC.
- **Pour les amateurs de spam :** un message pour chaque pack existe toujours, sous « Tout de suite, chacun séparément (beaucoup de messages) ». Ce n'est simplement plus le réglage par défaut.
- **ntfy passe à l'arrière-plan :** l'application supplémentaire est repliée et mieux expliquée. Sur Android, personne n'en a besoin, l'application du téléphone prévient elle-même. Elle n'aide que sur l'iPhone, si les messages doivent arriver tout de suite.

## Push vers le téléphone (1.8.8)

Arrive même quand l'application du téléphone est fermée ou que vous êtes en déplacement. L'application gratuite ntfy affiche les messages. Ils passent par son serveur, qui peut les lire et voit l'adresse Internet de ce PC.

1. Installez l'application gratuite ntfy sur le téléphone (App Store ou Google Play).
2. Touchez + et saisissez le nom du canal ci-dessous.
3. Envoyez un test.

- **Comment ça marche :** Apple n'autorise pas le push pour les applications installées avec Sideloadly, c'est donc l'application gratuite *ntfy* (iPhone et Android) qui reçoit les messages. Activez, saisissez une fois le canal privé dans ntfy, envoyez un test.
- **Alarme quand le PC ne répond plus :** si le PC se bloque ou perd le courant ou Internet, le téléphone sonne après 30 minutes (réglable). L'alarme attend sur le serveur, et le PC la repousse sans cesse tant qu'il est en vie.
- **Depuis le téléphone aussi :** les applications mobiles ont une nouvelle section qui active le push, affiche et copie le canal et envoie un test.
- **À vous de choisir :** désactivé par défaut, car les messages passent par le serveur ntfy. Ce qui est signalé, les heures calmes, le regroupement, l'importance, une limite par jour, votre propre serveur et d'autres points sont réglables, aussi en mode serveur sans fenêtre.
- ntfy.sh limite le nombre de messages par adresse Internet et par jour. Derrière un VPN, vous le partagez avec des inconnus. Un compte ntfy gratuit et son jeton vous donnent votre propre quota.

## Rapport du matin (1.9.6)

Un court message chaque matin : heures gagnées depuis le dernier rapport, nouveaux jeux gratuits, succès et erreurs. Ce qui passe par un serveur push externe ne contient que des chiffres, sauf si vous y autorisez les noms de jeux.

- **Chaque matin sur votre téléphone :** combien d'heures se sont ajoutées depuis le dernier rapport et pour quels jeux, les nouveaux jeux gratuits, les succès, les erreurs et ce qui tourne en ce moment. Le rapport arrive dans l'application mobile, et aussi par ntfy si les messages push sont activés.
- **Rien n'est compté deux fois :** le programme garde une image de votre bibliothèque et la compare le lendemain matin. Les arrêts, pauses et mises à jour entre-temps n'y changent rien.
- **Peu de choses quittent votre maison :** ce qui passe par le serveur ntfy ne contient que des chiffres. Les noms de jeux n'y vont que si vous l'activez vous-même.
- **C'est vous qui décidez :** heure et jours, contenu, nombre de noms, retard permis quand le PC était éteint, aucun message quand rien ne s'est passé. Un bouton affiche le rapport à tout moment.

## Connexion à Steam avec le téléphone (2.0.3)

Quand Free Packages a besoin d'une nouvelle connexion, un appui dans l'application du téléphone la lance. Le PC affiche un code QR, vous le scannez avec l'application officielle Steam et confirmez là-bas. Aucun mot de passe ne passe par ce programme. Nécessite la télécommande chiffrée.

- **Lancer sur le téléphone, scanner au PC :** quand la connexion à Steam a expiré, l’application du téléphone montre quel PC la demande. Un appui et ce PC affiche un code QR, vous le scannez et confirmez dans l’application officielle Steam, et Free Packages reprend là où il s’était arrêté.
- **Votre mot de passe reste chez Steam:** Il ne passe jamais par ce programme. Le lien ne circule que par la connexion chiffrée vers le téléphone, jamais par ntfy ni dans le journal. Ne confirmez que si vous venez d'appuyer vous-même.
- **Se renouvelle toute seule:** Le PC conserve la connexion confirmée, chiffrée en AES-256, et la renouvelle sans navigateur. Cela peut être désactivé. Le message au téléphone, le temps d'attente et le nom affiché par Steam sont aussi réglables.
- **En toute franchise:** L'obtention du lien auprès de Steam a été testée pour de vrai. Tout ce qui suit la confirmation n'a été testé qu'avec un Steam simulé.

## Steam Deck (1.9.2)

Un plugin pour [Decky Loader](https://decky.xyz/) affiche l'état de l'idle en mode Jeu. Le Deck ne fait que regarder et donner des ordres ; l'idle a toujours lieu sur le PC.

1. **Obtenir Decky :** installez Decky Loader en mode Bureau, si ce n'est pas déjà fait.
2. **Télécharger le plugin :** toujours en mode Bureau, téléchargez `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` depuis la version. Ne le décompressez pas.
3. **Installer :** de retour en mode Jeu, bouton **…** → Decky (icône de prise) → engrenage. Activez le mode développeur dans les réglages généraux, puis *Developer → Install Plugin from ZIP File → Browse*.
4. **Appairer :** activez la télécommande mobile sur le PC. Dans le plugin, choisissez *Chercher sur le réseau local* ou saisissez l'adresse, comparez l'empreinte avec celle du PC et saisissez le code de 8 caractères.

- **Affiche :** temps de jeu, succès et paquets gratuits avec progression et temps restant, les jeux en cours et la raison d'une pause. Un point sur l'icône résume tout : vert = en marche, jaune = en attente, gris = arrêté, rouge = PC injoignable.
- **Notifications :** objectif atteint, tout terminé, paquets ajoutés, arrêt ; le reste dans *Paramètres*, d'autres options sous *Avancé*.
- **Sécurité :** même chiffrement, même vérification du certificat et mêmes codes à usage unique que l'application mobile. L'appairage est enregistré sur le Deck dans un fichier que seul l'utilisateur du Deck peut lire ; le fichier lui-même n'est pas chiffré. *Nouveau code* ou un nouveau mot de passe sur le PC bloque un Deck perdu.
- **Mises à jour :** Decky ne met pas à jour seul les plugins installés depuis un ZIP. Installez le nouveau ZIP de la même façon ; l'appairage reste.
- **En toute honnêteté :** testé jusqu'ici sans vrai Steam Deck. La navigation à la manette, le clavier à l'écran et la veille sont les endroits où une surprise est la plus probable.

## En déplacement

### Télécommande en déplacement (sans VPN) (2.1.6)

Accédez à ce PC de partout. Le téléphone et le PC se retrouvent à une boîte aux lettres dans votre propre compte Cloudflare gratuit. Cloudflare ne transporte que des lettres scellées : elles sont chiffrées, et seuls ce PC et vos téléphones associés ont la clé.

1. Créez un compte gratuit chez Cloudflare (ou utilisez le vôtre).
2. Ouvrez la page du jeton. Tout y est déjà rempli : « Continue to summary », puis « Create Token », et copiez-le.
3. Collez-le ici et lancez la configuration. Le programme utilise le jeton une seule fois et ne le garde pas.
4. Associez ensuite votre téléphone avec le QR code. Une seule fois suffit, pour la maison et les déplacements.

- **Votre PC accessible de partout :** le téléphone et le PC se retrouvent dans une petite boîte aux lettres, dans votre propre compte Cloudflare gratuit. Elle se configure une fois en quelques clics dans les réglages, groupe Télécommande. Les applis apprennent le chemin d'elles-mêmes à la prochaine ouverture à la maison, sans nouveau QR code. À la maison, elles parlent toujours directement au PC.
- **Personne ne lit :** chaque message est scellé en AES-256 avant de quitter le PC ou le téléphone. Cloudflare ne transporte que des enveloppes fermées. Aucun port n'est ouvert dans votre box, et vous décidez si le téléphone peut commander, se connecter à Steam et voir le journal en déplacement, ou seulement regarder.
- **Testé sur un vrai iPhone :** le chemin par Cloudflare fonctionne sur réseau mobile, même si le PC et le téléphone sont chacun dans leur propre VPN (Proton VPN). Un VPN peut rester actif sur les deux appareils.
- **Une carte au lieu de deux :** le Wi-Fi à la maison et Cloudflare en déplacement sont maintenant réunis, avec des explications plus simples. Une fois la boîte aux lettres configurée, les étapes de configuration disparaissent.
- **L'adresse reste :** l'adresse du QR code est mémorisée. Une autre n'est utilisée qu'après votre confirmation. Les téléphones déjà associés ne sont pas concernés.
- **Par où passe la connexion ?** La carte indique si le téléphone est connecté par Wi-Fi, Tailscale ou Cloudflare, ou quand il l'était pour la dernière fois. Dans les trois fenêtres du PC.
- Normalement, laissez ceci tel quel. Une autre adresse ne sert que pour Tailscale ou un deuxième réseau, et le programme demande avant de changer. Cloudflare n'est pas dans la liste, car le téléphone trouve ce chemin de lui-même. (2.2.3)

### Associer un téléphone de n'importe où (2.7.2)

- **Pas besoin du réseau domestique :** *Réglages → Télécommande → À la maison et en déplacement* affiche un QR code. Scannez-le avec l'application, avec les données mobiles, sur un autre Wi-Fi ou avec un VPN actif. Jusqu'ici, un téléphone devait être une fois sur le même Wi-Fi.
- **Une invitation, pas un passe-partout :** le QR code laisse entrer un téléphone, pendant 10 minutes, et ne permet rien d'autre. Les deux nombres sont réglables. Le code d'association commun n'y figure pas. Le téléphone reçoit aussitôt sa propre clé : vous pouvez lui donner des droits et le déconnecter comme tout autre.
- **Le VPN est nommé :** si le PC ne répond pas et qu'un VPN est actif, l'application le dit et explique quoi faire, au lieu d'un simple « injoignable ».
- **Ce qu'il faut :** la boîte aux lettres dans votre propre compte Cloudflare. Si la vôtre est trop ancienne et doit être réinstallée une fois, le PC vous le dit.

### Un téléphone peut en associer un autre (2.8.8)

- **Personne n'a besoin d'être au PC :** un téléphone administrateur affiche un QR code sous *Gérer les téléphones → Associer un autre téléphone*. L'autre téléphone le scanne, ou vous l'envoyez sous forme de lien. Cela marche de partout, par votre propre boîte Cloudflare.
- **Vous décidez de ce que le nouveau peut faire :** seulement regarder ou piloter, la durée de validité du QR code et le nombre de téléphones qu'il laisse entrer. Il ne crée jamais d'administrateur ; cela se fait ensuite dans la liste. Si le téléphone qui invite perd ses droits d'administrateur, son QR code n'est plus valable aussitôt.
- **Ce qu'il faut :** cette version sur le PC et sur le téléphone administrateur, ainsi que la boîte. Le nouveau téléphone a besoin de la version 2.7.2 ou plus récente.

### Liste des téléphones : de quand date la mise à jour de sécurité Android ? (2.9.4)

- **L'âge réel d'un téléphone Android :** un Pixel affiche toujours « Android 17 », même après de grandes mises à jour. La liste des téléphones associés sur le PC montre maintenant aussi la date de la mise à jour de sécurité. L'app mobile ne l'envoie qu'à votre PC, et de nouveau après chaque mise à jour.
- **Les retardataires se remarquent :** si la mise à jour a plus de 90 jours, un ⚠ apparaît. Vous pouvez régler le nombre de jours (« Signaler les mises à jour de sécurité plus anciennes que ce nombre de jours ») ou masquer la date (« Afficher la date de la mise à jour de sécurité des téléphones Android »), dans la partie avancée des réglages de la télécommande. L'app du téléphone doit aussi avoir cette version.

### L'autre chemin : Tailscale (VPN)

Installez [Tailscale](https://tailscale.com/) sur le PC et le téléphone et utilisez l'adresse marquée *Tailscale* (100.x.x.x). N'ouvrez pas de port sur votre box.

**Proton VPN & co. n'aident pas ici :** ils mènent le téléphone vers internet, pas vers vos propres appareils, et Android n'autorise qu'un VPN à la fois. Tailscale (gratuit pour un usage privé) relie vos appareils directement et de façon chiffrée.

Développeurs : l'API est décrite dans [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Une petite fête quand votre temps de jeu total atteint un objectif, sur le PC et le téléphone (3.0.7)

- **20 000 heures, cela n'arrive qu'une fois :** quand votre temps de jeu total atteint un objectif, le PC et l'application mobile vous le disent. Chaque objectif est fêté exactement une fois, même après un redémarrage. S'il a été dépassé jusqu'à 7 jours avant cette mise à jour, la fête est rattrapée.
- **Elle ne dérange pas :** une petite note avec le bouton « Voir l'image », rien de plus. Elle attend tant que vous jouez vous-même, et la nuit jusqu'au matin.
- **Une image à partager :** vos heures, les jours d'affilée, la date et le nombre de jeux, en large, carré ou vertical. Sur le PC vous l'enregistrez ou la copiez, sur le téléphone vous la partagez. Jusque-là, elle reste sur votre appareil. Tous les objectifs atteints se trouvent sous *Objectifs atteints*.
