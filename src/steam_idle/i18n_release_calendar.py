"""Texts of the release calendar of the wishlist (v5.1.9), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "cal_title": (
        "Release calendar", "Erscheinungskalender", "Calendrier des sorties", "Calendario de lanzamientos", "Calendario delle uscite",
        "Calendário de lançamentos", "Releasekalender", "Kalendarz premier", "Календарь выхода игр", "Календар виходу ігор", "Çıkış takvimi",
        "発売カレンダー", "发售日历", "發售日曆", "출시 달력", "تقويم الإصدارات", "रिलीज़ कैलेंडर"),
    "cal_hint": (
        "Shows when the games on your Steam wishlist come out and tells you before it happens. Steam names an exact day for some games and only a month, a quarter or a year for others; those stand below the month, because the calendar never invents a day. No sign-in is needed, but the wishlist must be public or a Web API key entered.",
        "Zeigt, wann die Spiele deiner Steam-Wunschliste erscheinen, und sagt dir vorher Bescheid. Bei manchen Spielen nennt Steam den genauen Tag, bei anderen nur Monat, Quartal oder Jahr; die stehen unter dem Monat, denn der Kalender erfindet keinen Tag. Eine Anmeldung ist nicht nötig, aber die Wunschliste muss öffentlich sein oder ein Web-API-Key eingetragen.",
        "Montre quand sortent les jeux de votre liste de souhaits Steam et vous prévient avant. Pour certains jeux, Steam donne le jour exact, pour d'autres seulement le mois, le trimestre ou l'année ; ceux-là figurent sous le mois, car le calendrier n'invente jamais de jour. Aucune connexion n'est nécessaire, mais la liste doit être publique ou une clé Web API saisie.",
        "Muestra cuándo salen los juegos de tu lista de deseados de Steam y te avisa antes. De algunos juegos Steam indica el día exacto y de otros solo el mes, el trimestre o el año; esos aparecen debajo del mes, porque el calendario nunca inventa un día. No hace falta iniciar sesión, pero la lista debe ser pública o debe haber una clave de Web API.",
        "Mostra quando escono i giochi della tua lista dei desideri di Steam e ti avvisa prima. Per alcuni giochi Steam indica il giorno esatto, per altri solo il mese, il trimestre o l'anno; questi stanno sotto il mese, perché il calendario non inventa mai un giorno. Non serve accedere, ma la lista deve essere pubblica o va inserita una chiave Web API.",
        "Mostra quando saem os jogos da sua lista de desejos do Steam e avisa antes. De alguns jogos o Steam informa o dia exato, de outros só o mês, o trimestre ou o ano; esses ficam abaixo do mês, porque o calendário nunca inventa um dia. Não é preciso fazer login, mas a lista deve ser pública ou deve haver uma chave Web API.",
        "Toont wanneer de games op je Steam-verlanglijst uitkomen en waarschuwt je vooraf. Van sommige games noemt Steam de precieze dag, van andere alleen de maand, het kwartaal of het jaar; die staan onder de maand, want de kalender verzint nooit een dag. Aanmelden is niet nodig, maar de verlanglijst moet openbaar zijn of er moet een Web API-sleutel zijn ingevuld.",
        "Pokazuje, kiedy wychodzą gry z twojej listy życzeń Steam, i uprzedza cię o tym. Dla niektórych gier Steam podaje dokładny dzień, dla innych tylko miesiąc, kwartał lub rok; te stoją pod miesiącem, bo kalendarz nigdy nie wymyśla dnia. Logowanie nie jest potrzebne, ale lista musi być publiczna albo trzeba podać klucz Web API.",
        "Показывает, когда выходят игры из вашего списка желаемого Steam, и предупреждает заранее. Для одних игр Steam называет точный день, для других только месяц, квартал или год; они стоят под месяцем, потому что календарь никогда не выдумывает день. Вход не нужен, но список должен быть открытым или должен быть указан ключ Web API.",
        "Показує, коли виходять ігри з вашого списку бажаного Steam, і попереджає заздалегідь. Для одних ігор Steam називає точний день, для інших лише місяць, квартал або рік; вони стоять під місяцем, бо календар ніколи не вигадує день. Вхід не потрібен, але список має бути відкритим або має бути вказаний ключ Web API.",
        "Steam istek listenizdeki oyunların ne zaman çıkacağını gösterir ve önceden haber verir. Steam bazı oyunlar için kesin günü, bazıları için yalnızca ayı, çeyreği ya da yılı belirtir; bunlar ayın altında durur, çünkü takvim asla gün uydurmaz. Oturum açmak gerekmez, ancak liste herkese açık olmalı ya da bir Web API anahtarı girilmelidir.",
        "Steam のウィッシュリストのゲームがいつ発売されるかを表示し、事前にお知らせします。正確な日がわかるゲームもあれば、月・四半期・年しか公表されていないゲームもあります。後者は月の下に表示します。カレンダーが日付を勝手に決めることはありません。サインインは不要ですが、ウィッシュリストを公開するか Web API キーを入力する必要があります。",
        "显示 Steam 愿望单中的游戏何时发售，并提前通知你。有些游戏 Steam 给出具体日期，有些只给出月份、季度或年份；后者显示在月历下方，因为日历绝不会编造日期。无需登录，但愿望单必须公开，或填写 Web API 密钥。",
        "顯示 Steam 願望清單中的遊戲何時發售，並提前通知你。有些遊戲 Steam 給出具體日期，有些只給出月份、季度或年份；後者顯示在月曆下方，因為日曆絕不會編造日期。無需登入，但願望清單必須公開，或填寫 Web API 金鑰。",
        "Steam 찜 목록의 게임이 언제 출시되는지 보여 주고 미리 알려 줍니다. 어떤 게임은 정확한 날짜가 있고, 어떤 게임은 월, 분기, 연도만 나와 있습니다. 그런 게임은 달력 아래에 표시하며, 달력이 날짜를 지어내는 일은 없습니다. 로그인은 필요 없지만 찜 목록이 공개되어 있거나 Web API 키가 입력되어 있어야 합니다.",
        "يعرض متى تصدر ألعاب قائمة أمنياتك على Steam ويخبرك قبل ذلك. يذكر Steam اليوم المحدد لبعض الألعاب، وللبعض الآخر الشهر أو ربع السنة أو السنة فقط؛ وهذه تظهر أسفل الشهر، لأن التقويم لا يختلق يومًا أبدًا. لا حاجة إلى تسجيل الدخول، لكن يجب أن تكون القائمة عامة أو أن يُدخل مفتاح Web API.",
        "दिखाता है कि आपकी Steam विशलिस्ट के गेम कब आ रहे हैं और पहले से बताता है। कुछ गेम के लिए Steam सटीक दिन बताता है, बाकी के लिए सिर्फ़ महीना, तिमाही या साल; वे महीने के नीचे दिखते हैं, क्योंकि कैलेंडर कभी कोई दिन गढ़ता नहीं। साइन इन ज़रूरी नहीं, पर विशलिस्ट सार्वजनिक हो या Web API कुंजी दर्ज हो।"),
    "cal_btn": (
        "Release calendar …", "Erscheinungskalender …", "Calendrier des sorties …", "Calendario de lanzamientos …", "Calendario delle uscite …",
        "Calendário de lançamentos …", "Releasekalender …", "Kalendarz premier …", "Календарь выхода игр …", "Календар виходу ігор …", "Çıkış takvimi …",
        "発売カレンダー …", "发售日历 …", "發售日曆 …", "출시 달력 …", "تقويم الإصدارات …", "रिलीज़ कैलेंडर …"),
    "cal_on": (
        "Watch the release dates of the wishlist", "Erscheinungstermine der Wunschliste im Blick behalten", "Surveiller les dates de sortie de la liste de souhaits",
        "Vigilar las fechas de lanzamiento de los deseados", "Tenere d'occhio le date di uscita della lista dei desideri", "Acompanhar as datas de lançamento da lista de desejos",
        "Releasedata van de verlanglijst volgen", "Śledź daty premier z listy życzeń", "Следить за датами выхода игр из списка желаемого", "Стежити за датами виходу ігор зі списку бажаного",
        "İstek listesindeki çıkış tarihlerini takip et", "ウィッシュリストの発売日を見守る", "关注愿望单的发售日期", "關注願望清單的發售日期", "찜 목록의 출시일 지켜보기", "متابعة مواعيد إصدار قائمة الأمنيات", "विशलिस्ट की रिलीज़ तारीख़ों पर नज़र रखें"),
    "cal_on_time": (
        "Look again shortly after the planned hour of a release", "Kurz nach der geplanten Uhrzeit noch einmal nachschauen", "Vérifier à nouveau peu après l'heure de sortie prévue",
        "Volver a mirar poco después de la hora prevista", "Ricontrollare poco dopo l'ora di uscita prevista", "Verificar de novo pouco depois da hora prevista", "Kort na het geplande tijdstip opnieuw kijken",
        "Sprawdź ponownie krótko po planowanej godzinie premiery", "Проверять ещё раз вскоре после запланированного часа выхода", "Перевіряти ще раз невдовзі після запланованої години виходу", "Planlanan çıkış saatinden kısa süre sonra yeniden bak",
        "発売予定時刻の直後にもう一度確認する", "在计划发售时间后不久再检查一次", "在計劃發售時間後不久再檢查一次", "예정 시각 직후 다시 확인", "النظر مجددًا بعد وقت الإصدار المخطط بقليل", "तय समय के थोड़ी देर बाद फिर देखें"),
    "cal_tell_soon": (
        "Release is close", "Erscheint bald", "Sortie proche", "Sale pronto", "Uscita vicina", "Lançamento próximo", "Komt binnenkort uit", "Zbliża się premiera", "Скоро выход", "Скоро вихід", "Çıkışı yakın",
        "まもなく発売", "即将发售", "即將發售", "곧 출시", "الإصدار قريب", "जल्द आ रहा है"),
    "cal_tell_out": (
        "Is out now", "Ist erschienen", "Vient de sortir", "Ya ha salido", "È uscito", "Já saiu", "Is uit", "Już wyszła", "Игра вышла", "Гра вийшла", "Çıktı", "発売された", "已发售", "已發售", "출시됨", "صدرت", "आ गया"),
    "cal_tell_moved": (
        "Date was moved", "Termin wurde verschoben", "Date déplacée", "Fecha cambiada", "Data spostata", "Data alterada", "Datum verschoven", "Zmieniono datę", "Дата перенесена", "Дату перенесено", "Tarih değişti",
        "日程が変わった", "日期已变更", "日期已變更", "날짜가 바뀜", "تغيّر الموعد", "तारीख़ बदली"),
    "cal_tell_dated": (
        "Date was announced", "Termin wurde genannt", "Date annoncée", "Fecha anunciada", "Data annunciata", "Data anunciada", "Datum bekendgemaakt", "Podano datę", "Названа дата", "Названо дату", "Tarih açıklandı",
        "日程が発表された", "日期已公布", "日期已公布", "날짜가 발표됨", "أُعلن الموعد", "तारीख़ घोषित हुई"),
    "cal_days_before": (
        "Remind me this many days before", "So viele Tage vorher erinnern", "Me le rappeler ce nombre de jours avant", "Recordar tantos días antes", "Ricordamelo tanti giorni prima", "Lembrar tantos dias antes",
        "Zoveel dagen vooraf herinneren", "Przypomnij tyle dni wcześniej", "Напомнить за столько дней", "Нагадати за стільки днів", "Bu kadar gün önce hatırlat", "何日前に知らせるか", "提前多少天提醒", "提前多少天提醒", "며칠 전에 알림", "التذكير قبل هذا العدد من الأيام", "इतने दिन पहले याद दिलाएँ"),
    "cal_days_first": (
        "Extra reminder, days before (0 = none)", "Zusätzliche Erinnerung, Tage vorher (0 = keine)", "Rappel supplémentaire, jours avant (0 = aucun)", "Recordatorio adicional, días antes (0 = ninguno)",
        "Promemoria aggiuntivo, giorni prima (0 = nessuno)", "Lembrete extra, dias antes (0 = nenhum)", "Extra herinnering, dagen vooraf (0 = geen)", "Dodatkowe przypomnienie, dni wcześniej (0 = brak)",
        "Ещё одно напоминание, дней до выхода (0 = нет)", "Ще одне нагадування, днів до виходу (0 = немає)", "Ek hatırlatma, gün önce (0 = yok)", "追加のお知らせ、何日前（0 = なし）", "额外提醒，提前天数（0 = 无）",
        "額外提醒，提前天數（0 = 無）", "추가 알림, 며칠 전 (0 = 없음)", "تذكير إضافي، أيام قبل الإصدار (0 = بلا)", "अतिरिक्त याद, दिन पहले (0 = नहीं)"),
    "cal_from_hour": (
        "Reminders not before (hour)", "Erinnerungen nicht vor (Uhr)", "Pas de rappel avant (heure)", "Recordatorios no antes de las (hora)", "Promemoria non prima delle (ora)", "Lembretes não antes das (hora)",
        "Herinneringen niet voor (uur)", "Przypomnienia nie wcześniej niż (godzina)", "Напоминания не раньше (час)", "Нагадування не раніше (година)", "Hatırlatmalar şu saatten önce olmasın", "お知らせはこの時刻以降（時）",
        "提醒不早于（时）", "提醒不早於（時）", "알림은 이 시각 이후 (시)", "لا تذكير قبل الساعة", "इस घंटे से पहले याद न दिलाएँ"),
    "cal_extras": (
        "Also DLCs, soundtracks and software", "Auch DLCs, Soundtracks und Software", "Aussi les DLC, bandes-son et logiciels", "También DLC, bandas sonoras y software", "Anche DLC, colonne sonore e software", "Também DLCs, trilhas sonoras e software",
        "Ook DLC's, soundtracks en software", "Także DLC, ścieżki dźwiękowe i programy", "Также DLC, саундтреки и программы", "Також DLC, саундтреки та програми", "DLC, film müziği ve yazılımlar da", "DLC、サウンドトラック、ソフトウェアも含める",
        "包括 DLC、原声音乐和软件", "包括 DLC、原聲音樂和軟體", "DLC, 사운드트랙, 소프트웨어도 포함", "أيضًا المحتوى الإضافي والموسيقى والبرامج", "DLC, साउंडट्रैक और सॉफ़्टवेयर भी"),
    "cal_early": (
        "Also Early Access releases", "Auch Early-Access-Starts", "Aussi les sorties en accès anticipé", "También los lanzamientos en acceso anticipado", "Anche le uscite in accesso anticipato", "Também lançamentos em acesso antecipado",
        "Ook early access-releases", "Także premiery we wczesnym dostępie", "Также выход в раннем доступе", "Також вихід у ранньому доступі", "Erken erişim çıkışları da", "早期アクセスの開始も含める", "包括抢先体验发售", "包括搶先體驗發售", "앞서 해보기 출시도 포함", "أيضًا إصدارات الوصول المبكر", "अर्ली एक्सेस रिलीज़ भी"),
    "cal_rough": (
        "Also games with only a month, quarter or year", "Auch Spiele, bei denen nur Monat, Quartal oder Jahr feststeht", "Aussi les jeux dont seuls le mois, le trimestre ou l'année sont connus", "También juegos con solo mes, trimestre o año",
        "Anche i giochi con solo mese, trimestre o anno", "Também jogos só com mês, trimestre ou ano", "Ook games met alleen een maand, kwartaal of jaar", "Także gry, dla których znany jest tylko miesiąc, kwartał lub rok",
        "Также игры, для которых известен только месяц, квартал или год", "Також ігри, для яких відомий лише місяць, квартал або рік", "Yalnızca ayı, çeyreği ya da yılı belli olan oyunlar da", "月・四半期・年だけわかっているゲームも含める", "包括只有月份、季度或年份的游戏", "包括只有月份、季度或年份的遊戲",
        "월, 분기, 연도만 정해진 게임도 포함", "أيضًا الألعاب المعروف شهرها أو ربعها أو سنتها فقط", "वे गेम भी जिनका सिर्फ़ महीना, तिमाही या साल पता है"),
    "cal_undated": (
        "Also games without any date", "Auch Spiele ganz ohne Termin", "Aussi les jeux sans aucune date", "También juegos sin ninguna fecha", "Anche i giochi senza alcuna data", "Também jogos sem data nenhuma", "Ook games zonder datum", "Także gry bez żadnej daty",
        "Также игры совсем без даты", "Також ігри зовсім без дати", "Hiç tarihi olmayan oyunlar da", "日程がまったくないゲームも含める", "包括没有任何日期的游戏", "包括沒有任何日期的遊戲", "날짜가 전혀 없는 게임도 포함", "أيضًا الألعاب بلا أي موعد", "बिना किसी तारीख़ वाले गेम भी"),
    "cal_past_days": (
        "Keep released games listed for (days)", "Erschienene Spiele noch zeigen (Tage)", "Garder les jeux sortis affichés pendant (jours)", "Seguir mostrando los juegos ya publicados (días)", "Mostrare ancora i giochi usciti per (giorni)", "Continuar mostrando jogos lançados por (dias)",
        "Uitgekomen games nog tonen (dagen)", "Pokazuj wydane gry jeszcze przez (dni)", "Показывать вышедшие игры ещё (дней)", "Показувати ігри, що вийшли, ще (днів)", "Çıkan oyunları şu kadar gün daha göster", "発売済みのゲームを表示し続ける日数", "已发售游戏继续显示（天）", "已發售遊戲繼續顯示（天）",
        "출시된 게임을 계속 표시할 기간 (일)", "إبقاء الألعاب الصادرة ظاهرة (أيام)", "आ चुके गेम इतने दिन और दिखाएँ"),
    "cal_view": (
        "The calendar opens as", "Der Kalender öffnet sich als", "Le calendrier s'ouvre en", "El calendario se abre como", "Il calendario si apre come", "O calendário abre como", "De kalender opent als", "Kalendarz otwiera się jako",
        "Календарь открывается как", "Календар відкривається як", "Takvim şöyle açılır", "カレンダーの最初の表示", "日历打开时显示为", "日曆開啟時顯示為", "달력을 열 때 보기", "يفتح التقويم على شكل", "कैलेंडर इस रूप में खुले"),
    "cal_view_month": (
        "Month", "Monat", "Mois", "Mes", "Mese", "Mês", "Maand", "Miesiąc", "Месяц", "Місяць", "Ay", "月", "月", "月", "월", "شهر", "महीना"),
    "cal_view_list": (
        "List", "Liste", "Liste", "Lista", "Elenco", "Lista", "Lijst", "Lista", "Список", "Список", "Liste", "リスト", "列表", "清單", "목록", "قائمة", "सूची"),
    "cal_week": (
        "The week begins on", "Die Woche beginnt am", "La semaine commence le", "La semana empieza el", "La settimana inizia di", "A semana começa na", "De week begint op", "Tydzień zaczyna się w", "Неделя начинается с", "Тиждень починається з", "Hafta şu günle başlar",
        "週の始まり", "每周开始于", "每週開始於", "한 주의 시작", "يبدأ الأسبوع يوم", "सप्ताह की शुरुआत"),
    "cal_week_auto": (
        "As in your system", "Wie im System", "Comme dans le système", "Como en el sistema", "Come nel sistema", "Como no sistema", "Zoals in het systeem", "Jak w systemie", "Как в системе", "Як у системі", "Sistemdeki gibi", "システムと同じ", "与系统相同", "與系統相同", "시스템과 같게", "كما في النظام", "सिस्टम जैसा"),
    "cal_week_monday": (
        "Monday", "Montag", "Lundi", "Lunes", "Lunedì", "Segunda-feira", "Maandag", "Poniedziałek", "Понедельник", "Понеділок", "Pazartesi", "月曜日", "星期一", "星期一", "월요일", "الاثنين", "सोमवार"),
    "cal_week_sunday": (
        "Sunday", "Sonntag", "Dimanche", "Domingo", "Domenica", "Domingo", "Zondag", "Niedziela", "Воскресенье", "Неділя", "Pazar", "日曜日", "星期日", "星期日", "일요일", "الأحد", "रविवार"),
    "cal_look": (
        "Look now", "Jetzt nachschauen", "Vérifier maintenant", "Mirar ahora", "Controlla ora", "Verificar agora", "Nu kijken", "Sprawdź teraz", "Проверить сейчас", "Перевірити зараз", "Şimdi bak", "今すぐ確認", "立即检查", "立即檢查", "지금 확인", "انظر الآن", "अभी देखें"),
    "cal_show": (
        "Open the calendar", "Kalender öffnen", "Ouvrir le calendrier", "Abrir el calendario", "Apri il calendario", "Abrir o calendário", "Kalender openen", "Otwórz kalendarz", "Открыть календарь", "Відкрити календар", "Takvimi aç", "カレンダーを開く", "打开日历", "開啟日曆", "달력 열기", "افتح التقويم", "कैलेंडर खोलें"),
    "cal_export": (
        "Save as calendar file", "Als Kalenderdatei speichern", "Enregistrer en fichier agenda", "Guardar como archivo de calendario", "Salva come file calendario", "Salvar como arquivo de calendário", "Opslaan als agendabestand", "Zapisz jako plik kalendarza",
        "Сохранить как файл календаря", "Зберегти як файл календаря", "Takvim dosyası olarak kaydet", "カレンダーファイルに保存", "保存为日历文件", "儲存為日曆檔案", "달력 파일로 저장", "حفظ كملف تقويم", "कैलेंडर फ़ाइल के रूप में सहेजें"),
    "cal_saved": (
        "{n} dates saved. Open the file with Google Calendar, Outlook or your phone.", "{n} Termine gespeichert. Die Datei lässt sich mit Google Kalender, Outlook oder dem Handy öffnen.", "{n} dates enregistrées. Ouvrez le fichier avec Google Agenda, Outlook ou votre téléphone.",
        "{n} fechas guardadas. Abre el archivo con Google Calendar, Outlook o tu móvil.", "{n} date salvate. Apri il file con Google Calendar, Outlook o il telefono.", "{n} datas salvas. Abra o arquivo com o Google Agenda, o Outlook ou o celular.",
        "{n} datums opgeslagen. Open het bestand met Google Agenda, Outlook of je telefoon.", "Zapisano daty: {n}. Otwórz plik w Kalendarzu Google, Outlooku lub na telefonie.", "Сохранено дат: {n}. Откройте файл в Google Календаре, Outlook или на телефоне.",
        "Збережено дат: {n}. Відкрийте файл у Google Календарі, Outlook або на телефоні.", "{n} tarih kaydedildi. Dosyayı Google Takvim, Outlook ya da telefonunuzla açın.", "{n} 件の日程を保存しました。Google カレンダー、Outlook、スマホで開けます。", "已保存 {n} 个日期。可用 Google 日历、Outlook 或手机打开该文件。",
        "已儲存 {n} 個日期。可用 Google 日曆、Outlook 或手機開啟該檔案。", "날짜 {n}개를 저장했습니다. Google 캘린더, Outlook 또는 휴대폰에서 열 수 있습니다.", "حُفظ {n} من المواعيد. افتح الملف في تقويم Google أو Outlook أو هاتفك.", "{n} तारीख़ें सहेजी गईं। फ़ाइल Google Calendar, Outlook या फ़ोन से खोलें।"),
    "cal_nothing": (
        "No game with an exact day, so there is nothing to save.", "Kein Spiel mit genauem Tag, also gibt es nichts zu speichern.", "Aucun jeu avec un jour exact, donc rien à enregistrer.", "Ningún juego con día exacto, así que no hay nada que guardar.", "Nessun gioco con un giorno esatto, quindi niente da salvare.",
        "Nenhum jogo com dia exato, então não há nada para salvar.", "Geen game met een precieze dag, dus er is niets om op te slaan.", "Żadna gra nie ma dokładnego dnia, więc nie ma czego zapisać.", "Нет игр с точным днём, сохранять нечего.", "Немає ігор із точним днем, зберігати нічого.",
        "Kesin günü olan oyun yok, kaydedilecek bir şey de yok.", "正確な日がわかるゲームがないため、保存するものがありません。", "没有带具体日期的游戏，因此无可保存。", "沒有帶具體日期的遊戲，因此無可儲存。", "정확한 날짜가 있는 게임이 없어 저장할 것이 없습니다.", "لا توجد لعبة بيوم محدد، فلا شيء للحفظ.", "सटीक दिन वाला कोई गेम नहीं, इसलिए सहेजने को कुछ नहीं।"),
    "cal_today": (
        "Today", "Heute", "Aujourd'hui", "Hoy", "Oggi", "Hoje", "Vandaag", "Dzisiaj", "Сегодня", "Сьогодні", "Bugün", "今日", "今天", "今天", "오늘", "اليوم", "आज"),
    "cal_tomorrow": (
        "tomorrow", "morgen", "demain", "mañana", "domani", "amanhã", "morgen", "jutro", "завтра", "завтра", "yarın", "明日", "明天", "明天", "내일", "غدًا", "कल"),
    "cal_in_days": (
        "in {n} days", "in {n} Tagen", "dans {n} jours", "en {n} días", "tra {n} giorni", "em {n} dias", "over {n} dagen", "za {n} dni", "через {n} дн.", "через {n} дн.", "{n} gün sonra", "{n} 日後", "{n} 天后", "{n} 天後", "{n}일 후", "بعد {n} يومًا", "{n} दिन में"),
    "cal_late": (
        "any moment", "jeden Moment", "d'un instant à l'autre", "en cualquier momento", "da un momento all'altro", "a qualquer momento", "elk moment", "lada chwila", "с минуты на минуту", "з хвилини на хвилину", "her an", "まもなく", "随时", "隨時", "곧", "في أي لحظة", "किसी भी पल"),
    "cal_open": (
        "no date yet", "noch kein Termin", "pas encore de date", "aún sin fecha", "ancora nessuna data", "ainda sem data", "nog geen datum", "jeszcze bez daty", "даты пока нет", "дати поки немає", "henüz tarih yok", "日程未定", "日期未定", "日期未定", "날짜 미정", "بلا موعد بعد", "अभी कोई तारीख़ नहीं"),
    "cal_out": (
        "is out", "erschienen", "sorti", "ya disponible", "uscito", "lançado", "uit", "wydana", "вышла", "вийшла", "çıktı", "発売済み", "已发售", "已發售", "출시됨", "صدرت", "आ गया"),
    "cal_muted": (
        "muted", "stumm", "en sourdine", "silenciado", "silenziato", "silenciado", "gedempt", "wyciszona", "без уведомлений", "без сповіщень", "sessiz", "通知オフ", "已静音", "已靜音", "알림 끔", "مكتومة", "म्यूट"),
    "cal_state_early": (
        "Early Access", "Early Access", "Accès anticipé", "Acceso anticipado", "Accesso anticipato", "Acesso antecipado", "Early access", "Wczesny dostęp", "Ранний доступ", "Ранній доступ", "Erken erişim", "早期アクセス", "抢先体验", "搶先體驗", "앞서 해보기", "وصول مبكر", "अर्ली एक्सेस"),
    "cal_col_when": (
        "Release", "Erscheint", "Sortie", "Lanzamiento", "Uscita", "Lançamento", "Release", "Premiera", "Выход", "Вихід", "Çıkış", "発売", "发售", "發售", "출시", "الإصدار", "रिलीज़"),
    "cal_col_days": (
        "Countdown", "Countdown", "Compte à rebours", "Cuenta atrás", "Conto alla rovescia", "Contagem", "Aftellen", "Odliczanie", "Осталось", "Залишилось", "Geri sayım", "あと", "倒计时", "倒數", "남은 기간", "العد التنازلي", "उलटी गिनती"),
    "cal_mute": (
        "No messages about this game", "Zu diesem Spiel nichts mehr melden", "Plus de messages sur ce jeu", "No avisar más sobre este juego", "Nessun avviso per questo gioco", "Não avisar mais sobre este jogo", "Geen meldingen over deze game", "Nie powiadamiaj o tej grze", "Не сообщать об этой игре", "Не сповіщати про цю гру",
        "Bu oyun için haber verme", "このゲームについて通知しない", "不再通知此游戏", "不再通知此遊戲", "이 게임 알림 끄기", "لا رسائل عن هذه اللعبة", "इस गेम की सूचना न दें"),
    "cal_unmute": (
        "Tell me about this game again", "Dieses Spiel wieder melden", "Me prévenir à nouveau pour ce jeu", "Volver a avisar sobre este juego", "Avvisami di nuovo per questo gioco", "Voltar a avisar sobre este jogo", "Deze game weer melden", "Znów powiadamiaj o tej grze", "Снова сообщать об этой игре", "Знову сповіщати про цю гру",
        "Bu oyun için yeniden haber ver", "このゲームを再び通知する", "重新通知此游戏", "重新通知此遊戲", "이 게임 다시 알림", "أخبرني عن هذه اللعبة مجددًا", "इस गेम की सूचना फिर दें"),
    "cal_sometime": (
        "Sometime in {when}: {names}", "Genauer Tag noch offen, {when}: {names}", "Dans le courant de {when} : {names}", "En algún momento de {when}: {names}", "In un momento di {when}: {names}", "Em algum momento de {when}: {names}", "Ergens in {when}: {names}", "Kiedyś w: {when}: {names}",
        "Когда-нибудь, {when}: {names}", "Колись, {when}: {names}", "{when} içinde bir gün: {names}", "{when}のどこか: {names}", "{when}某天：{names}", "{when}某天：{names}", "{when} 중: {names}", "في وقت ما خلال {when}: {names}", "{when} में कभी: {names}"),
    "cal_sum": (
        "{n} still to come, {dated} with an exact day", "{n} kommen noch, {dated} davon mit genauem Tag", "{n} à venir, dont {dated} avec un jour exact", "{n} por salir, {dated} con día exacto", "{n} in arrivo, {dated} con un giorno esatto", "{n} por vir, {dated} com dia exato",
        "{n} nog te komen, {dated} met een precieze dag", "Nadchodzi: {n}, z dokładnym dniem: {dated}", "Ещё выйдут: {n}, с точным днём: {dated}", "Ще вийдуть: {n}, з точним днем: {dated}", "{n} oyun yolda, {dated} tanesinin günü belli", "これから {n} 本、うち日付確定 {dated} 本",
        "还有 {n} 款待发售，其中 {dated} 款有具体日期", "還有 {n} 款待發售，其中 {dated} 款有具體日期", "출시 예정 {n}개, 날짜 확정 {dated}개", "{n} قادمة، منها {dated} بيوم محدد", "{n} आने बाकी, {dated} का दिन तय"),
    "cal_looking": (
        "Asking Steam …", "Steam wird gefragt …", "Interrogation de Steam …", "Preguntando a Steam …", "Interrogazione di Steam …", "Consultando o Steam …", "Steam wordt gevraagd …", "Pytam Steam …", "Запрашиваю Steam …", "Запитую Steam …", "Steam'e soruluyor …", "Steam に確認中 …", "正在询问 Steam …", "正在詢問 Steam …", "Steam에 확인 중 …", "جارٍ سؤال Steam …", "Steam से पूछा जा रहा है …"),
    "cal_never": (
        "Not looked yet.", "Noch nicht nachgeschaut.", "Pas encore vérifié.", "Aún sin comprobar.", "Non ancora controllato.", "Ainda não verificado.", "Nog niet gekeken.", "Jeszcze nie sprawdzano.", "Ещё не проверялось.", "Ще не перевірялося.", "Henüz bakılmadı.", "まだ確認していません。", "尚未检查。", "尚未檢查。", "아직 확인하지 않았습니다.", "لم يُنظر بعد.", "अभी तक नहीं देखा।"),
    "cal_line_today": (
        "{name} comes out today", "{name} erscheint heute", "{name} sort aujourd'hui", "{name} sale hoy", "{name} esce oggi", "{name} sai hoje", "{name} komt vandaag uit", "{name}: premiera dzisiaj", "{name}: выход сегодня", "{name}: вихід сьогодні", "{name} bugün çıkıyor", "{name} は今日発売", "{name} 今天发售", "{name} 今天發售", "{name}: 오늘 출시", "{name}: تصدر اليوم", "{name} आज आ रहा है"),
    "cal_line_tomorrow": (
        "{name} comes out tomorrow", "{name} erscheint morgen", "{name} sort demain", "{name} sale mañana", "{name} esce domani", "{name} sai amanhã", "{name} komt morgen uit", "{name}: premiera jutro", "{name}: выход завтра", "{name}: вихід завтра", "{name} yarın çıkıyor", "{name} は明日発売", "{name} 明天发售", "{name} 明天發售", "{name}: 내일 출시", "{name}: تصدر غدًا", "{name} कल आ रहा है"),
    "cal_line_soon": (
        "{name} comes out in {n} days ({date})", "{name} erscheint in {n} Tagen ({date})", "{name} sort dans {n} jours ({date})", "{name} sale en {n} días ({date})", "{name} esce tra {n} giorni ({date})", "{name} sai em {n} dias ({date})", "{name} komt over {n} dagen uit ({date})", "{name}: premiera za {n} dni ({date})",
        "{name}: выход через {n} дн. ({date})", "{name}: вихід через {n} дн. ({date})", "{name} {n} gün sonra çıkıyor ({date})", "{name} は {n} 日後に発売（{date}）", "{name} 将在 {n} 天后发售（{date}）", "{name} 將在 {n} 天後發售（{date}）", "{name}: {n}일 후 출시 ({date})", "{name}: تصدر بعد {n} يومًا ({date})", "{name} {n} दिन में आ रहा है ({date})"),
    "cal_line_out": (
        "{name} is out!", "{name} ist erschienen!", "{name} est sorti !", "¡{name} ya está disponible!", "{name} è uscito!", "{name} já saiu!", "{name} is uit!", "{name}: już dostępna!", "{name}: игра вышла!", "{name}: гра вийшла!", "{name} çıktı!", "{name} が発売されました！", "{name} 已发售！", "{name} 已發售！", "{name}: 출시됐습니다!", "{name}: صدرت!", "{name} आ गया!"),
    "cal_line_early": (
        "{name} is out in Early Access!", "{name} ist im Early Access gestartet!", "{name} est sorti en accès anticipé !", "¡{name} ya está en acceso anticipado!", "{name} è uscito in accesso anticipato!", "{name} já saiu em acesso antecipado!", "{name} is uit in early access!", "{name}: już we wczesnym dostępie!", "{name}: вышла в раннем доступе!", "{name}: вийшла в ранньому доступі!",
        "{name} erken erişimde çıktı!", "{name} が早期アクセスで始まりました！", "{name} 已开始抢先体验！", "{name} 已開始搶先體驗！", "{name}: 앞서 해보기로 출시됐습니다!", "{name}: صدرت في الوصول المبكر!", "{name} अर्ली एक्सेस में आ गया!"),
    "cal_line_dated": (
        "{name} now has a date: {date}", "{name} hat jetzt einen Termin: {date}", "{name} a maintenant une date : {date}", "{name} ya tiene fecha: {date}", "{name} ora ha una data: {date}", "{name} agora tem data: {date}", "{name} heeft nu een datum: {date}", "{name} ma już datę: {date}", "{name}: названа дата, {date}", "{name}: названо дату, {date}",
        "{name} için tarih belli oldu: {date}", "{name} の日程が決まりました: {date}", "{name} 已有日期：{date}", "{name} 已有日期：{date}", "{name}: 날짜가 정해졌습니다, {date}", "{name}: أصبح لها موعد، {date}", "{name} की तारीख़ तय: {date}"),
    "cal_line_moved": (
        "{name} was moved: {date} (was {before})", "{name} wurde verschoben: {date} (vorher {before})", "{name} a été déplacé : {date} (avant : {before})", "{name} cambia de fecha: {date} (antes {before})", "{name} è stato spostato: {date} (prima {before})", "{name} mudou de data: {date} (antes {before})", "{name} is verschoven: {date} (eerst {before})", "{name}: nowa data {date} (wcześniej {before})",
        "{name}: новая дата {date} (раньше {before})", "{name}: нова дата {date} (раніше {before})", "{name} için tarih değişti: {date} (önce {before})", "{name} の日程変更: {date}（以前は {before}）", "{name} 日期变更：{date}（原为 {before}）", "{name} 日期變更：{date}（原為 {before}）", "{name}: 날짜 변경 {date} (이전 {before})", "{name}: تغيّر الموعد إلى {date} (كان {before})", "{name} की तारीख़ बदली: {date} (पहले {before})"),
    "cal_plain": (
        "News about the release of {n} games on your wishlist", "Neues zum Erscheinen von {n} Spielen deiner Wunschliste", "Du nouveau sur la sortie de {n} jeux de votre liste de souhaits", "Novedades sobre el lanzamiento de {n} juegos de tus deseados", "Novità sull'uscita di {n} giochi della tua lista dei desideri", "Novidades sobre o lançamento de {n} jogos da sua lista de desejos",
        "Nieuws over de release van {n} games op je verlanglijst", "Nowości o premierach gier z twojej listy życzeń: {n}", "Новости о выходе игр из вашего списка желаемого: {n}", "Новини про вихід ігор із вашого списку бажаного: {n}", "İstek listenizdeki {n} oyunun çıkışıyla ilgili haber", "ウィッシュリストの {n} 本の発売に関するお知らせ",
        "愿望单中 {n} 款游戏的发售消息", "願望清單中 {n} 款遊戲的發售消息", "찜 목록 게임 {n}개의 출시 소식", "أخبار عن إصدار {n} من ألعاب قائمة أمنياتك", "आपकी विशलिस्ट के {n} गेम की रिलीज़ की ख़बर"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
