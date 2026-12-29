"""Texts of the browser extension: writes ``integrations/browser-extension/_locales`` (v2.7.8).

    python packaging/browser_l10n.py

One line per language and text, in the order of ``KEYS``. Browsers pick the language on their own. Never edit the
``messages.json`` files by hand; ``tests/test_browser_extension.py`` notices.
"""
from __future__ import annotations

import json
from pathlib import Path

TARGET = Path(__file__).resolve().parent.parent / "integrations" / "browser-extension" / "_locales"

KEYS = """desc running waiting done excluded hours ach start stop free_wait free_done not_linked offline e_key e_locked
e_control e_excluded e_unknown e_failed e_code e_allow code code_help connect disconnect connected playtime start_all
stop_all active none eta reload settings o_where o_store o_community o_lists o_what o_progress o_button o_free o_adv
o_place p_page p_right p_left o_hide_done o_confirm o_refresh o_badge b_running b_open b_off o_signs s_all s_open sure
paused saved price low_ever low_seen low_now above o_price o_price_owned o_price_near""".split()

TEXTS = {
    "en": """Shows on Steam's pages what Steam Idle Automation on your PC knows about a game, and starts or stops it.
Running
Waiting
Target reached
Left out
Hours
Achievements
Start
Stop
On your free list, not added yet
Added through your free list
Not connected yet. Click the extension's icon at the top of the browser.
The program does not answer. Is it open, and is the browser extension switched on in its settings?
The key is wrong. Copy the connection code from the program again.
Too many wrong keys. Wait a minute.
The program only lets the extension look. You can change that in its settings.
You have left this game out in the program.
The program does not have this game in its library.
That did not work. The program's log says more.
That is not a connection code. It looks like 8767:siab_…
The browser has not allowed the connection. Press “Connect” again and agree.
Connection code
In the program: Settings, “Browser extension”, “Copy”.
Connect
Disconnect
Connected with version $1
Playtime
Start all
Stop all
Running now
Nothing is running.
Done in
Reload library
Settings
Where
On game pages in the store
On community and trading card pages
Small signs on pictures in lists and in the search
What is shown
Progress bar
Button to start and stop
Whether the game is on the free list
Advanced
Place of the box
In the page
Bottom right corner
Bottom left corner
Hide the box when the target is reached
Ask before stopping
Ask the program every … seconds
Number on the icon
Running games
Games still open
None
Signs in lists for
All games
Games that are not done
Really stop?
Paused
Saved
Price
Lowest price
Lowest seen here since $1
At its lowest price right now
$1 above the lowest price
Price and lowest price in the store
Prices also for games you own
Highlight up to … % above the lowest price""",
    "de": """Zeigt auf den Steam-Seiten, was Steam Idle Automation auf deinem PC über ein Spiel weiß, und startet oder stoppt es.
Läuft
Wartet
Ziel erreicht
Ausgeschlossen
Stunden
Achievements
Starten
Stoppen
Auf deiner Gratis-Liste, noch nicht hinzugefügt
Über deine Gratis-Liste hinzugefügt
Noch nicht verbunden. Klick oben im Browser auf das Symbol der Erweiterung.
Das Programm antwortet nicht. Ist es offen, und ist die Browser-Erweiterung in seinen Einstellungen an?
Der Schlüssel stimmt nicht. Kopiere den Verbindungscode noch einmal aus dem Programm.
Zu viele falsche Schlüssel. Warte eine Minute.
Das Programm lässt die Erweiterung nur zuschauen. Das kannst du in seinen Einstellungen ändern.
Du hast dieses Spiel im Programm ausgeschlossen.
Das Programm hat dieses Spiel nicht in seiner Bibliothek.
Das hat nicht geklappt. Im Protokoll des Programms steht mehr.
Das ist kein Verbindungscode. Er sieht so aus: 8767:siab_…
Der Browser hat die Verbindung nicht erlaubt. Drück noch einmal auf „Verbinden“ und stimme zu.
Verbindungscode
Im Programm: Einstellungen, „Browser-Erweiterung“, „Kopieren“.
Verbinden
Trennen
Verbunden mit Version $1
Spielzeit
Alle starten
Alle stoppen
Läuft gerade
Es läuft nichts.
Fertig in
Bibliothek neu laden
Einstellungen
Wo
Auf Spielseiten im Shop
Auf Community- und Sammelkarten-Seiten
Kleine Marken auf Bildern in Listen und in der Suche
Was gezeigt wird
Fortschrittsbalken
Knopf zum Starten und Stoppen
Ob das Spiel auf der Gratis-Liste steht
Erweitert
Platz des Kastens
In der Seite
Ecke unten rechts
Ecke unten links
Kasten ausblenden, wenn das Ziel erreicht ist
Vor dem Stoppen fragen
Das Programm alle … Sekunden fragen
Zahl am Symbol
Laufende Spiele
Noch offene Spiele
Keine
Marken in Listen für
Alle Spiele
Spiele, die nicht fertig sind
Wirklich stoppen?
Pausiert
Gespeichert
Preis
Tiefstpreis
Hier gesehener Tiefstpreis seit $1
Jetzt zum Tiefstpreis
$1 über dem Tiefstpreis
Preis und Tiefstpreis im Shop
Preise auch bei Spielen, die du besitzt
Hervorheben bis … % über dem Tiefstpreis""",
    "fr": """Montre sur les pages Steam ce que Steam Idle Automation sait d'un jeu sur votre PC, et le lance ou l'arrête.
En cours
En attente
Objectif atteint
Exclu
Heures
Succès
Lancer
Arrêter
Dans votre liste gratuite, pas encore ajouté
Ajouté grâce à votre liste gratuite
Pas encore connectée. Cliquez sur l'icône de l'extension en haut du navigateur.
Le programme ne répond pas. Est-il ouvert, et l'extension de navigateur est-elle activée dans ses paramètres ?
La clé est incorrecte. Copiez à nouveau le code de connexion depuis le programme.
Trop de clés incorrectes. Attendez une minute.
Le programme laisse l'extension regarder seulement. Vous pouvez changer cela dans ses paramètres.
Vous avez exclu ce jeu dans le programme.
Ce jeu n'est pas dans la bibliothèque du programme.
Cela n'a pas marché. Le journal du programme en dit plus.
Ce n'est pas un code de connexion. Il ressemble à 8767:siab_…
Le navigateur n'a pas autorisé la connexion. Cliquez encore sur « Connecter » et acceptez.
Code de connexion
Dans le programme : Paramètres, « Extension de navigateur », « Copier ».
Connecter
Déconnecter
Connectée à la version $1
Temps de jeu
Tout lancer
Tout arrêter
En cours
Rien ne tourne.
Fini dans
Recharger la bibliothèque
Paramètres
Où
Sur les pages de jeu du magasin
Sur les pages de la communauté et des cartes à échanger
Petites marques sur les images des listes et de la recherche
Ce qui est affiché
Barre de progression
Bouton pour lancer et arrêter
Si le jeu est dans la liste gratuite
Avancé
Place de l'encadré
Dans la page
Coin en bas à droite
Coin en bas à gauche
Masquer l'encadré quand l'objectif est atteint
Demander avant d'arrêter
Interroger le programme toutes les … secondes
Nombre sur l'icône
Jeux en cours
Jeux encore à faire
Aucun
Marques dans les listes pour
Tous les jeux
Jeux non terminés
Vraiment arrêter ?
En pause
Enregistré
Prix
Prix le plus bas
Le plus bas vu ici depuis le $1
Actuellement au prix le plus bas
$1 au-dessus du prix le plus bas
Prix et prix le plus bas dans le magasin
Prix aussi pour les jeux que vous possédez
Mettre en valeur jusqu'à … % au-dessus du prix le plus bas""",
    "es": """Muestra en las páginas de Steam lo que Steam Idle Automation sabe de un juego en tu PC, y lo inicia o detiene.
En marcha
En espera
Objetivo alcanzado
Excluido
Horas
Logros
Iniciar
Detener
En tu lista gratuita, aún sin añadir
Añadido por tu lista gratuita
Aún sin conectar. Haz clic en el icono de la extensión, arriba en el navegador.
El programa no responde. ¿Está abierto y tiene la extensión del navegador activada en sus ajustes?
La clave no es correcta. Copia otra vez el código de conexión del programa.
Demasiadas claves incorrectas. Espera un minuto.
El programa solo deja mirar a la extensión. Puedes cambiarlo en sus ajustes.
Has excluido este juego en el programa.
El programa no tiene este juego en su biblioteca.
No ha funcionado. El registro del programa dice más.
Eso no es un código de conexión. Se parece a 8767:siab_…
El navegador no ha permitido la conexión. Pulsa «Conectar» otra vez y acepta.
Código de conexión
En el programa: Ajustes, «Extensión del navegador», «Copiar».
Conectar
Desconectar
Conectada con la versión $1
Tiempo de juego
Iniciar todos
Detener todos
En marcha ahora
No hay nada en marcha.
Listo en
Recargar la biblioteca
Ajustes
Dónde
En las páginas de juegos de la tienda
En las páginas de la comunidad y de cromos
Pequeñas marcas en las imágenes de listas y búsqueda
Qué se muestra
Barra de progreso
Botón para iniciar y detener
Si el juego está en la lista gratuita
Avanzado
Lugar del cuadro
En la página
Esquina inferior derecha
Esquina inferior izquierda
Ocultar el cuadro al alcanzar el objetivo
Preguntar antes de detener
Consultar al programa cada … segundos
Número en el icono
Juegos en marcha
Juegos pendientes
Ninguno
Marcas en listas para
Todos los juegos
Juegos sin terminar
¿Detener de verdad?
En pausa
Guardado
Precio
Precio más bajo
El más bajo visto aquí desde el $1
Ahora a su precio más bajo
$1 por encima del precio más bajo
Precio y precio más bajo en la tienda
Precios también de los juegos que tienes
Resaltar hasta un … % por encima del precio más bajo""",
    "it": """Mostra sulle pagine di Steam cosa sa di un gioco Steam Idle Automation sul tuo PC, e lo avvia o lo ferma.
In corso
In attesa
Obiettivo raggiunto
Escluso
Ore
Achievement
Avvia
Ferma
Nella tua lista gratuita, non ancora aggiunto
Aggiunto dalla tua lista gratuita
Non ancora connessa. Fai clic sull'icona dell'estensione in alto nel browser.
Il programma non risponde. È aperto, e l'estensione del browser è attiva nelle sue impostazioni?
La chiave è sbagliata. Copia di nuovo il codice di connessione dal programma.
Troppe chiavi sbagliate. Aspetta un minuto.
Il programma lascia solo guardare l'estensione. Puoi cambiarlo nelle sue impostazioni.
Hai escluso questo gioco nel programma.
Il programma non ha questo gioco nella libreria.
Non ha funzionato. Il registro del programma dice di più.
Questo non è un codice di connessione. Assomiglia a 8767:siab_…
Il browser non ha permesso la connessione. Premi di nuovo «Connetti» e accetta.
Codice di connessione
Nel programma: Impostazioni, «Estensione del browser», «Copia».
Connetti
Disconnetti
Connessa alla versione $1
Tempo di gioco
Avvia tutti
Ferma tutti
In corso ora
Non c'è niente in corso.
Finito tra
Ricarica la libreria
Impostazioni
Dove
Sulle pagine dei giochi nel negozio
Sulle pagine della community e delle carte collezionabili
Piccoli segni sulle immagini di elenchi e ricerca
Cosa viene mostrato
Barra di avanzamento
Pulsante per avviare e fermare
Se il gioco è nella lista gratuita
Avanzate
Posizione del riquadro
Nella pagina
Angolo in basso a destra
Angolo in basso a sinistra
Nascondi il riquadro quando l'obiettivo è raggiunto
Chiedi prima di fermare
Chiedi al programma ogni … secondi
Numero sull'icona
Giochi in corso
Giochi ancora aperti
Nessuno
Segni negli elenchi per
Tutti i giochi
Giochi non finiti
Fermare davvero?
In pausa
Salvato
Prezzo
Prezzo più basso
Il più basso visto qui dal $1
Ora al prezzo più basso
$1 sopra il prezzo più basso
Prezzo e prezzo più basso nel negozio
Prezzi anche per i giochi che possiedi
Evidenzia fino al … % sopra il prezzo più basso""",
    "pt_BR": """Mostra nas páginas da Steam o que o Steam Idle Automation no seu PC sabe sobre um jogo, e o inicia ou para.
Em execução
Aguardando
Meta alcançada
Excluído
Horas
Conquistas
Iniciar
Parar
Na sua lista grátis, ainda não adicionado
Adicionado pela sua lista grátis
Ainda não conectada. Clique no ícone da extensão no topo do navegador.
O programa não responde. Ele está aberto, e a extensão do navegador está ligada nas configurações dele?
A chave está errada. Copie o código de conexão do programa de novo.
Chaves erradas demais. Espere um minuto.
O programa só deixa a extensão olhar. Você pode mudar isso nas configurações dele.
Você excluiu este jogo no programa.
O programa não tem este jogo na biblioteca.
Não funcionou. O registro do programa diz mais.
Isso não é um código de conexão. Ele se parece com 8767:siab_…
O navegador não permitiu a conexão. Clique em “Conectar” de novo e aceite.
Código de conexão
No programa: Configurações, “Extensão do navegador”, “Copiar”.
Conectar
Desconectar
Conectada à versão $1
Tempo de jogo
Iniciar todos
Parar todos
Em execução agora
Nada em execução.
Pronto em
Recarregar a biblioteca
Configurações
Onde
Nas páginas de jogos da loja
Nas páginas da comunidade e de cartas
Pequenas marcas nas imagens de listas e da busca
O que é mostrado
Barra de progresso
Botão para iniciar e parar
Se o jogo está na lista grátis
Avançado
Lugar da caixa
Na página
Canto inferior direito
Canto inferior esquerdo
Ocultar a caixa quando a meta for alcançada
Perguntar antes de parar
Consultar o programa a cada … segundos
Número no ícone
Jogos em execução
Jogos em aberto
Nenhum
Marcas nas listas para
Todos os jogos
Jogos não concluídos
Parar mesmo?
Pausado
Salvo
Preço
Menor preço
O menor visto aqui desde $1
Agora pelo menor preço
$1 acima do menor preço
Preço e menor preço na loja
Preços também dos jogos que você tem
Destacar até … % acima do menor preço""",
    "nl": """Toont op de Steam-pagina's wat Steam Idle Automation op je pc over een game weet, en start of stopt hem.
Actief
Wacht
Doel bereikt
Uitgesloten
Uren
Prestaties
Starten
Stoppen
Op je gratis lijst, nog niet toegevoegd
Toegevoegd via je gratis lijst
Nog niet verbonden. Klik bovenaan in de browser op het pictogram van de extensie.
Het programma antwoordt niet. Is het open, en staat de browserextensie aan in de instellingen?
De sleutel klopt niet. Kopieer de verbindingscode opnieuw uit het programma.
Te veel verkeerde sleutels. Wacht een minuut.
Het programma laat de extensie alleen kijken. Dat kun je in de instellingen ervan wijzigen.
Je hebt deze game in het programma uitgesloten.
Het programma heeft deze game niet in de bibliotheek.
Dat is niet gelukt. In het logboek van het programma staat meer.
Dat is geen verbindingscode. Hij ziet eruit als 8767:siab_…
De browser heeft de verbinding niet toegestaan. Klik nog eens op “Verbinden” en ga akkoord.
Verbindingscode
In het programma: Instellingen, “Browserextensie”, “Kopiëren”.
Verbinden
Verbinding verbreken
Verbonden met versie $1
Speeltijd
Alles starten
Alles stoppen
Nu actief
Er is niets actief.
Klaar over
Bibliotheek opnieuw laden
Instellingen
Waar
Op gamepagina's in de winkel
Op community- en ruilkaartpagina's
Kleine tekens op plaatjes in lijsten en bij het zoeken
Wat wordt getoond
Voortgangsbalk
Knop om te starten en te stoppen
Of de game op de gratis lijst staat
Geavanceerd
Plaats van het vak
Op de pagina
Hoek rechtsonder
Hoek linksonder
Vak verbergen als het doel is bereikt
Vragen voor het stoppen
Het programma elke … seconden vragen
Getal op het pictogram
Actieve games
Nog openstaande games
Geen
Tekens in lijsten voor
Alle games
Games die niet klaar zijn
Echt stoppen?
Gepauzeerd
Opgeslagen
Prijs
Laagste prijs
Laagste hier gezien sinds $1
Nu voor de laagste prijs
$1 boven de laagste prijs
Prijs en laagste prijs in de winkel
Prijzen ook bij games die je bezit
Markeren tot … % boven de laagste prijs""",
    "pl": """Pokazuje na stronach Steam, co Steam Idle Automation na Twoim komputerze wie o grze, i uruchamia ją lub zatrzymuje.
Działa
Czeka
Cel osiągnięty
Wykluczona
Godziny
Osiągnięcia
Uruchom
Zatrzymaj
Na Twojej darmowej liście, jeszcze nie dodana
Dodana przez Twoją darmową listę
Jeszcze nie połączono. Kliknij ikonę rozszerzenia na górze przeglądarki.
Program nie odpowiada. Czy jest otwarty i czy w jego ustawieniach włączono rozszerzenie przeglądarki?
Klucz jest błędny. Skopiuj kod połączenia z programu jeszcze raz.
Za dużo błędnych kluczy. Poczekaj minutę.
Program pozwala rozszerzeniu tylko patrzeć. Możesz to zmienić w jego ustawieniach.
Ta gra jest wykluczona w programie.
Program nie ma tej gry w bibliotece.
Nie udało się. Więcej jest w dzienniku programu.
To nie jest kod połączenia. Wygląda on tak: 8767:siab_…
Przeglądarka nie zezwoliła na połączenie. Naciśnij „Połącz” jeszcze raz i wyraź zgodę.
Kod połączenia
W programie: Ustawienia, „Rozszerzenie przeglądarki”, „Kopiuj”.
Połącz
Rozłącz
Połączono z wersją $1
Czas gry
Uruchom wszystkie
Zatrzymaj wszystkie
Teraz działa
Nic nie działa.
Gotowe za
Wczytaj bibliotekę ponownie
Ustawienia
Gdzie
Na stronach gier w sklepie
Na stronach społeczności i kart kolekcjonerskich
Małe znaczniki na obrazkach w listach i wyszukiwarce
Co jest pokazywane
Pasek postępu
Przycisk uruchamiania i zatrzymywania
Czy gra jest na darmowej liście
Zaawansowane
Miejsce ramki
Na stronie
Prawy dolny róg
Lewy dolny róg
Ukryj ramkę po osiągnięciu celu
Pytaj przed zatrzymaniem
Pytaj program co … sekund
Liczba na ikonie
Działające gry
Gry jeszcze otwarte
Brak
Znaczniki w listach dla
Wszystkich gier
Nieukończonych gier
Na pewno zatrzymać?
Wstrzymano
Zapisano
Cena
Najniższa cena
Najniższa widziana tutaj od $1
Teraz w najniższej cenie
$1 powyżej najniższej ceny
Cena i najniższa cena w sklepie
Ceny także dla gier, które masz
Wyróżniaj do … % powyżej najniższej ceny""",
    "ru": """Показывает на страницах Steam, что Steam Idle Automation на вашем ПК знает об игре, и запускает или останавливает её.
Запущена
Ждёт
Цель достигнута
Исключена
Часы
Достижения
Запустить
Остановить
В вашем бесплатном списке, ещё не добавлена
Добавлена через ваш бесплатный список
Ещё не подключено. Щёлкните значок расширения вверху браузера.
Программа не отвечает. Открыта ли она и включено ли расширение для браузера в её настройках?
Неверный ключ. Скопируйте код подключения из программы ещё раз.
Слишком много неверных ключей. Подождите минуту.
Программа разрешает расширению только смотреть. Это можно изменить в её настройках.
Вы исключили эту игру в программе.
В библиотеке программы нет этой игры.
Не получилось. Подробности в журнале программы.
Это не код подключения. Он выглядит так: 8767:siab_…
Браузер не разрешил подключение. Нажмите «Подключить» ещё раз и согласитесь.
Код подключения
В программе: Настройки, «Расширение для браузера», «Копировать».
Подключить
Отключить
Подключено к версии $1
Время в игре
Запустить все
Остановить все
Сейчас запущено
Ничего не запущено.
Готово через
Обновить библиотеку
Настройки
Где
На страницах игр в магазине
На страницах сообщества и коллекционных карточек
Маленькие метки на картинках в списках и поиске
Что показывать
Полоса прогресса
Кнопка запуска и остановки
Есть ли игра в бесплатном списке
Дополнительно
Место блока
На странице
Правый нижний угол
Левый нижний угол
Скрывать блок, когда цель достигнута
Спрашивать перед остановкой
Опрашивать программу каждые … секунд
Число на значке
Запущенные игры
Ещё не готовые игры
Нет
Метки в списках для
Всех игр
Незавершённых игр
Точно остановить?
Пауза
Сохранено
Цена
Самая низкая цена
Самая низкая, замеченная здесь с $1
Сейчас по самой низкой цене
на $1 выше самой низкой цены
Цена и самая низкая цена в магазине
Цены и для игр, которые у вас есть
Выделять до … % выше самой низкой цены""",
    "uk": """Показує на сторінках Steam, що Steam Idle Automation на вашому ПК знає про гру, і запускає або зупиняє її.
Запущена
Чекає
Ціль досягнута
Виключена
Години
Досягнення
Запустити
Зупинити
У вашому безкоштовному списку, ще не додана
Додана через ваш безкоштовний список
Ще не підключено. Клацніть значок розширення вгорі браузера.
Програма не відповідає. Чи вона відкрита і чи ввімкнено розширення для браузера в її налаштуваннях?
Неправильний ключ. Скопіюйте код підключення з програми ще раз.
Забагато неправильних ключів. Зачекайте хвилину.
Програма дозволяє розширенню лише дивитися. Це можна змінити в її налаштуваннях.
Ви виключили цю гру в програмі.
У бібліотеці програми немає цієї гри.
Не вийшло. Докладніше в журналі програми.
Це не код підключення. Він виглядає так: 8767:siab_…
Браузер не дозволив підключення. Натисніть «Підключити» ще раз і погодьтеся.
Код підключення
У програмі: Налаштування, «Розширення для браузера», «Копіювати».
Підключити
Відключити
Підключено до версії $1
Час у грі
Запустити всі
Зупинити всі
Зараз запущено
Нічого не запущено.
Готово через
Оновити бібліотеку
Налаштування
Де
На сторінках ігор у крамниці
На сторінках спільноти й колекційних карток
Маленькі позначки на картинках у списках і пошуку
Що показувати
Смуга прогресу
Кнопка запуску й зупинки
Чи є гра в безкоштовному списку
Додатково
Місце блока
На сторінці
Правий нижній кут
Лівий нижній кут
Ховати блок, коли ціль досягнута
Питати перед зупинкою
Опитувати програму кожні … секунд
Число на значку
Запущені ігри
Ще не готові ігри
Немає
Позначки в списках для
Усіх ігор
Незавершених ігор
Справді зупинити?
Пауза
Збережено
Ціна
Найнижча ціна
Найнижча, помічена тут з $1
Зараз за найнижчою ціною
на $1 вище за найнижчу ціну
Ціна та найнижча ціна в крамниці
Ціни й для ігор, які у вас є
Виділяти до … % вище за найнижчу ціну""",
    "tr": """Steam sayfalarında, PC'nizdeki Steam Idle Automation'ın bir oyun hakkında bildiklerini gösterir; oyunu başlatır veya durdurur.
Çalışıyor
Bekliyor
Hedefe ulaşıldı
Hariç tutuldu
Saat
Başarımlar
Başlat
Durdur
Ücretsiz listenizde, henüz eklenmedi
Ücretsiz listenizle eklendi
Henüz bağlı değil. Tarayıcının üstündeki uzantı simgesine tıklayın.
Program yanıt vermiyor. Açık mı ve ayarlarında tarayıcı uzantısı etkin mi?
Anahtar yanlış. Bağlantı kodunu programdan yeniden kopyalayın.
Çok fazla yanlış anahtar. Bir dakika bekleyin.
Program uzantının yalnızca bakmasına izin veriyor. Bunu programın ayarlarından değiştirebilirsiniz.
Bu oyunu programda hariç tuttunuz.
Bu oyun programın kütüphanesinde yok.
Olmadı. Programın günlüğünde daha fazlası yazıyor.
Bu bir bağlantı kodu değil. Şuna benzer: 8767:siab_…
Tarayıcı bağlantıya izin vermedi. Yeniden “Bağlan”a basıp onaylayın.
Bağlantı kodu
Programda: Ayarlar, “Tarayıcı uzantısı”, “Kopyala”.
Bağlan
Bağlantıyı kes
$1 sürümüne bağlı
Oynama süresi
Tümünü başlat
Tümünü durdur
Şu an çalışan
Hiçbir şey çalışmıyor.
Bitmesine
Kütüphaneyi yenile
Ayarlar
Nerede
Mağazadaki oyun sayfalarında
Topluluk ve takas kartı sayfalarında
Listelerde ve aramada resimlerin üstünde küçük işaretler
Ne gösterilsin
İlerleme çubuğu
Başlatma ve durdurma düğmesi
Oyunun ücretsiz listede olup olmadığı
Gelişmiş
Kutunun yeri
Sayfanın içinde
Sağ alt köşe
Sol alt köşe
Hedefe ulaşınca kutuyu gizle
Durdurmadan önce sor
Programa … saniyede bir sor
Simgedeki sayı
Çalışan oyunlar
Bitmemiş oyunlar
Yok
Listelerde işaret
Tüm oyunlar
Bitmemiş oyunlar
Gerçekten durdurulsun mu?
Duraklatıldı
Kaydedildi
Fiyat
En düşük fiyat
Burada görülen en düşük fiyat ($1 tarihinden beri)
Şu anda en düşük fiyatında
En düşük fiyatın $1 üzerinde
Mağazada fiyat ve en düşük fiyat
Sahip olduğunuz oyunlarda da fiyatlar
En düşük fiyatın en çok % … üzerindeyse vurgula""",
    "ja": """PC の Steam Idle Automation が知っているゲームの状況を Steam のページに表示し、開始・停止もできます。
実行中
待機中
目標達成
除外中
時間
実績
開始
停止
無料リストにあり、まだ追加されていません
無料リストから追加済み
まだ接続されていません。ブラウザー上部の拡張機能のアイコンをクリックしてください。
プログラムが応答しません。起動していますか？設定でブラウザー拡張機能はオンですか？
キーが違います。プログラムから接続コードをもう一度コピーしてください。
間違ったキーが多すぎます。1 分待ってください。
プログラムは拡張機能に閲覧だけを許可しています。プログラムの設定で変更できます。
このゲームはプログラムで除外されています。
このゲームはプログラムのライブラリにありません。
うまくいきませんでした。詳しくはプログラムのログをご覧ください。
これは接続コードではありません。8767:siab_… のような形です
ブラウザーが接続を許可していません。もう一度「接続」を押して許可してください。
接続コード
プログラムの「設定」→「ブラウザー拡張機能」→「コピー」。
接続
切断
バージョン $1 に接続済み
プレイ時間
すべて開始
すべて停止
実行中のゲーム
何も実行されていません。
完了まで
ライブラリを再読み込み
設定
場所
ストアのゲームページ
コミュニティとトレーディングカードのページ
リストや検索の画像に小さな印
表示する内容
進行状況バー
開始・停止ボタン
無料リストにあるかどうか
詳細設定
ボックスの位置
ページ内
右下の隅
左下の隅
目標を達成したらボックスを隠す
停止する前に確認する
プログラムに問い合わせる間隔（秒）
アイコンの数字
実行中のゲーム
未完了のゲーム
なし
リストで印を付けるゲーム
すべてのゲーム
未完了のゲーム
本当に停止しますか？
一時停止中
保存しました
価格
過去最安値
ここで確認した最安値（$1 以降）
現在、過去最安値です
過去最安値より $1 高い
ストアで価格と過去最安値
所有しているゲームにも価格を表示
過去最安値の … % 増しまでを強調表示""",
    "zh_CN": """在 Steam 页面上显示你电脑中的 Steam Idle Automation 所掌握的游戏情况，并可启动或停止它。
运行中
等待中
已达目标
已排除
时长
成就
启动
停止
在你的免费列表中，尚未添加
已通过你的免费列表添加
尚未连接。请点击浏览器顶部的扩展图标。
程序没有响应。它打开了吗？其设置中的浏览器扩展是否已开启？
密钥不正确。请从程序中重新复制连接代码。
错误密钥太多。请等待一分钟。
程序只允许扩展查看。你可以在程序设置中更改。
你已在程序中排除此游戏。
程序的库中没有此游戏。
没有成功。程序日志中有更多信息。
这不是连接代码。它的样子是 8767:siab_…
浏览器未允许连接。请再次点击“连接”并同意。
连接代码
在程序中：设置，“浏览器扩展”，“复制”。
连接
断开
已连接到版本 $1
游戏时间
全部启动
全部停止
正在运行
没有正在运行的游戏。
剩余时间
重新加载库
设置
位置
商店的游戏页面
社区和集换式卡牌页面
列表和搜索图片上的小标记
显示内容
进度条
启动和停止按钮
游戏是否在免费列表中
高级
方框位置
页面内
右下角
左下角
达到目标后隐藏方框
停止前询问
每隔多少秒询问程序
图标上的数字
运行中的游戏
未完成的游戏
无
列表标记适用于
所有游戏
未完成的游戏
确定要停止吗？
已暂停
已保存
价格
历史最低价
自 $1 起在此见过的最低价
目前是历史最低价
比历史最低价高 $1
商店中的价格和历史最低价
已拥有的游戏也显示价格
高出历史最低价不超过 … % 时突出显示""",
    "zh_TW": """在 Steam 頁面上顯示你電腦中的 Steam Idle Automation 所掌握的遊戲情況，並可啟動或停止它。
執行中
等待中
已達目標
已排除
時數
成就
啟動
停止
在你的免費清單中，尚未加入
已透過你的免費清單加入
尚未連線。請點擊瀏覽器頂端的擴充功能圖示。
程式沒有回應。它開啟了嗎？其設定中的瀏覽器擴充功能是否已開啟？
金鑰不正確。請從程式中重新複製連線代碼。
錯誤金鑰太多。請等待一分鐘。
程式只允許擴充功能查看。你可以在程式設定中更改。
你已在程式中排除此遊戲。
程式的收藏庫中沒有此遊戲。
沒有成功。程式記錄中有更多資訊。
這不是連線代碼。它的樣子是 8767:siab_…
瀏覽器未允許連線。請再次按下「連線」並同意。
連線代碼
在程式中：設定，「瀏覽器擴充功能」，「複製」。
連線
中斷連線
已連線到版本 $1
遊戲時間
全部啟動
全部停止
正在執行
沒有正在執行的遊戲。
剩餘時間
重新載入收藏庫
設定
位置
商店的遊戲頁面
社群和交換卡片頁面
清單和搜尋圖片上的小標記
顯示內容
進度列
啟動和停止按鈕
遊戲是否在免費清單中
進階
方框位置
頁面內
右下角
左下角
達到目標後隱藏方框
停止前詢問
每隔多少秒詢問程式
圖示上的數字
執行中的遊戲
未完成的遊戲
無
清單標記適用於
所有遊戲
未完成的遊戲
確定要停止嗎？
已暫停
已儲存
價格
歷史最低價
自 $1 起在此見過的最低價
目前是歷史最低價
比歷史最低價高 $1
商店中的價格和歷史最低價
已擁有的遊戲也顯示價格
高出歷史最低價不超過 … % 時醒目顯示""",
    "ko": """PC의 Steam Idle Automation이 게임에 대해 아는 내용을 Steam 페이지에 보여 주고, 게임을 시작하거나 중지합니다.
실행 중
대기 중
목표 달성
제외됨
시간
도전 과제
시작
중지
무료 목록에 있음, 아직 추가되지 않음
무료 목록으로 추가됨
아직 연결되지 않았습니다. 브라우저 위쪽의 확장 프로그램 아이콘을 클릭하세요.
프로그램이 응답하지 않습니다. 열려 있나요? 설정에서 브라우저 확장 프로그램이 켜져 있나요?
키가 잘못되었습니다. 프로그램에서 연결 코드를 다시 복사하세요.
잘못된 키가 너무 많습니다. 1분 기다리세요.
프로그램이 확장 프로그램에 보기만 허용합니다. 프로그램 설정에서 바꿀 수 있습니다.
프로그램에서 이 게임을 제외했습니다.
프로그램의 라이브러리에 이 게임이 없습니다.
실패했습니다. 프로그램 로그에 자세한 내용이 있습니다.
연결 코드가 아닙니다. 8767:siab_… 형태입니다
브라우저가 연결을 허용하지 않았습니다. ‘연결’을 다시 누르고 동의하세요.
연결 코드
프로그램에서: 설정, ‘브라우저 확장 프로그램’, ‘복사’.
연결
연결 해제
버전 $1에 연결됨
플레이 시간
모두 시작
모두 중지
지금 실행 중
실행 중인 게임이 없습니다.
완료까지
라이브러리 다시 불러오기
설정
위치
상점의 게임 페이지
커뮤니티 및 트레이딩 카드 페이지
목록과 검색의 그림에 작은 표시
표시할 내용
진행률 막대
시작 및 중지 버튼
무료 목록에 있는지 여부
고급
상자 위치
페이지 안
오른쪽 아래 모서리
왼쪽 아래 모서리
목표를 달성하면 상자 숨기기
중지하기 전에 묻기
프로그램에 묻는 간격(초)
아이콘의 숫자
실행 중인 게임
아직 남은 게임
없음
목록 표시 대상
모든 게임
끝나지 않은 게임
정말 중지할까요?
일시 중지됨
저장됨
가격
역대 최저가
$1부터 여기서 본 최저가
지금이 역대 최저가
역대 최저가보다 $1 비쌈
상점에서 가격과 역대 최저가
보유한 게임에도 가격 표시
역대 최저가보다 … % 높은 가격까지 강조""",
    "ar": """تعرض على صفحات Steam ما يعرفه Steam Idle Automation على حاسوبك عن اللعبة، وتشغّلها أو توقفها.
تعمل
تنتظر
تحقق الهدف
مستبعدة
الساعات
الإنجازات
تشغيل
إيقاف
في قائمتك المجانية، لم تُضف بعد
أُضيفت عبر قائمتك المجانية
غير متصلة بعد. انقر أيقونة الإضافة أعلى المتصفح.
البرنامج لا يجيب. هل هو مفتوح، وهل إضافة المتصفح مفعّلة في إعداداته؟
المفتاح خاطئ. انسخ رمز الاتصال من البرنامج مرة أخرى.
مفاتيح خاطئة كثيرة. انتظر دقيقة.
يسمح البرنامج للإضافة بالمشاهدة فقط. يمكنك تغيير ذلك في إعداداته.
لقد استبعدت هذه اللعبة في البرنامج.
هذه اللعبة ليست في مكتبة البرنامج.
لم ينجح ذلك. سجل البرنامج يوضح المزيد.
هذا ليس رمز اتصال. شكله هكذا: 8767:siab_…
لم يسمح المتصفح بالاتصال. اضغط «اتصال» مرة أخرى ووافق.
رمز الاتصال
في البرنامج: الإعدادات، «إضافة المتصفح»، «نسخ».
اتصال
قطع الاتصال
متصلة بالإصدار $1
وقت اللعب
تشغيل الكل
إيقاف الكل
تعمل الآن
لا شيء يعمل.
تنتهي خلال
إعادة تحميل المكتبة
الإعدادات
أين
في صفحات الألعاب في المتجر
في صفحات المجتمع وبطاقات التبادل
علامات صغيرة على الصور في القوائم والبحث
ما يُعرض
شريط التقدم
زر التشغيل والإيقاف
هل اللعبة في القائمة المجانية
متقدم
مكان المربع
داخل الصفحة
الزاوية السفلية اليمنى
الزاوية السفلية اليسرى
إخفاء المربع عند تحقق الهدف
السؤال قبل الإيقاف
سؤال البرنامج كل … ثانية
الرقم على الأيقونة
الألعاب العاملة
الألعاب المتبقية
بلا
العلامات في القوائم لـ
كل الألعاب
الألعاب غير المنتهية
هل تريد الإيقاف حقًا؟
متوقف مؤقتًا
حُفظ
السعر
أدنى سعر
أدنى سعر شوهد هنا منذ $1
الآن بأدنى سعر
أعلى من أدنى سعر بمقدار $1
السعر وأدنى سعر في المتجر
الأسعار أيضًا للألعاب التي تملكها
تمييز حتى … % فوق أدنى سعر""",
    "hi": """Steam के पेजों पर दिखाता है कि आपके PC का Steam Idle Automation किसी गेम के बारे में क्या जानता है, और उसे शुरू या बंद करता है।
चल रहा है
इंतज़ार में
लक्ष्य पूरा
छोड़ा गया
घंटे
उपलब्धियाँ
शुरू करें
बंद करें
आपकी मुफ़्त सूची में, अभी जोड़ा नहीं गया
आपकी मुफ़्त सूची से जोड़ा गया
अभी कनेक्ट नहीं है। ब्राउज़र में ऊपर एक्सटेंशन के आइकन पर क्लिक करें।
प्रोग्राम जवाब नहीं दे रहा। क्या वह खुला है, और क्या उसकी सेटिंग में ब्राउज़र एक्सटेंशन चालू है?
कुंजी गलत है। प्रोग्राम से कनेक्शन कोड फिर से कॉपी करें।
बहुत सारी गलत कुंजियाँ। एक मिनट रुकें।
प्रोग्राम एक्सटेंशन को केवल देखने देता है। आप इसे उसकी सेटिंग में बदल सकते हैं।
आपने इस गेम को प्रोग्राम में छोड़ रखा है।
यह गेम प्रोग्राम की लाइब्रेरी में नहीं है।
यह नहीं हो पाया। प्रोग्राम के लॉग में और जानकारी है।
यह कनेक्शन कोड नहीं है। वह 8767:siab_… जैसा दिखता है
ब्राउज़र ने कनेक्शन की अनुमति नहीं दी। “कनेक्ट करें” फिर दबाएँ और सहमति दें।
कनेक्शन कोड
प्रोग्राम में: सेटिंग्स, “ब्राउज़र एक्सटेंशन”, “कॉपी करें”।
कनेक्ट करें
डिस्कनेक्ट करें
संस्करण $1 से कनेक्ट है
खेलने का समय
सभी शुरू करें
सभी बंद करें
अभी चल रहे हैं
कुछ नहीं चल रहा।
पूरा होने में
लाइब्रेरी फिर से लोड करें
सेटिंग्स
कहाँ
स्टोर के गेम पेजों पर
कम्युनिटी और ट्रेडिंग कार्ड पेजों पर
सूचियों और खोज में चित्रों पर छोटे निशान
क्या दिखाया जाए
प्रगति पट्टी
शुरू और बंद करने का बटन
गेम मुफ़्त सूची में है या नहीं
उन्नत
बॉक्स की जगह
पेज के अंदर
नीचे दायाँ कोना
नीचे बायाँ कोना
लक्ष्य पूरा होने पर बॉक्स छिपाएँ
बंद करने से पहले पूछें
हर … सेकंड में प्रोग्राम से पूछें
आइकन पर संख्या
चल रहे गेम
बाकी गेम
कोई नहीं
सूचियों में निशान
सभी गेम
अधूरे गेम
सच में बंद करें?
रुका हुआ
सहेजा गया
कीमत
सबसे कम कीमत
$1 से यहाँ देखी गई सबसे कम कीमत
अभी सबसे कम कीमत पर
सबसे कम कीमत से $1 ज़्यादा
स्टोर में कीमत और सबसे कम कीमत
आपके पास मौजूद गेम की भी कीमतें
सबसे कम कीमत से … % ऊपर तक हाइलाइट करें""",
    "id": """Menampilkan di Steam apa yang diketahui Steam Idle Automation di PC-mu tentang sebuah game, dan memulai atau menghentikannya.
Berjalan
Menunggu
Target tercapai
Dikecualikan
Jam
Pencapaian
Mulai
Hentikan
Ada di daftar gratismu, belum ditambahkan
Ditambahkan lewat daftar gratismu
Belum terhubung. Klik ikon ekstensi di bagian atas browser.
Program tidak menjawab. Apakah terbuka, dan apakah ekstensi browser aktif di pengaturannya?
Kuncinya salah. Salin lagi kode koneksi dari program.
Terlalu banyak kunci salah. Tunggu satu menit.
Program hanya mengizinkan ekstensi melihat. Kamu bisa mengubahnya di pengaturannya.
Kamu mengecualikan game ini di program.
Program tidak punya game ini di pustakanya.
Itu tidak berhasil. Log program menjelaskan lebih banyak.
Itu bukan kode koneksi. Bentuknya seperti 8767:siab_…
Browser belum mengizinkan koneksinya. Tekan “Hubungkan” lagi dan setujui.
Kode koneksi
Di program: Pengaturan, “Ekstensi browser”, “Salin”.
Hubungkan
Putuskan
Terhubung dengan versi $1
Waktu bermain
Mulai semua
Hentikan semua
Sedang berjalan
Tidak ada yang berjalan.
Selesai dalam
Muat ulang pustaka
Pengaturan
Di mana
Di halaman game di toko
Di halaman komunitas dan kartu trading
Tanda kecil pada gambar di daftar dan di pencarian
Yang ditampilkan
Batang kemajuan
Tombol untuk mulai dan berhenti
Apakah game ada di daftar gratis
Lanjutan
Tempat kotaknya
Di dalam halaman
Sudut kanan bawah
Sudut kiri bawah
Sembunyikan kotak saat target tercapai
Tanya sebelum menghentikan
Tanya program setiap … detik
Angka di ikon
Game yang berjalan
Game yang belum selesai
Tidak ada
Tanda di daftar untuk
Semua game
Game yang belum selesai
Yakin hentikan?
Dijeda
Tersimpan
Harga
Harga terendah
Terendah yang terlihat di sini sejak $1
Sekarang di harga terendahnya
$1 di atas harga terendah
Harga dan harga terendah di toko
Harga juga untuk game yang kamu miliki
Sorot sampai … % di atas harga terendah""",
    "vi": """Cho thấy trên trang Steam những gì Steam Idle Automation trên PC của bạn biết về một game, và chạy hoặc dừng nó.
Đang chạy
Đang chờ
Đã đạt mục tiêu
Bị loại trừ
Giờ
Thành tựu
Chạy
Dừng
Nằm trong danh sách miễn phí của bạn, chưa được thêm
Đã thêm qua danh sách miễn phí của bạn
Chưa kết nối. Hãy bấm vào biểu tượng của tiện ích ở phía trên trình duyệt.
Chương trình không trả lời. Nó có đang mở không, và tiện ích trình duyệt có được bật trong cài đặt của nó không?
Khóa sai. Hãy chép lại mã kết nối từ chương trình.
Quá nhiều khóa sai. Hãy chờ một phút.
Chương trình chỉ cho tiện ích xem. Bạn có thể đổi điều đó trong cài đặt của nó.
Bạn đã loại trừ game này trong chương trình.
Chương trình không có game này trong thư viện.
Không thành công. Nhật ký của chương trình nói rõ hơn.
Đó không phải mã kết nối. Nó trông giống 8767:siab_…
Trình duyệt không cho phép kết nối. Hãy bấm “Kết nối” lần nữa và đồng ý.
Mã kết nối
Trong chương trình: Cài đặt, “Tiện ích trình duyệt”, “Chép”.
Kết nối
Ngắt kết nối
Đã kết nối với phiên bản $1
Thời gian chơi
Chạy tất cả
Dừng tất cả
Đang chạy
Không có gì đang chạy.
Xong sau
Tải lại thư viện
Cài đặt
Ở đâu
Trên trang game trong cửa hàng
Trên trang cộng đồng và trang thẻ bài
Dấu nhỏ trên ảnh trong danh sách và khi tìm kiếm
Hiện những gì
Thanh tiến độ
Nút chạy và dừng
Game có nằm trong danh sách miễn phí không
Nâng cao
Vị trí của khung
Trong trang
Góc dưới bên phải
Góc dưới bên trái
Ẩn khung khi đã đạt mục tiêu
Hỏi trước khi dừng
Hỏi chương trình mỗi … giây
Con số trên biểu tượng
Game đang chạy
Game còn lại
Không có
Dấu trong danh sách cho
Mọi game
Game chưa xong
Thật sự dừng?
Tạm dừng
Đã lưu
Giá
Giá thấp nhất
Giá thấp nhất thấy ở đây từ $1
Hiện đang ở giá thấp nhất
cao hơn giá thấp nhất $1
Giá và giá thấp nhất trong cửa hàng
Cả giá của game bạn đã có
Tô nổi đến … % trên giá thấp nhất""",
    "th": """แสดงบนหน้าของ Steam ว่า Steam Idle Automation บนพีซีของคุณรู้อะไรเกี่ยวกับเกม และสั่งเริ่มหรือหยุดมัน
กำลังรัน
รออยู่
ถึงเป้าหมาย
เว้นไว้
ชั่วโมง
รางวัลความสำเร็จ
เริ่ม
หยุด
อยู่ในรายการฟรีของคุณ ยังไม่ได้เพิ่ม
เพิ่มผ่านรายการฟรีของคุณแล้ว
ยังไม่ได้เชื่อมต่อ คลิกไอคอนของส่วนขยายด้านบนของเบราว์เซอร์
โปรแกรมไม่ตอบ มันเปิดอยู่ไหม และเปิดส่วนขยายเบราว์เซอร์ไว้ในการตั้งค่าของมันหรือยัง?
คีย์ผิด คัดลอกรหัสเชื่อมต่อจากโปรแกรมอีกครั้ง
คีย์ผิดหลายครั้งเกินไป รอหนึ่งนาที
โปรแกรมให้ส่วนขยายดูได้อย่างเดียว เปลี่ยนได้ในการตั้งค่าของมัน
คุณเว้นเกมนี้ไว้ในโปรแกรม
โปรแกรมไม่มีเกมนี้ในคลังของมัน
ไม่สำเร็จ บันทึกของโปรแกรมบอกได้มากกว่านี้
นี่ไม่ใช่รหัสเชื่อมต่อ มันหน้าตาแบบ 8767:siab_…
เบราว์เซอร์ไม่อนุญาตการเชื่อมต่อ กด "เชื่อมต่อ" อีกครั้งแล้วตกลง
รหัสเชื่อมต่อ
ในโปรแกรม: การตั้งค่า, "ส่วนขยายเบราว์เซอร์", "คัดลอก"
เชื่อมต่อ
ตัดการเชื่อมต่อ
เชื่อมต่อกับเวอร์ชัน $1 แล้ว
เวลาเล่น
เริ่มทั้งหมด
หยุดทั้งหมด
กำลังรันอยู่ตอนนี้
ไม่มีอะไรรันอยู่
เสร็จในอีก
โหลดคลังใหม่
การตั้งค่า
ที่ไหน
บนหน้าเกมในร้านค้า
บนหน้าชุมชนและหน้าการ์ดสะสม
ป้ายเล็ก ๆ บนรูปในรายการและในการค้นหา
แสดงอะไรบ้าง
แถบความคืบหน้า
ปุ่มเริ่มและหยุด
เกมอยู่ในรายการฟรีหรือไม่
ขั้นสูง
ตำแหน่งของกล่อง
ในหน้า
มุมล่างขวา
มุมล่างซ้าย
ซ่อนกล่องเมื่อถึงเป้าหมาย
ถามก่อนหยุด
ถามโปรแกรมทุก … วินาที
ตัวเลขบนไอคอน
เกมที่รันอยู่
เกมที่ยังค้างอยู่
ไม่มี
ป้ายในรายการสำหรับ
ทุกเกม
เกมที่ยังไม่เสร็จ
หยุดจริง ๆ ไหม?
หยุดพักอยู่
บันทึกแล้ว
ราคา
ราคาต่ำสุด
ต่ำสุดที่เห็นที่นี่ตั้งแต่ $1
ตอนนี้อยู่ที่ราคาต่ำสุด
แพงกว่าราคาต่ำสุด $1
ราคาและราคาต่ำสุดในร้านค้า
ราคาสำหรับเกมที่คุณมีแล้วด้วย
เน้นเมื่อแพงกว่าราคาต่ำสุดไม่เกิน … %""",
    "bn": """আপনার পিসির Steam Idle Automation কোনো গেম সম্পর্কে যা জানে তা Steam-এর পাতায় দেখায়, আর গেমটি শুরু করে বা থামায়।
চলছে
অপেক্ষায়
লক্ষ্য পূরণ
বাদ দেওয়া
ঘণ্টা
অ্যাচিভমেন্ট
শুরু
থামান
আপনার ফ্রি তালিকায় আছে, এখনও যোগ হয়নি
আপনার ফ্রি তালিকা দিয়ে যোগ হয়েছে
এখনও যুক্ত নয়। ব্রাউজারের ওপরে এক্সটেনশনের আইকনে ক্লিক করুন।
প্রোগ্রাম উত্তর দিচ্ছে না। সেটি কি খোলা, আর তার সেটিংসে ব্রাউজার এক্সটেনশন কি চালু?
কী-টি ভুল। প্রোগ্রাম থেকে সংযোগের কোড আবার কপি করুন।
ভুল কী খুব বেশি হয়েছে। এক মিনিট অপেক্ষা করুন।
প্রোগ্রাম এক্সটেনশনকে শুধু দেখতে দেয়। তার সেটিংসে তা বদলাতে পারেন।
প্রোগ্রামে আপনি এই গেমটি বাদ দিয়েছেন।
প্রোগ্রামের লাইব্রেরিতে এই গেম নেই।
কাজ হয়নি। প্রোগ্রামের লগে আরও আছে।
এটি সংযোগের কোড নয়। দেখতে এমন হয়: 8767:siab_…
ব্রাউজার সংযোগের অনুমতি দেয়নি। আবার "যুক্ত করুন" চেপে সম্মতি দিন।
সংযোগ কোড
প্রোগ্রামে: সেটিংস, "ব্রাউজার এক্সটেনশন", "কপি করুন"।
যুক্ত করুন
সংযোগ কাটুন
সংস্করণ $1-এর সঙ্গে যুক্ত
খেলার সময়
সব শুরু করুন
সব থামান
এখন চলছে
কিছুই চলছে না।
শেষ হবে
লাইব্রেরি আবার লোড করুন
সেটিংস
কোথায়
স্টোরে গেমের পাতায়
কমিউনিটি ও ট্রেডিং কার্ডের পাতায়
তালিকা ও খোঁজের ছবিতে ছোট চিহ্ন
কী দেখানো হবে
অগ্রগতির বার
শুরু ও থামানোর বোতাম
গেমটি ফ্রি তালিকায় আছে কি না
উন্নত
বাক্সের জায়গা
পাতার ভেতরে
নিচে ডান কোণে
নিচে বাঁ কোণে
লক্ষ্য পূরণ হলে বাক্সটি লুকান
থামানোর আগে জিজ্ঞেস করুন
প্রতি … সেকেন্ডে প্রোগ্রামকে জিজ্ঞেস করুন
আইকনের সংখ্যা
চলমান গেম
এখনও বাকি গেম
কোনোটিই না
তালিকায় যাদের চিহ্ন থাকবে
সব গেম
শেষ হয়নি এমন গেম
সত্যিই থামাবেন?
বিরতিতে
সংরক্ষিত
দাম
সর্বনিম্ন দাম
$1 থেকে এখানে দেখা সর্বনিম্ন
এখন সর্বনিম্ন দামে আছে
সর্বনিম্ন দামের চেয়ে $1 বেশি
স্টোরে দাম ও সর্বনিম্ন দাম
আপনার আছে এমন গেমের দামও
সর্বনিম্ন দামের … % ওপর পর্যন্ত রঙিন করুন""",
    "ur": """Steam کے صفحوں پر دکھاتا ہے کہ آپ کے PC کا Steam Idle Automation کسی گیم کے بارے میں کیا جانتا ہے، اور اسے شروع کرتا یا روکتا ہے۔
چل رہی ہے
انتظار میں
ہدف پورا
خارج
گھنٹے
اچیومنٹس
شروع
روکیں
آپ کی مفت فہرست پر، ابھی شامل نہیں
آپ کی مفت فہرست سے شامل ہوئی
ابھی جڑا نہیں۔ براؤزر میں اوپر ایکسٹینشن کے آئیکن پر کلک کریں۔
پروگرام جواب نہیں دیتا۔ کیا وہ کھلا ہے، اور کیا اس کی سیٹنگز میں براؤزر ایکسٹینشن آن ہے؟
کلید غلط ہے۔ پروگرام سے رابطے کا کوڈ پھر کاپی کریں۔
بہت زیادہ غلط کلیدیں۔ ایک منٹ انتظار کریں۔
پروگرام ایکسٹینشن کو صرف دیکھنے دیتا ہے۔ آپ یہ اس کی سیٹنگز میں بدل سکتے ہیں۔
آپ نے پروگرام میں اس گیم کو خارج کر رکھا ہے۔
یہ گیم پروگرام کی لائبریری میں نہیں۔
یہ نہیں ہو سکا۔ پروگرام کے لاگ میں تفصیل ہے۔
یہ رابطے کا کوڈ نہیں۔ وہ ایسا دکھتا ہے: 8767:siab_…
براؤزر نے رابطے کی اجازت نہیں دی۔ ”جوڑیں“ پھر دبائیں اور ہاں کہیں۔
کنکشن کوڈ
پروگرام میں: سیٹنگز، ”براؤزر ایکسٹینشن“، ”کاپی“۔
جوڑیں
الگ کریں
ورژن $1 سے جڑا ہوا
کھیل کا وقت
سب شروع کریں
سب روکیں
ابھی چل رہی
کچھ نہیں چل رہا۔
مکمل ہو گا
لائبریری دوبارہ لوڈ کریں
سیٹنگز
کہاں
اسٹور میں گیمز کے صفحوں پر
کمیونٹی اور ٹریڈنگ کارڈز کے صفحوں پر
فہرستوں اور تلاش میں تصویروں پر چھوٹے نشان
کیا دکھایا جائے
پیش رفت کی پٹی
شروع اور روکنے کا بٹن
گیم مفت فہرست پر ہے یا نہیں
ایڈوانسڈ
خانے کی جگہ
صفحے کے اندر
نیچے دائیں کونا
نیچے بائیں کونا
ہدف پورا ہونے پر خانہ چھپائے
روکنے سے پہلے پوچھے
پروگرام سے ہر … سیکنڈ بعد پوچھے
آئیکن پر نمبر
چلتی گیمز
باقی گیمز
کوئی نہیں
فہرستوں میں نشان کن کے لیے
تمام گیمز
جو گیمز مکمل نہیں
واقعی روکیں؟
وقفے پر
محفوظ ہو گیا
قیمت
سب سے کم قیمت
$1 سے یہاں دیکھی گئی سب سے کم
ابھی اپنی سب سے کم قیمت پر
سب سے کم قیمت سے $1 اوپر
اسٹور میں قیمت اور سب سے کم قیمت
اپنی گیمز کی قیمتیں بھی
سب سے کم قیمت سے … % اوپر تک نمایاں کرے""",
}


def messages(lang: str) -> bytes:
    lines = TEXTS[lang].split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"{lang}: {len(lines)} texts, {len(KEYS)} keys")
    words = {"dir": "rtl" if lang in ("ar", "ur") else "ltr", **dict(zip(KEYS, lines))}
    return (json.dumps({k: {"message": v} for k, v in words.items()}, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


def main() -> None:
    for lang in TEXTS:
        path = TARGET / lang / "messages.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(messages(lang))


if __name__ == "__main__":
    main()
