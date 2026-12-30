"""Texts about how many people are playing the games of the library (v3.5.2), in all 17 languages.

One row per key, in the order of ``LANGS``. What the trophy cabinet and the list of vanished games say the same way is not said twice.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "players_title": (
        "Player numbers", "Spielerzahlen", "Nombre de joueurs", "Número de jugadores", "Numero di giocatori", "Número de jogadores", "Spelersaantallen", "Liczba graczy", "Число игроков", "Кількість гравців", "Oyuncu sayıları", "プレイヤー数",
        "玩家人数", "玩家人數", "플레이어 수", "أعداد اللاعبين", "खिलाड़ियों की संख्या"),
    "players_hint": (
        "How many people all over the world are playing your games at this moment. Steam only ever says the current number. What is usual and the highest number come from this program's own notes, so they get better with every day.",
        "Wie viele Menschen auf der ganzen Welt deine Spiele in diesem Moment spielen. Steam verrät immer nur die aktuelle Zahl. Was üblich ist und der Höchstwert stammen aus den eigenen Notizen dieses Programms und werden deshalb mit jedem Tag besser.",
        "Combien de personnes dans le monde jouent à tes jeux en ce moment. Steam ne donne que le nombre actuel. La valeur habituelle et le maximum viennent des notes de ce programme et s'améliorent donc chaque jour.",
        "Cuántas personas de todo el mundo juegan a tus juegos en este momento. Steam solo dice el número actual. Lo habitual y el máximo salen de las notas de este programa, así que mejoran cada día.",
        "Quante persone in tutto il mondo stanno giocando ai tuoi giochi in questo momento. Steam dice solo il numero attuale. Il valore abituale e il massimo vengono dagli appunti di questo programma e quindi migliorano ogni giorno.",
        "Quantas pessoas no mundo todo estão jogando seus jogos neste momento. A Steam só informa o número atual. O valor habitual e o máximo vêm das anotações deste programa e por isso melhoram a cada dia.",
        "Hoeveel mensen over de hele wereld op dit moment jouw games spelen. Steam noemt alleen het huidige aantal. Wat gebruikelijk is en het hoogste aantal komen uit de eigen notities van dit programma en worden dus elke dag beter.",
        "Ile osób na całym świecie gra w tej chwili w twoje gry. Steam podaje tylko bieżącą liczbę. Zwykła wartość i maksimum pochodzą z notatek tego programu, więc z każdym dniem są lepsze.",
        "Сколько людей во всём мире играет в твои игры прямо сейчас. Steam сообщает только текущее число. Обычное значение и максимум берутся из записей этой программы и поэтому с каждым днём точнее.",
        "Скільки людей у всьому світі грає у твої ігри просто зараз. Steam повідомляє лише поточне число. Звичне значення й максимум беруться із записів цієї програми, тому з кожним днем точніші.",
        "Şu anda dünyada kaç kişinin oyunlarını oynadığı. Steam yalnızca o anki sayıyı söyler. Olağan değer ve en yüksek sayı bu programın kendi notlarından gelir, bu yüzden her gün daha iyi olur.",
        "あなたのゲームを今この瞬間に世界で何人が遊んでいるか。Steam が教えるのは現在の人数だけです。普段の人数と最高値はこのプログラム自身の記録によるもので、日ごとに正確になります。",
        "此刻全世界有多少人在玩你的游戏。Steam 只提供当前人数。平常人数和最高值来自本程序自己的记录，因此会一天比一天准确。",
        "此刻全世界有多少人在玩你的遊戲。Steam 只提供目前人數。平常人數和最高值來自本程式自己的記錄，因此會一天比一天準確。",
        "지금 이 순간 전 세계에서 몇 명이 내 게임을 하고 있는지 보여 줍니다. Steam은 현재 인원만 알려 줍니다. 평소 인원과 최고치는 이 프로그램이 직접 적어 둔 것이라 날이 갈수록 정확해집니다.",
        "كم شخصًا في العالم يلعب ألعابك في هذه اللحظة. لا يذكر Steam إلا العدد الحالي. أما العدد المعتاد وأعلى عدد فمن ملاحظات هذا البرنامج، ولذلك يتحسنان كل يوم.",
        "इस पल दुनिया भर में कितने लोग आपके गेम खेल रहे हैं। Steam केवल मौजूदा संख्या बताता है। सामान्य संख्या और सबसे ऊँची संख्या इस प्रोग्राम के अपने नोट्स से आती हैं, इसलिए वे हर दिन बेहतर होती हैं।"),
    "players_on": (
        "Look by itself", "Von selbst nachsehen", "Regarder automatiquement", "Mirar automáticamente", "Guarda da solo", "Verificar sozinho", "Vanzelf kijken", "Sprawdzaj samodzielnie", "Проверять самостоятельно", "Перевіряти самостійно", "Kendiliğinden bak", "自動で確認する",
        "自动查看", "自動查看", "자동으로 확인", "التحقق تلقائيًا", "अपने आप देखें"),
    "players_on_hint": (
        "Steam answers for one game per question. A big library is therefore asked in handfuls spread over the day, without a key or a login.",
        "Steam antwortet je Anfrage nur für ein Spiel. Eine große Bibliothek wird deshalb in Häppchen über den Tag verteilt abgefragt, ohne Schlüssel und ohne Anmeldung.",
        "Steam répond pour un seul jeu par question. Une grande bibliothèque est donc interrogée par petites portions réparties sur la journée, sans clé ni connexion.",
        "Steam responde sobre un solo juego por pregunta. Por eso una biblioteca grande se consulta en pequeñas tandas a lo largo del día, sin clave ni inicio de sesión.",
        "Steam risponde per un solo gioco a domanda. Una libreria grande viene quindi interrogata a piccole porzioni durante il giorno, senza chiave né accesso.",
        "A Steam responde sobre um jogo por pergunta. Por isso uma biblioteca grande é consultada em pequenas porções ao longo do dia, sem chave nem login.",
        "Steam antwoordt per vraag voor één game. Een grote bibliotheek wordt daarom in kleine porties over de dag verdeeld opgevraagd, zonder sleutel of aanmelding.",
        "Steam odpowiada na jedno pytanie o jedną grę. Duża biblioteka jest więc odpytywana małymi porcjami w ciągu dnia, bez klucza i logowania.",
        "На один запрос Steam отвечает про одну игру. Поэтому большая библиотека опрашивается небольшими порциями в течение дня, без ключа и входа.",
        "На один запит Steam відповідає про одну гру. Тому велика бібліотека опитується невеликими порціями протягом дня, без ключа та входу.",
        "Steam her soruda tek bir oyun için yanıt verir. Bu yüzden büyük bir kütüphane, anahtar veya oturum olmadan güne yayılan küçük parçalar hâlinde sorulur.",
        "Steam は 1 回の問い合わせで 1 本分しか答えません。そのため大きなライブラリは、キーもログインも使わず、1 日の中で少しずつ問い合わせます。",
        "Steam 每次提问只回答一款游戏。因此较大的库会分成小批、分散在一天内查询，无需密钥或登录。",
        "Steam 每次提問只回答一款遊戲。因此較大的收藏庫會分成小批、分散在一天內查詢，無需金鑰或登入。",
        "Steam은 한 번에 게임 하나에 대해서만 답합니다. 그래서 큰 라이브러리는 키나 로그인 없이 하루에 걸쳐 조금씩 나누어 묻습니다.",
        "يجيب Steam عن لعبة واحدة في كل سؤال. لذلك تُسأل المكتبة الكبيرة على دفعات صغيرة موزعة على اليوم، دون مفتاح أو تسجيل دخول.",
        "Steam एक सवाल में एक ही गेम का जवाब देता है। इसलिए बड़ी लाइब्रेरी को बिना कुंजी या लॉगिन के, दिन भर में थोड़ा-थोड़ा करके पूछा जाता है।"),
    "players_tell_wake": (
        "When a game wakes up", "Wenn ein Spiel aufwacht", "Quand un jeu se réveille", "Cuando un juego despierta", "Quando un gioco si risveglia", "Quando um jogo desperta", "Als een game wakker wordt", "Gdy gra się budzi", "Когда игра просыпается", "Коли гра прокидається", "Bir oyun uyandığında", "ゲームが目を覚ましたとき",
        "有游戏苏醒时", "有遊戲甦醒時", "게임이 깨어날 때", "عندما تستيقظ لعبة", "जब कोई गेम जाग उठे"),
    "players_tell_fall": (
        "When a game falls asleep", "Wenn ein Spiel einschläft", "Quand un jeu s'endort", "Cuando un juego se duerme", "Quando un gioco si addormenta", "Quando um jogo adormece", "Als een game in slaap valt", "Gdy gra zasypia", "Когда игра засыпает", "Коли гра засинає", "Bir oyun uykuya daldığında", "ゲームが眠りについたとき",
        "有游戏沉寂时", "有遊戲沉寂時", "게임이 잠들 때", "عندما تغفو لعبة", "जब कोई गेम सो जाए"),
    "players_tell_both": (
        "Both", "Beides", "Les deux", "Ambas cosas", "Entrambi", "Ambos", "Allebei", "Jedno i drugie", "И то и другое", "І те, і те", "İkisi de", "両方", "两者都要", "兩者都要", "둘 다", "كلاهما", "दोनों"),
    "players_order_most": (
        "Most players first", "Meiste Spieler zuerst", "Le plus de joueurs d'abord", "Más jugadores primero", "Prima quelli con più giocatori", "Mais jogadores primeiro", "Meeste spelers eerst", "Najpierw najwięcej graczy", "Сначала с наибольшим числом игроков", "Спершу з найбільшою кількістю гравців", "En çok oyuncu önce", "人数の多い順",
        "人数最多的在前", "人數最多的在前", "플레이어 많은 순", "الأكثر لاعبين أولًا", "सबसे ज़्यादा खिलाड़ी पहले"),
    "players_order_least": (
        "Fewest players first", "Wenigste Spieler zuerst", "Le moins de joueurs d'abord", "Menos jugadores primero", "Prima quelli con meno giocatori", "Menos jogadores primeiro", "Minste spelers eerst", "Najpierw najmniej graczy", "Сначала с наименьшим числом игроков", "Спершу з найменшою кількістю гравців", "En az oyuncu önce", "人数の少ない順",
        "人数最少的在前", "人數最少的在前", "플레이어 적은 순", "الأقل لاعبين أولًا", "सबसे कम खिलाड़ी पहले"),
    "players_order_change": (
        "Biggest difference first", "Größter Unterschied zuerst", "Le plus grand écart d'abord", "Mayor diferencia primero", "Prima la differenza maggiore", "Maior diferença primeiro", "Grootste verschil eerst", "Najpierw największa różnica", "Сначала с наибольшей разницей", "Спершу з найбільшою різницею", "En büyük fark önce", "差の大きい順",
        "差别最大的在前", "差別最大的在前", "차이 큰 순", "الفرق الأكبر أولًا", "सबसे बड़ा अंतर पहले"),
    "players_tiny": (
        "Hardly anybody: fewer than … players", "Kaum jemand: weniger als … Spieler", "Presque personne : moins de … joueurs", "Casi nadie: menos de … jugadores", "Quasi nessuno: meno di … giocatori", "Quase ninguém: menos de … jogadores", "Bijna niemand: minder dan … spelers", "Prawie nikt: mniej niż … graczy", "Почти никого: меньше … игроков", "Майже нікого: менше ніж … гравців",
        "Neredeyse kimse: … oyuncudan az", "ほとんどいない: … 人未満", "寥寥无几：少于 … 人", "寥寥無幾：少於 … 人", "거의 없음: … 명 미만", "لا أحد تقريبًا: أقل من … لاعبين", "मुश्किल से कोई: … से कम खिलाड़ी"),
    "players_big": (
        "Crowded: from … players", "Volles Haus: ab … Spielern", "Foule : à partir de … joueurs", "Lleno: desde … jugadores", "Affollato: da … giocatori", "Lotado: a partir de … jogadores", "Druk: vanaf … spelers", "Tłoczno: od … graczy", "Многолюдно: от … игроков", "Людно: від … гравців",
        "Kalabalık: … oyuncudan itibaren", "大にぎわい: … 人以上", "人山人海：… 人起", "人山人海：… 人起", "북적임: … 명부터", "مزدحمة: من … لاعب", "भीड़: … खिलाड़ियों से"),
    "players_rise": (
        "Wakes up: at least … % more than usual", "Wacht auf: mindestens … % mehr als üblich", "Se réveille : au moins … % de plus que d'habitude", "Despierta: al menos un … % más de lo habitual", "Si risveglia: almeno … % più del solito", "Desperta: pelo menos … % acima do habitual", "Wordt wakker: minstens … % meer dan gebruikelijk", "Budzi się: co najmniej … % więcej niż zwykle", "Просыпается: минимум на … % больше обычного", "Прокидається: щонайменше на … % більше, ніж зазвичай",
        "Uyanıyor: olağandan en az % … fazla", "目を覚ます: 普段より … % 以上多い", "苏醒：比平常至少多 … %", "甦醒：比平常至少多 … %", "깨어남: 평소보다 최소 … % 많음", "تستيقظ: أكثر من المعتاد بنسبة … % على الأقل", "जाग रहा है: सामान्य से कम से कम … % ज़्यादा"),
    "players_fall": (
        "Falls asleep: at least … % fewer than usual", "Schläft ein: mindestens … % weniger als üblich", "S'endort : au moins … % de moins que d'habitude", "Se duerme: al menos un … % menos de lo habitual", "Si addormenta: almeno … % meno del solito", "Adormece: pelo menos … % abaixo do habitual", "Valt in slaap: minstens … % minder dan gebruikelijk", "Zasypia: co najmniej … % mniej niż zwykle", "Засыпает: минимум на … % меньше обычного", "Засинає: щонайменше на … % менше, ніж зазвичай",
        "Uykuya dalıyor: olağandan en az % … az", "眠りにつく: 普段より … % 以上少ない", "沉寂：比平常至少少 … %", "沉寂：比平常至少少 … %", "잠듦: 평소보다 최소 … % 적음", "تغفو: أقل من المعتاد بنسبة … % على الأقل", "सो रहा है: सामान्य से कम से कम … % कम"),
    "players_least": (
        "… and by at least so many players", "… und um mindestens so viele Spieler", "… et d'au moins autant de joueurs", "… y en al menos tantos jugadores", "… e di almeno tanti giocatori", "… e em pelo menos tantos jogadores", "… en met minstens zoveel spelers", "… i o co najmniej tylu graczy", "… и не меньше чем на столько игроков", "… і щонайменше на стільки гравців",
        "… ve en az bu kadar oyuncu", "… さらに最低この人数の差", "… 且至少相差这么多人", "… 且至少相差這麼多人", "… 그리고 최소 이만큼의 인원 차이", "… وبفارق هذا العدد من اللاعبين على الأقل", "… और कम से कम इतने खिलाड़ियों का अंतर"),
    "players_least_hint": (
        "From one player to four would otherwise be a rush of 300 %.",
        "Von einem Spieler auf vier wäre sonst ein Ansturm von 300 %.",
        "Sinon, passer d'un joueur à quatre serait une ruée de 300 %.",
        "Si no, pasar de un jugador a cuatro sería una avalancha del 300 %.",
        "Altrimenti passare da un giocatore a quattro sarebbe un assalto del 300 %.",
        "Senão, passar de um jogador para quatro seria uma invasão de 300 %.",
        "Van één speler naar vier zou anders een stormloop van 300 % zijn.",
        "Inaczej wzrost z jednego gracza do czterech byłby szturmem o 300 %.",
        "Иначе рост с одного игрока до четырёх был бы наплывом в 300 %.",
        "Інакше зростання з одного гравця до чотирьох було б навалою на 300 %.",
        "Yoksa bir oyuncudan dörde çıkmak % 300'lük bir akın sayılırdı.",
        "そうしないと、1 人が 4 人になっただけで 300 % の殺到になってしまいます。",
        "否则从一个人变成四个人就算是 300 % 的热潮了。",
        "否則從一個人變成四個人就算是 300 % 的熱潮了。",
        "그러지 않으면 한 명이 네 명이 되는 것도 300 %의 쇄도가 됩니다.",
        "وإلا لكان الانتقال من لاعب واحد إلى أربعة تدافعًا بنسبة 300 %.",
        "वरना एक खिलाड़ी से चार होना भी 300 % की भीड़ मानी जाएगी।"),
    "players_days": (
        "Usual is the middle of the last … days", "Üblich ist die Mitte der letzten … Tage", "Habituel : la médiane des … derniers jours", "Lo habitual es la mediana de los últimos … días", "Il solito è la mediana degli ultimi … giorni", "Habitual é a mediana dos últimos … dias", "Gebruikelijk is het midden van de laatste … dagen", "Zwykle to mediana z ostatnich … dni", "Обычное — середина за последние … дней", "Звичне — середина за останні … днів",
        "Olağan, son … günün ortancasıdır", "普段の人数 = 直近 … 日の中央値", "平常人数取最近 … 天的中位数", "平常人數取最近 … 天的中位數", "평소 = 최근 …일의 중간값", "المعتاد هو وسيط آخر … يومًا", "सामान्य = पिछले … दिनों का मध्य मान"),
    "players_days_hint": (
        "The program needs three days of its own before it can say what is usual for a game.",
        "Das Programm braucht erst drei eigene Tage, bevor es sagen kann, was für ein Spiel üblich ist.",
        "Le programme a besoin de trois jours de notes avant de pouvoir dire ce qui est habituel pour un jeu.",
        "El programa necesita tres días propios antes de poder decir qué es lo habitual en un juego.",
        "Al programma servono tre giorni di appunti prima di poter dire cosa è normale per un gioco.",
        "O programa precisa de três dias próprios antes de poder dizer o que é habitual em um jogo.",
        "Het programma heeft drie eigen dagen nodig voordat het kan zeggen wat voor een game gebruikelijk is.",
        "Program potrzebuje trzech własnych dni, zanim powie, co jest zwykłe dla gry.",
        "Программе нужны три собственных дня, прежде чем она скажет, что обычно для игры.",
        "Програмі потрібні три власні дні, перш ніж вона скаже, що звично для гри.",
        "Programın bir oyun için neyin olağan olduğunu söyleyebilmesi için kendi kayıtlarından üç gün gerekir.",
        "ゲームの普段の人数を言えるようになるには、自前の記録が 3 日分必要です。",
        "程序需要先积累三天自己的记录，才能说出一款游戏的平常人数。",
        "程式需要先累積三天自己的記錄，才能說出一款遊戲的平常人數。",
        "프로그램이 게임의 평소 인원을 말하려면 먼저 3일 치 기록이 필요합니다.",
        "يحتاج البرنامج إلى ثلاثة أيام من ملاحظاته قبل أن يقول ما هو المعتاد للعبة.",
        "किसी गेम के लिए क्या सामान्य है, यह बताने से पहले प्रोग्राम को अपने तीन दिन चाहिए।"),
    "players_sure": (
        "Counts only when it is still so after … hours", "Erst zählen, wenn es nach … Stunden immer noch so ist", "Ne compte que si c'est toujours le cas après … heures", "Solo cuenta si sigue así tras … horas", "Conta solo se è ancora così dopo … ore", "Só conta se continuar assim após … horas", "Telt pas als het na … uur nog zo is", "Liczy się dopiero, gdy po … godzinach nadal tak jest", "Считается, только если через … часов всё так же", "Рахується, лише якщо через … годин усе так само",
        "Ancak … saat sonra da öyleyse sayılır", "… 時間後も同じなら数える", "… 小时后仍如此才算数", "… 小時後仍如此才算數", "…시간 뒤에도 그대로여야 인정", "لا يُحتسب إلا إذا بقي كذلك بعد … ساعات", "… घंटे बाद भी वैसा ही हो, तभी गिना जाए"),
    "players_sure_hint": (
        "At four in the morning every game is quiet. 0 = the first look counts.",
        "Um vier Uhr morgens ist jedes Spiel still. 0 = schon der erste Blick zählt.",
        "À quatre heures du matin, tous les jeux sont calmes. 0 = le premier regard compte.",
        "A las cuatro de la mañana todos los juegos están tranquilos. 0 = cuenta la primera mirada.",
        "Alle quattro del mattino ogni gioco è tranquillo. 0 = conta il primo sguardo.",
        "Às quatro da manhã todo jogo está calmo. 0 = a primeira olhada já conta.",
        "Om vier uur 's nachts is elke game stil. 0 = de eerste blik telt.",
        "O czwartej nad ranem każda gra jest cicha. 0 = liczy się pierwsze spojrzenie.",
        "В четыре утра в любой игре тихо. 0 = считается уже первая проверка.",
        "О четвертій ранку в кожній грі тихо. 0 = рахується вже перша перевірка.",
        "Sabahın dördünde her oyun sessizdir. 0 = ilk bakış sayılır.",
        "朝の 4 時はどのゲームも静かです。0 = 最初の確認で数えます。",
        "凌晨四点每款游戏都很安静。0 = 第一次查看就算数。",
        "凌晨四點每款遊戲都很安靜。0 = 第一次查看就算數。",
        "새벽 4시에는 모든 게임이 조용합니다. 0 = 첫 확인부터 인정.",
        "في الرابعة فجرًا تكون كل لعبة هادئة. 0 = تُحتسب النظرة الأولى.",
        "सुबह चार बजे हर गेम शांत होता है। 0 = पहली नज़र ही गिनी जाती है।"),
    "players_played": (
        "Only games I have played", "Nur Spiele, die ich schon gespielt habe", "Seulement les jeux auxquels j'ai joué", "Solo juegos a los que he jugado", "Solo i giochi a cui ho giocato", "Só jogos que já joguei", "Alleen games die ik heb gespeeld", "Tylko gry z moimi godzinami", "Только игры, где у меня есть часы", "Лише ігри, де я маю години",
        "Yalnızca oynadığım oyunlar", "遊んだことのあるゲームだけ", "只看我玩过的游戏", "只看我玩過的遊戲", "내가 해 본 게임만", "الألعاب التي لعبتها فقط", "केवल वे गेम जो मैंने खेले हैं"),
    "players_tools": (
        "Demos, test versions and tools, too", "Auch Demos, Testversionen und Werkzeuge", "Aussi les démos, versions de test et outils", "También demos, versiones de prueba y herramientas", "Anche demo, versioni di prova e strumenti", "Também demos, versões de teste e ferramentas", "Ook demo's, testversies en hulpprogramma's", "Także dema, wersje testowe i narzędzia", "Также демо, тестовые версии и инструменты", "Також демо, тестові версії та інструменти",
        "Demolar, test sürümleri ve araçlar da", "体験版・テスト版・ツールも含める", "也包括试玩版、测试版和工具", "也包括試玩版、測試版和工具", "데모, 테스트 버전, 도구도 포함", "العروض التجريبية ونسخ الاختبار والأدوات أيضًا", "डेमो, टेस्ट संस्करण और टूल भी"),
    "players_batch": (
        "Games per look", "Spiele je Durchgang", "Jeux par passage", "Juegos por consulta", "Giochi per controllo", "Jogos por verificação", "Games per ronde", "Gier na jedno sprawdzenie", "Игр за одну проверку", "Ігор за одну перевірку", "Her bakışta oyun sayısı", "1 回に確認する本数",
        "每次查看的游戏数", "每次查看的遊戲數", "한 번에 확인할 게임 수", "ألعاب في كل جولة", "हर बार कितने गेम"),
    "players_batch_hint": (
        "A look by itself asks about so many games, the next ones follow 15 minutes later. The button asks about all of them.",
        "So viele Spiele fragt ein automatischer Durchgang ab, die nächsten folgen 15 Minuten später. Der Knopf fragt alle ab.",
        "Un passage automatique interroge autant de jeux, les suivants viennent 15 minutes plus tard. Le bouton les interroge tous.",
        "Una consulta automática pregunta por esa cantidad de juegos y los siguientes van 15 minutos después. El botón pregunta por todos.",
        "Un controllo automatico chiede di tanti giochi, i successivi seguono 15 minuti dopo. Il pulsante chiede di tutti.",
        "Uma verificação automática pergunta por essa quantidade de jogos, os próximos vêm 15 minutos depois. O botão pergunta por todos.",
        "Een automatische ronde vraagt zoveel games op, de volgende komen 15 minuten later. De knop vraagt ze allemaal op.",
        "Automatyczne sprawdzenie pyta o tyle gier, następne idą 15 minut później. Przycisk pyta o wszystkie.",
        "Автоматическая проверка спрашивает о стольких играх, следующие идут через 15 минут. Кнопка спрашивает обо всех.",
        "Автоматична перевірка запитує про стільки ігор, наступні йдуть за 15 хвилин. Кнопка запитує про всі.",
        "Otomatik bakış bu kadar oyunu sorar, sonrakiler 15 dakika sonra gelir. Düğme hepsini sorar.",
        "自動確認はこの本数だけ問い合わせ、続きは 15 分後です。ボタンを押すとすべて問い合わせます。",
        "自动查看每次询问这么多游戏，其余的 15 分钟后继续。按钮会询问全部游戏。",
        "自動查看每次詢問這麼多遊戲，其餘的 15 分鐘後繼續。按鈕會詢問全部遊戲。",
        "자동 확인은 이만큼의 게임을 묻고, 나머지는 15분 뒤에 이어집니다. 버튼은 모든 게임을 묻습니다.",
        "تسأل الجولة التلقائية عن هذا العدد من الألعاب، وتليها البقية بعد 15 دقيقة. أما الزر فيسأل عنها كلها.",
        "अपने आप होने वाली जाँच इतने गेम पूछती है, अगले 15 मिनट बाद आते हैं। बटन सभी गेम पूछता है।"),
    "players_keep": (
        "Keep the numbers of each day for … days", "Tageszahlen … Tage behalten", "Garder les chiffres de chaque jour pendant … jours", "Guardar las cifras diarias durante … días", "Conserva i numeri giornalieri per … giorni", "Guardar os números diários por … dias", "Dagcijfers … dagen bewaren", "Przechowuj liczby dzienne przez … dni", "Хранить дневные числа … дней", "Зберігати денні числа … днів",
        "Günlük sayıları … gün sakla", "毎日の人数を … 日間保存", "每日人数保留 … 天", "每日人數保留 … 天", "일별 인원을 …일 동안 보관", "الاحتفاظ بالأعداد اليومية … يومًا", "हर दिन की संख्या … दिन रखें"),
    "players_state_crowd": (
        "Crowded", "Volles Haus", "Foule", "Lleno", "Affollato", "Lotado", "Druk", "Tłoczno", "Многолюдно", "Людно", "Kalabalık", "大にぎわい", "人山人海", "人山人海", "북적임", "مزدحمة", "भीड़"),
    "players_state_alive": (
        "Alive", "Lebendig", "Vivant", "Vivo", "Vivo", "Vivo", "Levendig", "Żyje", "Живая", "Жива", "Canlı", "活気あり", "有人气", "有人氣", "활발함", "حيّة", "ज़िंदा"),
    "players_state_tiny": (
        "Hardly anybody", "Kaum jemand", "Presque personne", "Casi nadie", "Quasi nessuno", "Quase ninguém", "Bijna niemand", "Prawie nikt", "Почти никого", "Майже нікого", "Neredeyse kimse", "ほとんどいない", "寥寥无几", "寥寥無幾", "거의 없음", "لا أحد تقريبًا", "मुश्किल से कोई"),
    "players_state_alone": (
        "Only you", "Nur du", "Toi seulement", "Solo tú", "Solo tu", "Só você", "Alleen jij", "Tylko ty", "Только ты", "Лише ти", "Yalnızca sen", "あなただけ", "只有你", "只有你", "나 혼자", "أنت فقط", "केवल आप"),
    "players_state_empty": (
        "Nobody", "Niemand", "Personne", "Nadie", "Nessuno", "Ninguém", "Niemand", "Nikt", "Никого", "Нікого", "Hiç kimse", "誰もいない", "空无一人", "空無一人", "아무도 없음", "لا أحد", "कोई नहीं"),
    "players_state_unknown": (
        "Steam does not count it", "Steam zählt nicht mit", "Steam ne le compte pas", "Steam no lo cuenta", "Steam non lo conta", "A Steam não conta", "Steam telt niet mee", "Steam nie liczy", "Steam не считает", "Steam не рахує", "Steam saymıyor", "Steam は数えていない", "Steam 不统计", "Steam 不統計", "Steam이 세지 않음", "لا يحصيها Steam", "Steam नहीं गिनता"),
    "players_state_wake": (
        "Waking up", "Wacht auf", "Se réveille", "Despierta", "Si risveglia", "Despertando", "Wordt wakker", "Budzi się", "Просыпается", "Прокидається", "Uyanıyor", "目を覚ました", "正在苏醒", "正在甦醒", "깨어나는 중", "تستيقظ", "जाग रहा है"),
    "players_state_fall": (
        "Falling asleep", "Schläft ein", "S'endort", "Se duerme", "Si addormenta", "Adormecendo", "Valt in slaap", "Zasypia", "Засыпает", "Засинає", "Uykuya dalıyor", "眠りかけ", "正在沉寂", "正在沉寂", "잠드는 중", "تغفو", "सो रहा है"),
    "players_col_now": (
        "Playing now", "Spielen gerade", "En jeu", "Jugando ahora", "In gioco ora", "Jogando agora", "Spelen nu", "Grają teraz", "Играют сейчас", "Грають зараз", "Şu an oynayan", "今遊んでいる人", "正在玩", "正在玩", "지금 플레이 중", "يلعبون الآن", "अभी खेल रहे हैं"),
    "players_col_usual": (
        "Usual", "Üblich", "Habituel", "Habitual", "Di solito", "Habitual", "Gebruikelijk", "Zwykle", "Обычно", "Зазвичай", "Olağan", "普段", "平常", "平常", "평소", "المعتاد", "सामान्य"),
    "players_col_change": (
        "Difference", "Unterschied", "Écart", "Diferencia", "Differenza", "Diferença", "Verschil", "Różnica", "Разница", "Різниця", "Fark", "差", "差别", "差別", "차이", "الفرق", "अंतर"),
    "players_col_peak": (
        "Highest seen", "Höchstwert", "Maximum vu", "Máximo visto", "Massimo visto", "Máximo visto", "Hoogste gezien", "Najwięcej", "Максимум", "Максимум", "En yüksek", "最高値", "最高值", "最高值", "최고치", "أعلى عدد", "सबसे ऊँची"),
    "players_col_state": (
        "How alive", "Wie lebendig", "Vitalité", "Vida", "Vitalità", "Vitalidade", "Hoe levendig", "Ile życia", "Насколько жива", "Наскільки жива", "Ne kadar canlı", "活気", "人气", "人氣", "활기", "الحيوية", "कितना ज़िंदा"),
    "players_sum": (
        "Players right now: {players} in {n} of your games.", "Spieler gerade: {players} in {n} deiner Spiele.", "Joueurs en ce moment : {players} dans {n} de tes jeux.", "Jugadores ahora: {players} en {n} de tus juegos.", "Giocatori in questo momento: {players} in {n} dei tuoi giochi.", "Jogadores agora: {players} em {n} dos seus jogos.", "Spelers op dit moment: {players} in {n} van je games.", "Graczy w tej chwili: {players}, w twoich grach: {n}.", "Игроков сейчас: {players}, твоих игр: {n}.", "Гравців зараз: {players}, твоїх ігор: {n}.",
        "Şu anki oyuncular: {n} oyununda {players}.", "現在のプレイヤー: あなたのゲーム {n} 本で {players} 人。", "当前玩家：你的 {n} 款游戏中共 {players} 人。", "目前玩家：你的 {n} 款遊戲中共 {players} 人。", "현재 플레이어: 내 게임 {n}개에 {players}명.", "اللاعبون الآن: {players} في {n} من ألعابك.", "अभी खिलाड़ी: आपके {n} गेम में {players}।"),
    "players_sum_empty": (
        "Games without a single soul: {n}.", "Spiele ohne eine Menschenseele: {n}.", "Jeux sans âme qui vive : {n}.", "Juegos sin un alma: {n}.", "Giochi senza anima viva: {n}.", "Jogos sem viva alma: {n}.", "Games zonder een levende ziel: {n}.", "Gry bez żywej duszy: {n}.", "Игр, где ни души: {n}.", "Ігор, де ані душі: {n}.",
        "Tek bir canın bile olmadığı oyunlar: {n}.", "人っ子ひとりいないゲーム: {n} 本。", "空无一人的游戏：{n} 款。", "空無一人的遊戲：{n} 款。", "개미 한 마리 없는 게임: {n}개.", "ألعاب بلا أي روح: {n}.", "जिन गेम में एक भी इंसान नहीं: {n}।"),
    "players_sum_alone": (
        "Games in which your PC is the whole community: {n}.", "Spiele, in denen dein PC die ganze Community ist: {n}.", "Jeux dont ton PC est toute la communauté : {n}.", "Juegos en los que tu PC es toda la comunidad: {n}.", "Giochi in cui il tuo PC è l'intera community: {n}.", "Jogos em que seu PC é a comunidade inteira: {n}.", "Games waarin jouw pc de hele community is: {n}.", "Gry, w których twój PC to cała społeczność: {n}.", "Игр, где твой ПК и есть всё сообщество: {n}.", "Ігор, де твій ПК і є всією спільнотою: {n}.",
        "Bilgisayarının topluluğun tamamı olduğu oyunlar: {n}.", "あなたの PC がコミュニティのすべてであるゲーム: {n} 本。", "你的电脑就是整个社区的游戏：{n} 款。", "你的電腦就是整個社群的遊戲：{n} 款。", "내 PC가 커뮤니티 전부인 게임: {n}개.", "ألعاب يكون فيها حاسوبك هو المجتمع كله: {n}.", "जिन गेम में आपका PC ही पूरी कम्युनिटी है: {n}।"),
    "players_waiting": (
        "Far from usual, a second look decides: {n}.", "Weit weg vom Üblichen, ein zweiter Blick entscheidet: {n}.", "Loin de l'habitude, un second regard décidera : {n}.", "Lejos de lo habitual, decide una segunda mirada: {n}.", "Lontani dal solito, decide un secondo sguardo: {n}.", "Longe do habitual, uma segunda olhada decide: {n}.", "Ver van gebruikelijk, een tweede blik beslist: {n}.", "Daleko od zwykłych, zdecyduje drugie sprawdzenie: {n}.", "Далеко от обычного, решит вторая проверка: {n}.", "Далеко від звичного, вирішить друга перевірка: {n}.",
        "Olağandan uzak, ikinci bakış karar verir: {n}.", "普段と大きく違い、2 回目の確認で決まるもの: {n} 本。", "与平常相差很大，等第二次查看确认：{n}。", "與平常相差很大，等第二次查看確認：{n}。", "평소와 크게 달라 두 번째 확인 대기: {n}개.", "بعيدة عن المعتاد، والنظرة الثانية تحسم: {n}.", "सामान्य से बहुत दूर, दूसरी नज़र तय करेगी: {n}।"),
    "players_new_wake": (
        "{game} wakes up: {n} are playing, usually {usual}", "{game} wacht auf: {n} spielen gerade, üblich sind {usual}", "{game} se réveille : {n} en jeu, d'habitude {usual}", "{game} despierta: juegan {n}, lo habitual es {usual}", "{game} si risveglia: giocano in {n}, di solito {usual}", "{game} desperta: {n} jogando, o habitual é {usual}", "{game} wordt wakker: {n} spelen nu, gebruikelijk is {usual}", "{game} budzi się: gra {n}, zwykle {usual}", "{game} просыпается: играют {n}, обычно {usual}", "{game} прокидається: грають {n}, зазвичай {usual}",
        "{game} uyanıyor: {n} kişi oynuyor, olağan {usual}", "{game} が目を覚ました: 現在 {n} 人、普段は {usual} 人", "{game} 正在苏醒：{n} 人在玩，平常 {usual} 人", "{game} 正在甦醒：{n} 人在玩，平常 {usual} 人", "{game} 깨어남: 지금 {n}명, 평소 {usual}명", "{game} تستيقظ: يلعبها {n}، والمعتاد {usual}", "{game} जाग रहा है: {n} खेल रहे हैं, सामान्य {usual}"),
    "players_new_fall": (
        "{game} falls asleep: only {n} are playing, usually {usual}", "{game} schläft ein: nur noch {n} spielen, üblich sind {usual}", "{game} s'endort : plus que {n} en jeu, d'habitude {usual}", "{game} se duerme: solo juegan {n}, lo habitual es {usual}", "{game} si addormenta: giocano solo in {n}, di solito {usual}", "{game} adormece: só {n} jogando, o habitual é {usual}", "{game} valt in slaap: nog maar {n} spelen, gebruikelijk is {usual}", "{game} zasypia: gra już tylko {n}, zwykle {usual}", "{game} засыпает: играют всего {n}, обычно {usual}", "{game} засинає: грають лише {n}, зазвичай {usual}",
        "{game} uykuya dalıyor: yalnızca {n} kişi oynuyor, olağan {usual}", "{game} が眠りかけ: 現在わずか {n} 人、普段は {usual} 人", "{game} 正在沉寂：只有 {n} 人在玩，平常 {usual} 人", "{game} 正在沉寂：只有 {n} 人在玩，平常 {usual} 人", "{game} 잠듦: 지금 겨우 {n}명, 평소 {usual}명", "{game} تغفو: يلعبها {n} فقط، والمعتاد {usual}", "{game} सो रहा है: केवल {n} खेल रहे हैं, सामान्य {usual}"),
    "players_plain": (
        "Games with unusual player numbers: {n}", "Spiele mit ungewöhnlichen Spielerzahlen: {n}", "Jeux au nombre de joueurs inhabituel : {n}", "Juegos con un número de jugadores inusual: {n}", "Giochi con un numero di giocatori insolito: {n}", "Jogos com número incomum de jogadores: {n}", "Games met ongewone spelersaantallen: {n}", "Gry z nietypową liczbą graczy: {n}", "Игр с необычным числом игроков: {n}", "Ігор із незвичною кількістю гравців: {n}",
        "Oyuncu sayısı olağan dışı oyunlar: {n}", "プレイヤー数が普段と違うゲーム: {n} 本", "玩家人数异常的游戏：{n} 款", "玩家人數異常的遊戲：{n} 款", "플레이어 수가 평소와 다른 게임: {n}개", "ألعاب بأعداد لاعبين غير معتادة: {n}", "असामान्य खिलाड़ी संख्या वाले गेम: {n}"),
    "players_err_changed": (
        "Steam answered in a way this program does not understand. It tries again later.", "Steam hat anders geantwortet, als dieses Programm es versteht. Es versucht es später noch einmal.", "Steam a répondu d'une façon que ce programme ne comprend pas. Il réessaiera plus tard.", "Steam respondió de una forma que este programa no entiende. Lo intentará más tarde.", "Steam ha risposto in un modo che questo programma non capisce. Riproverà più tardi.", "A Steam respondeu de um jeito que este programa não entende. Ele tenta de novo mais tarde.", "Steam antwoordde op een manier die dit programma niet begrijpt. Het probeert het later opnieuw.", "Steam odpowiedział w sposób, którego ten program nie rozumie. Spróbuje ponownie później.", "Steam ответил так, что программа не поняла. Она попробует позже.", "Steam відповів так, що програма не зрозуміла. Вона спробує пізніше.",
        "Steam, bu programın anlamadığı bir şekilde yanıt verdi. Daha sonra yeniden dener.", "Steam の答えをこのプログラムは理解できませんでした。後でもう一度試します。", "Steam 的回答本程序无法理解，稍后会再试。", "Steam 的回答本程式無法理解，稍後會再試。", "Steam의 답을 이 프로그램이 이해하지 못했습니다. 나중에 다시 시도합니다.", "أجاب Steam بطريقة لا يفهمها هذا البرنامج. سيحاول مرة أخرى لاحقًا.", "Steam ने ऐसा जवाब दिया जिसे यह प्रोग्राम नहीं समझता। यह बाद में फिर कोशिश करेगा।"),
    "ph_players": (
        "Player numbers on phones", "Spielerzahlen auf Handys", "Nombre de joueurs sur les téléphones", "Número de jugadores en los móviles", "Numero di giocatori sui telefoni", "Número de jogadores nos celulares", "Spelersaantallen op telefoons", "Liczba graczy na telefonach", "Число игроков на телефонах", "Кількість гравців на телефонах", "Telefonlarda oyuncu sayıları", "スマホでのプレイヤー数",
        "手机上的玩家人数", "手機上的玩家人數", "휴대폰의 플레이어 수", "أعداد اللاعبين على الهواتف", "फ़ोन पर खिलाड़ियों की संख्या"),
    "ph_players_hint": (
        "The phone gets the names of your games, how many people are playing them and your own hours. Hidden games stay out.",
        "Das Handy bekommt die Namen deiner Spiele, wie viele sie gerade spielen und deine eigenen Stunden. Ausgeblendete Spiele bleiben draußen.",
        "Le téléphone reçoit les noms de tes jeux, le nombre de joueurs et tes heures. Les jeux masqués restent en dehors.",
        "El móvil recibe los nombres de tus juegos, cuántas personas los juegan y tus horas. Los juegos ocultos quedan fuera.",
        "Il telefono riceve i nomi dei tuoi giochi, quante persone ci giocano e le tue ore. I giochi nascosti restano fuori.",
        "O celular recebe os nomes dos seus jogos, quantas pessoas jogam e suas horas. Jogos ocultos ficam de fora.",
        "De telefoon krijgt de namen van je games, hoeveel mensen ze spelen en je eigen uren. Verborgen games blijven erbuiten.",
        "Telefon dostaje nazwy twoich gier, liczbę grających i twoje godziny. Ukryte gry pozostają poza listą.",
        "Телефон получает названия твоих игр, сколько людей в них играет и твои часы. Скрытые игры не передаются.",
        "Телефон отримує назви твоїх ігор, скільки людей у них грає та твої години. Приховані ігри не передаються.",
        "Telefon oyunlarının adlarını, kaç kişinin oynadığını ve kendi saatlerini alır. Gizli oyunlar dışarıda kalır.",
        "スマホには、ゲーム名、遊んでいる人数、自分のプレイ時間が送られます。非表示のゲームは含まれません。",
        "手机会收到你的游戏名称、正在玩的人数和你自己的时长。隐藏的游戏不会发送。",
        "手機會收到你的遊戲名稱、正在玩的人數和你自己的時數。隱藏的遊戲不會傳送。",
        "휴대폰은 게임 이름, 플레이 중인 인원, 내 플레이 시간을 받습니다. 숨긴 게임은 제외됩니다.",
        "يحصل الهاتف على أسماء ألعابك وعدد من يلعبونها وساعاتك أنت. تبقى الألعاب المخفية خارج القائمة.",
        "फ़ोन को आपके गेम के नाम, उन्हें खेलने वालों की संख्या और आपके अपने घंटे मिलते हैं। छिपे हुए गेम बाहर रहते हैं।"),
    "ph_no_players": (
        "This phone may not see the player numbers.", "Dieses Handy darf die Spielerzahlen nicht sehen.", "Ce téléphone ne peut pas voir le nombre de joueurs.", "Este móvil no puede ver el número de jugadores.", "Questo telefono non può vedere il numero di giocatori.", "Este celular não pode ver o número de jogadores.", "Deze telefoon mag de spelersaantallen niet zien.", "Ten telefon nie może widzieć liczby graczy.", "Этому телефону нельзя видеть число игроков.", "Цьому телефону не можна бачити кількість гравців.",
        "Bu telefon oyuncu sayılarını göremez.", "このスマホはプレイヤー数を見られません。", "这部手机不能查看玩家人数。", "這支手機不能查看玩家人數。", "이 휴대폰은 플레이어 수를 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية أعداد اللاعبين.", "यह फ़ोन खिलाड़ियों की संख्या नहीं देख सकता।"),
    "sc_p_players": (
        "How many are playing a game", "Wie viele ein Spiel spielen", "Combien jouent à un jeu", "Cuántos juegan a un juego", "Quanti giocano a un gioco", "Quantos jogam um jogo", "Hoeveel een game spelen", "Ilu gra w grę", "Сколько играет в игру", "Скільки грає в гру", "Bir oyunu kaç kişi oynuyor", "ゲームを遊んでいる人数", "有多少人在玩某款游戏", "有多少人在玩某款遊戲", "게임을 하는 인원", "كم شخصًا يلعب لعبة", "कोई गेम कितने लोग खेल रहे हैं"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
