"""Texts of the card sweep (v3.0.4) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The phone apps get the rows in ``PHONE`` from here
(``packaging/cards_l10n.py``), so both sides use the same words.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "cards_title": (
        "Collect all open trading cards", "Alle offenen Sammelkarten holen", "Récupérer toutes les cartes restantes", "Conseguir todos los cromos pendientes",
        "Raccogli tutte le carte rimaste", "Coletar todas as cartas pendentes", "Alle openstaande ruilkaarten halen", "Zbierz wszystkie pozostałe karty",
        "Собрать все оставшиеся карточки", "Зібрати всі картки, що лишилися", "Kalan tüm kartları topla", "残りのカードをすべて集める", "收集所有剩余卡牌", "收集所有剩餘卡片",
        "남은 카드 모두 모으기", "جمع كل البطاقات المتبقية", "बचे हुए सभी कार्ड इकट्ठा करें"),
    "cards_hint": (
        "Works through every game that still has trading cards open, closes it with its last card and starts the next one. Steam hands out hardly any cards while several games run, so the sweep plays them one after the other.",
        "Arbeitet alle Spiele ab, bei denen noch Sammelkarten offen sind, schließt jedes mit seiner letzten Karte und startet das nächste. Solange mehrere Spiele laufen, rückt Steam kaum Karten heraus, deshalb kommt eins nach dem anderen dran.",
        "Parcourt tous les jeux qui ont encore des cartes à donner, ferme chacun avec sa dernière carte et lance le suivant. Steam ne donne presque aucune carte quand plusieurs jeux tournent, ils passent donc l'un après l'autre.",
        "Recorre todos los juegos que aún tienen cromos pendientes, cierra cada uno con su último cromo e inicia el siguiente. Steam apenas da cromos mientras hay varios juegos abiertos, por eso van uno tras otro.",
        "Passa in rassegna tutti i giochi che hanno ancora carte da dare, chiude ognuno con l'ultima carta e avvia il successivo. Con più giochi aperti Steam non dà quasi nessuna carta, quindi vanno uno dopo l'altro.",
        "Percorre todos os jogos que ainda têm cartas pendentes, fecha cada um com a última carta e inicia o próximo. O Steam quase não dá cartas com vários jogos abertos, por isso eles vão um após o outro.",
        "Werkt alle games af waarvan nog ruilkaarten openstaan, sluit elke game bij de laatste kaart en start de volgende. Steam geeft nauwelijks kaarten zolang er meerdere games draaien, dus gaan ze een voor een.",
        "Przechodzi przez wszystkie gry, z których mogą jeszcze wypaść karty, zamyka każdą po ostatniej karcie i uruchamia następną. Gdy działa kilka gier naraz, Steam prawie nie daje kart, dlatego idą po kolei.",
        "Проходит все игры, в которых ещё остались карточки, закрывает каждую с последней карточкой и запускает следующую. Пока запущено несколько игр, Steam почти не выдаёт карточек, поэтому они идут по очереди.",
        "Проходить усі ігри, у яких ще лишилися картки, закриває кожну з останньою карткою і запускає наступну. Поки запущено кілька ігор, Steam майже не видає карток, тому вони йдуть по черзі.",
        "Hâlâ kart düşürebilecek tüm oyunları sırayla işler, her birini son kartıyla kapatır ve sıradakini başlatır. Birden fazla oyun açıkken Steam neredeyse hiç kart vermez, bu yüzden oyunlar tek tek çalışır.",
        "カードが残っているゲームを順に処理し、最後のカードが届いたら閉じて次を起動します。複数のゲームを同時に動かすとSteamはほとんどカードを出さないため、1本ずつ進めます。",
        "逐个处理所有还有卡牌可掉落的游戏，拿到最后一张卡牌就关闭该游戏并启动下一个。同时运行多个游戏时 Steam 几乎不掉卡，所以会一个接一个地进行。",
        "逐一處理所有還有卡片可掉落的遊戲，拿到最後一張卡片就關閉該遊戲並啟動下一個。同時執行多個遊戲時 Steam 幾乎不掉卡，所以會一個接一個地進行。",
        "아직 카드가 남은 게임을 모두 차례로 처리하고, 마지막 카드가 나오면 게임을 닫고 다음 게임을 시작합니다. 여러 게임이 동시에 실행되면 Steam이 카드를 거의 주지 않으므로 하나씩 진행합니다.",
        "يمرّ على كل الألعاب التي ما زالت فيها بطاقات، ويغلق كل لعبة مع آخر بطاقة لها ثم يشغّل التالية. لا يكاد Steam يمنح بطاقات أثناء تشغيل عدة ألعاب، لذلك تعمل واحدة تلو الأخرى.",
        "जिन गेम में अभी भी कार्ड बाकी हैं उन सबको बारी-बारी चलाता है, आखिरी कार्ड मिलते ही गेम बंद करके अगला शुरू करता है। कई गेम एक साथ चलने पर Steam लगभग कोई कार्ड नहीं देता, इसलिए वे एक-एक करके चलते हैं।"),
    "cards_mode": (
        "How", "Wie", "Méthode", "Cómo", "Come", "Como", "Hoe", "Sposób", "Как", "Як", "Nasıl", "進め方", "方式", "方式", "방식", "الطريقة", "तरीका"),
    "cards_mode_sweep": (
        "In one sweep (recommended)", "In einem Rutsch (empfohlen)", "D'une traite (recommandé)", "De una pasada (recomendado)", "In un colpo solo (consigliato)", "De uma vez só (recomendado)",
        "In één keer (aanbevolen)", "Za jednym zamachem (zalecane)", "За один проход (рекомендуется)", "За один прохід (рекомендовано)", "Tek seferde (önerilen)", "一気に片付ける（おすすめ）",
        "一口气完成（推荐）", "一口氣完成（建議）", "한 번에 끝내기 (권장)", "دفعة واحدة (موصى به)", "एक ही बार में (अनुशंसित)"),
    "cards_mode_all": (
        "All at the same time", "Alle gleichzeitig", "Tous en même temps", "Todos a la vez", "Tutti insieme", "Todos ao mesmo tempo", "Allemaal tegelijk", "Wszystkie naraz", "Все сразу", "Усі одразу",
        "Hepsi aynı anda", "すべて同時に", "全部同时", "全部同時", "모두 동시에", "الكل في وقت واحد", "सभी एक साथ"),
    "cards_mode_own": (
        "My own numbers", "Eigene Zahlen", "Mes propres valeurs", "Mis propios valores", "Valori personalizzati", "Meus próprios valores", "Eigen waarden", "Własne ustawienia", "Свои значения", "Власні значення",
        "Kendi değerlerim", "自分で設定", "自定义数值", "自訂數值", "직접 설정", "قيمي الخاصة", "मेरी अपनी संख्याएँ"),
    "cards_mode_sweep_tip": (
        "Games below {hours} h warm up side by side first, then each one runs alone until its last card.",
        "Spiele unter {hours} h laufen sich erst gemeinsam warm, dann läuft jedes allein bis zu seiner letzten Karte.",
        "Les jeux sous {hours} h chauffent d'abord ensemble, puis chacun tourne seul jusqu'à sa dernière carte.",
        "Los juegos con menos de {hours} h calientan primero juntos y luego cada uno va solo hasta su último cromo.",
        "I giochi sotto le {hours} h si scaldano prima insieme, poi ognuno gira da solo fino all'ultima carta.",
        "Jogos com menos de {hours} h aquecem juntos primeiro; depois cada um roda sozinho até a última carta.",
        "Games onder {hours} u draaien eerst samen warm, daarna draait elke game alleen tot de laatste kaart.",
        "Gry poniżej {hours} h rozgrzewają się najpierw razem, potem każda działa sama aż do ostatniej karty.",
        "Игры, где меньше {hours} ч, сначала прогреваются вместе, затем каждая идёт одна до последней карточки.",
        "Ігри, де менше {hours} год, спершу прогріваються разом, потім кожна йде сама до останньої картки.",
        "{hours} saatin altındaki oyunlar önce birlikte ısınır, sonra her biri son kartına kadar tek başına çalışır.",
        "{hours}時間未満のゲームはまず同時に動かして時間をため、その後は1本ずつ最後のカードまで動かします。",
        "不足 {hours} 小时的游戏先一起预热，然后每个游戏单独运行到最后一张卡牌。",
        "不足 {hours} 小時的遊戲先一起暖機，然後每個遊戲單獨執行到最後一張卡片。",
        "{hours}시간 미만인 게임은 먼저 함께 예열하고, 그다음 하나씩 마지막 카드까지 실행합니다.",
        "الألعاب التي تقل عن {hours} ساعة تُسخَّن معًا أولًا، ثم تعمل كل لعبة وحدها حتى آخر بطاقة.",
        "{hours} घंटे से कम वाले गेम पहले साथ में वॉर्म-अप करते हैं, फिर हर गेम आखिरी कार्ड तक अकेला चलता है।"),
    "cards_mode_all_tip": (
        "Up to 32 games at once. Good for hours, but Steam hands out hardly any cards this way.",
        "Bis zu 32 Spiele auf einmal. Gut für Stunden, aber Karten rückt Steam so kaum heraus.",
        "Jusqu'à 32 jeux à la fois. Bon pour les heures, mais Steam ne donne presque pas de cartes ainsi.",
        "Hasta 32 juegos a la vez. Bueno para las horas, pero así Steam apenas da cromos.",
        "Fino a 32 giochi insieme. Buono per le ore, ma così Steam non dà quasi carte.",
        "Até 32 jogos de uma vez. Bom para horas, mas assim o Steam quase não dá cartas.",
        "Tot 32 games tegelijk. Goed voor uren, maar zo geeft Steam nauwelijks kaarten.",
        "Do 32 gier naraz. Dobre dla godzin, ale Steam prawie nie daje wtedy kart.",
        "До 32 игр сразу. Хорошо для часов, но карточек Steam так почти не выдаёт.",
        "До 32 ігор одразу. Добре для годин, але карток Steam так майже не видає.",
        "Aynı anda en fazla 32 oyun. Saat için iyi, ama Steam bu şekilde neredeyse hiç kart vermez.",
        "最大32本を同時に動かします。時間はたまりますが、カードはほとんど出ません。",
        "最多同时运行 32 个游戏。适合挂时长，但这样 Steam 几乎不掉卡。",
        "最多同時執行 32 個遊戲。適合掛時數，但這樣 Steam 幾乎不掉卡。",
        "최대 32개를 동시에 실행합니다. 시간은 잘 쌓이지만 Steam이 카드를 거의 주지 않습니다.",
        "حتى 32 لعبة معًا. جيد للساعات، لكن Steam لا يكاد يمنح بطاقات بهذه الطريقة.",
        "एक साथ 32 गेम तक। घंटों के लिए अच्छा, पर इस तरह Steam लगभग कोई कार्ड नहीं देता।"),
    "cards_mode_own_tip": (
        "You set the number of games and the warm-up yourself, further down.", "Anzahl der Spiele und Warmlaufen stellst du weiter unten selbst ein.", "Vous réglez vous-même plus bas le nombre de jeux et la mise en chauffe.",
        "Tú decides más abajo cuántos juegos van a la vez y el calentamiento.", "Numero di giochi e riscaldamento li imposti tu più in basso.", "Você define o número de jogos e o aquecimento mais abaixo.",
        "Het aantal games en het warmdraaien stel je verderop zelf in.", "Liczbę gier i rozgrzewkę ustawiasz samodzielnie poniżej.", "Число игр и прогрев вы задаёте сами ниже.", "Кількість ігор і прогрів ви задаєте самі нижче.",
        "Oyun sayısını ve ısınmayı aşağıda kendiniz ayarlarsınız.", "同時に動かす本数と準備時間は下で自分で設定します。", "游戏数量和预热时间在下方自行设置。", "遊戲數量和暖機時間在下方自行設定。", "게임 수와 예열은 아래에서 직접 정합니다.",
        "تحدد عدد الألعاب والتسخين بنفسك في الأسفل.", "गेम की संख्या और वॉर्म-अप आप नीचे खुद तय करते हैं।"),
    "cards_sweep_hours": (
        "Hours a game needs first", "Stunden, die ein Spiel vorher braucht", "Heures nécessaires avant les cartes", "Horas que un juego necesita antes", "Ore necessarie prima delle carte", "Horas que um jogo precisa antes",
        "Uren die een game eerst nodig heeft", "Godziny potrzebne przed kartami", "Сколько часов нужно игре сначала", "Скільки годин спершу потрібно грі", "Bir oyunun önce ihtiyaç duyduğu saat", "カード前に必要な時間",
        "游戏需先达到的小时数", "遊戲需先達到的小時數", "먼저 필요한 플레이 시간", "الساعات التي تحتاجها اللعبة أولًا", "गेम को पहले चाहिए इतने घंटे"),
    "cards_quick_minutes": (
        "Look for new cards every (minutes)", "Nach neuen Karten sehen alle (Minuten)", "Chercher de nouvelles cartes toutes les (minutes)", "Buscar cromos nuevos cada (minutos)", "Cerca nuove carte ogni (minuti)", "Procurar novas cartas a cada (minutos)",
        "Kijk naar nieuwe kaarten elke (minuten)", "Sprawdzaj nowe karty co (minuty)", "Проверять новые карточки каждые (минут)", "Перевіряти нові картки кожні (хвилин)", "Yeni kartlara bakma aralığı (dakika)", "新しいカードの確認間隔（分）",
        "每隔多久查看新卡牌（分钟）", "每隔多久查看新卡片（分鐘）", "새 카드 확인 간격(분)", "البحث عن بطاقات جديدة كل (دقائق)", "नए कार्ड हर (मिनट) में देखें"),
    "cards_skip_hours": (
        "Hours without a card until the others go first", "Stunden ohne Karte, bis andere vorgehen", "Heures sans carte avant de passer aux autres", "Horas sin cromo hasta que pasen los demás", "Ore senza carte prima di passare agli altri", "Horas sem carta até os outros passarem na frente",
        "Uren zonder kaart tot andere voorgaan", "Godziny bez karty, po których inne mają pierwszeństwo", "Часов без карточки, после которых идут другие", "Годин без картки, після яких ідуть інші", "Kartsız kaç saat sonra diğerleri öne geçer", "カードなしで他を優先するまでの時間",
        "多少小时没有卡牌就先换其他游戏", "多少小時沒有卡片就先換其他遊戲", "카드가 없으면 다른 게임을 먼저 할 시간", "ساعات بلا بطاقة قبل تقديم الألعاب الأخرى", "इतने घंटे कार्ड न मिले तो दूसरे गेम पहले"),
    "cards_hold_others": (
        "Pause Playtime and Achievements meanwhile", "Spielzeit und Achievements so lange pausieren", "Mettre Temps de jeu et Succès en pause pendant ce temps", "Pausar Tiempo de juego y Logros mientras tanto", "Nel frattempo metti in pausa Tempo di gioco e Achievement", "Pausar Tempo de jogo e Conquistas enquanto isso",
        "Speeltijd en Prestaties zolang pauzeren", "Wstrzymaj w tym czasie Czas gry i Osiągnięcia", "Приостановить на это время игровое время и достижения", "Призупинити на цей час ігровий час і досягнення", "Bu sırada Oynama süresi ve Başarımları duraklat", "その間プレイ時間と実績を一時停止",
        "期间暂停游戏时长和成就", "期間暫停遊戲時數和成就", "그동안 플레이 시간과 도전 과제 일시정지", "إيقاف وقت اللعب والإنجازات مؤقتًا أثناء ذلك", "इस दौरान प्लेटाइम और अचीवमेंट रोकें"),
    "cards_hold_note": (
        "Playtime and Achievements pause while the cards are being collected and then go on by themselves.",
        "Spielzeit und Achievements pausieren, solange Karten gesammelt werden, und laufen danach von selbst weiter.",
        "Temps de jeu et Succès sont en pause pendant la collecte des cartes, puis reprennent tout seuls.",
        "Tiempo de juego y Logros se pausan mientras se consiguen los cromos y luego siguen solos.",
        "Tempo di gioco e Achievement sono in pausa durante la raccolta delle carte, poi riprendono da soli.",
        "Tempo de jogo e Conquistas ficam em pausa enquanto as cartas são coletadas e depois continuam sozinhos.",
        "Speeltijd en Prestaties pauzeren zolang de kaarten worden gehaald en gaan daarna vanzelf verder.",
        "Czas gry i Osiągnięcia są wstrzymane na czas zbierania kart, a potem same ruszają dalej.",
        "Игровое время и достижения приостановлены, пока собираются карточки, а затем продолжатся сами.",
        "Ігровий час і досягнення призупинені, поки збираються картки, а потім продовжаться самі.",
        "Kartlar toplanırken Oynama süresi ve Başarımlar duraklar, sonra kendiliğinden devam eder.",
        "カードを集めている間、プレイ時間と実績は一時停止し、その後自動で再開します。",
        "收集卡牌期间，游戏时长和成就会暂停，之后自动继续。", "收集卡片期間，遊戲時數和成就會暫停，之後自動繼續。",
        "카드를 모으는 동안 플레이 시간과 도전 과제는 일시정지되고, 끝나면 저절로 계속됩니다.",
        "يتوقف وقت اللعب والإنجازات أثناء جمع البطاقات ثم يستمران تلقائيًا.",
        "कार्ड इकट्ठा होने तक प्लेटाइम और अचीवमेंट रुके रहते हैं, फिर अपने आप आगे बढ़ते हैं।"),
    "cards_tell": (
        "Message to the phone", "Meldung ans Handy", "Message sur le téléphone", "Aviso al móvil", "Messaggio al telefono", "Aviso no celular", "Melding op de telefoon", "Wiadomość na telefon", "Сообщение на телефон", "Повідомлення на телефон",
        "Telefona bildirim", "スマホへの通知", "手机通知", "手機通知", "휴대폰 알림", "إشعار على الهاتف", "फ़ोन पर सूचना"),
    "cards_tell_card": (
        "for every card", "bei jeder Karte", "à chaque carte", "con cada cromo", "per ogni carta", "a cada carta", "bij elke kaart", "przy każdej karcie", "о каждой карточке", "про кожну картку", "her kartta", "カードごと",
        "每张卡牌", "每張卡片", "카드마다", "عند كل بطاقة", "हर कार्ड पर"),
    "cards_tell_game": (
        "for every finished game", "bei jedem fertigen Spiel", "à chaque jeu terminé", "con cada juego terminado", "per ogni gioco finito", "a cada jogo concluído", "bij elke voltooide game", "przy każdej ukończonej grze", "о каждой готовой игре", "про кожну готову гру",
        "biten her oyunda", "ゲームが終わるごと", "每个完成的游戏", "每個完成的遊戲", "게임이 끝날 때마다", "عند انتهاء كل لعبة", "हर पूरे हुए गेम पर"),
    "cards_tell_end": (
        "only when everything is done", "nur wenn alles fertig ist", "seulement à la fin", "solo al terminar todo", "solo alla fine di tutto", "só quando tudo terminar", "alleen als alles klaar is", "dopiero na koniec", "только в самом конце", "лише наприкінці",
        "yalnızca hepsi bitince", "すべて終わったときだけ", "仅在全部完成时", "僅在全部完成時", "모두 끝났을 때만", "عند انتهاء الكل فقط", "केवल सब पूरा होने पर"),
    "cards_tell_off": (
        "never", "nie", "jamais", "nunca", "mai", "nunca", "nooit", "nigdy", "никогда", "ніколи", "asla", "しない", "从不", "從不", "안 함", "أبدًا", "कभी नहीं"),
    "cards_got_named": (
        "New card from {name}: {card}.", "Neue Karte aus {name}: {card}.", "Nouvelle carte de {name} : {card}.", "Nuevo cromo de {name}: {card}.", "Nuova carta da {name}: {card}.", "Nova carta de {name}: {card}.", "Nieuwe kaart uit {name}: {card}.", "Nowa karta z {name}: {card}.",
        "Новая карточка из {name}: {card}.", "Нова картка з {name}: {card}.", "{name} oyunundan yeni kart: {card}.", "{name}の新しいカード: {card}。", "{name} 的新卡牌：{card}。", "{name} 的新卡片：{card}。", "{name}의 새 카드: {card}.", "بطاقة جديدة من {name}: {card}.", "{name} से नया कार्ड: {card}।"),
    "cards_got": (
        "New cards from {name}: {n}.", "Neue Karten aus {name}: {n}.", "Nouvelles cartes de {name} : {n}.", "Cromos nuevos de {name}: {n}.", "Nuove carte da {name}: {n}.", "Novas cartas de {name}: {n}.", "Nieuwe kaarten uit {name}: {n}.", "Nowe karty z {name}: {n}.",
        "Новые карточки из {name}: {n}.", "Нові картки з {name}: {n}.", "{name} oyunundan yeni kartlar: {n}.", "{name}の新しいカード: {n}枚。", "{name} 的新卡牌：{n} 张。", "{name} 的新卡片：{n} 張。", "{name}의 새 카드: {n}장.", "بطاقات جديدة من {name}: {n}.", "{name} से नए कार्ड: {n}।"),
    "cards_left_n": (
        "Still to come: {left}.", "Es fehlen noch: {left}.", "Encore à venir : {left}.", "Faltan: {left}.", "Ancora in arrivo: {left}.", "Ainda faltam: {left}.", "Nog te gaan: {left}.", "Zostało jeszcze: {left}.", "Осталось: {left}.", "Лишилося: {left}.", "Kalan: {left}.", "残り: {left}枚。",
        "还剩：{left}。", "還剩：{left}。", "남은 카드: {left}장.", "المتبقي: {left}.", "अभी बाकी: {left}।"),
    "cards_last": (
        "That was the last one, the game is closed.", "Das war die letzte, das Spiel wird geschlossen.", "C'était la dernière, le jeu est fermé.", "Era el último, el juego se cierra.", "Era l'ultima, il gioco viene chiuso.", "Era a última, o jogo é fechado.",
        "Dat was de laatste, de game wordt gesloten.", "To była ostatnia, gra zostaje zamknięta.", "Это была последняя, игра закрывается.", "Це була остання, гра закривається.", "Bu sonuncusuydu, oyun kapatılıyor.", "これが最後の1枚です。ゲームを閉じます。",
        "这是最后一张，游戏已关闭。", "這是最後一張，遊戲已關閉。", "마지막 카드입니다. 게임을 닫습니다.", "كانت هذه الأخيرة، وتُغلق اللعبة.", "यह आखिरी था, गेम बंद किया जा रहा है।"),
    "cards_skipped": (
        "{name}: no card for {hours} h, the other games go first.", "{name}: seit {hours} h keine Karte, die anderen Spiele gehen vor.", "{name} : aucune carte depuis {hours} h, les autres jeux passent d'abord.", "{name}: sin cromos desde hace {hours} h, pasan primero los demás juegos.",
        "{name}: nessuna carta da {hours} h, prima gli altri giochi.", "{name}: nenhuma carta há {hours} h, os outros jogos vão primeiro.", "{name}: al {hours} u geen kaart, de andere games gaan voor.", "{name}: od {hours} h brak karty, najpierw inne gry.",
        "{name}: уже {hours} ч нет карточки, сначала другие игры.", "{name}: уже {hours} год немає картки, спершу інші ігри.", "{name}: {hours} saattir kart yok, önce diğer oyunlar.", "{name}: {hours}時間カードが出ないため、他のゲームを先にします。",
        "{name}：{hours} 小时没有卡牌，先运行其他游戏。", "{name}：{hours} 小時沒有卡片，先執行其他遊戲。", "{name}: {hours}시간 동안 카드가 없어 다른 게임을 먼저 합니다.", "{name}: لا بطاقة منذ {hours} ساعة، الألعاب الأخرى أولًا.", "{name}: {hours} घंटे से कोई कार्ड नहीं, पहले दूसरे गेम।"),
    "cards_msg_on": (
        "Collecting trading cards.", "Sammelkarten werden geholt.", "Collecte des cartes en cours.", "Consiguiendo cromos.", "Raccolta delle carte in corso.", "Coletando cartas.", "Ruilkaarten worden gehaald.", "Zbieranie kart trwa.", "Карточки собираются.", "Картки збираються.",
        "Kartlar toplanıyor.", "カードを集めています。", "正在收集卡牌。", "正在收集卡片。", "카드를 모으는 중입니다.", "جارٍ جمع البطاقات.", "कार्ड इकट्ठा हो रहे हैं।"),
    "cards_msg_off": (
        "Collecting is being stopped.", "Das Sammeln wird beendet.", "Arrêt de la collecte.", "Deteniendo la recolección.", "Raccolta in arresto.", "Parando a coleta.", "Het verzamelen wordt gestopt.", "Zbieranie jest zatrzymywane.", "Сбор останавливается.", "Збирання зупиняється.",
        "Toplama durduruluyor.", "収集を停止しています。", "正在停止收集。", "正在停止收集。", "수집을 중지하는 중입니다.", "جارٍ إيقاف الجمع.", "इकट्ठा करना रोका जा रहा है।"),
    "cards_state_warm": (
        "warming up, {time} left", "läuft sich warm, noch {time}", "en chauffe, encore {time}", "calentando, faltan {time}", "si scalda, ancora {time}", "aquecendo, faltam {time}", "draait warm, nog {time}", "rozgrzewa się, jeszcze {time}", "прогрев, ещё {time}", "прогрів, ще {time}",
        "ısınıyor, {time} kaldı", "準備中、残り{time}", "预热中，还需 {time}", "暖機中，還需 {time}", "예열 중, {time} 남음", "تسخين، يتبقى {time}", "वॉर्म-अप, {time} बाकी"),
    "cards_state_next": (
        "next card in about {time}", "nächste Karte in etwa {time}", "prochaine carte dans environ {time}", "próximo cromo en unos {time}", "prossima carta tra circa {time}", "próxima carta em cerca de {time}", "volgende kaart over ongeveer {time}", "następna karta za około {time}",
        "следующая карточка примерно через {time}", "наступна картка приблизно за {time}", "sonraki kart yaklaşık {time} sonra", "次のカードまで約{time}", "下一张卡牌约 {time} 后", "下一張卡片約 {time} 後", "다음 카드까지 약 {time}", "البطاقة التالية بعد {time} تقريبًا", "अगला कार्ड लगभग {time} में"),
    "cards_state_soon": (
        "next card any moment", "nächste Karte jeden Moment", "prochaine carte d'un instant à l'autre", "próximo cromo en cualquier momento", "prossima carta a momenti", "próxima carta a qualquer momento", "volgende kaart elk moment", "następna karta lada chwila",
        "следующая карточка вот-вот", "наступна картка от-от", "sonraki kart her an gelebilir", "次のカードはまもなく", "下一张卡牌随时到来", "下一張卡片隨時到來", "다음 카드가 곧 나옵니다", "البطاقة التالية في أي لحظة", "अगला कार्ड किसी भी पल"),
    "cards_state_wait": (
        "waiting", "wartet", "en attente", "en espera", "in attesa", "aguardando", "wacht", "czeka", "ждёт", "чекає", "bekliyor", "待機中", "等待中", "等待中", "대기 중", "في الانتظار", "इंतज़ार में"),
    "cards_sum": (
        "Games: {games} · cards still to come: {drops}", "Spiele: {games} · Karten offen: {drops}", "Jeux : {games} · cartes à venir : {drops}", "Juegos: {games} · cromos pendientes: {drops}", "Giochi: {games} · carte in arrivo: {drops}", "Jogos: {games} · cartas pendentes: {drops}",
        "Games: {games} · kaarten open: {drops}", "Gry: {games} · karty do zdobycia: {drops}", "Игр: {games} · карточек осталось: {drops}", "Ігор: {games} · карток лишилося: {drops}", "Oyun: {games} · kalan kart: {drops}", "ゲーム: {games} · 残りカード: {drops}",
        "游戏：{games} · 剩余卡牌：{drops}", "遊戲：{games} · 剩餘卡片：{drops}", "게임: {games} · 남은 카드: {drops}", "الألعاب: {games} · البطاقات المتبقية: {drops}", "गेम: {games} · बाकी कार्ड: {drops}"),
    "cards_sum_time": (
        "all done in about {time}", "alles fertig in etwa {time}", "tout fini dans environ {time}", "todo listo en unos {time}", "tutto finito tra circa {time}", "tudo pronto em cerca de {time}", "alles klaar over ongeveer {time}", "wszystko gotowe za około {time}",
        "всё готово примерно через {time}", "усе готово приблизно за {time}", "hepsi yaklaşık {time} içinde biter", "すべて完了まで約{time}", "全部完成约需 {time}", "全部完成約需 {time}", "모두 끝나기까지 약 {time}", "ينتهي الكل بعد {time} تقريبًا", "सब लगभग {time} में पूरा"),
    "cards_sum_now": (
        "arrived in this run: {n}", "in diesem Lauf angekommen: {n}", "arrivées cette fois : {n}", "recibidos en esta pasada: {n}", "arrivate in questa sessione: {n}", "recebidas nesta rodada: {n}", "binnen in deze ronde: {n}", "zdobyte w tym przebiegu: {n}",
        "получено за этот проход: {n}", "отримано за цей прохід: {n}", "bu turda gelen: {n}", "今回の入手: {n}", "本次获得：{n}", "本次獲得：{n}", "이번에 받은 카드: {n}", "وصل في هذه الجولة: {n}", "इस बार मिले: {n}"),
    "cards_sum_paused": (
        "paused", "pausiert", "en pause", "en pausa", "in pausa", "em pausa", "gepauzeerd", "wstrzymane", "пауза", "пауза", "duraklatıldı", "一時停止中", "已暂停", "已暫停", "일시정지됨", "متوقف مؤقتًا", "रुका हुआ"),
    "cards_came": (
        "Arrived cards", "Angekommene Karten", "Cartes reçues", "Cromos recibidos", "Carte arrivate", "Cartas recebidas", "Ontvangen kaarten", "Zdobyte karty", "Полученные карточки", "Отримані картки", "Gelen kartlar", "届いたカード", "已获得的卡牌", "已獲得的卡片", "받은 카드", "البطاقات التي وصلت", "मिले हुए कार्ड"),
    "cards_came_none": (
        "No card has arrived yet.", "Noch ist keine Karte angekommen.", "Aucune carte reçue pour l'instant.", "Aún no ha llegado ningún cromo.", "Nessuna carta arrivata finora.", "Nenhuma carta recebida ainda.", "Er is nog geen kaart binnen.", "Nie ma jeszcze żadnej karty.",
        "Карточек пока нет.", "Карток поки немає.", "Henüz kart gelmedi.", "まだカードは届いていません。", "还没有卡牌。", "還沒有卡片。", "아직 받은 카드가 없습니다.", "لم تصل أي بطاقة بعد.", "अभी तक कोई कार्ड नहीं मिला।"),
    "cards_none": (
        "No open trading cards.", "Keine Sammelkarten offen.", "Aucune carte à récupérer.", "No hay cromos pendientes.", "Nessuna carta da raccogliere.", "Nenhuma carta pendente.", "Geen openstaande ruilkaarten.", "Brak kart do zdobycia.", "Карточек не осталось.", "Карток не лишилося.",
        "Açık kart yok.", "残っているカードはありません。", "没有剩余卡牌。", "沒有剩餘卡片。", "남은 카드가 없습니다.", "لا توجد بطاقات متبقية.", "कोई कार्ड बाकी नहीं।"),
    "cards_col_when": (
        "When", "Wann", "Quand", "Cuándo", "Quando", "Quando", "Wanneer", "Kiedy", "Когда", "Коли", "Ne zaman", "日時", "时间", "時間", "언제", "متى", "कब"),
    "cards_col_card": (
        "Card", "Karte", "Carte", "Cromo", "Carta", "Carta", "Kaart", "Karta", "Карточка", "Картка", "Kart", "カード", "卡牌", "卡片", "카드", "البطاقة", "कार्ड"),
    "cards_paused": (
        "Paused while trading cards are being collected", "Pausiert, solange Sammelkarten geholt werden", "En pause pendant la collecte des cartes", "En pausa mientras se consiguen cromos", "In pausa durante la raccolta delle carte", "Em pausa enquanto as cartas são coletadas",
        "Gepauzeerd zolang er ruilkaarten worden gehaald", "Wstrzymane na czas zbierania kart", "Пауза, пока собираются карточки", "Пауза, поки збираються картки", "Kartlar toplanırken duraklatıldı", "カード収集中のため一時停止", "收集卡牌期间已暂停", "收集卡片期間已暫停",
        "카드를 모으는 동안 일시정지", "متوقف مؤقتًا أثناء جمع البطاقات", "कार्ड इकट्ठा होने तक रुका हुआ"),
    "cards_login": (
        "The PC is not signed in to Steam in the browser part yet. You can do that under Free Packages.", "Der PC ist noch nicht bei Steam im Web angemeldet. Das geht unter Gratis-Pakete.", "Le PC n'est pas encore connecté à Steam sur le web. Faites-le sous Packs gratuits.",
        "El PC aún no ha iniciado sesión en la web de Steam. Puedes hacerlo en Paquetes gratis.", "Il PC non ha ancora effettuato l'accesso a Steam sul web. Puoi farlo in Pacchetti gratuiti.", "O PC ainda não entrou no Steam pela web. Faça isso em Pacotes grátis.",
        "De pc is nog niet via het web bij Steam aangemeld. Dat kan onder Gratis pakketten.", "Komputer nie jest jeszcze zalogowany do Steam w sieci. Zrobisz to w Darmowych pakietach.", "ПК ещё не вошёл в Steam через веб. Это можно сделать в разделе бесплатных пакетов.",
        "ПК ще не ввійшов у Steam через веб. Це можна зробити в розділі безкоштовних пакетів.", "PC henüz web üzerinden Steam'e giriş yapmadı. Bunu Ücretsiz paketler altında yapabilirsiniz.", "PCはまだSteamのWebにログインしていません。無料パッケージからログインできます。",
        "电脑尚未在网页端登录 Steam。可在免费礼包中登录。", "電腦尚未在網頁端登入 Steam。可在免費套件中登入。", "PC가 아직 Steam 웹에 로그인하지 않았습니다. 무료 패키지에서 로그인할 수 있습니다.", "لم يسجّل الكمبيوتر الدخول إلى Steam عبر الويب بعد. يمكنك ذلك من الحزم المجانية.",
        "PC अभी वेब पर Steam में साइन इन नहीं है। यह मुफ़्त पैकेज में किया जा सकता है।"),
}

#: what the phones show, with the order of the placeholders; the first three live in i18n.py
PHONE: dict[str, tuple[str, ...]] = {
    "cards_open": (), "cards_start": (), "cards_stop": (), "cards_title": (), "cards_loading": (), "cards_stopping": (),
    "cards_hint": (), "cards_hold_note": (), "cards_state_warm": ("time",), "cards_state_next": ("time",), "cards_state_soon": (),
    "cards_state_wait": (), "cards_sum": ("games", "drops"), "cards_sum_time": ("time",), "cards_sum_now": ("n",), "cards_sum_paused": (),
    "cards_came": (), "cards_came_none": (), "cards_none": (), "cards_paused": (), "cards_login": (), "cards_col_drops": (),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
