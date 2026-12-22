"""Texts of the "Game pictures" settings (v4.1.1) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. ``flutter_preview/lib/core/picture_texts.dart``
and the l10n tables of the Flutter app use the same wording (German text = key).
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "pic_title": (
        "Game pictures", "Spielbilder", "Images des jeux", "Imágenes de los juegos", "Immagini dei giochi", "Imagens dos jogos",
        "Spelafbeeldingen", "Obrazki gier", "Картинки игр", "Зображення ігор", "Oyun resimleri", "ゲーム画像",
        "游戏图片", "遊戲圖片", "게임 이미지", "صور الألعاب", "गेम की तस्वीरें"),
    "pic_hint": (
        "Each picture is loaded once and kept in the cache folder. The app asks Steam first and SteamGridDB only for games Steam has no picture for. SteamGridDB needs your own free key; without one it is never asked.",
        "Jedes Bild wird einmal geladen und liegt dann im Cache-Ordner. Zuerst wird Steam gefragt, SteamGridDB nur bei Spielen, für die Steam kein Bild hat. SteamGridDB braucht deinen eigenen kostenlosen Schlüssel, ohne ihn wird es nie gefragt.",
        "Chaque image est chargée une seule fois et reste dans le dossier de cache. L'application demande d'abord à Steam, et à SteamGridDB seulement pour les jeux sans image chez Steam. SteamGridDB demande votre propre clé gratuite ; sans elle, il n'est jamais interrogé.",
        "Cada imagen se carga una vez y se queda en la carpeta de caché. Primero se pregunta a Steam y a SteamGridDB solo por los juegos sin imagen en Steam. SteamGridDB necesita tu propia clave gratuita; sin ella nunca se consulta.",
        "Ogni immagine viene caricata una volta e resta nella cartella della cache. L'app chiede prima a Steam e a SteamGridDB solo per i giochi senza immagine su Steam. SteamGridDB richiede una tua chiave gratuita; senza, non viene mai interrogato.",
        "Cada imagem é carregada uma vez e fica na pasta de cache. O app pergunta primeiro à Steam e ao SteamGridDB só para jogos sem imagem na Steam. O SteamGridDB precisa da sua própria chave gratuita; sem ela, nunca é consultado.",
        "Elke afbeelding wordt één keer geladen en blijft in de cachemap. De app vraagt eerst Steam, en SteamGridDB alleen voor spellen zonder afbeelding bij Steam. SteamGridDB heeft je eigen gratis sleutel nodig; zonder sleutel wordt het nooit gevraagd.",
        "Każdy obrazek jest pobierany raz i zostaje w folderze pamięci podręcznej. Najpierw pytany jest Steam, a SteamGridDB tylko o gry, dla których Steam nie ma obrazka. SteamGridDB wymaga własnego darmowego klucza; bez niego nigdy nie jest pytany.",
        "Каждая картинка загружается один раз и остаётся в папке кэша. Сначала запрашивается Steam, а SteamGridDB — только для игр, у которых в Steam нет картинки. Для SteamGridDB нужен ваш собственный бесплатный ключ; без него запросов не будет.",
        "Кожне зображення завантажується один раз і лишається в папці кешу. Спочатку запитується Steam, а SteamGridDB — лише для ігор без зображення у Steam. Для SteamGridDB потрібен ваш власний безкоштовний ключ; без нього запитів не буде.",
        "Her resim bir kez yüklenir ve önbellek klasöründe kalır. Önce Steam'e, yalnızca Steam'de resmi olmayan oyunlar için SteamGridDB'ye sorulur. SteamGridDB için kendi ücretsiz anahtarınız gerekir; anahtar yoksa hiç sorulmaz.",
        "画像は一度だけ読み込まれ、キャッシュフォルダーに保存されます。まずSteamに問い合わせ、Steamに画像がないゲームだけSteamGridDBに問い合わせます。SteamGridDBには自分の無料キーが必要で、キーがなければ問い合わせません。",
        "每张图片只加载一次，并保存在缓存文件夹中。先询问 Steam，只有 Steam 没有图片的游戏才询问 SteamGridDB。SteamGridDB 需要你自己的免费密钥；没有密钥就绝不会询问。",
        "每張圖片只載入一次，並儲存在快取資料夾中。先詢問 Steam，只有 Steam 沒有圖片的遊戲才詢問 SteamGridDB。SteamGridDB 需要你自己的免費金鑰；沒有金鑰就絕不會詢問。",
        "각 이미지는 한 번만 불러와 캐시 폴더에 보관됩니다. 먼저 Steam에 묻고, Steam에 이미지가 없는 게임만 SteamGridDB에 묻습니다. SteamGridDB에는 본인의 무료 키가 필요하며, 키가 없으면 전혀 묻지 않습니다.",
        "تُحمَّل كل صورة مرة واحدة وتبقى في مجلد ذاكرة التخزين المؤقت. يُسأل Steam أولًا، ولا يُسأل SteamGridDB إلا عن الألعاب التي لا صورة لها في Steam. يحتاج SteamGridDB إلى مفتاحك المجاني الخاص، وبدونه لا يُسأل أبدًا.",
        "हर तस्वीर एक बार लोड होती है और कैश फ़ोल्डर में रहती है। पहले Steam से पूछा जाता है, और SteamGridDB से केवल उन गेम के लिए जिनकी तस्वीर Steam के पास नहीं है। SteamGridDB के लिए आपकी अपनी मुफ़्त कुंजी चाहिए; उसके बिना उससे कभी नहीं पूछा जाता।"),
    "pic_library": (
        "Show pictures in the library list", "Bilder in der Bibliotheksliste zeigen", "Afficher les images dans la liste de la bibliothèque",
        "Mostrar imágenes en la lista de la biblioteca", "Mostra le immagini nell'elenco della libreria", "Mostrar imagens na lista da biblioteca",
        "Afbeeldingen in de bibliotheeklijst tonen", "Pokazuj obrazki na liście biblioteki", "Показывать картинки в списке библиотеки",
        "Показувати зображення у списку бібліотеки", "Kütüphane listesinde resimleri göster", "ライブラリ一覧に画像を表示",
        "在库列表中显示图片", "在收藏庫清單中顯示圖片", "라이브러리 목록에 이미지 표시", "عرض الصور في قائمة المكتبة", "लाइब्रेरी सूची में तस्वीरें दिखाएँ"),
    "pic_library_hint": (
        "Only pictures of the rows you are looking at are loaded.", "Geladen werden nur Bilder der Zeilen, die du gerade siehst.",
        "Seules les images des lignes affichées sont chargées.", "Solo se cargan las imágenes de las filas que estás viendo.",
        "Vengono caricate solo le immagini delle righe visibili.", "Só são carregadas as imagens das linhas que você está vendo.",
        "Alleen afbeeldingen van zichtbare rijen worden geladen.", "Pobierane są tylko obrazki widocznych wierszy.",
        "Загружаются только картинки видимых строк.", "Завантажуються лише зображення видимих рядків.",
        "Yalnızca o an görünen satırların resimleri yüklenir.", "表示中の行の画像だけを読み込みます。",
        "只加载当前可见行的图片。", "只載入目前可見列的圖片。", "지금 보이는 행의 이미지만 불러옵니다.",
        "تُحمَّل صور الصفوف الظاهرة فقط.", "केवल दिख रही पंक्तियों की तस्वीरें लोड होती हैं।"),
    "pic_steam_lookup": (
        "Look up the picture of newer games at Steam", "Bilder neuerer Spiele bei Steam nachschlagen", "Chercher chez Steam l'image des jeux récents",
        "Buscar en Steam la imagen de juegos recientes", "Cerca su Steam l'immagine dei giochi recenti", "Procurar na Steam a imagem de jogos recentes",
        "Afbeelding van nieuwere spellen bij Steam opzoeken", "Wyszukuj w Steam obrazki nowszych gier", "Искать картинки новых игр в Steam",
        "Шукати зображення новіших ігор у Steam", "Yeni oyunların resmini Steam'de ara", "新しいゲームの画像をSteamで調べる",
        "在 Steam 查找较新游戏的图片", "在 Steam 查找較新遊戲的圖片", "최신 게임의 이미지를 Steam에서 찾기", "البحث في Steam عن صور الألعاب الأحدث", "नए गेम की तस्वीर Steam पर खोजें"),
    "pic_sgdb": (
        "Fill the gaps from SteamGridDB", "Lücken aus SteamGridDB füllen", "Combler les manques avec SteamGridDB", "Completar lo que falta con SteamGridDB",
        "Colma le lacune con SteamGridDB", "Preencher as lacunas com o SteamGridDB", "Gaten vullen vanuit SteamGridDB", "Uzupełniaj braki z SteamGridDB",
        "Заполнять пробелы из SteamGridDB", "Заповнювати прогалини зі SteamGridDB", "Eksikleri SteamGridDB'den tamamla", "足りない画像をSteamGridDBで補う",
        "用 SteamGridDB 补全缺失图片", "用 SteamGridDB 補齊缺少的圖片", "빠진 이미지를 SteamGridDB에서 채우기", "سد النقص من SteamGridDB", "कमी SteamGridDB से पूरी करें"),
    "sgdb_key": (
        "SteamGridDB key", "SteamGridDB-Schlüssel", "Clé SteamGridDB", "Clave de SteamGridDB", "Chiave SteamGridDB", "Chave do SteamGridDB",
        "SteamGridDB-sleutel", "Klucz SteamGridDB", "Ключ SteamGridDB", "Ключ SteamGridDB", "SteamGridDB anahtarı", "SteamGridDBのキー",
        "SteamGridDB 密钥", "SteamGridDB 金鑰", "SteamGridDB 키", "مفتاح SteamGridDB", "SteamGridDB कुंजी"),
    "sgdb_key_hint": (
        "Free: sign in there with Steam and copy the key from the API page. It is stored encrypted.",
        "Kostenlos: dort mit Steam anmelden und den Schlüssel von der API-Seite kopieren. Er wird verschlüsselt gespeichert.",
        "Gratuit : connectez-vous là-bas avec Steam et copiez la clé de la page API. Elle est enregistrée chiffrée.",
        "Gratis: inicia sesión allí con Steam y copia la clave de la página de API. Se guarda cifrada.",
        "Gratis: accedi lì con Steam e copia la chiave dalla pagina API. Viene salvata cifrata.",
        "Grátis: entre lá com a Steam e copie a chave da página de API. Ela é salva criptografada.",
        "Gratis: log daar in met Steam en kopieer de sleutel van de API-pagina. Hij wordt versleuteld opgeslagen.",
        "Za darmo: zaloguj się tam przez Steam i skopiuj klucz ze strony API. Jest zapisywany w postaci zaszyfrowanej.",
        "Бесплатно: войдите там через Steam и скопируйте ключ со страницы API. Он хранится в зашифрованном виде.",
        "Безкоштовно: увійдіть там через Steam і скопіюйте ключ зі сторінки API. Він зберігається зашифрованим.",
        "Ücretsiz: orada Steam ile giriş yapın ve anahtarı API sayfasından kopyalayın. Şifreli olarak saklanır.",
        "無料：Steamでログインし、APIページからキーをコピーします。暗号化して保存されます。",
        "免费：在该网站用 Steam 登录，并从 API 页面复制密钥。密钥会加密保存。",
        "免費：在該網站用 Steam 登入，並從 API 頁面複製金鑰。金鑰會加密儲存。",
        "무료: 그곳에 Steam으로 로그인한 뒤 API 페이지에서 키를 복사하세요. 암호화되어 저장됩니다.",
        "مجاني: سجّل الدخول هناك عبر Steam وانسخ المفتاح من صفحة API. يُحفظ مشفرًا.",
        "मुफ़्त: वहाँ Steam से साइन इन करें और API पेज से कुंजी कॉपी करें। यह एन्क्रिप्ट करके सहेजी जाती है।"),
    "sgdb_get_key": (
        "Get a key", "Schlüssel holen", "Obtenir une clé", "Obtener una clave", "Ottieni una chiave", "Obter uma chave", "Sleutel ophalen", "Pobierz klucz",
        "Получить ключ", "Отримати ключ", "Anahtar al", "キーを取得", "获取密钥", "取得金鑰", "키 받기", "الحصول على مفتاح", "कुंजी पाएँ"),
    "pic_sgdb_style": (
        "Style of SteamGridDB pictures", "Stil der SteamGridDB-Bilder", "Style des images SteamGridDB", "Estilo de las imágenes de SteamGridDB",
        "Stile delle immagini SteamGridDB", "Estilo das imagens do SteamGridDB", "Stijl van SteamGridDB-afbeeldingen", "Styl obrazków SteamGridDB",
        "Стиль картинок SteamGridDB", "Стиль зображень SteamGridDB", "SteamGridDB resimlerinin tarzı", "SteamGridDB画像のスタイル",
        "SteamGridDB 图片的风格", "SteamGridDB 圖片的風格", "SteamGridDB 이미지 스타일", "نمط صور SteamGridDB", "SteamGridDB तस्वीरों की शैली"),
    "pic_style_any": (
        "Best rated, any style", "Am besten bewertet, egal welcher Stil", "Les mieux notées, tous styles", "Mejor valoradas, cualquier estilo",
        "Più votate, qualsiasi stile", "Mais bem avaliadas, qualquer estilo", "Best beoordeeld, elke stijl", "Najwyżej oceniane, dowolny styl",
        "С лучшей оценкой, любой стиль", "З найкращою оцінкою, будь-який стиль", "En yüksek puanlı, her tarz", "評価の高い順、スタイル不問",
        "评分最高，任意风格", "評分最高，任意風格", "평점이 가장 높은 이미지, 모든 스타일", "الأعلى تقييمًا بأي نمط", "सबसे अच्छी रेटिंग, कोई भी शैली"),
    "pic_style_alternate": (
        "Other artwork", "Andere Grafik", "Autre illustration", "Otra ilustración", "Altra grafica", "Outra arte", "Ander artwork", "Inna grafika",
        "Другой арт", "Інша графіка", "Farklı görsel", "別のアートワーク", "其他美术图", "其他美術圖", "다른 아트워크", "رسم آخر", "दूसरी आर्टवर्क"),
    "pic_style_blurred": (
        "Blurred background", "Unscharfer Hintergrund", "Arrière-plan flou", "Fondo desenfocado", "Sfondo sfocato", "Fundo desfocado", "Vage achtergrond", "Rozmyte tło",
        "Размытый фон", "Розмитий фон", "Bulanık arka plan", "ぼかした背景", "模糊背景", "模糊背景", "흐린 배경", "خلفية ضبابية", "धुंधली पृष्ठभूमि"),
    "pic_style_white_logo": (
        "White logo", "Weißes Logo", "Logo blanc", "Logo blanco", "Logo bianco", "Logo branco", "Wit logo", "Białe logo",
        "Белый логотип", "Білий логотип", "Beyaz logo", "白いロゴ", "白色标志", "白色標誌", "흰색 로고", "شعار أبيض", "सफ़ेद लोगो"),
    "pic_style_material": (
        "Flat and simple", "Flach und schlicht", "Plat et sobre", "Plano y sencillo", "Piatto e semplice", "Plano e simples", "Vlak en eenvoudig", "Płaski i prosty",
        "Плоский и простой", "Плаский і простий", "Düz ve sade", "フラットでシンプル", "扁平简洁", "扁平簡潔", "플랫하고 단순함", "مسطح وبسيط", "सपाट और सादा"),
    "pic_style_no_logo": (
        "Without logo", "Ohne Logo", "Sans logo", "Sin logo", "Senza logo", "Sem logo", "Zonder logo", "Bez logo",
        "Без логотипа", "Без логотипа", "Logosuz", "ロゴなし", "无标志", "無標誌", "로고 없음", "بدون شعار", "बिना लोगो"),
    "pic_sgdb_humor": (
        "Allow joke pictures", "Scherzbilder erlauben", "Autoriser les images humoristiques", "Permitir imágenes de broma", "Consenti immagini scherzose", "Permitir imagens de piada",
        "Grappige afbeeldingen toestaan", "Zezwalaj na żartobliwe obrazki", "Разрешить шуточные картинки", "Дозволити жартівливі зображення", "Şaka resimlerine izin ver", "ジョーク画像を許可",
        "允许搞笑图片", "允許搞笑圖片", "장난 이미지 허용", "السماح بالصور الهزلية", "मज़ाकिया तस्वीरों की अनुमति दें"),
    "pic_sgdb_nsfw": (
        "Allow pictures marked as adult", "Als „ab 18“ markierte Bilder erlauben", "Autoriser les images marquées pour adultes", "Permitir imágenes marcadas para adultos",
        "Consenti immagini contrassegnate per adulti", "Permitir imagens marcadas como adultas", "Als 18+ gemarkeerde afbeeldingen toestaan", "Zezwalaj na obrazki oznaczone jako dla dorosłych",
        "Разрешить картинки с пометкой 18+", "Дозволити зображення з позначкою 18+", "Yetişkin olarak işaretlenen resimlere izin ver", "成人向けと表示された画像を許可",
        "允许标记为成人的图片", "允許標記為成人的圖片", "성인용으로 표시된 이미지 허용", "السماح بالصور المصنفة للبالغين", "वयस्क चिह्नित तस्वीरों की अनुमति दें"),
    "pic_retry_days": (
        "Search again for missing pictures after (days)", "Fehlende Bilder erneut suchen nach (Tagen)", "Rechercher à nouveau les images manquantes après (jours)",
        "Volver a buscar imágenes que faltan tras (días)", "Cerca di nuovo le immagini mancanti dopo (giorni)", "Procurar de novo imagens ausentes após (dias)",
        "Ontbrekende afbeeldingen opnieuw zoeken na (dagen)", "Szukaj ponownie brakujących obrazków po (dniach)", "Искать недостающие картинки снова через (дней)",
        "Шукати відсутні зображення знову через (днів)", "Eksik resimleri yeniden arama süresi (gün)", "見つからない画像を再検索するまでの日数",
        "多少天后重新查找缺失图片", "多少天後重新查找缺少的圖片", "빠진 이미지를 다시 찾는 간격(일)", "إعادة البحث عن الصور الناقصة بعد (أيام)", "गायब तस्वीरें फिर खोजें, इतने दिन बाद"),
    "pic_retry_now": (
        "Search missing again now", "Fehlende jetzt erneut suchen", "Rechercher les manquantes maintenant", "Buscar ahora las que faltan", "Cerca ora le mancanti", "Procurar as ausentes agora",
        "Ontbrekende nu opnieuw zoeken", "Szukaj brakujących teraz", "Искать недостающие сейчас", "Шукати відсутні зараз", "Eksikleri şimdi yeniden ara", "見つからない画像を今すぐ再検索",
        "立即重新查找缺失图片", "立即重新查找缺少的圖片", "빠진 이미지 지금 다시 찾기", "البحث عن الناقص الآن", "गायब तस्वीरें अभी फिर खोजें"),
    "pic_clear": (
        "Delete all pictures", "Alle Bilder löschen", "Supprimer toutes les images", "Eliminar todas las imágenes", "Elimina tutte le immagini", "Excluir todas as imagens",
        "Alle afbeeldingen verwijderen", "Usuń wszystkie obrazki", "Удалить все картинки", "Видалити всі зображення", "Tüm resimleri sil", "すべての画像を削除",
        "删除所有图片", "刪除所有圖片", "모든 이미지 삭제", "حذف كل الصور", "सभी तस्वीरें हटाएँ"),
    "pic_state": (
        "{files} pictures ({size}), {sgdb} of them from SteamGridDB. No picture found: {missing}.", "{files} Bilder ({size}), davon {sgdb} von SteamGridDB. Ohne Treffer: {missing}.",
        "{files} images ({size}), dont {sgdb} de SteamGridDB. Sans résultat : {missing}.", "{files} imágenes ({size}), {sgdb} de SteamGridDB. Sin resultado: {missing}.",
        "{files} immagini ({size}), di cui {sgdb} da SteamGridDB. Senza risultato: {missing}.", "{files} imagens ({size}), {sgdb} do SteamGridDB. Sem resultado: {missing}.",
        "{files} afbeeldingen ({size}), waarvan {sgdb} van SteamGridDB. Niets gevonden: {missing}.", "Obrazki: {files} ({size}), w tym z SteamGridDB: {sgdb}. Bez wyniku: {missing}.",
        "Картинок: {files} ({size}), из них с SteamGridDB: {sgdb}. Не найдено: {missing}.", "Зображень: {files} ({size}), з них зі SteamGridDB: {sgdb}. Не знайдено: {missing}.",
        "{files} resim ({size}), {sgdb} tanesi SteamGridDB'den. Bulunamayan: {missing}.", "画像 {files} 件（{size}）、うちSteamGridDB {sgdb} 件。見つからず：{missing} 件。",
        "{files} 张图片（{size}），其中 {sgdb} 张来自 SteamGridDB。未找到：{missing}。", "{files} 張圖片（{size}），其中 {sgdb} 張來自 SteamGridDB。未找到：{missing}。",
        "이미지 {files}개({size}), 그중 SteamGridDB {sgdb}개. 찾지 못함: {missing}개.", "الصور: {files} ({size})، منها من SteamGridDB: {sgdb}. لم يُعثر عليها: {missing}.",
        "{files} तस्वीरें ({size}), जिनमें {sgdb} SteamGridDB से। नहीं मिलीं: {missing}।"),
    "pic_err_key": (
        "SteamGridDB does not accept this key. Please check it.", "SteamGridDB nimmt diesen Schlüssel nicht an. Bitte prüfen.", "SteamGridDB refuse cette clé. Veuillez la vérifier.",
        "SteamGridDB no acepta esta clave. Compruébala.", "SteamGridDB non accetta questa chiave. Controllala.", "O SteamGridDB não aceita esta chave. Verifique-a.",
        "SteamGridDB accepteert deze sleutel niet. Controleer hem.", "SteamGridDB nie akceptuje tego klucza. Sprawdź go.", "SteamGridDB не принимает этот ключ. Проверьте его.",
        "SteamGridDB не приймає цей ключ. Перевірте його.", "SteamGridDB bu anahtarı kabul etmiyor. Lütfen kontrol edin.", "SteamGridDBがこのキーを受け付けません。確認してください。",
        "SteamGridDB 不接受此密钥，请检查。", "SteamGridDB 不接受此金鑰，請檢查。", "SteamGridDB가 이 키를 받아들이지 않습니다. 확인하세요.", "لا يقبل SteamGridDB هذا المفتاح. يُرجى التحقق منه.", "SteamGridDB यह कुंजी स्वीकार नहीं करता। कृपया जाँचें।"),
    "pic_by": (
        "Picture: {name} (SteamGridDB)", "Bild: {name} (SteamGridDB)", "Image : {name} (SteamGridDB)", "Imagen: {name} (SteamGridDB)", "Immagine: {name} (SteamGridDB)", "Imagem: {name} (SteamGridDB)",
        "Afbeelding: {name} (SteamGridDB)", "Obrazek: {name} (SteamGridDB)", "Картинка: {name} (SteamGridDB)", "Зображення: {name} (SteamGridDB)", "Resim: {name} (SteamGridDB)", "画像：{name}（SteamGridDB）",
        "图片：{name}（SteamGridDB）", "圖片：{name}（SteamGridDB）", "이미지: {name} (SteamGridDB)", "الصورة: {name} (SteamGridDB)", "तस्वीर: {name} (SteamGridDB)"),
    "qr_missing": (
        "The QR code cannot be drawn because the Python package {package} is missing. The link works without it.",
        "Der QR-Code kann nicht gezeichnet werden, weil das Python-Paket {package} fehlt. Der Link geht auch ohne.",
        "Le code QR ne peut pas être dessiné, car le paquet Python {package} manque. Le lien fonctionne sans lui.",
        "No se puede dibujar el código QR porque falta el paquete de Python {package}. El enlace funciona sin él.",
        "Il codice QR non può essere disegnato perché manca il pacchetto Python {package}. Il link funziona anche senza.",
        "O código QR não pode ser desenhado porque falta o pacote Python {package}. O link funciona sem ele.",
        "De QR-code kan niet worden getekend omdat het Python-pakket {package} ontbreekt. De link werkt ook zonder.",
        "Nie można narysować kodu QR, bo brakuje pakietu Pythona {package}. Link działa bez niego.",
        "QR-код нельзя нарисовать: нет пакета Python {package}. Ссылка работает и без него.",
        "QR-код не можна намалювати: немає пакета Python {package}. Посилання працює і без нього.",
        "{package} adlı Python paketi eksik olduğu için QR kodu çizilemiyor. Bağlantı onsuz da çalışır.",
        "Pythonパッケージ {package} がないため、QRコードを表示できません。リンクはそのまま使えます。",
        "缺少 Python 包 {package}，无法绘制二维码。链接仍可使用。", "缺少 Python 套件 {package}，無法繪製 QR 碼。連結仍可使用。",
        "Python 패키지 {package}이(가) 없어 QR 코드를 그릴 수 없습니다. 링크는 그대로 사용할 수 있습니다.",
        "لا يمكن رسم رمز QR لأن حزمة Python‏ {package} غير موجودة. يعمل الرابط بدونها.",
        "QR कोड नहीं बन सकता क्योंकि Python पैकेज {package} नहीं है। लिंक इसके बिना भी काम करता है।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
