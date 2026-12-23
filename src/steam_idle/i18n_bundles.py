"""Texts of the pack search and the Steam cart (v4.5.4), all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`.
``packaging/bundles_l10n.py`` writes them into the Flutter app.
"""
from __future__ import annotations

KEYS = tuple("""
bd_tab_packs bd_hint bd_load bd_refresh bd_first bd_loading bd_failed bd_state bd_text bd_min_games bd_max_price
bd_max_per bd_adult bd_owned bd_owned_any bd_owned_new bd_owned_none bd_kind_bundle bd_kind_sub bd_col_new
bd_col_per_game bd_col_per_new bd_col_ends bd_preset_per_game bd_preset_most bd_preset_under1 bd_preset_under5
bd_preset_good bd_preset_deals bd_preset_ending bd_opt_auto bd_opt_hours bd_opt_full bd_opt_pause bd_dbl_content bd_dbl_mark
bd_ctx_content bd_ctx_find bd_content_title
cart_none cart_marked cart_add cart_open_btn cart_mark_all cart_unmark_all cart_mark cart_unmark cart_checking
cart_title cart_head cart_go cart_left_out cart_why_owned cart_why_free cart_why_soon cart_why_gone cart_why_in_cart
cart_why_in_bundle cart_why_limit cart_dearer cart_warn cart_adding cart_done cart_missing cart_nothing
cart_err_login cart_err_busy cart_err_network cart_err_changed cart_opt_max cart_opt_batch cart_opt_pause
cart_opt_confirm cart_opt_warn cart_opt_unmark cart_opt_open cart_open_browser cart_open_steam cart_open_none
cache_name_store_bundles cache_desc_store_bundles bd_shown
""".split())

