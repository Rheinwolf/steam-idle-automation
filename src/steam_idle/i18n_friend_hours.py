"""Texts of the playtime comparison with friends (v3.1.2, on the phones since v3.2.1) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of ``KEYS``.
"""
from __future__ import annotations

KEYS = tuple("""
fc_title fc_hint fc_view_friends fc_view_together fc_view_games fc_load
fc_col_place fc_col_total fc_col_recent fc_col_games fc_col_shared fc_col_ahead fc_col_best fc_col_owners fc_me
fc_state_private fc_state_no_hours fc_line_place fc_line_above fc_line_below fc_line_two
fc_reading fc_done fc_never fc_err_key fc_err_closed fc_why_private fc_why_no_hours fc_compare
fc_by fc_by_total fc_by_recent fc_view fc_open fc_free fc_private fc_played fc_min_hours fc_most fc_hours
cache_name_friend_hours cache_desc_friend_hours
fc_search fc_show_ahead fc_show_behind fc_phone_note
""".split())

_BLOCKS = {
    "en": """
Compare with friends
Your playtime next to that of your Steam friends: all hours, the last two weeks and every game you have in common. The app only sees what Steam shows to everybody; closed profiles are listed as private. What it reads stays on this PC; besides that, only your paired phones can show it.
Friends
One friend
Game by game
Read again
Place
Total hours
Last 2 weeks
Games
In common
Compared with you
Most hours
Owners
You
private
hides the hours
You are in place {place} of {n}.
{name} is {hours} ahead of you.
{name} is {hours} behind you.
Games in common: {n}. You have more hours in {a}, {name} in {b}.
Reading {n} of {total} …
Friends with hours: {n}. Without: {closed}.
Nothing has been read yet. "Read again" starts it.
This needs your Steam Web API key (Settings → Account).
Steam does not hand out your friend list. Is it public, and is the Web API key right?
{name} does not show games and hours to everybody. Only {name} can change that, in the Steam privacy settings.
{name} shows the games but hides the hours.
Compare games
The places count:
all hours
the last two weeks
Show first:
Read what is too old when the page opens
Count free games that were played
Also list friends without visible hours
Only games both have played
Games: only from so many hours (0 = all):
At most this many friends in one go (0 = all):
Hours of friends count as current for so many hours:
Playtime of friends
Your friend list and the hours of your friends in their games, as Steam shows them to everybody.
Search by name
You have more
The friend has more
The PC reads this from Steam, and Steam shows it to everybody. This phone only displays it and stores none of it.
""",
    "de": """
Mit Freunden vergleichen
Deine Spielzeit neben der deiner Steam-Freunde: alle Stunden, die letzten zwei Wochen und jedes gemeinsame Spiel. Die App sieht nur, was Steam allen zeigt; geschlossene Profile stehen als privat in der Liste. Was sie liest, bleibt auf diesem PC; außer ihm können es nur deine gekoppelten Handys anzeigen.
Freunde
Ein Freund
Spiel für Spiel
Neu einlesen
Platz
Gesamtstunden
Letzte 2 Wochen
Spiele
Gemeinsam
Verglichen mit dir
Meiste Stunden
Besitzer
Du
privat
verbirgt die Stunden
Du bist auf Platz {place} von {n}.
{name} liegt {hours} vor dir.
{name} liegt {hours} hinter dir.
Gemeinsame Spiele: {n}. Mehr Stunden hast du in {a}, {name} in {b}.
Lese {n} von {total} …
Freunde mit Stunden: {n}. Ohne: {closed}.
Noch nichts gelesen. „Neu einlesen“ startet es.
Dafür braucht es deinen Steam-Web-API-Schlüssel (Einstellungen → Konto).
Steam gibt deine Freundesliste nicht heraus. Ist sie öffentlich und der Web-API-Schlüssel richtig?
{name} zeigt Spiele und Stunden nicht allen. Ändern kann das nur {name} selbst, in den Privatsphäre-Einstellungen von Steam.
{name} zeigt die Spiele, verbirgt aber die Stunden.
Spiele vergleichen
Die Plätze zählen:
alle Stunden
die letzten zwei Wochen
Zuerst zeigen:
Beim Öffnen der Seite einlesen, was zu alt ist
Gespielte Gratis-Spiele mitzählen
Auch Freunde ohne sichtbare Stunden zeigen
Nur Spiele, die beide gespielt haben
Spiele: erst ab so vielen Stunden (0 = alle):
Höchstens so viele Freunde auf einmal (0 = alle):
Stunden von Freunden gelten so viele Stunden als aktuell:
Spielzeit von Freunden
Deine Freundesliste und die Stunden deiner Freunde in ihren Spielen, so wie Steam sie allen zeigt.
Nach Namen suchen
Du hast mehr
Der andere hat mehr
Der PC liest das bei Steam, und Steam zeigt es allen. Dieses Handy zeigt es nur an und speichert nichts davon.
""",
    "fr": """
Comparer avec les amis
Votre temps de jeu à côté de celui de vos amis Steam : toutes les heures, les deux dernières semaines et chaque jeu en commun. L'application ne voit que ce que Steam montre à tout le monde ; les profils fermés sont indiqués comme privés. Ce qu'elle lit reste sur ce PC ; en dehors de lui, seuls vos téléphones associés peuvent l'afficher.
Amis
Un ami
Jeu par jeu
Relire
Place
Heures totales
2 dernières semaines
Jeux
En commun
Par rapport à vous
Le plus d'heures
Propriétaires
Vous
privé
masque les heures
Vous êtes à la place {place} sur {n}.
{name} a {hours} d'avance sur vous.
{name} a {hours} de retard sur vous.
Jeux en commun : {n}. Vous avez plus d'heures dans {a}, {name} dans {b}.
Lecture de {n} sur {total} …
Amis avec heures : {n}. Sans : {closed}.
Rien n'a encore été lu. « Relire » lance la lecture.
Il faut pour cela votre clé Steam Web API (Paramètres → Compte).
Steam ne donne pas votre liste d'amis. Est-elle publique et la clé Web API est-elle correcte ?
{name} ne montre pas ses jeux et ses heures à tout le monde. Seul {name} peut le changer, dans les paramètres de confidentialité de Steam.
{name} montre ses jeux mais masque les heures.
Comparer les jeux
Les places comptent :
toutes les heures
les deux dernières semaines
Afficher d'abord :
Lire ce qui est trop ancien à l'ouverture de la page
Compter les jeux gratuits joués
Afficher aussi les amis sans heures visibles
Seulement les jeux joués par les deux
Jeux : seulement à partir de ce nombre d'heures (0 = tous) :
Au plus ce nombre d'amis à la fois (0 = tous) :
Les heures des amis restent valables ce nombre d'heures :
Temps de jeu des amis
Votre liste d'amis et les heures de vos amis dans leurs jeux, telles que Steam les montre à tout le monde.
Rechercher un nom
Vous en avez plus
L'ami en a plus
Le PC lit ces données chez Steam, qui les montre à tout le monde. Ce téléphone ne fait que les afficher et n'en enregistre rien.
""",
    "es": """
Comparar con amigos
Tu tiempo de juego junto al de tus amigos de Steam: todas las horas, las dos últimas semanas y cada juego en común. La aplicación solo ve lo que Steam muestra a todos; los perfiles cerrados aparecen como privados. Lo que lee se queda en este PC; aparte de él, solo tus móviles vinculados pueden mostrarlo.
Amigos
Un amigo
Juego por juego
Volver a leer
Puesto
Horas totales
Últimas 2 semanas
Juegos
En común
Comparado contigo
Más horas
Propietarios
Tú
privado
oculta las horas
Estás en el puesto {place} de {n}.
{name} te saca {hours}.
{name} está {hours} por detrás de ti.
Juegos en común: {n}. Tú tienes más horas en {a}, {name} en {b}.
Leyendo {n} de {total} …
Amigos con horas: {n}. Sin horas: {closed}.
Todavía no se ha leído nada. «Volver a leer» lo inicia.
Para esto hace falta tu clave de la Web API de Steam (Ajustes → Cuenta).
Steam no entrega tu lista de amigos. ¿Es pública y es correcta la clave de la Web API?
{name} no muestra sus juegos y horas a todos. Solo {name} puede cambiarlo, en los ajustes de privacidad de Steam.
{name} muestra los juegos, pero oculta las horas.
Comparar juegos
Los puestos cuentan:
todas las horas
las dos últimas semanas
Mostrar primero:
Leer lo que esté anticuado al abrir la página
Contar los juegos gratuitos jugados
Mostrar también amigos sin horas visibles
Solo juegos que ambos han jugado
Juegos: solo a partir de estas horas (0 = todos):
Como máximo estos amigos de una vez (0 = todos):
Las horas de los amigos valen como actuales durante estas horas:
Tiempo de juego de amigos
Tu lista de amigos y las horas de tus amigos en sus juegos, tal como Steam las muestra a todos.
Buscar por nombre
Tú tienes más
El amigo tiene más
El PC lee esto de Steam, y Steam lo muestra a todos. Este móvil solo lo muestra y no guarda nada.
""",
    "it": """
Confronta con gli amici
Il tuo tempo di gioco accanto a quello dei tuoi amici di Steam: tutte le ore, le ultime due settimane e ogni gioco in comune. L'app vede solo ciò che Steam mostra a tutti; i profili chiusi compaiono come privati. Ciò che legge resta su questo PC; oltre al PC, solo i tuoi telefoni associati possono mostrarlo.
Amici
Un amico
Gioco per gioco
Rileggi
Posto
Ore totali
Ultime 2 settimane
Giochi
In comune
Rispetto a te
Più ore
Proprietari
Tu
privato
nasconde le ore
Sei al posto {place} su {n}.
{name} è avanti di {hours}.
{name} è dietro di te di {hours}.
Giochi in comune: {n}. Tu hai più ore in {a}, {name} in {b}.
Lettura di {n} su {total} …
Amici con ore: {n}. Senza: {closed}.
Non è stato ancora letto nulla. «Rileggi» avvia la lettura.
Serve la tua chiave Steam Web API (Impostazioni → Account).
Steam non fornisce la tua lista amici. È pubblica e la chiave Web API è corretta?
{name} non mostra a tutti giochi e ore. Solo {name} può cambiarlo, nelle impostazioni sulla privacy di Steam.
{name} mostra i giochi, ma nasconde le ore.
Confronta i giochi
I posti contano:
tutte le ore
le ultime due settimane
Mostra per primo:
All'apertura della pagina leggi ciò che è troppo vecchio
Conta i giochi gratuiti giocati
Mostra anche gli amici senza ore visibili
Solo giochi giocati da entrambi
Giochi: solo da queste ore in su (0 = tutti):
Al massimo questi amici alla volta (0 = tutti):
Le ore degli amici valgono come attuali per queste ore:
Tempo di gioco degli amici
La tua lista amici e le ore dei tuoi amici nei loro giochi, come Steam le mostra a tutti.
Cerca per nome
Ne hai di più tu
Ne ha di più l'amico
Il PC legge questi dati da Steam, che li mostra a tutti. Questo telefono li mostra soltanto e non ne salva nulla.
""",
    "pt-BR": """
Comparar com amigos
Seu tempo de jogo ao lado do tempo dos seus amigos do Steam: todas as horas, as últimas duas semanas e cada jogo em comum. O app só vê o que o Steam mostra a todos; perfis fechados aparecem como privados. O que ele lê fica neste PC; além dele, só os seus celulares pareados podem mostrar.
Amigos
Um amigo
Jogo a jogo
Ler de novo
Posição
Horas totais
Últimas 2 semanas
Jogos
Em comum
Comparado a você
Mais horas
Donos
Você
privado
oculta as horas
Você está na posição {place} de {n}.
{name} está {hours} à sua frente.
{name} está {hours} atrás de você.
Jogos em comum: {n}. Você tem mais horas em {a}, {name} em {b}.
Lendo {n} de {total} …
Amigos com horas: {n}. Sem horas: {closed}.
Nada foi lido ainda. “Ler de novo” inicia a leitura.
Para isso é preciso sua chave da Web API do Steam (Configurações → Conta).
O Steam não fornece sua lista de amigos. Ela é pública e a chave da Web API está correta?
{name} não mostra jogos e horas a todos. Só {name} pode mudar isso, nas configurações de privacidade do Steam.
{name} mostra os jogos, mas oculta as horas.
Comparar jogos
As posições contam:
todas as horas
as últimas duas semanas
Mostrar primeiro:
Ao abrir a página, ler o que estiver antigo demais
Contar jogos gratuitos jogados
Mostrar também amigos sem horas visíveis
Só jogos que os dois jogaram
Jogos: só a partir destas horas (0 = todos):
No máximo estes amigos por vez (0 = todos):
As horas dos amigos valem como atuais por estas horas:
Tempo de jogo dos amigos
Sua lista de amigos e as horas dos seus amigos nos jogos deles, como o Steam as mostra a todos.
Buscar por nome
Você tem mais
O amigo tem mais
O PC lê isto na Steam, e a Steam mostra a todos. Este celular só exibe e não guarda nada.
""",
    "nl": """
Vergelijken met vrienden
Jouw speeltijd naast die van je Steam-vrienden: alle uren, de laatste twee weken en elk gezamenlijk spel. De app ziet alleen wat Steam aan iedereen toont; gesloten profielen staan als privé in de lijst. Wat ze leest, blijft op deze pc; daarnaast kunnen alleen je gekoppelde telefoons het tonen.
Vrienden
Eén vriend
Spel voor spel
Opnieuw lezen
Plaats
Totale uren
Laatste 2 weken
Spellen
Gezamenlijk
Vergeleken met jou
Meeste uren
Eigenaars
Jij
privé
verbergt de uren
Je staat op plaats {place} van {n}.
{name} ligt {hours} op je voor.
{name} ligt {hours} achter je.
Gezamenlijke spellen: {n}. Jij hebt meer uren in {a}, {name} in {b}.
{n} van {total} lezen …
Vrienden met uren: {n}. Zonder: {closed}.
Er is nog niets gelezen. “Opnieuw lezen” start het.
Hiervoor is je Steam Web API-sleutel nodig (Instellingen → Account).
Steam geeft je vriendenlijst niet vrij. Is die openbaar en klopt de Web API-sleutel?
{name} toont spellen en uren niet aan iedereen. Alleen {name} kan dat wijzigen, in de privacy-instellingen van Steam.
{name} toont de spellen, maar verbergt de uren.
Spellen vergelijken
De plaatsen tellen:
alle uren
de laatste twee weken
Eerst tonen:
Bij het openen van de pagina lezen wat te oud is
Gespeelde gratis spellen meetellen
Ook vrienden zonder zichtbare uren tonen
Alleen spellen die beiden hebben gespeeld
Spellen: pas vanaf zoveel uren (0 = alle):
Hoogstens zoveel vrienden per keer (0 = alle):
Uren van vrienden gelden zoveel uur als actueel:
Speeltijd van vrienden
Je vriendenlijst en de uren van je vrienden in hun spellen, zoals Steam ze aan iedereen toont.
Zoeken op naam
Jij hebt meer
De vriend heeft meer
De pc leest dit bij Steam, en Steam toont het aan iedereen. Deze telefoon laat het alleen zien en bewaart er niets van.
""",
    "pl": """
Porównaj ze znajomymi
Twój czas gry obok czasu znajomych ze Steam: wszystkie godziny, ostatnie dwa tygodnie i każda wspólna gra. Aplikacja widzi tylko to, co Steam pokazuje wszystkim; zamknięte profile są oznaczone jako prywatne. To, co odczyta, zostaje na tym PC; poza nim mogą to pokazać tylko Twoje sparowane telefony.
Znajomi
Jeden znajomy
Gra po grze
Wczytaj ponownie
Miejsce
Łączne godziny
Ostatnie 2 tygodnie
Gry
Wspólne
W porównaniu z tobą
Najwięcej godzin
Właściciele
Ty
prywatny
ukrywa godziny
Jesteś na miejscu {place} z {n}.
{name} wyprzedza cię o {hours}.
{name} jest za tobą o {hours}.
Wspólne gry: {n}. Ty masz więcej godzin w {a}, {name} w {b}.
Odczytuję {n} z {total} …
Znajomi z godzinami: {n}. Bez: {closed}.
Nic jeszcze nie odczytano. „Wczytaj ponownie” zaczyna odczyt.
Do tego potrzebny jest twój klucz Steam Web API (Ustawienia → Konto).
Steam nie udostępnia twojej listy znajomych. Czy jest publiczna, a klucz Web API poprawny?
{name} nie pokazuje gier i godzin wszystkim. Może to zmienić tylko {name}, w ustawieniach prywatności Steam.
{name} pokazuje gry, ale ukrywa godziny.
Porównaj gry
Miejsca liczą:
wszystkie godziny
ostatnie dwa tygodnie
Pokaż najpierw:
Przy otwarciu strony wczytuj to, co jest za stare
Licz darmowe gry, w które grano
Pokazuj też znajomych bez widocznych godzin
Tylko gry, w które grały obie osoby
Gry: dopiero od tylu godzin (0 = wszystkie):
Najwyżej tylu znajomych naraz (0 = wszyscy):
Godziny znajomych są aktualne przez tyle godzin:
Czas gry znajomych
Twoja lista znajomych i godziny znajomych w ich grach, tak jak Steam pokazuje je wszystkim.
Szukaj po nazwie
Masz więcej
Znajomy ma więcej
PC odczytuje to ze Steam, a Steam pokazuje to wszystkim. Ten telefon tylko to wyświetla i niczego nie zapisuje.
""",
    "ru": """
Сравнить с друзьями
Ваше время в играх рядом со временем друзей из Steam: все часы, последние две недели и каждая общая игра. Приложение видит только то, что Steam показывает всем; закрытые профили отмечены как скрытые. Всё прочитанное остаётся на этом ПК; кроме него, это могут показать только ваши сопряжённые телефоны.
Друзья
Один друг
Игра за игрой
Прочитать заново
Место
Всего часов
Последние 2 недели
Игры
Общие
По сравнению с вами
Больше всего часов
Владельцы
Вы
скрыт
скрывает часы
Вы на месте {place} из {n}.
{name} впереди вас на {hours}.
{name} позади вас на {hours}.
Общих игр: {n}. У вас больше часов в {a}, у {name} в {b}.
Читаю {n} из {total} …
Друзей с часами: {n}. Без часов: {closed}.
Пока ничего не прочитано. Кнопка «Прочитать заново» начнёт чтение.
Для этого нужен ваш ключ Steam Web API (Настройки → Аккаунт).
Steam не отдаёт ваш список друзей. Он открыт для всех, а ключ Web API верный?
{name} не показывает игры и часы всем. Изменить это может только {name} в настройках приватности Steam.
{name} показывает игры, но скрывает часы.
Сравнить игры
Места считаются по:
всем часам
последним двум неделям
Показывать сначала:
При открытии страницы читать то, что устарело
Учитывать бесплатные игры, в которые играли
Показывать и друзей без видимых часов
Только игры, в которые играли оба
Игры: только от стольких часов (0 = все):
Не больше стольких друзей за раз (0 = все):
Часы друзей считаются свежими столько часов:
Время друзей в играх
Ваш список друзей и часы друзей в их играх, как их показывает всем Steam.
Поиск по имени
У вас больше
У друга больше
ПК читает это в Steam, а Steam показывает это всем. Телефон только отображает данные и ничего из них не сохраняет.
""",
    "uk": """
Порівняти з друзями
Ваш час у іграх поруч із часом друзів зі Steam: усі години, останні два тижні та кожна спільна гра. Програма бачить лише те, що Steam показує всім; закриті профілі позначено як приховані. Усе прочитане лишається на цьому ПК; крім нього, це можуть показати лише ваші спарені телефони.
Друзі
Один друг
Гра за грою
Прочитати знову
Місце
Усього годин
Останні 2 тижні
Ігри
Спільні
Порівняно з вами
Найбільше годин
Власники
Ви
прихований
приховує години
Ви на місці {place} з {n}.
{name} попереду вас на {hours}.
{name} позаду вас на {hours}.
Спільних ігор: {n}. У вас більше годин у {a}, у {name} в {b}.
Читаю {n} з {total} …
Друзів із годинами: {n}. Без годин: {closed}.
Поки нічого не прочитано. Кнопка «Прочитати знову» почне читання.
Для цього потрібен ваш ключ Steam Web API (Налаштування → Обліковий запис).
Steam не віддає ваш список друзів. Він відкритий для всіх, а ключ Web API правильний?
{name} не показує ігри та години всім. Змінити це може лише {name} у налаштуваннях приватності Steam.
{name} показує ігри, але приховує години.
Порівняти ігри
Місця рахуються за:
усіма годинами
останніми двома тижнями
Показувати спочатку:
Під час відкриття сторінки читати те, що застаріло
Враховувати безкоштовні ігри, у які грали
Показувати й друзів без видимих годин
Лише ігри, у які грали обидва
Ігри: лише від стількох годин (0 = усі):
Не більше стількох друзів за раз (0 = усі):
Години друзів вважаються свіжими стільки годин:
Час друзів у іграх
Ваш список друзів і години друзів у їхніх іграх, як їх показує всім Steam.
Пошук за назвою
У вас більше
У друга більше
ПК читає це у Steam, а Steam показує це всім. Телефон лише відображає дані й нічого з них не зберігає.
""",
    "tr": """
Arkadaşlarla karşılaştır
Oyun süren, Steam arkadaşlarınınkinin yanında: tüm saatler, son iki hafta ve ortak olan her oyun. Uygulama yalnızca Steam'in herkese gösterdiğini görür; kapalı profiller gizli olarak listelenir. Okuduğu her şey bu PC'de kalır; onun dışında yalnızca eşleştirilmiş telefonların gösterebilir.
Arkadaşlar
Bir arkadaş
Oyun oyun
Yeniden oku
Sıra
Toplam saat
Son 2 hafta
Oyunlar
Ortak
Sana göre
En çok saat
Sahipler
Sen
gizli
saatleri gizliyor
{n} kişi arasında {place}. sıradasın.
{name} senden {hours} önde.
{name} senden {hours} geride.
Ortak oyunlar: {n}. Senin saatin {a} oyunda, {name} adlı kişininki {b} oyunda daha fazla.
Okunuyor: {n} / {total} …
Saatleri görünen arkadaşlar: {n}. Görünmeyen: {closed}.
Henüz hiçbir şey okunmadı. “Yeniden oku” başlatır.
Bunun için Steam Web API anahtarın gerekir (Ayarlar → Hesap).
Steam arkadaş listeni vermiyor. Liste herkese açık mı, Web API anahtarı doğru mu?
{name} oyunlarını ve saatlerini herkese göstermiyor. Bunu yalnızca {name}, Steam'in gizlilik ayarlarından değiştirebilir.
{name} oyunlarını gösteriyor ama saatlerini gizliyor.
Oyunları karşılaştır
Sıralama ölçüsü:
tüm saatler
son iki hafta
İlk gösterilecek:
Sayfa açılınca eskimiş olanları oku
Oynanmış ücretsiz oyunları da say
Saatleri görünmeyen arkadaşları da göster
Yalnızca ikisinin de oynadığı oyunlar
Oyunlar: yalnızca şu saatten itibaren (0 = hepsi):
Bir seferde en fazla bu kadar arkadaş (0 = hepsi):
Arkadaşların saatleri şu kadar saat güncel sayılır:
Arkadaşların oyun süresi
Arkadaş listen ve arkadaşlarının oyunlarındaki saatleri, Steam'in herkese gösterdiği biçimde.
Ada göre ara
Sende daha fazla
Arkadaşta daha fazla
PC bunu Steam'den okur, Steam de herkese gösterir. Bu telefon yalnızca gösterir, hiçbirini kaydetmez.
""",
    "ja": """
フレンドと比較
あなたのプレイ時間を Steam フレンドと並べて表示します。合計時間、直近 2 週間、共通のゲームすべてを比べられます。アプリに見えるのは Steam が全員に公開している情報だけで、非公開のプロフィールは「非公開」と表示されます。読み込んだ内容はこの PC に残り、ほかに表示できるのはペアリング済みのスマホだけです。
フレンド
フレンド 1 人
ゲームごと
再読み込み
順位
合計時間
直近 2 週間
ゲーム
共通
あなたとの差
最長時間
所有者
あなた
非公開
時間を非表示
あなたは {n} 人中 {place} 位です。
{name} が {hours} 先を行っています。
{name} が {hours} 後ろにいます。
共通のゲーム: {n}。時間が多いのは、あなたが {a} 本、{name} が {b} 本です。
読み込み中 {n} / {total} …
時間が見えるフレンド: {n}。見えないフレンド: {closed}。
まだ何も読み込まれていません。「再読み込み」で開始します。
Steam Web API キーが必要です(設定 → アカウント)。
Steam からフレンドリストを取得できません。リストは公開されていますか。Web API キーは正しいですか。
{name} はゲームと時間を全員には公開していません。変更できるのは {name} 本人だけです(Steam のプライバシー設定)。
{name} はゲームを公開していますが、時間は非表示です。
ゲームを比較
順位の基準:
合計時間
直近 2 週間
最初に表示:
ページを開いたとき、古くなった情報を読み込む
プレイした無料ゲームも数える
時間が見えないフレンドも表示する
2 人ともプレイしたゲームだけ
ゲーム: この時間以上だけ (0 = すべて):
一度に読み込むフレンドの上限 (0 = すべて):
フレンドの時間を最新とみなす時間数:
フレンドのプレイ時間
あなたのフレンドリストと、フレンドの各ゲームの時間です。Steam が全員に公開している範囲だけです。
名前で検索
自分のほうが長い
フレンドのほうが長い
PC が Steam から読み込んだ、Steam が全員に公開している情報です。このスマホは表示するだけで、何も保存しません。
""",
    "zh-CN": """
与好友比较
把你的游戏时长与 Steam 好友的放在一起看：总时长、最近两周以及每个共同拥有的游戏。应用只能看到 Steam 对所有人公开的内容；未公开的资料会标为私密。读取的内容留在这台电脑上；除此之外，只有您已配对的手机可以显示。
好友
单个好友
逐个游戏
重新读取
名次
总时长
最近 2 周
游戏
共同拥有
与你相比
最长时长
拥有者
你
私密
隐藏了时长
你在 {n} 人中排第 {place}。
{name} 领先你 {hours}。
{name} 落后你 {hours}。
共同的游戏：{n}。你时长更多的有 {a} 个，{name} 更多的有 {b} 个。
正在读取 {n} / {total} …
可见时长的好友：{n}。不可见：{closed}。
尚未读取任何内容。点击“重新读取”开始。
这需要你的 Steam Web API 密钥（设置 → 账户）。
Steam 没有提供你的好友列表。列表是否公开，Web API 密钥是否正确？
{name} 没有向所有人公开游戏和时长。只有 {name} 本人能在 Steam 隐私设置中更改。
{name} 公开了游戏，但隐藏了时长。
比较游戏
名次依据：
全部时长
最近两周
首先显示：
打开页面时读取已过期的内容
计入玩过的免费游戏
同时列出看不到时长的好友
仅双方都玩过的游戏
游戏：仅显示达到此时长的（0 = 全部）：
一次最多读取的好友数（0 = 全部）：
好友时长在多少小时内视为最新：
好友的游戏时长
你的好友列表以及好友在各自游戏中的时长，仅限 Steam 对所有人公开的内容。
按名称搜索
您的更多
好友的更多
电脑从 Steam 读取这些内容，而 Steam 对所有人公开它们。这部手机只负责显示，不会保存任何内容。
""",
    "zh-TW": """
與好友比較
把你的遊戲時數與 Steam 好友的放在一起看：總時數、最近兩週以及每款共同擁有的遊戲。應用程式只看得到 Steam 對所有人公開的內容；未公開的個人檔案會標為私人。讀取的內容留在這台電腦上；除此之外，只有您已配對的手機可以顯示。
好友
單一好友
逐款遊戲
重新讀取
名次
總時數
最近 2 週
遊戲
共同擁有
與你相比
最長時數
擁有者
你
私人
隱藏了時數
你在 {n} 人中排第 {place}。
{name} 領先你 {hours}。
{name} 落後你 {hours}。
共同的遊戲：{n}。你時數較多的有 {a} 款，{name} 較多的有 {b} 款。
正在讀取 {n} / {total} …
看得到時數的好友：{n}。看不到：{closed}。
尚未讀取任何內容。按「重新讀取」開始。
這需要你的 Steam Web API 金鑰（設定 → 帳戶）。
Steam 沒有提供你的好友名單。名單是否公開，Web API 金鑰是否正確？
{name} 沒有向所有人公開遊戲和時數。只有 {name} 本人能在 Steam 隱私設定中變更。
{name} 公開了遊戲，但隱藏了時數。
比較遊戲
名次依據：
全部時數
最近兩週
首先顯示：
開啟頁面時讀取已過期的內容
計入玩過的免費遊戲
同時列出看不到時數的好友
僅雙方都玩過的遊戲
遊戲：僅顯示達到此時數的（0 = 全部）：
一次最多讀取的好友數（0 = 全部）：
好友時數在多少小時內視為最新：
好友的遊戲時數
你的好友名單以及好友在各自遊戲中的時數，僅限 Steam 對所有人公開的內容。
依名稱搜尋
您的較多
好友的較多
電腦從 Steam 讀取這些內容，而 Steam 對所有人公開它們。這支手機只負責顯示，不會儲存任何內容。
""",
    "ko": """
친구와 비교
내 플레이 시간을 Steam 친구들과 나란히 보여 줍니다. 전체 시간, 최근 2주, 함께 가진 모든 게임을 비교합니다. 앱은 Steam이 모두에게 공개하는 내용만 볼 수 있으며, 닫힌 프로필은 비공개로 표시됩니다. 읽은 내용은 이 PC에 남으며, 그 밖에는 페어링한 휴대폰에서만 볼 수 있습니다.
친구
친구 한 명
게임별
다시 읽기
순위
총 시간
최근 2주
게임
공통
나와의 차이
최다 시간
소유자
나
비공개
시간을 숨김
{n}명 중 {place}위입니다.
{name} 님이 {hours} 앞서 있습니다.
{name} 님이 {hours} 뒤에 있습니다.
공통 게임: {n}. 시간이 더 많은 게임은 내가 {a}개, {name} 님이 {b}개입니다.
읽는 중 {n} / {total} …
시간이 보이는 친구: {n}. 보이지 않는 친구: {closed}.
아직 읽은 내용이 없습니다. “다시 읽기”로 시작합니다.
Steam Web API 키가 필요합니다(설정 → 계정).
Steam이 친구 목록을 내주지 않습니다. 목록이 공개되어 있고 Web API 키가 맞나요?
{name} 님은 게임과 시간을 모두에게 공개하지 않습니다. {name} 님만 Steam 개인정보 설정에서 바꿀 수 있습니다.
{name} 님은 게임은 공개하지만 시간은 숨깁니다.
게임 비교
순위 기준:
전체 시간
최근 2주
먼저 보여 줄 보기:
페이지를 열 때 오래된 내용 읽기
플레이한 무료 게임도 세기
시간이 보이지 않는 친구도 표시
둘 다 플레이한 게임만
게임: 이 시간 이상만 (0 = 모두):
한 번에 읽을 최대 친구 수 (0 = 모두):
친구의 시간을 최신으로 보는 시간:
친구의 플레이 시간
친구 목록과 친구들의 게임별 시간입니다. Steam이 모두에게 공개하는 내용만 담깁니다.
이름으로 검색
내가 더 많음
친구가 더 많음
PC가 Steam에서 읽은 내용이며, Steam은 이를 모두에게 공개합니다. 이 휴대폰은 보여 주기만 하고 아무것도 저장하지 않습니다.
""",
    "ar": """
المقارنة مع الأصدقاء
وقت لعبك بجانب وقت أصدقائك على Steam: كل الساعات، وآخر أسبوعين، وكل لعبة مشتركة. لا يرى التطبيق إلا ما يعرضه Steam للجميع، وتظهر الملفات المغلقة على أنها خاصة. وما يقرؤه يبقى على هذا الحاسوب، ولا يستطيع عرضه سواه إلا هواتفك المقترنة.
الأصدقاء
صديق واحد
لعبة بلعبة
القراءة من جديد
المركز
إجمالي الساعات
آخر أسبوعين
الألعاب
المشتركة
مقارنة بك
أكثر الساعات
المالكون
أنت
خاص
يخفي الساعات
أنت في المركز {place} من {n}.
{name} متقدم عليك بـ {hours}.
{name} متأخر عنك بـ {hours}.
الألعاب المشتركة: {n}. ساعاتك أكثر في {a}، وساعات {name} أكثر في {b}.
جارٍ القراءة: {n} من {total} …
أصدقاء بساعات ظاهرة: {n}. من دونها: {closed}.
لم يُقرأ شيء بعد. زر «القراءة من جديد» يبدأ ذلك.
يتطلب ذلك مفتاح Steam Web API الخاص بك (الإعدادات ← الحساب).
لا يقدّم Steam قائمة أصدقائك. هل هي عامة، وهل مفتاح Web API صحيح؟
لا يعرض {name} الألعاب والساعات للجميع. ولا يستطيع تغيير ذلك إلا {name} من إعدادات الخصوصية في Steam.
يعرض {name} الألعاب لكنه يخفي الساعات.
مقارنة الألعاب
تُحسب المراكز حسب:
كل الساعات
آخر أسبوعين
العرض أولاً:
قراءة ما أصبح قديمًا عند فتح الصفحة
احتساب الألعاب المجانية التي لُعبت
عرض الأصدقاء الذين لا تظهر ساعاتهم أيضًا
الألعاب التي لعبها الاثنان فقط
الألعاب: ابتداءً من هذا العدد من الساعات فقط (0 = الكل):
أقصى عدد من الأصدقاء في المرة الواحدة (0 = الكل):
تُعد ساعات الأصدقاء حديثة لهذا العدد من الساعات:
وقت لعب الأصدقاء
قائمة أصدقائك وساعاتهم في ألعابهم كما يعرضها Steam للجميع.
البحث بالاسم
لديك أكثر
لدى الصديق أكثر
يقرأ الحاسوب هذا من Steam، وSteam يعرضه للجميع. هذا الهاتف يعرضه فقط ولا يحفظ منه شيئًا.
""",
    "hi": """
दोस्तों से तुलना
आपका खेलने का समय आपके Steam दोस्तों के समय के साथ: कुल घंटे, पिछले दो हफ़्ते और हर साझा गेम। ऐप को केवल वही दिखता है जो Steam सबको दिखाता है; बंद प्रोफ़ाइल निजी के रूप में दिखती हैं। जो पढ़ा जाता है, वह इसी PC पर रहता है; इसके अलावा केवल आपके जोड़े गए फ़ोन उसे दिखा सकते हैं।
दोस्त
एक दोस्त
गेम के अनुसार
फिर से पढ़ें
स्थान
कुल घंटे
पिछले 2 हफ़्ते
गेम
साझा
आपकी तुलना में
सबसे ज़्यादा घंटे
मालिक
आप
निजी
घंटे छिपाए हैं
आप {n} में से स्थान {place} पर हैं।
{name} आपसे {hours} आगे हैं।
{name} आपसे {hours} पीछे हैं।
साझा गेम: {n}। आपके घंटे {a} में ज़्यादा हैं, {name} के {b} में।
{total} में से {n} पढ़ा जा रहा है …
घंटे दिखाने वाले दोस्त: {n}। न दिखाने वाले: {closed}।
अभी कुछ नहीं पढ़ा गया है। “फिर से पढ़ें” से शुरू करें।
इसके लिए आपकी Steam Web API कुंजी चाहिए (सेटिंग्स → खाता)।
Steam आपकी दोस्तों की सूची नहीं देता। क्या वह सार्वजनिक है और Web API कुंजी सही है?
{name} अपने गेम और घंटे सबको नहीं दिखाते। इसे केवल {name} ही Steam की गोपनीयता सेटिंग्स में बदल सकते हैं।
{name} गेम दिखाते हैं, पर घंटे छिपाते हैं।
गेम की तुलना करें
स्थान इस आधार पर:
कुल घंटे
पिछले दो हफ़्ते
पहले दिखाएँ:
पेज खुलने पर पुरानी हो चुकी जानकारी पढ़ें
खेले गए मुफ़्त गेम भी गिनें
जिन दोस्तों के घंटे नहीं दिखते, उन्हें भी दिखाएँ
केवल वे गेम जो दोनों ने खेले हैं
गेम: केवल इतने घंटों से (0 = सभी):
एक बार में अधिकतम इतने दोस्त (0 = सभी):
दोस्तों के घंटे इतने घंटों तक ताज़ा माने जाते हैं:
दोस्तों का खेलने का समय
आपकी दोस्तों की सूची और उनके गेम के घंटे, जैसे Steam उन्हें सबको दिखाता है।
नाम से खोजें
आपके ज़्यादा हैं
दोस्त के ज़्यादा हैं
PC इसे Steam से पढ़ता है, और Steam इसे सबको दिखाता है। यह फ़ोन केवल दिखाता है और कुछ भी सहेजता नहीं।
""",
}

TEXTS: dict[str, dict[str, str]] = {
    lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _BLOCKS.items()}
