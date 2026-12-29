"""Texts of "invisible to the friends while games idle" (v3.2.9) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "inv_title": (
        "Invisible to friends", "Für Freunde unsichtbar", "Invisible pour les amis", "Invisible para los amigos", "Invisibile agli amici", "Invisível para os amigos",
        "Onzichtbaar voor vrienden", "Niewidoczny dla znajomych", "Невидимость для друзей", "Невидимість для друзів", "Arkadaşlara görünmez", "フレンドから見えなくする",
        "对好友隐身", "對好友隱身", "친구에게 숨기기", "غير مرئي للأصدقاء", "दोस्तों से अदृश्य"),
    "inv_about": (
        "While games idle, Steam shows you as offline to your friends. Afterwards your old status comes back. It changes nothing about your profile: the hours and the recently played games stay visible there, as your privacy settings allow.",
        "Während Spiele idlen, zeigt Steam dich deinen Freunden als offline an. Danach kommt dein alter Status zurück. An deinem Profil ändert das nichts: Stunden und zuletzt gespielte Spiele bleiben dort sichtbar, so wie deine Privatsphäre-Einstellungen es erlauben.",
        "Pendant que des jeux tournent, Steam vous montre hors ligne à vos amis. Ensuite, votre ancien statut revient. Votre profil ne change pas : les heures et les jeux récents y restent visibles, selon vos réglages de confidentialité.",
        "Mientras los juegos corren, Steam te muestra desconectado ante tus amigos. Después vuelve tu estado anterior. Tu perfil no cambia: las horas y los juegos recientes siguen visibles allí, según tus ajustes de privacidad.",
        "Mentre i giochi girano, Steam ti mostra offline agli amici. Poi torna il tuo stato precedente. Il profilo non cambia: le ore e i giochi recenti restano visibili lì, secondo le tue impostazioni di privacy.",
        "Enquanto os jogos rodam, o Steam mostra você offline para os amigos. Depois, seu status anterior volta. O perfil não muda: as horas e os jogos recentes continuam visíveis lá, conforme suas configurações de privacidade.",
        "Terwijl er spellen draaien, toont Steam je als offline aan je vrienden. Daarna komt je oude status terug. Aan je profiel verandert niets: de uren en recent gespeelde spellen blijven daar zichtbaar, volgens je privacy-instellingen.",
        "Gdy gry nabijają czas, Steam pokazuje cię znajomym jako offline. Potem wraca twój poprzedni status. Profil się nie zmienia: godziny i ostatnio uruchamiane gry są tam nadal widoczne, zgodnie z ustawieniami prywatności.",
        "Пока игры набирают время, Steam показывает вас друзьям не в сети. Потом возвращается прежний статус. Профиль не меняется: часы и недавние игры видны там, как позволяют ваши настройки приватности.",
        "Поки ігри набирають час, Steam показує вас друзям не в мережі. Потім повертається попередній статус. Профіль не змінюється: години й нещодавні ігри видно там, як дозволяють ваші налаштування приватності.",
        "Oyunlar çalışırken Steam sizi arkadaşlarınıza çevrimdışı gösterir. Sonra eski durumunuz geri gelir. Profiliniz değişmez: saatler ve son oynanan oyunlar, gizlilik ayarlarınızın izin verdiği kadar orada görünür kalır.",
        "ゲームの放置中、Steamはフレンドにあなたをオフラインとして表示します。終わると元の状態に戻ります。プロフィールは変わりません。プレイ時間と最近プレイしたゲームは、プライバシー設定に従って表示されたままです。",
        "游戏挂机时，Steam 会向好友显示您处于离线状态。之后恢复原来的状态。个人资料不受影响：游戏时长和最近玩过的游戏仍会按您的隐私设置显示。",
        "遊戲掛機時，Steam 會向好友顯示您處於離線狀態。之後恢復原來的狀態。個人檔案不受影響：遊戲時數和最近玩過的遊戲仍會依您的隱私設定顯示。",
        "게임이 방치되는 동안 Steam은 친구에게 오프라인으로 표시합니다. 끝나면 이전 상태로 돌아옵니다. 프로필은 바뀌지 않습니다. 플레이 시간과 최근 플레이한 게임은 개인정보 설정에 따라 계속 보입니다.",
        "أثناء تشغيل الألعاب يظهرك Steam لأصدقائك غير متصل، ثم تعود حالتك السابقة. لا يتغير شيء في ملفك الشخصي: تبقى الساعات والألعاب الأخيرة ظاهرة هناك وفق إعدادات الخصوصية لديك.",
        "गेम चलते समय Steam आपको दोस्तों को ऑफ़लाइन दिखाता है। बाद में आपकी पुरानी स्थिति लौट आती है। प्रोफ़ाइल नहीं बदलती: घंटे और हाल में खेले गए गेम वहाँ आपकी गोपनीयता सेटिंग के अनुसार दिखते रहते हैं।"),
    "inv_on": (
        "Hide me from friends while games idle", "Beim Idlen vor Freunden verbergen", "Me cacher des amis pendant que les jeux tournent", "Ocultarme de los amigos mientras los juegos corren",
        "Nascondimi agli amici mentre i giochi girano", "Me esconder dos amigos enquanto os jogos rodam", "Verberg me voor vrienden terwijl spellen draaien", "Ukryj mnie przed znajomymi, gdy gry nabijają czas",
        "Скрывать меня от друзей, пока игры набирают время", "Ховати мене від друзів, поки ігри набирають час", "Oyunlar çalışırken beni arkadaşlardan gizle", "放置中はフレンドから隠す",
        "挂机时对好友隐藏我", "掛機時對好友隱藏我", "방치 중에는 친구에게 숨기기", "إخفائي عن الأصدقاء أثناء تشغيل الألعاب", "गेम चलते समय मुझे दोस्तों से छिपाएँ"),
    "inv_status": (
        "Status while idling", "Status beim Idlen", "Statut pendant ce temps", "Estado mientras tanto", "Stato nel frattempo", "Status enquanto isso", "Status intussen", "Status w tym czasie", "Статус в это время", "Статус у цей час",
        "Bu sıradaki durum", "放置中の状態", "挂机时的状态", "掛機時的狀態", "방치 중 상태", "الحالة أثناء ذلك", "उस दौरान स्थिति"),
    "inv_status_invisible": (
        "Invisible, chat keeps working (recommended)", "Unsichtbar, Chat geht weiter (empfohlen)", "Invisible, le chat reste actif (recommandé)", "Invisible, el chat sigue activo (recomendado)",
        "Invisibile, la chat resta attiva (consigliato)", "Invisível, o chat continua (recomendado)", "Onzichtbaar, chat blijft werken (aanbevolen)", "Niewidoczny, czat działa dalej (zalecane)",
        "Невидимка, чат работает (рекомендуется)", "Невидимка, чат працює (рекомендовано)", "Görünmez, sohbet çalışır (önerilen)", "ログイン状態を隠す、チャットは使える（推奨）", "隐身，聊天仍可用（推荐）", "隱身，聊天仍可用（建議）",
        "숨김, 채팅은 계속 가능 (권장)", "غير مرئي، وتبقى الدردشة تعمل (موصى به)", "अदृश्य, चैट चलती रहती है (अनुशंसित)"),
    "inv_status_offline": (
        "Offline, without chat", "Offline, ohne Chat", "Hors ligne, sans chat", "Desconectado, sin chat", "Offline, senza chat", "Offline, sem chat", "Offline, zonder chat", "Offline, bez czatu", "Не в сети, без чата", "Не в мережі, без чату",
        "Çevrimdışı, sohbet yok", "オフライン、チャットなし", "离线，无聊天", "離線，無聊天", "오프라인, 채팅 없음", "غير متصل، بدون دردشة", "ऑफ़लाइन, बिना चैट"),
    "inv_after": (
        "Status afterwards", "Status danach", "Statut ensuite", "Estado después", "Stato dopo", "Status depois", "Status daarna", "Status potem", "Статус потом", "Статус потім", "Sonraki durum", "終わった後の状態", "之后的状态", "之後的狀態", "이후 상태", "الحالة بعد ذلك", "बाद की स्थिति"),
    "inv_after_hint": (
        "“As before” only works if Steam tells the program your status. If it does not, nothing is hidden and the log says so. A fixed status always works.",
        "„Wie vorher“ klappt nur, wenn Steam dem Programm deinen Status verrät. Tut es das nicht, wird nichts verborgen und das Protokoll sagt es dir. Ein fester Status geht immer.",
        "« Comme avant » ne marche que si Steam indique votre statut au programme. Sinon, rien n'est caché et le journal le dit. Un statut fixe marche toujours.",
        "«Como antes» solo funciona si Steam le dice tu estado al programa. Si no, no se oculta nada y el registro lo indica. Un estado fijo funciona siempre.",
        "«Come prima» funziona solo se Steam comunica il tuo stato al programma. Altrimenti non viene nascosto nulla e il registro lo dice. Uno stato fisso funziona sempre.",
        "“Como antes” só funciona se o Steam informar seu status ao programa. Se não, nada é escondido e o registro avisa. Um status fixo sempre funciona.",
        "‘Zoals eerst’ werkt alleen als Steam het programma je status vertelt. Zo niet, dan wordt niets verborgen en staat dat in het logboek. Een vaste status werkt altijd.",
        "„Jak wcześniej” działa tylko, gdy Steam poda programowi twój status. Jeśli nie, nic nie zostanie ukryte, a dziennik o tym powie. Stały status działa zawsze.",
        "«Как раньше» работает, только если Steam сообщает программе ваш статус. Если нет, ничего не скрывается, и в журнале будет запись. Постоянный статус работает всегда.",
        "«Як раніше» працює, лише якщо Steam повідомляє програмі ваш статус. Якщо ні, нічого не приховується, і в журналі буде запис. Сталий статус працює завжди.",
        "“Önceki gibi” yalnızca Steam programa durumunuzu söylerse çalışır. Söylemezse hiçbir şey gizlenmez ve günlük bunu yazar. Sabit bir durum her zaman çalışır.",
        "「前と同じ」は、Steamが現在の状態をプログラムに伝えた場合だけ使えます。伝わらないときは何も隠さず、ログに書きます。固定の状態ならいつでも使えます。",
        "只有 Steam 把您的状态告诉本程序时，“和之前一样”才有效。否则不会隐藏，日志中会说明。固定状态始终有效。",
        "只有 Steam 把您的狀態告訴本程式時，「和之前一樣」才有效。否則不會隱藏，記錄中會說明。固定狀態始終有效。",
        "‘이전과 같게’는 Steam이 프로그램에 상태를 알려 줄 때만 됩니다. 알려 주지 않으면 숨기지 않고 로그에 남깁니다. 고정 상태는 항상 됩니다.",
        "خيار «كما كانت» يعمل فقط إذا أخبر Steam البرنامج بحالتك. وإلا فلن يُخفى شيء وسيذكر السجل ذلك. أما الحالة الثابتة فتعمل دائمًا.",
        "“पहले जैसी” तभी काम करती है जब Steam प्रोग्राम को आपकी स्थिति बताए। न बताए तो कुछ नहीं छिपता और लॉग में लिखा होता है। तय स्थिति हमेशा काम करती है।"),
    "inv_after_before": (
        "As before (recommended)", "Wie vorher (empfohlen)", "Comme avant (recommandé)", "Como antes (recomendado)", "Come prima (consigliato)", "Como antes (recomendado)", "Zoals eerst (aanbevolen)", "Jak wcześniej (zalecane)",
        "Как раньше (рекомендуется)", "Як раніше (рекомендовано)", "Önceki gibi (önerilen)", "前と同じ（推奨）", "和之前一样（推荐）", "和之前一樣（建議）", "이전과 같게 (권장)", "كما كانت (موصى به)", "पहले जैसी (अनुशंसित)"),
    "inv_after_nothing": (
        "Stay hidden", "Verborgen bleiben", "Rester caché", "Seguir oculto", "Restare nascosto", "Continuar escondido", "Verborgen blijven", "Pozostań ukryty", "Оставаться скрытым", "Залишатися прихованим", "Gizli kal", "隠れたまま", "保持隐藏", "保持隱藏", "계속 숨김", "البقاء مخفيًا", "छिपे रहें"),
    "inv_parts": (
        "Hide me during", "Verbergen bei", "Me cacher pendant", "Ocultarme durante", "Nascondimi durante", "Me esconder durante", "Verberg me tijdens", "Ukrywaj mnie podczas", "Скрывать меня при", "Ховати мене під час", "Şunlarda gizle", "隠す対象", "在以下功能运行时隐藏", "在以下功能執行時隱藏", "숨길 기능", "إخفائي أثناء", "इनके दौरान छिपाएँ"),
    "inv_paused": (
        "Stay hidden while the games are paused", "Auch in Pausen verborgen bleiben", "Rester caché pendant les pauses", "Seguir oculto durante las pausas", "Restare nascosto durante le pause", "Continuar escondido nas pausas",
        "Ook tijdens pauzes verborgen blijven", "Pozostań ukryty także podczas przerw", "Оставаться скрытым и во время пауз", "Залишатися прихованим і під час пауз", "Duraklatmalarda da gizli kal", "一時停止中も隠れたままにする",
        "暂停期间也保持隐藏", "暫停期間也保持隱藏", "일시 정지 중에도 숨김 유지", "البقاء مخفيًا أثناء الإيقاف المؤقت أيضًا", "विराम के दौरान भी छिपे रहें"),
    "inv_own": (
        "Show me while I play a game myself", "Zeigen, wenn ich selbst etwas spiele", "Me montrer quand je joue moi-même", "Mostrarme cuando juego yo mismo", "Mostrami quando gioco io", "Me mostrar quando eu mesmo jogo",
        "Toon me als ik zelf speel", "Pokazuj mnie, gdy sam gram", "Показывать меня, когда я играю сам", "Показувати мене, коли я граю сам", "Kendim oynarken beni göster", "自分でプレイ中は表示する",
        "我自己玩游戏时显示我", "我自己玩遊戲時顯示我", "직접 게임할 때는 보이기", "إظهاري عندما ألعب بنفسي", "जब मैं खुद खेलूँ तब दिखाएँ"),
    "inv_own_hint": (
        "If games keep idling next to your own, your friends see those as well.", "Idlen neben deinem Spiel noch andere weiter, sehen deine Freunde auch die.",
        "Si d'autres jeux tournent à côté du vôtre, vos amis les voient aussi.", "Si otros juegos siguen corriendo junto al tuyo, tus amigos también los ven.",
        "Se altri giochi girano accanto al tuo, i tuoi amici vedono anche quelli.", "Se outros jogos continuarem rodando junto com o seu, seus amigos também os veem.",
        "Als er naast je eigen spel nog andere draaien, zien je vrienden die ook.", "Jeśli obok twojej gry działają inne, znajomi widzą także je.",
        "Если рядом с вашей игрой набирают время другие, друзья видят и их.", "Якщо поруч із вашою грою набирають час інші, друзі бачать і їх.",
        "Kendi oyununuzun yanında başka oyunlar çalışıyorsa arkadaşlarınız onları da görür.", "自分のゲームと並行して放置を続けると、そのゲームもフレンドに見えます。",
        "如果其他游戏与您自己的游戏同时挂机，好友也会看到它们。", "如果其他遊戲與您自己的遊戲同時掛機，好友也會看到它們。",
        "직접 하는 게임과 함께 다른 게임이 방치되면 친구에게 그것도 보입니다.", "إذا استمرت ألعاب أخرى في العمل بجانب لعبتك فسيراها أصدقاؤك أيضًا.",
        "अगर आपके गेम के साथ दूसरे भी चलते रहें, तो दोस्त उन्हें भी देखते हैं।"),
    "inv_delay": (
        "Come back after the last game (seconds)", "Zurück nach dem letzten Spiel (Sekunden)", "Retour après le dernier jeu (secondes)", "Volver tras el último juego (segundos)", "Ritorno dopo l'ultimo gioco (secondi)", "Voltar após o último jogo (segundos)",
        "Terug na het laatste spel (seconden)", "Powrót po ostatniej grze (sekundy)", "Возврат после последней игры (секунды)", "Повернення після останньої гри (секунди)", "Son oyundan sonra dönüş (saniye)", "最後のゲームから戻すまで（秒）",
        "最后一个游戏结束后恢复（秒）", "最後一個遊戲結束後恢復（秒）", "마지막 게임 후 복귀 (초)", "العودة بعد آخر لعبة (ثوانٍ)", "आखिरी गेम के बाद वापसी (सेकंड)"),
    "inv_respect": (
        "Leave my status alone if I changed it meanwhile", "Status in Ruhe lassen, wenn ich ihn zwischendurch geändert habe", "Ne pas toucher à mon statut si je l'ai changé entre-temps", "No tocar mi estado si lo cambié entretanto",
        "Non toccare il mio stato se l'ho cambiato nel frattempo", "Não mexer no meu status se eu o mudei nesse meio-tempo", "Mijn status met rust laten als ik hem intussen heb gewijzigd", "Nie ruszaj mojego statusu, jeśli go w międzyczasie zmienię",
        "Не трогать статус, если я сам его сменил", "Не чіпати статус, якщо я сам його змінив", "Bu arada durumumu değiştirdiysem dokunma", "途中で自分が変えた状態はそのままにする",
        "如果我中途改过状态，就不再更改", "如果我中途改過狀態，就不再變更", "그사이 내가 바꾼 상태는 그대로 두기", "عدم المساس بحالتي إذا غيّرتها في هذه الأثناء", "बीच में मैंने स्थिति बदली हो तो उसे न छेड़ें"),
    "inv_strict": (
        "Start games only once I am hidden", "Spiele erst starten, wenn ich verborgen bin", "Ne lancer les jeux qu'une fois caché", "Iniciar juegos solo cuando esté oculto", "Avviare i giochi solo quando sono nascosto", "Só iniciar jogos quando eu estiver escondido",
        "Spellen pas starten als ik verborgen ben", "Uruchamiaj gry dopiero, gdy jestem ukryty", "Запускать игры, только когда я скрыт", "Запускати ігри, лише коли я прихований", "Oyunları yalnızca gizlendiğimde başlat", "隠れてからゲームを始める",
        "隐藏后才启动游戏", "隱藏後才啟動遊戲", "숨겨진 뒤에만 게임 시작", "بدء الألعاب فقط بعد إخفائي", "छिपने के बाद ही गेम शुरू करें"),
    "inv_strict_hint": (
        "Otherwise the first game waits 12 seconds at most and starts even if Steam does not play along.", "Sonst wartet das erste Spiel höchstens 12 Sekunden und startet auch dann, wenn Steam nicht mitspielt.",
        "Sinon, le premier jeu attend 12 secondes au plus et démarre même si Steam ne suit pas.", "Si no, el primer juego espera 12 segundos como máximo y empieza aunque Steam no colabore.",
        "Altrimenti il primo gioco aspetta al massimo 12 secondi e parte anche se Steam non collabora.", "Caso contrário, o primeiro jogo espera no máximo 12 segundos e começa mesmo que o Steam não colabore.",
        "Anders wacht het eerste spel hooguit 12 seconden en start het ook als Steam niet meewerkt.", "W przeciwnym razie pierwsza gra czeka najwyżej 12 sekund i rusza nawet, gdy Steam nie współpracuje.",
        "Иначе первая игра ждёт не больше 12 секунд и запускается, даже если Steam не послушался.", "Інакше перша гра чекає щонайбільше 12 секунд і запускається, навіть якщо Steam не послухався.",
        "Aksi hâlde ilk oyun en fazla 12 saniye bekler ve Steam uymasa bile başlar.", "オフの場合、最初のゲームは最大12秒待ち、Steamが応じなくても始まります。",
        "否则第一个游戏最多等待 12 秒，即使 Steam 没有响应也会启动。", "否則第一個遊戲最多等待 12 秒，即使 Steam 沒有回應也會啟動。",
        "끄면 첫 게임은 최대 12초 기다리고 Steam이 따르지 않아도 시작합니다.", "وإلا فستنتظر اللعبة الأولى 12 ثانية على الأكثر وتبدأ حتى إن لم يستجب Steam.",
        "नहीं तो पहला गेम ज़्यादा से ज़्यादा 12 सेकंड रुकता है और Steam न माने तब भी शुरू हो जाता है।"),
    "inv_tell": (
        "Message on PC and phone", "Meldung auf PC und Handy", "Message sur PC et téléphone", "Aviso en PC y móvil", "Avviso su PC e telefono", "Aviso no PC e no celular", "Melding op pc en telefoon", "Powiadomienie na PC i telefonie",
        "Сообщение на ПК и телефоне", "Повідомлення на ПК і телефоні", "Bilgisayar ve telefonda bildirim", "PCとスマホへの通知", "电脑和手机上的通知", "電腦和手機上的通知", "PC와 휴대폰 알림", "إشعار على الحاسوب والهاتف", "PC और फ़ोन पर सूचना"),
    "inv_tell_trouble": (
        "Only if something goes wrong", "Nur wenn etwas nicht klappt", "Seulement en cas de problème", "Solo si algo falla", "Solo se qualcosa va storto", "Só se algo der errado", "Alleen als er iets misgaat", "Tylko gdy coś się nie uda",
        "Только если что-то не так", "Лише якщо щось не так", "Yalnızca sorun olursa", "問題があったときだけ", "仅在出错时", "僅在出錯時", "문제가 있을 때만", "فقط عند حدوث مشكلة", "केवल गड़बड़ी होने पर"),
    "inv_tell_all": (
        "Every time", "Jedes Mal", "À chaque fois", "Cada vez", "Ogni volta", "Toda vez", "Elke keer", "Za każdym razem", "Каждый раз", "Щоразу", "Her seferinde", "毎回", "每次", "每次", "매번", "في كل مرة", "हर बार"),
    "inv_tell_none": (
        "Never", "Nie", "Jamais", "Nunca", "Mai", "Nunca", "Nooit", "Nigdy", "Никогда", "Ніколи", "Hiçbir zaman", "通知しない", "从不", "從不", "안 함", "أبدًا", "कभी नहीं"),
    "inv_show": (
        "Show me now", "Jetzt zeigen", "Me montrer maintenant", "Mostrarme ahora", "Mostrami ora", "Me mostrar agora", "Nu tonen", "Pokaż mnie teraz", "Показать меня сейчас", "Показати мене зараз", "Beni şimdi göster", "今すぐ表示する", "立即显示我", "立即顯示我", "지금 보이기", "إظهاري الآن", "मुझे अभी दिखाएँ"),
    "inv_hide": (
        "Hide me again", "Wieder verbergen", "Me cacher à nouveau", "Ocultarme de nuevo", "Nascondimi di nuovo", "Me esconder de novo", "Weer verbergen", "Ukryj mnie znowu", "Снова скрыть меня", "Знову сховати мене", "Beni yeniden gizle", "もう一度隠す", "再次隐藏我", "再次隱藏我", "다시 숨기기", "إخفائي مجددًا", "मुझे फिर छिपाएँ"),
    "inv_s_invisible": (
        "Invisible", "Unsichtbar", "Invisible", "Invisible", "Invisibile", "Invisível", "Onzichtbaar", "Niewidoczny", "Невидимка", "Невидимка", "Görünmez", "ログイン状態を隠す", "隐身", "隱身", "숨김", "غير مرئي", "अदृश्य"),
    "inv_s_offline": (
        "Offline", "Offline", "Hors ligne", "Desconectado", "Offline", "Offline", "Offline", "Offline", "Не в сети", "Не в мережі", "Çevrimdışı", "オフライン", "离线", "離線", "오프라인", "غير متصل", "ऑफ़लाइन"),
    "inv_s_online": (
        "Online", "Online", "En ligne", "En línea", "Online", "Online", "Online", "Online", "В сети", "У мережі", "Çevrimiçi", "オンライン", "在线", "線上", "온라인", "متصل", "ऑनलाइन"),
    "inv_s_away": (
        "Away", "Abwesend", "Absent", "Ausente", "Assente", "Ausente", "Afwezig", "Zaraz wracam", "Нет на месте", "Немає на місці", "Dışarıda", "退席中", "离开", "離開", "자리 비움", "بالخارج", "दूर"),
    "inv_s_busy": (
        "Busy", "Beschäftigt", "Occupé", "Ocupado", "Occupato", "Ocupado", "Bezig", "Zajęty", "Не беспокоить", "Не турбувати", "Meşgul", "取り込み中", "忙碌", "忙碌", "다른 용무 중", "مشغول", "व्यस्त"),
    "inv_st_off": (
        "Switched off: your friends see what is idling.", "Ausgeschaltet: Deine Freunde sehen, was idlet.", "Désactivé : vos amis voient ce qui tourne.", "Desactivado: tus amigos ven lo que está corriendo.",
        "Disattivato: i tuoi amici vedono cosa gira.", "Desligado: seus amigos veem o que está rodando.", "Uitgeschakeld: je vrienden zien wat er draait.", "Wyłączone: znajomi widzą, co nabija czas.",
        "Выключено: друзья видят, что набирает время.", "Вимкнено: друзі бачать, що набирає час.", "Kapalı: arkadaşlarınız çalışan oyunları görür.", "オフ：放置中のゲームがフレンドに見えます。",
        "已关闭：好友能看到正在挂机的游戏。", "已關閉：好友能看到正在掛機的遊戲。", "꺼짐: 친구에게 방치 중인 게임이 보입니다.", "متوقف: يرى أصدقاؤك ما يعمل.", "बंद: दोस्त देखते हैं कि क्या चल रहा है।"),
    "inv_st_idle": (
        "Ready: your status changes as soon as something idles.", "Bereit: Dein Status wechselt, sobald etwas idlet.", "Prêt : votre statut change dès qu'un jeu tourne.", "Listo: tu estado cambia en cuanto algo empiece a correr.",
        "Pronto: il tuo stato cambia appena qualcosa gira.", "Pronto: seu status muda assim que algo começar a rodar.", "Klaar: je status verandert zodra er iets draait.", "Gotowe: status zmieni się, gdy coś zacznie nabijać czas.",
        "Готово: статус сменится, как только что-то начнёт набирать время.", "Готово: статус зміниться, щойно щось почне набирати час.", "Hazır: bir şey çalışır çalışmaz durumunuz değişir.", "準備完了：放置が始まると状態が変わります。",
        "就绪：一开始挂机就会更改您的状态。", "就緒：一開始掛機就會變更您的狀態。", "준비됨: 방치가 시작되면 상태가 바뀝니다.", "جاهز: تتغير حالتك فور بدء تشغيل أي شيء.", "तैयार: कुछ चलते ही आपकी स्थिति बदल जाएगी।"),
    "inv_st_busy": (
        "Your status is being changed …", "Dein Status wird gerade geändert …", "Changement de statut en cours …", "Cambiando tu estado …", "Cambio di stato in corso …", "Mudando seu status …", "Je status wordt gewijzigd …", "Zmieniam twój status …",
        "Меняю ваш статус …", "Змінюю ваш статус …", "Durumunuz değiştiriliyor …", "状態を変更しています …", "正在更改您的状态 …", "正在變更您的狀態 …", "상태를 바꾸는 중 …", "جارٍ تغيير حالتك …", "आपकी स्थिति बदली जा रही है …"),
    "inv_st_hidden": (
        "Hidden from your friends. Steam status: {status}.", "Vor deinen Freunden verborgen. Steam-Status: {status}.", "Caché de vos amis. Statut Steam : {status}.", "Oculto para tus amigos. Estado de Steam: {status}.",
        "Nascosto ai tuoi amici. Stato di Steam: {status}.", "Escondido dos seus amigos. Status do Steam: {status}.", "Verborgen voor je vrienden. Steam-status: {status}.", "Ukryty przed znajomymi. Status Steam: {status}.",
        "Скрыто от друзей. Статус Steam: {status}.", "Приховано від друзів. Статус Steam: {status}.", "Arkadaşlarınızdan gizli. Steam durumu: {status}.", "フレンドから隠れています。Steamの状態：{status}。",
        "已对好友隐藏。Steam 状态：{status}。", "已對好友隱藏。Steam 狀態：{status}。", "친구에게 숨겨져 있습니다. Steam 상태: {status}.", "مخفي عن أصدقائك. حالة Steam: {status}.", "दोस्तों से छिपा हुआ। Steam स्थिति: {status}।"),
    "inv_st_back": (
        "The old one comes back in {seconds} s.", "Der alte kommt in {seconds} s zurück.", "L'ancien revient dans {seconds} s.", "El anterior vuelve en {seconds} s.", "Quello di prima torna tra {seconds} s.", "O anterior volta em {seconds} s.",
        "De oude komt over {seconds} s terug.", "Poprzedni wróci za {seconds} s.", "Прежний вернётся через {seconds} с.", "Попередній повернеться через {seconds} с.", "Eskisi {seconds} sn içinde geri gelir.", "{seconds}秒後に元に戻ります。",
        "{seconds} 秒后恢复原状态。", "{seconds} 秒後恢復原狀態。", "{seconds}초 뒤 이전 상태로 돌아갑니다.", "تعود السابقة خلال {seconds} ث.", "पुरानी {seconds} से. में लौटेगी।"),
    "inv_st_skip": (
        "You are shown until this run is over. After that it hides you again.", "Du wirst gezeigt, bis dieser Lauf vorbei ist. Beim nächsten wirst du wieder verborgen.",
        "Vous êtes visible jusqu'à la fin de ce passage. Au prochain, vous serez de nouveau caché.", "Se te ve hasta que termine esta ronda. En la siguiente te oculta de nuevo.",
        "Sei visibile fino alla fine di questa esecuzione. Alla prossima sarai di nuovo nascosto.", "Você aparece até esta rodada terminar. Na próxima, será escondido de novo.",
        "Je bent zichtbaar tot deze ronde klaar is. Bij de volgende word je weer verborgen.", "Jesteś widoczny do końca tego przebiegu. Przy następnym znów cię ukryje.",
        "Вас видно до конца этого запуска. В следующий раз вы снова будете скрыты.", "Вас видно до кінця цього запуску. Наступного разу вас знову буде приховано.",
        "Bu çalışma bitene kadar görünürsünüz. Bir sonrakinde yeniden gizlenirsiniz.", "今回の実行が終わるまで表示されます。次回はまた隠れます。",
        "本次运行结束前您可见，下次会再次隐藏。", "本次執行結束前您可見，下次會再次隱藏。",
        "이번 실행이 끝날 때까지 보입니다. 다음에는 다시 숨깁니다.", "ستكون ظاهرًا حتى ينتهي هذا التشغيل، ثم تُخفى مجددًا في المرة التالية.",
        "यह दौर पूरा होने तक आप दिखेंगे। अगली बार फिर छिपा दिया जाएगा।"),
    "inv_unsure": (
        "(Steam does not confirm it.)", "(Steam bestätigt es nicht.)", "(Steam ne le confirme pas.)", "(Steam no lo confirma.)", "(Steam non lo conferma.)", "(O Steam não confirma.)", "(Steam bevestigt het niet.)", "(Steam tego nie potwierdza.)",
        "(Steam этого не подтверждает.)", "(Steam цього не підтверджує.)", "(Steam bunu doğrulamıyor.)", "（Steamからの確認はありません）", "（Steam 未确认）", "（Steam 未確認）", "(Steam이 확인해 주지 않음)", "(لا يؤكد Steam ذلك.)", "(Steam इसकी पुष्टि नहीं करता।)"),
    "inv_log_hide": (
        "Before the games start, your Steam status changes to {status} …", "Bevor die Spiele starten, wechselt dein Steam-Status auf {status} …", "Avant le lancement des jeux, votre statut Steam passe à {status} …", "Antes de iniciar los juegos, tu estado de Steam pasa a {status} …",
        "Prima dell'avvio dei giochi, il tuo stato Steam passa a {status} …", "Antes de os jogos começarem, seu status do Steam muda para {status} …", "Voordat de spellen starten, gaat je Steam-status naar {status} …", "Przed startem gier twój status Steam zmienia się na {status} …",
        "Перед запуском игр статус Steam меняется на {status} …", "Перед запуском ігор статус Steam змінюється на {status} …", "Oyunlar başlamadan Steam durumunuz {status} oluyor …", "ゲームを始める前に、Steamの状態を「{status}」に変えます …",
        "游戏启动前，您的 Steam 状态将改为{status} …", "遊戲啟動前，您的 Steam 狀態將改為{status} …", "게임을 시작하기 전에 Steam 상태를 {status}(으)로 바꿉니다 …", "قبل بدء الألعاب تتغير حالتك على Steam إلى {status} …", "गेम शुरू होने से पहले आपकी Steam स्थिति {status} हो रही है …"),
    "inv_log_back": (
        "Your Steam status is back: {status}.", "Dein Steam-Status ist zurück: {status}.", "Votre statut Steam est de retour : {status}.", "Tu estado de Steam ha vuelto: {status}.", "Il tuo stato Steam è tornato: {status}.", "Seu status do Steam voltou: {status}.",
        "Je Steam-status is terug: {status}.", "Twój status Steam wrócił: {status}.", "Статус Steam вернулся: {status}.", "Статус Steam повернувся: {status}.", "Steam durumunuz geri geldi: {status}.", "Steamの状態を戻しました：{status}。",
        "您的 Steam 状态已恢复：{status}。", "您的 Steam 狀態已恢復：{status}。", "Steam 상태가 돌아왔습니다: {status}.", "عادت حالتك على Steam: {status}.", "आपकी Steam स्थिति लौट आई: {status}।"),
    "inv_log_yours": (
        "You changed your Steam status yourself, so it stays as it is.", "Du hast deinen Steam-Status selbst geändert, also bleibt er so.", "Vous avez changé votre statut Steam vous-même, il reste donc tel quel.", "Cambiaste tu estado de Steam tú mismo, así que se queda como está.",
        "Hai cambiato tu lo stato di Steam, quindi resta così.", "Você mesmo mudou seu status do Steam, então ele fica como está.", "Je hebt je Steam-status zelf gewijzigd, dus die blijft zo.", "Status Steam został zmieniony ręcznie, więc zostaje bez zmian.",
        "Вы сами сменили статус Steam, поэтому он остаётся.", "Ви самі змінили статус Steam, тому він залишається.", "Steam durumunuzu kendiniz değiştirdiniz, öyle kalıyor.", "Steamの状態をご自身で変えたので、そのままにします。",
        "您自己更改了 Steam 状态，因此保持不变。", "您自己變更了 Steam 狀態，因此保持不變。", "직접 Steam 상태를 바꾸셨으므로 그대로 둡니다.", "لقد غيّرت حالتك على Steam بنفسك، لذا تبقى كما هي.", "आपने Steam स्थिति खुद बदली है, इसलिए वह वैसी ही रहेगी।"),
    "inv_why_unknown": (
        "Steam does not tell your current status, so nothing was hidden: nobody could put it back. Choose a fixed status for afterwards.", "Steam verrät deinen jetzigen Status nicht, also wurde nichts verborgen: Niemand könnte ihn zurückholen. Wähle für danach einen festen Status.",
        "Steam n'indique pas votre statut actuel, rien n'a donc été caché : impossible de le rétablir. Choisissez un statut fixe pour la suite.", "Steam no dice tu estado actual, así que no se ocultó nada: nadie podría restaurarlo. Elige un estado fijo para después.",
        "Steam non comunica il tuo stato attuale, quindi nulla è stato nascosto: nessuno potrebbe ripristinarlo. Scegli uno stato fisso per dopo.", "O Steam não informa seu status atual, então nada foi escondido: ninguém poderia restaurá-lo. Escolha um status fixo para depois.",
        "Steam vertelt je huidige status niet, dus is er niets verborgen: niemand zou hem kunnen terugzetten. Kies een vaste status voor daarna.", "Steam nie podaje obecnego statusu, więc nic nie ukryto: nie dałoby się go przywrócić. Wybierz stały status na potem.",
        "Steam не сообщает текущий статус, поэтому ничего не скрыто: вернуть его было бы нельзя. Выберите постоянный статус на потом.", "Steam не повідомляє поточний статус, тому нічого не приховано: повернути його було б неможливо. Виберіть сталий статус на потім.",
        "Steam şu anki durumunuzu söylemiyor, bu yüzden hiçbir şey gizlenmedi: geri getirilemezdi. Sonrası için sabit bir durum seçin.", "Steamが現在の状態を伝えないため、隠しませんでした。元に戻せなくなるからです。終わった後の状態を固定で選んでください。",
        "Steam 未提供您当前的状态，因此没有隐藏，否则无法恢复。请为之后选择一个固定状态。", "Steam 未提供您目前的狀態，因此沒有隱藏，否則無法恢復。請為之後選擇一個固定狀態。",
        "Steam이 현재 상태를 알려 주지 않아 숨기지 않았습니다. 되돌릴 수 없기 때문입니다. 이후 상태를 고정으로 선택하세요.", "لا يخبر Steam بحالتك الحالية، لذا لم يُخفَ شيء لتعذر استعادتها. اختر حالة ثابتة لما بعد ذلك.", "Steam आपकी मौजूदा स्थिति नहीं बताता, इसलिए कुछ नहीं छिपाया गया: उसे लौटाया नहीं जा सकता था। बाद के लिए एक तय स्थिति चुनें।"),
    "inv_why_refused": (
        "Steam did not take the status. Your friends may see the games.", "Steam hat den Status nicht übernommen. Deine Freunde sehen die Spiele vielleicht.", "Steam n'a pas accepté le statut. Vos amis voient peut-être les jeux.", "Steam no aceptó el estado. Puede que tus amigos vean los juegos.",
        "Steam non ha accettato lo stato. I tuoi amici potrebbero vedere i giochi.", "O Steam não aceitou o status. Seus amigos talvez vejam os jogos.", "Steam nam de status niet over. Je vrienden zien de spellen misschien.", "Steam nie przyjął statusu. Znajomi mogą widzieć gry.",
        "Steam не принял статус. Друзья, возможно, видят игры.", "Steam не прийняв статус. Друзі, можливо, бачать ігри.", "Steam durumu kabul etmedi. Arkadaşlarınız oyunları görebilir.", "Steamが状態を受け付けませんでした。フレンドにゲームが見えるかもしれません。",
        "Steam 未接受该状态，好友可能会看到游戏。", "Steam 未接受該狀態，好友可能會看到遊戲。", "Steam이 상태를 받아들이지 않았습니다. 친구에게 게임이 보일 수 있습니다.", "لم يقبل Steam الحالة. قد يرى أصدقاؤك الألعاب.", "Steam ने स्थिति नहीं मानी। दोस्त गेम देख सकते हैं।"),
    "inv_why_open": (
        "Steam could not be reached to change your status. Your friends may see the games.", "Steam war nicht erreichbar, um deinen Status zu ändern. Deine Freunde sehen die Spiele vielleicht.", "Impossible de joindre Steam pour changer votre statut. Vos amis voient peut-être les jeux.", "No se pudo contactar con Steam para cambiar tu estado. Puede que tus amigos vean los juegos.",
        "Impossibile raggiungere Steam per cambiare lo stato. I tuoi amici potrebbero vedere i giochi.", "Não foi possível falar com o Steam para mudar seu status. Seus amigos talvez vejam os jogos.", "Steam was niet bereikbaar om je status te wijzigen. Je vrienden zien de spellen misschien.", "Nie udało się połączyć ze Steam, by zmienić status. Znajomi mogą widzieć gry.",
        "Не удалось обратиться к Steam, чтобы сменить статус. Друзья, возможно, видят игры.", "Не вдалося звернутися до Steam, щоб змінити статус. Друзі, можливо, бачать ігри.", "Durumunuzu değiştirmek için Steam'e ulaşılamadı. Arkadaşlarınız oyunları görebilir.", "Steamに接続できず、状態を変えられませんでした。フレンドにゲームが見えるかもしれません。",
        "无法联系 Steam 更改状态，好友可能会看到游戏。", "無法聯絡 Steam 變更狀態，好友可能會看到遊戲。", "상태를 바꾸기 위해 Steam에 연결할 수 없었습니다. 친구에게 게임이 보일 수 있습니다.", "تعذر الوصول إلى Steam لتغيير حالتك. قد يرى أصدقاؤك الألعاب.", "स्थिति बदलने के लिए Steam तक नहीं पहुँचा जा सका। दोस्त गेम देख सकते हैं।"),
    "inv_why_stuck": (
        "Your Steam status could not be put back. Please choose {status} in the friends list yourself.", "Dein Steam-Status ließ sich nicht zurückstellen. Wähle in der Freundesliste bitte selbst {status}.", "Votre statut Steam n'a pas pu être rétabli. Choisissez vous-même {status} dans la liste d'amis.", "No se pudo restaurar tu estado de Steam. Elige tú mismo {status} en la lista de amigos.",
        "Non è stato possibile ripristinare lo stato di Steam. Scegli tu {status} nell'elenco amici.", "Não foi possível restaurar seu status do Steam. Escolha {status} na lista de amigos.", "Je Steam-status kon niet worden teruggezet. Kies zelf {status} in de vriendenlijst.", "Nie udało się przywrócić statusu Steam. Wybierz {status} na liście znajomych.",
        "Не удалось вернуть статус Steam. Выберите «{status}» в списке друзей сами.", "Не вдалося повернути статус Steam. Виберіть «{status}» у списку друзів самі.", "Steam durumunuz geri alınamadı. Lütfen arkadaş listesinden {status} seçin.", "Steamの状態を戻せませんでした。フレンドリストで「{status}」を選んでください。",
        "无法恢复您的 Steam 状态。请在好友列表中自行选择{status}。", "無法恢復您的 Steam 狀態。請在好友名單中自行選擇{status}。", "Steam 상태를 되돌리지 못했습니다. 친구 목록에서 {status}을(를) 직접 선택하세요.", "تعذرت استعادة حالتك على Steam. اختر {status} بنفسك في قائمة الأصدقاء.", "आपकी Steam स्थिति लौटाई नहीं जा सकी। कृपया मित्र सूची में खुद {status} चुनें।"),
    "inv_wait": (
        "The games wait until it works.", "Die Spiele warten, bis es klappt.", "Les jeux attendent que ça marche.", "Los juegos esperan hasta que funcione.", "I giochi aspettano finché non funziona.", "Os jogos esperam até funcionar.", "De spellen wachten tot het lukt.", "Gry czekają, aż się uda.",
        "Игры ждут, пока не получится.", "Ігри чекають, доки не вийде.", "Oyunlar bu çalışana kadar bekler.", "うまくいくまでゲームは待ちます。", "游戏会等到成功为止。", "遊戲會等到成功為止。", "될 때까지 게임이 기다립니다.", "تنتظر الألعاب حتى ينجح ذلك.", "काम होने तक गेम रुके रहेंगे।"),
}
_SAME = {"inv_after_online": "inv_s_online", "inv_after_away": "inv_s_away", "inv_after_busy": "inv_s_busy", "inv_log_hidden": "inv_st_hidden"}
_ROWS.update({key: _ROWS[source] for key, source in _SAME.items()})

TEXTS: dict[str, dict[str, str]] = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
