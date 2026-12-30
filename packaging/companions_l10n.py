"""Copies the texts about the programs for the games from the desktop app into the tables of the phone apps (v3.5.8).

Run:  PYTHONPATH=src python packaging/companions_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.companions import ENDS, WHATS, WHENS
from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {**{f"cp_{x}": f"comp_{x}" for x in ("title", "hint", "no_watch", "paused", "more", "games_but", "games_none", "after", "state_running", "state_ready", "state_off",
                                            *(f"when_{w}" for w in WHENS), *(f"end_{e}" for e in ENDS), *(f"what_{w}" for w in WHATS))},
        "cp_games_all": "plan_games_all", "cp_past": "inv_view_log", "cp_state_waiting": "keys_state_waiting", "cp_state_failed": "comp_what_broken"}
ORDER: dict = {}
# only on the phone, in the order of LANGS
PHONE = {
    "cp_empty": (
        "No programs yet. They are added on the PC, in \"Programs for your games\".", "Noch keine Programme. Hinzugefügt werden sie am PC unter „Programme zu deinen Spielen“.", "Pas encore de programme. On les ajoute sur le PC, dans « Programmes pour tes jeux ».",
        "Aún no hay programas. Se añaden en el PC, en «Programas para tus juegos».", "Ancora nessun programma. Si aggiungono sul PC, in \"Programmi per i tuoi giochi\".", "Ainda não há programas. Eles são adicionados no PC, em \"Programas para seus jogos\".",
        "Nog geen programma's. Je voegt ze op de pc toe, bij \"Programma's bij je games\".", "Brak programów. Dodaje się je na komputerze, w „Programy do twoich gier”.", "Программ пока нет. Их добавляют на ПК в разделе «Программы к играм».",
        "Програм поки немає. Їх додають на ПК у розділі «Програми до ігор».", "Henüz program yok. Bilgisayarda \"Oyunların için programlar\" bölümünden eklenir.", "まだプログラムがありません。PC の「ゲームと一緒に使うプログラム」で追加します。",
        "还没有程序。请在电脑的“随游戏启动的程序”中添加。", "還沒有程式。請在電腦的「隨遊戲啟動的程式」中加入。", "아직 프로그램이 없습니다. PC의 \"게임과 함께 쓰는 프로그램\"에서 추가합니다.", "لا توجد برامج بعد. تُضاف على الحاسوب في \"برامج لألعابك\".",
        "अभी कोई प्रोग्राम नहीं है। इन्हें PC पर \"आपके गेम के साथ के प्रोग्राम\" में जोड़ा जाता है।"),
    "cp_phone": (
        "Files and folders stay on your PC. This phone can switch a program on or off, but it cannot start one.", "Dateien und Ordner bleiben auf deinem PC. Dieses Handy kann ein Programm an- und ausschalten, aber keins starten.",
        "Fichiers et dossiers restent sur ton PC. Ce téléphone peut activer ou désactiver un programme, mais pas en lancer.", "Archivos y carpetas se quedan en tu PC. Este móvil puede activar o desactivar un programa, pero no iniciarlo.",
        "File e cartelle restano sul tuo PC. Questo telefono può attivare o disattivare un programma, ma non avviarlo.", "Arquivos e pastas ficam no seu PC. Este celular pode ligar ou desligar um programa, mas não iniciar.",
        "Bestanden en mappen blijven op je pc. Deze telefoon kan een programma aan- of uitzetten, maar niet starten.", "Pliki i foldery zostają na komputerze. Ten telefon może włączyć lub wyłączyć program, ale nie może go uruchomić.",
        "Файлы и папки остаются на ПК. Этот телефон может включить или выключить программу, но не запустить её.", "Файли й теки залишаються на ПК. Цей телефон може ввімкнути або вимкнути програму, але не запустити її.",
        "Dosyalar ve klasörler bilgisayarında kalır. Bu telefon bir programı etkinleştirebilir ya da devre dışı bırakabilir, ama başlatamaz.", "ファイルやフォルダーは PC に残ります。このスマホはオン・オフを切り替えられますが、起動はできません。",
        "文件和文件夹都留在电脑上。这部手机可以开启或关闭某个程序的自动启动，但不能启动它。", "檔案和資料夾都留在電腦上。這支手機可以開啟或關閉某個程式的自動啟動，但不能啟動它。", "파일과 폴더는 PC에 남습니다. 이 휴대폰은 프로그램을 켜고 끌 수 있지만 시작할 수는 없습니다.",
        "تبقى الملفات والمجلدات على حاسوبك. يمكن لهذا الهاتف تفعيل برنامج أو إيقافه، لكنه لا يستطيع تشغيله.", "फ़ाइलें और फ़ोल्डर आपके PC पर ही रहते हैं। यह फ़ोन प्रोग्राम को चालू या बंद कर सकता है, पर शुरू नहीं कर सकता।"),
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
