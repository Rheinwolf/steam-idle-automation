"""Texts of the Qt pages that have no counterpart in the classic window (all 17 languages).

Same layout as :mod:`i18n_qt_design`: one line per language, in the order of :data:`KEYS`.
"""
from __future__ import annotations

KEYS = ("qt_log_search qt_wait_steam qt_starting qt_paused_schedule qt_set_search qt_set_none qt_set_back "
        "qt_autostart_delay qt_filter qt_more").split()

_LINES = {
    "en": "Search the log …|Waiting for Steam – is it running and logged in?|Starting …|Paused by your schedule|Search settings …|No setting found.|Back to the recommendation ({value})|Wait after Steam has started (seconds)|Filter|More",
    "de": "Log durchsuchen …|Wartet auf Steam – läuft es und bist du angemeldet?|Startet …|Pausiert durch deinen Zeitplan|Einstellung suchen …|Keine Einstellung gefunden.|Zurück auf die Empfehlung ({value})|Wartezeit nach dem Steam-Start (Sekunden)|Filter|Mehr",
    "fr": "Rechercher dans le journal …|En attente de Steam – est-il lancé et connecté ?|Démarrage …|En pause selon ton planning|Rechercher un réglage …|Aucun réglage trouvé.|Revenir à la valeur conseillée ({value})|Attente après le démarrage de Steam (secondes)|Filtres|Plus",
    "es": "Buscar en el registro …|Esperando a Steam: ¿está abierto y con sesión iniciada?|Iniciando …|En pausa por tu horario|Buscar un ajuste …|No se encontró ningún ajuste.|Volver al valor recomendado ({value})|Espera tras iniciarse Steam (segundos)|Filtros|Más",
    "it": "Cerca nel registro …|In attesa di Steam: è avviato e connesso?|Avvio …|In pausa per la pianificazione|Cerca un'impostazione …|Nessuna impostazione trovata.|Torna al valore consigliato ({value})|Attesa dopo l'avvio di Steam (secondi)|Filtri|Altro",
    "pt-BR": "Pesquisar no registro …|Aguardando o Steam – ele está aberto e conectado?|Iniciando …|Pausado pela sua agenda|Pesquisar configuração …|Nenhuma configuração encontrada.|Voltar ao valor recomendado ({value})|Espera após o Steam iniciar (segundos)|Filtros|Mais",
    "nl": "Zoeken in het logboek …|Wacht op Steam – draait het en ben je ingelogd?|Start …|Gepauzeerd door je schema|Instelling zoeken …|Geen instelling gevonden.|Terug naar de aanbevolen waarde ({value})|Wachttijd na de start van Steam (seconden)|Filter|Meer",
    "pl": "Szukaj w dzienniku …|Czekam na Steam – czy działa i jesteś zalogowany?|Uruchamianie …|Wstrzymane przez harmonogram|Szukaj ustawienia …|Nie znaleziono ustawienia.|Wróć do zalecanej wartości ({value})|Oczekiwanie po uruchomieniu Steam (sekundy)|Filtry|Więcej",
    "ru": "Поиск в журнале …|Ожидание Steam – он запущен и выполнен вход?|Запуск …|Пауза по расписанию|Поиск настройки …|Настройка не найдена.|Вернуть рекомендуемое значение ({value})|Ожидание после запуска Steam (секунды)|Фильтр|Ещё",
    "uk": "Пошук у журналі …|Очікування Steam – він запущений і вхід виконано?|Запуск …|Пауза за розкладом|Пошук налаштування …|Налаштування не знайдено.|Повернути рекомендоване значення ({value})|Очікування після запуску Steam (секунди)|Фільтр|Більше",
    "tr": "Günlükte ara …|Steam bekleniyor – açık ve giriş yapılmış mı?|Başlatılıyor …|Zaman planın nedeniyle duraklatıldı|Ayar ara …|Ayar bulunamadı.|Önerilen değere dön ({value})|Steam başladıktan sonra bekleme (saniye)|Filtre|Daha fazla",
    "ja": "ログを検索 …|Steam を待機中 – 起動してログインしていますか？|開始中 …|スケジュールにより一時停止中|設定を検索 …|設定が見つかりません。|推奨値に戻す（{value}）|Steam 起動後の待ち時間（秒）|フィルター|その他",
    "zh-CN": "搜索日志 …|正在等待 Steam – 是否已运行并登录？|正在启动 …|已按计划暂停|搜索设置 …|未找到设置。|恢复推荐值（{value}）|Steam 启动后的等待时间（秒）|筛选|更多",
    "zh-TW": "搜尋記錄 …|正在等待 Steam – 是否已執行並登入？|正在啟動 …|已依排程暫停|搜尋設定 …|找不到設定。|恢復建議值（{value}）|Steam 啟動後的等待時間（秒）|篩選|更多",
    "ko": "로그 검색 …|Steam 대기 중 – 실행 중이고 로그인되어 있나요?|시작하는 중 …|일정에 따라 일시 중지됨|설정 검색 …|설정을 찾을 수 없습니다.|권장 값으로 되돌리기 ({value})|Steam 시작 후 대기 시간(초)|필터|더 보기",
    "ar": "البحث في السجل …|في انتظار Steam – هل يعمل وهل سجّلت الدخول؟|جارٍ البدء …|متوقف مؤقتًا حسب جدولك|البحث في الإعدادات …|لم يتم العثور على إعداد.|العودة إلى القيمة الموصى بها ({value})|الانتظار بعد بدء Steam (بالثواني)|تصفية|المزيد",
    "hi": "लॉग में खोजें …|Steam की प्रतीक्षा – क्या वह चालू और लॉग-इन है?|शुरू हो रहा है …|आपके शेड्यूल के कारण रुका हुआ|सेटिंग खोजें …|कोई सेटिंग नहीं मिली।|अनुशंसित मान पर वापस ({value})|Steam शुरू होने के बाद प्रतीक्षा (सेकंड)|फ़िल्टर|और",
}

TEXTS = {lang: dict(zip(KEYS, line.split("|"), strict=True)) for lang, line in _LINES.items()}
