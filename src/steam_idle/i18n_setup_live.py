"""Texts about a Setup that updates the running program (v4.1.6) in all 17 languages, merged into :data:`i18n.TEXTS`.

One row per text, languages in the order of ``LANGS``. The l10n tables of the Flutter app use the same
wording (German text = key).
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS = {
    "setup_live_update": (
        "A Setup you start yourself may update the program while it runs: games keep going, the program restarts by itself",
        "Ein selbst gestartetes Setup darf das Programm im laufenden Betrieb aktualisieren: Spiele laufen weiter, das Programm startet von selbst neu",
        "Un Setup lancé par vous peut mettre à jour le programme pendant qu'il tourne : les jeux continuent, le programme redémarre tout seul",
        "Un Setup iniciado por ti puede actualizar el programa mientras funciona: los juegos siguen y el programa se reinicia solo",
        "Un Setup avviato da te può aggiornare il programma mentre è in uso: i giochi continuano e il programma si riavvia da solo",
        "Um Setup iniciado por você pode atualizar o programa em uso: os jogos continuam e o programa reinicia sozinho",
        "Een zelf gestarte Setup mag het programma bijwerken terwijl het draait: games lopen door, het programma start vanzelf opnieuw",
        "Setup uruchomiony samodzielnie może zaktualizować działający program: gry działają dalej, program sam uruchomi się ponownie",
        "Запущенная вами программа установки может обновить работающую программу: игры продолжают работать, программа перезапустится сама",
        "Запущена вами програма встановлення може оновити працюючу програму: ігри працюють далі, програма перезапуститься сама",
        "Sizin başlattığınız kurulum, programı çalışırken güncelleyebilir: oyunlar sürer, program kendiliğinden yeniden başlar",
        "自分で起動したセットアップが、実行中のままプログラムを更新できるようにする：ゲームは動き続け、プログラムは自動で再起動します",
        "允许你自己启动的安装程序在程序运行时更新：游戏继续运行，程序自动重启",
        "允許你自己啟動的安裝程式在程式執行時更新：遊戲繼續執行，程式自動重新啟動",
        "직접 실행한 설치 프로그램이 실행 중인 프로그램을 업데이트하도록 허용: 게임은 계속 실행되고 프로그램은 스스로 다시 시작됩니다",
        "السماح لبرنامج الإعداد الذي تشغّله بنفسك بتحديث البرنامج أثناء عمله: تستمر الألعاب ويعيد البرنامج تشغيل نفسه",
        "आपका खुद चलाया हुआ Setup चलते प्रोग्राम को अपडेट कर सकता है: गेम चलते रहते हैं, प्रोग्राम अपने आप फिर शुरू होता है"),
    "setup_live_hint": (
        "Off: the Setup asks and closes the program first, as before. The games stop then.",
        "Aus: Das Setup fragt und beendet das Programm zuerst, wie bisher. Die Spiele stoppen dann.",
        "Désactivé : le Setup demande et ferme d'abord le programme, comme avant. Les jeux s'arrêtent alors.",
        "Desactivado: el Setup pregunta y cierra primero el programa, como antes. Entonces los juegos se detienen.",
        "Disattivato: il Setup chiede e chiude prima il programma, come finora. In quel caso i giochi si fermano.",
        "Desligado: o Setup pergunta e fecha o programa primeiro, como antes. Nesse caso os jogos param.",
        "Uit: de Setup vraagt het en sluit het programma eerst, zoals voorheen. De games stoppen dan.",
        "Wyłączone: Setup pyta i najpierw zamyka program, jak dotąd. Gry wtedy się zatrzymują.",
        "Выключено: программа установки спрашивает и сначала закрывает программу, как раньше. Игры тогда останавливаются.",
        "Вимкнено: програма встановлення запитує і спочатку закриває програму, як раніше. Ігри тоді зупиняються.",
        "Kapalı: kurulum eskisi gibi sorar ve önce programı kapatır. O zaman oyunlar durur.",
        "オフ：これまでどおり、セットアップが確認してから先にプログラムを終了します。その場合ゲームは停止します。",
        "关闭：安装程序会像以前一样先询问并关闭程序，游戏也会随之停止。",
        "關閉：安裝程式會像以前一樣先詢問並關閉程式，遊戲也會隨之停止。",
        "끔: 설치 프로그램이 이전처럼 먼저 묻고 프로그램을 닫습니다. 이때 게임도 멈춥니다.",
        "إيقاف: يسأل برنامج الإعداد ويغلق البرنامج أولًا كما كان من قبل، وعندها تتوقف الألعاب.",
        "बंद: Setup पहले की तरह पूछता है और पहले प्रोग्राम बंद करता है। तब गेम रुक जाते हैं।"),
    "setup_live_wait_minutes": (
        "Wait this long for the Setup at most (minutes)", "Höchstens so lange auf das Setup warten (Minuten)",
        "Attendre le Setup au maximum (minutes)", "Esperar al Setup como máximo (minutos)", "Attendere il Setup al massimo (minuti)",
        "Esperar pelo Setup no máximo (minutos)", "Maximaal zo lang op de Setup wachten (minuten)", "Najdłuższe czekanie na Setup (minuty)",
        "Ждать программу установки не дольше (минуты)", "Чекати на програму встановлення не довше (хвилини)",
        "Kurulum için en fazla bekleme (dakika)", "セットアップを待つ最長時間（分）", "最长等待安装程序的时间（分钟）", "最長等待安裝程式的時間（分鐘）",
        "설치 프로그램을 기다리는 최대 시간(분)", "أقصى مدة لانتظار برنامج الإعداد (دقائق)", "Setup का अधिकतम इंतज़ार (मिनट)"),
    "setup_live_log": (
        "A Setup is replacing the program files. Running games keep going, the program comes back by itself.",
        "Ein Setup tauscht die Programmdateien aus. Laufende Spiele laufen weiter, das Programm kommt von selbst zurück.",
        "Un Setup remplace les fichiers du programme. Les jeux en cours continuent, le programme revient tout seul.",
        "Un Setup está sustituyendo los archivos del programa. Los juegos en marcha siguen y el programa vuelve solo.",
        "Un Setup sta sostituendo i file del programma. I giochi in corso continuano e il programma torna da solo.",
        "Um Setup está trocando os arquivos do programa. Os jogos em execução continuam e o programa volta sozinho.",
        "Een Setup vervangt de programmabestanden. Actieve games lopen door, het programma komt vanzelf terug.",
        "Setup wymienia pliki programu. Uruchomione gry działają dalej, program sam wróci.",
        "Программа установки заменяет файлы программы. Запущенные игры продолжают работать, программа вернётся сама.",
        "Програма встановлення замінює файли програми. Запущені ігри працюють далі, програма повернеться сама.",
        "Kurulum program dosyalarını değiştiriyor. Çalışan oyunlar sürer, program kendiliğinden geri gelir.",
        "セットアップがプログラムのファイルを入れ替えています。実行中のゲームは動き続け、プログラムは自動で戻ります。",
        "安装程序正在替换程序文件。正在运行的游戏会继续，程序会自动回来。",
        "安裝程式正在替換程式檔案。正在執行的遊戲會繼續，程式會自動回來。",
        "설치 프로그램이 프로그램 파일을 교체하고 있습니다. 실행 중인 게임은 계속되고 프로그램은 스스로 돌아옵니다.",
        "يستبدل برنامج الإعداد ملفات البرنامج الآن. تستمر الألعاب العاملة ويعود البرنامج من تلقاء نفسه.",
        "Setup प्रोग्राम की फ़ाइलें बदल रहा है। चल रहे गेम चलते रहते हैं, प्रोग्राम अपने आप लौट आता है।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
assert all(len(row) == len(LANGS) for row in _ROWS.values())
