"""Texts for the free DLCs of your games (v4.8.4) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

from .i18n_family import LANGS

_ROWS = {
    "fd_title": (
        "Free DLCs of your games", "Gratis-DLCs deiner Spiele", "DLC gratuits de vos jeux", "DLC gratis de tus juegos",
        "DLC gratuiti dei tuoi giochi", "DLCs grátis dos seus jogos", "Gratis DLC's van je games", "Darmowe DLC do twoich gier",
        "Бесплатные DLC к вашим играм", "Безкоштовні DLC до ваших ігор", "Oyunlarının ücretsiz DLC'leri", "手持ちゲームの無料 DLC",
        "你的游戏的免费 DLC", "你的遊戲的免費 DLC", "내 게임의 무료 DLC", "محتويات DLC المجانية لألعابك", "आपके गेम के मुफ़्त DLC",
    ),
    "fd_hint": (
        "Every game that is added is checked for free DLCs right away, and they come next. Games already in your account are gone through in the background. Nothing that costs money is ever added.",
        "Jedes Spiel, das dazukommt, wird sofort auf Gratis-DLCs geprüft, und die sind als Nächste dran. Spiele, die du schon hast, geht das Programm im Hintergrund durch. Was Geld kostet, wird nie hinzugefügt.",
        "Chaque jeu ajouté est aussitôt vérifié pour trouver ses DLC gratuits, qui passent ensuite en premier. Les jeux déjà sur votre compte sont parcourus en arrière-plan. Rien de payant n'est jamais ajouté.",
        "Cada juego que se añade se revisa al momento en busca de DLC gratis, y esos van a continuación. Los juegos que ya tienes se repasan en segundo plano. Nunca se añade nada que cueste dinero.",
        "Per ogni gioco aggiunto si cercano subito i DLC gratuiti, che vengono subito dopo. I giochi già nel tuo account vengono controllati in background. Non viene mai aggiunto nulla a pagamento.",
        "Cada jogo adicionado é verificado na hora em busca de DLCs grátis, que vêm logo em seguida. Os jogos que você já tem são verificados em segundo plano. Nada pago é adicionado.",
        "Elke game die erbij komt, wordt meteen op gratis DLC's gecontroleerd, en die zijn daarna aan de beurt. Games die je al hebt, worden op de achtergrond doorlopen. Iets wat geld kost, wordt nooit toegevoegd.",
        "Każda dodana gra jest od razu sprawdzana pod kątem darmowych DLC, które są następne w kolejce. Gry, które już masz, są przeglądane w tle. Nic płatnego nigdy nie zostanie dodane.",
        "Для каждой добавленной игры сразу ищутся бесплатные DLC, и они идут следующими. Игры, которые у вас уже есть, проверяются в фоне. Платное никогда не добавляется.",
        "Для кожної доданої гри одразу шукаються безкоштовні DLC, і вони йдуть наступними. Ігри, які у вас уже є, перевіряються у фоні. Платне ніколи не додається.",
        "Eklenen her oyunun ücretsiz DLC'leri hemen aranır ve sıradaki onlar olur. Hesabındaki oyunlar arka planda taranır. Ücretli hiçbir şey eklenmez.",
        "追加されたゲームはすぐに無料 DLC を調べ、次に追加します。すでに持っているゲームは裏で順に調べます。有料のものは決して追加しません。",
        "每添加一款游戏，都会立即查找其免费 DLC，并接着添加。账户中已有的游戏会在后台逐一检查。绝不会添加收费内容。",
        "每新增一款遊戲，都會立即尋找其免費 DLC，並接著新增。帳戶中已有的遊戲會在背景逐一檢查。絕不會新增付費內容。",
        "게임이 추가될 때마다 무료 DLC를 바로 찾아 다음 순서로 추가합니다. 이미 가진 게임은 백그라운드에서 확인합니다. 유료 항목은 절대 추가하지 않습니다.",
        "تُفحص كل لعبة تُضاف فورًا بحثًا عن محتويات DLC مجانية، وتكون هي التالية. أما الألعاب الموجودة في حسابك فتُفحص في الخلفية. لا يُضاف أي شيء مدفوع أبدًا.",
        "जो भी गेम जुड़ता है, उसके मुफ़्त DLC तुरंत खोजे जाते हैं और अगली बारी उन्हीं की होती है। जो गेम पहले से खाते में हैं, उन्हें पृष्ठभूमि में देखा जाता है। पैसे वाली कोई चीज़ कभी नहीं जोड़ी जाती।",
    ),
    "fd_enable": (
        "Look for free DLCs of every game", "Bei jedem Spiel nach Gratis-DLCs schauen", "Chercher les DLC gratuits de chaque jeu",
        "Buscar DLC gratis de cada juego", "Cerca i DLC gratuiti di ogni gioco", "Procurar DLCs grátis de cada jogo",
        "Bij elke game naar gratis DLC's zoeken", "Szukaj darmowych DLC do każdej gry", "Искать бесплатные DLC к каждой игре",
        "Шукати безкоштовні DLC до кожної гри", "Her oyunun ücretsiz DLC'lerini ara", "すべてのゲームで無料 DLC を探す",
        "为每款游戏查找免费 DLC", "為每款遊戲尋找免費 DLC", "모든 게임의 무료 DLC 찾기", "البحث عن محتويات DLC مجانية لكل لعبة", "हर गेम के मुफ़्त DLC खोजें",
    ),
    "fd_own": (
        "Also games you already have", "Auch Spiele, die du schon hast", "Aussi pour les jeux déjà possédés", "También los juegos que ya tienes",
        "Anche i giochi che hai già", "Também jogos que você já tem", "Ook games die je al hebt", "Także gry, które już masz",
        "Также для игр, которые уже есть", "Також для ігор, які вже є", "Zaten sahip olduğun oyunlar da", "すでに持っているゲームも",
        "也包括已拥有的游戏", "也包括已擁有的遊戲", "이미 가진 게임도", "أيضًا الألعاب التي تملكها", "जो गेम पहले से हैं, वे भी",
    ),
    "fd_first": (
        "In front of the queue", "Ganz nach vorn in der Liste", "En tête de la file", "Al principio de la cola", "In cima alla coda",
        "No início da fila", "Vooraan in de rij", "Na początku kolejki", "В начало очереди", "На початок черги", "Sıranın başına",
        "列の先頭に置くもの", "排到队列最前面", "排到佇列最前面", "대기열 맨 앞", "في مقدمة قائمة الانتظار", "कतार में सबसे आगे",
    ),
    "fd_first_new": (
        "DLCs of just added games", "DLCs gerade geholter Spiele", "DLC des jeux tout juste ajoutés", "DLC de juegos recién añadidos",
        "DLC dei giochi appena aggiunti", "DLCs de jogos recém-adicionados", "DLC's van net toegevoegde games", "DLC do właśnie dodanych gier",
        "DLC только что добавленных игр", "DLC щойно доданих ігор", "Yeni eklenen oyunların DLC'leri", "追加したばかりのゲームの DLC",
        "刚添加的游戏的 DLC", "剛新增的遊戲的 DLC", "방금 추가한 게임의 DLC", "محتويات DLC للألعاب المضافة للتو", "अभी जोड़े गए गेम के DLC",
    ),
    "fd_first_all": (
        "All free DLCs", "Alle Gratis-DLCs", "Tous les DLC gratuits", "Todos los DLC gratis", "Tutti i DLC gratuiti", "Todos os DLCs grátis",
        "Alle gratis DLC's", "Wszystkie darmowe DLC", "Все бесплатные DLC", "Усі безкоштовні DLC", "Tüm ücretsiz DLC'ler", "すべての無料 DLC",
        "所有免费 DLC", "所有免費 DLC", "모든 무료 DLC", "كل محتويات DLC المجانية", "सभी मुफ़्त DLC",
    ),
    "fd_first_off": (
        "None, keep the order of the list", "Keine, Reihenfolge der Liste behalten", "Aucun, garder l'ordre de la liste",
        "Ninguno, mantener el orden de la lista", "Nessuno, mantieni l'ordine della lista", "Nenhum, manter a ordem da lista",
        "Geen, volgorde van de lijst houden", "Żadne, zachowaj kolejność listy", "Никакие, сохранить порядок списка",
        "Жодні, зберегти порядок списку", "Hiçbiri, listenin sırası kalsın", "なし（一覧の順のまま）", "无，保持列表顺序", "無，保持清單順序",
        "없음, 목록 순서 유지", "لا شيء، الإبقاء على ترتيب القائمة", "कोई नहीं, सूची का क्रम रहे",
    ),
    "fd_claim": (
        "Add without \"Start\"", "Ohne „Start“ hinzufügen", "Ajouter sans « Démarrer »", "Añadir sin «Iniciar»", "Aggiungi senza «Avvia»",
        "Adicionar sem \"Iniciar\"", "Toevoegen zonder \"Start\"", "Dodawaj bez „Start”", "Добавлять без «Старт»", "Додавати без «Старт»",
        "\"Başlat\" olmadan ekle", "「開始」なしで追加", "无需“开始”即添加", "無需「開始」即新增", "\"시작\" 없이 추가", "الإضافة دون «ابدأ»", "\"शुरू\" के बिना जोड़ें",
    ),
    "fd_claim_new": (
        "Right after their game was added", "Direkt nachdem ihr Spiel dazukam", "Juste après l'ajout de leur jeu", "Justo después de añadir su juego",
        "Subito dopo l'aggiunta del gioco", "Logo após o jogo ser adicionado", "Meteen nadat hun game is toegevoegd", "Zaraz po dodaniu ich gry",
        "Сразу после добавления их игры", "Одразу після додавання їхньої гри", "Oyunları eklendikten hemen sonra", "ゲームが追加された直後",
        "在其游戏添加后立即", "在其遊戲新增後立即", "해당 게임이 추가된 직후", "مباشرة بعد إضافة لعبتها", "उनका गेम जुड़ते ही",
    ),
    "fd_claim_all": (
        "All of them", "Alle", "Tous", "Todos", "Tutti", "Todos", "Allemaal", "Wszystkie", "Все", "Усі", "Hepsi", "すべて", "全部", "全部", "모두",
        "كلها", "सभी",
    ),
    "fd_claim_off": (
        "Never, only while Free Packages runs", "Nie, nur wenn Free Packages läuft", "Jamais, seulement quand Free Packages tourne",
        "Nunca, solo mientras Free Packages funciona", "Mai, solo mentre Free Packages è in funzione", "Nunca, só enquanto o Free Packages roda",
        "Nooit, alleen als Free Packages loopt", "Nigdy, tylko gdy działa Free Packages", "Никогда, только пока работает Free Packages",
        "Ніколи, лише поки працює Free Packages", "Asla, yalnızca Free Packages çalışırken", "しない（Free Packages の実行中のみ）",
        "从不，仅在 Free Packages 运行时", "從不，僅在 Free Packages 執行時", "안 함, Free Packages 실행 중에만", "أبدًا، فقط أثناء عمل Free Packages",
        "कभी नहीं, केवल जब Free Packages चल रहा हो",
    ),
    "fd_always": (
        "Even when DLCs are switched off above", "Auch wenn DLCs oben abgewählt sind", "Même si les DLC sont désactivés plus haut",
        "Aunque los DLC estén desactivados arriba", "Anche se i DLC sono disattivati sopra", "Mesmo com DLCs desativados acima",
        "Ook als DLC's hierboven uit staan", "Nawet gdy DLC są wyżej wyłączone", "Даже если DLC выше отключены", "Навіть якщо DLC вище вимкнено",
        "Yukarıda DLC'ler kapalı olsa bile", "上で DLC を外していても", "即使上方未勾选 DLC", "即使上方未勾選 DLC", "위에서 DLC를 꺼도",
        "حتى لو كانت محتويات DLC معطلة أعلاه", "ऊपर DLC बंद हों तब भी",
    ),
    "fd_steam": (
        "Open DLCs in Steam that only Steam itself can add", "DLCs in Steam öffnen, die nur Steam selbst hinzufügen kann",
        "Ouvrir dans Steam les DLC que seul Steam peut ajouter", "Abrir en Steam los DLC que solo Steam puede añadir",
        "Apri in Steam i DLC che solo Steam può aggiungere", "Abrir no Steam os DLCs que só o Steam pode adicionar",
        "DLC's in Steam openen die alleen Steam zelf kan toevoegen", "Otwieraj w Steam DLC, które może dodać tylko sam Steam",
        "Открывать в Steam DLC, которые может добавить только сам Steam", "Відкривати у Steam DLC, які може додати лише сам Steam",
        "Yalnızca Steam'in ekleyebildiği DLC'leri Steam'de aç", "Steam 自身でしか追加できない DLC を Steam で開く",
        "在 Steam 中打开只能由 Steam 自身添加的 DLC", "在 Steam 中開啟只能由 Steam 本身新增的 DLC", "Steam만 추가할 수 있는 DLC를 Steam에서 열기",
        "فتح محتويات DLC التي لا يضيفها إلا Steam نفسه في Steam", "जो DLC केवल Steam ही जोड़ सकता है, उन्हें Steam में खोलें",
    ),
    "fd_tell": (
        "Tell me when some were found", "Melden, wenn welche gefunden wurden", "Me prévenir quand il y en a", "Avisarme cuando se encuentren",
        "Avvisami quando ne trova", "Avisar quando encontrar", "Melden als er gevonden zijn", "Powiadom, gdy jakieś znajdzie",
        "Сообщать о находках", "Повідомляти про знахідки", "Bulununca haber ver", "見つかったら知らせる", "找到时通知我", "找到時通知我", "찾으면 알리기",
        "إعلامي عند العثور عليها", "मिलने पर बताएँ",
    ),
    "fd_now": (
        "Look through all games now", "Jetzt alle Spiele durchsehen", "Vérifier tous les jeux maintenant", "Revisar todos los juegos ahora",
        "Controlla ora tutti i giochi", "Verificar todos os jogos agora", "Nu alle games doorlopen", "Sprawdź teraz wszystkie gry",
        "Проверить все игры сейчас", "Перевірити всі ігри зараз", "Tüm oyunlara şimdi bak", "今すぐ全ゲームを調べる", "立即检查所有游戏", "立即檢查所有遊戲",
        "지금 모든 게임 확인", "فحص كل الألعاب الآن", "अभी सभी गेम देखें",
    ),
    "fd_days": (
        "Look at a game again after (days)", "Ein Spiel erneut prüfen nach (Tagen)", "Revérifier un jeu après (jours)", "Volver a mirar un juego tras (días)",
        "Ricontrolla un gioco dopo (giorni)", "Verificar um jogo de novo após (dias)", "Een game opnieuw controleren na (dagen)",
        "Sprawdź grę ponownie po (dniach)", "Проверять игру снова через (дней)", "Перевіряти гру знову через (днів)", "Bir oyuna yeniden bak (gün)",
        "ゲームを再確認するまで（日）", "多少天后再次检查游戏", "多少天後再次檢查遊戲", "게임 다시 확인(일 후)", "إعادة فحص اللعبة بعد (أيام)", "गेम को फिर देखें (दिन बाद)",
    ),
    "fd_pause": (
        "Pause between two questions (ms)", "Pause zwischen zwei Anfragen (ms)", "Pause entre deux requêtes (ms)", "Pausa entre dos consultas (ms)",
        "Pausa tra due richieste (ms)", "Pausa entre duas consultas (ms)", "Pauze tussen twee verzoeken (ms)", "Przerwa między zapytaniami (ms)",
        "Пауза между запросами (мс)", "Пауза між запитами (мс)", "İki sorgu arası bekleme (ms)", "問い合わせの間隔（ミリ秒）", "两次查询间隔（毫秒）",
        "兩次查詢間隔（毫秒）", "요청 사이 간격(ms)", "التوقف بين طلبين (مللي ثانية)", "दो अनुरोधों के बीच विराम (ms)",
    ),
    "fd_found_for": (
        "🧩 {game} comes with {n} free DLC(s), they are next: {names}", "🧩 {game} hat {n} Gratis-DLC(s), die sind als Nächste dran: {names}",
        "🧩 {game} a {n} DLC gratuit(s), ils passent ensuite : {names}", "🧩 {game} tiene {n} DLC gratis, van a continuación: {names}",
        "🧩 {game} ha {n} DLC gratuiti, sono i prossimi: {names}", "🧩 {game} tem {n} DLC(s) grátis, são os próximos: {names}",
        "🧩 {game} heeft {n} gratis DLC('s), die zijn nu aan de beurt: {names}", "🧩 {game} ma darmowe DLC ({n}), są następne: {names}",
        "🧩 У {game} есть бесплатные DLC ({n}), они следующие: {names}", "🧩 У {game} є безкоштовні DLC ({n}), вони наступні: {names}",
        "🧩 {game} oyununun {n} ücretsiz DLC'si var, sıra onlarda: {names}", "🧩 {game} には無料 DLC が {n} 件あります。次に追加します：{names}",
        "🧩 {game} 有 {n} 个免费 DLC，接下来就添加：{names}", "🧩 {game} 有 {n} 個免費 DLC，接下來就新增：{names}",
        "🧩 {game}에 무료 DLC {n}개가 있어 다음에 추가합니다: {names}", "🧩 للعبة {game} عدد {n} من محتويات DLC المجانية، وهي التالية: {names}",
        "🧩 {game} के {n} मुफ़्त DLC हैं, अगली बारी उनकी है: {names}",
    ),
    "fd_found": (
        "🧩 {n} free DLC(s) for your games: {names}", "🧩 {n} Gratis-DLC(s) für deine Spiele: {names}", "🧩 {n} DLC gratuit(s) pour vos jeux : {names}",
        "🧩 {n} DLC gratis para tus juegos: {names}", "🧩 {n} DLC gratuiti per i tuoi giochi: {names}", "🧩 {n} DLC(s) grátis para seus jogos: {names}",
        "🧩 {n} gratis DLC('s) voor je games: {names}", "🧩 Darmowe DLC do twoich gier ({n}): {names}", "🧩 Бесплатные DLC к вашим играм ({n}): {names}",
        "🧩 Безкоштовні DLC до ваших ігор ({n}): {names}", "🧩 Oyunların için {n} ücretsiz DLC: {names}", "🧩 手持ちゲームの無料 DLC {n} 件：{names}",
        "🧩 你的游戏有 {n} 个免费 DLC：{names}", "🧩 你的遊戲有 {n} 個免費 DLC：{names}", "🧩 내 게임용 무료 DLC {n}개: {names}",
        "🧩 {n} من محتويات DLC المجانية لألعابك: {names}", "🧩 आपके गेम के लिए {n} मुफ़्त DLC: {names}",
    ),
    "fd_opened": (
        "🧩 {name} can only be added by Steam itself, so it was opened there.", "🧩 {name} kann nur Steam selbst hinzufügen und wurde deshalb dort geöffnet.",
        "🧩 Seul Steam peut ajouter {name}, il y a donc été ouvert.", "🧩 Solo Steam puede añadir {name}, así que se abrió allí.",
        "🧩 Solo Steam può aggiungere {name}, quindi è stato aperto lì.", "🧩 Só o Steam pode adicionar {name}, por isso foi aberto lá.",
        "🧩 Alleen Steam zelf kan {name} toevoegen, dus is het daar geopend.", "🧩 {name} może dodać tylko sam Steam, więc otwarto je tam.",
        "🧩 {name} может добавить только сам Steam, поэтому DLC открыто там.", "🧩 {name} може додати лише сам Steam, тому DLC відкрито там.",
        "🧩 {name} yalnızca Steam tarafından eklenebilir, bu yüzden orada açıldı.", "🧩 {name} は Steam 自身でしか追加できないため、Steam で開きました。",
        "🧩 {name} 只能由 Steam 自身添加，因此已在 Steam 中打开。", "🧩 {name} 只能由 Steam 本身新增，因此已在 Steam 中開啟。",
        "🧩 {name}은(는) Steam만 추가할 수 있어 Steam에서 열었습니다.", "🧩 لا يمكن إلا لـ Steam إضافة {name}، لذلك فُتح هناك.",
        "🧩 {name} को केवल Steam ही जोड़ सकता है, इसलिए वहीं खोला गया।",
    ),
    "fd_numbers": (
        "{found} free DLCs, {client} only via Steam itself, {games} games checked", "{found} Gratis-DLCs, {client} nur über Steam selbst, {games} Spiele geprüft",
        "{found} DLC gratuits, {client} seulement via Steam, {games} jeux vérifiés", "{found} DLC gratis, {client} solo desde Steam, {games} juegos revisados",
        "{found} DLC gratuiti, {client} solo tramite Steam, {games} giochi controllati", "{found} DLCs grátis, {client} só pelo Steam, {games} jogos verificados",
        "{found} gratis DLC's, {client} alleen via Steam zelf, {games} games gecontroleerd", "Darmowe DLC: {found}, tylko przez Steam: {client}, sprawdzone gry: {games}",
        "Бесплатных DLC: {found}, только через сам Steam: {client}, проверено игр: {games}", "Безкоштовних DLC: {found}, лише через сам Steam: {client}, перевірено ігор: {games}",
        "{found} ücretsiz DLC, {client} yalnızca Steam üzerinden, {games} oyun denetlendi", "無料 DLC {found} 件、Steam 限定 {client} 件、確認済みゲーム {games} 本",
        "{found} 个免费 DLC，{client} 个仅限 Steam 自身，已检查 {games} 款游戏", "{found} 個免費 DLC，{client} 個僅限 Steam 本身，已檢查 {games} 款遊戲",
        "무료 DLC {found}개, Steam 전용 {client}개, 확인한 게임 {games}개", "{found} من محتويات DLC المجانية، {client} عبر Steam فقط، فُحصت {games} لعبة",
        "{found} मुफ़्त DLC, {client} केवल Steam से, {games} गेम देखे गए",
    ),
    "fd_left": (
        "{n} to go", "noch {n}", "encore {n}", "faltan {n}", "ne mancano {n}", "faltam {n}", "nog {n}", "zostało {n}", "осталось {n}", "лишилося {n}",
        "{n} kaldı", "残り {n}", "剩余 {n}", "剩餘 {n}", "{n}개 남음", "بقي {n}", "{n} बाकी",
    ),
    "fd_failed": (
        "Steam did not answer: {error}", "Steam hat nicht geantwortet: {error}", "Steam n'a pas répondu : {error}", "Steam no respondió: {error}",
        "Steam non ha risposto: {error}", "O Steam não respondeu: {error}", "Steam antwoordde niet: {error}", "Steam nie odpowiedział: {error}",
        "Steam не ответил: {error}", "Steam не відповів: {error}", "Steam yanıt vermedi: {error}", "Steam の応答がありません：{error}",
        "Steam 未响应：{error}", "Steam 未回應：{error}", "Steam이 응답하지 않음: {error}", "لم يستجب Steam: {error}", "Steam ने उत्तर नहीं दिया: {error}",
    ),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
