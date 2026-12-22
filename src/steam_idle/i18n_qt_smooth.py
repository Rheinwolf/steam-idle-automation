"""Texts of the scroll and picture memory options (v4.1.5) in all 17 languages, merged into
:data:`i18n_qt.TEXTS`. One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

from .i18n_pictures import LANGS

_ROWS = {
    "qt_scroll_style": (
        "Feel of the glide", "Gefühl beim Gleiten", "Sensation du glissement", "Sensación del deslizamiento",
        "Sensazione dello scorrimento", "Sensação do deslizamento", "Gevoel bij het glijden", "Odczucie płynięcia",
        "Характер скольжения", "Характер ковзання", "Kayma hissi", "スクロールの感触", "滑动手感", "滑動手感",
        "스크롤 느낌", "إحساس الانزلاق", "स्क्रॉल का एहसास"),
    "qt_scroll_style_direct": (
        "Starts at once, ends gently (recommended)", "Startet sofort, endet sanft (empfohlen)",
        "Démarre aussitôt, finit en douceur (recommandé)", "Empieza al instante, termina suave (recomendado)",
        "Parte subito, finisce dolcemente (consigliato)", "Começa na hora, termina suave (recomendado)",
        "Start meteen, eindigt zacht (aanbevolen)", "Rusza od razu, kończy łagodnie (zalecane)",
        "Сразу начинает, мягко останавливается (рекомендуется)", "Одразу починає, м'яко зупиняється (рекомендовано)",
        "Hemen başlar, yumuşak biter (önerilir)", "すぐ動き出し、なめらかに止まる（推奨）", "立即开始，柔和停下（推荐）",
        "立即開始，柔和停下（建議）", "바로 시작하고 부드럽게 멈춤(권장)", "يبدأ فورًا وينتهي بلطف (موصى به)",
        "तुरंत शुरू, धीरे से रुकता है (अनुशंसित)"),
    "qt_scroll_style_soft": (
        "Starts and ends gently", "Startet und endet sanft", "Démarre et finit en douceur", "Empieza y termina suave",
        "Parte e finisce dolcemente", "Começa e termina suave", "Start en eindigt zacht", "Rusza i kończy łagodnie",
        "Мягко начинает и останавливается", "М'яко починає і зупиняється", "Yumuşak başlar ve biter",
        "なめらかに動き出し、なめらかに止まる", "柔和开始，柔和停下", "柔和開始，柔和停下", "부드럽게 시작하고 멈춤",
        "يبدأ وينتهي بلطف", "धीरे से शुरू और धीरे से रुकता है"),
    "qt_row_cache": (
        "Keep drawn rows ready (smoother scrolling, recommended)", "Gezeichnete Zeilen bereithalten (flüssigeres Scrollen, empfohlen)",
        "Garder les lignes dessinées prêtes (défilement plus fluide, recommandé)",
        "Mantener listas las filas dibujadas (desplazamiento más fluido, recomendado)",
        "Tieni pronte le righe disegnate (scorrimento più fluido, consigliato)",
        "Manter as linhas desenhadas prontas (rolagem mais fluida, recomendado)",
        "Getekende regels klaarhouden (vloeiender scrollen, aanbevolen)",
        "Trzymaj narysowane wiersze w gotowości (płynniejsze przewijanie, zalecane)",
        "Держать нарисованные строки наготове (плавнее прокрутка, рекомендуется)",
        "Тримати намальовані рядки напоготові (плавніше прокручування, рекомендовано)",
        "Çizilen satırları hazır tut (daha akıcı kaydırma, önerilir)", "描画済みの行を保持する（スクロールがなめらか、推奨）",
        "保留已绘制的行（滚动更流畅，推荐）", "保留已繪製的列（捲動更流暢，建議）", "그린 행을 준비해 두기(더 부드러운 스크롤, 권장)",
        "إبقاء الصفوف المرسومة جاهزة (تمرير أكثر سلاسة، موصى به)", "बनी हुई पंक्तियाँ तैयार रखें (और स्मूद स्क्रॉल, अनुशंसित)"),
    "qt_pic_first": (
        "Saved pictures come from the cache folder; the rows you are looking at come first.",
        "Gespeicherte Bilder kommen aus dem Cache-Ordner, zuerst die Zeilen, die du gerade siehst.",
        "Les images enregistrées viennent du dossier de cache, d'abord celles des lignes visibles.",
        "Las imágenes guardadas vienen de la carpeta de caché; primero las filas que estás viendo.",
        "Le immagini salvate arrivano dalla cartella della cache, prima quelle delle righe visibili.",
        "As imagens salvas vêm da pasta de cache; primeiro as linhas que você está vendo.",
        "Opgeslagen afbeeldingen komen uit de cachemap; de regels die je ziet eerst.",
        "Zapisane obrazki pochodzą z folderu pamięci podręcznej, najpierw te z widocznych wierszy.",
        "Сохранённые картинки берутся из папки кэша, сначала для видимых строк.",
        "Збережені зображення беруться з папки кешу, спершу для видимих рядків.",
        "Kayıtlı resimler önbellek klasöründen gelir; önce gördüğün satırlar.",
        "保存済みの画像はキャッシュフォルダーから、表示中の行を優先して読み込みます。", "已保存的图片来自缓存文件夹，优先加载你正在看的行。",
        "已儲存的圖片來自快取資料夾，優先載入你正在看的列。", "저장된 이미지는 캐시 폴더에서 가져오며, 보고 있는 행이 먼저입니다.",
        "تأتي الصور المحفوظة من مجلد ذاكرة التخزين المؤقت، والصفوف التي تراها أولًا.",
        "सहेजी गई तस्वीरें कैश फ़ोल्डर से आती हैं; जो पंक्तियाँ आप देख रहे हैं वे पहले।"),
    "qt_pic_preload": (
        "Read all saved pictures into memory after the start (recommended)",
        "Nach dem Start alle gespeicherten Bilder in den Arbeitsspeicher holen (empfohlen)",
        "Charger toutes les images enregistrées en mémoire après le démarrage (recommandé)",
        "Cargar todas las imágenes guardadas en la memoria tras el inicio (recomendado)",
        "Carica in memoria tutte le immagini salvate dopo l'avvio (consigliato)",
        "Carregar todas as imagens salvas na memória após o início (recomendado)",
        "Alle opgeslagen afbeeldingen na de start in het geheugen laden (aanbevolen)",
        "Po uruchomieniu wczytaj wszystkie zapisane obrazki do pamięci (zalecane)",
        "После запуска загружать все сохранённые картинки в память (рекомендуется)",
        "Після запуску завантажувати всі збережені зображення в пам'ять (рекомендовано)",
        "Başlangıçtan sonra kayıtlı tüm resimleri belleğe al (önerilir)", "起動後に保存済みの画像をすべてメモリに読み込む（推奨）",
        "启动后将所有已保存的图片读入内存（推荐）", "啟動後將所有已儲存的圖片讀入記憶體（建議）", "시작 후 저장된 이미지를 모두 메모리에 불러오기(권장)",
        "تحميل كل الصور المحفوظة إلى الذاكرة بعد البدء (موصى به)", "शुरू होने के बाद सभी सहेजी गई तस्वीरें मेमोरी में लाएँ (अनुशंसित)"),
    "qt_pic_prefetch": (
        "Quietly fetch missing pictures of the whole library from Steam (recommended)",
        "Fehlende Bilder der ganzen Bibliothek nebenbei von Steam holen (empfohlen)",
        "Récupérer discrètement chez Steam les images manquantes de toute la bibliothèque (recommandé)",
        "Traer de Steam en segundo plano las imágenes que faltan de toda la biblioteca (recomendado)",
        "Scarica in background da Steam le immagini mancanti di tutta la libreria (consigliato)",
        "Buscar da Steam em segundo plano as imagens que faltam de toda a biblioteca (recomendado)",
        "Ontbrekende afbeeldingen van de hele bibliotheek rustig bij Steam ophalen (aanbevolen)",
        "Pobieraj w tle ze Steam brakujące obrazki całej biblioteki (zalecane)",
        "В фоне загружать из Steam недостающие картинки всей библиотеки (рекомендуется)",
        "У фоні завантажувати зі Steam відсутні зображення всієї бібліотеки (рекомендовано)",
        "Tüm kütüphanenin eksik resimlerini arka planda Steam'den al (önerilir)",
        "ライブラリ全体の足りない画像をバックグラウンドでSteamから取得する（推奨）", "在后台从 Steam 获取整个库缺少的图片（推荐）",
        "在背景從 Steam 取得整個收藏庫缺少的圖片（建議）", "전체 라이브러리의 없는 이미지를 백그라운드에서 Steam에서 가져오기(권장)",
        "جلب الصور الناقصة للمكتبة كلها من Steam في الخلفية (موصى به)",
        "पूरी लाइब्रेरी की छूटी हुई तस्वीरें बैकग्राउंड में Steam से लाएँ (अनुशंसित)"),
    "qt_pic_memory_mb": (
        "Memory for pictures (MB, 256 recommended)", "Arbeitsspeicher für Bilder (MB, 256 empfohlen)",
        "Mémoire pour les images (Mo, 256 recommandé)", "Memoria para imágenes (MB, 256 recomendado)",
        "Memoria per le immagini (MB, 256 consigliato)", "Memória para imagens (MB, 256 recomendado)",
        "Geheugen voor afbeeldingen (MB, 256 aanbevolen)", "Pamięć na obrazki (MB, zalecane 256)",
        "Память для картинок (МБ, рекомендуется 256)", "Пам'ять для зображень (МБ, рекомендовано 256)",
        "Resimler için bellek (MB, 256 önerilir)", "画像用メモリ（MB、推奨256）", "图片占用内存（MB，推荐 256）",
        "圖片佔用記憶體（MB，建議 256）", "이미지용 메모리(MB, 256 권장)", "ذاكرة الصور (ميغابايت، 256 موصى به)",
        "तस्वीरों के लिए मेमोरी (MB, 256 अनुशंसित)"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
