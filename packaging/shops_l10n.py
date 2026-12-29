"""Copies the texts about games from other shops from the desktop app into the tables of the phone apps (v3.5.6).

Run:  PYTHONPATH=src python packaging/shops_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"os_title": "shops_title", "os_hint": "shops_hint", "os_look": "shops_look", "os_reading": "shops_reading", "os_at": "trophy_at", "os_never": "shops_never", "os_failed": "shops_failed",
        "os_empty": "trophy_empty", "os_sum": "shops_sum", "os_library": "shops_match_steam", "os_wish": "gone_wish", "os_maybe": "shops_maybe", "os_here": "shops_col_here", "os_show_all": "gone_show_all",
        **{f"os_show_{x}": f"shops_show_{x}" for x in ("steam", "wish", "only", "twice", "here")}, **{f"os_state_{x}": f"shops_state_{x}" for x in ("ok", "missing", "broken")}}
ORDER = {"os_sum": ("n", "double", "wish")}
# only on the phone, in the order of LANGS
PHONE = {
    "os_phone": (
        "Your PC reads the files and sends the list. This phone saves none of it.",
        "Dein PC liest die Dateien und schickt die Liste. Dieses Handy speichert nichts davon.",
        "Ton PC lit les fichiers et envoie la liste. Ce téléphone n'enregistre rien.",
        "Tu PC lee los archivos y envía la lista. Este móvil no guarda nada.",
        "Il tuo PC legge i file e invia l'elenco. Questo telefono non salva nulla.",
        "Seu PC lê os arquivos e envia a lista. Este celular não guarda nada disso.",
        "Je pc leest de bestanden en stuurt de lijst. Deze telefoon slaat er niets van op.",
        "Twój PC czyta pliki i wysyła listę. Ten telefon nic z tego nie zapisuje.",
        "ПК читает файлы и присылает список. Этот телефон ничего не сохраняет.",
        "ПК читає файли й надсилає список. Цей телефон нічого не зберігає.",
        "Bilgisayarın dosyaları okur ve listeyi gönderir. Bu telefon hiçbirini saklamaz.",
        "PC がファイルを読み取って一覧を送ります。このスマホには保存されません。",
        "电脑读取文件并发来列表。这部手机不会保存。",
        "電腦讀取檔案並傳來清單。這支手機不會儲存。",
        "PC가 파일을 읽고 목록을 보냅니다. 이 휴대폰은 저장하지 않습니다.",
        "يقرأ حاسوبك الملفات ويرسل القائمة. لا يحفظ هذا الهاتف شيئًا منها.",
        "आपका PC फ़ाइलें पढ़ता है और सूची भेजता है। यह फ़ोन इनमें से कुछ नहीं सहेजता।"),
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
