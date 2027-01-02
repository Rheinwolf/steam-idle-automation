"""Write the texts of the voice commands into the phone apps (v3.1.1).

    python packaging/voice_l10n.py && python packaging/gen_mobile_strings.py

The lines that start with vo_, in_voice or say_voice are replaced and stand before the fleet_ lines. The examples (vo_ex_…) have to be
sentences the PC understands: ``tests/test_voice_texts.py`` says each of them to :mod:`steam_idle.voice`.
"""
from __future__ import annotations

from pathlib import Path

PHONE = Path(__file__).resolve().parent.parent / "mobile" / "shared" / "strings"
MINE = ("vo_", "in_voice", "say_voice")
KEYS = """vo_title vo_say vo_examples vo_ex_start vo_ex_stop vo_ex_all vo_ex_part vo_ex_slots vo_ex_open vo_ex_status vo_speak vo_again vo_type vo_heard
vo_listening vo_slots vo_open vo_unknown vo_else vo_running vo_idle vo_excluded vo_go vo_in vo_none vo_nothing vo_denied vo_button vo_ask vo_ask_always
vo_ask_soon vo_ask_unsure vo_ask_hint vo_auto vo_lang vo_lang_app vo_local vo_local_hint vo_privacy vo_privacy_ios vo_mic vo_speech
in_voice in_voice_text in_voice_say in_voice_ask in_voice_no say_voice""".split()

