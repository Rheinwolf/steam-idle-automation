"""Texts of the welcome screen (v4.3.0) in all 17 languages, merged into :data:`i18n.TEXTS`.

``KEYS`` names the lines of every language block, in the same order.
"""
from __future__ import annotations

KEYS = """wel_subtitle wel_skip wel_title wel_text
wel_language wel_window wel_window_qt wel_window_classic wel_design
wel_account wel_account_pick wel_account_none wel_account_set
wel_key wel_key_text wel_key_get wel_id_bad wel_key_bad
wel_next wel_back wel_start wel_start_now wel_tour wel_skip_tour wel_close wel_opening
wel_room_run wel_room_unlock wel_room_grab wel_room_relax
wel_text_run wel_text_unlock wel_text_grab wel_text_relax
wel_unlocked wel_free wel_check_start wel_check_play wel_check_update wel_check_phone
wel_group wel_group_hint wel_replay
welcome_show welcome_show_first welcome_show_always welcome_show_never
welcome_animation welcome_intro welcome_tour
welcome_time welcome_time_story welcome_time_clock welcome_time_day welcome_time_night
welcome_cat welcome_cat_ginger welcome_cat_grey welcome_cat_black welcome_cat_none welcome_camera
welcome_pick welcome_pick_played welcome_pick_random
welcome_pictures welcome_speed welcome_fps welcome_auto_seconds
welcome_skip_games""".split()

