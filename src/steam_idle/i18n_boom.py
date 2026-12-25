"""Texts of the self-destruct mode (v5.0.4) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The phone apps get the rows in ``PHONE`` from here
(``packaging/boom_l10n.py``), so the warning reads the same everywhere.
"""
from __future__ import annotations

import re

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "boom_name": (
        "Self-destruct mode", "Selbstzerstörungsmodus", "Mode autodestruction", "Modo autodestrucción", "Modalità autodistruzione",
        "Modo autodestruição", "Zelfvernietigingsmodus", "Tryb samozniszczenia", "Режим самоуничтожения", "Режим самознищення",
        "Kendini imha modu", "自爆モード", "自毁模式", "自毀模式", "자폭 모드", "وضع التدمير الذاتي", "सेल्फ़-डिस्ट्रक्ट मोड"),
    "boom_warning": (
        "WARNING! This mode starts your ENTIRE LIBRARY AT ONCE!! (For you: {count} apps)",
        "ACHTUNG! Dieser Modus startet deine GESAMTE BIBLIOTHEK GLEICHZEITIG!! (Bei dir: {count} Apps)",
        "ATTENTION ! Ce mode lance TOUTE VOTRE BIBLIOTHÈQUE EN MÊME TEMPS !! (Chez vous : {count} applications)",
        "¡ATENCIÓN! ¡¡Este modo inicia TODA TU BIBLIOTECA A LA VEZ!! (En tu caso: {count} aplicaciones)",
        "ATTENZIONE! Questa modalità avvia TUTTA LA TUA LIBRERIA CONTEMPORANEAMENTE!! (Per te: {count} app)",
        "ATENÇÃO! Este modo inicia TODA A SUA BIBLIOTECA AO MESMO TEMPO!! (No seu caso: {count} apps)",
        "LET OP! Deze modus start je HELE BIBLIOTHEEK TEGELIJK!! (Bij jou: {count} apps)",
        "UWAGA! Ten tryb uruchamia CAŁĄ TWOJĄ BIBLIOTEKĘ JEDNOCZEŚNIE!! (U ciebie: {count} aplikacji)",
        "ВНИМАНИЕ! Этот режим запускает ВСЮ ВАШУ БИБЛИОТЕКУ ОДНОВРЕМЕННО!! (У вас приложений: {count})",
        "УВАГА! Цей режим запускає ВСЮ ВАШУ БІБЛІОТЕКУ ОДНОЧАСНО!! (У вас застосунків: {count})",
        "DİKKAT! Bu mod TÜM KÜTÜPHANENİZİ AYNI ANDA başlatır!! (Sizde: {count} uygulama)",
        "警告！このモードはライブラリ全体を同時に起動します！！（あなたの場合：{count}本）",
        "警告！此模式会同时启动您的整个库！！（您共有 {count} 个应用）",
        "警告！此模式會同時啟動您的整個收藏庫！！（您共有 {count} 個應用程式）",
        "경고! 이 모드는 라이브러리 전체를 한꺼번에 시작합니다!! (현재 앱 {count}개)",
        "تحذير! هذا الوضع يشغّل مكتبتك بالكامل دفعة واحدة!! (لديك: {count} تطبيقًا)",
        "चेतावनी! यह मोड आपकी पूरी लाइब्रेरी एक साथ शुरू करता है!! (आपके यहाँ: {count} ऐप)"),
    "boom_text": (
        "This is not a simulation. Your playtime may be saved, but the PC can freeze or crash with a blue screen. Save everything and close all other programs BEFORE you start.",
        "Das ist kein Simulator. Deine Spielzeit wird womöglich gespeichert, aber der PC kann einfrieren oder mit einem Bluescreen abstürzen. Speichere alles und schließe alle anderen Programme, BEVOR du startest.",
        "Ceci n'est pas une simulation. Votre temps de jeu sera peut-être enregistré, mais le PC peut se figer ou planter avec un écran bleu. Enregistrez tout et fermez tous les autres programmes AVANT de démarrer.",
        "Esto no es una simulación. Puede que se guarde tu tiempo de juego, pero el PC puede congelarse o caer con una pantalla azul. Guarda todo y cierra los demás programas ANTES de empezar.",
        "Questa non è una simulazione. Forse il tempo di gioco verrà salvato, ma il PC può bloccarsi o andare in schermata blu. Salva tutto e chiudi gli altri programmi PRIMA di avviare.",
        "Isto não é uma simulação. Seu tempo de jogo talvez seja salvo, mas o PC pode travar ou cair com uma tela azul. Salve tudo e feche os outros programas ANTES de iniciar.",
        "Dit is geen simulatie. Je speeltijd wordt misschien opgeslagen, maar de pc kan vastlopen of crashen met een blauw scherm. Sla alles op en sluit alle andere programma's VOORDAT je start.",
        "To nie jest symulacja. Czas gry być może zostanie zapisany, ale komputer może się zawiesić lub paść z niebieskim ekranem. Zapisz wszystko i zamknij inne programy, ZANIM zaczniesz.",
        "Это не симуляция. Игровое время, возможно, сохранится, но ПК может зависнуть или упасть с синим экраном. Сохраните всё и закройте остальные программы ДО запуска.",
        "Це не симуляція. Ігровий час, можливо, збережеться, але ПК може зависнути або впасти із синім екраном. Збережіть усе й закрийте решту програм ПЕРЕД запуском.",
        "Bu bir simülasyon değil. Oyun süreniz belki kaydedilir, ama bilgisayar donabilir veya mavi ekranla çökebilir. Başlamadan ÖNCE her şeyi kaydedin ve diğer programları kapatın.",
        "これはシミュレーションではありません。プレイ時間は記録されるかもしれませんが、PCがフリーズしたりブルースクリーンで落ちたりする可能性があります。開始する前にすべて保存し、他のプログラムを閉じてください。",
        "这不是模拟。游戏时间也许会被记录，但电脑可能卡死或蓝屏崩溃。开始之前请保存所有内容并关闭其他程序。",
        "這不是模擬。遊戲時間也許會被記錄，但電腦可能當機或出現藍色畫面。開始之前請儲存所有內容並關閉其他程式。",
        "이것은 시뮬레이션이 아닙니다. 플레이 시간이 저장될 수도 있지만 PC가 멈추거나 블루스크린으로 다운될 수 있습니다. 시작하기 전에 모든 것을 저장하고 다른 프로그램을 닫으세요.",
        "هذه ليست محاكاة. قد يُحفظ وقت لعبك، لكن الحاسوب قد يتجمد أو ينهار بشاشة زرقاء. احفظ كل شيء وأغلق جميع البرامج الأخرى قبل البدء.",
        "यह सिमुलेशन नहीं है। आपका प्लेटाइम शायद सेव हो जाए, पर PC फ़्रीज़ हो सकता है या ब्लू स्क्रीन के साथ क्रैश हो सकता है। शुरू करने से पहले सब कुछ सेव करें और बाकी प्रोग्राम बंद करें।"),
    "boom_unproven": (
        "Steam is known to count 32 games at once. Whether it counts more is unproven. Games you excluded, borrowed or could still refund stay out.",
        "Bekannt ist, dass Steam 32 Spiele gleichzeitig zählt. Ob es mehr zählt, ist nicht bewiesen. Ausgeschlossene, geliehene und noch erstattbare Spiele bleiben draußen.",
        "On sait que Steam compte 32 jeux à la fois. Rien ne prouve qu'il en compte plus. Les jeux exclus, empruntés ou encore remboursables restent à l'écart.",
        "Se sabe que Steam cuenta 32 juegos a la vez. No está demostrado que cuente más. Los juegos excluidos, prestados o aún reembolsables quedan fuera.",
        "È noto che Steam conta 32 giochi insieme. Che ne conti di più non è dimostrato. I giochi esclusi, in prestito o ancora rimborsabili restano fuori.",
        "Sabe-se que a Steam conta 32 jogos ao mesmo tempo. Não há prova de que conte mais. Jogos excluídos, emprestados ou ainda reembolsáveis ficam de fora.",
        "Bekend is dat Steam 32 games tegelijk telt. Of het er meer telt, is niet bewezen. Uitgesloten, geleende en nog terug te betalen games doen niet mee.",
        "Wiadomo, że Steam liczy 32 gry naraz. Czy liczy więcej, nie jest dowiedzione. Gry wykluczone, pożyczone i takie, które można jeszcze zwrócić, nie biorą udziału.",
        "Известно, что Steam считает 32 игры одновременно. Считает ли он больше, не доказано. Исключённые, одолженные и ещё подлежащие возврату игры не участвуют.",
        "Відомо, що Steam рахує 32 гри одночасно. Чи рахує більше, не доведено. Виключені, позичені та ігри, які ще можна повернути, не беруть участі.",
        "Steam'in aynı anda 32 oyun saydığı biliniyor. Daha fazlasını saydığı kanıtlanmadı. Hariç tutulan, ödünç alınan ve hâlâ iade edilebilen oyunlar dışarıda kalır.",
        "Steamが同時に数えるのは32本までと知られています。それ以上数えるかは未確認です。除外したゲーム、借りたゲーム、まだ返金できるゲームは対象外です。",
        "已知 Steam 可同时计算 32 款游戏，能否计算更多尚无证据。已排除、借来的以及仍可退款的游戏不会启动。",
        "已知 Steam 可同時計算 32 款遊戲，能否計算更多尚無證據。已排除、借來的以及仍可退款的遊戲不會啟動。",
        "Steam이 동시에 32개까지 계산한다는 것은 알려져 있습니다. 그 이상은 입증되지 않았습니다. 제외한 게임, 빌린 게임, 아직 환불 가능한 게임은 빠집니다.",
        "المعروف أن Steam يحتسب 32 لعبة في آن واحد، ولا دليل على أنه يحتسب أكثر. الألعاب المستبعدة والمستعارة والقابلة للاسترداد تبقى خارجًا.",
        "ज्ञात है कि Steam एक साथ 32 गेम गिनता है। इससे ज़्यादा गिनने का कोई प्रमाण नहीं है। बाहर रखे गए, उधार लिए और अब भी रिफ़ंड हो सकने वाले गेम शामिल नहीं होते।"),
    "boom_ram": (
        "Memory needed: about {need} GB. Free right now: {free} of {total} GB.",
        "Benötigter Arbeitsspeicher: ungefähr {need} GB. Gerade frei: {free} von {total} GB.",
        "Mémoire nécessaire : environ {need} Go. Libre en ce moment : {free} sur {total} Go.",
        "Memoria necesaria: unos {need} GB. Libre ahora: {free} de {total} GB.",
        "Memoria necessaria: circa {need} GB. Libera adesso: {free} di {total} GB.",
        "Memória necessária: cerca de {need} GB. Livre agora: {free} de {total} GB.",
        "Benodigd geheugen: ongeveer {need} GB. Nu vrij: {free} van {total} GB.",
        "Potrzebna pamięć: około {need} GB. Teraz wolne: {free} z {total} GB.",
        "Нужно памяти: около {need} ГБ. Сейчас свободно: {free} из {total} ГБ.",
        "Потрібно пам'яті: близько {need} ГБ. Зараз вільно: {free} з {total} ГБ.",
        "Gereken bellek: yaklaşık {need} GB. Şu an boş: {free} / {total} GB.",
        "必要なメモリ：約{need} GB。現在の空き：{free} / {total} GB。",
        "所需内存：约 {need} GB。当前可用：{free} / {total} GB。",
        "所需記憶體：約 {need} GB。目前可用：{free} / {total} GB。",
        "필요한 메모리: 약 {need} GB. 현재 여유: {free} / {total} GB.",
        "الذاكرة المطلوبة: نحو {need} غيغابايت. المتاح الآن: {free} من {total} غيغابايت.",
        "ज़रूरी मेमोरी: लगभग {need} GB। अभी खाली: {total} GB में से {free} GB।"),
    "boom_wait": (
        "“Start” unlocks in {time}. Use the time to save everything.", "„Starten“ wird in {time} freigegeben. Nutze die Zeit und speichere alles.",
        "« Démarrer » se débloque dans {time}. Profitez-en pour tout enregistrer.", "«Iniciar» se desbloquea en {time}. Aprovecha para guardar todo.",
        "«Avvia» si sblocca tra {time}. Usa questo tempo per salvare tutto.", "“Iniciar” será liberado em {time}. Aproveite para salvar tudo.",
        "‘Starten’ komt vrij over {time}. Gebruik de tijd om alles op te slaan.", "„Start” odblokuje się za {time}. Wykorzystaj ten czas i zapisz wszystko.",
        "Кнопка «Старт» откроется через {time}. Сохраните пока всё.", "Кнопка «Старт» відкриється через {time}. Збережіть поки все.",
        "“Başlat” {time} sonra açılır. Bu sürede her şeyi kaydedin.", "あと{time}で「開始」が押せます。その間にすべて保存してください。",
        "“开始”将在 {time} 后解锁。请趁此时间保存所有内容。", "「開始」將在 {time} 後解鎖。請趁此時間儲存所有內容。",
        "{time} 후에 “시작”이 열립니다. 그동안 모든 것을 저장하세요.", "يُفتح زر «ابدأ» بعد {time}. استغل الوقت لحفظ كل شيء.",
        "“शुरू करें” {time} में खुलेगा। तब तक सब कुछ सेव कर लें।"),
    "boom_open": (
        "“Start” is unlocked. Is everything saved?", "„Starten“ ist freigegeben. Ist wirklich alles gespeichert?", "« Démarrer » est débloqué. Tout est enregistré ?",
        "«Iniciar» está desbloqueado. ¿Está todo guardado?", "«Avvia» è sbloccato. Hai salvato tutto?", "“Iniciar” está liberado. Tudo salvo?",
        "‘Starten’ is vrijgegeven. Is alles opgeslagen?", "„Start” jest odblokowany. Wszystko zapisane?", "Кнопка «Старт» открыта. Всё сохранено?",
        "Кнопка «Старт» відкрита. Усе збережено?", "“Başlat” açıldı. Her şey kaydedildi mi?", "「開始」が押せます。すべて保存しましたか？", "“开始”已解锁。一切都保存了吗？",
        "「開始」已解鎖。一切都儲存了嗎？", "“시작”이 열렸습니다. 모두 저장했나요?", "زر «ابدأ» مفتوح. هل حُفظ كل شيء؟", "“शुरू करें” खुल गया है। क्या सब कुछ सेव है?"),
    "boom_go": (
        "Start everything", "Alles starten", "Tout démarrer", "Iniciar todo", "Avvia tutto", "Iniciar tudo", "Alles starten", "Uruchom wszystko",
        "Запустить всё", "Запустити все", "Hepsini başlat", "すべて開始", "全部启动", "全部啟動", "모두 시작", "شغّل الكل", "सब शुरू करें"),
    "boom_stop": (
        "End self-destruct", "Selbstzerstörung beenden", "Arrêter l'autodestruction", "Detener la autodestrucción", "Ferma l'autodistruzione",
        "Encerrar autodestruição", "Zelfvernietiging stoppen", "Zakończ samozniszczenie", "Остановить самоуничтожение", "Зупинити самознищення",
        "İmhayı durdur", "自爆を停止", "停止自毁", "停止自毀", "자폭 중지", "أوقف التدمير الذاتي", "सेल्फ़-डिस्ट्रक्ट रोकें"),
    "boom_live": (
        "{running} of {total} running, {failed} failed, {ram} GB of memory free", "{running} von {total} laufen, {failed} gescheitert, {ram} GB Arbeitsspeicher frei",
        "{running} sur {total} en cours, {failed} en échec, {ram} Go de mémoire libre", "{running} de {total} en marcha, {failed} con error, {ram} GB de memoria libre",
        "{running} di {total} attivi, {failed} falliti, {ram} GB di memoria liberi", "{running} de {total} rodando, {failed} com falha, {ram} GB de memória livre",
        "{running} van {total} draaien, {failed} mislukt, {ram} GB geheugen vrij", "Działa {running} z {total}, błędy: {failed}, wolna pamięć: {ram} GB",
        "Работает {running} из {total}, ошибок: {failed}, свободно памяти: {ram} ГБ", "Працює {running} з {total}, помилок: {failed}, вільно пам'яті: {ram} ГБ",
        "{running} / {total} çalışıyor, {failed} başarısız, {ram} GB bellek boş", "{total}本中{running}本が実行中、失敗{failed}本、空きメモリ{ram} GB",
        "运行中 {running} / {total}，失败 {failed}，可用内存 {ram} GB", "執行中 {running} / {total}，失敗 {failed}，可用記憶體 {ram} GB",
        "{total}개 중 {running}개 실행 중, 실패 {failed}개, 여유 메모리 {ram} GB", "يعمل {running} من {total}، فشل {failed}، الذاكرة المتاحة {ram} غيغابايت",
        "{total} में से {running} चल रहे हैं, {failed} विफल, {ram} GB मेमोरी खाली"),
    "boom_clearing": (
        "Getting ready: running games end, settings are backed up …", "Vorbereitung: Laufende Spiele enden, Einstellungen werden gesichert …",
        "Préparation : les jeux en cours s'arrêtent, les réglages sont sauvegardés …", "Preparando: los juegos en marcha terminan y se guardan los ajustes …",
        "Preparazione: i giochi in corso si chiudono, le impostazioni vengono salvate …", "Preparando: os jogos em execução encerram e as configurações são copiadas …",
        "Voorbereiden: lopende games stoppen, instellingen worden veiliggesteld …", "Przygotowanie: gry się zamykają, ustawienia są zabezpieczane …",
        "Подготовка: игры завершаются, настройки копируются …", "Підготовка: ігри завершуються, налаштування копіюються …",
        "Hazırlanıyor: çalışan oyunlar kapanıyor, ayarlar yedekleniyor …", "準備中：実行中のゲームを終了し、設定をバックアップしています…", "准备中：正在结束运行中的游戏并备份设置…",
        "準備中：正在結束執行中的遊戲並備份設定…", "준비 중: 실행 중인 게임을 끝내고 설정을 백업합니다…", "جارٍ التحضير: تُغلق الألعاب العاملة وتُنسخ الإعدادات احتياطيًا …",
        "तैयारी: चल रहे गेम बंद हो रहे हैं, सेटिंग का बैकअप बन रहा है …"),
    "boom_stopping": (
        "Self-destruct is ending. All games are closing …", "Die Selbstzerstörung endet. Alle Spiele schließen …", "L'autodestruction se termine. Tous les jeux se ferment …",
        "La autodestrucción termina. Todos los juegos se cierran …", "L'autodistruzione termina. Tutti i giochi si chiudono …", "A autodestruição está encerrando. Todos os jogos estão fechando …",
        "De zelfvernietiging stopt. Alle games sluiten …", "Samozniszczenie się kończy. Wszystkie gry się zamykają …", "Самоуничтожение завершается. Все игры закрываются …",
        "Самознищення завершується. Усі ігри закриваються …", "İmha sona eriyor. Tüm oyunlar kapanıyor …", "自爆を終了しています。すべてのゲームを閉じています…", "自毁正在结束，所有游戏正在关闭…",
        "自毀正在結束，所有遊戲正在關閉…", "자폭을 끝내는 중입니다. 모든 게임이 닫힙니다…", "ينتهي التدمير الذاتي. تُغلق كل الألعاب …", "सेल्फ़-डिस्ट्रक्ट खत्म हो रहा है। सारे गेम बंद हो रहे हैं …"),
    "boom_crash_pc": (
        "Last time the PC did not survive.", "Beim letzten Mal hat der PC nicht überlebt.", "La dernière fois, le PC n'a pas survécu.", "La última vez el PC no sobrevivió.",
        "L'ultima volta il PC non è sopravvissuto.", "Da última vez o PC não sobreviveu.", "De vorige keer overleefde de pc het niet.", "Ostatnim razem komputer nie przeżył.",
        "В прошлый раз ПК не выжил.", "Минулого разу ПК не вижив.", "Geçen sefer bilgisayar hayatta kalamadı.", "前回、PCは生き残れませんでした。", "上次电脑没能撑住。", "上次電腦沒能撐住。",
        "지난번에는 PC가 살아남지 못했습니다.", "في المرة الماضية لم ينجُ الحاسوب.", "पिछली बार PC नहीं बच पाया।"),
    "boom_crash_app": (
        "Last time the program did not survive.", "Beim letzten Mal hat das Programm nicht überlebt.", "La dernière fois, le programme n'a pas survécu.",
        "La última vez el programa no sobrevivió.", "L'ultima volta il programma non è sopravvissuto.", "Da última vez o programa não sobreviveu.",
        "De vorige keer overleefde het programma het niet.", "Ostatnim razem program nie przeżył.", "В прошлый раз программа не выжила.", "Минулого разу програма не вижила.",
        "Geçen sefer program hayatta kalamadı.", "前回、プログラムは生き残れませんでした。", "上次程序没能撑住。", "上次程式沒能撐住。", "지난번에는 프로그램이 살아남지 못했습니다.",
        "في المرة الماضية لم ينجُ البرنامج.", "पिछली बार प्रोग्राम नहीं बच पाया।"),
    "boom_last_ok": (
        "The last run ended normally.", "Der letzte Lauf endete ganz normal.", "La dernière session s'est terminée normalement.", "La última sesión terminó con normalidad.",
        "L'ultima sessione è finita normalmente.", "A última sessão terminou normalmente.", "De vorige keer eindigde het normaal.", "Ostatni raz zakończył się normalnie.",
        "Прошлый запуск завершился нормально.", "Минулий запуск завершився нормально.", "Son çalıştırma normal bitti.", "前回は正常に終了しました。", "上次运行正常结束。", "上次執行正常結束。",
        "지난 실행은 정상적으로 끝났습니다.", "انتهى التشغيل الأخير بشكل طبيعي.", "पिछला रन सामान्य रूप से खत्म हुआ।"),
    "boom_crash_facts": (
        "Start {began}, survived {time}, up to {peak} of {total} games running, memory free at the end: {ram}, last game started: {last}.",
        "Start {began}, durchgehalten {time}, bis zu {peak} von {total} Spielen liefen, zuletzt freier Arbeitsspeicher: {ram}, zuletzt gestartet: {last}.",
        "Début {began}, durée {time}, jusqu'à {peak} jeux sur {total}, mémoire libre à la fin : {ram}, dernier jeu lancé : {last}.",
        "Inicio {began}, aguantó {time}, hasta {peak} de {total} juegos, memoria libre al final: {ram}, último juego iniciado: {last}.",
        "Inizio {began}, durata {time}, fino a {peak} giochi su {total}, memoria libera alla fine: {ram}, ultimo gioco avviato: {last}.",
        "Início {began}, durou {time}, até {peak} de {total} jogos, memória livre no fim: {ram}, último jogo iniciado: {last}.",
        "Start {began}, volgehouden {time}, tot {peak} van {total} games, vrij geheugen aan het eind: {ram}, laatst gestarte game: {last}.",
        "Start {began}, wytrzymał {time}, do {peak} z {total} gier, wolna pamięć na końcu: {ram}, ostatnia uruchomiona gra: {last}.",
        "Начало {began}, продержался {time}, до {peak} из {total} игр, свободно памяти в конце: {ram}, последняя запущенная игра: {last}.",
        "Початок {began}, протримався {time}, до {peak} з {total} ігор, вільно пам'яті наприкінці: {ram}, остання запущена гра: {last}.",
        "Başlangıç {began}, dayanma süresi {time}, en fazla {peak} / {total} oyun, sondaki boş bellek: {ram}, son başlatılan oyun: {last}.",
        "開始 {began}、持ちこたえた時間 {time}、最大 {peak} / {total} 本、最後の空きメモリ：{ram}、最後に開始したゲーム：{last}。",
        "开始 {began}，坚持 {time}，最多运行 {peak} / {total} 款，最后可用内存：{ram}，最后启动的游戏：{last}。",
        "開始 {began}，撐了 {time}，最多執行 {peak} / {total} 款，最後可用記憶體：{ram}，最後啟動的遊戲：{last}。",
        "시작 {began}, 버틴 시간 {time}, 최대 {peak} / {total}개 실행, 마지막 여유 메모리: {ram}, 마지막으로 시작한 게임: {last}.",
        "البداية {began}، صمد {time}، حتى {peak} من {total} لعبة، الذاكرة المتاحة في النهاية: {ram}، آخر لعبة شُغّلت: {last}.",
        "शुरुआत {began}, टिका {time}, {total} में से {peak} तक गेम चले, अंत में खाली मेमोरी: {ram}, आखिरी शुरू हुआ गेम: {last}।"),
    "boom_seen": (
        "Got it", "Verstanden", "Compris", "Entendido", "Capito", "Entendi", "Begrepen", "Rozumiem", "Понятно", "Зрозуміло", "Anladım", "了解", "知道了", "知道了",
        "알겠습니다", "فهمت", "समझ गया"),
    "boom_log_btn": (
        "Show crash log", "Crash-Protokoll zeigen", "Afficher le journal", "Mostrar registro", "Mostra registro", "Mostrar registro", "Crashlog tonen", "Pokaż dziennik",
        "Показать журнал", "Показати журнал", "Kaydı göster", "ログを表示", "显示日志", "顯示記錄", "로그 보기", "عرض السجل", "लॉग दिखाएँ"),
    # -- answers and log lines
    "boom_busy": (
        "The self-destruct mode is on. End it first.", "Der Selbstzerstörungsmodus läuft. Beende ihn zuerst.", "Le mode autodestruction est actif. Arrêtez-le d'abord.",
        "El modo autodestrucción está activo. Detenlo primero.", "La modalità autodistruzione è attiva. Fermala prima.", "O modo autodestruição está ativo. Encerre-o primeiro.",
        "De zelfvernietigingsmodus is actief. Stop die eerst.", "Tryb samozniszczenia jest włączony. Najpierw go zakończ.", "Режим самоуничтожения включён. Сначала остановите его.",
        "Режим самознищення увімкнено. Спершу зупиніть його.", "Kendini imha modu açık. Önce onu durdurun.", "自爆モードが実行中です。先に停止してください。", "自毁模式正在运行，请先停止。",
        "自毀模式正在執行，請先停止。", "자폭 모드가 켜져 있습니다. 먼저 중지하세요.", "وضع التدمير الذاتي يعمل. أوقفه أولًا.", "सेल्फ़-डिस्ट्रक्ट मोड चालू है। पहले उसे रोकें।"),
    "boom_err_none": (
        "There is no game to start.", "Es gibt kein Spiel, das starten könnte.", "Il n'y a aucun jeu à lancer.", "No hay ningún juego que iniciar.", "Non c'è nessun gioco da avviare.",
        "Não há nenhum jogo para iniciar.", "Er is geen game om te starten.", "Nie ma gry do uruchomienia.", "Нет игр для запуска.", "Немає ігор для запуску.",
        "Başlatılacak oyun yok.", "開始できるゲームがありません。", "没有可启动的游戏。", "沒有可啟動的遊戲。", "시작할 게임이 없습니다.", "لا توجد لعبة لتشغيلها.", "शुरू करने के लिए कोई गेम नहीं है।"),
    "boom_err_wait": (
        "Not yet: the safety timer runs for another {n} seconds.", "Noch nicht: Der Sicherheits-Timer läuft noch {n} Sekunden.", "Pas encore : le minuteur de sécurité tourne encore {n} secondes.",
        "Aún no: el temporizador de seguridad sigue {n} segundos más.", "Non ancora: il timer di sicurezza dura altri {n} secondi.", "Ainda não: o timer de segurança corre por mais {n} segundos.",
        "Nog niet: de veiligheidstimer loopt nog {n} seconden.", "Jeszcze nie: licznik bezpieczeństwa działa jeszcze {n} s.", "Ещё рано: таймер безопасности идёт ещё {n} с.",
        "Ще зарано: таймер безпеки йде ще {n} с.", "Henüz değil: güvenlik sayacı {n} saniye daha çalışıyor.", "まだです：安全タイマーの残りは{n}秒です。", "还不行：安全倒计时还剩 {n} 秒。",
        "還不行：安全倒數還剩 {n} 秒。", "아직 안 됩니다. 안전 타이머가 {n}초 남았습니다.", "ليس بعد: يتبقى {n} ثانية في مؤقت الأمان.", "अभी नहीं: सुरक्षा टाइमर में {n} सेकंड बाकी हैं।"),
    "boom_err_old": (
        "This approval has expired. The timer has to run again.", "Diese Freigabe ist abgelaufen. Der Timer muss noch einmal laufen.", "Cette autorisation a expiré. Le minuteur doit repartir.",
        "Esta autorización ha caducado. El temporizador debe correr de nuevo.", "Questa autorizzazione è scaduta. Il timer deve ripartire.", "Esta autorização expirou. O timer precisa correr de novo.",
        "Deze vrijgave is verlopen. De timer moet opnieuw lopen.", "Ta zgoda wygasła. Licznik musi ruszyć od nowa.", "Разрешение истекло. Таймер должен пройти заново.",
        "Дозвіл минув. Таймер має пройти знову.", "Bu onayın süresi doldu. Sayaç yeniden çalışmalı.", "この許可は期限切れです。タイマーをもう一度待つ必要があります。", "此授权已过期，需要重新倒计时。",
        "此授權已過期，需要重新倒數。", "이 승인은 만료되었습니다. 타이머를 다시 기다려야 합니다.", "انتهت صلاحية هذا الإذن. يجب أن يعمل المؤقت من جديد.", "यह अनुमति समाप्त हो गई। टाइमर फिर से चलना होगा।"),
    "boom_err_steam": (
        "Self-destruct called off: Steam did not answer or the running games did not close in time.", "Selbstzerstörung abgeblasen: Steam hat nicht geantwortet, oder die laufenden Spiele wurden nicht rechtzeitig beendet.",
        "Autodestruction annulée : Steam n'a pas répondu ou les jeux en cours ne se sont pas fermés à temps.", "Autodestrucción cancelada: Steam no respondió o los juegos no se cerraron a tiempo.",
        "Autodistruzione annullata: Steam non ha risposto o i giochi non si sono chiusi in tempo.", "Autodestruição cancelada: a Steam não respondeu ou os jogos não fecharam a tempo.",
        "Zelfvernietiging afgeblazen: Steam antwoordde niet of de games sloten niet op tijd.", "Samozniszczenie odwołane: Steam nie odpowiedział albo gry nie zamknęły się na czas.",
        "Самоуничтожение отменено: Steam не ответил или игры не закрылись вовремя.", "Самознищення скасовано: Steam не відповів або ігри не закрилися вчасно.",
        "İmha iptal edildi: Steam yanıt vermedi veya oyunlar zamanında kapanmadı.", "自爆を中止しました：Steamが応答しないか、ゲームが時間内に終了しませんでした。", "自毁已取消：Steam 没有响应，或运行中的游戏未及时关闭。",
        "自毀已取消：Steam 沒有回應，或執行中的遊戲未及時關閉。", "자폭 취소: Steam이 응답하지 않았거나 게임이 제때 닫히지 않았습니다.", "أُلغي التدمير الذاتي: لم يستجب Steam أو لم تُغلق الألعاب في الوقت المناسب.",
        "सेल्फ़-डिस्ट्रक्ट रद्द: Steam ने जवाब नहीं दिया या गेम समय पर बंद नहीं हुए।"),
    "boom_err_backup": (
        "Self-destruct called off: the backup failed ({error}).", "Selbstzerstörung abgeblasen: Die Sicherung ist gescheitert ({error}).", "Autodestruction annulée : la sauvegarde a échoué ({error}).",
        "Autodestrucción cancelada: falló la copia de seguridad ({error}).", "Autodistruzione annullata: backup non riuscito ({error}).", "Autodestruição cancelada: o backup falhou ({error}).",
        "Zelfvernietiging afgeblazen: de back-up is mislukt ({error}).", "Samozniszczenie odwołane: kopia zapasowa się nie powiodła ({error}).", "Самоуничтожение отменено: резервная копия не удалась ({error}).",
        "Самознищення скасовано: резервна копія не вдалася ({error}).", "İmha iptal edildi: yedekleme başarısız ({error}).", "自爆を中止しました：バックアップに失敗しました（{error}）。", "自毁已取消：备份失败（{error}）。",
        "自毀已取消：備份失敗（{error}）。", "자폭 취소: 백업에 실패했습니다({error}).", "أُلغي التدمير الذاتي: فشل النسخ الاحتياطي ({error}).", "सेल्फ़-डिस्ट्रक्ट रद्द: बैकअप विफल ({error})।"),
    "boom_err_log": (
        "Self-destruct called off: the crash log cannot be written ({error}).", "Selbstzerstörung abgeblasen: Das Crash-Protokoll lässt sich nicht schreiben ({error}).",
        "Autodestruction annulée : le journal ne peut pas être écrit ({error}).", "Autodestrucción cancelada: no se puede escribir el registro ({error}).", "Autodistruzione annullata: impossibile scrivere il registro ({error}).",
        "Autodestruição cancelada: não é possível gravar o registro ({error}).", "Zelfvernietiging afgeblazen: het crashlog kan niet worden geschreven ({error}).", "Samozniszczenie odwołane: nie można zapisać dziennika ({error}).",
        "Самоуничтожение отменено: журнал не записывается ({error}).", "Самознищення скасовано: журнал не записується ({error}).", "İmha iptal edildi: kayıt yazılamıyor ({error}).",
        "自爆を中止しました：ログを書き込めません（{error}）。", "自毁已取消：无法写入日志（{error}）。", "自毀已取消：無法寫入記錄（{error}）。", "자폭 취소: 로그를 쓸 수 없습니다({error}).", "أُلغي التدمير الذاتي: تعذرت كتابة السجل ({error}).",
        "सेल्फ़-डिस्ट्रक्ट रद्द: लॉग लिखा नहीं जा सकता ({error})।"),
    "boom_msg_started": (
        "Self-destruct sequence started.", "Selbstzerstörung eingeleitet.", "Séquence d'autodestruction lancée.", "Secuencia de autodestrucción iniciada.", "Sequenza di autodistruzione avviata.",
        "Sequência de autodestruição iniciada.", "Zelfvernietiging in gang gezet.", "Sekwencja samozniszczenia rozpoczęta.", "Самоуничтожение запущено.", "Самознищення запущено.",
        "Kendini imha dizisi başlatıldı.", "自爆シーケンスを開始しました。", "自毁程序已启动。", "自毀程序已啟動。", "자폭 절차가 시작되었습니다.", "بدأ تسلسل التدمير الذاتي.", "सेल्फ़-डिस्ट्रक्ट क्रम शुरू हुआ।"),
    "boom_msg_cancelled": (
        "Called off. Your PC says thank you.", "Abgeblasen. Dein PC sagt danke.", "Annulé. Votre PC vous remercie.", "Cancelado. Tu PC te da las gracias.", "Annullato. Il tuo PC ringrazia.",
        "Cancelado. Seu PC agradece.", "Afgeblazen. Je pc zegt dank je.", "Odwołane. Twój komputer dziękuje.", "Отменено. Ваш ПК говорит спасибо.", "Скасовано. Ваш ПК дякує.",
        "İptal edildi. Bilgisayarınız teşekkür ediyor.", "中止しました。PCが感謝しています。", "已取消。您的电脑表示感谢。", "已取消。您的電腦表示感謝。", "취소했습니다. PC가 고마워합니다.", "أُلغي. حاسوبك يشكرك.",
        "रद्द किया गया। आपका PC धन्यवाद कहता है।"),
    "boom_log_armed": (
        "Self-destruct mode: the safety timer runs ({seconds} seconds). Nothing starts yet.", "Selbstzerstörungsmodus: Der Sicherheits-Timer läuft ({seconds} Sekunden). Noch startet nichts.",
        "Mode autodestruction : le minuteur de sécurité tourne ({seconds} secondes). Rien ne démarre encore.", "Modo autodestrucción: corre el temporizador de seguridad ({seconds} segundos). Aún no se inicia nada.",
        "Modalità autodistruzione: il timer di sicurezza è attivo ({seconds} secondi). Ancora non parte nulla.", "Modo autodestruição: o timer de segurança está correndo ({seconds} segundos). Nada inicia ainda.",
        "Zelfvernietigingsmodus: de veiligheidstimer loopt ({seconds} seconden). Er start nog niets.", "Tryb samozniszczenia: działa licznik bezpieczeństwa ({seconds} s). Nic się jeszcze nie uruchamia.",
        "Режим самоуничтожения: идёт таймер безопасности ({seconds} с). Пока ничего не запускается.", "Режим самознищення: іде таймер безпеки ({seconds} с). Поки нічого не запускається.",
        "Kendini imha modu: güvenlik sayacı çalışıyor ({seconds} saniye). Henüz hiçbir şey başlamıyor.", "自爆モード：安全タイマー作動中（{seconds}秒）。まだ何も開始しません。", "自毁模式：安全倒计时进行中（{seconds} 秒），尚未启动任何内容。",
        "自毀模式：安全倒數進行中（{seconds} 秒），尚未啟動任何內容。", "자폭 모드: 안전 타이머 작동 중({seconds}초). 아직 아무것도 시작되지 않습니다.", "وضع التدمير الذاتي: مؤقت الأمان يعمل ({seconds} ثانية). لا شيء يبدأ بعد.",
        "सेल्फ़-डिस्ट्रक्ट मोड: सुरक्षा टाइमर चल रहा है ({seconds} सेकंड)। अभी कुछ शुरू नहीं होता।"),
    "boom_log_started": (
        "Self-destruct mode: {count} games are starting. Every step goes to {file}.", "Selbstzerstörungsmodus: {count} Spiele starten. Jeder Schritt steht in {file}.",
        "Mode autodestruction : {count} jeux démarrent. Chaque étape est notée dans {file}.", "Modo autodestrucción: se inician {count} juegos. Cada paso queda en {file}.",
        "Modalità autodistruzione: partono {count} giochi. Ogni passo finisce in {file}.", "Modo autodestruição: {count} jogos estão iniciando. Cada passo vai para {file}.",
        "Zelfvernietigingsmodus: {count} games starten. Elke stap staat in {file}.", "Tryb samozniszczenia: uruchamia się {count} gier. Każdy krok trafia do {file}.",
        "Режим самоуничтожения: запускаются игры ({count}). Каждый шаг пишется в {file}.", "Режим самознищення: запускаються ігри ({count}). Кожен крок пишеться у {file}.",
        "Kendini imha modu: {count} oyun başlıyor. Her adım {file} dosyasına yazılıyor.", "自爆モード：{count}本を開始します。すべての手順は{file}に記録されます。", "自毁模式：正在启动 {count} 款游戏，每一步都记录在 {file}。",
        "自毀模式：正在啟動 {count} 款遊戲，每一步都記錄在 {file}。", "자폭 모드: 게임 {count}개를 시작합니다. 모든 단계는 {file}에 기록됩니다.", "وضع التدمير الذاتي: يبدأ تشغيل {count} لعبة. تُسجَّل كل خطوة في {file}.",
        "सेल्फ़-डिस्ट्रक्ट मोड: {count} गेम शुरू हो रहे हैं। हर कदम {file} में लिखा जाता है।"),
    "boom_log_over": (
        "Self-destruct mode is over. At most {peak} of {total} games ran at once, {failed} failed. Log: {file}", "Selbstzerstörungsmodus beendet. Höchstens {peak} von {total} Spielen liefen gleichzeitig, {failed} sind gescheitert. Protokoll: {file}",
        "Mode autodestruction terminé. Au plus {peak} jeux sur {total} en même temps, {failed} en échec. Journal : {file}", "Modo autodestrucción terminado. Como máximo {peak} de {total} juegos a la vez, {failed} con error. Registro: {file}",
        "Modalità autodistruzione terminata. Al massimo {peak} giochi su {total} insieme, {failed} falliti. Registro: {file}", "Modo autodestruição encerrado. No máximo {peak} de {total} jogos ao mesmo tempo, {failed} falharam. Registro: {file}",
        "Zelfvernietigingsmodus voorbij. Hoogstens {peak} van {total} games tegelijk, {failed} mislukt. Log: {file}", "Koniec trybu samozniszczenia. Najwyżej {peak} z {total} gier naraz, błędy: {failed}. Dziennik: {file}",
        "Режим самоуничтожения завершён. Одновременно работало не больше {peak} из {total} игр, ошибок: {failed}. Журнал: {file}", "Режим самознищення завершено. Одночасно працювало щонайбільше {peak} з {total} ігор, помилок: {failed}. Журнал: {file}",
        "Kendini imha modu bitti. Aynı anda en fazla {peak} / {total} oyun çalıştı, {failed} başarısız. Kayıt: {file}", "自爆モード終了。同時実行は最大{peak} / {total}本、失敗{failed}本。ログ：{file}", "自毁模式已结束。同时最多运行 {peak} / {total} 款，失败 {failed}。日志：{file}",
        "自毀模式已結束。同時最多執行 {peak} / {total} 款，失敗 {failed}。記錄：{file}", "자폭 모드 종료. 동시에 최대 {peak} / {total}개 실행, 실패 {failed}개. 로그: {file}", "انتهى وضع التدمير الذاتي. عمل {peak} من {total} لعبة كحد أقصى معًا، وفشل {failed}. السجل: {file}",
        "सेल्फ़-डिस्ट्रक्ट मोड खत्म। एक साथ अधिकतम {total} में से {peak} गेम चले, {failed} विफल। लॉग: {file}"),
    "boom_log_memory": (
        "Emergency brake: too little free memory. Self-destruct ends.", "Notbremse: Zu wenig freier Arbeitsspeicher. Die Selbstzerstörung endet.", "Frein d'urgence : trop peu de mémoire libre. L'autodestruction s'arrête.",
        "Freno de emergencia: muy poca memoria libre. La autodestrucción termina.", "Freno d'emergenza: troppo poca memoria libera. L'autodistruzione termina.", "Freio de emergência: pouca memória livre. A autodestruição termina.",
        "Noodrem: te weinig vrij geheugen. De zelfvernietiging stopt.", "Hamulec awaryjny: za mało wolnej pamięci. Samozniszczenie się kończy.", "Стоп-кран: слишком мало свободной памяти. Самоуничтожение завершается.",
        "Стоп-кран: замало вільної пам'яті. Самознищення завершується.", "Acil fren: boş bellek çok az. İmha sona eriyor.", "緊急ブレーキ：空きメモリが不足しています。自爆を終了します。", "紧急制动：可用内存过低，自毁结束。",
        "緊急煞車：可用記憶體過低，自毀結束。", "비상 브레이크: 여유 메모리가 부족합니다. 자폭을 끝냅니다.", "فرامل الطوارئ: الذاكرة المتاحة قليلة جدًا. ينتهي التدمير الذاتي.", "आपातकालीन ब्रेक: खाली मेमोरी बहुत कम है। सेल्फ़-डिस्ट्रक्ट खत्म।"),
    "boom_log_time": (
        "The time you set is over. Self-destruct ends.", "Die eingestellte Zeit ist um. Die Selbstzerstörung endet.", "Le temps réglé est écoulé. L'autodestruction s'arrête.", "Se acabó el tiempo fijado. La autodestrucción termina.",
        "Il tempo impostato è scaduto. L'autodistruzione termina.", "O tempo definido acabou. A autodestruição termina.", "De ingestelde tijd is om. De zelfvernietiging stopt.", "Ustawiony czas minął. Samozniszczenie się kończy.",
        "Заданное время вышло. Самоуничтожение завершается.", "Заданий час минув. Самознищення завершується.", "Ayarlanan süre doldu. İmha sona eriyor.", "設定した時間が経過しました。自爆を終了します。", "设定的时间已到，自毁结束。",
        "設定的時間已到，自毀結束。", "설정한 시간이 지났습니다. 자폭을 끝냅니다.", "انتهى الوقت المحدد. ينتهي التدمير الذاتي.", "तय समय पूरा हुआ। सेल्फ़-डिस्ट्रक्ट खत्म।"),
    # -- settings
    "boom_hint": (
        "Starts every game of the library at the same time. You start it under Playtime → What runs. It never starts by itself and never carries on after a restart.",
        "Startet jedes Spiel der Bibliothek gleichzeitig. Du startest ihn unter Spielzeit → Was läuft. Er startet nie von selbst und macht nach einem Neustart nie weiter.",
        "Lance tous les jeux de la bibliothèque en même temps. À démarrer sous Temps de jeu → Ce qui tourne. Il ne démarre jamais seul et ne reprend jamais après un redémarrage.",
        "Inicia todos los juegos de la biblioteca a la vez. Se inicia en Tiempo de juego → Qué se ejecuta. Nunca empieza solo ni continúa tras un reinicio.",
        "Avvia tutti i giochi della libreria insieme. Si avvia da Tempo di gioco → Cosa gira. Non parte mai da sola e non riprende mai dopo un riavvio.",
        "Inicia todos os jogos da biblioteca ao mesmo tempo. Inicie em Tempo de jogo → O que roda. Nunca começa sozinho nem continua após reiniciar.",
        "Start elke game van de bibliotheek tegelijk. Je start hem onder Speeltijd → Wat draait. Hij start nooit vanzelf en gaat na een herstart nooit verder.",
        "Uruchamia wszystkie gry z biblioteki naraz. Uruchamiasz go w Czas gry → Co działa. Nigdy nie startuje sam i nigdy nie wznawia się po restarcie.",
        "Запускает все игры библиотеки одновременно. Включается в разделе «Игровое время» → «Что запускать». Никогда не включается сам и не продолжается после перезапуска.",
        "Запускає всі ігри бібліотеки одночасно. Вмикається в розділі «Ігровий час» → «Що запускати». Ніколи не вмикається сам і не продовжується після перезапуску.",
        "Kütüphanedeki tüm oyunları aynı anda başlatır. Oynama süresi → Ne çalışsın altında başlatılır. Asla kendiliğinden başlamaz ve yeniden başlatmadan sonra devam etmez.",
        "ライブラリの全ゲームを同時に開始します。「プレイ時間」→「実行する対象」から開始します。自動で始まることも、再起動後に続くこともありません。",
        "同时启动库中的所有游戏。在“游戏时间 → 运行内容”中启动。它绝不会自行启动，重启后也不会继续。",
        "同時啟動收藏庫中的所有遊戲。在「遊戲時間 → 執行內容」中啟動。它絕不會自行啟動，重新啟動後也不會繼續。",
        "라이브러리의 모든 게임을 동시에 시작합니다. 플레이 시간 → 실행 대상에서 시작합니다. 저절로 시작되거나 재시작 후 이어지는 일은 없습니다.",
        "يشغّل كل ألعاب المكتبة في الوقت نفسه. تبدؤه من وقت اللعب ← ما الذي يعمل. لا يبدأ من تلقاء نفسه أبدًا ولا يُستأنف بعد إعادة التشغيل.",
        "लाइब्रेरी का हर गेम एक साथ शुरू करता है। इसे प्लेटाइम → क्या चलेगा से शुरू करें। यह कभी खुद शुरू नहीं होता और रीस्टार्ट के बाद जारी नहीं रहता।"),
    "boom_timer_seconds": (
        "Safety timer (seconds, at least 120)", "Sicherheits-Timer (Sekunden, mindestens 120)", "Minuteur de sécurité (secondes, au moins 120)", "Temporizador de seguridad (segundos, mínimo 120)",
        "Timer di sicurezza (secondi, almeno 120)", "Timer de segurança (segundos, no mínimo 120)", "Veiligheidstimer (seconden, minstens 120)", "Licznik bezpieczeństwa (sekundy, co najmniej 120)",
        "Таймер безопасности (секунды, не меньше 120)", "Таймер безпеки (секунди, щонайменше 120)", "Güvenlik sayacı (saniye, en az 120)", "安全タイマー（秒、120以上）", "安全倒计时（秒，至少 120）",
        "安全倒數（秒，至少 120）", "안전 타이머(초, 최소 120)", "مؤقت الأمان (بالثواني، 120 على الأقل)", "सुरक्षा टाइमर (सेकंड, कम से कम 120)"),
    "boom_kinds": (
        "What starts", "Was startet", "Ce qui démarre", "Qué se inicia", "Cosa parte", "O que inicia", "Wat start", "Co się uruchamia", "Что запускается", "Що запускається", "Neler başlar",
        "開始する対象", "启动哪些", "啟動哪些", "시작할 대상", "ما الذي يبدأ", "क्या शुरू हो"),
    "boom_kind_game": (
        "Bought games", "Gekaufte Spiele", "Jeux achetés", "Juegos comprados", "Giochi acquistati", "Jogos comprados", "Gekochte games", "Kupione gry", "Купленные игры", "Куплені ігри",
        "Satın alınan oyunlar", "購入したゲーム", "已购游戏", "已購遊戲", "구매한 게임", "الألعاب المشتراة", "खरीदे गए गेम"),
    "boom_kind_free": (
        "Free games", "Gratis-Spiele", "Jeux gratuits", "Juegos gratuitos", "Giochi gratuiti", "Jogos gratuitos", "Gratis games", "Darmowe gry", "Бесплатные игры", "Безкоштовні ігри",
        "Ücretsiz oyunlar", "無料ゲーム", "免费游戏", "免費遊戲", "무료 게임", "الألعاب المجانية", "मुफ़्त गेम"),
    "boom_kind_app": (
        "Programs and tools", "Programme und Werkzeuge", "Logiciels et outils", "Programas y herramientas", "Programmi e strumenti", "Programas e ferramentas", "Programma's en tools", "Programy i narzędzia",
        "Программы и инструменты", "Програми та інструменти", "Programlar ve araçlar", "ソフトウェアとツール", "软件和工具", "軟體和工具", "프로그램 및 도구", "البرامج والأدوات", "प्रोग्राम और टूल"),
    "boom_kind_extra": (
        "Extra AppIDs", "Zusätzliche AppIDs", "AppID supplémentaires", "AppID adicionales", "AppID aggiuntivi", "AppIDs extras", "Extra AppID's", "Dodatkowe AppID", "Дополнительные AppID", "Додаткові AppID",
        "Ek AppID'ler", "追加のAppID", "额外的 AppID", "額外的 AppID", "추가 AppID", "معرّفات AppID إضافية", "अतिरिक्त AppID"),
    "boom_kind_family": (
        "Games of the Steam family", "Spiele der Steam-Familie", "Jeux de la famille Steam", "Juegos de la familia de Steam", "Giochi della famiglia di Steam", "Jogos da família Steam", "Games van de Steam-familie",
        "Gry rodziny Steam", "Игры семьи Steam", "Ігри родини Steam", "Steam ailesinin oyunları", "Steamファミリーのゲーム", "Steam 家庭的游戏", "Steam 家庭的遊戲", "Steam 가족의 게임", "ألعاب عائلة Steam", "Steam परिवार के गेम"),
    "boom_excluded": (
        "Also start excluded games", "Auch ausgeschlossene Spiele starten", "Lancer aussi les jeux exclus", "Iniciar también los juegos excluidos", "Avvia anche i giochi esclusi", "Iniciar também jogos excluídos",
        "Ook uitgesloten games starten", "Uruchamiaj też wykluczone gry", "Запускать и исключённые игры", "Запускати й виключені ігри", "Hariç tutulan oyunları da başlat", "除外したゲームも開始する", "也启动已排除的游戏",
        "也啟動已排除的遊戲", "제외한 게임도 시작", "شغّل الألعاب المستبعدة أيضًا", "बाहर रखे गए गेम भी शुरू करें"),
    "boom_excluded_hint": (
        "Careful: online games with anti-cheat are on the exclusion list for a reason.", "Vorsicht: Online-Spiele mit Anti-Cheat stehen nicht ohne Grund auf der Ausschlussliste.",
        "Attention : les jeux en ligne avec anti-triche ne sont pas exclus sans raison.", "Cuidado: los juegos en línea con antitrampas están excluidos por algo.", "Attenzione: i giochi online con anti-cheat sono esclusi per un motivo.",
        "Cuidado: jogos online com anti-cheat estão na lista de exclusão por um motivo.", "Pas op: onlinegames met anticheat staan niet voor niets op de uitsluitingslijst.", "Uwaga: gry online z anty-cheatem są na liście wykluczeń nie bez powodu.",
        "Осторожно: онлайн-игры с античитом исключены не просто так.", "Обережно: онлайн-ігри з античитом виключені не просто так.", "Dikkat: hile korumalı çevrimiçi oyunlar boşuna hariç tutulmadı.", "注意：アンチチート搭載のオンラインゲームが除外されているのには理由があります。",
        "注意：带反作弊的在线游戏被排除是有原因的。", "注意：帶反作弊的線上遊戲被排除是有原因的。", "주의: 안티치트가 있는 온라인 게임이 제외 목록에 있는 데는 이유가 있습니다.", "احذر: الألعاب الجماعية المزودة بمكافحة الغش مستبعدة لسبب.",
        "सावधान: एंटी-चीट वाले ऑनलाइन गेम बेवजह बाहर नहीं रखे गए हैं।"),
    "boom_wave": (
        "Games per wave", "Spiele je Welle", "Jeux par vague", "Juegos por oleada", "Giochi per ondata", "Jogos por onda", "Games per golf", "Gier na falę", "Игр за волну", "Ігор за хвилю", "Dalga başına oyun",
        "1回にまとめて開始する本数", "每波游戏数", "每波遊戲數", "한 번에 시작할 게임 수", "الألعاب في كل موجة", "हर लहर में गेम"),
    "boom_wave_pause": (
        "Pause between two waves (seconds)", "Pause zwischen zwei Wellen (Sekunden)", "Pause entre deux vagues (secondes)", "Pausa entre oleadas (segundos)", "Pausa tra due ondate (secondi)", "Pausa entre ondas (segundos)",
        "Pauze tussen twee golven (seconden)", "Przerwa między falami (sekundy)", "Пауза между волнами (секунды)", "Пауза між хвилями (секунди)", "İki dalga arası (saniye)", "次の開始までの間隔（秒）", "两波之间的间隔（秒）",
        "兩波之間的間隔（秒）", "다음 묶음까지 간격(초)", "الفاصل بين موجتين (بالثواني)", "दो लहरों के बीच विराम (सेकंड)"),
    "boom_minutes": (
        "End after (minutes, 0 = until I stop it)", "Beenden nach (Minuten, 0 = bis ich stoppe)", "Terminer après (minutes, 0 = jusqu'à l'arrêt)", "Terminar tras (minutos, 0 = hasta que lo pare)", "Termina dopo (minuti, 0 = finché non fermo)",
        "Encerrar após (minutos, 0 = até eu parar)", "Stoppen na (minuten, 0 = tot ik stop)", "Zakończ po (minuty, 0 = aż zatrzymam)", "Завершить через (минуты, 0 = пока не остановлю)", "Завершити через (хвилини, 0 = доки не зупиню)",
        "Şu süre sonra bitir (dakika, 0 = ben durdurana dek)", "終了までの時間（分、0 = 手動停止まで）", "多久后结束（分钟，0 = 直到手动停止）", "多久後結束（分鐘，0 = 直到手動停止）", "종료까지(분, 0 = 직접 멈출 때까지)", "الإنهاء بعد (دقائق، 0 = حتى أوقفه)",
        "इतने समय बाद खत्म (मिनट, 0 = मेरे रोकने तक)"),
    "boom_min_free_mb": (
        "Emergency brake: end below (MB of free memory, 0 = off)", "Notbremse: beenden unter (MB freier Arbeitsspeicher, 0 = aus)", "Frein d'urgence : arrêter sous (Mo de mémoire libre, 0 = désactivé)", "Freno de emergencia: terminar por debajo de (MB libres, 0 = desactivado)",
        "Freno d'emergenza: termina sotto (MB di memoria liberi, 0 = spento)", "Freio de emergência: encerrar abaixo de (MB livres, 0 = desligado)", "Noodrem: stoppen onder (MB vrij geheugen, 0 = uit)", "Hamulec awaryjny: zakończ poniżej (MB wolnej pamięci, 0 = wył.)",
        "Стоп-кран: завершить ниже (МБ свободной памяти, 0 = выкл.)", "Стоп-кран: завершити нижче (МБ вільної пам'яті, 0 = вимк.)", "Acil fren: şunun altında bitir (MB boş bellek, 0 = kapalı)", "緊急ブレーキ：空きメモリがこれを下回ったら終了（MB、0 = オフ）",
        "紧急制动：可用内存低于此值时结束（MB，0 = 关）", "緊急煞車：可用記憶體低於此值時結束（MB，0 = 關）", "비상 브레이크: 여유 메모리가 이보다 적으면 종료(MB, 0 = 끔)", "فرامل الطوارئ: الإنهاء دون (ميغابايت متاحة، 0 = معطّل)",
        "आपातकालीन ब्रेक: इससे कम होने पर खत्म (MB खाली मेमोरी, 0 = बंद)"),
    "boom_low_priority": (
        "Leave the processor to Windows and the log first", "Prozessor zuerst Windows und dem Protokoll überlassen", "Laisser le processeur d'abord à Windows et au journal", "Dejar el procesador primero a Windows y al registro", "Lascia prima il processore a Windows e al registro",
        "Deixar o processador primeiro para o Windows e o registro", "Processor eerst aan Windows en het log laten", "Procesor najpierw dla Windowsa i dziennika", "Процессор сначала для Windows и журнала", "Процесор спершу для Windows і журналу",
        "İşlemciyi önce Windows'a ve kayda bırak", "CPUはWindowsとログを優先する", "处理器优先留给 Windows 和日志", "處理器優先留給 Windows 和記錄", "프로세서를 Windows와 로그에 우선 배정", "اترك المعالج لـ Windows والسجل أولًا", "प्रोसेसर पहले Windows और लॉग को दें"),
    "boom_resume": (
        "Afterwards carry on with what ran before", "Danach mit dem weitermachen, was vorher lief", "Reprendre ensuite ce qui tournait avant", "Después continuar con lo que funcionaba antes", "Poi riprendi ciò che girava prima", "Depois continuar com o que rodava antes",
        "Daarna verdergaan met wat eerst draaide", "Potem kontynuuj to, co działało wcześniej", "Потом продолжить то, что работало раньше", "Потім продовжити те, що працювало раніше", "Sonra önceki çalışmaya devam et", "終了後は以前の実行内容を再開する",
        "结束后继续之前运行的内容", "結束後繼續之前執行的內容", "끝나면 이전에 실행하던 것을 계속", "بعدها تابع ما كان يعمل من قبل", "बाद में पहले वाला काम जारी रखें"),
    "boom_backup": (
        "Back up settings and databases before the start", "Einstellungen und Datenbanken vor dem Start sichern", "Sauvegarder réglages et bases de données avant", "Copiar ajustes y bases de datos antes de empezar", "Salva impostazioni e database prima dell'avvio",
        "Copiar configurações e bancos de dados antes de iniciar", "Instellingen en databases vooraf veiligstellen", "Zabezpiecz ustawienia i bazy danych przed startem", "Копировать настройки и базы данных перед запуском", "Копіювати налаштування й бази даних перед запуском",
        "Başlamadan önce ayarları ve veritabanlarını yedekle", "開始前に設定とデータベースをバックアップする", "启动前备份设置和数据库", "啟動前備份設定和資料庫", "시작 전에 설정과 데이터베이스 백업", "انسخ الإعدادات وقواعد البيانات احتياطيًا قبل البدء", "शुरू से पहले सेटिंग और डेटाबेस का बैकअप लें"),
    "boom_beat_seconds": (
        "Crash log: note the state every (seconds)", "Crash-Protokoll: Zustand notieren alle (Sekunden)", "Journal : noter l'état toutes les (secondes)", "Registro: anotar el estado cada (segundos)", "Registro: annota lo stato ogni (secondi)",
        "Registro: anotar o estado a cada (segundos)", "Crashlog: toestand noteren elke (seconden)", "Dziennik: zapisuj stan co (sekundy)", "Журнал: записывать состояние каждые (секунды)", "Журнал: записувати стан кожні (секунди)", "Kayıt: durumu şu aralıkla yaz (saniye)",
        "ログ：状態を記録する間隔（秒）", "日志：记录状态的间隔（秒）", "記錄：記下狀態的間隔（秒）", "로그: 상태 기록 간격(초)", "السجل: تدوين الحالة كل (ثانية)", "लॉग: स्थिति हर (सेकंड) लिखें"),
    "boom_keep_logs": (
        "Crash logs to keep", "So viele Crash-Protokolle behalten", "Journaux à conserver", "Registros que conservar", "Registri da conservare", "Registros a manter", "Crashlogs bewaren", "Ile dzienników zachować", "Сколько журналов хранить", "Скільки журналів зберігати",
        "Saklanacak kayıt sayısı", "保存するログの数", "保留的日志数量", "保留的記錄數量", "보관할 로그 수", "عدد السجلات المحفوظة", "कितने लॉग रखें"),
}
# the same words in a second place
for _new, _old in (("boom_msg_stopping", "boom_stopping"), ("boom_log_clearing", "boom_clearing"), ("boom_log_off", "boom_msg_cancelled")):
    _ROWS[_new] = _ROWS[_old]

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}

# What the phone apps show: key -> the order in which they fill in the values.
PHONE = {"boom_name": (), "boom_warning": ("count",), "boom_text": (), "boom_unproven": (), "boom_ram": ("need", "free", "total"),
         "boom_wait": ("time",), "boom_open": (), "boom_go": (), "boom_stop": (), "boom_live": ("running", "total", "failed", "ram"),
         "boom_clearing": (), "boom_stopping": (), "boom_crash_pc": (), "boom_crash_app": (),
         "boom_crash_facts": ("began", "time", "peak", "total", "ram", "last"), "boom_seen": ()}


def phone_text(lang: str, key: str) -> str:
    """The row as the apps read it: ``{count}`` becomes ``%1$s``."""
    order = PHONE[key]
    return re.sub(r"\{(\w+)\}", lambda m: f"%{order.index(m[1]) + 1}$s", TEXTS[lang][key].replace("%", "%%"))
