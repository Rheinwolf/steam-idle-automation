"""Texts of the icon next to the clock (v4.3.0) in all 17 languages, merged into :data:`i18n.TEXTS`.
One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

from .i18n_pictures import LANGS

_ROWS = {
    "tray_always": (
        "Always show the icon next to the clock while the program runs",
        "Symbol neben der Uhr immer zeigen, solange das Programm läuft",
        "Toujours afficher l'icône près de l'horloge tant que le programme tourne",
        "Mostrar siempre el icono junto al reloj mientras el programa esté abierto",
        "Mostra sempre l'icona accanto all'orologio finché il programma è aperto",
        "Mostrar sempre o ícone ao lado do relógio enquanto o programa estiver aberto",
        "Pictogram naast de klok altijd tonen zolang het programma draait",
        "Zawsze pokazuj ikonę obok zegara, gdy program działa",
        "Всегда показывать значок у часов, пока программа работает",
        "Завжди показувати значок біля годинника, поки програма працює",
        "Program çalıştığı sürece saatin yanındaki simgeyi her zaman göster",
        "プログラムの動作中は時計の横に常にアイコンを表示する",
        "程序运行时始终在时钟旁显示图标",
        "程式執行時一律在時鐘旁顯示圖示",
        "프로그램이 실행 중이면 시계 옆에 아이콘을 항상 표시",
        "إظهار الأيقونة بجانب الساعة دائمًا ما دام البرنامج يعمل",
        "प्रोग्राम चलने तक घड़ी के पास आइकन हमेशा दिखाएँ"),
    "tray_taskbar_btn": (
        "Taskbar settings …", "Taskleisten-Einstellungen …", "Paramètres de la barre des tâches …",
        "Configuración de la barra de tareas …", "Impostazioni della barra delle applicazioni …",
        "Configurações da barra de tarefas …", "Taakbalkinstellingen …", "Ustawienia paska zadań …",
        "Параметры панели задач …", "Параметри панелі завдань …", "Görev çubuğu ayarları …", "タスク バーの設定 …",
        "任务栏设置 …", "工作列設定 …", "작업 표시줄 설정 …", "إعدادات شريط المهام …", "टास्कबार सेटिंग्स …"),
    "tray_always_hint": (
        "Icon hidden behind the ^ arrow? Windows lets only you change that: click \"Taskbar settings\", open \"Other system tray icons\" there and switch on Steam Idle Automation.",
        "Symbol hinter dem ^-Pfeil versteckt? Das darfst laut Windows nur du ändern: „Taskleisten-Einstellungen“ anklicken, dort „Weitere Taskleistensymbole“ aufklappen und Steam Idle Automation einschalten.",
        "Icône cachée derrière la flèche ^ ? Windows ne laisse que vous changer cela : cliquez sur « Paramètres de la barre des tâches », ouvrez-y la liste des autres icônes de la barre d'état système et activez Steam Idle Automation.",
        "¿El icono está oculto tras la flecha ^? Windows solo te deja cambiarlo a ti: haz clic en «Configuración de la barra de tareas», abre allí la lista de otros iconos de la bandeja del sistema y activa Steam Idle Automation.",
        "Icona nascosta dietro la freccia ^? Windows lascia che sia solo tu a cambiarlo: fai clic su \"Impostazioni della barra delle applicazioni\", apri l'elenco delle altre icone dell'area di notifica e attiva Steam Idle Automation.",
        "Ícone escondido atrás da seta ^? O Windows só deixa você mudar isso: clique em \"Configurações da barra de tarefas\", abra ali a lista de outros ícones da bandeja do sistema e ative o Steam Idle Automation.",
        "Pictogram verborgen achter het pijltje ^? Van Windows mag alleen jij dat wijzigen: klik op \"Taakbalkinstellingen\", open daar de lijst met overige systeemvakpictogrammen en zet Steam Idle Automation aan.",
        "Ikona ukryta za strzałką ^? Windows pozwala zmienić to tylko tobie: kliknij „Ustawienia paska zadań”, otwórz tam listę innych ikon zasobnika systemowego i włącz Steam Idle Automation.",
        "Значок спрятан за стрелкой ^? Windows разрешает менять это только вам: нажмите «Параметры панели задач», откройте там список других значков области уведомлений и включите Steam Idle Automation.",
        "Значок сховано за стрілкою ^? Windows дозволяє змінювати це лише вам: натисніть «Параметри панелі завдань», відкрийте там список інших значків системного лотка й увімкніть Steam Idle Automation.",
        "Simge ^ okunun arkasında mı gizli? Windows bunu yalnızca senin değiştirmene izin verir: \"Görev çubuğu ayarları\"na tıkla, orada diğer sistem tepsisi simgeleri listesini aç ve Steam Idle Automation'ı etkinleştir.",
        "アイコンが ^ 矢印の奥に隠れていますか？Windows では、これを変更できるのは利用者本人だけです。「タスク バーの設定」をクリックし、その他のシステム トレイ アイコンの一覧を開いて Steam Idle Automation をオンにしてください。",
        "图标藏在 ^ 箭头后面？Windows 只允许你本人更改：点击“任务栏设置”，在那里展开其他系统托盘图标的列表，然后打开 Steam Idle Automation。",
        "圖示藏在 ^ 箭頭後面？Windows 只允許你本人變更：按一下「工作列設定」，在那裡展開其他系統匣圖示的清單，然後開啟 Steam Idle Automation。",
        "아이콘이 ^ 화살표 뒤에 숨어 있나요? Windows에서는 사용자만 바꿀 수 있습니다. \"작업 표시줄 설정\"을 클릭하고 기타 시스템 트레이 아이콘 목록을 연 다음 Steam Idle Automation을 켜세요.",
        "هل الأيقونة مخفية خلف السهم ^؟ لا يسمح Windows بتغيير ذلك إلا لك: انقر على «إعدادات شريط المهام»، وافتح هناك قائمة أيقونات علبة النظام الأخرى، ثم فعّل Steam Idle Automation.",
        "आइकन ^ तीर के पीछे छिपा है? Windows में इसे केवल आप बदल सकते हैं: \"टास्कबार सेटिंग्स\" पर क्लिक करें, वहाँ सिस्टम ट्रे के अन्य आइकनों की सूची खोलें और Steam Idle Automation चालू करें।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