_BLOCKS = {
"en": """
Your library works. You don't.
Click or press a key to skip
Welcome
Three small choices, then your games get to work. You can change everything later in the settings.
Language
Window
New
Classic
Design
Your Steam account
Found on this computer. Which one should be used? No password needed.
No Steam account was found on this computer. Enter your 17-digit SteamID64, or leave it empty and do it later.
This account is already set up. You can change it later in the settings.
Steam Web API key (optional)
With it the program knows your whole library and your exact playtime. It is stored encrypted on this computer only.
Get a key
A SteamID64 has 17 digits and starts with 7656.
A key has exactly 32 characters.
Next
Back
Let's go
Start now
Watch the introduction
Skip the introduction
Close
Opening the window …
The night shift begins
Trophies for the shelf
You've got mail
Closing time
Up to 32 games collect playtime and trading cards at the same time. No game is really started, your graphics card stays bored.
Achievements one by one, at a pace you choose. If you like, as slowly as if you had played it all yourself.
Free games and packages go straight into your library, with a filter for what you never wanted anyway.
Start with the computer, pause while you play, control it from your phone: everything is possible, nothing is a must.
Achievement unlocked
free
Starts with the computer
Pauses while you play
Keeps itself up to date
Can be controlled by phone
Welcome screen
The screen before the program window, with pictures from your own library. It never opens at an automatic start or after an update.
Watch it now
Show the welcome screen
Only the first time
At every start
Never
Animations
Opening with the logo
Introduction with four pages
Time of day in the room
Moves from afternoon to night
Like the real clock
Always day
Always night
The cat
Ginger
Grey
Black
No cat (it will remember this)
Camera moves through the room
Which games
Most played first
Random mix
Number of pictures
Speed of the animations (%)
Pictures per second, at most
Continue by itself after … seconds (0 = wait for the button)
Never show these games (AppIDs)
""",
"de": """
Deine Bibliothek arbeitet. Du nicht.
Klick oder Taste zum Überspringen
Willkommen
Drei kleine Entscheidungen, dann gehen deine Spiele arbeiten. Alles lässt sich später in den Einstellungen ändern.
Sprache
Fenster
Neu
Klassisch
Design
Dein Steam-Konto
Auf diesem Computer gefunden. Welches soll es sein? Ein Passwort ist nicht nötig.
Auf diesem Computer wurde kein Steam-Konto gefunden. Trag deine 17-stellige SteamID64 ein oder lass das Feld leer und hol es später nach.
Dieses Konto ist schon eingestellt. Ändern kannst du es später in den Einstellungen.
Steam-Web-API-Key (freiwillig)
Damit kennt das Programm deine ganze Bibliothek und deine genaue Spielzeit. Er wird verschlüsselt und nur auf diesem Computer gespeichert.
Key holen
Eine SteamID64 hat 17 Ziffern und beginnt mit 7656.
Ein Key hat genau 32 Zeichen.
Weiter
Zurück
Los geht's
Gleich starten
Einführung ansehen
Einführung überspringen
Schließen
Das Fenster wird geöffnet …
Die Nachtschicht beginnt
Pokale fürs Regal
Post ist da
Feierabend
Bis zu 32 Spiele sammeln gleichzeitig Spielzeit und Sammelkarten. Kein Spiel wird wirklich gestartet, deine Grafikkarte langweilt sich weiter.
Achievements nacheinander, in dem Tempo, das du vorgibst. Auf Wunsch so gemächlich, als hättest du alles selbst durchgespielt.
Gratisspiele und Gratis-Pakete landen direkt in deiner Bibliothek, mit Filter für alles, was du ohnehin nie wolltest.
Mit dem PC starten, beim Spielen pausieren, vom Handy steuern: Alles kann, nichts muss.
Achievement freigeschaltet
gratis
Startet mit dem PC
Macht Pause, wenn du spielst
Hält sich selbst aktuell
Lässt sich vom Handy steuern
Willkommensbildschirm
Der Bildschirm vor dem Programmfenster, mit Bildern aus deiner eigenen Bibliothek. Beim Autostart und nach einem Update öffnet er sich nie.
Jetzt ansehen
Willkommensbildschirm zeigen
Nur beim ersten Mal
Bei jedem Start
Nie
Animationen
Vorspann mit dem Logo
Einführung mit vier Seiten
Tageszeit im Zimmer
Wandert vom Nachmittag zur Nacht
Wie die echte Uhr
Immer Tag
Immer Nacht
Die Katze
Rot getigert
Grau
Schwarz
Keine Katze (sie merkt sich das)
Kamerafahrten durchs Zimmer
Welche Spiele
Meistgespielte zuerst
Bunt gemischt
Anzahl der Bilder
Tempo der Animationen (%)
Bilder pro Sekunde, höchstens
Von selbst weiter nach … Sekunden (0 = nie)
Diese Spiele nie zeigen (AppIDs)
""",
"fr": """
Votre bibliothèque travaille. Pas vous.
Cliquez ou appuyez sur une touche pour passer
Bienvenue
Trois petits choix, puis vos jeux se mettent au travail. Tout peut être modifié plus tard dans les paramètres.
Langue
Fenêtre
Nouvelle
Classique
Design
Votre compte Steam
Trouvés sur cet ordinateur. Lequel utiliser ? Aucun mot de passe n'est nécessaire.
Aucun compte Steam n'a été trouvé sur cet ordinateur. Saisissez votre SteamID64 à 17 chiffres ou laissez le champ vide pour plus tard.
Ce compte est déjà configuré. Vous pourrez le changer plus tard dans les paramètres.
Clé API Web Steam (facultatif)
Grâce à elle, le programme connaît toute votre bibliothèque et votre temps de jeu exact. Elle est stockée chiffrée, uniquement sur cet ordinateur.
Obtenir une clé
Un SteamID64 comporte 17 chiffres et commence par 7656.
Une clé comporte exactement 32 caractères.
Suivant
Retour
C'est parti
Démarrer maintenant
Voir l'introduction
Passer l'introduction
Fermer
Ouverture de la fenêtre …
L'équipe de nuit commence
Des trophées pour l'étagère
Vous avez du courrier
Fin de journée
Jusqu'à 32 jeux accumulent en même temps du temps de jeu et des cartes. Aucun jeu n'est vraiment lancé, votre carte graphique continue de s'ennuyer.
Les succès un par un, au rythme que vous choisissez. Si vous voulez, aussi lentement que si vous aviez tout joué vous-même.
Les jeux et packs gratuits arrivent directement dans votre bibliothèque, avec un filtre pour ce que vous n'avez jamais voulu.
Démarrer avec l'ordinateur, faire une pause quand vous jouez, piloter depuis le téléphone : tout est possible, rien n'est obligatoire.
Succès débloqué
gratuit
Démarre avec l'ordinateur
Fait une pause quand vous jouez
Se met à jour tout seul
Se pilote depuis le téléphone
Écran d'accueil
L'écran avant la fenêtre du programme, avec des images de votre propre bibliothèque. Il ne s'ouvre jamais au démarrage automatique ni après une mise à jour.
Voir maintenant
Afficher l'écran d'accueil
Seulement la première fois
À chaque démarrage
Jamais
Animations
Ouverture avec le logo
Introduction en quatre pages
Heure dans la chambre
Passe de l'après-midi à la nuit
Comme la vraie horloge
Toujours le jour
Toujours la nuit
Le chat
Roux
Gris
Noir
Pas de chat (il s'en souviendra)
La caméra se déplace dans la chambre
Quels jeux
Les plus joués d'abord
Mélange aléatoire
Nombre d'images
Vitesse des animations (%)
Images par seconde, au maximum
Continuer tout seul après … secondes (0 = attendre le bouton)
Ne jamais montrer ces jeux (AppID)
""",
"es": """
Tu biblioteca trabaja. Tú no.
Haz clic o pulsa una tecla para saltar
Te damos la bienvenida
Tres pequeñas decisiones y tus juegos se ponen a trabajar. Todo se puede cambiar después en los ajustes.
Idioma
Ventana
Nueva
Clásica
Diseño
Tu cuenta de Steam
Encontradas en este ordenador. ¿Cuál quieres usar? No hace falta contraseña.
No se encontró ninguna cuenta de Steam en este ordenador. Escribe tu SteamID64 de 17 cifras o deja el campo vacío y hazlo más tarde.
Esta cuenta ya está configurada. Puedes cambiarla después en los ajustes.
Clave de la API web de Steam (opcional)
Con ella el programa conoce toda tu biblioteca y tu tiempo de juego exacto. Se guarda cifrada y solo en este ordenador.
Obtener clave
Un SteamID64 tiene 17 cifras y empieza por 7656.
Una clave tiene exactamente 32 caracteres.
Siguiente
Atrás
Vamos allá
Empezar ya
Ver la introducción
Saltar la introducción
Cerrar
Abriendo la ventana …
Empieza el turno de noche
Trofeos para la estantería
Tienes correo
Fin de la jornada
Hasta 32 juegos acumulan a la vez tiempo de juego y cromos. Ningún juego se inicia de verdad, tu tarjeta gráfica sigue aburriéndose.
Los logros uno a uno, al ritmo que tú marques. Si quieres, tan despacio como si lo hubieras jugado todo.
Los juegos y paquetes gratis van directos a tu biblioteca, con un filtro para lo que nunca quisiste.
Arrancar con el ordenador, pausar mientras juegas, controlar desde el móvil: todo es posible, nada es obligatorio.
Logro desbloqueado
gratis
Arranca con el ordenador
Hace una pausa cuando juegas
Se actualiza solo
Se controla desde el móvil
Pantalla de bienvenida
La pantalla que sale antes de la ventana del programa, con imágenes de tu propia biblioteca. Nunca se abre en el inicio automático ni tras una actualización.
Ver ahora
Mostrar la pantalla de bienvenida
Solo la primera vez
En cada inicio
Nunca
Animaciones
Apertura con el logotipo
Introducción de cuatro páginas
Hora del día en la habitación
Pasa de la tarde a la noche
Como el reloj real
Siempre de día
Siempre de noche
El gato
Naranja
Gris
Negro
Sin gato (se acordará)
La cámara recorre la habitación
Qué juegos
Primero los más jugados
Mezcla al azar
Número de imágenes
Velocidad de las animaciones (%)
Imágenes por segundo, como máximo
Continuar solo tras … segundos (0 = esperar al botón)
No mostrar nunca estos juegos (AppID)
""",
"it": """
La tua libreria lavora. Tu no.
Fai clic o premi un tasto per saltare
Ti diamo il benvenuto
Tre piccole scelte, poi i tuoi giochi si mettono al lavoro. Tutto si può cambiare in seguito nelle impostazioni.
Lingua
Finestra
Nuova
Classica
Design
Il tuo account Steam
Trovati su questo computer. Quale vuoi usare? Non serve la password.
Su questo computer non è stato trovato alcun account Steam. Inserisci il tuo SteamID64 di 17 cifre oppure lascia vuoto e fallo più tardi.
Questo account è già impostato. Puoi cambiarlo in seguito nelle impostazioni.
Chiave API Web di Steam (facoltativa)
Con questa il programma conosce tutta la tua libreria e il tuo tempo di gioco esatto. Viene salvata cifrata e solo su questo computer.
Ottieni una chiave
Uno SteamID64 ha 17 cifre e inizia con 7656.
Una chiave ha esattamente 32 caratteri.
Avanti
Indietro
Si parte
Avvia subito
Guarda l'introduzione
Salta l'introduzione
Chiudi
Apertura della finestra …
Comincia il turno di notte
Trofei per lo scaffale
C'è posta per te
Fine giornata
Fino a 32 giochi accumulano insieme tempo di gioco e carte. Nessun gioco viene davvero avviato, la tua scheda grafica continua ad annoiarsi.
Gli achievement uno alla volta, al ritmo che scegli tu. Se vuoi, con la calma di chi ha giocato tutto da solo.
Giochi e pacchetti gratuiti finiscono subito nella tua libreria, con un filtro per ciò che non hai mai voluto.
Partire con il computer, fermarsi mentre giochi, comandare dal telefono: tutto si può, niente è obbligatorio.
Achievement sbloccato
gratis
Si avvia con il computer
Si ferma quando giochi
Si aggiorna da solo
Si comanda dal telefono
Schermata di benvenuto
La schermata prima della finestra del programma, con immagini della tua libreria. Non si apre mai con l'avvio automatico né dopo un aggiornamento.
Guarda ora
Mostra la schermata di benvenuto
Solo la prima volta
A ogni avvio
Mai
Animazioni
Apertura con il logo
Introduzione in quattro pagine
Ora del giorno nella stanza
Passa dal pomeriggio alla notte
Come l'orologio reale
Sempre giorno
Sempre notte
Il gatto
Rosso
Grigio
Nero
Nessun gatto (se ne ricorderà)
La telecamera si muove nella stanza
Quali giochi
Prima i più giocati
Misto casuale
Numero di immagini
Velocità delle animazioni (%)
Immagini al secondo, al massimo
Continua da solo dopo … secondi (0 = attendi il pulsante)
Non mostrare mai questi giochi (AppID)
""",
"pt-BR": """
Sua biblioteca trabalha. Você não.
Clique ou aperte uma tecla para pular
Boas-vindas
Três pequenas escolhas e seus jogos começam a trabalhar. Tudo pode ser mudado depois nas configurações.
Idioma
Janela
Nova
Clássica
Design
Sua conta Steam
Encontradas neste computador. Qual deve ser usada? Não é preciso senha.
Nenhuma conta Steam foi encontrada neste computador. Digite seu SteamID64 de 17 dígitos ou deixe vazio e faça isso depois.
Esta conta já está configurada. Você pode mudá-la depois nas configurações.
Chave da API Web do Steam (opcional)
Com ela o programa conhece toda a sua biblioteca e seu tempo de jogo exato. Ela é salva criptografada e só neste computador.
Obter chave
Um SteamID64 tem 17 dígitos e começa com 7656.
Uma chave tem exatamente 32 caracteres.
Avançar
Voltar
Vamos lá
Começar já
Ver a introdução
Pular a introdução
Fechar
Abrindo a janela …
Começa o turno da noite
Troféus para a prateleira
Chegou correio
Fim do expediente
Até 32 jogos acumulam tempo de jogo e cartas ao mesmo tempo. Nenhum jogo é aberto de verdade, sua placa de vídeo continua entediada.
Conquistas uma a uma, no ritmo que você escolher. Se quiser, tão devagar como se você tivesse jogado tudo.
Jogos e pacotes grátis vão direto para a sua biblioteca, com filtro para o que você nunca quis mesmo.
Iniciar com o computador, pausar enquanto você joga, controlar pelo celular: tudo pode, nada é obrigatório.
Conquista desbloqueada
grátis
Inicia com o computador
Pausa enquanto você joga
Atualiza-se sozinho
Pode ser controlado pelo celular
Tela de boas-vindas
A tela antes da janela do programa, com imagens da sua própria biblioteca. Ela nunca abre na inicialização automática nem depois de uma atualização.
Ver agora
Mostrar a tela de boas-vindas
Só na primeira vez
A cada início
Nunca
Animações
Abertura com o logotipo
Introdução com quatro páginas
Hora do dia no quarto
Vai da tarde até a noite
Como o relógio real
Sempre dia
Sempre noite
O gato
Laranja
Cinza
Preto
Sem gato (ele vai se lembrar)
A câmera passeia pelo quarto
Quais jogos
Mais jogados primeiro
Mistura aleatória
Número de imagens
Velocidade das animações (%)
Imagens por segundo, no máximo
Continuar sozinho após … segundos (0 = esperar o botão)
Nunca mostrar estes jogos (AppIDs)
""",
"nl": """
Je bibliotheek werkt. Jij niet.
Klik of druk op een toets om over te slaan
Welkom
Drie kleine keuzes, dan gaan je games aan het werk. Alles is later te wijzigen in de instellingen.
Taal
Venster
Nieuw
Klassiek
Ontwerp
Je Steam-account
Gevonden op deze computer. Welk account wil je gebruiken? Een wachtwoord is niet nodig.
Op deze computer is geen Steam-account gevonden. Vul je SteamID64 van 17 cijfers in of laat het leeg en doe het later.
Dit account is al ingesteld. Je kunt het later wijzigen in de instellingen.
Steam-web-API-sleutel (optioneel)
Daarmee kent het programma je hele bibliotheek en je exacte speeltijd. Hij wordt versleuteld en alleen op deze computer bewaard.
Sleutel ophalen
Een SteamID64 heeft 17 cijfers en begint met 7656.
Een sleutel heeft precies 32 tekens.
Volgende
Terug
Aan de slag
Nu starten
Introductie bekijken
Introductie overslaan
Sluiten
Het venster wordt geopend …
De nachtdienst begint
Bekers voor op de plank
Je hebt post
Klaar voor vandaag
Tot 32 games verzamelen tegelijk speeltijd en ruilkaarten. Geen enkele game wordt echt gestart, je videokaart blijft zich vervelen.
Prestaties een voor een, in het tempo dat jij kiest. Als je wilt zo rustig alsof je alles zelf hebt uitgespeeld.
Gratis games en pakketten gaan meteen je bibliotheek in, met een filter voor wat je toch nooit wilde.
Starten met de computer, pauzeren terwijl je speelt, bedienen met je telefoon: alles kan, niets moet.
Prestatie ontgrendeld
gratis
Start met de computer
Pauzeert terwijl je speelt
Houdt zichzelf up-to-date
Te bedienen met je telefoon
Welkomstscherm
Het scherm vóór het programmavenster, met afbeeldingen uit je eigen bibliotheek. Het opent nooit bij automatisch starten of na een update.
Nu bekijken
Welkomstscherm tonen
Alleen de eerste keer
Bij elke start
Nooit
Animaties
Opening met het logo
Introductie met vier pagina's
Tijd van de dag in de kamer
Gaat van middag naar nacht
Zoals de echte klok
Altijd dag
Altijd nacht
De kat
Rood
Grijs
Zwart
Geen kat (ze onthoudt dit)
Camera beweegt door de kamer
Welke games
Meest gespeeld eerst
Willekeurig gemengd
Aantal afbeeldingen
Snelheid van de animaties (%)
Beelden per seconde, maximaal
Vanzelf verder na … seconden (0 = wachten op de knop)
Deze games nooit tonen (AppID's)
""",
"pl": """
Twoja biblioteka pracuje. Ty nie.
Kliknij lub naciśnij klawisz, aby pominąć
Witaj
Trzy małe wybory i Twoje gry biorą się do pracy. Wszystko możesz później zmienić w ustawieniach.
Język
Okno
Nowe
Klasyczne
Wygląd
Twoje konto Steam
Znalezione na tym komputerze. Którego użyć? Hasło nie jest potrzebne.
Na tym komputerze nie znaleziono konta Steam. Wpisz swój 17-cyfrowy SteamID64 albo zostaw puste pole i zrób to później.
To konto jest już ustawione. Możesz je później zmienić w ustawieniach.
Klucz Steam Web API (opcjonalnie)
Dzięki niemu program zna całą Twoją bibliotekę i dokładny czas gry. Jest zapisywany w postaci zaszyfrowanej i tylko na tym komputerze.
Pobierz klucz
SteamID64 ma 17 cyfr i zaczyna się od 7656.
Klucz ma dokładnie 32 znaki.
Dalej
Wstecz
Zaczynamy
Uruchom teraz
Obejrzyj wprowadzenie
Pomiń wprowadzenie
Zamknij
Otwieranie okna …
Zaczyna się nocna zmiana
Puchary na półkę
Przyszła poczta
Fajrant
Do 32 gier naraz zbiera czas gry i karty kolekcjonerskie. Żadna gra nie jest naprawdę uruchamiana, Twoja karta graficzna nadal się nudzi.
Osiągnięcia jedno po drugim, w tempie, które wybierzesz. Jeśli chcesz, tak powoli, jakbyś sam wszystko przeszedł.
Darmowe gry i pakiety trafiają prosto do biblioteki, z filtrem na to, czego i tak nigdy nie chciałeś.
Start razem z komputerem, pauza podczas gry, sterowanie z telefonu: wszystko można, nic nie trzeba.
Osiągnięcie odblokowane
za darmo
Uruchamia się z komputerem
Robi pauzę, gdy grasz
Sam się aktualizuje
Można nim sterować z telefonu
Ekran powitalny
Ekran przed oknem programu, z obrazkami z Twojej własnej biblioteki. Nigdy nie otwiera się przy autostarcie ani po aktualizacji.
Obejrzyj teraz
Pokazuj ekran powitalny
Tylko za pierwszym razem
Przy każdym uruchomieniu
Nigdy
Animacje
Czołówka z logo
Wprowadzenie na czterech stronach
Pora dnia w pokoju
Przechodzi od popołudnia do nocy
Jak prawdziwy zegar
Zawsze dzień
Zawsze noc
Kot
Rudy
Szary
Czarny
Bez kota (zapamięta to)
Kamera porusza się po pokoju
Które gry
Najpierw najczęściej grane
Losowa mieszanka
Liczba obrazków
Szybkość animacji (%)
Klatki na sekundę, najwyżej
Dalej samoczynnie po … sekundach (0 = czekaj na przycisk)
Nigdy nie pokazuj tych gier (AppID)
""",
"ru": """
Ваша библиотека работает. Вы нет.
Щёлкните или нажмите клавишу, чтобы пропустить
Добро пожаловать
Три небольших выбора, и ваши игры приступят к работе. Всё можно изменить позже в настройках.
Язык
Окно
Новое
Классическое
Оформление
Ваш аккаунт Steam
Найдены на этом компьютере. Какой использовать? Пароль не нужен.
На этом компьютере не найден аккаунт Steam. Введите свой SteamID64 из 17 цифр или оставьте поле пустым и сделайте это позже.
Этот аккаунт уже настроен. Изменить его можно позже в настройках.
Ключ Steam Web API (необязательно)
С ним программа знает всю вашу библиотеку и точное игровое время. Он хранится в зашифрованном виде и только на этом компьютере.
Получить ключ
SteamID64 состоит из 17 цифр и начинается с 7656.
Ключ состоит ровно из 32 символов.
Далее
Назад
Поехали
Запустить сразу
Посмотреть введение
Пропустить введение
Закрыть
Окно открывается …
Начинается ночная смена
Кубки на полку
Вам посылка
Конец рабочего дня
До 32 игр одновременно набирают игровое время и карточки. Ни одна игра на самом деле не запускается, видеокарта продолжает скучать.
Достижения одно за другим, в выбранном вами темпе. При желании так неспешно, будто вы прошли всё сами.
Бесплатные игры и наборы попадают прямо в библиотеку, с фильтром для того, что вам и так никогда не было нужно.
Запуск вместе с компьютером, пауза во время игры, управление с телефона: можно всё, обязательно ничего.
Достижение получено
бесплатно
Запускается вместе с компьютером
Делает паузу, когда вы играете
Обновляется сама
Управляется с телефона
Экран приветствия
Экран перед окном программы, с картинками из вашей собственной библиотеки. При автозапуске и после обновления он никогда не открывается.
Посмотреть сейчас
Показывать экран приветствия
Только в первый раз
При каждом запуске
Никогда
Анимация
Заставка с логотипом
Введение из четырёх страниц
Время суток в комнате
Меняется от дня к ночи
Как на настоящих часах
Всегда день
Всегда ночь
Кошка
Рыжая
Серая
Чёрная
Без кошки (она это запомнит)
Камера движется по комнате
Какие игры
Сначала самые популярные у вас
Случайный порядок
Количество картинок
Скорость анимации (%)
Кадров в секунду, не больше
Продолжить самостоятельно через … секунд (0 = ждать кнопку)
Никогда не показывать эти игры (AppID)
""",
"uk": """
Ваша бібліотека працює. Ви ні.
Клацніть або натисніть клавішу, щоб пропустити
Ласкаво просимо
Три невеликі вибори, і ваші ігри беруться до роботи. Усе можна змінити пізніше в налаштуваннях.
Мова
Вікно
Нове
Класичне
Оформлення
Ваш акаунт Steam
Знайдено на цьому комп'ютері. Який використати? Пароль не потрібен.
На цьому комп'ютері не знайдено акаунта Steam. Введіть свій SteamID64 із 17 цифр або залиште поле порожнім і зробіть це пізніше.
Цей акаунт уже налаштовано. Змінити його можна пізніше в налаштуваннях.
Ключ Steam Web API (необов'язково)
З ним програма знає всю вашу бібліотеку й точний ігровий час. Він зберігається зашифрованим і лише на цьому комп'ютері.
Отримати ключ
SteamID64 має 17 цифр і починається з 7656.
Ключ має рівно 32 символи.
Далі
Назад
Поїхали
Запустити зараз
Переглянути вступ
Пропустити вступ
Закрити
Вікно відкривається …
Починається нічна зміна
Кубки на полицю
Вам посилка
Кінець робочого дня
До 32 ігор одночасно набирають ігровий час і картки. Жодна гра насправді не запускається, ваша відеокарта й далі нудьгує.
Досягнення одне за одним, у темпі, який ви обрали. За бажання так неквапно, ніби ви пройшли все самі.
Безкоштовні ігри та пакети потрапляють просто в бібліотеку, з фільтром для того, що вам і так ніколи не було потрібне.
Запуск разом із комп'ютером, пауза під час гри, керування з телефона: можна все, обов'язково нічого.
Досягнення відкрито
безкоштовно
Запускається разом із комп'ютером
Робить паузу, коли ви граєте
Оновлюється сама
Керується з телефона
Екран привітання
Екран перед вікном програми, із зображеннями з вашої власної бібліотеки. Під час автозапуску й після оновлення він ніколи не відкривається.
Переглянути зараз
Показувати екран привітання
Лише першого разу
Під час кожного запуску
Ніколи
Анімація
Заставка з логотипом
Вступ із чотирьох сторінок
Час доби в кімнаті
Змінюється від дня до ночі
Як на справжньому годиннику
Завжди день
Завжди ніч
Кішка
Руда
Сіра
Чорна
Без кішки (вона це запам'ятає)
Камера рухається кімнатою
Які ігри
Спершу ті, у які грали найбільше
Випадковий порядок
Кількість зображень
Швидкість анімації (%)
Кадрів за секунду, не більше
Продовжити самостійно через … секунд (0 = чекати на кнопку)
Ніколи не показувати ці ігри (AppID)
""",
"tr": """
Kütüphanen çalışıyor. Sen değil.
Geçmek için tıkla ya da bir tuşa bas
Hoş geldin
Üç küçük seçim, sonra oyunların işe koyulur. Her şeyi daha sonra ayarlardan değiştirebilirsin.
Dil
Pencere
Yeni
Klasik
Tasarım
Steam hesabın
Bu bilgisayarda bulundu. Hangisi kullanılsın? Parola gerekmez.
Bu bilgisayarda Steam hesabı bulunamadı. 17 haneli SteamID64 numaranı yaz ya da boş bırakıp sonra yap.
Bu hesap zaten ayarlı. Daha sonra ayarlardan değiştirebilirsin.
Steam Web API anahtarı (isteğe bağlı)
Bununla program tüm kütüphaneni ve tam oynama süreni bilir. Şifrelenmiş olarak ve yalnızca bu bilgisayarda saklanır.
Anahtar al
Bir SteamID64 17 hanelidir ve 7656 ile başlar.
Bir anahtar tam 32 karakterdir.
İleri
Geri
Başlayalım
Hemen başlat
Tanıtımı izle
Tanıtımı geç
Kapat
Pencere açılıyor …
Gece vardiyası başlıyor
Rafa yeni kupalar
Postan var
Paydos
Aynı anda 32 oyuna kadar oynama süresi ve takas kartı toplanır. Hiçbir oyun gerçekten başlatılmaz, ekran kartın sıkılmaya devam eder.
Başarımlar tek tek, senin seçtiğin hızda. İstersen her şeyi kendin oynamışsın gibi yavaş yavaş.
Ücretsiz oyunlar ve paketler doğrudan kütüphanene gelir, zaten hiç istemediklerin için filtreyle birlikte.
Bilgisayarla birlikte başlasın, sen oynarken dursun, telefondan yönetilsin: hepsi mümkün, hiçbiri zorunlu değil.
Başarım açıldı
ücretsiz
Bilgisayarla birlikte başlar
Sen oynarken duraklar
Kendini güncel tutar
Telefondan yönetilebilir
Karşılama ekranı
Program penceresinden önceki ekran, kendi kütüphanenden resimlerle. Otomatik başlatmada ve güncellemeden sonra asla açılmaz.
Şimdi izle
Karşılama ekranını göster
Yalnızca ilk seferde
Her başlatmada
Asla
Animasyonlar
Logolu açılış
Dört sayfalık tanıtım
Odadaki günün saati
Öğleden sonradan geceye geçer
Gerçek saat gibi
Hep gündüz
Hep gece
Kedi
Sarman
Gri
Siyah
Kedi yok (bunu unutmayacak)
Kamera odada gezinir
Hangi oyunlar
Önce en çok oynananlar
Rastgele karışık
Resim sayısı
Animasyon hızı (%)
Saniyedeki kare sayısı, en fazla
… saniye sonra kendiliğinden devam et (0 = düğmeyi bekle)
Bu oyunları asla gösterme (AppID)
""",
"ja": """
働くのはライブラリ。あなたではありません。
クリックまたはキーでスキップ
ようこそ
小さな選択が三つ。あとはゲームたちが働きます。すべて後から設定で変更できます。
言語
ウィンドウ
新しい
クラシック
デザイン
Steamアカウント
このコンピューターで見つかりました。どれを使いますか？パスワードは不要です。
このコンピューターにSteamアカウントが見つかりません。17桁のSteamID64を入力するか、空欄のまま後で設定してください。
このアカウントは設定済みです。後から設定で変更できます。
Steam Web APIキー（任意）
これがあると、ライブラリ全体と正確なプレイ時間が分かります。暗号化され、このコンピューターだけに保存されます。
キーを取得
SteamID64は17桁で、7656から始まります。
キーはちょうど32文字です。
次へ
戻る
はじめる
すぐに開始
紹介を見る
紹介をスキップ
閉じる
ウィンドウを開いています …
夜勤の始まり
棚にトロフィーを
お届け物です
今日はここまで
最大32本のゲームが同時にプレイ時間とトレーディングカードを集めます。実際に起動するゲームはなく、グラフィックボードは暇なままです。
実績をひとつずつ、好きなペースで。お望みなら、すべて自分で遊んだかのようにゆっくりと。
無料のゲームとパッケージがそのままライブラリへ。もともと要らないものはフィルターで除外できます。
PCと同時に起動、プレイ中は一時停止、スマホから操作。何でもできて、必須はひとつもありません。
実績を解除しました
無料
PCと同時に起動
プレイ中は一時停止
自動で最新の状態に
スマホから操作できる
ウェルカム画面
プログラムのウィンドウの前に出る画面です。自分のライブラリの画像を使います。自動起動時と更新後には開きません。
今すぐ見る
ウェルカム画面を表示
初回のみ
起動のたびに
表示しない
アニメーション
ロゴのオープニング
4ページの紹介
部屋の時間帯
午後から夜へ移り変わる
実際の時計に合わせる
いつも昼
いつも夜
猫
茶トラ
グレー
黒
猫なし（根に持ちます）
カメラが部屋の中を動く
表示するゲーム
よく遊んだ順
ランダム
画像の数
アニメーションの速さ（%）
1秒あたりのコマ数（上限）
…秒後に自動で進む（0＝ボタンを待つ）
表示しないゲーム（AppID）
""",
"zh-CN": """
你的游戏库在干活，你不用。
点击或按任意键跳过
欢迎
做三个小选择，你的游戏就开工了。以后都可以在设置中更改。
语言
窗口
新版
经典
外观
你的 Steam 账户
在这台电脑上找到的账户。要用哪一个？不需要密码。
在这台电脑上没有找到 Steam 账户。请输入你的 17 位 SteamID64，或者留空，以后再填。
这个账户已经设置好了。以后可以在设置中更改。
Steam Web API 密钥（可选）
有了它，程序就能知道你的整个游戏库和准确的游戏时间。密钥加密保存，并且只存在这台电脑上。
获取密钥
SteamID64 有 17 位数字，以 7656 开头。
密钥正好是 32 个字符。
下一步
返回
开始吧
立即启动
观看介绍
跳过介绍
关闭
正在打开窗口 …
夜班开始
奖杯上架
有你的包裹
下班啦
最多 32 个游戏同时累积游戏时间和集换式卡牌。没有游戏会真正启动，你的显卡继续无聊。
成就一个接一个，节奏由你决定。如果愿意，可以慢得像你亲自通关一样。
免费游戏和礼包直接进入你的游戏库，还有筛选器挡住你本来就不想要的东西。
随电脑启动、你玩游戏时暂停、用手机控制：样样都行，样样都不强求。
成就已解锁
免费
随电脑启动
你玩游戏时自动暂停
自动保持最新
可以用手机控制
欢迎界面
程序窗口之前的界面，使用你自己游戏库中的图片。自动启动时和更新之后都不会打开。
现在观看
显示欢迎界面
仅第一次
每次启动
从不
动画
带标志的开场
四页介绍
房间里的时间
从下午渐变到夜晚
与真实时钟一致
始终白天
始终夜晚
猫
橘色
灰色
黑色
没有猫（它会记仇）
镜头在房间里移动
哪些游戏
玩得最多的优先
随机混合
图片数量
动画速度（%）
每秒帧数上限
… 秒后自动继续（0 = 等待按钮）
从不显示这些游戏（AppID）
""",
"zh-TW": """
你的遊戲庫在工作，你不用。
點擊或按任意鍵略過
歡迎
做三個小選擇，你的遊戲就開工了。之後都可以在設定中變更。
語言
視窗
新版
經典
外觀
你的 Steam 帳戶
在這台電腦上找到的帳戶。要用哪一個？不需要密碼。
在這台電腦上沒有找到 Steam 帳戶。請輸入你的 17 位 SteamID64，或者留空，之後再填。
這個帳戶已經設定好了。之後可以在設定中變更。
Steam Web API 金鑰（選填）
有了它，程式就能知道你的整個遊戲庫和準確的遊戲時間。金鑰會加密儲存，而且只存在這台電腦上。
取得金鑰
SteamID64 有 17 位數字，以 7656 開頭。
金鑰剛好是 32 個字元。
下一步
返回
開始吧
立即啟動
觀看介紹
略過介紹
關閉
正在開啟視窗 …
夜班開始
獎盃上架
有你的包裹
下班囉
最多 32 款遊戲同時累積遊戲時間和交換卡片。沒有遊戲會真正啟動，你的顯示卡繼續無聊。
成就一個接一個，節奏由你決定。如果願意，可以慢得像你親自破關一樣。
免費遊戲和套件直接進入你的遊戲庫，還有篩選器擋住你本來就不想要的東西。
隨電腦啟動、你玩遊戲時暫停、用手機控制：樣樣都行，樣樣都不強求。
成就已解鎖
免費
隨電腦啟動
你玩遊戲時自動暫停
自動保持最新
可以用手機控制
歡迎畫面
程式視窗之前的畫面，使用你自己遊戲庫中的圖片。自動啟動時和更新之後都不會開啟。
現在觀看
顯示歡迎畫面
僅第一次
每次啟動
永不
動畫
帶標誌的開場
四頁介紹
房間裡的時間
從下午漸變到夜晚
與真實時鐘一致
永遠白天
永遠夜晚
貓
橘色
灰色
黑色
沒有貓（牠會記仇）
鏡頭在房間裡移動
哪些遊戲
玩得最多的優先
隨機混合
圖片數量
動畫速度（%）
每秒影格數上限
… 秒後自動繼續（0 = 等待按鈕）
永不顯示這些遊戲（AppID）
""",
"ko": """
일은 라이브러리가 합니다. 당신은 쉬세요.
클릭하거나 아무 키나 눌러 건너뛰기
환영합니다
작은 선택 세 가지면 게임들이 일을 시작합니다. 모든 것은 나중에 설정에서 바꿀 수 있습니다.
언어
창
새 창
클래식
디자인
Steam 계정
이 컴퓨터에서 찾았습니다. 어떤 계정을 사용할까요? 비밀번호는 필요 없습니다.
이 컴퓨터에서 Steam 계정을 찾지 못했습니다. 17자리 SteamID64를 입력하거나 비워 두고 나중에 하세요.
이 계정은 이미 설정되어 있습니다. 나중에 설정에서 바꿀 수 있습니다.
Steam 웹 API 키 (선택 사항)
이 키가 있으면 프로그램이 전체 라이브러리와 정확한 플레이 시간을 알 수 있습니다. 암호화되어 이 컴퓨터에만 저장됩니다.
키 받기
SteamID64는 17자리이며 7656으로 시작합니다.
키는 정확히 32자입니다.
다음
뒤로
시작하기
바로 시작
소개 보기
소개 건너뛰기
닫기
창을 여는 중 …
야간 근무 시작
선반에 놓을 트로피
택배 왔어요
퇴근 시간
최대 32개 게임이 동시에 플레이 시간과 트레이딩 카드를 모읍니다. 실제로 실행되는 게임은 없고, 그래픽 카드는 계속 심심합니다.
도전 과제를 하나씩, 원하는 속도로. 원한다면 직접 다 플레이한 것처럼 느긋하게.
무료 게임과 패키지가 바로 라이브러리에 들어옵니다. 어차피 원하지 않던 것은 필터로 걸러집니다.
컴퓨터와 함께 시작, 플레이 중에는 일시 정지, 휴대폰으로 조작: 모두 가능하고, 필수는 없습니다.
도전 과제 달성
무료
컴퓨터와 함께 시작
플레이 중에는 일시 정지
스스로 최신 상태 유지
휴대폰으로 조작 가능
환영 화면
프로그램 창 앞에 나오는 화면으로, 내 라이브러리의 그림을 사용합니다. 자동 시작이나 업데이트 후에는 열리지 않습니다.
지금 보기
환영 화면 표시
처음 한 번만
시작할 때마다
표시 안 함
애니메이션
로고 오프닝
네 페이지 소개
방 안의 시간대
오후에서 밤으로 바뀜
실제 시계처럼
항상 낮
항상 밤
고양이
치즈색
회색
검은색
고양이 없음 (기억해 둘 거예요)
카메라가 방 안을 움직임
표시할 게임
많이 플레이한 순
무작위
그림 수
애니메이션 속도 (%)
초당 프레임 수, 최대
… 초 후 자동으로 계속 (0 = 버튼을 기다림)
표시하지 않을 게임 (AppID)
""",
"ar": """
مكتبتك تعمل. أنت لا.
انقر أو اضغط أي مفتاح للتخطي
أهلًا بك
ثلاثة اختيارات صغيرة ثم تبدأ ألعابك العمل. يمكنك تغيير كل شيء لاحقًا في الإعدادات.
اللغة
النافذة
جديدة
كلاسيكية
التصميم
حسابك على Steam
وُجدت على هذا الحاسوب. أي حساب تريد استخدامه؟ لا حاجة إلى كلمة مرور.
لم يُعثر على حساب Steam على هذا الحاسوب. أدخل SteamID64 المكوّن من 17 رقمًا أو اترك الحقل فارغًا وأكمله لاحقًا.
هذا الحساب مُعدّ مسبقًا. يمكنك تغييره لاحقًا في الإعدادات.
مفتاح Steam Web API (اختياري)
به يعرف البرنامج مكتبتك كلها ووقت لعبك الدقيق. يُحفظ مشفّرًا وعلى هذا الحاسوب فقط.
احصل على مفتاح
يتكوّن SteamID64 من 17 رقمًا ويبدأ بـ 7656.
يتكوّن المفتاح من 32 حرفًا بالضبط.
التالي
رجوع
هيا نبدأ
ابدأ الآن
شاهد المقدمة
تخطَّ المقدمة
إغلاق
يجري فتح النافذة …
تبدأ المناوبة الليلية
كؤوس للرف
وصل البريد
انتهى الدوام
حتى 32 لعبة تجمع وقت اللعب وبطاقات التبادل في آن واحد. لا تُشغَّل أي لعبة فعليًا، وتبقى بطاقة الرسوميات في مللها.
الإنجازات واحدًا تلو الآخر بالوتيرة التي تختارها. وإن أردت، ببطء كأنك لعبت كل شيء بنفسك.
الألعاب والحزم المجانية تصل مباشرة إلى مكتبتك، مع مرشّح لما لم ترده أصلًا.
البدء مع الحاسوب، والتوقف أثناء لعبك، والتحكم من الهاتف: كل شيء ممكن ولا شيء إلزامي.
تم فتح الإنجاز
مجانًا
يبدأ مع الحاسوب
يتوقف مؤقتًا أثناء لعبك
يحدّث نفسه بنفسه
يمكن التحكم به من الهاتف
شاشة الترحيب
الشاشة التي تسبق نافذة البرنامج، بصور من مكتبتك. لا تُفتح أبدًا عند البدء التلقائي أو بعد التحديث.
شاهدها الآن
إظهار شاشة الترحيب
في المرة الأولى فقط
عند كل تشغيل
أبدًا
الحركات
افتتاحية مع الشعار
مقدمة من أربع صفحات
وقت اليوم في الغرفة
ينتقل من العصر إلى الليل
مثل الساعة الحقيقية
نهار دائمًا
ليل دائمًا
القطة
برتقالية
رمادية
سوداء
بلا قطة (ستتذكر ذلك)
الكاميرا تتحرك في الغرفة
أي الألعاب
الأكثر لعبًا أولًا
مزيج عشوائي
عدد الصور
سرعة الحركات (%)
الإطارات في الثانية كحد أقصى
المتابعة تلقائيًا بعد … ثانية (0 = انتظار الزر)
عدم إظهار هذه الألعاب أبدًا (AppID)
""",
"hi": """
आपकी लाइब्रेरी काम करती है। आप नहीं।
छोड़ने के लिए क्लिक करें या कोई कुंजी दबाएँ
स्वागत है
तीन छोटे चुनाव, फिर आपके गेम काम पर लग जाते हैं। सब कुछ बाद में सेटिंग्स में बदला जा सकता है।
भाषा
विंडो
नई
क्लासिक
डिज़ाइन
आपका Steam खाता
इस कंप्यूटर पर मिले खाते। किसका उपयोग करना है? पासवर्ड की ज़रूरत नहीं।
इस कंप्यूटर पर कोई Steam खाता नहीं मिला। अपना 17 अंकों का SteamID64 डालें या खाली छोड़कर बाद में करें।
यह खाता पहले से सेट है। इसे बाद में सेटिंग्स में बदला जा सकता है।
Steam Web API कुंजी (वैकल्पिक)
इससे प्रोग्राम आपकी पूरी लाइब्रेरी और सही खेल समय जानता है। यह एन्क्रिप्ट होकर केवल इसी कंप्यूटर पर सहेजी जाती है।
कुंजी पाएँ
SteamID64 में 17 अंक होते हैं और यह 7656 से शुरू होता है।
कुंजी में ठीक 32 अक्षर होते हैं।
आगे
पीछे
चलिए शुरू करें
अभी शुरू करें
परिचय देखें
परिचय छोड़ें
बंद करें
विंडो खुल रही है …
रात की पाली शुरू
शेल्फ़ के लिए ट्रॉफ़ियाँ
आपकी डाक आई है
काम ख़त्म
एक साथ 32 तक गेम खेल समय और ट्रेडिंग कार्ड जमा करते हैं। कोई गेम सच में शुरू नहीं होता, आपका ग्राफ़िक्स कार्ड ऊबता रहता है।
उपलब्धियाँ एक-एक करके, आपकी चुनी गति से। चाहें तो इतनी धीरे, मानो आपने सब कुछ खुद खेला हो।
मुफ़्त गेम और पैकेज सीधे आपकी लाइब्रेरी में आते हैं, और जो आपको कभी चाहिए ही नहीं था उसके लिए फ़िल्टर है।
कंप्यूटर के साथ शुरू, आपके खेलते समय विराम, फ़ोन से नियंत्रण: सब संभव है, ज़रूरी कुछ नहीं।
उपलब्धि अनलॉक हुई
मुफ़्त
कंप्यूटर के साथ शुरू होता है
आपके खेलते समय रुकता है
खुद को अपडेट रखता है
फ़ोन से चलाया जा सकता है
स्वागत स्क्रीन
प्रोग्राम विंडो से पहले की स्क्रीन, आपकी अपनी लाइब्रेरी के चित्रों के साथ। यह ऑटोस्टार्ट पर या अपडेट के बाद कभी नहीं खुलती।
अभी देखें
स्वागत स्क्रीन दिखाएँ
केवल पहली बार
हर बार शुरू होने पर
कभी नहीं
एनिमेशन
लोगो के साथ शुरुआत
चार पन्नों का परिचय
कमरे में दिन का समय
दोपहर से रात तक बदलता है
असली घड़ी की तरह
हमेशा दिन
हमेशा रात
बिल्ली
नारंगी
स्लेटी
काली
बिल्ली नहीं (वह याद रखेगी)
कैमरा कमरे में घूमता है
कौन से गेम
सबसे ज़्यादा खेले गए पहले
मिला-जुला
चित्रों की संख्या
एनिमेशन की गति (%)
प्रति सेकंड फ़्रेम, अधिकतम
… सेकंड बाद अपने आप आगे (0 = बटन का इंतज़ार)
ये गेम कभी न दिखाएँ (AppID)
""",
}


def _block(lang: str) -> dict[str, str]:
    lines = _BLOCKS[lang].strip("\n").split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"i18n_welcome: {lang} has {len(lines)} texts instead of {len(KEYS)}")
    return dict(zip(KEYS, lines))


TEXTS = {lang: _block(lang) for lang in _BLOCKS}
