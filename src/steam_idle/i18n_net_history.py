"""Texts of the outage history and of the addresses (v5.2.3) in all 17 languages; :mod:`i18n_net` takes them in.

One row per text, languages in the order of ``i18n_net.LANGS``. The rows named in ``PHONE`` go into the phone apps too.
"""
from __future__ import annotations

ROWS: dict[str, tuple[str, ...]] = {
    # -- PC and phone
    "net_group": (
        "Internet and IP addresses", "Internet und IP-Adressen", "Internet et adresses IP", "Internet y direcciones IP", "Internet e indirizzi IP",
        "Internet e endereços IP", "Internet en IP-adressen", "Internet i adresy IP", "Интернет и IP-адреса", "Інтернет і IP-адреси", "İnternet ve IP adresleri",
        "インターネットと IP アドレス", "网络和 IP 地址", "網路和 IP 位址", "인터넷과 IP 주소", "الإنترنت وعناوين IP", "इंटरनेट और IP पते"),
    "net_read": (
        "Mark as read", "Als gelesen markieren", "Marquer comme lu", "Marcar como leído", "Segna come letto", "Marcar como lido", "Markeren als gelezen",
        "Oznacz jako przeczytane", "Отметить как прочитанное", "Позначити як прочитане", "Okundu olarak işaretle", "既読にする", "标为已读", "標為已讀",
        "읽음으로 표시", "وضع علامة كمقروء", "पढ़ा हुआ चिह्नित करें"),
    "net_hist": (
        "Outages so far", "Bisherige Ausfälle", "Coupures passées", "Cortes anteriores", "Interruzioni passate", "Quedas anteriores", "Eerdere storingen",
        "Dotychczasowe awarie", "Прошлые обрывы", "Попередні обриви", "Geçmiş kesintiler", "これまでの切断", "以往的中断", "以往的中斷", "지난 끊김 기록",
        "الانقطاعات السابقة", "अब तक की रुकावटें"),
    "net_hist_none": (
        "No outage written down yet.", "Noch kein Ausfall aufgeschrieben.", "Aucune coupure notée pour l'instant.", "Todavía no hay cortes anotados.",
        "Nessuna interruzione annotata finora.", "Nenhuma queda anotada ainda.", "Nog geen storing opgeschreven.", "Nie zapisano jeszcze żadnej awarii.",
        "Обрывов пока не записано.", "Обривів поки не записано.", "Henüz kayıtlı kesinti yok.", "切断の記録はまだありません。", "还没有中断记录。", "還沒有中斷記錄。",
        "아직 기록된 끊김이 없습니다.", "لم يُسجَّل أي انقطاع بعد.", "अभी तक कोई रुकावट दर्ज नहीं है।"),
    "net_hist_count": (
        "Outages", "Ausfälle", "Coupures", "Cortes", "Interruzioni", "Quedas", "Storingen", "Awarie", "Обрывы", "Обриви", "Kesintiler", "切断回数", "中断次数",
        "中斷次數", "끊김 횟수", "الانقطاعات", "रुकावटें"),
    "net_hist_total": (
        "Offline in total", "Zusammen offline", "Hors ligne au total", "Sin conexión en total", "Offline in totale", "Offline no total", "Samen offline",
        "Łącznie offline", "Всего без сети", "Усього без мережі", "Toplam çevrimdışı", "切断時間の合計", "离线总时长", "離線總時長", "총 오프라인 시간",
        "إجمالي وقت الانقطاع", "कुल ऑफ़लाइन समय"),
    "net_hist_long": (
        "Longest", "Längster Ausfall", "La plus longue", "El más largo", "La più lunga", "A mais longa", "Langste storing", "Najdłuższa", "Самый долгий",
        "Найдовший", "En uzunu", "最長", "最长一次", "最長一次", "가장 긴 끊김", "الأطول", "सबसे लंबी"),
    "net_hist_off": (
        "The PC writes nothing down at the moment. The switch is in the settings of the PC program under Cache.",
        "Der PC schreibt gerade nichts auf. Der Schalter steht im PC-Programm in den Einstellungen unter Cache.",
        "Le PC ne note rien pour l'instant. L'interrupteur se trouve dans les réglages du programme PC, sous Cache.",
        "El PC no anota nada ahora mismo. El interruptor está en los ajustes del programa del PC, en Caché.",
        "Al momento il PC non annota nulla. L'interruttore è nelle impostazioni del programma per PC, alla voce Cache.",
        "O PC não está anotando nada agora. A opção fica nas configurações do programa do PC, em Cache.",
        "De pc schrijft nu niets op. De schakelaar staat in de instellingen van het pc-programma onder Cache.",
        "Komputer niczego teraz nie zapisuje. Przełącznik jest w ustawieniach programu na PC, w sekcji pamięci podręcznej.",
        "Сейчас ПК ничего не записывает. Переключатель находится в настройках программы на ПК, в разделе кэша.",
        "Зараз ПК нічого не записує. Перемикач є в налаштуваннях програми на ПК, у розділі кешу.",
        "PC şu anda hiçbir şey kaydetmiyor. Anahtar, PC programının ayarlarında Önbellek bölümündedir.",
        "PC は現在何も記録していません。スイッチは PC プログラムの設定の「キャッシュ」にあります。", "电脑目前不做记录。开关在电脑程序设置的“缓存”中。",
        "電腦目前不做記錄。開關在電腦程式設定的「快取」中。", "PC가 지금은 아무것도 기록하지 않습니다. 스위치는 PC 프로그램 설정의 캐시에 있습니다.",
        "لا يسجّل الكمبيوتر شيئًا حاليًا. المفتاح في إعدادات برنامج الكمبيوتر ضمن ذاكرة التخزين المؤقت.",
        "पीसी अभी कुछ दर्ज नहीं कर रहा। स्विच पीसी प्रोग्राम की सेटिंग में कैश के अंतर्गत है।"),
    "net_res_good": (
        "everything arrived", "alles angekommen", "tout est arrivé", "llegó todo", "è arrivato tutto", "tudo chegou", "alles aangekomen", "wszystko dotarło",
        "всё дошло", "усе дійшло", "her şey ulaştı", "すべて届いた", "全部送达", "全部送達", "모두 도착", "وصل كل شيء", "सब पहुँच गया"),
    "net_res_partly": (
        "something was missing", "etwas hat gefehlt", "il manquait quelque chose", "faltó algo", "mancava qualcosa", "faltou algo", "er ontbrak iets",
        "czegoś brakowało", "чего-то не хватало", "чогось бракувало", "bir şeyler eksikti", "一部が不足", "有部分缺失", "有部分缺失", "일부 누락", "كان هناك نقص",
        "कुछ छूट गया"),
    "net_res_unsure": (
        "could not be checked", "nicht nachprüfbar", "invérifiable", "no se pudo comprobar", "non verificabile", "não deu para verificar", "niet te controleren",
        "nie do sprawdzenia", "не проверить", "не перевірити", "denetlenemedi", "確認できず", "无法核对", "無法核對", "확인 불가", "تعذّر التحقق", "जाँच नहीं हो सकी"),
    "net_res_checking": (
        "still being compared", "wird noch verglichen", "comparaison en cours", "aún se está comparando", "confronto in corso", "ainda comparando",
        "wordt nog vergeleken", "trwa porównywanie", "ещё сверяется", "ще звіряється", "hâlâ karşılaştırılıyor", "照合中", "仍在核对", "仍在核對", "비교 중",
        "لا تزال المقارنة جارية", "अभी मिलान जारी"),
    "net_ip_title": (
        "IP addresses", "IP-Adressen", "Adresses IP", "Direcciones IP", "Indirizzi IP", "Endereços IP", "IP-adressen", "Adresy IP", "IP-адреса", "IP-адреси",
        "IP adresleri", "IP アドレス", "IP 地址", "IP 位址", "IP 주소", "عناوين IP", "IP पते"),
    "net_ip_pc": (
        "PC", "PC", "PC", "PC", "PC", "PC", "Pc", "Komputer", "ПК", "ПК", "PC", "PC", "电脑", "電腦", "PC", "الكمبيوتر", "पीसी"),
    "net_ip_phone": (
        "This phone", "Dieses Handy", "Ce téléphone", "Este móvil", "Questo telefono", "Este celular", "Deze telefoon", "Ten telefon", "Этот телефон",
        "Цей телефон", "Bu telefon", "このスマホ", "这部手机", "這支手機", "이 휴대폰", "هذا الهاتف", "यह फ़ोन"),
    "net_ip_wifi": (
        "Wi-Fi", "WLAN", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wifi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi", "वाई-फ़ाई"),
    "net_ip_lan": (
        "Network cable", "Netzwerkkabel", "Câble réseau", "Cable de red", "Cavo di rete", "Cabo de rede", "Netwerkkabel", "Kabel sieciowy", "Сетевой кабель",
        "Мережевий кабель", "Ağ kablosu", "有線 LAN", "网线", "網路線", "유선 네트워크", "كابل الشبكة", "नेटवर्क केबल"),
    "net_ip_home": (
        "Home network", "Heimnetz", "Réseau domestique", "Red doméstica", "Rete domestica", "Rede doméstica", "Thuisnetwerk", "Sieć domowa", "Домашняя сеть",
        "Домашня мережа", "Ev ağı", "ホームネットワーク", "家庭网络", "家用網路", "홈 네트워크", "الشبكة المنزلية", "घर का नेटवर्क"),
    "net_ip_mobile": (
        "Mobile data", "Mobilfunk", "Réseau mobile", "Datos móviles", "Rete mobile", "Rede móvel", "Mobiel netwerk", "Sieć komórkowa", "Мобильная сеть",
        "Мобільна мережа", "Mobil veri", "モバイル通信", "移动网络", "行動網路", "모바일 데이터", "بيانات الجوال", "मोबाइल डेटा"),
    "net_ip_vpn": ("VPN",) * 17,
    "net_ip_tailscale": ("Tailscale",) * 17,
    "net_ip_other": (
        "Other adapter", "Anderer Adapter", "Autre adaptateur", "Otro adaptador", "Altra scheda", "Outro adaptador", "Andere adapter", "Inna karta", "Другой адаптер",
        "Інший адаптер", "Diğer bağdaştırıcı", "その他のアダプター", "其他适配器", "其他介面卡", "기타 어댑터", "محوّل آخر", "अन्य अडैप्टर"),
    "net_ip_public": (
        "On the internet", "Im Internet", "Sur internet", "En internet", "Su internet", "Na internet", "Op het internet", "W internecie", "В интернете",
        "В інтернеті", "İnternette", "インターネット上", "在互联网上", "在網際網路上", "인터넷에서", "على الإنترنت", "इंटरनेट पर"),
    "net_ip_hint": (
        "\"On the internet\" is the address websites see. With a VPN it belongs to the VPN server, not to the own connection. The other addresses only exist inside the own network. A tap copies an address.",
        "„Im Internet“ ist die Adresse, die Webseiten sehen. Mit einem VPN gehört sie dem VPN-Server und nicht dem eigenen Anschluss. Die anderen Adressen gelten nur im eigenen Netz. Antippen kopiert eine Adresse.",
        "« Sur internet » est l'adresse que voient les sites web. Avec un VPN, elle appartient au serveur VPN et non à la connexion personnelle. Les autres adresses n'existent que dans le réseau local. Toucher une adresse la copie.",
        "«En internet» es la dirección que ven las páginas web. Con una VPN pertenece al servidor VPN y no a la conexión propia. Las demás direcciones solo valen en la red propia. Al tocar una dirección se copia.",
        "«Su internet» è l'indirizzo che vedono i siti web. Con una VPN appartiene al server VPN e non alla propria linea. Gli altri indirizzi valgono solo nella propria rete. Toccando un indirizzo lo si copia.",
        "\"Na internet\" é o endereço que os sites veem. Com uma VPN, ele pertence ao servidor da VPN e não à própria conexão. Os outros endereços só valem na própria rede. Tocar em um endereço copia.",
        "'Op het internet' is het adres dat websites zien. Met een VPN hoort het bij de VPN-server en niet bij de eigen aansluiting. De andere adressen gelden alleen in het eigen netwerk. Tikken kopieert een adres.",
        "„W internecie” to adres, który widzą strony. Przy VPN należy on do serwera VPN, a nie do własnego łącza. Pozostałe adresy działają tylko we własnej sieci. Dotknięcie kopiuje adres.",
        "«В интернете» — это адрес, который видят сайты. С VPN он принадлежит серверу VPN, а не своему подключению. Остальные адреса действуют только в своей сети. Нажатие копирует адрес.",
        "«В інтернеті» — це адреса, яку бачать сайти. З VPN вона належить серверу VPN, а не власному підключенню. Інші адреси діють лише у власній мережі. Дотик копіює адресу.",
        "\"İnternette\", web sitelerinin gördüğü adrestir. VPN ile bu adres kendi bağlantınıza değil VPN sunucusuna aittir. Diğer adresler yalnızca kendi ağınızda geçerlidir. Dokununca adres kopyalanır.",
        "「インターネット上」はウェブサイトから見えるアドレスです。VPN を使うと、自分の回線ではなく VPN サーバーのものになります。ほかのアドレスは自分のネットワーク内だけで有効です。タップするとコピーします。",
        "“在互联网上”是网站看到的地址。使用 VPN 时，它属于 VPN 服务器，而不是自己的线路。其他地址只在自己的网络内有效。点按即可复制地址。",
        "「在網際網路上」是網站看到的位址。使用 VPN 時，它屬於 VPN 伺服器，而不是自己的線路。其他位址只在自己的網路內有效。點一下即可複製位址。",
        "'인터넷에서'는 웹사이트가 보는 주소입니다. VPN을 쓰면 내 회선이 아니라 VPN 서버의 주소입니다. 다른 주소는 내 네트워크 안에서만 유효합니다. 누르면 주소가 복사됩니다.",
        "«على الإنترنت» هو العنوان الذي تراه المواقع. مع VPN يعود إلى خادم VPN لا إلى اتصالك. العناوين الأخرى صالحة داخل شبكتك فقط. اللمس ينسخ العنوان.",
        "\"इंटरनेट पर\" वह पता है जो वेबसाइटें देखती हैं। VPN के साथ यह अपने कनेक्शन का नहीं, VPN सर्वर का होता है। बाकी पते केवल अपने नेटवर्क में चलते हैं। छूने पर पता कॉपी होता है।"),
    "net_ip_none": (
        "not found", "nicht gefunden", "introuvable", "no encontrada", "non trovato", "não encontrado", "niet gevonden", "nie znaleziono", "не найден",
        "не знайдено", "bulunamadı", "見つかりません", "未找到", "找不到", "찾을 수 없음", "غير موجود", "नहीं मिला"),
    "net_ip_copied": (
        "Address copied", "Adresse kopiert", "Adresse copiée", "Dirección copiada", "Indirizzo copiato", "Endereço copiado", "Adres gekopieerd", "Skopiowano adres",
        "Адрес скопирован", "Адресу скопійовано", "Adres kopyalandı", "アドレスをコピーしました", "地址已复制", "位址已複製", "주소를 복사했습니다", "تم نسخ العنوان",
        "पता कॉपी हुआ"),
    # -- phone only
    "net_ip_ask": (
        "Look up the address on the internet (asks Cloudflare)", "Adresse im Internet ermitteln (fragt Cloudflare)", "Chercher l'adresse sur internet (via Cloudflare)",
        "Averiguar la dirección en internet (pregunta a Cloudflare)", "Trova l'indirizzo su internet (chiede a Cloudflare)", "Descobrir o endereço na internet (pergunta à Cloudflare)",
        "Adres op het internet opzoeken (vraagt Cloudflare)", "Sprawdzaj adres w internecie (pyta Cloudflare)", "Узнавать адрес в интернете (спрашивает Cloudflare)",
        "Дізнаватися адресу в інтернеті (питає Cloudflare)", "İnternetteki adresi öğren (Cloudflare'e sorar)", "インターネット上のアドレスを調べる（Cloudflare に照会）",
        "查询互联网上的地址（询问 Cloudflare）", "查詢網際網路上的位址（詢問 Cloudflare）", "인터넷 주소 알아보기 (Cloudflare에 문의)", "معرفة العنوان على الإنترنت (يسأل Cloudflare)",
        "इंटरनेट पर पता जानें (Cloudflare से पूछता है)"),
    "net_ip_share": (
        "Show the addresses of this phone on the PC", "Adressen dieses Handys am PC zeigen", "Afficher les adresses de ce téléphone sur le PC", "Mostrar las direcciones de este móvil en el PC",
        "Mostra sul PC gli indirizzi di questo telefono", "Mostrar os endereços deste celular no PC", "Adressen van deze telefoon op de pc tonen", "Pokazuj adresy tego telefonu na komputerze",
        "Показывать адреса этого телефона на ПК", "Показувати адреси цього телефона на ПК", "Bu telefonun adreslerini PC'de göster", "このスマホのアドレスを PC に表示する",
        "在电脑上显示这部手机的地址", "在電腦上顯示這支手機的位址", "이 휴대폰의 주소를 PC에 표시", "عرض عناوين هذا الهاتف على الكمبيوتر", "इस फ़ोन के पते पीसी पर दिखाएँ"),
    "net_old_pc": (
        "The PC program needs v5.2.3 or newer for this.", "Dafür braucht das PC-Programm v5.2.3 oder neuer.", "Le programme PC doit être en v5.2.3 ou plus récent.",
        "Para esto el programa del PC necesita la v5.2.3 o posterior.", "Per questo il programma per PC deve essere v5.2.3 o successivo.", "Para isso, o programa do PC precisa da v5.2.3 ou mais nova.",
        "Hiervoor heeft het pc-programma v5.2.3 of nieuwer nodig.", "Do tego program na PC musi mieć wersję v5.2.3 lub nowszą.", "Для этого программе на ПК нужна v5.2.3 или новее.",
        "Для цього програмі на ПК потрібна v5.2.3 або новіша.", "Bunun için PC programı v5.2.3 veya daha yeni olmalı.", "これには PC プログラム v5.2.3 以降が必要です。",
        "此功能需要电脑程序 v5.2.3 或更新版本。", "此功能需要電腦程式 v5.2.3 或更新版本。", "이 기능에는 PC 프로그램 v5.2.3 이상이 필요합니다.", "يتطلب ذلك برنامج الكمبيوتر v5.2.3 أو أحدث.",
        "इसके लिए पीसी प्रोग्राम v5.2.3 या नया चाहिए।"),
    # -- PC only
    "net_keep": (
        "Keep a history of the internet outages", "Verlauf der Internet-Ausfälle speichern", "Garder un historique des pannes d'internet", "Guardar un historial de los cortes de internet",
        "Conserva una cronologia delle interruzioni di internet", "Guardar um histórico das quedas da internet", "Geschiedenis van de internetstoringen bewaren", "Zapisuj historię awarii internetu",
        "Сохранять историю обрывов интернета", "Зберігати історію обривів інтернету", "İnternet kesintilerinin geçmişini sakla", "インターネット切断の履歴を保存する", "保存网络中断历史",
        "儲存網路中斷歷史", "인터넷 끊김 기록 저장", "حفظ سجل انقطاعات الإنترنت", "इंटरनेट रुकावटों का इतिहास रखें"),
    "net_keep_hint": (
        "Every outage is written into the cache database of this PC with its start, end and length, and with what the comparison with Steam found. PC and phone show it under \"Internet and IP addresses\".",
        "Jeder Ausfall landet mit Beginn, Ende und Dauer in der Cache-Datenbank dieses PCs, dazu das Ergebnis des Vergleichs mit Steam. PC und Handy zeigen ihn unter „Internet und IP-Adressen“.",
        "Chaque coupure est notée dans la base de cache de ce PC avec son début, sa fin et sa durée, ainsi que le résultat de la comparaison avec Steam. PC et téléphone l'affichent sous « Internet et adresses IP ».",
        "Cada corte se anota en la base de datos de caché de este PC con su inicio, fin y duración, y con el resultado de la comparación con Steam. PC y móvil lo muestran en «Internet y direcciones IP».",
        "Ogni interruzione finisce nel database della cache di questo PC con inizio, fine e durata, più l'esito del confronto con Steam. PC e telefono la mostrano in «Internet e indirizzi IP».",
        "Cada queda é anotada no banco de dados de cache deste PC com início, fim e duração, além do resultado da comparação com a Steam. PC e celular mostram em \"Internet e endereços IP\".",
        "Elke storing komt met begin, einde en duur in de cachedatabase van deze pc, samen met de uitkomst van de vergelijking met Steam. Pc en telefoon tonen het onder 'Internet en IP-adressen'.",
        "Każda awaria trafia do bazy pamięci podręcznej tego komputera z początkiem, końcem i czasem trwania oraz wynikiem porównania ze Steam. Komputer i telefon pokazują ją w „Internet i adresy IP”.",
        "Каждый обрыв записывается в базу кэша этого ПК с началом, концом и длительностью, а также с итогом сверки со Steam. ПК и телефон показывают его в разделе «Интернет и IP-адреса».",
        "Кожен обрив записується в базу кешу цього ПК з початком, кінцем і тривалістю, а також із підсумком звірки зі Steam. ПК і телефон показують його в розділі «Інтернет і IP-адреси».",
        "Her kesinti; başlangıcı, bitişi, süresi ve Steam karşılaştırmasının sonucuyla bu PC'nin önbellek veritabanına yazılır. PC ve telefon bunu \"İnternet ve IP adresleri\" altında gösterir.",
        "切断ごとに開始、終了、長さと Steam との照合結果をこの PC のキャッシュデータベースに書き込みます。PC とスマホの「インターネットと IP アドレス」に表示されます。",
        "每次中断都会连同开始、结束、时长以及与 Steam 核对的结果写入这台电脑的缓存数据库。电脑和手机在“网络和 IP 地址”中显示。",
        "每次中斷都會連同開始、結束、時長以及與 Steam 核對的結果寫入這台電腦的快取資料庫。電腦和手機在「網路和 IP 位址」中顯示。",
        "끊김마다 시작, 끝, 길이와 Steam 비교 결과를 이 PC의 캐시 데이터베이스에 기록합니다. PC와 휴대폰의 '인터넷과 IP 주소'에 표시됩니다.",
        "يُكتب كل انقطاع في قاعدة بيانات التخزين المؤقت لهذا الكمبيوتر مع بدايته ونهايته ومدته ونتيجة المقارنة مع Steam. يعرضه الكمبيوتر والهاتف ضمن «الإنترنت وعناوين IP».",
        "हर रुकावट अपनी शुरुआत, अंत, अवधि और Steam से मिलान के नतीजे के साथ इस पीसी के कैश डेटाबेस में लिखी जाती है। पीसी और फ़ोन इसे \"इंटरनेट और IP पते\" में दिखाते हैं।"),
    "net_keep_short": (
        "Also write down short outages without a message", "Auch kurze Ausfälle ohne Meldung aufschreiben", "Noter aussi les coupures brèves sans message", "Anotar también los cortes breves sin aviso",
        "Annota anche le interruzioni brevi senza avviso", "Anotar também quedas curtas sem aviso", "Ook korte storingen zonder melding opschrijven", "Zapisuj też krótkie awarie bez powiadomienia",
        "Записывать и короткие обрывы без уведомления", "Записувати й короткі обриви без сповіщення", "Bildirimsiz kısa kesintileri de kaydet", "通知しない短い切断も記録する", "也记录没有提醒的短暂中断",
        "也記錄沒有提醒的短暫中斷", "알림 없는 짧은 끊김도 기록", "تسجيل الانقطاعات القصيرة دون إشعار أيضًا", "बिना सूचना वाली छोटी रुकावटें भी दर्ज करें"),
    "net_keep_days": (
        "Keep outages for (days)", "Ausfälle aufbewahren (Tage)", "Garder les coupures (jours)", "Conservar los cortes (días)", "Conserva le interruzioni (giorni)", "Guardar as quedas (dias)",
        "Storingen bewaren (dagen)", "Przechowuj awarie (dni)", "Хранить обрывы (дней)", "Зберігати обриви (днів)", "Kesintileri sakla (gün)", "切断の保存期間（日）", "中断记录保留（天）",
        "中斷記錄保留（天）", "끊김 보관 기간(일)", "الاحتفاظ بالانقطاعات (أيام)", "रुकावटें रखें (दिन)"),
    "net_keep_days_hint": (
        "0 = forever. At most the newest 5,000 outages are kept.", "0 = für immer. Höchstens die neuesten 5.000 Ausfälle bleiben.", "0 = toujours. Au plus les 5 000 coupures les plus récentes sont gardées.",
        "0 = siempre. Se conservan como máximo los 5000 cortes más recientes.", "0 = per sempre. Restano al massimo le 5.000 interruzioni più recenti.", "0 = para sempre. Ficam no máximo as 5.000 quedas mais recentes.",
        "0 = altijd. Hooguit de nieuwste 5.000 storingen blijven.", "0 = na zawsze. Zostaje najwyżej 5000 najnowszych awarii.", "0 = всегда. Хранится не больше 5000 последних обрывов.",
        "0 = завжди. Зберігається щонайбільше 5000 останніх обривів.", "0 = süresiz. En fazla en yeni 5.000 kesinti saklanır.", "0 = 無期限。最新の 5,000 件まで保存します。", "0 = 永久。最多保留最新的 5,000 次中断。",
        "0 = 永久。最多保留最新的 5,000 次中斷。", "0 = 계속 보관. 최신 끊김 5,000개까지만 보관합니다.", "0 = دائمًا. يُحفظ أحدث 5000 انقطاع على الأكثر.", "0 = हमेशा। अधिक से अधिक सबसे नई 5,000 रुकावटें रखी जाती हैं।"),
    "net_public_ip": (
        "Look up the address on the internet", "Adresse im Internet ermitteln", "Chercher l'adresse sur internet", "Averiguar la dirección en internet", "Trova l'indirizzo su internet",
        "Descobrir o endereço na internet", "Adres op het internet opzoeken", "Sprawdzaj adres w internecie", "Узнавать адрес в интернете", "Дізнаватися адресу в інтернеті", "İnternetteki adresi öğren",
        "インターネット上のアドレスを調べる", "查询互联网上的地址", "查詢網際網路上的位址", "인터넷 주소 알아보기", "معرفة العنوان على الإنترنت", "इंटरनेट पर पता जानें"),
    "net_public_ip_hint": (
        "Asks Cloudflare from which address this PC comes, and only while somebody looks at the overview on the PC or the phone. Nothing else is sent.",
        "Fragt Cloudflare, von welcher Adresse dieser PC kommt, und zwar nur, wenn jemand die Übersicht am PC oder Handy ansieht. Sonst wird nichts gesendet.",
        "Demande à Cloudflare de quelle adresse vient ce PC, uniquement quand on regarde l'aperçu sur le PC ou le téléphone. Rien d'autre n'est envoyé.",
        "Pregunta a Cloudflare desde qué dirección llega este PC, solo cuando alguien mira el resumen en el PC o el móvil. No se envía nada más.",
        "Chiede a Cloudflare da quale indirizzo arriva questo PC, solo quando qualcuno guarda il riepilogo sul PC o sul telefono. Non viene inviato altro.",
        "Pergunta à Cloudflare de qual endereço este PC vem, só quando alguém olha o resumo no PC ou no celular. Nada mais é enviado.",
        "Vraagt Cloudflare vanaf welk adres deze pc komt, alleen als iemand het overzicht op de pc of telefoon bekijkt. Verder wordt niets verzonden.",
        "Pyta Cloudflare, z jakiego adresu łączy się ten komputer, i tylko wtedy, gdy ktoś ogląda przegląd na komputerze lub telefonie. Nic więcej nie jest wysyłane.",
        "Спрашивает у Cloudflare, с какого адреса приходит этот ПК, и только когда кто-то смотрит обзор на ПК или телефоне. Больше ничего не отправляется.",
        "Питає в Cloudflare, з якої адреси приходить цей ПК, і лише коли хтось дивиться огляд на ПК чи телефоні. Більше нічого не надсилається.",
        "Bu PC'nin hangi adresten geldiğini Cloudflare'e sorar; yalnızca biri PC'de veya telefonda genel bakışa baktığında. Başka bir şey gönderilmez.",
        "この PC がどのアドレスから来ているかを Cloudflare に尋ねます。PC やスマホで一覧を見ているときだけです。ほかには何も送信しません。",
        "向 Cloudflare 询问这台电脑来自哪个地址，仅在有人在电脑或手机上查看概览时进行。不会发送其他内容。", "向 Cloudflare 詢問這台電腦來自哪個位址，僅在有人在電腦或手機上查看概覽時進行。不會傳送其他內容。",
        "이 PC가 어떤 주소에서 오는지 Cloudflare에 묻습니다. PC나 휴대폰에서 개요를 볼 때만 묻고, 다른 것은 보내지 않습니다.",
        "يسأل Cloudflare من أي عنوان يأتي هذا الكمبيوتر، وفقط عندما ينظر أحد إلى النظرة العامة على الكمبيوتر أو الهاتف. لا يُرسل أي شيء آخر.",
        "Cloudflare से पूछता है कि यह पीसी किस पते से आता है, केवल तब जब कोई पीसी या फ़ोन पर यह सूची देखता है। और कुछ नहीं भेजा जाता।"),
    "net_hist_all": (
        "Show all", "Alle zeigen", "Tout afficher", "Mostrar todo", "Mostra tutto", "Mostrar tudo", "Alles tonen", "Pokaż wszystkie", "Показать все", "Показати всі", "Tümünü göster", "すべて表示", "全部显示",
        "全部顯示", "모두 보기", "عرض الكل", "सब दिखाएँ"),
    "net_hist_clear": (
        "Clear history", "Verlauf löschen", "Effacer l'historique", "Borrar historial", "Cancella cronologia", "Apagar histórico", "Geschiedenis wissen", "Wyczyść historię", "Очистить историю",
        "Очистити історію", "Geçmişi temizle", "履歴を消去", "清除历史", "清除歷史", "기록 지우기", "مسح السجل", "इतिहास मिटाएँ"),
    "net_hist_sure": (
        "Delete all written down outages? They cannot be brought back.", "Alle aufgeschriebenen Ausfälle löschen? Sie lassen sich nicht zurückholen.", "Supprimer toutes les coupures notées ? Elles ne pourront pas être récupérées.",
        "¿Borrar todos los cortes anotados? No se pueden recuperar.", "Eliminare tutte le interruzioni annotate? Non si possono recuperare.", "Apagar todas as quedas anotadas? Não dá para recuperá-las.",
        "Alle opgeschreven storingen verwijderen? Ze zijn niet terug te halen.", "Usunąć wszystkie zapisane awarie? Nie da się ich przywrócić.", "Удалить все записанные обрывы? Вернуть их будет нельзя.",
        "Видалити всі записані обриви? Повернути їх буде неможливо.", "Kayıtlı tüm kesintiler silinsin mi? Geri getirilemezler.", "記録した切断をすべて削除しますか？元に戻せません。", "删除所有中断记录？删除后无法恢复。",
        "刪除所有中斷記錄？刪除後無法復原。", "기록된 끊김을 모두 삭제할까요? 되돌릴 수 없습니다.", "حذف جميع الانقطاعات المسجلة؟ لا يمكن استعادتها.", "दर्ज सभी रुकावटें हटाएँ? उन्हें वापस नहीं लाया जा सकता।"),
    "net_ip_refresh": (
        "Look again", "Neu ermitteln", "Chercher à nouveau", "Volver a buscar", "Cerca di nuovo", "Procurar de novo", "Opnieuw opzoeken", "Sprawdź ponownie", "Узнать заново", "Дізнатися знову",
        "Yeniden bak", "再確認", "重新查询", "重新查詢", "다시 확인", "تحقق مجددًا", "फिर से देखें"),
    "net_ip_at": (
        "as of {time}", "Stand {time}", "état du {time}", "a fecha de {time}", "aggiornato al {time}", "em {time}", "stand {time}", "stan z {time}", "на {time}", "станом на {time}", "{time} itibarıyla",
        "{time} 時点", "截至 {time}", "截至 {time}", "{time} 기준", "بتاريخ {time}", "{time} तक"),
    "net_ip_phones": (
        "Phones appear here as soon as their app (v5.2.3 or newer) was opened once.", "Handys stehen hier, sobald ihre App (ab v5.2.3) einmal geöffnet war.",
        "Les téléphones apparaissent ici dès que leur app (v5.2.3 ou plus récente) a été ouverte une fois.", "Los móviles aparecen aquí en cuanto se abre una vez su app (v5.2.3 o posterior).",
        "I telefoni compaiono qui appena la loro app (v5.2.3 o successiva) è stata aperta una volta.", "Os celulares aparecem aqui assim que o app deles (v5.2.3 ou mais novo) for aberto uma vez.",
        "Telefoons staan hier zodra hun app (v5.2.3 of nieuwer) één keer geopend is.", "Telefony pojawią się tu, gdy ich aplikacja (v5.2.3 lub nowsza) zostanie raz otwarta.",
        "Телефоны появятся здесь, как только их приложение (v5.2.3 или новее) один раз откроют.", "Телефони з'являться тут, щойно їхній застосунок (v5.2.3 або новіший) один раз відкриють.",
        "Telefonlar, uygulamaları (v5.2.3 veya daha yeni) bir kez açılınca burada görünür.", "スマホはアプリ（v5.2.3 以降）を一度開くとここに表示されます。", "手机应用（v5.2.3 或更新）打开一次后，手机就会显示在这里。",
        "手機應用程式（v5.2.3 或更新）開啟一次後，手機就會顯示在這裡。", "휴대폰은 앱(v5.2.3 이상)을 한 번 열면 여기에 나타납니다.", "تظهر الهواتف هنا بمجرد فتح تطبيقها (v5.2.3 أو أحدث) مرة واحدة.",
        "फ़ोन यहाँ तब दिखते हैं जब उनका ऐप (v5.2.3 या नया) एक बार खोला गया हो।"),
    "cache_name_net_history": (
        "Internet outages", "Internet-Ausfälle", "Pannes d'internet", "Cortes de internet", "Interruzioni di internet", "Quedas da internet", "Internetstoringen", "Awarie internetu", "Обрывы интернета",
        "Обриви інтернету", "İnternet kesintileri", "インターネットの切断", "网络中断", "網路中斷", "인터넷 끊김", "انقطاعات الإنترنت", "इंटरनेट रुकावटें"),
    "cache_desc_net_history": (
        "When this PC had no internet and for how long, and the last IP addresses of the paired phones. It only exists here, so \"Refresh\" changes nothing and deleting it is final.",
        "Wann dieser PC kein Internet hatte und wie lange, dazu die letzten IP-Adressen der gekoppelten Handys. Es gibt ihn nur hier: „Aktualisieren“ ändert nichts, und Löschen ist endgültig.",
        "Quand ce PC n'avait pas internet et combien de temps, avec les dernières adresses IP des téléphones associés. Il n'existe qu'ici : « Actualiser » ne change rien et le supprimer est définitif.",
        "Cuándo se quedó sin internet este PC y cuánto tiempo, y las últimas direcciones IP de los móviles vinculados. Solo existe aquí: «Actualizar» no cambia nada y borrarlo es definitivo.",
        "Quando questo PC era senza internet e per quanto, più gli ultimi indirizzi IP dei telefoni abbinati. Esiste solo qui: «Aggiorna» non cambia nulla ed eliminarlo è definitivo.",
        "Quando este PC ficou sem internet e por quanto tempo, e os últimos endereços IP dos celulares pareados. Só existe aqui: \"Atualizar\" não muda nada, e apagar é definitivo.",
        "Wanneer deze pc geen internet had en hoelang, plus de laatste IP-adressen van de gekoppelde telefoons. Het bestaat alleen hier: 'Vernieuwen' verandert niets en verwijderen is definitief.",
        "Kiedy ten komputer nie miał internetu i jak długo, oraz ostatnie adresy IP sparowanych telefonów. Istnieje tylko tutaj: „Odśwież” nic nie zmienia, a usunięcie jest ostateczne.",
        "Когда на этом ПК не было интернета и как долго, а также последние IP-адреса привязанных телефонов. Хранится только здесь: «Обновить» ничего не меняет, а удаление окончательное.",
        "Коли на цьому ПК не було інтернету і як довго, а також останні IP-адреси прив'язаних телефонів. Зберігається лише тут: «Оновити» нічого не змінює, а видалення остаточне.",
        "Bu PC'nin ne zaman ve ne kadar süre internetsiz kaldığı ve eşleştirilen telefonların son IP adresleri. Yalnızca burada bulunur: \"Yenile\" bir şey değiştirmez, silmek kalıcıdır.",
        "この PC がいつ、どのくらいインターネットに接続できなかったかと、ペアリング済みスマホの最後の IP アドレスです。ここにしかないため、「更新」しても何も変わらず、削除すると元に戻せません。",
        "这台电脑何时断网、断了多久，以及已配对手机的最近 IP 地址。它只存在于此：“刷新”不会改变任何内容，删除后无法恢复。",
        "這台電腦何時斷網、斷了多久，以及已配對手機的最近 IP 位址。它只存在於此：「重新整理」不會改變任何內容，刪除後無法復原。",
        "이 PC가 언제 얼마나 인터넷이 끊겼는지와 연결된 휴대폰의 마지막 IP 주소입니다. 여기에만 있으므로 '새로 고침'은 아무것도 바꾸지 않으며 삭제하면 되돌릴 수 없습니다.",
        "متى كان هذا الكمبيوتر دون إنترنت وكم طال ذلك، وآخر عناوين IP للهواتف المقترنة. لا يوجد إلا هنا: «تحديث» لا يغيّر شيئًا، والحذف نهائي.",
        "इस पीसी पर कब और कितनी देर इंटरनेट नहीं था, और जोड़े गए फ़ोनों के आखिरी IP पते। यह केवल यहीं है: \"ताज़ा करें\" से कुछ नहीं बदलता और हटाना अंतिम है।"),
}

PHONE = ("net_group", "net_read", "net_hist", "net_hist_none", "net_hist_count", "net_hist_total", "net_hist_long", "net_hist_off", "net_hist_all",
         "net_res_good", "net_res_partly", "net_res_unsure", "net_res_checking", "net_ip_title", "net_ip_pc", "net_ip_phone", "net_ip_wifi",
         "net_ip_lan", "net_ip_home", "net_ip_mobile", "net_ip_vpn", "net_ip_tailscale", "net_ip_other", "net_ip_public", "net_ip_hint",
         "net_ip_none", "net_ip_copied", "net_ip_ask", "net_ip_share", "net_old_pc")
