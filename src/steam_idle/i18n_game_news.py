"""Texts of the news and patch notes of the own games (v3.2.4) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of ``KEYS``. The phone apps carry some of them, too (packaging/news_l10n.py).
"""
from __future__ import annotations

KEYS = tuple("""
gn_title gn_hint gn_open gn_all_read gn_view_all gn_view_patch gn_view_news gn_view_press gn_only_unread gn_only_stars
gn_col_date gn_col_title gn_web gn_star gn_unstar gn_hide gn_mark_read gn_mark_unread
gn_sum gn_progress gn_reading gn_empty gn_none gn_pick gn_loading gn_no_text gn_cut
gn_err_net gn_err_busy gn_err_changed gn_plain
gn_on gn_games gn_games_all gn_games_played gn_games_recent
gn_notify gn_notify_off gn_notify_star gn_notify_recent gn_notify_played gn_notify_all
gn_hours_recent gn_hours_played gn_hours_rest gn_most_hour gn_each gn_keep_days gn_bundle
gn_press gn_guess gn_translate gn_open_reads gn_unread gn_hidden gn_unhide
cache_name_game_news cache_desc_game_news
""".split())

_LINES = {
    "en": """
News of your games
Patch notes and news from the makers of your games, as Steam publishes them. No sign-in and no key are needed. Steam is asked game by game: often for what you play, rarely for the rest.
News of this game
Mark all as read
Everything
Patch notes
News
Press
Unread only
Only games with a star
Date
Title
Open on Steam
Give this game a star
Take the star away
Hide the news of this game
Mark as read
Mark as unread
Posts: {n}, unread: {unread}
Games asked so far: {n} of {total}
Asking Steam: {n} of {total} …
Nothing here yet. A large library needs a day or two until every game was asked once. "Look now" starts with the games you play.
Steam has no news for this game.
Choose a post to read it here.
Loading the text …
There is no text for this post here. The page on Steam shows it.
The post is longer. The rest is on Steam.
Steam cannot be reached, trying again later
Steam gives no answer at the moment, the program waits for a while
Steam answers differently than expected
New posts about your games: {n}
Collect the news of my games
Look at:
all games of the library
games I have played
games of the last two weeks
Tell me about news of:
no game
games with a star
games of the last two weeks and with a star
all games I have played
all games
Games with a star and of the last two weeks: every (hours)
Other games I have played: every (hours)
All the rest: every (hours)
Questions to Steam per hour at most
Newest posts per game
Posts leave the list after (days)
Collect news for one message (minutes, 0 = at once)
Also articles of the press
Titles like "Update 1.2" count as patch notes, also without Steam's mark
Show the translated text where there is one
Opening a post marks it as read
Start with unread posts only
Hidden games: {n}
Show hidden games again
News of your games
titles and first words of the latest posts about your games. Emptied, it fills itself again; read marks and stars stay.
""",
    "de": """
Neuigkeiten deiner Spiele
Patchnotes und Neuigkeiten der Hersteller deiner Spiele, so wie Steam sie veröffentlicht. Anmeldung und Schlüssel sind nicht nötig. Steam wird Spiel für Spiel gefragt: oft zu dem, was du spielst, selten zum Rest.
Neuigkeiten zu diesem Spiel
Alles als gelesen markieren
Alles
Patchnotes
Neuigkeiten
Presse
Nur Ungelesenes
Nur Spiele mit Stern
Datum
Titel
Auf Steam öffnen
Diesem Spiel einen Stern geben
Stern wegnehmen
Neuigkeiten dieses Spiels ausblenden
Als gelesen markieren
Als ungelesen markieren
Beiträge: {n}, ungelesen: {unread}
Bisher gefragte Spiele: {n} von {total}
Frage Steam: {n} von {total} …
Hier ist noch nichts. Eine große Bibliothek braucht ein bis zwei Tage, bis jedes Spiel einmal dran war. „Jetzt nachschauen“ beginnt mit den Spielen, die du spielst.
Steam hat keine Neuigkeiten zu diesem Spiel.
Wähle einen Beitrag aus, um ihn hier zu lesen.
Lade den Text …
Zu diesem Beitrag gibt es hier keinen Text. Die Seite auf Steam zeigt ihn.
Der Beitrag ist länger. Der Rest steht auf Steam.
Steam ist nicht erreichbar, neuer Versuch folgt
Steam gibt gerade keine Auskunft, das Programm wartet eine Weile
Steam antwortet anders als erwartet
Neue Beiträge zu deinen Spielen: {n}
Neuigkeiten meiner Spiele sammeln
Nachschauen bei:
allen Spielen der Bibliothek
Spielen, die ich gespielt habe
Spielen der letzten zwei Wochen
Melden bei Neuigkeiten von:
keinem Spiel
Spielen mit Stern
Spielen der letzten zwei Wochen und mit Stern
allen Spielen, die ich gespielt habe
allen Spielen
Spiele mit Stern und der letzten zwei Wochen: alle (Stunden)
Andere gespielte Spiele: alle (Stunden)
Der ganze Rest: alle (Stunden)
Höchstens so viele Fragen an Steam pro Stunde
Neueste Beiträge je Spiel
Beiträge verschwinden aus der Liste nach (Tagen)
Neuigkeiten für eine Meldung sammeln (Minuten, 0 = sofort)
Auch Artikel der Presse
Titel wie „Update 1.2“ zählen als Patchnotes, auch ohne Kennzeichen von Steam
Den übersetzten Text zeigen, wo es einen gibt
Öffnen markiert einen Beitrag als gelesen
Mit ungelesenen Beiträgen beginnen
Ausgeblendete Spiele: {n}
Ausgeblendete Spiele wieder zeigen
Neuigkeiten deiner Spiele
Titel und erste Worte der neuesten Beiträge zu deinen Spielen. Geleert füllt er sich von selbst wieder; Gelesen-Marken und Sterne bleiben.
""",
    "fr": """
Actualités de vos jeux
Notes de patch et actualités des éditeurs de vos jeux, telles que Steam les publie. Ni connexion ni clé ne sont nécessaires. Steam est interrogé jeu par jeu : souvent pour ceux auxquels vous jouez, rarement pour les autres.
Actualités de ce jeu
Tout marquer comme lu
Tout
Notes de patch
Actualités
Presse
Non lus seulement
Seulement les jeux avec étoile
Date
Titre
Ouvrir sur Steam
Donner une étoile à ce jeu
Retirer l'étoile
Masquer les actualités de ce jeu
Marquer comme lu
Marquer comme non lu
Articles : {n}, non lus : {unread}
Jeux interrogés jusqu'ici : {n} sur {total}
Interrogation de Steam : {n} sur {total} …
Rien pour l'instant. Avec une grande bibliothèque, il faut un jour ou deux pour interroger chaque jeu une fois. « Vérifier maintenant » commence par les jeux auxquels vous jouez.
Steam n'a pas d'actualités pour ce jeu.
Choisissez un article pour le lire ici.
Chargement du texte …
Il n'y a pas de texte ici pour cet article. La page sur Steam l'affiche.
L'article est plus long. La suite est sur Steam.
Steam est injoignable, nouvel essai plus tard
Steam ne répond pas pour le moment, le programme attend un peu
Steam répond autrement que prévu
Nouveaux articles sur vos jeux : {n}
Collecter les actualités de mes jeux
Vérifier :
tous les jeux de la bibliothèque
les jeux auxquels j'ai joué
les jeux des deux dernières semaines
Me prévenir des actualités :
d'aucun jeu
des jeux avec étoile
des jeux des deux dernières semaines et avec étoile
de tous les jeux auxquels j'ai joué
de tous les jeux
Jeux avec étoile et des deux dernières semaines : toutes les (heures)
Autres jeux auxquels j'ai joué : toutes les (heures)
Tout le reste : toutes les (heures)
Questions à Steam par heure au maximum
Derniers articles par jeu
Les articles quittent la liste après (jours)
Regrouper les actualités en un message (minutes, 0 = tout de suite)
Aussi les articles de presse
Les titres comme « Update 1.2 » comptent comme notes de patch, même sans la marque de Steam
Afficher le texte traduit s'il existe
Ouvrir un article le marque comme lu
Commencer par les articles non lus
Jeux masqués : {n}
Afficher à nouveau les jeux masqués
Actualités de vos jeux
titres et premiers mots des derniers articles sur vos jeux. Une fois vidé, il se remplit tout seul ; les marques de lecture et les étoiles restent.
""",
    "es": """
Novedades de tus juegos
Notas del parche y novedades de los creadores de tus juegos, tal como Steam las publica. No hacen falta ni inicio de sesión ni clave. A Steam se le pregunta juego por juego: a menudo por lo que juegas, rara vez por el resto.
Novedades de este juego
Marcar todo como leído
Todo
Notas del parche
Novedades
Prensa
Solo no leídos
Solo juegos con estrella
Fecha
Título
Abrir en Steam
Dar una estrella a este juego
Quitar la estrella
Ocultar las novedades de este juego
Marcar como leído
Marcar como no leído
Artículos: {n}, sin leer: {unread}
Juegos consultados hasta ahora: {n} de {total}
Preguntando a Steam: {n} de {total} …
Aquí no hay nada todavía. Con una biblioteca grande se tarda uno o dos días en consultar cada juego una vez. «Mirar ahora» empieza por los juegos a los que juegas.
Steam no tiene novedades de este juego.
Elige un artículo para leerlo aquí.
Cargando el texto …
Aquí no hay texto de este artículo. La página de Steam lo muestra.
El artículo es más largo. El resto está en Steam.
No se puede acceder a Steam, se intentará más tarde
Steam no responde ahora mismo, el programa espera un rato
Steam responde de forma distinta a la esperada
Artículos nuevos sobre tus juegos: {n}
Reunir las novedades de mis juegos
Mirar en:
todos los juegos de la biblioteca
juegos a los que he jugado
juegos de las últimas dos semanas
Avisarme de novedades de:
ningún juego
juegos con estrella
juegos de las últimas dos semanas y con estrella
todos los juegos a los que he jugado
todos los juegos
Juegos con estrella y de las últimas dos semanas: cada (horas)
Otros juegos a los que he jugado: cada (horas)
Todo lo demás: cada (horas)
Preguntas a Steam por hora como máximo
Artículos más recientes por juego
Los artículos salen de la lista tras (días)
Reunir novedades en un mensaje (minutos, 0 = al momento)
También artículos de prensa
Títulos como «Update 1.2» cuentan como notas del parche, también sin la marca de Steam
Mostrar el texto traducido cuando lo hay
Abrir un artículo lo marca como leído
Empezar solo con los no leídos
Juegos ocultos: {n}
Volver a mostrar los juegos ocultos
Novedades de tus juegos
títulos y primeras palabras de los últimos artículos sobre tus juegos. Si se vacía, se llena solo de nuevo; las marcas de lectura y las estrellas se conservan.
""",
    "it": """
Novità dei tuoi giochi
Note sulle patch e novità dei produttori dei tuoi giochi, così come le pubblica Steam. Non servono né accesso né chiave. A Steam si chiede gioco per gioco: spesso per quelli a cui giochi, di rado per gli altri.
Novità di questo gioco
Segna tutto come letto
Tutto
Note sulle patch
Novità
Stampa
Solo non letti
Solo giochi con stella
Data
Titolo
Apri su Steam
Dai una stella a questo gioco
Togli la stella
Nascondi le novità di questo gioco
Segna come letto
Segna come non letto
Articoli: {n}, non letti: {unread}
Giochi chiesti finora: {n} di {total}
Chiedo a Steam: {n} di {total} …
Qui non c'è ancora nulla. Con una libreria grande servono uno o due giorni perché ogni gioco sia stato chiesto una volta. «Controlla ora» comincia dai giochi a cui giochi.
Steam non ha novità per questo gioco.
Scegli un articolo per leggerlo qui.
Carico il testo …
Qui non c'è un testo per questo articolo. La pagina su Steam lo mostra.
L'articolo è più lungo. Il resto è su Steam.
Steam non è raggiungibile, nuovo tentativo più tardi
Steam al momento non risponde, il programma aspetta un po'
Steam risponde in modo diverso dal previsto
Nuovi articoli sui tuoi giochi: {n}
Raccogli le novità dei miei giochi
Guarda in:
tutti i giochi della libreria
giochi a cui ho giocato
giochi delle ultime due settimane
Avvisami delle novità di:
nessun gioco
giochi con stella
giochi delle ultime due settimane e con stella
tutti i giochi a cui ho giocato
tutti i giochi
Giochi con stella e delle ultime due settimane: ogni (ore)
Altri giochi a cui ho giocato: ogni (ore)
Tutto il resto: ogni (ore)
Domande a Steam all'ora al massimo
Articoli più recenti per gioco
Gli articoli lasciano l'elenco dopo (giorni)
Raccogli le novità in un messaggio (minuti, 0 = subito)
Anche articoli della stampa
Titoli come «Update 1.2» contano come note sulle patch, anche senza il segno di Steam
Mostra il testo tradotto dove c'è
Aprire un articolo lo segna come letto
Comincia solo con i non letti
Giochi nascosti: {n}
Mostra di nuovo i giochi nascosti
Novità dei tuoi giochi
titoli e prime parole degli ultimi articoli sui tuoi giochi. Se svuotata, si riempie da sola; i segni di lettura e le stelle restano.
""",
    "pt-BR": """
Novidades dos seus jogos
Notas de atualização e novidades dos criadores dos seus jogos, como o Steam as publica. Não é preciso login nem chave. O Steam é consultado jogo por jogo: muitas vezes sobre o que você joga, raramente sobre o resto.
Novidades deste jogo
Marcar tudo como lido
Tudo
Notas de atualização
Novidades
Imprensa
Só não lidos
Só jogos com estrela
Data
Título
Abrir no Steam
Dar uma estrela a este jogo
Tirar a estrela
Ocultar as novidades deste jogo
Marcar como lido
Marcar como não lido
Artigos: {n}, não lidos: {unread}
Jogos consultados até agora: {n} de {total}
Consultando o Steam: {n} de {total} …
Ainda não há nada aqui. Uma biblioteca grande leva um ou dois dias até cada jogo ser consultado uma vez. "Verificar agora" começa pelos jogos que você joga.
O Steam não tem novidades deste jogo.
Escolha um artigo para ler aqui.
Carregando o texto …
Não há texto deste artigo aqui. A página no Steam o mostra.
O artigo é mais longo. O resto está no Steam.
O Steam não está acessível, nova tentativa mais tarde
O Steam não responde no momento, o programa espera um pouco
O Steam responde de forma diferente do esperado
Artigos novos sobre seus jogos: {n}
Reunir as novidades dos meus jogos
Ver em:
todos os jogos da biblioteca
jogos que joguei
jogos das últimas duas semanas
Avisar sobre novidades de:
nenhum jogo
jogos com estrela
jogos das últimas duas semanas e com estrela
todos os jogos que joguei
todos os jogos
Jogos com estrela e das últimas duas semanas: a cada (horas)
Outros jogos que joguei: a cada (horas)
Todo o resto: a cada (horas)
Perguntas ao Steam por hora, no máximo
Artigos mais recentes por jogo
Os artigos saem da lista após (dias)
Reunir novidades em uma mensagem (minutos, 0 = na hora)
Também artigos da imprensa
Títulos como "Update 1.2" contam como notas de atualização, mesmo sem a marca do Steam
Mostrar o texto traduzido quando houver
Abrir um artigo o marca como lido
Começar só com os não lidos
Jogos ocultos: {n}
Mostrar os jogos ocultos de novo
Novidades dos seus jogos
títulos e primeiras palavras dos últimos artigos sobre seus jogos. Se for esvaziado, enche sozinho de novo; marcas de leitura e estrelas ficam.
""",
    "nl": """
Nieuws over je games
Patchnotes en nieuws van de makers van je games, zoals Steam ze publiceert. Aanmelden en een sleutel zijn niet nodig. Steam wordt game voor game gevraagd: vaak over wat je speelt, zelden over de rest.
Nieuws over deze game
Alles als gelezen markeren
Alles
Patchnotes
Nieuws
Pers
Alleen ongelezen
Alleen games met een ster
Datum
Titel
Openen op Steam
Deze game een ster geven
Ster weghalen
Nieuws over deze game verbergen
Als gelezen markeren
Als ongelezen markeren
Berichten: {n}, ongelezen: {unread}
Tot nu toe gevraagde games: {n} van {total}
Steam wordt gevraagd: {n} van {total} …
Hier is nog niets. Bij een grote bibliotheek duurt het een of twee dagen tot elke game een keer aan de beurt was. "Nu kijken" begint met de games die je speelt.
Steam heeft geen nieuws over deze game.
Kies een bericht om het hier te lezen.
Tekst wordt geladen …
Van dit bericht is hier geen tekst. De pagina op Steam toont die.
Het bericht is langer. De rest staat op Steam.
Steam is niet bereikbaar, later wordt het opnieuw geprobeerd
Steam geeft nu geen antwoord, het programma wacht een tijdje
Steam antwoordt anders dan verwacht
Nieuwe berichten over je games: {n}
Nieuws over mijn games verzamelen
Kijken bij:
alle games van de bibliotheek
games die ik heb gespeeld
games van de laatste twee weken
Melden bij nieuws over:
geen game
games met een ster
games van de laatste twee weken en met een ster
alle games die ik heb gespeeld
alle games
Games met een ster en van de laatste twee weken: elke (uren)
Andere gespeelde games: elke (uren)
Al het andere: elke (uren)
Hoogstens zoveel vragen aan Steam per uur
Nieuwste berichten per game
Berichten verdwijnen uit de lijst na (dagen)
Nieuws voor één melding verzamelen (minuten, 0 = meteen)
Ook artikelen van de pers
Titels als "Update 1.2" tellen als patchnotes, ook zonder het merkteken van Steam
De vertaalde tekst tonen waar die er is
Openen markeert een bericht als gelezen
Beginnen met alleen ongelezen berichten
Verborgen games: {n}
Verborgen games weer tonen
Nieuws over je games
titels en eerste woorden van de nieuwste berichten over je games. Als hij leeg is, vult hij zichzelf weer; leesmarkeringen en sterren blijven.
""",
    "pl": """
Nowości o twoich grach
Opisy łatek i nowości od twórców twoich gier, tak jak publikuje je Steam. Nie trzeba logowania ani klucza. Steam jest pytany gra po grze: często o to, w co grasz, rzadko o resztę.
Nowości o tej grze
Oznacz wszystko jako przeczytane
Wszystko
Opisy łatek
Nowości
Prasa
Tylko nieprzeczytane
Tylko gry z gwiazdką
Data
Tytuł
Otwórz na Steam
Daj tej grze gwiazdkę
Zabierz gwiazdkę
Ukryj nowości o tej grze
Oznacz jako przeczytane
Oznacz jako nieprzeczytane
Wpisy: {n}, nieprzeczytane: {unread}
Dotąd sprawdzone gry: {n} z {total}
Pytam Steam: {n} z {total} …
Na razie nic tu nie ma. Duża biblioteka potrzebuje dnia lub dwóch, zanim każda gra zostanie raz sprawdzona. „Sprawdź teraz” zaczyna od gier, w które grasz.
Steam nie ma nowości o tej grze.
Wybierz wpis, aby przeczytać go tutaj.
Wczytuję tekst …
Nie ma tu tekstu tego wpisu. Pokazuje go strona na Steam.
Wpis jest dłuższy. Reszta jest na Steam.
Steam jest nieosiągalny, ponowna próba później
Steam teraz nie odpowiada, program chwilę zaczeka
Steam odpowiada inaczej, niż oczekiwano
Nowe wpisy o twoich grach: {n}
Zbieraj nowości o moich grach
Sprawdzaj:
wszystkie gry z biblioteki
gry, w które grałem
gry z ostatnich dwóch tygodni
Powiadamiaj o nowościach:
żadnej gry
gier z gwiazdką
gier z ostatnich dwóch tygodni i z gwiazdką
wszystkich gier, w które grałem
wszystkich gier
Gry z gwiazdką i z ostatnich dwóch tygodni: co (godziny)
Inne gry, w które grałem: co (godziny)
Cała reszta: co (godziny)
Najwyżej tyle pytań do Steam na godzinę
Najnowsze wpisy na grę
Wpisy znikają z listy po (dniach)
Zbieraj nowości w jedno powiadomienie (minuty, 0 = od razu)
Także artykuły prasowe
Tytuły takie jak „Update 1.2” liczą się jako opisy łatek, także bez oznaczenia Steam
Pokazuj przetłumaczony tekst, jeśli istnieje
Otwarcie wpisu oznacza go jako przeczytany
Zaczynaj od samych nieprzeczytanych
Ukryte gry: {n}
Pokaż ukryte gry ponownie
Nowości o twoich grach
tytuły i pierwsze słowa najnowszych wpisów o twoich grach. Po opróżnieniu wypełni się sama; oznaczenia przeczytania i gwiazdki zostają.
""",
    "ru": """
Новости ваших игр
Списки изменений и новости от создателей ваших игр, как их публикует Steam. Ни вход, ни ключ не нужны. Steam опрашивается по одной игре: часто о том, во что вы играете, редко об остальном.
Новости этой игры
Отметить всё как прочитанное
Всё
Списки изменений
Новости
Пресса
Только непрочитанные
Только игры со звездой
Дата
Заголовок
Открыть в Steam
Поставить этой игре звезду
Убрать звезду
Скрыть новости этой игры
Отметить как прочитанное
Отметить как непрочитанное
Записей: {n}, непрочитанных: {unread}
Опрошено игр: {n} из {total}
Спрашиваю Steam: {n} из {total} …
Здесь пока ничего нет. Большой библиотеке нужен день или два, пока каждая игра будет опрошена один раз. «Проверить сейчас» начинает с игр, в которые вы играете.
В Steam нет новостей об этой игре.
Выберите запись, чтобы прочитать её здесь.
Загружаю текст …
Здесь нет текста этой записи. Его показывает страница в Steam.
Запись длиннее. Остальное в Steam.
Steam недоступен, новая попытка позже
Steam сейчас не отвечает, программа немного подождёт
Steam отвечает не так, как ожидалось
Новых записей о ваших играх: {n}
Собирать новости моих игр
Проверять:
все игры библиотеки
игры, в которые я играл
игры последних двух недель
Сообщать о новостях:
ни одной игры
игр со звездой
игр последних двух недель и со звездой
всех игр, в которые я играл
всех игр
Игры со звездой и последних двух недель: каждые (часы)
Другие игры, в которые я играл: каждые (часы)
Всё остальное: каждые (часы)
Не больше запросов к Steam в час
Новейших записей на игру
Записи уходят из списка через (дней)
Собирать новости в одно сообщение (минуты, 0 = сразу)
Также статьи прессы
Заголовки вроде «Update 1.2» считаются списком изменений и без отметки Steam
Показывать переведённый текст, если он есть
Открытие отмечает запись как прочитанную
Начинать только с непрочитанных
Скрытых игр: {n}
Снова показать скрытые игры
Новости ваших игр
заголовки и первые слова последних записей о ваших играх. После очистки заполнится сам; отметки о прочтении и звёзды остаются.
""",
    "uk": """
Новини ваших ігор
Списки змін і новини від творців ваших ігор, як їх публікує Steam. Ні вхід, ні ключ не потрібні. Steam опитується по одній грі: часто про те, у що ви граєте, рідко про решту.
Новини цієї гри
Позначити все як прочитане
Усе
Списки змін
Новини
Преса
Лише непрочитані
Лише ігри із зіркою
Дата
Заголовок
Відкрити в Steam
Поставити цій грі зірку
Прибрати зірку
Приховати новини цієї гри
Позначити як прочитане
Позначити як непрочитане
Записів: {n}, непрочитаних: {unread}
Опитано ігор: {n} з {total}
Питаю Steam: {n} з {total} …
Тут поки нічого немає. Великій бібліотеці потрібен день або два, доки кожну гру буде опитано один раз. «Перевірити зараз» починає з ігор, у які ви граєте.
У Steam немає новин про цю гру.
Виберіть запис, щоб прочитати його тут.
Завантажую текст …
Тут немає тексту цього запису. Його показує сторінка в Steam.
Запис довший. Решта в Steam.
Steam недоступний, нова спроба пізніше
Steam зараз не відповідає, програма трохи зачекає
Steam відповідає не так, як очікувалося
Нових записів про ваші ігри: {n}
Збирати новини моїх ігор
Перевіряти:
усі ігри бібліотеки
ігри, у які я грав
ігри останніх двох тижнів
Повідомляти про новини:
жодної гри
ігор із зіркою
ігор останніх двох тижнів і з зіркою
усіх ігор, у які я грав
усіх ігор
Ігри із зіркою та останніх двох тижнів: кожні (години)
Інші ігри, у які я грав: кожні (години)
Усе інше: кожні (години)
Не більше запитів до Steam на годину
Найновіших записів на гру
Записи зникають зі списку через (днів)
Збирати новини в одне повідомлення (хвилини, 0 = одразу)
Також статті преси
Заголовки на кшталт «Update 1.2» вважаються списком змін і без позначки Steam
Показувати перекладений текст, якщо він є
Відкриття позначає запис як прочитаний
Починати лише з непрочитаних
Прихованих ігор: {n}
Знову показати приховані ігри
Новини ваших ігор
заголовки й перші слова останніх записів про ваші ігри. Після очищення заповниться сам; позначки прочитання та зірки залишаються.
""",
    "tr": """
Oyunlarının haberleri
Oyunlarının yapımcılarından yama notları ve haberler, Steam'in yayımladığı gibi. Oturum açmak ve anahtar gerekmez. Steam'e oyun oyun sorulur: oynadıkların için sık, geri kalanı için seyrek.
Bu oyunun haberleri
Tümünü okundu say
Tümü
Yama notları
Haberler
Basın
Yalnızca okunmamışlar
Yalnızca yıldızlı oyunlar
Tarih
Başlık
Steam'de aç
Bu oyuna yıldız ver
Yıldızı kaldır
Bu oyunun haberlerini gizle
Okundu say
Okunmadı say
Yazılar: {n}, okunmamış: {unread}
Şimdiye kadar sorulan oyunlar: {n} / {total}
Steam'e soruluyor: {n} / {total} …
Burada henüz bir şey yok. Büyük bir kütüphanede her oyunun bir kez sorulması bir iki gün sürer. "Şimdi bak" oynadığın oyunlarla başlar.
Steam'de bu oyunla ilgili haber yok.
Burada okumak için bir yazı seç.
Metin yükleniyor …
Bu yazının metni burada yok. Steam'deki sayfa gösterir.
Yazı daha uzun. Geri kalanı Steam'de.
Steam'e ulaşılamıyor, daha sonra yeniden denenecek
Steam şu anda yanıt vermiyor, program bir süre bekliyor
Steam beklenenden farklı yanıt veriyor
Oyunların hakkında yeni yazılar: {n}
Oyunlarımın haberlerini topla
Bakılacak oyunlar:
kütüphanedeki tüm oyunlar
oynadığım oyunlar
son iki haftanın oyunları
Haberlerini bildir:
hiçbir oyunun
yıldızlı oyunların
son iki haftanın ve yıldızlı oyunların
oynadığım tüm oyunların
tüm oyunların
Yıldızlı ve son iki haftanın oyunları: her (saat)
Oynadığım diğer oyunlar: her (saat)
Geri kalan hepsi: her (saat)
Steam'e saatte en fazla soru
Oyun başına en yeni yazılar
Yazılar listeden şu kadar sonra çıkar (gün)
Haberleri tek mesajda topla (dakika, 0 = hemen)
Basın yazıları da
"Update 1.2" gibi başlıklar Steam işareti olmasa da yama notu sayılır
Varsa çevrilmiş metni göster
Açmak yazıyı okundu sayar
Yalnızca okunmamışlarla başla
Gizli oyunlar: {n}
Gizli oyunları yeniden göster
Oyunlarının haberleri
oyunların hakkındaki en yeni yazıların başlıkları ve ilk sözcükleri. Boşaltılırsa kendiliğinden yeniden dolar; okundu işaretleri ve yıldızlar kalır.
""",
    "ja": """
あなたのゲームのニュース
Steam が公開している、あなたのゲームの制作元からのパッチノートとニュースです。サインインもキーも不要です。Steam には 1 本ずつ問い合わせます。遊んでいるゲームは頻繁に、それ以外はたまに確認します。
このゲームのニュース
すべて既読にする
すべて
パッチノート
ニュース
プレス
未読のみ
スター付きのゲームのみ
日付
タイトル
Steam で開く
このゲームにスターを付ける
スターを外す
このゲームのニュースを隠す
既読にする
未読にする
記事: {n}、未読: {unread}
これまでに確認したゲーム: {n} / {total}
Steam に問い合わせ中: {n} / {total} …
まだ何もありません。大きなライブラリでは、すべてのゲームを一度確認するまでに 1～2 日かかります。「今すぐ確認」は遊んでいるゲームから始めます。
Steam にこのゲームのニュースはありません。
記事を選ぶとここで読めます。
本文を読み込み中 …
この記事の本文はここにはありません。Steam のページで表示できます。
記事には続きがあります。残りは Steam にあります。
Steam に接続できません。後でもう一度試します
Steam は現在応答していません。しばらく待ちます
Steam の応答が想定と異なります
あなたのゲームの新しい記事: {n}
自分のゲームのニュースを集める
確認するゲーム:
ライブラリのすべてのゲーム
遊んだことのあるゲーム
最近 2 週間のゲーム
ニュースを知らせるゲーム:
なし
スター付きのゲーム
最近 2 週間のゲームとスター付きのゲーム
遊んだことのあるすべてのゲーム
すべてのゲーム
スター付きと最近 2 週間のゲーム: 確認の間隔（時間）
そのほかの遊んだゲーム: 確認の間隔（時間）
残りすべて: 確認の間隔（時間）
Steam への問い合わせの上限（1 時間あたり）
ゲームごとの最新記事の数
記事を一覧に残す日数
ニュースを 1 つの通知にまとめる（分、0 = すぐ）
プレスの記事も含める
「Update 1.2」のようなタイトルは Steam の印がなくてもパッチノートとみなす
翻訳された本文があれば表示する
開いた記事を既読にする
未読の記事だけで始める
隠したゲーム: {n}
隠したゲームを再び表示
あなたのゲームのニュース
あなたのゲームの最新記事のタイトルと冒頭部分。空にしても自動でまた集まります。既読の印とスターは残ります。
""",
    "zh-CN": """
你的游戏的新闻
你的游戏开发商发布的补丁说明和新闻，与 Steam 上公布的一致。无需登录，也无需密钥。程序逐个游戏询问 Steam：你在玩的经常查看，其余的偶尔查看。
此游戏的新闻
全部标为已读
全部
补丁说明
新闻
媒体
仅未读
仅带星标的游戏
日期
标题
在 Steam 上打开
给此游戏加星标
取消星标
隐藏此游戏的新闻
标为已读
标为未读
文章：{n}，未读：{unread}
目前已询问的游戏：{n} / {total}
正在询问 Steam：{n} / {total} …
这里还没有内容。库很大时，要一两天才能把每个游戏都询问一遍。“立即检查”会从你在玩的游戏开始。
Steam 上没有此游戏的新闻。
选择一篇文章即可在此阅读。
正在加载正文 …
这里没有此文章的正文。Steam 上的页面会显示。
文章更长。其余部分在 Steam 上。
无法连接 Steam，稍后重试
Steam 目前没有答复，程序会等待一段时间
Steam 的答复与预期不同
你的游戏的新文章：{n}
收集我的游戏的新闻
查看：
库中的所有游戏
我玩过的游戏
最近两周的游戏
有新闻时通知我：
不通知
带星标的游戏
最近两周的游戏和带星标的游戏
我玩过的所有游戏
所有游戏
带星标和最近两周的游戏：每隔（小时）
其他玩过的游戏：每隔（小时）
其余所有游戏：每隔（小时）
每小时最多询问 Steam 的次数
每个游戏的最新文章数
文章在列表中保留（天）
把新闻合并为一条消息（分钟，0 = 立即）
也包括媒体文章
“Update 1.2”之类的标题即使没有 Steam 标记也算补丁说明
有译文时显示译文
打开文章即标为已读
开始时只显示未读
隐藏的游戏：{n}
重新显示隐藏的游戏
你的游戏的新闻
你的游戏最新文章的标题和开头。清空后会自动重新填充；已读标记和星标会保留。
""",
    "zh-TW": """
你的遊戲的新聞
你的遊戲開發商發布的更新說明和新聞，與 Steam 上公布的一致。無需登入，也無需金鑰。程式逐一遊戲詢問 Steam：你在玩的經常查看，其餘的偶爾查看。
此遊戲的新聞
全部標為已讀
全部
更新說明
新聞
媒體
僅未讀
僅有星號的遊戲
日期
標題
在 Steam 上開啟
為此遊戲加上星號
移除星號
隱藏此遊戲的新聞
標為已讀
標為未讀
文章：{n}，未讀：{unread}
目前已詢問的遊戲：{n} / {total}
正在詢問 Steam：{n} / {total} …
這裡還沒有內容。收藏庫很大時，要一兩天才能把每款遊戲都詢問一遍。「立即檢查」會從你在玩的遊戲開始。
Steam 上沒有此遊戲的新聞。
選擇一篇文章即可在此閱讀。
正在載入內文 …
這裡沒有此文章的內文。Steam 上的頁面會顯示。
文章更長。其餘部分在 Steam 上。
無法連線到 Steam，稍後重試
Steam 目前沒有答覆，程式會等待一段時間
Steam 的答覆與預期不同
你的遊戲的新文章：{n}
收集我的遊戲的新聞
查看：
收藏庫中的所有遊戲
我玩過的遊戲
最近兩週的遊戲
有新聞時通知我：
不通知
有星號的遊戲
最近兩週的遊戲和有星號的遊戲
我玩過的所有遊戲
所有遊戲
有星號和最近兩週的遊戲：每隔（小時）
其他玩過的遊戲：每隔（小時）
其餘所有遊戲：每隔（小時）
每小時最多詢問 Steam 的次數
每款遊戲的最新文章數
文章在清單中保留（天）
把新聞合併為一則訊息（分鐘，0 = 立即）
也包括媒體文章
「Update 1.2」之類的標題即使沒有 Steam 標記也算更新說明
有譯文時顯示譯文
開啟文章即標為已讀
開始時只顯示未讀
隱藏的遊戲：{n}
重新顯示隱藏的遊戲
你的遊戲的新聞
你的遊戲最新文章的標題和開頭。清空後會自動重新填入；已讀標記和星號會保留。
""",
    "ko": """
내 게임 소식
내 게임 제작사의 패치 노트와 소식을 Steam에 올라온 그대로 보여 줍니다. 로그인도 키도 필요 없습니다. Steam에는 게임을 하나씩 물어봅니다. 플레이하는 게임은 자주, 나머지는 가끔 확인합니다.
이 게임의 소식
모두 읽음으로 표시
전체
패치 노트
소식
언론
읽지 않은 것만
별표한 게임만
날짜
제목
Steam에서 열기
이 게임에 별표하기
별표 빼기
이 게임의 소식 숨기기
읽음으로 표시
읽지 않음으로 표시
글: {n}, 읽지 않음: {unread}
지금까지 확인한 게임: {n} / {total}
Steam에 묻는 중: {n} / {total} …
아직 아무것도 없습니다. 라이브러리가 크면 모든 게임을 한 번씩 확인하는 데 하루 이틀 걸립니다. "지금 확인"은 플레이하는 게임부터 시작합니다.
Steam에 이 게임의 소식이 없습니다.
글을 고르면 여기서 읽을 수 있습니다.
본문을 불러오는 중 …
이 글의 본문은 여기에 없습니다. Steam 페이지에서 볼 수 있습니다.
글이 더 깁니다. 나머지는 Steam에 있습니다.
Steam에 연결할 수 없습니다. 나중에 다시 시도합니다
Steam이 지금 답하지 않습니다. 프로그램이 잠시 기다립니다
Steam의 답이 예상과 다릅니다
내 게임의 새 글: {n}
내 게임의 소식 모으기
확인할 게임:
라이브러리의 모든 게임
플레이한 게임
최근 2주간의 게임
소식을 알릴 게임:
없음
별표한 게임
최근 2주간의 게임과 별표한 게임
플레이한 모든 게임
모든 게임
별표한 게임과 최근 2주간의 게임: 확인 간격(시간)
그 밖에 플레이한 게임: 확인 간격(시간)
나머지 전부: 확인 간격(시간)
시간당 Steam에 묻는 최대 횟수
게임당 최신 글 수
글을 목록에 두는 기간(일)
소식을 알림 하나로 모으기(분, 0 = 바로)
언론 기사도 포함
"Update 1.2" 같은 제목은 Steam 표시가 없어도 패치 노트로 보기
번역된 본문이 있으면 보여 주기
글을 열면 읽음으로 표시
읽지 않은 글만으로 시작
숨긴 게임: {n}
숨긴 게임 다시 표시
내 게임 소식
내 게임 최신 글의 제목과 첫 부분. 비워도 저절로 다시 채워지며, 읽음 표시와 별표는 남습니다.
""",
    "ar": """
أخبار ألعابك
ملاحظات التحديثات والأخبار من صانعي ألعابك كما تنشرها Steam. لا حاجة إلى تسجيل دخول ولا إلى مفتاح. تُسأل Steam لعبةً لعبة: كثيرًا عمّا تلعبه، ونادرًا عن الباقي.
أخبار هذه اللعبة
تعليم الكل كمقروء
الكل
ملاحظات التحديثات
الأخبار
الصحافة
غير المقروء فقط
الألعاب ذات النجمة فقط
التاريخ
العنوان
فتح على Steam
أعطِ هذه اللعبة نجمة
إزالة النجمة
إخفاء أخبار هذه اللعبة
تعليم كمقروء
تعليم كغير مقروء
المقالات: {n}، غير المقروء: {unread}
الألعاب التي سُئل عنها حتى الآن: {n} من {total}
جارٍ سؤال Steam: {n} من {total} …
لا شيء هنا بعد. تحتاج المكتبة الكبيرة إلى يوم أو يومين حتى يُسأل عن كل لعبة مرة. يبدأ زر «انظر الآن» بالألعاب التي تلعبها.
لا أخبار لدى Steam عن هذه اللعبة.
اختر مقالًا لقراءته هنا.
جارٍ تحميل النص …
لا نص لهذا المقال هنا. تعرضه الصفحة على Steam.
المقال أطول. البقية على Steam.
تعذّر الوصول إلى Steam، ستُعاد المحاولة لاحقًا
لا ترد Steam الآن، سينتظر البرنامج بعض الوقت
ترد Steam بشكل مختلف عن المتوقع
مقالات جديدة عن ألعابك: {n}
جمع أخبار ألعابي
التحقق من:
كل ألعاب المكتبة
الألعاب التي لعبتها
ألعاب آخر أسبوعين
أخبرني بأخبار:
لا شيء
الألعاب ذات النجمة
ألعاب آخر أسبوعين وذات النجمة
كل الألعاب التي لعبتها
كل الألعاب
الألعاب ذات النجمة وألعاب آخر أسبوعين: كل (ساعات)
الألعاب الأخرى التي لعبتها: كل (ساعات)
كل الباقي: كل (ساعات)
أقصى عدد أسئلة إلى Steam في الساعة
أحدث المقالات لكل لعبة
تغادر المقالات القائمة بعد (أيام)
جمع الأخبار في رسالة واحدة (دقائق، 0 = فورًا)
مقالات الصحافة أيضًا
تُعد العناوين مثل «Update 1.2» ملاحظات تحديث حتى دون علامة Steam
عرض النص المترجم إن وُجد
فتح المقال يعلّمه كمقروء
البدء بغير المقروء فقط
الألعاب المخفية: {n}
إظهار الألعاب المخفية من جديد
أخبار ألعابك
عناوين أحدث المقالات عن ألعابك وكلماتها الأولى. إذا أُفرغت امتلأت من جديد تلقائيًا، وتبقى علامات القراءة والنجوم.
""",
    "hi": """
आपके गेम की ख़बरें
आपके गेम बनाने वालों के पैच नोट्स और ख़बरें, जैसे Steam उन्हें प्रकाशित करता है। न साइन-इन चाहिए, न कुंजी। Steam से एक-एक गेम के बारे में पूछा जाता है: जो आप खेलते हैं उसके बारे में अक्सर, बाक़ी के बारे में कभी-कभी।
इस गेम की ख़बरें
सब पढ़ा हुआ मानें
सब कुछ
पैच नोट्स
ख़बरें
प्रेस
सिर्फ़ बिना पढ़े
सिर्फ़ तारे वाले गेम
तारीख़
शीर्षक
Steam पर खोलें
इस गेम को तारा दें
तारा हटाएँ
इस गेम की ख़बरें छिपाएँ
पढ़ा हुआ मानें
बिना पढ़ा मानें
लेख: {n}, बिना पढ़े: {unread}
अब तक पूछे गए गेम: {total} में से {n}
Steam से पूछा जा रहा है: {total} में से {n} …
यहाँ अभी कुछ नहीं है। बड़ी लाइब्रेरी में हर गेम की एक बार बारी आने में एक-दो दिन लगते हैं। "अभी देखें" उन गेम से शुरू होता है जो आप खेलते हैं।
Steam पर इस गेम की कोई ख़बर नहीं है।
यहाँ पढ़ने के लिए कोई लेख चुनें।
टेक्स्ट लोड हो रहा है …
इस लेख का टेक्स्ट यहाँ नहीं है। Steam का पेज उसे दिखाता है।
लेख और लंबा है। बाक़ी Steam पर है।
Steam से संपर्क नहीं हो रहा, बाद में फिर कोशिश होगी
Steam अभी जवाब नहीं दे रहा, प्रोग्राम कुछ देर रुकेगा
Steam का जवाब उम्मीद से अलग है
आपके गेम के नए लेख: {n}
मेरे गेम की ख़बरें इकट्ठा करें
किन्हें देखें:
लाइब्रेरी के सभी गेम
जो गेम मैंने खेले हैं
पिछले दो हफ़्तों के गेम
किनकी ख़बर बताएँ:
किसी गेम की नहीं
तारे वाले गेम
पिछले दो हफ़्तों के और तारे वाले गेम
सभी गेम जो मैंने खेले हैं
सभी गेम
तारे वाले और पिछले दो हफ़्तों के गेम: हर (घंटे)
बाक़ी खेले हुए गेम: हर (घंटे)
बाक़ी सब: हर (घंटे)
Steam से प्रति घंटा ज़्यादा से ज़्यादा सवाल
प्रति गेम सबसे नए लेख
लेख सूची से हटते हैं इतने बाद (दिन)
ख़बरें एक संदेश में इकट्ठा करें (मिनट, 0 = तुरंत)
प्रेस के लेख भी
"Update 1.2" जैसे शीर्षक Steam के निशान के बिना भी पैच नोट्स माने जाएँ
जहाँ अनुवाद हो, वहाँ अनुवाद दिखाएँ
खोलने पर लेख पढ़ा हुआ माना जाए
सिर्फ़ बिना पढ़े लेखों से शुरू करें
छिपाए गए गेम: {n}
छिपाए गए गेम फिर दिखाएँ
आपके गेम की ख़बरें
आपके गेम के नए लेखों के शीर्षक और पहले शब्द। ख़ाली करने पर अपने आप फिर भर जाता है; पढ़े हुए के निशान और तारे बने रहते हैं।
""",
}

TEXTS = {lang: dict(zip(KEYS, text.strip().split("\n"), strict=True)) for lang, text in _LINES.items()}
