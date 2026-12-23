"""Texts of "your own game while Steam's places are full" (v4.4.2) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. ``flutter_preview/lib/core/limit_watch_texts.dart``
and the l10n tables of the Flutter app use the same wording (German text = key).
"""
from __future__ import annotations

from .i18n_slot_share import LANGS

_ROWS = {
    "lw_on": (
        "Tell me when I start a game myself and all Steam places are taken",
        "Melden, wenn ich selbst ein Spiel starte und alle Steam-Plätze belegt sind",
        "M'avertir quand je lance moi-même un jeu et que toutes les places Steam sont prises",
        "Avisarme cuando inicio un juego yo mismo y todas las plazas de Steam están ocupadas",
        "Avvisami quando avvio io un gioco e tutti i posti di Steam sono occupati",
        "Avisar quando eu mesmo iniciar um jogo e todas as vagas do Steam estiverem ocupadas",
        "Melden als ik zelf een spel start en alle Steam-plekken bezet zijn",
        "Powiadom, gdy sam uruchamiam grę, a wszystkie miejsca Steam są zajęte",
        "Сообщать, когда я сам запускаю игру, а все места Steam заняты",
        "Повідомляти, коли я сам запускаю гру, а всі місця Steam зайняті",
        "Kendim bir oyun başlattığımda tüm Steam yerleri doluysa bildir",
        "自分でゲームを起動したときに Steam の枠がすべて埋まっていたら知らせる",
        "当我自己启动游戏而 Steam 位置已满时通知我",
        "當我自己啟動遊戲而 Steam 位置已滿時通知我",
        "내가 직접 게임을 시작했는데 Steam 자리가 모두 찼으면 알림",
        "أخبرني عندما أشغّل لعبة بنفسي وتكون كل أماكن Steam مشغولة",
        "जब मैं खुद गेम शुरू करूँ और Steam की सभी जगहें भरी हों तो बताएँ"),
    "lw_on_hint": (
        "Steam counts at most 32 games at once, so your own game may get no playtime. Windows can hold messages back while a full-screen game runs; you then find them in the notification center.",
        "Steam zählt höchstens 32 Spiele gleichzeitig, dein eigenes Spiel bekommt dann womöglich keine Spielzeit. Bei Vollbildspielen kann Windows Meldungen zurückhalten, du findest sie dann im Benachrichtigungscenter.",
        "Steam compte au plus 32 jeux à la fois : ton propre jeu risque de ne pas recevoir de temps de jeu. Pendant un jeu en plein écran, Windows peut retenir les messages ; ils sont alors dans le centre de notifications.",
        "Steam cuenta como máximo 32 juegos a la vez, así que tu propio juego podría no sumar tiempo. Con juegos a pantalla completa Windows puede retener los avisos; los encontrarás en el centro de notificaciones.",
        "Steam conta al massimo 32 giochi alla volta, quindi il tuo gioco potrebbe non ricevere tempo di gioco. Con i giochi a schermo intero Windows può trattenere i messaggi; li trovi nel centro notifiche.",
        "O Steam conta no máximo 32 jogos ao mesmo tempo, então o seu próprio jogo pode não receber tempo de jogo. Em jogos de tela cheia o Windows pode reter as mensagens; elas ficam na central de notificações.",
        "Steam telt hooguit 32 spellen tegelijk, dus je eigen spel krijgt misschien geen speeltijd. Bij spellen op volledig scherm kan Windows meldingen achterhouden; je vindt ze dan in het meldingencentrum.",
        "Steam liczy najwyżej 32 gry naraz, więc twoja własna gra może nie dostać czasu gry. Przy grach pełnoekranowych Windows może wstrzymać komunikaty; znajdziesz je w centrum powiadomień.",
        "Steam считает не более 32 игр одновременно, поэтому ваша собственная игра может не получить времени. Во время полноэкранной игры Windows может придержать сообщения, они будут в центре уведомлений.",
        "Steam рахує не більше 32 ігор одночасно, тож ваша власна гра може не отримати часу. Під час повноекранної гри Windows може притримати повідомлення, вони будуть у центрі сповіщень.",
        "Steam aynı anda en fazla 32 oyun sayar, bu yüzden kendi oyunun oyun süresi almayabilir. Tam ekran oyunlarda Windows iletileri bekletebilir; onları bildirim merkezinde bulursun.",
        "Steam が同時に数えるのは最大 32 本なので、自分のゲームのプレイ時間が増えないことがあります。全画面ゲーム中は Windows が通知を保留することがあり、その場合は通知センターで確認できます。",
        "Steam 最多同时计算 32 个游戏，您自己玩的游戏可能不计时长。全屏游戏运行时 Windows 可能暂不显示消息，可在通知中心查看。",
        "Steam 最多同時計算 32 個遊戲，您自己玩的遊戲可能不計時數。全螢幕遊戲執行時 Windows 可能暫不顯示訊息，可在通知中心查看。",
        "Steam은 동시에 최대 32개 게임만 계산하므로 직접 하는 게임의 플레이 시간이 오르지 않을 수 있습니다. 전체 화면 게임 중에는 Windows가 알림을 보류할 수 있으며, 알림 센터에서 볼 수 있습니다.",
        "يحسب Steam 32 لعبة كحد أقصى في الوقت نفسه، لذا قد لا تحصل لعبتك على وقت لعب. قد يؤجل Windows الرسائل أثناء الألعاب بملء الشاشة، وستجدها في مركز الإشعارات.",
        "Steam एक साथ अधिकतम 32 गेम गिनता है, इसलिए आपके अपने गेम का समय शायद न गिना जाए। फ़ुल-स्क्रीन गेम के दौरान Windows संदेश रोक सकता है; वे सूचना केंद्र में मिलेंगे।"),
    "lw_action": (
        "What happens then", "Was dann passiert", "Ce qui se passe alors", "Qué ocurre entonces", "Cosa succede allora", "O que acontece então",
        "Wat er dan gebeurt", "Co się wtedy dzieje", "Что тогда происходит", "Що тоді відбувається", "O zaman ne olur", "そのときの動作",
        "此时的处理", "此時的處理", "그때의 동작", "ماذا يحدث عندئذ", "तब क्या होता है"),
    "lw_action_tell": (
        "Only tell me", "Nur melden", "Seulement m'avertir", "Solo avisarme", "Solo avvisarmi", "Apenas avisar",
        "Alleen melden", "Tylko powiadom", "Только сообщить", "Лише повідомити", "Yalnızca bildir", "知らせるだけ",
        "仅通知", "僅通知", "알리기만 함", "إخباري فقط", "केवल बताएँ"),
    "lw_action_room": (
        "Tell me, and an idle game makes room", "Melden, und ein Idle-Spiel macht Platz", "M'avertir, et un jeu en idle laisse sa place",
        "Avisarme, y un juego en idle deja sitio", "Avvisarmi, e un gioco in idle fa posto", "Avisar, e um jogo em idle cede a vaga",
        "Melden, en een idle-spel maakt plaats", "Powiadom, a gra w idle zwolni miejsce", "Сообщить, и одна фоновая игра уступит место",
        "Повідомити, і одна фонова гра поступиться місцем", "Bildir ve bekleyen bir oyun yer açsın", "知らせて、放置中のゲームが枠を譲る",
        "通知，并由一个挂机游戏让出位置", "通知，並由一個掛機遊戲讓出位置", "알리고, 방치 중인 게임이 자리를 내줌", "إخباري، وتفسح لعبة خاملة المكان", "बताएँ, और एक आइडल गेम जगह दे"),
    "lw_pause_note": (
        "“Pause while I play a game myself” is on: all idle games pause then anyway.",
        "„Pausieren, während ich selbst spiele“ ist an: Dann pausieren ohnehin alle Idle-Spiele.",
        "« Mettre en pause quand je joue moi-même » est activé : tous les jeux en idle s'arrêtent alors de toute façon.",
        "«Pausar mientras juego yo» está activado: entonces se pausan de todos modos todos los juegos en idle.",
        "«Metti in pausa mentre gioco io» è attivo: in quel caso si fermano comunque tutti i giochi in idle.",
        "“Pausar enquanto eu mesmo jogo” está ativado: nesse caso todos os jogos em idle pausam de qualquer forma.",
        "'Pauzeren als ik zelf een game speel' staat aan: dan pauzeren sowieso alle idle-spellen.",
        "„Wstrzymaj, gdy sam gram” jest włączone: wtedy i tak zatrzymują się wszystkie gry w idle.",
        "«Пауза, пока я сам играю» включена: тогда все фоновые игры и так останавливаются.",
        "«Пауза, поки я сам граю» увімкнена: тоді всі фонові ігри й так зупиняються.",
        "“Ben oynarken duraklat” açık: o zaman bekleyen tüm oyunlar zaten duraklar.",
        "「自分がプレイ中は一時停止」がオンです。その間は放置中のゲームがすべて一時停止します。",
        "“我自己玩游戏时暂停”已开启：届时所有挂机游戏都会暂停。",
        "「我自己玩遊戲時暫停」已開啟：屆時所有掛機遊戲都會暫停。",
        "‘내가 직접 게임을 할 때 일시 정지’가 켜져 있어, 그때는 방치 중인 게임이 모두 멈춥니다.",
        "«إيقاف مؤقت أثناء لعبي بنفسي» مفعّل: تتوقف عندئذ كل الألعاب الخاملة على أي حال.",
        "“जब मैं खुद गेम खेलूँ तो रोकें” चालू है: तब सभी आइडल गेम वैसे भी रुक जाते हैं।"),
    "lw_total": (
        "Counts as full above this many games (1–32)", "Gilt als voll ab mehr als so vielen Spielen (1–32)", "Complet au-delà de ce nombre de jeux (1–32)",
        "Lleno a partir de más de estos juegos (1–32)", "Pieno oltre questo numero di giochi (1–32)", "Cheio acima deste número de jogos (1–32)",
        "Vol boven dit aantal spellen (1–32)", "Pełne powyżej tylu gier (1–32)", "Заполнено, если игр больше (1–32)", "Заповнено, якщо ігор більше (1–32)",
        "Bu sayının üzerinde dolu sayılır (1–32)", "この本数を超えたら満員とみなす（1〜32）", "超过此游戏数即视为已满（1–32）", "超過此遊戲數即視為已滿（1–32）",
        "이 게임 수를 넘으면 가득 찬 것으로 봄 (1–32)", "يُعد ممتلئًا فوق هذا العدد من الألعاب (1–32)", "इतने से ज़्यादा गेम पर भरा माना जाए (1–32)"),
    "lw_seconds": (
        "Check every (seconds)", "Nachsehen alle (Sekunden)", "Vérifier toutes les (secondes)", "Comprobar cada (segundos)", "Controlla ogni (secondi)", "Verificar a cada (segundos)",
        "Controleren om de (seconden)", "Sprawdzaj co (sekundy)", "Проверять каждые (секунды)", "Перевіряти кожні (секунди)", "Kontrol aralığı (saniye)", "確認の間隔（秒）",
        "检查间隔（秒）", "檢查間隔（秒）", "확인 간격 (초)", "التحقق كل (ثانية)", "हर इतने सेकंड में जाँचें"),
    "lw_after": (
        "Only once my game has run for (seconds)", "Erst, wenn mein Spiel so lange läuft (Sekunden)", "Seulement quand mon jeu tourne depuis (secondes)",
        "Solo cuando mi juego lleve en marcha (segundos)", "Solo quando il mio gioco è attivo da (secondi)", "Só quando meu jogo estiver rodando há (segundos)",
        "Pas als mijn spel zo lang loopt (seconden)", "Dopiero gdy moja gra działa tyle (sekundy)", "Только когда моя игра идёт уже (секунды)",
        "Лише коли моя гра йде вже (секунди)", "Ancak oyunum bu kadar çalışınca (saniye)", "自分のゲームがこの秒数動いてから", "仅当我的游戏已运行（秒）", "僅當我的遊戲已執行（秒）",
        "내 게임이 이만큼 실행된 뒤에만 (초)", "فقط بعد أن تعمل لعبتي هذه المدة (ثوانٍ)", "जब मेरा गेम इतने सेकंड चल चुका हो तभी"),
    "lw_repeat": (
        "Remind me every (minutes, 0 = once per game)", "Erneut erinnern alle (Minuten, 0 = einmal pro Spiel)", "Rappeler toutes les (minutes, 0 = une fois par jeu)",
        "Recordar cada (minutos, 0 = una vez por juego)", "Ricorda ogni (minuti, 0 = una volta per gioco)", "Lembrar a cada (minutos, 0 = uma vez por jogo)",
        "Opnieuw herinneren om de (minuten, 0 = één keer per spel)", "Przypominaj co (minuty, 0 = raz na grę)", "Напоминать каждые (минуты, 0 = один раз за игру)",
        "Нагадувати кожні (хвилини, 0 = раз на гру)", "Yeniden hatırlat (dakika, 0 = oyun başına bir kez)", "再通知の間隔（分、0 = ゲームごとに 1 回）",
        "再次提醒间隔（分钟，0 = 每个游戏一次）", "再次提醒間隔（分鐘，0 = 每個遊戲一次）", "다시 알림 간격 (분, 0 = 게임당 한 번)",
        "تذكير كل (دقيقة، 0 = مرة لكل لعبة)", "हर इतने मिनट में याद दिलाएँ (0 = हर गेम पर एक बार)"),
    "lw_desktop": (
        "Notification on this PC", "Benachrichtigung an diesem PC", "Notification sur ce PC", "Notificación en este PC", "Notifica su questo PC", "Notificação neste PC",
        "Melding op deze pc", "Powiadomienie na tym komputerze", "Уведомление на этом ПК", "Сповіщення на цьому ПК", "Bu bilgisayarda bildirim", "この PC に通知",
        "在此电脑上通知", "在此電腦上通知", "이 PC에 알림", "إشعار على هذا الكمبيوتر", "इस PC पर सूचना"),
    "lw_phone": (
        "Message in the phone app", "Meldung in der Handy-App", "Message dans l'application mobile", "Aviso en la app del móvil", "Messaggio nell'app del telefono", "Mensagem no app do celular",
        "Melding in de telefoon-app", "Komunikat w aplikacji na telefonie", "Сообщение в приложении на телефоне", "Повідомлення в застосунку на телефоні", "Telefon uygulamasında ileti", "スマホアプリに通知",
        "在手机应用中通知", "在手機應用程式中通知", "휴대폰 앱에 알림", "رسالة في تطبيق الهاتف", "फ़ोन ऐप में संदेश"),
    "lw_title": (
        "All Steam places are taken", "Alle Steam-Plätze sind belegt", "Toutes les places Steam sont prises", "Todas las plazas de Steam están ocupadas",
        "Tutti i posti di Steam sono occupati", "Todas as vagas do Steam estão ocupadas", "Alle Steam-plekken zijn bezet", "Wszystkie miejsca Steam są zajęte",
        "Все места Steam заняты", "Усі місця Steam зайняті", "Tüm Steam yerleri dolu", "Steam の枠がすべて埋まっています", "Steam 位置已满", "Steam 位置已滿",
        "Steam 자리가 모두 찼습니다", "كل أماكن Steam مشغولة", "Steam की सभी जगहें भरी हैं"),
    "lw_text": (
        "You started {game} while {count} idle games are running. Steam counts at most 32 at once, so it may get no playtime.",
        "Du hast {game} gestartet, während {count} Idle-Spiele laufen. Steam zählt höchstens 32 gleichzeitig, womöglich bekommt es keine Spielzeit.",
        "Tu as lancé {game} alors que {count} jeux tournent en idle. Steam en compte au plus 32 à la fois, il risque de ne pas recevoir de temps de jeu.",
        "Has iniciado {game} con {count} juegos en idle. Steam cuenta como máximo 32 a la vez, así que podría no sumar tiempo de juego.",
        "Hai avviato {game} mentre {count} giochi sono in idle. Steam ne conta al massimo 32 alla volta, potrebbe non ricevere tempo di gioco.",
        "Você iniciou {game} com {count} jogos em idle. O Steam conta no máximo 32 ao mesmo tempo, então ele pode não receber tempo de jogo.",
        "Je hebt {game} gestart terwijl {count} idle-spellen lopen. Steam telt er hooguit 32 tegelijk, dus het krijgt misschien geen speeltijd.",
        "Uruchomiono {game}, a w idle działa {count} gier. Steam liczy najwyżej 32 naraz, więc gra może nie dostać czasu.",
        "Вы запустили {game}, а в фоне идут игры: {count}. Steam считает не более 32 одновременно, время может не засчитаться.",
        "Ви запустили {game}, а у фоні йдуть ігри: {count}. Steam рахує не більше 32 одночасно, час може не зарахуватися.",
        "{count} oyun beklerken {game} başlatıldı. Steam aynı anda en fazla 32 oyun sayar, oyun süresi almayabilir.",
        "{count} 本を放置中に {game} を起動しました。Steam が同時に数えるのは最大 32 本なので、プレイ時間が増えないことがあります。",
        "您启动了 {game}，同时有 {count} 个挂机游戏在运行。Steam 最多同时计算 32 个，它可能不计时长。",
        "您啟動了 {game}，同時有 {count} 個掛機遊戲在執行。Steam 最多同時計算 32 個，它可能不計時數。",
        "게임 {count}개를 방치하는 중에 {game} 게임을 시작했습니다. Steam은 동시에 최대 32개만 계산하므로 플레이 시간이 오르지 않을 수 있습니다.",
        "شغّلت {game} بينما تعمل {count} لعبة خاملة. يحسب Steam 32 كحد أقصى في الوقت نفسه، لذا قد لا تحصل على وقت لعب.",
        "{count} आइडल गेम चलते समय आपने {game} शुरू किया। Steam एक साथ अधिकतम 32 गिनता है, इसलिए शायद इसका समय न गिना जाए।"),
    "lw_then_tell": (
        "Stop an idle game to make room.", "Beende ein Idle-Spiel, um Platz zu machen.", "Arrête un jeu en idle pour faire de la place.", "Detén un juego en idle para dejar sitio.",
        "Ferma un gioco in idle per fare posto.", "Pare um jogo em idle para liberar uma vaga.", "Stop een idle-spel om plaats te maken.", "Zatrzymaj jedną grę w idle, aby zwolnić miejsce.",
        "Остановите одну фоновую игру, чтобы освободить место.", "Зупиніть одну фонову гру, щоб звільнити місце.", "Yer açmak için bekleyen bir oyunu durdur.", "枠を空けるには放置中のゲームを 1 本止めてください。",
        "请停止一个挂机游戏以腾出位置。", "請停止一個掛機遊戲以騰出位置。", "자리를 만들려면 방치 중인 게임 하나를 멈추세요.", "أوقف لعبة خاملة لإفساح المكان.", "जगह बनाने के लिए एक आइडल गेम रोकें।"),
    "lw_then_room": (
        "An idle game is making room.", "Ein Idle-Spiel macht jetzt Platz.", "Un jeu en idle laisse sa place.", "Un juego en idle deja sitio ahora.", "Un gioco in idle fa posto ora.", "Um jogo em idle está cedendo a vaga.",
        "Een idle-spel maakt nu plaats.", "Jedna gra w idle zwalnia teraz miejsce.", "Одна фоновая игра сейчас уступает место.", "Одна фонова гра зараз поступається місцем.", "Bekleyen bir oyun şimdi yer açıyor.", "放置中のゲームが枠を譲ります。",
        "一个挂机游戏正在让出位置。", "一個掛機遊戲正在讓出位置。", "방치 중인 게임 하나가 자리를 내줍니다.", "لعبة خاملة تفسح المكان الآن.", "एक आइडल गेम अब जगह दे रहा है।"),
    "lw_then_pause": (
        "Idling pauses now until you close it.", "Das Idlen pausiert jetzt, bis du es schließt.", "L'idle se met en pause jusqu'à ce que tu le fermes.", "El idle se pausa hasta que lo cierres.",
        "L'idle va in pausa finché non lo chiudi.", "O idle pausa agora até você fechá-lo.", "Het idlen pauzeert nu tot je het sluit.", "Idlowanie zatrzymuje się, dopóki jej nie zamkniesz.",
        "Фоновые игры приостановлены, пока вы её не закроете.", "Фонові ігри призупинено, доки ви її не закриєте.", "Sen kapatana kadar bekletme duraklıyor.", "閉じるまで放置を一時停止します。",
        "挂机现已暂停，直到您关闭它。", "掛機現已暫停，直到您關閉它。", "이 게임을 닫을 때까지 방치를 일시 정지합니다.", "يتوقف التشغيل الخامل مؤقتًا حتى تغلقها.", "जब तक आप इसे बंद नहीं करते, आइडलिंग रुकी रहेगी।"),
    "lw_log_room": (
        "⇄ {name} pauses, makes room for your own game and continues afterwards.", "⇄ {name} pausiert, macht Platz für dein eigenes Spiel und läuft danach weiter.",
        "⇄ {name} se met en pause, laisse sa place à ton jeu et reprend ensuite.", "⇄ {name} se pausa, deja sitio a tu juego y sigue después.",
        "⇄ {name} va in pausa, fa posto al tuo gioco e poi riprende.", "⇄ {name} pausa, cede a vaga ao seu jogo e continua depois.",
        "⇄ {name} pauzeert, maakt plaats voor je eigen spel en gaat daarna verder.", "⇄ {name} wstrzymuje się, zwalnia miejsce dla twojej gry i potem działa dalej.",
        "⇄ {name} приостанавливается, уступает место вашей игре и затем продолжает.", "⇄ {name} призупиняється, поступається місцем вашій грі й потім продовжує.",
        "⇄ {name} duraklıyor, kendi oyununa yer açıyor ve sonra devam ediyor.", "⇄ {name} を一時停止し、自分のゲームに枠を譲ります。終了後に再開します。",
        "⇄ {name} 暂停，为您自己的游戏让出位置，之后继续。", "⇄ {name} 暫停，為您自己的遊戲讓出位置，之後繼續。", "⇄ {name} 일시 정지, 직접 하는 게임에 자리를 내주고 나중에 계속합니다.",
        "⇄ {name} تتوقف مؤقتًا وتفسح المكان للعبتك ثم تستمر.", "⇄ {name} रुकता है, आपके गेम को जगह देता है और बाद में जारी रहता है।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
