"""Texts of the caches of v4.5.7 in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of :data:`KEYS`. ``flutter_preview/lib/core/kept_texts.dart`` and the l10n
tables of the Flutter app are generated from here (``packaging/kept_l10n.py``).
"""
from __future__ import annotations

KEYS = """
kept_from
cache_name_library_cache cache_desc_library_cache
cache_name_family cache_desc_family
cache_name_wishlist_cache cache_desc_wishlist_cache
cache_name_inventory_cache cache_desc_inventory_cache
cache_name_market_prices cache_desc_market_prices
cache_name_trade_stock cache_desc_trade_stock
cache_name_mod_releases cache_desc_mod_releases
cache_name_store_pictures cache_desc_store_pictures
""".split()

_LINES = {
    "en": """
from the cache ({age} old)
Game list
Your library with hours and achievement counts. The overview shows it right after the start, until Steam has answered. Runs always wait for the fresh list.
Steam Family
Members and shared games of your Steam Family. Asked again after some hours.
Wishlist
Your wishlist with the last prices, so that the window is not empty when it opens. Every check renews it.
Inventory
Items, badges, own listings and booster packs. Shown at once; before anything is sold, Steam is asked again.
Market prices
The last prices and buy orders of the Steam market. Old ones are asked for again before a sale.
Stock of the trading bot
Which cards the trading bot has in stock and what they cost there.
Newest mod versions
Which version of every mod is the newest one on GitHub. Asked twice a day; an installation always asks anew.
Game pictures
The pictures of all lists in all windows, in a file of their own (store_pictures.db). "Refresh" only looks for missing and changed ones.
""",
    "de": """
aus dem Cache ({age} alt)
Spieleliste
Deine Bibliothek mit Stunden und Achievement-Zahlen. Die Übersicht zeigt sie gleich nach dem Start, bis Steam geantwortet hat. Gestartet wird immer erst mit der frischen Liste.
Steam-Familie
Mitglieder und geteilte Spiele deiner Steam-Familie. Wird nach einigen Stunden neu gefragt.
Wunschliste
Deine Wunschliste mit den letzten Preisen, damit das Fenster beim Öffnen nicht leer ist. Jede Prüfung erneuert sie.
Inventar
Gegenstände, Abzeichen, eigene Angebote und Booster-Packs. Sofort zu sehen; bevor etwas verkauft wird, wird Steam noch einmal gefragt.
Marktpreise
Die letzten Preise und Kaufaufträge vom Steam-Markt. Alte werden vor einem Verkauf neu abgefragt.
Bestand des Tauschbots
Welche Karten der Tauschbot vorrätig hat und was sie dort kosten.
Neueste Mod-Versionen
Welche Version jeder Mod auf GitHub die neueste ist. Wird zweimal am Tag gefragt, beim Installieren immer frisch.
Spielbilder
Die Bilder aller Listen in allen Fenstern, in einer eigenen Datei (store_pictures.db). „Aktualisieren“ sucht nur fehlende und geänderte.
""",
    "fr": """
depuis le cache (il y a {age})
Liste des jeux
Ta bibliothèque avec les heures et les succès. L'aperçu la montre dès le démarrage, jusqu'à la réponse de Steam. Les lancements attendent toujours la liste à jour.
Famille Steam
Membres et jeux partagés de ta famille Steam. Redemandés après quelques heures.
Liste de souhaits
Ta liste de souhaits avec les derniers prix, pour que la fenêtre ne soit pas vide à l'ouverture. Chaque vérification la renouvelle.
Inventaire
Objets, badges, offres en cours et paquets de cartes. Visibles aussitôt ; avant toute vente, Steam est de nouveau interrogé.
Prix du marché
Les derniers prix et ordres d'achat du marché Steam. Les anciens sont redemandés avant une vente.
Stock du bot d'échange
Les cartes que le bot d'échange a en stock et leur prix.
Dernières versions des mods
La version la plus récente de chaque mod sur GitHub. Demandée deux fois par jour, et toujours de nouveau à l'installation.
Images des jeux
Les images de toutes les listes de toutes les fenêtres, dans un fichier à part (store_pictures.db). « Actualiser » ne cherche que les images manquantes ou modifiées.
""",
    "es": """
de la caché (hace {age})
Lista de juegos
Tu biblioteca con horas y logros. El resumen la muestra nada más arrancar, hasta que Steam responde. Los inicios siempre esperan a la lista nueva.
Familia de Steam
Miembros y juegos compartidos de tu familia de Steam. Se vuelve a preguntar tras unas horas.
Lista de deseados
Tu lista de deseados con los últimos precios, para que la ventana no se abra vacía. Cada comprobación la renueva.
Inventario
Artículos, insignias, ofertas propias y paquetes de cromos. Se ven al instante; antes de vender algo se vuelve a preguntar a Steam.
Precios del mercado
Los últimos precios y órdenes de compra del mercado de Steam. Los antiguos se vuelven a pedir antes de una venta.
Existencias del bot de intercambio
Qué cromos tiene el bot de intercambio y cuánto cuestan allí.
Últimas versiones de los mods
Qué versión de cada mod es la más nueva en GitHub. Se pregunta dos veces al día; al instalar, siempre de nuevo.
Imágenes de juegos
Las imágenes de todas las listas en todas las ventanas, en un archivo propio (store_pictures.db). «Actualizar» solo busca las que faltan o han cambiado.
""",
    "it": """
dalla cache ({age} fa)
Elenco dei giochi
La tua libreria con ore e achievement. La panoramica la mostra subito dopo l'avvio, finché Steam non risponde. Gli avvii aspettano sempre l'elenco aggiornato.
Famiglia di Steam
Membri e giochi condivisi della tua famiglia di Steam. Richiesti di nuovo dopo qualche ora.
Lista dei desideri
La tua lista dei desideri con gli ultimi prezzi, così la finestra non si apre vuota. Ogni controllo la rinnova.
Inventario
Oggetti, medaglie, proprie offerte e pacchetti di carte. Visibili subito; prima di ogni vendita si chiede di nuovo a Steam.
Prezzi del mercato
Gli ultimi prezzi e ordini d'acquisto del mercato di Steam. Quelli vecchi vengono richiesti di nuovo prima di una vendita.
Scorte del bot di scambio
Quali carte ha il bot di scambio e quanto costano lì.
Ultime versioni delle mod
Qual è la versione più recente di ogni mod su GitHub. Chiesta due volte al giorno; all'installazione sempre di nuovo.
Immagini dei giochi
Le immagini di tutti gli elenchi in tutte le finestre, in un file a parte (store_pictures.db). «Aggiorna» cerca solo quelle mancanti o cambiate.
""",
    "pt-BR": """
do cache (há {age})
Lista de jogos
Sua biblioteca com horas e conquistas. A visão geral a mostra logo após iniciar, até a Steam responder. As execuções sempre esperam a lista nova.
Família Steam
Membros e jogos compartilhados da sua família Steam. Consultados de novo após algumas horas.
Lista de desejos
Sua lista de desejos com os últimos preços, para a janela não abrir vazia. Cada verificação a renova.
Inventário
Itens, insígnias, ofertas próprias e pacotes de cartas. Aparecem na hora; antes de vender algo, a Steam é consultada de novo.
Preços do mercado
Os últimos preços e ordens de compra do mercado Steam. Os antigos são consultados de novo antes de uma venda.
Estoque do bot de trocas
Quais cartas o bot de trocas tem e quanto custam lá.
Versões mais novas dos mods
Qual versão de cada mod é a mais nova no GitHub. Consultada duas vezes por dia; ao instalar, sempre de novo.
Imagens dos jogos
As imagens de todas as listas em todas as janelas, em um arquivo próprio (store_pictures.db). "Atualizar" só procura as que faltam ou mudaram.
""",
    "nl": """
uit de cache ({age} oud)
Spellenlijst
Je bibliotheek met uren en prestaties. Het overzicht toont hem meteen na de start, tot Steam heeft geantwoord. Starten wacht altijd op de verse lijst.
Steam-gezin
Leden en gedeelde spellen van je Steam-gezin. Wordt na enkele uren opnieuw gevraagd.
Verlanglijst
Je verlanglijst met de laatste prijzen, zodat het venster niet leeg opent. Elke controle vernieuwt hem.
Inventaris
Voorwerpen, badges, eigen aanbiedingen en boosterpacks. Meteen te zien; voordat er iets wordt verkocht, wordt Steam opnieuw gevraagd.
Marktprijzen
De laatste prijzen en kooporders van de Steam-markt. Oude worden voor een verkoop opnieuw gevraagd.
Voorraad van de ruilbot
Welke kaarten de ruilbot op voorraad heeft en wat ze daar kosten.
Nieuwste modversies
Welke versie van elke mod de nieuwste is op GitHub. Wordt twee keer per dag gevraagd, bij installeren altijd opnieuw.
Spelafbeeldingen
De afbeeldingen van alle lijsten in alle vensters, in een eigen bestand (store_pictures.db). "Vernieuwen" zoekt alleen ontbrekende en gewijzigde.
""",
    "pl": """
z pamięci podręcznej (sprzed {age})
Lista gier
Twoja biblioteka z godzinami i osiągnięciami. Przegląd pokazuje ją zaraz po starcie, dopóki Steam nie odpowie. Uruchamianie zawsze czeka na świeżą listę.
Rodzina Steam
Członkowie i współdzielone gry Twojej rodziny Steam. Ponowne pytanie po kilku godzinach.
Lista życzeń
Twoja lista życzeń z ostatnimi cenami, aby okno nie otwierało się puste. Każde sprawdzenie ją odświeża.
Ekwipunek
Przedmioty, odznaki, własne oferty i zestawy dodatkowe. Widoczne od razu; przed każdą sprzedażą Steam jest pytany ponownie.
Ceny rynkowe
Ostatnie ceny i zlecenia kupna z rynku Steam. Stare są pobierane ponownie przed sprzedażą.
Zapas bota wymiany
Które karty bot wymiany ma na stanie i ile tam kosztują.
Najnowsze wersje modów
Która wersja każdego moda jest najnowsza na GitHubie. Sprawdzane dwa razy dziennie, przy instalacji zawsze od nowa.
Obrazki gier
Obrazki wszystkich list we wszystkich oknach, w osobnym pliku (store_pictures.db). „Odśwież” szuka tylko brakujących i zmienionych.
""",
    "ru": """
из кэша (возраст: {age})
Список игр
Ваша библиотека с часами и достижениями. Обзор показывает её сразу после запуска, пока Steam не ответит. Запуск игр всегда ждёт свежего списка.
Семья Steam
Участники и общие игры вашей семьи Steam. Запрашиваются снова через несколько часов.
Список желаемого
Ваш список желаемого с последними ценами, чтобы окно не открывалось пустым. Каждая проверка его обновляет.
Инвентарь
Предметы, значки, свои лоты и наборы карточек. Видны сразу; перед любой продажей Steam спрашивается снова.
Цены торговой площадки
Последние цены и заявки на покупку с площадки Steam. Старые запрашиваются снова перед продажей.
Запас бота обмена
Какие карточки есть у бота обмена и сколько они там стоят.
Новейшие версии модов
Какая версия каждого мода на GitHub самая новая. Проверяется дважды в день, при установке всегда заново.
Картинки игр
Картинки всех списков во всех окнах, в отдельном файле (store_pictures.db). «Обновить» ищет только недостающие и изменённые.
""",
    "uk": """
з кешу (вік: {age})
Список ігор
Ваша бібліотека з годинами та досягненнями. Огляд показує її одразу після запуску, доки Steam не відповість. Запуск ігор завжди чекає на свіжий список.
Родина Steam
Учасники та спільні ігри вашої родини Steam. Запитуються знову за кілька годин.
Список бажаного
Ваш список бажаного з останніми цінами, щоб вікно не відкривалося порожнім. Кожна перевірка його оновлює.
Інвентар
Предмети, значки, власні лоти та набори карток. Видно одразу; перед будь-яким продажем Steam запитується знову.
Ціни ринку
Останні ціни та заявки на купівлю з ринку Steam. Старі запитуються знову перед продажем.
Запас бота обміну
Які картки має бот обміну і скільки вони там коштують.
Найновіші версії модів
Яка версія кожного мода на GitHub найновіша. Перевіряється двічі на день, під час встановлення завжди заново.
Зображення ігор
Зображення всіх списків у всіх вікнах, в окремому файлі (store_pictures.db). «Оновити» шукає лише відсутні та змінені.
""",
    "tr": """
önbellekten ({age} önce)
Oyun listesi
Saatleri ve başarımlarıyla kütüphanen. Genel bakış, Steam yanıt verene kadar onu açılışta hemen gösterir. Başlatmalar her zaman yeni listeyi bekler.
Steam Ailesi
Steam Ailenin üyeleri ve paylaşılan oyunları. Birkaç saat sonra yeniden sorulur.
İstek listesi
Son fiyatlarıyla istek listen; böylece pencere boş açılmaz. Her denetim onu yeniler.
Envanter
Eşyalar, rozetler, kendi ilanların ve takviye paketleri. Hemen görünür; bir şey satılmadan önce Steam'e yeniden sorulur.
Pazar fiyatları
Steam pazarındaki son fiyatlar ve alım emirleri. Eskiler satıştan önce yeniden sorulur.
Takas botunun stoku
Takas botunda hangi kartların bulunduğu ve orada ne kadar tuttukları.
En yeni mod sürümleri
GitHub'da her modun en yeni sürümü. Günde iki kez sorulur, kurulumda her zaman yeniden.
Oyun resimleri
Tüm pencerelerdeki tüm listelerin resimleri, kendi dosyasında (store_pictures.db). "Yenile" yalnızca eksik ve değişmiş olanları arar.
""",
    "ja": """
キャッシュより（{age}前）
ゲーム一覧
プレイ時間と実績数つきのライブラリ。起動直後、Steamが応答するまで概要に表示します。実行は必ず最新の一覧を待ちます。
Steamファミリー
Steamファミリーのメンバーと共有ゲーム。数時間後に再取得します。
ウィッシュリスト
前回の価格つきのウィッシュリスト。ウィンドウを開いたとき空になりません。確認のたびに更新されます。
インベントリ
アイテム、バッジ、自分の出品、ブースターパック。すぐに表示し、販売の前には必ずSteamに再確認します。
マーケット価格
Steamマーケットの前回の価格と買い注文。古いものは販売前に再取得します。
トレードボットの在庫
トレードボットにあるカードとその価格。
MODの最新バージョン
GitHub上の各MODの最新バージョン。1日2回確認し、インストール時は必ず再確認します。
ゲーム画像
すべてのウィンドウのすべてのリストの画像。専用ファイル（store_pictures.db）に保存します。「更新」は不足分と変更分だけを探します。
""",
    "zh-CN": """
来自缓存（{age}前）
游戏列表
您的游戏库，含时长和成就数。启动后概览立即显示它，直到 Steam 回应。运行始终等待最新列表。
Steam 家庭
您的 Steam 家庭的成员和共享游戏。几小时后重新查询。
愿望单
带有上次价格的愿望单，打开窗口时不会是空的。每次检查都会更新。
库存
物品、徽章、自己的上架和补充包。立即显示；出售之前会再次询问 Steam。
市场价格
Steam 市场上次的价格和求购订单。旧数据会在出售前重新查询。
交换机器人的库存
交换机器人有哪些卡牌以及价格。
模组最新版本
每个模组在 GitHub 上的最新版本。每天查询两次，安装时始终重新查询。
游戏图片
所有窗口中所有列表的图片，存放在单独的文件（store_pictures.db）中。“刷新”只查找缺失和已更改的图片。
""",
    "zh-TW": """
來自快取（{age}前）
遊戲清單
您的收藏庫，含時數和成就數。啟動後總覽立即顯示它，直到 Steam 回應。執行一律等待最新清單。
Steam 家庭
您的 Steam 家庭的成員和共享遊戲。數小時後重新查詢。
願望清單
附有上次價格的願望清單，開啟視窗時不會是空的。每次檢查都會更新。
物品庫
物品、徽章、自己的上架和補充包。立即顯示；出售之前會再次詢問 Steam。
市集價格
Steam 市集上次的價格和購買訂單。舊資料會在出售前重新查詢。
交換機器人的庫存
交換機器人有哪些卡片以及價格。
模組最新版本
每個模組在 GitHub 上的最新版本。每天查詢兩次，安裝時一律重新查詢。
遊戲圖片
所有視窗中所有清單的圖片，存放在獨立的檔案（store_pictures.db）中。「重新整理」只尋找缺少和已變更的圖片。
""",
    "ko": """
캐시에서 ({age} 전)
게임 목록
플레이 시간과 도전 과제 수가 담긴 라이브러리입니다. 시작 직후 Steam이 응답할 때까지 개요에 표시됩니다. 실행은 항상 새 목록을 기다립니다.
Steam 가족
Steam 가족의 구성원과 공유 게임입니다. 몇 시간 뒤 다시 조회합니다.
찜 목록
마지막 가격이 담긴 찜 목록으로, 창을 열 때 비어 있지 않습니다. 확인할 때마다 새로 고칩니다.
보관함
아이템, 배지, 내 판매 등록, 부스터 팩입니다. 바로 표시되며, 판매 전에는 Steam에 다시 확인합니다.
장터 가격
Steam 장터의 마지막 가격과 구매 주문입니다. 오래된 값은 판매 전에 다시 조회합니다.
교환 봇 재고
교환 봇이 보유한 카드와 그 가격입니다.
최신 모드 버전
GitHub에 있는 각 모드의 최신 버전입니다. 하루에 두 번 확인하고, 설치할 때는 항상 새로 확인합니다.
게임 이미지
모든 창의 모든 목록에 쓰이는 이미지로, 별도 파일(store_pictures.db)에 있습니다. "새로 고침"은 빠졌거나 바뀐 것만 찾습니다.
""",
    "ar": """
من ذاكرة التخزين المؤقت (عمرها {age})
قائمة الألعاب
مكتبتك مع الساعات وعدد الإنجازات. تعرضها النظرة العامة فور البدء حتى يجيب Steam. التشغيل ينتظر دائمًا القائمة الجديدة.
عائلة Steam
أعضاء عائلتك على Steam والألعاب المشتركة. يُعاد السؤال بعد بضع ساعات.
قائمة الرغبات
قائمة رغباتك مع آخر الأسعار حتى لا تفتح النافذة فارغة. كل فحص يجددها.
المخزون
العناصر والشارات وعروضك وحزم البطاقات. تظهر فورًا، وقبل أي بيع يُسأل Steam من جديد.
أسعار السوق
آخر الأسعار وطلبات الشراء من سوق Steam. القديمة يُعاد طلبها قبل البيع.
مخزون روبوت التبادل
البطاقات المتوفرة لدى روبوت التبادل وأسعارها هناك.
أحدث إصدارات المودات
أحدث إصدار من كل مود على GitHub. يُسأل مرتين يوميًا، وعند التثبيت دائمًا من جديد.
صور الألعاب
صور كل القوائم في كل النوافذ، في ملف خاص بها (store_pictures.db). "تحديث" يبحث فقط عن الناقصة والمتغيرة.
""",
    "hi": """
कैश से ({age} पुराना)
गेम सूची
घंटों और उपलब्धियों के साथ आपकी लाइब्रेरी। Steam के जवाब देने तक ओवरव्यू इसे शुरू होते ही दिखाता है। चलाना हमेशा ताज़ा सूची का इंतज़ार करता है।
Steam परिवार
आपके Steam परिवार के सदस्य और साझा गेम। कुछ घंटों बाद फिर पूछा जाता है।
विशलिस्ट
पिछली कीमतों के साथ आपकी विशलिस्ट, ताकि विंडो खाली न खुले। हर जाँच इसे नया करती है।
इन्वेंटरी
आइटम, बैज, अपनी लिस्टिंग और बूस्टर पैक। तुरंत दिखते हैं; कुछ भी बेचने से पहले Steam से फिर पूछा जाता है।
मार्केट कीमतें
Steam मार्केट की पिछली कीमतें और खरीद ऑर्डर। पुरानी कीमतें बिक्री से पहले फिर पूछी जाती हैं।
ट्रेड बॉट का स्टॉक
ट्रेड बॉट के पास कौन से कार्ड हैं और वहाँ उनकी कीमत क्या है।
मॉड के नए संस्करण
GitHub पर हर मॉड का सबसे नया संस्करण। दिन में दो बार पूछा जाता है, इंस्टॉल करते समय हमेशा नए सिरे से।
गेम की तस्वीरें
सभी विंडो की सभी सूचियों की तस्वीरें, अपनी अलग फ़ाइल (store_pictures.db) में। "रीफ़्रेश" केवल गायब और बदली हुई तस्वीरें खोजता है।
""",
}

LANGS = tuple(_LINES)


def _table(text: str) -> dict[str, str]:
    lines = text.strip("\n").split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"{len(lines)} texts for {len(KEYS)} keys")
    return dict(zip(KEYS, lines))


TEXTS = {lang: _table(text) for lang, text in _LINES.items()}
