"""Texts of the rank hunter (v4.3.8) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of :data:`KEYS`. ``flutter_preview/lib/core/rank_hunter_texts.dart``
and the l10n tables of the Flutter app are generated from here (``packaging/rank_hunter_l10n.py``).
"""
from __future__ import annotations

KEYS = """
rk_title rk_total rk_until rk_days rk_hours rk_minutes rk_seconds
rk_now rk_still rk_pace rk_src_measured rk_src_two_weeks rk_src_plan rk_never rk_all_reached
rk_limit rk_limit_target
rk_col_goal rk_col_missing rk_col_time rk_col_date
rk_world rk_region rk_country rk_rank rk_next_rank rk_top_rank
rk_title_0 rk_title_1 rk_title_2 rk_title_3 rk_title_4 rk_title_5 rk_title_6 rk_title_7 rk_title_8 rk_title_9
rk_ladder_btn rk_ladder_state rk_ladder_off rk_ladder_no_key
rk_err_key rk_err_unknown rk_err_throttled rk_err_network
rank_card rank_goal_mode rank_goal_mode_list rank_goal_mode_step rank_goals rk_goals_hint rank_step_hours rank_step_rows
rank_clock rank_clock_seconds rank_clock_minutes rank_clock_days rank_titles
rank_pace rank_pace_auto rank_pace_measured rank_pace_two_weeks rank_pace_plan
rank_window_days rank_min_hours rank_history_days rk_history_hint rank_count_free rank_count_apps rank_count_family
rank_ladder rk_ladder_hint ladder_key rk_key_hint rk_key_btn
rank_ladder_area rank_ladder_area_country rank_ladder_area_world rank_ladder_hours rk_hours_hint rank_ladder_rows
""".split()

