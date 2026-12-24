"""Texts of the setup assistant (v4.7.4) in all 17 languages, merged into :data:`i18n.TEXTS`.

``KEYS`` names the lines of every language block, in the same order. An answer has three lines: its name,
what speaks for it and what speaks against it.
"""
from __future__ import annotations

KEYS = """sg_step sg_recommended sg_look sg_look_text
sg_phone sg_phone_off sg_phone_off_pro sg_phone_off_con sg_phone_home sg_phone_home_pro sg_phone_home_con
sg_phone_road sg_phone_road_pro sg_phone_road_con
sg_ai sg_ai_off sg_ai_off_pro sg_ai_off_con sg_ai_read sg_ai_read_pro sg_ai_read_con
sg_ai_control sg_ai_control_pro sg_ai_control_con
sg_pictures sg_pictures_off sg_pictures_off_pro sg_pictures_off_con sg_pictures_mine sg_pictures_mine_pro sg_pictures_mine_con
sg_pictures_store sg_pictures_store_pro sg_pictures_store_con
sg_program sg_program_off sg_program_off_pro sg_program_off_con sg_program_tray sg_program_tray_pro sg_program_tray_con
sg_program_always sg_program_always_pro sg_program_always_con
sg_about sg_where sg_standard sg_pick sg_free sg_cloud sg_bad sg_write sg_room sg_moves
sg_later sg_end sg_end_text sg_then
sg_n_phone sg_n_ai sg_n_pictures sg_n_program
sg_rest sg_todo_move_cache sg_todo_store_pictures sg_todo_phone sg_todo_road sg_todo_ai sg_open sg_again""".split()

