"""Texts about the trophy cabinet (v3.4.3), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "trophy_title": (
        "Trophy cabinet", "Trophäenschrank", "Vitrine à trophées", "Vitrina de trofeos", "Bacheca dei trofei", "Estante de troféus", "Prijzenkast", "Gablota z trofeami", "Витрина трофеев", "Вітрина трофеїв", "Kupa dolabı", "トロフィー棚", "奖杯柜", "獎盃櫃", "트로피 진열장", "خزانة الجوائز", "ट्रॉफ़ी अलमारी"),
    "trophy_hint": (
        "The rarest achievements of your whole library. Steam says how many percent of all players have each one. The rarer, the more points: 1 point if everybody has it, 100 points at 1 %, 1000 points from 0.1 % down.",
        "Die seltensten Achievements deiner ganzen Bibliothek. Steam sagt, wie viel Prozent aller Spieler jedes davon haben. Je seltener, desto mehr Punkte: 1 Punkt, wenn es jeder hat, 100 Punkte bei 1 %, 1000 Punkte ab 0,1 % abwärts.",
        "Les succès les plus rares de toute ta bibliothèque. Steam indique quel pourcentage des joueurs possède chacun d'eux. Plus c'est rare, plus il y a de points : 1 point si tout le monde l'a, 100 points à 1 %, 1000 points à partir de 0,1 % et moins.",
        "Los logros más raros de toda tu biblioteca. Steam dice qué porcentaje de jugadores tiene cada uno. Cuanto más raro, más puntos: 1 punto si lo tiene todo el mundo, 100 puntos con un 1 %, 1000 puntos con un 0,1 % o menos.",
        "Gli achievement più rari di tutta la tua libreria. Steam dice quale percentuale di giocatori ha ciascuno. Più è raro, più punti dà: 1 punto se ce l'hanno tutti, 100 punti all'1 %, 1000 punti dallo 0,1 % in giù.",
        "As conquistas mais raras de toda a sua biblioteca. A Steam diz qual porcentagem dos jogadores tem cada uma. Quanto mais rara, mais pontos: 1 ponto se todos têm, 100 pontos com 1 %, 1000 pontos com 0,1 % ou menos.",
        "De zeldzaamste prestaties van je hele bibliotheek. Steam zegt hoeveel procent van alle spelers elke prestatie heeft. Hoe zeldzamer, hoe meer punten: 1 punt als iedereen hem heeft, 100 punten bij 1 %, 1000 punten vanaf 0,1 % en lager.",
        "Najrzadsze osiągnięcia z całej biblioteki. Steam podaje, jaki procent graczy ma każde z nich. Im rzadsze, tym więcej punktów: 1 punkt, jeśli mają je wszyscy, 100 punktów przy 1 %, 1000 punktów od 0,1 % w dół.",
        "Самые редкие достижения всей вашей библиотеки. Steam сообщает, у какого процента игроков есть каждое из них. Чем реже, тем больше очков: 1 очко, если оно есть у всех, 100 очков при 1 %, 1000 очков при 0,1 % и ниже.",
        "Найрідкісніші досягнення всієї вашої бібліотеки. Steam повідомляє, який відсоток гравців має кожне з них. Що рідкісніше, то більше очок: 1 очко, якщо його мають усі, 100 очок при 1 %, 1000 очок при 0,1 % і нижче.",
        "Tüm kütüphanenin en nadir başarımları. Steam, her birine oyuncuların yüzde kaçının sahip olduğunu söyler. Ne kadar nadirse o kadar çok puan: herkeste varsa 1 puan, %1 ise 100 puan, %0,1 ve altında 1000 puan.",
        "ライブラリ全体で最も珍しい実績です。それぞれを何パーセントのプレイヤーが持っているかは Steam が教えてくれます。珍しいほどポイントが高く、全員が持っていれば 1、1 % なら 100、0.1 % 以下なら 1000 ポイントです。",
        "你整个游戏库中最稀有的成就。Steam 会给出每个成就有百分之多少的玩家拥有。越稀有分数越高：人人都有得 1 分，1 % 得 100 分，0.1 % 及以下得 1000 分。",
        "你整個遊戲庫中最稀有的成就。Steam 會提供每個成就有百分之多少的玩家擁有。越稀有分數越高：人人都有得 1 分，1 % 得 100 分，0.1 % 以下得 1000 分。",
        "라이브러리 전체에서 가장 희귀한 도전 과제입니다. Steam이 각 과제를 플레이어의 몇 퍼센트가 가졌는지 알려 줍니다. 희귀할수록 점수가 높습니다. 모두가 가졌으면 1점, 1 %면 100점, 0.1 % 이하면 1000점입니다.",
        "أندر الإنجازات في مكتبتك كلها. يذكر Steam نسبة اللاعبين الذين يملكون كل إنجاز. كلما كان أندر زادت النقاط: نقطة واحدة إذا كان لدى الجميع، و100 نقطة عند 1 %، و1000 نقطة عند 0.1 % فأقل.",
        "आपकी पूरी लाइब्रेरी की सबसे दुर्लभ उपलब्धियाँ। Steam बताता है कि हर उपलब्धि कितने प्रतिशत खिलाड़ियों के पास है। जितनी दुर्लभ, उतने ज़्यादा अंक: सबके पास हो तो 1 अंक, 1 % पर 100 अंक, 0.1 % या कम पर 1000 अंक।"),
    "trophy_on": (
        "Look for new ones by itself", "Von selbst nach neuen sehen", "Chercher les nouveaux automatiquement", "Buscar nuevos automáticamente", "Cerca i nuovi da solo", "Procurar novas automaticamente", "Zelf naar nieuwe kijken", "Samodzielnie szukaj nowych", "Искать новые автоматически", "Шукати нові автоматично", "Yenilerini kendiliğinden ara", "新しいものを自動で探す", "自动查找新的成就", "自動尋找新的成就", "새 과제를 자동으로 찾기", "البحث عن الجديد تلقائيًا", "नई अपने आप खोजें"),
    "trophy_hours": (
        "Look every … hours", "Alle … Stunden nachsehen", "Vérifier toutes les … heures", "Mirar cada … horas", "Controlla ogni … ore", "Verificar a cada … horas", "Elke … uur kijken", "Sprawdzaj co … godzin", "Проверять каждые … ч", "Перевіряти кожні … год", "Her … saatte bir bak", "… 時間ごとに確認", "每隔 … 小时查看", "每隔 … 小時查看", "…시간마다 확인", "التحقق كل … ساعة", "हर … घंटे में देखें"),
    "trophy_tell": (
        "Say so when a rare one has come", "Melden, wenn ein seltenes dazukommt", "Signaler l'arrivée d'un succès rare", "Avisar cuando llegue uno raro", "Avvisa quando ne arriva uno raro", "Avisar quando chegar uma rara", "Melden als er een zeldzame bij komt", "Powiadom, gdy dojdzie rzadkie", "Сообщать о новом редком", "Повідомляти про нове рідкісне", "Nadir bir tane gelince bildir", "珍しいものが増えたら知らせる", "获得稀有成就时通知", "獲得稀有成就時通知", "희귀한 과제가 생기면 알리기", "الإبلاغ عند إضافة إنجاز نادر", "दुर्लभ उपलब्धि आने पर बताएँ"),
    "trophy_tell_none": (
        "Never", "Nie", "Jamais", "Nunca", "Mai", "Nunca", "Nooit", "Nigdy", "Никогда", "Ніколи", "Hiçbir zaman", "知らせない", "从不", "從不", "알리지 않음", "أبدًا", "कभी नहीं"),
    "trophy_tell_own": (
        "Only games without this program's help", "Nur Spiele ohne Hilfe dieses Programms", "Seulement les jeux sans l'aide de ce programme", "Solo juegos sin ayuda de este programa", "Solo giochi senza l'aiuto di questo programma", "Só jogos sem ajuda deste programa", "Alleen games zonder hulp van dit programma", "Tylko gry bez pomocy tego programu", "Только игры без помощи этой программы", "Лише ігри без допомоги цієї програми", "Yalnızca bu programın yardımı olmayan oyunlar", "このプログラムを使っていないゲームだけ", "仅限未借助本程序的游戏", "僅限未借助本程式的遊戲", "이 프로그램의 도움이 없던 게임만", "الألعاب بلا مساعدة هذا البرنامج فقط", "सिर्फ़ इस प्रोग्राम की मदद के बिना वाले गेम"),
    "trophy_tell_all": (
        "All games", "Alle Spiele", "Tous les jeux", "Todos los juegos", "Tutti i giochi", "Todos os jogos", "Alle games", "Wszystkie gry", "Все игры", "Усі ігри", "Tüm oyunlar", "すべてのゲーム", "所有游戏", "所有遊戲", "모든 게임", "كل الألعاب", "सभी गेम"),
    "trophy_rare": (
        "Rare for a message: up to … % of the players", "Selten für eine Meldung: bis … % der Spieler", "Rare pour un message : jusqu'à … % des joueurs", "Raro para un aviso: hasta un … % de los jugadores", "Raro per un avviso: fino al … % dei giocatori", "Rara para um aviso: até … % dos jogadores", "Zeldzaam voor een melding: tot … % van de spelers", "Rzadkie dla powiadomienia: do … % graczy", "Редкое для сообщения: до … % игроков", "Рідкісне для повідомлення: до … % гравців", "Bildirim için nadir: oyuncuların en çok %…'i", "通知する珍しさ：プレイヤーの … % まで", "通知的稀有标准：至多 … % 的玩家", "通知的稀有標準：至多 … % 的玩家", "알릴 희귀도: 플레이어의 … %까지", "نادر بما يكفي للإشعار: حتى … % من اللاعبين", "सूचना के लिए दुर्लभ: … % खिलाड़ियों तक"),
    "trophy_own": (
        "Only games without this program's help", "Nur Spiele ohne Hilfe dieses Programms", "Seulement les jeux sans l'aide de ce programme", "Solo juegos sin ayuda de este programa", "Solo giochi senza l'aiuto di questo programma", "Só jogos sem ajuda deste programa", "Alleen games zonder hulp van dit programma", "Tylko gry bez pomocy tego programu", "Только игры без помощи этой программы", "Лише ігри без допомоги цієї програми", "Yalnızca bu programın yardımı olmayan oyunlar", "このプログラムを使っていないゲームだけ", "仅限未借助本程序的游戏", "僅限未借助本程式的遊戲", "이 프로그램의 도움이 없던 게임만", "الألعاب بلا مساعدة هذا البرنامج فقط", "सिर्फ़ इस प्रोग्राम की मदद के बिना वाले गेम"),
    "trophy_own_hint": (
        "Leaves out every game in which the achievements mode ever ran or that it has finished, as far as this program remembers.",
        "Lässt jedes Spiel weg, in dem der Achievements-Modus je lief oder das er abgeschlossen hat, soweit sich das Programm erinnert.",
        "Écarte chaque jeu où le mode succès a déjà tourné ou qu'il a terminé, pour autant que le programme s'en souvienne.",
        "Deja fuera los juegos en los que el modo de logros funcionó alguna vez o que terminó, hasta donde recuerda el programa.",
        "Esclude ogni gioco in cui la modalità achievement è stata attiva o che ha completato, per quanto il programma ricordi.",
        "Deixa de fora todo jogo em que o modo de conquistas já rodou ou que ele concluiu, até onde o programa se lembra.",
        "Laat elke game weg waarin de prestatiemodus ooit liep of die hij heeft afgerond, voor zover het programma dat weet.",
        "Pomija każdą grę, w której działał tryb osiągnięć lub którą ukończył, o ile program to pamięta.",
        "Исключает игры, в которых когда-либо работал режим достижений или которые он завершил, насколько помнит программа.",
        "Виключає ігри, у яких колись працював режим досягнень або які він завершив, наскільки пам'ятає програма.",
        "Başarım modunun çalıştığı veya tamamladığı her oyunu, programın hatırladığı kadarıyla dışarıda bırakır.",
        "実績モードが動いたことのあるゲームや完了したゲームを、プログラムが覚えている範囲で除きます。",
        "排除成就模式曾运行过或已完成的所有游戏，以本程序的记录为准。",
        "排除成就模式曾執行過或已完成的所有遊戲，以本程式的記錄為準。",
        "도전 과제 모드가 실행된 적이 있거나 완료한 게임을 프로그램이 기억하는 범위에서 제외합니다.",
        "يستبعد كل لعبة عمل فيها وضع الإنجازات أو أنهاها، بقدر ما يتذكر البرنامج.",
        "हर वह गेम छोड़ता है जिसमें उपलब्धि मोड कभी चला या जिसे उसने पूरा किया, जहाँ तक प्रोग्राम को याद है।"),
    "trophy_secret": (
        "Show the text of hidden achievements", "Text versteckter Achievements zeigen", "Afficher le texte des succès cachés", "Mostrar el texto de los logros ocultos", "Mostra il testo degli achievement nascosti", "Mostrar o texto das conquistas ocultas", "Tekst van verborgen prestaties tonen", "Pokazuj tekst ukrytych osiągnięć", "Показывать текст скрытых достижений", "Показувати текст прихованих досягнень", "Gizli başarımların metnini göster", "隠し実績の説明を表示", "显示隐藏成就的说明", "顯示隱藏成就的說明", "숨겨진 과제의 설명 보기", "إظهار نص الإنجازات المخفية", "छिपी उपलब्धियों का विवरण दिखाएँ"),
    "trophy_zero": (
        "Count achievements at 0.0 %", "Achievements mit 0,0 % mitzählen", "Compter les succès à 0,0 %", "Contar los logros con 0,0 %", "Conta gli achievement allo 0,0 %", "Contar conquistas com 0,0 %", "Prestaties met 0,0 % meetellen", "Licz osiągnięcia z 0,0 %", "Учитывать достижения с 0,0 %", "Враховувати досягнення з 0,0 %", "%0,0 olan başarımları say", "0.0 % の実績も数える", "计入 0.0 % 的成就", "計入 0.0 % 的成就", "0.0 %인 과제도 세기", "احتساب الإنجازات عند 0.0 %", "0.0 % वाली उपलब्धियाँ भी गिनें"),
    "trophy_zero_hint": (
        "Steam also writes 0.0 % when an achievement is brand new or its numbers are broken.",
        "Steam schreibt auch dann 0,0 %, wenn ein Achievement brandneu ist oder seine Zahlen kaputt sind.",
        "Steam indique aussi 0,0 % quand un succès est tout nouveau ou que ses chiffres sont faux.",
        "Steam también pone 0,0 % cuando un logro es muy nuevo o sus cifras fallan.",
        "Steam scrive 0,0 % anche quando un achievement è nuovissimo o i suoi numeri sono sbagliati.",
        "A Steam também mostra 0,0 % quando a conquista é novíssima ou seus números estão errados.",
        "Steam schrijft ook 0,0 % als een prestatie gloednieuw is of de cijfers niet kloppen.",
        "Steam podaje 0,0 % także wtedy, gdy osiągnięcie jest całkiem nowe lub jego liczby są błędne.",
        "Steam пишет 0,0 % и тогда, когда достижение совсем новое или его данные сломаны.",
        "Steam пише 0,0 % і тоді, коли досягнення зовсім нове або його дані зламані.",
        "Steam, başarım yepyeni olduğunda veya sayıları bozuk olduğunda da %0,0 yazar.",
        "実績が追加されたばかりのときや数値が壊れているときも、Steam は 0.0 % と表示します。",
        "成就刚推出或数据有误时，Steam 也会显示 0.0 %。",
        "成就剛推出或數據有誤時，Steam 也會顯示 0.0 %。",
        "과제가 막 추가되었거나 수치가 잘못되었을 때도 Steam은 0.0 %로 표시합니다.",
        "يكتب Steam أيضًا 0.0 % عندما يكون الإنجاز جديدًا تمامًا أو أرقامه معطوبة.",
        "जब उपलब्धि बिल्कुल नई हो या उसके आँकड़े ख़राब हों, तब भी Steam 0.0 % लिखता है।"),
    "trophy_days": (
        "Read the percentages again after … days", "Prozente nach … Tagen neu lesen", "Relire les pourcentages après … jours", "Volver a leer los porcentajes tras … días", "Rileggi le percentuali dopo … giorni", "Ler as porcentagens de novo após … dias", "Percentages na … dagen opnieuw lezen", "Odczytaj procenty ponownie po … dniach", "Перечитывать проценты через … дн.", "Перечитувати відсотки через … дн.", "Yüzdeleri … gün sonra yeniden oku", "割合を … 日後に読み直す", "… 天后重新读取百分比", "… 天後重新讀取百分比", "…일 뒤 비율 다시 읽기", "إعادة قراءة النسب بعد … يومًا", "… दिन बाद प्रतिशत फिर पढ़ें"),
    "trophy_days_hint": (
        "In between only games with new achievements are asked about. That spares Steam and you a lot of waiting in a big library.",
        "Dazwischen wird nur nach Spielen mit neuen Achievements gefragt. Das erspart Steam und dir bei einer großen Bibliothek viel Wartezeit.",
        "Entre-temps, seuls les jeux avec de nouveaux succès sont demandés. Avec une grande bibliothèque, cela évite beaucoup d'attente.",
        "Entretanto solo se pregunta por juegos con logros nuevos. En una biblioteca grande eso ahorra mucha espera.",
        "Nel frattempo si chiede solo dei giochi con nuovi achievement. Con una libreria grande si risparmia molta attesa.",
        "Nesse meio-tempo só se pergunta por jogos com novas conquistas. Em uma biblioteca grande isso poupa muita espera.",
        "Ondertussen wordt alleen naar games met nieuwe prestaties gevraagd. Dat scheelt bij een grote bibliotheek veel wachten.",
        "W międzyczasie pytania dotyczą tylko gier z nowymi osiągnięciami. Przy dużej bibliotece oszczędza to sporo czekania.",
        "В промежутке запрашиваются только игры с новыми достижениями. При большой библиотеке это экономит много времени.",
        "У проміжку запитуються лише ігри з новими досягненнями. За великої бібліотеки це заощаджує багато часу.",
        "Arada yalnızca yeni başarımı olan oyunlar sorulur. Büyük bir kütüphanede bu çok bekleme kazandırır.",
        "その間は、新しい実績のあるゲームだけを問い合わせます。大きなライブラリでは待ち時間が大きく減ります。",
        "期间只查询有新成就的游戏。游戏库很大时可省去大量等待。",
        "期間只查詢有新成就的遊戲。遊戲庫很大時可省去大量等待。",
        "그 사이에는 새 과제가 있는 게임만 묻습니다. 라이브러리가 크면 기다리는 시간이 크게 줄어듭니다.",
        "في الأثناء يُسأل فقط عن الألعاب ذات الإنجازات الجديدة. يوفر ذلك انتظارًا طويلًا مع المكتبات الكبيرة.",
        "इस बीच सिर्फ़ नई उपलब्धियों वाले गेम पूछे जाते हैं। बड़ी लाइब्रेरी में इससे काफ़ी इंतज़ार बचता है।"),
    "trophy_most": (
        "Leave out games with more than … achievements", "Spiele mit mehr als … Achievements weglassen", "Écarter les jeux de plus de … succès", "Dejar fuera juegos con más de … logros", "Escludi i giochi con più di … achievement", "Deixar de fora jogos com mais de … conquistas", "Games met meer dan … prestaties weglaten", "Pomijaj gry z ponad … osiągnięciami", "Исключать игры, где больше … достижений", "Виключати ігри, де понад … досягнень", "…'den çok başarımı olan oyunları çıkar", "実績が … 個より多いゲームを除く", "排除成就超过 … 个的游戏", "排除成就超過 … 個的遊戲", "과제가 …개보다 많은 게임 제외", "استبعاد الألعاب ذات أكثر من … إنجاز", "… से ज़्यादा उपलब्धियों वाले गेम छोड़ें"),
    "trophy_most_hint": (
        "0 = no limit. Some games hand out thousands for nothing.",
        "0 = keine Grenze. Manche Spiele werfen Tausende davon für nichts hinterher.",
        "0 = pas de limite. Certains jeux en distribuent des milliers pour rien.",
        "0 = sin límite. Algunos juegos regalan miles por nada.",
        "0 = nessun limite. Alcuni giochi ne regalano migliaia per niente.",
        "0 = sem limite. Alguns jogos dão milhares por nada.",
        "0 = geen grens. Sommige games strooien er met duizenden mee.",
        "0 = bez limitu. Niektóre gry rozdają ich tysiące za nic.",
        "0 = без ограничения. Некоторые игры раздают их тысячами просто так.",
        "0 = без обмеження. Деякі ігри роздають їх тисячами просто так.",
        "0 = sınır yok. Bazı oyunlar binlercesini bedavaya dağıtır.",
        "0 = 制限なし。何もしなくても数千個もらえるゲームがあります。",
        "0 = 不限制。有些游戏会白送上千个成就。",
        "0 = 不限制。有些遊戲會白送上千個成就。",
        "0 = 제한 없음. 거저 수천 개를 주는 게임도 있습니다.",
        "0 = بلا حد. بعض الألعاب توزع الآلاف منها بلا مقابل.",
        "0 = कोई सीमा नहीं। कुछ गेम मुफ़्त में हज़ारों बाँटते हैं।"),
    "trophy_per_game": (
        "At most … of each game in the list", "Höchstens … je Spiel in der Liste", "Au plus … par jeu dans la liste", "Como máximo … por juego en la lista", "Al massimo … per gioco nell'elenco", "No máximo … por jogo na lista", "Hoogstens … per game in de lijst", "Najwyżej … z każdej gry na liście", "Не больше … на игру в списке", "Не більше … на гру в списку", "Listede oyun başına en çok …", "一覧は 1 ゲームにつき … 個まで", "列表中每个游戏最多 … 个", "清單中每款遊戲最多 … 個", "목록에 게임당 최대 …개", "… على الأكثر من كل لعبة في القائمة", "सूची में हर गेम की ज़्यादा से ज़्यादा …"),
    "trophy_per_game_hint": (
        "0 = the 50 rarest of each game. The sums always count all of them.",
        "0 = die 50 seltensten je Spiel. Die Summen zählen immer alle.",
        "0 = les 50 plus rares de chaque jeu. Les totaux les comptent toujours tous.",
        "0 = los 50 más raros de cada juego. Las sumas siempre los cuentan todos.",
        "0 = i 50 più rari di ogni gioco. Le somme li contano sempre tutti.",
        "0 = as 50 mais raras de cada jogo. As somas sempre contam todas.",
        "0 = de 50 zeldzaamste van elke game. De totalen tellen ze altijd allemaal.",
        "0 = 50 najrzadszych z każdej gry. Sumy zawsze liczą wszystkie.",
        "0 = 50 самых редких в каждой игре. Суммы всегда учитывают все.",
        "0 = 50 найрідкісніших у кожній грі. Суми завжди враховують усі.",
        "0 = her oyunun en nadir 50'si. Toplamlar her zaman hepsini sayar.",
        "0 = 各ゲームで最も珍しい 50 個。合計には常にすべてが入ります。",
        "0 = 每个游戏最稀有的 50 个。总数始终计入全部。",
        "0 = 每款遊戲最稀有的 50 個。總數一律計入全部。",
        "0 = 게임마다 가장 희귀한 50개. 합계는 항상 전부 셉니다.",
        "0 = أندر 50 من كل لعبة. المجاميع تحسبها كلها دائمًا.",
        "0 = हर गेम की 50 सबसे दुर्लभ। योग में हमेशा सभी गिनी जाती हैं।"),
    "trophy_skip": (
        "Leave out these games", "Diese Spiele weglassen", "Écarter ces jeux", "Dejar fuera estos juegos", "Escludi questi giochi", "Deixar de fora estes jogos", "Deze games weglaten", "Pomijaj te gry", "Исключить эти игры", "Виключити ці ігри", "Bu oyunları çıkar", "除くゲーム", "排除这些游戏", "排除這些遊戲", "제외할 게임", "استبعاد هذه الألعاب", "ये गेम छोड़ें"),
    "trophy_skip_hint": (
        "AppIDs with commas in between. They count neither in the list nor in the sums.",
        "AppIDs, mit Komma getrennt. Sie zählen weder in der Liste noch in den Summen.",
        "AppID séparés par des virgules. Ils ne comptent ni dans la liste ni dans les totaux.",
        "AppID separados por comas. No cuentan ni en la lista ni en las sumas.",
        "AppID separati da virgole. Non contano né nell'elenco né nelle somme.",
        "AppIDs separados por vírgulas. Não contam nem na lista nem nas somas.",
        "AppID's met komma's ertussen. Ze tellen niet mee in de lijst en de totalen.",
        "AppID oddzielone przecinkami. Nie liczą się ani na liście, ani w sumach.",
        "AppID через запятую. Они не учитываются ни в списке, ни в суммах.",
        "AppID через кому. Вони не враховуються ні в списку, ні в сумах.",
        "Virgülle ayrılmış AppID'ler. Ne listede ne de toplamlarda sayılırlar.",
        "AppID をコンマで区切ります。一覧にも合計にも入りません。",
        "AppID，用逗号分隔。既不计入列表也不计入总数。",
        "AppID，以逗號分隔。不計入清單，也不計入總數。",
        "쉼표로 구분한 AppID. 목록과 합계 모두에서 빠집니다.",
        "أرقام AppID مفصولة بفواصل. لا تُحسب في القائمة ولا في المجاميع.",
        "अल्पविराम से अलग AppID। ये न सूची में गिने जाते हैं, न योग में।"),
    "trophy_batch": (
        "Games per question to Steam", "Spiele je Anfrage an Steam", "Jeux par demande à Steam", "Juegos por consulta a Steam", "Giochi per richiesta a Steam", "Jogos por consulta à Steam", "Games per vraag aan Steam", "Gry na jedno zapytanie do Steam", "Игр на один запрос к Steam", "Ігор на один запит до Steam", "Steam'e sorgu başına oyun", "Steam への 1 回の問い合わせのゲーム数", "每次向 Steam 查询的游戏数", "每次向 Steam 查詢的遊戲數", "Steam에 한 번에 묻는 게임 수", "عدد الألعاب لكل استعلام إلى Steam", "Steam से हर सवाल में गेम"),
    "trophy_pause": (
        "Pause between two questions, seconds", "Pause zwischen zwei Anfragen, Sekunden", "Pause entre deux demandes, secondes", "Pausa entre dos consultas, segundos", "Pausa tra due richieste, secondi", "Pausa entre duas consultas, segundos", "Pauze tussen twee vragen, seconden", "Przerwa między zapytaniami, sekundy", "Пауза между запросами, секунды", "Пауза між запитами, секунди", "İki sorgu arası bekleme, saniye", "問い合わせの間隔（秒）", "两次查询的间隔（秒）", "兩次查詢的間隔（秒）", "질문 사이 간격(초)", "الفاصل بين استعلامين بالثواني", "दो सवालों के बीच विराम, सेकंड"),
    "trophy_show": (
        "Open the cabinet", "Schrank öffnen", "Ouvrir la vitrine", "Abrir la vitrina", "Apri la bacheca", "Abrir a estante", "Kast openen", "Otwórz gablotę", "Открыть витрину", "Відкрити вітрину", "Dolabı aç", "棚を開く", "打开奖杯柜", "開啟獎盃櫃", "진열장 열기", "فتح الخزانة", "अलमारी खोलें"),
    "trophy_look": (
        "Ask Steam now", "Jetzt bei Steam nachsehen", "Demander à Steam maintenant", "Preguntar a Steam ahora", "Chiedi ora a Steam", "Perguntar à Steam agora", "Nu aan Steam vragen", "Zapytaj Steam teraz", "Спросить Steam сейчас", "Запитати Steam зараз", "Şimdi Steam'e sor", "今すぐ Steam に問い合わせる", "立即查询 Steam", "立即查詢 Steam", "지금 Steam에 묻기", "اسأل Steam الآن", "अभी Steam से पूछें"),
    "trophy_stop": (
        "Stop reading", "Lesen anhalten", "Arrêter la lecture", "Detener la lectura", "Ferma la lettura", "Parar a leitura", "Stoppen met lezen", "Zatrzymaj odczyt", "Остановить чтение", "Зупинити читання", "Okumayı durdur", "読み込みを止める", "停止读取", "停止讀取", "읽기 중지", "إيقاف القراءة", "पढ़ना रोकें"),
    "trophy_show_rarest": (
        "Rarest achievements", "Seltenste Achievements", "Succès les plus rares", "Logros más raros", "Achievement più rari", "Conquistas mais raras", "Zeldzaamste prestaties", "Najrzadsze osiągnięcia", "Самые редкие достижения", "Найрідкісніші досягнення", "En nadir başarımlar", "最も珍しい実績", "最稀有的成就", "最稀有的成就", "가장 희귀한 과제", "أندر الإنجازات", "सबसे दुर्लभ उपलब्धियाँ"),
    "trophy_show_games": (
        "Games", "Spiele", "Jeux", "Juegos", "Giochi", "Jogos", "Games", "Gry", "Игры", "Ігри", "Oyunlar", "ゲーム", "游戏", "遊戲", "게임", "الألعاب", "गेम"),
    "trophy_show_news": (
        "Added lately", "Zuletzt dazugekommen", "Ajoutés récemment", "Añadidos últimamente", "Aggiunti di recente", "Adicionadas recentemente", "Onlangs toegevoegd", "Ostatnio dodane", "Недавно добавленные", "Нещодавно додані", "Son eklenenler", "最近増えたもの", "最近新增", "最近新增", "최근 추가됨", "أُضيفت مؤخرًا", "हाल में जुड़ीं"),
    "trophy_col_name": (
        "Achievement", "Achievement", "Succès", "Logro", "Achievement", "Conquista", "Prestatie", "Osiągnięcie", "Достижение", "Досягнення", "Başarım", "実績", "成就", "成就", "도전 과제", "الإنجاز", "उपलब्धि"),
    "trophy_col_percent": (
        "Players who have it", "Spieler, die es haben", "Joueurs qui l'ont", "Jugadores que lo tienen", "Giocatori che ce l'hanno", "Jogadores que têm", "Spelers die hem hebben", "Gracze, którzy je mają", "Игроков с ним", "Гравців із ним", "Sahip olan oyuncular", "持っているプレイヤー", "拥有的玩家", "擁有的玩家", "보유한 플레이어", "اللاعبون الذين يملكونه", "जिन खिलाड़ियों के पास है"),
    "trophy_col_text": (
        "What for", "Wofür", "Pour quoi", "Por qué", "Per cosa", "Pelo quê", "Waarvoor", "Za co", "За что", "За що", "Ne için", "条件", "获得条件", "取得條件", "조건", "السبب", "किसलिए"),
    "trophy_col_count": (
        "Unlocked", "Freigeschaltet", "Débloqués", "Desbloqueados", "Sbloccati", "Desbloqueadas", "Vrijgespeeld", "Odblokowane", "Открыто", "Відкрито", "Açılan", "解除済み", "已解锁", "已解鎖", "달성", "المفتوحة", "अनलॉक"),
    "trophy_col_points": (
        "Points", "Punkte", "Points", "Puntos", "Punti", "Pontos", "Punten", "Punkty", "Очки", "Очки", "Puan", "ポイント", "分数", "分數", "점수", "النقاط", "अंक"),
    "trophy_col_rare": (
        "Rare (up to 5 %)", "Selten (bis 5 %)", "Rares (jusqu'à 5 %)", "Raros (hasta 5 %)", "Rari (fino al 5 %)", "Raras (até 5 %)", "Zeldzaam (tot 5 %)", "Rzadkie (do 5 %)", "Редкие (до 5 %)", "Рідкісні (до 5 %)", "Nadir (en çok %5)", "珍しい（5 % まで）", "稀有（至多 5 %）", "稀有（至多 5 %）", "희귀(5 %까지)", "نادرة (حتى 5 %)", "दुर्लभ (5 % तक)"),
    "trophy_col_rarest": (
        "The rarest one", "Das seltenste", "Le plus rare", "El más raro", "Il più raro", "A mais rara", "De zeldzaamste", "Najrzadsze", "Самое редкое", "Найрідкісніше", "En nadiri", "最も珍しいもの", "最稀有的", "最稀有的", "가장 희귀한 것", "الأندر", "सबसे दुर्लभ"),
    "trophy_col_at": (
        "Seen on", "Gesehen am", "Vu le", "Visto el", "Visto il", "Vista em", "Gezien op", "Zauważone", "Замечено", "Помічено", "Görüldü", "確認日時", "发现时间", "發現時間", "확인한 때", "شوهد في", "देखा गया"),
    "trophy_reading": (
        "Steam is being asked …", "Steam wird gefragt …", "Steam est interrogé …", "Preguntando a Steam …", "Richiesta a Steam in corso …", "Perguntando à Steam …", "Steam wordt gevraagd …", "Trwa pytanie do Steam …", "Идёт запрос к Steam …", "Триває запит до Steam …", "Steam'e soruluyor …", "Steam に問い合わせ中 …", "正在查询 Steam …", "正在查詢 Steam …", "Steam에 묻는 중 …", "جارٍ سؤال Steam …", "Steam से पूछा जा रहा है …"),
    "trophy_progress": (
        "Steam is being asked: {done} of {total} games", "Steam wird gefragt: {done} von {total} Spielen", "Steam est interrogé : {done} jeux sur {total}", "Preguntando a Steam: {done} de {total} juegos", "Richiesta a Steam: {done} giochi su {total}", "Perguntando à Steam: {done} de {total} jogos", "Steam wordt gevraagd: {done} van {total} games", "Pytanie do Steam: {done} z {total} gier", "Запрос к Steam: {done} из {total} игр", "Запит до Steam: {done} з {total} ігор", "Steam'e soruluyor: {total} oyundan {done}", "Steam に問い合わせ中：{total} 本中 {done} 本", "正在查询 Steam：{done} / {total} 个游戏", "正在查詢 Steam：{done} / {total} 款遊戲", "Steam에 묻는 중: 게임 {total}개 중 {done}개", "جارٍ سؤال Steam: {done} من {total} لعبة", "Steam से पूछा जा रहा है: {total} में से {done} गेम"),
    "trophy_at": (
        "As of {time}.", "Stand: {time}.", "État au {time}.", "Datos del {time}.", "Dati del {time}.", "Dados de {time}.", "Stand van {time}.", "Stan na {time}.", "Данные от {time}.", "Дані від {time}.", "Durum: {time}.", "{time} 時点。", "数据时间：{time}。", "資料時間：{time}。", "기준: {time}.", "حتى {time}.", "{time} तक।"),
    "trophy_never": (
        "Steam has not been asked yet.", "Steam wurde noch nicht gefragt.", "Steam n'a pas encore été interrogé.", "Aún no se ha preguntado a Steam.", "Steam non è ancora stato interrogato.", "A Steam ainda não foi consultada.", "Steam is nog niet gevraagd.", "Steam nie został jeszcze zapytany.", "Steam ещё не спрашивали.", "Steam ще не запитували.", "Steam'e henüz sorulmadı.", "Steam にはまだ問い合わせていません。", "尚未查询 Steam。", "尚未查詢 Steam。", "아직 Steam에 묻지 않았습니다.", "لم يُسأل Steam بعد.", "Steam से अभी नहीं पूछा गया।"),
    "trophy_sum": (
        "Achievements: {n} · points: {points} · games: {games} · of them at 100 %: {perfect}", "Achievements: {n} · Punkte: {points} · Spiele: {games} · davon auf 100 %: {perfect}", "Succès : {n} · points : {points} · jeux : {games} · dont à 100 % : {perfect}", "Logros: {n} · puntos: {points} · juegos: {games} · al 100 %: {perfect}", "Achievement: {n} · punti: {points} · giochi: {games} · al 100 %: {perfect}", "Conquistas: {n} · pontos: {points} · jogos: {games} · em 100 %: {perfect}", "Prestaties: {n} · punten: {points} · games: {games} · waarvan op 100 %: {perfect}", "Osiągnięcia: {n} · punkty: {points} · gry: {games} · w tym na 100 %: {perfect}", "Достижения: {n} · очки: {points} · игры: {games} · из них на 100 %: {perfect}", "Досягнення: {n} · очки: {points} · ігри: {games} · з них на 100 %: {perfect}", "Başarım: {n} · puan: {points} · oyun: {games} · %100 olan: {perfect}", "実績：{n} · ポイント：{points} · ゲーム：{games} · うち 100 %：{perfect}", "成就：{n} · 分数：{points} · 游戏：{games} · 其中 100 %：{perfect}", "成就：{n} · 分數：{points} · 遊戲：{games} · 其中 100 %：{perfect}", "도전 과제: {n} · 점수: {points} · 게임: {games} · 그중 100 %: {perfect}", "الإنجازات: {n} · النقاط: {points} · الألعاب: {games} · منها عند 100 %: {perfect}", "उपलब्धियाँ: {n} · अंक: {points} · गेम: {games} · इनमें 100 % पर: {perfect}"),
    "trophy_step_first": (
        "up to {b}", "bis {b}", "jusqu'à {b}", "hasta {b}", "fino a {b}", "até {b}", "tot {b}", "do {b}", "до {b}", "до {b}", "en çok {b}", "{b} まで", "至多 {b}", "至多 {b}", "{b}까지", "حتى {b}", "{b} तक"),
    "trophy_step": (
        "{a} to {b}", "{a} bis {b}", "{a} à {b}", "{a} a {b}", "da {a} a {b}", "{a} a {b}", "{a} tot {b}", "{a} do {b}", "{a} до {b}", "{a} до {b}", "{a} – {b}", "{a} ～ {b}", "{a} 至 {b}", "{a} 至 {b}", "{a}~{b}", "من {a} إلى {b}", "{a} से {b}"),
    "trophy_left_out": (
        "Games left out by the options: {n}", "Durch die Optionen weggelassene Spiele: {n}", "Jeux écartés par les options : {n}", "Juegos excluidos por las opciones: {n}", "Giochi esclusi dalle opzioni: {n}", "Jogos deixados de fora pelas opções: {n}", "Games weggelaten door de opties: {n}", "Gry pominięte przez opcje: {n}", "Игр исключено настройками: {n}", "Ігор виключено налаштуваннями: {n}", "Seçeneklerin çıkardığı oyunlar: {n}", "オプションで除いたゲーム：{n}", "被选项排除的游戏：{n}", "被選項排除的遊戲：{n}", "옵션으로 제외된 게임: {n}", "ألعاب استبعدتها الخيارات: {n}", "विकल्पों से छोड़े गए गेम: {n}"),
    "trophy_new": (
        "{name} in {game}: {percent} of the players have it", "{name} in {game}: {percent} der Spieler haben es", "{name} dans {game} : {percent} des joueurs l'ont", "{name} en {game}: lo tiene el {percent} de los jugadores", "{name} in {game}: ce l'ha il {percent} dei giocatori", "{name} em {game}: {percent} dos jogadores têm", "{name} in {game}: {percent} van de spelers heeft hem", "{name} w {game}: ma je {percent} graczy", "{name} в {game}: есть у {percent} игроков", "{name} у {game}: має {percent} гравців", "{game} içinde {name}: oyuncuların {percent} kadarında var", "{game} の {name}：プレイヤーの {percent} が所持", "{game} 的 {name}：{percent} 的玩家拥有", "{game} 的 {name}：{percent} 的玩家擁有", "{game}의 {name}: 플레이어의 {percent}가 보유", "{name} في {game}: يملكه {percent} من اللاعبين", "{game} में {name}: {percent} खिलाड़ियों के पास है"),
    "trophy_more": (
        "and {n} more", "und {n} weitere", "et {n} autres", "y {n} más", "e altri {n}", "e mais {n}", "en nog {n}", "i jeszcze {n}", "и ещё {n}", "і ще {n}", "ve {n} tane daha", "ほか {n} 個", "以及另外 {n} 个", "以及另外 {n} 個", "외 {n}개", "و{n} أخرى", "और {n} और"),
    "trophy_plain": (
        "New rare achievements: {n}", "Neue seltene Achievements: {n}", "Nouveaux succès rares : {n}", "Nuevos logros raros: {n}", "Nuovi achievement rari: {n}", "Novas conquistas raras: {n}", "Nieuwe zeldzame prestaties: {n}", "Nowe rzadkie osiągnięcia: {n}", "Новые редкие достижения: {n}", "Нові рідкісні досягнення: {n}", "Yeni nadir başarımlar: {n}", "新しい珍しい実績：{n}", "新的稀有成就：{n}", "新的稀有成就：{n}", "새 희귀 도전 과제: {n}", "إنجازات نادرة جديدة: {n}", "नई दुर्लभ उपलब्धियाँ: {n}"),
    "trophy_log": (
        "games asked about: {games} · achievements in the cabinet: {n}", "abgefragte Spiele: {games} · Achievements im Schrank: {n}", "jeux demandés : {games} · succès dans la vitrine : {n}", "juegos consultados: {games} · logros en la vitrina: {n}", "giochi richiesti: {games} · achievement in bacheca: {n}", "jogos consultados: {games} · conquistas na estante: {n}", "opgevraagde games: {games} · prestaties in de kast: {n}", "sprawdzone gry: {games} · osiągnięcia w gablocie: {n}", "запрошено игр: {games} · достижений в витрине: {n}", "запитано ігор: {games} · досягнень у вітрині: {n}", "sorulan oyun: {games} · dolaptaki başarım: {n}", "問い合わせたゲーム：{games} · 棚の実績：{n}", "查询的游戏：{games} · 柜中成就：{n}", "查詢的遊戲：{games} · 櫃中成就：{n}", "물어본 게임: {games} · 진열장의 과제: {n}", "الألعاب المسؤول عنها: {games} · الإنجازات في الخزانة: {n}", "पूछे गए गेम: {games} · अलमारी में उपलब्धियाँ: {n}"),
    "trophy_hidden": (
        "Hidden achievement", "Verstecktes Achievement", "Succès caché", "Logro oculto", "Achievement nascosto", "Conquista oculta", "Verborgen prestatie", "Ukryte osiągnięcie", "Скрытое достижение", "Приховане досягнення", "Gizli başarım", "隠し実績", "隐藏成就", "隱藏成就", "숨겨진 도전 과제", "إنجاز مخفي", "छिपी उपलब्धि"),
    "trophy_empty": (
        "Nothing in here yet.", "Hier steht noch nichts.", "Rien ici pour l'instant.", "Aquí aún no hay nada.", "Qui non c'è ancora nulla.", "Ainda não há nada aqui.", "Hier staat nog niets.", "Nic tu jeszcze nie ma.", "Здесь пока пусто.", "Тут поки порожньо.", "Burada henüz bir şey yok.", "まだ何もありません。", "这里还没有内容。", "這裡還沒有內容。", "아직 아무것도 없습니다.", "لا شيء هنا بعد.", "यहाँ अभी कुछ नहीं है।"),
    "trophy_err_games": (
        "The library has not been loaded yet.", "Die Bibliothek ist noch nicht geladen.", "La bibliothèque n'est pas encore chargée.", "La biblioteca aún no está cargada.", "La libreria non è ancora caricata.", "A biblioteca ainda não foi carregada.", "De bibliotheek is nog niet geladen.", "Biblioteka nie jest jeszcze wczytana.", "Библиотека ещё не загружена.", "Бібліотеку ще не завантажено.", "Kütüphane henüz yüklenmedi.", "ライブラリがまだ読み込まれていません。", "游戏库尚未加载。", "遊戲庫尚未載入。", "라이브러리를 아직 불러오지 않았습니다.", "لم تُحمَّل المكتبة بعد.", "लाइब्रेरी अभी लोड नहीं हुई।"),
    "trophy_err_limit": (
        "Steam has had enough questions for now. It can go on in 15 minutes.", "Steam hat für den Moment genug Fragen. In 15 Minuten geht es weiter.", "Steam a reçu assez de demandes pour l'instant. Reprise possible dans 15 minutes.", "Steam ya tiene bastantes consultas por ahora. Se puede seguir en 15 minutos.", "Steam ha avuto abbastanza richieste per ora. Si può continuare tra 15 minuti.", "A Steam já recebeu consultas demais por enquanto. Dá para continuar em 15 minutos.", "Steam heeft even genoeg vragen gehad. Over 15 minuten kan het verder.", "Steam ma na razie dość zapytań. Dalej można za 15 minut.", "Steam пока получил достаточно запросов. Продолжить можно через 15 минут.", "Steam поки отримав достатньо запитів. Продовжити можна за 15 хвилин.", "Steam'e şimdilik yeterince soruldu. 15 dakika sonra devam edilebilir.", "Steam への問い合わせが多すぎました。15 分後に続けられます。", "Steam 暂时收到了太多查询。15 分钟后可以继续。", "Steam 暫時收到太多查詢。15 分鐘後可以繼續。", "지금은 Steam에 너무 많이 물었습니다. 15분 뒤에 계속할 수 있습니다.", "تلقى Steam ما يكفي من الاستعلامات الآن. يمكن المتابعة بعد 15 دقيقة.", "Steam से फ़िलहाल काफ़ी सवाल हो चुके। 15 मिनट बाद आगे बढ़ सकते हैं।"),
    "trophy_err_changed": (
        "Steam answers, but no longer says how rare the achievements are.", "Steam antwortet, sagt aber nicht mehr, wie selten die Achievements sind.", "Steam répond, mais n'indique plus la rareté des succès.", "Steam responde, pero ya no dice lo raros que son los logros.", "Steam risponde, ma non dice più quanto sono rari gli achievement.", "A Steam responde, mas não diz mais quão raras são as conquistas.", "Steam antwoordt, maar zegt niet meer hoe zeldzaam de prestaties zijn.", "Steam odpowiada, ale nie podaje już rzadkości osiągnięć.", "Steam отвечает, но больше не сообщает редкость достижений.", "Steam відповідає, але більше не повідомляє рідкісність досягнень.", "Steam yanıt veriyor ama başarımların ne kadar nadir olduğunu artık söylemiyor.", "Steam は応答しますが、実績の珍しさを返さなくなりました。", "Steam 有回应，但不再提供成就的稀有度。", "Steam 有回應，但不再提供成就的稀有度。", "Steam이 응답하지만 과제의 희귀도를 더는 알려 주지 않습니다.", "يجيب Steam لكنه لم يعد يذكر مدى ندرة الإنجازات.", "Steam जवाब देता है, पर अब यह नहीं बताता कि उपलब्धियाँ कितनी दुर्लभ हैं।"),
    "trophy_err_private": (
        "Steam shows no achievements. Set \"Game details\" to Public in your Steam privacy settings.", "Steam zeigt keine Achievements. Stell \"Spieldetails\" in deinen Steam-Privatsphäre-Einstellungen auf öffentlich.", "Steam n'affiche aucun succès. Rends les « Détails du jeu » publics dans tes paramètres de confidentialité Steam.", "Steam no muestra logros. Pon «Detalles de los juegos» en público en la privacidad de Steam.", "Steam non mostra achievement. Imposta «Dettagli di gioco» su pubblico nella privacy di Steam.", "A Steam não mostra conquistas. Deixe \"Detalhes dos jogos\" como público na privacidade da Steam.", "Steam toont geen prestaties. Zet \"Gamedetails\" op openbaar in je Steam-privacyinstellingen.", "Steam nie pokazuje osiągnięć. Ustaw \"Szczegóły gier\" jako publiczne w ustawieniach prywatności Steam.", "Steam не показывает достижений. Сделайте «Доступ к игровой информации» открытым в настройках приватности Steam.", "Steam не показує досягнень. Зробіть «Подробиці гри» загальнодоступними в налаштуваннях приватності Steam.", "Steam başarım göstermiyor. Steam gizlilik ayarlarında \"Oyun ayrıntıları\"nı herkese açık yap.", "Steam が実績を表示しません。Steam のプライバシー設定で「ゲームの詳細」を公開にしてください。", "Steam 未显示成就。请在 Steam 隐私设置中将“游戏详情”设为公开。", "Steam 未顯示成就。請在 Steam 隱私設定中將「遊戲詳情」設為公開。", "Steam이 과제를 보여 주지 않습니다. Steam 개인정보 설정에서 '게임 세부 정보'를 공개로 바꾸세요.", "لا يعرض Steam أي إنجازات. اجعل \"تفاصيل اللعبة\" عامة في إعدادات خصوصية Steam.", "Steam कोई उपलब्धि नहीं दिखाता। Steam की गोपनीयता सेटिंग में \"गेम विवरण\" को सार्वजनिक करें।"),
    "ph_trophies": (
        "Trophy cabinet on phones", "Trophäenschrank auf Handys", "Vitrine à trophées sur téléphones", "Vitrina de trofeos en móviles", "Bacheca dei trofei sui telefoni", "Estante de troféus nos celulares", "Prijzenkast op telefoons", "Gablota z trofeami na telefonach", "Витрина трофеев на телефонах", "Вітрина трофеїв на телефонах", "Telefonlarda kupa dolabı", "スマホでのトロフィー棚", "手机上的奖杯柜", "手機上的獎盃櫃", "휴대폰의 트로피 진열장", "خزانة الجوائز على الهواتف", "फ़ोन पर ट्रॉफ़ी अलमारी"),
    "ph_trophies_hint": (
        "The phone gets the names of your rarest achievements with their games, the points and the sums. Hidden games stay out.",
        "Das Handy bekommt die Namen deiner seltensten Achievements samt Spiel, die Punkte und die Summen. Ausgeblendete Spiele bleiben draußen.",
        "Le téléphone reçoit les noms de tes succès les plus rares avec leur jeu, les points et les totaux. Les jeux masqués restent exclus.",
        "El móvil recibe los nombres de tus logros más raros con su juego, los puntos y las sumas. Los juegos ocultos quedan fuera.",
        "Il telefono riceve i nomi dei tuoi achievement più rari con il gioco, i punti e le somme. I giochi nascosti restano fuori.",
        "O celular recebe os nomes das suas conquistas mais raras com o jogo, os pontos e as somas. Jogos ocultos ficam de fora.",
        "De telefoon krijgt de namen van je zeldzaamste prestaties met hun game, de punten en de totalen. Verborgen games blijven erbuiten.",
        "Telefon otrzymuje nazwy najrzadszych osiągnięć wraz z grą, punkty i sumy. Ukryte gry są pomijane.",
        "Телефон получает названия самых редких достижений с играми, очки и суммы. Скрытые игры не передаются.",
        "Телефон отримує назви найрідкісніших досягнень з іграми, очки й суми. Приховані ігри не передаються.",
        "Telefon en nadir başarımlarının adlarını oyunlarıyla, puanları ve toplamları alır. Gizlenen oyunlar dışarıda kalır.",
        "スマホには、最も珍しい実績の名前とゲーム、ポイント、合計が届きます。非表示のゲームは含まれません。",
        "手机会收到你最稀有成就的名称及其游戏、分数和总数。隐藏的游戏不会包含在内。",
        "手機會收到你最稀有成就的名稱及其遊戲、分數和總數。隱藏的遊戲不會包含在內。",
        "휴대폰은 가장 희귀한 과제의 이름과 게임, 점수, 합계를 받습니다. 숨긴 게임은 빠집니다.",
        "يتلقى الهاتف أسماء أندر إنجازاتك مع ألعابها والنقاط والمجاميع. تبقى الألعاب المخفية خارجها.",
        "फ़ोन को आपकी सबसे दुर्लभ उपलब्धियों के नाम गेम के साथ, अंक और योग मिलते हैं। छिपाए गए गेम बाहर रहते हैं।"),
    "ph_no_trophies": (
        "This phone may not see the trophy cabinet.", "Dieses Handy darf den Trophäenschrank nicht sehen.", "Ce téléphone ne peut pas voir la vitrine à trophées.", "Este móvil no puede ver la vitrina de trofeos.", "Questo telefono non può vedere la bacheca dei trofei.", "Este celular não pode ver a estante de troféus.", "Deze telefoon mag de prijzenkast niet zien.", "Ten telefon nie może widzieć gabloty z trofeami.", "Этому телефону нельзя видеть витрину трофеев.", "Цьому телефону не можна бачити вітрину трофеїв.", "Bu telefon kupa dolabını göremez.", "このスマホはトロフィー棚を見られません。", "这部手机不能查看奖杯柜。", "這支手機不能查看獎盃櫃。", "이 휴대폰은 트로피 진열장을 볼 수 없습니다.", "لا يجوز لهذا الهاتف رؤية خزانة الجوائز.", "यह फ़ोन ट्रॉफ़ी अलमारी नहीं देख सकता।"),
    "sc_p_trophies": (
        "How rare your achievements are", "Wie selten deine Achievements sind", "La rareté de vos succès", "Lo raros que son tus logros", "Quanto sono rari i tuoi achievement", "Quão raras são suas conquistas", "Hoe zeldzaam je prestaties zijn", "Jak rzadkie są Twoje osiągnięcia", "Насколько редки ваши достижения", "Наскільки рідкісні ваші досягнення", "Başarımlarınızın nadirliği", "実績の珍しさ", "您的成就有多稀有", "您的成就有多稀有", "내 도전 과제의 희귀도", "مدى ندرة إنجازاتك", "आपकी उपलब्धियाँ कितनी दुर्लभ हैं"),
}
TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
