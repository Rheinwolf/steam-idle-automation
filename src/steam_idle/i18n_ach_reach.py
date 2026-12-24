"""Texts of the table "what is possible" in the Achievements tab (v4.6.4) in all 17 languages, merged into
:data:`i18n.TEXTS`. One text per line, in the order of :data:`KEYS`. The Flutter app gets them from
``packaging/ach_reach_l10n.py``.
"""
from __future__ import annotations

KEYS = """
ar_btn ar_col_games ar_col_all ar_col_have ar_col_counts ar_row_library ar_row_free ar_row_steam
ar_off ar_wait ar_note_open ar_note_missing ar_note_gone ar_note_gone_in
ach_table_on ach_table_games ach_table_have ach_table_gone ach_table_only_games ach_table_hint
""".split()

_LINES = {
    "en": """
Table
Games
Achievements
You have
Steam counts
Library
With every free package
Every game on Steam
Needs the Steam catalog (Settings, "Cache")
The Steam catalog is still loading
≥ means "at least": {open} games have not been checked yet ({percent} % are done).
The Steam catalog is still being filled, so the last row keeps growing.
Not included: {ach} achievements in {games} games that are no longer sold.
Included: {ach} achievements in {games} games that are no longer sold.
Show the table "library, free packages, all of Steam" in the Achievements tab
Column with the number of games
Column with what you already have
Also count games that are no longer sold
"Every game on Steam": only real games, no demos or software
Each row contains the one above it. "Steam counts" leaves out games Steam is still learning about. The last row needs the Steam catalog.
""",
    "de": """
Tabelle
Spiele
Achievements
Davon hast du
Zählt für Steam
Bibliothek
Mit allen Free Packages
Alle Spiele auf Steam
Braucht den Steam-Katalog (Einstellungen, „Cache“)
Der Steam-Katalog wird noch geladen
≥ heißt „mindestens“: {open} Spiele sind noch nicht geprüft ({percent} % sind fertig).
Der Steam-Katalog wird noch gefüllt, die letzte Zeile wächst also noch.
Nicht dabei: {ach} Achievements in {games} Spielen, die es nicht mehr zu kaufen gibt.
Mit dabei: {ach} Achievements in {games} Spielen, die es nicht mehr zu kaufen gibt.
Tabelle „Bibliothek, Free Packages, ganz Steam“ im Achievements-Reiter zeigen
Spalte mit der Anzahl der Spiele
Spalte mit dem, was du schon hast
Auch Spiele zählen, die es nicht mehr zu kaufen gibt
„Alle Spiele auf Steam“: nur echte Spiele, keine Demos und keine Software
Jede Zeile enthält die darüber. „Zählt für Steam“ lässt Spiele weg, die Steam noch kennenlernt. Die letzte Zeile braucht den Steam-Katalog.
""",
    "fr": """
Tableau
Jeux
Succès
Tu as
Compte pour Steam
Bibliothèque
Avec tous les paquets gratuits
Tous les jeux sur Steam
Nécessite le catalogue Steam (Paramètres, « Cache »)
Le catalogue Steam est en cours de chargement
≥ signifie « au moins » : {open} jeux ne sont pas encore vérifiés ({percent} % sont faits).
Le catalogue Steam se remplit encore, la dernière ligne va donc grandir.
Non inclus : {ach} succès dans {games} jeux qui ne sont plus en vente.
Inclus : {ach} succès dans {games} jeux qui ne sont plus en vente.
Afficher le tableau « bibliothèque, paquets gratuits, tout Steam » dans l'onglet Succès
Colonne avec le nombre de jeux
Colonne avec ce que tu as déjà
Compter aussi les jeux qui ne sont plus en vente
« Tous les jeux sur Steam » : seulement de vrais jeux, sans démos ni logiciels
Chaque ligne contient celle du dessus. « Compte pour Steam » laisse de côté les jeux que Steam apprend encore à connaître. La dernière ligne nécessite le catalogue Steam.
""",
    "es": """
Tabla
Juegos
Logros
Tienes
Cuenta para Steam
Biblioteca
Con todos los paquetes gratis
Todos los juegos de Steam
Necesita el catálogo de Steam (Ajustes, «Caché»)
El catálogo de Steam aún se está cargando
≥ significa «al menos»: {open} juegos aún no se han comprobado ({percent} % listos).
El catálogo de Steam aún se está llenando, así que la última fila seguirá creciendo.
No incluidos: {ach} logros en {games} juegos que ya no se venden.
Incluidos: {ach} logros en {games} juegos que ya no se venden.
Mostrar la tabla «biblioteca, paquetes gratis, todo Steam» en la pestaña Logros
Columna con el número de juegos
Columna con lo que ya tienes
Contar también los juegos que ya no se venden
«Todos los juegos de Steam»: solo juegos de verdad, sin demos ni software
Cada fila contiene la de arriba. «Cuenta para Steam» deja fuera los juegos que Steam aún está conociendo. La última fila necesita el catálogo de Steam.
""",
    "it": """
Tabella
Giochi
Obiettivi
Ne hai
Conta per Steam
Libreria
Con tutti i pacchetti gratuiti
Tutti i giochi su Steam
Serve il catalogo di Steam (Impostazioni, "Cache")
Il catalogo di Steam è ancora in caricamento
≥ significa "almeno": {open} giochi non sono ancora stati controllati ({percent} % fatti).
Il catalogo di Steam si sta ancora riempiendo, quindi l'ultima riga crescerà ancora.
Non inclusi: {ach} obiettivi in {games} giochi non più in vendita.
Inclusi: {ach} obiettivi in {games} giochi non più in vendita.
Mostra la tabella "libreria, pacchetti gratuiti, tutto Steam" nella scheda Obiettivi
Colonna con il numero di giochi
Colonna con quelli che hai già
Conta anche i giochi non più in vendita
"Tutti i giochi su Steam": solo giochi veri, niente demo né software
Ogni riga contiene quella sopra. "Conta per Steam" esclude i giochi che Steam sta ancora imparando a conoscere. L'ultima riga richiede il catalogo di Steam.
""",
    "pt-BR": """
Tabela
Jogos
Conquistas
Você tem
Conta para a Steam
Biblioteca
Com todos os pacotes grátis
Todos os jogos da Steam
Precisa do catálogo da Steam (Configurações, "Cache")
O catálogo da Steam ainda está carregando
≥ significa "pelo menos": {open} jogos ainda não foram verificados ({percent} % prontos).
O catálogo da Steam ainda está sendo preenchido, então a última linha vai crescer.
Não incluídas: {ach} conquistas em {games} jogos que não são mais vendidos.
Incluídas: {ach} conquistas em {games} jogos que não são mais vendidos.
Mostrar a tabela "biblioteca, pacotes grátis, toda a Steam" na aba Conquistas
Coluna com o número de jogos
Coluna com o que você já tem
Contar também jogos que não são mais vendidos
"Todos os jogos da Steam": só jogos de verdade, sem demos nem software
Cada linha contém a de cima. "Conta para a Steam" deixa de fora os jogos que a Steam ainda está conhecendo. A última linha precisa do catálogo da Steam.
""",
    "nl": """
Tabel
Spellen
Prestaties
Heb je al
Telt voor Steam
Bibliotheek
Met alle gratis pakketten
Alle spellen op Steam
Heeft de Steam-catalogus nodig (Instellingen, "Cache")
De Steam-catalogus wordt nog geladen
≥ betekent "minstens": {open} spellen zijn nog niet gecontroleerd ({percent} % is klaar).
De Steam-catalogus wordt nog gevuld, dus de laatste rij groeit nog.
Niet meegeteld: {ach} prestaties in {games} spellen die niet meer te koop zijn.
Meegeteld: {ach} prestaties in {games} spellen die niet meer te koop zijn.
Tabel "bibliotheek, gratis pakketten, heel Steam" tonen op het tabblad Prestaties
Kolom met het aantal spellen
Kolom met wat je al hebt
Ook spellen meetellen die niet meer te koop zijn
"Alle spellen op Steam": alleen echte spellen, geen demo's of software
Elke rij bevat de rij erboven. "Telt voor Steam" laat spellen weg die Steam nog leert kennen. De laatste rij heeft de Steam-catalogus nodig.
""",
    "pl": """
Tabela
Gry
Osiągnięcia
Masz już
Liczy się dla Steam
Biblioteka
Ze wszystkimi darmowymi pakietami
Wszystkie gry na Steam
Wymaga katalogu Steam (Ustawienia, „Pamięć podręczna”)
Katalog Steam jeszcze się wczytuje
≥ oznacza „co najmniej”: {open} gier jeszcze nie sprawdzono (gotowe {percent} %).
Katalog Steam jeszcze się zapełnia, więc ostatni wiersz będzie rósł.
Nie wliczono: {ach} osiągnięć w {games} grach, których nie można już kupić.
Wliczono: {ach} osiągnięć w {games} grach, których nie można już kupić.
Pokaż tabelę „biblioteka, darmowe pakiety, cały Steam” na karcie Osiągnięcia
Kolumna z liczbą gier
Kolumna z tym, co już masz
Licz także gry, których nie można już kupić
„Wszystkie gry na Steam”: tylko prawdziwe gry, bez dem i programów
Każdy wiersz zawiera ten nad nim. „Liczy się dla Steam” pomija gry, które Steam dopiero poznaje. Ostatni wiersz wymaga katalogu Steam.
""",
    "ru": """
Таблица
Игры
Достижения
У вас есть
Засчитывает Steam
Библиотека
Со всеми бесплатными пакетами
Все игры в Steam
Нужен каталог Steam (Настройки, «Кэш»)
Каталог Steam ещё загружается
≥ значит «не меньше»: ещё не проверено игр: {open} (готово {percent} %).
Каталог Steam ещё заполняется, поэтому последняя строка будет расти.
Не учтено: достижений {ach} в играх, которых больше нет в продаже ({games}).
Учтено: достижений {ach} в играх, которых больше нет в продаже ({games}).
Показывать таблицу «библиотека, бесплатные пакеты, весь Steam» на вкладке достижений
Столбец с числом игр
Столбец с тем, что у вас уже есть
Считать и игры, которых больше нет в продаже
«Все игры в Steam»: только настоящие игры, без демоверсий и программ
Каждая строка включает предыдущую. «Засчитывает Steam» пропускает игры, которые Steam ещё изучает. Для последней строки нужен каталог Steam.
""",
    "uk": """
Таблиця
Ігри
Досягнення
У вас є
Зараховує Steam
Бібліотека
З усіма безкоштовними пакетами
Усі ігри у Steam
Потрібен каталог Steam (Налаштування, «Кеш»)
Каталог Steam ще завантажується
≥ означає «щонайменше»: ще не перевірено ігор: {open} (готово {percent} %).
Каталог Steam ще заповнюється, тож останній рядок зростатиме.
Не враховано: досягнень {ach} в іграх, яких більше немає у продажу ({games}).
Враховано: досягнень {ach} в іграх, яких більше немає у продажу ({games}).
Показувати таблицю «бібліотека, безкоштовні пакети, увесь Steam» на вкладці досягнень
Стовпець із кількістю ігор
Стовпець із тим, що у вас уже є
Рахувати також ігри, яких більше немає у продажу
«Усі ігри у Steam»: лише справжні ігри, без демоверсій і програм
Кожен рядок містить попередній. «Зараховує Steam» пропускає ігри, які Steam ще вивчає. Для останнього рядка потрібен каталог Steam.
""",
    "tr": """
Tablo
Oyunlar
Başarımlar
Sende olan
Steam'in saydığı
Kütüphane
Tüm ücretsiz paketlerle
Steam'deki tüm oyunlar
Steam kataloğu gerekir (Ayarlar, "Önbellek")
Steam kataloğu hâlâ yükleniyor
≥ "en az" demektir: {open} oyun henüz denetlenmedi (%{percent} tamam).
Steam kataloğu hâlâ dolduruluyor, bu yüzden son satır büyümeye devam edecek.
Dahil değil: artık satılmayan {games} oyundaki {ach} başarım.
Dahil: artık satılmayan {games} oyundaki {ach} başarım.
Başarımlar sekmesinde "kütüphane, ücretsiz paketler, tüm Steam" tablosunu göster
Oyun sayısı sütunu
Sende olanlar sütunu
Artık satılmayan oyunları da say
"Steam'deki tüm oyunlar": yalnızca gerçek oyunlar, demo ve yazılım yok
Her satır üstündekini içerir. "Steam'in saydığı", Steam'in henüz tanımakta olduğu oyunları dışarıda bırakır. Son satır için Steam kataloğu gerekir.
""",
    "ja": """
表
ゲーム
実績
獲得済み
Steam が数える分
ライブラリ
すべての無料パッケージ込み
Steam の全ゲーム
Steam カタログが必要です（設定の「キャッシュ」）
Steam カタログを読み込んでいます
≥ は「少なくとも」の意味です。{open} 本がまだ未確認です（{percent} % 完了）。
Steam カタログはまだ作成中のため、最後の行はこれから増えます。
含まれていません：販売が終了した {games} 本の実績 {ach} 個。
含まれています：販売が終了した {games} 本の実績 {ach} 個。
実績タブに「ライブラリ、無料パッケージ、Steam 全体」の表を表示する
ゲーム数の列
獲得済みの列
販売が終了したゲームも数える
「Steam の全ゲーム」：本物のゲームだけ（体験版とソフトウェアを除く）
各行には上の行が含まれます。「Steam が数える分」では、Steam がまだ学習中のゲームを除きます。最後の行には Steam カタログが必要です。
""",
    "zh-CN": """
表格
游戏
成就
你已获得
Steam 计入
游戏库
加上所有免费礼包
Steam 上的所有游戏
需要 Steam 目录（设置中的“缓存”）
Steam 目录仍在加载
≥ 表示“至少”：还有 {open} 款游戏未检查（已完成 {percent} %）。
Steam 目录仍在填充，最后一行还会增长。
未计入：{games} 款已停售游戏中的 {ach} 个成就。
已计入：{games} 款已停售游戏中的 {ach} 个成就。
在成就标签页显示“游戏库、免费礼包、整个 Steam”表格
显示游戏数量列
显示已获得列
也计算已停售的游戏
“Steam 上的所有游戏”：只算真正的游戏，不含试玩版和软件
每一行都包含上一行。“Steam 计入”不含 Steam 仍在了解的游戏。最后一行需要 Steam 目录。
""",
    "zh-TW": """
表格
遊戲
成就
你已獲得
Steam 計入
遊戲庫
加上所有免費套件
Steam 上的所有遊戲
需要 Steam 目錄（設定中的「快取」）
Steam 目錄仍在載入
≥ 表示「至少」：還有 {open} 款遊戲未檢查（已完成 {percent} %）。
Steam 目錄仍在填入，最後一列還會增加。
未計入：{games} 款已停售遊戲中的 {ach} 個成就。
已計入：{games} 款已停售遊戲中的 {ach} 個成就。
在成就分頁顯示「遊戲庫、免費套件、整個 Steam」表格
顯示遊戲數量欄
顯示已獲得欄
也計算已停售的遊戲
「Steam 上的所有遊戲」：只算真正的遊戲，不含試玩版和軟體
每一列都包含上一列。「Steam 計入」不含 Steam 仍在了解的遊戲。最後一列需要 Steam 目錄。
""",
    "ko": """
표
게임
도전 과제
보유
Steam이 세는 수
라이브러리
모든 무료 패키지 포함
Steam의 모든 게임
Steam 카탈로그가 필요합니다(설정의 "캐시")
Steam 카탈로그를 아직 불러오는 중입니다
≥는 "최소"라는 뜻입니다. 게임 {open}개를 아직 확인하지 않았습니다({percent} % 완료).
Steam 카탈로그를 아직 채우는 중이라 마지막 줄은 계속 늘어납니다.
미포함: 더 이상 판매하지 않는 게임 {games}개의 도전 과제 {ach}개.
포함: 더 이상 판매하지 않는 게임 {games}개의 도전 과제 {ach}개.
도전 과제 탭에 "라이브러리, 무료 패키지, 전체 Steam" 표 표시
게임 수 열
이미 보유한 수 열
더 이상 판매하지 않는 게임도 세기
"Steam의 모든 게임": 실제 게임만, 데모와 소프트웨어 제외
각 줄은 윗줄을 포함합니다. "Steam이 세는 수"에서는 Steam이 아직 알아가는 중인 게임을 뺍니다. 마지막 줄에는 Steam 카탈로그가 필요합니다.
""",
    "ar": """
جدول
الألعاب
الإنجازات
لديك
ما يحتسبه Steam
المكتبة
مع كل الحزم المجانية
كل الألعاب على Steam
يحتاج إلى كتالوج Steam (الإعدادات، «ذاكرة التخزين المؤقت»)
ما زال كتالوج Steam قيد التحميل
≥ تعني «على الأقل»: لم يُفحص بعد {open} من الألعاب (اكتمل {percent} %).
ما زال كتالوج Steam يمتلئ، لذلك سيستمر الصف الأخير في النمو.
غير مشمول: {ach} من الإنجازات في {games} من الألعاب التي لم تعد تُباع.
مشمول: {ach} من الإنجازات في {games} من الألعاب التي لم تعد تُباع.
إظهار جدول «المكتبة، الحزم المجانية، كل Steam» في تبويب الإنجازات
عمود بعدد الألعاب
عمود بما لديك بالفعل
احتساب الألعاب التي لم تعد تُباع أيضًا
«كل الألعاب على Steam»: ألعاب حقيقية فقط، بلا نسخ تجريبية أو برامج
كل صف يتضمن الصف الذي فوقه. «ما يحتسبه Steam» يستثني الألعاب التي ما زال Steam يتعرف عليها. يحتاج الصف الأخير إلى كتالوج Steam.
""",
    "hi": """
तालिका
गेम
उपलब्धियाँ
आपके पास
Steam जो गिनता है
लाइब्रेरी
सभी मुफ़्त पैकेज के साथ
Steam के सभी गेम
Steam कैटलॉग चाहिए (सेटिंग्स, "कैश")
Steam कैटलॉग अभी लोड हो रहा है
≥ का मतलब "कम से कम" है: {open} गेम अभी जाँचे नहीं गए ({percent} % पूरे)।
Steam कैटलॉग अभी भर रहा है, इसलिए आख़िरी पंक्ति और बढ़ेगी।
शामिल नहीं: {games} गेम की {ach} उपलब्धियाँ, जो अब बिकते नहीं।
शामिल: {games} गेम की {ach} उपलब्धियाँ, जो अब बिकते नहीं।
उपलब्धियाँ टैब में "लाइब्रेरी, मुफ़्त पैकेज, पूरा Steam" तालिका दिखाएँ
गेम की संख्या वाला कॉलम
जो आपके पास पहले से है, उसका कॉलम
वे गेम भी गिनें जो अब बिकते नहीं
"Steam के सभी गेम": केवल असली गेम, डेमो या सॉफ़्टवेयर नहीं
हर पंक्ति में ऊपर वाली शामिल है। "Steam जो गिनता है" उन गेम को छोड़ देता है जिन्हें Steam अभी समझ रहा है। आख़िरी पंक्ति के लिए Steam कैटलॉग चाहिए।
""",
}

TEXTS = {lang: dict(zip(KEYS, text.strip("\n").split("\n"), strict=True)) for lang, text in _LINES.items()}
