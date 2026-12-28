"""Texts of the Playtime plan (v3.1.7) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

from .i18n_relay import LANGS

_ROWS: dict[str, tuple[str, ...]] = {
    "pt_order_most_done": (
        "📈 Most progress first (percent of the target)", "📈 Meister Fortschritt zuerst (Prozent vom Ziel)", "📈 Le plus avancé d'abord (pour cent de l'objectif)",
        "📈 Más progreso primero (porcentaje del objetivo)", "📈 Prima il più avanzato (percentuale dell'obiettivo)", "📈 Maior progresso primeiro (porcentagem da meta)",
        "📈 Meeste voortgang eerst (procent van het doel)", "📈 Najpierw największy postęp (procent celu)", "📈 Сначала с наибольшим прогрессом (процент цели)",
        "📈 Спершу з найбільшим прогресом (відсоток цілі)", "📈 Önce en çok ilerleyen (hedefin yüzdesi)", "📈 進み具合が大きい順（目標に対する割合）",
        "📈 进度最高的优先（目标百分比）", "📈 進度最高的優先（目標百分比）", "📈 진행률이 높은 게임 먼저 (목표 대비 %)", "📈 الأكثر تقدمًا أولًا (نسبة من الهدف)", "📈 सबसे ज़्यादा प्रगति पहले (लक्ष्य का प्रतिशत)"),
    "plan_title": (
        "Plan", "Plan", "Plan", "Plan", "Piano", "Plano", "Plan", "Plan", "План", "План", "Plan", "プラン", "计划", "計畫", "계획", "الخطة", "योजना"),
    "plan_hint": (
        "A plan is made of blocks that run one after the other. Every block says which games, how long and in which order.",
        "Ein Plan besteht aus Blöcken, die nacheinander laufen. Jeder Block sagt, welche Spiele, wie lange und in welcher Reihenfolge.",
        "Un plan se compose de blocs qui passent l'un après l'autre. Chaque bloc dit quels jeux, combien de temps et dans quel ordre.",
        "Un plan se compone de bloques que van uno tras otro. Cada bloque dice qué juegos, cuánto tiempo y en qué orden.",
        "Un piano è fatto di blocchi che girano uno dopo l'altro. Ogni blocco dice quali giochi, per quanto e in quale ordine.",
        "Um plano é feito de blocos que rodam um depois do outro. Cada bloco diz quais jogos, por quanto tempo e em que ordem.",
        "Een plan bestaat uit blokken die na elkaar draaien. Elk blok zegt welke games, hoe lang en in welke volgorde.",
        "Plan składa się z bloków, które działają po kolei. Każdy blok mówi, które gry, jak długo i w jakiej kolejności.",
        "План состоит из блоков, которые идут один за другим. Каждый блок говорит, какие игры, сколько и в каком порядке.",
        "План складається з блоків, які йдуть один за одним. Кожен блок каже, які ігри, скільки й у якому порядку.",
        "Bir plan, art arda çalışan bloklardan oluşur. Her blok hangi oyunların, ne kadar ve hangi sırayla çalışacağını söyler.",
        "プランは順番に動くブロックでできています。各ブロックが、どのゲームを、どれだけ、どの順で動かすかを決めます。",
        "计划由依次运行的区块组成。每个区块决定哪些游戏、运行多久、按什么顺序。",
        "計畫由依序執行的區塊組成。每個區塊決定哪些遊戲、執行多久、按什麼順序。",
        "계획은 차례로 실행되는 블록으로 이루어집니다. 각 블록이 어떤 게임을, 얼마나, 어떤 순서로 실행할지 정합니다.",
        "تتكون الخطة من كتل تعمل واحدة بعد الأخرى. تحدد كل كتلة أي الألعاب، وكم من الوقت، وبأي ترتيب.",
        "योजना ऐसे ब्लॉकों से बनती है जो एक के बाद एक चलते हैं। हर ब्लॉक बताता है कौन से गेम, कितनी देर और किस क्रम में।"),
    "plan_which": (
        "Which plan runs", "Welcher Plan läuft", "Quel plan tourne", "Qué plan se ejecuta", "Quale piano gira", "Qual plano roda", "Welk plan draait", "Który plan działa",
        "Какой план работает", "Який план працює", "Hangi plan çalışsın", "実行するプラン", "运行哪个计划", "執行哪個計畫", "실행할 계획", "أي خطة تعمل", "कौन सी योजना चलेगी"),
    "plan_which_hint": (
        "The entries with a plus make a new plan.", "Die Einträge mit Plus legen einen neuen Plan an.", "Les entrées avec un plus créent un nouveau plan.",
        "Las entradas con un más crean un plan nuevo.", "Le voci con il più creano un nuovo piano.", "As entradas com um mais criam um novo plano.",
        "De regels met een plus maken een nieuw plan.", "Pozycje z plusem tworzą nowy plan.", "Пункты с плюсом создают новый план.", "Пункти з плюсом створюють новий план.",
        "Artı işaretli seçenekler yeni bir plan oluşturur.", "プラス付きの項目は新しいプランを作ります。", "带加号的条目会新建计划。", "帶加號的項目會新增計畫。",
        "더하기가 붙은 항목은 새 계획을 만듭니다.", "العناصر التي تبدأ بعلامة زائد تنشئ خطة جديدة.", "प्लस वाली प्रविष्टियाँ नई योजना बनाती हैं।"),
    "plan_name": (
        "Name of the plan", "Name des Plans", "Nom du plan", "Nombre del plan", "Nome del piano", "Nome do plano", "Naam van het plan", "Nazwa planu", "Название плана",
        "Назва плану", "Planın adı", "プランの名前", "计划名称", "計畫名稱", "계획 이름", "اسم الخطة", "योजना का नाम"),
    "plan_new_mix": (
        "+ Paid games at random, then free games", "+ Gekaufte Spiele zufällig, dann Gratis-Spiele", "+ Jeux payants au hasard, puis gratuits", "+ De pago al azar, luego gratuitos",
        "+ A pagamento a caso, poi gratuiti", "+ Pagos ao acaso, depois gratuitos", "+ Betaalde games willekeurig, dan gratis", "+ Płatne gry losowo, potem darmowe",
        "+ Платные случайно, потом бесплатные", "+ Платні випадково, потім безкоштовні", "+ Ücretliler rastgele, sonra ücretsizler", "+ 有料はランダム、次に無料",
        "+ 付费游戏随机，然后免费游戏", "+ 付費遊戲隨機，然後免費遊戲", "+ 유료 게임은 무작위, 그다음 무료", "+ المدفوعة عشوائيًا ثم المجانية", "+ पेड गेम यादृच्छिक, फिर मुफ़्त"),
    "plan_new_touch": (
        "+ Every game a few minutes, then paid games", "+ Jedes Spiel kurz, dann gekaufte Spiele", "+ Chaque jeu quelques minutes, puis payants", "+ Unos minutos cada juego, luego de pago",
        "+ Pochi minuti a ogni gioco, poi a pagamento", "+ Alguns minutos cada jogo, depois pagos", "+ Elke game kort, dan betaalde games", "+ Każda gra krótko, potem płatne",
        "+ Каждую на пару минут, потом платные", "+ Кожну на кілька хвилин, потім платні", "+ Her oyun birkaç dakika, sonra ücretliler", "+ 全ゲーム数分ずつ、次に有料",
        "+ 每款几分钟，然后付费游戏", "+ 每款幾分鐘，然後付費遊戲", "+ 모든 게임 몇 분, 그다음 유료", "+ كل لعبة بضع دقائق ثم المدفوعة", "+ हर गेम कुछ मिनट, फिर पेड गेम"),
    "plan_new_real": (
        "+ Looks like a real player", "+ Sieht aus wie ein echter Spieler", "+ Comme un vrai joueur", "+ Como un jugador de verdad", "+ Come un vero giocatore", "+ Como um jogador de verdade",
        "+ Lijkt op een echte speler", "+ Jak prawdziwy gracz", "+ Как у настоящего игрока", "+ Як у справжнього гравця", "+ Gerçek bir oyuncu gibi", "+ 本物のプレイヤーのように",
        "+ 像真实玩家一样", "+ 像真實玩家一樣", "+ 실제 플레이어처럼", "+ كأنه لاعب حقيقي", "+ असली खिलाड़ी जैसा"),
    "plan_new_price": (
        "+ Price per hour, then free games", "+ Preis pro Stunde, dann Gratis-Spiele", "+ Prix par heure, puis gratuits", "+ Precio por hora, luego gratuitos",
        "+ Prezzo all'ora, poi gratuiti", "+ Preço por hora, depois gratuitos", "+ Prijs per uur, dan gratis games", "+ Cena za godzinę, potem darmowe", "+ Цена за час, потом бесплатные",
        "+ Ціна за годину, потім безкоштовні", "+ Saat başına fiyat, sonra ücretsizler", "+ 1時間あたりの価格、次に無料", "+ 每小时价格，然后免费游戏", "+ 每小時價格，然後免費遊戲",
        "+ 시간당 가격, 그다음 무료", "+ السعر لكل ساعة ثم المجانية", "+ प्रति घंटा कीमत, फिर मुफ़्त"),
    "plan_new_copy": (
        "+ Copy of this plan", "+ Kopie dieses Plans", "+ Copie de ce plan", "+ Copia de este plan", "+ Copia di questo piano", "+ Cópia deste plano", "+ Kopie van dit plan", "+ Kopia tego planu",
        "+ Копия этого плана", "+ Копія цього плану", "+ Bu planın kopyası", "+ このプランのコピー", "+ 复制此计划", "+ 複製此計畫", "+ 이 계획의 복사본", "+ نسخة من هذه الخطة", "+ इस योजना की प्रति"),
    "plan_new_empty": (
        "+ Empty plan", "+ Leerer Plan", "+ Plan vide", "+ Plan vacío", "+ Piano vuoto", "+ Plano vazio", "+ Leeg plan", "+ Pusty plan", "+ Пустой план", "+ Порожній план", "+ Boş plan",
        "+ 空のプラン", "+ 空白计划", "+ 空白計畫", "+ 빈 계획", "+ خطة فارغة", "+ खाली योजना"),
    "plan_gone": (
        "Delete this plan", "Diesen Plan löschen", "Supprimer ce plan", "Eliminar este plan", "Elimina questo piano", "Excluir este plano", "Dit plan verwijderen", "Usuń ten plan",
        "Удалить этот план", "Видалити цей план", "Bu planı sil", "このプランを削除", "删除此计划", "刪除此計畫", "이 계획 삭제", "حذف هذه الخطة", "यह योजना हटाएँ"),
    "plan_edit": (
        "Edit plan", "Plan bauen", "Modifier le plan", "Editar plan", "Modifica piano", "Editar plano", "Plan bewerken", "Edytuj plan", "Изменить план", "Змінити план", "Planı düzenle",
        "プランを編集", "编辑计划", "編輯計畫", "계획 편집", "تعديل الخطة", "योजना बदलें"),
    "plan_edit_tip": (
        "All Playtime settings: the blocks of the plan and what counts for the whole plan",
        "Alle Spielzeit-Einstellungen: die Blöcke des Plans und was für den ganzen Plan gilt",
        "Tous les réglages du temps de jeu : les blocs du plan et ce qui vaut pour tout le plan",
        "Todos los ajustes del tiempo de juego: los bloques del plan y lo que vale para todo el plan",
        "Tutte le impostazioni del tempo di gioco: i blocchi del piano e ciò che vale per tutto il piano",
        "Todas as configurações do tempo de jogo: os blocos do plano e o que vale para o plano inteiro",
        "Alle speeltijdinstellingen: de blokken van het plan en wat voor het hele plan geldt",
        "Wszystkie ustawienia czasu gry: bloki planu i to, co obowiązuje w całym planie",
        "Все настройки игрового времени: блоки плана и то, что действует для всего плана",
        "Усі налаштування ігрового часу: блоки плану й те, що діє для всього плану",
        "Tüm oynama süresi ayarları: planın blokları ve planın tamamı için geçerli olanlar",
        "プレイ時間の設定すべて: プランのブロックと、プラン全体に効く設定",
        "全部游戏时间设置：计划的区块以及对整个计划生效的选项",
        "全部遊戲時間設定：計畫的區塊以及對整個計畫生效的選項",
        "플레이 시간 설정 전체: 계획의 블록과 계획 전체에 적용되는 항목",
        "كل إعدادات وقت اللعب: كتل الخطة وما يسري على الخطة كلها",
        "प्लेटाइम की सभी सेटिंग: योजना के ब्लॉक और जो पूरी योजना पर लागू है"),
    "plan_back": (
        "Back to the list", "Zurück zur Liste", "Retour à la liste", "Volver a la lista", "Torna alla lista", "Voltar à lista", "Terug naar de lijst", "Wróć do listy", "Назад к списку",
        "Назад до списку", "Listeye dön", "一覧に戻る", "返回列表", "返回清單", "목록으로 돌아가기", "العودة إلى القائمة", "सूची पर वापस"),
    "plan_then_word": (
        "then", "dann", "puis", "luego", "poi", "depois", "daarna", "potem", "затем", "потім", "sonra", "次に", "然后", "然後", "그다음", "ثم", "फिर"),
    "plan_q_games": (
        "Which games?", "Welche Spiele?", "Quels jeux ?", "¿Qué juegos?", "Quali giochi?", "Quais jogos?", "Welke games?", "Które gry?", "Какие игры?", "Які ігри?", "Hangi oyunlar?", "どのゲーム？",
        "哪些游戏？", "哪些遊戲？", "어떤 게임?", "أي الألعاب؟", "कौन से गेम?"),
    "plan_q_goal": (
        "How long?", "Wie lange?", "Combien de temps ?", "¿Cuánto tiempo?", "Per quanto?", "Por quanto tempo?", "Hoe lang?", "Jak długo?", "Как долго?", "Як довго?", "Ne kadar?", "どれだけ？",
        "多久？", "多久？", "얼마나?", "كم من الوقت؟", "कितनी देर?"),
    "plan_q_order": (
        "Which first?", "Welche zuerst?", "Lesquels d'abord ?", "¿Cuáles primero?", "Quali prima?", "Quais primeiro?", "Welke eerst?", "Które najpierw?", "Какие сначала?", "Які спершу?",
        "Önce hangileri?", "どれから？", "哪些优先？", "哪些優先？", "무엇부터?", "أيها أولًا؟", "पहले कौन से?"),
    "plan_q_then": (
        "And then?", "Und danach?", "Et ensuite ?", "¿Y después?", "E poi?", "E depois?", "En daarna?", "A potem?", "А потом?", "А потім?", "Peki sonra?", "その後は？", "然后呢？", "然後呢？", "그다음은?",
        "وماذا بعد؟", "और उसके बाद?"),
    "plan_games_all": (
        "All games", "Alle Spiele", "Tous les jeux", "Todos los juegos", "Tutti i giochi", "Todos os jogos", "Alle games", "Wszystkie gry", "Все игры", "Усі ігри", "Tüm oyunlar", "すべてのゲーム", "所有游戏",
        "所有遊戲", "모든 게임", "كل الألعاب", "सभी गेम"),
    "plan_games_paid": (
        "Paid games", "Gekaufte Spiele", "Jeux payants", "Juegos de pago", "Giochi a pagamento", "Jogos pagos", "Betaalde games", "Płatne gry", "Платные игры", "Платні ігри", "Ücretli oyunlar",
        "有料ゲーム", "付费游戏", "付費遊戲", "유료 게임", "الألعاب المدفوعة", "पेड गेम"),
    "plan_games_free": (
        "Free games", "Gratis-Spiele", "Jeux gratuits", "Juegos gratuitos", "Giochi gratuiti", "Jogos gratuitos", "Gratis games", "Darmowe gry", "Бесплатные игры", "Безкоштовні ігри", "Ücretsiz oyunlar",
        "無料ゲーム", "免费游戏", "免費遊戲", "무료 게임", "الألعاب المجانية", "मुफ़्त गेम"),
    "plan_list_gone": (
        "Deleted playlist", "Gelöschte Playlist", "Playlist supprimée", "Lista eliminada", "Playlist eliminata", "Playlist excluída", "Verwijderde playlist", "Usunięta playlista", "Удалённый плейлист",
        "Видалений плейлист", "Silinmiş liste", "削除されたプレイリスト", "已删除的播放列表", "已刪除的播放清單", "삭제된 플레이리스트", "قائمة محذوفة", "हटाई गई प्लेलिस्ट"),
    "plan_share_text": (
        "{share} % of: {games}", "{share} % von: {games}", "{share} % de : {games}", "{share} % de: {games}", "{share}% di: {games}", "{share}% de: {games}", "{share}% van: {games}", "{share}% z: {games}",
        "{share} % из: {games}", "{share} % з: {games}", "{games} (%{share})", "{games}の{share}%", "{games}的 {share}%", "{games}的 {share}%", "{games} 중 {share}%", "{share}% من: {games}", "{games} का {share}%"),
    "plan_goal_hours": (
        "Fixed: until every game has … hours", "Fest: bis jedes Spiel … Stunden hat", "Fixe : jusqu'à … heures par jeu", "Fijo: hasta que cada juego tenga … horas", "Fisso: finché ogni gioco ha … ore",
        "Fixo: até cada jogo ter … horas", "Vast: tot elke game … uur heeft", "Stałe: aż każda gra ma … godzin", "Точно: пока у каждой игры не будет … часов", "Точно: доки кожна гра матиме … годин",
        "Sabit: her oyun … saate ulaşana kadar", "固定: 各ゲームが…時間になるまで", "固定：直到每款游戏有 … 小时", "固定：直到每款遊戲有 … 小時", "고정: 게임마다 …시간이 될 때까지", "ثابت: حتى تبلغ كل لعبة … ساعة", "तय: जब तक हर गेम के … घंटे न हों"),
    "plan_goal_random": (
        "Random: every game its own hours from … to …", "Zufällig: jedes Spiel eigene Stunden von … bis …", "Au hasard : à chaque jeu ses heures, de … à …", "Al azar: cada juego sus horas, de … a …",
        "A caso: a ogni gioco le sue ore, da … a …", "Ao acaso: cada jogo com suas horas, de … a …", "Willekeurig: elke game eigen uren van … tot …", "Losowo: każda gra ma własne godziny od … do …",
        "Случайно: у каждой игры свои часы от … до …", "Випадково: у кожної гри свої години від … до …", "Rastgele: her oyuna … ile … arası kendi saati", "ランダム: ゲームごとに…～…時間", "随机：每款游戏各自 … 到 … 小时",
        "隨機：每款遊戲各自 … 到 … 小時", "무작위: 게임마다 …~… 시간", "عشوائي: لكل لعبة ساعاتها من … إلى …", "यादृच्छिक: हर गेम के अपने घंटे, … से …"),
    "plan_goal_each": (
        "Every game … hours, whatever it has", "Jedes Spiel … Stunden, egal was es schon hat", "Chaque jeu … heures, quoi qu'il ait déjà", "Cada juego … horas, tenga lo que tenga", "Ogni gioco … ore, qualunque cosa abbia",
        "Cada jogo … horas, tenha o que tiver", "Elke game … uur, wat hij ook al heeft", "Każda gra … godzin, bez względu na stan", "Каждая игра … часов, сколько бы ни было", "Кожна гра … годин, скільки б не було",
        "Her oyun … saat, ne kadar oynanmış olursa olsun", "今の時間に関係なく各…時間", "每款运行 … 小时，不管已有多少", "每款執行 … 小時，不管已有多少", "현재 시간과 상관없이 게임마다 …시간", "كل لعبة … ساعة مهما كان لديها", "हर गेम … घंटे, चाहे जितने हों"),
    "plan_goal_price": (
        "Until the price per hour is low enough", "Bis der Preis pro Stunde klein genug ist", "Jusqu'à un prix par heure assez bas", "Hasta que el precio por hora sea bajo", "Finché il prezzo all'ora è abbastanza basso",
        "Até o preço por hora ficar baixo", "Tot de prijs per uur laag genoeg is", "Aż cena za godzinę będzie dość niska", "Пока цена за час не станет низкой", "Доки ціна за годину стане низькою",
        "Saat başına fiyat yeterince düşene kadar", "1時間あたりの価格が十分下がるまで", "直到每小时价格足够低", "直到每小時價格夠低", "시간당 가격이 충분히 낮아질 때까지", "حتى ينخفض السعر لكل ساعة", "जब तक प्रति घंटा कीमत कम न हो"),
    "plan_goal_combo": (
        "Price per hour, games without a price fixed", "Preis pro Stunde, Spiele ohne Preis fest", "Prix par heure, fixe pour les jeux sans prix", "Precio por hora, fijo para juegos sin precio",
        "Prezzo all'ora, fisso per i giochi senza prezzo", "Preço por hora, fixo para jogos sem preço", "Prijs per uur, vast voor games zonder prijs", "Cena za godzinę, stałe dla gier bez ceny",
        "Цена за час, для игр без цены точно", "Ціна за годину, для ігор без ціни точно", "Saat başına fiyat, fiyatsız oyunlar sabit", "1時間あたりの価格、価格なしは固定", "每小时价格，无价格的游戏固定", "每小時價格，無價格的遊戲固定",
        "시간당 가격, 가격 없는 게임은 고정", "السعر لكل ساعة، وثابت لما لا سعر له", "प्रति घंटा कीमत, बिना कीमत वाले तय"),
    "plan_goal_beat": (
        "As long as it takes to finish the game", "So lange, wie man zum Durchspielen braucht", "Le temps qu'il faut pour finir le jeu", "Lo que se tarda en acabar el juego", "Quanto serve per finire il gioco",
        "O tempo para zerar o jogo", "Zo lang als uitspelen duurt", "Tyle, ile trwa ukończenie gry", "Столько, сколько занимает прохождение", "Стільки, скільки триває проходження", "Oyunu bitirmek kadar",
        "クリアにかかる時間だけ", "通关所需的时间", "通關所需的時間", "게임을 끝내는 데 걸리는 만큼", "بقدر ما يلزم لإنهاء اللعبة", "गेम पूरा करने में जितना लगे"),
    "plan_goal_touch": (
        "Only a few minutes, so none stays “never played”", "Nur kurz anspielen, damit keins „nie gespielt“ bleibt", "Quelques minutes, pour qu'aucun ne reste « jamais joué »", "Solo unos minutos, para que ninguno quede «nunca jugado»",
        "Solo pochi minuti, così nessuno resta «mai giocato»", "Só alguns minutos, para nenhum ficar “nunca jogado”", "Kort spelen, zodat geen game “nooit gespeeld” blijft", "Tylko kilka minut, by żadna nie była „nigdy nieuruchomiona”",
        "Пара минут, чтобы не осталось «не запускавшихся»", "Кілька хвилин, щоб не лишилося «незапущених»", "Birkaç dakika, hiçbiri “hiç oynanmadı” kalmasın", "数分だけ、「未プレイ」をなくす", "只运行几分钟，不留“从未玩过”",
        "只執行幾分鐘，不留「從未玩過」", "몇 분만, “플레이한 적 없음”이 없도록", "بضع دقائق فقط كي لا تبقى «لم تُلعب قط»", "बस कुछ मिनट, ताकि कोई “कभी नहीं खेला” न रहे"),
    "plan_goal_list": (
        "As the playlist says", "Wie es in der Playlist steht", "Comme indiqué dans la playlist", "Como dice la lista", "Come dice la playlist", "Como diz a playlist", "Zoals de playlist zegt", "Jak mówi playlista",
        "Как указано в плейлисте", "Як указано в плейлисті", "Listede yazdığı gibi", "プレイリストの設定どおり", "按播放列表的设置", "按播放清單的設定", "플레이리스트 설정대로", "كما تحدد القائمة", "जैसा प्लेलिस्ट में है"),
    "plan_goal_endless": (
        "Until I stop it", "Bis ich stoppe", "Jusqu'à ce que j'arrête", "Hasta que lo detenga", "Finché non fermo", "Até eu parar", "Tot ik stop", "Aż zatrzymam", "Пока не остановлю", "Доки не зупиню", "Ben durdurana kadar",
        "止めるまで", "直到我停止", "直到我停止", "내가 멈출 때까지", "حتى أوقفها", "जब तक मैं न रोकूँ"),
    "plan_low": (
        "From (hours)", "Von (Stunden)", "De (heures)", "Desde (horas)", "Da (ore)", "De (horas)", "Van (uur)", "Od (godziny)", "От (часов)", "Від (годин)", "En az (saat)", "下限（時間）", "从（小时）", "從（小時）", "최소 (시간)",
        "من (ساعات)", "से (घंटे)"),
    "plan_high": (
        "To (hours)", "Bis (Stunden)", "À (heures)", "Hasta (horas)", "A (ore)", "Até (horas)", "Tot (uur)", "Do (godziny)", "До (часов)", "До (годин)", "En çok (saat)", "上限（時間）", "到（小时）", "到（小時）", "최대 (시간)",
        "إلى (ساعات)", "तक (घंटे)"),
    "plan_hours": (
        "Hours every game should have", "Stunden, die jedes Spiel haben soll", "Heures que chaque jeu doit avoir", "Horas que debe tener cada juego", "Ore che ogni gioco deve avere", "Horas que cada jogo deve ter",
        "Uren die elke game moet hebben", "Ile godzin ma mieć każda gra", "Сколько часов должно быть у каждой игры", "Скільки годин має бути в кожної гри", "Her oyunun ulaşacağı saat", "各ゲームの目標時間", "每款游戏应有的小时数",
        "每款遊戲應有的小時數", "게임마다 채울 시간", "الساعات المطلوبة لكل لعبة", "हर गेम के कितने घंटे हों"),
    "plan_hours_each": (
        "Hours every game runs", "Stunden, die jedes Spiel läuft", "Heures pendant lesquelles chaque jeu tourne", "Horas que funciona cada juego", "Ore in cui gira ogni gioco", "Horas que cada jogo roda", "Uren dat elke game draait",
        "Ile godzin działa każda gra", "Сколько часов идёт каждая игра", "Скільки годин іде кожна гра", "Her oyunun çalışacağı saat", "各ゲームの実行時間", "每款游戏运行的小时数", "每款遊戲執行的小時數", "게임마다 실행할 시간",
        "الساعات التي تعملها كل لعبة", "हर गेम कितने घंटे चले"),
    "plan_hours_rest": (
        "Games without that number: until … hours", "Spiele ohne diese Angabe: bis … Stunden", "Jeux sans cette donnée : jusqu'à … heures", "Juegos sin ese dato: hasta … horas", "Giochi senza questo dato: fino a … ore",
        "Jogos sem esse dado: até … horas", "Games zonder dat gegeven: tot … uur", "Gry bez tych danych: do … godzin", "Игры без этих данных: до … часов", "Ігри без цих даних: до … годин", "Bu bilgisi olmayan oyunlar: … saate kadar",
        "この情報がないゲーム: …時間まで", "没有该数据的游戏：到 … 小时", "沒有該資料的遊戲：到 … 小時", "이 정보가 없는 게임: …시간까지", "ألعاب بلا هذه المعلومة: حتى … ساعة", "जिनकी यह जानकारी नहीं: … घंटे तक"),
    "plan_remember": (
        "Remember finished games, also after a restart", "Fertige Spiele merken, auch nach einem Neustart", "Retenir les jeux terminés, même après un redémarrage", "Recordar los juegos terminados, también tras reiniciar",
        "Ricorda i giochi finiti, anche dopo un riavvio", "Lembrar jogos concluídos, também após reiniciar", "Klare games onthouden, ook na een herstart", "Pamiętaj ukończone gry, także po restarcie",
        "Запоминать готовые игры, и после перезапуска", "Пам'ятати готові ігри, і після перезапуску", "Biten oyunları yeniden başlatınca da hatırla", "終わったゲームを再起動後も覚えておく", "记住已完成的游戏，重启后也有效",
        "記住已完成的遊戲，重新啟動後也有效", "끝난 게임을 다시 시작한 뒤에도 기억", "تذكر الألعاب المنتهية حتى بعد إعادة التشغيل", "पूरे हुए गेम याद रखें, रीस्टार्ट के बाद भी"),
    "plan_share": (
        "Only this share of the games (%)", "Nur so viele der Spiele (%)", "Seulement cette part des jeux (%)", "Solo esta parte de los juegos (%)", "Solo questa parte dei giochi (%)", "Só esta parte dos jogos (%)",
        "Alleen dit deel van de games (%)", "Tylko ta część gier (%)", "Только эта доля игр (%)", "Лише ця частка ігор (%)", "Oyunların yalnızca bu kadarı (%)", "この割合のゲームだけ（%）", "仅这部分游戏（%）", "僅這部分遊戲（%）",
        "이 비율의 게임만 (%)", "هذه النسبة من الألعاب فقط (%)", "गेम का केवल इतना हिस्सा (%)"),
    "plan_share_hint": (
        "Nobody plays everything they own. The dice pick the games and stay with them.", "Kein Mensch spielt alles, was er besitzt. Der Würfel sucht die Spiele aus und bleibt dabei.",
        "Personne ne joue à tout ce qu'il possède. Les dés choisissent les jeux et s'y tiennent.", "Nadie juega a todo lo que tiene. Los dados eligen los juegos y no cambian.",
        "Nessuno gioca a tutto ciò che possiede. I dadi scelgono i giochi e non cambiano idea.", "Ninguém joga tudo o que tem. Os dados escolhem os jogos e mantêm a escolha.",
        "Niemand speelt alles wat hij heeft. De dobbelsteen kiest de games en blijft daarbij.", "Nikt nie gra we wszystko, co ma. Kostka wybiera gry i trzyma się wyboru.",
        "Никто не играет во всё, что у него есть. Кубик выбирает игры и не меняет выбор.", "Ніхто не грає в усе, що має. Кубик обирає ігри й не змінює вибір.",
        "Kimse sahip olduğu her şeyi oynamaz. Zar oyunları seçer ve seçimine sadık kalır.", "持っているゲームを全部遊ぶ人はいません。サイコロが選び、その選択は変わりません。",
        "没有人会玩遍所有游戏。骰子选出游戏后不会改变。", "沒有人會玩遍所有遊戲。骰子選出遊戲後不會改變。", "가진 게임을 모두 하는 사람은 없습니다. 주사위가 고른 게임은 바뀌지 않습니다.",
        "لا أحد يلعب كل ما يملك. النرد يختار الألعاب ويثبت على اختياره.", "कोई अपने सारे गेम नहीं खेलता। पासा गेम चुनता है और उसी पर टिकता है।"),
    "plan_random_note": (
        "Rolled by a small neural network that learned from real playtimes. Here: half of the games stay below about {middle} h, one in ten gets more than {tenth} h, one in a hundred more than {rare} h.",
        "Gewürfelt von einem kleinen neuronalen Netz, das echte Spielzeiten gelernt hat. Hier: Die Hälfte der Spiele bleibt unter etwa {middle} h, jedes zehnte bekommt mehr als {tenth} h, jedes hundertste mehr als {rare} h.",
        "Tiré par un petit réseau de neurones qui a appris de vrais temps de jeu. Ici : la moitié des jeux reste sous {middle} h environ, un sur dix dépasse {tenth} h, un sur cent {rare} h.",
        "Lo decide una pequeña red neuronal que aprendió de tiempos de juego reales. Aquí: la mitad queda por debajo de unas {middle} h, uno de cada diez supera {tenth} h y uno de cada cien {rare} h.",
        "Estratto da una piccola rete neurale che ha imparato da tempi di gioco reali. Qui: metà dei giochi resta sotto circa {middle} h, uno su dieci supera {tenth} h, uno su cento {rare} h.",
        "Sorteado por uma pequena rede neural que aprendeu com tempos de jogo reais. Aqui: metade fica abaixo de cerca de {middle} h, um em dez passa de {tenth} h, um em cem de {rare} h.",
        "Gegooid door een klein neuraal netwerk dat van echte speeltijden heeft geleerd. Hier: de helft blijft onder ongeveer {middle} u, één op de tien krijgt meer dan {tenth} u, één op de honderd meer dan {rare} u.",
        "Losuje mała sieć neuronowa, która uczyła się na prawdziwych czasach gry. Tutaj: połowa gier zostaje poniżej ok. {middle} h, co dziesiąta dostaje ponad {tenth} h, co setna ponad {rare} h.",
        "Бросает маленькая нейросеть, обученная на настоящем игровом времени. Здесь: половина игр остаётся ниже примерно {middle} ч, каждая десятая получает больше {tenth} ч, каждая сотая больше {rare} ч.",
        "Кидає маленька нейромережа, що вчилася на справжньому ігровому часі. Тут: половина ігор лишається нижче приблизно {middle} год, кожна десята отримує понад {tenth} год, кожна сота понад {rare} год.",
        "Gerçek oynama sürelerinden öğrenen küçük bir sinir ağı zar atar. Burada: oyunların yarısı yaklaşık {middle} saatin altında kalır, onda biri {tenth} saati, yüzde biri {rare} saati aşar.",
        "本物のプレイ時間から学んだ小さなニューラルネットが決めます。ここでは半分のゲームが約{middle}時間未満、10本に1本が{tenth}時間超、100本に1本が{rare}時間超です。",
        "由学习过真实游戏时间的小型神经网络掷出。此处：一半游戏低于约 {middle} 小时，十分之一超过 {tenth} 小时，百分之一超过 {rare} 小时。",
        "由學習過真實遊戲時間的小型神經網路擲出。此處：一半遊戲低於約 {middle} 小時，十分之一超過 {tenth} 小時，百分之一超過 {rare} 小時。",
        "실제 플레이 시간을 학습한 작은 신경망이 정합니다. 여기서는 절반이 약 {middle}시간 미만, 열 개 중 하나가 {tenth}시간 초과, 백 개 중 하나가 {rare}시간 초과입니다.",
        "ترميها شبكة عصبية صغيرة تعلمت من أوقات لعب حقيقية. هنا: يبقى نصف الألعاب دون نحو {middle} ساعة، وتتجاوز واحدة من كل عشر {tenth} ساعة، وواحدة من كل مئة {rare} ساعة.",
        "असली प्लेटाइम से सीखा एक छोटा न्यूरल नेटवर्क पासा फेंकता है। यहाँ: आधे गेम लगभग {middle} घंटे से नीचे रहते हैं, दस में एक {tenth} घंटे से ऊपर, सौ में एक {rare} घंटे से ऊपर।"),
    "plan_then_wait": (
        "Next block only when all are finished", "Nächster Block erst, wenn alle fertig sind", "Bloc suivant seulement quand tout est fini", "El siguiente bloque solo cuando todos acaben", "Blocco successivo solo quando tutti hanno finito",
        "Próximo bloco só quando todos terminarem", "Volgend blok pas als alles klaar is", "Następny blok dopiero, gdy wszystkie skończą", "Следующий блок, только когда все готовы", "Наступний блок, лише коли всі готові",
        "Sonraki blok ancak hepsi bitince", "全部終わってから次のブロック", "全部完成后才开始下一区块", "全部完成後才開始下一區塊", "모두 끝난 뒤에 다음 블록", "الكتلة التالية بعد انتهاء الجميع فقط", "सब पूरे होने पर ही अगला ब्लॉक"),
    "plan_then_fill": (
        "Next block uses free places at once", "Nächster Block nutzt freie Plätze sofort", "Le bloc suivant prend tout de suite les places libres", "El siguiente bloque usa ya las plazas libres", "Il blocco successivo usa subito i posti liberi",
        "O próximo bloco já usa as vagas livres", "Volgend blok gebruikt vrije plaatsen meteen", "Następny blok od razu zajmuje wolne miejsca", "Следующий блок сразу занимает свободные места", "Наступний блок одразу займає вільні місця",
        "Sonraki blok boş yerleri hemen kullanır", "空きがあれば次のブロックもすぐ始める", "下一区块立即使用空位", "下一區塊立即使用空位", "빈자리가 있으면 다음 블록도 바로", "الكتلة التالية تستخدم الأماكن الفارغة فورًا", "अगला ब्लॉक खाली जगह तुरंत ले"),
    "plan_up": (
        "Move block up", "Block nach oben", "Monter le bloc", "Subir bloque", "Sposta su il blocco", "Mover bloco para cima", "Blok omhoog", "Blok w górę", "Блок выше", "Блок вище", "Bloğu yukarı taşı", "ブロックを上へ",
        "区块上移", "區塊上移", "블록 위로", "نقل الكتلة لأعلى", "ब्लॉक ऊपर करें"),
    "plan_down": (
        "Move block down", "Block nach unten", "Descendre le bloc", "Bajar bloque", "Sposta giù il blocco", "Mover bloco para baixo", "Blok omlaag", "Blok w dół", "Блок ниже", "Блок нижче", "Bloğu aşağı taşı", "ブロックを下へ",
        "区块下移", "區塊下移", "블록 아래로", "نقل الكتلة لأسفل", "ब्लॉक नीचे करें"),
    "plan_drop": (
        "Remove block", "Block entfernen", "Retirer le bloc", "Quitar bloque", "Rimuovi blocco", "Remover bloco", "Blok verwijderen", "Usuń blok", "Убрать блок", "Прибрати блок", "Bloğu kaldır", "ブロックを外す", "移除区块",
        "移除區塊", "블록 제거", "إزالة الكتلة", "ब्लॉक हटाएँ"),
    "plan_add": (
        "+ Next block", "+ Nächster Block", "+ Bloc suivant", "+ Siguiente bloque", "+ Blocco successivo", "+ Próximo bloco", "+ Volgend blok", "+ Następny blok", "+ Следующий блок", "+ Наступний блок", "+ Sonraki blok",
        "+ 次のブロック", "+ 下一区块", "+ 下一區塊", "+ 다음 블록", "+ الكتلة التالية", "+ अगला ब्लॉक"),
    "plan_roll": (
        "Roll the dice again", "Neu würfeln", "Relancer les dés", "Tirar los dados otra vez", "Rilancia i dadi", "Rolar os dados de novo", "Opnieuw gooien", "Rzuć jeszcze raz", "Бросить кубик ещё раз", "Кинути кубик ще раз",
        "Zarı yeniden at", "もう一度サイコロを振る", "重新掷骰", "重新擲骰", "다시 주사위 굴리기", "ارمِ النرد مجددًا", "फिर से पासा फेंकें"),
    "plan_roll_ask": (
        "Every game gets new random hours. The old ones are gone for good. Go ahead?", "Jedes Spiel bekommt neue zufällige Stunden. Die alten sind dann weg. Weiter?", "Chaque jeu reçoit de nouvelles heures au hasard. Les anciennes sont perdues. Continuer ?",
        "Cada juego recibe nuevas horas al azar. Las anteriores se pierden. ¿Continuar?", "Ogni gioco riceve nuove ore a caso. Quelle vecchie vanno perse. Continuare?", "Cada jogo recebe novas horas ao acaso. As antigas se perdem. Continuar?",
        "Elke game krijgt nieuwe willekeurige uren. De oude zijn dan weg. Doorgaan?", "Każda gra dostanie nowe losowe godziny. Stare przepadną. Kontynuować?", "Каждая игра получит новые случайные часы. Старые пропадут. Продолжить?",
        "Кожна гра отримає нові випадкові години. Старі зникнуть. Продовжити?", "Her oyun yeni rastgele saatler alır. Eskileri silinir. Devam edilsin mi?", "すべてのゲームに新しいランダムな時間が付き、前の値は戻せません。続けますか？",
        "每款游戏都会得到新的随机小时数，旧的将无法恢复。继续吗？", "每款遊戲都會得到新的隨機小時數，舊的將無法復原。繼續嗎？", "모든 게임에 새로운 무작위 시간이 정해지고 이전 값은 사라집니다. 계속할까요?",
        "ستحصل كل لعبة على ساعات عشوائية جديدة وتضيع القديمة نهائيًا. هل تتابع؟", "हर गेम को नए यादृच्छिक घंटे मिलेंगे, पुराने हमेशा के लिए चले जाएँगे। आगे बढ़ें?"),
    "plan_rolled": (
        "New dice: every game has new random hours.", "Neu gewürfelt: Jedes Spiel hat neue zufällige Stunden.", "Dés relancés : chaque jeu a de nouvelles heures.", "Dados tirados: cada juego tiene nuevas horas.", "Dadi rilanciati: ogni gioco ha nuove ore.",
        "Dados rolados: cada jogo tem novas horas.", "Opnieuw gegooid: elke game heeft nieuwe uren.", "Rzucone: każda gra ma nowe godziny.", "Кубик брошен: у каждой игры новые часы.", "Кубик кинуто: у кожної гри нові години.",
        "Zar atıldı: her oyunun yeni saatleri var.", "振り直しました。全ゲームの時間が新しくなりました。", "已重新掷骰：每款游戏都有新的小时数。", "已重新擲骰：每款遊戲都有新的小時數。", "다시 굴렸습니다. 모든 게임의 시간이 새로 정해졌습니다.",
        "رُمي النرد: لكل لعبة ساعات جديدة.", "पासा फिर फेंका: हर गेम के नए घंटे हैं।"),
    "plan_sides": (
        "What counts as paid", "Was als gekauft zählt", "Ce qui compte comme payant", "Qué cuenta como de pago", "Che cosa conta come a pagamento", "O que conta como pago", "Wat als betaald telt", "Co liczy się jako płatne",
        "Что считается платным", "Що вважається платним", "Neler ücretli sayılır", "有料とみなすもの", "哪些算付费", "哪些算付費", "유료로 치는 게임", "ما يُحسب مدفوعًا", "किसे पेड माना जाए"),
    "plan_whole": (
        "For the whole plan", "Gilt für den ganzen Plan", "Pour tout le plan", "Para todo el plan", "Per tutto il piano", "Para o plano inteiro", "Voor het hele plan", "Dla całego planu", "Для всего плана", "Для всього плану",
        "Planın tamamı için", "プラン全体", "对整个计划生效", "對整個計畫生效", "계획 전체", "للخطة كلها", "पूरी योजना के लिए"),
    "plan_facts": (
        "Prices and playthrough times", "Preise und Durchspielzeiten", "Prix et durées de jeu", "Precios y duraciones", "Prezzi e durate", "Preços e durações", "Prijzen en speelduur", "Ceny i czasy przejścia", "Цены и время прохождения",
        "Ціни й час проходження", "Fiyatlar ve bitirme süreleri", "価格とクリア時間", "价格与通关时间", "價格與通關時間", "가격과 클리어 시간", "الأسعار وأوقات الإنهاء", "कीमतें और पूरा करने का समय"),
    "plan_care": (
        "What stays out, and protection", "Was draußen bleibt, und Schutz", "Exclusions et protection", "Lo que queda fuera y protección", "Esclusioni e protezione", "O que fica de fora e proteção", "Wat erbuiten blijft, en bescherming",
        "Wykluczenia i ochrona", "Исключения и защита", "Винятки й захист", "Dışarıda kalanlar ve koruma", "除外と保護", "排除与保护", "排除與保護", "제외와 보호", "المستثنى والحماية", "क्या बाहर रहे, और सुरक्षा"),
    "plan_warn_list": (
        "This playlist no longer exists, so this block runs nothing.", "Diese Playlist gibt es nicht mehr, der Block lässt also nichts laufen.", "Cette playlist n'existe plus : ce bloc ne lance rien.", "Esta lista ya no existe, así que el bloque no ejecuta nada.",
        "Questa playlist non esiste più, quindi il blocco non avvia nulla.", "Esta playlist não existe mais, então o bloco não roda nada.", "Deze playlist bestaat niet meer, dus dit blok draait niets.", "Tej playlisty już nie ma, więc blok nic nie uruchomi.",
        "Этого плейлиста больше нет, блок ничего не запустит.", "Цього плейлиста більше немає, блок нічого не запустить.", "Bu liste artık yok, bu blok hiçbir şey çalıştırmaz.", "このプレイリストはもうないため、何も動きません。",
        "该播放列表已不存在，此区块不会运行任何游戏。", "該播放清單已不存在，此區塊不會執行任何遊戲。", "이 플레이리스트가 없어져서 이 블록은 아무것도 실행하지 않습니다.", "لم تعد هذه القائمة موجودة، لذا لا تشغّل الكتلة شيئًا.", "यह प्लेलिस्ट अब नहीं है, इसलिए ब्लॉक कुछ नहीं चलाता।"),
    "plan_warn_never": (
        "The block before runs until you stop it, so this one never gets its turn.", "Der Block davor läuft, bis du stoppst. Dieser hier kommt also nie dran.", "Le bloc précédent tourne jusqu'à votre arrêt : celui-ci ne passera jamais.",
        "El bloque anterior sigue hasta que lo detengas, así que a este nunca le toca.", "Il blocco prima gira finché non lo fermi: questo non arriverà mai.", "O bloco anterior roda até você parar, então este nunca chega a vez.",
        "Het blok hiervoor draait tot je stopt, dus dit komt nooit aan de beurt.", "Poprzedni blok działa, aż zatrzymasz, więc na ten nigdy nie przyjdzie kolej.", "Предыдущий блок идёт, пока не остановите, до этого очередь не дойдёт.",
        "Попередній блок іде, доки не зупините, до цього черга не дійде.", "Önceki blok sen durdurana kadar çalışır, buna hiç sıra gelmez.", "前のブロックは止めるまで動くため、このブロックの番は来ません。", "前一区块会一直运行到你停止，因此轮不到这个区块。",
        "前一區塊會一直執行到你停止，因此輪不到這個區塊。", "앞 블록이 멈출 때까지 계속되므로 이 블록 차례는 오지 않습니다.", "الكتلة السابقة تعمل حتى توقفها، فلن يأتي دور هذه أبدًا.", "पिछला ब्लॉक आपके रोकने तक चलता है, इसलिए इसकी बारी कभी नहीं आती।"),
    "plan_say_hours": (
        "until every game has {hours} h", "bis jedes Spiel {hours} h hat", "jusqu'à {hours} h par jeu", "hasta {hours} h por juego", "fino a {hours} h per gioco", "até {hours} h por jogo", "tot elke game {hours} u heeft", "aż każda gra ma {hours} h",
        "пока у каждой не будет {hours} ч", "доки кожна матиме {hours} год", "her oyun {hours} saate ulaşana kadar", "各{hours}時間まで", "直到每款 {hours} 小时", "直到每款 {hours} 小時", "게임마다 {hours}시간까지", "حتى تبلغ كل لعبة {hours} ساعة", "हर गेम के {hours} घंटे तक"),
    "plan_say_random": (
        "random, {low} to {high} h", "zufällig, {low} bis {high} h", "au hasard, de {low} à {high} h", "al azar, de {low} a {high} h", "a caso, da {low} a {high} h", "ao acaso, de {low} a {high} h", "willekeurig, {low} tot {high} u", "losowo, {low} do {high} h",
        "случайно, от {low} до {high} ч", "випадково, від {low} до {high} год", "rastgele, {low} ile {high} saat arası", "ランダム、{low}～{high}時間", "随机，{low} 到 {high} 小时", "隨機，{low} 到 {high} 小時", "무작위, {low}~{high}시간", "عشوائي، من {low} إلى {high} ساعة", "यादृच्छिक, {low} से {high} घंटे"),
    "plan_say_each": (
        "{hours} h each", "je {hours} h", "{hours} h chacun", "{hours} h cada uno", "{hours} h ciascuno", "{hours} h cada", "elk {hours} u", "po {hours} h", "по {hours} ч", "по {hours} год", "her biri {hours} saat", "各{hours}時間", "各 {hours} 小时", "各 {hours} 小時",
        "각 {hours}시간", "{hours} ساعة لكل لعبة", "हर एक {hours} घंटे"),
    "plan_say_price": (
        "until {goal} € per hour", "bis {goal} € pro Stunde", "jusqu'à {goal} € par heure", "hasta {goal} € por hora", "fino a {goal} € all'ora", "até {goal} € por hora", "tot € {goal} per uur", "aż do {goal} € za godzinę", "до {goal} € за час",
        "до {goal} € за годину", "saat başına {goal} € olana kadar", "1時間{goal}€まで", "直到每小时 {goal} €", "直到每小時 {goal} €", "시간당 {goal}€까지", "حتى {goal} € لكل ساعة", "{goal} € प्रति घंटा तक"),
    "plan_say_combo": (
        "until {goal} € per hour, without a price {hours} h", "bis {goal} € pro Stunde, ohne Preis {hours} h", "jusqu'à {goal} € par heure, sans prix {hours} h", "hasta {goal} € por hora, sin precio {hours} h", "fino a {goal} € all'ora, senza prezzo {hours} h",
        "até {goal} € por hora, sem preço {hours} h", "tot € {goal} per uur, zonder prijs {hours} u", "aż do {goal} € za godzinę, bez ceny {hours} h", "до {goal} € за час, без цены {hours} ч", "до {goal} € за годину, без ціни {hours} год",
        "saat başına {goal} €, fiyatsızlar {hours} saat", "1時間{goal}€まで、価格なしは{hours}時間", "直到每小时 {goal} €，无价格 {hours} 小时", "直到每小時 {goal} €，無價格 {hours} 小時", "시간당 {goal}€까지, 가격 없으면 {hours}시간", "حتى {goal} € لكل ساعة، وبلا سعر {hours} ساعة",
        "{goal} € प्रति घंटा तक, बिना कीमत {hours} घंटे"),
    "plan_say_beat": (
        "until the playthrough time ({factor} %)", "bis zur Durchspielzeit ({factor} %)", "jusqu'à la durée du jeu ({factor} %)", "hasta la duración del juego ({factor} %)", "fino alla durata del gioco ({factor}%)", "até a duração do jogo ({factor}%)",
        "tot de speelduur ({factor}%)", "do czasu przejścia ({factor}%)", "до времени прохождения ({factor} %)", "до часу проходження ({factor} %)", "bitirme süresine kadar (%{factor})", "クリア時間まで（{factor}%）", "直到通关时间（{factor}%）", "直到通關時間（{factor}%）",
        "클리어 시간까지 ({factor}%)", "حتى وقت الإنهاء ({factor}%)", "पूरा करने के समय तक ({factor}%)"),
    "plan_say_touch": (
        "{minutes} min each", "je {minutes} Min.", "{minutes} min chacun", "{minutes} min cada uno", "{minutes} min ciascuno", "{minutes} min cada", "elk {minutes} min", "po {minutes} min", "по {minutes} мин", "по {minutes} хв", "her biri {minutes} dk", "各{minutes}分",
        "各 {minutes} 分钟", "各 {minutes} 分鐘", "각 {minutes}분", "{minutes} دقيقة لكل لعبة", "हर एक {minutes} मिनट"),
    "plan_say_list": (
        "as the playlist says", "wie in der Playlist", "comme dans la playlist", "como en la lista", "come nella playlist", "como na playlist", "zoals in de playlist", "jak w playliście", "как в плейлисте", "як у плейлисті", "listedeki gibi", "プレイリストどおり", "按播放列表",
        "按播放清單", "플레이리스트대로", "كما في القائمة", "प्लेलिस्ट के अनुसार"),
    "plan_say_endless": (
        "until you stop it", "bis du stoppst", "jusqu'à votre arrêt", "hasta que lo detengas", "finché non lo fermi", "até você parar", "tot je stopt", "aż zatrzymasz", "пока не остановите", "доки не зупините", "sen durdurana kadar", "止めるまで", "直到你停止", "直到你停止",
        "멈출 때까지", "حتى توقفها", "आपके रोकने तक"),
    "plan_started": (
        "Plan “{name}”: {count} games, {slots} at the same time. {blocks}", "Plan „{name}“: {count} Spiele, {slots} gleichzeitig. {blocks}", "Plan « {name} » : {count} jeux, {slots} à la fois. {blocks}", "Plan «{name}»: {count} juegos, {slots} a la vez. {blocks}",
        "Piano «{name}»: {count} giochi, {slots} insieme. {blocks}", "Plano “{name}”: {count} jogos, {slots} ao mesmo tempo. {blocks}", "Plan “{name}”: {count} games, {slots} tegelijk. {blocks}", "Plan „{name}”: {count} gier, {slots} naraz. {blocks}",
        "План «{name}»: игр {count}, одновременно {slots}. {blocks}", "План «{name}»: ігор {count}, одночасно {slots}. {blocks}", "“{name}” planı: {count} oyun, aynı anda {slots}. {blocks}", "プラン「{name}」: {count}本、同時に{slots}本。{blocks}",
        "计划“{name}”：{count} 款游戏，同时 {slots} 款。{blocks}", "計畫「{name}」：{count} 款遊戲，同時 {slots} 款。{blocks}", "계획 “{name}”: 게임 {count}개, 동시에 {slots}개. {blocks}", "الخطة «{name}»: {count} لعبة، {slots} في الوقت نفسه. {blocks}", "योजना “{name}”: {count} गेम, एक साथ {slots}। {blocks}"),
    "plan_head_now": (
        "Now: {name} ({n})", "Jetzt: {name} ({n})", "Maintenant : {name} ({n})", "Ahora: {name} ({n})", "Ora: {name} ({n})", "Agora: {name} ({n})", "Nu: {name} ({n})", "Teraz: {name} ({n})", "Сейчас: {name} ({n})", "Зараз: {name} ({n})", "Şimdi: {name} ({n})", "いま: {name}（{n}）",
        "现在：{name}（{n}）", "現在：{name}（{n}）", "지금: {name} ({n})", "الآن: {name} ({n})", "अभी: {name} ({n})"),
    "plan_head_later": (
        "Afterwards: {name} ({n})", "Danach: {name} ({n})", "Ensuite : {name} ({n})", "Después: {name} ({n})", "Dopo: {name} ({n})", "Depois: {name} ({n})", "Daarna: {name} ({n})", "Potem: {name} ({n})", "Потом: {name} ({n})", "Потім: {name} ({n})", "Sonra: {name} ({n})",
        "その後: {name}（{n}）", "之后：{name}（{n}）", "之後：{name}（{n}）", "그다음: {name} ({n})", "بعد ذلك: {name} ({n})", "उसके बाद: {name} ({n})"),
    "plan_boom_options": (
        "Options of the self-destruct mode", "Optionen der Selbstzerstörung", "Options du mode autodestruction", "Opciones del modo de autodestrucción", "Opzioni della modalità autodistruzione", "Opções do modo de autodestruição", "Opties van de zelfvernietiging",
        "Opcje trybu samozniszczenia", "Параметры режима самоуничтожения", "Параметри режиму самознищення", "Kendini imha modunun seçenekleri", "自爆モードの設定", "自毁模式选项", "自毀模式選項", "자폭 모드 옵션", "خيارات وضع التدمير الذاتي", "आत्म-विनाश मोड के विकल्प"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
