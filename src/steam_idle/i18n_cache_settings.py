"""Texts of the cache settings (v4.8.1): every cache option of the program on one page, all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`.
"""
from __future__ import annotations

KEYS = tuple("""
cache_jump cache_index cache_sec_packs cache_sec_facts cache_sec_account cache_inv_autoload cache_inv_hint il_open il_read_now
il_load_prices
""".split())

_LINES = {
    "en": """
Open cache settings
Jump to
Game bundles: the price list
Facts about games: ProtonDB, time to beat, achievement rates
Family, leaderboards and pings
Load the inventory when the Inventory page is opened
Items, prices and history stay in the cache database. The Inventory page opens at once with them, even offline.
Open the history
Read the inventory now
Load price histories
""",
    "de": """
Cache-Einstellungen öffnen
Springen zu
Spielepakete: die Preisliste
Angaben zu Spielen: ProtonDB, Durchspielzeit, Erfolgsquoten
Familie, Ranglisten und Pings
Inventar laden, wenn die Inventar-Seite geöffnet wird
Inhalt, Preise und Verlauf bleiben in der Cache-Datenbank. Die Inventar-Seite öffnet damit sofort, auch ohne Internet.
Verlauf ansehen
Inventar jetzt lesen
Preisverläufe laden
""",
    "fr": """
Ouvrir les réglages du cache
Aller à
Packs de jeux : la liste des prix
Infos sur les jeux : ProtonDB, durée pour finir, taux de succès
Famille, classements et pings
Charger l’inventaire à l’ouverture de la page Inventaire
Contenu, prix et historique restent dans la base de cache. La page Inventaire s’ouvre ainsi aussitôt, même hors ligne.
Voir l’historique
Lire l’inventaire maintenant
Charger l’historique des prix
""",
    "es": """
Abrir los ajustes de caché
Ir a
Paquetes de juegos: la lista de precios
Datos de los juegos: ProtonDB, duración, porcentajes de logros
Familia, clasificaciones y pings
Cargar el inventario al abrir la página Inventario
El contenido, los precios y el historial quedan en la base de datos de caché. Así la página Inventario se abre al momento, incluso sin conexión.
Ver el historial
Leer el inventario ahora
Cargar el historial de precios
""",
    "it": """
Apri le impostazioni della cache
Vai a
Pacchetti di giochi: il listino prezzi
Dati sui giochi: ProtonDB, durata, percentuali degli achievement
Famiglia, classifiche e ping
Carica l’inventario quando si apre la pagina Inventario
Contenuto, prezzi e cronologia restano nel database della cache. Così la pagina Inventario si apre subito, anche offline.
Vedi la cronologia
Leggi l’inventario ora
Carica la cronologia dei prezzi
""",
    "pt-BR": """
Abrir as configurações de cache
Ir para
Pacotes de jogos: a lista de preços
Dados dos jogos: ProtonDB, tempo para zerar, taxas de conquistas
Família, rankings e pings
Carregar o inventário ao abrir a página Inventário
Conteúdo, preços e histórico ficam no banco de dados do cache. Assim a página Inventário abre na hora, mesmo sem internet.
Ver o histórico
Ler o inventário agora
Carregar o histórico de preços
""",
    "nl": """
Cache-instellingen openen
Ga naar
Gamebundels: de prijslijst
Gegevens over games: ProtonDB, speelduur, prestatiepercentages
Familie, ranglijsten en pings
Inventaris laden wanneer de pagina Inventaris wordt geopend
Inhoud, prijzen en verloop blijven in de cachedatabase. De pagina Inventaris opent daarmee meteen, ook zonder internet.
Verloop bekijken
Inventaris nu lezen
Prijsverloop laden
""",
    "pl": """
Otwórz ustawienia pamięci podręcznej
Przejdź do
Pakiety gier: lista cen
Dane o grach: ProtonDB, czas przejścia, odsetki osiągnięć
Rodzina, rankingi i pingi
Wczytuj ekwipunek po otwarciu strony Ekwipunek
Zawartość, ceny i historia zostają w bazie pamięci podręcznej. Dzięki temu strona Ekwipunek otwiera się od razu, także bez internetu.
Pokaż historię
Odczytaj ekwipunek teraz
Wczytaj historię cen
""",
    "ru": """
Открыть настройки кэша
Перейти к
Наборы игр: список цен
Сведения об играх: ProtonDB, время прохождения, доли достижений
Семья, рейтинги и пинги
Загружать инвентарь при открытии страницы «Инвентарь»
Содержимое, цены и история остаются в базе кэша. Поэтому страница «Инвентарь» открывается сразу, даже без интернета.
Посмотреть историю
Прочитать инвентарь сейчас
Загрузить историю цен
""",
    "uk": """
Відкрити налаштування кешу
Перейти до
Набори ігор: список цін
Відомості про ігри: ProtonDB, час проходження, частки досягнень
Сім’я, рейтинги та пінги
Завантажувати інвентар, коли відкрито сторінку «Інвентар»
Вміст, ціни та історія лишаються в базі кешу. Тому сторінка «Інвентар» відкривається одразу, навіть без інтернету.
Переглянути історію
Прочитати інвентар зараз
Завантажити історію цін
""",
    "tr": """
Önbellek ayarlarını aç
Şuraya git
Oyun paketleri: fiyat listesi
Oyun bilgileri: ProtonDB, bitirme süresi, başarım oranları
Aile, sıralamalar ve pingler
Envanter sayfası açılınca envanteri yükle
İçerik, fiyatlar ve geçmiş önbellek veritabanında kalır. Envanter sayfası böylece internet olmadan bile hemen açılır.
Geçmişi göster
Envanteri şimdi oku
Fiyat geçmişini yükle
""",
    "ja": """
キャッシュ設定を開く
移動先
ゲームバンドル：価格リスト
ゲームの情報：ProtonDB、クリア時間、実績の達成率
ファミリー、ランキング、Ping
インベントリページを開いたときに読み込む
内容・価格・履歴はキャッシュのデータベースに残ります。インベントリページはオフラインでもすぐに開きます。
履歴を見る
今すぐインベントリを読み込む
価格の履歴を読み込む
""",
    "zh-CN": """
打开缓存设置
跳转到
游戏捆绑包：价格列表
游戏信息：ProtonDB、通关时长、成就达成率
家庭、排行榜和 Ping
打开“库存”页面时加载库存
内容、价格和历史保存在缓存数据库中。因此“库存”页面即使离线也能立即打开。
查看历史
立即读取库存
加载价格历史
""",
    "zh-TW": """
開啟快取設定
跳至
遊戲組合包：價格清單
遊戲資訊：ProtonDB、通關時長、成就達成率
家庭、排行榜和 Ping
開啟「物品庫」頁面時載入物品庫
內容、價格和歷史保存在快取資料庫中。因此「物品庫」頁面即使離線也能立即開啟。
檢視歷史
立即讀取物品庫
載入價格歷史
""",
    "ko": """
캐시 설정 열기
이동
게임 번들: 가격 목록
게임 정보: ProtonDB, 클리어 시간, 도전 과제 달성률
가족, 순위표, 핑
보관함 페이지를 열 때 보관함 불러오기
내용, 가격, 기록은 캐시 데이터베이스에 남습니다. 그래서 보관함 페이지는 오프라인에서도 바로 열립니다.
기록 보기
지금 보관함 읽기
가격 기록 불러오기
""",
    "ar": """
فتح إعدادات التخزين المؤقت
الانتقال إلى
حزم الألعاب: قائمة الأسعار
معلومات الألعاب: ProtonDB ومدة الإنهاء ونسب الإنجازات
العائلة ولوحات الصدارة وقياسات الاتصال
تحميل المخزون عند فتح صفحة المخزون
يبقى المحتوى والأسعار والسجل في قاعدة بيانات التخزين المؤقت، فتُفتح صفحة المخزون فورًا حتى دون اتصال بالإنترنت.
عرض السجل
قراءة المخزون الآن
تحميل سجل الأسعار
""",
    "hi": """
कैश सेटिंग खोलें
यहाँ जाएँ
गेम बंडल: कीमतों की सूची
गेम की जानकारी: ProtonDB, पूरा करने का समय, उपलब्धि दर
परिवार, रैंकिंग और पिंग
इन्वेंटरी पेज खुलने पर इन्वेंटरी लोड करें
सामग्री, कीमतें और इतिहास कैश डेटाबेस में रहते हैं। इससे इन्वेंटरी पेज बिना इंटरनेट के भी तुरंत खुलता है।
इतिहास देखें
इन्वेंटरी अभी पढ़ें
कीमतों का इतिहास लोड करें
""",
}

TEXTS = {lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _LINES.items()}
