"""Texts of the achievement extras (v4.0.8) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of :data:`KEYS`. ``flutter_preview/lib/core/ach_extras_texts.dart``
and the l10n tables of the Flutter app are generated from here (``packaging/ach_extras_l10n.py``).
"""
from __future__ import annotations

KEYS = """
xt_fast_btn xt_fast_title xt_fast_hint xt_col_open xt_col_progress xt_col_rarest xt_col_effort xt_col_level xt_col_hours
xt_level_very_easy xt_level_easy xt_level_medium xt_level_hard xt_level_very_hard
xt_read xt_stop xt_reading xt_read_done xt_read_nothing xt_err_private xt_err_throttled xt_err_network xt_no_key xt_count
xt_open_ach xt_guide_btn xt_guide_pick
xt_chart_title xt_chart_sum xt_chart_undated xt_chart_empty
xt_section_fast xt_section_guide xt_section_chart
xt_sort xt_sort_effort xt_sort_rarest xt_sort_open xt_sort_progress xt_sort_hours
xt_max_open xt_min_rate xt_min_progress xt_only_started xt_hide_excluded xt_hide_limited xt_free_games
xt_relative xt_overlap xt_rarity xt_rates_days xt_parallel xt_delay
xt_guide_site xt_site_steam xt_site_custom xt_guide_custom xt_guide_custom_hint xt_guide_words xt_guide_quotes
xt_guide_order xt_order_trend xt_order_toprated xt_order_mostrecent
xt_span xt_days xt_span_0 xt_group xt_group_day xt_group_week xt_group_month xt_group_year
xt_source xt_source_auto xt_source_web xt_source_local xt_log xt_total
cache_name_ach_extras_cache cache_desc_ach_extras_cache
""".split()

