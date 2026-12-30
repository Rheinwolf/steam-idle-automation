"""Copies the texts about the games that are no longer for sale from the desktop app into the tables of the phone apps (v3.4.7).

Run:  PYTHONPATH=src python packaging/gone_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"go_title": "gone_title", "go_hint": "gone_hint", "go_look": "trophy_look", "go_reading": "trophy_reading", "go_progress": "trophy_progress", "go_at": "trophy_at", "go_never": "trophy_never",
        "go_empty": "trophy_empty", "go_sum": "gone_sum", "go_waiting": "gone_waiting", "go_since": "gone_col_since", "go_before": "gone_before", "go_wish": "gone_wish",
        "go_show_all": "gone_show_all", "go_show_news": "gone_show_news", **{f"go_state_{x}": f"gone_state_{x}" for x in ("unsold", "page", "region", "back")},
        "go_err_nogames": "trophy_err_games", "go_err_net": "lv_err_net", "go_err_limit": "trophy_err_limit", "go_err_changed": "gone_err_changed"}
ORDER = {"go_progress": ("done", "total"), "go_sum": ("n", "all")}
# only on the phone, in the order of LANGS
PHONE = {
    "go_phone": (
        "Your PC asks Steam and sends the list. This phone saves none of it.",
        "Dein PC fragt Steam und schickt die Liste. Dieses Handy speichert nichts davon.",
        "Ton PC interroge Steam et envoie la liste. Ce téléphone n'enregistre rien.",
        "Tu PC pregunta a Steam y envía la lista. Este móvil no guarda nada.",
        "Il tuo PC chiede a Steam e invia l'elenco. Questo telefono non salva nulla.",
        "Seu PC consulta a Steam e envia a lista. Este celular não guarda nada disso.",
        "Je pc vraagt het aan Steam en stuurt de lijst. Deze telefoon slaat er niets van op.",
        "Twój PC pyta Steam i wysyła listę. Ten telefon nic z tego nie zapisuje.",
        "ПК запрашивает Steam и присылает список. Этот телефон ничего не сохраняет.",
        "ПК запитує Steam і надсилає список. Цей телефон нічого не зберігає.",
        "Bilgisayarın Steam'e sorar ve listeyi gönderir. Bu telefon hiçbirini saklamaz.",
        "PC が Steam に問い合わせて一覧を送ります。このスマホには保存されません。",
        "电脑向 Steam 查询并发来列表。这部手机不会保存。",
        "電腦向 Steam 查詢並傳來清單。這支手機不會儲存。",
        "PC가 Steam에 물어보고 목록을 보냅니다. 이 휴대폰은 저장하지 않습니다.",
        "يسأل حاسوبك Steam ويرسل القائمة. لا يحفظ هذا الهاتف شيئًا منها.",
        "आपका PC Steam से पूछता है और सूची भेजता है। यह फ़ोन इनमें से कुछ नहीं सहेजता।"),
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
