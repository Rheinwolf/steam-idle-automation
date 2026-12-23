"""Texts of the Steam sign-in through the phone (v4.4.6), in all 17 languages.

One row per key, in the order of ``LANGS``. ``packaging/phone_login_l10n.py`` writes the same wording into
the Flutter program and the ``login_…`` rows into the phone apps, so all of them say the same thing.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "pl_title": (
        "Steam sign-in with the phone", "Steam-Anmeldung übers Handy", "Connexion à Steam avec le téléphone", "Inicio de sesión en Steam con el móvil",
        "Accesso a Steam con il telefono", "Login na Steam pelo celular", "Bij Steam aanmelden met de telefoon", "Logowanie do Steam przez telefon",
        "Вход в Steam через телефон", "Вхід у Steam через телефон", "Telefonla Steam girişi", "スマホで Steam にサインイン", "用手机登录 Steam", "用手機登入 Steam",
        "휴대폰으로 Steam 로그인", "تسجيل الدخول إلى Steam بالهاتف", "फ़ोन से Steam साइन-इन"),
    "pl_hint": (
        "When Free Packages needs a new sign-in, one tap in the phone app opens the official Steam app and you approve there. No password passes through this program. Needs the encrypted phone remote.",
        "Braucht Free Packages eine neue Anmeldung, öffnet ein Tipp in der Handy-App die offizielle Steam-App und du bestätigst dort. Kein Passwort läuft durch dieses Programm. Braucht die verschlüsselte Handy-Fernbedienung.",
        "Quand Free Packages a besoin d'une nouvelle connexion, un appui dans l'application du téléphone ouvre l'application officielle Steam, où vous confirmez. Aucun mot de passe ne passe par ce programme. Nécessite la télécommande chiffrée.",
        "Cuando Free Packages necesita un nuevo inicio de sesión, un toque en la app del móvil abre la app oficial de Steam y allí lo confirmas. Ninguna contraseña pasa por este programa. Requiere el control remoto cifrado.",
        "Quando Free Packages ha bisogno di un nuovo accesso, un tocco nell'app del telefono apre l'app ufficiale di Steam e confermi lì. Nessuna password passa da questo programma. Richiede il telecomando cifrato.",
        "Quando o Free Packages precisa de um novo login, um toque no app do celular abre o app oficial da Steam e você confirma lá. Nenhuma senha passa por este programa. Precisa do controle remoto criptografado.",
        "Als Free Packages een nieuwe aanmelding nodig heeft, opent één tik in de telefoonapp de officiële Steam-app en bevestig je daar. Er gaat geen wachtwoord door dit programma. Vereist de versleutelde afstandsbediening.",
        "Gdy Free Packages potrzebuje nowego logowania, jedno dotknięcie w aplikacji na telefonie otwiera oficjalną aplikację Steam i tam potwierdzasz. Żadne hasło nie przechodzi przez ten program. Wymaga szyfrowanego pilota.",
        "Когда Free Packages нужен новый вход, одно нажатие в приложении на телефоне открывает официальное приложение Steam, и вы подтверждаете там. Пароль через эту программу не проходит. Нужен зашифрованный пульт.",
        "Коли Free Packages потрібен новий вхід, один дотик у застосунку на телефоні відкриває офіційний застосунок Steam, і ви підтверджуєте там. Пароль через цю програму не проходить. Потрібен зашифрований пульт.",
        "Free Packages yeni bir giriş istediğinde telefon uygulamasında tek dokunuş resmi Steam uygulamasını açar ve orada onaylarsınız. Bu programdan hiçbir parola geçmez. Şifreli telefon kumandası gerekir.",
        "Free Packages に再サインインが必要になったら、スマホアプリを 1 回タップすると公式 Steam アプリが開き、そこで承認できます。パスワードがこのプログラムを通ることはありません。暗号化されたスマホリモコンが必要です。",
        "Free Packages 需要重新登录时，在手机应用中点一下即可打开官方 Steam 应用并在那里确认。密码不会经过本程序。需要已加密的手机遥控。",
        "Free Packages 需要重新登入時，在手機應用程式中點一下即可開啟官方 Steam 應用程式並在那裡確認。密碼不會經過本程式。需要已加密的手機遙控。",
        "Free Packages에 새 로그인이 필요하면 휴대폰 앱에서 한 번 눌러 공식 Steam 앱을 열고 거기서 승인합니다. 비밀번호는 이 프로그램을 거치지 않습니다. 암호화된 휴대폰 리모컨이 필요합니다.",
        "عندما يحتاج Free Packages إلى تسجيل دخول جديد، تفتح لمسة واحدة في تطبيق الهاتف تطبيق Steam الرسمي وتؤكد هناك. لا تمر أي كلمة مرور عبر هذا البرنامج. يتطلب التحكم المشفّر من الهاتف.",
        "जब Free Packages को नया साइन-इन चाहिए, तो फ़ोन ऐप में एक टैप से आधिकारिक Steam ऐप खुलता है और आप वहीं पुष्टि करते हैं। कोई पासवर्ड इस प्रोग्राम से नहीं गुज़रता। एन्क्रिप्टेड फ़ोन रिमोट चाहिए।"),
    "pl_enable": (
        "Allow signing in with the phone", "Anmelden übers Handy erlauben", "Autoriser la connexion avec le téléphone", "Permitir iniciar sesión con el móvil",
        "Consenti l'accesso con il telefono", "Permitir login pelo celular", "Aanmelden met de telefoon toestaan", "Zezwalaj na logowanie przez telefon",
        "Разрешить вход через телефон", "Дозволити вхід через телефон", "Telefonla girişe izin ver", "スマホでのサインインを許可", "允许用手机登录", "允許用手機登入", "휴대폰 로그인 허용",
        "السماح بتسجيل الدخول بالهاتف", "फ़ोन से साइन-इन की अनुमति दें"),
    "pl_keep": (
        "Keep this sign-in encrypted and renew it by itself", "Diese Anmeldung verschlüsselt merken und selbst erneuern", "Conserver cette connexion chiffrée et la renouveler automatiquement",
        "Guardar este inicio de sesión cifrado y renovarlo solo", "Conserva questo accesso cifrato e rinnovalo da solo", "Guardar este login criptografado e renová-lo sozinho",
        "Deze aanmelding versleuteld bewaren en zelf vernieuwen", "Zapamiętaj to logowanie w postaci zaszyfrowanej i odnawiaj je samo", "Хранить этот вход в зашифрованном виде и продлевать его автоматически",
        "Зберігати цей вхід зашифрованим і подовжувати його автоматично", "Bu girişi şifreli sakla ve kendiliğinden yenile", "このサインインを暗号化して保存し、自動で更新する", "加密保存此登录并自动续期",
        "加密保存此登入並自動續期", "이 로그인을 암호화해 저장하고 자동으로 갱신", "حفظ تسجيل الدخول هذا مشفّرًا وتجديده تلقائيًا", "यह साइन-इन एन्क्रिप्ट करके रखें और अपने-आप नवीनीकृत करें"),
    "pl_notify": (
        "Tell the phone when a sign-in is needed", "Dem Handy Bescheid geben, wenn eine Anmeldung nötig ist", "Prévenir le téléphone quand une connexion est nécessaire", "Avisar al móvil cuando haga falta iniciar sesión",
        "Avvisa il telefono quando serve un accesso", "Avisar o celular quando for preciso fazer login", "De telefoon laten weten wanneer aanmelden nodig is", "Powiadom telefon, gdy potrzebne jest logowanie",
        "Сообщать на телефон, когда нужен вход", "Повідомляти на телефон, коли потрібен вхід", "Giriş gerektiğinde telefona haber ver", "サインインが必要なときにスマホへ知らせる", "需要登录时通知手机", "需要登入時通知手機",
        "로그인이 필요하면 휴대폰에 알리기", "إبلاغ الهاتف عند الحاجة إلى تسجيل الدخول", "साइन-इन की ज़रूरत होने पर फ़ोन को बताएँ"),
    "pl_minutes": (
        "Wait for the approval (minutes)", "Auf die Bestätigung warten (Minuten)", "Attendre la confirmation (minutes)", "Esperar la confirmación (minutos)", "Attesa della conferma (minuti)",
        "Esperar pela confirmação (minutos)", "Op de bevestiging wachten (minuten)", "Czekaj na potwierdzenie (minuty)", "Ждать подтверждения (минуты)", "Чекати підтвердження (хвилини)",
        "Onayı bekle (dakika)", "承認を待つ時間（分）", "等待确认（分钟）", "等待確認（分鐘）", "승인 대기 시간(분)", "انتظار التأكيد (دقائق)", "पुष्टि की प्रतीक्षा (मिनट)"),
    "pl_name": (
        "Name Steam shows for this PC (empty = automatic)", "Name, den Steam für diesen PC zeigt (leer = automatisch)", "Nom affiché par Steam pour ce PC (vide = automatique)", "Nombre que Steam muestra para este PC (vacío = automático)",
        "Nome che Steam mostra per questo PC (vuoto = automatico)", "Nome que a Steam mostra para este PC (vazio = automático)", "Naam die Steam voor deze pc toont (leeg = automatisch)", "Nazwa tego komputera pokazywana przez Steam (puste = automatycznie)",
        "Имя этого ПК в Steam (пусто = автоматически)", "Назва цього ПК у Steam (порожньо = автоматично)", "Steam'in bu bilgisayar için gösterdiği ad (boş = otomatik)", "Steam に表示されるこの PC の名前（空欄 = 自動）", "Steam 中显示的本机名称（留空 = 自动）",
        "Steam 中顯示的本機名稱（留空 = 自動）", "Steam에 표시되는 이 PC의 이름(비우면 자동)", "الاسم الذي يعرضه Steam لهذا الحاسوب (فارغ = تلقائي)", "Steam में इस PC का दिखने वाला नाम (खाली = स्वचालित)"),
    "pl_need_title": (
        "Steam sign-in needed", "Steam-Anmeldung nötig", "Connexion à Steam nécessaire", "Hace falta iniciar sesión en Steam", "Serve l'accesso a Steam", "É preciso entrar na Steam", "Aanmelden bij Steam nodig",
        "Wymagane logowanie do Steam", "Нужен вход в Steam", "Потрібен вхід у Steam", "Steam girişi gerekli", "Steam へのサインインが必要です", "需要登录 Steam", "需要登入 Steam", "Steam 로그인 필요", "يلزم تسجيل الدخول إلى Steam", "Steam साइन-इन ज़रूरी"),
    "pl_need_text": (
        "Free Packages is waiting. Open the phone app and approve the sign-in there.", "Free Packages wartet. Öffne die Handy-App und erledige die Anmeldung dort.", "Free Packages attend. Ouvrez l'application du téléphone pour vous connecter.",
        "Free Packages está esperando. Abre la app del móvil e inicia sesión desde allí.", "Free Packages è in attesa. Apri l'app del telefono ed esegui l'accesso da lì.", "O Free Packages está esperando. Abra o app do celular e faça o login por lá.",
        "Free Packages wacht. Open de telefoonapp en meld je daar aan.", "Free Packages czeka. Otwórz aplikację na telefonie i tam się zaloguj.", "Free Packages ждёт. Откройте приложение на телефоне и выполните вход там.",
        "Free Packages чекає. Відкрийте застосунок на телефоні й увійдіть там.", "Free Packages bekliyor. Telefon uygulamasını açıp girişi oradan yapın.", "Free Packages が待機中です。スマホアプリを開いてサインインしてください。", "Free Packages 正在等待。请打开手机应用完成登录。",
        "Free Packages 正在等待。請開啟手機應用程式完成登入。", "Free Packages가 기다리고 있습니다. 휴대폰 앱을 열어 로그인하세요.", "ينتظر Free Packages. افتح تطبيق الهاتف وأتمم تسجيل الدخول هناك.", "Free Packages प्रतीक्षा में है। फ़ोन ऐप खोलें और वहीं साइन-इन पूरा करें।"),
    "pl_started": (
        "The phone started a Steam sign-in.", "Das Handy hat eine Steam-Anmeldung gestartet.", "Le téléphone a lancé une connexion à Steam.", "El móvil ha iniciado un inicio de sesión en Steam.", "Il telefono ha avviato un accesso a Steam.",
        "O celular iniciou um login na Steam.", "De telefoon is een Steam-aanmelding gestart.", "Telefon rozpoczął logowanie do Steam.", "Телефон начал вход в Steam.", "Телефон почав вхід у Steam.", "Telefon bir Steam girişi başlattı.",
        "スマホが Steam へのサインインを開始しました。", "手机已开始登录 Steam。", "手機已開始登入 Steam。", "휴대폰이 Steam 로그인을 시작했습니다.", "بدأ الهاتف تسجيل دخول إلى Steam.", "फ़ोन ने Steam साइन-इन शुरू किया।"),
    "pl_ok": (
        "Signed in to Steam with the phone ({user}).", "Übers Handy bei Steam angemeldet ({user}).", "Connecté à Steam avec le téléphone ({user}).", "Sesión iniciada en Steam con el móvil ({user}).", "Accesso a Steam eseguito con il telefono ({user}).",
        "Login na Steam feito pelo celular ({user}).", "Met de telefoon bij Steam aangemeld ({user}).", "Zalogowano do Steam przez telefon ({user}).", "Вход в Steam через телефон выполнен ({user}).", "Вхід у Steam через телефон виконано ({user}).",
        "Telefonla Steam'e giriş yapıldı ({user}).", "スマホで Steam にサインインしました（{user}）。", "已用手机登录 Steam（{user}）。", "已用手機登入 Steam（{user}）。", "휴대폰으로 Steam에 로그인했습니다({user}).", "تم تسجيل الدخول إلى Steam بالهاتف ({user}).", "फ़ोन से Steam में साइन-इन हो गया ({user})।"),
    "pl_cancelled": (
        "Steam sign-in with the phone cancelled.", "Steam-Anmeldung übers Handy abgebrochen.", "Connexion à Steam avec le téléphone annulée.", "Inicio de sesión en Steam con el móvil cancelado.", "Accesso a Steam con il telefono annullato.",
        "Login na Steam pelo celular cancelado.", "Steam-aanmelding met de telefoon geannuleerd.", "Anulowano logowanie do Steam przez telefon.", "Вход в Steam через телефон отменён.", "Вхід у Steam через телефон скасовано.",
        "Telefonla Steam girişi iptal edildi.", "スマホでの Steam サインインをキャンセルしました。", "已取消用手机登录 Steam。", "已取消用手機登入 Steam。", "휴대폰 Steam 로그인을 취소했습니다.", "أُلغي تسجيل الدخول إلى Steam بالهاتف.", "फ़ोन से Steam साइन-इन रद्द हुआ।"),
    "pl_off": (
        "Signing in with the phone is turned off on the PC.", "Das Anmelden übers Handy ist am PC ausgeschaltet.", "La connexion avec le téléphone est désactivée sur le PC.", "El inicio de sesión con el móvil está desactivado en el PC.",
        "L'accesso con il telefono è disattivato sul PC.", "O login pelo celular está desativado no PC.", "Aanmelden met de telefoon is op de pc uitgeschakeld.", "Logowanie przez telefon jest wyłączone na komputerze.",
        "Вход через телефон отключён на ПК.", "Вхід через телефон вимкнено на ПК.", "Telefonla giriş bilgisayarda kapalı.", "スマホでのサインインは PC 側でオフになっています。", "电脑上已关闭手机登录。", "電腦上已關閉手機登入。", "PC에서 휴대폰 로그인이 꺼져 있습니다.",
        "تسجيل الدخول بالهاتف متوقف على الحاسوب.", "PC पर फ़ोन से साइन-इन बंद है।"),
    "pl_plain": (
        "Signing in with the phone only works over the encrypted connection. Turn on encryption for the phone remote on the PC.", "Das Anmelden übers Handy geht nur über die verschlüsselte Verbindung. Schalte am PC die Verschlüsselung der Handy-Fernbedienung ein.",
        "La connexion avec le téléphone ne fonctionne que par la liaison chiffrée. Activez le chiffrement de la télécommande sur le PC.", "El inicio de sesión con el móvil solo funciona por la conexión cifrada. Activa el cifrado del control remoto en el PC.",
        "L'accesso con il telefono funziona solo con la connessione cifrata. Attiva la cifratura del telecomando sul PC.", "O login pelo celular só funciona pela conexão criptografada. Ative a criptografia do controle remoto no PC.",
        "Aanmelden met de telefoon werkt alleen via de versleutelde verbinding. Zet op de pc de versleuteling van de afstandsbediening aan.", "Logowanie przez telefon działa tylko przez szyfrowane połączenie. Włącz szyfrowanie pilota na komputerze.",
        "Вход через телефон работает только по зашифрованному соединению. Включите шифрование пульта на ПК.", "Вхід через телефон працює лише через зашифроване з'єднання. Увімкніть шифрування пульта на ПК.",
        "Telefonla giriş yalnızca şifreli bağlantıda çalışır. Bilgisayarda telefon kumandasının şifrelemesini açın.", "スマホでのサインインは暗号化された接続でのみ使えます。PC でスマホリモコンの暗号化をオンにしてください。", "手机登录只能通过加密连接进行。请在电脑上开启手机遥控的加密。",
        "手機登入只能透過加密連線進行。請在電腦上開啟手機遙控的加密。", "휴대폰 로그인은 암호화된 연결에서만 됩니다. PC에서 휴대폰 리모컨 암호화를 켜세요.", "لا يعمل تسجيل الدخول بالهاتف إلا عبر الاتصال المشفّر. فعّل تشفير التحكم بالهاتف على الحاسوب.",
        "फ़ोन से साइन-इन केवल एन्क्रिप्टेड कनेक्शन पर चलता है। PC पर फ़ोन रिमोट का एन्क्रिप्शन चालू करें।"),
    "pl_err_network": (
        "Steam cannot be reached right now. Please try again.", "Steam ist gerade nicht erreichbar. Bitte noch einmal versuchen.", "Steam est injoignable pour le moment. Veuillez réessayer.", "No se puede contactar con Steam ahora mismo. Inténtalo de nuevo.",
        "Steam non è raggiungibile in questo momento. Riprova.", "Não foi possível acessar a Steam agora. Tente de novo.", "Steam is nu niet bereikbaar. Probeer het opnieuw.", "Steam jest teraz nieosiągalny. Spróbuj ponownie.", "Steam сейчас недоступен. Попробуйте ещё раз.",
        "Steam зараз недоступний. Спробуйте ще раз.", "Steam'e şu anda ulaşılamıyor. Lütfen yeniden deneyin.", "現在 Steam に接続できません。もう一度お試しください。", "目前无法连接 Steam。请重试。", "目前無法連線到 Steam。請重試。", "지금 Steam에 연결할 수 없습니다. 다시 시도하세요.",
        "تعذّر الوصول إلى Steam الآن. حاول مرة أخرى.", "अभी Steam तक नहीं पहुँचा जा सकता। फिर से कोशिश करें।"),
    "pl_err_denied": (
        "The sign-in was declined in the Steam app.", "Die Anmeldung wurde in der Steam-App abgelehnt.", "La connexion a été refusée dans l'application Steam.", "El inicio de sesión se rechazó en la app de Steam.", "L'accesso è stato rifiutato nell'app di Steam.",
        "O login foi recusado no app da Steam.", "De aanmelding is in de Steam-app geweigerd.", "Logowanie odrzucono w aplikacji Steam.", "Вход отклонён в приложении Steam.", "Вхід відхилено в застосунку Steam.", "Giriş Steam uygulamasında reddedildi.",
        "Steam アプリでサインインが拒否されました。", "登录已在 Steam 应用中被拒绝。", "登入已在 Steam 應用程式中被拒絕。", "Steam 앱에서 로그인이 거부되었습니다.", "رُفض تسجيل الدخول في تطبيق Steam.", "Steam ऐप में साइन-इन अस्वीकार किया गया।"),
    "pl_err_timeout": (
        "Nobody approved the sign-in in time. Just start it again.", "Die Anmeldung wurde nicht rechtzeitig bestätigt. Einfach neu starten.", "La connexion n'a pas été confirmée à temps. Relancez-la simplement.", "Nadie confirmó el inicio de sesión a tiempo. Vuelve a empezar.",
        "L'accesso non è stato confermato in tempo. Basta riavviarlo.", "O login não foi confirmado a tempo. É só começar de novo.", "De aanmelding is niet op tijd bevestigd. Start gewoon opnieuw.", "Nie potwierdzono logowania na czas. Po prostu zacznij od nowa.",
        "Вход не подтвердили вовремя. Просто начните заново.", "Вхід не підтвердили вчасно. Просто почніть знову.", "Giriş zamanında onaylanmadı. Yeniden başlatmanız yeterli.", "時間内に承認されませんでした。もう一度始めてください。", "未在时限内确认登录。重新开始即可。", "未在時限內確認登入。重新開始即可。",
        "시간 안에 로그인이 승인되지 않았습니다. 다시 시작하세요.", "لم يؤكَّد تسجيل الدخول في الوقت المحدد. ابدأه من جديد.", "समय रहते साइन-इन की पुष्टि नहीं हुई। बस फिर से शुरू करें।"),
    "pl_err_rate_limited": (
        "Steam is refusing more sign-ins for now. Please wait a while.", "Steam nimmt gerade keine weiteren Anmeldungen an. Bitte eine Weile warten.", "Steam refuse d'autres connexions pour l'instant. Patientez un moment.", "Steam no admite más inicios de sesión por ahora. Espera un rato.",
        "Steam per ora rifiuta altri accessi. Attendi un po'.", "A Steam está recusando novos logins por enquanto. Espere um pouco.", "Steam weigert voorlopig nieuwe aanmeldingen. Wacht even.", "Steam na razie odrzuca kolejne logowania. Odczekaj chwilę.",
        "Steam пока не принимает новые входы. Подождите немного.", "Steam поки не приймає нові входи. Зачекайте трохи.", "Steam şimdilik yeni girişleri reddediyor. Lütfen biraz bekleyin.", "Steam が一時的にサインインを受け付けていません。しばらくお待ちください。", "Steam 暂时拒绝更多登录。请稍等一会儿。", "Steam 暫時拒絕更多登入。請稍等一會兒。",
        "Steam이 당분간 추가 로그인을 거부합니다. 잠시 기다리세요.", "يرفض Steam المزيد من عمليات تسجيل الدخول حاليًا. انتظر قليلًا.", "Steam फ़िलहाल और साइन-इन स्वीकार नहीं कर रहा। थोड़ा रुकें।"),
    "pl_err_protocol": (
        "Steam answered differently than expected. Please sign in on the PC.", "Steam hat anders geantwortet als erwartet. Bitte am PC anmelden.", "Steam a répondu de façon inattendue. Connectez-vous sur le PC.", "Steam respondió de forma inesperada. Inicia sesión en el PC.",
        "Steam ha risposto in modo inatteso. Accedi dal PC.", "A Steam respondeu de forma inesperada. Faça o login no PC.", "Steam antwoordde anders dan verwacht. Meld je aan op de pc.", "Steam odpowiedział inaczej, niż oczekiwano. Zaloguj się na komputerze.",
        "Steam ответил не так, как ожидалось. Войдите на ПК.", "Steam відповів не так, як очікувалося. Увійдіть на ПК.", "Steam beklenmedik bir yanıt verdi. Lütfen bilgisayarda giriş yapın.", "Steam から想定外の応答がありました。PC でサインインしてください。", "Steam 的回应与预期不同。请在电脑上登录。", "Steam 的回應與預期不同。請在電腦上登入。",
        "Steam이 예상과 다르게 응답했습니다. PC에서 로그인하세요.", "ردّ Steam بشكل غير متوقع. سجّل الدخول على الحاسوب.", "Steam ने अपेक्षा से अलग जवाब दिया। कृपया PC पर साइन-इन करें।"),
    "pl_err_verify": (
        "Approved, but Steam's store did not accept the sign-in. Please try again.", "Bestätigt, aber der Steam-Shop hat die Anmeldung nicht angenommen. Bitte noch einmal versuchen.", "Confirmé, mais le magasin Steam n'a pas accepté la connexion. Veuillez réessayer.", "Confirmado, pero la tienda de Steam no aceptó el inicio de sesión. Inténtalo de nuevo.",
        "Confermato, ma il negozio di Steam non ha accettato l'accesso. Riprova.", "Confirmado, mas a loja da Steam não aceitou o login. Tente de novo.", "Bevestigd, maar de Steam-winkel accepteerde de aanmelding niet. Probeer het opnieuw.", "Potwierdzono, ale sklep Steam nie przyjął logowania. Spróbuj ponownie.",
        "Подтверждено, но магазин Steam не принял вход. Попробуйте ещё раз.", "Підтверджено, але крамниця Steam не прийняла вхід. Спробуйте ще раз.", "Onaylandı, ancak Steam mağazası girişi kabul etmedi. Lütfen yeniden deneyin.", "承認されましたが、Steam ストアがサインインを受け付けませんでした。もう一度お試しください。", "已确认，但 Steam 商店未接受此登录。请重试。", "已確認，但 Steam 商店未接受此登入。請重試。",
        "승인했지만 Steam 상점이 로그인을 받아들이지 않았습니다. 다시 시도하세요.", "تم التأكيد، لكن متجر Steam لم يقبل تسجيل الدخول. حاول مرة أخرى.", "पुष्टि हुई, पर Steam स्टोर ने साइन-इन स्वीकार नहीं किया। फिर से कोशिश करें।"),
    "pl_err_account": (
        "Another Steam account approved than the one set on the PC. Nothing was changed.", "Bestätigt hat ein anderes Steam-Konto als das am PC eingestellte. Es wurde nichts geändert.", "Un autre compte Steam que celui réglé sur le PC a confirmé. Rien n'a été modifié.", "Lo confirmó otra cuenta de Steam distinta de la configurada en el PC. No se cambió nada.",
        "Ha confermato un account Steam diverso da quello impostato sul PC. Non è cambiato nulla.", "Quem confirmou foi outra conta Steam, não a configurada no PC. Nada foi alterado.", "Een ander Steam-account dan het op de pc ingestelde heeft bevestigd. Er is niets gewijzigd.", "Potwierdziło inne konto Steam niż ustawione na komputerze. Nic nie zmieniono.",
        "Подтвердил другой аккаунт Steam, не тот, что указан на ПК. Ничего не изменено.", "Підтвердив інший акаунт Steam, не той, що вказаний на ПК. Нічого не змінено.", "Bilgisayarda ayarlı olandan farklı bir Steam hesabı onayladı. Hiçbir şey değiştirilmedi.", "PC に設定されているものとは別の Steam アカウントが承認しました。何も変更していません。", "确认的 Steam 账户与电脑上设置的不同。未做任何更改。", "確認的 Steam 帳戶與電腦上設定的不同。未做任何變更。",
        "PC에 설정된 것과 다른 Steam 계정이 승인했습니다. 바뀐 것은 없습니다.", "أكّد حساب Steam آخر غير المضبوط على الحاسوب. لم يتغيّر شيء.", "PC पर सेट खाते से अलग Steam खाते ने पुष्टि की। कुछ नहीं बदला।"),
}

# Only for the phone apps; {name} becomes their placeholder.
_PHONE: dict[str, tuple[str, ...]] = {
    "login_needed": (
        "“{name}” is signed out of Steam and Free Packages is waiting.", "„{name}“ ist bei Steam abgemeldet und Free Packages wartet.", "« {name} » est déconnecté de Steam et Free Packages attend.", "«{name}» no tiene sesión en Steam y Free Packages está esperando.",
        "\"{name}\" non è connesso a Steam e Free Packages è in attesa.", "“{name}” está desconectado da Steam e o Free Packages está esperando.", "‘{name}’ is afgemeld bij Steam en Free Packages wacht.", "„{name}” jest wylogowany ze Steam, a Free Packages czeka.",
        "«{name}»: вход в Steam не выполнен, Free Packages ждёт.", "«{name}» не ввійшов у Steam, і Free Packages чекає.", "“{name}” Steam oturumunu kapatmış durumda, Free Packages bekliyor.", "「{name}」が Steam からサインアウトされ、Free Packages が待機しています。", "“{name}”已退出 Steam，Free Packages 正在等待。", "「{name}」已登出 Steam，Free Packages 正在等待。",
        "‘{name}’이(가) Steam에서 로그아웃되어 Free Packages가 기다리고 있습니다.", "الحاسوب «{name}» غير مسجّل في Steam وFree Packages ينتظر.", "“{name}” Steam से साइन-आउट है और Free Packages प्रतीक्षा में है।"),
    "login_none": (
        "“{name}” is not signed in to Steam.", "„{name}“ ist nicht bei Steam angemeldet.", "« {name} » n'est pas connecté à Steam.", "«{name}» no tiene sesión en Steam.", "\"{name}\" non è connesso a Steam.", "“{name}” não está conectado à Steam.", "‘{name}’ is niet bij Steam aangemeld.",
        "„{name}” nie jest zalogowany do Steam.", "«{name}»: вход в Steam не выполнен.", "«{name}»: вхід у Steam не виконано.", "“{name}” Steam'e giriş yapmamış.", "「{name}」は Steam にサインインしていません。", "“{name}”未登录 Steam。", "「{name}」未登入 Steam。", "‘{name}’은(는) Steam에 로그인되어 있지 않습니다.",
        "الحاسوب «{name}» غير مسجّل في Steam.", "“{name}” Steam में साइन-इन नहीं है।"),
    "login_open": (
        "Approve in the Steam app", "In der Steam-App bestätigen", "Confirmer dans l'application Steam", "Confirmar en la app de Steam", "Conferma nell'app di Steam", "Confirmar no app da Steam", "Bevestigen in de Steam-app", "Potwierdź w aplikacji Steam", "Подтвердить в приложении Steam",
        "Підтвердити в застосунку Steam", "Steam uygulamasında onayla", "Steam アプリで承認", "在 Steam 应用中确认", "在 Steam 應用程式中確認", "Steam 앱에서 승인", "التأكيد في تطبيق Steam", "Steam ऐप में पुष्टि करें"),
    "login_again": (
        "Open the Steam app again", "Steam-App noch einmal öffnen", "Rouvrir l'application Steam", "Abrir de nuevo la app de Steam", "Riapri l'app di Steam", "Abrir o app da Steam de novo", "Steam-app opnieuw openen", "Otwórz aplikację Steam ponownie", "Открыть приложение Steam ещё раз",
        "Відкрити застосунок Steam ще раз", "Steam uygulamasını yeniden aç", "Steam アプリをもう一度開く", "再次打开 Steam 应用", "再次開啟 Steam 應用程式", "Steam 앱 다시 열기", "فتح تطبيق Steam مجددًا", "Steam ऐप फिर से खोलें"),
    "login_renew": (
        "Renew the Steam sign-in", "Steam-Anmeldung erneuern", "Renouveler la connexion à Steam", "Renovar el inicio de sesión en Steam", "Rinnova l'accesso a Steam", "Renovar o login na Steam", "Steam-aanmelding vernieuwen", "Odnów logowanie do Steam", "Обновить вход в Steam", "Оновити вхід у Steam",
        "Steam girişini yenile", "Steam のサインインを更新", "更新 Steam 登录", "更新 Steam 登入", "Steam 로그인 갱신", "تجديد تسجيل الدخول إلى Steam", "Steam साइन-इन नवीनीकृत करें"),
    "login_starting": (
        "The PC is asking Steam …", "Der PC fragt bei Steam nach …", "Le PC interroge Steam…", "El PC está consultando a Steam…", "Il PC sta chiedendo a Steam…", "O PC está consultando a Steam…", "De pc vraagt het aan Steam …", "Komputer pyta Steam…", "ПК обращается к Steam…", "ПК звертається до Steam…",
        "Bilgisayar Steam'e soruyor…", "PC が Steam に問い合わせています…", "电脑正在向 Steam 请求…", "電腦正在向 Steam 請求…", "PC가 Steam에 요청하는 중…", "الحاسوب يسأل Steam…", "PC Steam से पूछ रहा है…"),
    "login_wait": (
        "Waiting for your approval in the Steam app …", "Warte auf deine Bestätigung in der Steam-App …", "En attente de votre confirmation dans l'application Steam…", "Esperando tu confirmación en la app de Steam…", "In attesa della tua conferma nell'app di Steam…", "Esperando sua confirmação no app da Steam…",
        "Wachten op je bevestiging in de Steam-app …", "Oczekiwanie na potwierdzenie w aplikacji Steam…", "Ожидание подтверждения в приложении Steam…", "Очікування підтвердження в застосунку Steam…", "Steam uygulamasındaki onayınız bekleniyor…", "Steam アプリでの承認を待っています…", "正在等待你在 Steam 应用中确认…", "正在等待你在 Steam 應用程式中確認…",
        "Steam 앱에서 승인하기를 기다리는 중…", "بانتظار تأكيدك في تطبيق Steam…", "Steam ऐप में आपकी पुष्टि की प्रतीक्षा…"),
    "login_check": (
        "Steam shows the device “{name}”. Only approve if you have just tapped here yourself.", "Steam zeigt das Gerät „{name}“. Bestätige nur, wenn du gerade selbst hier getippt hast.", "Steam affiche l'appareil « {name} ». Ne confirmez que si vous venez d'appuyer ici vous-même.",
        "Steam muestra el dispositivo «{name}». Confirma solo si acabas de tocar aquí tú mismo.", "Steam mostra il dispositivo \"{name}\". Conferma solo se hai appena toccato qui di persona.", "A Steam mostra o dispositivo “{name}”. Só confirme se foi você quem acabou de tocar aqui.",
        "Steam toont het apparaat ‘{name}’. Bevestig alleen als je hier net zelf hebt getikt.", "Steam pokazuje urządzenie „{name}”. Potwierdź tylko wtedy, jeśli to Twoje dotknięcie sprzed chwili.", "Steam показывает устройство «{name}». Подтверждайте, только если вы сами только что нажали здесь.",
        "Steam показує пристрій «{name}». Підтверджуйте, лише якщо ви самі щойно натиснули тут.", "Steam “{name}” cihazını gösterir. Yalnızca buraya az önce kendiniz dokunduysanız onaylayın.", "Steam には端末「{name}」と表示されます。今ここをご自身でタップした場合にだけ承認してください。", "Steam 会显示设备“{name}”。仅当刚才是你本人点按时才确认。", "Steam 會顯示裝置「{name}」。僅當剛才是你本人點按時才確認。",
        "Steam에 기기 ‘{name}’이(가) 표시됩니다. 방금 직접 누른 경우에만 승인하세요.", "يعرض Steam الجهاز «{name}». أكّد فقط إن كنت أنت من لمس هنا للتو.", "Steam में डिवाइस “{name}” दिखेगा। तभी पुष्टि करें जब आपने अभी खुद यहाँ टैप किया हो।"),
    "login_scanned": (
        "Opened in the Steam app. Now approve it there.", "In der Steam-App geöffnet. Jetzt dort bestätigen.", "Ouvert dans l'application Steam. Confirmez-le là-bas.", "Abierto en la app de Steam. Ahora confírmalo allí.", "Aperto nell'app di Steam. Ora conferma lì.", "Aberto no app da Steam. Agora confirme por lá.",
        "Geopend in de Steam-app. Bevestig het nu daar.", "Otwarto w aplikacji Steam. Teraz potwierdź tam.", "Открыто в приложении Steam. Теперь подтвердите там.", "Відкрито в застосунку Steam. Тепер підтвердьте там.", "Steam uygulamasında açıldı. Şimdi orada onaylayın.", "Steam アプリで開きました。そこで承認してください。", "已在 Steam 应用中打开，请在那里确认。", "已在 Steam 應用程式中開啟，請在那裡確認。",
        "Steam 앱에서 열렸습니다. 이제 거기서 승인하세요.", "فُتح في تطبيق Steam. أكّد هناك الآن.", "Steam ऐप में खुल गया। अब वहीं पुष्टि करें।"),
    "login_finishing": (
        "Approved. The PC is signing in …", "Bestätigt. Der PC meldet sich an …", "Confirmé. Le PC se connecte…", "Confirmado. El PC está iniciando sesión…", "Confermato. Il PC sta accedendo…", "Confirmado. O PC está entrando…", "Bevestigd. De pc meldt zich aan …", "Potwierdzono. Komputer się loguje…", "Подтверждено. ПК выполняет вход…", "Підтверджено. ПК виконує вхід…",
        "Onaylandı. Bilgisayar giriş yapıyor…", "承認されました。PC がサインインしています…", "已确认。电脑正在登录…", "已確認。電腦正在登入…", "승인되었습니다. PC가 로그인하는 중…", "تم التأكيد. الحاسوب يسجّل الدخول…", "पुष्टि हुई। PC साइन-इन कर रहा है…"),
    "login_done": (
        "Done, “{name}” is signed in to Steam again.", "Geschafft, „{name}“ ist wieder bei Steam angemeldet.", "Terminé, « {name} » est de nouveau connecté à Steam.", "Listo, «{name}» vuelve a tener sesión en Steam.", "Fatto, \"{name}\" è di nuovo connesso a Steam.", "Pronto, “{name}” está conectado à Steam de novo.", "Klaar, ‘{name}’ is weer bij Steam aangemeld.",
        "Gotowe, „{name}” znów jest zalogowany do Steam.", "Готово, «{name}» снова в Steam.", "Готово, «{name}» знову в Steam.", "Tamam, “{name}” yeniden Steam'e giriş yaptı.", "完了しました。「{name}」は再び Steam にサインインしています。", "完成，“{name}”已重新登录 Steam。", "完成，「{name}」已重新登入 Steam。", "완료되었습니다. ‘{name}’이(가) 다시 Steam에 로그인되었습니다.",
        "تم، الحاسوب «{name}» مسجّل في Steam من جديد.", "हो गया, “{name}” फिर से Steam में साइन-इन है।"),
    "login_offline": (
        "The PC cannot reach Steam right now and keeps trying.", "Der PC erreicht Steam gerade nicht und versucht es weiter.", "Le PC n'arrive pas à joindre Steam et continue d'essayer.", "El PC no logra contactar con Steam y sigue intentándolo.", "Il PC non riesce a raggiungere Steam e continua a provare.", "O PC não consegue acessar a Steam agora e continua tentando.",
        "De pc kan Steam nu niet bereiken en blijft het proberen.", "Komputer nie może teraz połączyć się ze Steam i próbuje dalej.", "ПК сейчас не может связаться со Steam и продолжает попытки.", "ПК зараз не може зв'язатися зі Steam і продовжує спроби.", "Bilgisayar şu anda Steam'e ulaşamıyor ve denemeye devam ediyor.", "PC は現在 Steam に接続できず、再試行を続けています。", "电脑目前无法连接 Steam，正在继续尝试。", "電腦目前無法連線到 Steam，正在繼續嘗試。",
        "PC가 지금 Steam에 연결할 수 없어 계속 시도합니다.", "لا يستطيع الحاسوب الوصول إلى Steam الآن ويواصل المحاولة.", "PC अभी Steam तक नहीं पहुँच पा रहा और कोशिश जारी है।"),
    "login_noapp": (
        "The Steam app did not open. Install it, sign in there and tap again.", "Die Steam-App ging nicht auf. Installiere sie, melde dich dort an und tippe noch einmal.", "L'application Steam ne s'est pas ouverte. Installez-la, connectez-vous-y et réessayez.", "La app de Steam no se abrió. Instálala, inicia sesión en ella y vuelve a tocar.", "L'app di Steam non si è aperta. Installala, accedi e tocca di nuovo.",
        "O app da Steam não abriu. Instale-o, entre nele e toque de novo.", "De Steam-app ging niet open. Installeer hem, meld je daar aan en tik opnieuw.", "Aplikacja Steam się nie otworzyła. Zainstaluj ją, zaloguj się w niej i dotknij ponownie.", "Приложение Steam не открылось. Установите его, войдите в нём и нажмите ещё раз.",
        "Застосунок Steam не відкрився. Установіть його, увійдіть у ньому й натисніть ще раз.", "Steam uygulaması açılmadı. Yükleyin, orada giriş yapın ve yeniden dokunun.", "Steam アプリが開きませんでした。インストールしてサインインし、もう一度タップしてください。", "Steam 应用未打开。请安装并在其中登录，然后再点一次。", "Steam 應用程式未開啟。請安裝並在其中登入，然後再點一次。",
        "Steam 앱이 열리지 않았습니다. 설치하고 로그인한 뒤 다시 누르세요.", "لم يفتح تطبيق Steam. ثبّته وسجّل الدخول فيه ثم المس مجددًا.", "Steam ऐप नहीं खुला। उसे इंस्टॉल करें, उसमें साइन-इन करें और फिर टैप करें।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
PHONE_KEYS = {"login_title": "pl_title", "login_plain": "pl_plain", **{key: key for key in _PHONE}}
PHONE_TEXTS = {lang: {name: (_ROWS.get(key) or _PHONE[key])[i] for name, key in PHONE_KEYS.items()}
               for i, lang in enumerate(LANGS)}
assert all(len(row) == len(LANGS) for row in (*_ROWS.values(), *_PHONE.values()))
