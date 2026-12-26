"""Texts of the views of the total in the rank hunter (v4.8.7, "counts for Steam" since v5.1.1) in all 17 languages, merged into
:data:`i18n.TEXTS`. One text per line, in the order of :data:`KEYS`.
"""
from __future__ import annotations

KEYS = """
rank_view rank_view_all rank_view_paid rank_table rank_paid_unsold
rk_col_hours rk_col_games rk_col_running rk_col_pace
rk_no_prices rk_note_unasked rk_note_unsold
rank_view_known rk_not_checked rk_note_learning rk_note_unchecked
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
""",
}

TEXTS = {lang: dict(zip(KEYS, lines.strip("\n").split("\n"), strict=True)) for lang, lines in _LINES.items()}
