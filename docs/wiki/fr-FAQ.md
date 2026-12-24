# FAQ et dépannage

## Questions

**Puis-je être banni ?**
L'idle, pour Steam, est la même chose qu'un jeu tournant en arrière-plan. Le VAC de Valve vise la triche en multijoueur – c'est pourquoi les jeux anti-triche sont exclus par défaut. Débloquer des succès peut enfreindre les règles de certains jeux. Uniquement avec votre propre compte, à vos risques.

**Le jeu doit-il être installé ?**
Non. Un *seul* jeu installé est utile, car son `steam_api64.dll` est emprunté – et même cela n'est plus nécessaire depuis 3.1.7 (le `steamclient64.dll` de Steam).

**Puis-je jouer normalement en même temps ?**
Oui. Depuis 3.1.6, l'idle se met en pause pendant que vous jouez. Vos amis peuvent voir le jeu idlé comme « en jeu ». Depuis 3.9.5, aussi quand vous jouez sur un autre appareil, par exemple un Steam Deck.

**Puis-je utiliser plusieurs comptes Steam ?**
Oui, depuis la 4.0.2 : *Paramètres → Comptes Steam* passe sans mot de passe d'un compte mémorisé par Steam à un autre. Un seul compte est connecté à la fois, donc un seul idle à la fois.

**Pourquoi 30 jeux et pas plus ?**
Steam en autorise 32 simultanés par compte. 30 vous laisse de la marge.

**Le PC doit-il rester allumé ?**
Oui, le temps ne compte que pendant que le programme tourne. Arrêtez et reprenez quand vous voulez – la progression est sauvegardée.

**Le programme Flutter pour PC est arrêté**
Sa dernière version est la v4.7.0 et reste disponible sur [sa propre page](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app). Une copie installée continue de fonctionner, mais ne reçoit plus de mises à jour. Les réglages et la progression sont communs : installez le programme de cette version et continuez. Les applications mobiles restent et sont livrées avec chaque version.

**Où est passé le programme quand je l'ai fermé ?**
Avec *Bouton X de la fenêtre : continuer près de l'horloge*, il continue l'idle et reste sous forme de petite icône dans la zone de notification en bas à droite de la barre des tâches (peut-être derrière la flèche ^). Cliquez dessus pour l'aperçu ; le menu rouvre la fenêtre ou *Quitter*. À changer sous *Paramètres → Extras*.

**J'ai trouvé un bug / un problème de sécurité.**
Bugs : ouvre une [issue](https://github.com/Rheinwolf/steam-idle-automation/issues/new/choose). Problèmes de sécurité : signale-les en privé, voir la [politique de sécurité](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/fr/SECURITY.md).

**Puis-je demander l'état à Claude, ChatGPT ou une autre IA ?**
Oui : *Paramètres → Assistants IA (MCP)*, voir [Assistants IA](fr-AI-Assistants).

**Quelles langues le programme parle-t-il ?**
Le programme Python en parle 17 : anglais, allemand, français, espagnol, italien, portugais (Brésil), néerlandais, polonais, russe, ukrainien, turc, japonais, chinois (simplifié et traditionnel), coréen, arabe et hindi (3.8.3). Avec *Paramètres → Langue : Auto / System*, il suit la langue d'affichage de Windows et utilise l'anglais si cette langue manque. Un changement s'applique après un redémarrage.

## Problèmes

| Problème | Solution |
|---|---|
| Le test n'affiche rien dans Steam | Steam est-il lancé et connecté ? Même utilisateur Windows ? Regardez l'onglet 📜 Journal. |
| « Steam init failed » (code 3) | Steam ne tourne pas, ou ce jeu refuse (certains jeux). Il est ignoré. |
| « Problème de DLL » (code 2) | `steamclient64.dll` de Steam introuvable → vérifiez le dossier Steam dans les paramètres, ou mettez `steam_library` sur `game` et installez un petit jeu Steam. |
| Seulement ~600 jeux au lieu de tous | Mettez à jour en 2.8.1+ (nouveaux fragments appinfo de Steam). Ajoutez une clé API pour une précision totale. |
| Temps de jeu affichés trop élevés | Affichage seulement – corrigé en 3.2.3. Le nombre de Steam est juste. |
| Free Packages : « rate limited » | Limite de Steam (≈30 par 90 min). Le programme attend tout seul. |
| Free Packages : HTTP 403 | Paquet bloqué pour votre compte/région ; il est ignoré. Si *tous* échouent : reconnectez-vous. |
| La fenêtre de connexion se ferme aussitôt | Mise à jour d'Edge/Chrome ; réessayez ou changez de navigateur. |
| La fenêtre se fige sur *Rechercher une mise à jour* (Python, 3.6.8–3.8.6) | Corrigé en 3.8.7. Installez 3.8.7 une fois avec le Setup Windows de la page des versions (pas via la fenêtre de mise à jour). |
| La vérification du profil Steam recommence sans cesse à ma bibliothèque | Corrigé en 3.8.9 : les réponses restent fraîches au moins 7 jours. *Thèmes & Paramètres → Cache & catalogue Steam* ③ montre les deux étapes. |
| Nombre de succès trop élevé pendant une session (Python, jusqu’à 4.6.0) | Corrigé dans la 4.6.1. Seul l’affichage était faux, rien de plus n’a été débloqué. |
| Le cache « Détails des apps » n'a que quelques dizaines d'entrées | Normal : il ne se remplit qu'au besoin lors de la récupération de packages gratuits, pour les apps auxquelles le catalogue Steam ne peut pas répondre. |
| Le téléphone ne se connecte pas | Même Wi-Fi ? Pare-feu autorisé ? Télécommande activée ? Bonne adresse (pas 127.0.0.1) ? En déplacement : *En déplacement : par Cloudflare (sans VPN)* / Tailscale. |
| Le navigateur avertit du certificat | Normal (certificat auto-signé). Continuez une fois. |
| Defender / SmartScreen / l'antivirus avertit (« Trojan », « Wacatac ») | Fausse alerte : le programme n'est pas signé et est empaqueté avec PyInstaller. Téléchargez uniquement depuis la page Releases officielle et comparez le SHA-256 affiché. Puis *Autoriser* dans Sécurité Windows et signalez-le sur [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS : « l'app est endommagée » | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Journaux

Onglet 📜 Journal → *Ouvrir le fichier journal*. Réglez le niveau sur *Tout* (`debug_log_level: all`) pour voir chaque étape. Les secrets sont masqués automatiquement, vous pouvez donc partager des extraits dans un [ticket](https://github.com/Rheinwolf/steam-idle-automation/issues).
