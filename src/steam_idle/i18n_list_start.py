"""Texts of "which list is chosen first" (v3.0.3) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

from .i18n_playlists import LANGS

_ROWS = {
    "ls_title": (
        "First list of a view", "Welche Liste zuerst", "Première liste d'une vue", "Primera lista de una vista", "Primo elenco di una vista",
        "Primeira lista de uma tela", "Eerste lijst van een weergave", "Pierwsza lista widoku", "Первый список раздела", "Перший список розділу",
        "Bir görünümün ilk listesi", "最初に表示するリスト", "视图的首个列表", "檢視的第一個清單", "보기의 첫 목록", "القائمة الأولى في العرض", "व्यू की पहली सूची"),
    "ls_hint": (
        "Applies to Playtime, Achievements and Free Packages.",
        "Gilt für Spielzeit, Achievements und Gratis-Pakete.",
        "S'applique au temps de jeu, aux succès et aux packs gratuits.",
        "Vale para tiempo de juego, logros y paquetes gratis.",
        "Vale per tempo di gioco, achievement e pacchetti gratuiti.",
        "Vale para tempo de jogo, conquistas e pacotes grátis.",
        "Geldt voor speeltijd, prestaties en gratis pakketten.",
        "Dotyczy czasu gry, osiągnięć i darmowych pakietów.",
        "Действует для игрового времени, достижений и бесплатных наборов.",
        "Діє для ігрового часу, досягнень і безплатних пакетів.",
        "Oynama süresi, başarımlar ve ücretsiz paketler için geçerlidir.",
        "プレイ時間、実績、無料パッケージに適用されます。",
        "适用于游戏时间、成就和免费礼包。",
        "適用於遊戲時間、成就和免費套件。",
        "플레이 시간, 도전 과제, 무료 패키지에 적용됩니다.",
        "ينطبق على وقت اللعب والإنجازات والحزم المجانية.",
        "प्लेटाइम, उपलब्धियों और मुफ़्त पैकेज पर लागू।"),
    "list_start_tab": (
        "Selected when switching", "Beim Wechsel ausgewählt", "Sélectionnée au changement", "Seleccionada al cambiar", "Selezionato al cambio",
        "Selecionada ao trocar", "Geselecteerd bij wisselen", "Wybrana po przełączeniu", "Выбран при переключении", "Вибрано при перемиканні",
        "Geçişte seçili olan", "切り替え時に選択", "切换时选中", "切換時選取", "전환할 때 선택", "المحددة عند التبديل", "बदलने पर चुनी हुई"),
    "ls_tab_all": (
        "All", "Alle", "Tout", "Todos", "Tutti", "Todos", "Alle", "Wszystkie", "Все", "Усі", "Tümü", "すべて", "全部", "全部", "전체", "الكل", "सभी"),
    "ls_tab_open": (
        "Open", "Offen", "En attente", "Pendientes", "Aperti", "Pendentes", "Open", "Otwarte", "Открытые", "Відкриті", "Açık", "未完了", "未完成", "未完成",
        "미완료", "المفتوحة", "बाकी"),
    "ls_tab_done": (
        "Done", "Fertig", "Terminés", "Terminados", "Completati", "Concluídos", "Klaar", "Gotowe", "Готовые", "Готові", "Bitti", "完了", "已完成", "已完成",
        "완료", "المكتملة", "पूरे"),
    "ls_tab_skipped": (
        "Skipped", "Übersprungen", "Ignorés", "Omitidos", "Saltati", "Ignorados", "Overgeslagen", "Pominięte", "Пропущенные", "Пропущені", "Atlananlar",
        "スキップ", "已跳过", "已略過", "건너뜀", "المتخطاة", "छोड़े गए"),
    "ls_tab_checked": (
        "Checked", "Geprüft", "Vérifiés", "Comprobados", "Controllati", "Verificados", "Gecontroleerd", "Sprawdzone", "Проверенные", "Перевірені",
        "Denetlenen", "確認済み", "已检查", "已檢查", "확인됨", "التي فُحصت", "जाँचे गए"),
    "ls_like": (
        "Same as for all views", "Wie für alle Ansichten", "Comme pour toutes les vues", "Como en todas las vistas", "Come per tutte le viste",
        "Como em todas as telas", "Zoals voor alle weergaven", "Jak dla wszystkich widoków", "Как для всех разделов", "Як для всіх розділів",
        "Tüm görünümlerle aynı", "すべての表示と同じ", "与所有视图相同", "與所有檢視相同", "모든 보기와 동일", "كما في كل طرق العرض", "सभी व्यू जैसा"),
    "list_start_when": (
        "When to select it", "Wann sie ausgewählt wird", "Quand la sélectionner", "Cuándo se selecciona", "Quando selezionarlo", "Quando selecionar",
        "Wanneer selecteren", "Kiedy ją wybrać", "Когда выбирать", "Коли вибирати", "Ne zaman seçilsin", "選択するタイミング", "何时选中", "何時選取", "선택 시점",
        "متى تُحدد", "कब चुनी जाए"),
    "ls_when_switch": (
        "Every time you switch to a view", "Bei jedem Wechsel in eine Ansicht", "À chaque changement de vue", "Cada vez que cambies de vista",
        "A ogni cambio di vista", "Sempre que trocar de tela", "Elke keer dat je van weergave wisselt", "Przy każdym przełączeniu widoku",
        "При каждом переключении раздела", "Під час кожного перемикання розділу", "Bir görünüme her geçişte", "表示を切り替えるたび", "每次切换视图时",
        "每次切換檢視時", "보기를 전환할 때마다", "عند كل تبديل إلى عرض", "हर बार व्यू बदलने पर"),
    "ls_when_start": (
        "Only at program start, then each view remembers its list", "Nur beim Programmstart, danach merkt sich jede Ansicht ihre Liste",
        "Seulement au démarrage, puis chaque vue garde sa liste", "Solo al iniciar el programa; después cada vista recuerda su lista",
        "Solo all'avvio, poi ogni vista ricorda il suo elenco", "Só ao iniciar o programa; depois cada tela lembra sua lista",
        "Alleen bij het starten, daarna onthoudt elke weergave haar lijst", "Tylko przy starcie programu, potem każdy widok pamięta swoją listę",
        "Только при запуске, затем каждый раздел помнит свой список", "Лише під час запуску, далі кожен розділ пам'ятає свій список",
        "Yalnızca program açılışında, sonra her görünüm listesini hatırlar", "起動時のみ、その後は表示ごとに記憶", "仅在程序启动时，之后每个视图记住自己的列表",
        "僅在程式啟動時，之後每個檢視記住自己的清單", "프로그램 시작 시에만, 이후 보기마다 목록을 기억", "عند بدء البرنامج فقط، ثم يتذكر كل عرض قائمته",
        "सिर्फ़ प्रोग्राम शुरू होने पर, फिर हर व्यू अपनी सूची याद रखता है"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