_BLOCKS = {
"en": """
Step {n} of {all}
recommended
How should your window look?
Every click shows at once on the monitor over there.
Do you want to control it from your phone?
No, only here
Nothing to set up
No quick look from the couch
At home, in the Wi-Fi
Scan a QR code, done
Out of reach when you are not at home
Also when I am out
Works from anywhere, without a VPN
Needs a free Cloudflare account of your own
May an AI help?
No, thanks
Nothing leaves this computer
You do the clicking yourself
Only look
Answers questions about your games
It sees your list of games
Look and operate
Starts games when you ask for it
You hand over some of the control
Which pictures should stay on this computer?
None
Takes no space
They are loaded again every time
Only my games
All there at once, even offline
Takes a little space
The whole Steam store
The store search shows its pictures at once, too
Loads for about {a} to {b} hours
What should happen when you close the window?
Really quit
Nothing goes on in the background
Your games stop collecting
Go on next to the clock
Your games go on without a window
Easy to forget that it is running
The same, and start with the computer
You never have to think of it
One more program at every start
about {size}
Where to?
Standard folder
Choose …
{size} free
A cloud program uploads this folder all the time. Another one is better.
This folder cannot be used.
Nothing can be written to this folder.
There is not enough room here.
What is already there moves along.
Later
All set!
Click a line to change it. You find everything in the settings again.
The window then helps you with:
Phone
AI
Pictures
Closing
Almost done
Move the pictures to the new folder
Measure the store pictures and load them
Connect the phone with a QR code
Set up the way from outside
Connect the AI
Open
Open the setup assistant
""",
"de": """
Schritt {n} von {all}
empfohlen
Wie soll dein Fenster aussehen?
Jeder Klick ist sofort drüben auf dem Monitor zu sehen.
Möchtest du es vom Handy aus steuern?
Nein, nur hier
Nichts einzurichten
Kein schneller Blick vom Sofa
Zu Hause im WLAN
QR-Code scannen, fertig
Unterwegs nicht erreichbar
Auch unterwegs
Geht von überall, ohne VPN
Braucht ein eigenes kostenloses Cloudflare-Konto
Darf eine KI mithelfen?
Nein, danke
Nichts verlässt diesen PC
Du klickst selbst
Nur ansehen
Beantwortet Fragen zu deinen Spielen
Sie sieht deine Spieleliste
Ansehen und bedienen
Startet Spiele, wenn du es sagst
Du gibst etwas Kontrolle ab
Welche Bilder sollen auf diesem PC bleiben?
Keine
Braucht keinen Platz
Sie werden jedes Mal neu geladen
Nur meine Spiele
Alles sofort da, auch offline
Braucht ein bisschen Platz
Der ganze Steam-Store
Auch die Store-Suche zeigt sofort alle Bilder
Lädt etwa {a} bis {b} Stunden
Was soll passieren, wenn du das Fenster schließt?
Wirklich beenden
Nichts läuft im Hintergrund weiter
Deine Spiele sammeln dann nicht mehr
Neben der Uhr weiterlaufen
Deine Spiele laufen ohne Fenster weiter
Man vergisst leicht, dass es läuft
Genauso, und mit dem PC starten
Du musst nie wieder daran denken
Ein Programm mehr bei jedem Start
etwa {size}
Wohin damit?
Standardordner
Aussuchen …
{size} frei
Ein Cloud-Programm lädt diesen Ordner ständig hoch. Ein anderer ist besser.
Dieser Ordner lässt sich nicht verwenden.
In diesen Ordner lässt sich nichts schreiben.
Hier ist nicht genug Platz.
Was schon da ist, zieht mit um.
Später
Alles klar!
Klick auf eine Zeile, um sie zu ändern. In den Einstellungen findest du alles wieder.
Danach hilft dir das Fenster bei:
Handy
KI
Bilder
Schließen
Fast fertig
Bilder in den neuen Ordner umziehen
Store-Bilder ausmessen und laden
Handy per QR-Code verbinden
Den Weg von unterwegs einrichten
KI verbinden
Öffnen
Einrichtungsassistent öffnen
""",
"fr": """
Étape {n} sur {all}
recommandé
À quoi doit ressembler votre fenêtre ?
Chaque clic se voit tout de suite sur l'écran là-bas.
Voulez-vous la piloter depuis votre téléphone ?
Non, seulement ici
Rien à configurer
Pas de coup d'œil depuis le canapé
À la maison, en Wi-Fi
Scanner un QR code, c'est tout
Hors de portée quand vous êtes dehors
Aussi en déplacement
Marche de partout, sans VPN
Demande votre propre compte Cloudflare gratuit
Une IA peut-elle aider ?
Non merci
Rien ne quitte cet ordinateur
C'est vous qui cliquez
Regarder seulement
Répond aux questions sur vos jeux
Elle voit votre liste de jeux
Regarder et piloter
Lance des jeux quand vous le demandez
Vous cédez un peu de contrôle
Quelles images doivent rester sur cet ordinateur ?
Aucune
Ne prend pas de place
Elles sont rechargées à chaque fois
Seulement mes jeux
Tout est là aussitôt, même hors ligne
Prend un peu de place
Toute la boutique Steam
La recherche affiche aussi ses images aussitôt
Charge pendant environ {a} à {b} heures
Que faire quand vous fermez la fenêtre ?
Quitter vraiment
Rien ne continue en arrière-plan
Vos jeux arrêtent de collecter
Continuer près de l'horloge
Vos jeux continuent sans fenêtre
On oublie vite que ça tourne
Pareil, et démarrer avec l'ordinateur
Vous n'avez plus jamais à y penser
Un programme de plus à chaque démarrage
environ {size}
Où les mettre ?
Dossier standard
Choisir …
{size} libres
Un service cloud envoie ce dossier en permanence. Mieux vaut un autre.
Ce dossier ne peut pas être utilisé.
Impossible d'écrire dans ce dossier.
Il n'y a pas assez de place ici.
Ce qui s'y trouve déjà déménage aussi.
Plus tard
Tout est prêt !
Cliquez sur une ligne pour la modifier. Tout se retrouve dans les paramètres.
Ensuite, la fenêtre vous aide pour :
Téléphone
IA
Images
Fermeture
Presque fini
Déplacer les images dans le nouveau dossier
Mesurer les images de la boutique et les charger
Relier le téléphone par QR code
Configurer l'accès depuis l'extérieur
Relier l'IA
Ouvrir
Ouvrir l'assistant de configuration
""",
"es": """
Paso {n} de {all}
recomendado
¿Cómo quieres que se vea tu ventana?
Cada clic se ve al momento en el monitor de al lado.
¿Quieres controlarlo desde el móvil?
No, solo aquí
Nada que configurar
Sin vistazo rápido desde el sofá
En casa, por wifi
Escanear un código QR y listo
Fuera de casa no se llega
También fuera de casa
Funciona desde cualquier sitio, sin VPN
Necesita tu propia cuenta gratuita de Cloudflare
¿Puede ayudar una IA?
No, gracias
Nada sale de este ordenador
Los clics los haces tú
Solo mirar
Responde preguntas sobre tus juegos
Ve tu lista de juegos
Mirar y manejar
Inicia juegos cuando se lo pides
Cedes un poco de control
¿Qué imágenes deben quedarse en este ordenador?
Ninguna
No ocupa espacio
Se cargan de nuevo cada vez
Solo mis juegos
Todo al instante, incluso sin conexión
Ocupa un poco de espacio
Toda la tienda de Steam
La búsqueda también muestra sus imágenes al instante
Carga durante unas {a} a {b} horas
¿Qué debe pasar al cerrar la ventana?
Salir de verdad
Nada sigue en segundo plano
Tus juegos dejan de acumular
Seguir junto al reloj
Tus juegos siguen sin ventana
Es fácil olvidar que está en marcha
Igual, y arrancar con el ordenador
No tienes que volver a pensar en ello
Un programa más en cada arranque
unos {size}
¿Dónde?
Carpeta estándar
Elegir …
{size} libres
Un programa de nube sube esta carpeta todo el tiempo. Mejor otra.
Esta carpeta no se puede usar.
No se puede escribir en esta carpeta.
Aquí no hay espacio suficiente.
Lo que ya existe se muda también.
Más tarde
¡Todo listo!
Haz clic en una línea para cambiarla. Lo encuentras todo en los ajustes.
Después la ventana te ayuda con:
Móvil
IA
Imágenes
Al cerrar
Casi listo
Mover las imágenes a la nueva carpeta
Medir las imágenes de la tienda y cargarlas
Conectar el móvil con un código QR
Configurar el acceso desde fuera
Conectar la IA
Abrir
Abrir el asistente de configuración
""",
"it": """
Passo {n} di {all}
consigliato
Che aspetto deve avere la tua finestra?
Ogni clic si vede subito sul monitor lì accanto.
Vuoi controllarlo dal telefono?
No, solo qui
Niente da configurare
Nessuna occhiata veloce dal divano
A casa, in Wi-Fi
Scansiona un codice QR e basta
Fuori casa non è raggiungibile
Anche fuori casa
Funziona ovunque, senza VPN
Serve un tuo account Cloudflare gratuito
Può aiutare un'IA?
No, grazie
Niente lascia questo computer
I clic li fai tu
Solo guardare
Risponde a domande sui tuoi giochi
Vede il tuo elenco di giochi
Guardare e comandare
Avvia giochi quando lo chiedi
Cedi un po' di controllo
Quali immagini devono restare su questo computer?
Nessuna
Non occupa spazio
Vengono caricate ogni volta da capo
Solo i miei giochi
Tutto subito pronto, anche offline
Occupa un po' di spazio
Tutto il negozio di Steam
Anche la ricerca mostra subito le immagini
Carica per circa {a}–{b} ore
Cosa deve succedere quando chiudi la finestra?
Uscire davvero
Niente continua in sottofondo
I tuoi giochi smettono di accumulare
Continuare accanto all'orologio
I tuoi giochi continuano senza finestra
È facile dimenticare che è attivo
Uguale, e avviarsi con il computer
Non devi più pensarci
Un programma in più a ogni avvio
circa {size}
Dove?
Cartella standard
Scegli …
{size} liberi
Un programma cloud carica questa cartella di continuo. Meglio un'altra.
Questa cartella non si può usare.
In questa cartella non si può scrivere.
Qui non c'è abbastanza spazio.
Ciò che c'è già viene spostato insieme.
Più tardi
Tutto pronto!
Fai clic su una riga per cambiarla. Ritrovi tutto nelle impostazioni.
Poi la finestra ti aiuta con:
Telefono
IA
Immagini
Chiusura
Quasi finito
Spostare le immagini nella nuova cartella
Misurare le immagini del negozio e caricarle
Collegare il telefono con un codice QR
Configurare l'accesso da fuori
Collegare l'IA
Apri
Apri l'assistente di configurazione
""",
"pt-BR": """
Passo {n} de {all}
recomendado
Como deve ser a aparência da sua janela?
Cada clique aparece na hora no monitor ao lado.
Quer controlar pelo celular?
Não, só aqui
Nada para configurar
Sem olhadinha rápida do sofá
Em casa, no Wi-Fi
Escanear um QR code e pronto
Fora de casa não dá para acessar
Também fora de casa
Funciona de qualquer lugar, sem VPN
Precisa de uma conta gratuita sua na Cloudflare
Uma IA pode ajudar?
Não, obrigado
Nada sai deste computador
Você mesmo clica
Só olhar
Responde perguntas sobre seus jogos
Ela vê sua lista de jogos
Olhar e operar
Inicia jogos quando você pede
Você cede um pouco do controle
Quais imagens devem ficar neste computador?
Nenhuma
Não ocupa espaço
São carregadas de novo toda vez
Só os meus jogos
Tudo na hora, até sem internet
Ocupa um pouco de espaço
A loja Steam inteira
A busca também mostra as imagens na hora
Carrega por cerca de {a} a {b} horas
O que deve acontecer ao fechar a janela?
Sair de verdade
Nada continua em segundo plano
Seus jogos param de acumular
Continuar ao lado do relógio
Seus jogos continuam sem janela
É fácil esquecer que está rodando
Igual, e iniciar com o computador
Você nunca mais precisa pensar nisso
Um programa a mais em cada início
cerca de {size}
Onde?
Pasta padrão
Escolher …
{size} livres
Um programa de nuvem envia esta pasta o tempo todo. Outra é melhor.
Esta pasta não pode ser usada.
Não é possível gravar nesta pasta.
Não há espaço suficiente aqui.
O que já existe muda junto.
Mais tarde
Tudo pronto!
Clique em uma linha para mudá-la. Tudo também está nas configurações.
Depois a janela ajuda você com:
Celular
IA
Imagens
Ao fechar
Quase pronto
Mover as imagens para a nova pasta
Medir as imagens da loja e carregá-las
Conectar o celular com um QR code
Configurar o acesso de fora
Conectar a IA
Abrir
Abrir o assistente de configuração
""",
"nl": """
Stap {n} van {all}
aanbevolen
Hoe moet je venster eruitzien?
Elke klik zie je meteen daar op de monitor.
Wil je het met je telefoon bedienen?
Nee, alleen hier
Niets in te stellen
Geen snelle blik vanaf de bank
Thuis, via wifi
QR-code scannen, klaar
Onderweg niet bereikbaar
Ook onderweg
Werkt overal, zonder VPN
Vraagt een eigen gratis Cloudflare-account
Mag een AI meehelpen?
Nee, bedankt
Niets verlaat deze computer
Je klikt zelf
Alleen kijken
Beantwoordt vragen over je games
Die ziet je lijst met games
Kijken en bedienen
Start games als je het vraagt
Je geeft wat controle uit handen
Welke afbeeldingen moeten op deze computer blijven?
Geen
Kost geen ruimte
Ze worden elke keer opnieuw geladen
Alleen mijn games
Alles meteen daar, ook offline
Kost een beetje ruimte
De hele Steam-winkel
Ook het zoeken toont meteen alle afbeeldingen
Laadt ongeveer {a} tot {b} uur
Wat moet er gebeuren als je het venster sluit?
Echt afsluiten
Niets gaat op de achtergrond door
Je games verzamelen dan niet meer
Naast de klok doorgaan
Je games gaan zonder venster door
Je vergeet snel dat het draait
Hetzelfde, en met de computer starten
Je hoeft er nooit meer aan te denken
Eén programma extra bij elke start
ongeveer {size}
Waarheen?
Standaardmap
Kiezen …
{size} vrij
Een cloudprogramma uploadt deze map voortdurend. Een andere is beter.
Deze map kan niet worden gebruikt.
In deze map kan niets worden geschreven.
Hier is niet genoeg ruimte.
Wat er al is, verhuist mee.
Later
Alles klaar!
Klik op een regel om die te wijzigen. In de instellingen vind je alles terug.
Daarna helpt het venster je met:
Telefoon
AI
Afbeeldingen
Sluiten
Bijna klaar
Afbeeldingen naar de nieuwe map verhuizen
Winkelafbeeldingen meten en laden
Telefoon met een QR-code verbinden
De weg van buitenaf instellen
De AI verbinden
Openen
Installatieassistent openen
""",
"pl": """
Krok {n} z {all}
zalecane
Jak ma wyglądać Twoje okno?
Każde kliknięcie od razu widać na monitorze obok.
Chcesz sterować z telefonu?
Nie, tylko tutaj
Nic do ustawiania
Bez szybkiego zerknięcia z kanapy
W domu, przez Wi-Fi
Zeskanuj kod QR i gotowe
Poza domem niedostępne
Także poza domem
Działa wszędzie, bez VPN
Wymaga własnego darmowego konta Cloudflare
Czy AI może pomagać?
Nie, dziękuję
Nic nie opuszcza tego komputera
Klikasz samodzielnie
Tylko podgląd
Odpowiada na pytania o Twoje gry
Widzi Twoją listę gier
Podgląd i obsługa
Uruchamia gry na Twoją prośbę
Oddajesz trochę kontroli
Które obrazy mają zostać na tym komputerze?
Żadne
Nie zajmuje miejsca
Za każdym razem ładują się od nowa
Tylko moje gry
Wszystko od razu, także offline
Zajmuje trochę miejsca
Cały sklep Steam
Wyszukiwarka też od razu pokazuje obrazy
Ładuje się około {a}–{b} godzin
Co ma się stać po zamknięciu okna?
Naprawdę zakończyć
Nic nie działa w tle
Twoje gry przestają zbierać
Działać dalej przy zegarze
Twoje gry działają dalej bez okna
Łatwo zapomnieć, że działa
Tak samo, i start z komputerem
Nigdy więcej nie musisz o tym myśleć
Jeden program więcej przy każdym starcie
około {size}
Gdzie?
Folder standardowy
Wybierz …
{size} wolne
Program chmury ciągle wysyła ten folder. Lepszy będzie inny.
Tego folderu nie można użyć.
W tym folderze nie można zapisywać.
Tu nie ma dość miejsca.
To, co już jest, przeniesie się razem.
Później
Wszystko gotowe!
Kliknij wiersz, aby go zmienić. Wszystko znajdziesz też w ustawieniach.
Potem okno pomoże Ci z:
Telefon
AI
Obrazy
Zamykanie
Prawie gotowe
Przenieś obrazy do nowego folderu
Zmierz obrazy sklepu i załaduj je
Połącz telefon kodem QR
Skonfiguruj dostęp z zewnątrz
Połącz AI
Otwórz
Otwórz asystenta konfiguracji
""",
"ru": """
Шаг {n} из {all}
рекомендуется
Как должно выглядеть ваше окно?
Каждый щелчок сразу виден на мониторе рядом.
Хотите управлять с телефона?
Нет, только здесь
Ничего не нужно настраивать
С дивана не заглянуть
Дома, по Wi-Fi
Отсканировать QR-код, и готово
Вне дома недоступно
И вне дома тоже
Работает отовсюду, без VPN
Нужен свой бесплатный аккаунт Cloudflare
Можно ли ИИ помогать?
Нет, спасибо
Ничто не покидает этот компьютер
Нажимать нужно самостоятельно
Только смотреть
Отвечает на вопросы о ваших играх
Он видит ваш список игр
Смотреть и управлять
Запускает игры по вашей просьбе
Вы отдаёте часть контроля
Какие картинки оставить на этом компьютере?
Никакие
Не занимает места
Каждый раз загружаются заново
Только мои игры
Всё сразу на месте, даже офлайн
Занимает немного места
Весь магазин Steam
Поиск тоже сразу показывает картинки
Загружается примерно {a}–{b} ч
Что делать, когда вы закрываете окно?
Выйти совсем
В фоне ничего не остаётся
Ваши игры перестают копить время
Работать дальше у часов
Игры продолжают работать без окна
Легко забыть, что оно работает
Так же, и запускаться с компьютером
Больше не нужно об этом думать
Ещё одна программа при каждом запуске
около {size}
Куда?
Стандартная папка
Выбрать …
свободно {size}
Облачная программа постоянно выгружает эту папку. Лучше другая.
Эту папку нельзя использовать.
В эту папку нельзя записывать.
Здесь недостаточно места.
То, что уже есть, переедет вместе.
Позже
Всё готово!
Щёлкните по строке, чтобы изменить её. Всё это есть и в настройках.
Потом окно поможет с этим:
Телефон
ИИ
Картинки
Закрытие
Почти готово
Перенести картинки в новую папку
Измерить картинки магазина и загрузить их
Подключить телефон по QR-коду
Настроить доступ извне
Подключить ИИ
Открыть
Открыть помощник настройки
""",
"uk": """
Крок {n} з {all}
рекомендовано
Який вигляд має мати ваше вікно?
Кожне клацання одразу видно на моніторі поруч.
Хочете керувати з телефона?
Ні, лише тут
Нічого не треба налаштовувати
Із дивана не зазирнути
Удома, через Wi-Fi
Відсканувати QR-код, і готово
Поза домом недоступно
І поза домом теж
Працює звідусіль, без VPN
Потрібен власний безкоштовний акаунт Cloudflare
Чи може ШІ допомагати?
Ні, дякую
Ніщо не залишає цей комп'ютер
Натискати треба самостійно
Лише дивитися
Відповідає на запитання про ваші ігри
Він бачить ваш список ігор
Дивитися й керувати
Запускає ігри на ваше прохання
Ви віддаєте частину контролю
Які зображення залишити на цьому комп'ютері?
Жодних
Не займає місця
Щоразу завантажуються знову
Лише мої ігри
Усе одразу на місці, навіть офлайн
Займає трохи місця
Увесь магазин Steam
Пошук теж одразу показує зображення
Завантажується приблизно {a}–{b} год
Що робити, коли ви закриваєте вікно?
Вийти зовсім
У фоні нічого не лишається
Ваші ігри перестають накопичувати час
Працювати далі біля годинника
Ігри працюють далі без вікна
Легко забути, що воно працює
Так само, і запускатися з комп'ютером
Більше не треба про це думати
Ще одна програма під час кожного запуску
близько {size}
Куди?
Стандартна папка
Вибрати …
вільно {size}
Хмарна програма постійно вивантажує цю папку. Краще інша.
Цю папку не можна використати.
У цю папку не можна записувати.
Тут замало місця.
Те, що вже є, переїде разом.
Пізніше
Усе готово!
Клацніть рядок, щоб змінити його. Усе це є і в налаштуваннях.
Потім вікно допоможе з цим:
Телефон
ШІ
Зображення
Закриття
Майже готово
Перенести зображення в нову папку
Виміряти зображення магазину й завантажити їх
Під'єднати телефон за QR-кодом
Налаштувати доступ ззовні
Під'єднати ШІ
Відкрити
Відкрити помічник налаштування
""",
"tr": """
Adım {n} / {all}
önerilen
Penceren nasıl görünsün?
Her tıklama yandaki monitörde hemen görünür.
Telefondan kontrol etmek ister misin?
Hayır, yalnızca burada
Ayarlanacak bir şey yok
Koltuktan hızlı bir bakış yok
Evde, Wi-Fi ile
QR kodunu tara, bitti
Dışarıdayken ulaşılamaz
Dışarıdayken de
Her yerden çalışır, VPN gerekmez
Kendi ücretsiz Cloudflare hesabın gerekir
Bir yapay zekâ yardım etsin mi?
Hayır, teşekkürler
Bu bilgisayardan hiçbir şey çıkmaz
Tıklamaları kendin yaparsın
Yalnızca baksın
Oyunlarınla ilgili soruları yanıtlar
Oyun listeni görür
Baksın ve kullansın
Sen isteyince oyun başlatır
Kontrolün bir kısmını verirsin
Hangi resimler bu bilgisayarda kalsın?
Hiçbiri
Yer kaplamaz
Her seferinde yeniden yüklenir
Yalnızca oyunlarım
Hepsi hemen hazır, çevrimdışı bile
Biraz yer kaplar
Tüm Steam mağazası
Arama da resimleri hemen gösterir
Yaklaşık {a}–{b} saat yükler
Pencereyi kapatınca ne olsun?
Gerçekten çıksın
Arka planda hiçbir şey sürmez
Oyunların süre toplamayı bırakır
Saatin yanında sürsün
Oyunların pencere olmadan sürer
Çalıştığını unutmak kolay
Aynısı, bir de bilgisayarla başlasın
Bir daha düşünmen gerekmez
Her açılışta bir program daha
yaklaşık {size}
Nereye?
Standart klasör
Seç …
{size} boş
Bir bulut programı bu klasörü sürekli yükler. Başka biri daha iyi.
Bu klasör kullanılamaz.
Bu klasöre yazılamıyor.
Burada yeterli yer yok.
Zaten var olanlar da taşınır.
Sonra
Her şey hazır!
Değiştirmek için bir satıra tıkla. Hepsini ayarlarda da bulursun.
Ardından pencere şunlarda yardım eder:
Telefon
Yapay zekâ
Resimler
Kapatma
Neredeyse bitti
Resimleri yeni klasöre taşı
Mağaza resimlerini ölç ve yükle
Telefonu QR koduyla bağla
Dışarıdan erişimi ayarla
Yapay zekâyı bağla
Aç
Kurulum asistanını aç
""",
"ja": """
ステップ {n} / {all}
おすすめ
ウィンドウの見た目は？
クリックするたびに、あちらのモニターにすぐ表示されます。
スマホから操作しますか？
いいえ、ここだけ
設定は不要
ソファからさっと確認できない
自宅の Wi-Fi で
QR コードを読み取るだけ
外出中は使えない
外出中も
どこからでも使える、VPN 不要
自分の無料 Cloudflare アカウントが必要
AI に手伝ってもらいますか？
いいえ、結構です
何もこの PC から出ない
クリックは自分で行う
見るだけ
ゲームについての質問に答える
ゲームの一覧が AI に見える
見て操作する
頼めばゲームを起動する
操作の一部を任せることになる
どの画像をこの PC に残しますか？
なし
容量を使わない
毎回読み込み直す
自分のゲームだけ
すぐに表示、オフラインでも
少し容量を使う
Steam ストア全体
ストア検索の画像もすぐに表示
読み込みに約 {a}～{b} 時間かかる
ウィンドウを閉じたらどうしますか？
完全に終了する
バックグラウンドで何も動かない
ゲームの時間が貯まらなくなる
時計の横で続ける
ウィンドウなしでゲームが続く
動いていることを忘れやすい
同じく、PC と一緒に起動する
もう気にしなくていい
起動時のプログラムが一つ増える
約 {size}
保存先は？
標準フォルダー
選ぶ …
空き {size}
クラウドソフトがこのフォルダーを常にアップロードします。別の場所がおすすめです。
このフォルダーは使えません。
このフォルダーには書き込めません。
ここには十分な空きがありません。
すでにあるものも一緒に移動します。
あとで
準備完了！
行をクリックすると変更できます。すべて設定からも変えられます。
このあとウィンドウがお手伝いすること：
スマホ
AI
画像
閉じるとき
あと少し
画像を新しいフォルダーへ移動
ストア画像を計測して読み込む
QR コードでスマホを接続
外出先からの接続を設定
AI を接続
開く
セットアップアシスタントを開く
""",
"zh-CN": """
第 {n} 步，共 {all} 步
推荐
你的窗口要什么样子？
每次点击都会立刻显示在那边的显示器上。
想用手机控制吗？
不，只在这里
无需设置
不能在沙发上随手看一眼
在家，通过 Wi-Fi
扫描二维码即可
外出时无法连接
外出时也要
在哪里都能用，无需 VPN
需要你自己的免费 Cloudflare 账户
可以让 AI 帮忙吗？
不用了，谢谢
任何内容都不会离开这台电脑
需要你自己点击
只查看
回答关于你的游戏的问题
它能看到你的游戏列表
查看并操作
按你的要求启动游戏
你会交出一部分控制权
哪些图片要保留在这台电脑上？
都不保留
不占空间
每次都要重新加载
只保留我的游戏
立刻显示，离线也可以
占用少量空间
整个 Steam 商店
商店搜索也能立刻显示图片
加载大约需要 {a} 到 {b} 小时
关闭窗口时要怎样？
真正退出
后台不再运行任何东西
你的游戏不再累积时长
在时钟旁继续运行
没有窗口，游戏也继续
容易忘记它还在运行
同上，并随电脑启动
再也不用操心
每次开机多一个程序
约 {size}
放在哪里？
标准文件夹
选择…
可用 {size}
云盘程序会不断上传这个文件夹，换一个更好。
这个文件夹无法使用。
无法写入这个文件夹。
这里空间不够。
已有的内容会一起搬过去。
以后再说
全部就绪！
点击某一行即可修改。所有内容也都在设置里。
接下来窗口会帮你完成：
手机
AI
图片
关闭
快完成了
把图片搬到新文件夹
测量商店图片并加载
用二维码连接手机
设置外出连接
连接 AI
打开
打开设置助手
""",
"zh-TW": """
第 {n} 步，共 {all} 步
建議
你的視窗要什麼樣子？
每次點擊都會立刻顯示在那邊的螢幕上。
想用手機控制嗎？
不，只在這裡
不需設定
不能在沙發上隨手看一眼
在家，透過 Wi-Fi
掃描 QR 碼就好
外出時無法連線
外出時也要
在哪裡都能用，不需 VPN
需要你自己的免費 Cloudflare 帳戶
可以讓 AI 幫忙嗎？
不用了，謝謝
任何內容都不會離開這台電腦
需要你自己點擊
只查看
回答關於你的遊戲的問題
它看得到你的遊戲清單
查看並操作
依你的要求啟動遊戲
你會交出一部分控制權
哪些圖片要保留在這台電腦上？
都不保留
不占空間
每次都要重新載入
只保留我的遊戲
立刻顯示，離線也可以
占用少量空間
整個 Steam 商店
商店搜尋也能立刻顯示圖片
載入大約需要 {a} 到 {b} 小時
關閉視窗時要怎樣？
真正結束
背景不再執行任何東西
你的遊戲不再累積時數
在時鐘旁繼續執行
沒有視窗，遊戲也繼續
容易忘記它還在執行
同上，並隨電腦啟動
再也不用操心
每次開機多一個程式
約 {size}
放在哪裡？
標準資料夾
選擇…
可用 {size}
雲端程式會不斷上傳這個資料夾，換一個比較好。
這個資料夾無法使用。
無法寫入這個資料夾。
這裡空間不夠。
已有的內容會一起搬過去。
以後再說
全部就緒！
點擊某一行即可修改。所有內容也都在設定裡。
接下來視窗會幫你完成：
手機
AI
圖片
關閉
快完成了
把圖片搬到新資料夾
測量商店圖片並載入
用 QR 碼連接手機
設定外出連線
連接 AI
開啟
開啟設定助理
""",
"ko": """
{all}단계 중 {n}단계
추천
창을 어떤 모습으로 할까요?
클릭할 때마다 저쪽 모니터에 바로 보입니다.
휴대폰으로 조작할까요?
아니요, 여기서만
설정할 것이 없음
소파에서 바로 볼 수 없음
집에서 Wi-Fi로
QR 코드를 스캔하면 끝
밖에서는 연결되지 않음
밖에서도
어디서나 작동, VPN 불필요
본인의 무료 Cloudflare 계정이 필요
AI가 도와도 될까요?
아니요, 괜찮습니다
아무것도 이 컴퓨터를 떠나지 않음
클릭은 직접 해야 함
보기만
내 게임에 대한 질문에 답함
AI가 게임 목록을 봄
보고 조작하기
요청하면 게임을 시작함
조작 권한을 일부 넘겨줌
어떤 이미지를 이 컴퓨터에 둘까요?
없음
공간을 차지하지 않음
매번 다시 불러옴
내 게임만
바로 표시, 오프라인에서도
공간을 조금 차지함
Steam 상점 전체
상점 검색에서도 이미지가 바로 보임
약 {a}~{b}시간 동안 불러옴
창을 닫으면 어떻게 할까요?
완전히 종료
백그라운드에서 아무것도 실행되지 않음
게임 시간이 더 쌓이지 않음
시계 옆에서 계속
창 없이도 게임이 계속됨
실행 중인 것을 잊기 쉬움
똑같이, 컴퓨터와 함께 시작
다시는 신경 쓸 필요 없음
켤 때마다 프로그램이 하나 더
약 {size}
어디에 둘까요?
표준 폴더
선택 …
{size} 남음
클라우드 프로그램이 이 폴더를 계속 업로드합니다. 다른 폴더가 좋습니다.
이 폴더는 사용할 수 없습니다.
이 폴더에는 쓸 수 없습니다.
여기에는 공간이 부족합니다.
이미 있는 것도 함께 옮겨집니다.
나중에
준비 완료!
줄을 클릭하면 바꿀 수 있습니다. 모두 설정에서도 찾을 수 있습니다.
이후 창이 도와드릴 일:
휴대폰
AI
이미지
닫기
거의 끝났습니다
이미지를 새 폴더로 옮기기
상점 이미지를 측정하고 불러오기
QR 코드로 휴대폰 연결
외부 연결 설정
AI 연결
열기
설정 도우미 열기
""",
"ar": """
الخطوة {n} من {all}
موصى به
كيف تريد أن تبدو نافذتك؟
كل نقرة تظهر فورًا على الشاشة هناك.
هل تريد التحكم من هاتفك؟
لا، هنا فقط
لا شيء لإعداده
لا نظرة سريعة من الأريكة
في المنزل عبر Wi-Fi
امسح رمز QR وانتهى الأمر
غير متاح خارج المنزل
خارج المنزل أيضًا
يعمل من أي مكان دون VPN
يحتاج إلى حساب Cloudflare مجاني خاص بك
هل يمكن للذكاء الاصطناعي المساعدة؟
لا، شكرًا
لا شيء يغادر هذا الحاسوب
تنقر بنفسك
المشاهدة فقط
يجيب عن أسئلة حول ألعابك
يرى قائمة ألعابك
المشاهدة والتشغيل
يبدأ الألعاب عندما تطلب
تتنازل عن بعض التحكم
ما الصور التي تبقى على هذا الحاسوب؟
لا شيء
لا تشغل مساحة
تُحمَّل من جديد كل مرة
ألعابي فقط
كل شيء حاضر فورًا، حتى دون اتصال
تشغل مساحة قليلة
متجر Steam بأكمله
البحث في المتجر يعرض صوره فورًا أيضًا
يستغرق التحميل نحو {a} إلى {b} ساعات
ماذا يحدث عند إغلاق النافذة؟
الخروج فعلًا
لا شيء يستمر في الخلفية
تتوقف ألعابك عن جمع الوقت
المتابعة بجانب الساعة
تستمر ألعابك دون نافذة
من السهل نسيان أنه يعمل
كذلك، والبدء مع الحاسوب
لن تحتاج إلى التفكير فيه مجددًا
برنامج إضافي عند كل تشغيل
نحو {size}
إلى أين؟
المجلد القياسي
اختيار …
{size} متاحة
برنامج سحابي يرفع هذا المجلد باستمرار. من الأفضل اختيار غيره.
لا يمكن استخدام هذا المجلد.
لا يمكن الكتابة في هذا المجلد.
لا توجد مساحة كافية هنا.
ما هو موجود ينتقل أيضًا.
لاحقًا
كل شيء جاهز!
انقر على سطر لتغييره. ستجد كل شيء في الإعدادات أيضًا.
بعد ذلك تساعدك النافذة في:
الهاتف
الذكاء الاصطناعي
الصور
الإغلاق
أوشكنا على الانتهاء
نقل الصور إلى المجلد الجديد
قياس صور المتجر وتحميلها
ربط الهاتف برمز QR
إعداد الوصول من الخارج
ربط الذكاء الاصطناعي
فتح
فتح مساعد الإعداد
""",
"hi": """
चरण {n} / {all}
अनुशंसित
आपकी विंडो कैसी दिखे?
हर क्लिक तुरंत वहाँ मॉनिटर पर दिखता है।
क्या आप इसे फ़ोन से चलाना चाहते हैं?
नहीं, केवल यहाँ
कुछ सेट नहीं करना
सोफ़े से झटपट नज़र नहीं
घर पर, Wi-Fi से
QR कोड स्कैन करें, बस
बाहर होने पर नहीं पहुँचता
बाहर रहते हुए भी
कहीं से भी चलता है, VPN के बिना
आपका अपना मुफ़्त Cloudflare खाता चाहिए
क्या AI मदद कर सकता है?
नहीं, धन्यवाद
कुछ भी इस कंप्यूटर से बाहर नहीं जाता
क्लिक आपको ख़ुद करना होगा
केवल देखे
आपके गेम के सवालों के जवाब देता है
वह आपकी गेम सूची देखता है
देखे और चलाए
आपके कहने पर गेम शुरू करता है
आप थोड़ा नियंत्रण सौंपते हैं
कौन-सी तस्वीरें इस कंप्यूटर पर रहें?
कोई नहीं
जगह नहीं लेता
हर बार फिर से लोड होती हैं
केवल मेरे गेम
सब तुरंत, ऑफ़लाइन भी
थोड़ी जगह लेता है
पूरा Steam स्टोर
स्टोर खोज में भी तस्वीरें तुरंत
लगभग {a} से {b} घंटे लोड होता है
विंडो बंद करने पर क्या हो?
सचमुच बंद हो
पृष्ठभूमि में कुछ नहीं चलता
आपके गेम समय जोड़ना बंद कर देते हैं
घड़ी के पास चलता रहे
गेम बिना विंडो के चलते रहते हैं
भूलना आसान है कि यह चल रहा है
वैसे ही, और कंप्यूटर के साथ शुरू हो
फिर कभी सोचना नहीं पड़ेगा
हर शुरुआत में एक और प्रोग्राम
लगभग {size}
कहाँ?
मानक फ़ोल्डर
चुनें …
{size} खाली
एक क्लाउड प्रोग्राम इस फ़ोल्डर को लगातार अपलोड करता है। दूसरा बेहतर है।
यह फ़ोल्डर इस्तेमाल नहीं हो सकता।
इस फ़ोल्डर में लिखा नहीं जा सकता।
यहाँ पर्याप्त जगह नहीं है।
जो पहले से है, वह साथ चला जाएगा।
बाद में
सब तैयार!
बदलने के लिए किसी पंक्ति पर क्लिक करें। सब कुछ सेटिंग्स में भी मिलेगा।
इसके बाद विंडो इनमें मदद करेगी:
फ़ोन
AI
तस्वीरें
बंद करना
लगभग पूरा
तस्वीरें नए फ़ोल्डर में ले जाएँ
स्टोर की तस्वीरें मापें और लोड करें
QR कोड से फ़ोन जोड़ें
बाहर से पहुँच सेट करें
AI जोड़ें
खोलें
सेटअप सहायक खोलें
""",
}

TEXTS = {lang: dict(zip(KEYS, block.strip().splitlines(), strict=True)) for lang, block in _BLOCKS.items()}
