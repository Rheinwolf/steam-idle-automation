"""Copies the texts about room on full drives from the desktop app into the tables of the phone apps (v3.4.0).

Run:  PYTHONPATH=src python packaging/room_l10n.py   (then packaging/relay_l10n.py and packaging/gen_mobile_strings.py)
"""
import re
from pathlib import Path

from steam_idle.i18n import TEXTS

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

KEYS = {"rm_title": "room_tab", "rm_look": "room_look", "rm_reading": "room_reading", "rm_all_drives": "room_all_drives", "rm_drive": "room_drive", "rm_need": "room_need", "rm_fine": "room_fine",
        "rm_left": "room_left", "rm_picks": "room_picks", "rm_short": "room_short", "rm_pick": "room_pick", "rm_never": "room_never_btn", "rm_again": "room_again_btn",
        "rm_played": "room_col_played", "rm_hours": "room_col_hours", "rm_backup": "room_col_backup", "rm_backup_none": "room_backup_none",
        "rm_date_lately": "room_date_lately", "rm_date_idled": "room_date_idled", "rm_date_none": "room_date_none", "rm_err_nosteam": "save_no_steam", "rm_err_stopped": "room_not_read",
        **{f"rm_show_{x}": f"room_show_{x}" for x in ("picks", "could", "all")},
        **{f"rm_keep_{x}": f"room_keep_{x}" for x in ("tool", "running", "updating", "never", "recent", "fresh", "hours", "small")}}
