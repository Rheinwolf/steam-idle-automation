"""Texts of "Inventory & market" (v4.0.4, v4.3.2) in all 17 languages, merged into :data:`i18n.TEXTS`.

``KEYS`` names the lines of every language block, in the same order. The Flutter app uses the same
wording: ``packaging/gen_market_texts.py`` writes its tables from here.
"""
from __future__ import annotations

KEYS = """mk_comma mk_open mk_title mk_hint mk_tab_items mk_tab_badges mk_tab_listings mk_tab_options
mk_col_name mk_col_game mk_col_kind mk_col_count mk_col_price mk_col_net mk_col_gems mk_col_better mk_col_note
mk_col_set mk_col_level mk_col_state
mk_kind_card mk_kind_foil mk_kind_booster mk_kind_background mk_kind_emoticon mk_kind_gems mk_kind_other
mk_better_sell mk_better_gems mk_locked
mk_load mk_prices mk_gems mk_suggest mk_sell mk_grind mk_craft mk_set mk_cancel mk_stop mk_open_market
mk_loading mk_waiting mk_stopped mk_summary mk_no_wallet mk_pricing mk_gemming mk_badge_summary mk_set_summary
mk_listing_summary mk_selling mk_sold mk_confirm_app mk_sell_broke mk_cancelling mk_grinding mk_ground mk_crafted
mk_state_ready mk_state_missing mk_state_done mk_state_waiting mk_state_listed
mk_err_login mk_err_limit mk_err_refused mk_err_unknown mk_err_private mk_err_offline
mk_plan_title mk_plan_text mk_plan_yes mk_plan_empty mk_skipped
mk_skip_not_marketable mk_skip_foil mk_skip_excluded mk_skip_kept mk_skip_no_price mk_skip_too_cheap mk_skip_review
mk_skip_limit mk_skip_stack
mk_ask_grind mk_ask_craft mk_ask_cancel mk_select_first mk_sell_off mk_destroy_off
mk_opt_sell_enabled mk_opt_strategy mk_opt_undercut mk_opt_adjust_percent mk_opt_min_price mk_opt_review_above
mk_opt_keep_copies mk_opt_keep_foil mk_opt_kinds mk_opt_exclude mk_opt_daily_items mk_opt_daily_value
mk_opt_price_pause mk_opt_sell_pause mk_opt_backoff_minutes mk_opt_price_hours mk_opt_currency mk_opt_destroy_enabled
mk_strategy_lowest mk_strategy_undercut mk_strategy_median mk_strategy_higher
cards_order cards_order_fewest_drops cards_order_most_drops cards_order_least_played cards_order_most_played
cards_order_name cards_order_appid cards_order_random cards_warmup_hours cards_warmup_parallel mk_col_ask
mk_tab_boosters mk_col_order mk_col_cost mk_col_worth mk_col_profit mk_orders mk_sell_order mk_unpack mk_reprice
mk_create mk_ordering mk_order_note mk_price_title mk_price_text mk_price_yes mk_price_empty mk_repricing
mk_repriced mk_booster_summary mk_ask_create mk_creating mk_created mk_ask_unpack mk_unpacking mk_unpacked
mk_state_hold mk_state_possible mk_state_later mk_state_gems mk_err_currency mk_err_cooldown mk_skip_no_order
mk_skip_order_low mk_skip_waiting mk_skip_same mk_skip_cheapest mk_skip_drop mk_skip_raise mk_skip_young
mk_skip_currency mk_skip_later mk_skip_gems mk_skip_many mk_opt_orders_with_prices mk_opt_order_min_percent
mk_opt_order_levels mk_opt_reprice_raise mk_opt_reprice_max_drop mk_opt_reprice_min_change mk_opt_reprice_min_days
mk_opt_booster_keep mk_opt_booster_gems_keep mk_opt_booster_untradable mk_opt_booster_max""".split()

