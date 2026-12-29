"""Copies the texts about the pile of shame from the desktop app into the tables of the phone apps (v3.4.4).

Run:  PYTHONPATH=src python packaging/pile_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"pl_title": "pile_title", "pl_look": "pile_look", "pl_reading": "pile_reading", "pl_failed": "diary_failed", "pl_empty": "pile_empty", "pl_sum": "pile_sum", "pl_unknown": "pile_unknown",
        "pl_pace": "pile_pace_text", "pl_never": "pile_pace_none", "pl_trend": "pile_trend", "pl_share": "pile_share", "pl_no_times": "pile_no_times", "pl_order": "pile_order_line",
        "pl_own": "room_col_hours", "pl_need": "pile_col_need", "pl_left": "pile_col_left", "pl_played": "room_col_played", "pl_mark": "pile_mark",
        "pl_date_lately": "room_date_lately", "pl_date_idled": "room_date_idled", "pl_date_none": "room_date_none",
        **{f"pl_order_{x}": f"pile_order_{x}" for x in ("near", "short", "old", "long")}, **{f"pl_show_{x}": f"pile_show_{x}" for x in ("next", "all")},
        **{f"pl_state_{x}": f"pile_state_{x}" for x in ("new", "going", "stalled", "done", "full", "dropped", "endless", "auto")}}
ORDER = {"pl_sum": ("n", "time"), "pl_pace": ("hours", "time"), "pl_trend": ("date", "n")}
# only on the phone, in the order of LANGS
PHONE = {
    "pl_phone": (
        "Your PC sends which games you never touched or never finished, and how long they would take. This phone saves none of it.",
        "Dein PC schickt, welche Spiele du nie angefasst oder nie beendet hast und wie lange sie dauern würden. Dieses Handy speichert nichts davon.",
        "Ton PC envoie les jeux que tu n'as jamais touchés ou jamais finis, et le temps qu'ils prendraient. Ce téléphone n'en enregistre rien.",
        "Tu PC envía qué juegos nunca has tocado o acabado y cuánto durarían. Este móvil no guarda nada.",
        "Il tuo PC invia quali giochi non hai mai toccato o finito e quanto durerebbero. Questo telefono non salva nulla.",
        "Seu PC envia quais jogos você nunca tocou ou terminou e quanto tempo levariam. Este celular não guarda nada disso.",
        "Je pc stuurt welke games je nooit hebt aangeraakt of uitgespeeld en hoelang ze zouden duren. Deze telefoon slaat er niets van op.",
        "Twój PC wysyła, których gier nigdy nie ruszyłeś lub nie ukończyłeś i ile by zajęły. Ten telefon nic z tego nie zapisuje.",
        "ПК присылает, какие игры вы не трогали или не прошли и сколько времени они займут. Этот телефон ничего не сохраняет.",
        "ПК надсилає, яких ігор ви не торкалися чи не пройшли й скільки часу вони заберуть. Цей телефон нічого не зберігає.",
        "Bilgisayarın hangi oyunlara hiç dokunmadığını ya da bitirmediğini ve ne kadar süreceklerini gönderir. Bu telefon hiçbirini saklamaz.",
        "PC から届くのは、触っていないゲームやクリアしていないゲームと、その所要時間です。このスマホには保存されません。",
        "电脑会发来你从没碰过或没通关的游戏，以及它们需要多久。这部手机不会保存。",
        "電腦會傳來你從沒碰過或沒破關的遊戲，以及它們需要多久。這支手機不會儲存。",
        "PC는 손대지 않았거나 끝내지 않은 게임과 걸리는 시간을 보냅니다. 이 휴대폰은 저장하지 않습니다.",
        "يرسل حاسوبك الألعاب التي لم تلمسها أو لم تنهها قط، وكم ستستغرق. لا يحفظ هذا الهاتف شيئًا منها.",
        "आपका PC भेजता है कि कौन-से गेम आपने कभी नहीं छुए या पूरे नहीं किए, और उनमें कितना समय लगेगा। यह फ़ोन इनमें से कुछ नहीं सहेजता।"),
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
