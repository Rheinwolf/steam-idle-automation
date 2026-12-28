"""Texts about what was really paid for the games (v3.3.0), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "paid_title": (
        "Paid prices", "Bezahlte Preise", "Prix payés", "Precios pagados", "Prezzi pagati", "Preços pagos", "Betaalde prijzen", "Zapłacone ceny", "Уплаченные цены", "Сплачені ціни",
        "Ödenen fiyatlar", "支払った価格", "实付价格", "實付價格", "지불한 가격", "الأسعار المدفوعة", "चुकाई गई कीमतें"),
    "paid_btn": (
        "Paid prices: {spent} …", "Bezahlte Preise: {spent} …", "Prix payés : {spent} …", "Precios pagados: {spent} …", "Prezzi pagati: {spent} …", "Preços pagos: {spent} …", "Betaalde prijzen: {spent} …",
        "Zapłacone ceny: {spent} …", "Уплаченные цены: {spent} …", "Сплачені ціни: {spent} …", "Ödenen fiyatlar: {spent} …", "支払った価格: {spent} …", "实付价格：{spent} …", "實付價格：{spent} …", "지불한 가격: {spent} …",
        "الأسعار المدفوعة: {spent} …", "चुकाई गई कीमतें: {spent} …"),
    "paid_hint": (
        "Reads your own purchase history from Steam, so the price per hour counts with what you really paid. It needs the web login (sessionid and steamLoginSecure). The program only reads: it never buys or returns anything, and the list stays on this PC.",
        "Liest deine eigene Kaufhistorie bei Steam, damit der Preis pro Stunde mit dem rechnet, was du wirklich bezahlt hast. Dafür braucht es den Web-Login (sessionid und steamLoginSecure). Das Programm liest nur: Es kauft nichts, gibt nichts zurück, und die Liste bleibt auf diesem PC.",
        "Lit votre propre historique d'achats Steam, pour que le prix par heure compte avec ce que vous avez vraiment payé. Il faut la connexion web (sessionid et steamLoginSecure). Le programme ne fait que lire : il n'achète et ne rembourse rien, et la liste reste sur ce PC.",
        "Lee tu propio historial de compras de Steam para que el precio por hora cuente con lo que pagaste de verdad. Necesita el inicio de sesión web (sessionid y steamLoginSecure). El programa solo lee: no compra ni devuelve nada, y la lista se queda en este PC.",
        "Legge la tua cronologia acquisti di Steam, così il prezzo all'ora conta con quanto hai pagato davvero. Serve l'accesso web (sessionid e steamLoginSecure). Il programma legge soltanto: non compra e non restituisce nulla, e l'elenco resta su questo PC.",
        "Lê o seu próprio histórico de compras no Steam, para o preço por hora contar com o que você realmente pagou. Precisa do login web (sessionid e steamLoginSecure). O programa só lê: não compra nem devolve nada, e a lista fica neste PC.",
        "Leest je eigen aankoopgeschiedenis bij Steam, zodat de prijs per uur rekent met wat je echt hebt betaald. Daarvoor is de weblogin nodig (sessionid en steamLoginSecure). Het programma leest alleen: het koopt niets, geeft niets terug, en de lijst blijft op deze pc.",
        "Czyta twoją historię zakupów w Steam, dzięki czemu cena za godzinę liczy się z tego, co naprawdę zapłacono. Potrzebne jest logowanie webowe (sessionid i steamLoginSecure). Program tylko czyta: niczego nie kupuje ani nie zwraca, a lista zostaje na tym PC.",
        "Читает вашу историю покупок в Steam, чтобы цена за час считалась по тому, что вы действительно заплатили. Нужен веб-вход (sessionid и steamLoginSecure). Программа только читает: ничего не покупает и не возвращает, а список остаётся на этом ПК.",
        "Читає вашу історію покупок у Steam, щоб ціна за годину рахувалася з того, що ви справді заплатили. Потрібен вебвхід (sessionid і steamLoginSecure). Програма лише читає: нічого не купує й не повертає, а список лишається на цьому ПК.",
        "Steam'deki kendi satın alma geçmişinizi okur; böylece saat başına fiyat gerçekten ödediğinizle hesaplanır. Web girişi gerekir (sessionid ve steamLoginSecure). Program yalnızca okur: hiçbir şey satın almaz veya iade etmez, liste bu PC'de kalır.",
        "Steam の自分の購入履歴を読み取り、1 時間あたりの価格を実際に支払った金額で計算します。ウェブログイン（sessionid と steamLoginSecure）が必要です。読み取るだけで、購入も返品もしません。一覧はこの PC に残ります。",
        "读取你自己的 Steam 购买记录，让每小时价格按你实际支付的金额计算。需要网页登录（sessionid 和 steamLoginSecure）。程序只读取：不会购买或退回任何东西，列表只保存在本机。",
        "讀取你自己的 Steam 購買記錄，讓每小時價格按你實際支付的金額計算。需要網頁登入（sessionid 和 steamLoginSecure）。程式只讀取：不會購買或退回任何東西，清單只保存在這台電腦。",
        "Steam의 내 구매 내역을 읽어 시간당 가격을 실제로 지불한 금액으로 계산합니다. 웹 로그인(sessionid와 steamLoginSecure)이 필요합니다. 프로그램은 읽기만 하며 아무것도 사거나 환불하지 않고, 목록은 이 PC에 남습니다.",
        "يقرأ سجل مشترياتك من Steam حتى يُحسب السعر لكل ساعة بما دفعته فعلًا. يحتاج إلى تسجيل الدخول عبر الويب (sessionid وsteamLoginSecure). البرنامج يقرأ فقط: لا يشتري ولا يعيد شيئًا، وتبقى القائمة على هذا الحاسوب.",
        "Steam से आपका अपना खरीद इतिहास पढ़ता है, ताकि प्रति घंटा कीमत आपके सच में चुकाए पैसों से गिनी जाए। इसके लिए वेब लॉगिन (sessionid और steamLoginSecure) चाहिए। प्रोग्राम सिर्फ़ पढ़ता है: न कुछ खरीदता है, न लौटाता है, और सूची इसी PC पर रहती है।"),
    "paid_on": (
        "Read the purchase history by itself", "Kaufhistorie von selbst einlesen", "Lire l'historique d'achats automatiquement", "Leer el historial de compras automáticamente", "Leggere da solo la cronologia acquisti",
        "Ler o histórico de compras sozinho", "Aankoopgeschiedenis vanzelf inlezen", "Samodzielnie czytaj historię zakupów", "Читать историю покупок автоматически", "Читати історію покупок автоматично",
        "Satın alma geçmişini kendiliğinden oku", "購入履歴を自動で読み取る", "自动读取购买记录", "自動讀取購買記錄", "구매 내역 자동으로 읽기", "قراءة سجل المشتريات تلقائيًا", "खरीद इतिहास अपने आप पढ़ें"),
    "paid_days": (
        "Read again after days", "Neu einlesen nach Tagen", "Relire après (jours)", "Leer de nuevo tras días", "Rileggere dopo giorni", "Ler de novo após dias", "Opnieuw inlezen na dagen", "Czytaj ponownie po dniach", "Читать снова через (дней)",
        "Читати знову через (днів)", "Şu kadar gün sonra yeniden oku", "再読み取りまでの日数", "几天后重新读取", "幾天後重新讀取", "다시 읽는 간격(일)", "القراءة مجددًا بعد (أيام)", "इतने दिन बाद फिर पढ़ें"),
    "paid_else": (
        "Games without a known purchase", "Spiele ohne bekannten Kauf", "Jeux sans achat connu", "Juegos sin compra conocida", "Giochi senza un acquisto noto", "Jogos sem compra conhecida", "Games zonder bekende aankoop",
        "Gry bez znanego zakupu", "Игры без известной покупки", "Ігри без відомої покупки", "Satın alması bilinmeyen oyunlar", "購入が不明なゲーム", "没有已知购买记录的游戏", "沒有已知購買記錄的遊戲", "구매 기록이 없는 게임", "ألعاب بلا عملية شراء معروفة",
        "जिन गेम की खरीद पता नहीं"),
    "paid_else_regular": (
        "Use the normal Steam price", "Normalen Steam-Preis nehmen", "Prendre le prix Steam normal", "Usar el precio normal de Steam", "Usa il prezzo normale di Steam", "Usar o preço normal do Steam", "Normale Steam-prijs gebruiken",
        "Użyj zwykłej ceny Steam", "Брать обычную цену Steam", "Брати звичайну ціну Steam", "Normal Steam fiyatını kullan", "通常の Steam 価格を使う", "使用 Steam 原价", "使用 Steam 原價", "Steam 정가 사용", "استخدام سعر Steam العادي", "Steam की सामान्य कीमत लें"),
    "paid_else_current": (
        "Use today's Steam price", "Heutigen Steam-Preis nehmen", "Prendre le prix Steam du jour", "Usar el precio de Steam de hoy", "Usa il prezzo Steam di oggi", "Usar o preço do Steam de hoje", "Steam-prijs van vandaag gebruiken",
        "Użyj dzisiejszej ceny Steam", "Брать сегодняшнюю цену Steam", "Брати сьогоднішню ціну Steam", "Bugünkü Steam fiyatını kullan", "今日の Steam 価格を使う", "使用今天的 Steam 价格", "使用今天的 Steam 價格", "오늘의 Steam 가격 사용", "استخدام سعر Steam اليوم",
        "आज की Steam कीमत लें"),
    "paid_else_none": (
        "Leave them out", "Weglassen", "Les laisser de côté", "Dejarlos fuera", "Lasciarli fuori", "Deixar de fora", "Weglaten", "Pomiń je", "Не учитывать", "Не враховувати", "Dışarıda bırak", "対象にしない", "不计入", "不計入", "제외", "استبعادها", "छोड़ दें"),
    "paid_split": (
        "Several games in one purchase", "Mehrere Spiele in einem Einkauf", "Plusieurs jeux dans un achat", "Varios juegos en una compra", "Più giochi in un acquisto", "Vários jogos em uma compra", "Meerdere games in één aankoop",
        "Kilka gier w jednym zakupie", "Несколько игр в одной покупке", "Кілька ігор в одній покупці", "Tek alışverişte birden çok oyun", "1 回の購入に複数のゲーム", "一次购买多个游戏", "一次購買多個遊戲", "한 번에 여러 게임을 산 경우", "عدة ألعاب في عملية شراء واحدة",
        "एक खरीद में कई गेम"),
    "paid_split_hint": (
        "Steam only shows the total of a cart. The program shares it out and marks such prices as an estimate (≈).", "Steam zeigt für einen Warenkorb nur die Summe. Das Programm teilt sie auf und markiert solche Preise als Schätzung (≈).",
        "Steam n'affiche que le total d'un panier. Le programme le répartit et marque ces prix comme estimation (≈).", "Steam solo muestra el total de un carrito. El programa lo reparte y marca esos precios como estimación (≈).",
        "Steam mostra solo il totale di un carrello. Il programma lo ripartisce e segna questi prezzi come stima (≈).", "O Steam só mostra o total de um carrinho. O programa divide o valor e marca esses preços como estimativa (≈).",
        "Steam toont van een winkelwagen alleen het totaal. Het programma verdeelt het en markeert zulke prijzen als schatting (≈).", "Steam pokazuje tylko sumę koszyka. Program ją dzieli i oznacza takie ceny jako szacunek (≈).",
        "Steam показывает только сумму корзины. Программа делит её и помечает такие цены как оценку (≈).", "Steam показує лише суму кошика. Програма ділить її й позначає такі ціни як оцінку (≈).",
        "Steam bir sepetin yalnızca toplamını gösterir. Program bunu bölüştürür ve bu fiyatları tahmin (≈) olarak işaretler.", "Steam はカートの合計しか表示しません。プログラムが割り振り、その価格に推定（≈）の印を付けます。",
        "Steam 只显示购物车总额。程序会分摊，并将这类价格标为估算（≈）。", "Steam 只顯示購物車總額。程式會分攤，並將這類價格標為估算（≈）。", "Steam은 장바구니 합계만 보여 줍니다. 프로그램이 나누어 계산하고 이런 가격은 추정(≈)으로 표시합니다.",
        "يعرض Steam مجموع السلة فقط. يوزّعه البرنامج ويضع على هذه الأسعار علامة التقدير (≈).", "Steam कार्ट का सिर्फ़ कुल जोड़ दिखाता है। प्रोग्राम उसे बाँटता है और ऐसी कीमतों को अनुमान (≈) बताता है।"),
    "paid_split_price": (
        "Share by normal prices", "Nach den normalen Preisen aufteilen", "Répartir selon les prix normaux", "Repartir según los precios normales", "Ripartire in base ai prezzi normali", "Dividir pelos preços normais", "Verdelen naar de normale prijzen",
        "Podziel według zwykłych cen", "Делить по обычным ценам", "Ділити за звичайними цінами", "Normal fiyatlara göre böl", "通常価格の比率で分ける", "按原价比例分摊", "按原價比例分攤", "정가 비율로 나누기", "التوزيع حسب الأسعار العادية", "सामान्य कीमतों के हिसाब से बाँटें"),
    "paid_split_even": (
        "Share evenly", "Gleichmäßig aufteilen", "Répartir à parts égales", "Repartir por igual", "Ripartire in parti uguali", "Dividir igualmente", "Gelijk verdelen", "Podziel po równo", "Делить поровну", "Ділити порівну", "Eşit böl", "均等に分ける", "平均分摊", "平均分攤", "똑같이 나누기",
        "التوزيع بالتساوي", "बराबर बाँटें"),
    "paid_dlc": (
        "Add DLCs and soundtracks to the price of their game", "DLCs und Soundtracks zum Preis des Spiels zählen", "Ajouter DLC et bandes-son au prix du jeu", "Sumar DLC y bandas sonoras al precio del juego", "Aggiungere DLC e colonne sonore al prezzo del gioco",
        "Somar DLCs e trilhas ao preço do jogo", "DLC's en soundtracks bij de prijs van de game tellen", "Doliczaj DLC i ścieżki dźwiękowe do ceny gry", "Прибавлять DLC и саундтреки к цене игры", "Додавати DLC і саундтреки до ціни гри",
        "DLC ve müzikleri oyunun fiyatına ekle", "DLC とサウンドトラックをゲームの価格に足す", "将 DLC 和原声带计入游戏价格", "將 DLC 和原聲帶計入遊戲價格", "DLC와 사운드트랙을 게임 가격에 더하기", "إضافة DLC والموسيقى إلى سعر اللعبة", "DLC और साउंडट्रैक गेम की कीमत में जोड़ें"),
    "paid_gifts": (
        "Count gifts for others as spent", "Geschenke für andere als Ausgabe zählen", "Compter les cadeaux offerts comme dépense", "Contar los regalos a otros como gasto", "Contare i regali ad altri come spesa", "Contar presentes para outros como gasto",
        "Cadeaus voor anderen als uitgave tellen", "Licz prezenty dla innych jako wydatek", "Считать подарки другим расходом", "Рахувати подарунки іншим як витрату", "Başkalarına hediyeleri harcama say", "他の人へのギフトも支出に含める", "把送给他人的礼物计入支出",
        "把送給他人的禮物計入支出", "다른 사람에게 준 선물도 지출로 계산", "احتساب الهدايا للآخرين ضمن الإنفاق", "दूसरों को दिए तोहफ़े खर्च में गिनें"),
    "paid_ingame": (
        "Count purchases inside games as spent", "Käufe in Spielen als Ausgabe zählen", "Compter les achats en jeu comme dépense", "Contar las compras dentro de juegos como gasto", "Contare gli acquisti nei giochi come spesa", "Contar compras dentro de jogos como gasto",
        "Aankopen in games als uitgave tellen", "Licz zakupy w grach jako wydatek", "Считать покупки в играх расходом", "Рахувати покупки в іграх як витрату", "Oyun içi alışverişleri harcama say", "ゲーム内購入も支出に含める", "把游戏内购买计入支出", "把遊戲內購買計入支出",
        "게임 내 구매도 지출로 계산", "احتساب المشتريات داخل الألعاب ضمن الإنفاق", "गेम के अंदर की खरीद खर्च में गिनें"),
    "paid_guard": (
        "Refund protection counts from the real day of purchase", "Rückgabe-Schutz zählt ab dem echten Kauftag", "La protection de remboursement compte depuis le vrai jour d'achat", "La protección de reembolso cuenta desde el día real de compra",
        "La protezione rimborso conta dal vero giorno d'acquisto", "A proteção de reembolso conta do dia real da compra", "Terugbetaalbescherming telt vanaf de echte aankoopdag", "Ochrona zwrotu liczy się od prawdziwego dnia zakupu",
        "Защита возврата считается с настоящего дня покупки", "Захист повернення рахується від справжнього дня покупки", "İade koruması gerçek satın alma gününden sayar", "返金保護を実際の購入日から数える", "退款保护从实际购买日算起", "退款保護從實際購買日算起",
        "환불 보호를 실제 구매일부터 계산", "حماية الاسترداد تُحسب من يوم الشراء الفعلي", "रिफ़ंड सुरक्षा असली खरीद के दिन से गिने"),
    "paid_tell_deadline": (
        "The refund period ends soon", "Die Rückgabefrist läuft bald ab", "Le délai de remboursement se termine bientôt", "El plazo de reembolso termina pronto", "Il periodo di rimborso sta per finire", "O prazo de reembolso termina em breve", "De terugbetaaltermijn loopt bijna af",
        "Termin zwrotu wkrótce mija", "Срок возврата скоро закончится", "Термін повернення скоро закінчиться", "İade süresi yakında bitiyor", "返金期限がもうすぐ切れる", "退款期限即将结束", "退款期限即將結束", "환불 기한이 곧 끝남", "مهلة الاسترداد تنتهي قريبًا", "रिफ़ंड की अवधि जल्द खत्म होगी"),
    "paid_tell_cheaper": (
        "A game I can still return got cheaper", "Ein Spiel, das ich noch zurückgeben kann, wurde billiger", "Un jeu encore remboursable a baissé de prix", "Un juego que aún puedo devolver bajó de precio", "Un gioco ancora rimborsabile costa meno",
        "Um jogo que ainda posso devolver ficou mais barato", "Een game die ik nog kan teruggeven is goedkoper", "Gra, którą mogę jeszcze zwrócić, staniała", "Игра, которую ещё можно вернуть, подешевела", "Гра, яку ще можна повернути, подешевшала",
        "Hâlâ iade edebileceğim bir oyun ucuzladı", "まだ返金できるゲームが安くなった", "仍可退款的游戏降价了", "仍可退款的遊戲降價了", "아직 환불 가능한 게임이 싸짐", "انخفض سعر لعبة ما زال يمكنني إعادتها", "जो गेम अभी लौटा सकता हूँ, वह सस्ता हुआ"),
    "paid_tell_days": (
        "Tell me days before the deadline", "Tage vor Fristende melden", "Prévenir (jours avant la fin)", "Avisar días antes del plazo", "Avvisa giorni prima della scadenza", "Avisar dias antes do prazo", "Dagen voor het einde melden", "Powiadom dni przed terminem",
        "Сообщать за (дней) до срока", "Повідомляти за (днів) до терміну", "Süre bitmeden kaç gün önce haber ver", "期限の何日前に知らせるか", "到期前几天提醒", "到期前幾天提醒", "기한 며칠 전에 알림", "التنبيه قبل الموعد بأيام", "समय सीमा से इतने दिन पहले बताएँ"),
    "paid_cheaper": (
        "Tell me from this many percent cheaper", "Melden ab so viel Prozent billiger", "Prévenir à partir de (% de moins)", "Avisar desde este % más barato", "Avvisa da questa % in meno", "Avisar a partir desta % mais barato", "Melden vanaf zoveel procent goedkoper",
        "Powiadom od tylu procent taniej", "Сообщать от стольких процентов дешевле", "Повідомляти від стількох відсотків дешевше", "Yüzde kaç ucuzlayınca haber ver", "何 % 安くなったら知らせるか", "便宜多少百分比时提醒", "便宜多少百分比時提醒", "몇 % 이상 싸지면 알림",
        "التنبيه ابتداءً من انخفاض بنسبة %", "इतने प्रतिशत सस्ता होने पर बताएँ"),
    "paid_look": (
        "Read purchase history", "Kaufhistorie einlesen", "Lire l'historique d'achats", "Leer historial de compras", "Leggi cronologia acquisti", "Ler histórico de compras", "Aankoopgeschiedenis inlezen", "Wczytaj historię zakupów", "Прочитать историю покупок",
        "Прочитати історію покупок", "Satın alma geçmişini oku", "購入履歴を読み取る", "读取购买记录", "讀取購買記錄", "구매 내역 읽기", "قراءة سجل المشتريات", "खरीद इतिहास पढ़ें"),
    "paid_show": (
        "Show purchases …", "Einkäufe zeigen …", "Afficher les achats …", "Mostrar compras …", "Mostra acquisti …", "Mostrar compras …", "Aankopen tonen …", "Pokaż zakupy …", "Показать покупки …", "Показати покупки …", "Alışverişleri göster …", "購入を表示 …", "显示购买记录 …",
        "顯示購買記錄 …", "구매 보기 …", "عرض المشتريات …", "खरीदारी दिखाएँ …"),
    "paid_looking": (
        "Reading the purchase history …", "Kaufhistorie wird gelesen …", "Lecture de l'historique d'achats …", "Leyendo el historial de compras …", "Lettura della cronologia acquisti …", "Lendo o histórico de compras …", "Aankoopgeschiedenis wordt gelezen …",
        "Czytanie historii zakupów …", "Чтение истории покупок …", "Читання історії покупок …", "Satın alma geçmişi okunuyor …", "購入履歴を読み取り中 …", "正在读取购买记录 …", "正在讀取購買記錄 …", "구매 내역을 읽는 중 …", "جارٍ قراءة سجل المشتريات …", "खरीद इतिहास पढ़ा जा रहा है …"),
    "paid_never": (
        "The purchase history has not been read yet.", "Die Kaufhistorie wurde noch nicht eingelesen.", "L'historique d'achats n'a pas encore été lu.", "El historial de compras aún no se ha leído.", "La cronologia acquisti non è ancora stata letta.",
        "O histórico de compras ainda não foi lido.", "De aankoopgeschiedenis is nog niet ingelezen.", "Historia zakupów nie została jeszcze wczytana.", "История покупок ещё не прочитана.", "Історію покупок ще не прочитано.", "Satın alma geçmişi henüz okunmadı.",
        "購入履歴はまだ読み取られていません。", "尚未读取购买记录。", "尚未讀取購買記錄。", "구매 내역을 아직 읽지 않았습니다.", "لم يُقرأ سجل المشتريات بعد.", "खरीद इतिहास अभी नहीं पढ़ा गया।"),
    "paid_sum": (
        "{spent} spent · price known for {n} games", "{spent} ausgegeben · Preis bekannt bei {n} Spielen", "{spent} dépensés · prix connu pour {n} jeux", "{spent} gastados · precio conocido de {n} juegos", "{spent} spesi · prezzo noto per {n} giochi",
        "{spent} gastos · preço conhecido de {n} jogos", "{spent} uitgegeven · prijs bekend van {n} games", "Wydano {spent} · znana cena {n} gier", "Потрачено {spent} · цена известна для игр: {n}", "Витрачено {spent} · ціна відома для ігор: {n}",
        "{spent} harcandı · {n} oyunun fiyatı biliniyor", "支出 {spent} · 価格が分かるゲーム {n} 本", "已花费 {spent} · 已知 {n} 款游戏的价格", "已花費 {spent} · 已知 {n} 款遊戲的價格", "{spent} 지출 · 게임 {n}개의 가격 확인", "أُنفق {spent} · السعر معروف لعدد {n} من الألعاب", "{spent} खर्च · {n} गेम की कीमत पता है"),
    "paid_refunded": (
        "{sum} refunded", "{sum} erstattet", "{sum} remboursés", "{sum} reembolsados", "{sum} rimborsati", "{sum} reembolsados", "{sum} terugbetaald", "Zwrócono {sum}", "Возвращено {sum}", "Повернено {sum}", "{sum} iade edildi", "返金 {sum}", "已退款 {sum}", "已退款 {sum}", "{sum} 환불",
        "استُرد {sum}", "{sum} वापस मिले"),
    "paid_per_hour": (
        "{price} per hour played", "{price} je gespielter Stunde", "{price} par heure jouée", "{price} por hora jugada", "{price} per ora giocata", "{price} por hora jogada", "{price} per gespeeld uur", "{price} za godzinę gry", "{price} за час игры", "{price} за годину гри",
        "Oynanan saat başına {price}", "プレイ 1 時間あたり {price}", "每游玩一小时 {price}", "每遊玩一小時 {price}", "플레이 시간당 {price}", "{price} لكل ساعة لعب", "खेले गए हर घंटे {price}"),
    "paid_unknown": (
        "{n} names not matched to a game", "{n} Namen keinem Spiel zugeordnet", "{n} noms sans jeu associé", "{n} nombres sin juego asignado", "{n} nomi non associati a un gioco", "{n} nomes sem jogo associado", "{n} namen niet aan een game gekoppeld", "Nazwy bez przypisanej gry: {n}",
        "Названий без игры: {n}", "Назв без гри: {n}", "{n} ad bir oyunla eşleşmedi", "ゲームに結び付かない名前 {n} 件", "{n} 个名称未匹配到游戏", "{n} 個名稱未配對到遊戲", "게임과 연결되지 않은 이름 {n}개", "{n} من الأسماء غير مرتبطة بلعبة", "{n} नाम किसी गेम से नहीं जुड़े"),
    "paid_err_login": (
        "Steam does not recognise the web login. Please sign in again under Settings (sessionid and steamLoginSecure).", "Steam erkennt den Web-Login nicht. Bitte in den Einstellungen neu anmelden (sessionid und steamLoginSecure).",
        "Steam ne reconnaît pas la connexion web. Reconnectez-vous dans les paramètres (sessionid et steamLoginSecure).", "Steam no reconoce el inicio de sesión web. Vuelve a iniciar sesión en los ajustes (sessionid y steamLoginSecure).",
        "Steam non riconosce l'accesso web. Accedi di nuovo nelle impostazioni (sessionid e steamLoginSecure).", "O Steam não reconhece o login web. Entre de novo nas configurações (sessionid e steamLoginSecure).",
        "Steam herkent de weblogin niet. Meld je opnieuw aan in de instellingen (sessionid en steamLoginSecure).", "Steam nie rozpoznaje logowania webowego. Zaloguj się ponownie w ustawieniach (sessionid i steamLoginSecure).",
        "Steam не распознаёт веб-вход. Войдите заново в настройках (sessionid и steamLoginSecure).", "Steam не розпізнає вебвхід. Увійдіть знову в налаштуваннях (sessionid і steamLoginSecure).",
        "Steam web girişini tanımıyor. Lütfen ayarlardan yeniden giriş yapın (sessionid ve steamLoginSecure).", "Steam がウェブログインを認識しません。設定でもう一度ログインしてください（sessionid と steamLoginSecure）。", "Steam 无法识别网页登录。请在设置中重新登录（sessionid 和 steamLoginSecure）。",
        "Steam 無法識別網頁登入。請在設定中重新登入（sessionid 和 steamLoginSecure）。", "Steam이 웹 로그인을 인식하지 못합니다. 설정에서 다시 로그인하세요(sessionid와 steamLoginSecure).", "لا يتعرف Steam على تسجيل الدخول عبر الويب. سجّل الدخول مجددًا في الإعدادات (sessionid وsteamLoginSecure).",
        "Steam वेब लॉगिन नहीं पहचान रहा। कृपया सेटिंग में फिर से लॉगिन करें (sessionid और steamLoginSecure)।"),
    "paid_err_page": (
        "Steam's page looks different than expected. The purchases read so far stay.", "Steams Seite sieht anders aus als erwartet. Die bisher gelesenen Käufe bleiben erhalten.", "La page de Steam a changé. Les achats déjà lus sont conservés.",
        "La página de Steam no es como se esperaba. Las compras ya leídas se conservan.", "La pagina di Steam è diversa dal previsto. Gli acquisti già letti restano.", "A página do Steam está diferente do esperado. As compras já lidas ficam guardadas.",
        "De pagina van Steam ziet er anders uit dan verwacht. De al gelezen aankopen blijven bewaard.", "Strona Steam wygląda inaczej niż oczekiwano. Wczytane zakupy zostają.", "Страница Steam выглядит иначе, чем ожидалось. Уже прочитанные покупки сохранены.",
        "Сторінка Steam виглядає інакше, ніж очікувалося. Уже прочитані покупки збережено.", "Steam'in sayfası beklenenden farklı. Şimdiye dek okunan alışverişler duruyor.", "Steam のページが想定と異なります。これまでに読み取った購入は残ります。", "Steam 页面与预期不同。已读取的购买记录会保留。",
        "Steam 頁面與預期不同。已讀取的購買記錄會保留。", "Steam 페이지가 예상과 다릅니다. 지금까지 읽은 구매는 유지됩니다.", "صفحة Steam تختلف عن المتوقع. تبقى المشتريات المقروءة محفوظة.", "Steam का पेज उम्मीद से अलग है। अब तक पढ़ी गई खरीदारी बनी रहेगी।"),
    "paid_err_net": (
        "Steam did not answer. The program tries again later.", "Steam hat nicht geantwortet. Das Programm versucht es später noch einmal.", "Steam n'a pas répondu. Le programme réessaiera plus tard.", "Steam no respondió. El programa lo intentará más tarde.",
        "Steam non ha risposto. Il programma riproverà più tardi.", "O Steam não respondeu. O programa tenta de novo mais tarde.", "Steam antwoordde niet. Het programma probeert het later opnieuw.", "Steam nie odpowiedział. Program spróbuje później.",
        "Steam не ответил. Программа повторит попытку позже.", "Steam не відповів. Програма спробує пізніше.", "Steam yanıt vermedi. Program daha sonra yeniden dener.", "Steam から応答がありません。後でもう一度試します。", "Steam 没有响应。程序稍后会重试。", "Steam 沒有回應。程式稍後會重試。",
        "Steam이 응답하지 않았습니다. 나중에 다시 시도합니다.", "لم يستجب Steam. سيحاول البرنامج لاحقًا.", "Steam ने जवाब नहीं दिया। प्रोग्राम बाद में फिर कोशिश करेगा।"),
    "paid_err_other": (
        "The web login belongs to another Steam account than this library.", "Der Web-Login gehört zu einem anderen Steam-Konto als diese Bibliothek.", "La connexion web appartient à un autre compte Steam que cette bibliothèque.",
        "El inicio de sesión web es de otra cuenta de Steam que esta biblioteca.", "L'accesso web è di un altro account Steam rispetto a questa libreria.", "O login web é de outra conta Steam, não desta biblioteca.", "De weblogin hoort bij een ander Steam-account dan deze bibliotheek.",
        "Logowanie webowe należy do innego konta Steam niż ta biblioteka.", "Веб-вход относится к другому аккаунту Steam, чем эта библиотека.", "Вебвхід належить іншому акаунту Steam, ніж ця бібліотека.", "Web girişi bu kütüphaneden farklı bir Steam hesabına ait.",
        "ウェブログインは、このライブラリとは別の Steam アカウントのものです。", "网页登录属于另一个 Steam 帐户，与此游戏库不同。", "網頁登入屬於另一個 Steam 帳號，與此收藏庫不同。", "웹 로그인이 이 라이브러리와 다른 Steam 계정의 것입니다.", "تسجيل الدخول عبر الويب يخص حساب Steam آخر غير هذه المكتبة.",
        "वेब लॉगिन इस लाइब्रेरी से अलग Steam खाते का है।"),
    "paid_line_deadline": (
        "{name}: Steam takes it back until {date}", "{name}: Rückgabe noch bis {date} möglich", "{name} : remboursement possible jusqu'au {date}", "{name}: reembolso posible hasta {date}", "{name}: rimborso possibile fino al {date}", "{name}: reembolso possível até {date}",
        "{name}: teruggeven kan nog tot {date}", "{name}: zwrot możliwy do {date}", "{name}: возврат возможен до {date}", "{name}: повернення можливе до {date}", "{name}: {date} tarihine kadar iade edilebilir", "{name}: {date} まで返金可能", "{name}：可退款至 {date}", "{name}：可退款至 {date}",
        "{name}: {date}까지 환불 가능", "{name}: يمكن الاسترداد حتى {date}", "{name}: {date} तक रिफ़ंड संभव"),
    "paid_line_cheaper": (
        "{name} costs {now} today, you paid {paid}. Refund possible until {date}", "{name} kostet heute {now}, bezahlt hast du {paid}. Rückgabe noch bis {date} möglich", "{name} coûte {now} aujourd'hui, vous avez payé {paid}. Remboursement possible jusqu'au {date}",
        "{name} cuesta hoy {now}, pagaste {paid}. Reembolso posible hasta {date}", "{name} oggi costa {now}, hai pagato {paid}. Rimborso possibile fino al {date}", "{name} custa {now} hoje, você pagou {paid}. Reembolso possível até {date}",
        "{name} kost vandaag {now}, je betaalde {paid}. Teruggeven kan nog tot {date}", "{name} kosztuje dziś {now}, zapłacono {paid}. Zwrot możliwy do {date}", "{name} стоит сегодня {now}, вы заплатили {paid}. Возврат возможен до {date}",
        "{name} коштує сьогодні {now}, ви заплатили {paid}. Повернення можливе до {date}", "{name} bugün {now}, siz {paid} ödediniz. {date} tarihine kadar iade edilebilir", "{name} は今日 {now}、支払額は {paid}。{date} まで返金可能", "{name} 今天售价 {now}，你付了 {paid}。可退款至 {date}",
        "{name} 今天售價 {now}，你付了 {paid}。可退款至 {date}", "{name} 오늘 가격 {now}, 지불한 금액 {paid}. {date}까지 환불 가능", "سعر {name} اليوم {now} وقد دفعت {paid}. يمكن الاسترداد حتى {date}", "{name} आज {now} का है, आपने {paid} चुकाए। {date} तक रिफ़ंड संभव"),
    "paid_plain": (
        "News about {n} of your purchases", "Neues zu {n} deiner Einkäufe", "Du nouveau sur {n} de vos achats", "Novedades sobre {n} de tus compras", "Novità su {n} dei tuoi acquisti", "Novidades sobre {n} das suas compras", "Nieuws over {n} van je aankopen", "Wieści o twoich zakupach: {n}",
        "Новости о ваших покупках: {n}", "Новини про ваші покупки: {n}", "{n} alışverişiniz hakkında haber", "購入 {n} 件についてのお知らせ", "你的 {n} 笔购买有新消息", "你的 {n} 筆購買有新消息", "구매 {n}건에 대한 소식", "جديد بشأن {n} من مشترياتك", "आपकी {n} खरीद की ख़बर"),
    "paid_col_day": (
        "Bought", "Gekauft", "Acheté", "Comprado", "Acquistato", "Comprado", "Gekocht", "Kupiono", "Куплено", "Куплено", "Alındı", "購入日", "购买日期", "購買日期", "구매일", "تاريخ الشراء", "खरीदा"),
    "paid_col_item": (
        "Item", "Artikel", "Article", "Artículo", "Articolo", "Item", "Artikel", "Produkt", "Товар", "Товар", "Ürün", "商品", "商品", "商品", "항목", "العنصر", "वस्तु"),
    "paid_col_paid": (
        "Paid", "Bezahlt", "Payé", "Pagado", "Pagato", "Pago", "Betaald", "Zapłacono", "Уплачено", "Сплачено", "Ödenen", "支払額", "实付", "實付", "지불", "المدفوع", "चुकाया"),
    "paid_col_hour": (
        "Per hour", "Je Stunde", "Par heure", "Por hora", "All'ora", "Por hora", "Per uur", "Za godzinę", "За час", "За годину", "Saat başına", "1 時間あたり", "每小时", "每小時", "시간당", "لكل ساعة", "प्रति घंटा"),
    "paid_state_until": (
        "Refund until {date}", "Rückgabe bis {date}", "Remboursable jusqu'au {date}", "Reembolso hasta {date}", "Rimborso fino al {date}", "Reembolso até {date}", "Teruggeven tot {date}", "Zwrot do {date}", "Возврат до {date}", "Повернення до {date}", "{date} tarihine kadar iade", "{date} まで返金可",
        "可退款至 {date}", "可退款至 {date}", "{date}까지 환불", "الاسترداد حتى {date}", "{date} तक रिफ़ंड"),
    "paid_refundable": (
        "Refundable", "Rückgabe möglich", "Remboursable", "Reembolsable", "Rimborsabile", "Reembolsável", "Terug te geven", "Możliwy zwrot", "Можно вернуть", "Можна повернути", "İade edilebilir", "返金可能", "可退款", "可退款", "환불 가능", "قابل للاسترداد",
        "लौटाया जा सकता है"),
    "paid_state_back": (
        "Refunded", "Erstattet", "Remboursé", "Reembolsado", "Rimborsato", "Reembolsado", "Terugbetaald", "Zwrócono", "Возвращено", "Повернено", "İade edildi", "返金済み", "已退款", "已退款", "환불됨", "مسترد", "रिफ़ंड हुआ"),
    "paid_state_unknown": (
        "Game not found", "Spiel nicht gefunden", "Jeu introuvable", "Juego no encontrado", "Gioco non trovato", "Jogo não encontrado", "Game niet gevonden", "Nie znaleziono gry", "Игра не найдена", "Гру не знайдено", "Oyun bulunamadı", "ゲームが見つからない", "未找到游戏", "找不到遊戲", "게임을 찾지 못함",
        "لم يُعثر على اللعبة", "गेम नहीं मिला"),
    "paid_state_none": (
        "Not a game of mine", "Kein Spiel von mir", "Pas un de mes jeux", "No es un juego mío", "Non è un mio gioco", "Não é um jogo meu", "Geen game van mij", "To nie moja gra", "Не моя игра", "Не моя гра", "Benim oyunum değil", "自分のゲームではない", "不是我的游戏", "不是我的遊戲", "내 게임이 아님",
        "ليست من ألعابي", "मेरा गेम नहीं"),
    "paid_state_extra": (
        "Extra for {name}", "Extra zu {name}", "Extra pour {name}", "Extra de {name}", "Extra per {name}", "Extra de {name}", "Extra bij {name}", "Dodatek do {name}", "Дополнение к {name}", "Доповнення до {name}", "{name} için ek", "{name} の追加コンテンツ", "{name} 的附加内容", "{name} 的附加內容",
        "{name} 추가 콘텐츠", "إضافة إلى {name}", "{name} का अतिरिक्त"),
    "paid_kind_gift": (
        "Gift for someone", "Geschenk für jemanden", "Cadeau offert", "Regalo para alguien", "Regalo per qualcuno", "Presente para alguém", "Cadeau voor iemand", "Prezent dla kogoś", "Подарок другому", "Подарунок іншому", "Birine hediye", "他の人へのギフト", "送给他人的礼物", "送給他人的禮物",
        "다른 사람에게 준 선물", "هدية لشخص آخر", "किसी को तोहफ़ा"),
    "paid_kind_ingame": (
        "Bought inside a game", "Im Spiel gekauft", "Acheté en jeu", "Comprado dentro de un juego", "Acquistato in gioco", "Comprado dentro do jogo", "In een game gekocht", "Kupione w grze", "Куплено в игре", "Куплено у грі", "Oyun içinde alındı", "ゲーム内で購入", "游戏内购买", "遊戲內購買", "게임 안에서 구매",
        "اشتُري داخل لعبة", "गेम के अंदर खरीदा"),
    "paid_assign": (
        "This is the game …", "Das ist das Spiel …", "C'est le jeu …", "Este es el juego …", "Questo è il gioco …", "Este é o jogo …", "Dit is de game …", "To jest gra …", "Это игра …", "Це гра …", "Bu oyun …", "このゲームです …", "对应的游戏 …", "對應的遊戲 …", "해당 게임 지정 …", "هذه هي اللعبة …", "यह गेम है …"),
    "paid_pick": (
        "Which of your games is \"{name}\"?", "Welches deiner Spiele ist „{name}“?", "Lequel de vos jeux est « {name} » ?", "¿Cuál de tus juegos es «{name}»?", "Quale dei tuoi giochi è \"{name}\"?", "Qual dos seus jogos é \"{name}\"?", "Welke van je games is \"{name}\"?", "Którą z twoich gier jest „{name}”?",
        "Какая из ваших игр — «{name}»?", "Яка з ваших ігор — «{name}»?", "\"{name}\" hangi oyununuz?", "「{name}」はどのゲームですか？", "“{name}”是你的哪款游戏？", "「{name}」是你的哪款遊戲？", "\"{name}\"은(는) 어떤 게임인가요?", "أي لعبة من ألعابك هي «{name}»؟", "\"{name}\" आपका कौन सा गेम है?"),
    "paid_find": (
        "Find the game by name again", "Spiel wieder nach dem Namen suchen", "Retrouver le jeu par son nom", "Volver a buscar el juego por su nombre", "Cerca di nuovo il gioco per nome", "Procurar o jogo pelo nome de novo", "Game weer op naam zoeken", "Znów szukaj gry po nazwie",
        "Снова искать игру по названию", "Знову шукати гру за назвою", "Oyunu yeniden ada göre bul", "もう一度名前でゲームを探す", "重新按名称查找游戏", "重新依名稱尋找遊戲", "이름으로 다시 찾기", "البحث عن اللعبة بالاسم مجددًا", "गेम फिर नाम से खोजें"),
    "paid_help": (
        "Open Steam's page about this purchase", "Steams Seite zu diesem Kauf öffnen", "Ouvrir la page Steam de cet achat", "Abrir la página de Steam de esta compra", "Apri la pagina Steam di questo acquisto", "Abrir a página do Steam desta compra", "Steam-pagina over deze aankoop openen",
        "Otwórz stronę Steam tego zakupu", "Открыть страницу Steam об этой покупке", "Відкрити сторінку Steam про цю покупку", "Bu alışverişin Steam sayfasını aç", "この購入の Steam ページを開く", "打开此购买的 Steam 页面", "開啟此購買的 Steam 頁面", "이 구매의 Steam 페이지 열기", "فتح صفحة Steam لهذه العملية",
        "इस खरीद का Steam पेज खोलें"),
    "price_source_paid": (
        "What I really paid (purchase history)", "Was ich wirklich bezahlt habe (Kaufhistorie)", "Ce que j'ai vraiment payé (historique d'achats)", "Lo que pagué de verdad (historial de compras)", "Quanto ho pagato davvero (cronologia acquisti)",
        "O que realmente paguei (histórico de compras)", "Wat ik echt betaalde (aankoopgeschiedenis)", "Co naprawdę zapłacono (historia zakupów)", "Что я действительно заплатил(а) (история покупок)", "Скільки справді сплачено (історія покупок)",
        "Gerçekten ödediğim (satın alma geçmişi)", "実際に支払った金額（購入履歴）", "我实际支付的金额（购买记录）", "我實際支付的金額（購買記錄）", "실제로 지불한 금액(구매 내역)", "ما دفعته فعلًا (سجل المشتريات)", "जो मैंने सच में चुकाया (खरीद इतिहास)"),
    "ph_paid": (
        "Which phones may see the paid prices", "Welche Handys die bezahlten Preise sehen dürfen", "Téléphones autorisés à voir les prix payés", "Qué móviles pueden ver los precios pagados", "Quali telefoni possono vedere i prezzi pagati",
        "Quais celulares podem ver os preços pagos", "Welke telefoons de betaalde prijzen mogen zien", "Które telefony mogą widzieć zapłacone ceny", "Каким телефонам видны уплаченные цены", "Яким телефонам видно сплачені ціни", "Ödenen fiyatları hangi telefonlar görebilir",
        "支払った価格を見られるスマホ", "哪些手机可以查看实付价格", "哪些手機可以查看實付價格", "지불한 가격을 볼 수 있는 휴대폰", "أي الهواتف يمكنها رؤية الأسعار المدفوعة", "कौन से फ़ोन चुकाई गई कीमतें देख सकते हैं"),
    "ph_paid_hint": (
        "What you bought and what it cost then goes from this PC to those phones, only over the encrypted line. No payment data is read or sent.", "Was du gekauft hast und was es gekostet hat, geht dann von diesem PC an diese Handys, nur über die verschlüsselte Leitung. Zahlungsdaten werden weder gelesen noch gesendet.",
        "Vos achats et leurs prix vont alors de ce PC à ces téléphones, uniquement par la liaison chiffrée. Aucune donnée de paiement n'est lue ni envoyée.", "Lo que compraste y lo que costó va entonces de este PC a esos móviles, solo por la línea cifrada. No se leen ni envían datos de pago.",
        "Ciò che hai comprato e quanto è costato va allora da questo PC a quei telefoni, solo sulla linea cifrata. Nessun dato di pagamento viene letto o inviato.", "O que você comprou e quanto custou vai então deste PC para esses celulares, só pela linha criptografada. Nenhum dado de pagamento é lido ou enviado.",
        "Wat je kocht en wat het kostte gaat dan van deze pc naar die telefoons, alleen via de versleutelde lijn. Betaalgegevens worden niet gelezen of verstuurd.", "To, co kupiono i ile kosztowało, trafia wtedy z tego PC na te telefony, tylko szyfrowanym łączem. Dane płatnicze nie są czytane ani wysyłane.",
        "Ваши покупки и их цены тогда передаются с этого ПК на эти телефоны, только по зашифрованному каналу. Платёжные данные не читаются и не отправляются.", "Ваші покупки та їхні ціни тоді передаються з цього ПК на ці телефони, лише зашифрованим каналом. Платіжні дані не читаються й не надсилаються.",
        "Ne aldığınız ve ne ödediğiniz bu PC'den o telefonlara yalnızca şifreli hat üzerinden gider. Ödeme bilgileri okunmaz ve gönderilmez.", "購入したものとその金額が、この PC からそれらのスマホへ暗号化された回線でのみ送られます。支払い情報は読み取らず、送信もしません。",
        "你买了什么、花了多少钱会从本机发送到这些手机，仅通过加密线路。不会读取或发送付款信息。", "你買了什麼、花了多少錢會從這台電腦傳到這些手機，僅透過加密線路。不會讀取或傳送付款資訊。", "무엇을 얼마에 샀는지가 이 PC에서 해당 휴대폰으로 암호화된 회선으로만 전송됩니다. 결제 정보는 읽거나 보내지 않습니다.",
        "ما اشتريته وثمنه ينتقل عندها من هذا الحاسوب إلى تلك الهواتف عبر الخط المشفّر فقط. لا تُقرأ بيانات الدفع ولا تُرسل.", "आपने क्या खरीदा और कितने में, यह तब इस PC से उन फ़ोन तक सिर्फ़ एन्क्रिप्टेड लाइन से जाता है। भुगतान का डेटा न पढ़ा जाता है, न भेजा जाता है।"),
    "ph_no_paid": (
        "This phone may not see the paid prices.", "Dieses Handy darf die bezahlten Preise nicht sehen.", "Ce téléphone ne peut pas voir les prix payés.", "Este móvil no puede ver los precios pagados.", "Questo telefono non può vedere i prezzi pagati.", "Este celular não pode ver os preços pagos.",
        "Deze telefoon mag de betaalde prijzen niet zien.", "Ten telefon nie może widzieć zapłaconych cen.", "Этому телефону нельзя видеть уплаченные цены.", "Цьому телефону не можна бачити сплачені ціни.", "Bu telefon ödenen fiyatları göremez.", "このスマホでは支払った価格を見られません。",
        "这部手机不能查看实付价格。", "這支手機不能查看實付價格。", "이 휴대폰은 지불한 가격을 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية الأسعار المدفوعة.", "यह फ़ोन चुकाई गई कीमतें नहीं देख सकता।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
