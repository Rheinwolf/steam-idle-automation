"""Texts of the sorted navigation, the settings areas and the zoom (v4.2.2) in all 17 languages, merged into
:data:`i18n_qt.TEXTS`. One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

from .i18n_pictures import LANGS

_ROWS = {
    "nav_idle": (
        "Idling", "Idlen", "Idle", "Idle", "Idle", "Idle", "Idlen", "Idlowanie", "Фарм часов", "Фарм годин", "Idle",
        "放置", "挂机", "掛機", "방치", "الخمول", "आइडलिंग"),
    "nav_games": (
        "Games", "Spiele", "Jeux", "Juegos", "Giochi", "Jogos", "Games", "Gry", "Игры", "Ігри", "Oyunlar", "ゲーム",
        "游戏", "遊戲", "게임", "الألعاب", "गेम"),
    "nav_insight": (
        "Results", "Auswertung", "Bilan", "Resultados", "Risultati", "Resultados", "Overzicht", "Wyniki", "Итоги",
        "Підсумки", "Sonuçlar", "結果", "结果", "結果", "결과", "النتائج", "परिणाम"),
    "set_area_account": (
        "Account", "Konto", "Compte", "Cuenta", "Account", "Conta", "Account", "Konto", "Аккаунт", "Акаунт", "Hesap",
        "アカウント", "账户", "帳戶", "계정", "الحساب", "खाता"),
    "set_area_library": (
        "Library", "Bibliothek", "Bibliothèque", "Biblioteca", "Libreria", "Biblioteca", "Bibliotheek", "Biblioteka",
        "Библиотека", "Бібліотека", "Kitaplık", "ライブラリ", "库", "收藏庫", "라이브러리", "المكتبة", "लाइब्रेरी"),
    "set_area_program": (
        "Program", "Programm", "Programme", "Programa", "Programma", "Programa", "Programma", "Program", "Программа",
        "Програма", "Program", "プログラム", "程序", "程式", "프로그램", "البرنامج", "प्रोग्राम"),
    "set_area_access": (
        "Access from outside", "Zugriff von außen", "Accès externe", "Acceso externo", "Accesso esterno",
        "Acesso externo", "Toegang van buiten", "Dostęp z zewnątrz", "Внешний доступ", "Зовнішній доступ",
        "Dışarıdan erişim", "外部からのアクセス", "外部访问", "外部存取", "외부 접근", "الوصول من الخارج", "बाहर से पहुँच"),
    "set_general": (
        "General", "Allgemein", "Général", "General", "Generale", "Geral", "Algemeen", "Ogólne", "Общие", "Загальні",
        "Genel", "全般", "常规", "一般", "일반", "عام", "सामान्य"),
    "set_updates": (
        "Updates", "Updates", "Mises à jour", "Actualizaciones", "Aggiornamenti", "Atualizações", "Updates",
        "Aktualizacje", "Обновления", "Оновлення", "Güncellemeler", "アップデート", "更新", "更新", "업데이트", "التحديثات",
        "अपडेट"),
    "qt_zoom": (
        "Zoom", "Zoom", "Zoom", "Zoom", "Zoom", "Zoom", "Zoom", "Powiększenie", "Масштаб", "Масштаб", "Yakınlaştırma",
        "ズーム", "缩放", "縮放", "확대/축소", "التكبير", "ज़ूम"),
    "qt_list_zoom": (
        "Zoom of the lists (percent)", "Zoom der Listen (Prozent)", "Zoom des listes (pour cent)",
        "Zoom de las listas (por ciento)", "Zoom degli elenchi (percento)", "Zoom das listas (por cento)",
        "Zoom van de lijsten (procent)", "Powiększenie list (procent)", "Масштаб списков (в процентах)",
        "Масштаб списків (у відсотках)", "Listelerin yakınlaştırması (yüzde)", "リストのズーム（%）", "列表缩放（百分比）",
        "清單縮放（百分比）", "목록 확대/축소(%)", "تكبير القوائم (بالمئة)", "सूचियों का ज़ूम (प्रतिशत)"),
    "qt_list_zoom_hint": (
        "Rows, text and pictures. Also with Ctrl + mouse wheel, Ctrl + and Ctrl −. Ctrl 0 goes back.",
        "Zeilen, Text und Bilder. Geht auch mit Strg + Mausrad, Strg + und Strg −. Strg 0 stellt zurück.",
        "Lignes, texte et images. Aussi avec Ctrl + molette, Ctrl + et Ctrl −. Ctrl 0 rétablit.",
        "Filas, texto e imágenes. También con Ctrl + rueda, Ctrl + y Ctrl −. Ctrl 0 lo restablece.",
        "Righe, testo e immagini. Anche con Ctrl + rotellina, Ctrl + e Ctrl −. Ctrl 0 ripristina.",
        "Linhas, texto e imagens. Também com Ctrl + roda do mouse, Ctrl + e Ctrl −. Ctrl 0 restaura.",
        "Rijen, tekst en afbeeldingen. Ook met Ctrl + muiswiel, Ctrl + en Ctrl −. Ctrl 0 zet terug.",
        "Wiersze, tekst i obrazki. Także Ctrl + kółko myszy, Ctrl + i Ctrl −. Ctrl 0 przywraca.",
        "Строки, текст и картинки. Также Ctrl + колесо мыши, Ctrl + и Ctrl −. Ctrl 0 сбрасывает.",
        "Рядки, текст і зображення. Також Ctrl + коліщатко, Ctrl + і Ctrl −. Ctrl 0 скидає.",
        "Satırlar, yazı ve resimler. Ctrl + fare tekerleği, Ctrl + ve Ctrl − ile de olur. Ctrl 0 geri alır.",
        "行、文字、画像。Ctrl + マウスホイール、Ctrl +、Ctrl − でも変更できます。Ctrl 0 で元に戻ります。",
        "行、文字和图片。也可用 Ctrl + 鼠标滚轮、Ctrl + 和 Ctrl −。Ctrl 0 恢复。",
        "列、文字和圖片。也可用 Ctrl + 滑鼠滾輪、Ctrl + 和 Ctrl −。Ctrl 0 還原。",
        "행, 글자, 그림. Ctrl + 마우스 휠, Ctrl +, Ctrl −로도 됩니다. Ctrl 0은 되돌립니다.",
        "الصفوف والنص والصور. أيضًا عبر Ctrl + عجلة الفأرة وCtrl + وCtrl −. ‏Ctrl 0 للاستعادة.",
        "पंक्तियाँ, टेक्स्ट और चित्र। Ctrl + माउस व्हील, Ctrl + और Ctrl − से भी। Ctrl 0 वापस लाता है।"),
    "qt_ui_zoom": (
        "Zoom of the whole window", "Zoom des ganzen Fensters", "Zoom de toute la fenêtre", "Zoom de toda la ventana",
        "Zoom di tutta la finestra", "Zoom da janela inteira", "Zoom van het hele venster",
        "Powiększenie całego okna", "Масштаб всего окна", "Масштаб усього вікна", "Tüm pencerenin yakınlaştırması",
        "ウィンドウ全体のズーム", "整个窗口的缩放", "整個視窗的縮放", "창 전체 확대/축소", "تكبير النافذة كلها",
        "पूरी विंडो का ज़ूम"),
    "qt_ui_zoom_hint": (
        "Everything gets larger or smaller: menu, buttons, cards and lists. Counts after a restart.",
        "Alles wird größer oder kleiner: Menü, Knöpfe, Karten und Listen. Gilt nach einem Neustart.",
        "Tout s’agrandit ou se réduit : menu, boutons, cartes et listes. Valable après un redémarrage.",
        "Todo se agranda o se reduce: menú, botones, tarjetas y listas. Vale tras reiniciar.",
        "Tutto diventa più grande o più piccolo: menu, pulsanti, schede ed elenchi. Vale dopo un riavvio.",
        "Tudo fica maior ou menor: menu, botões, cartões e listas. Vale após reiniciar.",
        "Alles wordt groter of kleiner: menu, knoppen, kaarten en lijsten. Geldt na een herstart.",
        "Wszystko staje się większe lub mniejsze: menu, przyciski, karty i listy. Działa po ponownym uruchomieniu.",
        "Всё становится крупнее или мельче: меню, кнопки, карточки и списки. Действует после перезапуска.",
        "Усе стає більшим або меншим: меню, кнопки, картки та списки. Діє після перезапуску.",
        "Her şey büyür veya küçülür: menü, düğmeler, kartlar ve listeler. Yeniden başlatınca geçerli olur.",
        "メニュー、ボタン、カード、リストのすべてが拡大・縮小します。再起動後に有効です。",
        "菜单、按钮、卡片和列表全部变大或变小。重启后生效。", "選單、按鈕、卡片和清單全部變大或變小。重新啟動後生效。",
        "메뉴, 버튼, 카드, 목록이 모두 커지거나 작아집니다. 다시 시작하면 적용됩니다.",
        "يكبر كل شيء أو يصغر: القائمة والأزرار والبطاقات والقوائم. يسري بعد إعادة التشغيل.",
        "सब कुछ बड़ा या छोटा होता है: मेनू, बटन, कार्ड और सूचियाँ। रीस्टार्ट के बाद लागू।"),
    "qt_ui_zoom_ask": (
        "Restart now with {value} %? Running games keep running.",
        "Jetzt mit {value} % neu starten? Laufende Spiele laufen weiter.",
        "Redémarrer maintenant à {value} % ? Les jeux en cours continuent.",
        "¿Reiniciar ahora con {value} %? Los juegos en marcha continúan.",
        "Riavviare ora al {value} %? I giochi in corso continuano.",
        "Reiniciar agora com {value} %? Os jogos em execução continuam.",
        "Nu opnieuw starten met {value} %? Lopende games gaan door.",
        "Uruchomić teraz ponownie z {value} %? Działające gry działają dalej.",
        "Перезапустить сейчас с {value} %? Запущенные игры продолжат работать.",
        "Перезапустити зараз із {value} %? Запущені ігри працюватимуть далі.",
        "Şimdi %{value} ile yeniden başlatılsın mı? Çalışan oyunlar devam eder.",
        "{value} % で今すぐ再起動しますか？実行中のゲームはそのまま続きます。", "现在以 {value} % 重启吗？正在运行的游戏会继续。",
        "現在以 {value} % 重新啟動嗎？執行中的遊戲會繼續。", "지금 {value} %로 다시 시작할까요? 실행 중인 게임은 계속됩니다.",
        "هل تعيد التشغيل الآن بنسبة {value} %؟ تستمر الألعاب الجارية.",
        "अभी {value} % के साथ रीस्टार्ट करें? चल रहे गेम चलते रहेंगे।"),
    "qt_zoom_out": (
        "Smaller list (Ctrl −)", "Liste kleiner (Strg −)", "Liste plus petite (Ctrl −)", "Lista más pequeña (Ctrl −)",
        "Elenco più piccolo (Ctrl −)", "Lista menor (Ctrl −)", "Lijst kleiner (Ctrl −)", "Mniejsza lista (Ctrl −)",
        "Список мельче (Ctrl −)", "Список дрібніше (Ctrl −)", "Liste küçülsün (Ctrl −)", "リストを小さく（Ctrl −）",
        "缩小列表（Ctrl −）", "縮小清單（Ctrl −）", "목록 작게(Ctrl −)", "قائمة أصغر (Ctrl −)", "सूची छोटी (Ctrl −)"),
    "qt_zoom_in": (
        "Larger list (Ctrl +)", "Liste größer (Strg +)", "Liste plus grande (Ctrl +)", "Lista más grande (Ctrl +)",
        "Elenco più grande (Ctrl +)", "Lista maior (Ctrl +)", "Lijst groter (Ctrl +)", "Większa lista (Ctrl +)",
        "Список крупнее (Ctrl +)", "Список більший (Ctrl +)", "Liste büyüsün (Ctrl +)", "リストを大きく（Ctrl +）",
        "放大列表（Ctrl +）", "放大清單（Ctrl +）", "목록 크게(Ctrl +)", "قائمة أكبر (Ctrl +)", "सूची बड़ी (Ctrl +)"),
    "qt_zoom_reset": (
        "Back to {value} % (Ctrl 0)", "Zurück auf {value} % (Strg 0)", "Revenir à {value} % (Ctrl 0)",
        "Volver a {value} % (Ctrl 0)", "Torna al {value} % (Ctrl 0)", "Voltar a {value} % (Ctrl 0)",
        "Terug naar {value} % (Ctrl 0)", "Wróć do {value} % (Ctrl 0)", "Вернуть {value} % (Ctrl 0)",
        "Повернути {value} % (Ctrl 0)", "%{value} değerine dön (Ctrl 0)", "{value} % に戻す（Ctrl 0）",
        "恢复到 {value} %（Ctrl 0）", "還原為 {value} %（Ctrl 0）", "{value} %로 되돌리기(Ctrl 0)",
        "العودة إلى {value} % (Ctrl 0)", "{value} % पर वापस (Ctrl 0)"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
assert all(len(row) == len(LANGS) for row in _ROWS.values())
