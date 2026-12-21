"""Texts of the "Unlock pace" settings (v3.9.7) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. ``flutter_preview/lib/core/unlock_pacing_texts.dart``
and the l10n tables of the Flutter app use the same wording (German text = key).
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "pace_group": (
        "Unlock pace (like a playthrough)", "Freischalt-Tempo (wie durchgespielt)", "Rythme de déblocage (comme une vraie partie)",
        "Ritmo de desbloqueo (como una partida)", "Ritmo di sblocco (come una partita)", "Ritmo de desbloqueio (como uma jogatina)",
        "Ontgrendeltempo (als een speelbeurt)", "Tempo odblokowywania (jak przy graniu)", "Темп открытия (как при прохождении)",
        "Темп відкриття (як під час проходження)", "Açma temposu (gerçek oynanış gibi)", "解除ペース（プレイの流れに沿って）",
        "解锁节奏（如同通关过程）", "解鎖節奏（如同破關過程）", "해제 속도 (실제 플레이처럼)", "وتيرة الفتح (كأنك تلعب اللعبة)", "अनलॉक की गति (असली खेल जैसी)"),
    "pace_intro": (
        "For the Achievements mode: order and pauses follow a real playthrough instead of a fixed number of seconds. Each game stays open for its whole time and keeps its slot. Meant for single-player achievements on your own account; the exclusion list (multiplayer and anti-cheat games) still applies.",
        "Für den Achievements-Modus: Reihenfolge und Pausen folgen einem echten Durchspielen statt einer festen Sekundenzahl. Jedes Spiel bleibt die ganze Zeit offen und belegt seinen Platz. Gedacht für Einzelspieler-Achievements auf deinem eigenen Konto; die Ausschlussliste (Multiplayer- und Anti-Cheat-Spiele) gilt weiterhin.",
        "Pour le mode Succès : l'ordre et les pauses suivent une vraie partie au lieu d'un nombre fixe de secondes. Chaque jeu reste ouvert tout ce temps et occupe sa place. Prévu pour les succès solo de ton propre compte ; la liste d'exclusion (jeux multijoueur et anti-triche) reste valable.",
        "Para el modo Logros: el orden y las pausas siguen una partida real en vez de un número fijo de segundos. Cada juego queda abierto todo ese tiempo y ocupa su plaza. Pensado para logros de un jugador en tu propia cuenta; la lista de exclusión (juegos multijugador y con antitrampas) sigue vigente.",
        "Per la modalità Achievement: ordine e pause seguono una vera partita invece di un numero fisso di secondi. Ogni gioco resta aperto per tutto il tempo e occupa il suo posto. Pensato per achievement in single player sul tuo account; la lista di esclusione (giochi multiplayer e con anti-cheat) resta valida.",
        "Para o modo Conquistas: a ordem e as pausas seguem uma jogatina real em vez de um número fixo de segundos. Cada jogo fica aberto o tempo todo e ocupa sua vaga. Feito para conquistas de um jogador na sua própria conta; a lista de exclusão (jogos multijogador e com anti-cheat) continua valendo.",
        "Voor de Achievements-modus: volgorde en pauzes volgen een echte speelbeurt in plaats van een vast aantal seconden. Elk spel blijft al die tijd open en houdt zijn plek bezet. Bedoeld voor singleplayer-achievements op je eigen account; de uitsluitlijst (multiplayer- en anti-cheatspellen) blijft gelden.",
        "Dla trybu Osiągnięcia: kolejność i przerwy odpowiadają prawdziwemu przejściu gry zamiast stałej liczby sekund. Każda gra pozostaje cały czas otwarta i zajmuje swoje miejsce. Przeznaczone dla osiągnięć jednoosobowych na własnym koncie; lista wykluczeń (gry wieloosobowe i z anti-cheatem) nadal obowiązuje.",
        "Для режима достижений: порядок и паузы следуют настоящему прохождению, а не фиксированному числу секунд. Каждая игра всё это время остаётся открытой и занимает своё место. Предназначено для одиночных достижений на вашем аккаунте; список исключений (сетевые игры и игры с античитом) продолжает действовать.",
        "Для режиму досягнень: порядок і паузи відповідають справжньому проходженню, а не сталій кількості секунд. Кожна гра весь цей час відкрита й займає своє місце. Призначено для одиночних досягнень на вашому акаунті; список винятків (мережеві ігри та ігри з античитом) і далі діє.",
        "Başarımlar modu için: sıra ve aralar sabit bir saniye sayısı yerine gerçek bir oynanışı izler. Her oyun bu süre boyunca açık kalır ve yerini tutar. Kendi hesabındaki tek oyunculu başarımlar içindir; hariç tutma listesi (çok oyunculu ve hile korumalı oyunlar) geçerliliğini korur.",
        "実績モード用：固定の秒数ではなく、実際のプレイに沿った順番と間隔で解除します。各ゲームはその間ずっと起動したままで、枠を1つ使います。自分のアカウントのシングルプレイ実績向けです。除外リスト（マルチプレイやアンチチートのゲーム）は引き続き有効です。",
        "用于成就模式：顺序和间隔遵循真实通关过程，而不是固定秒数。每个游戏会全程保持运行并占用一个位置。适用于你自己账户的单人成就；排除列表（多人和反作弊游戏）仍然有效。",
        "用於成就模式：順序和間隔依照真實破關過程，而不是固定秒數。每個遊戲會全程保持執行並佔用一個位置。適用於你自己帳戶的單人成就；排除清單（多人和反作弊遊戲）仍然有效。",
        "도전 과제 모드용: 고정된 초 대신 실제 플레이의 순서와 간격을 따릅니다. 각 게임은 그동안 계속 실행되어 자리를 차지합니다. 본인 계정의 싱글 플레이 도전 과제용이며, 제외 목록(멀티플레이 및 안티치트 게임)은 계속 적용됩니다.",
        "لوضع الإنجازات: يتبع الترتيب والفواصل لعبًا حقيقيًا بدل عدد ثابت من الثواني. تبقى كل لعبة مفتوحة طوال الوقت وتشغل مكانها. مخصص لإنجازات اللعب الفردي على حسابك؛ وتبقى قائمة الاستثناء (الألعاب الجماعية وألعاب مكافحة الغش) سارية.",
        "उपलब्धि मोड के लिए: क्रम और विराम तय सेकंड के बजाय असली खेल के अनुसार चलते हैं। हर गेम पूरे समय खुला रहता है और अपनी जगह घेरता है। यह आपके अपने खाते की सिंगल-प्लेयर उपलब्धियों के लिए है; अपवर्जन सूची (मल्टीप्लेयर और एंटी-चीट गेम) लागू रहती है।"),
    "pace_mode": (
        "Order and pauses:", "Reihenfolge und Pausen:", "Ordre et pauses :", "Orden y pausas:", "Ordine e pause:", "Ordem e pausas:",
        "Volgorde en pauzes:", "Kolejność i przerwy:", "Порядок и паузы:", "Порядок і паузи:", "Sıra ve aralar:", "順番と間隔：",
        "顺序和间隔：", "順序和間隔：", "순서와 간격:", "الترتيب والفواصل:", "क्रम और विराम:"),
    "pace_mode_manual": (
        "Manual (own pause in seconds)", "Manuell (eigene Pause in Sekunden)", "Manuel (pause en secondes)", "Manual (pausa propia en segundos)",
        "Manuale (pausa in secondi)", "Manual (pausa própria em segundos)", "Handmatig (eigen pauze in seconden)", "Ręcznie (własna przerwa w sekundach)",
        "Вручную (своя пауза в секундах)", "Вручну (власна пауза в секундах)", "Elle (saniye olarak kendi aran)", "手動（秒数を自分で指定）",
        "手动（自定义秒数）", "手動（自訂秒數）", "수동 (직접 정한 초)", "يدوي (فاصل بالثواني)", "मैनुअल (सेकंड में अपना विराम)"),
    "pace_mode_global": (
        "From the worldwide unlock rates", "Aus den weltweiten Freischalt-Quoten", "D'après les taux de déblocage mondiaux", "Según los porcentajes mundiales de desbloqueo",
        "Dalle percentuali di sblocco mondiali", "Pelas taxas mundiais de desbloqueio", "Op basis van de wereldwijde ontgrendelpercentages", "Według światowych wskaźników odblokowania",
        "По мировому проценту получения", "За світовим відсотком отримання", "Dünya geneli açılma oranlarına göre", "世界の解除率から",
        "根据全球解锁率", "依全球解鎖率", "전 세계 해제율 기준", "حسب نسب الفتح العالمية", "विश्वव्यापी अनलॉक दरों से"),
    "pace_mode_friend": (
        "Like a friend's public profile", "Wie im öffentlichen Profil eines Freundes", "Comme le profil public d'un ami", "Como el perfil público de un amigo",
        "Come il profilo pubblico di un amico", "Como o perfil público de um amigo", "Zoals het openbare profiel van een vriend", "Jak w publicznym profilu znajomego",
        "Как в открытом профиле друга", "Як у відкритому профілі друга", "Bir arkadaşın herkese açık profili gibi", "フレンドの公開プロフィールと同じように",
        "参照好友的公开个人资料", "參照好友的公開個人檔案", "친구의 공개 프로필처럼", "مثل ملف عام لصديق", "किसी मित्र की सार्वजनिक प्रोफ़ाइल जैसा"),
    "pace_basis": (
        "Time is set as:", "Zeit angeben als:", "Durée définie en :", "Tiempo indicado como:", "Tempo indicato come:", "Tempo definido como:",
        "Tijd opgeven als:", "Czas podawany jako:", "Время задаётся как:", "Час задається як:", "Süre şu şekilde verilir:", "時間の指定方法：",
        "时间设定方式：", "時間設定方式：", "시간 지정 방식:", "يُحدَّد الوقت كـ:", "समय इस रूप में:"),
    "pace_basis_game": (
        "hours per game", "Stunden pro Spiel", "heures par jeu", "horas por juego", "ore per gioco", "horas por jogo", "uren per spel", "godziny na grę",
        "часы на игру", "години на гру", "oyun başına saat", "ゲームごとの時間数", "每个游戏的小时数", "每個遊戲的小時數", "게임당 시간", "ساعات لكل لعبة", "प्रति गेम घंटे"),
    "pace_basis_achievement": (
        "average minutes per achievement", "Durchschnittsminuten pro Achievement", "minutes moyennes par succès", "minutos de media por logro",
        "minuti medi per achievement", "minutos médios por conquista", "gemiddelde minuten per achievement", "średnio minut na osiągnięcie",
        "минут на достижение в среднем", "хвилин на досягнення в середньому", "başarım başına ortalama dakika", "実績ごとの平均分数",
        "每个成就的平均分钟数", "每個成就的平均分鐘數", "도전 과제당 평균 분", "متوسط الدقائق لكل إنجاز", "प्रति उपलब्धि औसत मिनट"),
    "pace_hours": (
        "Hours for all achievements of a game", "Stunden für alle Achievements eines Spiels", "Heures pour tous les succès d'un jeu", "Horas para todos los logros de un juego",
        "Ore per tutti gli achievement di un gioco", "Horas para todas as conquistas de um jogo", "Uren voor alle achievements van een spel", "Godziny na wszystkie osiągnięcia gry",
        "Часов на все достижения игры", "Годин на всі досягнення гри", "Bir oyunun tüm başarımları için saat", "1ゲームの全実績にかける時間",
        "一个游戏全部成就的小时数", "一個遊戲全部成就的小時數", "게임의 모든 도전 과제에 걸리는 시간", "الساعات لكل إنجازات اللعبة", "एक गेम की सभी उपलब्धियों के घंटे"),
    "pace_minutes": (
        "Minutes per achievement (average)", "Minuten pro Achievement (Durchschnitt)", "Minutes par succès (moyenne)", "Minutos por logro (media)",
        "Minuti per achievement (media)", "Minutos por conquista (média)", "Minuten per achievement (gemiddeld)", "Minuty na osiągnięcie (średnio)",
        "Минут на достижение (в среднем)", "Хвилин на досягнення (у середньому)", "Başarım başına dakika (ortalama)", "実績1つあたりの分数（平均）",
        "每个成就的分钟数（平均）", "每個成就的分鐘數（平均）", "도전 과제당 분 (평균)", "الدقائق لكل إنجاز (متوسط)", "प्रति उपलब्धि मिनट (औसत)"),
    "pace_friend": (
        "Friend (SteamID64, profile link or custom name)", "Freund (SteamID64, Profil-Link oder eigener Name)", "Ami (SteamID64, lien du profil ou nom personnalisé)",
        "Amigo (SteamID64, enlace del perfil o nombre personalizado)", "Amico (SteamID64, link del profilo o nome personalizzato)", "Amigo (SteamID64, link do perfil ou nome personalizado)",
        "Vriend (SteamID64, profiellink of eigen naam)", "Znajomy (SteamID64, link do profilu lub własna nazwa)", "Друг (SteamID64, ссылка на профиль или имя в ссылке)",
        "Друг (SteamID64, посилання на профіль або ім'я в посиланні)", "Arkadaş (SteamID64, profil bağlantısı veya özel ad)", "フレンド（SteamID64、プロフィールのリンク、カスタム名）",
        "好友（SteamID64、个人资料链接或自定义名称）", "好友（SteamID64、個人檔案連結或自訂名稱）", "친구 (SteamID64, 프로필 링크 또는 사용자 지정 이름)", "الصديق (SteamID64 أو رابط الملف أو الاسم المخصص)",
        "मित्र (SteamID64, प्रोफ़ाइल लिंक या कस्टम नाम)"),
    "pace_check": (
        "Check profile", "Profil prüfen", "Vérifier le profil", "Comprobar perfil", "Verifica profilo", "Verificar perfil", "Profiel controleren", "Sprawdź profil",
        "Проверить профиль", "Перевірити профіль", "Profili denetle", "プロフィールを確認", "检查个人资料", "檢查個人檔案", "프로필 확인", "فحص الملف", "प्रोफ़ाइल जाँचें"),
    "pace_checking": (
        "Checking the profile …", "Prüfe das Profil …", "Vérification du profil …", "Comprobando el perfil …", "Verifica del profilo …", "Verificando o perfil …",
        "Profiel wordt gecontroleerd …", "Sprawdzanie profilu …", "Проверка профиля …", "Перевірка профілю …", "Profil denetleniyor …", "プロフィールを確認中 …",
        "正在检查个人资料 …", "正在檢查個人檔案 …", "프로필 확인 중 …", "جارٍ فحص الملف …", "प्रोफ़ाइल जाँची जा रही है …"),
    "pace_ok": (
        "✔ {name}: {n} games visible", "✔ {name}: {n} Spiele sichtbar", "✔ {name} : {n} jeux visibles", "✔ {name}: {n} juegos visibles", "✔ {name}: {n} giochi visibili",
        "✔ {name}: {n} jogos visíveis", "✔ {name}: {n} spellen zichtbaar", "✔ {name}: widoczne gry: {n}", "✔ {name}: видно игр: {n}", "✔ {name}: видно ігор: {n}",
        "✔ {name}: {n} oyun görünüyor", "✔ {name}：{n}本のゲームが見えます", "✔ {name}：可见 {n} 个游戏", "✔ {name}：可見 {n} 個遊戲", "✔ {name}: 게임 {n}개 표시됨",
        "✔ {name}: الألعاب الظاهرة {n}", "✔ {name}: {n} गेम दिखते हैं"),
    "pace_err_no_key": (
        "✖ This needs your Steam Web API key (Account).", "✖ Dafür wird dein Steam-Web-API-Key gebraucht (Konto).", "✖ Il faut ta clé Steam Web API (Compte).",
        "✖ Hace falta tu clave de Steam Web API (Cuenta).", "✖ Serve la tua chiave Steam Web API (Account).", "✖ É preciso a sua chave da Steam Web API (Conta).",
        "✖ Hiervoor is je Steam Web API-sleutel nodig (Account).", "✖ Potrzebny jest Twój klucz Steam Web API (Konto).", "✖ Нужен ваш ключ Steam Web API (Аккаунт).",
        "✖ Потрібен ваш ключ Steam Web API (Акаунт).", "✖ Bunun için Steam Web API anahtarın gerekir (Hesap).", "✖ Steam Web APIキーが必要です（アカウント）。",
        "✖ 需要你的 Steam Web API 密钥（账户）。", "✖ 需要你的 Steam Web API 金鑰（帳戶）。", "✖ Steam Web API 키가 필요합니다(계정).", "✖ يلزم مفتاح Steam Web API الخاص بك (الحساب).",
        "✖ इसके लिए आपकी Steam Web API कुंजी चाहिए (खाता)।"),
    "pace_err_invalid": (
        "✖ That is not a SteamID64, profile link or custom name.", "✖ Das ist keine SteamID64, kein Profil-Link und kein eigener Name.", "✖ Ce n'est ni un SteamID64, ni un lien de profil, ni un nom personnalisé.",
        "✖ No es un SteamID64, un enlace de perfil ni un nombre personalizado.", "✖ Non è uno SteamID64, un link di profilo o un nome personalizzato.", "✖ Isso não é um SteamID64, link de perfil ou nome personalizado.",
        "✖ Dat is geen SteamID64, profiellink of eigen naam.", "✖ To nie jest SteamID64, link do profilu ani własna nazwa.", "✖ Это не SteamID64, не ссылка на профиль и не имя из ссылки.",
        "✖ Це не SteamID64, не посилання на профіль і не ім'я з посилання.", "✖ Bu bir SteamID64, profil bağlantısı veya özel ad değil.", "✖ SteamID64、プロフィールのリンク、カスタム名のいずれでもありません。",
        "✖ 这不是 SteamID64、个人资料链接或自定义名称。", "✖ 這不是 SteamID64、個人檔案連結或自訂名稱。", "✖ SteamID64, 프로필 링크, 사용자 지정 이름이 아닙니다.", "✖ هذا ليس SteamID64 ولا رابط ملف ولا اسمًا مخصصًا.",
        "✖ यह SteamID64, प्रोफ़ाइल लिंक या कस्टम नाम नहीं है।"),
    "pace_err_not_found": (
        "✖ Steam knows no such profile.", "✖ Steam kennt kein solches Profil.", "✖ Steam ne connaît pas ce profil.", "✖ Steam no conoce ese perfil.", "✖ Steam non conosce questo profilo.",
        "✖ A Steam não conhece esse perfil.", "✖ Steam kent dit profiel niet.", "✖ Steam nie zna takiego profilu.", "✖ Steam не знает такого профиля.", "✖ Steam не знає такого профілю.",
        "✖ Steam böyle bir profil tanımıyor.", "✖ このプロフィールはSteamに見つかりません。", "✖ Steam 上没有这个个人资料。", "✖ Steam 上沒有這個個人檔案。", "✖ Steam에 그런 프로필이 없습니다.",
        "✖ لا يعرف Steam هذا الملف.", "✖ Steam पर ऐसी कोई प्रोफ़ाइल नहीं है।"),
    "pace_err_private": (
        "✖ The game details of this profile are not public.", "✖ Die Spieldetails dieses Profils sind nicht öffentlich.", "✖ Les détails de jeu de ce profil ne sont pas publics.",
        "✖ Los detalles de juego de este perfil no son públicos.", "✖ I dettagli di gioco di questo profilo non sono pubblici.", "✖ Os detalhes de jogo deste perfil não são públicos.",
        "✖ De speldetails van dit profiel zijn niet openbaar.", "✖ Szczegóły gier tego profilu nie są publiczne.", "✖ Информация об играх этого профиля скрыта.",
        "✖ Відомості про ігри цього профілю приховані.", "✖ Bu profilin oyun ayrıntıları herkese açık değil.", "✖ このプロフィールのゲーム詳細は公開されていません。",
        "✖ 该个人资料的游戏详情未公开。", "✖ 該個人檔案的遊戲詳細資料未公開。", "✖ 이 프로필의 게임 세부 정보가 공개되지 않았습니다.", "✖ تفاصيل الألعاب في هذا الملف ليست عامة.",
        "✖ इस प्रोफ़ाइल का गेम विवरण सार्वजनिक नहीं है।"),
    "pace_err_network": (
        "✖ Steam did not answer. Please try again later.", "✖ Steam hat nicht geantwortet. Bitte später noch einmal versuchen.", "✖ Steam n'a pas répondu. Réessaie plus tard.",
        "✖ Steam no ha respondido. Inténtalo más tarde.", "✖ Steam non ha risposto. Riprova più tardi.", "✖ A Steam não respondeu. Tente mais tarde.",
        "✖ Steam antwoordde niet. Probeer het later opnieuw.", "✖ Steam nie odpowiedział. Spróbuj później.", "✖ Steam не ответил. Попробуйте позже.", "✖ Steam не відповів. Спробуйте пізніше.",
        "✖ Steam yanıt vermedi. Lütfen daha sonra tekrar dene.", "✖ Steamから応答がありません。後でもう一度お試しください。", "✖ Steam 没有响应，请稍后再试。", "✖ Steam 沒有回應，請稍後再試。",
        "✖ Steam이 응답하지 않습니다. 나중에 다시 시도하세요.", "✖ لم يستجب Steam. حاول لاحقًا.", "✖ Steam ने उत्तर नहीं दिया। बाद में फिर कोशिश करें।"),
    "pace_speed": (
        "Speed (2 = twice as fast as the friend)", "Tempo (2 = doppelt so schnell wie der Freund)", "Vitesse (2 = deux fois plus vite que l'ami)", "Velocidad (2 = el doble de rápido que el amigo)",
        "Velocità (2 = il doppio dell'amico)", "Velocidade (2 = duas vezes mais rápido que o amigo)", "Snelheid (2 = twee keer zo snel als de vriend)", "Szybkość (2 = dwa razy szybciej niż znajomy)",
        "Скорость (2 = вдвое быстрее друга)", "Швидкість (2 = удвічі швидше за друга)", "Hız (2 = arkadaştan iki kat hızlı)", "速さ（2 = フレンドの2倍）",
        "速度（2 = 比好友快一倍）", "速度（2 = 比好友快一倍）", "속도 (2 = 친구보다 두 배 빠름)", "السرعة (2 = ضعف سرعة الصديق)", "गति (2 = मित्र से दोगुनी तेज़)"),
    "pace_advanced": (
        "Advanced", "Erweitert", "Avancé", "Avanzado", "Avanzate", "Avançado", "Geavanceerd", "Zaawansowane", "Дополнительно", "Додатково", "Gelişmiş", "詳細設定",
        "高级", "進階", "고급", "متقدم", "उन्नत"),
    "pace_even_share": (
        "Share of the time spread evenly (%)", "Anteil der Zeit, der gleichmäßig verteilt wird (%)", "Part du temps répartie également (%)", "Parte del tiempo repartida por igual (%)",
        "Quota di tempo distribuita in modo uniforme (%)", "Parte do tempo distribuída por igual (%)", "Deel van de tijd dat gelijk wordt verdeeld (%)", "Część czasu rozłożona równo (%)",
        "Доля времени, распределённая поровну (%)", "Частка часу, розподілена порівну (%)", "Eşit dağıtılan süre payı (%)", "均等に配分する時間の割合（%）",
        "平均分配的时间比例（%）", "平均分配的時間比例（%）", "균등하게 나누는 시간 비율 (%)", "نسبة الوقت الموزعة بالتساوي (%)", "समय का बराबर बँटा हिस्सा (%)"),
    "pace_jitter": (
        "Random variation of every pause (± %)", "Zufällige Abweichung jeder Pause (± %)", "Variation aléatoire de chaque pause (± %)", "Variación aleatoria de cada pausa (± %)",
        "Variazione casuale di ogni pausa (± %)", "Variação aleatória de cada pausa (± %)", "Willekeurige afwijking per pauze (± %)", "Losowe odchylenie każdej przerwy (± %)",
        "Случайное отклонение каждой паузы (± %)", "Випадкове відхилення кожної паузи (± %)", "Her aranın rastgele sapması (± %)", "各間隔のランダムな変動（± %）",
        "每次间隔的随机浮动（± %）", "每次間隔的隨機浮動（± %）", "각 간격의 무작위 변화 (± %)", "تغيّر عشوائي لكل فاصل (± %)", "हर विराम में यादृच्छिक बदलाव (± %)"),
    "pace_min_gap": (
        "Shortest pause (seconds)", "Kürzeste Pause (Sekunden)", "Pause la plus courte (secondes)", "Pausa más corta (segundos)", "Pausa più breve (secondi)", "Pausa mais curta (segundos)",
        "Kortste pauze (seconden)", "Najkrótsza przerwa (sekundy)", "Самая короткая пауза (секунды)", "Найкоротша пауза (секунди)", "En kısa ara (saniye)", "最短の間隔（秒）",
        "最短间隔（秒）", "最短間隔（秒）", "가장 짧은 간격 (초)", "أقصر فاصل (ثوانٍ)", "सबसे छोटा विराम (सेकंड)"),
    "pace_max_gap": (
        "Longest pause (minutes, 0 = no limit)", "Längste Pause (Minuten, 0 = ohne Grenze)", "Pause la plus longue (minutes, 0 = sans limite)", "Pausa más larga (minutos, 0 = sin límite)",
        "Pausa più lunga (minuti, 0 = senza limite)", "Pausa mais longa (minutos, 0 = sem limite)", "Langste pauze (minuten, 0 = geen limiet)", "Najdłuższa przerwa (minuty, 0 = bez limitu)",
        "Самая длинная пауза (минуты, 0 = без ограничения)", "Найдовша пауза (хвилини, 0 = без обмеження)", "En uzun ara (dakika, 0 = sınırsız)", "最長の間隔（分、0 = 無制限）",
        "最长间隔（分钟，0 = 不限）", "最長間隔（分鐘，0 = 不限）", "가장 긴 간격 (분, 0 = 제한 없음)", "أطول فاصل (دقائق، 0 = بلا حد)", "सबसे लंबा विराम (मिनट, 0 = कोई सीमा नहीं)"),
    "pace_first_delay": (
        "Wait before the first achievement (minutes)", "Wartezeit vor dem ersten Achievement (Minuten)", "Attente avant le premier succès (minutes)", "Espera antes del primer logro (minutos)",
        "Attesa prima del primo achievement (minuti)", "Espera antes da primeira conquista (minutos)", "Wachttijd voor de eerste achievement (minuten)", "Czekanie przed pierwszym osiągnięciem (minuty)",
        "Ожидание перед первым достижением (минуты)", "Очікування перед першим досягненням (хвилини)", "İlk başarımdan önce bekleme (dakika)", "最初の実績までの待ち時間（分）",
        "第一个成就之前的等待时间（分钟）", "第一個成就之前的等待時間（分鐘）", "첫 도전 과제 전 대기 시간 (분)", "الانتظار قبل أول إنجاز (دقائق)", "पहली उपलब्धि से पहले प्रतीक्षा (मिनट)"),
    "pace_missing": (
        "Achievements the friend does not have:", "Achievements, die dem Freund fehlen:", "Succès que l'ami n'a pas :", "Logros que el amigo no tiene:", "Achievement che l'amico non ha:",
        "Conquistas que o amigo não tem:", "Achievements die de vriend niet heeft:", "Osiągnięcia, których znajomy nie ma:", "Достижения, которых нет у друга:", "Досягнення, яких немає в друга:",
        "Arkadaşta olmayan başarımlar:", "フレンドが持っていない実績：", "好友没有的成就：", "好友沒有的成就：", "친구에게 없는 도전 과제:", "إنجازات لا يملكها الصديق:", "मित्र के पास न होने वाली उपलब्धियाँ:"),
    "pace_missing_global": (
        "unlock afterwards by worldwide rate", "danach nach weltweiter Quote freischalten", "débloquer ensuite selon le taux mondial", "desbloquear después según el porcentaje mundial",
        "sbloccare dopo in base alla percentuale mondiale", "desbloquear depois pela taxa mundial", "daarna ontgrendelen op wereldwijd percentage", "odblokuj potem według wskaźnika światowego",
        "открыть потом по мировому проценту", "відкрити потім за світовим відсотком", "sonra dünya oranına göre aç", "その後に世界の解除率順で解除",
        "之后按全球解锁率解锁", "之後依全球解鎖率解鎖", "이후 전 세계 해제율순으로 해제", "افتحها لاحقًا حسب النسبة العالمية", "बाद में विश्वव्यापी दर से अनलॉक करें"),
    "pace_missing_skip": (
        "leave them locked", "gesperrt lassen", "les laisser verrouillés", "dejarlos bloqueados", "lasciarli bloccati", "deixar bloqueadas", "vergrendeld laten", "zostaw zablokowane",
        "оставить закрытыми", "залишити закритими", "kilitli bırak", "ロックしたままにする", "保持锁定", "保持鎖定", "잠긴 상태로 두기", "اتركها مقفلة", "लॉक ही रहने दें"),
    "pace_fallback": (
        "When the profile shows nothing for a game:", "Wenn das Profil zu einem Spiel nichts zeigt:", "Si le profil ne montre rien pour un jeu :", "Si el perfil no muestra nada de un juego:",
        "Se il profilo non mostra nulla per un gioco:", "Quando o perfil não mostra nada de um jogo:", "Als het profiel niets toont voor een spel:", "Gdy profil nic nie pokazuje dla gry:",
        "Если в профиле нет данных об игре:", "Якщо в профілі немає даних про гру:", "Profil bir oyun için bir şey göstermiyorsa:", "プロフィールにそのゲームの情報がない場合：",
        "个人资料中没有某个游戏的数据时：", "個人檔案中沒有某個遊戲的資料時：", "프로필에 게임 정보가 없을 때:", "عندما لا يعرض الملف شيئًا عن لعبة:", "जब प्रोफ़ाइल किसी गेम का कुछ न दिखाए:"),
    "pace_fallback_global": (
        "use the worldwide unlock rates", "die weltweiten Quoten nehmen", "utiliser les taux mondiaux", "usar los porcentajes mundiales", "usare le percentuali mondiali", "usar as taxas mundiais",
        "de wereldwijde percentages gebruiken", "użyj wskaźników światowych", "использовать мировой процент", "використати світовий відсоток", "dünya oranlarını kullan", "世界の解除率を使う",
        "使用全球解锁率", "使用全球解鎖率", "전 세계 해제율 사용", "استخدم النسب العالمية", "विश्वव्यापी दरें इस्तेमाल करें"),
    "pace_fallback_skip": (
        "leave the game alone", "das Spiel in Ruhe lassen", "ne pas toucher au jeu", "no tocar el juego", "non toccare il gioco", "não mexer no jogo", "het spel met rust laten", "zostaw grę w spokoju",
        "не трогать игру", "не чіпати гру", "oyuna dokunma", "そのゲームには触れない", "不处理该游戏", "不處理該遊戲", "그 게임은 건드리지 않기", "اترك اللعبة كما هي", "गेम को न छेड़ें"),
    "pace_rec": (
        "{label} – recommended: {value}", "{label} – empfohlen: {value}", "{label} – recommandé : {value}", "{label} – recomendado: {value}", "{label} – consigliato: {value}", "{label} – recomendado: {value}",
        "{label} – aanbevolen: {value}", "{label} – zalecane: {value}", "{label} – рекомендуется: {value}", "{label} – рекомендовано: {value}", "{label} – önerilen: {value}", "{label} – 推奨：{value}",
        "{label} – 推荐：{value}", "{label} – 建議：{value}", "{label} – 권장: {value}", "{label} – الموصى به: {value}", "{label} – अनुशंसित: {value}"),
    "pace_preview_manual": (
        "The pause in seconds and “Unlock naturally” apply.", "Es gelten die Pause in Sekunden und „Natürlich freischalten“.", "La pause en secondes et « Débloquer naturellement » s'appliquent.",
        "Se aplican la pausa en segundos y «Desbloquear de forma natural».", "Valgono la pausa in secondi e «Sblocca in modo naturale».", "Valem a pausa em segundos e “Desbloquear naturalmente”.",
        "De pauze in seconden en “Natuurlijk ontgrendelen” gelden.", "Obowiązuje przerwa w sekundach i „Odblokowuj naturalnie”.", "Действуют пауза в секундах и «Открывать естественно».",
        "Діють пауза в секундах і «Відкривати природно».", "Saniye cinsinden ara ve “Doğal aç” geçerlidir.", "秒数の間隔と「自然に解除」が使われます。",
        "使用秒数间隔和“自然解锁”设置。", "使用秒數間隔和「自然解鎖」設定。", "초 단위 간격과 ‘자연스럽게 해제’가 적용됩니다.", "يُطبَّق الفاصل بالثواني وخيار «الفتح الطبيعي».", "सेकंड वाला विराम और “स्वाभाविक अनलॉक” लागू होते हैं।"),
    "pace_preview_active": (
        "Example, 40 open achievements: about {time} per game. The pause in seconds and “Unlock naturally” are not used.", "Beispiel mit 40 offenen Achievements: etwa {time} pro Spiel. Die Pause in Sekunden und „Natürlich freischalten“ gelten dann nicht.",
        "Exemple avec 40 succès à débloquer : environ {time} par jeu. La pause en secondes et « Débloquer naturellement » ne s'appliquent pas.", "Ejemplo con 40 logros pendientes: unos {time} por juego. La pausa en segundos y «Desbloquear de forma natural» no se usan.",
        "Esempio con 40 achievement aperti: circa {time} per gioco. La pausa in secondi e «Sblocca in modo naturale» non valgono.", "Exemplo com 40 conquistas abertas: cerca de {time} por jogo. A pausa em segundos e “Desbloquear naturalmente” não são usadas.",
        "Voorbeeld met 40 open achievements: ongeveer {time} per spel. De pauze in seconden en “Natuurlijk ontgrendelen” gelden dan niet.", "Przykład z 40 otwartymi osiągnięciami: około {time} na grę. Przerwa w sekundach i „Odblokowuj naturalnie” nie są używane.",
        "Пример с 40 закрытыми достижениями: примерно {time} на игру. Пауза в секундах и «Открывать естественно» не используются.", "Приклад із 40 закритими досягненнями: приблизно {time} на гру. Пауза в секундах і «Відкривати природно» не використовуються.",
        "40 açık başarımla örnek: oyun başına yaklaşık {time}. Saniye cinsinden ara ve “Doğal aç” kullanılmaz.", "例：未解除の実績が40個の場合、1ゲームあたり約{time}。秒数の間隔と「自然に解除」は使われません。",
        "示例：40 个未解锁成就，每个游戏约 {time}。不使用秒数间隔和“自然解锁”。", "範例：40 個未解鎖成就，每個遊戲約 {time}。不使用秒數間隔和「自然解鎖」。",
        "예: 남은 도전 과제 40개일 때 게임당 약 {time}. 초 단위 간격과 ‘자연스럽게 해제’는 사용되지 않습니다.", "مثال مع 40 إنجازًا متبقيًا: نحو {time} لكل لعبة. لا يُستخدم الفاصل بالثواني ولا «الفتح الطبيعي».",
        "उदाहरण, 40 बाकी उपलब्धियाँ: प्रति गेम लगभग {time}। सेकंड वाला विराम और “स्वाभाविक अनलॉक” इस्तेमाल नहीं होते।"),
    "pace_preview_friend": (
        "The friend's real pauses count, up to the longest pause. How long a game takes is only known when it starts.", "Es zählen die echten Pausen des Freundes, höchstens die längste Pause. Wie lange ein Spiel dauert, steht erst beim Start fest.",
        "Les vraies pauses de l'ami comptent, jusqu'à la pause la plus longue. La durée d'un jeu n'est connue qu'au démarrage.", "Cuentan las pausas reales del amigo, hasta la pausa más larga. La duración de un juego solo se sabe al empezar.",
        "Contano le pause reali dell'amico, fino alla pausa più lunga. La durata di un gioco si sa solo all'avvio.", "Valem as pausas reais do amigo, até a pausa mais longa. A duração de um jogo só é conhecida ao iniciar.",
        "De echte pauzes van de vriend tellen, tot de langste pauze. Hoe lang een spel duurt, is pas bij de start bekend.", "Liczą się prawdziwe przerwy znajomego, najwyżej najdłuższa przerwa. Czas gry jest znany dopiero po starcie.",
        "Берутся реальные паузы друга, но не дольше самой длинной паузы. Сколько займёт игра, известно только при запуске.", "Беруться реальні паузи друга, але не довші за найдовшу паузу. Скільки триватиме гра, відомо лише під час запуску.",
        "Arkadaşın gerçek araları geçerlidir, en fazla en uzun ara kadar. Bir oyunun ne kadar süreceği ancak başlayınca bilinir.", "フレンドの実際の間隔を使います（最長の間隔まで）。かかる時間は開始時に決まります。",
        "采用好友的真实间隔，但不超过最长间隔。游戏需要多久要到启动时才知道。", "採用好友的真實間隔，但不超過最長間隔。遊戲需要多久要到啟動時才知道。",
        "친구의 실제 간격을 따르되 가장 긴 간격을 넘지 않습니다. 게임에 걸리는 시간은 시작할 때 알 수 있습니다.", "تُحتسب فواصل الصديق الحقيقية حتى أطول فاصل. ولا تُعرف مدة اللعبة إلا عند بدئها.",
        "मित्र के असली विराम गिने जाते हैं, सबसे लंबे विराम तक। गेम में कितना समय लगेगा, यह शुरू होने पर ही पता चलता है।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
