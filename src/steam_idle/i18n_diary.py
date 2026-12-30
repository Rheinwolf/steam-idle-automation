"""Texts about the play diary (v3.4.1), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "diary_title": (
        "Play diary", "Spieltagebuch", "Journal de jeu", "Diario de juego", "Diario di gioco", "Diário de jogo", "Speeldagboek", "Dziennik gry", "Дневник игр", "Щоденник ігор", "Oyun günlüğü", "プレイ日記", "游戏日记", "遊戲日記", "플레이 일기", "يوميات اللعب", "खेल डायरी"),
    "diary_hint": (
        "Notes what you play yourself. Steam adds up playing and idling, so its hours say little here; the diary leaves the idling out. Sessions are noted on this PC while the program runs. The real hours of your library cover all your devices: Steam's hours minus the idling this program knows of. Everything stays in one file on this PC.",
        "Schreibt mit, was du selbst spielst. Steam wirft Spielen und Idlen in einen Topf, deshalb sagen seine Stunden hier wenig; das Tagebuch lässt das Idlen weg. Sitzungen werden an diesem PC mitgeschrieben, solange das Programm läuft. Die echten Stunden deiner Bibliothek gelten für alle deine Geräte: Steams Stunden minus das Idlen, von dem dieses Programm weiß. Alles bleibt in einer Datei auf diesem PC.",
        "Note ce à quoi tu joues toi-même. Steam additionne le jeu et l'idle, ses heures disent donc peu ici ; le journal laisse l'idle de côté. Les sessions sont notées sur ce PC tant que le programme tourne. Les heures réelles de ta bibliothèque valent pour tous tes appareils : les heures de Steam moins l'idle connu de ce programme. Tout reste dans un fichier sur ce PC.",
        "Anota a qué juegas tú. Steam suma el juego y el idle, así que sus horas dicen poco aquí; el diario deja fuera el idle. Las sesiones se anotan en este PC mientras el programa está abierto. Las horas reales de tu biblioteca valen para todos tus dispositivos: las horas de Steam menos el idle que este programa conoce. Todo queda en un archivo en este PC.",
        "Annota a cosa giochi tu. Steam somma gioco e idle, quindi le sue ore qui dicono poco; il diario lascia fuori l'idle. Le sessioni vengono annotate su questo PC mentre il programma è aperto. Le ore reali della libreria valgono per tutti i tuoi dispositivi: le ore di Steam meno l'idle che questo programma conosce. Tutto resta in un file su questo PC.",
        "Anota o que você mesmo joga. O Steam soma jogo e idle, então as horas dele dizem pouco aqui; o diário deixa o idle de fora. As sessões são anotadas neste PC enquanto o programa está aberto. As horas reais da biblioteca valem para todos os seus aparelhos: as horas do Steam menos o idle que este programa conhece. Tudo fica em um arquivo neste PC.",
        "Noteert wat je zelf speelt. Steam telt spelen en idlen bij elkaar op, dus zijn uren zeggen hier weinig; het dagboek laat het idlen weg. Sessies worden op deze pc genoteerd zolang het programma draait. De echte uren van je bibliotheek gelden voor al je apparaten: Steams uren min het idlen dat dit programma kent. Alles blijft in één bestand op deze pc.",
        "Zapisuje, w co grasz osobiście. Steam sumuje granie i idling, więc jego godziny niewiele tu mówią; dziennik pomija idling. Sesje są zapisywane na tym PC, dopóki program działa. Prawdziwe godziny biblioteki dotyczą wszystkich twoich urządzeń: godziny Steama minus idling, o którym program wie. Wszystko zostaje w jednym pliku na tym PC.",
        "Записывает, во что вы играете сами. Steam складывает игру и айдл, поэтому его часы здесь мало что говорят; дневник айдл не учитывает. Сеансы записываются на этом ПК, пока программа запущена. Настоящие часы библиотеки охватывают все ваши устройства: часы Steam минус айдл, известный программе. Всё остаётся в одном файле на этом ПК.",
        "Записує, у що ви граєте самі. Steam додає гру й айдл разом, тому його години тут мало що кажуть; щоденник айдл не враховує. Сеанси записуються на цьому ПК, поки програма запущена. Справжні години бібліотеки охоплюють усі ваші пристрої: години Steam мінус айдл, відомий програмі. Усе залишається в одному файлі на цьому ПК.",
        "Kendi oynadıklarını not eder. Steam oynamayı ve idle süresini toplar, bu yüzden saatleri burada pek bir şey söylemez; günlük idle süresini saymaz. Oturumlar, program çalıştığı sürece bu bilgisayarda not edilir. Kütüphanenin gerçek saatleri tüm cihazların için geçerlidir: Steam'in saatleri eksi bu programın bildiği idle süresi. Her şey bu bilgisayardaki tek bir dosyada kalır.",
        "自分で遊んだ分だけを記録します。Steam はプレイと放置を合算するため、その時間はここではあまり参考になりません。日記は放置を除きます。セッションは、プログラムの実行中にこの PC で記録されます。ライブラリの実際の時間はすべてのデバイスが対象で、Steam の時間からこのプログラムが把握している放置を引いたものです。すべてこの PC の 1 つのファイルに残ります。",
        "记录你自己玩的时间。Steam 把游玩和挂机加在一起，所以它的小时数在这里意义不大；日记不计挂机。程序运行期间，会在这台电脑上记录每次游玩。游戏库的真实时长涵盖你的所有设备：Steam 的时长减去本程序已知的挂机时长。所有内容都保存在这台电脑的一个文件里。",
        "記錄你自己玩的時間。Steam 把遊玩和掛機加在一起，所以它的小時數在這裡意義不大；日記不計掛機。程式執行期間，會在這台電腦上記錄每次遊玩。遊戲庫的真實時數涵蓋你的所有裝置：Steam 的時數減去本程式已知的掛機時數。所有內容都存放在這台電腦的一個檔案裡。",
        "직접 플레이한 것만 기록합니다. Steam은 플레이와 방치를 합산하므로 여기서는 그 시간이 큰 의미가 없습니다. 일기는 방치를 뺍니다. 세션은 프로그램이 실행되는 동안 이 PC에서 기록됩니다. 라이브러리의 실제 시간은 모든 기기에 해당하며, Steam 시간에서 이 프로그램이 아는 방치 시간을 뺀 값입니다. 모든 내용은 이 PC의 파일 하나에 남습니다.",
        "يدوّن ما تلعبه بنفسك. يجمع Steam اللعب والتشغيل الخامل معًا، لذلك لا تقول ساعاته الكثير هنا؛ أما اليوميات فتستثني التشغيل الخامل. تُدوَّن الجلسات على هذا الحاسوب ما دام البرنامج يعمل. الساعات الفعلية لمكتبتك تشمل كل أجهزتك: ساعات Steam ناقص التشغيل الخامل الذي يعرفه هذا البرنامج. يبقى كل شيء في ملف واحد على هذا الحاسوب.",
        "जो आप खुद खेलते हैं, उसे लिखता है। Steam खेलने और आइडल करने का समय जोड़ देता है, इसलिए उसके घंटे यहाँ कम बताते हैं; डायरी आइडल का समय छोड़ देती है। सत्र इसी PC पर लिखे जाते हैं, जब तक प्रोग्राम चलता है। लाइब्रेरी के असली घंटे आपके सभी डिवाइस के लिए हैं: Steam के घंटे घटा वह आइडल समय जो इस प्रोग्राम को पता है। सब कुछ इस PC की एक फ़ाइल में रहता है।"),
    "diary_on": (
        "Keep the diary", "Tagebuch führen", "Tenir le journal", "Llevar el diario", "Tieni il diario", "Manter o diário", "Dagboek bijhouden", "Prowadź dziennik", "Вести дневник", "Вести щоденник", "Günlük tut", "日記をつける", "记日记", "寫日記", "일기 쓰기", "تدوين اليوميات", "डायरी रखें"),
    "diary_min": (
        "Shorter sessions do not count (minutes)", "Kürzere Sitzungen zählen nicht (Minuten)", "Les sessions plus courtes ne comptent pas (minutes)", "Las sesiones más cortas no cuentan (minutos)", "Le sessioni più brevi non contano (minuti)", "Sessões mais curtas não contam (minutos)", "Kortere sessies tellen niet (minuten)", "Krótsze sesje się nie liczą (minuty)", "Более короткие сеансы не считаются (минуты)", "Коротші сеанси не рахуються (хвилини)", "Daha kısa oturumlar sayılmaz (dakika)", "これより短いセッションは数えない（分）", "短于此时长的不计（分钟）", "短於此時長的不計（分鐘）", "이보다 짧은 세션은 세지 않음(분)", "الجلسات الأقصر لا تُحتسب (بالدقائق)", "इससे छोटे सत्र नहीं गिने जाते (मिनट)"),
    "diary_gap": (
        "A break up to … minutes is still the same session", "Eine Pause bis … Minuten ist noch dieselbe Sitzung", "Une pause jusqu'à … minutes reste la même session", "Una pausa de hasta … minutos sigue siendo la misma sesión", "Una pausa fino a … minuti è ancora la stessa sessione", "Uma pausa de até … minutos ainda é a mesma sessão", "Een pauze tot … minuten is nog dezelfde sessie", "Przerwa do … minut to nadal ta sama sesja", "Перерыв до … минут — всё ещё тот же сеанс", "Перерва до … хвилин — усе ще той самий сеанс", "… dakikaya kadar ara aynı oturum sayılır", "… 分までの休憩は同じセッションとみなす", "休息不超过 … 分钟仍算同一次", "休息不超過 … 分鐘仍算同一次", "…분 이하의 휴식은 같은 세션", "استراحة حتى … دقيقة تبقى الجلسة نفسها", "… मिनट तक का ब्रेक उसी सत्र में गिना जाता है"),
    "diary_gap_hint": (
        "For a restart or a crash. The break itself is not counted as playing.", "Für einen Neustart oder Absturz. Die Pause selbst zählt nicht als Spielzeit.", "Pour un redémarrage ou un plantage. La pause elle-même n'est pas comptée.", "Para un reinicio o un cierre inesperado. La pausa en sí no se cuenta.", "Per un riavvio o un crash. La pausa in sé non viene contata.", "Para uma reinicialização ou travamento. A pausa em si não é contada.", "Voor een herstart of crash. De pauze zelf telt niet mee.", "Na wypadek restartu lub awarii. Sama przerwa nie jest liczona.", "На случай перезапуска или сбоя. Сам перерыв не считается.", "На випадок перезапуску або збою. Сама перерва не рахується.", "Yeniden başlatma veya çökme için. Aranın kendisi sayılmaz.", "再起動やクラッシュのためです。休憩そのものはプレイ時間に含みません。", "用于重启或崩溃。休息本身不计入游玩时间。", "用於重新啟動或當機。休息本身不計入遊玩時間。", "재시작이나 충돌을 위한 설정입니다. 휴식 자체는 세지 않습니다.", "لإعادة التشغيل أو التعطل. لا تُحتسب الاستراحة نفسها.", "रीस्टार्ट या क्रैश के लिए। ब्रेक खुद नहीं गिना जाता।"),
    "diary_max": (
        "Longer sessions do not count (hours)", "Längere Sitzungen zählen nicht (Stunden)", "Les sessions plus longues ne comptent pas (heures)", "Las sesiones más largas no cuentan (horas)", "Le sessioni più lunghe non contano (ore)", "Sessões mais longas não contam (horas)", "Langere sessies tellen niet (uren)", "Dłuższe sesje się nie liczą (godziny)", "Более длинные сеансы не считаются (часы)", "Довші сеанси не рахуються (години)", "Daha uzun oturumlar sayılmaz (saat)", "これより長いセッションは数えない（時間）", "长于此时长的不计（小时）", "長於此時長的不計（小時）", "이보다 긴 세션은 세지 않음(시간)", "الجلسات الأطول لا تُحتسب (بالساعات)", "इससे लंबे सत्र नहीं गिने जाते (घंटे)"),
    "diary_max_hint": (
        "Somebody forgot to close the game. 0 = every session counts.", "Da hat jemand vergessen, das Spiel zu schließen. 0 = jede Sitzung zählt.", "Quelqu'un a oublié de fermer le jeu. 0 = chaque session compte.", "Alguien olvidó cerrar el juego. 0 = todas las sesiones cuentan.", "Qualcuno ha dimenticato di chiudere il gioco. 0 = ogni sessione conta.", "Alguém esqueceu de fechar o jogo. 0 = toda sessão conta.", "Iemand is vergeten de game te sluiten. 0 = elke sessie telt.", "Ktoś zapomniał zamknąć grę. 0 = liczy się każda sesja.", "Кто-то забыл закрыть игру. 0 = считается каждый сеанс.", "Хтось забув закрити гру. 0 = рахується кожен сеанс.", "Biri oyunu kapatmayı unutmuş. 0 = her oturum sayılır.", "ゲームの閉じ忘れ対策です。0 = すべて数えます。", "有人忘了关游戏。0 = 全部计入。", "有人忘了關遊戲。0 = 全部計入。", "누군가 게임 끄는 것을 잊은 경우입니다. 0 = 모든 세션을 셉니다.", "نسي أحدهم إغلاق اللعبة. 0 = تُحتسب كل جلسة.", "कोई गेम बंद करना भूल गया। 0 = हर सत्र गिना जाता है।"),
    "diary_day": (
        "A day begins at … o'clock", "Ein Tag beginnt um … Uhr", "Une journée commence à … heures", "Un día empieza a las …", "Un giorno inizia alle ore …", "Um dia começa às … horas", "Een dag begint om … uur", "Dzień zaczyna się o godzinie …", "День начинается в … часов", "День починається о … годині", "Gün saat …'de başlar", "1 日の始まり（… 時）", "一天从 … 点开始", "一天從 … 點開始", "하루의 시작 시각(…시)", "يبدأ اليوم عند الساعة …", "दिन … बजे शुरू होता है"),
    "diary_day_hint": (
        "With 5, a night of playing until four belongs to the evening before.", "Mit 5 gehört eine Nacht bis um vier noch zum Abend davor.", "Avec 5, une nuit de jeu jusqu'à quatre heures appartient à la veille.", "Con 5, una noche jugando hasta las cuatro pertenece a la víspera.", "Con 5, una notte di gioco fino alle quattro appartiene alla sera prima.", "Com 5, uma noite jogando até as quatro pertence à véspera.", "Met 5 hoort een nacht spelen tot vier uur bij de avond ervoor.", "Przy 5 granie do czwartej w nocy należy do poprzedniego wieczoru.", "При 5 ночь за игрой до четырёх относится к предыдущему вечеру.", "При 5 ніч за грою до четвертої належить до попереднього вечора.", "5 seçilirse, dörde kadar süren bir oyun gecesi önceki akşama yazılır.", "5 にすると、4 時まで遊んだ夜は前日の夜として数えます。", "设为 5 时，玩到凌晨四点仍算前一晚。", "設為 5 時，玩到凌晨四點仍算前一晚。", "5로 하면 새벽 4시까지 논 밤은 전날 저녁에 속합니다.", "مع 5، تُحسب ليلة لعب حتى الرابعة على المساء السابق.", "5 रखने पर चार बजे तक खेली गई रात पिछली शाम में गिनी जाती है।"),
    "diary_never": (
        "Not in the diary", "Nicht ins Tagebuch", "Pas dans le journal", "Fuera del diario", "Non nel diario", "Fora do diário", "Niet in het dagboek", "Nie w dzienniku", "Не вносить в дневник", "Не вносити до щоденника", "Günlüğe yazma", "日記に書かないゲーム", "不写入日记", "不寫入日記", "일기에 쓰지 않을 게임", "لا تُدوَّن في اليوميات", "डायरी में नहीं"),
    "diary_never_hint": (
        "AppIDs, separated by commas: programs from Steam that run all day, for example.", "AppIDs, durch Kommas getrennt: zum Beispiel Programme von Steam, die den ganzen Tag laufen.", "AppID séparés par des virgules : par exemple des logiciels Steam qui tournent toute la journée.", "AppID separados por comas: por ejemplo, programas de Steam que están abiertos todo el día.", "AppID separati da virgole: per esempio programmi di Steam aperti tutto il giorno.", "AppIDs separados por vírgulas: por exemplo, programas do Steam que ficam abertos o dia todo.", "AppID's, gescheiden door komma's: bijvoorbeeld programma's van Steam die de hele dag draaien.", "AppID oddzielone przecinkami: na przykład programy ze Steama działające cały dzień.", "AppID через запятую: например, программы из Steam, которые работают весь день.", "AppID через кому: наприклад, програми зі Steam, які працюють увесь день.", "Virgülle ayrılmış AppID'ler: örneğin bütün gün açık duran Steam programları.", "AppID をコンマで区切ります。例：一日中動いている Steam のソフト。", "AppID，用逗号分隔：例如整天运行的 Steam 软件。", "AppID，用逗號分隔：例如整天執行的 Steam 軟體。", "쉼표로 구분한 AppID: 예를 들어 하루 종일 켜 두는 Steam 프로그램.", "أرقام AppID مفصولة بفواصل: مثل برامج من Steam تعمل طوال اليوم.", "कॉमा से अलग AppID: जैसे Steam के प्रोग्राम जो पूरे दिन चलते हैं।"),
    "diary_keep": (
        "Forget sessions after … days", "Sitzungen nach … Tagen vergessen", "Oublier les sessions après … jours", "Olvidar las sesiones después de … días", "Dimentica le sessioni dopo … giorni", "Esquecer as sessões após … dias", "Sessies na … dagen vergeten", "Zapominaj sesje po … dniach", "Забывать сеансы через … дней", "Забувати сеанси через … днів", "Oturumları … gün sonra unut", "… 日後にセッションを忘れる", "… 天后忘记记录", "… 天後忘記記錄", "…일 후 세션 잊기", "نسيان الجلسات بعد … يوم", "… दिन बाद सत्र भूल जाएँ"),
    "diary_keep_hint": (
        "0 = keep them for good. What is forgotten cannot be brought back.", "0 = für immer behalten. Vergessenes lässt sich nicht zurückholen.", "0 = les garder pour toujours. Ce qui est oublié ne peut pas revenir.", "0 = guardarlas para siempre. Lo olvidado no se puede recuperar.", "0 = conservale per sempre. Ciò che è dimenticato non si recupera.", "0 = guardar para sempre. O que foi esquecido não volta.", "0 = voor altijd bewaren. Wat vergeten is, komt niet terug.", "0 = zachowaj na zawsze. Zapomnianych nie da się przywrócić.", "0 = хранить всегда. Забытое нельзя вернуть.", "0 = зберігати завжди. Забуте не можна повернути.", "0 = hep sakla. Unutulan geri getirilemez.", "0 = ずっと残します。忘れたものは元に戻せません。", "0 = 永久保留。忘记的内容无法恢复。", "0 = 永久保留。忘記的內容無法復原。", "0 = 영원히 보관. 잊은 것은 되돌릴 수 없습니다.", "0 = الاحتفاظ بها دائمًا. ما يُنسى لا يمكن استرجاعه.", "0 = हमेशा रखें। भूला हुआ वापस नहीं आता।"),
    "diary_break": (
        "Remind me of a break after … minutes (0 = never)", "Nach … Minuten an eine Pause erinnern (0 = nie)", "Me rappeler une pause après … minutes (0 = jamais)", "Recordarme una pausa tras … minutos (0 = nunca)", "Ricordami una pausa dopo … minuti (0 = mai)", "Lembrar de uma pausa após … minutos (0 = nunca)", "Na … minuten aan een pauze herinneren (0 = nooit)", "Przypomnij o przerwie po … minutach (0 = nigdy)", "Напоминать о перерыве через … минут (0 = никогда)", "Нагадувати про перерву через … хвилин (0 = ніколи)", "… dakika sonra mola hatırlat (0 = hiç)", "… 分後に休憩を知らせる（0 = しない）", "… 分钟后提醒休息（0 = 从不）", "… 分鐘後提醒休息（0 = 從不）", "…분 후 휴식 알림(0 = 안 함)", "ذكّرني باستراحة بعد … دقيقة (0 = أبدًا)", "… मिनट बाद ब्रेक याद दिलाएँ (0 = कभी नहीं)"),
    "diary_break_again": (
        "… and again every … minutes (0 = only once)", "… und wieder alle … Minuten (0 = nur einmal)", "… et encore toutes les … minutes (0 = une seule fois)", "… y otra vez cada … minutos (0 = solo una vez)", "… e di nuovo ogni … minuti (0 = una volta sola)", "… e de novo a cada … minutos (0 = só uma vez)", "… en opnieuw elke … minuten (0 = maar één keer)", "… i znowu co … minut (0 = tylko raz)", "… и снова каждые … минут (0 = только один раз)", "… і знову кожні … хвилин (0 = лише раз)", "… ve her … dakikada bir yeniden (0 = yalnızca bir kez)", "… その後 … 分ごとに再通知（0 = 1 回だけ）", "… 之后每 … 分钟再提醒（0 = 只一次）", "… 之後每 … 分鐘再提醒（0 = 只一次）", "… 이후 …분마다 다시(0 = 한 번만)", "… ثم كل … دقيقة من جديد (0 = مرة واحدة فقط)", "… और फिर हर … मिनट पर (0 = सिर्फ़ एक बार)"),
    "diary_limit": (
        "Tell me when I have played … minutes on one day (0 = never)", "Bescheid geben, wenn ich an einem Tag … Minuten gespielt habe (0 = nie)", "Me prévenir quand j'ai joué … minutes dans la journée (0 = jamais)", "Avisarme cuando haya jugado … minutos en un día (0 = nunca)", "Avvisami quando ho giocato … minuti in un giorno (0 = mai)", "Avisar quando eu tiver jogado … minutos em um dia (0 = nunca)", "Melden als ik op één dag … minuten heb gespeeld (0 = nooit)", "Powiadom, gdy zagram … minut jednego dnia (0 = nigdy)", "Сообщить, когда за день сыграно … минут (0 = никогда)", "Повідомити, коли за день зіграно … хвилин (0 = ніколи)", "Bir günde … dakika oynadığımda haber ver (0 = hiç)", "1 日に … 分遊んだら知らせる（0 = しない）", "一天玩满 … 分钟时告诉我（0 = 从不）", "一天玩滿 … 分鐘時告訴我（0 = 從不）", "하루에 …분 플레이하면 알림(0 = 안 함)", "أخبرني عندما ألعب … دقيقة في يوم واحد (0 = أبدًا)", "एक दिन में … मिनट खेलने पर बताएँ (0 = कभी नहीं)"),
    "diary_report": (
        "Sum up", "Zusammenfassung schicken", "Envoyer un résumé", "Enviar un resumen", "Invia un riepilogo", "Enviar um resumo", "Samenvatting sturen", "Wysyłaj podsumowanie", "Присылать итоги", "Надсилати підсумки", "Özet gönder", "まとめを送る", "发送总结", "傳送總結", "요약 보내기", "إرسال ملخص", "सारांश भेजें"),
    "diary_report_none": (
        "Never", "Nie", "Jamais", "Nunca", "Mai", "Nunca", "Nooit", "Nigdy", "Никогда", "Ніколи", "Hiçbir zaman", "しない", "从不", "從不", "안 함", "أبدًا", "कभी नहीं"),
    "diary_report_week": (
        "Every week, on Monday", "Jede Woche, am Montag", "Chaque semaine, le lundi", "Cada semana, el lunes", "Ogni settimana, il lunedì", "Toda semana, na segunda-feira", "Elke week, op maandag", "Co tydzień, w poniedziałek", "Каждую неделю, в понедельник", "Щотижня, у понеділок", "Her hafta, pazartesi", "毎週月曜日", "每周一", "每週一", "매주 월요일", "كل أسبوع، يوم الاثنين", "हर हफ़्ते, सोमवार को"),
    "diary_report_month": (
        "Every month, on the first", "Jeden Monat, am Ersten", "Chaque mois, le premier", "Cada mes, el día uno", "Ogni mese, il primo", "Todo mês, no dia primeiro", "Elke maand, op de eerste", "Co miesiąc, pierwszego", "Каждый месяц, первого числа", "Щомісяця, першого числа", "Her ay, ayın ilk günü", "毎月 1 日", "每月一号", "每月一號", "매월 1일", "كل شهر، في اليوم الأول", "हर महीने, पहली तारीख को"),
    "diary_hour": (
        "Summary not before … o'clock", "Zusammenfassung nicht vor … Uhr", "Résumé pas avant … heures", "Resumen no antes de las …", "Riepilogo non prima delle ore …", "Resumo não antes das … horas", "Samenvatting niet vóór … uur", "Podsumowanie nie przed godziną …", "Итоги не раньше … часов", "Підсумки не раніше … години", "Özet saat …'den önce gelmesin", "まとめは … 時以降", "总结不早于 … 点", "總結不早於 … 點", "요약은 …시 이후", "الملخص ليس قبل الساعة …", "सारांश … बजे से पहले नहीं"),
    "diary_show": (
        "Open the diary", "Tagebuch öffnen", "Ouvrir le journal", "Abrir el diario", "Apri il diario", "Abrir o diário", "Dagboek openen", "Otwórz dziennik", "Открыть дневник", "Відкрити щоденник", "Günlüğü aç", "日記を開く", "打开日记", "開啟日記", "일기 열기", "فتح اليوميات", "डायरी खोलें"),
    "diary_look": (
        "Work out the real hours anew", "Echte Stunden neu ausrechnen", "Recalculer les heures réelles", "Recalcular las horas reales", "Ricalcola le ore reali", "Recalcular as horas reais", "Echte uren opnieuw berekenen", "Przelicz prawdziwe godziny", "Пересчитать настоящие часы", "Перерахувати справжні години", "Gerçek saatleri yeniden hesapla", "実際の時間を計算し直す", "重新计算真实时长", "重新計算真實時數", "실제 시간 다시 계산", "إعادة حساب الساعات الفعلية", "असली घंटे फिर से गिनें"),
    "diary_off": (
        "The diary is switched off, nothing is being noted.", "Das Tagebuch ist ausgeschaltet, es wird nichts mitgeschrieben.", "Le journal est désactivé, rien n'est noté.", "El diario está desactivado, no se anota nada.", "Il diario è disattivato, non viene annotato nulla.", "O diário está desligado, nada é anotado.", "Het dagboek staat uit, er wordt niets genoteerd.", "Dziennik jest wyłączony, nic nie jest zapisywane.", "Дневник выключен, ничего не записывается.", "Щоденник вимкнено, нічого не записується.", "Günlük kapalı, hiçbir şey not edilmiyor.", "日記はオフです。何も記録していません。", "日记已关闭，不会记录任何内容。", "日記已關閉，不會記錄任何內容。", "일기가 꺼져 있어 아무것도 기록하지 않습니다.", "اليوميات متوقفة، ولا يُدوَّن شيء.", "डायरी बंद है, कुछ भी नहीं लिखा जा रहा।"),
    "diary_no_watch": (
        "On this system Steam does not say which game is running, so no sessions can be noted. The real hours of the library work all the same.",
        "Auf diesem System verrät Steam nicht, welches Spiel läuft, deshalb lassen sich keine Sitzungen mitschreiben. Die echten Stunden der Bibliothek gehen trotzdem.",
        "Sur ce système, Steam ne dit pas quel jeu tourne, aucune session ne peut donc être notée. Les heures réelles de la bibliothèque fonctionnent quand même.",
        "En este sistema Steam no dice qué juego está abierto, así que no se pueden anotar sesiones. Las horas reales de la biblioteca funcionan igualmente.",
        "Su questo sistema Steam non dice quale gioco è in esecuzione, quindi non si possono annotare sessioni. Le ore reali della libreria funzionano comunque.",
        "Neste sistema o Steam não diz qual jogo está aberto, então não dá para anotar sessões. As horas reais da biblioteca funcionam mesmo assim.",
        "Op dit systeem zegt Steam niet welke game draait, dus er kunnen geen sessies worden genoteerd. De echte uren van de bibliotheek werken wel.",
        "W tym systemie Steam nie mówi, która gra działa, więc sesji nie da się zapisywać. Prawdziwe godziny biblioteki działają mimo to.",
        "В этой системе Steam не сообщает, какая игра запущена, поэтому сеансы записать нельзя. Настоящие часы библиотеки всё равно работают.",
        "У цій системі Steam не повідомляє, яка гра запущена, тому сеанси записати не можна. Справжні години бібліотеки однаково працюють.",
        "Bu sistemde Steam hangi oyunun çalıştığını söylemez, bu yüzden oturumlar not edilemez. Kütüphanenin gerçek saatleri yine de çalışır.",
        "このシステムでは、どのゲームが動いているかを Steam が教えないため、セッションを記録できません。ライブラリの実際の時間は使えます。",
        "在此系统上，Steam 不会说明正在运行哪个游戏，因此无法记录每次游玩。游戏库的真实时长仍然可用。",
        "在此系統上，Steam 不會說明正在執行哪款遊戲，因此無法記錄每次遊玩。遊戲庫的真實時數仍然可用。",
        "이 시스템에서는 Steam이 어떤 게임이 실행 중인지 알려 주지 않아 세션을 기록할 수 없습니다. 라이브러리의 실제 시간은 그대로 볼 수 있습니다.",
        "على هذا النظام لا يخبر Steam أي لعبة تعمل، لذلك لا يمكن تدوين الجلسات. أما الساعات الفعلية للمكتبة فتعمل مع ذلك.",
        "इस सिस्टम पर Steam नहीं बताता कि कौन-सा गेम चल रहा है, इसलिए सत्र नहीं लिखे जा सकते। लाइब्रेरी के असली घंटे फिर भी चलते हैं।"),
    "diary_now": (
        "Running now: {name}, since {at} ({time})", "Läuft gerade: {name}, seit {at} Uhr ({time})", "En cours : {name}, depuis {at} ({time})", "En marcha: {name}, desde las {at} ({time})", "In corso: {name}, dalle {at} ({time})", "Aberto agora: {name}, desde {at} ({time})", "Draait nu: {name}, sinds {at} ({time})", "Teraz działa: {name}, od {at} ({time})", "Сейчас запущено: {name}, с {at} ({time})", "Зараз запущено: {name}, з {at} ({time})", "Şu an çalışıyor: {name}, {at} saatinden beri ({time})", "プレイ中：{name}、{at} から（{time}）", "正在运行：{name}，从 {at} 开始（{time}）", "正在執行：{name}，從 {at} 開始（{time}）", "실행 중: {name}, {at}부터({time})", "يعمل الآن: {name}، منذ {at} ({time})", "अभी चल रहा है: {name}, {at} से ({time})"),
    "diary_since": (
        "The diary began on {date}.", "Das Tagebuch läuft seit {date}.", "Le journal a commencé le {date}.", "El diario empezó el {date}.", "Il diario è iniziato il {date}.", "O diário começou em {date}.", "Het dagboek loopt sinds {date}.", "Dziennik prowadzony od {date}.", "Дневник ведётся с {date}.", "Щоденник ведеться з {date}.", "Günlük {date} tarihinde başladı.", "日記の開始日：{date}", "日记始于 {date}。", "日記始於 {date}。", "일기 시작일: {date}", "بدأت اليوميات في {date}.", "डायरी {date} को शुरू हुई।"),
    "diary_empty": (
        "Nothing played yourself in this time.", "In dieser Zeit nichts selbst gespielt.", "Rien joué toi-même pendant cette période.", "En este tiempo no has jugado a nada tú mismo.", "In questo periodo non hai giocato di persona.", "Nada jogado por você neste período.", "In deze tijd niets zelf gespeeld.", "W tym czasie nic nie było grane osobiście.", "За это время сами вы ни во что не играли.", "За цей час самі ви ні в що не грали.", "Bu sürede kendin hiçbir şey oynamadın.", "この期間に自分で遊んだゲームはありません。", "这段时间没有亲自玩过游戏。", "這段時間沒有親自玩過遊戲。", "이 기간에 직접 플레이한 게임이 없습니다.", "لم تلعب شيئًا بنفسك في هذه المدة.", "इस समय में आपने खुद कुछ नहीं खेला।"),
    "diary_sum": (
        "Played yourself: {time}", "Selbst gespielt: {time}", "Joué toi-même : {time}", "Jugado por ti: {time}", "Giocato di persona: {time}", "Jogado por você: {time}", "Zelf gespeeld: {time}", "Grane osobiście: {time}", "Сыграно лично: {time}", "Зіграно особисто: {time}", "Kendin oynadın: {time}", "自分で遊んだ時間：{time}", "亲自游玩：{time}", "親自遊玩：{time}", "직접 플레이: {time}", "لعبت بنفسك: {time}", "खुद खेला: {time}"),
    "diary_sum_days": (
        "days with playing: {n}", "Tage mit Spielen: {n}", "jours avec jeu : {n}", "días con juego: {n}", "giorni con gioco: {n}", "dias com jogo: {n}", "dagen met spelen: {n}", "dni z graniem: {n}", "дней с игрой: {n}", "днів із грою: {n}", "oynanan gün: {n}", "遊んだ日数：{n}", "游玩天数：{n}", "遊玩天數：{n}", "플레이한 날: {n}", "أيام اللعب: {n}", "खेल वाले दिन: {n}"),
    "diary_sum_longest": (
        "longest session: {time}", "längste Sitzung: {time}", "session la plus longue : {time}", "sesión más larga: {time}", "sessione più lunga: {time}", "sessão mais longa: {time}", "langste sessie: {time}", "najdłuższa sesja: {time}", "самый долгий сеанс: {time}", "найдовший сеанс: {time}", "en uzun oturum: {time}", "最長セッション：{time}", "最长一次：{time}", "最長一次：{time}", "가장 긴 세션: {time}", "أطول جلسة: {time}", "सबसे लंबा सत्र: {time}"),
    "diary_sum_before": (
        "the same time before: {time}", "im gleichen Zeitraum davor: {time}", "sur la période précédente : {time}", "en el periodo anterior: {time}", "nel periodo precedente: {time}", "no período anterior: {time}", "in de periode ervoor: {time}", "w poprzednim okresie: {time}", "за предыдущий такой же срок: {time}", "за попередній такий самий строк: {time}", "önceki aynı sürede: {time}", "その前の同じ期間：{time}", "上一个同样长的时段：{time}", "上一個同樣長的時段：{time}", "이전 같은 기간: {time}", "في المدة المماثلة السابقة: {time}", "इससे पहले के उतने ही समय में: {time}"),
    "diary_library": (
        "Your whole library: Steam says {total} h, {idled} h of that were idled, {own} h are left as really played.",
        "Deine ganze Bibliothek: Steam sagt {total} h, davon sind {idled} h geidlet, übrig bleiben {own} h wirklich gespielt.",
        "Toute ta bibliothèque : Steam dit {total} h, dont {idled} h en idle, il reste {own} h vraiment jouées.",
        "Toda tu biblioteca: Steam dice {total} h, de ellas {idled} h en idle, quedan {own} h jugadas de verdad.",
        "Tutta la tua libreria: Steam dice {total} h, di cui {idled} h in idle, restano {own} h davvero giocate.",
        "Toda a sua biblioteca: o Steam diz {total} h, das quais {idled} h em idle, sobram {own} h jogadas de verdade.",
        "Je hele bibliotheek: Steam zegt {total} u, daarvan zijn {idled} u geïdled, blijft {own} u echt gespeeld.",
        "Cała biblioteka: Steam podaje {total} h, z tego {idled} h to idling, zostaje {own} h naprawdę grane.",
        "Вся библиотека: Steam показывает {total} ч, из них {idled} ч айдла, остаётся {own} ч настоящей игры.",
        "Уся бібліотека: Steam показує {total} год, з них {idled} год айдлу, лишається {own} год справжньої гри.",
        "Tüm kütüphanen: Steam {total} sa diyor, bunun {idled} saati idle, geriye gerçekten oynanan {own} sa kalıyor.",
        "ライブラリ全体：Steam の表示は {total} 時間、うち放置が {idled} 時間、実際に遊んだのは {own} 時間です。",
        "整个游戏库：Steam 显示 {total} 小时，其中挂机 {idled} 小时，真正游玩的剩 {own} 小时。",
        "整個遊戲庫：Steam 顯示 {total} 小時，其中掛機 {idled} 小時，真正遊玩的剩 {own} 小時。",
        "전체 라이브러리: Steam은 {total}시간, 그중 방치 {idled}시간, 실제 플레이는 {own}시간입니다.",
        "مكتبتك كلها: يقول Steam {total} س، منها {idled} س تشغيل خامل، ويبقى {own} س من اللعب الفعلي.",
        "आपकी पूरी लाइब्रेरी: Steam {total} घं बताता है, उसमें {idled} घं आइडल हैं, असल में खेले गए {own} घं बचते हैं।"),
    "diary_library_since": (
        "Idling before {date} is not known and counts as played.", "Idlen vor dem {date} ist nicht bekannt und zählt als gespielt.", "L'idle d'avant le {date} n'est pas connu et compte comme joué.", "El idle anterior al {date} no se conoce y cuenta como jugado.", "L'idle prima del {date} non è noto e conta come giocato.", "O idle antes de {date} não é conhecido e conta como jogado.", "Idlen van vóór {date} is niet bekend en telt als gespeeld.", "Idling sprzed {date} nie jest znany i liczy się jako granie.", "Айдл до {date} неизвестен и считается игрой.", "Айдл до {date} невідомий і рахується як гра.", "{date} öncesindeki idle bilinmiyor ve oynanmış sayılır.", "{date} より前の放置は不明なため、プレイとして数えます。", "{date} 之前的挂机未知，按游玩计算。", "{date} 之前的掛機未知，按遊玩計算。", "{date} 이전의 방치는 알 수 없어 플레이로 셉니다.", "التشغيل الخامل قبل {date} غير معروف ويُحتسب لعبًا.", "{date} से पहले का आइडल पता नहीं है और खेला हुआ गिना जाता है।"),
    "diary_break_text": (
        "You have been playing for {time} without a longer break. Stretch, drink something, the game waits.", "Du spielst seit {time} ohne längere Pause. Strecken, was trinken, das Spiel läuft nicht weg.", "Tu joues depuis {time} sans vraie pause. Étire-toi, bois quelque chose, le jeu attendra.", "Llevas {time} jugando sin una pausa larga. Estírate, bebe algo, el juego espera.", "Giochi da {time} senza una vera pausa. Sgranchisciti, bevi qualcosa, il gioco aspetta.", "Você está jogando há {time} sem uma pausa maior. Alongue-se, beba algo, o jogo espera.", "Je speelt al {time} zonder echte pauze. Strek je uit, drink wat, de game wacht wel.", "Grasz od {time} bez dłuższej przerwy. Rozciągnij się, napij się czegoś, gra poczeka.", "Вы играете уже {time} без долгого перерыва. Разомнитесь, попейте, игра подождёт.", "Ви граєте вже {time} без довгої перерви. Розімніться, попийте, гра почекає.", "{time} süredir uzun bir ara vermeden oynuyorsun. Biraz esne, bir şeyler iç, oyun bekler.", "長い休憩なしで {time} 遊んでいます。体を伸ばして、何か飲みましょう。ゲームは逃げません。", "你已经连续玩了 {time}，没有好好休息。伸展一下，喝点东西，游戏会等你。", "你已經連續玩了 {time}，沒有好好休息。伸展一下，喝點東西，遊戲會等你。", "긴 휴식 없이 {time} 동안 플레이했습니다. 스트레칭하고 물 한잔 드세요. 게임은 기다려 줍니다.", "تلعب منذ {time} دون استراحة طويلة. تمدّد واشرب شيئًا، فاللعبة تنتظر.", "आप {time} से बिना लंबे ब्रेक के खेल रहे हैं। थोड़ा स्ट्रेच करें, कुछ पिएँ, गेम इंतज़ार करेगा।"),
    "diary_limit_text": (
        "Played today: {time}. That was the limit you set yourself.", "Heute gespielt: {time}. Das war die Grenze, die du dir gesetzt hast.", "Joué aujourd'hui : {time}. C'était la limite que tu t'étais fixée.", "Jugado hoy: {time}. Ese era el límite que te pusiste.", "Giocato oggi: {time}. Era il limite che ti eri dato.", "Jogado hoje: {time}. Esse era o limite que você definiu.", "Vandaag gespeeld: {time}. Dat was de grens die je jezelf had gesteld.", "Dziś zagrane: {time}. To był limit, który sobie ustawiono.", "Сыграно сегодня: {time}. Это был установленный вами предел.", "Зіграно сьогодні: {time}. Це була встановлена вами межа.", "Bugün oynanan: {time}. Kendine koyduğun sınır buydu.", "今日のプレイ時間：{time}。自分で決めた上限です。", "今天已玩：{time}。这是你给自己定的上限。", "今天已玩：{time}。這是你給自己定的上限。", "오늘 플레이: {time}. 스스로 정한 한도입니다.", "لعبت اليوم: {time}. كان هذا الحد الذي وضعته لنفسك.", "आज खेला: {time}। यही सीमा आपने खुद तय की थी।"),
    "diary_report_text_week": (
        "Last week: {time} played yourself, days with playing: {days}.", "Letzte Woche: {time} selbst gespielt, Tage mit Spielen: {days}.", "Semaine dernière : {time} joué toi-même, jours avec jeu : {days}.", "La semana pasada: {time} jugados por ti, días con juego: {days}.", "Settimana scorsa: {time} giocati di persona, giorni con gioco: {days}.", "Semana passada: {time} jogados por você, dias com jogo: {days}.", "Vorige week: {time} zelf gespeeld, dagen met spelen: {days}.", "Zeszły tydzień: {time} grane osobiście, dni z graniem: {days}.", "Прошлая неделя: сыграно лично {time}, дней с игрой: {days}.", "Минулий тиждень: зіграно особисто {time}, днів із грою: {days}.", "Geçen hafta: kendin {time} oynadın, oynanan gün: {days}.", "先週：自分で遊んだ時間 {time}、遊んだ日数 {days}。", "上周：亲自游玩 {time}，游玩天数 {days}。", "上週：親自遊玩 {time}，遊玩天數 {days}。", "지난주: 직접 플레이 {time}, 플레이한 날 {days}.", "الأسبوع الماضي: لعبت بنفسك {time}، أيام اللعب: {days}.", "पिछला हफ़्ता: खुद {time} खेला, खेल वाले दिन: {days}।"),
    "diary_report_text_month": (
        "Last month: {time} played yourself, days with playing: {days}.", "Letzter Monat: {time} selbst gespielt, Tage mit Spielen: {days}.", "Mois dernier : {time} joué toi-même, jours avec jeu : {days}.", "El mes pasado: {time} jugados por ti, días con juego: {days}.", "Mese scorso: {time} giocati di persona, giorni con gioco: {days}.", "Mês passado: {time} jogados por você, dias com jogo: {days}.", "Vorige maand: {time} zelf gespeeld, dagen met spelen: {days}.", "Zeszły miesiąc: {time} grane osobiście, dni z graniem: {days}.", "Прошлый месяц: сыграно лично {time}, дней с игрой: {days}.", "Минулий місяць: зіграно особисто {time}, днів із грою: {days}.", "Geçen ay: kendin {time} oynadın, oynanan gün: {days}.", "先月：自分で遊んだ時間 {time}、遊んだ日数 {days}。", "上个月：亲自游玩 {time}，游玩天数 {days}。", "上個月：親自遊玩 {time}，遊玩天數 {days}。", "지난달: 직접 플레이 {time}, 플레이한 날 {days}.", "الشهر الماضي: لعبت بنفسك {time}، أيام اللعب: {days}.", "पिछला महीना: खुद {time} खेला, खेल वाले दिन: {days}।"),
    "diary_plain": (
        "The summary of your play diary is there.", "Die Zusammenfassung deines Spieltagebuchs ist da.", "Le résumé de ton journal de jeu est là.", "El resumen de tu diario de juego está listo.", "Il riepilogo del tuo diario di gioco è pronto.", "O resumo do seu diário de jogo está pronto.", "De samenvatting van je speeldagboek is er.", "Podsumowanie twojego dziennika gry jest gotowe.", "Итоги вашего дневника игр готовы.", "Підсумки вашого щоденника ігор готові.", "Oyun günlüğünün özeti hazır.", "プレイ日記のまとめができました。", "你的游戏日记总结已生成。", "你的遊戲日記總結已產生。", "플레이 일기 요약이 도착했습니다.", "ملخص يوميات لعبك جاهز.", "आपकी खेल डायरी का सारांश तैयार है।"),
    "diary_period_today": (
        "Today", "Heute", "Aujourd'hui", "Hoy", "Oggi", "Hoje", "Vandaag", "Dziś", "Сегодня", "Сьогодні", "Bugün", "今日", "今天", "今天", "오늘", "اليوم", "आज"),
    "diary_period_week": (
        "7 days", "7 Tage", "7 jours", "7 días", "7 giorni", "7 dias", "7 dagen", "7 dni", "7 дней", "7 днів", "7 gün", "7 日間", "7 天", "7 天", "7일", "7 أيام", "7 दिन"),
    "diary_period_month": (
        "30 days", "30 Tage", "30 jours", "30 días", "30 giorni", "30 dias", "30 dagen", "30 dni", "30 дней", "30 днів", "30 gün", "30 日間", "30 天", "30 天", "30일", "30 يومًا", "30 दिन"),
    "diary_period_year": (
        "One year", "Ein Jahr", "Un an", "Un año", "Un anno", "Um ano", "Eén jaar", "Rok", "Год", "Рік", "Bir yıl", "1 年", "一年", "一年", "1년", "سنة", "एक साल"),
    "diary_period_all": (
        "Everything", "Alles", "Tout", "Todo", "Tutto", "Tudo", "Alles", "Wszystko", "Всё", "Усе", "Hepsi", "すべて", "全部", "全部", "전체", "الكل", "सब कुछ"),
    "diary_show_games": (
        "Games", "Spiele", "Jeux", "Juegos", "Giochi", "Jogos", "Games", "Gry", "Игры", "Ігри", "Oyunlar", "ゲーム", "游戏", "遊戲", "게임", "الألعاب", "गेम"),
    "diary_show_days": (
        "Days", "Tage", "Jours", "Días", "Giorni", "Dias", "Dagen", "Dni", "Дни", "Дні", "Günler", "日", "日期", "日期", "날짜", "الأيام", "दिन"),
    "diary_show_sessions": (
        "Sessions", "Sitzungen", "Sessions", "Sesiones", "Sessioni", "Sessões", "Sessies", "Sesje", "Сеансы", "Сеанси", "Oturumlar", "セッション", "每次游玩", "每次遊玩", "세션", "الجلسات", "सत्र"),
    "diary_show_library": (
        "Real hours of the library", "Echte Stunden der Bibliothek", "Heures réelles de la bibliothèque", "Horas reales de la biblioteca", "Ore reali della libreria", "Horas reais da biblioteca", "Echte uren van de bibliotheek", "Prawdziwe godziny biblioteki", "Настоящие часы библиотеки", "Справжні години бібліотеки", "Kütüphanenin gerçek saatleri", "ライブラリの実際の時間", "游戏库的真实时长", "遊戲庫的真實時數", "라이브러리의 실제 시간", "الساعات الفعلية للمكتبة", "लाइब्रेरी के असली घंटे"),
    "diary_col_time": (
        "Played", "Gespielt", "Joué", "Jugado", "Giocato", "Jogado", "Gespeeld", "Zagrane", "Сыграно", "Зіграно", "Oynandı", "プレイ時間", "游玩时长", "遊玩時數", "플레이", "مدة اللعب", "खेला"),
    "diary_col_sessions": (
        "Sessions", "Sitzungen", "Sessions", "Sesiones", "Sessioni", "Sessões", "Sessies", "Sesje", "Сеансы", "Сеанси", "Oturum", "回数", "次数", "次數", "세션", "الجلسات", "सत्र"),
    "diary_col_longest": (
        "Longest session", "Längste Sitzung", "Plus longue", "Más larga", "Più lunga", "Mais longa", "Langste sessie", "Najdłuższa", "Самый долгий", "Найдовший", "En uzun", "最長", "最长一次", "最長一次", "가장 긴 세션", "أطول جلسة", "सबसे लंबा"),
    "diary_col_last": (
        "Last played", "Zuletzt gespielt", "Dernière partie", "Última vez", "Ultima partita", "Última vez", "Laatst gespeeld", "Ostatnio grane", "Последняя игра", "Остання гра", "Son oynama", "最後のプレイ", "上次游玩", "上次遊玩", "마지막 플레이", "آخر لعب", "आख़िरी बार"),
    "diary_col_own": (
        "Real hours in all", "Echte Stunden gesamt", "Heures réelles au total", "Horas reales en total", "Ore reali in totale", "Horas reais no total", "Echte uren totaal", "Prawdziwe godziny łącznie", "Настоящие часы всего", "Справжні години загалом", "Toplam gerçek saat", "実際の合計時間", "真实总时长", "真實總時數", "실제 총 시간", "إجمالي الساعات الفعلية", "कुल असली घंटे"),
    "diary_col_idled": (
        "Of that idled", "Davon geidlet", "Dont idle", "De ello, idle", "Di cui idle", "Disso, idle", "Waarvan geïdled", "W tym idling", "Из них айдл", "З них айдл", "Bunun idle kısmı", "うち放置", "其中挂机", "其中掛機", "그중 방치", "منها تشغيل خامل", "इसमें से आइडल"),
    "diary_col_steam": (
        "Hours at Steam", "Stunden bei Steam", "Heures chez Steam", "Horas en Steam", "Ore su Steam", "Horas no Steam", "Uren bij Steam", "Godziny na Steam", "Часы в Steam", "Години у Steam", "Steam'deki saatler", "Steam での時間", "Steam 时长", "Steam 時數", "Steam 시간", "الساعات في Steam", "Steam पर घंटे"),
    "diary_col_day": (
        "Day", "Tag", "Jour", "Día", "Giorno", "Dia", "Dag", "Dzień", "День", "День", "Gün", "日付", "日期", "日期", "날짜", "اليوم", "दिन"),
    "diary_col_games": (
        "Games", "Spiele", "Jeux", "Juegos", "Giochi", "Jogos", "Games", "Gry", "Игры", "Ігри", "Oyunlar", "ゲーム", "游戏", "遊戲", "게임", "الألعاب", "गेम"),
    "diary_col_start": (
        "Began", "Begonnen", "Début", "Empezó", "Inizio", "Início", "Begonnen", "Początek", "Начало", "Початок", "Başladı", "開始", "开始", "開始", "시작", "البداية", "शुरू"),
    "diary_col_end": (
        "Ended", "Beendet", "Fin", "Terminó", "Fine", "Fim", "Geëindigd", "Koniec", "Конец", "Кінець", "Bitti", "終了", "结束", "結束", "종료", "النهاية", "ख़त्म"),
    "diary_delete": (
        "Delete sessions", "Sitzungen löschen", "Supprimer les sessions", "Borrar sesiones", "Elimina sessioni", "Excluir sessões", "Sessies verwijderen", "Usuń sesje", "Удалить сеансы", "Видалити сеанси", "Oturumları sil", "セッションを削除", "删除记录", "刪除記錄", "세션 삭제", "حذف الجلسات", "सत्र हटाएँ"),
    "diary_first": (
        "Select a session in the list first.", "Markiere zuerst eine Sitzung in der Liste.", "Sélectionne d'abord une session dans la liste.", "Marca primero una sesión en la lista.", "Seleziona prima una sessione nell'elenco.", "Selecione primeiro uma sessão na lista.", "Selecteer eerst een sessie in de lijst.", "Najpierw zaznacz sesję na liście.", "Сначала выберите сеанс в списке.", "Спершу виберіть сеанс у списку.", "Önce listeden bir oturum seç.", "先にリストでセッションを選んでください。", "请先在列表中选择一条记录。", "請先在列表中選擇一筆記錄。", "먼저 목록에서 세션을 선택하세요.", "حدّد أولًا جلسة في القائمة.", "पहले सूची में कोई सत्र चुनें।"),
    "diary_ask": (
        "Delete the marked sessions ({n}) from the diary? They cannot be brought back. Steam's own hours stay as they are.",
        "Die markierten Sitzungen ({n}) aus dem Tagebuch löschen? Sie lassen sich nicht zurückholen. Steams eigene Stunden bleiben, wie sie sind.",
        "Supprimer du journal les sessions sélectionnées ({n}) ? Elles ne pourront pas revenir. Les heures de Steam restent inchangées.",
        "¿Borrar del diario las sesiones marcadas ({n})? No se pueden recuperar. Las horas de Steam no cambian.",
        "Eliminare dal diario le sessioni selezionate ({n})? Non si possono recuperare. Le ore di Steam restano come sono.",
        "Excluir do diário as sessões marcadas ({n})? Elas não voltam. As horas do Steam ficam como estão.",
        "De gemarkeerde sessies ({n}) uit het dagboek verwijderen? Ze komen niet terug. Steams eigen uren blijven zoals ze zijn.",
        "Usunąć zaznaczone sesje ({n}) z dziennika? Nie da się ich przywrócić. Godziny na Steam pozostaną bez zmian.",
        "Удалить выбранные сеансы ({n}) из дневника? Вернуть их нельзя. Часы в Steam не изменятся.",
        "Видалити вибрані сеанси ({n}) зі щоденника? Повернути їх не можна. Години у Steam не зміняться.",
        "Seçili oturumlar ({n}) günlükten silinsin mi? Geri getirilemezler. Steam'in kendi saatleri olduğu gibi kalır.",
        "選んだセッション（{n}）を日記から削除しますか？元に戻せません。Steam の時間は変わりません。",
        "从日记中删除所选记录（{n}）？删除后无法恢复。Steam 自己的时长不变。",
        "從日記中刪除所選記錄（{n}）？刪除後無法復原。Steam 自己的時數不變。",
        "선택한 세션({n})을 일기에서 삭제할까요? 되돌릴 수 없습니다. Steam의 시간은 그대로입니다.",
        "هل تريد حذف الجلسات المحددة ({n}) من اليوميات؟ لا يمكن استرجاعها. تبقى ساعات Steam كما هي.",
        "चुने हुए सत्र ({n}) डायरी से हटाएँ? वे वापस नहीं आएँगे। Steam के अपने घंटे वैसे ही रहेंगे।"),
    "diary_reading": (
        "Working out the real hours …", "Die echten Stunden werden ausgerechnet …", "Calcul des heures réelles …", "Calculando las horas reales …", "Calcolo delle ore reali …", "Calculando as horas reais …", "De echte uren worden berekend …", "Obliczanie prawdziwych godzin …", "Считаются настоящие часы …", "Обчислюються справжні години …", "Gerçek saatler hesaplanıyor …", "実際の時間を計算しています …", "正在计算真实时长……", "正在計算真實時數……", "실제 시간을 계산하는 중 …", "جارٍ حساب الساعات الفعلية …", "असली घंटे गिने जा रहे हैं …"),
    "diary_failed": (
        "The hours of your library are not there yet. Load the game list on the PC, then look again.",
        "Die Stunden deiner Bibliothek sind noch nicht da. Lade am PC die Spieleliste und sieh dann noch einmal nach.",
        "Les heures de ta bibliothèque ne sont pas encore là. Charge la liste des jeux sur le PC, puis regarde à nouveau.",
        "Las horas de tu biblioteca aún no están. Carga la lista de juegos en el PC y vuelve a mirar.",
        "Le ore della tua libreria non ci sono ancora. Carica l'elenco dei giochi sul PC, poi guarda di nuovo.",
        "As horas da sua biblioteca ainda não chegaram. Carregue a lista de jogos no PC e olhe de novo.",
        "De uren van je bibliotheek zijn er nog niet. Laad de gamelijst op de pc en kijk dan opnieuw.",
        "Godzin twojej biblioteki jeszcze nie ma. Wczytaj listę gier na PC i sprawdź ponownie.",
        "Часов вашей библиотеки пока нет. Загрузите список игр на ПК и посмотрите ещё раз.",
        "Годин вашої бібліотеки ще немає. Завантажте список ігор на ПК і подивіться ще раз.",
        "Kütüphanenin saatleri henüz yok. Bilgisayarda oyun listesini yükle, sonra tekrar bak.",
        "ライブラリの時間がまだありません。PC でゲーム一覧を読み込んでから、もう一度確認してください。",
        "还没有游戏库的时长。请先在电脑上加载游戏列表，然后再查看。",
        "還沒有遊戲庫的時數。請先在電腦上載入遊戲清單，然後再查看。",
        "라이브러리 시간이 아직 없습니다. PC에서 게임 목록을 불러온 뒤 다시 확인하세요.",
        "ساعات مكتبتك غير متوفرة بعد. حمّل قائمة الألعاب على الحاسوب ثم انظر مرة أخرى.",
        "आपकी लाइब्रेरी के घंटे अभी नहीं आए हैं। PC पर गेम सूची लोड करें, फिर दोबारा देखें।"),
    "ph_diary": (
        "Who sees the play diary", "Wer das Spieltagebuch sieht", "Qui voit le journal de jeu", "Quién ve el diario de juego", "Chi vede il diario di gioco", "Quem vê o diário de jogo", "Wie het speeldagboek ziet", "Kto widzi dziennik gry", "Кто видит дневник игр", "Хто бачить щоденник ігор", "Oyun günlüğünü kim görür", "プレイ日記を見られる人", "谁能看到游戏日记", "誰能看到遊戲日記", "플레이 일기를 볼 수 있는 사람", "من يرى يوميات اللعب", "खेल डायरी कौन देखता है"),
    "ph_diary_hint": (
        "The phone gets when you played which game and for how long, and the real hours of your library. Nothing can be changed or deleted from the phone.",
        "Das Handy bekommt, wann du welches Spiel wie lange gespielt hast, und die echten Stunden deiner Bibliothek. Vom Handy aus lässt sich nichts ändern oder löschen.",
        "Le téléphone reçoit quand et combien de temps tu as joué à quel jeu, et les heures réelles de ta bibliothèque. Rien ne peut être modifié ou supprimé depuis le téléphone.",
        "El móvil recibe cuándo y cuánto has jugado a cada juego, y las horas reales de tu biblioteca. Desde el móvil no se puede cambiar ni borrar nada.",
        "Il telefono riceve quando e quanto hai giocato a ogni gioco, e le ore reali della tua libreria. Dal telefono non si può cambiare né eliminare nulla.",
        "O celular recebe quando e por quanto tempo você jogou cada jogo, e as horas reais da sua biblioteca. Nada pode ser alterado ou excluído pelo celular.",
        "De telefoon krijgt wanneer je welke game hoelang hebt gespeeld, en de echte uren van je bibliotheek. Vanaf de telefoon kan niets worden veranderd of verwijderd.",
        "Telefon dostaje informację, kiedy i jak długo grasz w którą grę, oraz prawdziwe godziny biblioteki. Z telefonu nie można niczego zmienić ani usunąć.",
        "Телефон получает, когда и сколько вы играли в какую игру, и настоящие часы библиотеки. С телефона ничего нельзя изменить или удалить.",
        "Телефон отримує, коли й скільки ви грали в яку гру, і справжні години бібліотеки. З телефона нічого не можна змінити чи видалити.",
        "Telefon, hangi oyunu ne zaman ve ne kadar oynadığını ve kütüphanenin gerçek saatlerini alır. Telefondan hiçbir şey değiştirilemez veya silinemez.",
        "スマホには、どのゲームをいつどれだけ遊んだかと、ライブラリの実際の時間が届きます。スマホからは変更も削除もできません。",
        "手机会收到你何时玩了哪个游戏、玩了多久，以及游戏库的真实时长。无法从手机更改或删除任何内容。",
        "手機會收到你何時玩了哪款遊戲、玩了多久，以及遊戲庫的真實時數。無法從手機變更或刪除任何內容。",
        "휴대폰은 어떤 게임을 언제 얼마나 플레이했는지와 라이브러리의 실제 시간을 받습니다. 휴대폰에서는 아무것도 바꾸거나 지울 수 없습니다.",
        "يتلقى الهاتف متى لعبت كل لعبة وكم من الوقت، والساعات الفعلية لمكتبتك. لا يمكن تغيير أو حذف أي شيء من الهاتف.",
        "फ़ोन को मिलता है कि आपने कौन-सा गेम कब और कितनी देर खेला, और लाइब्रेरी के असली घंटे। फ़ोन से कुछ भी बदला या हटाया नहीं जा सकता।"),
    "ph_no_diary": (
        "This phone may not see the play diary.", "Dieses Handy darf das Spieltagebuch nicht sehen.", "Ce téléphone ne peut pas voir le journal de jeu.", "Este móvil no puede ver el diario de juego.", "Questo telefono non può vedere il diario di gioco.", "Este celular não pode ver o diário de jogo.", "Deze telefoon mag het speeldagboek niet zien.", "Ten telefon nie może widzieć dziennika gry.", "Этому телефону нельзя видеть дневник игр.", "Цьому телефону не можна бачити щоденник ігор.", "Bu telefon oyun günlüğünü göremez.", "このスマホではプレイ日記を見られません。", "这部手机不能查看游戏日记。", "這支手機不能查看遊戲日記。", "이 휴대폰은 플레이 일기를 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية يوميات اللعب.", "यह फ़ोन खेल डायरी नहीं देख सकता।"),
}
TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
