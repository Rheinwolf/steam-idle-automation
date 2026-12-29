"""Texts of the hidden games (v3.2.2) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of ``KEYS``.
"""
from __future__ import annotations

KEYS = tuple("""
hide_title hide_hint hide_btn hide_back hide_back_all hide_done hide_undone hide_undo hide_none hide_count_line
hide_tab_hidden hide_tab_shown hide_places hide_place_library hide_place_tools hide_place_files hide_place_phone
hide_running hide_alone hide_sums hide_note
""".split())

_BLOCKS = {
    "en": """
Hidden games
Hidden games disappear from the lists. They still idle and still count unless you change that below. To hide one, right-click it in the list; on the phone, tap the game first.
Hide game
Show again
Show all again
{name} is hidden.
{name} is shown again.
Undo
No game is hidden.
Hidden: {n}
Hidden
Visible
Hide in:
Playtime and achievements
Statistics, reports and tools
Saves, screenshots and Workshop
Phone apps, voice and AI
Show a hidden game while it is running
Do not idle hidden games or unlock their achievements
Count hidden games in totals and progress
Show below the list how many games are hidden
""",
    "de": """
Ausgeblendete Spiele
Ausgeblendete Spiele verschwinden aus den Listen. Sie laufen weiter mit und zählen weiter mit, solange du unten nichts änderst. Zum Ausblenden klickst du ein Spiel in der Liste mit rechts an; am Handy tippst du es zuerst an.
Spiel ausblenden
Wieder einblenden
Alle wieder einblenden
{name} ist ausgeblendet.
{name} wird wieder angezeigt.
Rückgängig
Kein Spiel ist ausgeblendet.
Ausgeblendet: {n}
Ausgeblendet
Sichtbar
Ausblenden in:
Spielzeit und Erfolge
Statistik, Berichte und Werkzeuge
Spielstände, Screenshots und Workshop
Handy-Apps, Sprache und KI
Ein ausgeblendetes Spiel anzeigen, solange es läuft
Ausgeblendete Spiele nicht idlen und keine Erfolge freischalten
Ausgeblendete Spiele in Summen und Fortschritt mitzählen
Unter der Liste zeigen, wie viele Spiele ausgeblendet sind
""",
    "es": """
Juegos ocultos
Los juegos ocultos desaparecen de las listas. Siguen acumulando horas y siguen contando, salvo que lo cambies abajo. Para ocultar uno, haz clic derecho en la lista; en el móvil, toca primero el juego.
Ocultar juego
Volver a mostrar
Volver a mostrar todos
{name} está oculto.
{name} se muestra de nuevo.
Deshacer
No hay juegos ocultos.
Ocultos: {n}
Ocultos
Visibles
Ocultar en:
Tiempo de juego y logros
Estadísticas, informes y herramientas
Partidas guardadas, capturas y Workshop
Apps del móvil, voz e IA
Mostrar un juego oculto mientras se ejecuta
No acumular horas ni desbloquear logros en los juegos ocultos
Contar los juegos ocultos en los totales y el progreso
Mostrar bajo la lista cuántos juegos están ocultos
""",
    "fr": """
Jeux masqués
Les jeux masqués disparaissent des listes. Ils continuent à tourner et à compter, sauf si vous changez cela ci-dessous. Pour en masquer un, faites un clic droit dans la liste ; sur le téléphone, touchez d’abord le jeu.
Masquer le jeu
Afficher de nouveau
Tout afficher de nouveau
{name} est masqué.
{name} est de nouveau affiché.
Annuler
Aucun jeu n’est masqué.
Masqués : {n}
Masqués
Visibles
Masquer dans :
Temps de jeu et succès
Statistiques, rapports et outils
Sauvegardes, captures d’écran et Workshop
Applis du téléphone, voix et IA
Afficher un jeu masqué tant qu’il est lancé
Ne pas faire tourner les jeux masqués ni débloquer leurs succès
Compter les jeux masqués dans les totaux et la progression
Indiquer sous la liste combien de jeux sont masqués
""",
    "it": """
Giochi nascosti
I giochi nascosti spariscono dagli elenchi. Continuano ad accumulare ore e a contare, a meno che tu non lo cambi qui sotto. Per nasconderne uno, fai clic destro nell’elenco; sul telefono tocca prima il gioco.
Nascondi gioco
Mostra di nuovo
Mostra di nuovo tutti
{name} è nascosto.
{name} viene mostrato di nuovo.
Annulla
Nessun gioco è nascosto.
Nascosti: {n}
Nascosti
Visibili
Nascondi in:
Tempo di gioco e obiettivi
Statistiche, rapporti e strumenti
Salvataggi, screenshot e Workshop
App del telefono, voce e IA
Mostra un gioco nascosto mentre è in esecuzione
Non accumulare ore e non sbloccare obiettivi nei giochi nascosti
Conta i giochi nascosti nei totali e nei progressi
Mostra sotto l’elenco quanti giochi sono nascosti
""",
    "nl": """
Verborgen games
Verborgen games verdwijnen uit de lijsten. Ze blijven draaien en blijven meetellen, tenzij je dat hieronder verandert. Klik met rechts op een game in de lijst om die te verbergen; tik op de telefoon eerst op de game.
Game verbergen
Weer tonen
Alles weer tonen
{name} is verborgen.
{name} wordt weer getoond.
Ongedaan maken
Er is geen game verborgen.
Verborgen: {n}
Verborgen
Zichtbaar
Verbergen in:
Speeltijd en prestaties
Statistieken, rapporten en hulpmiddelen
Savegames, screenshots en Workshop
Telefoonapps, spraak en AI
Een verborgen game tonen zolang die draait
Verborgen games niet laten draaien en geen prestaties ontgrendelen
Verborgen games meetellen in totalen en voortgang
Onder de lijst tonen hoeveel games verborgen zijn
""",
    "pl": """
Ukryte gry
Ukryte gry znikają z list. Nadal nabijają godziny i nadal się liczą, chyba że zmienisz to poniżej. Aby ukryć grę, kliknij ją prawym przyciskiem na liście; na telefonie najpierw jej dotknij.
Ukryj grę
Pokaż ponownie
Pokaż ponownie wszystkie
Ukryto: {name}.
Gra {name} jest znów widoczna.
Cofnij
Żadna gra nie jest ukryta.
Ukryte: {n}
Ukryte
Widoczne
Ukrywaj w:
Czas gry i osiągnięcia
Statystyki, raporty i narzędzia
Zapisy gier, zrzuty ekranu i Warsztat
Aplikacje na telefon, głos i AI
Pokazuj ukrytą grę, dopóki jest uruchomiona
Nie nabijaj godzin i nie odblokowuj osiągnięć w ukrytych grach
Wliczaj ukryte gry do sum i postępu
Pokazuj pod listą, ile gier jest ukrytych
""",
    "pt-BR": """
Jogos ocultos
Os jogos ocultos somem das listas. Eles continuam acumulando horas e contando, a menos que você mude isso abaixo. Para ocultar um, clique nele com o botão direito na lista; no celular, toque primeiro no jogo.
Ocultar jogo
Mostrar de novo
Mostrar todos de novo
{name} está oculto.
{name} voltou a aparecer.
Desfazer
Nenhum jogo está oculto.
Ocultos: {n}
Ocultos
Visíveis
Ocultar em:
Tempo de jogo e conquistas
Estatísticas, relatórios e ferramentas
Jogos salvos, capturas de tela e Oficina
Apps do celular, voz e IA
Mostrar um jogo oculto enquanto ele estiver em execução
Não acumular horas nem desbloquear conquistas nos jogos ocultos
Contar os jogos ocultos nos totais e no progresso
Mostrar abaixo da lista quantos jogos estão ocultos
""",
    "tr": """
Gizli oyunlar
Gizli oyunlar listelerden kaybolur. Aşağıda değiştirmediğin sürece saat kazanmaya ve sayılmaya devam ederler. Bir oyunu gizlemek için listede sağ tıkla; telefonda önce oyuna dokun.
Oyunu gizle
Yeniden göster
Hepsini yeniden göster
{name} gizlendi.
{name} yeniden gösteriliyor.
Geri al
Gizli oyun yok.
Gizli: {n}
Gizli
Görünür
Şuralarda gizle:
Oynama süresi ve başarımlar
İstatistikler, raporlar ve araçlar
Kayıtlar, ekran görüntüleri ve Atölye
Telefon uygulamaları, ses ve yapay zekâ
Gizli bir oyunu çalıştığı sürece göster
Gizli oyunlarda saat kazanma ve başarım açma
Gizli oyunları toplamlara ve ilerlemeye kat
Listenin altında kaç oyunun gizli olduğunu göster
""",
    "ru": """
Скрытые игры
Скрытые игры исчезают из списков. Они по-прежнему набирают часы и учитываются, если не изменить это ниже. Чтобы скрыть игру, щёлкните по ней в списке правой кнопкой; на телефоне сначала нажмите на игру.
Скрыть игру
Показать снова
Показать все снова
Игра {name} скрыта.
Игра {name} снова показывается.
Отменить
Нет скрытых игр.
Скрыто: {n}
Скрытые
Видимые
Скрывать в разделах:
Время в игре и достижения
Статистика, отчёты и инструменты
Сохранения, снимки экрана и Мастерская
Приложения на телефоне, голос и ИИ
Показывать скрытую игру, пока она запущена
Не набирать часы и не открывать достижения в скрытых играх
Учитывать скрытые игры в суммах и прогрессе
Показывать под списком, сколько игр скрыто
""",
    "uk": """
Приховані ігри
Приховані ігри зникають зі списків. Вони й далі набирають години та враховуються, якщо не змінити це нижче. Щоб приховати гру, клацніть її у списку правою кнопкою; на телефоні спершу торкніться гри.
Приховати гру
Показати знову
Показати всі знову
Гру {name} приховано.
Гра {name} знову показується.
Скасувати
Немає прихованих ігор.
Приховано: {n}
Приховані
Видимі
Приховувати в розділах:
Час у грі та досягнення
Статистика, звіти та інструменти
Збереження, знімки екрана та Майстерня
Застосунки на телефоні, голос і ШІ
Показувати приховану гру, поки вона запущена
Не набирати години й не відкривати досягнення у прихованих іграх
Враховувати приховані ігри в сумах і поступі
Показувати під списком, скільки ігор приховано
""",
    "ar": """
الألعاب المخفية
تختفي الألعاب المخفية من القوائم. وتستمر في جمع الساعات وتبقى محسوبة ما لم تغيّر ذلك أدناه. لإخفاء لعبة انقر عليها بالزر الأيمن في القائمة؛ وعلى الهاتف اضغط على اللعبة أولًا.
إخفاء اللعبة
إظهار مجددًا
إظهار الكل مجددًا
تم إخفاء {name}.
تظهر {name} مجددًا.
تراجع
لا توجد ألعاب مخفية.
المخفية: {n}
المخفية
الظاهرة
الإخفاء في:
وقت اللعب والإنجازات
الإحصاءات والتقارير والأدوات
ملفات الحفظ ولقطات الشاشة والورشة
تطبيقات الهاتف والصوت والذكاء الاصطناعي
إظهار اللعبة المخفية ما دامت تعمل
عدم جمع الساعات وعدم فتح الإنجازات في الألعاب المخفية
احتساب الألعاب المخفية في المجاميع والتقدم
إظهار عدد الألعاب المخفية أسفل القائمة
""",
    "hi": """
छिपे हुए गेम
छिपे हुए गेम सूचियों से हट जाते हैं। वे घंटे जोड़ते रहते हैं और गिने जाते हैं, जब तक आप नीचे इसे न बदलें। छिपाने के लिए सूची में गेम पर राइट-क्लिक करें; फ़ोन पर पहले गेम पर टैप करें।
गेम छिपाएँ
फिर से दिखाएँ
सभी फिर से दिखाएँ
{name} छिपा दिया गया है।
{name} फिर से दिखाया जा रहा है।
पूर्ववत करें
कोई गेम छिपा नहीं है।
छिपे हुए: {n}
छिपे हुए
दिखने वाले
यहाँ छिपाएँ:
खेलने का समय और उपलब्धियाँ
आँकड़े, रिपोर्ट और टूल
सेव, स्क्रीनशॉट और वर्कशॉप
फ़ोन ऐप, आवाज़ और AI
छिपे हुए गेम को चलने के दौरान दिखाएँ
छिपे हुए गेम में घंटे न जोड़ें और उपलब्धियाँ न खोलें
छिपे हुए गेम को कुल योग और प्रगति में गिनें
सूची के नीचे दिखाएँ कि कितने गेम छिपे हैं
""",
    "ja": """
非表示のゲーム
非表示のゲームは一覧から消えます。下で変更しない限り、プレイ時間の加算も集計も続きます。非表示にするには一覧でゲームを右クリックします。スマートフォンでは先にゲームをタップします。
ゲームを非表示にする
再び表示
すべて再び表示
{name} を非表示にしました。
{name} を再び表示しています。
元に戻す
非表示のゲームはありません。
非表示: {n}
非表示
表示中
非表示にする場所:
プレイ時間と実績
統計、レポート、ツール
セーブデータ、スクリーンショット、ワークショップ
スマートフォンアプリ、音声、AI
非表示のゲームも実行中は表示する
非表示のゲームでは時間の加算も実績の解除もしない
非表示のゲームも合計と進捗に含める
非表示のゲームの数を一覧の下に表示する
""",
    "ko": """
숨긴 게임
숨긴 게임은 목록에서 사라집니다. 아래에서 바꾸지 않는 한 시간은 계속 쌓이고 합계에도 포함됩니다. 숨기려면 목록에서 게임을 마우스 오른쪽 버튼으로 클릭하세요. 휴대폰에서는 먼저 게임을 탭하세요.
게임 숨기기
다시 표시
모두 다시 표시
{name}을(를) 숨겼습니다.
{name}을(를) 다시 표시합니다.
실행 취소
숨긴 게임이 없습니다.
숨김: {n}
숨김
표시 중
숨길 위치:
플레이 시간과 도전 과제
통계, 보고서, 도구
세이브, 스크린샷, 창작마당
휴대폰 앱, 음성, AI
숨긴 게임도 실행 중에는 표시
숨긴 게임은 시간을 쌓지 않고 도전 과제도 달성하지 않기
숨긴 게임도 합계와 진행률에 포함
숨긴 게임 수를 목록 아래에 표시
""",
    "zh-CN": """
已隐藏的游戏
隐藏的游戏会从列表中消失。除非你在下面更改，否则它们会继续挂时长并计入统计。要隐藏游戏，请在列表中右键点击它；在手机上请先点按该游戏。
隐藏游戏
重新显示
全部重新显示
已隐藏 {name}。
已重新显示 {name}。
撤销
没有隐藏的游戏。
已隐藏：{n}
已隐藏
可见
隐藏位置：
游戏时长和成就
统计、报告和工具
存档、截图和创意工坊
手机应用、语音和 AI
隐藏的游戏在运行时仍然显示
不为隐藏的游戏挂时长，也不解锁成就
将隐藏的游戏计入总计和进度
在列表下方显示隐藏了多少游戏
""",
    "zh-TW": """
已隱藏的遊戲
隱藏的遊戲會從清單中消失。除非你在下面變更，否則它們會繼續累積時數並計入統計。要隱藏遊戲，請在清單中按右鍵；在手機上請先點一下該遊戲。
隱藏遊戲
重新顯示
全部重新顯示
已隱藏 {name}。
已重新顯示 {name}。
復原
沒有隱藏的遊戲。
已隱藏：{n}
已隱藏
可見
隱藏位置：
遊戲時數和成就
統計、報告和工具
存檔、螢幕擷圖和工作坊
手機應用程式、語音和 AI
隱藏的遊戲在執行時仍然顯示
不為隱藏的遊戲累積時數，也不解鎖成就
將隱藏的遊戲計入總計和進度
在清單下方顯示隱藏了多少遊戲
""",
}

TEXTS: dict[str, dict[str, str]] = {
    lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _BLOCKS.items()}
