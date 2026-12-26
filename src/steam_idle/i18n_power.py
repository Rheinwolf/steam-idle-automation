"""Texts of "keep the PC awake, put it to sleep afterwards" (v5.1.7) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "pw_title": (
        "PC sleep", "PC-Schlaf", "Veille du PC", "Reposo del PC", "Sospensione del PC", "Suspensão do PC", "Slaapstand pc", "Uśpienie komputera", "Сон ПК", "Сон ПК", "Bilgisayar uykusu", "PCのスリープ", "电脑睡眠", "電腦睡眠", "PC 절전",
        "سكون الحاسوب", "PC स्लीप"),
    "pw_hint": (
        "The PC does not fall asleep by itself while something runs. When everything is finished, it can go to sleep on request.",
        "Der PC schläft nicht von allein ein, solange etwas läuft. Ist alles fertig, geht er auf Wunsch schlafen.",
        "Le PC ne se met pas en veille tout seul tant que quelque chose tourne. Quand tout est fini, il peut s'endormir si vous le souhaitez.",
        "El PC no se duerme solo mientras algo esté en marcha. Cuando todo termina, puede irse a dormir si quieres.",
        "Il PC non va in sospensione da solo finché qualcosa è in corso. Quando tutto è finito, può andare a dormire se vuoi.",
        "O PC não dorme sozinho enquanto algo estiver rodando. Quando tudo terminar, ele pode ir dormir, se você quiser.",
        "De pc valt niet vanzelf in slaap zolang er iets draait. Is alles klaar, dan gaat hij op verzoek slapen.",
        "Komputer nie zaśnie sam, dopóki coś działa. Gdy wszystko się skończy, może na życzenie pójść spać.",
        "ПК не засыпает сам, пока что-то работает. Когда всё готово, он может уснуть, если вы этого хотите.",
        "ПК не засинає сам, поки щось працює. Коли все готово, він може заснути, якщо ви цього хочете.",
        "Bir şey çalıştığı sürece bilgisayar kendiliğinden uyumaz. Her şey bitince isterseniz uykuya geçer.",
        "何かが動いている間、PCは勝手にスリープしません。すべて終わったら、希望すればスリープします。",
        "有任务运行时，电脑不会自行睡眠。全部完成后，可以按您的意愿进入睡眠。",
        "有工作執行時，電腦不會自行睡眠。全部完成後，可以依您的意願進入睡眠。",
        "무언가 실행 중이면 PC가 저절로 잠들지 않습니다. 모두 끝나면 원하는 경우 절전으로 들어갑니다.",
        "لا ينام الحاسوب من تلقاء نفسه ما دام هناك شيء يعمل. وعند انتهاء كل شيء يمكنه النوم إن أردت.",
        "जब तक कुछ चल रहा है, PC अपने आप नहीं सोता। सब पूरा होने पर, आप चाहें तो वह सो सकता है।"),
    "awake_on": (
        "Keep the PC awake while something runs", "PC wach halten, solange etwas läuft", "Garder le PC éveillé tant que quelque chose tourne", "Mantener el PC activo mientras algo esté en marcha",
        "Tieni il PC attivo finché qualcosa è in corso", "Manter o PC acordado enquanto algo estiver rodando", "Pc wakker houden zolang er iets draait", "Nie usypiaj komputera, dopóki coś działa",
        "Не давать ПК уснуть, пока что-то работает", "Не давати ПК заснути, поки щось працює", "Bir şey çalışırken bilgisayarı uyanık tut", "何かが動いている間はスリープさせない",
        "有任务运行时保持电脑唤醒", "有工作執行時保持電腦喚醒", "실행 중에는 PC를 깨어 있게 하기", "إبقاء الحاسوب مستيقظًا ما دام هناك شيء يعمل", "कुछ चलते समय PC को जगाए रखें"),
    "awake_parts": (
        "Keep awake for", "Wach halten für", "Rester éveillé pour", "Mantener activo para", "Tieni attivo per", "Manter acordado para", "Wakker houden voor", "Nie usypiaj dla",
        "Не засыпать ради", "Не засинати заради", "Şunlar için uyanık tut", "スリープを防ぐ対象", "为以下功能保持唤醒", "為以下功能保持喚醒", "깨어 있게 할 기능", "البقاء مستيقظًا من أجل", "इनके लिए जगाए रखें"),
    "awake_display": (
        "Keep the screen on as well", "Auch den Bildschirm anlassen", "Laisser aussi l'écran allumé", "Mantener también la pantalla encendida", "Lascia acceso anche lo schermo", "Manter a tela ligada também",
        "Ook het scherm aan laten", "Zostaw też włączony ekran", "Не гасить и экран", "Не гасити й екран", "Ekranı da açık tut", "画面もつけたままにする", "同时保持屏幕常亮", "同時保持螢幕開啟",
        "화면도 켜 두기", "إبقاء الشاشة مضاءة أيضًا", "स्क्रीन भी चालू रखें"),
    "awake_paused": (
        "Also while something only waits (own game, schedule, internet, Steam)", "Auch wenn etwas nur wartet (eigenes Spiel, Zeitplan, Internet, Steam)",
        "Aussi pendant une simple attente (votre jeu, horaire, Internet, Steam)", "También mientras algo solo espera (tu juego, horario, internet, Steam)",
        "Anche mentre qualcosa è solo in attesa (tuo gioco, orario, internet, Steam)", "Também enquanto algo só espera (seu jogo, horário, internet, Steam)",
        "Ook als iets alleen wacht (eigen spel, schema, internet, Steam)", "Także gdy coś tylko czeka (własna gra, harmonogram, internet, Steam)",
        "И когда что-то только ждёт (своя игра, расписание, интернет, Steam)", "І коли щось лише чекає (власна гра, розклад, інтернет, Steam)",
        "Bir şey yalnızca beklerken de (kendi oyununuz, zamanlama, internet, Steam)", "待機中も防ぐ（自分のゲーム、スケジュール、ネット、Steam）",
        "仅在等待时也保持唤醒（自己的游戏、计划、网络、Steam）", "僅在等待時也保持喚醒（自己的遊戲、排程、網路、Steam）",
        "대기 중일 때도 (직접 하는 게임, 일정, 인터넷, Steam)", "أيضًا أثناء الانتظار فقط (لعبتك أو الجدول أو الإنترنت أو Steam)", "केवल प्रतीक्षा के दौरान भी (अपना गेम, शेड्यूल, इंटरनेट, Steam)"),
    "awake_standby": (
        "Also while it only waits for new games", "Auch wenn nur noch auf neue Spiele gewartet wird", "Aussi en attendant seulement de nouveaux jeux", "También mientras solo espera juegos nuevos",
        "Anche mentre attende solo nuovi giochi", "Também enquanto só espera novos jogos", "Ook als er alleen op nieuwe spellen wordt gewacht", "Także gdy czeka już tylko na nowe gry",
        "И когда остаётся только ждать новых игр", "І коли лишається тільки чекати нових ігор", "Yalnızca yeni oyun beklerken de", "新しいゲームを待つだけのときも防ぐ",
        "只等待新游戏时也保持唤醒", "只等待新遊戲時也保持喚醒", "새 게임만 기다릴 때도", "أيضًا عندما ينتظر ألعابًا جديدة فقط", "केवल नए गेम का इंतज़ार करते समय भी"),
    "awake_battery": (
        "Also on battery", "Auch im Akkubetrieb", "Aussi sur batterie", "También con batería", "Anche a batteria", "Também na bateria", "Ook op de accu", "Także na baterii", "И при работе от батареи",
        "І під час роботи від батареї", "Pilde de", "バッテリー使用中も", "使用电池时也保持", "使用電池時也保持", "배터리 사용 중에도", "أيضًا عند العمل بالبطارية", "बैटरी पर भी"),
    "awake_battery_min": (
        "On battery only down to (percent)", "Im Akkubetrieb nur bis (Prozent)", "Sur batterie, seulement jusqu'à (%)", "Con batería, solo hasta (%)", "A batteria solo fino a (%)", "Na bateria, só até (%)",
        "Op de accu alleen tot (procent)", "Na baterii tylko do (procent)", "От батареи только до (процентов)", "Від батареї лише до (відсотків)", "Pilde yalnızca şuna kadar (yüzde)",
        "バッテリー使用中の下限（%）", "使用电池时的下限（%）", "使用電池時的下限（%）", "배터리 하한(%)", "بالبطارية حتى (٪) فقط", "बैटरी पर केवल इतने तक (%)"),
    "after_title": (
        "When everything is finished", "Wenn alles fertig ist", "Quand tout est fini", "Cuando todo termine", "Quando tutto è finito", "Quando tudo terminar", "Als alles klaar is", "Gdy wszystko się skończy",
        "Когда всё готово", "Коли все готово", "Her şey bitince", "すべて終わったら", "全部完成后", "全部完成後", "모두 끝나면", "عند انتهاء كل شيء", "सब पूरा होने पर"),
    "after_hint": (
        "Off by default. A window with a countdown comes first and can be cancelled. Programs are never forced to close: with unsaved work open, Windows asks and the PC stays on.",
        "Standardmäßig aus. Vorher kommt ein Fenster mit Countdown, das man abbrechen kann. Programme werden nie erzwungen geschlossen: Ist noch etwas ungespeichert, fragt Windows nach und der PC bleibt an.",
        "Désactivé par défaut. Une fenêtre avec un compte à rebours s'affiche d'abord et peut être annulée. Aucun programme n'est fermé de force : s'il reste du travail non enregistré, Windows demande et le PC reste allumé.",
        "Desactivado de fábrica. Antes aparece una ventana con cuenta atrás que se puede cancelar. Nunca se cierran programas a la fuerza: si queda trabajo sin guardar, Windows pregunta y el PC sigue encendido.",
        "Disattivato in partenza. Prima compare una finestra con conto alla rovescia che si può annullare. I programmi non vengono mai chiusi a forza: con lavoro non salvato Windows chiede e il PC resta acceso.",
        "Desligado por padrão. Antes aparece uma janela com contagem regressiva que pode ser cancelada. Programas nunca são fechados à força: com trabalho não salvo, o Windows pergunta e o PC continua ligado.",
        "Standaard uit. Eerst komt er een venster met aftelling dat je kunt annuleren. Programma's worden nooit geforceerd gesloten: is er nog iets niet opgeslagen, dan vraagt Windows het en blijft de pc aan.",
        "Domyślnie wyłączone. Najpierw pojawia się okno z odliczaniem, które można anulować. Programy nigdy nie są zamykane na siłę: przy niezapisanej pracy Windows pyta, a komputer zostaje włączony.",
        "По умолчанию выключено. Сначала появляется окно с обратным отсчётом, его можно отменить. Программы никогда не закрываются силой: если что-то не сохранено, Windows спросит, а ПК останется включённым.",
        "Типово вимкнено. Спершу з'являється вікно зі зворотним відліком, його можна скасувати. Програми ніколи не закриваються силоміць: якщо щось не збережено, Windows запитає, а ПК залишиться ввімкненим.",
        "Varsayılan olarak kapalı. Önce iptal edilebilen geri sayımlı bir pencere gelir. Programlar asla zorla kapatılmaz: kaydedilmemiş iş varsa Windows sorar ve bilgisayar açık kalır.",
        "初期設定ではオフです。先にカウントダウンのウィンドウが出て、中止できます。プログラムを強制終了することはありません。未保存の作業があればWindowsが確認し、PCはついたままです。",
        "默认关闭。会先出现可取消的倒计时窗口。程序绝不会被强制关闭：如有未保存的工作，Windows 会询问，电脑保持开机。",
        "預設關閉。會先出現可取消的倒數視窗。程式絕不會被強制關閉：如有未儲存的工作，Windows 會詢問，電腦保持開機。",
        "기본값은 꺼짐입니다. 먼저 취소할 수 있는 카운트다운 창이 나타납니다. 프로그램을 강제로 닫지 않습니다. 저장하지 않은 작업이 있으면 Windows가 묻고 PC는 켜진 채로 있습니다.",
        "متوقف افتراضيًا. تظهر أولًا نافذة بعدّ تنازلي يمكن إلغاؤه. لا تُغلق البرامج قسرًا أبدًا: إن بقي عمل غير محفوظ يسألك Windows ويبقى الحاسوب قيد التشغيل.",
        "डिफ़ॉल्ट रूप से बंद। पहले काउंटडाउन वाली विंडो आती है, जिसे रद्द किया जा सकता है। प्रोग्राम कभी ज़बरदस्ती बंद नहीं होते: बिना सहेजा काम हो तो Windows पूछता है और PC चालू रहता है।"),
    "after_action": (
        "Then the PC should", "Dann soll der PC", "Le PC doit alors", "Entonces el PC debe", "Poi il PC deve", "Então o PC deve", "Dan moet de pc", "Wtedy komputer ma", "Тогда ПК должен",
        "Тоді ПК має", "Ardından bilgisayar", "その後のPC", "之后电脑应", "之後電腦應", "그다음 PC 동작", "ثم على الحاسوب", "फिर PC को"),
    "after_action_none": (
        "Stay on", "Anbleiben", "Rester allumé", "Seguir encendido", "Restare acceso", "Continuar ligado", "Aan blijven", "Pozostać włączony", "Остаться включённым", "Залишитися ввімкненим",
        "Açık kalsın", "つけたまま", "保持开机", "保持開機", "켜 두기", "البقاء قيد التشغيل", "चालू रखना"),
    "after_action_sleep": (
        "Sleep", "Energie sparen", "Veille", "Suspender", "Sospensione", "Suspender", "Slaapstand", "Uśpienie", "Сон", "Сон", "Uyku", "スリープ", "睡眠", "睡眠", "절전", "سكون", "स्लीप"),
    "after_action_hibernate": (
        "Hibernate", "Ruhezustand", "Veille prolongée", "Hibernar", "Ibernazione", "Hibernar", "Sluimerstand", "Hibernacja", "Гибернация", "Глибокий сон", "Hazırda beklet", "休止状態", "休眠", "休眠",
        "최대 절전 모드", "إسبات", "हाइबरनेट"),
    "after_action_shutdown": (
        "Shut down", "Herunterfahren", "Arrêter", "Apagar", "Arresto", "Desligar", "Afsluiten", "Wyłączenie", "Выключение", "Вимкнення", "Kapat", "シャットダウン", "关机", "關機", "종료", "إيقاف التشغيل", "शट डाउन"),
    "after_parts": (
        "These have to be finished", "Das muss fertig sein", "Doivent être terminés", "Esto debe haber terminado", "Devono essere finiti", "Isto precisa ter terminado", "Dit moet klaar zijn", "To musi być skończone",
        "Должно быть готово", "Має бути готово", "Şunlar bitmiş olmalı", "終わっている必要があるもの", "以下功能必须完成", "以下功能必須完成", "끝나야 하는 기능", "يجب أن ينتهي ما يلي", "ये पूरे होने चाहिए"),
    "after_schedule": (
        "The end of a schedule's hours counts as finished", "Das Ende der Zeitplan-Stunden zählt als fertig", "La fin d'une plage horaire compte comme terminé", "El fin del horario cuenta como terminado",
        "La fine della fascia oraria vale come finito", "O fim do horário conta como terminado", "Het einde van de schema-uren telt als klaar", "Koniec godzin harmonogramu liczy się jako skończone",
        "Конец часов расписания считается завершением", "Кінець годин розкладу вважається завершенням", "Zamanlama saatlerinin sonu bitmiş sayılır", "スケジュールの時間が終わったら完了とみなす",
        "计划时段结束视为完成", "排程時段結束視為完成", "일정 시간이 끝나면 완료로 간주", "انتهاء ساعات الجدول يُعد انتهاءً", "शेड्यूल का समय खत्म होना पूरा माना जाए"),
    "after_idle_minutes": (
        "Nobody at mouse and keyboard for (minutes, 0 = do not look)", "Niemand an Maus und Tastatur seit (Minuten, 0 = nicht beachten)", "Personne à la souris ni au clavier depuis (minutes, 0 = ignorer)",
        "Nadie al ratón ni al teclado desde hace (minutos, 0 = ignorar)", "Nessuno a mouse e tastiera da (minuti, 0 = ignora)", "Ninguém no mouse e teclado há (minutos, 0 = ignorar)",
        "Niemand aan muis en toetsenbord sinds (minuten, 0 = negeren)", "Nikt przy myszy i klawiaturze od (minuty, 0 = pomiń)", "Никто не трогал мышь и клавиатуру (минут, 0 = не учитывать)",
        "Ніхто не чіпав мишу й клавіатуру (хвилин, 0 = не зважати)", "Fare ve klavyeye dokunulmayan süre (dakika, 0 = bakma)", "マウスとキーボードの無操作時間（分、0＝見ない）",
        "鼠标键盘无人操作（分钟，0 = 不检查）", "滑鼠鍵盤無人操作（分鐘，0 = 不檢查）", "마우스·키보드 미사용 시간(분, 0 = 확인 안 함)", "لا أحد على الفأرة ولوحة المفاتيح منذ (دقائق، 0 = تجاهل)",
        "माउस और कीबोर्ड पर कोई नहीं (मिनट, 0 = न देखें)"),
    "after_countdown": (
        "Countdown to cancel it (seconds)", "Countdown zum Abbrechen (Sekunden)", "Compte à rebours pour annuler (secondes)", "Cuenta atrás para cancelar (segundos)", "Conto alla rovescia per annullare (secondi)",
        "Contagem para cancelar (segundos)", "Aftelling om te annuleren (seconden)", "Odliczanie na anulowanie (sekundy)", "Отсчёт для отмены (секунды)", "Відлік для скасування (секунди)",
        "İptal için geri sayım (saniye)", "中止できるカウントダウン（秒）", "可取消的倒计时（秒）", "可取消的倒數（秒）", "취소용 카운트다운(초)", "عدّ تنازلي للإلغاء (ثوانٍ)", "रद्द करने का काउंटडाउन (सेकंड)"),
    "after_respect": (
        "Wait while another program keeps the PC awake (film, download)", "Warten, solange ein anderes Programm den PC wach hält (Film, Download)", "Attendre tant qu'un autre programme garde le PC éveillé (film, téléchargement)",
        "Esperar mientras otro programa mantenga activo el PC (película, descarga)", "Attendi finché un altro programma tiene attivo il PC (film, download)", "Esperar enquanto outro programa mantém o PC acordado (filme, download)",
        "Wachten zolang een ander programma de pc wakker houdt (film, download)", "Czekaj, gdy inny program nie pozwala zasnąć (film, pobieranie)", "Ждать, пока другая программа не даёт ПК уснуть (фильм, загрузка)",
        "Чекати, поки інша програма не дає ПК заснути (фільм, завантаження)", "Başka bir program bilgisayarı uyanık tutarken bekle (film, indirme)", "他のプログラムがスリープを防いでいる間は待つ（動画、ダウンロード）",
        "其他程序保持唤醒时等待（影片、下载）", "其他程式保持喚醒時等待（影片、下載）", "다른 프로그램이 PC를 깨워 두면 기다리기(영화, 다운로드)", "الانتظار ما دام برنامج آخر يبقي الحاسوب مستيقظًا (فيلم، تنزيل)",
        "जब तक कोई और प्रोग्राम PC को जगाए रखे, रुकें (फ़िल्म, डाउनलोड)"),
    "after_window": (
        "Only at certain hours", "Nur zu bestimmten Uhrzeiten", "Seulement à certaines heures", "Solo a ciertas horas", "Solo in certe ore", "Só em certos horários", "Alleen op bepaalde uren", "Tylko w określonych godzinach",
        "Только в определённые часы", "Лише в певні години", "Yalnızca belirli saatlerde", "決まった時間帯のみ", "仅在特定时段", "僅在特定時段", "특정 시간대에만", "في ساعات معينة فقط", "केवल तय घंटों में"),
    "after_from": (
        "From (hour)", "Von (Uhr)", "De (heure)", "Desde (hora)", "Dalle (ora)", "Das (hora)", "Van (uur)", "Od (godzina)", "С (час)", "З (година)", "Başlangıç (saat)", "開始（時）", "从（点）", "從（點）", "시작(시)", "من (ساعة)", "से (घंटा)"),
    "after_to": (
        "To (hour)", "Bis (Uhr)", "À (heure)", "Hasta (hora)", "Alle (ora)", "Até (hora)", "Tot (uur)", "Do (godzina)", "До (час)", "До (година)", "Bitiş (saat)", "終了（時）", "到（点）", "到（點）", "끝(시)", "إلى (ساعة)", "तक (घंटा)"),
    "after_snooze": (
        "\"Later\" waits (minutes)", "\"Später\" wartet (Minuten)", "« Plus tard » attend (minutes)", "«Más tarde» espera (minutos)", "«Più tardi» attende (minuti)", "\"Mais tarde\" espera (minutos)",
        "\"Later\" wacht (minuten)", "„Później” czeka (minuty)", "«Позже» ждёт (минуты)", "«Пізніше» чекає (хвилини)", "\"Sonra\" bekleme süresi (dakika)", "「あとで」の待ち時間（分）", "“稍后”等待（分钟）", "「稍後」等待（分鐘）",
        "\"나중에\" 대기 시간(분)", "«لاحقًا» ينتظر (دقائق)", "\"बाद में\" की प्रतीक्षा (मिनट)"),
    "after_repeat": (
        "Every time (otherwise only once, then it stays on again)", "Jedes Mal (sonst nur einmal, danach bleibt er wieder an)", "À chaque fois (sinon une seule fois, puis il reste allumé)", "Cada vez (si no, solo una vez y luego sigue encendido)",
        "Ogni volta (altrimenti solo una volta, poi resta acceso)", "Sempre (senão só uma vez, depois continua ligado)", "Elke keer (anders één keer, daarna blijft hij weer aan)", "Za każdym razem (inaczej tylko raz, potem znów zostaje włączony)",
        "Каждый раз (иначе один раз, потом снова остаётся включённым)", "Щоразу (інакше один раз, потім знову лишається ввімкненим)", "Her seferinde (yoksa yalnızca bir kez, sonra yine açık kalır)", "毎回行う（オフなら1回だけで、その後はつけたまま）",
        "每次都执行（否则仅一次，之后保持开机）", "每次都執行（否則僅一次，之後保持開機）", "매번(아니면 한 번만, 이후 다시 켜 둠)", "في كل مرة (وإلا مرة واحدة فقط ثم يبقى قيد التشغيل)", "हर बार (वरना केवल एक बार, फिर चालू रहेगा)"),
    "pw_awake": (
        "The PC is being kept awake right now.", "Der PC wird gerade wach gehalten.", "Le PC est maintenu éveillé en ce moment.", "Ahora mismo se mantiene activo el PC.", "Il PC viene tenuto attivo in questo momento.", "O PC está sendo mantido acordado agora.",
        "De pc wordt nu wakker gehouden.", "Komputer jest teraz utrzymywany w gotowości.", "Сейчас ПК не даётся уснуть.", "Зараз ПК не дають заснути.", "Bilgisayar şu anda uyanık tutuluyor.", "現在、PCのスリープを防いでいます。",
        "当前正在保持电脑唤醒。", "目前正在保持電腦喚醒。", "지금 PC를 깨어 있게 하는 중입니다.", "يجري الآن إبقاء الحاسوب مستيقظًا.", "PC को अभी जगाए रखा जा रहा है।"),
    "pw_free": (
        "Nothing keeps the PC awake right now, it may sleep as usual.", "Gerade hält nichts den PC wach, er darf wie gewohnt schlafen.", "Rien ne garde le PC éveillé en ce moment, il peut dormir comme d'habitude.",
        "Ahora nada mantiene activo el PC, puede dormir como siempre.", "Al momento nulla tiene attivo il PC, può sospendersi come al solito.", "Nada mantém o PC acordado agora, ele pode dormir como sempre.",
        "Niets houdt de pc nu wakker, hij mag gewoon slapen.", "Nic teraz nie powstrzymuje komputera, może zasnąć jak zwykle.", "Сейчас ничто не мешает ПК спать, всё как обычно.", "Зараз ніщо не заважає ПК спати, усе як завжди.",
        "Şu anda bilgisayarı uyanık tutan bir şey yok, her zamanki gibi uyuyabilir.", "現在スリープは防いでいません。いつも通りスリープします。", "当前没有保持唤醒，电脑可照常睡眠。", "目前沒有保持喚醒，電腦可照常睡眠。",
        "지금은 PC를 깨워 두지 않으며 평소처럼 절전으로 들어갈 수 있습니다.", "لا شيء يبقي الحاسوب مستيقظًا الآن، ويمكنه النوم كالمعتاد.", "अभी कुछ भी PC को नहीं जगा रहा, वह हमेशा की तरह सो सकता है।"),
    "pw_battery": (
        "On battery: the PC is not kept awake.", "Akkubetrieb: Der PC wird nicht wach gehalten.", "Sur batterie : le PC n'est pas gardé éveillé.", "Con batería: el PC no se mantiene activo.", "A batteria: il PC non viene tenuto attivo.",
        "Na bateria: o PC não é mantido acordado.", "Op de accu: de pc wordt niet wakker gehouden.", "Na baterii: komputer może zasnąć.", "От батареи: ПК может уснуть.", "Від батареї: ПК може заснути.", "Pilde: bilgisayar uyanık tutulmuyor.",
        "バッテリー使用中：スリープは防ぎません。", "使用电池：不保持唤醒。", "使用電池：不保持喚醒。", "배터리 사용 중: PC를 깨워 두지 않습니다.", "بالبطارية: لا يُبقى الحاسوب مستيقظًا.", "बैटरी पर: PC को जगाए नहीं रखा जाता।"),
    "pw_cannot": (
        "This PC cannot do that: {action}. It stays on.", "Das kann dieser PC nicht: {action}. Er bleibt an.", "Ce PC ne sait pas faire cela : {action}. Il reste allumé.", "Este PC no puede hacerlo: {action}. Sigue encendido.",
        "Questo PC non può farlo: {action}. Resta acceso.", "Este PC não consegue fazer isso: {action}. Continua ligado.", "Dat kan deze pc niet: {action}. Hij blijft aan.", "Ten komputer tego nie potrafi: {action}. Zostaje włączony.",
        "Этот ПК так не умеет: {action}. Он остаётся включённым.", "Цей ПК так не вміє: {action}. Він лишається ввімкненим.", "Bu bilgisayar bunu yapamıyor: {action}. Açık kalıyor.", "このPCではできません：{action}。つけたままにします。",
        "此电脑不支持：{action}。保持开机。", "此電腦不支援：{action}。保持開機。", "이 PC에서는 할 수 없습니다: {action}. 켜 둡니다.", "لا يستطيع هذا الحاسوب ذلك: {action}. سيبقى قيد التشغيل.", "यह PC ऐसा नहीं कर सकता: {action}। चालू रहेगा।"),
    "pw_hiber_tip": (
        "Hibernation can be switched on in Windows: open a terminal as administrator and enter: powercfg /hibernate on", "Den Ruhezustand kann man in Windows einschalten: Terminal als Administrator öffnen und eingeben: powercfg /hibernate on",
        "La veille prolongée s'active dans Windows : ouvrez un terminal en administrateur et saisissez : powercfg /hibernate on", "La hibernación se activa en Windows: abre un terminal como administrador y escribe: powercfg /hibernate on",
        "L'ibernazione si attiva in Windows: apri un terminale come amministratore e scrivi: powercfg /hibernate on", "A hibernação pode ser ativada no Windows: abra um terminal como administrador e digite: powercfg /hibernate on",
        "De sluimerstand zet je in Windows aan: open een terminal als administrator en typ: powercfg /hibernate on", "Hibernację można włączyć w Windows: otwórz terminal jako administrator i wpisz: powercfg /hibernate on",
        "Гибернацию можно включить в Windows: откройте терминал от имени администратора и введите: powercfg /hibernate on", "Глибокий сон можна ввімкнути у Windows: відкрийте термінал від імені адміністратора й введіть: powercfg /hibernate on",
        "Hazırda bekletme Windows'ta açılabilir: terminali yönetici olarak açıp şunu yazın: powercfg /hibernate on", "休止状態はWindowsで有効にできます。管理者としてターミナルを開き、次を入力：powercfg /hibernate on",
        "可在 Windows 中开启休眠：以管理员身份打开终端并输入：powercfg /hibernate on", "可在 Windows 中開啟休眠：以系統管理員身分開啟終端機並輸入：powercfg /hibernate on",
        "최대 절전 모드는 Windows에서 켤 수 있습니다. 관리자 권한 터미널에 입력: powercfg /hibernate on", "يمكن تفعيل الإسبات في Windows: افتح الطرفية كمسؤول واكتب: powercfg /hibernate on",
        "हाइबरनेट Windows में चालू किया जा सकता है: एडमिनिस्ट्रेटर के रूप में टर्मिनल खोलें और लिखें: powercfg /hibernate on"),
    "pw_done": (
        "Everything is finished", "Alles ist fertig", "Tout est terminé", "Todo ha terminado", "Tutto è finito", "Tudo terminou", "Alles is klaar", "Wszystko skończone", "Всё готово", "Усе готово", "Her şey bitti", "すべて終わりました",
        "全部完成", "全部完成", "모두 끝났습니다", "انتهى كل شيء", "सब पूरा हो गया"),
    "pw_next": (
        "{action} in", "{action} in", "{action} dans", "{action} en", "{action} tra", "{action} em", "{action} over", "{action} za", "{action} через", "{action} через", "{action}, kalan süre", "{action}まで", "距离{action}还有", "距離{action}還有",
        "{action}까지", "{action} خلال", "{action} में बचा समय"),
    "pw_next_wait": (
        "Next: {action}", "Als Nächstes: {action}", "Ensuite : {action}", "Después: {action}", "Poi: {action}", "Depois: {action}", "Daarna: {action}", "Następnie: {action}", "Далее: {action}", "Далі: {action}", "Sırada: {action}", "次：{action}",
        "接下来：{action}", "接下來：{action}", "다음: {action}", "التالي: {action}", "आगे: {action}"),
    "pw_tip": (
        "As soon as somebody uses mouse or keyboard, the countdown stops.", "Sobald jemand Maus oder Tastatur benutzt, hält der Countdown an.", "Dès que quelqu'un touche la souris ou le clavier, le compte à rebours s'arrête.",
        "En cuanto alguien usa el ratón o el teclado, la cuenta atrás se detiene.", "Appena qualcuno usa mouse o tastiera, il conto alla rovescia si ferma.", "Assim que alguém usa o mouse ou o teclado, a contagem para.",
        "Zodra iemand muis of toetsenbord gebruikt, stopt de aftelling.", "Gdy tylko ktoś użyje myszy lub klawiatury, odliczanie się zatrzyma.", "Как только кто-то тронет мышь или клавиатуру, отсчёт остановится.",
        "Щойно хтось торкнеться миші чи клавіатури, відлік зупиниться.", "Biri fareyi veya klavyeyi kullanınca geri sayım durur.", "マウスやキーボードを操作すると、カウントダウンは止まります。", "一旦有人使用鼠标或键盘，倒计时就会停止。",
        "一旦有人使用滑鼠或鍵盤，倒數就會停止。", "마우스나 키보드를 쓰면 카운트다운이 멈춥니다.", "بمجرد أن يستخدم أحد الفأرة أو لوحة المفاتيح يتوقف العدّ.", "जैसे ही कोई माउस या कीबोर्ड छूता है, काउंटडाउन रुक जाता है।"),
    "pw_cancel": (
        "Cancel, stay on", "Abbrechen, anbleiben", "Annuler, rester allumé", "Cancelar, seguir encendido", "Annulla, resta acceso", "Cancelar, continuar ligado", "Annuleren, aan blijven", "Anuluj, zostaw włączony", "Отмена, не выключать",
        "Скасувати, не вимикати", "İptal, açık kalsın", "中止してつけたまま", "取消，保持开机", "取消，保持開機", "취소하고 켜 두기", "إلغاء والبقاء قيد التشغيل", "रद्द करें, चालू रखें"),
    "pw_later": (
        "Later ({n} min)", "Später ({n} min)", "Plus tard ({n} min)", "Más tarde ({n} min)", "Più tardi ({n} min)", "Mais tarde ({n} min)", "Later ({n} min)", "Później ({n} min)", "Позже ({n} мин)", "Пізніше ({n} хв)", "Sonra ({n} dk)", "あとで（{n}分）",
        "稍后（{n} 分钟）", "稍後（{n} 分鐘）", "나중에({n}분)", "لاحقًا ({n} د)", "बाद में ({n} मिनट)"),
    "pw_go": (
        "Now", "Jetzt", "Maintenant", "Ahora", "Adesso", "Agora", "Nu", "Teraz", "Сейчас", "Зараз", "Şimdi", "今すぐ", "立即", "立即", "지금", "الآن", "अभी"),
    "pw_why_snooze": (
        "Everything is finished. You chose \"later\".", "Alles ist fertig. Du hast \"später\" gewählt.", "Tout est terminé. Vous avez choisi « plus tard ».", "Todo ha terminado. Has elegido «más tarde».", "Tutto è finito. Hai scelto «più tardi».",
        "Tudo terminou. Você escolheu \"mais tarde\".", "Alles is klaar. Je koos \"later\".", "Wszystko skończone. Wybrano „później”.", "Всё готово. Вы выбрали «позже».", "Усе готово. Ви вибрали «пізніше».", "Her şey bitti. \"Sonra\" seçtiniz.",
        "すべて終わりました。「あとで」が選ばれています。", "全部完成。您选择了“稍后”。", "全部完成。您選擇了「稍後」。", "모두 끝났습니다. \"나중에\"를 선택했습니다.", "انتهى كل شيء. اخترت «لاحقًا».", "सब पूरा। आपने \"बाद में\" चुना है।"),
    "pw_why_hours": (
        "Everything is finished. Waiting for the chosen hours.", "Alles ist fertig. Es wartet auf die gewählte Uhrzeit.", "Tout est terminé. En attente des heures choisies.", "Todo ha terminado. Esperando a las horas elegidas.",
        "Tutto è finito. In attesa delle ore scelte.", "Tudo terminou. Aguardando o horário escolhido.", "Alles is klaar. Wacht op de gekozen uren.", "Wszystko skończone. Czeka na wybrane godziny.", "Всё готово. Ждём выбранных часов.",
        "Усе готово. Чекаємо вибраних годин.", "Her şey bitti. Seçilen saatler bekleniyor.", "すべて終わりました。指定の時間帯を待っています。", "全部完成。正在等待所选时段。", "全部完成。正在等待所選時段。", "모두 끝났습니다. 선택한 시간대를 기다립니다.",
        "انتهى كل شيء. بانتظار الساعات المختارة.", "सब पूरा। चुने हुए समय की प्रतीक्षा है।"),
    "pw_why_game": (
        "Everything is finished. Waiting because you are playing.", "Alles ist fertig. Es wartet, weil du gerade spielst.", "Tout est terminé. En attente, car vous jouez.", "Todo ha terminado. Espera porque estás jugando.", "Tutto è finito. In attesa perché stai giocando.",
        "Tudo terminou. Aguardando porque você está jogando.", "Alles is klaar. Wacht omdat je aan het spelen bent.", "Wszystko skończone. Czeka, bo grasz.", "Всё готово. Ждём, потому что вы играете.", "Усе готово. Чекаємо, бо ви граєте.",
        "Her şey bitti. Oyun oynadığınız için bekleniyor.", "すべて終わりました。ゲーム中のため待っています。", "全部完成。您正在玩游戏，因此等待。", "全部完成。您正在玩遊戲，因此等待。", "모두 끝났습니다. 게임 중이라 기다립니다.", "انتهى كل شيء. الانتظار لأنك تلعب الآن.",
        "सब पूरा। आप खेल रहे हैं, इसलिए प्रतीक्षा है।"),
    "pw_why_input": (
        "Everything is finished. Waiting until nobody uses the PC any more.", "Alles ist fertig. Es wartet, bis niemand mehr am PC ist.", "Tout est terminé. En attente que plus personne n'utilise le PC.", "Todo ha terminado. Espera hasta que nadie use el PC.",
        "Tutto è finito. In attesa che nessuno usi più il PC.", "Tudo terminou. Aguardando até ninguém mais usar o PC.", "Alles is klaar. Wacht tot niemand de pc meer gebruikt.", "Wszystko skończone. Czeka, aż nikt nie będzie używać komputera.",
        "Всё готово. Ждём, пока за ПК никого не будет.", "Усе готово. Чекаємо, поки за ПК нікого не буде.", "Her şey bitti. Bilgisayarı kimse kullanmayana kadar bekleniyor.", "すべて終わりました。誰もPCを使わなくなるまで待っています。",
        "全部完成。正在等待无人使用电脑。", "全部完成。正在等待無人使用電腦。", "모두 끝났습니다. 아무도 PC를 쓰지 않을 때까지 기다립니다.", "انتهى كل شيء. بانتظار ألا يستخدم أحد الحاسوب.", "सब पूरा। जब तक कोई PC इस्तेमाल कर रहा है, प्रतीक्षा है।"),
    "pw_why_other": (
        "Everything is finished. Another program still keeps the PC awake.", "Alles ist fertig. Ein anderes Programm hält den PC noch wach.", "Tout est terminé. Un autre programme garde encore le PC éveillé.", "Todo ha terminado. Otro programa mantiene activo el PC.",
        "Tutto è finito. Un altro programma tiene ancora attivo il PC.", "Tudo terminou. Outro programa ainda mantém o PC acordado.", "Alles is klaar. Een ander programma houdt de pc nog wakker.", "Wszystko skończone. Inny program nie pozwala jeszcze zasnąć.",
        "Всё готово. Другая программа ещё не даёт ПК уснуть.", "Усе готово. Інша програма ще не дає ПК заснути.", "Her şey bitti. Başka bir program bilgisayarı hâlâ uyanık tutuyor.", "すべて終わりました。他のプログラムがまだスリープを防いでいます。",
        "全部完成。另一个程序仍在保持电脑唤醒。", "全部完成。另一個程式仍在保持電腦喚醒。", "모두 끝났습니다. 다른 프로그램이 아직 PC를 깨워 두고 있습니다.", "انتهى كل شيء. برنامج آخر ما زال يبقي الحاسوب مستيقظًا.", "सब पूरा। कोई और प्रोग्राम अभी PC को जगाए हुए है।"),
    "pw_note": (
        "Everything is finished. {action} in {time}.", "Alles ist fertig. {action} in {time}.", "Tout est terminé. {action} dans {time}.", "Todo ha terminado. {action} en {time}.", "Tutto è finito. {action} tra {time}.", "Tudo terminou. {action} em {time}.",
        "Alles is klaar. {action} over {time}.", "Wszystko skończone. {action} za {time}.", "Всё готово. {action} через {time}.", "Усе готово. {action} через {time}.", "Her şey bitti. {time} sonra: {action}.", "すべて終わりました。{time}後に{action}。",
        "全部完成。{time} 后{action}。", "全部完成。{time} 後{action}。", "모두 끝났습니다. {time} 후 {action}.", "انتهى كل شيء. {action} خلال {time}.", "सब पूरा। {time} में {action}।"),
    "pw_note_phone": (
        "To prevent it, tap \"Stop everything\".", "Zum Verhindern auf \"Alles stoppen\" tippen.", "Pour l'empêcher, touchez « Tout arrêter ».", "Para evitarlo, toca «Detener todo».", "Per impedirlo, tocca «Ferma tutto».", "Para impedir, toque em \"Parar tudo\".",
        "Tik op \"Alles stoppen\" om het te voorkomen.", "Aby temu zapobiec, stuknij „Zatrzymaj wszystko”.", "Чтобы не допустить, нажмите «Остановить всё».", "Щоб не допустити, торкніться «Зупинити все».", "Engellemek için \"Her şeyi durdur\"a dokunun.",
        "止めるには「すべて停止」をタップ。", "要阻止，请点按“全部停止”。", "要阻止，請點選「全部停止」。", "막으려면 \"모두 중지\"를 누르세요.", "لمنع ذلك اضغط «إيقاف كل شيء».", "रोकने के लिए \"सब कुछ रोकें\" पर टैप करें।"),
    "pw_now": (
        "Everything is finished, now: {action}", "Alles ist fertig, jetzt: {action}", "Tout est terminé, maintenant : {action}", "Todo ha terminado, ahora: {action}", "Tutto è finito, adesso: {action}", "Tudo terminou, agora: {action}", "Alles is klaar, nu: {action}",
        "Wszystko skończone, teraz: {action}", "Всё готово, сейчас: {action}", "Усе готово, зараз: {action}", "Her şey bitti, şimdi: {action}", "すべて終わりました。実行：{action}", "全部完成，现在：{action}", "全部完成，現在：{action}", "모두 끝났습니다. 지금: {action}",
        "انتهى كل شيء، الآن: {action}", "सब पूरा, अब: {action}"),
    "pw_failed": (
        "The PC stays on, that did not work: {action} ({error})", "Der PC bleibt an, das hat nicht geklappt: {action} ({error})", "Le PC reste allumé, cela n'a pas marché : {action} ({error})", "El PC sigue encendido, no ha funcionado: {action} ({error})",
        "Il PC resta acceso, non ha funzionato: {action} ({error})", "O PC continua ligado, não funcionou: {action} ({error})", "De pc blijft aan, dat lukte niet: {action} ({error})", "Komputer zostaje włączony, nie udało się: {action} ({error})",
        "ПК остаётся включённым, не получилось: {action} ({error})", "ПК лишається ввімкненим, не вийшло: {action} ({error})", "Bilgisayar açık kalıyor, işe yaramadı: {action} ({error})", "PCはついたままです。失敗しました：{action}（{error}）",
        "电脑保持开机，操作失败：{action}（{error}）", "電腦保持開機，操作失敗：{action}（{error}）", "PC는 켜진 채입니다. 실패: {action} ({error})", "يبقى الحاسوب قيد التشغيل، لم ينجح ذلك: {action} ({error})", "PC चालू है, यह नहीं हुआ: {action} ({error})"),
    "pw_cancelled": (
        "Cancelled: the PC stays on.", "Abgebrochen: Der PC bleibt an.", "Annulé : le PC reste allumé.", "Cancelado: el PC sigue encendido.", "Annullato: il PC resta acceso.", "Cancelado: o PC continua ligado.", "Geannuleerd: de pc blijft aan.",
        "Anulowano: komputer zostaje włączony.", "Отменено: ПК остаётся включённым.", "Скасовано: ПК лишається ввімкненим.", "İptal edildi: bilgisayar açık kalıyor.", "中止しました。PCはついたままです。", "已取消：电脑保持开机。", "已取消：電腦保持開機。",
        "취소됨: PC를 켜 둡니다.", "أُلغي: يبقى الحاسوب قيد التشغيل.", "रद्द: PC चालू रहेगा।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
