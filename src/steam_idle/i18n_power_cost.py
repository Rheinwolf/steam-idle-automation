"""Texts of "what idling costs in electricity" (v3.0.9) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "cost_title": (
        "Electricity costs", "Stromkosten", "Coût de l'électricité", "Coste de la electricidad", "Costi dell'elettricità", "Custo da eletricidade", "Stroomkosten", "Koszty prądu",
        "Расходы на электричество", "Витрати на електрику", "Elektrik maliyeti", "電気代", "电费", "電費", "전기 요금", "تكلفة الكهرباء", "बिजली का खर्च"),
    "cost_hint": (
        "What idling costs: running time × watts × price. It is an estimate, because the program cannot measure the power draw. If you change a value, the past is recalculated with it as well.",
        "Was das Idlen kostet: Laufzeit × Watt × Preis. Das ist eine Schätzung, denn das Programm kann den Verbrauch nicht messen. Änderst du einen Wert, wird auch die Vergangenheit damit neu gerechnet.",
        "Ce que coûte l'idle : durée × watts × prix. C'est une estimation, car le programme ne peut pas mesurer la consommation. Si vous changez une valeur, le passé est aussi recalculé.",
        "Lo que cuesta el idle: tiempo × vatios × precio. Es una estimación, porque el programa no puede medir el consumo. Si cambias un valor, también se recalcula el pasado.",
        "Quanto costa l'idle: tempo × watt × prezzo. È una stima, perché il programma non può misurare il consumo. Se cambi un valore, viene ricalcolato anche il passato.",
        "Quanto custa o idle: tempo × watts × preço. É uma estimativa, porque o programa não consegue medir o consumo. Se você mudar um valor, o passado também é recalculado.",
        "Wat idlen kost: looptijd × watt × prijs. Het is een schatting, want het programma kan het verbruik niet meten. Verander je een waarde, dan wordt ook het verleden opnieuw berekend.",
        "Ile kosztuje idlowanie: czas × waty × cena. To szacunek, bo program nie może zmierzyć poboru prądu. Po zmianie wartości przeliczana jest też przeszłość.",
        "Сколько стоит айдл: время × ватты × цена. Это оценка, потому что программа не может измерить потребление. При изменении значения пересчитывается и прошлое.",
        "Скільки коштує айдл: час × вати × ціна. Це оцінка, бо програма не може виміряти споживання. Якщо змінити значення, перераховується й минуле.",
        "Idle'ın maliyeti: çalışma süresi × watt × fiyat. Program tüketimi ölçemediği için bu bir tahmindir. Bir değeri değiştirirseniz geçmiş de yeniden hesaplanır.",
        "放置にかかる費用：稼働時間 × ワット × 単価。プログラムは消費電力を測れないため、これは推定です。値を変えると過去の分も計算し直されます。",
        "挂机的花费：运行时间 × 瓦数 × 电价。程序无法测量功耗，所以这是估算值。更改数值后，过去的费用也会重新计算。",
        "掛機的花費：執行時間 × 瓦數 × 電價。程式無法測量功耗，所以這是估算值。變更數值後，過去的費用也會重新計算。",
        "방치 비용: 실행 시간 × 와트 × 요금. 프로그램은 소비 전력을 잴 수 없으므로 추정치입니다. 값을 바꾸면 지난 비용도 다시 계산됩니다.",
        "كم يكلف التشغيل الخامل: المدة × الواط × السعر. هذا تقدير، لأن البرنامج لا يستطيع قياس الاستهلاك. وعند تغيير قيمة يُعاد حساب الماضي أيضًا.",
        "आइडल का खर्च: चलने का समय × वॉट × दर। यह अनुमान है, क्योंकि प्रोग्राम खपत नहीं माप सकता। कोई मान बदलने पर पिछला खर्च भी फिर से गिना जाता है।"),
    "cost_on": (
        "Show the electricity costs", "Stromkosten anzeigen", "Afficher le coût de l'électricité", "Mostrar el coste de la electricidad", "Mostra i costi dell'elettricità", "Mostrar o custo da eletricidade", "Stroomkosten tonen", "Pokazuj koszty prądu",
        "Показывать расходы на электричество", "Показувати витрати на електрику", "Elektrik maliyetini göster", "電気代を表示", "显示电费", "顯示電費", "전기 요금 표시", "إظهار تكلفة الكهرباء", "बिजली का खर्च दिखाएँ"),
    "cost_watts": (
        "Power draw of the PC while idling (watts)", "Verbrauch des PCs beim Idlen (Watt)", "Consommation du PC pendant l'idle (watts)", "Consumo del PC durante el idle (vatios)", "Consumo del PC durante l'idle (watt)", "Consumo do PC durante o idle (watts)", "Verbruik van de pc tijdens het idlen (watt)", "Pobór mocy PC podczas idlowania (waty)",
        "Потребление ПК во время айдла (ватты)", "Споживання ПК під час айдлу (вати)", "Idle sırasında bilgisayarın tüketimi (watt)", "放置中のPCの消費電力（ワット）", "挂机时电脑的功耗（瓦）", "掛機時電腦的功耗（瓦）", "방치 중 PC 소비 전력(와트)", "استهلاك الحاسوب أثناء التشغيل الخامل (واط)", "आइडल के दौरान PC की खपत (वॉट)"),
    "cost_watts_hint": (
        "A plug-in power meter tells it exactly. A desktop PC without a real game often draws around 60 W. Add the monitor only if it stays on because of idling.",
        "Genau sagt es ein Strommessgerät für die Steckdose. Ein Desktop-PC ohne echtes Spiel braucht oft um die 60 W. Den Monitor nur mitrechnen, wenn er wegen des Idlens an bleibt.",
        "Un wattmètre de prise le dit précisément. Un PC de bureau sans vrai jeu consomme souvent environ 60 W. N'ajoutez l'écran que s'il reste allumé à cause de l'idle.",
        "Un medidor de enchufe lo dice con exactitud. Un PC de sobremesa sin un juego real suele gastar unos 60 W. Suma el monitor solo si se queda encendido por el idle.",
        "Un misuratore da presa lo dice con precisione. Un PC fisso senza un vero gioco consuma spesso circa 60 W. Aggiungi il monitor solo se resta acceso per l'idle.",
        "Um medidor de tomada diz com exatidão. Um PC de mesa sem um jogo de verdade costuma gastar cerca de 60 W. Some o monitor só se ele ficar ligado por causa do idle.",
        "Een energiemeter voor het stopcontact zegt het precies. Een desktop zonder echt spel verbruikt vaak zo'n 60 W. Tel het beeldscherm alleen mee als het door het idlen aan blijft.",
        "Dokładnie powie to miernik do gniazdka. Komputer stacjonarny bez prawdziwej gry pobiera często około 60 W. Monitor doliczaj tylko wtedy, gdy świeci się z powodu idlowania.",
        "Точно покажет ваттметр для розетки. Настольный ПК без настоящей игры часто потребляет около 60 Вт. Монитор учитывайте, только если он включён из-за айдла.",
        "Точно покаже ватметр для розетки. Настільний ПК без справжньої гри часто споживає близько 60 Вт. Монітор враховуйте, лише якщо він увімкнений через айдл.",
        "Bunu prize takılan bir güç ölçer kesin söyler. Gerçek oyun çalışmayan bir masaüstü çoğu zaman 60 W civarı çeker. Monitörü yalnızca idle yüzünden açık kalıyorsa ekleyin.",
        "コンセント用の電力計なら正確に分かります。本物のゲームを動かしていないデスクトップPCは60W前後が多いです。モニターは放置のために付けている場合だけ加えてください。",
        "插座式电量计可以测得准确数值。没有运行真正游戏的台式机通常约为 60 W。只有因挂机而一直亮着的显示器才需要算进去。",
        "插座式電量計可以測得準確數值。沒有執行真正遊戲的桌上型電腦通常約為 60 W。只有因掛機而一直亮著的螢幕才需要算進去。",
        "콘센트형 전력 측정기가 정확히 알려 줍니다. 실제 게임을 하지 않는 데스크톱은 보통 60W 안팎입니다. 모니터는 방치 때문에 켜 두는 경우에만 더하세요.",
        "جهاز قياس يوضع في المقبس يخبرك بالضبط. الحاسوب المكتبي من دون لعبة حقيقية يستهلك غالبًا نحو 60 واط. أضف الشاشة فقط إذا بقيت مضاءة بسبب التشغيل الخامل.",
        "सॉकेट वाला पावर मीटर सही मान बताता है। असली गेम के बिना डेस्कटॉप PC अक्सर लगभग 60 W लेता है। मॉनिटर तभी जोड़ें, जब वह आइडल की वजह से चालू रहता हो।"),
    "cost_price": (
        "Price per kWh", "Preis pro kWh", "Prix par kWh", "Precio por kWh", "Prezzo per kWh", "Preço por kWh", "Prijs per kWh", "Cena za kWh", "Цена за кВт·ч", "Ціна за кВт·год", "kWh başına fiyat", "1kWhあたりの単価", "每千瓦时电价", "每度電價", "kWh당 요금", "السعر لكل كيلوواط ساعة", "प्रति kWh दर"),
    "cost_price_hint": (
        "It is on your electricity bill: 37.3 cents are 0.373. That was the average for households in Germany in 2026.",
        "Er steht auf deiner Stromrechnung: 37,3 Cent sind 0,373. So viel zahlten Haushalte in Deutschland 2026 im Schnitt.",
        "Il figure sur votre facture : 37,3 centimes font 0,373. C'était la moyenne des ménages en Allemagne en 2026.",
        "Está en tu factura: 37,3 céntimos son 0,373. Era la media de los hogares en Alemania en 2026.",
        "È sulla tua bolletta: 37,3 centesimi sono 0,373. Era la media delle famiglie in Germania nel 2026.",
        "Está na sua conta de luz: 37,3 centavos são 0,373. Essa era a média das residências na Alemanha em 2026.",
        "Hij staat op je energierekening: 37,3 cent is 0,373. Dat was het gemiddelde voor huishoudens in Duitsland in 2026.",
        "Jest na rachunku za prąd: 37,3 centa to 0,373. Tyle średnio płaciły gospodarstwa domowe w Niemczech w 2026 roku.",
        "Она указана в счёте: 37,3 цента — это 0,373. Столько в среднем платили домохозяйства в Германии в 2026 году.",
        "Вона вказана в рахунку: 37,3 цента — це 0,373. Стільки в середньому платили домогосподарства в Німеччині у 2026 році.",
        "Elektrik faturanızda yazar: 37,3 sent, 0,373 demektir. Bu, 2026'da Almanya'daki hanelerin ortalamasıydı.",
        "電気の請求書に載っています。37.3セントなら0.373です。これは2026年のドイツの家庭の平均です。",
        "电费单上有：37.3 分即 0.373。这是 2026 年德国家庭的平均价格。",
        "電費單上有：37.3 分即 0.373。這是 2026 年德國家庭的平均價格。",
        "전기 요금 고지서에 있습니다. 37.3센트는 0.373입니다. 2026년 독일 가정의 평균값입니다.",
        "تجده في فاتورة الكهرباء: 37.3 سنتًا تعني 0.373. كان هذا متوسط المنازل في ألمانيا عام 2026.",
        "यह आपके बिजली बिल पर है: 37.3 सेंट यानी 0.373। 2026 में जर्मनी के घरों का औसत यही था।"),
    "cost_currency": (
        "Currency", "Währung", "Devise", "Moneda", "Valuta", "Moeda", "Valuta", "Waluta", "Валюта", "Валюта", "Para birimi", "通貨", "货币", "貨幣", "통화", "العملة", "मुद्रा"),
    "cost_anyway": (
        "Would the PC be on anyway?", "Wäre der PC sowieso an?", "Le PC serait-il allumé de toute façon ?", "¿Estaría el PC encendido de todos modos?", "Il PC sarebbe acceso comunque?", "O PC estaria ligado de qualquer jeito?", "Zou de pc toch al aan staan?", "Czy PC i tak byłby włączony?",
        "ПК был бы включён и так?", "ПК був би ввімкнений і так?", "Bilgisayar zaten açık olur muydu?", "PCはどのみち付いていますか？", "电脑本来就会开着吗？", "電腦本來就會開著嗎？", "PC가 어차피 켜져 있나요?", "هل كان الحاسوب سيعمل على أي حال؟", "क्या PC वैसे भी चालू रहता?"),
    "cost_anyway_hint": (
        "In the time it would be on anyway, idling only costs the few extra watts.",
        "In der Zeit, in der er sowieso an wäre, kostet das Idlen nur die paar Watt extra.",
        "Pendant le temps où il serait allumé de toute façon, l'idle ne coûte que les quelques watts en plus.",
        "En las horas en que estaría encendido de todos modos, el idle solo cuesta los pocos vatios de más.",
        "Nelle ore in cui sarebbe acceso comunque, l'idle costa solo i pochi watt in più.",
        "No tempo em que ele estaria ligado de qualquer jeito, o idle só custa os poucos watts a mais.",
        "In de tijd dat hij toch al aan zou staan, kost idlen alleen de paar extra watt.",
        "W czasie, gdy i tak byłby włączony, idlowanie kosztuje tylko te kilka dodatkowych watów.",
        "В то время, когда он был бы включён и так, айдл стоит лишь несколько лишних ватт.",
        "У той час, коли він був би ввімкнений і так, айдл коштує лише кілька зайвих ватів.",
        "Zaten açık olacağı sürede idle yalnızca birkaç ek watt'a mal olur.",
        "どのみち付いている時間は、放置の費用は増えた数ワット分だけです。",
        "在电脑本来就开着的时间里，挂机只多花那几瓦。",
        "在電腦本來就開著的時間裡，掛機只多花那幾瓦。",
        "어차피 켜져 있을 시간에는 방치가 추가로 쓰는 몇 와트만 비용이 됩니다.",
        "في الوقت الذي كان سيعمل فيه على أي حال، لا يكلف التشغيل الخامل إلا الواطات القليلة الإضافية.",
        "जिस समय PC वैसे भी चालू रहता, उसमें आइडल का खर्च सिर्फ़ कुछ अतिरिक्त वॉट है।"),
    "cost_anyway_never": (
        "No, it only runs for idling", "Nein, er läuft nur fürs Idlen", "Non, il ne tourne que pour l'idle", "No, solo funciona para el idle", "No, è acceso solo per l'idle", "Não, só fica ligado para o idle", "Nee, hij draait alleen voor het idlen", "Nie, działa tylko dla idlowania",
        "Нет, он работает только ради айдла", "Ні, він працює лише заради айдлу", "Hayır, yalnızca idle için çalışıyor", "いいえ、放置のためだけに動いています", "不会，只为挂机而开", "不會，只為掛機而開", "아니요, 방치 때문에만 켭니다", "لا، يعمل فقط من أجل التشغيل الخامل", "नहीं, वह सिर्फ़ आइडल के लिए चलता है"),
    "cost_anyway_hours": (
        "Yes, at certain hours", "Ja, zu bestimmten Uhrzeiten", "Oui, à certaines heures", "Sí, a ciertas horas", "Sì, in certe ore", "Sim, em certos horários", "Ja, op bepaalde uren", "Tak, w określonych godzinach",
        "Да, в определённые часы", "Так, у певні години", "Evet, belirli saatlerde", "はい、決まった時間帯に", "会，在特定时段", "會，在特定時段", "예, 특정 시간대에", "نعم، في ساعات معينة", "हाँ, कुछ तय घंटों में"),
    "cost_anyway_always": (
        "Yes, always", "Ja, immer", "Oui, toujours", "Sí, siempre", "Sì, sempre", "Sim, sempre", "Ja, altijd", "Tak, zawsze", "Да, всегда", "Так, завжди", "Evet, her zaman", "はい、いつも", "会，一直开着", "會，一直開著", "예, 항상", "نعم، دائمًا", "हाँ, हमेशा"),
    "cost_from": (
        "On anyway from (hour)", "Sowieso an ab (Uhr)", "Allumé de toute façon à partir de (heure)", "Encendido de todos modos desde (hora)", "Acceso comunque dalle (ora)", "Ligado de qualquer jeito a partir de (hora)", "Toch al aan vanaf (uur)", "I tak włączony od (godzina)",
        "Включён и так с (час)", "Увімкнений і так з (година)", "Zaten açık, başlangıç (saat)", "付いている時間の開始（時）", "本来就开着：从（点）", "本來就開著：從（點）", "어차피 켜진 시간 시작(시)", "يعمل على أي حال من (الساعة)", "वैसे भी चालू: इस बजे से"),
    "cost_to": (
        "On anyway until (hour)", "Sowieso an bis (Uhr)", "Allumé de toute façon jusqu'à (heure)", "Encendido de todos modos hasta (hora)", "Acceso comunque fino alle (ora)", "Ligado de qualquer jeito até (hora)", "Toch al aan tot (uur)", "I tak włączony do (godzina)",
        "Включён и так до (час)", "Увімкнений і так до (година)", "Zaten açık, bitiş (saat)", "付いている時間の終了（時）", "本来就开着：到（点）", "本來就開著：到（點）", "어차피 켜진 시간 끝(시)", "يعمل على أي حال حتى (الساعة)", "वैसे भी चालू: इस बजे तक"),
    "cost_days": (
        "On these days", "An diesen Tagen", "Ces jours-là", "En estos días", "In questi giorni", "Nestes dias", "Op deze dagen", "W te dni", "В эти дни", "У ці дні", "Şu günlerde", "対象の曜日", "在这些日子", "在這些日子", "해당 요일", "في هذه الأيام", "इन दिनों"),
    "cost_extra_watts": (
        "Extra draw of idling while the PC is on anyway (watts)", "Mehrverbrauch durchs Idlen, wenn der PC sowieso an ist (Watt)", "Consommation en plus due à l'idle quand le PC est déjà allumé (watts)", "Consumo extra del idle cuando el PC ya está encendido (vatios)", "Consumo in più dell'idle quando il PC è già acceso (watt)", "Consumo extra do idle quando o PC já está ligado (watts)", "Extra verbruik door idlen als de pc toch al aan staat (watt)", "Dodatkowy pobór przez idlowanie, gdy PC i tak działa (waty)",
        "Лишнее потребление от айдла, когда ПК включён и так (ватты)", "Додаткове споживання від айдлу, коли ПК увімкнений і так (вати)", "Bilgisayar zaten açıkken idle'ın ek tüketimi (watt)", "PCがどのみち付いているときの放置による増加分（ワット）", "电脑本来就开着时挂机的额外功耗（瓦）", "電腦本來就開著時掛機的額外功耗（瓦）", "PC가 어차피 켜져 있을 때 방치의 추가 소비(와트)", "الاستهلاك الإضافي للتشغيل الخامل والحاسوب يعمل أصلًا (واط)", "PC वैसे भी चालू हो, तब आइडल की अतिरिक्त खपत (वॉट)"),
    "cost_parts": (
        "What counts", "Was mitzählt", "Ce qui compte", "Qué cuenta", "Che cosa conta", "O que conta", "Wat meetelt", "Co się liczy", "Что учитывается", "Що враховується", "Neler sayılır", "数えるもの", "计入内容", "計入內容", "포함할 항목", "ما الذي يُحسب", "क्या गिना जाए"),
    "cost_main": (
        "Large number", "Große Zahl", "Grand nombre", "Número grande", "Numero grande", "Número grande", "Groot getal", "Duża liczba", "Крупное число", "Велике число", "Büyük sayı", "大きく表示する数字", "大号数字", "大號數字", "크게 표시할 숫자", "الرقم الكبير", "बड़ी संख्या"),
    "cost_night": (
        "Second price at certain hours (night rate)", "Zweiter Preis zu bestimmten Uhrzeiten (Nachtstrom)", "Deuxième prix à certaines heures (tarif de nuit)", "Segundo precio a ciertas horas (tarifa nocturna)", "Secondo prezzo in certe ore (tariffa notturna)", "Segundo preço em certos horários (tarifa noturna)", "Tweede prijs op bepaalde uren (nachttarief)", "Druga cena w określonych godzinach (taryfa nocna)",
        "Вторая цена в определённые часы (ночной тариф)", "Друга ціна в певні години (нічний тариф)", "Belirli saatlerde ikinci fiyat (gece tarifesi)", "時間帯別の第2単価（夜間料金）", "特定时段的第二电价（夜间电价）", "特定時段的第二電價（夜間電價）", "특정 시간대의 두 번째 요금(심야 요금)", "سعر ثانٍ في ساعات معينة (تعرفة ليلية)", "कुछ घंटों में दूसरी दर (रात की दर)"),
    "cost_night_price": (
        "Second price per kWh", "Zweiter Preis pro kWh", "Deuxième prix par kWh", "Segundo precio por kWh", "Secondo prezzo per kWh", "Segundo preço por kWh", "Tweede prijs per kWh", "Druga cena za kWh", "Вторая цена за кВт·ч", "Друга ціна за кВт·год", "kWh başına ikinci fiyat", "第2単価（1kWhあたり）", "第二电价（每千瓦时）", "第二電價（每度）", "kWh당 두 번째 요금", "السعر الثاني لكل كيلوواط ساعة", "प्रति kWh दूसरी दर"),
    "cost_night_from": (
        "Second price from (hour)", "Zweiter Preis ab (Uhr)", "Deuxième prix à partir de (heure)", "Segundo precio desde (hora)", "Secondo prezzo dalle (ora)", "Segundo preço a partir de (hora)", "Tweede prijs vanaf (uur)", "Druga cena od (godzina)", "Вторая цена с (час)", "Друга ціна з (година)", "İkinci fiyat başlangıcı (saat)", "第2単価の開始（時）", "第二电价：从（点）", "第二電價：從（點）", "두 번째 요금 시작(시)", "السعر الثاني من (الساعة)", "दूसरी दर: इस बजे से"),
    "cost_night_to": (
        "Second price until (hour)", "Zweiter Preis bis (Uhr)", "Deuxième prix jusqu'à (heure)", "Segundo precio hasta (hora)", "Secondo prezzo fino alle (ora)", "Segundo preço até (hora)", "Tweede prijs tot (uur)", "Druga cena do (godzina)", "Вторая цена до (час)", "Друга ціна до (година)", "İkinci fiyat bitişi (saat)", "第2単価の終了（時）", "第二电价：到（点）", "第二電價：到（點）", "두 번째 요금 끝(시)", "السعر الثاني حتى (الساعة)", "दूसरी दर: इस बजे तक"),
    "cost_p_today": (
        "Today", "Heute", "Aujourd'hui", "Hoy", "Oggi", "Hoje", "Vandaag", "Dzisiaj", "Сегодня", "Сьогодні", "Bugün", "今日", "今天", "今天", "오늘", "اليوم", "आज"),
    "cost_p_week": (
        "Last 7 days", "Letzte 7 Tage", "7 derniers jours", "Últimos 7 días", "Ultimi 7 giorni", "Últimos 7 dias", "Laatste 7 dagen", "Ostatnie 7 dni", "Последние 7 дней", "Останні 7 днів", "Son 7 gün", "過去7日間", "最近 7 天", "最近 7 天", "최근 7일", "آخر 7 أيام", "पिछले 7 दिन"),
    "cost_p_month": (
        "This month", "Dieser Monat", "Ce mois-ci", "Este mes", "Questo mese", "Este mês", "Deze maand", "Ten miesiąc", "Этот месяц", "Цей місяць", "Bu ay", "今月", "本月", "本月", "이번 달", "هذا الشهر", "इस महीने"),
    "cost_p_year": (
        "This year", "Dieses Jahr", "Cette année", "Este año", "Quest'anno", "Este ano", "Dit jaar", "Ten rok", "Этот год", "Цей рік", "Bu yıl", "今年", "今年", "今年", "올해", "هذا العام", "इस साल"),
    "cost_p_all": (
        "All recorded", "Alles Erfasste", "Tout ce qui est enregistré", "Todo lo registrado", "Tutto il registrato", "Tudo o que foi registrado", "Alles wat is vastgelegd", "Wszystko zapisane", "Всё записанное", "Усе записане", "Kaydedilenlerin tümü", "記録のすべて", "全部记录", "全部記錄", "기록 전체", "كل المسجَّل", "अब तक दर्ज सब"),
    "cost_col_cost": (
        "Costs", "Kosten", "Coût", "Coste", "Costo", "Custo", "Kosten", "Koszt", "Стоимость", "Вартість", "Maliyet", "費用", "费用", "費用", "비용", "التكلفة", "खर्च"),
    "cost_col_kwh": (
        "Electricity", "Strom", "Électricité", "Electricidad", "Elettricità", "Eletricidade", "Stroom", "Prąd", "Электричество", "Електрика", "Elektrik", "電力", "用电量", "用電量", "전력", "الكهرباء", "बिजली"),
    "cost_col_pc": (
        "PC running", "PC lief", "PC en marche", "PC en marcha", "PC in funzione", "PC ligado", "Pc draaide", "PC działał", "ПК работал", "ПК працював", "Bilgisayar çalıştı", "PC稼働", "电脑运行", "電腦執行", "PC 가동", "عمل الحاسوب", "PC चला"),
    "cost_col_games": (
        "Game hours", "Spielstunden", "Heures de jeu", "Horas de juego", "Ore di gioco", "Horas de jogo", "Speeluren", "Godziny gier", "Часы в играх", "Години в іграх", "Oyun saati", "ゲーム時間", "游戏时长", "遊戲時數", "게임 시간", "ساعات اللعب", "गेम के घंटे"),
    "cost_estimate": (
        "Estimated with {watts} W and {price} per kWh.", "Geschätzt mit {watts} W und {price} pro kWh.", "Estimé avec {watts} W et {price} par kWh.", "Estimado con {watts} W y {price} por kWh.", "Stimato con {watts} W e {price} per kWh.", "Estimado com {watts} W e {price} por kWh.", "Geschat met {watts} W en {price} per kWh.", "Oszacowano dla {watts} W i {price} za kWh.",
        "Оценка при {watts} Вт и {price} за кВт·ч.", "Оцінка за {watts} Вт і {price} за кВт·год.", "{watts} W ve kWh başına {price} ile tahmin edildi.", "{watts} W、1kWhあたり{price}で推定。", "按 {watts} W、每千瓦时 {price} 估算。", "按 {watts} W、每度 {price} 估算。", "{watts}W, kWh당 {price} 기준 추정치입니다.", "تقدير على أساس {watts} واط و{price} لكل كيلوواط ساعة.", "{watts} W और {price} प्रति kWh के हिसाब से अनुमान।"),
    "cost_typical": (
        "These are typical values, not yours. Enter your own in the settings.", "Das sind typische Werte, nicht deine. Trag deine eigenen in den Einstellungen ein.", "Ce sont des valeurs typiques, pas les vôtres. Saisissez les vôtres dans les réglages.", "Son valores típicos, no los tuyos. Pon los tuyos en los ajustes.",
        "Sono valori tipici, non i tuoi. Inserisci i tuoi nelle impostazioni.", "São valores típicos, não os seus. Informe os seus nas configurações.", "Dit zijn typische waarden, niet die van jou. Vul je eigen waarden in bij de instellingen.", "To typowe wartości, nie twoje. Wpisz własne w ustawieniach.",
        "Это типичные значения, не ваши. Укажите свои в настройках.", "Це типові значення, не ваші. Вкажіть свої в налаштуваннях.", "Bunlar tipik değerler, sizinkiler değil. Kendi değerlerinizi ayarlara girin.", "これは一般的な値で、あなたの値ではありません。設定で自分の値を入力してください。",
        "这些是典型值，不是您的数值。请在设置中填写您自己的数值。", "這些是典型值，不是您的數值。請在設定中填寫您自己的數值。", "일반적인 값이며 내 값이 아닙니다. 설정에서 직접 입력하세요.", "هذه قيم نموذجية وليست قيمك. أدخل قيمك في الإعدادات.", "ये सामान्य मान हैं, आपके नहीं। अपने मान सेटिंग में डालें।"),
    "cost_extra_note": (
        "While the PC would be on anyway, only {watts} W count.", "Solange der PC sowieso an wäre, zählen nur {watts} W.", "Tant que le PC serait allumé de toute façon, seuls {watts} W comptent.", "Mientras el PC estaría encendido de todos modos, solo cuentan {watts} W.", "Finché il PC sarebbe acceso comunque, contano solo {watts} W.", "Enquanto o PC estaria ligado de qualquer jeito, só contam {watts} W.", "Zolang de pc toch al aan zou staan, tellen alleen {watts} W.", "Gdy PC i tak byłby włączony, liczy się tylko {watts} W.",
        "Пока ПК был бы включён и так, считаются только {watts} Вт.", "Поки ПК був би ввімкнений і так, рахуються лише {watts} Вт.", "Bilgisayarın zaten açık olacağı sürede yalnızca {watts} W sayılır.", "PCがどのみち付いている間は{watts} Wだけを数えます。", "电脑本来就开着的时间只计 {watts} W。", "電腦本來就開著的時間只計 {watts} W。", "PC가 어차피 켜져 있는 동안은 {watts}W만 계산합니다.", "ما دام الحاسوب سيعمل على أي حال، يُحسب {watts} واط فقط.", "जब PC वैसे भी चालू रहता, तब सिर्फ़ {watts} W गिने जाते हैं।"),
    "cost_since": (
        "Recorded since {day}.", "Erfasst seit {day}.", "Enregistré depuis le {day}.", "Registrado desde el {day}.", "Registrato dal {day}.", "Registrado desde {day}.", "Vastgelegd sinds {day}.", "Zapisywane od {day}.", "Записывается с {day}.", "Записується з {day}.", "{day} tarihinden beri kaydediliyor.", "{day}から記録。", "自 {day} 起记录。", "自 {day} 起記錄。", "{day}부터 기록.", "مسجَّل منذ {day}.", "{day} से दर्ज।"),
    "cost_none": (
        "No running time recorded yet.", "Noch keine Laufzeit erfasst.", "Aucune durée enregistrée pour l'instant.", "Aún no hay tiempo registrado.", "Ancora nessun tempo registrato.", "Nenhum tempo registrado ainda.", "Nog geen looptijd vastgelegd.", "Nie zapisano jeszcze czasu działania.", "Время работы ещё не записано.", "Час роботи ще не записано.", "Henüz çalışma süresi kaydedilmedi.", "まだ稼働時間の記録がありません。", "尚无运行时间记录。", "尚無執行時間記錄。", "아직 기록된 실행 시간이 없습니다.", "لم يُسجَّل أي وقت تشغيل بعد.", "अभी तक कोई समय दर्ज नहीं हुआ।"),
    "cost_around": (
        "Day and night, that would be about {cost} in 30 days.", "Tag und Nacht wären das etwa {cost} in 30 Tagen.", "Jour et nuit, cela ferait environ {cost} en 30 jours.", "Día y noche serían unos {cost} en 30 días.", "Giorno e notte sarebbero circa {cost} in 30 giorni.", "Dia e noite, seriam cerca de {cost} em 30 dias.", "Dag en nacht zou dat ongeveer {cost} in 30 dagen zijn.", "Dniem i nocą byłoby to około {cost} w 30 dni.",
        "Круглосуточно это примерно {cost} за 30 дней.", "Цілодобово це приблизно {cost} за 30 днів.", "Gece gündüz çalışsa 30 günde yaklaşık {cost} olurdu.", "昼夜動かすと30日で約{cost}です。", "若日夜运行，30 天约为 {cost}。", "若日夜執行，30 天約為 {cost}。", "밤낮으로 돌리면 30일에 약 {cost}입니다.", "ليلًا ونهارًا يكون ذلك نحو {cost} في 30 يومًا.", "दिन-रात चलने पर 30 दिन में लगभग {cost} होंगे।"),
    "cost_thousand": (
        "1,000 game hours cost about {cost}.", "1.000 Spielstunden kosten etwa {cost}.", "1 000 heures de jeu coûtent environ {cost}.", "1.000 horas de juego cuestan unos {cost}.", "1.000 ore di gioco costano circa {cost}.", "1.000 horas de jogo custam cerca de {cost}.", "1.000 speeluren kosten ongeveer {cost}.", "1000 godzin gier kosztuje około {cost}.",
        "1000 часов в играх стоят примерно {cost}.", "1000 годин в іграх коштують приблизно {cost}.", "1.000 oyun saati yaklaşık {cost} tutar.", "ゲーム1,000時間で約{cost}です。", "1,000 游戏小时约花费 {cost}。", "1,000 遊戲小時約花費 {cost}。", "게임 1,000시간에 약 {cost}입니다.", "تكلف 1000 ساعة لعب نحو {cost}.", "1,000 गेम घंटों का खर्च लगभग {cost} है।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