ORDER = {"rm_drive": ("drive", "free", "total"), "rm_need": ("need", "goal"), "rm_picks": ("n", "size")}
# only on the phone, in the order of LANGS
PHONE = {
    "rm_on": (
        "Your PC watches its drives.", "Dein PC beobachtet seine Laufwerke.", "Ton PC surveille ses disques.", "Tu PC vigila sus unidades.", "Il tuo PC controlla i suoi dischi.", "Seu PC vigia os discos dele.",
        "Je pc houdt zijn schijven in de gaten.", "Twój PC obserwuje swoje dyski.", "Ваш ПК следит за своими дисками.", "Ваш ПК стежить за своїми дисками.", "Bilgisayarın sürücülerini izliyor.",
        "PC がドライブを見守っています。", "电脑正在监视它的硬盘。", "電腦正在監看它的硬碟。", "PC가 드라이브를 지켜보고 있습니다.", "يراقب حاسوبك أقراصه.", "आपका PC अपनी ड्राइव पर नज़र रखता है।"),
    "rm_off": (
        "Your PC does not watch its drives. You can turn that on in its settings.", "Dein PC beobachtet seine Laufwerke nicht. Das lässt sich in seinen Einstellungen einschalten.",
        "Ton PC ne surveille pas ses disques. Tu peux l'activer dans ses paramètres.", "Tu PC no vigila sus unidades. Puedes activarlo en sus ajustes.", "Il tuo PC non controlla i suoi dischi. Puoi attivarlo nelle sue impostazioni.",
        "Seu PC não vigia os discos dele. Dá para ligar isso nas configurações dele.", "Je pc houdt zijn schijven niet in de gaten. Je kunt dat in zijn instellingen aanzetten.", "Twój PC nie obserwuje swoich dysków. Możesz to włączyć w jego ustawieniach.",
        "Ваш ПК не следит за своими дисками. Это включается в его настройках.", "Ваш ПК не стежить за своїми дисками. Це вмикається в його налаштуваннях.", "Bilgisayarın sürücülerini izlemiyor. Bunu onun ayarlarından açabilirsin.",
        "PC はドライブを見守っていません。PC の設定でオンにできます。", "电脑没有监视它的硬盘。可以在电脑的设置中打开。", "電腦沒有監看它的硬碟。可以在電腦的設定中開啟。", "PC가 드라이브를 지켜보지 않습니다. PC 설정에서 켤 수 있습니다.",
        "لا يراقب حاسوبك أقراصه. يمكنك تشغيل ذلك في إعداداته.", "आपका PC अपनी ड्राइव पर नज़र नहीं रखता। इसे उसकी सेटिंग्स में चालू किया जा सकता है।"),
    "rm_err_failed": (
        "The drives could not be read. The log on the PC says why.", "Die Laufwerke ließen sich nicht lesen. Warum, steht im Protokoll am PC.", "Impossible de lire les disques. Le journal du PC dit pourquoi.",
        "No se pudieron leer las unidades. El registro del PC dice por qué.", "Impossibile leggere i dischi. Il registro del PC dice perché.", "Não foi possível ler os discos. O registro do PC diz por quê.",
        "De schijven konden niet worden gelezen. Het logboek op de pc zegt waarom.", "Nie udało się odczytać dysków. Dziennik na PC mówi dlaczego.", "Не удалось прочитать диски. Причина указана в журнале на ПК.",
        "Не вдалося прочитати диски. Причину вказано в журналі на ПК.", "Sürücüler okunamadı. Nedeni bilgisayardaki günlükte yazıyor.", "ドライブを読み込めませんでした。理由は PC のログにあります。",
        "无法读取硬盘。原因见电脑上的日志。", "無法讀取硬碟。原因見電腦上的記錄。", "드라이브를 읽을 수 없습니다. 이유는 PC의 로그에 있습니다.", "تعذّرت قراءة الأقراص. السبب مذكور في سجل الحاسوب.", "ड्राइव पढ़ी नहीं जा सकीं। कारण PC के लॉग में है।"),
    "rm_phone": (
        "Your PC sends the names of its drives, the free space, and the name, size, own hours, last play and savegame backup of each game. No folders, and this phone stores none of it. Games are only uninstalled at the PC, by Steam.",
        "Dein PC schickt die Namen seiner Laufwerke, den freien Platz und je Spiel Name, Größe, eigene Stunden, letztes Spielen und Spielstand-Backup. Keine Ordner, und dieses Handy speichert nichts davon. Deinstalliert wird nur am PC, und zwar von Steam.",
        "Ton PC envoie les noms de ses disques, l'espace libre et, par jeu, le nom, la taille, les heures jouées, la dernière partie et la copie des sauvegardes. Aucun dossier, et ce téléphone n'enregistre rien. Les jeux ne se désinstallent que sur le PC, par Steam.",
        "Tu PC envía los nombres de sus unidades, el espacio libre y, por juego, nombre, tamaño, horas propias, última partida y copia de las partidas. Ninguna carpeta, y este móvil no guarda nada. Los juegos solo se desinstalan en el PC, con Steam.",
        "Il tuo PC invia i nomi dei suoi dischi, lo spazio libero e, per gioco, nome, dimensione, ore proprie, ultima partita e backup dei salvataggi. Nessuna cartella, e questo telefono non salva nulla. I giochi si disinstallano solo sul PC, con Steam.",
        "Seu PC envia os nomes dos discos, o espaço livre e, por jogo, nome, tamanho, horas próprias, última partida e backup dos saves. Nenhuma pasta, e este celular não guarda nada disso. Os jogos só são desinstalados no PC, pelo Steam.",
        "Je pc stuurt de namen van zijn schijven, de vrije ruimte en per game naam, grootte, eigen uren, laatste keer spelen en savegame-back-up. Geen mappen, en deze telefoon slaat er niets van op. Games worden alleen op de pc verwijderd, door Steam.",
        "Twój PC wysyła nazwy dysków, wolne miejsce oraz dla każdej gry nazwę, rozmiar, własne godziny, ostatnią grę i kopię zapisów. Żadnych folderów, a ten telefon nic z tego nie zapisuje. Gry odinstalowuje tylko Steam na PC.",
        "ПК присылает имена дисков, свободное место и для каждой игры название, размер, свои часы, последнюю игру и копию сохранений. Никаких папок, и этот телефон ничего не сохраняет. Игры удаляются только на ПК, через Steam.",
        "ПК надсилає назви дисків, вільне місце і для кожної гри назву, розмір, власні години, останню гру та копію збережень. Жодних тек, і цей телефон нічого не зберігає. Ігри видаляються лише на ПК, через Steam.",
        "Bilgisayarın sürücü adlarını, boş alanı ve her oyun için ad, boyut, kendi saatlerin, son oynama ve kayıt yedeğini gönderir. Klasör yok ve bu telefon hiçbirini saklamaz. Oyunlar yalnızca bilgisayarda, Steam tarafından kaldırılır.",
        "PC から届くのは、ドライブの名前と空き容量、ゲームごとの名前・サイズ・自分のプレイ時間・最後のプレイ・セーブのバックアップです。フォルダーは送られず、このスマホにも保存されません。アンインストールは PC で Steam が行います。",
        "电脑会发来硬盘名称、剩余空间，以及每个游戏的名称、大小、自己的小时数、上次游玩和存档备份。不含文件夹，这部手机也不会保存。游戏只能在电脑上由 Steam 卸载。",
        "電腦會傳來硬碟名稱、剩餘空間，以及每款遊戲的名稱、大小、自己的小時數、上次遊玩和存檔備份。不含資料夾，這支手機也不會儲存。遊戲只能在電腦上由 Steam 解除安裝。",
        "PC는 드라이브 이름, 여유 공간, 게임별 이름, 크기, 직접 플레이한 시간, 마지막 플레이, 세이브 백업을 보냅니다. 폴더는 보내지 않으며 이 휴대폰은 저장하지 않습니다. 게임은 PC에서 Steam으로만 제거됩니다.",
        "يرسل حاسوبك أسماء أقراصه والمساحة المتاحة، ولكل لعبة الاسم والحجم وساعاتك الفعلية وآخر لعب ونسخة ملفات الحفظ. دون أي مجلدات، ولا يحفظ هذا الهاتف شيئًا منها. لا تُزال الألعاب إلا على الحاسوب عبر Steam.",
        "आपका PC अपनी ड्राइव के नाम, खाली जगह और हर गेम का नाम, आकार, अपने घंटे, आख़िरी बार खेलना और सेव का बैकअप भेजता है। कोई फ़ोल्डर नहीं, और यह फ़ोन इनमें से कुछ नहीं सहेजता। गेम सिर्फ़ PC पर Steam से हटते हैं।"),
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
