"""Texts about making room on full drives (v3.4.0), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "room_title": (
        "Make room on full drives", "Platz schaffen auf vollen Laufwerken", "Libérer de la place sur les disques pleins", "Hacer sitio en unidades llenas", "Fare spazio sui dischi pieni", "Liberar espaço em discos cheios", "Ruimte maken op volle schijven", "Zwalnianie miejsca na pełnych dyskach", "Освобождение места на заполненных дисках", "Звільнення місця на заповнених дисках", "Dolu sürücülerde yer aç", "空きの少ないドライブを空ける", "为快满的硬盘腾出空间", "為快滿的硬碟騰出空間", "가득 찬 드라이브 공간 확보", "توفير مساحة على الأقراص الممتلئة", "भरी ड्राइव पर जगह बनाएँ"),
    "room_hint": (
        "Shows for every drive which installed games could go: large ones you have not really played for a long time. Steam notes idled games as played, so the program takes its own idling off first. It only suggests: games are uninstalled by Steam, after Steam has asked you. Idling needs no installed game.",
        "Zeigt je Laufwerk, welche installierten Spiele weg könnten: große, die du lange nicht wirklich gespielt hast. Steam hält geidlete Spiele für gespielt, deshalb rechnet das Programm sein eigenes Idlen vorher heraus. Es schlägt nur vor: Deinstallieren tut Steam, und zwar erst nach Steams eigener Rückfrage. Zum Idlen muss kein Spiel installiert sein.",
        "Montre pour chaque disque quels jeux installés pourraient partir : les gros auxquels tu n'as pas vraiment joué depuis longtemps. Steam considère les jeux laissés en idle comme joués, le programme retire donc d'abord son propre idle. Il ne fait que proposer : c'est Steam qui désinstalle, après te l'avoir demandé. L'idle n'a besoin d'aucun jeu installé.",
        "Muestra en cada unidad qué juegos instalados podrían irse: los grandes a los que hace mucho que no juegas de verdad. Steam da por jugados los juegos en idle, así que el programa descuenta antes su propio idle. Solo propone: desinstala Steam, después de preguntarte. Para el idle no hace falta tener ningún juego instalado.",
        "Mostra per ogni disco quali giochi installati potrebbero andare via: quelli grandi a cui non giochi davvero da molto tempo. Steam considera giocati i giochi in idle, quindi il programma toglie prima il proprio idle. Propone soltanto: a disinstallare è Steam, dopo avertelo chiesto. Per l'idle non serve alcun gioco installato.",
        "Mostra em cada disco quais jogos instalados poderiam sair: os grandes que você não joga de verdade há muito tempo. O Steam considera jogados os jogos em idle, por isso o programa desconta antes o próprio idle. Ele só sugere: quem desinstala é o Steam, depois de perguntar a você. O idle não precisa de nenhum jogo instalado.",
        "Toont per schijf welke geïnstalleerde games weg zouden kunnen: grote die je al lang niet echt hebt gespeeld. Steam ziet geïdlede games als gespeeld, dus haalt het programma eerst zijn eigen idlen eraf. Het stelt alleen voor: Steam verwijdert, en pas nadat Steam het je heeft gevraagd. Voor idlen hoeft geen game geïnstalleerd te zijn.",
        "Pokazuje dla każdego dysku, które zainstalowane gry mogłyby zniknąć: duże, w które od dawna naprawdę nie grasz. Steam uznaje gry z idlingu za grane, więc program najpierw odlicza własny idling. Tylko proponuje: odinstalowuje Steam, i to dopiero po własnym pytaniu. Do idlingu żadna gra nie musi być zainstalowana.",
        "Показывает для каждого диска, какие установленные игры можно убрать: большие, в которые вы давно по-настоящему не играли. Steam считает игры с айдлом сыгранными, поэтому программа сначала вычитает собственный айдл. Она только предлагает: удаляет игры Steam, и только после своего вопроса. Для айдла устанавливать игру не нужно.",
        "Показує для кожного диска, які встановлені ігри можна прибрати: великі, у які ви давно по-справжньому не грали. Steam вважає ігри з айдлом зіграними, тому програма спершу віднімає власний айдл. Вона лише пропонує: видаляє ігри Steam, і лише після власного запитання. Для айдлу встановлювати гру не потрібно.",
        "Her sürücü için hangi yüklü oyunların gidebileceğini gösterir: uzun zamandır gerçekten oynamadığınız büyük oyunlar. Steam idle edilen oyunları oynanmış sayar; program bu yüzden önce kendi idle süresini düşer. Yalnızca önerir: oyunları Steam, size sorduktan sonra kaldırır. Idle için hiçbir oyunun yüklü olması gerekmez.",
        "ドライブごとに、消してもよさそうなインストール済みゲームを表示します。長いあいだ実際には遊んでいない、大きなゲームです。Steam は放置したゲームも遊んだと記録するため、まずこのプログラムの放置分を差し引きます。行うのは提案だけで、アンインストールは Steam が確認したうえで行います。放置にゲームのインストールは必要ありません。",
        "显示每个硬盘上哪些已安装的游戏可以删掉：体积大、而且你很久没有真正玩过的游戏。Steam 会把挂机的游戏记为玩过，所以程序会先扣除自己的挂机时间。程序只给出建议：卸载由 Steam 完成，并且 Steam 会先询问你。挂机不需要安装游戏。",
        "顯示每個硬碟上哪些已安裝的遊戲可以刪掉：體積大、而且你很久沒有真正玩過的遊戲。Steam 會把掛機的遊戲記為玩過，所以程式會先扣除自己的掛機時間。程式只提出建議：解除安裝由 Steam 完成，而且 Steam 會先詢問你。掛機不需要安裝遊戲。",
        "드라이브마다 지워도 될 만한 설치된 게임을 보여 줍니다. 오랫동안 실제로 플레이하지 않은 큰 게임입니다. Steam은 방치한 게임도 플레이한 것으로 기록하므로 프로그램이 자신의 방치 시간을 먼저 뺍니다. 제안만 할 뿐이며, 제거는 Steam이 직접 물어본 뒤에 합니다. 방치에는 게임 설치가 필요 없습니다.",
        "يعرض لكل قرص الألعاب المثبتة التي يمكن الاستغناء عنها: الكبيرة التي لم تلعبها فعلًا منذ مدة طويلة. يعدّ Steam الألعاب المشغّلة في الخمول كأنها لُعبت، لذلك يخصم البرنامج أولًا خموله الخاص. هو يقترح فقط: من يزيل الألعاب هو Steam وبعد أن يسألك. ولا يحتاج الخمول إلى لعبة مثبتة.",
        "हर ड्राइव के लिए दिखाता है कि कौन-से इंस्टॉल किए गेम हट सकते हैं: बड़े गेम जिन्हें आपने लंबे समय से सच में नहीं खेला। Steam आइडल किए गेम को खेला हुआ मानता है, इसलिए प्रोग्राम पहले अपना आइडल समय घटाता है। यह सिर्फ़ सुझाव देता है: गेम Steam हटाता है, और वह भी आपसे पूछने के बाद। आइडल करने के लिए गेम का इंस्टॉल होना ज़रूरी नहीं।"),
    "room_on": (
        "Watch the drives and tell me when one is nearly full", "Laufwerke beobachten und Bescheid sagen, wenn eins fast voll ist", "Surveiller les disques et me prévenir quand l'un est presque plein", "Vigilar las unidades y avisarme cuando una esté casi llena", "Controllare i dischi e avvisarmi quando uno è quasi pieno", "Vigiar os discos e me avisar quando um estiver quase cheio", "Schijven in de gaten houden en melden als er een bijna vol is", "Obserwuj dyski i daj znać, gdy któryś jest prawie pełny", "Следить за дисками и сообщать, когда какой-то почти заполнен", "Стежити за дисками й повідомляти, коли якийсь майже заповнений", "Sürücüleri izle ve biri dolmak üzereyken haber ver", "ドライブを見守り、残りが少なくなったら知らせる", "监视硬盘，快满时通知我", "監看硬碟，快滿時通知我", "드라이브를 지켜보다가 거의 차면 알리기", "راقب الأقراص وأخبرني عندما يوشك أحدها على الامتلاء", "ड्राइव पर नज़र रखे और कोई लगभग भर जाए तो बताए"),
    "room_mode": (
        "A drive counts as nearly full", "Ein Laufwerk gilt als fast voll", "Un disque est presque plein", "Una unidad está casi llena", "Un disco è quasi pieno", "Um disco está quase cheio", "Een schijf is bijna vol", "Dysk jest prawie pełny", "Диск считается почти заполненным", "Диск вважається майже заповненим", "Bir sürücü ne zaman dolmak üzere sayılır", "残りが少ないとみなす条件", "硬盘何时算快满", "硬碟何時算快滿", "드라이브가 거의 찼다고 보는 기준", "يُعد القرص شبه ممتلئ", "ड्राइव कब लगभग भरी मानी जाए"),
    "room_mode_gb": (
        "below a number of GB", "unter einer Anzahl GB", "sous un nombre de Go", "por debajo de unos GB", "sotto un numero di GB", "abaixo de um número de GB", "onder een aantal GB", "poniżej liczby GB", "меньше числа ГБ", "менше числа ГБ", "belirli bir GB altında", "指定した GB 未満", "低于指定的 GB", "低於指定的 GB", "지정한 GB 미만", "تحت عدد من GB", "तय GB से कम"),
    "room_mode_percent": (
        "below a share of the drive", "unter einem Anteil des Laufwerks", "sous une part du disque", "por debajo de una parte de la unidad", "sotto una quota del disco", "abaixo de uma parte do disco", "onder een deel van de schijf", "poniżej części dysku", "меньше доли диска", "менше частки диска", "sürücünün bir oranının altında", "ドライブの割合で指定", "低于硬盘的一定比例", "低於硬碟的一定比例", "드라이브의 일정 비율 미만", "تحت نسبة من القرص", "ड्राइव के तय हिस्से से कम"),
    "room_gb": (
        "Tell me below … GB free", "Melden unter … GB frei", "Prévenir sous … Go libres", "Avisar con menos de … GB libres", "Avvisare sotto … GB liberi", "Avisar abaixo de … GB livres", "Melden onder … GB vrij", "Powiadom poniżej … GB wolnego", "Сообщать, если свободно меньше … ГБ", "Повідомляти, якщо вільно менше … ГБ", "… GB boş alanın altında haber ver", "空きが … GB 未満になったら知らせる", "剩余少于 … GB 时通知", "剩餘少於 … GB 時通知", "여유 공간이 … GB 미만이면 알리기", "أخبرني عند أقل من … GB متاحة", "… GB से कम खाली होने पर बताए"),
    "room_percent": (
        "Tell me below … percent free", "Melden unter … Prozent frei", "Prévenir sous … % libres", "Avisar con menos del … % libre", "Avvisare sotto il … % libero", "Avisar abaixo de … % livre", "Melden onder … procent vrij", "Powiadom poniżej … procent wolnego", "Сообщать, если свободно меньше … процентов", "Повідомляти, якщо вільно менше … відсотків", "Yüzde … boş alanın altında haber ver", "空きが … % 未満になったら知らせる", "剩余少于百分之 … 时通知", "剩餘少於百分之 … 時通知", "여유 공간이 … % 미만이면 알리기", "أخبرني عند أقل من … بالمئة متاحة", "… प्रतिशत से कम खाली होने पर बताए"),
    "room_goal": (
        "So many GB should be free in the end", "So viele GB sollen am Ende frei sein", "Nombre de Go libres à atteindre", "GB que deben quedar libres al final", "GB che devono restare liberi alla fine", "GB que devem ficar livres no final", "Zoveel GB moet er uiteindelijk vrij zijn", "Tyle GB ma być na końcu wolne", "Сколько ГБ должно стать свободно", "Скільки ГБ має стати вільно", "Sonunda boş olması gereken GB", "最終的に空けたい GB", "最终应空出的 GB", "最終應空出的 GB", "최종 여유 공간 목표(GB)", "عدد GB المطلوب توفيرها في النهاية", "आख़िर में इतने GB खाली होने चाहिए"),
    "room_goal_hint": (
        "The program marks only as many games as are needed for this. On small drives it asks for 90 percent at most.",
        "Das Programm markiert nur so viele Spiele, wie dafür nötig sind. Bei kleinen Laufwerken verlangt es höchstens 90 Prozent.",
        "Le programme ne marque que le nombre de jeux nécessaire. Sur les petits disques, il demande 90 % au maximum.",
        "El programa solo marca los juegos necesarios para ello. En unidades pequeñas pide como mucho el 90 %.",
        "Il programma segna solo i giochi necessari. Sui dischi piccoli chiede al massimo il 90 %.",
        "O programa marca só os jogos necessários para isso. Em discos pequenos ele pede no máximo 90 %.",
        "Het programma markeert alleen zoveel games als daarvoor nodig zijn. Op kleine schijven vraagt het hooguit 90 procent.",
        "Program zaznacza tylko tyle gier, ile do tego potrzeba. Na małych dyskach wymaga najwyżej 90 procent.",
        "Программа отмечает лишь столько игр, сколько для этого нужно. На маленьких дисках она требует не больше 90 процентов.",
        "Програма позначає лише стільки ігор, скільки для цього потрібно. На малих дисках вона вимагає щонайбільше 90 відсотків.",
        "Program yalnızca bunun için gereken kadar oyunu işaretler. Küçük sürücülerde en fazla yüzde 90 ister.",
        "必要な分のゲームだけに印を付けます。小さなドライブでは最大 90 % までにします。",
        "程序只标记达到目标所需的游戏。对于小硬盘，最多要求 90%。",
        "程式只標記達到目標所需的遊戲。對於小硬碟，最多要求 90%。",
        "이 목표에 필요한 만큼의 게임만 표시합니다. 작은 드라이브에서는 최대 90 %까지만 요구합니다.",
        "يحدد البرنامج فقط العدد اللازم من الألعاب لذلك. وفي الأقراص الصغيرة يطلب 90 بالمئة على الأكثر.",
        "प्रोग्राम सिर्फ़ उतने गेम चुनता है जितने इसके लिए ज़रूरी हैं। छोटी ड्राइव पर यह ज़्यादा से ज़्यादा 90 प्रतिशत माँगता है।"),
    "room_order": (
        "Suggest first", "Zuerst vorschlagen", "Proposer d'abord", "Proponer primero", "Proporre per primi", "Sugerir primeiro", "Eerst voorstellen", "Najpierw proponuj", "Предлагать сначала", "Пропонувати спочатку", "Önce öner", "先に提案するもの", "优先建议", "優先建議", "먼저 제안할 게임", "اقترح أولًا", "पहले सुझाए"),
    "room_order_mix": (
        "Large and long not played", "Groß und lange nicht gespielt", "Gros et plus joués depuis longtemps", "Grandes y sin jugar hace mucho", "Grandi e non giocati da tempo", "Grandes e sem jogar há muito tempo", "Groot en lang niet gespeeld", "Duże i dawno niegrane", "Большие и давно не игранные", "Великі й давно не грані", "Büyük ve uzun süredir oynanmamış", "大きくて長く遊んでいない", "体积大且久未玩", "體積大且久未玩", "크고 오래 안 한 게임", "الكبيرة التي لم تُلعب منذ مدة", "बड़े और लंबे समय से न खेले"),
    "room_order_old": (
        "Longest not played", "Am längsten nicht gespielt", "Plus joués depuis le plus longtemps", "Más tiempo sin jugar", "Non giocati da più tempo", "Há mais tempo sem jogar", "Langst niet gespeeld", "Najdawniej grane", "Дольше всего не игранные", "Найдовше не грані", "En uzun süredir oynanmamış", "最も長く遊んでいない", "最久未玩", "最久未玩", "가장 오래 안 한 게임", "الأطول مدة دون لعب", "सबसे लंबे समय से न खेले"),
    "room_order_size": (
        "The largest", "Die größten", "Les plus gros", "Los más grandes", "I più grandi", "Os maiores", "De grootste", "Największe", "Самые большие", "Найбільші", "En büyükler", "最も大きい", "体积最大", "體積最大", "가장 큰 게임", "الأكبر حجمًا", "सबसे बड़े"),
    "room_order_hours": (
        "Those with the fewest own hours", "Die mit den wenigsten eigenen Stunden", "Ceux avec le moins d'heures jouées", "Los que tienen menos horas propias", "Quelli con meno ore proprie", "Os com menos horas próprias", "Die met de minste eigen uren", "Te z najmniejszą liczbą własnych godzin", "С наименьшим числом своих часов", "З найменшою кількістю власних годин", "En az kendi saatiniz olanlar", "自分のプレイ時間が最も短い", "自己游玩时间最少", "自己遊玩時間最少", "직접 플레이한 시간이 가장 적은 게임", "الأقل من حيث ساعاتك الفعلية", "सबसे कम अपने घंटों वाले"),
    "room_real": (
        "Take my idling off first", "Mein Idlen vorher herausrechnen", "Retirer d'abord mon idle", "Descontar antes mi idle", "Togliere prima il mio idle", "Descontar antes o meu idle", "Mijn idlen eerst eraf halen", "Najpierw odlicz mój idling", "Сначала вычитать мой айдл", "Спершу віднімати мій айдл", "Önce idle süremi düş", "先に放置した分を差し引く", "先扣除我的挂机时间", "先扣除我的掛機時間", "내 방치 시간을 먼저 빼기", "اخصم خمولي أولًا", "पहले मेरा आइडल समय घटाए"),
    "room_real_hint": (
        "Only runs this program has noted can be taken off. Without this, a game idled yesterday counts as played yesterday.",
        "Abziehen lassen sich nur Läufe, die dieses Programm notiert hat. Ohne diese Option gilt ein gestern geidletes Spiel als gestern gespielt.",
        "Seuls les passages notés par ce programme peuvent être retirés. Sans cette option, un jeu en idle hier compte comme joué hier.",
        "Solo se pueden descontar las sesiones que anotó este programa. Sin esto, un juego en idle ayer cuenta como jugado ayer.",
        "Si possono togliere solo le sessioni annotate da questo programma. Senza questa opzione, un gioco in idle ieri vale come giocato ieri.",
        "Só dá para descontar as sessões anotadas por este programa. Sem isso, um jogo em idle ontem conta como jogado ontem.",
        "Alleen sessies die dit programma heeft genoteerd gaan eraf. Zonder deze optie telt een gisteren geïdlede game als gisteren gespeeld.",
        "Odliczyć można tylko sesje zapisane przez ten program. Bez tej opcji gra z wczorajszego idlingu liczy się jako grana wczoraj.",
        "Вычесть можно только сеансы, записанные этой программой. Без этого игра со вчерашним айдлом считается сыгранной вчера.",
        "Відняти можна лише сеанси, записані цією програмою. Без цього гра з учорашнім айдлом вважається зіграною вчора.",
        "Yalnızca bu programın not ettiği oturumlar düşülebilir. Bu seçenek olmadan dün idle edilen oyun dün oynanmış sayılır.",
        "差し引けるのは、このプログラムが記録した分だけです。オフにすると、昨日放置したゲームは昨日遊んだものとして扱われます。",
        "只能扣除本程序记录过的运行。关闭后，昨天挂机的游戏会算作昨天玩过。",
        "只能扣除本程式記錄過的執行。關閉後，昨天掛機的遊戲會算作昨天玩過。",
        "이 프로그램이 기록한 실행만 뺄 수 있습니다. 끄면 어제 방치한 게임이 어제 플레이한 것으로 계산됩니다.",
        "لا يمكن خصم إلا الجلسات التي سجلها هذا البرنامج. من دون هذا الخيار تُعد لعبة خاملة أمس كأنها لُعبت أمس.",
        "सिर्फ़ वही सत्र घटाए जा सकते हैं जो इस प्रोग्राम ने दर्ज किए। इसके बिना कल आइडल किया गेम कल खेला हुआ माना जाता है।"),
    "room_rest": (
        "Games really played in the last … days stay (0 = never mind)", "Spiele, die in den letzten … Tagen wirklich liefen, bleiben (0 = egal)", "Garder les jeux vraiment joués ces … derniers jours (0 = peu importe)", "Se quedan los juegos jugados de verdad en los últimos … días (0 = da igual)", "Restano i giochi davvero giocati negli ultimi … giorni (0 = non importa)", "Ficam os jogos realmente jogados nos últimos … dias (0 = tanto faz)", "Games die de laatste … dagen echt zijn gespeeld blijven (0 = maakt niet uit)", "Zostają gry naprawdę grane w ostatnich … dniach (0 = bez znaczenia)", "Оставлять игры, в которые действительно играли за последние … дней (0 = неважно)", "Залишати ігри, у які справді грали за останні … днів (0 = байдуже)", "Son … günde gerçekten oynanan oyunlar kalsın (0 = fark etmez)", "直近 … 日に実際に遊んだゲームは残す（0 = 気にしない）", "保留最近 … 天真正玩过的游戏（0 = 不限）", "保留最近 … 天真正玩過的遊戲（0 = 不限）", "최근 … 일 안에 실제로 한 게임은 유지 (0 = 상관없음)", "تبقى الألعاب التي لُعبت فعلًا خلال آخر … يوم (0 = لا يهم)", "पिछले … दिनों में सच में खेले गेम रहें (0 = फ़र्क नहीं)"),
    "room_fresh": (
        "Untried games stay for … days after installing or updating", "Noch nie gespielte bleiben … Tage nach Installation oder Update", "Garder les jeux jamais essayés … jours après installation ou mise à jour", "Los no probados se quedan … días tras instalarse o actualizarse", "I giochi mai provati restano … giorni dopo installazione o aggiornamento", "Jogos nunca testados ficam … dias após instalar ou atualizar", "Nooit gespeelde games blijven … dagen na installatie of update", "Nietknięte gry zostają … dni po instalacji lub aktualizacji", "Неопробованные игры остаются … дней после установки или обновления", "Неспробувані ігри лишаються … днів після встановлення чи оновлення", "Denenmemiş oyunlar yükleme veya güncellemeden sonra … gün kalsın", "未プレイのゲームはインストールや更新から … 日間残す", "从未玩过的游戏在安装或更新后保留 … 天", "從未玩過的遊戲在安裝或更新後保留 … 天", "안 해 본 게임은 설치나 업데이트 후 … 일 동안 유지", "تبقى الألعاب غير المجرّبة … يومًا بعد التثبيت أو التحديث", "न आज़माए गेम इंस्टॉल या अपडेट के … दिन बाद तक रहें"),
    "room_hours": (
        "Games with … own hours or more stay (0 = never mind)", "Spiele ab … eigenen Stunden bleiben (0 = egal)", "Garder les jeux à partir de … heures jouées (0 = peu importe)", "Se quedan los juegos con … horas propias o más (0 = da igual)", "Restano i giochi con … ore proprie o più (0 = non importa)", "Ficam os jogos com … horas próprias ou mais (0 = tanto faz)", "Games met … eigen uren of meer blijven (0 = maakt niet uit)", "Zostają gry z co najmniej … własnymi godzinami (0 = bez znaczenia)", "Оставлять игры от … своих часов (0 = неважно)", "Залишати ігри від … власних годин (0 = байдуже)", "En az … saat oynadığım oyunlar kalsın (0 = fark etmez)", "自分で … 時間以上遊んだゲームは残す（0 = 気にしない）", "保留自己玩了 … 小时以上的游戏（0 = 不限）", "保留自己玩了 … 小時以上的遊戲（0 = 不限）", "직접 … 시간 이상 한 게임은 유지 (0 = 상관없음)", "تبقى الألعاب ذات … ساعة فعلية أو أكثر (0 = لا يهم)", "… या ज़्यादा अपने घंटों वाले गेम रहें (0 = फ़र्क नहीं)"),
    "room_min_mb": (
        "Do not suggest games below … MB", "Spiele unter … MB nicht vorschlagen", "Ne pas proposer les jeux de moins de … Mo", "No proponer juegos de menos de … MB", "Non proporre giochi sotto … MB", "Não sugerir jogos abaixo de … MB", "Games onder … MB niet voorstellen", "Nie proponuj gier poniżej … MB", "Не предлагать игры меньше … МБ", "Не пропонувати ігри менші за … МБ", "… MB altındaki oyunları önerme", "… MB 未満のゲームは提案しない", "不建议小于 … MB 的游戏", "不建議小於 … MB 的遊戲", "… MB 미만 게임은 제안하지 않기", "لا تقترح ألعابًا أقل من … MB", "… MB से छोटे गेम न सुझाए"),
    "room_never": (
        "Never suggest these games", "Diese Spiele nie vorschlagen", "Ne jamais proposer ces jeux", "No proponer nunca estos juegos", "Non proporre mai questi giochi", "Nunca sugerir estes jogos", "Deze games nooit voorstellen", "Nigdy nie proponuj tych gier", "Никогда не предлагать эти игры", "Ніколи не пропонувати ці ігри", "Bu oyunları asla önerme", "これらのゲームは提案しない", "从不建议这些游戏", "從不建議這些遊戲", "이 게임은 절대 제안하지 않기", "لا تقترح هذه الألعاب أبدًا", "ये गेम कभी न सुझाए"),
    "room_never_hint": (
        "AppIDs, separated by commas. The list in the window and the phone app have a button for it.",
        "AppIDs, durch Kommas getrennt. In der Liste im Fenster und in der Handy-App gibt es dafür einen Knopf.",
        "AppID séparés par des virgules. La liste dans la fenêtre et l'app mobile ont un bouton pour cela.",
        "AppID separados por comas. La lista de la ventana y la app del móvil tienen un botón para ello.",
        "AppID separati da virgole. L'elenco nella finestra e l'app per telefono hanno un pulsante apposito.",
        "AppIDs separados por vírgulas. A lista na janela e o app do celular têm um botão para isso.",
        "AppID's, gescheiden door komma's. De lijst in het venster en de telefoon-app hebben er een knop voor.",
        "Numery AppID oddzielone przecinkami. Lista w oknie i aplikacja na telefon mają do tego przycisk.",
        "AppID через запятую. В списке в окне и в приложении на телефоне для этого есть кнопка.",
        "AppID через кому. У списку у вікні та в застосунку на телефоні для цього є кнопка.",
        "Virgülle ayrılmış AppID'ler. Penceredeki listede ve telefon uygulamasında bunun için bir düğme var.",
        "AppID をカンマ区切りで入力します。ウィンドウの一覧とスマホアプリにも専用ボタンがあります。",
        "用逗号分隔的 AppID。窗口中的列表和手机应用里都有对应的按钮。",
        "以逗號分隔的 AppID。視窗中的清單和手機應用程式裡都有對應的按鈕。",
        "쉼표로 구분한 AppID입니다. 창의 목록과 휴대폰 앱에도 버튼이 있습니다.",
        "أرقام AppID مفصولة بفواصل. يوجد زر لذلك في قائمة النافذة وفي تطبيق الهاتف.",
        "कॉमा से अलग किए AppID। विंडो की सूची और फ़ोन ऐप में इसके लिए बटन है।"),
    "room_leftovers": (
        "Count what Steam forgot first", "Zuerst zählen, was Steam vergessen hat", "Compter d'abord ce que Steam a oublié", "Contar primero lo que Steam olvidó", "Contare prima ciò che Steam ha dimenticato", "Contar primeiro o que o Steam esqueceu", "Eerst meetellen wat Steam is vergeten", "Najpierw licz to, o czym Steam zapomniał", "Сначала учитывать забытое Steam", "Спершу враховувати забуте Steam", "Önce Steam'in unuttuklarını say", "Steam の消し忘れを先に数える", "先计算 Steam 遗忘的文件", "先計算 Steam 遺忘的檔案", "Steam이 남긴 파일을 먼저 계산", "احسب أولًا ما نسيه Steam", "पहले Steam की भूली फ़ाइलें गिने"),
    "room_leftovers_hint": (
        "Shader cache, workshop files and downloads of games that are no longer installed. They go to the recycle bin under “Leftovers”, then fewer games have to go. Their room is only free once the recycle bin has been emptied.",
        "Shader-Cache, Workshop-Dateien und Downloads von Spielen, die nicht mehr installiert sind. Unter „Reste“ kommen sie in den Papierkorb, dann müssen weniger Spiele weichen. Frei ist ihr Platz erst, wenn der Papierkorb geleert ist.",
        "Cache de shaders, fichiers du Workshop et téléchargements de jeux désinstallés. L'onglet des restes les met à la corbeille, et moins de jeux doivent partir. La place n'est libérée qu'une fois la corbeille vidée.",
        "Caché de sombreadores, archivos de Workshop y descargas de juegos que ya no están instalados. En la pestaña de restos van a la papelera, y así se van menos juegos. El espacio solo queda libre al vaciar la papelera.",
        "Cache degli shader, file del Workshop e download di giochi non più installati. Nella scheda dei resti finiscono nel cestino, così devono andare via meno giochi. Lo spazio si libera solo quando il cestino viene svuotato.",
        "Cache de shaders, arquivos da Oficina e downloads de jogos que não estão mais instalados. Na aba de restos eles vão para a lixeira, e menos jogos precisam sair. O espaço só fica livre depois de esvaziar a lixeira.",
        "Shadercache, Workshop-bestanden en downloads van games die niet meer geïnstalleerd zijn. Op het tabblad met restanten gaan ze naar de prullenbak, dan hoeven er minder games weg. De ruimte komt pas vrij als de prullenbak is geleegd.",
        "Pamięć shaderów, pliki Warsztatu i pobrania gier, które nie są już zainstalowane. W karcie z resztkami trafiają do kosza, więc mniej gier musi zniknąć. Miejsce zwalnia się dopiero po opróżnieniu kosza.",
        "Кэш шейдеров, файлы Мастерской и загрузки игр, которых больше нет. На вкладке остатков они уходят в корзину, и убирать приходится меньше игр. Место освободится только после очистки корзины.",
        "Кеш шейдерів, файли Майстерні та завантаження ігор, яких уже немає. На вкладці залишків вони йдуть у кошик, і прибирати доводиться менше ігор. Місце звільниться лише після очищення кошика.",
        "Artık yüklü olmayan oyunların gölgelendirici önbelleği, Atölye dosyaları ve indirmeleri. Kalıntılar sekmesinden geri dönüşüm kutusuna gider, böylece daha az oyun gitmek zorunda kalır. Yer ancak geri dönüşüm kutusu boşaltılınca açılır.",
        "もうインストールされていないゲームのシェーダーキャッシュ、ワークショップのファイル、ダウンロードです。残りファイルのタブからごみ箱へ移すと、消すゲームが減ります。空きが増えるのは、ごみ箱を空にしてからです。",
        "已卸载游戏的着色器缓存、创意工坊文件和下载。可在残留标签页中移到回收站，这样需要删除的游戏就更少。清空回收站后才会真正腾出空间。",
        "已解除安裝遊戲的著色器快取、工作坊檔案和下載。可在殘留分頁中移到資源回收筒，這樣需要刪除的遊戲就更少。清空資源回收筒後才會真正騰出空間。",
        "더 이상 설치되지 않은 게임의 셰이더 캐시, 창작마당 파일, 다운로드입니다. 잔여 파일 탭에서 휴지통으로 보내면 지울 게임이 줄어듭니다. 휴지통을 비워야 실제로 공간이 생깁니다.",
        "ذاكرة التظليل وملفات الورشة وتنزيلات ألعاب لم تعد مثبتة. تنتقل إلى سلة المحذوفات من تبويب البقايا، فتقل الألعاب التي يجب إزالتها. لا تتحرر المساحة إلا بعد إفراغ سلة المحذوفات.",
        "उन गेम की शेडर कैश, वर्कशॉप फ़ाइलें और डाउनलोड जो अब इंस्टॉल नहीं हैं। बचे हिस्सों वाले टैब से वे रीसायकल बिन में जाते हैं, और कम गेम हटाने पड़ते हैं। जगह तभी खाली होती है जब रीसायकल बिन खाली किया जाए।"),
    "room_skip": (
        "Leave these drives alone", "Diese Laufwerke in Ruhe lassen", "Laisser ces disques tranquilles", "Dejar en paz estas unidades", "Lasciare stare questi dischi", "Deixar estes discos em paz", "Deze schijven met rust laten", "Zostaw te dyski w spokoju", "Не трогать эти диски", "Не чіпати ці диски", "Bu sürücülere dokunma", "これらのドライブは対象外にする", "忽略这些硬盘", "忽略這些硬碟", "이 드라이브는 제외", "اترك هذه الأقراص وشأنها", "इन ड्राइव को छोड़ दे"),
    "room_skip_hint": (
        "For example D: or /media/games, several separated by semicolons.", "Zum Beispiel D: oder /media/games, mehrere durch Semikolon getrennt.", "Par exemple D: ou /media/games, plusieurs séparés par des points-virgules.", "Por ejemplo D: o /media/games; varias, separadas por punto y coma.", "Per esempio D: o /media/games, più dischi separati da punto e virgola.", "Por exemplo D: ou /media/games, vários separados por ponto e vírgula.", "Bijvoorbeeld D: of /media/games, meerdere gescheiden door puntkomma's.", "Na przykład D: lub /media/games, kilka oddziel średnikami.", "Например D: или /media/games, несколько — через точку с запятой.", "Наприклад D: або /media/games, кілька — через крапку з комою.", "Örneğin D: veya /media/games; birden fazlasını noktalı virgülle ayırın.", "例: D: または /media/games。複数はセミコロンで区切ります。", "例如 D: 或 /media/games，多个用分号分隔。", "例如 D: 或 /media/games，多個以分號分隔。", "예: D: 또는 /media/games. 여러 개는 세미콜론으로 구분합니다.", "مثل D: أو /media/games، وافصل بين عدة أقراص بفاصلة منقوطة.", "जैसे D: या /media/games, कई हों तो सेमीकोलन से अलग करें।"),
    "room_every": (
        "Look every … minutes", "Alle … Minuten nachsehen", "Vérifier toutes les … minutes", "Mirar cada … minutos", "Controllare ogni … minuti", "Verificar a cada … minutos", "Elke … minuten kijken", "Sprawdzaj co … minut", "Проверять каждые … минут", "Перевіряти кожні … хвилин", "Her … dakikada bir bak", "… 分ごとに確認する", "每隔 … 分钟检查一次", "每隔 … 分鐘檢查一次", "… 분마다 확인", "التحقق كل … دقيقة", "हर … मिनट पर देखे"),
    "room_again": (
        "Remind me again after … days (0 = only once)", "Nach … Tagen noch einmal erinnern (0 = nur einmal)", "Rappeler après … jours (0 = une seule fois)", "Recordar de nuevo tras … días (0 = solo una vez)", "Ricordare di nuovo dopo … giorni (0 = una volta sola)", "Lembrar de novo após … dias (0 = só uma vez)", "Na … dagen opnieuw herinneren (0 = maar één keer)", "Przypomnij ponownie po … dniach (0 = tylko raz)", "Напомнить снова через … дней (0 = только один раз)", "Нагадати знову через … днів (0 = лише раз)", "… gün sonra yeniden hatırlat (0 = yalnızca bir kez)", "… 日後にもう一度知らせる（0 = 一度だけ）", "… 天后再次提醒（0 = 仅一次）", "… 天後再次提醒（0 = 僅一次）", "… 일 후 다시 알림 (0 = 한 번만)", "ذكّرني مجددًا بعد … يوم (0 = مرة واحدة)", "… दिन बाद फिर याद दिलाए (0 = सिर्फ़ एक बार)"),
    "room_look": (
        "Look now", "Jetzt nachsehen", "Vérifier maintenant", "Mirar ahora", "Controlla ora", "Verificar agora", "Nu kijken", "Sprawdź teraz", "Проверить сейчас", "Перевірити зараз", "Şimdi bak", "今すぐ確認", "立即检查", "立即檢查", "지금 확인", "تحقق الآن", "अभी देखें"),
    "room_show": (
        "Show the suggestions", "Vorschläge zeigen", "Afficher les propositions", "Ver las propuestas", "Mostra le proposte", "Mostrar as sugestões", "Voorstellen tonen", "Pokaż propozycje", "Показать предложения", "Показати пропозиції", "Önerileri göster", "提案を表示", "显示建议", "顯示建議", "제안 보기", "عرض الاقتراحات", "सुझाव दिखाएँ"),
    "room_tab": (
        "Make room", "Platz schaffen", "Faire de la place", "Hacer sitio", "Fare spazio", "Liberar espaço", "Ruimte maken", "Zwolnij miejsce", "Освободить место", "Звільнити місце", "Yer aç", "空きを作る", "腾出空间", "騰出空間", "공간 확보", "توفير مساحة", "जगह बनाएँ"),
    "room_reading": (
        "Reading the installed games …", "Installierte Spiele werden gelesen …", "Lecture des jeux installés …", "Leyendo los juegos instalados …", "Lettura dei giochi installati …", "Lendo os jogos instalados …", "Geïnstalleerde games worden gelezen …", "Odczytywanie zainstalowanych gier …", "Чтение установленных игр …", "Читання встановлених ігор …", "Yüklü oyunlar okunuyor …", "インストール済みのゲームを読み込み中 …", "正在读取已安装的游戏 …", "正在讀取已安裝的遊戲 …", "설치된 게임 읽는 중 …", "جارٍ قراءة الألعاب المثبتة …", "इंस्टॉल किए गेम पढ़े जा रहे हैं …"),
    "room_failed": (
        "The drives could not be read: {detail}", "Die Laufwerke ließen sich nicht lesen: {detail}", "Impossible de lire les disques : {detail}", "No se pudieron leer las unidades: {detail}", "Impossibile leggere i dischi: {detail}", "Não foi possível ler os discos: {detail}", "De schijven konden niet worden gelezen: {detail}", "Nie udało się odczytać dysków: {detail}", "Не удалось прочитать диски: {detail}", "Не вдалося прочитати диски: {detail}", "Sürücüler okunamadı: {detail}", "ドライブを読み込めませんでした: {detail}", "无法读取硬盘：{detail}", "無法讀取硬碟：{detail}", "드라이브를 읽을 수 없습니다: {detail}", "تعذرت قراءة الأقراص: {detail}", "ड्राइव पढ़ी नहीं जा सकीं: {detail}"),
    "room_not_read": (
        "Not looked yet.", "Noch nicht nachgesehen.", "Pas encore vérifié.", "Aún no se ha mirado.", "Non ancora controllato.", "Ainda não verificado.", "Nog niet gekeken.", "Jeszcze nie sprawdzono.", "Ещё не проверялось.", "Ще не перевірялося.", "Henüz bakılmadı.", "まだ確認していません。", "尚未检查。", "尚未檢查。", "아직 확인하지 않았습니다.", "لم يتم التحقق بعد.", "अभी तक नहीं देखा।"),
    "room_low": (
        "{drive} has only {free} left.", "Auf {drive} sind nur noch {free} frei.", "Il ne reste que {free} sur {drive}.", "En {drive} solo quedan {free}.", "Su {drive} restano solo {free}.", "Restam só {free} em {drive}.", "Op {drive} is nog maar {free} vrij.", "Na {drive} zostało tylko {free}.", "На {drive} осталось только {free}.", "На {drive} залишилося лише {free}.", "{drive} üzerinde yalnızca {free} kaldı.", "{drive} の空きは残り {free} です。", "{drive} 只剩 {free}。", "{drive} 只剩 {free}。", "{drive}에 {free}만 남았습니다.", "لم يبقَ على {drive} سوى {free}.", "{drive} पर सिर्फ़ {free} बचा है।"),
    "room_could": (
        "This could go: {names}.", "Das könnte weg: {names}.", "Ceci pourrait partir : {names}.", "Esto podría irse: {names}.", "Questi potrebbero andare via: {names}.", "Isto poderia sair: {names}.", "Dit zou weg kunnen: {names}.", "To mogłoby zniknąć: {names}.", "Можно убрать: {names}.", "Можна прибрати: {names}.", "Bunlar gidebilir: {names}.", "消してもよさそう: {names}。", "可以删掉：{names}。", "可以刪掉：{names}。", "지워도 될 게임: {names}.", "يمكن الاستغناء عن: {names}.", "ये हट सकते हैं: {names}।"),
    "room_plain": (
        "A drive of the PC is nearly full.", "Ein Laufwerk des PCs ist fast voll.", "Un disque du PC est presque plein.", "Una unidad del PC está casi llena.", "Un disco del PC è quasi pieno.", "Um disco do PC está quase cheio.", "Een schijf van de pc is bijna vol.", "Dysk komputera jest prawie pełny.", "Диск компьютера почти заполнен.", "Диск комп'ютера майже заповнений.", "Bilgisayarın bir sürücüsü dolmak üzere.", "PC のドライブの空きが残りわずかです。", "电脑的一个硬盘快满了。", "電腦的一個硬碟快滿了。", "PC의 드라이브가 거의 찼습니다.", "أحد أقراص الكمبيوتر شبه ممتلئ.", "PC की एक ड्राइव लगभग भर गई है।"),
    "room_drive": (
        "{drive}: {free} free of {total}", "{drive}: {free} frei von {total}", "{drive} : {free} libres sur {total}", "{drive}: {free} libres de {total}", "{drive}: {free} liberi su {total}", "{drive}: {free} livres de {total}", "{drive}: {free} vrij van {total}", "{drive}: {free} wolne z {total}", "{drive}: свободно {free} из {total}", "{drive}: вільно {free} з {total}", "{drive}: {total} içinden {free} boş", "{drive}: 空き {free} / {total}", "{drive}：剩余 {free}，共 {total}", "{drive}：剩餘 {free}，共 {total}", "{drive}: {total} 중 {free} 남음", "{drive}: {free} متاحة من {total}", "{drive}: {total} में से {free} खाली"),
    "room_fine": (
        "nothing has to go, {goal} should be free", "nichts muss weg, {goal} sollen frei sein", "rien à retirer, {goal} doivent être libres", "no hay que quitar nada, deben quedar libres {goal}", "niente da togliere, devono essere liberi {goal}", "nada precisa sair, {goal} devem ficar livres", "er hoeft niets weg, {goal} moet vrij zijn", "nic nie musi zniknąć, wolne ma być {goal}", "убирать ничего не нужно, должно быть свободно {goal}", "прибирати нічого не треба, має бути вільно {goal}", "hiçbir şeyin gitmesi gerekmiyor, {goal} boş olmalı", "消す必要はありません（目標の空き {goal}）", "无需删除，目标剩余 {goal}", "無需刪除，目標剩餘 {goal}", "지울 것이 없습니다. 목표 여유 공간 {goal}", "لا حاجة لإزالة شيء، المطلوب توفر {goal}", "कुछ हटाने की ज़रूरत नहीं, {goal} खाली होना चाहिए"),
    "room_need": (
        "{need} missing to {goal}", "{need} fehlen bis {goal}", "il manque {need} pour atteindre {goal}", "faltan {need} para llegar a {goal}", "mancano {need} per arrivare a {goal}", "faltam {need} para {goal}", "{need} tekort tot {goal}", "brakuje {need} do {goal}", "не хватает {need} до {goal}", "бракує {need} до {goal}", "{goal} için {need} eksik", "{goal} まであと {need}", "距离 {goal} 还差 {need}", "距離 {goal} 還差 {need}", "{goal}까지 {need} 부족", "ينقص {need} للوصول إلى {goal}", "{goal} तक {need} कम"),
    "room_left": (
        "leftovers: {size}", "Reste: {size}", "restes : {size}", "restos: {size}", "resti: {size}", "restos: {size}", "restanten: {size}", "resztki: {size}", "остатки: {size}", "залишки: {size}", "kalıntılar: {size}", "残りファイル: {size}", "残留文件：{size}", "殘留檔案：{size}", "잔여 파일: {size}", "البقايا: {size}", "बचे हिस्से: {size}"),
    "room_picks": (
        "marked games: {n} ({size})", "markierte Spiele: {n} ({size})", "jeux marqués : {n} ({size})", "juegos marcados: {n} ({size})", "giochi segnati: {n} ({size})", "jogos marcados: {n} ({size})", "gemarkeerde games: {n} ({size})", "zaznaczone gry: {n} ({size})", "отмечено игр: {n} ({size})", "позначено ігор: {n} ({size})", "işaretli oyunlar: {n} ({size})", "印を付けたゲーム: {n}（{size}）", "已标记游戏：{n}（{size}）", "已標記遊戲：{n}（{size}）", "표시한 게임: {n} ({size})", "الألعاب المحددة: {n} ({size})", "चुने गए गेम: {n} ({size})"),
    "room_short": (
        "that is still {size} too little", "das sind immer noch {size} zu wenig", "il manque encore {size}", "aún faltan {size}", "mancano ancora {size}", "ainda faltam {size}", "dat is nog steeds {size} te weinig", "wciąż brakuje {size}", "всё ещё не хватает {size}", "усе ще бракує {size}", "yine de {size} eksik", "それでも {size} 足りません", "仍然差 {size}", "仍然差 {size}", "그래도 {size} 부족", "لا يزال ينقص {size}", "फिर भी {size} कम है"),
    "room_pick": (
        "Could go", "Könnte weg", "Pourrait partir", "Podría irse", "Potrebbe andare via", "Poderia sair", "Zou weg kunnen", "Może zniknąć", "Можно убрать", "Можна прибрати", "Gidebilir", "消してもよさそう", "可以删掉", "可以刪掉", "지워도 됨", "يمكن إزالتها", "हट सकता है"),
    "room_keep_tool": (
        "Stays: Steam needs it", "Bleibt: Steam braucht es", "Reste : Steam en a besoin", "Se queda: Steam lo necesita", "Resta: serve a Steam", "Fica: o Steam precisa dele", "Blijft: Steam heeft het nodig", "Zostaje: Steam tego potrzebuje", "Остаётся: нужно Steam", "Лишається: потрібне Steam", "Kalıyor: Steam'e gerekli", "残す: Steam に必要", "保留：Steam 需要", "保留：Steam 需要", "유지: Steam에 필요", "تبقى: يحتاجها Steam", "रहेगा: Steam को चाहिए"),
    "room_keep_running": (
        "Stays: is running", "Bleibt: läuft gerade", "Reste : en cours", "Se queda: está en marcha", "Resta: è in esecuzione", "Fica: está em execução", "Blijft: draait nu", "Zostaje: jest uruchomiona", "Остаётся: запущена", "Лишається: запущена", "Kalıyor: çalışıyor", "残す: 実行中", "保留：正在运行", "保留：正在執行", "유지: 실행 중", "تبقى: قيد التشغيل", "रहेगा: चल रहा है"),
    "room_keep_updating": (
        "Stays: is being updated", "Bleibt: wird aktualisiert", "Reste : mise à jour en cours", "Se queda: se está actualizando", "Resta: è in aggiornamento", "Fica: está sendo atualizado", "Blijft: wordt bijgewerkt", "Zostaje: trwa aktualizacja", "Остаётся: обновляется", "Лишається: оновлюється", "Kalıyor: güncelleniyor", "残す: 更新中", "保留：正在更新", "保留：正在更新", "유지: 업데이트 중", "تبقى: قيد التحديث", "रहेगा: अपडेट हो रहा है"),
    "room_keep_never": (
        "Stays: you said so", "Bleibt: du willst es so", "Reste : c'est ton choix", "Se queda: así lo quieres", "Resta: l'hai deciso tu", "Fica: você quis assim", "Blijft: dat wil je zo", "Zostaje: tak chcesz", "Остаётся: так решили вы", "Лишається: так вирішили ви", "Kalıyor: siz istediniz", "残す: 自分で指定", "保留：你的选择", "保留：你的選擇", "유지: 직접 지정함", "تبقى: باختيارك", "रहेगा: आपने कहा है"),
    "room_keep_recent": (
        "Stays: played not long ago", "Bleibt: vor Kurzem gespielt", "Reste : joué récemment", "Se queda: jugado hace poco", "Resta: giocato di recente", "Fica: jogado há pouco", "Blijft: onlangs gespeeld", "Zostaje: niedawno grana", "Остаётся: недавно играли", "Лишається: нещодавно грали", "Kalıyor: yakında oynandı", "残す: 最近遊んだ", "保留：最近玩过", "保留：最近玩過", "유지: 최근에 플레이", "تبقى: لُعبت مؤخرًا", "रहेगा: हाल में खेला"),
    "room_keep_fresh": (
        "Stays: new, not tried yet", "Bleibt: neu, noch nicht probiert", "Reste : nouveau, pas encore essayé", "Se queda: nuevo, sin probar", "Resta: nuovo, mai provato", "Fica: novo, ainda não testado", "Blijft: nieuw, nog niet geprobeerd", "Zostaje: nowa, jeszcze niesprawdzona", "Остаётся: новая, ещё не опробована", "Лишається: нова, ще не спробувана", "Kalıyor: yeni, henüz denenmedi", "残す: 新しく未プレイ", "保留：新安装，尚未玩过", "保留：新安裝，尚未玩過", "유지: 새 게임, 아직 안 해 봄", "تبقى: جديدة ولم تُجرَّب", "रहेगा: नया, अभी आज़माया नहीं"),
    "room_keep_hours": (
        "Stays: many own hours", "Bleibt: viele eigene Stunden", "Reste : beaucoup d'heures jouées", "Se queda: muchas horas propias", "Resta: molte ore proprie", "Fica: muitas horas próprias", "Blijft: veel eigen uren", "Zostaje: dużo własnych godzin", "Остаётся: много своих часов", "Лишається: багато власних годин", "Kalıyor: çok oynadınız", "残す: 長く遊んだ", "保留：自己玩了很久", "保留：自己玩了很久", "유지: 직접 오래 플레이", "تبقى: ساعات فعلية كثيرة", "रहेगा: अपने घंटे ज़्यादा"),
    "room_keep_small": (
        "Stays: too small to help", "Bleibt: zu klein, bringt nichts", "Reste : trop petit pour aider", "Se queda: demasiado pequeño", "Resta: troppo piccolo per servire", "Fica: pequeno demais para ajudar", "Blijft: te klein om te helpen", "Zostaje: za mała, by pomóc", "Остаётся: слишком мала", "Лишається: замала", "Kalıyor: işe yaramayacak kadar küçük", "残す: 小さくて効果がない", "保留：太小，作用不大", "保留：太小，作用不大", "유지: 너무 작아 도움이 안 됨", "تبقى: أصغر من أن تفيد", "रहेगा: बहुत छोटा है"),
    "room_col_drive": (
        "Drive", "Laufwerk", "Disque", "Unidad", "Disco", "Disco", "Schijf", "Dysk", "Диск", "Диск", "Sürücü", "ドライブ", "硬盘", "硬碟", "드라이브", "القرص", "ड्राइव"),
    "room_col_played": (
        "Really played last", "Zuletzt wirklich gespielt", "Vraiment joué en dernier", "Jugado de verdad por última vez", "Davvero giocato l'ultima volta", "Realmente jogado por último", "Laatst echt gespeeld", "Naprawdę ostatnio grana", "Последняя настоящая игра", "Остання справжня гра", "Gerçekten son oynanma", "最後に実際に遊んだ日", "上次真正游玩", "上次真正遊玩", "실제로 마지막 플레이", "آخر لعب فعلي", "आख़िरी बार सच में खेला"),
    "room_col_hours": (
        "Own hours", "Eigene Stunden", "Heures jouées", "Horas propias", "Ore proprie", "Horas próprias", "Eigen uren", "Własne godziny", "Свои часы", "Власні години", "Kendi saatiniz", "自分のプレイ時間", "自己的小时数", "自己的小時數", "직접 플레이한 시간", "ساعاتك الفعلية", "अपने घंटे"),
    "room_col_backup": (
        "Savegame backup", "Spielstand-Backup", "Sauvegarde copiée", "Copia de la partida", "Backup salvataggi", "Backup do save", "Back-up savegame", "Kopia zapisu", "Копия сохранений", "Копія збережень", "Kayıt yedeği", "セーブのバックアップ", "存档备份", "存檔備份", "세이브 백업", "نسخة الحفظ", "सेव का बैकअप"),
    "room_date_lately": (
        "in the last 2 weeks", "in den letzten 2 Wochen", "ces 2 dernières semaines", "en las últimas 2 semanas", "nelle ultime 2 settimane", "nas últimas 2 semanas", "in de laatste 2 weken", "w ostatnich 2 tygodniach", "за последние 2 недели", "за останні 2 тижні", "son 2 haftada", "この 2 週間以内", "最近两周内", "最近兩週內", "최근 2주 이내", "خلال آخر أسبوعين", "पिछले 2 हफ़्तों में"),
    "room_date_idled": (
        "not known, idled since", "unbekannt, seitdem geidlet", "inconnu, en idle depuis", "desconocido, en idle desde entonces", "sconosciuto, poi in idle", "desconhecido, em idle desde então", "onbekend, sindsdien geïdled", "nieznane, potem idling", "неизвестно, с тех пор айдл", "невідомо, відтоді айдл", "bilinmiyor, sonrasında idle", "不明（その後放置）", "未知，之后挂过机", "未知，之後掛過機", "알 수 없음, 이후 방치", "غير معروف، شُغّلت خاملة بعدها", "पता नहीं, उसके बाद आइडल"),
    "room_date_none": (
        "never, as far as known", "nie, soweit bekannt", "jamais, à notre connaissance", "nunca, que se sepa", "mai, per quanto noto", "nunca, até onde se sabe", "nooit, voor zover bekend", "nigdy, o ile wiadomo", "никогда, насколько известно", "ніколи, наскільки відомо", "bilindiği kadarıyla hiç", "記録なし", "据知从未玩过", "據知從未玩過", "알려진 기록 없음", "لم تُلعب حسب المعروف", "जहाँ तक पता है, कभी नहीं"),
    "room_backup_none": (
        "none", "keins", "aucune", "ninguna", "nessuno", "nenhum", "geen", "brak", "нет", "немає", "yok", "なし", "无", "無", "없음", "لا توجد", "कोई नहीं"),
    "room_never_btn": (
        "Never suggest", "Nie vorschlagen", "Ne jamais proposer", "No proponer nunca", "Non proporre mai", "Nunca sugerir", "Nooit voorstellen", "Nigdy nie proponuj", "Никогда не предлагать", "Ніколи не пропонувати", "Asla önerme", "提案しない", "从不建议", "從不建議", "절대 제안 안 함", "لا تقترحها أبدًا", "कभी न सुझाएँ"),
    "room_again_btn": (
        "Suggest again", "Wieder vorschlagen", "Proposer à nouveau", "Volver a proponer", "Proporre di nuovo", "Sugerir de novo", "Weer voorstellen", "Proponuj znowu", "Снова предлагать", "Знову пропонувати", "Yeniden öner", "また提案する", "重新建议", "重新建議", "다시 제안", "اقترحها مجددًا", "फिर सुझाएँ"),
    "room_save_btn": (
        "Back up savegames", "Spielstände sichern", "Copier les sauvegardes", "Copiar partidas guardadas", "Backup dei salvataggi", "Fazer backup dos saves", "Savegames back-uppen", "Zrób kopię zapisów", "Скопировать сохранения", "Скопіювати збереження", "Kayıtları yedekle", "セーブをバックアップ", "备份存档", "備份存檔", "세이브 백업하기", "انسخ ملفات الحفظ", "सेव का बैकअप लें"),
    "room_ask": (
        "Let Steam uninstall {names}? Steam asks once more for each game.",
        "{names} von Steam deinstallieren lassen? Steam fragt bei jedem Spiel noch einmal nach.",
        "Laisser Steam désinstaller {names} ? Steam redemande pour chaque jeu.",
        "¿Dejar que Steam desinstale {names}? Steam pregunta otra vez por cada juego.",
        "Far disinstallare {names} a Steam? Steam chiede ancora per ogni gioco.",
        "Deixar o Steam desinstalar {names}? O Steam pergunta de novo para cada jogo.",
        "Steam {names} laten verwijderen? Steam vraagt het per game nog een keer.",
        "Pozwolić Steam odinstalować {names}? Steam zapyta jeszcze raz przy każdej grze.",
        "Удалить {names} через Steam? Steam ещё раз спросит о каждой игре.",
        "Видалити {names} через Steam? Steam ще раз запитає про кожну гру.",
        "{names} Steam tarafından kaldırılsın mı? Steam her oyun için bir kez daha sorar.",
        "{names} を Steam でアンインストールしますか？ゲームごとに Steam がもう一度確認します。",
        "要让 Steam 卸载 {names} 吗？Steam 会对每个游戏再次询问。",
        "要讓 Steam 解除安裝 {names} 嗎？Steam 會對每款遊戲再次詢問。",
        "Steam으로 {names}을(를) 제거할까요? Steam이 게임마다 다시 묻습니다.",
        "هل تريد أن يزيل Steam {names}؟ سيسأل Steam مرة أخرى عن كل لعبة.",
        "क्या Steam {names} को हटाए? Steam हर गेम के लिए एक बार फिर पूछता है।"),
    "room_ask_bare": (
        "There is no savegame backup of {bare}; if Steam Cloud has none either, the saves may be gone.",
        "Von {bare} gibt es kein Spielstand-Backup; hat auch die Steam Cloud keins, können die Spielstände weg sein.",
        "Il n'y a pas de copie des sauvegardes de {bare} ; si Steam Cloud n'en a pas non plus, elles peuvent être perdues.",
        "No hay copia de las partidas de {bare}; si Steam Cloud tampoco la tiene, pueden perderse.",
        "Non c'è un backup dei salvataggi di {bare}; se manca anche in Steam Cloud, possono andare persi.",
        "Não há backup dos saves de {bare}; se o Steam Cloud também não tiver, eles podem se perder.",
        "Van {bare} is er geen back-up van de savegames; heeft Steam Cloud er ook geen, dan kunnen ze weg zijn.",
        "Nie ma kopii zapisów {bare}; jeśli nie ma ich też Steam Cloud, mogą przepaść.",
        "Копии сохранений {bare} нет; если их нет и в Steam Cloud, они могут пропасть.",
        "Копії збережень {bare} немає; якщо їх немає і в Steam Cloud, вони можуть зникнути.",
        "{bare} için kayıt yedeği yok; Steam Cloud'da da yoksa kayıtlar kaybolabilir.",
        "{bare} のセーブのバックアップがありません。Steam クラウドにもなければ、セーブが失われる可能性があります。",
        "{bare} 没有存档备份；如果 Steam 云也没有，存档可能会丢失。",
        "{bare} 沒有存檔備份；如果 Steam 雲端也沒有，存檔可能會遺失。",
        "{bare}의 세이브 백업이 없습니다. Steam 클라우드에도 없으면 세이브가 사라질 수 있습니다.",
        "لا توجد نسخة لملفات حفظ {bare}؛ وإن لم تكن في Steam Cloud أيضًا فقد تضيع.",
        "{bare} के सेव का बैकअप नहीं है; अगर Steam Cloud में भी नहीं है, तो सेव खो सकते हैं।"),
    "room_opened": (
        "Steam is asking now. The list is read again when a game is gone.", "Steam fragt jetzt nach. Die Liste wird neu gelesen, sobald ein Spiel weg ist.", "Steam pose maintenant la question. La liste est relue dès qu'un jeu est parti.", "Steam pregunta ahora. La lista se vuelve a leer cuando un juego se ha ido.", "Ora Steam chiede conferma. L'elenco viene riletto quando un gioco è sparito.", "O Steam está perguntando agora. A lista é lida de novo quando um jogo sair.", "Steam vraagt het nu. De lijst wordt opnieuw gelezen zodra een game weg is.", "Steam teraz pyta. Lista zostanie odczytana ponownie, gdy gra zniknie.", "Сейчас спрашивает Steam. Список прочитается заново, когда игра исчезнет.", "Зараз запитує Steam. Список прочитається знову, коли гра зникне.", "Steam şimdi soruyor. Bir oyun gidince liste yeniden okunur.", "Steam が確認しています。ゲームが消えると一覧を読み直します。", "Steam 正在询问。游戏删除后会重新读取列表。", "Steam 正在詢問。遊戲刪除後會重新讀取清單。", "지금 Steam이 묻고 있습니다. 게임이 사라지면 목록을 다시 읽습니다.", "يسأل Steam الآن. تُقرأ القائمة من جديد بمجرد زوال لعبة.", "Steam अभी पूछ रहा है। गेम हटते ही सूची फिर पढ़ी जाती है।"),
    "room_first": (
        "Select a game in the list first.", "Wähle zuerst ein Spiel in der Liste.", "Sélectionne d'abord un jeu dans la liste.", "Elige primero un juego en la lista.", "Scegli prima un gioco nell'elenco.", "Escolha primeiro um jogo na lista.", "Kies eerst een game in de lijst.", "Najpierw wybierz grę z listy.", "Сначала выберите игру в списке.", "Спершу виберіть гру у списку.", "Önce listeden bir oyun seçin.", "先に一覧からゲームを選んでください。", "请先在列表中选择一个游戏。", "請先在清單中選擇一款遊戲。", "먼저 목록에서 게임을 고르세요.", "اختر لعبة من القائمة أولًا.", "पहले सूची में कोई गेम चुनें।"),
    "room_show_picks": (
        "Suggestions", "Vorschläge", "Propositions", "Propuestas", "Proposte", "Sugestões", "Voorstellen", "Propozycje", "Предложения", "Пропозиції", "Öneriler", "提案", "建议", "建議", "제안", "الاقتراحات", "सुझाव"),
    "room_show_could": (
        "Everything that could go", "Alles, was weg könnte", "Tout ce qui pourrait partir", "Todo lo que podría irse", "Tutto ciò che potrebbe andare", "Tudo o que poderia sair", "Alles wat weg zou kunnen", "Wszystko, co może zniknąć", "Всё, что можно убрать", "Усе, що можна прибрати", "Gidebilecek her şey", "消してもよさそうなものすべて", "所有可删的", "所有可刪的", "지워도 되는 전부", "كل ما يمكن إزالته", "जो भी हट सकता है"),
    "room_show_all": (
        "All installed games", "Alle installierten Spiele", "Tous les jeux installés", "Todos los juegos instalados", "Tutti i giochi installati", "Todos os jogos instalados", "Alle geïnstalleerde games", "Wszystkie zainstalowane gry", "Все установленные игры", "Усі встановлені ігри", "Tüm yüklü oyunlar", "インストール済みすべて", "所有已安装的游戏", "所有已安裝的遊戲", "설치된 게임 전부", "كل الألعاب المثبتة", "सभी इंस्टॉल किए गेम"),
    "room_all_drives": (
        "All drives", "Alle Laufwerke", "Tous les disques", "Todas las unidades", "Tutti i dischi", "Todos os discos", "Alle schijven", "Wszystkie dyski", "Все диски", "Усі диски", "Tüm sürücüler", "すべてのドライブ", "所有硬盘", "所有硬碟", "모든 드라이브", "كل الأقراص", "सभी ड्राइव"),
    "ph_room": (
        "Who sees the drives and the installed games", "Wer die Laufwerke und installierten Spiele sieht", "Qui voit les disques et les jeux installés", "Quién ve las unidades y los juegos instalados", "Chi vede i dischi e i giochi installati", "Quem vê os discos e os jogos instalados", "Wie de schijven en geïnstalleerde games ziet", "Kto widzi dyski i zainstalowane gry", "Кто видит диски и установленные игры", "Хто бачить диски та встановлені ігри", "Sürücüleri ve yüklü oyunları kim görür", "ドライブとインストール済みゲームを見られる人", "谁能看到硬盘和已安装的游戏", "誰能看到硬碟和已安裝的遊戲", "드라이브와 설치된 게임을 볼 수 있는 사람", "من يرى الأقراص والألعاب المثبتة", "ड्राइव और इंस्टॉल किए गेम कौन देखे"),
    "ph_room_hint": (
        "The phone gets the short name of each drive, its free space, and the name, size, own hours, last play and age of the savegame backup of each game. No folders. Nothing can be uninstalled from the phone.",
        "Das Handy bekommt den kurzen Namen jedes Laufwerks, den freien Platz und je Spiel Name, Größe, eigene Stunden, letztes Spielen und Alter des Spielstand-Backups. Keine Ordner. Vom Handy aus lässt sich nichts deinstallieren.",
        "Le téléphone reçoit le nom court de chaque disque, l'espace libre et, par jeu, le nom, la taille, les heures jouées, la dernière partie et l'âge de la copie des sauvegardes. Aucun dossier. Rien ne peut être désinstallé depuis le téléphone.",
        "El móvil recibe el nombre corto de cada unidad, el espacio libre y, por juego, nombre, tamaño, horas propias, última partida y antigüedad de la copia de las partidas. Ninguna carpeta. Desde el móvil no se puede desinstalar nada.",
        "Il telefono riceve il nome breve di ogni disco, lo spazio libero e, per gioco, nome, dimensione, ore proprie, ultima partita ed età del backup dei salvataggi. Nessuna cartella. Dal telefono non si può disinstallare nulla.",
        "O celular recebe o nome curto de cada disco, o espaço livre e, por jogo, nome, tamanho, horas próprias, última partida e idade do backup dos saves. Nenhuma pasta. Nada pode ser desinstalado pelo celular.",
        "De telefoon krijgt de korte naam van elke schijf, de vrije ruimte en per game naam, grootte, eigen uren, laatste keer spelen en leeftijd van de savegame-back-up. Geen mappen. Vanaf de telefoon kan niets worden verwijderd.",
        "Telefon dostaje krótką nazwę każdego dysku, wolne miejsce oraz dla każdej gry nazwę, rozmiar, własne godziny, ostatnią grę i wiek kopii zapisów. Żadnych folderów. Z telefonu nie da się nic odinstalować.",
        "Телефон получает короткое имя каждого диска, свободное место и для каждой игры название, размер, свои часы, последнюю игру и возраст копии сохранений. Никаких папок. С телефона ничего нельзя удалить.",
        "Телефон отримує коротку назву кожного диска, вільне місце і для кожної гри назву, розмір, власні години, останню гру та вік копії збережень. Жодних тек. З телефону нічого не можна видалити.",
        "Telefon her sürücünün kısa adını, boş alanı ve her oyun için adı, boyutu, kendi saatlerinizi, son oynamayı ve kayıt yedeğinin yaşını alır. Klasör yok. Telefondan hiçbir şey kaldırılamaz.",
        "スマホに送られるのは、各ドライブの短い名前と空き容量、ゲームごとの名前・サイズ・自分のプレイ時間・最後のプレイ・セーブのバックアップの日付です。フォルダーは送られません。スマホからアンインストールはできません。",
        "手机会收到每个硬盘的简称和剩余空间，以及每个游戏的名称、大小、自己的小时数、上次游玩和存档备份时间。不含文件夹。手机无法卸载任何内容。",
        "手機會收到每個硬碟的簡稱和剩餘空間，以及每款遊戲的名稱、大小、自己的小時數、上次遊玩和存檔備份時間。不含資料夾。手機無法解除安裝任何內容。",
        "휴대폰은 각 드라이브의 짧은 이름과 여유 공간, 게임별 이름, 크기, 직접 플레이한 시간, 마지막 플레이, 세이브 백업 시점을 받습니다. 폴더는 보내지 않습니다. 휴대폰에서는 아무것도 제거할 수 없습니다.",
        "يتلقى الهاتف الاسم القصير لكل قرص والمساحة المتاحة، ولكل لعبة الاسم والحجم وساعاتك الفعلية وآخر لعب وعمر نسخة ملفات الحفظ. دون أي مجلدات. ولا يمكن إزالة شيء من الهاتف.",
        "फ़ोन को हर ड्राइव का छोटा नाम, खाली जगह और हर गेम का नाम, आकार, अपने घंटे, आख़िरी बार खेलना और सेव के बैकअप की तारीख़ मिलती है। कोई फ़ोल्डर नहीं। फ़ोन से कुछ भी हटाया नहीं जा सकता।"),
    "ph_no_room": (
        "This phone may not see the drives.", "Dieses Handy darf die Laufwerke nicht sehen.", "Ce téléphone ne peut pas voir les disques.", "Este móvil no puede ver las unidades.", "Questo telefono non può vedere i dischi.", "Este celular não pode ver os discos.", "Deze telefoon mag de schijven niet zien.", "Ten telefon nie może widzieć dysków.", "Этому телефону нельзя видеть диски.", "Цьому телефону не можна бачити диски.", "Bu telefon sürücüleri göremez.", "このスマホではドライブを見られません。", "这部手机不能查看硬盘。", "這支手機不能查看硬碟。", "이 휴대폰은 드라이브를 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية الأقراص.", "यह फ़ोन ड्राइव नहीं देख सकता।"),
}

KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values()), [k for k, row in _ROWS.items() if len(row) != len(LANGS)]
TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
