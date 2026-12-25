"""Texts of the start in stages (v4.4.7), all 17 languages."""
from __future__ import annotations

from .i18n_family import LANGS

_ROWS = {
    "sto_title": (
        "When the program starts:", "Beim Programmstart:", "Au démarrage du programme :", "Al iniciar el programa:",
        "All'avvio del programma:", "Ao iniciar o programa:", "Bij het starten van het programma:",
        "Przy starcie programu:", "При запуске программы:", "Під час запуску програми:", "Program başlarken:",
        "プログラムの起動時：", "程序启动时：", "程式啟動時：", "프로그램 시작 시:", "عند بدء البرنامج:", "प्रोग्राम शुरू होने पर:",
    ),
    "sto_staged": (
        "One after the other: window and overview first (recommended)",
        "Nacheinander: erst Fenster und Übersicht (empfohlen)",
        "L'un après l'autre : d'abord fenêtre et aperçu (recommandé)",
        "Uno tras otro: primero ventana y resumen (recomendado)",
        "Uno dopo l'altro: prima finestra e panoramica (consigliato)",
        "Um após o outro: primeiro janela e visão geral (recomendado)",
        "Na elkaar: eerst venster en overzicht (aanbevolen)",
        "Po kolei: najpierw okno i przegląd (zalecane)",
        "По очереди: сначала окно и обзор (рекомендуется)",
        "По черзі: спершу вікно й огляд (рекомендовано)",
        "Sırayla: önce pencere ve genel bakış (önerilir)",
        "順番に：まずウィンドウと概要（推奨）",
        "依次加载：先窗口和概览（推荐）",
        "依序載入：先視窗和總覽（建議）",
        "차례대로: 창과 개요 먼저(권장)",
        "بالتتابع: النافذة والنظرة العامة أولاً (موصى به)",
        "एक के बाद एक: पहले विंडो और अवलोकन (अनुशंसित)",
    ),
    "sto_together": (
        "Everything at once", "Alles auf einmal", "Tout en même temps", "Todo a la vez", "Tutto insieme",
        "Tudo de uma vez", "Alles tegelijk", "Wszystko naraz", "Всё сразу", "Усе одразу", "Hepsi birden",
        "すべて同時に", "全部同时加载", "全部同時載入", "모두 한꺼번에", "كل شيء دفعة واحدة", "सब कुछ एक साथ",
    ),
    "sto_hint": (
        "Running games and the overview come first. The Steam sign-in, the Steam catalog and the profile check "
        "follow one by one, so the window does not stutter. Applies from the next start.",
        "Laufende Spiele und die Übersicht kommen zuerst. Steam-Anmeldung, Steam-Katalog und Profil-Prüfung folgen "
        "einzeln danach, damit das Fenster nicht ruckelt. Gilt ab dem nächsten Start.",
        "Les jeux en cours et l'aperçu passent d'abord. La connexion Steam, le catalogue Steam et la vérification du "
        "profil suivent un par un, pour que la fenêtre ne saccade pas. Valable au prochain démarrage.",
        "Primero van los juegos en marcha y el resumen. El inicio de sesión de Steam, el catálogo de Steam y la "
        "comprobación del perfil siguen uno a uno para que la ventana no dé tirones. Se aplica en el próximo inicio.",
        "Prima vengono i giochi in corso e la panoramica. Accesso a Steam, catalogo di Steam e controllo del profilo "
        "seguono uno alla volta, così la finestra non va a scatti. Vale dal prossimo avvio.",
        "Primeiro vêm os jogos em execução e a visão geral. O login da Steam, o catálogo da Steam e a verificação do "
        "perfil seguem um a um, para a janela não travar. Vale a partir do próximo início.",
        "Lopende spellen en het overzicht komen eerst. De Steam-aanmelding, de Steam-catalogus en de profielcontrole "
        "volgen één voor één, zodat het venster niet hapert. Geldt vanaf de volgende start.",
        "Najpierw uruchomione gry i przegląd. Logowanie do Steam, katalog Steam i sprawdzanie profilu następują "
        "pojedynczo, żeby okno się nie zacinało. Działa od następnego uruchomienia.",
        "Сначала запущенные игры и обзор. Вход в Steam, каталог Steam и проверка профиля идут потом по одному, "
        "чтобы окно не подтормаживало. Действует со следующего запуска.",
        "Спершу запущені ігри й огляд. Вхід у Steam, каталог Steam і перевірка профілю йдуть потім по одному, "
        "щоб вікно не гальмувало. Діє з наступного запуску.",
        "Önce çalışan oyunlar ve genel bakış gelir. Steam girişi, Steam kataloğu ve profil denetimi, pencere "
        "takılmasın diye tek tek ardından gelir. Bir sonraki başlatmadan itibaren geçerlidir.",
        "実行中のゲームと概要が先です。Steam へのサインイン、Steam カタログ、プロフィール確認はその後に一つずつ行うので、"
        "ウィンドウがカクつきません。次回の起動から有効です。",
        "先处理正在运行的游戏和概览。Steam 登录、Steam 目录和个人资料检查随后逐个进行，窗口不会卡顿。下次启动时生效。",
        "先處理執行中的遊戲和總覽。Steam 登入、Steam 目錄和個人檔案檢查隨後逐一進行，視窗不會卡頓。下次啟動時生效。",
        "실행 중인 게임과 개요가 먼저입니다. Steam 로그인, Steam 카탈로그, 프로필 확인은 그 뒤에 하나씩 진행되어 창이 "
        "버벅이지 않습니다. 다음 시작부터 적용됩니다.",
        "الألعاب الجارية والنظرة العامة أولاً. ثم يأتي تسجيل الدخول إلى Steam وكتالوج Steam وفحص الملف الشخصي واحداً تلو "
        "الآخر حتى لا تتقطع النافذة. يسري من التشغيل التالي.",
        "चल रहे गेम और अवलोकन पहले आते हैं। Steam साइन-इन, Steam कैटलॉग और प्रोफ़ाइल जाँच उसके बाद एक-एक करके होती हैं, "
        "ताकि विंडो अटके नहीं। अगली शुरुआत से लागू।",
    ),
    "sto_wait": (
        "Seconds to wait after the overview is there", "Sekunden Wartezeit, wenn die Übersicht steht",
        "Secondes d'attente une fois l'aperçu affiché", "Segundos de espera cuando ya está el resumen",
        "Secondi di attesa dopo la panoramica", "Segundos de espera depois da visão geral",
        "Seconden wachten zodra het overzicht er is", "Sekundy czekania po wyświetleniu przeglądu",
        "Секунд ожидания после появления обзора", "Секунд очікування після появи огляду",
        "Genel bakış geldikten sonra beklenecek saniye", "概要の表示後に待つ秒数", "概览显示后等待的秒数",
        "總覽顯示後等待的秒數", "개요가 표시된 뒤 기다릴 초", "ثواني الانتظار بعد ظهور النظرة العامة",
        "अवलोकन आने के बाद प्रतीक्षा (सेकंड)",
    ),
    "sto_pause": (
        "Seconds between two parts", "Sekunden Pause zwischen zwei Teilen", "Secondes entre deux parties",
        "Segundos entre dos partes", "Secondi tra due parti", "Segundos entre duas partes",
        "Seconden tussen twee onderdelen", "Sekundy między dwiema częściami", "Секунд между двумя частями",
        "Секунд між двома частинами", "İki bölüm arasındaki saniye", "次の処理までの間隔（秒）", "两部分之间的秒数",
        "兩個部分之間的秒數", "두 단계 사이의 초", "الثواني بين جزأين", "दो हिस्सों के बीच सेकंड",
    ),
    "sto_limit": (
        "Go on without the overview after (seconds)", "Spätestens weiter, auch ohne Übersicht, nach (Sekunden)",
        "Continuer sans l'aperçu après (secondes)", "Seguir sin el resumen después de (segundos)",
        "Continua senza la panoramica dopo (secondi)", "Continuar sem a visão geral após (segundos)",
        "Zonder overzicht doorgaan na (seconden)", "Kontynuuj bez przeglądu po (sekundy)",
        "Продолжить без обзора через (секунд)", "Продовжити без огляду через (секунд)",
        "Genel bakış olmadan devam etme süresi (saniye)", "概要がなくても続行するまで（秒）", "没有概览也继续（秒后）",
        "沒有總覽也繼續（秒後）", "개요 없이도 계속하기까지(초)", "المتابعة بدون النظرة العامة بعد (ثوانٍ)",
        "अवलोकन के बिना भी आगे बढ़ें (सेकंड बाद)",
    ),
    # v4.9.4: the pages behind the overview
    "stp_title": (
        "Pages behind the overview:",
        "Seiten hinter der Übersicht:",
        "Pages derrière l'aperçu :",
        "Páginas detrás del resumen:",
        "Pagine dietro la panoramica:",
        "Páginas por trás da visão geral:",
        "Pagina's achter het overzicht:",
        "Strony poza przeglądem:",
        "Страницы помимо обзора:",
        "Сторінки поза оглядом:",
        "Genel bakışın ardındaki sayfalar:",
        "概要以外のページ：",
        "概览之外的页面：",
        "總覽以外的頁面：",
        "개요 뒤의 페이지:",
        "الصفحات خلف النظرة العامة:",
        "अवलोकन के पीछे के पेज:",
    ),
    "stp_quiet": (
        "Build them in a quiet moment after the start (recommended)",
        "In einem ruhigen Moment nach dem Start bauen (empfohlen)",
        "Les préparer dans un moment calme après le démarrage (recommandé)",
        "Prepararlas en un momento tranquilo tras el inicio (recomendado)",
        "Prepararle in un momento tranquillo dopo l'avvio (consigliato)",
        "Prepará-las num momento calmo após o início (recomendado)",
        "Opbouwen op een rustig moment na de start (aanbevolen)",
        "Buduj w spokojnej chwili po starcie (zalecane)",
        "Готовить в спокойный момент после запуска (рекомендуется)",
        "Готувати в спокійну мить після запуску (рекомендовано)",
        "Başlangıçtan sonra sakin bir anda hazırla (önerilir)",
        "起動後の手が空いたときに準備（推奨）",
        "启动后在空闲时准备（推荐）",
        "啟動後在空閒時準備（建議）",
        "시작 후 한가할 때 준비(권장)",
        "تجهيزها في لحظة هادئة بعد البدء (موصى به)",
        "शुरू होने के बाद शांत पल में बनाएँ (अनुशंसित)",
    ),
    "stp_needed": (
        "Only when I open them (saves memory)",
        "Erst wenn ich sie öffne (spart Arbeitsspeicher)",
        "Seulement quand je les ouvre (économise la mémoire)",
        "Solo cuando las abro (ahorra memoria)",
        "Solo quando le apro (risparmia memoria)",
        "Só quando eu as abrir (poupa memória)",
        "Pas als ik ze open (bespaart geheugen)",
        "Dopiero gdy je otworzę (oszczędza pamięć)",
        "Только когда я их открою (экономит память)",
        "Лише коли я їх відкрию (заощаджує пам'ять)",
        "Yalnızca ben açınca (bellek tasarrufu)",
        "開いたときだけ（メモリを節約）",
        "仅在我打开时（节省内存）",
        "僅在我開啟時（節省記憶體）",
        "열 때만(메모리 절약)",
        "فقط عندما أفتحها (يوفر الذاكرة)",
        "केवल जब मैं उन्हें खोलूँ (मेमोरी बचती है)",
    ),
    "stp_together": (
        "All of them before the window appears",
        "Alle, bevor das Fenster erscheint",
        "Toutes avant l'apparition de la fenêtre",
        "Todas antes de que aparezca la ventana",
        "Tutte prima che appaia la finestra",
        "Todas antes de a janela aparecer",
        "Allemaal voordat het venster verschijnt",
        "Wszystkie, zanim pojawi się okno",
        "Все до появления окна",
        "Усі до появи вікна",
        "Hepsi pencere görünmeden önce",
        "ウィンドウの表示前にすべて",
        "在窗口出现之前全部准备",
        "在視窗出現之前全部準備",
        "창이 나타나기 전에 모두",
        "كلها قبل ظهور النافذة",
        "विंडो दिखने से पहले सभी",
    ),
    "stp_hint": (
        "The window opens as soon as the overview is ready. A page that you click is built at once, whatever "
        "is chosen here. Applies from the next start.",
        "Das Fenster geht auf, sobald die Übersicht steht. Eine angeklickte Seite wird immer sofort gebaut, "
        "egal was hier steht. Gilt ab dem nächsten Start.",
        "La fenêtre s'ouvre dès que l'aperçu est prêt. Une page sur laquelle vous cliquez est toujours "
        "préparée aussitôt. Valable au prochain démarrage.",
        "La ventana se abre en cuanto está listo el resumen. Una página en la que haces clic siempre se "
        "prepara al momento. Se aplica en el próximo inicio.",
        "La finestra si apre appena la panoramica è pronta. Una pagina su cui fai clic viene sempre preparata "
        "subito. Vale dal prossimo avvio.",
        "A janela abre assim que a visão geral está pronta. Uma página em que clicas é sempre preparada de "
        "imediato. Vale a partir do próximo início.",
        "Het venster opent zodra het overzicht klaar is. Een pagina waarop je klikt, wordt altijd meteen "
        "opgebouwd. Geldt vanaf de volgende start.",
        "Okno otwiera się, gdy tylko przegląd jest gotowy. Kliknięta strona jest zawsze budowana od razu. "
        "Działa od następnego uruchomienia.",
        "Окно открывается, как только готов обзор. Страница, на которую вы нажали, всегда готовится сразу. "
        "Действует со следующего запуска.",
        "Вікно відкривається, щойно готовий огляд. Сторінка, яку ви натиснули, завжди готується одразу. Діє з "
        "наступного запуску.",
        "Pencere, genel bakış hazır olur olmaz açılır. Tıkladığınız sayfa her zaman hemen hazırlanır. Bir "
        "sonraki başlatmadan itibaren geçerlidir.",
        "概要の準備ができるとすぐにウィンドウが開きます。クリックしたページは常にすぐ準備されます。次回の起動から有効です。",
        "概览准备好后窗口立即打开。你点击的页面总会立刻准备。下次启动时生效。",
        "總覽準備好後視窗立即開啟。你點選的頁面總會立刻準備。下次啟動時生效。",
        "개요가 준비되면 바로 창이 열립니다. 클릭한 페이지는 항상 즉시 준비됩니다. 다음 시작부터 적용됩니다.",
        "تُفتح النافذة فور جاهزية النظرة العامة. الصفحة التي تنقر عليها تُجهَّز دائماً على الفور. يسري من "
        "البدء التالي.",
        "अवलोकन तैयार होते ही विंडो खुलती है। जिस पेज पर आप क्लिक करते हैं, वह हमेशा तुरंत बनता है। अगली "
        "शुरुआत से लागू।",
    ),
    "stp_seconds": (
        "Mouse must rest this long before the next page (seconds)",
        "So lange muss die Maus ruhen, bevor die nächste Seite kommt (Sekunden)",
        "Repos de la souris avant la page suivante (secondes)",
        "Reposo del ratón antes de la página siguiente (segundos)",
        "Riposo del mouse prima della pagina successiva (secondi)",
        "Repouso do rato antes da página seguinte (segundos)",
        "Rust van de muis vóór de volgende pagina (seconden)",
        "Spoczynek myszy przed następną stroną (sekundy)",
        "Покой мыши перед следующей страницей (секунд)",
        "Спокій миші перед наступною сторінкою (секунд)",
        "Sonraki sayfadan önce farenin durma süresi (saniye)",
        "次のページまでのマウス静止時間（秒）",
        "准备下一页前鼠标需静止（秒）",
        "準備下一頁前滑鼠需靜止（秒）",
        "다음 페이지 전 마우스 정지 시간(초)",
        "سكون الفأرة قبل الصفحة التالية (ثوانٍ)",
        "अगले पेज से पहले माउस का विराम (सेकंड)",
    ),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
