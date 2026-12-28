"""Texts about games that lose their 100 % (v3.2.0), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "perfect_title": (
        "Lost 100 %", "Verlorene 100 %", "100 % perdus", "100 % perdidos", "100 % persi", "100 % perdidos", "Verloren 100 %", "Utracone 100 %",
        "Потерянные 100 %", "Втрачені 100 %", "Kaybedilen %100", "失われた 100 %", "丢失的 100 %", "失去的 100 %", "잃어버린 100 %", "ضاعت 100 %", "खोए हुए 100 %"),
    "perfect_btn": (
        "Lost 100 % ({n}) …", "Verlorene 100 % ({n}) …", "100 % perdus ({n}) …", "100 % perdidos ({n}) …", "100 % persi ({n}) …", "100 % perdidos ({n}) …",
        "Verloren 100 % ({n}) …", "Utracone 100 % ({n}) …", "Потерянные 100 % ({n}) …", "Втрачені 100 % ({n}) …", "Kaybedilen %100 ({n}) …", "失われた 100 % ({n}) …",
        "丢失的 100 % ({n}) …", "失去的 100 % ({n}) …", "잃어버린 100 % ({n}) …", "ضاعت 100 % ({n}) …", "खोए हुए 100 % ({n}) …"),
    "perfect_hint": (
        "A developer adds achievements to a game you finished long ago, and the game quietly drops below 100 %. The program remembers your perfect games, compares them with Steam and tells you when that happens. With a Web API key Steam itself is asked; without one only the files of the Steam client on this PC are read, so some changes show up late.",
        "Ein Entwickler reicht Achievements nach, und ein längst fertiges Spiel fällt still und leise unter 100 %. Das Programm merkt sich deine perfekten Spiele, vergleicht sie mit Steam und sagt dir Bescheid. Mit einem Web-API-Key wird Steam direkt gefragt; ohne Key werden nur die Dateien des Steam-Clients auf diesem PC gelesen, dann fällt manche Änderung erst spät auf.",
        "Un développeur ajoute des succès à un jeu terminé depuis longtemps, et le jeu passe discrètement sous les 100 %. Le programme retient vos jeux parfaits, les compare avec Steam et vous prévient. Avec une clé Web API, Steam est interrogé directement ; sans clé, seuls les fichiers du client Steam sur ce PC sont lus, et certains changements apparaissent tard.",
        "Un desarrollador añade logros a un juego que terminaste hace tiempo, y el juego baja del 100 % sin avisar. El programa recuerda tus juegos perfectos, los compara con Steam y te avisa. Con una clave de Web API se pregunta directamente a Steam; sin ella solo se leen los archivos del cliente de Steam de este PC y algunos cambios se notan tarde.",
        "Uno sviluppatore aggiunge obiettivi a un gioco finito da tempo, e il gioco scende in silenzio sotto il 100 %. Il programma ricorda i tuoi giochi perfetti, li confronta con Steam e ti avvisa. Con una chiave Web API viene interrogato direttamente Steam; senza, si leggono solo i file del client Steam su questo PC e alcune modifiche si notano tardi.",
        "Um desenvolvedor adiciona conquistas a um jogo que você terminou há muito tempo, e o jogo cai abaixo de 100 % sem aviso. O programa lembra seus jogos perfeitos, compara com o Steam e avisa você. Com uma chave Web API o próprio Steam é consultado; sem ela, só os arquivos do cliente Steam neste PC são lidos, e algumas mudanças aparecem tarde.",
        "Een ontwikkelaar voegt achievements toe aan een game die je allang af had, en de game zakt stilletjes onder de 100 %. Het programma onthoudt je perfecte games, vergelijkt ze met Steam en waarschuwt je. Met een Web API-sleutel wordt Steam zelf gevraagd; zonder sleutel worden alleen de bestanden van de Steam-client op deze pc gelezen en valt een wijziging soms pas laat op.",
        "Twórca dodaje osiągnięcia do gry, którą dawno ukończyłeś, i gra po cichu spada poniżej 100 %. Program pamięta twoje perfekcyjne gry, porównuje je ze Steam i daje znać. Z kluczem Web API pytany jest sam Steam; bez klucza czytane są tylko pliki klienta Steam na tym PC, więc niektóre zmiany widać późno.",
        "Разработчик добавляет достижения в давно пройденную игру, и она незаметно опускается ниже 100 %. Программа помнит ваши идеальные игры, сравнивает их со Steam и сообщает об этом. С ключом Web API спрашивается сам Steam; без ключа читаются только файлы клиента Steam на этом ПК, и часть изменений видна с опозданием.",
        "Розробник додає досягнення до давно пройденої гри, і вона непомітно опускається нижче 100 %. Програма пам'ятає ваші ідеальні ігри, порівнює їх зі Steam і повідомляє про це. З ключем Web API запитується сам Steam; без ключа читаються лише файли клієнта Steam на цьому ПК, і частину змін видно із запізненням.",
        "Bir geliştirici çoktan bitirdiğiniz bir oyuna başarım ekler ve oyun sessizce %100'ün altına düşer. Program kusursuz oyunlarınızı hatırlar, Steam ile karşılaştırır ve size haber verir. Web API anahtarı varsa doğrudan Steam'e sorulur; yoksa yalnızca bu PC'deki Steam istemcisinin dosyaları okunur ve bazı değişiklikler geç fark edilir.",
        "ずっと前に制覇したゲームに開発者が実績を追加すると、ゲームは静かに 100 % を下回ります。このプログラムは制覇したゲームを覚え、Steam と比べて、そうなったらお知らせします。Web API キーがあれば Steam に直接問い合わせます。ない場合はこの PC の Steam クライアントのファイルだけを読むため、変化に気付くのが遅れることがあります。",
        "开发者给你早已完成的游戏新增了成就，游戏就悄悄掉到 100 % 以下。程序会记住你的完美游戏，与 Steam 对比，并在发生时告诉你。有 Web API 密钥时直接询问 Steam；没有密钥时只读取本机 Steam 客户端的文件，有些变化会较晚才发现。",
        "開發者為你早已完成的遊戲新增了成就，遊戲就悄悄掉到 100 % 以下。程式會記住你的完美遊戲，與 Steam 比對，並在發生時告訴你。有 Web API 金鑰時直接詢問 Steam；沒有金鑰時只讀取本機 Steam 用戶端的檔案，有些變化會較晚才發現。",
        "개발자가 오래전에 끝낸 게임에 도전 과제를 추가하면 게임이 조용히 100 % 아래로 떨어집니다. 프로그램이 완벽하게 끝낸 게임을 기억해 Steam과 비교하고 알려 줍니다. Web API 키가 있으면 Steam에 직접 묻고, 없으면 이 PC의 Steam 클라이언트 파일만 읽으므로 일부 변화는 늦게 보입니다.",
        "يضيف المطوّر إنجازات إلى لعبة أنهيتها منذ زمن، فتهبط اللعبة بصمت إلى أقل من 100 %. يتذكر البرنامج ألعابك المكتملة ويقارنها مع Steam ويخبرك عند حدوث ذلك. مع مفتاح Web API يُسأل Steam مباشرة؛ وبدونه تُقرأ ملفات عميل Steam على هذا الحاسوب فقط، فتظهر بعض التغييرات متأخرة.",
        "डेवलपर किसी ऐसे गेम में उपलब्धियाँ जोड़ देता है जिसे आप कब का पूरा कर चुके हैं, और गेम चुपचाप 100 % से नीचे आ जाता है। प्रोग्राम आपके परफ़ेक्ट गेम याद रखता है, Steam से मिलाता है और ऐसा होने पर बताता है। Web API कुंजी हो तो सीधे Steam से पूछा जाता है; वरना सिर्फ़ इस PC के Steam क्लाइंट की फ़ाइलें पढ़ी जाती हैं, इसलिए कुछ बदलाव देर से दिखते हैं।"),
    "perfect_on": (
        "Watch the games that are at 100 %", "Spiele mit 100 % im Blick behalten", "Surveiller les jeux à 100 %", "Vigilar los juegos al 100 %", "Tenere d'occhio i giochi al 100 %",
        "Acompanhar os jogos com 100 %", "Games met 100 % in de gaten houden", "Pilnuj gier ukończonych w 100 %", "Следить за играми со 100 %", "Стежити за іграми зі 100 %",
        "%100 olan oyunları takip et", "100 % のゲームを見守る", "关注已达 100 % 的游戏", "關注已達 100 % 的遊戲", "100 % 게임 지켜보기", "متابعة الألعاب المكتملة 100 %", "100 % वाले गेम पर नज़र रखें"),
    "perfect_tell_new": (
        "New achievements were added", "Neue Achievements kamen dazu", "De nouveaux succès ont été ajoutés", "Se añadieron logros nuevos", "Sono stati aggiunti nuovi obiettivi", "Novas conquistas foram adicionadas",
        "Er kwamen nieuwe achievements bij", "Doszły nowe osiągnięcia", "Добавлены новые достижения", "Додано нові досягнення", "Yeni başarımlar eklendi", "実績が追加された", "新增了成就", "新增了成就", "새 도전 과제가 추가됨",
        "أُضيفت إنجازات جديدة", "नई उपलब्धियाँ जुड़ीं"),
    "perfect_tell_gone": (
        "Achievements were reset", "Achievements wurden zurückgesetzt", "Des succès ont été réinitialisés", "Se reiniciaron logros", "Gli obiettivi sono stati azzerati", "Conquistas foram redefinidas",
        "Achievements zijn gereset", "Osiągnięcia zostały zresetowane", "Достижения сброшены", "Досягнення скинуто", "Başarımlar sıfırlandı", "実績がリセットされた", "成就被重置", "成就被重設", "도전 과제가 초기화됨",
        "أُعيد ضبط الإنجازات", "उपलब्धियाँ रीसेट हुईं"),
    "perfect_tell_back": (
        "A game is at 100 % again", "Ein Spiel hat wieder 100 %", "Un jeu est de nouveau à 100 %", "Un juego vuelve a estar al 100 %", "Un gioco è di nuovo al 100 %", "Um jogo voltou a 100 %",
        "Een game staat weer op 100 %", "Gra ma znów 100 %", "Игра снова на 100 %", "Гра знову на 100 %", "Bir oyun yeniden %100 oldu", "ゲームが再び 100 % になった", "游戏重新达到 100 %", "遊戲重新達到 100 %", "게임이 다시 100 %가 됨",
        "عادت لعبة إلى 100 %", "गेम फिर 100 % पर है"),
    "perfect_again": (
        "When the achievements mode unlocks the new ones", "Wann der Erfolge-Modus die neuen freischaltet", "Quand le mode succès débloque les nouveaux", "Cuándo desbloquea los nuevos el modo de logros", "Quando la modalità obiettivi sblocca i nuovi",
        "Quando o modo de conquistas desbloqueia as novas", "Wanneer de achievementmodus de nieuwe ontgrendelt", "Kiedy tryb osiągnięć odblokuje nowe", "Когда режим достижений открывает новые", "Коли режим досягнень відкриває нові",
        "Başarım modu yenileri ne zaman açsın", "実績モードが新しい実績を解除する時期", "成就模式何时解锁新成就", "成就模式何時解鎖新成就", "도전 과제 모드가 새 과제를 해제하는 시점", "متى يفتح وضع الإنجازات الجديدة منها", "उपलब्धि मोड नई उपलब्धियाँ कब खोले"),
    "perfect_again_run": (
        "The next time it runs", "Sobald er das nächste Mal läuft", "À sa prochaine exécution", "La próxima vez que funcione", "Alla prossima esecuzione", "Na próxima vez que rodar", "De eerstvolgende keer dat hij loopt", "Przy najbliższym uruchomieniu",
        "При следующем запуске", "Під час наступного запуску", "Bir sonraki çalışmasında", "次に動くとき", "下次运行时", "下次執行時", "다음에 실행될 때", "في التشغيل التالي", "अगली बार चलने पर"),
    "perfect_again_wait": (
        "Only after some days", "Erst nach einigen Tagen", "Seulement après quelques jours", "Solo después de unos días", "Solo dopo alcuni giorni", "Só depois de alguns dias", "Pas na een paar dagen", "Dopiero po kilku dniach",
        "Только через несколько дней", "Лише через кілька днів", "Ancak birkaç gün sonra", "数日後", "几天之后", "幾天之後", "며칠 뒤에", "بعد بضعة أيام فقط", "कुछ दिनों बाद ही"),
    "perfect_again_hand": (
        "Only when I say so", "Nur wenn ich es sage", "Seulement quand je le demande", "Solo cuando yo lo diga", "Solo quando lo dico io", "Só quando eu mandar", "Alleen als ik het zeg", "Tylko gdy o to poproszę",
        "Только по моей команде", "Лише за моєю командою", "Yalnızca ben söyleyince", "指示したときだけ", "仅在我指定时", "僅在我指定時", "내가 지시할 때만", "عندما أطلب ذلك فقط", "सिर्फ़ मेरे कहने पर"),
    "perfect_again_hint": (
        "The mode never starts by itself because of this. An achievement that is unlocked minutes after a patch looks odd; that is what waiting is for.",
        "Der Modus startet deswegen nie von selbst. Ein Achievement, das Minuten nach dem Patch freigeschaltet ist, sieht seltsam aus; dafür gibt es das Warten.",
        "Le mode ne démarre jamais de lui-même pour cela. Un succès débloqué quelques minutes après un correctif paraît étrange ; l'attente sert à ça.",
        "El modo nunca se inicia solo por esto. Un logro desbloqueado minutos después de un parche resulta raro; para eso sirve la espera.",
        "La modalità non parte mai da sola per questo. Un obiettivo sbloccato pochi minuti dopo una patch sembra strano; l'attesa serve a questo.",
        "O modo nunca inicia sozinho por causa disso. Uma conquista desbloqueada minutos após um patch parece estranha; a espera serve para isso.",
        "De modus start hier nooit vanzelf door. Een achievement die minuten na een patch ontgrendeld is, oogt vreemd; daar is het wachten voor.",
        "Tryb nigdy nie uruchamia się z tego powodu sam. Osiągnięcie odblokowane kilka minut po łatce wygląda dziwnie; po to jest czekanie.",
        "Режим никогда не запускается из-за этого сам. Достижение, открытое через минуты после патча, выглядит странно; для этого и нужно ожидание.",
        "Режим ніколи не запускається через це сам. Досягнення, відкрите за хвилини після патча, виглядає дивно; для цього й потрібне очікування.",
        "Mod bu yüzden asla kendiliğinden başlamaz. Yamadan dakikalar sonra açılan bir başarım tuhaf görünür; bekleme bunun içindir.",
        "これが理由でモードが勝手に始まることはありません。パッチの数分後に解除された実績は不自然に見えます。待つ設定はそのためのものです。",
        "该模式绝不会因此自动启动。补丁发布几分钟后就解锁的成就看起来很奇怪，等待就是为此而设。",
        "該模式絕不會因此自動啟動。更新發布幾分鐘後就解鎖的成就看起來很奇怪，等待就是為此而設。",
        "이 때문에 모드가 저절로 시작되는 일은 없습니다. 패치 몇 분 뒤에 해제된 도전 과제는 이상해 보이므로 기다리는 설정이 있습니다.",
        "لا يبدأ الوضع من تلقاء نفسه بسبب ذلك أبدًا. الإنجاز الذي يُفتح بعد دقائق من التحديث يبدو غريبًا، ولهذا وُجد الانتظار.",
        "इसकी वजह से मोड कभी अपने आप शुरू नहीं होता। पैच के कुछ मिनट बाद खुली उपलब्धि अजीब लगती है; इंतज़ार इसी के लिए है।"),
    "perfect_wait_days": (
        "Wait this many days", "So viele Tage warten", "Attendre ce nombre de jours", "Esperar tantos días", "Attendi tanti giorni", "Esperar tantos dias", "Zoveel dagen wachten", "Czekaj tyle dni", "Ждать столько дней", "Чекати стільки днів",
        "Bu kadar gün bekle", "待つ日数", "等待天数", "等待天數", "기다릴 일수", "الانتظار هذا العدد من الأيام", "इतने दिन रुकें"),
    "perfect_min": (
        "Report from this many new achievements on", "Erst ab so vielen neuen Achievements melden", "Prévenir à partir de ce nombre de nouveaux succès", "Avisar a partir de tantos logros nuevos", "Avvisa da tanti nuovi obiettivi in su",
        "Avisar a partir de tantas conquistas novas", "Melden vanaf zoveel nieuwe achievements", "Powiadamiaj od tylu nowych osiągnięć", "Сообщать начиная с такого числа новых достижений", "Повідомляти від такої кількості нових досягнень",
        "En az bu kadar yeni başarımda haber ver", "新しい実績がこの数以上なら通知", "新成就达到此数量才通知", "新成就達到此數量才通知", "새 도전 과제가 이만큼 이상일 때 알림", "الإبلاغ ابتداءً من هذا العدد من الإنجازات الجديدة", "इतनी नई उपलब्धियों से ही सूचना दें"),
    "perfect_family": (
        "Also games borrowed from the Steam family", "Auch geliehene Spiele aus der Steam-Familie", "Aussi les jeux empruntés à la famille Steam", "También juegos prestados de la familia de Steam", "Anche i giochi presi in prestito dalla famiglia Steam",
        "Também jogos emprestados da família Steam", "Ook geleende games uit de Steam-familie", "Także gry pożyczone z rodziny Steam", "Также игры из семейной группы Steam", "Також ігри, позичені в сім'ї Steam", "Steam ailesinden ödünç oyunlar da",
        "Steam ファミリーから借りたゲームも含める", "也包括从 Steam 家庭借用的游戏", "也包括從 Steam 家庭借用的遊戲", "Steam 가족에게 빌린 게임도 포함", "أيضًا الألعاب المستعارة من عائلة Steam", "Steam परिवार से उधार लिए गेम भी"),
    "perfect_keep_days": (
        "Keep games that are at 100 % again in the list (days)", "Spiele mit wieder 100 % in der Liste behalten (Tage)", "Garder dans la liste les jeux revenus à 100 % (jours)", "Mantener en la lista los juegos recuperados (días)", "Tieni nell'elenco i giochi tornati al 100 % (giorni)",
        "Manter na lista os jogos que voltaram a 100 % (dias)", "Games die weer op 100 % staan in de lijst houden (dagen)", "Trzymaj na liście gry, które wróciły do 100 % (dni)", "Хранить в списке игры, вернувшиеся к 100 % (дней)", "Тримати у списку ігри, що повернулися до 100 % (днів)",
        "Yeniden %100 olan oyunları listede tut (gün)", "再び 100 % になったゲームを一覧に残す日数", "重新达到 100 % 的游戏保留在列表中（天）", "重新達到 100 % 的遊戲保留在清單中（天）", "다시 100 %가 된 게임을 목록에 두는 기간(일)", "إبقاء الألعاب العائدة إلى 100 % في القائمة (أيام)", "फिर 100 % हुए गेम सूची में रखें (दिन)"),
    "perfect_keep_hint": (
        "0 = always", "0 = immer", "0 = toujours", "0 = siempre", "0 = sempre", "0 = sempre", "0 = altijd", "0 = zawsze", "0 = всегда", "0 = завжди", "0 = her zaman", "0 = ずっと", "0 = 始终", "0 = 始終", "0 = 항상", "0 = دائمًا", "0 = हमेशा"),
    "perfect_look": (
        "Look now", "Jetzt nachschauen", "Vérifier maintenant", "Mirar ahora", "Controlla ora", "Verificar agora", "Nu kijken", "Sprawdź teraz", "Проверить сейчас", "Перевірити зараз", "Şimdi bak", "今すぐ確認", "立即查看", "立即查看", "지금 확인", "تحقق الآن", "अभी देखें"),
    "perfect_show": (
        "Show the list …", "Liste zeigen …", "Afficher la liste …", "Mostrar la lista …", "Mostra l'elenco …", "Mostrar a lista …", "Lijst tonen …", "Pokaż listę …", "Показать список …", "Показати список …", "Listeyi göster …", "一覧を表示 …", "显示列表 …", "顯示清單 …", "목록 보기 …", "عرض القائمة …", "सूची दिखाएँ …"),
    "perfect_looking": (
        "Asking Steam about your perfect games …", "Frage Steam nach deinen perfekten Spielen …", "Steam est interrogé sur vos jeux parfaits …", "Preguntando a Steam por tus juegos perfectos …", "Chiedo a Steam dei tuoi giochi perfetti …",
        "Consultando o Steam sobre seus jogos perfeitos …", "Steam wordt gevraagd naar je perfecte games …", "Pytam Steam o twoje perfekcyjne gry …", "Спрашиваю Steam о ваших идеальных играх …", "Запитую Steam про ваші ідеальні ігри …", "Steam'e kusursuz oyunlarınız soruluyor …",
        "制覇したゲームを Steam に問い合わせ中 …", "正在向 Steam 查询你的完美游戏 …", "正在向 Steam 查詢你的完美遊戲 …", "Steam에 완벽한 게임을 묻는 중 …", "جارٍ سؤال Steam عن ألعابك المكتملة …", "Steam से आपके परफ़ेक्ट गेम पूछे जा रहे हैं …"),
    "perfect_never": (
        "Not looked yet. The first look only takes note of what is at 100 % today; everything after that is reported.", "Noch nicht nachgeschaut. Beim ersten Mal merkt sich das Programm nur, was heute 100 % hat; alles danach wird gemeldet.",
        "Pas encore vérifié. La première fois, le programme note seulement ce qui est à 100 % aujourd'hui ; la suite sera signalée.", "Aún no se ha mirado. La primera vez solo se anota lo que hoy está al 100 %; después se avisa de todo.",
        "Non ancora controllato. La prima volta si annota solo ciò che oggi è al 100 %; dopo, tutto viene segnalato.", "Ainda não verificado. Na primeira vez só se anota o que está em 100 % hoje; depois disso tudo é avisado.",
        "Nog niet gekeken. De eerste keer wordt alleen genoteerd wat nu op 100 % staat; alles daarna wordt gemeld.", "Jeszcze nie sprawdzono. Za pierwszym razem zapisywane jest tylko to, co dziś ma 100 %; wszystko później jest zgłaszane.",
        "Ещё не проверялось. В первый раз программа лишь запоминает, что сегодня на 100 %; обо всём дальнейшем она сообщит.", "Ще не перевірялося. Першого разу програма лише запам'ятовує, що сьогодні на 100 %; про все подальше вона повідомить.",
        "Henüz bakılmadı. İlk seferde yalnızca bugün %100 olanlar not edilir; sonrası bildirilir.", "まだ確認していません。初回は今日 100 % のゲームを記録するだけで、その後の変化を通知します。",
        "尚未查看。第一次只记录今天达到 100 % 的游戏，之后的变化都会通知。", "尚未查看。第一次只記錄今天達到 100 % 的遊戲，之後的變化都會通知。", "아직 확인하지 않았습니다. 처음에는 오늘 100 %인 게임만 기록하고, 그 뒤의 변화를 알립니다.",
        "لم يتم التحقق بعد. في المرة الأولى يُسجَّل فقط ما هو عند 100 % اليوم، وبعدها يُبلَّغ عن كل شيء.", "अभी तक नहीं देखा गया। पहली बार सिर्फ़ यह दर्ज होता है कि आज क्या 100 % पर है; उसके बाद की हर बात बताई जाती है।"),
    "perfect_sum": (
        "At 100 %: {n}, lost: {lost}", "Mit 100 %: {n}, verloren: {lost}", "À 100 % : {n}, perdus : {lost}", "Al 100 %: {n}, perdidos: {lost}", "Al 100 %: {n}, persi: {lost}", "Com 100 %: {n}, perdidos: {lost}", "Op 100 %: {n}, verloren: {lost}",
        "Na 100 %: {n}, utracone: {lost}", "На 100 %: {n}, потеряно: {lost}", "На 100 %: {n}, втрачено: {lost}", "%100: {n}, kaybedilen: {lost}", "100 %：{n}、失ったもの：{lost}", "达到 100 %：{n}，丢失：{lost}", "達到 100 %：{n}，失去：{lost}",
        "100 %: {n}, 잃음: {lost}", "عند 100 %: {n}، ضاعت: {lost}", "100 % पर: {n}, खोए: {lost}"),
    "perfect_none": (
        "No game has lost its 100 %. The developers are behaving.", "Kein Spiel hat seine 100 % verloren. Die Entwickler benehmen sich.", "Aucun jeu n'a perdu ses 100 %. Les développeurs se tiennent bien.", "Ningún juego ha perdido su 100 %. Los desarrolladores se portan bien.",
        "Nessun gioco ha perso il suo 100 %. Gli sviluppatori fanno i bravi.", "Nenhum jogo perdeu seus 100 %. Os desenvolvedores estão se comportando.", "Geen game is zijn 100 % kwijt. De ontwikkelaars gedragen zich.", "Żadna gra nie straciła swoich 100 %. Twórcy są grzeczni.",
        "Ни одна игра не потеряла свои 100 %. Разработчики ведут себя прилично.", "Жодна гра не втратила своїх 100 %. Розробники поводяться чемно.", "Hiçbir oyun %100'ünü kaybetmedi. Geliştiriciler uslu duruyor.", "100 % を失ったゲームはありません。開発者はおとなしくしています。",
        "没有游戏丢失 100 %。开发者们很乖。", "沒有遊戲失去 100 %。開發者們很乖。", "100 %를 잃은 게임이 없습니다. 개발자들이 얌전하네요.", "لم تفقد أي لعبة 100 %. المطوّرون مؤدبون.", "किसी गेम ने अपना 100 % नहीं खोया। डेवलपर तमीज़ से पेश आ रहे हैं।"),
    "perfect_net": (
        "Steam did not answer. Trying again later.", "Steam hat nicht geantwortet. Später noch einmal.", "Steam n'a pas répondu. Nouvel essai plus tard.", "Steam no respondió. Se intentará más tarde.", "Steam non ha risposto. Si riprova più tardi.", "O Steam não respondeu. Nova tentativa mais tarde.",
        "Steam antwoordde niet. Later opnieuw.", "Steam nie odpowiedział. Kolejna próba później.", "Steam не ответил. Повтор позже.", "Steam не відповів. Повтор пізніше.", "Steam yanıt vermedi. Sonra yeniden denenecek.", "Steam が応答しませんでした。後で再試行します。",
        "Steam 没有响应，稍后重试。", "Steam 沒有回應，稍後重試。", "Steam이 응답하지 않았습니다. 나중에 다시 시도합니다.", "لم يُجب Steam. ستُعاد المحاولة لاحقًا.", "Steam ने जवाब नहीं दिया। बाद में फिर कोशिश होगी।"),
    "perfect_hidden": (
        "Steam shows no unlocked achievements at all. Is the profile private? Nothing was changed.", "Steam zeigt gar keine freigeschalteten Achievements. Ist das Profil privat? Es wurde nichts verändert.", "Steam n'affiche aucun succès débloqué. Le profil est-il privé ? Rien n'a été modifié.",
        "Steam no muestra ningún logro desbloqueado. ¿El perfil es privado? No se ha cambiado nada.", "Steam non mostra alcun obiettivo sbloccato. Il profilo è privato? Non è stato cambiato nulla.", "O Steam não mostra nenhuma conquista desbloqueada. O perfil é privado? Nada foi alterado.",
        "Steam toont geen enkele ontgrendelde achievement. Is het profiel privé? Er is niets gewijzigd.", "Steam nie pokazuje żadnych odblokowanych osiągnięć. Czy profil jest prywatny? Nic nie zmieniono.", "Steam не показывает ни одного открытого достижения. Профиль закрыт? Ничего не изменено.",
        "Steam не показує жодного відкритого досягнення. Профіль закритий? Нічого не змінено.", "Steam hiç açılmış başarım göstermiyor. Profil gizli mi? Hiçbir şey değiştirilmedi.", "Steam が解除済みの実績をまったく返しません。プロフィールは非公開ですか？何も変更していません。",
        "Steam 没有显示任何已解锁的成就。个人资料是私密的吗？没有做任何更改。", "Steam 沒有顯示任何已解鎖的成就。個人檔案是私人的嗎？沒有做任何變更。", "Steam이 해제된 도전 과제를 하나도 보여 주지 않습니다. 프로필이 비공개인가요? 아무것도 바꾸지 않았습니다.",
        "لا يُظهر Steam أي إنجازات مفتوحة. هل الملف الشخصي خاص؟ لم يتغير شيء.", "Steam कोई भी खुली उपलब्धि नहीं दिखाता। क्या प्रोफ़ाइल निजी है? कुछ नहीं बदला गया।"),
    "perfect_line_new": (
        "{name}: +{n} achievements, now {have} of {total}", "{name}: +{n} Achievements, jetzt {have} von {total}", "{name} : +{n} succès, maintenant {have} sur {total}", "{name}: +{n} logros, ahora {have} de {total}", "{name}: +{n} obiettivi, ora {have} su {total}",
        "{name}: +{n} conquistas, agora {have} de {total}", "{name}: +{n} achievements, nu {have} van {total}", "{name}: +{n} osiągnięć, teraz {have} z {total}", "{name}: +{n} достижений, теперь {have} из {total}", "{name}: +{n} досягнень, тепер {have} з {total}",
        "{name}: +{n} başarım, şimdi {have} / {total}", "{name}：実績 +{n}、現在 {have} / {total}", "{name}：成就 +{n}，现在 {have} / {total}", "{name}：成就 +{n}，現在 {have} / {total}", "{name}: 도전 과제 +{n}, 현재 {have} / {total}", "{name}: +{n} إنجازات، الآن {have} من {total}", "{name}: +{n} उपलब्धियाँ, अब {total} में से {have}"),
    "perfect_line_gone": (
        "{name}: achievements were reset, now {have} of {total}", "{name}: Achievements zurückgesetzt, jetzt {have} von {total}", "{name} : succès réinitialisés, maintenant {have} sur {total}", "{name}: logros reiniciados, ahora {have} de {total}", "{name}: obiettivi azzerati, ora {have} su {total}",
        "{name}: conquistas redefinidas, agora {have} de {total}", "{name}: achievements gereset, nu {have} van {total}", "{name}: osiągnięcia zresetowane, teraz {have} z {total}", "{name}: достижения сброшены, теперь {have} из {total}", "{name}: досягнення скинуто, тепер {have} з {total}",
        "{name}: başarımlar sıfırlandı, şimdi {have} / {total}", "{name}：実績がリセットされ、現在 {have} / {total}", "{name}：成就被重置，现在 {have} / {total}", "{name}：成就被重設，現在 {have} / {total}", "{name}: 도전 과제 초기화, 현재 {have} / {total}", "{name}: أُعيد ضبط الإنجازات، الآن {have} من {total}", "{name}: उपलब्धियाँ रीसेट, अब {total} में से {have}"),
    "perfect_line_back": (
        "{name}: 100 % again", "{name}: wieder 100 %", "{name} : de nouveau 100 %", "{name}: 100 % otra vez", "{name}: di nuovo 100 %", "{name}: 100 % de novo", "{name}: weer 100 %", "{name}: znów 100 %", "{name}: снова 100 %", "{name}: знову 100 %",
        "{name}: yeniden %100", "{name}：再び 100 %", "{name}：重新达到 100 %", "{name}：重新達到 100 %", "{name}: 다시 100 %", "{name}: عادت إلى 100 %", "{name}: फिर 100 %"),
    "perfect_plain": (
        "News about your games at 100 %: {n}", "Neues zu deinen Spielen mit 100 %: {n}", "Du nouveau sur vos jeux à 100 % : {n}", "Novedades de tus juegos al 100 %: {n}", "Novità sui tuoi giochi al 100 %: {n}", "Novidades sobre seus jogos com 100 %: {n}", "Nieuws over je games met 100 %: {n}",
        "Nowości o twoich grach ze 100 %: {n}", "Новости о ваших играх со 100 %: {n}", "Новини про ваші ігри зі 100 %: {n}", "%100 oyunlarınızdan haberler: {n}", "100 % のゲームのお知らせ：{n}", "关于你的 100 % 游戏的消息：{n}", "關於你的 100 % 遊戲的消息：{n}", "100 % 게임 소식: {n}", "أخبار عن ألعابك المكتملة 100 %: {n}", "आपके 100 % वाले गेम की ख़बरें: {n}"),
    "perfect_unlock": (
        "Unlock again", "Wieder freischalten", "Débloquer à nouveau", "Volver a desbloquear", "Sblocca di nuovo", "Desbloquear de novo", "Weer ontgrendelen", "Odblokuj ponownie", "Открыть снова", "Відкрити знову", "Yeniden aç", "もう一度解除", "重新解锁", "重新解鎖", "다시 해제", "فتحها من جديد", "फिर से खोलें"),
    "perfect_ask": (
        "Hand over to the achievements mode: {n}. It really unlocks the missing achievements on Steam, right away if it is running, else the next time you start it.",
        "An den Erfolge-Modus übergeben: {n}. Er schaltet die fehlenden Achievements wirklich bei Steam frei, sofort, wenn er läuft, sonst beim nächsten Start.",
        "À confier au mode succès : {n}. Il débloque vraiment les succès manquants sur Steam, tout de suite s'il tourne, sinon à son prochain démarrage.",
        "Pasar al modo de logros: {n}. Desbloquea de verdad los logros que faltan en Steam, al momento si está en marcha; si no, la próxima vez que lo inicies.",
        "Da passare alla modalità obiettivi: {n}. Sblocca davvero su Steam gli obiettivi mancanti, subito se è attiva, altrimenti al prossimo avvio.",
        "Entregar ao modo de conquistas: {n}. Ele desbloqueia de verdade as conquistas que faltam no Steam, na hora se estiver rodando, senão na próxima vez que você o iniciar.",
        "Overdragen aan de achievementmodus: {n}. Die ontgrendelt de ontbrekende achievements echt op Steam, meteen als hij loopt, anders de volgende keer dat je hem start.",
        "Do przekazania trybowi osiągnięć: {n}. Naprawdę odblokuje on brakujące osiągnięcia na Steam, od razu, jeśli działa, a jeśli nie, przy następnym uruchomieniu.",
        "Передать режиму достижений: {n}. Он действительно откроет недостающие достижения в Steam: сразу, если работает, иначе при следующем запуске.",
        "Передати режиму досягнень: {n}. Він справді відкриє відсутні досягнення у Steam: одразу, якщо працює, інакше під час наступного запуску.",
        "Başarım moduna verilecek: {n}. Eksik başarımları Steam'de gerçekten açar; çalışıyorsa hemen, değilse bir sonraki başlatmada.",
        "実績モードに渡すゲーム：{n}。足りない実績を Steam 上で実際に解除します。動作中ならすぐに、そうでなければ次に開始したときです。",
        "交给成就模式：{n}。它会在 Steam 上真正解锁缺少的成就；正在运行则立即执行，否则在下次启动时执行。",
        "交給成就模式：{n}。它會在 Steam 上真正解鎖缺少的成就；正在執行則立即進行，否則在下次啟動時進行。",
        "도전 과제 모드에 넘길 게임: {n}. 빠진 도전 과제를 Steam에서 실제로 해제합니다. 실행 중이면 바로, 아니면 다음에 시작할 때입니다.",
        "تُسلَّم إلى وضع الإنجازات: {n}. سيفتح فعلًا الإنجازات الناقصة على Steam، فورًا إن كان يعمل، وإلا ففي المرة التالية التي تشغّله فيها.",
        "उपलब्धि मोड को सौंपे जाएँगे: {n}। यह Steam पर बाकी उपलब्धियाँ सच में खोलता है: चल रहा हो तो तुरंत, वरना अगली बार शुरू करने पर।"),
    "perfect_queued": (
        "Handed over to the achievements mode: {n}", "An den Erfolge-Modus übergeben: {n}", "Confiés au mode succès : {n}", "Pasados al modo de logros: {n}", "Passati alla modalità obiettivi: {n}", "Entregues ao modo de conquistas: {n}", "Overgedragen aan de achievementmodus: {n}",
        "Przekazano trybowi osiągnięć: {n}", "Передано режиму достижений: {n}", "Передано режиму досягнень: {n}", "Başarım moduna verildi: {n}", "実績モードに渡しました：{n}", "已交给成就模式：{n}", "已交給成就模式：{n}", "도전 과제 모드에 넘김: {n}", "سُلّمت إلى وضع الإنجازات: {n}", "उपलब्धि मोड को सौंपे गए: {n}"),
    "perfect_col_what": (
        "What happened", "Was passiert ist", "Ce qui s'est passé", "Qué pasó", "Cosa è successo", "O que aconteceu", "Wat er gebeurde", "Co się stało", "Что случилось", "Що сталося", "Ne oldu", "何が起きたか", "发生了什么", "發生了什麼", "무슨 일이 있었나", "ما الذي حدث", "क्या हुआ"),
    "perfect_col_now": (
        "Today", "Heute", "Aujourd'hui", "Hoy", "Oggi", "Hoje", "Vandaag", "Dzisiaj", "Сегодня", "Сьогодні", "Bugün", "現在", "今天", "今天", "오늘", "اليوم", "आज"),
    "perfect_col_when": (
        "Noticed", "Bemerkt", "Remarqué", "Detectado", "Notato", "Notado", "Opgemerkt", "Zauważono", "Замечено", "Помічено", "Fark edildi", "気付いた日", "发现于", "發現於", "발견", "لوحظ", "पता चला"),
    "perfect_what_new": (
        "New achievements", "Neue Achievements", "Nouveaux succès", "Logros nuevos", "Nuovi obiettivi", "Novas conquistas", "Nieuwe achievements", "Nowe osiągnięcia", "Новые достижения", "Нові досягнення", "Yeni başarımlar", "新しい実績", "新成就", "新成就", "새 도전 과제", "إنجازات جديدة", "नई उपलब्धियाँ"),
    "perfect_what_gone": (
        "Reset", "Zurückgesetzt", "Réinitialisés", "Reiniciados", "Azzerati", "Redefinidas", "Gereset", "Zresetowane", "Сброшены", "Скинуто", "Sıfırlandı", "リセット", "已重置", "已重設", "초기화됨", "أُعيد ضبطها", "रीसेट"),
    "perfect_what_old": (
        "Open since before the watch", "Schon vorher offen", "Ouvert depuis avant la surveillance", "Abierto desde antes de vigilar", "Aperto già da prima", "Aberto desde antes", "Al eerder open", "Otwarte już wcześniej", "Открыто ещё раньше", "Відкрито ще раніше", "Daha önceden açık",
        "見守る前から未達成", "关注之前就未完成", "關注之前就未完成", "지켜보기 전부터 미완료", "ناقصة من قبل المتابعة", "नज़र रखने से पहले से बाकी"),
    "perfect_state_back": (
        "100 % again since {date}", "Wieder 100 % seit {date}", "De nouveau 100 % depuis le {date}", "100 % otra vez desde {date}", "Di nuovo 100 % dal {date}", "100 % de novo desde {date}", "Weer 100 % sinds {date}", "Znów 100 % od {date}", "Снова 100 % с {date}", "Знову 100 % з {date}",
        "{date} tarihinden beri yeniden %100", "{date} から再び 100 %", "{date} 起重新达到 100 %", "{date} 起重新達到 100 %", "{date}부터 다시 100 %", "100 % من جديد منذ {date}", "{date} से फिर 100 %"),
    "perfect_state_free": (
        "With the achievements mode", "Beim Erfolge-Modus", "Chez le mode succès", "En el modo de logros", "Alla modalità obiettivi", "Com o modo de conquistas", "Bij de achievementmodus", "W trybie osiągnięć", "У режима достижений", "У режиму досягнень", "Başarım modunda", "実績モードに渡し済み", "已交给成就模式", "已交給成就模式", "도전 과제 모드에 있음", "لدى وضع الإنجازات", "उपलब्धि मोड के पास"),
    "perfect_state_wait": (
        "Waits until {date}", "Wartet bis {date}", "Attend jusqu'au {date}", "Espera hasta {date}", "In attesa fino al {date}", "Aguarda até {date}", "Wacht tot {date}", "Czeka do {date}", "Ждёт до {date}", "Чекає до {date}", "{date} tarihine kadar bekliyor", "{date} まで待機", "等待至 {date}", "等待至 {date}", "{date}까지 대기", "ينتظر حتى {date}", "{date} तक रुका है"),
    "perfect_state_hand": (
        "Waits for you", "Wartet auf dich", "Vous attend", "Te espera a ti", "Aspetta te", "Aguarda você", "Wacht op jou", "Czeka na ciebie", "Ждёт вас", "Чекає на вас", "Sizi bekliyor", "あなたの指示待ち", "等你决定", "等你決定", "당신을 기다리는 중", "ينتظرك", "आपका इंतज़ार है"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
