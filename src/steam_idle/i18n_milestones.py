"""Texts of the party at a goal (v3.0.7) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of :data:`KEYS`. The phone apps carry some of them, too (packaging/milestones_l10n.py).
"""
from __future__ import annotations

KEYS = """
pty_section pty_title pty_text pty_joke_0 pty_joke_1 pty_joke_2 pty_line pty_line_old pty_show pty_window pty_hint
pty_none pty_copy pty_copied pty_share pty_pic_total pty_pic_days pty_pic_games party_on party_goals party_goals_hint
party_source party_source_own party_source_countdown party_source_both party_view party_late_days party_late_hint
party_show party_show_note party_show_open party_show_off party_animate party_wait_play party_quiet party_phone party_humor
pty_section_pic party_pic_form party_pic_form_wide party_pic_form_square party_pic_form_story party_pic_look
party_pic_look_auto party_pic_look_dark party_pic_look_light party_pic_name party_pic_name_hint party_pic_date
party_pic_days party_pic_games
""".split()

_LINES = {
    "en": """
Party at a goal
{goal} reached!
Your total playtime has reached {goal}. That is {days} without a break.
The PC did the work. You get the credit.
Nobody asked the electricity bill how it feels about this.
Somewhere a graphics card is asking for a day off.
{goal} reached on {when}
{goal} reached
Show picture
Reached goals
Every goal is celebrated once. The picture stays on this device until you save or share it.
No goal reached yet. The first party is still to come.
Copy picture
The picture is in the clipboard.
Share picture
Total playtime on Steam
{days} without a break
{n} games played
Celebrate when the total playtime reaches a goal
Goals to celebrate
Separate them with ; and give them a name if you like: 20k; Halfway = 50000
Celebrate
only these goals
the goals of the countdown
both
The total that counts
Make up for a party up to … days later
For goals that were passed before the app could celebrate them. 0 = never.
On the PC
a small note with a button
the picture at once, if the window is in front
nothing, only a line in the statistics
Let a little confetti fall
Wait while I am playing
Wait during the quiet hours
Also tell the phone app
One dry sentence below the number
Picture to share
Format
wide (1920 × 1080)
square (1080 × 1080)
upright (1080 × 1920)
Colours
like the window
dark
light
Name on the picture
Leave it empty for a picture without a name.
Date on the picture
Days without a break on the picture
Number of games on the picture
""",
    "de": """
Feier bei einem Ziel
{goal} geschafft!
Deine Gesamtspielzeit hat {goal} erreicht. Das sind {days} am Stück.
Der PC hat gearbeitet. Den Ruhm bekommst du.
Die Stromrechnung wurde dazu nicht befragt.
Irgendwo beantragt gerade eine Grafikkarte Urlaub.
{goal} erreicht am {when}
{goal} erreicht
Bild zeigen
Erreichte Ziele
Jedes Ziel wird genau einmal gefeiert. Das Bild bleibt auf diesem Gerät, bis du es speicherst oder teilst.
Noch kein Ziel erreicht. Die erste Feier steht noch bevor.
Bild kopieren
Das Bild liegt in der Zwischenablage.
Bild teilen
Gesamtspielzeit auf Steam
{days} am Stück
{n} Spiele gespielt
Feiern, wenn die Gesamtspielzeit ein Ziel erreicht
Ziele zum Feiern
Mit ; trennen, auf Wunsch mit Namen: 20k; Halbzeit = 50000
Gefeiert werden
nur diese Ziele
die Etappen des Countdowns
beide
Diese Gesamtspielzeit zählt
Eine Feier bis zu … Tage später nachholen
Für Ziele, die erreicht wurden, bevor die App sie feiern konnte. 0 = nie.
Am PC
ein kleiner Hinweis mit Knopf
gleich das Bild, wenn das Fenster vorne ist
nichts, nur eine Zeile in der Statistik
Ein bisschen Konfetti fallen lassen
Warten, solange ich selbst spiele
Während der Ruhezeit warten
Auch der Handy-App Bescheid geben
Ein trockener Satz unter der Zahl
Bild zum Teilen
Format
breit (1920 × 1080)
quadratisch (1080 × 1080)
hochkant (1080 × 1920)
Farben
wie das Fenster
dunkel
hell
Name auf dem Bild
Leer lassen für ein Bild ohne Namen.
Datum auf dem Bild
Tage am Stück auf dem Bild
Anzahl der Spiele auf dem Bild
""",
    "fr": """
Fête pour un objectif
{goal} atteintes !
Votre temps de jeu total a atteint {goal}. Cela fait {days} sans interruption.
Le PC a fait le travail. La gloire est pour vous.
Personne n'a demandé son avis à la facture d'électricité.
Quelque part, une carte graphique demande un jour de congé.
{goal} atteintes le {when}
{goal} atteintes
Voir l'image
Objectifs atteints
Chaque objectif est fêté une seule fois. L'image reste sur cet appareil jusqu'à ce que vous l'enregistriez ou la partagiez.
Aucun objectif atteint pour l'instant. La première fête est encore à venir.
Copier l'image
L'image est dans le presse-papiers.
Partager l'image
Temps de jeu total sur Steam
{days} sans interruption
{n} jeux joués
Fêter quand le temps de jeu total atteint un objectif
Objectifs à fêter
Séparez-les par ; et nommez-les si vous le souhaitez : 20k; Mi-chemin = 50000
Fêter
seulement ces objectifs
les objectifs du compte à rebours
les deux
Le total qui compte
Rattraper une fête jusqu'à … jours plus tard
Pour les objectifs atteints avant que l'app puisse les fêter. 0 = jamais.
Sur le PC
un petit message avec un bouton
l'image tout de suite, si la fenêtre est au premier plan
rien, seulement une ligne dans les statistiques
Laisser tomber quelques confettis
Attendre pendant que je joue
Attendre pendant les heures calmes
Prévenir aussi l'app mobile
Une phrase pince-sans-rire sous le nombre
Image à partager
Format
large (1920 × 1080)
carré (1080 × 1080)
vertical (1080 × 1920)
Couleurs
comme la fenêtre
sombre
clair
Nom sur l'image
Laissez vide pour une image sans nom.
Date sur l'image
Jours sans interruption sur l'image
Nombre de jeux sur l'image
""",
    "es": """
Fiesta al llegar a una meta
¡{goal} alcanzadas!
Tu tiempo de juego total ha llegado a {goal}. Son {days} sin parar.
El PC hizo el trabajo. La gloria es tuya.
Nadie le preguntó a la factura de la luz qué opina.
En algún lugar, una tarjeta gráfica está pidiendo un día libre.
{goal} alcanzadas el {when}
{goal} alcanzadas
Ver imagen
Metas alcanzadas
Cada meta se celebra una sola vez. La imagen se queda en este dispositivo hasta que la guardes o la compartas.
Aún no has alcanzado ninguna meta. La primera fiesta está por llegar.
Copiar imagen
La imagen está en el portapapeles.
Compartir imagen
Tiempo de juego total en Steam
{days} sin parar
{n} juegos jugados
Celebrar cuando el tiempo de juego total alcance una meta
Metas para celebrar
Sepáralas con ; y ponles nombre si quieres: 20k; Mitad = 50000
Celebrar
solo estas metas
las metas de la cuenta atrás
ambas
El total que cuenta
Recuperar una fiesta hasta … días después
Para metas alcanzadas antes de que la app pudiera celebrarlas. 0 = nunca.
En el PC
un pequeño aviso con un botón
la imagen al momento, si la ventana está delante
nada, solo una línea en las estadísticas
Dejar caer un poco de confeti
Esperar mientras juego
Esperar durante las horas de silencio
Avisar también a la app del móvil
Una frase irónica debajo del número
Imagen para compartir
Formato
ancho (1920 × 1080)
cuadrado (1080 × 1080)
vertical (1080 × 1920)
Colores
como la ventana
oscuro
claro
Nombre en la imagen
Déjalo vacío para una imagen sin nombre.
Fecha en la imagen
Días sin parar en la imagen
Número de juegos en la imagen
""",
    "it": """
Festa per un traguardo
{goal} raggiunte!
Il tuo tempo di gioco totale ha raggiunto {goal}. Sono {days} senza sosta.
Il PC ha fatto il lavoro. La gloria va a te.
Nessuno ha chiesto un parere alla bolletta della luce.
Da qualche parte una scheda grafica sta chiedendo un giorno di ferie.
{goal} raggiunte il {when}
{goal} raggiunte
Mostra immagine
Traguardi raggiunti
Ogni traguardo viene festeggiato una sola volta. L'immagine resta su questo dispositivo finché non la salvi o la condividi.
Ancora nessun traguardo raggiunto. La prima festa deve ancora arrivare.
Copia immagine
L'immagine è negli appunti.
Condividi immagine
Tempo di gioco totale su Steam
{days} senza sosta
{n} giochi giocati
Festeggia quando il tempo di gioco totale raggiunge un traguardo
Traguardi da festeggiare
Separali con ; e dai loro un nome se vuoi: 20k; Metà strada = 50000
Festeggia
solo questi traguardi
i traguardi del conto alla rovescia
entrambi
Il totale che conta
Recupera una festa fino a … giorni dopo
Per i traguardi raggiunti prima che l'app potesse festeggiarli. 0 = mai.
Sul PC
un piccolo avviso con un pulsante
subito l'immagine, se la finestra è in primo piano
niente, solo una riga nelle statistiche
Lascia cadere un po' di coriandoli
Aspetta mentre gioco
Aspetta durante le ore di silenzio
Avvisa anche l'app per telefono
Una frase ironica sotto il numero
Immagine da condividere
Formato
largo (1920 × 1080)
quadrato (1080 × 1080)
verticale (1080 × 1920)
Colori
come la finestra
scuro
chiaro
Nome sull'immagine
Lascia vuoto per un'immagine senza nome.
Data sull'immagine
Giorni senza sosta sull'immagine
Numero di giochi sull'immagine
""",
    "pt-BR": """
Festa ao atingir uma meta
{goal} alcançadas!
Seu tempo de jogo total chegou a {goal}. São {days} sem parar.
O PC fez o trabalho. A glória é sua.
Ninguém perguntou à conta de luz o que ela acha disso.
Em algum lugar, uma placa de vídeo está pedindo folga.
{goal} alcançadas em {when}
{goal} alcançadas
Mostrar imagem
Metas alcançadas
Cada meta é comemorada uma única vez. A imagem fica neste dispositivo até você salvar ou compartilhar.
Nenhuma meta alcançada ainda. A primeira festa ainda está por vir.
Copiar imagem
A imagem está na área de transferência.
Compartilhar imagem
Tempo de jogo total na Steam
{days} sem parar
{n} jogos jogados
Comemorar quando o tempo de jogo total atingir uma meta
Metas para comemorar
Separe com ; e dê um nome se quiser: 20k; Metade = 50000
Comemorar
somente estas metas
as metas da contagem regressiva
ambas
O total que conta
Compensar uma festa até … dias depois
Para metas alcançadas antes que o app pudesse comemorá-las. 0 = nunca.
No PC
um pequeno aviso com um botão
a imagem na hora, se a janela estiver na frente
nada, só uma linha nas estatísticas
Deixar cair um pouco de confete
Esperar enquanto eu jogo
Esperar durante o horário de silêncio
Avisar também o app do celular
Uma frase irônica abaixo do número
Imagem para compartilhar
Formato
largo (1920 × 1080)
quadrado (1080 × 1080)
vertical (1080 × 1920)
Cores
como a janela
escuro
claro
Nome na imagem
Deixe vazio para uma imagem sem nome.
Data na imagem
Dias sem parar na imagem
Número de jogos na imagem
""",
    "nl": """
Feestje bij een doel
{goal} gehaald!
Je totale speeltijd heeft {goal} bereikt. Dat zijn {days} aan één stuk.
De pc deed het werk. Jij krijgt de eer.
Niemand vroeg de energierekening wat die ervan vindt.
Ergens vraagt een videokaart een vrije dag aan.
{goal} bereikt op {when}
{goal} bereikt
Afbeelding tonen
Bereikte doelen
Elk doel wordt één keer gevierd. De afbeelding blijft op dit apparaat tot je haar opslaat of deelt.
Nog geen doel bereikt. Het eerste feestje moet nog komen.
Afbeelding kopiëren
De afbeelding staat op het klembord.
Afbeelding delen
Totale speeltijd op Steam
{days} aan één stuk
{n} games gespeeld
Vieren wanneer de totale speeltijd een doel bereikt
Doelen om te vieren
Scheid ze met ; en geef ze een naam als je wilt: 20k; Halverwege = 50000
Vieren
alleen deze doelen
de doelen van het aftellen
allebei
Het totaal dat telt
Een feestje tot … dagen later inhalen
Voor doelen die bereikt zijn voordat de app ze kon vieren. 0 = nooit.
Op de pc
een kleine melding met een knop
meteen de afbeelding, als het venster vooraan staat
niets, alleen een regel in de statistieken
Een beetje confetti laten vallen
Wachten zolang ik zelf speel
Wachten tijdens de stille uren
Ook de telefoon-app laten weten
Eén droge zin onder het getal
Afbeelding om te delen
Formaat
breed (1920 × 1080)
vierkant (1080 × 1080)
staand (1080 × 1920)
Kleuren
zoals het venster
donker
licht
Naam op de afbeelding
Laat leeg voor een afbeelding zonder naam.
Datum op de afbeelding
Dagen aan één stuk op de afbeelding
Aantal games op de afbeelding
""",
    "pl": """
Świętowanie celu
{goal} osiągnięte!
Twój łączny czas gry osiągnął {goal}. To {days} bez przerwy.
Pracował komputer. Chwała należy się tobie.
Nikt nie zapytał rachunku za prąd, co o tym sądzi.
Gdzieś karta graficzna właśnie prosi o dzień wolny.
{goal} osiągnięte {when}
{goal} osiągnięte
Pokaż obraz
Osiągnięte cele
Każdy cel jest świętowany tylko raz. Obraz zostaje na tym urządzeniu, dopóki go nie zapiszesz lub nie udostępnisz.
Nie osiągnięto jeszcze żadnego celu. Pierwsze świętowanie dopiero nadejdzie.
Kopiuj obraz
Obraz jest w schowku.
Udostępnij obraz
Łączny czas gry na Steam
{days} bez przerwy
Zagrane gry: {n}
Świętuj, gdy łączny czas gry osiągnie cel
Cele do świętowania
Oddziel je znakiem ; i nadaj im nazwę, jeśli chcesz: 20k; Połowa = 50000
Świętuj
tylko te cele
cele odliczania
jedne i drugie
Liczony czas łączny
Nadrób świętowanie do … dni później
Dla celów osiągniętych, zanim aplikacja mogła je świętować. 0 = nigdy.
Na komputerze
mały komunikat z przyciskiem
od razu obraz, jeśli okno jest na wierzchu
nic, tylko wiersz w statystykach
Rozsyp trochę konfetti
Czekaj, gdy sam gram
Czekaj w czasie ciszy nocnej
Powiadom też aplikację na telefonie
Jedno zdanie z przekąsem pod liczbą
Obraz do udostępnienia
Format
szeroki (1920 × 1080)
kwadratowy (1080 × 1080)
pionowy (1080 × 1920)
Kolory
jak okno
ciemne
jasne
Nazwa na obrazie
Zostaw puste, aby obraz był bez nazwy.
Data na obrazie
Dni bez przerwy na obrazie
Liczba gier na obrazie
""",
    "ru": """
Праздник по случаю цели
{goal} достигнуто!
Ваше общее время игры достигло {goal}. Это {days} без перерыва.
Работал компьютер. Слава достаётся вам.
Мнение счёта за электричество никто не спросил.
Где-то видеокарта просит выходной.
{goal} достигнуто {when}
{goal} достигнуто
Показать картинку
Достигнутые цели
Каждая цель празднуется один раз. Картинка остаётся на этом устройстве, пока вы её не сохраните или не отправите.
Пока ни одна цель не достигнута. Первый праздник ещё впереди.
Копировать картинку
Картинка в буфере обмена.
Поделиться картинкой
Общее время игры в Steam
{days} без перерыва
Сыграно игр: {n}
Праздновать, когда общее время игры достигает цели
Цели для праздника
Разделяйте знаком ; и при желании давайте имена: 20k; Полпути = 50000
Праздновать
только эти цели
цели обратного отсчёта
и те, и другие
Какое общее время считается
Отпраздновать с опозданием до … дней
Для целей, достигнутых до того, как приложение смогло их отпраздновать. 0 = никогда.
На ПК
небольшое сообщение с кнопкой
сразу картинку, если окно на переднем плане
ничего, только строка в статистике
Немного конфетти
Подождать, пока я играю
Подождать, пока идут тихие часы
Сообщить и приложению на телефоне
Одна ироничная фраза под числом
Картинка для друзей
Формат
широкий (1920 × 1080)
квадратный (1080 × 1080)
вертикальный (1080 × 1920)
Цвета
как в окне
тёмные
светлые
Имя на картинке
Оставьте пустым для картинки без имени.
Дата на картинке
Дни без перерыва на картинке
Число игр на картинке
""",
    "uk": """
Свято з нагоди цілі
{goal} досягнуто!
Ваш загальний час гри досяг {goal}. Це {days} без перерви.
Працював комп'ютер. Слава дістається вам.
Думку рахунку за електрику ніхто не спитав.
Десь відеокарта просить вихідний.
{goal} досягнуто {when}
{goal} досягнуто
Показати зображення
Досягнуті цілі
Кожна ціль святкується один раз. Зображення залишається на цьому пристрої, доки ви його не збережете або не поширите.
Поки що жодної цілі не досягнуто. Перше свято ще попереду.
Копіювати зображення
Зображення в буфері обміну.
Поділитися зображенням
Загальний час гри в Steam
{days} без перерви
Зіграно ігор: {n}
Святкувати, коли загальний час гри досягає цілі
Цілі для свята
Розділяйте знаком ; і за бажання давайте назви: 20k; Половина = 50000
Святкувати
лише ці цілі
цілі зворотного відліку
і ті, й інші
Який загальний час рахується
Відсвяткувати із запізненням до … днів
Для цілей, досягнутих до того, як застосунок міг їх відсвяткувати. 0 = ніколи.
На ПК
невелике повідомлення з кнопкою
одразу зображення, якщо вікно на передньому плані
нічого, лише рядок у статистиці
Трохи конфеті
Зачекати, поки я граю
Зачекати, поки тривають тихі години
Повідомити й застосунок на телефоні
Одне іронічне речення під числом
Зображення для друзів
Формат
широкий (1920 × 1080)
квадратний (1080 × 1080)
вертикальний (1080 × 1920)
Кольори
як у вікні
темні
світлі
Ім'я на зображенні
Залиште порожнім для зображення без імені.
Дата на зображенні
Дні без перерви на зображенні
Кількість ігор на зображенні
""",
    "tr": """
Hedef kutlaması
{goal} tamamlandı!
Toplam oynama süren {goal} oldu. Bu, aralıksız {days} demek.
İşi bilgisayar yaptı. Şan şöhret senin.
Elektrik faturasına ne düşündüğünü soran olmadı.
Bir yerlerde bir ekran kartı izin istiyor.
{goal} tamamlandı: {when}
{goal} tamamlandı
Resmi göster
Ulaşılan hedefler
Her hedef yalnızca bir kez kutlanır. Resim, sen kaydedene veya paylaşana kadar bu cihazda kalır.
Henüz ulaşılan hedef yok. İlk kutlama daha gelmedi.
Resmi kopyala
Resim panoda.
Resmi paylaş
Steam'de toplam oynama süresi
Aralıksız {days}
{n} oyun oynandı
Toplam oynama süresi bir hedefe ulaşınca kutla
Kutlanacak hedefler
Hedefleri ; ile ayır, istersen ad ver: 20k; Yarı yol = 50000
Kutlanacaklar
yalnızca bu hedefler
geri sayımın hedefleri
ikisi de
Sayılan toplam
Kutlamayı en fazla … gün sonra telafi et
Uygulama kutlayamadan önce ulaşılan hedefler için. 0 = hiçbir zaman.
Bilgisayarda
düğmeli küçük bir bildirim
pencere öndeyse hemen resim
hiçbir şey, yalnızca istatistiklerde bir satır
Biraz konfeti yağdır
Ben oynarken bekle
Sessiz saatlerde bekle
Telefon uygulamasına da haber ver
Sayının altında esprili bir cümle
Paylaşılacak resim
Biçim
geniş (1920 × 1080)
kare (1080 × 1080)
dikey (1080 × 1920)
Renkler
pencere gibi
koyu
açık
Resimdeki ad
Adsız bir resim için boş bırak.
Resimde tarih
Resimde aralıksız gün sayısı
Resimde oyun sayısı
""",
    "ja": """
目標達成のお祝い
{goal} 達成！
合計プレイ時間が {goal} に達しました。休みなしで {days} 分です。
働いたのは PC。栄光はあなたのもの。
電気代の気持ちは、誰も聞いていません。
どこかでグラフィックボードが休暇を申請しています。
{when} に {goal} 達成
{goal} 達成
画像を表示
達成した目標
どの目標もお祝いは一度だけです。画像は、保存または共有するまでこの端末から出ません。
まだ達成した目標はありません。最初のお祝いはこれからです。
画像をコピー
画像をクリップボードにコピーしました。
画像を共有
Steam の合計プレイ時間
休みなしで {days}
プレイしたゲーム：{n} 本
合計プレイ時間が目標に達したらお祝いする
お祝いする目標
; で区切ります。名前も付けられます：20k; 折り返し = 50000
お祝いするもの
この目標だけ
カウントダウンの目標
両方
対象の合計時間
… 日後までなら、後からお祝いする
アプリがお祝いできる前に達成した目標のためです。0 = しない。
PC では
ボタン付きの小さなお知らせ
ウィンドウが手前にあれば、すぐに画像
何も出さず、統計に 1 行だけ
紙吹雪を少し降らせる
自分がプレイしている間は待つ
静かな時間帯は待つ
スマホアプリにも知らせる
数字の下に皮肉をひとこと
共有する画像
形式
横長 (1920 × 1080)
正方形 (1080 × 1080)
縦長 (1080 × 1920)
色
ウィンドウと同じ
ダーク
ライト
画像に入れる名前
空欄にすると、名前なしの画像になります。
画像に日付を入れる
画像に休みなしの日数を入れる
画像にゲームの数を入れる
""",
    "zh-CN": """
达成目标时庆祝
已达成 {goal}！
你的总游戏时间已达到 {goal}，相当于不间断的 {days}。
干活的是电脑，荣耀归你。
没有人问过电费单的感受。
某处有一块显卡正在申请休假。
{when} 达成 {goal}
已达成 {goal}
查看图片
已达成的目标
每个目标只庆祝一次。在你保存或分享之前，图片只留在这台设备上。
还没有达成任何目标，第一次庆祝还在后面。
复制图片
图片已复制到剪贴板。
分享图片
Steam 总游戏时间
不间断的 {days}
玩过 {n} 款游戏
总游戏时间达到目标时庆祝
要庆祝的目标
用 ; 分隔，也可以取名字：20k; 半程 = 50000
庆祝
仅这些目标
倒计时的目标
两者都要
计入的总时间
最多可在 … 天内补办庆祝
适用于应用还来不及庆祝就已达成的目标。0 = 从不。
在电脑上
带按钮的小提示
窗口在最前面时直接显示图片
不提示，只在统计中显示一行
撒一点彩纸
我自己在玩时先等等
安静时段内先等等
同时通知手机应用
数字下方加一句冷幽默
用于分享的图片
格式
宽幅 (1920 × 1080)
方形 (1080 × 1080)
竖幅 (1080 × 1920)
颜色
与窗口相同
深色
浅色
图片上的名字
留空则图片上没有名字。
图片上显示日期
图片上显示不间断的天数
图片上显示游戏数量
""",
    "zh-TW": """
達成目標時慶祝
已達成 {goal}！
你的總遊戲時間已達到 {goal}，相當於不間斷的 {days}。
做事的是電腦，榮耀歸你。
沒有人問過電費單的感受。
某處有一張顯示卡正在申請休假。
{when} 達成 {goal}
已達成 {goal}
查看圖片
已達成的目標
每個目標只慶祝一次。在你儲存或分享之前，圖片只留在這台裝置上。
還沒有達成任何目標，第一次慶祝還在後面。
複製圖片
圖片已複製到剪貼簿。
分享圖片
Steam 總遊戲時間
不間斷的 {days}
玩過 {n} 款遊戲
總遊戲時間達到目標時慶祝
要慶祝的目標
用 ; 分隔，也可以取名字：20k; 半程 = 50000
慶祝
僅這些目標
倒數計時的目標
兩者都要
計入的總時間
最多可在 … 天內補辦慶祝
適用於應用程式還來不及慶祝就已達成的目標。0 = 從不。
在電腦上
帶按鈕的小提示
視窗在最前面時直接顯示圖片
不提示，只在統計中顯示一行
撒一點彩紙
我自己在玩時先等等
安靜時段內先等等
同時通知手機應用程式
數字下方加一句冷幽默
用於分享的圖片
格式
寬幅 (1920 × 1080)
方形 (1080 × 1080)
直幅 (1080 × 1920)
顏色
與視窗相同
深色
淺色
圖片上的名字
留空則圖片上沒有名字。
圖片上顯示日期
圖片上顯示不間斷的天數
圖片上顯示遊戲數量
""",
    "ko": """
목표 달성 축하
{goal} 달성!
총 플레이 시간이 {goal}에 도달했습니다. 쉬지 않고 {days}입니다.
일은 PC가 했고, 영광은 당신의 것입니다.
전기 요금 고지서의 의견은 아무도 묻지 않았습니다.
어딘가에서 그래픽 카드가 휴가를 신청하고 있습니다.
{when}에 {goal} 달성
{goal} 달성
이미지 보기
달성한 목표
모든 목표는 한 번만 축하합니다. 이미지는 저장하거나 공유할 때까지 이 기기에만 있습니다.
아직 달성한 목표가 없습니다. 첫 축하는 아직 남아 있습니다.
이미지 복사
이미지가 클립보드에 있습니다.
이미지 공유
Steam 총 플레이 시간
쉬지 않고 {days}
플레이한 게임 {n}개
총 플레이 시간이 목표에 도달하면 축하하기
축하할 목표
;로 구분하고, 원하면 이름을 붙이세요: 20k; 절반 = 50000
축하 대상
이 목표만
카운트다운의 목표
둘 다
기준이 되는 총 시간
최대 …일 뒤까지 늦게라도 축하하기
앱이 축하하기 전에 이미 달성한 목표를 위한 설정입니다. 0 = 안 함.
PC에서
버튼이 있는 작은 알림
창이 앞에 있으면 바로 이미지
알림 없이 통계에 한 줄만
색종이를 조금 뿌리기
내가 플레이하는 동안 기다리기
조용한 시간에는 기다리기
휴대폰 앱에도 알리기
숫자 아래에 건조한 농담 한마디
공유할 이미지
형식
가로 (1920 × 1080)
정사각형 (1080 × 1080)
세로 (1080 × 1920)
색상
창과 같게
어둡게
밝게
이미지에 넣을 이름
비워 두면 이름 없는 이미지가 됩니다.
이미지에 날짜 넣기
이미지에 쉬지 않은 일수 넣기
이미지에 게임 수 넣기
""",
    "ar": """
احتفال عند بلوغ هدف
تم بلوغ {goal}!
وصل إجمالي وقت لعبك إلى {goal}. هذا يعادل {days} دون توقف.
الحاسوب هو من عمل، والمجد لك.
لم يسأل أحد فاتورة الكهرباء عن رأيها.
في مكان ما، تطلب بطاقة رسومات يوم إجازة.
تم بلوغ {goal} في {when}
تم بلوغ {goal}
عرض الصورة
الأهداف التي تم بلوغها
يُحتفل بكل هدف مرة واحدة فقط. تبقى الصورة على هذا الجهاز حتى تحفظها أو تشاركها.
لم يتم بلوغ أي هدف بعد. الاحتفال الأول لا يزال قادمًا.
نسخ الصورة
الصورة في الحافظة.
مشاركة الصورة
إجمالي وقت اللعب على Steam
{days} دون توقف
عدد الألعاب التي لُعبت: {n}
الاحتفال عندما يبلغ إجمالي وقت اللعب هدفًا
أهداف الاحتفال
افصل بينها بـ ; وأعطها اسمًا إن أردت: 20k; منتصف الطريق = 50000
الاحتفال بـ
هذه الأهداف فقط
أهداف العد التنازلي
كليهما
الإجمالي المحتسب
تعويض الاحتفال حتى … أيام لاحقًا
للأهداف التي تم بلوغها قبل أن يتمكن التطبيق من الاحتفال بها. 0 = أبدًا.
على الحاسوب
ملاحظة صغيرة مع زر
الصورة فورًا إذا كانت النافذة في المقدمة
لا شيء، سطر واحد فقط في الإحصاءات
إسقاط بعض قصاصات الورق الملونة
الانتظار بينما ألعب
الانتظار خلال ساعات الهدوء
إبلاغ تطبيق الهاتف أيضًا
جملة ساخرة واحدة تحت الرقم
صورة للمشاركة
الشكل
عريض (1920 × 1080)
مربع (1080 × 1080)
طولي (1080 × 1920)
الألوان
مثل النافذة
داكنة
فاتحة
الاسم على الصورة
اتركه فارغًا لصورة بلا اسم.
التاريخ على الصورة
الأيام دون توقف على الصورة
عدد الألعاب على الصورة
""",
    "hi": """
लक्ष्य पूरा होने पर जश्न
{goal} पूरे!
आपका कुल खेल समय {goal} तक पहुँच गया है। यह बिना रुके {days} है।
काम पीसी ने किया। वाहवाही आपकी।
बिजली के बिल से किसी ने उसकी राय नहीं पूछी।
कहीं एक ग्राफ़िक्स कार्ड छुट्टी माँग रहा है।
{goal} पूरे हुए: {when}
{goal} पूरे हुए
चित्र दिखाएँ
पूरे हुए लक्ष्य
हर लक्ष्य का जश्न सिर्फ़ एक बार मनाया जाता है। जब तक आप चित्र सहेजते या साझा नहीं करते, वह इसी डिवाइस पर रहता है।
अभी तक कोई लक्ष्य पूरा नहीं हुआ। पहला जश्न अभी बाकी है।
चित्र कॉपी करें
चित्र क्लिपबोर्ड में है।
चित्र साझा करें
Steam पर कुल खेल समय
बिना रुके {days}
{n} गेम खेले
कुल खेल समय के लक्ष्य तक पहुँचने पर जश्न मनाएँ
जश्न के लक्ष्य
इन्हें ; से अलग करें और चाहें तो नाम दें: 20k; आधा रास्ता = 50000
जश्न मनाएँ
सिर्फ़ इन लक्ष्यों का
काउंटडाउन के लक्ष्यों का
दोनों का
कौन सा कुल समय गिना जाए
छूटा हुआ जश्न … दिन बाद तक मनाएँ
उन लक्ष्यों के लिए जो ऐप के जश्न मनाने से पहले पूरे हो गए। 0 = कभी नहीं।
पीसी पर
बटन वाली छोटी सूचना
विंडो सामने हो तो तुरंत चित्र
कुछ नहीं, सिर्फ़ आँकड़ों में एक पंक्ति
थोड़ी कंफ़ेटी गिराएँ
जब मैं खेल रहा हूँ तब इंतज़ार करें
शांत समय में इंतज़ार करें
फ़ोन ऐप को भी बताएँ
संख्या के नीचे एक व्यंग्य भरा वाक्य
साझा करने का चित्र
आकार
चौड़ा (1920 × 1080)
वर्गाकार (1080 × 1080)
खड़ा (1080 × 1920)
रंग
विंडो जैसे
गहरे
हल्के
चित्र पर नाम
बिना नाम के चित्र के लिए खाली छोड़ें।
चित्र पर तारीख
चित्र पर बिना रुके दिन
चित्र पर गेम की संख्या
""",
}

TEXTS = {lang: dict(zip(KEYS, lines.strip("\n").split("\n"), strict=True)) for lang, lines in _LINES.items()}
