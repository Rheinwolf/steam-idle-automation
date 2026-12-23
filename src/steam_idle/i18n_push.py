"""Texts of the push messages to the phone (v4.3.1), in all 17 languages.

One row per key, in the order of ``LANGS``. ``packaging/phone_push_l10n.py`` writes the same wording into
the Flutter program and the ``pm_…`` rows into the phone apps, so all of them say the same thing.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "pp_title": (
        "Push to the phone", "Push aufs Handy", "Push vers le téléphone", "Push al móvil", "Push sul telefono", "Push no celular", "Push naar de telefoon",
        "Push na telefon", "Push на телефон", "Push на телефон", "Telefona anlık bildirim", "スマホへのプッシュ通知", "手机推送", "手機推播", "휴대폰 푸시 알림", "إشعارات فورية للهاتف", "फ़ोन पर पुश"),
    "pp_hint": (
        "Reaches the phone even when the phone app is closed or you are away from home. The free app ntfy shows the messages. They pass through its server, which can read them and sees this PC's internet address.",
        "Kommt auch an, wenn die Handy-App geschlossen ist oder du unterwegs bist. Die kostenlose App ntfy zeigt die Meldungen an. Sie laufen über deren Server, der sie lesen kann und die Internetadresse dieses PCs sieht.",
        "Arrive même quand l'application du téléphone est fermée ou que vous êtes en déplacement. L'application gratuite ntfy affiche les messages. Ils passent par son serveur, qui peut les lire et voit l'adresse Internet de ce PC.",
        "Llega aunque la app del móvil esté cerrada o estés fuera de casa. La app gratuita ntfy muestra los mensajes. Pasan por su servidor, que puede leerlos y ve la dirección de Internet de este PC.",
        "Arriva anche se l'app del telefono è chiusa o sei fuori casa. L'app gratuita ntfy mostra i messaggi. Passano dal suo server, che può leggerli e vede l'indirizzo Internet di questo PC.",
        "Chega mesmo com o app do celular fechado ou quando você está fora de casa. O app gratuito ntfy mostra as mensagens. Elas passam pelo servidor dele, que pode lê-las e vê o endereço de internet deste PC.",
        "Komt ook aan als de telefoonapp dicht is of je onderweg bent. De gratis app ntfy toont de berichten. Ze lopen via de server daarvan, die ze kan lezen en het internetadres van deze pc ziet.",
        "Dociera nawet wtedy, gdy aplikacja w telefonie jest zamknięta albo jesteś poza domem. Wiadomości pokazuje darmowa aplikacja ntfy. Przechodzą przez jej serwer, który może je czytać i widzi adres internetowy tego komputera.",
        "Доходит, даже если приложение на телефоне закрыто или вы не дома. Сообщения показывает бесплатное приложение ntfy. Они идут через его сервер, который может их читать и видит интернет-адрес этого ПК.",
        "Надходить, навіть якщо застосунок на телефоні закрито або ви не вдома. Повідомлення показує безкоштовний застосунок ntfy. Вони йдуть через його сервер, який може їх читати й бачить інтернет-адресу цього ПК.",
        "Telefon uygulaması kapalıyken veya dışarıdayken de ulaşır. İletileri ücretsiz ntfy uygulaması gösterir. İletiler onun sunucusundan geçer; sunucu bunları okuyabilir ve bu bilgisayarın internet adresini görür.",
        "スマホアプリを閉じていても外出中でも届きます。無料アプリ ntfy がメッセージを表示します。メッセージは ntfy のサーバーを通るため、サーバーは内容を読むことができ、この PC のインターネットアドレスも分かります。",
        "即使手机应用已关闭或你不在家也能收到。消息由免费应用 ntfy 显示，并经过它的服务器；该服务器能读取内容，也能看到这台电脑的互联网地址。",
        "即使手機應用程式已關閉或你不在家也收得到。訊息由免費應用程式 ntfy 顯示，並經過它的伺服器；該伺服器能讀取內容，也看得到這台電腦的網際網路位址。",
        "휴대폰 앱이 닫혀 있거나 밖에 있어도 도착합니다. 무료 앱 ntfy가 메시지를 표시합니다. 메시지는 ntfy 서버를 거치며, 서버는 내용을 읽을 수 있고 이 PC의 인터넷 주소를 볼 수 있습니다.",
        "تصل حتى إن كان تطبيق الهاتف مغلقًا أو كنت خارج المنزل. يعرض تطبيق ntfy المجاني الرسائل، وهي تمر عبر خادمه الذي يستطيع قراءتها ويرى عنوان الإنترنت لهذا الحاسوب.",
        "फ़ोन ऐप बंद हो या आप घर से बाहर हों, तब भी पहुँचता है। संदेश मुफ़्त ऐप ntfy दिखाता है। वे उसके सर्वर से गुज़रते हैं, जो उन्हें पढ़ सकता है और इस PC का इंटरनेट पता देखता है।"),
    "pp_enable": (
        "Send messages to the phone", "Meldungen aufs Handy schicken", "Envoyer des messages au téléphone", "Enviar mensajes al móvil", "Invia messaggi al telefono",
        "Enviar mensagens para o celular", "Berichten naar de telefoon sturen", "Wysyłaj wiadomości na telefon", "Отправлять сообщения на телефон", "Надсилати повідомлення на телефон",
        "Telefona ileti gönder", "スマホにメッセージを送る", "向手机发送消息", "傳送訊息到手機", "휴대폰으로 메시지 보내기", "إرسال الرسائل إلى الهاتف", "फ़ोन पर संदेश भेजें"),
    "pp_steps": (
        "1. Install the free app ntfy on the phone (App Store or Google Play).\n2. Tap + there and enter the channel name below.\n3. Send a test.",
        "1. Die kostenlose App ntfy auf dem Handy installieren (App Store oder Google Play).\n2. Dort auf + tippen und den Kanalnamen von unten eingeben.\n3. Einen Test schicken.",
        "1. Installez l'application gratuite ntfy sur le téléphone (App Store ou Google Play).\n2. Touchez + et saisissez le nom du canal ci-dessous.\n3. Envoyez un test.",
        "1. Instala la app gratuita ntfy en el móvil (App Store o Google Play).\n2. Toca + e introduce el nombre del canal de abajo.\n3. Envía una prueba.",
        "1. Installa l'app gratuita ntfy sul telefono (App Store o Google Play).\n2. Tocca + e inserisci il nome del canale qui sotto.\n3. Invia una prova.",
        "1. Instale o app gratuito ntfy no celular (App Store ou Google Play).\n2. Toque em + e digite o nome do canal abaixo.\n3. Envie um teste.",
        "1. Installeer de gratis app ntfy op de telefoon (App Store of Google Play).\n2. Tik daar op + en vul de kanaalnaam hieronder in.\n3. Stuur een test.",
        "1. Zainstaluj na telefonie darmową aplikację ntfy (App Store lub Google Play).\n2. Dotknij + i wpisz poniższą nazwę kanału.\n3. Wyślij test.",
        "1. Установите на телефон бесплатное приложение ntfy (App Store или Google Play).\n2. Нажмите там + и введите имя канала, указанное ниже.\n3. Отправьте проверку.",
        "1. Установіть на телефон безкоштовний застосунок ntfy (App Store або Google Play).\n2. Торкніться там + і введіть назву каналу, вказану нижче.\n3. Надішліть перевірку.",
        "1. Telefona ücretsiz ntfy uygulamasını kurun (App Store veya Google Play).\n2. Orada + simgesine dokunup aşağıdaki kanal adını girin.\n3. Bir deneme gönderin.",
        "1. スマホに無料アプリ ntfy を入れます（App Store または Google Play）。\n2. アプリで + をタップし、下のチャンネル名を入力します。\n3. テストを送ります。",
        "1. 在手机上安装免费应用 ntfy（App Store 或 Google Play）。\n2. 在其中点按 +，输入下面的频道名称。\n3. 发送测试。",
        "1. 在手機上安裝免費應用程式 ntfy（App Store 或 Google Play）。\n2. 在其中點按 +，輸入下方的頻道名稱。\n3. 傳送測試。",
        "1. 휴대폰에 무료 앱 ntfy를 설치합니다(App Store 또는 Google Play).\n2. 앱에서 +를 누르고 아래 채널 이름을 입력합니다.\n3. 테스트를 보냅니다.",
        "1. ثبّت تطبيق ntfy المجاني على الهاتف (App Store أو Google Play).\n2. اضغط + فيه وأدخل اسم القناة أدناه.\n3. أرسل اختبارًا.",
        "1. फ़ोन पर मुफ़्त ऐप ntfy इंस्टॉल करें (App Store या Google Play)।\n2. उसमें + दबाएँ और नीचे दिया चैनल नाम डालें।\n3. एक टेस्ट भेजें।"),
    "pp_topic": (
        "Private channel (keep it secret like a password)", "Privater Kanal (geheim halten wie ein Passwort)", "Canal privé (à garder secret comme un mot de passe)",
        "Canal privado (mantenlo en secreto como una contraseña)", "Canale privato (tienilo segreto come una password)", "Canal privado (mantenha em segredo como uma senha)",
        "Privékanaal (houd het geheim, net als een wachtwoord)", "Prywatny kanał (trzymaj w tajemnicy jak hasło)", "Личный канал (храните в секрете, как пароль)",
        "Особистий канал (тримайте в таємниці, як пароль)", "Özel kanal (parola gibi gizli tutun)", "専用チャンネル（パスワードと同じく秘密に）", "私人频道（像密码一样保密）", "私人頻道（像密碼一樣保密）",
        "개인 채널(비밀번호처럼 비밀로 유지)", "قناة خاصة (أبقها سرية مثل كلمة المرور)", "निजी चैनल (पासवर्ड की तरह गुप्त रखें)"),
    "pp_copy": (
        "Copy channel", "Kanal kopieren", "Copier le canal", "Copiar canal", "Copia canale", "Copiar canal", "Kanaal kopiëren", "Kopiuj kanał", "Скопировать канал", "Скопіювати канал",
        "Kanalı kopyala", "チャンネルをコピー", "复制频道", "複製頻道", "채널 복사", "نسخ القناة", "चैनल कॉपी करें"),
    "pp_new": (
        "New channel", "Neuer Kanal", "Nouveau canal", "Canal nuevo", "Nuovo canale", "Novo canal", "Nieuw kanaal", "Nowy kanał", "Новый канал", "Новий канал", "Yeni kanal",
        "新しいチャンネル", "新频道", "新頻道", "새 채널", "قناة جديدة", "नया चैनल"),
    "pp_new_ask": (
        "Create a new channel? The phone receives nothing more until the new name is entered in ntfy.",
        "Neuen Kanal anlegen? Das Handy bekommt nichts mehr, bis der neue Name in ntfy eingetragen ist.",
        "Créer un nouveau canal ? Le téléphone ne recevra plus rien tant que le nouveau nom n'est pas saisi dans ntfy.",
        "¿Crear un canal nuevo? El móvil no recibirá nada más hasta que introduzcas el nombre nuevo en ntfy.",
        "Creare un nuovo canale? Il telefono non riceverà più nulla finché il nuovo nome non sarà inserito in ntfy.",
        "Criar um novo canal? O celular não receberá mais nada até o novo nome ser digitado no ntfy.",
        "Nieuw kanaal maken? De telefoon ontvangt niets meer totdat de nieuwe naam in ntfy is ingevuld.",
        "Utworzyć nowy kanał? Telefon nic nie otrzyma, dopóki nowa nazwa nie zostanie wpisana w ntfy.",
        "Создать новый канал? Телефон ничего не получит, пока новое имя не введено в ntfy.",
        "Створити новий канал? Телефон нічого не отримає, доки нову назву не введено в ntfy.",
        "Yeni kanal oluşturulsun mu? Yeni ad ntfy'ye girilene kadar telefona hiçbir şey ulaşmaz.",
        "新しいチャンネルを作りますか？新しい名前を ntfy に入力するまで、スマホには何も届きません。", "要创建新频道吗？在 ntfy 中输入新名称之前，手机不会再收到任何消息。",
        "要建立新頻道嗎？在 ntfy 中輸入新名稱之前，手機不會再收到任何訊息。", "새 채널을 만들까요? ntfy에 새 이름을 입력할 때까지 휴대폰에 아무것도 오지 않습니다.",
        "إنشاء قناة جديدة؟ لن يصل شيء إلى الهاتف حتى يُدخل الاسم الجديد في ntfy.", "नया चैनल बनाएँ? जब तक ntfy में नया नाम न डाला जाए, फ़ोन पर कुछ नहीं आएगा।"),
    "pp_test": (
        "Send a test", "Test schicken", "Envoyer un test", "Enviar prueba", "Invia una prova", "Enviar teste", "Test sturen", "Wyślij test", "Отправить проверку", "Надіслати перевірку",
        "Deneme gönder", "テストを送る", "发送测试", "傳送測試", "테스트 보내기", "إرسال اختبار", "टेस्ट भेजें"),
    "pp_test_text": (
        "It works! Messages from the PC now arrive here.", "Klappt! Meldungen vom PC kommen jetzt hier an.", "Ça marche ! Les messages du PC arrivent maintenant ici.",
        "¡Funciona! Los mensajes del PC llegan ahora aquí.", "Funziona! I messaggi del PC ora arrivano qui.", "Funciona! As mensagens do PC agora chegam aqui.",
        "Het werkt! Berichten van de pc komen nu hier aan.", "Działa! Wiadomości z komputera docierają teraz tutaj.", "Работает! Сообщения с ПК теперь приходят сюда.",
        "Працює! Повідомлення з ПК тепер надходять сюди.", "Çalışıyor! Bilgisayarın iletileri artık buraya geliyor.", "成功です！PC からのメッセージがここに届くようになりました。", "成功！电脑的消息现在会发到这里。",
        "成功！電腦的訊息現在會傳到這裡。", "됩니다! 이제 PC의 메시지가 여기로 옵니다.", "يعمل! تصل رسائل الحاسوب إلى هنا الآن.", "काम कर रहा है! PC के संदेश अब यहाँ आएँगे।"),
    "pp_tell": (
        "What to report", "Was gemeldet wird", "Ce qui est signalé", "Qué se avisa", "Che cosa segnalare", "O que avisar", "Wat er gemeld wordt", "Co zgłaszać", "О чём сообщать", "Про що повідомляти",
        "Neler bildirilsin", "知らせる内容", "通知内容", "通知內容", "알릴 내용", "ما الذي يُبلَّغ عنه", "क्या बताया जाए"),
    "pp_tell_game": (
        "A game reached its goal", "Ein Spiel hat sein Ziel erreicht", "Un jeu a atteint son objectif", "Un juego ha alcanzado su meta", "Un gioco ha raggiunto l'obiettivo", "Um jogo atingiu a meta",
        "Een spel heeft zijn doel bereikt", "Gra osiągnęła cel", "Игра достигла цели", "Гра досягла мети", "Bir oyun hedefine ulaştı", "ゲームが目標に到達", "某个游戏达到目标", "某個遊戲達成目標", "게임이 목표에 도달",
        "بلغت لعبة هدفها", "कोई गेम लक्ष्य तक पहुँचा"),
    "pp_tell_finished": (
        "Everything finished", "Alles fertig", "Tout est terminé", "Todo terminado", "Tutto finito", "Tudo concluído", "Alles klaar", "Wszystko gotowe", "Всё готово", "Усе готово", "Her şey bitti",
        "すべて完了", "全部完成", "全部完成", "모두 완료", "اكتمل كل شيء", "सब पूरा"),
    "pp_tell_stopped": (
        "Stopped with work left", "Gestoppt, obwohl noch etwas übrig ist", "Arrêté alors qu'il reste du travail", "Detenido con trabajo pendiente", "Fermato con lavoro rimasto", "Parado com trabalho pendente",
        "Gestopt terwijl er nog werk is", "Zatrzymano, choć coś zostało", "Остановлено, хотя ещё не всё готово", "Зупинено, хоча ще не все готово", "İş bitmeden durdu", "途中で停止", "尚未完成就停止", "尚未完成就停止",
        "할 일이 남은 채 중지됨", "توقف وما زال هناك عمل", "काम बाकी रहते रुका"),
    "pp_tell_standby": (
        "Waiting for new games", "Wartet auf neue Spiele", "En attente de nouveaux jeux", "Esperando juegos nuevos", "In attesa di nuovi giochi", "Aguardando novos jogos", "Wacht op nieuwe spellen",
        "Czeka na nowe gry", "Ожидание новых игр", "Очікування нових ігор", "Yeni oyunlar bekleniyor", "新しいゲームを待機中", "等待新游戏", "等待新遊戲", "새 게임 대기 중", "بانتظار ألعاب جديدة", "नए गेम का इंतज़ार"),
    "pp_tell_free": (
        "New free packages added", "Neue Gratis-Pakete hinzugefügt", "Nouveaux paquets gratuits ajoutés", "Paquetes gratuitos nuevos añadidos", "Nuovi pacchetti gratuiti aggiunti",
        "Novos pacotes grátis adicionados", "Nieuwe gratis pakketten toegevoegd", "Dodano nowe darmowe pakiety", "Добавлены новые бесплатные пакеты", "Додано нові безкоштовні пакети",
        "Yeni ücretsiz paketler eklendi", "新しい無料パッケージを追加", "已添加新的免费包", "已新增免費套件", "새 무료 패키지 추가됨", "أُضيفت حزم مجانية جديدة", "नए मुफ़्त पैकेज जोड़े गए"),
    "pp_tell_notice": (
        "Steam events (sales, stickers, dates)", "Steam-Events (Sales, Sticker, Termine)", "Événements Steam (soldes, autocollants, dates)", "Eventos de Steam (ofertas, pegatinas, fechas)",
        "Eventi di Steam (saldi, adesivi, date)", "Eventos da Steam (promoções, figurinhas, datas)", "Steam-evenementen (uitverkoop, stickers, data)", "Wydarzenia Steam (wyprzedaże, naklejki, terminy)",
        "События Steam (распродажи, стикеры, даты)", "Події Steam (розпродажі, наліпки, дати)", "Steam etkinlikleri (indirimler, çıkartmalar, tarihler)", "Steam イベント（セール、ステッカー、日程）",
        "Steam 活动（特卖、贴纸、日期）", "Steam 活動（特賣、貼紙、日期）", "Steam 이벤트(할인, 스티커, 일정)", "فعاليات Steam (تخفيضات، ملصقات، مواعيد)", "Steam इवेंट (सेल, स्टिकर, तारीखें)"),
    "pp_tell_offline": (
        "Alarm: the PC is no longer reachable", "Alarm: Der PC ist nicht mehr erreichbar", "Alarme : le PC n'est plus joignable", "Alarma: el PC ya no responde", "Allarme: il PC non è più raggiungibile",
        "Alarme: o PC não está mais acessível", "Alarm: de pc is niet meer bereikbaar", "Alarm: komputer jest nieosiągalny", "Тревога: ПК больше не отвечает", "Тривога: ПК більше не відповідає",
        "Alarm: bilgisayara ulaşılamıyor", "警報：PC に到達できない", "警报：电脑无法连接", "警報：電腦無法連線", "경보: PC에 연결할 수 없음", "إنذار: لم يعد الوصول إلى الحاسوب ممكنًا", "अलार्म: PC तक पहुँच नहीं"),
    "pp_tell_started": (
        "Something was started", "Etwas wurde gestartet", "Quelque chose a démarré", "Algo se ha iniciado", "È stato avviato qualcosa", "Algo foi iniciado", "Er is iets gestart", "Coś uruchomiono",
        "Что-то запущено", "Щось запущено", "Bir şey başlatıldı", "何かが開始された", "有任务启动", "有工作啟動", "무언가 시작됨", "بدأ تشغيل شيء ما", "कुछ शुरू हुआ"),
    "pp_offline_minutes": (
        "Offline alarm after (minutes)", "Offline-Alarm nach (Minuten)", "Alarme hors ligne après (minutes)", "Alarma de desconexión tras (minutos)", "Allarme offline dopo (minuti)", "Alarme de desconexão após (minutos)",
        "Offline-alarm na (minuten)", "Alarm offline po (minutach)", "Тревога о пропаже связи через (минут)", "Тривога про втрату зв'язку через (хвилин)", "Çevrimdışı alarmı şu süre sonra (dakika)", "オフライン警報までの時間（分）",
        "离线警报延迟（分钟）", "離線警報延遲（分鐘）", "오프라인 경보까지(분)", "إنذار الانقطاع بعد (دقائق)", "ऑफ़लाइन अलार्म इतनी देर बाद (मिनट)"),
    "pp_offline_running": (
        "Offline alarm only while something is running", "Offline-Alarm nur, solange etwas läuft", "Alarme hors ligne seulement si quelque chose tourne", "Alarma de desconexión solo si hay algo en marcha",
        "Allarme offline solo se qualcosa è in corso", "Alarme de desconexão só enquanto algo estiver rodando", "Offline-alarm alleen als er iets loopt", "Alarm offline tylko, gdy coś działa",
        "Тревога, только пока что-то работает", "Тривога, лише поки щось працює", "Çevrimdışı alarmı yalnızca bir şey çalışırken", "何かが動いている間だけオフライン警報", "仅在有任务运行时发出离线警报", "僅在有工作執行時發出離線警報",
        "무언가 실행 중일 때만 오프라인 경보", "إنذار الانقطاع فقط أثناء عمل شيء ما", "ऑफ़लाइन अलार्म केवल कुछ चलते समय"),
    "pp_names": (
        "Mention the names of games", "Namen der Spiele nennen", "Mentionner le nom des jeux", "Mencionar los nombres de los juegos", "Indica i nomi dei giochi", "Mencionar os nomes dos jogos",
        "Namen van spellen noemen", "Podawaj nazwy gier", "Называть игры", "Називати ігри", "Oyun adlarını yaz", "ゲーム名を含める", "写出游戏名称", "寫出遊戲名稱", "게임 이름 표시", "ذكر أسماء الألعاب", "गेम के नाम बताएँ"),
    "pp_pc_name": (
        "Mention the name of this PC", "Namen dieses PCs nennen", "Mentionner le nom de ce PC", "Mencionar el nombre de este PC", "Indica il nome di questo PC", "Mencionar o nome deste PC",
        "Naam van deze pc noemen", "Podawaj nazwę tego komputera", "Указывать имя этого ПК", "Вказувати ім'я цього ПК", "Bu bilgisayarın adını yaz", "この PC の名前を含める", "写出这台电脑的名称", "寫出這台電腦的名稱",
        "이 PC의 이름 표시", "ذكر اسم هذا الحاسوب", "इस PC का नाम बताएँ"),
    "pp_collect": (
        "Collect finished games for (minutes, 0 = tell at once)", "Fertige Spiele sammeln (Minuten, 0 = sofort melden)", "Regrouper les jeux terminés pendant (minutes, 0 = tout de suite)",
        "Agrupar juegos terminados durante (minutos, 0 = al momento)", "Raggruppa i giochi finiti per (minuti, 0 = subito)", "Agrupar jogos concluídos por (minutos, 0 = na hora)",
        "Voltooide spellen verzamelen (minuten, 0 = meteen melden)", "Zbieraj ukończone gry przez (minuty, 0 = od razu)", "Собирать готовые игры (минут, 0 = сообщать сразу)", "Збирати готові ігри (хвилин, 0 = повідомляти одразу)",
        "Biten oyunları topla (dakika, 0 = hemen bildir)", "完了したゲームをまとめる時間（分、0 = すぐ通知）", "汇总已完成的游戏（分钟，0 = 立即通知）", "彙整已完成的遊戲（分鐘，0 = 立即通知）", "완료된 게임 모으기(분, 0 = 바로 알림)",
        "تجميع الألعاب المكتملة لمدة (دقائق، 0 = فورًا)", "पूरे हुए गेम इकट्ठा करें (मिनट, 0 = तुरंत)"),
    "pp_priority": (
        "Importance (1 = without a sound, 5 = urgent)", "Wichtigkeit (1 = ohne Ton, 5 = dringend)", "Importance (1 = sans son, 5 = urgent)", "Importancia (1 = sin sonido, 5 = urgente)",
        "Importanza (1 = senza suono, 5 = urgente)", "Importância (1 = sem som, 5 = urgente)", "Belang (1 = zonder geluid, 5 = dringend)", "Ważność (1 = bez dźwięku, 5 = pilne)", "Важность (1 = без звука, 5 = срочно)",
        "Важливість (1 = без звуку, 5 = терміново)", "Önem (1 = sessiz, 5 = acil)", "重要度（1 = 音なし、5 = 緊急）", "重要程度（1 = 无声音，5 = 紧急）", "重要程度（1 = 無聲音，5 = 緊急）", "중요도(1 = 소리 없음, 5 = 긴급)",
        "الأهمية (1 = بلا صوت، 5 = عاجل)", "महत्व (1 = बिना आवाज़, 5 = अत्यावश्यक)"),
    "pp_quiet": (
        "Quiet hours: arrive without a sound", "Ruhezeit: kommt ohne Ton an", "Heures calmes : arrivée sans son", "Horas de silencio: llegan sin sonido", "Ore di silenzio: arrivano senza suono",
        "Horário de silêncio: chegam sem som", "Stille uren: komen zonder geluid aan", "Cisza nocna: przychodzą bez dźwięku", "Тихие часы: приходят без звука", "Тихі години: надходять без звуку",
        "Sessiz saatler: sessizce gelir", "静かな時間帯：音なしで届く", "安静时段：无声送达", "安靜時段：無聲送達", "조용한 시간: 소리 없이 도착", "ساعات الهدوء: تصل بلا صوت", "शांत समय: बिना आवाज़ आते हैं"),
    "pp_quiet_from": (
        "Quiet from (hour)", "Ruhe ab (Uhr)", "Calme à partir de (heure)", "Silencio desde (hora)", "Silenzio dalle (ora)", "Silêncio a partir de (hora)", "Stil vanaf (uur)", "Cisza od (godzina)", "Тишина с (час)",
        "Тиша з (година)", "Sessizlik başlangıcı (saat)", "静かな時間の開始（時）", "安静开始（点）", "安靜開始（點）", "조용한 시간 시작(시)", "الهدوء من (الساعة)", "शांति शुरू (बजे)"),
    "pp_quiet_to": (
        "Quiet until (hour)", "Ruhe bis (Uhr)", "Calme jusqu'à (heure)", "Silencio hasta (hora)", "Silenzio fino alle (ora)", "Silêncio até (hora)", "Stil tot (uur)", "Cisza do (godzina)", "Тишина до (час)",
        "Тиша до (година)", "Sessizlik bitişi (saat)", "静かな時間の終了（時）", "安静结束（点）", "安靜結束（點）", "조용한 시간 끝(시)", "الهدوء حتى (الساعة)", "शांति समाप्त (बजे)"),
    "pp_alarm_loud": (
        "The offline alarm may ring even then", "Der Offline-Alarm darf auch dann klingeln", "L'alarme hors ligne peut sonner même alors", "La alarma de desconexión puede sonar incluso entonces",
        "L'allarme offline può suonare anche allora", "O alarme de desconexão pode tocar mesmo assim", "Het offline-alarm mag dan toch klinken", "Alarm offline może dzwonić także wtedy",
        "Тревога о пропаже связи может звучать и тогда", "Тривога про втрату зв'язку може лунати й тоді", "Çevrimdışı alarmı o zaman da çalabilir", "その時間もオフライン警報は鳴らす", "离线警报在此时段仍可响铃", "離線警報在此時段仍可響鈴",
        "오프라인 경보는 그때도 울림", "يمكن لإنذار الانقطاع أن يرن حتى حينها", "ऑफ़लाइन अलार्म तब भी बज सकता है"),
    "pp_day_max": (
        "Messages per day at most", "Höchstens so viele Meldungen am Tag", "Nombre maximal de messages par jour", "Máximo de mensajes al día", "Numero massimo di messaggi al giorno", "Máximo de mensagens por dia",
        "Hoogstens zoveel berichten per dag", "Najwyżej tyle wiadomości dziennie", "Не больше сообщений в день", "Не більше повідомлень на день", "Günde en fazla ileti", "1 日の最大メッセージ数", "每天最多消息数", "每天最多訊息數",
        "하루 최대 메시지 수", "أقصى عدد رسائل في اليوم", "प्रतिदिन अधिकतम संदेश"),
    "pp_click": (
        "Tapping a message opens our phone app", "Antippen einer Meldung öffnet unsere Handy-App", "Toucher un message ouvre notre application", "Al tocar un mensaje se abre nuestra app", "Toccando un messaggio si apre la nostra app",
        "Tocar numa mensagem abre o nosso app", "Tikken op een bericht opent onze telefoonapp", "Dotknięcie wiadomości otwiera naszą aplikację", "Нажатие на сообщение открывает наше приложение",
        "Дотик до повідомлення відкриває наш застосунок", "İletiye dokunmak telefon uygulamamızı açar", "メッセージをタップすると専用アプリを開く", "点按消息会打开我们的手机应用", "點按訊息會開啟我們的手機應用程式", "메시지를 누르면 우리 휴대폰 앱 열기",
        "النقر على رسالة يفتح تطبيقنا على الهاتف", "संदेश पर टैप करने से हमारा फ़ोन ऐप खुलता है"),
    "pp_server": (
        "ntfy server", "ntfy-Server", "Serveur ntfy", "Servidor ntfy", "Server ntfy", "Servidor ntfy", "ntfy-server", "Serwer ntfy", "Сервер ntfy", "Сервер ntfy", "ntfy sunucusu", "ntfy サーバー", "ntfy 服务器",
        "ntfy 伺服器", "ntfy 서버", "خادم ntfy", "ntfy सर्वर"),
    "pp_token": (
        "Access token (optional)", "Zugangstoken (freiwillig)", "Jeton d'accès (facultatif)", "Token de acceso (opcional)", "Token di accesso (facoltativo)", "Token de acesso (opcional)", "Toegangstoken (optioneel)",
        "Token dostępu (opcjonalnie)", "Токен доступа (необязательно)", "Токен доступу (необов'язково)", "Erişim anahtarı (isteğe bağlı)", "アクセストークン（任意）", "访问令牌（可选）", "存取權杖（選用）", "액세스 토큰(선택)",
        "رمز الوصول (اختياري)", "एक्सेस टोकन (वैकल्पिक)"),
    "pp_token_hint": (
        "ntfy.sh allows a limited number of messages per internet address and day. Behind a VPN you share them with strangers. With a free ntfy account and its token you have your own allowance.",
        "ntfy.sh erlaubt je Internetadresse und Tag nur eine begrenzte Zahl an Meldungen. Hinter einem VPN teilst du sie dir mit Fremden. Mit einem kostenlosen ntfy-Konto und dessen Token hast du dein eigenes Kontingent.",
        "ntfy.sh limite le nombre de messages par adresse Internet et par jour. Derrière un VPN, vous le partagez avec des inconnus. Un compte ntfy gratuit et son jeton vous donnent votre propre quota.",
        "ntfy.sh limita los mensajes por dirección de Internet y día. Detrás de una VPN los compartes con desconocidos. Con una cuenta gratuita de ntfy y su token tienes tu propio cupo.",
        "ntfy.sh limita i messaggi per indirizzo Internet e giorno. Dietro una VPN li condividi con estranei. Con un account ntfy gratuito e il suo token hai una quota tua.",
        "O ntfy.sh limita as mensagens por endereço de internet e dia. Atrás de uma VPN, você divide esse limite com estranhos. Com uma conta ntfy gratuita e o token dela, você tem a sua própria cota.",
        "ntfy.sh staat per internetadres en dag maar een beperkt aantal berichten toe. Achter een VPN deel je die met vreemden. Met een gratis ntfy-account en het token daarvan heb je je eigen tegoed.",
        "ntfy.sh ogranicza liczbę wiadomości na adres internetowy i dzień. Za VPN-em dzielisz ją z obcymi. Darmowe konto ntfy i jego token dają własny limit.",
        "ntfy.sh ограничивает число сообщений в день на один интернет-адрес. За VPN вы делите его с чужими людьми. Бесплатный аккаунт ntfy и его токен дают собственный лимит.",
        "ntfy.sh обмежує кількість повідомлень на день для однієї інтернет-адреси. За VPN ви ділите її з незнайомцями. Безкоштовний обліковий запис ntfy і його токен дають власний ліміт.",
        "ntfy.sh, internet adresi ve gün başına sınırlı sayıda iletiye izin verir. VPN arkasında bunu yabancılarla paylaşırsınız. Ücretsiz bir ntfy hesabı ve anahtarıyla kendi hakkınız olur.",
        "ntfy.sh はインターネットアドレスごとに 1 日のメッセージ数を制限しています。VPN 経由だと他人と共有になります。無料の ntfy アカウントとそのトークンがあれば、自分専用の枠になります。",
        "ntfy.sh 对每个互联网地址每天的消息数有限制。使用 VPN 时你会与陌生人共用额度。使用免费 ntfy 账户及其令牌即可拥有自己的额度。",
        "ntfy.sh 對每個網際網路位址每天的訊息數有限制。使用 VPN 時你會與陌生人共用額度。使用免費 ntfy 帳戶及其權杖即可擁有自己的額度。",
        "ntfy.sh는 인터넷 주소당 하루 메시지 수를 제한합니다. VPN을 쓰면 모르는 사람과 나눠 씁니다. 무료 ntfy 계정과 토큰이 있으면 자신만의 한도가 생깁니다.",
        "يسمح ntfy.sh بعدد محدود من الرسائل لكل عنوان إنترنت يوميًا. خلف VPN تتقاسمها مع غرباء. مع حساب ntfy مجاني ورمزه تحصل على حصتك الخاصة.",
        "ntfy.sh हर इंटरनेट पते को रोज़ सीमित संदेश देता है। VPN के पीछे यह सीमा अजनबियों के साथ बँटती है। मुफ़्त ntfy खाते और उसके टोकन से आपकी अपनी सीमा होती है।"),
    "pp_state_off": ("off", "aus", "désactivé", "desactivado", "disattivato", "desativado", "uit", "wyłączone", "выключено", "вимкнено", "kapalı", "オフ", "已关闭", "已關閉", "꺼짐", "متوقف", "बंद"),
    "pp_state_wait": (
        "Ready, nothing sent yet", "Bereit, noch nichts geschickt", "Prêt, rien envoyé pour l'instant", "Listo, aún no se ha enviado nada", "Pronto, ancora nulla inviato", "Pronto, nada enviado ainda",
        "Klaar, nog niets verstuurd", "Gotowe, nic jeszcze nie wysłano", "Готово, пока ничего не отправлено", "Готово, поки нічого не надіслано", "Hazır, henüz bir şey gönderilmedi", "準備完了、まだ何も送っていません",
        "就绪，尚未发送", "就緒，尚未傳送", "준비됨, 아직 보낸 것 없음", "جاهز، لم يُرسل شيء بعد", "तैयार, अभी कुछ नहीं भेजा गया"),
    "pp_state_sending": (
        "Sending …", "Wird geschickt …", "Envoi …", "Enviando …", "Invio …", "Enviando …", "Wordt verstuurd …", "Wysyłanie …", "Отправка …", "Надсилання …", "Gönderiliyor …", "送信中…", "正在发送…", "正在傳送…", "보내는 중…",
        "جارٍ الإرسال …", "भेजा जा रहा है …"),
    "pp_state_last": (
        "Last sent at {time}, today: {count}", "Zuletzt geschickt um {time}, heute: {count}", "Dernier envoi à {time}, aujourd'hui : {count}", "Último envío a las {time}, hoy: {count}", "Ultimo invio alle {time}, oggi: {count}",
        "Último envio às {time}, hoje: {count}", "Laatst verstuurd om {time}, vandaag: {count}", "Ostatnio wysłano o {time}, dziś: {count}", "Последняя отправка в {time}, сегодня: {count}",
        "Останнє надсилання о {time}, сьогодні: {count}", "Son gönderim {time}, bugün: {count}", "最終送信 {time}、本日 {count} 件", "上次发送 {time}，今天 {count} 条", "上次傳送 {time}，今天 {count} 則", "마지막 전송 {time}, 오늘 {count}건",
        "آخر إرسال {time}، اليوم: {count}", "आखिरी बार {time} पर भेजा, आज: {count}"),
    "pp_state_alarm": (
        "without a sign of life the alarm rings at {time}", "ohne Lebenszeichen kommt der Alarm um {time}", "sans signe de vie, l'alarme sonne à {time}", "sin señales de vida, la alarma suena a las {time}",
        "senza segni di vita l'allarme suona alle {time}", "sem sinal de vida, o alarme toca às {time}", "zonder teken van leven gaat het alarm om {time}", "bez znaku życia alarm o {time}",
        "без признаков жизни тревога в {time}", "без ознак життя тривога о {time}", "yaşam belirtisi yoksa alarm {time}", "応答がなければ {time} に警報", "若无响应，{time} 发出警报", "若無回應，{time} 發出警報", "신호가 없으면 {time}에 경보",
        "دون إشارة حياة يرن الإنذار عند {time}", "कोई संकेत न मिले तो अलार्म {time} पर"),
    "pp_err_quota": (
        "The daily allowance of this internet address on the ntfy server is used up. Trying again later; a token of your own helps.",
        "Das Tageskontingent dieser Internetadresse beim ntfy-Server ist verbraucht. Später noch ein Versuch; ein eigener Token hilft.",
        "Le quota quotidien de cette adresse Internet sur le serveur ntfy est épuisé. Nouvel essai plus tard ; un jeton personnel aide.",
        "El cupo diario de esta dirección de Internet en el servidor ntfy está agotado. Se reintentará más tarde; un token propio ayuda.",
        "La quota giornaliera di questo indirizzo Internet sul server ntfy è esaurita. Nuovo tentativo più tardi; un token personale aiuta.",
        "A cota diária deste endereço de internet no servidor ntfy acabou. Nova tentativa mais tarde; um token próprio ajuda.",
        "Het dagtegoed van dit internetadres op de ntfy-server is op. Later nog een poging; een eigen token helpt.",
        "Dzienny limit tego adresu internetowego na serwerze ntfy został wyczerpany. Później kolejna próba; pomoże własny token.",
        "Дневной лимит этого интернет-адреса на сервере ntfy исчерпан. Позже будет новая попытка; поможет свой токен.",
        "Денний ліміт цієї інтернет-адреси на сервері ntfy вичерпано. Пізніше буде нова спроба; допоможе власний токен.",
        "Bu internet adresinin ntfy sunucusundaki günlük hakkı bitti. Daha sonra yeniden denenecek; kendi anahtarınız yardımcı olur.",
        "このインターネットアドレスの ntfy サーバーでの 1 日分の枠を使い切りました。後で再試行します。自分のトークンがあると解決します。", "此互联网地址在 ntfy 服务器上的每日额度已用完。稍后重试；使用自己的令牌可解决。",
        "此網際網路位址在 ntfy 伺服器上的每日額度已用完。稍後重試；使用自己的權杖可解決。", "이 인터넷 주소의 ntfy 서버 일일 한도를 다 썼습니다. 나중에 다시 시도하며, 자신의 토큰이 도움이 됩니다.",
        "نفدت الحصة اليومية لعنوان الإنترنت هذا على خادم ntfy. ستُعاد المحاولة لاحقًا، ويفيد استخدام رمز خاص بك.", "ntfy सर्वर पर इस इंटरनेट पते की दैनिक सीमा खत्म हो गई। बाद में फिर कोशिश होगी; अपना टोकन मदद करता है।"),
    "pp_err_login": (
        "The ntfy server refuses access. Please check token and channel.", "Der ntfy-Server verweigert den Zugang. Bitte Token und Kanal prüfen.", "Le serveur ntfy refuse l'accès. Vérifiez le jeton et le canal.",
        "El servidor ntfy deniega el acceso. Revisa el token y el canal.", "Il server ntfy nega l'accesso. Controlla token e canale.", "O servidor ntfy recusa o acesso. Verifique o token e o canal.",
        "De ntfy-server weigert toegang. Controleer token en kanaal.", "Serwer ntfy odmawia dostępu. Sprawdź token i kanał.", "Сервер ntfy отказывает в доступе. Проверьте токен и канал.",
        "Сервер ntfy відмовляє в доступі. Перевірте токен і канал.", "ntfy sunucusu erişimi reddediyor. Anahtarı ve kanalı denetleyin.", "ntfy サーバーがアクセスを拒否しました。トークンとチャンネルを確認してください。", "ntfy 服务器拒绝访问。请检查令牌和频道。",
        "ntfy 伺服器拒絕存取。請檢查權杖和頻道。", "ntfy 서버가 접근을 거부합니다. 토큰과 채널을 확인하세요.", "يرفض خادم ntfy الوصول. يُرجى التحقق من الرمز والقناة.", "ntfy सर्वर पहुँच से इनकार कर रहा है। टोकन और चैनल जाँचें।"),
    "pp_err_net": (
        "The ntfy server cannot be reached, trying again soon ({error})", "Der ntfy-Server ist nicht erreichbar, gleich noch ein Versuch ({error})", "Le serveur ntfy est injoignable, nouvel essai bientôt ({error})",
        "No se puede acceder al servidor ntfy, pronto otro intento ({error})", "Il server ntfy non è raggiungibile, presto un altro tentativo ({error})", "O servidor ntfy está inacessível, nova tentativa em breve ({error})",
        "De ntfy-server is niet bereikbaar, straks nog een poging ({error})", "Serwer ntfy jest nieosiągalny, wkrótce kolejna próba ({error})", "Сервер ntfy недоступен, скоро новая попытка ({error})",
        "Сервер ntfy недоступний, скоро нова спроба ({error})", "ntfy sunucusuna ulaşılamıyor, birazdan yeniden denenecek ({error})", "ntfy サーバーに接続できません。まもなく再試行します（{error}）", "无法连接 ntfy 服务器，稍后重试（{error}）",
        "無法連線到 ntfy 伺服器，稍後重試（{error}）", "ntfy 서버에 연결할 수 없어 곧 다시 시도합니다({error})", "تعذر الوصول إلى خادم ntfy، محاولة أخرى قريبًا ({error})", "ntfy सर्वर तक पहुँच नहीं, जल्द फिर कोशिश होगी ({error})"),
    "pp_err_http": (
        "The ntfy server did not accept the message ({error})", "Der ntfy-Server hat die Meldung nicht angenommen ({error})", "Le serveur ntfy n'a pas accepté le message ({error})", "El servidor ntfy no ha aceptado el mensaje ({error})",
        "Il server ntfy non ha accettato il messaggio ({error})", "O servidor ntfy não aceitou a mensagem ({error})", "De ntfy-server heeft het bericht niet geaccepteerd ({error})", "Serwer ntfy nie przyjął wiadomości ({error})",
        "Сервер ntfy не принял сообщение ({error})", "Сервер ntfy не прийняв повідомлення ({error})", "ntfy sunucusu iletiyi kabul etmedi ({error})", "ntfy サーバーがメッセージを受け付けませんでした（{error}）", "ntfy 服务器未接受消息（{error}）",
        "ntfy 伺服器未接受訊息（{error}）", "ntfy 서버가 메시지를 받지 않았습니다({error})", "لم يقبل خادم ntfy الرسالة ({error})", "ntfy सर्वर ने संदेश स्वीकार नहीं किया ({error})"),
    "pp_err_limit": (
        "Your own limit for today is reached, nothing more is sent until midnight", "Dein eigenes Tageslimit ist erreicht, bis Mitternacht wird nichts mehr geschickt", "Votre propre limite du jour est atteinte, plus rien n'est envoyé avant minuit",
        "Has alcanzado tu propio límite de hoy, no se envía nada más hasta medianoche", "Il tuo limite di oggi è raggiunto, fino a mezzanotte non viene inviato altro", "Seu próprio limite de hoje foi atingido, nada mais será enviado até a meia-noite",
        "Je eigen daglimiet is bereikt, tot middernacht wordt niets meer verstuurd", "Twój własny limit na dziś osiągnięty, do północy nic więcej nie zostanie wysłane", "Ваш собственный лимит на сегодня исчерпан, до полуночи ничего не отправляется",
        "Ваш власний ліміт на сьогодні вичерпано, до півночі нічого не надсилається", "Bugünkü kendi sınırınıza ulaşıldı, gece yarısına kadar bir şey gönderilmez", "自分で決めた本日の上限に達しました。午前 0 時まで送信しません", "已达到你自己设定的今日上限，午夜前不再发送",
        "已達到你自己設定的今日上限，午夜前不再傳送", "직접 정한 오늘 한도에 도달해 자정까지 더 보내지 않습니다", "بلغت حدك الخاص لليوم، ولن يُرسل شيء حتى منتصف الليل", "आपकी अपनी आज की सीमा पूरी हुई, आधी रात तक और कुछ नहीं भेजा जाएगा"),
    "pp_msg_game": (
        "{name} reached its goal", "{name} hat sein Ziel erreicht", "{name} a atteint son objectif", "{name} ha alcanzado su meta", "{name} ha raggiunto l'obiettivo", "{name} atingiu a meta", "{name} heeft zijn doel bereikt",
        "{name}: cel osiągnięty", "{name}: цель достигнута", "{name}: мети досягнуто", "{name} hedefine ulaştı", "{name} が目標に到達しました", "{name} 已达到目标", "{name} 已達成目標", "{name}: 목표 도달", "بلغت {name} هدفها", "{name} लक्ष्य तक पहुँचा"),
    "pp_msg_games": (
        "{count} games reached their goal: {names}", "{count} Spiele haben ihr Ziel erreicht: {names}", "{count} jeux ont atteint leur objectif : {names}", "{count} juegos han alcanzado su meta: {names}",
        "{count} giochi hanno raggiunto l'obiettivo: {names}", "{count} jogos atingiram a meta: {names}", "{count} spellen hebben hun doel bereikt: {names}", "Gry, które osiągnęły cel ({count}): {names}",
        "Игр достигло цели ({count}): {names}", "Ігор досягло мети ({count}): {names}", "{count} oyun hedefine ulaştı: {names}", "{count} 本のゲームが目標に到達：{names}", "{count} 个游戏已达到目标：{names}", "{count} 個遊戲已達成目標：{names}",
        "게임 {count}개 목표 도달: {names}", "ألعاب بلغت هدفها ({count}): {names}", "{count} गेम लक्ष्य तक पहुँचे: {names}"),
    "pp_msg_count": (
        "Games that reached their goal: {count}", "Spiele, die ihr Ziel erreicht haben: {count}", "Jeux ayant atteint leur objectif : {count}", "Juegos que han alcanzado su meta: {count}", "Giochi che hanno raggiunto l'obiettivo: {count}",
        "Jogos que atingiram a meta: {count}", "Spellen die hun doel hebben bereikt: {count}", "Gry, które osiągnęły cel: {count}", "Игр достигло цели: {count}", "Ігор досягло мети: {count}", "Hedefine ulaşan oyunlar: {count}",
        "目標に到達したゲーム：{count}", "达到目标的游戏：{count}", "達成目標的遊戲：{count}", "목표에 도달한 게임: {count}", "ألعاب بلغت هدفها: {count}", "लक्ष्य तक पहुँचे गेम: {count}"),
    "pp_msg_finished": (
        "{mode}: finished, nothing left to do", "{mode}: fertig, nichts mehr zu tun", "{mode} : terminé, plus rien à faire", "{mode}: terminado, no queda nada por hacer", "{mode}: finito, non resta altro da fare",
        "{mode}: concluído, nada mais a fazer", "{mode}: klaar, niets meer te doen", "{mode}: gotowe, nic więcej do zrobienia", "{mode}: готово, больше делать нечего", "{mode}: готово, більше нічого робити",
        "{mode}: bitti, yapılacak bir şey kalmadı", "{mode}：完了、残りはありません", "{mode}：已完成，没有剩余任务", "{mode}：已完成，沒有剩餘工作", "{mode}: 완료, 남은 일이 없습니다", "{mode}: اكتمل، لا شيء متبقٍ", "{mode}: पूरा, कुछ बाकी नहीं"),
    "pp_msg_stopped": (
        "{mode}: stopped with work left", "{mode}: gestoppt, es ist noch etwas übrig", "{mode} : arrêté, il reste du travail", "{mode}: detenido, aún queda trabajo", "{mode}: fermato, resta ancora lavoro",
        "{mode}: parado, ainda há trabalho", "{mode}: gestopt, er is nog werk over", "{mode}: zatrzymano, coś jeszcze zostało", "{mode}: остановлено, ещё не всё готово", "{mode}: зупинено, ще не все готово",
        "{mode}: durdu, yapılacak iş kaldı", "{mode}：停止しました。まだ残りがあります", "{mode}：已停止，仍有剩余任务", "{mode}：已停止，仍有剩餘工作", "{mode}: 중지됨, 아직 할 일이 남음", "{mode}: توقف وما زال هناك عمل", "{mode}: रुका, अभी काम बाकी है"),
    "pp_msg_standby": (
        "{mode}: waiting for new games", "{mode}: wartet auf neue Spiele", "{mode} : en attente de nouveaux jeux", "{mode}: esperando juegos nuevos", "{mode}: in attesa di nuovi giochi", "{mode}: aguardando novos jogos",
        "{mode}: wacht op nieuwe spellen", "{mode}: czeka na nowe gry", "{mode}: ожидание новых игр", "{mode}: очікування нових ігор", "{mode}: yeni oyunlar bekleniyor", "{mode}：新しいゲームを待っています", "{mode}：正在等待新游戏", "{mode}：正在等待新遊戲",
        "{mode}: 새 게임을 기다리는 중", "{mode}: بانتظار ألعاب جديدة", "{mode}: नए गेम का इंतज़ार"),
    "pp_msg_started": (
        "{mode}: started", "{mode}: gestartet", "{mode} : démarré", "{mode}: iniciado", "{mode}: avviato", "{mode}: iniciado", "{mode}: gestart", "{mode}: uruchomiono", "{mode}: запущено", "{mode}: запущено", "{mode}: başladı", "{mode}：開始しました",
        "{mode}：已启动", "{mode}：已啟動", "{mode}: 시작됨", "{mode}: بدأ", "{mode}: शुरू हुआ"),
    "pp_msg_free": (
        "New free packages: {count}", "Neue Gratis-Pakete: {count}", "Nouveaux paquets gratuits : {count}", "Paquetes gratuitos nuevos: {count}", "Nuovi pacchetti gratuiti: {count}", "Novos pacotes grátis: {count}", "Nieuwe gratis pakketten: {count}",
        "Nowe darmowe pakiety: {count}", "Новых бесплатных пакетов: {count}", "Нових безкоштовних пакетів: {count}", "Yeni ücretsiz paketler: {count}", "新しい無料パッケージ：{count}", "新的免费包：{count}", "新的免費套件：{count}", "새 무료 패키지: {count}",
        "حزم مجانية جديدة: {count}", "नए मुफ़्त पैकेज: {count}"),
    "pp_msg_offline": (
        "No sign of life for {minutes} minutes. Is the PC still on?", "Seit {minutes} Minuten kein Lebenszeichen. Läuft der PC noch?", "Aucun signe de vie depuis {minutes} minutes. Le PC est-il encore allumé ?",
        "Sin señales de vida desde hace {minutes} minutos. ¿Sigue encendido el PC?", "Nessun segno di vita da {minutes} minuti. Il PC è ancora acceso?", "Sem sinal de vida há {minutes} minutos. O PC ainda está ligado?",
        "Al {minutes} minuten geen teken van leven. Staat de pc nog aan?", "Brak znaku życia od {minutes} minut. Czy komputer jeszcze działa?", "Нет признаков жизни уже {minutes} мин. ПК ещё включён?",
        "Немає ознак життя вже {minutes} хв. ПК ще ввімкнено?", "{minutes} dakikadır yaşam belirtisi yok. Bilgisayar hâlâ açık mı?", "{minutes} 分間応答がありません。PC は動いていますか？", "已 {minutes} 分钟没有响应。电脑还开着吗？",
        "已 {minutes} 分鐘沒有回應。電腦還開著嗎？", "{minutes}분 동안 신호가 없습니다. PC가 아직 켜져 있나요?", "لا إشارة حياة منذ {minutes} دقيقة. هل ما زال الحاسوب يعمل؟", "{minutes} मिनट से कोई संकेत नहीं। क्या PC अब भी चालू है?"),
    "pp_msg_back": (
        "The PC is reachable again", "Der PC ist wieder erreichbar", "Le PC est de nouveau joignable", "El PC vuelve a responder", "Il PC è di nuovo raggiungibile", "O PC está acessível de novo", "De pc is weer bereikbaar",
        "Komputer jest znów osiągalny", "ПК снова на связи", "ПК знову на зв'язку", "Bilgisayara yeniden ulaşılıyor", "PC に再び接続できました", "电脑已恢复连接", "電腦已恢復連線", "PC에 다시 연결됨", "عاد الحاسوب متاحًا", "PC से फिर संपर्क हो गया"),
}

# Only in the phone apps (mobile/shared/strings), together with some of the rows above.
_PHONE: dict[str, tuple[str, ...]] = {
    "pm_push_steps": (
        "1. Get the free app ntfy.\n2. Copy the channel, tap + in ntfy and paste it.\n3. Send a test.", "1. Die kostenlose App ntfy holen.\n2. Den Kanal kopieren, in ntfy auf + tippen und einfügen.\n3. Einen Test schicken.",
        "1. Installez l'application gratuite ntfy.\n2. Copiez le canal, touchez + dans ntfy et collez-le.\n3. Envoyez un test.", "1. Consigue la app gratuita ntfy.\n2. Copia el canal, toca + en ntfy y pégalo.\n3. Envía una prueba.",
        "1. Scarica l'app gratuita ntfy.\n2. Copia il canale, tocca + in ntfy e incollalo.\n3. Invia una prova.", "1. Baixe o app gratuito ntfy.\n2. Copie o canal, toque em + no ntfy e cole.\n3. Envie um teste.",
        "1. Haal de gratis app ntfy op.\n2. Kopieer het kanaal, tik in ntfy op + en plak het.\n3. Stuur een test.", "1. Pobierz darmową aplikację ntfy.\n2. Skopiuj kanał, dotknij + w ntfy i wklej go.\n3. Wyślij test.",
        "1. Установите бесплатное приложение ntfy.\n2. Скопируйте канал, нажмите + в ntfy и вставьте его.\n3. Отправьте проверку.", "1. Установіть безкоштовний застосунок ntfy.\n2. Скопіюйте канал, торкніться + у ntfy і вставте його.\n3. Надішліть перевірку.",
        "1. Ücretsiz ntfy uygulamasını edinin.\n2. Kanalı kopyalayın, ntfy'de + simgesine dokunup yapıştırın.\n3. Bir deneme gönderin.", "1. 無料アプリ ntfy を入手します。\n2. チャンネルをコピーし、ntfy で + をタップして貼り付けます。\n3. テストを送ります。",
        "1. 获取免费应用 ntfy。\n2. 复制频道，在 ntfy 中点按 + 并粘贴。\n3. 发送测试。", "1. 取得免費應用程式 ntfy。\n2. 複製頻道，在 ntfy 中點按 + 並貼上。\n3. 傳送測試。", "1. 무료 앱 ntfy를 받습니다.\n2. 채널을 복사하고 ntfy에서 +를 눌러 붙여 넣습니다.\n3. 테스트를 보냅니다.",
        "1. احصل على تطبيق ntfy المجاني.\n2. انسخ القناة ثم اضغط + في ntfy والصقها.\n3. أرسل اختبارًا.", "1. मुफ़्त ऐप ntfy लें।\n2. चैनल कॉपी करें, ntfy में + दबाकर पेस्ट करें।\n3. एक टेस्ट भेजें।"),
    "pm_push_get": (
        "Get ntfy", "ntfy holen", "Obtenir ntfy", "Conseguir ntfy", "Scarica ntfy", "Baixar o ntfy", "ntfy ophalen", "Pobierz ntfy", "Установить ntfy", "Установити ntfy", "ntfy'yi edinin", "ntfy を入手", "获取 ntfy", "取得 ntfy", "ntfy 받기",
        "الحصول على ntfy", "ntfy लें"),
    "pm_push_open": (
        "Open channel in ntfy", "Kanal in ntfy öffnen", "Ouvrir le canal dans ntfy", "Abrir el canal en ntfy", "Apri il canale in ntfy", "Abrir o canal no ntfy", "Kanaal openen in ntfy", "Otwórz kanał w ntfy", "Открыть канал в ntfy",
        "Відкрити канал у ntfy", "Kanalı ntfy'de aç", "ntfy でチャンネルを開く", "在 ntfy 中打开频道", "在 ntfy 中開啟頻道", "ntfy에서 채널 열기", "فتح القناة في ntfy", "ntfy में चैनल खोलें"),
    "pm_push_copied": (
        "Channel copied", "Kanal kopiert", "Canal copié", "Canal copiado", "Canale copiato", "Canal copiado", "Kanaal gekopieerd", "Kanał skopiowany", "Канал скопирован", "Канал скопійовано", "Kanal kopyalandı", "チャンネルをコピーしました", "频道已复制",
        "頻道已複製", "채널을 복사했습니다", "نُسخت القناة", "चैनल कॉपी हुआ"),
    "pm_push_plain": (
        "The channel is secret and only shown over the encrypted connection. Turn on encryption on the PC or read the channel there.",
        "Der Kanal ist geheim und wird nur über die verschlüsselte Verbindung angezeigt. Schalte am PC die Verschlüsselung ein oder lies ihn dort ab.",
        "Le canal est secret et n'est affiché que par la connexion chiffrée. Activez le chiffrement sur le PC ou lisez-le là-bas.", "El canal es secreto y solo se muestra por la conexión cifrada. Activa el cifrado en el PC o léelo allí.",
        "Il canale è segreto e viene mostrato solo tramite la connessione cifrata. Attiva la cifratura sul PC o leggilo lì.", "O canal é secreto e só aparece pela conexão criptografada. Ative a criptografia no PC ou leia-o lá.",
        "Het kanaal is geheim en wordt alleen via de versleutelde verbinding getoond. Zet versleuteling aan op de pc of lees het daar af.", "Kanał jest tajny i widoczny tylko przez szyfrowane połączenie. Włącz szyfrowanie na komputerze albo odczytaj go tam.",
        "Канал секретный и показывается только по зашифрованному соединению. Включите шифрование на ПК или посмотрите канал там.", "Канал секретний і показується лише через зашифроване з'єднання. Увімкніть шифрування на ПК або подивіться канал там.",
        "Kanal gizlidir ve yalnızca şifreli bağlantıda gösterilir. Bilgisayarda şifrelemeyi açın veya kanalı oradan okuyun.", "チャンネルは秘密のため、暗号化された接続でのみ表示します。PC で暗号化をオンにするか、PC 上で確認してください。", "频道是保密的，仅通过加密连接显示。请在电脑上开启加密，或在电脑上查看。",
        "頻道是保密的，僅透過加密連線顯示。請在電腦上開啟加密，或在電腦上查看。", "채널은 비밀이라 암호화된 연결에서만 표시됩니다. PC에서 암호화를 켜거나 PC에서 확인하세요.", "القناة سرية ولا تُعرض إلا عبر الاتصال المشفّر. فعّل التشفير على الحاسوب أو اقرأها هناك.",
        "चैनल गुप्त है और केवल एन्क्रिप्टेड कनेक्शन पर दिखता है। PC पर एन्क्रिप्शन चालू करें या वहीं देख लें।"),
    "pm_push_twice": (
        "This app's own notifications for this PC were turned off so that nothing arrives twice.", "Die eigenen Benachrichtigungen dieser App für diesen PC sind jetzt aus, damit nichts doppelt kommt.",
        "Les notifications de cette application pour ce PC ont été désactivées pour éviter les doublons.", "Las notificaciones propias de esta app para este PC se han desactivado para que nada llegue dos veces.",
        "Le notifiche di questa app per questo PC sono state disattivate, così nulla arriva due volte.", "As notificações próprias deste app para este PC foram desativadas para nada chegar em dobro.",
        "De eigen meldingen van deze app voor deze pc zijn uitgezet, zodat niets dubbel aankomt.", "Własne powiadomienia tej aplikacji dla tego komputera zostały wyłączone, aby nic nie przychodziło podwójnie.",
        "Собственные уведомления этого приложения для этого ПК отключены, чтобы ничего не приходило дважды.", "Власні сповіщення цього застосунку для цього ПК вимкнено, щоб нічого не надходило двічі.",
        "Hiçbir şey iki kez gelmesin diye bu uygulamanın bu bilgisayar için kendi bildirimleri kapatıldı.", "二重に届かないよう、この PC についてのこのアプリ自身の通知をオフにしました。", "为避免重复，本应用针对这台电脑的通知已关闭。", "為避免重複，本應用程式針對這台電腦的通知已關閉。",
        "중복되지 않도록 이 PC에 대한 이 앱의 자체 알림을 껐습니다.", "أُوقفت إشعارات هذا التطبيق الخاصة بهذا الحاسوب حتى لا يصل شيء مرتين.", "कुछ दो बार न आए, इसलिए इस PC के लिए इस ऐप की अपनी सूचनाएँ बंद कर दी गईं।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
# name in the phone apps -> row; the first group is shared with the PC
PHONE_KEYS = {"push_title": "pp_title", "push_hint": "pp_hint", "push_enable": "pp_enable", "push_topic": "pp_topic",
              "push_copy": "pp_copy", "push_test": "pp_test", **{key[3:]: key for key in _PHONE}}
PHONE_TEXTS = {lang: {name: (_ROWS.get(key) or _PHONE[key])[i] for name, key in PHONE_KEYS.items()}
               for i, lang in enumerate(LANGS)}
assert all(len(row) == len(LANGS) for row in (*_ROWS.values(), *_PHONE.values()))