_LINES = {
    "en": """
Quickest 100 % …
Quickest 100 % in your library
Unfinished games, the ones with the least still in the way first. Effort is a number of points from the worldwide unlock rates of your open achievements: good for comparing games, not a number of hours. "≈" means it is not known yet which ones you have, so the common ones are assumed.
Open
Progress
Rarest open
Effort
Difficulty
Hours left
very easy
easy
medium
hard
very hard
Read data from Steam
Stop
{done} of {total} games read …
{asked} games read, {failed} without an answer.
Everything is up to date.
Steam does not hand out your achievements: check the API key, and set "Game details" to public in your Steam profile.
Steam asks for a break. Try again in a few minutes; what was read is kept.
Steam cannot be reached right now. What was read is kept.
Without an API key, unlock times only come from games this computer has files of.
{n} unfinished games in the list, {missing} not read yet.
Show achievements
Search a guide
Select an achievement first.
Achievements over time
{n} in this period, best day {day} with {best}. Days in a row: {streak} now, {longest} at most.
{n} have no date from Steam.
No unlock times read yet.
Quickest 100 %
Search a guide
Achievements over time
Sort by
Effort
Rarest open achievement
Number of open achievements
Progress
Hours left (if known)
At most this many open achievements (0 = any)
Hide games whose rarest open achievement is below (%)
Minimum progress (%)
Only games I have started
Leave out games from the exclusion list
Leave out games that do not count on the Steam profile
Include free games
Measure rates against the game's most common achievement (leaves out owners who never played)
Easy achievements that come along on the way to the hardest (%)
How strongly rare achievements count
Read worldwide rates again after (days)
Questions to Steam at the same time
Pause after every question (ms)
Search on
Steam guides
Own address
Own address
Starts with https:// and contains {{query}}, {{achievement}}, {{game}} or {{appid}}.
Extra search words
Search the achievement name in quotation marks
Order of the Steam guides
Popular now
Best rated
Newest
Period
{n} days
Everything
One bar per
Day
Week
Month
Year
Read unlock times from
Web API, otherwise Steam's files
Web API only
Steam's files only
Logarithmic height (one huge day does not flatten the others)
Running total
Unlock times and worldwide rates
worldwide unlock rates and when you unlocked each achievement, for "Quickest 100 %" and the chart. Fills when you press "Read data from Steam".
""",
    "de": """
Schnellste 100 % …
Schnellste 100 % in deiner Bibliothek
Unfertige Spiele, zuerst die mit dem kürzesten Restweg. Der Aufwand ist eine Punktzahl aus den weltweiten Freischalt-Quoten deiner offenen Achievements: gut zum Vergleichen, aber keine Stundenzahl. „≈“ heißt: Noch ist unbekannt, welche du schon hast, also werden die häufigen angenommen.
Offen
Fortschritt
Seltenstes offenes
Aufwand
Schwierigkeit
Reststunden
sehr leicht
leicht
mittel
schwer
sehr schwer
Daten von Steam lesen
Stopp
{done} von {total} Spielen gelesen …
{asked} Spiele gelesen, {failed} ohne Antwort.
Alles ist aktuell.
Steam gibt deine Achievements nicht heraus: Prüfe den API-Key und stelle „Spieldetails“ in deinem Steam-Profil auf öffentlich.
Steam bittet um eine Pause. Versuch es in ein paar Minuten noch einmal; das Gelesene bleibt erhalten.
Steam ist gerade nicht erreichbar. Das Gelesene bleibt erhalten.
Ohne API-Key gibt es Freischaltzeiten nur von Spielen, zu denen dieser PC Dateien hat.
{n} unfertige Spiele in der Liste, {missing} noch nicht gelesen.
Achievements zeigen
Anleitung suchen
Markiere zuerst ein Achievement.
Achievements im Zeitverlauf
{n} in diesem Zeitraum, bester Tag {day} mit {best}. Tage in Folge: jetzt {streak}, höchstens {longest}.
{n} haben bei Steam kein Datum.
Noch keine Freischaltzeiten gelesen.
Schnellste 100 %
Anleitung suchen
Achievements im Zeitverlauf
Sortieren nach
Aufwand
Seltenstes offenes Achievement
Anzahl offener Achievements
Fortschritt
Reststunden (falls bekannt)
Höchstens so viele offene Achievements (0 = egal)
Spiele ausblenden, deren seltenstes offenes Achievement unter diesem Wert liegt (%)
Mindestfortschritt (%)
Nur angefangene Spiele
Spiele der Ausschlussliste weglassen
Spiele weglassen, die im Steam-Profil nicht zählen
Kostenlose Spiele mitzählen
Quoten am häufigsten Achievement des Spiels messen (rechnet Besitzer heraus, die nie gespielt haben)
Leichte Achievements, die auf dem Weg zum schwersten mitkommen (%)
Wie stark seltene Achievements zählen
Weltweite Quoten neu lesen nach (Tagen)
Gleichzeitige Anfragen an Steam
Pause nach jeder Anfrage (ms)
Suchen bei
Steam-Guides
Eigene Adresse
Eigene Adresse
Beginnt mit https:// und enthält {{query}}, {{achievement}}, {{game}} oder {{appid}}.
Zusätzliche Suchwörter
Namen des Achievements in Anführungszeichen suchen
Reihenfolge der Steam-Guides
Gerade beliebt
Am besten bewertet
Neueste
Zeitraum
{n} Tage
Alles
Ein Balken pro
Tag
Woche
Monat
Jahr
Freischaltzeiten lesen aus
Web-API, sonst Steams Dateien
Nur Web-API
Nur Steams Dateien
Logarithmische Höhe (ein Riesentag drückt die anderen nicht platt)
Laufende Summe
Freischaltzeiten und weltweite Quoten
weltweite Freischalt-Quoten und wann du jedes Achievement freigeschaltet hast, für „Schnellste 100 %“ und das Diagramm. Füllt sich, wenn du „Daten von Steam lesen“ drückst.
""",
    "fr": """
100 % les plus rapides …
Les 100 % les plus rapides de ta bibliothèque
Jeux inachevés, d'abord ceux où il reste le moins à faire. L'effort est un nombre de points tiré des taux de déblocage mondiaux de tes succès restants : utile pour comparer, mais ce ne sont pas des heures. « ≈ » signifie qu'on ne sait pas encore lesquels tu possèdes ; les plus courants sont supposés acquis.
Restants
Progression
Plus rare restant
Effort
Difficulté
Heures restantes
très facile
facile
moyen
difficile
très difficile
Lire les données de Steam
Arrêter
{done} jeux lus sur {total} …
{asked} jeux lus, {failed} sans réponse.
Tout est à jour.
Steam ne transmet pas tes succès : vérifie la clé API et rends les « Détails du jeu » publics dans ton profil Steam.
Steam demande une pause. Réessaie dans quelques minutes ; ce qui a été lu est conservé.
Steam est injoignable pour le moment. Ce qui a été lu est conservé.
Sans clé API, les dates de déblocage ne viennent que des jeux dont ce PC possède les fichiers.
{n} jeux inachevés dans la liste, {missing} pas encore lus.
Afficher les succès
Chercher un guide
Sélectionne d'abord un succès.
Succès au fil du temps
{n} sur cette période, meilleur jour {day} avec {best}. Jours d'affilée : {streak} actuellement, {longest} au maximum.
{n} sont sans date chez Steam.
Aucune date de déblocage lue pour l'instant.
100 % les plus rapides
Chercher un guide
Succès au fil du temps
Trier par
Effort
Succès restant le plus rare
Nombre de succès restants
Progression
Heures restantes (si connues)
Nombre maximal de succès restants (0 = peu importe)
Masquer les jeux dont le succès restant le plus rare est sous (%)
Progression minimale (%)
Seulement les jeux commencés
Ignorer les jeux de la liste d'exclusion
Ignorer les jeux qui ne comptent pas sur le profil Steam
Inclure les jeux gratuits
Mesurer les taux par rapport au succès le plus courant du jeu (écarte ceux qui n'ont jamais joué)
Succès faciles obtenus en chemin vers le plus difficile (%)
Poids des succès rares
Relire les taux mondiaux après (jours)
Requêtes simultanées à Steam
Pause après chaque requête (ms)
Chercher sur
Guides Steam
Adresse personnalisée
Adresse personnalisée
Commence par https:// et contient {{query}}, {{achievement}}, {{game}} ou {{appid}}.
Mots de recherche supplémentaires
Chercher le nom du succès entre guillemets
Ordre des guides Steam
Populaires en ce moment
Les mieux notés
Les plus récents
Période
{n} jours
Tout
Une barre par
Jour
Semaine
Mois
Année
Lire les dates de déblocage depuis
API Web, sinon les fichiers de Steam
API Web uniquement
Fichiers de Steam uniquement
Hauteur logarithmique (un jour énorme n'écrase pas les autres)
Total cumulé
Dates de déblocage et taux mondiaux
taux de déblocage mondiaux et date de chacun de tes succès, pour « 100 % les plus rapides » et le graphique. Se remplit quand tu cliques sur « Lire les données de Steam ».
""",
    "es": """
100 % más rápidos …
Los 100 % más rápidos de tu biblioteca
Juegos sin terminar, primero aquellos a los que les falta menos. El esfuerzo es una puntuación basada en los porcentajes mundiales de desbloqueo de tus logros pendientes: sirve para comparar, no son horas. «≈» significa que aún no se sabe cuáles tienes, así que se suponen los más comunes.
Pendientes
Progreso
Pendiente más raro
Esfuerzo
Dificultad
Horas restantes
muy fácil
fácil
medio
difícil
muy difícil
Leer datos de Steam
Detener
{done} de {total} juegos leídos …
{asked} juegos leídos, {failed} sin respuesta.
Todo está al día.
Steam no entrega tus logros: revisa la clave API y pon los «Detalles del juego» en público en tu perfil de Steam.
Steam pide una pausa. Inténtalo de nuevo en unos minutos; lo leído se conserva.
Ahora no se puede contactar con Steam. Lo leído se conserva.
Sin clave API, las fechas de desbloqueo solo salen de los juegos de los que este PC tiene archivos.
{n} juegos sin terminar en la lista, {missing} aún sin leer.
Mostrar logros
Buscar una guía
Selecciona primero un logro.
Logros a lo largo del tiempo
{n} en este periodo, mejor día {day} con {best}. Días seguidos: {streak} ahora, {longest} como máximo.
{n} no tienen fecha en Steam.
Aún no se han leído fechas de desbloqueo.
100 % más rápidos
Buscar una guía
Logros a lo largo del tiempo
Ordenar por
Esfuerzo
Logro pendiente más raro
Número de logros pendientes
Progreso
Horas restantes (si se conocen)
Como máximo estos logros pendientes (0 = da igual)
Ocultar juegos cuyo logro pendiente más raro esté por debajo de (%)
Progreso mínimo (%)
Solo juegos empezados
Omitir juegos de la lista de exclusión
Omitir juegos que no cuentan en el perfil de Steam
Incluir juegos gratuitos
Medir los porcentajes respecto al logro más común del juego (descarta a quienes nunca jugaron)
Logros fáciles que caen de camino al más difícil (%)
Cuánto pesan los logros raros
Volver a leer los porcentajes mundiales tras (días)
Consultas simultáneas a Steam
Pausa después de cada consulta (ms)
Buscar en
Guías de Steam
Dirección propia
Dirección propia
Empieza por https:// y contiene {{query}}, {{achievement}}, {{game}} o {{appid}}.
Palabras de búsqueda adicionales
Buscar el nombre del logro entre comillas
Orden de las guías de Steam
Populares ahora
Mejor valoradas
Más recientes
Periodo
{n} días
Todo
Una barra por
Día
Semana
Mes
Año
Leer las fechas de desbloqueo de
Web API; si no, los archivos de Steam
Solo Web API
Solo los archivos de Steam
Altura logarítmica (un día enorme no aplasta a los demás)
Total acumulado
Fechas de desbloqueo y porcentajes mundiales
porcentajes mundiales de desbloqueo y cuándo conseguiste cada logro, para «100 % más rápidos» y el gráfico. Se llena al pulsar «Leer datos de Steam».
""",
    "it": """
100 % più rapidi …
I 100 % più rapidi della tua libreria
Giochi incompleti, prima quelli a cui manca meno. Lo sforzo è un punteggio ricavato dalle percentuali di sblocco mondiali dei tuoi achievement mancanti: serve per confrontare, non indica ore. «≈» significa che non si sa ancora quali possiedi, quindi si presumono i più comuni.
Mancanti
Progresso
Più raro mancante
Sforzo
Difficoltà
Ore rimanenti
molto facile
facile
medio
difficile
molto difficile
Leggi i dati da Steam
Ferma
{done} giochi letti su {total} …
{asked} giochi letti, {failed} senza risposta.
È tutto aggiornato.
Steam non fornisce i tuoi achievement: controlla la chiave API e rendi pubblici i «Dettagli di gioco» nel tuo profilo Steam.
Steam chiede una pausa. Riprova tra qualche minuto; quanto letto viene conservato.
Steam non è raggiungibile al momento. Quanto letto viene conservato.
Senza chiave API le date di sblocco arrivano solo dai giochi di cui questo PC ha i file.
{n} giochi incompleti nell'elenco, {missing} non ancora letti.
Mostra gli achievement
Cerca una guida
Seleziona prima un achievement.
Achievement nel tempo
{n} in questo periodo, giorno migliore {day} con {best}. Giorni di fila: {streak} ora, {longest} al massimo.
{n} non hanno una data su Steam.
Nessuna data di sblocco ancora letta.
100 % più rapidi
Cerca una guida
Achievement nel tempo
Ordina per
Sforzo
Achievement mancante più raro
Numero di achievement mancanti
Progresso
Ore rimanenti (se note)
Al massimo tanti achievement mancanti (0 = qualsiasi)
Nascondi i giochi il cui achievement mancante più raro è sotto (%)
Progresso minimo (%)
Solo giochi iniziati
Ignora i giochi della lista di esclusione
Ignora i giochi che non contano nel profilo Steam
Includi i giochi gratuiti
Misura le percentuali rispetto all'achievement più comune del gioco (esclude chi non ha mai giocato)
Achievement facili che arrivano lungo la strada verso il più difficile (%)
Quanto pesano gli achievement rari
Rileggi le percentuali mondiali dopo (giorni)
Richieste contemporanee a Steam
Pausa dopo ogni richiesta (ms)
Cerca su
Guide di Steam
Indirizzo personalizzato
Indirizzo personalizzato
Inizia con https:// e contiene {{query}}, {{achievement}}, {{game}} o {{appid}}.
Parole di ricerca aggiuntive
Cerca il nome dell'achievement tra virgolette
Ordine delle guide di Steam
Popolari ora
Più votate
Più recenti
Periodo
{n} giorni
Tutto
Una barra per
Giorno
Settimana
Mese
Anno
Leggi le date di sblocco da
Web API, altrimenti i file di Steam
Solo Web API
Solo i file di Steam
Altezza logaritmica (un giorno enorme non schiaccia gli altri)
Totale progressivo
Date di sblocco e percentuali mondiali
percentuali di sblocco mondiali e quando hai ottenuto ogni achievement, per «100 % più rapidi» e il grafico. Si riempie quando premi «Leggi i dati da Steam».
""",
    "pt-BR": """
100 % mais rápidos …
Os 100 % mais rápidos da sua biblioteca
Jogos inacabados, primeiro os que têm menos pela frente. O esforço é uma pontuação baseada nas taxas mundiais de desbloqueio das suas conquistas pendentes: serve para comparar, não são horas. “≈” significa que ainda não se sabe quais você já tem, então as mais comuns são presumidas.
Pendentes
Progresso
Pendente mais rara
Esforço
Dificuldade
Horas restantes
muito fácil
fácil
médio
difícil
muito difícil
Ler dados da Steam
Parar
{done} de {total} jogos lidos …
{asked} jogos lidos, {failed} sem resposta.
Tudo está atualizado.
A Steam não informa suas conquistas: confira a chave de API e deixe “Detalhes do jogo” como público no seu perfil Steam.
A Steam pede uma pausa. Tente de novo em alguns minutos; o que foi lido fica guardado.
A Steam não está acessível agora. O que foi lido fica guardado.
Sem chave de API, as datas de desbloqueio só vêm dos jogos cujos arquivos estão neste PC.
{n} jogos inacabados na lista, {missing} ainda não lidos.
Mostrar conquistas
Procurar um guia
Selecione uma conquista primeiro.
Conquistas ao longo do tempo
{n} neste período, melhor dia {day} com {best}. Dias seguidos: {streak} agora, {longest} no máximo.
{n} não têm data na Steam.
Nenhuma data de desbloqueio lida ainda.
100 % mais rápidos
Procurar um guia
Conquistas ao longo do tempo
Ordenar por
Esforço
Conquista pendente mais rara
Número de conquistas pendentes
Progresso
Horas restantes (se conhecidas)
No máximo estas conquistas pendentes (0 = tanto faz)
Ocultar jogos cuja conquista pendente mais rara esteja abaixo de (%)
Progresso mínimo (%)
Só jogos que comecei
Ignorar jogos da lista de exclusão
Ignorar jogos que não contam no perfil Steam
Incluir jogos gratuitos
Medir as taxas pela conquista mais comum do jogo (desconta quem nunca jogou)
Conquistas fáceis que vêm no caminho até a mais difícil (%)
Quanto pesam as conquistas raras
Ler as taxas mundiais de novo após (dias)
Consultas simultâneas à Steam
Pausa após cada consulta (ms)
Procurar em
Guias da Steam
Endereço próprio
Endereço próprio
Começa com https:// e contém {{query}}, {{achievement}}, {{game}} ou {{appid}}.
Palavras de busca adicionais
Procurar o nome da conquista entre aspas
Ordem dos guias da Steam
Populares agora
Mais bem avaliados
Mais recentes
Período
{n} dias
Tudo
Uma barra por
Dia
Semana
Mês
Ano
Ler datas de desbloqueio de
Web API, senão os arquivos da Steam
Só a Web API
Só os arquivos da Steam
Altura logarítmica (um dia enorme não achata os outros)
Total acumulado
Datas de desbloqueio e taxas mundiais
taxas mundiais de desbloqueio e quando você desbloqueou cada conquista, para “100 % mais rápidos” e o gráfico. É preenchido quando você clica em “Ler dados da Steam”.
""",
    "nl": """
Snelste 100 % …
Snelste 100 % in je bibliotheek
Onvoltooide spellen, die met de kortste resterende weg eerst. Inspanning is een puntental op basis van de wereldwijde ontgrendelpercentages van je open achievements: handig om te vergelijken, maar geen aantal uren. "≈" betekent dat nog niet bekend is welke je hebt; de gangbare worden dan aangenomen.
Open
Voortgang
Zeldzaamste open
Inspanning
Moeilijkheid
Resterende uren
heel makkelijk
makkelijk
gemiddeld
moeilijk
heel moeilijk
Gegevens van Steam lezen
Stoppen
{done} van {total} spellen gelezen …
{asked} spellen gelezen, {failed} zonder antwoord.
Alles is actueel.
Steam geeft je achievements niet vrij: controleer de API-sleutel en zet "Speldetails" in je Steam-profiel op openbaar.
Steam vraagt om een pauze. Probeer het over een paar minuten opnieuw; wat gelezen is, blijft bewaard.
Steam is nu niet bereikbaar. Wat gelezen is, blijft bewaard.
Zonder API-sleutel komen ontgrendeltijden alleen van spellen waarvan deze pc bestanden heeft.
{n} onvoltooide spellen in de lijst, {missing} nog niet gelezen.
Achievements tonen
Gids zoeken
Selecteer eerst een achievement.
Achievements door de tijd
{n} in deze periode, beste dag {day} met {best}. Dagen op rij: nu {streak}, hoogstens {longest}.
{n} hebben geen datum bij Steam.
Nog geen ontgrendeltijden gelezen.
Snelste 100 %
Gids zoeken
Achievements door de tijd
Sorteren op
Inspanning
Zeldzaamste open achievement
Aantal open achievements
Voortgang
Resterende uren (indien bekend)
Hoogstens zoveel open achievements (0 = maakt niet uit)
Spellen verbergen waarvan het zeldzaamste open achievement lager is dan (%)
Minimale voortgang (%)
Alleen spellen waaraan ik begonnen ben
Spellen van de uitsluitlijst weglaten
Spellen weglaten die niet meetellen op het Steam-profiel
Gratis spellen meenemen
Percentages meten aan het meest gehaalde achievement van het spel (laat eigenaren weg die nooit speelden)
Makkelijke achievements die onderweg naar het moeilijkste meekomen (%)
Hoe zwaar zeldzame achievements tellen
Wereldwijde percentages opnieuw lezen na (dagen)
Gelijktijdige vragen aan Steam
Pauze na elke vraag (ms)
Zoeken op
Steam-gidsen
Eigen adres
Eigen adres
Begint met https:// en bevat {{query}}, {{achievement}}, {{game}} of {{appid}}.
Extra zoekwoorden
De naam van het achievement tussen aanhalingstekens zoeken
Volgorde van de Steam-gidsen
Nu populair
Best beoordeeld
Nieuwste
Periode
{n} dagen
Alles
Eén balk per
Dag
Week
Maand
Jaar
Ontgrendeltijden lezen uit
Web-API, anders de bestanden van Steam
Alleen web-API
Alleen de bestanden van Steam
Logaritmische hoogte (één enorme dag drukt de andere niet plat)
Lopend totaal
Ontgrendeltijden en wereldwijde percentages
wereldwijde ontgrendelpercentages en wanneer je elk achievement hebt gehaald, voor "Snelste 100 %" en de grafiek. Vult zich als je op "Gegevens van Steam lezen" drukt.
""",
    "pl": """
Najszybsze 100 % …
Najszybsze 100 % w twojej bibliotece
Nieukończone gry, najpierw te, którym brakuje najmniej. Wysiłek to liczba punktów wyliczona ze światowych wskaźników odblokowania brakujących osiągnięć: dobra do porównań, ale to nie godziny. „≈” oznacza, że nie wiadomo jeszcze, które osiągnięcia masz, więc zakładane są te najczęstsze.
Brakujące
Postęp
Najrzadsze brakujące
Wysiłek
Trudność
Pozostałe godziny
bardzo łatwe
łatwe
średnie
trudne
bardzo trudne
Wczytaj dane ze Steam
Zatrzymaj
Wczytano gry: {done} z {total} …
Wczytane gry: {asked}, bez odpowiedzi: {failed}.
Wszystko jest aktualne.
Steam nie udostępnia twoich osiągnięć: sprawdź klucz API i ustaw „Szczegóły gry” w profilu Steam jako publiczne.
Steam prosi o przerwę. Spróbuj ponownie za kilka minut; wczytane dane zostają.
Steam jest teraz nieosiągalny. Wczytane dane zostają.
Bez klucza API daty odblokowania pochodzą tylko z gier, których pliki są na tym komputerze.
Nieukończone gry na liście: {n}, jeszcze niewczytane: {missing}.
Pokaż osiągnięcia
Szukaj poradnika
Najpierw zaznacz osiągnięcie.
Osiągnięcia w czasie
{n} w tym okresie, najlepszy dzień {day}: {best}. Dni z rzędu: teraz {streak}, najwięcej {longest}.
Bez daty w Steam: {n}.
Nie wczytano jeszcze dat odblokowania.
Najszybsze 100 %
Szukaj poradnika
Osiągnięcia w czasie
Sortuj według
Wysiłek
Najrzadsze brakujące osiągnięcie
Liczba brakujących osiągnięć
Postęp
Pozostałe godziny (jeśli znane)
Najwyżej tyle brakujących osiągnięć (0 = dowolnie)
Ukryj gry, których najrzadsze brakujące osiągnięcie jest poniżej (%)
Minimalny postęp (%)
Tylko rozpoczęte gry
Pomiń gry z listy wykluczeń
Pomiń gry, które nie liczą się w profilu Steam
Uwzględnij darmowe gry
Mierz wskaźniki względem najczęstszego osiągnięcia gry (pomija właścicieli, którzy nigdy nie grali)
Łatwe osiągnięcia zdobywane po drodze do najtrudniejszego (%)
Jak mocno liczą się rzadkie osiągnięcia
Wczytaj światowe wskaźniki ponownie po (dniach)
Jednoczesne zapytania do Steam
Przerwa po każdym zapytaniu (ms)
Szukaj w
Poradniki Steam
Własny adres
Własny adres
Zaczyna się od https:// i zawiera {{query}}, {{achievement}}, {{game}} lub {{appid}}.
Dodatkowe słowa wyszukiwania
Szukaj nazwy osiągnięcia w cudzysłowie
Kolejność poradników Steam
Teraz popularne
Najlepiej oceniane
Najnowsze
Okres
{n} dni
Wszystko
Jeden słupek na
Dzień
Tydzień
Miesiąc
Rok
Skąd czytać daty odblokowania
Web API, w razie braku pliki Steam
Tylko Web API
Tylko pliki Steam
Wysokość logarytmiczna (jeden ogromny dzień nie spłaszcza pozostałych)
Suma narastająca
Daty odblokowania i światowe wskaźniki
światowe wskaźniki odblokowania i daty twoich osiągnięć, dla „Najszybsze 100 %” i wykresu. Wypełnia się po naciśnięciu „Wczytaj dane ze Steam”.
""",
    "ru": """
Самые быстрые 100 % …
Самые быстрые 100 % в вашей библиотеке
Незавершённые игры: сначала те, где осталось меньше всего. Усилие — это баллы, рассчитанные по мировым процентам получения ваших оставшихся достижений: удобно для сравнения, но это не часы. «≈» означает, что пока неизвестно, какие достижения у вас есть, поэтому предполагаются самые частые.
Осталось
Прогресс
Самое редкое из оставшихся
Усилие
Сложность
Осталось часов
очень легко
легко
средне
сложно
очень сложно
Прочитать данные из Steam
Стоп
Прочитано игр: {done} из {total} …
Прочитано игр: {asked}, без ответа: {failed}.
Всё актуально.
Steam не отдаёт ваши достижения: проверьте ключ API и сделайте «Доступ к игровой информации» в профиле Steam открытым.
Steam просит паузу. Повторите через несколько минут; прочитанное сохранится.
Steam сейчас недоступен. Прочитанное сохранится.
Без ключа API даты получения берутся только из игр, файлы которых есть на этом компьютере.
Незавершённых игр в списке: {n}, ещё не прочитано: {missing}.
Показать достижения
Найти руководство
Сначала выберите достижение.
Достижения по времени
{n} за этот период, лучший день {day}: {best}. Дней подряд: сейчас {streak}, максимум {longest}.
Без даты в Steam: {n}.
Даты получения ещё не прочитаны.
Самые быстрые 100 %
Найти руководство
Достижения по времени
Сортировать по
Усилие
Самое редкое оставшееся достижение
Число оставшихся достижений
Прогресс
Осталось часов (если известно)
Не больше стольких оставшихся достижений (0 = любое число)
Скрыть игры, где самое редкое оставшееся достижение ниже (%)
Минимальный прогресс (%)
Только начатые игры
Пропускать игры из списка исключений
Пропускать игры, которые не учитываются в профиле Steam
Учитывать бесплатные игры
Считать проценты относительно самого частого достижения игры (без владельцев, которые не играли)
Лёгкие достижения, получаемые по пути к самому сложному (%)
Насколько сильно учитываются редкие достижения
Перечитывать мировые проценты через (дней)
Одновременных запросов к Steam
Пауза после каждого запроса (мс)
Искать в
Руководства Steam
Свой адрес
Свой адрес
Начинается с https:// и содержит {{query}}, {{achievement}}, {{game}} или {{appid}}.
Дополнительные слова для поиска
Искать название достижения в кавычках
Порядок руководств Steam
Популярные сейчас
С лучшей оценкой
Новые
Период
{n} дн.
Всё
Один столбец на
День
Неделя
Месяц
Год
Откуда читать даты получения
Web API, иначе файлы Steam
Только Web API
Только файлы Steam
Логарифмическая высота (один огромный день не сплющит остальные)
Нарастающий итог
Даты получения и мировые проценты
мировые проценты получения и даты ваших достижений, для «Самые быстрые 100 %» и диаграммы. Заполняется по кнопке «Прочитать данные из Steam».
""",
    "uk": """
Найшвидші 100 % …
Найшвидші 100 % у вашій бібліотеці
Незавершені ігри: спершу ті, де лишилося найменше. Зусилля — це бали, обчислені за світовими відсотками отримання ваших решти досягнень: зручно для порівняння, але це не години. «≈» означає, що поки невідомо, які досягнення ви маєте, тож припускаються найчастіші.
Лишилося
Прогрес
Найрідкісніше з решти
Зусилля
Складність
Лишилося годин
дуже легко
легко
середньо
складно
дуже складно
Прочитати дані зі Steam
Стоп
Прочитано ігор: {done} з {total} …
Прочитано ігор: {asked}, без відповіді: {failed}.
Усе актуально.
Steam не віддає ваші досягнення: перевірте ключ API і зробіть «Відомості про гру» у профілі Steam загальнодоступними.
Steam просить паузу. Спробуйте за кілька хвилин; прочитане збережеться.
Steam зараз недоступний. Прочитане збережеться.
Без ключа API дати отримання беруться лише з ігор, файли яких є на цьому комп'ютері.
Незавершених ігор у списку: {n}, ще не прочитано: {missing}.
Показати досягнення
Знайти посібник
Спершу виберіть досягнення.
Досягнення в часі
{n} за цей період, найкращий день {day}: {best}. Днів поспіль: зараз {streak}, найбільше {longest}.
Без дати у Steam: {n}.
Дати отримання ще не прочитано.
Найшвидші 100 %
Знайти посібник
Досягнення в часі
Сортувати за
Зусилля
Найрідкісніше з решти досягнень
Кількість решти досягнень
Прогрес
Лишилося годин (якщо відомо)
Не більше стількох решти досягнень (0 = будь-яка кількість)
Сховати ігри, де найрідкісніше з решти досягнень нижче (%)
Мінімальний прогрес (%)
Лише розпочаті ігри
Пропускати ігри зі списку винятків
Пропускати ігри, які не враховуються у профілі Steam
Враховувати безкоштовні ігри
Рахувати відсотки відносно найчастішого досягнення гри (без власників, які не грали)
Легкі досягнення, що трапляються дорогою до найскладнішого (%)
Наскільки сильно враховуються рідкісні досягнення
Перечитувати світові відсотки через (днів)
Одночасних запитів до Steam
Пауза після кожного запиту (мс)
Шукати в
Посібники Steam
Власна адреса
Власна адреса
Починається з https:// і містить {{query}}, {{achievement}}, {{game}} або {{appid}}.
Додаткові слова для пошуку
Шукати назву досягнення в лапках
Порядок посібників Steam
Популярні зараз
З найкращою оцінкою
Найновіші
Період
{n} дн.
Усе
Один стовпчик на
День
Тиждень
Місяць
Рік
Звідки читати дати отримання
Web API, інакше файли Steam
Лише Web API
Лише файли Steam
Логарифмічна висота (один величезний день не сплющить решту)
Наростаючий підсумок
Дати отримання та світові відсотки
світові відсотки отримання та дати ваших досягнень, для «Найшвидші 100 %» і діаграми. Заповнюється кнопкою «Прочитати дані зі Steam».
""",
    "tr": """
En hızlı %100 …
Kütüphanendeki en hızlı %100
Bitmemiş oyunlar, en az işi kalanlar önce. Çaba, kalan başarımlarının dünya geneli açılma oranlarından hesaplanan bir puandır: karşılaştırmak için iyidir ama saat değildir. "≈", hangilerine sahip olduğunun henüz bilinmediğini ve en yaygın olanların varsayıldığını gösterir.
Kalan
İlerleme
Kalan en nadir
Çaba
Zorluk
Kalan saat
çok kolay
kolay
orta
zor
çok zor
Steam'den verileri oku
Durdur
{total} oyundan {done} tanesi okundu …
{asked} oyun okundu, {failed} oyundan yanıt yok.
Her şey güncel.
Steam başarımlarını vermiyor: API anahtarını kontrol et ve Steam profilinde "Oyun ayrıntıları"nı herkese açık yap.
Steam bir mola istiyor. Birkaç dakika sonra yeniden dene; okunanlar saklanır.
Steam'e şu anda ulaşılamıyor. Okunanlar saklanır.
API anahtarı olmadan açılma zamanları yalnızca bu bilgisayarda dosyası olan oyunlardan gelir.
Listede {n} bitmemiş oyun var, {missing} tanesi henüz okunmadı.
Başarımları göster
Rehber ara
Önce bir başarım seç.
Zaman içinde başarımlar
Bu dönemde {n}, en iyi gün {day}: {best}. Art arda gün: şimdi {streak}, en çok {longest}.
{n} başarımın Steam'de tarihi yok.
Henüz açılma zamanı okunmadı.
En hızlı %100
Rehber ara
Zaman içinde başarımlar
Sıralama
Çaba
Kalan en nadir başarım
Kalan başarım sayısı
İlerleme
Kalan saat (biliniyorsa)
En fazla bu kadar kalan başarım (0 = fark etmez)
Kalan en nadir başarımı şunun altında olan oyunları gizle (%)
En az ilerleme (%)
Yalnızca başladığım oyunlar
Hariç tutma listesindeki oyunları atla
Steam profilinde sayılmayan oyunları atla
Ücretsiz oyunları dahil et
Oranları oyunun en yaygın başarımına göre ölç (hiç oynamamış sahipleri çıkarır)
En zor başarıma giderken yolda gelen kolay başarımlar (%)
Nadir başarımların ağırlığı
Dünya geneli oranları şu kadar gün sonra yeniden oku
Steam'e aynı anda gönderilen istekler
Her istekten sonra ara (ms)
Arama yeri
Steam rehberleri
Kendi adresin
Kendi adresin
https:// ile başlar ve {{query}}, {{achievement}}, {{game}} veya {{appid}} içerir.
Ek arama kelimeleri
Başarım adını tırnak içinde ara
Steam rehberlerinin sırası
Şu an popüler
En yüksek puanlı
En yeni
Dönem
{n} gün
Tümü
Her çubuk
Gün
Hafta
Ay
Yıl
Açılma zamanlarının kaynağı
Web API, yoksa Steam dosyaları
Yalnızca Web API
Yalnızca Steam dosyaları
Logaritmik yükseklik (tek bir dev gün diğerlerini ezmez)
Birikimli toplam
Açılma zamanları ve dünya geneli oranlar
dünya geneli açılma oranları ve her başarımı ne zaman açtığın, "En hızlı %100" ve grafik için. "Steam'den verileri oku" düğmesine basınca dolar.
""",
    "ja": """
最短で100 % …
ライブラリで最短の100 %
未完了のゲームを、残りが少ない順に表示します。労力は、残っている実績の世界の解除率から計算したポイントです。ゲーム同士の比較用で、時間ではありません。「≈」は、どの実績を持っているかまだ分からないため、よくあるものを解除済みと仮定していることを示します。
残り
進行状況
残りで最もレア
労力
難易度
残り時間
とても簡単
簡単
普通
難しい
とても難しい
Steamからデータを読み込む
停止
{total}本中{done}本を読み込みました …
{asked}本を読み込みました。{failed}本は応答がありません。
すべて最新です。
Steamが実績を返しません。APIキーを確認し、Steamプロフィールの「ゲームの詳細」を公開にしてください。
Steamが休止を求めています。数分後にもう一度お試しください。読み込んだ内容は保持されます。
現在Steamに接続できません。読み込んだ内容は保持されます。
APIキーがない場合、解除日時はこのPCにファイルがあるゲームからのみ取得できます。
リストに未完了のゲームが{n}本、未読み込みが{missing}本あります。
実績を表示
ガイドを検索
先に実績を選択してください。
実績の推移
この期間に{n}個、最高の日は{day}で{best}個。連続日数：現在{streak}日、最長{longest}日。
{n}個はSteamに日付がありません。
解除日時はまだ読み込まれていません。
最短で100 %
ガイドを検索
実績の推移
並べ替え
労力
残りで最もレアな実績
残っている実績の数
進行状況
残り時間（分かる場合）
残っている実績の上限（0 = 制限なし）
残りで最もレアな実績がこれ未満のゲームを隠す（%）
最低の進行状況（%）
始めたゲームのみ
除外リストのゲームを省く
Steamプロフィールに数えられないゲームを省く
無料ゲームを含める
ゲーム内で最も多く解除された実績を基準に率を測る（遊んでいない所有者を除く）
最も難しい実績までの途中で取れる簡単な実績（%）
レアな実績の重み
世界の解除率を再読み込みするまでの日数
Steamへの同時リクエスト数
リクエストごとの間隔（ms）
検索先
Steamガイド
独自のアドレス
独自のアドレス
https:// で始まり、{{query}}、{{achievement}}、{{game}}、{{appid}} のいずれかを含みます。
追加の検索語
実績名を引用符で囲んで検索
Steamガイドの並び順
今人気
高評価
新着
期間
{n}日
すべて
棒1本の単位
日
週
月
年
解除日時の取得元
Web API、なければSteamのファイル
Web APIのみ
Steamのファイルのみ
対数の高さ（極端に多い日があっても他がつぶれません）
累計
解除日時と世界の解除率
世界の解除率と各実績を解除した日時。「最短で100 %」とグラフに使います。「Steamからデータを読み込む」を押すと入ります。
""",
    "zh-CN": """
最快 100 % …
你的库中最快的 100 %
未完成的游戏，剩余最少的排在最前。工作量是根据你剩余成就的全球解锁率算出的分数：适合比较游戏，但不是小时数。“≈”表示尚不清楚你已有哪些成就，因此假定为最常见的那些。
剩余
进度
剩余中最稀有
工作量
难度
剩余小时
非常简单
简单
中等
困难
非常困难
从 Steam 读取数据
停止
已读取 {done} / {total} 个游戏 …
已读取 {asked} 个游戏，{failed} 个没有响应。
一切都是最新的。
Steam 不提供你的成就：请检查 API 密钥，并在 Steam 个人资料中将“游戏详情”设为公开。
Steam 要求暂停。请几分钟后重试；已读取的内容会保留。
目前无法连接 Steam。已读取的内容会保留。
没有 API 密钥时，解锁时间只能来自这台电脑上有文件的游戏。
列表中有 {n} 个未完成的游戏，{missing} 个尚未读取。
显示成就
搜索指南
请先选择一个成就。
成就时间走势
此期间 {n} 个，最佳日 {day} 有 {best} 个。连续天数：目前 {streak}，最长 {longest}。
{n} 个在 Steam 上没有日期。
尚未读取解锁时间。
最快 100 %
搜索指南
成就时间走势
排序方式
工作量
剩余中最稀有的成就
剩余成就数量
进度
剩余小时（如已知）
剩余成就最多为（0 = 不限）
隐藏剩余中最稀有成就低于此值的游戏（%）
最低进度（%）
仅已开始的游戏
忽略排除列表中的游戏
忽略不计入 Steam 个人资料的游戏
包含免费游戏
以游戏中最常见的成就为基准衡量解锁率（排除从未玩过的拥有者）
在取得最难成就途中顺带获得的简单成就（%）
稀有成就的权重
多少天后重新读取全球解锁率
同时向 Steam 发出的请求数
每次请求后的间隔（毫秒）
搜索位置
Steam 指南
自定义地址
自定义地址
以 https:// 开头，并包含 {{query}}、{{achievement}}、{{game}} 或 {{appid}}。
附加搜索词
用引号搜索成就名称
Steam 指南的顺序
当前热门
评分最高
最新
时间段
{n} 天
全部
每根柱子代表
日
周
月
年
解锁时间来源
Web API，否则用 Steam 的文件
仅 Web API
仅 Steam 的文件
对数高度（某天特别多也不会压扁其他天）
累计总数
解锁时间和全球解锁率
全球解锁率以及你解锁每个成就的时间，用于“最快 100 %”和图表。点击“从 Steam 读取数据”后填充。
""",
    "zh-TW": """
最快 100 % …
你的收藏庫中最快的 100 %
未完成的遊戲，剩餘最少的排在最前。工作量是依你剩餘成就的全球解鎖率算出的分數：適合比較遊戲，但不是小時數。「≈」表示尚不清楚你已有哪些成就，因此假定為最常見的那些。
剩餘
進度
剩餘中最稀有
工作量
難度
剩餘小時
非常簡單
簡單
中等
困難
非常困難
從 Steam 讀取資料
停止
已讀取 {done} / {total} 個遊戲 …
已讀取 {asked} 個遊戲，{failed} 個沒有回應。
一切都是最新的。
Steam 不提供你的成就：請檢查 API 金鑰，並在 Steam 個人檔案中將「遊戲詳情」設為公開。
Steam 要求暫停。請幾分鐘後重試；已讀取的內容會保留。
目前無法連線到 Steam。已讀取的內容會保留。
沒有 API 金鑰時，解鎖時間只能來自這台電腦上有檔案的遊戲。
清單中有 {n} 個未完成的遊戲，{missing} 個尚未讀取。
顯示成就
搜尋指南
請先選取一個成就。
成就時間走勢
此期間 {n} 個，最佳日 {day} 有 {best} 個。連續天數：目前 {streak}，最長 {longest}。
{n} 個在 Steam 上沒有日期。
尚未讀取解鎖時間。
最快 100 %
搜尋指南
成就時間走勢
排序方式
工作量
剩餘中最稀有的成就
剩餘成就數量
進度
剩餘小時（如已知）
剩餘成就最多為（0 = 不限）
隱藏剩餘中最稀有成就低於此值的遊戲（%）
最低進度（%）
僅已開始的遊戲
忽略排除清單中的遊戲
忽略不計入 Steam 個人檔案的遊戲
包含免費遊戲
以遊戲中最常見的成就為基準衡量解鎖率（排除從未玩過的擁有者）
在取得最難成就途中順帶獲得的簡單成就（%）
稀有成就的權重
多少天後重新讀取全球解鎖率
同時向 Steam 發出的請求數
每次請求後的間隔（毫秒）
搜尋位置
Steam 指南
自訂位址
自訂位址
以 https:// 開頭，並包含 {{query}}、{{achievement}}、{{game}} 或 {{appid}}。
附加搜尋詞
用引號搜尋成就名稱
Steam 指南的順序
目前熱門
評分最高
最新
期間
{n} 天
全部
每根長條代表
日
週
月
年
解鎖時間來源
Web API，否則用 Steam 的檔案
僅 Web API
僅 Steam 的檔案
對數高度（某天特別多也不會壓扁其他天）
累計總數
解鎖時間和全球解鎖率
全球解鎖率以及你解鎖每個成就的時間，用於「最快 100 %」和圖表。按下「從 Steam 讀取資料」後填入。
""",
    "ko": """
가장 빠른 100 % …
라이브러리에서 가장 빠른 100 %
완료하지 않은 게임을 남은 것이 적은 순서로 보여 줍니다. 노력은 남은 도전 과제의 전 세계 해제율로 계산한 점수입니다. 게임을 비교하기에는 좋지만 시간은 아닙니다. "≈"는 어떤 도전 과제를 가지고 있는지 아직 몰라서 흔한 것을 해제했다고 가정했다는 뜻입니다.
남음
진행률
남은 것 중 가장 희귀
노력
난이도
남은 시간
매우 쉬움
쉬움
보통
어려움
매우 어려움
Steam에서 데이터 읽기
중지
게임 {total}개 중 {done}개 읽음 …
게임 {asked}개를 읽었고, {failed}개는 응답이 없습니다.
모두 최신 상태입니다.
Steam이 도전 과제를 제공하지 않습니다. API 키를 확인하고 Steam 프로필의 "게임 세부 정보"를 공개로 설정하세요.
Steam이 잠시 쉬어 달라고 합니다. 몇 분 뒤 다시 시도하세요. 읽은 내용은 유지됩니다.
지금은 Steam에 연결할 수 없습니다. 읽은 내용은 유지됩니다.
API 키가 없으면 이 PC에 파일이 있는 게임의 해제 시간만 읽을 수 있습니다.
목록에 완료하지 않은 게임 {n}개, 아직 읽지 않은 게임 {missing}개.
도전 과제 보기
공략 찾기
먼저 도전 과제를 선택하세요.
시간에 따른 도전 과제
이 기간에 {n}개, 최고의 날 {day}에 {best}개. 연속 일수: 현재 {streak}일, 최장 {longest}일.
{n}개는 Steam에 날짜가 없습니다.
아직 읽은 해제 시간이 없습니다.
가장 빠른 100 %
공략 찾기
시간에 따른 도전 과제
정렬 기준
노력
남은 것 중 가장 희귀한 도전 과제
남은 도전 과제 수
진행률
남은 시간(알려진 경우)
남은 도전 과제 최대 개수(0 = 제한 없음)
남은 것 중 가장 희귀한 도전 과제가 이 값보다 낮은 게임 숨기기(%)
최소 진행률(%)
시작한 게임만
제외 목록의 게임 빼기
Steam 프로필에 집계되지 않는 게임 빼기
무료 게임 포함
게임에서 가장 흔한 도전 과제를 기준으로 비율 측정(플레이하지 않은 소유자 제외)
가장 어려운 도전 과제로 가는 길에 함께 얻는 쉬운 도전 과제(%)
희귀한 도전 과제의 비중
전 세계 해제율을 다시 읽는 간격(일)
Steam에 동시에 보내는 요청 수
요청마다 쉬는 시간(ms)
검색할 곳
Steam 가이드
직접 지정한 주소
직접 지정한 주소
https://로 시작하고 {{query}}, {{achievement}}, {{game}} 또는 {{appid}}를 포함합니다.
추가 검색어
도전 과제 이름을 따옴표로 묶어 검색
Steam 가이드 순서
지금 인기
최고 평점
최신
기간
{n}일
전체
막대 하나의 단위
일
주
월
년
해제 시간을 읽을 곳
Web API, 없으면 Steam 파일
Web API만
Steam 파일만
로그 높이(아주 많은 하루가 다른 날을 납작하게 만들지 않음)
누적 합계
해제 시간과 전 세계 해제율
전 세계 해제율과 각 도전 과제를 해제한 시간으로, "가장 빠른 100 %"와 차트에 쓰입니다. "Steam에서 데이터 읽기"를 누르면 채워집니다.
""",
    "ar": """
أسرع 100 % …
أسرع 100 % في مكتبتك
الألعاب غير المكتملة، والأقل بقاءً أولًا. الجهد عدد من النقاط محسوب من نسب الفتح العالمية لإنجازاتك المتبقية: مفيد للمقارنة لكنه ليس عدد ساعات. تعني «≈» أنه لا يُعرف بعد أيها لديك، لذلك تُفترض الأكثر شيوعًا.
المتبقي
التقدم
أندر متبقٍّ
الجهد
الصعوبة
الساعات المتبقية
سهل جدًا
سهل
متوسط
صعب
صعب جدًا
قراءة البيانات من Steam
إيقاف
قُرئت {done} من {total} لعبة …
قُرئت {asked} لعبة، و{failed} بلا رد.
كل شيء محدَّث.
لا يقدّم Steam إنجازاتك: تحقّق من مفتاح API واجعل «تفاصيل اللعبة» عامة في ملفك على Steam.
يطلب Steam استراحة. حاول مجددًا بعد دقائق؛ يبقى ما قُرئ محفوظًا.
لا يمكن الوصول إلى Steam الآن. يبقى ما قُرئ محفوظًا.
من دون مفتاح API تأتي أوقات الفتح فقط من الألعاب التي توجد ملفاتها على هذا الجهاز.
في القائمة {n} لعبة غير مكتملة، و{missing} لم تُقرأ بعد.
عرض الإنجازات
البحث عن دليل
حدّد إنجازًا أولًا.
الإنجازات عبر الزمن
{n} في هذه الفترة، وأفضل يوم {day} بعدد {best}. أيام متتالية: {streak} الآن، و{longest} كحد أقصى.
{n} بلا تاريخ لدى Steam.
لم تُقرأ أوقات الفتح بعد.
أسرع 100 %
البحث عن دليل
الإنجازات عبر الزمن
الترتيب حسب
الجهد
أندر إنجاز متبقٍّ
عدد الإنجازات المتبقية
التقدم
الساعات المتبقية (إن عُرفت)
الحد الأقصى للإنجازات المتبقية (0 = بلا حد)
إخفاء الألعاب التي يقل أندر إنجاز متبقٍّ فيها عن (%)
الحد الأدنى للتقدم (%)
الألعاب التي بدأتها فقط
تجاهل ألعاب قائمة الاستثناء
تجاهل الألعاب التي لا تُحتسب في ملف Steam
تضمين الألعاب المجانية
قياس النسب مقارنةً بأكثر إنجازات اللعبة شيوعًا (يستبعد المالكين الذين لم يلعبوا)
الإنجازات السهلة التي تأتي في الطريق إلى الأصعب (%)
مدى تأثير الإنجازات النادرة
إعادة قراءة النسب العالمية بعد (أيام)
الطلبات المتزامنة إلى Steam
الفاصل بعد كل طلب (مللي ثانية)
البحث في
أدلة Steam
عنوان خاص
عنوان خاص
يبدأ بـ https:// ويحتوي على {{query}} أو {{achievement}} أو {{game}} أو {{appid}}.
كلمات بحث إضافية
البحث عن اسم الإنجاز بين علامتي اقتباس
ترتيب أدلة Steam
الرائجة الآن
الأعلى تقييمًا
الأحدث
الفترة
{n} يومًا
الكل
عمود واحد لكل
يوم
أسبوع
شهر
سنة
قراءة أوقات الفتح من
Web API، وإلا فملفات Steam
Web API فقط
ملفات Steam فقط
ارتفاع لوغاريتمي (يوم ضخم واحد لا يسحق بقية الأيام)
المجموع التراكمي
أوقات الفتح والنسب العالمية
نسب الفتح العالمية ووقت فتحك لكل إنجاز، من أجل «أسرع 100 %» والمخطط. تمتلئ عند الضغط على «قراءة البيانات من Steam».
""",
    "hi": """
सबसे तेज़ 100 % …
आपकी लाइब्रेरी में सबसे तेज़ 100 %
अधूरे गेम, जिनमें सबसे कम बाकी है वे पहले। मेहनत आपकी बाकी उपलब्धियों की विश्वव्यापी अनलॉक दरों से निकला अंक है: तुलना के लिए अच्छा, पर यह घंटों की संख्या नहीं। "≈" का मतलब है कि अभी पता नहीं आपके पास कौन-सी हैं, इसलिए सबसे आम मान ली गई हैं।
बाकी
प्रगति
बाकी में सबसे दुर्लभ
मेहनत
कठिनाई
बाकी घंटे
बहुत आसान
आसान
मध्यम
कठिन
बहुत कठिन
Steam से डेटा पढ़ें
रोकें
{total} में से {done} गेम पढ़े गए …
{asked} गेम पढ़े गए, {failed} से जवाब नहीं मिला।
सब कुछ अद्यतन है।
Steam आपकी उपलब्धियाँ नहीं दे रहा: API कुंजी जाँचें और अपनी Steam प्रोफ़ाइल में "गेम विवरण" को सार्वजनिक करें।
Steam थोड़ा विराम माँग रहा है। कुछ मिनट बाद फिर कोशिश करें; पढ़ा हुआ सुरक्षित रहेगा।
अभी Steam तक पहुँच नहीं है। पढ़ा हुआ सुरक्षित रहेगा।
API कुंजी के बिना अनलॉक समय केवल उन गेम से मिलता है जिनकी फ़ाइलें इस कंप्यूटर पर हैं।
सूची में {n} अधूरे गेम, {missing} अभी नहीं पढ़े गए।
उपलब्धियाँ दिखाएँ
गाइड खोजें
पहले कोई उपलब्धि चुनें।
समय के साथ उपलब्धियाँ
इस अवधि में {n}, सबसे अच्छा दिन {day}: {best}। लगातार दिन: अभी {streak}, अधिकतम {longest}।
{n} की Steam पर कोई तारीख नहीं है।
अभी तक कोई अनलॉक समय नहीं पढ़ा गया।
सबसे तेज़ 100 %
गाइड खोजें
समय के साथ उपलब्धियाँ
क्रम
मेहनत
बाकी में सबसे दुर्लभ उपलब्धि
बाकी उपलब्धियों की संख्या
प्रगति
बाकी घंटे (यदि ज्ञात हों)
अधिकतम इतनी बाकी उपलब्धियाँ (0 = कोई भी)
वे गेम छिपाएँ जिनकी सबसे दुर्लभ बाकी उपलब्धि इससे कम है (%)
न्यूनतम प्रगति (%)
केवल शुरू किए गए गेम
अपवर्जन सूची के गेम छोड़ें
वे गेम छोड़ें जो Steam प्रोफ़ाइल में नहीं गिने जाते
मुफ़्त गेम शामिल करें
दरें गेम की सबसे आम उपलब्धि से मापें (जिन्होंने कभी नहीं खेला उन्हें हटाता है)
सबसे कठिन तक के रास्ते में मिलने वाली आसान उपलब्धियाँ (%)
दुर्लभ उपलब्धियों का भार
विश्वव्यापी दरें इतने दिनों बाद फिर पढ़ें
Steam से एक साथ पूछे जाने वाले सवाल
हर सवाल के बाद विराम (ms)
कहाँ खोजें
Steam गाइड
अपना पता
अपना पता
https:// से शुरू होता है और इसमें {{query}}, {{achievement}}, {{game}} या {{appid}} होता है।
अतिरिक्त खोज शब्द
उपलब्धि का नाम उद्धरण चिह्नों में खोजें
Steam गाइड का क्रम
अभी लोकप्रिय
सर्वश्रेष्ठ रेटिंग
सबसे नए
अवधि
{n} दिन
सब
एक पट्टी प्रति
दिन
सप्ताह
महीना
वर्ष
अनलॉक समय कहाँ से पढ़ें
Web API, नहीं तो Steam की फ़ाइलें
केवल Web API
केवल Steam की फ़ाइलें
लघुगणकीय ऊँचाई (एक बहुत बड़ा दिन बाकी को नहीं दबाता)
संचयी योग
अनलॉक समय और विश्वव्यापी दरें
विश्वव्यापी अनलॉक दरें और आपने हर उपलब्धि कब अनलॉक की, "सबसे तेज़ 100 %" और चार्ट के लिए। "Steam से डेटा पढ़ें" दबाने पर भरता है।
""",
}

LANGS = tuple(_LINES)
_BRANDS = {"google": "Google", "duckduckgo": "DuckDuckGo", "bing": "Bing", "youtube": "YouTube"}


def _table(text: str) -> dict[str, str]:
    lines = text.strip("\n").split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"{len(lines)} texts for {len(KEYS)} keys")
    out = dict(zip(KEYS, lines))
    out["xt_guide_custom_hint"] = out["xt_guide_custom_hint"].replace("{{", "{").replace("}}", "}")
    out.update({f"xt_site_{key}": name for key, name in _BRANDS.items()})
    out.update({f"xt_span_{n}": out["xt_days"].replace("{n}", str(n)) for n in (30, 90, 365)})
    return out


TEXTS = {lang: _table(text) for lang, text in _LINES.items()}
