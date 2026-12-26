"""Texts of the views of the total in the rank hunter (v4.8.7, "counts for Steam" since v5.1.1, decimals since v5.1.4, days since v5.2.2) in all 17 languages, merged into
:data:`i18n.TEXTS`. One text per line, in the order of :data:`KEYS`.
"""
from __future__ import annotations

KEYS = """
rank_view rank_view_all rank_view_paid rank_table rank_paid_unsold
rk_col_hours rk_col_games rk_col_running rk_col_pace
rk_no_prices rk_note_unasked rk_note_unsold
rank_view_known rk_not_checked rk_note_learning rk_note_unchecked
rank_decimals rk_decimals_hint rank_split rank_live_rate
rk_day rk_days rk_total_days rank_days rank_days_total rank_days_split rank_days_off
rank_far_goal rk_far_hint
""".split()

_LINES = {
    "en": """
Countdown and goals for
Everything
Paid games only
Show the table "everything / paid games only"
Count games that are no longer sold as paid
Hours
Games
Running now
Per day
No prices yet. Click "Load prices" at the top of this page.
{n} games have no price yet and do not count as paid. "Load prices" fetches them.
{n} games with {hours} are no longer sold, so they have no price and do not count as paid. You can change that in the settings.
Steam counts
Not checked yet which games count for Steam. The profile check does that bit by bit (Settings, "Achievements").
{n} games with {hours} are missing from "Steam counts": Steam is still learning about them.
{n} games have not been checked yet and count for now.
Decimals of the total playtime
For the big number on the statistics page and in the phone app; small cards stay short. Steam itself only counts minutes, the program counts everything finer live. Its clock ends at nanoseconds: ps, fs and as below that are pure show.
From 4 decimals on, split into hours, minutes, seconds, milliseconds and so on
Updates per second while split
1 day
{n} days
= {time} in total
Convert the total playtime to days below it
Days with a decimal (730.4 days)
Days, hours, minutes and seconds
Off
Second goal beside it, in hours
A far goal with a countdown of its own, next to the one of the next step. 0 turns it off; once reached it disappears.
""",
    "de": """
Countdown und Etappen für
Gesamt
Nur bezahlte Spiele
Tabelle „Gesamt / nur bezahlte Spiele“ zeigen
Nicht mehr verkaufte Spiele als bezahlt zählen
Stunden
Spiele
Läuft gerade
Pro Tag
Noch keine Preise da. Klick oben auf der Seite auf „Preise laden“.
{n} Spiele haben noch keinen Preis und zählen nicht als bezahlt. „Preise laden“ holt sie nach.
{n} Spiele mit {hours} werden nicht mehr verkauft, haben darum keinen Preis und zählen nicht als bezahlt. In den Einstellungen kannst du das ändern.
Zählt für Steam
Noch nicht geprüft, welche Spiele für Steam zählen. Das erledigt die Profil-Prüfung nach und nach (Einstellungen, „Achievements“).
{n} Spiele mit {hours} fehlen bei „Zählt für Steam“: Steam lernt sie noch kennen.
{n} Spiele sind noch nicht geprüft und zählen vorerst mit.
Nachkommastellen der Gesamtspielzeit
Für die große Zahl auf der Statistikseite und in der Handy-App; kleine Kacheln bleiben kurz. Steam selbst zählt nur Minuten, alles Feinere zählt das Programm live hoch. Seine Uhr endet bei Nanosekunden: ps, fs und as darunter sind reine Show.
Ab 4 Stellen in Stunden, Minuten, Sekunden, Millisekunden usw. aufteilen
Aktualisierungen pro Sekunde, wenn aufgeteilt
1 Tag
{n} Tage
= insgesamt {time}
Gesamtspielzeit darunter in Tage umrechnen
Tage mit Nachkommastelle (730,4 Tage)
Tage, Stunden, Minuten und Sekunden
Aus
Zweites Ziel daneben, in Stunden
Ein fernes Ziel mit eigenem Countdown, neben dem der nächsten Etappe. 0 schaltet es aus; ist es erreicht, verschwindet es.
""",
    "fr": """
Compte à rebours et objectifs pour
Tout
Jeux payants uniquement
Afficher le tableau « tout / jeux payants uniquement »
Compter comme payants les jeux qui ne sont plus vendus
Heures
Jeux
En cours
Par jour
Pas encore de prix. Cliquez sur « Charger les prix » en haut de cette page.
{n} jeux n'ont pas encore de prix et ne comptent pas comme payants. « Charger les prix » les récupère.
{n} jeux avec {hours} ne sont plus vendus : ils n'ont pas de prix et ne comptent pas comme payants. Vous pouvez changer cela dans les paramètres.
Compte pour Steam
Pas encore vérifié quels jeux comptent pour Steam. La vérification du profil s'en charge petit à petit (Paramètres, « Succès »).
{n} jeux avec {hours} manquent dans « Compte pour Steam » : Steam apprend encore à les connaître.
{n} jeux n'ont pas encore été vérifiés et comptent pour l'instant.
Décimales du temps de jeu total
Pour le grand nombre de la page des statistiques et dans l'app mobile ; les petites cartes restent courtes. Steam ne compte que les minutes, le programme compte en direct tout ce qui est plus fin. Son horloge s'arrête aux nanosecondes : ps, fs et as ne sont que du spectacle.
À partir de 4 décimales, répartir en heures, minutes, secondes, millisecondes, etc.
Mises à jour par seconde une fois réparti
1 jour
{n} jours
= {time} au total
Convertir en dessous le temps de jeu total en jours
Jours avec une décimale (730,4 jours)
Jours, heures, minutes et secondes
Désactivé
Deuxième objectif à côté, en heures
Un objectif lointain avec son propre compte à rebours, à côté de celui de la prochaine étape. 0 le désactive ; une fois atteint, il disparaît.
""",
    "es": """
Cuenta atrás y metas para
Todo
Solo juegos de pago
Mostrar la tabla «todo / solo juegos de pago»
Contar como de pago los juegos que ya no se venden
Horas
Juegos
En marcha
Por día
Aún no hay precios. Haz clic en «Cargar precios» arriba en esta página.
{n} juegos aún no tienen precio y no cuentan como de pago. «Cargar precios» los obtiene.
{n} juegos con {hours} ya no se venden, así que no tienen precio y no cuentan como de pago. Puedes cambiarlo en los ajustes.
Cuenta para Steam
Aún no se ha comprobado qué juegos cuentan para Steam. La comprobación del perfil lo hace poco a poco (Ajustes, «Logros»).
{n} juegos con {hours} faltan en «Cuenta para Steam»: Steam aún los está conociendo.
{n} juegos aún no se han comprobado y de momento cuentan.
Decimales del tiempo de juego total
Para el número grande de la página de estadísticas y de la app móvil; las tarjetas pequeñas siguen siendo breves. Steam solo cuenta minutos y el programa cuenta en directo todo lo más fino. Su reloj termina en los nanosegundos: ps, fs y as son puro espectáculo.
A partir de 4 decimales, dividir en horas, minutos, segundos, milisegundos, etc.
Actualizaciones por segundo si está dividido
1 día
{n} días
= {time} en total
Convertir debajo el tiempo de juego total en días
Días con un decimal (730,4 días)
Días, horas, minutos y segundos
Desactivado
Segundo objetivo al lado, en horas
Un objetivo lejano con su propia cuenta atrás, junto a la de la próxima etapa. 0 lo desactiva; al alcanzarlo, desaparece.
""",
    "it": """
Conto alla rovescia e traguardi per
Tutto
Solo giochi a pagamento
Mostra la tabella «tutto / solo giochi a pagamento»
Conta come a pagamento i giochi non più in vendita
Ore
Giochi
In corso
Al giorno
Ancora nessun prezzo. Fai clic su «Carica prezzi» in alto in questa pagina.
{n} giochi non hanno ancora un prezzo e non contano come a pagamento. «Carica prezzi» li recupera.
{n} giochi con {hours} non sono più in vendita, quindi non hanno prezzo e non contano come a pagamento. Puoi cambiarlo nelle impostazioni.
Conta per Steam
Non è ancora stato verificato quali giochi contano per Steam. Ci pensa poco a poco la verifica del profilo (Impostazioni, «Obiettivi»).
{n} giochi con {hours} mancano in «Conta per Steam»: Steam sta ancora imparando a conoscerli.
{n} giochi non sono ancora stati verificati e per ora contano.
Decimali del tempo di gioco totale
Per il numero grande nella pagina delle statistiche e nell'app per telefono; le schede piccole restano brevi. Steam conta solo i minuti, il programma conta dal vivo tutto ciò che è più fine. Il suo orologio si ferma ai nanosecondi: ps, fs e as sono puro spettacolo.
Da 4 decimali in poi, dividere in ore, minuti, secondi, millisecondi e così via
Aggiornamenti al secondo quando è diviso
1 giorno
{n} giorni
= {time} in totale
Convertire sotto il tempo di gioco totale in giorni
Giorni con un decimale (730,4 giorni)
Giorni, ore, minuti e secondi
Disattivato
Secondo obiettivo accanto, in ore
Un obiettivo lontano con un proprio conto alla rovescia, accanto a quello della prossima tappa. 0 lo disattiva; una volta raggiunto, sparisce.
""",
    "pt-BR": """
Contagem regressiva e metas para
Tudo
Só jogos pagos
Mostrar a tabela “tudo / só jogos pagos”
Contar como pagos os jogos que não são mais vendidos
Horas
Jogos
Rodando agora
Por dia
Ainda não há preços. Clique em “Carregar preços” no topo desta página.
{n} jogos ainda não têm preço e não contam como pagos. “Carregar preços” busca esses preços.
{n} jogos com {hours} não são mais vendidos, então não têm preço e não contam como pagos. Você pode mudar isso nas configurações.
Conta para a Steam
Ainda não foi verificado quais jogos contam para a Steam. A verificação do perfil faz isso aos poucos (Configurações, “Conquistas”).
{n} jogos com {hours} ficam fora de “Conta para a Steam”: a Steam ainda os está conhecendo.
{n} jogos ainda não foram verificados e contam por enquanto.
Casas decimais do tempo de jogo total
Para o número grande na página de estatísticas e no app do celular; os cartões pequenos continuam curtos. O Steam só conta minutos, e o programa conta ao vivo tudo o que é mais fino. O relógio dele termina nos nanossegundos: ps, fs e as são puro espetáculo.
A partir de 4 casas, dividir em horas, minutos, segundos, milissegundos etc.
Atualizações por segundo quando dividido
1 dia
{n} dias
= {time} no total
Converter abaixo o tempo de jogo total em dias
Dias com uma casa decimal (730,4 dias)
Dias, horas, minutos e segundos
Desligado
Segunda meta ao lado, em horas
Uma meta distante com contagem regressiva própria, ao lado da próxima etapa. 0 desliga; ao ser alcançada, ela some.
""",
    "nl": """
Aftellen en doelen voor
Alles
Alleen betaalde games
Tabel “alles / alleen betaalde games” tonen
Games die niet meer verkocht worden als betaald tellen
Uren
Games
Nu bezig
Per dag
Nog geen prijzen. Klik boven aan deze pagina op “Prijzen laden”.
{n} games hebben nog geen prijs en tellen niet als betaald. “Prijzen laden” haalt ze op.
{n} games met {hours} worden niet meer verkocht, hebben dus geen prijs en tellen niet als betaald. Dat kun je in de instellingen wijzigen.
Telt voor Steam
Nog niet nagegaan welke spellen voor Steam tellen. De profielcontrole doet dat stap voor stap (Instellingen, “Prestaties”).
{n} spellen met {hours} ontbreken bij “Telt voor Steam”: Steam leert ze nog kennen.
{n} spellen zijn nog niet nagegaan en tellen voorlopig mee.
Decimalen van de totale speeltijd
Voor het grote getal op de statistiekenpagina en in de telefoon-app; kleine kaarten blijven kort. Steam telt zelf alleen minuten, alles wat fijner is telt het programma live door. De klok daarvan eindigt bij nanoseconden: ps, fs en as zijn pure show.
Vanaf 4 decimalen opsplitsen in uren, minuten, seconden, milliseconden enzovoort
Updates per seconde bij opsplitsing
1 dag
{n} dagen
= {time} in totaal
Totale speeltijd eronder in dagen omrekenen
Dagen met een decimaal (730,4 dagen)
Dagen, uren, minuten en seconden
Uit
Tweede doel ernaast, in uren
Een ver doel met een eigen aftelling, naast die van de volgende etappe. 0 zet het uit; is het bereikt, dan verdwijnt het.
""",
    "pl": """
Odliczanie i cele dla
Wszystko
Tylko płatne gry
Pokaż tabelę „wszystko / tylko płatne gry”
Licz gry, których już się nie sprzedaje, jako płatne
Godziny
Gry
Teraz działa
Dziennie
Nie ma jeszcze cen. Kliknij „Wczytaj ceny” na górze tej strony.
Gry bez ceny: {n}. Nie liczą się jako płatne. „Wczytaj ceny” je pobierze.
Gry wycofane ze sprzedaży: {n}, razem {hours}. Nie mają ceny i nie liczą się jako płatne. Możesz to zmienić w ustawieniach.
Liczy się dla Steam
Jeszcze nie sprawdzono, które gry liczą się dla Steam. Robi to stopniowo sprawdzanie profilu (Ustawienia, „Osiągnięcia”).
Gry pominięte w „Liczy się dla Steam”: {n}, razem {hours}. Steam dopiero je poznaje.
Gry jeszcze niesprawdzone, na razie wliczone: {n}.
Miejsca po przecinku łącznego czasu gry
Dla dużej liczby na stronie statystyk i w aplikacji na telefon; małe karty pozostają krótkie. Steam liczy tylko minuty, wszystko dokładniejsze program dolicza na żywo. Jego zegar kończy się na nanosekundach: ps, fs i as to czysty pokaz.
Od 4 miejsc dzielić na godziny, minuty, sekundy, milisekundy itd.
Odświeżenia na sekundę po podziale
1 dzień
{n} dni
= łącznie {time}
Przelicz poniżej łączny czas gry na dni
Dni z miejscem po przecinku (730,4 dni)
Dni, godziny, minuty i sekundy
Wyłączone
Drugi cel obok, w godzinach
Odległy cel z własnym odliczaniem, obok odliczania do następnego etapu. 0 go wyłącza; po osiągnięciu znika.
""",
    "ru": """
Отсчёт и цели для
Всё
Только платные игры
Показывать таблицу «всё / только платные игры»
Считать платными игры, которые больше не продаются
Часы
Игры
Сейчас идёт
В день
Цен пока нет. Нажмите «Загрузить цены» вверху этой страницы.
Игр без цены: {n}. Они не считаются платными. «Загрузить цены» получит их.
Игр, снятых с продажи: {n}, всего {hours}. У них нет цены, и они не считаются платными. Это можно изменить в настройках.
Засчитывает Steam
Ещё не проверено, какие игры засчитывает Steam. Это постепенно делает проверка профиля (Настройки, «Достижения»).
В «Засчитывает Steam» не входят игры, которые Steam ещё изучает: {n}, всего {hours}.
Ещё не проверено и пока засчитано игр: {n}.
Знаков после запятой в общем времени игры
Для большого числа на странице статистики и в приложении на телефоне; маленькие карточки остаются короткими. Steam считает только минуты, всё более мелкое программа досчитывает вживую. Её часы заканчиваются на наносекундах: ps, fs и as ниже этого — чистое шоу.
Начиная с 4 знаков делить на часы, минуты, секунды, миллисекунды и так далее
Обновлений в секунду при разделении
1 день
{n} дн.
= всего {time}
Пересчитывать ниже общее время в играх в дни
Дни с десятичным знаком (730,4 дн.)
Дни, часы, минуты и секунды
Выключено
Вторая цель рядом, в часах
Дальняя цель с собственным обратным отсчётом рядом с отсчётом до следующего этапа. 0 выключает её; достигнутая цель исчезает.
""",
    "uk": """
Відлік і цілі для
Усе
Лише платні ігри
Показувати таблицю «усе / лише платні ігри»
Вважати платними ігри, які більше не продаються
Години
Ігри
Зараз працює
На день
Цін ще немає. Натисніть «Завантажити ціни» вгорі цієї сторінки.
Ігор без ціни: {n}. Вони не вважаються платними. «Завантажити ціни» отримає їх.
Ігор, знятих із продажу: {n}, разом {hours}. Вони не мають ціни й не вважаються платними. Це можна змінити в налаштуваннях.
Зараховує Steam
Ще не перевірено, які ігри зараховує Steam. Це поступово робить перевірка профілю (Налаштування, «Досягнення»).
До «Зараховує Steam» не входять ігри, які Steam ще вивчає: {n}, разом {hours}.
Ще не перевірено й поки зараховано ігор: {n}.
Знаків після коми в загальному часі гри
Для великого числа на сторінці статистики та в застосунку на телефоні; маленькі картки лишаються короткими. Steam рахує лише хвилини, усе дрібніше програма дораховує наживо. Її годинник закінчується на наносекундах: ps, fs і as нижче — чисте шоу.
Від 4 знаків ділити на години, хвилини, секунди, мілісекунди тощо
Оновлень на секунду в разі поділу
1 день
{n} дн.
= усього {time}
Перераховувати нижче загальний час у іграх у дні
Дні з десятковим знаком (730,4 дн.)
Дні, години, хвилини й секунди
Вимкнено
Друга ціль поруч, у годинах
Далека ціль із власним зворотним відліком поруч із відліком до наступного етапу. 0 вимикає її; досягнута ціль зникає.
""",
    "tr": """
Geri sayım ve hedefler
Tümü
Yalnızca ücretli oyunlar
“Tümü / yalnızca ücretli oyunlar” tablosunu göster
Artık satılmayan oyunları ücretli say
Saat
Oyunlar
Şu an çalışan
Günlük
Henüz fiyat yok. Bu sayfanın üstündeki “Fiyatları yükle” düğmesine tıkla.
{n} oyunun henüz fiyatı yok ve ücretli sayılmıyor. “Fiyatları yükle” onları getirir.
{hours} süreli {n} oyun artık satılmıyor; fiyatı olmadığı için ücretli sayılmıyor. Bunu ayarlardan değiştirebilirsin.
Steam'in saydığı
Steam'in hangi oyunları saydığı henüz denetlenmedi. Profil denetimi bunu yavaş yavaş yapar (Ayarlar, “Başarımlar”).
{hours} süreli {n} oyun “Steam'in saydığı” satırında yok: Steam onları henüz tanıyor.
{n} oyun henüz denetlenmedi ve şimdilik sayılıyor.
Toplam oyun süresinin ondalık basamakları
İstatistik sayfasındaki ve telefon uygulamasındaki büyük sayı için; küçük kartlar kısa kalır. Steam yalnızca dakikaları sayar, daha ince olan her şeyi program canlı sayar. Saati nanosaniyede biter: altındaki ps, fs ve as tamamen gösteridir.
4 basamaktan itibaren saat, dakika, saniye, milisaniye vb. olarak böl
Bölünmüşken saniyedeki güncelleme sayısı
1 gün
{n} gün
= toplam {time}
Toplam oynama süresini altında güne çevir
Ondalıklı gün (730,4 gün)
Gün, saat, dakika ve saniye
Kapalı
Yanında ikinci hedef, saat olarak
Sonraki aşamanın geri sayımının yanında, kendi geri sayımı olan uzak bir hedef. 0 kapatır; ulaşılınca kaybolur.
""",
    "ja": """
カウントダウンと目標の対象
すべて
有料ゲームのみ
「すべて / 有料ゲームのみ」の表を表示
販売終了のゲームも有料として数える
時間
ゲーム
実行中
1 日あたり
価格がまだありません。このページ上部の「価格を読み込む」をクリックしてください。
{n} 本のゲームはまだ価格がなく、有料として数えていません。「価格を読み込む」で取得できます。
{n} 本（{hours}）は販売が終了していて価格がないため、有料として数えていません。設定で変更できます。
Steam が数える分
Steam がどのゲームを数えるかはまだ確認していません。プロフィール確認が少しずつ調べます（設定の「実績」）。
「Steam が数える分」には {n} 本（{hours}）が含まれません。Steam がまだ学習中です。
{n} 本は未確認のため、今のところ数えています。
合計プレイ時間の小数点以下の桁数
統計ページとスマホアプリの大きな数字用です。小さなカードは短いままです。Steam 自体は分単位でしか数えず、それより細かい部分はプログラムがリアルタイムで数えます。時計の限界はナノ秒で、その下の ps、fs、as は完全に演出です。
4 桁以上は時間、分、秒、ミリ秒などに分ける
分けたときの 1 秒あたりの更新回数
1 日
{n} 日
= 合計 {time}
合計プレイ時間を下に日数で表示
小数つきの日数（730.4 日）
日、時間、分、秒
オフ
横に表示する 2 つ目の目標（時間）
次の目標のカウントダウンの横に、専用のカウントダウンつきで遠い目標を表示します。0 でオフ、達成すると消えます。
""",
    "zh-CN": """
倒计时和目标针对
全部
仅付费游戏
显示“全部 / 仅付费游戏”表格
将已停售的游戏算作付费游戏
小时
游戏
正在运行
每天
还没有价格。请点击本页顶部的“加载价格”。
{n} 款游戏还没有价格，不算作付费游戏。“加载价格”会获取它们。
{n} 款游戏（{hours}）已停售，没有价格，因此不算作付费游戏。可以在设置中更改。
Steam 计入
尚未检查哪些游戏被 Steam 计入。个人资料检查会逐步完成（设置中的“成就”）。
“Steam 计入”不含 {n} 款游戏（{hours}）：Steam 仍在了解它们。
{n} 款游戏尚未检查，暂时计入。
总游戏时间的小数位数
用于统计页面和手机应用中的大数字；小卡片保持简短。Steam 本身只按分钟计，更细的部分由程序实时累加。程序的时钟只到纳秒：再往下的 ps、fs 和 as 纯属表演。
从 4 位小数起拆分为小时、分钟、秒、毫秒等
拆分时每秒更新次数
1 天
{n} 天
= 共 {time}
在下方将总游戏时间换算为天
带一位小数的天数（730.4 天）
天、小时、分钟和秒
关闭
旁边的第二个目标（小时）
一个较远的目标，有自己的倒计时，显示在下一阶段的倒计时旁边。0 为关闭；达到后自动消失。
""",
    "zh-TW": """
倒數與目標對象
全部
僅付費遊戲
顯示「全部 / 僅付費遊戲」表格
將已停售的遊戲算作付費遊戲
小時
遊戲
正在執行
每天
還沒有價格。請點選本頁上方的「載入價格」。
{n} 款遊戲還沒有價格，不算作付費遊戲。「載入價格」會取得它們。
{n} 款遊戲（{hours}）已停售，沒有價格，因此不算作付費遊戲。可以在設定中變更。
Steam 計入
尚未檢查哪些遊戲會被 Steam 計入。個人檔案檢查會逐步完成（設定中的「成就」）。
「Steam 計入」不含 {n} 款遊戲（{hours}）：Steam 仍在了解它們。
{n} 款遊戲尚未檢查，暫時計入。
總遊戲時數的小數位數
用於統計頁面和手機 App 中的大數字；小卡片保持簡短。Steam 本身只按分鐘計算，更細的部分由程式即時累加。程式的時鐘只到奈秒：再往下的 ps、fs 和 as 純屬表演。
從 4 位小數起拆分為小時、分鐘、秒、毫秒等
拆分時每秒更新次數
1 天
{n} 天
= 共 {time}
在下方將總遊玩時間換算為天
帶一位小數的天數（730.4 天）
天、小時、分鐘和秒
關閉
旁邊的第二個目標（小時）
一個較遠的目標，有自己的倒數，顯示在下一階段的倒數旁邊。0 為關閉；達到後自動消失。
""",
    "ko": """
카운트다운과 목표 기준
전체
유료 게임만
“전체 / 유료 게임만” 표 표시
더 이상 판매하지 않는 게임도 유료로 계산
시간
게임
실행 중
하루
아직 가격이 없습니다. 이 페이지 위쪽의 “가격 불러오기”를 누르세요.
게임 {n}개는 아직 가격이 없어 유료로 계산하지 않습니다. “가격 불러오기”로 가져올 수 있습니다.
게임 {n}개({hours})는 더 이상 판매하지 않아 가격이 없으므로 유료로 계산하지 않습니다. 설정에서 바꿀 수 있습니다.
Steam이 세는 수
Steam이 어떤 게임을 세는지 아직 확인하지 않았습니다. 프로필 확인이 조금씩 처리합니다(설정의 “도전 과제”).
“Steam이 세는 수”에는 게임 {n}개({hours})가 빠져 있습니다. Steam이 아직 알아가는 중입니다.
게임 {n}개는 아직 확인되지 않아 일단 포함됩니다.
총 플레이 시간의 소수점 자릿수
통계 페이지와 휴대폰 앱의 큰 숫자에 적용되며 작은 카드는 짧게 유지됩니다. Steam은 분 단위로만 세고, 더 세밀한 부분은 프로그램이 실시간으로 셉니다. 프로그램의 시계는 나노초까지입니다. 그 아래의 ps, fs, as는 순전히 쇼입니다.
4자리부터 시간, 분, 초, 밀리초 등으로 나누기
나눌 때 초당 업데이트 횟수
1일
{n}일
= 총 {time}
총 플레이 시간을 아래에 일 단위로 환산
소수점 한 자리까지의 일수 (730.4일)
일, 시간, 분, 초
끔
옆에 표시할 두 번째 목표(시간)
다음 단계의 카운트다운 옆에 자체 카운트다운이 있는 먼 목표를 표시합니다. 0이면 끄고, 달성하면 사라집니다.
""",
    "ar": """
العد التنازلي والأهداف لـ
الكل
الألعاب المدفوعة فقط
إظهار جدول «الكل / الألعاب المدفوعة فقط»
احتساب الألعاب التي لم تعد تُباع كألعاب مدفوعة
الساعات
الألعاب
تعمل الآن
في اليوم
لا توجد أسعار بعد. انقر على «تحميل الأسعار» أعلى هذه الصفحة.
{n} من الألعاب بلا سعر بعد ولا تُحتسب مدفوعة. «تحميل الأسعار» يجلبها.
{n} من الألعاب بمجموع {hours} لم تعد تُباع، فلا سعر لها ولا تُحتسب مدفوعة. يمكنك تغيير ذلك في الإعدادات.
ما يحتسبه Steam
لم يُفحص بعد أي الألعاب يحتسبها Steam. يقوم فحص الملف الشخصي بذلك تدريجيًا (الإعدادات، «الإنجازات»).
{n} من الألعاب بمجموع {hours} غير مشمولة في «ما يحتسبه Steam»: ما زال Steam يتعرف عليها.
{n} من الألعاب لم تُفحص بعد وتُحتسب مؤقتًا.
المنازل العشرية لإجمالي وقت اللعب
للرقم الكبير في صفحة الإحصاءات وفي تطبيق الهاتف؛ وتبقى البطاقات الصغيرة قصيرة. يحسب Steam الدقائق فقط، ويعدّ البرنامج كل ما هو أدق مباشرةً. تنتهي ساعته عند النانوثانية: وما دونها من ps وfs وas مجرد استعراض.
ابتداءً من 4 منازل، التقسيم إلى ساعات ودقائق وثوانٍ وميلي ثانية وهكذا
عدد التحديثات في الثانية عند التقسيم
يوم واحد
{n} يوم
= {time} إجمالًا
تحويل إجمالي وقت اللعب إلى أيام أسفله
أيام بمنزلة عشرية (730.4 يوم)
أيام وساعات ودقائق وثوانٍ
إيقاف
هدف ثانٍ بجانبه، بالساعات
هدف بعيد له عد تنازلي خاص به بجانب العد التنازلي للمرحلة التالية. القيمة 0 توقفه، ويختفي عند بلوغه.
""",
    "hi": """
काउंटडाउन और लक्ष्य किसके लिए
सब कुछ
केवल पेड गेम
"सब कुछ / केवल पेड गेम" तालिका दिखाएँ
जो गेम अब नहीं बिकते उन्हें पेड गिनें
घंटे
गेम
अभी चल रहे
प्रतिदिन
अभी कोई कीमत नहीं है। इस पेज के ऊपर "कीमतें लोड करें" पर क्लिक करें।
{n} गेम की कीमत अभी नहीं है, इसलिए वे पेड नहीं गिने जाते। "कीमतें लोड करें" उन्हें लाता है।
{hours} वाले {n} गेम अब नहीं बिकते, इसलिए उनकी कीमत नहीं है और वे पेड नहीं गिने जाते। इसे सेटिंग्स में बदल सकते हैं।
Steam जो गिनता है
अभी जाँचा नहीं गया कि Steam कौन से गेम गिनता है। प्रोफ़ाइल जाँच यह धीरे-धीरे करती है (सेटिंग्स, "उपलब्धियाँ")।
"Steam जो गिनता है" में {hours} वाले {n} गेम शामिल नहीं हैं: Steam उन्हें अभी समझ रहा है।
{n} गेम अभी जाँचे नहीं गए और फ़िलहाल गिने जाते हैं।
कुल खेल समय के दशमलव अंक
आँकड़े पृष्ठ और फ़ोन ऐप की बड़ी संख्या के लिए; छोटे कार्ड छोटे ही रहते हैं। Steam ख़ुद सिर्फ़ मिनट गिनता है, उससे बारीक सब कुछ प्रोग्राम लाइव गिनता है। उसकी घड़ी नैनोसेकंड पर ख़त्म होती है: उससे नीचे ps, fs और as सिर्फ़ दिखावा हैं।
4 अंकों से आगे घंटे, मिनट, सेकंड, मिलीसेकंड आदि में बाँटें
बाँटने पर प्रति सेकंड अपडेट
1 दिन
{n} दिन
= कुल {time}
कुल खेल समय को नीचे दिनों में बदलें
एक दशमलव वाले दिन (730.4 दिन)
दिन, घंटे, मिनट और सेकंड
बंद
बगल में दूसरा लक्ष्य, घंटों में
अगले पड़ाव की उलटी गिनती के बगल में अपनी अलग उलटी गिनती वाला दूर का लक्ष्य। 0 इसे बंद करता है; पूरा होने पर यह हट जाता है।
""",
}

TEXTS = {lang: dict(zip(KEYS, lines.strip("\n").split("\n"), strict=True)) for lang, lines in _LINES.items()}
