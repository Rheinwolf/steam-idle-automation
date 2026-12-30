"""Copies the texts about the play diary from the desktop app into the tables of the phone apps (v3.4.1).

Run:  PYTHONPATH=src python packaging/diary_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"dy_title": "diary_title", "dy_look": "diary_look", "dy_reading": "diary_reading", "dy_failed": "diary_failed", "dy_off": "diary_off", "dy_watch": "diary_no_watch", "dy_now": "diary_now", "dy_since": "diary_since",
        "dy_empty": "diary_empty", "dy_sum": "diary_sum", "dy_days": "diary_sum_days", "dy_most": "diary_sum_longest", "dy_before": "diary_sum_before", "dy_library": "diary_library",
        "dy_unknown": "diary_library_since", "dy_sessions": "diary_col_sessions", "dy_longest": "diary_col_longest", "dy_last": "diary_col_last", "dy_own": "diary_col_own",
        "dy_idled": "diary_col_idled", "dy_steam": "diary_col_steam", "dy_played": "diary_col_time",
        **{f"dy_period_{x}": f"diary_period_{x}" for x in ("today", "week", "month", "year", "all")},
        **{f"dy_show_{x}": f"diary_show_{x}" for x in ("games", "days", "sessions", "library")}}
ORDER = {"dy_now": ("name", "at", "time"), "dy_library": ("total", "idled", "own")}
# only on the phone, in the order of LANGS
PHONE = {
    "dy_phone": (
        "Your PC sends when you played which game and for how long, and the hours of your library. This phone saves none of it. Sessions can only be deleted on the PC.",
        "Dein PC schickt, wann du welches Spiel wie lange gespielt hast, und die Stunden deiner Bibliothek. Dieses Handy speichert nichts davon. Löschen kannst du Sitzungen nur am PC.",
        "Ton PC envoie quand et combien de temps tu as joué à quel jeu, et les heures de ta bibliothèque. Ce téléphone n'enregistre rien. Les sessions ne se suppriment que sur le PC.",
        "Tu PC envía cuándo y cuánto has jugado a cada juego, y las horas de tu biblioteca. Este móvil no guarda nada. Las sesiones solo se borran en el PC.",
        "Il tuo PC invia quando e quanto hai giocato a ogni gioco, e le ore della tua libreria. Questo telefono non salva nulla. Le sessioni si eliminano solo sul PC.",
        "Seu PC envia quando e por quanto tempo você jogou cada jogo, e as horas da sua biblioteca. Este celular não guarda nada disso. As sessões só podem ser excluídas no PC.",
        "Je pc stuurt wanneer je welke game hoelang hebt gespeeld, en de uren van je bibliotheek. Deze telefoon slaat er niets van op. Sessies verwijderen kan alleen op de pc.",
        "Twój PC wysyła, kiedy i jak długo grasz w którą grę, oraz godziny biblioteki. Ten telefon nic z tego nie zapisuje. Sesje można usunąć tylko na PC.",
        "ПК присылает, когда и сколько вы играли в какую игру, и часы библиотеки. Этот телефон ничего не сохраняет. Удалить сеансы можно только на ПК.",
        "ПК надсилає, коли й скільки ви грали в яку гру, і години бібліотеки. Цей телефон нічого не зберігає. Видалити сеанси можна лише на ПК.",
        "Bilgisayarın hangi oyunu ne zaman ve ne kadar oynadığını ve kütüphanenin saatlerini gönderir. Bu telefon hiçbirini saklamaz. Oturumlar yalnızca bilgisayarda silinir.",
        "PC から届くのは、どのゲームをいつどれだけ遊んだかと、ライブラリの時間です。このスマホには保存されません。セッションの削除は PC でのみできます。",
        "电脑会发来你何时玩了哪个游戏、玩了多久，以及游戏库的时长。这部手机不会保存。记录只能在电脑上删除。",
        "電腦會傳來你何時玩了哪款遊戲、玩了多久，以及遊戲庫的時數。這支手機不會儲存。記錄只能在電腦上刪除。",
        "PC는 어떤 게임을 언제 얼마나 플레이했는지와 라이브러리의 시간을 보냅니다. 이 휴대폰은 저장하지 않습니다. 세션은 PC에서만 삭제할 수 있습니다.",
        "يرسل حاسوبك متى لعبت كل لعبة وكم من الوقت، وساعات مكتبتك. لا يحفظ هذا الهاتف شيئًا منها. لا يمكن حذف الجلسات إلا على الحاسوب.",
        "आपका PC भेजता है कि आपने कौन-सा गेम कब और कितनी देर खेला, और लाइब्रेरी के घंटे। यह फ़ोन इनमें से कुछ नहीं सहेजता। सत्र सिर्फ़ PC पर हटाए जा सकते हैं।"),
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
