"""Texts of "updates in plain sight" (v4.7.3) in all 17 languages, merged into :data:`i18n.TEXTS`.

tb_ = boxes in the title bar (short!), un_ = notifications, uc_ = the card while the window is away.
One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "tb_look": (
        "Check for updates", "Update suchen", "Rechercher une mise à jour", "Buscar actualización", "Cerca aggiornamenti",
        "Procurar atualização", "Update zoeken", "Szukaj aktualizacji", "Проверить обновления", "Перевірити оновлення",
        "Güncelleme ara", "アップデートを確認", "检查更新", "檢查更新", "업데이트 확인", "البحث عن تحديث", "अपडेट खोजें"),
    "tb_looking": (
        "Checking …", "Suche läuft …", "Recherche …", "Buscando …", "Ricerca …", "Procurando …", "Zoeken …", "Szukam …",
        "Проверка …", "Перевірка …", "Aranıyor …", "確認中…", "正在检查…", "正在檢查…", "확인 중…", "جارٍ البحث …", "खोज जारी …"),
    "tb_update": (
        "Update to v{version}", "Update auf v{version}", "Passer à la v{version}", "Actualizar a v{version}", "Aggiorna a v{version}",
        "Atualizar para v{version}", "Update naar v{version}", "Aktualizuj do v{version}", "Обновить до v{version}",
        "Оновити до v{version}", "v{version} sürümüne geç", "v{version} に更新", "更新到 v{version}", "更新到 v{version}",
        "v{version}(으)로 업데이트", "التحديث إلى v{version}", "v{version} पर अपडेट करें"),
    "tb_loading": (
        "Loading v{version}: {percent} %", "v{version} lädt: {percent} %", "Chargement v{version} : {percent} %",
        "Descargando v{version}: {percent} %", "Scarico v{version}: {percent} %", "Baixando v{version}: {percent} %",
        "v{version} laden: {percent} %", "Pobieranie v{version}: {percent} %", "Загрузка v{version}: {percent} %",
        "Завантаження v{version}: {percent} %", "v{version} iniyor: % {percent}", "v{version} を取得中: {percent} %",
        "正在下载 v{version}：{percent} %", "正在下載 v{version}：{percent} %", "v{version} 받는 중: {percent} %",
        "تنزيل v{version}: {percent} %", "v{version} लोड हो रहा है: {percent} %"),
    "tb_count": (
        "Update to v{version} in {seconds} s", "Update auf v{version} in {seconds} s", "v{version} dans {seconds} s",
        "v{version} en {seconds} s", "v{version} tra {seconds} s", "v{version} em {seconds} s", "v{version} over {seconds} s",
        "v{version} za {seconds} s", "v{version} через {seconds} с", "v{version} через {seconds} с", "{seconds} sn sonra v{version}",
        "{seconds} 秒後に v{version}", "{seconds} 秒后更新到 v{version}", "{seconds} 秒後更新到 v{version}", "{seconds}초 후 v{version}",
        "v{version} خلال {seconds} ث", "{seconds} से. में v{version}"),
    "tb_log": (
        "Changelog", "Changelog", "Nouveautés", "Novedades", "Novità", "Novidades", "Changelog", "Lista zmian", "Изменения", "Зміни",
        "Değişiklikler", "変更履歴", "更新日志", "更新日誌", "변경 내역", "سجل التغييرات", "बदलाव सूची"),
    "un_count_title": (
        "Update to v{version} is about to start", "Gleich kommt das Update auf v{version}", "La mise à jour vers la v{version} va commencer",
        "La actualización a v{version} está a punto de empezar", "L'aggiornamento a v{version} sta per iniziare",
        "A atualização para v{version} vai começar", "De update naar v{version} begint zo", "Zaraz zacznie się aktualizacja do v{version}",
        "Скоро начнётся обновление до v{version}", "Незабаром почнеться оновлення до v{version}", "v{version} güncellemesi başlamak üzere",
        "まもなく v{version} への更新が始まります", "即将更新到 v{version}", "即將更新到 v{version}", "곧 v{version} 업데이트가 시작됩니다",
        "سيبدأ التحديث إلى v{version} بعد قليل", "v{version} का अपडेट शुरू होने वाला है"),
    "un_count_status": (
        "Starts by itself", "Startet von selbst", "Démarre tout seul", "Empieza solo", "Parte da solo", "Começa sozinho", "Start vanzelf",
        "Zacznie się samo", "Начнётся само", "Почнеться само", "Kendiliğinden başlar", "自動で開始", "自动开始", "自動開始", "자동으로 시작",
        "يبدأ تلقائيًا", "अपने आप शुरू होगा"),
    "un_left": (
        "{seconds} s left", "noch {seconds} s", "encore {seconds} s", "quedan {seconds} s", "ancora {seconds} s", "faltam {seconds} s",
        "nog {seconds} s", "jeszcze {seconds} s", "ещё {seconds} с", "ще {seconds} с", "{seconds} sn kaldı", "あと {seconds} 秒",
        "还剩 {seconds} 秒", "還剩 {seconds} 秒", "{seconds}초 남음", "بقي {seconds} ث", "{seconds} से. बाकी"),
    "un_look": (
        "Take a look", "Ansehen", "Voir", "Ver", "Guarda", "Ver", "Bekijken", "Zobacz", "Посмотреть", "Переглянути", "Göz at", "見る",
        "查看", "檢視", "보기", "عرض", "देखें"),
    "un_whats_new": (
        "What's new?", "Was ist neu?", "Quoi de neuf ?", "¿Qué hay de nuevo?", "Cosa c'è di nuovo?", "O que há de novo?", "Wat is er nieuw?",
        "Co nowego?", "Что нового?", "Що нового?", "Yenilikler neler?", "新機能", "有什么新内容？", "有什麼新內容？", "새로운 점은?",
        "ما الجديد؟", "नया क्या है?"),
    "uc_update": (
        "Updating to v{version}", "Update auf v{version} läuft", "Mise à jour vers la v{version}", "Actualizando a v{version}",
        "Aggiornamento a v{version}", "Atualizando para v{version}", "Update naar v{version} loopt", "Trwa aktualizacja do v{version}",
        "Обновление до v{version}", "Оновлення до v{version}", "v{version} sürümüne geçiliyor", "v{version} に更新中", "正在更新到 v{version}",
        "正在更新到 v{version}", "v{version}(으)로 업데이트 중", "جارٍ التحديث إلى v{version}", "v{version} पर अपडेट हो रहा है"),
    "uc_restart": (
        "Restarting", "Neustart läuft", "Redémarrage en cours", "Reiniciando", "Riavvio in corso", "Reiniciando", "Opnieuw starten",
        "Trwa ponowne uruchamianie", "Перезапуск", "Перезапуск", "Yeniden başlatılıyor", "再起動中", "正在重新启动", "正在重新啟動", "다시 시작하는 중",
        "جارٍ إعادة التشغيل", "फिर से शुरू हो रहा है"),
    "uc_text": (
        "Your games keep running. The window goes away for a moment and comes back by itself.",
        "Deine Spiele laufen weiter. Das Fenster ist kurz weg und kommt von selbst wieder.",
        "Vos jeux continuent de tourner. La fenêtre disparaît un instant et revient toute seule.",
        "Tus juegos siguen en marcha. La ventana desaparece un momento y vuelve sola.",
        "I tuoi giochi restano attivi. La finestra sparisce un attimo e torna da sola.",
        "Seus jogos continuam rodando. A janela some por um instante e volta sozinha.",
        "Je games blijven draaien. Het venster is even weg en komt vanzelf terug.",
        "Twoje gry działają dalej. Okno na chwilę zniknie i samo wróci.",
        "Ваши игры продолжают работать. Окно ненадолго исчезнет и вернётся само.",
        "Ваші ігри працюють далі. Вікно ненадовго зникне й повернеться саме.",
        "Oyunların çalışmaya devam eder. Pencere kısa süre kaybolur ve kendiliğinden geri gelir.",
        "ゲームは動き続けます。ウィンドウは一瞬消えますが、自動で戻ります。", "你的游戏会继续运行。窗口会短暂消失，然后自动回来。",
        "你的遊戲會繼續執行。視窗會短暫消失，然後自動回來。", "게임은 계속 실행됩니다. 창이 잠시 사라졌다가 저절로 돌아옵니다.",
        "ألعابك مستمرة في العمل. ستختفي النافذة للحظة ثم تعود من تلقاء نفسها.", "आपके गेम चलते रहेंगे। विंडो थोड़ी देर के लिए गायब होगी और अपने आप लौट आएगी।"),
    "uc_step1": (
        "Step 1 of 3: saving what is running", "Schritt 1 von 3: merken, was gerade läuft", "Étape 1 sur 3 : enregistrer ce qui tourne",
        "Paso 1 de 3: guardar lo que está en marcha", "Passo 1 di 3: salvo ciò che è attivo", "Etapa 1 de 3: salvando o que está rodando",
        "Stap 1 van 3: onthouden wat er draait", "Krok 1 z 3: zapis tego, co działa", "Шаг 1 из 3: запоминаю, что запущено",
        "Крок 1 з 3: запам'ятовую, що запущено", "Adım 1/3: çalışanlar kaydediliyor", "ステップ 1/3: 実行中の内容を保存", "第 1 步，共 3 步：保存正在运行的内容",
        "第 1 步，共 3 步：儲存正在執行的內容", "1/3단계: 실행 중인 항목 저장", "الخطوة 1 من 3: حفظ ما يعمل الآن", "चरण 1/3: जो चल रहा है उसे सहेजना"),
    "uc_step2": (
        "Step 2 of 3: starting the program", "Schritt 2 von 3: Programm startet", "Étape 2 sur 3 : démarrage du programme",
        "Paso 2 de 3: iniciar el programa", "Passo 2 di 3: avvio del programma", "Etapa 2 de 3: iniciando o programa",
        "Stap 2 van 3: programma start", "Krok 2 z 3: uruchamianie programu", "Шаг 2 из 3: запуск программы", "Крок 2 з 3: запуск програми",
        "Adım 2/3: program başlatılıyor", "ステップ 2/3: プログラムを起動", "第 2 步，共 3 步：启动程序", "第 2 步，共 3 步：啟動程式", "2/3단계: 프로그램 시작",
        "الخطوة 2 من 3: تشغيل البرنامج", "चरण 2/3: प्रोग्राम शुरू हो रहा है"),
    "uc_step3": (
        "Step 3 of 3: opening the window", "Schritt 3 von 3: Fenster geht auf", "Étape 3 sur 3 : ouverture de la fenêtre",
        "Paso 3 de 3: abrir la ventana", "Passo 3 di 3: apertura della finestra", "Etapa 3 de 3: abrindo a janela",
        "Stap 3 van 3: venster gaat open", "Krok 3 z 3: otwieranie okna", "Шаг 3 из 3: открываю окно", "Крок 3 з 3: відкриваю вікно",
        "Adım 3/3: pencere açılıyor", "ステップ 3/3: ウィンドウを開く", "第 3 步，共 3 步：打开窗口", "第 3 步，共 3 步：開啟視窗", "3/3단계: 창 열기",
        "الخطوة 3 من 3: فتح النافذة", "चरण 3/3: विंडो खुल रही है"),
    # -- settings ----------------------------------------------------------------------------------
    "qt_update_note": (
        "Show update notices", "Update-Hinweise zeigen", "Afficher les avis de mise à jour", "Mostrar los avisos de actualización",
        "Mostra gli avvisi di aggiornamento", "Mostrar avisos de atualização", "Updatemeldingen tonen", "Pokazuj powiadomienia o aktualizacjach",
        "Показывать уведомления об обновлениях", "Показувати сповіщення про оновлення", "Güncelleme bildirimlerini göster", "更新のお知らせの表示先",
        "更新提示显示在", "更新提示顯示於", "업데이트 알림 표시 위치", "عرض إشعارات التحديث", "अपडेट सूचनाएँ दिखाएँ"),
    "qt_update_note_system": (
        "As a Windows notification", "Als Windows-Benachrichtigung", "En notification Windows", "Como notificación de Windows",
        "Come notifica di Windows", "Como notificação do Windows", "Als Windows-melding", "Jako powiadomienie Windows", "Уведомлением Windows",
        "Сповіщенням Windows", "Windows bildirimi olarak", "Windows の通知", "Windows 通知", "Windows 通知", "Windows 알림", "كإشعار من Windows",
        "Windows सूचना के रूप में"),
    "qt_update_note_window": (
        "In the program window", "Im Programmfenster", "Dans la fenêtre du programme", "En la ventana del programa", "Nella finestra del programma",
        "Na janela do programa", "In het programmavenster", "W oknie programu", "В окне программы", "У вікні програми", "Program penceresinde",
        "プログラムのウィンドウ内", "程序窗口内", "程式視窗內", "프로그램 창 안", "في نافذة البرنامج", "प्रोग्राम विंडो में"),
    "qt_update_note_both": (
        "Both", "Beides", "Les deux", "Ambos", "Entrambi", "Ambos", "Allebei", "Oba", "И там, и там", "І там, і там", "İkisi de", "両方", "两者都显示",
        "兩者都顯示", "둘 다", "كلاهما", "दोनों"),
    "qt_update_note_hint": (
        "If Windows keeps the notification to itself (switched off, focus session), it appears in the window.",
        "Behält Windows die Benachrichtigung für sich (ausgeschaltet, Fokus-Sitzung), erscheint sie im Fenster.",
        "Si Windows garde la notification pour lui (désactivée, session de concentration), elle apparaît dans la fenêtre.",
        "Si Windows se guarda la notificación (desactivada, sesión de concentración), aparece en la ventana.",
        "Se Windows trattiene la notifica (disattivata, sessione di concentrazione), compare nella finestra.",
        "Se o Windows segurar a notificação (desativada, sessão de foco), ela aparece na janela.",
        "Houdt Windows de melding voor zich (uitgeschakeld, focussessie), dan verschijnt ze in het venster.",
        "Jeśli Windows zatrzyma powiadomienie (wyłączone, sesja skupienia), pojawi się ono w oknie.",
        "Если Windows не показывает уведомление (выключено, сеанс фокусировки), оно появится в окне.",
        "Якщо Windows не показує сповіщення (вимкнено, сеанс фокусування), воно з'явиться у вікні.",
        "Windows bildirimi göstermezse (kapalı, odak oturumu), pencerede görünür.",
        "Windows が通知を表示しない場合（オフ、フォーカス セッション）は、ウィンドウ内に表示します。", "如果 Windows 不显示通知（已关闭、专注时段），则会显示在窗口中。",
        "如果 Windows 不顯示通知（已關閉、專注時段），則會顯示在視窗中。", "Windows가 알림을 표시하지 않으면(꺼짐, 집중 세션) 창에 표시됩니다.",
        "إذا احتفظ Windows بالإشعار لنفسه (معطّل أو جلسة تركيز) فسيظهر في النافذة.",
        "अगर Windows सूचना नहीं दिखाता (बंद, फ़ोकस सत्र), तो वह विंडो में दिखेगी।"),
    "qt_title_update": (
        "Update button in the title bar", "Update-Knopf in der Titelleiste", "Bouton de mise à jour dans la barre de titre",
        "Botón de actualización en la barra de título", "Pulsante di aggiornamento nella barra del titolo",
        "Botão de atualização na barra de título", "Updateknop in de titelbalk", "Przycisk aktualizacji na pasku tytułu",
        "Кнопка обновления в заголовке окна", "Кнопка оновлення в заголовку вікна", "Başlık çubuğunda güncelleme düğmesi", "タイトルバーに更新ボタン",
        "标题栏中的更新按钮", "標題列中的更新按鈕", "제목 표시줄의 업데이트 버튼", "زر التحديث في شريط العنوان", "टाइटल बार में अपडेट बटन"),
    "qt_title_click": (
        "A click on “Update to v…”", "Klick auf „Update auf v…“", "Clic sur « Passer à la v… »", "Clic en «Actualizar a v…»",
        "Clic su “Aggiorna a v…”", "Clique em “Atualizar para v…”", "Klik op ‘Update naar v…’", "Kliknięcie „Aktualizuj do v…”",
        "Нажатие «Обновить до v…»", "Натискання «Оновити до v…»", "“v… sürümüne geç” tıklanınca", "「v… に更新」をクリックしたとき", "点击“更新到 v…”时",
        "點擊「更新到 v…」時", "‘v… 업데이트’를 클릭하면", "النقر على «التحديث إلى v…»", "“v… पर अपडेट करें” पर क्लिक"),
    "qt_title_click_now": (
        "Updates right away", "Aktualisiert sofort", "Met à jour tout de suite", "Actualiza enseguida", "Aggiorna subito", "Atualiza na hora",
        "Werkt meteen bij", "Aktualizuje od razu", "Обновляет сразу", "Оновлює одразу", "Hemen günceller", "すぐに更新", "立即更新", "立即更新", "바로 업데이트",
        "يحدّث فورًا", "तुरंत अपडेट करता है"),
    "qt_title_click_window": (
        "Shows first what is new", "Zeigt erst, was neu ist", "Montre d'abord les nouveautés", "Muestra primero las novedades",
        "Mostra prima le novità", "Mostra primeiro as novidades", "Toont eerst wat er nieuw is", "Najpierw pokazuje, co nowego",
        "Сначала показывает, что нового", "Спершу показує, що нового", "Önce yenilikleri gösterir", "先に変更内容を表示", "先显示新内容", "先顯示新內容",
        "먼저 새로운 점 표시", "يعرض الجديد أولًا", "पहले दिखाता है कि नया क्या है"),
    "qt_title_log": (
        "Changelog button in the title bar", "Changelog-Knopf in der Titelleiste", "Bouton des nouveautés dans la barre de titre",
        "Botón de novedades en la barra de título", "Pulsante delle novità nella barra del titolo", "Botão de novidades na barra de título",
        "Changelogknop in de titelbalk", "Przycisk listy zmian na pasku tytułu", "Кнопка списка изменений в заголовке окна",
        "Кнопка списку змін у заголовку вікна", "Başlık çubuğunda değişiklikler düğmesi", "タイトルバーに変更履歴ボタン", "标题栏中的更新日志按钮",
        "標題列中的更新日誌按鈕", "제목 표시줄의 변경 내역 버튼", "زر سجل التغييرات في شريط العنوان", "टाइटल बार में बदलाव सूची बटन"),
    "qt_update_card": (
        "Small card while the window is away for an update", "Kleine Karte, solange das Fenster für ein Update weg ist",
        "Petite carte pendant que la fenêtre est absente pour une mise à jour", "Pequeña tarjeta mientras la ventana no está por una actualización",
        "Piccola scheda mentre la finestra è via per un aggiornamento", "Pequeno cartão enquanto a janela some para uma atualização",
        "Kleine kaart zolang het venster weg is voor een update", "Mała karta, gdy okno znika na czas aktualizacji",
        "Небольшая карточка, пока окна нет из-за обновления", "Невелика картка, поки вікна немає через оновлення",
        "Pencere güncelleme için kaybolduğunda küçük kart", "更新でウィンドウが消えている間、小さなカードを表示", "窗口因更新消失时显示小卡片", "視窗因更新消失時顯示小卡片",
        "업데이트로 창이 사라진 동안 작은 카드 표시", "بطاقة صغيرة أثناء غياب النافذة بسبب التحديث", "अपडेट के दौरान विंडो न होने पर छोटा कार्ड"),
    "qt_update_card_hint": (
        "Says that an update is running. Not shown if the window was hidden or minimised.",
        "Sagt, dass gerade ein Update läuft. Kommt nicht, wenn das Fenster versteckt oder minimiert war.",
        "Indique qu'une mise à jour est en cours. Absente si la fenêtre était cachée ou réduite.",
        "Avisa de que hay una actualización en curso. No aparece si la ventana estaba oculta o minimizada.",
        "Dice che è in corso un aggiornamento. Non compare se la finestra era nascosta o ridotta a icona.",
        "Avisa que uma atualização está em andamento. Não aparece se a janela estava oculta ou minimizada.",
        "Zegt dat er een update loopt. Komt niet als het venster verborgen of geminimaliseerd was.",
        "Informuje, że trwa aktualizacja. Nie pojawia się, gdy okno było ukryte lub zminimalizowane.",
        "Сообщает, что идёт обновление. Не появляется, если окно было скрыто или свёрнуто.",
        "Повідомляє, що триває оновлення. Не з'являється, якщо вікно було приховане або згорнуте.",
        "Güncellemenin sürdüğünü söyler. Pencere gizli veya simge durumundaysa gösterilmez.",
        "更新中であることを知らせます。ウィンドウが非表示または最小化されていた場合は出ません。", "告诉你正在更新。如果窗口已隐藏或最小化，则不显示。",
        "告訴你正在更新。如果視窗已隱藏或最小化，則不顯示。", "업데이트 중임을 알려 줍니다. 창이 숨겨졌거나 최소화된 경우에는 표시되지 않습니다.",
        "تخبرك بأن التحديث جارٍ. لا تظهر إذا كانت النافذة مخفية أو مصغّرة.", "बताता है कि अपडेट चल रहा है। विंडो छिपी या छोटी की गई हो तो नहीं दिखता।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
