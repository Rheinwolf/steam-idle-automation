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
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
