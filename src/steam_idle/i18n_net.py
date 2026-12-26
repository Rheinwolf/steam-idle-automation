"""Texts about an internet outage (v4.8.9) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. ``packaging/net_l10n.py`` writes the rows named in
``PHONE`` into the phone apps, so PC and phone say the same thing.
"""
from __future__ import annotations

from .i18n_net_history import PHONE as _HISTORY_PHONE, ROWS as _HISTORY_ROWS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "net_title": (
        "Internet outage", "Internet-Ausfall", "Panne d'internet", "Corte de internet", "Internet assente", "Queda da internet", "Internetstoring",
        "Awaria internetu", "Обрыв интернета", "Обрив інтернету", "İnternet kesintisi", "インターネットの切断", "网络中断", "網路中斷", "인터넷 끊김",
        "انقطاع الإنترنت", "इंटरनेट बंद होना"),
    "net_hint": (
        "When the internet drops, the games keep running and only Free Packages waits. Afterwards the app compares with Steam and catches up on what did not arrive.",
        "Fällt das Internet aus, laufen die Spiele weiter und nur Free Packages wartet. Danach vergleicht die App mit Steam und holt nach, was nicht angekommen ist.",
        "Si internet tombe, les jeux continuent et seul Free Packages attend. Ensuite, l'application compare avec Steam et rattrape ce qui n'est pas arrivé.",
        "Si se cae internet, los juegos siguen y solo Free Packages espera. Después la aplicación compara con Steam y recupera lo que no ha llegado.",
        "Se internet cade, i giochi continuano e solo Free Packages aspetta. Poi l'app confronta con Steam e recupera ciò che non è arrivato.",
        "Se a internet cair, os jogos continuam e só o Free Packages espera. Depois o aplicativo compara com a Steam e recupera o que não chegou.",
        "Valt het internet uit, dan draaien de spellen door en wacht alleen Free Packages. Daarna vergelijkt de app met Steam en haalt in wat niet is aangekomen.",
        "Gdy internet zniknie, gry działają dalej, a czeka tylko Free Packages. Potem aplikacja porównuje dane ze Steam i nadrabia to, co nie dotarło.",
        "Если интернет пропал, игры работают дальше, ждёт только Free Packages. Потом приложение сверяется со Steam и навёрстывает то, что не дошло.",
        "Якщо інтернет зник, ігри працюють далі, чекає лише Free Packages. Потім застосунок звіряється зі Steam і надолужує те, що не дійшло.",
        "İnternet kesilince oyunlar çalışmaya devam eder, yalnızca Free Packages bekler. Sonra uygulama Steam ile karşılaştırır ve ulaşmayanı telafi eder.",
        "インターネットが切れてもゲームは動き続け、Free Packages だけが待機します。復旧後に Steam と照合し、届かなかった分を取り戻します。",
        "断网时游戏继续运行，只有 Free Packages 会等待。恢复后应用会与 Steam 核对，并补上没有送达的部分。",
        "斷網時遊戲繼續執行，只有 Free Packages 會等待。恢復後應用程式會與 Steam 核對，並補上沒有送達的部分。",
        "인터넷이 끊겨도 게임은 계속 실행되고 Free Packages만 기다립니다. 이후 앱이 Steam과 비교해 도착하지 않은 것을 채웁니다.",
        "عند انقطاع الإنترنت تستمر الألعاب ولا ينتظر إلا Free Packages. بعد ذلك يقارن التطبيق مع Steam ويعوّض ما لم يصل.",
        "इंटरनेट बंद होने पर गेम चलते रहते हैं, केवल Free Packages रुकता है। बाद में ऐप Steam से मिलान करता है और जो नहीं पहुँचा उसे पूरा करता है।"),
    "net_watch": (
        "Notice when the internet is gone (recommended)", "Erkennen, wenn das Internet weg ist (empfohlen)", "Détecter la perte d'internet (recommandé)",
        "Detectar cuando no hay internet (recomendado)", "Rileva quando manca internet (consigliato)", "Perceber quando a internet cai (recomendado)",
        "Merken wanneer het internet weg is (aanbevolen)", "Wykrywaj brak internetu (zalecane)", "Замечать пропажу интернета (рекомендуется)",
        "Помічати зникнення інтернету (рекомендовано)", "İnternetin kesildiğini fark et (önerilir)", "インターネットの切断を検知する（推奨）", "检测网络中断（推荐）",
        "偵測網路中斷（建議）", "인터넷 끊김 감지 (권장)", "ملاحظة انقطاع الإنترنت (موصى به)", "इंटरनेट जाने का पता लगाएँ (अनुशंसित)"),
    "net_check_minutes": (
        "Check every … minutes whether the internet is there (1–60, recommended 1)", "Alle … Minuten prüfen, ob das Internet da ist (1–60, empfohlen 1)",
        "Vérifier internet toutes les … minutes (1–60, conseillé 1)", "Comprobar internet cada … minutos (1–60, recomendado 1)",
        "Controlla internet ogni … minuti (1–60, consigliato 1)", "Verificar a internet a cada … minutos (1–60, recomendado 1)",
        "Elke … minuten controleren of er internet is (1–60, aanbevolen 1)", "Sprawdzaj internet co … minut (1–60, zalecane 1)",
        "Проверять интернет каждые … минут (1–60, рекомендуется 1)", "Перевіряти інтернет кожні … хвилин (1–60, рекомендовано 1)",
        "İnterneti her … dakikada bir denetle (1–60, önerilen 1)", "接続を確認する間隔（分、1–60、推奨 1）", "每隔几分钟检查网络（1–60，推荐 1）",
        "每隔幾分鐘檢查網路（1–60，建議 1）", "인터넷 확인 간격(분, 1–60, 권장 1)", "فحص الإنترنت كل … دقيقة (1–60، الموصى به 1)", "हर … मिनट में इंटरनेट जाँचें (1–60, अनुशंसित 1)"),
    "net_compare": (
        "Compare with Steam afterwards (recommended)", "Danach mit Steam vergleichen (empfohlen)", "Comparer ensuite avec Steam (recommandé)",
        "Comparar después con Steam (recomendado)", "Confronta poi con Steam (consigliato)", "Comparar depois com a Steam (recomendado)",
        "Daarna met Steam vergelijken (aanbevolen)", "Potem porównaj ze Steam (zalecane)", "Потом сверить со Steam (рекомендуется)",
        "Потім звірити зі Steam (рекомендовано)", "Sonra Steam ile karşılaştır (önerilir)", "復旧後に Steam と照合する（推奨）", "恢复后与 Steam 核对（推荐）",
        "恢復後與 Steam 核對（建議）", "이후 Steam과 비교 (권장)", "المقارنة مع Steam بعد ذلك (موصى به)", "बाद में Steam से मिलान करें (अनुशंसित)"),
    "net_compare_minutes": (
        "Give Steam this many minutes to report (30–720, recommended 120)", "So viele Minuten hat Steam Zeit zum Melden (30–720, empfohlen 120)",
        "Minutes laissées à Steam pour répondre (30–720, conseillé 120)", "Minutos que tiene Steam para informar (30–720, recomendado 120)",
        "Minuti concessi a Steam per aggiornare (30–720, consigliato 120)", "Minutos que a Steam tem para informar (30–720, recomendado 120)",
        "Zoveel minuten krijgt Steam om te melden (30–720, aanbevolen 120)", "Tyle minut ma Steam na odpowiedź (30–720, zalecane 120)",
        "Сколько минут ждать данных Steam (30–720, рекомендуется 120)", "Скільки хвилин чекати даних Steam (30–720, рекомендовано 120)",
        "Steam'in bildirmesi için dakika (30–720, önerilen 120)", "Steam の反映を待つ時間（分、30–720、推奨 120）", "等待 Steam 更新的分钟数（30–720，推荐 120）",
        "等待 Steam 更新的分鐘數（30–720，建議 120）", "Steam 반영을 기다리는 시간(분, 30–720, 권장 120)", "الدقائق المتاحة لـ Steam ليُحدّث (30–720، الموصى به 120)",
        "Steam को बताने के लिए इतने मिनट (30–720, अनुशंसित 120)"),
    "net_catch_up": (
        "Catch up on missing playtime and achievements (recommended)", "Fehlende Spielzeit und Achievements nachholen (empfohlen)",
        "Rattraper le temps de jeu et les succès manquants (recommandé)", "Recuperar tiempo de juego y logros que falten (recomendado)",
        "Recupera tempo di gioco e achievement mancanti (consigliato)", "Recuperar tempo de jogo e conquistas que faltam (recomendado)",
        "Ontbrekende speeltijd en prestaties inhalen (aanbevolen)", "Nadrabiaj brakujący czas gry i osiągnięcia (zalecane)",
        "Навёрстывать недостающее время и достижения (рекомендуется)", "Надолужувати відсутній час і досягнення (рекомендовано)",
        "Eksik oyun süresini ve başarımları telafi et (önerilir)", "足りないプレイ時間と実績を取り戻す（推奨）", "补上缺少的游戏时间和成就（推荐）",
        "補上缺少的遊戲時間和成就（建議）", "빠진 플레이 시간과 도전 과제 채우기 (권장)", "تعويض وقت اللعب والإنجازات الناقصة (موصى به)",
        "छूटा हुआ खेल समय और उपलब्धियाँ पूरी करें (अनुशंसित)"),
    "net_min_minutes": (
        "Only report outages from this many minutes (0–120, recommended 2)", "Ausfälle erst ab so vielen Minuten melden (0–120, empfohlen 2)",
        "Signaler les pannes à partir de … minutes (0–120, conseillé 2)", "Avisar solo de cortes desde … minutos (0–120, recomendado 2)",
        "Segnala solo interruzioni da … minuti (0–120, consigliato 2)", "Avisar só de quedas a partir de … minutos (0–120, recomendado 2)",
        "Storingen pas melden vanaf zoveel minuten (0–120, aanbevolen 2)", "Zgłaszaj awarie dopiero od tylu minut (0–120, zalecane 2)",
        "Сообщать об обрывах от стольких минут (0–120, рекомендуется 2)", "Повідомляти про обриви від стількох хвилин (0–120, рекомендовано 2)",
        "Yalnızca şu kadar dakikadan uzun kesintileri bildir (0–120, önerilen 2)", "知らせる切断の最短時間（分、0–120、推奨 2）", "中断至少几分钟才提醒（0–120，推荐 2）",
        "中斷至少幾分鐘才提醒（0–120，建議 2）", "이 시간(분) 이상 끊겼을 때만 알림 (0–120, 권장 2)", "الإبلاغ فقط عن انقطاع من … دقيقة (0–120، الموصى به 2)",
        "इतने मिनट से लंबी रुकावट ही बताएँ (0–120, अनुशंसित 2)"),
    "net_note_back": (
        "Tell me when the internet is back (recommended)", "Melden, wenn das Internet wieder da ist (empfohlen)", "Me prévenir quand internet revient (recommandé)",
        "Avisar cuando vuelva internet (recomendado)", "Avvisa quando torna internet (consigliato)", "Avisar quando a internet voltar (recomendado)",
        "Melden als het internet terug is (aanbevolen)", "Powiadom, gdy internet wróci (zalecane)", "Сообщить, когда интернет вернётся (рекомендуется)",
        "Повідомити, коли інтернет повернеться (рекомендовано)", "İnternet gelince haber ver (önerilir)", "復旧したら知らせる（推奨）", "网络恢复时提醒（推荐）",
        "網路恢復時提醒（建議）", "인터넷이 돌아오면 알림 (권장)", "أخبرني عند عودة الإنترنت (موصى به)", "इंटरनेट लौटने पर बताएँ (अनुशंसित)"),
    "net_note_result": (
        "Tell me what the comparison found (recommended)", "Ergebnis des Vergleichs melden (empfohlen)", "M'annoncer le résultat de la comparaison (recommandé)",
        "Avisar del resultado de la comparación (recomendado)", "Avvisa con l'esito del confronto (consigliato)", "Avisar o resultado da comparação (recomendado)",
        "Uitkomst van de vergelijking melden (aanbevolen)", "Powiadom o wyniku porównania (zalecane)", "Сообщить результат сверки (рекомендуется)",
        "Повідомити результат звірки (рекомендовано)", "Karşılaştırma sonucunu bildir (önerilir)", "照合の結果を知らせる（推奨）", "通知核对结果（推荐）",
        "通知核對結果（建議）", "비교 결과 알림 (권장)", "أخبرني بنتيجة المقارنة (موصى به)", "मिलान का नतीजा बताएँ (अनुशंसित)"),
    "net_board": (
        "Show the result once as a board in the phone app (recommended)", "Ergebnis einmal als Info-Tafel in der Handy-App zeigen (empfohlen)",
        "Afficher une fois le résultat dans l'appli mobile (recommandé)", "Mostrar una vez el resultado en la app del móvil (recomendado)",
        "Mostra una volta l'esito nell'app del telefono (consigliato)", "Mostrar o resultado uma vez no app do celular (recomendado)",
        "Uitkomst eenmaal als bord in de telefoonapp tonen (aanbevolen)", "Pokaż wynik raz na tablicy w aplikacji na telefonie (zalecane)",
        "Один раз показать результат в приложении на телефоне (рекомендуется)", "Один раз показати результат у застосунку на телефоні (рекомендовано)",
        "Sonucu telefon uygulamasında bir kez göster (önerilir)", "結果をスマホアプリで一度表示する（推奨）", "在手机应用中显示一次结果（推荐）",
        "在手機應用程式中顯示一次結果（建議）", "휴대폰 앱에 결과를 한 번 표시 (권장)", "عرض النتيجة مرة واحدة في تطبيق الهاتف (موصى به)",
        "नतीजा फ़ोन ऐप में एक बार दिखाएँ (अनुशंसित)"),
    "net_check": (
        "Check now", "Jetzt prüfen", "Vérifier maintenant", "Comprobar ahora", "Controlla ora", "Verificar agora", "Nu controleren", "Sprawdź teraz", "Проверить сейчас",
        "Перевірити зараз", "Şimdi denetle", "今すぐ確認", "立即检查", "立即檢查", "지금 확인", "افحص الآن", "अभी जाँचें"),
    "net_state_online": (
        "The internet is there (checked at {time}).", "Das Internet ist da (geprüft um {time}).", "Internet fonctionne (vérifié à {time}).", "Hay internet (comprobado a las {time}).",
        "Internet c'è (controllato alle {time}).", "A internet está funcionando (verificado às {time}).", "Er is internet (gecontroleerd om {time}).", "Internet działa (sprawdzono o {time}).",
        "Интернет есть (проверено в {time}).", "Інтернет є (перевірено о {time}).", "İnternet var ({time} itibarıyla).", "インターネットは正常です（{time} に確認）。", "网络正常（{time} 检查）。",
        "網路正常（{time} 檢查）。", "인터넷 정상 ({time} 확인).", "الإنترنت يعمل (فُحص في {time}).", "इंटरनेट चालू है ({time} पर जाँचा)।"),
    "net_state_offline": (
        "No internet for {clock}. The games keep running.", "Seit {clock} kein Internet. Die Spiele laufen weiter.", "Pas d'internet depuis {clock}. Les jeux continuent.",
        "Sin internet desde hace {clock}. Los juegos siguen.", "Senza internet da {clock}. I giochi continuano.", "Sem internet há {clock}. Os jogos continuam.",
        "Al {clock} geen internet. De spellen draaien door.", "Brak internetu od {clock}. Gry działają dalej.", "Нет интернета уже {clock}. Игры работают дальше.",
        "Немає інтернету вже {clock}. Ігри працюють далі.", "{clock} süredir internet yok. Oyunlar çalışıyor.", "{clock} 前からオフライン。ゲームは動いています。", "已断网 {clock}，游戏继续运行。",
        "已斷網 {clock}，遊戲繼續執行。", "{clock}째 인터넷 없음. 게임은 계속 실행됩니다.", "لا إنترنت منذ {clock}. الألعاب مستمرة.", "{clock} से इंटरनेट नहीं। गेम चल रहे हैं।"),
    "net_state_wait": (
        "Not checked yet.", "Noch nicht geprüft.", "Pas encore vérifié.", "Aún sin comprobar.", "Non ancora controllato.", "Ainda não verificado.", "Nog niet gecontroleerd.",
        "Jeszcze nie sprawdzono.", "Ещё не проверено.", "Ще не перевірено.", "Henüz denetlenmedi.", "まだ確認していません。", "尚未检查。", "尚未檢查。", "아직 확인하지 않았습니다.", "لم يُفحص بعد.", "अभी जाँचा नहीं गया।"),
    "net_state_off": (
        "Switched off.", "Ausgeschaltet.", "Désactivé.", "Desactivado.", "Disattivato.", "Desativado.", "Uitgeschakeld.", "Wyłączone.", "Выключено.", "Вимкнено.", "Kapalı.", "オフです。",
        "已关闭。", "已關閉。", "꺼짐.", "متوقف.", "बंद है।"),
    "net_log_gone": (
        "📡 The internet is gone. Games that keep running: {games}. Free Packages waits. Next look every {minutes} min.",
        "📡 Das Internet ist weg. Spiele laufen weiter: {games}. Free Packages wartet. Nachgesehen wird alle {minutes} Min.",
        "📡 Internet est coupé. Jeux qui continuent : {games}. Free Packages attend. Vérification toutes les {minutes} min.",
        "📡 Se ha ido internet. Juegos que siguen: {games}. Free Packages espera. Se comprueba cada {minutes} min.",
        "📡 Internet è caduto. Giochi che continuano: {games}. Free Packages aspetta. Controllo ogni {minutes} min.",
        "📡 A internet caiu. Jogos que continuam: {games}. O Free Packages espera. Verificação a cada {minutes} min.",
        "📡 Het internet is weg. Spellen die doordraaien: {games}. Free Packages wacht. Controle elke {minutes} min.",
        "📡 Internet zniknął. Gry działają dalej: {games}. Free Packages czeka. Sprawdzanie co {minutes} min.",
        "📡 Интернет пропал. Игр работает дальше: {games}. Free Packages ждёт. Проверка каждые {minutes} мин.",
        "📡 Інтернет зник. Ігор працює далі: {games}. Free Packages чекає. Перевірка кожні {minutes} хв.",
        "📡 İnternet kesildi. Çalışmaya devam eden oyun: {games}. Free Packages bekliyor. Her {minutes} dk denetlenir.",
        "📡 インターネットが切れました。動作中のゲーム：{games}。Free Packages は待機中。{minutes} 分ごとに確認します。",
        "📡 网络断开。继续运行的游戏：{games}。Free Packages 等待中。每 {minutes} 分钟检查一次。",
        "📡 網路斷線。繼續執行的遊戲：{games}。Free Packages 等待中。每 {minutes} 分鐘檢查一次。",
        "📡 인터넷이 끊겼습니다. 계속 실행 중인 게임: {games}. Free Packages는 대기합니다. {minutes}분마다 확인합니다.",
        "📡 انقطع الإنترنت. الألعاب المستمرة: {games}. ينتظر Free Packages. يُفحص كل {minutes} دقيقة.",
        "📡 इंटरनेट चला गया। चलते गेम: {games}। Free Packages रुका है। हर {minutes} मिनट में जाँच।"),
    "net_log_short": (
        "📶 The internet is back, it was gone for {clock}.", "📶 Das Internet ist wieder da, es war {clock} weg.", "📶 Internet est revenu après {clock}.", "📶 Internet ha vuelto tras {clock}.",
        "📶 Internet è tornato dopo {clock}.", "📶 A internet voltou depois de {clock}.", "📶 Het internet is terug na {clock}.", "📶 Internet wrócił po {clock}.", "📶 Интернет вернулся через {clock}.",
        "📶 Інтернет повернувся через {clock}.", "📶 İnternet {clock} sonra geri geldi.", "📶 {clock} ぶりに復旧しました。", "📶 网络在中断 {clock} 后恢复。", "📶 網路在中斷 {clock} 後恢復。",
        "📶 {clock} 만에 인터넷이 돌아왔습니다.", "📶 عاد الإنترنت بعد {clock}.", "📶 इंटरनेट {clock} बाद लौट आया।"),
    "net_log_later": (
        "The library is loaded as soon as the internet is back.", "Die Bibliothek wird geladen, sobald das Internet wieder da ist.", "La bibliothèque sera chargée dès le retour d'internet.",
        "La biblioteca se cargará en cuanto vuelva internet.", "La libreria verrà caricata appena torna internet.", "A biblioteca será carregada assim que a internet voltar.",
        "De bibliotheek wordt geladen zodra het internet terug is.", "Biblioteka zostanie wczytana, gdy internet wróci.", "Библиотека загрузится, как только вернётся интернет.",
        "Бібліотека завантажиться, щойно повернеться інтернет.", "İnternet gelir gelmez kütüphane yüklenir.", "ライブラリは復旧後に読み込みます。", "网络恢复后将加载游戏库。", "網路恢復後將載入收藏庫。",
        "인터넷이 돌아오면 라이브러리를 불러옵니다.", "ستُحمَّل المكتبة فور عودة الإنترنت.", "इंटरनेट लौटते ही लाइब्रेरी लोड होगी।"),
    "net_back_title": (
        "The PC is online again", "Der PC ist wieder online", "Le PC est de nouveau en ligne", "El PC vuelve a estar en línea", "Il PC è di nuovo online", "O PC está online de novo", "De pc is weer online",
        "Komputer jest znów online", "ПК снова в сети", "ПК знову в мережі", "Bilgisayar yeniden çevrimiçi", "PC がオンラインに戻りました", "电脑已重新联网", "電腦已重新連網", "PC가 다시 온라인입니다",
        "عاد الحاسوب إلى الإنترنت", "पीसी फिर ऑनलाइन है"),
    "net_back_text": (
        "It was offline for {clock}. Games that kept running: {games}. The app now checks whether everything arrived at Steam.",
        "Er war {clock} offline. Spiele liefen weiter: {games}. Jetzt prüft die App, ob alles bei Steam angekommen ist.",
        "Il était hors ligne pendant {clock}. Jeux restés actifs : {games}. L'application vérifie si tout est arrivé chez Steam.",
        "Estuvo {clock} sin conexión. Juegos que siguieron: {games}. La aplicación comprueba si todo llegó a Steam.",
        "È stato offline per {clock}. Giochi rimasti attivi: {games}. Ora l'app controlla se tutto è arrivato a Steam.",
        "Ficou {clock} offline. Jogos que continuaram: {games}. Agora o aplicativo verifica se tudo chegou à Steam.",
        "Hij was {clock} offline. Spellen die doordraaiden: {games}. De app controleert nu of alles bij Steam is aangekomen.",
        "Był offline przez {clock}. Gry, które działały dalej: {games}. Aplikacja sprawdza, czy wszystko dotarło do Steam.",
        "Он был не в сети {clock}. Игр продолжало работать: {games}. Приложение проверяет, всё ли дошло до Steam.",
        "Він був не в мережі {clock}. Ігор працювало далі: {games}. Застосунок перевіряє, чи все дійшло до Steam.",
        "{clock} çevrimdışıydı. Çalışmayı sürdüren oyun: {games}. Uygulama şimdi her şeyin Steam'e ulaşıp ulaşmadığına bakıyor.",
        "{clock} オフラインでした。動き続けたゲーム：{games}。すべて Steam に届いたか確認しています。", "离线了 {clock}。继续运行的游戏：{games}。应用正在核对是否都已送达 Steam。",
        "離線了 {clock}。繼續執行的遊戲：{games}。應用程式正在核對是否都已送達 Steam。", "{clock} 동안 오프라인이었습니다. 계속 실행된 게임: {games}. 모두 Steam에 도착했는지 확인하는 중입니다.",
        "كان دون اتصال لمدة {clock}. الألعاب التي استمرت: {games}. يتحقق التطبيق الآن من وصول كل شيء إلى Steam.",
        "यह {clock} ऑफ़लाइन था। चलते रहे गेम: {games}। ऐप अब देख रहा है कि सब Steam तक पहुँचा या नहीं।"),
    "net_back_plain": (
        "It was offline for {clock}. Games that kept running: {games}.", "Er war {clock} offline. Spiele liefen weiter: {games}.", "Il était hors ligne pendant {clock}. Jeux restés actifs : {games}.",
        "Estuvo {clock} sin conexión. Juegos que siguieron: {games}.", "È stato offline per {clock}. Giochi rimasti attivi: {games}.", "Ficou {clock} offline. Jogos que continuaram: {games}.",
        "Hij was {clock} offline. Spellen die doordraaiden: {games}.", "Był offline przez {clock}. Gry, które działały dalej: {games}.", "Он был не в сети {clock}. Игр продолжало работать: {games}.",
        "Він був не в мережі {clock}. Ігор працювало далі: {games}.", "{clock} çevrimdışıydı. Çalışmayı sürdüren oyun: {games}.", "{clock} オフラインでした。動き続けたゲーム：{games}。",
        "离线了 {clock}。继续运行的游戏：{games}。", "離線了 {clock}。繼續執行的遊戲：{games}。", "{clock} 동안 오프라인이었습니다. 계속 실행된 게임: {games}.",
        "كان دون اتصال لمدة {clock}. الألعاب التي استمرت: {games}.", "यह {clock} ऑफ़लाइन था। चलते रहे गेम: {games}।"),
    "net_good": (
        "The PC was offline, but all is well", "Der PC war offline, aber alles gut", "Le PC était hors ligne, mais tout va bien", "El PC estuvo sin conexión, pero todo bien",
        "Il PC era offline, ma va tutto bene", "O PC ficou offline, mas está tudo bem", "De pc was offline, maar alles is goed", "Komputer był offline, ale wszystko gra",
        "ПК был не в сети, но всё хорошо", "ПК був не в мережі, але все гаразд", "Bilgisayar çevrimdışıydı ama her şey yolunda", "PC はオフラインでしたが、問題ありません", "电脑断过网，但一切正常",
        "電腦斷過網，但一切正常", "PC가 오프라인이었지만 문제없습니다", "كان الحاسوب دون اتصال، لكن كل شيء بخير", "पीसी ऑफ़लाइन था, पर सब ठीक है"),
    "net_good_sub": (
        "The games did not even notice.", "Die Spiele haben nicht mal was gemerkt.", "Les jeux n'ont rien remarqué.", "Los juegos ni se enteraron.", "I giochi non se ne sono nemmeno accorti.",
        "Os jogos nem perceberam.", "De spellen hebben er niets van gemerkt.", "Gry nawet nie zauważyły.", "Игры даже не заметили.", "Ігри навіть не помітили.", "Oyunlar fark etmedi bile.",
        "ゲームは気づきもしませんでした。", "游戏甚至都没察觉。", "遊戲甚至都沒察覺。", "게임은 눈치채지도 못했습니다.", "الألعاب لم تلاحظ شيئًا.", "गेम को पता भी नहीं चला।"),
    "net_partly": (
        "The PC was offline, and Steam missed something", "Der PC war offline, und Steam hat was verpasst", "Le PC était hors ligne et Steam a raté quelque chose",
        "El PC estuvo sin conexión y Steam se perdió algo", "Il PC era offline e Steam si è perso qualcosa", "O PC ficou offline e a Steam perdeu algo", "De pc was offline en Steam heeft iets gemist",
        "Komputer był offline i Steam coś przegapił", "ПК был не в сети, и Steam кое-что пропустил", "ПК був не в мережі, і Steam дещо пропустив", "Bilgisayar çevrimdışıydı, Steam bir şeyi kaçırdı",
        "PC のオフライン中に Steam が一部を取りこぼしました", "电脑断过网，Steam 漏掉了一些", "電腦斷過網，Steam 漏掉了一些", "PC가 오프라인인 동안 Steam이 일부를 놓쳤습니다", "كان الحاسوب دون اتصال وفات Steam شيء",
        "पीसी ऑफ़लाइन था और Steam से कुछ छूट गया"),
    "net_partly_sub": (
        "Steam blinked. The app did not.", "Steam hat geblinzelt. Die App nicht.", "Steam a cligné des yeux. Pas l'application.", "Steam parpadeó. La aplicación no.", "Steam ha battuto ciglio. L'app no.",
        "A Steam piscou. O aplicativo não.", "Steam knipperde. De app niet.", "Steam mrugnął. Aplikacja nie.", "Steam моргнул. Приложение нет.", "Steam кліпнув. Застосунок ні.", "Steam göz kırptı. Uygulama kırpmadı.",
        "Steam は見逃しましたが、アプリは見ていました。", "Steam 眨了下眼，应用没有。", "Steam 眨了下眼，應用程式沒有。", "Steam은 한눈을 팔았지만 앱은 아니었습니다.", "رمش Steam، أما التطبيق فلا.", "Steam की पलक झपकी, ऐप की नहीं।"),
    "net_unsure": (
        "The PC was offline, and Steam keeps quiet about it", "Der PC war offline, und Steam schweigt dazu", "Le PC était hors ligne et Steam reste muet", "El PC estuvo sin conexión y Steam no dice nada",
        "Il PC era offline e Steam tace", "O PC ficou offline e a Steam não diz nada", "De pc was offline en Steam zwijgt erover", "Komputer był offline, a Steam milczy", "ПК был не в сети, а Steam молчит",
        "ПК був не в мережі, а Steam мовчить", "Bilgisayar çevrimdışıydı, Steam sessiz", "PC のオフライン中について Steam から返答がありません", "电脑断过网，Steam 没有给出答复", "電腦斷過網，Steam 沒有給出答覆",
        "PC가 오프라인이었고 Steam은 답이 없습니다", "كان الحاسوب دون اتصال وSteam صامت", "पीसी ऑफ़लाइन था और Steam चुप है"),
    "net_unsure_sub": (
        "Not everything could be checked.", "Nicht alles ließ sich nachprüfen.", "Tout n'a pas pu être vérifié.", "No se pudo comprobar todo.", "Non è stato possibile controllare tutto.", "Nem tudo pôde ser verificado.",
        "Niet alles kon worden gecontroleerd.", "Nie wszystko dało się sprawdzić.", "Не всё удалось проверить.", "Не все вдалося перевірити.", "Her şey denetlenemedi.", "すべては確認できませんでした。", "有些内容无法核对。",
        "有些內容無法核對。", "모두 확인하지는 못했습니다.", "تعذّر التحقق من كل شيء.", "सब कुछ जाँचा नहीं जा सका।"),
    "net_off_for": (
        "Offline for {clock}", "{clock} offline", "Hors ligne pendant {clock}", "Sin conexión durante {clock}", "Offline per {clock}", "Offline por {clock}", "{clock} offline", "Offline przez {clock}", "Не в сети {clock}",
        "Не в мережі {clock}", "{clock} çevrimdışı", "オフライン {clock}", "离线 {clock}", "離線 {clock}", "오프라인 {clock}", "دون اتصال لمدة {clock}", "{clock} ऑफ़लाइन"),
    "net_li_games": (
        "Games that kept running: {games}", "Spiele liefen weiter: {games}", "Jeux restés actifs : {games}", "Juegos que siguieron: {games}", "Giochi rimasti attivi: {games}", "Jogos que continuaram: {games}",
        "Spellen die doordraaiden: {games}", "Gry, które działały dalej: {games}", "Игр продолжало работать: {games}", "Ігор працювало далі: {games}", "Çalışmayı sürdüren oyun: {games}", "動き続けたゲーム：{games}",
        "继续运行的游戏：{games}", "繼續執行的遊戲：{games}", "계속 실행된 게임: {games}", "الألعاب التي استمرت: {games}", "चलते रहे गेम: {games}"),
    "net_li_time_ok": (
        "Playtime arrived at Steam", "Spielzeit ist bei Steam angekommen", "Temps de jeu arrivé chez Steam", "El tiempo de juego llegó a Steam", "Tempo di gioco arrivato a Steam", "O tempo de jogo chegou à Steam",
        "Speeltijd is bij Steam aangekomen", "Czas gry dotarł do Steam", "Время игры дошло до Steam", "Час гри дійшов до Steam", "Oyun süresi Steam'e ulaştı", "プレイ時間は Steam に届きました", "游戏时间已送达 Steam",
        "遊戲時間已送達 Steam", "플레이 시간이 Steam에 도착했습니다", "وصل وقت اللعب إلى Steam", "खेल समय Steam तक पहुँचा"),
    "net_li_time_wait": (
        "Playtime Steam has not reported yet, games: {count}", "Spielzeit, die Steam noch nicht gemeldet hat, Spiele: {count}", "Temps de jeu pas encore confirmé par Steam, jeux : {count}",
        "Tiempo que Steam aún no ha confirmado, juegos: {count}", "Tempo non ancora confermato da Steam, giochi: {count}", "Tempo que a Steam ainda não confirmou, jogos: {count}",
        "Speeltijd die Steam nog niet meldde, spellen: {count}", "Czas gry jeszcze niepotwierdzony przez Steam, gry: {count}", "Время, о котором Steam ещё не сообщил, игр: {count}",
        "Час, про який Steam ще не повідомив, ігор: {count}", "Steam'in henüz bildirmediği süre, oyun: {count}", "Steam がまだ反映していないゲーム：{count}", "Steam 尚未更新时间的游戏：{count}", "Steam 尚未更新時間的遊戲：{count}",
        "Steam이 아직 반영하지 않은 게임: {count}", "وقت لم يؤكده Steam بعد، الألعاب: {count}", "जिनका समय Steam ने अभी नहीं बताया, गेम: {count}"),
    "net_li_time_missing": (
        "Playtime that did not arrive, minutes: {minutes}", "Spielzeit, die nicht angekommen ist, Minuten: {minutes}", "Temps de jeu non arrivé, minutes : {minutes}", "Tiempo de juego que no llegó, minutos: {minutes}",
        "Tempo di gioco non arrivato, minuti: {minutes}", "Tempo de jogo que não chegou, minutos: {minutes}", "Speeltijd die niet aankwam, minuten: {minutes}", "Czas gry, który nie dotarł, minuty: {minutes}",
        "Время игры, которое не дошло, минут: {minutes}", "Час гри, що не дійшов, хвилин: {minutes}", "Ulaşmayan oyun süresi, dakika: {minutes}", "届かなかったプレイ時間（分）：{minutes}", "未送达的游戏时间（分钟）：{minutes}",
        "未送達的遊戲時間（分鐘）：{minutes}", "도착하지 않은 플레이 시간(분): {minutes}", "وقت لعب لم يصل، بالدقائق: {minutes}", "नहीं पहुँचा खेल समय, मिनट: {minutes}"),
    "net_li_time_unsure": (
        "Playtime that cannot be checked, games: {count}", "Spielzeit nicht nachprüfbar, Spiele: {count}", "Temps de jeu non vérifiable, jeux : {count}", "Tiempo de juego sin poder comprobar, juegos: {count}",
        "Tempo di gioco non verificabile, giochi: {count}", "Tempo de jogo impossível de verificar, jogos: {count}", "Speeltijd niet te controleren, spellen: {count}", "Czas gry nie do sprawdzenia, gry: {count}",
        "Время игры не проверить, игр: {count}", "Час гри не перевірити, ігор: {count}", "Denetlenemeyen oyun süresi, oyun: {count}", "プレイ時間を確認できないゲーム：{count}", "无法核对时间的游戏：{count}", "無法核對時間的遊戲：{count}",
        "플레이 시간을 확인할 수 없는 게임: {count}", "وقت لعب لا يمكن التحقق منه، الألعاب: {count}", "जिनका समय जाँचा नहीं जा सकता, गेम: {count}"),
    "net_li_time_short": (
        "Too short to measure the playtime", "Zu kurz, um die Spielzeit nachzumessen", "Trop court pour mesurer le temps de jeu", "Demasiado corto para medir el tiempo de juego", "Troppo breve per misurare il tempo di gioco",
        "Curto demais para medir o tempo de jogo", "Te kort om de speeltijd na te meten", "Za krótko, by zmierzyć czas gry", "Слишком коротко, чтобы измерить время игры", "Надто коротко, щоб виміряти час гри",
        "Oyun süresini ölçmek için çok kısa", "短すぎてプレイ時間は測れません", "时间太短，无法测量游戏时间", "時間太短，無法測量遊戲時間", "너무 짧아 플레이 시간을 잴 수 없습니다", "أقصر من أن يُقاس وقت اللعب", "खेल समय मापने के लिए बहुत कम"),
    "net_li_time_nokey": (
        "Playtime not checked: no Steam Web API key", "Spielzeit nicht geprüft: kein Steam-Web-API-Schlüssel", "Temps de jeu non vérifié : pas de clé Steam Web API", "Tiempo de juego sin comprobar: falta la clave de Steam Web API",
        "Tempo di gioco non controllato: manca la chiave Steam Web API", "Tempo de jogo não verificado: falta a chave da Steam Web API", "Speeltijd niet gecontroleerd: geen Steam Web API-sleutel",
        "Czas gry niesprawdzony: brak klucza Steam Web API", "Время игры не проверено: нет ключа Steam Web API", "Час гри не перевірено: немає ключа Steam Web API", "Oyun süresi denetlenmedi: Steam Web API anahtarı yok",
        "プレイ時間は未確認：Steam Web API キーがありません", "未核对游戏时间：没有 Steam Web API 密钥", "未核對遊戲時間：沒有 Steam Web API 金鑰", "플레이 시간 미확인: Steam Web API 키 없음",
        "لم يُتحقق من وقت اللعب: لا مفتاح Steam Web API", "खेल समय नहीं जाँचा: Steam Web API कुंजी नहीं है"),
    "net_li_ach_ok": (
        "Achievements that arrived: {count}", "Achievements angekommen: {count}", "Succès arrivés : {count}", "Logros que llegaron: {count}", "Achievement arrivati: {count}", "Conquistas que chegaram: {count}",
        "Prestaties aangekomen: {count}", "Osiągnięcia, które dotarły: {count}", "Достижений дошло: {count}", "Досягнень дійшло: {count}", "Ulaşan başarım: {count}", "届いた実績：{count}", "已送达的成就：{count}",
        "已送達的成就：{count}", "도착한 도전 과제: {count}", "الإنجازات التي وصلت: {count}", "पहुँची उपलब्धियाँ: {count}"),
    "net_li_ach_wait": (
        "Achievements still on their way: {count}", "Achievements noch unterwegs: {count}", "Succès encore en route : {count}", "Logros aún en camino: {count}", "Achievement ancora in viaggio: {count}",
        "Conquistas ainda a caminho: {count}", "Prestaties nog onderweg: {count}", "Osiągnięcia w drodze: {count}", "Достижений ещё в пути: {count}", "Досягнень ще в дорозі: {count}", "Yoldaki başarım: {count}",
        "まだ届いていない実績：{count}", "仍在途中的成就：{count}", "仍在途中的成就：{count}", "아직 도착 중인 도전 과제: {count}", "إنجازات في الطريق: {count}", "रास्ते में उपलब्धियाँ: {count}"),
    "net_li_ach_missing": (
        "Achievements that did not arrive: {count}", "Achievements nicht angekommen: {count}", "Succès non arrivés : {count}", "Logros que no llegaron: {count}", "Achievement non arrivati: {count}",
        "Conquistas que não chegaram: {count}", "Prestaties niet aangekomen: {count}", "Osiągnięcia, które nie dotarły: {count}", "Достижений не дошло: {count}", "Досягнень не дійшло: {count}", "Ulaşmayan başarım: {count}",
        "届かなかった実績：{count}", "未送达的成就：{count}", "未送達的成就：{count}", "도착하지 않은 도전 과제: {count}", "إنجازات لم تصل: {count}", "नहीं पहुँची उपलब्धियाँ: {count}"),
    "net_li_ach_unsure": (
        "Achievements that cannot be checked: {count}", "Achievements nicht nachprüfbar: {count}", "Succès non vérifiables : {count}", "Logros sin poder comprobar: {count}", "Achievement non verificabili: {count}",
        "Conquistas impossíveis de verificar: {count}", "Prestaties niet te controleren: {count}", "Osiągnięcia nie do sprawdzenia: {count}", "Достижений не проверить: {count}", "Досягнень не перевірити: {count}",
        "Denetlenemeyen başarım: {count}", "確認できない実績：{count}", "无法核对的成就：{count}", "無法核對的成就：{count}", "확인할 수 없는 도전 과제: {count}", "إنجازات لا يمكن التحقق منها: {count}", "जाँची न जा सकी उपलब्धियाँ: {count}"),
    "net_li_catch_up": (
        "The app catches up on what is missing", "Was fehlt, holt die App nach", "L'application rattrape ce qui manque", "La aplicación recupera lo que falta", "L'app recupera ciò che manca", "O aplicativo recupera o que falta",
        "De app haalt in wat ontbreekt", "Aplikacja nadrabia braki", "Приложение навёрстывает недостающее", "Застосунок надолужує відсутнє", "Uygulama eksikleri telafi ediyor", "足りない分はアプリが取り戻します", "应用会补上缺少的部分",
        "應用程式會補上缺少的部分", "빠진 부분은 앱이 채웁니다", "يعوّض التطبيق ما ينقص", "जो छूटा उसे ऐप पूरा करता है"),
    "net_li_free": (
        "Free Packages waited and carries on", "Free Packages hat gewartet und macht weiter", "Free Packages a attendu et continue", "Free Packages esperó y continúa", "Free Packages ha aspettato e continua",
        "O Free Packages esperou e continua", "Free Packages wachtte en gaat verder", "Free Packages czekał i działa dalej", "Free Packages подождал и продолжает", "Free Packages зачекав і продовжує",
        "Free Packages bekledi, devam ediyor", "Free Packages は待機後に再開しました", "Free Packages 已等待并继续", "Free Packages 已等待並繼續", "Free Packages가 기다렸다가 계속합니다", "انتظر Free Packages ثم تابع",
        "Free Packages रुका और अब जारी है"),
    "net_close": (
        "All right", "Alles klar", "D'accord", "Entendido", "Va bene", "Entendi", "Oké", "W porządku", "Понятно", "Зрозуміло", "Tamam", "了解", "知道了", "知道了", "확인", "حسنًا", "ठीक है"),
    "net_checking": (
        "The PC was offline. Comparing with Steam …", "Der PC war offline. Vergleich mit Steam läuft …", "Le PC était hors ligne. Comparaison avec Steam…", "El PC estuvo sin conexión. Comparando con Steam…",
        "Il PC era offline. Confronto con Steam…", "O PC ficou offline. Comparando com a Steam…", "De pc was offline. Vergelijken met Steam…", "Komputer był offline. Porównywanie ze Steam…",
        "ПК был не в сети. Сверка со Steam…", "ПК був не в мережі. Звірка зі Steam…", "Bilgisayar çevrimdışıydı. Steam ile karşılaştırılıyor…", "PC はオフラインでした。Steam と照合中…", "电脑断过网，正在与 Steam 核对…",
        "電腦斷過網，正在與 Steam 核對…", "PC가 오프라인이었습니다. Steam과 비교 중…", "كان الحاسوب دون اتصال. تجري المقارنة مع Steam…", "पीसी ऑफ़लाइन था। Steam से मिलान जारी…"),
    **_HISTORY_ROWS,        # v5.2.3
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}

# What the phone apps show; the slots {…} become %s, there is never more than one.
PHONE = ("net_state_offline", "net_good", "net_good_sub", "net_partly", "net_partly_sub", "net_unsure", "net_unsure_sub", "net_off_for",
         "net_li_games", "net_li_time_ok", "net_li_time_wait", "net_li_time_missing", "net_li_time_unsure", "net_li_time_short",
         "net_li_time_nokey", "net_li_ach_ok", "net_li_ach_wait", "net_li_ach_missing", "net_li_ach_unsure", "net_li_catch_up",
         "net_li_free", "net_close", "net_checking", "net_title",
         *_HISTORY_PHONE)
