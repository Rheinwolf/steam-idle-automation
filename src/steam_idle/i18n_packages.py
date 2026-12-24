"""Texts of the package catalog among the cache options (v4.6.2), all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`.
``packaging/packages_l10n.py`` writes them into the Flutter app.
"""
from __future__ import annotations

KEYS = tuple("""
pk_title pk_hint pkgs_on pk_start pk_go_on pk_update pk_full pk_pause pk_delete pk_full_ask pk_delete_ask
pkgs_scope pkgs_scope_hidden pkgs_scope_all pkgs_scope_store pkgs_stream pkgs_minutes pkgs_full_days pkgs_recent
pkgs_pause_ms pkgs_single pk_st_off pk_st_idle pk_st_waiting pk_st_paused pk_st_live pk_running pk_ph_listed pk_ph_bundles
pk_ph_shop pk_ph_hidden pk_counts pk_exist pk_dates pk_never pk_stream pk_off bd_kept
cache_name_steam_packages cache_desc_steam_packages
""".split())

_LINES = {
    "en": """
Package catalog – every Steam package
Asks Steam for every package number there is and keeps the answers in the cache database. The first run takes hours; it can be paused at any time and goes on where it stopped. After that Steam's list of changes keeps the catalog fresh. The pack search uses it too.
Cache the whole package catalog
Start loading
Continue loading
Update now
Go through everything again
Pause
Delete
Go through every package number again? That takes hours. What is already there stays.
Delete the whole package catalog? The next loading starts from the first number.
How much:
everything Steam says about any package (recommended)
everything the Store shows
only bundles and the Store's own list (quick)
Refresh changed packages from Steam's list of changes
Look at the list of changes every (minutes):
Go through everything again after (days):
Newest package numbers in the short run:
Pause between questions (ms):
Show packages with a single game in the pack search, too
Switched off.
Ready. Changes are added by themselves.
Steam does not answer properly ({error}). Next try at {when}.
Paused. The place is remembered.
Adding changed packages … {n} left
{phase}: question {done} of {total} ({percent} %), about {left} left
The Store's list
Bundles
Packages in the Store
Packages outside the Store
{bundles} bundles · {subs} packages in the Store · {hidden} known outside the Store
{n} package numbers exist in total; about many of them Steam only says that they exist
Updated: {when} · went through everything: {full}
not yet
List of changes: last news {when}, {n} packages renewed since the start
The package catalog is switched off. You can switch it on in the cache settings.
from the package catalog
Package catalog
every package of Steam: name, price, contents, also those outside the Store. Refresh asks for prices and changes and deletes nothing.
""",
    "de": """
Paket-Katalog – jedes Steam-Paket
Fragt Steam nach jeder Paketnummer, die es gibt, und legt die Antworten in die Cache-Datenbank. Der erste Durchlauf dauert Stunden; du kannst ihn jederzeit anhalten, er macht dort weiter. Danach hält Steams Änderungsliste (Datenstrom) den Katalog frisch. Auch die Paketsuche nutzt ihn.
Gesamten Paket-Katalog cachen
Laden starten
Weiter laden
Jetzt aktualisieren
Alles neu durchgehen
Anhalten
Löschen
Alle Paketnummern noch einmal durchgehen? Das dauert Stunden. Was schon da ist, bleibt.
Den ganzen Paket-Katalog löschen? Das nächste Laden beginnt wieder bei der ersten Nummer.
Umfang:
alles, was Steam über irgendein Paket verrät (empfohlen)
alles, was der Store zeigt
nur Bundles und die Liste des Stores (schnell)
Geänderte Pakete aus Steams Datenstrom auffrischen
In den Datenstrom schauen alle (Minuten):
Alles neu durchgehen nach (Tagen):
Neueste Paketnummern im kurzen Durchlauf:
Pause zwischen zwei Fragen (ms):
Auch Pakete mit nur einem Spiel in der Paketsuche zeigen
Ausgeschaltet.
Bereit. Änderungen kommen von selbst dazu.
Steam antwortet gerade nicht richtig ({error}). Nächster Versuch um {when}.
Angehalten. Die Stelle ist gemerkt.
Trage geänderte Pakete nach … noch {n}
{phase}: Frage {done} von {total} ({percent} %), noch etwa {left}
Liste des Stores
Bundles
Pakete im Store
Pakete außerhalb des Stores
{bundles} Bundles · {subs} Pakete im Store · {hidden} bekannte außerhalb des Stores
Insgesamt gibt es {n} Paketnummern; über viele verrät Steam nur, dass es sie gibt
Aktualisiert: {when} · alles durchgegangen: {full}
noch nie
Datenstrom: zuletzt Neues {when}, {n} Pakete seit dem Start aufgefrischt
Der Paket-Katalog ist ausgeschaltet. Einschalten kannst du ihn in den Cache-Einstellungen.
aus dem Paket-Katalog
Paket-Katalog
jedes Paket von Steam: Name, Preis, Inhalt, auch außerhalb des Stores. Aktualisieren fragt Preise und Änderungen ab und löscht nichts.
""",
    "fr": """
Catalogue des packages – tous les packages Steam
Demande à Steam chaque numéro de package existant et garde les réponses dans la base du cache. Le premier passage dure des heures ; tu peux le suspendre à tout moment, il reprend là où il s'est arrêté. Ensuite, la liste des changements de Steam tient le catalogue à jour. La recherche de packs l'utilise aussi.
Mettre en cache tout le catalogue des packages
Lancer le chargement
Reprendre le chargement
Actualiser maintenant
Tout parcourir à nouveau
Suspendre
Supprimer
Parcourir à nouveau tous les numéros de package ? Cela dure des heures. Ce qui est déjà là reste.
Supprimer tout le catalogue des packages ? Le prochain chargement repartira du premier numéro.
Étendue :
tout ce que Steam dit de n'importe quel package (recommandé)
tout ce que le magasin affiche
seulement les bundles et la liste du magasin (rapide)
Actualiser les packages modifiés depuis la liste des changements de Steam
Consulter la liste des changements toutes les (minutes) :
Tout parcourir à nouveau après (jours) :
Numéros les plus récents dans le passage court :
Pause entre deux questions (ms) :
Afficher aussi les packages d'un seul jeu dans la recherche de packs
Désactivé.
Prêt. Les changements s'ajoutent tout seuls.
Steam ne répond pas correctement ({error}). Prochain essai à {when}.
Suspendu. L'endroit est mémorisé.
Ajout des packages modifiés … encore {n}
{phase} : question {done} sur {total} ({percent} %), encore {left} environ
Liste du magasin
Bundles
Packages du magasin
Packages hors du magasin
{bundles} bundles · {subs} packages dans le magasin · {hidden} connus hors du magasin
{n} numéros de package existent au total ; pour beaucoup, Steam dit seulement qu'ils existent
Actualisé : {when} · tout parcouru : {full}
pas encore
Liste des changements : dernières nouvelles {when}, {n} packages renouvelés depuis le démarrage
Le catalogue des packages est désactivé. Tu peux l'activer dans les réglages du cache.
du catalogue des packages
Catalogue des packages
tous les packages de Steam : nom, prix, contenu, même hors du magasin. Actualiser demande les prix et les changements et ne supprime rien.
""",
    "es": """
Catálogo de paquetes: todos los paquetes de Steam
Pregunta a Steam por cada número de paquete que existe y guarda las respuestas en la base de datos de la caché. La primera pasada tarda horas; puedes pausarla cuando quieras y sigue donde se quedó. Después, la lista de cambios de Steam mantiene el catálogo al día. La búsqueda de paquetes también lo usa.
Guardar en caché todo el catálogo de paquetes
Empezar a cargar
Seguir cargando
Actualizar ahora
Recorrerlo todo de nuevo
Pausar
Eliminar
¿Recorrer de nuevo todos los números de paquete? Tarda horas. Lo que ya está se queda.
¿Eliminar todo el catálogo de paquetes? La próxima carga empezará por el primer número.
Cantidad:
todo lo que Steam dice de cualquier paquete (recomendado)
todo lo que muestra la tienda
solo los bundles y la lista de la tienda (rápido)
Actualizar los paquetes modificados con la lista de cambios de Steam
Mirar la lista de cambios cada (minutos):
Recorrerlo todo de nuevo después de (días):
Números más recientes en la pasada corta:
Pausa entre dos preguntas (ms):
Mostrar también los paquetes de un solo juego en la búsqueda de paquetes
Desactivado.
Listo. Los cambios se añaden solos.
Steam no responde bien ({error}). Próximo intento a las {when}.
En pausa. Se recuerda el punto.
Añadiendo paquetes modificados … quedan {n}
{phase}: pregunta {done} de {total} ({percent} %), quedan unos {left}
Lista de la tienda
Bundles
Paquetes de la tienda
Paquetes fuera de la tienda
{bundles} bundles · {subs} paquetes en la tienda · {hidden} conocidos fuera de la tienda
Existen {n} números de paquete en total; de muchos Steam solo dice que existen
Actualizado: {when} · recorrido completo: {full}
todavía no
Lista de cambios: últimas novedades {when}, {n} paquetes renovados desde el inicio
El catálogo de paquetes está desactivado. Puedes activarlo en los ajustes de la caché.
del catálogo de paquetes
Catálogo de paquetes
todos los paquetes de Steam: nombre, precio y contenido, también fuera de la tienda. Actualizar pregunta precios y cambios y no elimina nada.
""",
    "it": """
Catalogo dei pacchetti – tutti i pacchetti di Steam
Chiede a Steam ogni numero di pacchetto esistente e conserva le risposte nel database della cache. Il primo giro dura ore; puoi sospenderlo in ogni momento e riprende da dove si era fermato. Poi l'elenco delle modifiche di Steam tiene aggiornato il catalogo. Lo usa anche la ricerca dei pacchetti.
Metti in cache l'intero catalogo dei pacchetti
Avvia il caricamento
Riprendi il caricamento
Aggiorna ora
Ripercorri tutto
Sospendi
Elimina
Ripercorrere tutti i numeri di pacchetto? Ci vogliono ore. Ciò che c'è già resta.
Eliminare l'intero catalogo dei pacchetti? Il prossimo caricamento ripartirà dal primo numero.
Quanto:
tutto ciò che Steam dice di qualsiasi pacchetto (consigliato)
tutto ciò che il negozio mostra
solo i bundle e l'elenco del negozio (veloce)
Aggiorna i pacchetti modificati dall'elenco delle modifiche di Steam
Guarda l'elenco delle modifiche ogni (minuti):
Ripercorri tutto dopo (giorni):
Numeri più recenti nel giro breve:
Pausa tra due domande (ms):
Mostra anche i pacchetti con un solo gioco nella ricerca dei pacchetti
Disattivato.
Pronto. Le modifiche si aggiungono da sole.
Steam non risponde correttamente ({error}). Prossimo tentativo alle {when}.
In pausa. Il punto è memorizzato.
Aggiungo i pacchetti modificati … ancora {n}
{phase}: domanda {done} di {total} ({percent} %), ancora circa {left}
Elenco del negozio
Bundle
Pacchetti nel negozio
Pacchetti fuori dal negozio
{bundles} bundle · {subs} pacchetti nel negozio · {hidden} noti fuori dal negozio
Esistono in totale {n} numeri di pacchetto; di molti Steam dice solo che esistono
Aggiornato: {when} · percorso tutto: {full}
non ancora
Elenco delle modifiche: ultime novità {when}, {n} pacchetti rinnovati dall'avvio
Il catalogo dei pacchetti è disattivato. Puoi attivarlo nelle impostazioni della cache.
dal catalogo dei pacchetti
Catalogo dei pacchetti
tutti i pacchetti di Steam: nome, prezzo, contenuto, anche fuori dal negozio. Aggiorna chiede prezzi e modifiche e non elimina nulla.
""",
    "pt-BR": """
Catálogo de pacotes – todos os pacotes da Steam
Pergunta à Steam por cada número de pacote que existe e guarda as respostas no banco de dados do cache. A primeira passada leva horas; você pode pausar quando quiser e ela continua de onde parou. Depois, a lista de mudanças da Steam mantém o catálogo atualizado. A busca de pacotes também o usa.
Guardar o catálogo inteiro de pacotes no cache
Começar a carregar
Continuar carregando
Atualizar agora
Percorrer tudo de novo
Pausar
Excluir
Percorrer todos os números de pacote de novo? Isso leva horas. O que já existe fica.
Excluir o catálogo inteiro de pacotes? O próximo carregamento começa do primeiro número.
Quanto:
tudo o que a Steam diz sobre qualquer pacote (recomendado)
tudo o que a loja mostra
só os bundles e a lista da loja (rápido)
Atualizar pacotes alterados pela lista de mudanças da Steam
Olhar a lista de mudanças a cada (minutos):
Percorrer tudo de novo após (dias):
Números mais novos na passada curta:
Pausa entre duas perguntas (ms):
Mostrar também pacotes com um só jogo na busca de pacotes
Desligado.
Pronto. As mudanças entram sozinhas.
A Steam não responde direito ({error}). Próxima tentativa às {when}.
Pausado. O ponto fica guardado.
Adicionando pacotes alterados … faltam {n}
{phase}: pergunta {done} de {total} ({percent} %), faltam cerca de {left}
Lista da loja
Bundles
Pacotes na loja
Pacotes fora da loja
{bundles} bundles · {subs} pacotes na loja · {hidden} conhecidos fora da loja
Existem {n} números de pacote no total; sobre muitos a Steam só diz que existem
Atualizado: {when} · tudo percorrido: {full}
ainda não
Lista de mudanças: últimas novidades {when}, {n} pacotes renovados desde o início
O catálogo de pacotes está desligado. Você pode ligá-lo nas configurações do cache.
do catálogo de pacotes
Catálogo de pacotes
todos os pacotes da Steam: nome, preço, conteúdo, também fora da loja. Atualizar pergunta preços e mudanças e não exclui nada.
""",
    "nl": """
Pakkettencatalogus – elk Steam-pakket
Vraagt Steam naar elk pakketnummer dat bestaat en bewaart de antwoorden in de cachedatabase. De eerste ronde duurt uren; je kunt hem altijd pauzeren en hij gaat verder waar hij was. Daarna houdt Steams lijst met wijzigingen de catalogus vers. Het zoeken naar pakketten gebruikt hem ook.
De hele pakkettencatalogus cachen
Laden starten
Verder laden
Nu bijwerken
Alles opnieuw doorlopen
Pauzeren
Verwijderen
Alle pakketnummers opnieuw doorlopen? Dat duurt uren. Wat er al is, blijft.
De hele pakkettencatalogus verwijderen? Het volgende laden begint weer bij het eerste nummer.
Omvang:
alles wat Steam over welk pakket dan ook vertelt (aanbevolen)
alles wat de winkel toont
alleen bundels en de lijst van de winkel (snel)
Gewijzigde pakketten verversen uit Steams lijst met wijzigingen
Naar de lijst met wijzigingen kijken om de (minuten):
Alles opnieuw doorlopen na (dagen):
Nieuwste pakketnummers in de korte ronde:
Pauze tussen twee vragen (ms):
Ook pakketten met maar één game tonen bij het zoeken naar pakketten
Uitgeschakeld.
Klaar. Wijzigingen komen er vanzelf bij.
Steam antwoordt niet goed ({error}). Volgende poging om {when}.
Gepauzeerd. De plek is onthouden.
Gewijzigde pakketten bijwerken … nog {n}
{phase}: vraag {done} van {total} ({percent} %), nog ongeveer {left}
Lijst van de winkel
Bundels
Pakketten in de winkel
Pakketten buiten de winkel
{bundles} bundels · {subs} pakketten in de winkel · {hidden} bekend buiten de winkel
In totaal bestaan er {n} pakketnummers; over veel ervan zegt Steam alleen dat ze bestaan
Bijgewerkt: {when} · alles doorlopen: {full}
nog niet
Lijst met wijzigingen: laatste nieuws {when}, {n} pakketten ververst sinds de start
De pakkettencatalogus is uitgeschakeld. Je kunt hem inschakelen in de cache-instellingen.
uit de pakkettencatalogus
Pakkettencatalogus
elk pakket van Steam: naam, prijs, inhoud, ook buiten de winkel. Verversen vraagt prijzen en wijzigingen op en verwijdert niets.
""",
    "pl": """
Katalog pakietów – każdy pakiet Steam
Pyta Steam o każdy istniejący numer pakietu i zapisuje odpowiedzi w bazie pamięci podręcznej. Pierwszy przebieg trwa godziny; można go w każdej chwili wstrzymać, a potem rusza od tego samego miejsca. Później lista zmian Steam utrzymuje katalog w świeżości. Korzysta z niego też wyszukiwarka pakietów.
Zapisuj cały katalog pakietów w pamięci podręcznej
Rozpocznij pobieranie
Wznów pobieranie
Aktualizuj teraz
Przejdź wszystko od nowa
Wstrzymaj
Usuń
Przejść jeszcze raz przez wszystkie numery pakietów? To trwa godziny. To, co już jest, zostaje.
Usunąć cały katalog pakietów? Następne pobieranie zacznie się od pierwszego numeru.
Zakres:
wszystko, co Steam mówi o dowolnym pakiecie (zalecane)
wszystko, co pokazuje sklep
tylko bundle i lista sklepu (szybko)
Odświeżaj zmienione pakiety z listy zmian Steam
Zaglądaj na listę zmian co (minut):
Przejdź wszystko od nowa po (dniach):
Najnowsze numery pakietów w krótkim przebiegu:
Przerwa między pytaniami (ms):
Pokazuj w wyszukiwarce pakietów także pakiety z jedną grą
Wyłączone.
Gotowe. Zmiany dochodzą same.
Steam nie odpowiada poprawnie ({error}). Następna próba o {when}.
Wstrzymano. Miejsce jest zapamiętane.
Dopisywanie zmienionych pakietów … zostało {n}
{phase}: pytanie {done} z {total} ({percent} %), zostało około {left}
Lista sklepu
Bundle
Pakiety w sklepie
Pakiety poza sklepem
{bundles} bundli · {subs} pakietów w sklepie · {hidden} znanych poza sklepem
Łącznie istnieje {n} numerów pakietów; o wielu Steam mówi tylko, że istnieją
Zaktualizowano: {when} · przejrzano wszystko: {full}
jeszcze nie
Lista zmian: ostatnie nowości {when}, {n} pakietów odświeżonych od uruchomienia
Katalog pakietów jest wyłączony. Możesz go włączyć w ustawieniach pamięci podręcznej.
z katalogu pakietów
Katalog pakietów
każdy pakiet Steam: nazwa, cena, zawartość, także poza sklepem. Odświeżanie pyta o ceny i zmiany i niczego nie usuwa.
""",
    "ru": """
Каталог пакетов – каждый пакет Steam
Спрашивает у Steam каждый существующий номер пакета и хранит ответы в базе кэша. Первый проход занимает часы; его можно в любой момент приостановить, и он продолжит с того же места. Затем каталог обновляется по списку изменений Steam. Поиск наборов тоже им пользуется.
Кэшировать весь каталог пакетов
Начать загрузку
Продолжить загрузку
Обновить сейчас
Пройти всё заново
Приостановить
Удалить
Пройти все номера пакетов ещё раз? Это займёт часы. То, что уже есть, останется.
Удалить весь каталог пакетов? Следующая загрузка начнётся с первого номера.
Объём:
всё, что Steam сообщает о любом пакете (рекомендуется)
всё, что показывает магазин
только наборы и список магазина (быстро)
Обновлять изменённые пакеты по списку изменений Steam
Смотреть список изменений каждые (минут):
Проходить всё заново через (дней):
Самые новые номера в коротком проходе:
Пауза между вопросами (мс):
Показывать в поиске наборов и пакеты с одной игрой
Выключено.
Готово. Изменения добавляются сами.
Steam отвечает неправильно ({error}). Следующая попытка в {when}.
Приостановлено. Место запомнено.
Добавляю изменённые пакеты … осталось {n}
{phase}: вопрос {done} из {total} ({percent} %), осталось примерно {left}
Список магазина
Наборы
Пакеты в магазине
Пакеты вне магазина
Наборов: {bundles} · пакетов в магазине: {subs} · известно вне магазина: {hidden}
Всего существует номеров пакетов: {n}; о многих Steam сообщает только то, что они есть
Обновлено: {when} · пройдено всё: {full}
ещё нет
Список изменений: последние новости {when}, обновлено пакетов с запуска: {n}
Каталог пакетов выключен. Включить его можно в настройках кэша.
из каталога пакетов
Каталог пакетов
каждый пакет Steam: название, цена, содержимое, в том числе вне магазина. Обновление спрашивает цены и изменения и ничего не удаляет.
""",
    "uk": """
Каталог пакетів – кожен пакет Steam
Запитує у Steam кожен наявний номер пакета й зберігає відповіді в базі кешу. Перший прохід триває години; його можна будь-коли призупинити, і він продовжить з того самого місця. Потім каталог оновлюється за списком змін Steam. Пошук наборів теж ним користується.
Кешувати весь каталог пакетів
Почати завантаження
Продовжити завантаження
Оновити зараз
Пройти все заново
Призупинити
Видалити
Пройти всі номери пакетів ще раз? Це триватиме години. Те, що вже є, залишиться.
Видалити весь каталог пакетів? Наступне завантаження почнеться з першого номера.
Обсяг:
усе, що Steam повідомляє про будь-який пакет (рекомендовано)
усе, що показує крамниця
лише набори та список крамниці (швидко)
Оновлювати змінені пакети за списком змін Steam
Дивитися список змін кожні (хвилин):
Проходити все заново через (днів):
Найновіші номери в короткому проході:
Пауза між запитами (мс):
Показувати в пошуку наборів і пакети з однією грою
Вимкнено.
Готово. Зміни додаються самі.
Steam відповідає неправильно ({error}). Наступна спроба о {when}.
Призупинено. Місце запам'ятано.
Додаю змінені пакети … залишилося {n}
{phase}: запит {done} з {total} ({percent} %), залишилося приблизно {left}
Список крамниці
Набори
Пакети в крамниці
Пакети поза крамницею
Наборів: {bundles} · пакетів у крамниці: {subs} · відомо поза крамницею: {hidden}
Усього існує номерів пакетів: {n}; про багато з них Steam повідомляє лише те, що вони є
Оновлено: {when} · пройдено все: {full}
ще ні
Список змін: останні новини {when}, оновлено пакетів від запуску: {n}
Каталог пакетів вимкнено. Увімкнути його можна в налаштуваннях кешу.
з каталогу пакетів
Каталог пакетів
кожен пакет Steam: назва, ціна, вміст, також поза крамницею. Оновлення запитує ціни та зміни й нічого не видаляє.
""",
    "tr": """
Paket kataloğu – Steam'deki her paket
Steam'e var olan her paket numarasını sorar ve yanıtları önbellek veritabanında saklar. İlk tur saatler sürer; istediğin zaman duraklatabilirsin, kaldığı yerden devam eder. Sonrasında Steam'in değişiklik listesi kataloğu güncel tutar. Paket araması da bunu kullanır.
Tüm paket kataloğunu önbelleğe al
Yüklemeyi başlat
Yüklemeye devam et
Şimdi güncelle
Hepsini baştan geç
Duraklat
Sil
Tüm paket numaraları yeniden geçilsin mi? Bu saatler sürer. Var olanlar kalır.
Tüm paket kataloğu silinsin mi? Bir sonraki yükleme ilk numaradan başlar.
Kapsam:
Steam'in herhangi bir paket hakkında söylediği her şey (önerilen)
mağazanın gösterdiği her şey
yalnızca paket grupları ve mağazanın listesi (hızlı)
Değişen paketleri Steam'in değişiklik listesinden yenile
Değişiklik listesine bakma aralığı (dakika):
Hepsini baştan geçme aralığı (gün):
Kısa turdaki en yeni paket numaraları:
İki soru arasındaki ara (ms):
Paket aramasında tek oyunlu paketleri de göster
Kapalı.
Hazır. Değişiklikler kendiliğinden eklenir.
Steam düzgün yanıt vermiyor ({error}). Sonraki deneme: {when}.
Duraklatıldı. Kalınan yer hatırlanıyor.
Değişen paketler ekleniyor … kalan {n}
{phase}: soru {done} / {total} (%{percent}), yaklaşık {left} kaldı
Mağazanın listesi
Paket grupları
Mağazadaki paketler
Mağaza dışındaki paketler
{bundles} paket grubu · mağazada {subs} paket · mağaza dışında bilinen {hidden}
Toplam {n} paket numarası var; Steam birçoğu için yalnızca var olduğunu söylüyor
Güncellendi: {when} · hepsi geçildi: {full}
henüz değil
Değişiklik listesi: son haber {when}, başlangıçtan beri {n} paket yenilendi
Paket kataloğu kapalı. Önbellek ayarlarından açabilirsin.
paket kataloğundan
Paket kataloğu
Steam'in her paketi: ad, fiyat, içerik, mağaza dışındakiler de. Yenileme fiyatları ve değişiklikleri sorar, hiçbir şeyi silmez.
""",
    "ja": """
パッケージカタログ – Steam のすべてのパッケージ
存在するすべてのパッケージ番号を Steam に問い合わせ、答えをキャッシュのデータベースに保存します。最初の一巡は数時間かかりますが、いつでも一時停止でき、続きから再開します。その後は Steam の変更リストで最新に保たれます。パック検索もこれを使います。
パッケージカタログ全体をキャッシュする
読み込みを開始
読み込みを再開
今すぐ更新
すべてをもう一度調べる
一時停止
削除
すべてのパッケージ番号をもう一度調べますか？数時間かかります。すでにあるものは残ります。
パッケージカタログ全体を削除しますか？次の読み込みは最初の番号から始まります。
範囲：
Steam がどのパッケージについても公開しているすべて（推奨）
ストアに表示されるすべて
バンドルとストアのリストだけ（速い）
変更されたパッケージを Steam の変更リストから更新する
変更リストを見る間隔（分）：
すべてをもう一度調べるまで（日）：
短い一巡で調べる最新のパッケージ番号の数：
問い合わせの間隔（ms）：
ゲームが 1 本だけのパッケージもパック検索に表示する
オフです。
準備完了。変更は自動で追加されます。
Steam が正しく応答しません（{error}）。次の試行：{when}。
一時停止中。場所は覚えています。
変更されたパッケージを追加中 … 残り {n}
{phase}：質問 {done} / {total}（{percent} %）、残り約 {left}
ストアのリスト
バンドル
ストアのパッケージ
ストア外のパッケージ
バンドル {bundles} · ストアのパッケージ {subs} · ストア外で判明 {hidden}
パッケージ番号は全部で {n} 件あります。多くについて Steam は存在することしか教えません
更新：{when} · すべて調べた日：{full}
まだ
変更リスト：最新 {when}、起動後に {n} 件のパッケージを更新
パッケージカタログはオフです。キャッシュ設定でオンにできます。
パッケージカタログより
パッケージカタログ
Steam のすべてのパッケージ：名前、価格、内容（ストア外も含む）。更新は価格と変更を問い合わせるだけで、何も削除しません。
""",
    "zh-CN": """
礼包目录 – Steam 的每一个礼包
向 Steam 询问每一个存在的礼包编号，并把答案保存在缓存数据库中。第一轮需要数小时；可随时暂停，之后从停下的地方继续。此后由 Steam 的变更列表保持目录最新。礼包搜索也会使用它。
缓存整个礼包目录
开始加载
继续加载
立即更新
全部重新查一遍
暂停
删除
要重新查一遍所有礼包编号吗？这需要数小时。已有的内容会保留。
要删除整个礼包目录吗？下次加载会从第一个编号开始。
范围：
Steam 对任何礼包公开的全部信息（推荐）
商店显示的全部内容
仅捆绑包和商店自己的列表（快速）
根据 Steam 的变更列表刷新有变化的礼包
查看变更列表的间隔（分钟）：
全部重新查一遍的间隔（天）：
短轮次中最新的礼包编号数量：
两次询问的间隔（毫秒）：
在礼包搜索中也显示只含一款游戏的礼包
已关闭。
就绪。变更会自动加入。
Steam 没有正常回应（{error}）。下次尝试：{when}。
已暂停。位置已记住。
正在加入有变化的礼包 … 还剩 {n}
{phase}：第 {done} / {total} 次询问（{percent} %），大约还需 {left}
商店列表
捆绑包
商店中的礼包
商店之外的礼包
{bundles} 个捆绑包 · 商店中 {subs} 个礼包 · 商店之外已知 {hidden} 个
共存在 {n} 个礼包编号；对其中许多，Steam 只说明它们存在
更新于：{when} · 全部查完于：{full}
尚未
变更列表：最近消息 {when}，启动以来刷新了 {n} 个礼包
礼包目录已关闭。可以在缓存设置中打开。
来自礼包目录
礼包目录
Steam 的每一个礼包：名称、价格、内容，也包括商店之外的。刷新只询问价格和变更，不删除任何内容。
""",
    "zh-TW": """
套件目錄 – Steam 的每一個套件
向 Steam 詢問每一個存在的套件編號，並把答案存入快取資料庫。第一輪需要數小時；可隨時暫停，之後從停下的地方繼續。此後由 Steam 的變更清單讓目錄保持最新。套件搜尋也會使用它。
快取整個套件目錄
開始載入
繼續載入
立即更新
全部重新查一遍
暫停
刪除
要重新查一遍所有套件編號嗎？這需要數小時。已有的內容會保留。
要刪除整個套件目錄嗎？下次載入會從第一個編號開始。
範圍：
Steam 對任何套件公開的所有資訊（建議）
商店顯示的所有內容
只有組合包和商店自己的清單（快速）
依 Steam 的變更清單更新有變動的套件
查看變更清單的間隔（分鐘）：
全部重新查一遍的間隔（天）：
短輪次中最新的套件編號數量：
兩次詢問的間隔（毫秒）：
在套件搜尋中也顯示只含一款遊戲的套件
已關閉。
就緒。變更會自動加入。
Steam 沒有正常回應（{error}）。下次嘗試：{when}。
已暫停。位置已記住。
正在加入有變動的套件 … 還剩 {n}
{phase}：第 {done} / {total} 次詢問（{percent} %），大約還需 {left}
商店清單
組合包
商店中的套件
商店之外的套件
{bundles} 個組合包 · 商店中 {subs} 個套件 · 商店之外已知 {hidden} 個
共存在 {n} 個套件編號；對其中許多，Steam 只說明它們存在
更新於：{when} · 全部查完於：{full}
尚未
變更清單：最近消息 {when}，啟動以來更新了 {n} 個套件
套件目錄已關閉。可以在快取設定中開啟。
來自套件目錄
套件目錄
Steam 的每一個套件：名稱、價格、內容，也包括商店之外的。更新只詢問價格和變更，不刪除任何內容。
""",
    "ko": """
패키지 카탈로그 – Steam의 모든 패키지
존재하는 모든 패키지 번호를 Steam에 물어보고 답을 캐시 데이터베이스에 저장합니다. 첫 번째 순회는 몇 시간이 걸리며, 언제든 멈출 수 있고 멈춘 곳부터 이어집니다. 그 뒤에는 Steam의 변경 목록이 카탈로그를 최신으로 유지합니다. 패키지 검색도 이것을 사용합니다.
전체 패키지 카탈로그 캐시하기
받기 시작
계속 받기
지금 업데이트
전부 다시 훑기
일시 중지
삭제
모든 패키지 번호를 다시 훑을까요? 몇 시간이 걸립니다. 이미 있는 것은 남습니다.
전체 패키지 카탈로그를 삭제할까요? 다음 받기는 첫 번호부터 시작합니다.
범위:
Steam이 모든 패키지에 대해 알려 주는 전부(권장)
상점에 보이는 전부
번들과 상점 자체 목록만(빠름)
변경된 패키지를 Steam 변경 목록으로 새로 고침
변경 목록 확인 간격(분):
전부 다시 훑는 간격(일):
짧은 순회에서 확인할 최신 패키지 번호 수:
질문 사이 간격(ms):
패키지 검색에 게임이 하나뿐인 패키지도 표시
꺼져 있습니다.
준비됨. 변경 사항은 저절로 추가됩니다.
Steam이 제대로 응답하지 않습니다({error}). 다음 시도: {when}.
일시 중지됨. 위치를 기억합니다.
변경된 패키지 추가 중 … {n}개 남음
{phase}: 질문 {done} / {total}({percent} %), 약 {left} 남음
상점 목록
번들
상점의 패키지
상점 밖의 패키지
번들 {bundles}개 · 상점 패키지 {subs}개 · 상점 밖에서 알려진 {hidden}개
패키지 번호는 모두 {n}개 있습니다. 그중 다수는 Steam이 존재한다는 사실만 알려 줍니다
업데이트: {when} · 전부 훑음: {full}
아직 없음
변경 목록: 최근 소식 {when}, 시작 이후 패키지 {n}개 새로 고침
패키지 카탈로그가 꺼져 있습니다. 캐시 설정에서 켤 수 있습니다.
패키지 카탈로그에서
패키지 카탈로그
Steam의 모든 패키지: 이름, 가격, 내용, 상점 밖의 것도 포함. 새로 고침은 가격과 변경 사항만 물어보고 아무것도 삭제하지 않습니다.
""",
    "ar": """
كتالوج الحزم – كل حزم Steam
يسأل Steam عن كل رقم حزمة موجود ويحفظ الإجابات في قاعدة بيانات الذاكرة المؤقتة. تستغرق الجولة الأولى ساعات؛ يمكنك إيقافها مؤقتًا في أي وقت وتتابع من حيث توقفت. بعد ذلك تُبقي قائمة تغييرات Steam الكتالوج محدّثًا. ويستخدمه البحث عن الحزم أيضًا.
تخزين كتالوج الحزم كله مؤقتًا
بدء التحميل
متابعة التحميل
التحديث الآن
المرور على كل شيء من جديد
إيقاف مؤقت
حذف
هل تريد المرور على كل أرقام الحزم من جديد؟ يستغرق ذلك ساعات. ما هو موجود يبقى.
هل تريد حذف كتالوج الحزم كله؟ سيبدأ التحميل التالي من الرقم الأول.
النطاق:
كل ما يقوله Steam عن أي حزمة (موصى به)
كل ما يعرضه المتجر
الباقات وقائمة المتجر فقط (سريع)
تحديث الحزم المتغيّرة من قائمة تغييرات Steam
النظر في قائمة التغييرات كل (دقائق):
المرور على كل شيء من جديد بعد (أيام):
أحدث أرقام الحزم في الجولة القصيرة:
فاصل بين سؤالين (مللي ثانية):
إظهار الحزم ذات اللعبة الواحدة أيضًا في البحث عن الحزم
متوقف.
جاهز. تُضاف التغييرات تلقائيًا.
لا يجيب Steam بشكل صحيح ({error}). المحاولة التالية في {when}.
متوقف مؤقتًا. الموضع محفوظ.
إضافة الحزم المتغيّرة … بقي {n}
{phase}: السؤال {done} من {total} ({percent} %)، بقي نحو {left}
قائمة المتجر
الباقات
الحزم في المتجر
الحزم خارج المتجر
{bundles} باقة · {subs} حزمة في المتجر · {hidden} معروفة خارج المتجر
يوجد {n} رقم حزمة إجمالًا؛ وكثير منها لا يقول Steam عنه سوى أنه موجود
آخر تحديث: {when} · المرور على كل شيء: {full}
ليس بعد
قائمة التغييرات: آخر الأخبار {when}، جُدّدت {n} حزمة منذ التشغيل
كتالوج الحزم متوقف. يمكنك تشغيله في إعدادات الذاكرة المؤقتة.
من كتالوج الحزم
كتالوج الحزم
كل حزم Steam: الاسم والسعر والمحتوى، بما فيها ما هو خارج المتجر. التحديث يسأل عن الأسعار والتغييرات ولا يحذف شيئًا.
""",
    "hi": """
पैकेज कैटलॉग – Steam का हर पैकेज
Steam से हर मौजूद पैकेज नंबर पूछता है और जवाब कैश डेटाबेस में रखता है। पहला दौर घंटों लेता है; उसे कभी भी रोका जा सकता है और वह वहीं से आगे चलता है। उसके बाद Steam की बदलाव सूची कैटलॉग को ताज़ा रखती है। पैक खोज भी इसी का इस्तेमाल करती है।
पूरा पैकेज कैटलॉग कैश करें
लाना शुरू करें
लाना जारी रखें
अभी अपडेट करें
सब कुछ फिर से देखें
रोकें
हटाएँ
सभी पैकेज नंबर फिर से देखें? इसमें घंटे लगते हैं। जो पहले से है, वह रहेगा।
पूरा पैकेज कैटलॉग हटाएँ? अगली बार लाना पहले नंबर से शुरू होगा।
दायरा:
किसी भी पैकेज के बारे में Steam जो कुछ बताता है (अनुशंसित)
स्टोर जो कुछ दिखाता है
केवल बंडल और स्टोर की अपनी सूची (तेज़)
बदले हुए पैकेज Steam की बदलाव सूची से ताज़ा करें
बदलाव सूची देखने का अंतराल (मिनट):
सब कुछ फिर से देखने का अंतराल (दिन):
छोटे दौर में सबसे नए पैकेज नंबर:
दो सवालों के बीच विराम (ms):
पैक खोज में एक ही गेम वाले पैकेज भी दिखाएँ
बंद है।
तैयार। बदलाव अपने आप जुड़ते हैं।
Steam ठीक से जवाब नहीं दे रहा ({error})। अगली कोशिश {when} पर।
रुका हुआ। जगह याद है।
बदले हुए पैकेज जोड़े जा रहे हैं … {n} बाकी
{phase}: सवाल {done} / {total} ({percent} %), लगभग {left} बाकी
स्टोर की सूची
बंडल
स्टोर के पैकेज
स्टोर से बाहर के पैकेज
{bundles} बंडल · स्टोर में {subs} पैकेज · स्टोर से बाहर {hidden} ज्ञात
कुल {n} पैकेज नंबर मौजूद हैं; कई के बारे में Steam केवल यह बताता है कि वे मौजूद हैं
अपडेट: {when} · सब कुछ देखा गया: {full}
अभी नहीं
बदलाव सूची: आख़िरी ख़बर {when}, शुरू होने के बाद {n} पैकेज ताज़ा किए
पैकेज कैटलॉग बंद है। इसे कैश सेटिंग में चालू किया जा सकता है।
पैकेज कैटलॉग से
पैकेज कैटलॉग
Steam का हर पैकेज: नाम, कीमत, सामग्री, स्टोर से बाहर वाले भी। ताज़ा करना कीमतें और बदलाव पूछता है और कुछ नहीं हटाता।
""",
}


def _table(lang: str, lines: str) -> dict[str, str]:
    texts = lines.strip("\n").split("\n")
    if len(texts) != len(KEYS):
        raise ValueError(f"{lang}: {len(texts)} texts for {len(KEYS)} keys")
    return dict(zip(KEYS, texts))


TEXTS = {lang: _table(lang, lines) for lang, lines in _LINES.items()}