_BLOCKS = {
"en": """
.
Inventory & market
Inventory, badges and market
Your Steam items with market price, gem value and badge progress. Reading changes nothing. Nothing is sold until you allow it under Options and confirm the exact list. Steam then asks for every listing again in its own mobile app. Everything stays on this computer.
Inventory
Badges
My listings
Options
Item
Game
Kind
Pieces
Cheapest offer
You get
Gems
Better
Note
Cards
Level
State
Card
Foil card
Booster pack
Background
Emoticon
Gems
Other
sell
gems
not sellable
Load
Get prices
Get gem values
Suggest
Sell …
Turn into gems …
Craft badge …
Missing cards
Take back …
Stop
Open on the market
Asking Steam …
Steam says: too many requests. Waiting {minutes} min, then it goes on.
Stopped.
{lines} different items, {pieces} pieces, worth about {value} after fees (as far as prices are known).
Steam did not show a wallet, so selling is not possible right now.
Prices: {n} of {total}
Gem values: {n} of {total}
{n} badges with cards: {ready} ready to craft, {almost} with one card missing.
{name}: {missing} card(s) missing, together about {cost} ({unknown} without a price).
{n} listings, {waiting} waiting for your confirmation, together {value} for you.
Listed: {n} of {total} · {name}
{n} of {total} listed.
Please confirm {n} listing(s) in the Steam app or by e-mail.
Stopped at “{name}” after {n} of {total}: {error} It is not tried again on its own. Look at “My listings” first.
Taken back: {n} of {total}
Turned into gems: {n} of {total}
{n} item(s) turned into {gems} gems.
Badge crafted: {name}
ready to craft
{n} missing
complete
waiting for confirmation
on the market
Steam Community does not see your login. Log in again in the Free Packages tab.
Steam says: too many requests. Please try again later.
Steam refused:
Steam did not give a usable answer.
Steam does not hand out the inventory.
No connection to Steam.
List these items?
{pieces} item(s): buyers pay {gross}, you get {net} after Steam's fees. Each price below is per piece.
List now
Nothing to list with these rules.
Left out ({n}):
cannot be sold (now)
foil cards stay
game is excluded
copies that stay
no market price
below the lowest price
expensive: select it alone
daily limit reached
stack, sell it on Steam
Turn {n} item(s) into {gems} gems? This cannot be undone.
Craft “{name}”? This uses up one full set of cards and cannot be undone.
Take {n} listing(s) off the market? The items return to your inventory.
Please select something in the list first.
Selling is switched off. You can allow it under Options.
This cannot be undone and is therefore switched off. You can allow it under Options.
Allow selling (always with a preview and a question)
Price rule
Undercut by (cents)
Raise or lower the price (%)
Lowest price the buyer pays
Above this price only one at a time (0 = off)
Copies of each item that stay
Never sell foil cards
“Suggest” picks
Never sell items of these games (AppIDs)
Pieces per day at most (0 = no limit)
Amount per day at most (0 = no limit)
Pause between prices (seconds)
Pause between sales (seconds)
Wait after “too many requests” (minutes)
Use a price for (hours)
Currency while the wallet is unknown
Allow gems, badges and booster packs (cannot be undone)
same as the cheapest offer
just below the cheapest offer
median of the recent sales
the higher of offer and median
Order:
fewest drops first
most drops first
least played first
most played first
by name
by AppID
random
Warm-up: first run games below this many hours together (0 = off):
Games at the same time during the warm-up:
Your price
Booster packs
Highest buy order
Costs (gems)
Gems are worth
Profit
Get buy orders
Sell to buy orders …
Open booster …
New price …
Make booster …
Buy orders: {n} of {total}
Every piece gets the price of the buy order it meets and is usually sold at once. If that order is gone by then, the piece stays on the market at this price. It is never sold for less.
Change these prices?
New prices for {n} listing(s). Your share changes from {old} to {new} in total.
Change now
Nothing to change with these rules.
Price changed: {n} of {total} · {name}
{n} of {total} prices changed.
{n} games, {ready} can be made now. Gems: {gems}, of these tradable: {tradable}.
Make {n} booster pack(s) for {gems} gems? This cannot be undone.
Boosters made: {n} of {total} · {name}
{n} of {total} booster packs made. Gems left: {gems}.
Open {n} booster pack(s)? Each one turns into its cards. This cannot be undone.
Boosters opened: {n} of {total} · {name}
{n} of {total} booster packs opened. You got: {cards}
on hold by Steam
can be made
available again: {when}
not enough gems
Steam answered in another currency than your wallet.
This price was changed too often. Please wait:
nobody wants to buy it right now
buy order too low
still waits for Steam
price already fits
you are already the cheapest
would drop too far
raising is switched off
listed too recently
other currency
not possible yet
not enough gems
limit per run reached
“Get prices” also asks for the highest buy order
Sell to a buy order only from this share of the cheapest offer (%, 0 = always)
How many price steps of buy orders are used
New prices may also be higher
Never lower a price by more than (%)
Leave smaller price changes alone (cents)
Only listings that are at least this many days old
Booster packs of each game that stay closed
Gems that are kept
Also use gems that make an untradable pack
Booster packs made in one go at most (0 = no limit)
""",
"de": """
,
Inventar & Markt
Inventar, Abzeichen und Markt
Deine Steam-Gegenstände mit Marktpreis, Edelstein-Wert und Abzeichen-Fortschritt. Ansehen ändert nichts. Verkauft wird erst, wenn du es unter Optionen erlaubst und die genaue Liste bestätigst. Danach fragt Steam jedes Angebot noch einmal in der eigenen Handy-App ab. Alles bleibt auf diesem Computer.
Inventar
Abzeichen
Meine Angebote
Optionen
Gegenstand
Spiel
Art
Stück
Günstigstes Angebot
Du bekommst
Edelsteine
Besser
Hinweis
Karten
Stufe
Status
Karte
Glanzkarte
Booster-Pack
Hintergrund
Emoticon
Edelsteine
Sonstiges
verkaufen
Edelsteine
nicht verkäuflich
Laden
Preise holen
Edelstein-Werte holen
Vorschlagen
Verkaufen …
In Edelsteine umwandeln …
Abzeichen herstellen …
Fehlende Karten
Zurückziehen …
Stoppen
Auf dem Markt öffnen
Frage Steam …
Steam meldet: zu viele Anfragen. Ich warte {minutes} Min., dann geht es weiter.
Gestoppt.
{lines} verschiedene Gegenstände, {pieces} Stück, nach Gebühren etwa {value} wert (soweit Preise bekannt sind).
Steam hat kein Guthabenkonto gezeigt, deshalb ist Verkaufen gerade nicht möglich.
Preise: {n} von {total}
Edelstein-Werte: {n} von {total}
{n} Abzeichen mit Karten: {ready} herstellbar, bei {almost} fehlt nur eine Karte.
{name}: {missing} Karte(n) fehlen, zusammen etwa {cost} ({unknown} ohne Preis).
{n} Angebote, {waiting} warten auf deine Bestätigung, zusammen {value} für dich.
Angeboten: {n} von {total} · {name}
{n} von {total} angeboten.
Bitte bestätige {n} Angebot(e) in der Steam-App oder per E-Mail.
Bei „{name}“ nach {n} von {total} angehalten: {error} Es wird nicht von selbst wiederholt. Sieh zuerst unter „Meine Angebote“ nach.
Zurückgezogen: {n} von {total}
Umgewandelt: {n} von {total}
{n} Gegenstand/Gegenstände in {gems} Edelsteine umgewandelt.
Abzeichen hergestellt: {name}
herstellbar
{n} fehlen
vollständig
wartet auf Bestätigung
auf dem Markt
Die Steam Community sieht deinen Login nicht. Melde dich im Gratis-Pakete-Tab neu an.
Steam meldet: zu viele Anfragen. Bitte später noch einmal versuchen.
Steam hat abgelehnt:
Steam hat keine brauchbare Antwort gegeben.
Steam gibt das Inventar nicht heraus.
Keine Verbindung zu Steam.
Diese Gegenstände anbieten?
{pieces} Stück: Käufer zahlen {gross}, du bekommst {net} nach Steams Gebühren. Die Preise unten gelten pro Stück.
Jetzt anbieten
Mit diesen Regeln gibt es nichts anzubieten.
Ausgelassen ({n}):
(gerade) nicht verkäuflich
Glanzkarten bleiben
Spiel ist ausgeschlossen
Exemplare, die bleiben
kein Marktpreis
unter dem niedrigsten Preis
teuer: einzeln auswählen
Tagesgrenze erreicht
Stapel, bitte bei Steam verkaufen
{n} Gegenstand/Gegenstände in {gems} Edelsteine umwandeln? Das lässt sich nicht rückgängig machen.
„{name}“ herstellen? Das verbraucht einen vollständigen Kartensatz und lässt sich nicht rückgängig machen.
{n} Angebot(e) vom Markt nehmen? Die Gegenstände kommen zurück ins Inventar.
Bitte zuerst etwas in der Liste auswählen.
Verkaufen ist ausgeschaltet. Unter Optionen kannst du es erlauben.
Das lässt sich nicht rückgängig machen und ist deshalb ausgeschaltet. Unter Optionen kannst du es erlauben.
Verkaufen erlauben (immer mit Vorschau und Rückfrage)
Preisregel
Unterbieten um (Cent)
Preis anheben oder senken (%)
Niedrigster Preis, den der Käufer zahlt
Über diesem Preis nur einzeln (0 = aus)
Exemplare jedes Gegenstands, die bleiben
Glanzkarten nie verkaufen
„Vorschlagen“ wählt
Gegenstände dieser Spiele nie verkaufen (AppIDs)
Höchstens Stück pro Tag (0 = ohne Grenze)
Höchstens Betrag pro Tag (0 = ohne Grenze)
Pause zwischen Preisen (Sekunden)
Pause zwischen Verkäufen (Sekunden)
Wartezeit nach „zu viele Anfragen“ (Minuten)
Einen Preis verwenden für (Stunden)
Währung, solange das Guthabenkonto unbekannt ist
Edelsteine, Abzeichen und Booster erlauben (nicht umkehrbar)
wie das günstigste Angebot
knapp unter dem günstigsten Angebot
Median der letzten Verkäufe
der höhere Wert aus Angebot und Median
Reihenfolge:
wenigste Drops zuerst
meiste Drops zuerst
am wenigsten gespielt zuerst
am meisten gespielt zuerst
nach Name
nach AppID
zufällig
Aufwärmen: Spiele unter so vielen Stunden zuerst gemeinsam laufen lassen (0 = aus):
Spiele gleichzeitig beim Aufwärmen:
Dein Preis
Booster-Packs
Höchstes Kaufgebot
Kostet (Edelsteine)
Edelsteine sind wert
Gewinn
Kaufgebote holen
An Kaufgebote verkaufen …
Booster öffnen …
Neuer Preis …
Booster herstellen …
Kaufgebote: {n} von {total}
Jedes Stück bekommt den Preis des Kaufgebots, auf das es trifft, und ist meist sofort verkauft. Ist das Gebot bis dahin weg, bleibt das Stück zu diesem Preis auf dem Markt. Billiger wird es nie verkauft.
Diese Preise ändern?
Neue Preise für {n} Angebot(e). Dein Anteil ändert sich zusammen von {old} auf {new}.
Jetzt ändern
Nach diesen Regeln gibt es nichts zu ändern.
Preis geändert: {n} von {total} · {name}
{n} von {total} Preisen geändert.
{n} Spiele, {ready} sind jetzt möglich. Edelsteine: {gems}, davon handelbar: {tradable}.
{n} Booster-Pack(s) für {gems} Edelsteine herstellen? Das lässt sich nicht rückgängig machen.
Booster hergestellt: {n} von {total} · {name}
{n} von {total} Booster-Packs hergestellt. Edelsteine übrig: {gems}.
{n} Booster-Pack(s) öffnen? Aus jedem werden seine Karten. Das lässt sich nicht rückgängig machen.
Booster geöffnet: {n} von {total} · {name}
{n} von {total} Booster-Packs geöffnet. Du hast bekommen: {cards}
von Steam zurückgehalten
herstellbar
wieder möglich: {when}
zu wenig Edelsteine
Steam hat in einer anderen Währung geantwortet als deine Wallet.
Dieser Preis wurde zu oft geändert. Bitte warten:
im Moment will es niemand kaufen
Kaufgebot zu niedrig
wartet noch bei Steam
Preis passt schon
du bist schon am günstigsten
würde zu stark sinken
Erhöhen ist ausgeschaltet
zu kurz auf dem Markt
andere Währung
noch nicht wieder möglich
zu wenig Edelsteine
Grenze pro Durchgang erreicht
„Preise holen“ fragt auch das höchste Kaufgebot ab
An ein Kaufgebot nur ab diesem Anteil des günstigsten Angebots verkaufen (%, 0 = immer)
So viele Preisstufen der Kaufgebote nutzen
Neue Preise dürfen auch höher sein
Einen Preis nie um mehr senken als (%)
Kleinere Preisänderungen auslassen (Cent)
Nur Angebote, die mindestens so viele Tage alt sind
Booster-Packs je Spiel, die geschlossen bleiben
Edelsteine, die übrig bleiben sollen
Auch Edelsteine nutzen, die ein nicht handelbares Pack ergeben
Höchstens so viele Booster-Packs auf einmal herstellen (0 = keine Grenze)
""",
"fr": """
,
Inventaire et marché
Inventaire, badges et marché
Tes objets Steam avec prix du marché, valeur en gemmes et progression des badges. Consulter ne change rien. Rien n'est vendu tant que tu ne l'autorises pas dans Options et que tu ne confirmes pas la liste exacte. Steam redemande ensuite chaque annonce dans sa propre application mobile. Tout reste sur cet ordinateur.
Inventaire
Badges
Mes annonces
Options
Objet
Jeu
Type
Pièces
Offre la moins chère
Tu reçois
Gemmes
Mieux
Remarque
Cartes
Niveau
État
Carte
Carte brillante
Paquet booster
Arrière-plan
Émoticône
Gemmes
Autre
vendre
gemmes
non vendable
Charger
Obtenir les prix
Obtenir les valeurs en gemmes
Suggérer
Vendre …
Convertir en gemmes …
Fabriquer le badge …
Cartes manquantes
Retirer …
Arrêter
Ouvrir sur le marché
Interrogation de Steam …
Steam signale : trop de requêtes. Attente de {minutes} min, puis reprise.
Arrêté.
{lines} objets différents, {pieces} pièces, environ {value} après frais (pour les prix connus).
Steam n'a pas montré de porte-monnaie, la vente est donc impossible pour le moment.
Prix : {n} sur {total}
Valeurs en gemmes : {n} sur {total}
{n} badges avec cartes : {ready} à fabriquer, {almost} auxquels il manque une seule carte.
{name} : {missing} carte(s) manquante(s), environ {cost} en tout ({unknown} sans prix).
{n} annonces, {waiting} en attente de ta confirmation, {value} pour toi en tout.
Mis en vente : {n} sur {total} · {name}
{n} sur {total} mis en vente.
Confirme {n} annonce(s) dans l'application Steam ou par e-mail.
Arrêt à « {name} » après {n} sur {total} : {error} Aucune nouvelle tentative automatique. Regarde d'abord « Mes annonces ».
Retirées : {n} sur {total}
Convertis en gemmes : {n} sur {total}
{n} objet(s) converti(s) en {gems} gemmes.
Badge fabriqué : {name}
prêt à fabriquer
{n} manquante(s)
complet
en attente de confirmation
sur le marché
La communauté Steam ne voit pas ta connexion. Reconnecte-toi dans l'onglet Packs gratuits.
Steam signale : trop de requêtes. Réessaie plus tard.
Steam a refusé :
Steam n'a pas donné de réponse exploitable.
Steam ne communique pas l'inventaire.
Pas de connexion à Steam.
Mettre ces objets en vente ?
{pieces} pièce(s) : les acheteurs paient {gross}, tu reçois {net} après les frais de Steam. Les prix ci-dessous sont à la pièce.
Mettre en vente
Rien à vendre avec ces règles.
Écartés ({n}) :
non vendable (pour l'instant)
les cartes brillantes restent
jeu exclu
exemplaires conservés
pas de prix du marché
sous le prix minimum
cher : à sélectionner seul
limite du jour atteinte
pile, à vendre sur Steam
Convertir {n} objet(s) en {gems} gemmes ? C'est irréversible.
Fabriquer « {name} » ? Cela consomme un jeu complet de cartes et c'est irréversible.
Retirer {n} annonce(s) du marché ? Les objets reviennent dans ton inventaire.
Sélectionne d'abord quelque chose dans la liste.
La vente est désactivée. Tu peux l'autoriser dans Options.
C'est irréversible et donc désactivé. Tu peux l'autoriser dans Options.
Autoriser la vente (toujours avec aperçu et question)
Règle de prix
Passer sous l'offre de (centimes)
Augmenter ou baisser le prix (%)
Prix minimum payé par l'acheteur
Au-dessus de ce prix, un seul à la fois (0 = désactivé)
Exemplaires de chaque objet à garder
Ne jamais vendre les cartes brillantes
« Suggérer » choisit
Ne jamais vendre les objets de ces jeux (AppID)
Pièces par jour au maximum (0 = sans limite)
Montant par jour au maximum (0 = sans limite)
Pause entre les prix (secondes)
Pause entre les ventes (secondes)
Attente après « trop de requêtes » (minutes)
Utiliser un prix pendant (heures)
Devise tant que le porte-monnaie est inconnu
Autoriser gemmes, badges et boosters (irréversible)
comme l'offre la moins chère
juste sous l'offre la moins chère
médiane des ventes récentes
le plus élevé entre offre et médiane
Ordre :
moins de cartes à obtenir d'abord
plus de cartes à obtenir d'abord
moins joués d'abord
plus joués d'abord
par nom
par AppID
aléatoire
Échauffement : lancer d'abord ensemble les jeux sous ce nombre d'heures (0 = désactivé) :
Jeux simultanés pendant l'échauffement :
Ton prix
Boosters
Meilleure offre d’achat
Coût (gemmes)
Valeur des gemmes
Bénéfice
Obtenir les offres d’achat
Vendre aux offres d’achat …
Ouvrir le booster …
Nouveau prix …
Créer un booster …
Offres d’achat : {n} sur {total}
Chaque pièce reçoit le prix de l’offre d’achat correspondante et est en général vendue aussitôt. Si cette offre a disparu entre-temps, la pièce reste sur le marché à ce prix. Elle n’est jamais vendue moins cher.
Modifier ces prix ?
Nouveaux prix pour {n} annonce(s). Ta part totale passe de {old} à {new}.
Modifier maintenant
Rien à modifier avec ces règles.
Prix modifié : {n} sur {total} · {name}
{n} prix sur {total} modifiés.
{n} jeux, {ready} possibles maintenant. Gemmes : {gems}, dont échangeables : {tradable}.
Créer {n} booster(s) pour {gems} gemmes ? C’est irréversible.
Boosters créés : {n} sur {total} · {name}
{n} boosters sur {total} créés. Gemmes restantes : {gems}.
Ouvrir {n} booster(s) ? Chacun est remplacé par ses cartes. C’est irréversible.
Boosters ouverts : {n} sur {total} · {name}
{n} boosters sur {total} ouverts. Tu as reçu : {cards}
retenu par Steam
peut être créé
de nouveau possible : {when}
pas assez de gemmes
Steam a répondu dans une autre devise que celle de ton portefeuille.
Ce prix a été modifié trop souvent. Patiente :
personne ne veut l’acheter en ce moment
offre d’achat trop basse
encore en attente chez Steam
le prix convient déjà
tu es déjà le moins cher
baisserait trop
la hausse est désactivée
en vente depuis trop peu de temps
autre devise
pas encore possible
pas assez de gemmes
limite par passage atteinte
« Obtenir les prix » demande aussi la meilleure offre d’achat
Vendre à une offre d’achat seulement à partir de cette part de l’offre la moins chère (%, 0 = toujours)
Nombre de paliers de prix des offres d’achat utilisés
Les nouveaux prix peuvent aussi être plus élevés
Ne jamais baisser un prix de plus de (%)
Ignorer les changements de prix plus petits (centimes)
Seulement les annonces datant d’au moins (jours)
Boosters de chaque jeu qui restent fermés
Gemmes à conserver
Utiliser aussi les gemmes qui donnent un booster non échangeable
Boosters créés en une fois au maximum (0 = sans limite)
""",
"es": """
,
Inventario y mercado
Inventario, insignias y mercado
Tus artículos de Steam con precio de mercado, valor en gemas y progreso de insignias. Mirar no cambia nada. No se vende nada hasta que lo permitas en Opciones y confirmes la lista exacta. Después Steam vuelve a preguntar por cada anuncio en su propia app móvil. Todo se queda en este ordenador.
Inventario
Insignias
Mis anuncios
Opciones
Artículo
Juego
Tipo
Unidades
Oferta más barata
Recibes
Gemas
Mejor
Nota
Cromos
Nivel
Estado
Cromo
Cromo reflectante
Paquete de refuerzo
Fondo
Emoticono
Gemas
Otro
vender
gemas
no se puede vender
Cargar
Obtener precios
Obtener valor en gemas
Sugerir
Vender …
Convertir en gemas …
Fabricar insignia …
Cromos que faltan
Retirar …
Detener
Abrir en el mercado
Preguntando a Steam …
Steam dice: demasiadas solicitudes. Espero {minutes} min y sigo.
Detenido.
{lines} artículos distintos, {pieces} unidades, unos {value} tras comisiones (según los precios conocidos).
Steam no ha mostrado ninguna cartera, así que ahora no se puede vender.
Precios: {n} de {total}
Valores en gemas: {n} de {total}
{n} insignias con cromos: {ready} listas para fabricar, a {almost} les falta un solo cromo.
{name}: faltan {missing} cromo(s), unos {cost} en total ({unknown} sin precio).
{n} anuncios, {waiting} esperan tu confirmación, en total {value} para ti.
Puestos a la venta: {n} de {total} · {name}
{n} de {total} puestos a la venta.
Confirma {n} anuncio(s) en la app de Steam o por correo.
Detenido en «{name}» tras {n} de {total}: {error} No se repite automáticamente. Mira primero en «Mis anuncios».
Retirados: {n} de {total}
Convertidos en gemas: {n} de {total}
{n} artículo(s) convertidos en {gems} gemas.
Insignia fabricada: {name}
lista para fabricar
faltan {n}
completa
esperando confirmación
en el mercado
La comunidad de Steam no ve tu sesión. Vuelve a iniciar sesión en la pestaña Paquetes gratis.
Steam dice: demasiadas solicitudes. Inténtalo más tarde.
Steam lo ha rechazado:
Steam no ha dado una respuesta útil.
Steam no entrega el inventario.
Sin conexión con Steam.
¿Poner a la venta estos artículos?
{pieces} unidad(es): los compradores pagan {gross}, tú recibes {net} tras las comisiones de Steam. Los precios de abajo son por unidad.
Poner a la venta
Con estas reglas no hay nada que vender.
Descartados ({n}):
no se puede vender (ahora)
los cromos reflectantes se quedan
juego excluido
copias que se quedan
sin precio de mercado
por debajo del precio mínimo
caro: selecciónalo solo
límite diario alcanzado
montón, véndelo en Steam
¿Convertir {n} artículo(s) en {gems} gemas? No se puede deshacer.
¿Fabricar «{name}»? Gasta un juego completo de cromos y no se puede deshacer.
¿Retirar {n} anuncio(s) del mercado? Los artículos vuelven a tu inventario.
Primero selecciona algo en la lista.
La venta está desactivada. Puedes permitirla en Opciones.
No se puede deshacer y por eso está desactivado. Puedes permitirlo en Opciones.
Permitir vender (siempre con vista previa y pregunta)
Regla de precio
Rebajar en (céntimos)
Subir o bajar el precio (%)
Precio mínimo que paga el comprador
Por encima de este precio, solo de uno en uno (0 = desactivado)
Copias de cada artículo que se quedan
No vender nunca cromos reflectantes
«Sugerir» elige
No vender nunca artículos de estos juegos (AppID)
Unidades al día como máximo (0 = sin límite)
Importe al día como máximo (0 = sin límite)
Pausa entre precios (segundos)
Pausa entre ventas (segundos)
Espera tras «demasiadas solicitudes» (minutos)
Usar un precio durante (horas)
Moneda mientras no se conozca la cartera
Permitir gemas, insignias y sobres (no se puede deshacer)
igual que la oferta más barata
justo por debajo de la oferta más barata
mediana de las ventas recientes
el mayor entre oferta y mediana
Orden:
primero los de menos cromos pendientes
primero los de más cromos pendientes
primero los menos jugados
primero los más jugados
por nombre
por AppID
aleatorio
Calentamiento: ejecutar primero juntos los juegos con menos de estas horas (0 = desactivado):
Juegos a la vez durante el calentamiento:
Tu precio
Sobres de cromos
Mejor orden de compra
Coste (gemas)
Valor de las gemas
Beneficio
Obtener órdenes de compra
Vender a órdenes de compra …
Abrir sobre …
Nuevo precio …
Crear sobre …
Órdenes de compra: {n} de {total}
Cada pieza recibe el precio de la orden de compra que le toca y normalmente se vende al instante. Si esa orden ya no existe, la pieza queda en el mercado a ese precio. Nunca se vende por menos.
¿Cambiar estos precios?
Nuevos precios para {n} anuncio(s). Tu parte total pasa de {old} a {new}.
Cambiar ahora
No hay nada que cambiar con estas reglas.
Precio cambiado: {n} de {total} · {name}
{n} de {total} precios cambiados.
{n} juegos, {ready} se pueden crear ahora. Gemas: {gems}, de ellas intercambiables: {tradable}.
¿Crear {n} sobre(s) por {gems} gemas? No se puede deshacer.
Sobres creados: {n} de {total} · {name}
{n} de {total} sobres creados. Gemas restantes: {gems}.
¿Abrir {n} sobre(s)? Cada uno se convierte en sus cromos. No se puede deshacer.
Sobres abiertos: {n} de {total} · {name}
{n} de {total} sobres abiertos. Has recibido: {cards}
retenido por Steam
se puede crear
disponible de nuevo: {when}
faltan gemas
Steam respondió en una moneda distinta a la de tu cartera.
Este precio se ha cambiado demasiadas veces. Espera:
ahora mismo nadie quiere comprarlo
orden de compra demasiado baja
aún en espera en Steam
el precio ya es correcto
ya eres el más barato
bajaría demasiado
subir está desactivado
publicado hace muy poco
otra moneda
aún no es posible
faltan gemas
límite por pasada alcanzado
«Obtener precios» también pide la mejor orden de compra
Vender a una orden de compra solo desde esta parte de la oferta más barata (%, 0 = siempre)
Cuántos niveles de precio de las órdenes de compra se usan
Los precios nuevos también pueden ser más altos
No bajar nunca un precio más de (%)
Ignorar cambios de precio menores (céntimos)
Solo anuncios con al menos estos días
Sobres de cada juego que quedan cerrados
Gemas que se conservan
Usar también gemas que dan un sobre no intercambiable
Máximo de sobres creados de una vez (0 = sin límite)
""",
"it": """
,
Inventario e mercato
Inventario, medaglie e mercato
I tuoi oggetti Steam con prezzo di mercato, valore in gemme e avanzamento delle medaglie. Guardare non cambia nulla. Non si vende nulla finché non lo consenti in Opzioni e non confermi l'elenco esatto. Poi Steam chiede di nuovo conferma di ogni annuncio nella propria app mobile. Tutto resta su questo computer.
Inventario
Medaglie
I miei annunci
Opzioni
Oggetto
Gioco
Tipo
Pezzi
Offerta più bassa
Ricevi
Gemme
Meglio
Nota
Carte
Livello
Stato
Carta
Carta foil
Pacchetto di espansione
Sfondo
Emoticon
Gemme
Altro
vendere
gemme
non vendibile
Carica
Ottieni prezzi
Ottieni valori in gemme
Suggerisci
Vendi …
Trasforma in gemme …
Crea medaglia …
Carte mancanti
Ritira …
Ferma
Apri sul mercato
Chiedo a Steam …
Steam dice: troppe richieste. Attendo {minutes} min, poi continuo.
Fermato.
{lines} oggetti diversi, {pieces} pezzi, circa {value} al netto delle commissioni (per i prezzi noti).
Steam non ha mostrato un portafoglio, quindi al momento non si può vendere.
Prezzi: {n} di {total}
Valori in gemme: {n} di {total}
{n} medaglie con carte: {ready} pronte da creare, a {almost} manca una sola carta.
{name}: mancano {missing} carte, circa {cost} in tutto ({unknown} senza prezzo).
{n} annunci, {waiting} in attesa della tua conferma, in tutto {value} per te.
Messi in vendita: {n} di {total} · {name}
{n} di {total} messi in vendita.
Conferma {n} annunci nell'app Steam o via e-mail.
Fermato a “{name}” dopo {n} di {total}: {error} Non viene ripetuto da solo. Guarda prima in “I miei annunci”.
Ritirati: {n} di {total}
Trasformati in gemme: {n} di {total}
{n} oggetti trasformati in {gems} gemme.
Medaglia creata: {name}
pronta da creare
{n} mancanti
completa
in attesa di conferma
sul mercato
La Comunità di Steam non vede il tuo accesso. Accedi di nuovo nella scheda Pacchetti gratuiti.
Steam dice: troppe richieste. Riprova più tardi.
Steam ha rifiutato:
Steam non ha dato una risposta utilizzabile.
Steam non fornisce l'inventario.
Nessuna connessione a Steam.
Mettere in vendita questi oggetti?
{pieces} pezzi: gli acquirenti pagano {gross}, tu ricevi {net} al netto delle commissioni di Steam. I prezzi qui sotto sono al pezzo.
Metti in vendita
Con queste regole non c'è nulla da vendere.
Esclusi ({n}):
non vendibile (per ora)
le carte foil restano
gioco escluso
copie che restano
nessun prezzo di mercato
sotto il prezzo minimo
costoso: selezionalo da solo
limite giornaliero raggiunto
pila, vendila su Steam
Trasformare {n} oggetti in {gems} gemme? Non si può annullare.
Creare “{name}”? Consuma un set completo di carte e non si può annullare.
Ritirare {n} annunci dal mercato? Gli oggetti tornano nel tuo inventario.
Seleziona prima qualcosa nell'elenco.
La vendita è disattivata. Puoi consentirla in Opzioni.
Non si può annullare ed è quindi disattivato. Puoi consentirlo in Opzioni.
Consenti la vendita (sempre con anteprima e domanda)
Regola del prezzo
Ribassa di (centesimi)
Aumenta o riduci il prezzo (%)
Prezzo minimo pagato dall'acquirente
Sopra questo prezzo solo uno alla volta (0 = disattivato)
Copie di ogni oggetto che restano
Non vendere mai le carte foil
“Suggerisci” sceglie
Non vendere mai oggetti di questi giochi (AppID)
Pezzi al giorno al massimo (0 = senza limite)
Importo al giorno al massimo (0 = senza limite)
Pausa tra i prezzi (secondi)
Pausa tra le vendite (secondi)
Attesa dopo “troppe richieste” (minuti)
Usa un prezzo per (ore)
Valuta finché il portafoglio è sconosciuto
Consenti gemme, medaglie e pacchetti (non annullabile)
come l'offerta più bassa
appena sotto l'offerta più bassa
mediana delle vendite recenti
il maggiore tra offerta e mediana
Ordine:
prima quelli con meno carte rimaste
prima quelli con più carte rimaste
prima i meno giocati
prima i più giocati
per nome
per AppID
casuale
Riscaldamento: avvia prima insieme i giochi sotto queste ore (0 = disattivato):
Giochi in contemporanea durante il riscaldamento:
Il tuo prezzo
Pacchetti di carte
Ordine d’acquisto più alto
Costo (gemme)
Valore delle gemme
Guadagno
Ottieni ordini d’acquisto
Vendi agli ordini d’acquisto …
Apri pacchetto …
Nuovo prezzo …
Crea pacchetto …
Ordini d’acquisto: {n} di {total}
Ogni pezzo riceve il prezzo dell’ordine d’acquisto che incontra e di solito è venduto subito. Se nel frattempo l’ordine è sparito, il pezzo resta sul mercato a questo prezzo. Non viene mai venduto a meno.
Cambiare questi prezzi?
Nuovi prezzi per {n} inserzioni. La tua parte totale passa da {old} a {new}.
Cambia ora
Con queste regole non c’è nulla da cambiare.
Prezzo cambiato: {n} di {total} · {name}
{n} prezzi su {total} cambiati.
{n} giochi, {ready} possibili adesso. Gemme: {gems}, di cui scambiabili: {tradable}.
Creare {n} pacchetti per {gems} gemme? Non si può annullare.
Pacchetti creati: {n} di {total} · {name}
{n} pacchetti su {total} creati. Gemme rimaste: {gems}.
Aprire {n} pacchetti? Ognuno diventa le sue carte. Non si può annullare.
Pacchetti aperti: {n} di {total} · {name}
{n} pacchetti su {total} aperti. Hai ricevuto: {cards}
trattenuto da Steam
si può creare
di nuovo possibile: {when}
gemme insufficienti
Steam ha risposto in una valuta diversa da quella del tuo portafoglio.
Questo prezzo è stato cambiato troppo spesso. Attendi:
al momento nessuno vuole comprarlo
ordine d’acquisto troppo basso
ancora in attesa su Steam
il prezzo va già bene
sei già il più economico
scenderebbe troppo
l’aumento è disattivato
in vendita da troppo poco
altra valuta
non ancora possibile
gemme insufficienti
limite per giro raggiunto
«Ottieni prezzi» chiede anche l’ordine d’acquisto più alto
Vendi a un ordine d’acquisto solo da questa quota dell’offerta più economica (%, 0 = sempre)
Quanti livelli di prezzo degli ordini d’acquisto usare
I nuovi prezzi possono anche salire
Non abbassare mai un prezzo di più di (%)
Ignora variazioni di prezzo più piccole (centesimi)
Solo inserzioni vecchie almeno questi giorni
Pacchetti di ogni gioco che restano chiusi
Gemme da conservare
Usa anche gemme che danno un pacchetto non scambiabile
Pacchetti creati in una volta al massimo (0 = senza limite)
""",
"pt-BR": """
,
Inventário e mercado
Inventário, insígnias e mercado
Seus itens do Steam com preço de mercado, valor em gemas e progresso das insígnias. Consultar não muda nada. Nada é vendido até você permitir em Opções e confirmar a lista exata. Depois, o Steam pede confirmação de cada anúncio no próprio aplicativo móvel. Tudo fica neste computador.
Inventário
Insígnias
Meus anúncios
Opções
Item
Jogo
Tipo
Unidades
Oferta mais barata
Você recebe
Gemas
Melhor
Observação
Cartas
Nível
Estado
Carta
Carta brilhante
Pacote de cartas
Fundo
Emoticon
Gemas
Outro
vender
gemas
não vendável
Carregar
Obter preços
Obter valores em gemas
Sugerir
Vender …
Transformar em gemas …
Criar insígnia …
Cartas que faltam
Retirar …
Parar
Abrir no mercado
Consultando o Steam …
O Steam diz: solicitações demais. Aguardando {minutes} min, depois continua.
Parado.
{lines} itens diferentes, {pieces} unidades, cerca de {value} após as taxas (pelos preços conhecidos).
O Steam não mostrou uma carteira, então não é possível vender agora.
Preços: {n} de {total}
Valores em gemas: {n} de {total}
{n} insígnias com cartas: {ready} prontas para criar, {almost} com só uma carta faltando.
{name}: faltam {missing} carta(s), cerca de {cost} no total ({unknown} sem preço).
{n} anúncios, {waiting} aguardando sua confirmação, {value} para você no total.
Anunciados: {n} de {total} · {name}
{n} de {total} anunciados.
Confirme {n} anúncio(s) no aplicativo Steam ou por e-mail.
Parado em “{name}” após {n} de {total}: {error} Não é repetido automaticamente. Veja primeiro em “Meus anúncios”.
Retirados: {n} de {total}
Transformados em gemas: {n} de {total}
{n} item(ns) transformado(s) em {gems} gemas.
Insígnia criada: {name}
pronta para criar
faltam {n}
completa
aguardando confirmação
no mercado
A Comunidade Steam não vê seu login. Entre novamente na aba Pacotes grátis.
O Steam diz: solicitações demais. Tente mais tarde.
O Steam recusou:
O Steam não deu uma resposta utilizável.
O Steam não fornece o inventário.
Sem conexão com o Steam.
Anunciar estes itens?
{pieces} unidade(s): os compradores pagam {gross}, você recebe {net} após as taxas do Steam. Os preços abaixo são por unidade.
Anunciar agora
Com estas regras não há nada para anunciar.
Deixados de fora ({n}):
não pode ser vendido (agora)
cartas brilhantes ficam
jogo excluído
cópias que ficam
sem preço de mercado
abaixo do preço mínimo
caro: selecione sozinho
limite diário atingido
pilha, venda no Steam
Transformar {n} item(ns) em {gems} gemas? Não é possível desfazer.
Criar “{name}”? Isso gasta um conjunto completo de cartas e não pode ser desfeito.
Retirar {n} anúncio(s) do mercado? Os itens voltam ao seu inventário.
Selecione algo na lista primeiro.
A venda está desativada. Você pode permitir em Opções.
Isso não pode ser desfeito e por isso está desativado. Você pode permitir em Opções.
Permitir vender (sempre com prévia e pergunta)
Regra de preço
Reduzir em (centavos)
Aumentar ou reduzir o preço (%)
Menor preço que o comprador paga
Acima deste preço só um por vez (0 = desativado)
Cópias de cada item que ficam
Nunca vender cartas brilhantes
“Sugerir” escolhe
Nunca vender itens destes jogos (AppIDs)
Unidades por dia no máximo (0 = sem limite)
Valor por dia no máximo (0 = sem limite)
Pausa entre preços (segundos)
Pausa entre vendas (segundos)
Espera após “solicitações demais” (minutos)
Usar um preço por (horas)
Moeda enquanto a carteira é desconhecida
Permitir gemas, insígnias e pacotes (irreversível)
igual à oferta mais barata
logo abaixo da oferta mais barata
mediana das vendas recentes
o maior entre oferta e mediana
Ordem:
menos cartas restantes primeiro
mais cartas restantes primeiro
menos jogados primeiro
mais jogados primeiro
por nome
por AppID
aleatória
Aquecimento: rodar primeiro juntos os jogos abaixo destas horas (0 = desativado):
Jogos ao mesmo tempo no aquecimento:
Seu preço
Pacotes de cartas
Maior ordem de compra
Custo (gemas)
Valor das gemas
Lucro
Obter ordens de compra
Vender para ordens de compra …
Abrir pacote …
Novo preço …
Criar pacote …
Ordens de compra: {n} de {total}
Cada peça recebe o preço da ordem de compra que encontra e normalmente é vendida na hora. Se a ordem já tiver sumido, a peça fica no mercado por esse preço. Nunca é vendida por menos.
Alterar estes preços?
Novos preços para {n} anúncio(s). Sua parte total muda de {old} para {new}.
Alterar agora
Nada a alterar com estas regras.
Preço alterado: {n} de {total} · {name}
{n} de {total} preços alterados.
{n} jogos, {ready} podem ser criados agora. Gemas: {gems}, das quais trocáveis: {tradable}.
Criar {n} pacote(s) por {gems} gemas? Isso não pode ser desfeito.
Pacotes criados: {n} de {total} · {name}
{n} de {total} pacotes criados. Gemas restantes: {gems}.
Abrir {n} pacote(s)? Cada um vira as suas cartas. Isso não pode ser desfeito.
Pacotes abertos: {n} de {total} · {name}
{n} de {total} pacotes abertos. Você recebeu: {cards}
retido pelo Steam
pode ser criado
disponível de novo: {when}
gemas insuficientes
O Steam respondeu em uma moeda diferente da sua carteira.
Este preço foi alterado vezes demais. Aguarde:
ninguém quer comprar agora
ordem de compra baixa demais
ainda aguarda no Steam
o preço já está certo
você já é o mais barato
cairia demais
aumentar está desativado
anunciado há pouco tempo
outra moeda
ainda não é possível
gemas insuficientes
limite por rodada atingido
“Obter preços” também busca a maior ordem de compra
Vender para uma ordem de compra só a partir desta parte da oferta mais barata (%, 0 = sempre)
Quantos níveis de preço das ordens de compra usar
Novos preços também podem ser maiores
Nunca baixar um preço em mais de (%)
Ignorar mudanças de preço menores (centavos)
Somente anúncios com pelo menos estes dias
Pacotes de cada jogo que ficam fechados
Gemas a guardar
Usar também gemas que geram um pacote não trocável
Máximo de pacotes criados de uma vez (0 = sem limite)
""",
"nl": """
,
Inventaris & markt
Inventaris, badges en markt
Je Steam-voorwerpen met marktprijs, waarde in edelstenen en badgevoortgang. Bekijken verandert niets. Er wordt niets verkocht tot je het onder Opties toestaat en de exacte lijst bevestigt. Daarna vraagt Steam elke aanbieding nog eens in de eigen mobiele app. Alles blijft op deze computer.
Inventaris
Badges
Mijn aanbiedingen
Opties
Voorwerp
Spel
Soort
Stuks
Goedkoopste aanbod
Jij krijgt
Edelstenen
Beter
Opmerking
Kaarten
Niveau
Status
Kaart
Glimmende kaart
Boosterpack
Achtergrond
Emoticon
Edelstenen
Overig
verkopen
edelstenen
niet verkoopbaar
Laden
Prijzen ophalen
Edelsteenwaarden ophalen
Voorstellen
Verkopen …
Omzetten in edelstenen …
Badge maken …
Ontbrekende kaarten
Terugtrekken …
Stoppen
Openen op de markt
Steam wordt gevraagd …
Steam meldt: te veel verzoeken. Ik wacht {minutes} min., daarna gaat het verder.
Gestopt.
{lines} verschillende voorwerpen, {pieces} stuks, na kosten ongeveer {value} waard (voor zover prijzen bekend zijn).
Steam toonde geen portemonnee, dus verkopen kan nu niet.
Prijzen: {n} van {total}
Edelsteenwaarden: {n} van {total}
{n} badges met kaarten: {ready} klaar om te maken, bij {almost} ontbreekt één kaart.
{name}: {missing} kaart(en) ontbreken, samen ongeveer {cost} ({unknown} zonder prijs).
{n} aanbiedingen, {waiting} wachten op je bevestiging, samen {value} voor jou.
Aangeboden: {n} van {total} · {name}
{n} van {total} aangeboden.
Bevestig {n} aanbieding(en) in de Steam-app of per e-mail.
Gestopt bij “{name}” na {n} van {total}: {error} Het wordt niet vanzelf herhaald. Kijk eerst onder “Mijn aanbiedingen”.
Teruggetrokken: {n} van {total}
Omgezet in edelstenen: {n} van {total}
{n} voorwerp(en) omgezet in {gems} edelstenen.
Badge gemaakt: {name}
klaar om te maken
{n} ontbreken
compleet
wacht op bevestiging
op de markt
De Steam Community ziet je login niet. Log opnieuw in op het tabblad Gratis pakketten.
Steam meldt: te veel verzoeken. Probeer het later nog eens.
Steam weigerde:
Steam gaf geen bruikbaar antwoord.
Steam geeft de inventaris niet vrij.
Geen verbinding met Steam.
Deze voorwerpen aanbieden?
{pieces} stuk(s): kopers betalen {gross}, jij krijgt {net} na de kosten van Steam. De prijzen hieronder zijn per stuk.
Nu aanbieden
Met deze regels is er niets om aan te bieden.
Weggelaten ({n}):
(nu) niet verkoopbaar
glimmende kaarten blijven
spel is uitgesloten
exemplaren die blijven
geen marktprijs
onder de laagste prijs
duur: apart selecteren
daglimiet bereikt
stapel, verkoop die op Steam
{n} voorwerp(en) omzetten in {gems} edelstenen? Dit kan niet ongedaan worden gemaakt.
“{name}” maken? Dit verbruikt een volledige set kaarten en kan niet ongedaan worden gemaakt.
{n} aanbieding(en) van de markt halen? De voorwerpen komen terug in je inventaris.
Selecteer eerst iets in de lijst.
Verkopen staat uit. Onder Opties kun je het toestaan.
Dit kan niet ongedaan worden gemaakt en staat daarom uit. Onder Opties kun je het toestaan.
Verkopen toestaan (altijd met voorbeeld en vraag)
Prijsregel
Onderbieden met (cent)
Prijs verhogen of verlagen (%)
Laagste prijs die de koper betaalt
Boven deze prijs alleen één voor één (0 = uit)
Exemplaren van elk voorwerp die blijven
Glimmende kaarten nooit verkopen
“Voorstellen” kiest
Voorwerpen van deze spellen nooit verkopen (AppID's)
Hoogstens stuks per dag (0 = geen limiet)
Hoogstens bedrag per dag (0 = geen limiet)
Pauze tussen prijzen (seconden)
Pauze tussen verkopen (seconden)
Wachten na “te veel verzoeken” (minuten)
Een prijs gebruiken gedurende (uren)
Valuta zolang de portemonnee onbekend is
Edelstenen, badges en boosters toestaan (onomkeerbaar)
gelijk aan het goedkoopste aanbod
net onder het goedkoopste aanbod
mediaan van de laatste verkopen
de hoogste van aanbod en mediaan
Volgorde:
minste drops eerst
meeste drops eerst
minst gespeeld eerst
meest gespeeld eerst
op naam
op AppID
willekeurig
Opwarmen: spellen onder zoveel uur eerst samen laten draaien (0 = uit):
Spellen tegelijk tijdens het opwarmen:
Jouw prijs
Boosterpakketten
Hoogste kooporder
Kost (edelstenen)
Edelstenen zijn waard
Winst
Kooporders ophalen
Aan kooporders verkopen …
Booster openen …
Nieuwe prijs …
Booster maken …
Kooporders: {n} van {total}
Elk stuk krijgt de prijs van de kooporder die het raakt en is meestal meteen verkocht. Is die order dan al weg, dan blijft het stuk voor deze prijs op de markt. Het wordt nooit voor minder verkocht.
Deze prijzen wijzigen?
Nieuwe prijzen voor {n} aanbieding(en). Jouw deel gaat samen van {old} naar {new}.
Nu wijzigen
Met deze regels valt er niets te wijzigen.
Prijs gewijzigd: {n} van {total} · {name}
{n} van {total} prijzen gewijzigd.
{n} spellen, {ready} nu mogelijk. Edelstenen: {gems}, waarvan ruilbaar: {tradable}.
{n} boosterpakket(ten) maken voor {gems} edelstenen? Dit kan niet ongedaan worden gemaakt.
Boosters gemaakt: {n} van {total} · {name}
{n} van {total} boosterpakketten gemaakt. Edelstenen over: {gems}.
{n} boosterpakket(ten) openen? Elk verandert in zijn kaarten. Dit kan niet ongedaan worden gemaakt.
Boosters geopend: {n} van {total} · {name}
{n} van {total} boosterpakketten geopend. Je kreeg: {cards}
vastgehouden door Steam
kan gemaakt worden
weer mogelijk: {when}
te weinig edelstenen
Steam antwoordde in een andere valuta dan je portemonnee.
Deze prijs is te vaak gewijzigd. Even wachten:
niemand wil het nu kopen
kooporder te laag
wacht nog bij Steam
prijs klopt al
je bent al de goedkoopste
zou te ver dalen
verhogen staat uit
te kort op de markt
andere valuta
nog niet weer mogelijk
te weinig edelstenen
limiet per ronde bereikt
“Prijzen ophalen” vraagt ook de hoogste kooporder op
Alleen aan een kooporder verkopen vanaf dit deel van het goedkoopste aanbod (%, 0 = altijd)
Zoveel prijsniveaus van kooporders gebruiken
Nieuwe prijzen mogen ook hoger zijn
Een prijs nooit meer verlagen dan (%)
Kleinere prijswijzigingen overslaan (cent)
Alleen aanbiedingen van minstens zoveel dagen oud
Boosterpakketten per spel die dicht blijven
Edelstenen die overblijven
Ook edelstenen gebruiken die een niet-ruilbaar pakket geven
Hoogstens zoveel boosterpakketten tegelijk maken (0 = geen limiet)
""",
"pl": """
,
Ekwipunek i rynek
Ekwipunek, odznaki i rynek
Twoje przedmioty Steam z ceną rynkową, wartością w klejnotach i postępem odznak. Przeglądanie niczego nie zmienia. Nic nie zostanie sprzedane, dopóki nie zezwolisz na to w Opcjach i nie potwierdzisz dokładnej listy. Potem Steam pyta o każdą ofertę jeszcze raz we własnej aplikacji mobilnej. Wszystko zostaje na tym komputerze.
Ekwipunek
Odznaki
Moje oferty
Opcje
Przedmiot
Gra
Rodzaj
Sztuki
Najtańsza oferta
Otrzymasz
Klejnoty
Lepiej
Uwaga
Karty
Poziom
Stan
Karta
Karta foliowana
Pakiet kart
Tło
Emotikona
Klejnoty
Inne
sprzedać
klejnoty
nie do sprzedania
Wczytaj
Pobierz ceny
Pobierz wartości w klejnotach
Zaproponuj
Sprzedaj …
Zamień na klejnoty …
Stwórz odznakę …
Brakujące karty
Wycofaj …
Zatrzymaj
Otwórz na rynku
Pytam Steam …
Steam zgłasza: zbyt wiele zapytań. Czekam {minutes} min, potem kontynuuję.
Zatrzymano.
Różnych przedmiotów: {lines}, sztuk: {pieces}, po opłatach warte około {value} (według znanych cen).
Steam nie pokazał portfela, więc sprzedaż nie jest teraz możliwa.
Ceny: {n} z {total}
Wartości w klejnotach: {n} z {total}
Odznaki z kartami: {n}, gotowe do stworzenia: {ready}, bez jednej karty: {almost}.
{name}: brakuje kart: {missing}, razem około {cost} (bez ceny: {unknown}).
Oferty: {n}, czekające na potwierdzenie: {waiting}, razem {value} dla ciebie.
Wystawiono: {n} z {total} · {name}
Wystawiono {n} z {total}.
Potwierdź oferty ({n}) w aplikacji Steam lub e-mailem.
Zatrzymano na „{name}” po {n} z {total}: {error} Nic nie jest ponawiane automatycznie. Najpierw sprawdź „Moje oferty”.
Wycofano: {n} z {total}
Zamieniono na klejnoty: {n} z {total}
Przedmioty zamienione: {n}, otrzymane klejnoty: {gems}.
Stworzono odznakę: {name}
gotowa do stworzenia
brakuje {n}
kompletna
czeka na potwierdzenie
na rynku
Społeczność Steam nie widzi twojego logowania. Zaloguj się ponownie na karcie Darmowe pakiety.
Steam zgłasza: zbyt wiele zapytań. Spróbuj później.
Steam odmówił:
Steam nie dał użytecznej odpowiedzi.
Steam nie udostępnia ekwipunku.
Brak połączenia ze Steam.
Wystawić te przedmioty?
Sztuki: {pieces}. Kupujący płacą {gross}, ty otrzymasz {net} po opłatach Steam. Ceny poniżej są za sztukę.
Wystaw teraz
Przy tych regułach nie ma czego wystawić.
Pominięte ({n}):
(teraz) nie do sprzedania
karty foliowane zostają
gra jest wykluczona
egzemplarze, które zostają
brak ceny rynkowej
poniżej najniższej ceny
drogie: zaznacz osobno
osiągnięto limit dzienny
stos, sprzedaj go na Steam
Zamienić przedmioty ({n}) na {gems} klejnotów? Tego nie można cofnąć.
Stworzyć „{name}”? Zużyje to pełny zestaw kart i nie można tego cofnąć.
Wycofać oferty ({n}) z rynku? Przedmioty wrócą do ekwipunku.
Najpierw zaznacz coś na liście.
Sprzedaż jest wyłączona. Możesz na nią zezwolić w Opcjach.
Tego nie można cofnąć, dlatego jest wyłączone. Możesz na to zezwolić w Opcjach.
Zezwól na sprzedaż (zawsze z podglądem i pytaniem)
Reguła ceny
Przebij w dół o (setne)
Podnieś lub obniż cenę (%)
Najniższa cena, którą płaci kupujący
Powyżej tej ceny tylko pojedynczo (0 = wyłączone)
Egzemplarze każdego przedmiotu, które zostają
Nigdy nie sprzedawaj kart foliowanych
„Zaproponuj” wybiera
Nigdy nie sprzedawaj przedmiotów z tych gier (AppID)
Najwyżej sztuk dziennie (0 = bez limitu)
Najwyższa kwota dziennie (0 = bez limitu)
Przerwa między cenami (sekundy)
Przerwa między sprzedażami (sekundy)
Czekanie po „zbyt wiele zapytań” (minuty)
Używaj ceny przez (godziny)
Waluta, dopóki portfel jest nieznany
Zezwól na klejnoty, odznaki i zestawy kart (nieodwracalne)
jak najtańsza oferta
tuż poniżej najtańszej oferty
mediana ostatnich sprzedaży
wyższa z oferty i mediany
Kolejność:
najpierw najmniej kart do zdobycia
najpierw najwięcej kart do zdobycia
najpierw najkrócej grane
najpierw najdłużej grane
według nazwy
według AppID
losowo
Rozgrzewka: najpierw uruchom razem gry poniżej tylu godzin (0 = wyłączone):
Gry jednocześnie podczas rozgrzewki:
Twoja cena
Zestawy kart
Najwyższe zlecenie kupna
Koszt (klejnoty)
Wartość klejnotów
Zysk
Pobierz zlecenia kupna
Sprzedaj zleceniom kupna …
Otwórz zestaw …
Nowa cena …
Utwórz zestaw …
Zlecenia kupna: {n} z {total}
Każda sztuka dostaje cenę zlecenia kupna, na które trafia, i zwykle sprzedaje się od razu. Jeśli zlecenie już zniknęło, sztuka zostaje na rynku w tej cenie. Nigdy nie sprzeda się taniej.
Zmienić te ceny?
Nowe ceny dla ofert: {n}. Twoja część zmieni się łącznie z {old} na {new}.
Zmień teraz
Według tych reguł nie ma nic do zmiany.
Cena zmieniona: {n} z {total} · {name}
Zmieniono ceny: {n} z {total}.
Gry: {n}, teraz możliwe: {ready}. Klejnoty: {gems}, w tym wymienne: {tradable}.
Utworzyć zestawy ({n}) za {gems} klejnotów? Tego nie można cofnąć.
Utworzone zestawy: {n} z {total} · {name}
Utworzono zestawy: {n} z {total}. Pozostałe klejnoty: {gems}.
Otworzyć zestawy ({n})? Każdy zamieni się w swoje karty. Tego nie można cofnąć.
Otwarte zestawy: {n} z {total} · {name}
Otwarto zestawy: {n} z {total}. Otrzymano: {cards}
wstrzymane przez Steam
można utworzyć
znów możliwe: {when}
za mało klejnotów
Steam odpowiedział w innej walucie niż twój portfel.
Ta cena była zmieniana zbyt często. Poczekaj:
nikt nie chce tego teraz kupić
zlecenie kupna zbyt niskie
wciąż czeka w Steam
cena już pasuje
masz już najtańszą ofertę
spadłaby za bardzo
podwyższanie jest wyłączone
wystawione zbyt niedawno
inna waluta
jeszcze niemożliwe
za mało klejnotów
osiągnięto limit na przebieg
„Pobierz ceny” pyta też o najwyższe zlecenie kupna
Sprzedawaj zleceniu kupna dopiero od tej części najtańszej oferty (%, 0 = zawsze)
Ile poziomów cen zleceń kupna wykorzystać
Nowe ceny mogą być też wyższe
Nigdy nie obniżaj ceny o więcej niż (%)
Pomijaj mniejsze zmiany ceny (grosze)
Tylko oferty mające co najmniej tyle dni
Zestawy każdej gry, które zostają zamknięte
Klejnoty, które mają zostać
Używaj też klejnotów dających niewymienny zestaw
Najwięcej zestawów tworzonych naraz (0 = bez limitu)
""",
"ru": """
,
Инвентарь и рынок
Инвентарь, значки и рынок
Ваши предметы Steam с рыночной ценой, стоимостью в самоцветах и прогрессом значков. Просмотр ничего не меняет. Ничего не продаётся, пока вы не разрешите это в разделе «Параметры» и не подтвердите точный список. Затем Steam ещё раз спросит о каждом лоте в своём мобильном приложении. Всё остаётся на этом компьютере.
Инвентарь
Значки
Мои лоты
Параметры
Предмет
Игра
Тип
Штук
Самое дешёвое предложение
Вы получите
Самоцветы
Выгоднее
Примечание
Карточки
Уровень
Состояние
Карточка
Металлическая карточка
Набор карточек
Фон
Смайлик
Самоцветы
Другое
продать
самоцветы
нельзя продать
Загрузить
Узнать цены
Узнать стоимость в самоцветах
Предложить
Продать …
Превратить в самоцветы …
Создать значок …
Недостающие карточки
Снять …
Остановить
Открыть на рынке
Запрос к Steam …
Steam сообщает: слишком много запросов. Жду {minutes} мин, затем продолжу.
Остановлено.
Разных предметов: {lines}, штук: {pieces}, после комиссий около {value} (по известным ценам).
Steam не показал кошелёк, поэтому сейчас продажа невозможна.
Цены: {n} из {total}
Стоимость в самоцветах: {n} из {total}
Значков с карточками: {n}, можно создать: {ready}, не хватает одной карточки: {almost}.
{name}: не хватает карточек: {missing}, вместе около {cost} (без цены: {unknown}).
Лотов: {n}, ждут вашего подтверждения: {waiting}, всего {value} для вас.
Выставлено: {n} из {total} · {name}
Выставлено {n} из {total}.
Подтвердите лоты ({n}) в приложении Steam или по почте.
Остановлено на «{name}» после {n} из {total}: {error} Само не повторяется. Сначала загляните в «Мои лоты».
Снято: {n} из {total}
Превращено в самоцветы: {n} из {total}
Превращено предметов: {n}, получено самоцветов: {gems}.
Значок создан: {name}
можно создать
не хватает {n}
полный
ждёт подтверждения
на рынке
Сообщество Steam не видит ваш вход. Войдите заново на вкладке «Бесплатные пакеты».
Steam сообщает: слишком много запросов. Попробуйте позже.
Steam отказал:
Steam не дал пригодного ответа.
Steam не отдаёт инвентарь.
Нет связи со Steam.
Выставить эти предметы?
Штук: {pieces}. Покупатели платят {gross}, вы получите {net} после комиссий Steam. Цены ниже указаны за штуку.
Выставить
С этими правилами выставлять нечего.
Пропущено ({n}):
(сейчас) нельзя продать
металлические карточки остаются
игра исключена
экземпляры, которые остаются
нет рыночной цены
ниже минимальной цены
дорого: выберите отдельно
дневной лимит достигнут
стопка, продайте её в Steam
Превратить предметы ({n}) в самоцветы ({gems})? Это нельзя отменить.
Создать «{name}»? Это израсходует полный набор карточек и не может быть отменено.
Снять лоты ({n}) с рынка? Предметы вернутся в инвентарь.
Сначала выберите что-нибудь в списке.
Продажа выключена. Разрешить её можно в разделе «Параметры».
Это нельзя отменить, поэтому оно выключено. Разрешить можно в разделе «Параметры».
Разрешить продажу (всегда с предпросмотром и вопросом)
Правило цены
Снизить на (сотые)
Повысить или понизить цену (%)
Минимальная цена для покупателя
Выше этой цены только по одному (0 = выкл.)
Сколько экземпляров каждого предмета оставлять
Никогда не продавать металлические карточки
«Предложить» выбирает
Никогда не продавать предметы этих игр (AppID)
Не больше штук в день (0 = без ограничения)
Не больше суммы в день (0 = без ограничения)
Пауза между ценами (секунды)
Пауза между продажами (секунды)
Ожидание после «слишком много запросов» (минуты)
Использовать цену в течение (часов)
Валюта, пока кошелёк неизвестен
Разрешить самоцветы, значки и наборы карточек (необратимо)
как самое дешёвое предложение
чуть ниже самого дешёвого предложения
медиана последних продаж
большее из предложения и медианы
Порядок:
сначала с наименьшим остатком карточек
сначала с наибольшим остатком карточек
сначала наименее сыгранные
сначала наиболее сыгранные
по названию
по AppID
случайно
Разогрев: сначала запускать вместе игры, где меньше этого числа часов (0 = выкл.):
Игр одновременно во время разогрева:
Ваша цена
Наборы карточек
Лучший запрос на покупку
Стоимость (самоцветы)
Цена самоцветов
Прибыль
Получить запросы на покупку
Продать по запросам …
Открыть набор …
Новая цена …
Создать набор …
Запросы на покупку: {n} из {total}
Каждый предмет получает цену подходящего запроса на покупку и обычно продаётся сразу. Если запрос к тому времени исчез, предмет остаётся на рынке по этой цене. Дешевле он не продаётся никогда.
Изменить эти цены?
Новые цены для лотов: {n}. Ваша доля в сумме изменится с {old} на {new}.
Изменить сейчас
По этим правилам менять нечего.
Цена изменена: {n} из {total} · {name}
Изменено цен: {n} из {total}.
Игр: {n}, сейчас доступно: {ready}. Самоцветы: {gems}, из них можно обменивать: {tradable}.
Создать наборы ({n}) за {gems} самоцветов? Это нельзя отменить.
Создано наборов: {n} из {total} · {name}
Создано наборов: {n} из {total}. Осталось самоцветов: {gems}.
Открыть наборы ({n})? Каждый превратится в свои карточки. Это нельзя отменить.
Открыто наборов: {n} из {total} · {name}
Открыто наборов: {n} из {total}. Вы получили: {cards}
удерживается Steam
можно создать
снова доступно: {when}
не хватает самоцветов
Steam ответил не в валюте вашего кошелька.
Эту цену меняли слишком часто. Подождите:
сейчас никто не хочет покупать
запрос на покупку слишком низкий
ещё ожидает в Steam
цена уже подходит
у вас уже самая низкая цена
упала бы слишком сильно
повышение выключено
выставлено слишком недавно
другая валюта
пока недоступно
не хватает самоцветов
достигнут предел за один проход
«Получить цены» также запрашивает лучший запрос на покупку
Продавать по запросу только от этой доли самого дешёвого предложения (%, 0 = всегда)
Сколько ценовых уровней запросов использовать
Новые цены могут быть и выше
Никогда не снижать цену больше чем на (%)
Пропускать меньшие изменения цены (копейки)
Только лоты старше стольких дней
Наборы каждой игры, которые остаются закрытыми
Сколько самоцветов оставить
Использовать и самоцветы, дающие необмениваемый набор
Не больше наборов за один раз (0 = без ограничений)
""",
"uk": """
,
Інвентар і ринок
Інвентар, значки та ринок
Ваші предмети Steam із ринковою ціною, вартістю в самоцвітах і поступом значків. Перегляд нічого не змінює. Нічого не продається, доки ви не дозволите це в розділі «Параметри» й не підтвердите точний список. Потім Steam ще раз запитає про кожен лот у власному мобільному застосунку. Усе залишається на цьому комп'ютері.
Інвентар
Значки
Мої лоти
Параметри
Предмет
Гра
Тип
Штук
Найдешевша пропозиція
Ви отримаєте
Самоцвіти
Вигідніше
Примітка
Картки
Рівень
Стан
Картка
Металева картка
Набір карток
Тло
Смайлик
Самоцвіти
Інше
продати
самоцвіти
не можна продати
Завантажити
Дізнатися ціни
Дізнатися вартість у самоцвітах
Запропонувати
Продати …
Перетворити на самоцвіти …
Створити значок …
Картки, яких бракує
Зняти …
Зупинити
Відкрити на ринку
Запит до Steam …
Steam повідомляє: забагато запитів. Чекаю {minutes} хв, потім продовжу.
Зупинено.
Різних предметів: {lines}, штук: {pieces}, після комісій близько {value} (за відомими цінами).
Steam не показав гаманець, тому зараз продаж неможливий.
Ціни: {n} з {total}
Вартість у самоцвітах: {n} з {total}
Значків із картками: {n}, можна створити: {ready}, бракує однієї картки: {almost}.
{name}: бракує карток: {missing}, разом близько {cost} (без ціни: {unknown}).
Лотів: {n}, чекають вашого підтвердження: {waiting}, разом {value} для вас.
Виставлено: {n} з {total} · {name}
Виставлено {n} з {total}.
Підтвердьте лоти ({n}) у застосунку Steam або поштою.
Зупинено на «{name}» після {n} з {total}: {error} Само не повторюється. Спершу перевірте «Мої лоти».
Знято: {n} з {total}
Перетворено на самоцвіти: {n} з {total}
Перетворено предметів: {n}, отримано самоцвітів: {gems}.
Значок створено: {name}
можна створити
бракує {n}
повний
чекає підтвердження
на ринку
Спільнота Steam не бачить вашого входу. Увійдіть знову на вкладці «Безкоштовні пакети».
Steam повідомляє: забагато запитів. Спробуйте пізніше.
Steam відмовив:
Steam не дав придатної відповіді.
Steam не віддає інвентар.
Немає зв'язку зі Steam.
Виставити ці предмети?
Штук: {pieces}. Покупці платять {gross}, ви отримаєте {net} після комісій Steam. Ціни нижче вказано за штуку.
Виставити
За цими правилами виставляти нічого.
Пропущено ({n}):
(зараз) не можна продати
металеві картки залишаються
гру виключено
примірники, що залишаються
немає ринкової ціни
нижче за найнижчу ціну
дорого: виберіть окремо
денний ліміт вичерпано
стос, продайте його в Steam
Перетворити предмети ({n}) на самоцвіти ({gems})? Це не можна скасувати.
Створити «{name}»? Це витратить повний набір карток і не може бути скасовано.
Зняти лоти ({n}) з ринку? Предмети повернуться в інвентар.
Спершу виберіть щось у списку.
Продаж вимкнено. Дозволити його можна в розділі «Параметри».
Це не можна скасувати, тому воно вимкнене. Дозволити можна в розділі «Параметри».
Дозволити продаж (завжди з переглядом і запитанням)
Правило ціни
Знизити на (соті)
Підвищити або знизити ціну (%)
Найнижча ціна для покупця
Понад цю ціну лише по одному (0 = вимк.)
Скільки примірників кожного предмета залишати
Ніколи не продавати металеві картки
«Запропонувати» вибирає
Ніколи не продавати предмети цих ігор (AppID)
Не більше штук на день (0 = без обмеження)
Не більше суми на день (0 = без обмеження)
Пауза між цінами (секунди)
Пауза між продажами (секунди)
Очікування після «забагато запитів» (хвилини)
Використовувати ціну протягом (годин)
Валюта, поки гаманець невідомий
Дозволити самоцвіти, значки та набори карток (незворотно)
як найдешевша пропозиція
трохи нижче найдешевшої пропозиції
медіана останніх продажів
більше з пропозиції та медіани
Порядок:
спершу з найменшим залишком карток
спершу з найбільшим залишком карток
спершу найменше зіграні
спершу найбільше зіграні
за назвою
за AppID
випадково
Розігрів: спершу запускати разом ігри, де менше стільки годин (0 = вимк.):
Ігор одночасно під час розігріву:
Ваша ціна
Набори карток
Найвищий запит на купівлю
Вартість (самоцвіти)
Ціна самоцвітів
Прибуток
Отримати запити на купівлю
Продати за запитами …
Відкрити набір …
Нова ціна …
Створити набір …
Запити на купівлю: {n} з {total}
Кожен предмет отримує ціну відповідного запиту на купівлю і зазвичай продається одразу. Якщо запит до того часу зник, предмет лишається на ринку за цією ціною. Дешевше він не продається ніколи.
Змінити ці ціни?
Нові ціни для лотів: {n}. Ваша частка загалом зміниться з {old} на {new}.
Змінити зараз
За цими правилами міняти нічого.
Ціну змінено: {n} з {total} · {name}
Змінено цін: {n} з {total}.
Ігор: {n}, зараз доступно: {ready}. Самоцвіти: {gems}, з них можна обмінювати: {tradable}.
Створити набори ({n}) за {gems} самоцвітів? Це не можна скасувати.
Створено наборів: {n} з {total} · {name}
Створено наборів: {n} з {total}. Залишилося самоцвітів: {gems}.
Відкрити набори ({n})? Кожен перетвориться на свої картки. Це не можна скасувати.
Відкрито наборів: {n} з {total} · {name}
Відкрито наборів: {n} з {total}. Ви отримали: {cards}
утримує Steam
можна створити
знову доступно: {when}
бракує самоцвітів
Steam відповів не у валюті вашого гаманця.
Цю ціну змінювали занадто часто. Зачекайте:
зараз ніхто не хоче купувати
запит на купівлю занизький
ще очікує у Steam
ціна вже підходить
у вас уже найнижча ціна
впала б занадто сильно
підвищення вимкнено
виставлено надто недавно
інша валюта
поки недоступно
бракує самоцвітів
досягнуто межі за один прохід
«Отримати ціни» також запитує найвищий запит на купівлю
Продавати за запитом лише від цієї частки найдешевшої пропозиції (%, 0 = завжди)
Скільки цінових рівнів запитів використовувати
Нові ціни можуть бути й вищими
Ніколи не знижувати ціну більше ніж на (%)
Пропускати менші зміни ціни (копійки)
Лише лоти, старші за стільки днів
Набори кожної гри, що лишаються закритими
Скільки самоцвітів залишити
Використовувати й самоцвіти, що дають необмінюваний набір
Не більше наборів за один раз (0 = без обмежень)
""",
"tr": """
,
Envanter ve pazar
Envanter, rozetler ve pazar
Pazar fiyatı, mücevher değeri ve rozet ilerlemesiyle Steam eşyaların. Bakmak hiçbir şeyi değiştirmez. Seçenekler'de izin verip tam listeyi onaylamadan hiçbir şey satılmaz. Ardından Steam her ilanı kendi mobil uygulamasında bir kez daha sorar. Her şey bu bilgisayarda kalır.
Envanter
Rozetler
İlanlarım
Seçenekler
Eşya
Oyun
Tür
Adet
En ucuz teklif
Eline geçen
Mücevher
Daha iyi
Not
Kartlar
Seviye
Durum
Kart
Parlak kart
Destek paketi
Arka plan
İfade
Mücevher
Diğer
sat
mücevher
satılamaz
Yükle
Fiyatları al
Mücevher değerlerini al
Öner
Sat …
Mücevhere çevir …
Rozet yap …
Eksik kartlar
Geri çek …
Durdur
Pazarda aç
Steam'e soruluyor …
Steam diyor ki: çok fazla istek. {minutes} dk bekleniyor, sonra devam edilecek.
Durduruldu.
{lines} farklı eşya, {pieces} adet, ücretlerden sonra yaklaşık {value} değerinde (bilinen fiyatlara göre).
Steam cüzdan göstermedi, bu yüzden şu anda satış yapılamıyor.
Fiyatlar: {n} / {total}
Mücevher değerleri: {n} / {total}
Kartlı {n} rozet: {ready} yapılmaya hazır, {almost} rozette tek kart eksik.
{name}: {missing} kart eksik, toplam yaklaşık {cost} ({unknown} fiyatsız).
{n} ilan, {waiting} tanesi onayını bekliyor, sana toplam {value}.
İlana kondu: {n} / {total} · {name}
{total} eşyadan {n} tanesi ilana kondu.
Lütfen {n} ilanı Steam uygulamasında veya e-postayla onayla.
{n} / {total} sonrasında “{name}” eşyasında duruldu: {error} Kendiliğinden yeniden denenmez. Önce “İlanlarım”a bak.
Geri çekildi: {n} / {total}
Mücevhere çevrildi: {n} / {total}
{n} eşya {gems} mücevhere çevrildi.
Rozet yapıldı: {name}
yapılmaya hazır
{n} eksik
tamam
onay bekliyor
pazarda
Steam Topluluğu oturumunu görmüyor. Ücretsiz Paketler sekmesinde yeniden giriş yap.
Steam diyor ki: çok fazla istek. Lütfen daha sonra dene.
Steam reddetti:
Steam kullanılabilir bir yanıt vermedi.
Steam envanteri vermiyor.
Steam'e bağlantı yok.
Bu eşyalar ilana konsun mu?
{pieces} adet: alıcılar {gross} öder, Steam ücretlerinden sonra eline {net} geçer. Aşağıdaki fiyatlar adet başınadır.
Şimdi ilana koy
Bu kurallarla ilana konacak bir şey yok.
Dışarıda kalan ({n}):
(şu anda) satılamaz
parlak kartlar kalır
oyun hariç tutuldu
kalacak kopyalar
pazar fiyatı yok
en düşük fiyatın altında
pahalı: tek başına seç
günlük sınıra ulaşıldı
yığın, Steam'de sat
{n} eşya {gems} mücevhere çevrilsin mi? Bu geri alınamaz.
“{name}” yapılsın mı? Tam bir kart setini harcar ve geri alınamaz.
{n} ilan pazardan geri çekilsin mi? Eşyalar envanterine döner.
Lütfen önce listeden bir şey seç.
Satış kapalı. Seçenekler'de izin verebilirsin.
Bu geri alınamaz, bu yüzden kapalı. Seçenekler'de izin verebilirsin.
Satışa izin ver (her zaman önizleme ve soruyla)
Fiyat kuralı
Şu kadar altına in (kuruş)
Fiyatı artır veya düşür (%)
Alıcının ödeyeceği en düşük fiyat
Bu fiyatın üstünde yalnızca tek tek (0 = kapalı)
Her eşyadan kalacak kopya
Parlak kartları asla satma
“Öner” şunları seçer
Bu oyunların eşyalarını asla satma (AppID)
Günde en fazla adet (0 = sınırsız)
Günde en fazla tutar (0 = sınırsız)
Fiyatlar arası bekleme (saniye)
Satışlar arası bekleme (saniye)
“Çok fazla istek” sonrası bekleme (dakika)
Bir fiyatı kullanma süresi (saat)
Cüzdan bilinmiyorken para birimi
Mücevher, rozet ve destelere izin ver (geri alınamaz)
en ucuz teklifle aynı
en ucuz teklifin hemen altı
son satışların medyanı
teklif ve medyanın yüksek olanı
Sıra:
önce en az kart kalanlar
önce en çok kart kalanlar
önce en az oynananlar
önce en çok oynananlar
ada göre
AppID'ye göre
rastgele
Isınma: önce bu saatin altındaki oyunları birlikte çalıştır (0 = kapalı):
Isınmada aynı anda çalışan oyun:
Senin fiyatın
Deste paketleri
En yüksek alım emri
Maliyet (mücevher)
Mücevherlerin değeri
Kâr
Alım emirlerini al
Alım emirlerine sat …
Desteyi aç …
Yeni fiyat …
Deste oluştur …
Alım emirleri: {n} / {total}
Her parça, denk geldiği alım emrinin fiyatını alır ve genelde hemen satılır. Emir o zamana kadar kaybolduysa parça bu fiyatla pazarda kalır. Asla daha ucuza satılmaz.
Bu fiyatlar değiştirilsin mi?
{n} ilan için yeni fiyat. Toplam payın {old} yerine {new} olur.
Şimdi değiştir
Bu kurallarla değiştirilecek bir şey yok.
Fiyat değişti: {n} / {total} · {name}
{total} fiyattan {n} tanesi değişti.
{n} oyun, {ready} tanesi şimdi oluşturulabilir. Mücevher: {gems}, takas edilebilir: {tradable}.
{gems} mücevher karşılığında {n} deste oluşturulsun mu? Bu geri alınamaz.
Oluşturulan deste: {n} / {total} · {name}
{total} desteden {n} tanesi oluşturuldu. Kalan mücevher: {gems}.
{n} deste açılsın mı? Her biri kendi kartlarına dönüşür. Bu geri alınamaz.
Açılan deste: {n} / {total} · {name}
{total} desteden {n} tanesi açıldı. Aldıkların: {cards}
Steam tarafından bekletiliyor
oluşturulabilir
yeniden mümkün: {when}
yeterli mücevher yok
Steam, cüzdanından farklı bir para biriminde yanıt verdi.
Bu fiyat çok sık değiştirildi. Lütfen bekle:
şu anda kimse almak istemiyor
alım emri çok düşük
Steam'de hâlâ bekliyor
fiyat zaten uygun
zaten en ucuz sensin
çok fazla düşerdi
yükseltme kapalı
çok kısa süredir pazarda
başka para birimi
henüz mümkün değil
yeterli mücevher yok
tek seferlik sınıra ulaşıldı
“Fiyatları al” en yüksek alım emrini de sorar
Alım emrine yalnızca en ucuz teklifin bu oranından itibaren sat (%, 0 = her zaman)
Alım emirlerinin kaç fiyat basamağı kullanılsın
Yeni fiyatlar daha yüksek de olabilir
Bir fiyatı asla şundan fazla düşürme (%)
Daha küçük fiyat değişikliklerini atla (kuruş)
Yalnızca en az bu kadar günlük ilanlar
Her oyundan kapalı kalacak desteler
Saklanacak mücevher
Takas edilemeyen deste veren mücevherleri de kullan
Tek seferde en fazla deste (0 = sınırsız)
""",
"ja": """
.
インベントリとマーケット
インベントリ・バッジ・マーケット
Steamアイテムの市場価格、ジェム換算値、バッジの進み具合を表示します。見るだけでは何も変わりません。オプションで許可し、正確な一覧を確認するまで何も販売されません。その後、Steamが出品ごとに公式モバイルアプリで再確認します。データはすべてこのPCに残ります。
インベントリ
バッジ
自分の出品
オプション
アイテム
ゲーム
種類
個数
最安の出品
受取額
ジェム
お得
備考
カード
レベル
状態
カード
フォイルカード
ブースターパック
背景
エモーティコン
ジェム
その他
販売
ジェム
販売不可
読み込む
価格を取得
ジェム換算値を取得
おすすめを選択
販売 …
ジェムに変換 …
バッジを作成 …
足りないカード
取り下げ …
停止
マーケットで開く
Steamに問い合わせ中 …
Steamの応答：リクエストが多すぎます。{minutes}分待ってから続けます。
停止しました。
{lines}種類、{pieces}個、手数料を引いて約{value}（価格がわかる分のみ）。
Steamがウォレットを表示しなかったため、今は販売できません。
価格：{n} / {total}
ジェム換算値：{n} / {total}
カードのあるバッジ{n}個：作成可能{ready}個、あと1枚{almost}個。
{name}：カードが{missing}枚足りません。合計約{cost}（価格不明{unknown}枚）。
出品{n}件、確認待ち{waiting}件、受取額の合計{value}。
出品済み：{n} / {total} · {name}
{total}個中{n}個を出品しました。
Steamアプリまたはメールで{n}件の出品を確認してください。
{total}個中{n}個のあと「{name}」で停止しました：{error} 自動では再試行しません。まず「自分の出品」を確認してください。
取り下げ済み：{n} / {total}
ジェムに変換済み：{n} / {total}
{n}個のアイテムを{gems}ジェムに変換しました。
バッジを作成しました：{name}
作成可能
あと{n}枚
完成
確認待ち
出品中
Steamコミュニティがログインを認識していません。無料パッケージのタブでログインし直してください。
Steamの応答：リクエストが多すぎます。後でもう一度お試しください。
Steamが拒否しました：
Steamから使える応答がありませんでした。
Steamがインベントリを渡しません。
Steamに接続できません。
これらのアイテムを出品しますか？
{pieces}個：購入者の支払い{gross}、Steamの手数料を引いた受取額{net}。以下の価格は1個あたりです。
今すぐ出品
このルールでは出品するものがありません。
除外（{n}）：
（今は）販売不可
フォイルカードは残す
除外したゲーム
手元に残す分
市場価格なし
最低価格未満
高額：単独で選択
1日の上限に到達
スタックはSteamで販売
{n}個のアイテムを{gems}ジェムに変換しますか？元に戻せません。
「{name}」を作成しますか？カード1セットを消費し、元に戻せません。
{n}件の出品を取り下げますか？アイテムはインベントリに戻ります。
先に一覧から選択してください。
販売はオフです。オプションで許可できます。
元に戻せないためオフになっています。オプションで許可できます。
販売を許可（必ずプレビューと確認あり）
価格のルール
値下げ幅（1/100単位）
価格の増減（%）
購入者が支払う最低価格
この価格を超えたら1個ずつ（0 = オフ）
各アイテムの手元に残す数
フォイルカードは販売しない
「おすすめを選択」の対象
販売しないゲーム（AppID）
1日の最大個数（0 = 無制限）
1日の最大金額（0 = 無制限）
価格取得の間隔（秒）
販売の間隔（秒）
「リクエストが多すぎます」後の待ち時間（分）
価格を使う時間（時間）
ウォレットが不明なときの通貨
ジェム、バッジ、ブースターパックを許可（元に戻せません）
最安の出品と同じ
最安の出品の少し下
最近の販売の中央値
出品と中央値の高い方
順番：
残りドロップが少ない順
残りドロップが多い順
プレイ時間が短い順
プレイ時間が長い順
名前順
AppID順
ランダム
ウォームアップ：この時間未満のゲームを先にまとめて起動（0 = オフ）：
ウォームアップ中の同時起動数：
出品価格
ブースターパック
最高の買い注文
費用（ジェム）
ジェムの価値
利益
買い注文を取得
買い注文に売却 …
パックを開ける …
新しい価格 …
パックを作成 …
買い注文: {n} / {total}
各アイテムは対応する買い注文の価格になり、通常はすぐに売れます。その注文がすでに消えていた場合、アイテムはこの価格のままマーケットに残ります。これより安く売れることはありません。
これらの価格を変更しますか？
{n} 件の出品の新しい価格。受取額は合計で {old} から {new} に変わります。
今すぐ変更
このルールでは変更するものがありません。
価格を変更: {n} / {total} · {name}
{total} 件中 {n} 件の価格を変更しました。
{n} 本のゲーム、今作成可能: {ready}。ジェム: {gems}（トレード可能: {tradable}）。
{gems} ジェムでブースターパックを {n} 個作成しますか？元に戻せません。
作成済みパック: {n} / {total} · {name}
{total} 個中 {n} 個のパックを作成しました。残りのジェム: {gems}。
ブースターパックを {n} 個開けますか？それぞれ中のカードに変わります。元に戻せません。
開封済みパック: {n} / {total} · {name}
{total} 個中 {n} 個のパックを開けました。入手: {cards}
Steam が保留中
作成可能
次に可能: {when}
ジェム不足
Steam がウォレットとは別の通貨で応答しました。
この価格は変更回数が多すぎます。お待ちください:
今は買い手がいません
買い注文が安すぎます
Steam でまだ待機中
価格はすでに適正
すでに最安値です
下がりすぎます
値上げはオフです
出品から日が浅い
別の通貨
まだ作成できません
ジェム不足
1 回の上限に達しました
「価格を取得」で最高の買い注文も調べる
最安の出品に対してこの割合以上の買い注文にだけ売る（%、0 = 常に）
使用する買い注文の価格段階の数
新しい価格は高くなってもよい
価格を次より大きく下げない（%）
これより小さい価格変更は見送る（1/100 単位）
この日数以上経った出品だけ
ゲームごとに開けずに残すパック
残しておくジェム
トレード不可のパックになるジェムも使う
一度に作成するパックの上限（0 = 無制限）
""",
"zh-CN": """
.
库存与市场
库存、徽章与市场
显示你的 Steam 物品的市场价格、宝石价值和徽章进度。查看不会改变任何内容。只有你在“选项”中允许并确认准确清单后才会出售。之后 Steam 还会在官方手机应用中逐一确认每个上架。所有数据都留在这台电脑上。
库存
徽章
我的上架
选项
物品
游戏
类型
数量
最低报价
你得到
宝石
更划算
备注
卡牌
等级
状态
卡牌
闪亮卡牌
补充包
背景
表情
宝石
其他
出售
宝石
不可出售
载入
获取价格
获取宝石价值
推荐选择
出售 …
转换为宝石 …
制作徽章 …
缺少的卡牌
撤回 …
停止
在市场中打开
正在询问 Steam …
Steam 提示：请求过多。等待 {minutes} 分钟后继续。
已停止。
{lines} 种物品，共 {pieces} 件，扣除费用后约值 {value}（按已知价格计算）。
Steam 未显示钱包，因此目前无法出售。
价格：{n} / {total}
宝石价值：{n} / {total}
{n} 个带卡牌的徽章：{ready} 个可制作，{almost} 个只差一张卡牌。
{name}：缺少 {missing} 张卡牌，合计约 {cost}（{unknown} 张无价格）。
{n} 个上架，{waiting} 个等待你确认，你合计可得 {value}。
已上架：{n} / {total} · {name}
已上架 {n} / {total}。
请在 Steam 应用或电子邮件中确认 {n} 个上架。
在完成 {n} / {total} 后停在“{name}”：{error} 不会自动重试。请先查看“我的上架”。
已撤回：{n} / {total}
已转换为宝石：{n} / {total}
已将 {n} 件物品转换为 {gems} 个宝石。
已制作徽章：{name}
可制作
缺 {n} 张
已集齐
等待确认
出售中
Steam 社区未识别你的登录。请在“免费包”标签页重新登录。
Steam 提示：请求过多。请稍后再试。
Steam 已拒绝：
Steam 没有给出可用的答复。
Steam 不提供该库存。
无法连接 Steam。
要上架这些物品吗？
{pieces} 件：买家支付 {gross}，扣除 Steam 费用后你得到 {net}。下方价格为单件价格。
立即上架
按这些规则没有可上架的物品。
已排除（{n}）：
（目前）不可出售
保留闪亮卡牌
游戏已排除
保留的副本
无市场价格
低于最低价格
较贵：请单独选择
已达每日上限
堆叠物品，请在 Steam 出售
要将 {n} 件物品转换为 {gems} 个宝石吗？此操作无法撤销。
要制作“{name}”吗？这会消耗一整套卡牌，且无法撤销。
要从市场撤回 {n} 个上架吗？物品会回到你的库存。
请先在列表中选择。
出售功能已关闭。可在“选项”中允许。
此操作无法撤销，因此默认关闭。可在“选项”中允许。
允许出售（始终有预览和确认）
价格规则
低于最低价（百分之一单位）
提高或降低价格（%）
买家支付的最低价格
高于此价格只能逐件出售（0 = 关闭）
每种物品保留的数量
从不出售闪亮卡牌
“推荐选择”包括
从不出售这些游戏的物品（AppID）
每天最多件数（0 = 不限）
每天最多金额（0 = 不限）
价格查询间隔（秒）
出售间隔（秒）
“请求过多”后的等待时间（分钟）
价格有效时间（小时）
钱包未知时使用的货币
允许宝石、徽章和补充包操作（无法撤销）
与最低报价相同
略低于最低报价
近期成交的中位数
报价与中位数中较高者
顺序：
剩余掉落最少的优先
剩余掉落最多的优先
游玩最少的优先
游玩最多的优先
按名称
按 AppID
随机
预热：先一起运行低于此小时数的游戏（0 = 关闭）：
预热时同时运行的游戏数：
你的价格
补充包
最高求购价
成本（宝石）
宝石价值
利润
获取求购订单
卖给求购订单 …
打开补充包 …
新价格 …
制作补充包 …
求购订单：{n} / {total}
每件物品按其匹配的求购订单定价，通常会立即售出。如果届时订单已消失，物品会以此价格留在市场上。绝不会以更低价格售出。
更改这些价格？
{n} 个上架物品的新价格。您的总所得将从 {old} 变为 {new}。
立即更改
按这些规则没有可更改的内容。
价格已更改：{n} / {total} · {name}
已更改 {n} / {total} 个价格。
{n} 款游戏，现在可制作 {ready} 款。宝石：{gems}，其中可交易：{tradable}。
用 {gems} 宝石制作 {n} 个补充包？此操作无法撤销。
已制作补充包：{n} / {total} · {name}
已制作 {n} / {total} 个补充包。剩余宝石：{gems}。
打开 {n} 个补充包？每个都会变成其中的卡牌。此操作无法撤销。
已打开补充包：{n} / {total} · {name}
已打开 {n} / {total} 个补充包。您获得：{cards}
被 Steam 暂挂
可以制作
再次可用：{when}
宝石不足
Steam 返回的货币与您的钱包不同。
此价格更改过于频繁。请等待：
目前无人求购
求购价过低
仍在 Steam 等待中
价格已合适
您已是最低价
降幅过大
已关闭涨价
上架时间太短
其他货币
暂时无法制作
宝石不足
已达单次上限
“获取价格”时也查询最高求购价
仅当求购价达到最低售价的此比例时才卖（%，0 = 始终）
使用多少档求购价格
新价格也可以更高
降价幅度绝不超过（%）
忽略更小的价格变动（分）
仅限上架至少这么多天的物品
每款游戏保留不打开的补充包
保留的宝石
也使用会产生不可交易补充包的宝石
单次最多制作的补充包（0 = 不限）
""",
"zh-TW": """
.
物品庫與市集
物品庫、徽章與市集
顯示你的 Steam 物品的市集價格、寶石價值和徽章進度。檢視不會變更任何內容。只有你在「選項」中允許並確認準確清單後才會出售。之後 Steam 還會在官方手機應用程式中逐一確認每個上架。所有資料都留在這台電腦上。
物品庫
徽章
我的上架
選項
物品
遊戲
類型
數量
最低報價
你得到
寶石
更划算
備註
卡片
等級
狀態
卡片
閃亮卡片
擴充包
背景
表情符號
寶石
其他
出售
寶石
無法出售
載入
取得價格
取得寶石價值
推薦選取
出售 …
轉換為寶石 …
製作徽章 …
缺少的卡片
撤回 …
停止
在市集中開啟
正在詢問 Steam …
Steam 提示：請求過多。等待 {minutes} 分鐘後繼續。
已停止。
{lines} 種物品，共 {pieces} 件，扣除費用後約值 {value}（依已知價格計算）。
Steam 未顯示錢包，因此目前無法出售。
價格：{n} / {total}
寶石價值：{n} / {total}
{n} 個有卡片的徽章：{ready} 個可製作，{almost} 個只差一張卡片。
{name}：缺少 {missing} 張卡片，合計約 {cost}（{unknown} 張無價格）。
{n} 個上架，{waiting} 個等待你確認，你合計可得 {value}。
已上架：{n} / {total} · {name}
已上架 {n} / {total}。
請在 Steam 應用程式或電子郵件中確認 {n} 個上架。
在完成 {n} / {total} 後停在「{name}」：{error} 不會自動重試。請先查看「我的上架」。
已撤回：{n} / {total}
已轉換為寶石：{n} / {total}
已將 {n} 件物品轉換為 {gems} 個寶石。
已製作徽章：{name}
可製作
缺 {n} 張
已集齊
等待確認
出售中
Steam 社群未辨識你的登入。請在「免費套件」分頁重新登入。
Steam 提示：請求過多。請稍後再試。
Steam 已拒絕：
Steam 沒有給出可用的回覆。
Steam 不提供該物品庫。
無法連線到 Steam。
要上架這些物品嗎？
{pieces} 件：買家支付 {gross}，扣除 Steam 費用後你得到 {net}。下方價格為單件價格。
立即上架
依這些規則沒有可上架的物品。
已排除（{n}）：
（目前）無法出售
保留閃亮卡片
遊戲已排除
保留的複本
無市集價格
低於最低價格
較貴：請單獨選取
已達每日上限
堆疊物品，請在 Steam 出售
要將 {n} 件物品轉換為 {gems} 個寶石嗎？此操作無法復原。
要製作「{name}」嗎？這會消耗一整套卡片，且無法復原。
要從市集撤回 {n} 個上架嗎？物品會回到你的物品庫。
請先在清單中選取。
出售功能已關閉。可在「選項」中允許。
此操作無法復原，因此預設關閉。可在「選項」中允許。
允許出售（一律有預覽和確認）
價格規則
低於最低價（百分之一單位）
提高或降低價格（%）
買家支付的最低價格
高於此價格只能逐件出售（0 = 關閉）
每種物品保留的數量
永不出售閃亮卡片
「推薦選取」包括
永不出售這些遊戲的物品（AppID）
每天最多件數（0 = 不限）
每天最多金額（0 = 不限）
價格查詢間隔（秒）
出售間隔（秒）
「請求過多」後的等待時間（分鐘）
價格有效時間（小時）
錢包未知時使用的貨幣
允許寶石、徽章和補充包操作（無法復原）
與最低報價相同
略低於最低報價
近期成交的中位數
報價與中位數中較高者
順序：
剩餘掉落最少的優先
剩餘掉落最多的優先
遊玩最少的優先
遊玩最多的優先
依名稱
依 AppID
隨機
預熱：先一起執行低於此小時數的遊戲（0 = 關閉）：
預熱時同時執行的遊戲數：
你的價格
補充包
最高求購價
成本（寶石）
寶石價值
利潤
取得求購訂單
賣給求購訂單 …
開啟補充包 …
新價格 …
製作補充包 …
求購訂單：{n} / {total}
每件物品會依其對應的求購訂單定價，通常會立即售出。若屆時訂單已消失，物品會以此價格留在市集上。絕不會以更低價格售出。
變更這些價格？
{n} 個上架物品的新價格。您的總所得將從 {old} 變為 {new}。
立即變更
依這些規則沒有可變更的內容。
價格已變更：{n} / {total} · {name}
已變更 {n} / {total} 個價格。
{n} 款遊戲，現在可製作 {ready} 款。寶石：{gems}，其中可交易：{tradable}。
用 {gems} 寶石製作 {n} 個補充包？此操作無法復原。
已製作補充包：{n} / {total} · {name}
已製作 {n} / {total} 個補充包。剩餘寶石：{gems}。
開啟 {n} 個補充包？每個都會變成其中的卡片。此操作無法復原。
已開啟補充包：{n} / {total} · {name}
已開啟 {n} / {total} 個補充包。您獲得：{cards}
被 Steam 暫時保留
可以製作
再次可用：{when}
寶石不足
Steam 回傳的貨幣與您的錢包不同。
此價格變更過於頻繁。請等待：
目前無人求購
求購價過低
仍在 Steam 等待中
價格已合適
您已是最低價
降幅過大
已關閉漲價
上架時間太短
其他貨幣
暫時無法製作
寶石不足
已達單次上限
「取得價格」時也查詢最高求購價
僅當求購價達到最低售價的此比例時才賣（%，0 = 一律）
使用多少檔求購價格
新價格也可以更高
降價幅度絕不超過（%）
忽略更小的價格變動（分）
僅限上架至少這麼多天的物品
每款遊戲保留不開啟的補充包
保留的寶石
也使用會產生不可交易補充包的寶石
單次最多製作的補充包（0 = 不限）
""",
"ko": """
.
보관함 및 장터
보관함, 배지 및 장터
Steam 아이템의 장터 가격, 보석 가치, 배지 진행도를 보여 줍니다. 보기만 해서는 아무것도 바뀌지 않습니다. 옵션에서 허용하고 정확한 목록을 확인하기 전에는 아무것도 판매되지 않습니다. 그 뒤 Steam이 공식 모바일 앱에서 등록마다 다시 확인합니다. 모든 데이터는 이 컴퓨터에 남습니다.
보관함
배지
내 등록
옵션
아이템
게임
종류
개수
최저 제안
받는 금액
보석
더 나은 쪽
비고
카드
레벨
상태
카드
은박 카드
부스터 팩
배경
이모티콘
보석
기타
판매
보석
판매 불가
불러오기
가격 가져오기
보석 가치 가져오기
추천 선택
판매 …
보석으로 변환 …
배지 제작 …
없는 카드
철회 …
중지
장터에서 열기
Steam에 문의 중 …
Steam 응답: 요청이 너무 많습니다. {minutes}분 기다린 뒤 계속합니다.
중지했습니다.
{lines}종, {pieces}개, 수수료를 뺀 가치 약 {value}(알려진 가격 기준).
Steam이 지갑을 표시하지 않아 지금은 판매할 수 없습니다.
가격: {n} / {total}
보석 가치: {n} / {total}
카드가 있는 배지 {n}개: 제작 가능 {ready}개, 카드 한 장 부족 {almost}개.
{name}: 카드 {missing}장 부족, 합계 약 {cost} (가격 없음 {unknown}장).
등록 {n}개, 확인 대기 {waiting}개, 받는 금액 합계 {value}.
등록됨: {n} / {total} · {name}
{total}개 중 {n}개를 등록했습니다.
Steam 앱이나 이메일에서 등록 {n}개를 확인해 주세요.
{total}개 중 {n}개 후 ‘{name}’에서 멈췄습니다: {error} 자동으로 다시 시도하지 않습니다. 먼저 ‘내 등록’을 확인하세요.
철회됨: {n} / {total}
보석으로 변환됨: {n} / {total}
아이템 {n}개를 보석 {gems}개로 변환했습니다.
배지 제작 완료: {name}
제작 가능
{n}장 부족
완성
확인 대기
판매 중
Steam 커뮤니티가 로그인을 인식하지 못합니다. 무료 패키지 탭에서 다시 로그인하세요.
Steam 응답: 요청이 너무 많습니다. 나중에 다시 시도하세요.
Steam이 거부했습니다:
Steam이 쓸 수 있는 응답을 주지 않았습니다.
Steam이 보관함을 제공하지 않습니다.
Steam에 연결할 수 없습니다.
이 아이템들을 등록할까요?
{pieces}개: 구매자 지불액 {gross}, Steam 수수료를 뺀 받는 금액 {net}. 아래 가격은 개당 가격입니다.
지금 등록
이 규칙으로는 등록할 것이 없습니다.
제외됨 ({n}):
(지금은) 판매 불가
은박 카드는 보관
제외된 게임
보관할 사본
장터 가격 없음
최저 가격 미만
비쌈: 따로 선택
하루 한도 도달
묶음은 Steam에서 판매
아이템 {n}개를 보석 {gems}개로 변환할까요? 되돌릴 수 없습니다.
‘{name}’ 배지를 제작할까요? 카드 한 세트를 소모하며 되돌릴 수 없습니다.
등록 {n}개를 장터에서 철회할까요? 아이템은 보관함으로 돌아옵니다.
먼저 목록에서 선택하세요.
판매가 꺼져 있습니다. 옵션에서 허용할 수 있습니다.
되돌릴 수 없어서 꺼져 있습니다. 옵션에서 허용할 수 있습니다.
판매 허용 (항상 미리보기와 확인)
가격 규칙
낮출 금액 (1/100 단위)
가격 올리기 또는 내리기 (%)
구매자가 내는 최저 가격
이 가격을 넘으면 하나씩만 (0 = 끔)
아이템마다 보관할 개수
은박 카드는 절대 판매 안 함
‘추천 선택’ 대상
절대 판매하지 않을 게임 (AppID)
하루 최대 개수 (0 = 제한 없음)
하루 최대 금액 (0 = 제한 없음)
가격 조회 간격 (초)
판매 간격 (초)
‘요청이 너무 많음’ 후 대기 시간 (분)
가격 사용 시간 (시간)
지갑을 모를 때의 통화
보석, 배지, 부스터 팩 허용 (되돌릴 수 없음)
최저 제안과 같게
최저 제안보다 조금 낮게
최근 판매의 중앙값
제안과 중앙값 중 높은 쪽
순서:
남은 드롭이 적은 순
남은 드롭이 많은 순
적게 플레이한 순
많이 플레이한 순
이름순
AppID순
무작위
예열: 이 시간보다 적게 한 게임을 먼저 함께 실행 (0 = 끔):
예열 중 동시에 실행할 게임 수:
내 가격
부스터 팩
최고 구매 주문
비용 (보석)
보석 가치
이익
구매 주문 가져오기
구매 주문에 판매 …
부스터 팩 열기 …
새 가격 …
부스터 팩 만들기 …
구매 주문: {n} / {total}
각 아이템은 맞는 구매 주문의 가격으로 등록되며 보통 바로 팔립니다. 그사이 주문이 사라졌다면 아이템은 이 가격으로 장터에 남습니다. 더 싸게 팔리는 일은 없습니다.
이 가격들을 변경할까요?
등록 {n}건의 새 가격입니다. 받을 금액 합계가 {old}에서 {new}(으)로 바뀝니다.
지금 변경
이 규칙으로는 변경할 것이 없습니다.
가격 변경됨: {n} / {total} · {name}
{total}개 중 {n}개의 가격을 변경했습니다.
게임 {n}개, 지금 가능 {ready}개. 보석: {gems}, 교환 가능: {tradable}.
보석 {gems}개로 부스터 팩 {n}개를 만들까요? 되돌릴 수 없습니다.
만든 부스터 팩: {n} / {total} · {name}
{total}개 중 {n}개의 부스터 팩을 만들었습니다. 남은 보석: {gems}.
부스터 팩 {n}개를 열까요? 각각 안에 든 카드로 바뀝니다. 되돌릴 수 없습니다.
연 부스터 팩: {n} / {total} · {name}
{total}개 중 {n}개의 부스터 팩을 열었습니다. 받은 카드: {cards}
Steam에서 보류 중
만들 수 있음
다시 가능: {when}
보석 부족
Steam이 지갑과 다른 통화로 응답했습니다.
이 가격은 너무 자주 변경되었습니다. 기다려 주세요:
지금은 사려는 사람이 없음
구매 주문이 너무 낮음
Steam에서 아직 대기 중
가격이 이미 적절함
이미 최저가임
너무 많이 내려감
인상이 꺼져 있음
등록한 지 얼마 안 됨
다른 통화
아직 불가능
보석 부족
한 번의 한도에 도달
“가격 가져오기”에서 최고 구매 주문도 조회
최저가의 이 비율 이상인 구매 주문에만 판매 (%, 0 = 항상)
사용할 구매 주문 가격 단계 수
새 가격은 더 높아질 수도 있음
가격을 이보다 많이 내리지 않음 (%)
더 작은 가격 변경은 건너뜀 (1/100 단위)
최소 이 일수가 지난 등록만
게임별로 열지 않고 남길 부스터 팩
남겨 둘 보석
교환 불가 팩이 되는 보석도 사용
한 번에 만들 최대 부스터 팩 (0 = 제한 없음)
""",
"ar": """
.
المخزون والسوق
المخزون والشارات والسوق
عناصر Steam لديك مع سعر السوق وقيمتها بالجواهر وتقدّم الشارات. المشاهدة لا تغيّر شيئًا. لا يُباع شيء حتى تسمح بذلك في «الخيارات» وتؤكد القائمة الدقيقة. بعدها يسألك Steam مرة أخرى عن كل عرض في تطبيقه للهاتف. كل شيء يبقى على هذا الحاسوب.
المخزون
الشارات
عروضي
الخيارات
العنصر
اللعبة
النوع
العدد
أرخص عرض
تحصل على
الجواهر
الأفضل
ملاحظة
البطاقات
المستوى
الحالة
بطاقة
بطاقة لامعة
حزمة بطاقات
خلفية
رمز تعبيري
جواهر
أخرى
البيع
الجواهر
غير قابل للبيع
تحميل
جلب الأسعار
جلب قيم الجواهر
اقتراح
بيع …
تحويل إلى جواهر …
صنع الشارة …
البطاقات الناقصة
سحب …
إيقاف
فتح في السوق
جارٍ سؤال Steam …
يقول Steam: طلبات كثيرة جدًا. الانتظار {minutes} دقيقة ثم المتابعة.
تم الإيقاف.
{lines} عنصرًا مختلفًا، {pieces} قطعة، بقيمة نحو {value} بعد الرسوم (حسب الأسعار المعروفة).
لم يعرض Steam أي محفظة، لذلك لا يمكن البيع الآن.
الأسعار: {n} من {total}
قيم الجواهر: {n} من {total}
{n} شارة ذات بطاقات: {ready} جاهزة للصنع، و{almost} تنقصها بطاقة واحدة.
{name}: تنقص {missing} بطاقة، بنحو {cost} إجمالًا ({unknown} بلا سعر).
{n} عرضًا، {waiting} بانتظار تأكيدك، ومجموع ما تحصل عليه {value}.
تم العرض: {n} من {total} · {name}
تم عرض {n} من {total}.
يرجى تأكيد {n} عرضًا في تطبيق Steam أو عبر البريد.
توقف عند «{name}» بعد {n} من {total}: {error} لا تُعاد المحاولة تلقائيًا. انظر أولًا في «عروضي».
تم السحب: {n} من {total}
تم التحويل إلى جواهر: {n} من {total}
تم تحويل {n} عنصرًا إلى {gems} جوهرة.
تم صنع الشارة: {name}
جاهزة للصنع
ينقص {n}
مكتملة
بانتظار التأكيد
في السوق
لا يرى مجتمع Steam تسجيل دخولك. سجّل الدخول من جديد في تبويب الحزم المجانية.
يقول Steam: طلبات كثيرة جدًا. حاول لاحقًا.
رفض Steam:
لم يقدّم Steam إجابة صالحة.
لا يتيح Steam المخزون.
لا يوجد اتصال بـ Steam.
هل تريد عرض هذه العناصر؟
{pieces} قطعة: يدفع المشترون {gross}، وتحصل على {net} بعد رسوم Steam. الأسعار أدناه لكل قطعة.
اعرض الآن
لا يوجد ما يُعرض وفق هذه القواعد.
مستبعد ({n}):
لا يمكن بيعه (الآن)
البطاقات اللامعة تبقى
اللعبة مستثناة
النسخ التي تبقى
لا سعر في السوق
أقل من أدنى سعر
غالٍ: حدّده وحده
بلغت الحد اليومي
كومة، بعها في Steam
تحويل {n} عنصرًا إلى {gems} جوهرة؟ لا يمكن التراجع عن ذلك.
صنع «{name}»؟ يستهلك ذلك مجموعة بطاقات كاملة ولا يمكن التراجع عنه.
سحب {n} عرضًا من السوق؟ تعود العناصر إلى مخزونك.
حدّد شيئًا في القائمة أولًا.
البيع متوقف. يمكنك السماح به في «الخيارات».
لا يمكن التراجع عن هذا، لذلك هو متوقف. يمكنك السماح به في «الخيارات».
السماح بالبيع (دائمًا مع معاينة وسؤال)
قاعدة السعر
خفض السعر بمقدار (أجزاء المئة)
رفع السعر أو خفضه (%)
أدنى سعر يدفعه المشتري
فوق هذا السعر واحدًا واحدًا فقط (0 = متوقف)
عدد النسخ التي تبقى من كل عنصر
عدم بيع البطاقات اللامعة أبدًا
«اقتراح» يختار
عدم بيع عناصر هذه الألعاب أبدًا (AppID)
أقصى عدد قطع يوميًا (0 = بلا حد)
أقصى مبلغ يوميًا (0 = بلا حد)
الفاصل بين الأسعار (ثوانٍ)
الفاصل بين عمليات البيع (ثوانٍ)
الانتظار بعد «طلبات كثيرة جدًا» (دقائق)
مدة استخدام السعر (ساعات)
العملة ما دامت المحفظة غير معروفة
السماح بالجواهر والشارات وحزم البطاقات (لا يمكن التراجع)
مثل أرخص عرض
أقل قليلًا من أرخص عرض
وسيط المبيعات الأخيرة
الأعلى بين العرض والوسيط
الترتيب:
الأقل بطاقات متبقية أولًا
الأكثر بطاقات متبقية أولًا
الأقل لعبًا أولًا
الأكثر لعبًا أولًا
حسب الاسم
حسب AppID
عشوائي
الإحماء: شغّل أولًا معًا الألعاب التي تقل عن هذا العدد من الساعات (0 = متوقف):
الألعاب المتزامنة أثناء الإحماء:
سعرك
حزم البطاقات
أعلى طلب شراء
التكلفة (جواهر)
قيمة الجواهر
الربح
جلب طلبات الشراء
البيع لطلبات الشراء …
فتح الحزمة …
سعر جديد …
إنشاء حزمة …
طلبات الشراء: {n} من {total}
تحصل كل قطعة على سعر طلب الشراء المطابق لها وتُباع عادة على الفور. إذا اختفى الطلب حتى ذلك الحين تبقى القطعة في السوق بهذا السعر. لا تُباع أبدًا بأقل منه.
تغيير هذه الأسعار؟
أسعار جديدة لعدد {n} من العروض. تتغير حصتك الإجمالية من {old} إلى {new}.
تغيير الآن
لا شيء لتغييره وفق هذه القواعد.
تم تغيير السعر: {n} من {total} · {name}
تم تغيير {n} من {total} من الأسعار.
{n} لعبة، يمكن إنشاء {ready} الآن. الجواهر: {gems}، منها قابلة للتبادل: {tradable}.
إنشاء {n} حزمة مقابل {gems} جوهرة؟ لا يمكن التراجع عن ذلك.
حزم تم إنشاؤها: {n} من {total} · {name}
تم إنشاء {n} من {total} حزمة. الجواهر المتبقية: {gems}.
فتح {n} حزمة؟ تتحول كل واحدة إلى بطاقاتها. لا يمكن التراجع عن ذلك.
حزم تم فتحها: {n} من {total} · {name}
تم فتح {n} من {total} حزمة. حصلت على: {cards}
محتجز لدى Steam
يمكن إنشاؤها
متاح مجددًا: {when}
الجواهر غير كافية
أجاب Steam بعملة مختلفة عن عملة محفظتك.
تم تغيير هذا السعر كثيرًا. يرجى الانتظار:
لا أحد يريد شراءه الآن
طلب الشراء منخفض جدًا
ما زال قيد الانتظار لدى Steam
السعر مناسب بالفعل
عرضك هو الأرخص بالفعل
سينخفض كثيرًا
رفع السعر معطّل
معروض منذ وقت قصير
عملة أخرى
غير ممكن بعد
الجواهر غير كافية
تم بلوغ الحد لكل مرة
«جلب الأسعار» يسأل أيضًا عن أعلى طلب شراء
البيع لطلب شراء فقط ابتداءً من هذه النسبة من أرخص عرض (%، 0 = دائمًا)
عدد مستويات أسعار طلبات الشراء المستخدمة
يمكن أن تكون الأسعار الجديدة أعلى أيضًا
عدم خفض السعر أبدًا بأكثر من (%)
تجاهل تغييرات السعر الأصغر (سنت)
فقط العروض التي مضى عليها هذا العدد من الأيام على الأقل
حزم كل لعبة التي تبقى مغلقة
الجواهر التي يُحتفظ بها
استخدام الجواهر التي تعطي حزمة غير قابلة للتبادل أيضًا
أقصى عدد حزم تُنشأ دفعة واحدة (0 = بلا حد)
""",
"hi": """
.
इन्वेंटरी और बाज़ार
इन्वेंटरी, बैज और बाज़ार
आपके Steam आइटम, बाज़ार मूल्य, रत्न मूल्य और बैज की प्रगति के साथ। देखने से कुछ नहीं बदलता। जब तक आप विकल्पों में अनुमति न दें और सटीक सूची की पुष्टि न करें, कुछ नहीं बिकता। उसके बाद Steam हर लिस्टिंग के लिए अपने मोबाइल ऐप में फिर पूछता है। सब कुछ इसी कंप्यूटर पर रहता है।
इन्वेंटरी
बैज
मेरी लिस्टिंग
विकल्प
आइटम
गेम
प्रकार
संख्या
सबसे सस्ता प्रस्ताव
आपको मिलेगा
रत्न
बेहतर
टिप्पणी
कार्ड
स्तर
स्थिति
कार्ड
फ़ॉइल कार्ड
बूस्टर पैक
पृष्ठभूमि
इमोटिकॉन
रत्न
अन्य
बेचें
रत्न
बेचा नहीं जा सकता
लोड करें
मूल्य लाएँ
रत्न मूल्य लाएँ
सुझाव दें
बेचें …
रत्नों में बदलें …
बैज बनाएँ …
छूटे हुए कार्ड
वापस लें …
रोकें
बाज़ार में खोलें
Steam से पूछा जा रहा है …
Steam कहता है: बहुत अधिक अनुरोध। {minutes} मिनट रुककर आगे बढ़ेंगे।
रोका गया।
{lines} अलग आइटम, {pieces} नग, शुल्क के बाद लगभग {value} (ज्ञात मूल्यों के अनुसार)।
Steam ने वॉलेट नहीं दिखाया, इसलिए अभी बेचना संभव नहीं है।
मूल्य: {total} में से {n}
रत्न मूल्य: {total} में से {n}
कार्ड वाले {n} बैज: {ready} बनाने के लिए तैयार, {almost} में एक कार्ड कम।
{name}: {missing} कार्ड कम, कुल लगभग {cost} ({unknown} बिना मूल्य)।
{n} लिस्टिंग, {waiting} आपकी पुष्टि की प्रतीक्षा में, आपके लिए कुल {value}।
लिस्ट किए: {total} में से {n} · {name}
{total} में से {n} लिस्ट किए गए।
कृपया Steam ऐप या ई-मेल में {n} लिस्टिंग की पुष्टि करें।
{total} में से {n} के बाद “{name}” पर रुका: {error} अपने आप दोबारा कोशिश नहीं होती। पहले “मेरी लिस्टिंग” देखें।
वापस लिए: {total} में से {n}
रत्नों में बदले: {total} में से {n}
{n} आइटम {gems} रत्नों में बदले गए।
बैज बनाया गया: {name}
बनाने के लिए तैयार
{n} कम
पूरा
पुष्टि की प्रतीक्षा में
बाज़ार में
Steam समुदाय को आपका लॉगिन नहीं दिखता। मुफ़्त पैकेज टैब में फिर से लॉगिन करें।
Steam कहता है: बहुत अधिक अनुरोध। कृपया बाद में कोशिश करें।
Steam ने मना किया:
Steam ने उपयोगी उत्तर नहीं दिया।
Steam इन्वेंटरी नहीं दे रहा है।
Steam से कनेक्शन नहीं है।
ये आइटम लिस्ट करें?
{pieces} नग: ख़रीदार {gross} देंगे, Steam शुल्क के बाद आपको {net} मिलेंगे। नीचे के मूल्य प्रति नग हैं।
अभी लिस्ट करें
इन नियमों से लिस्ट करने को कुछ नहीं है।
छोड़े गए ({n}):
(अभी) बेचा नहीं जा सकता
फ़ॉइल कार्ड रहेंगे
गेम अपवर्जित है
रखी जाने वाली प्रतियाँ
बाज़ार मूल्य नहीं
न्यूनतम मूल्य से कम
महँगा: अकेले चुनें
दैनिक सीमा पूरी
ढेर, इसे Steam पर बेचें
{n} आइटम को {gems} रत्नों में बदलें? इसे वापस नहीं किया जा सकता।
“{name}” बनाएँ? इसमें कार्ड का पूरा सेट ख़र्च होता है और इसे वापस नहीं किया जा सकता।
{n} लिस्टिंग बाज़ार से हटाएँ? आइटम आपकी इन्वेंटरी में लौट आएँगे।
कृपया पहले सूची में कुछ चुनें।
बेचना बंद है। आप इसे विकल्पों में अनुमति दे सकते हैं।
इसे वापस नहीं किया जा सकता, इसलिए यह बंद है। आप इसे विकल्पों में अनुमति दे सकते हैं।
बेचने की अनुमति दें (हमेशा पूर्वावलोकन और पुष्टि के साथ)
मूल्य नियम
इतना कम रखें (सौवाँ भाग)
मूल्य बढ़ाएँ या घटाएँ (%)
ख़रीदार का न्यूनतम मूल्य
इस मूल्य से ऊपर केवल एक-एक (0 = बंद)
हर आइटम की रखी जाने वाली प्रतियाँ
फ़ॉइल कार्ड कभी न बेचें
“सुझाव दें” चुनता है
इन गेम के आइटम कभी न बेचें (AppID)
प्रतिदिन अधिकतम नग (0 = कोई सीमा नहीं)
प्रतिदिन अधिकतम राशि (0 = कोई सीमा नहीं)
मूल्यों के बीच विराम (सेकंड)
बिक्री के बीच विराम (सेकंड)
“बहुत अधिक अनुरोध” के बाद प्रतीक्षा (मिनट)
एक मूल्य का उपयोग (घंटे)
वॉलेट अज्ञात होने पर मुद्रा
रत्न, बैज और बूस्टर पैक की अनुमति दें (वापस नहीं होगा)
सबसे सस्ते प्रस्ताव जितना
सबसे सस्ते प्रस्ताव से थोड़ा कम
हाल की बिक्री का माध्यक
प्रस्ताव और माध्यक में से अधिक
क्रम:
सबसे कम बचे ड्रॉप पहले
सबसे अधिक बचे ड्रॉप पहले
सबसे कम खेले गए पहले
सबसे अधिक खेले गए पहले
नाम से
AppID से
यादृच्छिक
वार्म-अप: पहले इतने घंटों से कम वाले गेम साथ चलाएँ (0 = बंद):
वार्म-अप में एक साथ गेम:
आपका मूल्य
बूस्टर पैक
सबसे ऊँचा खरीद ऑर्डर
लागत (रत्न)
रत्नों का मूल्य
लाभ
खरीद ऑर्डर लाएँ
खरीद ऑर्डर को बेचें …
बूस्टर खोलें …
नया मूल्य …
बूस्टर बनाएँ …
खरीद ऑर्डर: {total} में से {n}
हर वस्तु को उससे मिलने वाले खरीद ऑर्डर का मूल्य मिलता है और वह आमतौर पर तुरंत बिक जाती है। अगर तब तक ऑर्डर हट गया हो, तो वस्तु इसी मूल्य पर बाज़ार में रहती है। वह कभी इससे कम में नहीं बिकती।
ये मूल्य बदलें?
{n} लिस्टिंग के नए मूल्य। आपका कुल हिस्सा {old} से {new} हो जाएगा।
अभी बदलें
इन नियमों से बदलने को कुछ नहीं है।
मूल्य बदला: {total} में से {n} · {name}
{total} में से {n} मूल्य बदले गए।
{n} गेम, {ready} अभी बन सकते हैं। रत्न: {gems}, जिनमें से व्यापार योग्य: {tradable}।
{gems} रत्नों से {n} बूस्टर पैक बनाएँ? यह वापस नहीं होगा।
बने बूस्टर: {total} में से {n} · {name}
{total} में से {n} बूस्टर पैक बने। बचे रत्न: {gems}।
{n} बूस्टर पैक खोलें? हर पैक अपने कार्डों में बदल जाता है। यह वापस नहीं होगा।
खुले बूस्टर: {total} में से {n} · {name}
{total} में से {n} बूस्टर पैक खुले। आपको मिला: {cards}
Steam ने रोका है
बनाया जा सकता है
फिर संभव: {when}
पर्याप्त रत्न नहीं
Steam ने आपके वॉलेट से अलग मुद्रा में उत्तर दिया।
यह मूल्य बहुत बार बदला गया। कृपया प्रतीक्षा करें:
अभी कोई खरीदना नहीं चाहता
खरीद ऑर्डर बहुत कम
Steam पर अभी प्रतीक्षा में
मूल्य पहले से सही
आप पहले से सबसे सस्ते हैं
बहुत अधिक गिर जाएगा
बढ़ाना बंद है
हाल ही में लिस्ट किया गया
दूसरी मुद्रा
अभी संभव नहीं
पर्याप्त रत्न नहीं
एक बार की सीमा पूरी
“मूल्य लाएँ” सबसे ऊँचा खरीद ऑर्डर भी पूछे
खरीद ऑर्डर को तभी बेचें जब वह सबसे सस्ते प्रस्ताव के इस हिस्से तक हो (%, 0 = हमेशा)
खरीद ऑर्डर के कितने मूल्य स्तर उपयोग हों
नए मूल्य अधिक भी हो सकते हैं
मूल्य कभी इससे अधिक न घटाएँ (%)
इससे छोटे मूल्य बदलाव छोड़ें (सेंट)
केवल कम से कम इतने दिन पुरानी लिस्टिंग
हर गेम के बूस्टर पैक जो बंद रहें
बचाकर रखे जाने वाले रत्न
वे रत्न भी उपयोग करें जिनसे गैर-व्यापार योग्य पैक बनता है
एक बार में अधिकतम बूस्टर पैक (0 = कोई सीमा नहीं)
""",
}


def _block(lang: str) -> dict[str, str]:
    lines = _BLOCKS[lang].strip("\n").split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"i18n_market: {lang} has {len(lines)} texts instead of {len(KEYS)}")
    return dict(zip(KEYS, lines))


TEXTS = {lang: _block(lang) for lang in _BLOCKS}
