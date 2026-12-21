"""Texts of the "Shared places" settings (v4.0.9) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. ``flutter_preview/lib/core/slot_share_texts.dart``
and the l10n tables of the Flutter app use the same wording (German text = key).
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "share_title": (
        "Shared places (playtime + achievements)", "Geteilte Plätze (Spielzeit + Achievements)", "Places partagées (temps de jeu + succès)",
        "Plazas compartidas (tiempo de juego + logros)", "Posti condivisi (tempo di gioco + achievement)", "Vagas compartilhadas (tempo de jogo + conquistas)",
        "Gedeelde plekken (speeltijd + achievements)", "Wspólne miejsca (czas gry + osiągnięcia)", "Общие места (время игры + достижения)",
        "Спільні місця (час гри + досягнення)", "Ortak yerler (oyun süresi + başarımlar)", "共有枠（プレイ時間＋実績）",
        "共享位置（游戏时间 + 成就）", "共用位置（遊戲時間 + 成就）", "공유 자리 (플레이 시간 + 도전 과제)", "أماكن مشتركة (وقت اللعب + الإنجازات)", "साझा जगहें (खेल का समय + उपलब्धियाँ)"),
    "share_on": (
        "Use free achievement places for playtime", "Freie Achievement-Plätze für Spielzeit nutzen", "Utiliser les places de succès libres pour le temps de jeu",
        "Usar las plazas de logros libres para tiempo de juego", "Usa i posti achievement liberi per il tempo di gioco", "Usar vagas de conquistas livres para tempo de jogo",
        "Vrije achievement-plekken voor speeltijd gebruiken", "Wykorzystuj wolne miejsca osiągnięć na czas gry", "Использовать свободные места достижений для времени игры",
        "Використовувати вільні місця досягнень для часу гри", "Boş başarım yerlerini oyun süresi için kullan", "空いている実績枠をプレイ時間に使う",
        "将空闲的成就位置用于游戏时间", "將空閒的成就位置用於遊戲時間", "비어 있는 도전 과제 자리를 플레이 시간에 사용", "استخدام أماكن الإنجازات الفارغة لوقت اللعب", "खाली उपलब्धि जगहों का उपयोग खेल के समय के लिए करें"),
    "share_on_hint": (
        "Playtime fills every place. When games with new achievements are waiting, as many playtime games as needed pause, the achievements are unlocked, and the place goes back. Both modes have to be running.",
        "Spielzeit belegt alle Plätze. Warten Spiele mit neuen Achievements, pausieren so viele Spielzeit-Spiele wie nötig, die Achievements werden freigeschaltet und der Platz geht zurück. Dafür müssen beide Modi laufen.",
        "Le temps de jeu occupe toutes les places. Quand des jeux avec de nouveaux succès attendent, autant de jeux que nécessaire se mettent en pause, les succès sont débloqués, puis la place est rendue. Les deux modes doivent être en marche.",
        "El tiempo de juego ocupa todas las plazas. Si esperan juegos con logros nuevos, se pausan los juegos necesarios, se desbloquean los logros y la plaza se devuelve. Ambos modos deben estar en marcha.",
        "Il tempo di gioco occupa tutti i posti. Se ci sono giochi con nuovi achievement in attesa, si mettono in pausa i giochi necessari, gli achievement vengono sbloccati e il posto torna libero. Entrambe le modalità devono essere attive.",
        "O tempo de jogo ocupa todas as vagas. Quando há jogos com novas conquistas esperando, os jogos necessários são pausados, as conquistas são desbloqueadas e a vaga é devolvida. Os dois modos precisam estar em execução.",
        "Speeltijd vult alle plekken. Wachten er spellen met nieuwe achievements, dan pauzeren er zoveel speeltijdspellen als nodig, worden de achievements ontgrendeld en gaat de plek terug. Beide modi moeten actief zijn.",
        "Czas gry zajmuje wszystkie miejsca. Gdy czekają gry z nowymi osiągnięciami, wstrzymywanych jest tyle gier, ile trzeba, osiągnięcia są odblokowywane, a miejsce wraca. Oba tryby muszą działać.",
        "Время игры занимает все места. Когда ждут игры с новыми достижениями, нужное число игр приостанавливается, достижения открываются, и место возвращается. Должны работать оба режима.",
        "Час гри займає всі місця. Коли чекають ігри з новими досягненнями, потрібна кількість ігор призупиняється, досягнення відкриваються, і місце повертається. Мають працювати обидва режими.",
        "Oyun süresi tüm yerleri doldurur. Yeni başarımlı oyunlar beklediğinde gereken sayıda oyun duraklatılır, başarımlar açılır ve yer geri verilir. Her iki mod da çalışıyor olmalıdır.",
        "プレイ時間がすべての枠を使います。新しい実績のあるゲームが待っていると、必要な数のゲームを一時停止して実績を解除し、枠を返します。両方のモードが動作中である必要があります。",
        "游戏时间会占满所有位置。有新成就的游戏在等待时，会暂停所需数量的挂机游戏，解锁成就后再归还位置。两种模式都必须在运行。",
        "遊戲時間會占滿所有位置。有新成就的遊戲在等待時，會暫停所需數量的掛機遊戲，解鎖成就後再歸還位置。兩種模式都必須在執行。",
        "플레이 시간이 모든 자리를 채웁니다. 새 도전 과제가 있는 게임이 기다리면 필요한 수만큼 게임을 일시 정지하고, 도전 과제를 해제한 뒤 자리를 돌려줍니다. 두 모드가 모두 실행 중이어야 합니다.",
        "يشغل وقت اللعب كل الأماكن. وعندما تنتظر ألعاب بها إنجازات جديدة، يتوقف مؤقتًا العدد اللازم من الألعاب وتُفتح الإنجازات ثم يعود المكان. يجب أن يكون الوضعان قيد التشغيل.",
        "खेल का समय सभी जगहें भर देता है। जब नई उपलब्धियों वाले गेम इंतज़ार करते हैं, तो ज़रूरत भर के गेम रुकते हैं, उपलब्धियाँ अनलॉक होती हैं और जगह लौट जाती है। दोनों मोड चालू होने चाहिए।"),
    "share_total": (
        "Places for both modes together (1–32)", "Plätze für beide Modi zusammen (1–32)", "Places pour les deux modes réunis (1–32)", "Plazas para ambos modos juntos (1–32)",
        "Posti per entrambe le modalità insieme (1–32)", "Vagas para os dois modos juntos (1–32)", "Plekken voor beide modi samen (1–32)", "Miejsca dla obu trybów razem (1–32)",
        "Места для обоих режимов вместе (1–32)", "Місця для обох режимів разом (1–32)", "İki mod için toplam yer (1–32)", "両モード合計の枠数（1〜32）",
        "两种模式合计的位置数（1–32）", "兩種模式合計的位置數（1–32）", "두 모드를 합친 자리 수 (1–32)", "الأماكن للوضعين معًا (1–32)", "दोनों मोड के लिए कुल जगहें (1–32)"),
    "share_pick": (
        "Which game makes room", "Welches Spiel Platz macht", "Quel jeu laisse sa place", "Qué juego deja sitio", "Quale gioco fa posto", "Qual jogo cede a vaga",
        "Welk spel plaatsmaakt", "Która gra zwalnia miejsce", "Какая игра уступает место", "Яка гра поступається місцем", "Hangi oyun yer açar", "枠を譲るゲーム",
        "由哪个游戏让出位置", "由哪個遊戲讓出位置", "자리를 내주는 게임", "أي لعبة تفسح المكان", "कौन सा गेम जगह देता है"),
    "share_pick_most_left": (
        "Furthest from its target", "Am weitesten vom Ziel entfernt", "Le plus loin de son objectif", "El más alejado de su objetivo", "Il più lontano dall'obiettivo", "O mais distante da meta",
        "Het verst van zijn doel", "Najdalej od celu", "Дальше всех от цели", "Найдалі від цілі", "Hedefine en uzak olan", "目標から最も遠いもの", "离目标最远的", "離目標最遠的", "목표에서 가장 먼 게임", "الأبعد عن هدفها", "लक्ष्य से सबसे दूर"),
    "share_pick_least_left": (
        "Closest to its target", "Am nächsten am Ziel", "Le plus proche de son objectif", "El más cercano a su objetivo", "Il più vicino all'obiettivo", "O mais próximo da meta",
        "Het dichtst bij zijn doel", "Najbliżej celu", "Ближе всех к цели", "Найближче до цілі", "Hedefine en yakın olan", "目標に最も近いもの", "离目标最近的", "離目標最近的", "목표에 가장 가까운 게임", "الأقرب إلى هدفها", "लक्ष्य के सबसे पास"),
    "share_pick_newest": (
        "Started last", "Zuletzt gestartet", "Démarré en dernier", "El último iniciado", "Avviato per ultimo", "Iniciado por último",
        "Laatst gestart", "Uruchomiona ostatnio", "Запущена последней", "Запущена останньою", "En son başlatılan", "最後に起動したもの", "最后启动的", "最後啟動的", "가장 나중에 시작한 게임", "آخر لعبة بدأت", "सबसे बाद में शुरू हुआ"),
    "share_pick_longest_run": (
        "Running the longest", "Läuft am längsten", "En marche depuis le plus longtemps", "El que lleva más tiempo en marcha", "In esecuzione da più tempo", "Em execução há mais tempo",
        "Draait het langst", "Działa najdłużej", "Работает дольше всех", "Працює найдовше", "En uzun süredir çalışan", "最も長く動作しているもの", "运行时间最长的", "執行時間最長的", "가장 오래 실행 중인 게임", "الأطول تشغيلًا", "सबसे लंबे समय से चल रहा"),
    "share_same_game": (
        "If the waiting game is idling itself, it uses its own place", "Läuft das wartende Spiel selbst gerade, nutzt es seinen eigenen Platz", "Si le jeu en attente tourne déjà, il utilise sa propre place",
        "Si el juego en espera ya está en marcha, usa su propia plaza", "Se il gioco in attesa è già in esecuzione, usa il proprio posto", "Se o jogo em espera já está em execução, ele usa a própria vaga",
        "Draait het wachtende spel zelf al, dan gebruikt het zijn eigen plek", "Jeśli czekająca gra sama właśnie działa, używa własnego miejsca", "Если ожидающая игра сама сейчас запущена, она использует своё место",
        "Якщо гра, що чекає, сама зараз запущена, вона використовує своє місце", "Bekleyen oyun zaten çalışıyorsa kendi yerini kullanır", "待っているゲーム自体が動作中なら、自分の枠を使う",
        "如果等待的游戏本身正在挂机，则使用它自己的位置", "如果等待的遊戲本身正在掛機，則使用它自己的位置", "기다리는 게임이 이미 실행 중이면 자기 자리를 사용", "إذا كانت اللعبة المنتظرة قيد التشغيل فإنها تستخدم مكانها", "अगर इंतज़ार वाला गेम खुद चल रहा है, तो वह अपनी ही जगह लेता है"),
    "share_resume": (
        "Paused games continue", "Pausierte Spiele laufen weiter", "Reprise des jeux en pause", "Los juegos en pausa continúan", "I giochi in pausa riprendono", "Jogos pausados continuam",
        "Gepauzeerde spellen gaan verder", "Wstrzymane gry są wznawiane", "Приостановленные игры продолжаются", "Призупинені ігри продовжуються", "Duraklatılan oyunların devamı", "一時停止したゲームの再開",
        "暂停的游戏如何继续", "暫停的遊戲如何繼續", "일시 정지된 게임 재개", "متابعة الألعاب المتوقفة", "रुके हुए गेम आगे चलते हैं"),
    "share_resume_first": (
        "first, before all others", "als Erstes, vor allen anderen", "en premier, avant tous les autres", "primero, antes que los demás", "per primi, prima di tutti gli altri", "primeiro, antes de todos os outros",
        "als eerste, vóór alle andere", "jako pierwsze, przed wszystkimi innymi", "первыми, раньше всех остальных", "першими, раніше за всі інші", "önce, diğerlerinden önce", "最初に（ほかのゲームより先）",
        "最先，优先于其他游戏", "最先，優先於其他遊戲", "가장 먼저, 다른 게임보다 앞서", "أولًا قبل كل الألعاب الأخرى", "सबसे पहले, बाकी सब से पहले"),
    "share_resume_queue": (
        "in the normal order", "in der normalen Reihenfolge", "dans l'ordre normal", "en el orden normal", "nell'ordine normale", "na ordem normal", "in de normale volgorde", "w zwykłej kolejności",
        "в обычном порядке", "у звичайному порядку", "normal sırayla", "通常の順番で", "按正常顺序", "依正常順序", "일반 순서대로", "بالترتيب العادي", "सामान्य क्रम में"),
    "share_batch": (
        "Make room once this many games wait", "Platz machen, sobald so viele Spiele warten", "Laisser la place dès que ce nombre de jeux attend", "Dejar sitio cuando esperen tantos juegos",
        "Fai posto quando attendono tanti giochi", "Ceder a vaga quando este número de jogos esperar", "Plaatsmaken zodra zoveel spellen wachten", "Zwolnij miejsce, gdy czeka tyle gier",
        "Уступать место, когда ждёт столько игр", "Поступатися місцем, коли чекає стільки ігор", "Bu kadar oyun beklediğinde yer aç", "この数のゲームが待ったら枠を空ける",
        "等待的游戏达到此数量时让出位置", "等待的遊戲達到此數量時讓出位置", "이 수만큼 게임이 기다리면 자리 내주기", "إفساح المكان عند انتظار هذا العدد من الألعاب", "इतने गेम इंतज़ार करें तब जगह दें"),
    "share_wait": (
        "… or after this many minutes of waiting (0 = never)", "… oder nach so vielen Minuten Wartezeit (0 = nie)", "… ou après ce nombre de minutes d'attente (0 = jamais)", "… o tras tantos minutos de espera (0 = nunca)",
        "… o dopo tanti minuti di attesa (0 = mai)", "… ou após tantos minutos de espera (0 = nunca)", "… of na zoveel minuten wachten (0 = nooit)", "… lub po tylu minutach czekania (0 = nigdy)",
        "… или после стольких минут ожидания (0 = никогда)", "… або після стількох хвилин очікування (0 = ніколи)", "… veya bu kadar dakika bekledikten sonra (0 = asla)", "…またはこの分数だけ待った後（0＝なし）",
        "……或等待这么多分钟后（0 = 从不）", "……或等待這麼多分鐘後（0 = 從不）", "… 또는 이만큼 기다린 뒤(분, 0 = 안 함)", "… أو بعد هذا العدد من دقائق الانتظار (0 = أبدًا)", "… या इतने मिनट इंतज़ार के बाद (0 = कभी नहीं)"),
    "share_keep": (
        "Do not pause games that finish within (minutes)", "Spiele nicht pausieren, die fertig sind in (Minuten)", "Ne pas interrompre les jeux terminés d'ici (minutes)", "No pausar juegos que terminan en (minutos)",
        "Non mettere in pausa i giochi che finiscono entro (minuti)", "Não pausar jogos que terminam em (minutos)", "Spellen niet pauzeren die klaar zijn binnen (minuten)", "Nie wstrzymuj gier, które skończą się w ciągu (minut)",
        "Не приостанавливать игры, которые закончатся через (минут)", "Не призупиняти ігри, що закінчаться за (хвилин)", "Şu sürede bitecek oyunları duraklatma (dakika)", "この時間以内に終わるゲームは停止しない（分）",
        "不暂停将在此时间内完成的游戏（分钟）", "不暫停將在此時間內完成的遊戲（分鐘）", "이 시간 안에 끝나는 게임은 정지하지 않음(분)", "عدم إيقاف الألعاب التي تنتهي خلال (دقائق)", "इतने समय में पूरे होने वाले गेम न रोकें (मिनट)"),
    "share_min_run": (
        "Let every game run at least (minutes)", "Jedes Spiel mindestens laufen lassen (Minuten)", "Laisser tourner chaque jeu au moins (minutes)", "Dejar cada juego en marcha al menos (minutos)",
        "Lascia in esecuzione ogni gioco almeno (minuti)", "Deixar cada jogo rodar pelo menos (minutos)", "Elk spel minstens laten draaien (minuten)", "Każda gra działa co najmniej (minut)",
        "Каждая игра работает не менее (минут)", "Кожна гра працює щонайменше (хвилин)", "Her oyun en az şu kadar çalışsın (dakika)", "各ゲームを最低これだけ動かす（分）",
        "每个游戏至少运行（分钟）", "每個遊戲至少執行（分鐘）", "각 게임을 최소 이만큼 실행(분)", "تشغيل كل لعبة على الأقل (دقائق)", "हर गेम कम से कम इतना चले (मिनट)"),
    "share_return": (
        "Give the place back after (seconds)", "Platz zurückgeben nach (Sekunden)", "Rendre la place après (secondes)", "Devolver la plaza tras (segundos)", "Restituisci il posto dopo (secondi)", "Devolver a vaga após (segundos)",
        "Plek teruggeven na (seconden)", "Oddaj miejsce po (sekundach)", "Вернуть место через (секунд)", "Повернути місце через (секунд)", "Yeri şu süre sonra geri ver (saniye)", "枠を返すまでの時間（秒）",
        "多久后归还位置（秒）", "多久後歸還位置（秒）", "자리를 돌려주기까지(초)", "إعادة المكان بعد (ثوانٍ)", "जगह इतने समय बाद लौटाएँ (सेकंड)"),
    "share_slow_minutes": (
        "Unlocking counts as slow from (minutes per game)", "Freischalten gilt als langsam ab (Minuten pro Spiel)", "Le déblocage est dit lent à partir de (minutes par jeu)", "El desbloqueo cuenta como lento desde (minutos por juego)",
        "Lo sblocco è considerato lento da (minuti per gioco)", "O desbloqueio conta como lento a partir de (minutos por jogo)", "Ontgrendelen geldt als traag vanaf (minuten per spel)", "Odblokowywanie uznaje się za wolne od (minut na grę)",
        "Открытие считается медленным от (минут на игру)", "Відкриття вважається повільним від (хвилин на гру)", "Açma şu süreden itibaren yavaş sayılır (oyun başına dakika)", "解除を「遅い」とみなす長さ（1ゲームあたりの分）",
        "解锁达到此时长即视为缓慢（每个游戏的分钟数）", "解鎖達到此時長即視為緩慢（每個遊戲的分鐘數）", "느린 해제로 보는 기준(게임당 분)", "يُعد الفتح بطيئًا بدءًا من (دقائق لكل لعبة)", "अनलॉक इतने से धीमा माना जाए (प्रति गेम मिनट)"),
    "share_slow_max": (
        "Slow unlocks at the same time (0 = no extra limit)", "Langsame Freischaltungen gleichzeitig (0 = keine eigene Grenze)", "Déblocages lents simultanés (0 = pas de limite propre)", "Desbloqueos lentos a la vez (0 = sin límite propio)",
        "Sblocchi lenti contemporanei (0 = nessun limite proprio)", "Desbloqueios lentos ao mesmo tempo (0 = sem limite próprio)", "Trage ontgrendelingen tegelijk (0 = geen eigen limiet)", "Wolne odblokowania naraz (0 = bez osobnego limitu)",
        "Медленных открытий одновременно (0 = без отдельного предела)", "Повільних відкриттів одночасно (0 = без окремої межі)", "Aynı anda yavaş açma (0 = ek sınır yok)", "同時に行う遅い解除の数（0＝追加の制限なし）",
        "同时进行的缓慢解锁数（0 = 无单独限制）", "同時進行的緩慢解鎖數（0 = 無單獨限制）", "동시에 진행할 느린 해제 수 (0 = 별도 제한 없음)", "عمليات الفتح البطيئة معًا (0 = بلا حد خاص)", "एक साथ धीमे अनलॉक (0 = अलग सीमा नहीं)"),
    "share_note": (
        "Up to {total} games idle. When achievements are waiting, up to {ach} of them make room.", "Bis zu {total} Spiele laufen für Spielzeit. Warten Achievements, machen bis zu {ach} davon Platz.",
        "Jusqu'à {total} jeux tournent. Quand des succès attendent, jusqu'à {ach} d'entre eux laissent leur place.", "Hasta {total} juegos en marcha. Si hay logros en espera, hasta {ach} de ellos dejan sitio.",
        "Fino a {total} giochi in esecuzione. Se ci sono achievement in attesa, fino a {ach} fanno posto.", "Até {total} jogos em execução. Quando há conquistas esperando, até {ach} deles cedem a vaga.",
        "Tot {total} spellen draaien. Wachten er achievements, dan maken er tot {ach} plaats.", "Działa do {total} gier. Gdy czekają osiągnięcia, do {ach} z nich zwalnia miejsce.",
        "Работает до {total} игр. Когда ждут достижения, до {ach} из них уступают место.", "Працює до {total} ігор. Коли чекають досягнення, до {ach} з них поступаються місцем.",
        "En fazla {total} oyun çalışır. Başarımlar beklediğinde bunların en fazla {ach} tanesi yer açar.", "最大{total}本のゲームが動作します。実績が待っているときは、そのうち最大{ach}本が枠を空けます。",
        "最多 {total} 个游戏挂机。有成就等待时，其中最多 {ach} 个让出位置。", "最多 {total} 個遊戲掛機。有成就等待時，其中最多 {ach} 個讓出位置。",
        "최대 {total}개 게임이 실행됩니다. 도전 과제가 기다리면 그중 최대 {ach}개가 자리를 내줍니다.", "تعمل حتى {total} لعبة. وعند انتظار إنجازات تفسح حتى {ach} منها المكان.", "अधिकतम {total} गेम चलते हैं। उपलब्धियाँ इंतज़ार करें तो उनमें से अधिकतम {ach} जगह देते हैं।"),
    "share_note_full": (
        "All 32 places are taken: a game you start yourself records no playtime. Lower the number or switch on the pause while you play.",
        "Alle 32 Plätze sind belegt: Ein Spiel, das du selbst startest, zählt dann keine Spielzeit. Zahl senken oder die Pause beim Selberspielen einschalten.",
        "Les 32 places sont prises : un jeu que tu lances toi-même ne compte pas de temps. Baisse le nombre ou active la pause quand tu joues.",
        "Las 32 plazas están ocupadas: un juego que inicies tú no contará tiempo. Baja el número o activa la pausa mientras juegas.",
        "Tutti i 32 posti sono occupati: un gioco avviato da te non conta tempo. Abbassa il numero o attiva la pausa mentre giochi.",
        "Todas as 32 vagas estão ocupadas: um jogo que você iniciar não contará tempo. Diminua o número ou ative a pausa enquanto você joga.",
        "Alle 32 plekken zijn bezet: een spel dat je zelf start, telt geen speeltijd. Verlaag het aantal of zet de pauze tijdens het spelen aan.",
        "Wszystkie 32 miejsca są zajęte: gra, którą uruchomisz samodzielnie, nie naliczy czasu. Zmniejsz liczbę lub włącz wstrzymanie podczas własnej gry.",
        "Все 32 места заняты: игра, которую вы запустите сами, не засчитает время. Уменьшите число или включите паузу, когда вы играете.",
        "Усі 32 місця зайняті: гра, яку ви запустите самі, не зарахує час. Зменште число або ввімкніть паузу, коли ви граєте.",
        "32 yerin tamamı dolu: kendi başlattığın oyun süre kaydetmez. Sayıyı düşür ya da sen oynarken duraklatmayı aç.",
        "32枠すべてが使用中です。自分で起動したゲームのプレイ時間は記録されません。数を減らすか、プレイ中の一時停止をオンにしてください。",
        "32 个位置全部占用：你自己启动的游戏不会记录游戏时间。请减小数量，或开启自己玩时暂停。",
        "32 個位置全部占用：你自己啟動的遊戲不會記錄遊戲時間。請減小數量，或開啟自己玩時暫停。",
        "32자리가 모두 사용 중입니다. 직접 시작한 게임은 플레이 시간이 기록되지 않습니다. 수를 줄이거나 직접 플레이할 때 일시 정지를 켜세요.",
        "كل الأماكن الـ32 مشغولة: اللعبة التي تشغلها بنفسك لن تسجل وقتًا. قلّل العدد أو فعّل الإيقاف المؤقت أثناء لعبك.",
        "सभी 32 जगहें भरी हैं: आपके खुद शुरू किए गेम का समय नहीं गिना जाएगा। संख्या घटाएँ या खुद खेलते समय रुकने का विकल्प चालू करें।"),
    "share_note_slow": (
        "Your unlock pace is slow: a borrowed place stays taken for about {time} per game (example: 40 achievements).",
        "Dein Freischalt-Tempo ist langsam: Ein geliehener Platz bleibt pro Spiel etwa {time} belegt (Beispiel: 40 Achievements).",
        "Ton rythme de déblocage est lent : une place prêtée reste prise environ {time} par jeu (exemple : 40 succès).",
        "Tu ritmo de desbloqueo es lento: una plaza prestada queda ocupada unos {time} por juego (ejemplo: 40 logros).",
        "Il tuo ritmo di sblocco è lento: un posto prestato resta occupato circa {time} per gioco (esempio: 40 achievement).",
        "Seu ritmo de desbloqueio é lento: uma vaga emprestada fica ocupada cerca de {time} por jogo (exemplo: 40 conquistas).",
        "Je ontgrendeltempo is traag: een geleende plek blijft per spel ongeveer {time} bezet (voorbeeld: 40 achievements).",
        "Twoje tempo odblokowywania jest wolne: pożyczone miejsce pozostaje zajęte około {time} na grę (przykład: 40 osiągnięć).",
        "Темп открытия медленный: одолженное место занято примерно {time} на игру (пример: 40 достижений).",
        "Темп відкриття повільний: позичене місце зайняте приблизно {time} на гру (приклад: 40 досягнень).",
        "Açma temposu yavaş: ödünç verilen yer oyun başına yaklaşık {time} dolu kalır (örnek: 40 başarım).",
        "解除ペースが遅いため、貸した枠は1ゲームあたり約{time}使われます（例：実績40個）。",
        "你的解锁节奏较慢：借出的位置每个游戏会占用约 {time}（示例：40 个成就）。",
        "你的解鎖節奏較慢：借出的位置每個遊戲會占用約 {time}（範例：40 個成就）。",
        "해제 속도가 느립니다. 빌려준 자리는 게임당 약 {time} 동안 사용됩니다(예: 도전 과제 40개).",
        "وتيرة الفتح بطيئة: يبقى المكان المُعار مشغولًا نحو {time} لكل لعبة (مثال: 40 إنجازًا).",
        "आपकी अनलॉक गति धीमी है: दी गई जगह हर गेम में लगभग {time} भरी रहती है (उदाहरण: 40 उपलब्धियाँ)।"),
    "share_log_paused": (
        "⇄ {name} pauses to make room for achievements and continues afterwards.", "⇄ {name} pausiert, macht Platz für Achievements und läuft danach weiter.",
        "⇄ {name} se met en pause pour laisser la place aux succès et reprendra ensuite.", "⇄ {name} se pausa para dejar sitio a los logros y continuará después.",
        "⇄ {name} va in pausa per fare posto agli achievement e riprenderà dopo.", "⇄ {name} pausa para dar vaga às conquistas e continua depois.",
        "⇄ {name} pauzeert om plaats te maken voor achievements en gaat daarna verder.", "⇄ {name} zostaje wstrzymana, by zwolnić miejsce na osiągnięcia, i potem ruszy dalej.",
        "⇄ {name} приостановлена, чтобы уступить место достижениям, и продолжит потом.", "⇄ {name} призупинено, щоб звільнити місце для досягнень, далі продовжиться.",
        "⇄ {name} başarımlara yer açmak için duraklatıldı, sonra devam edecek.", "⇄ {name} は実績に枠を譲るため一時停止し、その後再開します。",
        "⇄ {name} 暂停，为成就让出位置，之后继续。", "⇄ {name} 暫停，為成就讓出位置，之後繼續。",
        "⇄ {name}: 도전 과제에 자리를 내주려고 일시 정지했으며 이후 계속됩니다.", "⇄ {name} تتوقف مؤقتًا لإفساح المكان للإنجازات ثم تتابع بعدها.", "⇄ {name} उपलब्धियों को जगह देने के लिए रुका है और बाद में आगे चलेगा।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
