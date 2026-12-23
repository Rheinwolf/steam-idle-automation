"""Texts of the playlists and "paid games only" (v4.5.1) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The Flutter app uses the same wording
(German text = key); ``packaging/playlists_l10n.py`` writes its tables from this file.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "pl_title": (
        "Playlists", "Playlists", "Playlists", "Listas de juegos", "Playlist", "Playlists", "Playlists", "Playlisty", "Плейлисты", "Плейлисти",
        "Oynatma listeleri", "プレイリスト", "播放列表", "播放清單", "플레이리스트", "قوائم التشغيل", "प्लेलिस्ट"),
    "pl_what": (
        "What runs:", "Was läuft:", "Ce qui tourne :", "Qué se ejecuta:", "Cosa gira:", "O que roda:", "Wat draait:", "Co działa:", "Что запускать:",
        "Що запускати:", "Ne çalışsın:", "実行する対象:", "运行内容：", "執行內容：", "실행 대상:", "ما الذي يعمل:", "क्या चलेगा:"),
    "pl_library": (
        "Whole library", "Ganze Bibliothek", "Toute la bibliothèque", "Toda la biblioteca", "Tutta la libreria", "Biblioteca inteira",
        "Hele bibliotheek", "Cała biblioteka", "Вся библиотека", "Уся бібліотека", "Tüm kütüphane", "ライブラリ全体", "整个库", "整個收藏庫", "전체 라이브러리",
        "المكتبة كلها", "पूरी लाइब्रेरी"),
    "pl_paid": (
        "Paid games only", "Nur bezahlte Spiele", "Jeux payants uniquement", "Solo juegos de pago", "Solo giochi a pagamento", "Só jogos pagos",
        "Alleen betaalde games", "Tylko płatne gry", "Только платные игры", "Лише платні ігри", "Yalnızca ücretli oyunlar", "有料ゲームのみ", "仅付费游戏",
        "僅付費遊戲", "유료 게임만", "الألعاب المدفوعة فقط", "केवल पेड गेम"),
    "pl_manage": (
        "Edit playlists …", "Playlists bearbeiten …", "Modifier les playlists …", "Editar listas …", "Modifica playlist …", "Editar playlists …",
        "Playlists bewerken …", "Edytuj playlisty …", "Изменить плейлисты …", "Змінити плейлисти …", "Listeleri düzenle …", "プレイリストを編集…", "编辑播放列表…",
        "編輯播放清單…", "플레이리스트 편집…", "تعديل القوائم …", "प्लेलिस्ट बदलें …"),
    "pl_hint": (
        "A playlist holds up to 32 favourites. One button starts them, and they run until you stop them. Steam counts no more than 32 games at once.",
        "In eine Playlist passen bis zu 32 Lieblingsspiele. Ein Knopf startet sie, und sie laufen, bis du sie stoppst. Mehr als 32 Spiele gleichzeitig zählt Steam nicht.",
        "Une playlist contient jusqu'à 32 jeux préférés. Un bouton les lance et ils tournent jusqu'à ce que vous les arrêtiez. Steam ne compte pas plus de 32 jeux à la fois.",
        "Una lista admite hasta 32 juegos favoritos. Un botón los inicia y funcionan hasta que los detengas. Steam no cuenta más de 32 juegos a la vez.",
        "Una playlist contiene fino a 32 giochi preferiti. Un pulsante li avvia e girano finché non li fermi. Steam non conta più di 32 giochi insieme.",
        "Uma playlist comporta até 32 jogos favoritos. Um botão os inicia e eles rodam até você parar. A Steam não conta mais de 32 jogos ao mesmo tempo.",
        "In een playlist passen tot 32 favoriete games. Eén knop start ze en ze draaien tot je ze stopt. Steam telt niet meer dan 32 games tegelijk.",
        "Playlista mieści do 32 ulubionych gier. Jeden przycisk je uruchamia i działają, dopóki ich nie zatrzymasz. Steam nie liczy więcej niż 32 gier naraz.",
        "В плейлист помещается до 32 любимых игр. Одна кнопка запускает их, и они работают, пока вы их не остановите. Steam не считает больше 32 игр одновременно.",
        "У плейлист вміщується до 32 улюблених ігор. Одна кнопка запускає їх, і вони працюють, доки ви їх не зупините. Steam не рахує більше 32 ігор одночасно.",
        "Bir listeye en fazla 32 favori oyun sığar. Tek düğme hepsini başlatır ve siz durdurana kadar çalışırlar. Steam aynı anda 32 oyundan fazlasını saymaz.",
        "プレイリストにはお気に入りを32本まで入れられます。ボタン1つで開始し、停止するまで動き続けます。Steamが同時に数えるのは32本までです。",
        "一个播放列表最多容纳 32 款最爱的游戏。一键启动，一直运行到您停止为止。Steam 同时最多只计算 32 款游戏。",
        "一個播放清單最多容納 32 款最愛的遊戲。一鍵啟動，一直執行到您停止為止。Steam 同時最多只計算 32 款遊戲。",
        "플레이리스트에는 좋아하는 게임을 최대 32개까지 담을 수 있습니다. 버튼 하나로 시작되고 중지할 때까지 실행됩니다. Steam은 동시에 32개까지만 계산합니다.",
        "تتسع القائمة لما يصل إلى 32 لعبة مفضلة. زر واحد يشغّلها وتبقى تعمل حتى توقفها. لا يحتسب Steam أكثر من 32 لعبة في الوقت نفسه.",
        "एक प्लेलिस्ट में 32 तक पसंदीदा गेम आते हैं। एक बटन उन्हें शुरू करता है और वे आपके रोकने तक चलते हैं। Steam एक साथ 32 से ज़्यादा गेम नहीं गिनता।"),
    "pl_empty": (
        "No playlist yet. Create the first one with “New”.", "Noch keine Playlist da. Lege mit „Neu“ die erste an.", "Pas encore de playlist. Créez la première avec « Nouveau ».",
        "Aún no hay ninguna lista. Crea la primera con «Nueva».", "Ancora nessuna playlist. Crea la prima con «Nuova».", "Ainda não há playlist. Crie a primeira com “Nova”.",
        "Nog geen playlist. Maak de eerste met ‘Nieuw’.", "Nie ma jeszcze playlisty. Utwórz pierwszą przyciskiem „Nowa”.", "Плейлистов пока нет. Создайте первый кнопкой «Новый».",
        "Плейлистів ще немає. Створіть перший кнопкою «Новий».", "Henüz liste yok. İlkini “Yeni” ile oluşturun.", "プレイリストはまだありません。「新規」で作成してください。",
        "还没有播放列表。点击“新建”创建第一个。", "還沒有播放清單。點選「新增」建立第一個。", "아직 플레이리스트가 없습니다. “새로 만들기”로 첫 목록을 만드세요.",
        "لا توجد قائمة بعد. أنشئ الأولى عبر «جديدة».", "अभी कोई प्लेलिस्ट नहीं है। “नई” से पहली बनाएँ।"),
    "pl_new": (
        "New", "Neu", "Nouveau", "Nueva", "Nuova", "Nova", "Nieuw", "Nowa", "Новый", "Новий", "Yeni", "新規", "新建", "新增", "새로 만들기", "جديدة", "नई"),
    "pl_new_name": (
        "Favourites", "Lieblingsspiele", "Favoris", "Favoritos", "Preferiti", "Favoritos", "Favorieten", "Ulubione", "Любимые игры", "Улюблені ігри",
        "Favoriler", "お気に入り", "最爱", "最愛", "즐겨찾기", "المفضلة", "पसंदीदा"),
    "pl_name_ask": (
        "Name of the playlist:", "Name der Playlist:", "Nom de la playlist :", "Nombre de la lista:", "Nome della playlist:", "Nome da playlist:",
        "Naam van de playlist:", "Nazwa playlisty:", "Название плейлиста:", "Назва плейлиста:", "Listenin adı:", "プレイリスト名:", "播放列表名称：", "播放清單名稱：",
        "플레이리스트 이름:", "اسم القائمة:", "प्लेलिस्ट का नाम:"),
    "pl_rename": (
        "Rename", "Umbenennen", "Renommer", "Renombrar", "Rinomina", "Renomear", "Hernoemen", "Zmień nazwę", "Переименовать", "Перейменувати", "Yeniden adlandır",
        "名前を変更", "重命名", "重新命名", "이름 변경", "إعادة تسمية", "नाम बदलें"),
    "pl_copy": (
        "Duplicate", "Duplizieren", "Dupliquer", "Duplicar", "Duplica", "Duplicar", "Dupliceren", "Duplikuj", "Дублировать", "Дублювати", "Çoğalt", "複製", "复制",
        "複製", "복제", "تكرار", "डुप्लिकेट"),
    "pl_delete": (
        "Delete", "Löschen", "Supprimer", "Eliminar", "Elimina", "Excluir", "Verwijderen", "Usuń", "Удалить", "Видалити", "Sil", "削除", "删除", "刪除", "삭제", "حذف", "हटाएँ"),
    "pl_delete_ask": (
        "Delete the playlist “{name}”? Your games stay untouched.", "Playlist „{name}“ löschen? Deinen Spielen passiert dabei nichts.",
        "Supprimer la playlist « {name} » ? Vos jeux ne sont pas touchés.", "¿Eliminar la lista «{name}»? Tus juegos no se tocan.",
        "Eliminare la playlist «{name}»? I tuoi giochi restano intatti.", "Excluir a playlist “{name}”? Seus jogos não são afetados.",
        "Playlist ‘{name}’ verwijderen? Je games blijven ongemoeid.", "Usunąć playlistę „{name}”? Twoje gry pozostaną nietknięte.",
        "Удалить плейлист «{name}»? Ваши игры не пострадают.", "Видалити плейлист «{name}»? Ваші ігри не постраждають.",
        "“{name}” listesi silinsin mi? Oyunlarınıza dokunulmaz.", "プレイリスト「{name}」を削除しますか？ゲームには影響しません。", "删除播放列表“{name}”？您的游戏不受影响。",
        "刪除播放清單「{name}」？您的遊戲不受影響。", "플레이리스트 “{name}”을(를) 삭제할까요? 게임에는 영향이 없습니다.", "حذف القائمة «{name}»؟ لن تتأثر ألعابك.",
        "प्लेलिस्ट “{name}” हटाएँ? आपके गेम पर कोई असर नहीं होगा।"),
    "pl_delete_running": (
        "It is running right now and will be stopped.", "Sie läuft gerade und wird dabei gestoppt.", "Elle tourne en ce moment et sera arrêtée.",
        "Está en marcha y se detendrá.", "È in esecuzione e verrà fermata.", "Ela está rodando agora e será parada.", "Hij draait nu en wordt gestopt.",
        "Właśnie działa i zostanie zatrzymana.", "Он сейчас работает и будет остановлен.", "Він зараз працює і буде зупинений.", "Şu anda çalışıyor ve durdurulacak.",
        "現在実行中のため停止します。", "它正在运行，将被停止。", "它正在執行，將被停止。", "지금 실행 중이며 중지됩니다.", "إنها تعمل الآن وسيتم إيقافها.", "यह अभी चल रही है और रोक दी जाएगी।"),
    "pl_count": (
        "{n} of 32 games", "{n} von 32 Spielen", "{n} jeux sur 32", "{n} de 32 juegos", "{n} giochi su 32", "{n} de 32 jogos", "{n} van 32 games", "{n} z 32 gier",
        "{n} из 32 игр", "{n} з 32 ігор", "32 oyundan {n}", "32本中{n}本", "{n} / 32 款游戏", "{n} / 32 款遊戲", "32개 중 {n}개", "{n} من 32 لعبة", "32 में से {n} गेम"),
    "pl_full": (
        "“{name}” is full: more than 32 games do not fit. Left out: {n}", "„{name}“ ist voll: Mehr als 32 Spiele passen nicht hinein. Nicht aufgenommen: {n}",
        "« {name} » est pleine : pas plus de 32 jeux. Laissés de côté : {n}", "«{name}» está llena: no caben más de 32 juegos. Quedaron fuera: {n}",
        "«{name}» è piena: non ci stanno più di 32 giochi. Esclusi: {n}", "“{name}” está cheia: não cabem mais de 32 jogos. Ficaram de fora: {n}",
        "‘{name}’ is vol: meer dan 32 games passen er niet in. Weggelaten: {n}", "„{name}” jest pełna: nie zmieści więcej niż 32 gry. Pominięto: {n}",
        "«{name}» заполнен: больше 32 игр не помещается. Не добавлено: {n}", "«{name}» заповнений: більше 32 ігор не вміщується. Не додано: {n}",
        "“{name}” dolu: 32 oyundan fazlası sığmaz. Dışarıda kalan: {n}", "「{name}」は満杯です（32本まで）。追加できなかった数: {n}", "“{name}”已满：最多 32 款游戏。未加入：{n}",
        "「{name}」已滿：最多 32 款遊戲。未加入：{n}", "“{name}”이(가) 가득 찼습니다(최대 32개). 제외됨: {n}", "«{name}» ممتلئة: لا تتسع لأكثر من 32 لعبة. لم تُضف: {n}",
        "“{name}” भर गई है: 32 से ज़्यादा गेम नहीं आते। छूटे: {n}"),
    "pl_added": (
        "Added to “{name}”: {n}", "Zu „{name}“ hinzugefügt: {n}", "Ajoutés à « {name} » : {n}", "Añadidos a «{name}»: {n}", "Aggiunti a «{name}»: {n}",
        "Adicionados a “{name}”: {n}", "Toegevoegd aan ‘{name}’: {n}", "Dodano do „{name}”: {n}", "Добавлено в «{name}»: {n}", "Додано до «{name}»: {n}",
        "“{name}” listesine eklendi: {n}", "「{name}」に追加: {n}", "已加入“{name}”：{n}", "已加入「{name}」：{n}", "“{name}”에 추가됨: {n}", "أُضيف إلى «{name}»: {n}", "“{name}” में जोड़े: {n}"),
    "pl_add": (
        "Add", "Hinzufügen", "Ajouter", "Añadir", "Aggiungi", "Adicionar", "Toevoegen", "Dodaj", "Добавить", "Додати", "Ekle", "追加", "添加", "加入", "추가", "إضافة", "जोड़ें"),
    "pl_remove": (
        "Remove", "Entfernen", "Retirer", "Quitar", "Rimuovi", "Remover", "Weghalen", "Usuń z listy", "Убрать", "Прибрати", "Çıkar", "外す", "移除", "移除", "빼기", "إزالة", "निकालें"),
    "pl_up": (
        "Up", "Nach oben", "Monter", "Subir", "Su", "Para cima", "Omhoog", "W górę", "Вверх", "Вгору", "Yukarı", "上へ", "上移", "上移", "위로", "لأعلى", "ऊपर"),
    "pl_down": (
        "Down", "Nach unten", "Descendre", "Bajar", "Giù", "Para baixo", "Omlaag", "W dół", "Вниз", "Вниз", "Aşağı", "下へ", "下移", "下移", "아래로", "لأسفل", "नीचे"),
    "pl_find": (
        "Search the library:", "Bibliothek durchsuchen:", "Chercher dans la bibliothèque :", "Buscar en la biblioteca:", "Cerca nella libreria:", "Buscar na biblioteca:",
        "Bibliotheek doorzoeken:", "Szukaj w bibliotece:", "Поиск в библиотеке:", "Пошук у бібліотеці:", "Kütüphanede ara:", "ライブラリを検索:", "搜索库：", "搜尋收藏庫：",
        "라이브러리 검색:", "ابحث في المكتبة:", "लाइब्रेरी में खोजें:"),
    "pl_top": (
        "Fill with my most played", "Mit meistgespielten auffüllen", "Compléter avec les plus joués", "Rellenar con los más jugados", "Riempi con i più giocati",
        "Completar com os mais jogados", "Aanvullen met meest gespeelde", "Uzupełnij najczęściej granymi", "Дополнить самыми наигранными", "Доповнити найбільш награними",
        "En çok oynadıklarımla doldur", "プレイ時間の多い順に補充", "用我玩得最多的填满", "用我玩最多的填滿", "가장 많이 한 게임으로 채우기", "املأ بالأكثر لعبًا", "सबसे ज़्यादा खेले गए से भरें"),
    "pl_menu_add": (
        "Add to playlist", "Zu Playlist hinzufügen", "Ajouter à une playlist", "Añadir a una lista", "Aggiungi a una playlist", "Adicionar à playlist",
        "Aan playlist toevoegen", "Dodaj do playlisty", "Добавить в плейлист", "Додати до плейлиста", "Listeye ekle", "プレイリストに追加", "加入播放列表", "加入播放清單",
        "플레이리스트에 추가", "أضف إلى قائمة", "प्लेलिस्ट में जोड़ें"),
    "pl_menu_new": (
        "New playlist …", "Neue Playlist …", "Nouvelle playlist …", "Nueva lista …", "Nuova playlist …", "Nova playlist …", "Nieuwe playlist …", "Nowa playlista …",
        "Новый плейлист …", "Новий плейлист …", "Yeni liste …", "新しいプレイリスト…", "新建播放列表…", "新增播放清單…", "새 플레이리스트…", "قائمة جديدة …", "नई प्लेलिस्ट …"),
    "pl_start": (
        "Start this now", "Das jetzt starten", "Lancer maintenant", "Iniciar esto ahora", "Avvia adesso", "Iniciar agora", "Nu starten", "Uruchom teraz", "Запустить сейчас",
        "Запустити зараз", "Şimdi başlat", "今すぐ開始", "立即启动", "立即啟動", "지금 시작", "ابدأ الآن", "अभी शुरू करें"),
    "pl_goal": (
        "How long:", "Wie lange:", "Combien de temps :", "Cuánto tiempo:", "Quanto a lungo:", "Por quanto tempo:", "Hoe lang:", "Jak długo:", "Как долго:", "Як довго:",
        "Ne kadar süre:", "実行時間:", "运行多久：", "執行多久：", "얼마나 오래:", "المدة:", "कितनी देर:"),
    "pl_goal_endless": (
        "until you stop it", "bis du stoppst", "jusqu'à votre arrêt", "hasta que lo detengas", "finché non lo fermi", "até você parar", "tot je stopt", "aż zatrzymasz",
        "пока вы не остановите", "доки ви не зупините", "siz durdurana kadar", "停止するまで", "直到您停止", "直到您停止", "중지할 때까지", "حتى توقفها", "जब तक आप न रोकें"),
    "pl_goal_total": (
        "until every game has {hours} h", "bis jedes Spiel {hours} h hat", "jusqu'à {hours} h par jeu au total", "hasta que cada juego tenga {hours} h", "finché ogni gioco ha {hours} h",
        "até cada jogo ter {hours} h", "tot elke game {hours} u heeft", "aż każda gra będzie mieć {hours} h", "пока у каждой игры не будет {hours} ч", "доки кожна гра не матиме {hours} год",
        "her oyun {hours} saate ulaşana kadar", "各ゲームが{hours}時間になるまで", "直到每款游戏达到 {hours} 小时", "直到每款遊戲達到 {hours} 小時", "각 게임이 {hours}시간이 될 때까지",
        "حتى تبلغ كل لعبة {hours} ساعة", "जब तक हर गेम {hours} घंटे न हो"),
    "pl_goal_each": (
        "{hours} h per game, then stop", "{hours} h je Spiel, dann Schluss", "{hours} h par jeu, puis arrêt", "{hours} h por juego y parar", "{hours} h per gioco, poi stop",
        "{hours} h por jogo e parar", "{hours} u per game, dan stoppen", "{hours} h na grę, potem koniec", "{hours} ч на игру, затем стоп", "{hours} год на гру, потім стоп",
        "oyun başına {hours} saat, sonra dur", "1本につき{hours}時間で終了", "每款游戏 {hours} 小时后停止", "每款遊戲 {hours} 小時後停止", "게임당 {hours}시간 후 중지", "{hours} ساعة لكل لعبة ثم توقف",
        "हर गेम {hours} घंटे, फिर बंद"),
    "pl_goal_app": (
        "target from the settings", "Ziel aus den Einstellungen", "objectif des paramètres", "objetivo de los ajustes", "obiettivo delle impostazioni", "meta das configurações",
        "doel uit de instellingen", "cel z ustawień", "цель из настроек", "ціль із налаштувань", "ayarlardaki hedef", "設定の目標に従う", "设置中的目标", "設定中的目標", "설정의 목표",
        "الهدف من الإعدادات", "सेटिंग का लक्ष्य"),
    "pl_hours": (
        "Hours (X):", "Stunden (X):", "Heures (X) :", "Horas (X):", "Ore (X):", "Horas (X):", "Uren (X):", "Godziny (X):", "Часы (X):", "Години (X):", "Saat (X):", "時間 (X):",
        "小时 (X)：", "小時 (X)：", "시간 (X):", "الساعات (X):", "घंटे (X):"),
    "pl_parallel": (
        "Games at the same time (0 = automatic):", "Spiele gleichzeitig (0 = automatisch):", "Jeux en même temps (0 = automatique) :", "Juegos a la vez (0 = automático):",
        "Giochi insieme (0 = automatico):", "Jogos ao mesmo tempo (0 = automático):", "Games tegelijk (0 = automatisch):", "Gry jednocześnie (0 = automatycznie):",
        "Игр одновременно (0 = автоматически):", "Ігор одночасно (0 = автоматично):", "Aynı anda oyun (0 = otomatik):", "同時に動かす数（0 = 自動）:", "同时运行数（0 = 自动）：",
        "同時執行數（0 = 自動）：", "동시 실행 수(0 = 자동):", "ألعاب في الوقت نفسه (0 = تلقائي):", "एक साथ गेम (0 = अपने आप):"),
    "pl_order": (
        "Order:", "Reihenfolge:", "Ordre :", "Orden:", "Ordine:", "Ordem:", "Volgorde:", "Kolejność:", "Порядок:", "Порядок:", "Sıra:", "順番:", "顺序：", "順序：", "순서:", "الترتيب:", "क्रम:"),
    "pl_order_list": (
        "as in this list", "wie in dieser Liste", "comme dans cette liste", "como en esta lista", "come in questa lista", "como nesta lista", "zoals in deze lijst", "jak na tej liście",
        "как в этом списке", "як у цьому списку", "bu listedeki gibi", "このリストの順", "按此列表", "按此清單", "이 목록 순서대로", "كما في هذه القائمة", "इस सूची जैसा"),
    "pl_order_app": (
        "as chosen above the library", "wie über der Bibliothek gewählt", "comme choisi au-dessus de la bibliothèque", "como se eligió sobre la biblioteca", "come scelto sopra la libreria",
        "como escolhido acima da biblioteca", "zoals boven de bibliotheek gekozen", "jak wybrano nad biblioteką", "как выбрано над библиотекой", "як вибрано над бібліотекою",
        "kütüphanenin üstünde seçildiği gibi", "ライブラリ上部で選んだ順", "按库上方所选", "按收藏庫上方所選", "라이브러리 위에서 고른 순서", "كما اختير فوق المكتبة", "लाइब्रेरी के ऊपर चुने अनुसार"),
    "pl_excluded": (
        "Also run games from the exclusion list", "Auch Spiele von der Ausschlussliste laufen lassen", "Lancer aussi les jeux de la liste d'exclusion", "Ejecutar también juegos de la lista de exclusión",
        "Avvia anche i giochi della lista di esclusione", "Rodar também jogos da lista de exclusão", "Ook games van de uitsluitingslijst draaien", "Uruchamiaj też gry z listy wykluczeń",
        "Запускать и игры из списка исключений", "Запускати й ігри зі списку винятків", "Hariç tutulan oyunları da çalıştır", "除外リストのゲームも動かす", "也运行排除列表中的游戏",
        "也執行排除清單中的遊戲", "제외 목록의 게임도 실행", "شغّل أيضًا ألعاب قائمة الاستثناء", "बहिष्करण सूची के गेम भी चलाएँ"),
    "pl_excluded_hint": (
        "Careful: that list holds online games with cheat protection, such as Counter-Strike 2. They stay out unless you want it otherwise.",
        "Vorsicht: Auf dieser Liste stehen Online-Spiele mit Cheat-Schutz, zum Beispiel Counter-Strike 2. Sie bleiben draußen, solange du es nicht anders willst.",
        "Attention : cette liste contient des jeux en ligne avec anti-triche, comme Counter-Strike 2. Ils restent dehors sauf si vous en décidez autrement.",
        "Cuidado: esa lista contiene juegos en línea con antitrampas, como Counter-Strike 2. Quedan fuera salvo que quieras lo contrario.",
        "Attenzione: quella lista contiene giochi online con anti-cheat, come Counter-Strike 2. Restano fuori se non decidi diversamente.",
        "Cuidado: essa lista contém jogos online com antitrapaça, como Counter-Strike 2. Eles ficam de fora, a menos que você queira diferente.",
        "Let op: op die lijst staan onlinegames met anti-cheat, zoals Counter-Strike 2. Ze blijven weg tenzij je het anders wilt.",
        "Uwaga: na tej liście są gry online z ochroną przed oszustwami, np. Counter-Strike 2. Pozostają wyłączone, chyba że zdecydujesz inaczej.",
        "Осторожно: в этом списке онлайн-игры с античитом, например Counter-Strike 2. Они не запускаются, если вы не решите иначе.",
        "Обережно: у цьому списку онлайн-ігри з античитом, наприклад Counter-Strike 2. Вони не запускаються, якщо ви не вирішите інакше.",
        "Dikkat: O listede Counter-Strike 2 gibi hile korumalı çevrimiçi oyunlar var. Siz istemedikçe dışarıda kalırlar.",
        "注意: このリストにはCounter-Strike 2などチート対策のあるオンラインゲームが入っています。指定しない限り動かしません。",
        "注意：该列表包含带反作弊的在线游戏，例如 Counter-Strike 2。除非您另行选择，否则不会运行。", "注意：該清單包含有反作弊的線上遊戲，例如 Counter-Strike 2。除非您另行選擇，否則不會執行。",
        "주의: 이 목록에는 Counter-Strike 2처럼 치트 방지가 있는 온라인 게임이 들어 있습니다. 따로 원하지 않는 한 제외됩니다.",
        "تنبيه: تضم تلك القائمة ألعابًا عبر الإنترنت بحماية من الغش مثل Counter-Strike 2. تبقى خارجًا ما لم ترد غير ذلك.",
        "सावधान: उस सूची में चीट-सुरक्षा वाले ऑनलाइन गेम हैं, जैसे Counter-Strike 2। जब तक आप न चाहें, वे बाहर रहते हैं।"),
    "pl_unsold": (
        "Also games Steam no longer sells (price unknown)", "Auch Spiele, die Steam nicht mehr verkauft (Preis unbekannt)", "Aussi les jeux que Steam ne vend plus (prix inconnu)",
        "También juegos que Steam ya no vende (precio desconocido)", "Anche giochi che Steam non vende più (prezzo ignoto)", "Também jogos que a Steam não vende mais (preço desconhecido)",
        "Ook games die Steam niet meer verkoopt (prijs onbekend)", "Także gry, których Steam już nie sprzedaje (cena nieznana)", "Также игры, которые Steam больше не продаёт (цена неизвестна)",
        "Також ігри, які Steam більше не продає (ціна невідома)", "Steam'in artık satmadığı oyunlar da (fiyatı bilinmiyor)", "Steamで販売終了したゲームも含める（価格不明）", "也包括 Steam 已下架的游戏（价格未知）",
        "也包括 Steam 已下架的遊戲（價格未知）", "Steam에서 더 이상 팔지 않는 게임도 포함(가격 알 수 없음)", "أيضًا الألعاب التي لم يعد Steam يبيعها (السعر مجهول)", "वे गेम भी जो Steam अब नहीं बेचता (कीमत अज्ञात)"),
    "pl_paid_hint": (
        "Takes only the games of your library that have a price, on Steam or entered by you. Free games, titles without a price and games borrowed from the family stay out. The filters and the exclusion list still count.",
        "Nimmt nur die Spiele deiner Bibliothek, die einen Preis haben, bei Steam oder von dir eingetragen. Gratis-Spiele, Titel ohne Preis und aus der Familie geliehene Spiele bleiben draußen. Filter und Ausschlussliste gelten weiter.",
        "Ne prend que les jeux de votre bibliothèque qui ont un prix, sur Steam ou saisi par vous. Les jeux gratuits, les titres sans prix et les jeux empruntés à la famille restent dehors. Les filtres et la liste d'exclusion comptent toujours.",
        "Toma solo los juegos de tu biblioteca que tienen precio, en Steam o introducido por ti. Los juegos gratuitos, los títulos sin precio y los prestados por la familia quedan fuera. Los filtros y la lista de exclusión siguen contando.",
        "Prende solo i giochi della tua libreria che hanno un prezzo, su Steam o inserito da te. I giochi gratuiti, i titoli senza prezzo e quelli in prestito dalla famiglia restano fuori. Filtri e lista di esclusione valgono ancora.",
        "Pega só os jogos da sua biblioteca que têm preço, na Steam ou informado por você. Jogos gratuitos, títulos sem preço e jogos emprestados da família ficam de fora. Os filtros e a lista de exclusão continuam valendo.",
        "Neemt alleen de games uit je bibliotheek met een prijs, op Steam of door jou ingevoerd. Gratis games, titels zonder prijs en games geleend van de familie blijven weg. De filters en de uitsluitingslijst tellen nog steeds.",
        "Bierze tylko gry z twojej biblioteki, które mają cenę, na Steam lub wpisaną przez ciebie. Gry darmowe, tytuły bez ceny i gry pożyczone od rodziny zostają na zewnątrz. Filtry i lista wykluczeń nadal obowiązują.",
        "Берёт только игры вашей библиотеки, у которых есть цена, в Steam или введённая вами. Бесплатные игры, игры без цены и взятые у семьи не запускаются. Фильтры и список исключений по-прежнему действуют.",
        "Бере лише ігри вашої бібліотеки, які мають ціну, у Steam або введену вами. Безкоштовні ігри, ігри без ціни та позичені в родини не запускаються. Фільтри й список винятків діють і далі.",
        "Kütüphanenizde yalnızca Steam'de ya da sizin girdiğiniz bir fiyatı olan oyunları alır. Ücretsiz oyunlar, fiyatsız başlıklar ve aileden ödünç alınanlar dışarıda kalır. Filtreler ve hariç tutma listesi geçerli kalır.",
        "ライブラリのうち、Steamまたは自分で入力した価格があるゲームだけを対象にします。無料ゲーム、価格のないタイトル、ファミリーから借りたゲームは除きます。フィルターと除外リストは引き続き有効です。",
        "只选取库中有价格的游戏（Steam 价格或您输入的价格）。免费游戏、没有价格的作品和从家庭借来的游戏不参与。筛选和排除列表仍然有效。",
        "只選取收藏庫中有價格的遊戲（Steam 價格或您輸入的價格）。免費遊戲、沒有價格的作品和從家庭借來的遊戲不參與。篩選和排除清單仍然有效。",
        "라이브러리에서 Steam 가격이나 직접 입력한 가격이 있는 게임만 실행합니다. 무료 게임, 가격이 없는 항목, 가족에게 빌린 게임은 제외됩니다. 필터와 제외 목록은 계속 적용됩니다.",
        "يأخذ فقط ألعاب مكتبتك التي لها سعر، على Steam أو أدخلته أنت. تبقى الألعاب المجانية والعناوين بلا سعر والألعاب المستعارة من العائلة خارجًا. تظل المرشحات وقائمة الاستثناء سارية.",
        "आपकी लाइब्रेरी के केवल वे गेम लेता है जिनकी कीमत है, Steam पर या आपकी डाली हुई। मुफ़्त गेम, बिना कीमत वाले और परिवार से उधार लिए गेम बाहर रहते हैं। फ़िल्टर और बहिष्करण सूची लागू रहते हैं।"),
    "pl_paid_count": (
        "Games with a price: {n}", "Spiele mit Preis: {n}", "Jeux avec un prix : {n}", "Juegos con precio: {n}", "Giochi con un prezzo: {n}", "Jogos com preço: {n}", "Games met een prijs: {n}",
        "Gry z ceną: {n}", "Игр с ценой: {n}", "Ігор із ціною: {n}", "Fiyatı olan oyunlar: {n}", "価格のあるゲーム: {n}", "有价格的游戏：{n}", "有價格的遊戲：{n}", "가격이 있는 게임: {n}", "ألعاب لها سعر: {n}", "कीमत वाले गेम: {n}"),
    "pl_paid_unknown": (
        "The prices are looked up at the start.", "Die Preise werden beim Start nachgeschlagen.", "Les prix sont cherchés au lancement.", "Los precios se consultan al iniciar.",
        "I prezzi vengono cercati all'avvio.", "Os preços são consultados ao iniciar.", "De prijzen worden bij de start opgezocht.", "Ceny są sprawdzane przy starcie.", "Цены узнаются при запуске.",
        "Ціни дізнаються під час запуску.", "Fiyatlara başlangıçta bakılır.", "価格は開始時に調べます。", "启动时会查询价格。", "啟動時會查詢價格。", "가격은 시작할 때 조회합니다.", "تُجلب الأسعار عند البدء.", "कीमतें शुरू करते समय देखी जाती हैं।"),
    "pl_started": (
        "▶ {name}: {count} games, up to {slots} at once, {goal}.", "▶ {name}: {count} Spiele, bis zu {slots} gleichzeitig, {goal}.", "▶ {name} : {count} jeux, jusqu'à {slots} à la fois, {goal}.",
        "▶ {name}: {count} juegos, hasta {slots} a la vez, {goal}.", "▶ {name}: {count} giochi, fino a {slots} insieme, {goal}.", "▶ {name}: {count} jogos, até {slots} ao mesmo tempo, {goal}.",
        "▶ {name}: {count} games, tot {slots} tegelijk, {goal}.", "▶ {name}: gry: {count}, do {slots} naraz, {goal}.", "▶ {name}: игр: {count}, до {slots} одновременно, {goal}.",
        "▶ {name}: ігор: {count}, до {slots} одночасно, {goal}.", "▶ {name}: {count} oyun, aynı anda en çok {slots}, {goal}.", "▶ {name}: {count}本、同時に最大{slots}本、{goal}。", "▶ {name}：{count} 款游戏，同时最多 {slots} 款，{goal}。",
        "▶ {name}：{count} 款遊戲，同時最多 {slots} 款，{goal}。", "▶ {name}: 게임 {count}개, 동시에 최대 {slots}개, {goal}.", "▶ {name}: {count} لعبة، حتى {slots} معًا، {goal}.", "▶ {name}: {count} गेम, एक साथ {slots} तक, {goal}।"),
    "pl_back": (
        "The run takes the whole library again.", "Der Lauf nimmt wieder die ganze Bibliothek.", "L'exécution reprend toute la bibliothèque.", "La ejecución vuelve a tomar toda la biblioteca.",
        "L'esecuzione riprende tutta la libreria.", "A execução volta a usar a biblioteca inteira.", "De run neemt weer de hele bibliotheek.", "Przebieg znów obejmuje całą bibliotekę.",
        "Запуск снова охватывает всю библиотеку.", "Запуск знову охоплює всю бібліотеку.", "Çalışma yeniden tüm kütüphaneyi kapsıyor.", "再びライブラリ全体を対象にします。", "运行范围恢复为整个库。", "執行範圍恢復為整個收藏庫。",
        "다시 전체 라이브러리를 실행합니다.", "يشمل التشغيل المكتبة كلها من جديد.", "रन फिर से पूरी लाइब्रेरी लेता है।"),
    "pl_nothing": (
        "{name}: no game can run right now.", "{name}: Gerade kann kein Spiel davon laufen.", "{name} : aucun jeu ne peut tourner pour l'instant.", "{name}: ahora mismo no puede ejecutarse ningún juego.",
        "{name}: al momento nessun gioco può girare.", "{name}: nenhum jogo pode rodar agora.", "{name}: op dit moment kan geen game draaien.", "{name}: teraz żadna gra nie może działać.",
        "{name}: сейчас ни одна игра не может работать.", "{name}: зараз жодна гра не може працювати.", "{name}: şu anda hiçbir oyun çalışamaz.", "{name}: 現在動かせるゲームがありません。", "{name}：目前没有可运行的游戏。",
        "{name}：目前沒有可執行的遊戲。", "{name}: 지금 실행할 수 있는 게임이 없습니다.", "{name}: لا يمكن تشغيل أي لعبة الآن.", "{name}: अभी कोई गेम नहीं चल सकता।"),
    "pl_state_ok": (
        "ready", "bereit", "prêt", "listo", "pronto", "pronto", "klaar", "gotowa", "готова", "готова", "hazır", "準備完了", "就绪", "就緒", "준비됨", "جاهزة", "तैयार"),
    "pl_state_running": (
        "running", "läuft", "en cours", "en marcha", "in esecuzione", "rodando", "draait", "działa", "работает", "працює", "çalışıyor", "実行中", "运行中", "執行中", "실행 중", "تعمل", "चल रहा है"),
    "pl_state_missing": (
        "not in the library", "nicht in der Bibliothek", "pas dans la bibliothèque", "no está en la biblioteca", "non in libreria", "fora da biblioteca", "niet in de bibliotheek", "brak w bibliotece",
        "нет в библиотеке", "немає в бібліотеці", "kütüphanede yok", "ライブラリにない", "不在库中", "不在收藏庫中", "라이브러리에 없음", "ليست في المكتبة", "लाइब्रेरी में नहीं"),
    "pl_state_excluded": (
        "on the exclusion list", "auf der Ausschlussliste", "dans la liste d'exclusion", "en la lista de exclusión", "nella lista di esclusione", "na lista de exclusão", "op de uitsluitingslijst",
        "na liście wykluczeń", "в списке исключений", "у списку винятків", "hariç tutma listesinde", "除外リストにある", "在排除列表中", "在排除清單中", "제외 목록에 있음", "في قائمة الاستثناء", "बहिष्करण सूची में"),
    "pl_state_held": (
        "held back (refund, family, licence or price)", "zurückgehalten (Rückgabe, Familie, Lizenz oder Preis)", "retenu (remboursement, famille, licence ou prix)", "retenido (reembolso, familia, licencia o precio)",
        "trattenuto (rimborso, famiglia, licenza o prezzo)", "retido (reembolso, família, licença ou preço)", "tegengehouden (terugbetaling, familie, licentie of prijs)", "wstrzymana (zwrot, rodzina, licencja lub cena)",
        "придержана (возврат, семья, лицензия или цена)", "притримана (повернення, родина, ліцензія або ціна)", "bekletiliyor (iade, aile, lisans veya fiyat)", "保留中（返金・ファミリー・ライセンス・価格）",
        "暂缓（退款、家庭、许可或价格）", "暫緩（退款、家庭、授權或價格）", "보류됨(환불, 가족, 라이선스 또는 가격)", "محتجزة (استرداد أو عائلة أو ترخيص أو سعر)", "रोका गया (रिफ़ंड, परिवार, लाइसेंस या कीमत)"),
    "pl_state_done": (
        "target reached", "Ziel erreicht", "objectif atteint", "objetivo alcanzado", "obiettivo raggiunto", "meta atingida", "doel bereikt", "cel osiągnięty", "цель достигнута", "ціль досягнуто", "hedefe ulaşıldı",
        "目標達成", "已达目标", "已達目標", "목표 달성", "تحقق الهدف", "लक्ष्य पूरा"),
    "pl_state_out": (
        "not chosen", "nicht ausgewählt", "non choisi", "no elegido", "non scelto", "não escolhido", "niet gekozen", "niewybrana", "не выбрана", "не вибрана",
        "seçilmedi", "選択外", "未选择", "未選擇", "선택 안 됨", "غير مختارة", "चुना नहीं गया"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
