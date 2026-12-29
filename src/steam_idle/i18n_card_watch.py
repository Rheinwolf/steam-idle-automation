"""Texts of the card watch (v3.3.1), in all 17 languages.

One row per key, in the order of ``LANGS``. ``packaging/card_watch_l10n.py`` copies some of them into the phone apps.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "cw_title": (
        "Card watch", "Kartenwächter", "Veille des cartes", "Vigilancia de cromos", "Controllo carte", "Vigia de cartas", "Kaartenwacht", "Strażnik kart", "Слежение за карточками", "Стеження за картками",
        "Kart nöbetçisi", "カード見張り", "卡牌看守", "卡片看守", "카드 지킴이", "مراقب البطاقات", "कार्ड पहरेदार"),
    "cw_hint": (
        "A new game often brings trading cards along, and nobody collects them until somebody presses start. The card watch reads your badges page every few hours and starts the collecting itself. It needs the web login (sessionid and steamLoginSecure). If you stop it by hand, those games stay alone until more cards come.",
        "Ein neues Spiel bringt oft Sammelkarten mit, und die liegen herum, bis jemand auf Start drückt. Der Kartenwächter liest alle paar Stunden deine Abzeichen-Seite und startet das Holen selbst. Dafür braucht es den Web-Login (sessionid und steamLoginSecure). Stoppst du von Hand, lässt er diese Spiele in Ruhe, bis neue Karten dazukommen.",
        "Un nouveau jeu apporte souvent des cartes, et personne ne les récupère tant qu'on n'appuie pas sur démarrer. La veille lit votre page de badges toutes les quelques heures et lance la collecte elle-même. Il faut la connexion web (sessionid et steamLoginSecure). Si vous l'arrêtez à la main, ces jeux restent tranquilles jusqu'à l'arrivée d'autres cartes.",
        "Un juego nuevo suele traer cromos, y nadie los recoge hasta que alguien pulsa iniciar. La vigilancia lee tu página de insignias cada pocas horas y empieza a conseguirlos sola. Necesita el inicio de sesión web (sessionid y steamLoginSecure). Si la detienes a mano, esos juegos quedan en paz hasta que haya más cromos.",
        "Un gioco nuovo porta spesso delle carte, e nessuno le raccoglie finché qualcuno non preme avvia. Il controllo legge la tua pagina delle medaglie ogni poche ore e avvia la raccolta da solo. Serve l'accesso web (sessionid e steamLoginSecure). Se lo fermi a mano, quei giochi restano in pace finché non arrivano altre carte.",
        "Um jogo novo costuma trazer cartas, e ninguém as coleta até alguém apertar iniciar. O vigia lê sua página de insígnias a cada poucas horas e começa a coleta sozinho. Precisa do login web (sessionid e steamLoginSecure). Se você parar manualmente, esses jogos ficam em paz até surgirem mais cartas.",
        "Een nieuwe game brengt vaak ruilkaarten mee, en die blijven liggen tot iemand op start drukt. De kaartenwacht leest om de paar uur je badgepagina en begint zelf met halen. Daarvoor is de weblogin nodig (sessionid en steamLoginSecure). Stop je met de hand, dan blijven die games met rust tot er meer kaarten komen.",
        "Nowa gra często ma karty kolekcjonerskie i nikt ich nie zbiera, dopóki ktoś nie naciśnie startu. Strażnik co kilka godzin czyta twoją stronę odznak i sam zaczyna zbierać. Potrzebne jest logowanie webowe (sessionid i steamLoginSecure). Po ręcznym zatrzymaniu te gry mają spokój, aż przybędzie kart.",
        "Новая игра часто приносит карточки, и никто их не собирает, пока кто-нибудь не нажмёт «Старт». Программа раз в несколько часов читает вашу страницу значков и сама начинает сбор. Нужен веб-вход (sessionid и steamLoginSecure). Если остановить вручную, эти игры не трогаются, пока не появятся новые карточки.",
        "Нова гра часто приносить картки, і ніхто їх не збирає, доки хтось не натисне «Старт». Програма кожні кілька годин читає вашу сторінку значків і сама починає збір. Потрібен вебвхід (sessionid і steamLoginSecure). Якщо зупинити вручну, ці ігри не чіпаються, доки не з'являться нові картки.",
        "Yeni bir oyun çoğu zaman koleksiyon kartı getirir ve biri başlata basana kadar kimse toplamaz. Kart nöbetçisi birkaç saatte bir rozet sayfanızı okur ve toplamayı kendisi başlatır. Web girişi gerekir (sessionid ve steamLoginSecure). Elle durdurursanız yeni kart gelene kadar o oyunlara dokunmaz.",
        "新しいゲームにはカードが付いてくることが多いのに、誰かが開始を押すまで集められません。カード見張りは数時間ごとにバッジページを読み、自分で収集を始めます。ウェブログイン（sessionid と steamLoginSecure）が必要です。手動で止めると、カードが増えるまでそのゲームには触れません。",
        "新游戏常常带有集换式卡牌，但没人按开始就不会去收集。卡牌看守每隔几小时读取你的徽章页面，并自动开始收集。需要网页登录（sessionid 和 steamLoginSecure）。如果你手动停止，在出现新卡牌之前不会再动这些游戏。",
        "新遊戲常常附有集換式卡片，但沒人按開始就不會去收集。卡片看守每隔幾小時讀取你的徽章頁面，並自動開始收集。需要網頁登入（sessionid 和 steamLoginSecure）。如果你手動停止，在出現新卡片之前不會再動這些遊戲。",
        "새 게임에는 트레이딩 카드가 딸려 오는 경우가 많지만 누군가 시작을 누르기 전에는 모이지 않습니다. 카드 지킴이는 몇 시간마다 배지 페이지를 읽고 스스로 모으기 시작합니다. 웹 로그인(sessionid와 steamLoginSecure)이 필요합니다. 직접 멈추면 카드가 더 생길 때까지 그 게임들은 건드리지 않습니다.",
        "كثيرًا ما تأتي اللعبة الجديدة ببطاقات، ولا يجمعها أحد حتى يضغط شخص على بدء. يقرأ مراقب البطاقات صفحة شاراتك كل بضع ساعات ويبدأ الجمع بنفسه. يحتاج إلى تسجيل الدخول عبر الويب (sessionid وsteamLoginSecure). إذا أوقفته يدويًا يترك تلك الألعاب حتى تأتي بطاقات جديدة.",
        "नया गेम अक्सर ट्रेडिंग कार्ड साथ लाता है, और जब तक कोई शुरू न दबाए, उन्हें कोई इकट्ठा नहीं करता। कार्ड पहरेदार हर कुछ घंटों में आपका बैज पेज पढ़ता है और खुद इकट्ठा करना शुरू करता है। इसके लिए वेब लॉगिन (sessionid और steamLoginSecure) चाहिए। हाथ से रोकने पर वे गेम तब तक छोड़ दिए जाते हैं जब तक और कार्ड न आएँ।"),
    "cw_on": (
        "Look for open trading cards by itself", "Von selbst nach offenen Sammelkarten schauen", "Chercher les cartes restantes automatiquement", "Buscar cromos pendientes automáticamente", "Cercare da solo le carte rimaste",
        "Procurar cartas pendentes sozinho", "Vanzelf naar openstaande ruilkaarten kijken", "Samodzielnie szukaj kart do zdobycia", "Искать оставшиеся карточки автоматически", "Шукати картки, що лишилися, автоматично",
        "Kalan kartları kendiliğinden ara", "残りのカードを自動で探す", "自动查找剩余卡牌", "自動尋找剩餘卡片", "남은 카드를 자동으로 찾기", "البحث عن البطاقات المتبقية تلقائيًا", "बचे हुए कार्ड अपने आप खोजें"),
    "cw_hours": (
        "Look every (hours)", "Nachschauen alle (Stunden)", "Vérifier toutes les (heures)", "Mirar cada (horas)", "Controllare ogni (ore)", "Verificar a cada (horas)", "Kijken om de (uren)", "Sprawdzaj co (godziny)", "Проверять каждые (часов)", "Перевіряти кожні (годин)",
        "Şu kadar saatte bir bak", "確認の間隔（時間）", "查看间隔（小时）", "查看間隔（小時）", "확인 간격(시간)", "البحث كل (ساعات)", "इतने घंटे में देखें"),
    "cw_do": (
        "When cards are open", "Wenn Karten offen sind", "Quand il reste des cartes", "Cuando haya cromos pendientes", "Quando ci sono carte", "Quando houver cartas", "Als er kaarten openstaan", "Gdy są karty do zdobycia", "Если карточки есть", "Якщо картки є",
        "Kart kaldığında", "カードが残っているとき", "有剩余卡牌时", "有剩餘卡片時", "카드가 남아 있으면", "عند وجود بطاقات متبقية", "कार्ड बाकी होने पर"),
    "cw_do_start": (
        "Collect them", "Holen", "Les récupérer", "Conseguirlos", "Raccoglierle", "Coletar", "Ophalen", "Zbieraj", "Собирать", "Збирати", "Topla", "集める", "收集", "收集", "모으기", "جمعها", "इकट्ठा करें"),
    "cw_do_tell": (
        "Only tell me", "Nur Bescheid sagen", "Seulement me prévenir", "Solo avisarme", "Avvisarmi soltanto", "Só me avisar", "Alleen melden", "Tylko powiadom", "Только сообщать", "Лише повідомляти", "Yalnızca haber ver", "知らせるだけ", "仅通知我", "僅通知我", "알려 주기만", "إخباري فقط", "सिर्फ़ बताएँ"),
    "cw_which": (
        "Which cards count", "Welche Karten zählen", "Quelles cartes comptent", "Qué cromos cuentan", "Quali carte contano", "Quais cartas contam", "Welke kaarten tellen", "Które karty się liczą", "Какие карточки учитывать", "Які картки враховувати",
        "Hangi kartlar sayılır", "対象のカード", "计入哪些卡牌", "計入哪些卡片", "어떤 카드를 셀지", "أي البطاقات تُحتسب", "कौन से कार्ड गिनें"),
    "cw_which_all": (
        "All open cards", "Alle offenen Karten", "Toutes les cartes restantes", "Todos los cromos pendientes", "Tutte le carte rimaste", "Todas as cartas pendentes", "Alle openstaande kaarten", "Wszystkie pozostałe karty", "Все оставшиеся", "Усі, що лишилися", "Kalan tüm kartlar", "残りすべて", "所有剩余卡牌", "所有剩餘卡片", "남은 카드 전부", "كل البطاقات المتبقية", "सभी बचे कार्ड"),
    "cw_which_new": (
        "Only cards added since the last look", "Nur seit dem letzten Blick dazugekommene", "Seulement celles ajoutées depuis la dernière vérification", "Solo los añadidos desde la última consulta", "Solo quelle aggiunte dall'ultimo controllo", "Só as que surgiram desde a última verificação",
        "Alleen wat er sinds de vorige keer bij kwam", "Tylko te, które doszły od ostatniego sprawdzenia", "Только новые с прошлой проверки", "Лише нові від попередньої перевірки", "Yalnızca son bakıştan beri eklenenler", "前回の確認以降に増えたものだけ", "仅上次查看后新增的", "僅上次查看後新增的", "지난 확인 이후 늘어난 카드만", "ما أُضيف منذ آخر بحث فقط", "सिर्फ़ पिछली बार के बाद जुड़े कार्ड"),
    "cw_only": (
        "Collect only from the games with new cards", "Nur die Spiele mit neuen Karten abarbeiten", "Ne parcourir que les jeux avec de nouvelles cartes", "Recorrer solo los juegos con cromos nuevos", "Solo i giochi con carte nuove", "Só os jogos com cartas novas", "Alleen de games met nieuwe kaarten doen",
        "Tylko gry z nowymi kartami", "Только игры с новыми карточками", "Лише ігри з новими картками", "Yalnızca yeni kartı olan oyunlar", "新しいカードがあるゲームだけ集める", "只收集有新卡牌的游戏", "只收集有新卡片的遊戲", "새 카드가 있는 게임만 진행", "الألعاب ذات البطاقات الجديدة فقط", "सिर्फ़ नए कार्ड वाले गेम"),
    "cw_min": (
        "Start only from this many open cards", "Erst ab so vielen offenen Karten starten", "Ne démarrer qu'à partir de ce nombre de cartes", "Empezar solo a partir de tantos cromos", "Avviare solo da questo numero di carte", "Começar só a partir de tantas cartas", "Pas starten vanaf zoveel kaarten",
        "Zaczynaj dopiero od tylu kart", "Начинать, когда карточек не меньше", "Починати, коли карток не менше", "Ancak bu kadar kart olunca başla", "この枚数から開始する", "达到这么多张卡牌才开始", "達到這麼多張卡片才開始", "카드가 이만큼 모이면 시작", "البدء فقط من هذا العدد من البطاقات", "इतने कार्ड होने पर ही शुरू करें"),
    "cw_busy": (
        "If playtime or achievements are running", "Wenn gerade Spielzeit oder Achievements laufen", "Si temps de jeu ou succès sont en cours", "Si hay tiempo de juego o logros en marcha", "Se tempo di gioco o obiettivi sono in corso", "Se tempo de jogo ou conquistas estiverem rodando", "Als speeltijd of achievements lopen",
        "Gdy działa czas gry lub osiągnięcia", "Если идёт набор часов или достижений", "Якщо йде набір годин чи досягнень", "Oyun süresi veya başarımlar çalışıyorsa", "プレイ時間や実績の実行中は", "正在挂时长或成就时", "正在掛時數或成就時", "플레이 시간이나 도전 과제가 실행 중이면", "إذا كان وقت اللعب أو الإنجازات قيد التشغيل", "प्लेटाइम या उपलब्धियाँ चल रही हों तो"),
    "cw_busy_now": (
        "Start the cards anyway", "Karten trotzdem starten", "Démarrer quand même les cartes", "Empezar los cromos igualmente", "Avviare comunque le carte", "Começar as cartas mesmo assim", "Kaarten toch starten", "Mimo to zacznij karty", "Всё равно начать", "Усе одно почати", "Kartları yine de başlat", "それでもカードを始める", "仍然开始收集卡牌", "仍然開始收集卡片", "그래도 카드 시작", "بدء البطاقات على أي حال", "फिर भी कार्ड शुरू करें"),
    "cw_busy_wait": (
        "Wait until they have finished", "Warten, bis sie fertig sind", "Attendre qu'ils soient terminés", "Esperar a que terminen", "Attendere che finiscano", "Esperar terminarem", "Wachten tot ze klaar zijn", "Poczekaj, aż się skończą", "Ждать, пока закончится", "Чекати, доки закінчиться", "Bitmelerini bekle", "終わるまで待つ", "等它们结束", "等它們結束", "끝날 때까지 기다리기", "الانتظار حتى ينتهيا", "उनके खत्म होने तक रुकें"),
    "cw_refund": (
        "Leave games alone that can still be refunded", "Spiele in Ruhe lassen, die man noch zurückgeben kann", "Ne pas toucher aux jeux encore remboursables", "No tocar los juegos que aún se pueden devolver", "Non toccare i giochi ancora rimborsabili", "Não mexer em jogos que ainda podem ser reembolsados",
        "Games met rust laten die nog terug kunnen", "Nie ruszaj gier, które można jeszcze zwrócić", "Не трогать игры, которые ещё можно вернуть", "Не чіпати ігри, які ще можна повернути", "Hâlâ iade edilebilen oyunlara dokunma", "まだ返金できるゲームには触れない", "不动仍可退款的游戏", "不動仍可退款的遊戲", "아직 환불할 수 있는 게임은 건드리지 않기", "ترك الألعاب التي ما زال يمكن استرداد ثمنها", "जो गेम अभी लौटाए जा सकते हैं उन्हें छोड़ दें"),
    "cw_refund_hint": (
        "Cards need more than two hours of playtime, and that ends the right to a refund. With the refund protection on, the watch waits; starting by hand always takes every game.",
        "Karten brauchen oft mehr als zwei Stunden Spielzeit, und damit ist die Rückgabe weg. Ist der Refund-Schutz an, wartet der Wächter so lange. Ein Start von Hand nimmt immer alle Spiele.",
        "Les cartes demandent souvent plus de deux heures de jeu, ce qui met fin au droit au remboursement. Si la protection est active, la veille attend ; un démarrage à la main prend toujours tous les jeux.",
        "Los cromos suelen necesitar más de dos horas de juego, y con eso se pierde la devolución. Con la protección de reembolso activa, la vigilancia espera; al empezar a mano entran siempre todos los juegos.",
        "Le carte richiedono spesso più di due ore di gioco, e con ciò il rimborso è perso. Con la protezione rimborsi attiva il controllo aspetta; l'avvio a mano prende sempre tutti i giochi.",
        "As cartas costumam exigir mais de duas horas de jogo, e com isso o reembolso se perde. Com a proteção de reembolso ligada, o vigia espera; ao iniciar manualmente entram sempre todos os jogos.",
        "Kaarten hebben vaak meer dan twee uur speeltijd nodig, en dan kan de game niet meer terug. Staat de terugbetaalbescherming aan, dan wacht de kaartenwacht; met de hand starten neemt altijd alle games.",
        "Karty często wymagają ponad dwóch godzin gry, a to kończy prawo do zwrotu. Przy włączonej ochronie zwrotów strażnik czeka; ręczny start zawsze bierze wszystkie gry.",
        "Карточкам часто нужно больше двух часов игры, а после этого вернуть игру нельзя. При включённой защите возврата программа ждёт; ручной запуск всегда берёт все игры.",
        "Карткам часто потрібно понад дві години гри, а після цього повернути гру не можна. З увімкненим захистом повернення програма чекає; ручний запуск завжди бере всі ігри.",
        "Kartlar çoğu zaman iki saatten fazla oyun süresi ister ve bu iade hakkını bitirir. İade koruması açıkken nöbetçi bekler; elle başlatma her zaman tüm oyunları alır.",
        "カードには 2 時間を超えるプレイが必要なことが多く、そうなると返金できなくなります。返金保護がオンなら見張りは待ちます。手動の開始では常に全ゲームが対象です。",
        "卡牌往往需要两小时以上的游戏时间，这样就不能退款了。开启退款保护时，看守会等待；手动开始则始终包含所有游戏。",
        "卡片往往需要兩小時以上的遊戲時間，這樣就不能退款了。開啟退款保護時，看守會等待；手動開始則一律包含所有遊戲。",
        "카드는 두 시간이 넘는 플레이가 필요한 경우가 많고, 그러면 환불할 수 없게 됩니다. 환불 보호가 켜져 있으면 지킴이가 기다립니다. 직접 시작하면 항상 모든 게임이 포함됩니다.",
        "تحتاج البطاقات غالبًا إلى أكثر من ساعتين من اللعب، وبذلك يضيع حق الاسترداد. عند تشغيل حماية الاسترداد ينتظر المراقب، أما البدء اليدوي فيشمل كل الألعاب دائمًا.",
        "कार्ड के लिए अक्सर दो घंटे से ज़्यादा खेलना पड़ता है, और उससे रिफ़ंड का हक चला जाता है। रिफ़ंड सुरक्षा चालू हो तो पहरेदार रुकता है; हाथ से शुरू करने पर हमेशा सभी गेम लिए जाते हैं।"),
    "cw_next": (
        "Next look: {date}", "Nächster Blick: {date}", "Prochaine vérification : {date}", "Próxima consulta: {date}", "Prossimo controllo: {date}", "Próxima verificação: {date}", "Volgende keer: {date}", "Następne sprawdzenie: {date}", "Следующая проверка: {date}", "Наступна перевірка: {date}",
        "Sonraki bakış: {date}", "次の確認: {date}", "下次查看：{date}", "下次查看：{date}", "다음 확인: {date}", "البحث التالي: {date}", "अगली बार: {date}"),
    "cw_soon": (
        "The first look comes in a few minutes.", "Der erste Blick kommt in ein paar Minuten.", "La première vérification arrive dans quelques minutes.", "La primera consulta llega en unos minutos.", "Il primo controllo arriva tra qualche minuto.", "A primeira verificação vem em alguns minutos.", "De eerste keer komt over een paar minuten.",
        "Pierwsze sprawdzenie za kilka minut.", "Первая проверка через несколько минут.", "Перша перевірка за кілька хвилин.", "İlk bakış birkaç dakika içinde.", "最初の確認は数分後です。", "几分钟后进行第一次查看。", "幾分鐘後進行第一次查看。", "첫 확인은 몇 분 뒤에 합니다.", "أول بحث بعد بضع دقائق.", "पहली बार कुछ मिनटों में देखेगा।"),
    "cw_none_new": (
        "No new trading cards since the last look.", "Seit dem letzten Blick keine neuen Sammelkarten.", "Aucune nouvelle carte depuis la dernière vérification.", "No hay cromos nuevos desde la última consulta.", "Nessuna carta nuova dall'ultimo controllo.", "Nenhuma carta nova desde a última verificação.", "Geen nieuwe ruilkaarten sinds de vorige keer.",
        "Brak nowych kart od ostatniego sprawdzenia.", "С прошлой проверки новых карточек нет.", "Від попередньої перевірки нових карток немає.", "Son bakıştan beri yeni kart yok.", "前回の確認以降、新しいカードはありません。", "上次查看后没有新卡牌。", "上次查看後沒有新卡片。", "지난 확인 이후 새 카드가 없습니다.", "لا بطاقات جديدة منذ آخر بحث.", "पिछली बार के बाद कोई नया कार्ड नहीं।"),
    "cw_why_play": (
        "Starts as soon as playtime and achievements have finished.", "Startet, sobald Spielzeit und Achievements fertig sind.", "Démarre dès que temps de jeu et succès sont terminés.", "Empieza cuando terminen el tiempo de juego y los logros.", "Parte appena finiscono tempo di gioco e obiettivi.", "Começa assim que tempo de jogo e conquistas terminarem.", "Start zodra speeltijd en achievements klaar zijn.",
        "Ruszy, gdy skończą się czas gry i osiągnięcia.", "Начнётся, когда закончатся часы и достижения.", "Почнеться, коли закінчаться години й досягнення.", "Oyun süresi ve başarımlar bitince başlar.", "プレイ時間と実績が終わり次第始まります。", "时长和成就结束后开始。", "時數和成就結束後開始。", "플레이 시간과 도전 과제가 끝나면 시작합니다.", "يبدأ فور انتهاء وقت اللعب والإنجازات.", "प्लेटाइम और उपलब्धियाँ खत्म होते ही शुरू होगा।"),
    "cw_why_schedule": (
        "Waits for the schedule.", "Wartet auf den Zeitplan.", "Attend le planning.", "Espera al horario.", "Aspetta la pianificazione.", "Aguarda a agenda.", "Wacht op het schema.", "Czeka na harmonogram.", "Ждёт расписания.", "Чекає на розклад.", "Zaman planını bekliyor.", "スケジュールを待っています。", "等待时间表。", "等待時間表。", "일정을 기다리는 중입니다.", "ينتظر الجدول الزمني.", "समय-सारणी का इंतज़ार है।"),
    "cw_why_refund": (
        "Waits: these games can still be refunded.", "Wartet: Diese Spiele kann man noch zurückgeben.", "Attend : ces jeux sont encore remboursables.", "Espera: estos juegos aún se pueden devolver.", "Aspetta: questi giochi sono ancora rimborsabili.", "Aguarda: esses jogos ainda podem ser reembolsados.", "Wacht: deze games kunnen nog terug.",
        "Czeka: te gry można jeszcze zwrócić.", "Ждёт: эти игры ещё можно вернуть.", "Чекає: ці ігри ще можна повернути.", "Bekliyor: bu oyunlar hâlâ iade edilebilir.", "待機中：これらのゲームはまだ返金できます。", "等待中：这些游戏仍可退款。", "等待中：這些遊戲仍可退款。", "기다리는 중: 아직 환불할 수 있는 게임입니다.", "ينتظر: ما زال يمكن استرداد ثمن هذه الألعاب.", "रुका है: ये गेम अभी लौटाए जा सकते हैं।"),
    "cw_why_few": (
        "Waits until {n} cards are open.", "Wartet, bis {n} Karten offen sind.", "Attend qu'il y ait {n} cartes.", "Espera hasta que haya {n} cromos.", "Aspetta che ci siano {n} carte.", "Aguarda até haver {n} cartas.", "Wacht tot er {n} kaarten openstaan.", "Czeka, aż będzie {n} kart.", "Ждёт, пока наберётся карточек: {n}.", "Чекає, доки набереться карток: {n}.",
        "{n} kart olmasını bekliyor.", "{n} 枚になるまで待っています。", "等到有 {n} 张卡牌。", "等到有 {n} 張卡片。", "카드가 {n}장이 될 때까지 기다립니다.", "ينتظر حتى يصل عدد البطاقات إلى {n}.", "{n} कार्ड होने तक रुका है।"),
    "cw_why_stopped": (
        "Stopped by hand: these games rest until more cards come or you start them yourself.", "Von Hand gestoppt: Diese Spiele ruhen, bis neue Karten dazukommen oder du selbst startest.", "Arrêté à la main : ces jeux se reposent jusqu'à l'arrivée d'autres cartes ou votre propre démarrage.", "Detenido a mano: estos juegos descansan hasta que haya más cromos o los inicies tú.",
        "Fermato a mano: questi giochi riposano finché arrivano altre carte o li avvii tu.", "Parado manualmente: esses jogos descansam até surgirem mais cartas ou você iniciar.", "Met de hand gestopt: deze games rusten tot er meer kaarten komen of je zelf start.", "Zatrzymano ręcznie: te gry odpoczywają, aż przybędzie kart lub sam(a) je uruchomisz.",
        "Остановлено вручную: эти игры отдыхают, пока не появятся новые карточки или вы не запустите сами.", "Зупинено вручну: ці ігри відпочивають, доки не з'являться нові картки або ви не запустите самі.", "Elle durduruldu: yeni kart gelene ya da siz başlatana kadar bu oyunlar dinleniyor.", "手動で停止しました。カードが増えるか自分で開始するまで、これらのゲームは休みます。",
        "已手动停止：在出现新卡牌或你自己开始之前，这些游戏休息。", "已手動停止：在出現新卡片或你自己開始之前，這些遊戲休息。", "직접 멈춤: 카드가 더 생기거나 직접 시작할 때까지 이 게임들은 쉽니다.", "أُوقف يدويًا: تستريح هذه الألعاب حتى تأتي بطاقات جديدة أو تبدأ بنفسك.", "हाथ से रोका गया: जब तक और कार्ड न आएँ या आप खुद शुरू न करें, ये गेम आराम करेंगे।"),
    "ph_cw_off": (
        "Off. You can switch it on in the settings of the PC, under trading cards.",
        "Aus. Einschalten kannst du ihn in den Einstellungen des PCs, unter Sammelkarten.",
        "Désactivée. Vous pouvez l'activer dans les réglages du PC, sous Cartes à échanger.",
        "Desactivada. Puedes activarla en los ajustes del PC, en Cromos.",
        "Disattivato. Puoi attivarlo nelle impostazioni del PC, alla voce Carte.",
        "Desligado. Você pode ligá-lo nas configurações do PC, em Cartas.",
        "Uit. Je zet hem aan in de instellingen van de pc, bij Ruilkaarten.",
        "Wyłączony. Włączysz go w ustawieniach komputera, w części o kartach.",
        "Выключено. Включить можно в настройках ПК, в разделе карточек.",
        "Вимкнено. Увімкнути можна в налаштуваннях ПК, у розділі карток.",
        "Kapalı. Bilgisayarın ayarlarında, koleksiyon kartları bölümünde açabilirsiniz.",
        "オフです。PC の設定のトレーディングカードでオンにできます。",
        "已关闭。可在电脑设置的集换式卡牌中开启。",
        "已關閉。可在電腦設定的集換式卡片中開啟。",
        "꺼져 있습니다. PC 설정의 트레이딩 카드에서 켤 수 있습니다.",
        "متوقف. يمكنك تشغيله في إعدادات الكمبيوتر ضمن بطاقات التداول.",
        "बंद है। इसे PC की सेटिंग्स में ट्रेडिंग कार्ड के नीचे चालू कर सकते हैं।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
