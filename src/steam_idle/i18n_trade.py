"""Texts of the missing cards at the exchange bot (v4.3.4) in all 17 languages, merged into :data:`i18n.TEXTS`.

``KEYS`` names the lines of every language block, in the same order. The Flutter app uses the same
wording: ``packaging/gen_market_texts.py`` writes its tables from here.
"""
from __future__ import annotations

KEYS = """mk_trade_load mk_trade_open mk_trade_matcher mk_trade_col mk_trade_hint
mk_trade_loading mk_trade_summary mk_trade_failed
mk_trade_all mk_trade_some mk_trade_range mk_trade_none mk_trade_card
mk_opt_trade_bot mk_opt_trade_filter mk_trade_filter_all mk_trade_filter_some mk_trade_filter_complete
mk_opt_trade_max_missing mk_opt_trade_max_credits mk_opt_trade_auto mk_opt_trade_details mk_opt_trade_hours""".split()

_BLOCKS = {
"en": """
Ask the trade bot
Open at the trade bot
SteamTradeMatcher
At the trade bot
The bot of SteamCardExchange swaps cards for credits you get for your own cards. The app only shows its stock and never sends a trade offer. You trade yourself on the site. No account data goes there.
Asking SteamCardExchange …
Trade bot: it has missing cards for {some} badges and all missing cards for {complete}. As of {time}.
SteamCardExchange cannot be reached right now ({error}).
all {n}
{n} of {total}
{low} to {n} of {total}
none
{n} in stock, {credits} credits
Show missing cards at the trade bot (SteamCardExchange)
Badge list shows
all badges
only with cards at the trade bot
only if the trade bot has all missing cards
With this filter: missing cards at most (0 = any)
With this filter: credits per card at most (0 = any)
Ask the trade bot whenever the badges are loaded
“Missing cards” also reads the trade bot's page of that game
Use the trade bot's stock for (hours)
""",
"de": """
Beim Tauschbot nachsehen
Beim Tauschbot öffnen
SteamTradeMatcher
Beim Tauschbot
Der Bot von SteamCardExchange tauscht Karten gegen Guthaben, das du für eigene Karten bekommst. Das Programm zeigt nur seinen Bestand und verschickt nie ein Tauschangebot. Getauscht wird von dir auf der Seite. Kontodaten gehen nicht dorthin.
Frage SteamCardExchange …
Tauschbot: Für {some} Abzeichen hat er fehlende Karten, für {complete} alle fehlenden. Stand {time}.
SteamCardExchange ist gerade nicht erreichbar ({error}).
alle {n}
{n} von {total}
{low} bis {n} von {total}
keine
{n} auf Lager, {credits} Guthaben
Fehlende Karten beim Tauschbot anzeigen (SteamCardExchange)
Die Abzeichen-Liste zeigt
alle Abzeichen
nur mit Karten beim Tauschbot
nur wenn der Tauschbot alle fehlenden Karten hat
Mit diesem Filter: höchstens fehlende Karten (0 = egal)
Mit diesem Filter: höchstens Guthaben je Karte (0 = egal)
Den Tauschbot bei jedem Laden der Abzeichen mit abfragen
„Fehlende Karten“ liest auch die Seite des Spiels beim Tauschbot
Den Bestand des Tauschbots verwenden für (Stunden)
""",
"fr": """
Consulter le bot d'échange
Ouvrir chez le bot d'échange
SteamTradeMatcher
Chez le bot d'échange
Le bot de SteamCardExchange échange des cartes contre des crédits obtenus avec vos propres cartes. Le programme montre seulement son stock et n'envoie jamais d'offre d'échange. Vous échangez vous-même sur le site. Aucune donnée de compte n'y est envoyée.
Interrogation de SteamCardExchange …
Bot d'échange : il a des cartes manquantes pour {some} badges et toutes les cartes manquantes pour {complete}. État à {time}.
SteamCardExchange est injoignable pour le moment ({error}).
toutes ({n})
{n} sur {total}
{low} à {n} sur {total}
aucune
{n} en stock, {credits} crédits
Afficher les cartes manquantes chez le bot d'échange (SteamCardExchange)
La liste des badges montre
tous les badges
seulement avec des cartes chez le bot
seulement si le bot a toutes les cartes manquantes
Avec ce filtre : cartes manquantes au maximum (0 = peu importe)
Avec ce filtre : crédits par carte au maximum (0 = peu importe)
Consulter le bot d'échange à chaque chargement des badges
« Cartes manquantes » lit aussi la page du jeu chez le bot
Utiliser le stock du bot pendant (heures)
""",
"es": """
Consultar el bot de intercambio
Abrir en el bot de intercambio
SteamTradeMatcher
En el bot de intercambio
El bot de SteamCardExchange cambia cromos por créditos que recibes por tus propios cromos. El programa solo muestra sus existencias y nunca envía una oferta de intercambio. El intercambio lo haces tú en el sitio. No se envían datos de tu cuenta.
Preguntando a SteamCardExchange …
Bot de intercambio: tiene cromos que faltan para {some} insignias y todos los que faltan para {complete}. Datos de las {time}.
No se puede acceder a SteamCardExchange en este momento ({error}).
todos ({n})
{n} de {total}
de {low} a {n} de {total}
ninguno
{n} disponibles, {credits} créditos
Mostrar los cromos que faltan en el bot de intercambio (SteamCardExchange)
La lista de insignias muestra
todas las insignias
solo con cromos en el bot
solo si el bot tiene todos los cromos que faltan
Con este filtro: cromos que faltan como máximo (0 = da igual)
Con este filtro: créditos por cromo como máximo (0 = da igual)
Consultar el bot cada vez que se cargan las insignias
«Cromos que faltan» también lee la página del juego en el bot
Usar las existencias del bot durante (horas)
""",
"it": """
Controlla il bot di scambio
Apri presso il bot di scambio
SteamTradeMatcher
Presso il bot di scambio
Il bot di SteamCardExchange scambia carte con crediti che ottieni per le tue carte. Il programma mostra solo le sue scorte e non invia mai un'offerta di scambio. Lo scambio lo fai tu sul sito. Nessun dato dell'account viene inviato.
Chiedo a SteamCardExchange …
Bot di scambio: ha carte mancanti per {some} medaglie e tutte quelle mancanti per {complete}. Aggiornato alle {time}.
SteamCardExchange non è raggiungibile al momento ({error}).
tutte ({n})
{n} di {total}
da {low} a {n} di {total}
nessuna
{n} disponibili, {credits} crediti
Mostra le carte mancanti presso il bot di scambio (SteamCardExchange)
L'elenco delle medaglie mostra
tutte le medaglie
solo con carte presso il bot
solo se il bot ha tutte le carte mancanti
Con questo filtro: carte mancanti al massimo (0 = qualsiasi)
Con questo filtro: crediti per carta al massimo (0 = qualsiasi)
Controlla il bot a ogni caricamento delle medaglie
"Carte mancanti" legge anche la pagina del gioco presso il bot
Usa le scorte del bot per (ore)
""",
"pt-BR": """
Consultar o bot de troca
Abrir no bot de troca
SteamTradeMatcher
No bot de troca
O bot do SteamCardExchange troca cartas por créditos que você recebe pelas suas próprias cartas. O programa só mostra o estoque dele e nunca envia uma proposta de troca. Você mesmo troca no site. Nenhum dado da conta é enviado para lá.
Consultando o SteamCardExchange …
Bot de troca: tem cartas que faltam para {some} insígnias e todas as que faltam para {complete}. Dados das {time}.
Não é possível acessar o SteamCardExchange agora ({error}).
todas ({n})
{n} de {total}
de {low} a {n} de {total}
nenhuma
{n} em estoque, {credits} créditos
Mostrar as cartas que faltam no bot de troca (SteamCardExchange)
A lista de insígnias mostra
todas as insígnias
só com cartas no bot
só se o bot tiver todas as cartas que faltam
Com este filtro: máximo de cartas que faltam (0 = qualquer)
Com este filtro: máximo de créditos por carta (0 = qualquer)
Consultar o bot sempre que as insígnias forem carregadas
“Cartas que faltam” também lê a página do jogo no bot
Usar o estoque do bot por (horas)
""",
"nl": """
Bij de ruilbot kijken
Openen bij de ruilbot
SteamTradeMatcher
Bij de ruilbot
De bot van SteamCardExchange ruilt kaarten tegen tegoed dat je voor je eigen kaarten krijgt. Het programma toont alleen zijn voorraad en verstuurt nooit een ruilaanbod. Ruilen doe je zelf op de site. Er gaan geen accountgegevens heen.
SteamCardExchange wordt gevraagd …
Ruilbot: heeft ontbrekende kaarten voor {some} badges en alle ontbrekende kaarten voor {complete}. Stand van {time}.
SteamCardExchange is nu niet bereikbaar ({error}).
alle {n}
{n} van {total}
{low} tot {n} van {total}
geen
{n} op voorraad, {credits} tegoed
Ontbrekende kaarten bij de ruilbot tonen (SteamCardExchange)
De badgelijst toont
alle badges
alleen met kaarten bij de ruilbot
alleen als de ruilbot alle ontbrekende kaarten heeft
Met dit filter: hoogstens ontbrekende kaarten (0 = maakt niet uit)
Met dit filter: hoogstens tegoed per kaart (0 = maakt niet uit)
De ruilbot vragen telkens als de badges worden geladen
“Ontbrekende kaarten” leest ook de pagina van het spel bij de ruilbot
De voorraad van de ruilbot gebruiken gedurende (uren)
""",
"pl": """
Sprawdź u bota wymiany
Otwórz u bota wymiany
SteamTradeMatcher
U bota wymiany
Bot SteamCardExchange wymienia karty na kredyty, które dostajesz za własne karty. Program tylko pokazuje jego zapas i nigdy nie wysyła oferty wymiany. Wymieniasz samodzielnie na stronie. Dane konta tam nie trafiają.
Pytam SteamCardExchange …
Bot wymiany: ma brakujące karty do {some} odznak, a wszystkie brakujące do {complete}. Stan z {time}.
SteamCardExchange jest teraz nieosiągalny ({error}).
wszystkie ({n})
{n} z {total}
od {low} do {n} z {total}
brak
w zapasie: {n}, kredyty: {credits}
Pokazuj brakujące karty u bota wymiany (SteamCardExchange)
Lista odznak pokazuje
wszystkie odznaki
tylko z kartami u bota
tylko gdy bot ma wszystkie brakujące karty
Z tym filtrem: najwięcej brakujących kart (0 = dowolnie)
Z tym filtrem: najwięcej kredytów za kartę (0 = dowolnie)
Pytaj bota przy każdym wczytaniu odznak
„Brakujące karty” czyta też stronę gry u bota
Używaj zapasu bota przez (godziny)
""",
"ru": """
Проверить у бота обмена
Открыть у бота обмена
SteamTradeMatcher
У бота обмена
Бот SteamCardExchange меняет карточки на кредиты, которые вы получаете за свои карточки. Программа только показывает его запас и никогда не отправляет предложение обмена. Вы меняетесь сами на сайте. Данные аккаунта туда не передаются.
Запрос к SteamCardExchange …
Бот обмена: недостающие карточки есть для значков: {some}, все недостающие — для {complete}. Данные на {time}.
SteamCardExchange сейчас недоступен ({error}).
все ({n})
{n} из {total}
от {low} до {n} из {total}
нет
в наличии: {n}, кредитов: {credits}
Показывать недостающие карточки у бота обмена (SteamCardExchange)
Список значков показывает
все значки
только с карточками у бота
только если у бота есть все недостающие карточки
С этим фильтром: недостающих карточек не больше (0 = неважно)
С этим фильтром: кредитов за карточку не больше (0 = неважно)
Спрашивать бота при каждой загрузке значков
«Недостающие карточки» также читает страницу игры у бота
Использовать запас бота в течение (часов)
""",
"uk": """
Перевірити в бота обміну
Відкрити в бота обміну
SteamTradeMatcher
У бота обміну
Бот SteamCardExchange міняє картки на кредити, які ви отримуєте за власні картки. Програма лише показує його запас і ніколи не надсилає пропозицію обміну. Ви міняєтеся самі на сайті. Дані облікового запису туди не передаються.
Запит до SteamCardExchange …
Бот обміну: відсутні картки є для значків: {some}, усі відсутні — для {complete}. Дані на {time}.
SteamCardExchange зараз недоступний ({error}).
усі ({n})
{n} із {total}
від {low} до {n} із {total}
немає
у наявності: {n}, кредитів: {credits}
Показувати відсутні картки в бота обміну (SteamCardExchange)
Список значків показує
усі значки
лише з картками в бота
лише якщо бот має всі відсутні картки
З цим фільтром: відсутніх карток не більше (0 = байдуже)
З цим фільтром: кредитів за картку не більше (0 = байдуже)
Запитувати бота під час кожного завантаження значків
«Картки, яких бракує» також читає сторінку гри в бота
Використовувати запас бота протягом (годин)
""",
"tr": """
Takas botuna bak
Takas botunda aç
SteamTradeMatcher
Takas botunda
SteamCardExchange botu, kendi kartların için aldığın kredilerle kart takas eder. Program yalnızca botun stokunu gösterir ve asla takas teklifi göndermez. Takası sitede kendin yaparsın. Oraya hesap verisi gitmez.
SteamCardExchange'e soruluyor …
Takas botu: {some} rozet için eksik kartlar var, {complete} rozet için eksiklerin hepsi var. Saat {time} itibarıyla.
SteamCardExchange'e şu anda ulaşılamıyor ({error}).
hepsi ({n})
{n} / {total}
{low} ile {n} arası / {total}
yok
stokta {n}, {credits} kredi
Takas botundaki eksik kartları göster (SteamCardExchange)
Rozet listesi şunları gösterir
tüm rozetler
yalnızca takas botunda kartı olanlar
yalnızca bot tüm eksik kartlara sahipse
Bu filtreyle: en fazla eksik kart (0 = fark etmez)
Bu filtreyle: kart başına en fazla kredi (0 = fark etmez)
Rozetler her yüklendiğinde takas botuna sor
“Eksik kartlar” botun oyun sayfasını da okur
Botun stokunu kullanma süresi (saat)
""",
"ja": """
交換ボットを確認
交換ボットで開く
SteamTradeMatcher
交換ボット
SteamCardExchangeのボットは、自分のカードで得たクレジットとカードを交換します。このアプリは在庫を表示するだけで、トレードオファーは送信しません。交換はサイトで自分で行います。アカウント情報は送られません。
SteamCardExchangeに問い合わせ中 …
交換ボット：不足カードがあるバッジ {some} 個、不足分がすべて揃うバッジ {complete} 個。{time} 時点。
SteamCardExchangeに今は接続できません（{error}）。
すべて（{n}）
{total} 枚中 {n} 枚
{total} 枚中 {low}～{n} 枚
なし
在庫 {n}、{credits} クレジット
交換ボットにある不足カードを表示（SteamCardExchange）
バッジ一覧の表示
すべてのバッジ
交換ボットにカードがあるものだけ
不足カードがすべてボットにあるものだけ
このフィルターでの不足カードの上限（0 = 制限なし）
このフィルターでの1枚あたりクレジットの上限（0 = 制限なし）
バッジを読み込むたびに交換ボットも確認
「足りないカード」でボットのゲームページも読む
ボットの在庫を使う時間（時間）
""",
"zh-CN": """
查询交换机器人
在交换机器人处打开
SteamTradeMatcher
交换机器人
SteamCardExchange 的机器人用积分交换卡牌，积分来自你自己的卡牌。本程序只显示它的库存，绝不发送交易报价。交换由你自己在网站上完成。不会向那里发送任何账户数据。
正在询问 SteamCardExchange …
交换机器人：有 {some} 个徽章的缺失卡牌，其中 {complete} 个可以全部补齐。截至 {time}。
目前无法连接 SteamCardExchange（{error}）。
全部 {n} 张
{total} 张中的 {n} 张
{total} 张中的 {low} 至 {n} 张
没有
库存 {n}，{credits} 积分
显示交换机器人处的缺失卡牌（SteamCardExchange）
徽章列表显示
所有徽章
仅机器人有卡牌的徽章
仅机器人有全部缺失卡牌的徽章
使用此筛选时：最多缺失卡牌数（0 = 不限）
使用此筛选时：每张卡牌最多积分（0 = 不限）
每次载入徽章时也查询交换机器人
“缺少的卡牌”同时读取机器人的游戏页面
机器人库存有效时间（小时）
""",
"zh-TW": """
查詢交換機器人
在交換機器人處開啟
SteamTradeMatcher
交換機器人
SteamCardExchange 的機器人用點數交換卡片，點數來自你自己的卡片。本程式只顯示它的庫存，絕不傳送交易提案。交換由你自己在網站上完成。不會向那裡傳送任何帳戶資料。
正在詢問 SteamCardExchange …
交換機器人：有 {some} 個徽章的缺少卡片，其中 {complete} 個可以全部補齊。截至 {time}。
目前無法連線到 SteamCardExchange（{error}）。
全部 {n} 張
{total} 張中的 {n} 張
{total} 張中的 {low} 至 {n} 張
沒有
庫存 {n}，{credits} 點數
顯示交換機器人處的缺少卡片（SteamCardExchange）
徽章清單顯示
所有徽章
僅機器人有卡片的徽章
僅機器人有全部缺少卡片的徽章
使用此篩選時：最多缺少卡片數（0 = 不限）
使用此篩選時：每張卡片最多點數（0 = 不限）
每次載入徽章時也查詢交換機器人
「缺少的卡片」同時讀取機器人的遊戲頁面
機器人庫存有效時間（小時）
""",
"ko": """
교환 봇 확인
교환 봇에서 열기
SteamTradeMatcher
교환 봇
SteamCardExchange 봇은 내 카드로 받은 크레딧으로 카드를 교환합니다. 이 프로그램은 재고만 보여 주며 거래 제안을 절대 보내지 않습니다. 교환은 사이트에서 직접 합니다. 계정 정보는 전송되지 않습니다.
SteamCardExchange에 문의 중 …
교환 봇: 부족한 카드가 있는 배지 {some}개, 부족한 카드가 모두 있는 배지 {complete}개. {time} 기준.
지금 SteamCardExchange에 연결할 수 없습니다 ({error}).
모두 ({n})
{total}장 중 {n}장
{total}장 중 {low}~{n}장
없음
재고 {n}, {credits} 크레딧
교환 봇에 있는 부족한 카드 표시 (SteamCardExchange)
배지 목록에 표시
모든 배지
교환 봇에 카드가 있는 배지만
부족한 카드가 모두 봇에 있는 배지만
이 필터에서 부족한 카드 최대 수 (0 = 상관없음)
이 필터에서 카드당 최대 크레딧 (0 = 상관없음)
배지를 불러올 때마다 교환 봇도 확인
“없는 카드”에서 봇의 게임 페이지도 읽기
봇 재고 사용 시간 (시간)
""",
"ar": """
السؤال لدى بوت التبادل
فتح لدى بوت التبادل
SteamTradeMatcher
لدى بوت التبادل
يبادل بوت SteamCardExchange البطاقات مقابل رصيد تحصل عليه لقاء بطاقاتك. يعرض البرنامج مخزونه فقط ولا يرسل أي عرض تبادل أبدًا. تتم المبادلة بنفسك على الموقع. لا تُرسل أي بيانات حساب إليه.
جارٍ سؤال SteamCardExchange …
بوت التبادل: لديه بطاقات ناقصة لعدد {some} من الشارات، وكل البطاقات الناقصة لعدد {complete}. حتى الساعة {time}.
لا يمكن الوصول إلى SteamCardExchange الآن ({error}).
الكل ({n})
{n} من {total}
من {low} إلى {n} من {total}
لا شيء
المتوفر {n}، الرصيد {credits}
عرض البطاقات الناقصة لدى بوت التبادل (SteamCardExchange)
تعرض قائمة الشارات
كل الشارات
فقط ما له بطاقات لدى البوت
فقط إذا كانت كل البطاقات الناقصة لدى البوت
مع هذا المرشح: أقصى عدد للبطاقات الناقصة (0 = لا يهم)
مع هذا المرشح: أقصى رصيد لكل بطاقة (0 = لا يهم)
سؤال البوت عند كل تحميل للشارات
«البطاقات الناقصة» يقرأ أيضًا صفحة اللعبة لدى البوت
مدة استخدام مخزون البوت (ساعات)
""",
"hi": """
ट्रेड बॉट से पूछें
ट्रेड बॉट पर खोलें
SteamTradeMatcher
ट्रेड बॉट पर
SteamCardExchange का बॉट कार्ड के बदले क्रेडिट लेता है, जो आपको अपने कार्ड देने पर मिलते हैं। प्रोग्राम केवल उसका स्टॉक दिखाता है और कभी ट्रेड ऑफ़र नहीं भेजता। अदला-बदली आप ख़ुद साइट पर करते हैं। वहाँ खाते का कोई डेटा नहीं जाता।
SteamCardExchange से पूछा जा रहा है …
ट्रेड बॉट: {some} बैज के लिए कम पड़ रहे कार्ड हैं, {complete} के लिए सभी। समय {time}।
SteamCardExchange से अभी संपर्क नहीं हो पा रहा ({error})।
सभी {n}
{total} में से {n}
{total} में से {low} से {n}
कोई नहीं
स्टॉक में {n}, {credits} क्रेडिट
ट्रेड बॉट पर मौजूद कम पड़ रहे कार्ड दिखाएँ (SteamCardExchange)
बैज सूची दिखाती है
सभी बैज
केवल जिनके कार्ड बॉट के पास हैं
केवल जब बॉट के पास सभी कम पड़ रहे कार्ड हों
इस फ़िल्टर के साथ: अधिकतम कम कार्ड (0 = कोई भी)
इस फ़िल्टर के साथ: प्रति कार्ड अधिकतम क्रेडिट (0 = कोई भी)
हर बार बैज लोड होने पर बॉट से भी पूछें
“छूटे हुए कार्ड” बॉट का गेम पेज भी पढ़ता है
बॉट के स्टॉक का उपयोग (घंटे)
""",
}


def _block(lang: str) -> dict[str, str]:
    lines = _BLOCKS[lang].strip("\n").split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"i18n_trade: {lang} has {len(lines)} texts instead of {len(KEYS)}")
    return dict(zip(KEYS, lines))


TEXTS = {lang: _block(lang) for lang in _BLOCKS}
