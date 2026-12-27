"""Texts of the catch-up calculator (v3.0.8) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of :data:`KEYS`. The phone apps carry some of them, too (packaging/chase_l10n.py).
"""
from __future__ import annotations

KEYS = """
chase_title chase_hint chase_open chase_find chase_mine chase_pace chase_pace_nonstop chase_pace_weeks chase_pace_own
chase_add_hint chase_col_name chase_col_gap chase_col_speed chase_still chase_same chase_nonstop
chase_passed chase_keeps chase_grows chase_unknown
chase_note_nonstop chase_note_unknown chase_note_target chase_empty
chase_read chase_reading chase_site chase_profile
chase_err_key chase_err_name chase_err_hidden chase_err_game chase_err_offline chase_bad
chase_day chase_src_own chase_src_measured chase_src_weeks
chase_lead chase_sort chase_sort_hours chase_sort_soon chase_refresh_hours chase_columns
""".split()

_LINES = {
    "en": """
Catch-up calculator
When do you pass somebody in the playtime ranking of one game? Type in their hours or paste the link to their Steam profile.
Catch up in the ranking …
Find a game
My hours: {hours}, {day} a day
My hours a day
around the clock
as in the last two weeks
own number
17268 or Place 1 = 17268 or a link to a Steam profile, several with ;
Player
Gap
Their hours a day
If they stop
If they go on as before
If they run it 24/7
already passed
never, the gap stays
never, the gap grows
pace unknown
One game counts 24 hours a day at most. So nobody who runs it around the clock can be caught.
The pace is known once you type in their hours again a day later, or with a public Steam profile.
The program stops this game at {hours}, your target playtime. Raise the target, or it never gets there.
Nobody to catch yet. Look up the hours in the ranking and type them in above.
Read profiles again
Asking Steam …
Open the ranking on steamladder.com
Open the Steam profile
Steam needs your API key for this. You enter it in the settings.
Steam knows no such profile.
This profile hides its playtime.
This player does not have the game.
Steam does not answer right now.
Not understood: {text}
Their hours a day (empty = automatic)
typed in
measured
last two weeks
So many hours ahead count as passed
Order
most hours first
passed soonest first
Read public profiles again after … hours (0 = only with the button)
Show these cases
""",
    "de": """
Aufholrechner
Wann überholst du jemanden in der Spielzeit-Rangliste eines Spiels? Trag seine Stunden ein oder füg den Link zu seinem Steam-Profil ein.
In der Rangliste aufholen …
Spiel suchen
Meine Stunden: {hours}, {day} am Tag
Meine Stunden am Tag
rund um die Uhr
wie in den letzten zwei Wochen
eigene Zahl
17268 oder Platz 1 = 17268 oder ein Link zum Steam-Profil, mehrere mit ;
Spieler
Abstand
Stunden am Tag
Wenn er aufhört
Wenn er so weitermacht
Wenn er 24/7 läuft
schon überholt
nie, der Abstand bleibt
nie, der Abstand wächst
Tempo unbekannt
Ein Spiel zählt höchstens 24 Stunden am Tag. Wer rund um die Uhr läuft, ist darum nicht einzuholen.
Das Tempo steht fest, sobald du seine Stunden einen Tag später noch einmal einträgst, oder mit einem öffentlichen Steam-Profil.
Das Programm stoppt dieses Spiel bei {hours}, deiner Ziel-Spielzeit. Erhöh das Ziel, sonst kommt es nie an.
Noch niemand zum Einholen. Schau die Stunden in der Rangliste nach und trag sie oben ein.
Profile neu lesen
Frage Steam …
Rangliste auf steamladder.com öffnen
Steam-Profil öffnen
Dafür braucht Steam deinen API-Schlüssel. Du trägst ihn in den Einstellungen ein.
Dieses Profil kennt Steam nicht.
Dieses Profil verbirgt seine Spielzeit.
Dieser Spieler hat das Spiel nicht.
Steam antwortet gerade nicht.
Nicht verstanden: {text}
Stunden am Tag (leer = automatisch)
eingetragen
gemessen
letzte zwei Wochen
So viele Stunden Vorsprung gelten als überholt
Reihenfolge
meiste Stunden zuerst
am schnellsten überholt zuerst
Öffentliche Profile neu lesen nach … Stunden (0 = nur mit dem Knopf)
Diese Fälle zeigen
""",
    "fr": """
Calculateur de rattrapage
Quand dépasserez-vous quelqu'un au classement du temps de jeu d'un jeu ? Saisissez ses heures ou collez le lien de son profil Steam.
Rattraper au classement …
Chercher un jeu
Mes heures : {hours}, {day} par jour
Mes heures par jour
24 heures sur 24
comme ces deux dernières semaines
nombre personnel
17268 ou Place 1 = 17268 ou un lien vers un profil Steam, séparés par ;
Joueur
Écart
Ses heures par jour
S'il s'arrête
S'il continue ainsi
S'il tourne 24 h/24
déjà dépassé
jamais, l'écart reste
jamais, l'écart grandit
rythme inconnu
Un jeu compte au plus 24 heures par jour. Celui qui le fait tourner sans arrêt ne peut donc pas être rattrapé.
Le rythme est connu dès que vous saisissez à nouveau ses heures un jour plus tard, ou avec un profil Steam public.
Le programme arrête ce jeu à {hours}, votre temps de jeu cible. Augmentez la cible, sinon il n'y arrivera jamais.
Personne à rattraper pour l'instant. Cherchez les heures dans le classement et saisissez-les ci-dessus.
Relire les profils
Question à Steam …
Ouvrir le classement sur steamladder.com
Ouvrir le profil Steam
Steam a besoin de votre clé API. Vous la saisissez dans les paramètres.
Steam ne connaît pas ce profil.
Ce profil masque son temps de jeu.
Ce joueur n'a pas le jeu.
Steam ne répond pas pour le moment.
Non compris : {text}
Ses heures par jour (vide = automatique)
saisi
mesuré
deux dernières semaines
Nombre d'heures d'avance pour compter comme dépassé
Ordre
le plus d'heures d'abord
dépassé le plus tôt d'abord
Relire les profils publics après … heures (0 = seulement avec le bouton)
Afficher ces cas
""",
    "es": """
Calculadora de alcance
¿Cuándo superas a alguien en la clasificación de tiempo de un juego? Escribe sus horas o pega el enlace a su perfil de Steam.
Alcanzar en la clasificación …
Buscar un juego
Mis horas: {hours}, {day} al día
Mis horas al día
las 24 horas
como en las últimas dos semanas
número propio
17268 o Puesto 1 = 17268 o un enlace a un perfil de Steam, varios con ;
Jugador
Distancia
Sus horas al día
Si se detiene
Si sigue igual
Si juega las 24 horas
ya superado
nunca, distancia igual
nunca, la distancia crece
ritmo desconocido
Un juego cuenta como máximo 24 horas al día. Por eso no se puede alcanzar a quien lo tiene en marcha todo el día.
El ritmo se conoce cuando vuelves a escribir sus horas un día después, o con un perfil de Steam público.
El programa detiene este juego a las {hours}, tu tiempo objetivo. Sube el objetivo o nunca llegará.
Todavía no hay nadie a quien alcanzar. Busca las horas en la clasificación y escríbelas arriba.
Leer los perfiles de nuevo
Preguntando a Steam …
Abrir la clasificación en steamladder.com
Abrir el perfil de Steam
Steam necesita tu clave de API para esto. Se escribe en los ajustes.
Steam no conoce ese perfil.
Este perfil oculta su tiempo de juego.
Este jugador no tiene el juego.
Steam no responde ahora mismo.
No entendido: {text}
Sus horas al día (vacío = automático)
escrito
medido
últimas dos semanas
Horas de ventaja que cuentan como superado
Orden
más horas primero
antes superado primero
Volver a leer los perfiles públicos tras … horas (0 = solo con el botón)
Mostrar estos casos
""",
    "it": """
Calcolatore di rimonta
Quando superi qualcuno nella classifica delle ore di un gioco? Scrivi le sue ore o incolla il link al suo profilo Steam.
Rimonta in classifica …
Cerca un gioco
Le mie ore: {hours}, {day} al giorno
Le mie ore al giorno
24 ore su 24
come nelle ultime due settimane
numero personale
17268 o Posto 1 = 17268 o un link a un profilo Steam, più voci con ;
Giocatore
Distacco
Le sue ore al giorno
Se si ferma
Se continua così
Se gioca 24 ore su 24
già superato
mai, il distacco resta
mai, il distacco cresce
ritmo sconosciuto
Un gioco conta al massimo 24 ore al giorno. Chi lo tiene acceso senza sosta non si può quindi raggiungere.
Il ritmo è noto quando scrivi di nuovo le sue ore un giorno dopo, oppure con un profilo Steam pubblico.
Il programma ferma questo gioco a {hours}, il tuo tempo obiettivo. Alza l'obiettivo, altrimenti non ci arriverà mai.
Ancora nessuno da raggiungere. Cerca le ore nella classifica e scrivile qui sopra.
Rileggi i profili
Chiedo a Steam …
Apri la classifica su steamladder.com
Apri il profilo Steam
Per questo Steam vuole la tua chiave API. Si inserisce nelle impostazioni.
Steam non conosce questo profilo.
Questo profilo nasconde le ore di gioco.
Questo giocatore non ha il gioco.
Steam al momento non risponde.
Non capito: {text}
Le sue ore al giorno (vuoto = automatico)
inserito
misurato
ultime due settimane
Ore di vantaggio che valgono come sorpasso
Ordine
prima chi ha più ore
prima chi superi prima
Rileggi i profili pubblici dopo … ore (0 = solo con il pulsante)
Mostra questi casi
""",
    "pt-BR": """
Calculadora de ultrapassagem
Quando você passa alguém no ranking de horas de um jogo? Digite as horas dessa pessoa ou cole o link do perfil Steam.
Alcançar no ranking …
Procurar um jogo
Minhas horas: {hours}, {day} por dia
Minhas horas por dia
24 horas por dia
como nas últimas duas semanas
número próprio
17268 ou Lugar 1 = 17268 ou um link de perfil Steam, vários com ;
Jogador
Diferença
Horas dele por dia
Se ele parar
Se continuar assim
Se jogar 24 h por dia
já ultrapassado
nunca, diferença igual
nunca, a diferença cresce
ritmo desconhecido
Um jogo conta no máximo 24 horas por dia. Por isso não dá para alcançar quem o deixa rodando o tempo todo.
O ritmo fica conhecido quando você digita as horas de novo um dia depois, ou com um perfil Steam público.
O programa para este jogo em {hours}, seu tempo alvo. Aumente o alvo, senão ele nunca chega lá.
Ninguém para alcançar ainda. Veja as horas no ranking e digite acima.
Ler os perfis de novo
Perguntando à Steam …
Abrir o ranking em steamladder.com
Abrir o perfil Steam
A Steam precisa da sua chave de API para isso. Ela é digitada nas configurações.
A Steam não conhece esse perfil.
Este perfil esconde o tempo de jogo.
Este jogador não tem o jogo.
A Steam não está respondendo agora.
Não entendido: {text}
Horas dele por dia (vazio = automático)
digitado
medido
últimas duas semanas
Horas de vantagem que contam como ultrapassado
Ordem
mais horas primeiro
ultrapassado antes primeiro
Ler os perfis públicos de novo após … horas (0 = só com o botão)
Mostrar estes casos
""",
    "nl": """
Inhaalcalculator
Wanneer haal je iemand in op de speeltijdranglijst van een game? Vul de uren in of plak de link naar het Steam-profiel.
Inhalen op de ranglijst …
Game zoeken
Mijn uren: {hours}, {day} per dag
Mijn uren per dag
de klok rond
zoals in de laatste twee weken
eigen getal
17268 of Plaats 1 = 17268 of een link naar een Steam-profiel, meerdere met ;
Speler
Verschil
Uren per dag
Als hij stopt
Als hij zo doorgaat
Als hij 24/7 draait
al ingehaald
nooit, het verschil blijft
nooit, het verschil groeit
tempo onbekend
Een game telt hoogstens 24 uur per dag. Wie de klok rond draait, is dus niet in te halen.
Het tempo is bekend zodra je de uren een dag later opnieuw invult, of met een openbaar Steam-profiel.
Het programma stopt deze game bij {hours}, je doelspeeltijd. Verhoog het doel, anders komt het er nooit.
Nog niemand om in te halen. Zoek de uren op in de ranglijst en vul ze hierboven in.
Profielen opnieuw lezen
Steam wordt gevraagd …
Ranglijst op steamladder.com openen
Steam-profiel openen
Hiervoor heeft Steam je API-sleutel nodig. Die vul je in bij de instellingen.
Steam kent dit profiel niet.
Dit profiel verbergt de speeltijd.
Deze speler heeft de game niet.
Steam antwoordt nu niet.
Niet begrepen: {text}
Uren per dag (leeg = automatisch)
ingevuld
gemeten
laatste twee weken
Zoveel uren voorsprong gelden als ingehaald
Volgorde
meeste uren eerst
snelst ingehaald eerst
Openbare profielen opnieuw lezen na … uur (0 = alleen met de knop)
Deze gevallen tonen
""",
    "pl": """
Kalkulator pościgu
Kiedy wyprzedzisz kogoś w rankingu czasu gry? Wpisz godziny tej osoby albo wklej link do jej profilu Steam.
Dogoń w rankingu …
Szukaj gry
Moje godziny: {hours}, {day} dziennie
Moje godziny dziennie
całą dobę
jak w ostatnich dwóch tygodniach
własna liczba
17268 albo Miejsce 1 = 17268 albo link do profilu Steam, kilka po ;
Gracz
Różnica
Godziny dziennie
Jeśli przestanie
Jeśli gra jak dotąd
Jeśli gra całą dobę
już wyprzedzony
nigdy, różnica zostaje
nigdy, różnica rośnie
tempo nieznane
Jedna gra liczy najwyżej 24 godziny na dobę. Kogoś, kto gra całą dobę, nie da się więc dogonić.
Tempo będzie znane, gdy wpiszesz te godziny ponownie dzień później, albo przy publicznym profilu Steam.
Program zatrzyma tę grę przy {hours}, czyli przy twoim docelowym czasie. Zwiększ cel, inaczej nigdy tam nie dojdzie.
Nie ma jeszcze kogo gonić. Sprawdź godziny w rankingu i wpisz je powyżej.
Odczytaj profile ponownie
Pytam Steam …
Otwórz ranking na steamladder.com
Otwórz profil Steam
Steam wymaga do tego twojego klucza API. Wpisujesz go w ustawieniach.
Steam nie zna takiego profilu.
Ten profil ukrywa czas gry.
Ten gracz nie ma tej gry.
Steam teraz nie odpowiada.
Nie rozumiem: {text}
Godziny dziennie (puste = automatycznie)
wpisane
zmierzone
ostatnie dwa tygodnie
Tyle godzin przewagi liczy się jako wyprzedzenie
Kolejność
najpierw najwięcej godzin
najpierw najszybciej wyprzedzeni
Czytaj publiczne profile ponownie po … godzinach (0 = tylko przyciskiem)
Pokaż te przypadki
""",
    "ru": """
Калькулятор погони
Когда вы обгоните кого-то в рейтинге времени одной игры? Введите его часы или вставьте ссылку на профиль Steam.
Догнать в рейтинге …
Найти игру
Мои часы: {hours}, {day} в день
Мои часы в день
круглосуточно
как в последние две недели
своё число
17268 или Место 1 = 17268 или ссылка на профиль Steam, несколько через ;
Игрок
Разрыв
Часов в день
Если остановится
Если продолжит так же
Если играет 24/7
уже позади
никогда, разрыв тот же
никогда, разрыв растёт
темп неизвестен
Одна игра засчитывает не больше 24 часов в день. Поэтому того, кто играет круглосуточно, догнать нельзя.
Темп станет известен, когда вы введёте часы ещё раз через день, или по открытому профилю Steam.
Программа остановит эту игру на {hours}, это ваше целевое время. Увеличьте цель, иначе она не дойдёт.
Пока некого догонять. Посмотрите часы в рейтинге и введите их выше.
Прочитать профили заново
Спрашиваю Steam …
Открыть рейтинг на steamladder.com
Открыть профиль Steam
Для этого Steam нужен ваш ключ API. Он вводится в настройках.
Steam не знает такого профиля.
Этот профиль скрывает время в игре.
У этого игрока нет этой игры.
Steam сейчас не отвечает.
Не понято: {text}
Часов в день (пусто = автоматически)
введено
измерено
последние две недели
Сколько часов преимущества считать обгоном
Порядок
сначала больше часов
сначала кого обгоните раньше
Читать открытые профили заново через … часов (0 = только кнопкой)
Показывать эти случаи
""",
    "uk": """
Калькулятор погоні
Коли ви обженете когось у рейтингу часу однієї гри? Введіть його години або вставте посилання на профіль Steam.
Наздогнати в рейтингу …
Знайти гру
Мої години: {hours}, {day} на день
Мої години на день
цілодобово
як в останні два тижні
власне число
17268 або Місце 1 = 17268 або посилання на профіль Steam, кілька через ;
Гравець
Розрив
Годин на день
Якщо зупиниться
Якщо гратиме так само
Якщо грає цілодобово
уже позаду
ніколи, розрив лишиться
ніколи, розрив зростає
темп невідомий
Одна гра зараховує щонайбільше 24 години на день. Тому того, хто грає цілодобово, не наздогнати.
Темп стане відомим, коли ви введете години ще раз за день, або з відкритого профілю Steam.
Програма зупинить цю гру на {hours}, це ваш цільовий час. Збільште ціль, інакше вона не дійде.
Поки нема кого наздоганяти. Подивіться години в рейтингу та введіть їх вище.
Прочитати профілі знову
Питаю Steam …
Відкрити рейтинг на steamladder.com
Відкрити профіль Steam
Для цього Steam потрібен ваш ключ API. Його вводять у налаштуваннях.
Steam не знає такого профілю.
Цей профіль приховує час у грі.
Цей гравець не має цієї гри.
Steam зараз не відповідає.
Не зрозуміло: {text}
Годин на день (порожньо = автоматично)
введено
виміряно
останні два тижні
Скільки годин переваги вважати обгоном
Порядок
спершу найбільше годин
спершу кого обженете раніше
Читати відкриті профілі знову через … годин (0 = лише кнопкою)
Показувати ці випадки
""",
    "tr": """
Yakalama hesaplayıcısı
Bir oyunun süre sıralamasında birini ne zaman geçersiniz? Saatlerini yazın veya Steam profilinin bağlantısını yapıştırın.
Sıralamada yakala …
Oyun ara
Saatlerim: {hours}, günde {day}
Günlük saatlerim
gece gündüz
son iki haftadaki gibi
kendi sayım
17268 veya Sıra 1 = 17268 veya bir Steam profil bağlantısı, birden fazlası ; ile
Oyuncu
Fark
Günlük saati
Durursa
Böyle devam ederse
7/24 çalıştırırsa
zaten geçildi
asla, fark aynı kalır
asla, fark büyür
hız bilinmiyor
Bir oyun günde en fazla 24 saat sayılır. Bu yüzden gece gündüz çalıştıran biri yakalanamaz.
Saatleri bir gün sonra yeniden yazdığınızda veya herkese açık bir Steam profiliyle hız belli olur.
Program bu oyunu {hours} olunca, yani hedef sürenizde durdurur. Hedefi yükseltin, yoksa oraya hiç varmaz.
Henüz yakalanacak kimse yok. Sıralamadaki saatlere bakın ve yukarıya yazın.
Profilleri yeniden oku
Steam'e soruluyor …
Sıralamayı steamladder.com'da aç
Steam profilini aç
Steam bunun için API anahtarınızı ister. Anahtarı ayarlara yazarsınız.
Steam böyle bir profil bilmiyor.
Bu profil oyun süresini gizliyor.
Bu oyuncuda oyun yok.
Steam şu anda yanıt vermiyor.
Anlaşılmadı: {text}
Günlük saati (boş = otomatik)
yazıldı
ölçüldü
son iki hafta
Geçilmiş sayılmak için gereken fark (saat)
Sıra
önce en çok saat
önce en erken geçilecek
Herkese açık profilleri … saat sonra yeniden oku (0 = yalnızca düğmeyle)
Bu durumları göster
""",
    "ja": """
追い越し計算機
ゲームのプレイ時間ランキングで、いつ相手を追い越せる？相手の時間を入力するか、Steam プロフィールのリンクを貼り付けてください。
ランキングで追い越す …
ゲームを探す
自分の時間: {hours}、1日 {day}
自分の1日の時間
24時間つけっぱなし
直近2週間と同じ
自分で入力
17268 または 1位 = 17268 または Steam プロフィールのリンク、複数は ; で区切る
プレイヤー
差
相手の1日の時間
相手がやめたら
相手が今のペースなら
相手が24時間なら
追い越し済み
不可能、差は変わらない
不可能、差が広がる
ペース不明
1つのゲームで数えられるのは1日最大24時間です。そのため、24時間つけっぱなしの相手には追いつけません。
1日以上あけて相手の時間をもう一度入力するか、公開 Steam プロフィールがあればペースがわかります。
このゲームは目標プレイ時間の {hours} で止まります。目標を上げないと、いつまでも届きません。
まだ追いかける相手がいません。ランキングで時間を調べて、上に入力してください。
プロフィールを読み直す
Steam に問い合わせ中 …
steamladder.com でランキングを開く
Steam プロフィールを開く
これには Steam の API キーが必要です。設定で入力します。
そのプロフィールは Steam にありません。
このプロフィールはプレイ時間を隠しています。
このプレイヤーはゲームを持っていません。
Steam が今は応答しません。
読み取れません: {text}
相手の1日の時間（空欄 = 自動）
入力値
測定値
直近2週間
何時間上回ったら追い越しとするか
並び順
時間が多い順
早く追い越せる順
公開プロフィールを … 時間後に読み直す（0 = ボタンのみ）
表示するケース
""",
    "zh-CN": """
追赶计算器
在某款游戏的时长排行榜上，您何时能超过某人？输入对方的小时数，或粘贴其 Steam 个人资料链接。
在排行榜上追赶 …
查找游戏
我的时长：{hours}，每天 {day}
我每天的小时数
全天不停
与最近两周相同
自定数值
17268 或 第1名 = 17268 或 Steam 个人资料链接，多个用 ; 分隔
玩家
差距
对方每天的小时数
如果对方停下
如果对方照旧
如果对方全天运行
已经超过
永远不能，差距不变
永远不能，差距扩大
速度未知
一款游戏每天最多计 24 小时，所以全天不停运行的人是追不上的。
隔一天再次输入对方的小时数，或使用公开的 Steam 个人资料，即可得知速度。
程序会在 {hours}（您的目标时长）停止这款游戏。请提高目标，否则永远到不了。
还没有要追赶的人。请在排行榜上查看小时数并在上方输入。
重新读取个人资料
正在询问 Steam …
在 steamladder.com 打开排行榜
打开 Steam 个人资料
为此 Steam 需要您的 API 密钥，请在设置中输入。
Steam 上没有这个个人资料。
该个人资料隐藏了游戏时长。
该玩家没有这款游戏。
Steam 目前没有回应。
无法识别：{text}
对方每天的小时数（留空 = 自动）
手动输入
测得
最近两周
领先多少小时算超过
排序
时长最多的在前
最快超过的在前
… 小时后重新读取公开的个人资料（0 = 仅用按钮）
显示这些情况
""",
    "zh-TW": """
追趕計算器
在某款遊戲的時數排行榜上，您何時能超過某人？輸入對方的時數，或貼上其 Steam 個人檔案連結。
在排行榜上追趕 …
尋找遊戲
我的時數：{hours}，每天 {day}
我每天的時數
全天不停
與最近兩週相同
自訂數值
17268 或 第1名 = 17268 或 Steam 個人檔案連結，多個用 ; 分隔
玩家
差距
對方每天的時數
如果對方停下
如果對方照舊
如果對方全天執行
已經超過
永遠不能，差距不變
永遠不能，差距擴大
速度未知
一款遊戲每天最多計 24 小時，所以全天不停執行的人是追不上的。
隔一天再次輸入對方的時數，或使用公開的 Steam 個人檔案，即可得知速度。
程式會在 {hours}（您的目標時數）停止這款遊戲。請提高目標，否則永遠到不了。
還沒有要追趕的人。請在排行榜上查看時數並在上方輸入。
重新讀取個人檔案
正在詢問 Steam …
在 steamladder.com 開啟排行榜
開啟 Steam 個人檔案
為此 Steam 需要您的 API 金鑰，請在設定中輸入。
Steam 上沒有這個個人檔案。
該個人檔案隱藏了遊戲時數。
該玩家沒有這款遊戲。
Steam 目前沒有回應。
無法辨識：{text}
對方每天的時數（留空 = 自動）
手動輸入
測得
最近兩週
領先多少小時算超過
排序
時數最多的在前
最快超過的在前
… 小時後重新讀取公開的個人檔案（0 = 僅用按鈕）
顯示這些情況
""",
    "ko": """
따라잡기 계산기
한 게임의 플레이 시간 순위에서 언제 누군가를 앞지를까요? 상대의 시간을 입력하거나 Steam 프로필 링크를 붙여 넣으세요.
순위에서 따라잡기 …
게임 찾기
내 시간: {hours}, 하루 {day}
나의 하루 시간
24시간 내내
최근 2주와 같이
직접 입력
17268 또는 1위 = 17268 또는 Steam 프로필 링크, 여러 개는 ; 로 구분
플레이어
차이
상대의 하루 시간
상대가 멈추면
상대가 지금처럼 하면
상대가 24시간 내내 하면
이미 앞지름
불가능, 차이가 그대로
불가능, 차이가 커짐
속도 알 수 없음
한 게임은 하루 최대 24시간까지만 계산됩니다. 그래서 24시간 내내 켜 두는 사람은 따라잡을 수 없습니다.
하루 뒤에 상대의 시간을 다시 입력하거나 공개 Steam 프로필이 있으면 속도를 알 수 있습니다.
프로그램은 목표 플레이 시간인 {hours}에서 이 게임을 멈춥니다. 목표를 올리지 않으면 도달하지 못합니다.
아직 따라잡을 사람이 없습니다. 순위에서 시간을 찾아 위에 입력하세요.
프로필 다시 읽기
Steam에 묻는 중 …
steamladder.com에서 순위 열기
Steam 프로필 열기
이 기능에는 Steam API 키가 필요합니다. 설정에서 입력하세요.
Steam에 없는 프로필입니다.
이 프로필은 플레이 시간을 숨기고 있습니다.
이 플레이어는 게임이 없습니다.
Steam이 지금 응답하지 않습니다.
이해하지 못함: {text}
상대의 하루 시간 (비움 = 자동)
직접 입력
측정값
최근 2주
몇 시간 앞서야 앞지른 것으로 볼지
정렬
시간이 많은 순
빨리 앞지르는 순
공개 프로필을 … 시간 뒤 다시 읽기 (0 = 버튼으로만)
표시할 경우
""",
    "ar": """
حاسبة اللحاق
متى تتجاوز لاعبًا في ترتيب وقت اللعب للعبة واحدة؟ اكتب ساعاته أو الصق رابط ملفه على Steam.
اللحاق في الترتيب …
ابحث عن لعبة
ساعاتي: {hours}، {day} في اليوم
ساعاتي في اليوم
على مدار الساعة
كما في آخر أسبوعين
رقم خاص
17268 أو المركز 1 = 17268 أو رابط ملف Steam، وعدة مدخلات مع ;
اللاعب
الفارق
ساعاته في اليوم
إذا توقف
إذا استمر كما هو
إذا لعب على مدار الساعة
تم تجاوزه
أبدًا، يبقى الفارق
أبدًا، يكبر الفارق
السرعة غير معروفة
تُحتسب للعبة 24 ساعة في اليوم على الأكثر، لذلك لا يمكن اللحاق بمن يشغّلها على مدار الساعة.
تُعرف السرعة عندما تكتب ساعاته مرة أخرى بعد يوم، أو من ملف Steam عام.
يوقف البرنامج هذه اللعبة عند {hours}، وهو وقت اللعب المستهدف. ارفع الهدف وإلا فلن تصل أبدًا.
لا أحد للحاق به بعد. ابحث عن الساعات في الترتيب واكتبها في الأعلى.
قراءة الملفات من جديد
جارٍ سؤال Steam …
فتح الترتيب على steamladder.com
فتح ملف Steam
يحتاج Steam إلى مفتاح API الخاص بك. تكتبه في الإعدادات.
لا يعرف Steam هذا الملف.
هذا الملف يخفي وقت اللعب.
هذا اللاعب لا يملك اللعبة.
لا يستجيب Steam الآن.
غير مفهوم: {text}
ساعاته في اليوم (فارغ = تلقائي)
مكتوب
مقاس
آخر أسبوعين
عدد ساعات التقدم التي تُعد تجاوزًا
الترتيب
الأكثر ساعات أولًا
الأسرع تجاوزًا أولًا
قراءة الملفات العامة من جديد بعد … ساعة (0 = بالزر فقط)
عرض هذه الحالات
""",
    "hi": """
पीछा कैलकुलेटर
किसी गेम की समय रैंकिंग में आप किसी को कब पीछे छोड़ेंगे? उसके घंटे लिखें या उसकी Steam प्रोफ़ाइल का लिंक चिपकाएँ।
रैंकिंग में पीछा करें …
गेम खोजें
मेरे घंटे: {hours}, रोज़ {day}
मेरे रोज़ के घंटे
चौबीसों घंटे
पिछले दो हफ़्तों जैसा
अपनी संख्या
17268 या स्थान 1 = 17268 या Steam प्रोफ़ाइल का लिंक, कई हों तो ; से अलग करें
खिलाड़ी
अंतर
उसके रोज़ के घंटे
अगर वह रुक जाए
अगर वह ऐसे ही चले
अगर वह चौबीसों घंटे चलाए
पहले ही पीछे छोड़ा
कभी नहीं, अंतर बना रहेगा
कभी नहीं, अंतर बढ़ेगा
रफ़्तार पता नहीं
एक गेम दिन में ज़्यादा से ज़्यादा 24 घंटे गिनता है। इसलिए चौबीसों घंटे चलाने वाले को पकड़ा नहीं जा सकता।
एक दिन बाद उसके घंटे फिर लिखने पर, या सार्वजनिक Steam प्रोफ़ाइल से रफ़्तार पता चलती है।
प्रोग्राम इस गेम को {hours} पर, यानी आपके लक्ष्य समय पर रोक देता है। लक्ष्य बढ़ाएँ, वरना यह वहाँ कभी नहीं पहुँचेगा।
अभी पीछा करने के लिए कोई नहीं है। रैंकिंग में घंटे देखें और ऊपर लिखें।
प्रोफ़ाइलें फिर पढ़ें
Steam से पूछा जा रहा है …
steamladder.com पर रैंकिंग खोलें
Steam प्रोफ़ाइल खोलें
इसके लिए Steam को आपकी API कुंजी चाहिए। उसे सेटिंग्स में लिखें।
Steam ऐसी कोई प्रोफ़ाइल नहीं जानता।
यह प्रोफ़ाइल अपना खेल समय छिपाती है।
इस खिलाड़ी के पास यह गेम नहीं है।
Steam अभी जवाब नहीं दे रहा।
समझ नहीं आया: {text}
उसके रोज़ के घंटे (खाली = अपने आप)
लिखा हुआ
मापा हुआ
पिछले दो हफ़्ते
इतने घंटे आगे होना पीछे छोड़ना माना जाए
क्रम
ज़्यादा घंटे पहले
जल्दी पीछे छूटने वाले पहले
सार्वजनिक प्रोफ़ाइलें … घंटे बाद फिर पढ़ें (0 = केवल बटन से)
ये स्थितियाँ दिखाएँ
""",
}

TEXTS = {lang: dict(zip(KEYS, text.strip().split("\n"), strict=True)) for lang, text in _LINES.items()}
