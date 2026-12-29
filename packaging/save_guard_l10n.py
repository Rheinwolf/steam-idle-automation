"""Copies the texts about the savegame backups from the desktop app into the tables of the phone apps (v3.3.4).

Run:  PYTHONPATH=src python packaging/save_guard_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"sv_title": "svt_tab", "sv_off": "asv_off", "sv_show_all": "asv_show_all", "sv_show_auto": "asv_show_auto", "sv_show_hand": "asv_show_hand", "sv_count": "asv_count", "sv_files": "asv_files",
        "sv_none": "asv_none", "sv_one": "asv_one", "sv_now": "asv_now", "sv_running": "asv_running", "sv_waits": "asv_waits", "sv_cannot": "asv_cannot", "sv_result": "asv_result", "sv_problems": "asv_problems",
        "sv_tag_auto": "save_tag_auto", "sv_tag_manual": "save_tag_manual", "sv_tag_before": "save_tag_before-restore", "sv_err_nosteam": "save_no_steam"}
ORDER = {"sv_count": ("n", "auto"), "sv_result": ("n", "size", "same")}
# only on the phone, in the order of LANGS
PHONE = {
    "sv_playing": (
        "A game is running. Its savegames are backed up when you stop playing.", "Gerade läuft ein Spiel. Gesichert wird, wenn du aufhörst.", "Un jeu est en cours. La copie sera faite quand tu arrêteras.", "Hay un juego en marcha. La copia se hará cuando termines.",
        "Un gioco è in esecuzione. Il backup arriva quando smetti.", "Um jogo está aberto. O backup é feito quando você parar.", "Er draait een game. De back-up volgt als je stopt.", "Trwa gra. Kopia powstanie, gdy skończysz.",
        "Сейчас запущена игра. Копия будет сделана, когда вы закончите.", "Зараз запущено гру. Копію буде зроблено, коли ви закінчите.", "Şu an bir oyun çalışıyor. Bitirince yedeklenir.", "ゲームを実行中です。終了するとバックアップします。",
        "游戏正在运行。结束后会进行备份。", "遊戲正在執行。結束後會進行備份。", "게임이 실행 중입니다. 끝내면 백업합니다.", "هناك لعبة تعمل الآن. ستُصنع النسخة عند التوقف.", "एक गेम चल रहा है। बंद करने पर बैकअप होगा।"),
    "sv_err_failed": (
        "The backups could not be read or written. The log on the PC says why.", "Die Sicherungen konnten nicht gelesen oder geschrieben werden. Warum, steht im Protokoll am PC.", "Les copies n'ont pas pu être lues ou écrites. Le journal du PC dit pourquoi.",
        "No se pudieron leer o escribir las copias. El registro del PC dice por qué.", "Impossibile leggere o scrivere i backup. Il registro del PC dice perché.", "Não foi possível ler ou gravar os backups. O registro do PC diz por quê.",
        "De back-ups konden niet worden gelezen of geschreven. Het logboek op de pc zegt waarom.", "Nie udało się odczytać lub zapisać kopii. Powód podaje dziennik na PC.", "Не удалось прочитать или записать копии. Причина указана в журнале на ПК.",
        "Не вдалося прочитати або записати копії. Причину вказано в журналі на ПК.", "Yedekler okunamadı veya yazılamadı. Nedeni PC'deki günlükte.", "バックアップを読み書きできませんでした。理由は PC のログにあります。", "无法读取或写入备份。原因见电脑上的日志。",
        "無法讀取或寫入備份。原因見電腦上的記錄。", "백업을 읽거나 쓸 수 없습니다. 이유는 PC의 로그에 있습니다.", "تعذّرت قراءة النسخ أو كتابتها. السبب مذكور في سجل الحاسوب.", "बैकअप पढ़े या लिखे नहीं जा सके। कारण PC के लॉग में है।"),
    "sv_phone": (
        "Only names, dates and sizes come from your PC, always over the encrypted line, never a file. You put a backup back on the PC itself.",
        "Vom PC kommen nur Namen, Daten und Größen, immer über die verschlüsselte Leitung, nie eine Datei. Zurückspielen kannst du eine Sicherung nur am PC selbst.",
        "Seuls les noms, les dates et les tailles viennent de ton PC, toujours par la liaison chiffrée, jamais un fichier. La restauration se fait sur le PC.",
        "De tu PC solo llegan nombres, fechas y tamaños, siempre por la conexión cifrada, nunca un archivo. Las copias se restauran en el propio PC.",
        "Dal PC arrivano solo nomi, date e dimensioni, sempre tramite la connessione cifrata, mai un file. Il ripristino si fa sul PC.",
        "Do PC vêm só nomes, datas e tamanhos, sempre pela conexão criptografada, nunca um arquivo. A restauração é feita no próprio PC.",
        "Van je pc komen alleen namen, datums en groottes, altijd via de versleutelde verbinding, nooit een bestand. Terugzetten doe je op de pc zelf.",
        "Z komputera przychodzą tylko nazwy, daty i rozmiary, zawsze przez szyfrowane połączenie, nigdy plik. Kopię przywrócisz na samym komputerze.",
        "С ПК приходят только названия, даты и размеры, всегда по зашифрованному каналу, и никогда файлы. Восстановить копию можно только на самом ПК.",
        "З ПК надходять лише назви, дати й розміри, завжди зашифрованим каналом, і ніколи файли. Відновити копію можна лише на самому ПК.",
        "Bilgisayarından yalnızca adlar, tarihler ve boyutlar gelir; her zaman şifreli bağlantıyla, asla dosya değil. Yedekleri bilgisayarın kendisinde geri yüklersin.",
        "PC から届くのは名前と日時とサイズだけです。常に暗号化された接続を使い、ファイルは決して送られません。復元は PC 本体で行います。",
        "电脑只会发来名称、日期和大小，始终通过加密连接，绝不发送文件。恢复备份只能在电脑上进行。", "電腦只會傳來名稱、日期和大小，始終透過加密連線，絕不傳送檔案。還原備份只能在電腦上進行。",
        "PC에서는 이름, 날짜, 크기만 항상 암호화된 연결로 오며 파일은 절대 오지 않습니다. 복원은 PC에서 직접 합니다.",
        "لا يأتي من حاسوبك سوى الأسماء والتواريخ والأحجام، دائمًا عبر الاتصال المشفّر، ولا يأتي أي ملف أبدًا. تستعيد النسخ على الحاسوب نفسه.",
        "आपके PC से केवल नाम, तारीख़ें और आकार आते हैं, हमेशा एन्क्रिप्टेड कनेक्शन से, कभी कोई फ़ाइल नहीं। बैकअप PC पर ही वापस लाया जाता है।"),
}

for path in sorted((Path(__file__).resolve().parent.parent / "mobile/shared/strings").glob("*.tsv")):
    if path.stem not in LANGS:        # languages after v3.6.2 have their texts in the .tsv file only
        continue
    lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.partition("\t")[0] not in (*KEYS, *PHONE)]
    for key, source in KEYS.items():
        text = TEXTS[path.stem][source].removeprefix("💾").strip().replace("%", "%%")
        if key == "sv_count":               # a narrow line of a list: no number alone in the next one
            text = re.sub(r" (?=[:{])", "\u00a0", text)
        lines.append(key + "\t" + re.sub(r"\{(\w+)\}", lambda m: f"%{ORDER.get(key, (m[1],)).index(m[1]) + 1}$s", text))
    lines += [key + "\t" + row[LANGS.index(path.stem)] for key, row in PHONE.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
