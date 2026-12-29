"""Texts about the wish prices of the wishlist (v3.3.3), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "wp_hint": (
        "Your Steam wishlist with today's prices. Give a game a wish price of its own, or use the rules for all games. When something fits, the program tells you once, on the PC and on the phone. It never buys anything. The wishlist must be public, or a Web API key must be entered.",
        "Deine Steam-Wunschliste mit den heutigen Preisen. Gib einem Spiel seinen eigenen Wunschpreis oder nimm die Regeln für alle Spiele. Passt etwas, sagt das Programm einmal Bescheid, am PC und am Handy. Gekauft wird nie etwas. Die Wunschliste muss öffentlich sein, oder ein Web-API-Key ist eingetragen.",
        "Votre liste de souhaits Steam avec les prix du jour. Donnez à un jeu son propre prix souhaité, ou utilisez les règles pour tous les jeux. Quand quelque chose convient, le programme prévient une fois, sur le PC et sur le téléphone. Il n'achète jamais rien. La liste doit être publique, ou une clé Web API doit être saisie.",
        "Tu lista de deseos de Steam con los precios de hoy. Pon a un juego su propio precio deseado o usa las reglas para todos. Cuando algo encaja, el programa avisa una vez, en el PC y en el móvil. Nunca compra nada. La lista debe ser pública, o debe haber una clave Web API.",
        "La tua lista dei desideri di Steam con i prezzi di oggi. Dai a un gioco un suo prezzo desiderato o usa le regole per tutti. Quando qualcosa va bene, il programma avvisa una volta, sul PC e sul telefono. Non compra mai nulla. La lista deve essere pubblica, oppure serve una chiave Web API.",
        "Sua lista de desejos do Steam com os preços de hoje. Dê a um jogo um preço desejado próprio ou use as regras para todos. Quando algo serve, o programa avisa uma vez, no PC e no celular. Ele nunca compra nada. A lista precisa ser pública, ou é preciso informar uma chave Web API.",
        "Je Steam-verlanglijst met de prijzen van vandaag. Geef een game een eigen wensprijs of gebruik de regels voor alle games. Past er iets, dan meldt het programma dat één keer, op de pc en op de telefoon. Het koopt nooit iets. De verlanglijst moet openbaar zijn, of er moet een Web API-sleutel zijn ingevuld.",
        "Twoja lista życzeń Steam z dzisiejszymi cenami. Nadaj grze własną cenę życzenia albo użyj reguł dla wszystkich gier. Gdy coś pasuje, program powiadamia raz, na PC i na telefonie. Nigdy niczego nie kupuje. Lista musi być publiczna albo trzeba wpisać klucz Web API.",
        "Ваш список желаемого Steam с сегодняшними ценами. Задайте игре свою желаемую цену или используйте правила для всех игр. Когда что-то подходит, программа сообщает один раз, на ПК и на телефоне. Она никогда ничего не покупает. Список должен быть открытым, или нужен ключ Web API.",
        "Ваш список бажаного Steam із сьогоднішніми цінами. Задайте грі власну бажану ціну або використовуйте правила для всіх ігор. Коли щось підходить, програма повідомляє один раз, на ПК і на телефоні. Вона ніколи нічого не купує. Список має бути відкритим, або потрібен ключ Web API.",
        "Bugünkü fiyatlarla Steam istek listeniz. Bir oyuna kendi istek fiyatını verin ya da tüm oyunlar için olan kuralları kullanın. Bir şey uyduğunda program bir kez haber verir, PC'de ve telefonda. Asla bir şey satın almaz. Liste herkese açık olmalı ya da bir Web API anahtarı girilmiş olmalı.",
        "今日の価格付きの Steam ウィッシュリスト。ゲームごとに希望価格を決めるか、全ゲーム共通のルールを使います。条件に合うと、PC とスマホで一度だけ知らせます。購入は一切しません。リストを公開にするか、Web API キーの入力が必要です。",
        "您的 Steam 愿望单和今日价格。可以为单个游戏设定心愿价，也可以使用适用于所有游戏的规则。符合条件时，程序会在电脑和手机上提醒一次。它绝不会购买任何东西。愿望单必须公开，或已填写 Web API 密钥。",
        "您的 Steam 願望單和今日價格。可以為單一遊戲設定心願價，也可以使用適用於所有遊戲的規則。符合條件時，程式會在電腦和手機上提醒一次。它絕不會購買任何東西。願望單必須公開，或已填寫 Web API 金鑰。",
        "오늘 가격이 표시된 Steam 찜 목록입니다. 게임마다 희망 가격을 정하거나 모든 게임에 적용되는 규칙을 쓰세요. 조건에 맞으면 PC와 휴대폰에서 한 번 알려 줍니다. 아무것도 구매하지 않습니다. 찜 목록이 공개되어 있거나 Web API 키가 입력되어 있어야 합니다.",
        "قائمة أمنياتك في Steam بأسعار اليوم. حدّد للعبة سعرًا مرغوبًا خاصًا بها أو استخدم القواعد لكل الألعاب. عندما يناسب شيء ما، يخبرك البرنامج مرة واحدة على الحاسوب والهاتف. لا يشتري شيئًا أبدًا. يجب أن تكون القائمة عامة أو أن يكون مفتاح Web API مُدخلًا.",
        "आज की कीमतों के साथ आपकी Steam विशलिस्ट। किसी गेम को उसकी अपनी मनचाही कीमत दें, या सभी गेम के नियम इस्तेमाल करें। कुछ मेल खाने पर प्रोग्राम एक बार बताता है, PC और फ़ोन पर। यह कभी कुछ नहीं खरीदता। विशलिस्ट सार्वजनिक होनी चाहिए, या Web API कुंजी डाली होनी चाहिए।"),
    "wp_every": (
        "Look every … hours (0 = off)", "Nachsehen alle … Stunden (0 = aus)", "Vérifier toutes les … heures (0 = non)", "Mirar cada … horas (0 = no)", "Controlla ogni … ore (0 = no)", "Verificar a cada … horas (0 = não)",
        "Kijken om de … uur (0 = uit)", "Sprawdzaj co … godzin (0 = wył.)", "Проверять каждые … часов (0 = выкл.)", "Перевіряти кожні … годин (0 = вимк.)", "Her … saatte bir bak (0 = kapalı)", "… 時間ごとに確認（0 = オフ）",
        "每 … 小时查看一次（0 = 关）", "每 … 小時查看一次（0 = 關）", "…시간마다 확인(0 = 끔)", "افحص كل … ساعة (0 = إيقاف)", "हर … घंटे में देखें (0 = बंद)"),
    "wp_min": (
        "All games: from this discount in % (0 = ignore)", "Alle Spiele: ab diesem Rabatt in % (0 = egal)", "Tous les jeux : dès cette réduction en % (0 = ignorer)", "Todos los juegos: desde este descuento en % (0 = ignorar)",
        "Tutti i giochi: da questo sconto in % (0 = ignora)", "Todos os jogos: a partir deste desconto em % (0 = ignorar)", "Alle games: vanaf deze korting in % (0 = negeren)", "Wszystkie gry: od tej zniżki w % (0 = pomiń)",
        "Все игры: от этой скидки в % (0 = не учитывать)", "Усі ігри: від цієї знижки у % (0 = не враховувати)", "Tüm oyunlar: bu indirimden itibaren, % (0 = yok say)", "全ゲーム：この割引率（%）から（0 = 無視）",
        "所有游戏：折扣达到此百分比起（0 = 忽略）", "所有遊戲：折扣達到此百分比起（0 = 忽略）", "모든 게임: 이 할인율(%)부터(0 = 무시)", "كل الألعاب: ابتداءً من هذا الخصم بالنسبة % (0 = تجاهل)", "सभी गेम: इतने % छूट से (0 = अनदेखा)"),
    "wp_max": (
        "All games: or up to this sale price (0 = ignore)", "Alle Spiele: oder bis zu diesem Angebotspreis (0 = egal)", "Tous les jeux : ou jusqu'à ce prix promo (0 = ignorer)", "Todos los juegos: o hasta este precio de oferta (0 = ignorar)",
        "Tutti i giochi: o fino a questo prezzo scontato (0 = ignora)", "Todos os jogos: ou até este preço promocional (0 = ignorar)", "Alle games: of tot deze actieprijs (0 = negeren)", "Wszystkie gry: albo do tej ceny promocyjnej (0 = pomiń)",
        "Все игры: или до этой цены со скидкой (0 = не учитывать)", "Усі ігри: або до цієї ціни зі знижкою (0 = не враховувати)", "Tüm oyunlar: ya da bu indirimli fiyata kadar (0 = yok say)", "全ゲーム：またはこのセール価格まで（0 = 無視）",
        "所有游戏：或折后价不超过（0 = 忽略）", "所有遊戲：或折後價不超過（0 = 忽略）", "모든 게임: 또는 이 할인 가격까지(0 = 무시)", "كل الألعاب: أو حتى سعر العرض هذا (0 = تجاهل)", "सभी गेम: या इस ऑफ़र कीमत तक (0 = अनदेखा)"),
    "wp_scope": (
        "Tell me about", "Bescheid sagen bei", "Me prévenir pour", "Avisarme de", "Avvisami per", "Avisar sobre", "Melden bij", "Powiadamiaj o", "Сообщать о", "Повідомляти про", "Şunları haber ver", "知らせる対象", "提醒范围", "提醒範圍", "알림 대상", "أخبرني عن", "इनके बारे में बताएँ"),
    "wp_scope_all": (
        "all games of the wishlist", "allen Spielen der Wunschliste", "tous les jeux de la liste", "todos los juegos de la lista", "tutti i giochi della lista", "todos os jogos da lista", "alle games van de verlanglijst", "wszystkich grach z listy",
        "всех играх списка", "усі ігри списку", "listedeki tüm oyunlar", "リストの全ゲーム", "愿望单中的所有游戏", "願望單中的所有遊戲", "찜 목록의 모든 게임", "كل ألعاب القائمة", "सूची के सभी गेम"),
    "wp_scope_own": (
        "only games with their own wish price", "nur Spielen mit eigenem Wunschpreis", "seulement les jeux avec leur propre prix souhaité", "solo juegos con su propio precio deseado", "solo i giochi con un loro prezzo desiderato",
        "só jogos com preço desejado próprio", "alleen games met een eigen wensprijs", "tylko grach z własną ceną życzenia", "только играх со своей желаемой ценой", "лише ігри з власною бажаною ціною", "yalnızca kendi istek fiyatı olan oyunlar",
        "希望価格を決めたゲームのみ", "仅设定了心愿价的游戏", "僅設定了心願價的遊戲", "희망 가격을 정한 게임만", "الألعاب ذات السعر المرغوب الخاص فقط", "सिर्फ़ अपनी मनचाही कीमत वाले गेम"),
    "wp_low": (
        "All games: also at the lowest price", "Alle Spiele: auch beim Tiefstpreis", "Tous les jeux : aussi au prix le plus bas", "Todos los juegos: también al precio más bajo", "Tutti i giochi: anche al prezzo più basso", "Todos os jogos: também no menor preço",
        "Alle games: ook bij de laagste prijs", "Wszystkie gry: także przy najniższej cenie", "Все игры: также при самой низкой цене", "Усі ігри: також за найнижчої ціни", "Tüm oyunlar: en düşük fiyatta da", "全ゲーム：最安値のときも",
        "所有游戏：达到最低价时也提醒", "所有遊戲：達到最低價時也提醒", "모든 게임: 최저가일 때도", "كل الألعاب: أيضًا عند أدنى سعر", "सभी गेम: सबसे कम कीमत पर भी"),
    "wp_low_hint": (
        "With your own free IsThereAnyDeal key (Playtime page, prices) this is the lowest price Steam ever asked. Without a key the program compares with the prices it has seen itself, and only speaks up after 30 days of watching.",
        "Mit deinem eigenen kostenlosen IsThereAnyDeal-Schlüssel (Playtime-Seite, Preise) ist das der niedrigste Preis, den es bei Steam je gab. Ohne Schlüssel vergleicht das Programm mit den Preisen, die es selbst gesehen hat, und meldet sich erst nach 30 Tagen Beobachtung.",
        "Avec votre propre clé IsThereAnyDeal gratuite (page Playtime, prix), c'est le prix le plus bas jamais vu sur Steam. Sans clé, le programme compare avec les prix qu'il a vus lui-même et ne prévient qu'après 30 jours d'observation.",
        "Con tu propia clave gratuita de IsThereAnyDeal (página Playtime, precios) es el precio más bajo que hubo en Steam. Sin clave, el programa compara con los precios que ha visto él mismo y solo avisa tras 30 días observando.",
        "Con la tua chiave gratuita di IsThereAnyDeal (pagina Playtime, prezzi) è il prezzo più basso mai visto su Steam. Senza chiave il programma confronta con i prezzi che ha visto da solo e avvisa solo dopo 30 giorni di osservazione.",
        "Com a sua própria chave gratuita do IsThereAnyDeal (página Playtime, preços), é o menor preço que já houve no Steam. Sem chave, o programa compara com os preços que ele mesmo viu e só avisa depois de 30 dias observando.",
        "Met je eigen gratis IsThereAnyDeal-sleutel (Playtime-pagina, prijzen) is dit de laagste prijs die Steam ooit vroeg. Zonder sleutel vergelijkt het programma met de prijzen die het zelf zag, en meldt het zich pas na 30 dagen kijken.",
        "Z własnym darmowym kluczem IsThereAnyDeal (strona Playtime, ceny) to najniższa cena, jaka była na Steam. Bez klucza program porównuje z cenami, które sam widział, i odzywa się dopiero po 30 dniach obserwacji.",
        "С вашим бесплатным ключом IsThereAnyDeal (страница Playtime, цены) это самая низкая цена за всё время в Steam. Без ключа программа сравнивает с ценами, которые видела сама, и сообщает только после 30 дней наблюдения.",
        "З вашим безкоштовним ключем IsThereAnyDeal (сторінка Playtime, ціни) це найнижча ціна за весь час у Steam. Без ключа програма порівнює з цінами, які бачила сама, і повідомляє лише після 30 днів спостереження.",
        "Kendi ücretsiz IsThereAnyDeal anahtarınızla (Playtime sayfası, fiyatlar) bu, Steam'de görülmüş en düşük fiyattır. Anahtar olmadan program kendi gördüğü fiyatlarla karşılaştırır ve ancak 30 günlük izlemeden sonra haber verir.",
        "無料の IsThereAnyDeal キー（Playtime ページの価格）があれば、Steam での過去最安値です。キーがない場合はこのプログラムが見た価格と比べ、30 日間見守った後に初めて知らせます。",
        "填写您自己的免费 IsThereAnyDeal 密钥（Playtime 页面的价格部分）后，这就是 Steam 有史以来的最低价。没有密钥时，程序与自己见过的价格比较，并且观察满 30 天后才会提醒。",
        "填寫您自己的免費 IsThereAnyDeal 金鑰（Playtime 頁面的價格部分）後，這就是 Steam 有史以來的最低價。沒有金鑰時，程式與自己見過的價格比較，並且觀察滿 30 天後才會提醒。",
        "본인의 무료 IsThereAnyDeal 키(Playtime 페이지의 가격)가 있으면 Steam 역대 최저가입니다. 키가 없으면 프로그램이 직접 본 가격과 비교하며 30일 동안 지켜본 뒤에야 알려 줍니다.",
        "مع مفتاح IsThereAnyDeal المجاني الخاص بك (صفحة Playtime، الأسعار) يكون هذا أدنى سعر ظهر على Steam على الإطلاق. من دون مفتاح يقارن البرنامج بالأسعار التي رآها بنفسه ولا يخبرك إلا بعد 30 يومًا من المراقبة.",
        "आपकी अपनी मुफ़्त IsThereAnyDeal कुंजी (Playtime पेज, कीमतें) के साथ यह Steam पर अब तक की सबसे कम कीमत है। कुंजी के बिना प्रोग्राम अपनी देखी कीमतों से तुलना करता है और 30 दिन देखने के बाद ही बताता है।"),
    "wp_low_off": (
        "no", "nein", "non", "no", "no", "não", "nee", "nie", "нет", "ні", "hayır", "いいえ", "否", "否", "아니요", "لا", "नहीं"),
    "wp_low_match": (
        "when it is reached", "wenn er erreicht ist", "quand il est atteint", "cuando se alcanza", "quando viene raggiunto", "quando for atingido", "als die bereikt is", "gdy zostanie osiągnięta", "когда она достигнута", "коли її досягнуто",
        "ulaşıldığında", "並んだとき", "达到时", "達到時", "도달했을 때", "عند بلوغه", "जब वह छू ली जाए"),
    "wp_low_new": (
        "only when it is beaten", "nur wenn er unterboten wird", "seulement quand il est battu", "solo cuando se supera a la baja", "solo quando viene battuto", "só quando for superado para baixo", "alleen als er een nieuwe laagste is",
        "tylko gdy zostanie pobita", "только когда она побита", "лише коли її побито", "yalnızca altına inildiğinde", "更新したときだけ", "仅在创新低时", "僅在創新低時", "더 낮아졌을 때만", "فقط عند النزول تحته", "सिर्फ़ जब उससे भी कम हो"),
    "wp_ends": (
        "Remind me … hours before an offer ends (0 = no)", "… Stunden vor Ende eines Angebots erinnern (0 = nein)", "Rappeler … heures avant la fin d'une offre (0 = non)", "Recordar … horas antes de que acabe una oferta (0 = no)",
        "Ricorda … ore prima della fine di un'offerta (0 = no)", "Lembrar … horas antes do fim de uma oferta (0 = não)", "… uur voor het einde van een aanbieding herinneren (0 = nee)", "Przypomnij … godzin przed końcem oferty (0 = nie)",
        "Напомнить за … часов до конца акции (0 = нет)", "Нагадати за … годин до кінця акції (0 = ні)", "Bir teklif bitmeden … saat önce hatırlat (0 = hayır)", "セール終了の … 時間前に知らせる（0 = しない）", "优惠结束前 … 小时提醒（0 = 否）",
        "優惠結束前 … 小時提醒（0 = 否）", "할인 종료 …시간 전에 알림(0 = 안 함)", "ذكّرني قبل انتهاء العرض بـ … ساعة (0 = لا)", "ऑफ़र खत्म होने से … घंटे पहले याद दिलाएँ (0 = नहीं)"),
    "wp_line_deal": (
        "{name}: {price} instead of {was}", "{name}: {price} statt {was}", "{name} : {price} au lieu de {was}", "{name}: {price} en vez de {was}", "{name}: {price} invece di {was}", "{name}: {price} em vez de {was}", "{name}: {price} in plaats van {was}",
        "{name}: {price} zamiast {was}", "{name}: {price} вместо {was}", "{name}: {price} замість {was}", "{name}: {was} yerine {price}", "{name}：{was} → {price}", "{name}：{price}，原价 {was}", "{name}：{price}，原價 {was}", "{name}: {was} → {price}",
        "{name}: {price} بدلًا من {was}", "{name}: {was} की जगह {price}"),
    "wp_line_wish": (
        "{name}: {price}, your wish price of {wish} is reached", "{name}: {price}, dein Wunschpreis von {wish} ist erreicht", "{name} : {price}, votre prix souhaité de {wish} est atteint", "{name}: {price}, se alcanzó tu precio deseado de {wish}",
        "{name}: {price}, raggiunto il tuo prezzo desiderato di {wish}", "{name}: {price}, seu preço desejado de {wish} foi atingido", "{name}: {price}, je wensprijs van {wish} is bereikt", "{name}: {price}, twoja cena życzenia {wish} została osiągnięta",
        "{name}: {price}, ваша желаемая цена {wish} достигнута", "{name}: {price}, вашу бажану ціну {wish} досягнуто", "{name}: {price}, istek fiyatınız {wish} yakalandı", "{name}：{price}、希望価格 {wish} に届きました", "{name}：{price}，已达到您的心愿价 {wish}",
        "{name}：{price}，已達到您的心願價 {wish}", "{name}: {price}, 희망 가격 {wish}에 도달", "{name}: {price}، تم بلوغ سعرك المرغوب {wish}", "{name}: {price}, आपकी मनचाही कीमत {wish} मिल गई"),
    "wp_line_new": (
        "{name}: {price}, cheaper than ever before", "{name}: {price}, so günstig wie noch nie", "{name} : {price}, moins cher que jamais", "{name}: {price}, más barato que nunca", "{name}: {price}, mai così economico", "{name}: {price}, mais barato do que nunca",
        "{name}: {price}, goedkoper dan ooit", "{name}: {price}, taniej niż kiedykolwiek", "{name}: {price}, дешевле, чем когда-либо", "{name}: {price}, дешевше, ніж будь-коли", "{name}: {price}, hiç olmadığı kadar ucuz", "{name}：{price}、過去最安値を更新",
        "{name}：{price}，创历史新低", "{name}：{price}，創歷史新低", "{name}: {price}, 역대 최저가 경신", "{name}: {price}، أرخص من أي وقت مضى", "{name}: {price}, अब तक का सबसे सस्ता"),
    "wp_line_low": (
        "{name}: {price}, as cheap as its lowest price", "{name}: {price}, wieder auf dem Tiefstpreis", "{name} : {price}, de nouveau à son prix le plus bas", "{name}: {price}, otra vez a su precio más bajo", "{name}: {price}, di nuovo al prezzo più basso",
        "{name}: {price}, de novo no menor preço", "{name}: {price}, weer op de laagste prijs", "{name}: {price}, znów po najniższej cenie", "{name}: {price}, снова по самой низкой цене", "{name}: {price}, знову за найнижчою ціною", "{name}: {price}, yine en düşük fiyatında",
        "{name}：{price}、最安値に並びました", "{name}：{price}，再次达到最低价", "{name}：{price}，再次達到最低價", "{name}: {price}, 다시 최저가", "{name}: {price}، عاد إلى أدنى سعر له", "{name}: {price}, फिर से सबसे कम कीमत पर"),
    "wp_line_ends": (
        "{name}: the offer for {price} ends {date}", "{name}: Das Angebot für {price} endet {date}", "{name} : l'offre à {price} se termine {date}", "{name}: la oferta de {price} acaba {date}", "{name}: l'offerta a {price} finisce {date}",
        "{name}: a oferta de {price} termina {date}", "{name}: de aanbieding voor {price} eindigt {date}", "{name}: oferta za {price} kończy się {date}", "{name}: предложение за {price} заканчивается {date}", "{name}: пропозиція за {price} закінчується {date}",
        "{name}: {price} teklifi {date} tarihinde bitiyor", "{name}：{price} のセールは {date} に終了", "{name}：{price} 的优惠将于 {date} 结束", "{name}：{price} 的優惠將於 {date} 結束", "{name}: {price} 할인이 {date}에 종료", "{name}: ينتهي عرض {price} في {date}",
        "{name}: {price} का ऑफ़र {date} को खत्म"),
    "wp_until": (
        "until {date}", "bis {date}", "jusqu'au {date}", "hasta {date}", "fino al {date}", "até {date}", "tot {date}", "do {date}", "до {date}", "до {date}", "{date} tarihine kadar", "{date} まで", "至 {date}", "至 {date}", "{date}까지", "حتى {date}", "{date} तक"),
    "wp_plain": (
        "{n} offers on your wishlist fit.", "{n} Angebote auf deiner Wunschliste passen.", "{n} offres de votre liste conviennent.", "{n} ofertas de tu lista encajan.", "{n} offerte della tua lista vanno bene.", "{n} ofertas da sua lista servem.",
        "{n} aanbiedingen op je verlanglijst passen.", "Pasujące oferty z listy życzeń: {n}.", "Подходящих предложений в списке желаемого: {n}.", "Пропозицій, що підходять, у списку бажаного: {n}.", "İstek listenizde uyan teklif: {n}.",
        "ウィッシュリストで条件に合うセール：{n} 件", "愿望单中有 {n} 个优惠符合条件。", "願望單中有 {n} 個優惠符合條件。", "찜 목록에서 조건에 맞는 할인 {n}개", "عروض مناسبة في قائمة أمنياتك: {n}.", "आपकी विशलिस्ट के {n} ऑफ़र मेल खाते हैं।"),
    "wp_sum": (
        "{n} games, {sale} on sale, {fits} fit", "{n} Spiele, {sale} im Angebot, {fits} passen", "{n} jeux, {sale} en promo, {fits} conviennent", "{n} juegos, {sale} en oferta, {fits} encajan", "{n} giochi, {sale} in offerta, {fits} vanno bene",
        "{n} jogos, {sale} em oferta, {fits} servem", "{n} games, {sale} in de aanbieding, {fits} passen", "Gry: {n}, w promocji: {sale}, pasuje: {fits}", "Игр: {n}, со скидкой: {sale}, подходит: {fits}", "Ігор: {n}, зі знижкою: {sale}, підходить: {fits}",
        "{n} oyun, {sale} indirimde, {fits} uyuyor", "{n} 本、セール中 {sale} 本、条件一致 {fits} 本", "{n} 个游戏，{sale} 个促销中，{fits} 个符合", "{n} 個遊戲，{sale} 個特價中，{fits} 個符合", "게임 {n}개, 할인 중 {sale}개, 조건 일치 {fits}개",
        "الألعاب: {n}، المخفّضة: {sale}، المناسبة: {fits}", "{n} गेम, {sale} छूट पर, {fits} मेल खाते हैं"),
    "wp_col_low": (
        "Lowest", "Tiefstpreis", "Plus bas", "Más bajo", "Più basso", "Menor", "Laagste", "Najniższa", "Минимум", "Мінімум", "En düşük", "最安値", "最低价", "最低價", "최저가", "الأدنى", "सबसे कम"),
    "wp_col_wish": (
        "My wish", "Mein Wunsch", "Mon souhait", "Mi deseo", "Il mio desiderio", "Meu desejo", "Mijn wens", "Moje życzenie", "Моё желание", "Моє бажання", "İsteğim", "希望", "我的心愿", "我的心願", "내 희망", "رغبتي", "मेरी इच्छा"),
    "wp_set": (
        "Wish price", "Wunschpreis", "Prix souhaité", "Precio deseado", "Prezzo desiderato", "Preço desejado", "Wensprijs", "Cena życzenia", "Желаемая цена", "Бажана ціна", "İstek fiyatı", "希望価格", "心愿价", "心願價", "희망 가격", "السعر المرغوب", "मनचाही कीमत"),
    "wp_most": (
        "At most", "Höchstens", "Au plus", "Como máximo", "Al massimo", "No máximo", "Hoogstens", "Najwyżej", "Не дороже", "Не дорожче", "En fazla", "上限", "最高", "最高", "최대", "بحد أقصى", "ज़्यादा से ज़्यादा"),
    "wp_cut": (
        "From this discount in %", "Ab diesem Rabatt in %", "Dès cette réduction en %", "Desde este descuento en %", "Da questo sconto in %", "A partir deste desconto em %", "Vanaf deze korting in %", "Od tej zniżki w %", "От этой скидки в %", "Від цієї знижки у %",
        "Bu indirimden itibaren, %", "この割引率（%）から", "折扣达到此百分比起", "折扣達到此百分比起", "이 할인율(%)부터", "ابتداءً من هذا الخصم بالنسبة %", "इतने % छूट से"),
    "wp_at_low": (
        "At its lowest price", "Beim Tiefstpreis", "À son prix le plus bas", "A su precio más bajo", "Al suo prezzo più basso", "No seu menor preço", "Op de laagste prijs", "Przy najniższej cenie", "По самой низкой цене", "За найнижчою ціною", "En düşük fiyatında",
        "最安値のとき", "达到最低价时", "達到最低價時", "최저가일 때", "عند أدنى سعر له", "अपनी सबसे कम कीमत पर"),
    "wp_mute": (
        "Never tell me about this game", "Zu diesem Spiel nie etwas melden", "Ne jamais prévenir pour ce jeu", "No avisar nunca de este juego", "Non avvisare mai per questo gioco", "Nunca avisar sobre este jogo", "Nooit iets over deze game melden", "Nigdy nie powiadamiaj o tej grze",
        "Никогда не сообщать об этой игре", "Ніколи не повідомляти про цю гру", "Bu oyun için asla haber verme", "このゲームは知らせない", "从不提醒此游戏", "從不提醒此遊戲", "이 게임은 알리지 않기", "لا تخبرني عن هذه اللعبة أبدًا", "इस गेम के बारे में कभी न बताएँ"),
    "wp_own_hint": (
        "One of these is enough, 0 means it does not count. A game with a wish of its own no longer follows the rules for all games.", "Eins davon genügt, 0 heißt: zählt nicht. Ein Spiel mit eigenem Wunsch folgt nicht mehr den Regeln für alle Spiele.",
        "Un seul suffit, 0 veut dire : ne compte pas. Un jeu avec son propre souhait ne suit plus les règles pour tous les jeux.", "Basta con uno, 0 significa que no cuenta. Un juego con su propio deseo ya no sigue las reglas para todos.",
        "Ne basta uno, 0 vuol dire che non conta. Un gioco con un suo desiderio non segue più le regole per tutti.", "Basta um deles, 0 quer dizer que não conta. Um jogo com desejo próprio não segue mais as regras para todos.",
        "Eén ervan is genoeg, 0 telt niet mee. Een game met een eigen wens volgt de regels voor alle games niet meer.", "Wystarczy jedno z nich, 0 znaczy: nie liczy się. Gra z własnym życzeniem nie podlega już regułom dla wszystkich gier.",
        "Достаточно одного, 0 значит: не учитывать. Игра со своим желанием больше не следует правилам для всех игр.", "Достатньо одного, 0 означає: не враховувати. Гра з власним бажанням більше не підпорядковується правилам для всіх ігор.",
        "Biri yeterli, 0 sayılmaz demektir. Kendi isteği olan oyun artık tüm oyunlar için olan kurallara uymaz.", "どれか一つで十分です。0 は数えません。希望を決めたゲームには全ゲーム共通のルールは使われません。",
        "满足其中一项即可，0 表示不计。设定了心愿的游戏不再遵循适用于所有游戏的规则。", "滿足其中一項即可，0 表示不計。設定了心願的遊戲不再遵循適用於所有遊戲的規則。",
        "하나만 맞으면 됩니다. 0은 적용 안 함입니다. 희망을 따로 정한 게임에는 모든 게임용 규칙이 적용되지 않습니다.", "يكفي واحد منها، و0 يعني أنه لا يُحتسب. اللعبة ذات الرغبة الخاصة لا تتبع بعد ذلك القواعد لكل الألعاب.",
        "इनमें से एक काफ़ी है, 0 यानी नहीं गिना जाएगा। अपनी इच्छा वाला गेम फिर सभी गेम के नियम नहीं मानता।"),
    "wp_clear": (
        "Remove wish", "Wunsch entfernen", "Retirer le souhait", "Quitar deseo", "Rimuovi desiderio", "Remover desejo", "Wens verwijderen", "Usuń życzenie", "Убрать желание", "Прибрати бажання", "İsteği kaldır", "希望を削除", "移除心愿", "移除心願", "희망 삭제", "إزالة الرغبة", "इच्छा हटाएँ"),
    "wp_today": (
        "Today: {price}", "Heute: {price}", "Aujourd'hui : {price}", "Hoy: {price}", "Oggi: {price}", "Hoje: {price}", "Vandaag: {price}", "Dziś: {price}", "Сегодня: {price}", "Сьогодні: {price}", "Bugün: {price}", "今日：{price}", "今日：{price}", "今日：{price}", "오늘: {price}",
        "اليوم: {price}", "आज: {price}"),
    "wp_low_ever": (
        "Lowest price ever: {price}", "Tiefstpreis aller Zeiten: {price}", "Prix le plus bas de tous les temps : {price}", "Precio más bajo de la historia: {price}", "Prezzo più basso di sempre: {price}", "Menor preço de todos os tempos: {price}", "Laagste prijs ooit: {price}",
        "Najniższa cena w historii: {price}", "Самая низкая цена за всё время: {price}", "Найнижча ціна за весь час: {price}", "Tüm zamanların en düşük fiyatı: {price}", "過去最安値：{price}", "历史最低价：{price}", "歷史最低價：{price}", "역대 최저가: {price}", "أدنى سعر على الإطلاق: {price}",
        "अब तक की सबसे कम कीमत: {price}"),
    "wp_low_seen": (
        "Lowest price seen since {date}: {price}", "Tiefstpreis, gesehen seit {date}: {price}", "Prix le plus bas vu depuis {date} : {price}", "Precio más bajo visto desde {date}: {price}", "Prezzo più basso visto dal {date}: {price}", "Menor preço visto desde {date}: {price}",
        "Laagste prijs gezien sinds {date}: {price}", "Najniższa cena widziana od {date}: {price}", "Самая низкая цена с {date}: {price}", "Найнижча ціна від {date}: {price}", "{date} tarihinden beri görülen en düşük fiyat: {price}", "{date} 以降の最安値：{price}",
        "自 {date} 以来见到的最低价：{price}", "自 {date} 以來見到的最低價：{price}", "{date} 이후 본 최저가: {price}", "أدنى سعر شوهد منذ {date}: {price}", "{date} से देखी गई सबसे कम कीमत: {price}"),
    "wp_show_all": (
        "All", "Alle", "Tous", "Todos", "Tutti", "Todos", "Alle", "Wszystkie", "Все", "Усі", "Tümü", "すべて", "全部", "全部", "전체", "الكل", "सभी"),
    "wp_show_sale": (
        "On sale", "Im Angebot", "En promo", "En oferta", "In offerta", "Em oferta", "Aanbieding", "W promocji", "Со скидкой", "Зі знижкою", "İndirimde", "セール中", "促销中", "特價中", "할인 중", "مخفّض", "छूट पर"),
    "wp_show_fits": (
        "Fits", "Passt", "Convient", "Encaja", "Va bene", "Serve", "Past", "Pasuje", "Подходит", "Підходить", "Uyuyor", "条件一致", "符合", "符合", "조건 일치", "مناسب", "मेल खाता है"),
    "wp_show_own": (
        "With my wish", "Mit Wunsch", "Avec souhait", "Con deseo", "Con desiderio", "Com desejo", "Met wens", "Z życzeniem", "С желанием", "З бажанням", "İstekli", "希望あり", "有心愿", "有心願", "희망 있음", "مع رغبة", "इच्छा के साथ"),
    "wp_silent": (
        "silent", "stumm", "muet", "en silencio", "muto", "silencioso", "stil", "wyciszona", "без сообщений", "без повідомлень", "sessiz", "通知なし", "静默", "靜音", "무음", "صامت", "चुप"),
    "ph_wishes": (
        "Which phones may see the wishlist", "Welche Handys die Wunschliste sehen dürfen", "Téléphones autorisés à voir la liste de souhaits", "Qué móviles pueden ver la lista de deseos", "Quali telefoni possono vedere la lista dei desideri", "Quais celulares podem ver a lista de desejos",
        "Welke telefoons de verlanglijst mogen zien", "Które telefony mogą widzieć listę życzeń", "Каким телефонам виден список желаемого", "Яким телефонам видно список бажаного", "İstek listesini hangi telefonlar görebilir", "ウィッシュリストを見られるスマホ", "哪些手机可以查看愿望单",
        "哪些手機可以查看願望單", "찜 목록을 볼 수 있는 휴대폰", "أي الهواتف يمكنها رؤية قائمة الأمنيات", "कौन से फ़ोन विशलिस्ट देख सकते हैं"),
    "ph_wishes_hint": (
        "The list, its prices and your wishes then go from this PC to those phones, only over the encrypted line. Changing a wish needs a phone that may control.", "Die Liste, ihre Preise und deine Wünsche gehen dann von diesem PC an diese Handys, nur über die verschlüsselte Leitung. Einen Wunsch ändern darf nur ein Handy, das steuern darf.",
        "La liste, ses prix et vos souhaits vont alors de ce PC à ces téléphones, uniquement par la liaison chiffrée. Pour changer un souhait, le téléphone doit pouvoir commander.", "La lista, sus precios y tus deseos van entonces de este PC a esos móviles, solo por la línea cifrada. Para cambiar un deseo, el móvil debe poder controlar.",
        "La lista, i prezzi e i tuoi desideri vanno allora da questo PC a quei telefoni, solo sulla linea cifrata. Per cambiare un desiderio serve un telefono che può comandare.", "A lista, os preços e os seus desejos vão então deste PC para esses celulares, só pela linha criptografada. Para mudar um desejo, o celular precisa poder controlar.",
        "De lijst, de prijzen en je wensen gaan dan van deze pc naar die telefoons, alleen via de versleutelde lijn. Een wens wijzigen kan alleen een telefoon die mag bedienen.", "Lista, ceny i twoje życzenia trafiają wtedy z tego PC na te telefony, tylko szyfrowanym łączem. Życzenie może zmienić tylko telefon, który może sterować.",
        "Список, цены и ваши желания тогда передаются с этого ПК на эти телефоны, только по зашифрованному каналу. Менять желание может только телефон с правом управления.", "Список, ціни та ваші бажання тоді передаються з цього ПК на ці телефони, лише зашифрованим каналом. Змінювати бажання може лише телефон із правом керування.",
        "Liste, fiyatlar ve istekleriniz bu PC'den o telefonlara yalnızca şifreli hat üzerinden gider. Bir isteği yalnızca kontrol edebilen telefon değiştirebilir.", "リスト、価格、希望が、この PC からそれらのスマホへ暗号化された回線でのみ送られます。希望の変更には操作できるスマホが必要です。",
        "列表、价格和您的心愿会从本机发送到这些手机，仅通过加密线路。只有可以控制的手机才能修改心愿。", "清單、價格和您的心願會從這台電腦傳到這些手機，僅透過加密線路。只有可以控制的手機才能修改心願。",
        "목록, 가격, 희망이 이 PC에서 해당 휴대폰으로 암호화된 회선으로만 전송됩니다. 희망은 제어할 수 있는 휴대폰만 바꿀 수 있습니다.", "تنتقل القائمة وأسعارها ورغباتك عندها من هذا الحاسوب إلى تلك الهواتف عبر الخط المشفّر فقط. لا يغيّر الرغبة إلا هاتف يُسمح له بالتحكم.",
        "सूची, कीमतें और आपकी इच्छाएँ तब इस PC से उन फ़ोन तक सिर्फ़ एन्क्रिप्टेड लाइन से जाती हैं। इच्छा सिर्फ़ वही फ़ोन बदल सकता है जिसे नियंत्रण की अनुमति है।"),
    "ph_no_wishes": (
        "This phone may not see the wishlist.", "Dieses Handy darf die Wunschliste nicht sehen.", "Ce téléphone ne peut pas voir la liste de souhaits.", "Este móvil no puede ver la lista de deseos.", "Questo telefono non può vedere la lista dei desideri.", "Este celular não pode ver a lista de desejos.",
        "Deze telefoon mag de verlanglijst niet zien.", "Ten telefon nie może widzieć listy życzeń.", "Этому телефону нельзя видеть список желаемого.", "Цьому телефону не можна бачити список бажаного.", "Bu telefon istek listesini göremez.", "このスマホではウィッシュリストを見られません。",
        "这部手机不能查看愿望单。", "這支手機不能查看願望單。", "이 휴대폰은 찜 목록을 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية قائمة الأمنيات.", "यह फ़ोन विशलिस्ट नहीं देख सकता।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values()), [k for k, row in _ROWS.items() if len(row) != len(LANGS)]
