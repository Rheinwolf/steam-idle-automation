"""Texts about the Steam check (v3.3.7), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "sc_title": (
        "Steam check", "Steam-Check", "Contrôle de Steam", "Revisión de Steam", "Controllo di Steam", "Verificação do Steam", "Steam-check", "Kontrola Steam", "Проверка Steam", "Перевірка Steam", "Steam kontrolü", "Steam チェック",
        "Steam 检查", "Steam 檢查", "Steam 점검", "فحص Steam", "Steam जाँच"),
    "sc_hint": (
        "Steam sometimes rebuilds its pages without a word, and then something in this program stays empty. The check asks Steam every question the program ever asks and tells you which answer has changed. It only reads: nothing is bought, sold or claimed.",
        "Steam baut seine Seiten manchmal um, ohne etwas zu sagen, und dann bleibt in diesem Programm etwas leer. Der Check stellt Steam jede Frage, die das Programm sonst auch stellt, und sagt dir, welche Antwort anders geworden ist. Er liest nur: Es wird nichts gekauft, verkauft oder abgeholt.",
        "Steam modifie parfois ses pages sans rien dire, et quelque chose reste alors vide dans ce programme. Le contrôle pose à Steam toutes les questions que le programme pose d'habitude et vous dit quelle réponse a changé. Il ne fait que lire : rien n'est acheté, vendu ni récupéré.",
        "A veces Steam cambia sus páginas sin avisar y entonces algo de este programa se queda vacío. La revisión le hace a Steam todas las preguntas que el programa hace normalmente y te dice qué respuesta ha cambiado. Solo lee: no compra, vende ni reclama nada.",
        "A volte Steam cambia le sue pagine senza avvisare e allora qualcosa in questo programma resta vuoto. Il controllo fa a Steam tutte le domande che il programma fa di solito e ti dice quale risposta è cambiata. Legge soltanto: non compra, vende o riscatta nulla.",
        "Às vezes o Steam muda suas páginas sem avisar e então algo neste programa fica vazio. A verificação faz ao Steam todas as perguntas que o programa costuma fazer e diz qual resposta mudou. Ela só lê: nada é comprado, vendido ou resgatado.",
        "Steam verbouwt zijn pagina's soms zonder iets te zeggen, en dan blijft er in dit programma iets leeg. De check stelt Steam elke vraag die het programma ook stelt en vertelt je welk antwoord anders is geworden. Hij leest alleen: er wordt niets gekocht, verkocht of opgehaald.",
        "Steam czasem przebudowuje swoje strony bez słowa i wtedy coś w tym programie zostaje puste. Kontrola zadaje Steam każde pytanie, które zadaje program, i mówi, która odpowiedź się zmieniła. Tylko czyta: niczego nie kupuje, nie sprzedaje ani nie odbiera.",
        "Иногда Steam молча перестраивает свои страницы, и тогда что-то в программе остаётся пустым. Проверка задаёт Steam все вопросы, которые обычно задаёт программа, и сообщает, какой ответ изменился. Она только читает: ничего не покупает, не продаёт и не забирает.",
        "Іноді Steam мовчки перебудовує свої сторінки, і тоді щось у програмі лишається порожнім. Перевірка ставить Steam усі запитання, які зазвичай ставить програма, і каже, яка відповідь змінилася. Вона лише читає: нічого не купує, не продає і не забирає.",
        "Steam bazen haber vermeden sayfalarını değiştirir ve o zaman bu programda bir şey boş kalır. Kontrol, programın Steam'e sorduğu her soruyu sorar ve hangi yanıtın değiştiğini söyler. Yalnızca okur: hiçbir şey satın almaz, satmaz veya talep etmez.",
        "Steam は何も言わずにページを作り替えることがあり、そうなるとこのプログラムのどこかが空のままになります。このチェックは、プログラムが普段 Steam に尋ねる質問をすべて尋ね、どの答えが変わったかを知らせます。読むだけで、購入・販売・受け取りは一切しません。",
        "Steam 有时会不声不响地改版页面，于是本程序的某处就会一直空着。此检查会把程序平时向 Steam 提的所有问题都问一遍，并告诉您哪个回答变了。它只读取：不购买、不出售、不领取任何东西。",
        "Steam 有時會不聲不響地改版頁面，於是本程式的某處就會一直空著。此檢查會把程式平時向 Steam 提出的所有問題都問一遍，並告訴您哪個回答變了。它只讀取：不購買、不出售、不領取任何東西。",
        "Steam은 가끔 아무 말 없이 페이지를 바꾸고, 그러면 이 프로그램 어딘가가 비어 있게 됩니다. 이 점검은 프로그램이 평소 Steam에 묻는 모든 질문을 해 보고 어떤 답이 달라졌는지 알려 줍니다. 읽기만 합니다. 아무것도 사거나 팔거나 받지 않습니다.",
        "يغيّر Steam صفحاته أحيانًا دون أن يقول شيئًا، فيبقى شيء ما في هذا البرنامج فارغًا. يطرح الفحص على Steam كل الأسئلة التي يطرحها البرنامج عادة ويخبرك أي إجابة تغيّرت. إنه يقرأ فقط: لا يشتري ولا يبيع ولا يستلم شيئًا.",
        "Steam कभी-कभी बिना बताए अपने पेज बदल देता है और तब इस प्रोग्राम में कुछ खाली रह जाता है। यह जाँच Steam से वे सभी सवाल पूछती है जो प्रोग्राम आम तौर पर पूछता है, और बताती है कि कौन सा जवाब बदल गया है। यह केवल पढ़ती है: न कुछ खरीदती है, न बेचती है, न लेती है।"),
    "sc_open": (
        "Steam check …", "Steam-Check …", "Contrôle de Steam …", "Revisión de Steam …", "Controllo di Steam …", "Verificação do Steam …", "Steam-check …", "Kontrola Steam …", "Проверка Steam …", "Перевірка Steam …", "Steam kontrolü …", "Steam チェック …",
        "Steam 检查…", "Steam 檢查…", "Steam 점검 …", "فحص Steam …", "Steam जाँच …"),
    "sc_look": (
        "Check now", "Jetzt prüfen", "Vérifier maintenant", "Comprobar ahora", "Controlla ora", "Verificar agora", "Nu controleren", "Sprawdź teraz", "Проверить сейчас", "Перевірити зараз", "Şimdi kontrol et", "今すぐチェック",
        "立即检查", "立即檢查", "지금 점검", "افحص الآن", "अभी जाँचें"),
    "sc_one": (
        "Ask the selected ones again", "Markierte noch einmal fragen", "Redemander la sélection", "Volver a preguntar lo seleccionado", "Richiedi di nuovo i selezionati", "Perguntar de novo os selecionados", "Selectie opnieuw vragen", "Zapytaj ponownie o zaznaczone", "Спросить выбранное ещё раз", "Запитати вибране ще раз",
        "Seçilenleri yeniden sor", "選んだものをもう一度尋ねる", "重新询问所选项", "重新詢問所選項", "선택한 것만 다시 묻기", "اسأل المحدد مرة أخرى", "चुने हुए फिर से पूछें"),
    "sc_copy": (
        "Copy report", "Bericht kopieren", "Copier le rapport", "Copiar informe", "Copia rapporto", "Copiar relatório", "Rapport kopiëren", "Kopiuj raport", "Копировать отчёт", "Копіювати звіт", "Raporu kopyala", "レポートをコピー",
        "复制报告", "複製報告", "보고서 복사", "انسخ التقرير", "रिपोर्ट कॉपी करें"),
    "sc_running": (
        "Steam is being asked …", "Steam wird gefragt …", "Steam est interrogé …", "Preguntando a Steam …", "Sto chiedendo a Steam …", "Perguntando ao Steam …", "Steam wordt gevraagd …", "Pytam Steam …", "Спрашиваю Steam …", "Запитую Steam …", "Steam'e soruluyor …", "Steam に尋ねています …",
        "正在询问 Steam…", "正在詢問 Steam…", "Steam에 묻는 중 …", "جارٍ سؤال Steam …", "Steam से पूछा जा रहा है …"),
    "sc_step": (
        "Question {n} of {of}: {name}", "Frage {n} von {of}: {name}", "Question {n} sur {of} : {name}", "Pregunta {n} de {of}: {name}", "Domanda {n} di {of}: {name}", "Pergunta {n} de {of}: {name}", "Vraag {n} van {of}: {name}", "Pytanie {n} z {of}: {name}", "Вопрос {n} из {of}: {name}", "Запитання {n} з {of}: {name}",
        "Soru {n} / {of}: {name}", "質問 {n} / {of}: {name}", "第 {n} 个问题，共 {of} 个：{name}", "第 {n} 個問題，共 {of} 個：{name}", "질문 {n}/{of}: {name}", "السؤال {n} من {of}: {name}", "सवाल {n} / {of}: {name}"),
    "sc_none": (
        "No question is selected in the settings.", "In den Einstellungen ist keine Frage ausgewählt.", "Aucune question n'est choisie dans les réglages.", "No hay ninguna pregunta elegida en los ajustes.", "Nelle impostazioni non è scelta nessuna domanda.", "Nenhuma pergunta está escolhida nas configurações.",
        "In de instellingen is geen vraag gekozen.", "W ustawieniach nie wybrano żadnego pytania.", "В настройках не выбран ни один вопрос.", "У налаштуваннях не вибрано жодного запитання.", "Ayarlarda hiçbir soru seçilmemiş.", "設定で質問が 1 つも選ばれていません。",
        "设置中没有选择任何问题。", "設定中沒有選擇任何問題。", "설정에서 선택한 질문이 없습니다.", "لم يُحدَّد أي سؤال في الإعدادات.", "सेटिंग्स में कोई सवाल नहीं चुना गया है।"),
    "sc_sum_good": (
        "{good} of {n} answers are as expected", "{good} von {n} Antworten sind wie erwartet", "{good} réponses sur {n} sont conformes", "{good} de {n} respuestas son las esperadas", "{good} risposte su {n} sono come previsto", "{good} de {n} respostas estão como esperado", "{good} van {n} antwoorden zijn zoals verwacht",
        "Odpowiedzi zgodne z oczekiwaniami: {good} z {n}", "Ответов как ожидалось: {good} из {n}", "Відповідей як очікувалося: {good} з {n}", "{n} yanıttan {good} tanesi beklendiği gibi", "{n} 件中 {good} 件の答えが想定どおり", "{n} 个回答中有 {good} 个符合预期", "{n} 個回答中有 {good} 個符合預期", "답 {n}개 중 {good}개가 예상대로",
        "{good} من {n} إجابات كما هو متوقع", "{n} में से {good} जवाब उम्मीद के मुताबिक"),
    "sc_sum_changed": (
        "different: {n}", "anders geworden: {n}", "différentes : {n}", "distintas: {n}", "diverse: {n}", "diferentes: {n}", "anders geworden: {n}", "inne niż dotąd: {n}", "изменились: {n}", "змінилися: {n}", "değişen: {n}", "変わったもの: {n}", "已改变：{n}", "已改變：{n}", "달라짐: {n}", "مختلفة: {n}", "बदले हुए: {n}"),
    "sc_sum_trouble": (
        "without a usable answer: {n}", "ohne brauchbare Antwort: {n}", "sans réponse utilisable : {n}", "sin respuesta útil: {n}", "senza risposta utile: {n}", "sem resposta útil: {n}", "zonder bruikbaar antwoord: {n}", "bez przydatnej odpowiedzi: {n}", "без пригодного ответа: {n}", "без придатної відповіді: {n}",
        "işe yarar yanıtı olmayan: {n}", "使える答えなし: {n}", "没有可用回答：{n}", "沒有可用回答：{n}", "쓸 만한 답 없음: {n}", "بلا إجابة مفيدة: {n}", "काम का जवाब नहीं: {n}"),
    "sc_sum_skipped": (
        "not asked: {n}", "nicht gefragt: {n}", "non posées : {n}", "sin preguntar: {n}", "non chieste: {n}", "não perguntadas: {n}", "niet gevraagd: {n}", "niezadane: {n}", "не заданы: {n}", "не поставлено: {n}", "sorulmayan: {n}", "未確認: {n}", "未询问：{n}", "未詢問：{n}", "묻지 않음: {n}", "لم تُسأل: {n}", "नहीं पूछे गए: {n}"),
    "sc_col_what": (
        "What is asked", "Was gefragt wird", "Ce qui est demandé", "Qué se pregunta", "Cosa si chiede", "O que é perguntado", "Wat er gevraagd wordt", "O co pytamy", "Что спрашивается", "Що запитується", "Ne soruluyor", "尋ねること", "询问内容", "詢問內容", "묻는 것", "ما يُسأل عنه", "क्या पूछा जाता है"),
    "sc_col_uses": (
        "What needs it", "Wer das braucht", "Ce qui en dépend", "Qué lo necesita", "Cosa ne ha bisogno", "O que precisa disso", "Wat het nodig heeft", "Co tego potrzebuje", "Для чего нужно", "Для чого потрібно", "Neye gerekli", "使う機能", "哪些功能需要", "哪些功能需要", "필요한 기능", "ما الذي يحتاجه", "किसे इसकी ज़रूरत है"),
    "sc_col_good": (
        "Last fine", "Zuletzt in Ordnung", "Dernier succès", "Última vez bien", "Ultima volta a posto", "Última vez certo", "Laatst in orde", "Ostatnio w porządku", "Последний раз в порядке", "Востаннє гаразд", "Son sorunsuz", "最後に正常", "上次正常", "上次正常", "마지막 정상", "آخر مرة سليمة", "पिछली बार ठीक"),
    "sc_slow_tag": (
        "slow", "langsam", "lent", "lento", "lento", "lento", "traag", "wolno", "медленно", "повільно", "yavaş", "遅い", "较慢", "較慢", "느림", "بطيء", "धीमा"),
    "sc_g_public": (
        "Open to everybody", "Für jeden offen", "Ouvert à tous", "Abierto a todos", "Aperto a tutti", "Aberto a todos", "Voor iedereen open", "Dostępne dla każdego", "Открыто для всех", "Відкрито для всіх", "Herkese açık", "誰でも見られるもの", "对所有人开放", "對所有人開放", "누구나 볼 수 있음", "متاح للجميع", "सबके लिए खुला"),
    "sc_g_key": (
        "With your Web API key", "Mit deinem Web-API-Key", "Avec votre clé Web API", "Con tu clave Web API", "Con la tua chiave Web API", "Com sua chave Web API", "Met je Web API-sleutel", "Z twoim kluczem Web API", "С вашим ключом Web API", "З вашим ключем Web API", "Web API anahtarınızla", "あなたの Web API キーで",
        "使用您的 Web API 密钥", "使用您的 Web API 金鑰", "내 Web API 키로", "بمفتاح Web API الخاص بك", "आपकी Web API कुंजी से"),
    "sc_g_login": (
        "With your login at Steam's website", "Mit deiner Anmeldung auf Steams Website", "Avec votre connexion au site de Steam", "Con tu sesión en la web de Steam", "Con il tuo accesso al sito di Steam", "Com seu login no site do Steam", "Met je aanmelding op de Steam-website", "Z twoim logowaniem na stronie Steam", "С вашим входом на сайт Steam",
        "З вашим входом на сайт Steam", "Steam web sitesindeki oturumunuzla", "Steam サイトへのログインで", "使用您在 Steam 网站的登录", "使用您在 Steam 網站的登入", "Steam 웹사이트 로그인으로", "بتسجيل دخولك في موقع Steam", "Steam वेबसाइट पर आपके लॉगिन से"),
    # -- what is asked -------------------------------------------------------------------------------
    "sc_p_price": (
        "Prices in the shop", "Preise im Shop", "Prix de la boutique", "Precios de la tienda", "Prezzi del negozio", "Preços da loja", "Prijzen in de winkel", "Ceny w sklepie", "Цены в магазине", "Ціни в крамниці", "Mağaza fiyatları", "ストアの価格", "商店价格", "商店價格", "상점 가격", "أسعار المتجر", "स्टोर की कीमतें"),
    "sc_p_dlcs": (
        "DLCs of a game", "DLCs eines Spiels", "DLC d'un jeu", "DLC de un juego", "DLC di un gioco", "DLCs de um jogo", "DLC's van een game", "DLC do gry", "DLC игры", "DLC гри", "Bir oyunun DLC'leri", "ゲームの DLC", "游戏的 DLC", "遊戲的 DLC", "게임의 DLC", "إضافات لعبة", "किसी गेम के DLC"),
    "sc_p_details": (
        "Details of one game", "Angaben zu einem Spiel", "Détails d'un jeu", "Datos de un juego", "Dettagli di un gioco", "Detalhes de um jogo", "Gegevens van een spel", "Szczegóły gry", "Сведения об игре", "Відомості про гру", "Bir oyunun ayrıntıları", "ゲームの詳細", "游戏详情", "遊戲詳情", "게임 세부 정보", "تفاصيل لعبة", "एक गेम का विवरण"),
    "sc_p_page": (
        "Shop page of a game", "Shopseite eines Spiels", "Page boutique d'un jeu", "Página de tienda de un juego", "Pagina del negozio di un gioco", "Página da loja de um jogo", "Winkelpagina van een spel", "Strona gry w sklepie", "Страница игры в магазине", "Сторінка гри в крамниці", "Bir oyunun mağaza sayfası", "ゲームのストアページ",
        "游戏商店页面", "遊戲商店頁面", "게임 상점 페이지", "صفحة لعبة في المتجر", "गेम का स्टोर पेज"),
    "sc_p_search": (
        "Search for free games", "Suche nach Gratis-Spielen", "Recherche de jeux gratuits", "Búsqueda de juegos gratis", "Ricerca di giochi gratuiti", "Busca de jogos grátis", "Zoeken naar gratis spellen", "Wyszukiwanie darmowych gier", "Поиск бесплатных игр", "Пошук безкоштовних ігор", "Ücretsiz oyun araması", "無料ゲームの検索",
        "免费游戏搜索", "免費遊戲搜尋", "무료 게임 검색", "البحث عن ألعاب مجانية", "मुफ़्त गेम की खोज"),
    "sc_p_tags": (
        "Names of the tags", "Namen der Schlagwörter", "Noms des tags", "Nombres de las etiquetas", "Nomi delle etichette", "Nomes das tags", "Namen van de labels", "Nazwy znaczników", "Названия меток", "Назви міток", "Etiket adları", "タグの名前", "标签名称", "標籤名稱", "태그 이름", "أسماء الوسوم", "टैग के नाम"),
    "sc_p_rare": (
        "How rare achievements are", "Wie selten Achievements sind", "Rareté des succès", "Rareza de los logros", "Rarità degli achievement", "Raridade das conquistas", "Hoe zeldzaam prestaties zijn", "Rzadkość osiągnięć", "Редкость достижений", "Рідкість досягнень", "Başarımların nadirliği", "実績のレア度",
        "成就稀有度", "成就稀有度", "도전 과제 희귀도", "ندرة الإنجازات", "उपलब्धियाँ कितनी दुर्लभ हैं"),
    "sc_p_sets": (
        "Achievement list with its sets", "Achievement-Liste mit Sets", "Liste des succès et ses ensembles", "Lista de logros con sus conjuntos", "Elenco achievement con i set", "Lista de conquistas com conjuntos", "Prestatielijst met sets", "Lista osiągnięć z zestawami", "Список достижений с наборами", "Список досягнень із наборами", "Setleriyle başarım listesi", "実績リストとセット",
        "成就列表及分组", "成就清單及分組", "도전 과제 목록과 세트", "قائمة الإنجازات ومجموعاتها", "उपलब्धि सूची और उसके सेट"),
    "sc_p_news": (
        "News of a game", "Neuigkeiten eines Spiels", "Actualités d'un jeu", "Noticias de un juego", "Notizie di un gioco", "Notícias de um jogo", "Nieuws van een spel", "Aktualności gry", "Новости игры", "Новини гри", "Bir oyunun haberleri", "ゲームのニュース", "游戏新闻", "遊戲新聞", "게임 소식", "أخبار لعبة", "एक गेम की खबरें"),
    "sc_p_servers": (
        "List of Steam's servers", "Liste der Steam-Server", "Liste des serveurs Steam", "Lista de servidores de Steam", "Elenco dei server Steam", "Lista de servidores do Steam", "Lijst van Steam-servers", "Lista serwerów Steam", "Список серверов Steam", "Список серверів Steam", "Steam sunucu listesi", "Steam サーバーの一覧",
        "Steam 服务器列表", "Steam 伺服器清單", "Steam 서버 목록", "قائمة خوادم Steam", "Steam सर्वरों की सूची"),
    "sc_p_market": (
        "Prices on the market", "Preise auf dem Markt", "Prix du marché", "Precios del mercado", "Prezzi del mercato", "Preços do mercado", "Prijzen op de markt", "Ceny na rynku", "Цены на торговой площадке", "Ціни на ринку", "Pazar fiyatları", "マーケットの価格", "市场价格", "市集價格", "장터 가격", "أسعار السوق", "मार्केट की कीमतें"),
    "sc_p_library": (
        "Your games and their hours", "Deine Spiele mit Stunden", "Vos jeux et leurs heures", "Tus juegos y sus horas", "I tuoi giochi e le ore", "Seus jogos e as horas", "Je spellen met uren", "Twoje gry i godziny", "Ваши игры и часы", "Ваші ігри та години", "Oyunlarınız ve saatleri", "あなたのゲームとプレイ時間",
        "您的游戏和时长", "您的遊戲和時數", "내 게임과 시간", "ألعابك وساعاتها", "आपके गेम और उनके घंटे"),
    "sc_p_counts": (
        "Your achievements per game", "Deine Achievements je Spiel", "Vos succès par jeu", "Tus logros por juego", "I tuoi achievement per gioco", "Suas conquistas por jogo", "Je prestaties per spel", "Twoje osiągnięcia w grach", "Ваши достижения по играм", "Ваші досягнення за іграми", "Oyun başına başarımlarınız", "ゲームごとの実績",
        "每个游戏的成就", "每個遊戲的成就", "게임별 내 도전 과제", "إنجازاتك لكل لعبة", "हर गेम की आपकी उपलब्धियाँ"),
    "sc_p_level": (
        "Your level and badges", "Dein Level und deine Abzeichen", "Votre niveau et vos badges", "Tu nivel y tus insignias", "Il tuo livello e le medaglie", "Seu nível e suas insígnias", "Je level en badges", "Twój poziom i odznaki", "Ваш уровень и значки", "Ваш рівень і значки", "Seviyeniz ve rozetleriniz", "レベルとバッジ",
        "您的等级和徽章", "您的等級和徽章", "내 레벨과 배지", "مستواك وشاراتك", "आपका लेवल और बैज"),
    "sc_p_profile": (
        "Your profile", "Dein Profil", "Votre profil", "Tu perfil", "Il tuo profilo", "Seu perfil", "Je profiel", "Twój profil", "Ваш профиль", "Ваш профіль", "Profiliniz", "あなたのプロフィール", "您的个人资料", "您的個人檔案", "내 프로필", "ملفك الشخصي", "आपकी प्रोफ़ाइल"),
    "sc_p_wishes": (
        "Your wishlist", "Deine Wunschliste", "Votre liste de souhaits", "Tu lista de deseados", "La tua lista dei desideri", "Sua lista de desejos", "Je verlanglijst", "Twoja lista życzeń", "Ваш список желаемого", "Ваш список бажаного", "İstek listeniz", "ウィッシュリスト", "您的愿望单", "您的願望清單", "내 찜 목록", "قائمة أمنياتك", "आपकी विशलिस्ट"),
    "sc_p_friends": (
        "Your friend list", "Deine Freundesliste", "Votre liste d'amis", "Tu lista de amigos", "La tua lista amici", "Sua lista de amigos", "Je vriendenlijst", "Twoja lista znajomych", "Ваш список друзей", "Ваш список друзів", "Arkadaş listeniz", "フレンドリスト", "您的好友列表", "您的好友名單", "내 친구 목록", "قائمة أصدقائك", "आपकी मित्र सूची"),
    "sc_p_owned": (
        "What your account owns", "Was deinem Konto gehört", "Ce que possède votre compte", "Lo que tiene tu cuenta", "Cosa possiede il tuo account", "O que sua conta possui", "Wat je account bezit", "Co ma twoje konto", "Что есть на вашем аккаунте", "Що є на вашому акаунті", "Hesabınızın sahip oldukları", "アカウントの所有物",
        "您的账户拥有的内容", "您的帳戶擁有的內容", "내 계정이 가진 것", "ما يملكه حسابك", "आपके खाते में क्या है"),
    "sc_p_licences": (
        "Your licences", "Deine Lizenzen", "Vos licences", "Tus licencias", "Le tue licenze", "Suas licenças", "Je licenties", "Twoje licencje", "Ваши лицензии", "Ваші ліцензії", "Lisanslarınız", "あなたのライセンス", "您的许可", "您的授權", "내 라이선스", "تراخيصك", "आपके लाइसेंस"),
    "sc_p_history": (
        "Your purchase history", "Dein Kaufverlauf", "Votre historique d'achats", "Tu historial de compras", "La tua cronologia acquisti", "Seu histórico de compras", "Je aankoopgeschiedenis", "Twoja historia zakupów", "Ваша история покупок", "Ваша історія покупок", "Satın alma geçmişiniz", "購入履歴",
        "您的购买记录", "您的購買紀錄", "내 구매 내역", "سجل مشترياتك", "आपका खरीद इतिहास"),
    "sc_p_badges": (
        "Your badge page with card drops", "Deine Abzeichenseite mit Karten", "Votre page de badges et de cartes", "Tu página de insignias y cartas", "La tua pagina medaglie e carte", "Sua página de insígnias e cartas", "Je badgepagina met kaarten", "Twoja strona odznak z kartami", "Страница значков с карточками", "Сторінка значків із картками",
        "Kartlı rozet sayfanız", "バッジページとカード", "您的徽章页面和卡牌", "您的徽章頁面和卡片", "내 배지 페이지와 카드", "صفحة شاراتك وبطاقاتك", "आपका बैज पेज और कार्ड"),
    "sc_p_inventory": (
        "Your inventory", "Dein Inventar", "Votre inventaire", "Tu inventario", "Il tuo inventario", "Seu inventário", "Je inventaris", "Twój ekwipunek", "Ваш инвентарь", "Ваш інвентар", "Envanteriniz", "インベントリ", "您的库存", "您的物品庫", "내 보관함", "مخزونك", "आपकी इन्वेंटरी"),
    "sc_p_wallet": (
        "Currency and fees of your wallet", "Währung und Gebühren deines Guthabens", "Devise et frais de votre portefeuille", "Moneda y comisiones de tu cartera", "Valuta e commissioni del portafoglio", "Moeda e taxas da sua carteira", "Valuta en kosten van je portemonnee", "Waluta i opłaty portfela", "Валюта и сборы вашего кошелька",
        "Валюта й комісії вашого гаманця", "Cüzdanınızın para birimi ve ücretleri", "ウォレットの通貨と手数料", "您钱包的货币和手续费", "您錢包的貨幣和手續費", "지갑의 통화와 수수료", "عملة محفظتك ورسومها", "आपके वॉलेट की मुद्रा और शुल्क"),
    "sc_p_listings": (
        "Your offers on the market", "Deine Angebote auf dem Markt", "Vos offres sur le marché", "Tus ofertas en el mercado", "Le tue offerte sul mercato", "Suas ofertas no mercado", "Je aanbiedingen op de markt", "Twoje oferty na rynku", "Ваши лоты на площадке", "Ваші пропозиції на ринку", "Pazardaki tekliflerin", "マーケットの出品",
        "您在市场上的出售", "您在市集上的出售", "장터에 올린 내 물건", "عروضك في السوق", "मार्केट पर आपके ऑफ़र"),
    "sc_p_boosters": (
        "Page for making booster packs", "Seite zum Herstellen von Booster-Packs", "Page de création de paquets", "Página para crear sobres", "Pagina per creare i booster", "Página para criar pacotes", "Pagina om boosterpacks te maken", "Strona tworzenia pakietów", "Страница создания наборов", "Сторінка створення наборів", "Takviye paketi oluşturma sayfası", "ブースターパック作成ページ",
        "补充包制作页面", "補充包製作頁面", "부스터 팩 제작 페이지", "صفحة صنع حزم البطاقات", "बूस्टर पैक बनाने का पेज"),
    "sc_p_family": (
        "Your Steam family", "Deine Steam-Familie", "Votre famille Steam", "Tu familia de Steam", "La tua famiglia Steam", "Sua família Steam", "Je Steam-familie", "Twoja rodzina Steam", "Ваша семья Steam", "Ваша родина Steam", "Steam aileniz", "Steam ファミリー", "您的 Steam 家庭", "您的 Steam 家庭", "내 Steam 가족", "عائلتك في Steam", "आपका Steam परिवार"),
    "sc_p_devices": (
        "Devices signed in to Steam", "Geräte, die bei Steam angemeldet sind", "Appareils connectés à Steam", "Dispositivos con sesión en Steam", "Dispositivi collegati a Steam", "Dispositivos conectados ao Steam", "Apparaten die bij Steam zijn aangemeld", "Urządzenia zalogowane w Steam", "Устройства, вошедшие в Steam", "Пристрої, що ввійшли в Steam",
        "Steam'de oturum açmış cihazlar", "Steam にログイン中の機器", "已登录 Steam 的设备", "已登入 Steam 的裝置", "Steam에 로그인한 기기", "الأجهزة المسجلة في Steam", "Steam में साइन इन डिवाइस"),
    # -- parts of the program that have no title of their own -------------------------------------------
    "sc_u_price": (
        "Price goal", "Preisziel", "Objectif de prix", "Objetivo de precio", "Obiettivo di prezzo", "Meta de preço", "Prijsdoel", "Cel cenowy", "Цель по цене", "Ціль за ціною", "Fiyat hedefi", "価格目標", "价格目标", "價格目標", "가격 목표", "هدف السعر", "कीमत का लक्ष्य"),
    "sc_u_free": (
        "Free packages", "Free Packages", "Paquets gratuits", "Paquetes gratuitos", "Pacchetti gratuiti", "Pacotes grátis", "Gratis pakketten", "Darmowe pakiety", "Бесплатные пакеты", "Безкоштовні пакети", "Ücretsiz paketler", "無料パッケージ", "免费包", "免費套件", "무료 패키지", "الحزم المجانية", "मुफ़्त पैकेज"),
    "sc_u_counts": (
        "Which games count for the profile", "Welche Spiele fürs Profil zählen", "Jeux qui comptent pour le profil", "Qué juegos cuentan para el perfil", "Giochi che contano per il profilo", "Jogos que contam para o perfil", "Welke spellen voor het profiel tellen", "Które gry liczą się w profilu", "Какие игры идут в профиль", "Які ігри зараховує профіль",
        "Profile sayılan oyunlar", "プロフィールに数えられるゲーム", "哪些游戏计入个人资料", "哪些遊戲計入個人檔案", "프로필에 집계되는 게임", "الألعاب المحتسبة في الملف", "प्रोफ़ाइल में गिने जाने वाले गेम"),
    "sc_u_search": (
        "Search in the catalogue", "Suche im Katalog", "Recherche dans le catalogue", "Búsqueda en el catálogo", "Ricerca nel catalogo", "Busca no catálogo", "Zoeken in de catalogus", "Szukanie w katalogu", "Поиск по каталогу", "Пошук у каталозі", "Katalogda arama", "カタログ検索", "目录搜索", "目錄搜尋", "카탈로그 검색", "البحث في الكتالوج", "कैटलॉग में खोज"),
    "sc_u_rare": (
        "Rarity in the achievement list", "Seltenheit in der Achievement-Liste", "Rareté dans la liste des succès", "Rareza en la lista de logros", "Rarità nell'elenco achievement", "Raridade na lista de conquistas", "Zeldzaamheid in de prestatielijst", "Rzadkość na liście osiągnięć", "Редкость в списке достижений", "Рідкість у списку досягнень",
        "Başarım listesinde nadirlik", "実績リストのレア度", "成就列表中的稀有度", "成就清單中的稀有度", "도전 과제 목록의 희귀도", "الندرة في قائمة الإنجازات", "उपलब्धि सूची में दुर्लभता"),
    "sc_u_catalog": (
        "New packages straight from Steam", "Neue Pakete direkt von Steam", "Nouveaux paquets directement de Steam", "Paquetes nuevos directos de Steam", "Nuovi pacchetti direttamente da Steam", "Novos pacotes direto do Steam", "Nieuwe pakketten direct van Steam", "Nowe pakiety prosto ze Steam", "Новые пакеты прямо из Steam", "Нові пакети просто зі Steam",
        "Doğrudan Steam'den yeni paketler", "Steam から直接届く新パッケージ", "直接来自 Steam 的新包", "直接來自 Steam 的新套件", "Steam에서 바로 오는 새 패키지", "حزم جديدة من Steam مباشرة", "सीधे Steam से नए पैकेज"),
    "sc_u_library": (
        "Your library", "Deine Bibliothek", "Votre bibliothèque", "Tu biblioteca", "La tua libreria", "Sua biblioteca", "Je bibliotheek", "Twoja biblioteka", "Ваша библиотека", "Ваша бібліотека", "Kitaplığınız", "あなたのライブラリ", "您的库", "您的收藏庫", "내 라이브러리", "مكتبتك", "आपकी लाइब्रेरी"),
    "sc_u_progress": (
        "Achievement progress", "Fortschritt der Achievements", "Progression des succès", "Progreso de los logros", "Avanzamento achievement", "Progresso das conquistas", "Voortgang van prestaties", "Postęp osiągnięć", "Прогресс достижений", "Прогрес досягнень", "Başarım ilerlemesi", "実績の進み具合", "成就进度", "成就進度", "도전 과제 진행도", "تقدم الإنجازات", "उपलब्धियों की प्रगति"),
    # -- what came back -----------------------------------------------------------------------------------
    "sc_s_ok": (
        "As expected", "Wie erwartet", "Conforme", "Como se esperaba", "Come previsto", "Como esperado", "Zoals verwacht", "Zgodnie z oczekiwaniami", "Как ожидалось", "Як очікувалося", "Beklendiği gibi", "想定どおり", "符合预期", "符合預期", "예상대로", "كما هو متوقع", "उम्मीद के मुताबिक"),
    "sc_s_empty": (
        "Answers, but the list is empty", "Antwortet, aber die Liste ist leer", "Répond, mais la liste est vide", "Responde, pero la lista está vacía", "Risponde, ma l'elenco è vuoto", "Responde, mas a lista está vazia", "Antwoordt, maar de lijst is leeg", "Odpowiada, ale lista jest pusta", "Отвечает, но список пуст", "Відповідає, але список порожній",
        "Yanıt veriyor ama liste boş", "答えは来るが、一覧が空", "有回答，但列表为空", "有回答，但清單為空", "답은 오지만 목록이 비어 있음", "يجيب لكن القائمة فارغة", "जवाब आता है, पर सूची खाली है"),
    "sc_s_changed": (
        "Steam answers differently", "Steam antwortet anders", "Steam répond autrement", "Steam responde de otra forma", "Steam risponde diversamente", "O Steam responde diferente", "Steam antwoordt anders", "Steam odpowiada inaczej", "Steam отвечает иначе", "Steam відповідає інакше", "Steam farklı yanıt veriyor", "Steam の答えが変わった",
        "Steam 的回答变了", "Steam 的回答變了", "Steam의 답이 달라짐", "Steam يجيب بشكل مختلف", "Steam अलग जवाब दे रहा है"),
    "sc_s_refused": (
        "Steam does not show this page right now", "Steam zeigt die Seite gerade nicht", "Steam n'affiche pas cette page pour l'instant", "Steam no muestra esta página ahora", "Steam non mostra la pagina adesso", "O Steam não mostra esta página agora", "Steam toont deze pagina nu niet", "Steam nie pokazuje teraz tej strony", "Steam сейчас не показывает страницу", "Steam зараз не показує сторінку",
        "Steam bu sayfayı şu an göstermiyor", "Steam が今このページを表示しない", "Steam 目前不显示此页面", "Steam 目前不顯示此頁面", "Steam이 지금 이 페이지를 보여 주지 않음", "Steam لا يعرض هذه الصفحة الآن", "Steam अभी यह पेज नहीं दिखा रहा"),
    "sc_s_private": (
        "Hidden in your Steam profile", "In deinem Steam-Profil verborgen", "Masqué dans votre profil Steam", "Oculto en tu perfil de Steam", "Nascosto nel tuo profilo Steam", "Oculto no seu perfil Steam", "Verborgen in je Steam-profiel", "Ukryte w twoim profilu Steam", "Скрыто в вашем профиле Steam", "Приховано у вашому профілі Steam", "Steam profilinizde gizli", "Steam プロフィールで非公開",
        "在您的 Steam 资料中隐藏", "在您的 Steam 檔案中隱藏", "내 Steam 프로필에서 숨김", "مخفي في ملفك على Steam", "आपकी Steam प्रोफ़ाइल में छिपा"),
    "sc_s_login": (
        "The login is not accepted", "Die Anmeldung gilt nicht mehr", "La connexion n'est pas acceptée", "La sesión no se acepta", "L'accesso non è accettato", "O login não é aceito", "De aanmelding geldt niet meer", "Logowanie nie jest akceptowane", "Вход больше не действует", "Вхід більше не діє", "Oturum kabul edilmiyor", "ログインが無効",
        "登录已失效", "登入已失效", "로그인이 유효하지 않음", "تسجيل الدخول غير مقبول", "लॉगिन मान्य नहीं है"),
    "sc_s_key": (
        "The Web API key is not accepted", "Der Web-API-Key wird nicht angenommen", "La clé Web API n'est pas acceptée", "La clave Web API no se acepta", "La chiave Web API non è accettata", "A chave Web API não é aceita", "De Web API-sleutel wordt niet geaccepteerd", "Klucz Web API nie jest akceptowany", "Ключ Web API не принимается", "Ключ Web API не приймається",
        "Web API anahtarı kabul edilmiyor", "Web API キーが無効", "Web API 密钥不被接受", "Web API 金鑰不被接受", "Web API 키가 거부됨", "مفتاح Web API غير مقبول", "Web API कुंजी मान्य नहीं है"),
    "sc_s_busy": (
        "Too many questions right now", "Gerade zu viele Fragen", "Trop de questions pour l'instant", "Demasiadas preguntas ahora", "Troppe domande in questo momento", "Perguntas demais no momento", "Nu te veel vragen", "W tej chwili za dużo pytań", "Сейчас слишком много запросов", "Зараз забагато запитів", "Şu an çok fazla soru", "今は質問が多すぎる",
        "目前询问过多", "目前詢問過多", "지금은 질문이 너무 많음", "أسئلة كثيرة جدًا الآن", "अभी बहुत ज़्यादा सवाल"),
    "sc_s_down": (
        "Steam has a fault", "Steam hat eine Störung", "Steam est en panne", "Steam tiene una avería", "Steam ha un guasto", "O Steam está com falha", "Steam heeft een storing", "Steam ma awarię", "У Steam сбой", "У Steam збій", "Steam'de arıza var", "Steam に障害", "Steam 出现故障", "Steam 發生故障", "Steam에 장애가 있음", "يوجد عطل في Steam", "Steam में खराबी है"),
    "sc_s_net": (
        "No connection", "Keine Verbindung", "Pas de connexion", "Sin conexión", "Nessuna connessione", "Sem conexão", "Geen verbinding", "Brak połączenia", "Нет соединения", "Немає з'єднання", "Bağlantı yok", "接続なし", "无连接", "無連線", "연결 없음", "لا يوجد اتصال", "कनेक्शन नहीं"),
    "sc_s_nokey": (
        "Not asked: no Web API key", "Nicht gefragt: kein Web-API-Key", "Non posée : pas de clé Web API", "Sin preguntar: falta la clave Web API", "Non chiesto: manca la chiave Web API", "Não perguntado: sem chave Web API", "Niet gevraagd: geen Web API-sleutel", "Niezadane: brak klucza Web API", "Не спрошено: нет ключа Web API", "Не запитано: немає ключа Web API",
        "Sorulmadı: Web API anahtarı yok", "未確認: Web API キーなし", "未询问：没有 Web API 密钥", "未詢問：沒有 Web API 金鑰", "묻지 않음: Web API 키 없음", "لم يُسأل: لا يوجد مفتاح Web API", "नहीं पूछा: Web API कुंजी नहीं"),
    "sc_s_nologin": (
        "Not asked: not signed in", "Nicht gefragt: nicht angemeldet", "Non posée : non connecté", "Sin preguntar: sin sesión", "Non chiesto: accesso non eseguito", "Não perguntado: sem login", "Niet gevraagd: niet aangemeld", "Niezadane: brak logowania", "Не спрошено: вход не выполнен", "Не запитано: вхід не виконано", "Sorulmadı: oturum yok", "未確認: 未ログイン",
        "未询问：未登录", "未詢問：未登入", "묻지 않음: 로그인 안 됨", "لم يُسأل: غير مسجل الدخول", "नहीं पूछा: साइन इन नहीं"),
    "sc_s_off": (
        "Switched off", "Abgewählt", "Désactivée", "Desactivado", "Disattivato", "Desativado", "Uitgezet", "Wyłączone", "Отключено", "Вимкнено", "Kapalı", "オフ", "已关闭", "已關閉", "꺼짐", "متوقف", "बंद"),
    "sc_s_new": (
        "Not asked yet", "Noch nicht gefragt", "Pas encore posée", "Aún sin preguntar", "Non ancora chiesto", "Ainda não perguntado", "Nog niet gevraagd", "Jeszcze niezadane", "Ещё не спрошено", "Ще не запитано", "Henüz sorulmadı", "まだ尋ねていない", "尚未询问", "尚未詢問", "아직 묻지 않음", "لم يُسأل بعد", "अभी नहीं पूछा"),
    # -- what to do about it --------------------------------------------------------------------------------
    "sc_w_changed": (
        "Steam has probably rebuilt something. What needs this answer may stay empty until an update of the program. The copied report helps to repair it.",
        "Steam hat wahrscheinlich etwas umgebaut. Was diese Antwort braucht, bleibt vielleicht leer, bis es ein Update des Programms gibt. Der kopierte Bericht hilft beim Reparieren.",
        "Steam a sans doute modifié quelque chose. Ce qui a besoin de cette réponse peut rester vide jusqu'à une mise à jour du programme. Le rapport copié aide à réparer.",
        "Probablemente Steam ha cambiado algo. Lo que necesita esta respuesta puede quedarse vacío hasta que haya una actualización del programa. El informe copiado ayuda a arreglarlo.",
        "Probabilmente Steam ha cambiato qualcosa. Ciò che usa questa risposta può restare vuoto fino a un aggiornamento del programma. Il rapporto copiato aiuta a ripararlo.",
        "O Steam provavelmente mudou algo. O que precisa desta resposta pode ficar vazio até uma atualização do programa. O relatório copiado ajuda a consertar.",
        "Steam heeft waarschijnlijk iets verbouwd. Wat dit antwoord nodig heeft, blijft misschien leeg tot er een update van het programma is. Het gekopieerde rapport helpt bij het repareren.",
        "Steam prawdopodobnie coś przebudował. To, co potrzebuje tej odpowiedzi, może pozostać puste do czasu aktualizacji programu. Skopiowany raport pomaga w naprawie.",
        "Вероятно, Steam что-то перестроил. То, чему нужен этот ответ, может оставаться пустым до обновления программы. Скопированный отчёт поможет с починкой.",
        "Імовірно, Steam щось перебудував. Те, чому потрібна ця відповідь, може лишатися порожнім до оновлення програми. Скопійований звіт допоможе з ремонтом.",
        "Steam büyük olasılıkla bir şeyi değiştirdi. Bu yanıta ihtiyaç duyan bölüm, program güncellenene kadar boş kalabilir. Kopyalanan rapor onarmaya yardımcı olur.",
        "Steam が何かを作り替えたようです。この答えを使う機能は、プログラムが更新されるまで空のままかもしれません。コピーしたレポートが修理に役立ちます。",
        "Steam 可能改动了什么。在程序更新之前，需要此回答的功能可能一直空着。复制的报告有助于修复。",
        "Steam 可能改動了什麼。在程式更新之前，需要此回答的功能可能一直空著。複製的報告有助於修復。",
        "Steam이 무언가를 바꾼 것 같습니다. 이 답이 필요한 기능은 프로그램이 업데이트될 때까지 비어 있을 수 있습니다. 복사한 보고서가 수리에 도움이 됩니다.",
        "على الأرجح غيّر Steam شيئًا ما. قد يبقى ما يحتاج إلى هذه الإجابة فارغًا حتى يصدر تحديث للبرنامج. يساعد التقرير المنسوخ في الإصلاح.",
        "शायद Steam ने कुछ बदल दिया है। जिसे इस जवाब की ज़रूरत है वह प्रोग्राम के अपडेट तक खाली रह सकता है। कॉपी की गई रिपोर्ट ठीक करने में मदद करती है।"),
    "sc_w_refused": (
        "Steam sent an error page of its own. Usually it is over after a while; some pages are also closed to limited accounts.",
        "Steam hat eine eigene Fehlerseite geschickt. Meist ist das nach einer Weile vorbei; manche Seiten sind für eingeschränkte Konten auch ganz gesperrt.",
        "Steam a envoyé sa propre page d'erreur. En général, cela passe après un moment ; certaines pages sont aussi fermées aux comptes limités.",
        "Steam envió su propia página de error. Suele pasar al rato; algunas páginas también están cerradas para cuentas limitadas.",
        "Steam ha mandato una sua pagina di errore. Di solito passa dopo un po'; alcune pagine sono chiuse agli account limitati.",
        "O Steam enviou uma página de erro própria. Costuma passar depois de um tempo; algumas páginas também são fechadas para contas limitadas.",
        "Steam stuurde een eigen foutpagina. Meestal is dat na een tijdje voorbij; sommige pagina's zijn ook gesloten voor beperkte accounts.",
        "Steam wysłał własną stronę błędu. Zwykle po chwili to mija; niektóre strony są też zamknięte dla kont ograniczonych.",
        "Steam прислал собственную страницу ошибки. Обычно это скоро проходит; некоторые страницы закрыты для ограниченных аккаунтов.",
        "Steam надіслав власну сторінку помилки. Зазвичай це скоро минає; деякі сторінки закриті для обмежених акаунтів.",
        "Steam kendi hata sayfasını gönderdi. Genelde bir süre sonra düzelir; bazı sayfalar kısıtlı hesaplara da kapalıdır.",
        "Steam 自身のエラーページが届きました。たいていはしばらくすると直ります。制限付きアカウントでは見られないページもあります。",
        "Steam 发来了它自己的错误页面。通常过一阵就会恢复；有些页面对受限账户也不开放。",
        "Steam 傳來了它自己的錯誤頁面。通常過一陣就會恢復；有些頁面對受限帳戶也不開放。",
        "Steam이 자체 오류 페이지를 보냈습니다. 보통 잠시 후 풀립니다. 일부 페이지는 제한된 계정에는 닫혀 있습니다.",
        "أرسل Steam صفحة خطأ خاصة به. غالبًا يزول ذلك بعد فترة، وبعض الصفحات مغلقة أيضًا أمام الحسابات المحدودة.",
        "Steam ने अपना ही त्रुटि पेज भेजा। आम तौर पर यह कुछ देर में ठीक हो जाता है; कुछ पेज सीमित खातों के लिए बंद भी होते हैं।"),
    "sc_w_private": (
        "Your profile does not show this, not even to your own key. In Steam under Profile, Edit profile, Privacy you can make it public.",
        "Dein Profil zeigt das nicht, auch deinem eigenen Key nicht. In Steam unter Profil, Profil bearbeiten, Privatsphäre kannst du es öffentlich machen.",
        "Votre profil ne montre pas cela, même à votre propre clé. Dans Steam, sous Profil, Modifier le profil, Confidentialité, vous pouvez le rendre public.",
        "Tu perfil no lo muestra, ni siquiera a tu propia clave. En Steam, en Perfil, Editar perfil, Privacidad, puedes hacerlo público.",
        "Il tuo profilo non lo mostra, nemmeno alla tua chiave. In Steam, in Profilo, Modifica profilo, Privacy, puoi renderlo pubblico.",
        "Seu perfil não mostra isso, nem para a sua própria chave. No Steam, em Perfil, Editar perfil, Privacidade, você pode torná-lo público.",
        "Je profiel laat dit niet zien, ook niet aan je eigen sleutel. In Steam onder Profiel, Profiel bewerken, Privacy kun je het openbaar maken.",
        "Twój profil tego nie pokazuje, nawet twojemu kluczowi. W Steam w Profil, Edytuj profil, Prywatność możesz to upublicznić.",
        "Ваш профиль не показывает это даже вашему ключу. В Steam: Профиль, Редактировать профиль, Приватность — там это можно открыть.",
        "Ваш профіль не показує цього навіть вашому ключу. У Steam: Профіль, Редагувати профіль, Приватність — там це можна відкрити.",
        "Profiliniz bunu kendi anahtarınıza bile göstermiyor. Steam'de Profil, Profili düzenle, Gizlilik bölümünde herkese açık yapabilirsiniz.",
        "プロフィールの設定により、あなた自身のキーでも見られません。Steam のプロフィール、プロフィールを編集、プライバシー設定で公開にできます。",
        "您的个人资料不显示此内容，连您自己的密钥也看不到。可在 Steam 的个人资料、编辑个人资料、隐私设置中设为公开。",
        "您的個人檔案不顯示此內容，連您自己的金鑰也看不到。可在 Steam 的個人檔案、編輯個人檔案、隱私設定中設為公開。",
        "프로필이 내 키에도 이것을 보여 주지 않습니다. Steam의 프로필, 프로필 편집, 개인정보 설정에서 공개로 바꿀 수 있습니다.",
        "ملفك لا يعرض هذا حتى لمفتاحك. يمكنك جعله عامًا في Steam من الملف الشخصي ثم تعديل الملف ثم الخصوصية.",
        "आपकी प्रोफ़ाइल यह आपकी अपनी कुंजी को भी नहीं दिखाती। Steam में प्रोफ़ाइल, प्रोफ़ाइल संपादित करें, गोपनीयता में इसे सार्वजनिक कर सकते हैं।"),
    "sc_w_login": (
        "Sign in to Steam's website again in the settings. This is not a change at Steam, logins simply run out after a while.",
        "Melde dich in den Einstellungen noch einmal auf Steams Website an. Das ist kein Umbau bei Steam, Anmeldungen laufen einfach nach einer Weile ab.",
        "Reconnectez-vous au site de Steam dans les réglages. Ce n'est pas un changement chez Steam : les connexions expirent simplement au bout d'un moment.",
        "Vuelve a iniciar sesión en la web de Steam desde los ajustes. No es un cambio de Steam: las sesiones caducan con el tiempo.",
        "Accedi di nuovo al sito di Steam nelle impostazioni. Non è una modifica di Steam: gli accessi scadono dopo un po'.",
        "Entre de novo no site do Steam nas configurações. Não é uma mudança do Steam: os logins simplesmente expiram depois de um tempo.",
        "Meld je in de instellingen opnieuw aan op de Steam-website. Dit is geen verbouwing bij Steam: aanmeldingen verlopen gewoon na een tijdje.",
        "Zaloguj się ponownie na stronie Steam w ustawieniach. To nie zmiana w Steam: logowania po prostu po pewnym czasie wygasają.",
        "Войдите на сайт Steam заново в настройках. Это не изменение в Steam: вход просто истекает со временем.",
        "Увійдіть на сайт Steam ще раз у налаштуваннях. Це не зміна у Steam: вхід просто з часом спливає.",
        "Ayarlardan Steam web sitesinde yeniden oturum açın. Bu Steam'de bir değişiklik değil; oturumların süresi bir süre sonra dolar.",
        "設定から Steam のサイトにもう一度ログインしてください。Steam 側の変更ではなく、ログインの期限が切れただけです。",
        "请在设置中重新登录 Steam 网站。这不是 Steam 的改动，登录过一段时间就会过期。",
        "請在設定中重新登入 Steam 網站。這不是 Steam 的改動，登入過一段時間就會過期。",
        "설정에서 Steam 웹사이트에 다시 로그인하세요. Steam이 바뀐 것이 아니라 로그인이 시간이 지나 만료된 것입니다.",
        "سجّل الدخول إلى موقع Steam من جديد في الإعدادات. هذا ليس تغييرًا في Steam، فتسجيل الدخول ينتهي ببساطة بعد مدة.",
        "सेटिंग्स में Steam वेबसाइट पर फिर से साइन इन करें। यह Steam का बदलाव नहीं है, लॉगिन कुछ समय बाद बस खत्म हो जाते हैं।"),
    "sc_w_key": (
        "Check the key and the SteamID in the settings. Steam takes a key back when a new one is made.",
        "Prüfe Key und SteamID in den Einstellungen. Steam zieht einen Key zurück, sobald ein neuer erstellt wird.",
        "Vérifiez la clé et le SteamID dans les réglages. Steam annule une clé dès qu'une nouvelle est créée.",
        "Revisa la clave y el SteamID en los ajustes. Steam anula una clave cuando se crea otra.",
        "Controlla la chiave e lo SteamID nelle impostazioni. Steam annulla una chiave quando se ne crea una nuova.",
        "Confira a chave e o SteamID nas configurações. O Steam cancela uma chave quando outra é criada.",
        "Controleer de sleutel en de SteamID in de instellingen. Steam trekt een sleutel in zodra er een nieuwe is gemaakt.",
        "Sprawdź klucz i SteamID w ustawieniach. Steam wycofuje klucz, gdy powstaje nowy.",
        "Проверьте ключ и SteamID в настройках. Steam отзывает ключ, когда создаётся новый.",
        "Перевірте ключ і SteamID у налаштуваннях. Steam відкликає ключ, коли створюється новий.",
        "Ayarlardaki anahtarı ve SteamID'yi kontrol edin. Yenisi oluşturulunca Steam eski anahtarı geri alır.",
        "設定のキーと SteamID を確認してください。新しいキーを作ると、Steam は古いキーを無効にします。",
        "请检查设置中的密钥和 SteamID。创建新密钥后，Steam 会收回旧密钥。",
        "請檢查設定中的金鑰和 SteamID。建立新金鑰後，Steam 會收回舊金鑰。",
        "설정에서 키와 SteamID를 확인하세요. 새 키를 만들면 Steam이 이전 키를 회수합니다.",
        "تحقق من المفتاح وSteamID في الإعدادات. يلغي Steam المفتاح عند إنشاء مفتاح جديد.",
        "सेटिंग्स में कुंजी और SteamID जाँचें। नई कुंजी बनने पर Steam पुरानी वापस ले लेता है।"),
    "sc_w_busy": (
        "Steam limits how often it answers. This says nothing about a change; it is asked again next time.",
        "Steam begrenzt, wie oft es antwortet. Über einen Umbau sagt das nichts; beim nächsten Mal wird wieder gefragt.",
        "Steam limite la fréquence de ses réponses. Cela ne dit rien d'un changement ; la question sera reposée la prochaine fois.",
        "Steam limita cuántas veces responde. No dice nada sobre un cambio; se volverá a preguntar la próxima vez.",
        "Steam limita quante volte risponde. Non dice nulla su una modifica; si chiederà di nuovo la prossima volta.",
        "O Steam limita quantas vezes responde. Isso não diz nada sobre uma mudança; será perguntado de novo na próxima vez.",
        "Steam beperkt hoe vaak het antwoordt. Dat zegt niets over een verandering; de volgende keer wordt het opnieuw gevraagd.",
        "Steam ogranicza, jak często odpowiada. Nie mówi to nic o zmianie; następnym razem pytanie padnie znowu.",
        "Steam ограничивает частоту ответов. Об изменении это ничего не говорит; в следующий раз вопрос будет задан снова.",
        "Steam обмежує частоту відповідей. Про зміну це нічого не каже; наступного разу запитання буде поставлено знову.",
        "Steam ne sıklıkta yanıt vereceğini sınırlar. Bu bir değişiklik olduğunu göstermez; bir dahaki sefere yeniden sorulur.",
        "Steam は答える回数を制限しています。変更があったという意味ではありません。次回また尋ねます。",
        "Steam 限制回答的频率。这并不说明有改动；下次会再问。",
        "Steam 限制回答的頻率。這並不說明有改動；下次會再問。",
        "Steam은 답하는 횟수를 제한합니다. 바뀌었다는 뜻은 아니며, 다음에 다시 묻습니다.",
        "يحد Steam من عدد مرات إجابته. هذا لا يعني حدوث تغيير، وسيُسأل مجددًا في المرة القادمة.",
        "Steam जवाब देने की संख्या सीमित रखता है। इससे बदलाव का पता नहीं चलता; अगली बार फिर पूछा जाएगा।"),
    "sc_w_down": (
        "The fault is at Steam. On Tuesdays in particular, Steam maintains its servers.",
        "Der Fehler liegt bei Steam. Vor allem dienstags wartet Steam seine Server.",
        "Le problème vient de Steam. Steam entretient ses serveurs, surtout le mardi.",
        "El fallo está en Steam. Sobre todo los martes, Steam hace mantenimiento de sus servidores.",
        "Il problema è di Steam. Soprattutto il martedì Steam fa manutenzione ai server.",
        "A falha é do Steam. Principalmente às terças, o Steam faz manutenção nos servidores.",
        "De storing ligt bij Steam. Vooral op dinsdag onderhoudt Steam zijn servers.",
        "Błąd leży po stronie Steam. Zwłaszcza we wtorki Steam konserwuje swoje serwery.",
        "Сбой на стороне Steam. Чаще всего серверы обслуживают по вторникам.",
        "Збій на боці Steam. Найчастіше сервери обслуговують у вівторок.",
        "Arıza Steam'de. Steam özellikle salı günleri sunucularına bakım yapar.",
        "障害は Steam 側です。Steam は特に火曜日にサーバーの保守をします。",
        "故障在 Steam 一方。Steam 尤其会在星期二维护服务器。",
        "故障在 Steam 一方。Steam 尤其會在星期二維護伺服器。",
        "장애는 Steam 쪽에 있습니다. Steam은 특히 화요일에 서버를 점검합니다.",
        "العطل من جهة Steam. يصون Steam خوادمه خصوصًا أيام الثلاثاء.",
        "खराबी Steam की तरफ़ है। Steam खासकर मंगलवार को अपने सर्वरों का रखरखाव करता है।"),
    "sc_w_net": (
        "The question did not reach Steam. Check the internet connection.",
        "Die Frage kam nicht bis zu Steam. Schau nach der Internetverbindung.",
        "La question n'a pas atteint Steam. Vérifiez la connexion à Internet.",
        "La pregunta no llegó a Steam. Revisa la conexión a internet.",
        "La domanda non è arrivata a Steam. Controlla la connessione a Internet.",
        "A pergunta não chegou ao Steam. Verifique a conexão com a internet.",
        "De vraag kwam niet bij Steam aan. Controleer de internetverbinding.",
        "Pytanie nie dotarło do Steam. Sprawdź połączenie z internetem.",
        "Запрос не дошёл до Steam. Проверьте подключение к интернету.",
        "Запит не дійшов до Steam. Перевірте з'єднання з інтернетом.",
        "Soru Steam'e ulaşmadı. İnternet bağlantısını kontrol edin.",
        "質問が Steam に届きませんでした。インターネット接続を確認してください。",
        "问题没有送达 Steam。请检查网络连接。",
        "問題沒有送達 Steam。請檢查網路連線。",
        "질문이 Steam에 닿지 않았습니다. 인터넷 연결을 확인하세요.",
        "لم يصل السؤال إلى Steam. تحقق من اتصال الإنترنت.",
        "सवाल Steam तक नहीं पहुँचा। इंटरनेट कनेक्शन जाँचें।"),
    "sc_w_nokey": (
        "This question needs the Web API key and the SteamID from the settings.",
        "Diese Frage braucht den Web-API-Key und die SteamID aus den Einstellungen.",
        "Cette question a besoin de la clé Web API et du SteamID des réglages.",
        "Esta pregunta necesita la clave Web API y el SteamID de los ajustes.",
        "Questa domanda richiede la chiave Web API e lo SteamID delle impostazioni.",
        "Esta pergunta precisa da chave Web API e do SteamID das configurações.",
        "Deze vraag heeft de Web API-sleutel en de SteamID uit de instellingen nodig.",
        "To pytanie wymaga klucza Web API i SteamID z ustawień.",
        "Для этого вопроса нужны ключ Web API и SteamID из настроек.",
        "Для цього запитання потрібні ключ Web API і SteamID з налаштувань.",
        "Bu soru için ayarlardaki Web API anahtarı ve SteamID gerekir.",
        "この質問には、設定の Web API キーと SteamID が必要です。",
        "此问题需要设置中的 Web API 密钥和 SteamID。",
        "此問題需要設定中的 Web API 金鑰和 SteamID。",
        "이 질문에는 설정의 Web API 키와 SteamID가 필요합니다.",
        "يحتاج هذا السؤال إلى مفتاح Web API وSteamID من الإعدادات.",
        "इस सवाल के लिए सेटिंग्स की Web API कुंजी और SteamID चाहिए।"),
    "sc_w_nologin": (
        "This question needs your login at Steam's website. You sign in under Settings, Free Packages.",
        "Diese Frage braucht deine Anmeldung auf Steams Website. Du meldest dich in den Einstellungen unter Free Packages an.",
        "Cette question a besoin de votre connexion au site de Steam. Connectez-vous dans les réglages, sous Paquets gratuits.",
        "Esta pregunta necesita tu sesión en la web de Steam. Inicia sesión en los ajustes, en Paquetes gratuitos.",
        "Questa domanda richiede l'accesso al sito di Steam. Accedi nelle impostazioni, in Pacchetti gratuiti.",
        "Esta pergunta precisa do seu login no site do Steam. Entre nas configurações, em Pacotes grátis.",
        "Deze vraag heeft je aanmelding op de Steam-website nodig. Je meldt je aan in de instellingen onder Gratis pakketten.",
        "To pytanie wymaga logowania na stronie Steam. Zalogujesz się w ustawieniach, w części Darmowe pakiety.",
        "Для этого вопроса нужен вход на сайт Steam. Войти можно в настройках, в разделе бесплатных пакетов.",
        "Для цього запитання потрібен вхід на сайт Steam. Увійти можна в налаштуваннях, у розділі безкоштовних пакетів.",
        "Bu soru için Steam web sitesinde oturum gerekir. Ayarlarda, Ücretsiz paketler bölümünde oturum açabilirsiniz.",
        "この質問には Steam サイトへのログインが必要です。設定の無料パッケージの項目からログインできます。",
        "此问题需要您登录 Steam 网站。可在设置的免费包部分登录。",
        "此問題需要您登入 Steam 網站。可在設定的免費套件部分登入。",
        "이 질문에는 Steam 웹사이트 로그인이 필요합니다. 설정의 무료 패키지에서 로그인할 수 있습니다.",
        "يحتاج هذا السؤال إلى تسجيل دخولك في موقع Steam. سجّل الدخول من الإعدادات ضمن الحزم المجانية.",
        "इस सवाल के लिए Steam वेबसाइट पर आपका लॉगिन चाहिए। सेटिंग्स में मुफ़्त पैकेज के तहत साइन इन करें।"),
    "sc_w_off": (
        "You left this question out in the settings.", "Diese Frage hast du in den Einstellungen abgewählt.", "Vous avez écarté cette question dans les réglages.", "Has quitado esta pregunta en los ajustes.", "Hai escluso questa domanda nelle impostazioni.", "Você retirou esta pergunta nas configurações.",
        "Je hebt deze vraag in de instellingen uitgezet.", "To pytanie wyłączono w ustawieniach.", "Этот вопрос отключён в настройках.", "Це запитання вимкнено в налаштуваннях.", "Bu soruyu ayarlarda çıkardınız.", "この質問は設定で外されています。", "您在设置中排除了此问题。", "您在設定中排除了此問題。", "설정에서 이 질문을 뺐습니다.", "استبعدتَ هذا السؤال في الإعدادات.", "आपने सेटिंग्स में यह सवाल हटा रखा है।"),
    "sc_w_new": (
        "The next look will ask this.", "Das nächste Nachsehen fragt danach.", "Le prochain contrôle posera cette question.", "La próxima revisión lo preguntará.", "Il prossimo controllo lo chiederà.", "A próxima verificação vai perguntar.", "De volgende controle vraagt dit.", "Następna kontrola o to zapyta.", "Следующая проверка спросит об этом.",
        "Наступна перевірка про це запитає.", "Bir sonraki kontrol bunu soracak.", "次のチェックで尋ねます。", "下次检查会询问。", "下次檢查會詢問。", "다음 점검에서 묻습니다.", "سيسأل الفحص التالي عن هذا.", "अगली जाँच में यह पूछा जाएगा।"),
    # -- options and messages ----------------------------------------------------------------------------------
    "sc_on": (
        "Check Steam regularly", "Steam regelmäßig prüfen", "Contrôler Steam régulièrement", "Revisar Steam con regularidad", "Controlla Steam regolarmente", "Verificar o Steam regularmente", "Steam regelmatig controleren", "Regularnie sprawdzaj Steam", "Регулярно проверять Steam", "Регулярно перевіряти Steam", "Steam'i düzenli kontrol et", "Steam を定期的にチェックする",
        "定期检查 Steam", "定期檢查 Steam", "Steam을 정기적으로 점검", "افحص Steam بانتظام", "Steam की नियमित जाँच करें"),
    "sc_tell_changed": (
        "Only when Steam has changed something", "Nur wenn Steam etwas umgebaut hat", "Seulement si Steam a changé quelque chose", "Solo si Steam ha cambiado algo", "Solo se Steam ha cambiato qualcosa", "Só quando o Steam mudou algo", "Alleen als Steam iets heeft veranderd", "Tylko gdy Steam coś zmienił", "Только если Steam что-то изменил", "Лише якщо Steam щось змінив",
        "Yalnızca Steam bir şey değiştirince", "Steam が何かを変えたときだけ", "仅当 Steam 有改动时", "僅當 Steam 有改動時", "Steam이 무언가를 바꿨을 때만", "فقط عندما يغيّر Steam شيئًا", "सिर्फ़ जब Steam ने कुछ बदला हो"),
    "sc_tell_all": (
        "Also for an expired login, a wrong key or a fault", "Auch bei abgelaufener Anmeldung, falschem Key oder Störung", "Aussi si la connexion expire, si la clé est fausse ou en cas de panne", "También si caduca la sesión, falla la clave o hay una avería", "Anche per accesso scaduto, chiave errata o guasto", "Também com login vencido, chave errada ou falha",
        "Ook bij verlopen aanmelding, verkeerde sleutel of storing", "Także przy wygasłym logowaniu, złym kluczu lub awarii", "Также при истёкшем входе, неверном ключе или сбое", "Також при простроченому вході, хибному ключі чи збої", "Oturum süresi dolunca, anahtar yanlışsa veya arızada da", "ログイン切れ、キーの誤り、障害のときも",
        "登录过期、密钥错误或故障时也通知", "登入過期、金鑰錯誤或故障時也通知", "로그인 만료, 잘못된 키, 장애일 때도", "أيضًا عند انتهاء تسجيل الدخول أو خطأ المفتاح أو العطل", "लॉगिन खत्म, गलत कुंजी या खराबी पर भी"),
    "sc_tell_none": (
        "Never", "Nie", "Jamais", "Nunca", "Mai", "Nunca", "Nooit", "Nigdy", "Никогда", "Ніколи", "Hiçbir zaman", "通知しない", "从不", "從不", "안 함", "أبدًا", "कभी नहीं"),
    "sc_well": (
        "Also say when it works again", "Auch melden, wenn es wieder geht", "Dire aussi quand cela refonctionne", "Avisar también cuando vuelva a funcionar", "Avvisa anche quando funziona di nuovo", "Avisar também quando voltar a funcionar", "Ook melden als het weer werkt", "Powiadom też, gdy znów działa", "Сообщать и когда снова работает", "Повідомляти й коли знову працює",
        "Yeniden çalışınca da haber ver", "元に戻ったときも知らせる", "恢复正常时也通知", "恢復正常時也通知", "다시 될 때도 알림", "أخبرني أيضًا عندما يعود للعمل", "फिर से चलने पर भी बताएँ"),
    "sc_sure": (
        "Report only after so many looks in a row", "Erst melden nach so vielen Prüfungen hintereinander", "Signaler seulement après ce nombre de contrôles de suite", "Avisar solo tras tantas revisiones seguidas", "Segnala solo dopo tanti controlli di fila", "Avisar só após tantas verificações seguidas", "Pas melden na zoveel controles op rij", "Zgłaszaj dopiero po tylu kontrolach z rzędu", "Сообщать только после стольких проверок подряд",
        "Повідомляти лише після стількох перевірок поспіль", "Ancak art arda bu kadar kontrolden sonra bildir", "連続何回で知らせるか", "连续多少次后才通知", "連續多少次後才通知", "연속 몇 번 뒤에 알릴지", "أبلغ فقط بعد هذا العدد من الفحوص المتتالية", "लगातार इतनी जाँचों के बाद ही बताएँ"),
    "sc_sure_hint": (
        "If something looks different, the program asks again after an hour. That way a short hiccup at Steam does not wake you up.",
        "Sieht etwas anders aus, fragt das Programm nach einer Stunde noch einmal. So weckt dich kein kurzer Schluckauf bei Steam.",
        "Si quelque chose paraît différent, le programme redemande au bout d'une heure. Ainsi, un petit hoquet de Steam ne vous réveille pas.",
        "Si algo parece distinto, el programa vuelve a preguntar al cabo de una hora. Así no te despierta un simple hipo de Steam.",
        "Se qualcosa sembra diverso, il programma richiede dopo un'ora. Così un breve singhiozzo di Steam non ti sveglia.",
        "Se algo parecer diferente, o programa pergunta de novo depois de uma hora. Assim um soluço do Steam não acorda você.",
        "Lijkt er iets anders, dan vraagt het programma het na een uur opnieuw. Zo maakt een korte hik bij Steam je niet wakker.",
        "Gdy coś wygląda inaczej, program pyta ponownie po godzinie. Dzięki temu krótka czkawka Steam cię nie obudzi.",
        "Если что-то выглядит иначе, программа спросит снова через час. Так короткая икота Steam вас не разбудит.",
        "Якщо щось виглядає інакше, програма запитає знову за годину. Так коротка гикавка Steam вас не розбудить.",
        "Bir şey farklı görünürse program bir saat sonra yeniden sorar. Böylece Steam'in kısa bir hıçkırığı sizi uyandırmaz.",
        "何かが違って見えたら、1 時間後にもう一度尋ねます。Steam のちょっとしたしゃっくりで起こされることはありません。",
        "如果看起来有变化，程序会在一小时后再问一次。这样 Steam 打个嗝不会把您吵醒。",
        "如果看起來有變化，程式會在一小時後再問一次。這樣 Steam 打個嗝不會把您吵醒。",
        "뭔가 달라 보이면 한 시간 뒤 다시 묻습니다. 그래서 Steam의 짧은 딸꾹질에 깨지 않습니다.",
        "إذا بدا شيء مختلفًا، يسأل البرنامج مجددًا بعد ساعة. وهكذا لا توقظك حازوقة قصيرة لدى Steam.",
        "कुछ अलग दिखे तो प्रोग्राम एक घंटे बाद फिर पूछता है। इससे Steam की छोटी सी हिचकी आपको नहीं जगाती।"),
    "sc_slow": (
        "An answer counts as slow from (seconds, 0 = never)", "Eine Antwort gilt als langsam ab (Sekunden, 0 = nie)", "Une réponse est lente à partir de (secondes, 0 = jamais)", "Una respuesta es lenta desde (segundos, 0 = nunca)", "Una risposta è lenta da (secondi, 0 = mai)", "Uma resposta é lenta a partir de (segundos, 0 = nunca)",
        "Een antwoord is traag vanaf (seconden, 0 = nooit)", "Odpowiedź jest wolna od (sekundy, 0 = nigdy)", "Ответ считается медленным от (секунды, 0 = никогда)", "Відповідь вважається повільною від (секунди, 0 = ніколи)", "Bir yanıt şundan itibaren yavaş sayılır (saniye, 0 = hiç)", "遅いとみなす秒数（0 = なし）", "回答超过多少秒算慢（0 = 从不）",
        "回答超過多少秒算慢（0 = 從不）", "느린 답으로 볼 시간(초, 0 = 안 함)", "تُعد الإجابة بطيئة من (ثوانٍ، 0 = أبدًا)", "जवाब धीमा माना जाए (सेकंड से, 0 = कभी नहीं)"),
    "sc_pause": (
        "Pause between two questions (seconds)", "Pause zwischen zwei Fragen (Sekunden)", "Pause entre deux questions (secondes)", "Pausa entre dos preguntas (segundos)", "Pausa tra due domande (secondi)", "Pausa entre duas perguntas (segundos)", "Pauze tussen twee vragen (seconden)", "Przerwa między pytaniami (sekundy)", "Пауза между вопросами (секунды)",
        "Пауза між запитаннями (секунди)", "İki soru arasındaki ara (saniye)", "質問の間隔（秒）", "两个问题之间的间隔（秒）", "兩個問題之間的間隔（秒）", "질문 사이 간격(초)", "استراحة بين سؤالين (ثوانٍ)", "दो सवालों के बीच रुकना (सेकंड)"),
    "sc_probes": (
        "What to ask Steam", "Wonach Steam gefragt wird", "Questions à poser à Steam", "Qué preguntar a Steam", "Cosa chiedere a Steam", "O que perguntar ao Steam", "Wat aan Steam wordt gevraagd", "O co pytać Steam", "О чём спрашивать Steam", "Про що запитувати Steam", "Steam'e ne sorulsun", "Steam に尋ねること", "向 Steam 询问的内容", "向 Steam 詢問的內容", "Steam에 물을 것", "ما يُسأل عنه Steam", "Steam से क्या पूछा जाए"),
    "sc_msg_bad": (
        "Steam answers differently than before: {names}. This may stay empty for now: {uses}.", "Steam antwortet anders als bisher: {names}. Das bleibt vielleicht erst einmal leer: {uses}.", "Steam répond autrement qu'avant : {names}. Ceci peut rester vide pour l'instant : {uses}.", "Steam responde de otra forma que antes: {names}. Esto puede quedarse vacío por ahora: {uses}.",
        "Steam risponde diversamente da prima: {names}. Questo può restare vuoto per ora: {uses}.", "O Steam responde diferente de antes: {names}. Isto pode ficar vazio por enquanto: {uses}.", "Steam antwoordt anders dan voorheen: {names}. Dit blijft voorlopig misschien leeg: {uses}.", "Steam odpowiada inaczej niż dotąd: {names}. To może na razie pozostać puste: {uses}.",
        "Steam отвечает не так, как раньше: {names}. Пока может оставаться пустым: {uses}.", "Steam відповідає не так, як раніше: {names}. Поки може лишатися порожнім: {uses}.", "Steam eskisinden farklı yanıt veriyor: {names}. Şimdilik boş kalabilecekler: {uses}.", "Steam の答えが以前と違います: {names}。しばらく空のままかもしれない機能: {uses}。",
        "Steam 的回答与以前不同：{names}。以下功能可能暂时为空：{uses}。", "Steam 的回答與以前不同：{names}。以下功能可能暫時為空：{uses}。", "Steam의 답이 전과 다릅니다: {names}. 당분간 비어 있을 수 있는 기능: {uses}.", "يجيب Steam بشكل مختلف عن السابق: {names}. قد يبقى هذا فارغًا مؤقتًا: {uses}.", "Steam पहले से अलग जवाब दे रहा है: {names}। यह फ़िलहाल खाली रह सकता है: {uses}।"),
    "sc_msg_fine": (
        "Works again: {names}.", "Geht wieder: {names}.", "Fonctionne de nouveau : {names}.", "Vuelve a funcionar: {names}.", "Funziona di nuovo: {names}.", "Voltou a funcionar: {names}.", "Werkt weer: {names}.", "Znów działa: {names}.", "Снова работает: {names}.", "Знову працює: {names}.", "Yeniden çalışıyor: {names}.", "元に戻りました: {names}。",
        "已恢复正常：{names}。", "已恢復正常：{names}。", "다시 작동합니다: {names}.", "يعمل من جديد: {names}.", "फिर से चल रहा है: {names}।"),
    "ph_check": (
        "Phones may see the Steam check", "Handys dürfen den Steam-Check sehen", "Les téléphones peuvent voir le contrôle de Steam", "Los móviles pueden ver la revisión de Steam", "I telefoni possono vedere il controllo di Steam", "Celulares podem ver a verificação do Steam", "Telefoons mogen de Steam-check zien", "Telefony mogą widzieć kontrolę Steam",
        "Телефоны могут видеть проверку Steam", "Телефони можуть бачити перевірку Steam", "Telefonlar Steam kontrolünü görebilir", "スマホで Steam チェックを見られる", "手机可以查看 Steam 检查", "手機可以查看 Steam 檢查", "휴대폰에서 Steam 점검 보기", "يمكن للهواتف رؤية فحص Steam", "फ़ोन Steam जाँच देख सकते हैं"),
    "ph_check_hint": (
        "The page only shows which answers are as expected, never what stands in them.", "Die Seite zeigt nur, welche Antworten wie erwartet sind, nie, was darin steht.", "La page montre seulement quelles réponses sont conformes, jamais leur contenu.", "La página solo muestra qué respuestas son las esperadas, nunca lo que dicen.",
        "La pagina mostra solo quali risposte sono come previsto, mai cosa contengono.", "A página só mostra quais respostas estão como esperado, nunca o que dizem.", "De pagina toont alleen welke antwoorden zoals verwacht zijn, nooit wat erin staat.", "Strona pokazuje tylko, które odpowiedzi są zgodne z oczekiwaniami, nigdy ich treść.",
        "Страница показывает только, какие ответы соответствуют ожиданиям, но не их содержание.", "Сторінка показує лише, які відповіді очікувані, але не їхній зміст.", "Sayfa yalnızca hangi yanıtların beklendiği gibi olduğunu gösterir, içeriklerini asla göstermez.", "どの答えが想定どおりかだけを表示し、中身は表示しません。",
        "该页面只显示哪些回答符合预期，绝不显示其中内容。", "該頁面只顯示哪些回答符合預期，絕不顯示其中內容。", "어떤 답이 예상대로인지만 보여 주고 내용은 보여 주지 않습니다.", "تعرض الصفحة أي الإجابات متوقعة فقط، ولا تعرض محتواها أبدًا.", "पेज सिर्फ़ दिखाता है कि कौन से जवाब उम्मीद के मुताबिक हैं, उनमें क्या लिखा है यह कभी नहीं।"),
    "ph_no_check": (
        "This phone may not see the Steam check.", "Dieses Handy darf den Steam-Check nicht sehen.", "Ce téléphone ne peut pas voir le contrôle de Steam.", "Este móvil no puede ver la revisión de Steam.", "Questo telefono non può vedere il controllo di Steam.", "Este celular não pode ver a verificação do Steam.", "Deze telefoon mag de Steam-check niet zien.",
        "Ten telefon nie może widzieć kontroli Steam.", "Этому телефону не разрешено видеть проверку Steam.", "Цьому телефону не дозволено бачити перевірку Steam.", "Bu telefon Steam kontrolünü göremez.", "このスマホでは Steam チェックを見られません。", "此手机不能查看 Steam 检查。", "此手機不能查看 Steam 檢查。", "이 휴대폰은 Steam 점검을 볼 수 없습니다.",
        "لا يُسمح لهذا الهاتف برؤية فحص Steam.", "यह फ़ोन Steam जाँच नहीं देख सकता।"),
}

for _key, _row in _ROWS.items():
    if len(_row) != len(LANGS):
        raise ValueError(f"{_key}: {len(_row)} instead of {len(LANGS)} texts")

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
