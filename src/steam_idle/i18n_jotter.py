"""Texts about the own notes for each game (v3.5.5), in all 17 languages.

One row per key, in the order of ``LANGS``. The states of a game are those of the pile of shame and are not said twice.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "jot_title": (
        "Game notes", "Merkzettel", "Notes de jeu", "Notas de juegos", "Note sui giochi", "Notas dos jogos", "Gamenotities", "Notatki o grach", "Заметки об играх", "Нотатки про ігри", "Oyun notları", "ゲームメモ",
        "游戏笔记", "遊戲筆記", "게임 메모", "ملاحظات الألعاب", "गेम नोट्स"),
    "jot_hint": (
        "Write down where you stopped, rate the game and say whether you are done with it. The notes stay in this program's folder and are never sent to Steam.",
        "Schreib auf, wo du aufgehört hast, gib dem Spiel eine Note und sag, ob du damit fertig bist. Die Notizen bleiben im Ordner dieses Programms und gehen nie an Steam.",
        "Note où tu t'es arrêté, donne une note au jeu et dis si tu l'as fini. Les notes restent dans le dossier de ce programme et ne sont jamais envoyées à Steam.",
        "Apunta dónde lo dejaste, puntúa el juego y di si ya lo has terminado. Las notas se quedan en la carpeta de este programa y nunca se envían a Steam.",
        "Annota dove ti sei fermato, dai un voto al gioco e di' se l'hai finito. Le note restano nella cartella di questo programma e non vengono mai inviate a Steam.",
        "Anote onde você parou, dê uma nota ao jogo e diga se já terminou. As notas ficam na pasta deste programa e nunca são enviadas à Steam.",
        "Schrijf op waar je gestopt bent, geef de game een cijfer en zeg of je ermee klaar bent. De notities blijven in de map van dit programma en gaan nooit naar Steam.",
        "Zapisz, gdzie skończyłeś, oceń grę i powiedz, czy masz ją za sobą. Notatki zostają w folderze tego programu i nigdy nie trafiają do Steam.",
        "Запиши, где ты остановился, поставь игре оценку и отметь, закончил ли её. Заметки остаются в папке этой программы и никогда не отправляются в Steam.",
        "Запиши, де ти зупинився, постав грі оцінку й познач, чи ти її завершив. Нотатки залишаються в папці цієї програми й ніколи не надсилаються до Steam.",
        "Nerede kaldığını yaz, oyuna puan ver ve bitirip bitirmediğini belirt. Notlar bu programın klasöründe kalır ve asla Steam'e gönderilmez.",
        "どこまで進めたかを書き、ゲームを評価し、もう終わったかどうかを記録できます。メモはこのプログラムのフォルダーに残り、Steam に送られることはありません。",
        "记下你玩到哪里，给游戏打分，并标明是否已经玩完。笔记只保存在本程序的文件夹里，绝不会发送给 Steam。",
        "記下你玩到哪裡，為遊戲評分，並標明是否已經玩完。筆記只保存在本程式的資料夾裡，絕不會傳送給 Steam。",
        "어디까지 했는지 적고, 게임에 점수를 주고, 다 끝냈는지 표시하세요. 메모는 이 프로그램의 폴더에만 남고 Steam으로 보내지 않습니다.",
        "اكتب أين توقفت، وقيّم اللعبة، وحدّد إن كنت قد انتهيت منها. تبقى الملاحظات في مجلد هذا البرنامج ولا تُرسل إلى Steam أبدًا.",
        "लिखें कि आप कहाँ रुके थे, गेम को रेटिंग दें और बताएँ कि वह पूरा हुआ या नहीं। नोट्स इसी प्रोग्राम के फ़ोल्डर में रहते हैं और Steam को कभी नहीं भेजे जाते।"),
    "jot_open": (
        "Note and rating …", "Notiz und Note …", "Note et évaluation …", "Nota y puntuación …", "Nota e voto …", "Nota e avaliação …", "Notitie en cijfer …", "Notatka i ocena …", "Заметка и оценка …", "Нотатка й оцінка …", "Not ve puan …", "メモと評価 …",
        "笔记和评分 …", "筆記和評分 …", "메모와 평점 …", "ملاحظة وتقييم …", "नोट और रेटिंग …"),
    "jot_empty": (
        "No notes yet. Choose \"All\", pick a game and write the first one.", "Noch keine Notizen. Wähle „Alle“, such dir ein Spiel aus und schreib die erste.",
        "Pas encore de notes. Choisis « Tous », prends un jeu et écris la première.", "Aún no hay notas. Elige «Todos», escoge un juego y escribe la primera.",
        "Ancora nessuna nota. Scegli \"Tutti\", prendi un gioco e scrivi la prima.", "Ainda não há notas. Escolha \"Todos\", pegue um jogo e escreva a primeira.",
        "Nog geen notities. Kies \"Alle\", pak een game en schrijf de eerste.", "Nie ma jeszcze notatek. Wybierz „Wszystkie”, wskaż grę i napisz pierwszą.",
        "Заметок пока нет. Выбери «Все», найди игру и напиши первую.", "Нотаток ще немає. Вибери «Усі», знайди гру й напиши першу.",
        "Henüz not yok. \"Tümü\" seç, bir oyun bul ve ilkini yaz.", "まだメモはありません。「すべて」を選び、ゲームを選んで最初のメモを書いてください。",
        "还没有笔记。选择“全部”，挑一款游戏写下第一条。", "還沒有筆記。選擇「全部」，挑一款遊戲寫下第一則。", "아직 메모가 없습니다. '전체'를 선택하고 게임을 골라 첫 메모를 써 보세요.",
        "لا توجد ملاحظات بعد. اختر «الكل»، ثم لعبة، واكتب أول ملاحظة.", "अभी कोई नोट नहीं है। \"सभी\" चुनें, कोई गेम लें और पहला नोट लिखें।"),
    "jot_sum": (
        "Games with a note: {n}", "Spiele mit Notiz: {n}", "Jeux avec une note : {n}", "Juegos con nota: {n}", "Giochi con una nota: {n}", "Jogos com nota: {n}", "Games met een notitie: {n}", "Gry z notatką: {n}",
        "Игр с заметкой: {n}", "Ігор із нотаткою: {n}", "Notu olan oyunlar: {n}", "メモのあるゲーム: {n}", "有笔记的游戏：{n}", "有筆記的遊戲：{n}", "메모가 있는 게임: {n}", "ألعاب لها ملاحظة: {n}", "नोट वाले गेम: {n}"),
    "jot_sum_rated": (
        "rated: {n}, on average {rating}", "benotet: {n}, im Schnitt {rating}", "évalués : {n}, en moyenne {rating}", "puntuados: {n}, de media {rating}", "votati: {n}, in media {rating}", "avaliados: {n}, em média {rating}",
        "beoordeeld: {n}, gemiddeld {rating}", "ocenione: {n}, średnio {rating}", "с оценкой: {n}, в среднем {rating}", "з оцінкою: {n}, у середньому {rating}", "puanlanan: {n}, ortalama {rating}", "評価済み: {n}、平均 {rating}",
        "已评分：{n}，平均 {rating}", "已評分：{n}，平均 {rating}", "평점 준 게임: {n}, 평균 {rating}", "المُقيَّمة: {n}، بمتوسط {rating}", "रेट किए गए: {n}, औसत {rating}"),
    "jot_say_start": (
        "{name}: you left yourself a note about this game.", "{name}: Du hast dir zu diesem Spiel etwas notiert.", "{name} : tu t'es laissé une note sur ce jeu.", "{name}: te dejaste una nota sobre este juego.",
        "{name}: ti sei lasciato una nota su questo gioco.", "{name}: você deixou uma nota sobre este jogo.", "{name}: je hebt een notitie bij deze game achtergelaten.", "{name}: masz notatkę o tej grze.",
        "{name}: у тебя есть заметка об этой игре.", "{name}: у тебе є нотатка про цю гру.", "{name}: bu oyun için kendine bir not bırakmıştın.", "{name}: このゲームのメモがあります。",
        "{name}：你给这款游戏留过笔记。", "{name}：你為這款遊戲留過筆記。", "{name}: 이 게임에 남겨 둔 메모가 있습니다.", "{name}: لقد تركت لنفسك ملاحظة عن هذه اللعبة.", "{name}: आपने इस गेम के लिए एक नोट छोड़ा था।"),
    "jot_say_stop": (
        "You played {name} for {time}. Where did you stop? Write it down before you forget.", "Du hast {name} {time} lang gespielt. Wo hast du aufgehört? Schreib es auf, bevor du es vergisst.",
        "Tu as joué à {name} pendant {time}. Où t'es-tu arrêté ? Note-le avant d'oublier.", "Has jugado a {name} durante {time}. ¿Dónde lo dejaste? Apúntalo antes de olvidarlo.",
        "Hai giocato a {name} per {time}. Dove ti sei fermato? Annotalo prima di dimenticarlo.", "Você jogou {name} por {time}. Onde parou? Anote antes que esqueça.",
        "Je hebt {time} {name} gespeeld. Waar ben je gestopt? Schrijf het op voor je het vergeet.", "Czas gry w {name}: {time}. Gdzie skończyłeś? Zapisz to, zanim zapomnisz.",
        "Время в {name}: {time}. Где ты остановился? Запиши, пока не забыл.", "Час у {name}: {time}. Де ти зупинився? Запиши, поки не забув.",
        "{name} oyununu {time} oynadın. Nerede kaldın? Unutmadan yaz.", "{name} を {time} 遊びました。どこまで進みましたか？忘れないうちに書いておきましょう。",
        "你玩了 {name} {time}。玩到哪里了？趁还没忘，记下来吧。", "你玩了 {name} {time}。玩到哪裡了？趁還沒忘，記下來吧。", "{name}을(를) {time} 동안 했습니다. 어디까지 했나요? 잊기 전에 적어 두세요.",
        "لعبت {name} لمدة {time}. أين توقفت؟ اكتب ذلك قبل أن تنسى.", "आपने {name} {time} तक खेला। कहाँ रुके? भूलने से पहले लिख लें।"),
    "jot_plain": (
        "There is something about your game notes.", "Es gibt etwas zu deinem Merkzettel.", "Il y a du nouveau pour tes notes de jeu.", "Hay algo sobre tus notas de juegos.", "C'è qualcosa per le tue note sui giochi.",
        "Há algo sobre suas notas dos jogos.", "Er is iets over je gamenotities.", "Jest coś w sprawie twoich notatek o grach.", "Есть кое-что по твоим заметкам об играх.", "Є дещо щодо твоїх нотаток про ігри.",
        "Oyun notlarınla ilgili bir şey var.", "ゲームメモについてお知らせがあります。", "你的游戏笔记有提醒。", "你的遊戲筆記有提醒。", "게임 메모에 관한 알림이 있습니다.", "هناك ما يخص ملاحظات ألعابك.", "आपके गेम नोट्स के बारे में कुछ है।"),
    "jot_changed": (
        "This note was changed somewhere else in the meantime. Open it again so nothing gets lost.", "Diese Notiz wurde inzwischen woanders geändert. Öffne sie noch einmal, damit nichts verloren geht.",
        "Cette note a été modifiée ailleurs entre-temps. Rouvre-la pour ne rien perdre.", "Esta nota se ha cambiado en otro sitio mientras tanto. Ábrela de nuevo para no perder nada.",
        "Nel frattempo questa nota è stata modificata altrove. Riaprila per non perdere nulla.", "Esta nota foi alterada em outro lugar nesse meio-tempo. Abra-a de novo para não perder nada.",
        "Deze notitie is intussen ergens anders gewijzigd. Open haar opnieuw, zodat er niets verloren gaat.", "Ta notatka została w międzyczasie zmieniona gdzie indziej. Otwórz ją ponownie, żeby nic nie przepadło.",
        "Эту заметку тем временем изменили в другом месте. Открой её ещё раз, чтобы ничего не потерять.", "Цю нотатку тим часом змінили деінде. Відкрий її ще раз, щоб нічого не втратити.",
        "Bu not bu arada başka bir yerde değiştirildi. Bir şey kaybolmasın diye yeniden aç.", "このメモはその間に別の場所で変更されました。内容を失わないよう、もう一度開いてください。",
        "这条笔记刚才在别处被修改过。请重新打开，以免丢失内容。", "這則筆記剛才在別處被修改過。請重新開啟，以免遺失內容。", "그사이 다른 곳에서 이 메모가 바뀌었습니다. 내용이 사라지지 않도록 다시 열어 주세요.",
        "عُدّلت هذه الملاحظة في مكان آخر في هذه الأثناء. افتحها من جديد كي لا يضيع شيء.", "इस बीच यह नोट कहीं और बदल दिया गया। इसे दोबारा खोलें ताकि कुछ खो न जाए।"),
    "jot_no_watch": (
        "On this system Steam does not say which game is running, so there are no reminders. The notes work all the same.", "Auf diesem System verrät Steam nicht, welches Spiel läuft, deshalb gibt es keine Erinnerungen. Die Notizen gehen trotzdem.",
        "Sur ce système, Steam ne dit pas quel jeu tourne, il n'y a donc pas de rappels. Les notes fonctionnent quand même.", "En este sistema Steam no dice qué juego está en marcha, así que no hay recordatorios. Las notas funcionan igualmente.",
        "Su questo sistema Steam non dice quale gioco è in esecuzione, quindi non ci sono promemoria. Le note funzionano comunque.", "Neste sistema a Steam não informa qual jogo está rodando, por isso não há lembretes. As notas funcionam mesmo assim.",
        "Op dit systeem zegt Steam niet welke game draait, dus er zijn geen herinneringen. De notities werken wel.", "W tym systemie Steam nie podaje, która gra działa, więc nie ma przypomnień. Notatki działają mimo to.",
        "В этой системе Steam не сообщает, какая игра запущена, поэтому напоминаний нет. Заметки всё равно работают.", "У цій системі Steam не повідомляє, яка гра запущена, тому нагадувань немає. Нотатки однаково працюють.",
        "Bu sistemde Steam hangi oyunun çalıştığını söylemez, bu yüzden hatırlatma yoktur. Notlar yine de çalışır.", "このシステムでは、どのゲームが動いているかを Steam が知らせないため、お知らせはありません。メモは使えます。",
        "在此系统上，Steam 不会告知正在运行哪款游戏，因此没有提醒。笔记功能照常可用。", "在此系統上，Steam 不會告知正在執行哪款遊戲，因此沒有提醒。筆記功能照常可用。", "이 시스템에서는 Steam이 어떤 게임이 실행 중인지 알려 주지 않아 알림이 없습니다. 메모는 그대로 쓸 수 있습니다.",
        "على هذا النظام لا يذكر Steam اللعبة التي تعمل، لذلك لا توجد تذكيرات. أما الملاحظات فتعمل كالمعتاد.", "इस सिस्टम पर Steam नहीं बताता कि कौन-सा गेम चल रहा है, इसलिए रिमाइंडर नहीं आते। नोट्स फिर भी काम करते हैं।"),
    "jot_tell": (
        "Remind me", "Erinnern", "Me rappeler", "Recordarme", "Promemoria", "Lembrar", "Herinneren", "Przypominaj", "Напоминать", "Нагадувати", "Hatırlat", "思い出させる", "提醒我", "提醒我", "알려 주기", "ذكّرني", "याद दिलाएँ"),
    "jot_tell_hint": (
        "At the start of a game its note appears, at the end you are asked where you stopped. Games this program idles do not count.",
        "Beim Start eines Spiels erscheint seine Notiz, am Ende wirst du gefragt, wo du aufgehört hast. Spiele, die dieses Programm idlet, zählen nicht.",
        "Au lancement d'un jeu, sa note s'affiche ; à la fin, on te demande où tu t'es arrêté. Les jeux que ce programme fait tourner ne comptent pas.",
        "Al empezar un juego aparece su nota y al terminar se te pregunta dónde lo dejaste. Los juegos que este programa mantiene abiertos no cuentan.",
        "All'avvio di un gioco compare la sua nota, alla fine ti viene chiesto dove ti sei fermato. I giochi tenuti aperti da questo programma non contano.",
        "Ao iniciar um jogo, a nota dele aparece; no fim, você é perguntado onde parou. Jogos que este programa mantém abertos não contam.",
        "Bij de start van een game verschijnt de notitie, aan het einde wordt gevraagd waar je gestopt bent. Games die dit programma laat draaien tellen niet mee.",
        "Na początku gry pojawia się jej notatka, na końcu padnie pytanie, gdzie skończyłeś. Gry utrzymywane przez ten program się nie liczą.",
        "При запуске игры появляется её заметка, а в конце программа спросит, где ты остановился. Игры, которые крутит эта программа, не считаются.",
        "Під час запуску гри з'являється її нотатка, а наприкінці програма запитає, де ти зупинився. Ігри, які крутить ця програма, не рахуються.",
        "Oyun başlarken notu görünür, sonunda nerede kaldığın sorulur. Bu programın açık tuttuğu oyunlar sayılmaz.",
        "ゲームの開始時にメモが表示され、終了時にはどこまで進んだかを尋ねます。このプログラムが放置稼働しているゲームは対象外です。",
        "游戏开始时会显示它的笔记，结束时会问你玩到哪里。由本程序挂机的游戏不算。",
        "遊戲開始時會顯示它的筆記，結束時會問你玩到哪裡。由本程式掛機的遊戲不算。",
        "게임이 시작되면 메모가 나타나고, 끝나면 어디까지 했는지 묻습니다. 이 프로그램이 켜 두는 게임은 제외됩니다.",
        "عند بدء اللعبة تظهر ملاحظتها، وعند نهايتها تُسأل أين توقفت. لا تُحسب الألعاب التي يشغّلها هذا البرنامج.",
        "गेम शुरू होने पर उसका नोट दिखता है और अंत में पूछा जाता है कि आप कहाँ रुके। जो गेम यह प्रोग्राम चलाए रखता है, वे नहीं गिने जाते।"),
    "jot_tell_start": (
        "When a game starts", "Wenn ein Spiel startet", "Au lancement d'un jeu", "Al empezar un juego", "All'avvio di un gioco", "Quando um jogo começa", "Als een game start", "Gdy gra się zaczyna", "При запуске игры", "Під час запуску гри", "Bir oyun başladığında", "ゲームの開始時",
        "游戏开始时", "遊戲開始時", "게임이 시작될 때", "عند بدء لعبة", "जब कोई गेम शुरू हो"),
    "jot_tell_stop": (
        "When a game ends", "Wenn ein Spiel endet", "À la fin d'un jeu", "Al terminar un juego", "Alla fine di un gioco", "Quando um jogo termina", "Als een game stopt", "Gdy gra się kończy", "После выхода из игры", "Після виходу з гри", "Bir oyun kapandığında", "ゲームの終了時",
        "游戏结束时", "遊戲結束時", "게임이 끝날 때", "عند انتهاء لعبة", "जब कोई गेम बंद हो"),
    "jot_scale": (
        "Ratings as", "Noten als", "Évaluations en", "Puntuación en", "Voti in", "Avaliações em", "Cijfers als", "Oceny jako", "Оценки в виде", "Оцінки у вигляді", "Puan türü", "評価の表し方", "评分方式", "評分方式", "평점 방식", "التقييم على شكل", "रेटिंग का रूप"),
    "jot_scale_stars": (
        "Five stars, with halves", "Fünf Sterne, auch halbe", "Cinq étoiles, avec des demies", "Cinco estrellas, con medias", "Cinque stelle, anche mezze", "Cinco estrelas, com meias", "Vijf sterren, ook halve", "Pięć gwiazdek, także połówki", "Пять звёзд, можно половинки", "П'ять зірок, можна половинки", "Beş yıldız, yarımlarla", "星 5 つ（半分も可）",
        "五星（可半星）", "五星（可半星）", "별 다섯 개(반 개 가능)", "خمس نجوم مع أنصافها", "पाँच सितारे, आधे भी"),
    "jot_scale_ten": (
        "1 to 10", "1 bis 10", "1 à 10", "1 a 10", "Da 1 a 10", "1 a 10", "1 tot 10", "1 do 10", "От 1 до 10", "Від 1 до 10", "1 - 10", "1～10", "1 到 10", "1 到 10", "1~10", "من 1 إلى 10", "1 से 10"),
    "jot_scale_hundred": (
        "1 to 100", "1 bis 100", "1 à 100", "1 a 100", "Da 1 a 100", "1 a 100", "1 tot 100", "1 do 100", "От 1 до 100", "Від 1 до 100", "1 - 100", "1～100", "1 到 100", "1 到 100", "1~100", "من 1 إلى 100", "1 से 100"),
    "jot_order_changed": (
        "Changed last first", "Zuletzt geändert zuerst", "Dernière modification d'abord", "Últimos cambios primero", "Ultime modifiche prima", "Alterados por último primeiro", "Laatst gewijzigd eerst", "Ostatnio zmienione najpierw", "Сначала недавно изменённые", "Спочатку нещодавно змінені", "Son değişenler önce", "最近変更した順",
        "最近修改的在前", "最近修改的在前", "최근 변경순", "الأحدث تعديلًا أولًا", "हाल में बदले गए पहले"),
    "jot_order_rating": (
        "Best rating first", "Beste Note zuerst", "Meilleure évaluation d'abord", "Mejor puntuación primero", "Voto migliore prima", "Melhor avaliação primeiro", "Beste cijfer eerst", "Najlepsza ocena najpierw", "Сначала с лучшей оценкой", "Спочатку з найкращою оцінкою", "En yüksek puan önce", "評価の高い順",
        "评分最高的在前", "評分最高的在前", "평점 높은 순", "الأعلى تقييمًا أولًا", "सबसे अच्छी रेटिंग पहले"),
    "jot_pinned": (
        "Remind only about pinned games", "Nur an angeheftete Spiele erinnern", "Rappels pour les jeux épinglés seulement", "Recordar solo los juegos fijados", "Promemoria solo per i giochi fissati", "Lembrar só dos jogos fixados", "Alleen aan vastgezette games herinneren", "Przypominaj tylko o przypiętych grach",
        "Напоминать только о закреплённых играх", "Нагадувати лише про закріплені ігри", "Yalnızca sabitlenen oyunları hatırlat", "固定したゲームだけ知らせる", "只提醒置顶的游戏", "只提醒釘選的遊戲", "고정한 게임만 알리기", "التذكير بالألعاب المثبتة فقط", "केवल पिन किए गए गेम याद दिलाएँ"),
    "jot_known": (
        "At the end ask only when the game already has a note", "Am Ende nur fragen, wenn das Spiel schon eine Notiz hat", "À la fin, ne demander que si le jeu a déjà une note", "Al terminar, preguntar solo si el juego ya tiene una nota",
        "Alla fine chiedere solo se il gioco ha già una nota", "No fim, perguntar só se o jogo já tiver uma nota", "Aan het einde alleen vragen als de game al een notitie heeft", "Na końcu pytaj tylko, gdy gra ma już notatkę",
        "В конце спрашивать, только если у игры уже есть заметка", "Наприкінці запитувати, лише якщо гра вже має нотатку", "Sonunda yalnızca oyunun zaten notu varsa sor", "終了時は、すでにメモがあるゲームだけ尋ねる",
        "结束时只在游戏已有笔记时询问", "結束時只在遊戲已有筆記時詢問", "끝날 때 이미 메모가 있는 게임만 묻기", "عند النهاية اسأل فقط إن كانت للعبة ملاحظة", "अंत में तभी पूछें जब गेम का नोट पहले से हो"),
    "jot_after": (
        "Ask only after so many minutes of play", "Erst nach so vielen Minuten Spielzeit fragen", "Ne demander qu'après tant de minutes de jeu", "Preguntar solo tras tantos minutos de juego", "Chiedere solo dopo tanti minuti di gioco", "Perguntar só depois de tantos minutos de jogo",
        "Pas vragen na zoveel minuten spelen", "Pytaj dopiero po tylu minutach gry", "Спрашивать только после стольких минут игры", "Запитувати лише після стількох хвилин гри", "Yalnızca bu kadar dakika oynadıktan sonra sor", "この分数以上遊んだときだけ尋ねる",
        "玩满多少分钟后才询问", "玩滿多少分鐘後才詢問", "이만큼(분) 플레이한 뒤에만 묻기", "اسأل فقط بعد هذا العدد من دقائق اللعب", "इतने मिनट खेलने के बाद ही पूछें"),
    "jot_again": (
        "Show the same note again after … minutes at the earliest", "Dieselbe Notiz frühestens nach … Minuten wieder zeigen", "Ne remontrer la même note qu'après … minutes", "Mostrar la misma nota de nuevo tras … minutos como pronto", "Mostrare di nuovo la stessa nota dopo almeno … minuti",
        "Mostrar a mesma nota de novo só depois de … minutos", "Dezelfde notitie op zijn vroegst na … minuten opnieuw tonen", "Tę samą notatkę pokaż ponownie najwcześniej po … minutach", "Показывать ту же заметку снова не раньше чем через … минут", "Показувати ту саму нотатку знову не раніше ніж через … хвилин",
        "Aynı notu en erken … dakika sonra yeniden göster", "同じメモを再び表示するまでの最短時間（分）", "同一条笔记至少隔多少分钟再显示", "同一則筆記至少隔多少分鐘再顯示", "같은 메모를 다시 보여 주기까지 최소 시간(분)", "إظهار الملاحظة نفسها مجددًا بعد … دقيقة على الأقل", "वही नोट कम से कम … मिनट बाद दोबारा दिखाएँ"),
    "jot_show": (
        "Characters of the note in a message", "Zeichen der Notiz in einer Meldung", "Caractères de la note dans un message", "Caracteres de la nota en un aviso", "Caratteri della nota in un messaggio", "Caracteres da nota em um aviso", "Tekens van de notitie in een melding", "Znaki notatki w komunikacie",
        "Символов заметки в сообщении", "Символів нотатки в повідомленні", "Bildirimde notun karakter sayısı", "お知らせに表示するメモの文字数", "通知中显示的笔记字数", "通知中顯示的筆記字數", "알림에 표시할 메모 글자 수", "عدد أحرف الملاحظة في الإشعار", "संदेश में नोट के अक्षर"),
    "jot_never": (
        "Never remind about these games (AppIDs with commas in between)", "An diese Spiele nie erinnern (AppIDs, mit Komma getrennt)", "Ne jamais rappeler ces jeux (AppID séparés par des virgules)", "No recordar nunca estos juegos (AppID separados por comas)", "Mai promemoria per questi giochi (AppID separati da virgole)",
        "Nunca lembrar destes jogos (AppIDs separados por vírgulas)", "Nooit aan deze games herinneren (AppID's met komma's ertussen)", "Nigdy nie przypominaj o tych grach (AppID oddzielone przecinkami)", "Никогда не напоминать об этих играх (AppID через запятую)", "Ніколи не нагадувати про ці ігри (AppID через кому)",
        "Bu oyunları asla hatırlatma (virgülle ayrılmış AppID'ler)", "これらのゲームは知らせない（AppID をカンマ区切りで）", "从不提醒这些游戏（AppID，用逗号分隔）", "從不提醒這些遊戲（AppID，用逗號分隔）", "이 게임은 알리지 않기(쉼표로 구분한 AppID)", "عدم التذكير بهذه الألعاب أبدًا (أرقام AppID تفصلها فواصل)", "इन गेम के लिए कभी याद न दिलाएँ (AppID, कॉमा से अलग)"),
    "jot_phone_hint": (
        "The message names the game and says that there is a note. What you wrote is not in it.", "Die Meldung nennt das Spiel und sagt, dass es eine Notiz gibt. Was du geschrieben hast, steht nicht darin.",
        "Le message nomme le jeu et dit qu'il y a une note. Ce que tu as écrit n'y figure pas.", "El aviso nombra el juego y dice que hay una nota. Lo que escribiste no aparece.", "Il messaggio nomina il gioco e dice che c'è una nota. Quello che hai scritto non compare.",
        "O aviso traz o nome do jogo e diz que há uma nota. O que você escreveu não aparece.", "De melding noemt de game en zegt dat er een notitie is. Wat je geschreven hebt, staat er niet in.", "Komunikat podaje grę i informuje, że jest notatka. Tego, co napisałeś, w nim nie ma.",
        "В сообщении стоит название игры и то, что есть заметка. Написанного тобой там нет.", "У повідомленні є назва гри й те, що є нотатка. Написаного тобою там немає.", "Bildirim oyunun adını ve bir not olduğunu söyler. Yazdıkların içinde yer almaz.",
        "お知らせにはゲーム名とメモがあることだけが載ります。書いた内容は含まれません。", "通知只写游戏名称和有笔记这件事，不包含你写的内容。", "通知只寫遊戲名稱和有筆記這件事，不包含你寫的內容。", "알림에는 게임 이름과 메모가 있다는 사실만 나옵니다. 쓴 내용은 들어 있지 않습니다.",
        "يذكر الإشعار اسم اللعبة وأن لها ملاحظة. ولا يتضمن ما كتبته.", "संदेश में गेम का नाम और यह होता है कि एक नोट है। आपने जो लिखा, वह उसमें नहीं होता।"),
    "jot_show_noted": (
        "With a note", "Mit Notiz", "Avec une note", "Con nota", "Con una nota", "Com nota", "Met notitie", "Z notatką", "С заметкой", "З нотаткою", "Notu olanlar", "メモあり", "有笔记", "有筆記", "메모 있음", "لها ملاحظة", "नोट वाले"),
    "jot_show_pinned": (
        "Pinned", "Angeheftet", "Épinglés", "Fijados", "Fissati", "Fixados", "Vastgezet", "Przypięte", "Закреплённые", "Закріплені", "Sabitlenenler", "固定", "已置顶", "已釘選", "고정됨", "مثبتة", "पिन किए गए"),
    "jot_show_rated": (
        "Rated", "Benotet", "Évalués", "Puntuados", "Votati", "Avaliados", "Beoordeeld", "Ocenione", "С оценкой", "З оцінкою", "Puanlananlar", "評価済み", "已评分", "已評分", "평점 있음", "مُقيَّمة", "रेट किए गए"),
    "jot_show_open": (
        "Finished, not rated yet", "Fertig, noch ohne Note", "Finis, pas encore évalués", "Terminados, sin puntuar", "Finiti, senza voto", "Terminados, sem avaliação", "Uitgespeeld, nog geen cijfer", "Ukończone, bez oceny", "Пройдены, без оценки", "Пройдені, без оцінки", "Bitti, puan yok", "クリア済み・未評価",
        "已通关，未评分", "已破關，未評分", "완료, 평점 없음", "منتهية بلا تقييم", "पूरे, अभी रेट नहीं"),
    "jot_col_note": (
        "Note", "Notiz", "Note", "Nota", "Nota", "Nota", "Notitie", "Notatka", "Заметка", "Нотатка", "Not", "メモ", "笔记", "筆記", "메모", "الملاحظة", "नोट"),
    "jot_col_rating": (
        "Rating", "Note", "Évaluation", "Puntuación", "Voto", "Avaliação", "Cijfer", "Ocena", "Оценка", "Оцінка", "Puan", "評価", "评分", "評分", "평점", "التقييم", "रेटिंग"),
    "jot_col_at": (
        "Changed", "Geändert", "Modifié", "Cambiado", "Modificata", "Alterada", "Gewijzigd", "Zmieniono", "Изменено", "Змінено", "Değişti", "変更日", "修改时间", "修改時間", "변경일", "التعديل", "बदला गया"),
    "jot_text": (
        "Where did you stop? What do you want to do next?", "Wo hast du aufgehört? Was willst du als Nächstes tun?", "Où t'es-tu arrêté ? Que veux-tu faire ensuite ?", "¿Dónde lo dejaste? ¿Qué quieres hacer después?", "Dove ti sei fermato? Cosa vuoi fare dopo?", "Onde você parou? O que quer fazer depois?",
        "Waar ben je gestopt? Wat wil je hierna doen?", "Gdzie skończyłeś? Co chcesz zrobić dalej?", "Где ты остановился? Что хочешь сделать дальше?", "Де ти зупинився? Що хочеш зробити далі?", "Nerede kaldın? Sırada ne yapmak istiyorsun?", "どこまで進みましたか？次に何をしますか？",
        "玩到哪里了？接下来想做什么？", "玩到哪裡了？接下來想做什麼？", "어디까지 했나요? 다음에 무엇을 할 건가요?", "أين توقفت؟ وماذا تريد أن تفعل بعد ذلك؟", "आप कहाँ रुके? आगे क्या करना चाहते हैं?"),
    "jot_no_rating": (
        "No rating", "Keine Note", "Pas d'évaluation", "Sin puntuación", "Nessun voto", "Sem avaliação", "Geen cijfer", "Brak oceny", "Без оценки", "Без оцінки", "Puan yok", "評価なし", "未评分", "未評分", "평점 없음", "بلا تقييم", "कोई रेटिंग नहीं"),
    "jot_pin": (
        "Pin at the top", "Oben anheften", "Épingler en haut", "Fijar arriba", "Fissa in alto", "Fixar no topo", "Bovenaan vastzetten", "Przypnij na górze", "Закрепить сверху", "Закріпити вгорі", "Üste sabitle", "一番上に固定", "置顶", "釘選到最上方", "맨 위에 고정", "تثبيت في الأعلى", "सबसे ऊपर पिन करें"),
    "jot_date": (
        "Insert date", "Datum einfügen", "Insérer la date", "Insertar fecha", "Inserisci data", "Inserir data", "Datum invoegen", "Wstaw datę", "Вставить дату", "Вставити дату", "Tarih ekle", "日付を入れる", "插入日期", "插入日期", "날짜 넣기", "إدراج التاريخ", "तारीख डालें"),
    "jot_clear": (
        "Delete note and rating", "Notiz und Note löschen", "Supprimer la note et l'évaluation", "Borrar nota y puntuación", "Elimina nota e voto", "Excluir nota e avaliação", "Notitie en cijfer verwijderen", "Usuń notatkę i ocenę", "Удалить заметку и оценку", "Видалити нотатку й оцінку", "Notu ve puanı sil", "メモと評価を削除",
        "删除笔记和评分", "刪除筆記和評分", "메모와 평점 삭제", "حذف الملاحظة والتقييم", "नोट और रेटिंग हटाएँ"),
    "jot_clear_ask": (
        "Delete the note and the rating of {n} games? This cannot be undone.", "Notiz und Note von {n} Spielen löschen? Das lässt sich nicht rückgängig machen.", "Supprimer la note et l'évaluation de {n} jeux ? C'est irréversible.", "¿Borrar la nota y la puntuación de {n} juegos? No se puede deshacer.",
        "Eliminare nota e voto di {n} giochi? Non si può annullare.", "Excluir a nota e a avaliação de {n} jogos? Não dá para desfazer.", "Notitie en cijfer van {n} games verwijderen? Dit kan niet ongedaan worden gemaakt.", "Usunąć notatki i oceny gier ({n})? Tego nie da się cofnąć.",
        "Удалить заметки и оценки игр ({n})? Это нельзя отменить.", "Видалити нотатки й оцінки ігор ({n})? Це не можна скасувати.", "{n} oyunun notu ve puanı silinsin mi? Bu geri alınamaz.", "{n} 本のゲームのメモと評価を削除しますか？元に戻せません。",
        "删除 {n} 款游戏的笔记和评分？此操作无法撤销。", "刪除 {n} 款遊戲的筆記和評分？此操作無法復原。", "게임 {n}개의 메모와 평점을 삭제할까요? 되돌릴 수 없습니다.", "حذف الملاحظة والتقييم لعدد {n} من الألعاب؟ لا يمكن التراجع عن ذلك.", "{n} गेम के नोट और रेटिंग हटाएँ? इसे वापस नहीं लिया जा सकता।"),
    "jot_lose": (
        "Close without saving what you changed?", "Schließen, ohne deine Änderungen zu speichern?", "Fermer sans enregistrer tes modifications ?", "¿Cerrar sin guardar los cambios?", "Chiudere senza salvare le modifiche?", "Fechar sem salvar as alterações?", "Sluiten zonder je wijzigingen op te slaan?", "Zamknąć bez zapisywania zmian?",
        "Закрыть, не сохранив изменения?", "Закрити, не зберігши зміни?", "Değişiklikleri kaydetmeden kapatılsın mı?", "変更を保存せずに閉じますか？", "不保存更改就关闭吗？", "不儲存變更就關閉嗎？", "변경한 내용을 저장하지 않고 닫을까요?", "هل تريد الإغلاق دون حفظ تغييراتك؟", "बदलाव सहेजे बिना बंद करें?"),
    "jot_letters": (
        "{n} of {max} characters", "{n} von {max} Zeichen", "{n} caractères sur {max}", "{n} de {max} caracteres", "{n} di {max} caratteri", "{n} de {max} caracteres", "{n} van {max} tekens", "{n} z {max} znaków", "{n} из {max} символов", "{n} з {max} символів", "{n} / {max} karakter", "{n} / {max} 文字",
        "{n} / {max} 字", "{n} / {max} 字", "{n} / {max}자", "{n} من {max} حرف", "{max} में से {n} अक्षर"),
    "ph_jotter": (
        "Game notes on phones", "Merkzettel auf Handys", "Notes de jeu sur les téléphones", "Notas de juegos en los móviles", "Note sui giochi sui telefoni", "Notas dos jogos nos celulares", "Gamenotities op telefoons", "Notatki o grach na telefonach", "Заметки об играх на телефонах", "Нотатки про ігри на телефонах", "Telefonlarda oyun notları", "スマホのゲームメモ",
        "手机上的游戏笔记", "手機上的遊戲筆記", "휴대폰의 게임 메모", "ملاحظات الألعاب على الهواتف", "फ़ोन पर गेम नोट्स"),
    "ph_jotter_hint": (
        "The phone gets everything you wrote, your ratings, the states and your hours, always encrypted. It keeps none of it. Phones that may control can also write. Hidden games stay out.",
        "Das Handy bekommt alles, was du geschrieben hast, dazu deine Noten, den Stand und deine Stunden, immer verschlüsselt. Es speichert nichts davon. Handys, die steuern dürfen, können auch schreiben. Ausgeblendete Spiele bleiben draußen.",
        "Le téléphone reçoit tout ce que tu as écrit, tes évaluations, les états et tes heures, toujours chiffrés. Il n'en garde rien. Les téléphones autorisés à commander peuvent aussi écrire. Les jeux masqués restent en dehors.",
        "El móvil recibe todo lo que escribiste, tus puntuaciones, los estados y tus horas, siempre cifrado. No guarda nada. Los móviles que pueden controlar también pueden escribir. Los juegos ocultos quedan fuera.",
        "Il telefono riceve tutto quello che hai scritto, i voti, gli stati e le tue ore, sempre cifrati. Non conserva nulla. I telefoni che possono comandare possono anche scrivere. I giochi nascosti restano fuori.",
        "O celular recebe tudo o que você escreveu, suas avaliações, os estados e suas horas, sempre criptografados. Ele não guarda nada. Celulares que podem controlar também podem escrever. Jogos ocultos ficam de fora.",
        "De telefoon krijgt alles wat je geschreven hebt, je cijfers, de standen en je uren, altijd versleuteld. Hij bewaart er niets van. Telefoons die mogen bedienen, kunnen ook schrijven. Verborgen games blijven erbuiten.",
        "Telefon dostaje wszystko, co napisałeś, twoje oceny, stany i godziny, zawsze zaszyfrowane. Nic z tego nie zachowuje. Telefony, które mogą sterować, mogą też pisać. Ukryte gry pozostają poza listą.",
        "Телефон получает всё, что ты написал, твои оценки, состояния и часы, всегда в зашифрованном виде. Он ничего не хранит. Телефоны с правом управления могут и писать. Скрытые игры не передаются.",
        "Телефон отримує все, що ти написав, твої оцінки, стани й години, завжди зашифровано. Він нічого не зберігає. Телефони з правом керування можуть і писати. Приховані ігри не передаються.",
        "Telefon yazdığın her şeyi, puanlarını, durumları ve saatlerini her zaman şifreli olarak alır. Hiçbirini saklamaz. Kontrol izni olan telefonlar yazabilir de. Gizli oyunlar dışarıda kalır.",
        "スマホには、書いた内容、評価、状態、プレイ時間が常に暗号化されて送られます。スマホには保存されません。操作を許可したスマホからは書き込みもできます。非表示のゲームは含まれません。",
        "手机会收到你写的全部内容、评分、状态和时长，始终加密传输，且不会保存。允许控制的手机也可以写笔记。隐藏的游戏不会发送。",
        "手機會收到你寫的全部內容、評分、狀態和時數，始終加密傳輸，且不會儲存。允許控制的手機也可以寫筆記。隱藏的遊戲不會傳送。",
        "휴대폰은 쓴 내용, 평점, 상태, 플레이 시간을 항상 암호화된 상태로 받습니다. 휴대폰에는 저장하지 않습니다. 조작이 허용된 휴대폰은 쓸 수도 있습니다. 숨긴 게임은 제외됩니다.",
        "يحصل الهاتف على كل ما كتبته وتقييماتك والحالات وساعاتك، مشفّرة دائمًا، ولا يحتفظ بشيء منها. ويمكن للهواتف المسموح لها بالتحكم أن تكتب أيضًا. تبقى الألعاب المخفية خارج القائمة.",
        "फ़ोन को आपका लिखा सब कुछ, आपकी रेटिंग, स्थिति और घंटे मिलते हैं, हमेशा एन्क्रिप्टेड। वह इनमें से कुछ नहीं रखता। जिन फ़ोन को नियंत्रण की अनुमति है, वे लिख भी सकते हैं। छिपे हुए गेम बाहर रहते हैं।"),
    "ph_no_jotter": (
        "This phone may not see the game notes.", "Dieses Handy darf den Merkzettel nicht sehen.", "Ce téléphone ne peut pas voir les notes de jeu.", "Este móvil no puede ver las notas de juegos.", "Questo telefono non può vedere le note sui giochi.", "Este celular não pode ver as notas dos jogos.",
        "Deze telefoon mag de gamenotities niet zien.", "Ten telefon nie może zobaczyć notatek o grach.", "Этому телефону нельзя видеть заметки об играх.", "Цьому телефону не можна бачити нотатки про ігри.", "Bu telefon oyun notlarını göremez.", "このスマホはゲームメモを見られません。",
        "这部手机不能查看游戏笔记。", "這支手機不能查看遊戲筆記。", "이 휴대폰은 게임 메모를 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية ملاحظات الألعاب.", "इस फ़ोन को गेम नोट्स देखने की अनुमति नहीं है।"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
