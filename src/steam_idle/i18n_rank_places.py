"""Texts of the next places on Steam Ladder (v2.9.2) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of :data:`KEYS`. The phone apps carry the first ones, too (packaging/rank_places_l10n.py).
"""
from __future__ import annotations

KEYS = """
rk_place_up rk_place_down rk_place_same rk_col_place rk_col_ahead
rk_place_estimated rk_place_measured rk_place_names
rank_places rank_place_rows rank_place_step rk_place_step_hint
rank_place_since rank_place_since_day rank_place_since_week rank_place_since_month rank_place_since_start
rank_ladder_refresh rk_refresh_hint
""".split()

_LINES = {
    "en": """
▲ {n} since {when}
▼ {n} since {when}
unchanged since {when}
Next places
Places to go
Estimated from your place, your hours and the players at the top. As soon as you have climbed for a day, your real climb counts.
Calculated from your real climb since {when}.
Steam Ladder names only the best {n}, so the places below have a number but no name.
Show the next places, also far below the top 100
How many next places to show
Steps between the places
1 = every single place. 0 = automatic: round numbers that suit your place.
Compare my place with
the day before
a week ago
a month ago
the very first look
Have Steam Ladder read my profile again before asking
Without this, your place can be based on old hours. At most every 4 hours.
""",
    "de": """
▲ {n} seit {when}
▼ {n} seit {when}
unverändert seit {when}
Nächste Plätze
Plätze bis dahin
Geschätzt aus deinem Platz, deinen Stunden und den Spielern an der Spitze. Sobald du einen Tag lang geklettert bist, zählt dein echtes Tempo.
Berechnet aus deinem echten Aufstieg seit {when}.
Steam Ladder nennt nur die besten {n} beim Namen, darum haben die Plätze darunter eine Nummer, aber keinen Namen.
Die nächsten Plätze zeigen, auch weit unter den Top 100
So viele nächste Plätze zeigen
Schritte zwischen den Plätzen
1 = jeder einzelne Platz. 0 = automatisch: runde Zahlen, die zu deinem Platz passen.
Meinen Platz vergleichen mit
dem Vortag
der Vorwoche
dem Vormonat
dem allerersten Blick
Steam Ladder mein Profil vor dem Fragen neu einlesen lassen
Sonst kann dein Platz auf alten Stunden beruhen. Höchstens alle 4 Stunden.
""",
    "fr": """
▲ {n} depuis le {when}
▼ {n} depuis le {when}
inchangé depuis le {when}
Prochaines places
Places à gagner
Estimé d'après votre place, vos heures et les joueurs en tête. Dès que vous aurez progressé pendant une journée, c'est votre vraie progression qui comptera.
Calculé d'après votre vraie progression depuis le {when}.
Steam Ladder ne nomme que les {n} meilleurs : les places en dessous ont donc un numéro, mais pas de nom.
Afficher les prochaines places, même loin sous le top 100
Nombre de prochaines places à afficher
Écart entre les places
1 = chaque place. 0 = automatique : des nombres ronds adaptés à votre place.
Comparer ma place avec
la veille
il y a une semaine
il y a un mois
le tout premier relevé
Demander à Steam Ladder de relire mon profil avant l'interrogation
Sinon, votre place peut reposer sur d'anciennes heures. Au plus toutes les 4 heures.
""",
    "es": """
▲ {n} desde el {when}
▼ {n} desde el {when}
sin cambios desde el {when}
Próximos puestos
Puestos que faltan
Estimado a partir de tu puesto, tus horas y los jugadores de la cima. En cuanto hayas subido durante un día, contará tu avance real.
Calculado a partir de tu avance real desde el {when}.
Steam Ladder solo nombra a los {n} mejores, así que los puestos de abajo tienen número, pero no nombre.
Mostrar los próximos puestos, también muy por debajo del top 100
Cuántos próximos puestos mostrar
Pasos entre los puestos
1 = cada puesto. 0 = automático: números redondos adecuados a tu puesto.
Comparar mi puesto con
el día anterior
hace una semana
hace un mes
la primera consulta
Pedir a Steam Ladder que vuelva a leer mi perfil antes de consultar
Sin esto, tu puesto puede basarse en horas antiguas. Como máximo cada 4 horas.
""",
    "it": """
▲ {n} dal {when}
▼ {n} dal {when}
invariato dal {when}
Prossime posizioni
Posizioni mancanti
Stimato dalla tua posizione, dalle tue ore e dai giocatori in cima. Appena sarai salito per un giorno, conterà la tua salita reale.
Calcolato dalla tua salita reale dal {when}.
Steam Ladder nomina solo i migliori {n}, quindi le posizioni sotto hanno un numero ma non un nome.
Mostra le prossime posizioni, anche molto sotto la top 100
Quante prossime posizioni mostrare
Passi tra le posizioni
1 = ogni singola posizione. 0 = automatico: numeri tondi adatti alla tua posizione.
Confronta la mia posizione con
il giorno prima
una settimana fa
un mese fa
la primissima lettura
Fai rileggere il mio profilo a Steam Ladder prima di chiedere
Altrimenti la tua posizione può basarsi su ore vecchie. Al massimo ogni 4 ore.
""",
    "pt-BR": """
▲ {n} desde {when}
▼ {n} desde {when}
sem mudança desde {when}
Próximas posições
Posições que faltam
Estimado a partir da sua posição, das suas horas e dos jogadores no topo. Assim que você tiver subido por um dia, vale a sua subida real.
Calculado a partir da sua subida real desde {when}.
O Steam Ladder só dá o nome dos {n} melhores, por isso as posições abaixo têm número, mas não nome.
Mostrar as próximas posições, mesmo bem abaixo do top 100
Quantas próximas posições mostrar
Passos entre as posições
1 = cada posição. 0 = automático: números redondos adequados à sua posição.
Comparar minha posição com
o dia anterior
uma semana atrás
um mês atrás
a primeira consulta
Pedir ao Steam Ladder que leia meu perfil de novo antes de consultar
Sem isso, sua posição pode se basear em horas antigas. No máximo a cada 4 horas.
""",
    "nl": """
▲ {n} sinds {when}
▼ {n} sinds {when}
onveranderd sinds {when}
Volgende plaatsen
Plaatsen te gaan
Geschat uit je plaats, je uren en de spelers aan de top. Zodra je een dag lang geklommen bent, telt je echte tempo.
Berekend uit je echte klim sinds {when}.
Steam Ladder noemt alleen de beste {n} bij naam, dus de plaatsen daaronder hebben een nummer maar geen naam.
De volgende plaatsen tonen, ook ver onder de top 100
Zoveel volgende plaatsen tonen
Stappen tussen de plaatsen
1 = elke plaats. 0 = automatisch: ronde getallen die bij je plaats passen.
Mijn plaats vergelijken met
de dag ervoor
een week geleden
een maand geleden
de allereerste keer
Steam Ladder mijn profiel opnieuw laten lezen vóór het vragen
Anders kan je plaats op oude uren berusten. Hoogstens elke 4 uur.
""",
    "pl": """
▲ {n} od {when}
▼ {n} od {when}
bez zmian od {when}
Następne miejsca
Brakujące miejsca
Oszacowane na podstawie twojego miejsca, twoich godzin i graczy na szczycie. Gdy będziesz się wspinać przez jeden dzień, liczyć się będzie twoje prawdziwe tempo.
Obliczone na podstawie twojego prawdziwego awansu od {when}.
Steam Ladder podaje nazwy tylko {n} najlepszych, dlatego miejsca niżej mają numer, ale nie mają nazwy.
Pokazuj następne miejsca, także daleko poniżej pierwszej setki
Ile następnych miejsc pokazywać
Odstęp między miejscami
1 = każde miejsce. 0 = automatycznie: okrągłe liczby pasujące do twojego miejsca.
Porównuj moje miejsce z
poprzednim dniem
stanem sprzed tygodnia
stanem sprzed miesiąca
pierwszym odczytem
Przed zapytaniem każ Steam Ladder ponownie odczytać mój profil
Bez tego twoje miejsce może opierać się na starych godzinach. Najwyżej co 4 godziny.
""",
    "ru": """
▲ {n} с {when}
▼ {n} с {when}
без изменений с {when}
Следующие места
Осталось мест
Оценка по вашему месту, вашим часам и игрокам на вершине. Как только вы будете подниматься целый день, в счёт пойдёт ваш настоящий темп.
Рассчитано по вашему настоящему подъёму с {when}.
Steam Ladder называет только лучших {n}, поэтому у мест ниже есть номер, но нет имени.
Показывать следующие места, даже далеко за пределами топ-100
Сколько следующих мест показывать
Шаг между местами
1 = каждое место. 0 = автоматически: круглые числа, подходящие к вашему месту.
Сравнивать моё место с
предыдущим днём
прошлой неделей
прошлым месяцем
самым первым запросом
Просить Steam Ladder заново прочитать мой профиль перед запросом
Иначе ваше место может опираться на старые часы. Не чаще чем раз в 4 часа.
""",
    "uk": """
▲ {n} з {when}
▼ {n} з {when}
без змін з {when}
Наступні місця
Залишилося місць
Оцінка за вашим місцем, вашими годинами та гравцями на вершині. Щойно ви підніматиметеся цілий день, рахуватиметься ваш справжній темп.
Обчислено за вашим справжнім підйомом з {when}.
Steam Ladder називає лише найкращих {n}, тому місця нижче мають номер, але не мають імені.
Показувати наступні місця, навіть далеко за межами топ-100
Скільки наступних місць показувати
Крок між місцями
1 = кожне місце. 0 = автоматично: круглі числа, що пасують до вашого місця.
Порівнювати моє місце з
попереднім днем
минулим тижнем
минулим місяцем
найпершим запитом
Просити Steam Ladder знову прочитати мій профіль перед запитом
Інакше ваше місце може спиратися на старі години. Не частіше ніж раз на 4 години.
""",
    "tr": """
▲ {n} ({when} tarihinden beri)
▼ {n} ({when} tarihinden beri)
{when} tarihinden beri aynı
Sıradaki yerler
Kalan sıra
Sıran, saatlerin ve zirvedeki oyuncular üzerinden tahmin edildi. Bir gün boyunca yükseldiğinde gerçek hızın sayılır.
{when} tarihinden beri gerçek yükselişinden hesaplandı.
Steam Ladder yalnızca en iyi {n} oyuncunun adını verir; bu yüzden alttaki sıraların numarası var ama adı yok.
Sıradaki yerleri göster, ilk 100'ün çok altında olsa bile
Kaç sıradaki yer gösterilsin
Yerler arasındaki adım
1 = her bir sıra. 0 = otomatik: sırana uyan yuvarlak sayılar.
Sıramı şununla karşılaştır
bir önceki gün
bir hafta önce
bir ay önce
ilk bakış
Sormadan önce Steam Ladder profilimi yeniden okusun
Yoksa sıran eski saatlere dayanabilir. En fazla 4 saatte bir.
""",
    "ja": """
▲ {n}（{when} から）
▼ {n}（{when} から）
{when} から変化なし
次の順位
あと何位
あなたの順位、時間、上位プレイヤーから見積もっています。1日分の上昇が測れると、実際のペースで計算します。
{when} からの実際の上昇をもとに計算しています。
Steam Ladder が名前を出すのは上位 {n} 人だけなので、それより下の順位には番号だけがあり名前はありません。
次の順位を表示する（上位100位よりずっと下でも）
表示する次の順位の数
順位の間隔
1 = すべての順位。0 = 自動：あなたの順位に合ったきりのよい数字。
自分の順位を比べる相手
前日
1週間前
1か月前
最初の確認時
問い合わせる前に Steam Ladder にプロフィールを読み直してもらう
オフにすると、順位が古い時間に基づくことがあります。最大で4時間に1回です。
""",
    "zh-CN": """
▲ {n}（自 {when} 起）
▼ {n}（自 {when} 起）
自 {when} 起没有变化
接下来的名次
还差名次
根据你的名次、你的时长和榜首玩家估算。等你攀升满一天后，就会按你的真实速度计算。
根据你自 {when} 以来的真实攀升计算。
Steam Ladder 只公布前 {n} 名的名字，所以更靠后的名次只有号码，没有名字。
显示接下来的名次，即使远在前 100 名之外
显示多少个接下来的名次
名次之间的间隔
1 = 每一个名次。0 = 自动：适合你名次的整数。
将我的名次与以下时间比较
前一天
一周前
一个月前
第一次查询时
查询前让 Steam Ladder 重新读取我的个人资料
否则你的名次可能基于旧的时长。最多每 4 小时一次。
""",
    "zh-TW": """
▲ {n}（自 {when} 起）
▼ {n}（自 {when} 起）
自 {when} 起沒有變化
接下來的名次
還差名次
根據你的名次、你的時數和榜首玩家估算。等你攀升滿一天後，就會按你的真實速度計算。
根據你自 {when} 以來的真實攀升計算。
Steam Ladder 只公布前 {n} 名的名字，所以更後面的名次只有號碼，沒有名字。
顯示接下來的名次，即使遠在前 100 名之外
顯示多少個接下來的名次
名次之間的間隔
1 = 每一個名次。0 = 自動：適合你名次的整數。
將我的名次與以下時間比較
前一天
一週前
一個月前
第一次查詢時
查詢前讓 Steam Ladder 重新讀取我的個人檔案
否則你的名次可能依據舊的時數。最多每 4 小時一次。
""",
    "ko": """
▲ {n} ({when}부터)
▼ {n} ({when}부터)
{when}부터 변화 없음
다음 순위
남은 순위
내 순위, 내 시간, 최상위 플레이어를 바탕으로 추정했습니다. 하루 동안 오르고 나면 실제 속도로 계산합니다.
{when}부터의 실제 상승으로 계산했습니다.
Steam Ladder는 상위 {n}명의 이름만 알려 주므로 그 아래 순위에는 번호만 있고 이름은 없습니다.
다음 순위 표시(상위 100위보다 한참 아래여도)
표시할 다음 순위 수
순위 간격
1 = 모든 순위. 0 = 자동: 내 순위에 맞는 딱 떨어지는 숫자.
내 순위 비교 대상
전날
일주일 전
한 달 전
맨 처음 확인한 때
묻기 전에 Steam Ladder가 내 프로필을 다시 읽게 하기
끄면 순위가 오래된 시간을 바탕으로 할 수 있습니다. 최대 4시간에 한 번입니다.
""",
    "ar": """
▲ {n} منذ {when}
▼ {n} منذ {when}
دون تغيير منذ {when}
المراكز التالية
المراكز المتبقية
تقدير من مركزك وساعاتك واللاعبين في القمة. وبمجرد أن تتقدم لمدة يوم، تُحسب سرعتك الحقيقية.
محسوب من تقدمك الحقيقي منذ {when}.
لا يذكر Steam Ladder سوى أسماء أفضل {n}، لذلك للمراكز الأدنى رقم ولكن بلا اسم.
عرض المراكز التالية، حتى لو كانت بعيدة تحت أفضل 100
عدد المراكز التالية المعروضة
الخطوة بين المراكز
1 = كل مركز على حدة. 0 = تلقائي: أرقام مستديرة تناسب مركزك.
قارن مركزي مع
اليوم السابق
قبل أسبوع
قبل شهر
أول مرة على الإطلاق
اطلب من Steam Ladder قراءة ملفي الشخصي من جديد قبل السؤال
وإلا فقد يعتمد مركزك على ساعات قديمة. مرة كل 4 ساعات على الأكثر.
""",
    "hi": """
▲ {n}, {when} से
▼ {n}, {when} से
{when} से कोई बदलाव नहीं
अगले स्थान
बाकी स्थान
आपके स्थान, आपके घंटों और शीर्ष खिलाड़ियों से लगाया गया अनुमान। एक दिन तक ऊपर चढ़ने के बाद आपकी असली रफ़्तार गिनी जाएगी।
{when} से आपकी असली चढ़ाई के आधार पर गणना की गई।
Steam Ladder केवल शीर्ष {n} के नाम बताता है, इसलिए नीचे के स्थानों का नंबर है, पर नाम नहीं।
अगले स्थान दिखाएँ, शीर्ष 100 से बहुत नीचे भी
कितने अगले स्थान दिखाएँ
स्थानों के बीच का अंतर
1 = हर एक स्थान। 0 = स्वचालित: आपके स्थान के अनुरूप गोल संख्याएँ।
मेरे स्थान की तुलना करें
पिछले दिन से
एक सप्ताह पहले से
एक महीने पहले से
सबसे पहली जाँच से
पूछने से पहले Steam Ladder से मेरी प्रोफ़ाइल फिर से पढ़वाएँ
इसके बिना आपका स्थान पुराने घंटों पर आधारित हो सकता है। अधिकतम हर 4 घंटे में।
""",
}

TEXTS = {lang: dict(zip(KEYS, lines.strip("\n").split("\n"), strict=True)) for lang, lines in _LINES.items()}