_TEXTS = {
    "en": """
Voice command
Say what the PC should do
For example
Start {0}
Stop {0}
Stop everything
Start playtime
12 games at once
Show {0}
How much longer?
Speak
Speak again
Or type it
Heard
I am listening …
Games at once: {0}
Show {0}
I did not understand that.
Or did you mean
Is already running.
Is not running right now.
This game is excluded. It will not start until you allow it again on the PC.
Do it
Runs in {0} s
This phone has no speech recognition. You can type the command instead.
I heard nothing. Please try again.
The app may not use the microphone or the speech recognition. You can allow both in the settings of the iPhone, or type the command.
Microphone button on the overview
Before a command runs
Always ask
Wait 3 seconds, then run
Only ask when unsure
Unlocking achievements always asks, because it cannot be undone.
Listen at once when the page opens
Language you speak
Like the app
Recognise on the phone if possible
Then your voice stays on the phone. It may understand a little less, and the language has to be downloaded there.
The speech recognition of your phone does the listening. This app has no access to the microphone: it only gets the text and sends it to your PC.
Apple's speech recognition turns your voice into text, on the iPhone or at Apple. This app keeps no recording and only sends the text to your PC.
The app listens while you say a command for your PC. It keeps no recording.
Your spoken command becomes text, so that your PC can understand it.
Voice command
Say or type what the PC should do, for example “Start Portal 2”. It asks before it runs.
Command
What should the PC do?
I did not understand “{0}”.
Command for {0}
""",
    "de": """
Sprachbefehl
Sag, was der PC tun soll
Zum Beispiel
Starte {0}
Stoppe {0}
Stopp alles
Starte die Spielzeit
12 Spiele gleichzeitig
Zeig mir {0}
Wie lange noch?
Sprechen
Noch mal sprechen
Oder eintippen
Gehört
Ich höre zu …
Spiele gleichzeitig: {0}
{0} anzeigen
Das habe ich nicht verstanden.
Oder meintest du
Läuft schon.
Läuft gerade nicht.
Dieses Spiel ist ausgeschlossen. Es startet erst, wenn du es am PC wieder erlaubst.
Ausführen
Startet in {0} s
Dieses Handy hat keine Spracherkennung. Du kannst den Befehl eintippen.
Ich habe nichts gehört. Versuch es noch mal.
Die App darf das Mikrofon oder die Spracherkennung nicht benutzen. Beides kannst du in den iPhone-Einstellungen erlauben, oder du tippst den Befehl ein.
Mikrofon-Knopf in der Übersicht
Bevor ein Befehl läuft
Immer fragen
3 Sekunden warten, dann ausführen
Nur fragen, wenn unsicher
Beim Freischalten von Erfolgen wird immer gefragt, denn das lässt sich nicht rückgängig machen.
Beim Öffnen sofort zuhören
Sprache, die du sprichst
Wie die App
Wenn möglich auf dem Handy erkennen
Dann bleibt deine Stimme auf dem Handy. Es versteht vielleicht etwas weniger, und die Sprache muss dort geladen sein.
Zuhören tut die Spracherkennung deines Handys. Diese App hat keinen Zugriff auf das Mikrofon: Sie bekommt nur den Text und schickt ihn an deinen PC.
Apples Spracherkennung macht aus deiner Stimme Text, auf dem iPhone oder bei Apple. Diese App behält keine Aufnahme und schickt nur den Text an deinen PC.
Die App hört zu, während du einen Befehl für deinen PC sagst. Sie behält keine Aufnahme.
Dein gesprochener Befehl wird zu Text, damit dein PC ihn versteht.
Sprachbefehl
Sag oder tippe, was der PC tun soll, zum Beispiel „Starte Portal 2“. Vor dem Ausführen wird gefragt.
Befehl
Was soll der PC tun?
„{0}“ habe ich nicht verstanden.
Befehl für {0}
""",
    "fr": """
Commande vocale
Dis ce que le PC doit faire
Par exemple
Lance {0}
Arrête {0}
Arrête tout
Lance le temps de jeu
12 jeux en même temps
Montre-moi {0}
Combien de temps encore ?
Parler
Parler à nouveau
Ou écris-la
Entendu
J'écoute …
Jeux en même temps : {0}
Afficher {0}
Je n'ai pas compris.
Ou voulais-tu dire
Tourne déjà.
Ne tourne pas en ce moment.
Ce jeu est exclu. Il ne démarrera que si tu l'autorises à nouveau sur le PC.
Exécuter
Exécution dans {0} s
Ce téléphone n'a pas de reconnaissance vocale. Tu peux écrire la commande.
Je n'ai rien entendu. Réessaie.
L'app n'a pas accès au micro ou à la reconnaissance vocale. Tu peux autoriser les deux dans les réglages de l'iPhone, ou écrire la commande.
Bouton micro dans l'aperçu
Avant d'exécuter une commande
Toujours demander
Attendre 3 secondes, puis exécuter
Demander seulement en cas de doute
Le déblocage des succès demande toujours, car il est irréversible.
Écouter dès l'ouverture
Langue que tu parles
Comme l'app
Reconnaître sur le téléphone si possible
Ta voix reste alors sur le téléphone. Il comprend peut-être un peu moins bien, et la langue doit y être téléchargée.
C'est la reconnaissance vocale de ton téléphone qui écoute. Cette app n'a pas accès au micro : elle reçoit seulement le texte et l'envoie à ton PC.
La reconnaissance vocale d'Apple transforme ta voix en texte, sur l'iPhone ou chez Apple. Cette app ne garde aucun enregistrement et envoie seulement le texte à ton PC.
L'app écoute pendant que tu dis une commande pour ton PC. Elle ne garde aucun enregistrement.
Ta commande parlée devient du texte pour que ton PC la comprenne.
Commande vocale
Dis ou écris ce que le PC doit faire, par exemple « Lance Portal 2 ». Une confirmation est demandée avant.
Commande
Que doit faire le PC ?
Je n'ai pas compris « {0} ».
Commande pour {0}
""",
    "es": """
Comando de voz
Di qué debe hacer el PC
Por ejemplo
Inicia {0}
Detén {0}
Detén todo
Inicia el tiempo de juego
12 juegos a la vez
Muéstrame {0}
¿Cuánto falta?
Hablar
Hablar otra vez
O escríbelo
He oído
Te escucho …
Juegos a la vez: {0}
Mostrar {0}
No lo he entendido.
O querías decir
Ya está en marcha.
Ahora mismo no está en marcha.
Este juego está excluido. No se iniciará hasta que lo permitas de nuevo en el PC.
Ejecutar
Se ejecuta en {0} s
Este teléfono no tiene reconocimiento de voz. Puedes escribir el comando.
No he oído nada. Inténtalo otra vez.
La app no puede usar el micrófono o el reconocimiento de voz. Puedes permitir ambos en los ajustes del iPhone o escribir el comando.
Botón de micrófono en el resumen
Antes de ejecutar un comando
Preguntar siempre
Esperar 3 segundos y ejecutar
Preguntar solo si hay dudas
Al desbloquear logros siempre se pregunta, porque no se puede deshacer.
Escuchar nada más abrir
Idioma que hablas
Como la app
Reconocer en el teléfono si es posible
Así tu voz se queda en el teléfono. Puede que entienda un poco menos, y el idioma tiene que estar descargado.
Quien escucha es el reconocimiento de voz de tu teléfono. Esta app no tiene acceso al micrófono: solo recibe el texto y lo envía a tu PC.
El reconocimiento de voz de Apple convierte tu voz en texto, en el iPhone o en Apple. Esta app no guarda ninguna grabación y solo envía el texto a tu PC.
La app escucha mientras dices un comando para tu PC. No guarda ninguna grabación.
Tu comando hablado se convierte en texto para que tu PC lo entienda.
Comando de voz
Di o escribe qué debe hacer el PC, por ejemplo «Inicia Portal 2». Pregunta antes de ejecutarlo.
Comando
¿Qué debe hacer el PC?
No he entendido «{0}».
Comando para {0}
""",
    "it": """
Comando vocale
Di' cosa deve fare il PC
Per esempio
Avvia {0}
Ferma {0}
Ferma tutto
Avvia il tempo di gioco
12 giochi contemporaneamente
Mostrami {0}
Quanto manca?
Parla
Parla di nuovo
Oppure scrivilo
Ho sentito
Ti ascolto …
Giochi contemporaneamente: {0}
Mostra {0}
Non ho capito.
Oppure intendevi
È già in esecuzione.
Al momento non è in esecuzione.
Questo gioco è escluso. Partirà solo quando lo permetterai di nuovo sul PC.
Esegui
Parte tra {0} s
Questo telefono non ha il riconoscimento vocale. Puoi scrivere il comando.
Non ho sentito nulla. Riprova.
L'app non può usare il microfono o il riconoscimento vocale. Puoi consentire entrambi nelle impostazioni dell'iPhone oppure scrivere il comando.
Pulsante microfono nella panoramica
Prima di eseguire un comando
Chiedi sempre
Aspetta 3 secondi, poi esegui
Chiedi solo in caso di dubbio
Per sbloccare gli obiettivi chiede sempre, perché non si può annullare.
Ascolta subito all'apertura
Lingua che parli
Come l'app
Riconosci sul telefono se possibile
Così la tua voce resta sul telefono. Potrebbe capire un po' meno, e la lingua deve essere scaricata lì.
Ad ascoltare è il riconoscimento vocale del tuo telefono. Questa app non ha accesso al microfono: riceve solo il testo e lo invia al tuo PC.
Il riconoscimento vocale di Apple trasforma la tua voce in testo, sull'iPhone o da Apple. Questa app non conserva registrazioni e invia solo il testo al tuo PC.
L'app ascolta mentre dici un comando per il tuo PC. Non conserva registrazioni.
Il comando che pronunci diventa testo, così il tuo PC lo capisce.
Comando vocale
Di' o scrivi cosa deve fare il PC, per esempio «Avvia Portal 2». Prima di eseguire chiede conferma.
Comando
Cosa deve fare il PC?
Non ho capito «{0}».
Comando per {0}
""",
    "pt-BR": """
Comando de voz
Diga o que o PC deve fazer
Por exemplo
Inicie {0}
Pare {0}
Pare tudo
Inicie o tempo de jogo
12 jogos ao mesmo tempo
Mostre {0}
Quanto falta?
Falar
Falar de novo
Ou digite
Ouvi
Estou ouvindo …
Jogos ao mesmo tempo: {0}
Mostrar {0}
Não entendi.
Ou você quis dizer
Já está rodando.
Não está rodando agora.
Este jogo está excluído. Ele só inicia quando você permitir de novo no PC.
Executar
Executa em {0} s
Este celular não tem reconhecimento de voz. Você pode digitar o comando.
Não ouvi nada. Tente de novo.
O app não pode usar o microfone ou o reconhecimento de voz. Você pode permitir os dois nos ajustes do iPhone ou digitar o comando.
Botão de microfone na visão geral
Antes de executar um comando
Sempre perguntar
Esperar 3 segundos e executar
Perguntar só em caso de dúvida
Ao desbloquear conquistas, sempre pergunta, porque não dá para desfazer.
Ouvir assim que abrir
Idioma que você fala
Como o app
Reconhecer no celular se possível
Assim sua voz fica no celular. Ele pode entender um pouco menos, e o idioma precisa estar baixado nele.
Quem ouve é o reconhecimento de voz do seu celular. Este app não tem acesso ao microfone: recebe só o texto e o envia ao seu PC.
O reconhecimento de voz da Apple transforma sua voz em texto, no iPhone ou na Apple. Este app não guarda gravação e envia só o texto ao seu PC.
O app ouve enquanto você diz um comando para o seu PC. Ele não guarda gravação.
Seu comando falado vira texto para que o seu PC o entenda.
Comando de voz
Diga ou digite o que o PC deve fazer, por exemplo “Inicie Portal 2”. Ele pergunta antes de executar.
Comando
O que o PC deve fazer?
Não entendi “{0}”.
Comando para {0}
""",
    "nl": """
Spraakopdracht
Zeg wat de pc moet doen
Bijvoorbeeld
Start {0}
Stop {0}
Stop alles
Start speeltijd
12 spellen tegelijk
Toon {0}
Hoe lang nog?
Spreken
Opnieuw spreken
Of typ het
Gehoord
Ik luister …
Spellen tegelijk: {0}
{0} tonen
Dat heb ik niet begrepen.
Of bedoelde je
Draait al.
Draait nu niet.
Dit spel is uitgesloten. Het start pas als je het op de pc weer toestaat.
Uitvoeren
Start over {0} s
Deze telefoon heeft geen spraakherkenning. Je kunt de opdracht typen.
Ik heb niets gehoord. Probeer het nog eens.
De app mag de microfoon of de spraakherkenning niet gebruiken. Je kunt beide toestaan in de instellingen van de iPhone, of de opdracht typen.
Microfoonknop in het overzicht
Voordat een opdracht loopt
Altijd vragen
3 seconden wachten, dan uitvoeren
Alleen vragen bij twijfel
Bij het ontgrendelen van prestaties wordt altijd gevraagd, want dat kan niet ongedaan worden gemaakt.
Meteen luisteren bij het openen
Taal die je spreekt
Zoals de app
Indien mogelijk op de telefoon herkennen
Dan blijft je stem op de telefoon. Hij verstaat misschien iets minder, en de taal moet daar gedownload zijn.
De spraakherkenning van je telefoon luistert. Deze app heeft geen toegang tot de microfoon: hij krijgt alleen de tekst en stuurt die naar je pc.
De spraakherkenning van Apple maakt tekst van je stem, op de iPhone of bij Apple. Deze app bewaart geen opname en stuurt alleen de tekst naar je pc.
De app luistert terwijl je een opdracht voor je pc zegt. Hij bewaart geen opname.
Je gesproken opdracht wordt tekst, zodat je pc hem begrijpt.
Spraakopdracht
Zeg of typ wat de pc moet doen, bijvoorbeeld ‘Start Portal 2’. Er wordt eerst om bevestiging gevraagd.
Opdracht
Wat moet de pc doen?
‘{0}’ heb ik niet begrepen.
Opdracht voor {0}
""",
    "pl": """
Polecenie głosowe
Powiedz, co ma zrobić komputer
Na przykład
Uruchom {0}
Zatrzymaj {0}
Zatrzymaj wszystko
Uruchom czas gry
12 gier jednocześnie
Pokaż {0}
Ile jeszcze?
Mów
Powiedz jeszcze raz
Albo wpisz
Usłyszano
Słucham …
Gry jednocześnie: {0}
Pokaż {0}
Nie rozumiem.
A może chodziło o
Już działa.
Teraz nie działa.
Ta gra jest wykluczona. Uruchomi się dopiero, gdy znów na to pozwolisz na komputerze.
Wykonaj
Start za {0} s
Ten telefon nie ma rozpoznawania mowy. Możesz wpisać polecenie.
Nic nie słychać. Spróbuj jeszcze raz.
Aplikacja nie może używać mikrofonu lub rozpoznawania mowy. Możesz zezwolić na oba w ustawieniach iPhone'a albo wpisać polecenie.
Przycisk mikrofonu w przeglądzie
Zanim polecenie się wykona
Zawsze pytaj
Poczekaj 3 sekundy i wykonaj
Pytaj tylko w razie wątpliwości
Przy odblokowywaniu osiągnięć zawsze pada pytanie, bo nie da się tego cofnąć.
Słuchaj od razu po otwarciu
Język, w którym mówisz
Jak aplikacja
Rozpoznawaj w telefonie, jeśli się da
Wtedy twój głos zostaje w telefonie. Może rozumieć trochę mniej, a język musi być tam pobrany.
Słucha rozpoznawanie mowy twojego telefonu. Ta aplikacja nie ma dostępu do mikrofonu: dostaje tylko tekst i wysyła go do twojego komputera.
Rozpoznawanie mowy Apple zamienia twój głos w tekst, na iPhonie albo w Apple. Ta aplikacja nie zachowuje nagrań i wysyła do komputera tylko tekst.
Aplikacja słucha, gdy mówisz polecenie dla komputera. Nie zachowuje nagrań.
Wypowiedziane polecenie staje się tekstem, żeby komputer je zrozumiał.
Polecenie głosowe
Powiedz lub wpisz, co ma zrobić komputer, na przykład „Uruchom Portal 2”. Przed wykonaniem pada pytanie.
Polecenie
Co ma zrobić komputer?
Nie rozumiem „{0}”.
Polecenie dla {0}
""",
    "ru": """
Голосовая команда
Скажите, что должен сделать ПК
Например
Запусти {0}
Останови {0}
Останови всё
Запусти игровое время
12 игр одновременно
Покажи {0}
Сколько осталось?
Говорить
Сказать ещё раз
Или введите текст
Услышано
Слушаю …
Игр одновременно: {0}
Показать {0}
Не удалось понять.
Или вы имели в виду
Уже запущено.
Сейчас не запущено.
Эта игра исключена. Она запустится, только когда вы снова разрешите её на ПК.
Выполнить
Запуск через {0} с
На этом телефоне нет распознавания речи. Команду можно ввести текстом.
Ничего не слышно. Попробуйте ещё раз.
Приложению нельзя использовать микрофон или распознавание речи. Разрешите их в настройках iPhone или введите команду текстом.
Кнопка микрофона в обзоре
Перед выполнением команды
Всегда спрашивать
Подождать 3 секунды и выполнить
Спрашивать только при сомнении
Перед открытием достижений вопрос задаётся всегда, потому что это нельзя отменить.
Слушать сразу при открытии
Язык, на котором вы говорите
Как в приложении
Распознавать на телефоне, если возможно
Тогда голос остаётся на телефоне. Он может понимать чуть хуже, и язык должен быть загружен.
Слушает распознавание речи вашего телефона. У этого приложения нет доступа к микрофону: оно получает только текст и отправляет его на ваш ПК.
Распознавание речи Apple превращает голос в текст, на iPhone или в Apple. Это приложение не хранит записей и отправляет на ваш ПК только текст.
Приложение слушает, пока вы говорите команду для ПК. Записи не хранятся.
Сказанная команда становится текстом, чтобы ПК её понял.
Голосовая команда
Скажите или введите, что должен сделать ПК, например «Запусти Portal 2». Перед выполнением будет вопрос.
Команда
Что должен сделать ПК?
Не удалось понять «{0}».
Команда для {0}
""",
    "uk": """
Голосова команда
Скажіть, що має зробити ПК
Наприклад
Запусти {0}
Зупини {0}
Зупини все
Запусти ігровий час
12 ігор одночасно
Покажи {0}
Скільки залишилося?
Говорити
Сказати ще раз
Або введіть текст
Почуто
Слухаю …
Ігор одночасно: {0}
Показати {0}
Не вдалося зрозуміти.
Або ви мали на увазі
Уже запущено.
Зараз не запущено.
Цю гру виключено. Вона запуститься, лише коли ви знову дозволите її на ПК.
Виконати
Запуск через {0} с
На цьому телефоні немає розпізнавання мовлення. Команду можна ввести текстом.
Нічого не чути. Спробуйте ще раз.
Застосунку не можна використовувати мікрофон або розпізнавання мовлення. Дозвольте їх у налаштуваннях iPhone або введіть команду текстом.
Кнопка мікрофона в огляді
Перед виконанням команди
Завжди запитувати
Зачекати 3 секунди й виконати
Запитувати лише в разі сумніву
Перед відкриттям досягнень запитання буде завжди, бо це не можна скасувати.
Слухати одразу після відкриття
Мова, якою ви говорите
Як у застосунку
Розпізнавати на телефоні, якщо можливо
Тоді голос залишається на телефоні. Він може розуміти трохи гірше, і мову треба завантажити.
Слухає розпізнавання мовлення вашого телефона. Цей застосунок не має доступу до мікрофона: він отримує лише текст і надсилає його на ваш ПК.
Розпізнавання мовлення Apple перетворює голос на текст, на iPhone або в Apple. Цей застосунок не зберігає записів і надсилає на ваш ПК лише текст.
Застосунок слухає, поки ви говорите команду для ПК. Записи не зберігаються.
Сказана команда стає текстом, щоб ПК її зрозумів.
Голосова команда
Скажіть або введіть, що має зробити ПК, наприклад «Запусти Portal 2». Перед виконанням буде запитання.
Команда
Що має зробити ПК?
Не вдалося зрозуміти «{0}».
Команда для {0}
""",
    "tr": """
Sesli komut
Bilgisayarın ne yapacağını söyle
Örneğin
{0} başlat
{0} durdur
Her şeyi durdur
Oyun süresini başlat
Aynı anda 12 oyun
{0} göster
Ne kadar kaldı?
Konuş
Yeniden konuş
Ya da yaz
Duyulan
Dinliyorum …
Aynı anda oyun: {0}
{0} göster
Bunu anlamadım.
Yoksa şunu mu demek istedin
Zaten çalışıyor.
Şu anda çalışmıyor.
Bu oyun hariç tutulmuş. Bilgisayarda yeniden izin verene kadar başlamaz.
Uygula
{0} sn içinde başlar
Bu telefonda konuşma tanıma yok. Komutu yazabilirsin.
Hiçbir şey duymadım. Tekrar dene.
Uygulama mikrofonu veya konuşma tanımayı kullanamıyor. İkisine de iPhone ayarlarından izin verebilir ya da komutu yazabilirsin.
Genel bakışta mikrofon düğmesi
Bir komut uygulanmadan önce
Her zaman sor
3 saniye bekle, sonra uygula
Yalnızca emin değilse sor
Başarım açarken her zaman sorulur, çünkü geri alınamaz.
Açılınca hemen dinle
Konuştuğun dil
Uygulama gibi
Mümkünse telefonda tanı
Böylece sesin telefonda kalır. Biraz daha az anlayabilir ve dilin telefona indirilmiş olması gerekir.
Dinleyen, telefonunun konuşma tanımasıdır. Bu uygulamanın mikrofona erişimi yok: yalnızca metni alır ve bilgisayarına gönderir.
Apple'ın konuşma tanıması sesini iPhone'da veya Apple'da metne çevirir. Bu uygulama kayıt tutmaz ve bilgisayarına yalnızca metni gönderir.
Uygulama, bilgisayarın için bir komut söylerken dinler. Kayıt tutmaz.
Söylediğin komut metne çevrilir, böylece bilgisayarın onu anlar.
Sesli komut
Bilgisayarın ne yapacağını söyle ya da yaz, örneğin “Portal 2 başlat”. Uygulamadan önce sorar.
Komut
Bilgisayar ne yapsın?
“{0}” anlaşılamadı.
{0} için komut
""",
    "ja": """
音声コマンド
PCにしてほしいことを話してください
例
{0}を開始して
{0}を停止して
全部停止して
プレイ時間を開始して
同時に12ゲーム
{0}を見せて
あとどれくらい
話す
もう一度話す
または入力
聞き取った内容
聞いています…
同時に動かすゲーム数：{0}
{0}を表示
わかりませんでした。
もしかして
すでに動いています。
今は動いていません。
このゲームは除外されています。PCで再び許可するまで開始しません。
実行
{0}秒後に実行
この電話には音声認識がありません。コマンドを入力できます。
何も聞こえませんでした。もう一度お試しください。
アプリはマイクまたは音声認識を使用できません。iPhoneの設定で両方を許可するか、コマンドを入力してください。
概要にマイクボタンを表示
コマンドを実行する前に
常に確認する
3秒待ってから実行
確信がないときだけ確認
実績の解除は元に戻せないため、常に確認します。
開いたらすぐに聞く
話す言語
アプリと同じ
できれば電話の中で認識する
声は電話の外に出ません。認識の精度が少し下がることがあり、その言語のダウンロードが必要です。
聞き取るのは電話の音声認識です。このアプリはマイクにアクセスできず、文字だけを受け取ってあなたのPCに送ります。
Appleの音声認識が、iPhone上またはAppleで声を文字に変えます。このアプリは録音を保存せず、文字だけをあなたのPCに送ります。
PCへのコマンドを話している間、アプリが聞き取ります。録音は保存しません。
PCが理解できるように、話したコマンドを文字に変えます。
音声コマンド
PCにしてほしいことを話すか入力します。例：「Portal 2を開始して」。実行前に確認します。
コマンド
PCに何をさせますか？
「{0}」はわかりませんでした。
{0}にコマンド
""",
    "zh-CN": """
语音命令
说出电脑要做什么
例如
启动{0}
停止{0}
全部停止
开始游戏时间
同时12个游戏
查看{0}
还要多久
说话
再说一次
或者输入
听到的内容
正在听……
同时运行的游戏：{0}
查看{0}
没有听懂。
或者你是想说
已经在运行。
现在没有运行。
这个游戏已被排除。在电脑上重新允许后才会启动。
执行
{0} 秒后执行
这部手机没有语音识别。你可以输入命令。
什么也没听到。请再试一次。
应用不能使用麦克风或语音识别。你可以在 iPhone 设置中允许这两项，或者输入命令。
在概览中显示麦克风按钮
执行命令之前
总是询问
等待 3 秒后执行
不确定时才询问
解锁成就无法撤销，所以总会询问。
打开后立即开始听
你说的语言
与应用相同
尽量在手机上识别
这样你的声音会留在手机上。识别可能稍差一些，并且需要先下载该语言。
负责听的是手机自带的语音识别。本应用无法访问麦克风，只会收到文字并发送到你的电脑。
Apple 的语音识别会在 iPhone 上或在 Apple 把你的声音变成文字。本应用不保存录音，只把文字发送到你的电脑。
在你对电脑说命令时，应用会聆听。不保存录音。
你说的命令会变成文字，让电脑能够理解。
语音命令
说出或输入电脑要做什么，例如“启动Portal 2”。执行前会先询问。
命令
电脑要做什么？
没有听懂“{0}”。
给{0}的命令
""",
    "zh-TW": """
語音指令
說出電腦要做什麼
例如
啟動{0}
停止{0}
全部停止
開始遊戲時間
同時12個遊戲
查看{0}
還要多久
說話
再說一次
或者輸入
聽到的內容
正在聆聽……
同時執行的遊戲：{0}
查看{0}
沒有聽懂。
或者你是想說
已經在執行。
現在沒有執行。
這個遊戲已被排除。在電腦上重新允許後才會啟動。
執行
{0} 秒後執行
這支手機沒有語音辨識。你可以輸入指令。
什麼也沒聽到。請再試一次。
應用程式不能使用麥克風或語音辨識。你可以在 iPhone 設定中允許這兩項，或者輸入指令。
在總覽中顯示麥克風按鈕
執行指令之前
一律詢問
等待 3 秒後執行
不確定時才詢問
解鎖成就無法復原，所以一律會詢問。
開啟後立即聆聽
你說的語言
與應用程式相同
盡量在手機上辨識
這樣你的聲音會留在手機上。辨識可能稍差一些，而且需要先下載該語言。
負責聆聽的是手機內建的語音辨識。這個應用程式無法使用麥克風，只會收到文字並傳送到你的電腦。
Apple 的語音辨識會在 iPhone 上或在 Apple 把你的聲音變成文字。這個應用程式不保存錄音，只把文字傳送到你的電腦。
在你對電腦說指令時，應用程式會聆聽。不保存錄音。
你說的指令會變成文字，讓電腦能夠理解。
語音指令
說出或輸入電腦要做什麼，例如「啟動Portal 2」。執行前會先詢問。
指令
電腦要做什麼？
沒有聽懂「{0}」。
給{0}的指令
""",
    "ko": """
음성 명령
PC가 할 일을 말하세요
예시
{0} 시작해 줘
{0} 중지해 줘
전부 중지해 줘
플레이 시간 시작해 줘
동시에 게임 12개
{0} 보여 줘
얼마나 남았어
말하기
다시 말하기
또는 입력
들은 내용
듣고 있어요…
동시에 실행하는 게임: {0}
{0} 보기
이해하지 못했습니다.
혹시 이걸 말씀하셨나요
이미 실행 중입니다.
지금은 실행 중이 아닙니다.
이 게임은 제외되어 있습니다. PC에서 다시 허용해야 시작됩니다.
실행
{0}초 후 실행
이 휴대폰에는 음성 인식이 없습니다. 명령을 입력할 수 있습니다.
아무 소리도 듣지 못했습니다. 다시 시도하세요.
앱이 마이크나 음성 인식을 사용할 수 없습니다. iPhone 설정에서 둘 다 허용하거나 명령을 입력하세요.
개요에 마이크 버튼 표시
명령을 실행하기 전에
항상 묻기
3초 기다린 후 실행
확실하지 않을 때만 묻기
도전 과제 해제는 되돌릴 수 없으므로 항상 묻습니다.
열면 바로 듣기
말하는 언어
앱과 같게
가능하면 휴대폰에서 인식
그러면 목소리가 휴대폰에만 남습니다. 인식률이 조금 낮을 수 있고, 해당 언어를 내려받아야 합니다.
듣는 것은 휴대폰의 음성 인식입니다. 이 앱은 마이크에 접근할 수 없으며, 글자만 받아 내 PC로 보냅니다.
Apple의 음성 인식이 iPhone이나 Apple에서 목소리를 글자로 바꿉니다. 이 앱은 녹음을 보관하지 않고 글자만 내 PC로 보냅니다.
PC에 내릴 명령을 말하는 동안 앱이 듣습니다. 녹음은 보관하지 않습니다.
PC가 이해할 수 있도록 말한 명령을 글자로 바꿉니다.
음성 명령
PC가 할 일을 말하거나 입력하세요. 예: “Portal 2 시작해 줘”. 실행하기 전에 묻습니다.
명령
PC가 무엇을 할까요?
“{0}”을(를) 이해하지 못했습니다.
{0} 명령
""",
    "ar": """
أمر صوتي
قل ما يجب أن يفعله الحاسوب
على سبيل المثال
شغل {0}
أوقف {0}
أوقف كل شيء
شغل وقت اللعب
12 لعبة في وقت واحد
اعرض {0}
كم بقي؟
تحدث
تحدث مرة أخرى
أو اكتبه
ما سُمع
أنا أستمع …
الألعاب في وقت واحد: {0}
عرض {0}
لم أفهم ذلك.
أو هل تقصد
يعمل بالفعل.
لا يعمل الآن.
هذه اللعبة مستبعدة. لن تعمل حتى تسمح بها مجددًا على الحاسوب.
تنفيذ
التنفيذ خلال {0} ث
لا يوجد في هذا الهاتف تعرف على الكلام. يمكنك كتابة الأمر.
لم أسمع شيئًا. حاول مرة أخرى.
لا يُسمح للتطبيق باستخدام الميكروفون أو التعرف على الكلام. يمكنك السماح بهما في إعدادات iPhone أو كتابة الأمر.
زر الميكروفون في النظرة العامة
قبل تنفيذ الأمر
السؤال دائمًا
الانتظار 3 ثوانٍ ثم التنفيذ
السؤال عند الشك فقط
عند فتح الإنجازات يُطرح السؤال دائمًا لأنه لا يمكن التراجع عن ذلك.
الاستماع فور الفتح
اللغة التي تتحدثها
مثل التطبيق
التعرف على الهاتف إن أمكن
عندها يبقى صوتك على الهاتف. قد يكون الفهم أقل قليلًا، ويجب تنزيل اللغة عليه.
من يستمع هو نظام التعرف على الكلام في هاتفك. لا يملك هذا التطبيق وصولًا إلى الميكروفون: يحصل على النص فقط ويرسله إلى حاسوبك.
يحوّل نظام Apple للتعرف على الكلام صوتك إلى نص، على iPhone أو لدى Apple. لا يحتفظ هذا التطبيق بأي تسجيل ويرسل النص فقط إلى حاسوبك.
يستمع التطبيق أثناء قولك أمرًا لحاسوبك. لا يحتفظ بأي تسجيل.
يتحول أمرك المنطوق إلى نص ليفهمه حاسوبك.
أمر صوتي
قل أو اكتب ما يجب أن يفعله الحاسوب، مثل «شغل Portal 2». يسأل قبل التنفيذ.
الأمر
ماذا يجب أن يفعل الحاسوب؟
لم أفهم «{0}».
أمر إلى {0}
""",
    "hi": """
वॉइस कमांड
बोलिए कि पीसी क्या करे
उदाहरण
{0} शुरू करो
{0} बंद करो
सब कुछ बंद करो
खेल का समय शुरू करो
एक साथ 12 गेम
{0} दिखाओ
कितना समय बाकी है?
बोलें
फिर से बोलें
या टाइप करें
सुना गया
मैं सुन रहा हूँ …
एक साथ गेम: {0}
{0} दिखाएँ
यह समझ में नहीं आया।
या आपका मतलब था
पहले से चल रहा है।
अभी नहीं चल रहा है।
यह गेम बाहर रखा गया है। पीसी पर दोबारा अनुमति देने पर ही यह शुरू होगा।
चलाएँ
{0} से. में चलेगा
इस फ़ोन में वाक् पहचान नहीं है। आप कमांड टाइप कर सकते हैं।
कुछ सुनाई नहीं दिया। फिर से कोशिश करें।
ऐप माइक्रोफ़ोन या वाक् पहचान का उपयोग नहीं कर सकता। iPhone की सेटिंग में दोनों की अनुमति दें या कमांड टाइप करें।
अवलोकन में माइक्रोफ़ोन बटन
कमांड चलने से पहले
हमेशा पूछें
3 सेकंड रुकें, फिर चलाएँ
केवल संदेह होने पर पूछें
उपलब्धियाँ अनलॉक करने से पहले हमेशा पूछा जाता है, क्योंकि इसे वापस नहीं लिया जा सकता।
खुलते ही सुनना शुरू करें
आप जो भाषा बोलते हैं
ऐप जैसी
संभव हो तो फ़ोन पर ही पहचानें
तब आपकी आवाज़ फ़ोन पर ही रहती है। समझ थोड़ी कम हो सकती है, और भाषा वहाँ डाउनलोड होनी चाहिए।
आपके फ़ोन की वाक् पहचान सुनती है। इस ऐप की माइक्रोफ़ोन तक पहुँच नहीं है: इसे केवल टेक्स्ट मिलता है, जिसे यह आपके पीसी को भेजता है।
Apple की वाक् पहचान आपकी आवाज़ को iPhone पर या Apple में टेक्स्ट में बदलती है। यह ऐप कोई रिकॉर्डिंग नहीं रखता और आपके पीसी को केवल टेक्स्ट भेजता है।
जब आप अपने पीसी के लिए कमांड बोलते हैं, तब ऐप सुनता है। यह कोई रिकॉर्डिंग नहीं रखता।
आपका बोला हुआ कमांड टेक्स्ट बन जाता है, ताकि आपका पीसी उसे समझ सके।
वॉइस कमांड
बोलें या टाइप करें कि पीसी क्या करे, जैसे “Portal 2 शुरू करो”। चलाने से पहले पूछा जाता है।
कमांड
पीसी क्या करे?
“{0}” समझ में नहीं आया।
{0} के लिए कमांड
""",
    "id": """
Perintah suara
Katakan apa yang harus dilakukan PC
Misalnya
Mulai {0}
Hentikan {0}
Hentikan semuanya
Mulai waktu bermain
12 game sekaligus
Tampilkan {0}
Berapa lama lagi?
Bicara
Bicara lagi
Atau ketik
Terdengar
Aku mendengarkan …
Game sekaligus: {0}
Tampilkan {0}
Aku tidak mengerti itu.
Atau maksudmu
Sudah berjalan.
Sekarang tidak berjalan.
Game ini dikecualikan. Tidak akan dimulai sampai kamu mengizinkannya lagi di PC.
Jalankan
Berjalan dalam {0} dtk
HP ini tidak punya pengenalan suara. Kamu bisa mengetik perintahnya saja.
Aku tidak mendengar apa-apa. Silakan coba lagi.
Aplikasi tidak boleh memakai mikrofon atau pengenalan suara. Keduanya bisa kamu izinkan di pengaturan iPhone, atau ketik perintahnya.
Tombol mikrofon di ringkasan
Sebelum perintah dijalankan
Selalu tanya
Tunggu 3 detik, lalu jalankan
Tanya hanya kalau tidak yakin
Membuka pencapaian selalu bertanya, karena tidak bisa diurungkan.
Langsung mendengarkan saat halaman dibuka
Bahasa yang kamu ucapkan
Seperti aplikasi
Kenali di HP kalau bisa
Dengan begitu suaramu tetap di HP. Mungkin sedikit kurang mengerti, dan bahasanya harus diunduh di sana.
Pengenalan suara HP-mu yang mendengarkan. Aplikasi ini tidak punya akses ke mikrofon: ia hanya mendapat teksnya dan mengirimnya ke PC-mu.
Pengenalan suara Apple mengubah suaramu menjadi teks, di iPhone atau di Apple. Aplikasi ini tidak menyimpan rekaman dan hanya mengirim teksnya ke PC-mu.
Aplikasi mendengarkan saat kamu mengucapkan perintah untuk PC-mu. Tidak ada rekaman yang disimpan.
Perintah yang kamu ucapkan menjadi teks supaya PC-mu bisa mengerti.
Perintah suara
Ucapkan atau ketik apa yang harus dilakukan PC, misalnya “Mulai Portal 2”. Ia bertanya sebelum menjalankannya.
Perintah
Apa yang harus dilakukan PC?
Aku tidak mengerti “{0}”.
Perintah untuk {0}
""",
    "vi": """
Lệnh thoại
Nói PC nên làm gì
Ví dụ
Chạy {0}
Dừng {0}
Dừng tất cả
Chạy thời gian chơi
12 game cùng lúc
Cho xem {0}
Còn bao lâu nữa?
Nói
Nói lại
Hoặc gõ vào
Đã nghe
Tôi đang nghe …
Số game cùng lúc: {0}
Hiện {0}
Tôi không hiểu câu đó.
Hay ý bạn là
Đang chạy rồi.
Hiện không chạy.
Game này bị loại trừ. Nó sẽ không chạy cho đến khi bạn cho phép lại trên PC.
Thực hiện
Chạy sau {0} s
Điện thoại này không có nhận dạng giọng nói. Bạn có thể gõ lệnh thay thế.
Tôi không nghe thấy gì. Vui lòng thử lại.
Ứng dụng không được dùng micrô hoặc nhận dạng giọng nói. Bạn có thể cho phép cả hai trong cài đặt của iPhone, hoặc gõ lệnh.
Nút micrô ở trang tổng quan
Trước khi một lệnh chạy
Luôn hỏi
Chờ 3 giây rồi chạy
Chỉ hỏi khi không chắc
Mở khóa thành tựu thì luôn hỏi, vì không thể hoàn tác.
Nghe ngay khi trang mở ra
Ngôn ngữ bạn nói
Theo ứng dụng
Nhận dạng ngay trên điện thoại nếu được
Khi đó giọng nói của bạn ở lại trên điện thoại. Có thể nó hiểu kém hơn một chút, và ngôn ngữ phải được tải xuống ở đó.
Việc nghe là do phần nhận dạng giọng nói của điện thoại. Ứng dụng này không được dùng micrô: nó chỉ nhận văn bản và gửi tới PC của bạn.
Nhận dạng giọng nói của Apple biến giọng của bạn thành văn bản, trên iPhone hoặc ở Apple. Ứng dụng này không giữ bản ghi âm nào và chỉ gửi văn bản tới PC của bạn.
Ứng dụng nghe trong lúc bạn nói một lệnh cho PC. Nó không giữ bản ghi âm nào.
Lệnh bạn nói được chuyển thành văn bản để PC hiểu được.
Lệnh thoại
Nói hoặc gõ PC nên làm gì, ví dụ “Chạy Portal 2”. Nó hỏi trước khi chạy.
Lệnh
PC nên làm gì?
Tôi không hiểu “{0}”.
Lệnh cho {0}
""",
    "th": """
คำสั่งเสียง
พูดว่าอยากให้พีซีทำอะไร
ตัวอย่างเช่น
เริ่ม {0}
หยุด {0}
หยุดทุกอย่าง
เริ่มเวลาเล่น
12 เกมพร้อมกัน
แสดง {0}
อีกนานไหม
พูด
พูดอีกครั้ง
หรือพิมพ์เอา
ได้ยินว่า
กำลังฟังอยู่ …
เกมพร้อมกัน: {0}
แสดง {0}
ไม่เข้าใจที่พูด
หรือคุณหมายถึง
รันอยู่แล้ว
ตอนนี้ไม่ได้รันอยู่
เกมนี้อยู่ในรายการยกเว้น มันจะไม่เริ่มจนกว่าคุณจะอนุญาตอีกครั้งบนพีซี
ทำเลย
ทำในอีก {0} วิ.
มือถือเครื่องนี้ไม่มีการรู้จำเสียงพูด พิมพ์คำสั่งแทนได้
ไม่ได้ยินอะไรเลย โปรดลองอีกครั้ง
แอปใช้ไมโครโฟนหรือการรู้จำเสียงพูดไม่ได้ อนุญาตทั้งสองอย่างได้ในการตั้งค่าของ iPhone หรือพิมพ์คำสั่ง
ปุ่มไมโครโฟนในภาพรวม
ก่อนที่คำสั่งจะทำงาน
ถามเสมอ
รอ 3 วินาที แล้วทำ
ถามเฉพาะเมื่อไม่แน่ใจ
การปลดล็อกรางวัลความสำเร็จจะถามเสมอ เพราะย้อนกลับไม่ได้
ฟังทันทีเมื่อเปิดหน้านี้
ภาษาที่คุณพูด
เหมือนแอป
รู้จำบนมือถือถ้าทำได้
เสียงของคุณจะอยู่บนมือถือ มันอาจเข้าใจน้อยลงนิดหน่อย และต้องดาวน์โหลดภาษาไว้บนเครื่อง
การรู้จำเสียงพูดของมือถือเป็นคนฟัง แอปนี้ไม่ได้เข้าถึงไมโครโฟน: มันได้แค่ข้อความแล้วส่งไปที่พีซีของคุณ
การรู้จำเสียงพูดของ Apple เปลี่ยนเสียงของคุณเป็นข้อความ บน iPhone หรือที่ Apple แอปนี้ไม่เก็บเสียงที่อัดไว้และส่งแค่ข้อความไปที่พีซีของคุณ
แอปฟังขณะที่คุณพูดคำสั่งให้พีซี มันไม่เก็บเสียงที่อัดไว้
คำสั่งที่คุณพูดจะกลายเป็นข้อความ เพื่อให้พีซีของคุณเข้าใจ
คำสั่งเสียง
พูดหรือพิมพ์ว่าอยากให้พีซีทำอะไร เช่น "เริ่ม Portal 2" มันจะถามก่อนทำ
คำสั่ง
อยากให้พีซีทำอะไร?
ไม่เข้าใจ "{0}"
คำสั่งสำหรับ {0}
""",
    "bn": """
মুখের কমান্ড
পিসি কী করবে তা বলুন
যেমন
{0} চালু করো
{0} থামাও
সব থামাও
খেলার সময় শুরু করো
একসঙ্গে 12টি গেম
{0} দেখাও
আর কতক্ষণ?
বলুন
আবার বলুন
বা লিখুন
শোনা গেছে
শুনছি …
একসঙ্গে গেম: {0}
{0} দেখান
বুঝতে পারিনি।
নাকি আপনি বলতে চেয়েছেন
আগে থেকেই চলছে।
এখন চলছে না।
এই গেমটি বাদ দেওয়া। পিসিতে আবার অনুমতি না দেওয়া পর্যন্ত এটি শুরু হবে না।
করুন
{0} সে. পর চলবে
এই ফোনে কথা চেনার সুবিধা নেই। তার বদলে কমান্ডটি লিখতে পারেন।
কিছু শুনতে পাইনি। আবার চেষ্টা করুন।
অ্যাপের মাইক্রোফোন বা কথা চেনার সুবিধা ব্যবহারের অনুমতি নেই। iPhone-এর সেটিংসে দুটিরই অনুমতি দিতে পারেন, বা কমান্ডটি লিখুন।
ওভারভিউতে মাইক্রোফোনের বোতাম
কমান্ড চলার আগে
সবসময় জিজ্ঞেস করুন
3 সেকেন্ড অপেক্ষা করে চালান
শুধু নিশ্চিত না হলে জিজ্ঞেস করুন
অ্যাচিভমেন্ট আনলকের আগে সবসময় জিজ্ঞেস করে, কারণ তা আর ফেরানো যায় না।
পাতা খুললেই শুনতে শুরু করুন
আপনি যে ভাষায় বলেন
অ্যাপের মতো
সম্ভব হলে ফোনেই চিনুন
তাহলে আপনার কণ্ঠ ফোনেই থাকে। একটু কম বুঝতে পারে, আর ভাষাটি সেখানে ডাউনলোড করা থাকতে হবে।
শোনার কাজটা করে আপনার ফোনের কথা চেনার সুবিধা। এই অ্যাপ মাইক্রোফোন ব্যবহার করতে পারে না: শুধু লেখাটা পায় আর আপনার পিসিতে পাঠায়।
Apple-এর কথা চেনার সুবিধা আপনার কণ্ঠকে লেখায় বদলায়, iPhone-এ বা Apple-এর কাছে। এই অ্যাপ কোনো রেকর্ডিং রাখে না, শুধু লেখাটা আপনার পিসিতে পাঠায়।
আপনি পিসির জন্য কমান্ড বলার সময় অ্যাপ শোনে। কোনো রেকর্ডিং রাখে না।
আপনার মুখের কমান্ড লেখায় বদলায়, যাতে আপনার পিসি তা বুঝতে পারে।
মুখের কমান্ড
পিসি কী করবে তা বলুন বা লিখুন, যেমন "Portal 2 চালু করো"। চালানোর আগে জিজ্ঞেস করে।
কমান্ড
পিসি কী করবে?
"{0}" বুঝতে পারিনি।
{0}-এর জন্য কমান্ড
""",
    "ur": """
صوتی حکم
بولیں کہ PC کیا کرے
مثال کے طور پر
{0} شروع کرو
{0} روکو
سب کچھ روکو
کھیل کا وقت شروع کرو
ایک ساتھ 12 گیمز
{0} دکھاؤ
اور کتنی دیر؟
بولیں
پھر بولیں
یا لکھیں
سنا گیا
سن رہا ہوں …
ایک ساتھ گیمز: {0}
{0} دکھائیں
یہ سمجھ نہیں آیا۔
یا آپ کا مطلب تھا
پہلے سے چل رہا ہے۔
ابھی نہیں چل رہا۔
یہ گیم خارج ہے۔ یہ تب تک شروع نہیں ہو گی جب تک آپ PC پر اسے پھر اجازت نہ دیں۔
کر دیں
{0} s میں چلے گا
اس فون میں آواز کی پہچان نہیں۔ آپ حکم لکھ بھی سکتے ہیں۔
کچھ سنائی نہیں دیا۔ براہِ کرم پھر کوشش کریں۔
ایپ کو مائیکروفون یا آواز کی پہچان کی اجازت نہیں۔ آپ iPhone کی سیٹنگز میں دونوں کی اجازت دے سکتے ہیں، یا حکم لکھ دیں۔
جائزے پر مائیکروفون کا بٹن
حکم چلنے سے پہلے
ہمیشہ پوچھے
3 سیکنڈ رکے، پھر چلائے
صرف شک ہو تو پوچھے
اچیومنٹس ان لاک کرنا ہمیشہ پوچھتا ہے، کیونکہ یہ واپس نہیں ہو سکتا۔
صفحہ کھلتے ہی سننا شروع کرے
آپ کون سی زبان بولتے ہیں
ایپ جیسی
ممکن ہو تو فون پر ہی پہچانے
پھر آپ کی آواز فون پر ہی رہتی ہے۔ ہو سکتا ہے یہ تھوڑا کم سمجھے، اور زبان وہاں ڈاؤن لوڈ کرنی پڑتی ہے۔
سننے کا کام آپ کے فون کی آواز کی پہچان کرتی ہے۔ اس ایپ کو مائیکروفون تک رسائی نہیں: اسے صرف متن ملتا ہے اور وہی آپ کے PC کو بھیجتی ہے۔
Apple کی آواز کی پہچان آپ کی آواز کو متن بناتی ہے، iPhone پر یا Apple کے ہاں۔ یہ ایپ کوئی ریکارڈنگ نہیں رکھتی اور صرف متن آپ کے PC کو بھیجتی ہے۔
جب آپ اپنے PC کے لیے حکم بولتے ہیں تو ایپ سنتی ہے۔ یہ کوئی ریکارڈنگ نہیں رکھتی۔
آپ کا بولا ہوا حکم متن بنتا ہے، تاکہ آپ کا PC اسے سمجھ سکے۔
صوتی حکم
بولیں یا لکھیں کہ PC کیا کرے، مثلاً ”Portal 2 شروع کرو“۔ چلانے سے پہلے یہ پوچھتا ہے۔
حکم
PC کیا کرے؟
”{0}“ سمجھ نہیں آیا۔
{0} کے لیے حکم
""",
    "bar": """
Sprochbefehl
Sog, wos der PC doa soi
Zum Beispui
Start {0}
Stopp {0}
Stopp ois
Start de Spuizeit
12 Spui gleichzeitig
Zoag ma {0}
Wia lang no?
Redn
No amoi redn
Oda eitippn
Ghört
I hör zua …
Spui gleichzeitig: {0}
{0} ozoagn
Des hob i ned vastandn.
Oda host gmoant
Lafft scho.
Lafft grod ned.
Des Spui is ausgschlossn. Es start erst, wennst as am PC wieda erlaubst.
Ausführn
Start in {0} s
Des Handy hod koa Sprocherkennung. Du kannst den Befehl eitippn.
I hob nix ghört. Probier's no amoi.
De App derf des Mikrofon oda de Sprocherkennung ned hernehma. Boads kannst in de iPhone-Einstellunga erlaubn, oda du tippst den Befehl ei.
Mikrofon-Knopf in da Übasicht
Bevor a Befehl lafft
Oiwei frogn
3 Sekundn wartn, dann ausführn
Bloß frogn, wenn's unsicha is
Beim Freischoitn vo Erfolge werd oiwei gfrogt, wei ma des ned rückgängig macha ko.
Beim Aufmacha sofort zuahörn
Sproch, de'st redst
Wia de App
Wenn's geht auf'm Handy dakenna
Dann bleibt dei Stimm auf'm Handy. Es vasteht vielleicht a bissl weniga, und de Sproch muaß dort gladn sei.
Zuahörn duat de Sprocherkennung vo deim Handy. De App hod koan Zuagriff auf des Mikrofon: Sie kriagt bloß den Text und schickt'n an dein PC.
Apples Sprocherkennung macht aus deina Stimm Text, auf'm iPhone oda bei Apple. De App bhoit koa Aufnahm und schickt bloß den Text an dein PC.
De App hört zua, während'st an Befehl fia dein PC sogst. Sie bhoit koa Aufnahm.
Dei gsprochna Befehl werd zu Text, damit'n dei PC vasteht.
Sprochbefehl
Sog oda tipp, wos der PC doa soi, zum Beispui „Start Portal 2“. Vor'm Ausführn werd gfrogt.
Befehl
Wos soi der PC doa?
„{0}“ hob i ned vastandn.
Befehl fia {0}
""",
    "nds": """
Spraakbefehl
Segg, wat de PC doon schall
To’n Bispeel
Start {0}
Stopp {0}
Stopp allens
Start de Speeltied
12 Spelen togliek
Wies mi {0}
Wo lang noch?
Snacken
Nochmal snacken
Oder intippen
Höört
Ik höör to …
Spelen togliek: {0}
{0} wiesen
Dat heff ik nich verstahn.
Oder meenst du
Löppt al.
Löppt jüst nich.
Dit Speel is utslaten. Dat start’t eerst, wenn du dat an’n PC wedder verlöövst.
Maken
Start’t in {0} s
Dit Handy hett keen Spraakerkennen. Du kannst den Befehl intippen.
Ik heff nix höört. Versöök dat nochmal.
De App dröff dat Mikrofon oder dat Spraakerkennen nich bruken. Beides kannst du in de iPhone-Instellungen verlöven, oder du tippst den Befehl in.
Mikrofon-Knoop in de Översicht
Ehrdat en Befehl löppt
Jümmer fragen
3 Sekunnen töven, denn maken
Blots fragen, wenn nich seker
Bi’t Freeschalten vun Achievements warrt jümmer fraagt, denn dat lett sik nich trüchdreihen.
Bi’t Opmaken foorts tohören
Spraak, de du snackst
As de App
Wenn’t geiht, op dat Handy erkennen
Denn blifft dien Stimm op dat Handy. Dat versteiht villicht en beten weniger, un de Spraak mutt dor laadt ween.
Tohören deit dat Spraakerkennen vun dien Handy. Disse App hett keen Togriep op dat Mikrofon: Se kriggt blots den Text un schickt em an dien PC.
Dat Spraakerkennen vun Apple maakt ut dien Stimm Text, op dat iPhone oder bi Apple. Disse App behöllt keen Opnahm un schickt blots den Text an dien PC.
De App höört to, wieldes du en Befehl för dien PC seggst. Se behöllt keen Opnahm.
Dien snackten Befehl warrt to Text, dormit dien PC em versteiht.
Spraakbefehl
Segg oder tipp, wat de PC doon schall, to’n Bispeel „Start Portal 2“. Vör dat Maken warrt fraagt.
Befehl
Wat schall de PC doon?
„{0}“ heff ik nich verstahn.
Befehl för {0}
""",
    "gsw": """
Spraachbefähl
Säg, was de PC mache söll
Zum Biispil
Start {0}
Stopp {0}
Stopp alles
Start d Spielziit
12 Spiel gliichziitig
Zeig mer {0}
Wie lang no?
Rede
Namal rede
Oder iitippe
Ghört
Ich lose zue …
Spiel gliichziitig: {0}
{0} aazeige
Das han ich nöd verstande.
Oder häsch gmeint
Lauft scho.
Lauft grad nöd.
Das Spiel isch usgschlosse. Es startet erscht, wänn du s am PC wider erlaubsch.
Usfüere
Startet i {0} s
Das Handy hät kei Spraacherkännig. Du chasch de Befähl iitippe.
Ich han nüt ghört. Probier s namal.
D App dörf s Mikrofon oder d Spraacherkännig nöd bruuche. Beides chasch i de iPhone-Iistellige erlaube, oder du tippsch de Befähl ii.
Mikrofon-Chnopf i de Übersicht
Bevor en Befähl lauft
Immer fröge
3 Sekunde warte, dänn usfüere
Nume fröge, wänn unsicher
Bim Freischalte vo Erfölg wird immer gfröget, will das laat sich nöd rückgängig mache.
Bim Uftue sofort zuelose
Spraach, wo du redsch
Wie d App
Wänn möglich uf em Handy erkänne
Dänn bliibt dini Stimm uf em Handy. Es verstaat villicht echli weniger, und d Spraach mues det glade sii.
Zuelose tuet d Spraacherkännig vo dim Handy. Die App hät kein Zuegriff uf s Mikrofon: Si überchunnt nume de Text und schickt en a din PC.
D Spraacherkännig vo Apple macht us dinere Stimm Text, uf em iPhone oder bi Apple. Die App bhaltet kei Ufnaam und schickt nume de Text a din PC.
D App lost zue, während du en Befähl für din PC seisch. Si bhaltet kei Ufnaam.
Din gredte Befähl wird zu Text, demit din PC en verstaat.
Spraachbefähl
Säg oder tipp, was de PC mache söll, zum Biispil „Start Portal 2“. Vor em Usfüere wird gfröget.
Befähl
Was söll de PC mache?
„{0}“ han ich nöd verstande.
Befähl für {0}
""",
    "es-419": """
Comando de voz
Di qué debe hacer la PC
Por ejemplo
Inicia {0}
Detén {0}
Detén todo
Inicia el tiempo de juego
12 juegos a la vez
Muéstrame {0}
¿Cuánto falta?
Hablar
Hablar otra vez
O escríbelo
Oí
Te escucho …
Juegos a la vez: {0}
Mostrar {0}
No lo entendí.
O querías decir
Ya está en marcha.
Ahora mismo no está en marcha.
Este juego está excluido. No se iniciará hasta que lo permitas de nuevo en la PC.
Ejecutar
Se ejecuta en {0} s
Este teléfono no tiene reconocimiento de voz. Puedes escribir el comando.
No oí nada. Inténtalo otra vez.
La app no puede usar el micrófono o el reconocimiento de voz. Puedes permitir ambos en los ajustes del iPhone o escribir el comando.
Botón de micrófono en el resumen
Antes de ejecutar un comando
Preguntar siempre
Esperar 3 segundos y ejecutar
Preguntar solo si hay dudas
Al desbloquear logros siempre se pregunta, porque no se puede deshacer.
Escuchar nada más abrir
Idioma que hablas
Como la app
Reconocer en el teléfono si es posible
Así tu voz se queda en el teléfono. Puede que entienda un poco menos, y el idioma tiene que estar descargado.
Quien escucha es el reconocimiento de voz de tu teléfono. Esta app no tiene acceso al micrófono: solo recibe el texto y lo envía a tu PC.
El reconocimiento de voz de Apple convierte tu voz en texto, en el iPhone o en Apple. Esta app no guarda ninguna grabación y solo envía el texto a tu PC.
La app escucha mientras dices un comando para tu PC. No guarda ninguna grabación.
Tu comando hablado se convierte en texto para que tu PC lo entienda.
Comando de voz
Di o escribe qué debe hacer la PC, por ejemplo “Inicia Portal 2”. Pregunta antes de ejecutarlo.
Comando
¿Qué debe hacer la PC?
No entendí “{0}”.
Comando para {0}
""",
    "pt-PT": """
Comando de voz
Diga o que o PC deve fazer
Por exemplo
Inicie {0}
Pare {0}
Pare tudo
Inicie o tempo de jogo
12 jogos ao mesmo tempo
Mostre {0}
Quanto falta?
Falar
Falar de novo
Ou escreva
Ouvi
Estou a ouvir …
Jogos ao mesmo tempo: {0}
Mostrar {0}
Não percebi.
Ou quis dizer
Já está a correr.
Não está a correr agora.
Este jogo está excluído. Só inicia quando permitir de novo no PC.
Executar
Executa em {0} s
Este telemóvel não tem reconhecimento de voz. Pode escrever o comando.
Não ouvi nada. Tente de novo.
A app não pode usar o microfone ou o reconhecimento de voz. Pode permitir os dois nos ajustes do iPhone ou escrever o comando.
Botão de microfone na visão geral
Antes de executar um comando
Sempre perguntar
Esperar 3 segundos e executar
Perguntar só em caso de dúvida
Ao desbloquear proezas, sempre pergunta, porque não dá para desfazer.
Ouvir assim que abrir
Idioma que fala
Como a app
Reconhecer no telemóvel se possível
Assim a sua voz fica no telemóvel. Ele pode entender um pouco menos, e o idioma precisa de estar transferido nele.
Quem ouve é o reconhecimento de voz do seu telemóvel. Esta app não tem acesso ao microfone: recebe só o texto e o envia ao seu PC.
O reconhecimento de voz da Apple transforma a sua voz em texto, no iPhone ou na Apple. Esta app não guarda gravação e envia só o texto ao seu PC.
A app ouve enquanto diz um comando para o seu PC. Não guarda gravação.
O seu comando falado é convertido em texto para que o seu PC o entenda.
Comando de voz
Diga ou escreva o que o PC deve fazer, por exemplo “Inicie Portal 2”. Ele pergunta antes de executar.
Comando
O que o PC deve fazer?
Não percebi “{0}”.
Comando para {0}
""",
    "ms": """
Arahan suara
Katakan apa yang perlu dilakukan PC
Contohnya
Mula {0}
Hentikan {0}
Hentikan semuanya
Mula masa bermain
12 permainan sekali gus
Paparkan {0}
Berapa lama lagi?
Cakap
Cakap lagi
Atau taip
Terdengar
Saya mendengarkan …
Permainan sekali gus: {0}
Paparkan {0}
Saya tidak faham itu.
Atau maksud anda
Sudah berjalan.
Sekarang tidak berjalan.
Permainan ini dikecualikan. Tidak akan dimulakan hingga anda membenarkannya lagi di PC.
Jalankan
Berjalan dalam {0} saat
Telefon ini tidak mempunyai pengenalan suara. Anda boleh menaip arahannya sahaja.
Saya tidak mendengar apa-apa. Sila cuba lagi.
Aplikasi tidak boleh menggunakan mikrofon atau pengenalan suara. Kedua-duanya boleh anda benarkan dalam tetapan iPhone, atau taip arahannya.
Butang mikrofon di ringkasan
Sebelum arahan dijalankan
Selalu tanya
Tunggu 3 saat, kemudian jalankan
Tanya hanya jika tidak yakin
Membuka pencapaian selalu bertanya, kerana tidak dapat dibuat asal.
Terus mendengarkan semasa halaman dibuka
Bahasa yang anda ucapkan
Seperti aplikasi
Kenali di telefon jika boleh
Dengan begitu suara anda tetap di telefon. Mungkin sedikit kurang faham, dan bahasanya perlu dimuat turun di sana.
Pengenalan suara telefon anda yang mendengarkan. Aplikasi ini tidak mempunyai akses ke mikrofon: ia hanya mendapat teksnya dan menghantarnya ke PC anda.
Pengenalan suara Apple mengubah suara anda menjadi teks, di iPhone atau di Apple. Aplikasi ini tidak menyimpan rakaman dan hanya menghantar teksnya ke PC anda.
Aplikasi mendengarkan apabila anda mengucapkan arahan untuk PC anda. Tiada rakaman yang disimpan.
Arahan yang anda ucapkan menjadi teks supaya PC anda boleh faham.
Arahan suara
Ucapkan atau taip apa yang perlu dilakukan PC, contohnya “Mula Portal 2”. Ia bertanya sebelum menjalankannya.
Arahan
Apa yang perlu dilakukan PC?
Saya tidak faham “{0}”.
Arahan untuk {0}
""",
    "cs": """
Hlasový příkaz
Řekněte, co má PC udělat
Například
Spusť {0}
Zastav {0}
Zastav všechno
Spusť herní dobu
12 her najednou
Ukaž {0}
Jak dlouho ještě?
Mluvit
Mluvit znovu
Nebo to napište
Zachyceno
Poslouchám …
Her současně: {0}
Zobrazit {0}
Tomu jsem nerozuměl.
Nebo jste mysleli
Už běží.
Teď neběží.
Tato hra je vyloučená. Nespustí se, dokud ji na PC zase nepovolíte.
Provést
Provede se za {0} s
Tento telefon nemá rozpoznávání řeči. Příkaz můžete místo toho napsat.
Nic jsem neslyšel. Zkuste to prosím znovu.
Aplikace nesmí používat mikrofon nebo rozpoznávání řeči. Obojí můžete povolit v nastavení iPhonu, nebo příkaz napište.
Tlačítko mikrofonu na přehledu
Než se příkaz provede
Vždy se zeptat
Počkat 3 sekundy, pak provést
Ptát se jen při nejistotě
Odemykání achievementů se ptá vždy, protože ho nelze vrátit.
Začít poslouchat hned po otevření stránky
Jazyk, kterým mluvíte
Jako aplikace
Rozpoznávat pokud možno v telefonu
Váš hlas pak zůstane v telefonu. Může rozumět o něco méně a jazyk je potřeba do telefonu stáhnout.
Poslouchá rozpoznávání řeči vašeho telefonu. Tato aplikace nemá přístup k mikrofonu: dostane jen text a pošle ho vašemu PC.
Rozpoznávání řeči od Applu převede váš hlas na text, na iPhonu nebo u Applu. Tato aplikace si nenechává nahrávku a vašemu PC posílá jen text.
Aplikace poslouchá, když říkáte příkaz pro své PC. Nahrávku si nenechává.
Váš vyslovený příkaz se převede na text, aby mu PC rozumělo.
Hlasový příkaz
Řekněte nebo napište, co má PC udělat, například „Spusť Portal 2“. Než se to provede, zeptá se.
Příkaz
Co má PC udělat?
Nerozuměl jsem „{0}“.
Příkaz pro {0}
""",
    "hu": """
Hangparancs
Mondd meg, mit csináljon a PC
Például
Indítsd el: {0}
{0} leállítása
Állíts le mindent
Indítsd el a játékidőt
12 játék egyszerre
Mutasd: {0}
Mennyi van még hátra?
Beszéd
Beszéd újra
Vagy írd be
Ezt hallottam
Hallgatlak …
Játékok egyszerre: {0}
{0} megjelenítése
Ezt nem értettem.
Vagy erre gondoltál
Már fut.
Most nem fut.
Ez a játék ki van zárva. Addig nem indul el, amíg a PC-n újra nem engedélyezed.
Mehet
Indul {0} mp múlva
Ezen a telefonon nincs beszédfelismerés. A parancsot inkább beírhatod.
Semmit sem hallottam. Próbáld újra.
Az alkalmazás nem használhatja a mikrofont vagy a beszédfelismerést. Mindkettőt engedélyezheted az iPhone beállításaiban, vagy beírhatod a parancsot.
Mikrofon gomb az áttekintésen
Mielőtt egy parancs lefut
Mindig kérdezzen
Várjon 3 másodpercet, aztán futtassa
Csak akkor kérdezzen, ha bizonytalan
A teljesítmények feloldása előtt mindig kérdez, mert nem vonható vissza.
Azonnal figyeljen, amikor az oldal megnyílik
A nyelv, amelyen beszélsz
Mint az alkalmazásé
Ha lehet, a telefonon ismerje fel
Ekkor a hangod a telefonon marad. Lehet, hogy kicsit kevesebbet ért, és a nyelvet ott le kell tölteni.
A hallgatást a telefonod beszédfelismerője végzi. Ez az alkalmazás nem fér hozzá a mikrofonhoz: csak a szöveget kapja meg, és elküldi a PC-dnek.
Az Apple beszédfelismerője alakítja szöveggé a hangodat, az iPhone-on vagy az Apple-nél. Ez az alkalmazás nem őriz meg felvételt, és csak a szöveget küldi el a PC-dnek.
Az alkalmazás akkor figyel, amikor parancsot mondasz a PC-dnek. Felvételt nem őriz meg.
A kimondott parancsodból szöveg lesz, hogy a PC-d megértse.
Hangparancs
Mondd vagy írd be, mit csináljon a PC, például: „Indítsd el: Portal 2”. Futtatás előtt megkérdez.
Parancs
Mit csináljon a PC?
Nem értettem: „{0}”.
Parancs ehhez: {0}
""",
    "ro": """
Comandă vocală
Spune ce să facă PC-ul
De exemplu
Pornește {0}
Oprește {0}
Oprește totul
Pornește timpul de joc
12 jocuri deodată
Arată {0}
Cât mai durează?
Vorbește
Vorbește din nou
Sau scrie
Am auzit
Ascult …
Jocuri deodată: {0}
Arată {0}
Nu am înțeles asta.
Sau ai vrut să spui
Rulează deja.
Nu rulează acum.
Acest joc este exclus. Nu pornește până nu îl permiți din nou pe PC.
Fă-o
Se execută peste {0} s
Acest telefon nu are recunoaștere vocală. Poți scrie comanda în schimb.
Nu am auzit nimic. Încearcă din nou.
Aplicația nu are voie să folosească microfonul sau recunoașterea vocală. Le poți permite pe ambele în configurările iPhone-ului sau poți scrie comanda.
Buton de microfon pe prezentarea generală
Înainte de executarea unei comenzi
Întreabă mereu
Așteaptă 3 secunde, apoi execută
Întreabă doar când nu este sigur
La deblocarea realizărilor se întreabă mereu, pentru că nu se poate anula.
Ascultă imediat ce se deschide pagina
Limba în care vorbești
Ca aplicația
Recunoaște pe telefon dacă se poate
Atunci vocea ta rămâne pe telefon. Poate înțelege ceva mai puțin, iar limba trebuie descărcată acolo.
De ascultat se ocupă recunoașterea vocală a telefonului tău. Această aplicație nu are acces la microfon: primește doar textul și îl trimite la PC.
Recunoașterea vocală de la Apple îți transformă vocea în text, pe iPhone sau la Apple. Această aplicație nu păstrează nicio înregistrare și trimite doar textul la PC.
Aplicația ascultă cât timp spui o comandă pentru PC. Nu păstrează nicio înregistrare.
Comanda ta vorbită devine text, ca PC-ul să o poată înțelege.
Comandă vocală
Spune sau scrie ce să facă PC-ul, de exemplu „Pornește Portal 2”. Întreabă înainte de a executa.
Comandă
Ce să facă PC-ul?
Nu am înțeles „{0}”.
Comandă pentru {0}
""",
    "sv": """
Röstkommando
Säg vad datorn ska göra
Till exempel
Starta {0}
Stoppa {0}
Stoppa allt
Starta speltiden
12 spel samtidigt
Visa {0}
Hur länge till?
Tala
Tala igen
Eller skriv det
Hört
Jag lyssnar …
Spel samtidigt: {0}
Visa {0}
Jag förstod inte det.
Eller menade du
Körs redan.
Körs inte just nu.
Det här spelet är undantaget. Det startar inte förrän du tillåter det igen på datorn.
Gör det
Körs om {0} s
Den här telefonen har ingen taligenkänning. Du kan skriva kommandot i stället.
Jag hörde inget. Försök igen.
Appen får inte använda mikrofonen eller taligenkänningen. Du kan tillåta båda i iPhonens inställningar, eller skriva kommandot.
Mikrofonknapp på översikten
Innan ett kommando körs
Fråga alltid
Vänta 3 sekunder, kör sedan
Fråga bara vid osäkerhet
Upplåsning av prestationer frågar alltid, eftersom det inte går att ångra.
Lyssna direkt när sidan öppnas
Språk du talar
Som appen
Känn igen på telefonen om det går
Då stannar din röst på telefonen. Den förstår kanske lite mindre, och språket måste hämtas dit.
Telefonens taligenkänning sköter lyssnandet. Den här appen har ingen åtkomst till mikrofonen: den får bara texten och skickar den till din dator.
Apples taligenkänning gör om din röst till text, på iPhonen eller hos Apple. Den här appen sparar ingen inspelning och skickar bara texten till din dator.
Appen lyssnar medan du säger ett kommando till din dator. Den sparar ingen inspelning.
Ditt talade kommando blir text, så att din dator kan förstå det.
Röstkommando
Säg eller skriv vad datorn ska göra, till exempel ”Starta Portal 2”. Den frågar innan det körs.
Kommando
Vad ska datorn göra?
Jag förstod inte ”{0}”.
Kommando till {0}
""",
    "el": """
Φωνητική εντολή
Πείτε τι να κάνει ο υπολογιστής
Για παράδειγμα
Ξεκίνα {0}
Σταμάτα {0}
Σταμάτα τα όλα
Ξεκίνα τον χρόνο παιχνιδιού
12 παιχνίδια ταυτόχρονα
Δείξε {0}
Πόση ώρα ακόμη;
Ομιλία
Νέα ομιλία
Ή πληκτρολογήστε το
Ακούστηκε
Ακούω …
Παιχνίδια ταυτόχρονα: {0}
Εμφάνιση: {0}
Δεν το κατάλαβα αυτό.
Ή εννοούσατε
Τρέχει ήδη.
Δεν τρέχει αυτή τη στιγμή.
Αυτό το παιχνίδι είναι εξαιρεμένο. Δεν θα ξεκινήσει μέχρι να το επιτρέψετε ξανά στον υπολογιστή.
Εκτέλεση
Εκτελείται σε {0} δευτ.
Αυτό το κινητό δεν έχει αναγνώριση ομιλίας. Μπορείτε να πληκτρολογήσετε την εντολή.
Δεν άκουσα τίποτα. Δοκιμάστε ξανά.
Η εφαρμογή δεν επιτρέπεται να χρησιμοποιήσει το μικρόφωνο ή την αναγνώριση ομιλίας. Μπορείτε να επιτρέψετε και τα δύο στις ρυθμίσεις του iPhone, ή να πληκτρολογήσετε την εντολή.
Κουμπί μικροφώνου στην επισκόπηση
Πριν εκτελεστεί μια εντολή
Πάντα ερώτηση
Αναμονή 3 δευτερόλεπτα, μετά εκτέλεση
Ερώτηση μόνο σε αβεβαιότητα
Το ξεκλείδωμα επιτευγμάτων ρωτά πάντα, επειδή δεν αναιρείται.
Ακρόαση αμέσως μόλις ανοίξει η σελίδα
Γλώσσα που μιλάτε
Όπως η εφαρμογή
Αναγνώριση στο κινητό αν γίνεται
Τότε η φωνή σας μένει στο κινητό. Ίσως καταλαβαίνει λίγο λιγότερα, και η γλώσσα πρέπει να έχει ληφθεί εκεί.
Την ακρόαση την κάνει η αναγνώριση ομιλίας του κινητού σας. Αυτή η εφαρμογή δεν έχει πρόσβαση στο μικρόφωνο: παίρνει μόνο το κείμενο και το στέλνει στον υπολογιστή σας.
Η αναγνώριση ομιλίας της Apple μετατρέπει τη φωνή σας σε κείμενο, στο iPhone ή στην Apple. Αυτή η εφαρμογή δεν κρατά ηχογράφηση και στέλνει μόνο το κείμενο στον υπολογιστή σας.
Η εφαρμογή ακούει όσο λέτε μια εντολή για τον υπολογιστή σας. Δεν κρατά ηχογράφηση.
Η προφορική εντολή σας γίνεται κείμενο, ώστε να την καταλάβει ο υπολογιστής σας.
Φωνητική εντολή
Πείτε ή πληκτρολογήστε τι να κάνει ο υπολογιστής, για παράδειγμα «Ξεκίνα Portal 2». Ρωτά πριν από την εκτέλεση.
Εντολή
Τι να κάνει ο υπολογιστής;
Δεν κατάλαβα το «{0}».
Εντολή για {0}
""",
    "bg": """
Гласова команда
Кажете какво да направи компютърът
Например
Пусни {0}
Спри {0}
Спри всичко
Пусни игровото време
12 игри едновременно
Покажи {0}
Още колко остава?
Говорене
Ново говорене
Или го напишете
Чуто
Слушам …
Игри едновременно: {0}
Показване на {0}
Не разбрах това.
Или имахте предвид
Вече работи.
В момента не работи.
Тази игра е изключена. Няма да тръгне, докато не я позволите отново на компютъра.
Изпълняване
Изпълнява се след {0} с
Този телефон няма разпознаване на говор. Вместо това можете да напишете командата.
Не чух нищо. Моля, опитайте отново.
Приложението няма достъп до микрофона или до разпознаването на говор. Можете да разрешите и двете в настройките на iPhone или да напишете командата.
Бутон с микрофон на прегледа
Преди да се изпълни команда
Винаги питане
Изчакване 3 секунди, после изпълнение
Питане само при несигурност
Отключването на постижения винаги пита, защото не може да се отмени.
Слушане веднага щом страницата се отвори
Език, на който говорите
Като на приложението
Разпознаване на телефона, ако е възможно
Тогава гласът Ви остава на телефона. Може да разбира малко по-зле, а езикът трябва да се изтегли там.
Слуша разпознаването на говор на телефона Ви. Това приложение няма достъп до микрофона: получава само текста и го изпраща до компютъра Ви.
Разпознаването на говор на Apple превръща гласа Ви в текст, на iPhone или при Apple. Това приложение не пази запис и изпраща само текста до компютъра Ви.
Приложението слуша, докато казвате команда за компютъра си. То не пази запис.
Изговорената Ви команда става текст, за да може компютърът Ви да я разбере.
Гласова команда
Кажете или напишете какво да направи компютърът, например „Пусни Portal 2“. Преди изпълнението се пита.
Команда
Какво да направи компютърът?
Не разбрах „{0}“.
Команда за {0}
""",
    "da": """
Stemmekommando
Sig, hvad pc'en skal gøre
For eksempel
Start {0}
Stop {0}
Stop alt
Start spilletid
12 spil på samme tid
Vis {0}
Hvor længe endnu?
Tal
Tal igen
Eller skriv det
Hørt
Jeg lytter …
Spil på samme tid: {0}
Vis {0}
Det forstod jeg ikke.
Eller mente du
Kører allerede.
Kører ikke lige nu.
Dette spil er udelukket. Det starter ikke, før du tillader det igen på pc'en.
Udfør
Køres om {0} s
Denne telefon har ingen talegenkendelse. Du kan skrive kommandoen i stedet.
Jeg hørte intet. Prøv igen.
Appen må ikke bruge mikrofonen eller talegenkendelsen. Du kan tillade begge i iPhonens indstillinger eller skrive kommandoen.
Mikrofonknap på oversigten
Før en kommando køres
Spørg altid
Vent 3 sekunder, kør så
Spørg kun i tvivlstilfælde
Ved oplåsning af præstationer spørges der altid, fordi det ikke kan fortrydes.
Lyt med det samme, når siden åbnes
Det sprog, du taler
Som appen
Genkend på telefonen, hvis det er muligt
Så bliver din stemme på telefonen. Den forstår måske lidt mindre, og sproget skal hentes dér.
Det er din telefons talegenkendelse, der lytter. Denne app har ingen adgang til mikrofonen: Den får kun teksten og sender den til din pc.
Apples talegenkendelse gør din stemme til tekst, på iPhonen eller hos Apple. Denne app gemmer ingen optagelse og sender kun teksten til din pc.
Appen lytter, mens du siger en kommando til din pc. Den gemmer ingen optagelse.
Din talte kommando bliver til tekst, så din pc kan forstå den.
Stemmekommando
Sig eller skriv, hvad pc'en skal gøre, for eksempel »Start Portal 2«. Der spørges, før det køres.
Kommando
Hvad skal pc'en gøre?
Jeg forstod ikke »{0}«.
Kommando til {0}
""",
    "fi": """
Äänikomento
Sano, mitä tietokoneen pitäisi tehdä
Esimerkiksi
Käynnistä {0}
Pysäytä {0}
Pysäytä kaikki
Käynnistä peliaika
12 peliä yhtä aikaa
Näytä {0}
Kauanko vielä?
Puhu
Puhu uudelleen
Tai kirjoita se
Kuultu
Kuuntelen …
Pelejä yhtä aikaa: {0}
Näytä {0}
En ymmärtänyt tuota.
Vai tarkoititko
On jo käynnissä.
Ei ole juuri nyt käynnissä.
Tämä peli on poissuljettu. Se ei käynnisty, ennen kuin sallit sen taas tietokoneella.
Tee se
Suoritetaan {0} s:n kuluttua
Tässä puhelimessa ei ole puheentunnistusta. Voit kirjoittaa komennon sen sijaan.
En kuullut mitään. Yritä uudelleen.
Sovellus ei saa käyttää mikrofonia tai puheentunnistusta. Voit sallia molemmat iPhonen asetuksissa tai kirjoittaa komennon.
Mikrofonipainike yleiskatsauksessa
Ennen kuin komento suoritetaan
Kysy aina
Odota 3 sekuntia, sitten suorita
Kysy vain, kun on epävarmaa
Saavutusten avaaminen kysyy aina, koska sitä ei voi perua.
Kuuntele heti, kun sivu aukeaa
Kieli, jota puhut
Kuten sovellus
Tunnista puhelimessa, jos mahdollista
Silloin äänesi pysyy puhelimessa. Se voi ymmärtää hieman vähemmän, ja kieli on ladattava sinne.
Kuuntelemisen hoitaa puhelimesi puheentunnistus. Tällä sovelluksella ei ole pääsyä mikrofoniin: se saa vain tekstin ja lähettää sen tietokoneellesi.
Applen puheentunnistus muuttaa äänesi tekstiksi, iPhonessa tai Applella. Tämä sovellus ei säilytä äänitettä ja lähettää tietokoneellesi vain tekstin.
Sovellus kuuntelee, kun sanot komennon tietokoneellesi. Se ei säilytä äänitettä.
Puhuttu komentosi muutetaan tekstiksi, jotta tietokoneesi voi ymmärtää sen.
Äänikomento
Sano tai kirjoita, mitä tietokoneen pitäisi tehdä, esimerkiksi ”Käynnistä Portal 2”. Se kysyy ennen suorittamista.
Komento
Mitä tietokoneen pitäisi tehdä?
En ymmärtänyt: ”{0}”.
Komento sovellukselle {0}
""",
    "nb": """
Talekommando
Si hva PC-en skal gjøre
For eksempel
Start {0}
Stopp {0}
Stopp alt
Start spilletid
12 spill samtidig
Vis {0}
Hvor lenge igjen?
Snakk
Snakk igjen
Eller skriv det
Hørt
Jeg lytter …
Spill samtidig: {0}
Vis {0}
Det forstod jeg ikke.
Eller mente du
Kjører allerede.
Kjører ikke akkurat nå.
Dette spillet er utelukket. Det starter ikke før du tillater det igjen på PC-en.
Gjør det
Kjøres om {0} s
Denne telefonen har ikke talegjenkjenning. Du kan skrive kommandoen i stedet.
Jeg hørte ingenting. Prøv igjen.
Appen får ikke bruke mikrofonen eller talegjenkjenningen. Du kan tillate begge i innstillingene på iPhonen, eller skrive kommandoen.
Mikrofonknapp på oversikten
Før en kommando kjøres
Spør alltid
Vent 3 sekunder, kjør så
Spør bare ved tvil
Opplåsing av prestasjoner spør alltid, fordi det ikke kan angres.
Lytt med en gang når siden åpnes
Språket du snakker
Som appen
Gjenkjenn på telefonen hvis mulig
Da blir stemmen din på telefonen. Den forstår kanskje litt mindre, og språket må lastes ned der.
Talegjenkjenningen på telefonen din er den som lytter. Denne appen har ikke tilgang til mikrofonen: den får bare teksten og sender den til PC-en din.
Apples talegjenkjenning gjør stemmen din om til tekst, på iPhonen eller hos Apple. Denne appen tar ikke vare på noe opptak og sender bare teksten til PC-en din.
Appen lytter mens du sier en kommando til PC-en din. Den tar ikke vare på noe opptak.
Den talte kommandoen din blir til tekst, så PC-en din kan forstå den.
Talekommando
Si eller skriv hva PC-en skal gjøre, for eksempel «Start Portal 2». Den spør før kommandoen kjøres.
Kommando
Hva skal PC-en gjøre?
Jeg forstod ikke «{0}».
Kommando til {0}
""",
    "hr": """
Glasovna naredba
Reci što računalo treba učiniti
Na primjer
Pokreni {0}
Zaustavi {0}
Zaustavi sve
Pokreni vrijeme igranja
12 igara istodobno
Prikaži {0}
Koliko još?
Govori
Govori ponovno
Ili upiši
Čulo se
Slušam …
Igara istodobno: {0}
Prikaži {0}
To nije bilo razumljivo.
Ili misliš na
Već radi.
Trenutačno ne radi.
Ova je igra izuzeta. Neće se pokrenuti dok je opet ne dopustiš na računalu.
Izvrši
Kreće za {0} s
Ovaj telefon nema prepoznavanje govora. Umjesto toga naredbu možeš upisati.
Ništa se nije čulo. Pokušaj ponovno.
Aplikacija ne smije koristiti mikrofon ili prepoznavanje govora. Oboje možeš dopustiti u postavkama iPhonea ili upisati naredbu.
Gumb mikrofona na pregledu
Prije nego što se naredba izvrši
Uvijek pitaj
Čekaj 3 sekunde, zatim izvrši
Pitaj samo kad nije sigurno
Otključavanje postignuća uvijek pita jer se ne može poništiti.
Slušaj odmah kad se stranica otvori
Jezik kojim govoriš
Kao aplikacija
Ako je moguće, prepoznaj na telefonu
Tada tvoj glas ostaje na telefonu. Možda razumije malo manje, a jezik ondje mora biti preuzet.
Sluša prepoznavanje govora tvojeg telefona. Ova aplikacija nema pristup mikrofonu: dobiva samo tekst i šalje ga tvojem računalu.
Appleovo prepoznavanje govora pretvara tvoj glas u tekst, na iPhoneu ili kod Applea. Ova aplikacija ne čuva nikakvu snimku i tvojem računalu šalje samo tekst.
Aplikacija sluša dok izgovaraš naredbu za svoje računalo. Ne čuva nikakvu snimku.
Tvoja izgovorena naredba postaje tekst da bi je računalo moglo razumjeti.
Glasovna naredba
Reci ili upiši što računalo treba učiniti, na primjer „Pokreni Portal 2”. Prije izvršenja pita.
Naredba
Što računalo treba učiniti?
„{0}” nije bilo razumljivo.
Naredba za {0}
""",
    "sk": """
Hlasový príkaz
Povedzte, čo má PC urobiť
Napríklad
Spusti {0}
Zastav {0}
Zastav všetko
Spusti herný čas
12 hier naraz
Ukáž {0}
Ako dlho ešte?
Hovoriť
Hovoriť znova
Alebo to napíšte
Zachytené
Počúvam …
Hier naraz: {0}
Ukázať {0}
Tomuto nerozumiem.
Alebo ste mysleli
Už beží.
Práve nebeží.
Táto hra je vylúčená. Nespustí sa, kým ju na PC znova nepovolíte.
Vykonať
Spustí sa o {0} s
Tento telefón nemá rozpoznávanie reči. Príkaz však môžete napísať.
Nič nebolo počuť. Skúste to, prosím, znova.
Aplikácia nesmie používať mikrofón alebo rozpoznávanie reči. Oboje môžete povoliť v nastaveniach iPhonu, alebo príkaz napíšte.
Tlačidlo mikrofónu v prehľade
Skôr než sa príkaz vykoná
Vždy sa opýtať
Počkať 3 sekundy, potom vykonať
Opýtať sa len pri neistote
Odomykanie achievementov sa vždy opýta, lebo sa nedá vrátiť.
Počúvať hneď pri otvorení stránky
Jazyk, ktorým hovoríte
Ako aplikácia
Ak sa dá, rozpoznávať v telefóne
Váš hlas potom zostane v telefóne. Môže rozumieť o niečo horšie a jazyk tam treba stiahnuť.
Počúva rozpoznávanie reči vášho telefónu. Táto aplikácia nemá prístup k mikrofónu: dostane len text a pošle ho vášmu PC.
Rozpoznávanie reči od Apple mení váš hlas na text, v iPhone alebo u Apple. Táto aplikácia si neukladá žiadnu nahrávku a vášmu PC posiela len text.
Aplikácia počúva, kým hovoríte príkaz pre svoje PC. Žiadnu nahrávku si neukladá.
Váš vyslovený príkaz sa zmení na text, aby mu vaše PC rozumelo.
Hlasový príkaz
Povedzte alebo napíšte, čo má PC urobiť, napríklad „Spusti Portal 2“. Pred vykonaním sa opýta.
Príkaz
Čo má PC urobiť?
„{0}“ nerozumiem.
Príkaz pre {0}
""",
    "lt": """
Balso komanda
Pasakykite, ką turi daryti kompiuteris
Pavyzdžiui
Paleisk {0}
Sustabdyk {0}
Sustabdyk viską
Paleisk žaidimo laiką
12 žaidimų vienu metu
Parodyk {0}
Kiek dar liko?
Kalbėti
Kalbėti dar kartą
Arba įrašykite
Išgirsta
Klausausi …
Žaidimų vienu metu: {0}
Parodyti: {0}
Šito nesupratau.
O gal turėjote omenyje
Jau veikia.
Dabar neveikia.
Šis žaidimas yra išimčių sąraše. Jis nepasileis, kol kompiuteryje vėl jo neleisite.
Vykdyti
Vykdoma po {0} s
Šiame telefone nėra kalbos atpažinimo. Komandą galite įrašyti.
Nieko neišgirdau. Bandykite dar kartą.
Programėlei neleidžiama naudoti mikrofono arba kalbos atpažinimo. Abu galite leisti iPhone nustatymuose arba įrašykite komandą.
Mikrofono mygtukas apžvalgoje
Prieš vykdant komandą
Visada klausti
Palaukti 3 sekundes, tada vykdyti
Klausti tik abejojant
Atrakinant pasiekimus klausiama visada, nes to anuliuoti negalima.
Atidarius puslapį iškart klausytis
Kalba, kuria kalbate
Kaip programėlės
Jei įmanoma, atpažinti telefone
Tada jūsų balsas lieka telefone. Jis gali suprasti kiek mažiau, o kalbą ten reikia parsisiųsti.
Klausosi jūsų telefono kalbos atpažinimas. Ši programėlė neturi prieigos prie mikrofono: ji gauna tik tekstą ir siunčia jį į jūsų kompiuterį.
Apple kalbos atpažinimas jūsų balsą paverčia tekstu iPhone arba Apple serveriuose. Ši programėlė įrašo nesaugo ir į kompiuterį siunčia tik tekstą.
Programėlė klausosi, kol sakote komandą kompiuteriui. Įrašo ji nesaugo.
Jūsų ištarta komanda paverčiama tekstu, kad kompiuteris ją suprastų.
Balso komanda
Pasakykite arba įrašykite, ką turi daryti kompiuteris, pavyzdžiui, „Paleisk Portal 2“. Prieš vykdant paklausiama.
Komanda
Ką turi daryti kompiuteris?
Nesupratau „{0}“.
Komanda kompiuteriui {0}
""",
    "sl": """
Glasovni ukaz
Povejte, kaj naj naredi računalnik
Na primer
Zaženi {0}
Ustavi {0}
Ustavi vse
Zaženi čas igranja
12 iger hkrati
Pokaži {0}
Koliko časa še?
Govori
Govori znova
Ali vtipkajte
Slišano
Poslušam …
Iger hkrati: {0}
Pokaži {0}
Tega nisem razumel.
Ali ste mislili
Že teče.
Trenutno ne teče.
Ta igra je izključena. Ne zažene se, dokler je na računalniku spet ne dovolite.
Izvedi
Začne se čez {0} s
Ta telefon nima prepoznavanja govora. Ukaz lahko namesto tega vtipkate.
Nič ni bilo slišati. Poskusite znova.
Aplikacija ne sme uporabljati mikrofona ali prepoznavanja govora. Oboje lahko dovolite v nastavitvah iPhona ali pa ukaz vtipkate.
Gumb za mikrofon na pregledu
Preden se ukaz izvede
Vedno vprašaj
Počakaj 3 sekunde, nato izvedi
Vprašaj samo, ko ni gotovo
Odklepanje dosežkov vedno vpraša, ker ga ni mogoče razveljaviti.
Poslušaj takoj, ko se stran odpre
Jezik, ki ga govorite
Kot aplikacija
Če je mogoče, prepoznavaj na telefonu
Takrat vaš glas ostane na telefonu. Morda razume malo manj, jezik pa je treba tja prenesti.
Posluša prepoznavanje govora vašega telefona. Ta aplikacija nima dostopa do mikrofona: dobi samo besedilo in ga pošlje vašemu računalniku.
Applovo prepoznavanje govora vaš glas spremeni v besedilo, na iPhonu ali pri Applu. Ta aplikacija ne shrani posnetka in računalniku pošlje samo besedilo.
Aplikacija posluša, medtem ko izgovarjate ukaz za svoj računalnik. Posnetka ne shrani.
Vaš izgovorjeni ukaz postane besedilo, da ga računalnik lahko razume.
Glasovni ukaz
Povejte ali vtipkajte, kaj naj naredi računalnik, na primer »Zaženi Portal 2«. Pred izvedbo vpraša.
Ukaz
Kaj naj naredi računalnik?
»{0}« ni bilo razumljeno.
Ukaz za {0}
""",
    "lv": """
Balss komanda
Pasakiet, kas datoram jādara
Piemēram
Sākt {0}
Apturēt {0}
Apturēt visu
Sākt spēles laiku
12 spēles vienlaikus
Parādīt {0}
Cik vēl ilgi?
Runāt
Runāt vēlreiz
Vai ierakstiet
Dzirdēts
Klausos …
Spēles vienlaikus: {0}
Parādīt {0}
To es nesapratu.
Vai arī domājāt
Jau darbojas.
Pašlaik nedarbojas.
Šī spēle ir izslēgta. Tā nesāksies, līdz datorā to atkal atļausiet.
Izpildīt
Izpildīs pēc {0} s
Šajā tālrunī nav runas atpazīšanas. Komandu varat ierakstīt.
Neko nedzirdēju. Lūdzu, mēģiniet vēlreiz.
Lietotne nedrīkst izmantot mikrofonu vai runas atpazīšanu. Abus varat atļaut iPhone iestatījumos vai komandu ierakstīt.
Mikrofona poga pārskatā
Pirms komandas izpildes
Vienmēr pajautāt
Pagaidīt 3 sekundes, tad izpildīt
Jautāt tikai tad, ja nav skaidrs
Pirms sasniegumu atbloķēšanas vienmēr jautā, jo to nevar atsaukt.
Klausīties uzreiz, kad lapa atveras
Valoda, kurā runājat
Kā lietotnē
Ja iespējams, atpazīt tālrunī
Tad jūsu balss paliek tālrunī. Tas var saprast mazliet mazāk, un valoda tur jālejupielādē.
Klausās jūsu tālruņa runas atpazīšana. Šai lietotnei nav piekļuves mikrofonam: tā saņem tikai tekstu un nosūta to jūsu datoram.
Apple runas atpazīšana pārvērš jūsu balsi tekstā – iPhone tālrunī vai pie Apple. Šī lietotne ierakstu neglabā un datoram sūta tikai tekstu.
Lietotne klausās, kamēr sakāt komandu savam datoram. Ierakstu tā neglabā.
Jūsu pateiktā komanda kļūst par tekstu, lai dators to saprastu.
Balss komanda
Pasakiet vai ierakstiet, kas datoram jādara, piemēram, “Sākt Portal 2”. Pirms izpildes tas pajautā.
Komanda
Kas datoram jādara?
Es nesapratu “{0}”.
Komanda datoram {0}
""",
    "et": """
Häälkäsk
Öelge, mida arvuti peaks tegema
Näiteks
Käivita {0}
Peata {0}
Peata kõik
Käivita mänguaeg
12 mängu korraga
Näita {0}
Kui kaua veel?
Räägi
Räägi uuesti
Või trükkige see
Kuuldud
Kuulan …
Mänge korraga: {0}
Näita {0}
Ma ei saanud sellest aru.
Või mõtlesite
Juba käib.
Praegu ei käi.
See mäng on välistatud. See ei käivitu enne, kui te selle arvutis uuesti lubate.
Tee ära
Käivitub {0} s pärast
Selles telefonis pole kõnetuvastust. Võite käsu selle asemel trükkida.
Ma ei kuulnud midagi. Palun proovige uuesti.
Rakendus ei tohi mikrofoni või kõnetuvastust kasutada. Saate mõlemad iPhone’i sätetes lubada või käsu trükkida.
Mikrofoninupp ülevaates
Enne käsu täitmist
Küsi alati
Oota 3 sekundit, siis täida
Küsi ainult siis, kui pole kindel
Saavutuste avamine küsib alati, sest seda ei saa tagasi võtta.
Kuula kohe, kui leht avaneb
Keel, mida räägite
Nagu rakendus
Tuvasta võimalusel telefonis
Siis jääb teie hääl telefoni. See võib veidi vähem aru saada ja keel tuleb seal alla laadida.
Kuulab teie telefoni kõnetuvastus. Sellel rakendusel pole mikrofonile juurdepääsu: see saab ainult teksti ja saadab selle teie arvutisse.
Apple’i kõnetuvastus muudab teie hääle tekstiks, iPhone’is või Apple’i juures. See rakendus ei hoia salvestist alles ja saadab teie arvutisse ainult teksti.
Rakendus kuulab, kui ütlete arvutile käsu. See ei hoia salvestist alles.
Teie öeldud käsust saab tekst, et arvuti sellest aru saaks.
Häälkäsk
Öelge või trükkige, mida arvuti peaks tegema, näiteks „Käivita Portal 2“. Enne täitmist küsitakse üle.
Käsk
Mida arvuti peaks tegema?
Ma ei saanud käsust „{0}“ aru.
Käsk rakendusele {0}
""",
    "ga": """
Ordú gutha
Abair cad ba cheart don ríomhaire a dhéanamh
Mar shampla
Tosaigh {0}
Stop {0}
Stop gach rud
Tosaigh am imeartha
12 cluiche ag an am céanna
Taispeáin {0}
Cá fhad eile?
Labhair
Labhair arís
Nó clóscríobh é
Cloiste
Tá mé ag éisteacht …
Cluichí ag an am céanna: {0}
Taispeáin {0}
Níor thuig mé é sin.
Nó ar mhian leat a rá
Tá sé ag rith cheana.
Níl sé ag rith faoi láthair.
Tá an cluiche seo eisiata. Ní thosóidh sé go dtí go gceadóidh tú arís é ar an ríomhaire.
Déan é
Ritheann sé i gceann {0} s
Níl aon aithint cainte ag an bhfón seo. Is féidir leat an t-ordú a chlóscríobh ina ionad.
Níor chuala mé aon rud. Bain triail eile as.
Níl cead ag an aip an micreafón ná an aithint cainte a úsáid. Is féidir leat an dá rud a cheadú i socruithe an iPhone, nó an t-ordú a chlóscríobh.
Cnaipe micreafóin ar an bhforbhreathnú
Sula ritheann ordú
Fiafraigh i gcónaí
Fan 3 soicind, ansin rith
Ná fiafraigh ach nuair nach bhfuil sé cinnte
Fiafraítear i gcónaí roimh éachtaí a dhíghlasáil, mar ní féidir é a chealú.
Éist láithreach nuair a osclaítear an leathanach
An teanga a labhraíonn tú
Cosúil leis an aip
Aithin ar an bhfón más féidir
Ansin fanann do ghuth ar an bhfón. D’fhéadfadh sé beagán níos lú a thuiscint, agus caithfear an teanga a íoslódáil ansin.
Is í aithint cainte d’fhóin a dhéanann an éisteacht. Níl aon rochtain ag an aip seo ar an micreafón: ní fhaigheann sí ach an téacs agus seolann sí chuig do ríomhaire é.
Déanann aithint cainte Apple téacs de do ghuth, ar an iPhone nó ag Apple. Ní choinníonn an aip seo aon taifeadadh agus ní sheolann sí ach an téacs chuig do ríomhaire.
Éisteann an aip fad a deir tú ordú do do ríomhaire. Ní choinníonn sí aon taifeadadh.
Déantar téacs d’ordú labhartha, ionas gur féidir le do ríomhaire é a thuiscint.
Ordú gutha
Abair nó clóscríobh cad ba cheart don ríomhaire a dhéanamh, mar shampla “Tosaigh Portal 2”. Fiafraíonn sé sula ritheann sé.
Ordú
Cad ba cheart don ríomhaire a dhéanamh?
Níor thuig mé “{0}”.
Ordú do {0}
""",
}


def texts(lang: str) -> dict[str, str]:
    rows = _TEXTS[lang].strip().split("\n")
    if len(rows) != len(KEYS):
        raise SystemExit(f"{lang}: {len(rows)} texts for {len(KEYS)} names")
    return dict(zip(KEYS, (row.replace("{0}", "%1$s") for row in rows)))


def phone() -> None:
    for lang in _TEXTS:
        path = PHONE / f"{lang}.tsv"
        keep = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith(MINE)]
        at = next(i for i, line in enumerate(keep) if line.startswith("fleet_"))
        mine = [f"{name}\t{text}" for name, text in texts(lang).items()]
        path.write_text("\n".join([*keep[:at], *mine, *keep[at:]]) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    phone()
