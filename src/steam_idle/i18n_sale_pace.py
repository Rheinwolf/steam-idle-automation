"""Texts about the pace of a sale (v3.2.5) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The phone apps get the rows in ``PHONE`` from here
(``packaging/sale_l10n.py``), so both sides use the same words.
"""
from __future__ import annotations

from .i18n_cards import LANGS

_ROWS = {
    "mk_opt_sell_block": (
        "Longer break after this many items (0 = never)", "Längere Pause nach so vielen Teilen (0 = nie)", "Pause plus longue après ce nombre d'objets (0 = jamais)", "Descanso más largo tras este número de artículos (0 = nunca)",
        "Pausa più lunga dopo questo numero di oggetti (0 = mai)", "Pausa maior após esta quantidade de itens (0 = nunca)", "Langere pauze na zoveel items (0 = nooit)", "Dłuższa przerwa po tylu przedmiotach (0 = nigdy)",
        "Длинный перерыв после стольких предметов (0 = никогда)", "Довша перерва після стількох предметів (0 = ніколи)", "Bu kadar eşyadan sonra uzun mola (0 = asla)", "この個数ごとに長めの休憩（0 = なし）",
        "每出售多少件后休息较长时间（0 = 从不）", "每出售多少件後休息較長時間（0 = 從不）", "이 개수마다 긴 휴식 (0 = 안 함)", "استراحة أطول بعد هذا العدد من العناصر (0 = أبدًا)", "इतनी वस्तुओं के बाद लंबा विराम (0 = कभी नहीं)"),
    "mk_opt_sell_rest": (
        "Length of that break (minutes)", "Dauer dieser Pause (Minuten)", "Durée de cette pause (minutes)", "Duración de ese descanso (minutos)", "Durata di questa pausa (minuti)", "Duração dessa pausa (minutos)",
        "Duur van die pauze (minuten)", "Długość tej przerwy (minuty)", "Длительность этого перерыва (минуты)", "Тривалість цієї перерви (хвилини)", "Bu molanın süresi (dakika)", "その休憩の長さ（分）",
        "该休息的时长（分钟）", "該休息的時長（分鐘）", "그 휴식의 길이 (분)", "مدة تلك الاستراحة (دقائق)", "उस विराम की अवधि (मिनट)"),
    "mk_opt_sell_waiting": (
        "Wait while this many listings are unconfirmed (0 = do not check)", "Warten, solange so viele Angebote unbestätigt sind (0 = nicht prüfen)", "Attendre tant que ce nombre d'offres n'est pas confirmé (0 = ne pas vérifier)",
        "Esperar mientras haya tantas ofertas sin confirmar (0 = no comprobar)", "Attendi finché ci sono tante offerte non confermate (0 = non controllare)", "Esperar enquanto houver tantas ofertas sem confirmação (0 = não verificar)",
        "Wachten zolang er zoveel aanbiedingen onbevestigd zijn (0 = niet controleren)", "Czekaj, gdy tyle ofert jest niepotwierdzonych (0 = nie sprawdzaj)", "Ждать, пока столько предложений не подтверждено (0 = не проверять)",
        "Чекати, поки стільки пропозицій не підтверджено (0 = не перевіряти)", "Bu kadar ilan onaysızken bekle (0 = kontrol etme)", "未確認の出品がこの数ある間は待つ（0 = 確認しない）",
        "未确认的上架达到此数量时等待（0 = 不检查）", "未確認的上架達到此數量時等待（0 = 不檢查）", "미확인 판매 등록이 이만큼이면 대기 (0 = 확인 안 함)", "الانتظار ما دام هذا العدد من العروض غير مؤكد (0 = بلا تحقق)", "इतनी लिस्टिंग अपुष्ट होने पर रुकें (0 = जाँच नहीं)"),
    "mk_opt_sell_order": (
        "Order of the sale", "Reihenfolge beim Verkaufen", "Ordre de la vente", "Orden de la venta", "Ordine di vendita", "Ordem da venda", "Volgorde van verkopen", "Kolejność sprzedaży", "Порядок продажи", "Порядок продажу",
        "Satış sırası", "販売の順番", "出售顺序", "出售順序", "판매 순서", "ترتيب البيع", "बिक्री का क्रम"),
    "sp_order_list": (
        "as in the list", "wie in der Liste", "comme dans la liste", "como en la lista", "come nell'elenco", "como na lista", "zoals in de lijst", "jak na liście", "как в списке", "як у списку", "listedeki gibi", "リストの順",
        "按列表顺序", "依清單順序", "목록 순서대로", "كما في القائمة", "सूची के अनुसार"),
    "sp_order_dear": (
        "most expensive first", "Teuerstes zuerst", "le plus cher d'abord", "lo más caro primero", "prima i più cari", "mais caros primeiro", "duurste eerst", "najpierw najdroższe", "сначала дорогие", "спершу найдорожчі", "önce en pahalı", "高いものから",
        "最贵的优先", "最貴的優先", "비싼 것부터", "الأغلى أولًا", "सबसे महँगा पहले"),
    "sp_order_cheap": (
        "cheapest first", "Billigstes zuerst", "le moins cher d'abord", "lo más barato primero", "prima i più economici", "mais baratos primeiro", "goedkoopste eerst", "najpierw najtańsze", "сначала дешёвые", "спершу найдешевші", "önce en ucuz", "安いものから",
        "最便宜的优先", "最便宜的優先", "싼 것부터", "الأرخص أولًا", "सबसे सस्ता पहले"),
    "sp_order_game": (
        "game by game", "Spiel für Spiel", "jeu par jeu", "juego por juego", "gioco per gioco", "jogo por jogo", "game voor game", "gra po grze", "по играм", "за іграми", "oyun oyun", "ゲームごと", "按游戏", "依遊戲", "게임별로", "لعبة تلو الأخرى", "गेम के अनुसार"),
    "sp_title": (
        "Speed", "Tempo", "Vitesse", "Velocidad", "Velocità", "Velocidade", "Tempo", "Tempo", "Темп", "Темп", "Hız", "速度", "速度", "速度", "속도", "السرعة", "गति"),
    "sp_every": (
        "one every {n} s", "eins alle {n} s", "un toutes les {n} s", "uno cada {n} s", "uno ogni {n} s", "um a cada {n} s", "één per {n} s", "jeden co {n} s", "один каждые {n} с", "один кожні {n} с", "{n} saniyede bir", "{n}秒に1つ",
        "每 {n} 秒一件", "每 {n} 秒一件", "{n}초마다 하나", "واحد كل {n} ث", "हर {n} सेकंड में एक"),
    "sp_takes": (
        "Takes about {time}, finished around {clock}.", "Dauert etwa {time}, fertig gegen {clock}.", "Dure environ {time}, terminé vers {clock}.", "Tarda unos {time}, listo hacia las {clock}.", "Richiede circa {time}, finito verso le {clock}.",
        "Leva cerca de {time}, pronto por volta das {clock}.", "Duurt ongeveer {time}, klaar rond {clock}.", "Zajmie około {time}, koniec około {clock}.", "Займёт около {time}, готово примерно в {clock}.", "Триватиме близько {time}, готово приблизно о {clock}.",
        "Yaklaşık {time} sürer, {clock} civarında biter.", "約{time}かかり、{clock}ごろに終わります。", "大约需要 {time}，约 {clock} 完成。", "大約需要 {time}，約 {clock} 完成。", "약 {time} 걸리며 {clock}쯤 끝납니다.", "يستغرق نحو {time} وينتهي قرابة {clock}.",
        "लगभग {time} लगेंगे, करीब {clock} बजे पूरा होगा।"),
    "sp_tip": (
        "You can pause, stop or change the speed while it runs. If your Steam app shows small boxes next to the listings, you can tick several and confirm them together.",
        "Du kannst währenddessen pausieren, anhalten oder das Tempo ändern. Zeigt deine Steam-App kleine Kästchen neben den Angeboten, kannst du mehrere anhaken und zusammen bestätigen.",
        "Vous pouvez suspendre, arrêter ou changer la vitesse en cours de route. Si votre application Steam affiche de petites cases à côté des offres, cochez-en plusieurs et confirmez-les ensemble.",
        "Puedes pausar, detener o cambiar la velocidad mientras tanto. Si tu aplicación de Steam muestra casillas junto a las ofertas, puedes marcar varias y confirmarlas juntas.",
        "Puoi sospendere, fermare o cambiare velocità durante la vendita. Se l'app di Steam mostra delle caselle accanto alle offerte, puoi selezionarne più di una e confermarle insieme.",
        "Você pode pausar, parar ou mudar a velocidade durante a venda. Se o app do Steam mostrar caixinhas ao lado das ofertas, marque várias e confirme todas juntas.",
        "Je kunt tussendoor pauzeren, stoppen of het tempo wijzigen. Toont je Steam-app vakjes naast de aanbiedingen, dan kun je er meerdere aanvinken en samen bevestigen.",
        "W trakcie możesz wstrzymać, zatrzymać lub zmienić tempo. Jeśli aplikacja Steam pokazuje pola wyboru obok ofert, możesz zaznaczyć kilka i potwierdzić je razem.",
        "Во время продажи можно сделать паузу, остановить её или сменить темп. Если в приложении Steam рядом с предложениями есть флажки, можно отметить несколько и подтвердить их вместе.",
        "Під час продажу можна призупинити, зупинити або змінити темп. Якщо в застосунку Steam біля пропозицій є прапорці, можна позначити кілька й підтвердити разом.",
        "Satış sürerken duraklatabilir, durdurabilir veya hızı değiştirebilirsin. Steam uygulaman ilanların yanında küçük kutular gösteriyorsa birkaçını işaretleyip birlikte onaylayabilirsin.",
        "途中で一時停止、中止、速度の変更ができます。Steamアプリの出品の横に小さなチェック欄があれば、複数を選んでまとめて確認できます。",
        "进行中可以暂停、停止或更改速度。如果你的 Steam 应用在上架旁显示小方框，可以勾选多个一起确认。",
        "進行中可以暫停、停止或變更速度。如果你的 Steam 應用程式在上架旁顯示小方框，可以勾選多個一起確認。",
        "진행 중에 일시 중지, 중지 또는 속도 변경이 가능합니다. Steam 앱의 판매 등록 옆에 작은 체크 상자가 보이면 여러 개를 선택해 한꺼번에 확인할 수 있습니다.",
        "يمكنك الإيقاف المؤقت أو الإيقاف أو تغيير السرعة أثناء البيع. إذا أظهر تطبيق Steam مربعات صغيرة بجانب العروض، يمكنك تحديد عدة عروض وتأكيدها معًا.",
        "चलते समय आप रोक सकते हैं, बंद कर सकते हैं या गति बदल सकते हैं। अगर आपके Steam ऐप में लिस्टिंग के पास छोटे बॉक्स दिखें, तो कई चुनकर एक साथ पुष्टि कर सकते हैं।"),
    "sp_span_h": (
        "{h} h {m} min", "{h} Std. {m} Min.", "{h} h {m} min", "{h} h {m} min", "{h} h {m} min", "{h} h {m} min", "{h} u {m} min", "{h} godz. {m} min", "{h} ч {m} мин", "{h} год {m} хв", "{h} sa {m} dk", "{h}時間{m}分", "{h} 小时 {m} 分钟", "{h} 小時 {m} 分鐘",
        "{h}시간 {m}분", "{h} س {m} د", "{h} घं {m} मि"),
    "sp_span_m": (
        "{m} min", "{m} Min.", "{m} min", "{m} min", "{m} min", "{m} min", "{m} min", "{m} min", "{m} мин", "{m} хв", "{m} dk", "{m}分", "{m} 分钟", "{m} 分鐘", "{m}분", "{m} د", "{m} मि"),
    "sp_state": (
        "{n} of {total} listed", "{n} von {total} eingestellt", "{n} sur {total} mis en vente", "{n} de {total} puestos a la venta", "{n} di {total} messi in vendita", "{n} de {total} colocados à venda", "{n} van {total} aangeboden", "wystawiono {n} z {total}",
        "выставлено {n} из {total}", "виставлено {n} з {total}", "{total} ilandan {n} tanesi verildi", "{total}件中{n}件を出品済み", "已上架 {n}/{total}", "已上架 {n}/{total}", "{total}개 중 {n}개 등록됨", "عُرض {n} من {total}", "{total} में से {n} सूचीबद्ध"),
    "sp_next": (
        "next one in {time}", "nächstes in {time}", "prochain dans {time}", "siguiente en {time}", "prossimo tra {time}", "próximo em {time}", "volgende over {time}", "następny za {time}", "следующий через {time}", "наступний через {time}", "sıradaki {time} sonra", "次まで {time}",
        "下一件还有 {time}", "下一件還有 {time}", "다음까지 {time}", "التالي خلال {time}", "अगला {time} में"),
    "sp_rest": (
        "taking a break, goes on in {time}", "macht Pause, weiter in {time}", "fait une pause, reprise dans {time}", "descansando, sigue en {time}", "in pausa, riprende tra {time}", "fazendo uma pausa, continua em {time}", "neemt pauze, gaat verder over {time}",
        "przerwa, dalej za {time}", "перерыв, продолжение через {time}", "перерва, далі через {time}", "molada, {time} sonra devam eder", "休憩中、再開まで {time}", "休息中，{time} 后继续", "休息中，{time} 後繼續", "휴식 중, {time} 후 계속", "استراحة، يستأنف خلال {time}", "विराम पर, {time} में जारी"),
    "sp_full": (
        "waiting for you: {n} listings to confirm in the Steam app, goes on below {limit}", "wartet auf dich: {n} Angebote in der Steam-App bestätigen, weiter geht es unter {limit}", "vous attend : {n} offres à confirmer dans l'application Steam, reprise en dessous de {limit}",
        "te espera: {n} ofertas por confirmar en la aplicación de Steam, sigue por debajo de {limit}", "ti aspetta: {n} offerte da confermare nell'app di Steam, riprende sotto {limit}", "esperando você: {n} ofertas para confirmar no app do Steam, continua abaixo de {limit}",
        "wacht op jou: {n} aanbiedingen te bevestigen in de Steam-app, gaat verder onder {limit}", "czeka na ciebie: {n} ofert do potwierdzenia w aplikacji Steam, dalej poniżej {limit}", "ждёт вас: подтвердите предложения в приложении Steam ({n}), продолжение при числе ниже {limit}",
        "чекає на вас: підтвердьте пропозиції в застосунку Steam ({n}), далі при числі нижче {limit}", "seni bekliyor: Steam uygulamasında onaylanacak {n} ilan var, {limit} altına inince sürer", "確認待ち：Steamアプリで{n}件を確認してください。{limit}件未満で再開します",
        "等你确认：Steam 应用中有 {n} 个上架待确认，少于 {limit} 个时继续", "等你確認：Steam 應用程式中有 {n} 個上架待確認，少於 {limit} 個時繼續", "확인 대기 중: Steam 앱에서 {n}개를 확인하세요. {limit}개 미만이면 계속됩니다", "بانتظارك: {n} من العروض للتأكيد في تطبيق Steam، ويستأنف عند أقل من {limit}",
        "आपका इंतज़ार: Steam ऐप में {n} लिस्टिंग की पुष्टि करें, {limit} से कम होने पर जारी रहेगा"),
    "sp_held": (
        "paused", "pausiert", "suspendu", "en pausa", "sospeso", "pausado", "gepauzeerd", "wstrzymano", "на паузе", "призупинено", "duraklatıldı", "一時停止中", "已暂停", "已暫停", "일시 중지됨", "متوقف مؤقتًا", "रुका हुआ"),
    "sp_left": (
        "about {time} left", "noch etwa {time}", "encore environ {time}", "quedan unos {time}", "ancora circa {time}", "faltam cerca de {time}", "nog ongeveer {time}", "jeszcze około {time}", "осталось около {time}", "лишилося близько {time}", "yaklaşık {time} kaldı", "残り約{time}",
        "还需约 {time}", "還需約 {time}", "약 {time} 남음", "يتبقى نحو {time}", "लगभग {time} शेष"),
    "sp_hold": (
        "Pause", "Pausieren", "Suspendre", "Pausar", "Sospendi", "Pausar", "Pauzeren", "Wstrzymaj", "Приостановить", "Призупинити", "Duraklat", "一時停止", "暂停", "暫停", "일시 중지", "إيقاف مؤقت", "रोकें"),
    "sp_go_on": (
        "Continue", "Weiter", "Continuer", "Continuar", "Continua", "Continuar", "Doorgaan", "Kontynuuj", "Продолжить", "Продовжити", "Devam et", "再開", "继续", "繼續", "계속", "متابعة", "जारी रखें"),
    "sp_no_count": (
        "Stopped: Steam did not say how many listings are still unconfirmed.", "Angehalten: Steam hat nicht verraten, wie viele Angebote noch unbestätigt sind.", "Arrêté : Steam n'a pas indiqué combien d'offres ne sont pas encore confirmées.",
        "Detenido: Steam no dijo cuántas ofertas siguen sin confirmar.", "Fermato: Steam non ha detto quante offerte sono ancora da confermare.", "Parado: o Steam não informou quantas ofertas ainda estão sem confirmação.",
        "Gestopt: Steam gaf niet aan hoeveel aanbiedingen nog onbevestigd zijn.", "Zatrzymano: Steam nie podał, ile ofert jest jeszcze niepotwierdzonych.", "Остановлено: Steam не сообщил, сколько предложений ещё не подтверждено.",
        "Зупинено: Steam не повідомив, скільки пропозицій ще не підтверджено.", "Durduruldu: Steam kaç ilanın hâlâ onaysız olduğunu bildirmedi.", "停止しました：未確認の出品数をSteamから取得できませんでした。", "已停止：Steam 未告知还有多少上架未确认。",
        "已停止：Steam 未告知還有多少上架未確認。", "중지됨: 아직 확인되지 않은 판매 등록 수를 Steam이 알려 주지 않았습니다.", "توقف: لم يوضح Steam عدد العروض التي لم تؤكد بعد.", "रोका गया: Steam ने नहीं बताया कि कितनी लिस्टिंग अभी अपुष्ट हैं।"),
    "sp_idle": (
        "No sale is running.", "Gerade läuft kein Verkauf.", "Aucune vente en cours.", "No hay ninguna venta en curso.", "Nessuna vendita in corso.", "Nenhuma venda em andamento.", "Er loopt geen verkoop.", "Nie trwa żadna sprzedaż.", "Продажа не идёт.", "Продаж не триває.",
        "Şu anda satış yok.", "販売は実行されていません。", "当前没有出售任务。", "目前沒有出售作業。", "진행 중인 판매가 없습니다.", "لا يوجد بيع جارٍ.", "कोई बिक्री नहीं चल रही।"),
    "sp_sale": (
        "Selling the inventory", "Inventar verkaufen", "Vente de l'inventaire", "Venta del inventario", "Vendita dell'inventario", "Venda do inventário", "Inventaris verkopen", "Sprzedaż ekwipunku", "Продажа инвентаря", "Продаж інвентарю", "Envanter satışı", "インベントリの販売",
        "出售库存", "出售物品庫", "인벤토리 판매", "بيع المخزون", "इन्वेंटरी की बिक्री"),
    "sp_quit": (
        "Things from your inventory are still being listed. Stop that and quit?", "Es wird gerade noch Inventar verkauft. Beenden und schließen?",
        "Des objets de votre inventaire sont encore en cours de mise en vente. Arrêter et quitter ?", "Todavía se están poniendo a la venta objetos de tu inventario. ¿Detener y salir?",
        "Oggetti del tuo inventario sono ancora in fase di messa in vendita. Interrompere e uscire?", "Itens do seu inventário ainda estão sendo colocados à venda. Parar e sair?",
        "Er worden nog items uit je inventaris te koop gezet. Stoppen en afsluiten?", "Przedmioty z ekwipunku są jeszcze wystawiane na sprzedaż. Zatrzymać i zamknąć?",
        "Предметы из инвентаря ещё выставляются на продажу. Остановить и выйти?", "Предмети з інвентарю ще виставляються на продаж. Зупинити й вийти?",
        "Envanterindeki eşyalar hâlâ satışa çıkarılıyor. Durdurup çıkılsın mı?", "インベントリの出品がまだ続いています。中止して終了しますか？",
        "库存物品仍在上架出售。要停止并退出吗？", "物品庫的物品仍在上架出售。要停止並結束嗎？", "인벤토리 아이템을 아직 판매 등록하는 중입니다. 중지하고 종료할까요?",
        "لا تزال عناصر من مخزونك تُعرض للبيع. هل تريد الإيقاف والخروج؟", "आपकी इन्वेंटरी की चीज़ें अभी बिक्री पर डाली जा रही हैं। रोककर बंद करें?"),
    "sp_hint": (
        "How fast listings go to the market. You confirm every one of them yourself in the Steam app; choose a speed you can keep up with. Changes count at once, even while a sale is running.",
        "Wie schnell Angebote auf den Markt gehen. Bestätigen musst du jedes selbst in der Steam-App, also nimm ein Tempo, bei dem du mitkommst. Änderungen gelten sofort, auch mitten im Verkauf.",
        "À quelle vitesse les offres arrivent sur le marché. Vous confirmez chacune vous-même dans l'application Steam ; choisissez un rythme que vous pouvez suivre. Les changements comptent aussitôt, même pendant une vente.",
        "La rapidez con que las ofertas llegan al mercado. Tú confirmas cada una en la aplicación de Steam; elige un ritmo que puedas seguir. Los cambios valen al momento, incluso durante una venta.",
        "Quanto velocemente le offerte arrivano sul mercato. Ognuna la confermi tu nell'app di Steam: scegli un ritmo che riesci a seguire. Le modifiche valgono subito, anche durante una vendita.",
        "A rapidez com que as ofertas vão ao mercado. Você mesmo confirma cada uma no app do Steam; escolha um ritmo que consiga acompanhar. As mudanças valem na hora, mesmo durante uma venda.",
        "Hoe snel aanbiedingen op de markt komen. Je bevestigt ze allemaal zelf in de Steam-app; kies een tempo dat je kunt bijhouden. Wijzigingen gelden meteen, ook tijdens een verkoop.",
        "Jak szybko oferty trafiają na rynek. Każdą potwierdzasz samodzielnie w aplikacji Steam, więc wybierz tempo, za którym nadążysz. Zmiany działają od razu, także w trakcie sprzedaży.",
        "Как быстро предложения попадают на площадку. Каждое вы подтверждаете сами в приложении Steam, поэтому выберите посильный темп. Изменения действуют сразу, даже во время продажи.",
        "Як швидко пропозиції потрапляють на ринок. Кожну ви підтверджуєте самі в застосунку Steam, тож оберіть посильний темп. Зміни діють одразу, навіть під час продажу.",
        "İlanların pazara ne hızda çıkacağı. Her birini Steam uygulamasında kendin onaylarsın; yetişebileceğin bir hız seç. Değişiklikler satış sürerken bile hemen geçerli olur.",
        "出品をマーケットに出す速さです。確認は1件ずつ自分でSteamアプリから行うため、無理のない速さを選んでください。変更は販売中でもすぐに反映されます。",
        "上架到市场的速度。每一件都需要你自己在 Steam 应用中确认，请选择跟得上的速度。更改立即生效，出售过程中也一样。",
        "上架到市集的速度。每一件都需要你自己在 Steam 應用程式中確認，請選擇跟得上的速度。變更立即生效，出售過程中也一樣。",
        "판매 등록이 시장에 올라가는 속도입니다. 모든 등록은 Steam 앱에서 직접 확인해야 하므로 따라갈 수 있는 속도를 고르세요. 변경은 판매 중에도 바로 적용됩니다.",
        "سرعة وصول العروض إلى السوق. أنت من يؤكد كل عرض في تطبيق Steam، فاختر سرعة يمكنك مجاراتها. تسري التغييرات فورًا حتى أثناء البيع.",
        "लिस्टिंग कितनी तेज़ी से मार्केट पर जाती हैं। हर एक की पुष्टि आपको खुद Steam ऐप में करनी होती है, इसलिए ऐसी गति चुनें जिसके साथ आप चल सकें। बदलाव तुरंत लागू होते हैं, बिक्री के बीच में भी।"),
}

#: what the phones show, with the order of the placeholders
PHONE: dict[str, tuple[str, ...]] = {
    "sp_sale": (), "sp_state": ("n", "total"), "sp_next": ("time",), "sp_rest": ("time",), "sp_full": ("n", "limit"), "sp_held": (),
    "sp_left": ("time",), "sp_hold": (), "sp_go_on": (), "sp_every": ("n",), "sp_title": (),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
