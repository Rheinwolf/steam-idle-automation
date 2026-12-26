"""Texts of v5.1.1: the name of the iPhone and the hours that count for Steam (phone app) and what the setting for decimals counts for (PC program).

Run it after a change here, then packaging/relay_l10n.py (its texts come last) and gen_mobile_strings.py. It writes mobile/shared/strings/*.tsv as well as
i18n.py and locales/ of the PC program.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

PHONE = {
    "d_rank_known": ("Steam counts",
        "Zählt für Steam",
        "Compte pour Steam",
        "Cuenta para Steam",
        "Conta per Steam",
        "Conta para a Steam",
        "Telt voor Steam",
        "Liczy się dla Steam",
        "Засчитывает Steam",
        "Зараховує Steam",
        "Steam'in saydığı",
        "Steam が数える分",
        "Steam 计入",
        "Steam 計入",
        "Steam이 세는 수",
        "ما يحتسبه Steam",
        "Steam जो गिनता है"),
    "d_rank_learning": ("%1$d games Steam is still learning about are left out.",
        "%1$d Spiele, die Steam noch kennenlernt, zählen hier nicht mit.",
        "%1$d jeux que Steam apprend encore à connaître ne comptent pas ici.",
        "%1$d juegos que Steam aún está conociendo no cuentan aquí.",
        "%1$d giochi che Steam sta ancora imparando a conoscere qui non contano.",
        "%1$d jogos que a Steam ainda está conhecendo não contam aqui.",
        "%1$d spellen die Steam nog leert kennen, tellen hier niet mee.",
        "Gry pominięte tutaj, bo Steam dopiero je poznaje: %1$d.",
        "Здесь не учтены игры, которые Steam ещё изучает: %1$d.",
        "Тут не враховано ігри, які Steam ще вивчає: %1$d.",
        "Steam'in henüz tanımakta olduğu %1$d oyun burada sayılmaz.",
        "Steam がまだ学習中の %1$d 本はここでは数えません。",
        "Steam 仍在了解的 %1$d 款游戏不计入此处。",
        "Steam 仍在了解的 %1$d 款遊戲不計入此處。",
        "Steam이 아직 알아가는 중인 게임 %1$d개는 여기서 세지 않습니다.",
        "لا تُحتسب هنا %1$d من الألعاب التي ما زال Steam يتعرف عليها.",
        "जिन %1$d गेम को Steam अभी समझ रहा है, वे यहाँ नहीं गिने जाते।"),
    "name_title": ("Name of this device", "Name dieses Geräts", "Nom de cet appareil", "Nombre de este dispositivo",
                   "Nome di questo dispositivo", "Nome deste aparelho", "Naam van dit apparaat", "Nazwa tego urządzenia",
                   "Имя этого устройства", "Ім'я цього пристрою", "Bu cihazın adı", "このデバイスの名前", "此设备的名称",
                   "此裝置的名稱", "이 기기의 이름", "اسم هذا الجهاز", "इस डिवाइस का नाम"),
    "name_auto": ("Automatic: name from Settings, else the model", "Automatisch: Name aus den Einstellungen, sonst das Modell",
                  "Automatique : nom des Réglages, sinon le modèle", "Automático: nombre de Ajustes o, si no, el modelo",
                  "Automatico: nome dalle Impostazioni, altrimenti il modello", "Automático: nome dos Ajustes, senão o modelo",
                  "Automatisch: naam uit Instellingen, anders het model", "Automatycznie: nazwa z Ustawień, a bez niej model",
                  "Автоматически: имя из Настроек, иначе модель", "Автоматично: ім'я з Параметрів, інакше модель",
                  "Otomatik: Ayarlar'daki ad, yoksa model", "自動：「設定」の名前、なければ機種名", "自动：设置中的名称，否则用型号",
                  "自動：設定中的名稱，否則用型號", "자동: 설정의 이름, 없으면 모델명", "تلقائي: الاسم من الإعدادات، وإلا فالطراز",
                  "स्वचालित: सेटिंग्स का नाम, वरना मॉडल"),
    "name_model": ("Always the model", "Immer das Modell", "Toujours le modèle", "Siempre el modelo", "Sempre il modello",
                   "Sempre o modelo", "Altijd het model", "Zawsze model", "Всегда модель", "Завжди модель", "Her zaman model",
                   "常に機種名", "始终用型号", "一律用型號", "항상 모델명", "الطراز دائمًا", "हमेशा मॉडल"),
    "name_own": ("My own name", "Eigener Name", "Mon propre nom", "Un nombre propio", "Un nome mio", "Um nome meu",
                 "Eigen naam", "Własna nazwa", "Своё имя", "Власне ім'я", "Kendi adım", "自分で付けた名前", "自定义名称",
                 "自訂名稱", "직접 정한 이름", "اسم من اختياري", "अपना नाम"),
    "name_hint": ("This is how the PC lists this device. A name given on the PC comes first.",
                  "So steht dieses Gerät in der Liste am PC. Ein Name, der am PC vergeben wurde, geht vor.",
                  "C'est ainsi que le PC affiche cet appareil. Un nom donné sur le PC est prioritaire.",
                  "Así aparece este dispositivo en el PC. Un nombre puesto en el PC tiene prioridad.",
                  "Così il PC elenca questo dispositivo. Un nome dato sul PC ha la precedenza.",
                  "É assim que o PC lista este aparelho. Um nome dado no PC tem prioridade.",
                  "Zo staat dit apparaat in de lijst op de pc. Een naam die op de pc is gegeven, gaat voor.",
                  "Tak komputer pokazuje to urządzenie. Nazwa nadana na komputerze ma pierwszeństwo.",
                  "Так ПК показывает это устройство. Имя, заданное на ПК, важнее.",
                  "Так ПК показує цей пристрій. Ім'я, задане на ПК, має перевагу.",
                  "Bilgisayar bu cihazı böyle listeler. Bilgisayarda verilen ad önceliklidir.",
                  "PCの一覧にはこの名前で表示されます。PC側で付けた名前が優先されます。", "电脑会这样显示此设备。在电脑上设置的名称优先。",
                  "電腦會這樣顯示此裝置。在電腦上設定的名稱優先。", "PC 목록에 이 이름으로 표시됩니다. PC에서 정한 이름이 우선합니다.",
                  "هكذا يظهر هذا الجهاز على الحاسوب. الاسم المُعطى على الحاسوب له الأولوية.",
                  "PC पर यह डिवाइस इसी नाम से दिखता है। PC पर दिया गया नाम पहले आता है।"),
    "name_sys": ("Name from Settings", "Name aus den Einstellungen", "Nom des Réglages", "Nombre de Ajustes",
                 "Nome dalle Impostazioni", "Nome dos Ajustes", "Naam uit Instellingen", "Nazwa z Ustawień", "Имя из Настроек",
                 "Ім'я з Параметрів", "Ayarlar'daki ad", "「設定」の名前", "设置中的名称", "設定中的名稱", "설정의 이름",
                 "الاسم من الإعدادات", "सेटिंग्स का नाम"),
    "name_none": ("not known yet", "noch unbekannt", "pas encore connu", "aún desconocido", "non ancora noto",
                  "ainda desconhecido", "nog onbekend", "jeszcze nieznana", "пока неизвестно", "ще невідомо", "henüz bilinmiyor",
                  "まだ不明", "尚未知道", "尚未得知", "아직 모름", "غير معروف بعد", "अभी पता नहीं"),
    "name_why": ("Apple only tells apps \"iPhone\" instead of the real name. The Shortcuts app may read it, though, and hand it over. To keep it up to date by itself, create an automation in Shortcuts: App, this app, Is Opened, Run Immediately, then this shortcut.",
                 "Apple verrät Apps statt des echten Namens nur „iPhone“. Die App Kurzbefehle darf ihn aber lesen und weitergeben. Damit er von selbst aktuell bleibt, lege in Kurzbefehle eine Automation an: App, diese App, Wird geöffnet, Sofort ausführen, dann diesen Kurzbefehl.",
                 "Apple ne donne aux apps que « iPhone » au lieu du vrai nom. L'app Raccourcis peut toutefois le lire et le transmettre. Pour qu'il reste à jour tout seul, créez une automatisation dans Raccourcis : App, cette app, Est ouverte, Exécuter immédiatement, puis ce raccourci.",
                 "Apple solo dice a las apps «iPhone» en lugar del nombre real. Pero la app Atajos sí puede leerlo y pasarlo. Para que se mantenga al día solo, crea una automatización en Atajos: App, esta app, Se abre, Ejecutar inmediatamente y luego este atajo.",
                 "Apple comunica alle app solo \"iPhone\" al posto del vero nome. L'app Comandi Rapidi però può leggerlo e passarlo. Per tenerlo aggiornato da solo, crea un'automazione in Comandi Rapidi: App, questa app, Viene aperta, Esegui immediatamente, poi questo comando.",
                 "A Apple só informa \"iPhone\" aos apps em vez do nome real. Mas o app Atalhos pode lê-lo e repassá-lo. Para mantê-lo atualizado sozinho, crie uma automação em Atalhos: App, este app, É aberto, Executar imediatamente e depois este atalho.",
                 "Apple vertelt apps alleen \"iPhone\" in plaats van de echte naam. De app Opdrachten mag hem wel lezen en doorgeven. Maak in Opdrachten een automatisering om hem vanzelf actueel te houden: App, deze app, Wordt geopend, Voer direct uit, en dan deze opdracht.",
                 "Apple podaje aplikacjom tylko „iPhone” zamiast prawdziwej nazwy. Aplikacja Skróty może ją jednak odczytać i przekazać. Aby sama była aktualna, utwórz w Skrótach automatyzację: Aplikacja, ta aplikacja, Otwarcie, Uruchamiaj natychmiast, a potem ten skrót.",
                 "Apple сообщает приложениям только «iPhone» вместо настоящего имени. Но приложение «Команды» может его прочитать и передать. Чтобы имя обновлялось само, создайте в «Командах» автоматизацию: Приложение, это приложение, Открыто, Запускать сразу, затем эта команда.",
                 "Apple повідомляє застосункам лише «iPhone» замість справжнього імені. Але застосунок «Швидкі команди» може його прочитати й передати. Щоб ім'я оновлювалося саме, створіть там автоматизацію: Застосунок, цей застосунок, Відкрито, Запускати негайно, потім ця команда.",
                 "Apple, uygulamalara gerçek ad yerine yalnızca \"iPhone\" der. Ancak Kestirmeler uygulaması adı okuyup aktarabilir. Kendiliğinden güncel kalması için Kestirmeler'de bir otomasyon oluştur: Uygulama, bu uygulama, Açıldığında, Hemen Çalıştır, sonra bu kestirme.",
                 "Appleはアプリに本当の名前ではなく「iPhone」とだけ伝えます。ただし「ショートカット」アプリは名前を読み取って渡せます。自動で最新に保つには、「ショートカット」でオートメーションを作成します：アプリ、このアプリ、開いている、すぐに実行、そしてこのショートカット。",
                 "Apple 只告诉应用“iPhone”，而不是真正的名称。不过“快捷指令”可以读取并转交它。要让它自动保持最新，请在“快捷指令”中新建自动化：App、本应用、已打开、立即运行，然后选择此快捷指令。",
                 "Apple 只告訴 App「iPhone」，而不是真正的名稱。不過「捷徑」可以讀取並轉交。若要自動保持最新，請在「捷徑」中新增自動化：App、本 App、已開啟、立即執行，然後選擇此捷徑。",
                 "Apple은 앱에 실제 이름 대신 \"iPhone\"이라고만 알려 줍니다. 하지만 단축어 앱은 이름을 읽어 넘겨줄 수 있습니다. 저절로 최신 상태로 유지하려면 단축어에서 자동화를 만드세요: 앱, 이 앱, 열릴 때, 즉시 실행, 그리고 이 단축어.",
                 "لا تُخبر Apple التطبيقات إلا بكلمة \"iPhone\" بدل الاسم الحقيقي. لكن تطبيق الاختصارات يستطيع قراءته وتمريره. ليبقى محدّثًا تلقائيًا، أنشئ أتمتة في الاختصارات: تطبيق، هذا التطبيق، عند الفتح، تشغيل فورًا، ثم هذا الاختصار.",
                 "Apple ऐप्स को असली नाम की जगह सिर्फ़ \"iPhone\" बताता है। लेकिन शॉर्टकट ऐप उसे पढ़कर आगे दे सकता है। नाम अपने आप ताज़ा रहे, इसके लिए शॉर्टकट में ऑटोमेशन बनाएँ: ऐप, यह ऐप, खोला गया, तुरंत चलाएँ, फिर यह शॉर्टकट।"),
    "name_step1": ("Create a new shortcut (button below).", "Neuen Kurzbefehl anlegen (Knopf unten).", "Créez un nouveau raccourci (bouton ci-dessous).",
                   "Crea un atajo nuevo (botón de abajo).", "Crea un nuovo comando rapido (pulsante sotto).", "Crie um atalho novo (botão abaixo).",
                   "Maak een nieuwe opdracht (knop hieronder).", "Utwórz nowy skrót (przycisk poniżej).", "Создайте новую команду (кнопка ниже).",
                   "Створіть нову швидку команду (кнопка нижче).", "Yeni bir kestirme oluştur (aşağıdaki düğme).", "新しいショートカットを作成します（下のボタン）。",
                   "新建一个快捷指令（下方按钮）。", "新增一個捷徑（下方按鈕）。", "새 단축어를 만듭니다(아래 버튼).", "أنشئ اختصارًا جديدًا (الزر أدناه).",
                   "नया शॉर्टकट बनाएँ (नीचे का बटन)।"),
    "name_step2": ("Add the action \"Get Device Details\" and choose \"Device Name\".",
                   "Aktion „Gerätedetails abrufen“ hinzufügen und „Gerätename“ wählen.",
                   "Ajoutez l'action des détails de l'appareil (« Get Device Details ») et choisissez le nom de l'appareil.",
                   "Añade la acción de detalles del dispositivo («Get Device Details») y elige el nombre del dispositivo.",
                   "Aggiungi l'azione dei dettagli del dispositivo (\"Get Device Details\") e scegli il nome del dispositivo.",
                   "Adicione a ação de detalhes do dispositivo (\"Get Device Details\") e escolha o nome do dispositivo.",
                   "Voeg de actie voor apparaatdetails toe (\"Get Device Details\") en kies de apparaatnaam.",
                   "Dodaj czynność ze szczegółami urządzenia („Get Device Details”) i wybierz nazwę urządzenia.",
                   "Добавьте действие со сведениями об устройстве («Get Device Details») и выберите имя устройства.",
                   "Додайте дію з відомостями про пристрій («Get Device Details») і виберіть ім'я пристрою.",
                   "Aygıt ayrıntıları eylemini (\"Get Device Details\") ekle ve aygıt adını seç.",
                   "デバイスの詳細を取得するアクション（Get Device Details）を追加し、デバイス名を選びます。",
                   "添加获取设备详细信息的操作（Get Device Details），并选择设备名称。", "加入取得裝置詳細資訊的動作（Get Device Details），並選擇裝置名稱。",
                   "기기 세부사항을 가져오는 동작(Get Device Details)을 추가하고 기기 이름을 선택합니다.",
                   "أضف إجراء تفاصيل الجهاز (Get Device Details) واختر اسم الجهاز.",
                   "डिवाइस विवरण वाला ऐक्शन (Get Device Details) जोड़ें और डिवाइस का नाम चुनें।"),
    "name_step3": ("Below it, add \"Set the name of this device\" from this app and put the device name into its field.",
                   "Darunter „Namen dieses Geräts übernehmen“ aus dieser App hinzufügen und den Gerätenamen in das Feld setzen.",
                   "En dessous, ajoutez « Définir le nom de cet appareil » de cette app et placez le nom dans le champ.",
                   "Debajo, añade «Poner el nombre de este dispositivo» de esta app y coloca el nombre en su campo.",
                   "Sotto, aggiungi \"Imposta il nome di questo dispositivo\" di questa app e metti il nome nel campo.",
                   "Abaixo, adicione \"Definir o nome deste aparelho\" deste app e coloque o nome no campo.",
                   "Voeg daaronder \"Naam van dit apparaat instellen\" uit deze app toe en zet de naam in het veld.",
                   "Pod nią dodaj „Ustaw nazwę tego urządzenia” z tej aplikacji i wstaw nazwę do pola.",
                   "Ниже добавьте «Задать имя этого устройства» из этого приложения и вставьте имя в поле.",
                   "Нижче додайте «Задати ім'я цього пристрою» з цього застосунку та вставте ім'я в поле.",
                   "Altına bu uygulamadan \"Bu cihazın adını ayarla\" eylemini ekle ve adı alana koy.",
                   "その下にこのアプリの「このデバイスの名前を設定」を追加し、欄にデバイス名を入れます。", "在其下方添加本应用的“设置此设备的名称”，并把设备名称放入输入框。",
                   "在其下方加入本 App 的「設定此裝置的名稱」，並把裝置名稱放入欄位。", "그 아래에 이 앱의 \"이 기기의 이름 설정\"을 추가하고 칸에 기기 이름을 넣습니다.",
                   "تحته أضف \"تعيين اسم هذا الجهاز\" من هذا التطبيق وضع الاسم في الحقل.",
                   "उसके नीचे इस ऐप का \"इस डिवाइस का नाम सेट करें\" जोड़ें और फ़ील्ड में डिवाइस का नाम डालें।"),
    "name_step4": ("Tap Play once. Done.", "Einmal auf Abspielen tippen. Fertig.", "Touchez Lecture une fois. C'est fait.",
                   "Toca Reproducir una vez. Listo.", "Tocca Riproduci una volta. Fatto.", "Toque em Reproduzir uma vez. Pronto.",
                   "Tik één keer op Speel af. Klaar.", "Stuknij raz odtwarzanie. Gotowe.", "Один раз нажмите «Воспроизвести». Готово.",
                   "Один раз натисніть «Відтворити». Готово.", "Bir kez Oynat'a dokun. Bitti.", "再生を1回タップすれば完了です。", "点一次播放即可完成。",
                   "點一次播放即可完成。", "재생을 한 번 누르면 끝입니다.", "انقر على تشغيل مرة واحدة. انتهى.", "एक बार प्ले पर टैप करें। हो गया।"),
    "name_open": ("Open Shortcuts", "Kurzbefehle öffnen", "Ouvrir Raccourcis", "Abrir Atajos", "Apri Comandi Rapidi", "Abrir Atalhos",
                  "Open Opdrachten", "Otwórz Skróty", "Открыть «Команды»", "Відкрити «Швидкі команди»", "Kestirmeler'i aç",
                  "「ショートカット」を開く", "打开快捷指令", "打開捷徑", "단축어 열기", "فتح الاختصارات", "शॉर्टकट खोलें"),
    "name_forget": ("Forget this name", "Diesen Namen vergessen", "Oublier ce nom", "Olvidar este nombre", "Dimentica questo nome",
                    "Esquecer este nome", "Deze naam vergeten", "Zapomnij tę nazwę", "Забыть это имя", "Забути це ім'я", "Bu adı unut",
                    "この名前を忘れる", "忘记此名称", "忘記此名稱", "이 이름 잊기", "نسيان هذا الاسم", "यह नाम भूल जाएँ"),
    "in_name": ("Set the name of this device", "Namen dieses Geräts übernehmen", "Définir le nom de cet appareil",
                "Poner el nombre de este dispositivo", "Imposta il nome di questo dispositivo", "Definir o nome deste aparelho",
                "Naam van dit apparaat instellen", "Ustaw nazwę tego urządzenia", "Задать имя этого устройства",
                "Задати ім'я цього пристрою", "Bu cihazın adını ayarla", "このデバイスの名前を設定", "设置此设备的名称", "設定此裝置的名稱",
                "이 기기의 이름 설정", "تعيين اسم هذا الجهاز", "इस डिवाइस का नाम सेट करें"),
    "in_name_text": ("Takes the name of this device from the action before it, so that the PC does not only show \"iPhone\".",
                     "Übernimmt den Namen dieses Geräts aus der Aktion davor, damit am PC nicht nur „iPhone“ steht.",
                     "Reprend le nom de cet appareil de l'action précédente, pour que le PC n'affiche pas seulement « iPhone ».",
                     "Toma el nombre de este dispositivo de la acción anterior, para que el PC no muestre solo «iPhone».",
                     "Prende il nome di questo dispositivo dall'azione precedente, così il PC non mostra solo \"iPhone\".",
                     "Pega o nome deste aparelho da ação anterior, para o PC não mostrar só \"iPhone\".",
                     "Neemt de naam van dit apparaat over uit de actie ervoor, zodat de pc niet alleen \"iPhone\" toont.",
                     "Przejmuje nazwę tego urządzenia z poprzedniej czynności, aby komputer nie pokazywał tylko „iPhone”.",
                     "Берёт имя этого устройства из предыдущего действия, чтобы на ПК было не просто «iPhone».",
                     "Бере ім'я цього пристрою з попередньої дії, щоб на ПК було не просто «iPhone».",
                     "Bu cihazın adını önceki eylemden alır; böylece bilgisayarda yalnızca \"iPhone\" yazmaz.",
                     "前のアクションからこのデバイスの名前を受け取り、PCに「iPhone」とだけ表示されないようにします。", "从前一个操作获取此设备的名称，让电脑不再只显示“iPhone”。",
                     "從前一個動作取得此裝置的名稱，讓電腦不再只顯示「iPhone」。", "앞 동작에서 이 기기의 이름을 받아 PC에 \"iPhone\"만 표시되지 않게 합니다.",
                     "يأخذ اسم هذا الجهاز من الإجراء السابق، كي لا يعرض الحاسوب \"iPhone\" فقط.",
                     "पिछले ऐक्शन से इस डिवाइस का नाम लेता है, ताकि PC पर सिर्फ़ \"iPhone\" न दिखे।"),
    "in_name_is": ("Name", "Name", "Nom", "Nombre", "Nome", "Nome", "Naam", "Nazwa", "Имя", "Ім'я", "Ad", "名前", "名称", "名稱", "이름", "الاسم", "नाम"),
    "in_name_sum": ("Name this device %1$s", "Dieses Gerät %1$s nennen", "Nommer cet appareil %1$s", "Llamar a este dispositivo %1$s",
                    "Chiama questo dispositivo %1$s", "Chamar este aparelho de %1$s", "Noem dit apparaat %1$s", "Nazwij to urządzenie %1$s",
                    "Назвать это устройство %1$s", "Назвати цей пристрій %1$s", "Bu cihaza %1$s adını ver", "このデバイスを%1$sと呼ぶ",
                    "将此设备命名为%1$s", "將此裝置命名為%1$s", "이 기기를 %1$s(으)로 부르기", "تسمية هذا الجهاز %1$s", "इस डिवाइस को %1$s नाम दें"),
}

PC = {
    "stats_float_decimals": ("Decimal places:", "Nachkommastellen:", "Décimales :", "Decimales:", "Decimali:", "Casas decimais:",
                             "Decimalen:", "Miejsca po przecinku:", "Знаков после запятой:", "Знаків після коми:", "Ondalık basamak:",
                             "小数点以下の桁数:", "小数位数：", "小數位數：", "소수점 자릿수:", "المنازل العشرية:", "दशमलव अंक:"),
    "stats_float_decimals_hint": (
        "Counts for decimal numbers in the stats editor and for the total playtime, on this PC and in the phone app.",
        "Gilt für Kommazahlen im Statistik-Editor und für die Gesamtspielzeit, hier am PC und in der Handy-App.",
        "Vaut pour les nombres décimaux de l'éditeur de statistiques et pour le temps de jeu total, sur ce PC et dans l'app mobile.",
        "Vale para los decimales del editor de estadísticas y para el tiempo de juego total, en este PC y en la app móvil.",
        "Vale per i numeri decimali dell'editor delle statistiche e per il tempo di gioco totale, su questo PC e nell'app per telefono.",
        "Vale para os números decimais do editor de estatísticas e para o tempo de jogo total, neste PC e no app do celular.",
        "Geldt voor decimale getallen in de statistiekeneditor en voor de totale speeltijd, op deze pc en in de telefoon-app.",
        "Dotyczy liczb dziesiętnych w edytorze statystyk i łącznego czasu gry, na tym komputerze i w aplikacji na telefon.",
        "Действует для дробных чисел в редакторе статистики и для общего времени в игре, на этом ПК и в приложении на телефоне.",
        "Діє для дробових чисел у редакторі статистики та для загального часу у грі, на цьому ПК і в застосунку на телефоні.",
        "İstatistik düzenleyicideki ondalık sayılar ve toplam oyun süresi için geçerlidir; bu bilgisayarda ve telefon uygulamasında.",
        "統計エディターの小数と合計プレイ時間に適用されます。このPCとスマホアプリの両方です。", "适用于统计编辑器中的小数和总游戏时间，在这台电脑和手机应用中都有效。",
        "適用於統計編輯器中的小數和總遊戲時數，在這台電腦和手機 App 中都有效。", "통계 편집기의 소수와 총 플레이 시간에 적용됩니다. 이 PC와 휴대폰 앱 모두에서요.",
        "ينطبق على الأعداد العشرية في محرر الإحصاءات وعلى إجمالي وقت اللعب، على هذا الحاسوب وفي تطبيق الهاتف.",
        "आँकड़ा संपादक की दशमलव संख्याओं और कुल खेल समय पर लागू, इस PC पर और फ़ोन ऐप में।"),
}


def write_phone() -> None:
    for i, lang in enumerate(LANGS):
        path = ROOT / "mobile" / "shared" / "strings" / f"{lang}.tsv"
        lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in PHONE]
        path.write_text("\n".join(lines + [f"{key}\t{row[i]}" for key, row in PHONE.items()]) + "\n", encoding="utf-8")


def write_pc() -> None:
    def put(text: str, i: int, at: int) -> str:
        m = re.compile(r'^( +)"stats_float_decimals": .*\n(?: +"stats_float_decimals_hint": .*\n)?', re.M)
        hit = list(m.finditer(text))[at]
        new = "".join(f'{hit.group(1)}"{key}": "{row[i]}",\n' for key, row in PC.items())
        return text[:hit.start()] + new + text[hit.end():]

    src = ROOT / "src" / "steam_idle"
    for i, lang in enumerate(LANGS):
        path = src / "i18n.py" if i < 2 else src / "locales" / f"{lang.replace('-', '_')}.py"
        path.write_text(put(path.read_text(encoding="utf-8"), i, i if i < 2 else 0), encoding="utf-8")


if __name__ == "__main__":
    for name, row in {**PHONE, **PC}.items():
        assert len(row) == len(LANGS), (name, len(row))
    write_phone()
    write_pc()
