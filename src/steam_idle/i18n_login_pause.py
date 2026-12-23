"""Texts for "the Steam sign-in ran out, only Free Packages waits" (v4.4.3) in all 17 languages.

Merged into :data:`i18n.TEXTS`. One row per text, languages in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "free_auth_failed": (
        "The Steam sign-in has expired. Please sign in again: Free Packages → “🌐 Steam Login”.",
        "Die Steam-Anmeldung ist abgelaufen. Bitte neu anmelden: Free Packages → „🌐 Steam-Login“.",
        "La connexion Steam a expiré. Reconnecte-toi : Free Packages → « 🌐 Connexion Steam ».",
        "La sesión de Steam ha caducado. Vuelve a iniciar sesión: Free Packages → «🌐 Inicio de sesión en Steam».",
        "L'accesso a Steam è scaduto. Accedi di nuovo: Free Packages → «🌐 Accesso a Steam».",
        "O login da Steam expirou. Entre novamente: Free Packages → “🌐 Login Steam”.",
        "De Steam-aanmelding is verlopen. Meld je opnieuw aan: Free Packages → “🌐 Steam-aanmelding”.",
        "Logowanie do Steam wygasło. Zaloguj się ponownie: Free Packages → „🌐 Logowanie Steam”.",
        "Вход в Steam истёк. Войдите снова: Free Packages → «🌐 Вход в Steam».",
        "Вхід у Steam завершився. Увійдіть знову: Free Packages → «🌐 Вхід у Steam».",
        "Steam girişinin süresi doldu. Yeniden giriş yapın: Free Packages → “🌐 Steam girişi”.",
        "Steam のログインの有効期限が切れました。もう一度ログインしてください：Free Packages →「🌐 Steam ログイン」。",
        "Steam 登录已过期。请重新登录：Free Packages →“🌐 Steam 登录”。",
        "Steam 登入已過期。請重新登入：Free Packages →「🌐 Steam 登入」。",
        "Steam 로그인이 만료되었습니다. 다시 로그인하세요: Free Packages → “🌐 Steam 로그인”.",
        "انتهت صلاحية تسجيل الدخول إلى Steam. سجّل الدخول مجددًا: Free Packages ← «🌐 تسجيل الدخول إلى Steam».",
        "Steam लॉगिन की अवधि समाप्त हो गई। फिर से साइन इन करें: Free Packages → “🌐 Steam लॉगिन”।"),
    "free_session_expired_badge": (
        "⚠ Steam sign-in expired", "⚠ Steam-Anmeldung abgelaufen", "⚠ Connexion Steam expirée", "⚠ Sesión de Steam caducada",
        "⚠ Accesso a Steam scaduto", "⚠ Login da Steam expirado", "⚠ Steam-aanmelding verlopen", "⚠ Logowanie do Steam wygasło",
        "⚠ Вход в Steam истёк", "⚠ Вхід у Steam завершився", "⚠ Steam girişinin süresi doldu", "⚠ Steam ログインの期限切れ",
        "⚠ Steam 登录已过期", "⚠ Steam 登入已過期", "⚠ Steam 로그인 만료", "⚠ انتهى تسجيل الدخول إلى Steam", "⚠ Steam लॉगिन समाप्त"),
    "free_login_phase": (
        "Paused: sign in", "Pause: bitte anmelden", "En pause : connecte-toi", "En pausa: inicia sesión", "In pausa: accedi",
        "Em pausa: entre na conta", "Gepauzeerd: meld je aan", "Pauza: zaloguj się", "Пауза: войдите", "Пауза: увійдіть",
        "Duraklatıldı: giriş yapın", "一時停止：ログインしてください", "已暂停：请登录", "已暫停：請登入", "일시 정지: 로그인 필요",
        "متوقف مؤقتًا: سجّل الدخول", "रुका हुआ: साइन इन करें"),
    "free_login_paused": (
        "🔑 The Steam sign-in has expired. Only Free Packages is paused, playtime and achievements keep running. Click “🌐 Steam Login” on the Free Packages page, then it continues by itself.",
        "🔑 Die Steam-Anmeldung ist abgelaufen. Nur Free Packages macht Pause, Spielzeit und Achievements laufen weiter. Auf der Seite Free Packages auf „🌐 Steam-Login“ klicken, danach geht es von selbst weiter.",
        "🔑 La connexion Steam a expiré. Seul Free Packages est en pause, le temps de jeu et les succès continuent. Clique sur « 🌐 Connexion Steam » sur la page Free Packages, la suite reprend toute seule.",
        "🔑 La sesión de Steam ha caducado. Solo Free Packages está en pausa, el tiempo de juego y los logros siguen. Haz clic en «🌐 Inicio de sesión en Steam» en la página Free Packages y continuará por sí solo.",
        "🔑 L'accesso a Steam è scaduto. Solo Free Packages è in pausa, tempo di gioco e achievement continuano. Fai clic su «🌐 Accesso a Steam» nella pagina Free Packages, poi riprende da solo.",
        "🔑 O login da Steam expirou. Só o Free Packages está em pausa, o tempo de jogo e as conquistas continuam. Clique em “🌐 Login Steam” na página Free Packages e ele continua sozinho.",
        "🔑 De Steam-aanmelding is verlopen. Alleen Free Packages is gepauzeerd, speeltijd en achievements lopen door. Klik op de pagina Free Packages op “🌐 Steam-aanmelding”, daarna gaat het vanzelf verder.",
        "🔑 Logowanie do Steam wygasło. Wstrzymano tylko Free Packages, czas gry i osiągnięcia działają dalej. Kliknij „🌐 Logowanie Steam” na stronie Free Packages, a reszta ruszy sama.",
        "🔑 Вход в Steam истёк. На паузе только Free Packages, время игры и достижения продолжаются. Нажмите «🌐 Вход в Steam» на странице Free Packages, и работа продолжится сама.",
        "🔑 Вхід у Steam завершився. На паузі лише Free Packages, час гри та досягнення тривають. Натисніть «🌐 Вхід у Steam» на сторінці Free Packages, і робота продовжиться сама.",
        "🔑 Steam girişinin süresi doldu. Yalnızca Free Packages duraklatıldı, oyun süresi ve başarımlar devam ediyor. Free Packages sayfasında “🌐 Steam girişi”ne tıklayın, gerisi kendiliğinden sürer.",
        "🔑 Steam のログインの有効期限が切れました。一時停止したのは Free Packages だけで、プレイ時間と実績は続いています。Free Packages ページの「🌐 Steam ログイン」を押すと、自動で再開します。",
        "🔑 Steam 登录已过期。仅 Free Packages 暂停，游戏时长和成就继续运行。在 Free Packages 页面点击“🌐 Steam 登录”，之后会自动继续。",
        "🔑 Steam 登入已過期。僅 Free Packages 暫停，遊戲時數和成就繼續執行。在 Free Packages 頁面點擊「🌐 Steam 登入」，之後會自動繼續。",
        "🔑 Steam 로그인이 만료되었습니다. Free Packages만 일시 정지되고 플레이 시간과 도전 과제는 계속됩니다. Free Packages 페이지에서 “🌐 Steam 로그인”을 누르면 자동으로 이어집니다.",
        "🔑 انتهت صلاحية تسجيل الدخول إلى Steam. توقف Free Packages فقط مؤقتًا، ويستمر وقت اللعب والإنجازات. انقر «🌐 تسجيل الدخول إلى Steam» في صفحة Free Packages وسيتابع تلقائيًا.",
        "🔑 Steam लॉगिन की अवधि समाप्त हो गई। केवल Free Packages रुका है, खेल का समय और उपलब्धियाँ चलती रहती हैं। Free Packages पेज पर “🌐 Steam लॉगिन” पर क्लिक करें, फिर यह अपने आप आगे बढ़ेगा।"),
    "free_login_back": (
        "🔑 The Steam sign-in works again, Free Packages continues.", "🔑 Die Steam-Anmeldung klappt wieder, Free Packages macht weiter.",
        "🔑 La connexion Steam fonctionne à nouveau, Free Packages continue.", "🔑 La sesión de Steam vuelve a funcionar, Free Packages continúa.",
        "🔑 L'accesso a Steam funziona di nuovo, Free Packages continua.", "🔑 O login da Steam voltou a funcionar, o Free Packages continua.",
        "🔑 De Steam-aanmelding werkt weer, Free Packages gaat verder.", "🔑 Logowanie do Steam znów działa, Free Packages kontynuuje.",
        "🔑 Вход в Steam снова работает, Free Packages продолжает.", "🔑 Вхід у Steam знову працює, Free Packages продовжує.",
        "🔑 Steam girişi yeniden çalışıyor, Free Packages devam ediyor.", "🔑 Steam に再びログインできました。Free Packages を再開します。",
        "🔑 Steam 登录已恢复，Free Packages 继续。", "🔑 Steam 登入已恢復，Free Packages 繼續。", "🔑 Steam 로그인이 다시 작동하여 Free Packages를 계속합니다.",
        "🔑 عاد تسجيل الدخول إلى Steam للعمل، ويتابع Free Packages.", "🔑 Steam लॉगिन फिर काम कर रहा है, Free Packages जारी है।"),
    "free_login_not_kept": (
        "ℹ Steam did not keep this sign-in, so it cannot be renewed by itself. Tick “Remember me” next time you sign in.",
        "ℹ Steam hat sich diese Anmeldung nicht gemerkt, sie kann sich also nicht selbst erneuern. Beim nächsten Anmelden „Angemeldet bleiben“ ankreuzen.",
        "ℹ Steam n'a pas mémorisé cette connexion, elle ne peut donc pas se renouveler seule. Coche « Se souvenir de moi » la prochaine fois.",
        "ℹ Steam no ha recordado esta sesión, así que no puede renovarse sola. Marca «Recordarme» la próxima vez que inicies sesión.",
        "ℹ Steam non ha memorizzato questo accesso, quindi non può rinnovarsi da solo. La prossima volta spunta «Ricordami».",
        "ℹ A Steam não guardou este login, então ele não pode se renovar sozinho. Marque “Lembrar de mim” da próxima vez.",
        "ℹ Steam heeft deze aanmelding niet onthouden, dus ze kan zichzelf niet vernieuwen. Vink de volgende keer “Mij onthouden” aan.",
        "ℹ Steam nie zapamiętał tego logowania, więc nie odnowi się ono samo. Następnym razem zaznacz „Zapamiętaj mnie”.",
        "ℹ Steam не запомнил этот вход, поэтому он не сможет обновиться сам. В следующий раз отметьте «Запомнить меня».",
        "ℹ Steam не запам'ятав цей вхід, тому він не зможе оновитися сам. Наступного разу позначте «Запам'ятати мене».",
        "ℹ Steam bu girişi hatırlamadı, bu yüzden kendiliğinden yenilenemez. Bir dahaki sefere “Beni hatırla”yı işaretleyin.",
        "ℹ Steam がこのログインを記憶していないため、自動更新できません。次回は「ログイン情報を記憶する」にチェックを入れてください。",
        "ℹ Steam 没有记住这次登录，因此无法自动续期。下次登录时请勾选“记住我”。",
        "ℹ Steam 沒有記住這次登入，因此無法自動更新。下次登入時請勾選「記住我」。",
        "ℹ Steam이 이 로그인을 기억하지 않아 자동으로 갱신할 수 없습니다. 다음에는 “로그인 정보 저장”을 선택하세요.",
        "ℹ لم يتذكر Steam تسجيل الدخول هذا، لذا لا يمكن تجديده تلقائيًا. فعّل «تذكرني» في المرة القادمة.",
        "ℹ Steam ने यह लॉगिन याद नहीं रखा, इसलिए यह अपने आप नवीनीकृत नहीं हो सकता। अगली बार “मुझे याद रखें” पर निशान लगाएँ।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
