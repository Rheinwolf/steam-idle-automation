"""Texts of the free games at Epic, GOG and Prime Gaming (v5.0.2), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "gw_title": (
        "Free games at other stores", "Gratis-Spiele anderer Läden", "Jeux gratuits d'autres boutiques", "Juegos gratis de otras tiendas",
        "Giochi gratis di altri negozi", "Jogos grátis de outras lojas", "Gratis games bij andere winkels", "Darmowe gry w innych sklepach",
        "Бесплатные игры в других магазинах", "Безкоштовні ігри в інших магазинах", "Diğer mağazalardaki ücretsiz oyunlar", "他ストアの無料ゲーム",
        "其他商店的免费游戏", "其他商店的免費遊戲", "다른 스토어의 무료 게임", "ألعاب مجانية في متاجر أخرى", "दूसरे स्टोर के मुफ़्त गेम"),
    "gw_hint": (
        "Looks at what Epic, GOG and Prime Gaming are giving away and tells you. No sign-in at these stores is needed, and nothing is claimed for you: the button opens the store page, the rest is yours. Prime needs a paid Amazon Prime membership, and Amazon names no end date.",
        "Schaut nach, was Epic, GOG und Prime Gaming gerade verschenken, und sagt es dir. Dafür ist keine Anmeldung bei diesen Läden nötig, und es wird nichts für dich abgeholt: Der Knopf öffnet die Laden-Seite, den Rest machst du. Prime braucht eine bezahlte Amazon-Prime-Mitgliedschaft, und Amazon nennt kein Ablaufdatum.",
        "Regarde ce qu'Epic, GOG et Prime Gaming offrent et vous prévient. Aucune connexion à ces boutiques n'est nécessaire et rien n'est récupéré à votre place : le bouton ouvre la page de la boutique, le reste vous revient. Prime exige un abonnement Amazon Prime payant, et Amazon n'indique pas de date de fin.",
        "Mira qué regalan Epic, GOG y Prime Gaming y te avisa. No hace falta iniciar sesión en esas tiendas y no se reclama nada por ti: el botón abre la página de la tienda, el resto es cosa tuya. Prime requiere una suscripción de pago a Amazon Prime, y Amazon no indica fecha de fin.",
        "Guarda cosa regalano Epic, GOG e Prime Gaming e te lo dice. Non serve accedere a questi negozi e nulla viene riscattato al posto tuo: il pulsante apre la pagina del negozio, il resto tocca a te. Prime richiede un abbonamento Amazon Prime a pagamento, e Amazon non indica una data di fine.",
        "Vê o que a Epic, a GOG e o Prime Gaming estão dando de graça e avisa você. Não é preciso entrar nessas lojas e nada é resgatado por você: o botão abre a página da loja, o resto é com você. O Prime exige uma assinatura paga do Amazon Prime, e a Amazon não informa data de término.",
        "Kijkt wat Epic, GOG en Prime Gaming weggeven en laat het je weten. Aanmelden bij deze winkels is niet nodig en er wordt niets voor je opgehaald: de knop opent de winkelpagina, de rest doe je zelf. Voor Prime is een betaald Amazon Prime-lidmaatschap nodig, en Amazon noemt geen einddatum.",
        "Sprawdza, co rozdają Epic, GOG i Prime Gaming, i daje ci znać. Nie trzeba logować się w tych sklepach i nic nie jest odbierane za ciebie: przycisk otwiera stronę sklepu, reszta należy do ciebie. Prime wymaga płatnego członkostwa Amazon Prime, a Amazon nie podaje daty końca.",
        "Смотрит, что раздают Epic, GOG и Prime Gaming, и сообщает вам. Входить в эти магазины не нужно, и ничего не забирается за вас: кнопка открывает страницу магазина, остальное за вами. Для Prime нужна платная подписка Amazon Prime, а дату окончания Amazon не называет.",
        "Дивиться, що роздають Epic, GOG і Prime Gaming, і повідомляє вас. Входити в ці магазини не потрібно, і нічого не забирається за вас: кнопка відкриває сторінку магазину, решта за вами. Для Prime потрібна платна підписка Amazon Prime, а дату завершення Amazon не називає.",
        "Epic, GOG ve Prime Gaming'in neleri ücretsiz verdiğine bakar ve size haber verir. Bu mağazalarda oturum açmak gerekmez ve sizin yerinize hiçbir şey alınmaz: düğme mağaza sayfasını açar, gerisi sizde. Prime için ücretli Amazon Prime üyeliği gerekir ve Amazon bitiş tarihi belirtmez.",
        "Epic、GOG、Prime Gaming が今配布しているゲームを調べてお知らせします。これらのストアへのサインインは不要で、代わりに受け取ることもありません。ボタンでストアページが開くので、受け取りはご自身で行ってください。Prime には有料の Amazon プライム会員資格が必要で、Amazon は終了日を公表していません。",
        "查看 Epic、GOG 和 Prime Gaming 正在赠送的游戏并通知你。无需登录这些商店，也不会替你领取：按钮会打开商店页面，其余由你完成。Prime 需要付费的 Amazon Prime 会员，而且 Amazon 不公布结束日期。",
        "查看 Epic、GOG 和 Prime Gaming 正在贈送的遊戲並通知你。無需登入這些商店，也不會替你領取：按鈕會開啟商店頁面，其餘由你完成。Prime 需要付費的 Amazon Prime 會員，而且 Amazon 不公布結束日期。",
        "Epic, GOG, Prime Gaming에서 무료로 주는 게임을 확인해 알려 줍니다. 이 스토어들에 로그인할 필요가 없고 대신 받아 주지도 않습니다. 버튼은 스토어 페이지를 열 뿐이며 나머지는 직접 하면 됩니다. Prime은 유료 Amazon Prime 멤버십이 필요하고, Amazon은 종료일을 밝히지 않습니다.",
        "ينظر إلى ما توزعه Epic وGOG وPrime Gaming مجانًا ويخبرك به. لا حاجة إلى تسجيل الدخول في هذه المتاجر، ولا يُستلم شيء نيابة عنك: الزر يفتح صفحة المتجر والباقي عليك. يتطلب Prime اشتراك Amazon Prime مدفوعًا، ولا تذكر Amazon تاريخ انتهاء.",
        "देखता है कि Epic, GOG और Prime Gaming अभी क्या मुफ़्त दे रहे हैं और आपको बताता है। इन स्टोर में साइन इन की ज़रूरत नहीं है और आपकी ओर से कुछ नहीं लिया जाता: बटन स्टोर का पेज खोलता है, बाकी आप करते हैं। Prime के लिए सशुल्क Amazon Prime सदस्यता चाहिए, और Amazon कोई अंतिम तारीख नहीं बताता।"),
    "gw_store_epic": ("Epic Games",) * 17,
    "gw_store_gog": ("GOG",) * 17,
    "gw_store_prime": ("Prime Gaming",) * 17,
    "gw_btn": ("Epic, GOG, Prime ({n})",) * 17,
    "gw_on": (
        "Look for free games at other stores", "Nach Gratis-Spielen anderer Läden schauen", "Chercher les jeux gratuits d'autres boutiques", "Buscar juegos gratis de otras tiendas",
        "Cerca giochi gratis di altri negozi", "Procurar jogos grátis de outras lojas", "Naar gratis games bij andere winkels kijken", "Szukaj darmowych gier w innych sklepach",
        "Искать бесплатные игры в других магазинах", "Шукати безкоштовні ігри в інших магазинах", "Diğer mağazalardaki ücretsiz oyunlara bak", "他ストアの無料ゲームを調べる",
        "查看其他商店的免费游戏", "查看其他商店的免費遊戲", "다른 스토어의 무료 게임 확인", "البحث عن الألعاب المجانية في متاجر أخرى", "दूसरे स्टोर के मुफ़्त गेम देखें"),
    "gw_stores": (
        "Stores", "Läden", "Boutiques", "Tiendas", "Negozi", "Lojas", "Winkels", "Sklepy", "Магазины", "Магазини", "Mağazalar", "ストア", "商店", "商店", "스토어", "المتاجر", "स्टोर"),
    "gw_hours": (
        "Look every (hours)", "Nachschauen alle (Stunden)", "Vérifier toutes les (heures)", "Mirar cada (horas)", "Controlla ogni (ore)", "Verificar a cada (horas)", "Kijken elke (uren)",
        "Sprawdzaj co (godziny)", "Проверять каждые (часов)", "Перевіряти кожні (годин)", "Bakma aralığı (saat)", "確認の間隔（時間）", "查看间隔（小时）", "查看間隔（小時）",
        "확인 간격(시간)", "البحث كل (ساعات)", "हर (घंटे) देखें"),
    "gw_tell": (
        "Tell me about", "Melden bei", "Me prévenir pour", "Avisarme de", "Avvisami per", "Avisar sobre", "Melden bij", "Powiadamiaj o", "Сообщать о", "Повідомляти про", "Bildirilecekler",
        "通知する内容", "通知内容", "通知內容", "알릴 내용", "أخبرني عن", "किसकी सूचना दें"),
    "gw_tell_new": (
        "new free games", "neuen Gratis-Spielen", "nouveaux jeux gratuits", "nuevos juegos gratis", "nuovi giochi gratis", "novos jogos grátis", "nieuwe gratis games", "nowych darmowych grach",
        "новых бесплатных играх", "нові безкоштовні ігри", "yeni ücretsiz oyunlar", "新しい無料ゲーム", "新的免费游戏", "新的免費遊戲", "새 무료 게임", "الألعاب المجانية الجديدة", "नए मुफ़्त गेम"),
    "gw_tell_ending": (
        "offers that end soon", "Angeboten, die bald enden", "offres qui se terminent bientôt", "ofertas que acaban pronto", "offerte in scadenza", "ofertas que terminam em breve", "aanbiedingen die bijna aflopen",
        "ofertach, które wkrótce się kończą", "предложениях, которые скоро закончатся", "пропозиції, що скоро завершаться", "yakında biten teklifler", "まもなく終了する配布", "即将结束的赠送", "即將結束的贈送",
        "곧 끝나는 배포", "العروض التي تنتهي قريبًا", "जल्द खत्म होने वाले ऑफ़र"),
    "gw_tell_next": (
        "announced games", "angekündigten Spielen", "jeux annoncés", "juegos anunciados", "giochi annunciati", "jogos anunciados", "aangekondigde games", "zapowiedzianych grach", "анонсированных играх",
        "анонсовані ігри", "duyurulan oyunlar", "予告されたゲーム", "已预告的游戏", "已預告的遊戲", "예고된 게임", "الألعاب المعلن عنها", "घोषित गेम"),
    "gw_end_hours": (
        "\"Ends soon\" from (hours before the end)", "\"Endet bald\" ab (Stunden vor dem Ende)", "« Bientôt fini » à partir de (heures avant la fin)", "\"Acaba pronto\" desde (horas antes del final)",
        "\"In scadenza\" da (ore prima della fine)", "\"Termina em breve\" a partir de (horas antes do fim)", "\"Loopt bijna af\" vanaf (uren voor het einde)", "\"Wkrótce koniec\" od (godzin przed końcem)",
        "«Скоро закончится» за (часов до конца)", "«Скоро завершиться» за (годин до кінця)", "\"Yakında bitiyor\" sınırı (bitişten önce saat)", "「まもなく終了」とする時間（終了前、時間）",
        "“即将结束”的界限（结束前小时数）", "「即將結束」的界限（結束前小時數）", "\"곧 끝남\" 기준(종료 전 시간)", "\"ينتهي قريبًا\" ابتداءً من (ساعات قبل النهاية)", "\"जल्द खत्म\" कब से (अंत से पहले घंटे)"),
    "gw_extras": (
        "Also show free add-ons (DLC)", "Auch Gratis-Zusätze (DLC) zeigen", "Afficher aussi les extensions gratuites (DLC)", "Mostrar también contenido adicional gratis (DLC)", "Mostra anche i contenuti extra gratis (DLC)",
        "Mostrar também extras grátis (DLC)", "Ook gratis uitbreidingen (DLC) tonen", "Pokazuj też darmowe dodatki (DLC)", "Показывать и бесплатные дополнения (DLC)", "Показувати й безкоштовні доповнення (DLC)",
        "Ücretsiz ek içerikleri de göster (DLC)", "無料の追加コンテンツ（DLC）も表示", "同时显示免费附加内容（DLC）", "同時顯示免費附加內容（DLC）", "무료 추가 콘텐츠(DLC)도 표시", "عرض الإضافات المجانية أيضًا (DLC)", "मुफ़्त ऐड-ऑन (DLC) भी दिखाएँ"),
    "gw_upcoming": (
        "Also show announced games", "Auch angekündigte Spiele zeigen", "Afficher aussi les jeux annoncés", "Mostrar también los juegos anunciados", "Mostra anche i giochi annunciati", "Mostrar também jogos anunciados",
        "Ook aangekondigde games tonen", "Pokazuj też zapowiedziane gry", "Показывать и анонсированные игры", "Показувати й анонсовані ігри", "Duyurulan oyunları da göster", "予告されたゲームも表示", "同时显示已预告的游戏",
        "同時顯示已預告的遊戲", "예고된 게임도 표시", "عرض الألعاب المعلن عنها أيضًا", "घोषित गेम भी दिखाएँ"),
    "gw_on_time": (
        "Look again shortly after an announced game starts", "Kurz nach dem Start eines angekündigten Spiels noch einmal schauen", "Vérifier de nouveau peu après le début d'un jeu annoncé", "Volver a mirar poco después de que empiece un juego anunciado",
        "Ricontrolla poco dopo l'inizio di un gioco annunciato", "Verificar de novo logo após o início de um jogo anunciado", "Kort na de start van een aangekondigde game opnieuw kijken", "Sprawdź ponownie tuż po starcie zapowiedzianej gry",
        "Проверять ещё раз вскоре после начала анонсированной раздачи", "Перевіряти ще раз невдовзі після початку анонсованої роздачі", "Duyurulan oyun başladıktan kısa süre sonra yeniden bak", "予告されたゲームの開始直後にもう一度確認する",
        "预告的游戏开始后不久再次查看", "預告的遊戲開始後不久再次查看", "예고된 게임이 시작된 직후 다시 확인", "البحث مجددًا بعد بدء لعبة معلن عنها بقليل", "घोषित गेम शुरू होने के तुरंत बाद फिर देखें"),
    "gw_prime_days": (
        "Keep Prime games in the list for (days)", "Prime-Spiele in der Liste behalten (Tage)", "Garder les jeux Prime dans la liste (jours)", "Mantener los juegos de Prime en la lista (días)", "Tieni i giochi Prime nell'elenco per (giorni)",
        "Manter jogos do Prime na lista por (dias)", "Prime-games in de lijst houden (dagen)", "Trzymaj gry Prime na liście przez (dni)", "Держать игры Prime в списке (дней)", "Тримати ігри Prime у списку (днів)",
        "Prime oyunlarını listede tut (gün)", "Prime のゲームをリストに残す日数", "Prime 游戏在列表中保留（天）", "Prime 遊戲在清單中保留（天）", "Prime 게임을 목록에 유지(일)", "إبقاء ألعاب Prime في القائمة (أيام)", "Prime गेम सूची में रखें (दिन)"),
    "gw_prime_days_hint": (
        "Amazon only names the day a game begins, never the end. After this many days the game leaves the list; it may still be available.",
        "Amazon nennt nur den Tag, an dem ein Spiel beginnt, nie das Ende. Nach so vielen Tagen verschwindet es aus der Liste; zu haben ist es vielleicht trotzdem noch.",
        "Amazon n'indique que le jour de début d'un jeu, jamais la fin. Après ce nombre de jours, le jeu quitte la liste ; il est peut-être encore disponible.",
        "Amazon solo indica el día en que empieza un juego, nunca el final. Tras estos días el juego sale de la lista; puede que aún esté disponible.",
        "Amazon indica solo il giorno di inizio di un gioco, mai la fine. Dopo questi giorni il gioco esce dall'elenco; potrebbe essere ancora disponibile.",
        "A Amazon só informa o dia em que um jogo começa, nunca o fim. Depois desses dias o jogo sai da lista; talvez ainda esteja disponível.",
        "Amazon noemt alleen de dag waarop een game begint, nooit het einde. Na zoveel dagen verdwijnt de game uit de lijst; misschien is hij dan nog te krijgen.",
        "Amazon podaje tylko dzień rozpoczęcia, nigdy końca. Po tylu dniach gra znika z listy; być może nadal jest dostępna.",
        "Amazon называет только день начала, но не конца. Через столько дней игра исчезает из списка, хотя может быть ещё доступна.",
        "Amazon називає лише день початку, але не кінця. Через стільки днів гра зникає зі списку, хоча може бути ще доступною.",
        "Amazon yalnızca oyunun başladığı günü belirtir, bitişi asla. Bu kadar gün sonra oyun listeden çıkar; yine de hâlâ alınabilir olabilir.",
        "Amazon が公表するのは開始日だけで、終了日はありません。この日数を過ぎるとリストから消えますが、まだ受け取れる場合もあります。",
        "Amazon 只公布游戏开始的日期，从不公布结束日期。超过这个天数后游戏会从列表中消失，但可能仍可领取。",
        "Amazon 只公布遊戲開始的日期，從不公布結束日期。超過這個天數後遊戲會從清單中消失，但可能仍可領取。",
        "Amazon은 게임이 시작되는 날만 알리고 종료일은 알리지 않습니다. 이 기간이 지나면 목록에서 사라지지만 아직 받을 수 있을지도 모릅니다.",
        "لا تذكر Amazon إلا يوم بدء اللعبة ولا تذكر النهاية أبدًا. بعد هذا العدد من الأيام تختفي اللعبة من القائمة، وقد تكون متاحة مع ذلك.",
        "Amazon सिर्फ़ गेम शुरू होने का दिन बताता है, अंत कभी नहीं। इतने दिनों बाद गेम सूची से हट जाता है; हो सकता है वह फिर भी उपलब्ध हो।"),
    "gw_hide_done": (
        "Hide games I already have", "Spiele ausblenden, die ich schon habe", "Masquer les jeux que j'ai déjà", "Ocultar los juegos que ya tengo", "Nascondi i giochi che ho già", "Ocultar jogos que já tenho", "Games verbergen die ik al heb",
        "Ukryj gry, które już mam", "Скрывать игры, которые уже есть", "Приховувати ігри, які вже є", "Zaten sahip olduklarımı gizle", "入手済みのゲームを隠す", "隐藏已领取的游戏", "隱藏已領取的遊戲", "이미 받은 게임 숨기기",
        "إخفاء الألعاب التي أملكها بالفعل", "जो गेम मेरे पास हैं उन्हें छिपाएँ"),
    "gw_show": (
        "Show the list", "Liste zeigen", "Afficher la liste", "Mostrar la lista", "Mostra l'elenco", "Mostrar a lista", "Lijst tonen", "Pokaż listę", "Показать список", "Показати список", "Listeyi göster", "リストを表示",
        "显示列表", "顯示清單", "목록 보기", "عرض القائمة", "सूची दिखाएँ"),
    "gw_look": (
        "Look now", "Jetzt nachschauen", "Vérifier maintenant", "Mirar ahora", "Controlla ora", "Verificar agora", "Nu kijken", "Sprawdź teraz", "Проверить сейчас", "Перевірити зараз", "Şimdi bak", "今すぐ確認",
        "立即查看", "立即查看", "지금 확인", "ابحث الآن", "अभी देखें"),
    "gw_open": (
        "Open store page", "Laden-Seite öffnen", "Ouvrir la page", "Abrir la página", "Apri la pagina", "Abrir a página", "Winkelpagina openen", "Otwórz stronę sklepu", "Открыть страницу", "Відкрити сторінку", "Mağaza sayfasını aç",
        "ストアページを開く", "打开商店页面", "開啟商店頁面", "스토어 페이지 열기", "فتح صفحة المتجر", "स्टोर पेज खोलें"),
    "gw_done": (
        "I have it / undo", "Hab ich / zurück", "Je l'ai / annuler", "Ya lo tengo / deshacer", "Ce l'ho / annulla", "Já tenho / desfazer", "Heb ik / ongedaan", "Mam / cofnij", "Уже есть / отменить", "Уже є / скасувати", "Bende var / geri al",
        "入手済み / 取り消す", "已领取 / 撤销", "已領取 / 復原", "받았음 / 취소", "لديّ / تراجع", "मेरे पास है / वापस"),
    "gw_col_store": (
        "Store", "Laden", "Boutique", "Tienda", "Negozio", "Loja", "Winkel", "Sklep", "Магазин", "Магазин", "Mağaza", "ストア", "商店", "商店", "스토어", "المتجر", "स्टोर"),
    "gw_col_until": (
        "Free until", "Gratis bis", "Gratuit jusqu'au", "Gratis hasta", "Gratis fino al", "Grátis até", "Gratis tot", "Za darmo do", "Бесплатно до", "Безкоштовно до", "Ücretsiz bitiş", "無料期限", "免费截止", "免費截止", "무료 기한",
        "مجاني حتى", "कब तक मुफ़्त"),
    "gw_col_state": (
        "State", "Stand", "État", "Estado", "Stato", "Situação", "Status", "Stan", "Состояние", "Стан", "Durum", "状態", "状态", "狀態", "상태", "الحالة", "स्थिति"),
    "gw_no_end": (
        "end not stated", "Ende nicht genannt", "fin non indiquée", "sin fecha de fin", "fine non indicata", "fim não informado", "einde niet genoemd", "koniec nie podany", "конец не указан", "кінець не вказано", "bitiş belirtilmemiş",
        "終了日の記載なし", "未注明结束日期", "未註明結束日期", "종료일 없음", "النهاية غير مذكورة", "अंत नहीं बताया"),
    "gw_from": (
        "from {date}", "ab {date}", "à partir du {date}", "desde {date}", "dal {date}", "a partir de {date}", "vanaf {date}", "od {date}", "с {date}", "з {date}", "{date} itibarıyla", "{date} から", "{date} 起", "{date} 起", "{date}부터",
        "من {date}", "{date} से"),
    "gw_state_now": (
        "free now", "jetzt gratis", "gratuit", "gratis ahora", "gratis ora", "grátis agora", "nu gratis", "teraz za darmo", "бесплатно", "безкоштовно", "şimdi ücretsiz", "無料配布中", "现在免费", "現在免費", "지금 무료",
        "مجاني الآن", "अभी मुफ़्त"),
    "gw_state_ending": (
        "ends soon", "endet bald", "bientôt fini", "acaba pronto", "in scadenza", "termina em breve", "loopt bijna af", "wkrótce koniec", "скоро закончится", "скоро завершиться", "yakında bitiyor", "まもなく終了", "即将结束", "即將結束",
        "곧 끝남", "ينتهي قريبًا", "जल्द खत्म"),
    "gw_state_soon": (
        "announced", "angekündigt", "annoncé", "anunciado", "annunciato", "anunciado", "aangekondigd", "zapowiedziane", "анонсировано", "анонсовано", "duyuruldu", "予告", "已预告", "已預告", "예고됨", "معلن عنه", "घोषित"),
    "gw_state_done": (
        "got it", "hab ich", "je l'ai", "ya lo tengo", "ce l'ho", "já tenho", "heb ik", "mam", "уже есть", "уже є", "bende var", "入手済み", "已领取", "已領取", "받았음", "لديّ", "मेरे पास है"),
    "gw_line_new": (
        "{name}: free until {date}", "{name}: gratis bis {date}", "{name} : gratuit jusqu'au {date}", "{name}: gratis hasta {date}", "{name}: gratis fino al {date}", "{name}: grátis até {date}", "{name}: gratis tot {date}",
        "{name}: za darmo do {date}", "{name}: бесплатно до {date}", "{name}: безкоштовно до {date}", "{name}: {date} tarihine kadar ücretsiz", "{name}：{date} まで無料", "{name}：免费至 {date}", "{name}：免費至 {date}", "{name}: {date}까지 무료",
        "{name}: مجاني حتى {date}", "{name}: {date} तक मुफ़्त"),
    "gw_line_open": (
        "{name}: free, end not stated", "{name}: gratis, Ende nicht genannt", "{name} : gratuit, fin non indiquée", "{name}: gratis, sin fecha de fin", "{name}: gratis, fine non indicata", "{name}: grátis, fim não informado",
        "{name}: gratis, einde niet genoemd", "{name}: za darmo, koniec nie podany", "{name}: бесплатно, конец не указан", "{name}: безкоштовно, кінець не вказано", "{name}: ücretsiz, bitiş belirtilmemiş", "{name}：無料、終了日の記載なし",
        "{name}：免费，未注明结束日期", "{name}：免費，未註明結束日期", "{name}: 무료, 종료일 없음", "{name}: مجاني، النهاية غير مذكورة", "{name}: मुफ़्त, अंत नहीं बताया"),
    "gw_line_ending": (
        "{name}: ends soon, free only until {date}", "{name}: endet bald, nur noch gratis bis {date}", "{name} : bientôt fini, gratuit seulement jusqu'au {date}", "{name}: acaba pronto, gratis solo hasta {date}",
        "{name}: in scadenza, gratis solo fino al {date}", "{name}: termina em breve, grátis só até {date}", "{name}: loopt bijna af, alleen nog gratis tot {date}", "{name}: wkrótce koniec, za darmo tylko do {date}",
        "{name}: скоро закончится, бесплатно только до {date}", "{name}: скоро завершиться, безкоштовно лише до {date}", "{name}: yakında bitiyor, yalnızca {date} tarihine kadar ücretsiz", "{name}：まもなく終了、無料は {date} まで",
        "{name}：即将结束，仅免费至 {date}", "{name}：即將結束，僅免費至 {date}", "{name}: 곧 끝남, {date}까지만 무료", "{name}: ينتهي قريبًا، مجاني حتى {date} فقط", "{name}: जल्द खत्म, सिर्फ़ {date} तक मुफ़्त"),
    "gw_line_next": (
        "{name}: free from {date}", "{name}: gratis ab {date}", "{name} : gratuit à partir du {date}", "{name}: gratis desde {date}", "{name}: gratis dal {date}", "{name}: grátis a partir de {date}", "{name}: gratis vanaf {date}",
        "{name}: za darmo od {date}", "{name}: бесплатно с {date}", "{name}: безкоштовно з {date}", "{name}: {date} itibarıyla ücretsiz", "{name}：{date} から無料", "{name}：{date} 起免费", "{name}：{date} 起免費", "{name}: {date}부터 무료",
        "{name}: مجاني من {date}", "{name}: {date} से मुफ़्त"),
    "gw_more": (
        "and {n} more", "und {n} weitere", "et {n} autres", "y {n} más", "e altri {n}", "e mais {n}", "en nog {n}", "i jeszcze {n}", "и ещё {n}", "і ще {n}", "ve {n} tane daha", "ほか {n} 本", "以及另外 {n} 款", "以及另外 {n} 款",
        "외 {n}개", "و{n} أخرى", "और {n} और"),
    "gw_plain": (
        "News about free games: {n}", "Neues zu Gratis-Spielen: {n}", "Nouvelles sur les jeux gratuits : {n}", "Novedades de juegos gratis: {n}", "Novità sui giochi gratis: {n}", "Novidades sobre jogos grátis: {n}", "Nieuws over gratis games: {n}",
        "Nowości o darmowych grach: {n}", "Новости о бесплатных играх: {n}", "Новини про безкоштовні ігри: {n}", "Ücretsiz oyun haberleri: {n}", "無料ゲームのお知らせ: {n} 件", "免费游戏消息：{n} 条", "免費遊戲消息：{n} 則",
        "무료 게임 소식: {n}건", "أخبار الألعاب المجانية: {n}", "मुफ़्त गेम की खबरें: {n}"),
    "gw_sum": (
        "{n} free now, {soon} announced", "{n} jetzt gratis, {soon} angekündigt", "{n} gratuits, {soon} annoncés", "{n} gratis ahora, {soon} anunciados", "{n} gratis ora, {soon} annunciati", "{n} grátis agora, {soon} anunciados",
        "{n} nu gratis, {soon} aangekondigd", "{n} teraz za darmo, {soon} zapowiedzianych", "сейчас бесплатно: {n}, анонсировано: {soon}", "зараз безкоштовно: {n}, анонсовано: {soon}", "{n} şimdi ücretsiz, {soon} duyuruldu",
        "無料配布中 {n} 本、予告 {soon} 本", "现在免费 {n} 款，已预告 {soon} 款", "現在免費 {n} 款，已預告 {soon} 款", "지금 무료 {n}개, 예고 {soon}개", "{n} مجانية الآن، {soon} معلن عنها", "{n} अभी मुफ़्त, {soon} घोषित"),
    "gw_checked": (
        "Last looked: {date}", "Zuletzt nachgeschaut: {date}", "Dernière vérification : {date}", "Última consulta: {date}", "Ultimo controllo: {date}", "Última verificação: {date}", "Laatst gekeken: {date}", "Ostatnio sprawdzono: {date}",
        "Последняя проверка: {date}", "Остання перевірка: {date}", "Son bakış: {date}", "最終確認: {date}", "上次查看：{date}", "上次查看：{date}", "마지막 확인: {date}", "آخر بحث: {date}", "पिछली बार देखा: {date}"),
    "gw_never": (
        "Not looked yet", "Noch nicht nachgeschaut", "Pas encore vérifié", "Aún sin mirar", "Non ancora controllato", "Ainda não verificado", "Nog niet gekeken", "Jeszcze nie sprawdzono", "Ещё не проверялось", "Ще не перевірялося",
        "Henüz bakılmadı", "まだ確認していません", "尚未查看", "尚未查看", "아직 확인하지 않음", "لم يُبحث بعد", "अभी तक नहीं देखा"),
    "gw_looking": (
        "Looking …", "Schaue nach …", "Vérification …", "Mirando …", "Controllo …", "Verificando …", "Kijken …", "Sprawdzam …", "Проверяю …", "Перевіряю …", "Bakılıyor …", "確認中 …", "正在查看 …", "正在查看 …", "확인 중 …", "جارٍ البحث …", "देख रहा है …"),
    "gw_pick": (
        "Choose a game first", "Bitte erst ein Spiel auswählen", "Choisissez d'abord un jeu", "Elige primero un juego", "Scegli prima un gioco", "Escolha um jogo primeiro", "Kies eerst een game", "Najpierw wybierz grę", "Сначала выберите игру",
        "Спочатку виберіть гру", "Önce bir oyun seçin", "先にゲームを選んでください", "请先选择游戏", "請先選擇遊戲", "먼저 게임을 선택하세요", "اختر لعبة أولًا", "पहले एक गेम चुनें"),
    "gw_err_net": (
        "{store}: not reachable, trying again later", "{store}: nicht erreichbar, neuer Versuch folgt", "{store} : injoignable, nouvel essai plus tard", "{store}: no disponible, se intentará más tarde", "{store}: non raggiungibile, si riprova più tardi",
        "{store}: inacessível, nova tentativa mais tarde", "{store}: niet bereikbaar, later opnieuw", "{store}: brak połączenia, spróbuję później", "{store}: недоступен, попробую позже", "{store}: недоступний, спробую пізніше",
        "{store}: ulaşılamıyor, sonra yeniden denenecek", "{store}: 接続できません。後で再試行します", "{store}：无法连接，稍后重试", "{store}：無法連線，稍後重試", "{store}: 연결할 수 없음, 나중에 다시 시도",
        "{store}: يتعذر الوصول، ستُعاد المحاولة لاحقًا", "{store}: पहुँच नहीं, बाद में फिर कोशिश होगी"),
    "gw_err_busy": (
        "{store}: gives no answer at the moment, trying again later", "{store}: gibt gerade keine Auskunft, neuer Versuch folgt", "{store} : ne répond pas pour le moment, nouvel essai plus tard", "{store}: ahora no da respuesta, se intentará más tarde",
        "{store}: al momento non risponde, si riprova più tardi", "{store}: não responde no momento, nova tentativa mais tarde", "{store}: geeft nu geen antwoord, later opnieuw", "{store}: chwilowo nie odpowiada, spróbuję później",
        "{store}: сейчас не отвечает, попробую позже", "{store}: зараз не відповідає, спробую пізніше", "{store}: şu anda yanıt vermiyor, sonra yeniden denenecek", "{store}: 現在応答がありません。後で再試行します", "{store}：暂时没有答复，稍后重试",
        "{store}：暫時沒有回應，稍後重試", "{store}: 지금은 응답이 없음, 나중에 다시 시도", "{store}: لا يجيب حاليًا، ستُعاد المحاولة لاحقًا", "{store}: अभी जवाब नहीं दे रहा, बाद में फिर कोशिश होगी"),
    "gw_err_changed": (
        "{store}: the page looks different now, this version cannot read it", "{store}: Die Seite sieht jetzt anders aus, diese Version kann sie nicht lesen", "{store} : la page a changé, cette version ne peut pas la lire",
        "{store}: la página ha cambiado y esta versión no puede leerla", "{store}: la pagina è cambiata, questa versione non riesce a leggerla", "{store}: a página mudou e esta versão não consegue lê-la",
        "{store}: de pagina is veranderd, deze versie kan hem niet lezen", "{store}: strona się zmieniła, ta wersja nie potrafi jej odczytać", "{store}: страница изменилась, эта версия не может её прочитать",
        "{store}: сторінка змінилася, ця версія не може її прочитати", "{store}: sayfa değişmiş, bu sürüm okuyamıyor", "{store}: ページが変わったため、このバージョンでは読み取れません", "{store}：页面已改变，此版本无法读取",
        "{store}：頁面已改變，此版本無法讀取", "{store}: 페이지가 바뀌어 이 버전에서는 읽을 수 없음", "{store}: تغيّرت الصفحة ولا يستطيع هذا الإصدار قراءتها", "{store}: पेज बदल गया है, यह संस्करण उसे नहीं पढ़ सकता"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
