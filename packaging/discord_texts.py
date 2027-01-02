"""Every language of the Discord server (packaging/discord_desk.py): names of the channels, topics and rules.

The channel names are lower case without spaces, as Discord wants them. The change
logs are "changelog" in English and "changelog-de", "changelog-it" and so on in the others.
"""

from __future__ import annotations

import json
import unicodedata
from pathlib import Path
from typing import NamedTuple

# the versions that are worth an announcement, in every language; a new one only needs a line here
BIG = {
    "0.0.1": "🐣", "0.0.4": "👻", "0.0.5": "🖼️", "0.0.8": "🏅", "0.1.0": "📦", "0.1.9": "🎁", "0.3.8": "🐧", "0.4.2": "🦋",
    "0.5.7": "📱", "0.6.5": "📲", "0.7.1": "🃏", "0.7.8": "💾", "1.1.0": "🤖", "1.4.0": "🌍", "1.4.2": "🍏", "1.5.5": "🐳",
    "1.5.8": "🪟", "1.7.7": "🔄", "1.9.2": "🎮", "1.9.5": "🏆", "2.1.6": "🛰️", "2.2.8": "👋", "2.3.2": "🧩", "2.5.0": "🤳",
    "2.5.8": "💬", "2.6.6": "💥", "2.7.8": "🧭", "2.9.0": "🛍️", "3.0.6": "🔢",
}
MORE = {
    "": "Read everything",
    "de": "Alles lesen",
    "fr": "Tout lire",
    "es": "Leer todo",
    "it": "Leggi tutto",
    "pt-BR": "Ler tudo",
    "nl": "Alles lezen",
    "pl": "Czytaj całość",
    "ru": "Читать полностью",
    "uk": "Читати повністю",
    "tr": "Tamamını oku",
    "ja": "全文を読む",
    "ko": "전체 읽기",
    "zh-CN": "阅读全文",
    "zh-TW": "閱讀全文",
    "ar": "اقرأ الكل",
    "hi": "पूरा पढ़ें",
    "id": "Baca semuanya",
    "vi": "Đọc toàn bộ",
    "th": "อ่านทั้งหมด",
    "bn": "সবটা পড়ুন",
    "ur": "سب کچھ پڑھیں",
    "es-419": "Leer todo",
    "pt-PT": "Ler tudo",
    "ms": "Baca semuanya",
    "cs": "Přečíst všechno",
    "hu": "Minden elolvasása",
    "ro": "Citește tot",
    "sv": "Läs allt",
    "el": "Διαβάστε τα όλα",
    "bg": "Прочетете всичко",
    "da": "Læs det hele",
    "fi": "Lue kaikki",
    "nb": "Les alt",
    "hr": "Pročitaj sve",
    "sk": "Prečítajte si všetko",
    "lt": "Perskaitykite viską",
    "sl": "Preberi vse",
    "lv": "Izlasīt visu",
    "et": "Loe kõike",
    "ga": "Léigh gach rud",
}
MAIN = "📌 Start"


class Language(NamedTuple):
    folder: str             # of the change logs
    flag: str
    name: str
    rules: str
    chat: str
    help: str
    bugs: str
    ideas: str
    rules_topic: str
    news_topic: str
    chat_topic: str
    help_topic: str
    bugs_topic: str
    ideas_topic: str
    done: str               # tag for finished posts
    small: str              # a version without anything to tell
    law: tuple[str, ...]    # the rules; {help}, {bugs}, {ideas} are links to the channels
    announcements: str = "announcements"
    announcements_topic: str = "Only the big news."

    @property
    def news(self) -> str:
        return "-".join(("changelog", *self.folder.lower().split("/")[2:3]))

    @property
    def category(self) -> str:
        """English shares its group with everybody."""
        return f"{self.flag} {self.name}" if self.folder else MAIN


ENGLISH = Language(
    "", "🇬🇧", "English", "rules", "chat", "help", "bugs", "ideas",
    "Short and binding.", "Every version, posted by itself and without a sound.",
    "Anything around Steam and the app.", "One post per question. Never post API keys, tokens or passwords.",
    "One post per bug: version, system, what you did, what happened.", "One post per idea, vote with 👍.",
    "Done", "Small things under the hood.", (
        "**1. Be kind.** No insults, no hate, nothing sexual.",
        "**2. No spam, no advertising,** no unasked private messages.",
        "**3. Keep your secrets secret.** Never post your Steam API key, tokens, passwords or QR codes. Look through "
        "a log before you share it. Nobody from the team will ever ask for them.",
        "**4. No cheats, hacks, cracks or keys.** Discord does not allow sharing them, and neither do we.",
        "**5. The right place:** questions in {help}, faults in {bugs}, wishes in {ideas}, one post each.",
        "", "Steam Idle Automation is a hobby project and has no connection to Valve or Steam. Use it at your own risk."))

