# Référence des réglages

Tous les réglages sont stockés dans `config.json` dans le dossier de données. Le nom en `code` est la clé dans le fichier.

Sur un écran large, la page Paramètres affiche ses groupes sur jusqu'à trois colonnes : Python à partir d'environ 2100 px de largeur de fenêtre (deux à partir de 1300 px). Les fenêtres plus étroites gardent une colonne.

## Général
| Clé | Défaut | Signification |
|---|---|---|
| `api_key` | vide | clé Steam Web API (facultative, 32 caractères) |
| `steam_id` | auto | votre SteamID64 à 17 chiffres |
| `language` | auto | langue du programme : vide = langue du système (sinon anglais), ou l'un de `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; s'applique après un redémarrage (1.4.0) |
| `language_autofetch` | activé | Récupérer automatiquement les langues manquantes. La langue choisie, une langue périmée après une mise à jour et celle d’un téléphone qui la demande. Désactivé : seulement si vous le dites. (3.6.0) |
| `setup_show` | `first` | Afficher l'assistant de configuration: `first` (Seulement la première fois), `always` (À chaque démarrage), `never` (Jamais). Il parcourt les réglages les plus importants étape par étape. Il ne s'ouvre jamais de lui-même au démarrage de l'ordinateur ni après une mise à jour. (2.9.1) |
| `steam_path` | auto | dossier Steam |
| `steam_library` | `steamclient` | `steamclient` = le `steamclient64.dll` de Steam (recommandé) ; `game` = débogage : le `steam_api64.dll` d'un jeu, sinon celui de Steam. L'ancien `auto` devient `steamclient` |
| `check_updates` | activé | `update_mode` = `off`: Chercher quand même de nouvelles versions et seulement me prévenir |
| `update_mode` | `load` | Mises à jour automatiques: `off` = Désactivées, `load` = Télécharger seulement et me prévenir quand la mise à jour est prête (recommandé), `auto` = Installer tout seul, les jeux en cours continuent (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Chercher des mises à jour au démarrage du programme / Pendant l'exécution, chercher des mises à jour: `every` = Régulièrement, à intervalle fixe (recommandé), `push` = Dès qu'une version sort (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Chercher toutes les (1–999) / Unité: `minutes` = minutes, `hours` = heures, `days` = jours, `weeks` = semaines, `months` = mois (30 jours) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push : par sécurité, chercher quand même toutes les (heures) / Push : après le message, attendre un temps aléatoire d'au plus (secondes) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Bon moment: `unused` = Quand je n'utilise pas ce programme depuis un moment (recommandé), `away` = Quand personne n'est au PC (ni souris ni clavier), `no_games` = Quand aucun jeu ne tourne ici, `start` = Seulement juste après le démarrage du programme, `now` = Tout de suite, dès le téléchargement terminé / Attendre cette durée sans utilisation (minutes) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Installer seulement à certaines heures / De (heure, 0 à 23) / À (heure, 0 à 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Prévenir ce temps à l'avance (secondes, 0 = pas du tout) / « Plus tard » signifie : de nouveau après (heures) / Me dire ensuite ce qui a été installé (1.7.7) |
| `qt_update_note` | `system` | Afficher les avis de mise à jour: `system` = En notification Windows, `window` = Dans la fenêtre du programme, `both` = Les deux. Si Windows garde la notification pour lui (désactivée, session de concentration), elle apparaît dans la fenêtre. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Bouton de mise à jour dans la barre de titre / Bouton des nouveautés dans la barre de titre (2.3.5) |
| `qt_title_click` | `now` | Clic sur « Passer à la v… »: `now` = Met à jour tout de suite, `window` = Montre d'abord les nouveautés (2.3.5) |
| `qt_update_card` | true | Petite carte pendant que la fenêtre est absente pour une mise à jour. Indique qu'une mise à jour est en cours. Absente si la fenêtre était cachée ou réduite. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | N'installer que des versions sorties depuis au moins (heures) / Laisser au moins ce temps entre deux mises à jour automatiques (heures) (1.7.7) |
| `update_unfinished` | `previous` | Quand la dernière version est encore en préparation: `previous` = Prendre la dernière version terminée (recommandé), `wait` = Attendre la dernière version, `early` = La prendre dès que le fichier pour ce PC est là (1.7.1) |
| `update_pending_minutes` | 15 | Pendant la préparation d'une version, revérifier toutes les (minutes) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Langue du journal des modifications ("" = Comme le programme) / Journal : afficher aussi l’application mobile / Journal : afficher aussi les lignes sur les nouveaux tests (1.7.1) |
| `update_back_updates` | "stay" | Mises à jour automatiques après un retour en arrière: `stay` = Désactivées, mais me prévenir des nouvelles versions / `quiet` = Désactivées, sans chercher de nouvelles versions / `keep` = Les laisser telles quelles (la version récente peut revenir aussitôt) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Copier réglages et listes avant un retour en arrière / Nombre de copies à garder, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Un Setup lancé par vous peut mettre à jour le programme pendant qu'il tourne : les jeux continuent, le programme redémarre tout seul. Désactivé : le Setup demande et ferme d'abord le programme, comme avant. Les jeux s'arrêtent alors. / Attendre le Setup au maximum (minutes), 1–60 (1.7.3) |
| `autostart` | désactivé | démarrer avec le PC (une entrée de connexion par édition) |
| `autostart_resume` | activé | après un redémarrage, reprendre les modes en cours |
| `autostart_minimized` | activé | démarrer réduit lors du démarrage avec le PC |
| `autostart_delay` | 60 | secondes d'attente après la connexion avant de reprendre (0–900) ; attend aussi Steam |
| `start_order` | `staged` | `staged` = d'abord fenêtre et aperçu, le reste un par un, `together` = tout en même temps (2.0.4) |
| `start_wait_seconds` | `3` | `staged` : secondes d'attente une fois l'aperçu affiché (0–120) |
| `start_pause_seconds` | `2` | `staged` : secondes entre deux parties (0–60) |
| `start_limit_seconds` | `90` | `staged` : continuer sans l'aperçu après ce nombre de secondes (10–600) |
| `start_pages` | `quiet` | Pages derrière l'aperçu: `quiet` = Les préparer dans un moment calme après le démarrage (recommandé) · `needed` = Seulement quand je les ouvre (économise la mémoire) · `together` = Toutes avant l'apparition de la fenêtre (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Repos de la souris avant la page suivante (secondes) (0–30) (2.5.6) |
| `close_action` | demander | ce que fait le X de la fenêtre : `ask` (demander), `tray` (continuer près de l'horloge) ou `quit` (quitter) |
| `minimize_to_tray` | désactivé | le bouton Réduire cache aussi la fenêtre près de l'horloge |
| `tray_always` | activé | Toujours afficher l'icône près de l'horloge tant que le programme tourne (1.8.7) |
| `tray_keep_shown` | activé | Garder l'icône activée dans les paramètres de la barre des tâches (2.7.0) |
| `remember_window` | activé | rouvrir sur le même écran, au même endroit et à la même taille, agrandie/plein écran comme la dernière fois |
| `stop_all_buttons` | `both` | Boutons dans la fenêtre (1.9.7): `both` = Les deux (recommandé) / `stop` = Seulement « Tout arrêter » / `quit` = Seulement « Tout arrêter et quitter » / `none` = Aucun (restent dans le menu près de l'horloge) |
| `stop_all_hold` | `manual` | Démarrages automatiques ensuite: `manual` = Suspendus jusqu'à ce que je lance quelque chose (recommandé) / `minutes` = Suspendus pendant un temps fixe / `none` = Autorisés tout de suite (un planning peut relancer) |
| `stop_all_hold_minutes` | 60 | Minutes de pause |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Ce que « Tout arrêter » arrête: `playtime` = Temps de jeu / `achievements` = Succès / `free` = Free Packages / `cards` = Cartes à échanger / `tools` = Marché, clés et nettoyage des licences / `events` = Assistant d'événements / `pictures` = Chargement des images du magasin / `scans` = Recherches (catalogue, liste gratuite, prix, liste de souhaits) |
| `stop_all_ask` | `never` | Demander avant d'arrêter: `never` = Jamais, un clic suffit (recommandé) / `running` = Seulement si quelque chose est en cours / `always` = Toujours |
| `stop_quit_ask` | `never` | Demander avant d'arrêter et de quitter: `never` = Jamais, un clic suffit (recommandé) / `running` = Seulement si quelque chose est en cours / `always` = Toujours |
| `stop_quit_wait_seconds` | 15 | Secondes laissées aux jeux pour se fermer proprement |
| `stop_quit_resume` | activé | Le prochain démarrage automatique reprend ce qui tournait |
| `stop_quit_server` | activé | Arrêter aussi un mode serveur en arrière-plan |
| `ui_window` | `qt` | Python (1.5.8 à 2.2.7) : fenêtre qui s’ouvrait. Sans effet depuis 2.2.8, il n’y a plus que la fenêtre Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8) : design, couleurs personnelles et lumière tournante (endroit, style, couleurs, vitesse, largeur …) |
| `rgb_sync` (2.0.9) | désactivé | Python: Synchroniser l'éclairage du PC avec l'application. Expérimental : pas encore testé avec de vrais appareils RGB. Que cela fonctionne ou non chez vous, dites-le-nous dans une issue GitHub. |
| `rgb_source` | `auto` | Connexion: `auto` = Automatique : OpenRGB, sinon Windows, `openrgb` = Seulement OpenRGB, `windows` = Seulement l'éclairage dynamique de Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adresse du serveur OpenRGB / Port du serveur OpenRGB |
| `rgb_effect` | `app` | Effet: `app` = Comme dans la fenêtre, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Couleurs: `app` = Comme dans la fenêtre, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Répartition de la lumière: `device` = Chaque appareil affiche un tour complet, `chain` = Une seule lumière traverse tous les appareils, `same` = Toutes les lampes de la même couleur |
| `rgb_when` | `always` | Quand le PC s'illumine: `always` = Toujours, `window` = Seulement quand cette fenêtre est au premier plan, `games` = Seulement quand des jeux tournent |
| `rgb_brightness` | 100 | Luminosité (pour cent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Secondes par tour (0 = comme dans la fenêtre) / Images par seconde (30 recommandé) |
| `rgb_reverse` / `rgb_restore` | désactivé / activé | Tourner dans l'autre sens / Rétablir ensuite l'ancien éclairage |
| `rgb_skip` | [] | Appareils qui participent: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8) : défilement fluide, arrêt sur des lignes entières, lignes par cran de molette, hauteur des lignes, taille du texte |
| `qt_font` | `""` | Polices – Police du texte (3.6.1) |
| `qt_font_title` | `""` | Polices – Police des titres (3.6.1) |
| `qt_font_list` | `""` | Polices – Police des listes (3.6.1) |
| `qt_font_mono` | `""` | Polices – Police du code et des chiffres (3.6.1) |
| `font_folders` | `[]` | Polices – Mes dossiers (3.6.1) |
| `font_web` | activé | Polices – Montrer les polices libres à charger (3.6.1) |
| `font_shuffle` | `false` | Polices – Changer de police au hasard (3.6.6) |
| `font_shuffle_every` | `1` | Polices – Changer toutes les (3.6.6) |
| `font_shuffle_unit` | `"days"` | Polices – Unité (3.6.6) |
| `font_shuffle_from` | `"program"` | Polices – Parmi quelles polices (3.6.6) |
| `font_shuffle_parts` | `"one"` | Polices – Ce qui change (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Polices – Quels types (3.6.6) |
| `font_shuffle_start` | `false` | Polices – Aussi à chaque démarrage du programme (3.6.6) |
| `font_shuffle_fair` | `true` | Polices – Aucune deux fois avant que toutes soient passées (3.6.6) |
| `font_shuffle_tell` | `true` | Polices – Indiquer brièvement la nouvelle police (3.6.6) |
| `font_favourites` | `[]` | Polices – Favoris (3.6.6) |
| `font_sample` | `""` | Polices – Ton texte d'essai (3.6.6) |
| `font_sample_size` | `22` | Polices – Ton texte d'essai (px) (3.6.6) |
| `font_sample_list` | `false` | Polices – Aussi dans la liste (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9) : zoom des listes et de toute la fenêtre en pour cent, menu avec ses noms |
| `qt_zoom_snap` | `true` | Les crans de zoom s'alignent sur des lignes entières (recommandé) (3.0.5) |
| `qt_zoom_rows` | `1` | Lignes en plus ou en moins par cran de zoom (1 recommandé), 1–5 (3.0.5) |
| `review_top` | 8 | Bilan de l’année: Jeux dans la liste des missions (3–12) (Python, 1.9.8) |
| `review_ach_runs` | activé | Bilan de l’année: Compter les sessions qui ne font que déverrouiller des succès (Python, 1.9.8) |
| `review_names` | activé | Bilan de l’année: Afficher le nom des jeux (aussi dans les images enregistrées) (Python, 1.9.8) |
| `review_humor` | activé | Bilan de l’année: Certificat avec un clin d’œil (Python, 1.9.8) |
| `review_animate` | activé | Bilan de l’année: Pages et tampon animés (Python, 1.9.8) |
| `review_remind` | activé | Bilan de l’année: Le rappeler autour du Nouvel An (Python, 1.9.8) |
| `review_steam` | activé | Bilan de l’année: Page avec les chiffres de Steam Replay. Demande le Replay à Steam à l’ouverture du bilan de l’année. Rien n’en est enregistré. (2.6.8) |
| `review_steam_compare` | activé | Bilan de l’année: Afficher à côté les chiffres de l’app (2.6.8) |
| `review_steam_months` | activé | Bilan de l’année: Heures par mois, comptées par Steam (2.6.8) |
| `review_steam_top` | 5 | Bilan de l’année: Jeux les plus joués, comptés par Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Bilan de l’année: Ouvrir la page de Steam: `browser` = dans le navigateur, `steam` = dans Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / activé | Python: Sensation du glissement: `direct` = Démarre aussitôt, finit en douceur (recommandé), `soft` = Démarre et finit en douceur / Garder les lignes dessinées prêtes (défilement plus fluide, recommandé) (1.7.2) |
| `row_numbers` | activé | Python: Numéroter les lignes des listes de jeux (simple repère pour le défilement, ne trie rien) (1.7.6) |
| `test_appid` | 480 | jeu du bouton de test |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | activé / désactivé / désactivé | Demander avant de changer / Afficher les noms de connexion / Autoriser aussi les comptes sans connexion mémorisée (Steam demande alors le mot de passe) |
| `account_after` | `none` (`same`, `last`) | Comptes Steam – Après le changement: `none` = Ne rien démarrer, `same` = Continuer ce qui tournait avant, `last` = Démarrer ce qui tournait en dernier sur ce compte |
| `account_parts` | `lists, free, targets, library` | Séparé pour chaque compte: `lists` = Jeux terminés, `free` = Historique des Free Packages, `targets` = Réglages du temps de jeu et des succès, `library` = Exclusions et filtres de la bibliothèque |
| `account_start_steam` / `account_silent` / `account_go_online` | activé / activé / activé | Redémarrer Steam ensuite / Démarrer Steam réduit / Désactiver le mode hors ligne de Steam pour le compte |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | désactivé / 60 / 120 / 10 | Forcer l'arrêt de Steam s'il ne se ferme pas (les sauvegardes cloud peuvent être incomplètes) / Secondes d'attente jusqu'à la fermeture de Steam / Secondes d'attente de la connexion / Sauvegardes à conserver (0 = toutes) |
| `shots_show` | `all` | Captures d'écran: `all` = Toutes les images, `local` = Seulement celles qui ne sont pas en ligne, `uploaded` = Seulement celles en ligne, `unlisted` = Seulement celles absentes de la liste de Steam |
| `shots_sort` | `newest` | Captures d'écran – Ordre: `newest` = Plus récentes d'abord, `oldest` = Plus anciennes d'abord, `largest` = Plus grandes d'abord, `smallest` = Plus petites d'abord |
| `shots_double` / `workshop_double` | `open` / `web` | Double-clic: `open` = Ouvrir, `folder` = Ouvrir le dossier, `steam` = Gestionnaire de captures de Steam / `web` = Page du Workshop, `steam` = Ouvrir dans Steam, `folder` = Ouvrir le dossier |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / activé / désactivé | Largeur de l'aperçu en pixels / Lire à l'ouverture de la page / Afficher tous les comptes Steam de ce PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / activé / activé | Exportation: `zip` = Un fichier ZIP, `folder` = Un dossier / Nommer les fichiers d'après le jeu et la date / Un dossier par jeu |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Ajout d'images: `file` = Utiliser la date du fichier, `now` = Utiliser la date du jour / Qualité JPG en pour cent / Côté le plus long en pixels (0 = le maximum permis par Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Dossier de sauvegarde / Sauvegardes à conserver (0 = toutes) |
| `workshop_show` / `workshop_titles` | `all` / activé | Workshop: `all` = Tous les éléments, `outdated` = Seulement avec une mise à jour en attente, `problems` = Seulement avec un problème, `orphan` = Seulement les jeux non installés / Demander à Steam les noms et dernières versions |
| `event_mode` | `remind` (`off`, `auto`) | Événements Steam – Ce que l'application peut faire: `off` = Rien, `remind` = Seulement me rappeler (ne change rien sur Steam), `auto` = Parcourir la liste et prendre les objets gratuits toute seule |
| `event_queue_type` | `new` (`soon`, `releases`) | Événements Steam – Quelle liste: `new` = Nouveautés pour vous, `soon` = Prochainement, `releases` = Toutes les nouvelles sorties |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | activé / désactivé / activé / activé / activé | Événements Steam – Parcourir la liste de découvertes quand les soldes offrent quelque chose pour cela / Aussi hors soldes (ne rapporte rien) / Prendre l'autocollant gratuit du jour, si les soldes en proposent un / Message sur ce PC / Message sur le téléphone |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Événements Steam – Heures entre deux vérifications [1–48] / Pas avant cette heure de la journée (0–23) [0–23] / Nombre maximal de listes par jour [1–10] / Pause par jeu en secondes [1–60] / Annoncer autant de jours à l'avance (0 = seulement au début) [0–14] / Avertir autant de jours avant la fin (0 = jamais) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Événements Steam – M'avertir pour: `sale` = Début de grandes soldes, `open` = Objets encore à récupérer aujourd'hui, `ending` = Fin de soldes avec des objets manquants, `awards` = Steam Awards, `nextfest` = Next Fest avec démos gratuites, `fest` = Festivals thématiques |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | activé / activé / activé / activé / activé | Jeux gratuits d'autres boutiques – Chercher les jeux gratuits d'autres boutiques / Vérifier de nouveau peu après le début d'un jeu annoncé / Afficher aussi les jeux annoncés / Message sur ce PC / Message sur le téléphone |
| `gw_stores` | `epic, gog, prime` | Jeux gratuits d'autres boutiques – Boutiques: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Jeux gratuits d'autres boutiques – Me prévenir pour: `new` = nouveaux jeux gratuits, `ending` = offres qui se terminent bientôt, `next` = jeux annoncés |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Jeux gratuits d'autres boutiques – Vérifier toutes les (heures) [1–168] / « Bientôt fini » à partir de (heures avant la fin) [1–72] |
| `gw_prime_days` | 34 | Jeux gratuits d'autres boutiques – Garder les jeux Prime dans la liste (jours) [7–120]. Amazon n'indique que le jour de début d'un jeu, jamais la fin. Après ce nombre de jours, le jeu quitte la liste ; il est peut-être encore disponible. |
| `gw_extras` / `gw_hide_done` | désactivé / désactivé | Jeux gratuits d'autres boutiques – Afficher aussi les extensions gratuites (DLC) / Masquer les jeux que j'ai déjà |
| `gw_country` | – | Jeux gratuits d'autres boutiques – Pays du magasin. Deux lettres, détermine la devise (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | activé / activé / activé / activé | Calendrier des sorties – Surveiller les dates de sortie de la liste de souhaits / Vérifier à nouveau peu après l'heure de sortie prévue / Message sur ce PC / Message sur le téléphone |
| `cal_tell` | `soon, out, moved, dated` | Calendrier des sorties – Me prévenir pour: `soon` = Sortie proche, `out` = Vient de sortir, `moved` = Date déplacée, `dated` = Date annoncée |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Calendrier des sorties – Me le rappeler ce nombre de jours avant [1–60] / Rappel supplémentaire, jours avant (0 = aucun) [0–180] / Pas de rappel avant (heure) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | activé / activé / activé / activé | Calendrier des sorties – Aussi les DLC, bandes-son et logiciels / Aussi les sorties en accès anticipé / Aussi les jeux dont seuls le mois, le trimestre ou l'année sont connus / Aussi les jeux sans aucune date |
| `cal_hours` / `cal_past_days` | 12 / 30 | Calendrier des sorties – Vérifier toutes les (heures) [1–168] / Garder les jeux sortis affichés pendant (jours) [0–365] |
| `cal_view` | `month` | Calendrier des sorties – Le calendrier s'ouvre en: `month` = Mois, `list` = Liste |
| `cal_week` | `auto` | Calendrier des sorties – La semaine commence le: `auto` = Comme dans le système, `monday` = Lundi, `sunday` = Dimanche |
| `gn_on` | activé | Actualités de vos jeux – Collecter les actualités de mes jeux (3.2.4) |
| `gn_games` | `all` | Actualités de vos jeux – Vérifier: `all` = tous les jeux de la bibliothèque / `played` = les jeux auxquels j'ai joué / `recent` = les jeux des deux dernières semaines (3.2.4) |
| `gn_notify` | `star` | Actualités de vos jeux – Me prévenir des actualités: `off` = d'aucun jeu / `star` = des jeux avec étoile / `recent` = des jeux des deux dernières semaines et avec étoile / `played` = de tous les jeux auxquels j'ai joué / `all` = de tous les jeux (3.2.4) |
| `gn_tell` | `patch, news` | Actualités de vos jeux – Me prévenir pour: `patch` = Notes de patch / `news` = Actualités / `press` = Presse (3.2.4) |
| `gn_hours_recent` | 6 | Actualités de vos jeux – Jeux avec étoile et des deux dernières semaines : toutes les (heures) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Actualités de vos jeux – Autres jeux auxquels j'ai joué : toutes les (heures) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Actualités de vos jeux – Tout le reste : toutes les (heures) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Actualités de vos jeux – Questions à Steam par heure au maximum [10–1200] (3.2.4) |
| `gn_pause` | 2 | Actualités de vos jeux – Pause entre deux questions (secondes) [1–60] (3.2.4) |
| `gn_each` | 5 | Actualités de vos jeux – Derniers articles par jeu [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Actualités de vos jeux – Les articles quittent la liste après (jours) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Actualités de vos jeux – Regrouper les actualités en un message (minutes, 0 = tout de suite) [0–1440] (3.2.4) |
| `gn_press` | désactivé | Actualités de vos jeux – Aussi les articles de presse (3.2.4) |
| `gn_guess` | activé | Actualités de vos jeux – Les titres comme « Update 1.2 » comptent comme notes de patch, même sans la marque de Steam (3.2.4) |
| `gn_translate` | activé | Actualités de vos jeux – Afficher le texte traduit s'il existe (3.2.4) |
| `gn_open_reads` | activé | Actualités de vos jeux – Ouvrir un article le marque comme lu (3.2.4) |
| `gn_unread` | désactivé | Actualités de vos jeux – Commencer par les articles non lus (3.2.4) |
| `gn_view` | `all` | Actualités de vos jeux – Afficher d'abord: `all` = Tout / `patch` = Notes de patch / `news` = Actualités / `press` = Presse (3.2.4) |
| `gn_desktop` | activé | Actualités de vos jeux – Message sur ce PC (3.2.4) |
| `gn_phone` | activé | Actualités de vos jeux – Message sur le téléphone (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | activé / activé / activé | Fil d'alerte – Surveiller le temps de jeu (recommandé) / Me prévenir si Steam n'ajoute pas de temps de jeu / Me prévenir si l'application et Steam affichent des heures différentes |
| `tripwire_minutes` | 120 | Fil d'alerte – Minutes sans nouveau temps de jeu avant l'alerte (30–1440, conseillé 120) |
| `tripwire_diff_hours` | 3 | Fil d'alerte – Écart toléré en heures (0,5–100, conseillé 3) |
| `tripwire_check_minutes` | 10 | Fil d'alerte – Interroger Steam toutes les … minutes (5–120, conseillé 10) |
| `tripwire_confirm` | 3 | Fil d'alerte – Contrôles suspects d'affilée avant l'alerte (1–20, conseillé 3) |
| `tripwire_repeat_hours` | 24 | Fil d'alerte – Rappeler le même problème après … heures (0 = jamais, conseillé 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | activé / activé / activé / activé | Fil d'alerte – Apprendre le retard habituel de Steam et attendre plus si besoin (recommandé) / Me prévenir aussi quand tout est rentré dans l'ordre / Message sur ce PC / Message sur le téléphone |
| `tripwire_restart` | activé | Fil d'alerte – Fermer et relancer un jeu que Steam ne compte plus (2.8.6) |
| `tripwire_catch_up` | activé | Fil d'alerte – Rattraper le temps qui manque chez Steam (2.8.6) |
| `tripwire_tries` | 2 | Fil d'alerte – Essais par jeu avant d'abandonner (2.8.6) |
| `tripwire_done_minutes` | 30 | Fil d'alerte – Jeux terminés : écart admis en minutes (2.8.6) |
| `tripwire_ignore` | vide | Fil d'alerte – Ne jamais vérifier ces jeux (AppID séparés par des virgules) |
| `dice_state` | `any` | À quoi je joue aujourd'hui ? – Quels jeux (2.8.0): `any` = tous, `new` = jamais vraiment joués, `started` = commencés, `forgotten` = oubliés |
| `dice_players` | `any` | À quoi je joue aujourd'hui ? – Qui joue: `any` = peu importe, `solo` = en solo, `coop` = ensemble (coop), `couch` = sur le même canapé, `multi` = multijoueur |
| `dice_installed` / `dice_genres` | `any` / `[]` | À quoi je joue aujourd'hui ? – Installés: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | À quoi je joue aujourd'hui ? – Terminé en … heures au plus [0–500] / Terminé en … heures au moins [0–500] / Au moins … % d'avis positifs [0–100]; 0 = peu importe |
| `dice_count` | 1 | À quoi je joue aujourd'hui ? – Jeux par lancer [1–6] |
| `dice_weight` | `equal` | À quoi je joue aujourd'hui ? – Sort plus souvent: `equal` = tous à égalité, `new` = peu joués, `reviews` = bien notés, `short` = vite terminés, `forgotten` = délaissés depuis longtemps |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | À quoi je joue aujourd'hui ? – « Jamais vraiment joué » jusqu'à … heures [0–100] / « Oublié » après … jours sans jouer [1–3650] / Ne pas répéter les … dernières propositions [0–500] |
| `dice_real` / `dice_free` / `dice_family` | activé / activé / activé | À quoi je joue aujourd'hui ? – Ne compter que le vrai jeu : retirer le temps généré par cette application / Aussi les jeux gratuits / Aussi les jeux de la famille Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | désactivé / désactivé / désactivé / désactivé / désactivé / activé | À quoi je joue aujourd'hui ? – Aussi les logiciels / Aussi les outils / Aussi les démos / Aussi les bandes-son et autres suppléments / Aussi les jeux dont les données manquent / Faire rouler le dé |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Calculateur de rattrapage – Mes heures par jour (3.0.8): `nonstop` = 24 heures sur 24, `weeks` = comme ces deux dernières semaines, `own` = nombre personnel [1–24] |
| `chase_lead` | 1 | Calculateur de rattrapage – Nombre d'heures d'avance pour compter comme dépassé |
| `chase_still` / `chase_same` / `chase_nonstop` | activé / activé / activé | Calculateur de rattrapage – Afficher ces cas: S'il s'arrête / S'il continue ainsi / S'il tourne 24 h/24 |
| `chase_sort` | `hours` | Calculateur de rattrapage – Ordre: `hours` = le plus d'heures d'abord, `soon` = dépassé le plus tôt d'abord |
| `chase_refresh_hours` | 12 | Calculateur de rattrapage – Relire les profils publics après … heures (0 = seulement avec le bouton) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Calculateur de rattrapage – Chercher un jeu (AppID) / Joueur |
| `dice_conds` / `dice_match` | `[]` / `all` | À quoi je joue aujourd'hui ? – Conditions personnelles / Un jeu correspond s'il remplit: `all` = toutes les conditions, `any` = au moins une condition |
| `dice_never` / `dice_last` | `[]` / `[]` | À quoi je joue aujourd'hui ? – Jamais proposés (AppIDs) / Ne pas répéter les … dernières propositions (AppIDs) |
| `awake_on` | activé | Veille du PC – Garder le PC éveillé tant que quelque chose tourne (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Veille du PC – Rester éveillé pour: `playtime` = Temps de jeu, `achievements` = Succès, `free` = Paquets gratuits, `cards` = Farm de cartes |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | désactivé / activé / désactivé / désactivé | Veille du PC – Laisser aussi l'écran allumé / Aussi pendant une simple attente (votre jeu, horaire, Internet, Steam) / Aussi en attendant seulement de nouveaux jeux / Aussi sur batterie |
| `awake_battery_min` | 30 | Veille du PC – Sur batterie, seulement jusqu'à (%) [5–100] |
| `inv_on` | désactivé | Invisible pour les amis – Me cacher des amis pendant que les jeux tournent (3.2.9) |
| `inv_status` | `invisible` | Invisible pour les amis – Statut pendant ce temps: `invisible` = Invisible, le chat reste actif (recommandé) / `offline` = Hors ligne, sans chat (3.2.9) |
| `inv_after` | `before` | Invisible pour les amis – Statut ensuite: `before` = Comme avant (recommandé) / `online` = En ligne / `away` = Absent / `busy` = Occupé / `nothing` = Rester caché (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Invisible pour les amis – Me cacher pendant: `playtime` = Temps de jeu / `achievements` = Succès / `cards` = Farm de cartes (3.2.9) |
| `inv_paused` | activé | Invisible pour les amis – Rester caché pendant les pauses (3.2.9) |
| `inv_own` | désactivé | Invisible pour les amis – Me montrer quand je joue moi-même (3.2.9) |
| `inv_delay` | 60 | Invisible pour les amis – Retour après le dernier jeu (secondes) [0–3600] (3.2.9) |
| `inv_respect` | activé | Invisible pour les amis – Ne pas toucher à mon statut si je l'ai changé entre-temps (3.2.9) |
| `inv_strict` | désactivé | Invisible pour les amis – Ne lancer les jeux qu'une fois caché (3.2.9) |
| `inv_window` | désactivé | Invisible pour les amis – Seulement à certaines heures (3.2.9) |
| `inv_from` | 8 | Invisible pour les amis – De (heure) [0–23] (3.2.9) |
| `inv_to` | 18 | Invisible pour les amis – À (heure) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Invisible pour les amis – Message sur PC et téléphone: `trouble` = Seulement en cas de problème / `all` = À chaque fois / `none` = Jamais (3.2.9) |
| `after_action` | `none` | Veille du PC – Quand tout est fini: `none` = Rester allumé, `sleep` = Veille, `hibernate` = Veille prolongée, `shutdown` = Arrêter |
| `after_parts` | `playtime, achievements, free, cards` | Veille du PC – Doivent être terminés |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Veille du PC – Personne à la souris ni au clavier depuis (minutes, 0 = ignorer) [0–240] / Compte à rebours pour annuler (secondes) [30–3600] / « Plus tard » attend (minutes) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | désactivé / activé / désactivé | Veille du PC – La fin d'une plage horaire compte comme terminé / Attendre tant qu'un autre programme garde le PC éveillé (film, téléchargement) / À chaque fois (sinon une seule fois, puis il reste allumé) |
| `after_window` / `after_from` / `after_to` | désactivé / 22 / 7 | Veille du PC – Seulement à certaines heures / De (heure) / À (heure) |
| `after_desktop` / `after_phone` | activé / activé | Veille du PC – Message sur ce PC / Message sur le téléphone |
| `cost_on` | activé | Coût de l'électricité – Afficher le coût de l'électricité (3.0.9) |
| `cost_watts` | 60 | Coût de l'électricité – Consommation du PC pendant l'idle (watts) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Coût de l'électricité – Prix par kWh [0–10000] / Devise (3.0.9) |
| `cost_anyway` | `never` | Coût de l'électricité – Le PC serait-il allumé de toute façon ?: `never` = Non, il ne tourne que pour l'idle, `hours` = Oui, à certaines heures, `always` = Oui, toujours (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Coût de l'électricité – Allumé de toute façon à partir de (heure) / Allumé de toute façon jusqu'à (heure) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Coût de l'électricité – Ces jours-là: `0` = Lun, `1` = Mar, `2` = Mer, `3` = Jeu, `4` = Ven, `5` = Sam, `6` = Dim (3.0.9) |
| `cost_extra_watts` | 5 | Coût de l'électricité – Consommation en plus due à l'idle quand le PC est déjà allumé (watts) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Coût de l'électricité – Ce qui compte: `playtime` = Temps de jeu, `achievements` = Succès (3.0.9) |
| `cost_main` | `month` | Coût de l'électricité – Grand nombre: `today` = Aujourd'hui, `week` = 7 derniers jours, `month` = Ce mois-ci, `year` = Cette année, `all` = Tout ce qui est enregistré (3.0.9) |
| `cost_night` | désactivé | Coût de l'électricité – Deuxième prix à certaines heures (tarif de nuit) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Coût de l'électricité – Deuxième prix par kWh [0–10000] / Deuxième prix à partir de (heure) / Deuxième prix jusqu'à (heure) (3.0.9) |
| `net_watch` | activé | Panne d'internet – Détecter la perte d'internet (recommandé) (2.5.1) |
| `net_check_minutes` | 1 | Panne d'internet – Vérifier internet toutes les … minutes (1–60, conseillé 1) (2.5.1) |
| `net_compare` | activé | Panne d'internet – Comparer ensuite avec Steam (recommandé) (2.5.1) |
| `net_compare_minutes` | 120 | Panne d'internet – Minutes laissées à Steam pour répondre (30–720, conseillé 120) (2.5.1) |
| `net_catch_up` | activé | Panne d'internet – Rattraper le temps de jeu et les succès manquants (recommandé) (2.5.1) |
| `net_min_minutes` | 2 | Panne d'internet – Signaler les pannes à partir de … minutes (0–120, conseillé 2) (2.5.1) |
| `net_note_back` | activé | Panne d'internet – Me prévenir quand internet revient (recommandé) (2.5.1) |
| `net_note_result` | activé | Panne d'internet – M'annoncer le résultat de la comparaison (recommandé) (2.5.1) |
| `net_board` | activé | Panne d'internet – Afficher une fois le résultat dans l'appli mobile (recommandé) (2.5.1) |
| `net_desktop` | activé | Panne d'internet – Message sur ce PC (2.5.1) |
| `net_phone` | activé | Panne d'internet – Message sur le téléphone (2.5.1) |
| `net_keep` | activé | Panne d'internet – Garder un historique des pannes d'internet. Chaque coupure est notée dans la base de cache de ce PC avec son début, sa fin et sa durée, ainsi que le résultat de la comparaison avec Steam. PC et téléphone l'affichent sous « Internet et adresses IP ». (2.8.5) |
| `net_keep_days` | 365 | Panne d'internet – Garder les coupures (jours). 0 = toujours. Au plus les 5 000 coupures les plus récentes sont gardées. (2.8.5) |
| `net_keep_short` | activé | Panne d'internet – Noter aussi les coupures brèves sans message (2.8.5) |
| `net_public_ip` | activé | Panne d'internet – Chercher l'adresse sur internet. Demande à Cloudflare de quelle adresse vient ce PC, uniquement quand on regarde l'aperçu sur le PC ou le téléphone. Rien d'autre n'est envoyé. (2.8.5) |

## Bibliothèque
| Clé | Défaut | Signification |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | activé | ce qui compte comme bibliothèque |
| `include_demos` | désactivé | Démos. Désactivé : aucune démo ne reçoit de temps de jeu, quelle que soit la façon de la lancer. C'est Steam qui dit ce qui est une démo, pas le nom. (4.0.6) |
| `include_unclear` | désactivé | Titres que Steam ne classe pas. Steam ne dit pas si ce sont des démos. Tant que cette option est désactivée, ils ne reçoivent pas de temps de jeu. (4.0.6) |
| `extra_appids` | vide | AppID ajoutés à la main |
| `excluded` | jeux anti-triche | jamais lancés |
| `hidden_games` | `[]` | Jeux masqués (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Masquer dans : `library` = Temps de jeu et succès, `tools` = Statistiques, rapports et outils, `files` = Sauvegardes, captures d’écran et Workshop, `phone` = Applis du téléphone, voix et IA (3.2.2) |
| `hide_running` | off | Afficher un jeu masqué tant qu’il est lancé (3.2.2) |
| `hide_alone` | off | Ne pas faire tourner les jeux masqués ni débloquer leurs succès (3.2.2) |
| `hide_sums` | on | Compter les jeux masqués dans les totaux et la progression (3.2.2) |
| `hide_note` | on | Indiquer sous la liste combien de jeux sont masqués (3.2.2) |
| `auto_refresh_minutes` | 3 | recharger la bibliothèque pendant l'exécution, 0 = non |
| `watch_for_new_games` | activé | veille au lieu de s'arrêter |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | activé / activé / activé | Images des jeux – Afficher les images dans la liste de la bibliothèque / Chercher chez Steam l'image des jeux récents / Combler les manques avec SteamGridDB (1.6.8) |
| `sgdb_key` | vide | Clé SteamGridDB. Gratuit : connectez-vous là-bas avec Steam et copiez la clé de la page API. Elle est enregistrée chiffrée. |
| `pic_sgdb_style` | `any` | Style des images SteamGridDB: `any` = Les mieux notées, tous styles, `alternate` = Autre illustration, `blurred` = Arrière-plan flou, `white_logo` = Logo blanc, `material` = Plat et sobre, `no_logo` = Sans logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | désactivé / désactivé | Autoriser les images humoristiques / Autoriser les images marquées pour adultes |
| `pic_retry_days` | 14 | Rechercher à nouveau les images manquantes après (jours), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | activé / activé / 256 | Python: Charger toutes les images enregistrées en mémoire après le démarrage (recommandé) / Récupérer discrètement chez Steam les images manquantes de toute la bibliothèque (recommandé) / Mémoire pour les images (Mo, 256 recommandé), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | activé | Afficher aussi les images dans la recherche de la boutique et les Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | désactivé / désactivé | Images de toute la boutique Steam / Suspendu par vous (1.7.4) |
| `spic_scope` | `store` | Quelles images: `store` = Toute la boutique (bibliothèque et liste de souhaits d'abord), `library` = Seulement ma bibliothèque, `wishlist` = Seulement ma liste de souhaits (1.7.4) |
| `spic_size` | `normal` | Taille des images: `small` = Petite, 231 x 87 (environ 12 Ko chacune), `normal` = Normale, 460 x 215 (environ 42 Ko chacune, recommandé), `large` = Grande, 920 x 430 (environ 95 Ko chacune) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | activé / activé / activé / activé / activé / activé | Images des jeux / Images des DLC / Images des démos / Images des logiciels / Tout le reste (bandes-son, vidéos, mods, matériel) / Aussi ce qui n'est pas encore sorti (1.7.4) |
| `spic_min_reviews` | 0 | Seulement les jeux avec au moins ce nombre d'évaluations (0 = tous) (1.7.4) |
| `spic_folder` | "" | Où ces images sont conservées (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Place maximale pour ces images (Go, 0 = sans limite) / Toujours laisser libre sur le disque (Go) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Images en même temps (6 recommandé) / Images par seconde au maximum (20 recommandé, ménage les serveurs de Steam) / Limite de débit (Mbit/s, 0 = aucune) (1.7.4) |
| `spic_when` | `always` | Quand charger: `always` = Toujours, en arrière-plan (recommandé), `idle` = Seulement quand l'application ne fait rien d'autre, `window` = Seulement à certaines heures (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | De (heure, 0–23) / À (heure, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | activé / 90 | Mettre en pause pendant que je joue (recommandé) / Chercher les images modifiées après (jours, 0 = jamais) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | activé / activé / activé / activé / activé | Famille Steam (jeux empruntés) (1.6.9) – Lire la famille Steam / Famille (empruntés) / Lister aussi les jeux empruntables jamais joués / Afficher la colonne « Propriétaire » dans la bibliothèque / Lire qui a joué à quel jeu et quand |
| `family_idle` / `family_achievements` | désactivé / désactivé | Faire tourner les jeux empruntés (temps de jeu) / Débloquer les succès des jeux empruntés |
| `family_quiet_days` | 14 | Laisser un jeu tranquille si d'autres y ont joué ces … derniers jours (0 = désactivé) [0–365] |
| `family_min_copies` | 1 | Seulement les jeux possédés au moins … fois par la famille [1–6] |
| `family_max_parallel` | 0 | Jeux empruntés en même temps (0 = pas de limite propre) [0–32] |
| `family_guard_own_days` | 0 | Laisser aussi mes propres jeux partagés tranquilles si d'autres y ont joué ces … derniers jours (0 = désactivé) [0–365] |
| `family_skip_members` | vide | Ne jamais faire tourner les jeux de ces personnes (Noms ou SteamID64, séparés par des virgules) |
| `family_refresh_hours` | 24 | Redemander à Steam après … heures [1–720] |

## Temps de jeu
| Clé | Défaut | Signification |
|---|---|---|
| `skip_above_hours` | 100 | temps cible, 0 = pas de cible |
| `hours_per_game` | 12 | limite par session, 0 = aucune |
| `max_parallel` | 30 | jeux simultanés (1–32) |
| `slot_share` | désactivé | Utiliser les places de succès libres pour le temps de jeu |
| `slot_share_total` | 32 | Places pour les deux modes réunis (1–32) |
| `slot_share_pick` | `most_left` | Quel jeu laisse sa place : `most_left` = Le plus loin de son objectif / `least_left` = Le plus proche de son objectif / `newest` = Démarré en dernier / `longest_run` = En marche depuis le plus longtemps |
| `slot_share_same_game` | activé | Si le jeu en attente tourne déjà, il utilise sa propre place |
| `playlist_active` | `""` | Ce qui tourne (2.0.8): `""` = Toute la bibliothèque / `@paid` = Jeux payants uniquement / `@free` = Jeux gratuits uniquement / `@free_first` = D'abord les jeux gratuits, puis les payants / `@paid_first` = D'abord les jeux payants, puis les gratuits / `@touch` = Lancer chaque jeu quelques minutes (3.0.3) / `id` = Playlists |
| `playlists` | `[]` | Playlists: `name`, `games` (≤ 32), `goal` = `endless` (jusqu'à votre arrêt) / `total` (jusqu'à X h par jeu au total) / `each` (X h par jeu, puis arrêt) / `app` (objectif des paramètres), `hours`, `parallel` (Jeux en même temps (0 = automatique)), `order` = `list` (comme dans cette liste) / `app` (comme choisi au-dessus de la bibliothèque), `excluded` (Lancer aussi les jeux de la liste d'exclusion) |
| `playlist_paid` | `goal: app` | Jeux payants uniquement: `goal`, `hours`, `parallel`, `unsold` (Aussi les jeux que Steam ne vend plus (prix inconnu)) |
| `playlist_split` | `goal: app` | D'abord les jeux gratuits, puis les payants / D'abord les jeux payants, puis les gratuits / Jeux gratuits uniquement: `goal`, `hours`, `parallel`, `fill` (Le tableau du bas peut utiliser les places laissées libres par celui du haut), `unknown` (Jeux sans prix), `family` (Jeux empruntés à la famille) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Lancer chaque jeu quelques minutes: Minutes par jeu, 1–600 (3.0.3) |
| `touch_games` | `all` | Quels jeux: `all` = Tous les jeux ensemble / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minutes en plus, 0–30. Steam compte en minutes entières et avec un peu de retard. Une petite réserve garantit l'objectif. (3.0.3) |
| `touch_parallel` | `0` | Lancer chaque jeu quelques minutes: Jeux en même temps (0 = automatique), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Si vous enregistrez pendant que des jeux tournent: `all` = Arrêter tous les jeux, puis recommencer / `needed` = Relancer seulement les jeux dont la durée change. Pour les réglages avec un bouton Enregistrer. Le temps déjà passé compte dans les deux cas. (3.1.6) |
| `plan_active` | `""` | Quel plan tourne : `id` (3.1.7) |
| `plans` | `[]` | Un plan se compose de blocs qui passent l'un après l'autre. Chaque bloc dit quels jeux, combien de temps et dans quel ordre. `name`, `blocks` : `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Première liste d'une vue: `all` = Tout / `open` = En attente / `done` = Terminés / `skipped` = Ignorés (3.0.3) |
| `list_start_when` | `switch` | Quand la sélectionner: `switch` = À chaque changement de vue / `start` = Seulement au démarrage, puis chaque vue garde sa liste (3.0.3) |
| `list_start_playtime` | `""` | Première liste d'une vue – Temps de jeu: `""` = Comme pour toutes les vues (3.0.3) |
| `list_start_achievements` | `""` | Première liste d'une vue – Succès: `""` = Comme pour toutes les vues / `checked` = Vérifiés (3.0.3) |
| `list_start_free` | `""` | Première liste d'une vue – Paquets gratuits: `""` = Comme pour toutes les vues (3.0.3) |
| `slot_share_resume` | `first` | Reprise des jeux en pause : `first` = en premier, avant tous les autres / `queue` = dans l'ordre normal |
| `slot_share_batch` | 1 | Laisser la place dès que ce nombre de jeux attend |
| `slot_share_wait_minutes` | 60 | … ou après ce nombre de minutes d'attente (0 = jamais) |
| `slot_share_keep_minutes` | 5 | Ne pas interrompre les jeux terminés d'ici (minutes) |
| `slot_share_min_run_minutes` | 0 | Laisser tourner chaque jeu au moins (minutes) |
| `slot_share_return_seconds` | 30 | Rendre la place après (secondes) |
| `slot_share_slow_minutes` | 30 | Le déblocage est dit lent à partir de (minutes par jeu) |
| `slot_share_slow_max` | 0 | Déblocages lents simultanés (0 = pas de limite propre) |
| `playtime_order` | `least_left` | ordre |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0,00 / 0 / `DE` / vide | cible prix par heure |
| `paid_on` | désactivé | Prix payés – Lire l'historique d'achats automatiquement (3.3.0) |
| `paid_days` | 1 | Prix payés – Relire après (jours) [1–30] (3.3.0) |
| `paid_else` | `regular` | Prix payés – Jeux sans achat connu: `regular` = Prendre le prix Steam normal / `current` = Prendre le prix Steam du jour / `none` = Les laisser de côté (3.3.0) |
| `paid_split` | `price` | Prix payés – Plusieurs jeux dans un achat: `price` = Répartir selon les prix normaux / `even` = Répartir à parts égales (3.3.0) |
| `paid_dlc` | désactivé | Prix payés – Ajouter DLC et bandes-son au prix du jeu (3.3.0) |
| `paid_gifts` | activé | Prix payés – Compter les cadeaux offerts comme dépense (3.3.0) |
| `paid_ingame` | activé | Prix payés – Compter les achats en jeu comme dépense (3.3.0) |
| `paid_guard` | activé | Prix payés – La protection de remboursement compte depuis le vrai jour d'achat (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Prix payés – Me prévenir pour: `deadline` = Le délai de remboursement se termine bientôt / `cheaper` = Un jeu encore remboursable a baissé de prix (3.3.0) |
| `paid_tell_days` | 2 | Prix payés – Prévenir (jours avant la fin) [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Prix payés – Prévenir à partir de (% de moins) [1–90] (3.3.0) |
| `paid_desktop` | activé | Prix payés – Message sur ce PC (3.3.0) |
| `paid_phone` | activé | Prix payés – Message sur le téléphone (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | temps pour finir le jeu comme objectif (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | accès à IGDB, colonne de la bibliothèque, jours avant de réinterroger IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | activé / 14 / 2,0 | protection remboursement |
| `licence_check` / `licence_retry_days` | activé / 7 | Laisser de côté les jeux sans licence / Redemander à Steam après (jours) [1–365] (1.7.5) |
| `dlc_check` | activé | Ignorer les succès des DLC absents du compte (2.4.5) |
| `dlc_archived` | activé | Ignorer aussi les succès archivés (2.4.5) |
| `dlc_button` | activé | Afficher « DLC manquants » au-dessus de la liste (2.4.5) |
| `dlc_prices` | activé | Chercher le prix des DLC manquants (2.4.5) |
| `dlc_retry_days` | 7 | Revérifier ces jeux après (jours) (2.4.5) |
| `dlc_click_minutes` | 10 | Revérifier après l'ouverture d'un DLC dans Steam (minutes) (2.4.5) |
| `dlc_price_hours` | 24 | Conserver les prix des DLC manquants (heures) (2.4.5) |
| `achs_on` | activé | Page « Ensembles » dans la fenêtre des succès (2.5.9) |
| `achs_run` | activé | Le mode automatique respecte les objectifs (2.5.9) |
| `achs_goal` | 100 | Objectif par ensemble (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Objectif par ensemble de DLC (%) (2.5.9) |
| `achs_pick` | common | Lesquels d'abord en dessous de 100 %: `common` = Les plus courants d'abord (recommandé), `rare` = Les plus rares d'abord, `order` = Dans l'ordre du jeu, `random` = Au hasard (2.5.9) |
| `achs_sort` | steam | Ordre des ensembles: `steam` = Comme sur Steam, `name` = Par nom, `least` = Les moins avancés d'abord, `most` = Les plus avancés d'abord, `size` = Le plus grand d'abord (2.5.9) |
| `achs_show` | all | Ensembles affichés d'abord: `all` = Tous les ensembles, `open` = À faire, `done` = Objectif atteint, `closed` = Hors de portée (2.5.9) |
| `achs_single` | activé | Aussi pour les jeux à un seul ensemble (2.5.9) |
| `achs_column` | activé | Colonne « Ensemble » dans la liste des succès (2.5.9) |
| `achs_english` | désactivé | Noms des ensembles en anglais (2.5.9) |
| `pause_when_playing` / `pause_ignore` | activé / vide | pause quand vous jouez |
| `limit_watch` | activé | M'avertir quand je lance moi-même un jeu et que toutes les places Steam sont prises (1.9.9) |
| `limit_watch_action` | `room` | Ce qui se passe alors: `tell` = Seulement m'avertir / `room` = M'avertir, et un jeu en idle laisse sa place |
| `limit_watch_pick` | `most_left` | Quel jeu laisse sa place: `most_left` = Le plus loin de son objectif / `least_left` = Le plus proche de son objectif / `newest` = Démarré en dernier / `longest_run` = En marche depuis le plus longtemps |
| `limit_watch_total` | 32 | Complet au-delà de ce nombre de jeux (1–32) |
| `limit_watch_seconds` | 5 | Vérifier toutes les (secondes) |
| `limit_watch_after_seconds` | 0 | Seulement quand mon jeu tourne depuis (secondes) |
| `limit_watch_repeat_minutes` | 0 | Rappeler toutes les (minutes, 0 = une fois par jeu) |
| `limit_watch_desktop` | activé | Notification sur ce PC |
| `limit_watch_phone` | activé | Message dans l'application mobile |
| `limit_watch_room_default` | activé | Le passage unique à `room` (2.1.7) est fait |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | activé / `pause` (`notify`) / `playtime, achievements, cards` | Jeu sur un autre appareil |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Secondes entre deux vérifications / Minutes d'attente après la fin du jeu / Reprendre après ce nombre de minutes sans réponse (0 = continuer d'attendre) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | activé / activé / désactivé / vide | Interroger mes appareils Steam connectés (connexion Steam) / Interroger le profil Steam (clé Web API) / Compter aussi les jeux non Steam (liste des appareils seulement) / Appareils qui ne comptent pas |
| `rank_card` | activé | Afficher le chasseur de classement sur la page des statistiques (1.9.5) |
| `rank_cards_first` | activé | Afficher les cartes de chiffres au-dessus du chasseur de classement (3.0.1) |
| `rank_view` | `all` | Compte à rebours et objectifs pour: `all` = Tout / `paid` = Jeux payants uniquement / `known` = Compte pour Steam (2.4.9) |
| `rank_table` | activé | Afficher le tableau « tout / jeux payants uniquement » (2.4.9) |
| `rank_goal_mode` | `list` | Objectifs: `list` = depuis une liste / `step` = toutes les tant d'heures |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Liste des objectifs. Séparés par des points-virgules, 50k convient. Avec un nom, c'est un rival : Ami = 40k. Les rivaux comptent dans les deux modes. |
| `rank_step_hours` | 2000 | Un objectif toutes les … heures |
| `rank_step_rows` | 5 | Combien en afficher |
| `rank_far_goal` | 100000 | Deuxième objectif à côté, en heures (0–100000000). Un objectif lointain avec son propre compte à rebours, à côté de celui de la prochaine étape. 0 le désactive ; une fois atteint, il disparaît. |
| `rank_stripes` | `rows` | Colorer en alternance la liste des places et des objectifs: `rows` = une ligne sur deux / `columns` = une colonne sur deux / `both` = lignes et colonnes / `off` = pas du tout (3.0.1) |
| `rank_clock` | `seconds` | Compte à rebours: `seconds` = à la seconde / `minutes` = à la minute / `days` = en jours |
| `rank_titles` | activé | Afficher mon titre |
| `rank_decimals` | 3 | Décimales du temps de jeu total (0–20). Pour le grand nombre de la page des statistiques et dans l'app mobile ; les petites cartes restent courtes. Steam ne compte que les minutes, le programme compte en direct tout ce qui est plus fin. Son horloge s'arrête aux nanosecondes : ps, fs et as ne sont que du spectacle. |
| `rank_split` | activé | À partir de 4 décimales, répartir en heures, minutes, secondes, millisecondes, etc. |
| `rank_live_rate` | 10 | Mises à jour par seconde une fois réparti (1–30) |
| `rank_days` | `total` | Convertir en dessous le temps de jeu total en jours: `total` = Jours avec une décimale (730,4 jours) / `split` = Jours, heures, minutes et secondes / `off` = Désactivé |
| `rank_pace` | `auto` | Rythme: `auto` = automatique / `measured` = mesuré par l'application / `two_weeks` = deux dernières semaines selon Steam / `plan` = au mieux (toutes les places, jour et nuit) |
| `rank_window_days` | 7 | Mesurer sur les … derniers jours |
| `rank_min_hours` | 12 | Se fier à la mesure après … heures |
| `rank_history_days` | 0 | Garder l'historique mesuré pendant … jours. 0 = pour toujours. L'historique est un nombre par heure, puis un par jour. |
| `rank_count_free` | activé | Compter les jeux gratuits |
| `rank_count_apps` | activé | Compter les logiciels |
| `rank_count_tools` | activé | Compter les outils (4.0.6) |
| `rank_count_family` | désactivé | Compter les jeux empruntés à la famille |
| `rank_paid_unsold` | désactivé | Compter comme payants les jeux qui ne sont plus vendus (2.4.9) |
| `rank_ladder` | désactivé | Demander ma place à Steam Ladder. Envoie votre identifiant Steam et votre clé à steamladder.com, rien d'autre. Tout ce qui précède marche sans. (2.1.2) |
| `ladder_key` | `""` | Clé Steam Ladder. Vient de votre compte sur steamladder.com. Elle est enregistrée chiffrée. |
| `rank_ladder_area` | `country` | Afficher les rivaux: `country` = de mon pays / `region` = de ma région (3.0.0) / `world` = du monde entier |
| `rank_ladder_minutes` | 10 | Recharger les chiffres de Steam Ladder toutes les … minutes. 0 = seulement avec le bouton. (3.0.0) |
| `rank_ladder_rows` | 5 | Combien de rivaux afficher |
| `rank_ladder_patron` | désactivé | Je suis mécène (Patreon) de Steam Ladder. Steam Ladder actualise alors votre profil de lui-même toutes les heures. L’application ne le déclenche plus, elle charge seulement les chiffres. (4.0.7) |
| `rank_ladder_refresh` | activé | Demander à Steam Ladder de relire mon profil avant l'interrogation. Sinon, votre place peut reposer sur d'anciennes heures. Au plus toutes les 4 heures. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Faire relire mes heures toutes les … heures. À heures fixes, comptées à partir de minuit. 4 = à 0, 4, 8, 12, 16 et 20 h. Si Steam Ladder refuse, l'application réessaie chaque minute. (3.0.0) |
| `rank_places` | activé | Afficher les prochaines places, même loin sous le top 100 (2.9.2) |
| `rank_place_rows` | 5 | Nombre de prochaines places à afficher (2.9.2) |
| `rank_place_step` | 0 | Écart entre les places. 1 = chaque place. 0 = automatique : des nombres ronds adaptés à votre place. (2.9.2) |
| `rank_place_since` | `day` | Comparer ma place avec: `day` = la veille, `week` = il y a une semaine, `month` = il y a un mois, `start` = le tout premier relevé (2.9.2) |
| `party_on` | activé | Fêter quand le temps de jeu total atteint un objectif (3.0.7) |
| `party_goals` | `20000` | Objectifs à fêter. Séparez-les par ; et nommez-les si vous le souhaitez : 20k; Mi-chemin = 50000 (3.0.7) |
| `party_source` | `own` | Fêter: `own` = seulement ces objectifs / `countdown` = les objectifs du compte à rebours / `both` = les deux (3.0.7) |
| `party_view` | `all` | Le total qui compte: `all` = Tout / `paid` = Jeux payants uniquement / `known` = Compte pour Steam (3.0.7) |
| `party_late_days` | 7 | Rattraper une fête jusqu'à … jours plus tard. Pour les objectifs atteints avant que l'app puisse les fêter. 0 = jamais. (3.0.7) |
| `party_show` | `note` | Sur le PC: `note` = un petit message avec un bouton / `open` = l'image tout de suite, si la fenêtre est au premier plan / `off` = rien, seulement une ligne dans les statistiques (3.0.7) |
| `party_animate` | activé | Laisser tomber quelques confettis (3.0.7) |
| `party_wait_play` | activé | Attendre pendant que je joue (3.0.7) |
| `party_quiet` | activé | Attendre pendant les heures calmes (3.0.7) |
| `party_quiet_from` | 22 | Calme à partir de (heure) (3.0.7) |
| `party_quiet_to` | 8 | Calme jusqu'à (heure) (3.0.7) |
| `party_phone` | activé | Prévenir aussi l'app mobile (3.0.7) |
| `party_humor` | activé | Une phrase pince-sans-rire sous le nombre (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = large (1920 × 1080) / `square` = carré (1080 × 1080) / `story` = vertical (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Couleurs: `auto` = comme la fenêtre / `dark` = sombre / `light` = clair (3.0.7) |
| `party_pic_name` | – | Nom sur l'image. Laissez vide pour une image sans nom. (3.0.7) |
| `party_pic_date` | activé | Date sur l'image (3.0.7) |
| `party_pic_days` | activé | Jours sans interruption sur l'image (3.0.7) |
| `party_pic_games` | activé | Nombre de jeux sur l'image (3.0.7) |

## Succès
| Clé | Défaut | Signification |
|---|---|---|
| `achievements_max_parallel` | 1 | jeux simultanés |
| `achievements_max` | 0 | max par jeu, 0 = tous |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pause entre succès |
| `achievements_natural` | désactivé | les courants d'abord |
| `ach_pace_mode` | `manual` | Ordre et pauses: `manual` = Manuel (pause en secondes) / `global` = D'après les taux de déblocage mondiaux / `friend` = Comme le profil public d'un ami |
| `ach_pace_basis` | `game` | Durée définie en `game` = heures par jeu / `achievement` = minutes moyennes par succès |
| `ach_pace_hours` | 10 | Heures pour tous les succès d'un jeu |
| `ach_pace_minutes` | 15 | Minutes par succès (moyenne) |
| `ach_pace_even_share` | 25 | Part du temps répartie également (%) |
| `ach_pace_jitter` | 30 | Variation aléatoire de chaque pause (± %) |
| `ach_pace_min_gap_seconds` | 20 | Pause la plus courte (secondes) |
| `ach_pace_max_gap_minutes` | 180 | Pause la plus longue (minutes, 0 = sans limite) |
| `ach_pace_first_delay_minutes` | 5 | Attente avant le premier succès (minutes) |
| `ach_pace_friend` | – | Ami (SteamID64, lien du profil ou nom personnalisé) |
| `ach_pace_friend_speed` | 1 | Vitesse (2 = deux fois plus vite que l'ami) |
| `ach_pace_missing` | `global` | Succès que l'ami n'a pas: `global` = débloquer ensuite selon le taux mondial / `blend` = débloquer entre les autres, là où le taux mondial convient / `skip` = les laisser verrouillés |
| `ach_pace_fallback` | `global` | Si le profil ne montre rien pour un jeu: `global` = utiliser les taux mondiaux / `skip` = ne pas toucher au jeu |
| `ach_pace_more` | – | Autres profils (séparés par des virgules) (2.5.4) |
| `ach_pace_pick` | `first` | Avec plusieurs profils: `first` = prendre le premier qui convient / `most` = prendre celui qui a le plus de succès (2.5.4) |
| `ach_pace_take` | `both` | Reprendre du profil: `both` = l'ordre et les pauses / `order` = seulement l'ordre (2.5.4) |
| `ach_pace_stretch` | `speed` | Durée d'un jeu: `speed` = comme dans le profil, modifiée par la vitesse / `total` = étirer ou réduire à la durée réglée ci-dessous (2.5.4) |
| `ach_pace_min_cover` | 20 | Succès datés que le profil doit avoir (%, 0 = peu importe) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Ignorer un profil si davantage sont arrivés d'un coup (%, 100 = jamais) (2.5.4) |
| `ach_pace_keep_days` | 30 | Garder les modèles (jours, 0 = demander à Steam à chaque fois) (2.5.4) |
| `ach_pace_night` | désactivé | Ne rien débloquer la nuit (2.5.4) |
| `ach_pace_night_from` | 23 | Calme à partir de (heure) (2.5.4) |
| `ach_pace_night_to` | 7 | Calme jusqu'à (heure) (2.5.4) |
| `ach_pace_night_spread` | 45 | Reprendre au hasard jusqu'à … minutes après la nuit (2.5.4) |
| `ach_pace_games` | – | Profil propre à ce jeu (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100 % les plus rapides : ordre (`effort`, `rarest`, `open`, `progress`, `hours`), nombre maximal de succès ouverts, taux minimal, progression minimale, jeux à écarter, poids des succès rares |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Durée de validité des taux mondiaux, jeux lus en même temps, pause entre deux requêtes |
| `ach_guide_*` | `steam` | Recherche de guides : site (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), adresse personnelle, mots en plus, expression exacte, ordre sur Steam |
| `ach_chart_*` | 90, `day`, `auto` | Graphique : période en jours (0 = tout), barre par `day`/`week`/`month`/`year`, source, échelle logarithmique, total cumulé |
| `ach_count_library` | activé | compter tous les succès de la bibliothèque |
| `ach_count_steam` | activé | compter comme le profil Steam (1.0.9) |
| `ach_table_on` | activé | Afficher le tableau « bibliothèque, paquets gratuits, tout Steam » dans l'onglet Succès (2.2.1) |
| `ach_table_games` | activé | Colonne avec le nombre de jeux (2.2.1) |
| `ach_table_have` | activé | Colonne avec ce que tu as déjà (2.2.1) |
| `ach_table_gone` | désactivé | Compter aussi les jeux qui ne sont plus en vente (2.2.1) |
| `ach_table_only_games` | désactivé | « Tous les jeux sur Steam » : seulement de vrais jeux, sans démos ni logiciels (2.2.1) |
| `perfect_on` | `true` | Surveiller les jeux à 100 % (3.2.0) |
| `perfect_hours` | `12` | Vérifier toutes les (heures) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Me prévenir pour : `new` De nouveaux succès ont été ajoutés / `gone` Des succès ont été réinitialisés / `back` Un jeu est de nouveau à 100 % (3.2.0) |
| `perfect_min` | `1` | Prévenir à partir de ce nombre de nouveaux succès (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Quand le mode succès débloque les nouveaux : `run` À sa prochaine exécution / `wait` Seulement après quelques jours / `hand` Seulement quand je le demande (3.2.0) |
| `perfect_wait_days` | `7` | Attendre ce nombre de jours (1–90) (3.2.0) |
| `perfect_family` | `false` | Aussi les jeux empruntés à la famille Steam (3.2.0) |
| `perfect_keep_days` | `365` | Garder dans la liste les jeux revenus à 100 % (jours) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Message sur ce PC (3.2.0) |
| `perfect_phone` | `true` | Message sur le téléphone (3.2.0) |
| `catalog_cache` | désactivé | mettre en cache les réponses pour chaque application Steam, pas seulement votre bibliothèque (1.1.9) |
| `cache_dir` | vide | dossier dédié à tous les caches ; vide = `<dossier de données>\cache` (1.1.9) |
| `log_dir` | vide | dossier propre aux journaux ; vide = dossier de données (1.8.3) |
| `move_compare` | `content` | comparaison d'une copie déplacée : `content` (contenu) ou `size` (taille) (1.8.3) |
| `move_originals` | `delete` | originaux après un déplacement : `delete` (supprimer) ou `keep` (garder) (1.8.3) |
| `connect_settings` | `old` | quels paramètres comptent quand on connecte un ancien dossier : `old` (ceux du dossier) ou `new` (ceux de ce PC) (2.1.5) |
| `achievements_order` | `progress` | ordre |

## Free Packages
| Clé | Défaut | Signification |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | oui/non/oui/oui/non/non | types |
| `free_only_achievements` / `free_only_trading_cards` | activé / désactivé | caractéristiques |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | activé | vérifications avant récupération |
| `free_only_wishlist` / `free_only_promos` | désactivé | restreindre |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | activé / activé / activé / désactivé | Fenêtre 🔄 Recharger : ce qui est effacé (dernier choix mémorisé) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | limite d'activations de Steam |
| `free_random_checks` | 2 | paquets au hasard qui décident après un refus, 0 = jusqu’à ce qu’un passe |
| `free_request_delay` | 1,5 | secondes entre requêtes |
| `free_include_playtests` / `free_playtest_request` | désactivé / désactivé | playtests comme type ; demander l'accès aux fermés |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / désactivé / activé | évaluation minimale en %, nombre minimal d'avis, garder les titres sans avis, utiliser l'évaluation du jeu de base |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | ID de tags Steam voulus / non voulus ; `any` (un) ou `all` (tous) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / désactivé / activé | numéros de langue Steam ; `any` ou `all`, seulement avec doublage complet, garder les titres sans données |
| `free_pause_when_playing` / `free_pause_resume_minutes` | activé / 0 | pause pendant que vous jouez ; minutes supplémentaires après la fermeture du jeu |
| `free_watch_hours` / `free_watch_claim` | 0 / activé | veilleur |
| `free_live` / `free_live_minutes` | activé / 5 | lire la liste des changements de Steam ; minutes entre deux lectures (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | ce qui passe en tête / ce qui est signalé : `all`, `timed` (seulement avec une date de fin), `off` |
| `free_live_claim` | désactivé | ajouter les trouvailles aussitôt, même si Free Packages est arrêté |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | activé / 6 / 30 | retenir les paquets pas encore sortis ; les revoir toutes les … heures ; oublier une trouvaille après … jours |
| `free_live_catalog` | activé | écrire les jeux modifiés dans le catalogue Steam (nécessite `catalog_cache`) |
| `free_dlc` | activé | Chercher les DLC gratuits de chaque jeu (2.4.6) |
| `free_dlc_own` | activé | Aussi pour les jeux déjà possédés (2.4.6) |
| `free_dlc_first` | new | En tête de la file: `new` = DLC des jeux tout juste ajoutés, `all` = Tous les DLC gratuits, `off` = Aucun, garder l'ordre de la liste (2.4.6) |
| `free_dlc_claim` | new | Ajouter sans « Démarrer »: `new` = Juste après l'ajout de leur jeu, `all` = Tous, `off` = Jamais, seulement quand Free Packages tourne (2.4.6) |
| `free_dlc_always` | activé | Même si les DLC sont désactivés plus haut (2.4.6) |
| `free_dlc_steam` | désactivé | Ouvrir dans Steam les DLC que seul Steam peut ajouter (2.4.6) |
| `free_dlc_tell` | activé | Me prévenir quand il y en a (2.4.6) |
| `free_dlc_days` | 14 | Revérifier un jeu après (jours) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pause entre deux requêtes (ms) (2.4.6) |
| `pipeline_loop` | activé | boucle continue : paquets suivants après l’attente (les autres étapes de la pipeline ont été supprimées en 1.0.5) |

## Outils
| Clé | Défaut | Signification |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | cartes à collectionner |
| `cards_order` | fewest_drops | Ordre: `fewest_drops` moins de cartes à obtenir d'abord, `most_drops` plus de cartes à obtenir d'abord, `least_played` moins joués d'abord, `most_played` plus joués d'abord, `name` par nom, `appid` par AppID, `random` aléatoire (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Échauffement : lancer d'abord ensemble les jeux sous ce nombre d'heures (0 = désactivé) / Jeux simultanés pendant l'échauffement (1.6.1) |
| `cards_mode` | `sweep` | Cartes à échanger – Méthode: `sweep` = D'une traite (recommandé) / `all` = Tous en même temps / `own` = Mes propres valeurs (3.0.4) |
| `cards_sweep_hours` | 3.0 | Cartes à échanger – Heures nécessaires avant les cartes (3.0.4) |
| `cards_quick_minutes` | 5 | Cartes à échanger – Chercher de nouvelles cartes toutes les (minutes) (3.0.4) |
| `cards_skip_hours` | 6.0 | Cartes à échanger – Heures sans carte avant de passer aux autres (3.0.4) |
| `cards_hold_others` | activé | Cartes à échanger – Mettre Temps de jeu et Succès en pause pendant ce temps (3.0.4) |
| `cards_tell` | `card` | Cartes à échanger – Message sur le téléphone: `card` = à chaque carte / `game` = à chaque jeu terminé / `end` = seulement à la fin / `off` = jamais (3.0.4) |
| `cw_on` | désactivé | Veille des cartes – Chercher les cartes restantes automatiquement (3.3.1) |
| `cw_hours` | 12 | Veille des cartes – Vérifier toutes les (heures) [1–168] (3.3.1) |
| `cw_do` | `start` | Veille des cartes – Quand il reste des cartes: `start` = Les récupérer / `tell` = Seulement me prévenir (3.3.1) |
| `cw_which` | `all` | Veille des cartes – Quelles cartes comptent: `all` = Toutes les cartes restantes / `new` = Seulement celles ajoutées depuis la dernière vérification (3.3.1) |
| `cw_only` | désactivé | Veille des cartes – Ne parcourir que les jeux avec de nouvelles cartes (3.3.1) |
| `cw_min` | 1 | Veille des cartes – Ne démarrer qu'à partir de ce nombre de cartes [1–100] (3.3.1) |
| `cw_busy` | `now` | Veille des cartes – Si temps de jeu ou succès sont en cours: `now` = Démarrer quand même les cartes / `wait` = Attendre qu'ils soient terminés (3.3.1) |
| `cw_refund` | activé | Veille des cartes – Ne pas toucher aux jeux encore remboursables (3.3.1) |
| `cw_desktop` | activé | Veille des cartes – Message sur ce PC (3.3.1) |
| `cw_phone` | activé | Veille des cartes – Message sur le téléphone (3.3.1) |
| `market_sell_enabled` | off | Autoriser la vente (toujours avec aperçu et question) (1.6.1) |
| `market_strategy` | lowest | Règle de prix: `lowest` comme l'offre la moins chère, `undercut` juste sous l'offre la moins chère, `median` médiane des ventes récentes, `higher` le plus élevé entre offre et médiane (1.6.1) |
| `market_undercut` | 1 | Passer sous l'offre de (centimes) (1.6.1) |
| `market_adjust_percent` | 0 | Augmenter ou baisser le prix (%) (1.6.1) |
| `market_min_price` | 0.05 | Prix minimum payé par l'acheteur (1.6.1) |
| `market_review_above` | 2 | Au-dessus de ce prix, un seul à la fois (0 = désactivé) (1.6.1) |
| `market_keep_copies` | 1 | Exemplaires de chaque objet à garder (1.6.1) |
| `market_keep_foil` | on | Ne jamais vendre les cartes brillantes (1.6.1) |
| `market_kinds` | card | « Suggérer » choisit: `card` Carte, `foil` Carte brillante, `booster` Paquet booster, `background` Arrière-plan, `emoticon` Émoticône, `gems` Gemmes, `other` Autre (1.6.1) |
| `market_exclude` | "" | Ne jamais vendre les objets de ces jeux (AppID) (1.6.1) |
| `market_daily_items` | 50 | Pièces par jour au maximum (0 = sans limite) (1.6.1) |
| `market_daily_value` | 0 | Montant par jour au maximum (0 = sans limite) (1.6.1) |
| `market_price_pause` | 4 | Pause entre les prix (secondes) (1.6.1) |
| `market_sell_pause` | 10 | Pause entre les ventes (secondes) (1.6.1) |
| `market_sell_block` | 0 | Pause plus longue après ce nombre d'objets (0 = jamais) (3.2.5) |
| `market_sell_rest` | 5 | Durée de cette pause (minutes) (3.2.5) |
| `market_sell_waiting` | 0 | Attendre tant que ce nombre d'offres n'est pas confirmé (0 = ne pas vérifier) (3.2.5) |
| `market_sell_order` | `list` | Ordre de la vente : `list` = comme dans la liste, `dear` = le plus cher d'abord, `cheap` = le moins cher d'abord, `game` = jeu par jeu (3.2.5) |
| `market_backoff_minutes` | 5 | Attente après « trop de requêtes » (minutes) (1.6.1) |
| `market_price_hours` | 12 | Utiliser un prix pendant (heures) (1.6.1) |
| `market_currency` | 3 | Devise tant que le porte-monnaie est inconnu (1.6.1) |
| `market_destroy_enabled` | off | Autoriser gemmes, badges et boosters (irréversible) (1.6.1) |
| `market_orders_with_prices` | off | « Obtenir les prix » demande aussi la meilleure offre d’achat (1.8.9) |
| `market_order_min_percent` | 70 | Vendre à une offre d’achat seulement à partir de cette part de l’offre la moins chère (%, 0 = toujours) (1.8.9) |
| `market_order_levels` | 1 | Nombre de paliers de prix des offres d’achat utilisés (1.8.9) |
| `market_reprice_raise` | on | Les nouveaux prix peuvent aussi être plus élevés (1.8.9) |
| `market_reprice_max_drop` | 50 | Ne jamais baisser un prix de plus de (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Ignorer les changements de prix plus petits (centimes) (1.8.9) |
| `market_reprice_min_days` | 0 | Seulement les annonces datant d’au moins (jours) (1.8.9) |
| `market_booster_keep` | 0 | Boosters de chaque jeu qui restent fermés (1.8.9) |
| `market_booster_gems_keep` | 0 | Gemmes à conserver (1.8.9) |
| `market_booster_untradable` | off | Utiliser aussi les gemmes qui donnent un booster non échangeable (1.8.9) |
| `market_booster_max` | 10 | Boosters créés en une fois au maximum (0 = sans limite) (1.8.9) |
| `market_trade_bot` | on | Afficher les cartes manquantes chez le bot d'échange (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | La liste des badges montre: `all` tous les badges, `some` seulement avec des cartes chez le bot, `complete` seulement si le bot a toutes les cartes manquantes (1.9.1) |
| `market_trade_max_missing` | 0 | Avec ce filtre : cartes manquantes au maximum (0 = peu importe) (1.9.1) |
| `market_trade_max_credits` | 0 | Avec ce filtre : crédits par carte au maximum (0 = peu importe) (1.9.1) |
| `market_trade_auto` | off | Consulter le bot d'échange à chaque chargement des badges (1.9.1) |
| `market_trade_details` | on | « Cartes manquantes » lit aussi la page du jeu chez le bot (1.9.1) |
| `market_trade_hours` | 6 | Utiliser le stock du bot pendant (heures) (1.9.1) |
| `inventory_filter` | {} | Filtres (1.9.3) |
| `inventory_protect` | [] | Protéger / libérer (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | « Tout vendre » comprend (1.9.3) |
| `inventory_keep_copies` | 0 | Exemplaires de chaque objet à garder (1.9.3) |
| `inventory_keep_foil` | off | Ne jamais vendre les cartes brillantes (1.9.3) |
| `inventory_min_price` | 0.03 | Prix minimum payé par l'acheteur (1.9.3) |
| `inventory_review_above` | 2.0 | Au-dessus de ce prix, un seul à la fois (0 = désactivé) (1.9.3) |
| `inventory_daily_items` | 0 | Pièces par jour au maximum (0 = sans limite) (1.9.3) |
| `inventory_daily_value` | 0.0 | Montant par jour au maximum (0 = sans limite) (1.9.3) |
| `inventory_fresh_hours` | 6 | Avant une vente, redemander les prix plus vieux que (heures) (1.9.3) |
| `inventory_autoload` | on | Charger l'inventaire à l'ouverture de cette page (1.9.3) |
| `inventory_autoprice` | off | Demander les prix juste après le chargement (1.9.3) |
| `inventory_skip_games` | "" | Ne pas charger les inventaires de ces jeux (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pause entre deux inventaires (secondes) (1.9.3) |
| `inventory_double` | market | Double-clic (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Colonnes (1.9.3) |
| `inventory_old_prices` | on | Continuer à montrer les anciens prix (en gris) jusqu'aux nouveaux (2.3.8) |
| `inventory_worth` | on | Noter une fois par jour la valeur de l'inventaire (2.3.8) |
| `inventory_history_auto` | off | Charger l'historique avec les prix (une question de plus par objet) (2.3.8) |
| `inventory_update_days` | 1 | Mes objets (contenu et prix) (2.4.4) |
| `inventory_history_hours` | 168 | Redemander un historique après (heures) (2.3.8) |
| `inventory_history_days` | 0 | Jours d'historique à garder par objet (0 = tout) (2.3.8) |
| `inventory_log_keep` | off | Durée de conservation (2.4.0) |
| `inventory_log_own_days` | 60 | Nombre de jours au choix (les entrées plus anciennes sont supprimées) (2.4.0) |
| `inventory_log_counts` | on | Noter quand la quantité change (2.4.0) |
| `inventory_log_prices` | on | Noter quand le prix change (2.4.0) |
| `inventory_log_step` | change | Finesse du suivi des prix (2.4.0) |
| `inventory_log_auto_hours` | 24 | Lire l'inventaire tout seul toutes les … heures (0 = seulement avec Charger) (2.4.0) |
| `inventory_log_auto_prices` | off | Demander aussi les prix à ce moment (une question par objet) (2.4.0) |
| `inventory_log_items` | {} | Garder cet objet (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alerte promo |
| `wp_scope` | `all` | Liste de souhaits et alerte bonnes affaires – Me prévenir pour: `all` = tous les jeux de la liste / `own` = seulement les jeux avec leur propre prix souhaité (3.3.3) |
| `wp_low` | `off` | Liste de souhaits et alerte bonnes affaires – Tous les jeux : aussi au prix le plus bas: `off` = non / `match` = quand il est atteint / `new` = seulement quand il est battu (3.3.3) |
| `wp_ends` | 0 | Liste de souhaits et alerte bonnes affaires – Rappeler … heures avant la fin d'une offre (0 = non) [0–168] (3.3.3) |
| `wp_desktop` | activé | Liste de souhaits et alerte bonnes affaires – Message sur ce PC (3.3.3) |
| `wp_phone` | activé | Liste de souhaits et alerte bonnes affaires – Message sur le téléphone (3.3.3) |
| `savegame_dir` / `savegame_keep` | dossier de données / 10 | sauvegardes de jeu |
| `asv_on` | désactivé | Sauvegarder les parties automatiquement – Sauvegarder après avoir joué (3.3.4) |
| `asv_keep` | 5 | Sauvegarder les parties automatiquement – Copies automatiques par jeu (0 = toutes) [0–999] (3.3.4) |
| `asv_scope` | `all` | Sauvegarder les parties automatiquement – Quels jeux: `all` = Tous ceux auxquels je joue / `only` = Seulement ceux de la liste / `except` = Tous sauf ceux de la liste (3.3.4) |
| `asv_games` | `[]` | Sauvegarder les parties automatiquement – Liste des jeux (AppID) (3.3.4) |
| `asv_wait` | 20 | Sauvegarder les parties automatiquement – Secondes d'attente après la fin du jeu [5–600] (3.3.4) |
| `asv_start` | désactivé | Sauvegarder les parties automatiquement – Sauvegarder aussi au démarrage d'un jeu (3.3.4) |
| `asv_every` | 0 | Sauvegarder les parties automatiquement – Aussi en cours de jeu, toutes les … minutes (0 = non) [0–240] (3.3.4) |
| `asv_min` | 0 | Sauvegarder les parties automatiquement – Seulement après au moins … minutes de jeu [0–120] (3.3.4) |
| `asv_days` | 0 | Sauvegarder les parties automatiquement – Supprimer les copies automatiques après … jours (0 = jamais) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Sauvegarder les parties automatiquement – Ignorer les jeux dont les sauvegardes dépassent … Mo [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Sauvegarder les parties automatiquement – Espace pour toutes les copies automatiques en Mo (0 = sans limite) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Sauvegarder les parties automatiquement – Messages sur les copies automatiques: `trouble` = Seulement en cas de problème / `all` = Après chaque copie / `none` = Jamais (3.3.4) |
| `asv_desktop` | activé | Sauvegarder les parties automatiquement – Message sur ce PC (3.3.4) |
| `asv_phone` | activé | Sauvegarder les parties automatiquement – Message sur le téléphone (3.3.4) |
| `lv_on` | désactivé | Niveau Steam – Vérifier mon niveau régulièrement (3.3.5) |
| `lv_hours` | 12 | Niveau Steam – Vérifier toutes les (heures) [1–168] (3.3.5) |
| `lv_goal` | `next` | Niveau Steam – Objectif: `next` = Le niveau suivant / `ten` = La prochaine dizaine (nouvelle vitrine) / `own` = Un niveau à moi (3.3.5) |
| `lv_own` | 100 | Niveau Steam – Mon objectif : niveau [1–5000] (3.3.5) |
| `lv_badge` | 5 | Niveau Steam – Fabriquer les badges jusqu'à ce niveau [1–5] (3.3.5) |
| `lv_foil` | désactivé | Niveau Steam – Aussi les badges brillants (chers) (3.3.5) |
| `lv_skip_drops` | activé | Niveau Steam – Écarter les jeux qui donnent encore des cartes gratuites (3.3.5) |
| `lv_step` | 0 | Niveau Steam – Maximum pour un niveau de badge (0 = sans limite) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Niveau Steam – Maximum au total (0 = sans limite) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Niveau Steam – Calculer autant de séries à la fois [1–200] (3.3.5) |
| `lv_tell` | `up` | Niveau Steam – Me prévenir: `up` = À chaque nouveau niveau / `goal` = Seulement quand mon objectif est atteint / `none` = Jamais (3.3.5) |
| `lv_desktop` | activé | Niveau Steam – Message sur ce PC (3.3.5) |
| `lv_phone` | activé | Niveau Steam – Message sur le téléphone (3.3.5) |
| `sc_on` | désactivé | Contrôle de Steam – Contrôler Steam régulièrement (3.3.7) |
| `sc_tell` | `changed` | Contrôle de Steam – Me prévenir pour: `changed` = Seulement si Steam a changé quelque chose / `all` = Aussi si la connexion expire, si la clé est fausse ou en cas de panne / `none` = Jamais (3.3.7) |
| `sc_hours` | 24 | Contrôle de Steam – Vérifier toutes les (heures) [1–336] (3.3.7) |
| `sc_sure` | 2 | Contrôle de Steam – Signaler seulement après ce nombre de contrôles de suite [1–5] (3.3.7) |
| `sc_well` | activé | Contrôle de Steam – Dire aussi quand cela refonctionne (3.3.7) |
| `sc_pause` | 1 | Contrôle de Steam – Pause entre deux questions (secondes) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Contrôle de Steam – Une réponse est lente à partir de (secondes, 0 = jamais) [0–60] (3.3.7) |
| `sc_probes` | `all` | Contrôle de Steam – Questions à poser à Steam: `price` = Prix de la boutique / `dlcs` = DLC d'un jeu (3.4.9) / `details` = Détails d'un jeu / `page` = Page boutique d'un jeu / `search` = Recherche de jeux gratuits / `tags` = Noms des tags / `rare` = Rareté des succès / `sets` = Liste des succès et ses ensembles / `news` = Actualités d'un jeu / `players` = Combien jouent à un jeu (3.5.2) / `mods` = Versions des mods du Workshop (3.5.9) / `servers` = Liste des serveurs Steam / `market` = Prix du marché / `library` = Vos jeux et leurs heures / `counts` = Vos succès par jeu / `trophies` = La rareté de vos succès (3.4.3) / `level` = Votre niveau et vos badges / `profile` = Votre profil / `wishes` = Votre liste de souhaits / `friends` = Votre liste d'amis / `owned` = Ce que possède votre compte / `licences` = Vos licences / `history` = Votre historique d'achats / `cloud` = Fichiers dans le Steam Cloud (3.5.3) / `badges` = Votre page de badges et de cartes / `inventory` = Votre inventaire / `wallet` = Devise et frais de votre portefeuille / `listings` = Vos offres sur le marché / `boosters` = Page de création de paquets / `family` = Votre famille Steam / `devices` = Appareils connectés à Steam (3.3.7) |
| `sc_desktop` | activé | Contrôle de Steam – Message sur ce PC (3.3.7) |
| `sc_phone` | activé | Contrôle de Steam – Message sur le téléphone (3.3.7) |
| `ssg_on` | désactivé | Copier les captures automatiquement – Copier les nouvelles captures tout seul (3.3.8) |
| `ssg_dir` | `""` | Copier les captures automatiquement – Dossier des copies. Vide = « Steam-Screenshots » dans tes images. Si tu choisis un dossier synchronisé par ton cloud, par exemple Proton Drive ou OneDrive, les images y arrivent toutes seules. (3.3.8) |
| `ssg_layout` | `game` | Copier les captures automatiquement – Classement des copies: `game` = Un dossier par jeu / `game_year` = Jeu, puis année / `year_game` = Année, puis jeu / `month` = Un dossier par mois / `flat` = Tout dans un seul dossier (3.3.8) |
| `ssg_scope` | `all` | Copier les captures automatiquement – Quels jeux: `all` = Tous ceux auxquels je joue / `only` = Seulement ceux de la liste / `except` = Tous sauf ceux de la liste (3.3.8) |
| `ssg_games` | `[]` | Copier les captures automatiquement – Liste des jeux (AppID) (3.3.8) |
| `ssg_play` | activé | Copier les captures automatiquement – Vérifier quand j'arrête un jeu (3.3.8) |
| `ssg_wait` | 10 | Copier les captures automatiquement – Secondes d'attente après la fin du jeu [5–600] (3.3.8) |
| `ssg_every` | 60 | Copier les captures automatiquement – Vérifier aussi toutes les … minutes (0 = non) [0–1440] (3.3.8) |
| `ssg_start` | activé | Copier les captures automatiquement – Vérifier aussi après le démarrage du programme (3.3.8) |
| `ssg_past` | activé | Copier les captures automatiquement – Copier aussi les images plus anciennes (3.3.8) |
| `ssg_readable` | activé | Copier les captures automatiquement – Nommer les fichiers d'après le jeu et la date (3.3.8) |
| `ssg_hidden` | désactivé | Copier les captures automatiquement – Copier aussi les images des jeux masqués (3.3.8) |
| `ssg_accounts` | désactivé | Copier les captures automatiquement – Les images de tous les comptes Steam de ce PC (3.3.8) |
| `ssg_free_mb` | 1000 | Copier les captures automatiquement – Laisser au moins … Mo libres sur le disque (0 = ne pas vérifier) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Copier les captures automatiquement – Messages sur les captures copiées: `trouble` = Seulement en cas de problème / `all` = Chaque fois que quelque chose a été copié / `none` = Jamais (3.3.8) |
| `ssg_desktop` | activé | Copier les captures automatiquement – Message sur ce PC (3.3.8) |
| `ssg_phone` | activé | Copier les captures automatiquement – Message sur le téléphone (3.3.8) |
| `room_on` | désactivé | Libérer de la place sur les disques pleins – Surveiller les disques et me prévenir quand l'un est presque plein (3.4.0) |
| `room_mode` | `gb` | Libérer de la place sur les disques pleins – Un disque est presque plein: `gb` = sous un nombre de Go / `percent` = sous une part du disque (3.4.0) |
| `room_gb` | 50 | Libérer de la place sur les disques pleins – Prévenir sous … Go libres [1–100000] (3.4.0) |
| `room_percent` | 10 | Libérer de la place sur les disques pleins – Prévenir sous … % libres [1–90] (3.4.0) |
| `room_goal` | 100 | Libérer de la place sur les disques pleins – Nombre de Go libres à atteindre [1–100000]. Le programme ne marque que le nombre de jeux nécessaire. Sur les petits disques, il demande 90 % au maximum. (3.4.0) |
| `room_order` | `mix` | Libérer de la place sur les disques pleins – Proposer d'abord: `mix` = Gros et plus joués depuis longtemps / `old` = Plus joués depuis le plus longtemps / `size` = Les plus gros / `hours` = Ceux avec le moins d'heures jouées (3.4.0) |
| `room_real` | activé | Libérer de la place sur les disques pleins – Retirer d'abord mon idle. Seuls les passages notés par ce programme peuvent être retirés. Sans cette option, un jeu en idle hier compte comme joué hier. (3.4.0) |
| `room_rest` | 90 | Libérer de la place sur les disques pleins – Garder les jeux vraiment joués ces … derniers jours (0 = peu importe) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Libérer de la place sur les disques pleins – Garder les jeux jamais essayés … jours après installation ou mise à jour [0–365] (3.4.0) |
| `room_hours` | 0 | Libérer de la place sur les disques pleins – Garder les jeux à partir de … heures jouées (0 = peu importe) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Libérer de la place sur les disques pleins – Ne pas proposer les jeux de moins de … Mo [0–1000000] (3.4.0) |
| `room_leftovers` | activé | Libérer de la place sur les disques pleins – Compter d'abord ce que Steam a oublié. Cache de shaders, fichiers du Workshop et téléchargements de jeux désinstallés. L'onglet des restes les met à la corbeille, et moins de jeux doivent partir. (3.4.0) |
| `room_never` | `[]` | Libérer de la place sur les disques pleins – Ne jamais proposer ces jeux. AppID séparés par des virgules. La liste dans la fenêtre et l'app mobile ont un bouton pour cela. (3.4.0) |
| `room_skip` | `""` | Libérer de la place sur les disques pleins – Laisser ces disques tranquilles. Par exemple D: ou /media/games, plusieurs séparés par des points-virgules. (3.4.0) |
| `room_every` | 60 | Libérer de la place sur les disques pleins – Vérifier toutes les … minutes [5–1440] (3.4.0) |
| `room_again` | 7 | Libérer de la place sur les disques pleins – Rappeler après … jours (0 = une seule fois) [0–365] (3.4.0) |
| `room_desktop` | activé | Libérer de la place sur les disques pleins – Message sur ce PC (3.4.0) |
| `room_phone` | activé | Libérer de la place sur les disques pleins – Message sur le téléphone (3.4.0) |
| `diary_on` | activé | Journal de jeu – Tenir le journal (3.4.1) |
| `diary_min` | 3 | Journal de jeu – Les sessions plus courtes ne comptent pas (minutes) [0–120] (3.4.1) |
| `diary_gap` | 10 | Journal de jeu – Une pause jusqu'à … minutes reste la même session [0–240]. Pour un redémarrage ou un plantage. La pause elle-même n'est pas comptée. (3.4.1) |
| `diary_break` | 0 | Journal de jeu – Me rappeler une pause après … minutes (0 = jamais) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Journal de jeu – Me prévenir quand j'ai joué … minutes dans la journée (0 = jamais) [0–1440] (3.4.1) |
| `diary_report` | `none` | Journal de jeu – Envoyer un résumé: `none` = Jamais / `week` = Chaque semaine, le lundi / `month` = Chaque mois, le premier (3.4.1) |
| `diary_max` | 24 | Journal de jeu – Les sessions plus longues ne comptent pas (heures) [0–168]. Quelqu'un a oublié de fermer le jeu. 0 = chaque session compte. (3.4.1) |
| `diary_day` | 0 | Journal de jeu – Une journée commence à … heures [0–12]. Avec 5, une nuit de jeu jusqu'à quatre heures appartient à la veille. (3.4.1) |
| `diary_never` | `[]` | Journal de jeu – Pas dans le journal. AppID séparés par des virgules : par exemple des logiciels Steam qui tournent toute la journée. (3.4.1) |
| `diary_keep` | 0 | Journal de jeu – Oublier les sessions après … jours [0–36500]. 0 = les garder pour toujours. Ce qui est oublié ne peut pas revenir. (3.4.1) |
| `diary_break_again` | 30 | Journal de jeu – … et encore toutes les … minutes (0 = une seule fois) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Journal de jeu – Résumé pas avant … heures [0–23] (3.4.1) |
| `diary_desktop` | activé | Journal de jeu – Message sur ce PC (3.4.1) |
| `diary_phone` | activé | Journal de jeu – Message sur le téléphone (3.4.1) |
| `trophy_own` | désactivé | Vitrine à trophées – Seulement les jeux sans l'aide de ce programme. Écarte chaque jeu où le mode succès a déjà tourné ou qu'il a terminé, pour autant que le programme s'en souvienne. (3.4.3) |
| `trophy_on` | désactivé | Vitrine à trophées – Chercher les nouveaux automatiquement (3.4.3) |
| `trophy_hours` | 24 | Vitrine à trophées – Vérifier toutes les … heures [1–336] (3.4.3) |
| `trophy_tell` | `none` | Vitrine à trophées – Signaler l'arrivée d'un succès rare: `none` = Jamais / `own` = Seulement les jeux sans l'aide de ce programme / `all` = Tous les jeux (3.4.3) |
| `trophy_rare` | 5 | Vitrine à trophées – Rare pour un message : jusqu'à … % des joueurs [0.1–50] (3.4.3) |
| `trophy_secret` | activé | Vitrine à trophées – Afficher le texte des succès cachés (3.4.3) |
| `trophy_zero` | activé | Vitrine à trophées – Compter les succès à 0,0 %. Steam indique aussi 0,0 % quand un succès est tout nouveau ou que ses chiffres sont faux. (3.4.3) |
| `trophy_per_game` | 0 | Vitrine à trophées – Au plus … par jeu dans la liste [0–50]. 0 = les 50 plus rares de chaque jeu. Les totaux les comptent toujours tous. (3.4.3) |
| `trophy_most` | 0 | Vitrine à trophées – Écarter les jeux de plus de … succès [0–10000]. 0 = pas de limite. Certains jeux en distribuent des milliers pour rien. (3.4.3) |
| `trophy_skip` | `[]` | Vitrine à trophées – Écarter ces jeux. AppID séparés par des virgules. Ils ne comptent ni dans la liste ni dans les totaux. (3.4.3) |
| `trophy_days` | 30 | Vitrine à trophées – Relire les pourcentages après … jours [1–365]. Entre-temps, seuls les jeux avec de nouveaux succès sont demandés. Avec une grande bibliothèque, cela évite beaucoup d'attente. (3.4.3) |
| `trophy_batch` | 50 | Vitrine à trophées – Jeux par demande à Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Vitrine à trophées – Pause entre deux demandes, secondes [0.5–30] (3.4.3) |
| `trophy_desktop` | activé | Vitrine à trophées – Message sur ce PC (3.4.3) |
| `trophy_phone` | activé | Vitrine à trophées – Message sur le téléphone (3.4.3) |
| `pile_on` | activé | Pile de la honte – Garder un œil sur la pile. Regarde quelques fois par jour et note une fois par jour la hauteur de la pile, pour le graphique et les messages. Rien n'est demandé à Steam pour cela. (3.4.4) |
| `pile_touch` | 15 | Pile de la honte – Moins de … minutes vraiment jouées = jamais touché [0–600] (3.4.4) |
| `pile_rest` | 60 | Pile de la honte – Laissé de côté après … jours sans jouer [1–3650] (3.4.4) |
| `pile_time` | `main` | Pile de la honte – Quelle durée de jeu compte: `main` = Histoire (recommandé) / `extra` = Histoire avec extras / `full` = Tout (100 %). Si elle manque, la plus proche est utilisée. Tes propres durées l'emportent toujours. (3.4.4) |
| `pile_done` | 100 | Pile de la honte – Fini à partir de … % de la durée de jeu [10–500]. Steam ne dit pas si tu as vu le générique, les heures doivent donc suffire. Si un jeu est mal classé, règle-le à la main dans la liste. (3.4.4) |
| `pile_full` | activé | Pile de la honte – Tous les succès = maîtrisé. Seulement si tu les as débloqués toi-même. Les jeux où ce programme a débloqué des succès ne comptent pas, ni ceux auxquels tu n'as jamais joué. (3.4.4) |
| `pile_guess` | 0 | Pile de la honte – Jeux sans durée connue : supposer … heures (0 = laisser ouvert) [0–1000]. Sert au temps restant et à « fini ». Ces durées portent un ~. (3.4.4) |
| `pile_igdb` | activé | Pile de la honte – Demander à IGDB les durées manquantes. Seulement avec ta propre clé IGDB gratuite, la même que pour les durées de jeu de la bibliothèque. Sans elle, seules comptent les durées enregistrées et les tiennes. (3.4.4) |
| `pile_going` | activé | Pile de la honte – Les jeux auxquels je joue en ce moment sont aussi sur la pile (3.4.4) |
| `pile_free` | désactivé | Pile de la honte – Compter les jeux gratuits (3.4.4) |
| `pile_family` | désactivé | Pile de la honte – Compter les jeux empruntés à la famille Steam (3.4.4) |
| `pile_never` | `[]` | Pile de la honte – Pas sur la pile. AppID séparés par des virgules : par exemple des benchmarks et des outils. (3.4.4) |
| `pile_order` | `near` | Pile de la honte – Quoi finir ensuite: `near` = Le plus avancé d'abord / `short` = Le plus vite fini d'abord / `old` = Le plus longtemps en attente d'abord / `long` = Le plus long d'abord (3.4.4) |
| `pile_next_max` | 0 | Pile de la honte – Ne proposer que des jeux avec au plus … heures restantes (0 = tous) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Pile de la honte – Je joue … heures par semaine (0 = calculer) [0–168]. Calculé à partir de ton journal de jeu, ou des deux dernières semaines chez Steam tant que le journal est récent. L'idle n'est pas du jeu. (3.4.4) |
| `pile_pace_days` | 30 | Pile de la honte – Calculer sur les … derniers jours [7–365] (3.4.4) |
| `pile_cheer` | désactivé | Pile de la honte – Me prévenir quand j'ai fini un jeu (3.4.4) |
| `pile_report` | `none` | Pile de la honte – Envoyer un résumé: `none` = Jamais / `week` = Chaque semaine, le lundi / `month` = Chaque mois, le premier (3.4.4) |
| `pile_hour` | 9 | Pile de la honte – Résumé pas avant … heures [0–23] (3.4.4) |
| `pile_desktop` | activé | Pile de la honte – Message sur ce PC (3.4.4) |
| `pile_phone` | activé | Pile de la honte – Message sur le téléphone (3.4.4) |
| `gone_on` | activé | Plus en vente – Surveiller la boutique automatiquement. C'est la seule façon de connaître le jour où un jeu disparaît. Cela demande une requête à Steam pour 200 jeux, sans clé ni connexion. (3.4.7) |
| `gone_tell` | `none` | Plus en vente – Envoyer un message: `none` = Jamais / `gone` = Quand un jeu disparaît / `both` = Quand un jeu disparaît ou revient (3.4.7) |
| `gone_order` | `newest` | Plus en vente – Ordre de la liste: `newest` = Les derniers disparus d'abord / `name` = Par nom / `hours` = Les plus joués d'abord (3.4.7) |
| `gone_wishes` | désactivé | Plus en vente – Surveiller aussi ma liste de souhaits. Ce qui en disparaît, tu ne peux plus du tout l'acheter sur Steam. Ces jeux portent un cœur dans la liste. (3.4.7) |
| `gone_elsewhere` | activé | Plus en vente – Vérifier s'il est encore vendu dans un autre pays. Demande à la boutique des États-Unis (aux États-Unis, la britannique) ce qu'il en est des jeux manquants. Ce qui s'y vend apparaît comme "pas dans ton pays". Ton pays est celui réglé pour la liste de souhaits. (3.4.7) |
| `gone_apps` / `gone_tools` | désactivé / désactivé | Plus en vente – Aussi les logiciels / Aussi les outils (4.0.6) |
| `gone_demos` | désactivé | Plus en vente – Aussi les démos et versions de test. Ils n'ont jamais été vendus seuls. Quand la page n'existe plus, seul le nom dit ce que c'était, par exemple "Playtest" ou "Demo". (4.0.6) |
| `gone_family` | désactivé | Plus en vente – Compter les jeux empruntés à la famille Steam (3.4.7) |
| `gone_sure` | 12 | Plus en vente – Vérifier une deuxième fois après … heures avant de compter [0–72]. La boutique Steam a parfois un mauvais jour. 0 = la première vérification compte. (3.4.7) |
| `gone_hours` | 24 | Plus en vente – Vérifier toutes les … heures [6–336] (3.4.7) |
| `gone_batch` | 200 | Plus en vente – Jeux par demande à Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Plus en vente – Pause entre deux demandes, secondes [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Plus en vente – Écarter ces jeux. AppID séparés par des virgules. Ils ne comptent ni dans la liste ni dans les totaux. (3.4.7) |
| `gone_desktop` | activé | Plus en vente – Message sur ce PC (3.4.7) |
| `gone_phone` | activé | Plus en vente – Message sur le téléphone (3.4.7) |
| `addon_on` | activé | DLC de tes jeux – Tenir les prix à jour tout seul. Une question à Steam pour 200 jeux et pour 200 DLC, sans clé ni connexion. (3.4.9) |
| `addon_tell` | `none` | DLC de tes jeux – Envoyer un message: `none` = Jamais / `sale` = Quand un DLC manquant est en promotion / `new` = Quand un nouveau DLC sort / `both` = Les deux (3.4.9) |
| `addon_cut` | 50 | DLC de tes jeux – Dès cette réduction en % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC de tes jeux – Seulement jusqu'à ce prix (0 = peu importe) [0–1000]. Dans la devise de ta boutique. Ne compte que pour les messages, la liste montre toujours tout. (3.4.9) |
| `addon_order` | `cut` | DLC de tes jeux – Ordre de la liste: `cut` = Plus grosse remise d'abord / `price` = Moins cher d'abord / `name` = Par nom / `game` = Par jeu / `newest` = Sorties récentes d'abord (3.4.9) |
| `addon_games_order` | `near` | DLC de tes jeux – Ordre des jeux: `near` = Le moins de DLC manquants d'abord / `cost` = Le moins cher à compléter d'abord / `name` = Par nom / `hours` = Les plus joués d'abord (3.4.9) |
| `addon_music` | activé | DLC de tes jeux – Compter les bandes-son (3.4.9) |
| `addon_soon` | désactivé | DLC de tes jeux – Afficher aussi les DLC annoncés (3.4.9) |
| `addon_off` | désactivé | DLC de tes jeux – Afficher aussi les DLC qui ne sont pas en vente. Ils ne comptent jamais comme manquants, sinon personne ne pourrait compléter un jeu. (3.4.9) |
| `addon_family` | désactivé | DLC de tes jeux – Compter les jeux empruntés à la famille Steam (3.4.9) |
| `addon_played` | 0 | DLC de tes jeux – Seulement les jeux avec au moins … heures [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC de tes jeux – Vérifier toutes les … heures [6–336] (3.4.9) |
| `addon_days` | 7 | DLC de tes jeux – Chercher de nouveaux DLC tous les … jours [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC de tes jeux – Jeux par demande à Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC de tes jeux – Pause entre deux demandes, secondes [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC de tes jeux – Écarter ces jeux. AppID de jeux ou de DLC, séparés par des virgules. Ils ne comptent ni dans la liste ni dans les totaux. (3.4.9) |
| `addon_desktop` | activé | DLC de tes jeux – Message sur ce PC (3.4.9) |
| `addon_phone` | activé | DLC de tes jeux – Message sur le téléphone (3.4.9) |
| `lo_on` | activé | Options de lancement – Vérifier tout seul. Lit ce seul fichier sur ce PC. Rien n'est demandé à Steam. (3.5.0) |
| `lo_auto` | activé | Options de lancement – Écrire les modifications dès que Steam est fermé. Désactivé : elles attendent que tu appuies sur « Écrire maintenant ». Steam n'est jamais fermé pour cela. (3.5.0) |
| `lo_notice` | activé | Options de lancement – Noter ce qui est modifié en dehors de ce programme. Sans cela, rien de ce que Steam a oublié ne peut être récupéré. (3.5.0) |
| `lo_order` | `name` | Options de lancement – Ordre de la liste: `name` = Par nom / `hours` = Les plus joués d'abord / `changed` = Dernière modification en premier (3.5.0) |
| `lo_minutes` | 60 | Options de lancement – Vérifier toutes les … minutes [5–1440] (3.5.0) |
| `lo_wait` | 10 | Options de lancement – Attendre … secondes après la fermeture de Steam [0–120] (3.5.0) |
| `lo_hints` | activé | Options de lancement – Signaler ce qui ressemble à une erreur. Un guillemet non fermé, un mot en double, %command% absent. De simples indices : seul le jeu sait ce qu'il comprend. (3.5.0) |
| `lo_tools` | désactivé | Options de lancement – Aussi ce qui n'est pas dans ta bibliothèque. Les jeux remboursés et les outils laissent souvent leurs options derrière eux. Steam n'en donne ici que le numéro. (3.5.0) |
| `lo_keep` | 365 | Options de lancement – Garder les modifications … jours (0 = toujours) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Options de lancement – Copies du fichier de Steam [1–50]. Une copie est faite avant chaque écriture. S'il y en a plus, la plus ancienne disparaît. (3.5.0) |
| `lo_desktop` | activé | Options de lancement – Message sur ce PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Options de lancement – Enregistrer comme modèle (3.5.0) |
| `players_on` | activé | Nombre de joueurs – Regarder automatiquement. Steam répond pour un seul jeu par question. Une grande bibliothèque est donc interrogée par petites portions réparties sur la journée, sans clé ni connexion. (3.5.2) |
| `players_hours` | 24 | Nombre de joueurs – Vérifier toutes les … heures [3–336] (3.5.2) |
| `players_tell` | `none` | Nombre de joueurs – Envoyer un message: `none` = Jamais / `wake` = Quand un jeu se réveille / `fall` = Quand un jeu s'endort / `both` = Les deux (3.5.2) |
| `players_order` | `most` | Nombre de joueurs – Ordre de la liste: `most` = Le plus de joueurs d'abord / `least` = Le moins de joueurs d'abord / `change` = Le plus grand écart d'abord / `name` = Par nom / `hours` = Les plus joués d'abord (3.5.2) |
| `players_tiny` | 20 | Nombre de joueurs – Presque personne : moins de … joueurs [2–1000] (3.5.2) |
| `players_big` | 10000 | Nombre de joueurs – Foule : à partir de … joueurs [100–1000000] (3.5.2) |
| `players_rise` | 200 | Nombre de joueurs – Se réveille : au moins … % de plus que d'habitude [20–5000] (3.5.2) |
| `players_fall` | 70 | Nombre de joueurs – S'endort : au moins … % de moins que d'habitude [20–95] (3.5.2) |
| `players_least` | 50 | Nombre de joueurs – … et d'au moins autant de joueurs [1–100000]. Sinon, passer d'un joueur à quatre serait une ruée de 300 %. (3.5.2) |
| `players_days` | 14 | Nombre de joueurs – Habituel : la médiane des … derniers jours [3–60]. Le programme a besoin de trois jours de notes avant de pouvoir dire ce qui est habituel pour un jeu. (3.5.2) |
| `players_sure` | 3 | Nombre de joueurs – Ne compte que si c'est toujours le cas après … heures [0–72]. À quatre heures du matin, tous les jeux sont calmes. 0 = le premier regard compte. (3.5.2) |
| `players_played` | désactivé | Nombre de joueurs – Seulement les jeux auxquels j'ai joué (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | désactivé / désactivé / désactivé | Nombre de joueurs – Aussi les logiciels / Aussi les outils / Aussi les démos (4.0.6) |
| `players_family` | activé | Nombre de joueurs – Compter les jeux empruntés à la famille Steam (3.5.2) |
| `players_skip` | `[]` | Nombre de joueurs – Écarter ces jeux. AppID séparés par des virgules. Ils ne comptent ni dans la liste ni dans les totaux. (3.5.2) |
| `players_batch` | 200 | Nombre de joueurs – Jeux par passage [20–2000]. Un passage automatique interroge autant de jeux, les suivants viennent 15 minutes plus tard. Le bouton les interroge tous. (3.5.2) |
| `players_pause` | 1.5 | Nombre de joueurs – Pause entre deux demandes, secondes [0.5–30] (3.5.2) |
| `players_keep` | 60 | Nombre de joueurs – Garder les chiffres de chaque jour pendant … jours [7–365] (3.5.2) |
| `players_desktop` | activé | Nombre de joueurs – Message sur ce PC (3.5.2) |
| `players_phone` | activé | Nombre de joueurs – Message sur le téléphone (3.5.2) |
| `cl_on` | activé | Sauvegardes dans le Steam Cloud – Tenir la liste à jour. Nécessite la connexion web des paquets gratuits et une seule demande à Steam à chaque fois. (3.5.3) |
| `cl_days` | 3 | Sauvegardes dans le Steam Cloud – Regarder tous les … jours [1–90] (3.5.3) |
| `cl_copy` | désactivé | Sauvegardes dans le Steam Cloud – Copier tout seul les fichiers nouveaux et modifiés. La première fois, cela peut durer : chaque jeu coûte une demande, chaque fichier un téléchargement. (3.5.3) |
| `cl_dir` | `""` | Sauvegardes dans le Steam Cloud – Dossier des copies. Vide = « Steam-Cloud » dans tes documents. Chaque jeu reçoit son propre dossier. (3.5.3) |
| `cl_scope` | `all` | Sauvegardes dans le Steam Cloud – Quels jeux: `all` = Tous ceux qui ont des fichiers dans le cloud / `only` = Seulement ceux de la liste / `except` = Tous sauf ceux de la liste / `absent` = Seulement les jeux non installés sur ce PC (3.5.3) |
| `cl_games` | `[]` | Sauvegardes dans le Steam Cloud – Liste des jeux (AppID). Des nombres séparés par des virgules, par exemple 620, 440. L'AppID figure dans l'adresse de la page du magasin. (3.5.3) |
| `cl_hidden` | désactivé | Sauvegardes dans le Steam Cloud – Copier aussi les fichiers des jeux masqués. Leur nom serait alors visible de tous sur un dossier. (3.5.3) |
| `cl_keep` | 3 | Sauvegardes dans le Steam Cloud – Anciennes versions à garder par fichier [0–50]. Elles se trouvent dans le dossier « _old » du jeu. 0 = la nouvelle version remplace l'ancienne. (3.5.3) |
| `cl_recheck` | 14 | Sauvegardes dans le Steam Cloud – Revoir chaque jeu après … jours [1–365]. La liste de Steam ne montre que le nombre et la taille arrondie. On trouve ainsi aussi un fichier modifié sans avoir grossi. (3.5.3) |
| `cl_file_mb` | 500 | Sauvegardes dans le Steam Cloud – Ignorer les fichiers de plus de … Mo [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Sauvegardes dans le Steam Cloud – Laisser au moins … Mo libres sur le disque (0 = ne pas vérifier) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Sauvegardes dans le Steam Cloud – Pause entre deux demandes, secondes [0.5–30] (3.5.3) |
| `cl_order` | `size` | Sauvegardes dans le Steam Cloud – Ordre de la liste: `size` = Les plus gros d'abord / `name` = Par nom / `files` = Le plus de fichiers d'abord / `copied` = Copiés en dernier d'abord (3.5.3) |
| `cl_tell` | `trouble` | Sauvegardes dans le Steam Cloud – Messages sur les fichiers copiés: `trouble` = Seulement en cas de problème / `all` = Chaque fois que quelque chose a été copié / `none` = Jamais (3.5.3) |
| `cl_desktop` | activé | Sauvegardes dans le Steam Cloud – Message sur ce PC (3.5.3) |
| `cl_phone` | activé | Sauvegardes dans le Steam Cloud – Message sur le téléphone (3.5.3) |
| `jot_tell` | `none` | Notes de jeu – Me rappeler: `none` = Jamais / `start` = Au lancement d'un jeu / `stop` = À la fin d'un jeu / `both` = Les deux. Au lancement d'un jeu, sa note s'affiche ; à la fin, on te demande où tu t'es arrêté. Les jeux que ce programme fait tourner ne comptent pas. (3.5.5) |
| `jot_scale` | `stars` | Notes de jeu – Évaluations en: `stars` = Cinq étoiles, avec des demies / `ten` = 1 à 10 / `hundred` = 1 à 100 (3.5.5) |
| `jot_order` | `changed` | Notes de jeu – Ordre de la liste: `changed` = Dernière modification d'abord / `name` = Par nom / `rating` = Meilleure évaluation d'abord / `hours` = Les plus joués d'abord (3.5.5) |
| `jot_pinned` | désactivé | Notes de jeu – Rappels pour les jeux épinglés seulement (3.5.5) |
| `jot_known` | désactivé | Notes de jeu – À la fin, ne demander que si le jeu a déjà une note (3.5.5) |
| `jot_after` | 10 | Notes de jeu – Ne demander qu'après tant de minutes de jeu [0–600] (3.5.5) |
| `jot_again` | 60 | Notes de jeu – Ne remontrer la même note qu'après … minutes [0–1440] (3.5.5) |
| `jot_show` | 300 | Notes de jeu – Caractères de la note dans un message [20–1000] (3.5.5) |
| `jot_never` | `[]` | Notes de jeu – Ne jamais rappeler ces jeux (AppID séparés par des virgules) (3.5.5) |
| `jot_desktop` | activé | Notes de jeu – Message sur ce PC (3.5.5) |
| `jot_phone` | désactivé | Notes de jeu – Message sur le téléphone. Le message nomme le jeu et dit qu'il y a une note. Ce que tu as écrit n'y figure pas. (3.5.5) |
| `shops_on` | désactivé | Jeux d'autres boutiques – Lire les listes automatiquement. Utile seulement pour les messages. Sinon, les fichiers sont lus quand tu ouvres la page. (3.5.6) |
| `shops_hours` | 24 | Jeux d'autres boutiques – Vérifier toutes les … heures [1–336] (3.5.6) |
| `shops_tell` | `none` | Jeux d'autres boutiques – Envoyer un message: `none` = Jamais / `double` = Quand j'ai un jeu en double / `wish` = Quand j'ai déjà un souhait ailleurs / `both` = Les deux (3.5.6) |
| `shops_order` | `name` | Jeux d'autres boutiques – Ordre de la liste: `name` = Par nom / `shop` = Par boutique / `hours` = Les plus joués d'abord (3.5.6) |
| `shops_epic` | activé | Jeux d'autres boutiques – Epic Games Launcher. Connaît tes jeux installés, et en général aussi le reste de ta bibliothèque Epic. (3.5.6) |
| `shops_galaxy` | activé | Jeux d'autres boutiques – GOG Galaxy (3.5.6) |
| `shops_linked` | activé | Jeux d'autres boutiques – Aussi ce qui est relié à GOG Galaxy. Si tu as relié Epic, Xbox, Ubisoft ou d'autres dans Galaxy, leurs jeux sont listés aussi. Steam est laissé de côté. (3.5.6) |
| `shops_heroic` | activé | Jeux d'autres boutiques – Heroic Games Launcher. Connaît Epic, GOG et Amazon, aussi sous Linux et Mac. (3.5.6) |
| `shops_amazon` | activé | Jeux d'autres boutiques – Amazon Games (3.5.6) |
| `shops_loose` | activé | Jeux d'autres boutiques – Ignorer l'édition en comparant. « Ultimate Edition » ou « GOTY » après le nom ne compte pas. Ces correspondances portent « sans doute ». Les remasters restent des jeux à part. (3.5.6) |
| `shops_family` | désactivé | Jeux d'autres boutiques – Compter les jeux empruntés à la famille Steam (3.5.6) |
| `shops_wishes` | activé | Jeux d'autres boutiques – Comparer avec ma liste de souhaits Steam. Utilise la liste de souhaits telle que ce programme l'a lue en dernier ; Steam n'est pas interrogé pour cela. (3.5.6) |
| `shops_apart` | `[]` | Jeux d'autres boutiques – Ne jamais comparer ces jeux. Noms séparés par des virgules, pour les jeux qui portent le même nom par hasard. Un clic droit dans la liste fait la même chose. (3.5.6) |
| `shops_desktop` | activé | Jeux d'autres boutiques – Message sur ce PC (3.5.6) |
| `shops_phone` | activé | Jeux d'autres boutiques – Message sur le téléphone (3.5.6) |
| `comp_on` | activé | Programmes pour tes jeux – Lancer et fermer les programmes automatiquement. Désactivé : plus rien ne démarre. Ce qui est ouvert est encore fermé après le jeu. (3.5.8) |
| `comp_linger` | 15 | Programmes pour tes jeux – Attendre après le jeu (secondes) [0–600]. Si un jeu plante ou redémarre dans ce délai, les programmes restent ouverts. (3.5.8) |
| `comp_grace` | 10 | Programmes pour tes jeux – Temps pour se fermer (secondes) [1–120]. Passé ce délai, il est considéré comme non fermé. La force ne sert que si tu l'as choisi pour ce programme. (3.5.8) |
| `comp_keep` | 100 | Programmes pour tes jeux – Entrées dans l'historique (0 = aucune) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programmes pour tes jeux – Envoyer un message: `none` = Jamais / `trouble` = Seulement en cas de problème / `all` = À chaque lancement et fermeture (3.5.8) |
| `comp_never` | `[]` | Programmes pour tes jeux – Jeux qui ne lancent jamais de programme (AppID séparés par des virgules) (3.5.8) |
| `comp_desktop` | activé | Programmes pour tes jeux – Message sur ce PC (3.5.8) |
| `comp_phone` | désactivé | Programmes pour tes jeux – Message sur le téléphone (3.5.8) |
| `mods_on` | activé | Mods du Workshop – Surveiller mes mods. Une demande à Steam pour 100 mods, sans clé et sans connexion. (3.5.9) |
| `mods_hours` | 12 | Mods du Workshop – Regarder toutes les … heures [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mods du Workshop – Compte comme mis à jour récemment pendant … jours [1–365] (3.5.9) |
| `mods_sure` | 6 | Mods du Workshop – Signaler un mod disparu seulement après … heures [0–72]. D'ici là, un second coup d'œil doit dire la même chose. Certains auteurs ne cachent un mod qu'un instant, le temps d'y travailler. (3.5.9) |
| `mods_skip` | `[]` | Mods du Workshop – Ignorer les mods de ces jeux. Des nombres séparés par des virgules, par exemple 620, 440. L'AppID figure dans l'adresse de la page du magasin. (3.5.9) |
| `mods_copy` | désactivé | Mods du Workshop – Copier tout seul les mods nouveaux et modifiés. Il faut encore autant de place que les mods eux-mêmes. La liste indique combien. (3.5.9) |
| `mods_dir` | `` | Mods du Workshop – Dossier des copies. Vide = « Steam-Workshop » dans tes documents. Dedans, un dossier par jeu, puis un par mod. (3.5.9) |
| `mods_scope` | `all` | Mods du Workshop – Copier les mods de quels jeux: `all` = Tous les jeux avec des mods / `only` = Seulement ceux de la liste / `except` = Tous sauf ceux de la liste (3.5.9) |
| `mods_games` | `[]` | Mods du Workshop – Liste des jeux (AppID). Des nombres séparés par des virgules, par exemple 620, 440. L'AppID figure dans l'adresse de la page du magasin. (3.5.9) |
| `mods_gone_only` | désactivé | Mods du Workshop – Ne copier que les mods disparus. Économise beaucoup de place, mais Steam peut être plus rapide et supprimer les fichiers avant que le programme le remarque. (3.5.9) |
| `mods_hidden` | désactivé | Mods du Workshop – Copier aussi les mods des jeux masqués. Leur nom serait alors visible de tous sur un dossier. (3.5.9) |
| `mods_keep` | 1 | Mods du Workshop – Anciennes versions à garder par mod [0–20]. Elles sont dans le dossier « _old » du jeu : le chemin du retour quand une mise à jour casse ta sauvegarde. 0 = la nouvelle version remplace l'ancienne. (3.5.9) |
| `mods_item_mb` | 5000 | Mods du Workshop – Ignorer les mods de plus de … Mo [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mods du Workshop – Laisser au moins … Mo libres sur le disque (0 = ne pas vérifier) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mods du Workshop – Ordre de la liste: `state` = D'abord ce qui demande attention / `changed` = Dernières modifications d'abord / `name` = Par nom / `game` = Par jeu / `size` = Les plus gros d'abord (3.5.9) |
| `mods_tell` | `none` | Mods du Workshop – Messages sur les mods: `none` = Jamais / `gone` = Seulement quand un mod a disparu / `update` = Seulement pour les mises à jour / `both` = Pour les deux (3.5.9) |
| `mods_desktop` | activé | Mods du Workshop – Message sur ce PC (3.5.9) |
| `mods_phone` | activé | Mods du Workshop – Message sur le téléphone (3.5.9) |
| `dl_on` | activé | Téléchargements Steam – Garder un œil sur les téléchargements de Steam. Lit ce que Steam écrit de toute façon sur ce PC et tient une liste de ce qui est terminé. Rien n'est demandé en ligne à Steam. (3.4.6) |
| `dl_yield` | désactivé | Téléchargements Steam – L'idle cède la place aux téléchargements. Seulement quand Steam retient un téléchargement à cause de l'idle. Le temps de jeu, les succès et les cartes à échanger se mettent en pause jusqu'à ce que tout soit téléchargé, puis reprennent d'eux-mêmes. Si tu autorises les téléchargements pendant le jeu dans Steam, c'est inutile. (3.4.6) |
| `dl_power` | `wait` | Téléchargements Steam – Téléchargements et veille du PC: `off` = N'ont rien à voir ensemble / `wait` = Le PC reste éveillé jusqu'à ce que tout soit téléchargé (recommandé) / `alone` = … et les téléchargements seuls peuvent aussi l'éteindre ensuite. Ce qui se passe à la fin se règle sous « Veille du PC » ; tant que rien n'y est choisi, le PC reste seulement éveillé. Les téléchargements que tu as mis en pause ou que Steam a prévus pour plus tard ne comptent pas. (3.4.6) |
| `dl_tell` | `none` | Téléchargements Steam – Prévenir quand quelque chose est terminé: `none` = Jamais / `each` = Chaque jeu / `all` = Une fois, quand tout est là (3.4.6) |
| `dl_held` | désactivé | Téléchargements Steam – Prévenir quand Steam retient un téléchargement (3.4.6) |
| `dl_unit` | `bytes` | Téléchargements Steam – Afficher la vitesse en: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Téléchargements Steam – Réagir après … minutes de retenue [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Téléchargements Steam – Céder la place au plus … minutes [5–1440]. Ensuite l'idle reprend et ne cède de nouveau la place que pour un autre téléchargement. Si rien ne se télécharge malgré cela, il reprend après 15 minutes. (3.4.6) |
| `dl_yield_from` | 0 | Téléchargements Steam – Céder la place seulement à partir de … h [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Téléchargements Steam – … jusqu'à … h [0–23]. Deux fois la même heure signifie toute la journée. (3.4.6) |
| `dl_every` | 15 | Téléchargements Steam – Tant que quelque chose est en cours : regarder toutes les … secondes [5–600] (3.4.6) |
| `dl_calm` | 60 | Téléchargements Steam – Sinon : regarder toutes les … secondes [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Téléchargements Steam – Prévenir seulement à partir de … Mo [0–1000000] (3.4.6) |
| `dl_tools` | désactivé | Téléchargements Steam – Compter les outils de Steam (Proton, redistribuables) (3.4.6) |
| `dl_never` | `[]` | Téléchargements Steam – Ignorer ces jeux. AppID séparés par des virgules. Ni affichés ni signalés, et l'idle ne leur cède pas la place. (3.4.6) |
| `dl_keep` | 365 | Téléchargements Steam – Garder la liste … jours (0 = pour toujours) [0–3650] (3.4.6) |
| `dl_desktop` | activé | Téléchargements Steam – Message sur ce PC (3.4.6) |
| `dl_phone` | activé | Téléchargements Steam – Message sur le téléphone (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | sauvegardes (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Chercher aussi leurs sauvegardes (recommandé) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Jeux que vous avez ajoutés vous-même à Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Aussi ceux masqués dans Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Les afficher même si aucun emplacement n'est connu (2.5.5) |
| `savegame_nonsteam_match` | folder | Trouver dans la base (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Vérifier aussi les emplacements propres à la version Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Dossiers contenant d'autres jeux (séparés par ;) (2.5.5) |
| `savegame_own_games` | [] | Mes propres jeux (2.5.5) |
| `savegame_registry_machine` | true | Aussi les clés communes à tous les utilisateurs (les restaurer exige les droits d'administrateur) (2.5.5) |
| `savegame_registry_mode` | merge | Lors de la restauration (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Frein de sécurité – au plus Ko par jeu (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | éditeur de sauvegardes (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Sauvegardes (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Sauvegardes en clair, menu de triche et mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | ranger les collections |
| `collections_auto_rules` | [] | règles automatiques personnelles pour les collections (1.5.3) |
| `collections_min_size` | 2 | plus petite collection des règles intégrées (1.5.3) |
| `store_search_facts_limit` | 200 | jeux interrogés par clic sur « Charger les durées et ProtonDB » dans la recherche du magasin (1.9.0) |
| `proton_cache_days` | 30 | jours avant de réinterroger ProtonDB pour un jeu (1.9.0) |
| `proton_pause_ms` | 300 | pause entre deux questions à ProtonDB en millisecondes (1.9.0) |
| `bundles_auto` | activé | Mettre à jour automatiquement quand la liste est trop vieille (2.1.1) |
| `bundles_cache_hours` | 24 | Trop vieille après (heures) (2.1.1) |
| `bundles_full_days` | 14 | Reparcourir tous les numéros après (jours) (2.1.1) |
| `bundles_pause_ms` | 500 | Pause entre deux questions (ms) (2.1.1) |
| `bundles_limit` | 5000 | Lignes affichées au plus (0 = toutes, recommandé 5000) (2.1.1) |
| `bundles_double` | store | Double-clic (2.1.1) |
| `cart_max_items` | 50 | Au plus par clic (2.1.1) |
| `cart_batch` | 10 | Envoyés ensemble (2.1.1) |
| `cart_pause_ms` | 1000 | Pause entre deux envois (ms) (2.1.1) |
| `cart_confirm` | activé | Montrer d'abord la liste avec les prix du jour (2.1.1) |
| `cart_warn_total` | 50 | Redemander au-delà de (€, 0 = jamais) (2.1.1) |
| `cart_unmark` | activé | Retirer les marques ensuite (2.1.1) |
| `cart_open` | browser | Ensuite (2.1.1) |
| `pkgs_on` | off | Mettre en cache tout le catalogue des packages (2.1.9) |
| `pkgs_scope` | hidden | Étendue (2.1.9) |
| `pkgs_stream` | activé | Actualiser les packages modifiés depuis la liste des changements de Steam (2.1.9) |
| `pkgs_minutes` | 5 | Consulter la liste des changements toutes les (minutes) (2.1.9) |
| `pkgs_full_days` | 30 | Tout parcourir à nouveau après (jours) (2.1.9) |
| `pkgs_recent` | 100000 | Numéros les plus récents dans le passage court (2.1.9) |
| `pkgs_pause_ms` | 500 | Pause entre deux questions (ms) (2.1.9) |
| `pkgs_single` | off | Afficher aussi les packages d'un seul jeu dans la recherche de packs (2.1.9) |
| `mkt_on` | off | Garder tout le marché Steam dans le cache (2.3.8) |
| `mkt_scope` | all | À charger (2.3.8) |
| `mkt_auto` | on | Mettre à jour automatiquement (2.3.8) |
| `mkt_days` | 7 | Mettre à jour tous les (jours) (2.3.8) |
| `mkt_pause` | 5 | Pause entre deux questions (secondes) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pause après « trop de requêtes » (minutes, doublée à chaque fois) (2.3.8) |
| `mkt_only` | "" | Seulement ces jeux (AppID) (2.3.8) |
| `mkt_skip` | "" | Ignorer ces jeux (AppID) (2.3.8) |
| `mkt_points` | 60 | Anciens prix à garder par objet (2.3.8) |
| `mkt_results` | 1000 | Nombre maximal de résultats affichés (2.3.8) |
| `mkt_convert` | on | Convertir les prix dans ma monnaie (2.3.8) |
| `mh_on` | off | Charger l’historique des prix de tous les objets (2.4.4) |
| `mh_scope` | all | À charger (2.4.4) |
| `mh_own_first` | on | Mes propres objets avant tout le reste (2.4.4) |
| `mh_order` | offers | Ce qui passe en premier (2.4.4) |
| `mh_days` | 0 | Redemander un historique à Steam (2.4.4) |
| `mh_keep_days` | 0 | Durée d’historique à garder (2.4.4) |
| `mh_min_offers` | 0 | Seulement les objets avec au moins autant d’offres (2.4.4) |
| `mh_min_price` | 0.0 | Seulement les objets à partir de ce prix (dollars US) (2.4.4) |
| `mh_only` | "" | Seulement ces jeux (AppID) (2.4.4) |
| `mh_skip` | "" | Ignorer ces jeux (AppID) (2.4.4) |
| `mh_pause` | 8 | Pause entre deux questions (secondes) (2.4.4) |
| `mh_adapt` | on | Ralentir de soi-même après « trop de requêtes » (2.4.4) |
| `mh_rest_minutes` | 5 | Pause après « trop de requêtes » (minutes, doublée à chaque fois) (2.4.4) |
| `mh_cap_gb` | 10 | Taille maximale de ce fichier (Go) (2.4.4) |
| `mh_min_free_gb` | 5 | Toujours laisser libre sur le disque (Go) (2.4.4) |
| `swap_need` | missing | Échanger des cartes – Vous recevez (2.6.5) |
| `swap_fair` | missing | Échanger des cartes – L'autre personne reçoit (2.6.5) |
| `swap_keep` | 1 | Échanger des cartes – Exemplaires de chaque carte que vous gardez (2.6.5) |
| `swap_max` | 20 | Échanger des cartes – Nombre maximal d'échanges par offre (0 = tous) (2.6.5) |
| `swap_foil` | on | Échanger des cartes – Échanger aussi les cartes brillantes (brillante contre brillante seulement) (2.6.5) |
| `swap_skip_full` | on | Échanger des cartes – Laisser de côté les badges déjà au niveau maximal (2.6.5) |
| `swap_keep_theirs` | 1 | Échanger des cartes – Exemplaires de chaque carte que l'autre personne garde (2.6.5) |
| `swap_max_loss` | 0.0 | Échanger des cartes – Votre carte peut valoir au plus autant de plus (0 = peu importe) (2.6.5) |
| `swap_skip_games` | – | Échanger des cartes – Ignorer ces jeux (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Échanger des cartes – Réserver les cartes d'une offre ouverte pendant tant de jours (0 = non) (2.6.5) |
| `swap_most` | 50 | Échanger des cartes – Nombre maximal de personnes par recherche (0 = toutes) (2.6.5) |
| `swap_pause` | 8 | Échanger des cartes – Pause entre deux questions (secondes) (2.6.5) |
| `swap_login` | off | Échanger des cartes – Lire avec votre connexion (montre aussi les inventaires réservés aux amis) (2.6.5) |
| `swap_fill` | on | Échanger des cartes – Nommer les cartes dans le lien vers la page d'échange (2.6.5) |
| `swap_only` | off | Échanger des cartes – Ne montrer que les personnes avec des échanges possibles (2.6.5) |
| `swap_hours` | 12 | Échanger des cartes – Les cartes des amis restent à jour pendant tant d'heures (2.6.5) |
| `swap_people` | [] | Échanger des cartes – Ajouter une personne (2.6.5) |
| `swap_hidden` | [] | Échanger des cartes – Ne jamais demander à cette personne (2.6.5) |
| `buy_goal` | `set` | Acheter les cartes manquantes – Objectif: `set` = finir chaque série une fois / `level` = jusqu'au niveau de badge choisi (4.0.1) |
| `buy_level` | 5 | Acheter les cartes manquantes – Réunir les cartes jusqu'à ce niveau de badge [1–5] (3.2.7) |
| `buy_foil` | désactivé | Acheter les cartes manquantes – Aussi les badges brillants (chers) (3.2.7) |
| `buy_min_have` | 1 | Acheter les cartes manquantes – Seulement les séries avec au moins ce nombre de cartes différentes (0 = aussi celles jamais commencées) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Acheter les cartes manquantes – Seulement les séries complètes à au moins ce pourcentage [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Acheter les cartes manquantes – Seulement les jeux avec au moins ce nombre d'heures [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Acheter les cartes manquantes – Nombre de séries en une fois (0 = toutes) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Acheter les cartes manquantes – Quelles séries d'abord: `fewest` = le moins de cartes manquantes / `cheap` = les moins chères / `played` = plus joués d'abord / `name` = par nom (3.2.7) |
| `buy_max_card` | 0 | Acheter les cartes manquantes – Écarter les séries dont une carte coûte plus de (0 = sans limite) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Acheter les cartes manquantes – Écarter les séries qui coûtent plus au total que (0 = sans limite) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Acheter les cartes manquantes – Ne pas dépasser ce montant en une fois (0 = sans limite) [0–100000] (3.2.7) |
| `buy_skip_drops` | désactivé | Acheter les cartes manquantes – Écarter les jeux qui donnent encore des cartes gratuites (3.2.7) |
| `buy_skip_games` | – | Acheter les cartes manquantes – Ignorer ces jeux (AppID) (3.2.7) |
| `buy_again_days` | 1 | Acheter les cartes manquantes – Ne plus proposer une série ouverte chez Steam pendant ce nombre de jours [0–60] (3.2.7) |
| `buy_per_page` | 15 | Acheter les cartes manquantes – Cartes différentes sur une page Steam [1–100] (3.2.7) |
| `buy_open` | activé | Acheter les cartes manquantes – Lire ce qui est trop ancien à l'ouverture de la page (3.2.7) |
| `buy_pause` | 3 | Acheter les cartes manquantes – Pause entre deux questions (secondes) [1–60] (3.2.7) |
| `buy_hours` | 6 | Acheter les cartes manquantes – Cartes et prix sont considérés à jour pendant ce nombre d'heures [1–720] (3.2.7) |
| `buy_all` | activé | Acheter les cartes manquantes – Lire peu à peu en arrière-plan les prix de toutes les séries correspondantes (3.9.8) |
| `buy_all_pause` | 8 | Acheter les cartes manquantes – Pause entre deux questions en arrière-plan (secondes) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Acheter les cartes manquantes – Relire les prix en arrière-plan après ce nombre de jours [1–90] (3.9.8) |
| `fc_by` | `total` | Comparer avec les amis – Les places comptent: `total` = toutes les heures / `recent` = les deux dernières semaines (3.1.2) |
| `fc_view` | `friends` | Comparer avec les amis – Afficher d'abord: `friends` = Amis / `together` = Un ami / `games` = Jeu par jeu (3.1.2) |
| `fc_open` | activé | Comparer avec les amis – Lire ce qui est trop ancien à l'ouverture de la page (3.1.2) |
| `fc_free` | activé | Comparer avec les amis – Compter les jeux gratuits joués (3.1.2) |
| `fc_private` | activé | Comparer avec les amis – Afficher aussi les amis sans heures visibles (3.1.2) |
| `fc_played` | désactivé | Comparer avec les amis – Seulement les jeux joués par les deux (3.1.2) |
| `fc_min_hours` | 0 | Comparer avec les amis – Jeux : seulement à partir de ce nombre d'heures (0 = tous) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Comparer avec les amis – Ignorer ces jeux (AppID) (3.1.2) |
| `fc_most` | 0 | Comparer avec les amis – Au plus ce nombre d'amis à la fois (0 = tous) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Comparer avec les amis – Pause entre deux questions (secondes) [0–60] (3.1.2) |
| `fc_hours` | 24 | Comparer avec les amis – Les heures des amis restent valables ce nombre d'heures [1–720] (3.1.2) |
| `fc_hidden` | [] | Comparer avec les amis – Ne jamais demander à cette personne (3.1.2) |
| `ng_kind` | `any` | Soirée jeux – Ce que le jeu permet: `any` = Tous les jeux multijoueurs / `online` = En ligne / `coop` = Ensemble (coop) / `versus` = Les uns contre les autres / `couch` = Sur un même canapé / `lan` = En réseau local (3.6.7) |
| `ng_show` | `any` | Soirée jeux – Qui l'a: `any` = Tout ce qui est possible / `all` = Tout le monde l'a / `share` = Un exemplaire suffit / `buy` = Il manque à quelqu'un (3.6.7) |
| `ng_sort` | `played` | Soirée jeux – Ordre: `played` = Le plus d'heures ensemble / `fresh` = Les moins joués d'abord / `liked` = Les mieux évalués d'abord / `name` = Par nom / `price` = Les moins chers d'abord (3.6.7) |
| `ng_played` | `any` | Soirée jeux – Joué jusqu'ici: `any` = Nouveaux et connus / `new` = Nouveau pour tous / `known` = Tout le monde le connaît (3.6.7) |
| `ng_missing` | 1 | Soirée jeux – Proposer l'achat si le jeu manque au plus à ce nombre de personnes (0 = jamais) [0–10] (3.6.7) |
| `ng_price` | 0 | Soirée jeux – Proposer l'achat jusqu'à ce prix par personne (0 = peu importe) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Soirée jeux – Évaluations : au moins ce pourcentage de positives (0 = peu importe) [0–100] (3.6.7) |
| `ng_share` | activé | Soirée jeux – Compter les jeux avec Remote Play Together, où un exemplaire suffit (3.6.7) |
| `ng_free` | activé | Soirée jeux – Montrer les jeux gratuits que quelqu'un doit encore ajouter (3.6.7) |
| `ng_most` | 2000 | Soirée jeux – Interroger le magasin sur ce nombre de jeux au plus [100–20000] (3.6.7) |
| `ng_open` | activé | Soirée jeux – Lire ce qui manque dès que le groupe change (3.6.7) |
| `ng_names` | activé | Soirée jeux – Dire dans le texte copié à qui il manque un jeu (3.6.7) |
| `ng_skip` | – | Soirée jeux – Ignorer ces jeux (AppID) (3.6.7) |
| `ng_hours` | 24 | Soirée jeux – Les informations du magasin restent valables ce nombre d'heures [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Comparer les succès – Les places comptent: `unlocked` = succès débloqués / `perfect` = jeux à 100 % / `average` = progression moyenne (3.2.6) |
| `fa_view` | `friends` | Comparer les succès – Afficher d'abord: `friends` = Amis / `together` = Un ami / `games` = Jeu par jeu (3.2.6) |
| `fa_show` | `all` | Comparer les succès – Pour un ami, montrer: `all` = tous les jeux / `theirs` = votre ami en a plus / `mine` = vous en avez plus (3.2.6) |
| `fa_open` | activé | Comparer les succès – Lire ce qui est trop ancien à l'ouverture de la page (3.2.6) |
| `fa_secret` | désactivé | Comparer les succès – Montrer le texte des succès cachés (3.2.6) |
| `fa_started` | désactivé | Comparer les succès – Seulement les jeux commencés par les deux (3.2.6) |
| `fa_min_total` | 0 | Comparer les succès – Jeux : à partir de ce nombre de succès (0 = tous) [0–5000] (3.2.6) |
| `fa_unplayed` | désactivé | Comparer les succès – Demander aussi les jeux sans temps de jeu (plus de requêtes à Steam) (3.2.6) |
| `fa_most` | 0 | Comparer les succès – Au plus ce nombre d'amis à la fois (0 = tous) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Comparer les succès – Pause entre deux questions (secondes) [0–60] (3.2.6) |
| `fa_single` | 50 | Comparer les succès – Si Steam ne répond que jeu par jeu : au plus ce nombre de jeux par ami (0 = aucun) [0–500] (3.2.6) |
| `fa_hours` | 72 | Comparer les succès – Les succès des amis restent valables pendant ce nombre d'heures [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Mode autodestruction – Minuteur de sécurité (secondes, au moins 120) (2.6.6) |
| `boom_what` | `idle` | Mode autodestruction – Type d'autodestruction. « Pour de vrai » : Steam lance le jeu comme si vous aviez cliqué sur Jouer. Les logiciels, les outils, les jeux à mettre à jour et tout ce que les protections écartent restent dehors. Les jeux passant par un autre lanceur devront peut-être être fermés à la main. `idle` = Toute la bibliothèque en idle / `real` = Tous les jeux installés, pour de vrai / `both` = Les deux : installés pour de vrai, le reste en idle (3.0.2) |
| `boom_phone` | off | Mode autodestruction – Les téléphones peuvent lancer ce mode. Désactivé (recommandé) : aucun téléphone ne peut le lancer, pas même un téléphone admin. L'arrêt marche toujours. Ce réglage ne se change qu'ici, sur le PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Mode autodestruction – Vrais jeux : pause entre deux (secondes) (3.0.2) |
| `boom_real_max` | 0 | Mode autodestruction – Vrais jeux : au maximum (0 = tous) (3.0.2) |
| `boom_real_grace` | 10 | Mode autodestruction – Vrais jeux : délai pour se fermer seuls (secondes) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Mode autodestruction – Ce qui démarre (2.6.6) |
| `boom_excluded` | off | Mode autodestruction – Lancer aussi les jeux exclus (2.6.6) |
| `boom_wave` | 10 | Mode autodestruction – Jeux par vague (2.6.6) |
| `boom_wave_pause` | 1.0 | Mode autodestruction – Pause entre deux vagues (secondes) (2.6.6) |
| `boom_minutes` | 0 | Mode autodestruction – Terminer après (minutes, 0 = jusqu'à l'arrêt) (2.6.6) |
| `boom_min_free_mb` | 0 | Mode autodestruction – Frein d'urgence : arrêter sous (Mo de mémoire libre, 0 = désactivé) (2.6.6) |
| `boom_low_priority` | on | Mode autodestruction – Laisser le processeur d'abord à Windows et au journal (2.6.6) |
| `boom_resume` | on | Mode autodestruction – Reprendre ensuite ce qui tournait avant (2.6.6) |
| `boom_backup` | on | Mode autodestruction – Sauvegarder réglages et bases de données avant (2.6.6) |
| `boom_beat_seconds` | 1.0 | Mode autodestruction – Journal : noter l'état toutes les (secondes) (2.6.6) |
| `boom_keep_logs` | 10 | Mode autodestruction – Journaux à conserver (2.6.6) |
| `mw_on` | on | Alerte de prix – Vérifier les prix de la liste de suivi (conseillé) (2.6.1) |
| `mw_minutes` | 30 | Alerte de prix – Vérifier toutes les … minutes (2.6.1) |
| `mw_desktop` | on | Alerte de prix – Message sur ce PC (2.6.1) |
| `mw_phone` | on | Alerte de prix – Message sur le téléphone (2.6.1) |
| `mw_quiet` | off | Alerte de prix – Heures calmes : aucune alerte pendant ce temps (2.6.1) |
| `mw_quiet_from` | 22 | Alerte de prix – Calme à partir de (heure) (2.6.1) |
| `mw_quiet_to` | 8 | Alerte de prix – Calme jusqu'à (heure) (2.6.1) |
| `mw_quiet_do` | later | Alerte de prix – Alertes des heures calmes (2.6.1) |
| `mw_new_drop` | 10 | Alerte de prix – Prévenir quand il baisse de … % (0 = non) (2.6.1) |
| `mw_new_rise` | 0 | Alerte de prix – Prévenir quand il monte de … % (0 = non) (2.6.1) |
| `mw_new_days` | 7 | Alerte de prix – La variation compte sur (2.6.1) |
| `mw_new_once` | off | Alerte de prix – Prévenir une seule fois, puis désactiver (2.6.1) |
| `mw_source` | lowest | Alerte de prix – Quel prix compte (2.6.1) |
| `mw_confirm` | 1 | Alerte de prix – Prévenir seulement après autant de vérifications de suite (2.6.1) |
| `mw_rearm` | 3 | Alerte de prix – Prête à nouveau quand le prix est revenu de … % (2.6.1) |
| `mw_more` | 10 | Alerte de prix – Prévenir encore si le prix bouge de … % de plus (0 = non) (2.6.1) |
| `mw_repeat_hours` | 0 | Alerte de prix – Rappeler toutes les … heures tant que cela dure (0 = non) (2.6.1) |
| `mw_min_sold` | 0 | Alerte de prix – Prévenir seulement si au moins autant ont été vendus en 24 heures (2.6.1) |
| `mw_pause` | 8 | Alerte de prix – Pause entre deux questions (secondes) (2.6.1) |
| `mw_adapt` | on | Alerte de prix – Ralentir de soi-même après « trop de requêtes » (2.6.1) |
| `mw_rest_minutes` | 5 | Alerte de prix – Pause après « trop de requêtes » (minutes, doublée à chaque fois) (2.6.1) |
| `mw_log_most` | 200 | Alerte de prix – Nombre d’alertes passées à garder (2.6.1) |
| `cleanup_steam_leftovers` | activé | restes de Steam |

## Télécommande mobile
| Clé | Défaut | Signification |
|---|---|---|
| `remote_enabled` | désactivé | marche/arrêt |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresse dans le QR code ; vide = la première (réseau domestique) |
| `remote_tls` | activé | chiffrement |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | renouvellement du certificat |
| `remote_relay` (2.1.6) | off | À la maison et en déplacement |
| `remote_relay_url` | – | Adresse de la boîte aux lettres |
| `remote_relay_access` / `remote_relay_key` | – | Les deux clés de la boîte aux lettres, stockées chiffrées |
| `remote_relay_actions` | on | Commander aussi en déplacement (désactivé : regarder seulement) |
| `remote_relay_login` | on | Connexion à Steam aussi en déplacement |
| `remote_relay_log` | on | Afficher le journal aussi en déplacement |
| `remote_phones` (2.5.7) | – | Les téléphones associés avec leurs clés et leurs droits, enregistrés chiffrés |
| `remote_new_role` | `control` | Droits des téléphones nouvellement associés (`read`, `control`) |
| `remote_relay_admin` | activé | Les téléphones admin peuvent aussi gérer les téléphones en déplacement |
| `remote_control_login` | activé | Les téléphones avec « Commande » peuvent aussi se connecter à Steam |
| `remote_control_settings` (2.9.8) | activé | Les téléphones avec « Commande » peuvent modifier les réglages du programme. Les pages sur l'accès, les connexions et les autres services exigent toujours un téléphone admin. |
| `remote_sync_phones` (3.1.5) | activé | Les téléphones associés autorisés à modifier les réglages partagent ceux de ce PC |
| `remote_friends` (3.2.1) | `all` | Les téléphones peuvent voir la comparaison avec les amis: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Les noms et les heures de vos amis vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Le téléphone n'en enregistre rien. |
| `remote_friend_achievements` (3.2.6) | `same` | Les téléphones peuvent voir la comparaison des succès: `same` = Comme pour les heures / `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Les noms de vos amis et leurs succès vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Steam montre de toute façon les deux à tout le monde, et le téléphone n'en enregistre rien. |
| `remote_night` (3.6.7) | `same` | Les téléphones peuvent voir la soirée jeux: `same` = Comme pour les heures / `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Les noms de tes amis et leurs jeux vont alors de ce PC au téléphone, toujours par la ligne chiffrée. Steam montre de toute façon les deux à tout le monde, et le téléphone n'en enregistre rien. |
| `remote_paid` (3.3.0) | `admin` | Téléphones autorisés à voir les prix payés: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Vos achats et leurs prix vont alors de ce PC à ces téléphones, uniquement par la liaison chiffrée. Aucune donnée de paiement n'est lue ni envoyée. |
| `remote_wishes` (3.3.3) | `all` | Téléphones autorisés à voir la liste de souhaits: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. La liste, ses prix et vos souhaits vont alors de ce PC à ces téléphones, uniquement par la liaison chiffrée. Pour changer un souhait, le téléphone doit pouvoir commander. |
| `remote_saves` (3.3.4) | `all` | Téléphones autorisés à voir les copies de sauvegardes: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Seuls les noms des jeux, la date et la taille des copies vont à ces téléphones, jamais un fichier. Un téléphone qui peut commander peut aussi lancer une copie. |
| `remote_level` (3.3.5) | `all` | Téléphones autorisés à voir le niveau Steam: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Votre niveau, vos XP et les badges du chemin le moins cher vont à ces téléphones. Un téléphone qui peut commander peut aussi faire réinterroger Steam par le PC. |
| `remote_steam_check` (3.3.7) | `all` | Les téléphones peuvent voir le contrôle de Steam: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. La page montre seulement quelles réponses sont conformes, jamais leur contenu. |
| `remote_shots` (3.3.8) | `all` | Téléphones autorisés à voir le nombre de captures: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Seuls les noms des jeux, les nombres, les dates et les tailles vont à ces téléphones. Un téléphone qui peut commander peut aussi faire copier les nouvelles images. |
| `remote_shot_pics` (3.3.8) | `off` | Téléphones autorisés à voir les miniatures des captures: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Désactivé tant que tu ne l'actives pas, car une capture peut montrer des discussions ou des noms. Seule la petite miniature de Steam est envoyée, large d'environ 200 pixels, par la liaison chiffrée et seulement quand tu ouvres un jeu dans l'app. Le téléphone ne l'enregistre pas. |
| `remote_room` (3.4.0) | `all` | Qui voit les disques et les jeux installés: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit le nom court de chaque disque, l'espace libre et, par jeu, le nom, la taille, les heures jouées, la dernière partie et l'âge de la copie des sauvegardes. Aucun dossier. Rien ne peut être désinstallé depuis le téléphone. |
| `remote_diary` (3.4.1) | `all` | Qui voit le journal de jeu: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit quand et combien de temps tu as joué à quel jeu, et les heures réelles de ta bibliothèque. Rien ne peut être modifié ou supprimé depuis le téléphone. |
| `remote_trophies` (3.4.3) | `all` | Vitrine à trophées sur téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit les noms de tes succès les plus rares avec leur jeu, les points et les totaux. Les jeux masqués restent exclus. |
| `remote_pile` (3.4.4) | `all` | Qui voit la pile de la honte: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit les noms de tes jeux avec leur état, tes propres heures, la durée de jeu et la dernière fois que tu as vraiment joué. Il peut aussi définir l'état d'un jeu. |
| `remote_gone` (3.4.7) | `all` | Jeux plus en vente sur téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit les noms de ces jeux, la date de leur disparition et tes heures de jeu, sur demande aussi ceux de ta liste de souhaits. Les jeux masqués restent exclus. |
| `remote_addons` (3.4.9) | `all` | DLC de tes jeux sur téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit les noms et les prix des DLC manquants, et combien de DLC tu as par jeu. Les jeux masqués restent exclus. |
| `remote_launch` (3.5.0) | `control` | Options de lancement sur téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. En lecture seule : une option de lancement peut démarrer n'importe quel programme, on ne les modifie donc que sur le PC. Les mots de passe et clés sont noircis, les jeux masqués restent exclus. |
| `remote_players` (3.5.2) | `all` | Nombre de joueurs sur les téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit les noms de tes jeux, le nombre de joueurs et tes heures. Les jeux masqués restent en dehors. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud sur téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Les téléphones voient les jeux avec le nombre et la taille des fichiers, jamais leurs noms ni leur contenu. Les copies vont toujours sur le PC. Les jeux masqués restent exclus. |
| `remote_jotter` (3.5.5) | `control` | Notes de jeu sur les téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit tout ce que tu as écrit, tes évaluations, les états et tes heures, toujours chiffrés. Il n'en garde rien. Les téléphones autorisés à commander peuvent aussi écrire. Les jeux masqués restent en dehors. |
| `remote_shops` (3.5.6) | `all` | Jeux d'autres boutiques sur les téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit les noms, les boutiques, si un jeu est installé, tes heures et la correspondance avec Steam. Jamais un dossier. Les jeux masqués restent en dehors. |
| `remote_companions` (3.5.8) | `control` | Programmes pour les jeux sur les téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone voit le nom des programmes, s'ils sont ouverts et les derniers événements, jamais un fichier ni un dossier. Un téléphone autorisé à commander peut activer ou désactiver un programme, pas en ajouter ni en lancer. |
| `remote_mods` (3.5.9) | `all` | Mods du Workshop sur les téléphones: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Les téléphones voient les mods avec leur état et leur taille, jamais un dossier de ce PC. Les copies restent toujours sur le PC. Les jeux masqués restent masqués. |
| `remote_downloads` (3.4.6) | `all` | Qui voit les téléchargements de Steam: `all` = Tous les téléphones associés / `control` = Seulement les téléphones avec « Commande » ou « Admin » / `admin` = Seulement les téléphones admin / `off` = Aucun téléphone, seulement ce PC. Le téléphone reçoit le nom et la taille de ce que Steam télécharge et a téléchargé, la vitesse, et si l'idle cède la place. Aucun dossier. Un téléphone autorisé à commander peut faire céder la place à l'idle ou le relancer. |
| `remote_read_log` | activé | Les téléphones en « Lecture seule » peuvent voir le journal |
| `remote_phone_note` | activé | Message sur ce PC quand un téléphone est associé |
| `remote_away_days` | 0 | Déconnecter les téléphones absents depuis autant de jours (0 = jamais) |
| `remote_patch_show` (2.9.4) | activé | Afficher la date de la mise à jour de sécurité des téléphones Android |
| `remote_patch_days` | 90 | Signaler les mises à jour de sécurité plus anciennes que ce nombre de jours (0 = jamais) |
| `remote_relay_pair` (2.7.2) | activé | Associer de nouveaux téléphones par la boîte aux lettres |
| `remote_invite_minutes` | 10 | Association de n'importe où : minutes avant l'expiration du QR code |
| `remote_invite_phones` | 1 | Association de n'importe où : téléphones admis par QR code |
| `chat_on` (2.5.8) | activé | Messagerie entre ce PC et les téléphones |
| `chat_between` | activé | Les téléphones peuvent s'écrire entre eux |
| `chat_read_only` | activé | Les téléphones en lecture seule peuvent écrire |
| `chat_road` | activé | Aussi en déplacement, via votre boîte Cloudflare |
| `chat_receipts` | activé | Montrer aux autres ce que j'ai lu |
| `chat_sound` | activé | Son pour les nouveaux messages |
| `chat_secret` | désactivé | Masquer les nouveaux messages (top secret) |
| `chat_enter` | activé | Entrée envoie, Maj + Entrée passe à la ligne |
| `chat_note` | `name` | Notification des nouveaux messages (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Les nouveaux messages s'autodétruisent après lecture (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Supprimer les messages de cet appareil après (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Les messages non distribués attendent (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nouvelle clé de lettre après (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Mêmes réglages sur tous les appareils: Partagé depuis la messagerie (`note` = Notification des nouveaux messages, `receipts` = Montrer aux autres ce que j'ai lu, `secret` = Masquer les nouveaux messages (top secret), `burn` = Les nouveaux messages s'autodétruisent après lecture, `keep` = Supprimer les messages de cet appareil après, `keys` = Nouvelle clé de lettre après, `groups` = Modifier les groupes depuis chaque appareil) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Mêmes réglages sur tous les appareils: Partagé depuis les autres réglages (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Garder un historique des pings |
| `ping_keep_days` | 365 | Garder les pings (jours). 0 = pour toujours. Au plus, les 4 000 mesures les plus récentes sont gardées. |
| `nb_way` (2.9.6) | `calm` | Quand le message doit-il arriver ? `calm` = Groupé, dès que plus rien n'arrive (recommandé), `every` = Groupé, à intervalle fixe, `daily` = Groupé, une fois par jour, `each` = Tout de suite, chacun séparément (beaucoup de messages) |
| `nb_kinds` | `free, game` | Ce qui est regroupé: `free` = Nouveaux paquets gratuits ajoutés, `game` = Un jeu a atteint son objectif, `other` = Tout le reste (événements Steam, prix, panne d'Internet…) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Rien de nouveau depuis (minutes) / Mais attendre au plus (minutes) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervalle (minutes) / À quelle heure (0–23) |
| `nb_names` | 5 | Nombre de paquets ou de jeux à nommer (0 = seulement le nombre) |
| `nb_ver_way` (4.0.2) | `pace` | Nouvelles versions de ce programme: `pace` = La première tout de suite, les suivantes regroupées (recommandé), `daily` = Groupé, une fois par jour, `each` = Tout de suite, chacun séparément (beaucoup de messages) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Message suivant au plus tôt après (heures) / À quelle heure (0–23) |
| `push_enabled` (1.8.8) | désactivé | Envoyer des messages au téléphone |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Ce qui est signalé: `game` = Un jeu a atteint son objectif, `finished` = Tout est terminé, `stopped` = Arrêté alors qu'il reste du travail, `standby` = En attente de nouveaux jeux, `free` = Nouveaux paquets gratuits ajoutés, `notice` = Événements Steam (soldes, autocollants, dates), `offline` = Alarme : le PC n'est plus joignable, `started` = Quelque chose a démarré |
| `push_topic` | – | Canal privé (à garder secret comme un mot de passe) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Serveur ntfy / Jeton d'accès (facultatif) |
| `push_offline_minutes` / `push_offline_running` | 30 / activé | Alarme hors ligne après (minutes) / Alarme hors ligne seulement si quelque chose tourne |
| `push_names` / `push_pc_name` | activé / désactivé | Mentionner le nom des jeux / Mentionner le nom de ce PC |
| `push_collect_minutes` | 5 | Regrouper les jeux terminés pendant (minutes, 0 = tout de suite) |
| `push_priority` | 3 | Importance (1 = sans son, 5 = urgent) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | désactivé / 22 / 8 | Heures calmes : arrivée sans son / Calme à partir de (heure) / Calme jusqu'à (heure) |
| `push_alarm_loud` | désactivé | L'alarme hors ligne peut sonner même alors |
| `push_day_max` | 100 | Nombre maximal de messages par jour |
| `push_click` | activé | Toucher un message ouvre notre application |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | désactivé | Messages vers Discord, Telegram et plus – Envoyer les messages ici (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Ce qui est signalé: `game` = Un jeu a atteint son objectif, `finished` = Tout est terminé, `stopped` = Arrêté alors qu'il reste du travail, `standby` = En attente de nouveaux jeux, `free` = Nouveaux paquets gratuits ajoutés, `event` = Événements Steam (soldes, autocollants, dates), `check` = Fil d'alerte : surveiller le temps de jeu, `limit` = Toutes les places Steam sont prises, `net` = Panne d'internet, `morning` = Rapport du matin, `price` = Alerte de prix, `giveaway` = Jeux gratuits d'autres boutiques, `release` = Calendrier des sorties, `news` = Actualités de vos jeux, `power` = Veille du PC, `started` = Quelque chose a démarré, `paid` = Prix payés (3.3.0), `cards` = Veille des cartes (3.3.1), `wish` = Liste de souhaits et alerte bonnes affaires (3.3.3), `saves` = Sauvegarder les parties automatiquement (3.3.4), `level` = Niveau Steam (3.3.5), `steam` = Contrôle de Steam (3.3.7), `shots` = Copier les captures automatiquement (3.3.8), `room` = Libérer de la place sur les disques pleins (3.4.0), `diary` = Journal de jeu (3.4.1), `trophy` = Vitrine à trophées (3.4.3), `pile` = Pile de la honte (3.4.4), `download` = Téléchargements Steam (3.4.6), `gone` = Plus en vente (3.4.7), `addon` = DLC de tes jeux (3.4.9), `players` = Nombre de joueurs (3.5.2), `cloud` = Sauvegardes dans le Steam Cloud (3.5.3), `mods` = Mods du Workshop (3.5.9), `shops` = Jeux d'autres boutiques (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | activé | Mentionner le nom des jeux |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | désactivé | Toujours arriver sans son |
| `out_discord_url` / `out_discord_card` | – / activé | Discord: URL du webhook (à garder secrète) / Sous forme de carte colorée plutôt que de texte simple |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Jeton de votre bot / Numéro du chat ou @canal / Sujet d'un groupe (numéro, 0 = aucun) |
| `out_home_way` | `panel` | Home Assistant: Arrive sous forme de: `panel` = Notification dans Home Assistant, `notify` = Message à un appareil (notify), `event` = Événement pour automatisations, `webhook` = Webhook (sans jeton) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adresse de Home Assistant / Jeton d'accès longue durée / Service, par exemple mobile_app_mon_telephone / ID du webhook (à garder secret) |
| `out_web_url` / `out_web_token` | – | Votre propre adresse (webhook): Adresse (https://…) / Jeton d'accès (facultatif, envoyé en Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON avec tous les détails, `slack` = Slack (aussi Mattermost, Rocket.Chat), `text` = Texte simple |
| `out_home_alive` / `out_web_alive` | 0 | Signe de vie toutes les (minutes, 0 = aucun) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | désactivé / 22 / 8 | Heures calmes : arrivée sans son / Calme à partir de (heure) / Calme jusqu'à (heure) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / désactivé / 200 | Regrouper les jeux terminés pendant (minutes, 0 = tout de suite) / Mentionner le nom de ce PC / Nombre maximal de messages par jour |
| `phone_login` (2.0.3) | activé | Connexion à Steam avec le téléphone: Autoriser la connexion avec le téléphone |
| `phone_login_keep` | activé | Conserver cette connexion chiffrée et la renouveler automatiquement |
| `phone_login_notify` | activé | Prévenir le téléphone quand une connexion est nécessaire |
| `phone_login_screen` | activé | Afficher le code QR sur l'écran du PC |
| `phone_login_warn` | activé | Prévenir tôt quand la connexion ne peut plus se renouveler seule |
| `phone_login_minutes` | 5 | Attendre la confirmation (minutes) (1–30) |
| `phone_login_name` | – | Nom affiché par Steam pour ce PC (vide = automatique) |
| `morning_enabled` (1.9.6) | activé | Rapport du matin: Envoyer le rapport |
| `morning_hour` / `morning_minute` | 8 / 0 | Heure (0–23) / Minute (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Ces jours-là |
| `morning_late_hours` | 6 | PC éteint : envoyer encore jusqu'à ce nombre d'heures plus tard (0 = uniquement à l'heure) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Contenu: `hours` = Heures jouées, `games` = Jeux avec le plus d'heures, `free` = Nouveaux jeux gratuits, `ach` = Nouveaux succès, `errors` = Erreurs, `now` = Ce qui tourne en ce moment, `total` = Temps de jeu total, `joke` = Un mot de la fin |
| `morning_top` | 3 | Nombre maximal de noms par ligne |
| `morning_skip_empty` | désactivé | Ne rien envoyer s'il ne s'est rien passé |
| `morning_phone` / `morning_desktop` | activé / désactivé | Message sur le téléphone / Message sur ce PC |
| `morning_push_names` | désactivé | Envoyer aussi les noms des jeux par le serveur push externe (ntfy) |

## Assistants IA (MCP)
| Clé | Défaut | Signification |
|---|---|---|
| `ai_enabled` | désactivé | assistants IA activés/désactivés |
| `ai_control` | désactivé | autoriser le contrôle (désactivé = lecture seule) |
| `ai_port` | 8766 | port (127.0.0.1 uniquement) |
| `ai_key` | – | clé de l'interface |
| `ai_blocked_tools` | `[]` | Ce qu'une IA peut utiliser: Décoche une ligne et aucune app IA ne la voit plus. Tout coché = recommandé. |
| `ai_max_page` | 200 | Entrées maximum par réponse (10–1000) |
| `ai_lock_tries` | 10 | Clés erronées avant blocage (3–100) |
| `ai_lock_seconds` | 60 | Durée du blocage en secondes (10–3600) |
| `ai_plugin_link` | désactivé | L'extension/le plugin Claude trouve seul l'adresse et la clé (un fichier réservé à ton compte utilisateur) |

## Extension de navigateur (2.7.8)

Montre sur les pages Steam du navigateur où en est un jeu ici : heures, objectif, succès, en cours ou non. Un clic le lance ou l'arrête.

| Clé | Défaut | Signification |
|---|---|---|
| `browser_enabled` | désactivé | Laisser entrer l'extension de navigateur |
| `browser_control` | activé | L'extension peut lancer et arrêter des jeux. Désactivé : elle regarde seulement. Elle ne peut jamais débloquer de succès, et les jeux exclus restent exclus. |
| `browser_port` | 8767 | port (127.0.0.1 uniquement) |
| `browser_key` | – | clé de l'interface |
| `browser_lock_tries` | 10 | Clés erronées avant blocage (3–100) |
| `browser_lock_seconds` | 60 | Durée du blocage en secondes (10–3600) |

## Ligne de commande et mode serveur (1.5.5)
| Clé | Défaut | Signification |
|---|---|---|
| `cli_enabled` | activé | Cette fenêtre répond à la ligne de commande (recommandé) |
| `cli_achievements` | activé | Les commandes peuvent lancer le déblocage de succès (à chaque fois seulement avec --yes) |
| `server_start` | `playtime` | Le mode serveur démarre `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minutes d'attente de Steam et de sa connexion au démarrage (0 = sans fin) |
| `server_check_seconds` | 60 | Secondes entre deux vérifications de la présence de Steam (0 = jamais) |
| `server_status_minutes` | 30 | Minutes entre deux lignes d'état dans le journal (0 = jamais) |
| `server_exit_when_done` | désactivé | Terminer le mode serveur quand il n'y a plus rien à faire |
| `server_remote` | activé | Le mode serveur gère aussi la télécommande mobile (si elle est activée) |
| `server_ai` | activé | Le mode serveur gère aussi les assistants IA (s'ils sont activés) |

## Caches
**Tout sous Paramètres → « Cache et catalogue Steam » :** les options de l’inventaire, de l’historique, des prix du marché, des packs de jeux, de ProtonDB, de la durée des jeux, des taux de succès, de la famille, des classements, des pings et des images étaient dispersées sur d’autres pages et fenêtres. Elles sont maintenant ici, triées par thème ; toutes vos valeurs restent inchangées. (2.4.3)

| Clé | Défaut | Signification |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = mémoire uniquement, reconstruit à chaque démarrage (1.3.1) |
| `catalog_memory` | `auto` | part du catalogue Steam gardée en RAM : `full` = tout, `part` = seulement la partie active, `auto` = selon la RAM installée (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto` : tout en RAM à partir de ce nombre de Go (2–1024) |
| `catalog_memory_entries` | `5000` | `part` : apps dont toutes les données restent en RAM (500–400000) |
| `cache_refresh` | `{}` | règle d'actualisation par cache : `auto`, `never` ou toutes les N `minutes`/`hours`/`days` une fois complet ; minimum 60 min (catalogue, vérification du profil, Free Packages) ou 15 min (1.3.1) |
| `catalog_prices` | `false` | conserver le prix actuel et le plus bas historique de chaque application payante du catalogue, au plus une fois par jour (1.3.1) |
| `profile_scan_scope` | `catalog` | jeux couverts par la vérification du profil Steam : `library` = seulement ta bibliothèque, `catalog` = ta bibliothèque, puis le reste du catalogue Steam (recommandé) ; ses réponses restent fraîches au moins 7 jours, quoi que dise `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | secondes entre deux pages du Store pour la vérification du profil Steam, 1–60 (1.4.6) |

## Plannings d'idle
| Clé | Défaut | Signification |
|---|---|---|
| `schedule_enabled` | `false` | plannings activés/désactivés (1.3.8) |
| `schedule_rules` | `[]` | jusqu'à 50 règles : `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = lundi), `start`/`end` (`HH:MM`, fin avant début = après minuit, égal = toute la journée), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`AAAA-MM-JJ[ HH:MM]`), `max_parallel` (0 = inchangé) |
| `schedule_modes` | `{}` | par fonction : `outside` (`pause`, `stop`, `ignore`) et `auto_start` |
| `schedule_log` | `true` | écrire chaque changement dans le journal |
| `schedule_apply_parallel` | `true` | les règles peuvent réduire le nombre de jeux simultanés |

## Journal
| Clé | Défaut | Signification |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | découper le journal à cette taille, 0 = jamais |
| `log_keep_files` | 3 | anciennes parties gardées, 0 = toutes |

## Éditeur de statistiques et de succès (1.3.7)
| Clé | Défaut | Signification |
|---|---|---|
| `stats_editor_enabled` | `true` | proposer l'éditeur de statistiques (clic droit → *Modifier les statistiques*) |
| `stats_confirm` | `always` | demander avant d'enregistrer : `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | respecter le min./max. du jeu |
| `stats_respect_increment_only` | `true` | respecter « ne peut qu'augmenter » (`false` = seulement avertir) |
| `stats_respect_max_change` | `true` | avertir des sauts plus grands que ce que le jeu autorise par sauvegarde |
| `stats_edit_protected` | `false` | modifier quand même les statistiques protégées |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | afficher les statistiques protégées / les moyennes |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | avertir à partir d'un changement de ce pourcentage / de ce montant, 0 = jamais |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | sauvegarder avant d'enregistrer / sauvegardes gardées par jeu, 0 = toutes |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | afficher *Tout réinitialiser* / réinitialiser aussi les succès |
| `stats_save_wait_seconds` | 5 | secondes d'attente jusqu'à l'enregistrement par Steam |
| `stats_float_decimals` | 2 | décimales affichées |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | demander avant de débloquer/verrouiller / charger les pourcentages globaux |
| `achv_default_filter` | `all` | filtre à l'ouverture : `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | modifier quand même les succès protégés |
| `achv_allow_closed` | `false` | Essayer aussi les succès de DLC manquants et archivés (2.5.9) |
