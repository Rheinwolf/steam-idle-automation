"""Texts of the kept price history and of the market catalog (v4.7.6), all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`.
"""
from __future__ import annotations

KEYS = tuple("""
ph_title ph_span ph_span_all ph_sold ph_refresh ph_numbers ph_none ph_loading ph_col_sold ph_pieces ph_worth_none ph_worth
inv_view_worth inv_view_market inv_col_trend inv_col_age inv_keep inv_keep_hint inv_history inv_historying inv_history_done
inv_history_fresh inv_opt_old_prices inv_opt_worth inv_opt_history_auto inv_opt_history_hours inv_opt_history_days
mc_title mc_hint mc_search mc_order_dear mc_order_cheap mc_order_offers mc_order_name mc_col_change mc_col_offers mc_found
mc_start mc_go_on mc_update mc_delete mc_delete_ask mc_st_off mc_st_idle mc_st_paused mc_st_begin mc_st_waits mc_running mc_st_error
mc_st_resting mc_counts mc_counts_one mc_now mc_steam mkt_on mkt_scope mkt_scope_all mkt_scope_steam mkt_scope_games mkt_auto mkt_days mkt_pause
mkt_rest_minutes mkt_only mkt_ids_hint mkt_skip mkt_points mkt_results mkt_convert
cache_name_price_history cache_desc_price_history cache_name_market_catalog cache_desc_market_catalog
""".split())