_LINES = {
    "en": """
Packs
Every bundle and package of the Steam store with its price per game. Games you own count as "not new". A bundle gets cheaper by the games you own; your own price is shown in the cart.
Load packs
Load again
Nothing loaded yet. Steam needs about ten minutes for all packs; the first ones appear right away.
Loading packs: {done} / {total} · {n} found
Loading the packs stopped ({error}). What was found stays, the next try goes on from there.
{hits} of {n} packs · as of {when}
Name contains:
Games at least:
Price up to (€):
Per new game up to (€):
Also adult only
Games you own:
do not matter
something new inside
nothing of it owned
Bundle
Package
New to you
€ / game
€ / new game
Discount until
Cheapest per game
Many games for up to 10 €
Everything up to 1 €
3 games or more for up to 5 €
Well reviewed, up to 2 € per game
90 % off or more
Discount ends soon
Load again by itself when the list is too old
Too old after (hours):
Look through all numbers again after (days):
Pause between questions (ms):
show what is inside
mark for the cart
Show what is inside…
Find packs with this game
Inside: {name}
Click ☐ or press the space bar to mark rows for the cart. Shift + click marks everything in between.
{n} marked · about {sum}
Put into the cart…
Open cart
Mark all shown
Remove all marks
Mark for the cart
Remove mark
Asking Steam for today's prices …
Into the Steam cart
{n} entries, {sum} in total. Nothing is bought: you pay yourself on Steam's page.
Into the cart
Left out:
already in your library
costs nothing
not out yet
cannot be bought right now
already in the cart
already in a marked pack
more than {n} at once
more than the list showed
That is more than {sum}. Really put it into the cart?
Into the cart: {done} / {total} …
{n} entries are in your Steam cart ({sum}). Whether you buy them is up to you.
Steam did not take: {names}
There is nothing left to put into the cart.
Steam does not recognise you right now. Please sign in again under "Free Packages".
Steam is busy. Please try again in a few minutes.
No connection to Steam ({error}).
Steam gave an unexpected answer ({error}). Nothing was bought.
At most per click:
Sent together:
Pause between two parcels (ms):
Show the list with today's prices first
Ask once more above (€, 0 = never):
Remove the marks afterwards
Afterwards:
open the cart in the browser
open the cart in Steam
open nothing
Game packs
all bundles and packages of the Steam store with price and number of games. Refresh asks again and deletes nothing.
the first {n} are shown
""",
    "de": """
Pakete
Jedes Bundle und Paket im Steam-Store mit Preis pro Spiel. Spiele, die du hast, zählen als "nicht neu". Ein Bundle wird um deine vorhandenen Spiele billiger; deinen eigenen Preis zeigt der Warenkorb.
Pakete laden
Neu laden
Noch nichts geladen. Steam braucht für alle Pakete ungefähr zehn Minuten, die ersten erscheinen sofort.
Lade Pakete: {done} / {total} · {n} gefunden
Das Laden der Pakete ist stehen geblieben ({error}). Gefundenes bleibt, der nächste Versuch macht dort weiter.
{hits} von {n} Paketen · Stand {when}
Name enthält:
Spiele mindestens:
Preis bis (€):
Pro neuem Spiel bis (€):
Auch nur für Erwachsene
Spiele, die du hast:
sind egal
etwas Neues dabei
nichts davon im Besitz
Bundle
Paket
Neu für dich
€ / Spiel
€ / neues Spiel
Rabatt bis
Am billigsten pro Spiel
Viele Spiele für bis zu 10 €
Alles bis 1 €
Ab 3 Spielen für bis zu 5 €
Gut bewertet, bis 2 € pro Spiel
90 % Rabatt oder mehr
Rabatt endet bald
Von selbst neu laden, wenn die Liste zu alt ist
Zu alt nach (Stunden):
Alle Nummern neu durchgehen nach (Tagen):
Pause zwischen zwei Fragen (ms):
Inhalt zeigen
für den Warenkorb markieren
Inhalt zeigen…
Pakete mit diesem Spiel suchen
Inhalt: {name}
Klick auf ☐ oder die Leertaste markiert Zeilen für den Warenkorb. Umschalt + Klick markiert alles dazwischen.
{n} markiert · ungefähr {sum}
In den Warenkorb legen…
Warenkorb öffnen
Alle angezeigten markieren
Alle Markierungen entfernen
Für den Warenkorb markieren
Markierung entfernen
Frage Steam nach den heutigen Preisen …
In den Steam-Warenkorb
{n} Einträge, zusammen {sum}. Gekauft wird nichts: Bezahlen machst du selbst auf der Seite von Steam.
In den Warenkorb
Weggelassen:
schon in deiner Bibliothek
kostet nichts
noch nicht erschienen
zurzeit nicht zu kaufen
liegt schon im Warenkorb
steckt schon in einem markierten Paket
mehr als {n} auf einmal
teurer als in der Liste
Das sind mehr als {sum}. Wirklich in den Warenkorb legen?
In den Warenkorb: {done} / {total} …
{n} Einträge liegen in deinem Steam-Warenkorb ({sum}). Ob du sie kaufst, entscheidest du.
Steam hat das nicht angenommen: {names}
Es bleibt nichts übrig, was in den Warenkorb könnte.
Steam erkennt dich gerade nicht. Bitte melde dich unter "Free Packages" neu an.
Steam ist überlastet. Bitte versuche es in ein paar Minuten noch einmal.
Keine Verbindung zu Steam ({error}).
Steam hat unerwartet geantwortet ({error}). Gekauft wurde nichts.
Höchstens pro Klick:
Zusammen geschickt:
Pause zwischen zwei Portionen (ms):
Vorher die Liste mit den heutigen Preisen zeigen
Noch einmal fragen ab (€, 0 = nie):
Danach die Markierungen entfernen
Danach:
Warenkorb im Browser öffnen
Warenkorb in Steam öffnen
nichts öffnen
Spielepakete
alle Bundles und Pakete im Steam-Store mit Preis und Anzahl der Spiele. Aktualisieren fragt neu und löscht nichts.
die ersten {n} werden gezeigt
""",
    "fr": """
Packs
Tous les bundles et packs du magasin Steam avec leur prix par jeu. Les jeux que tu as comptent comme « pas nouveaux ». Un bundle coûte moins cher si tu as déjà certains jeux ; ton prix s'affiche dans le panier.
Charger les packs
Recharger
Rien n'est encore chargé. Steam met environ dix minutes pour tous les packs ; les premiers apparaissent tout de suite.
Chargement des packs : {done} / {total} · {n} trouvés
Le chargement des packs s'est arrêté ({error}). Ce qui a été trouvé reste, le prochain essai reprend là.
{hits} packs sur {n} · au {when}
Le nom contient :
Jeux au minimum :
Prix jusqu'à (€) :
Par nouveau jeu jusqu'à (€) :
Aussi réservé aux adultes
Jeux que tu as :
peu importe
quelque chose de nouveau
rien de déjà possédé
Bundle
Pack
Nouveaux pour toi
€ / jeu
€ / nouveau jeu
Promo jusqu'au
Le moins cher par jeu
Beaucoup de jeux jusqu'à 10 €
Tout jusqu'à 1 €
3 jeux ou plus jusqu'à 5 €
Bien notés, jusqu'à 2 € par jeu
90 % de remise ou plus
La promo se termine bientôt
Recharger tout seul quand la liste est trop vieille
Trop vieille après (heures) :
Reparcourir tous les numéros après (jours) :
Pause entre deux questions (ms) :
montrer le contenu
marquer pour le panier
Montrer le contenu…
Chercher les packs avec ce jeu
Contenu : {name}
Clique sur ☐ ou appuie sur Espace pour marquer des lignes pour le panier. Maj + clic marque tout l'intervalle.
{n} marqués · environ {sum}
Mettre dans le panier…
Ouvrir le panier
Marquer tout ce qui est affiché
Retirer toutes les marques
Marquer pour le panier
Retirer la marque
Demande des prix du jour à Steam …
Dans le panier Steam
{n} articles, {sum} au total. Rien n'est acheté : tu paies toi-même sur la page de Steam.
Dans le panier
Laissés de côté :
déjà dans ta bibliothèque
gratuit
pas encore sorti
impossible à acheter pour l'instant
déjà dans le panier
déjà dans un pack marqué
plus de {n} à la fois
plus cher que dans la liste
Cela fait plus de {sum}. Vraiment mettre dans le panier ?
Dans le panier : {done} / {total} …
{n} articles sont dans ton panier Steam ({sum}). C'est toi qui décides de les acheter.
Steam n'a pas accepté : {names}
Il ne reste rien à mettre dans le panier.
Steam ne te reconnaît pas pour l'instant. Reconnecte-toi sous « Free Packages ».
Steam est surchargé. Réessaie dans quelques minutes.
Pas de connexion à Steam ({error}).
Réponse inattendue de Steam ({error}). Rien n'a été acheté.
Au plus par clic :
Envoyés ensemble :
Pause entre deux envois (ms) :
Montrer d'abord la liste avec les prix du jour
Redemander au-delà de (€, 0 = jamais) :
Retirer les marques ensuite
Ensuite :
ouvrir le panier dans le navigateur
ouvrir le panier dans Steam
ne rien ouvrir
Packs de jeux
tous les bundles et packs du magasin Steam avec prix et nombre de jeux. Actualiser redemande et ne supprime rien.
les {n} premiers sont affichés
""",
    "es": """
Packs
Todos los bundles y paquetes de la tienda de Steam con su precio por juego. Los juegos que ya tienes cuentan como "no nuevos". Un bundle se abarata por los juegos que tienes; tu precio se ve en el carrito.
Cargar packs
Cargar de nuevo
Aún no hay nada cargado. Steam necesita unos diez minutos para todos los packs; los primeros aparecen enseguida.
Cargando packs: {done} / {total} · {n} encontrados
La carga de los packs se detuvo ({error}). Lo encontrado se queda; el próximo intento sigue desde ahí.
{hits} de {n} packs · a fecha de {when}
El nombre contiene:
Juegos como mínimo:
Precio hasta (€):
Por juego nuevo hasta (€):
También solo para adultos
Juegos que tienes:
da igual
hay algo nuevo
no tengo ninguno
Bundle
Paquete
Nuevos para ti
€ / juego
€ / juego nuevo
Descuento hasta
Lo más barato por juego
Muchos juegos por hasta 10 €
Todo hasta 1 €
3 juegos o más por hasta 5 €
Bien valorados, hasta 2 € por juego
90 % de descuento o más
El descuento acaba pronto
Cargar de nuevo por sí solo cuando la lista sea antigua
Antigua tras (horas):
Recorrer todos los números de nuevo tras (días):
Pausa entre dos preguntas (ms):
mostrar el contenido
marcar para el carrito
Mostrar el contenido…
Buscar packs con este juego
Contenido: {name}
Haz clic en ☐ o pulsa la barra espaciadora para marcar filas para el carrito. Mayús + clic marca todo lo que hay en medio.
{n} marcados · unos {sum}
Poner en el carrito…
Abrir el carrito
Marcar todo lo mostrado
Quitar todas las marcas
Marcar para el carrito
Quitar la marca
Preguntando a Steam los precios de hoy …
Al carrito de Steam
{n} artículos, {sum} en total. No se compra nada: pagas tú en la página de Steam.
Al carrito
Fuera de la lista:
ya está en tu biblioteca
no cuesta nada
aún no ha salido
ahora no se puede comprar
ya está en el carrito
ya está en un pack marcado
más de {n} a la vez
más caro que en la lista
Son más de {sum}. ¿Ponerlo de verdad en el carrito?
Al carrito: {done} / {total} …
{n} artículos están en tu carrito de Steam ({sum}). Comprarlos o no lo decides tú.
Steam no aceptó: {names}
No queda nada que poner en el carrito.
Steam no te reconoce ahora mismo. Vuelve a iniciar sesión en "Free Packages".
Steam está saturado. Inténtalo de nuevo en unos minutos.
Sin conexión con Steam ({error}).
Steam respondió algo inesperado ({error}). No se ha comprado nada.
Como máximo por clic:
Enviados juntos:
Pausa entre dos envíos (ms):
Mostrar antes la lista con los precios de hoy
Preguntar otra vez a partir de (€, 0 = nunca):
Quitar las marcas después
Después:
abrir el carrito en el navegador
abrir el carrito en Steam
no abrir nada
Packs de juegos
todos los bundles y paquetes de la tienda de Steam con precio y número de juegos. Actualizar pregunta de nuevo y no borra nada.
se muestran los primeros {n}
""",
    "it": """
Pacchetti
Tutti i bundle e i pacchetti del negozio di Steam con il prezzo per gioco. I giochi che hai contano come "non nuovi". Un bundle costa meno se hai già alcuni giochi; il tuo prezzo si vede nel carrello.
Carica i pacchetti
Ricarica
Ancora niente di caricato. Steam impiega circa dieci minuti per tutti i pacchetti; i primi compaiono subito.
Carico i pacchetti: {done} / {total} · {n} trovati
Il caricamento dei pacchetti si è fermato ({error}). Quanto trovato resta, il prossimo tentativo riprende da lì.
{hits} pacchetti su {n} · aggiornati al {when}
Il nome contiene:
Giochi almeno:
Prezzo fino a (€):
Per gioco nuovo fino a (€):
Anche solo per adulti
Giochi che hai:
non importa
c'è qualcosa di nuovo
non ne ho nessuno
Bundle
Pacchetto
Nuovi per te
€ / gioco
€ / gioco nuovo
Sconto fino al
I più economici per gioco
Tanti giochi fino a 10 €
Tutto fino a 1 €
3 o più giochi fino a 5 €
Ben recensiti, fino a 2 € per gioco
Sconto del 90 % o più
Lo sconto finisce presto
Ricarica da solo quando l'elenco è troppo vecchio
Troppo vecchio dopo (ore):
Ripassa tutti i numeri dopo (giorni):
Pausa tra due domande (ms):
mostra il contenuto
segna per il carrello
Mostra il contenuto…
Cerca i pacchetti con questo gioco
Contenuto: {name}
Clic su ☐ o barra spaziatrice per segnare le righe per il carrello. Maiusc + clic segna tutto ciò che sta in mezzo.
{n} segnati · circa {sum}
Metti nel carrello…
Apri il carrello
Segna tutti quelli mostrati
Togli tutti i segni
Segna per il carrello
Togli il segno
Chiedo a Steam i prezzi di oggi …
Nel carrello di Steam
{n} voci, {sum} in totale. Non si compra nulla: paghi tu sulla pagina di Steam.
Nel carrello
Lasciati fuori:
già nella tua libreria
non costa nulla
non ancora uscito
al momento non acquistabile
già nel carrello
già in un pacchetto segnato
più di {n} alla volta
più caro che nell'elenco
Sono più di {sum}. Metterli davvero nel carrello?
Nel carrello: {done} / {total} …
{n} voci sono nel tuo carrello di Steam ({sum}). Se comprarle lo decidi tu.
Steam non ha accettato: {names}
Non resta nulla da mettere nel carrello.
Steam al momento non ti riconosce. Accedi di nuovo in "Free Packages".
Steam è sovraccarico. Riprova tra qualche minuto.
Nessuna connessione a Steam ({error}).
Risposta inattesa di Steam ({error}). Non è stato comprato nulla.
Al massimo per clic:
Inviati insieme:
Pausa tra due invii (ms):
Mostra prima l'elenco con i prezzi di oggi
Chiedi ancora oltre (€, 0 = mai):
Poi togli i segni
Dopo:
apri il carrello nel browser
apri il carrello in Steam
non aprire nulla
Pacchetti di giochi
tutti i bundle e i pacchetti del negozio di Steam con prezzo e numero di giochi. Aggiorna chiede di nuovo e non elimina nulla.
sono mostrati i primi {n}
""",
    "pt-BR": """
Pacotes
Todos os bundles e pacotes da loja Steam com o preço por jogo. Os jogos que você já tem contam como "não novos". Um bundle fica mais barato pelos jogos que você tem; o seu preço aparece no carrinho.
Carregar pacotes
Carregar de novo
Nada carregado ainda. A Steam leva uns dez minutos para todos os pacotes; os primeiros aparecem na hora.
Carregando pacotes: {done} / {total} · {n} encontrados
O carregamento dos pacotes parou ({error}). O que foi achado fica; a próxima tentativa continua dali.
{hits} de {n} pacotes · em {when}
O nome contém:
Jogos no mínimo:
Preço até (€):
Por jogo novo até (€):
Também só para adultos
Jogos que você tem:
tanto faz
tem algo novo
não tenho nenhum
Bundle
Pacote
Novos para você
€ / jogo
€ / jogo novo
Desconto até
Mais baratos por jogo
Muitos jogos por até 10 €
Tudo até 1 €
3 jogos ou mais por até 5 €
Bem avaliados, até 2 € por jogo
90 % de desconto ou mais
O desconto acaba logo
Carregar de novo sozinho quando a lista estiver velha
Velha depois de (horas):
Percorrer todos os números de novo após (dias):
Pausa entre duas perguntas (ms):
mostrar o conteúdo
marcar para o carrinho
Mostrar o conteúdo…
Procurar pacotes com este jogo
Conteúdo: {name}
Clique em ☐ ou aperte a barra de espaço para marcar linhas para o carrinho. Shift + clique marca tudo no meio.
{n} marcados · cerca de {sum}
Pôr no carrinho…
Abrir o carrinho
Marcar todos os exibidos
Tirar todas as marcas
Marcar para o carrinho
Tirar a marca
Perguntando à Steam os preços de hoje …
No carrinho da Steam
{n} itens, {sum} no total. Nada é comprado: você mesmo paga na página da Steam.
No carrinho
Deixados de fora:
já está na sua biblioteca
não custa nada
ainda não saiu
não dá para comprar agora
já está no carrinho
já está em um pacote marcado
mais de {n} de uma vez
mais caro que na lista
Isso passa de {sum}. Pôr mesmo no carrinho?
No carrinho: {done} / {total} …
{n} itens estão no seu carrinho da Steam ({sum}). Comprar ou não é decisão sua.
A Steam não aceitou: {names}
Não sobrou nada para pôr no carrinho.
A Steam não reconhece você agora. Entre de novo em "Free Packages".
A Steam está sobrecarregada. Tente de novo em alguns minutos.
Sem conexão com a Steam ({error}).
A Steam respondeu algo inesperado ({error}). Nada foi comprado.
No máximo por clique:
Enviados juntos:
Pausa entre dois envios (ms):
Mostrar antes a lista com os preços de hoje
Perguntar de novo acima de (€, 0 = nunca):
Tirar as marcas depois
Depois:
abrir o carrinho no navegador
abrir o carrinho na Steam
não abrir nada
Pacotes de jogos
todos os bundles e pacotes da loja Steam com preço e número de jogos. Atualizar pergunta de novo e não apaga nada.
os primeiros {n} são mostrados
""",
    "nl": """
Pakketten
Elke bundel en elk pakket in de Steam-winkel met de prijs per spel. Spellen die je hebt tellen als "niet nieuw". Een bundel wordt goedkoper door spellen die je al hebt; je eigen prijs zie je in de winkelwagen.
Pakketten laden
Opnieuw laden
Nog niets geladen. Steam heeft ongeveer tien minuten nodig voor alle pakketten; de eerste verschijnen meteen.
Pakketten laden: {done} / {total} · {n} gevonden
Het laden van de pakketten is gestopt ({error}). Wat gevonden is blijft, de volgende poging gaat daar verder.
{hits} van {n} pakketten · stand {when}
Naam bevat:
Spellen minstens:
Prijs tot (€):
Per nieuw spel tot (€):
Ook alleen voor volwassenen
Spellen die je hebt:
maken niet uit
er zit iets nieuws in
niets ervan in bezit
Bundel
Pakket
Nieuw voor jou
€ / spel
€ / nieuw spel
Korting tot
Goedkoopst per spel
Veel spellen voor hooguit 10 €
Alles tot 1 €
3 spellen of meer voor hooguit 5 €
Goed beoordeeld, tot 2 € per spel
90 % korting of meer
Korting eindigt binnenkort
Vanzelf opnieuw laden als de lijst te oud is
Te oud na (uren):
Alle nummers opnieuw doorlopen na (dagen):
Pauze tussen twee vragen (ms):
inhoud tonen
markeren voor de winkelwagen
Inhoud tonen…
Pakketten met dit spel zoeken
Inhoud: {name}
Klik op ☐ of druk op de spatiebalk om rijen voor de winkelwagen te markeren. Shift + klik markeert alles ertussen.
{n} gemarkeerd · ongeveer {sum}
In de winkelwagen leggen…
Winkelwagen openen
Alle getoonde markeren
Alle markeringen verwijderen
Markeren voor de winkelwagen
Markering verwijderen
Steam naar de prijzen van vandaag vragen …
In de Steam-winkelwagen
{n} artikelen, samen {sum}. Er wordt niets gekocht: betalen doe je zelf op de pagina van Steam.
In de winkelwagen
Weggelaten:
al in je bibliotheek
kost niets
nog niet uit
nu niet te koop
ligt al in de winkelwagen
zit al in een gemarkeerd pakket
meer dan {n} tegelijk
duurder dan in de lijst
Dat is meer dan {sum}. Echt in de winkelwagen leggen?
In de winkelwagen: {done} / {total} …
{n} artikelen liggen in je Steam-winkelwagen ({sum}). Of je ze koopt, beslis jij.
Steam nam dit niet aan: {names}
Er blijft niets over voor de winkelwagen.
Steam herkent je nu niet. Meld je opnieuw aan onder "Free Packages".
Steam is overbelast. Probeer het over een paar minuten nog eens.
Geen verbinding met Steam ({error}).
Steam gaf een onverwacht antwoord ({error}). Er is niets gekocht.
Hoogstens per klik:
Samen verstuurd:
Pauze tussen twee porties (ms):
Eerst de lijst met de prijzen van vandaag tonen
Nog eens vragen boven (€, 0 = nooit):
Daarna de markeringen verwijderen
Daarna:
winkelwagen in de browser openen
winkelwagen in Steam openen
niets openen
Spelpakketten
alle bundels en pakketten in de Steam-winkel met prijs en aantal spellen. Vernieuwen vraagt opnieuw en verwijdert niets.
de eerste {n} worden getoond
""",
    "pl": """
Pakiety
Każdy zestaw i pakiet w sklepie Steam z ceną za grę. Gry, które masz, liczą się jako „nienowe". Zestaw tanieje o gry, które już masz; twoją cenę pokaże koszyk.
Wczytaj pakiety
Wczytaj ponownie
Nic jeszcze nie wczytano. Steam potrzebuje około dziesięciu minut na wszystkie pakiety; pierwsze pojawią się od razu.
Wczytuję pakiety: {done} / {total} · znaleziono {n}
Wczytywanie pakietów stanęło ({error}). Znalezione zostają, następna próba ruszy od tego miejsca.
{hits} z {n} pakietów · stan na {when}
Nazwa zawiera:
Gier co najmniej:
Cena do (€):
Za nową grę do (€):
Także tylko dla dorosłych
Gry, które masz:
bez znaczenia
jest coś nowego
nie mam żadnej
Zestaw
Pakiet
Nowe dla ciebie
€ / gra
€ / nowa gra
Zniżka do
Najtaniej za grę
Dużo gier za maks. 10 €
Wszystko do 1 €
Co najmniej 3 gry za maks. 5 €
Dobrze oceniane, do 2 € za grę
Zniżka 90 % lub więcej
Zniżka wkrótce się kończy
Wczytuj ponownie samo, gdy lista jest za stara
Za stara po (godzinach):
Przejdź wszystkie numery od nowa po (dniach):
Przerwa między pytaniami (ms):
pokaż zawartość
zaznacz do koszyka
Pokaż zawartość…
Szukaj pakietów z tą grą
Zawartość: {name}
Kliknij ☐ lub naciśnij spację, aby zaznaczyć wiersze do koszyka. Shift + klik zaznacza wszystko pomiędzy.
Zaznaczono {n} · około {sum}
Włóż do koszyka…
Otwórz koszyk
Zaznacz wszystkie widoczne
Usuń wszystkie zaznaczenia
Zaznacz do koszyka
Usuń zaznaczenie
Pytam Steam o dzisiejsze ceny …
Do koszyka Steam
Pozycji: {n}, razem {sum}. Nic nie jest kupowane: płacisz samodzielnie na stronie Steam.
Do koszyka
Pominięte:
już w twojej bibliotece
nic nie kosztuje
jeszcze nie wyszła
teraz nie można kupić
już jest w koszyku
już jest w zaznaczonym pakiecie
więcej niż {n} naraz
drożej niż na liście
To więcej niż {sum}. Na pewno włożyć do koszyka?
Do koszyka: {done} / {total} …
W twoim koszyku Steam leży pozycji: {n} ({sum}). Czy je kupisz, decydujesz ty.
Steam nie przyjął: {names}
Nie zostało nic, co można włożyć do koszyka.
Steam cię teraz nie rozpoznaje. Zaloguj się ponownie w „Free Packages".
Steam jest przeciążony. Spróbuj ponownie za kilka minut.
Brak połączenia ze Steam ({error}).
Steam odpowiedział nieoczekiwanie ({error}). Nic nie kupiono.
Najwięcej na jedno kliknięcie:
Wysyłane razem:
Przerwa między porcjami (ms):
Najpierw pokaż listę z dzisiejszymi cenami
Zapytaj jeszcze raz powyżej (€, 0 = nigdy):
Potem usuń zaznaczenia
Potem:
otwórz koszyk w przeglądarce
otwórz koszyk w Steam
nic nie otwieraj
Pakiety gier
wszystkie zestawy i pakiety w sklepie Steam z ceną i liczbą gier. Odświeżenie pyta ponownie i niczego nie usuwa.
pokazano pierwsze {n}
""",
    "ru": """
Наборы
Все комплекты и наборы магазина Steam с ценой за одну игру. Игры, которые у тебя есть, считаются «не новыми». Комплект дешевеет на уже купленные игры; твою цену покажет корзина.
Загрузить наборы
Загрузить заново
Пока ничего не загружено. На все наборы Steam нужно около десяти минут, первые появятся сразу.
Загрузка наборов: {done} / {total} · найдено {n}
Загрузка наборов остановилась ({error}). Найденное остаётся, следующая попытка продолжит с этого места.
Наборов: {hits} из {n} · на {when}
Название содержит:
Игр не меньше:
Цена до (€):
За новую игру до (€):
Также только для взрослых
Игры, которые есть:
не важно
есть что-то новое
нет ни одной
Комплект
Набор
Новых для тебя
€ / игра
€ / новая игра
Скидка до
Дешевле всего за игру
Много игр не дороже 10 €
Всё до 1 €
От 3 игр не дороже 5 €
Хорошие отзывы, до 2 € за игру
Скидка от 90 %
Скидка скоро закончится
Загружать заново самостоятельно, когда список устарел
Устарел через (часов):
Снова пройти все номера через (дней):
Пауза между вопросами (мс):
показать содержимое
отметить для корзины
Показать содержимое…
Найти наборы с этой игрой
Внутри: {name}
Щёлкни ☐ или нажми пробел, чтобы отметить строки для корзины. Shift + щелчок отмечает всё между ними.
Отмечено: {n} · около {sum}
Положить в корзину…
Открыть корзину
Отметить все показанные
Снять все отметки
Отметить для корзины
Снять отметку
Спрашиваю у Steam сегодняшние цены …
В корзину Steam
Позиций: {n}, всего {sum}. Ничего не покупается: оплата происходит только на странице Steam, твоими руками.
В корзину
Пропущено:
уже в твоей библиотеке
ничего не стоит
ещё не вышла
сейчас нельзя купить
уже в корзине
уже есть в отмеченном наборе
больше {n} за раз
дороже, чем в списке
Это больше {sum}. Точно положить в корзину?
В корзину: {done} / {total} …
В твоей корзине Steam позиций: {n} ({sum}). Покупать или нет, решаешь ты.
Steam не принял: {names}
Не осталось ничего, что можно положить в корзину.
Steam сейчас тебя не узнаёт. Войди заново в разделе «Free Packages».
Steam перегружен. Попробуй ещё раз через несколько минут.
Нет связи со Steam ({error}).
Неожиданный ответ Steam ({error}). Ничего не куплено.
Не больше за один щелчок:
Отправлять вместе:
Пауза между порциями (мс):
Сначала показать список с сегодняшними ценами
Переспросить, если больше (€, 0 = никогда):
Потом снять отметки
Потом:
открыть корзину в браузере
открыть корзину в Steam
ничего не открывать
Наборы игр
все комплекты и наборы магазина Steam с ценой и числом игр. Обновление спрашивает заново и ничего не удаляет.
показаны первые {n}
""",
    "uk": """
Набори
Усі комплекти й набори крамниці Steam із ціною за гру. Ігри, які ти маєш, вважаються «не новими». Комплект дешевшає на вже куплені ігри; твою ціну покаже кошик.
Завантажити набори
Завантажити знову
Ще нічого не завантажено. На всі набори Steam потребує близько десяти хвилин, перші з'являться одразу.
Завантаження наборів: {done} / {total} · знайдено {n}
Завантаження наборів зупинилося ({error}). Знайдене лишається, наступна спроба продовжить звідти.
Наборів: {hits} з {n} · станом на {when}
Назва містить:
Ігор щонайменше:
Ціна до (€):
За нову гру до (€):
Також лише для дорослих
Ігри, які ти маєш:
не важливо
є щось нове
немає жодної
Комплект
Набір
Нових для тебе
€ / гра
€ / нова гра
Знижка до
Найдешевше за гру
Багато ігор не дорожче 10 €
Усе до 1 €
Від 3 ігор не дорожче 5 €
Гарні відгуки, до 2 € за гру
Знижка від 90 %
Знижка скоро закінчиться
Завантажувати знову самостійно, коли список застарів
Застарів через (годин):
Знову пройти всі номери через (днів):
Пауза між запитами (мс):
показати вміст
позначити для кошика
Показати вміст…
Знайти набори з цією грою
Усередині: {name}
Клацни ☐ або натисни пробіл, щоб позначити рядки для кошика. Shift + клацання позначає все між ними.
Позначено: {n} · близько {sum}
Покласти в кошик…
Відкрити кошик
Позначити всі показані
Зняти всі позначки
Позначити для кошика
Зняти позначку
Питаю у Steam сьогоднішні ціни …
У кошик Steam
Позицій: {n}, разом {sum}. Нічого не купується: платиш ти самостійно на сторінці Steam.
У кошик
Пропущено:
уже у твоїй бібліотеці
нічого не коштує
ще не вийшла
зараз не можна купити
уже в кошику
уже є в позначеному наборі
більше ніж {n} за раз
дорожче, ніж у списку
Це більше ніж {sum}. Справді покласти в кошик?
У кошик: {done} / {total} …
У твоєму кошику Steam позицій: {n} ({sum}). Купувати чи ні, вирішуєш ти.
Steam не прийняв: {names}
Не лишилося нічого, що можна покласти в кошик.
Steam зараз тебе не впізнає. Увійди знову в розділі «Free Packages».
Steam перевантажений. Спробуй ще раз за кілька хвилин.
Немає зв'язку зі Steam ({error}).
Неочікувана відповідь Steam ({error}). Нічого не куплено.
Не більше за одне клацання:
Надсилати разом:
Пауза між порціями (мс):
Спершу показати список із сьогоднішніми цінами
Перепитати, якщо більше (€, 0 = ніколи):
Потім зняти позначки
Потім:
відкрити кошик у браузері
відкрити кошик у Steam
нічого не відкривати
Набори ігор
усі комплекти й набори крамниці Steam із ціною та кількістю ігор. Оновлення питає знову й нічого не видаляє.
показано перші {n}
""",
    "tr": """
Paketler
Steam mağazasındaki tüm demetler ve paketler, oyun başına fiyatıyla. Sahip olduğun oyunlar "yeni değil" sayılır. Demetler, sahip olduğun oyunlar kadar ucuzlar; sana özel fiyatı sepet gösterir.
Paketleri yükle
Yeniden yükle
Henüz bir şey yüklenmedi. Steam tüm paketler için yaklaşık on dakika ister; ilkleri hemen görünür.
Paketler yükleniyor: {done} / {total} · {n} bulundu
Paketlerin yüklenmesi durdu ({error}). Bulunanlar kalır, sonraki deneme oradan devam eder.
{n} paketten {hits} · {when} itibarıyla
Ad şunu içerir:
En az oyun:
Fiyat en fazla (€):
Yeni oyun başına en fazla (€):
Yalnızca yetişkinlere özel olanlar da
Sahip olduğun oyunlar:
fark etmez
içinde yeni bir şey var
hiçbirine sahip değilim
Demet
Paket
Senin için yeni
€ / oyun
€ / yeni oyun
İndirim bitişi
Oyun başına en ucuz
En fazla 10 € ile çok oyun
1 € altındaki her şey
En fazla 5 € ile 3 veya daha çok oyun
İyi puanlı, oyun başına en fazla 2 €
%90 veya daha fazla indirim
İndirim yakında bitiyor
Liste eskiyince kendiliğinden yeniden yükle
Şu kadar saat sonra eski:
Tüm numaraları şu kadar gün sonra yeniden tara:
İki soru arasındaki ara (ms):
içindekileri göster
sepet için işaretle
İçindekileri göster…
Bu oyunun olduğu paketleri bul
İçindekiler: {name}
Satırları sepet için işaretlemek üzere ☐ üzerine tıkla ya da boşluk tuşuna bas. Shift + tıklama aradaki her şeyi işaretler.
{n} işaretli · yaklaşık {sum}
Sepete koy…
Sepeti aç
Gösterilenlerin hepsini işaretle
Tüm işaretleri kaldır
Sepet için işaretle
İşareti kaldır
Steam'e bugünkü fiyatlar soruluyor …
Steam sepetine
{n} ürün, toplam {sum}. Hiçbir şey satın alınmaz: ödemeyi Steam sayfasında kendin yaparsın.
Sepete
Dışarıda bırakılanlar:
zaten kütüphanende
ücretsiz
henüz çıkmadı
şu an satın alınamıyor
zaten sepette
zaten işaretli bir pakette
tek seferde {n} üstü
listedekinden pahalı
Bu {sum} üzerinde. Gerçekten sepete konsun mu?
Sepete: {done} / {total} …
{n} ürün Steam sepetinde ({sum}). Satın alıp almamak sana kalmış.
Steam bunları kabul etmedi: {names}
Sepete konacak bir şey kalmadı.
Steam şu an seni tanımıyor. Lütfen "Free Packages" altında yeniden giriş yap.
Steam meşgul. Lütfen birkaç dakika sonra yeniden dene.
Steam'e bağlantı yok ({error}).
Steam beklenmedik bir yanıt verdi ({error}). Hiçbir şey satın alınmadı.
Tıklama başına en fazla:
Birlikte gönderilen:
İki gönderim arasındaki ara (ms):
Önce bugünkü fiyatlarla listeyi göster
Şu tutarın üstünde bir kez daha sor (€, 0 = hiç):
Sonra işaretleri kaldır
Sonrasında:
sepeti tarayıcıda aç
sepeti Steam'de aç
hiçbir şey açma
Oyun paketleri
Steam mağazasındaki tüm demetler ve paketler, fiyat ve oyun sayısıyla. Yenileme yeniden sorar ve hiçbir şeyi silmez.
ilk {n} gösteriliyor
""",
    "ja": """
パック
Steam ストアのすべてのバンドルとパッケージを、ゲーム 1 本あたりの価格付きで表示します。持っているゲームは「新しくない」と数えます。バンドルは持っている分だけ安くなり、自分の価格はカートで確認できます。
パックを読み込む
もう一度読み込む
まだ何も読み込んでいません。全パックで約 10 分かかりますが、最初の結果はすぐに表示されます。
パックを読み込み中：{done} / {total}・{n} 件
パックの読み込みが止まりました（{error}）。見つかった分は残り、次回はそこから続けます。
{n} 件中 {hits} 件・{when} 時点
名前に含む：
ゲーム数の下限：
価格の上限（€）：
新しいゲーム 1 本の上限（€）：
成人向けも表示
持っているゲーム：
気にしない
新しいものが入っている
ひとつも持っていない
バンドル
パッケージ
新しい本数
€ / 本
€ / 新しい 1 本
割引終了
1 本あたり最安
10 € 以下で多くのゲーム
1 € 以下のすべて
5 € 以下で 3 本以上
高評価、1 本 2 € 以下
90 % 以上の割引
割引がもうすぐ終了
リストが古くなったら自動で読み込み直す
古いとみなすまで（時間）：
全番号を調べ直す間隔（日）：
問い合わせの間隔（ms）：
中身を表示
カート用にマーク
中身を表示…
このゲームを含むパックを探す
中身：{name}
☐ をクリックするかスペースキーを押すと、カート用にマークします。Shift + クリックで間の行もまとめてマークします。
{n} 件マーク済み・約 {sum}
カートに入れる…
カートを開く
表示中をすべてマーク
マークをすべて外す
カート用にマーク
マークを外す
Steam に今日の価格を問い合わせ中 …
Steam のカートへ
{n} 件、合計 {sum}。購入はしません。支払いは Steam のページで自分で行います。
カートに入れる
除いたもの：
すでにライブラリにある
無料
まだ発売されていない
いまは購入できない
すでにカートにある
マークしたパックに含まれる
一度に {n} 件を超える
リストより高い
{sum} を超えています。本当にカートに入れますか？
カートへ：{done} / {total} …
{n} 件が Steam のカートに入りました（{sum}）。買うかどうかは自分で決めてください。
Steam が受け付けませんでした：{names}
カートに入れるものが残っていません。
Steam がログインを認識していません。「Free Packages」でもう一度ログインしてください。
Steam が混み合っています。数分後にもう一度お試しください。
Steam に接続できません（{error}）。
Steam から予期しない応答がありました（{error}）。何も購入していません。
1 クリックの上限：
まとめて送る件数：
送信の間隔（ms）：
先に今日の価格のリストを表示する
この金額を超えたらもう一度確認（€、0 = しない）：
そのあとマークを外す
そのあと：
ブラウザーでカートを開く
Steam でカートを開く
何も開かない
ゲームパック
Steam ストアの全バンドルとパッケージの価格とゲーム数。更新は問い合わせ直すだけで、何も削除しません。
最初の{n}件を表示
""",
    "zh-CN": """
组合包
Steam 商店里的所有捆绑包和礼包，并显示每款游戏的平均价格。你已拥有的游戏算作“非新增”。捆绑包会扣除你已拥有的游戏，你的实际价格以购物车为准。
加载组合包
重新加载
尚未加载。Steam 大约需要十分钟才能给出全部组合包，最先找到的会立即显示。
正在加载组合包：{done} / {total} · 已找到 {n} 个
组合包加载中断（{error}）。已找到的会保留，下次从中断处继续。
{n} 个组合包中的 {hits} 个 · 截至 {when}
名称包含：
游戏数量至少：
价格上限（€）：
每款新游戏上限（€）：
也显示仅限成人
你拥有的游戏：
无所谓
包含新游戏
一款都没有
捆绑包
礼包
对你是新的
€ / 款
€ / 新游戏
折扣截止
平均每款最便宜
10 € 以内的大量游戏
1 € 以内的全部
5 € 以内至少 3 款游戏
好评，每款不超过 2 €
折扣 90 % 以上
折扣即将结束
列表过旧时自动重新加载
多少小时后算过旧：
多少天后重新遍历全部编号：
两次询问的间隔（毫秒）：
显示内容
标记到购物车
显示内容…
查找包含此游戏的组合包
内容：{name}
点击 ☐ 或按空格键即可标记要放入购物车的行。Shift + 点击会标记中间的所有行。
已标记 {n} 个 · 约 {sum}
放入购物车…
打开购物车
标记所有显示的行
清除所有标记
标记到购物车
取消标记
正在向 Steam 询问今天的价格 …
放入 Steam 购物车
共 {n} 项，合计 {sum}。不会购买任何东西：付款由你自己在 Steam 页面完成。
放入购物车
已略过：
已在你的库中
免费
尚未发售
目前无法购买
已在购物车中
已包含在标记的组合包里
一次超过 {n} 项
比列表中更贵
这超过了 {sum}。确定要放入购物车吗？
放入购物车：{done} / {total} …
{n} 项已在你的 Steam 购物车中（{sum}）。买不买由你决定。
Steam 未接受：{names}
没有可以放入购物车的东西了。
Steam 目前无法识别你。请在“Free Packages”中重新登录。
Steam 正忙。请几分钟后再试。
无法连接 Steam（{error}）。
Steam 给出了意外的回答（{error}）。没有购买任何东西。
每次点击最多：
一起发送：
两批之间的间隔（毫秒）：
先显示今天价格的列表
超过此金额再次询问（€，0 = 从不）：
之后清除标记
之后：
在浏览器中打开购物车
在 Steam 中打开购物车
什么都不打开
游戏组合包
Steam 商店的所有捆绑包和礼包，含价格和游戏数量。刷新会重新询问，不会删除任何内容。
显示前 {n} 个
""",
    "zh-TW": """
組合包
Steam 商店裡的所有同捆包與套件，並顯示每款遊戲的平均價格。你已擁有的遊戲算作「非新增」。同捆包會扣除你已擁有的遊戲，你的實際價格以購物車為準。
載入組合包
重新載入
尚未載入。Steam 大約需要十分鐘才能給出全部組合包，最先找到的會立即顯示。
正在載入組合包：{done} / {total} · 已找到 {n} 個
組合包載入中斷（{error}）。已找到的會保留，下次從中斷處繼續。
{n} 個組合包中的 {hits} 個 · 截至 {when}
名稱包含：
遊戲數量至少：
價格上限（€）：
每款新遊戲上限（€）：
也顯示僅限成人
你擁有的遊戲：
無所謂
包含新遊戲
一款都沒有
同捆包
套件
對你是新的
€ / 款
€ / 新遊戲
折扣截止
平均每款最便宜
10 € 以內的大量遊戲
1 € 以內的全部
5 € 以內至少 3 款遊戲
好評，每款不超過 2 €
折扣 90 % 以上
折扣即將結束
清單過舊時自動重新載入
多少小時後算過舊：
多少天後重新走遍全部編號：
兩次詢問的間隔（毫秒）：
顯示內容
標記到購物車
顯示內容…
尋找包含此遊戲的組合包
內容：{name}
點擊 ☐ 或按空白鍵即可標記要放入購物車的列。Shift + 點擊會標記中間的所有列。
已標記 {n} 個 · 約 {sum}
放入購物車…
開啟購物車
標記所有顯示的列
清除所有標記
標記到購物車
取消標記
正在向 Steam 詢問今天的價格 …
放入 Steam 購物車
共 {n} 項，合計 {sum}。不會購買任何東西：付款由你自己在 Steam 頁面完成。
放入購物車
已略過：
已在你的收藏庫中
免費
尚未推出
目前無法購買
已在購物車中
已包含在標記的組合包裡
一次超過 {n} 項
比清單中更貴
這超過了 {sum}。確定要放入購物車嗎？
放入購物車：{done} / {total} …
{n} 項已在你的 Steam 購物車中（{sum}）。買不買由你決定。
Steam 未接受：{names}
沒有可以放入購物車的東西了。
Steam 目前無法識別你。請在「Free Packages」中重新登入。
Steam 正忙。請幾分鐘後再試。
無法連線到 Steam（{error}）。
Steam 給出了意外的回答（{error}）。沒有購買任何東西。
每次點擊最多：
一起傳送：
兩批之間的間隔（毫秒）：
先顯示今天價格的清單
超過此金額再次詢問（€，0 = 從不）：
之後清除標記
之後：
在瀏覽器中開啟購物車
在 Steam 中開啟購物車
什麼都不開啟
遊戲組合包
Steam 商店的所有同捆包與套件，含價格與遊戲數量。重新整理會重新詢問，不會刪除任何內容。
顯示前 {n} 個
""",
    "ko": """
묶음
Steam 상점의 모든 번들과 패키지를 게임당 가격과 함께 보여 줍니다. 이미 가진 게임은 "새 게임 아님"으로 셉니다. 번들은 가진 게임만큼 싸지며, 내 가격은 장바구니에 표시됩니다.
묶음 불러오기
다시 불러오기
아직 불러온 것이 없습니다. 전체 묶음에는 약 10분이 걸리지만 첫 결과는 바로 나타납니다.
묶음 불러오는 중: {done} / {total} · {n}개 찾음
묶음 불러오기가 멈췄습니다({error}). 찾은 것은 남고, 다음에는 거기서 이어집니다.
묶음 {n}개 중 {hits}개 · {when} 기준
이름에 포함:
최소 게임 수:
최고 가격(€):
새 게임당 최고(€):
성인 전용도 표시
가진 게임:
상관없음
새 게임이 있음
하나도 없음
번들
패키지
새 게임
€ / 게임
€ / 새 게임
할인 종료
게임당 가장 싼 순
10 € 이하로 많은 게임
1 € 이하 전부
5 € 이하로 게임 3개 이상
평가 좋음, 게임당 2 € 이하
90 % 이상 할인
할인이 곧 끝남
목록이 오래되면 자동으로 다시 불러오기
오래됨 기준(시간):
모든 번호를 다시 훑는 간격(일):
질문 사이 간격(ms):
내용 보기
장바구니용으로 표시
내용 보기…
이 게임이 든 묶음 찾기
내용: {name}
☐를 클릭하거나 스페이스바를 누르면 장바구니에 담을 행을 표시합니다. Shift + 클릭은 사이의 모든 행을 표시합니다.
{n}개 표시됨 · 약 {sum}
장바구니에 담기…
장바구니 열기
보이는 항목 모두 표시
모든 표시 지우기
장바구니용으로 표시
표시 지우기
Steam에 오늘 가격을 묻는 중 …
Steam 장바구니로
{n}개 항목, 합계 {sum}. 아무것도 구매하지 않습니다. 결제는 Steam 페이지에서 직접 합니다.
장바구니에 담기
제외됨:
이미 라이브러리에 있음
무료
아직 출시 전
지금은 살 수 없음
이미 장바구니에 있음
표시한 묶음에 이미 들어 있음
한 번에 {n}개 초과
목록보다 비쌈
{sum}을(를) 넘습니다. 정말 장바구니에 담을까요?
장바구니에: {done} / {total} …
{n}개 항목이 Steam 장바구니에 있습니다({sum}). 살지 말지는 직접 정하세요.
Steam이 받지 않음: {names}
장바구니에 담을 것이 남지 않았습니다.
Steam이 지금 로그인을 알아보지 못합니다. "Free Packages"에서 다시 로그인하세요.
Steam이 붐빕니다. 몇 분 뒤에 다시 시도하세요.
Steam에 연결할 수 없습니다({error}).
Steam이 예상 밖의 답을 보냈습니다({error}). 아무것도 구매하지 않았습니다.
클릭당 최대:
함께 보내는 수:
전송 사이 간격(ms):
먼저 오늘 가격의 목록 보기
이 금액을 넘으면 한 번 더 묻기(€, 0 = 안 함):
그 뒤 표시 지우기
그 뒤:
브라우저에서 장바구니 열기
Steam에서 장바구니 열기
아무것도 열지 않기
게임 묶음
Steam 상점의 모든 번들과 패키지의 가격과 게임 수. 새로고침은 다시 묻기만 하고 아무것도 지우지 않습니다.
처음 {n}개 표시
""",
    "ar": """
الحزم
كل حزم وباقات متجر Steam مع السعر لكل لعبة. الألعاب التي تملكها تُحسب «غير جديدة». تصبح الحزمة أرخص بقدر الألعاب التي تملكها، ويظهر سعرك الخاص في سلة التسوق.
تحميل الحزم
تحميل من جديد
لم يُحمَّل شيء بعد. يحتاج Steam إلى نحو عشر دقائق لكل الحزم، وتظهر الأولى فورًا.
جارٍ تحميل الحزم: {done} / {total} · عُثر على {n}
توقف تحميل الحزم ({error}). ما عُثر عليه يبقى، والمحاولة التالية تتابع من هناك.
{hits} من {n} حزمة · حتى {when}
الاسم يحتوي على:
عدد الألعاب على الأقل:
السعر حتى (€):
لكل لعبة جديدة حتى (€):
للبالغين فقط أيضًا
الألعاب التي تملكها:
لا يهم
فيها شيء جديد
لا أملك منها شيئًا
حزمة
باقة
جديدة لك
€ / لعبة
€ / لعبة جديدة
الخصم حتى
الأرخص لكل لعبة
ألعاب كثيرة حتى 10 €
كل شيء حتى 1 €
3 ألعاب أو أكثر حتى 5 €
تقييم جيد، حتى 2 € لكل لعبة
خصم 90 % أو أكثر
الخصم ينتهي قريبًا
التحميل من جديد تلقائيًا عندما تصبح القائمة قديمة
قديمة بعد (ساعات):
المرور على كل الأرقام من جديد بعد (أيام):
فاصل بين سؤالين (مللي ثانية):
إظهار المحتوى
تعليم لسلة التسوق
إظهار المحتوى…
البحث عن حزم فيها هذه اللعبة
المحتوى: {name}
انقر ☐ أو اضغط مفتاح المسافة لتعليم الصفوف لسلة التسوق. Shift + نقرة تعلّم كل ما بينها.
{n} معلَّمة · نحو {sum}
ضع في سلة التسوق…
فتح سلة التسوق
تعليم كل المعروض
إزالة كل العلامات
تعليم لسلة التسوق
إزالة العلامة
جارٍ سؤال Steam عن أسعار اليوم …
إلى سلة تسوق Steam
{n} عناصر، المجموع {sum}. لا يُشترى شيء: الدفع تقوم به بنفسك على صفحة Steam.
إلى سلة التسوق
تُركت خارجًا:
موجودة في مكتبتك
مجانية
لم تصدر بعد
لا يمكن شراؤها الآن
موجودة في السلة
موجودة في حزمة معلَّمة
أكثر من {n} دفعة واحدة
أغلى مما في القائمة
هذا أكثر من {sum}. هل تضعه فعلًا في سلة التسوق؟
إلى سلة التسوق: {done} / {total} …
{n} عناصر في سلة تسوق Steam ({sum}). قرار الشراء لك.
لم يقبل Steam: {names}
لم يبقَ شيء يمكن وضعه في سلة التسوق.
لا يتعرف Steam عليك الآن. سجّل الدخول من جديد في "Free Packages".
Steam مشغول. حاول مرة أخرى بعد بضع دقائق.
لا اتصال بـ Steam ({error}).
رد غير متوقع من Steam ({error}). لم يُشترَ شيء.
الحد الأقصى لكل نقرة:
تُرسل معًا:
فاصل بين دفعتين (مللي ثانية):
إظهار القائمة بأسعار اليوم أولًا
السؤال مرة أخرى فوق (€، 0 = أبدًا):
إزالة العلامات بعد ذلك
بعد ذلك:
فتح سلة التسوق في المتصفح
فتح سلة التسوق في Steam
عدم فتح شيء
حزم الألعاب
كل حزم وباقات متجر Steam مع السعر وعدد الألعاب. التحديث يسأل من جديد ولا يحذف شيئًا.
يُعرض أول {n}
""",
    "hi": """
पैक
Steam स्टोर का हर बंडल और पैकेज, प्रति गेम कीमत के साथ। जो गेम आपके पास हैं वे "नए नहीं" गिने जाते हैं। आपके पास मौजूद गेम जितना बंडल सस्ता होता है; आपकी अपनी कीमत कार्ट में दिखती है।
पैक लोड करें
फिर से लोड करें
अभी कुछ लोड नहीं हुआ। सभी पैक के लिए Steam को लगभग दस मिनट चाहिए; पहले वाले तुरंत दिखते हैं।
पैक लोड हो रहे हैं: {done} / {total} · {n} मिले
पैक का लोड होना रुक गया ({error})। जो मिला वह रहता है, अगली कोशिश वहीं से आगे बढ़ती है।
{n} में से {hits} पैक · {when} तक
नाम में शामिल:
कम से कम गेम:
कीमत अधिकतम (€):
प्रति नया गेम अधिकतम (€):
केवल वयस्कों वाले भी
जो गेम आपके पास हैं:
फ़र्क नहीं पड़ता
कुछ नया शामिल है
इनमें से कोई नहीं है
बंडल
पैकेज
आपके लिए नए
€ / गेम
€ / नया गेम
छूट की अंतिम तिथि
प्रति गेम सबसे सस्ता
10 € तक में बहुत सारे गेम
1 € तक सब कुछ
5 € तक में 3 या अधिक गेम
अच्छी समीक्षा, प्रति गेम 2 € तक
90 % या अधिक छूट
छूट जल्द खत्म
सूची पुरानी होने पर अपने आप फिर से लोड करें
पुरानी मानें (घंटे बाद):
सभी नंबर फिर से देखें (दिन बाद):
दो सवालों के बीच विराम (ms):
अंदर क्या है दिखाएँ
कार्ट के लिए चुनें
अंदर क्या है दिखाएँ…
इस गेम वाले पैक खोजें
अंदर: {name}
कार्ट के लिए पंक्तियाँ चुनने को ☐ पर क्लिक करें या स्पेस दबाएँ। Shift + क्लिक बीच की सभी पंक्तियाँ चुनता है।
{n} चुने गए · लगभग {sum}
कार्ट में डालें…
कार्ट खोलें
दिख रहे सभी चुनें
सभी निशान हटाएँ
कार्ट के लिए चुनें
निशान हटाएँ
Steam से आज की कीमतें पूछी जा रही हैं …
Steam कार्ट में
{n} चीज़ें, कुल {sum}। कुछ खरीदा नहीं जाता: भुगतान आप खुद Steam के पेज पर करते हैं।
कार्ट में डालें
छोड़े गए:
पहले से आपकी लाइब्रेरी में
मुफ़्त है
अभी रिलीज़ नहीं हुआ
अभी खरीदा नहीं जा सकता
पहले से कार्ट में
पहले से चुने गए पैक में
एक बार में {n} से अधिक
सूची से महँगा
यह {sum} से अधिक है। सच में कार्ट में डालें?
कार्ट में: {done} / {total} …
{n} चीज़ें आपकी Steam कार्ट में हैं ({sum})। खरीदना है या नहीं, यह आप तय करते हैं।
Steam ने स्वीकार नहीं किया: {names}
कार्ट में डालने को कुछ नहीं बचा।
Steam अभी आपको नहीं पहचानता। "Free Packages" में फिर से साइन इन करें।
Steam व्यस्त है। कुछ मिनट बाद फिर कोशिश करें।
Steam से कनेक्शन नहीं ({error})।
Steam ने अनपेक्षित जवाब दिया ({error})। कुछ नहीं खरीदा गया।
प्रति क्लिक अधिकतम:
एक साथ भेजे गए:
दो खेपों के बीच विराम (ms):
पहले आज की कीमतों वाली सूची दिखाएँ
इससे ऊपर फिर पूछें (€, 0 = कभी नहीं):
बाद में निशान हटाएँ
इसके बाद:
ब्राउज़र में कार्ट खोलें
Steam में कार्ट खोलें
कुछ न खोलें
गेम पैक
Steam स्टोर के सभी बंडल और पैकेज, कीमत और गेम की संख्या के साथ। रीफ़्रेश फिर से पूछता है और कुछ नहीं हटाता।
पहले {n} दिखाए गए
""",
}


def _table(lang: str, lines: str) -> dict[str, str]:
    texts = lines.strip("\n").split("\n")
    if len(texts) != len(KEYS):
        raise ValueError(f"{lang}: {len(texts)} texts for {len(KEYS)} keys")
    return dict(zip(KEYS, texts))


TEXTS = {lang: _table(lang, lines) for lang, lines in _LINES.items()}
