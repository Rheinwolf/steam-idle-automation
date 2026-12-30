"""Texts about games that can no longer be bought (v3.4.7), in all 17 languages.

One row per key, in the order of ``LANGS``. What the trophy cabinet says the same way is not said twice (``trophy_look`` and others).
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "gone_title": (
        "No longer for sale", "Nicht mehr zu kaufen", "Plus en vente", "Ya no se vende", "Non più in vendita", "Fora de venda", "Niet meer te koop", "Już nie do kupienia", "Больше не продаётся", "Більше не продається", "Artık satılmıyor", "もう買えないゲーム", "已停售", "已停售", "더 이상 판매되지 않음", "لم تعد تُباع", "अब बिक्री में नहीं"),
    "gone_hint": (
        "Games of yours that have vanished from Steam's shop. You keep them and can go on playing, but nobody else can buy them there any longer. Steam does not say when that happened, so the date is the day on which this program noticed.",
        "Spiele von dir, die aus Steams Shop verschwunden sind. Du behältst sie und kannst weiterspielen, aber sonst kann sie dort niemand mehr kaufen. Steam sagt nicht, wann das war. Das Datum ist deshalb der Tag, an dem es diesem Programm aufgefallen ist.",
        "Tes jeux qui ont disparu de la boutique Steam. Tu les gardes et peux continuer à y jouer, mais plus personne ne peut les y acheter. Steam ne dit pas quand c'est arrivé : la date est donc le jour où ce programme l'a remarqué.",
        "Juegos tuyos que han desaparecido de la tienda de Steam. Los conservas y puedes seguir jugando, pero nadie más puede comprarlos allí. Steam no dice cuándo ocurrió, así que la fecha es el día en que este programa lo notó.",
        "Giochi tuoi spariti dal negozio di Steam. Li tieni e puoi continuare a giocare, ma nessun altro può più comprarli lì. Steam non dice quando è successo, quindi la data è il giorno in cui questo programma se n'è accorto.",
        "Jogos seus que sumiram da loja da Steam. Você fica com eles e pode continuar jogando, mas ninguém mais pode comprá-los lá. A Steam não diz quando isso aconteceu, então a data é o dia em que este programa percebeu.",
        "Games van jou die uit de winkel van Steam zijn verdwenen. Je houdt ze en kunt blijven spelen, maar niemand anders kan ze daar nog kopen. Steam zegt niet wanneer dat was, dus de datum is de dag waarop dit programma het merkte.",
        "Twoje gry, które zniknęły ze sklepu Steam. Zostają u ciebie i możesz grać dalej, ale nikt inny już ich tam nie kupi. Steam nie podaje, kiedy to się stało, więc data to dzień, w którym zauważył to ten program.",
        "Ваши игры, исчезнувшие из магазина Steam. Они остаются у вас, и в них можно играть дальше, но купить их там больше никто не сможет. Steam не говорит, когда это случилось, поэтому дата означает день, когда это заметила программа.",
        "Ваші ігри, які зникли з магазину Steam. Вони лишаються у вас, і в них можна грати далі, але купити їх там більше ніхто не зможе. Steam не каже, коли це сталося, тому дата означає день, коли це помітила програма.",
        "Steam mağazasından kaybolan oyunların. Sende kalırlar ve oynamaya devam edebilirsin, ama artık başka kimse onları oradan satın alamaz. Steam bunun ne zaman olduğunu söylemez; tarih, bu programın fark ettiği gündür.",
        "Steam ストアから消えた、あなたの手持ちのゲームです。手元には残り、これからも遊べますが、ほかの人はもうそこでは買えません。いつ消えたかを Steam は教えないため、日付はこのプログラムが気づいた日です。",
        "你拥有但已从 Steam 商店消失的游戏。它们仍归你所有，可以继续玩，但别人再也无法在那里购买。Steam 不会说明消失的时间，所以日期是本程序发现的那一天。",
        "你擁有但已從 Steam 商店消失的遊戲。它們仍歸你所有，可以繼續玩，但別人再也無法在那裡購買。Steam 不會說明消失的時間，所以日期是本程式發現的那一天。",
        "Steam 상점에서 사라진 내 게임입니다. 게임은 그대로 남아 계속 할 수 있지만, 다른 사람은 더 이상 그곳에서 살 수 없습니다. Steam은 언제 사라졌는지 알려 주지 않으므로 날짜는 이 프로그램이 알아챈 날입니다.",
        "ألعابك التي اختفت من متجر Steam. تبقى لك ويمكنك مواصلة اللعب، لكن لا أحد غيرك يستطيع شراءها من هناك. لا يذكر Steam متى حدث ذلك، لذا فالتاريخ هو اليوم الذي لاحظه فيه هذا البرنامج.",
        "आपके वे गेम जो Steam की दुकान से ग़ायब हो गए हैं। वे आपके पास रहते हैं और आप खेलते रह सकते हैं, पर अब कोई और उन्हें वहाँ नहीं ख़रीद सकता। Steam नहीं बताता कि यह कब हुआ, इसलिए तारीख़ वह दिन है जब इस प्रोग्राम ने इसे देखा।"),
    "gone_on": (
        "Watch the shop by itself", "Den Shop von selbst beobachten", "Surveiller la boutique automatiquement", "Vigilar la tienda automáticamente", "Tieni d'occhio il negozio da solo", "Vigiar a loja automaticamente", "De winkel vanzelf in de gaten houden", "Samodzielnie obserwuj sklep", "Следить за магазином автоматически", "Стежити за магазином автоматично", "Mağazayı kendiliğinden izle", "ストアを自動で見張る", "自动留意商店", "自動留意商店", "상점을 자동으로 지켜보기", "مراقبة المتجر تلقائيًا", "दुकान पर अपने आप नज़र रखें"),
    "gone_on_hint": (
        "Only then is the day known on which a game vanishes. It takes one question to Steam for every 200 games, without a key or a login.",
        "Nur so ist der Tag bekannt, an dem ein Spiel verschwindet. Das kostet eine Anfrage an Steam je 200 Spiele, ohne Schlüssel und ohne Anmeldung.",
        "C'est la seule façon de connaître le jour où un jeu disparaît. Cela demande une requête à Steam pour 200 jeux, sans clé ni connexion.",
        "Solo así se sabe qué día desaparece un juego. Cuesta una consulta a Steam por cada 200 juegos, sin clave ni inicio de sesión.",
        "Solo così si conosce il giorno in cui un gioco sparisce. Costa una richiesta a Steam ogni 200 giochi, senza chiave né accesso.",
        "Só assim se sabe o dia em que um jogo some. Custa uma consulta à Steam para cada 200 jogos, sem chave nem login.",
        "Alleen zo is de dag bekend waarop een game verdwijnt. Het kost één vraag aan Steam per 200 games, zonder sleutel of login.",
        "Tylko wtedy znany jest dzień zniknięcia gry. To jedno zapytanie do Steam na 200 gier, bez klucza i logowania.",
        "Только так известен день, когда игра исчезает. Это один запрос к Steam на 200 игр, без ключа и входа.",
        "Лише так відомий день, коли гра зникає. Це один запит до Steam на 200 ігор, без ключа та входу.",
        "Bir oyunun kaybolduğu gün ancak böyle bilinir. Her 200 oyun için Steam'e bir soru gider, anahtar ve oturum gerekmez.",
        "これがオンのときだけ、ゲームが消えた日が分かります。Steam への問い合わせは 200 本につき 1 回で、キーもログインも不要です。",
        "只有这样才能知道游戏消失的日期。每 200 个游戏向 Steam 询问一次，无需密钥或登录。",
        "只有這樣才能知道遊戲消失的日期。每 200 個遊戲向 Steam 詢問一次，無需金鑰或登入。",
        "이렇게 해야만 게임이 사라진 날을 알 수 있습니다. 게임 200개당 Steam에 한 번 묻고, 키나 로그인은 필요 없습니다.",
        "بهذا فقط يُعرف اليوم الذي تختفي فيه لعبة. يكلف ذلك سؤالًا واحدًا إلى Steam لكل 200 لعبة، دون مفتاح أو تسجيل دخول.",
        "तभी पता चलता है कि कोई गेम किस दिन ग़ायब हुआ। हर 200 गेम पर Steam से एक सवाल, बिना कुंजी और बिना लॉगिन।"),
    "gone_tell": (
        "Send a message", "Melden", "Envoyer un message", "Enviar un mensaje", "Invia un messaggio", "Enviar uma mensagem", "Melding sturen", "Wysyłaj powiadomienie", "Сообщать", "Повідомляти", "Bildirim gönder", "通知する", "发送消息", "傳送訊息", "알림 보내기", "إرسال رسالة", "संदेश भेजें"),
    "gone_tell_none": (
        "Never", "Nie", "Jamais", "Nunca", "Mai", "Nunca", "Nooit", "Nigdy", "Никогда", "Ніколи", "Hiçbir zaman", "しない", "从不", "從不", "안 함", "أبدًا", "कभी नहीं"),
    "gone_tell_gone": (
        "When a game vanishes", "Wenn ein Spiel verschwindet", "Quand un jeu disparaît", "Cuando desaparece un juego", "Quando un gioco sparisce", "Quando um jogo some", "Als een game verdwijnt", "Gdy gra znika", "Когда игра исчезает", "Коли гра зникає", "Bir oyun kaybolunca", "ゲームが消えたとき", "游戏消失时", "遊戲消失時", "게임이 사라질 때", "عند اختفاء لعبة", "जब कोई गेम ग़ायब हो"),
    "gone_tell_both": (
        "When one vanishes or comes back", "Wenn eines verschwindet oder zurückkommt", "Quand un jeu disparaît ou revient", "Cuando uno desaparece o vuelve", "Quando uno sparisce o torna", "Quando um some ou volta", "Als er een verdwijnt of terugkomt", "Gdy któraś znika lub wraca", "Когда игра исчезает или возвращается", "Коли гра зникає або повертається", "Biri kaybolunca veya geri gelince", "消えたときと戻ったとき", "游戏消失或回归时", "遊戲消失或回歸時", "사라지거나 돌아올 때", "عند اختفاء لعبة أو عودتها", "जब कोई ग़ायब हो या लौट आए"),
    "gone_order": (
        "Order of the list", "Reihenfolge der Liste", "Ordre de la liste", "Orden de la lista", "Ordine dell'elenco", "Ordem da lista", "Volgorde van de lijst", "Kolejność listy", "Порядок списка", "Порядок списку", "Listenin sırası", "リストの並び順", "列表顺序", "清單順序", "목록 순서", "ترتيب القائمة", "सूची का क्रम"),
    "gone_order_newest": (
        "Vanished last comes first", "Zuletzt Verschwundenes zuerst", "Les derniers disparus d'abord", "Primero lo último que desapareció", "Prima gli ultimi spariti", "Primeiro os que sumiram por último", "Laatst verdwenen eerst", "Najpierw ostatnio zniknięte", "Сначала исчезнувшие последними", "Спочатку зниклі останніми", "En son kaybolan önce", "最近消えた順", "最近消失的在前", "最近消失的在前", "최근에 사라진 순", "الأحدث اختفاءً أولًا", "हाल में ग़ायब हुए पहले"),
    "gone_order_name": (
        "By name", "Nach Name", "Par nom", "Por nombre", "Per nome", "Por nome", "Op naam", "Według nazwy", "По названию", "За назвою", "Ada göre", "名前順", "按名称", "依名稱", "이름순", "حسب الاسم", "नाम के अनुसार"),
    "gone_order_hours": (
        "Most played first", "Meistgespieltes zuerst", "Les plus joués d'abord", "Primero los más jugados", "Prima i più giocati", "Primeiro os mais jogados", "Meest gespeeld eerst", "Najpierw najczęściej grane", "Сначала с наибольшим временем", "Спочатку з найбільшим часом", "En çok oynanan önce", "プレイ時間の長い順", "游玩最多的在前", "遊玩最多的在前", "많이 한 순", "الأكثر لعبًا أولًا", "सबसे ज़्यादा खेले गए पहले"),
    "gone_wishes": (
        "Watch my wishlist, too", "Auch meine Wunschliste beobachten", "Surveiller aussi ma liste de souhaits", "Vigilar también mi lista de deseados", "Controlla anche la mia lista dei desideri", "Vigiar também minha lista de desejos", "Ook mijn verlanglijst in de gaten houden", "Obserwuj też moją listę życzeń", "Следить и за списком желаемого", "Стежити й за списком бажаного", "İstek listemi de izle", "ウィッシュリストも見張る", "也留意我的愿望单", "也留意我的願望清單", "찜 목록도 지켜보기", "مراقبة قائمة رغباتي أيضًا", "मेरी इच्छा-सूची पर भी नज़र रखें"),
    "gone_wishes_hint": (
        "What vanishes there you can no longer buy from Steam at all. Such games are marked in the list with a heart.",
        "Was dort verschwindet, kannst du bei Steam gar nicht mehr kaufen. Solche Spiele tragen in der Liste ein Herz.",
        "Ce qui en disparaît, tu ne peux plus du tout l'acheter sur Steam. Ces jeux portent un cœur dans la liste.",
        "Lo que desaparece ahí ya no lo puedes comprar en Steam. Esos juegos llevan un corazón en la lista.",
        "Ciò che sparisce da lì non puoi più comprarlo su Steam. Nell'elenco questi giochi hanno un cuore.",
        "O que some de lá você não consegue mais comprar na Steam. Esses jogos têm um coração na lista.",
        "Wat daar verdwijnt, kun je bij Steam helemaal niet meer kopen. Zulke games hebben in de lijst een hartje.",
        "Tego, co stamtąd zniknie, nie kupisz już na Steam. Takie gry mają na liście serce.",
        "То, что исчезнет оттуда, в Steam уже не купить. Такие игры отмечены в списке сердцем.",
        "Те, що зникне звідти, у Steam уже не купити. Такі ігри позначені у списку серцем.",
        "Oradan kaybolanı Steam'den artık hiç satın alamazsın. Bu oyunlar listede kalple işaretlidir.",
        "ここから消えたゲームは、Steam ではもう買えません。リストではハートが付きます。",
        "从那里消失的游戏，你在 Steam 上就再也买不到了。列表中会用爱心标记。",
        "從那裡消失的遊戲，你在 Steam 上就再也買不到了。清單中會用愛心標記。",
        "여기서 사라진 게임은 Steam에서 더 이상 살 수 없습니다. 목록에 하트로 표시됩니다.",
        "ما يختفي منها لن تستطيع شراءه من Steam بعد ذلك. تُميَّز هذه الألعاب في القائمة بقلب.",
        "वहाँ से जो ग़ायब हुआ, उसे आप Steam पर ख़रीद ही नहीं सकते। ऐसे गेम सूची में दिल से चिह्नित हैं।"),
    "gone_elsewhere": (
        "Check whether it is still sold in another country", "Prüfen, ob es in einem anderen Land noch verkauft wird", "Vérifier s'il est encore vendu dans un autre pays", "Comprobar si aún se vende en otro país", "Controlla se è ancora in vendita in un altro Paese", "Verificar se ainda é vendido em outro país", "Nagaan of hij in een ander land nog te koop is", "Sprawdzaj, czy jest jeszcze sprzedawana w innym kraju", "Проверять, продаётся ли она ещё в другой стране", "Перевіряти, чи продається вона ще в іншій країні", "Başka bir ülkede hâlâ satılıyor mu diye bak", "ほかの国でまだ売られているか確かめる", "检查其他国家是否仍在出售", "檢查其他國家是否仍在販售", "다른 나라에서 아직 파는지 확인", "التحقق مما إذا كانت تُباع في بلد آخر", "जाँचें कि क्या यह किसी दूसरे देश में अब भी बिकता है"),
    "gone_elsewhere_hint": (
        "Asks the shop of the USA about the missing games (in the USA the British one). What is sold there is listed as \"not in your country\". Your own country is the one set for the wishlist.",
        "Fragt zu den fehlenden Spielen den Shop der USA (in den USA den britischen). Was es dort gibt, steht als \"nicht in deinem Land\" in der Liste. Dein Land ist das, das bei der Wunschliste eingestellt ist.",
        "Demande à la boutique des États-Unis (aux États-Unis, la britannique) ce qu'il en est des jeux manquants. Ce qui s'y vend apparaît comme \"pas dans ton pays\". Ton pays est celui réglé pour la liste de souhaits.",
        "Pregunta por los juegos que faltan en la tienda de EE. UU. (en EE. UU., la británica). Lo que se vende allí aparece como \"no en tu país\". Tu país es el que está ajustado para la lista de deseados.",
        "Chiede al negozio degli USA (negli USA a quello britannico) dei giochi mancanti. Ciò che lì è in vendita compare come \"non nel tuo Paese\". Il tuo Paese è quello impostato per la lista dei desideri.",
        "Pergunta à loja dos EUA (nos EUA, à britânica) sobre os jogos que faltam. O que é vendido lá aparece como \"não no seu país\". Seu país é o definido para a lista de desejos.",
        "Vraagt de winkel van de VS (in de VS de Britse) naar de ontbrekende games. Wat daar te koop is, staat in de lijst als \"niet in jouw land\". Jouw land is dat wat bij de verlanglijst is ingesteld.",
        "Pyta o brakujące gry sklep w USA (w USA brytyjski). To, co jest tam w sprzedaży, ma na liście opis \"nie w twoim kraju\". Twój kraj to ten ustawiony przy liście życzeń.",
        "Спрашивает о пропавших играх магазин США (в США британский). То, что там продаётся, указано как \"не в вашей стране\". Ваша страна задана в настройках списка желаемого.",
        "Питає про зниклі ігри магазин США (у США британський). Те, що там продається, позначено \"не у вашій країні\". Ваша країна задана в налаштуваннях списку бажаного.",
        "Eksik oyunları ABD mağazasına sorar (ABD'de İngiltere mağazasına). Orada satılanlar listede \"ülkende yok\" diye geçer. Ülken, istek listesi için ayarlanandır.",
        "見つからないゲームをアメリカのストア（アメリカではイギリス）に問い合わせます。そこで売られていれば「お住まいの国では販売なし」と表示します。国はウィッシュリストの設定のものです。",
        "向美国商店（在美国则向英国商店）查询缺失的游戏。那里仍在出售的会标为\"你所在国家不售\"。国家以愿望单的设置为准。",
        "向美國商店（在美國則向英國商店）查詢缺少的遊戲。那裡仍在販售的會標為\"你所在國家不售\"。國家以願望清單的設定為準。",
        "없어진 게임을 미국 상점(미국에서는 영국 상점)에 물어봅니다. 그곳에서 팔면 \"내 나라에서는 안 팖\"으로 표시됩니다. 나라는 찜 목록에 설정된 것입니다.",
        "يسأل متجر الولايات المتحدة (وفي الولايات المتحدة المتجر البريطاني) عن الألعاب المفقودة. ما يُباع هناك يظهر على أنه \"ليس في بلدك\". بلدك هو المحدد لقائمة الرغبات.",
        "ग़ायब गेमों के बारे में अमेरिका की दुकान से पूछता है (अमेरिका में ब्रिटेन की)। जो वहाँ बिकता है, वह \"आपके देश में नहीं\" लिखा जाता है। आपका देश वही है जो इच्छा-सूची के लिए चुना है।"),
    "gone_tools": (
        "Show demos, test versions and tools, too", "Auch Demos, Testversionen und Werkzeuge zeigen", "Montrer aussi les démos, versions de test et outils", "Mostrar también demos, versiones de prueba y herramientas", "Mostra anche demo, versioni di prova e strumenti", "Mostrar também demos, versões de teste e ferramentas", "Ook demo's, testversies en tools tonen", "Pokazuj też dema, wersje testowe i narzędzia", "Показывать и демо, тестовые версии и инструменты", "Показувати й демо, тестові версії та інструменти", "Demoları, test sürümlerini ve araçları da göster", "体験版、テスト版、ツールも表示する", "也显示试玩版、测试版和工具", "也顯示試玩版、測試版和工具", "데모, 테스트 버전, 도구도 표시", "إظهار العروض التجريبية ونسخ الاختبار والأدوات أيضًا", "डेमो, परीक्षण संस्करण और टूल भी दिखाएँ"),
    "gone_tools_hint": (
        "They were never for sale by themselves. When the store page is gone, only the name tells what it was, for example \"Playtest\" or \"Demo\".",
        "Die gab es nie einzeln zu kaufen. Ist die Shopseite weg, verrät nur noch der Name, was es war, zum Beispiel \"Playtest\" oder \"Demo\".",
        "Ils n'ont jamais été vendus seuls. Quand la page n'existe plus, seul le nom dit ce que c'était, par exemple \"Playtest\" ou \"Demo\".",
        "Nunca se vendieron por separado. Si la página ya no existe, solo el nombre dice qué era, por ejemplo \"Playtest\" o \"Demo\".",
        "Non sono mai stati venduti da soli. Se la pagina non c'è più, solo il nome dice che cos'era, per esempio \"Playtest\" o \"Demo\".",
        "Nunca foram vendidos sozinhos. Quando a página some, só o nome diz o que era, por exemplo \"Playtest\" ou \"Demo\".",
        "Die waren nooit los te koop. Is de winkelpagina weg, dan zegt alleen de naam nog wat het was, bijvoorbeeld \"Playtest\" of \"Demo\".",
        "Nigdy nie były sprzedawane osobno. Gdy strony już nie ma, tylko nazwa mówi, co to było, na przykład \"Playtest\" lub \"Demo\".",
        "Отдельно они не продавались. Если страницы больше нет, о них говорит только название, например \"Playtest\" или \"Demo\".",
        "Окремо вони не продавалися. Якщо сторінки вже немає, про них каже лише назва, наприклад \"Playtest\" або \"Demo\".",
        "Bunlar hiç tek başına satılmadı. Mağaza sayfası yoksa ne olduğunu yalnızca ad söyler, örneğin \"Playtest\" veya \"Demo\".",
        "これらは単体で販売されたことがありません。ストアページが消えると、\"Playtest\" や \"Demo\" といった名前だけが手がかりです。",
        "它们从未单独出售。商店页面消失后，只能从名称判断，例如\"Playtest\"或\"Demo\"。",
        "它們從未單獨販售。商店頁面消失後，只能從名稱判斷，例如\"Playtest\"或\"Demo\"。",
        "따로 판매된 적이 없는 것들입니다. 상점 페이지가 없어지면 \"Playtest\"나 \"Demo\" 같은 이름으로만 알 수 있습니다.",
        "لم تُبع هذه منفردة قط. وإذا اختفت صفحة المتجر فلا يدل عليها إلا الاسم، مثل \"Playtest\" أو \"Demo\".",
        "ये अलग से कभी नहीं बिके। दुकान का पेज न रहे तो केवल नाम बताता है कि यह क्या था, जैसे \"Playtest\" या \"Demo\"।"),
    "gone_sure": (
        "Look a second time after … hours before it counts", "Erst zählen, wenn es nach … Stunden immer noch fehlt", "Vérifier une deuxième fois après … heures avant de compter", "Mirar otra vez tras … horas antes de contarlo", "Ricontrolla dopo … ore prima di contarlo", "Verificar de novo após … horas antes de contar", "Pas tellen als hij na … uur nog steeds ontbreekt", "Licz dopiero, gdy po … godzinach nadal jej brak", "Засчитывать, только если через … часов её всё ещё нет", "Зараховувати, лише якщо через … годин її все ще немає", "… saat sonra hâlâ yoksa say", "… 時間後にもう一度確かめてから数える", "… 小时后再次确认才算数", "… 小時後再次確認才算數", "… 시간 뒤 다시 확인한 후에 인정", "لا يُحتسب إلا إذا بقيت مفقودة بعد … ساعة", "… घंटे बाद भी न मिले, तभी गिनें"),
    "gone_sure_hint": (
        "Steam's shop has a bad day now and then. 0 = the first look counts.",
        "Steams Shop hat ab und zu einen schlechten Tag. 0 = schon der erste Blick zählt.",
        "La boutique Steam a parfois un mauvais jour. 0 = la première vérification compte.",
        "La tienda de Steam tiene un mal día de vez en cuando. 0 = cuenta la primera mirada.",
        "Il negozio di Steam ogni tanto ha una giornata storta. 0 = conta il primo controllo.",
        "A loja da Steam tem um dia ruim de vez em quando. 0 = vale a primeira verificação.",
        "De winkel van Steam heeft af en toe een slechte dag. 0 = de eerste keer telt al.",
        "Sklep Steam miewa gorsze dni. 0 = liczy się pierwsze sprawdzenie.",
        "У магазина Steam бывают плохие дни. 0 = считается первая же проверка.",
        "У магазину Steam бувають погані дні. 0 = зараховується перша ж перевірка.",
        "Steam mağazasının ara sıra kötü günü olur. 0 = ilk bakış yeterlidir.",
        "Steam ストアは時々調子が悪くなります。0 = 1 回目で数えます。",
        "Steam 商店偶尔会出状况。0 = 第一次查看就算数。",
        "Steam 商店偶爾會出狀況。0 = 第一次查看就算數。",
        "Steam 상점은 가끔 상태가 좋지 않습니다. 0 = 첫 확인으로 인정합니다.",
        "يمر متجر Steam بيوم سيئ بين حين وآخر. 0 = تكفي النظرة الأولى.",
        "Steam की दुकान का दिन कभी-कभी ख़राब होता है। 0 = पहली बार में ही गिना जाता है।"),
    "gone_show": (
        "Open the list", "Liste öffnen", "Ouvrir la liste", "Abrir la lista", "Apri l'elenco", "Abrir a lista", "Lijst openen", "Otwórz listę", "Открыть список", "Відкрити список", "Listeyi aç", "リストを開く", "打开列表", "開啟清單", "목록 열기", "فتح القائمة", "सूची खोलें"),
    "gone_show_all": (
        "All", "Alle", "Tous", "Todos", "Tutti", "Todos", "Alle", "Wszystkie", "Все", "Усі", "Tümü", "すべて", "全部", "全部", "전체", "الكل", "सभी"),
    "gone_show_news": (
        "Noticed lately", "Zuletzt bemerkt", "Remarqués récemment", "Notado últimamente", "Notati di recente", "Percebidos há pouco", "Onlangs gemerkt", "Ostatnio zauważone", "Недавно замеченные", "Нещодавно помічені", "Son fark edilenler", "最近の動き", "最近发现", "最近發現", "최근 변화", "لوحظت مؤخرًا", "हाल में देखे गए"),
    "gone_state_unsold": (
        "No longer sold", "Nicht mehr im Verkauf", "Plus vendu", "Ya no se vende", "Non più venduto", "Não é mais vendido", "Niet meer verkocht", "Wycofana ze sprzedaży", "Снята с продажи", "Знята з продажу", "Satıştan kalktı", "販売終了", "不再出售", "不再販售", "판매 종료", "توقف بيعها", "बिक्री बंद"),
    "gone_state_page": (
        "Store page gone", "Shopseite weg", "Page disparue", "Página desaparecida", "Pagina sparita", "Página sumiu", "Winkelpagina weg", "Strona zniknęła", "Страница удалена", "Сторінку видалено", "Mağaza sayfası yok", "ストアページなし", "商店页面消失", "商店頁面消失", "상점 페이지 없음", "اختفت صفحة المتجر", "दुकान का पेज नहीं रहा"),
    "gone_state_region": (
        "Not in your country", "Nicht in deinem Land", "Pas dans ton pays", "No en tu país", "Non nel tuo Paese", "Não no seu país", "Niet in jouw land", "Nie w twoim kraju", "Не в вашей стране", "Не у вашій країні", "Ülkende yok", "お住まいの国では販売なし", "你所在国家不售", "你所在國家不售", "내 나라에서는 안 팖", "ليس في بلدك", "आपके देश में नहीं"),
    "gone_state_back": (
        "For sale again", "Wieder zu kaufen", "De nouveau en vente", "De nuevo a la venta", "Di nuovo in vendita", "À venda de novo", "Weer te koop", "Znowu w sprzedaży", "Снова в продаже", "Знову у продажу", "Yeniden satışta", "販売再開", "重新出售", "重新販售", "다시 판매 중", "عادت للبيع", "फिर से बिक्री में"),
    "gone_col_state": (
        "In the shop", "Im Shop", "En boutique", "En la tienda", "Nel negozio", "Na loja", "In de winkel", "W sklepie", "В магазине", "У магазині", "Mağazada", "ストアの状態", "商店状态", "商店狀態", "상점 상태", "في المتجر", "दुकान में"),
    "gone_col_since": (
        "Since", "Seit", "Depuis", "Desde", "Dal", "Desde", "Sinds", "Od", "С", "З", "Ne zamandan beri", "いつから", "自", "自", "언제부터", "منذ", "कब से"),
    "gone_before": (
        "before {date}", "vor dem {date}", "avant le {date}", "antes del {date}", "prima del {date}", "antes de {date}", "vóór {date}", "przed {date}", "до {date}", "до {date}", "{date} öncesi", "{date} より前", "{date} 之前", "{date} 之前", "{date} 이전", "قبل {date}", "{date} से पहले"),
    "gone_wish": (
        "on your wishlist", "auf deiner Wunschliste", "dans ta liste de souhaits", "en tu lista de deseados", "nella tua lista dei desideri", "na sua lista de desejos", "op je verlanglijst", "na twojej liście życzeń", "в списке желаемого", "у списку бажаного", "istek listende", "ウィッシュリスト", "在你的愿望单中", "在你的願望清單中", "찜 목록에 있음", "في قائمة رغباتك", "आपकी इच्छा-सूची में"),
    "gone_sum": (
        "No longer for sale: {n} of {all} games.", "Nicht mehr zu kaufen: {n} von {all} Spielen.", "Plus en vente : {n} jeux sur {all}.", "Ya no se venden: {n} de {all} juegos.", "Non più in vendita: {n} giochi su {all}.", "Fora de venda: {n} de {all} jogos.", "Niet meer te koop: {n} van {all} games.", "Już nie do kupienia: {n} z {all} gier.", "Больше не продаются: {n} из {all} игр.", "Більше не продаються: {n} з {all} ігор.", "Artık satılmayan: {all} oyundan {n} tanesi.", "もう買えないゲーム: {all} 本中 {n} 本。", "已停售：{all} 个游戏中的 {n} 个。", "已停售：{all} 個遊戲中的 {n} 個。", "더 이상 판매되지 않음: 게임 {all}개 중 {n}개.", "لم تعد تُباع: {n} من {all} لعبة.", "अब बिक्री में नहीं: {all} में से {n} गेम।"),
    "gone_waiting": (
        "Missing right now, a second look decides: {n}.", "Fehlen gerade, ein zweiter Blick entscheidet: {n}.", "Absents en ce moment, une deuxième vérification décidera : {n}.", "Faltan ahora, decide una segunda mirada: {n}.", "Mancano ora, decide un secondo controllo: {n}.", "Faltam agora, uma segunda verificação decide: {n}.", "Ontbreken nu, een tweede blik beslist: {n}.", "Teraz ich brak, zdecyduje drugie sprawdzenie: {n}.", "Сейчас отсутствуют, решит вторая проверка: {n}.", "Зараз відсутні, вирішить друга перевірка: {n}.", "Şu an yok, ikinci bakış karar verecek: {n}.", "現在見つからず、再確認待ち: {n} 本。", "暂时缺失，等待再次确认：{n}。", "暫時缺少，等待再次確認：{n}。", "지금 보이지 않아 다시 확인할 게임: {n}개.", "مفقودة الآن وتحسمها نظرة ثانية: {n}.", "अभी नहीं मिल रहे, दूसरी जाँच तय करेगी: {n}।"),
    "gone_new_unsold": (
        "{game} is no longer sold on Steam.", "{game} wird bei Steam nicht mehr verkauft.", "{game} n'est plus vendu sur Steam.", "{game} ya no se vende en Steam.", "{game} non è più in vendita su Steam.", "{game} não é mais vendido na Steam.", "{game} wordt niet meer verkocht op Steam.", "{game}: gra nie jest już sprzedawana na Steam.", "{game} больше не продаётся в Steam.", "{game} більше не продається у Steam.", "{game} artık Steam'de satılmıyor.", "{game} は Steam での販売が終了しました。", "{game} 已不在 Steam 上出售。", "{game} 已不在 Steam 上販售。", "{game}: Steam에서 더 이상 판매되지 않습니다.", "لم تعد {game} تُباع على Steam.", "{game} अब Steam पर नहीं बिकता।"),
    "gone_new_page": (
        "The store page of {game} is gone.", "Die Shopseite von {game} ist weg.", "La page de {game} a disparu de la boutique.", "La página de {game} ha desaparecido de la tienda.", "La pagina di {game} è sparita dal negozio.", "A página de {game} sumiu da loja.", "De winkelpagina van {game} is weg.", "Strona sklepowa gry {game} zniknęła.", "Страница {game} исчезла из магазина.", "Сторінка {game} зникла з магазину.", "{game} oyununun mağaza sayfası artık yok.", "{game} のストアページがなくなりました。", "{game} 的商店页面已消失。", "{game} 的商店頁面已消失。", "{game}: 상점 페이지가 없어졌습니다.", "اختفت صفحة {game} من المتجر.", "{game} का दुकान वाला पेज हट गया।"),
    "gone_new_region": (
        "{game} is no longer sold in your country.", "{game} wird in deinem Land nicht mehr verkauft.", "{game} n'est plus vendu dans ton pays.", "{game} ya no se vende en tu país.", "{game} non è più in vendita nel tuo Paese.", "{game} não é mais vendido no seu país.", "{game} wordt in jouw land niet meer verkocht.", "{game}: gra nie jest już sprzedawana w twoim kraju.", "{game} больше не продаётся в вашей стране.", "{game} більше не продається у вашій країні.", "{game} artık ülkende satılmıyor.", "{game} はお住まいの国での販売が終了しました。", "{game} 已不在你所在的国家出售。", "{game} 已不在你所在的國家販售。", "{game}: 내 나라에서 더 이상 판매되지 않습니다.", "لم تعد {game} تُباع في بلدك.", "{game} अब आपके देश में नहीं बिकता।"),
    "gone_new_back": (
        "{game} can be bought again.", "{game} gibt es wieder zu kaufen.", "{game} est de nouveau en vente.", "{game} vuelve a estar a la venta.", "{game} è di nuovo in vendita.", "{game} está à venda de novo.", "{game} is weer te koop.", "{game}: grę znowu można kupić.", "{game} снова можно купить.", "{game} знову можна купити.", "{game} yeniden satın alınabiliyor.", "{game} がまた買えるようになりました。", "{game} 重新开售。", "{game} 重新開賣。", "{game}: 다시 살 수 있습니다.", "يمكن شراء {game} من جديد.", "{game} फिर से ख़रीदा जा सकता है।"),
    "gone_plain": (
        "Changes in Steam's shop: {n}", "Änderungen in Steams Shop: {n}", "Changements dans la boutique Steam : {n}", "Cambios en la tienda de Steam: {n}", "Cambiamenti nel negozio di Steam: {n}", "Mudanças na loja da Steam: {n}", "Wijzigingen in de winkel van Steam: {n}", "Zmiany w sklepie Steam: {n}", "Изменения в магазине Steam: {n}", "Зміни в магазині Steam: {n}", "Steam mağazasındaki değişiklikler: {n}", "Steam ストアの変化: {n}", "Steam 商店的变化：{n}", "Steam 商店的變化：{n}", "Steam 상점의 변화: {n}", "تغييرات في متجر Steam: {n}", "Steam की दुकान में बदलाव: {n}"),
    "gone_log": (
        "games asked about: {games} · no longer for sale: {n}", "abgefragte Spiele: {games} · nicht mehr zu kaufen: {n}", "jeux demandés : {games} · plus en vente : {n}", "juegos consultados: {games} · ya no se venden: {n}", "giochi richiesti: {games} · non più in vendita: {n}", "jogos consultados: {games} · fora de venda: {n}", "opgevraagde games: {games} · niet meer te koop: {n}", "sprawdzone gry: {games} · już nie do kupienia: {n}", "проверено игр: {games} · больше не продаются: {n}", "перевірено ігор: {games} · більше не продаються: {n}", "sorulan oyun: {games} · artık satılmayan: {n}", "確認したゲーム: {games} · もう買えないゲーム: {n}", "已查询游戏：{games} · 已停售：{n}", "已查詢遊戲：{games} · 已停售：{n}", "확인한 게임: {games} · 더 이상 판매되지 않음: {n}", "الألعاب المستعلم عنها: {games} · لم تعد تُباع: {n}", "पूछे गए गेम: {games} · अब बिक्री में नहीं: {n}"),
    "gone_err_changed": (
        "Steam's shop says next to nothing about your games right now, or that most of them are gone. That is very likely a hiccup, so nothing was noted.",
        "Steams Shop sagt gerade fast nichts zu deinen Spielen oder dass die meisten weg sind. Das ist sehr wahrscheinlich ein Aussetzer, deshalb wurde nichts vermerkt.",
        "La boutique Steam ne dit presque rien de tes jeux en ce moment, ou que la plupart ont disparu. C'est très probablement un raté, donc rien n'a été noté.",
        "La tienda de Steam no dice casi nada de tus juegos ahora mismo, o dice que la mayoría ha desaparecido. Seguramente es un fallo pasajero, así que no se anotó nada.",
        "Il negozio di Steam ora non dice quasi nulla dei tuoi giochi, oppure che quasi tutti sono spariti. Molto probabilmente è un singhiozzo, quindi non è stato annotato nulla.",
        "A loja da Steam quase não diz nada sobre seus jogos agora, ou diz que a maioria sumiu. Muito provavelmente é uma falha passageira, então nada foi anotado.",
        "De winkel van Steam zegt nu bijna niets over je games, of dat de meeste weg zijn. Dat is vrijwel zeker een hapering, dus er is niets genoteerd.",
        "Sklep Steam nie mówi teraz prawie nic o twoich grach albo podaje, że większość zniknęła. To najpewniej chwilowa usterka, więc nic nie zapisano.",
        "Магазин Steam сейчас почти ничего не говорит о ваших играх или сообщает, что большинство исчезло. Скорее всего, это сбой, поэтому ничего не записано.",
        "Магазин Steam зараз майже нічого не каже про ваші ігри або повідомляє, що більшість зникла. Найімовірніше, це збій, тому нічого не записано.",
        "Steam mağazası şu anda oyunların hakkında neredeyse hiçbir şey söylemiyor ya da çoğunun yok olduğunu söylüyor. Bu büyük olasılıkla geçici bir aksaklık, bu yüzden hiçbir şey kaydedilmedi.",
        "Steam ストアが今、ゲームの情報をほとんど返さないか、大半が消えたと答えています。一時的な不具合の可能性が高いため、何も記録していません。",
        "Steam 商店目前几乎不提供你的游戏信息，或显示大多数都已消失。这很可能是暂时故障，因此没有记录任何内容。",
        "Steam 商店目前幾乎不提供你的遊戲資訊，或顯示大多數都已消失。這很可能是暫時故障，因此沒有記錄任何內容。",
        "Steam 상점이 지금 내 게임에 대해 거의 답하지 않거나 대부분 사라졌다고 합니다. 일시적인 오류일 가능성이 커서 아무것도 기록하지 않았습니다.",
        "لا يذكر متجر Steam الآن شيئًا تقريبًا عن ألعابك، أو يقول إن معظمها اختفى. هذا على الأرجح خلل عابر، لذلك لم يُسجَّل شيء.",
        "Steam की दुकान अभी आपके गेमों के बारे में लगभग कुछ नहीं बता रही या कह रही है कि ज़्यादातर ग़ायब हैं। यह बहुत संभव है कि अस्थायी गड़बड़ी हो, इसलिए कुछ दर्ज नहीं किया गया।"),
    "ph_gone": (
        "Games no longer for sale on phones", "Nicht mehr käufliche Spiele auf Handys", "Jeux plus en vente sur téléphones", "Juegos que ya no se venden en móviles", "Giochi non più in vendita sui telefoni", "Jogos fora de venda nos celulares", "Niet meer verkochte games op telefoons", "Gry już nie do kupienia na telefonach", "Снятые с продажи игры на телефонах", "Зняті з продажу ігри на телефонах", "Artık satılmayan oyunlar telefonlarda", "もう買えないゲームをスマホに表示", "在手机上显示停售游戏", "在手機上顯示停售遊戲", "휴대폰에 판매 종료 게임 표시", "الألعاب التي لم تعد تُباع على الهواتف", "फ़ोन पर बिक्री से हटे गेम"),
    "ph_gone_hint": (
        "The phone gets the names of these games, since when they are gone and your hours in them, on request also those of your wishlist. Hidden games stay out.",
        "Das Handy bekommt die Namen dieser Spiele, seit wann sie weg sind und deine Stunden darin, auf Wunsch auch die von deiner Wunschliste. Ausgeblendete Spiele bleiben draußen.",
        "Le téléphone reçoit les noms de ces jeux, la date de leur disparition et tes heures de jeu, sur demande aussi ceux de ta liste de souhaits. Les jeux masqués restent exclus.",
        "El móvil recibe los nombres de estos juegos, desde cuándo faltan y tus horas en ellos; si quieres, también los de tu lista de deseados. Los juegos ocultos quedan fuera.",
        "Il telefono riceve i nomi di questi giochi, da quando sono spariti e le tue ore di gioco, su richiesta anche quelli della lista dei desideri. I giochi nascosti restano fuori.",
        "O celular recebe os nomes desses jogos, desde quando sumiram e suas horas neles; se quiser, também os da lista de desejos. Jogos ocultos ficam de fora.",
        "De telefoon krijgt de namen van deze games, sinds wanneer ze weg zijn en jouw uren erin, desgewenst ook die van je verlanglijst. Verborgen games blijven buiten beeld.",
        "Telefon dostaje nazwy tych gier, datę ich zniknięcia i twoje godziny, na życzenie także gry z listy życzeń. Ukryte gry są pomijane.",
        "Телефон получает названия этих игр, с какого дня их нет и ваши часы в них, по желанию и игры из списка желаемого. Скрытые игры не передаются.",
        "Телефон отримує назви цих ігор, відколи їх немає, та ваші години в них, за бажанням і ігри зі списку бажаного. Приховані ігри не передаються.",
        "Telefon bu oyunların adlarını, ne zamandan beri olmadıklarını ve senin saatlerini alır; istersen istek listendekileri de. Gizli oyunlar gönderilmez.",
        "スマホには、これらのゲームの名前、消えた時期、プレイ時間が届きます。希望すればウィッシュリストのゲームも含みます。非表示のゲームは送られません。",
        "手机会收到这些游戏的名称、消失时间和你的游玩时长，也可选择包含愿望单中的游戏。隐藏的游戏不会发送。",
        "手機會收到這些遊戲的名稱、消失時間和你的遊玩時數，也可選擇包含願望清單中的遊戲。隱藏的遊戲不會傳送。",
        "휴대폰은 이 게임들의 이름, 사라진 날짜, 내 플레이 시간을 받으며, 원하면 찜 목록의 게임도 받습니다. 숨긴 게임은 제외됩니다.",
        "يتلقى الهاتف أسماء هذه الألعاب ومنذ متى اختفت وساعاتك فيها، وعند الرغبة ألعاب قائمة رغباتك أيضًا. تبقى الألعاب المخفية خارجها.",
        "फ़ोन को इन गेमों के नाम, वे कब से नहीं हैं और उनमें आपके घंटे मिलते हैं, चाहें तो इच्छा-सूची वाले भी। छिपे हुए गेम बाहर रहते हैं।"),
    "ph_no_gone": (
        "This phone may not see the games that are no longer for sale.", "Dieses Handy darf die nicht mehr käuflichen Spiele nicht sehen.", "Ce téléphone ne peut pas voir les jeux qui ne sont plus en vente.", "Este móvil no puede ver los juegos que ya no se venden.", "Questo telefono non può vedere i giochi non più in vendita.", "Este celular não pode ver os jogos fora de venda.", "Deze telefoon mag de niet meer verkochte games niet zien.", "Ten telefon nie może widzieć gier wycofanych ze sprzedaży.", "Этому телефону нельзя видеть снятые с продажи игры.", "Цьому телефону не можна бачити зняті з продажу ігри.", "Bu telefon artık satılmayan oyunları göremez.", "このスマホでは、もう買えないゲームを見られません。", "此手机不能查看停售的游戏。", "此手機不能查看停售的遊戲。", "이 휴대폰은 판매 종료 게임을 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية الألعاب التي لم تعد تُباع.", "यह फ़ोन बिक्री से हटे गेम नहीं देख सकता।"),
}

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
