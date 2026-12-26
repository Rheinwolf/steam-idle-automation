"""Texts of the dice "What do I play today?" (v5.1.8) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "dice_title": (
        "What do I play today?", "Was spiele ich heute?", "À quoi je joue aujourd'hui ?", "¿A qué juego hoy?", "A cosa gioco oggi?", "O que eu jogo hoje?",
        "Wat speel ik vandaag?", "W co dziś zagram?", "Во что сегодня поиграть?", "У що сьогодні пограти?", "Bugün ne oynasam?", "今日は何を遊ぶ？",
        "今天玩什么？", "今天玩什麼？", "오늘 뭐 하지?", "ماذا ألعب اليوم؟", "आज क्या खेलूँ?"),
    "dice_hint": (
        "The die picks something from your own library, so that you can play for once instead of only idling. You decide what may come up.",
        "Der Würfel sucht etwas aus deiner eigenen Bibliothek aus, damit du auch mal spielst statt nur zu idlen. Was fallen darf, bestimmst du.",
        "Le dé choisit un jeu dans votre bibliothèque, pour jouer enfin au lieu de seulement laisser tourner. Vous décidez de ce qui peut sortir.",
        "El dado elige algo de tu propia biblioteca, para que por una vez juegues en lugar de solo acumular horas. Tú decides qué puede salir.",
        "Il dado sceglie qualcosa dalla tua libreria, così per una volta giochi invece di accumulare solo ore. Decidi tu cosa può uscire.",
        "O dado escolhe algo da sua própria biblioteca, para você jogar de vez em quando em vez de só acumular horas. Você decide o que pode sair.",
        "De dobbelsteen kiest iets uit je eigen bibliotheek, zodat je ook eens speelt in plaats van alleen te idlen. Jij bepaalt wat er mag vallen.",
        "Kostka wybiera coś z twojej biblioteki, żebyś dla odmiany zagrał, zamiast tylko nabijać godziny. Ty decydujesz, co może wypaść.",
        "Кубик выбирает что-нибудь из вашей библиотеки, чтобы вы хоть раз поиграли, а не только накручивали часы. Что может выпасть, решаете вы.",
        "Кубик обирає щось із вашої бібліотеки, щоб ви хоч раз пограли, а не лише накручували години. Що може випасти, вирішуєте ви.",
        "Zar kendi kütüphanenizden bir oyun seçer; böylece yalnızca saat biriktirmek yerine bir kez de oynarsınız. Neyin çıkabileceğine siz karar verirsiniz.",
        "サイコロがあなたのライブラリから1本選びます。放置ばかりでなく、たまには遊びましょう。何が出てよいかは自分で決められます。",
        "骰子会从您自己的游戏库里挑一款，让您偶尔真正玩一玩，而不只是挂时长。可以出现哪些游戏由您决定。",
        "骰子會從您自己的遊戲庫裡挑一款，讓您偶爾真正玩一玩，而不只是掛時數。可以出現哪些遊戲由您決定。",
        "주사위가 내 라이브러리에서 게임을 골라 줍니다. 시간만 쌓지 말고 가끔은 직접 플레이하세요. 무엇이 나올 수 있는지는 직접 정합니다.",
        "يختار النرد لعبة من مكتبتك، لتلعب ولو مرة بدلًا من جمع الساعات فقط. أنت تقرر ما يمكن أن يظهر.",
        "पासा आपकी अपनी लाइब्रेरी से कुछ चुनता है, ताकि आप सिर्फ़ घंटे जमा करने के बजाय कभी खेलें भी। क्या निकल सकता है, यह आप तय करते हैं।"),
    "dice_roll": (
        "Roll the die", "Würfeln", "Lancer le dé", "Tirar el dado", "Lancia il dado", "Rolar o dado", "Dobbelen", "Rzuć kostką", "Бросить кубик", "Кинути кубик", "Zarı at", "サイコロを振る",
        "掷骰子", "擲骰子", "주사위 굴리기", "ارمِ النرد", "पासा फेंकें"),
    "dice_state": (
        "Which games", "Welche Spiele", "Quels jeux", "Qué juegos", "Quali giochi", "Quais jogos", "Welke games", "Które gry", "Какие игры", "Які ігри", "Hangi oyunlar", "対象のゲーム",
        "哪些游戏", "哪些遊戲", "어떤 게임", "أي الألعاب", "कौन से गेम"),
    "dice_state_any": (
        "all", "alle", "tous", "todos", "tutti", "todos", "alle", "wszystkie", "все", "усі", "hepsi", "すべて", "全部", "全部", "모두", "الكل", "सभी"),
    "dice_state_new": (
        "never really played", "nie richtig gespielt", "jamais vraiment joués", "nunca jugados de verdad", "mai giocati davvero", "nunca jogados de verdade", "nooit echt gespeeld", "nigdy naprawdę niegrane",
        "толком не игранные", "толком не грані", "hiç doğru dürüst oynanmamış", "まともに遊んでいない", "从未真正玩过", "從未真正玩過", "제대로 안 해 본 게임", "لم تُلعب فعليًا قط", "कभी ठीक से नहीं खेले"),
    "dice_state_started": (
        "started", "angefangen", "commencés", "empezados", "iniziati", "começados", "begonnen", "zaczęte", "начатые", "розпочаті", "başlanmış", "遊び始めたもの", "已开始玩", "已開始玩", "시작한 게임", "بدأتُها", "शुरू किए हुए"),
    "dice_state_forgotten": (
        "forgotten", "vergessen", "oubliés", "olvidados", "dimenticati", "esquecidos", "vergeten", "zapomniane", "забытые", "забуті", "unutulmuş", "忘れていたもの", "被遗忘的", "被遺忘的", "잊힌 게임", "منسية", "भूले हुए"),
    "dice_players": (
        "Who plays", "Wer spielt", "Qui joue", "Quién juega", "Chi gioca", "Quem joga", "Wie speelt", "Kto gra", "Кто играет", "Хто грає", "Kim oynuyor", "誰と遊ぶ", "谁来玩", "誰來玩", "누가 플레이하나", "من يلعب", "कौन खेलेगा"),
    "dice_players_solo": (
        "alone", "allein", "en solo", "en solitario", "da solo", "sozinho", "alleen", "samemu", "в одиночку", "наодинці", "tek başına", "一人で", "单人", "單人", "혼자", "بمفردي", "अकेले"),
    "dice_players_coop": (
        "together (co-op)", "zusammen (Koop)", "ensemble (coop)", "juntos (cooperativo)", "insieme (co-op)", "juntos (co-op)", "samen (co-op)", "razem (kooperacja)", "вместе (кооператив)", "разом (кооператив)",
        "birlikte (eşli)", "協力プレイ", "合作", "合作", "함께 (협동)", "معًا (تعاوني)", "साथ में (को-ऑप)"),
    "dice_players_couch": (
        "on one couch", "auf einem Sofa", "sur le même canapé", "en el mismo sofá", "sullo stesso divano", "no mesmo sofá", "op één bank", "na jednej kanapie", "на одном диване", "на одному дивані",
        "aynı koltukta", "同じ画面で", "同屏一起", "同螢幕一起", "한 화면에서", "على أريكة واحدة", "एक ही सोफ़े पर"),
    "dice_players_multi": (
        "multiplayer", "Mehrspieler", "multijoueur", "multijugador", "multigiocatore", "multijogador", "multiplayer", "wieloosobowe", "сетевая игра", "мережева гра", "çok oyunculu", "マルチプレイ",
        "多人", "多人", "멀티플레이", "جماعي", "मल्टीप्लेयर"),
    "dice_time": (
        "Finished in at most … hours", "Durchgespielt in höchstens … Stunden", "Terminé en … heures au plus", "Terminado en … horas como máximo", "Finito in massimo … ore", "Concluído em no máximo … horas",
        "Uitgespeeld in hoogstens … uur", "Ukończenie w najwyżej … godzin", "Прохождение не дольше … часов", "Проходження не довше … годин", "En fazla … saatte biter", "クリアまで最長 … 時間",
        "最多 … 小时通关", "最多 … 小時通關", "최대 … 시간 안에 완료", "تنتهي في … ساعة على الأكثر", "ज़्यादा से ज़्यादा … घंटे में पूरा"),
    "dice_time_from": (
        "Finished in at least … hours", "Durchgespielt in mindestens … Stunden", "Terminé en … heures au moins", "Terminado en … horas como mínimo", "Finito in almeno … ore", "Concluído em no mínimo … horas",
        "Uitgespeeld in minstens … uur", "Ukończenie w co najmniej … godzin", "Прохождение не короче … часов", "Проходження не коротше … годин", "En az … saatte biter", "クリアまで最短 … 時間",
        "至少 … 小时通关", "至少 … 小時通關", "완료까지 최소 … 시간", "تنتهي في … ساعة على الأقل", "कम से कम … घंटे में पूरा"),
    "dice_reviews": (
        "At least … % positive reviews", "Mindestens … % positive Bewertungen", "Au moins … % d'avis positifs", "Al menos … % de reseñas positivas", "Almeno … % di recensioni positive", "Pelo menos … % de análises positivas",
        "Minstens … % positieve recensies", "Co najmniej … % pozytywnych recenzji", "Не меньше … % положительных обзоров", "Не менше … % позитивних рецензій", "En az % … olumlu inceleme", "好評率 … % 以上",
        "好评率至少 … %", "好評率至少 … %", "긍정적 평가 최소 … %", "… % مراجعات إيجابية على الأقل", "कम से कम … % सकारात्मक समीक्षाएँ"),
    "dice_count": (
        "Games per throw", "Spiele pro Wurf", "Jeux par lancer", "Juegos por tirada", "Giochi per lancio", "Jogos por lançamento", "Games per worp", "Gry na rzut", "Игр за бросок", "Ігор за кидок",
        "Atış başına oyun", "1回に出る本数", "每次掷出的游戏数", "每次擲出的遊戲數", "한 번에 나오는 게임 수", "ألعاب في كل رمية", "हर बार कितने गेम"),
    "dice_weight": (
        "Comes up more often", "Fällt öfter", "Sort plus souvent", "Sale más a menudo", "Esce più spesso", "Sai com mais frequência", "Valt vaker", "Wypada częściej", "Выпадает чаще", "Випадає частіше",
        "Daha sık çıkar", "出やすくするもの", "更常出现", "更常出現", "더 자주 나오는 게임", "يظهر أكثر", "ज़्यादा बार निकले"),
    "dice_weight_equal": (
        "all alike", "alle gleich", "tous à égalité", "todos por igual", "tutti uguali", "todos por igual", "alles gelijk", "wszystkie równo", "все одинаково", "усі однаково", "hepsi eşit", "すべて同じ",
        "一视同仁", "一視同仁", "모두 똑같이", "الكل بالتساوي", "सभी बराबर"),
    "dice_weight_new": (
        "hardly played", "wenig gespielt", "peu joués", "poco jugados", "poco giocati", "pouco jogados", "weinig gespeeld", "mało grane", "мало игранные", "мало грані", "az oynanmış", "あまり遊んでいないもの",
        "玩得少的", "玩得少的", "적게 플레이한 게임", "قليلة اللعب", "कम खेले हुए"),
    "dice_weight_reviews": (
        "well reviewed", "gut bewertet", "bien notés", "bien valorados", "ben recensiti", "bem avaliados", "goed beoordeeld", "dobrze oceniane", "с хорошими отзывами", "з добрими відгуками", "iyi puanlı", "評価の高いもの",
        "评价好的", "評價好的", "평가가 좋은 게임", "جيدة التقييم", "अच्छी रेटिंग वाले"),
    "dice_weight_short": (
        "quickly finished", "schnell durch", "vite terminés", "rápidos de terminar", "veloci da finire", "rápidos de concluir", "snel uit", "szybkie do ukończenia", "короткие", "короткі", "çabuk biten", "すぐ終わるもの",
        "很快通关的", "很快通關的", "금방 끝나는 게임", "قصيرة", "जल्दी पूरे होने वाले"),
    "dice_weight_forgotten": (
        "long untouched", "lange nicht gespielt", "délaissés depuis longtemps", "abandonados hace tiempo", "fermi da tempo", "parados há muito tempo", "lang niet gespeeld", "dawno niegrane", "давно не игранные", "давно не грані",
        "uzun süredir oynanmamış", "長く遊んでいないもの", "很久没玩的", "很久沒玩的", "오래 안 한 게임", "لم تُلعب منذ مدة", "लंबे समय से नहीं खेले"),
    "dice_new_hours": (
        "“Never really played” up to … hours", "„Nie richtig gespielt“ bis … Stunden", "« Jamais vraiment joué » jusqu'à … heures", "«Nunca jugado de verdad» hasta … horas", "“Mai giocato davvero” fino a … ore",
        "“Nunca jogado de verdade” até … horas", "“Nooit echt gespeeld” tot … uur", "„Nigdy naprawdę niegrane” do … godzin", "«Толком не игранные»: до … часов", "«Толком не грані»: до … годин",
        "“Hiç oynanmamış” sınırı: … saat", "「まともに遊んでいない」は … 時間まで", "“从未真正玩过”：不超过 … 小时", "「從未真正玩過」：不超過 … 小時", "‘제대로 안 해 본 게임’ 기준: … 시간까지",
        "«لم تُلعب فعليًا»: حتى … ساعة", "“कभी ठीक से नहीं खेले”: … घंटे तक"),
    "dice_rest_days": (
        "“Forgotten” after … days without playing", "„Vergessen“ nach … Tagen ohne Spielen", "« Oublié » après … jours sans jouer", "«Olvidado» tras … días sin jugar", "“Dimenticato” dopo … giorni senza giocare",
        "“Esquecido” após … dias sem jogar", "“Vergeten” na … dagen niet spelen", "„Zapomniane” po … dniach bez grania", "«Забытые»: … дней без игры", "«Забуті»: … днів без гри",
        "“Unutulmuş”: … gün oynanmayınca", "「忘れていたもの」は … 日遊ばなかったら", "“被遗忘”：… 天没玩", "「被遺忘」：… 天沒玩", "‘잊힌 게임’ 기준: … 일 동안 안 함",
        "«منسية» بعد … يوم دون لعب", "“भूले हुए”: … दिन न खेलने पर"),
    "dice_repeat": (
        "Do not repeat the last … suggestions", "Die letzten … Vorschläge nicht wiederholen", "Ne pas répéter les … dernières propositions", "No repetir las últimas … sugerencias", "Non ripetere le ultime … proposte",
        "Não repetir as últimas … sugestões", "De laatste … voorstellen niet herhalen", "Nie powtarzaj ostatnich … propozycji", "Не повторять последние … предложений", "Не повторювати останні … пропозицій",
        "Son … öneriyi tekrarlama", "直近 … 件は繰り返さない", "不重复最近 … 个建议", "不重複最近 … 個建議", "최근 제안 … 개는 반복하지 않기", "عدم تكرار آخر … اقتراحات", "पिछले … सुझाव न दोहराएँ"),
    "dice_real": (
        "Only count real playing: take off the time this app idled", "Nur echtes Spielen zählen: die Idle-Zeit dieser App abziehen", "Ne compter que le vrai jeu : retirer le temps généré par cette application",
        "Contar solo el juego real: restar el tiempo acumulado por esta app", "Contare solo il gioco vero: togliere il tempo accumulato da questa app", "Contar só o jogo de verdade: descontar o tempo acumulado por este app",
        "Alleen echt spelen tellen: de idle-tijd van deze app aftrekken", "Licz tylko prawdziwe granie: odejmij czas nabity przez tę aplikację", "Считать только настоящую игру: вычесть время, накрученное этим приложением",
        "Рахувати лише справжню гру: відняти час, накручений цим застосунком", "Yalnızca gerçek oynamayı say: bu uygulamanın biriktirdiği süreyi düş", "本当に遊んだ分だけ数える（このアプリの放置時間を差し引く）",
        "只算真正玩过的时间：扣除本应用挂机的时长", "只算真正玩過的時間：扣除本程式掛機的時數", "실제 플레이만 계산: 이 앱이 쌓은 시간 빼기", "احتساب اللعب الحقيقي فقط: طرح الوقت الذي جمعه هذا التطبيق",
        "सिर्फ़ असली खेल गिनें: इस ऐप का जमा किया समय घटाएँ"),
    "dice_free": (
        "Free games too", "Auch kostenlose Spiele", "Aussi les jeux gratuits", "También juegos gratuitos", "Anche giochi gratuiti", "Também jogos gratuitos", "Ook gratis games", "Także darmowe gry", "И бесплатные игры",
        "Також безкоштовні ігри", "Ücretsiz oyunlar da", "無料ゲームも含める", "包括免费游戏", "包括免費遊戲", "무료 게임도 포함", "الألعاب المجانية أيضًا", "मुफ़्त गेम भी"),
    "dice_family": (
        "Games of the Steam family too", "Auch Spiele der Steam-Familie", "Aussi les jeux de la famille Steam", "También juegos de la familia de Steam", "Anche giochi della famiglia di Steam", "Também jogos da família Steam",
        "Ook games van de Steam-familie", "Także gry z rodziny Steam", "И игры семьи Steam", "Також ігри родини Steam", "Steam ailesindeki oyunlar da", "Steamファミリーのゲームも含める", "包括 Steam 家庭的游戏",
        "包括 Steam 家庭的遊戲", "Steam 가족의 게임도 포함", "ألعاب عائلة Steam أيضًا", "Steam परिवार के गेम भी"),
    "dice_other": (
        "Demos, tools and soundtracks too", "Auch Demos, Werkzeuge und Soundtracks", "Aussi les démos, outils et bandes-son", "También demos, herramientas y bandas sonoras", "Anche demo, strumenti e colonne sonore",
        "Também demos, ferramentas e trilhas sonoras", "Ook demo's, tools en soundtracks", "Także dema, narzędzia i ścieżki dźwiękowe", "И демо, инструменты, саундтреки", "Також демо, інструменти, саундтреки",
        "Demolar, araçlar ve müzikler de", "体験版・ツール・サントラも含める", "包括试玩版、工具和原声音轨", "包括試玩版、工具和原聲帶", "데모, 도구, 사운드트랙도 포함", "العروض والأدوات والموسيقى أيضًا", "डेमो, टूल और साउंडट्रैक भी"),
    "dice_unknown": (
        "Also games whose details are missing", "Auch Spiele, zu denen Angaben fehlen", "Aussi les jeux dont les données manquent", "También juegos sin datos", "Anche giochi di cui mancano i dati",
        "Também jogos sem dados", "Ook games waarvan gegevens ontbreken", "Także gry bez pełnych danych", "И игры, о которых нет данных", "Також ігри, про які бракує даних", "Bilgisi eksik oyunlar da",
        "情報が足りないゲームも含める", "包括资料不全的游戏", "包括資料不全的遊戲", "정보가 없는 게임도 포함", "الألعاب ناقصة البيانات أيضًا", "जिनकी जानकारी अधूरी है वे गेम भी"),
    "dice_animate": (
        "Let the die tumble", "Würfel rollen lassen", "Faire rouler le dé", "Hacer rodar el dado", "Far rotolare il dado", "Fazer o dado girar", "Dobbelsteen laten rollen", "Animuj toczenie kostki", "Анимация броска",
        "Анімація кидка", "Zarı yuvarla", "サイコロを転がす演出", "显示骰子滚动动画", "顯示骰子滾動動畫", "주사위 굴러가는 효과", "تحريك النرد", "पासे को लुढ़कता दिखाएँ"),
    "dice_own": (
        "Own conditions", "Eigene Bedingungen", "Conditions personnelles", "Condiciones propias", "Condizioni personali", "Condições próprias", "Eigen voorwaarden", "Własne warunki", "Свои условия", "Власні умови",
        "Kendi koşullarım", "自分の条件", "自定义条件", "自訂條件", "직접 정한 조건", "شروط خاصة", "अपनी शर्तें"),
    "dice_never_list": (
        "Never suggested", "Nie vorschlagen", "Jamais proposés", "Nunca sugeridos", "Mai proposti", "Nunca sugeridos", "Nooit voorstellen", "Nigdy nie proponuj", "Никогда не предлагать", "Ніколи не пропонувати",
        "Asla önerilmeyenler", "提案しないゲーム", "永不建议", "永不建議", "제안하지 않을 게임", "لا تُقترح أبدًا", "कभी न सुझाएँ"),
    "dice_never": (
        "Never again", "Nie wieder", "Plus jamais", "Nunca más", "Mai più", "Nunca mais", "Nooit meer", "Nigdy więcej", "Больше никогда", "Більше ніколи", "Bir daha asla", "二度と出さない", "别再出现", "別再出現", "다시는 안 나오게", "لا تقترحها مجددًا", "फिर कभी नहीं"),
    "dice_forget": (
        "Forget past suggestions", "Bisherige Vorschläge vergessen", "Oublier les propositions passées", "Olvidar sugerencias anteriores", "Dimentica le proposte passate", "Esquecer sugestões anteriores",
        "Eerdere voorstellen vergeten", "Zapomnij dawne propozycje", "Забыть прошлые предложения", "Забути минулі пропозиції", "Önceki önerileri unut", "過去の提案を忘れる", "忘记之前的建议", "忘記之前的建議",
        "지난 제안 잊기", "نسيان الاقتراحات السابقة", "पिछले सुझाव भूल जाएँ"),
    "dice_others": (
        "Also came up", "Auch gefallen", "Également sortis", "También salieron", "Usciti anche", "Também saíram", "Ook gevallen", "Wypadły też", "Ещё выпало", "Ще випало", "Bunlar da çıktı", "ほかに出たもの", "还掷出了", "還擲出了",
        "함께 나온 게임", "ظهرت أيضًا", "ये भी निकले"),
    "dice_play": (
        "Play", "Spielen", "Jouer", "Jugar", "Gioca", "Jogar", "Spelen", "Graj", "Играть", "Грати", "Oyna", "プレイ", "开始游戏", "開始遊戲", "플레이", "العب", "खेलें"),
    "dice_install": (
        "Install", "Installieren", "Installer", "Instalar", "Installa", "Instalar", "Installeren", "Zainstaluj", "Установить", "Встановити", "Yükle", "インストール", "安装", "安裝", "설치", "تثبيت", "इंस्टॉल करें"),
    "dice_played": (
        "Played for {h} h", "{h} h gespielt", "Joué {h} h", "{h} h jugadas", "Giocato per {h} h", "{h} h jogadas", "{h} u gespeeld", "Zagrane: {h} godz.", "Сыграно: {h} ч", "Зіграно: {h} год", "{h} sa oynandı", "プレイ時間 {h} 時間",
        "已玩 {h} 小时", "已玩 {h} 小時", "플레이 {h}시간", "لُعبت {h} س", "{h} घंटे खेला"),
    "dice_last_played": (
        "last on {day}", "zuletzt am {day}", "dernière fois le {day}", "última vez el {day}", "ultima volta il {day}", "última vez em {day}", "laatst op {day}", "ostatnio {day}", "последний раз {day}", "востаннє {day}",
        "son: {day}", "最後 {day}", "上次 {day}", "上次 {day}", "마지막 {day}", "آخر مرة {day}", "आख़िरी बार {day}"),
    "dice_beat": (
        "finished in about {h} h", "durchgespielt in etwa {h} h", "terminé en {h} h environ", "se termina en unas {h} h", "si finisce in circa {h} h", "concluído em cerca de {h} h", "uit in ongeveer {h} u",
        "ukończenie w ok. {h} godz.", "прохождение около {h} ч", "проходження близько {h} год", "yaklaşık {h} saatte biter", "クリアまで約 {h} 時間", "约 {h} 小时通关", "約 {h} 小時通關", "완료까지 약 {h}시간",
        "تنتهي في نحو {h} س", "लगभग {h} घंटे में पूरा"),
    "dice_liked": (
        "{p} % positive reviews", "{p} % positive Bewertungen", "{p} % d'avis positifs", "{p} % de reseñas positivas", "{p}% di recensioni positive", "{p}% de análises positivas", "{p}% positieve recensies",
        "{p}% pozytywnych recenzji", "{p} % положительных обзоров", "{p} % позитивних рецензій", "%{p} olumlu inceleme", "好評率 {p}%", "好评率 {p}%", "好評率 {p}%", "긍정적 평가 {p}%", "{p}% مراجعات إيجابية", "{p}% सकारात्मक समीक्षाएँ"),
    "dice_loading": (
        "Looking through your library …", "Durchsuche deine Bibliothek …", "Je parcours votre bibliothèque …", "Revisando tu biblioteca …", "Sfoglio la tua libreria …", "Vasculhando sua biblioteca …", "Je bibliotheek wordt doorzocht …",
        "Przeszukuję twoją bibliotekę …", "Просматриваю вашу библиотеку …", "Переглядаю вашу бібліотеку …", "Kütüphaneniz taranıyor …", "ライブラリを調べています …", "正在翻看您的游戏库 …", "正在翻看您的遊戲庫 …",
        "라이브러리를 살펴보는 중 …", "جارٍ تصفّح مكتبتك …", "आपकी लाइब्रेरी देखी जा रही है …"),
    "dice_fit": (
        "Games that may come up: {n}", "Spiele, die fallen können: {n}", "Jeux pouvant sortir : {n}", "Juegos que pueden salir: {n}", "Giochi che possono uscire: {n}", "Jogos que podem sair: {n}", "Games die kunnen vallen: {n}",
        "Gry, które mogą wypaść: {n}", "Могут выпасть: {n}", "Можуть випасти: {n}", "Çıkabilecek oyunlar: {n}", "出る可能性のあるゲーム: {n}", "可能出现的游戏：{n}", "可能出現的遊戲：{n}", "나올 수 있는 게임: {n}",
        "ألعاب يمكن أن تظهر: {n}", "जो गेम निकल सकते हैं: {n}"),
    "dice_fit_more": (
        "Games that may come up so far: {n}. Missing details are looked up when you roll.", "Spiele, die bisher fallen können: {n}. Fehlende Angaben werden beim Würfeln nachgeschlagen.",
        "Jeux pouvant sortir pour l'instant : {n}. Les données manquantes sont cherchées au lancer.", "Juegos que pueden salir por ahora: {n}. Los datos que faltan se buscan al tirar.",
        "Giochi che possono uscire finora: {n}. I dati mancanti vengono cercati al lancio.", "Jogos que podem sair até agora: {n}. Os dados que faltam são buscados ao rolar.",
        "Games die tot nu toe kunnen vallen: {n}. Ontbrekende gegevens worden bij het dobbelen opgezocht.", "Gry, które na razie mogą wypaść: {n}. Brakujące dane zostaną sprawdzone przy rzucie.",
        "Пока могут выпасть: {n}. Недостающие данные будут найдены при броске.", "Поки можуть випасти: {n}. Відсутні дані буде знайдено під час кидка.",
        "Şimdilik çıkabilecek oyunlar: {n}. Eksik bilgiler zar atılınca aranır.", "今のところ出る可能性のあるゲーム: {n}。足りない情報は振るときに調べます。", "目前可能出现的游戏：{n}。缺少的资料会在掷骰子时查询。",
        "目前可能出現的遊戲：{n}。缺少的資料會在擲骰子時查詢。", "지금까지 나올 수 있는 게임: {n}. 부족한 정보는 굴릴 때 찾아봅니다.", "ألعاب يمكن أن تظهر حتى الآن: {n}. تُجلب البيانات الناقصة عند الرمي.",
        "अभी तक जो गेम निकल सकते हैं: {n}. बाकी जानकारी पासा फेंकने पर खोजी जाएगी।"),
    "dice_none": (
        "No game fits. Loosen one of your choices.", "Kein Spiel passt. Lockere eine deiner Vorgaben.", "Aucun jeu ne convient. Assouplissez un critère.", "Ningún juego encaja. Afloja alguna condición.", "Nessun gioco adatto. Allenta uno dei criteri.",
        "Nenhum jogo serve. Afrouxe um dos critérios.", "Geen game past. Versoepel een van je keuzes.", "Żadna gra nie pasuje. Poluzuj któryś z warunków.", "Ни одна игра не подходит. Смягчите одно из условий.",
        "Жодна гра не підходить. Пом'якшіть одну з умов.", "Uyan oyun yok. Seçimlerinizden birini gevşetin.", "合うゲームがありません。条件をゆるめてください。", "没有符合的游戏。请放宽某个条件。", "沒有符合的遊戲。請放寬某個條件。",
        "맞는 게임이 없습니다. 조건을 하나 완화하세요.", "لا توجد لعبة مناسبة. خفّف أحد الشروط.", "कोई गेम मेल नहीं खाता। कोई शर्त ढीली करें।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
