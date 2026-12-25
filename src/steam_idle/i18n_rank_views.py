"""Texts of "everything / paid games only" in the rank hunter (v4.8.7) in all 17 languages, merged into
:data:`i18n.TEXTS`. One text per line, in the order of :data:`KEYS`.
"""
from __future__ import annotations

KEYS = """
rank_view rank_view_all rank_view_paid rank_table rank_paid_unsold
rk_col_hours rk_col_games rk_col_running rk_col_pace rk_row_ladder
rk_no_prices rk_note_unasked rk_note_unsold rk_note_ladder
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
Steam Ladder ({when})
No prices yet. Click "Load prices" at the top of this page.
{n} games have no price yet and do not count as paid. "Load prices" fetches them.
{n} games with {hours} are no longer sold, so they have no price and do not count as paid. You can change that in the settings.
Steam Ladder counts free games too, but probably no games Steam is still learning about. Compare its players with this row.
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
Steam Ladder ({when})
Noch keine Preise da. Klick oben auf der Seite auf „Preise laden“.
{n} Spiele haben noch keinen Preis und zählen nicht als bezahlt. „Preise laden“ holt sie nach.
{n} Spiele mit {hours} werden nicht mehr verkauft, haben darum keinen Preis und zählen nicht als bezahlt. In den Einstellungen kannst du das ändern.
Steam Ladder zählt auch kostenlose Spiele, aber vermutlich keine, über die Steam noch „etwas lernt“. Vergleiche dich mit den Spielern dort über diese Zeile.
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
Steam Ladder ({when})
Pas encore de prix. Cliquez sur « Charger les prix » en haut de cette page.
{n} jeux n'ont pas encore de prix et ne comptent pas comme payants. « Charger les prix » les récupère.
{n} jeux avec {hours} ne sont plus vendus : ils n'ont pas de prix et ne comptent pas comme payants. Vous pouvez changer cela dans les paramètres.
Steam Ladder compte aussi les jeux gratuits, mais sans doute pas ceux que Steam apprend encore à connaître. Comparez-vous à ses joueurs avec cette ligne.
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
Steam Ladder ({when})
Aún no hay precios. Haz clic en «Cargar precios» arriba en esta página.
{n} juegos aún no tienen precio y no cuentan como de pago. «Cargar precios» los obtiene.
{n} juegos con {hours} ya no se venden, así que no tienen precio y no cuentan como de pago. Puedes cambiarlo en los ajustes.
Steam Ladder también cuenta los juegos gratuitos, pero probablemente no los que Steam aún está conociendo. Compárate con sus jugadores usando esta fila.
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
Steam Ladder ({when})
Ancora nessun prezzo. Fai clic su «Carica prezzi» in alto in questa pagina.
{n} giochi non hanno ancora un prezzo e non contano come a pagamento. «Carica prezzi» li recupera.
{n} giochi con {hours} non sono più in vendita, quindi non hanno prezzo e non contano come a pagamento. Puoi cambiarlo nelle impostazioni.
Steam Ladder conta anche i giochi gratuiti, ma probabilmente non quelli che Steam sta ancora imparando a conoscere. Confrontati con i suoi giocatori usando questa riga.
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
Steam Ladder ({when})
Ainda não há preços. Clique em “Carregar preços” no topo desta página.
{n} jogos ainda não têm preço e não contam como pagos. “Carregar preços” busca esses preços.
{n} jogos com {hours} não são mais vendidos, então não têm preço e não contam como pagos. Você pode mudar isso nas configurações.
O Steam Ladder também conta jogos gratuitos, mas provavelmente não os que a Steam ainda está conhecendo. Compare-se com os jogadores de lá usando esta linha.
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
Steam Ladder ({when})
Nog geen prijzen. Klik boven aan deze pagina op “Prijzen laden”.
{n} games hebben nog geen prijs en tellen niet als betaald. “Prijzen laden” haalt ze op.
{n} games met {hours} worden niet meer verkocht, hebben dus geen prijs en tellen niet als betaald. Dat kun je in de instellingen wijzigen.
Steam Ladder telt ook gratis games, maar waarschijnlijk geen games die Steam nog leert kennen. Vergelijk je met de spelers daar via deze rij.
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
Steam Ladder ({when})
Nie ma jeszcze cen. Kliknij „Wczytaj ceny” na górze tej strony.
Gry bez ceny: {n}. Nie liczą się jako płatne. „Wczytaj ceny” je pobierze.
Gry wycofane ze sprzedaży: {n}, razem {hours}. Nie mają ceny i nie liczą się jako płatne. Możesz to zmienić w ustawieniach.
Steam Ladder liczy też darmowe gry, ale prawdopodobnie nie te, które Steam dopiero poznaje. Porównuj się z tamtejszymi graczami za pomocą tego wiersza.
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
Steam Ladder ({when})
Цен пока нет. Нажмите «Загрузить цены» вверху этой страницы.
Игр без цены: {n}. Они не считаются платными. «Загрузить цены» получит их.
Игр, снятых с продажи: {n}, всего {hours}. У них нет цены, и они не считаются платными. Это можно изменить в настройках.
Steam Ladder учитывает и бесплатные игры, но, вероятно, не те, которые Steam ещё изучает. Сравнивайте себя с его игроками по этой строке.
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
Steam Ladder ({when})
Цін ще немає. Натисніть «Завантажити ціни» вгорі цієї сторінки.
Ігор без ціни: {n}. Вони не вважаються платними. «Завантажити ціни» отримає їх.
Ігор, знятих із продажу: {n}, разом {hours}. Вони не мають ціни й не вважаються платними. Це можна змінити в налаштуваннях.
Steam Ladder враховує й безкоштовні ігри, але, ймовірно, не ті, які Steam ще вивчає. Порівнюйте себе з його гравцями за цим рядком.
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
Steam Ladder ({when})
Henüz fiyat yok. Bu sayfanın üstündeki “Fiyatları yükle” düğmesine tıkla.
{n} oyunun henüz fiyatı yok ve ücretli sayılmıyor. “Fiyatları yükle” onları getirir.
{hours} süreli {n} oyun artık satılmıyor; fiyatı olmadığı için ücretli sayılmıyor. Bunu ayarlardan değiştirebilirsin.
Steam Ladder ücretsiz oyunları da sayar, ama büyük olasılıkla Steam'in henüz tanımaya çalıştığı oyunları saymaz. Oradaki oyuncularla bu satır üzerinden karşılaştır.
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
Steam Ladder（{when}）
価格がまだありません。このページ上部の「価格を読み込む」をクリックしてください。
{n} 本のゲームはまだ価格がなく、有料として数えていません。「価格を読み込む」で取得できます。
{n} 本（{hours}）は販売が終了していて価格がないため、有料として数えていません。設定で変更できます。
Steam Ladder は無料ゲームも数えますが、Steam がまだ学習中のゲームはおそらく数えません。他のプレイヤーとはこの行で比べてください。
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
Steam Ladder（{when}）
还没有价格。请点击本页顶部的“加载价格”。
{n} 款游戏还没有价格，不算作付费游戏。“加载价格”会获取它们。
{n} 款游戏（{hours}）已停售，没有价格，因此不算作付费游戏。可以在设置中更改。
Steam Ladder 也计入免费游戏，但很可能不计入 Steam 仍在了解的游戏。请用这一行与那里的玩家比较。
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
Steam Ladder（{when}）
還沒有價格。請點選本頁上方的「載入價格」。
{n} 款遊戲還沒有價格，不算作付費遊戲。「載入價格」會取得它們。
{n} 款遊戲（{hours}）已停售，沒有價格，因此不算作付費遊戲。可以在設定中變更。
Steam Ladder 也計入免費遊戲，但很可能不計入 Steam 仍在了解的遊戲。請用這一列與那裡的玩家比較。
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
Steam Ladder ({when})
아직 가격이 없습니다. 이 페이지 위쪽의 “가격 불러오기”를 누르세요.
게임 {n}개는 아직 가격이 없어 유료로 계산하지 않습니다. “가격 불러오기”로 가져올 수 있습니다.
게임 {n}개({hours})는 더 이상 판매하지 않아 가격이 없으므로 유료로 계산하지 않습니다. 설정에서 바꿀 수 있습니다.
Steam Ladder는 무료 게임도 계산하지만, Steam이 아직 알아가는 중인 게임은 계산하지 않는 것으로 보입니다. 그곳 플레이어와는 이 줄로 비교하세요.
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
Steam Ladder ({when})
لا توجد أسعار بعد. انقر على «تحميل الأسعار» أعلى هذه الصفحة.
{n} من الألعاب بلا سعر بعد ولا تُحتسب مدفوعة. «تحميل الأسعار» يجلبها.
{n} من الألعاب بمجموع {hours} لم تعد تُباع، فلا سعر لها ولا تُحتسب مدفوعة. يمكنك تغيير ذلك في الإعدادات.
يحتسب Steam Ladder الألعاب المجانية أيضًا، لكنه على الأرجح لا يحتسب الألعاب التي ما زال Steam يتعرّف عليها. قارن نفسك بلاعبيه من خلال هذا الصف.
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
Steam Ladder ({when})
अभी कोई कीमत नहीं है। इस पेज के ऊपर "कीमतें लोड करें" पर क्लिक करें।
{n} गेम की कीमत अभी नहीं है, इसलिए वे पेड नहीं गिने जाते। "कीमतें लोड करें" उन्हें लाता है।
{hours} वाले {n} गेम अब नहीं बिकते, इसलिए उनकी कीमत नहीं है और वे पेड नहीं गिने जाते। इसे सेटिंग्स में बदल सकते हैं।
Steam Ladder मुफ़्त गेम भी गिनता है, पर शायद वे गेम नहीं जिनके बारे में Steam अभी सीख रहा है। वहाँ के खिलाड़ियों से तुलना इसी पंक्ति से करें।
""",
}

TEXTS = {lang: dict(zip(KEYS, lines.strip("\n").split("\n"), strict=True)) for lang, lines in _LINES.items()}
