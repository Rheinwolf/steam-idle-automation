"""Texts about the programs that start with the games (v3.5.8), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "comp_title": (
        "Programs for your games", "Programme zu deinen Spielen", "Programmes pour tes jeux", "Programas para tus juegos", "Programmi per i tuoi giochi", "Programas para seus jogos",
        "Programma's bij je games", "Programy do twoich gier", "Программы к играм", "Програми до ігор", "Oyunların için programlar", "ゲームと一緒に使うプログラム",
        "随游戏启动的程序", "隨遊戲啟動的程式", "게임과 함께 쓰는 프로그램", "برامج لألعابك", "आपके गेम के साथ के प्रोग्राम"),
    "comp_hint": (
        "Recording, voice chat, a mod manager: these programs start when you really play a game, and close again when you are done. Games that are only idled do not count. Only what was started from here is ever closed.",
        "Aufnahme, Sprachchat, Mod-Manager: Diese Programme starten, wenn du wirklich spielst, und schließen sich wieder, wenn du fertig bist. Spiele, die nur geidlet werden, zählen nicht. Geschlossen wird nur, was von hier gestartet wurde.",
        "Enregistrement, chat vocal, gestionnaire de mods : ces programmes démarrent quand tu joues vraiment et se ferment quand tu as fini. Les jeux seulement laissés tourner ne comptent pas. Seul ce qui a été lancé d'ici est fermé.",
        "Grabación, chat de voz, gestor de mods: estos programas se inician cuando juegas de verdad y se cierran al terminar. Los juegos que solo están en reposo no cuentan. Solo se cierra lo que se inició desde aquí.",
        "Registrazione, chat vocale, gestore di mod: questi programmi partono quando giochi davvero e si chiudono quando hai finito. I giochi lasciati solo in idle non contano. Viene chiuso solo ciò che è stato avviato da qui.",
        "Gravação, chat de voz, gerenciador de mods: estes programas iniciam quando você joga de verdade e fecham quando você termina. Jogos que só ficam em idle não contam. Só é fechado o que foi iniciado daqui.",
        "Opname, voicechat, modmanager: deze programma's starten als je echt speelt en sluiten weer als je klaar bent. Games die alleen idlen tellen niet mee. Alleen wat hiervandaan is gestart, wordt gesloten.",
        "Nagrywanie, czat głosowy, menedżer modów: te programy uruchamiają się, gdy naprawdę grasz, i zamykają się, gdy skończysz. Gry tylko nabijające czas się nie liczą. Zamykane jest wyłącznie to, co uruchomiono stąd.",
        "Запись, голосовой чат, менеджер модов: эти программы запускаются, когда вы действительно играете, и закрываются, когда вы закончили. Игры, у которых просто набирается время, не считаются. Закрывается только то, что было запущено отсюда.",
        "Запис, голосовий чат, менеджер модів: ці програми запускаються, коли ви справді граєте, і закриваються, коли ви закінчили. Ігри, у яких лише набирається час, не рахуються. Закривається тільки те, що запущено звідси.",
        "Kayıt, sesli sohbet, mod yöneticisi: bu programlar gerçekten oynadığında başlar, bitirdiğinde kapanır. Yalnızca süre kasan oyunlar sayılmaz. Yalnızca buradan başlatılanlar kapatılır.",
        "録画、ボイスチャット、MOD マネージャーなど。実際にゲームを始めると起動し、終わると閉じます。放置中のゲームは数えません。閉じるのは、ここから起動したものだけです。",
        "录制、语音聊天、模组管理器：真正开始玩游戏时启动，玩完后再关闭。只是挂机的游戏不算。只会关闭从这里启动的程序。",
        "錄影、語音聊天、模組管理器：真正開始玩遊戲時啟動，玩完後再關閉。只是掛機的遊戲不算。只會關閉從這裡啟動的程式。",
        "녹화, 음성 채팅, 모드 관리자: 실제로 게임을 하면 시작되고 끝나면 닫힙니다. 방치만 하는 게임은 세지 않습니다. 여기서 시작한 것만 닫습니다.",
        "التسجيل والدردشة الصوتية ومدير التعديلات: تبدأ هذه البرامج عندما تلعب فعلًا وتُغلق عندما تنتهي. الألعاب المتروكة لجمع الوقت فقط لا تُحسب. لا يُغلق إلا ما شُغّل من هنا.",
        "रिकॉर्डिंग, वॉइस चैट, मॉड मैनेजर: ये प्रोग्राम तब शुरू होते हैं जब आप सच में खेलते हैं और खेल ख़त्म होने पर बंद हो जाते हैं। सिर्फ़ आइडल हो रहे गेम नहीं गिने जाते। वही बंद होता है जो यहाँ से शुरू हुआ था।"),
    "comp_plain": (
        "A program for a game was started, closed or could not start.", "Ein Programm zu einem Spiel wurde gestartet, geschlossen oder ging nicht auf.", "Un programme lié à un jeu a été lancé, fermé ou n'a pas pu démarrer.",
        "Un programa de un juego se inició, se cerró o no pudo iniciarse.", "Un programma per un gioco è stato avviato, chiuso o non è partito.", "Um programa de um jogo foi iniciado, fechado ou não pôde iniciar.",
        "Een programma bij een game is gestart, gesloten of kon niet starten.", "Program do gry został uruchomiony, zamknięty lub nie mógł się uruchomić.", "Программа к игре запущена, закрыта или не смогла запуститься.",
        "Програму до гри запущено, закрито або не вдалося запустити.", "Bir oyunun programı başlatıldı, kapatıldı ya da başlatılamadı.", "ゲーム用のプログラムが起動、終了、または起動に失敗しました。",
        "某个游戏的程序已启动、已关闭或无法启动。", "某個遊戲的程式已啟動、已關閉或無法啟動。", "게임용 프로그램이 시작되었거나 닫혔거나 시작하지 못했습니다.", "تم تشغيل برنامج مرتبط بلعبة أو إغلاقه أو تعذّر تشغيله.",
        "किसी गेम का प्रोग्राम शुरू हुआ, बंद हुआ या शुरू नहीं हो सका।"),
    "comp_empty": (
        "No programs yet. Take one that is running right now, or choose its file.", "Noch keine Programme. Nimm eins, das gerade läuft, oder wähle seine Datei.", "Pas encore de programme. Prends-en un qui tourne en ce moment ou choisis son fichier.",
        "Aún no hay programas. Toma uno que esté abierto ahora o elige su archivo.", "Ancora nessun programma. Prendine uno in esecuzione o scegli il suo file.", "Ainda não há programas. Pegue um que está aberto agora ou escolha o arquivo.",
        "Nog geen programma's. Neem er een die nu draait of kies het bestand.", "Brak programów. Weź jeden z działających teraz albo wybierz jego plik.", "Программ пока нет. Возьмите одну из запущенных или выберите её файл.",
        "Програм поки немає. Візьміть одну із запущених або виберіть її файл.", "Henüz program yok. Şu an çalışan birini al ya da dosyasını seç.", "まだプログラムがありません。今動いているものから選ぶか、ファイルを選んでください。",
        "还没有程序。可以从正在运行的程序中选一个，或选择它的文件。", "還沒有程式。可以從正在執行的程式中選一個，或選擇它的檔案。", "아직 프로그램이 없습니다. 지금 실행 중인 것을 고르거나 파일을 선택하세요.", "لا توجد برامج بعد. خذ برنامجًا يعمل الآن أو اختر ملفه.",
        "अभी कोई प्रोग्राम नहीं है। अभी चल रहा कोई प्रोग्राम लें या उसकी फ़ाइल चुनें।"),
    "comp_sum": (
        "Programs: {n}", "Programme: {n}", "Programmes : {n}", "Programas: {n}", "Programmi: {n}", "Programas: {n}", "Programma's: {n}", "Programy: {n}", "Программ: {n}", "Програм: {n}", "Programlar: {n}", "プログラム: {n}",
        "程序：{n}", "程式：{n}", "프로그램: {n}", "البرامج: {n}", "प्रोग्राम: {n}"),
    "comp_sum_running": (
        "running right now: {n}", "gerade offen: {n}", "ouverts en ce moment : {n}", "abiertos ahora: {n}", "aperti adesso: {n}", "abertos agora: {n}", "nu open: {n}", "otwarte teraz: {n}", "сейчас открыто: {n}", "зараз відкрито: {n}",
        "şu an açık: {n}", "起動中: {n}", "正在运行：{n}", "正在執行：{n}", "지금 실행 중: {n}", "مفتوحة الآن: {n}", "अभी खुले: {n}"),
    "comp_no_watch": (
        "On this system Steam does not say which game is running, so nothing starts by itself. You can still start the programs by hand.", "Auf diesem System verrät Steam nicht, welches Spiel läuft, deshalb startet nichts von allein. Von Hand kannst du die Programme trotzdem starten.",
        "Sur ce système, Steam ne dit pas quel jeu tourne, donc rien ne démarre tout seul. Tu peux quand même lancer les programmes à la main.", "En este sistema Steam no dice qué juego está abierto, así que nada se inicia solo. Aun así puedes iniciar los programas a mano.",
        "Su questo sistema Steam non dice quale gioco è in esecuzione, quindi nulla parte da solo. Puoi comunque avviare i programmi a mano.", "Neste sistema a Steam não diz qual jogo está aberto, então nada inicia sozinho. Você ainda pode iniciar os programas à mão.",
        "Op dit systeem zegt Steam niet welke game draait, dus er start niets vanzelf. Met de hand kun je de programma's wel starten.", "W tym systemie Steam nie podaje, która gra działa, więc nic nie uruchamia się samo. Programy możesz nadal uruchamiać ręcznie.",
        "На этой системе Steam не сообщает, какая игра запущена, поэтому само ничего не запускается. Вручную программы запустить можно.", "На цій системі Steam не повідомляє, яка гра запущена, тому само нічого не запускається. Вручну програми запустити можна.",
        "Bu sistemde Steam hangi oyunun çalıştığını söylemiyor, bu yüzden hiçbir şey kendiliğinden başlamaz. Programları yine de elle başlatabilirsin.", "このシステムでは、どのゲームが動いているかを Steam が教えてくれないため、自動では起動しません。手動では起動できます。",
        "在这个系统上，Steam 不会告知正在运行哪个游戏，所以不会自动启动。你仍可手动启动这些程序。", "在這個系統上，Steam 不會告知正在執行哪個遊戲，所以不會自動啟動。你仍可手動啟動這些程式。",
        "이 시스템에서는 Steam이 어떤 게임이 실행 중인지 알려 주지 않아 자동으로 시작되지 않습니다. 직접 시작할 수는 있습니다.", "على هذا النظام لا يخبر Steam أي لعبة تعمل، لذلك لا يبدأ شيء تلقائيًا. ما زال بإمكانك تشغيل البرامج يدويًا.",
        "इस सिस्टम पर Steam नहीं बताता कि कौन सा गेम चल रहा है, इसलिए कुछ अपने आप शुरू नहीं होता। आप प्रोग्राम हाथ से शुरू कर सकते हैं।"),
    "comp_paused": (
        "Switched off in the settings: nothing starts by itself.", "In den Einstellungen ausgeschaltet: Es startet nichts von allein.", "Désactivé dans les réglages : rien ne démarre tout seul.", "Desactivado en los ajustes: nada se inicia solo.",
        "Disattivato nelle impostazioni: nulla parte da solo.", "Desligado nas configurações: nada inicia sozinho.", "Uitgezet in de instellingen: er start niets vanzelf.", "Wyłączone w ustawieniach: nic nie uruchamia się samo.",
        "Выключено в настройках: само ничего не запускается.", "Вимкнено в налаштуваннях: само нічого не запускається.", "Ayarlarda kapalı: hiçbir şey kendiliğinden başlamaz.", "設定でオフになっています。自動では起動しません。",
        "已在设置中关闭：不会自动启动。", "已在設定中關閉：不會自動啟動。", "설정에서 꺼져 있어 자동으로 시작되지 않습니다.", "متوقف في الإعدادات: لا يبدأ شيء تلقائيًا.", "सेटिंग में बंद है: कुछ अपने आप शुरू नहीं होता।"),
    "comp_more": (
        "and {n} more", "und {n} weitere", "et {n} de plus", "y {n} más", "e altri {n}", "e mais {n}", "en nog {n}", "i jeszcze {n}", "и ещё {n}", "і ще {n}", "ve {n} tane daha", "ほか {n} 本", "等另外 {n} 个", "等另外 {n} 個", "외 {n}개", "و{n} أخرى", "और {n} अन्य"),
    "comp_games_but": (
        "All games but {games}", "Alle Spiele außer {games}", "Tous les jeux sauf {games}", "Todos los juegos menos {games}", "Tutti i giochi tranne {games}", "Todos os jogos, menos {games}", "Alle games behalve {games}", "Wszystkie gry oprócz {games}",
        "Все игры, кроме {games}", "Усі ігри, крім {games}", "{games} dışındaki tüm oyunlar", "{games} 以外のすべてのゲーム", "除 {games} 外的所有游戏", "除 {games} 外的所有遊戲", "{games} 제외한 모든 게임", "كل الألعاب ما عدا {games}", "{games} को छोड़कर सभी गेम"),
    "comp_games_none": (
        "No game chosen yet", "Noch kein Spiel gewählt", "Aucun jeu choisi", "Ningún juego elegido", "Nessun gioco scelto", "Nenhum jogo escolhido", "Nog geen game gekozen", "Nie wybrano gry", "Игра не выбрана", "Гру не вибрано", "Henüz oyun seçilmedi", "ゲーム未選択",
        "尚未选择游戏", "尚未選擇遊戲", "선택한 게임 없음", "لم تُختر لعبة بعد", "अभी कोई गेम नहीं चुना"),
    "comp_col_games": (
        "For which games", "Für welche Spiele", "Pour quels jeux", "Para qué juegos", "Per quali giochi", "Para quais jogos", "Voor welke games", "Dla których gier", "Для каких игр", "Для яких ігор", "Hangi oyunlar için", "対象のゲーム", "用于哪些游戏", "用於哪些遊戲", "대상 게임", "لأي ألعاب", "किन गेम के लिए"),
    "comp_scope_only": (
        "Only these games", "Nur diese Spiele", "Seulement ces jeux", "Solo estos juegos", "Solo questi giochi", "Só estes jogos", "Alleen deze games", "Tylko te gry", "Только эти игры", "Лише ці ігри", "Yalnızca bu oyunlar", "選んだゲームだけ", "仅这些游戏", "僅這些遊戲", "이 게임만", "هذه الألعاب فقط", "सिर्फ़ ये गेम"),
    "comp_scope_but": (
        "All games but these", "Alle Spiele außer diesen", "Tous les jeux sauf ceux-ci", "Todos los juegos menos estos", "Tutti i giochi tranne questi", "Todos os jogos, menos estes", "Alle games behalve deze", "Wszystkie gry oprócz tych", "Все игры, кроме этих", "Усі ігри, крім цих",
        "Bunların dışındaki tüm oyunlar", "選んだゲーム以外すべて", "除这些外的所有游戏", "除這些外的所有遊戲", "이 게임을 제외한 전부", "كل الألعاب ما عدا هذه", "इन्हें छोड़कर सभी गेम"),
    "comp_file": (
        "Program, file or link", "Programm, Datei oder Link", "Programme, fichier ou lien", "Programa, archivo o enlace", "Programma, file o link", "Programa, arquivo ou link", "Programma, bestand of link", "Program, plik lub link", "Программа, файл или ссылка", "Програма, файл або посилання",
        "Program, dosya veya bağlantı", "プログラム、ファイル、リンク", "程序、文件或链接", "程式、檔案或連結", "프로그램, 파일 또는 링크", "برنامج أو ملف أو رابط", "प्रोग्राम, फ़ाइल या लिंक"),
    "comp_file_hint": (
        "Choose a file, or a link such as discord://", "Datei wählen, oder ein Link wie discord://", "Choisis un fichier, ou un lien comme discord://", "Elige un archivo o un enlace como discord://", "Scegli un file o un link come discord://", "Escolha um arquivo ou um link como discord://",
        "Kies een bestand of een link zoals discord://", "Wybierz plik lub link, np. discord://", "Выберите файл или ссылку вроде discord://", "Виберіть файл або посилання на кшталт discord://", "Bir dosya seç ya da discord:// gibi bir bağlantı yaz", "ファイル、または discord:// のようなリンク",
        "选择文件，或 discord:// 之类的链接", "選擇檔案，或 discord:// 之類的連結", "파일 또는 discord:// 같은 링크", "اختر ملفًا أو رابطًا مثل discord://", "फ़ाइल चुनें, या discord:// जैसा लिंक"),
    "comp_args": (
        "Start options", "Startoptionen", "Options de lancement", "Opciones de inicio", "Opzioni di avvio", "Opções de início", "Startopties", "Opcje uruchamiania", "Параметры запуска", "Параметри запуску", "Başlatma seçenekleri", "起動オプション", "启动选项", "啟動選項", "실행 옵션", "خيارات التشغيل", "शुरू करने के विकल्प"),
    "comp_folder": (
        "Start in folder", "Starten im Ordner", "Démarrer dans le dossier", "Iniciar en la carpeta", "Avvia nella cartella", "Iniciar na pasta", "Starten in map", "Uruchom w folderze", "Запускать в папке", "Запускати в теці", "Şu klasörde başlat", "作業フォルダー", "起始文件夹", "起始資料夾", "시작 폴더", "البدء في المجلد", "इस फ़ोल्डर में शुरू करें"),
    "comp_folder_hint": (
        "Empty: where the file is", "Leer: dort, wo die Datei liegt", "Vide : là où est le fichier", "Vacío: donde está el archivo", "Vuoto: dove si trova il file", "Vazio: onde está o arquivo", "Leeg: waar het bestand staat", "Puste: tam, gdzie jest plik", "Пусто: там, где лежит файл", "Порожньо: там, де лежить файл",
        "Boş: dosyanın bulunduğu yer", "空欄: ファイルのある場所", "留空：文件所在位置", "留空：檔案所在位置", "비움: 파일이 있는 곳", "فارغ: حيث يوجد الملف", "खाली: जहाँ फ़ाइल है"),
    "comp_process": (
        "Name while running", "Name, wenn es läuft", "Nom une fois lancé", "Nombre cuando está abierto", "Nome quando è in esecuzione", "Nome enquanto está aberto", "Naam als het draait", "Nazwa działającego programu", "Имя работающей программы", "Ім'я запущеної програми", "Çalışırkenki adı", "起動中の名前",
        "运行时的名称", "執行時的名稱", "실행 중 이름", "الاسم أثناء التشغيل", "चलते समय का नाम"),
    "comp_process_hint": (
        "Only when a launcher opens it, e.g. Discord.exe", "Nur nötig, wenn ein Starter es öffnet, z. B. Discord.exe", "Seulement si un lanceur l'ouvre, p. ex. Discord.exe", "Solo si lo abre un lanzador, p. ej. Discord.exe", "Solo se lo apre un launcher, ad es. Discord.exe",
        "Só quando um inicializador o abre, ex.: Discord.exe", "Alleen als een starter het opent, bijv. Discord.exe", "Tylko gdy otwiera go launcher, np. Discord.exe", "Нужно, если её открывает лаунчер, напр. Discord.exe", "Потрібно, якщо її відкриває лаунчер, напр. Discord.exe",
        "Yalnızca bir başlatıcı açıyorsa, örn. Discord.exe", "ランチャーが開く場合だけ。例: Discord.exe", "仅当由启动器打开时需要，例如 Discord.exe", "僅當由啟動器開啟時需要，例如 Discord.exe", "런처가 여는 경우에만, 예: Discord.exe", "فقط إذا كان مشغّل يفتحه، مثل Discord.exe", "सिर्फ़ जब कोई लॉन्चर उसे खोले, जैसे Discord.exe"),
    "comp_when": (
        "When it starts", "Wann es startet", "Quand il démarre", "Cuándo se inicia", "Quando parte", "Quando inicia", "Wanneer het start", "Kiedy się uruchamia", "Когда запускается", "Коли запускається", "Ne zaman başlar", "起動するとき", "何时启动", "何時啟動", "시작 시점", "متى يبدأ", "कब शुरू होता है"),
    "comp_when_start": (
        "Together with the game", "Zusammen mit dem Spiel", "En même temps que le jeu", "Junto con el juego", "Insieme al gioco", "Junto com o jogo", "Samen met de game", "Razem z grą", "Вместе с игрой", "Разом із грою", "Oyunla birlikte", "ゲームと同時", "与游戏一起", "與遊戲一起", "게임과 함께", "مع اللعبة", "गेम के साथ"),
    "comp_when_stop": (
        "After the game", "Nach dem Spiel", "Après le jeu", "Después del juego", "Dopo il gioco", "Depois do jogo", "Na de game", "Po grze", "После игры", "Після гри", "Oyundan sonra", "ゲームのあと", "游戏结束后", "遊戲結束後", "게임이 끝난 뒤", "بعد اللعبة", "गेम के बाद"),
    "comp_after": (
        "{n} s later", "{n} s später", "{n} s plus tard", "{n} s después", "{n} s dopo", "{n} s depois", "{n} s later", "{n} s później", "через {n} с", "через {n} с", "{n} sn sonra", "{n} 秒後", "{n} 秒后", "{n} 秒後", "{n}초 뒤", "بعد {n} ث", "{n} से. बाद"),
    "comp_wait": (
        "Wait before that (seconds)", "Vorher warten (Sekunden)", "Attendre avant (secondes)", "Esperar antes (segundos)", "Attendi prima (secondi)", "Esperar antes (segundos)", "Eerst wachten (seconden)", "Odczekaj przedtem (sekundy)", "Подождать перед этим (секунды)", "Зачекати перед цим (секунди)",
        "Önce bekle (saniye)", "その前に待つ秒数", "启动前等待（秒）", "啟動前等待（秒）", "시작 전 대기(초)", "الانتظار قبل ذلك (ثوانٍ)", "उससे पहले रुकें (सेकंड)"),
    "comp_end": (
        "When you stop playing", "Wenn du aufhörst zu spielen", "Quand tu arrêtes de jouer", "Cuando dejas de jugar", "Quando smetti di giocare", "Quando você para de jogar", "Als je stopt met spelen", "Gdy przestajesz grać", "Когда вы закончили играть", "Коли ви закінчили грати", "Oynamayı bıraktığında", "遊び終わったら",
        "停止游戏后", "停止遊戲後", "게임을 끝내면", "عندما تتوقف عن اللعب", "जब आप खेलना बंद करें"),
    "comp_end_leave": (
        "Leave it open", "Offen lassen", "Le laisser ouvert", "Dejarlo abierto", "Lascialo aperto", "Deixar aberto", "Open laten", "Zostaw otwarty", "Оставить открытой", "Залишити відкритою", "Açık bırak", "開いたままにする", "保持打开", "保持開啟", "열어 두기", "تركه مفتوحًا", "खुला रहने दें"),
    "comp_end_close": (
        "Close it politely", "Höflich schließen", "Le fermer poliment", "Cerrarlo con cuidado", "Chiudilo con gentilezza", "Fechar com educação", "Netjes sluiten", "Zamknij grzecznie", "Вежливо закрыть", "Ввічливо закрити", "Kibarca kapat", "通常どおり閉じる", "礼貌地关闭", "禮貌地關閉", "정상적으로 닫기", "إغلاقه بلطف", "शालीनता से बंद करें"),
    "comp_end_force": (
        "Close it, by force if need be", "Schließen, notfalls erzwingen", "Le fermer, de force s'il le faut", "Cerrarlo, a la fuerza si hace falta", "Chiudilo, anche a forza", "Fechar, à força se preciso", "Sluiten, desnoods geforceerd", "Zamknij, w razie potrzeby siłą", "Закрыть, если надо, принудительно", "Закрити, за потреби примусово",
        "Kapat, gerekirse zorla", "閉じる（必要なら強制終了）", "关闭，必要时强制", "關閉，必要時強制", "닫기, 필요하면 강제로", "إغلاقه، ولو بالقوة", "बंद करें, ज़रूरत हो तो ज़बरदस्ती"),
    "comp_once": (
        "Do not start it when it is running already (then it is not closed either)", "Nicht starten, wenn es schon läuft (dann wird es auch nicht geschlossen)", "Ne pas le lancer s'il tourne déjà (il n'est alors pas fermé non plus)", "No iniciarlo si ya está abierto (entonces tampoco se cierra)",
        "Non avviarlo se è già aperto (allora non viene nemmeno chiuso)", "Não iniciar se já estiver aberto (então também não é fechado)", "Niet starten als het al draait (dan wordt het ook niet gesloten)", "Nie uruchamiaj, gdy już działa (wtedy też go nie zamykaj)",
        "Не запускать, если уже работает (тогда и закрываться не будет)", "Не запускати, якщо вже працює (тоді й не закриється)", "Zaten çalışıyorsa başlatma (o zaman kapatılmaz da)", "すでに動いていれば起動しない（その場合は閉じません）",
        "已在运行时不再启动（也就不会关闭它）", "已在執行時不再啟動（也就不會關閉它）", "이미 실행 중이면 시작하지 않음(닫지도 않음)", "عدم تشغيله إن كان يعمل بالفعل (ولن يُغلق حينها أيضًا)", "पहले से चल रहा हो तो शुरू न करें (तब बंद भी नहीं होगा)"),
    "comp_small": (
        "Start minimized", "Minimiert starten", "Démarrer réduit", "Iniciar minimizado", "Avvia ridotto a icona", "Iniciar minimizado", "Geminimaliseerd starten", "Uruchom zminimalizowany", "Запускать свёрнутой", "Запускати згорнутою", "Simge durumunda başlat", "最小化して起動", "最小化启动", "最小化啟動", "최소화하여 시작", "البدء مصغّرًا", "मिनिमाइज़ करके शुरू करें"),
    "comp_whole_path": (
        "Please choose the file, or enter its whole path.", "Bitte wähl die Datei aus oder gib ihren ganzen Pfad an.", "Choisis le fichier ou indique son chemin complet.", "Elige el archivo o escribe su ruta completa.", "Scegli il file o scrivi il percorso completo.", "Escolha o arquivo ou digite o caminho completo.",
        "Kies het bestand of geef het hele pad op.", "Wybierz plik albo podaj pełną ścieżkę.", "Выберите файл или укажите полный путь.", "Виберіть файл або вкажіть повний шлях.", "Dosyayı seç ya da tam yolunu yaz.", "ファイルを選ぶか、完全なパスを入力してください。",
        "请选择文件，或输入完整路径。", "請選擇檔案，或輸入完整路徑。", "파일을 선택하거나 전체 경로를 입력하세요.", "اختر الملف أو اكتب مساره الكامل.", "फ़ाइल चुनें या उसका पूरा पथ लिखें।"),
    "comp_cannot_close": (
        "A link, script or shortcut does not say what it opens. To have it closed again, enter the name of the running program below.", "Ein Link, Skript oder eine Verknüpfung verrät nicht, was sich öffnet. Damit es wieder geschlossen wird, trag unten den Namen des laufenden Programms ein.",
        "Un lien, un script ou un raccourci ne dit pas ce qu'il ouvre. Pour qu'il soit refermé, indique le nom du programme lancé.", "Un enlace, script o acceso directo no dice qué abre. Para que se cierre, escribe el nombre del programa abierto.", "Un link, uno script o un collegamento non dice cosa apre. Per farlo chiudere, scrivi il nome del programma in esecuzione.",
        "Um link, script ou atalho não diz o que abre. Para que seja fechado, digite o nome do programa em execução.", "Een link, script of snelkoppeling zegt niet wat er opent. Vul de naam van het draaiende programma in om het weer te laten sluiten.", "Link, skrypt ani skrót nie mówi, co otwiera. Aby program został zamknięty, wpisz jego nazwę.",
        "Ссылка, скрипт или ярлык не говорит, что откроется. Чтобы программа закрывалась, укажите её имя.", "Посилання, скрипт чи ярлик не каже, що відкриється. Щоб програма закривалася, вкажіть її ім'я.", "Bağlantı, betik ya da kısayol neyi açtığını söylemez. Kapatılması için çalışan programın adını yaz.",
        "リンク、スクリプト、ショートカットでは何が開くか分かりません。閉じるには、起動中のプログラム名を入力してください。", "链接、脚本或快捷方式不会说明打开了什么。若要自动关闭，请填写运行中程序的名称。", "連結、指令碼或捷徑不會說明開啟了什麼。若要自動關閉，請填寫執行中程式的名稱。",
        "링크, 스크립트, 바로 가기는 무엇을 여는지 알려 주지 않습니다. 다시 닫으려면 실행 중인 프로그램 이름을 입력하세요.", "الرابط أو السكربت أو الاختصار لا يخبر بما يفتحه. ليُغلق لاحقًا، اكتب اسم البرنامج العامل.", "लिंक, स्क्रिप्ट या शॉर्टकट नहीं बताता कि क्या खुलता है। उसे बंद करवाने के लिए चल रहे प्रोग्राम का नाम लिखें।"),
    "comp_full": (
        "There is room for {n} programs. Remove one first.", "Es passen {n} Programme hinein. Entferne zuerst eins.", "Il y a de la place pour {n} programmes. Enlèves-en un d'abord.", "Caben {n} programas. Quita uno primero.", "C'è posto per {n} programmi. Rimuovine prima uno.", "Cabem {n} programas. Remova um primeiro.",
        "Er passen {n} programma's in. Verwijder er eerst een.", "Mieści się {n} programów. Najpierw usuń jeden.", "Помещается программ: {n}. Сначала удалите одну.", "Вміщується програм: {n}. Спершу видаліть одну.", "{n} program sığar. Önce birini kaldır.", "登録できるのは {n} 個までです。先に 1 つ外してください。",
        "最多可添加 {n} 个程序，请先移除一个。", "最多可加入 {n} 個程式，請先移除一個。", "프로그램은 {n}개까지입니다. 먼저 하나를 제거하세요.", "المتسع {n} برنامجًا. أزل واحدًا أولًا.", "{n} प्रोग्राम तक की जगह है। पहले एक हटाएँ।"),
    "comp_add": (
        "Add a program …", "Programm hinzufügen …", "Ajouter un programme …", "Añadir programa …", "Aggiungi programma …", "Adicionar programa …", "Programma toevoegen …", "Dodaj program …", "Добавить программу …", "Додати програму …", "Program ekle …", "プログラムを追加 …", "添加程序 …", "加入程式 …", "프로그램 추가 …", "إضافة برنامج …", "प्रोग्राम जोड़ें …"),
    "comp_from_running": (
        "From what is running …", "Aus laufenden wählen …", "Parmi ceux ouverts …", "De los abiertos …", "Da quelli aperti …", "Dos que estão abertos …", "Uit wat nu draait …", "Z działających …", "Из запущенных …", "Із запущених …", "Çalışanlardan seç …", "起動中から選ぶ …", "从运行中选择 …", "從執行中選擇 …", "실행 중에서 선택 …", "من البرامج المفتوحة …", "चल रहे में से चुनें …"),
    "comp_running_title": (
        "What is running right now", "Was gerade läuft", "Ce qui tourne en ce moment", "Lo que está abierto ahora", "Cosa è in esecuzione ora", "O que está aberto agora", "Wat er nu draait", "Co teraz działa", "Что сейчас запущено", "Що зараз запущено", "Şu an çalışanlar", "今動いているもの", "当前正在运行", "目前正在執行", "지금 실행 중인 것", "ما يعمل الآن", "अभी क्या चल रहा है"),
    "comp_running_hint": (
        "Open the program you want, then pick it here. Parts of the system and games are left out.", "Öffne das gewünschte Programm und such es dir hier aus. Teile des Systems und Spiele stehen nicht dabei.", "Ouvre le programme voulu, puis choisis-le ici. Les éléments du système et les jeux sont absents.",
        "Abre el programa que quieras y elígelo aquí. No aparecen ni partes del sistema ni juegos.", "Apri il programma che vuoi e sceglilo qui. Parti di sistema e giochi non compaiono.", "Abra o programa desejado e escolha-o aqui. Partes do sistema e jogos ficam de fora.",
        "Open het programma dat je wilt en kies het hier. Systeemonderdelen en games staan er niet bij.", "Otwórz wybrany program i wskaż go tutaj. Części systemu i gry są pominięte.", "Откройте нужную программу и выберите её здесь. Части системы и игры не показаны.", "Відкрийте потрібну програму й виберіть її тут. Частини системи та ігри не показано.",
        "İstediğin programı aç, sonra burada seç. Sistem parçaları ve oyunlar gösterilmez.", "使いたいプログラムを開いて、ここで選んでください。システムの一部とゲームは表示しません。", "先打开想要的程序，再在这里选择。系统组件和游戏不会列出。", "先開啟想要的程式，再在這裡選擇。系統元件和遊戲不會列出。",
        "원하는 프로그램을 연 뒤 여기서 고르세요. 시스템 구성 요소와 게임은 빠져 있습니다.", "افتح البرنامج الذي تريده ثم اختره هنا. أجزاء النظام والألعاب غير معروضة.", "मनचाहा प्रोग्राम खोलें, फिर यहाँ चुनें। सिस्टम के हिस्से और गेम नहीं दिखते।"),
    "comp_take": (
        "Take this one", "Dieses nehmen", "Prendre celui-ci", "Usar este", "Prendi questo", "Usar este", "Deze nemen", "Weź ten", "Взять эту", "Взяти цю", "Bunu al", "これにする", "就用这个", "就用這個", "이걸로 하기", "اختيار هذا", "इसे लें"),
    "comp_close_now": (
        "Close it now", "Jetzt schließen", "Fermer maintenant", "Cerrar ahora", "Chiudi ora", "Fechar agora", "Nu sluiten", "Zamknij teraz", "Закрыть сейчас", "Закрити зараз", "Şimdi kapat", "今すぐ閉じる", "立即关闭", "立即關閉", "지금 닫기", "إغلاقه الآن", "अभी बंद करें"),
    "comp_try": (
        "Start it now", "Jetzt starten", "Lancer maintenant", "Iniciar ahora", "Avvia ora", "Iniciar agora", "Nu starten", "Uruchom teraz", "Запустить сейчас", "Запустити зараз", "Şimdi başlat", "今すぐ起動", "立即启动", "立即啟動", "지금 시작", "تشغيله الآن", "अभी शुरू करें"),
    "comp_remove_ask": (
        "Take \"{name}\" off this list? The program itself stays on your PC.", "„{name}“ aus dieser Liste nehmen? Das Programm selbst bleibt auf deinem PC.", "Retirer « {name} » de cette liste ? Le programme lui-même reste sur ton PC.", "¿Quitar «{name}» de esta lista? El programa sigue en tu PC.",
        "Togliere \"{name}\" da questo elenco? Il programma resta sul tuo PC.", "Tirar \"{name}\" desta lista? O programa continua no seu PC.", "\"{name}\" van deze lijst halen? Het programma zelf blijft op je pc.", "Usunąć „{name}” z tej listy? Sam program zostaje na komputerze.",
        "Убрать «{name}» из списка? Сама программа останется на ПК.", "Прибрати «{name}» зі списку? Сама програма залишиться на ПК.", "\"{name}\" bu listeden çıkarılsın mı? Program bilgisayarında kalır.", "「{name}」をこの一覧から外しますか？プログラム自体は PC に残ります。",
        "将“{name}”从列表中移除？程序本身仍保留在电脑上。", "將「{name}」從清單中移除？程式本身仍保留在電腦上。", "\"{name}\"을(를) 목록에서 뺄까요? 프로그램 자체는 PC에 남습니다.", "إزالة \"{name}\" من هذه القائمة؟ يبقى البرنامج نفسه على حاسوبك.", "\"{name}\" को इस सूची से हटाएँ? प्रोग्राम ख़ुद आपके PC पर रहेगा।"),
    "comp_for_game": (
        "Start with this game", "Mit diesem Spiel starten", "Lancer avec ce jeu", "Iniciar con este juego", "Avvia con questo gioco", "Iniciar com este jogo", "Starten met deze game", "Uruchamiaj z tą grą", "Запускать с этой игрой", "Запускати з цією грою", "Bu oyunla başlat", "このゲームと一緒に起動", "随此游戏启动", "隨此遊戲啟動", "이 게임과 함께 시작", "التشغيل مع هذه اللعبة", "इस गेम के साथ शुरू करें"),
    "comp_state_running": (
        "running", "läuft", "ouvert", "abierto", "aperto", "aberto", "draait", "działa", "работает", "працює", "çalışıyor", "起動中", "正在运行", "正在執行", "실행 중", "يعمل", "चल रहा है"),
    "comp_state_ready": (
        "ready", "bereit", "prêt", "listo", "pronto", "pronto", "klaar", "gotowy", "готова", "готова", "hazır", "準備完了", "就绪", "就緒", "준비됨", "جاهز", "तैयार"),
    "comp_state_off": (
        "off", "aus", "désactivé", "desactivado", "disattivato", "desligado", "uit", "wyłączony", "выключена", "вимкнена", "kapalı", "オフ", "已关闭", "已關閉", "꺼짐", "متوقف", "बंद"),
    "comp_what_started": (
        "started", "gestartet", "lancé", "iniciado", "avviato", "iniciado", "gestart", "uruchomiono", "запущена", "запущено", "başlatıldı", "起動しました", "已启动", "已啟動", "시작됨", "تم التشغيل", "शुरू हुआ"),
    "comp_what_there": (
        "was running already", "lief schon", "tournait déjà", "ya estaba abierto", "era già aperto", "já estava aberto", "draaide al", "już działał", "уже работала", "уже працювала", "zaten çalışıyordu", "すでに起動していました", "已在运行", "已在執行", "이미 실행 중", "كان يعمل بالفعل", "पहले से चल रहा था"),
    "comp_what_closed": (
        "closed", "geschlossen", "fermé", "cerrado", "chiuso", "fechado", "gesloten", "zamknięto", "закрыта", "закрито", "kapatıldı", "閉じました", "已关闭", "已關閉", "닫힘", "تم الإغلاق", "बंद हुआ"),
    "comp_what_forced": (
        "closed by force", "zwangsweise geschlossen", "fermé de force", "cerrado a la fuerza", "chiuso a forza", "fechado à força", "geforceerd gesloten", "zamknięto siłą", "закрыта принудительно", "закрито примусово", "zorla kapatıldı", "強制終了しました", "已强制关闭", "已強制關閉", "강제로 닫힘", "أُغلق بالقوة", "ज़बरदस्ती बंद हुआ"),
    "comp_what_stays": (
        "did not want to close", "wollte nicht zugehen", "n'a pas voulu se fermer", "no quiso cerrarse", "non ha voluto chiudersi", "não quis fechar", "wilde niet sluiten", "nie chciał się zamknąć", "не захотела закрыться", "не захотіла закритися", "kapanmak istemedi", "閉じられませんでした", "未能关闭", "未能關閉", "닫히지 않음", "لم يقبل الإغلاق", "बंद नहीं हुआ"),
    "comp_what_missing": (
        "file or folder not found", "Datei oder Ordner nicht gefunden", "fichier ou dossier introuvable", "archivo o carpeta no encontrado", "file o cartella non trovato", "arquivo ou pasta não encontrado", "bestand of map niet gevonden", "nie znaleziono pliku lub folderu", "файл или папка не найдены", "файл або теку не знайдено",
        "dosya veya klasör bulunamadı", "ファイルかフォルダーがありません", "找不到文件或文件夹", "找不到檔案或資料夾", "파일이나 폴더 없음", "الملف أو المجلد غير موجود", "फ़ाइल या फ़ोल्डर नहीं मिला"),
    "comp_what_denied": (
        "the system does not allow it", "das System erlaubt es nicht", "le système ne l'autorise pas", "el sistema no lo permite", "il sistema non lo consente", "o sistema não permite", "het systeem staat het niet toe", "system na to nie pozwala", "система не разрешает", "система не дозволяє", "sistem izin vermiyor", "システムが許可しません", "系统不允许", "系統不允許", "시스템이 허용하지 않음", "النظام لا يسمح بذلك", "सिस्टम इजाज़त नहीं देता"),
    "comp_what_admin": (
        "wants administrator rights", "verlangt Administratorrechte", "demande des droits d'administrateur", "pide permisos de administrador", "richiede diritti di amministratore", "pede direitos de administrador", "wil beheerdersrechten", "wymaga uprawnień administratora", "требует прав администратора", "вимагає прав адміністратора",
        "yönetici izni istiyor", "管理者権限が必要です", "需要管理员权限", "需要系統管理員權限", "관리자 권한 필요", "يتطلب صلاحيات المسؤول", "व्यवस्थापक अधिकार चाहिए"),
    "comp_what_args": (
        "the start options have a quotation mark that is never closed", "in den Startoptionen fehlt ein Anführungszeichen", "il manque un guillemet dans les options", "falta una comilla en las opciones", "manca una virgoletta nelle opzioni", "falta uma aspa nas opções", "in de startopties ontbreekt een aanhalingsteken", "w opcjach brakuje cudzysłowu",
        "в параметрах не хватает кавычки", "у параметрах бракує лапки", "seçeneklerde bir tırnak eksik", "起動オプションの引用符が閉じていません", "启动选项缺少引号", "啟動選項缺少引號", "실행 옵션에 따옴표가 빠졌습니다", "علامة اقتباس ناقصة في الخيارات", "विकल्पों में एक उद्धरण चिह्न कम है"),
    "comp_what_broken": (
        "did not start", "ging nicht auf", "n'a pas démarré", "no se inició", "non è partito", "não iniciou", "startte niet", "nie uruchomił się", "не запустилась", "не запустилася", "başlamadı", "起動できませんでした", "未能启动", "未能啟動", "시작하지 못함", "لم يبدأ", "शुरू नहीं हुआ"),
    "comp_on": (
        "Start and close the programs by themselves", "Programme von allein starten und schließen", "Lancer et fermer les programmes automatiquement", "Iniciar y cerrar los programas automáticamente", "Avvia e chiudi i programmi da soli", "Iniciar e fechar os programas sozinho", "Programma's vanzelf starten en sluiten",
        "Uruchamiaj i zamykaj programy automatycznie", "Запускать и закрывать программы автоматически", "Запускати й закривати програми автоматично", "Programları kendiliğinden başlat ve kapat", "プログラムを自動で起動・終了する", "自动启动和关闭程序", "自動啟動和關閉程式", "프로그램을 자동으로 시작하고 닫기", "تشغيل البرامج وإغلاقها تلقائيًا", "प्रोग्राम अपने आप शुरू और बंद करें"),
    "comp_on_hint": (
        "Off: nothing starts any more. What is open right now is still closed after the game.", "Aus: Es startet nichts mehr. Was gerade offen ist, wird nach dem Spiel noch geschlossen.", "Désactivé : plus rien ne démarre. Ce qui est ouvert est encore fermé après le jeu.", "Desactivado: ya no se inicia nada. Lo que está abierto aún se cierra tras el juego.",
        "Disattivato: non parte più nulla. Ciò che è aperto viene ancora chiuso dopo il gioco.", "Desligado: nada mais inicia. O que está aberto ainda é fechado depois do jogo.", "Uit: er start niets meer. Wat nu open is, wordt na de game nog gesloten.", "Wyłączone: nic się już nie uruchamia. To, co jest otwarte, zostanie jeszcze zamknięte po grze.",
        "Выкл.: ничего больше не запускается. Открытое сейчас ещё закроется после игры.", "Вимк.: нічого більше не запускається. Відкрите зараз ще закриється після гри.", "Kapalı: artık hiçbir şey başlamaz. Şu an açık olan, oyundan sonra yine kapatılır.", "オフ: 何も起動しなくなります。今開いているものは、ゲーム後に閉じます。",
        "关闭：不再启动任何程序。已打开的仍会在游戏后关闭。", "關閉：不再啟動任何程式。已開啟的仍會在遊戲後關閉。", "끔: 더는 아무것도 시작하지 않습니다. 지금 열린 것은 게임 뒤에 닫힙니다.", "إيقاف: لن يبدأ شيء بعد الآن. ما هو مفتوح الآن سيُغلق بعد اللعبة.", "बंद: अब कुछ शुरू नहीं होगा। जो अभी खुला है वह गेम के बाद बंद हो जाएगा।"),
    "comp_linger": (
        "Wait after the game (seconds)", "Nach dem Spiel warten (Sekunden)", "Attendre après le jeu (secondes)", "Esperar tras el juego (segundos)", "Attendi dopo il gioco (secondi)", "Esperar depois do jogo (segundos)", "Wachten na de game (seconden)", "Czekaj po grze (sekundy)", "Ждать после игры (секунды)", "Чекати після гри (секунди)",
        "Oyundan sonra bekle (saniye)", "ゲーム後に待つ秒数", "游戏结束后等待（秒）", "遊戲結束後等待（秒）", "게임 뒤 대기(초)", "الانتظار بعد اللعبة (ثوانٍ)", "गेम के बाद रुकें (सेकंड)"),
    "comp_linger_hint": (
        "A game that crashes or starts again within this time does not close the programs.", "Stürzt ein Spiel ab oder startet in dieser Zeit neu, bleiben die Programme offen.", "Si un jeu plante ou redémarre dans ce délai, les programmes restent ouverts.", "Si un juego falla o se reinicia en ese tiempo, los programas siguen abiertos.",
        "Se un gioco va in crash o riparte in questo tempo, i programmi restano aperti.", "Se um jogo travar ou reiniciar nesse tempo, os programas continuam abertos.", "Als een game crasht of binnen deze tijd opnieuw start, blijven de programma's open.", "Jeśli gra się zawiesi lub uruchomi ponownie w tym czasie, programy zostają otwarte.",
        "Если игра вылетит или перезапустится за это время, программы останутся открытыми.", "Якщо гра вилетить або перезапуститься за цей час, програми залишаться відкритими.", "Oyun bu sürede çöker ya da yeniden başlarsa programlar açık kalır.", "この時間内にゲームが落ちて再起動しても、プログラムは開いたままです。",
        "若游戏在此时间内崩溃或重启，程序保持打开。", "若遊戲在此時間內當機或重啟，程式保持開啟。", "이 시간 안에 게임이 튕기거나 다시 시작되면 프로그램은 열려 있습니다.", "إذا تعطلت لعبة أو أُعيد تشغيلها خلال هذا الوقت تبقى البرامج مفتوحة.", "इस समय में गेम क्रैश हो या दोबारा शुरू हो तो प्रोग्राम खुले रहते हैं।"),
    "comp_grace": (
        "Time to close (seconds)", "Zeit zum Schließen (Sekunden)", "Temps pour se fermer (secondes)", "Tiempo para cerrarse (segundos)", "Tempo per chiudersi (secondi)", "Tempo para fechar (segundos)", "Tijd om te sluiten (seconden)", "Czas na zamknięcie (sekundy)", "Время на закрытие (секунды)", "Час на закриття (секунди)",
        "Kapanma süresi (saniye)", "終了を待つ秒数", "关闭等待时间（秒）", "關閉等待時間（秒）", "닫힐 때까지 기다리는 시간(초)", "مهلة الإغلاق (ثوانٍ)", "बंद होने का समय (सेकंड)"),
    "comp_grace_hint": (
        "After that it counts as not closed. By force only where you chose it for the program.", "Danach gilt es als nicht geschlossen. Erzwungen wird nur, wo du es beim Programm so gewählt hast.", "Passé ce délai, il est considéré comme non fermé. La force ne sert que si tu l'as choisi pour ce programme.",
        "Después cuenta como no cerrado. A la fuerza solo donde lo hayas elegido para el programa.", "Dopo vale come non chiuso. A forza solo dove l'hai scelto per il programma.", "Depois conta como não fechado. À força só onde você escolheu isso para o programa.", "Daarna geldt het als niet gesloten. Geforceerd alleen waar je dat bij het programma koos.",
        "Potem uznaje się go za niezamknięty. Siłą tylko tam, gdzie to wybrano dla programu.", "После этого считается незакрытой. Принудительно только там, где вы это выбрали.", "Після цього вважається незакритою. Примусово лише там, де ви це вибрали.", "Sonrasında kapanmamış sayılır. Zorla kapatma yalnızca programda seçtiysen yapılır.",
        "過ぎると「閉じられなかった」扱いです。強制終了は、そう選んだプログラムだけです。", "超时即视为未关闭。只有为该程序选择了强制时才会强制。", "逾時即視為未關閉。只有為該程式選擇了強制時才會強制。", "그 뒤에는 닫히지 않은 것으로 봅니다. 강제 종료는 프로그램에서 그렇게 고른 경우에만 합니다.",
        "بعدها يُعد غير مغلق. الإغلاق بالقوة فقط حيث اخترته للبرنامج.", "उसके बाद इसे बंद न हुआ माना जाता है। ज़बरदस्ती सिर्फ़ वहीं जहाँ आपने प्रोग्राम के लिए चुना हो।"),
    "comp_keep": (
        "Entries in the history (0 = none)", "Einträge im Verlauf (0 = keine)", "Entrées dans l'historique (0 = aucune)", "Entradas en el historial (0 = ninguna)", "Voci nella cronologia (0 = nessuna)", "Itens no histórico (0 = nenhum)", "Regels in de geschiedenis (0 = geen)", "Wpisy w historii (0 = brak)", "Записей в истории (0 = нет)", "Записів в історії (0 = немає)",
        "Geçmişteki kayıtlar (0 = yok)", "履歴の件数（0 = なし）", "历史记录条数（0 = 不保留）", "歷史紀錄筆數（0 = 不保留）", "기록 항목 수(0 = 없음)", "سجلات المحفوظات (0 = بلا)", "इतिहास में प्रविष्टियाँ (0 = कोई नहीं)"),
    "comp_tell_trouble": (
        "Only when something goes wrong", "Nur wenn etwas nicht klappt", "Seulement en cas de problème", "Solo si algo falla", "Solo se qualcosa va storto", "Só quando algo dá errado", "Alleen als er iets misgaat", "Tylko gdy coś się nie uda", "Только если что-то не так", "Лише якщо щось не так", "Yalnızca bir sorun olursa", "問題があったときだけ", "仅在出错时", "僅在出錯時", "문제가 있을 때만", "فقط عند حدوث مشكلة", "सिर्फ़ जब कुछ गड़बड़ हो"),
    "comp_tell_all": (
        "Every start and every end", "Bei jedem Start und Ende", "À chaque lancement et fermeture", "En cada inicio y cierre", "A ogni avvio e chiusura", "A cada início e fechamento", "Bij elke start en elk einde", "Przy każdym starcie i zamknięciu", "При каждом запуске и закрытии", "За кожного запуску й закриття", "Her başlatma ve kapatmada", "起動と終了のたび", "每次启动和关闭", "每次啟動和關閉", "시작하고 닫을 때마다", "عند كل تشغيل وإغلاق", "हर शुरू और बंद होने पर"),
    "comp_never": (
        "Games that never start a program (AppIDs with commas in between)", "Spiele, die nie ein Programm starten (AppIDs, mit Komma getrennt)", "Jeux qui ne lancent jamais de programme (AppID séparés par des virgules)", "Juegos que nunca inician un programa (AppID separados por comas)", "Giochi che non avviano mai un programma (AppID separati da virgole)",
        "Jogos que nunca iniciam um programa (AppIDs separados por vírgulas)", "Games die nooit een programma starten (AppID's met komma's ertussen)", "Gry, które nigdy nie uruchamiają programu (AppID po przecinku)", "Игры, которые не запускают программ (AppID через запятую)", "Ігри, які не запускають програм (AppID через кому)",
        "Hiç program başlatmayan oyunlar (virgülle ayrılmış AppID'ler)", "プログラムを起動しないゲーム（AppID、カンマ区切り）", "从不启动程序的游戏（AppID，以逗号分隔）", "從不啟動程式的遊戲（AppID，以逗號分隔）", "프로그램을 시작하지 않는 게임(AppID, 쉼표로 구분)", "ألعاب لا تشغّل أي برنامج (أرقام AppID مفصولة بفواصل)", "वे गेम जो कभी प्रोग्राम शुरू नहीं करते (AppID, अल्पविराम से अलग)"),
    "ph_companions": (
        "Programs for games on phones", "Programme zu Spielen auf Handys", "Programmes pour les jeux sur les téléphones", "Programas para juegos en móviles", "Programmi per i giochi sui telefoni", "Programas para jogos em celulares", "Programma's bij games op telefoons", "Programy do gier na telefonach", "Программы к играм на телефонах", "Програми до ігор на телефонах",
        "Telefonlarda oyun programları", "スマホでのゲーム用プログラム", "手机上的游戏程序", "手機上的遊戲程式", "휴대폰의 게임용 프로그램", "برامج الألعاب على الهواتف", "फ़ोन पर गेम के प्रोग्राम"),
    "ph_companions_hint": (
        "The phone sees the names of the programs, whether they are open and what happened last, never a file or folder. Phones that may control can switch a program on or off. They can neither add nor start one.",
        "Das Handy sieht die Namen der Programme, ob sie offen sind und was zuletzt passiert ist, nie eine Datei oder einen Ordner. Handys, die steuern dürfen, können ein Programm an- und ausschalten. Hinzufügen oder starten können sie keins.",
        "Le téléphone voit le nom des programmes, s'ils sont ouverts et les derniers événements, jamais un fichier ni un dossier. Un téléphone autorisé à commander peut activer ou désactiver un programme, pas en ajouter ni en lancer.",
        "El móvil ve los nombres de los programas, si están abiertos y lo último que pasó, nunca un archivo o carpeta. Los móviles que pueden controlar activan o desactivan un programa, pero no añaden ni inician ninguno.",
        "Il telefono vede i nomi dei programmi, se sono aperti e cosa è successo, mai un file o una cartella. I telefoni che possono comandare attivano o disattivano un programma, ma non ne aggiungono né avviano.",
        "O celular vê os nomes dos programas, se estão abertos e o que aconteceu, nunca um arquivo ou pasta. Celulares que podem controlar ligam ou desligam um programa, mas não adicionam nem iniciam nenhum.",
        "De telefoon ziet de namen van de programma's, of ze open zijn en wat er laatst gebeurde, nooit een bestand of map. Telefoons die mogen bedienen kunnen een programma aan- of uitzetten, maar niets toevoegen of starten.",
        "Telefon widzi nazwy programów, czy są otwarte i co się ostatnio działo, nigdy pliku ani folderu. Telefony z prawem sterowania mogą program włączyć lub wyłączyć, ale nie dodać ani uruchomić.",
        "Телефон видит названия программ, открыты ли они и что было в последнее время, но никогда файл или папку. Телефоны с правом управления могут включить или выключить программу, но не добавить и не запустить.",
        "Телефон бачить назви програм, чи вони відкриті та що було останнім часом, але ніколи файл чи теку. Телефони з правом керування можуть увімкнути або вимкнути програму, але не додати й не запустити.",
        "Telefon programların adlarını, açık olup olmadıklarını ve son olanları görür, asla dosya ya da klasör görmez. Kontrol izni olan telefonlar bir programı açıp kapatabilir (ayar olarak), ekleyemez ve başlatamaz.",
        "スマホに見えるのはプログラム名、起動中かどうか、最近の出来事だけで、ファイルやフォルダーは見えません。操作を許可したスマホはオン・オフを切り替えられますが、追加や起動はできません。",
        "手机能看到程序名称、是否打开以及最近发生的事，绝不会看到文件或文件夹。可控制的手机能开启或关闭某个程序的自动启动，但不能添加或启动程序。",
        "手機能看到程式名稱、是否開啟以及最近發生的事，絕不會看到檔案或資料夾。可控制的手機能開啟或關閉某個程式的自動啟動，但不能加入或啟動程式。",
        "휴대폰은 프로그램 이름, 열림 여부, 최근 일만 보며 파일이나 폴더는 보지 못합니다. 제어가 허용된 휴대폰은 프로그램을 켜고 끌 수 있지만 추가하거나 시작할 수는 없습니다.",
        "يرى الهاتف أسماء البرامج وهل هي مفتوحة وما حدث مؤخرًا، ولا يرى أبدًا ملفًا أو مجلدًا. الهواتف المسموح لها بالتحكم تفعّل برنامجًا أو توقفه، لكنها لا تضيف ولا تشغّل أي برنامج.",
        "फ़ोन को प्रोग्राम के नाम, वे खुले हैं या नहीं और हाल में क्या हुआ दिखता है, फ़ाइल या फ़ोल्डर कभी नहीं। जिन फ़ोन को नियंत्रण की अनुमति है वे प्रोग्राम को चालू या बंद कर सकते हैं, पर जोड़ या शुरू नहीं कर सकते।"),
    "ph_no_companions": (
        "This phone may not see the programs for your games.", "Dieses Handy darf die Programme zu deinen Spielen nicht sehen.", "Ce téléphone ne peut pas voir les programmes de tes jeux.", "Este móvil no puede ver los programas de tus juegos.", "Questo telefono non può vedere i programmi per i giochi.", "Este celular não pode ver os programas dos seus jogos.",
        "Deze telefoon mag de programma's bij je games niet zien.", "Ten telefon nie może zobaczyć programów do gier.", "Этому телефону нельзя видеть программы к играм.", "Цьому телефону не можна бачити програми до ігор.", "Bu telefon oyun programlarını göremez.", "このスマホはゲーム用プログラムを見られません。",
        "这部手机不能查看游戏程序。", "這支手機不能查看遊戲程式。", "이 휴대폰은 게임용 프로그램을 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية برامج ألعابك.", "इस फ़ोन को गेम के प्रोग्राम देखने की अनुमति नहीं है।"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
