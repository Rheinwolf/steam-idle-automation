"""Copies the texts about the screenshots from the desktop app into the tables of the phone apps (v3.3.8).

Run:  PYTHONPATH=src python packaging/shot_guard_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"sh_title": "med_tab_shots", "sh_off": "ssg_off", "sh_show_all": "asv_show_all", "sh_show_open": "ssg_show_open", "sh_show_saved": "ssg_show_saved", "sh_count": "ssg_count", "sh_kept": "ssg_kept",
        "sh_none": "ssg_none", "sh_now": "ssg_now", "sh_running": "ssg_running", "sh_result": "ssg_result", "sh_problems": "asv_problems", "sh_sum": "ssg_sum",
        "sh_err_nosteam": "save_no_steam", "sh_err_account": "med_err_target"}
ORDER = {"sh_count": ("n", "saved"), "sh_result": ("n", "size"), "sh_sum": ("shots", "saved")}
# only on the phone, in the order of LANGS
PHONE = {
    "sh_on": (
        "Your PC copies new screenshots by itself.", "Dein PC kopiert neue Screenshots von selbst.", "Ton PC copie les nouvelles captures tout seul.", "Tu PC copia solo las capturas nuevas.", "Il tuo PC copia da solo i nuovi screenshot.", "Seu PC copia sozinho as novas capturas.",
        "Je pc kopieert nieuwe screenshots vanzelf.", "Twój PC sam kopiuje nowe zrzuty ekranu.", "Ваш ПК сам копирует новые скриншоты.", "Ваш ПК сам копіює нові знімки.", "PC'n yeni ekran görüntülerini kendisi kopyalar.", "PC が新しいスクリーンショットを自動でコピーします。",
        "电脑会自动复制新截图。", "電腦會自動複製新的螢幕擷圖。", "PC가 새 스크린샷을 알아서 복사합니다.", "ينسخ حاسوبك اللقطات الجديدة من تلقاء نفسه.", "आपका PC नए स्क्रीनशॉट खुद कॉपी करता है।"),
    "sh_err_full": (
        "The drive for the copies is almost full, so nothing more is copied.", "Das Laufwerk für die Kopien ist fast voll, deshalb wird nichts mehr kopiert.", "Le disque des copies est presque plein, donc plus rien n'est copié.", "La unidad de las copias está casi llena, así que no se copia nada más.",
        "L'unità delle copie è quasi piena, quindi non viene copiato altro.", "A unidade das cópias está quase cheia, por isso nada mais é copiado.", "De schijf voor de kopieën is bijna vol, dus er wordt niets meer gekopieerd.", "Dysk na kopie jest prawie pełny, więc nic więcej nie jest kopiowane.",
        "Диск для копий почти заполнен, поэтому больше ничего не копируется.", "Диск для копій майже заповнений, тому більше нічого не копіюється.", "Kopyaların sürücüsü neredeyse dolu, bu yüzden artık kopyalanmıyor.", "コピー先のドライブの空きがほとんどないため、これ以上コピーしません。",
        "存放副本的驱动器快满了，因此不再复制。", "存放副本的磁碟機快滿了，因此不再複製。", "복사본 드라이브가 거의 차서 더 이상 복사하지 않습니다.", "قرص النسخ ممتلئ تقريبًا، لذلك لا يُنسخ المزيد.", "कॉपियों की ड्राइव लगभग भर गई है, इसलिए और कुछ कॉपी नहीं होता।"),
    "sh_err_failed": (
        "The screenshots could not be copied. The log on the PC says why.", "Die Screenshots konnten nicht kopiert werden. Warum, steht im Protokoll am PC.", "Les captures n'ont pas pu être copiées. Le journal du PC dit pourquoi.", "No se pudieron copiar las capturas. El registro del PC dice por qué.",
        "Impossibile copiare gli screenshot. Il registro del PC dice perché.", "Não foi possível copiar as capturas. O registro do PC diz por quê.", "De screenshots konden niet worden gekopieerd. Het logboek op de pc zegt waarom.", "Nie udało się skopiować zrzutów. Powód podaje dziennik na PC.",
        "Не удалось скопировать скриншоты. Причина указана в журнале на ПК.", "Не вдалося скопіювати знімки. Причину вказано в журналі на ПК.", "Ekran görüntüleri kopyalanamadı. Nedeni PC'deki günlükte.", "スクリーンショットをコピーできませんでした。理由は PC のログにあります。",
        "无法复制截图。原因见电脑上的日志。", "無法複製擷圖。原因見電腦上的記錄。", "스크린샷을 복사할 수 없습니다. 이유는 PC의 로그에 있습니다.", "تعذّر نسخ اللقطات. السبب مذكور في سجل الحاسوب.", "स्क्रीनशॉट कॉपी नहीं हो सके। कारण PC के लॉग में है।"),
    "sh_phone": (
        "Only names, numbers, dates and sizes come from your PC. Small pictures can be allowed on the PC, under “Phone remote”.",
        "Vom PC kommen nur Namen, Anzahl, Datum und Größe. Kleine Vorschaubilder kannst du am PC unter „Handy-Fernbedienung“ erlauben.",
        "Seuls les noms, les nombres, les dates et les tailles viennent de ton PC. Tu peux autoriser les miniatures sur le PC, dans « Télécommande mobile ».",
        "De tu PC solo llegan nombres, cantidades, fechas y tamaños. Puedes permitir las miniaturas en el PC, en «Mando desde el móvil».",
        "Dal PC arrivano solo nomi, numeri, date e dimensioni. Le miniature si possono consentire sul PC, in “Telecomando dal telefono”.",
        "Do PC vêm só nomes, quantidades, datas e tamanhos. As miniaturas podem ser permitidas no PC, em “Controle pelo celular”.",
        "Van je pc komen alleen namen, aantallen, datums en groottes. Kleine voorbeelden kun je op de pc toestaan, bij ‘Telefoonbediening’.",
        "Z komputera przychodzą tylko nazwy, liczby, daty i rozmiary. Miniatury możesz dopuścić na PC, w „Pilot w telefonie”.",
        "С ПК приходят только названия, количество, даты и размеры. Миниатюры можно разрешить на ПК, в разделе «Пульт в телефоне».",
        "З ПК надходять лише назви, кількість, дати й розміри. Мініатюри можна дозволити на ПК, у розділі «Пульт у телефоні».",
        "Bilgisayarından yalnızca adlar, sayılar, tarihler ve boyutlar gelir. Küçük resimlere bilgisayarda, “Telefonda kumanda” bölümünde izin verebilirsin.",
        "PC から届くのは名前、枚数、日時、サイズだけです。縮小画像は PC の「スマホのリモコン」で許可できます。",
        "电脑只会发来名称、数量、日期和大小。可以在电脑的“手机遥控”中允许缩略图。", "電腦只會傳來名稱、數量、日期和大小。可以在電腦的「手機遙控」中允許縮圖。",
        "PC에서는 이름, 개수, 날짜, 크기만 옵니다. 미리보기는 PC의 “휴대폰 리모컨”에서 허용할 수 있습니다.",
        "لا يأتي من حاسوبك سوى الأسماء والأعداد والتواريخ والأحجام. يمكنك السماح بالصور المصغّرة على الحاسوب ضمن “التحكم عن بُعد بالهاتف”.",
        "आपके PC से केवल नाम, संख्या, तारीख़ें और आकार आते हैं। छोटे चित्र PC पर “फ़ोन रिमोट” में चालू किए जा सकते हैं।"),
    "sh_phone_pics": (
        "Only small pictures come from your PC, over the encrypted line, and this phone does not store them. The large ones stay on the PC.",
        "Vom PC kommen nur kleine Vorschaubilder, über die verschlüsselte Leitung, und dieses Handy speichert sie nicht. Die großen bleiben am PC.",
        "Seules de petites miniatures viennent de ton PC, par la liaison chiffrée, et ce téléphone ne les enregistre pas. Les grandes images restent sur le PC.",
        "De tu PC solo llegan miniaturas, por la conexión cifrada, y este móvil no las guarda. Las imágenes grandes se quedan en el PC.",
        "Dal PC arrivano solo miniature, tramite la connessione cifrata, e questo telefono non le salva. Le immagini grandi restano sul PC.",
        "Do PC vêm só miniaturas, pela conexão criptografada, e este celular não as guarda. As imagens grandes ficam no PC.",
        "Van je pc komen alleen kleine voorbeelden, via de versleutelde verbinding, en deze telefoon slaat ze niet op. De grote blijven op de pc.",
        "Z komputera przychodzą tylko miniatury, przez szyfrowane połączenie, a ten telefon ich nie zapisuje. Duże obrazy zostają na PC.",
        "С ПК приходят только миниатюры, по зашифрованному каналу, и этот телефон их не сохраняет. Большие картинки остаются на ПК.",
        "З ПК надходять лише мініатюри, зашифрованим каналом, і цей телефон їх не зберігає. Великі знімки лишаються на ПК.",
        "Bilgisayarından yalnızca küçük resimler, şifreli bağlantıyla gelir ve bu telefon onları saklamaz. Büyükleri bilgisayarda kalır.",
        "PC から届くのは縮小画像だけです。暗号化された接続を使い、このスマホには保存されません。大きな画像は PC に残ります。",
        "电脑只会通过加密连接发来小预览图，这部手机不会保存。大图留在电脑上。", "電腦只會透過加密連線傳來小預覽圖，這支手機不會儲存。大圖留在電腦上。",
        "PC에서는 작은 미리보기만 암호화된 연결로 오며 이 휴대폰은 저장하지 않습니다. 큰 사진은 PC에 남습니다.",
        "لا تأتي من حاسوبك سوى صور مصغّرة عبر الاتصال المشفّر، ولا يحفظها هذا الهاتف. تبقى الصور الكبيرة على الحاسوب.",
        "आपके PC से केवल छोटे चित्र एन्क्रिप्टेड कनेक्शन से आते हैं और यह फ़ोन उन्हें सहेजता नहीं। बड़े चित्र PC पर ही रहते हैं।"),
    "sh_no_pics": (
        "Your PC keeps the pictures to itself. You can allow small ones there, under “Phone remote”.", "Dein PC behält die Bilder für sich. Kleine Vorschaubilder kannst du dort unter „Handy-Fernbedienung“ erlauben.", "Ton PC garde les images pour lui. Tu peux y autoriser les miniatures, dans « Télécommande mobile ».",
        "Tu PC se guarda las imágenes. Allí puedes permitir miniaturas, en «Mando desde el móvil».", "Il tuo PC tiene le immagini per sé. Lì puoi consentire le miniature, in “Telecomando dal telefono”.", "Seu PC guarda as imagens para si. Lá você pode permitir miniaturas, em “Controle pelo celular”.",
        "Je pc houdt de afbeeldingen voor zichzelf. Kleine voorbeelden kun je daar toestaan, bij ‘Telefoonbediening’.", "Twój PC zachowuje obrazy dla siebie. Miniatury możesz tam dopuścić, w „Pilot w telefonie”.", "ПК оставляет картинки у себя. Миниатюры можно разрешить там, в разделе «Пульт в телефоне».",
        "ПК лишає знімки в себе. Мініатюри можна дозволити там, у розділі «Пульт у телефоні».", "Bilgisayarın resimleri kendine saklıyor. Küçük resimlere orada, “Telefonda kumanda” bölümünde izin verebilirsin.", "PC は画像を送りません。縮小画像は PC の「スマホのリモコン」で許可できます。",
        "电脑不会发送图片。可以在电脑的“手机遥控”中允许缩略图。", "電腦不會傳送圖片。可以在電腦的「手機遙控」中允許縮圖。", "PC는 사진을 보내지 않습니다. 미리보기는 PC의 “휴대폰 리모컨”에서 허용할 수 있습니다.", "يحتفظ حاسوبك بالصور لنفسه. يمكنك السماح بالصور المصغّرة هناك ضمن “التحكم عن بُعد بالهاتف”.",
        "आपका PC चित्र अपने पास रखता है। छोटे चित्र वहीं “फ़ोन रिमोट” में चालू किए जा सकते हैं।"),
}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    if path.stem not in LANGS:        # languages after v3.6.2 have their texts in the .tsv file only
        continue
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in (*KEYS, *PHONE)]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    lines += [key + "\t" + row[LANGS.index(path.stem)] for key, row in PHONE.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