_LINES = {
    "en": """
Rank hunter
Total playtime
Until {goal}
days
hours
minutes
seconds
{n} games are adding to it right now.
Nothing is running, so the countdown stands still.
Pace: {hours} a day ({source}).
measured over {span}
Steam's last two weeks
best case with {n} slots, nothing measured yet
never at this pace
Every goal is reached. Time for bigger ones: add them in the settings.
With your present games and target, it ends at {hours}.
For {goal}, every game would need about {target}.
Goal
Still missing
Time left
Around
World
Region
Country
Rank
next one from {hours}
nobody is above you
Newcomer
Warming up
Long-distance runner
Nightmare of the power bill
Conqueror of the chair
Daylight is a rumour
Collector of time
Living fossil
Clock whisperer
Lord of the clocks
Ask Steam Ladder
Steam Ladder on {when}: it knows {hours} of yours.
Your place in the country and the world comes from Steam Ladder. Switch it on in the settings.
Steam Ladder needs your own key. Enter it in the settings.
Steam Ladder does not accept the key.
Steam Ladder does not know this profile. Open it once on steamladder.com.
Steam Ladder asks for a break. The app tries again later.
Steam Ladder cannot be reached right now.
Show the rank hunter on the statistics page
Goals
from a list
every so many hours
List of goals
Separated by semicolons, 50k is fine. A name makes it a rival: Friend = 40k. Rivals count in both modes.
A goal every … hours
How many of them to show
Countdown
to the second
to the minute
in days
Show my rank title
Pace
automatic
measured by the app
Steam's last two weeks
best case (all slots around the clock)
Measure over the last … days
Trust the measurement after … hours
Keep the measured history for … days
0 = forever. The history is one number an hour, later one a day.
Count free games
Count programs
Count borrowed family games
Ask Steam Ladder for my place
Sends your Steam ID and your key to steamladder.com, nothing else. Everything above works without it.
Steam Ladder key
Comes from your account on steamladder.com. It is stored encrypted.
Get a key
Show rivals from
my country
the whole world
Ask again after … hours
0 = only with the button. Steam Ladder itself updates about every 8 hours.
How many rivals to show
""",
    "de": """
Ranglisten-Jäger
Gesamtspielzeit
Bis {goal}
Tage
Stunden
Minuten
Sekunden
{n} Spiele zählen gerade mit.
Gerade läuft nichts, darum steht der Countdown still.
Tempo: {hours} am Tag ({source}).
gemessen über {span}
Steams letzte zwei Wochen
Bestfall mit {n} Plätzen, noch nichts gemessen
nie bei diesem Tempo
Alle Ziele sind erreicht. Zeit für größere: In den Einstellungen eintragen.
Mit deinen jetzigen Spielen und deinem Ziel ist bei {hours} Schluss.
Für {goal} bräuchte jedes Spiel etwa {target}.
Etappe
Fehlt noch
Dauert noch
Ungefähr am
Welt
Region
Land
Rang
nächster ab {hours}
über dir ist niemand mehr
Frischling
Warmläufer
Dauerläufer
Schrecken der Stromrechnung
Bezwinger des Stuhls
Tageslicht ist ein Gerücht
Zeitsammler
Lebendes Fossil
Uhrenflüsterer
Herr der Uhren
Steam Ladder fragen
Steam Ladder am {when}: kennt {hours} von dir.
Dein Platz im Land und in der Welt kommt von Steam Ladder. Einschalten kannst du das in den Einstellungen.
Steam Ladder braucht deinen eigenen Schlüssel. Trag ihn in den Einstellungen ein.
Steam Ladder nimmt den Schlüssel nicht an.
Steam Ladder kennt dieses Profil nicht. Öffne es einmal auf steamladder.com.
Steam Ladder bittet um eine Pause. Die App versucht es später noch einmal.
Steam Ladder ist gerade nicht erreichbar.
Ranglisten-Jäger auf der Statistikseite zeigen
Etappen
aus einer Liste
alle paar Stunden eine
Liste der Etappen
Mit Strichpunkt getrennt, 50k geht auch. Mit Namen wird es ein Rivale: Freund = 40k. Rivalen zählen in beiden Arten.
Eine Etappe alle … Stunden
So viele davon zeigen
Countdown
auf die Sekunde
auf die Minute
in Tagen
Meinen Rang-Titel zeigen
Tempo
automatisch
von der App gemessen
Steams letzte zwei Wochen
Bestfall (alle Plätze rund um die Uhr)
Über die letzten … Tage messen
Der Messung nach … Stunden vertrauen
Gemessenen Verlauf … Tage behalten
0 = für immer. Der Verlauf ist eine Zahl pro Stunde, später eine pro Tag.
Kostenlose Spiele mitzählen
Programme mitzählen
Geliehene Familienspiele mitzählen
Steam Ladder nach meinem Platz fragen
Schickt deine Steam-ID und deinen Schlüssel an steamladder.com, sonst nichts. Alles oben funktioniert auch ohne.
Steam-Ladder-Schlüssel
Kommt aus deinem Konto auf steamladder.com. Er wird verschlüsselt gespeichert.
Schlüssel holen
Rivalen zeigen aus
meinem Land
der ganzen Welt
Neu fragen nach … Stunden
0 = nur mit dem Knopf. Steam Ladder selbst aktualisiert etwa alle 8 Stunden.
So viele Rivalen zeigen
""",
    "fr": """
Chasseur de classement
Temps de jeu total
Jusqu'à {goal}
jours
heures
minutes
secondes
{n} jeux font avancer le compteur en ce moment.
Rien ne tourne, le compte à rebours est donc à l'arrêt.
Rythme : {hours} par jour ({source}).
mesuré sur {span}
deux dernières semaines selon Steam
au mieux avec {n} places, rien de mesuré pour l'instant
jamais à ce rythme
Tous les objectifs sont atteints. Ajoutez-en de plus grands dans les paramètres.
Avec vos jeux et votre objectif actuels, cela s'arrête à {hours}.
Pour {goal}, il faudrait environ {target} par jeu.
Objectif
Manque encore
Temps restant
Vers le
Monde
Région
Pays
Rang
le suivant dès {hours}
personne au-dessus de vous
Nouveau venu
Échauffement
Coureur de fond
Cauchemar de la facture d'électricité
Conquérant de la chaise
Le jour est une rumeur
Collectionneur de temps
Fossile vivant
Murmureur d'horloges
Seigneur des horloges
Interroger Steam Ladder
Steam Ladder le {when} : il vous connaît {hours}.
Votre place dans le pays et le monde vient de Steam Ladder. Activez-le dans les paramètres.
Steam Ladder a besoin de votre propre clé. Saisissez-la dans les paramètres.
Steam Ladder refuse la clé.
Steam Ladder ne connaît pas ce profil. Ouvrez-le une fois sur steamladder.com.
Steam Ladder demande une pause. L'application réessaiera plus tard.
Steam Ladder est injoignable pour le moment.
Afficher le chasseur de classement sur la page des statistiques
Objectifs
depuis une liste
toutes les tant d'heures
Liste des objectifs
Séparés par des points-virgules, 50k convient. Avec un nom, c'est un rival : Ami = 40k. Les rivaux comptent dans les deux modes.
Un objectif toutes les … heures
Combien en afficher
Compte à rebours
à la seconde
à la minute
en jours
Afficher mon titre
Rythme
automatique
mesuré par l'application
deux dernières semaines selon Steam
au mieux (toutes les places, jour et nuit)
Mesurer sur les … derniers jours
Se fier à la mesure après … heures
Garder l'historique mesuré pendant … jours
0 = pour toujours. L'historique est un nombre par heure, puis un par jour.
Compter les jeux gratuits
Compter les logiciels
Compter les jeux empruntés à la famille
Demander ma place à Steam Ladder
Envoie votre identifiant Steam et votre clé à steamladder.com, rien d'autre. Tout ce qui précède marche sans.
Clé Steam Ladder
Vient de votre compte sur steamladder.com. Elle est enregistrée chiffrée.
Obtenir une clé
Afficher les rivaux
de mon pays
du monde entier
Redemander après … heures
0 = seulement avec le bouton. Steam Ladder se met à jour toutes les 8 heures environ.
Combien de rivaux afficher
""",
    "es": """
Cazador de puestos
Tiempo de juego total
Hasta {goal}
días
horas
minutos
segundos
{n} juegos están sumando ahora mismo.
No hay nada en marcha, así que la cuenta atrás está parada.
Ritmo: {hours} al día ({source}).
medido durante {span}
últimas dos semanas según Steam
en el mejor caso con {n} plazas, aún sin medir
nunca a este ritmo
Todas las metas están alcanzadas. Añade otras mayores en los ajustes.
Con tus juegos y tu objetivo actuales, se acaba en {hours}.
Para {goal}, cada juego necesitaría unas {target}.
Meta
Falta
Tiempo restante
Hacia el
Mundo
Región
País
Rango
el siguiente desde {hours}
no hay nadie por encima
Recién llegado
Calentando
Corredor de fondo
Pesadilla de la factura de la luz
Conquistador de la silla
La luz del día es un rumor
Coleccionista de tiempo
Fósil viviente
Susurrador de relojes
Señor de los relojes
Preguntar a Steam Ladder
Steam Ladder el {when}: te conoce {hours}.
Tu puesto en el país y en el mundo viene de Steam Ladder. Actívalo en los ajustes.
Steam Ladder necesita tu propia clave. Introdúcela en los ajustes.
Steam Ladder no acepta la clave.
Steam Ladder no conoce este perfil. Ábrelo una vez en steamladder.com.
Steam Ladder pide un descanso. La aplicación lo intentará más tarde.
Ahora mismo no se puede acceder a Steam Ladder.
Mostrar el cazador de puestos en la página de estadísticas
Metas
de una lista
cada cierto número de horas
Lista de metas
Separadas por punto y coma, 50k también vale. Con un nombre es un rival: Amigo = 40k. Los rivales cuentan en ambos modos.
Una meta cada … horas
Cuántas mostrar
Cuenta atrás
al segundo
al minuto
en días
Mostrar mi título
Ritmo
automático
medido por la aplicación
últimas dos semanas según Steam
mejor caso (todas las plazas día y noche)
Medir los últimos … días
Confiar en la medición tras … horas
Guardar el historial medido durante … días
0 = para siempre. El historial es un número por hora y después uno por día.
Contar los juegos gratuitos
Contar los programas
Contar los juegos prestados de la familia
Preguntar mi puesto a Steam Ladder
Envía tu ID de Steam y tu clave a steamladder.com, nada más. Todo lo anterior funciona sin ello.
Clave de Steam Ladder
Viene de tu cuenta en steamladder.com. Se guarda cifrada.
Obtener una clave
Mostrar rivales de
mi país
todo el mundo
Volver a preguntar tras … horas
0 = solo con el botón. Steam Ladder se actualiza cada 8 horas más o menos.
Cuántos rivales mostrar
""",
    "it": """
Cacciatore di classifica
Tempo di gioco totale
Fino a {goal}
giorni
ore
minuti
secondi
{n} giochi stanno contando in questo momento.
Non c'è niente in esecuzione, quindi il conto alla rovescia è fermo.
Ritmo: {hours} al giorno ({source}).
misurato su {span}
ultime due settimane secondo Steam
caso migliore con {n} posti, ancora nessuna misura
mai a questo ritmo
Tutti i traguardi sono raggiunti. Aggiungine di più grandi nelle impostazioni.
Con i giochi e l'obiettivo attuali ci si ferma a {hours}.
Per {goal} ogni gioco avrebbe bisogno di circa {target}.
Traguardo
Mancano
Tempo rimasto
Verso il
Mondo
Regione
Paese
Grado
il prossimo da {hours}
sopra di te non c'è nessuno
Nuovo arrivato
In riscaldamento
Fondista
Incubo della bolletta
Conquistatore della sedia
La luce del giorno è una diceria
Collezionista di tempo
Fossile vivente
Sussurratore di orologi
Signore degli orologi
Chiedi a Steam Ladder
Steam Ladder il {when}: conosce {hours} tue.
Il tuo posto nel paese e nel mondo viene da Steam Ladder. Attivalo nelle impostazioni.
Steam Ladder ha bisogno della tua chiave. Inseriscila nelle impostazioni.
Steam Ladder non accetta la chiave.
Steam Ladder non conosce questo profilo. Aprilo una volta su steamladder.com.
Steam Ladder chiede una pausa. L'app riproverà più tardi.
Steam Ladder non è raggiungibile al momento.
Mostra il cacciatore di classifica nella pagina delle statistiche
Traguardi
da un elenco
ogni tot ore
Elenco dei traguardi
Separati da punto e virgola, va bene anche 50k. Con un nome diventa un rivale: Amico = 40k. I rivali contano in entrambi i modi.
Un traguardo ogni … ore
Quanti mostrarne
Conto alla rovescia
al secondo
al minuto
in giorni
Mostra il mio titolo
Ritmo
automatico
misurato dall'app
ultime due settimane secondo Steam
caso migliore (tutti i posti giorno e notte)
Misura sugli ultimi … giorni
Fidati della misura dopo … ore
Conserva la cronologia misurata per … giorni
0 = per sempre. La cronologia è un numero all'ora, poi uno al giorno.
Conta i giochi gratuiti
Conta i programmi
Conta i giochi presi in prestito dalla famiglia
Chiedi il mio posto a Steam Ladder
Invia il tuo ID Steam e la tua chiave a steamladder.com, nient'altro. Tutto il resto qui sopra funziona anche senza.
Chiave di Steam Ladder
Viene dal tuo account su steamladder.com. Viene salvata cifrata.
Ottieni una chiave
Mostra i rivali
del mio paese
di tutto il mondo
Chiedi di nuovo dopo … ore
0 = solo con il pulsante. Steam Ladder si aggiorna circa ogni 8 ore.
Quanti rivali mostrare
""",
    "pt-BR": """
Caçador de ranking
Tempo de jogo total
Até {goal}
dias
horas
minutos
segundos
{n} jogos estão somando agora.
Nada está rodando, então a contagem regressiva está parada.
Ritmo: {hours} por dia ({source}).
medido em {span}
últimas duas semanas segundo a Steam
melhor caso com {n} vagas, nada medido ainda
nunca neste ritmo
Todas as metas foram alcançadas. Adicione outras maiores nas configurações.
Com seus jogos e seu alvo atuais, acaba em {hours}.
Para {goal}, cada jogo precisaria de cerca de {target}.
Meta
Ainda faltam
Tempo restante
Por volta de
Mundo
Região
País
Posto
o próximo a partir de {hours}
não há ninguém acima de você
Novato
Aquecendo
Maratonista
Pesadelo da conta de luz
Conquistador da cadeira
A luz do dia é um boato
Colecionador de tempo
Fóssil vivo
Encantador de relógios
Senhor dos relógios
Perguntar ao Steam Ladder
Steam Ladder em {when}: conhece {hours} suas.
Sua posição no país e no mundo vem do Steam Ladder. Ative nas configurações.
O Steam Ladder precisa da sua própria chave. Digite-a nas configurações.
O Steam Ladder não aceita a chave.
O Steam Ladder não conhece este perfil. Abra-o uma vez em steamladder.com.
O Steam Ladder pede uma pausa. O aplicativo tentará mais tarde.
O Steam Ladder está inacessível no momento.
Mostrar o caçador de ranking na página de estatísticas
Metas
de uma lista
a cada tantas horas
Lista de metas
Separadas por ponto e vírgula, 50k também vale. Com um nome vira um rival: Amigo = 40k. Rivais contam nos dois modos.
Uma meta a cada … horas
Quantas mostrar
Contagem regressiva
até o segundo
até o minuto
em dias
Mostrar meu título
Ritmo
automático
medido pelo aplicativo
últimas duas semanas segundo a Steam
melhor caso (todas as vagas dia e noite)
Medir os últimos … dias
Confiar na medição após … horas
Guardar o histórico medido por … dias
0 = para sempre. O histórico é um número por hora, depois um por dia.
Contar jogos gratuitos
Contar programas
Contar jogos emprestados da família
Perguntar minha posição ao Steam Ladder
Envia seu ID Steam e sua chave para steamladder.com, nada mais. Tudo acima funciona sem isso.
Chave do Steam Ladder
Vem da sua conta em steamladder.com. É salva criptografada.
Obter uma chave
Mostrar rivais
do meu país
do mundo todo
Perguntar de novo após … horas
0 = só com o botão. O próprio Steam Ladder atualiza a cada 8 horas, mais ou menos.
Quantos rivais mostrar
""",
    "nl": """
Ranglijstjager
Totale speeltijd
Tot {goal}
dagen
uren
minuten
seconden
{n} spellen tellen nu mee.
Er draait niets, dus het aftellen staat stil.
Tempo: {hours} per dag ({source}).
gemeten over {span}
laatste twee weken volgens Steam
beste geval met {n} plekken, nog niets gemeten
nooit in dit tempo
Alle doelen zijn bereikt. Tijd voor grotere: voeg ze toe in de instellingen.
Met je huidige spellen en doel stopt het bij {hours}.
Voor {goal} zou elk spel ongeveer {target} nodig hebben.
Doel
Nog nodig
Duurt nog
Rond
Wereld
Regio
Land
Rang
volgende vanaf {hours}
niemand staat boven je
Nieuwkomer
Aan het opwarmen
Langeafstandsloper
Nachtmerrie van de stroomrekening
Bedwinger van de stoel
Daglicht is een gerucht
Tijdverzamelaar
Levend fossiel
Klokkenfluisteraar
Heer der klokken
Steam Ladder vragen
Steam Ladder op {when}: kent {hours} van je.
Je plaats in het land en de wereld komt van Steam Ladder. Zet het aan in de instellingen.
Steam Ladder heeft je eigen sleutel nodig. Vul hem in bij de instellingen.
Steam Ladder accepteert de sleutel niet.
Steam Ladder kent dit profiel niet. Open het één keer op steamladder.com.
Steam Ladder vraagt om een pauze. De app probeert het later opnieuw.
Steam Ladder is nu niet bereikbaar.
De ranglijstjager op de statistiekpagina tonen
Doelen
uit een lijst
om de zoveel uur
Lijst met doelen
Gescheiden door puntkomma's, 50k mag ook. Met een naam wordt het een rivaal: Vriend = 40k. Rivalen tellen in beide standen.
Een doel om de … uur
Hoeveel ervan tonen
Aftellen
op de seconde
op de minuut
in dagen
Mijn rangtitel tonen
Tempo
automatisch
gemeten door de app
laatste twee weken volgens Steam
beste geval (alle plekken dag en nacht)
Meten over de laatste … dagen
De meting vertrouwen na … uur
Gemeten verloop … dagen bewaren
0 = voor altijd. Het verloop is één getal per uur, later één per dag.
Gratis spellen meetellen
Programma's meetellen
Geleende gezinsspellen meetellen
Steam Ladder naar mijn plaats vragen
Stuurt je Steam-ID en je sleutel naar steamladder.com, verder niets. Alles hierboven werkt ook zonder.
Steam Ladder-sleutel
Komt uit je account op steamladder.com. Hij wordt versleuteld opgeslagen.
Sleutel ophalen
Rivalen tonen uit
mijn land
de hele wereld
Opnieuw vragen na … uur
0 = alleen met de knop. Steam Ladder zelf werkt ongeveer elke 8 uur bij.
Hoeveel rivalen tonen
""",
    "pl": """
Łowca rankingów
Łączny czas gry
Do {goal}
dni
godziny
minuty
sekundy
Teraz dolicza się tyle gier: {n}.
Nic nie działa, więc odliczanie stoi.
Tempo: {hours} dziennie ({source}).
zmierzone przez {span}
ostatnie dwa tygodnie według Steam
najlepszy przypadek, miejsc: {n}, jeszcze nic nie zmierzono
nigdy w tym tempie
Wszystkie cele osiągnięte. Czas na większe: dodaj je w ustawieniach.
Z obecnymi grami i celem skończy się na {hours}.
Dla {goal} każda gra potrzebowałaby około {target}.
Cel
Brakuje
Pozostały czas
Około
Świat
Region
Kraj
Ranga
następna od {hours}
nikogo nad tobą
Nowicjusz
Rozgrzewka
Długodystansowiec
Koszmar rachunku za prąd
Pogromca krzesła
Światło dzienne to plotka
Kolekcjoner czasu
Żywa skamielina
Zaklinacz zegarów
Władca zegarów
Zapytaj Steam Ladder
Steam Ladder, {when}: zna twoje {hours}.
Twoje miejsce w kraju i na świecie pochodzi ze Steam Ladder. Włącz to w ustawieniach.
Steam Ladder wymaga twojego własnego klucza. Wpisz go w ustawieniach.
Steam Ladder nie przyjmuje klucza.
Steam Ladder nie zna tego profilu. Otwórz go raz na steamladder.com.
Steam Ladder prosi o przerwę. Aplikacja spróbuje później.
Steam Ladder jest teraz nieosiągalny.
Pokaż łowcę rankingów na stronie statystyk
Cele
z listy
co ileś godzin
Lista celów
Oddzielone średnikami, może być 50k. Z nazwą to rywal: Kolega = 40k. Rywale liczą się w obu trybach.
Cel co … godzin
Ile z nich pokazać
Odliczanie
co do sekundy
co do minuty
w dniach
Pokaż mój tytuł
Tempo
automatycznie
zmierzone przez aplikację
ostatnie dwa tygodnie według Steam
najlepszy przypadek (wszystkie miejsca całą dobę)
Mierz z ostatnich … dni
Ufaj pomiarowi po … godzinach
Przechowuj zmierzoną historię przez … dni
0 = na zawsze. Historia to jedna liczba na godzinę, później jedna na dzień.
Licz darmowe gry
Licz programy
Licz pożyczone gry rodzinne
Pytaj Steam Ladder o moje miejsce
Wysyła twój identyfikator Steam i klucz do steamladder.com, nic więcej. Wszystko powyżej działa też bez tego.
Klucz Steam Ladder
Pochodzi z twojego konta na steamladder.com. Jest zapisywany w postaci zaszyfrowanej.
Pobierz klucz
Pokaż rywali
z mojego kraju
z całego świata
Pytaj ponownie po … godzinach
0 = tylko przyciskiem. Sam Steam Ladder odświeża się mniej więcej co 8 godzin.
Ilu rywali pokazać
""",
    "ru": """
Охотник за рейтингом
Общее время в играх
До {goal}
дни
часы
минуты
секунды
Сейчас засчитывается игр: {n}.
Ничего не запущено, поэтому отсчёт стоит.
Темп: {hours} в день ({source}).
измерено за {span}
последние две недели по данным Steam
лучший случай, мест: {n}, измерений пока нет
никогда при таком темпе
Все цели достигнуты. Пора ставить новые: добавьте их в настройках.
С нынешними играми и целью всё закончится на {hours}.
Для {goal} каждой игре нужно примерно {target}.
Цель
Осталось
Ещё ждать
Примерно
Мир
Регион
Страна
Ранг
следующий с {hours}
выше вас никого нет
Новичок
Разминка
Бегун на длинные дистанции
Кошмар счёта за свет
Покоритель стула
Дневной свет — это слухи
Собиратель времени
Живое ископаемое
Заклинатель часов
Повелитель часов
Спросить Steam Ladder
Steam Ladder, {when}: знает о ваших {hours}.
Ваше место в стране и мире берётся из Steam Ladder. Включите его в настройках.
Steam Ladder нужен ваш собственный ключ. Введите его в настройках.
Steam Ladder не принимает ключ.
Steam Ladder не знает этот профиль. Откройте его один раз на steamladder.com.
Steam Ladder просит паузу. Приложение попробует позже.
Steam Ladder сейчас недоступен.
Показывать охотника за рейтингом на странице статистики
Цели
из списка
каждые столько-то часов
Список целей
Через точку с запятой, можно 50k. С именем это соперник: Друг = 40k. Соперники считаются в обоих режимах.
Цель каждые … часов
Сколько из них показывать
Обратный отсчёт
до секунды
до минуты
в днях
Показывать мой титул
Темп
автоматически
измерено приложением
последние две недели по данным Steam
лучший случай (все места круглые сутки)
Измерять за последние … дней
Доверять измерению через … часов
Хранить измеренную историю … дней
0 = всегда. История — это одно число в час, позже одно в день.
Учитывать бесплатные игры
Учитывать программы
Учитывать игры, взятые у семьи
Спрашивать моё место у Steam Ladder
Отправляет ваш Steam ID и ключ на steamladder.com, больше ничего. Всё, что выше, работает и без этого.
Ключ Steam Ladder
Берётся из вашего аккаунта на steamladder.com. Хранится в зашифрованном виде.
Получить ключ
Показывать соперников
из моей страны
со всего мира
Спрашивать снова через … часов
0 = только кнопкой. Сам Steam Ladder обновляется примерно каждые 8 часов.
Сколько соперников показывать
""",
    "uk": """
Мисливець за рейтингом
Загальний час у іграх
До {goal}
дні
години
хвилини
секунди
Зараз зараховується ігор: {n}.
Нічого не запущено, тому відлік стоїть.
Темп: {hours} на день ({source}).
виміряно за {span}
останні два тижні за даними Steam
найкращий випадок, місць: {n}, вимірів ще немає
ніколи за такого темпу
Усі цілі досягнуто. Час для більших: додайте їх у налаштуваннях.
З теперішніми іграми й ціллю все закінчиться на {hours}.
Для {goal} кожній грі потрібно приблизно {target}.
Ціль
Бракує
Ще чекати
Приблизно
Світ
Регіон
Країна
Ранг
наступний від {hours}
вище за вас нікого немає
Новачок
Розминка
Бігун на довгі дистанції
Жах рахунку за світло
Підкорювач стільця
Денне світло — це чутки
Збирач часу
Жива скам'янілість
Заклинач годинників
Володар годинників
Запитати Steam Ladder
Steam Ladder, {when}: знає про ваші {hours}.
Ваше місце в країні та світі надходить зі Steam Ladder. Увімкніть його в налаштуваннях.
Steam Ladder потребує вашого власного ключа. Введіть його в налаштуваннях.
Steam Ladder не приймає ключ.
Steam Ladder не знає цього профілю. Відкрийте його один раз на steamladder.com.
Steam Ladder просить перерву. Застосунок спробує пізніше.
Steam Ladder зараз недоступний.
Показувати мисливця за рейтингом на сторінці статистики
Цілі
зі списку
кожні стільки-то годин
Список цілей
Через крапку з комою, можна 50k. З іменем це суперник: Друг = 40k. Суперники враховуються в обох режимах.
Ціль кожні … годин
Скільки з них показувати
Зворотний відлік
до секунди
до хвилини
у днях
Показувати мій титул
Темп
автоматично
виміряно застосунком
останні два тижні за даними Steam
найкращий випадок (усі місця цілодобово)
Вимірювати за останні … днів
Довіряти виміру через … годин
Зберігати виміряну історію … днів
0 = завжди. Історія — це одне число на годину, згодом одне на день.
Враховувати безкоштовні ігри
Враховувати програми
Враховувати ігри, позичені в родини
Запитувати моє місце у Steam Ladder
Надсилає ваш Steam ID і ключ на steamladder.com, більше нічого. Усе вище працює і без цього.
Ключ Steam Ladder
Береться з вашого облікового запису на steamladder.com. Зберігається зашифрованим.
Отримати ключ
Показувати суперників
з моєї країни
з усього світу
Запитувати знову через … годин
0 = лише кнопкою. Сам Steam Ladder оновлюється приблизно кожні 8 годин.
Скільки суперників показувати
""",
    "tr": """
Sıralama avcısı
Toplam oynama süresi
Hedef: {goal}
gün
saat
dakika
saniye
Şu anda {n} oyun süreye ekleniyor.
Hiçbir şey çalışmıyor, bu yüzden geri sayım duruyor.
Tempo: günde {hours} ({source}).
ölçüm süresi: {span}
Steam'e göre son iki hafta
{n} yerle en iyi durum, henüz ölçüm yok
bu tempoyla asla
Tüm hedeflere ulaşıldı. Daha büyüklerinin zamanı geldi: ayarlardan ekle.
Şu anki oyunların ve hedefinle {hours} noktasında biter.
{goal} için her oyunun yaklaşık {target} oynanması gerekir.
Hedef
Eksik
Kalan süre
Yaklaşık
Dünya
Bölge
Ülke
Rütbe
sonraki: {hours}
üstünde kimse yok
Çaylak
Isınıyor
Uzun mesafe koşucusu
Elektrik faturasının kâbusu
Sandalyenin fatihi
Gün ışığı bir söylenti
Zaman koleksiyoncusu
Yaşayan fosil
Saatlere fısıldayan
Saatlerin efendisi
Steam Ladder'a sor
Steam Ladder, {when}: senden {hours} biliyor.
Ülkendeki ve dünyadaki yerin Steam Ladder'dan gelir. Ayarlardan aç.
Steam Ladder kendi anahtarını ister. Ayarlara gir.
Steam Ladder anahtarı kabul etmiyor.
Steam Ladder bu profili tanımıyor. Onu bir kez steamladder.com'da aç.
Steam Ladder ara istiyor. Uygulama daha sonra yeniden dener.
Steam Ladder'a şu anda ulaşılamıyor.
Sıralama avcısını istatistik sayfasında göster
Hedefler
listeden
belirli saatte bir
Hedef listesi
Noktalı virgülle ayrılır, 50k da olur. Ad verirsen rakip olur: Arkadaş = 40k. Rakipler iki kipte de sayılır.
Her … saatte bir hedef
Kaç tanesi gösterilsin
Geri sayım
saniyesine kadar
dakikasına kadar
gün olarak
Unvanımı göster
Tempo
otomatik
uygulamanın ölçtüğü
Steam'e göre son iki hafta
en iyi durum (tüm yerler gece gündüz)
Son … günü ölç
Ölçüme … saat sonra güven
Ölçülen geçmişi … gün sakla
0 = sonsuza dek. Geçmiş saatte bir sayıdır, sonra günde bir.
Ücretsiz oyunları say
Programları say
Aileden ödünç alınan oyunları say
Yerimi Steam Ladder'a sor
Steam kimliğini ve anahtarını steamladder.com'a gönderir, başka hiçbir şey göndermez. Yukarıdakilerin hepsi onsuz da çalışır.
Steam Ladder anahtarı
steamladder.com hesabından gelir. Şifrelenmiş olarak saklanır.
Anahtar al
Rakipleri göster
ülkemden
tüm dünyadan
… saat sonra yeniden sor
0 = yalnızca düğmeyle. Steam Ladder kendisi yaklaşık 8 saatte bir güncellenir.
Kaç rakip gösterilsin
""",
    "ja": """
ランキングハンター
合計プレイ時間
{goal} まで
日
時間
分
秒
現在 {n} 本のゲームが加算中です。
何も動いていないので、カウントダウンは止まっています。
ペース: 1日 {hours}({source})。
{span} の計測
Steam の過去2週間
{n} 枠での最良の場合、まだ計測なし
このペースでは永遠に届きません
すべての目標を達成しました。設定でもっと大きな目標を追加しましょう。
今のゲームと目標時間では {hours} で終わります。
{goal} には、各ゲームに約 {target} が必要です。
目標
残り
残り期間
予定日
世界
地域
国
ランク
次は {hours} から
あなたの上には誰もいません
新人
ウォームアップ中
長距離ランナー
電気代の悪夢
椅子の征服者
日光は都市伝説
時間の収集家
生きた化石
時計と話す者
時計の支配者
Steam Ladder に問い合わせる
Steam Ladder({when}): あなたの {hours} を把握しています。
国内と世界での順位は Steam Ladder から取得します。設定でオンにしてください。
Steam Ladder には自分のキーが必要です。設定で入力してください。
Steam Ladder がキーを受け付けません。
Steam Ladder はこのプロフィールを知りません。steamladder.com で一度開いてください。
Steam Ladder が休憩を求めています。後でもう一度試します。
現在 Steam Ladder に接続できません。
統計ページにランキングハンターを表示
目標
リストから
一定時間ごと
目標のリスト
セミコロンで区切ります。50k も使えます。名前を付けるとライバルになります: Friend = 40k。ライバルはどちらの方式でも有効です。
… 時間ごとに目標を置く
表示する数
カウントダウン
秒まで
分まで
日数で
自分の称号を表示
ペース
自動
アプリの計測
Steam の過去2週間
最良の場合(全枠を24時間)
過去 … 日間で計測
… 時間後に計測を信頼
計測履歴を … 日間保存
0 = ずっと。履歴は1時間に1つ、後に1日に1つの数値です。
無料ゲームを数える
ソフトウェアを数える
ファミリーから借りたゲームを数える
Steam Ladder に自分の順位を問い合わせる
Steam ID とキーだけを steamladder.com に送ります。上の機能はすべて、これなしでも使えます。
Steam Ladder のキー
steamladder.com のアカウントで取得します。暗号化して保存されます。
キーを取得
ライバルの範囲
自分の国
全世界
… 時間後に再度問い合わせる
0 = ボタンのみ。Steam Ladder 自体は約8時間ごとに更新されます。
表示するライバルの数
""",
    "zh-CN": """
排名猎人
总游戏时间
距离 {goal}
天
小时
分钟
秒
现在有 {n} 款游戏正在累计。
现在没有游戏在运行,所以倒计时停住了。
速度:每天 {hours}({source})。
测量了 {span}
Steam 的最近两周
{n} 个位置的最佳情况,尚无测量
按这个速度永远达不到
所有目标都已达成。该设更大的了:在设置中添加。
以现在的游戏和目标时间,到 {hours} 就结束了。
要达到 {goal},每款游戏大约需要 {target}。
目标
还差
剩余时间
大约在
世界
地区
国家
段位
下一级从 {hours} 开始
没有人在你之上
新人
热身中
长跑选手
电费账单的噩梦
椅子征服者
阳光只是传说
时间收藏家
活化石
钟表密语者
钟表之主
询问 Steam Ladder
Steam Ladder({when}):它知道你的 {hours}。
你在国家和世界的名次来自 Steam Ladder。请在设置中开启。
Steam Ladder 需要你自己的密钥。请在设置中输入。
Steam Ladder 不接受该密钥。
Steam Ladder 不认识这个资料。请在 steamladder.com 上打开一次。
Steam Ladder 要求休息一下。应用稍后会再试。
目前无法连接 Steam Ladder。
在统计页面显示排名猎人
目标
来自列表
每隔若干小时
目标列表
用分号分隔,也可以写 50k。加上名字就成了对手:Friend = 40k。对手在两种方式中都有效。
每 … 小时一个目标
显示几个
倒计时
精确到秒
精确到分钟
按天
显示我的称号
速度
自动
由应用测量
Steam 的最近两周
最佳情况(所有位置全天运行)
测量最近 … 天
… 小时后信任测量
测量历史保留 … 天
0 = 永久。历史是每小时一个数字,之后每天一个。
计入免费游戏
计入软件
计入从家庭借来的游戏
向 Steam Ladder 询问我的名次
只把你的 Steam ID 和密钥发送给 steamladder.com。以上所有功能不用它也能工作。
Steam Ladder 密钥
来自你在 steamladder.com 的账户。加密保存。
获取密钥
对手来自
我的国家
全世界
… 小时后再次询问
0 = 仅用按钮。Steam Ladder 自身大约每 8 小时更新一次。
显示几个对手
""",
    "zh-TW": """
排名獵人
總遊玩時間
距離 {goal}
天
小時
分鐘
秒
現在有 {n} 款遊戲正在累計。
現在沒有遊戲在執行,所以倒數停住了。
速度:每天 {hours}({source})。
測量了 {span}
Steam 的最近兩週
{n} 個位置的最佳情況,尚無測量
以這個速度永遠達不到
所有目標都已達成。該設更大的了:在設定中新增。
以現在的遊戲和目標時間,到 {hours} 就結束了。
要達到 {goal},每款遊戲大約需要 {target}。
目標
還差
剩餘時間
大約在
世界
地區
國家
段位
下一級從 {hours} 開始
沒有人在你之上
新人
熱身中
長跑選手
電費帳單的惡夢
椅子征服者
陽光只是傳說
時間收藏家
活化石
鐘錶密語者
鐘錶之主
詢問 Steam Ladder
Steam Ladder({when}):它知道你的 {hours}。
你在國家和世界的名次來自 Steam Ladder。請在設定中開啟。
Steam Ladder 需要你自己的金鑰。請在設定中輸入。
Steam Ladder 不接受該金鑰。
Steam Ladder 不認識這個個人檔案。請在 steamladder.com 上開啟一次。
Steam Ladder 要求休息一下。應用程式稍後會再試。
目前無法連線到 Steam Ladder。
在統計頁面顯示排名獵人
目標
來自清單
每隔若干小時
目標清單
用分號分隔,也可以寫 50k。加上名字就成了對手:Friend = 40k。對手在兩種方式中都有效。
每 … 小時一個目標
顯示幾個
倒數
精確到秒
精確到分鐘
以天計
顯示我的稱號
速度
自動
由應用程式測量
Steam 的最近兩週
最佳情況(所有位置全天執行)
測量最近 … 天
… 小時後信任測量
測量歷史保留 … 天
0 = 永久。歷史是每小時一個數字,之後每天一個。
計入免費遊戲
計入軟體
計入從家庭借來的遊戲
向 Steam Ladder 詢問我的名次
只把你的 Steam ID 和金鑰傳送給 steamladder.com。以上所有功能不用它也能運作。
Steam Ladder 金鑰
來自你在 steamladder.com 的帳號。加密儲存。
取得金鑰
對手來自
我的國家
全世界
… 小時後再次詢問
0 = 僅用按鈕。Steam Ladder 自身大約每 8 小時更新一次。
顯示幾個對手
""",
    "ko": """
순위 사냥꾼
총 플레이 시간
{goal}까지
일
시간
분
초
지금 게임 {n}개가 시간을 쌓고 있습니다.
실행 중인 것이 없어 카운트다운이 멈춰 있습니다.
속도: 하루 {hours} ({source}).
{span} 동안 측정
Steam의 최근 2주
{n}자리 기준 최선의 경우, 아직 측정 없음
이 속도로는 영원히 불가능
모든 목표를 달성했습니다. 설정에서 더 큰 목표를 추가하세요.
지금의 게임과 목표 시간으로는 {hours}에서 끝납니다.
{goal}에 도달하려면 게임마다 약 {target}이 필요합니다.
목표
남은 양
남은 시간
예상 날짜
세계
지역
국가
계급
다음은 {hours}부터
당신 위에는 아무도 없습니다
신입
몸 푸는 중
장거리 주자
전기 요금의 악몽
의자 정복자
햇빛은 소문일 뿐
시간 수집가
살아 있는 화석
시계와 속삭이는 자
시계의 군주
Steam Ladder에 물어보기
Steam Ladder({when}): 당신의 {hours}을 알고 있습니다.
국가와 세계 순위는 Steam Ladder에서 옵니다. 설정에서 켜세요.
Steam Ladder에는 본인의 키가 필요합니다. 설정에 입력하세요.
Steam Ladder가 키를 받아들이지 않습니다.
Steam Ladder가 이 프로필을 모릅니다. steamladder.com에서 한 번 열어 보세요.
Steam Ladder가 휴식을 요청합니다. 앱이 나중에 다시 시도합니다.
지금은 Steam Ladder에 연결할 수 없습니다.
통계 페이지에 순위 사냥꾼 표시
목표
목록에서
일정 시간마다
목표 목록
세미콜론으로 구분하며 50k도 됩니다. 이름을 붙이면 라이벌이 됩니다: Friend = 40k. 라이벌은 두 방식 모두에서 적용됩니다.
… 시간마다 목표 하나
표시할 개수
카운트다운
초 단위까지
분 단위까지
일 단위
내 칭호 표시
속도
자동
앱에서 측정
Steam의 최근 2주
최선의 경우(모든 자리를 하루 종일)
최근 … 일 측정
… 시간 후 측정값 신뢰
측정 기록을 … 일 보관
0 = 영구. 기록은 시간당 숫자 하나, 나중에는 하루에 하나입니다.
무료 게임 포함
소프트웨어 포함
가족에게 빌린 게임 포함
Steam Ladder에 내 순위 묻기
Steam ID와 키만 steamladder.com으로 보냅니다. 위의 모든 기능은 이것 없이도 작동합니다.
Steam Ladder 키
steamladder.com 계정에서 받습니다. 암호화되어 저장됩니다.
키 받기
라이벌 범위
내 국가
전 세계
… 시간 후 다시 묻기
0 = 버튼으로만. Steam Ladder 자체는 약 8시간마다 갱신됩니다.
표시할 라이벌 수
""",
    "ar": """
صياد الترتيب
إجمالي وقت اللعب
حتى {goal}
أيام
ساعات
دقائق
ثوانٍ
عدد الألعاب التي تضيف وقتًا الآن: {n}.
لا شيء يعمل الآن، لذلك توقف العد التنازلي.
الوتيرة: {hours} في اليوم ({source}).
قيست خلال {span}
آخر أسبوعين حسب Steam
أفضل حالة مع {n} من الأماكن، لا قياس بعد
لن يحدث أبدًا بهذه الوتيرة
تحققت كل الأهداف. حان وقت أهداف أكبر: أضفها في الإعدادات.
بألعابك وهدفك الحاليين ينتهي الأمر عند {hours}.
للوصول إلى {goal} تحتاج كل لعبة إلى نحو {target}.
الهدف
المتبقي
الوقت المتبقي
حوالي
العالم
المنطقة
البلد
الرتبة
التالية من {hours}
لا أحد فوقك
وافد جديد
في مرحلة الإحماء
عدّاء المسافات الطويلة
كابوس فاتورة الكهرباء
قاهر الكرسي
ضوء النهار مجرد إشاعة
جامع الوقت
أحفورة حية
هامس الساعات
سيد الساعات
اسأل Steam Ladder
Steam Ladder في {when}: يعرف {hours} لك.
مركزك في البلد والعالم يأتي من Steam Ladder. فعّله في الإعدادات.
يحتاج Steam Ladder إلى مفتاحك الخاص. أدخله في الإعدادات.
لا يقبل Steam Ladder المفتاح.
لا يعرف Steam Ladder هذا الملف الشخصي. افتحه مرة على steamladder.com.
يطلب Steam Ladder استراحة. سيحاول التطبيق لاحقًا.
لا يمكن الوصول إلى Steam Ladder الآن.
إظهار صياد الترتيب في صفحة الإحصاءات
الأهداف
من قائمة
كل عدد من الساعات
قائمة الأهداف
مفصولة بفاصلة منقوطة، ويمكن كتابة 50k. مع اسم يصبح منافسًا: Friend = 40k. المنافسون يُحتسبون في الوضعين.
هدف كل … ساعة
كم هدفًا يظهر
العد التنازلي
حتى الثانية
حتى الدقيقة
بالأيام
إظهار لقبي
الوتيرة
تلقائي
قياس التطبيق
آخر أسبوعين حسب Steam
أفضل حالة (كل الأماكن على مدار الساعة)
القياس على آخر … يومًا
الوثوق بالقياس بعد … ساعة
الاحتفاظ بالسجل المقاس … يومًا
0 = إلى الأبد. السجل رقم واحد كل ساعة، ثم رقم واحد كل يوم.
احتساب الألعاب المجانية
احتساب البرامج
احتساب ألعاب العائلة المستعارة
سؤال Steam Ladder عن مركزي
يرسل معرّف Steam ومفتاحك إلى steamladder.com ولا شيء غير ذلك. كل ما سبق يعمل بدونه.
مفتاح Steam Ladder
يأتي من حسابك على steamladder.com. يُحفظ مشفّرًا.
الحصول على مفتاح
إظهار المنافسين من
بلدي
العالم كله
السؤال مجددًا بعد … ساعة
0 = بالزر فقط. يحدّث Steam Ladder نفسه كل 8 ساعات تقريبًا.
كم منافسًا يظهر
""",
    "hi": """
रैंक शिकारी
कुल खेल समय
{goal} तक
दिन
घंटे
मिनट
सेकंड
अभी {n} गेम समय जोड़ रहे हैं।
कुछ नहीं चल रहा, इसलिए उलटी गिनती रुकी हुई है।
रफ़्तार: रोज़ {hours} ({source})।
{span} में मापा गया
Steam के पिछले दो हफ़्ते
{n} जगहों के साथ सबसे अच्छी स्थिति, अभी कुछ मापा नहीं गया
इस रफ़्तार से कभी नहीं
सभी लक्ष्य पूरे हो गए। अब बड़े लक्ष्य सेटिंग्स में जोड़ें।
अभी के गेम और लक्ष्य के साथ यह {hours} पर ख़त्म हो जाएगा।
{goal} के लिए हर गेम को लगभग {target} चाहिए।
लक्ष्य
अभी बाकी
बचा समय
लगभग
दुनिया
क्षेत्र
देश
पद
अगला {hours} से
आपसे ऊपर कोई नहीं
नया खिलाड़ी
वार्म-अप जारी
लंबी दूरी का धावक
बिजली के बिल का दुःस्वप्न
कुर्सी का विजेता
धूप बस एक अफ़वाह है
समय का संग्रहकर्ता
जीवित जीवाश्म
घड़ियों से बात करने वाला
घड़ियों का स्वामी
Steam Ladder से पूछें
Steam Ladder, {when}: आपके {hours} जानता है।
देश और दुनिया में आपका स्थान Steam Ladder से आता है। इसे सेटिंग्स में चालू करें।
Steam Ladder को आपकी अपनी कुंजी चाहिए। इसे सेटिंग्स में डालें।
Steam Ladder कुंजी स्वीकार नहीं करता।
Steam Ladder इस प्रोफ़ाइल को नहीं जानता। इसे steamladder.com पर एक बार खोलें।
Steam Ladder रुकने को कहता है। ऐप बाद में फिर कोशिश करेगा।
Steam Ladder तक अभी पहुँचा नहीं जा सकता।
आँकड़ों के पेज पर रैंक शिकारी दिखाएँ
लक्ष्य
सूची से
हर कुछ घंटों पर
लक्ष्यों की सूची
सेमीकोलन से अलग करें, 50k भी चलेगा। नाम देने पर वह प्रतिद्वंद्वी बनता है: Friend = 40k। प्रतिद्वंद्वी दोनों तरीकों में गिने जाते हैं।
हर … घंटे पर एक लक्ष्य
कितने दिखाएँ
उलटी गिनती
सेकंड तक
मिनट तक
दिनों में
मेरी उपाधि दिखाएँ
रफ़्तार
अपने आप
ऐप का माप
Steam के पिछले दो हफ़्ते
सबसे अच्छी स्थिति (सभी जगहें चौबीसों घंटे)
पिछले … दिनों का माप लें
… घंटे बाद माप पर भरोसा करें
मापा गया इतिहास … दिन रखें
0 = हमेशा। इतिहास हर घंटे एक संख्या है, बाद में हर दिन एक।
मुफ़्त गेम गिनें
सॉफ़्टवेयर गिनें
परिवार से उधार लिए गेम गिनें
मेरा स्थान Steam Ladder से पूछें
केवल आपकी Steam ID और कुंजी steamladder.com को भेजता है। ऊपर का सब कुछ इसके बिना भी चलता है।
Steam Ladder कुंजी
steamladder.com पर आपके खाते से मिलती है। यह एन्क्रिप्ट करके सहेजी जाती है।
कुंजी लें
प्रतिद्वंद्वी दिखाएँ
मेरे देश से
पूरी दुनिया से
… घंटे बाद फिर पूछें
0 = केवल बटन से। Steam Ladder खुद लगभग हर 8 घंटे में अपडेट होता है।
कितने प्रतिद्वंद्वी दिखाएँ
""",
}

TEXTS = {lang: dict(zip(KEYS, lines.strip("\n").split("\n"), strict=True)) for lang, lines in _LINES.items()}
for _texts in TEXTS.values():
    _texts["rk_section_ladder"] = "Steam Ladder"
