"""Texts of the Qt pages that have no counterpart in the classic window (all 17 languages).

Same layout as :mod:`i18n_qt_design`: one line per language, in the order of :data:`KEYS`.
"""
from __future__ import annotations

KEYS = "qt_log_search qt_wait_steam qt_starting qt_paused_schedule".split()

_LINES = {
    "en": "Search the log …|Waiting for Steam – is it running and logged in?|Starting …|Paused by your schedule",
    "de": "Log durchsuchen …|Wartet auf Steam – läuft es und bist du angemeldet?|Startet …|Pausiert durch deinen Zeitplan",
    "fr": "Rechercher dans le journal …|En attente de Steam – est-il lancé et connecté ?|Démarrage …|En pause selon ton planning",
    "es": "Buscar en el registro …|Esperando a Steam: ¿está abierto y con sesión iniciada?|Iniciando …|En pausa por tu horario",
    "it": "Cerca nel registro …|In attesa di Steam: è avviato e connesso?|Avvio …|In pausa per la pianificazione",
    "pt-BR": "Pesquisar no registro …|Aguardando o Steam – ele está aberto e conectado?|Iniciando …|Pausado pela sua agenda",
    "nl": "Zoeken in het logboek …|Wacht op Steam – draait het en ben je ingelogd?|Start …|Gepauzeerd door je schema",
    "pl": "Szukaj w dzienniku …|Czekam na Steam – czy działa i jesteś zalogowany?|Uruchamianie …|Wstrzymane przez harmonogram",
    "ru": "Поиск в журнале …|Ожидание Steam – он запущен и выполнен вход?|Запуск …|Пауза по расписанию",
    "uk": "Пошук у журналі …|Очікування Steam – він запущений і вхід виконано?|Запуск …|Пауза за розкладом",
    "tr": "Günlükte ara …|Steam bekleniyor – açık ve giriş yapılmış mı?|Başlatılıyor …|Zaman planın nedeniyle duraklatıldı",
    "ja": "ログを検索 …|Steam を待機中 – 起動してログインしていますか？|開始中 …|スケジュールにより一時停止中",
    "zh-CN": "搜索日志 …|正在等待 Steam – 是否已运行并登录？|正在启动 …|已按计划暂停",
    "zh-TW": "搜尋記錄 …|正在等待 Steam – 是否已執行並登入？|正在啟動 …|已依排程暫停",
    "ko": "로그 검색 …|Steam 대기 중 – 실행 중이고 로그인되어 있나요?|시작하는 중 …|일정에 따라 일시 중지됨",
    "ar": "البحث في السجل …|في انتظار Steam – هل يعمل وهل سجّلت الدخول؟|جارٍ البدء …|متوقف مؤقتًا حسب جدولك",
    "hi": "लॉग में खोजें …|Steam की प्रतीक्षा – क्या वह चालू और लॉग-इन है?|शुरू हो रहा है …|आपके शेड्यूल के कारण रुका हुआ",
}

TEXTS = {lang: dict(zip(KEYS, line.split("|"), strict=True)) for lang, line in _LINES.items()}
