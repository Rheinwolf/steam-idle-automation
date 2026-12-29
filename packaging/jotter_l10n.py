"""Copies the texts about the game notes from the desktop app into the tables of the phone apps (v3.5.5).

Run:  PYTHONPATH=src python packaging/jotter_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {**{f"jo_{x}": f"jot_{x}" for x in ("title", "hint", "empty", "sum", "sum_rated", "show_noted", "show_pinned", "show_rated", "show_open", "text", "no_rating", "pin", "date", "clear", "letters")},
        "jo_show_all": "gone_show_all", "jo_note": "jot_col_note", "jo_rating": "jot_col_rating", "jo_at": "jot_col_at", "jo_state": "pile_col_state", "jo_auto": "pile_state_auto"}
ORDER = {"jo_sum_rated": ("n", "rating"), "jo_letters": ("n", "max")}
# only on the phone, in the order of LANGS
PHONE = {
    "jo_phone": (
        "Your notes are on your PC. This phone shows them and saves none of them.",
        "Deine Notizen liegen auf deinem PC. Dieses Handy zeigt sie und speichert nichts davon.",
        "Tes notes sont sur ton PC. Ce téléphone les affiche et n'en enregistre aucune.",
        "Tus notas están en tu PC. Este móvil las muestra y no guarda ninguna.",
        "Le tue note sono sul tuo PC. Questo telefono le mostra e non ne salva nessuna.",
        "Suas notas ficam no seu PC. Este celular mostra e não guarda nenhuma.",
        "Je notities staan op je pc. Deze telefoon toont ze en slaat er niets van op.",
        "Twoje notatki są na komputerze. Ten telefon je pokazuje i niczego nie zapisuje.",
        "Заметки лежат на вашем ПК. Телефон только показывает их и ничего не сохраняет.",
        "Нотатки лежать на вашому ПК. Телефон лише показує їх і нічого не зберігає.",
        "Notların bilgisayarında durur. Bu telefon onları gösterir, hiçbirini saklamaz.",
        "メモは PC にあります。このスマホは表示するだけで、保存しません。",
        "笔记保存在电脑上。这部手机只显示，不保存。",
        "筆記保存在電腦上。這支手機只顯示，不儲存。",
        "메모는 PC에 있습니다. 이 휴대폰은 보여 주기만 하고 저장하지 않습니다.",
        "ملاحظاتك محفوظة على حاسوبك. يعرضها هذا الهاتف ولا يحفظ شيئًا منها.",
        "आपके नोट आपके PC पर हैं। यह फ़ोन उन्हें दिखाता है, सहेजता कुछ नहीं।"),
    "jo_failed": (
        "The PC did not save this. Your text is still here: copy it before you open the note again.",
        "Der PC hat das nicht gespeichert. Dein Text steht noch hier: Kopiere ihn, bevor du die Notiz neu öffnest.",
        "Le PC n'a pas enregistré. Ton texte est encore là : copie-le avant de rouvrir la note.",
        "El PC no lo ha guardado. Tu texto sigue aquí: cópialo antes de volver a abrir la nota.",
        "Il PC non ha salvato. Il tuo testo è ancora qui: copialo prima di riaprire la nota.",
        "O PC não salvou. Seu texto continua aqui: copie antes de abrir a nota de novo.",
        "De pc heeft dit niet opgeslagen. Je tekst staat er nog: kopieer hem voordat je de notitie opnieuw opent.",
        "Komputer tego nie zapisał. Twój tekst nadal tu jest: skopiuj go, zanim otworzysz notatkę ponownie.",
        "ПК не сохранил это. Текст ещё здесь: скопируйте его, прежде чем открыть заметку заново.",
        "ПК не зберіг це. Текст ще тут: скопіюйте його, перш ніж відкрити нотатку знову.",
        "Bilgisayar bunu kaydetmedi. Metnin hâlâ burada: notu yeniden açmadan önce kopyala.",
        "PC が保存できませんでした。入力した文はまだ残っています。メモを開き直す前にコピーしてください。",
        "电脑没有保存。你的文字还在这里：重新打开笔记前请先复制。",
        "電腦沒有儲存。你的文字還在這裡：重新開啟筆記前請先複製。",
        "PC가 저장하지 않았습니다. 쓴 글은 아직 여기 있습니다. 메모를 다시 열기 전에 복사하세요.",
        "لم يحفظ الحاسوب هذا. نصك ما زال هنا: انسخه قبل فتح الملاحظة من جديد.",
        "PC ने इसे सहेजा नहीं। आपका लिखा अभी यहीं है: नोट दोबारा खोलने से पहले इसे कॉपी कर लें।"),
    "jo_demo_1": (
        "Stopped at the bridge with the two guards.\nNext: find the key in the cellar.",
        "Aufgehört an der Brücke mit den zwei Wachen.\nAls Nächstes: den Schlüssel im Keller suchen.",
        "Arrêté au pont avec les deux gardes.\nEnsuite : trouver la clé dans la cave.",
        "Me quedé en el puente con los dos guardias.\nLuego: buscar la llave en el sótano.",
        "Fermo al ponte con le due guardie.\nPoi: trovare la chiave in cantina.",
        "Parei na ponte com os dois guardas.\nDepois: achar a chave no porão.",
        "Gestopt bij de brug met de twee wachters.\nHierna: de sleutel in de kelder zoeken.",
        "Skończyłem przy moście z dwoma strażnikami.\nDalej: znaleźć klucz w piwnicy.",
        "Остановка у моста с двумя стражниками.\nДальше: найти ключ в подвале.",
        "Зупинка біля мосту з двома вартовими.\nДалі: знайти ключ у підвалі.",
        "İki muhafızlı köprüde kaldım.\nSırada: bodrumdaki anahtarı bulmak.",
        "衛兵が2人いる橋で中断。\n次は地下室の鍵を探す。",
        "停在有两个守卫的桥边。\n接下来：找地下室的钥匙。",
        "停在有兩個守衛的橋邊。\n接下來：找地下室的鑰匙。",
        "경비병 둘이 있는 다리에서 멈춤.\n다음: 지하실에서 열쇠 찾기.",
        "توقفت عند الجسر مع الحارسين.\nالتالي: العثور على المفتاح في القبو.",
        "दो पहरेदारों वाले पुल पर रुका।\nआगे: तहखाने में चाबी ढूँढनी है।"),
    "jo_demo_2": (
        "Save before the boss. I mean it.", "Vor dem Boss speichern. Wirklich.", "Sauvegarder avant le boss. Vraiment.", "Guardar antes del jefe. En serio.", "Salvare prima del boss. Davvero.",
        "Salvar antes do chefe. Sério.", "Opslaan vóór de eindbaas. Echt.", "Zapisać grę przed bossem. Serio.", "Сохраниться перед боссом. Серьёзно.", "Зберегтися перед босом. Серйозно.",
        "Boss'tan önce kaydet. Ciddiyim.", "ボスの前にセーブ。絶対に。", "打首领前先存档。真的。", "打頭目前先存檔。真的。", "보스 전에 저장. 진심으로.", "احفظ قبل الزعيم. أنا جاد.", "बॉस से पहले सेव करना। सच में।"),
    "jo_demo_3": (
        "Finished. The ending makes no sense, the goats were great.", "Durchgespielt. Das Ende ergibt keinen Sinn, die Ziegen waren toll.", "Terminé. La fin n'a aucun sens, les chèvres étaient géniales.",
        "Terminado. El final no tiene sentido, las cabras eran geniales.", "Finito. Il finale non ha senso, le capre erano fantastiche.", "Zerado. O final não faz sentido, as cabras eram ótimas.",
        "Uitgespeeld. Het einde slaat nergens op, de geiten waren geweldig.", "Ukończone. Zakończenie bez sensu, kozy świetne.", "Пройдено. Концовка без смысла, зато козы отличные.",
        "Пройдено. Кінцівка без сенсу, зате кози чудові.", "Bitti. Sonu saçma ama keçiler harikaydı.", "クリア。結末は意味不明、ヤギは最高。", "通关了。结局莫名其妙，山羊很棒。", "破關了。結局莫名其妙，山羊很棒。",
        "클리어. 결말은 말이 안 되지만 염소는 최고.", "أنهيتها. النهاية بلا معنى، لكن الماعز كان رائعًا.", "पूरा हुआ। अंत समझ से परे, बकरियाँ शानदार थीं।"),
}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    if path.stem not in LANGS:        # languages after v3.6.2 have their texts in the .tsv file only
        continue
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in (*KEYS, *PHONE)]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].replace("%", "%%")
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    lines += [key + "\t" + row[LANGS.index(path.stem)].replace("\n", " ") for key, row in PHONE.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
