"""Texts about the pile of shame (v3.4.4), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "pile_title": (
        "Pile of shame", "Stapel der Schande", "Pile de la honte", "Pila de la vergüenza", "Pila della vergogna", "Pilha da vergonha", "Stapel der schaamte", "Kupka wstydu", "Гора позора", "Гора сорому", "Utanç yığını", "積みゲーの山", "吃灰游戏堆", "積灰遊戲堆", "쌓아 둔 게임 더미", "كومة العار", "शर्म का ढेर"),
    "pile_hint": (
        "Which games did you never touch, which did you leave lying, and how long would it take to finish them all? Only the hours you really played count: idling is taken off, and a game with every achievement that nobody ever played is still on the pile. Everything is worked out on this PC.",
        "Welche Spiele hast du nie angefasst, welche liegen lassen, und wie lange bräuchtest du, um alle durchzuspielen? Es zählen nur die Stunden, die du wirklich gespielt hast: Idlen ist abgezogen, und ein Spiel mit allen Achievements, das nie jemand gespielt hat, liegt trotzdem auf dem Stapel. Alles wird auf diesem PC ausgerechnet.",
        "Quels jeux n'as-tu jamais touchés, lesquels as-tu laissés de côté, et combien de temps faudrait-il pour tous les finir ? Seules comptent les heures vraiment jouées : l'idle est déduit, et un jeu avec tous ses succès que personne n'a jamais joué reste sur la pile. Tout est calculé sur ce PC.",
        "¿Qué juegos no has tocado nunca, cuáles has dejado a medias y cuánto tardarías en acabarlos todos? Solo cuentan las horas que has jugado de verdad: el idle se resta, y un juego con todos los logros al que nadie ha jugado sigue en la pila. Todo se calcula en este PC.",
        "Quali giochi non hai mai toccato, quali hai lasciato a metà e quanto ci vorrebbe per finirli tutti? Contano solo le ore giocate davvero: l'idle viene tolto, e un gioco con tutti gli achievement che nessuno ha mai giocato resta nella pila. Tutto viene calcolato su questo PC.",
        "Quais jogos você nunca tocou, quais largou pela metade e quanto tempo levaria para terminar todos? Só contam as horas que você realmente jogou: o idle é descontado, e um jogo com todas as conquistas que ninguém nunca jogou continua na pilha. Tudo é calculado neste PC.",
        "Welke games heb je nooit aangeraakt, welke heb je laten liggen, en hoelang zou het duren om ze allemaal uit te spelen? Alleen de uren die je echt hebt gespeeld tellen: idlen is eraf, en een game met alle achievements die niemand ooit speelde, ligt nog steeds op de stapel. Alles wordt op deze pc uitgerekend.",
        "Których gier nigdy nie ruszyłeś, które porzuciłeś w połowie i ile zajęłoby ukończenie wszystkich? Liczą się tylko godziny naprawdę zagrane: idling jest odjęty, a gra ze wszystkimi osiągnięciami, w którą nikt nigdy nie grał, nadal leży na kupce. Wszystko jest obliczane na tym PC.",
        "Какие игры вы ни разу не трогали, какие забросили и сколько времени нужно, чтобы пройти все? Считаются только часы, которые вы действительно играли: айдл вычитается, и игра со всеми достижениями, в которую никто не играл, всё равно лежит в горе. Всё считается на этом ПК.",
        "Яких ігор ви ніколи не торкалися, які закинули й скільки часу потрібно, щоб пройти всі? Рахуються лише години, які ви справді грали: айдл віднімається, і гра з усіма досягненнями, у яку ніхто не грав, усе одно лежить у горі. Усе рахується на цьому ПК.",
        "Hangi oyunlara hiç dokunmadın, hangilerini yarım bıraktın ve hepsini bitirmek ne kadar sürer? Yalnızca gerçekten oynadığın saatler sayılır: idle süresi düşülür ve tüm başarımları açık olsa da kimsenin oynamadığı bir oyun yine yığında kalır. Her şey bu bilgisayarda hesaplanır.",
        "一度も触っていないゲーム、途中で放置したゲームはどれで、全部クリアするにはどのくらいかかるでしょうか。数えるのは本当に遊んだ時間だけです。放置稼ぎの分は引かれ、実績が全部そろっていても誰も遊んでいないゲームは山に残ります。計算はすべてこの PC で行います。",
        "哪些游戏从没碰过，哪些玩到一半就放下了，全部通关要多久？只算你真正玩过的时长：挂机会被扣掉，成就全满却没人玩过的游戏也仍在堆里。一切都在这台电脑上计算。",
        "哪些遊戲從沒碰過，哪些玩到一半就放下了，全部破關要多久？只算你真正玩過的時數：掛機會被扣掉，成就全滿卻沒人玩過的遊戲也仍在堆裡。一切都在這台電腦上計算。",
        "한 번도 건드리지 않은 게임, 하다가 만 게임은 무엇이고, 모두 끝내려면 얼마나 걸릴까요? 정말로 플레이한 시간만 셉니다. 방치 시간은 빼고, 도전 과제를 모두 달성했어도 아무도 플레이하지 않은 게임은 더미에 남습니다. 모든 계산은 이 PC에서 합니다.",
        "ما الألعاب التي لم تلمسها قط، وما التي تركتها في منتصفها، وكم يلزم لإنهائها كلها؟ لا تُحسب إلا الساعات التي لعبتها فعلًا: يُطرح التشغيل الخامل، واللعبة التي اكتملت إنجازاتها ولم يلعبها أحد تبقى في الكومة. يُحسب كل شيء على هذا الحاسوب.",
        "कौन-से गेम आपने कभी छुए ही नहीं, कौन-से अधूरे छोड़ दिए, और सबको पूरा करने में कितना समय लगेगा? सिर्फ़ वही घंटे गिने जाते हैं जो आपने सच में खेले: आइडल का समय घटा दिया जाता है, और जिस गेम की सारी उपलब्धियाँ हैं पर जिसे किसी ने कभी नहीं खेला, वह भी ढेर में रहता है। सब कुछ इसी PC पर गिना जाता है।"),
    "pile_plain": (
        "There is news about your pile of shame.", "Es gibt Neues vom Stapel der Schande.", "Il y a du nouveau sur ta pile de la honte.", "Hay novedades de tu pila de la vergüenza.", "Ci sono novità sulla tua pila della vergogna.", "Há novidades sobre a sua pilha da vergonha.", "Er is nieuws over je stapel der schaamte.", "Są nowości o twojej kupce wstydu.", "Есть новости о вашей горе позора.", "Є новини про вашу гору сорому.", "Utanç yığınından haberler var.", "積みゲーの山にお知らせがあります。", "你的吃灰游戏堆有新消息。", "你的積灰遊戲堆有新消息。", "쌓아 둔 게임 더미에 새 소식이 있습니다.", "هناك جديد بشأن كومة العار.", "आपके शर्म के ढेर के बारे में नई ख़बर है।"),
    "pile_on": (
        "Keep an eye on the pile", "Den Stapel im Auge behalten", "Garder un œil sur la pile", "Vigilar la pila", "Tieni d'occhio la pila", "Ficar de olho na pilha", "De stapel in de gaten houden", "Miej oko na kupkę", "Следить за горой", "Стежити за горою", "Yığını takip et", "山を見張る", "关注这堆游戏", "關注這堆遊戲", "더미 지켜보기", "مراقبة الكومة", "ढेर पर नज़र रखें"),
    "pile_on_hint": (
        "Looks a few times a day and notes once a day how high the pile is, for the chart and the messages. Nothing is asked at Steam for it.",
        "Sieht ein paarmal am Tag nach und notiert einmal am Tag, wie hoch der Stapel ist, für das Diagramm und die Meldungen. Steam wird dafür nichts gefragt.",
        "Regarde quelques fois par jour et note une fois par jour la hauteur de la pile, pour le graphique et les messages. Rien n'est demandé à Steam pour cela.",
        "Mira unas cuantas veces al día y anota una vez al día lo alta que es la pila, para el gráfico y los mensajes. No se pregunta nada a Steam.",
        "Guarda alcune volte al giorno e annota una volta al giorno quanto è alta la pila, per il grafico e i messaggi. A Steam non viene chiesto nulla.",
        "Olha algumas vezes por dia e anota uma vez por dia a altura da pilha, para o gráfico e as mensagens. Nada é perguntado ao Steam para isso.",
        "Kijkt een paar keer per dag en noteert één keer per dag hoe hoog de stapel is, voor de grafiek en de meldingen. Steam wordt hiervoor niets gevraagd.",
        "Zagląda kilka razy dziennie i raz dziennie zapisuje, jak wysoka jest kupka, na potrzeby wykresu i powiadomień. Steam nie jest o nic pytany.",
        "Заглядывает несколько раз в день и раз в день записывает высоту горы для графика и сообщений. Steam ни о чём не спрашивают.",
        "Зазирає кілька разів на день і раз на день записує висоту гори для графіка й повідомлень. Steam ні про що не питають.",
        "Günde birkaç kez bakar ve grafik ile bildirimler için günde bir kez yığının yüksekliğini not eder. Bunun için Steam'e hiçbir şey sorulmaz.",
        "1 日に数回確認し、グラフとお知らせのために 1 日 1 回、山の高さを記録します。Steam には何も問い合わせません。",
        "每天查看几次，并每天记录一次堆有多高，供图表和消息使用。不会为此向 Steam 查询。",
        "每天查看幾次，並每天記錄一次堆有多高，供圖表和訊息使用。不會為此向 Steam 查詢。",
        "하루에 몇 번 확인하고, 그래프와 알림을 위해 하루에 한 번 더미의 높이를 기록합니다. Steam에는 아무것도 묻지 않습니다.",
        "ينظر بضع مرات في اليوم ويدوّن مرة كل يوم ارتفاع الكومة، للرسم البياني والرسائل. لا يُسأل Steam عن شيء لأجل ذلك.",
        "दिन में कुछ बार देखता है और चार्ट और संदेशों के लिए दिन में एक बार ढेर की ऊँचाई लिखता है। इसके लिए Steam से कुछ नहीं पूछा जाता।"),
    "pile_order": (
        "What to finish next", "Was als Nächstes durchspielen", "Quoi finir ensuite", "Qué acabar a continuación", "Cosa finire dopo", "O que terminar em seguida", "Wat nu uitspelen", "Co ukończyć w następnej kolejności", "Что пройти следующим", "Що пройти наступним", "Sırada ne bitirilsin", "次にクリアするもの", "接下来通关什么", "接下來破關什麼", "다음에 끝낼 게임", "ما الذي تنهيه تاليًا", "आगे क्या पूरा करें"),
    "pile_order_near": (
        "Furthest on first", "Am weitesten gespielt zuerst", "Le plus avancé d'abord", "Primero el más avanzado", "Prima il più avanzato", "Primeiro o mais avançado", "Het verst gespeeld eerst", "Najpierw najbardziej zaawansowana", "Сначала те, что пройдены дальше всего", "Спершу ті, що пройдені найдалі", "Önce en çok ilerlenen", "一番進んでいるものから", "进度最高的优先", "進度最高的優先", "가장 많이 진행한 게임부터", "الأكثر تقدمًا أولًا", "सबसे आगे बढ़ा हुआ पहले"),
    "pile_order_short": (
        "Least time left first", "Am schnellsten fertig zuerst", "Le plus vite fini d'abord", "Primero el que antes se acaba", "Prima quello che finisce prima", "Primeiro o que termina mais rápido", "Het snelst klaar eerst", "Najpierw najszybsza do ukończenia", "Сначала те, что закончатся быстрее", "Спершу ті, що закінчаться найшвидше", "Önce en çabuk biten", "早く終わるものから", "最快能通关的优先", "最快能破關的優先", "가장 빨리 끝나는 게임부터", "الأسرع إنهاءً أولًا", "सबसे जल्दी पूरा होने वाला पहले"),
    "pile_order_old": (
        "Waiting the longest first", "Am längsten wartend zuerst", "Le plus longtemps en attente d'abord", "Primero el que más espera", "Prima quello che aspetta da più tempo", "Primeiro o que espera há mais tempo", "Het langst wachtend eerst", "Najpierw najdłużej czekająca", "Сначала те, что ждут дольше всего", "Спершу ті, що чекають найдовше", "Önce en uzun süredir bekleyen", "一番長く待っているものから", "等得最久的优先", "等得最久的優先", "가장 오래 기다린 게임부터", "الأطول انتظارًا أولًا", "सबसे लंबे समय से इंतज़ार करता हुआ पहले"),
    "pile_order_long": (
        "Most time left first", "Größte Brocken zuerst", "Le plus long d'abord", "Primero el más largo", "Prima il più lungo", "Primeiro o mais longo", "De langste eerst", "Najpierw najdłuższa", "Сначала самые длинные", "Спершу найдовші", "Önce en uzun olan", "残りが長いものから", "剩余最长的优先", "剩餘最長的優先", "가장 오래 걸리는 게임부터", "الأطول وقتًا أولًا", "सबसे लंबा पहले"),
    "pile_order_line": (
        "Order: {order}. It can be changed in the settings.", "Reihenfolge: {order}. Ändern kannst du sie in den Einstellungen.", "Ordre : {order}. Il se change dans les paramètres.", "Orden: {order}. Se puede cambiar en los ajustes.", "Ordine: {order}. Si cambia nelle impostazioni.", "Ordem: {order}. Ela pode ser mudada nas configurações.", "Volgorde: {order}. Je kunt die in de instellingen wijzigen.", "Kolejność: {order}. Możesz ją zmienić w ustawieniach.", "Порядок: {order}. Его можно изменить в настройках.", "Порядок: {order}. Його можна змінити в налаштуваннях.", "Sıra: {order}. Ayarlardan değiştirilebilir.", "並び順：{order}。設定で変更できます。", "顺序：{order}。可在设置中更改。", "順序：{order}。可在設定中變更。", "순서: {order}. 설정에서 바꿀 수 있습니다.", "الترتيب: {order}. يمكن تغييره في الإعدادات.", "क्रम: {order}. इसे सेटिंग्स में बदला जा सकता है।"),
    "pile_time": (
        "Which playthrough time counts", "Welche Durchspielzeit zählt", "Quelle durée de jeu compte", "Qué duración cuenta", "Quale durata conta", "Qual duração conta", "Welke speelduur telt", "Który czas przejścia się liczy", "Какое время прохождения считать", "Який час проходження рахувати", "Hangi bitirme süresi sayılsın", "基準にするクリア時間", "采用哪种通关时长", "採用哪種破關時數", "기준으로 삼을 클리어 시간", "أي مدة إنهاء تُحسب", "पूरा करने का कौन-सा समय गिनें"),
    "pile_time_hint": (
        "If it is missing, the closest other one is used. Your own times always win.", "Fehlt sie, gilt die nächstliegende andere. Deine eigenen Zeiten gewinnen immer.", "Si elle manque, la plus proche est utilisée. Tes propres durées l'emportent toujours.", "Si falta, se usa la más cercana. Tus propias duraciones siempre ganan.", "Se manca, si usa la più vicina. Le tue durate vincono sempre.", "Se faltar, vale a mais próxima. Suas próprias durações sempre vencem.", "Ontbreekt die, dan geldt de dichtstbijzijnde andere. Je eigen tijden winnen altijd.", "Jeśli go brakuje, używany jest najbliższy inny. Twoje własne czasy zawsze wygrywają.", "Если его нет, берётся ближайшее другое. Ваше собственное время всегда важнее.", "Якщо його немає, береться найближчий інший. Ваш власний час завжди важливіший.", "Yoksa en yakın olan kullanılır. Kendi girdiğin süreler her zaman önceliklidir.", "ない場合は一番近い別の時間を使います。自分で入力した時間が常に優先されます。", "如果没有，就用最接近的另一种。你自己填写的时长始终优先。", "如果沒有，就用最接近的另一種。你自己填寫的時數一律優先。", "없으면 가장 가까운 다른 시간을 씁니다. 직접 입력한 시간이 항상 우선합니다.", "إن غابت، تُستخدم أقرب مدة أخرى. المدد التي تدخلها بنفسك لها الأولوية دائمًا.", "अगर वह नहीं है, तो सबसे नज़दीकी दूसरा समय लिया जाता है। आपके अपने समय हमेशा पहले आते हैं।"),
    "pile_rest": (
        "Left lying after … days without playing", "Liegen geblieben nach … Tagen ohne Spielen", "Laissé de côté après … jours sans jouer", "Abandonado a medias tras … días sin jugar", "Lasciato a metà dopo … giorni senza giocare", "Largado após … dias sem jogar", "Blijven liggen na … dagen zonder spelen", "Odłożona po … dniach bez grania", "Заброшена через … дней без игры", "Закинута після … днів без гри", "… gün oynanmazsa yarım kalmış sayılır", "… 日遊ばないと放置中とみなす", "… 天没玩就算搁置", "… 天沒玩就算擱置", "…일 동안 플레이하지 않으면 멈춘 게임", "متروكة بعد … يومًا دون لعب", "… दिन न खेलने पर अधूरा छूटा"),
    "pile_going": (
        "Games I am playing right now are on the pile too", "Was ich gerade spiele, liegt auch auf dem Stapel", "Les jeux auxquels je joue en ce moment sont aussi sur la pile", "Lo que estoy jugando ahora también está en la pila", "Anche i giochi a cui sto giocando ora sono nella pila", "O que estou jogando agora também está na pilha", "Wat ik nu speel, ligt ook op de stapel", "Gry, w które właśnie gram, też są na kupce", "То, во что я играю сейчас, тоже лежит в горе", "Те, у що я граю зараз, теж лежить у горі", "Şu an oynadıklarım da yığında olsun", "今遊んでいるゲームも山に含める", "我正在玩的游戏也算在堆里", "我正在玩的遊戲也算在堆裡", "지금 플레이 중인 게임도 더미에 포함", "الألعاب التي ألعبها الآن في الكومة أيضًا", "जो मैं अभी खेल रहा/रही हूँ, वह भी ढेर में है"),
    "pile_cheer": (
        "Tell me when I have finished a game", "Bescheid geben, wenn ich ein Spiel durch habe", "Me prévenir quand j'ai fini un jeu", "Avisarme cuando haya acabado un juego", "Avvisami quando ho finito un gioco", "Avisar quando eu terminar um jogo", "Melden als ik een game heb uitgespeeld", "Powiadom, gdy ukończę grę", "Сообщать, когда я прошёл игру", "Повідомляти, коли я пройду гру", "Bir oyunu bitirdiğimde haber ver", "ゲームをクリアしたら知らせる", "我通关游戏时通知我", "我破關時通知我", "게임을 끝내면 알리기", "أخبرني عندما أنهي لعبة", "जब मैं कोई गेम पूरा करूँ तो बताएँ"),
    "pile_show": (
        "Open the pile", "Stapel öffnen", "Ouvrir la pile", "Abrir la pila", "Apri la pila", "Abrir a pilha", "Stapel openen", "Otwórz kupkę", "Открыть гору", "Відкрити гору", "Yığını aç", "山を開く", "打开游戏堆", "開啟遊戲堆", "더미 열기", "فتح الكومة", "ढेर खोलें"),
    "pile_look": (
        "Work it out anew", "Neu ausrechnen", "Recalculer", "Calcular de nuevo", "Ricalcola", "Calcular de novo", "Opnieuw uitrekenen", "Oblicz od nowa", "Посчитать заново", "Порахувати знову", "Yeniden hesapla", "計算し直す", "重新计算", "重新計算", "다시 계산", "الحساب من جديد", "फिर से गिनें"),
    "pile_touch": (
        "Really played for less than … minutes = never touched", "Weniger als … Minuten wirklich gespielt = nie angefasst", "Moins de … minutes vraiment jouées = jamais touché", "Menos de … minutos jugados de verdad = sin tocar", "Meno di … minuti giocati davvero = mai toccato", "Menos de … minutos realmente jogados = nunca tocado", "Minder dan … minuten echt gespeeld = nooit aangeraakt", "Naprawdę zagrane mniej niż … minut = nieruszona", "Меньше … минут настоящей игры = не тронута", "Менше ніж … хвилин справжньої гри = не торкана", "Gerçekte … dakikadan az oynanan = hiç dokunulmamış", "本当に遊んだ時間が … 分未満 = 未プレイ", "真正玩过不到 … 分钟 = 从没碰过", "真正玩過不到 … 分鐘 = 從沒碰過", "실제 플레이가 …분 미만 = 손대지 않음", "أقل من … دقيقة من اللعب الفعلي = لم تُلمس", "सच में … मिनट से कम खेला = कभी नहीं छुआ"),
    "pile_done": (
        "Finished from … % of the playthrough time", "Durchgespielt ab … % der Durchspielzeit", "Fini à partir de … % de la durée de jeu", "Acabado a partir del … % de la duración", "Finito dal … % della durata", "Terminado a partir de … % da duração", "Uitgespeeld vanaf … % van de speelduur", "Ukończona od … % czasu przejścia", "Пройдена начиная с … % времени прохождения", "Пройдена від … % часу проходження", "Bitirme süresinin % … kadarından itibaren bitmiş", "クリア時間の … % からクリア済み", "达到通关时长的 … % 即算通关", "達到破關時數的 … % 即算破關", "클리어 시간의 … %부터 끝낸 게임", "منتهية ابتداءً من … % من مدة الإنهاء", "पूरा करने के समय के … % से पूरा माना जाए"),
    "pile_done_hint": (
        "Steam does not say whether you saw the credits, so the hours have to do. If a game is wrong, set it by hand in the list.",
        "Steam verrät nicht, ob du den Abspann gesehen hast, also müssen die Stunden reichen. Stimmt es bei einem Spiel nicht, stell es in der Liste von Hand ein.",
        "Steam ne dit pas si tu as vu le générique, les heures doivent donc suffire. Si un jeu est mal classé, règle-le à la main dans la liste.",
        "Steam no dice si has visto los créditos, así que tienen que bastar las horas. Si un juego está mal, ponlo a mano en la lista.",
        "Steam non dice se hai visto i titoli di coda, quindi devono bastare le ore. Se un gioco è sbagliato, impostalo a mano nell'elenco.",
        "O Steam não diz se você viu os créditos, então as horas têm que bastar. Se um jogo estiver errado, defina-o à mão na lista.",
        "Steam zegt niet of je de aftiteling hebt gezien, dus moeten de uren volstaan. Klopt een game niet, stel hem dan met de hand in de lijst in.",
        "Steam nie mówi, czy widziałeś napisy końcowe, więc muszą wystarczyć godziny. Jeśli coś się nie zgadza, ustaw grę ręcznie na liście.",
        "Steam не говорит, видели ли вы титры, поэтому приходится верить часам. Если с игрой ошибка, задайте состояние вручную в списке.",
        "Steam не каже, чи бачили ви титри, тож мусить вистачити годин. Якщо з грою помилка, задайте стан вручну в списку.",
        "Steam jeneriği görüp görmediğini söylemez, bu yüzden saatler yetmek zorunda. Bir oyun yanlışsa listede elle ayarla.",
        "エンドロールを見たかどうかは Steam ではわからないため、時間で判断します。違うゲームは一覧で手動で設定してください。",
        "Steam 不会说明你是否看过片尾字幕，所以只能看时长。如果某个游戏不对，请在列表中手动设置。",
        "Steam 不會說明你是否看過片尾名單，所以只能看時數。如果某款遊戲不對，請在清單中手動設定。",
        "엔딩을 봤는지는 Steam이 알려 주지 않으므로 시간으로 판단합니다. 틀린 게임은 목록에서 직접 설정하세요.",
        "لا يخبر Steam إن كنت قد رأيت شارة النهاية، لذا يجب أن تكفي الساعات. إن كانت لعبة خاطئة فاضبطها يدويًا في القائمة.",
        "Steam नहीं बताता कि आपने अंत के क्रेडिट देखे या नहीं, इसलिए घंटों से काम चलाना पड़ता है। अगर कोई गेम ग़लत है, तो सूची में हाथ से सेट करें।"),
    "pile_full": (
        "All achievements = mastered", "Alle Achievements = gemeistert", "Tous les succès = maîtrisé", "Todos los logros = dominado", "Tutti gli achievement = padroneggiato", "Todas as conquistas = dominado", "Alle achievements = volledig beheerst", "Wszystkie osiągnięcia = opanowana", "Все достижения = освоена", "Усі досягнення = опанована", "Tüm başarımlar = ustalaşılmış", "全実績 = 極めた", "全部成就 = 精通", "全部成就 = 精通", "모든 도전 과제 = 마스터", "كل الإنجازات = متقنة", "सारी उपलब्धियाँ = महारत"),
    "pile_full_hint": (
        "Only if you unlocked them yourself. Games in which this program unlocked achievements do not count, and neither do games you never played.",
        "Nur wenn du sie selbst freigeschaltet hast. Spiele, in denen dieses Programm Achievements freigeschaltet hat, zählen nicht, und nie gespielte auch nicht. Schummeln gilt nicht.",
        "Seulement si tu les as débloqués toi-même. Les jeux où ce programme a débloqué des succès ne comptent pas, ni ceux auxquels tu n'as jamais joué.",
        "Solo si los has desbloqueado tú. No cuentan los juegos en los que este programa desbloqueó logros, ni los que nunca has jugado.",
        "Solo se li hai sbloccati tu. I giochi in cui questo programma ha sbloccato achievement non contano, e nemmeno quelli mai giocati.",
        "Só se você mesmo as desbloqueou. Jogos em que este programa desbloqueou conquistas não contam, nem os que você nunca jogou.",
        "Alleen als je ze zelf hebt ontgrendeld. Games waarin dit programma achievements ontgrendelde tellen niet, en nooit gespeelde games ook niet.",
        "Tylko jeśli odblokowałeś je samodzielnie. Gry, w których osiągnięcia odblokował ten program, się nie liczą, tak samo jak te, w które nigdy nie grałeś.",
        "Только если вы открыли их сами. Игры, где достижения открыла эта программа, не считаются, как и те, в которые вы не играли.",
        "Лише якщо ви відкрили їх самі. Ігри, де досягнення відкрила ця програма, не рахуються, як і ті, у які ви не грали.",
        "Yalnızca kendin açtıysan. Bu programın başarım açtığı oyunlar da hiç oynamadığın oyunlar da sayılmaz.",
        "自分で解除した場合だけです。このプログラムが実績を解除したゲームと、一度も遊んでいないゲームは数えません。",
        "仅限你自己解锁的。由本程序解锁过成就的游戏不算，从没玩过的游戏也不算。",
        "僅限你自己解鎖的。由本程式解鎖過成就的遊戲不算，從沒玩過的遊戲也不算。",
        "직접 달성한 경우에만 해당합니다. 이 프로그램이 도전 과제를 달성한 게임과 한 번도 플레이하지 않은 게임은 제외됩니다.",
        "فقط إن فتحتها بنفسك. لا تُحسب الألعاب التي فتح هذا البرنامج إنجازاتها، ولا الألعاب التي لم تلعبها قط.",
        "सिर्फ़ अगर आपने उन्हें खुद अनलॉक किया हो। जिन गेमों में इस प्रोग्राम ने उपलब्धियाँ अनलॉक कीं वे नहीं गिने जाते, और जो आपने कभी नहीं खेले वे भी नहीं।"),
    "pile_guess": (
        "Games without a known time: assume … hours (0 = leave open)", "Spiele ohne bekannte Zeit: … Stunden annehmen (0 = offen lassen)", "Jeux sans durée connue : supposer … heures (0 = laisser ouvert)", "Juegos sin duración conocida: suponer … horas (0 = dejar abierto)", "Giochi senza durata nota: supponi … ore (0 = lascia aperto)", "Jogos sem duração conhecida: supor … horas (0 = deixar em aberto)", "Games zonder bekende tijd: neem … uur aan (0 = open laten)", "Gry bez znanego czasu: przyjmij … godzin (0 = pozostaw otwarte)", "Игры без известного времени: считать … часов (0 = оставить открытым)", "Ігри без відомого часу: вважати … годин (0 = залишити відкритим)", "Süresi bilinmeyen oyunlar: … saat varsay (0 = açık bırak)", "時間がわからないゲームは … 時間とみなす（0 = 不明のまま）", "没有已知时长的游戏：按 … 小时计（0 = 保持未知）", "沒有已知時數的遊戲：以 … 小時計（0 = 保持未知）", "시간을 모르는 게임: …시간으로 가정 (0 = 비워 두기)", "ألعاب بلا مدة معروفة: افترض … ساعة (0 = تركها مفتوحة)", "जिन गेमों का समय पता नहीं: … घंटे मानें (0 = खुला छोड़ें)"),
    "pile_guess_hint": (
        "Used for the time left and for \"finished\". Such times are marked with ~.", "Gilt für die Restzeit und für „durchgespielt“. Solche Zeiten tragen ein ~.", "Sert au temps restant et à « fini ». Ces durées portent un ~.", "Vale para el tiempo restante y para «acabado». Esas duraciones llevan un ~.", "Vale per il tempo restante e per «finito». Queste durate hanno un ~.", "Vale para o tempo restante e para \"terminado\". Essas durações levam um ~.", "Geldt voor de resterende tijd en voor 'uitgespeeld'. Zulke tijden krijgen een ~.", "Dotyczy pozostałego czasu i „ukończonej”. Takie czasy mają znak ~.", "Действует для оставшегося времени и для «пройдена». Такое время отмечено знаком ~.", "Діє для решти часу й для «пройдена». Такий час позначено знаком ~.", "Kalan süre ve \"bitmiş\" için geçerlidir. Bu süreler ~ ile işaretlenir.", "残り時間と「クリア済み」の判定に使います。この時間には ~ が付きます。", "用于剩余时间和“已通关”。这类时长带有 ~。", "用於剩餘時間和「已破關」。這類時數帶有 ~。", "남은 시간과 '끝냄' 판단에 쓰입니다. 이런 시간에는 ~ 표시가 붙습니다.", "تُستخدم للوقت المتبقي ولحالة «منتهية». تحمل هذه المدد العلامة ~.", "बचे समय और \"पूरा\" के लिए लागू। ऐसे समय पर ~ का निशान होता है।"),
    "pile_igdb": (
        "Ask IGDB for missing times", "IGDB nach fehlenden Zeiten fragen", "Demander à IGDB les durées manquantes", "Preguntar a IGDB por las duraciones que faltan", "Chiedi a IGDB le durate mancanti", "Perguntar ao IGDB pelas durações que faltam", "IGDB naar ontbrekende tijden vragen", "Pytaj IGDB o brakujące czasy", "Спрашивать недостающее время у IGDB", "Питати відсутній час в IGDB", "Eksik süreleri IGDB'ye sor", "足りない時間を IGDB に問い合わせる", "向 IGDB 查询缺少的时长", "向 IGDB 查詢缺少的時數", "없는 시간을 IGDB에 묻기", "سؤال IGDB عن المدد الناقصة", "गायब समय IGDB से पूछें"),
    "pile_igdb_hint": (
        "Only with your own free IGDB key, the same one as for the playthrough times in the library. Without it only stored and own times count.",
        "Nur mit deinem eigenen kostenlosen IGDB-Schlüssel, demselben wie für die Durchspielzeiten in der Bibliothek. Ohne ihn zählen nur gespeicherte und eigene Zeiten.",
        "Seulement avec ta propre clé IGDB gratuite, la même que pour les durées de jeu de la bibliothèque. Sans elle, seules comptent les durées enregistrées et les tiennes.",
        "Solo con tu propia clave gratuita de IGDB, la misma que para las duraciones de la biblioteca. Sin ella solo cuentan las guardadas y las tuyas.",
        "Solo con la tua chiave IGDB gratuita, la stessa delle durate nella libreria. Senza, contano solo quelle salvate e le tue.",
        "Só com a sua própria chave gratuita do IGDB, a mesma das durações na biblioteca. Sem ela, só contam as salvas e as suas.",
        "Alleen met je eigen gratis IGDB-sleutel, dezelfde als voor de speelduur in de bibliotheek. Zonder die sleutel tellen alleen opgeslagen en eigen tijden.",
        "Tylko z twoim własnym darmowym kluczem IGDB, tym samym co dla czasów przejścia w bibliotece. Bez niego liczą się tylko zapisane i własne czasy.",
        "Только с вашим собственным бесплатным ключом IGDB, тем же, что для времени прохождения в библиотеке. Без него считается только сохранённое и ваше время.",
        "Лише з вашим власним безкоштовним ключем IGDB, тим самим, що для часу проходження в бібліотеці. Без нього рахується лише збережений і ваш час.",
        "Yalnızca kendi ücretsiz IGDB anahtarınla; kütüphanedeki bitirme süreleriyle aynı anahtar. Onsuz yalnızca kayıtlı ve kendi sürelerin sayılır.",
        "自分の無料 IGDB キーがある場合だけです（ライブラリのクリア時間と同じキー）。ない場合は、保存済みの時間と自分の時間だけを使います。",
        "仅在你有自己的免费 IGDB 密钥时，与游戏库通关时长用的是同一个。没有时只用已保存的和你自己的时长。",
        "僅在你有自己的免費 IGDB 金鑰時，與遊戲庫破關時數用的是同一個。沒有時只用已儲存的和你自己的時數。",
        "직접 받은 무료 IGDB 키가 있을 때만 가능하며, 라이브러리의 클리어 시간과 같은 키입니다. 없으면 저장된 시간과 직접 입력한 시간만 씁니다.",
        "فقط بمفتاح IGDB المجاني الخاص بك، وهو نفسه المستخدم لمدد الإنهاء في المكتبة. من دونه لا تُحسب إلا المدد المحفوظة ومددك أنت.",
        "सिर्फ़ आपकी अपनी मुफ़्त IGDB कुंजी के साथ, वही जो लाइब्रेरी में पूरा करने के समय के लिए है। उसके बिना सिर्फ़ सहेजे हुए और आपके अपने समय गिने जाते हैं।"),
    "pile_free": (
        "Count free games", "Gratis-Spiele mitzählen", "Compter les jeux gratuits", "Contar los juegos gratuitos", "Conta i giochi gratuiti", "Contar jogos gratuitos", "Gratis games meetellen", "Licz darmowe gry", "Считать бесплатные игры", "Рахувати безкоштовні ігри", "Ücretsiz oyunları say", "無料ゲームも数える", "计入免费游戏", "計入免費遊戲", "무료 게임 포함", "احتساب الألعاب المجانية", "मुफ़्त गेम गिनें"),
    "pile_family": (
        "Count games borrowed from the Steam family", "Aus der Steam-Familie geliehene Spiele mitzählen", "Compter les jeux empruntés à la famille Steam", "Contar los juegos prestados de la familia de Steam", "Conta i giochi presi in prestito dalla famiglia di Steam", "Contar jogos emprestados da família Steam", "Games geleend uit de Steam-familie meetellen", "Licz gry pożyczone z rodziny Steam", "Считать игры, взятые у семьи Steam", "Рахувати ігри, позичені в родини Steam", "Steam ailesinden ödünç alınan oyunları say", "Steam ファミリーから借りたゲームも数える", "计入从 Steam 家庭借来的游戏", "計入從 Steam 家庭借來的遊戲", "Steam 가족에게 빌린 게임 포함", "احتساب الألعاب المستعارة من عائلة Steam", "Steam परिवार से उधार लिए गेम गिनें"),
    "pile_never": (
        "Not on the pile", "Nicht auf den Stapel", "Pas sur la pile", "Fuera de la pila", "Non nella pila", "Fora da pilha", "Niet op de stapel", "Nie na kupce", "Не в гору", "Не в гору", "Yığına koyma", "山に入れないゲーム", "不放进堆里", "不放進堆裡", "더미에 넣지 않을 게임", "ليست في الكومة", "ढेर में नहीं"),
    "pile_never_hint": (
        "AppIDs, separated by commas: benchmarks and tools, for example.", "AppIDs, durch Kommas getrennt: zum Beispiel Benchmarks und Werkzeuge.", "AppID séparés par des virgules : par exemple des benchmarks et des outils.", "AppID separados por comas: por ejemplo, benchmarks y herramientas.", "AppID separati da virgole: per esempio benchmark e strumenti.", "AppIDs separados por vírgulas: por exemplo, benchmarks e ferramentas.", "AppID's, gescheiden door komma's: bijvoorbeeld benchmarks en hulpprogramma's.", "AppID oddzielone przecinkami: na przykład benchmarki i narzędzia.", "AppID через запятую: например, бенчмарки и утилиты.", "AppID через кому: наприклад, бенчмарки й утиліти.", "Virgülle ayrılmış AppID'ler: örneğin performans testleri ve araçlar.", "コンマ区切りの AppID。例：ベンチマークやツール。", "AppID，用逗号分隔：例如跑分软件和工具。", "AppID，以逗號分隔：例如跑分軟體和工具。", "쉼표로 구분한 AppID: 예를 들어 벤치마크와 도구.", "معرّفات AppID مفصولة بفواصل: مثل برامج قياس الأداء والأدوات.", "AppID, कॉमा से अलग: जैसे बेंचमार्क और टूल।"),
    "pile_next_max": (
        "Suggest only games with at most … hours left (0 = any)", "Nur Spiele mit höchstens … Stunden Rest vorschlagen (0 = alle)", "Ne proposer que des jeux avec au plus … heures restantes (0 = tous)", "Proponer solo juegos con … horas restantes como máximo (0 = todos)", "Proponi solo giochi con al massimo … ore rimaste (0 = tutti)", "Sugerir só jogos com no máximo … horas restantes (0 = todos)", "Alleen games met hoogstens … uur over voorstellen (0 = alle)", "Proponuj tylko gry, do których końca zostało najwyżej … godzin (0 = wszystkie)", "Предлагать только игры, где осталось не больше … часов (0 = любые)", "Пропонувати лише ігри, де лишилося не більше … годин (0 = будь-які)", "Yalnızca en fazla … saati kalan oyunları öner (0 = hepsi)", "残り … 時間以下のゲームだけを提案する（0 = すべて）", "只推荐剩余不超过 … 小时的游戏（0 = 不限）", "只推薦剩餘不超過 … 小時的遊戲（0 = 不限）", "남은 시간이 …시간 이하인 게임만 추천 (0 = 모두)", "اقتراح الألعاب التي بقي لها … ساعة على الأكثر فقط (0 = الكل)", "सिर्फ़ वे गेम सुझाएँ जिनमें ज़्यादा से ज़्यादा … घंटे बचे हों (0 = सभी)"),
    "pile_pace": (
        "I play … hours a week (0 = work it out)", "Ich spiele … Stunden pro Woche (0 = ausrechnen)", "Je joue … heures par semaine (0 = calculer)", "Juego … horas por semana (0 = calcularlo)", "Gioco … ore a settimana (0 = calcola)", "Eu jogo … horas por semana (0 = calcular)", "Ik speel … uur per week (0 = uitrekenen)", "Gram … godzin tygodniowo (0 = oblicz)", "Я играю … часов в неделю (0 = посчитать)", "Я граю … годин на тиждень (0 = порахувати)", "Haftada … saat oynuyorum (0 = hesapla)", "週に … 時間遊ぶ（0 = 計算する）", "我每周玩 … 小时（0 = 自动计算）", "我每週玩 … 小時（0 = 自動計算）", "일주일에 …시간 플레이 (0 = 계산)", "ألعب … ساعة في الأسبوع (0 = احسبها)", "मैं हफ़्ते में … घंटे खेलता/खेलती हूँ (0 = हिसाब लगाएँ)"),
    "pile_pace_hint": (
        "Worked out from your play diary, or from the last two weeks at Steam while the diary is young. Idling is not playing.",
        "Kommt aus deinem Spieltagebuch, oder aus den letzten zwei Wochen bei Steam, solange das Tagebuch noch jung ist. Idlen ist nicht Spielen.",
        "Calculé à partir de ton journal de jeu, ou des deux dernières semaines chez Steam tant que le journal est récent. L'idle n'est pas du jeu.",
        "Se calcula con tu diario de juego, o con las dos últimas semanas de Steam mientras el diario sea reciente. El idle no es jugar.",
        "Calcolato dal tuo diario di gioco, o dalle ultime due settimane di Steam finché il diario è giovane. L'idle non è giocare.",
        "Calculado pelo seu diário de jogo, ou pelas últimas duas semanas do Steam enquanto o diário for novo. Idle não é jogar.",
        "Komt uit je speeldagboek, of uit de laatste twee weken bij Steam zolang het dagboek nog jong is. Idlen is geen spelen.",
        "Obliczane z dziennika gry albo z ostatnich dwóch tygodni na Steamie, dopóki dziennik jest młody. Idling to nie granie.",
        "Считается по дневнику игр или по последним двум неделям в Steam, пока дневник ещё молод. Айдл — это не игра.",
        "Рахується за щоденником ігор або за останніми двома тижнями в Steam, поки щоденник ще молодий. Айдл — це не гра.",
        "Oyun günlüğünden, günlük henüz yeniyse Steam'deki son iki haftadan hesaplanır. Idle oynamak değildir.",
        "プレイ日記から計算します。日記がまだ新しいうちは、Steam の直近 2 週間を使います。放置は遊びではありません。",
        "根据你的游戏日记计算；日记还不够久时，用 Steam 最近两周的数据。挂机不算玩。",
        "根據你的遊戲日記計算；日記還不夠久時，用 Steam 最近兩週的資料。掛機不算玩。",
        "플레이 일기로 계산하며, 일기가 아직 짧으면 Steam의 최근 2주를 씁니다. 방치는 플레이가 아닙니다.",
        "تُحسب من يوميات اللعب، أو من آخر أسبوعين لدى Steam ما دامت اليوميات حديثة. التشغيل الخامل ليس لعبًا.",
        "आपकी खेल डायरी से गिना जाता है, या जब तक डायरी नई है, Steam के पिछले दो हफ़्तों से। आइडल करना खेलना नहीं है।"),
    "pile_pace_days": (
        "Work it out from the last … days", "Aus den letzten … Tagen ausrechnen", "Calculer sur les … derniers jours", "Calcularlo con los últimos … días", "Calcola dagli ultimi … giorni", "Calcular pelos últimos … dias", "Uitrekenen uit de laatste … dagen", "Oblicz z ostatnich … dni", "Считать по последним … дням", "Рахувати за останніми … днями", "Son … günden hesapla", "直近 … 日間から計算する", "根据最近 … 天计算", "根據最近 … 天計算", "최근 …일로 계산", "الحساب من آخر … يومًا", "पिछले … दिनों से हिसाब लगाएँ"),
    "pile_reading": (
        "The pile is being counted …", "Der Stapel wird gezählt …", "La pile est en cours de comptage …", "Contando la pila …", "La pila viene contata …", "A pilha está sendo contada …", "De stapel wordt geteld …", "Kupka jest liczona …", "Гора пересчитывается …", "Гору рахують …", "Yığın sayılıyor …", "山を数えています…", "正在清点游戏堆…", "正在清點遊戲堆…", "더미를 세는 중 …", "يجري عدّ الكومة …", "ढेर गिना जा रहा है …"),
    "pile_not_read": (
        "The pile has not been counted yet.", "Der Stapel ist noch nicht gezählt.", "La pile n'a pas encore été comptée.", "La pila aún no se ha contado.", "La pila non è ancora stata contata.", "A pilha ainda não foi contada.", "De stapel is nog niet geteld.", "Kupka nie została jeszcze policzona.", "Гора ещё не посчитана.", "Гору ще не порахували.", "Yığın henüz sayılmadı.", "山はまだ数えていません。", "还没有清点游戏堆。", "還沒有清點遊戲堆。", "아직 더미를 세지 않았습니다.", "لم تُعدّ الكومة بعد.", "ढेर अभी तक गिना नहीं गया है।"),
    "pile_no_times": (
        "No playthrough times are known yet. Enter a free IGDB key in the settings of the library, or right-click a game to type in its time.",
        "Noch sind keine Durchspielzeiten bekannt. Trag in den Einstellungen der Bibliothek einen kostenlosen IGDB-Schlüssel ein, oder tippe die Zeit per Rechtsklick auf ein Spiel selbst ein.",
        "Aucune durée de jeu n'est encore connue. Saisis une clé IGDB gratuite dans les paramètres de la bibliothèque, ou fais un clic droit sur un jeu pour entrer sa durée.",
        "Aún no se conoce ninguna duración. Escribe una clave gratuita de IGDB en los ajustes de la biblioteca, o haz clic derecho en un juego para poner su duración.",
        "Non si conosce ancora nessuna durata. Inserisci una chiave IGDB gratuita nelle impostazioni della libreria, oppure fai clic destro su un gioco per scriverne la durata.",
        "Ainda não há durações conhecidas. Digite uma chave gratuita do IGDB nas configurações da biblioteca, ou clique com o botão direito em um jogo para digitar a duração.",
        "Er is nog geen speelduur bekend. Voer in de instellingen van de bibliotheek een gratis IGDB-sleutel in, of klik met rechts op een game om de tijd zelf in te typen.",
        "Nie są jeszcze znane żadne czasy przejścia. Wpisz darmowy klucz IGDB w ustawieniach biblioteki albo kliknij grę prawym przyciskiem i wpisz jej czas.",
        "Время прохождения пока неизвестно. Введите бесплатный ключ IGDB в настройках библиотеки или щёлкните игру правой кнопкой и впишите время сами.",
        "Час проходження ще невідомий. Введіть безкоштовний ключ IGDB у налаштуваннях бібліотеки або клацніть гру правою кнопкою й впишіть час самі.",
        "Henüz bilinen bitirme süresi yok. Kütüphane ayarlarına ücretsiz bir IGDB anahtarı gir ya da bir oyuna sağ tıklayıp süresini yaz.",
        "クリア時間がまだわかりません。ライブラリの設定に無料の IGDB キーを入力するか、ゲームを右クリックして時間を入力してください。",
        "还没有已知的通关时长。请在游戏库设置中填写免费的 IGDB 密钥，或右键点击游戏自己输入时长。",
        "還沒有已知的破關時數。請在遊戲庫設定中填寫免費的 IGDB 金鑰，或在遊戲上按右鍵自己輸入時數。",
        "아직 알려진 클리어 시간이 없습니다. 라이브러리 설정에 무료 IGDB 키를 입력하거나, 게임을 오른쪽 클릭해 시간을 직접 입력하세요.",
        "لا توجد مدد إنهاء معروفة بعد. أدخل مفتاح IGDB مجانيًا في إعدادات المكتبة، أو انقر لعبة بالزر الأيمن لكتابة مدتها.",
        "अभी पूरा करने का कोई समय पता नहीं है। लाइब्रेरी की सेटिंग्स में मुफ़्त IGDB कुंजी डालें, या किसी गेम पर राइट-क्लिक करके उसका समय लिखें।"),
    "pile_empty": (
        "The pile is empty. Either you are done, or you are not counting honestly.", "Der Stapel ist leer. Entweder bist du fertig, oder du zählst nicht ehrlich.", "La pile est vide. Soit tu as tout fini, soit tu ne comptes pas honnêtement.", "La pila está vacía. O has terminado, o no estás contando con sinceridad.", "La pila è vuota. O hai finito, o non conti onestamente.", "A pilha está vazia. Ou você terminou tudo, ou não está contando com honestidade.", "De stapel is leeg. Je bent klaar, of je telt niet eerlijk.", "Kupka jest pusta. Albo skończyłeś, albo nie liczysz uczciwie.", "Гора пуста. Либо вы всё прошли, либо считаете нечестно.", "Гора порожня. Або ви все пройшли, або рахуєте нечесно.", "Yığın boş. Ya her şeyi bitirdin ya da dürüst saymıyorsun.", "山は空です。全部終わったか、正直に数えていないかのどちらかです。", "堆是空的。要么你都通关了，要么你数得不老实。", "堆是空的。要麼你都破關了，要麼你數得不老實。", "더미가 비었습니다. 다 끝냈거나, 솔직하게 세지 않았거나 둘 중 하나입니다.", "الكومة فارغة. إما أنك أنهيت كل شيء، أو أنك لا تعدّ بصدق.", "ढेर खाली है। या तो आपने सब पूरा कर लिया, या आप ईमानदारी से नहीं गिन रहे।"),
    "pile_sum": (
        "Games on the pile: {n}, time left: {time}", "Spiele auf dem Stapel: {n}, Restzeit: {time}", "Jeux sur la pile : {n}, temps restant : {time}", "Juegos en la pila: {n}, tiempo restante: {time}", "Giochi nella pila: {n}, tempo restante: {time}", "Jogos na pilha: {n}, tempo restante: {time}", "Games op de stapel: {n}, resterende tijd: {time}", "Gry na kupce: {n}, pozostały czas: {time}", "Игр в горе: {n}, осталось времени: {time}", "Ігор у горі: {n}, лишилося часу: {time}", "Yığındaki oyunlar: {n}, kalan süre: {time}", "山にあるゲーム：{n}、残り時間：{time}", "堆里的游戏：{n}，剩余时间：{time}", "堆裡的遊戲：{n}，剩餘時間：{time}", "더미의 게임: {n}, 남은 시간: {time}", "الألعاب في الكومة: {n}، الوقت المتبقي: {time}", "ढेर में गेम: {n}, बचा समय: {time}"),
    "pile_unknown": (
        "without a known time: {n}", "ohne bekannte Zeit: {n}", "sans durée connue : {n}", "sin duración conocida: {n}", "senza durata nota: {n}", "sem duração conhecida: {n}", "zonder bekende tijd: {n}", "bez znanego czasu: {n}", "без известного времени: {n}", "без відомого часу: {n}", "süresi bilinmeyen: {n}", "時間が不明：{n}", "没有已知时长：{n}", "沒有已知時數：{n}", "시간을 모름: {n}", "بلا مدة معروفة: {n}", "जिनका समय पता नहीं: {n}"),
    "pile_pace_text": (
        "at {hours} h a week that takes {time}", "bei {hours} h pro Woche dauert das {time}", "à {hours} h par semaine, il faut {time}", "con {hours} h por semana tardas {time}", "con {hours} h a settimana ci vogliono {time}", "com {hours} h por semana leva {time}", "met {hours} u per week duurt dat {time}", "przy {hours} h tygodniowo zajmie to {time}", "при {hours} ч в неделю это займёт {time}", "за {hours} год на тиждень це триватиме {time}", "haftada {hours} saatle {time} sürer", "週 {hours} 時間なら {time} かかります", "每周 {hours} 小时，需要 {time}", "每週 {hours} 小時，需要 {time}", "일주일에 {hours}시간이면 {time} 걸립니다", "بمعدل {hours} ساعة في الأسبوع يستغرق ذلك {time}", "हफ़्ते में {hours} घंटे के हिसाब से {time} लगेंगे"),
    "pile_pace_none": (
        "at your current pace: never", "bei deinem jetzigen Tempo: nie", "à ton rythme actuel : jamais", "a tu ritmo actual: nunca", "al ritmo attuale: mai", "no seu ritmo atual: nunca", "in je huidige tempo: nooit", "w obecnym tempie: nigdy", "в вашем нынешнем темпе: никогда", "у вашому нинішньому темпі: ніколи", "şu anki hızınla: asla", "今のペースでは：永遠に終わりません", "按你现在的速度：永远玩不完", "依你現在的速度：永遠玩不完", "지금 속도로는: 영원히 못 끝냅니다", "بوتيرتك الحالية: أبدًا", "आपकी अभी की रफ़्तार से: कभी नहीं"),
    "pile_trend": (
        "since {date}: {n} games", "seit {date}: {n} Spiele", "depuis le {date} : {n} jeux", "desde el {date}: {n} juegos", "dal {date}: {n} giochi", "desde {date}: {n} jogos", "sinds {date}: {n} games", "od {date}: gry {n}", "с {date}: игр {n}", "з {date}: ігор {n}", "{date} tarihinden beri: {n} oyun", "{date} から：{n} 本", "自 {date} 起：{n} 款", "自 {date} 起：{n} 款", "{date}부터: 게임 {n}", "منذ {date}: {n} لعبة", "{date} से: {n} गेम"),
    "pile_share": (
        "Finished: {n} %", "Geschafft: {n} %", "Terminé : {n} %", "Completado: {n} %", "Completato: {n} %", "Concluído: {n} %", "Voltooid: {n} %", "Ukończono: {n} %", "Пройдено: {n} %", "Пройдено: {n} %", "Tamamlanan: % {n}", "達成：{n} %", "已完成：{n} %", "已完成：{n} %", "완료: {n} %", "المكتمل: {n} %", "पूरे हुए: {n} %"),
    "pile_report_next": (
        "Next: {names}", "Als Nächstes: {names}", "Ensuite : {names}", "A continuación: {names}", "Prossimi: {names}", "Em seguida: {names}", "Hierna: {names}", "Następne: {names}", "Дальше: {names}", "Далі: {names}", "Sırada: {names}", "次は：{names}", "接下来：{names}", "接下來：{names}", "다음: {names}", "التالي: {names}", "आगे: {names}"),
    "pile_cheer_text": (
        "Finished: {names}. One less on the pile!", "Durchgespielt: {names}. Einer weniger auf dem Stapel!", "Fini : {names}. Un de moins sur la pile !", "Acabado: {names}. ¡Uno menos en la pila!", "Finito: {names}. Uno in meno nella pila!", "Terminado: {names}. Um a menos na pilha!", "Uitgespeeld: {names}. Eén minder op de stapel!", "Ukończone: {names}. Jedna mniej na kupce!", "Пройдено: {names}. В горе стало на одну меньше!", "Пройдено: {names}. У горі на одну менше!", "Bitti: {names}. Yığında bir eksik!", "クリア：{names}。山が 1 つ減りました！", "已通关：{names}。堆里又少了一个！", "已破關：{names}。堆裡又少了一款！", "끝냄: {names}. 더미에서 하나 줄었습니다!", "انتهت: {names}. نقصت الكومة واحدة!", "पूरा हुआ: {names}. ढेर में एक कम!"),
    "pile_state_new": (
        "Never touched", "Nie angefasst", "Jamais touché", "Sin tocar", "Mai toccato", "Nunca tocado", "Nooit aangeraakt", "Nieruszona", "Не тронута", "Не торкана", "Hiç dokunulmamış", "未プレイ", "从没碰过", "從沒碰過", "손대지 않음", "لم تُلمس", "कभी नहीं छुआ"),
    "pile_state_going": (
        "Playing", "Spiele ich gerade", "En cours", "Jugando", "In corso", "Jogando", "Speel ik nu", "Gram teraz", "Играю сейчас", "Граю зараз", "Oynuyorum", "プレイ中", "正在玩", "正在玩", "플레이 중", "ألعبها الآن", "अभी खेल रहे हैं"),
    "pile_state_stalled": (
        "Left lying", "Liegen geblieben", "Laissé de côté", "A medias", "Lasciato a metà", "Largado", "Blijven liggen", "Odłożona", "Заброшена", "Закинута", "Yarım kalmış", "放置中", "搁置", "擱置", "하다 멈춤", "متروكة", "अधूरा छूटा"),
    "pile_state_done": (
        "Finished", "Durchgespielt", "Fini", "Acabado", "Finito", "Terminado", "Uitgespeeld", "Ukończona", "Пройдена", "Пройдена", "Bitmiş", "クリア済み", "已通关", "已破關", "끝냄", "منتهية", "पूरा"),
    "pile_state_full": (
        "Mastered", "Gemeistert", "Maîtrisé", "Dominado", "Padroneggiato", "Dominado", "Volledig beheerst", "Opanowana", "Освоена", "Опанована", "Ustalaşılmış", "極めた", "精通", "精通", "마스터", "متقنة", "महारत"),
    "pile_state_dropped": (
        "Given up", "Aufgegeben", "Abandonné", "Abandonado", "Abbandonato", "Abandonado", "Opgegeven", "Porzucona", "Брошена насовсем", "Покинута назавжди", "Vazgeçilmiş", "あきらめた", "已放弃", "已放棄", "포기함", "تخليت عنها", "छोड़ दिया"),
    "pile_state_endless": (
        "Never ends", "Endet nie", "Sans fin", "Sin final", "Senza fine", "Sem fim", "Eindigt nooit", "Bez końca", "Без конца", "Без кінця", "Sonu yok", "終わりなし", "没有结局", "沒有結局", "끝이 없음", "بلا نهاية", "कभी खत्म नहीं"),
    "pile_state_auto": (
        "Decide automatically", "Automatisch bestimmen", "Décider automatiquement", "Decidir automáticamente", "Decidi automaticamente", "Decidir automaticamente", "Automatisch bepalen", "Określ automatycznie", "Определять автоматически", "Визначати автоматично", "Otomatik belirle", "自動で判定", "自动判断", "自動判斷", "자동으로 정하기", "تحديد تلقائي", "अपने आप तय करें"),
    "pile_show_next": (
        "What to finish next", "Was als Nächstes durchspielen", "Quoi finir ensuite", "Qué acabar a continuación", "Cosa finire dopo", "O que terminar em seguida", "Wat nu uitspelen", "Co ukończyć następne", "Что пройти следующим", "Що пройти наступним", "Sırada ne bitirilsin", "次にクリアするもの", "接下来通关什么", "接下來破關什麼", "다음에 끝낼 게임", "ما الذي تنهيه تاليًا", "आगे क्या पूरा करें"),
    "pile_show_all": (
        "All games", "Alle Spiele", "Tous les jeux", "Todos los juegos", "Tutti i giochi", "Todos os jogos", "Alle games", "Wszystkie gry", "Все игры", "Усі ігри", "Tüm oyunlar", "すべてのゲーム", "所有游戏", "所有遊戲", "모든 게임", "كل الألعاب", "सभी गेम"),
    "pile_col_state": (
        "State", "Stand", "État", "Estado", "Stato", "Estado", "Status", "Stan", "Состояние", "Стан", "Durum", "状態", "状态", "狀態", "상태", "الحالة", "स्थिति"),
    "pile_col_need": (
        "Playthrough time", "Durchspielzeit", "Durée de jeu", "Duración", "Durata", "Duração", "Speelduur", "Czas przejścia", "Время прохождения", "Час проходження", "Bitirme süresi", "クリア時間", "通关时长", "破關時數", "클리어 시간", "مدة الإنهاء", "पूरा करने का समय"),
    "pile_col_left": (
        "Time left", "Restzeit", "Temps restant", "Tiempo restante", "Tempo restante", "Tempo restante", "Resterende tijd", "Pozostały czas", "Осталось", "Лишилося", "Kalan süre", "残り時間", "剩余时间", "剩餘時間", "남은 시간", "الوقت المتبقي", "बचा समय"),
    "pile_col_share": (
        "Progress", "Fortschritt", "Progression", "Progreso", "Progresso", "Progresso", "Voortgang", "Postęp", "Прогресс", "Поступ", "İlerleme", "進み具合", "进度", "進度", "진행도", "التقدم", "प्रगति"),
    "pile_mark": (
        "Set state …", "Stand setzen …", "Définir l'état …", "Poner estado …", "Imposta stato …", "Definir estado …", "Status instellen …", "Ustaw stan …", "Задать состояние …", "Задати стан …", "Durumu ayarla …", "状態を設定…", "设置状态…", "設定狀態…", "상태 설정 …", "ضبط الحالة …", "स्थिति सेट करें …"),
    "pile_first": (
        "Select a game in the list first.", "Markiere zuerst ein Spiel in der Liste.", "Sélectionne d'abord un jeu dans la liste.", "Selecciona primero un juego de la lista.", "Seleziona prima un gioco nell'elenco.", "Selecione primeiro um jogo na lista.", "Selecteer eerst een game in de lijst.", "Najpierw zaznacz grę na liście.", "Сначала выберите игру в списке.", "Спершу виберіть гру в списку.", "Önce listeden bir oyun seç.", "先に一覧でゲームを選択してください。", "请先在列表中选择一个游戏。", "請先在清單中選擇一款遊戲。", "먼저 목록에서 게임을 선택하세요.", "حدّد لعبة في القائمة أولًا.", "पहले सूची में कोई गेम चुनें।"),
    "ph_pile": (
        "Who sees the pile of shame", "Wer den Stapel der Schande sieht", "Qui voit la pile de la honte", "Quién ve la pila de la vergüenza", "Chi vede la pila della vergogna", "Quem vê a pilha da vergonha", "Wie de stapel der schaamte ziet", "Kto widzi kupkę wstydu", "Кто видит гору позора", "Хто бачить гору сорому", "Utanç yığınını kim görür", "積みゲーの山を見られる人", "谁能看到吃灰游戏堆", "誰能看到積灰遊戲堆", "쌓아 둔 게임 더미를 볼 수 있는 사람", "من يرى كومة العار", "शर्म का ढेर कौन देख सकता है"),
    "ph_pile_hint": (
        "The phone gets the names of your games with their state, your own hours, the playthrough time and when you last really played. It can also set the state of a game.",
        "Das Handy bekommt die Namen deiner Spiele mit ihrem Stand, deine eigenen Stunden, die Durchspielzeit und wann du zuletzt wirklich gespielt hast. Es kann auch den Stand eines Spiels setzen.",
        "Le téléphone reçoit les noms de tes jeux avec leur état, tes propres heures, la durée de jeu et la dernière fois que tu as vraiment joué. Il peut aussi définir l'état d'un jeu.",
        "El móvil recibe los nombres de tus juegos con su estado, tus propias horas, la duración y cuándo jugaste de verdad por última vez. También puede cambiar el estado de un juego.",
        "Il telefono riceve i nomi dei tuoi giochi con il loro stato, le tue ore, la durata e quando hai giocato davvero l'ultima volta. Può anche impostare lo stato di un gioco.",
        "O celular recebe os nomes dos seus jogos com o estado, suas próprias horas, a duração e quando você realmente jogou pela última vez. Ele também pode definir o estado de um jogo.",
        "De telefoon krijgt de namen van je games met hun status, je eigen uren, de speelduur en wanneer je voor het laatst echt speelde. Hij kan ook de status van een game instellen.",
        "Telefon dostaje nazwy twoich gier z ich stanem, twoje własne godziny, czas przejścia i datę ostatniego prawdziwego grania. Może też ustawić stan gry.",
        "Телефон получает названия ваших игр с их состоянием, ваши собственные часы, время прохождения и дату последней настоящей игры. Он также может задать состояние игры.",
        "Телефон отримує назви ваших ігор з їхнім станом, ваші власні години, час проходження й дату останньої справжньої гри. Він також може задати стан гри.",
        "Telefon oyunlarının adlarını durumlarıyla, kendi saatlerini, bitirme süresini ve en son ne zaman gerçekten oynadığını alır. Bir oyunun durumunu da ayarlayabilir.",
        "スマホには、ゲーム名と状態、自分のプレイ時間、クリア時間、最後に本当に遊んだ日が届きます。ゲームの状態を設定することもできます。",
        "手机会收到你的游戏名称及其状态、你自己的时长、通关时长和你上次真正游玩的时间。它也可以设置游戏的状态。",
        "手機會收到你的遊戲名稱及其狀態、你自己的時數、破關時數和你上次真正遊玩的時間。它也可以設定遊戲的狀態。",
        "휴대폰은 게임 이름과 상태, 직접 플레이한 시간, 클리어 시간, 마지막으로 실제 플레이한 날을 받습니다. 게임의 상태를 설정할 수도 있습니다.",
        "يحصل الهاتف على أسماء ألعابك مع حالتها، وساعاتك أنت، ومدة الإنهاء، ومتى لعبت فعلًا آخر مرة. ويمكنه أيضًا ضبط حالة لعبة.",
        "फ़ोन को आपके गेमों के नाम उनकी स्थिति के साथ, आपके अपने घंटे, पूरा करने का समय और आपने आख़िरी बार सच में कब खेला, यह मिलता है। वह किसी गेम की स्थिति भी सेट कर सकता है।"),
    "ph_no_pile": (
        "This phone may not see the pile of shame.", "Dieses Handy darf den Stapel der Schande nicht sehen.", "Ce téléphone ne peut pas voir la pile de la honte.", "Este móvil no puede ver la pila de la vergüenza.", "Questo telefono non può vedere la pila della vergogna.", "Este celular não pode ver a pilha da vergonha.", "Deze telefoon mag de stapel der schaamte niet zien.", "Ten telefon nie może zobaczyć kupki wstydu.", "Этому телефону нельзя видеть гору позора.", "Цьому телефону не можна бачити гору сорому.", "Bu telefon utanç yığınını göremez.", "このスマホは積みゲーの山を見られません。", "这部手机不能查看吃灰游戏堆。", "這支手機不能查看積灰遊戲堆。", "이 휴대폰은 쌓아 둔 게임 더미를 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية كومة العار.", "यह फ़ोन शर्म का ढेर नहीं देख सकता।"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
