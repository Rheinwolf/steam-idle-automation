"""Texts for new free packages straight from Steam's list of changes (v4.2.7), in all 17 languages.

One row per key, in the order of ``LANGS``. ``packaging/free_live_l10n.py`` writes the same wording
into the Flutter app, so both programs always say the same thing.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "fl_title": (
        "Live from Steam", "Live von Steam", "En direct de Steam", "En directo desde Steam", "In diretta da Steam", "Ao vivo da Steam",
        "Live van Steam", "Na żywo ze Steam", "Напрямую из Steam", "Наживо зі Steam", "Steam'den canlı", "Steam からライブ", "Steam 实时动态", "Steam 即時動態",
        "Steam 실시간", "مباشرة من Steam", "Steam से लाइव"),
    "fl_enable": (
        "Listen to Steam's list of changes (no login needed)", "Steams Änderungsliste mitlesen (ohne Anmeldung)", "Suivre la liste des changements de Steam (sans connexion)",
        "Seguir la lista de cambios de Steam (sin iniciar sesión)", "Segui l'elenco delle modifiche di Steam (senza accesso)", "Acompanhar a lista de mudanças da Steam (sem login)",
        "Steams lijst met wijzigingen volgen (zonder aanmelden)", "Śledź listę zmian Steam (bez logowania)", "Следить за списком изменений Steam (без входа)",
        "Стежити за списком змін Steam (без входу)", "Steam'in değişiklik listesini izle (giriş gerekmez)", "Steam の変更リストを追う（ログイン不要）", "跟踪 Steam 的变更列表（无需登录）",
        "追蹤 Steam 的變更清單（不需登入）", "Steam 변경 목록 따라가기(로그인 불필요)", "متابعة قائمة تغييرات Steam (دون تسجيل دخول)", "Steam की बदलाव सूची देखते रहें (लॉगिन की ज़रूरत नहीं)"),
    "fl_hint": (
        "Steam tells here within minutes when a new free package appears. The normal search only finds it when it reads the whole list again.",
        "Steam meldet hier innerhalb von Minuten, wenn ein neues Gratis-Paket auftaucht. Die normale Suche findet es erst, wenn sie die ganze Liste neu liest.",
        "Steam signale ici en quelques minutes l'arrivée d'un nouveau paquet gratuit. La recherche normale ne le trouve qu'en relisant toute la liste.",
        "Steam avisa aquí en cuestión de minutos cuando aparece un paquete gratuito nuevo. La búsqueda normal solo lo encuentra al volver a leer toda la lista.",
        "Qui Steam segnala in pochi minuti quando compare un nuovo pacchetto gratuito. La ricerca normale lo trova solo rileggendo tutto l'elenco.",
        "Aqui a Steam avisa em poucos minutos quando surge um novo pacote grátis. A busca normal só o encontra ao ler a lista inteira de novo.",
        "Steam meldt hier binnen enkele minuten dat er een nieuw gratis pakket is. De gewone zoekactie vindt het pas als die de hele lijst opnieuw leest.",
        "Steam w ciągu kilku minut zgłasza tu nowy darmowy pakiet. Zwykłe wyszukiwanie znajdzie go dopiero przy ponownym czytaniu całej listy.",
        "Здесь Steam за считаные минуты сообщает о новом бесплатном пакете. Обычный поиск найдёт его, только когда заново прочитает весь список.",
        "Тут Steam за лічені хвилини повідомляє про новий безкоштовний пакет. Звичайний пошук знайде його, лише коли знову прочитає весь список.",
        "Steam yeni bir ücretsiz paket çıktığında bunu burada dakikalar içinde bildirir. Normal arama onu ancak tüm listeyi yeniden okuyunca bulur.",
        "新しい無料パッケージが出ると、Steam は数分以内にここで知らせます。通常の検索では、リスト全体を読み直すまで見つかりません。",
        "出现新的免费包时，Steam 会在几分钟内在这里告知。普通搜索要等重新读取整个列表时才能找到。",
        "出現新的免費套件時，Steam 會在幾分鐘內在這裡告知。一般搜尋要等重新讀取整個清單時才找得到。",
        "새 무료 패키지가 나오면 Steam이 몇 분 안에 여기로 알려 줍니다. 일반 검색은 전체 목록을 다시 읽을 때에야 찾습니다.",
        "يخبرنا Steam هنا خلال دقائق بظهور حزمة مجانية جديدة. أما البحث العادي فلا يجدها إلا عندما يقرأ القائمة كلها من جديد.",
        "नया मुफ़्त पैकेज आते ही Steam यहाँ कुछ मिनटों में बता देता है। सामान्य खोज उसे तभी पाती है जब वह पूरी सूची दोबारा पढ़ती है।"),
    "fl_minutes": (
        "Look every (minutes)", "Nachsehen alle (Minuten)", "Vérifier toutes les (minutes)", "Mirar cada (minutos)", "Controlla ogni (minuti)", "Verificar a cada (minutos)",
        "Kijken om de (minuten)", "Sprawdzaj co (minuty)", "Проверять каждые (минуты)", "Перевіряти кожні (хвилини)", "Şu aralıkla bak (dakika)", "確認する間隔（分）", "检查间隔（分钟）",
        "檢查間隔（分鐘）", "확인 간격(분)", "التحقق كل (دقائق)", "हर कितने मिनट में देखें"),
    "fl_first": (
        "Put in front of the queue", "In der Warteschlange nach vorn", "Placer en tête de file", "Poner al principio de la cola", "Metti in cima alla coda", "Colocar no início da fila",
        "Vooraan in de wachtrij zetten", "Na początek kolejki", "Ставить в начало очереди", "Ставити на початок черги", "Sıranın başına al", "待ち行列の先頭に置く", "排到队列最前面", "排到佇列最前面",
        "대기열 맨 앞에 놓기", "وضعها في مقدمة الطابور", "कतार में सबसे आगे रखें"),
    "fl_first_all": (
        "Every new find (recommended)", "Jeden neuen Fund (empfohlen)", "Chaque nouvelle trouvaille (recommandé)", "Cada hallazgo nuevo (recomendado)", "Ogni nuova scoperta (consigliato)",
        "Todo achado novo (recomendado)", "Elke nieuwe vondst (aanbevolen)", "Każde nowe znalezisko (zalecane)", "Каждую новую находку (рекомендуется)", "Кожну нову знахідку (рекомендовано)",
        "Her yeni bulguyu (önerilen)", "新しく見つけたものすべて（推奨）", "每个新发现（推荐）", "每個新發現（建議）", "새로 찾은 것 모두(권장)", "كل ما يُعثر عليه حديثًا (مستحسن)", "हर नई खोज (अनुशंसित)"),
    "fl_first_timed": (
        "Only offers with an end date", "Nur Angebote mit Enddatum", "Seulement les offres avec date de fin", "Solo ofertas con fecha de fin", "Solo offerte con una data di fine",
        "Só ofertas com data de término", "Alleen aanbiedingen met een einddatum", "Tylko oferty z datą końca", "Только предложения с датой окончания", "Лише пропозиції з датою завершення",
        "Yalnızca bitiş tarihi olan teklifleri", "終了日のあるものだけ", "仅限有截止日期的优惠", "僅限有截止日期的優惠", "종료일이 있는 것만", "العروض ذات تاريخ انتهاء فقط", "केवल अंतिम तिथि वाले ऑफ़र"),
    "fl_first_off": (
        "Nothing, keep the order of the list", "Nichts, die Reihenfolge der Liste gilt", "Rien, garder l'ordre de la liste", "Nada, mantener el orden de la lista", "Niente, mantieni l'ordine dell'elenco",
        "Nada, manter a ordem da lista", "Niets, de volgorde van de lijst houden", "Nic, zachowaj kolejność listy", "Ничего, сохранять порядок списка", "Нічого, зберігати порядок списку",
        "Hiçbirini, listenin sırası kalsın", "何も置かず、リストの順番のまま", "都不提前，保持列表顺序", "都不提前，維持清單順序", "없음, 목록 순서 유지", "لا شيء، يبقى ترتيب القائمة", "कुछ नहीं, सूची का क्रम बना रहे"),
    "fl_claim": (
        "Add finds at once, even while Free Packages is not running", "Funde sofort hinzufügen, auch wenn Free Packages gerade nicht läuft",
        "Ajouter les trouvailles aussitôt, même si Free Packages est arrêté", "Añadir los hallazgos al momento, aunque Free Packages no esté en marcha",
        "Aggiungi subito le scoperte, anche se Free Packages non è in funzione", "Adicionar os achados na hora, mesmo com o Free Packages parado",
        "Vondsten meteen toevoegen, ook als Free Packages niet loopt", "Dodawaj znaleziska od razu, nawet gdy Free Packages nie działa", "Добавлять находки сразу, даже если Free Packages не запущен",
        "Додавати знахідки одразу, навіть якщо Free Packages не запущено", "Free Packages çalışmıyorken bile bulguları hemen ekle", "Free Packages が動いていなくても見つけたらすぐ追加する",
        "即使 Free Packages 未运行，也立即添加新发现", "即使 Free Packages 未執行，也立即新增新發現", "Free Packages가 실행 중이 아니어도 바로 추가", "إضافة ما يُعثر عليه فورًا حتى لو كان Free Packages متوقفًا",
        "Free Packages न चल रहा हो तब भी खोज तुरंत जोड़ें"),
    "fl_tell": (
        "Send a notification for", "Benachrichtigen bei", "Envoyer une notification pour", "Enviar una notificación por", "Invia una notifica per", "Enviar notificação para", "Melding sturen bij",
        "Powiadamiaj o", "Уведомлять о", "Сповіщати про", "Şunlar için bildirim gönder", "通知する対象", "在以下情况通知", "在以下情況通知", "알림을 보낼 대상", "إرسال إشعار عند", "इनके लिए सूचना भेजें"),
    "fl_tell_all": (
        "Every new find", "Jedem neuen Fund", "Chaque nouvelle trouvaille", "Cada hallazgo nuevo", "Ogni nuova scoperta", "Todo achado novo", "Elke nieuwe vondst", "Każdym nowym znalezisku",
        "Каждой новой находке", "Кожну нову знахідку", "Her yeni bulgu", "新しく見つけたものすべて", "每个新发现", "每個新發現", "새로 찾은 것 모두", "كل ما يُعثر عليه حديثًا", "हर नई खोज"),
    "fl_tell_timed": (
        "Only an offer with an end date", "Nur einem Angebot mit Enddatum", "Seulement une offre avec date de fin", "Solo una oferta con fecha de fin", "Solo un'offerta con una data di fine",
        "Só uma oferta com data de término", "Alleen een aanbieding met een einddatum", "Tylko ofercie z datą końca", "Только предложении с датой окончания", "Лише пропозицію з датою завершення",
        "Yalnızca bitiş tarihi olan bir teklif", "終了日のあるものだけ", "仅限有截止日期的优惠", "僅限有截止日期的優惠", "종료일이 있는 것만", "عرض ذي تاريخ انتهاء فقط", "केवल अंतिम तिथि वाला ऑफ़र"),
    "fl_tell_off": (
        "Nothing, only write it to the log", "Nichts, nur ins Protokoll schreiben", "Rien, seulement l'écrire dans le journal", "Nada, solo anotarlo en el registro", "Niente, scrivilo solo nel registro",
        "Nada, só escrever no registro", "Niets, alleen in het logboek zetten", "Niczym, tylko zapisz w dzienniku", "Ни о чём, только записывать в журнал", "Ні про що, лише записувати в журнал",
        "Hiçbiri, yalnızca günlüğe yaz", "通知せず、ログに書くだけ", "不通知，只写入日志", "不通知，只寫入記錄", "없음, 로그에만 기록", "لا شيء، يُكتب في السجل فقط", "कुछ नहीं, केवल लॉग में लिखें"),
    "fl_unreleased": (
        "Remember packages that are not out yet and add them on release", "Pakete merken, die noch nicht erschienen sind, und sie zum Erscheinen hinzufügen",
        "Retenir les paquets pas encore sortis et les ajouter à leur sortie", "Recordar los paquetes que aún no han salido y añadirlos cuando salgan",
        "Ricorda i pacchetti non ancora usciti e aggiungili all'uscita", "Lembrar dos pacotes ainda não lançados e adicioná-los no lançamento",
        "Pakketten onthouden die nog niet uit zijn en ze bij verschijnen toevoegen", "Zapamiętuj pakiety przed premierą i dodawaj je w dniu premiery",
        "Запоминать ещё не вышедшие пакеты и добавлять их после выхода", "Запам'ятовувати ще не випущені пакети й додавати їх після виходу", "Henüz çıkmamış paketleri unutma ve çıktıklarında ekle",
        "未発売のパッケージを覚えておき、発売時に追加する", "记住尚未发行的包，发行时再添加", "記住尚未發行的套件，發行時再新增", "아직 출시되지 않은 패키지를 기억했다가 출시되면 추가", "تذكّر الحزم التي لم تصدر بعد وإضافتها عند صدورها",
        "जो पैकेज अभी जारी नहीं हुए उन्हें याद रखें और जारी होने पर जोड़ें"),
    "fl_recheck": (
        "Look at those again every (hours)", "Diese erneut prüfen alle (Stunden)", "Les revérifier toutes les (heures)", "Volver a mirarlos cada (horas)", "Ricontrollali ogni (ore)",
        "Verificá-los de novo a cada (horas)", "Die opnieuw bekijken om de (uren)", "Sprawdzaj je ponownie co (godziny)", "Проверять их снова каждые (часы)", "Перевіряти їх знову кожні (години)",
        "Bunlara yeniden bak (saat)", "それらを再確認する間隔（時間）", "重新检查它们的间隔（小时）", "重新檢查它們的間隔（小時）", "이들을 다시 확인하는 간격(시간)", "إعادة فحصها كل (ساعات)", "उन्हें हर कितने घंटे में फिर देखें"),
    "fl_keep": (
        "Forget a find nobody added after (days)", "Nicht hinzugefügte Funde vergessen nach (Tagen)", "Oublier une trouvaille non ajoutée après (jours)", "Olvidar un hallazgo no añadido tras (días)",
        "Dimentica una scoperta non aggiunta dopo (giorni)", "Esquecer um achado não adicionado após (dias)", "Een niet toegevoegde vondst vergeten na (dagen)", "Zapomnij niedodane znalezisko po (dniach)",
        "Забывать недобавленную находку через (дни)", "Забувати недодану знахідку через (дні)", "Eklenmeyen bulguyu şu süre sonra unut (gün)", "追加されなかったものを忘れるまで（日）", "未添加的发现在多少天后忘记",
        "未新增的發現在多少天後忘記", "추가하지 않은 항목을 잊기까지(일)", "نسيان ما لم يُضف بعد (أيام)", "न जोड़ी गई खोज कितने दिन बाद भूलें"),
    "fl_now": (
        "Ask Steam now", "Steam jetzt fragen", "Demander à Steam maintenant", "Preguntar a Steam ahora", "Chiedi ora a Steam", "Perguntar à Steam agora", "Steam nu vragen", "Zapytaj Steam teraz",
        "Спросить Steam сейчас", "Запитати Steam зараз", "Steam'e şimdi sor", "今すぐ Steam に確認", "立即询问 Steam", "立即詢問 Steam", "지금 Steam에 확인", "اسأل Steam الآن", "अभी Steam से पूछें"),
    "fl_source": (
        "Steam live", "Steam live", "Steam direct", "Steam directo", "Steam diretta", "Steam ao vivo", "Steam live", "Steam na żywo", "Steam напрямую", "Steam наживо", "Steam canlı", "Steam ライブ", "Steam 实时",
        "Steam 即時", "Steam 실시간", "Steam مباشر", "Steam लाइव"),
    "fl_on": (
        "📡 Listening to Steam: a look at the list of changes every {n} min.", "📡 Steam wird mitgelesen: alle {n} Min. ein Blick in die Änderungsliste.",
        "📡 À l'écoute de Steam : un coup d'œil à la liste des changements toutes les {n} min.", "📡 Escuchando a Steam: un vistazo a la lista de cambios cada {n} min.",
        "📡 In ascolto di Steam: uno sguardo all'elenco delle modifiche ogni {n} min.", "📡 Ouvindo a Steam: uma olhada na lista de mudanças a cada {n} min.",
        "📡 Steam wordt gevolgd: elke {n} min. een blik op de lijst met wijzigingen.", "📡 Śledzenie Steam: rzut oka na listę zmian co {n} min.", "📡 Слежу за Steam: взгляд на список изменений каждые {n} мин.",
        "📡 Стежу за Steam: погляд на список змін кожні {n} хв.", "📡 Steam izleniyor: değişiklik listesine her {n} dk. bir bakış.", "📡 Steam を監視中：{n} 分ごとに変更リストを確認します。",
        "📡 正在跟踪 Steam：每 {n} 分钟查看一次变更列表。", "📡 正在追蹤 Steam：每 {n} 分鐘查看一次變更清單。", "📡 Steam 확인 중: {n}분마다 변경 목록을 봅니다.", "📡 متابعة Steam: نظرة على قائمة التغييرات كل {n} دقيقة.",
        "📡 Steam पर नज़र: हर {n} मिनट में बदलाव सूची देखी जाती है।"),
    "fl_off": (
        "📡 Steam's list of changes is no longer read.", "📡 Steams Änderungsliste wird nicht mehr mitgelesen.", "📡 La liste des changements de Steam n'est plus suivie.",
        "📡 Ya no se lee la lista de cambios de Steam.", "📡 L'elenco delle modifiche di Steam non viene più letto.", "📡 A lista de mudanças da Steam não é mais lida.",
        "📡 Steams lijst met wijzigingen wordt niet meer gevolgd.", "📡 Lista zmian Steam nie jest już śledzona.", "📡 Список изменений Steam больше не читается.", "📡 Список змін Steam більше не читається.",
        "📡 Steam'in değişiklik listesi artık okunmuyor.", "📡 Steam の変更リストの確認を止めました。", "📡 不再读取 Steam 的变更列表。", "📡 不再讀取 Steam 的變更清單。", "📡 Steam 변경 목록을 더 이상 읽지 않습니다.",
        "📡 لم تعد قائمة تغييرات Steam تُقرأ.", "📡 Steam की बदलाव सूची अब नहीं पढ़ी जाती।"),
    "fl_found": (
        "📡 New and free on Steam ({n}): {names}", "📡 Neu und gratis auf Steam ({n}): {names}", "📡 Nouveau et gratuit sur Steam ({n}) : {names}", "📡 Nuevo y gratis en Steam ({n}): {names}",
        "📡 Nuovo e gratis su Steam ({n}): {names}", "📡 Novo e grátis na Steam ({n}): {names}", "📡 Nieuw en gratis op Steam ({n}): {names}", "📡 Nowe i darmowe na Steam ({n}): {names}",
        "📡 Новое и бесплатное в Steam ({n}): {names}", "📡 Нове й безкоштовне в Steam ({n}): {names}", "📡 Steam'de yeni ve ücretsiz ({n}): {names}", "📡 Steam の新着無料（{n}）：{names}",
        "📡 Steam 新的免费内容（{n}）：{names}", "📡 Steam 新的免費內容（{n}）：{names}", "📡 Steam 새 무료 항목({n}): {names}", "📡 جديد ومجاني على Steam ({n}): {names}", "📡 Steam पर नया और मुफ़्त ({n}): {names}"),
    "fl_busy": (
        "asking Steam …", "Steam wird gefragt …", "Steam est interrogé …", "preguntando a Steam …", "richiesta a Steam …", "perguntando à Steam …", "Steam wordt gevraagd …", "pytanie do Steam …",
        "запрос к Steam …", "запит до Steam …", "Steam'e soruluyor …", "Steam に確認中…", "正在询问 Steam…", "正在詢問 Steam…", "Steam에 확인 중…", "جارٍ سؤال Steam …", "Steam से पूछा जा रहा है …"),
    "fl_failed": (
        "Steam does not answer, trying again soon ({error})", "Steam antwortet nicht, gleich noch ein Versuch ({error})", "Steam ne répond pas, nouvel essai bientôt ({error})",
        "Steam no responde, pronto otro intento ({error})", "Steam non risponde, presto un altro tentativo ({error})", "A Steam não responde, nova tentativa em breve ({error})",
        "Steam antwoordt niet, straks nog een poging ({error})", "Steam nie odpowiada, wkrótce kolejna próba ({error})", "Steam не отвечает, скоро новая попытка ({error})",
        "Steam не відповідає, скоро нова спроба ({error})", "Steam yanıt vermiyor, birazdan yeniden denenecek ({error})", "Steam が応答しません。まもなく再試行します（{error}）", "Steam 没有响应，稍后重试（{error}）",
        "Steam 沒有回應，稍後重試（{error}）", "Steam이 응답하지 않아 곧 다시 시도합니다({error})", "لا يستجيب Steam، محاولة أخرى قريبًا ({error})", "Steam जवाब नहीं दे रहा, जल्द फिर कोशिश होगी ({error})"),
    "fl_listening": (
        "listening", "hört mit", "à l'écoute", "a la escucha", "in ascolto", "ouvindo", "luistert mee", "nasłuchuje", "слушает", "слухає", "dinliyor", "監視中", "正在跟踪", "正在追蹤", "확인 중", "يتابع", "सुन रहा है"),
    "fl_numbers": (
        "{finds} finds, {waiting} not out yet", "{finds} Funde, {waiting} noch nicht erschienen", "{finds} trouvailles, {waiting} pas encore sorties", "{finds} hallazgos, {waiting} aún sin salir",
        "{finds} scoperte, {waiting} non ancora uscite", "{finds} achados, {waiting} ainda não lançados", "{finds} vondsten, {waiting} nog niet uit", "znaleziska: {finds}, przed premierą: {waiting}",
        "находок: {finds}, ещё не вышло: {waiting}", "знахідок: {finds}, ще не вийшло: {waiting}", "{finds} bulgu, {waiting} henüz çıkmadı", "発見 {finds} 件、未発売 {waiting} 件", "发现 {finds} 个，{waiting} 个尚未发行",
        "發現 {finds} 個，{waiting} 個尚未發行", "찾음 {finds}개, 미출시 {waiting}개", "عُثر على {finds}، ولم يصدر بعد {waiting}", "{finds} मिले, {waiting} अभी जारी नहीं"),
    "fl_catalog": (
        "Also refresh changed games in the Steam catalog (cache)", "Geänderte Spiele auch im Steam-Katalog (Cache) auffrischen",
        "Actualiser aussi les jeux modifiés dans le catalogue Steam (cache)", "Actualizar también los juegos modificados en el catálogo de Steam (caché)",
        "Aggiorna anche i giochi modificati nel catalogo di Steam (cache)", "Atualizar também os jogos alterados no catálogo da Steam (cache)",
        "Gewijzigde games ook in de Steam-catalogus (cache) verversen", "Odświeżaj też zmienione gry w katalogu Steam (pamięć podręczna)",
        "Обновлять изменённые игры и в каталоге Steam (кэш)", "Оновлювати змінені ігри й у каталозі Steam (кеш)", "Değişen oyunları Steam kataloğunda (önbellek) da yenile",
        "変更されたゲームを Steam カタログ（キャッシュ）でも更新する", "同时刷新 Steam 目录（缓存）中已变更的游戏", "同時更新 Steam 目錄（快取）中有變更的遊戲",
        "변경된 게임을 Steam 카탈로그(캐시)에서도 새로 고침", "تحديث الألعاب المتغيّرة في كتالوج Steam (ذاكرة التخزين المؤقت) أيضًا", "बदले हुए गेम Steam कैटलॉग (कैश) में भी ताज़ा करें"),
    "fl_kept": (
        "{n} catalog entries refreshed", "{n} Katalogeinträge aufgefrischt", "{n} entrées du catalogue actualisées", "{n} entradas del catálogo actualizadas",
        "{n} voci del catalogo aggiornate", "{n} entradas do catálogo atualizadas", "{n} catalogusitems ververst", "odświeżone wpisy katalogu: {n}",
        "обновлено записей каталога: {n}", "оновлено записів каталогу: {n}", "{n} katalog kaydı yenilendi", "カタログ {n} 件を更新", "已刷新 {n} 条目录记录", "已更新 {n} 筆目錄記錄",
        "카탈로그 항목 {n}개 새로 고침", "تم تحديث {n} من إدخالات الكتالوج", "कैटलॉग की {n} प्रविष्टियाँ ताज़ा"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
