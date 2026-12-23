"""Texts of the "Tripwire" settings (v4.3.7) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The Flutter app uses the same wording
(``flutter_preview/lib/core/tripwire_texts.dart`` is made from this table by ``packaging/gen_tripwire_texts.py``).
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "tw_title": (
        "Tripwire: watch the playtime", "Stolperdraht: Spielzeit überwachen", "Fil d'alerte : surveiller le temps de jeu",
        "Alarma: vigilar el tiempo de juego", "Allarme: controlla il tempo di gioco", "Alarme: vigiar o tempo de jogo",
        "Struikeldraad: speeltijd bewaken", "Czujka: pilnowanie czasu gry", "Растяжка: контроль времени игры",
        "Розтяжка: контроль часу гри", "Tuzak teli: oyun süresini izle", "見張り番：プレイ時間の監視", "绊线：监视游戏时间", "絆線：監視遊戲時間",
        "감시선: 플레이 시간 감시", "سلك الإنذار: مراقبة وقت اللعب", "चौकीदार: खेल के समय पर नज़र"),
    "tw_hint": (
        "The app asks Steam regularly for its own hours and speaks up when nothing is added although games run, or when both numbers do not match. Steam often reports late, so it waits patiently first. Needs the Steam Web API key.",
        "Die App fragt Steam regelmäßig nach dessen eigenen Stunden und meldet sich, wenn trotz laufender Spiele nichts dazukommt oder die Zahlen nicht zusammenpassen. Steam meldet oft verspätet, deshalb wartet sie erst geduldig ab. Braucht den Steam-Web-API-Schlüssel.",
        "L'application demande régulièrement à Steam ses propres heures et vous prévient si rien ne s'ajoute alors que des jeux tournent, ou si les chiffres ne concordent pas. Steam répond souvent en retard, elle patiente donc d'abord. Nécessite la clé Steam Web API.",
        "La aplicación pregunta a Steam con regularidad por sus propias horas y avisa si no se suma nada aunque haya juegos en marcha, o si las cifras no coinciden. Steam suele informar tarde, por eso primero espera con paciencia. Necesita la clave de la Steam Web API.",
        "L'app chiede regolarmente a Steam le sue ore e avvisa se non si aggiunge nulla mentre i giochi sono attivi, o se i numeri non coincidono. Steam spesso aggiorna in ritardo, perciò prima aspetta con pazienza. Richiede la chiave Steam Web API.",
        "O aplicativo pergunta regularmente à Steam pelas horas dela e avisa quando nada é somado com jogos em execução, ou quando os números não batem. A Steam costuma atualizar com atraso, por isso ele primeiro espera com paciência. Precisa da chave da Steam Web API.",
        "De app vraagt Steam regelmatig naar de eigen uren en meldt zich als er niets bijkomt terwijl er spellen draaien, of als de getallen niet kloppen. Steam meldt vaak laat, dus wacht de app eerst geduldig. Heeft de Steam Web API-sleutel nodig.",
        "Aplikacja regularnie pyta Steam o jego własne godziny i daje znać, gdy mimo działających gier nic nie przybywa albo liczby się nie zgadzają. Steam często podaje dane z opóźnieniem, więc najpierw cierpliwie czeka. Wymaga klucza Steam Web API.",
        "Приложение регулярно спрашивает у Steam его собственные часы и сообщает, если при запущенных играх ничего не прибавляется или числа не сходятся. Steam часто обновляет данные с опозданием, поэтому сначала оно терпеливо ждёт. Нужен ключ Steam Web API.",
        "Застосунок регулярно запитує у Steam його власні години й повідомляє, якщо під час роботи ігор нічого не додається або числа не збігаються. Steam часто оновлює дані із запізненням, тому спершу він терпляче чекає. Потрібен ключ Steam Web API.",
        "Uygulama Steam'e düzenli olarak kendi saatlerini sorar; oyunlar çalıştığı hâlde süre eklenmiyorsa veya sayılar uyuşmuyorsa haber verir. Steam çoğu zaman geç bildirir, bu yüzden önce sabırla bekler. Steam Web API anahtarı gerekir.",
        "アプリは定期的に Steam 側の時間を確認し、ゲームが動いているのに時間が増えないときや数字が合わないときに知らせます。Steam の反映は遅れがちなので、まずは気長に待ちます。Steam Web API キーが必要です。",
        "应用会定期向 Steam 查询其记录的时长；如果游戏在运行却没有增加时间，或双方数字不一致，就会提醒你。Steam 经常延迟更新，因此会先耐心等待。需要 Steam Web API 密钥。",
        "應用程式會定期向 Steam 查詢其記錄的時數；如果遊戲在執行卻沒有增加時間，或雙方數字不一致，就會提醒你。Steam 經常延遲更新，因此會先耐心等待。需要 Steam Web API 金鑰。",
        "앱이 정기적으로 Steam의 시간을 확인해, 게임이 실행 중인데 시간이 늘지 않거나 숫자가 맞지 않으면 알려 줍니다. Steam은 늦게 반영하는 일이 많아 먼저 충분히 기다립니다. Steam Web API 키가 필요합니다.",
        "يسأل التطبيق Steam بانتظام عن ساعاته ويُنبّهك إذا لم يُضَف شيء رغم تشغيل الألعاب، أو إذا لم تتطابق الأرقام. كثيرًا ما يتأخر Steam في التحديث، لذلك ينتظر بصبر أولًا. يحتاج إلى مفتاح Steam Web API.",
        "ऐप नियमित रूप से Steam से उसके अपने घंटे पूछता है और बताता है जब गेम चलने पर भी समय नहीं बढ़ता या संख्याएँ मेल नहीं खातीं। Steam अक्सर देर से अपडेट करता है, इसलिए पहले धैर्य से इंतज़ार होता है। Steam Web API कुंजी चाहिए।"),
    "tw_on": (
        "Watch the playtime (recommended)", "Spielzeit überwachen (empfohlen)", "Surveiller le temps de jeu (recommandé)", "Vigilar el tiempo de juego (recomendado)",
        "Controlla il tempo di gioco (consigliato)", "Vigiar o tempo de jogo (recomendado)", "Speeltijd bewaken (aanbevolen)", "Pilnuj czasu gry (zalecane)",
        "Следить за временем игры (рекомендуется)", "Стежити за часом гри (рекомендовано)", "Oyun süresini izle (önerilir)", "プレイ時間を監視する（推奨）",
        "监视游戏时间（推荐）", "監視遊戲時間（建議）", "플레이 시간 감시 (권장)", "مراقبة وقت اللعب (موصى به)", "खेल के समय पर नज़र रखें (अनुशंसित)"),
    "tw_stall": (
        "Tell me when Steam adds no playtime", "Melden, wenn Steam keine Spielzeit dazuzählt", "Me prévenir si Steam n'ajoute pas de temps de jeu",
        "Avisar cuando Steam no sume tiempo de juego", "Avvisa se Steam non aggiunge tempo di gioco", "Avisar quando a Steam não somar tempo de jogo",
        "Melden als Steam geen speeltijd bijtelt", "Powiadom, gdy Steam nie dolicza czasu gry", "Сообщать, если Steam не прибавляет время игры",
        "Повідомляти, якщо Steam не додає час гри", "Steam oyun süresi eklemezse haber ver", "Steam がプレイ時間を加算しないときに知らせる",
        "当 Steam 没有增加游戏时间时提醒", "當 Steam 沒有增加遊戲時間時提醒", "Steam이 플레이 시간을 더하지 않으면 알림", "نبّهني إذا لم يُضف Steam وقت لعب", "Steam समय न जोड़े तो बताएँ"),
    "tw_diff": (
        "Tell me when the app and Steam show different hours", "Melden, wenn App und Steam verschiedene Stunden zeigen", "Me prévenir si l'application et Steam affichent des heures différentes",
        "Avisar cuando la aplicación y Steam muestren horas distintas", "Avvisa se l'app e Steam mostrano ore diverse", "Avisar quando o aplicativo e a Steam mostrarem horas diferentes",
        "Melden als app en Steam verschillende uren tonen", "Powiadom, gdy aplikacja i Steam pokazują różne godziny", "Сообщать, если в приложении и Steam разные часы",
        "Повідомляти, якщо в застосунку та Steam різні години", "Uygulama ve Steam farklı saat gösterirse haber ver", "アプリと Steam の時間が違うときに知らせる",
        "当应用与 Steam 显示的时长不同时提醒", "當應用程式與 Steam 顯示的時數不同時提醒", "앱과 Steam의 시간이 다르면 알림", "نبّهني إذا اختلفت الساعات بين التطبيق وSteam", "ऐप और Steam के घंटे अलग हों तो बताएँ"),
    "tw_minutes": (
        "Minutes without new playtime before an alarm (30–1440, recommended 120)", "Minuten ohne neue Spielzeit bis zur Meldung (30–1440, empfohlen 120)", "Minutes sans nouveau temps de jeu avant l'alerte (30–1440, conseillé 120)",
        "Minutos sin tiempo nuevo antes de avisar (30–1440, recomendado 120)", "Minuti senza nuovo tempo prima dell'avviso (30–1440, consigliato 120)", "Minutos sem tempo novo até o aviso (30–1440, recomendado 120)",
        "Minuten zonder nieuwe speeltijd tot de melding (30–1440, aanbevolen 120)", "Minuty bez nowego czasu gry do alarmu (30–1440, zalecane 120)", "Минут без нового времени до сообщения (30–1440, рекомендуется 120)",
        "Хвилин без нового часу до сповіщення (30–1440, рекомендовано 120)", "Uyarıdan önce yeni süre olmadan geçen dakika (30–1440, önerilen 120)", "知らせるまでの、時間が増えない分数（30〜1440、推奨 120）",
        "提醒前没有新增时间的分钟数（30–1440，推荐 120）", "提醒前沒有新增時間的分鐘數（30–1440，建議 120）", "알리기 전까지 시간이 늘지 않은 분 (30–1440, 권장 120)", "دقائق بلا وقت جديد قبل التنبيه (30–1440، الموصى به 120)", "चेतावनी से पहले बिना नए समय के मिनट (30–1440, अनुशंसित 120)"),
    "tw_diff_hours": (
        "Allowed difference in hours (0.5–100, recommended 3)", "Erlaubter Unterschied in Stunden (0,5–100, empfohlen 3)", "Écart toléré en heures (0,5–100, conseillé 3)",
        "Diferencia permitida en horas (0,5–100, recomendado 3)", "Differenza ammessa in ore (0,5–100, consigliato 3)", "Diferença permitida em horas (0,5–100, recomendado 3)",
        "Toegestaan verschil in uren (0,5–100, aanbevolen 3)", "Dozwolona różnica w godzinach (0,5–100, zalecane 3)", "Допустимая разница в часах (0,5–100, рекомендуется 3)",
        "Допустима різниця в годинах (0,5–100, рекомендовано 3)", "İzin verilen saat farkı (0,5–100, önerilen 3)", "許容する時間差（0.5〜100 時間、推奨 3）",
        "允许的小时差（0.5–100，推荐 3）", "允許的小時差（0.5–100，建議 3）", "허용되는 시간 차이 (0.5–100, 권장 3)", "الفرق المسموح بالساعات (0.5–100، الموصى به 3)", "अनुमत अंतर घंटों में (0.5–100, अनुशंसित 3)"),
    "tw_check_minutes": (
        "Ask Steam every … minutes (5–120, recommended 10)", "Steam alle … Minuten fragen (5–120, empfohlen 10)", "Interroger Steam toutes les … minutes (5–120, conseillé 10)",
        "Preguntar a Steam cada … minutos (5–120, recomendado 10)", "Chiedi a Steam ogni … minuti (5–120, consigliato 10)", "Perguntar à Steam a cada … minutos (5–120, recomendado 10)",
        "Steam elke … minuten vragen (5–120, aanbevolen 10)", "Pytaj Steam co … minut (5–120, zalecane 10)", "Спрашивать Steam каждые … минут (5–120, рекомендуется 10)",
        "Запитувати Steam кожні … хвилин (5–120, рекомендовано 10)", "Steam'e … dakikada bir sor (5–120, önerilen 10)", "Steam に確認する間隔（5〜120 分、推奨 10）",
        "每隔 … 分钟查询 Steam（5–120，推荐 10）", "每隔 … 分鐘查詢 Steam（5–120，建議 10）", "Steam 확인 간격(분) (5–120, 권장 10)", "سؤال Steam كل … دقيقة (5–120، الموصى به 10)", "हर … मिनट में Steam से पूछें (5–120, अनुशंसित 10)"),
    "tw_confirm": (
        "Checks in a row before an alarm (1–20, recommended 3)", "Auffällige Prüfungen in Folge bis zur Meldung (1–20, empfohlen 3)", "Contrôles suspects d'affilée avant l'alerte (1–20, conseillé 3)",
        "Comprobaciones seguidas antes de avisar (1–20, recomendado 3)", "Controlli di fila prima dell'avviso (1–20, consigliato 3)", "Verificações seguidas até o aviso (1–20, recomendado 3)",
        "Controles op rij tot de melding (1–20, aanbevolen 3)", "Kontrole z rzędu do alarmu (1–20, zalecane 3)", "Проверок подряд до сообщения (1–20, рекомендуется 3)",
        "Перевірок поспіль до сповіщення (1–20, рекомендовано 3)", "Uyarıdan önce art arda kontrol (1–20, önerilen 3)", "知らせるまでの連続確認回数（1〜20、推奨 3）",
        "提醒前连续异常的检查次数（1–20，推荐 3）", "提醒前連續異常的檢查次數（1–20，建議 3）", "알리기 전 연속 확인 횟수 (1–20, 권장 3)", "فحوص متتالية قبل التنبيه (1–20، الموصى به 3)", "चेतावनी से पहले लगातार जाँचें (1–20, अनुशंसित 3)"),
    "tw_learn": (
        "Learn how late Steam usually reports, and wait longer if needed (recommended)", "Lernen, wie spät Steam sonst meldet, und bei Bedarf länger warten (empfohlen)", "Apprendre le retard habituel de Steam et attendre plus si besoin (recommandé)",
        "Aprender cuánto suele tardar Steam y esperar más si hace falta (recomendado)", "Impara quanto tarda di solito Steam e aspetta di più se serve (consigliato)", "Aprender o atraso habitual da Steam e esperar mais se preciso (recomendado)",
        "Leren hoe laat Steam meestal meldt en zo nodig langer wachten (aanbevolen)", "Ucz się, jak późno zwykle zgłasza Steam, i w razie potrzeby czekaj dłużej (zalecane)", "Запоминать обычную задержку Steam и при необходимости ждать дольше (рекомендуется)",
        "Запам'ятовувати звичну затримку Steam і за потреби чекати довше (рекомендовано)", "Steam'in olağan gecikmesini öğren, gerekirse daha uzun bekle (önerilir)", "Steam の普段の遅れを学習し、必要なら長く待つ（推奨）",
        "学习 Steam 平时的延迟，必要时等待更久（推荐）", "學習 Steam 平時的延遲，必要時等待更久（建議）", "Steam의 평소 지연을 학습해 필요하면 더 기다림 (권장)", "تعلّم تأخر Steam المعتاد والانتظار أطول عند الحاجة (موصى به)", "Steam की सामान्य देरी सीखें और ज़रूरत हो तो ज़्यादा रुकें (अनुशंसित)"),
    "tw_repeat_hours": (
        "Remind me of the same problem after … hours (0 = never, recommended 24)", "Nach … Stunden erneut an dasselbe Problem erinnern (0 = nie, empfohlen 24)", "Rappeler le même problème après … heures (0 = jamais, conseillé 24)",
        "Recordar el mismo problema tras … horas (0 = nunca, recomendado 24)", "Ricorda lo stesso problema dopo … ore (0 = mai, consigliato 24)", "Lembrar do mesmo problema após … horas (0 = nunca, recomendado 24)",
        "Na … uur opnieuw aan hetzelfde probleem herinneren (0 = nooit, aanbevolen 24)", "Przypomnij o tym samym problemie po … godzinach (0 = nigdy, zalecane 24)", "Напомнить о той же проблеме через … часов (0 = никогда, рекомендуется 24)",
        "Нагадати про ту саму проблему через … годин (0 = ніколи, рекомендовано 24)", "Aynı sorunu … saat sonra yeniden hatırlat (0 = asla, önerilen 24)", "同じ問題を再度知らせるまでの時間（0 = しない、推奨 24）",
        "… 小时后再次提醒同一问题（0 = 从不，推荐 24）", "… 小時後再次提醒同一問題（0 = 從不，建議 24）", "같은 문제를 …시간 뒤 다시 알림 (0 = 안 함, 권장 24)", "التذكير بالمشكلة نفسها بعد … ساعة (0 = أبدًا، الموصى به 24)", "उसी समस्या की याद … घंटे बाद दिलाएँ (0 = कभी नहीं, अनुशंसित 24)"),
    "tw_recovered": (
        "Also tell me when it is fine again", "Auch melden, wenn wieder alles stimmt", "Me prévenir aussi quand tout est rentré dans l'ordre", "Avisar también cuando vuelva a estar bien",
        "Avvisa anche quando torna tutto a posto", "Avisar também quando voltar ao normal", "Ook melden als alles weer klopt", "Powiadom też, gdy znów jest dobrze",
        "Сообщать и о том, что всё снова в порядке", "Повідомляти й тоді, коли все знову гаразд", "Düzeldiğinde de haber ver", "元に戻ったときも知らせる",
        "恢复正常时也提醒", "恢復正常時也提醒", "다시 정상이 되면 그것도 알림", "نبّهني أيضًا عند عودة كل شيء إلى طبيعته", "फिर ठीक होने पर भी बताएँ"),
    "tw_action": (
        "When single games get no playtime", "Wenn einzelne Spiele keine Spielzeit bekommen", "Si certains jeux ne reçoivent pas de temps", "Cuando algunos juegos no suman tiempo",
        "Se singoli giochi non ricevono tempo", "Quando alguns jogos não recebem tempo", "Als losse spellen geen speeltijd krijgen", "Gdy pojedyncze gry nie dostają czasu",
        "Если отдельные игры не получают время", "Якщо окремі ігри не отримують час", "Tek tek oyunlara süre eklenmezse", "一部のゲームだけ時間が増えないとき",
        "当个别游戏没有增加时间时", "當個別遊戲沒有增加時間時", "일부 게임만 시간이 늘지 않을 때", "عندما لا تحصل ألعاب معينة على وقت", "जब कुछ गेम को समय न मिले"),
    "tw_action_notify": (
        "Only tell me (recommended)", "Nur melden (empfohlen)", "Seulement prévenir (recommandé)", "Solo avisar (recomendado)", "Avvisa soltanto (consigliato)", "Apenas avisar (recomendado)",
        "Alleen melden (aanbevolen)", "Tylko powiadom (zalecane)", "Только сообщить (рекомендуется)", "Лише повідомити (рекомендовано)", "Yalnızca haber ver (önerilir)", "知らせるだけ（推奨）",
        "仅提醒（推荐）", "僅提醒（建議）", "알리기만 함 (권장)", "التنبيه فقط (موصى به)", "केवल बताएँ (अनुशंसित)"),
    "tw_action_restart": (
        "Tell me and start these games again once", "Melden und diese Spiele einmal neu starten", "Prévenir et relancer ces jeux une fois", "Avisar y reiniciar esos juegos una vez",
        "Avvisa e riavvia questi giochi una volta", "Avisar e reiniciar esses jogos uma vez", "Melden en deze spellen één keer herstarten", "Powiadom i raz uruchom te gry ponownie",
        "Сообщить и один раз перезапустить эти игры", "Повідомити й один раз перезапустити ці ігри", "Haber ver ve bu oyunları bir kez yeniden başlat", "知らせて、そのゲームを一度だけ再起動する",
        "提醒并将这些游戏重启一次", "提醒並將這些遊戲重新啟動一次", "알리고 해당 게임을 한 번 다시 시작", "التنبيه وإعادة تشغيل هذه الألعاب مرة واحدة", "बताएँ और इन गेम को एक बार फिर शुरू करें"),
    "tw_ignore": (
        "Never check these games (AppIDs, separated by commas)", "Diese Spiele nie prüfen (AppIDs, mit Komma getrennt)", "Ne jamais vérifier ces jeux (AppID séparés par des virgules)",
        "No comprobar nunca estos juegos (AppID separados por comas)", "Non controllare mai questi giochi (AppID separati da virgole)", "Nunca verificar estes jogos (AppIDs separados por vírgulas)",
        "Deze spellen nooit controleren (AppID's, met komma's)", "Nigdy nie sprawdzaj tych gier (AppID po przecinku)", "Никогда не проверять эти игры (AppID через запятую)",
        "Ніколи не перевіряти ці ігри (AppID через кому)", "Bu oyunları hiç kontrol etme (virgülle ayrılmış AppID)", "確認しないゲーム（AppID をカンマ区切り）",
        "从不检查这些游戏（AppID，用逗号分隔）", "從不檢查這些遊戲（AppID，以逗號分隔）", "확인하지 않을 게임 (쉼표로 구분한 AppID)", "عدم فحص هذه الألعاب أبدًا (أرقام AppID مفصولة بفواصل)", "इन गेम को कभी न जाँचें (AppID, अल्पविराम से अलग)"),
    "tw_check": (
        "Check now", "Jetzt prüfen", "Vérifier maintenant", "Comprobar ahora", "Controlla ora", "Verificar agora", "Nu controleren", "Sprawdź teraz",
        "Проверить сейчас", "Перевірити зараз", "Şimdi kontrol et", "今すぐ確認", "立即检查", "立即檢查", "지금 확인", "افحص الآن", "अभी जाँचें"),
    "tw_state_off": (
        "Switched off.", "Ausgeschaltet.", "Désactivé.", "Desactivado.", "Disattivato.", "Desativado.", "Uitgeschakeld.", "Wyłączone.", "Выключено.", "Вимкнено.", "Kapalı.", "オフです。",
        "已关闭。", "已關閉。", "꺼져 있습니다.", "متوقف.", "बंद है।"),
    "tw_state_idle": (
        "Nothing to watch: no playtime games are running.", "Nichts zu überwachen: Es laufen keine Spielzeit-Spiele.", "Rien à surveiller : aucun jeu ne tourne pour le temps de jeu.",
        "Nada que vigilar: no hay juegos sumando tiempo.", "Niente da controllare: nessun gioco attivo per il tempo.", "Nada a vigiar: nenhum jogo somando tempo.",
        "Niets te bewaken: er draaien geen speeltijdspellen.", "Nie ma czego pilnować: nie działają gry na czas.", "Следить не за чем: игры на время не запущены.",
        "Нема за чим стежити: ігри на час не запущені.", "İzlenecek bir şey yok: süre için çalışan oyun yok.", "監視対象なし：プレイ時間用のゲームは動いていません。",
        "没有可监视的内容：没有正在挂时长的游戏。", "沒有可監視的內容：沒有正在掛時數的遊戲。", "감시할 것이 없습니다: 실행 중인 플레이 시간 게임이 없습니다.", "لا شيء للمراقبة: لا توجد ألعاب تعمل لوقت اللعب.", "नज़र रखने को कुछ नहीं: समय वाला कोई गेम नहीं चल रहा।"),
    "tw_state_wait": (
        "Asking Steam for the first time …", "Steam wird zum ersten Mal gefragt …", "Première demande à Steam …", "Preguntando a Steam por primera vez …", "Prima richiesta a Steam …", "Perguntando à Steam pela primeira vez …",
        "Steam wordt voor het eerst gevraagd …", "Pierwsze pytanie do Steam …", "Первый запрос к Steam …", "Перший запит до Steam …", "Steam'e ilk kez soruluyor …", "Steam に初めて確認しています…",
        "正在首次查询 Steam …", "正在首次查詢 Steam …", "Steam에 처음 확인하는 중 …", "جارٍ سؤال Steam لأول مرة …", "Steam से पहली बार पूछा जा रहा है …"),
    "tw_state_no_key": (
        "Not possible: without a Steam Web API key there are no numbers from Steam to compare with.", "Nicht möglich: Ohne Steam-Web-API-Schlüssel gibt es keine Zahlen von Steam zum Vergleichen.", "Impossible : sans clé Steam Web API, il n'y a pas de chiffres de Steam à comparer.",
        "No es posible: sin clave de la Steam Web API no hay cifras de Steam con las que comparar.", "Non possibile: senza chiave Steam Web API non ci sono numeri di Steam da confrontare.", "Não é possível: sem a chave da Steam Web API não há números da Steam para comparar.",
        "Niet mogelijk: zonder Steam Web API-sleutel zijn er geen getallen van Steam om te vergelijken.", "Niemożliwe: bez klucza Steam Web API nie ma liczb ze Steam do porównania.", "Невозможно: без ключа Steam Web API нет чисел Steam для сравнения.",
        "Неможливо: без ключа Steam Web API немає чисел Steam для порівняння.", "Mümkün değil: Steam Web API anahtarı olmadan karşılaştırılacak Steam verisi yok.", "確認できません：Steam Web API キーがないと、比較する Steam の数字を取得できません。",
        "无法检查：没有 Steam Web API 密钥，就没有可对比的 Steam 数据。", "無法檢查：沒有 Steam Web API 金鑰，就沒有可對比的 Steam 資料。", "불가능: Steam Web API 키가 없으면 비교할 Steam 수치가 없습니다.", "غير ممكن: بدون مفتاح Steam Web API لا توجد أرقام من Steam للمقارنة.", "संभव नहीं: Steam Web API कुंजी के बिना तुलना के लिए Steam की संख्याएँ नहीं हैं।"),
    "tw_state_error": (
        "Steam did not answer. That is no alarm; the app asks again later.", "Steam hat nicht geantwortet. Das ist kein Alarm, die App fragt später noch einmal.", "Steam n'a pas répondu. Ce n'est pas une alerte ; l'application redemandera plus tard.",
        "Steam no ha respondido. No es una alarma; la aplicación volverá a preguntar.", "Steam non ha risposto. Non è un allarme; l'app chiederà di nuovo più tardi.", "A Steam não respondeu. Isso não é um alarme; o aplicativo pergunta de novo mais tarde.",
        "Steam gaf geen antwoord. Dat is geen alarm; de app vraagt het later opnieuw.", "Steam nie odpowiedział. To nie alarm; aplikacja zapyta później.", "Steam не ответил. Это не тревога: приложение спросит позже.",
        "Steam не відповів. Це не тривога: застосунок запитає пізніше.", "Steam yanıt vermedi. Bu bir alarm değil; uygulama sonra yeniden sorar.", "Steam から応答がありません。異常ではなく、後でもう一度確認します。",
        "Steam 没有响应。这不是警报，应用稍后会再次查询。", "Steam 沒有回應。這不是警報，應用程式稍後會再次查詢。", "Steam이 응답하지 않았습니다. 경보가 아니며 나중에 다시 확인합니다.", "لم يُجب Steam. هذا ليس إنذارًا؛ سيسأل التطبيق لاحقًا.", "Steam ने जवाब नहीं दिया। यह चेतावनी नहीं है; ऐप बाद में फिर पूछेगा।"),
    "tw_state_ok": (
        "Last check {time}: nothing unusual, {games} games running.", "Letzte Prüfung {time}: nichts auffällig, {games} Spiele laufen.", "Dernier contrôle {time} : rien d'anormal, {games} jeux en marche.",
        "Última comprobación {time}: nada raro, {games} juegos en marcha.", "Ultimo controllo {time}: niente di strano, {games} giochi attivi.", "Última verificação {time}: nada incomum, {games} jogos em execução.",
        "Laatste controle {time}: niets bijzonders, {games} spellen actief.", "Ostatnia kontrola {time}: nic podejrzanego, działające gry: {games}.", "Последняя проверка {time}: всё в норме, запущено игр: {games}.",
        "Остання перевірка {time}: усе гаразд, запущено ігор: {games}.", "Son kontrol {time}: olağan dışı bir şey yok, {games} oyun çalışıyor.", "最終確認 {time}：異常なし、{games} 本が動作中。",
        "上次检查 {time}：无异常，{games} 个游戏在运行。", "上次檢查 {time}：無異常，{games} 個遊戲在執行。", "마지막 확인 {time}: 이상 없음, 게임 {games}개 실행 중.", "آخر فحص {time}: لا شيء غير عادي، {games} ألعاب تعمل.", "पिछली जाँच {time}: कुछ असामान्य नहीं, {games} गेम चल रहे हैं।"),
    "tw_state_bad": (
        "Last check {time}: something is wrong with {count} games. Details are in the log.", "Letzte Prüfung {time}: Bei {count} Spielen stimmt etwas nicht. Einzelheiten stehen im Protokoll.", "Dernier contrôle {time} : problème avec {count} jeux. Détails dans le journal.",
        "Última comprobación {time}: algo falla en {count} juegos. Detalles en el registro.", "Ultimo controllo {time}: qualcosa non va in {count} giochi. Dettagli nel registro.", "Última verificação {time}: há algo errado com {count} jogos. Detalhes no registro.",
        "Laatste controle {time}: er klopt iets niet bij {count} spellen. Details staan in het logboek.", "Ostatnia kontrola {time}: coś jest nie tak, liczba gier: {count}. Szczegóły w dzienniku.", "Последняя проверка {time}: проблемы, игр: {count}. Подробности в журнале.",
        "Остання перевірка {time}: проблеми, ігор: {count}. Подробиці в журналі.", "Son kontrol {time}: {count} oyunda bir sorun var. Ayrıntılar günlükte.", "最終確認 {time}：{count} 本に問題があります。詳細はログをご覧ください。",
        "上次检查 {time}：{count} 个游戏有问题。详情见日志。", "上次檢查 {time}：{count} 個遊戲有問題。詳情見記錄。", "마지막 확인 {time}: 게임 {count}개에 문제가 있습니다. 자세한 내용은 로그를 보세요.", "آخر فحص {time}: هناك مشكلة في {count} ألعاب. التفاصيل في السجل.", "पिछली जाँच {time}: {count} गेम में कुछ गड़बड़ है। विवरण लॉग में है।"),
    "tw_learned": (
        "Longest normal delay of Steam so far: {minutes} minutes.", "Längste normale Verspätung von Steam bisher: {minutes} Minuten.", "Plus long retard normal de Steam jusqu'ici : {minutes} minutes.",
        "Mayor retraso normal de Steam hasta ahora: {minutes} minutos.", "Ritardo normale più lungo di Steam finora: {minutes} minuti.", "Maior atraso normal da Steam até agora: {minutes} minutos.",
        "Langste normale vertraging van Steam tot nu toe: {minutes} minuten.", "Najdłuższe zwykłe opóźnienie Steam do tej pory: {minutes} min.", "Самая долгая обычная задержка Steam: {minutes} мин.",
        "Найдовша звична затримка Steam: {minutes} хв.", "Steam'in şimdiye kadarki en uzun olağan gecikmesi: {minutes} dakika.", "これまでの Steam の通常の遅れ（最長）：{minutes} 分。",
        "目前 Steam 最长的正常延迟：{minutes} 分钟。", "目前 Steam 最長的正常延遲：{minutes} 分鐘。", "지금까지 Steam의 가장 긴 정상 지연: {minutes}분.", "أطول تأخر عادي لـ Steam حتى الآن: {minutes} دقيقة.", "अब तक Steam की सबसे लंबी सामान्य देरी: {minutes} मिनट।"),
    "tw_msg_all": (
        "{count} games are running, but Steam has added no playtime to any of them for {minutes} minutes. Is Steam online and signed in to the right account?",
        "{count} Spiele laufen, aber Steam hat seit {minutes} Minuten bei keinem Spielzeit dazugezählt. Ist Steam online und mit dem richtigen Konto angemeldet?",
        "{count} jeux tournent, mais Steam n'a ajouté de temps à aucun depuis {minutes} minutes. Steam est-il en ligne et connecté au bon compte ?",
        "Hay {count} juegos en marcha, pero Steam no suma tiempo a ninguno desde hace {minutes} minutos. ¿Está Steam en línea y con la cuenta correcta?",
        "{count} giochi sono attivi, ma Steam non aggiunge tempo a nessuno da {minutes} minuti. Steam è online e con l'account giusto?",
        "{count} jogos estão em execução, mas a Steam não soma tempo a nenhum há {minutes} minutos. A Steam está online e na conta certa?",
        "Er draaien {count} spellen, maar Steam heeft bij geen enkel spel al {minutes} minuten speeltijd bijgeteld. Is Steam online en bij het juiste account aangemeld?",
        "Działające gry: {count}, ale Steam od {minutes} minut nie doliczył czasu żadnej z nich. Czy Steam jest online i na właściwym koncie?",
        "Запущено игр: {count}, но Steam уже {minutes} мин. не прибавляет время ни одной. Steam в сети и вошёл в нужный аккаунт?",
        "Запущено ігор: {count}, але Steam уже {minutes} хв не додає час жодній. Steam у мережі та ввійшов у потрібний акаунт?",
        "{count} oyun çalışıyor ama Steam {minutes} dakikadır hiçbirine süre eklemedi. Steam çevrimiçi mi ve doğru hesapta mı?",
        "{count} 本が動作中ですが、Steam は {minutes} 分間どのゲームにも時間を加算していません。Steam はオンラインで、正しいアカウントですか？",
        "有 {count} 个游戏在运行，但 Steam 已有 {minutes} 分钟没有为任何游戏增加时间。Steam 是否在线并登录了正确的账号？",
        "有 {count} 個遊戲在執行，但 Steam 已有 {minutes} 分鐘沒有為任何遊戲增加時間。Steam 是否在線上並登入了正確的帳號？",
        "게임 {count}개가 실행 중이지만 Steam이 {minutes}분 동안 어느 게임에도 시간을 더하지 않았습니다. Steam이 온라인이고 올바른 계정인가요?",
        "تعمل {count} ألعاب، لكن Steam لم يُضف وقتًا لأي منها منذ {minutes} دقيقة. هل Steam متصل وبالحساب الصحيح؟",
        "{count} गेम चल रहे हैं, पर Steam ने {minutes} मिनट से किसी में समय नहीं जोड़ा। क्या Steam ऑनलाइन है और सही खाते में है?"),
    "tw_msg_stall": (
        "Steam has added no playtime for {minutes} minutes to: {names}.", "Steam zählt seit {minutes} Minuten keine Spielzeit bei: {names}.", "Depuis {minutes} minutes, Steam n'ajoute pas de temps à : {names}.",
        "Steam no suma tiempo desde hace {minutes} minutos a: {names}.", "Da {minutes} minuti Steam non aggiunge tempo a: {names}.", "Há {minutes} minutos a Steam não soma tempo a: {names}.",
        "Steam telt al {minutes} minuten geen speeltijd bij: {names}.", "Steam od {minutes} minut nie dolicza czasu grom: {names}.", "Steam уже {minutes} мин. не прибавляет время: {names}.",
        "Steam уже {minutes} хв не додає час: {names}.", "Steam {minutes} dakikadır şunlara süre eklemiyor: {names}.", "Steam は {minutes} 分間、次のゲームに時間を加算していません：{names}。",
        "Steam 已有 {minutes} 分钟没有为以下游戏增加时间：{names}。", "Steam 已有 {minutes} 分鐘沒有為以下遊戲增加時間：{names}。", "Steam이 {minutes}분 동안 시간을 더하지 않은 게임: {names}.", "لم يُضف Steam وقتًا منذ {minutes} دقيقة إلى: {names}.", "Steam ने {minutes} मिनट से इनमें समय नहीं जोड़ा: {names}।"),
    "tw_msg_diff": (
        "The app and Steam show different hours: {names}. Steam's number is the one that counts.", "App und Steam zeigen verschiedene Stunden: {names}. Es gilt die Zahl von Steam.", "L'application et Steam affichent des heures différentes : {names}. C'est le chiffre de Steam qui compte.",
        "La aplicación y Steam muestran horas distintas: {names}. La cifra válida es la de Steam.", "L'app e Steam mostrano ore diverse: {names}. Vale il numero di Steam.", "O aplicativo e a Steam mostram horas diferentes: {names}. Vale o número da Steam.",
        "De app en Steam tonen verschillende uren: {names}. Het getal van Steam telt.", "Aplikacja i Steam pokazują różne godziny: {names}. Liczy się wartość ze Steam.", "В приложении и Steam разные часы: {names}. Верно число Steam.",
        "У застосунку та Steam різні години: {names}. Правильне число Steam.", "Uygulama ve Steam farklı saat gösteriyor: {names}. Geçerli olan Steam'in sayısı.", "アプリと Steam の時間が違います：{names}。正しいのは Steam の数字です。",
        "应用与 Steam 显示的时长不同：{names}。以 Steam 的数字为准。", "應用程式與 Steam 顯示的時數不同：{names}。以 Steam 的數字為準。", "앱과 Steam의 시간이 다릅니다: {names}. Steam의 수치가 기준입니다.", "يعرض التطبيق وSteam ساعات مختلفة: {names}. رقم Steam هو المعتمد.", "ऐप और Steam अलग घंटे दिखाते हैं: {names}। Steam की संख्या मान्य है।"),
    "tw_diff_one": (
        "{name} (app {app} h, Steam {steam} h)", "{name} (App {app} h, Steam {steam} h)", "{name} (application {app} h, Steam {steam} h)", "{name} (aplicación {app} h, Steam {steam} h)", "{name} (app {app} h, Steam {steam} h)", "{name} (aplicativo {app} h, Steam {steam} h)",
        "{name} (app {app} u, Steam {steam} u)", "{name} (aplikacja {app} h, Steam {steam} h)", "{name} (приложение {app} ч, Steam {steam} ч)", "{name} (застосунок {app} год, Steam {steam} год)", "{name} (uygulama {app} sa, Steam {steam} sa)", "{name}（アプリ {app} 時間、Steam {steam} 時間）",
        "{name}（应用 {app} 小时，Steam {steam} 小时）", "{name}（應用程式 {app} 小時，Steam {steam} 小時）", "{name} (앱 {app}시간, Steam {steam}시간)", "{name} (التطبيق {app} س، Steam {steam} س)", "{name} (ऐप {app} घं, Steam {steam} घं)"),
    "tw_msg_ok": (
        "All clear, the numbers are right again: {names}.", "Entwarnung, die Zahlen stimmen wieder: {names}.", "Fin d'alerte, les chiffres sont de nouveau justes : {names}.", "Todo en orden, las cifras vuelven a cuadrar: {names}.", "Cessato allarme, i numeri tornano: {names}.", "Tudo certo, os números voltaram a bater: {names}.",
        "Alles weer in orde, de getallen kloppen weer: {names}.", "Odwołanie alarmu, liczby znów się zgadzają: {names}.", "Отбой, числа снова верны: {names}.", "Відбій, числа знову правильні: {names}.", "Sorun geçti, sayılar yeniden doğru: {names}.", "解消しました。数字は再び正常です：{names}。",
        "警报解除，数字已恢复正常：{names}。", "警報解除，數字已恢復正常：{names}。", "해제: 숫자가 다시 맞습니다: {names}.", "زال الإنذار، عادت الأرقام صحيحة: {names}.", "सब ठीक, संख्याएँ फिर सही हैं: {names}।"),
    "tw_msg_restart": (
        "Starting again: {names}.", "Wird neu gestartet: {names}.", "Relance : {names}.", "Reiniciando: {names}.", "Riavvio: {names}.", "Reiniciando: {names}.", "Wordt opnieuw gestart: {names}.", "Ponowne uruchamianie: {names}.",
        "Перезапуск: {names}.", "Перезапуск: {names}.", "Yeniden başlatılıyor: {names}.", "再起動します：{names}。", "正在重新启动：{names}。", "正在重新啟動：{names}。", "다시 시작 중: {names}.", "تجري إعادة التشغيل: {names}.", "फिर शुरू हो रहे हैं: {names}।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