_LINES = {
    "en": """
Price history
{n} days
Everything
{n} sold
Ask Steam again
Last {last} · lowest {low} · highest {high} · {sold} sold · against a month ago {month} · against a year ago {year}
Nobody has ever sold this on the market.
Asking Steam …
Sold
{n} pieces
No day written down yet. As soon as prices are known, the program notes once a day what your inventory is worth.
{value} after the fees · {change} since {day}
Worth over time
Whole market
30 days
Price from
What is kept
Contents, prices and history stay in the cache database. This page opens with them at once, even without internet.
Load history
Price history {n} of {total} …
{n} price histories loaded.
All these price histories are still fresh.
Go on showing old prices (grey) until there are new ones
Write down once a day what the inventory is worth
Load the price history together with the prices (one more question per item)
Ask for a price history again after (hours)
Days of history to keep per item (0 = everything)
The whole Steam market
Puts every item of the Steam market into the cache database: name, game, price, offers. About 460,000 items, roughly 7 hours, 500 MB of download and 110 MB of disk space for the first run. It asks slowly and without your login, waits while your inventory is loading, and can be paused at any time. Updating keeps everything that is there and adds the new prices.
Search the whole market
Most expensive first
Cheapest first
Most offers first
By name
Change
Offers
{n} hits, {shown} shown
Load the whole market
Go on loading
Update now
Delete the market
Delete the whole market with all noted prices from the cache? Loading it again takes hours.
Switched off.
Ready.
Paused. The place is remembered.
Asking Steam which games have a market …
Waiting until your inventory has finished loading, then it goes on by itself. Nothing is lost.
{done} of about {total} items ({percent} %), about {left} left
Steam does not answer properly ({error}). Next try at {when}.
Steam asks for a break. It goes on at {when}.
{things} items of {games} games
{things} items of 1 game
Right now: {game}, game {n} of {all}
Steam (cards, backgrounds and emoticons of all games)
Keep the whole Steam market in the cache
What to load:
everything
only Steam's own: cards, backgrounds, emoticons
only items of games
Update automatically
Update every (days):
Pause between two questions (seconds):
Break after "too many requests" (minutes, doubles each time):
Only these games (AppIDs):
Separated by commas, empty = all. 753 are Steam's own items.
Leave out these games (AppIDs):
Earlier prices to keep per item:
Most hits a search shows:
Convert prices into my currency
Price histories
what items used to cost and what your inventory was worth. Refresh marks them as old, the next look asks Steam again; nothing is lost.
Steam market
every item of the Steam market with price and offers. Refresh walks through the market again and deletes nothing.
""",
    "de": """
Preisverlauf
{n} Tage
Alles
{n} verkauft
Steam neu fragen
Zuletzt {last} · Tiefstpreis {low} · Höchstpreis {high} · {sold} verkauft · gegenüber vor einem Monat {month} · gegenüber vor einem Jahr {year}
Das hat noch nie jemand auf dem Markt verkauft.
Frage Steam …
Verkauft
{n} Stück
Noch kein Tag notiert. Sobald Preise bekannt sind, schreibt das Programm einmal am Tag auf, was dein Inventar wert ist.
{value} nach Gebühren · {change} seit {day}
Wertverlauf
Ganzer Markt
30 Tage
Preis von vor
Was gemerkt wird
Inhalt, Preise und Verlauf bleiben in der Cache-Datenbank. Diese Seite öffnet damit sofort, auch ohne Internet.
Verlauf laden
Preisverlauf {n} von {total} …
{n} Preisverläufe geladen.
Alle diese Preisverläufe sind noch frisch.
Alte Preise (grau) weiter zeigen, bis es neue gibt
Einmal am Tag aufschreiben, was das Inventar wert ist
Preisverlauf zusammen mit den Preisen laden (eine Frage mehr je Gegenstand)
Preisverlauf neu fragen nach (Stunden)
Tage Verlauf je Gegenstand behalten (0 = alles)
Der ganze Steam-Markt
Legt jeden Gegenstand des Steam-Markts in die Cache-Datenbank: Name, Spiel, Preis, Angebote. Rund 460.000 Gegenstände, beim ersten Mal etwa 7 Stunden, 500 MB Download und 110 MB Speicherplatz. Gefragt wird langsam und ohne deine Anmeldung; solange dein Inventar lädt, wartet es. Du kannst jederzeit anhalten. Beim Aktualisieren bleibt alles Vorhandene erhalten, neue Preise kommen dazu.
Den ganzen Markt durchsuchen
Teuerste zuerst
Günstigste zuerst
Meiste Angebote zuerst
Nach Name
Änderung
Angebote
{n} Treffer, {shown} gezeigt
Ganzen Markt laden
Weiter laden
Jetzt aktualisieren
Markt löschen
Den ganzen Markt mit allen notierten Preisen aus dem Cache löschen? Neu laden dauert Stunden.
Ausgeschaltet.
Bereit.
Angehalten. Die Stelle ist gemerkt.
Frage Steam, welche Spiele einen Markt haben …
Wartet, bis dein Inventar fertig geladen ist, und macht dann von selbst weiter. Es geht nichts verloren.
{done} von rund {total} Gegenständen ({percent} %), noch etwa {left}
Steam antwortet nicht richtig ({error}). Nächster Versuch um {when}.
Steam möchte eine Pause. Weiter geht es um {when}.
{things} Gegenstände aus {games} Spielen
{things} Gegenstände aus 1 Spiel
Gerade: {game}, Spiel {n} von {all}
Steam (Karten, Hintergründe und Emoticons aller Spiele)
Den ganzen Steam-Markt im Cache halten
Was geladen wird:
alles
nur Steams eigene: Karten, Hintergründe, Emoticons
nur Gegenstände von Spielen
Automatisch aktualisieren
Aktualisieren alle (Tage):
Pause zwischen zwei Fragen (Sekunden):
Pause nach „zu viele Anfragen“ (Minuten, verdoppelt sich jedes Mal):
Nur diese Spiele (AppIDs):
Mit Komma getrennt, leer = alle. 753 sind Steams eigene Gegenstände.
Diese Spiele auslassen (AppIDs):
Frühere Preise je Gegenstand behalten:
Höchstens so viele Treffer zeigen:
Preise in meine Währung umrechnen
Preisverläufe
was Gegenstände früher gekostet haben und was dein Inventar wert war. Aktualisieren markiert sie als alt, beim nächsten Ansehen wird Steam neu gefragt; verloren geht nichts.
Steam-Markt
jeder Gegenstand des Steam-Markts mit Preis und Angeboten. Aktualisieren geht den Markt neu durch und löscht nichts.
""",
    "fr": """
Historique des prix
{n} jours
Tout
{n} vendus
Redemander à Steam
Dernier {last} · minimum {low} · maximum {high} · {sold} vendus · par rapport à il y a un mois {month} · par rapport à il y a un an {year}
Personne n'a jamais vendu cet objet sur le marché.
Demande à Steam …
Vendus
{n} pièces
Aucun jour noté pour l'instant. Dès que des prix sont connus, le programme note une fois par jour la valeur de ton inventaire.
{value} après les frais · {change} depuis le {day}
Valeur dans le temps
Tout le marché
30 jours
Prix d'il y a
Ce qui est conservé
Contenu, prix et historique restent dans la base du cache. Cette page s'ouvre aussitôt avec eux, même sans internet.
Charger l'historique
Historique des prix {n} sur {total} …
{n} historiques de prix chargés.
Tous ces historiques de prix sont encore récents.
Continuer à montrer les anciens prix (en gris) jusqu'aux nouveaux
Noter une fois par jour la valeur de l'inventaire
Charger l'historique avec les prix (une question de plus par objet)
Redemander un historique après (heures)
Jours d'historique à garder par objet (0 = tout)
Tout le marché Steam
Met chaque objet du marché Steam dans la base du cache : nom, jeu, prix, offres. Environ 460 000 objets, à peu près 7 heures, 500 Mo à télécharger et 110 Mo sur le disque la première fois. Les questions sont lentes et sans ta connexion ; elles attendent pendant que ton inventaire se charge. Tu peux mettre en pause à tout moment. La mise à jour garde tout ce qui est déjà là et ajoute les nouveaux prix.
Chercher dans tout le marché
Les plus chers d'abord
Les moins chers d'abord
Le plus d'offres d'abord
Par nom
Évolution
Offres
{n} résultats, {shown} affichés
Charger tout le marché
Continuer le chargement
Mettre à jour maintenant
Supprimer le marché
Supprimer du cache tout le marché avec tous les prix notés ? Le recharger prend des heures.
Désactivé.
Prêt.
En pause. L'endroit est mémorisé.
Demande à Steam quels jeux ont un marché …
Attend que votre inventaire soit chargé, puis reprend tout seul. Rien n’est perdu.
{done} sur environ {total} objets ({percent} %), encore {left} environ
Steam ne répond pas correctement ({error}). Prochain essai à {when}.
Steam demande une pause. Reprise à {when}.
{things} objets de {games} jeux
{things} objets de 1 jeu
En ce moment : {game}, jeu {n} sur {all}
Steam (cartes, fonds et émoticônes de tous les jeux)
Garder tout le marché Steam dans le cache
À charger :
tout
seulement ceux de Steam : cartes, fonds, émoticônes
seulement les objets de jeux
Mettre à jour automatiquement
Mettre à jour tous les (jours) :
Pause entre deux questions (secondes) :
Pause après « trop de requêtes » (minutes, doublée à chaque fois) :
Seulement ces jeux (AppID) :
Séparés par des virgules, vide = tous. 753 correspond aux objets de Steam.
Ignorer ces jeux (AppID) :
Anciens prix à garder par objet :
Nombre maximal de résultats affichés :
Convertir les prix dans ma monnaie
Historiques de prix
ce que les objets coûtaient et ce que valait ton inventaire. Actualiser les marque comme anciens, Steam est redemandé à la prochaine consultation ; rien n'est perdu.
Marché Steam
chaque objet du marché Steam avec prix et offres. Actualiser parcourt à nouveau le marché et ne supprime rien.
""",
    "es": """
Historial de precios
{n} días
Todo
{n} vendidos
Volver a preguntar a Steam
Último {last} · mínimo {low} · máximo {high} · {sold} vendidos · frente a hace un mes {month} · frente a hace un año {year}
Nadie ha vendido esto nunca en el mercado.
Preguntando a Steam …
Vendidos
{n} unidades
Todavía no hay ningún día anotado. En cuanto se conozcan precios, el programa anota una vez al día cuánto vale tu inventario.
{value} después de las comisiones · {change} desde el {day}
Valor en el tiempo
Todo el mercado
30 días
Precio de hace
Qué se guarda
El contenido, los precios y el historial se quedan en la base de la caché. Esta página se abre con ellos al instante, también sin internet.
Cargar historial
Historial de precios {n} de {total} …
{n} historiales de precios cargados.
Todos estos historiales de precios son aún recientes.
Seguir mostrando precios antiguos (en gris) hasta que haya nuevos
Anotar una vez al día cuánto vale el inventario
Cargar el historial junto con los precios (una pregunta más por artículo)
Volver a pedir un historial después de (horas)
Días de historial por artículo (0 = todo)
Todo el mercado de Steam
Guarda cada artículo del mercado de Steam en la base de la caché: nombre, juego, precio, ofertas. Unos 460.000 artículos, la primera vez unas 7 horas, 500 MB de descarga y 110 MB en el disco. Pregunta despacio y sin tu sesión, y espera mientras se carga tu inventario. Puedes pausarlo en cualquier momento. Al actualizar se conserva todo lo que ya hay y se añaden los precios nuevos.
Buscar en todo el mercado
Los más caros primero
Los más baratos primero
Más ofertas primero
Por nombre
Cambio
Ofertas
{n} resultados, {shown} mostrados
Cargar todo el mercado
Seguir cargando
Actualizar ahora
Eliminar el mercado
¿Eliminar de la caché todo el mercado con todos los precios anotados? Cargarlo de nuevo tarda horas.
Desactivado.
Listo.
En pausa. Se recuerda el punto.
Preguntando a Steam qué juegos tienen mercado …
Espera a que termine de cargarse tu inventario y luego sigue solo. No se pierde nada.
{done} de unos {total} artículos ({percent} %), quedan unos {left}
Steam no responde bien ({error}). Próximo intento a las {when}.
Steam pide un descanso. Sigue a las {when}.
{things} artículos de {games} juegos
{things} artículos de 1 juego
Ahora: {game}, juego {n} de {all}
Steam (cromos, fondos y emoticonos de todos los juegos)
Guardar todo el mercado de Steam en la caché
Qué cargar:
todo
solo lo de Steam: cromos, fondos, emoticonos
solo artículos de juegos
Actualizar automáticamente
Actualizar cada (días):
Pausa entre dos preguntas (segundos):
Pausa tras «demasiadas solicitudes» (minutos, se duplica cada vez):
Solo estos juegos (AppID):
Separados por comas, vacío = todos. 753 son los artículos de Steam.
Omitir estos juegos (AppID):
Precios anteriores que guardar por artículo:
Máximo de resultados mostrados:
Convertir los precios a mi moneda
Historiales de precios
lo que costaban los artículos y lo que valía tu inventario. Actualizar los marca como antiguos y la próxima vez se pregunta de nuevo a Steam; no se pierde nada.
Mercado de Steam
cada artículo del mercado de Steam con precio y ofertas. Actualizar recorre el mercado de nuevo y no borra nada.
""",
    "it": """
Storico prezzi
{n} giorni
Tutto
{n} venduti
Chiedi di nuovo a Steam
Ultimo {last} · minimo {low} · massimo {high} · {sold} venduti · rispetto a un mese fa {month} · rispetto a un anno fa {year}
Nessuno l'ha mai venduto sul mercato.
Chiedo a Steam …
Venduti
{n} pezzi
Ancora nessun giorno annotato. Appena si conoscono dei prezzi, il programma annota una volta al giorno quanto vale il tuo inventario.
{value} dopo le commissioni · {change} dal {day}
Valore nel tempo
Tutto il mercato
30 giorni
Prezzo di
Che cosa si conserva
Contenuto, prezzi e storico restano nel database della cache. Questa pagina si apre subito con essi, anche senza internet.
Carica storico
Storico prezzi {n} di {total} …
{n} storici dei prezzi caricati.
Tutti questi storici dei prezzi sono ancora recenti.
Continua a mostrare i vecchi prezzi (in grigio) finché non ce ne sono di nuovi
Annota una volta al giorno quanto vale l'inventario
Carica lo storico insieme ai prezzi (una domanda in più per oggetto)
Chiedi di nuovo uno storico dopo (ore)
Giorni di storico da tenere per oggetto (0 = tutto)
Tutto il mercato di Steam
Mette ogni oggetto del mercato di Steam nel database della cache: nome, gioco, prezzo, offerte. Circa 460.000 oggetti, la prima volta circa 7 ore, 500 MB da scaricare e 110 MB sul disco. Chiede lentamente e senza il tuo accesso e aspetta mentre si carica il tuo inventario. Puoi metterlo in pausa in qualsiasi momento. L'aggiornamento conserva tutto ciò che c'è già e aggiunge i nuovi prezzi.
Cerca in tutto il mercato
Prima i più cari
Prima i più economici
Prima quelli con più offerte
Per nome
Variazione
Offerte
{n} risultati, {shown} mostrati
Carica tutto il mercato
Continua a caricare
Aggiorna adesso
Elimina il mercato
Eliminare dalla cache tutto il mercato con tutti i prezzi annotati? Ricaricarlo richiede ore.
Disattivato.
Pronto.
In pausa. Il punto è memorizzato.
Chiedo a Steam quali giochi hanno un mercato …
Attende che il tuo inventario sia caricato, poi riprende da solo. Non va perso nulla.
{done} di circa {total} oggetti ({percent} %), ancora circa {left}
Steam non risponde correttamente ({error}). Prossimo tentativo alle {when}.
Steam chiede una pausa. Si riprende alle {when}.
{things} oggetti di {games} giochi
{things} oggetti di 1 gioco
In questo momento: {game}, gioco {n} di {all}
Steam (carte, sfondi ed emoticon di tutti i giochi)
Tieni tutto il mercato di Steam nella cache
Che cosa caricare:
tutto
solo quelli di Steam: carte, sfondi, emoticon
solo oggetti dei giochi
Aggiorna automaticamente
Aggiorna ogni (giorni):
Pausa tra due domande (secondi):
Pausa dopo «troppe richieste» (minuti, raddoppia ogni volta):
Solo questi giochi (AppID):
Separati da virgole, vuoto = tutti. 753 sono gli oggetti di Steam.
Salta questi giochi (AppID):
Prezzi precedenti da tenere per oggetto:
Numero massimo di risultati mostrati:
Converti i prezzi nella mia valuta
Storici dei prezzi
quanto costavano gli oggetti e quanto valeva il tuo inventario. Aggiorna li segna come vecchi e alla prossima occhiata si chiede di nuovo a Steam; non si perde nulla.
Mercato di Steam
ogni oggetto del mercato di Steam con prezzo e offerte. Aggiorna ripercorre il mercato e non elimina nulla.
""",
    "pt-BR": """
Histórico de preços
{n} dias
Tudo
{n} vendidos
Perguntar de novo à Steam
Último {last} · mínimo {low} · máximo {high} · {sold} vendidos · em relação a um mês atrás {month} · em relação a um ano atrás {year}
Ninguém nunca vendeu isto no mercado.
Perguntando à Steam …
Vendidos
{n} unidades
Nenhum dia anotado ainda. Assim que houver preços, o programa anota uma vez por dia quanto vale o seu inventário.
{value} depois das taxas · {change} desde {day}
Valor ao longo do tempo
Mercado inteiro
30 dias
Preço de há
O que é guardado
Conteúdo, preços e histórico ficam no banco de dados do cache. Esta página abre com eles na hora, mesmo sem internet.
Carregar histórico
Histórico de preços {n} de {total} …
{n} históricos de preços carregados.
Todos estes históricos de preços ainda são recentes.
Continuar mostrando preços antigos (em cinza) até haver novos
Anotar uma vez por dia quanto vale o inventário
Carregar o histórico junto com os preços (uma pergunta a mais por item)
Perguntar de novo por um histórico após (horas)
Dias de histórico a guardar por item (0 = tudo)
O mercado inteiro da Steam
Coloca cada item do mercado da Steam no banco de dados do cache: nome, jogo, preço, ofertas. Cerca de 460.000 itens, na primeira vez umas 7 horas, 500 MB de download e 110 MB no disco. Pergunta devagar e sem o seu login, e espera enquanto o seu inventário carrega. Pode ser pausado a qualquer momento. A atualização mantém tudo o que já existe e acrescenta os novos preços.
Pesquisar no mercado inteiro
Mais caros primeiro
Mais baratos primeiro
Mais ofertas primeiro
Por nome
Variação
Ofertas
{n} resultados, {shown} mostrados
Carregar o mercado inteiro
Continuar carregando
Atualizar agora
Excluir o mercado
Excluir do cache o mercado inteiro com todos os preços anotados? Carregar de novo leva horas.
Desligado.
Pronto.
Pausado. O ponto fica guardado.
Perguntando à Steam quais jogos têm mercado …
Aguarda seu inventário terminar de carregar e depois continua sozinho. Nada se perde.
{done} de cerca de {total} itens ({percent} %), faltam cerca de {left}
A Steam não responde direito ({error}). Próxima tentativa às {when}.
A Steam pede uma pausa. Continua às {when}.
{things} itens de {games} jogos
{things} itens de 1 jogo
Agora: {game}, jogo {n} de {all}
Steam (cartas, fundos e emoticons de todos os jogos)
Manter o mercado inteiro da Steam no cache
O que carregar:
tudo
só os da Steam: cartas, fundos, emoticons
só itens de jogos
Atualizar automaticamente
Atualizar a cada (dias):
Pausa entre duas perguntas (segundos):
Pausa após “solicitações demais” (minutos, dobra a cada vez):
Só estes jogos (AppIDs):
Separados por vírgulas, vazio = todos. 753 são os itens da própria Steam.
Deixar de fora estes jogos (AppIDs):
Preços anteriores a guardar por item:
Máximo de resultados mostrados:
Converter os preços para a minha moeda
Históricos de preços
quanto os itens custavam e quanto valia o seu inventário. Atualizar marca-os como antigos e a próxima consulta pergunta de novo à Steam; nada se perde.
Mercado da Steam
cada item do mercado da Steam com preço e ofertas. Atualizar percorre o mercado de novo e não exclui nada.
""",
    "nl": """
Prijsverloop
{n} dagen
Alles
{n} verkocht
Steam opnieuw vragen
Laatst {last} · laagste {low} · hoogste {high} · {sold} verkocht · tegenover een maand geleden {month} · tegenover een jaar geleden {year}
Dit heeft nog nooit iemand op de markt verkocht.
Steam wordt gevraagd …
Verkocht
{n} stuks
Nog geen dag genoteerd. Zodra er prijzen bekend zijn, noteert het programma één keer per dag wat je inventaris waard is.
{value} na de kosten · {change} sinds {day}
Waardeverloop
Hele markt
30 dagen
Prijs van
Wat bewaard wordt
Inhoud, prijzen en verloop blijven in de cachedatabase. Deze pagina opent er meteen mee, ook zonder internet.
Verloop laden
Prijsverloop {n} van {total} …
{n} prijsverlopen geladen.
Al deze prijsverlopen zijn nog vers.
Oude prijzen (grijs) blijven tonen tot er nieuwe zijn
Eén keer per dag noteren wat de inventaris waard is
Het prijsverloop samen met de prijzen laden (één vraag meer per voorwerp)
Een prijsverloop opnieuw vragen na (uren)
Dagen verloop per voorwerp bewaren (0 = alles)
De hele Steam-markt
Zet elk voorwerp van de Steam-markt in de cachedatabase: naam, spel, prijs, aanbiedingen. Ongeveer 460.000 voorwerpen, de eerste keer zo'n 7 uur, 500 MB downloaden en 110 MB schijfruimte. Er wordt langzaam en zonder je aanmelding gevraagd, en gewacht zolang je inventaris laadt. Je kunt altijd pauzeren. Bij het bijwerken blijft alles bewaard en komen de nieuwe prijzen erbij.
De hele markt doorzoeken
Duurste eerst
Goedkoopste eerst
Meeste aanbiedingen eerst
Op naam
Verandering
Aanbiedingen
{n} treffers, {shown} getoond
Hele markt laden
Verder laden
Nu bijwerken
Markt verwijderen
De hele markt met alle genoteerde prijzen uit de cache verwijderen? Opnieuw laden duurt uren.
Uitgeschakeld.
Klaar.
Gepauzeerd. De plek is onthouden.
Steam wordt gevraagd welke spellen een markt hebben …
Wacht tot je inventaris is geladen en gaat daarna vanzelf verder. Er gaat niets verloren.
{done} van ongeveer {total} voorwerpen ({percent} %), nog ongeveer {left}
Steam antwoordt niet goed ({error}). Volgende poging om {when}.
Steam wil een pauze. Het gaat verder om {when}.
{things} voorwerpen uit {games} spellen
{things} voorwerpen uit 1 spel
Nu bezig: {game}, spel {n} van {all}
Steam (kaarten, achtergronden en emoticons van alle spellen)
De hele Steam-markt in de cache houden
Wat laden:
alles
alleen die van Steam: kaarten, achtergronden, emoticons
alleen voorwerpen van spellen
Automatisch bijwerken
Bijwerken om de (dagen):
Pauze tussen twee vragen (seconden):
Pauze na "te veel verzoeken" (minuten, verdubbelt telkens):
Alleen deze spellen (AppID's):
Gescheiden door komma's, leeg = alle. 753 zijn Steams eigen voorwerpen.
Deze spellen overslaan (AppID's):
Eerdere prijzen per voorwerp bewaren:
Hoogstens zoveel treffers tonen:
Prijzen omrekenen naar mijn valuta
Prijsverlopen
wat voorwerpen vroeger kostten en wat je inventaris waard was. Vernieuwen markeert ze als oud, bij de volgende blik wordt Steam opnieuw gevraagd; er gaat niets verloren.
Steam-markt
elk voorwerp van de Steam-markt met prijs en aanbiedingen. Vernieuwen loopt de markt opnieuw door en verwijdert niets.
""",
    "pl": """
Historia cen
{n} dni
Wszystko
sprzedano {n}
Zapytaj Steam ponownie
Ostatnio {last} · najniżej {low} · najwyżej {high} · sprzedano {sold} · wobec stanu sprzed miesiąca {month} · wobec stanu sprzed roku {year}
Nikt nigdy nie sprzedał tego na rynku.
Pytam Steam …
Sprzedano
{n} szt.
Nie zapisano jeszcze żadnego dnia. Gdy tylko znane są ceny, program raz dziennie zapisuje, ile wart jest twój ekwipunek.
{value} po opłatach · {change} od {day}
Wartość w czasie
Cały rynek
30 dni
Cena sprzed
Co jest przechowywane
Zawartość, ceny i historia zostają w bazie pamięci podręcznej. Ta strona otwiera się z nimi od razu, także bez internetu.
Wczytaj historię
Historia cen {n} z {total} …
Wczytane historie cen: {n}.
Wszystkie te historie cen są jeszcze świeże.
Pokazuj stare ceny (na szaro), dopóki nie ma nowych
Zapisuj raz dziennie, ile wart jest ekwipunek
Wczytuj historię razem z cenami (jedno pytanie więcej na przedmiot)
Pytaj ponownie o historię po (godzinach)
Dni historii na przedmiot (0 = wszystko)
Cały rynek Steam
Zapisuje każdy przedmiot z rynku Steam w bazie pamięci podręcznej: nazwę, grę, cenę, oferty. Około 460 000 przedmiotów, za pierwszym razem mniej więcej 7 godzin, 500 MB pobierania i 110 MB na dysku. Pyta powoli i bez twojego logowania, a gdy wczytuje się twój ekwipunek, czeka. Możesz wstrzymać w każdej chwili. Aktualizacja zachowuje wszystko, co już jest, i dodaje nowe ceny.
Przeszukaj cały rynek
Najpierw najdroższe
Najpierw najtańsze
Najpierw z największą liczbą ofert
Według nazwy
Zmiana
Oferty
Trafienia: {n}, pokazano {shown}
Wczytaj cały rynek
Wczytuj dalej
Aktualizuj teraz
Usuń rynek
Usunąć z pamięci podręcznej cały rynek ze wszystkimi zapisanymi cenami? Ponowne wczytanie trwa godziny.
Wyłączone.
Gotowe.
Wstrzymane. Miejsce jest zapamiętane.
Pytam Steam, które gry mają rynek …
Czeka, aż wczyta się twój ekwipunek, a potem sam rusza dalej. Nic nie przepada.
{done} z około {total} przedmiotów ({percent} %), zostało około {left}
Steam nie odpowiada poprawnie ({error}). Następna próba o {when}.
Steam prosi o przerwę. Dalej o {when}.
{things} przedmiotów z {games} gier
{things} przedmiotów z 1 gry
Teraz: {game}, gra {n} z {all}
Steam (karty, tła i emotikony ze wszystkich gier)
Przechowuj cały rynek Steam w pamięci podręcznej
Co wczytać:
wszystko
tylko od Steam: karty, tła, emotikony
tylko przedmioty z gier
Aktualizuj automatycznie
Aktualizuj co (dni):
Przerwa między pytaniami (sekundy):
Przerwa po „zbyt wielu żądaniach” (minuty, za każdym razem podwójna):
Tylko te gry (AppID):
Oddzielone przecinkami, puste = wszystkie. 753 to przedmioty Steam.
Pomiń te gry (AppID):
Wcześniejsze ceny na przedmiot:
Najwięcej pokazywanych trafień:
Przeliczaj ceny na moją walutę
Historie cen
ile kosztowały przedmioty i ile wart był twój ekwipunek. Odświeżenie oznacza je jako stare, przy następnym spojrzeniu Steam zostanie zapytany ponownie; nic nie ginie.
Rynek Steam
każdy przedmiot z rynku Steam z ceną i ofertami. Odświeżenie przechodzi rynek od nowa i niczego nie usuwa.
""",
    "ru": """
История цен
{n} дн.
Всё
продано {n}
Спросить Steam снова
Последняя {last} · минимум {low} · максимум {high} · продано {sold} · к цене месяц назад {month} · к цене год назад {year}
Этого никто никогда не продавал на площадке.
Спрашиваю Steam …
Продано
{n} шт.
Пока не записано ни одного дня. Как только известны цены, программа раз в день записывает, сколько стоит ваш инвентарь.
{value} после комиссий · {change} с {day}
Стоимость по дням
Вся площадка
30 дней
Возраст цены
Что сохраняется
Содержимое, цены и история остаются в базе кэша. Эта страница сразу открывается с ними, даже без интернета.
Загрузить историю
История цен {n} из {total} …
Загружено историй цен: {n}.
Все эти истории цен ещё свежие.
Показывать старые цены (серым), пока нет новых
Раз в день записывать, сколько стоит инвентарь
Загружать историю вместе с ценами (на один вопрос больше на предмет)
Спрашивать историю снова через (часов)
Дней истории на предмет (0 = всё)
Вся торговая площадка Steam
Складывает каждый предмет площадки Steam в базу кэша: название, игру, цену, предложения. Около 460 000 предметов, в первый раз примерно 7 часов, 500 МБ загрузки и 110 МБ на диске. Спрашивает медленно и без вашего входа, а пока загружается ваш инвентарь, ждёт. Можно приостановить в любой момент. При обновлении всё имеющееся сохраняется, добавляются новые цены.
Искать по всей площадке
Сначала дорогие
Сначала дешёвые
Сначала с большим числом предложений
По названию
Изменение
Предложения
Найдено {n}, показано {shown}
Загрузить всю площадку
Продолжить загрузку
Обновить сейчас
Удалить площадку
Удалить из кэша всю площадку со всеми записанными ценами? Повторная загрузка займёт часы.
Выключено.
Готово.
Приостановлено. Место запомнено.
Спрашиваю Steam, у каких игр есть площадка …
Ждёт, пока загрузится ваш инвентарь, затем продолжит сам. Ничего не теряется.
{done} из примерно {total} предметов ({percent} %), осталось около {left}
Steam отвечает неправильно ({error}). Следующая попытка в {when}.
Steam просит паузу. Продолжение в {when}.
{things} предметов из {games} игр
{things} предметов из 1 игры
Сейчас: {game}, игра {n} из {all}
Steam (карточки, фоны и смайлики всех игр)
Хранить всю площадку Steam в кэше
Что загружать:
всё
только от Steam: карточки, фоны, смайлики
только предметы игр
Обновлять автоматически
Обновлять каждые (дней):
Пауза между вопросами (секунды):
Пауза после «слишком много запросов» (минуты, каждый раз удваивается):
Только эти игры (AppID):
Через запятую, пусто = все. 753 — предметы самого Steam.
Пропустить эти игры (AppID):
Хранить прежних цен на предмет:
Показывать не больше результатов:
Пересчитывать цены в мою валюту
Истории цен
сколько раньше стоили предметы и сколько стоил ваш инвентарь. Обновление помечает их старыми, при следующем просмотре Steam спросят снова; ничего не теряется.
Торговая площадка Steam
каждый предмет площадки Steam с ценой и предложениями. Обновление проходит площадку заново и ничего не удаляет.
""",
    "uk": """
Історія цін
{n} дн.
Усе
продано {n}
Запитати Steam знову
Остання {last} · найнижча {low} · найвища {high} · продано {sold} · до ціни місяць тому {month} · до ціни рік тому {year}
Цього ніхто ніколи не продавав на ринку.
Запитую Steam …
Продано
{n} шт.
Ще не записано жодного дня. Щойно відомі ціни, програма раз на день записує, скільки коштує ваш інвентар.
{value} після комісій · {change} від {day}
Вартість у часі
Увесь ринок
30 днів
Вік ціни
Що зберігається
Вміст, ціни й історія лишаються в базі кешу. Ця сторінка одразу відкривається з ними, навіть без інтернету.
Завантажити історію
Історія цін {n} з {total} …
Завантажено історій цін: {n}.
Усі ці історії цін ще свіжі.
Показувати старі ціни (сірим), доки немає нових
Раз на день записувати, скільки коштує інвентар
Завантажувати історію разом із цінами (на одне запитання більше на предмет)
Запитувати історію знову через (годин)
Днів історії на предмет (0 = усе)
Увесь ринок Steam
Складає кожен предмет ринку Steam у базу кешу: назву, гру, ціну, пропозиції. Близько 460 000 предметів, уперше приблизно 7 годин, 500 МБ завантаження і 110 МБ на диску. Запитує повільно й без вашого входу, а поки завантажується ваш інвентар, чекає. Можна призупинити будь-коли. Під час оновлення все наявне зберігається, додаються нові ціни.
Шукати на всьому ринку
Спершу найдорожчі
Спершу найдешевші
Спершу з найбільшою кількістю пропозицій
За назвою
Зміна
Пропозиції
Знайдено {n}, показано {shown}
Завантажити весь ринок
Завантажувати далі
Оновити зараз
Видалити ринок
Видалити з кешу весь ринок з усіма записаними цінами? Повторне завантаження триває години.
Вимкнено.
Готово.
Призупинено. Місце запам'ятовано.
Запитую Steam, які ігри мають ринок …
Чекає, доки завантажиться ваш інвентар, потім продовжить сам. Нічого не втрачається.
{done} з приблизно {total} предметів ({percent} %), лишилося близько {left}
Steam відповідає неправильно ({error}). Наступна спроба о {when}.
Steam просить паузу. Далі о {when}.
{things} предметів із {games} ігор
{things} предметів із 1 гри
Зараз: {game}, гра {n} із {all}
Steam (картки, тла й смайлики всіх ігор)
Тримати весь ринок Steam у кеші
Що завантажувати:
усе
лише від Steam: картки, тла, смайлики
лише предмети ігор
Оновлювати автоматично
Оновлювати кожні (днів):
Пауза між запитаннями (секунди):
Пауза після «забагато запитів» (хвилини, щоразу подвоюється):
Лише ці ігри (AppID):
Через кому, порожньо = усі. 753 — предмети самого Steam.
Пропустити ці ігри (AppID):
Зберігати попередніх цін на предмет:
Показувати щонайбільше результатів:
Перераховувати ціни в мою валюту
Історії цін
скільки раніше коштували предмети й скільки коштував ваш інвентар. Оновлення позначає їх старими, за наступного перегляду Steam запитають знову; нічого не губиться.
Ринок Steam
кожен предмет ринку Steam із ціною та пропозиціями. Оновлення проходить ринок знову й нічого не видаляє.
""",
    "tr": """
Fiyat geçmişi
{n} gün
Tümü
{n} satıldı
Steam'e yeniden sor
Son {last} · en düşük {low} · en yüksek {high} · {sold} satıldı · bir ay öncesine göre {month} · bir yıl öncesine göre {year}
Bunu pazarda hiç kimse satmadı.
Steam'e soruluyor …
Satılan
{n} adet
Henüz hiçbir gün yazılmadı. Fiyatlar bilinir bilinmez program günde bir kez envanterinin değerini yazar.
Kesintilerden sonra {value} · {day} gününden beri {change}
Değerin seyri
Tüm pazar
30 gün
Fiyatın yaşı
Neler saklanır
İçerik, fiyatlar ve geçmiş önbellek veritabanında kalır. Bu sayfa onlarla hemen açılır, internet olmasa bile.
Geçmişi yükle
Fiyat geçmişi {n} / {total} …
{n} fiyat geçmişi yüklendi.
Bu fiyat geçmişlerinin hepsi hâlâ taze.
Yenisi gelene kadar eski fiyatları (gri) göster
Envanterin değerini günde bir kez yaz
Geçmişi fiyatlarla birlikte yükle (eşya başına bir soru daha)
Fiyat geçmişini şu kadar saat sonra yeniden sor
Eşya başına saklanacak geçmiş günü (0 = tümü)
Tüm Steam pazarı
Steam pazarındaki her eşyayı önbellek veritabanına koyar: ad, oyun, fiyat, teklifler. Yaklaşık 460.000 eşya, ilk seferde aşağı yukarı 7 saat, 500 MB indirme ve 110 MB disk alanı. Yavaşça ve senin girişin olmadan sorar, envanterin yüklenirken bekler. İstediğin an duraklatabilirsin. Güncellemede var olan her şey korunur, yeni fiyatlar eklenir.
Tüm pazarda ara
Önce en pahalılar
Önce en ucuzlar
Önce en çok teklif
Ada göre
Değişim
Teklifler
{n} sonuç, {shown} gösteriliyor
Tüm pazarı yükle
Yüklemeye devam et
Şimdi güncelle
Pazarı sil
Tüm pazar, yazılmış bütün fiyatlarla birlikte önbellekten silinsin mi? Yeniden yüklemek saatler sürer.
Kapalı.
Hazır.
Duraklatıldı. Yer hatırlanıyor.
Hangi oyunların pazarı olduğu Steam'e soruluyor …
Envanterinin yüklenmesini bekliyor, sonra kendiliğinden devam eder. Hiçbir şey kaybolmaz.
Yaklaşık {total} eşyadan {done} (%{percent}), yaklaşık {left} kaldı
Steam düzgün yanıt vermiyor ({error}). Sonraki deneme: {when}.
Steam ara istiyor. {when} saatinde devam eder.
{games} oyundan {things} eşya
1 oyundan {things} eşya
Şu an: {game}, oyun {n} / {all}
Steam (tüm oyunların kartları, arka planları ve ifadeleri)
Tüm Steam pazarını önbellekte tut
Ne yüklensin:
her şey
yalnızca Steam'in kendisininkiler: kartlar, arka planlar, ifadeler
yalnızca oyun eşyaları
Otomatik güncelle
Güncelleme aralığı (gün):
İki soru arasındaki ara (saniye):
"Çok fazla istek" sonrası ara (dakika, her seferinde ikiye katlanır):
Yalnızca bu oyunlar (AppID):
Virgülle ayrılır, boş = hepsi. 753, Steam'in kendi eşyalarıdır.
Bu oyunları atla (AppID):
Eşya başına saklanacak önceki fiyat:
En fazla gösterilecek sonuç:
Fiyatları para birimime çevir
Fiyat geçmişleri
eşyaların eskiden kaç para olduğu ve envanterinin değeri. Yenile onları eski olarak işaretler, bir sonraki bakışta Steam'e yeniden sorulur; hiçbir şey kaybolmaz.
Steam pazarı
Steam pazarının her eşyası, fiyatı ve teklifleriyle. Yenile pazarı baştan dolaşır ve hiçbir şey silmez.
""",
    "ja": """
価格の推移
{n} 日
すべて
{n} 個売れた
Steam にもう一度聞く
最新 {last} · 最安 {low} · 最高 {high} · {sold} 個売れた · 1 か月前と比べて {month} · 1 年前と比べて {year}
これをマーケットで売った人はまだいません。
Steam に問い合わせ中 …
売れた数
{n} 個
まだ記録した日がありません。価格がわかると、インベントリの価値を 1 日 1 回書き留めます。
手数料を引いて {value} · {day} から {change}
価値の推移
マーケット全体
30 日
価格の古さ
保存されるもの
中身、価格、推移はキャッシュのデータベースに残ります。このページはそれを使ってすぐに開きます。インターネットがなくても大丈夫です。
推移を読み込む
価格の推移 {n} / {total} …
{n} 件の価格の推移を読み込みました。
これらの価格の推移はまだ新しいままです。
新しい価格が来るまで古い価格を（灰色で）表示する
インベントリの価値を 1 日 1 回書き留める
価格と一緒に推移も読み込む（アイテムごとに質問が 1 つ増えます）
推移をもう一度聞くまでの時間（時間）
アイテムごとに残す推移の日数（0 = すべて）
Steam マーケット全体
Steam マーケットのすべてのアイテムをキャッシュのデータベースに入れます: 名前、ゲーム、価格、出品数。約 460,000 個、初回はおよそ 7 時間、ダウンロード 500 MB、ディスク容量 110 MB です。ログインなしでゆっくり問い合わせ、インベントリの読み込み中は待ちます。いつでも一時停止できます。更新しても今あるデータはすべて残り、新しい価格が追加されます。
マーケット全体を検索
高い順
安い順
出品の多い順
名前順
変化
出品数
{n} 件ヒット、{shown} 件を表示
マーケット全体を読み込む
続きを読み込む
今すぐ更新
マーケットを削除
記録した価格も含めてマーケット全体をキャッシュから削除しますか？ 読み込み直すには何時間もかかります。
オフです。
準備完了。
一時停止中。場所は覚えています。
どのゲームにマーケットがあるか Steam に問い合わせ中 …
インベントリの読み込みが終わるのを待っています。その後、自動で続けます。何も失われません。
約 {total} 個中 {done} 個 ({percent} %)、残り約 {left}
Steam の応答が正しくありません ({error})。次の試行: {when}。
Steam が休憩を求めています。{when} に再開します。
{games} 本のゲームの {things} 個のアイテム
1 本のゲームの {things} 個のアイテム
現在: {game}、{all} 本中 {n} 本目
Steam（全ゲームのカード、背景、絵文字）
Steam マーケット全体をキャッシュに保つ
読み込むもの:
すべて
Steam のものだけ: カード、背景、絵文字
ゲームのアイテムだけ
自動で更新
更新間隔（日）:
質問と質問の間隔（秒）:
「リクエストが多すぎます」の後の休憩（分、毎回 2 倍）:
このゲームだけ (AppID):
カンマ区切り、空 = すべて。753 は Steam 自身のアイテムです。
このゲームを除く (AppID):
アイテムごとに残す以前の価格の数:
検索で表示する最大件数:
価格を自分の通貨に換算する
価格の推移
アイテムの以前の値段とインベントリの価値。更新すると古いものとして印が付き、次に見るとき Steam にもう一度聞きます。何も失われません。
Steam マーケット
Steam マーケットのすべてのアイテムと価格、出品数。更新するとマーケットをもう一度たどり、何も削除しません。
""",
    "zh-CN": """
价格走势
{n} 天
全部
售出 {n} 件
重新询问 Steam
最近 {last} · 最低 {low} · 最高 {high} · 售出 {sold} 件 · 与一个月前相比 {month} · 与一年前相比 {year}
从来没有人在市场上卖过这个。
正在询问 Steam …
售出
{n} 件
还没有记录任何一天。一旦知道价格，程序每天记录一次您的库存值多少钱。
扣除手续费后 {value} · 自 {day} 起 {change}
价值走势
整个市场
30 天
价格时间
保存的内容
内容、价格和走势都留在缓存数据库中。此页面会立即用它们打开，没有网络也可以。
加载走势
价格走势 {n} / {total} …
已加载 {n} 条价格走势。
这些价格走势都还是新的。
在有新价格之前继续显示旧价格（灰色）
每天记录一次库存的价值
与价格一起加载走势（每件物品多问一次）
多少小时后重新询问走势
每件物品保留的走势天数（0 = 全部）
整个 Steam 市场
把 Steam 市场的每件物品放进缓存数据库：名称、游戏、价格、出售数量。约 460,000 件，第一次大约需要 7 小时、500 MB 下载流量和 110 MB 磁盘空间。询问得很慢，而且不使用您的登录；您的库存加载时它会等待。随时可以暂停。更新时会保留已有的全部内容，并加入新的价格。
搜索整个市场
最贵的在前
最便宜的在前
出售最多的在前
按名称
变化
出售数量
找到 {n} 件，显示 {shown} 件
加载整个市场
继续加载
立即更新
删除市场
要从缓存中删除整个市场和所有记录的价格吗？重新加载需要几个小时。
已关闭。
就绪。
已暂停。位置已记住。
正在询问 Steam 哪些游戏有市场 …
正在等待您的库存加载完成，之后会自动继续。不会丢失任何内容。
约 {total} 件中的 {done} 件（{percent} %），还剩约 {left}
Steam 没有正常回答（{error}）。下次尝试：{when}。
Steam 要求休息一下。{when} 继续。
{games} 款游戏的 {things} 件物品
1 款游戏的 {things} 件物品
正在读取：{game}，第 {n} 款，共 {all} 款
Steam（所有游戏的卡牌、背景和表情）
在缓存中保存整个 Steam 市场
加载什么：
全部
仅 Steam 自己的：卡牌、背景、表情
仅游戏物品
自动更新
更新间隔（天）：
两次询问之间的间隔（秒）：
“请求过多”后的休息（分钟，每次加倍）：
仅这些游戏（AppID）：
用逗号分隔，空 = 全部。753 是 Steam 自己的物品。
跳过这些游戏（AppID）：
每件物品保留的以前价格数：
搜索最多显示的结果数：
把价格换算成我的货币
价格走势
物品以前的价格以及您的库存曾值多少。刷新会把它们标为旧的，下次查看时重新询问 Steam；不会丢失任何东西。
Steam 市场
Steam 市场的每件物品，带价格和出售数量。刷新会重新走一遍市场，不删除任何东西。
""",
    "zh-TW": """
價格走勢
{n} 天
全部
售出 {n} 件
重新詢問 Steam
最近 {last} · 最低 {low} · 最高 {high} · 售出 {sold} 件 · 與一個月前相比 {month} · 與一年前相比 {year}
從來沒有人在市集上賣過這個。
正在詢問 Steam …
售出
{n} 件
還沒有記錄任何一天。一旦知道價格，程式每天記錄一次您的物品庫值多少錢。
扣除手續費後 {value} · 自 {day} 起 {change}
價值走勢
整個市集
30 天
價格時間
保存的內容
內容、價格和走勢都留在快取資料庫中。此頁面會立即用它們開啟，沒有網路也可以。
載入走勢
價格走勢 {n} / {total} …
已載入 {n} 筆價格走勢。
這些價格走勢都還是新的。
在有新價格之前繼續顯示舊價格（灰色）
每天記錄一次物品庫的價值
與價格一起載入走勢（每件物品多問一次）
多少小時後重新詢問走勢
每件物品保留的走勢天數（0 = 全部）
整個 Steam 市集
把 Steam 市集的每件物品放進快取資料庫：名稱、遊戲、價格、上架數量。約 460,000 件，第一次大約需要 7 小時、500 MB 下載流量和 110 MB 磁碟空間。詢問得很慢，而且不使用您的登入；您的物品庫載入時它會等待。隨時可以暫停。更新時會保留已有的全部內容，並加入新的價格。
搜尋整個市集
最貴的在前
最便宜的在前
上架最多的在前
依名稱
變化
上架數量
找到 {n} 件，顯示 {shown} 件
載入整個市集
繼續載入
立即更新
刪除市集
要從快取中刪除整個市集和所有記錄的價格嗎？重新載入需要幾個小時。
已關閉。
就緒。
已暫停。位置已記住。
正在詢問 Steam 哪些遊戲有市集 …
正在等待您的物品庫載入完成，之後會自動繼續。不會遺失任何內容。
約 {total} 件中的 {done} 件（{percent} %），還剩約 {left}
Steam 沒有正常回答（{error}）。下次嘗試：{when}。
Steam 要求休息一下。{when} 繼續。
{games} 款遊戲的 {things} 件物品
1 款遊戲的 {things} 件物品
正在讀取：{game}，第 {n} 款，共 {all} 款
Steam（所有遊戲的卡片、背景和表情符號）
在快取中保存整個 Steam 市集
載入什麼：
全部
僅 Steam 自己的：卡片、背景、表情符號
僅遊戲物品
自動更新
更新間隔（天）：
兩次詢問之間的間隔（秒）：
「請求過多」後的休息（分鐘，每次加倍）：
僅這些遊戲（AppID）：
用逗號分隔，空 = 全部。753 是 Steam 自己的物品。
略過這些遊戲（AppID）：
每件物品保留的先前價格數：
搜尋最多顯示的結果數：
把價格換算成我的貨幣
價格走勢
物品以前的價格以及您的物品庫曾值多少。重新整理會把它們標為舊的，下次查看時重新詢問 Steam；不會遺失任何東西。
Steam 市集
Steam 市集的每件物品，帶價格和上架數量。重新整理會重新走一遍市集，不刪除任何東西。
""",
    "ko": """
가격 추이
{n}일
전체
{n}개 판매
Steam에 다시 묻기
최근 {last} · 최저 {low} · 최고 {high} · {sold}개 판매 · 한 달 전 대비 {month} · 1년 전 대비 {year}
장터에서 이것을 판 사람이 아직 없습니다.
Steam에 묻는 중 …
판매
{n}개
아직 기록한 날이 없습니다. 가격을 알게 되면 프로그램이 하루에 한 번 보관함의 가치를 적어 둡니다.
수수료 제외 {value} · {day}부터 {change}
가치 추이
장터 전체
30일
가격 시점
보관되는 것
내용, 가격, 추이는 캐시 데이터베이스에 남습니다. 이 페이지는 인터넷이 없어도 그것으로 바로 열립니다.
추이 불러오기
가격 추이 {n} / {total} …
가격 추이 {n}개를 불러왔습니다.
이 가격 추이는 모두 아직 최신입니다.
새 가격이 올 때까지 이전 가격을 (회색으로) 계속 표시
하루에 한 번 보관함의 가치를 적어 두기
가격과 함께 추이도 불러오기 (아이템마다 질문 하나 추가)
추이를 다시 묻는 간격(시간)
아이템마다 보관할 추이 일수 (0 = 전체)
Steam 장터 전체
Steam 장터의 모든 아이템을 캐시 데이터베이스에 넣습니다: 이름, 게임, 가격, 판매 등록 수. 약 460,000개, 처음에는 대략 7시간, 다운로드 500MB, 디스크 공간 110MB가 필요합니다. 로그인 없이 천천히 묻고, 보관함을 불러오는 동안에는 기다립니다. 언제든지 일시 중지할 수 있습니다. 업데이트해도 기존 내용은 모두 유지되고 새 가격이 추가됩니다.
장터 전체 검색
비싼 순
싼 순
등록 많은 순
이름순
변화
등록 수
{n}개 찾음, {shown}개 표시
장터 전체 불러오기
이어서 불러오기
지금 업데이트
장터 삭제
기록한 가격을 포함해 장터 전체를 캐시에서 삭제할까요? 다시 불러오려면 몇 시간이 걸립니다.
꺼져 있습니다.
준비됨.
일시 중지됨. 위치를 기억합니다.
어떤 게임에 장터가 있는지 Steam에 묻는 중 …
보관함을 다 불러올 때까지 기다린 뒤 자동으로 계속합니다. 사라지는 것은 없습니다.
약 {total}개 중 {done}개 ({percent} %), 약 {left} 남음
Steam이 제대로 응답하지 않습니다({error}). 다음 시도: {when}.
Steam이 휴식을 요청합니다. {when}에 계속합니다.
게임 {games}개의 아이템 {things}개
게임 1개의 아이템 {things}개
현재: {game}, 게임 {all}개 중 {n}번째
Steam(모든 게임의 카드, 배경, 이모티콘)
Steam 장터 전체를 캐시에 보관
불러올 것:
전부
Steam 자체 아이템만: 카드, 배경, 이모티콘
게임 아이템만
자동 업데이트
업데이트 간격(일):
질문 사이 간격(초):
"요청이 너무 많음" 이후 휴식(분, 매번 두 배):
이 게임만 (AppID):
쉼표로 구분, 비움 = 전체. 753은 Steam 자체 아이템입니다.
이 게임 제외 (AppID):
아이템마다 보관할 이전 가격 수:
검색에 표시할 최대 결과 수:
가격을 내 통화로 환산
가격 추이
아이템의 예전 가격과 보관함의 가치. 새로 고침은 오래된 것으로 표시만 하고 다음에 볼 때 Steam에 다시 묻습니다. 사라지는 것은 없습니다.
Steam 장터
Steam 장터의 모든 아이템과 가격, 등록 수. 새로 고침은 장터를 다시 훑으며 아무것도 삭제하지 않습니다.
""",
    "ar": """
سجل الأسعار
{n} يومًا
الكل
بيع {n}
اسأل Steam مجددًا
الأخير {last} · الأدنى {low} · الأعلى {high} · بيع {sold} · مقارنة بما قبل شهر {month} · مقارنة بما قبل سنة {year}
لم يبع أحد هذا في السوق قط.
جارٍ سؤال Steam …
المبيع
{n} قطعة
لم يُدوَّن أي يوم بعد. ما إن تُعرف الأسعار حتى يدوّن البرنامج مرة في اليوم قيمة مخزونك.
{value} بعد الرسوم · {change} منذ {day}
القيمة عبر الزمن
السوق كله
30 يومًا
عمر السعر
ما يُحفظ
يبقى المحتوى والأسعار والسجل في قاعدة بيانات الذاكرة المؤقتة. تُفتح هذه الصفحة بها فورًا، حتى دون إنترنت.
تحميل السجل
سجل الأسعار {n} من {total} …
تم تحميل {n} من سجلات الأسعار.
كل سجلات الأسعار هذه ما زالت حديثة.
الاستمرار في عرض الأسعار القديمة (بالرمادي) حتى تتوفر الجديدة
تدوين قيمة المخزون مرة في اليوم
تحميل السجل مع الأسعار (سؤال إضافي لكل عنصر)
السؤال عن السجل مجددًا بعد (ساعات)
أيام السجل المحفوظة لكل عنصر (0 = الكل)
سوق Steam كله
يضع كل عنصر في سوق Steam في قاعدة بيانات الذاكرة المؤقتة: الاسم واللعبة والسعر والعروض. نحو 460,000 عنصر، وفي المرة الأولى نحو 7 ساعات و500 ميغابايت من التنزيل و110 ميغابايت على القرص. يسأل ببطء ودون تسجيل دخولك، وينتظر أثناء تحميل مخزونك. يمكنك إيقافه مؤقتًا في أي وقت. عند التحديث يبقى كل ما هو موجود وتضاف الأسعار الجديدة.
البحث في السوق كله
الأغلى أولًا
الأرخص أولًا
الأكثر عروضًا أولًا
حسب الاسم
التغيّر
العروض
{n} نتيجة، يُعرض {shown}
تحميل السوق كله
متابعة التحميل
التحديث الآن
حذف السوق
هل تريد حذف السوق كله مع جميع الأسعار المدوّنة من الذاكرة المؤقتة؟ إعادة تحميله تستغرق ساعات.
متوقف.
جاهز.
متوقف مؤقتًا. الموضع محفوظ.
جارٍ سؤال Steam عن الألعاب التي لها سوق …
ينتظر حتى يكتمل تحميل مخزونك ثم يتابع من تلقاء نفسه. لا يضيع شيء.
{done} من نحو {total} عنصر ({percent} %)، بقي نحو {left}
لا يجيب Steam كما ينبغي ({error}). المحاولة التالية في {when}.
يطلب Steam استراحة. يستمر في {when}.
{things} عنصر من {games} لعبة
{things} عنصر من لعبة واحدة
الآن: {game}، اللعبة {n} من {all}
Steam (بطاقات وخلفيات ورموز كل الألعاب)
إبقاء سوق Steam كله في الذاكرة المؤقتة
ما يُحمَّل:
كل شيء
عناصر Steam نفسها فقط: البطاقات والخلفيات والرموز
عناصر الألعاب فقط
التحديث تلقائيًا
التحديث كل (أيام):
الفاصل بين سؤالين (ثوانٍ):
الاستراحة بعد «طلبات كثيرة جدًا» (دقائق، تتضاعف كل مرة):
هذه الألعاب فقط (AppID):
مفصولة بفواصل، فارغ = الكل. 753 هي عناصر Steam نفسها.
تجاوز هذه الألعاب (AppID):
الأسعار السابقة المحفوظة لكل عنصر:
أقصى عدد نتائج يعرضه البحث:
تحويل الأسعار إلى عملتي
سجلات الأسعار
كم كانت تكلفة العناصر وكم كانت قيمة مخزونك. التحديث يعلّمها كقديمة، وعند النظر التالي يُسأل Steam مجددًا؛ لا يضيع شيء.
سوق Steam
كل عنصر في سوق Steam مع السعر والعروض. التحديث يمر على السوق من جديد ولا يحذف شيئًا.
""",
    "hi": """
कीमत का इतिहास
{n} दिन
सब कुछ
{n} बिके
Steam से फिर पूछें
आखिरी {last} · सबसे कम {low} · सबसे ज़्यादा {high} · {sold} बिके · एक महीने पहले की तुलना में {month} · एक साल पहले की तुलना में {year}
इसे बाज़ार में कभी किसी ने नहीं बेचा।
Steam से पूछा जा रहा है …
बिके
{n} नग
अभी कोई दिन दर्ज नहीं है। कीमतें पता चलते ही प्रोग्राम दिन में एक बार लिखता है कि आपकी इन्वेंटरी कितने की है।
शुल्क के बाद {value} · {day} से {change}
समय के साथ मूल्य
पूरा बाज़ार
30 दिन
कीमत कब की
क्या रखा जाता है
सामग्री, कीमतें और इतिहास कैश डेटाबेस में रहते हैं। यह पेज उनके साथ तुरंत खुलता है, इंटरनेट के बिना भी।
इतिहास लोड करें
कीमत का इतिहास {total} में से {n} …
{n} कीमत-इतिहास लोड हुए।
ये सभी कीमत-इतिहास अभी ताज़ा हैं।
नई कीमतें आने तक पुरानी कीमतें (धूसर) दिखाते रहें
दिन में एक बार लिखें कि इन्वेंटरी कितने की है
कीमतों के साथ इतिहास भी लोड करें (हर वस्तु पर एक सवाल और)
इतिहास फिर पूछें इतने घंटे बाद
हर वस्तु के इतिहास के इतने दिन रखें (0 = सब कुछ)
पूरा Steam बाज़ार
Steam बाज़ार की हर वस्तु को कैश डेटाबेस में रखता है: नाम, गेम, कीमत, प्रस्ताव। लगभग 460,000 वस्तुएँ, पहली बार करीब 7 घंटे, 500 MB डाउनलोड और 110 MB डिस्क जगह। धीरे-धीरे और आपके लॉगिन के बिना पूछता है, और आपकी इन्वेंटरी लोड होते समय रुकता है। कभी भी रोका जा सकता है। अपडेट करने पर मौजूद सब कुछ बना रहता है और नई कीमतें जुड़ जाती हैं।
पूरे बाज़ार में खोजें
सबसे महँगे पहले
सबसे सस्ते पहले
सबसे ज़्यादा प्रस्ताव पहले
नाम से
बदलाव
प्रस्ताव
{n} नतीजे, {shown} दिखाए गए
पूरा बाज़ार लोड करें
लोड करना जारी रखें
अभी अपडेट करें
बाज़ार हटाएँ
दर्ज की गई सभी कीमतों सहित पूरा बाज़ार कैश से हटाएँ? फिर से लोड करने में घंटों लगते हैं।
बंद है।
तैयार।
रुका हुआ। जगह याद है।
Steam से पूछा जा रहा है कि किन गेम का बाज़ार है …
आपकी इन्वेंटरी लोड होने तक इंतज़ार करता है, फिर अपने आप आगे बढ़ता है। कुछ भी नहीं खोता।
लगभग {total} में से {done} वस्तुएँ ({percent} %), लगभग {left} बाकी
Steam ठीक से जवाब नहीं दे रहा ({error})। अगली कोशिश {when} बजे।
Steam थोड़ा विराम चाहता है। {when} बजे फिर शुरू होगा।
{games} गेम की {things} वस्तुएँ
1 गेम की {things} वस्तुएँ
अभी: {game}, गेम {n} / {all}
Steam (सभी गेम के कार्ड, बैकग्राउंड और इमोटिकॉन)
पूरा Steam बाज़ार कैश में रखें
क्या लोड करें:
सब कुछ
केवल Steam की अपनी: कार्ड, बैकग्राउंड, इमोटिकॉन
केवल गेम की वस्तुएँ
अपने आप अपडेट करें
अपडेट का अंतराल (दिन):
दो सवालों के बीच विराम (सेकंड):
"बहुत ज़्यादा अनुरोध" के बाद विराम (मिनट, हर बार दोगुना):
केवल ये गेम (AppID):
अल्पविराम से अलग, खाली = सभी। 753 Steam की अपनी वस्तुएँ हैं।
ये गेम छोड़ें (AppID):
हर वस्तु की इतनी पुरानी कीमतें रखें:
खोज में अधिकतम नतीजे:
कीमतें मेरी मुद्रा में बदलें
कीमत के इतिहास
वस्तुएँ पहले कितने की थीं और आपकी इन्वेंटरी कितने की थी। रीफ़्रेश उन्हें पुराना चिह्नित करता है, अगली बार देखने पर Steam से फिर पूछा जाता है; कुछ नहीं खोता।
Steam बाज़ार
Steam बाज़ार की हर वस्तु, कीमत और प्रस्तावों सहित। रीफ़्रेश बाज़ार को फिर से देखता है और कुछ नहीं हटाता।
""",
}

TEXTS = {lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _LINES.items()}
