"""Texts of the news on Discord, Telegram, Home Assistant or an own address (v4.9.8), in all 17 languages.

One row per key, in the order of ``LANGS``. Everything the push messages already say (``pp_…``) is taken from there.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "out_title": (
        "News to Discord, Telegram and more", "Meldungen an Discord, Telegram und mehr", "Messages vers Discord, Telegram et plus", "Avisos a Discord, Telegram y más",
        "Notizie su Discord, Telegram e altro", "Avisos no Discord, Telegram e mais", "Berichten naar Discord, Telegram en meer", "Wiadomości na Discord, Telegram i inne",
        "Сообщения в Discord, Telegram и другие", "Повідомлення в Discord, Telegram та інші", "Discord, Telegram ve daha fazlasına bildirim", "Discord・Telegram などへの通知",
        "发送消息到 Discord、Telegram 等", "傳送訊息到 Discord、Telegram 等", "Discord, Telegram 등으로 알림", "رسائل إلى Discord وTelegram وغيرهما", "Discord, Telegram आदि पर संदेश"),
    "out_hint": (
        "Everything is off until you switch it on, and you use accounts of your own; there is no shared service in between. Discord and Telegram can read what is sent there. Addresses and tokens are stored encrypted and never appear in the log.",
        "Alles ist aus, bis du es einschaltest, und du nutzt deine eigenen Zugänge; dazwischen sitzt kein gemeinsamer Dienst. Discord und Telegram können lesen, was dort ankommt. Adressen und Tokens werden verschlüsselt gespeichert und stehen nie im Protokoll.",
        "Tout est désactivé jusqu'à ce que vous l'activiez, et vous utilisez vos propres accès ; aucun service commun ne s'interpose. Discord et Telegram peuvent lire ce qui y est envoyé. Les adresses et les jetons sont enregistrés chiffrés et n'apparaissent jamais dans le journal.",
        "Todo está desactivado hasta que lo actives, y usas tus propios accesos; no hay ningún servicio común de por medio. Discord y Telegram pueden leer lo que se envía allí. Las direcciones y los tokens se guardan cifrados y nunca aparecen en el registro.",
        "Tutto è spento finché non lo attivi e usi i tuoi accessi; non c'è alcun servizio comune in mezzo. Discord e Telegram possono leggere ciò che viene inviato lì. Indirizzi e token sono salvati cifrati e non compaiono mai nel registro.",
        "Tudo fica desligado até você ligar, e você usa seus próprios acessos; não há nenhum serviço comum no meio. O Discord e o Telegram podem ler o que é enviado para lá. Endereços e tokens são guardados criptografados e nunca aparecem no registro.",
        "Alles staat uit totdat je het aanzet, en je gebruikt je eigen toegang; er zit geen gedeelde dienst tussen. Discord en Telegram kunnen lezen wat daar aankomt. Adressen en tokens worden versleuteld opgeslagen en staan nooit in het logboek.",
        "Wszystko jest wyłączone, dopóki tego nie włączysz, i używasz własnych dostępów; pośrodku nie ma żadnej wspólnej usługi. Discord i Telegram mogą czytać to, co tam trafia. Adresy i tokeny są zapisywane w postaci zaszyfrowanej i nigdy nie pojawiają się w dzienniku.",
        "Всё выключено, пока вы не включите, и используются ваши собственные доступы; общего сервиса между ними нет. Discord и Telegram могут читать то, что туда приходит. Адреса и токены хранятся зашифрованными и никогда не попадают в журнал.",
        "Усе вимкнено, доки ви не ввімкнете, і використовуються ваші власні доступи; спільного сервісу між ними немає. Discord і Telegram можуть читати те, що туди надходить. Адреси й токени зберігаються зашифрованими й ніколи не потрапляють до журналу.",
        "Siz açana kadar her şey kapalıdır ve kendi erişimlerinizi kullanırsınız; arada ortak bir hizmet yoktur. Discord ve Telegram oraya gönderilenleri okuyabilir. Adresler ve belirteçler şifreli saklanır, günlükte asla görünmez.",
        "自分でオンにするまですべてオフで、自分のアカウントを使います。間に共有サービスはありません。Discord と Telegram は届いた内容を読むことができます。アドレスとトークンは暗号化して保存され、ログには決して出ません。",
        "在你开启之前全部关闭，并且使用你自己的账号，中间没有任何公共服务。Discord 和 Telegram 能读取发送到那里的内容。地址和令牌加密保存，绝不会出现在日志中。",
        "在你開啟之前全部關閉，並且使用你自己的帳號，中間沒有任何公共服務。Discord 和 Telegram 能讀取傳送到那裡的內容。位址和權杖加密儲存，絕不會出現在記錄中。",
        "직접 켜기 전까지는 모두 꺼져 있고, 본인의 계정을 사용하며, 중간에 공용 서비스가 없습니다. Discord와 Telegram은 그곳으로 보낸 내용을 읽을 수 있습니다. 주소와 토큰은 암호화되어 저장되며 로그에 절대 나타나지 않습니다.",
        "كل شيء متوقف حتى تشغّله، وتستخدم حساباتك الخاصة، ولا توجد خدمة مشتركة في الوسط. يستطيع Discord وTelegram قراءة ما يُرسل إليهما. تُحفظ العناوين والرموز مشفّرة ولا تظهر أبدًا في السجل.",
        "जब तक आप चालू न करें, सब बंद रहता है, और आप अपने ही खाते इस्तेमाल करते हैं; बीच में कोई साझा सेवा नहीं है। Discord और Telegram वहाँ भेजी गई बातें पढ़ सकते हैं। पते और टोकन एन्क्रिप्ट करके रखे जाते हैं और लॉग में कभी नहीं दिखते।"),
    "out_discord": ("Discord",) * 17,
    "out_telegram": ("Telegram",) * 17,
    "out_home": ("Home Assistant",) * 17,
    "out_web": (
        "Your own address (webhook)", "Eigene Adresse (Webhook)", "Votre propre adresse (webhook)", "Tu propia dirección (webhook)", "Un tuo indirizzo (webhook)", "Seu próprio endereço (webhook)",
        "Eigen adres (webhook)", "Własny adres (webhook)", "Свой адрес (вебхук)", "Власна адреса (вебхук)", "Kendi adresiniz (webhook)", "自分のアドレス（Webhook）", "自己的地址（Webhook）", "自己的位址（Webhook）",
        "내 주소(웹훅)", "عنوانك الخاص (Webhook)", "आपका अपना पता (वेबहुक)"),
    "out_on": (
        "Send news here", "Meldungen hierhin schicken", "Envoyer les messages ici", "Enviar avisos aquí", "Invia qui le notizie", "Enviar avisos para cá", "Berichten hierheen sturen",
        "Wysyłaj wiadomości tutaj", "Отправлять сообщения сюда", "Надсилати повідомлення сюди", "Bildirimleri buraya gönder", "ここに通知を送る", "将消息发送到这里", "將訊息傳送到這裡", "여기로 알림 보내기",
        "إرسال الرسائل إلى هنا", "संदेश यहाँ भेजें"),
    "out_silent": (
        "Always arrive without a sound", "Immer ohne Ton ankommen", "Toujours arriver sans son", "Llegar siempre sin sonido", "Arrivano sempre senza suono", "Chegar sempre sem som", "Altijd zonder geluid aankomen",
        "Zawsze przychodzą bez dźwięku", "Всегда приходят без звука", "Завжди надходять без звуку", "Her zaman sessiz gelsin", "常に音なしで届く", "始终静音送达", "一律靜音送達", "항상 소리 없이 도착", "تصل دائمًا بلا صوت", "हमेशा बिना आवाज़ के आएँ"),
    "out_alive": (
        "Sign of life every (minutes, 0 = none)", "Lebenszeichen alle (Minuten, 0 = keins)", "Signe de vie toutes les (minutes, 0 = aucun)", "Señal de vida cada (minutos, 0 = ninguna)", "Segno di vita ogni (minuti, 0 = nessuno)",
        "Sinal de vida a cada (minutos, 0 = nenhum)", "Levensteken elke (minuten, 0 = geen)", "Znak życia co (minuty, 0 = brak)", "Сигнал жизни каждые (минут, 0 = нет)", "Сигнал життя кожні (хвилин, 0 = немає)",
        "Yaşam belirtisi aralığı (dakika, 0 = yok)", "生存信号の間隔（分、0 = なし）", "存活信号间隔（分钟，0 = 无）", "存活訊號間隔（分鐘，0 = 無）", "생존 신호 간격(분, 0 = 없음)", "إشارة حياة كل (دقائق، 0 = بلا)", "जीवित होने का संकेत हर (मिनट, 0 = नहीं)"),
    "out_missing": (
        "Not set up yet: fill in the fields above", "Noch nicht eingerichtet: Bitte die Felder oben ausfüllen", "Pas encore configuré : remplissez les champs ci-dessus", "Aún sin configurar: rellena los campos de arriba",
        "Non ancora configurato: compila i campi qui sopra", "Ainda não configurado: preencha os campos acima", "Nog niet ingesteld: vul de velden hierboven in", "Jeszcze nie skonfigurowano: wypełnij pola powyżej",
        "Ещё не настроено: заполните поля выше", "Ще не налаштовано: заповніть поля вище", "Henüz ayarlanmadı: yukarıdaki alanları doldurun", "未設定です：上の欄に入力してください", "尚未设置：请填写上面的字段", "尚未設定：請填寫上方的欄位",
        "아직 설정되지 않음: 위의 칸을 채우세요", "لم يُضبط بعد: املأ الحقول أعلاه", "अभी सेट नहीं है: ऊपर के खाने भरें"),
    "out_discord_steps": (
        "1. In Discord: right-click your channel → Edit Channel → Integrations → Webhooks → New Webhook.\n2. Copy the webhook URL and paste it above.\n3. Send a test, then switch it on.",
        "1. In Discord: Rechtsklick auf deinen Kanal → Kanal bearbeiten → Integrationen → Webhooks → Neuer Webhook.\n2. Webhook-URL kopieren und oben einfügen.\n3. Test schicken, dann einschalten.",
        "1. Dans Discord : clic droit sur votre salon → Modifier le salon → Intégrations → Webhooks → Nouveau webhook.\n2. Copiez l'URL du webhook et collez-la ci-dessus.\n3. Envoyez un test, puis activez.",
        "1. En Discord: clic derecho en tu canal → Editar canal → Integraciones → Webhooks → Nuevo webhook.\n2. Copia la URL del webhook y pégala arriba.\n3. Envía una prueba y luego actívalo.",
        "1. In Discord: clic destro sul tuo canale → Modifica canale → Integrazioni → Webhook → Nuovo webhook.\n2. Copia l'URL del webhook e incollalo qui sopra.\n3. Invia una prova, poi attiva.",
        "1. No Discord: clique com o botão direito no seu canal → Editar canal → Integrações → Webhooks → Novo webhook.\n2. Copie a URL do webhook e cole acima.\n3. Envie um teste e depois ligue.",
        "1. In Discord: klik met rechts op je kanaal → Kanaal bewerken → Integraties → Webhooks → Nieuwe webhook.\n2. Kopieer de webhook-URL en plak die hierboven.\n3. Stuur een test en zet het daarna aan.",
        "1. W Discordzie: kliknij kanał prawym przyciskiem → Edytuj kanał → Integracje → Webhooki → Nowy webhook.\n2. Skopiuj adres URL webhooka i wklej go powyżej.\n3. Wyślij test, a potem włącz.",
        "1. В Discord: правый щелчок по каналу → Настроить канал → Интеграции → Вебхуки → Новый вебхук.\n2. Скопируйте URL вебхука и вставьте выше.\n3. Отправьте проверку, затем включите.",
        "1. У Discord: клацніть канал правою кнопкою → Редагувати канал → Інтеграції → Вебхуки → Новий вебхук.\n2. Скопіюйте URL вебхука та вставте вище.\n3. Надішліть перевірку, потім увімкніть.",
        "1. Discord'da: kanalınıza sağ tıklayın → Kanalı Düzenle → Entegrasyonlar → Webhook'lar → Yeni Webhook.\n2. Webhook URL'sini kopyalayıp yukarıya yapıştırın.\n3. Bir deneme gönderin, sonra açın.",
        "1. Discord で自分のチャンネルを右クリック → チャンネルの編集 → 連携サービス → ウェブフック → 新しいウェブフック。\n2. ウェブフック URL をコピーして上に貼り付けます。\n3. テストを送り、オンにします。",
        "1. 在 Discord 中：右键点击你的频道 → 编辑频道 → 整合 → Webhook → 新 Webhook。\n2. 复制 Webhook URL 并粘贴到上面。\n3. 发送测试，然后开启。",
        "1. 在 Discord 中：以右鍵點選你的頻道 → 編輯頻道 → 整合 → Webhook → 新 Webhook。\n2. 複製 Webhook 網址並貼到上方。\n3. 傳送測試，然後開啟。",
        "1. Discord에서 채널을 마우스 오른쪽 버튼으로 클릭 → 채널 편집 → 연동 → 웹후크 → 새 웹후크.\n2. 웹후크 URL을 복사해 위에 붙여 넣습니다.\n3. 테스트를 보낸 뒤 켭니다.",
        "1. في Discord: انقر بالزر الأيمن على قناتك ← تعديل القناة ← التكاملات ← Webhooks ← Webhook جديد.\n2. انسخ عنوان Webhook والصقه أعلاه.\n3. أرسل اختبارًا ثم شغّله.",
        "1. Discord में: अपने चैनल पर राइट-क्लिक → चैनल संपादित करें → इंटीग्रेशन → वेबहुक → नया वेबहुक।\n2. वेबहुक URL कॉपी करके ऊपर चिपकाएँ।\n3. एक टेस्ट भेजें, फिर चालू करें।"),
    "out_discord_url": (
        "Webhook URL (keep it secret)", "Webhook-URL (geheim halten)", "URL du webhook (à garder secrète)", "URL del webhook (mantenla en secreto)", "URL del webhook (tienilo segreto)", "URL do webhook (mantenha em segredo)",
        "Webhook-URL (geheim houden)", "Adres URL webhooka (trzymaj w tajemnicy)", "URL вебхука (храните в секрете)", "URL вебхука (тримайте в таємниці)", "Webhook URL'si (gizli tutun)", "ウェブフック URL（秘密に）", "Webhook URL（请保密）",
        "Webhook 網址（請保密）", "웹후크 URL(비밀로 유지)", "عنوان Webhook (أبقه سريًا)", "वेबहुक URL (गुप्त रखें)"),
    "out_discord_card": (
        "As a coloured card instead of plain text", "Als farbige Karte statt als einfacher Text", "Sous forme de carte colorée plutôt que de texte simple", "Como tarjeta de color en vez de texto simple", "Come scheda colorata invece di testo semplice",
        "Como cartão colorido em vez de texto simples", "Als gekleurde kaart in plaats van gewone tekst", "Jako kolorowa karta zamiast zwykłego tekstu", "Цветной карточкой вместо простого текста", "Кольоровою карткою замість простого тексту",
        "Düz metin yerine renkli kart olarak", "ただの文字ではなく色付きカードで", "以彩色卡片代替纯文本", "以彩色卡片取代純文字", "일반 텍스트 대신 색상 카드로", "كبطاقة ملوّنة بدل النص العادي", "सादे पाठ की जगह रंगीन कार्ड के रूप में"),
    "out_telegram_steps": (
        "1. In Telegram, write /newbot to @BotFather, pick a name and paste the token above.\n2. Open your new bot, tap Start and write it anything.\n3. Press “Find my chat”, send a test, then switch it on.",
        "1. In Telegram an @BotFather „/newbot“ schreiben, einen Namen aussuchen und das Token oben einfügen.\n2. Deinen neuen Bot öffnen, auf Start tippen und ihm irgendetwas schreiben.\n3. „Meinen Chat finden“ drücken, Test schicken, dann einschalten.",
        "1. Dans Telegram, écrivez /newbot à @BotFather, choisissez un nom et collez le jeton ci-dessus.\n2. Ouvrez votre nouveau bot, touchez Démarrer et écrivez-lui n'importe quoi.\n3. Appuyez sur « Trouver mon chat », envoyez un test, puis activez.",
        "1. En Telegram, escribe /newbot a @BotFather, elige un nombre y pega el token arriba.\n2. Abre tu bot nuevo, toca Iniciar y escríbele cualquier cosa.\n3. Pulsa «Buscar mi chat», envía una prueba y luego actívalo.",
        "1. In Telegram scrivi /newbot a @BotFather, scegli un nome e incolla il token qui sopra.\n2. Apri il tuo nuovo bot, tocca Avvia e scrivigli qualcosa.\n3. Premi «Trova la mia chat», invia una prova, poi attiva.",
        "1. No Telegram, escreva /newbot para @BotFather, escolha um nome e cole o token acima.\n2. Abra seu novo bot, toque em Iniciar e escreva qualquer coisa.\n3. Aperte “Encontrar meu chat”, envie um teste e depois ligue.",
        "1. Schrijf in Telegram /newbot aan @BotFather, kies een naam en plak het token hierboven.\n2. Open je nieuwe bot, tik op Start en schrijf er iets aan.\n3. Druk op ‘Mijn chat zoeken’, stuur een test en zet het daarna aan.",
        "1. W Telegramie napisz /newbot do @BotFather, wybierz nazwę i wklej token powyżej.\n2. Otwórz nowego bota, dotknij Start i napisz do niego cokolwiek.\n3. Naciśnij „Znajdź mój czat”, wyślij test, a potem włącz.",
        "1. В Telegram напишите @BotFather команду /newbot, выберите имя и вставьте токен выше.\n2. Откройте нового бота, нажмите «Старт» и напишите ему что угодно.\n3. Нажмите «Найти мой чат», отправьте проверку, затем включите.",
        "1. У Telegram напишіть @BotFather команду /newbot, виберіть ім'я та вставте токен вище.\n2. Відкрийте нового бота, натисніть «Старт» і напишіть йому будь-що.\n3. Натисніть «Знайти мій чат», надішліть перевірку, потім увімкніть.",
        "1. Telegram'da @BotFather'a /newbot yazın, bir ad seçin ve belirteci yukarıya yapıştırın.\n2. Yeni botunuzu açın, Başlat'a dokunun ve herhangi bir şey yazın.\n3. “Sohbetimi bul”a basın, bir deneme gönderin, sonra açın.",
        "1. Telegram で @BotFather に /newbot と送り、名前を決めて、トークンを上に貼り付けます。\n2. 新しいボットを開き、「開始」をタップして何か書き込みます。\n3. 「自分のチャットを探す」を押し、テストを送ってからオンにします。",
        "1. 在 Telegram 中向 @BotFather 发送 /newbot，选择名称，并把令牌粘贴到上面。\n2. 打开你的新机器人，点按“开始”，随便写点什么。\n3. 点击“查找我的聊天”，发送测试，然后开启。",
        "1. 在 Telegram 中向 @BotFather 傳送 /newbot，選擇名稱，並把權杖貼到上方。\n2. 開啟你的新機器人，點按「開始」，隨便寫點什麼。\n3. 點選「尋找我的聊天」，傳送測試，然後開啟。",
        "1. Telegram에서 @BotFather에게 /newbot을 보내고 이름을 정한 뒤 토큰을 위에 붙여 넣습니다.\n2. 새 봇을 열고 시작을 누른 다음 아무 말이나 씁니다.\n3. “내 채팅 찾기”를 누르고 테스트를 보낸 뒤 켭니다.",
        "1. في Telegram اكتب ‎/newbot إلى ‎@BotFather واختر اسمًا والصق الرمز أعلاه.\n2. افتح البوت الجديد واضغط «ابدأ» واكتب له أي شيء.\n3. اضغط «ابحث عن محادثتي» وأرسل اختبارًا ثم شغّله.",
        "1. Telegram में @BotFather को /newbot लिखें, नाम चुनें और टोकन ऊपर चिपकाएँ।\n2. अपना नया बॉट खोलें, Start दबाएँ और उसे कुछ भी लिखें।\n3. “मेरी चैट खोजें” दबाएँ, एक टेस्ट भेजें, फिर चालू करें।"),
    "out_telegram_token": (
        "Token of your bot", "Token deines Bots", "Jeton de votre bot", "Token de tu bot", "Token del tuo bot", "Token do seu bot", "Token van je bot", "Token twojego bota", "Токен вашего бота", "Токен вашого бота", "Botunuzun belirteci",
        "ボットのトークン", "你的机器人的令牌", "你的機器人的權杖", "봇 토큰", "رمز البوت الخاص بك", "आपके बॉट का टोकन"),
    "out_telegram_chat": (
        "Number of the chat or @channel", "Nummer des Chats oder @Kanal", "Numéro du chat ou @canal", "Número del chat o @canal", "Numero della chat o @canale", "Número do chat ou @canal", "Nummer van de chat of @kanaal", "Numer czatu lub @kanał",
        "Номер чата или @канал", "Номер чату або @канал", "Sohbet numarası veya @kanal", "チャットの番号または @チャンネル", "聊天编号或 @频道", "聊天編號或 @頻道", "채팅 번호 또는 @채널", "رقم المحادثة أو ‎@القناة", "चैट का नंबर या @चैनल"),
    "out_telegram_topic": (
        "Topic of a group (number, 0 = none)", "Thema einer Gruppe (Nummer, 0 = keins)", "Sujet d'un groupe (numéro, 0 = aucun)", "Tema de un grupo (número, 0 = ninguno)", "Argomento di un gruppo (numero, 0 = nessuno)", "Tópico de um grupo (número, 0 = nenhum)",
        "Onderwerp van een groep (nummer, 0 = geen)", "Temat grupy (numer, 0 = brak)", "Тема группы (номер, 0 = нет)", "Тема групи (номер, 0 = немає)", "Grup konusu (numara, 0 = yok)", "グループのトピック（番号、0 = なし）", "群组话题（编号，0 = 无）",
        "群組主題（編號，0 = 無）", "그룹 주제(번호, 0 = 없음)", "موضوع في مجموعة (رقم، 0 = بلا)", "समूह का विषय (नंबर, 0 = नहीं)"),
    "out_telegram_find": (
        "Find my chat", "Meinen Chat finden", "Trouver mon chat", "Buscar mi chat", "Trova la mia chat", "Encontrar meu chat", "Mijn chat zoeken", "Znajdź mój czat", "Найти мой чат", "Знайти мій чат", "Sohbetimi bul", "自分のチャットを探す", "查找我的聊天",
        "尋找我的聊天", "내 채팅 찾기", "ابحث عن محادثتي", "मेरी चैट खोजें"),
    "out_telegram_found": (
        "Found: {name}. Now send a test.", "Gefunden: {name}. Jetzt einen Test schicken.", "Trouvé : {name}. Envoyez maintenant un test.", "Encontrado: {name}. Ahora envía una prueba.", "Trovata: {name}. Ora invia una prova.", "Encontrado: {name}. Agora envie um teste.",
        "Gevonden: {name}. Stuur nu een test.", "Znaleziono: {name}. Teraz wyślij test.", "Найдено: {name}. Теперь отправьте проверку.", "Знайдено: {name}. Тепер надішліть перевірку.", "Bulundu: {name}. Şimdi bir deneme gönderin.", "見つかりました：{name}。テストを送ってください。",
        "已找到：{name}。现在发送测试。", "已找到：{name}。現在傳送測試。", "찾음: {name}. 이제 테스트를 보내세요.", "وُجدت: {name}. أرسل الآن اختبارًا.", "मिल गया: {name}। अब एक टेस्ट भेजें।"),
    "out_telegram_none": (
        "Nobody has written to the bot yet. Open it in Telegram, tap Start, write anything and try again.", "Dem Bot hat noch niemand geschrieben. Öffne ihn in Telegram, tippe auf Start, schreib irgendetwas und versuch es noch einmal.",
        "Personne n'a encore écrit au bot. Ouvrez-le dans Telegram, touchez Démarrer, écrivez quelque chose et réessayez.", "Nadie ha escrito aún al bot. Ábrelo en Telegram, toca Iniciar, escribe algo e inténtalo de nuevo.",
        "Nessuno ha ancora scritto al bot. Aprilo in Telegram, tocca Avvia, scrivi qualcosa e riprova.", "Ninguém escreveu ao bot ainda. Abra-o no Telegram, toque em Iniciar, escreva algo e tente de novo.",
        "Nog niemand heeft de bot geschreven. Open hem in Telegram, tik op Start, schrijf iets en probeer het opnieuw.", "Nikt jeszcze nie napisał do bota. Otwórz go w Telegramie, dotknij Start, napisz cokolwiek i spróbuj ponownie.",
        "Боту ещё никто не писал. Откройте его в Telegram, нажмите «Старт», напишите что-нибудь и повторите.", "Боту ще ніхто не писав. Відкрийте його в Telegram, натисніть «Старт», напишіть будь-що та повторіть.",
        "Bota henüz kimse yazmadı. Telegram'da açın, Başlat'a dokunun, bir şey yazın ve yeniden deneyin.", "まだ誰もボットに書き込んでいません。Telegram でボットを開き、「開始」をタップして何か書き、もう一度お試しください。",
        "还没有人给机器人写过消息。在 Telegram 中打开它，点按“开始”，写点什么，然后重试。", "還沒有人寫訊息給機器人。在 Telegram 中開啟它，點按「開始」，寫點什麼，然後再試一次。",
        "아직 아무도 봇에게 글을 쓰지 않았습니다. Telegram에서 봇을 열고 시작을 누른 뒤 아무 말이나 쓰고 다시 시도하세요.", "لم يكتب أحد إلى البوت بعد. افتحه في Telegram واضغط «ابدأ» واكتب أي شيء ثم حاول مجددًا.",
        "अभी तक किसी ने बॉट को नहीं लिखा। उसे Telegram में खोलें, Start दबाएँ, कुछ लिखें और फिर कोशिश करें।"),
    "out_home_steps": (
        "1. In Home Assistant, open your profile → Security → create a long-lived access token and paste it above. The way “webhook” needs no token, only the ID of the webhook trigger.\n2. Send a test, then switch it on.\nAs an event (steam_idle_message) or webhook, your automations can react to kind, title and text.",
        "1. In Home Assistant dein Profil öffnen → Sicherheit → langlebiges Zugriffstoken erstellen und oben einfügen. Der Weg „Webhook“ braucht kein Token, nur die ID des Webhook-Auslösers.\n2. Test schicken, dann einschalten.\nAls Ereignis (steam_idle_message) oder Webhook können deine Automationen auf kind, title und text reagieren.",
        "1. Dans Home Assistant, ouvrez votre profil → Sécurité → créez un jeton d'accès longue durée et collez-le ci-dessus. La voie « webhook » n'a pas besoin de jeton, seulement de l'ID du déclencheur webhook.\n2. Envoyez un test, puis activez.\nEn tant qu'événement (steam_idle_message) ou webhook, vos automatisations peuvent réagir à kind, title et text.",
        "1. En Home Assistant, abre tu perfil → Seguridad → crea un token de acceso de larga duración y pégalo arriba. La vía «webhook» no necesita token, solo el ID del disparador webhook.\n2. Envía una prueba y luego actívalo.\nComo evento (steam_idle_message) o webhook, tus automatizaciones pueden reaccionar a kind, title y text.",
        "1. In Home Assistant apri il tuo profilo → Sicurezza → crea un token di accesso a lunga durata e incollalo qui sopra. La via «webhook» non richiede token, solo l'ID del trigger webhook.\n2. Invia una prova, poi attiva.\nCome evento (steam_idle_message) o webhook, le tue automazioni possono reagire a kind, title e text.",
        "1. No Home Assistant, abra seu perfil → Segurança → crie um token de acesso de longa duração e cole acima. O caminho “webhook” não precisa de token, só do ID do gatilho webhook.\n2. Envie um teste e depois ligue.\nComo evento (steam_idle_message) ou webhook, suas automações podem reagir a kind, title e text.",
        "1. Open in Home Assistant je profiel → Beveiliging → maak een langdurig toegangstoken en plak het hierboven. De weg ‘webhook’ heeft geen token nodig, alleen de ID van de webhook-trigger.\n2. Stuur een test en zet het daarna aan.\nAls gebeurtenis (steam_idle_message) of webhook kunnen je automatiseringen reageren op kind, title en text.",
        "1. W Home Assistant otwórz swój profil → Bezpieczeństwo → utwórz długoterminowy token dostępu i wklej go powyżej. Droga „webhook” nie wymaga tokenu, tylko ID wyzwalacza webhook.\n2. Wyślij test, a potem włącz.\nJako zdarzenie (steam_idle_message) lub webhook twoje automatyzacje mogą reagować na kind, title i text.",
        "1. В Home Assistant откройте свой профиль → Безопасность → создайте долгосрочный токен доступа и вставьте выше. Для пути «вебхук» токен не нужен, только ID вебхук-триггера.\n2. Отправьте проверку, затем включите.\nВ виде события (steam_idle_message) или вебхука ваши автоматизации могут реагировать на kind, title и text.",
        "1. У Home Assistant відкрийте свій профіль → Безпека → створіть довготривалий токен доступу та вставте вище. Для шляху «вебхук» токен не потрібен, лише ID вебхук-тригера.\n2. Надішліть перевірку, потім увімкніть.\nЯк подія (steam_idle_message) або вебхук ваші автоматизації можуть реагувати на kind, title і text.",
        "1. Home Assistant'ta profilinizi açın → Güvenlik → uzun ömürlü erişim belirteci oluşturup yukarıya yapıştırın. “Webhook” yolu belirteç istemez, yalnızca webhook tetikleyicisinin kimliğini ister.\n2. Bir deneme gönderin, sonra açın.\nOlay (steam_idle_message) veya webhook olarak otomasyonlarınız kind, title ve text alanlarına tepki verebilir.",
        "1. Home Assistant で自分のプロフィール → セキュリティ → 長期アクセストークンを作成し、上に貼り付けます。「Webhook」の場合はトークン不要で、Webhook トリガーの ID だけが必要です。\n2. テストを送り、オンにします。\nイベント（steam_idle_message）または Webhook なら、オートメーションが kind、title、text に反応できます。",
        "1. 在 Home Assistant 中打开你的个人资料 → 安全 → 创建长期访问令牌并粘贴到上面。“Webhook”方式不需要令牌，只需要 Webhook 触发器的 ID。\n2. 发送测试，然后开启。\n以事件（steam_idle_message）或 Webhook 发送时，你的自动化可以根据 kind、title 和 text 作出反应。",
        "1. 在 Home Assistant 中開啟你的個人資料 → 安全性 → 建立長期存取權杖並貼到上方。「Webhook」方式不需要權杖，只需要 Webhook 觸發器的 ID。\n2. 傳送測試，然後開啟。\n以事件（steam_idle_message）或 Webhook 傳送時，你的自動化可以依 kind、title 和 text 作出反應。",
        "1. Home Assistant에서 프로필 → 보안 → 장기 액세스 토큰을 만들어 위에 붙여 넣습니다. “웹훅” 방식은 토큰이 필요 없고 웹훅 트리거의 ID만 필요합니다.\n2. 테스트를 보낸 뒤 켭니다.\n이벤트(steam_idle_message)나 웹훅으로 보내면 자동화가 kind, title, text에 반응할 수 있습니다.",
        "1. في Home Assistant افتح ملفك الشخصي ← الأمان ← أنشئ رمز وصول طويل الأمد والصقه أعلاه. طريقة «Webhook» لا تحتاج إلى رمز، بل إلى معرّف مشغّل Webhook فقط.\n2. أرسل اختبارًا ثم شغّله.\nكحدث (steam_idle_message) أو Webhook تستطيع أتمتتك التفاعل مع kind وtitle وtext.",
        "1. Home Assistant में अपनी प्रोफ़ाइल → सुरक्षा खोलें, लंबी अवधि का एक्सेस टोकन बनाएँ और ऊपर चिपकाएँ। “वेबहुक” तरीके को टोकन नहीं, केवल वेबहुक ट्रिगर की ID चाहिए।\n2. एक टेस्ट भेजें, फिर चालू करें।\nइवेंट (steam_idle_message) या वेबहुक के रूप में आपके ऑटोमेशन kind, title और text पर प्रतिक्रिया कर सकते हैं।"),
    "out_home_url": (
        "Address of Home Assistant", "Adresse von Home Assistant", "Adresse de Home Assistant", "Dirección de Home Assistant", "Indirizzo di Home Assistant", "Endereço do Home Assistant", "Adres van Home Assistant", "Adres Home Assistant", "Адрес Home Assistant", "Адреса Home Assistant",
        "Home Assistant adresi", "Home Assistant のアドレス", "Home Assistant 的地址", "Home Assistant 的位址", "Home Assistant 주소", "عنوان Home Assistant", "Home Assistant का पता"),
    "out_home_way": (
        "Arrives as", "Kommt an als", "Arrive sous forme de", "Llega como", "Arriva come", "Chega como", "Komt aan als", "Przychodzi jako", "Приходит как", "Надходить як", "Geliş biçimi", "届く形", "送达形式", "送達形式", "도착 형태", "تصل بصفة", "किस रूप में पहुँचे"),
    "out_home_way_panel": (
        "Note in Home Assistant", "Hinweis in Home Assistant", "Notification dans Home Assistant", "Aviso en Home Assistant", "Avviso in Home Assistant", "Aviso no Home Assistant", "Melding in Home Assistant", "Powiadomienie w Home Assistant", "Уведомление в Home Assistant",
        "Сповіщення в Home Assistant", "Home Assistant içinde not", "Home Assistant 内の通知", "Home Assistant 内的通知", "Home Assistant 內的通知", "Home Assistant 안의 알림", "إشعار داخل Home Assistant", "Home Assistant में सूचना"),
    "out_home_way_notify": (
        "Message to a device (notify)", "Nachricht an ein Gerät (notify)", "Message à un appareil (notify)", "Mensaje a un dispositivo (notify)", "Messaggio a un dispositivo (notify)", "Mensagem para um aparelho (notify)", "Bericht naar een apparaat (notify)",
        "Wiadomość na urządzenie (notify)", "Сообщение на устройство (notify)", "Повідомлення на пристрій (notify)", "Bir cihaza ileti (notify)", "端末へのメッセージ（notify）", "发给设备的消息（notify）", "傳給裝置的訊息（notify）", "기기로 보내는 메시지(notify)",
        "رسالة إلى جهاز (notify)", "किसी डिवाइस पर संदेश (notify)"),
    "out_home_way_event": (
        "Event for automations", "Ereignis für Automationen", "Événement pour automatisations", "Evento para automatizaciones", "Evento per automazioni", "Evento para automações", "Gebeurtenis voor automatiseringen", "Zdarzenie dla automatyzacji", "Событие для автоматизаций",
        "Подія для автоматизацій", "Otomasyonlar için olay", "オートメーション用イベント", "供自动化使用的事件", "供自動化使用的事件", "자동화용 이벤트", "حدث للأتمتة", "ऑटोमेशन के लिए इवेंट"),
    "out_home_way_webhook": (
        "Webhook (without a token)", "Webhook (ohne Token)", "Webhook (sans jeton)", "Webhook (sin token)", "Webhook (senza token)", "Webhook (sem token)", "Webhook (zonder token)", "Webhook (bez tokenu)", "Вебхук (без токена)", "Вебхук (без токена)", "Webhook (belirteçsiz)",
        "Webhook（トークン不要）", "Webhook（无需令牌）", "Webhook（不需權杖）", "웹훅(토큰 없음)", "Webhook (بلا رمز)", "वेबहुक (बिना टोकन)"),
    "out_home_token": (
        "Long-lived access token", "Langlebiges Zugriffstoken", "Jeton d'accès longue durée", "Token de acceso de larga duración", "Token di accesso a lunga durata", "Token de acesso de longa duração", "Langdurig toegangstoken", "Długoterminowy token dostępu", "Долгосрочный токен доступа",
        "Довготривалий токен доступу", "Uzun ömürlü erişim belirteci", "長期アクセストークン", "长期访问令牌", "長期存取權杖", "장기 액세스 토큰", "رمز وصول طويل الأمد", "लंबी अवधि का एक्सेस टोकन"),
    "out_home_service": (
        "Service, such as mobile_app_my_phone", "Dienst, zum Beispiel mobile_app_mein_handy", "Service, par exemple mobile_app_mon_telephone", "Servicio, por ejemplo mobile_app_mi_movil", "Servizio, ad esempio mobile_app_mio_telefono", "Serviço, por exemplo mobile_app_meu_celular",
        "Dienst, bijvoorbeeld mobile_app_mijn_telefoon", "Usługa, na przykład mobile_app_moj_telefon", "Служба, например mobile_app_my_phone", "Служба, наприклад mobile_app_my_phone", "Hizmet, örneğin mobile_app_telefonum", "サービス（例：mobile_app_my_phone）",
        "服务，例如 mobile_app_my_phone", "服務，例如 mobile_app_my_phone", "서비스, 예: mobile_app_my_phone", "الخدمة، مثل mobile_app_my_phone", "सेवा, जैसे mobile_app_my_phone"),
    "out_home_hook": (
        "ID of the webhook (keep it secret)", "ID des Webhooks (geheim halten)", "ID du webhook (à garder secret)", "ID del webhook (mantenlo en secreto)", "ID del webhook (tienilo segreto)", "ID do webhook (mantenha em segredo)", "ID van de webhook (geheim houden)",
        "ID webhooka (trzymaj w tajemnicy)", "ID вебхука (храните в секрете)", "ID вебхука (тримайте в таємниці)", "Webhook kimliği (gizli tutun)", "Webhook の ID（秘密に）", "Webhook 的 ID（请保密）", "Webhook 的 ID（請保密）", "웹훅 ID(비밀로 유지)", "معرّف Webhook (أبقه سريًا)",
        "वेबहुक की ID (गुप्त रखें)"),
    "out_home_blind": (
        "Home Assistant says OK to every webhook, even with a wrong ID. Please check there whether it arrived.", "Home Assistant sagt zu jedem Webhook OK, auch bei falscher ID. Bitte schau dort nach, ob es angekommen ist.",
        "Home Assistant répond OK à chaque webhook, même avec un mauvais ID. Vérifiez là-bas si le message est arrivé.", "Home Assistant responde OK a cualquier webhook, incluso con un ID equivocado. Comprueba allí si ha llegado.",
        "Home Assistant risponde OK a ogni webhook, anche con un ID sbagliato. Controlla lì se è arrivato.", "O Home Assistant responde OK a qualquer webhook, mesmo com o ID errado. Verifique lá se chegou.",
        "Home Assistant zegt OK op elke webhook, ook met een verkeerde ID. Kijk daar of het is aangekomen.", "Home Assistant odpowiada OK na każdy webhook, nawet z błędnym ID. Sprawdź tam, czy wiadomość dotarła.",
        "Home Assistant отвечает OK на любой вебхук, даже с неверным ID. Проверьте там, дошло ли сообщение.", "Home Assistant відповідає OK на будь-який вебхук, навіть із хибним ID. Перевірте там, чи надійшло повідомлення.",
        "Home Assistant, yanlış kimlikle bile her webhook'a OK der. Ulaşıp ulaşmadığına lütfen oradan bakın.", "Home Assistant は ID が間違っていてもすべての Webhook に OK を返します。届いたかどうかは Home Assistant 側で確認してください。",
        "Home Assistant 对任何 Webhook 都回答 OK，即使 ID 错误。请在那边确认是否收到。", "Home Assistant 對任何 Webhook 都回答 OK，即使 ID 錯誤。請在那邊確認是否收到。", "Home Assistant는 ID가 틀려도 모든 웹훅에 OK라고 답합니다. 도착했는지 그곳에서 확인하세요.",
        "يرد Home Assistant بـ OK على كل Webhook حتى مع معرّف خاطئ. تحقق هناك من وصول الرسالة.", "Home Assistant हर वेबहुक को OK कहता है, गलत ID पर भी। कृपया वहीं देखें कि संदेश पहुँचा या नहीं।"),
    "out_web_steps": (
        "For everything else that takes a webhook, such as n8n, Node-RED, Slack, Mattermost or a script of your own. Outside your home network the address has to start with https.",
        "Für alles andere, was einen Webhook annimmt, zum Beispiel n8n, Node-RED, Slack, Mattermost oder ein eigenes Skript. Außerhalb deines Heimnetzes muss die Adresse mit https beginnen.",
        "Pour tout ce qui accepte un webhook, par exemple n8n, Node-RED, Slack, Mattermost ou votre propre script. En dehors de votre réseau domestique, l'adresse doit commencer par https.",
        "Para todo lo demás que acepte un webhook, como n8n, Node-RED, Slack, Mattermost o un script propio. Fuera de tu red doméstica, la dirección debe empezar por https.",
        "Per tutto il resto che accetta un webhook, come n8n, Node-RED, Slack, Mattermost o un tuo script. Fuori dalla rete di casa l'indirizzo deve iniziare con https.",
        "Para tudo o mais que aceite um webhook, como n8n, Node-RED, Slack, Mattermost ou um script seu. Fora da sua rede doméstica, o endereço precisa começar com https.",
        "Voor al het andere dat een webhook aanneemt, zoals n8n, Node-RED, Slack, Mattermost of een eigen script. Buiten je thuisnetwerk moet het adres met https beginnen.",
        "Dla wszystkiego innego, co przyjmuje webhook, na przykład n8n, Node-RED, Slack, Mattermost lub własny skrypt. Poza siecią domową adres musi zaczynać się od https.",
        "Для всего остального, что принимает вебхук: n8n, Node-RED, Slack, Mattermost или собственный скрипт. Вне домашней сети адрес должен начинаться с https.",
        "Для всього іншого, що приймає вебхук: n8n, Node-RED, Slack, Mattermost або власний скрипт. Поза домашньою мережею адреса має починатися з https.",
        "Webhook kabul eden diğer her şey için: n8n, Node-RED, Slack, Mattermost veya kendi betiğiniz. Ev ağınızın dışında adres https ile başlamalıdır.",
        "Webhook を受け取れるその他すべて向け（n8n、Node-RED、Slack、Mattermost、自作スクリプトなど）。家庭内ネットワークの外では https で始まるアドレスが必要です。",
        "适用于其他一切接受 Webhook 的服务，例如 n8n、Node-RED、Slack、Mattermost 或你自己的脚本。在家庭网络之外，地址必须以 https 开头。",
        "適用於其他一切接受 Webhook 的服務，例如 n8n、Node-RED、Slack、Mattermost 或你自己的指令碼。在家用網路之外，位址必須以 https 開頭。",
        "n8n, Node-RED, Slack, Mattermost 또는 직접 만든 스크립트처럼 웹훅을 받는 모든 것에 쓸 수 있습니다. 홈 네트워크 밖에서는 주소가 https로 시작해야 합니다.",
        "لكل ما يقبل Webhook غير ذلك، مثل n8n أو Node-RED أو Slack أو Mattermost أو برنامج نصي من عندك. خارج شبكتك المنزلية يجب أن يبدأ العنوان بـ https.",
        "वेबहुक लेने वाली हर दूसरी चीज़ के लिए, जैसे n8n, Node-RED, Slack, Mattermost या आपकी अपनी स्क्रिप्ट। घर के नेटवर्क के बाहर पता https से शुरू होना चाहिए।"),
    "out_web_url": (
        "Address (https://…)", "Adresse (https://…)", "Adresse (https://…)", "Dirección (https://…)", "Indirizzo (https://…)", "Endereço (https://…)", "Adres (https://…)", "Adres (https://…)", "Адрес (https://…)", "Адреса (https://…)", "Adres (https://…)", "アドレス（https://…）",
        "地址（https://…）", "位址（https://…）", "주소(https://…)", "العنوان (https://…)", "पता (https://…)"),
    "out_web_form": (
        "Format", "Format", "Format", "Formato", "Formato", "Formato", "Formaat", "Format", "Формат", "Формат", "Biçim", "形式", "格式", "格式", "형식", "الصيغة", "प्रारूप"),
    "out_web_form_json": (
        "JSON with every detail", "JSON mit allen Einzelheiten", "JSON avec tous les détails", "JSON con todos los detalles", "JSON con tutti i dettagli", "JSON com todos os detalhes", "JSON met alle details", "JSON ze wszystkimi szczegółami", "JSON со всеми подробностями",
        "JSON з усіма подробицями", "Tüm ayrıntılarla JSON", "すべての詳細を含む JSON", "包含全部细节的 JSON", "包含全部細節的 JSON", "모든 세부 정보가 담긴 JSON", "‏JSON بكل التفاصيل", "सभी विवरण वाला JSON"),
    "out_web_form_slack": (
        "Slack (also Mattermost, Rocket.Chat)", "Slack (auch Mattermost, Rocket.Chat)", "Slack (aussi Mattermost, Rocket.Chat)", "Slack (también Mattermost, Rocket.Chat)", "Slack (anche Mattermost, Rocket.Chat)", "Slack (também Mattermost, Rocket.Chat)", "Slack (ook Mattermost, Rocket.Chat)",
        "Slack (także Mattermost, Rocket.Chat)", "Slack (а также Mattermost, Rocket.Chat)", "Slack (а також Mattermost, Rocket.Chat)", "Slack (Mattermost, Rocket.Chat da)", "Slack（Mattermost、Rocket.Chat も）", "Slack（也适用于 Mattermost、Rocket.Chat）", "Slack（也適用於 Mattermost、Rocket.Chat）",
        "Slack(Mattermost, Rocket.Chat 포함)", "Slack (وأيضًا Mattermost وRocket.Chat)", "Slack (Mattermost, Rocket.Chat भी)"),
    "out_web_form_text": (
        "Plain text", "Einfacher Text", "Texte simple", "Texto simple", "Testo semplice", "Texto simples", "Gewone tekst", "Zwykły tekst", "Простой текст", "Простий текст", "Düz metin", "プレーンテキスト", "纯文本", "純文字", "일반 텍스트", "نص عادي", "सादा पाठ"),
    "out_web_token": (
        "Access token (optional, sent as Bearer)", "Zugangstoken (freiwillig, geht als Bearer mit)", "Jeton d'accès (facultatif, envoyé en Bearer)", "Token de acceso (opcional, se envía como Bearer)", "Token di accesso (facoltativo, inviato come Bearer)", "Token de acesso (opcional, enviado como Bearer)",
        "Toegangstoken (optioneel, gaat mee als Bearer)", "Token dostępu (opcjonalny, wysyłany jako Bearer)", "Токен доступа (необязательно, передаётся как Bearer)", "Токен доступу (необов'язково, передається як Bearer)", "Erişim belirteci (isteğe bağlı, Bearer olarak gider)",
        "アクセストークン（任意、Bearer として送信）", "访问令牌（可选，以 Bearer 发送）", "存取權杖（選填，以 Bearer 傳送）", "액세스 토큰(선택, Bearer로 전송)", "رمز الوصول (اختياري، يُرسل كـ Bearer)", "एक्सेस टोकन (वैकल्पिक, Bearer के रूप में)"),
    "out_err_net": (
        "Cannot be reached, trying again soon ({error})", "Nicht erreichbar, gleich noch ein Versuch ({error})", "Injoignable, nouvel essai bientôt ({error})", "No se puede contactar, se reintenta pronto ({error})", "Non raggiungibile, nuovo tentativo tra poco ({error})",
        "Fora de alcance, nova tentativa em breve ({error})", "Niet bereikbaar, zo volgt een nieuwe poging ({error})", "Brak połączenia, wkrótce kolejna próba ({error})", "Нет связи, скоро ещё одна попытка ({error})", "Немає зв'язку, незабаром ще одна спроба ({error})",
        "Ulaşılamıyor, birazdan yeniden denenecek ({error})", "接続できません。まもなく再試行します（{error}）", "无法连接，稍后重试（{error}）", "無法連線，稍後重試（{error}）", "연결할 수 없음, 곧 다시 시도합니다({error})", "يتعذر الوصول، محاولة أخرى قريبًا ({error})", "पहुँच से बाहर, जल्द फिर कोशिश होगी ({error})"),
    "out_err_limit": (
        "Too many messages at once, waiting as long as the service asks ({error})", "Zu viele Meldungen auf einmal, es wird so lange gewartet, wie der Dienst verlangt ({error})", "Trop de messages à la fois, attente demandée par le service ({error})", "Demasiados mensajes a la vez, se espera lo que pide el servicio ({error})",
        "Troppi messaggi insieme, si attende quanto chiede il servizio ({error})", "Mensagens demais de uma vez, aguardando o tempo pedido pelo serviço ({error})", "Te veel berichten tegelijk, er wordt gewacht zolang de dienst vraagt ({error})", "Zbyt wiele wiadomości naraz, czekam tyle, ile żąda usługa ({error})",
        "Слишком много сообщений сразу, ждём столько, сколько требует сервис ({error})", "Забагато повідомлень одразу, чекаємо стільки, скільки вимагає сервіс ({error})", "Aynı anda çok fazla ileti, hizmetin istediği kadar bekleniyor ({error})", "一度に送りすぎました。サービスの指定する時間だけ待ちます（{error}）",
        "一次发送的消息过多，按服务要求等待（{error}）", "一次傳送的訊息過多，依服務要求等待（{error}）", "한 번에 메시지가 너무 많아 서비스가 요구하는 만큼 기다립니다({error})", "رسائل كثيرة دفعة واحدة، ننتظر المدة التي تطلبها الخدمة ({error})", "एक साथ बहुत संदेश, सेवा जितना कहे उतना इंतज़ार ({error})"),
    "out_err_login": (
        "Access refused. Please check the token ({error})", "Zugang verweigert. Bitte das Token prüfen ({error})", "Accès refusé. Vérifiez le jeton ({error})", "Acceso denegado. Comprueba el token ({error})", "Accesso negato. Controlla il token ({error})", "Acesso negado. Verifique o token ({error})",
        "Toegang geweigerd. Controleer het token ({error})", "Odmowa dostępu. Sprawdź token ({error})", "В доступе отказано. Проверьте токен ({error})", "У доступі відмовлено. Перевірте токен ({error})", "Erişim reddedildi. Belirteci kontrol edin ({error})", "アクセスが拒否されました。トークンを確認してください（{error}）",
        "访问被拒绝。请检查令牌（{error}）", "存取遭拒。請檢查權杖（{error}）", "접근이 거부되었습니다. 토큰을 확인하세요({error})", "رُفض الوصول. تحقق من الرمز ({error})", "पहुँच अस्वीकार। टोकन जाँचें ({error})"),
    "out_err_place": (
        "This destination does not exist there or is closed. Please check address, chat or service ({error})", "Dieses Ziel gibt es dort nicht oder es ist gesperrt. Bitte Adresse, Chat oder Dienst prüfen ({error})", "Cette destination n'existe pas ou est bloquée. Vérifiez l'adresse, le chat ou le service ({error})",
        "Ese destino no existe allí o está bloqueado. Comprueba la dirección, el chat o el servicio ({error})", "Questa destinazione non esiste o è bloccata. Controlla indirizzo, chat o servizio ({error})", "Esse destino não existe lá ou está bloqueado. Verifique o endereço, o chat ou o serviço ({error})",
        "Deze bestemming bestaat daar niet of is geblokkeerd. Controleer adres, chat of dienst ({error})", "To miejsce tam nie istnieje lub jest zablokowane. Sprawdź adres, czat lub usługę ({error})", "Такого получателя там нет или он закрыт. Проверьте адрес, чат или службу ({error})",
        "Такого одержувача там немає або він закритий. Перевірте адресу, чат або службу ({error})", "Bu hedef orada yok veya kapalı. Adresi, sohbeti veya hizmeti kontrol edin ({error})", "その宛先は存在しないか、ブロックされています。アドレス、チャット、サービスを確認してください（{error}）",
        "该目标不存在或已被封锁。请检查地址、聊天或服务（{error}）", "該目標不存在或已被封鎖。請檢查位址、聊天或服務（{error}）", "그 대상이 없거나 차단되었습니다. 주소, 채팅 또는 서비스를 확인하세요({error})", "هذه الوجهة غير موجودة هناك أو محظورة. تحقق من العنوان أو المحادثة أو الخدمة ({error})",
        "वहाँ यह ठिकाना नहीं है या बंद है। पता, चैट या सेवा जाँचें ({error})"),
    "out_err_cert": (
        "The certificate of this address is not trusted, so nothing was sent ({error})", "Dem Zertifikat dieser Adresse wird nicht vertraut, deshalb wurde nichts geschickt ({error})", "Le certificat de cette adresse n'est pas reconnu, rien n'a donc été envoyé ({error})",
        "El certificado de esta dirección no es de confianza, así que no se envió nada ({error})", "Il certificato di questo indirizzo non è attendibile, quindi non è stato inviato nulla ({error})", "O certificado deste endereço não é confiável, por isso nada foi enviado ({error})",
        "Het certificaat van dit adres wordt niet vertrouwd, dus er is niets verstuurd ({error})", "Certyfikat tego adresu nie jest zaufany, więc nic nie wysłano ({error})", "Сертификат этого адреса не является доверенным, поэтому ничего не отправлено ({error})",
        "Сертифікат цієї адреси не є довіреним, тому нічого не надіслано ({error})", "Bu adresin sertifikasına güvenilmiyor, bu yüzden hiçbir şey gönderilmedi ({error})", "このアドレスの証明書は信頼できないため、何も送信しませんでした（{error}）", "此地址的证书不受信任，因此未发送任何内容（{error}）",
        "此位址的憑證不受信任，因此未傳送任何內容（{error}）", "이 주소의 인증서를 신뢰할 수 없어 아무것도 보내지 않았습니다({error})", "شهادة هذا العنوان غير موثوقة، لذلك لم يُرسل شيء ({error})", "इस पते के प्रमाणपत्र पर भरोसा नहीं है, इसलिए कुछ नहीं भेजा गया ({error})"),
    "out_err_http": (
        "The message was not accepted ({error})", "Die Meldung wurde nicht angenommen ({error})", "Le message n'a pas été accepté ({error})", "El mensaje no fue aceptado ({error})", "Il messaggio non è stato accettato ({error})", "A mensagem não foi aceita ({error})", "Het bericht is niet aangenomen ({error})",
        "Wiadomość nie została przyjęta ({error})", "Сообщение не принято ({error})", "Повідомлення не прийнято ({error})", "İleti kabul edilmedi ({error})", "メッセージは受け付けられませんでした（{error}）", "消息未被接受（{error}）", "訊息未被接受（{error}）", "메시지가 거부되었습니다({error})", "لم تُقبل الرسالة ({error})",
        "संदेश स्वीकार नहीं हुआ ({error})"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values())
