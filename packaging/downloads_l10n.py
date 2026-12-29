"""Copies the texts about Steam's downloads from the desktop app into the tables of the phone apps (v3.4.6).

Run:  PYTHONPATH=src python packaging/downloads_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {f"dn_{x}": f"dl_{x}" for x in (
    "title", "look", "failed", "none", "open", "of", "left", "off", "wait", "way_on", "way_until", "way_now", "way_stop", "held_now", "rule_yes", "rule_no", "rule_hours", "rule_limit", "done_sum", "done_none",
    "state_running", "state_unpacking", "state_held", "state_waiting", "state_paused", "planned", "install", "update")}
ORDER = {"dn_of": ("have", "need"), "dn_rule_hours": ("start", "end"), "dn_done_sum": ("n", "size", "name", "big")}
# only on the phone, in the order of LANGS
PHONE = {
    "dn_phone": (
        "Your PC sends the names and sizes of what Steam loads and has loaded. This phone saves none of it.",
        "Dein PC schickt die Namen und Größen von dem, was Steam lädt und geladen hat. Dieses Handy speichert nichts davon.",
        "Ton PC envoie les noms et les tailles de ce que Steam télécharge et a téléchargé. Ce téléphone n'en enregistre rien.",
        "Tu PC envía los nombres y tamaños de lo que Steam descarga y ha descargado. Este móvil no guarda nada.",
        "Il tuo PC invia nomi e dimensioni di ciò che Steam scarica e ha scaricato. Questo telefono non salva nulla.",
        "Seu PC envia os nomes e tamanhos do que a Steam baixa e já baixou. Este celular não guarda nada disso.",
        "Je pc stuurt de namen en groottes van wat Steam downloadt en heeft gedownload. Deze telefoon slaat er niets van op.",
        "Twój PC wysyła nazwy i rozmiary tego, co Steam pobiera i pobrał. Ten telefon nic z tego nie zapisuje.",
        "ПК присылает названия и размеры того, что Steam загружает и уже загрузил. Этот телефон ничего не сохраняет.",
        "ПК надсилає назви та розміри того, що Steam завантажує і вже завантажив. Цей телефон нічого не зберігає.",
        "Bilgisayarın, Steam'in indirdiği ve indirmiş olduğu şeylerin adlarını ve boyutlarını gönderir. Bu telefon hiçbirini saklamaz.",
        "PC から届くのは、Steam がダウンロード中のものとダウンロード済みのものの名前とサイズです。このスマホには保存されません。",
        "电脑会发来 Steam 正在下载和已经下载的内容的名称与大小。这部手机不会保存。",
        "電腦會傳來 Steam 正在下載和已經下載的內容的名稱與大小。這支手機不會儲存。",
        "PC는 Steam이 다운로드 중이거나 다운로드한 항목의 이름과 크기를 보냅니다. 이 휴대폰은 저장하지 않습니다.",
        "يرسل حاسوبك أسماء وأحجام ما ينزّله Steam وما نزّله. لا يحفظ هذا الهاتف شيئًا منها.",
        "आपका PC भेजता है कि Steam क्या डाउनलोड कर रहा है और क्या कर चुका है, नाम और आकार के साथ। यह फ़ोन इनमें से कुछ नहीं सहेजता।"),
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