OTHERS = (
    Language(
        "docs/i18n/de/", "🇩🇪", "Deutsch", "regeln", "plaudern", "hilfe", "fehler", "ideen",
        "Kurz und verbindlich.", "Jede Version, von selbst und ohne Ton.", "Alles rund um Steam und die App.",
        "Ein Beitrag pro Frage. Nie API-Keys, Tokens oder Passwörter posten.",
        "Ein Beitrag pro Fehler: Version, System, was du getan hast, was passiert ist.",
        "Ein Beitrag pro Idee, abgestimmt wird mit 👍.", "Erledigt", "Kleinigkeiten unter der Haube.", (
            "**1. Sei nett.** Keine Beleidigungen, kein Hass, nichts Sexuelles.",
            "**2. Kein Spam, keine Werbung,** keine ungefragten Privatnachrichten.",
            "**3. Geheimes bleibt geheim.** Poste nie deinen Steam-API-Key, Tokens, Passwörter oder QR-Codes. Schau ein "
            "Protokoll durch, bevor du es teilst. Niemand aus dem Team wird dich je danach fragen.",
            "**4. Keine Cheats, Hacks, Cracks oder Keys.** Discord verbietet das Teilen, und wir auch.",
            "**5. Der richtige Ort:** Fragen in {help}, Fehler in {bugs}, Wünsche in {ideas}, je ein Beitrag.",
            "", "Steam Idle Automation ist ein Hobbyprojekt und hat keine Verbindung zu Valve oder Steam. Nutzung auf "
            "eigene Gefahr."),
        "ankündigungen", "Nur die wirklich großen Neuigkeiten."),
    Language(
        "docs/i18n/fr/", "🇫🇷", "Français", "règles", "discussion", "aide", "bogues", "idées",
        "Court et obligatoire.", "Chaque version, publiée automatiquement et sans son.", "Tout sur Steam et l'appli.",
        "Une publication par question. Ne publiez jamais de clé API, de jeton ni de mot de passe.",
        "Une publication par bogue : version, système, ce que vous avez fait, ce qui s'est passé.",
        "Une publication par idée, on vote avec 👍.", "Terminé", "De petites choses sous le capot.", (
            "**1. Soyez aimable.** Pas d'insultes, pas de haine, rien de sexuel.",
            "**2. Pas de spam, pas de publicité,** pas de messages privés non sollicités.",
            "**3. Gardez vos secrets.** Ne publiez jamais votre clé API Steam, vos jetons, mots de passe ou codes QR. "
            "Relisez un journal avant de le partager. Personne de l'équipe ne vous les demandera.",
            "**4. Pas de triche, de hacks, de cracks ni de clés.** Discord interdit de les partager, et nous aussi.",
            "**5. Au bon endroit :** questions dans {help}, bogues dans {bugs}, souhaits dans {ideas}, une publication "
            "chacun.",
            "", "Steam Idle Automation est un projet de loisir sans lien avec Valve ni Steam. Utilisation à vos risques."),
        "annonces", "Seulement les grandes nouvelles."),
    Language(
        "docs/i18n/es/", "🇪🇸", "Español", "reglas", "charla", "ayuda", "errores", "ideas",
        "Breves y obligatorias.", "Cada versión, publicada sola y sin sonido.", "Todo sobre Steam y la aplicación.",
        "Una publicación por pregunta. Nunca publiques claves API, tokens ni contraseñas.",
        "Una publicación por error: versión, sistema, qué hiciste y qué pasó.",
        "Una publicación por idea, se vota con 👍.", "Listo", "Pequeñas cosas internas.", (
            "**1. Sé amable.** Sin insultos, sin odio, nada sexual.",
            "**2. Sin spam ni publicidad,** ni mensajes privados no solicitados.",
            "**3. Guarda tus secretos.** Nunca publiques tu clave API de Steam, tokens, contraseñas o códigos QR. Revisa "
            "un registro antes de compartirlo. Nadie del equipo te los pedirá jamás.",
            "**4. Sin trampas, hacks, cracks ni claves.** Discord prohíbe compartirlos, y nosotros también.",
            "**5. El lugar correcto:** preguntas en {help}, errores en {bugs}, deseos en {ideas}, una publicación cada uno.",
            "", "Steam Idle Automation es un proyecto de afición sin relación con Valve ni Steam. Úsalo bajo tu propia "
            "responsabilidad."),
        "anuncios", "Solo las grandes noticias."),
    Language(
        "docs/i18n/it/", "🇮🇹", "Italiano", "regole", "chiacchiere", "aiuto", "errori", "idee",
        "Brevi e vincolanti.", "Ogni versione, pubblicata da sola e senza suono.", "Tutto su Steam e sull'app.",
        "Un post per domanda. Non pubblicare mai chiavi API, token o password.",
        "Un post per errore: versione, sistema, cosa hai fatto, cosa è successo.",
        "Un post per idea, si vota con 👍.", "Fatto", "Piccole cose sotto il cofano.", (
            "**1. Sii gentile.** Niente insulti, niente odio, niente di sessuale.",
            "**2. Niente spam, niente pubblicità,** niente messaggi privati non richiesti.",
            "**3. Tieni segreti i tuoi segreti.** Non pubblicare mai la tua chiave API di Steam, token, password o codici "
            "QR. Rileggi un registro prima di condividerlo. Nessuno del team te li chiederà mai.",
            "**4. Niente trucchi, hack, crack o chiavi.** Discord vieta di condividerli, e anche noi.",
            "**5. Il posto giusto:** domande in {help}, errori in {bugs}, desideri in {ideas}, un post ciascuno.",
            "", "Steam Idle Automation è un progetto amatoriale e non ha alcun legame con Valve o Steam. Uso a proprio "
            "rischio."),
        "annunci", "Solo le grandi novità."),
    Language(
        "docs/i18n/pt-BR/", "🇧🇷", "Português (BR)", "regras", "conversa", "ajuda", "erros", "ideias",
        "Curtas e obrigatórias.", "Cada versão, publicada sozinha e sem som.", "Tudo sobre a Steam e o aplicativo.",
        "Uma publicação por pergunta. Nunca publique chaves de API, tokens ou senhas.",
        "Uma publicação por erro: versão, sistema, o que você fez, o que aconteceu.",
        "Uma publicação por ideia, vote com 👍.", "Concluído", "Pequenas coisas internas.", (
            "**1. Seja gentil.** Sem insultos, sem ódio, nada sexual.",
            "**2. Sem spam, sem propaganda,** sem mensagens privadas não solicitadas.",
            "**3. Guarde seus segredos.** Nunca publique sua chave de API da Steam, tokens, senhas ou códigos QR. Revise "
            "um registro antes de compartilhar. Ninguém da equipe vai pedir isso.",
            "**4. Sem trapaças, hacks, cracks ou chaves.** O Discord proíbe compartilhar, e nós também.",
            "**5. O lugar certo:** perguntas em {help}, erros em {bugs}, desejos em {ideas}, uma publicação cada.",
            "", "Steam Idle Automation é um projeto de hobby sem ligação com a Valve ou a Steam. Use por sua conta e "
            "risco."),
        "anúncios", "Somente as grandes novidades."),
    Language(
        "docs/i18n/nl/", "🇳🇱", "Nederlands", "regels", "kletsen", "hulp", "fouten", "ideeën",
        "Kort en bindend.", "Elke versie, vanzelf geplaatst en zonder geluid.", "Alles rond Steam en de app.",
        "Eén bericht per vraag. Plaats nooit API-sleutels, tokens of wachtwoorden.",
        "Eén bericht per fout: versie, systeem, wat je deed, wat er gebeurde.",
        "Eén bericht per idee, stemmen met 👍.", "Klaar", "Kleine dingen onder de motorkap.", (
            "**1. Wees aardig.** Geen beledigingen, geen haat, niets seksueels.",
            "**2. Geen spam, geen reclame,** geen ongevraagde privéberichten.",
            "**3. Houd geheimen geheim.** Plaats nooit je Steam-API-sleutel, tokens, wachtwoorden of QR-codes. Kijk een "
            "logboek na voordat je het deelt. Niemand van het team zal er ooit om vragen.",
            "**4. Geen cheats, hacks, cracks of keys.** Discord verbiedt het delen ervan, en wij ook.",
            "**5. De juiste plek:** vragen in {help}, fouten in {bugs}, wensen in {ideas}, elk één bericht.",
            "", "Steam Idle Automation is een hobbyproject en heeft geen band met Valve of Steam. Gebruik op eigen risico."),
        "aankondigingen", "Alleen het grote nieuws."),
    Language(
        "docs/i18n/pl/", "🇵🇱", "Polski", "zasady", "rozmowy", "pomoc", "błędy", "pomysły",
        "Krótkie i wiążące.", "Każda wersja, publikowana sama i bez dźwięku.", "Wszystko o Steam i aplikacji.",
        "Jeden post na pytanie. Nigdy nie publikuj kluczy API, tokenów ani haseł.",
        "Jeden post na błąd: wersja, system, co zostało zrobione i co się stało.",
        "Jeden post na pomysł, głosujemy 👍.", "Gotowe", "Drobiazgi pod maską.", (
            "**1. Bądź miły.** Żadnych obelg, nienawiści ani treści seksualnych.",
            "**2. Bez spamu i reklam,** bez niechcianych wiadomości prywatnych.",
            "**3. Chroń swoje sekrety.** Nigdy nie publikuj klucza API Steam, tokenów, haseł ani kodów QR. Przejrzyj "
            "dziennik, zanim go udostępnisz. Nikt z zespołu nigdy o nie nie poprosi.",
            "**4. Żadnych cheatów, hacków, cracków ani kluczy.** Discord zabrania ich udostępniania, i my też.",
            "**5. Właściwe miejsce:** pytania w {help}, błędy w {bugs}, życzenia w {ideas}, po jednym poście.",
            "", "Steam Idle Automation to projekt hobbystyczny, niezwiązany z Valve ani Steam. Używasz na własne ryzyko."),
        "ogłoszenia", "Tylko najważniejsze wiadomości."),
    Language(
        "docs/i18n/ru/", "🇷🇺", "Русский", "правила", "общение", "помощь", "ошибки", "идеи",
        "Коротко и обязательно.", "Каждая версия, публикуется сама и без звука.", "Всё о Steam и приложении.",
        "Одна публикация на вопрос. Никогда не публикуйте ключи API, токены и пароли.",
        "Одна публикация на ошибку: версия, система, что вы делали и что произошло.",
        "Одна публикация на идею, голосуем 👍.", "Готово", "Мелочи под капотом.", (
            "**1. Будьте добрее.** Никаких оскорблений, ненависти и сексуального контента.",
            "**2. Без спама и рекламы,** без непрошеных личных сообщений.",
            "**3. Храните секреты.** Никогда не публикуйте ключ Steam API, токены, пароли и QR-коды. Просмотрите журнал, "
            "прежде чем делиться им. Никто из команды никогда о них не попросит.",
            "**4. Никаких читов, взломов, кряков и ключей.** Discord запрещает ими делиться, и мы тоже.",
            "**5. Правильное место:** вопросы в {help}, ошибки в {bugs}, пожелания в {ideas}, по одной публикации.",
            "", "Steam Idle Automation — любительский проект, не связанный с Valve и Steam. Используйте на свой риск."),
        "объявления", "Только самые важные новости."),
    Language(
        "docs/i18n/uk/", "🇺🇦", "Українська", "правила", "спілкування", "допомога", "помилки", "ідеї",
        "Коротко й обов'язково.", "Кожна версія, публікується сама й без звуку.", "Усе про Steam і застосунок.",
        "Один допис на запитання. Ніколи не публікуйте ключі API, токени чи паролі.",
        "Один допис на помилку: версія, система, що ви робили і що сталося.",
        "Один допис на ідею, голосуємо 👍.", "Готово", "Дрібниці під капотом.", (
            "**1. Будьте доброзичливі.** Жодних образ, ненависті та сексуального вмісту.",
            "**2. Без спаму й реклами,** без непроханих приватних повідомлень.",
            "**3. Бережіть секрети.** Ніколи не публікуйте ключ Steam API, токени, паролі чи QR-коди. Перегляньте журнал, "
            "перш ніж ділитися ним. Ніхто з команди ніколи про них не попросить.",
            "**4. Жодних читів, зламів, кряків і ключів.** Discord забороняє ними ділитися, і ми теж.",
            "**5. Правильне місце:** запитання в {help}, помилки в {bugs}, побажання в {ideas}, по одному допису.",
            "", "Steam Idle Automation — аматорський проєкт, не пов'язаний із Valve чи Steam. Використовуйте на власний "
            "ризик."),
        "оголошення", "Лише найважливіші новини."),
    Language(
        "docs/i18n/tr/", "🇹🇷", "Türkçe", "kurallar", "sohbet", "yardım", "hatalar", "fikirler",
        "Kısa ve bağlayıcı.", "Her sürüm, kendiliğinden ve sessizce paylaşılır.", "Steam ve uygulama hakkında her şey.",
        "Her soru için bir gönderi. API anahtarı, token veya parola asla paylaşmayın.",
        "Her hata için bir gönderi: sürüm, sistem, ne yaptınız, ne oldu.",
        "Her fikir için bir gönderi, oylama 👍 ile.", "Tamam", "Kaputun altında küçük şeyler.", (
            "**1. Nazik olun.** Hakaret, nefret ve cinsel içerik yok.",
            "**2. Spam ve reklam yok,** istenmeyen özel mesaj yok.",
            "**3. Sırlarınızı saklayın.** Steam API anahtarınızı, token, parola veya QR kodlarınızı asla paylaşmayın. Bir "
            "günlüğü paylaşmadan önce gözden geçirin. Ekipten kimse bunları sizden istemez.",
            "**4. Hile, hack, crack veya anahtar yok.** Discord paylaşılmasını yasaklıyor, biz de öyle.",
            "**5. Doğru yer:** sorular {help}, hatalar {bugs}, istekler {ideas} kanalına, her biri ayrı gönderi.",
            "", "Steam Idle Automation bir hobi projesidir, Valve veya Steam ile bağlantısı yoktur. Kullanım riski size "
            "aittir."),
        "duyurular", "Yalnızca büyük haberler."),
    Language(
        "docs/i18n/ja/", "🇯🇵", "日本語", "ルール", "雑談", "ヘルプ", "不具合", "アイデア",
        "短く、必ず守ってください。", "すべてのバージョンを自動で、通知音なしで投稿します。", "Steamとアプリの話題なら何でも。",
        "質問1つにつき投稿1つ。APIキー、トークン、パスワードは絶対に投稿しないでください。",
        "不具合1つにつき投稿1つ：バージョン、システム、操作内容、起きたこと。",
        "アイデア1つにつき投稿1つ、👍で投票。", "完了", "内部の小さな変更です。", (
            "**1. 親切に。** 侮辱、ヘイト、性的な内容は禁止です。",
            "**2. スパムと宣伝は禁止。** 頼まれていないダイレクトメッセージも禁止です。",
            "**3. 秘密は秘密のままに。** Steam APIキー、トークン、パスワード、QRコードは絶対に投稿しないでください。"
            "ログは共有する前に確認してください。チームがそれらを尋ねることはありません。",
            "**4. チート、ハック、クラック、キーは禁止。** Discordが共有を禁じており、ここでも同じです。",
            "**5. 正しい場所へ：** 質問は {help}、不具合は {bugs}、要望は {ideas}、それぞれ1投稿で。",
            "", "Steam Idle Automationは趣味のプロジェクトで、ValveやSteamとは関係ありません。自己責任でご利用ください。"),
        "お知らせ", "大きなニュースだけをお届けします。"),
    Language(
        "docs/i18n/ko/", "🇰🇷", "한국어", "규칙", "잡담", "도움말", "버그", "아이디어",
        "짧지만 꼭 지켜 주세요.", "모든 버전을 자동으로, 알림음 없이 올립니다.", "Steam과 앱에 관한 모든 이야기.",
        "질문 하나에 글 하나. API 키, 토큰, 비밀번호는 절대 올리지 마세요.",
        "버그 하나에 글 하나: 버전, 시스템, 한 일, 일어난 일.", "아이디어 하나에 글 하나, 투표는 👍로.", "완료",
        "내부의 작은 변경입니다.", (
            "**1. 친절하게.** 모욕, 혐오, 성적인 내용은 금지입니다.",
            "**2. 스팸과 광고 금지.** 원치 않는 개인 메시지도 금지입니다.",
            "**3. 비밀은 비밀로.** Steam API 키, 토큰, 비밀번호, QR 코드를 절대 올리지 마세요. 로그는 공유하기 전에 "
            "확인하세요. 팀에서 그런 정보를 묻는 일은 없습니다.",
            "**4. 치트, 핵, 크랙, 키 금지.** Discord가 공유를 금지하며, 여기도 마찬가지입니다.",
            "**5. 알맞은 곳에:** 질문은 {help}, 버그는 {bugs}, 바라는 점은 {ideas}, 각각 글 하나씩.",
            "", "Steam Idle Automation은 취미 프로젝트이며 Valve나 Steam과 관련이 없습니다. 사용에 따른 책임은 본인에게 있습니다."),
        "공지", "정말 큰 소식만 올립니다."),
    Language(
        "docs/i18n/zh-CN/", "🇨🇳", "简体中文", "规则", "闲聊", "帮助", "错误反馈", "建议",
        "简短而必须遵守。", "每个版本都会自动发布，没有提示音。", "关于 Steam 和本应用的一切。",
        "每个问题发一帖。切勿发布 API 密钥、令牌或密码。", "每个错误发一帖：版本、系统、你做了什么、发生了什么。",
        "每个建议发一帖，用 👍 投票。", "已完成", "一些内部的小改动。", (
            "**1. 友善待人。** 禁止侮辱、仇恨和色情内容。",
            "**2. 禁止垃圾信息和广告，** 也不要擅自私信他人。",
            "**3. 保守你的秘密。** 切勿发布你的 Steam API 密钥、令牌、密码或二维码。分享日志前请先检查。团队成员绝不会向你索要这些信息。",
            "**4. 禁止作弊工具、外挂、破解和激活码。** Discord 禁止分享，我们也一样。",
            "**5. 发在正确的地方：** 问题发到 {help}，错误发到 {bugs}，愿望发到 {ideas}，每件事一帖。",
            "", "Steam Idle Automation 是业余项目，与 Valve 或 Steam 没有任何关系。使用风险自负。"),
        "公告", "只发布重大消息。"),
    Language(
        "docs/i18n/zh-TW/", "🇹🇼", "繁體中文", "規則", "閒聊", "幫助", "錯誤回報", "建議",
        "簡短而必須遵守。", "每個版本都會自動發布，沒有提示音。", "關於 Steam 和本應用程式的一切。",
        "每個問題發一篇。切勿發布 API 金鑰、權杖或密碼。", "每個錯誤發一篇：版本、系統、你做了什麼、發生了什麼。",
        "每個建議發一篇，用 👍 投票。", "已完成", "一些內部的小改動。", (
            "**1. 友善待人。** 禁止侮辱、仇恨和色情內容。",
            "**2. 禁止垃圾訊息和廣告，** 也不要擅自私訊他人。",
            "**3. 保守你的祕密。** 切勿發布你的 Steam API 金鑰、權杖、密碼或 QR 碼。分享記錄檔前請先檢查。團隊成員絕不會向你索取這些資訊。",
            "**4. 禁止作弊工具、外掛、破解和序號。** Discord 禁止分享，我們也一樣。",
            "**5. 發在正確的地方：** 問題發到 {help}，錯誤發到 {bugs}，願望發到 {ideas}，每件事一篇。",
            "", "Steam Idle Automation 是業餘專案，與 Valve 或 Steam 沒有任何關係。使用風險自負。"),
        "公告", "只發布重大消息。"),
    Language(
        "docs/i18n/ar/", "🇸🇦", "العربية", "القواعد", "دردشة", "مساعدة", "أخطاء", "أفكار",
        "قصيرة وملزمة.", "كل إصدار، يُنشر تلقائيًا وبدون صوت.", "كل ما يخص Steam والتطبيق.",
        "منشور واحد لكل سؤال. لا تنشر أبدًا مفاتيح API أو الرموز أو كلمات المرور.",
        "منشور واحد لكل خطأ: الإصدار، النظام، ماذا فعلت، ماذا حدث.", "منشور واحد لكل فكرة، والتصويت بـ 👍.", "تم",
        "أشياء صغيرة تحت الغطاء.", (
            "**1. كن لطيفًا.** لا إهانات ولا كراهية ولا محتوى جنسي.",
            "**2. لا رسائل مزعجة ولا إعلانات،** ولا رسائل خاصة غير مطلوبة.",
            "**3. احفظ أسرارك.** لا تنشر أبدًا مفتاح Steam API أو الرموز أو كلمات المرور أو رموز QR. راجع السجل قبل "
            "مشاركته. لن يطلبها منك أحد من الفريق أبدًا.",
            "**4. لا غش ولا اختراقات ولا كراكات ولا مفاتيح.** يمنع Discord مشاركتها، ونحن كذلك.",
            "**5. المكان الصحيح:** الأسئلة في {help}، الأخطاء في {bugs}، الأمنيات في {ideas}، منشور لكل منها.",
            "", "Steam Idle Automation مشروع هواية ولا علاقة له بشركة Valve أو Steam. الاستخدام على مسؤوليتك."),
        "إعلانات", "الأخبار الكبيرة فقط."),
    Language(
        "docs/i18n/hi/", "🇮🇳", "हिन्दी", "नियम", "बातचीत", "मदद", "गड़बड़ियाँ", "सुझाव",
        "छोटे और ज़रूरी।", "हर संस्करण, अपने आप और बिना आवाज़ के।", "Steam और ऐप से जुड़ी हर बात।",
        "हर सवाल के लिए एक पोस्ट। API कुंजी, टोकन या पासवर्ड कभी पोस्ट न करें।",
        "हर गड़बड़ी के लिए एक पोस्ट: संस्करण, सिस्टम, आपने क्या किया, क्या हुआ।",
        "हर सुझाव के लिए एक पोस्ट, वोट 👍 से।", "पूरा", "अंदर की छोटी-मोटी चीज़ें।", (
            "**1. विनम्र रहें।** अपमान, नफ़रत और यौन सामग्री मना है।",
            "**2. स्पैम और विज्ञापन नहीं,** बिना पूछे निजी संदेश नहीं।",
            "**3. अपने राज़ राज़ रखें।** अपनी Steam API कुंजी, टोकन, पासवर्ड या QR कोड कभी पोस्ट न करें। लॉग साझा करने से "
            "पहले उसे देख लें। टीम का कोई भी व्यक्ति इन्हें कभी नहीं माँगेगा।",
            "**4. चीट, हैक, क्रैक या कुंजियाँ नहीं।** Discord इन्हें साझा करने से मना करता है, और हम भी।",
            "**5. सही जगह:** सवाल {help} में, गड़बड़ियाँ {bugs} में, इच्छाएँ {ideas} में, हर एक की अलग पोस्ट।",
            "", "Steam Idle Automation एक शौकिया प्रोजेक्ट है, इसका Valve या Steam से कोई संबंध नहीं है। उपयोग अपने जोखिम पर करें।"),
        "घोषणाएँ", "केवल बड़ी ख़बरें।"),
    Language(
        "docs/i18n/id/", "🇮🇩", "Bahasa Indonesia", "aturan", "obrolan", "bantuan", "bug", "ide",
        "Singkat dan mengikat.",
        "Setiap versi, terkirim sendiri dan tanpa suara.",
        "Apa saja seputar Steam dan aplikasinya.",
        "Satu kiriman per pertanyaan. Jangan pernah mengirim kunci API, token, atau kata sandi.",
        "Satu kiriman per bug: versi, sistem, apa yang kamu lakukan, apa yang terjadi.",
        "Satu kiriman per ide, beri suara dengan 👍.",
        "Selesai", "Hal-hal kecil di balik kap mesin.", (
            "**1. Bersikaplah ramah.** Tanpa hinaan, tanpa kebencian, tanpa hal seksual.",
            "**2. Tanpa spam, tanpa iklan,** tanpa pesan pribadi yang tidak diminta.",
            "**3. Rahasia tetap rahasia.** Jangan pernah mengirim kunci API Steam, token, kata sandi, atau kode QR-mu. Baca dulu log sebelum membagikannya. Tidak ada orang dari tim yang akan pernah memintanya.",
            "**4. Tanpa cheat, hack, crack, atau key.** Discord melarang membagikannya, dan kami juga.",
            "**5. Tempat yang tepat:** pertanyaan di {help}, kesalahan di {bugs}, keinginan di {ideas}, masing-masing satu kiriman.",
            "",
            "Steam Idle Automation adalah proyek hobi dan tidak punya hubungan dengan Valve atau Steam. Risiko penggunaan ditanggung sendiri.",
        ),
        "pengumuman", "Hanya berita besar."),
    Language(
        "docs/i18n/vi/", "🇻🇳", "Tiếng Việt", "quy-tắc", "trò-chuyện", "trợ-giúp", "báo-lỗi", "ý-tưởng",
        "Ngắn gọn và bắt buộc.",
        "Mọi phiên bản, tự đăng và không có âm báo.",
        "Mọi thứ xoay quanh Steam và ứng dụng.",
        "Mỗi câu hỏi một bài. Đừng bao giờ đăng khóa API, token hay mật khẩu.",
        "Mỗi lỗi một bài: phiên bản, hệ thống, bạn đã làm gì, chuyện gì đã xảy ra.",
        "Mỗi ý tưởng một bài, bình chọn bằng 👍.",
        "Xong", "Những thứ nhỏ nhặt dưới nắp máy.", (
            "**1. Hãy tử tế.** Không xúc phạm, không thù ghét, không nội dung tình dục.",
            "**2. Không spam, không quảng cáo,** không nhắn tin riêng khi chưa được hỏi.",
            "**3. Giữ kín những gì bí mật.** Đừng bao giờ đăng khóa Steam API, token, mật khẩu hay mã QR của bạn. Hãy xem qua nhật ký trước khi chia sẻ. Không ai trong nhóm sẽ hỏi bạn những thứ đó.",
            "**4. Không cheat, hack, crack hay key.** Discord không cho phép chia sẻ chúng, và chúng tôi cũng vậy.",
            "**5. Đúng chỗ:** câu hỏi vào {help}, lỗi vào {bugs}, mong muốn vào {ideas}, mỗi thứ một bài.",
            "",
            "Steam Idle Automation là một dự án làm vì sở thích và không liên quan đến Valve hay Steam. Bạn tự chịu rủi ro khi dùng.",
        ),
        "thông-báo", "Chỉ những tin thật sự lớn."),
    Language(
        "docs/i18n/th/", "🇹🇭", "ไทย", "กฎ", "พูดคุย", "ช่วยเหลือ", "บั๊ก", "ไอเดีย",
        "สั้นและมีผลบังคับ",
        "ทุกเวอร์ชัน โพสต์เองโดยไม่มีเสียง",
        "ทุกเรื่องเกี่ยวกับ Steam และแอป",
        "หนึ่งโพสต์ต่อหนึ่งคำถาม ห้ามโพสต์ API key โทเค็น หรือรหัสผ่าน",
        "หนึ่งโพสต์ต่อหนึ่งบั๊ก: เวอร์ชัน ระบบ คุณทำอะไร แล้วเกิดอะไรขึ้น",
        "หนึ่งโพสต์ต่อหนึ่งไอเดีย โหวตด้วย 👍",
        "เสร็จ", "เรื่องเล็ก ๆ ใต้ฝากระโปรง", (
            "**1. มีน้ำใจต่อกัน** ไม่ดูถูก ไม่แสดงความเกลียดชัง ไม่มีเนื้อหาทางเพศ",
            "**2. ไม่สแปม ไม่โฆษณา** ไม่ส่งข้อความส่วนตัวโดยไม่ถามก่อน",
            "**3. ความลับต้องเป็นความลับ** ห้ามโพสต์ Steam API key โทเค็น รหัสผ่าน หรือ QR code ของคุณ อ่านไฟล์บันทึกให้ดีก่อนแชร์ ไม่มีใครในทีมจะขอสิ่งเหล่านี้จากคุณ",
            "**4. ห้ามโปรแกรมโกง แฮ็ก แคร็ก หรือคีย์** Discord ไม่อนุญาตให้แชร์ เราก็ไม่อนุญาตเช่นกัน",
            "**5. ให้ถูกที่:** คำถามใน {help} ข้อผิดพลาดใน {bugs} สิ่งที่อยากได้ใน {ideas} อย่างละหนึ่งโพสต์",
            "",
            "Steam Idle Automation เป็นโปรเจกต์งานอดิเรกและไม่มีความเกี่ยวข้องกับ Valve หรือ Steam ใช้โดยยอมรับความเสี่ยงเอง",
        ),
        "ประกาศ", "เฉพาะข่าวใหญ่"),
    Language(
        "docs/i18n/bn/", "🇧🇩", "বাংলা", "নিয়ম", "আড্ডা", "সাহায্য", "বাগ", "ভাবনা",
        "ছোট, আর সবাইকে মানতে হবে।",
        "প্রতিটি সংস্করণ, নিজে থেকে পোস্ট হয়, কোনো শব্দ ছাড়াই।",
        "Steam আর অ্যাপ নিয়ে যেকোনো কিছু।",
        "প্রতি প্রশ্নে একটি পোস্ট। API কী, টোকেন বা পাসওয়ার্ড কখনও পোস্ট করবেন না।",
        "প্রতি বাগে একটি পোস্ট: সংস্করণ, সিস্টেম, আপনি কী করেছেন, কী হয়েছে।",
        "প্রতি ভাবনায় একটি পোস্ট, ভোট দিন 👍 দিয়ে।",
        "শেষ", "ভেতরের ছোটখাটো ব্যাপার।", (
            "**1. ভদ্র থাকুন।** অপমান নয়, ঘৃণা নয়, যৌন কিছু নয়।",
            "**2. স্প্যাম নয়, বিজ্ঞাপন নয়,** না চাইতে ব্যক্তিগত মেসেজও নয়।",
            "**3. গোপন জিনিস গোপনই রাখুন।** আপনার Steam API কী, টোকেন, পাসওয়ার্ড বা QR কোড কখনও পোস্ট করবেন না। লগ শেয়ার করার আগে একবার দেখে নিন। দলের কেউ কখনও আপনার কাছে এগুলো চাইবে না।",
            "**4. চিট, হ্যাক, ক্র্যাক বা কী নয়।** Discord এগুলো শেয়ার করতে দেয় না, আমরাও না।",
            "**5. ঠিক জায়গা:** প্রশ্ন {help}-এ, ত্রুটি {bugs}-এ, ইচ্ছা {ideas}-এ, প্রতিটির জন্য একটি পোস্ট।",
            "",
            "Steam Idle Automation একটি শখের প্রজেক্ট, Valve বা Steam-এর সঙ্গে এর কোনো সম্পর্ক নেই। ব্যবহার নিজের ঝুঁকিতে।",
        ),
        "ঘোষণা", "শুধু বড় খবর।"),
    Language(
        "docs/i18n/ur/", "🇵🇰", "اردو", "قواعد", "گپ-شپ", "مدد", "خرابیاں", "خیالات",
        "مختصر اور لازمی۔",
        "ہر ورژن، خود بخود پوسٹ ہوتا ہے، بغیر آواز کے۔",
        "Steam اور ایپ سے متعلق ہر بات۔",
        "ہر سوال کی ایک پوسٹ۔ API کلیدیں، ٹوکن یا پاس ورڈ کبھی پوسٹ نہ کریں۔",
        "ہر خرابی کی ایک پوسٹ: ورژن، سسٹم، آپ نے کیا کیا، کیا ہوا۔",
        "ہر خیال کی ایک پوسٹ، ووٹ 👍 سے دیں۔",
        "مکمل", "اندرونی چھوٹی موٹی بہتریاں۔", (
            "**1. اچھے سے پیش آئیں۔** نہ گالی، نہ نفرت، نہ کوئی جنسی مواد۔",
            "**2. نہ اسپیم، نہ اشتہار،** نہ بن مانگے نجی پیغامات۔",
            "**3. اپنے راز راز رکھیں۔** اپنی Steam API کلید، ٹوکن، پاس ورڈ یا QR کوڈ کبھی پوسٹ نہ کریں۔ لاگ شیئر کرنے سے پہلے اسے دیکھ لیں۔ ٹیم کا کوئی فرد آپ سے یہ چیزیں کبھی نہیں مانگے گا۔",
            "**4. چیٹس، ہیکس، کریکس یا کیز نہیں۔** Discord انہیں شیئر کرنے کی اجازت نہیں دیتا، اور ہم بھی نہیں۔",
            "**5. صحیح جگہ:** سوالات {help} میں، خرابیاں {bugs} میں، خواہشیں {ideas} میں، ہر ایک کی الگ پوسٹ۔",
            "",
            "Steam Idle Automation شوقیہ پروجیکٹ ہے اور اس کا Valve یا Steam سے کوئی تعلق نہیں۔ استعمال اپنی ذمہ داری پر کریں۔",
        ),
        "اعلانات", "صرف واقعی بڑی خبریں۔"),
    Language(
        "docs/i18n/es-419/", "🌎", "Español (Latinoamérica)", "reglas", "charla", "ayuda", "errores", "ideas",
        "Breves y obligatorias.",
        "Cada versión, publicada sola y sin sonido.",
        "Todo sobre Steam y la aplicación.",
        "Una publicación por pregunta. Nunca publiques claves API, tokens ni contraseñas.",
        "Una publicación por error: versión, sistema, qué hiciste y qué pasó.",
        "Una publicación por idea, se vota con 👍.",
        "Listo", "Pequeñas cosas internas.", (
            "**1. Sé amable.** Sin insultos, sin odio, nada sexual.",
            "**2. Sin spam ni publicidad,** ni mensajes privados no solicitados.",
            "**3. Guarda tus secretos.** Nunca publiques tu clave API de Steam, tokens, contraseñas o códigos QR. Revisa un registro antes de compartirlo. Nadie del equipo te los pedirá jamás.",
            "**4. Sin trampas, hacks, cracks ni claves.** Discord prohíbe compartirlos, y nosotros también.",
            "**5. El lugar correcto:** preguntas en {help}, errores en {bugs}, deseos en {ideas}, una publicación cada uno.",
            "",
            "Steam Idle Automation es un proyecto de afición sin relación con Valve ni Steam. Úsalo bajo tu propia responsabilidad.",
        ),
        "anuncios", "Solo las grandes noticias."),
    Language(
        "docs/i18n/pt-PT/", "🇵🇹", "Português (Portugal)", "regras", "conversa", "ajuda", "erros", "ideias",
        "Curtas e obrigatórias.",
        "Cada versão, publicada sozinha e sem som.",
        "Tudo sobre o Steam e a aplicação.",
        "Uma publicação por pergunta. Nunca publique chaves de API, tokens ou palavras-passe.",
        "Uma publicação por erro: versão, sistema, o que fez, o que aconteceu.",
        "Uma publicação por ideia, vote com 👍.",
        "Concluído", "Pequenas coisas internas.", (
            "**1. Seja gentil.** Sem insultos, sem ódio, nada sexual.",
            "**2. Sem spam, sem publicidade,** sem mensagens privadas não solicitadas.",
            "**3. Guarde os seus segredos.** Nunca publique a sua chave de API do Steam, tokens, palavras-passe ou códigos QR. Reveja um registo antes de partilhar. Ninguém da equipa vai pedir isso.",
            "**4. Sem batotas, hacks, cracks ou chaves.** O Discord proíbe partilhar, e nós também.",
            "**5. O lugar certo:** perguntas em {help}, erros em {bugs}, desejos em {ideas}, uma publicação cada.",
            "",
            "Steam Idle Automation é um projeto de hobby sem ligação com a Valve ou o Steam. Use pela sua conta e risco.",
        ),
        "anúncios", "Só as grandes novidades."),
    Language(
        "docs/i18n/ms/", "🇲🇾", "Bahasa Melayu", "peraturan", "sembang", "bantuan", "pepijat", "idea",
        "Pendek dan mengikat.",
        "Setiap versi, dihantar sendiri dan tanpa suara.",
        "Apa sahaja seputar Steam dan aplikasinya.",
        "Satu kiriman per pertanyaan. Jangan pernah menghantar kunci API, token, atau kata laluan.",
        "Satu kiriman per pepijat: versi, sistem, apa yang anda lakukan, apa yang berlaku.",
        "Satu kiriman per idea, beri suara dengan 👍.",
        "Selesai", "Perkara-perkara kecil di balik kap mesin.", (
            "**1. Bersikaplah mesra.** Tanpa hinaan, tanpa kebencian, tanpa perkara seksual.",
            "**2. Tanpa spam, tanpa iklan,** tanpa mesej peribadi yang tidak diminta.",
            "**3. Rahsia tetap rahsia.** Jangan pernah menghantar kunci API Steam, token, kata laluan, atau kod QR anda. Baca dahulu log sebelum berkongsinya. Tiada orang daripada pasukan yang akan pernah memintanya.",
            "**4. Tanpa cheat, hack, crack, atau key.** Discord melarang berkongsinya, dan kami juga.",
            "**5. Tempat yang tepat:** pertanyaan di {help}, ralat di {bugs}, hajat di {ideas}, masing-masing satu kiriman.",
            "",
            "Steam Idle Automation adalah projek hobi dan tidak mempunyai hubungan dengan Valve atau Steam. Risiko penggunaan ditanggung sendiri.",
        ),
        "pengumuman", "Hanya berita besar."),
    Language(
        "docs/i18n/cs/", "🇨🇿", "Čeština", "pravidla", "pokec", "pomoc", "chyby", "nápady",
        "Krátká a závazná.",
        "Každá verze, zveřejněná automaticky a bez zvuku.",
        "Cokoli kolem Steamu a aplikace.",
        "Jeden příspěvek na otázku. Nikdy nezveřejňujte klíče API, tokeny ani hesla.",
        "Jeden příspěvek na chybu: verze, systém, co jste dělali, co se stalo.",
        "Jeden příspěvek na nápad, hlasujte pomocí 👍.",
        "Hotovo", "Drobnosti pod kapotou.", (
            "**1. Buďte milí.** Žádné urážky, žádná nenávist, nic sexuálního.",
            "**2. Žádný spam, žádná reklama,** žádné nevyžádané soukromé zprávy.",
            "**3. Nechte si svá tajemství pro sebe.** Nikdy nezveřejňujte svůj klíč Steam API, tokeny, hesla ani QR kódy. Než sdílíte protokol, projděte si ho. Nikdo z týmu se na ně nikdy nezeptá.",
            "**4. Žádné cheaty, hacky, cracky ani klíče.** Discord jejich sdílení nedovoluje a my také ne.",
            "**5. Správné místo:** otázky do {help}, chyby do {bugs}, přání do {ideas}, vždy jeden příspěvek.",
            "",
            "Steam Idle Automation je koníček a nemá nic společného s Valve ani se Steamem. Používáte ho na vlastní riziko.",
        ),
        "oznámení", "Jen velké novinky."),
    Language(
        "docs/i18n/hu/", "🇭🇺", "Magyar", "szabályok", "csevegés", "segítség", "hibák", "ötletek",
        "Rövid és kötelező.",
        "Minden verzió, magától és hang nélkül kiírva.",
        "Bármi a Steam és az alkalmazás körül.",
        "Kérdésenként egy bejegyzés. API-kulcsot, tokent vagy jelszót soha ne írj ki.",
        "Hibánként egy bejegyzés: verzió, rendszer, mit csináltál, mi történt.",
        "Ötletenként egy bejegyzés, szavazz a 👍 jellel.",
        "Kész", "Apróságok a motorháztető alatt.", (
            "**1. Légy kedves.** Nincs sértegetés, nincs gyűlölet, semmi szexuális.",
            "**2. Nincs spam, nincs reklám,** nincs kéretlen privát üzenet.",
            "**3. Tartsd titokban a titkaidat.** Soha ne írd ki a Steam API-kulcsodat, tokent, jelszót vagy QR-kódot. Nézd át a naplót, mielőtt megosztod. A csapatból soha senki nem fogja ezeket kérni.",
            "**4. Nincs csalás, hack, crack vagy kulcs.** A Discord nem engedi ezek megosztását, és mi sem.",
            "**5. Mindent a helyére:** kérdések ide: {help}, hibák ide: {bugs}, kívánságok ide: {ideas}, mindegyik külön bejegyzésben.",
            "",
            "A Steam Idle Automation hobbiprojekt, semmi köze a Valve-hoz vagy a Steamhez. Saját felelősségedre használod.",
        ),
        "bejelentések", "Csak a nagy hírek."),
    Language(
        "docs/i18n/ro/", "🇷🇴", "Română", "reguli", "discuții", "ajutor", "erori", "idei",
        "Scurte și obligatorii.",
        "Fiecare versiune, publicată automat și fără sunet.",
        "Orice legat de Steam și de aplicație.",
        "Câte o postare pe întrebare. Nu posta niciodată chei API, tokenuri sau parole.",
        "Câte o postare pe eroare: versiune, sistem, ce ai făcut, ce s-a întâmplat.",
        "Câte o postare pe idee, votează cu 👍.",
        "Gata", "Lucruri mici sub capotă.", (
            "**1. Poartă-te frumos.** Fără insulte, fără ură, nimic sexual.",
            "**2. Fără spam, fără reclamă,** fără mesaje private necerute.",
            "**3. Ține-ți secretele secrete.** Nu posta niciodată cheia ta Steam API, tokenuri, parole sau coduri QR. Uită-te printr-un jurnal înainte să îl distribui. Nimeni din echipă nu ți le va cere vreodată.",
            "**4. Fără cheat-uri, hackuri, crackuri sau chei.** Discord nu permite distribuirea lor, și nici noi.",
            "**5. Locul potrivit:** întrebările în {help}, erorile în {bugs}, dorințele în {ideas}, câte o postare pentru fiecare.",
            "",
            "Steam Idle Automation este un proiect făcut din pasiune și nu are nicio legătură cu Valve sau Steam. Îl folosești pe propriul risc.",
        ),
        "anunțuri", "Doar noutățile mari."),
    Language(
        "docs/i18n/sv/", "🇸🇪", "Svenska", "regler", "chatt", "hjälp", "buggar", "idéer",
        "Korta och bindande.",
        "Varje version, postad av sig själv och utan ljud.",
        "Allt möjligt kring Steam och appen.",
        "Ett inlägg per fråga. Posta aldrig API-nycklar, tokens eller lösenord.",
        "Ett inlägg per bugg: version, system, vad du gjorde, vad som hände.",
        "Ett inlägg per idé, rösta med 👍.",
        "Klart", "Små saker under huven.", (
            "**1. Var snäll.** Inga förolämpningar, inget hat, inget sexuellt.",
            "**2. Ingen spam, ingen reklam,** inga oombedda privata meddelanden.",
            "**3. Håll dina hemligheter hemliga.** Posta aldrig din Steam API-nyckel, tokens, lösenord eller QR-koder. Titta igenom en logg innan du delar den. Ingen från teamet kommer någonsin att fråga efter dem.",
            "**4. Inga fusk, hack, cracks eller nycklar.** Discord tillåter inte att de delas, och det gör inte vi heller.",
            "**5. Rätt plats:** frågor i {help}, fel i {bugs}, önskemål i {ideas}, ett inlägg var.",
            "",
            "Steam Idle Automation är ett hobbyprojekt och har ingen koppling till Valve eller Steam. Använd det på egen risk.",
        ),
        "meddelanden", "Bara de stora nyheterna."),
    Language(
        "docs/i18n/el/", "🇬🇷", "Ελληνικά", "κανόνες", "κουβέντα", "βοήθεια", "σφάλματα", "ιδέες",
        "Σύντομοι και δεσμευτικοί.",
        "Κάθε έκδοση, δημοσιεύεται μόνη της και χωρίς ήχο.",
        "Οτιδήποτε γύρω από το Steam και την εφαρμογή.",
        "Μία ανάρτηση ανά ερώτηση. Ποτέ μη δημοσιεύετε κλειδιά API, διακριτικά ή κωδικούς πρόσβασης.",
        "Μία ανάρτηση ανά σφάλμα: έκδοση, σύστημα, τι κάνατε, τι έγινε.",
        "Μία ανάρτηση ανά ιδέα, ψηφίστε με 👍.",
        "Έγινε", "Μικρά πράγματα κάτω από το καπό.", (
            "**1. Φερθείτε ευγενικά.** Χωρίς βρισιές, χωρίς μίσος, τίποτα σεξουαλικό.",
            "**2. Χωρίς spam, χωρίς διαφημίσεις,** χωρίς απρόσκλητα προσωπικά μηνύματα.",
            "**3. Κρατήστε μυστικά τα μυστικά σας.** Ποτέ μη δημοσιεύετε το κλειδί Steam API, διακριτικά, κωδικούς πρόσβασης ή κωδικούς QR. Ρίξτε μια ματιά σε μια καταγραφή πριν τη μοιραστείτε. Κανείς από την ομάδα δεν θα σας τα ζητήσει ποτέ.",
            "**4. Χωρίς cheat, hack, crack ή κλειδιά.** Το Discord δεν επιτρέπει να μοιράζονται, ούτε κι εμείς.",
            "**5. Το σωστό μέρος:** ερωτήσεις στο {help}, βλάβες στο {bugs}, επιθυμίες στο {ideas}, από μία ανάρτηση.",
            "",
            "Το Steam Idle Automation είναι ένα έργο χόμπι και δεν έχει καμία σχέση με τη Valve ή το Steam. Η χρήση γίνεται με δική σας ευθύνη.",
        ),
        "ανακοινώσεις", "Μόνο τα μεγάλα νέα."),
    Language(
        "docs/i18n/bg/", "🇧🇬", "Български", "правила", "чат", "помощ", "грешки", "идеи",
        "Кратко и задължително.",
        "Всяка версия, публикувана сама и без звук.",
        "Всичко около Steam и приложението.",
        "По една публикация на въпрос. Никога не публикувайте ключове за API, токени или пароли.",
        "По една публикация на грешка: версия, система, какво направихте, какво се случи.",
        "По една публикация на идея, гласувайте с 👍.",
        "Готово", "Дреболии под капака.", (
            "**1. Бъдете любезни.** Без обиди, без омраза, нищо сексуално.",
            "**2. Без спам, без реклама,** без непоискани лични съобщения.",
            "**3. Пазете тайните си в тайна.** Никога не публикувайте своя ключ за Steam API, токени, пароли или QR кодове. Прегледайте дневника, преди да го споделите. Никой от екипа никога няма да Ви ги поиска.",
            "**4. Без чийтове, хакове, кракове или ключове.** Discord не позволява споделянето им, ние също.",
            "**5. Правилното място:** въпроси в {help}, повреди в {bugs}, желания в {ideas}, всяко в отделна публикация.",
            "",
            "Steam Idle Automation е хоби проект и няма връзка с Valve или Steam. Използвайте го на свой риск.",
        ),
        "съобщения", "Само големите новини."),
    Language(
        "docs/i18n/da/", "🇩🇰", "Dansk", "regler", "chat", "hjælp", "fejl", "ideer",
        "Korte og bindende.",
        "Hver version, slået op af sig selv og uden lyd.",
        "Alt omkring Steam og appen.",
        "Ét opslag pr. spørgsmål. Slå aldrig API-nøgler, tokens eller adgangskoder op.",
        "Ét opslag pr. fejl: version, system, hvad du gjorde, hvad der skete.",
        "Ét opslag pr. idé, stem med 👍.",
        "Færdig", "Småting under motorhjelmen.", (
            "**1. Vær venlig.** Ingen fornærmelser, intet had, intet seksuelt.",
            "**2. Ingen spam, ingen reklame,** ingen uopfordrede private beskeder.",
            "**3. Hold dine hemmeligheder hemmelige.** Slå aldrig din Steam API-nøgle, tokens, adgangskoder eller QR-koder op. Kig en log igennem, før du deler den. Ingen fra teamet vil nogensinde spørge efter dem.",
            "**4. Ingen cheats, hacks, cracks eller nøgler.** Discord tillader ikke, at de deles, og det gør vi heller ikke.",
            "**5. Det rigtige sted:** spørgsmål i {help}, fejl i {bugs}, ønsker i {ideas}, ét opslag til hver.",
            "",
            "Steam Idle Automation er et hobbyprojekt og har ingen forbindelse til Valve eller Steam. Brug det på eget ansvar.",
        ),
        "meddelelser", "Kun de store nyheder."),
    Language(
        "docs/i18n/fi/", "🇫🇮", "Suomi", "säännöt", "keskustelu", "apu", "virheet", "ideat",
        "Lyhyet ja sitovat.",
        "Jokainen versio, julkaistaan itsestään ja äänettömästi.",
        "Kaikkea Steamiin ja sovellukseen liittyvää.",
        "Yksi julkaisu kysymystä kohti. Älä koskaan julkaise API-avaimia, tunnuksia tai salasanoja.",
        "Yksi julkaisu virhettä kohti: versio, järjestelmä, mitä teit, mitä tapahtui.",
        "Yksi julkaisu ideaa kohti, äänestä 👍.",
        "Valmis", "Pikkuasioita konepellin alla.", (
            "**1. Ole ystävällinen.** Ei loukkauksia, ei vihaa, ei mitään seksuaalista.",
            "**2. Ei roskapostia, ei mainoksia,** ei pyytämättömiä yksityisviestejä.",
            "**3. Pidä salaisuutesi salassa.** Älä koskaan julkaise Steam API -avaintasi, tunnuksiasi, salasanojasi tai QR-koodejasi. Katso loki läpi ennen kuin jaat sen. Kukaan tiimistä ei koskaan pyydä niitä.",
            "**4. Ei huijauksia, hakkerointia, krakkeja tai avaimia.** Discord ei salli niiden jakamista, emmekä mekään.",
            "**5. Oikea paikka:** kysymykset kanavalle {help}, viat kanavalle {bugs}, toiveet kanavalle {ideas}, yksi julkaisu kutakin kohti.",
            "",
            "Steam Idle Automation on harrastusprojekti, eikä sillä ole yhteyttä Valveen tai Steamiin. Käytä sitä omalla vastuullasi.",
        ),
        "ilmoitukset", "Vain suuret uutiset."),
    Language(
        "docs/i18n/nb/", "🇳🇴", "Norsk bokmål", "regler", "chat", "hjelp", "feil", "ideer",
        "Kort og bindende.",
        "Hver versjon, lagt ut av seg selv og uten lyd.",
        "Alt rundt Steam og programmet.",
        "Ett innlegg per spørsmål. Legg aldri ut API-nøkler, tokener eller passord.",
        "Ett innlegg per feil: versjon, system, hva du gjorde, hva som skjedde.",
        "Ett innlegg per idé, stem med 👍.",
        "Ferdig", "Småting under panseret.", (
            "**1. Vær snill.** Ingen fornærmelser, ikke noe hat, ikke noe seksuelt.",
            "**2. Ingen spam, ingen reklame,** ingen uoppfordrede private meldinger.",
            "**3. Hold hemmelighetene dine hemmelige.** Legg aldri ut Steam API-nøkkelen din, tokener, passord eller QR-koder. Se gjennom en logg før du deler den. Ingen fra teamet spør noen gang om dem.",
            "**4. Ingen juks, hacks, cracks eller nøkler.** Discord tillater ikke at de deles, og det gjør ikke vi heller.",
            "**5. Riktig sted:** spørsmål i {help}, feil i {bugs}, ønsker i {ideas}, ett innlegg til hver.",
            "",
            "Steam Idle Automation er et hobbyprosjekt og har ingen forbindelse til Valve eller Steam. Bruk det på egen risiko.",
        ),
        "kunngjøringer", "Bare de store nyhetene."),
    Language(
        "docs/i18n/hr/", "🇭🇷", "Hrvatski", "pravila", "razgovor", "pomoć", "greške", "ideje",
        "Kratko i obvezujuće.",
        "Svaka verzija, objavljuje se sama i bez zvuka.",
        "Sve oko Steama i aplikacije.",
        "Jedna objava po pitanju. Nikad ne objavljuj API ključeve, tokene ni lozinke.",
        "Jedna objava po grešci: verzija, sustav, što se radilo, što se dogodilo.",
        "Jedna objava po ideji, glasaj s 👍.",
        "Gotovo", "Sitnice ispod haube.", (
            "**1. Ljubaznost prije svega.** Bez uvreda, bez mržnje, ništa seksualno.",
            "**2. Bez spama, bez reklama,** bez neželjenih privatnih poruka.",
            "**3. Čuvaj svoje tajne.** Nikad ne objavljuj svoj Steam API ključ, tokene, lozinke ni QR kodove. Pregledaj zapisnik prije nego što ga podijeliš. Nitko iz tima nikad to neće tražiti.",
            "**4. Bez varanja, hakova, crackova i ključeva.** Discord ne dopušta njihovo dijeljenje, a ne dopuštamo ni mi.",
            "**5. Pravo mjesto:** pitanja u {help}, greške u {bugs}, želje u {ideas}, po jedna objava za svaku.",
            "",
            "Steam Idle Automation je hobi-projekt i nema veze s tvrtkom Valve ni sa Steamom. Koristiš ga na vlastitu odgovornost.",
        ),
        "najave", "Samo velike novosti."),
    Language(
        "docs/i18n/sk/", "🇸🇰", "Slovenčina", "pravidlá", "pokec", "pomoc", "chyby", "nápady",
        "Krátke a záväzné.",
        "Každá verzia, pridaná sama a bez zvuku.",
        "Čokoľvek okolo Steamu a aplikácie.",
        "Jeden príspevok na otázku. Nikdy nezverejňujte kľúče API, tokeny ani heslá.",
        "Jeden príspevok na chybu: verzia, systém, čo ste urobili, čo sa stalo.",
        "Jeden príspevok na nápad, hlasuje sa cez 👍.",
        "Hotovo", "Drobnosti pod kapotou.", (
            "**1. Buďte milí.** Žiadne urážky, žiadna nenávisť, nič sexuálne.",
            "**2. Žiadny spam, žiadna reklama,** žiadne nevyžiadané súkromné správy.",
            "**3. Tajomstvá si nechajte pre seba.** Nikdy nezverejňujte svoj kľúč Steam API, tokeny, heslá ani QR kódy. Skôr než budete zdieľať protokol, prezrite si ho. Nikto z tímu si ich nikdy nevypýta.",
            "**4. Žiadne cheaty, hacky, cracky ani kľúče.** Discord ich zdieľanie nedovoľuje a my tiež nie.",
            "**5. Správne miesto:** otázky do {help}, chyby do {bugs}, želania do {ideas}, vždy jeden príspevok.",
            "",
            "Steam Idle Automation je koníček a nemá nič spoločné so spoločnosťou Valve ani so Steamom. Používate ho na vlastné riziko.",
        ),
        "oznámenia", "Len veľké novinky."),
    Language(
        "docs/i18n/lt/", "🇱🇹", "Lietuvių", "taisyklės", "pokalbiai", "pagalba", "klaidos", "idėjos",
        "Trumpai ir privalomai.",
        "Kiekviena versija, paskelbta savaime ir be garso.",
        "Bet kas apie Steam ir programą.",
        "Vienas įrašas vienam klausimui. Niekada neskelbkite API raktų, prieigos raktų ar slaptažodžių.",
        "Vienas įrašas vienai klaidai: versija, sistema, ką darėte, kas nutiko.",
        "Vienas įrašas vienai idėjai, balsuojama su 👍.",
        "Atlikta", "Smulkmenos po variklio dangčiu.", (
            "**1. Būkite malonūs.** Jokių įžeidimų, jokios neapykantos, nieko seksualaus.",
            "**2. Jokio šlamšto, jokios reklamos,** jokių neprašytų asmeninių žinučių.",
            "**3. Paslaptis laikykite paslaptyje.** Niekada neskelbkite savo Steam API rakto, prieigos raktų, slaptažodžių ar QR kodų. Prieš dalydamiesi žurnalu, peržiūrėkite jį. Niekas iš komandos jų niekada neprašys.",
            "**4. Jokių cheatų, hakų, crackų ar raktų.** Discord neleidžia jais dalytis, mes taip pat.",
            "**5. Tinkama vieta:** klausimai – {help}, gedimai – {bugs}, pageidavimai – {ideas}, kiekvienam po vieną įrašą.",
            "",
            "Steam Idle Automation yra laisvalaikio projektas ir neturi jokio ryšio su Valve ar Steam. Naudojate savo rizika.",
        ),
        "skelbimai", "Tik didžiosios naujienos."),
    Language(
        "docs/i18n/sl/", "🇸🇮", "Slovenščina", "pravila", "klepet", "pomoč", "napake", "ideje",
        "Kratko in zavezujoče.",
        "Vsaka različica, objavljena samodejno in brez zvoka.",
        "Vse o Steamu in programu.",
        "Ena objava na vprašanje. Nikoli ne objavljajte ključev API, žetonov ali gesel.",
        "Ena objava na napako: različica, sistem, kaj ste naredili, kaj se je zgodilo.",
        "Ena objava na idejo, glasujte z 👍.",
        "Narejeno", "Drobnarije pod pokrovom.", (
            "**1. Bodite prijazni.** Brez žalitev, brez sovraštva, brez spolnih vsebin.",
            "**2. Brez neželene vsebine, brez oglaševanja,** brez nenaprošenih zasebnih sporočil.",
            "**3. Skrivnosti naj ostanejo skrivnosti.** Nikoli ne objavite svojega ključa API Steam, žetonov, gesel ali kod QR. Dnevnik preglejte, preden ga delite. Nihče iz ekipe vas nikoli ne bo prosil zanje.",
            "**4. Brez goljufij, hackov, crackov ali ključev.** Discord njihovega deljenja ne dovoljuje in mi tudi ne.",
            "**5. Pravo mesto:** vprašanja v {help}, napake v {bugs}, želje v {ideas}, za vsako ena objava.",
            "",
            "Steam Idle Automation je ljubiteljski projekt in ni povezan z družbo Valve ali Steamom. Uporabljate ga na lastno odgovornost.",
        ),
        "obvestila", "Samo velike novice."),
    Language(
        "docs/i18n/lv/", "🇱🇻", "Latviešu", "noteikumi", "sarunas", "palīdzība", "kļūdas", "idejas",
        "Īsi un saistoši.",
        "Katra versija, ievietota automātiski un bez skaņas.",
        "Viss par Steam un programmu.",
        "Viens ieraksts katram jautājumam. Nekad nepublicējiet API atslēgas, pilnvaras vai paroles.",
        "Viens ieraksts katrai kļūdai: versija, sistēma, ko darījāt, kas notika.",
        "Viens ieraksts katrai idejai, balsojiet ar 👍.",
        "Gatavs", "Sīkumi zem motora pārsega.", (
            "**1. Esiet laipni.** Nekādu apvainojumu, nekāda naida, nekā seksuāla.",
            "**2. Nekāda surogātpasta, nekādas reklāmas,** nekādu nelūgtu privātu ziņu.",
            "**3. Paturiet noslēpumus noslēpumā.** Nekad nepublicējiet savu Steam API atslēgu, pilnvaras, paroles vai QR kodus. Pirms kopīgojat žurnālu, pārskatiet to. Neviens no komandas to nekad neprasīs.",
            "**4. Nekādu krāpšanās kodu, uzlaušanas rīku, kreku vai atslēgu.** Discord neļauj tos kopīgot, un mēs arī ne.",
            "**5. Īstā vieta:** jautājumi kanālā {help}, kļūdas kanālā {bugs}, vēlmes kanālā {ideas}, katrai lietai savs ieraksts.",
            "",
            "Steam Idle Automation ir hobija projekts, un tam nav nekāda sakara ar Valve vai Steam. Lietojiet uz savu atbildību.",
        ),
        "paziņojumi", "Tikai lielie jaunumi."),
    Language(
        "docs/i18n/et/", "🇪🇪", "Eesti", "reeglid", "vestlus", "abi", "vead", "ideed",
        "Lühidalt ja siduvalt.",
        "Iga versioon, postitatud iseenesest ja ilma helita.",
        "Kõik Steami ja rakenduse ümber.",
        "Iga küsimuse kohta üks postitus. Ärge postitage kunagi API võtmeid, tokeneid ega paroole.",
        "Iga vea kohta üks postitus: versioon, süsteem, mida tegite, mis juhtus.",
        "Iga idee kohta üks postitus, hääletage 👍 abil.",
        "Valmis", "Väikesed asjad kapoti all.", (
            "**1. Olge sõbralikud.** Ei mingeid solvanguid, vihkamist ega seksuaalset sisu.",
            "**2. Ei mingit spämmi ega reklaami,** ega privaatsõnumeid, mida keegi pole palunud.",
            "**3. Hoidke oma saladused saladuses.** Ärge postitage kunagi oma Steam API võtit, tokeneid, paroole ega QR-koode. Vaadake logi enne jagamist läbi. Keegi meeskonnast ei küsi neid teilt kunagi.",
            "**4. Ei mingeid petuprogramme, häkke, kräkke ega tootekoode.** Discord ei luba neid jagada ja meie ka mitte.",
            "**5. Õige koht:** küsimused kanalisse {help}, vead kanalisse {bugs}, soovid kanalisse {ideas}, iga asja kohta üks postitus.",
            "",
            "Steam Idle Automation on hobiprojekt ja sellel pole sidet Valve’i ega Steamiga. Kasutate seda omal vastutusel.",
        ),
        "teadaanded", "Ainult suured uudised."),
    Language(
        "docs/i18n/ga/", "🇮🇪", "Gaeilge", "rialacha", "comhrá", "cabhair", "fabhtanna", "smaointe",
        "Gearr agus ceangailteach.",
        "Gach leagan, postáilte leis féin agus gan fuaim.",
        "Rud ar bith faoi Steam agus faoin aip.",
        "Postáil amháin in aghaidh na ceiste. Ná postáil eochracha API, comharthaí ná pasfhocail riamh.",
        "Postáil amháin in aghaidh an fhabhta: leagan, córas, cad a rinne tú, cad a tharla.",
        "Postáil amháin in aghaidh an smaoinimh, vótáil le 👍.",
        "Déanta", "Rudaí beaga faoin mboinéad.", (
            "**1. Bí cineálta.** Gan maslaí, gan fuath, gan aon rud gnéasach.",
            "**2. Gan turscar, gan fógraíocht,** gan teachtaireachtaí príobháideacha nár iarradh.",
            "**3. Coinnigh do rúin rúnda.** Ná postáil d’eochair Steam API, comharthaí, pasfhocail ná cóid QR riamh. Féach tríd an loga sula roinneann tú é. Ní iarrfaidh duine ar bith ón bhfoireann iad riamh.",
            "**4. Gan cleasa, haiceanna, craiceanna ná eochracha.** Ní cheadaíonn Discord iad a roinnt, ná muidne ach oiread.",
            "**5. An áit cheart:** ceisteanna in {help}, lochtanna in {bugs}, mianta in {ideas}, postáil amháin an ceann.",
            "",
            "Tionscadal caithimh aimsire is ea Steam Idle Automation agus níl aon bhaint aige le Valve ná le Steam. Úsáid é ar do phriacal féin.",
        ),
        "fógraí", "An nuacht mhór amháin."),
)


def place(language: Language) -> tuple[bool, str]:
    """Where a language stands in the alphabet: by the name people see, without accents. Names in another script have no place
    between A and Z, they follow by their English name."""
    plain = "".join(c for c in unicodedata.normalize("NFD", language.name) if not unicodedata.combining(c)).casefold()
    if plain[0].isascii():
        return False, plain
    file = Path(__file__).resolve().parent.parent / "languages" / f"{Path(language.folder).name}.json"
    return True, json.loads(file.read_text(encoding="utf-8"))["about"]["english"].casefold()


LANGUAGES = (ENGLISH, *sorted(OTHERS, key=place))       # the order on the server; a new language may stand anywhere in OTHERS
