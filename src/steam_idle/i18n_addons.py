"""Texts about the DLCs of the own games (v3.4.9), in all 17 languages.

One row per key, in the order of ``LANGS``. What other windows say the same way is not said twice (``trophy_look``, ``gone_show`` and others).
"""
from __future__ import annotations

from .i18n_gone import LANGS, _ROWS as _GONE

_ROWS: dict[str, tuple[str, ...]] = {
    "addon_title": (
        "DLCs of your games", "DLCs deiner Spiele", "DLC de tes jeux", "DLC de tus juegos", "DLC dei tuoi giochi", "DLCs dos seus jogos", "DLC's van je games", "DLC do twoich gier", "DLC для ваших игр", "DLC для ваших ігор", "Oyunlarının DLC'leri", "所有ゲームの DLC", "你的游戏的 DLC", "你的遊戲的 DLC", "내 게임의 DLC", "إضافات ألعابك", "आपके गेमों के DLC"),
    "addon_hint": (
        "Shows which DLCs your games are missing, what they cost today and which are on sale. The program never buys anything; it only opens the store page.",
        "Zeigt, welche DLCs deinen Spielen fehlen, was sie heute kosten und welche im Angebot sind. Das Programm kauft nie etwas, es öffnet nur die Shopseite.",
        "Montre les DLC qui manquent à tes jeux, leur prix du jour et ceux en promotion. Le programme n'achète jamais rien, il ouvre seulement la page de la boutique.",
        "Muestra qué DLC les faltan a tus juegos, cuánto cuestan hoy y cuáles están en oferta. El programa nunca compra nada, solo abre la página de la tienda.",
        "Mostra quali DLC mancano ai tuoi giochi, quanto costano oggi e quali sono in offerta. Il programma non compra mai nulla, apre solo la pagina del negozio.",
        "Mostra quais DLCs faltam nos seus jogos, quanto custam hoje e quais estão em promoção. O programa nunca compra nada, só abre a página da loja.",
        "Laat zien welke DLC's je games missen, wat ze vandaag kosten en welke in de aanbieding zijn. Het programma koopt nooit iets, het opent alleen de winkelpagina.",
        "Pokazuje, których DLC brakuje twoim grom, ile dziś kosztują i które są w promocji. Program nigdy niczego nie kupuje, otwiera tylko stronę sklepu.",
        "Показывает, каких DLC не хватает вашим играм, сколько они стоят сегодня и какие продаются со скидкой. Программа ничего не покупает, она лишь открывает страницу магазина.",
        "Показує, яких DLC бракує вашим іграм, скільки вони коштують сьогодні та які продаються зі знижкою. Програма нічого не купує, вона лише відкриває сторінку магазину.",
        "Oyunlarında hangi DLC'lerin eksik olduğunu, bugünkü fiyatlarını ve indirimde olanları gösterir. Program asla bir şey satın almaz, yalnızca mağaza sayfasını açar.",
        "持っていない DLC と今日の価格、セール中のものを表示します。購入は一切行わず、ストアページを開くだけです。",
        "显示你的游戏缺少哪些 DLC、今天的价格以及哪些正在打折。程序绝不会购买任何东西，只会打开商店页面。",
        "顯示你的遊戲缺少哪些 DLC、今天的價格以及哪些正在特價。程式絕不會購買任何東西，只會開啟商店頁面。",
        "내 게임에 없는 DLC와 오늘 가격, 할인 중인 것을 보여 줍니다. 프로그램은 아무것도 구매하지 않으며 상점 페이지만 엽니다.",
        "يعرض الإضافات الناقصة في ألعابك وسعرها اليوم وما هو مخفّض منها. لا يشتري البرنامج شيئًا أبدًا، بل يفتح صفحة المتجر فقط.",
        "दिखाता है कि आपके गेमों में कौन से DLC नहीं हैं, आज उनकी क़ीमत क्या है और किन पर छूट है। प्रोग्राम कभी कुछ नहीं ख़रीदता, केवल दुकान का पेज खोलता है।"),
    "addon_on": (
        "Keep prices up to date by itself", "Preise von selbst aktuell halten", "Tenir les prix à jour tout seul", "Mantener los precios al día por sí solo", "Tenere aggiornati i prezzi da solo", "Manter os preços atualizados sozinho", "Prijzen vanzelf actueel houden", "Sam aktualizuj ceny", "Обновлять цены автоматически", "Оновлювати ціни автоматично", "Fiyatları kendiliğinden güncel tut", "価格を自動で最新に保つ", "自动更新价格", "自動更新價格", "가격을 자동으로 최신 상태로 유지", "تحديث الأسعار تلقائيًا", "क़ीमतें अपने आप ताज़ा रखें"),
    "addon_on_hint": (
        "One question to Steam for every 200 games and every 200 DLCs, without a key or a login.",
        "Eine Anfrage an Steam je 200 Spiele und je 200 DLCs, ohne Schlüssel und ohne Anmeldung.",
        "Une question à Steam pour 200 jeux et pour 200 DLC, sans clé ni connexion.",
        "Una consulta a Steam por cada 200 juegos y cada 200 DLC, sin clave ni inicio de sesión.",
        "Una richiesta a Steam ogni 200 giochi e ogni 200 DLC, senza chiave né accesso.",
        "Uma consulta à Steam a cada 200 jogos e a cada 200 DLCs, sem chave nem login.",
        "Eén vraag aan Steam per 200 games en per 200 DLC's, zonder sleutel of login.",
        "Jedno zapytanie do Steam na każde 200 gier i każde 200 DLC, bez klucza i logowania.",
        "Один запрос к Steam на каждые 200 игр и каждые 200 DLC, без ключа и входа.",
        "Один запит до Steam на кожні 200 ігор і кожні 200 DLC, без ключа та входу.",
        "Her 200 oyun ve her 200 DLC için Steam'e bir soru, anahtar veya giriş gerekmez.",
        "ゲーム 200 本ごと、DLC 200 個ごとに Steam へ 1 回問い合わせます。キーもログインも不要です。",
        "每 200 个游戏和每 200 个 DLC 向 Steam 查询一次，无需密钥或登录。",
        "每 200 個遊戲和每 200 個 DLC 向 Steam 查詢一次，無需金鑰或登入。",
        "게임 200개, DLC 200개마다 Steam에 한 번 묻습니다. 키나 로그인은 필요 없습니다.",
        "استعلام واحد من Steam لكل 200 لعبة ولكل 200 إضافة، دون مفتاح أو تسجيل دخول.",
        "हर 200 गेम और हर 200 DLC पर Steam से एक सवाल, बिना कुंजी या लॉगिन के।"),
    "addon_tell_none": _GONE["gone_tell_none"],
    "addon_tell_sale": (
        "When a missing DLC is on sale", "Wenn ein fehlendes DLC im Angebot ist", "Quand un DLC manquant est en promotion", "Cuando un DLC que falta está en oferta", "Quando un DLC mancante è in offerta", "Quando um DLC que falta estiver em promoção", "Als een ontbrekende DLC in de aanbieding is", "Gdy brakujące DLC jest w promocji", "Когда на недостающее DLC есть скидка", "Коли на відсутнє DLC є знижка", "Eksik bir DLC indirime girince", "未所持の DLC がセールになったとき", "缺少的 DLC 打折时", "缺少的 DLC 特價時", "없는 DLC가 할인할 때", "عند تخفيض إضافة ناقصة", "जब किसी छूटे DLC पर छूट हो"),
    "addon_tell_new": (
        "When there is a new DLC", "Wenn es ein neues DLC gibt", "Quand un nouveau DLC sort", "Cuando hay un DLC nuevo", "Quando esce un nuovo DLC", "Quando houver um DLC novo", "Als er een nieuwe DLC is", "Gdy pojawi się nowe DLC", "Когда выходит новое DLC", "Коли з'являється нове DLC", "Yeni bir DLC çıkınca", "新しい DLC が出たとき", "有新 DLC 时", "有新 DLC 時", "새 DLC가 나올 때", "عند صدور إضافة جديدة", "जब कोई नया DLC आए"),
    "addon_tell_both": (
        "Both", "Beides", "Les deux", "Ambos", "Entrambi", "Ambos", "Beide", "Oba", "Оба случая", "Обидва випадки", "İkisi de", "両方", "两者都通知", "兩者都通知", "둘 다", "كلاهما", "दोनों"),
    "addon_max": (
        "Only up to this price (0 = any)", "Nur bis zu diesem Preis (0 = egal)", "Seulement jusqu'à ce prix (0 = peu importe)", "Solo hasta este precio (0 = cualquiera)", "Solo fino a questo prezzo (0 = qualsiasi)", "Só até este preço (0 = qualquer)", "Alleen tot deze prijs (0 = maakt niet uit)", "Tylko do tej ceny (0 = dowolna)", "Только до этой цены (0 = любая)", "Лише до цієї ціни (0 = будь-яка)", "Yalnızca bu fiyata kadar (0 = fark etmez)", "この価格まで（0 = 制限なし）", "仅限此价格以内（0 = 不限）", "僅限此價格以內（0 = 不限）", "이 가격까지만 (0 = 상관없음)", "حتى هذا السعر فقط (0 = أي سعر)", "केवल इस क़ीमत तक (0 = कोई भी)"),
    "addon_max_hint": (
        "In the currency of your store. It only counts for messages, the list always shows everything.",
        "In der Währung deines Shops. Das gilt nur für Meldungen, die Liste zeigt immer alles.",
        "Dans la devise de ta boutique. Ne compte que pour les messages, la liste montre toujours tout.",
        "En la moneda de tu tienda. Solo cuenta para los avisos, la lista siempre lo muestra todo.",
        "Nella valuta del tuo negozio. Vale solo per i messaggi, l'elenco mostra sempre tutto.",
        "Na moeda da sua loja. Só vale para as mensagens, a lista sempre mostra tudo.",
        "In de valuta van je winkel. Geldt alleen voor meldingen, de lijst toont altijd alles.",
        "W walucie twojego sklepu. Dotyczy tylko powiadomień, lista zawsze pokazuje wszystko.",
        "В валюте вашего магазина. Действует только для сообщений, список всегда показывает всё.",
        "У валюті вашого магазину. Діє лише для повідомлень, список завжди показує все.",
        "Mağazanın para biriminde. Yalnızca bildirimler için geçerlidir, liste her zaman her şeyi gösterir.",
        "お使いのストアの通貨です。通知だけに適用され、一覧には常にすべて表示されます。",
        "以你的商店货币计。仅影响通知，列表始终显示全部。",
        "以你的商店貨幣計。僅影響通知，清單始終顯示全部。",
        "내 상점의 통화 기준입니다. 알림에만 적용되고 목록에는 항상 모두 표시됩니다.",
        "بعملة متجرك. يسري على الإشعارات فقط، أما القائمة فتعرض كل شيء دائمًا.",
        "आपकी दुकान की मुद्रा में। यह केवल संदेशों पर लागू है, सूची हमेशा सब दिखाती है।"),
    "addon_order_cut": (
        "Biggest discount first", "Größter Rabatt zuerst", "Plus grosse remise d'abord", "Mayor descuento primero", "Prima lo sconto maggiore", "Maior desconto primeiro", "Grootste korting eerst", "Największa zniżka najpierw", "Сначала самая большая скидка", "Спочатку найбільша знижка", "Önce en büyük indirim", "割引率の高い順", "折扣最大的在前", "折扣最大的在前", "할인율 높은 순", "الأكبر تخفيضًا أولًا", "सबसे बड़ी छूट पहले"),
    "addon_order_price": (
        "Cheapest first", "Billigstes zuerst", "Moins cher d'abord", "Más barato primero", "Prima il più economico", "Mais barato primeiro", "Goedkoopste eerst", "Najtańsze najpierw", "Сначала дешёвые", "Спочатку дешеві", "Önce en ucuz", "安い順", "最便宜的在前", "最便宜的在前", "저렴한 순", "الأرخص أولًا", "सबसे सस्ता पहले"),
    "addon_order_name": _GONE["gone_order_name"],
    "addon_order_game": (
        "By game", "Nach Spiel", "Par jeu", "Por juego", "Per gioco", "Por jogo", "Op game", "Według gry", "По игре", "За грою", "Oyuna göre", "ゲーム順", "按游戏", "依遊戲", "게임별", "حسب اللعبة", "गेम के अनुसार"),
    "addon_order_newest": (
        "Newest release first", "Neueste zuerst", "Sorties récentes d'abord", "Lanzamiento más reciente primero", "Prima le uscite più recenti", "Lançamentos mais novos primeiro", "Nieuwste eerst", "Najnowsze najpierw", "Сначала новые", "Спочатку нові", "Önce en yeni", "新しい順", "最新发布在前", "最新發行在前", "최신 출시 순", "الأحدث صدورًا أولًا", "सबसे नया पहले"),
    "addon_games_order": (
        "Order of the games", "Reihenfolge der Spiele", "Ordre des jeux", "Orden de los juegos", "Ordine dei giochi", "Ordem dos jogos", "Volgorde van de games", "Kolejność gier", "Порядок игр", "Порядок ігор", "Oyunların sırası", "ゲームの並び順", "游戏排序", "遊戲排序", "게임 순서", "ترتيب الألعاب", "गेमों का क्रम"),
    "addon_games_order_near": (
        "Fewest missing first", "Wo am wenigsten fehlt zuerst", "Le moins de DLC manquants d'abord", "Primero donde menos falta", "Prima dove manca meno", "Primeiro onde falta menos", "Waar het minst ontbreekt eerst", "Najpierw tam, gdzie brakuje najmniej", "Сначала где меньше не хватает", "Спочатку де бракує найменше", "Önce en az eksiği olan", "不足が少ない順", "缺得最少的在前", "缺得最少的在前", "적게 빠진 순", "الأقل نقصًا أولًا", "जहाँ सबसे कम बाक़ी है वह पहले"),
    "addon_games_order_cost": (
        "Cheapest to complete first", "Am billigsten vollständig zuerst", "Le moins cher à compléter d'abord", "Primero el más barato de completar", "Prima il più economico da completare", "Primeiro o mais barato de completar", "Goedkoopst compleet eerst", "Najpierw najtańsze do skompletowania", "Сначала дешевле собрать полностью", "Спочатку найдешевше зібрати повністю", "Önce tamamlaması en ucuz olan", "そろえる費用の安い順", "补齐花费最少的在前", "補齊花費最少的在前", "완성 비용이 적은 순", "الأرخص إكمالًا أولًا", "जिसे पूरा करना सबसे सस्ता है वह पहले"),
    "addon_games_order_name": _GONE["gone_order_name"],
    "addon_games_order_hours": _GONE["gone_order_hours"],
    "addon_music": (
        "Count soundtracks", "Soundtracks mitzählen", "Compter les bandes-son", "Contar las bandas sonoras", "Contare le colonne sonore", "Contar trilhas sonoras", "Soundtracks meetellen", "Licz ścieżki dźwiękowe", "Учитывать саундтреки", "Враховувати саундтреки", "Oyun müziklerini say", "サウンドトラックも数える", "计入原声音乐", "計入原聲音樂", "사운드트랙 포함", "احتساب الموسيقى التصويرية", "साउंडट्रैक भी गिनें"),
    "addon_soon": (
        "Show announced DLCs as well", "Auch angekündigte DLCs zeigen", "Afficher aussi les DLC annoncés", "Mostrar también los DLC anunciados", "Mostrare anche i DLC annunciati", "Mostrar também DLCs anunciados", "Ook aangekondigde DLC's tonen", "Pokazuj też zapowiedziane DLC", "Показывать и анонсированные DLC", "Показувати й анонсовані DLC", "Duyurulan DLC'leri de göster", "発表済みの DLC も表示", "也显示已公布的 DLC", "也顯示已公布的 DLC", "발표된 DLC도 표시", "عرض الإضافات المُعلنة أيضًا", "घोषित DLC भी दिखाएँ"),
    "addon_off": (
        "Show DLCs that cannot be bought", "Auch DLCs zeigen, die es nicht zu kaufen gibt", "Afficher aussi les DLC qui ne sont pas en vente", "Mostrar también los DLC que no se venden", "Mostrare anche i DLC non in vendita", "Mostrar também DLCs que não estão à venda", "Ook DLC's tonen die niet te koop zijn", "Pokazuj też DLC, których nie można kupić", "Показывать и DLC, которых нет в продаже", "Показувати й DLC, яких немає у продажу", "Satın alınamayan DLC'leri de göster", "購入できない DLC も表示", "也显示无法购买的 DLC", "也顯示無法購買的 DLC", "살 수 없는 DLC도 표시", "عرض الإضافات غير المعروضة للبيع", "जो DLC बिक्री में नहीं हैं वे भी दिखाएँ"),
    "addon_off_hint": (
        "They never count as missing, because nobody can complete a game that way.",
        "Sie zählen nie als fehlend, denn so könnte niemand ein Spiel vollständig bekommen.",
        "Ils ne comptent jamais comme manquants, sinon personne ne pourrait compléter un jeu.",
        "Nunca cuentan como faltantes, porque así nadie podría completar un juego.",
        "Non contano mai come mancanti, altrimenti nessuno potrebbe completare un gioco.",
        "Nunca contam como faltando, porque assim ninguém conseguiria completar um jogo.",
        "Ze tellen nooit als ontbrekend, want zo kan niemand een game compleet krijgen.",
        "Nigdy nie liczą się jako brakujące, bo wtedy nikt nie skompletowałby gry.",
        "Они никогда не считаются недостающими, иначе собрать игру полностью не смог бы никто.",
        "Вони ніколи не вважаються відсутніми, інакше ніхто не зміг би зібрати гру повністю.",
        "Asla eksik sayılmazlar, yoksa kimse bir oyunu tamamlayamazdı.",
        "不足には数えません。数えると誰もゲームをそろえられなくなるためです。",
        "它们从不算作缺少，否则没人能补齐一个游戏。",
        "它們從不算作缺少，否則沒人能補齊一個遊戲。",
        "빠진 것으로 세지 않습니다. 그러면 아무도 게임을 완성할 수 없기 때문입니다.",
        "لا تُحسب ناقصة أبدًا، وإلا لما أمكن لأحد إكمال أي لعبة.",
        "ये कभी छूटे हुए नहीं गिने जाते, वरना कोई भी गेम पूरा न कर पाता।"),
    "addon_days": (
        "Look for new DLCs every … days", "Alle … Tage nach neuen DLCs suchen", "Chercher de nouveaux DLC tous les … jours", "Buscar DLC nuevos cada … días", "Cercare nuovi DLC ogni … giorni", "Procurar DLCs novos a cada … dias", "Elke … dagen naar nieuwe DLC's zoeken", "Szukaj nowych DLC co … dni", "Искать новые DLC каждые … дней", "Шукати нові DLC кожні … днів", "Her … günde bir yeni DLC ara", "新しい DLC を探す間隔（日）", "每隔 … 天查找新 DLC", "每隔 … 天尋找新 DLC", "새 DLC 찾기 간격(일)", "البحث عن إضافات جديدة كل … أيام", "हर … दिन में नए DLC खोजें"),
    "addon_played": (
        "Only games with at least … hours", "Nur Spiele mit mindestens … Stunden", "Seulement les jeux avec au moins … heures", "Solo juegos con al menos … horas", "Solo giochi con almeno … ore", "Só jogos com pelo menos … horas", "Alleen games met minstens … uur", "Tylko gry z co najmniej … godzinami", "Только игры, где не меньше … часов", "Лише ігри, де щонайменше … годин", "Yalnızca en az … saat oynananlar", "プレイ時間が次以上のゲームのみ（時間）", "仅限至少玩了 … 小时的游戏", "僅限至少玩了 … 小時的遊戲", "플레이 시간이 이만큼 이상인 게임만(시간)", "الألعاب التي فيها … ساعات على الأقل فقط", "केवल वे गेम जिनमें कम से कम … घंटे हैं"),
    "addon_skip_hint": (
        "AppIDs of games or single DLCs, with commas in between. They count neither in the list nor in the sums.",
        "AppIDs von Spielen oder einzelnen DLCs, mit Komma getrennt. Sie zählen weder in der Liste noch in den Summen.",
        "AppID de jeux ou de DLC, séparés par des virgules. Ils ne comptent ni dans la liste ni dans les totaux.",
        "AppID de juegos o de DLC sueltos, separados por comas. No cuentan ni en la lista ni en las sumas.",
        "AppID di giochi o singoli DLC, separati da virgole. Non contano né nell'elenco né nei totali.",
        "AppIDs de jogos ou de DLCs avulsos, separados por vírgulas. Não contam na lista nem nas somas.",
        "AppID's van games of losse DLC's, met komma's ertussen. Ze tellen niet mee in de lijst en ook niet in de totalen.",
        "AppID gier lub pojedynczych DLC, oddzielone przecinkami. Nie liczą się ani na liście, ani w sumach.",
        "AppID игр или отдельных DLC через запятую. Они не учитываются ни в списке, ни в суммах.",
        "AppID ігор або окремих DLC через кому. Вони не враховуються ні у списку, ні в сумах.",
        "Oyunların veya tek tek DLC'lerin AppID'leri, virgülle ayrılmış. Ne listede ne de toplamlarda sayılırlar.",
        "ゲームまたは個別の DLC の AppID をカンマ区切りで入力します。一覧にも合計にも含まれません。",
        "游戏或单个 DLC 的 AppID，用逗号分隔。它们既不出现在列表中，也不计入总和。",
        "遊戲或單個 DLC 的 AppID，以逗號分隔。它們既不出現在清單中，也不計入總和。",
        "게임이나 개별 DLC의 AppID를 쉼표로 구분합니다. 목록과 합계에서 모두 제외됩니다.",
        "معرّفات AppID للألعاب أو لإضافات مفردة، تفصل بينها فواصل. لا تُحسب في القائمة ولا في المجاميع.",
        "गेमों या अलग-अलग DLC के AppID, बीच में अल्पविराम। ये न सूची में गिने जाते हैं, न जोड़ में।"),
    "addon_show_all": (
        "All missing", "Alle fehlenden", "Tous les manquants", "Todos los que faltan", "Tutti i mancanti", "Todos os que faltam", "Alle ontbrekende", "Wszystkie brakujące", "Все недостающие", "Усі відсутні", "Tüm eksikler", "未所持すべて", "所有缺少的", "所有缺少的", "없는 것 전체", "كل الناقصة", "सभी छूटे हुए"),
    "addon_show_sale": (
        "On sale", "Im Angebot", "En promotion", "En oferta", "In offerta", "Em promoção", "In de aanbieding", "W promocji", "Со скидкой", "Зі знижкою", "İndirimde", "セール中", "打折中", "特價中", "할인 중", "مخفّضة", "छूट पर"),
    "addon_show_free": (
        "Free", "Gratis", "Gratuits", "Gratis", "Gratis", "Grátis", "Gratis", "Darmowe", "Бесплатные", "Безкоштовні", "Ücretsiz", "無料", "免费", "免費", "무료", "مجانية", "मुफ़्त"),
    "addon_show_news": (
        "New", "Neu", "Nouveaux", "Nuevos", "Nuovi", "Novos", "Nieuw", "Nowe", "Новые", "Нові", "Yeni", "新着", "新增", "新增", "신규", "جديدة", "नए"),
    "addon_show_games": (
        "Games", "Spiele", "Jeux", "Juegos", "Giochi", "Jogos", "Games", "Gry", "Игры", "Ігри", "Oyunlar", "ゲーム別", "游戏", "遊戲", "게임별", "الألعاب", "गेम"),
    "addon_state_free": (
        "free", "gratis", "gratuit", "gratis", "gratis", "grátis", "gratis", "za darmo", "бесплатно", "безкоштовно", "ücretsiz", "無料", "免费", "免費", "무료", "مجاني", "मुफ़्त"),
    "addon_state_soon": (
        "announced", "angekündigt", "annoncé", "anunciado", "annunciato", "anunciado", "aangekondigd", "zapowiedziane", "анонсировано", "анонсовано", "duyuruldu", "発表済み", "已公布", "已公布", "발표됨", "مُعلن عنه", "घोषित"),
    "addon_state_off": (
        "cannot be bought", "nicht zu kaufen", "pas en vente", "no se vende", "non in vendita", "não está à venda", "niet te koop", "nie do kupienia", "нет в продаже", "немає у продажу", "satışta değil", "購入不可", "无法购买", "無法購買", "구매 불가", "غير معروض للبيع", "बिक्री में नहीं"),
    "addon_col_full": (
        "Without discount", "Ohne Rabatt", "Sans remise", "Sin descuento", "Senza sconto", "Sem desconto", "Zonder korting", "Bez zniżki", "Без скидки", "Без знижки", "İndirimsiz", "通常価格", "原价", "原價", "할인 전", "بدون تخفيض", "छूट के बिना"),
    "addon_col_have": (
        "You have", "Du hast", "Tu as", "Tienes", "Hai", "Você tem", "Je hebt", "Masz", "У вас есть", "У вас є", "Sende olan", "所持", "已拥有", "已擁有", "보유", "لديك", "आपके पास"),
    "addon_col_left": (
        "Missing", "Fehlen", "Manquants", "Faltan", "Mancano", "Faltam", "Ontbreken", "Brakuje", "Не хватает", "Бракує", "Eksik", "不足", "缺少", "缺少", "없음", "الناقصة", "बाक़ी"),
    "addon_col_cost": (
        "All missing cost", "Alle fehlenden kosten", "Prix des manquants", "Cuestan todos", "Costo dei mancanti", "Custam todos", "Alle ontbrekende kosten", "Koszt brakujących", "Цена недостающих", "Ціна відсутніх", "Eksiklerin tutarı", "不足分の合計", "补齐所需", "補齊所需", "없는 것 합계", "كلفة الناقص", "सभी बाक़ी की क़ीमत"),
    "addon_have": (
        "{have} of {all}", "{have} von {all}", "{have} sur {all}", "{have} de {all}", "{have} di {all}", "{have} de {all}", "{have} van {all}", "{have} z {all}", "{have} из {all}", "{have} з {all}", "{have} / {all}", "{have} / {all}", "{have} / {all}", "{have} / {all}", "{have} / {all}", "{have} من {all}", "{have} / {all}"),
    "addon_only": (
        "Only the DLCs of this game", "Nur die DLCs dieses Spiels", "Seulement les DLC de ce jeu", "Solo los DLC de este juego", "Solo i DLC di questo gioco", "Só os DLCs deste jogo", "Alleen de DLC's van deze game", "Tylko DLC tej gry", "Только DLC этой игры", "Лише DLC цієї гри", "Yalnızca bu oyunun DLC'leri", "このゲームの DLC だけ", "仅此游戏的 DLC", "僅此遊戲的 DLC", "이 게임의 DLC만", "إضافات هذه اللعبة فقط", "केवल इस गेम के DLC"),
    "addon_sum": (
        "Missing DLCs: {n} in {games} games, {sale} of them on sale.", "Fehlende DLCs: {n} in {games} Spielen, davon {sale} im Angebot.", "DLC manquants : {n} dans {games} jeux, dont {sale} en promotion.", "DLC que faltan: {n} en {games} juegos, {sale} de ellos en oferta.", "DLC mancanti: {n} in {games} giochi, di cui {sale} in offerta.", "DLCs que faltam: {n} em {games} jogos, {sale} deles em promoção.", "Ontbrekende DLC's: {n} in {games} games, waarvan {sale} in de aanbieding.", "Brakujące DLC: {n} w {games} grach, w promocji: {sale}.", "Не хватает DLC: {n} (игр: {games}), со скидкой: {sale}.", "Бракує DLC: {n} (ігор: {games}), зі знижкою: {sale}.", "Eksik DLC: {games} oyunda {n}, indirimde olan {sale}.", "未所持の DLC: ゲーム {games} 本で {n} 個、うちセール中 {sale} 個。", "缺少的 DLC：{games} 个游戏共 {n} 个，其中 {sale} 个打折。", "缺少的 DLC：{games} 個遊戲共 {n} 個，其中 {sale} 個特價。", "없는 DLC: 게임 {games}개에 {n}개, 그중 할인 {sale}개.", "الإضافات الناقصة: {n} في {games} لعبة، منها {sale} مخفّضة.", "छूटे हुए DLC: {games} गेमों में {n}, इनमें से {sale} छूट पर।"),
    "addon_sum_cost": (
        "All of them together: {price}.", "Alle zusammen: {price}.", "Tous ensemble : {price}.", "Todos juntos: {price}.", "Tutti insieme: {price}.", "Todos juntos: {price}.", "Allemaal samen: {price}.", "Wszystkie razem: {price}.", "Все вместе: {price}.", "Усі разом: {price}.", "Hepsi birlikte: {price}.", "すべて合わせて {price}。", "全部合计：{price}。", "全部合計：{price}。", "모두 합쳐 {price}.", "كلها معًا: {price}.", "सब मिलाकर: {price}।"),
    "addon_sum_save": (
        "All of them together: {price} instead of {full}.", "Alle zusammen: {price} statt {full}.", "Tous ensemble : {price} au lieu de {full}.", "Todos juntos: {price} en vez de {full}.", "Tutti insieme: {price} invece di {full}.", "Todos juntos: {price} em vez de {full}.", "Allemaal samen: {price} in plaats van {full}.", "Wszystkie razem: {price} zamiast {full}.", "Все вместе: {price} вместо {full}.", "Усі разом: {price} замість {full}.", "Hepsi birlikte: {full} yerine {price}.", "すべて合わせて {price}（通常 {full}）。", "全部合计：{price}，原价 {full}。", "全部合計：{price}，原價 {full}。", "모두 합쳐 {price} (할인 전 {full}).", "كلها معًا: {price} بدلًا من {full}.", "सब मिलाकर: {full} की जगह {price}।"),
    "addon_unsure": (
        "This PC does not know which DLCs you own, because Steam's list of licences is missing. So the list also names some that you have.",
        "Dieser PC weiß nicht, welche DLCs dir gehören, denn Steams Lizenzliste fehlt. Deshalb stehen auch welche in der Liste, die du schon hast.",
        "Ce PC ne sait pas quels DLC tu possèdes, car la liste des licences de Steam manque. La liste en contient donc que tu as déjà.",
        "Este PC no sabe qué DLC tienes, porque falta la lista de licencias de Steam. Por eso la lista incluye algunos que ya tienes.",
        "Questo PC non sa quali DLC possiedi, perché manca l'elenco delle licenze di Steam. Nell'elenco ci sono quindi anche DLC che hai già.",
        "Este PC não sabe quais DLCs você tem, porque falta a lista de licenças da Steam. Por isso a lista inclui alguns que você já tem.",
        "Deze pc weet niet welke DLC's je hebt, want de licentielijst van Steam ontbreekt. Daarom staan er ook DLC's in de lijst die je al hebt.",
        "Ten komputer nie wie, które DLC posiadasz, bo brakuje listy licencji Steam. Dlatego na liście są też takie, które już masz.",
        "Этот ПК не знает, какие DLC у вас есть: нет списка лицензий Steam. Поэтому в списке есть и те, что у вас уже есть.",
        "Цей ПК не знає, які DLC у вас є: немає списку ліцензій Steam. Тому у списку є й ті, які ви вже маєте.",
        "Steam'in lisans listesi olmadığı için bu PC hangi DLC'lere sahip olduğunu bilmiyor. Bu yüzden listede zaten sende olanlar da var.",
        "Steam のライセンス一覧がないため、この PC では所持している DLC がわかりません。所持済みのものも一覧に含まれています。",
        "由于缺少 Steam 的许可证列表，这台电脑不知道你拥有哪些 DLC。因此列表中也包含你已拥有的。",
        "由於缺少 Steam 的授權清單，這台電腦不知道你擁有哪些 DLC。因此清單中也包含你已擁有的。",
        "Steam의 라이선스 목록이 없어 이 PC는 어떤 DLC를 가지고 있는지 모릅니다. 그래서 이미 가진 것도 목록에 있습니다.",
        "لا يعرف هذا الحاسوب الإضافات التي تملكها لأن قائمة تراخيص Steam غير موجودة. لذلك تضم القائمة إضافات لديك بالفعل.",
        "इस PC को नहीं पता कि आपके पास कौन से DLC हैं, क्योंकि Steam की लाइसेंस सूची नहीं है। इसलिए सूची में वे भी हैं जो आपके पास पहले से हैं।"),
    "addon_progress": (
        "Steam is being asked: {done} of {total} games and DLCs", "Steam wird gefragt: {done} von {total} Spielen und DLCs", "Steam est interrogé : {done} jeux et DLC sur {total}", "Preguntando a Steam: {done} de {total} juegos y DLC", "Richiesta a Steam: {done} giochi e DLC su {total}", "Consultando a Steam: {done} de {total} jogos e DLCs", "Steam wordt gevraagd: {done} van {total} games en DLC's", "Pytanie Steam: {done} z {total} gier i DLC", "Запрос к Steam: {done} из {total} игр и DLC", "Запит до Steam: {done} з {total} ігор і DLC", "Steam'e soruluyor: {total} oyun ve DLC'den {done}", "Steam に問い合わせ中: ゲームと DLC {total} 件中 {done} 件", "正在查询 Steam：游戏和 DLC {done} / {total}", "正在查詢 Steam：遊戲和 DLC {done} / {total}", "Steam에 묻는 중: 게임 및 DLC {total}개 중 {done}개", "جارٍ سؤال Steam: {done} من {total} لعبة وإضافة", "Steam से पूछा जा रहा है: {total} में से {done} गेम और DLC"),
    "addon_say_sale": (
        "{game}: {name} for {price}", "{game}: {name} für {price}", "{game} : {name} à {price}", "{game}: {name} por {price}", "{game}: {name} a {price}", "{game}: {name} por {price}", "{game}: {name} voor {price}", "{game}: {name} za {price}", "{game}: {name} за {price}", "{game}: {name} за {price}", "{game}: {name}, {price}", "{game}: {name} {price}", "{game}：{name}，{price}", "{game}：{name}，{price}", "{game}: {name} {price}", "{game}: ‏{name} بسعر {price}", "{game}: {name}, {price}"),
    "addon_say_new": (
        "New for {game}: {name} ({price})", "Neu für {game}: {name} ({price})", "Nouveau pour {game} : {name} ({price})", "Nuevo para {game}: {name} ({price})", "Novità per {game}: {name} ({price})", "Novo para {game}: {name} ({price})", "Nieuw voor {game}: {name} ({price})", "Nowe do {game}: {name} ({price})", "Новое для {game}: {name} ({price})", "Нове для {game}: {name} ({price})", "{game} için yeni: {name} ({price})", "{game} の新着: {name}（{price}）", "{game} 新增：{name}（{price}）", "{game} 新增：{name}（{price}）", "{game} 신규: {name} ({price})", "جديد للعبة {game}: ‏{name} ({price})", "{game} के लिए नया: {name} ({price})"),
    "addon_plain": (
        "News about DLCs: {n}", "Neues zu DLCs: {n}", "Nouvelles des DLC : {n}", "Novedades de DLC: {n}", "Novità sui DLC: {n}", "Novidades de DLCs: {n}", "Nieuws over DLC's: {n}", "Nowości o DLC: {n}", "Новости о DLC: {n}", "Новини про DLC: {n}", "DLC haberleri: {n}", "DLC の新着情報: {n}", "DLC 新消息：{n}", "DLC 新消息：{n}", "DLC 소식: {n}", "أخبار الإضافات: {n}", "DLC की ख़बरें: {n}"),
    "addon_log": (
        "games: {games} · missing DLCs: {n} · on sale: {sale}", "Spiele: {games} · fehlende DLCs: {n} · im Angebot: {sale}", "jeux : {games} · DLC manquants : {n} · en promotion : {sale}", "juegos: {games} · DLC que faltan: {n} · en oferta: {sale}", "giochi: {games} · DLC mancanti: {n} · in offerta: {sale}", "jogos: {games} · DLCs que faltam: {n} · em promoção: {sale}", "games: {games} · ontbrekende DLC's: {n} · in de aanbieding: {sale}", "gry: {games} · brakujące DLC: {n} · w promocji: {sale}", "игр: {games} · не хватает DLC: {n} · со скидкой: {sale}", "ігор: {games} · бракує DLC: {n} · зі знижкою: {sale}", "oyun: {games} · eksik DLC: {n} · indirimde: {sale}", "ゲーム: {games} · 未所持の DLC: {n} · セール中: {sale}", "游戏：{games} · 缺少的 DLC：{n} · 打折：{sale}", "遊戲：{games} · 缺少的 DLC：{n} · 特價：{sale}", "게임: {games} · 없는 DLC: {n} · 할인 중: {sale}", "الألعاب: {games} · الإضافات الناقصة: {n} · المخفّضة: {sale}", "गेम: {games} · छूटे हुए DLC: {n} · छूट पर: {sale}"),
    "addon_err_changed": (
        "Steam's shop says next to nothing about the DLCs right now. That is very likely a hiccup, so the last known list stays.",
        "Steams Shop sagt gerade fast nichts zu den DLCs. Das ist sehr wahrscheinlich ein Aussetzer, deshalb bleibt die letzte bekannte Liste stehen.",
        "La boutique Steam ne dit presque rien des DLC en ce moment. C'est très probablement un raté, donc la dernière liste connue reste.",
        "La tienda de Steam no dice casi nada de los DLC ahora mismo. Seguramente es un fallo pasajero, así que se queda la última lista conocida.",
        "Il negozio di Steam ora non dice quasi nulla dei DLC. Molto probabilmente è un singhiozzo, quindi resta l'ultimo elenco noto.",
        "A loja da Steam quase não diz nada sobre os DLCs agora. Muito provavelmente é uma falha passageira, então fica a última lista conhecida.",
        "De winkel van Steam zegt nu bijna niets over de DLC's. Dat is vrijwel zeker een hapering, dus de laatst bekende lijst blijft staan.",
        "Sklep Steam nie mówi teraz prawie nic o DLC. To najpewniej chwilowa usterka, więc zostaje ostatnia znana lista.",
        "Магазин Steam сейчас почти ничего не говорит о DLC. Скорее всего, это сбой, поэтому остаётся последний известный список.",
        "Магазин Steam зараз майже нічого не каже про DLC. Найімовірніше, це збій, тому лишається останній відомий список.",
        "Steam mağazası şu anda DLC'ler hakkında neredeyse hiçbir şey söylemiyor. Bu büyük olasılıkla geçici bir aksaklık, bu yüzden bilinen son liste kalıyor.",
        "Steam ストアが今、DLC の情報をほとんど返しません。一時的な不具合の可能性が高いため、前回の一覧をそのまま表示します。",
        "Steam 商店目前几乎不提供 DLC 信息。这很可能是暂时故障，因此保留上次的列表。",
        "Steam 商店目前幾乎不提供 DLC 資訊。這很可能是暫時故障，因此保留上次的清單。",
        "Steam 상점이 지금 DLC에 대해 거의 답하지 않습니다. 일시적인 오류일 가능성이 커서 마지막 목록을 그대로 둡니다.",
        "لا يذكر متجر Steam الآن شيئًا تقريبًا عن الإضافات. هذا على الأرجح خلل عابر، لذلك تبقى آخر قائمة معروفة.",
        "Steam की दुकान अभी DLC के बारे में लगभग कुछ नहीं बता रही। यह संभवतः अस्थायी गड़बड़ी है, इसलिए पिछली सूची बनी रहती है।"),
    "ph_addons": (
        "DLCs of your games on phones", "DLCs deiner Spiele auf Handys", "DLC de tes jeux sur téléphones", "DLC de tus juegos en móviles", "DLC dei tuoi giochi sui telefoni", "DLCs dos seus jogos nos celulares", "DLC's van je games op telefoons", "DLC do twoich gier na telefonach", "DLC для ваших игр на телефонах", "DLC для ваших ігор на телефонах", "Oyunlarının DLC'leri telefonlarda", "所有ゲームの DLC をスマホに表示", "在手机上显示你的游戏的 DLC", "在手機上顯示你的遊戲的 DLC", "휴대폰에 내 게임의 DLC 표시", "إضافات ألعابك على الهواتف", "फ़ोन पर आपके गेमों के DLC"),
    "ph_addons_hint": (
        "The phone gets the names and prices of the missing DLCs, and how many DLCs you have of each game. Hidden games stay out.",
        "Das Handy bekommt die Namen und Preise der fehlenden DLCs und wie viele DLCs du je Spiel hast. Ausgeblendete Spiele bleiben draußen.",
        "Le téléphone reçoit les noms et les prix des DLC manquants, et combien de DLC tu as par jeu. Les jeux masqués restent exclus.",
        "El móvil recibe los nombres y precios de los DLC que faltan y cuántos DLC tienes de cada juego. Los juegos ocultos quedan fuera.",
        "Il telefono riceve i nomi e i prezzi dei DLC mancanti e quanti DLC hai per ogni gioco. I giochi nascosti restano fuori.",
        "O celular recebe os nomes e preços dos DLCs que faltam e quantos DLCs você tem de cada jogo. Jogos ocultos ficam de fora.",
        "De telefoon krijgt de namen en prijzen van de ontbrekende DLC's en hoeveel DLC's je per game hebt. Verborgen games blijven buiten beeld.",
        "Telefon dostaje nazwy i ceny brakujących DLC oraz liczbę DLC, które masz w każdej grze. Ukryte gry są pomijane.",
        "Телефон получает названия и цены недостающих DLC и сколько DLC у вас есть для каждой игры. Скрытые игры не передаются.",
        "Телефон отримує назви й ціни відсутніх DLC та скільки DLC ви маєте для кожної гри. Приховані ігри не передаються.",
        "Telefon eksik DLC'lerin adlarını ve fiyatlarını, ayrıca her oyunda kaç DLC'n olduğunu alır. Gizli oyunlar gönderilmez.",
        "スマホには、未所持の DLC の名前と価格、ゲームごとの所持数が届きます。非表示のゲームは送られません。",
        "手机会收到缺少的 DLC 的名称和价格，以及你每个游戏拥有的 DLC 数量。隐藏的游戏不会发送。",
        "手機會收到缺少的 DLC 的名稱和價格，以及你每個遊戲擁有的 DLC 數量。隱藏的遊戲不會傳送。",
        "휴대폰은 없는 DLC의 이름과 가격, 게임별 보유 DLC 수를 받습니다. 숨긴 게임은 제외됩니다.",
        "يتلقى الهاتف أسماء الإضافات الناقصة وأسعارها وعدد ما لديك من كل لعبة. تبقى الألعاب المخفية خارجها.",
        "फ़ोन को छूटे हुए DLC के नाम और क़ीमतें मिलती हैं, और हर गेम के कितने DLC आपके पास हैं। छिपे हुए गेम बाहर रहते हैं।"),
    "ph_no_addons": (
        "This phone may not see the DLCs of your games.", "Dieses Handy darf die DLCs deiner Spiele nicht sehen.", "Ce téléphone ne peut pas voir les DLC de tes jeux.", "Este móvil no puede ver los DLC de tus juegos.", "Questo telefono non può vedere i DLC dei tuoi giochi.", "Este celular não pode ver os DLCs dos seus jogos.", "Deze telefoon mag de DLC's van je games niet zien.", "Ten telefon nie może widzieć DLC do twoich gier.", "Этому телефону нельзя видеть DLC для ваших игр.", "Цьому телефону не можна бачити DLC для ваших ігор.", "Bu telefon oyunlarının DLC'lerini göremez.", "このスマホでは所有ゲームの DLC を表示できません。", "这部手机不能查看你的游戏的 DLC。", "這支手機不能查看你的遊戲的 DLC。", "이 휴대폰은 내 게임의 DLC를 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية إضافات ألعابك.", "यह फ़ोन आपके गेमों के DLC नहीं देख सकता।"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
