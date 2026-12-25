"""Texts about savegames in the registry and of games that are not from Steam (v4.9.4) in all 17 languages.

One row per text, languages in the order of ``LANGS``; merged into :data:`i18n.TEXTS`.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "svt_show_nonsteam": (
        "Only games not from Steam", "Nur Spiele, die nicht von Steam sind", "Seulement les jeux hors Steam", "Solo juegos que no son de Steam", "Solo giochi non di Steam",
        "Só jogos que não são da Steam", "Alleen spellen die niet van Steam zijn", "Tylko gry spoza Steam", "Только игры не из Steam", "Лише ігри не зі Steam",
        "Yalnızca Steam dışı oyunlar", "Steam 以外のゲームのみ", "仅非 Steam 游戏", "僅非 Steam 遊戲", "Steam 외 게임만", "الألعاب من خارج Steam فقط", "केवल Steam के बाहर के गेम"),
    "nst_tag": (
        "(not from Steam)", "(nicht von Steam)", "(hors Steam)", "(no es de Steam)", "(non di Steam)", "(não é da Steam)", "(niet van Steam)", "(spoza Steam)",
        "(не из Steam)", "(не зі Steam)", "(Steam dışı)", "(Steam 以外)", "(非 Steam)", "(非 Steam)", "(Steam 외)", "(من خارج Steam)", "(Steam के बाहर का)"),
    "nst_group": (
        "Games not from Steam", "Spiele, die nicht von Steam sind", "Jeux hors Steam", "Juegos que no son de Steam", "Giochi non di Steam", "Jogos que não são da Steam",
        "Spellen die niet van Steam zijn", "Gry spoza Steam", "Игры не из Steam", "Ігри не зі Steam", "Steam dışı oyunlar", "Steam 以外のゲーム", "非 Steam 游戏", "非 Steam 遊戲",
        "Steam 외 게임", "ألعاب من خارج Steam", "Steam के बाहर के गेम"),
    "nst_opt_on": (
        "Also look for their saves (recommended)", "Auch deren Spielstände suchen (empfohlen)", "Chercher aussi leurs sauvegardes (recommandé)", "Buscar también sus partidas (recomendado)",
        "Cerca anche i loro salvataggi (consigliato)", "Procurar também os saves deles (recomendado)", "Ook hun savegames zoeken (aanbevolen)", "Szukaj też ich zapisów (zalecane)",
        "Искать и их сохранения (рекомендуется)", "Шукати і їхні збереження (рекомендовано)", "Onların kayıtlarını da ara (önerilir)", "これらのセーブも探す (推奨)", "同时查找它们的存档（推荐）",
        "同時尋找它們的存檔（建議）", "이 게임들의 세이브도 찾기(권장)", "ابحث عن ملفات حفظها أيضًا (موصى به)", "इनके सेव भी खोजें (अनुशंसित)"),
    "nst_opt_shortcuts": (
        "Games you added to Steam yourself", "Spiele, die du selbst in Steam eingetragen hast", "Jeux que vous avez ajoutés vous-même à Steam", "Juegos que has añadido tú a Steam",
        "Giochi che hai aggiunto tu a Steam", "Jogos que você mesmo adicionou à Steam", "Spellen die je zelf aan Steam hebt toegevoegd", "Gry dodane do Steam przez ciebie",
        "Игры, которые вы сами добавили в Steam", "Ігри, які ви самі додали до Steam", "Steam'e kendi eklediğin oyunlar", "自分で Steam に追加したゲーム", "你自己添加到 Steam 的游戏",
        "你自己加入 Steam 的遊戲", "직접 Steam에 추가한 게임", "ألعاب أضفتها بنفسك إلى Steam", "वे गेम जिन्हें आपने खुद Steam में जोड़ा"),
    "nst_opt_hidden": (
        "Also those hidden in Steam", "Auch die in Steam ausgeblendeten", "Aussi ceux masqués dans Steam", "También los ocultos en Steam", "Anche quelli nascosti in Steam", "Também os ocultos na Steam",
        "Ook de in Steam verborgen spellen", "Także ukryte w Steam", "Также скрытые в Steam", "Також приховані в Steam", "Steam'de gizlenenler de", "Steam で非表示のものも含む", "包括在 Steam 中隐藏的",
        "包括在 Steam 中隱藏的", "Steam에서 숨긴 게임도 포함", "بما فيها المخفية في Steam", "Steam में छिपाए गए भी"),
    "nst_opt_unknown": (
        "List them even if no save place is known", "Auch zeigen, wenn kein Speicherort bekannt ist", "Les afficher même si aucun emplacement n'est connu", "Mostrarlos aunque no se conozca dónde guardan",
        "Mostrali anche se il percorso non è noto", "Mostrar mesmo sem local de save conhecido", "Ook tonen als er geen opslagplek bekend is", "Pokazuj też, gdy miejsce zapisu jest nieznane",
        "Показывать, даже если место сохранений неизвестно", "Показувати, навіть якщо місце збережень невідоме", "Kayıt yeri bilinmese de göster", "セーブ場所が不明でも表示する", "即使存档位置未知也列出",
        "即使存檔位置未知也列出", "저장 위치를 몰라도 표시", "اعرضها حتى إن لم يُعرف مكان الحفظ", "सेव की जगह पता न हो तब भी दिखाएँ"),
    "nst_opt_steam_places": (
        "Also check places meant only for the Steam version", "Auch Orte prüfen, die nur für die Steam-Fassung gelten", "Vérifier aussi les emplacements propres à la version Steam",
        "Comprobar también los sitios propios de la versión de Steam", "Controlla anche i percorsi validi solo per la versione Steam", "Verificar também locais só da versão Steam",
        "Ook plekken controleren die alleen voor de Steam-versie gelden", "Sprawdzaj też miejsca tylko dla wersji Steam", "Проверять и места только для версии Steam", "Перевіряти й місця лише для версії Steam",
        "Yalnızca Steam sürümüne ait yerleri de denetle", "Steam 版専用の場所も確認する", "同时检查仅适用于 Steam 版的位置", "同時檢查僅適用於 Steam 版的位置", "Steam 버전 전용 위치도 확인",
        "افحص أيضًا الأماكن الخاصة بنسخة Steam فقط", "केवल Steam संस्करण वाली जगहें भी जाँचें"),
    "nst_match": (
        "Find in the database:", "In der Datenbank finden:", "Trouver dans la base :", "Encontrar en la base de datos:", "Trova nel database:", "Encontrar no banco de dados:", "Vinden in de database:",
        "Znajdź w bazie:", "Искать в базе:", "Шукати в базі:", "Veritabanında bul:", "データベースでの検索方法:", "在数据库中查找方式：", "在資料庫中尋找方式：", "데이터베이스에서 찾기:", "البحث في قاعدة البيانات:", "डेटाबेस में खोजें:"),
    "nst_match_folder": (
        "by name, else by folder (recommended)", "nach Name, sonst nach Ordner (empfohlen)", "par nom, sinon par dossier (recommandé)", "por nombre o, si no, por carpeta (recomendado)",
        "per nome, altrimenti per cartella (consigliato)", "pelo nome, senão pela pasta (recomendado)", "op naam, anders op map (aanbevolen)", "po nazwie, a jeśli nie, po folderze (zalecane)",
        "по названию, иначе по папке (рекомендуется)", "за назвою, інакше за текою (рекомендовано)", "ada göre, yoksa klasöre göre (önerilir)", "名前、なければフォルダー (推奨)", "按名称，否则按文件夹（推荐）",
        "按名稱，否則按資料夾（建議）", "이름으로, 없으면 폴더로(권장)", "بالاسم، وإلا فبالمجلد (موصى به)", "नाम से, नहीं तो फ़ोल्डर से (अनुशंसित)"),
    "nst_match_name": (
        "only by name", "nur nach Name", "seulement par nom", "solo por nombre", "solo per nome", "só pelo nome", "alleen op naam", "tylko po nazwie", "только по названию", "лише за назвою",
        "yalnızca ada göre", "名前のみ", "仅按名称", "僅按名稱", "이름으로만", "بالاسم فقط", "केवल नाम से"),
    "nst_folders": (
        "Folders with other games (separated by ;):", "Ordner mit anderen Spielen (mit ; getrennt):", "Dossiers contenant d'autres jeux (séparés par ;) :", "Carpetas con otros juegos (separadas por ;):",
        "Cartelle con altri giochi (separate da ;):", "Pastas com outros jogos (separadas por ;):", "Mappen met andere spellen (gescheiden door ;):", "Foldery z innymi grami (rozdzielone ;):",
        "Папки с другими играми (через ;):", "Теки з іншими іграми (через ;):", "Diğer oyunların klasörleri (; ile ayrılmış):", "他のゲームのフォルダー (; 区切り):", "其他游戏的文件夹（以 ; 分隔）：",
        "其他遊戲的資料夾（以 ; 分隔）：", "다른 게임이 있는 폴더(;로 구분):", "مجلدات فيها ألعاب أخرى (مفصولة بـ ;):", "अन्य गेम वाले फ़ोल्डर (; से अलग):"),
    "nst_add_folder": (
        "Add folder…", "Ordner hinzufügen …", "Ajouter un dossier…", "Añadir carpeta…", "Aggiungi cartella…", "Adicionar pasta…", "Map toevoegen…", "Dodaj folder…", "Добавить папку…", "Додати теку…",
        "Klasör ekle…", "フォルダーを追加…", "添加文件夹…", "新增資料夾…", "폴더 추가…", "إضافة مجلد…", "फ़ोल्डर जोड़ें…"),
    "nst_add_file": (
        "Add file…", "Datei hinzufügen …", "Ajouter un fichier…", "Añadir archivo…", "Aggiungi file…", "Adicionar arquivo…", "Bestand toevoegen…", "Dodaj plik…", "Добавить файл…", "Додати файл…",
        "Dosya ekle…", "ファイルを追加…", "添加文件…", "新增檔案…", "파일 추가…", "إضافة ملف…", "फ़ाइल जोड़ें…"),
    "nst_own_btn": (
        "Own games…", "Eigene Spiele …", "Mes propres jeux…", "Juegos propios…", "Giochi personali…", "Jogos próprios…", "Eigen spellen…", "Własne gry…", "Свои игры…", "Власні ігри…",
        "Kendi oyunların…", "自分で登録したゲーム…", "自定义游戏…", "自訂遊戲…", "직접 등록한 게임…", "ألعابي الخاصة…", "अपने गेम…"),
    "nst_own_hint": (
        "For games that no list knows: give them a name and pick the folders or files where they save. They are backed up like all others.",
        "Für Spiele, die keine Liste kennt: Gib ihnen einen Namen und wähle die Ordner oder Dateien, in denen sie speichern. Gesichert werden sie wie alle anderen.",
        "Pour les jeux qu'aucune liste ne connaît : donnez-leur un nom et choisissez les dossiers ou fichiers où ils sauvegardent. Ils sont sauvegardés comme tous les autres.",
        "Para juegos que ninguna lista conoce: ponles un nombre y elige las carpetas o archivos donde guardan. Se copian como todos los demás.",
        "Per i giochi che nessuna lista conosce: dai loro un nome e scegli le cartelle o i file in cui salvano. Il backup funziona come per tutti gli altri.",
        "Para jogos que nenhuma lista conhece: dê um nome e escolha as pastas ou arquivos onde eles salvam. O backup funciona como nos outros.",
        "Voor spellen die geen enkele lijst kent: geef ze een naam en kies de mappen of bestanden waarin ze opslaan. Ze worden net als alle andere geback-upt.",
        "Dla gier, których nie zna żadna lista: nadaj nazwę i wskaż foldery lub pliki, w których zapisują. Kopie powstają tak jak dla pozostałych.",
        "Для игр, которых нет ни в одном списке: задайте название и выберите папки или файлы с сохранениями. Копии создаются так же, как для остальных.",
        "Для ігор, яких немає в жодному списку: задайте назву й виберіть теки або файли зі збереженнями. Копії створюються так само, як для решти.",
        "Hiçbir listenin bilmediği oyunlar için: bir ad ver ve kayıt yaptıkları klasörleri ya da dosyaları seç. Diğerleri gibi yedeklenirler.",
        "どのリストにもないゲーム用です。名前を付けて、セーブ先のフォルダーやファイルを選んでください。他のゲームと同じようにバックアップされます。",
        "适用于任何列表都没有的游戏：起个名称，并选择它们存档的文件夹或文件。备份方式与其他游戏相同。", "適用於任何清單都沒有的遊戲：取個名稱，並選擇它們存檔的資料夾或檔案。備份方式與其他遊戲相同。",
        "어떤 목록에도 없는 게임용입니다. 이름을 정하고 저장되는 폴더나 파일을 고르세요. 다른 게임과 똑같이 백업됩니다.", "للألعاب التي لا تعرفها أي قائمة: امنحها اسمًا واختر المجلدات أو الملفات التي تحفظ فيها. تُنسخ احتياطيًا مثل غيرها.",
        "उन गेम के लिए जो किसी सूची में नहीं हैं: नाम दें और वे फ़ोल्डर या फ़ाइलें चुनें जिनमें वे सेव करते हैं। उनका बैकअप बाकी गेम जैसा ही होता है।"),
    "nst_new": (
        "New game…", "Neues Spiel …", "Nouveau jeu…", "Juego nuevo…", "Nuovo gioco…", "Novo jogo…", "Nieuw spel…", "Nowa gra…", "Новая игра…", "Нова гра…", "Yeni oyun…", "新しいゲーム…", "新建游戏…", "新增遊戲…",
        "새 게임…", "لعبة جديدة…", "नया गेम…"),
    "nst_edit": (
        "Edit…", "Ändern …", "Modifier…", "Editar…", "Modifica…", "Editar…", "Bewerken…", "Edytuj…", "Изменить…", "Змінити…", "Düzenle…", "編集…", "编辑…", "編輯…", "편집…", "تعديل…", "संपादित करें…"),
    "nst_remove": (
        "Remove from the list", "Aus der Liste nehmen", "Retirer de la liste", "Quitar de la lista", "Togli dalla lista", "Tirar da lista", "Uit de lijst halen", "Usuń z listy", "Убрать из списка", "Прибрати зі списку",
        "Listeden çıkar", "リストから外す", "从列表中移除", "從清單中移除", "목록에서 빼기", "إزالة من القائمة", "सूची से हटाएँ"),
    "nst_remove_ask": (
        "Remove {name} from the list? The saves and their backups stay where they are.", "{name} aus der Liste nehmen? Spielstände und Sicherungen bleiben, wo sie sind.",
        "Retirer {name} de la liste ? Les sauvegardes et leurs copies restent en place.", "¿Quitar {name} de la lista? Las partidas y sus copias se quedan donde están.",
        "Togliere {name} dalla lista? I salvataggi e i backup restano dove sono.", "Tirar {name} da lista? Os saves e os backups ficam onde estão.",
        "{name} uit de lijst halen? De savegames en back-ups blijven staan.", "Usunąć {name} z listy? Zapisy i kopie zostają na miejscu.", "Убрать {name} из списка? Сохранения и копии останутся на месте.",
        "Прибрати {name} зі списку? Збереження й копії залишаться на місці.", "{name} listeden çıkarılsın mı? Kayıtlar ve yedekler yerinde kalır.", "{name} をリストから外しますか？セーブとバックアップはそのまま残ります。",
        "要从列表中移除 {name} 吗？存档和备份会保留在原处。", "要從清單中移除 {name} 嗎？存檔和備份會保留在原處。", "{name}을(를) 목록에서 뺄까요? 세이브와 백업은 그대로 남습니다.", "هل تريد إزالة {name} من القائمة؟ تبقى ملفات الحفظ ونسخها في مكانها.",
        "{name} को सूची से हटाएँ? सेव और बैकअप अपनी जगह बने रहेंगे।"),
    "nst_places_btn": (
        "Set save folders…", "Speicherorte festlegen …", "Définir les dossiers de sauvegarde…", "Indicar carpetas de partidas…", "Imposta cartelle dei salvataggi…", "Definir pastas de save…", "Opslagmappen instellen…",
        "Ustaw foldery zapisów…", "Указать папки сохранений…", "Вказати теки збережень…", "Kayıt klasörlerini belirle…", "セーブ場所を指定…", "设置存档文件夹…", "設定存檔資料夾…", "저장 폴더 지정…", "تحديد مجلدات الحفظ…",
        "सेव फ़ोल्डर तय करें…"),
    "nst_name": (
        "Name of the game:", "Name des Spiels:", "Nom du jeu :", "Nombre del juego:", "Nome del gioco:", "Nome do jogo:", "Naam van het spel:", "Nazwa gry:", "Название игры:", "Назва гри:", "Oyunun adı:", "ゲーム名:", "游戏名称：",
        "遊戲名稱：", "게임 이름:", "اسم اللعبة:", "गेम का नाम:"),
    "nst_title": (
        "Name in the database, if different:", "Name in der Datenbank, falls anders:", "Nom dans la base, s'il est différent :", "Nombre en la base de datos, si es distinto:", "Nome nel database, se diverso:",
        "Nome no banco de dados, se for outro:", "Naam in de database, indien anders:", "Nazwa w bazie, jeśli inna:", "Название в базе, если другое:", "Назва в базі, якщо інша:", "Farklıysa veritabanındaki adı:",
        "データベースでの名前 (異なる場合):", "数据库中的名称（如不同）：", "資料庫中的名稱（如不同）：", "데이터베이스의 이름(다를 경우):", "الاسم في قاعدة البيانات إن اختلف:", "डेटाबेस में नाम, यदि अलग हो:"),
    "nst_install": (
        "Install folder (optional):", "Installationsordner (freiwillig):", "Dossier d'installation (facultatif) :", "Carpeta de instalación (opcional):", "Cartella di installazione (facoltativa):",
        "Pasta de instalação (opcional):", "Installatiemap (optioneel):", "Folder instalacji (opcjonalnie):", "Папка установки (необязательно):", "Тека встановлення (необов'язково):", "Kurulum klasörü (isteğe bağlı):",
        "インストール先 (任意):", "安装文件夹（可选）：", "安裝資料夾（選填）：", "설치 폴더(선택):", "مجلد التثبيت (اختياري):", "इंस्टॉल फ़ोल्डर (वैकल्पिक):"),
    "nst_paths": (
        "Save folders and files, one per line:", "Ordner und Dateien mit Spielständen, je Zeile einer:", "Dossiers et fichiers de sauvegarde, un par ligne :", "Carpetas y archivos de partidas, uno por línea:",
        "Cartelle e file dei salvataggi, uno per riga:", "Pastas e arquivos de save, um por linha:", "Mappen en bestanden met savegames, één per regel:", "Foldery i pliki zapisów, po jednym w wierszu:",
        "Папки и файлы сохранений, по одному в строке:", "Теки й файли збережень, по одному в рядку:", "Kayıt klasörleri ve dosyaları, her satıra bir tane:", "セーブのフォルダーとファイル (1 行に 1 つ):", "存档文件夹和文件，每行一个：",
        "存檔資料夾和檔案，每行一個：", "저장 폴더와 파일(한 줄에 하나):", "مجلدات وملفات الحفظ، واحد في كل سطر:", "सेव फ़ोल्डर और फ़ाइलें, हर पंक्ति में एक:"),
    "nst_database": (
        "Also look in the Ludusavi database", "Auch in der Ludusavi-Datenbank nachsehen", "Chercher aussi dans la base Ludusavi", "Buscar también en la base de datos Ludusavi", "Cerca anche nel database Ludusavi",
        "Procurar também no banco de dados Ludusavi", "Ook in de Ludusavi-database zoeken", "Szukaj też w bazie Ludusavi", "Искать и в базе Ludusavi", "Шукати й у базі Ludusavi", "Ludusavi veritabanına da bak",
        "Ludusavi データベースも調べる", "同时在 Ludusavi 数据库中查找", "同時在 Ludusavi 資料庫中尋找", "Ludusavi 데이터베이스도 찾기", "ابحث أيضًا في قاعدة بيانات Ludusavi", "Ludusavi डेटाबेस में भी देखें"),
    "nst_need_name": (
        "The game needs a name.", "Das Spiel braucht einen Namen.", "Le jeu a besoin d'un nom.", "El juego necesita un nombre.", "Il gioco ha bisogno di un nome.", "O jogo precisa de um nome.", "Het spel heeft een naam nodig.",
        "Gra potrzebuje nazwy.", "Игре нужно название.", "Грі потрібна назва.", "Oyunun bir adı olmalı.", "ゲーム名を入力してください。", "游戏需要一个名称。", "遊戲需要一個名稱。", "게임 이름이 필요합니다.", "تحتاج اللعبة إلى اسم.", "गेम का नाम ज़रूरी है।"),
    "nst_unreadable": (
        "Could not be read: {detail}", "Nicht lesbar: {detail}", "Illisible : {detail}", "No se pudo leer: {detail}", "Impossibile leggere: {detail}", "Não foi possível ler: {detail}", "Kon niet worden gelezen: {detail}",
        "Nie można odczytać: {detail}", "Не удалось прочитать: {detail}", "Не вдалося прочитати: {detail}", "Okunamadı: {detail}", "読み取れません: {detail}", "无法读取：{detail}", "無法讀取：{detail}", "읽을 수 없음: {detail}",
        "تعذرت القراءة: {detail}", "पढ़ा नहीं जा सका: {detail}"),
    "nst_too_broad": (
        "Not used, because this is not the folder of a single game: {detail}", "Nicht verwendet, weil das kein Ordner eines einzelnen Spiels ist: {detail}", "Non utilisé, car ce n'est pas le dossier d'un seul jeu : {detail}",
        "No se usa porque no es la carpeta de un solo juego: {detail}", "Non usata, perché non è la cartella di un solo gioco: {detail}", "Não usada, porque não é a pasta de um único jogo: {detail}",
        "Niet gebruikt, want dit is geen map van één spel: {detail}", "Pominięto, bo to nie jest folder jednej gry: {detail}", "Не используется: это не папка одной игры: {detail}", "Не використано: це не тека однієї гри: {detail}",
        "Tek bir oyunun klasörü olmadığı için kullanılmadı: {detail}", "1 つのゲームのフォルダーではないため使いません: {detail}", "未使用，因为这不是单个游戏的文件夹：{detail}", "未使用，因為這不是單一遊戲的資料夾：{detail}",
        "한 게임의 폴더가 아니어서 사용하지 않음: {detail}", "لم يُستخدم لأنه ليس مجلد لعبة واحدة: {detail}", "इस्तेमाल नहीं किया, क्योंकि यह किसी एक गेम का फ़ोल्डर नहीं है: {detail}"),
    "reg_group": (
        "Windows registry", "Windows-Registry", "Registre Windows", "Registro de Windows", "Registro di Windows", "Registro do Windows", "Windows-register", "Rejestr systemu Windows", "Реестр Windows", "Реєстр Windows",
        "Windows kayıt defteri", "Windows レジストリ", "Windows 注册表", "Windows 登錄檔", "Windows 레지스트리", "سجل Windows", "Windows रजिस्ट्री"),
    "reg_opt_machine": (
        "Also keys for all users of the PC (restoring them needs administrator rights)", "Auch Schlüssel für alle Nutzer des PCs (Zurückholen braucht Administratorrechte)",
        "Aussi les clés communes à tous les utilisateurs (les restaurer exige les droits d'administrateur)", "También claves de todos los usuarios del PC (restaurarlas requiere permisos de administrador)",
        "Anche chiavi per tutti gli utenti del PC (il ripristino richiede diritti di amministratore)", "Também chaves de todos os usuários do PC (restaurar exige direitos de administrador)",
        "Ook sleutels voor alle gebruikers van de pc (terugzetten vereist beheerdersrechten)", "Także klucze dla wszystkich użytkowników (przywracanie wymaga uprawnień administratora)",
        "Также ключи для всех пользователей ПК (восстановление требует прав администратора)", "Також ключі для всіх користувачів ПК (відновлення потребує прав адміністратора)",
        "PC'deki tüm kullanıcıların anahtarları da (geri yükleme yönetici hakkı ister)", "全ユーザー共通のキーも含む (復元には管理者権限が必要)", "包括适用于所有用户的键（恢复需要管理员权限）", "包括適用於所有使用者的機碼（還原需要系統管理員權限）",
        "모든 사용자용 키도 포함(복원에는 관리자 권한 필요)", "أيضًا المفاتيح الخاصة بكل مستخدمي الحاسوب (استعادتها تتطلب صلاحيات المسؤول)", "PC के सभी उपयोगकर्ताओं की कुंजियाँ भी (वापस लाने के लिए एडमिन अधिकार चाहिए)"),
    "reg_mode": (
        "When restoring:", "Beim Zurückholen:", "Lors de la restauration :", "Al restaurar:", "Durante il ripristino:", "Ao restaurar:", "Bij het terugzetten:", "Przy przywracaniu:", "При восстановлении:", "Під час відновлення:",
        "Geri yüklerken:", "復元時:", "恢复时：", "還原時：", "복원할 때:", "عند الاستعادة:", "वापस लाते समय:"),
    "reg_mode_merge": (
        "keep values added later (recommended)", "später dazugekommene Werte behalten (empfohlen)", "garder les valeurs ajoutées depuis (recommandé)", "conservar valores añadidos después (recomendado)",
        "mantieni i valori aggiunti dopo (consigliato)", "manter valores adicionados depois (recomendado)", "later toegevoegde waarden houden (aanbevolen)", "zachowaj wartości dodane później (zalecane)",
        "сохранить добавленные позже значения (рекомендуется)", "зберегти додані пізніше значення (рекомендовано)", "sonradan eklenen değerleri koru (önerilir)", "後から増えた値を残す (推奨)", "保留之后新增的值（推荐）", "保留之後新增的值（建議）",
        "나중에 추가된 값 유지(권장)", "الإبقاء على القيم المضافة لاحقًا (موصى به)", "बाद में जुड़े मान रखें (अनुशंसित)"),
    "reg_mode_exact": (
        "exactly as in the backup, remove later values", "genau wie in der Sicherung, spätere Werte entfernen", "exactement comme la copie, retirer les valeurs ultérieures", "exactamente como en la copia, quitar valores posteriores",
        "esattamente come nel backup, togli i valori successivi", "exatamente como no backup, remover valores posteriores", "precies zoals in de back-up, latere waarden verwijderen", "dokładnie jak w kopii, usuń późniejsze wartości",
        "точно как в копии, удалить более поздние значения", "точно як у копії, видалити пізніші значення", "tam yedekteki gibi, sonraki değerleri sil", "バックアップと完全に同じにし、後の値を削除", "与备份完全一致，删除之后的值",
        "與備份完全一致，刪除之後的值", "백업과 똑같이, 이후 값 삭제", "تمامًا كما في النسخة، مع حذف القيم اللاحقة", "ठीक बैकअप जैसा, बाद के मान हटाएँ"),
    "reg_max_kb": (
        "Safety brake – at most KB per game:", "Sicherheitsbremse – höchstens KB pro Spiel:", "Frein de sécurité – au plus Ko par jeu :", "Freno de seguridad: máximo de KB por juego:", "Freno di sicurezza – massimo KB per gioco:",
        "Trava de segurança – no máximo KB por jogo:", "Veiligheidsrem – hooguit KB per spel:", "Hamulec bezpieczeństwa – najwyżej KB na grę:", "Предохранитель – не более КБ на игру:", "Запобіжник – не більше КБ на гру:",
        "Güvenlik freni – oyun başına en çok KB:", "安全ブレーキ – 1 ゲームの最大 KB:", "安全限制 – 每个游戏最多 KB：", "安全限制 – 每個遊戲最多 KB：", "안전 제한 – 게임당 최대 KB:", "حد الأمان – أقصى KB لكل لعبة:", "सुरक्षा सीमा – प्रति गेम अधिकतम KB:"),
    "reg_restored": (
        "{n} registry keys written back.", "{n} Registry-Schlüssel zurückgeschrieben.", "{n} clés de registre restaurées.", "{n} claves del registro restauradas.", "{n} chiavi di registro ripristinate.",
        "{n} chaves do registro restauradas.", "{n} registersleutels teruggezet.", "Przywrócono klucze rejestru: {n}.", "Восстановлено ключей реестра: {n}.", "Відновлено ключів реєстру: {n}.", "{n} kayıt defteri anahtarı geri yazıldı.",
        "レジストリ キー {n} 個を書き戻しました。", "已写回 {n} 个注册表键。", "已寫回 {n} 個登錄機碼。", "레지스트리 키 {n}개를 되돌렸습니다.", "أُعيدت كتابة {n} من مفاتيح السجل.", "{n} रजिस्ट्री कुंजियाँ वापस लिखी गईं।"),
    "reg_left": (
        "{n} registry keys left alone, because the database does not give them to this game here (e.g. {detail}).", "{n} Registry-Schlüssel nicht angefasst, weil die Datenbank sie diesem Spiel hier nicht zuordnet (z. B. {detail}).",
        "{n} clés de registre laissées telles quelles, car la base ne les attribue pas à ce jeu ici (p. ex. {detail}).", "{n} claves del registro sin tocar, porque la base de datos no las asigna aquí a este juego (p. ej. {detail}).",
        "{n} chiavi di registro non toccate, perché il database qui non le assegna a questo gioco (ad es. {detail}).", "{n} chaves do registro não alteradas, porque o banco de dados não as atribui a este jogo aqui (ex.: {detail}).",
        "{n} registersleutels ongemoeid gelaten, omdat de database ze hier niet aan dit spel toewijst (bijv. {detail}).", "Nie ruszono kluczy rejestru: {n}, bo baza nie przypisuje ich tutaj do tej gry (np. {detail}).",
        "Не тронуто ключей реестра: {n}, база не относит их здесь к этой игре (например, {detail}).", "Не змінено ключів реєстру: {n}, база не відносить їх тут до цієї гри (наприклад, {detail}).",
        "{n} kayıt defteri anahtarına dokunulmadı, çünkü veritabanı onları burada bu oyuna vermiyor (ör. {detail}).", "レジストリ キー {n} 個は変更していません。データベースがここではこのゲームのものとしていないためです (例: {detail})。",
        "未改动 {n} 个注册表键，因为数据库在此未将其归于该游戏（例如 {detail}）。", "未更動 {n} 個登錄機碼，因為資料庫在此未將其歸於該遊戲（例如 {detail}）。", "레지스트리 키 {n}개는 데이터베이스가 여기서 이 게임의 것으로 보지 않아 건드리지 않았습니다(예: {detail}).",
        "لم تُمس {n} من مفاتيح السجل لأن قاعدة البيانات لا تنسبها هنا إلى هذه اللعبة (مثل {detail}).", "{n} रजिस्ट्री कुंजियाँ नहीं छुई गईं, क्योंकि डेटाबेस यहाँ उन्हें इस गेम की नहीं मानता (जैसे {detail})।"),
    "reg_failed": (
        "{n} registry keys could not be written: {detail}", "{n} Registry-Schlüssel ließen sich nicht schreiben: {detail}", "{n} clés de registre n'ont pas pu être écrites : {detail}", "No se pudieron escribir {n} claves del registro: {detail}",
        "Impossibile scrivere {n} chiavi di registro: {detail}", "Não foi possível gravar {n} chaves do registro: {detail}", "{n} registersleutels konden niet worden geschreven: {detail}", "Nie udało się zapisać kluczy rejestru: {n}. {detail}",
        "Не удалось записать ключей реестра: {n}. {detail}", "Не вдалося записати ключів реєстру: {n}. {detail}", "{n} kayıt defteri anahtarı yazılamadı: {detail}", "レジストリ キー {n} 個を書き込めませんでした: {detail}", "{n} 个注册表键无法写入：{detail}",
        "{n} 個登錄機碼無法寫入：{detail}", "레지스트리 키 {n}개를 쓸 수 없었습니다: {detail}", "تعذرت كتابة {n} من مفاتيح السجل: {detail}", "{n} रजिस्ट्री कुंजियाँ लिखी नहीं जा सकीं: {detail}"),
    "reg_confirm": (
        "These registry keys of the game are written back too:", "Auch diese Registry-Schlüssel des Spiels werden zurückgeschrieben:", "Ces clés de registre du jeu sont aussi restaurées :", "También se restauran estas claves del registro del juego:",
        "Vengono ripristinate anche queste chiavi di registro del gioco:", "Estas chaves do registro do jogo também são restauradas:", "Ook deze registersleutels van het spel worden teruggezet:", "Przywrócone zostaną też te klucze rejestru gry:",
        "Будут восстановлены и эти ключи реестра игры:", "Буде відновлено й ці ключі реєстру гри:", "Oyunun şu kayıt defteri anahtarları da geri yazılır:", "ゲームの次のレジストリ キーも書き戻します:", "该游戏的以下注册表键也会写回：", "該遊戲的以下登錄機碼也會寫回：",
        "게임의 다음 레지스트리 키도 되돌립니다:", "ستُعاد أيضًا كتابة مفاتيح السجل التالية للعبة:", "गेम की ये रजिस्ट्री कुंजियाँ भी वापस लिखी जाएँगी:"),
    "reg_confirm_exact": (
        "Values added there since the backup are removed.", "Werte, die dort seit der Sicherung dazugekommen sind, werden entfernt.", "Les valeurs ajoutées depuis la copie y sont supprimées.", "Se quitan los valores añadidos allí desde la copia.",
        "I valori aggiunti lì dopo il backup vengono rimossi.", "Os valores adicionados ali desde o backup são removidos.", "Waarden die daar sinds de back-up zijn bijgekomen, worden verwijderd.", "Wartości dodane tam po utworzeniu kopii zostaną usunięte.",
        "Значения, появившиеся там после копии, будут удалены.", "Значення, що з'явилися там після копії, буде видалено.", "Yedekten sonra oraya eklenen değerler silinir.", "バックアップ後にそこへ追加された値は削除されます。", "备份之后在那里新增的值会被删除。", "備份之後在那裡新增的值會被刪除。",
        "백업 이후 그곳에 추가된 값은 삭제됩니다.", "تُحذف القيم التي أُضيفت هناك بعد النسخة.", "बैकअप के बाद वहाँ जुड़े मान हटा दिए जाएँगे।"),
    "save_missed": (
        "Backup of {name} is not complete, {n} parts could not be read: {detail}", "Sicherung von {name} ist nicht vollständig, {n} Teile waren nicht lesbar: {detail}", "La copie de {name} est incomplète, {n} éléments illisibles : {detail}",
        "La copia de {name} no está completa, no se pudieron leer {n} partes: {detail}", "Il backup di {name} non è completo, {n} parti non leggibili: {detail}", "O backup de {name} não está completo, {n} partes não puderam ser lidas: {detail}",
        "Back-up van {name} is niet volledig, {n} delen waren onleesbaar: {detail}", "Kopia {name} jest niepełna, nie odczytano części: {n}. {detail}", "Копия {name} неполная, не прочитано частей: {n}. {detail}",
        "Копія {name} неповна, не прочитано частин: {n}. {detail}", "{name} yedeği eksik, {n} parça okunamadı: {detail}", "{name} のバックアップは不完全です。{n} 個を読み取れませんでした: {detail}", "{name} 的备份不完整，有 {n} 个部分无法读取：{detail}",
        "{name} 的備份不完整，有 {n} 個部分無法讀取：{detail}", "{name} 백업이 완전하지 않습니다. {n}개를 읽지 못했습니다: {detail}", "نسخة {name} غير مكتملة، تعذرت قراءة {n} من الأجزاء: {detail}", "{name} का बैकअप अधूरा है, {n} हिस्से पढ़े नहीं जा सके: {detail}"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
