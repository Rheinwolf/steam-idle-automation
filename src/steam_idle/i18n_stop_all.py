"""Texts of "Stop everything" (v4.4.0) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The Flutter app uses the same wording
(German text = key), see ``flutter_preview/lib/core/stop_all_texts.dart``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    # -- the two buttons and what they say ---------------------------------------------------------
    "stopall_btn": (
        "Stop everything", "Alles stoppen", "Tout arrêter", "Detener todo", "Ferma tutto", "Parar tudo", "Alles stoppen", "Zatrzymaj wszystko",
        "Остановить всё", "Зупинити все", "Her şeyi durdur", "すべて停止", "全部停止", "全部停止", "모두 중지", "إيقاف كل شيء", "सब कुछ रोकें"),
    "stopall_quit_btn": (
        "Stop everything and quit", "Alles stoppen und beenden", "Tout arrêter et quitter", "Detener todo y salir", "Ferma tutto ed esci",
        "Parar tudo e sair", "Alles stoppen en afsluiten", "Zatrzymaj wszystko i zakończ", "Остановить всё и выйти", "Зупинити все і вийти",
        "Her şeyi durdur ve çık", "すべて停止して終了", "全部停止并退出", "全部停止並結束", "모두 중지하고 종료", "إيقاف كل شيء والخروج", "सब कुछ रोकें और बंद करें"),
    "stopall_done": (
        "Everything has stopped.", "Alles ist gestoppt.", "Tout est arrêté.", "Todo está detenido.", "È tutto fermo.", "Tudo parou.", "Alles is gestopt.",
        "Wszystko zatrzymane.", "Всё остановлено.", "Усе зупинено.", "Her şey durdu.", "すべて停止しました。", "已全部停止。", "已全部停止。", "모두 중지되었습니다.", "توقف كل شيء.", "सब कुछ रुक गया है।"),
    "stopall_running": (
        "Stopping everything … still running: {n}", "Alles wird gestoppt … noch aktiv: {n}", "Arrêt de tout … encore actifs : {n}", "Deteniendo todo … aún activos: {n}",
        "Arresto di tutto … ancora attivi: {n}", "Parando tudo … ainda ativos: {n}", "Alles wordt gestopt … nog actief: {n}", "Zatrzymywanie wszystkiego … jeszcze aktywne: {n}",
        "Останавливаю всё … ещё работает: {n}", "Зупиняю все … ще працює: {n}", "Her şey durduruluyor … hâlâ çalışan: {n}", "すべて停止中… 残り: {n}",
        "正在全部停止… 仍在运行：{n}", "正在全部停止… 仍在執行：{n}", "모두 중지하는 중… 아직 실행 중: {n}", "جارٍ إيقاف كل شيء … ما زال يعمل: {n}", "सब कुछ रोका जा रहा है … अभी चालू: {n}"),
    "stopall_held": (
        "Automatic starts rest until you start something yourself.", "Automatische Starts ruhen, bis du selbst etwas startest.",
        "Les démarrages automatiques sont suspendus jusqu'à ce que vous lanciez quelque chose.", "Los inicios automáticos descansan hasta que inicies algo tú mismo.",
        "Gli avvii automatici restano fermi finché non avvii qualcosa tu.", "Os inícios automáticos ficam suspensos até você iniciar algo.",
        "Automatische starts rusten tot je zelf iets start.", "Automatyczne starty są wstrzymane, dopóki sam czegoś nie uruchomisz.",
        "Автоматические запуски приостановлены, пока вы сами что-нибудь не запустите.", "Автоматичні запуски призупинено, доки ви самі щось не запустите.",
        "Sen bir şey başlatana kadar otomatik başlatmalar bekler.", "自分で何かを開始するまで、自動開始は休止します。", "在您手动启动之前，自动启动保持暂停。",
        "在您手動啟動之前，自動啟動保持暫停。", "직접 무언가를 시작할 때까지 자동 시작은 쉽니다.", "تتوقف عمليات البدء التلقائي حتى تبدأ شيئًا بنفسك.",
        "जब तक आप खुद कुछ शुरू नहीं करते, अपने आप शुरू होना रुका रहेगा।"),
    "stopall_held_until": (
        "Automatic starts rest until {time}.", "Automatische Starts ruhen bis {time}.", "Les démarrages automatiques sont suspendus jusqu'à {time}.",
        "Los inicios automáticos descansan hasta las {time}.", "Gli avvii automatici restano fermi fino alle {time}.", "Os inícios automáticos ficam suspensos até {time}.",
        "Automatische starts rusten tot {time}.", "Automatyczne starty są wstrzymane do {time}.", "Автоматические запуски приостановлены до {time}.",
        "Автоматичні запуски призупинено до {time}.", "Otomatik başlatmalar {time} saatine kadar bekler.", "自動開始は {time} まで休止します。", "自动启动暂停至 {time}。",
        "自動啟動暫停至 {time}。", "자동 시작은 {time}까지 쉽니다.", "تتوقف عمليات البدء التلقائي حتى {time}.", "अपने आप शुरू होना {time} तक रुका रहेगा।"),
    "stopall_resume": (
        "Resume automatic starts", "Automatik fortsetzen", "Reprendre l'automatisme", "Reanudar lo automático", "Riprendi gli automatismi", "Retomar automático",
        "Automatisch hervatten", "Wznów automatykę", "Включить автозапуски", "Увімкнути автозапуски", "Otomatiği sürdür", "自動開始を再開", "恢复自动启动", "恢復自動啟動",
        "자동 시작 재개", "استئناف التلقائي", "अपने आप शुरू होना फिर चालू करें"),
    "stopall_resumed": (
        "Automatic starts are on again.", "Automatische Starts sind wieder erlaubt.", "Les démarrages automatiques sont de nouveau actifs.",
        "Los inicios automáticos vuelven a estar activos.", "Gli avvii automatici sono di nuovo attivi.", "Os inícios automáticos estão ativos de novo.",
        "Automatische starts zijn weer toegestaan.", "Automatyczne starty znów działają.", "Автоматические запуски снова включены.", "Автоматичні запуски знову ввімкнено.",
        "Otomatik başlatmalar yeniden açık.", "自動開始を再び有効にしました。", "自动启动已恢复。", "自動啟動已恢復。", "자동 시작이 다시 켜졌습니다.", "عادت عمليات البدء التلقائي.",
        "अपने आप शुरू होना फिर चालू है।"),
    "stopall_ask": (
        "Stop everything now?\n\nRunning: {parts}", "Jetzt alles stoppen?\n\nAktiv: {parts}", "Tout arrêter maintenant ?\n\nEn cours : {parts}",
        "¿Detener todo ahora?\n\nEn marcha: {parts}", "Fermare tutto adesso?\n\nIn corso: {parts}", "Parar tudo agora?\n\nEm execução: {parts}",
        "Nu alles stoppen?\n\nActief: {parts}", "Zatrzymać teraz wszystko?\n\nAktywne: {parts}", "Остановить всё сейчас?\n\nРаботает: {parts}",
        "Зупинити все зараз?\n\nПрацює: {parts}", "Şimdi her şey durdurulsun mu?\n\nÇalışan: {parts}", "今すぐすべて停止しますか？\n\n実行中: {parts}",
        "现在全部停止吗？\n\n正在运行：{parts}", "現在全部停止嗎？\n\n正在執行：{parts}", "지금 모두 중지할까요?\n\n실행 중: {parts}", "إيقاف كل شيء الآن؟\n\nقيد التشغيل: {parts}",
        "अभी सब कुछ रोकें?\n\nचालू: {parts}"),
    "stopall_quit_ask": (
        "Stop everything and close the program?\n\nRunning: {parts}", "Alles stoppen und das Programm beenden?\n\nAktiv: {parts}",
        "Tout arrêter et fermer le programme ?\n\nEn cours : {parts}", "¿Detener todo y cerrar el programa?\n\nEn marcha: {parts}",
        "Fermare tutto e chiudere il programma?\n\nIn corso: {parts}", "Parar tudo e fechar o programa?\n\nEm execução: {parts}",
        "Alles stoppen en het programma afsluiten?\n\nActief: {parts}", "Zatrzymać wszystko i zamknąć program?\n\nAktywne: {parts}",
        "Остановить всё и закрыть программу?\n\nРаботает: {parts}", "Зупинити все й закрити програму?\n\nПрацює: {parts}",
        "Her şey durdurulup program kapatılsın mı?\n\nÇalışan: {parts}", "すべて停止してプログラムを終了しますか？\n\n実行中: {parts}", "全部停止并关闭程序吗？\n\n正在运行：{parts}",
        "全部停止並關閉程式嗎？\n\n正在執行：{parts}", "모두 중지하고 프로그램을 닫을까요?\n\n실행 중: {parts}", "إيقاف كل شيء وإغلاق البرنامج؟\n\nقيد التشغيل: {parts}",
        "सब कुछ रोककर प्रोग्राम बंद करें?\n\nचालू: {parts}"),
    "stopall_nothing": (
        "nothing", "nichts", "rien", "nada", "niente", "nada", "niets", "nic", "ничего", "нічого", "hiçbir şey", "なし", "无", "無", "없음", "لا شيء", "कुछ नहीं"),
    "stopall_quit_title": (
        "Shutting down", "Alles fährt herunter", "Arrêt en cours", "Cerrando todo", "Chiusura in corso", "Encerrando", "Alles wordt afgesloten", "Zamykanie",
        "Завершение работы", "Завершення роботи", "Kapatılıyor", "終了しています", "正在关闭", "正在關閉", "종료하는 중", "جارٍ الإغلاق", "बंद हो रहा है"),
    "stopall_quit_note": (
        "Games are ended cleanly and everything is saved. Then the program closes by itself.", "Spiele werden sauber beendet und alles wird gespeichert. Danach schließt sich das Programm von selbst.",
        "Les jeux sont arrêtés proprement et tout est enregistré. Le programme se ferme ensuite tout seul.", "Los juegos se cierran correctamente y todo se guarda. Después el programa se cierra solo.",
        "I giochi vengono chiusi correttamente e tutto viene salvato. Poi il programma si chiude da solo.", "Os jogos são encerrados corretamente e tudo é salvo. Depois o programa se fecha sozinho.",
        "Spellen worden netjes afgesloten en alles wordt opgeslagen. Daarna sluit het programma vanzelf.", "Gry są poprawnie zamykane i wszystko zostaje zapisane. Potem program zamknie się sam.",
        "Игры завершаются корректно, всё сохраняется. Затем программа закроется сама.", "Ігри коректно завершуються, усе зберігається. Потім програма закриється сама.",
        "Oyunlar düzgünce kapatılır ve her şey kaydedilir. Sonra program kendiliğinden kapanır.", "ゲームを正しく終了し、すべて保存します。その後プログラムは自動で閉じます。",
        "游戏会正常结束，所有内容都会保存，随后程序自动关闭。", "遊戲會正常結束，所有內容都會儲存，隨後程式自動關閉。",
        "게임을 정상적으로 종료하고 모든 것을 저장한 뒤 프로그램이 저절로 닫힙니다.", "تُنهى الألعاب بشكل سليم ويُحفظ كل شيء، ثم يُغلق البرنامج تلقائيًا.",
        "गेम ठीक से बंद होते हैं और सब कुछ सहेजा जाता है। फिर प्रोग्राम अपने आप बंद हो जाता है।"),
    "stopall_quit_now": (
        "Quit right now", "Sofort beenden", "Quitter tout de suite", "Salir ya", "Esci subito", "Sair agora", "Meteen afsluiten", "Zakończ natychmiast",
        "Выйти немедленно", "Вийти негайно", "Hemen çık", "今すぐ終了", "立即退出", "立即結束", "바로 종료", "خروج فوري", "तुरंत बंद करें"),
    # -- settings ----------------------------------------------------------------------------------
    "stopall_hint": (
        "Two clear buttons instead of the window's X: one stops all work and leaves the program open, the other also shuts the program down completely, not just next to the clock.",
        "Zwei klare Knöpfe statt des X am Fenster: Einer stoppt alle Arbeiten und lässt das Programm offen, der andere fährt zusätzlich das Programm ganz herunter, nicht nur neben die Uhr.",
        "Deux boutons clairs au lieu du X de la fenêtre : l'un arrête tout le travail et laisse le programme ouvert, l'autre ferme aussi complètement le programme, pas seulement près de l'horloge.",
        "Dos botones claros en lugar de la X de la ventana: uno detiene todo el trabajo y deja el programa abierto, el otro además cierra el programa por completo, no solo junto al reloj.",
        "Due pulsanti chiari al posto della X della finestra: uno ferma tutto il lavoro e lascia aperto il programma, l'altro chiude anche del tutto il programma, non solo accanto all'orologio.",
        "Dois botões claros em vez do X da janela: um para todo o trabalho e deixa o programa aberto, o outro também fecha o programa por completo, não só ao lado do relógio.",
        "Twee duidelijke knoppen in plaats van de X van het venster: de ene stopt al het werk en laat het programma open, de andere sluit ook het programma helemaal af, niet alleen naast de klok.",
        "Dwa jasne przyciski zamiast X okna: jeden zatrzymuje całą pracę i zostawia program otwarty, drugi dodatkowo całkowicie zamyka program, a nie tylko chowa go obok zegara.",
        "Две понятные кнопки вместо крестика окна: одна останавливает всю работу и оставляет программу открытой, другая ещё и полностью закрывает программу, а не просто прячет её у часов.",
        "Дві зрозумілі кнопки замість хрестика вікна: одна зупиняє всю роботу й лишає програму відкритою, друга ще й повністю закриває програму, а не просто ховає її біля годинника.",
        "Penceredeki X yerine iki net düğme: biri tüm işleri durdurur ve programı açık bırakır, diğeri programı da tamamen kapatır, yalnızca saatin yanına küçültmez.",
        "ウィンドウの×の代わりに分かりやすい2つのボタン。1つはすべての作業を止めてプログラムは開いたまま、もう1つは時計の横に隠すのではなくプログラムも完全に終了します。",
        "用两个明确的按钮代替窗口的 X：一个停止所有工作并保持程序打开，另一个还会彻底关闭程序，而不只是缩到时钟旁。",
        "用兩個明確的按鈕代替視窗的 X：一個停止所有工作並保持程式開啟，另一個還會徹底關閉程式，而不只是縮到時鐘旁。",
        "창의 X 대신 분명한 버튼 두 개: 하나는 모든 작업을 멈추고 프로그램은 열어 두며, 다른 하나는 시계 옆에 숨기는 것이 아니라 프로그램까지 완전히 종료합니다.",
        "زران واضحان بدلًا من علامة X في النافذة: أحدهما يوقف كل العمل ويترك البرنامج مفتوحًا، والآخر يغلق البرنامج أيضًا بالكامل وليس بجانب الساعة فقط.",
        "विंडो के X की जगह दो साफ़ बटन: एक सारा काम रोकता है और प्रोग्राम खुला रखता है, दूसरा प्रोग्राम को भी पूरी तरह बंद करता है, सिर्फ़ घड़ी के पास नहीं छिपाता।"),
    "stopall_buttons": (
        "Buttons at the top of the window", "Knöpfe oben im Fenster", "Boutons en haut de la fenêtre", "Botones en la parte superior", "Pulsanti in alto nella finestra", "Botões no topo da janela",
        "Knoppen boven in het venster", "Przyciski u góry okna", "Кнопки вверху окна", "Кнопки вгорі вікна", "Pencerenin üstündeki düğmeler", "ウィンドウ上部のボタン", "窗口顶部的按钮",
        "視窗頂部的按鈕", "창 위쪽의 버튼", "الأزرار أعلى النافذة", "विंडो के ऊपर के बटन"),
    "stopall_buttons_both": (
        "Both (recommended)", "Beide (empfohlen)", "Les deux (recommandé)", "Ambos (recomendado)", "Entrambi (consigliato)", "Ambos (recomendado)", "Beide (aanbevolen)", "Oba (zalecane)",
        "Обе (рекомендуется)", "Обидві (рекомендовано)", "İkisi de (önerilen)", "両方（推奨）", "两个都显示（推荐）", "兩個都顯示（建議）", "둘 다(권장)", "كلاهما (موصى به)", "दोनों (अनुशंसित)"),
    "stopall_buttons_stop": (
        "Only \"Stop everything\"", "Nur „Alles stoppen“", "Seulement « Tout arrêter »", "Solo «Detener todo»", "Solo «Ferma tutto»", "Só \"Parar tudo\"", "Alleen \"Alles stoppen\"",
        "Tylko „Zatrzymaj wszystko”", "Только «Остановить всё»", "Лише «Зупинити все»", "Yalnızca \"Her şeyi durdur\"", "「すべて停止」のみ", "仅“全部停止”", "僅「全部停止」", "\"모두 중지\"만",
        "«إيقاف كل شيء» فقط", "केवल \"सब कुछ रोकें\""),
    "stopall_buttons_quit": (
        "Only \"Stop everything and quit\"", "Nur „Alles stoppen und beenden“", "Seulement « Tout arrêter et quitter »", "Solo «Detener todo y salir»", "Solo «Ferma tutto ed esci»",
        "Só \"Parar tudo e sair\"", "Alleen \"Alles stoppen en afsluiten\"", "Tylko „Zatrzymaj wszystko i zakończ”", "Только «Остановить всё и выйти»", "Лише «Зупинити все і вийти»",
        "Yalnızca \"Her şeyi durdur ve çık\"", "「すべて停止して終了」のみ", "仅“全部停止并退出”", "僅「全部停止並結束」", "\"모두 중지하고 종료\"만", "«إيقاف كل شيء والخروج» فقط", "केवल \"सब कुछ रोकें और बंद करें\""),
    "stopall_buttons_none": (
        "None (still in the menu next to the clock)", "Keine (im Menü neben der Uhr bleiben sie)", "Aucun (restent dans le menu près de l'horloge)", "Ninguno (siguen en el menú junto al reloj)",
        "Nessuno (restano nel menu accanto all'orologio)", "Nenhum (continuam no menu ao lado do relógio)", "Geen (blijven in het menu naast de klok)", "Żadne (zostają w menu obok zegara)",
        "Никаких (остаются в меню у часов)", "Жодних (лишаються в меню біля годинника)", "Hiçbiri (saatin yanındaki menüde kalır)", "なし（時計横のメニューには残ります）", "都不显示（时钟旁的菜单中仍有）",
        "都不顯示（時鐘旁的選單中仍有）", "없음(시계 옆 메뉴에는 남음)", "لا شيء (تبقى في القائمة بجانب الساعة)", "कोई नहीं (घड़ी के पास के मेनू में रहेंगे)"),
    "stopall_ask_label": (
        "Ask before stopping", "Vor dem Stoppen nachfragen", "Demander avant d'arrêter", "Preguntar antes de detener", "Chiedi prima di fermare", "Perguntar antes de parar",
        "Vragen vóór het stoppen", "Pytaj przed zatrzymaniem", "Спрашивать перед остановкой", "Питати перед зупинкою", "Durdurmadan önce sor", "停止前に確認する", "停止前询问", "停止前詢問",
        "중지 전에 묻기", "السؤال قبل الإيقاف", "रोकने से पहले पूछें"),
    "stopall_quit_ask_label": (
        "Ask before stopping and quitting", "Vor dem Stoppen und Beenden nachfragen", "Demander avant d'arrêter et de quitter", "Preguntar antes de detener y salir", "Chiedi prima di fermare e uscire",
        "Perguntar antes de parar e sair", "Vragen vóór stoppen en afsluiten", "Pytaj przed zatrzymaniem i zakończeniem", "Спрашивать перед остановкой и выходом", "Питати перед зупинкою та виходом",
        "Durdurup çıkmadan önce sor", "停止して終了する前に確認する", "停止并退出前询问", "停止並結束前詢問", "중지하고 종료하기 전에 묻기", "السؤال قبل الإيقاف والخروج", "रोकने और बंद करने से पहले पूछें"),
    "stopall_when_never": (
        "Never, one click is enough (recommended)", "Nie, ein Klick genügt (empfohlen)", "Jamais, un clic suffit (recommandé)", "Nunca, basta un clic (recomendado)", "Mai, basta un clic (consigliato)",
        "Nunca, um clique basta (recomendado)", "Nooit, één klik is genoeg (aanbevolen)", "Nigdy, wystarczy jedno kliknięcie (zalecane)", "Никогда, хватит одного щелчка (рекомендуется)",
        "Ніколи, досить одного клацання (рекомендовано)", "Asla, tek tık yeter (önerilen)", "確認しない、1クリックで実行（推奨）", "从不，点一下即可（推荐）", "從不，按一下即可（建議）", "묻지 않음, 한 번 클릭으로 충분(권장)",
        "أبدًا، نقرة واحدة تكفي (موصى به)", "कभी नहीं, एक क्लिक काफ़ी है (अनुशंसित)"),
    "stopall_when_running": (
        "Only while something is running", "Nur wenn gerade etwas läuft", "Seulement si quelque chose est en cours", "Solo si hay algo en marcha", "Solo se c'è qualcosa in corso",
        "Só quando algo está em execução", "Alleen als er iets actief is", "Tylko gdy coś działa", "Только если что-то работает", "Лише якщо щось працює", "Yalnızca bir şey çalışıyorsa",
        "何か実行中のときだけ", "仅在有任务运行时", "僅在有工作執行時", "무언가 실행 중일 때만", "فقط عند وجود شيء قيد التشغيل", "केवल जब कुछ चल रहा हो"),
    "stopall_when_always": (
        "Always", "Immer", "Toujours", "Siempre", "Sempre", "Sempre", "Altijd", "Zawsze", "Всегда", "Завжди", "Her zaman", "常に", "始终", "一律", "항상", "دائمًا", "हमेशा"),
    "stopall_hold": (
        "Automatic starts afterwards", "Automatische Starts danach", "Démarrages automatiques ensuite", "Inicios automáticos después", "Avvii automatici dopo", "Inícios automáticos depois",
        "Automatische starts daarna", "Automatyczne starty potem", "Автозапуски после этого", "Автозапуски після цього", "Sonrasında otomatik başlatmalar", "その後の自動開始", "之后的自动启动",
        "之後的自動啟動", "이후 자동 시작", "البدء التلقائي بعد ذلك", "इसके बाद अपने आप शुरू होना"),
    "stopall_hold_manual": (
        "Rest until I start something (recommended)", "Ruhen, bis ich selbst etwas starte (empfohlen)", "Suspendus jusqu'à ce que je lance quelque chose (recommandé)", "Descansan hasta que inicie algo (recomendado)",
        "Fermi finché non avvio qualcosa (consigliato)", "Suspensos até eu iniciar algo (recomendado)", "Rusten tot ik zelf iets start (aanbevolen)", "Wstrzymane, aż coś uruchomię (zalecane)",
        "Ждут, пока я что-нибудь не запущу (рекомендуется)", "Чекають, доки я щось не запущу (рекомендовано)", "Ben bir şey başlatana kadar beklesin (önerilen)", "自分で開始するまで休止（推奨）",
        "暂停，直到我手动启动（推荐）", "暫停，直到我手動啟動（建議）", "내가 시작할 때까지 쉬기(권장)", "تتوقف حتى أبدأ شيئًا بنفسي (موصى به)", "मेरे कुछ शुरू करने तक रुके रहें (अनुशंसित)"),
    "stopall_hold_minutes": (
        "Rest for a set time", "Ruhen eine feste Zeit lang", "Suspendus pendant un temps fixe", "Descansan un tiempo fijo", "Fermi per un tempo fisso", "Suspensos por um tempo fixo",
        "Rusten een vaste tijd", "Wstrzymane na określony czas", "Ждут заданное время", "Чекають заданий час", "Belirli bir süre beklesin", "一定時間休止", "暂停固定时间", "暫停固定時間",
        "정해진 시간 동안 쉬기", "تتوقف لمدة محددة", "तय समय तक रुके रहें"),
    "stopall_hold_none": (
        "Allowed right away (a schedule may start again)", "Sofort wieder erlaubt (ein Zeitplan kann neu starten)", "Autorisés tout de suite (un planning peut relancer)", "Permitidos enseguida (un horario puede reiniciar)",
        "Subito permessi (una pianificazione può riavviare)", "Permitidos na hora (uma agenda pode reiniciar)", "Meteen weer toegestaan (een schema kan opnieuw starten)", "Od razu dozwolone (harmonogram może znów ruszyć)",
        "Разрешены сразу (расписание может запустить снова)", "Дозволені одразу (розклад може запустити знову)", "Hemen serbest (bir zamanlama yeniden başlatabilir)", "すぐに許可（スケジュールが再開することがあります）",
        "立即允许（计划可能再次启动）", "立即允許（排程可能再次啟動）", "바로 허용(일정이 다시 시작할 수 있음)", "مسموحة فورًا (قد يعيد الجدول التشغيل)", "तुरंत अनुमति (शेड्यूल फिर शुरू कर सकता है)"),
    "stopall_hold_time": (
        "Minutes of rest", "Minuten Ruhe", "Minutes de pause", "Minutos de descanso", "Minuti di pausa", "Minutos de pausa", "Minuten rust", "Minuty przerwy", "Минут ожидания", "Хвилин очікування",
        "Bekleme dakikası", "休止する分数", "暂停分钟数", "暫停分鐘數", "쉬는 시간(분)", "دقائق التوقف", "रुकने के मिनट"),
    "stopall_parts": (
        "What \"Stop everything\" stops", "Was „Alles stoppen“ anhält", "Ce que « Tout arrêter » arrête", "Qué detiene «Detener todo»", "Cosa ferma «Ferma tutto»", "O que \"Parar tudo\" para",
        "Wat \"Alles stoppen\" stopt", "Co zatrzymuje „Zatrzymaj wszystko”", "Что останавливает «Остановить всё»", "Що зупиняє «Зупинити все»", "\"Her şeyi durdur\" neyi durdurur",
        "「すべて停止」の対象", "“全部停止”会停止哪些内容", "「全部停止」會停止哪些內容", "\"모두 중지\"가 멈추는 것", "ما الذي يوقفه «إيقاف كل شيء»", "\"सब कुछ रोकें\" क्या-क्या रोकता है"),
    "stopall_part_playtime": (
        "Playtime", "Spielzeit", "Temps de jeu", "Tiempo de juego", "Tempo di gioco", "Tempo de jogo", "Speeltijd", "Czas gry", "Время игры", "Час гри", "Oyun süresi", "プレイ時間", "游戏时间", "遊戲時間",
        "플레이 시간", "وقت اللعب", "खेल का समय"),
    "stopall_part_achievements": (
        "Achievements", "Achievements", "Succès", "Logros", "Achievement", "Conquistas", "Achievements", "Osiągnięcia", "Достижения", "Досягнення", "Başarımlar", "実績", "成就", "成就", "도전 과제",
        "الإنجازات", "उपलब्धियाँ"),
    "stopall_part_free": (
        "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages",
        "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages", "Free Packages"),
    "stopall_part_cards": (
        "Trading cards", "Sammelkarten", "Cartes à échanger", "Cromos", "Carte collezionabili", "Cartas colecionáveis", "Ruilkaarten", "Karty kolekcjonerskie", "Карточки", "Картки", "Takas kartları",
        "トレーディングカード", "集换式卡牌", "集換式卡牌", "트레이딩 카드", "بطاقات التبادل", "ट्रेडिंग कार्ड"),
    "stopall_part_tools": (
        "Market, keys and licence clean-up", "Markt, Keys und Lizenz-Aufräumen", "Marché, clés et nettoyage des licences", "Mercado, claves y limpieza de licencias", "Mercato, codici e pulizia licenze",
        "Mercado, chaves e limpeza de licenças", "Markt, codes en licenties opruimen", "Rynek, klucze i porządkowanie licencji", "Торговая площадка, ключи и очистка лицензий", "Ринок, ключі та очищення ліцензій",
        "Pazar, anahtarlar ve lisans temizliği", "マーケット、キー、ライセンス整理", "市场、密钥和许可证清理", "市集、金鑰與授權清理", "장터, 키, 라이선스 정리", "السوق والمفاتيح وتنظيف التراخيص", "मार्केट, कुंजियाँ और लाइसेंस सफ़ाई"),
    "stopall_part_events": (
        "Event helper", "Event-Helfer", "Assistant d'événements", "Asistente de eventos", "Assistente eventi", "Assistente de eventos", "Evenementenhulp", "Pomocnik wydarzeń", "Помощник событий", "Помічник подій",
        "Etkinlik yardımcısı", "イベントヘルパー", "活动助手", "活動助手", "이벤트 도우미", "مساعد الفعاليات", "इवेंट सहायक"),
    "stopall_part_pictures": (
        "Loading store pictures", "Laden der Store-Bilder", "Chargement des images du magasin", "Carga de imágenes de la tienda", "Caricamento immagini del negozio", "Carregamento de imagens da loja",
        "Winkelafbeeldingen laden", "Wczytywanie obrazów sklepu", "Загрузка картинок магазина", "Завантаження зображень крамниці", "Mağaza resimlerinin yüklenmesi", "ストア画像の読み込み", "加载商店图片", "載入商店圖片",
        "상점 이미지 불러오기", "تحميل صور المتجر", "स्टोर की तस्वीरें लोड करना"),
    "stopall_part_scans": (
        "Searches (catalog, free list, prices, wishlist)", "Suchläufe (Katalog, Gratis-Liste, Preise, Wunschliste)", "Recherches (catalogue, liste gratuite, prix, liste de souhaits)",
        "Búsquedas (catálogo, lista gratis, precios, deseados)", "Ricerche (catalogo, lista gratis, prezzi, desideri)", "Buscas (catálogo, lista grátis, preços, desejos)",
        "Zoekacties (catalogus, gratis lijst, prijzen, verlanglijst)", "Wyszukiwania (katalog, lista darmowych, ceny, lista życzeń)", "Поиски (каталог, бесплатное, цены, желаемое)",
        "Пошуки (каталог, безкоштовне, ціни, бажане)", "Aramalar (katalog, ücretsiz liste, fiyatlar, istek listesi)", "検索（カタログ、無料リスト、価格、ウィッシュリスト）", "搜索（目录、免费列表、价格、愿望单）",
        "搜尋（目錄、免費清單、價格、願望清單）", "검색(카탈로그, 무료 목록, 가격, 찜 목록)", "عمليات البحث (الكتالوج، القائمة المجانية، الأسعار، الأمنيات)", "खोजें (कैटलॉग, मुफ़्त सूची, कीमतें, इच्छा-सूची)"),
    "stopall_wait": (
        "Seconds games get to end cleanly when quitting", "Sekunden zum sauberen Beenden der Spiele", "Secondes laissées aux jeux pour se fermer proprement", "Segundos para que los juegos se cierren bien",
        "Secondi concessi ai giochi per chiudersi bene", "Segundos para os jogos encerrarem corretamente", "Seconden om spellen netjes af te sluiten", "Sekundy na poprawne zamknięcie gier",
        "Секунд на корректное завершение игр", "Секунд на коректне завершення ігор", "Oyunların düzgün kapanması için saniye", "ゲームを正しく終了するための秒数", "留给游戏正常结束的秒数", "留給遊戲正常結束的秒數",
        "게임이 정상 종료될 때까지 기다리는 초", "الثواني المتاحة لإنهاء الألعاب بشكل سليم", "गेम ठीक से बंद होने के लिए सेकंड"),
    "stopall_quit_resume": (
        "The next automatic start continues what was running", "Der nächste Autostart macht mit dem weiter, was lief", "Le prochain démarrage automatique reprend ce qui tournait", "El próximo inicio automático continúa lo que estaba en marcha",
        "Il prossimo avvio automatico riprende ciò che era in corso", "O próximo início automático continua o que estava em execução", "De volgende automatische start gaat verder met wat actief was", "Następny autostart wznowi to, co działało",
        "Следующий автозапуск продолжит то, что работало", "Наступний автозапуск продовжить те, що працювало", "Sonraki otomatik başlatma çalışanlara devam eder", "次回の自動起動時に実行中だったものを続ける",
        "下次自动启动时继续之前运行的内容", "下次自動啟動時繼續之前執行的內容", "다음 자동 시작 때 실행 중이던 것을 이어서 하기", "يتابع البدء التلقائي التالي ما كان يعمل", "अगला ऑटोस्टार्ट वही जारी रखता है जो चल रहा था"),
    "stopall_quit_server": (
        "Also end a server mode running in the background", "Auch einen Server-Modus im Hintergrund beenden", "Arrêter aussi un mode serveur en arrière-plan", "Cerrar también un modo servidor en segundo plano",
        "Chiudi anche una modalità server in background", "Encerrar também um modo servidor em segundo plano", "Ook een servermodus op de achtergrond afsluiten", "Zakończ też tryb serwera w tle",
        "Завершать и режим сервера в фоне", "Завершувати також режим сервера у фоні", "Arka plandaki sunucu modunu da kapat", "バックグラウンドのサーバーモードも終了する", "同时结束后台的服务器模式",
        "同時結束背景的伺服器模式", "백그라운드 서버 모드도 종료", "إنهاء وضع الخادم في الخلفية أيضًا", "पृष्ठभूमि में चल रहा सर्वर मोड भी बंद करें"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
