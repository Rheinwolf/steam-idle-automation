"""Texts about savegames that are backed up by themselves (v3.3.4), in all 17 languages.

One row per key, in the order of ``LANGS``.
"""
from __future__ import annotations

LANGS = ("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi")

_ROWS: dict[str, tuple[str, ...]] = {
    "asv_title": (
        "Back up savegames automatically", "Spielstände automatisch sichern", "Sauvegarder les parties automatiquement", "Copiar partidas guardadas automáticamente", "Backup automatico dei salvataggi", "Backup automático dos jogos salvos",
        "Savegames automatisch back-uppen", "Automatyczne kopie zapisów gier", "Автоматические копии сохранений", "Автоматичні копії збережень", "Oyun kayıtlarını otomatik yedekle", "セーブデータの自動バックアップ",
        "自动备份存档", "自動備份存檔", "세이브 자동 백업", "نسخ احتياطي تلقائي لملفات الحفظ", "सेव गेम का अपने-आप बैकअप"),
    "asv_hint": (
        "When you stop playing a game, the program copies its savegames, but only if something has changed. Backups made by hand are never deleted by this. You put a backup back on the “Savegames” page.",
        "Wenn du ein Spiel beendest, kopiert das Programm seine Spielstände, aber nur, wenn sich etwas geändert hat. Von Hand gemachte Sicherungen löscht es dabei nie. Zurückspielen kannst du eine Sicherung auf der Seite „Spielstände“.",
        "Quand vous quittez un jeu, le programme copie ses sauvegardes, mais seulement si quelque chose a changé. Les copies faites à la main ne sont jamais supprimées. La restauration se fait sur la page des sauvegardes.",
        "Cuando cierras un juego, el programa copia sus partidas guardadas, pero solo si algo ha cambiado. Las copias hechas a mano nunca se borran. Para restaurar una copia, usa la página de partidas guardadas.",
        "Quando chiudi un gioco, il programma copia i suoi salvataggi, ma solo se qualcosa è cambiato. I backup fatti a mano non vengono mai eliminati. Il ripristino si fa nella pagina dei salvataggi.",
        "Quando você fecha um jogo, o programa copia os jogos salvos dele, mas só se algo mudou. Backups feitos à mão nunca são apagados. Para restaurar um backup, use a página de jogos salvos.",
        "Als je een game afsluit, kopieert het programma de savegames, maar alleen als er iets is veranderd. Back-ups die je zelf hebt gemaakt worden nooit verwijderd. Terugzetten doe je op de pagina met savegames.",
        "Gdy kończysz grę, program kopiuje jej zapisy, ale tylko jeśli coś się zmieniło. Kopie zrobione ręcznie nigdy nie są przy tym usuwane. Kopię przywrócisz na stronie zapisów gier.",
        "Когда вы закрываете игру, программа копирует её сохранения, но только если что-то изменилось. Копии, сделанные вручную, при этом никогда не удаляются. Восстановить копию можно на странице сохранений.",
        "Коли ви закриваєте гру, програма копіює її збереження, але лише якщо щось змінилося. Копії, зроблені вручну, при цьому ніколи не видаляються. Відновити копію можна на сторінці збережень.",
        "Bir oyunu kapattığınızda program kayıtlarını kopyalar, ama yalnızca bir şey değiştiyse. Elle yapılan yedekler asla silinmez. Bir yedeği oyun kayıtları sayfasından geri yükleyebilirsiniz.",
        "ゲームを終了すると、変更があった場合だけセーブデータをコピーします。手動で作ったバックアップは決して削除しません。復元はセーブデータのページで行います。",
        "当您退出游戏时，程序会复制它的存档，但仅在有变化时才复制。手动创建的备份绝不会因此被删除。可在存档页面恢复备份。",
        "當您結束遊戲時，程式會複製它的存檔，但僅在有變化時才複製。手動建立的備份絕不會因此被刪除。可在存檔頁面還原備份。",
        "게임을 끝내면 변경된 내용이 있을 때만 세이브 파일을 복사합니다. 직접 만든 백업은 절대 삭제하지 않습니다. 복원은 세이브 페이지에서 할 수 있습니다.",
        "عندما تُنهي لعبة، ينسخ البرنامج ملفات حفظها، ولكن فقط إذا تغيّر شيء. لا تُحذف أبدًا النسخ التي صنعتها يدويًا. يمكنك استعادة نسخة من صفحة ملفات الحفظ.",
        "जब आप कोई गेम बंद करते हैं, तो प्रोग्राम उसके सेव की कॉपी बनाता है, लेकिन केवल तब जब कुछ बदला हो। हाथ से बनाए गए बैकअप कभी नहीं हटाए जाते। बैकअप वापस लाने के लिए सेव गेम वाला पेज खोलें।"),
    "asv_on": (
        "Back up after playing", "Nach dem Spielen sichern", "Sauvegarder après avoir joué", "Copiar después de jugar", "Backup dopo aver giocato", "Fazer backup depois de jogar", "Back-up maken na het spelen", "Kopia po zakończeniu gry",
        "Копировать после игры", "Копіювати після гри", "Oyundan sonra yedekle", "プレイ後にバックアップ", "游戏结束后备份", "遊戲結束後備份", "플레이 후 백업", "نسخ احتياطي بعد اللعب", "खेलने के बाद बैकअप लें"),
    "asv_keep": (
        "Automatic backups per game (0 = all)", "Automatische Sicherungen je Spiel (0 = alle)", "Copies automatiques par jeu (0 = toutes)", "Copias automáticas por juego (0 = todas)", "Backup automatici per gioco (0 = tutti)", "Backups automáticos por jogo (0 = todos)",
        "Automatische back-ups per game (0 = alle)", "Automatyczne kopie na grę (0 = wszystkie)", "Автоматических копий на игру (0 = все)", "Автоматичних копій на гру (0 = усі)", "Oyun başına otomatik yedek (0 = hepsi)", "ゲームごとの自動バックアップ数 (0 = すべて)",
        "每个游戏的自动备份数（0 = 全部）", "每個遊戲的自動備份數（0 = 全部）", "게임당 자동 백업 수 (0 = 모두)", "النسخ التلقائية لكل لعبة (0 = الكل)", "हर गेम के स्वचालित बैकअप (0 = सभी)"),
    "asv_scope": (
        "Which games", "Welche Spiele", "Quels jeux", "Qué juegos", "Quali giochi", "Quais jogos", "Welke games", "Które gry", "Какие игры", "Які ігри", "Hangi oyunlar", "対象のゲーム", "哪些游戏", "哪些遊戲", "대상 게임", "أي الألعاب", "कौन से गेम"),
    "asv_scope_all": (
        "All that I play", "Alle, die ich spiele", "Tous ceux auxquels je joue", "Todos los que juego", "Tutti quelli a cui gioco", "Todos os que eu jogo", "Alle die ik speel", "Wszystkie, w które gram", "Все, в которые я играю", "Усі, у які я граю",
        "Oynadıklarımın hepsi", "プレイするすべてのゲーム", "我玩的所有游戏", "我玩的所有遊戲", "내가 플레이하는 모든 게임", "كل ما ألعبه", "जो भी मैं खेलता हूँ"),
    "asv_scope_only": (
        "Only those in the list", "Nur die in der Liste", "Seulement ceux de la liste", "Solo los de la lista", "Solo quelli dell'elenco", "Só os da lista", "Alleen die in de lijst", "Tylko te z listy", "Только из списка", "Лише зі списку",
        "Yalnızca listedekiler", "リストのゲームだけ", "仅列表中的游戏", "僅清單中的遊戲", "목록에 있는 게임만", "الموجودة في القائمة فقط", "केवल सूची वाले"),
    "asv_scope_except": (
        "All except those in the list", "Alle außer denen in der Liste", "Tous sauf ceux de la liste", "Todos menos los de la lista", "Tutti tranne quelli dell'elenco", "Todos, menos os da lista", "Alle behalve die in de lijst", "Wszystkie oprócz tych z listy",
        "Все, кроме списка", "Усі, крім списку", "Listedekiler dışında hepsi", "リスト以外のすべて", "除列表外的所有游戏", "除清單外的所有遊戲", "목록에 있는 게임 제외", "الكل عدا ما في القائمة", "सूची वालों को छोड़कर सभी"),
    "asv_games": (
        "List of games (AppIDs)", "Liste der Spiele (AppIDs)", "Liste des jeux (AppID)", "Lista de juegos (AppID)", "Elenco dei giochi (AppID)", "Lista de jogos (AppIDs)", "Lijst met games (AppID's)", "Lista gier (AppID)", "Список игр (AppID)", "Список ігор (AppID)",
        "Oyun listesi (AppID)", "ゲームのリスト (AppID)", "游戏列表（AppID）", "遊戲清單（AppID）", "게임 목록 (AppID)", "قائمة الألعاب (AppID)", "गेम की सूची (AppID)"),
    "asv_games_hint": (
        "Numbers with commas, for example 620, 440. The AppID is in the address of the store page.", "Zahlen mit Kommas, zum Beispiel 620, 440. Die AppID steht in der Adresse der Shopseite.", "Des nombres séparés par des virgules, par exemple 620, 440. L'AppID figure dans l'adresse de la page du magasin.",
        "Números separados por comas, por ejemplo 620, 440. La AppID está en la dirección de la página de la tienda.", "Numeri separati da virgole, per esempio 620, 440. L'AppID si trova nell'indirizzo della pagina del negozio.", "Números separados por vírgulas, por exemplo 620, 440. O AppID está no endereço da página da loja.",
        "Getallen met komma's, bijvoorbeeld 620, 440. De AppID staat in het adres van de winkelpagina.", "Liczby oddzielone przecinkami, na przykład 620, 440. AppID jest w adresie strony sklepu.", "Числа через запятую, например 620, 440. AppID указан в адресе страницы магазина.",
        "Числа через кому, наприклад 620, 440. AppID вказано в адресі сторінки крамниці.", "Virgülle ayrılmış sayılar, örneğin 620, 440. AppID mağaza sayfasının adresindedir.", "カンマ区切りの数字 (例: 620, 440)。AppID はストアページのアドレスにあります。",
        "用逗号分隔的数字，例如 620, 440。AppID 在商店页面的网址中。", "以逗號分隔的數字，例如 620, 440。AppID 在商店頁面的網址中。", "쉼표로 구분한 숫자, 예: 620, 440. AppID는 상점 페이지 주소에 있습니다.",
        "أرقام مفصولة بفواصل، مثل 620, 440. يوجد AppID في عنوان صفحة المتجر.", "अल्पविराम से अलग संख्याएँ, जैसे 620, 440। AppID स्टोर पेज के पते में होता है।"),
    "asv_wait": (
        "Seconds to wait after the game has ended", "Sekunden Wartezeit nach dem Ende des Spiels", "Secondes d'attente après la fin du jeu", "Segundos de espera tras cerrar el juego", "Secondi di attesa dopo la fine del gioco", "Segundos de espera depois que o jogo fecha",
        "Seconden wachten na het einde van de game", "Sekundy oczekiwania po zakończeniu gry", "Сколько секунд ждать после закрытия игры", "Скільки секунд чекати після закриття гри", "Oyun kapandıktan sonra beklenecek saniye", "ゲーム終了後に待つ秒数",
        "游戏结束后等待的秒数", "遊戲結束後等待的秒數", "게임 종료 후 대기 시간(초)", "ثواني الانتظار بعد انتهاء اللعبة", "गेम बंद होने के बाद कितने सेकंड रुकें"),
    "asv_start": (
        "Also back up when a game starts", "Auch beim Start eines Spiels sichern", "Sauvegarder aussi au démarrage d'un jeu", "Copiar también al iniciar un juego", "Backup anche all'avvio di un gioco", "Fazer backup também quando um jogo começa",
        "Ook een back-up maken als een game start", "Kopia także przy uruchomieniu gry", "Копировать и при запуске игры", "Копіювати також під час запуску гри", "Oyun başlarken de yedekle", "ゲーム開始時にもバックアップ",
        "游戏启动时也备份", "遊戲啟動時也備份", "게임을 시작할 때도 백업", "نسخ احتياطي عند بدء اللعبة أيضًا", "गेम शुरू होने पर भी बैकअप लें"),
    "asv_every": (
        "Also while playing, every … minutes (0 = no)", "Auch während des Spielens, alle … Minuten (0 = nein)", "Aussi en cours de jeu, toutes les … minutes (0 = non)", "También mientras juegas, cada … minutos (0 = no)", "Anche mentre giochi, ogni … minuti (0 = no)",
        "Também durante o jogo, a cada … minutos (0 = não)", "Ook tijdens het spelen, elke … minuten (0 = nee)", "Także w trakcie gry, co … minut (0 = nie)", "И во время игры, каждые … минут (0 = нет)", "Також під час гри, кожні … хвилин (0 = ні)",
        "Oynarken de, her … dakikada bir (0 = hayır)", "プレイ中も … 分ごと (0 = しない)", "游戏过程中也每隔 … 分钟（0 = 否）", "遊戲過程中也每隔 … 分鐘（0 = 否）", "플레이 중에도 …분마다 (0 = 안 함)", "أثناء اللعب أيضًا، كل … دقيقة (0 = لا)", "खेलते समय भी, हर … मिनट में (0 = नहीं)"),
    "asv_every_hint": (
        "Good for long evenings. A copy made in the very moment the game saves can be incomplete; the next one replaces it.", "Gut für lange Abende. Eine Kopie genau in dem Moment, in dem das Spiel speichert, kann unvollständig sein; die nächste macht das wett.",
        "Utile pour les longues soirées. Une copie faite au moment précis où le jeu enregistre peut être incomplète ; la suivante y remédie.", "Útil para noches largas. Una copia hecha justo cuando el juego guarda puede quedar incompleta; la siguiente lo arregla.",
        "Utile nelle serate lunghe. Una copia fatta proprio mentre il gioco salva può essere incompleta; la successiva rimedia.", "Bom para noites longas. Uma cópia feita bem na hora em que o jogo salva pode ficar incompleta; a próxima resolve.",
        "Handig voor lange avonden. Een kopie op precies het moment dat de game opslaat kan onvolledig zijn; de volgende maakt dat goed.", "Dobre na długie wieczory. Kopia zrobiona dokładnie w chwili zapisu gry może być niepełna; następna to naprawi.",
        "Удобно для долгих вечеров. Копия, сделанная в момент записи игры, может быть неполной; следующая это исправит.", "Зручно для довгих вечорів. Копія, зроблена саме в мить запису гри, може бути неповною; наступна це виправить.",
        "Uzun geceler için iyidir. Tam oyun kaydederken alınan bir kopya eksik olabilir; bir sonraki bunu düzeltir.", "長時間のプレイに便利です。ゲームの保存中に作られたコピーは不完全なことがありますが、次のコピーで補われます。",
        "适合长时间游玩。恰好在游戏保存时制作的副本可能不完整，下一个副本会弥补。", "適合長時間遊玩。恰好在遊戲存檔時製作的副本可能不完整，下一個副本會彌補。", "오래 플레이할 때 좋습니다. 게임이 저장하는 바로 그 순간의 복사본은 불완전할 수 있지만 다음 복사본이 보완합니다.",
        "مفيد للأمسيات الطويلة. قد تكون النسخة المصنوعة في لحظة حفظ اللعبة غير مكتملة، والنسخة التالية تعوّض ذلك.", "लंबे समय तक खेलने के लिए अच्छा। ठीक उसी पल बनी कॉपी, जब गेम सेव कर रहा हो, अधूरी हो सकती है; अगली कॉपी इसे ठीक कर देती है।"),
    "asv_min": (
        "Only after at least … minutes of playing", "Erst ab … Minuten Spielzeit", "Seulement après au moins … minutes de jeu", "Solo tras al menos … minutos de juego", "Solo dopo almeno … minuti di gioco", "Só depois de pelo menos … minutos de jogo", "Pas na minstens … minuten spelen",
        "Dopiero po co najmniej … minutach gry", "Только если играли не меньше … минут", "Лише якщо грали щонайменше … хвилин", "Yalnızca en az … dakika oynandıysa", "… 分以上プレイした場合のみ", "仅在至少玩了 … 分钟后", "僅在至少玩了 … 分鐘後", "…분 이상 플레이한 경우에만",
        "فقط بعد … دقيقة من اللعب على الأقل", "कम से कम … मिनट खेलने के बाद ही"),
    "asv_days": (
        "Delete automatic backups after … days (0 = never)", "Automatische Sicherungen nach … Tagen löschen (0 = nie)", "Supprimer les copies automatiques après … jours (0 = jamais)", "Borrar las copias automáticas tras … días (0 = nunca)", "Elimina i backup automatici dopo … giorni (0 = mai)",
        "Apagar backups automáticos depois de … dias (0 = nunca)", "Automatische back-ups verwijderen na … dagen (0 = nooit)", "Usuwaj automatyczne kopie po … dniach (0 = nigdy)", "Удалять автоматические копии через … дней (0 = никогда)", "Видаляти автоматичні копії через … днів (0 = ніколи)",
        "Otomatik yedekleri … gün sonra sil (0 = asla)", "自動バックアップを … 日後に削除 (0 = しない)", "… 天后删除自动备份（0 = 从不）", "… 天後刪除自動備份（0 = 從不）", "…일 후 자동 백업 삭제 (0 = 안 함)", "حذف النسخ التلقائية بعد … يومًا (0 = أبدًا)", "… दिन बाद स्वचालित बैकअप हटाएँ (0 = कभी नहीं)"),
    "asv_days_hint": (
        "The newest automatic backup of every game always stays, whatever its age.", "Die neueste automatische Sicherung jedes Spiels bleibt immer, egal wie alt sie ist.", "La copie automatique la plus récente de chaque jeu reste toujours, quel que soit son âge.", "La copia automática más reciente de cada juego se queda siempre, tenga la edad que tenga.",
        "Il backup automatico più recente di ogni gioco resta sempre, a qualunque età.", "O backup automático mais recente de cada jogo sempre fica, não importa a idade.", "De nieuwste automatische back-up van elke game blijft altijd, hoe oud die ook is.", "Najnowsza automatyczna kopia każdej gry zostaje zawsze, niezależnie od wieku.",
        "Самая новая автоматическая копия каждой игры остаётся всегда, сколько бы ей ни было.", "Найновіша автоматична копія кожної гри лишається завжди, незалежно від віку.", "Her oyunun en yeni otomatik yedeği, ne kadar eski olursa olsun kalır.", "各ゲームの最新の自動バックアップは、古くなっても必ず残ります。",
        "每个游戏最新的自动备份始终保留，无论多旧。", "每個遊戲最新的自動備份始終保留，無論多舊。", "각 게임의 가장 최근 자동 백업은 오래되어도 항상 남습니다.", "تبقى أحدث نسخة تلقائية لكل لعبة دائمًا مهما كان عمرها.", "हर गेम का सबसे नया स्वचालित बैकअप हमेशा रहता है, चाहे कितना भी पुराना हो।"),
    "asv_max_mb": (
        "Leave out games with savegames above … MB", "Spiele mit Spielständen über … MB auslassen", "Ignorer les jeux dont les sauvegardes dépassent … Mo", "Omitir juegos con partidas guardadas de más de … MB", "Salta i giochi con salvataggi oltre … MB", "Pular jogos com jogos salvos acima de … MB",
        "Games met savegames boven … MB overslaan", "Pomijaj gry z zapisami powyżej … MB", "Пропускать игры с сохранениями больше … МБ", "Пропускати ігри зі збереженнями понад … МБ", "Kayıtları … MB'tan büyük oyunları atla", "セーブデータが … MB を超えるゲームは除外", "跳过存档超过 … MB 的游戏", "略過存檔超過 … MB 的遊戲",
        "세이브가 … MB를 넘는 게임은 제외", "تجاهل الألعاب التي تتجاوز ملفات حفظها … ميغابايت", "… MB से बड़े सेव वाले गेम छोड़ें"),
    "asv_total_mb": (
        "Room for all automatic backups together in MB (0 = no limit)", "Platz für alle automatischen Sicherungen zusammen in MB (0 = keine Grenze)", "Espace pour toutes les copies automatiques en Mo (0 = sans limite)", "Espacio para todas las copias automáticas en MB (0 = sin límite)",
        "Spazio per tutti i backup automatici in MB (0 = senza limite)", "Espaço para todos os backups automáticos em MB (0 = sem limite)", "Ruimte voor alle automatische back-ups samen in MB (0 = geen limiet)", "Miejsce na wszystkie automatyczne kopie w MB (0 = bez limitu)",
        "Место для всех автоматических копий в МБ (0 = без ограничения)", "Місце для всіх автоматичних копій у МБ (0 = без обмеження)", "Tüm otomatik yedekler için yer, MB (0 = sınırsız)", "自動バックアップ全体の容量 (MB、0 = 制限なし)", "所有自动备份的总空间，MB（0 = 不限）", "所有自動備份的總空間，MB（0 = 不限）",
        "모든 자동 백업의 총 공간(MB, 0 = 제한 없음)", "المساحة لجميع النسخ التلقائية بالميغابايت (0 = بلا حد)", "सभी स्वचालित बैकअप के लिए कुल जगह, MB (0 = कोई सीमा नहीं)"),
    "asv_tell": (
        "Messages about automatic backups", "Meldungen über automatische Sicherungen", "Messages sur les copies automatiques", "Avisos sobre las copias automáticas", "Messaggi sui backup automatici", "Avisos sobre os backups automáticos", "Meldingen over automatische back-ups", "Powiadomienia o automatycznych kopiach",
        "Сообщения об автоматических копиях", "Повідомлення про автоматичні копії", "Otomatik yedekler hakkında bildirimler", "自動バックアップの通知", "关于自动备份的消息", "關於自動備份的訊息", "자동 백업 알림", "رسائل عن النسخ التلقائية", "स्वचालित बैकअप के बारे में संदेश"),
    "asv_tell_trouble": (
        "Only when something went wrong", "Nur wenn etwas schiefging", "Seulement en cas de problème", "Solo si algo falló", "Solo se qualcosa è andato storto", "Só quando algo deu errado", "Alleen als er iets misging", "Tylko gdy coś poszło nie tak", "Только если что-то пошло не так", "Лише якщо щось пішло не так",
        "Yalnızca bir sorun olursa", "問題があったときだけ", "仅在出错时", "僅在出錯時", "문제가 있을 때만", "فقط عند حدوث خطأ", "केवल कुछ गड़बड़ होने पर"),
    "asv_tell_all": (
        "After every backup", "Nach jeder Sicherung", "Après chaque copie", "Después de cada copia", "Dopo ogni backup", "Depois de cada backup", "Na elke back-up", "Po każdej kopii", "После каждой копии", "Після кожної копії", "Her yedekten sonra", "バックアップのたびに", "每次备份后", "每次備份後", "백업할 때마다", "بعد كل نسخة", "हर बैकअप के बाद"),
    "asv_tell_none": (
        "Never", "Nie", "Jamais", "Nunca", "Mai", "Nunca", "Nooit", "Nigdy", "Никогда", "Ніколи", "Asla", "しない", "从不", "從不", "안 함", "أبدًا", "कभी नहीं"),
    "asv_now": (
        "Back up what has changed", "Geändertes jetzt sichern", "Sauvegarder ce qui a changé", "Copiar lo que ha cambiado", "Backup di ciò che è cambiato", "Fazer backup do que mudou", "Back-up maken van wat veranderd is", "Skopiuj to, co się zmieniło", "Скопировать изменившееся", "Скопіювати змінене",
        "Değişenleri yedekle", "変更分をバックアップ", "备份已更改的存档", "備份已變更的存檔", "변경된 항목 백업", "نسخ ما تغيّر", "जो बदला है उसका बैकअप लें"),
    "asv_open": (
        "Show savegames", "Spielstände zeigen", "Afficher les sauvegardes", "Mostrar partidas guardadas", "Mostra i salvataggi", "Mostrar jogos salvos", "Savegames tonen", "Pokaż zapisy gier", "Показать сохранения", "Показати збереження", "Oyun kayıtlarını göster", "セーブデータを表示", "显示存档", "顯示存檔", "세이브 보기", "عرض ملفات الحفظ", "सेव गेम दिखाएँ"),
    "asv_more": (
        "All options", "Alle Optionen", "Toutes les options", "Todas las opciones", "Tutte le opzioni", "Todas as opções", "Alle opties", "Wszystkie opcje", "Все настройки", "Усі параметри", "Tüm seçenekler", "すべてのオプション", "所有选项", "所有選項", "모든 옵션", "كل الخيارات", "सभी विकल्प"),
    "asv_failed": (
        "The savegames could not be backed up: {detail}", "Die Spielstände konnten nicht gesichert werden: {detail}", "Les sauvegardes n'ont pas pu être copiées : {detail}", "No se pudieron copiar las partidas guardadas: {detail}", "Impossibile fare il backup dei salvataggi: {detail}", "Não foi possível fazer o backup dos jogos salvos: {detail}",
        "De savegames konden niet worden geback-upt: {detail}", "Nie udało się skopiować zapisów gier: {detail}", "Не удалось скопировать сохранения: {detail}", "Не вдалося скопіювати збереження: {detail}", "Oyun kayıtları yedeklenemedi: {detail}", "セーブデータをバックアップできませんでした: {detail}",
        "无法备份存档：{detail}", "無法備份存檔：{detail}", "세이브를 백업하지 못했습니다: {detail}", "تعذّر نسخ ملفات الحفظ: {detail}", "सेव गेम का बैकअप नहीं हो सका: {detail}"),
    "asv_nothing": (
        "No savegames of {name} found on this PC, so there is nothing to back up.", "Auf diesem PC liegen keine Spielstände von {name}, es gibt also nichts zu sichern.", "Aucune sauvegarde de {name} sur ce PC, il n'y a donc rien à copier.", "No hay partidas guardadas de {name} en este PC, así que no hay nada que copiar.",
        "Nessun salvataggio di {name} su questo PC, quindi non c'è nulla da copiare.", "Nenhum jogo salvo de {name} neste PC, então não há nada para copiar.", "Geen savegames van {name} op deze pc gevonden, dus er valt niets te back-uppen.", "Na tym PC nie ma zapisów gry {name}, więc nie ma czego kopiować.",
        "На этом ПК нет сохранений {name}, копировать нечего.", "На цьому ПК немає збережень {name}, копіювати нічого.", "Bu PC'de {name} için kayıt bulunamadı, yedeklenecek bir şey yok.", "この PC に {name} のセーブデータが見つからないため、バックアップするものはありません。",
        "此电脑上没有找到 {name} 的存档，因此没有可备份的内容。", "此電腦上沒有找到 {name} 的存檔，因此沒有可備份的內容。", "이 PC에 {name}의 세이브가 없어 백업할 것이 없습니다.", "لا توجد ملفات حفظ للعبة {name} على هذا الحاسوب، فلا شيء لنسخه.", "इस PC पर {name} के सेव नहीं मिले, इसलिए बैकअप के लिए कुछ नहीं है।"),
    "asv_saved": (
        "Savegames backed up: {names}", "Spielstände gesichert: {names}", "Sauvegardes copiées : {names}", "Partidas guardadas copiadas: {names}", "Backup dei salvataggi fatto: {names}", "Backup dos jogos salvos feito: {names}", "Back-up van savegames gemaakt: {names}", "Skopiowano zapisy gier: {names}",
        "Сохранения скопированы: {names}", "Збереження скопійовано: {names}", "Oyun kayıtları yedeklendi: {names}", "セーブデータをバックアップしました: {names}", "已备份存档：{names}", "已備份存檔：{names}", "세이브 백업 완료: {names}", "نُسخت ملفات الحفظ: {names}", "सेव गेम का बैकअप हुआ: {names}"),
    "asv_plain": (
        "Games whose savegames were backed up: {n}", "Spiele, deren Spielstände gesichert wurden: {n}", "Jeux dont les sauvegardes ont été copiées : {n}", "Juegos cuyas partidas se han copiado: {n}", "Giochi con backup dei salvataggi: {n}", "Jogos com backup feito: {n}", "Games waarvan de savegames zijn geback-upt: {n}",
        "Gry ze skopiowanymi zapisami: {n}", "Игр со скопированными сохранениями: {n}", "Ігор зі скопійованими збереженнями: {n}", "Kayıtları yedeklenen oyun sayısı: {n}", "セーブデータをバックアップしたゲーム数: {n}", "已备份存档的游戏数：{n}", "已備份存檔的遊戲數：{n}", "세이브가 백업된 게임 수: {n}", "عدد الألعاب التي نُسخت ملفات حفظها: {n}", "जिन गेम के सेव का बैकअप हुआ: {n}"),
    "asv_plain_bad": (
        "Problems while backing up savegames: {n}. The log on the PC has the details.", "Probleme beim Sichern der Spielstände: {n}. Einzelheiten stehen im Protokoll am PC.", "Problèmes lors de la copie des sauvegardes : {n}. Les détails sont dans le journal du PC.", "Problemas al copiar partidas guardadas: {n}. Los detalles están en el registro del PC.",
        "Problemi nel backup dei salvataggi: {n}. I dettagli sono nel registro del PC.", "Problemas no backup dos jogos salvos: {n}. Os detalhes estão no registro do PC.", "Problemen bij het back-uppen van savegames: {n}. De details staan in het logboek op de pc.", "Problemy przy kopiowaniu zapisów gier: {n}. Szczegóły są w dzienniku na PC.",
        "Проблем при копировании сохранений: {n}. Подробности в журнале на ПК.", "Проблем під час копіювання збережень: {n}. Подробиці в журналі на ПК.", "Oyun kayıtları yedeklenirken sorun sayısı: {n}. Ayrıntılar PC'deki günlükte.", "セーブデータのバックアップ中の問題: {n}。詳細は PC のログにあります。",
        "备份存档时出现的问题：{n}。详情见电脑上的日志。", "備份存檔時出現的問題：{n}。詳情見電腦上的記錄。", "세이브 백업 중 문제: {n}. 자세한 내용은 PC의 로그에 있습니다.", "مشكلات أثناء نسخ ملفات الحفظ: {n}. التفاصيل في سجل الحاسوب.", "सेव गेम के बैकअप में समस्याएँ: {n}। विवरण PC के लॉग में है।"),
    "asv_result": (
        "Backed up: {n} ({size}), unchanged: {same}", "Gesichert: {n} ({size}), unverändert: {same}", "Copiés : {n} ({size}), inchangés : {same}", "Copiados: {n} ({size}), sin cambios: {same}", "Copiati: {n} ({size}), invariati: {same}", "Copiados: {n} ({size}), sem mudança: {same}", "Geback-upt: {n} ({size}), ongewijzigd: {same}",
        "Skopiowane: {n} ({size}), bez zmian: {same}", "Скопировано: {n} ({size}), без изменений: {same}", "Скопійовано: {n} ({size}), без змін: {same}", "Yedeklenen: {n} ({size}), değişmeyen: {same}", "バックアップ済み: {n} ({size})、変更なし: {same}", "已备份：{n}（{size}），未更改：{same}", "已備份：{n}（{size}），未變更：{same}",
        "백업됨: {n} ({size}), 변경 없음: {same}", "نُسخ: {n} ({size})، دون تغيير: {same}", "बैकअप हुए: {n} ({size}), बिना बदलाव: {same}"),
    "asv_problems": (
        "problems: {n}", "Probleme: {n}", "problèmes : {n}", "problemas: {n}", "problemi: {n}", "problemas: {n}", "problemen: {n}", "problemy: {n}", "проблем: {n}", "проблем: {n}", "sorun: {n}", "問題: {n}", "问题：{n}", "問題：{n}", "문제: {n}", "مشكلات: {n}", "समस्याएँ: {n}"),
    "asv_running": (
        "Backing up savegames …", "Spielstände werden gesichert …", "Copie des sauvegardes en cours …", "Copiando partidas guardadas …", "Backup dei salvataggi in corso …", "Fazendo backup dos jogos salvos …", "Back-up van savegames wordt gemaakt …", "Kopiowanie zapisów gier …", "Копирование сохранений …", "Копіювання збережень …",
        "Oyun kayıtları yedekleniyor …", "セーブデータをバックアップ中 …", "正在备份存档 …", "正在備份存檔 …", "세이브 백업 중 …", "جارٍ نسخ ملفات الحفظ …", "सेव गेम का बैकअप हो रहा है …"),
    "asv_cannot": (
        "On this system Steam does not say which game is running, so backups are only made with the button.", "Auf diesem System verrät Steam nicht, welches Spiel läuft. Gesichert wird hier nur über den Knopf.", "Sur ce système, Steam n'indique pas quel jeu tourne ; les copies ne se font donc qu'avec le bouton.",
        "En este sistema Steam no dice qué juego está abierto, así que solo se copia con el botón.", "Su questo sistema Steam non dice quale gioco è in esecuzione: il backup si fa solo con il pulsante.", "Neste sistema o Steam não informa qual jogo está aberto, então o backup só é feito pelo botão.",
        "Op dit systeem zegt Steam niet welke game draait, dus back-ups worden alleen met de knop gemaakt.", "W tym systemie Steam nie podaje, która gra działa, więc kopie powstają tylko przyciskiem.", "В этой системе Steam не сообщает, какая игра запущена, поэтому копии делаются только кнопкой.",
        "У цій системі Steam не повідомляє, яка гра запущена, тому копії робляться лише кнопкою.", "Bu sistemde Steam hangi oyunun çalıştığını söylemez, bu yüzden yedekler yalnızca düğmeyle alınır.", "このシステムでは実行中のゲームを Steam が知らせないため、バックアップはボタンでのみ行われます。",
        "在此系统上，Steam 不会告知正在运行哪个游戏，因此只能通过按钮备份。", "在此系統上，Steam 不會告知正在執行哪個遊戲，因此只能透過按鈕備份。", "이 시스템에서는 Steam이 실행 중인 게임을 알려 주지 않아 버튼으로만 백업됩니다.",
        "على هذا النظام لا يخبر Steam أي لعبة تعمل، لذا تُصنع النسخ بالزر فقط.", "इस सिस्टम पर Steam नहीं बताता कि कौन सा गेम चल रहा है, इसलिए बैकअप केवल बटन से होता है।"),
    "asv_playing": (
        "You are playing: {names}. The backup follows when you stop.", "Du spielst gerade: {names}. Gesichert wird, wenn du aufhörst.", "Vous jouez à : {names}. La copie suivra à la fin.", "Estás jugando a: {names}. La copia se hará al terminar.", "Stai giocando a: {names}. Il backup arriva quando smetti.", "Você está jogando: {names}. O backup vem quando você parar.",
        "Je speelt nu: {names}. De back-up volgt als je stopt.", "Grasz teraz w: {names}. Kopia powstanie, gdy skończysz.", "Вы играете: {names}. Копия будет сделана, когда закончите.", "Ви граєте: {names}. Копію буде зроблено, коли закінчите.", "Şu an oynadığınız: {names}. Bitirince yedeklenir.", "プレイ中: {names}。終了するとバックアップします。",
        "您正在玩：{names}。结束后会进行备份。", "您正在玩：{names}。結束後會進行備份。", "플레이 중: {names}. 끝내면 백업합니다.", "أنت تلعب الآن: {names}. ستُصنع النسخة عند التوقف.", "आप अभी खेल रहे हैं: {names}। बंद करने पर बैकअप होगा।"),
    "asv_waits": (
        "Waiting for you to play a game.", "Wartet darauf, dass du etwas spielst.", "En attente d'une partie.", "Esperando a que juegues a algo.", "In attesa che tu giochi a qualcosa.", "Esperando você jogar alguma coisa.", "Wacht tot je een game speelt.", "Czeka, aż w coś zagrasz.", "Ждёт, когда вы во что-нибудь сыграете.", "Чекає, коли ви у щось зіграєте.",
        "Bir oyun oynamanızı bekliyor.", "ゲームのプレイを待っています。", "正在等待您玩游戏。", "正在等待您玩遊戲。", "게임 플레이를 기다리는 중입니다.", "بانتظار أن تلعب لعبة.", "आपके कोई गेम खेलने का इंतज़ार है।"),
    "save_tag_auto": (
        "Automatic", "Automatisch", "Automatique", "Automática", "Automatico", "Automático", "Automatisch", "Automatyczna", "Автоматически", "Автоматично", "Otomatik", "自動", "自动", "自動", "자동", "تلقائية", "स्वचालित"),
    # the page of the phones
    "asv_count": (
        "Backups: {n}, automatic: {auto}", "Sicherungen: {n}, davon automatisch: {auto}", "Copies : {n}, dont automatiques : {auto}", "Copias: {n}, automáticas: {auto}", "Backup: {n}, automatici: {auto}", "Backups: {n}, automáticos: {auto}", "Back-ups: {n}, automatisch: {auto}", "Kopie: {n}, automatyczne: {auto}",
        "Копий: {n}, автоматических: {auto}", "Копій: {n}, автоматичних: {auto}", "Yedek: {n}, otomatik: {auto}", "バックアップ: {n}、自動: {auto}", "备份：{n}，自动：{auto}", "備份：{n}，自動：{auto}", "백업: {n}, 자동: {auto}", "النسخ: {n}، التلقائية: {auto}", "बैकअप: {n}, स्वचालित: {auto}"),
    "asv_files": (
        "Files: {n}", "Dateien: {n}", "Fichiers : {n}", "Archivos: {n}", "File: {n}", "Arquivos: {n}", "Bestanden: {n}", "Pliki: {n}", "Файлов: {n}", "Файлів: {n}", "Dosya: {n}", "ファイル: {n}", "文件：{n}", "檔案：{n}", "파일: {n}", "الملفات: {n}", "फ़ाइलें: {n}"),
    "asv_none": (
        "There are no backups yet.", "Es gibt noch keine Sicherungen.", "Il n'y a pas encore de copies.", "Todavía no hay copias.", "Non ci sono ancora backup.", "Ainda não há backups.", "Er zijn nog geen back-ups.", "Nie ma jeszcze kopii.", "Копий пока нет.", "Копій поки немає.", "Henüz yedek yok.",
        "バックアップはまだありません。", "还没有备份。", "還沒有備份。", "아직 백업이 없습니다.", "لا توجد نسخ بعد.", "अभी कोई बैकअप नहीं है।"),
    "asv_one": (
        "Back up this game now", "Dieses Spiel jetzt sichern", "Sauvegarder ce jeu maintenant", "Copiar este juego ahora", "Backup di questo gioco ora", "Fazer backup deste jogo agora", "Nu een back-up van deze game", "Skopiuj teraz tę grę", "Скопировать эту игру сейчас", "Скопіювати цю гру зараз",
        "Bu oyunu şimdi yedekle", "このゲームを今すぐバックアップ", "立即备份此游戏", "立即備份此遊戲", "이 게임 지금 백업", "نسخ هذه اللعبة الآن", "इस गेम का अभी बैकअप लें"),
    "asv_off": (
        "Automatic backups are off. You can turn them on in the settings of the PC.", "Automatisches Sichern ist aus. Einschalten kannst du es in den Einstellungen des PCs.", "La copie automatique est désactivée. Vous pouvez l'activer dans les réglages du PC.", "La copia automática está desactivada. Puedes activarla en los ajustes del PC.",
        "Il backup automatico è disattivato. Puoi attivarlo nelle impostazioni del PC.", "O backup automático está desligado. Você pode ligá-lo nas configurações do PC.", "Automatische back-ups staan uit. Je kunt ze aanzetten in de instellingen van de pc.", "Automatyczne kopie są wyłączone. Włączysz je w ustawieniach PC.",
        "Автоматические копии выключены. Включить их можно в настройках ПК.", "Автоматичні копії вимкнено. Увімкнути їх можна в налаштуваннях ПК.", "Otomatik yedekleme kapalı. PC'nin ayarlarından açabilirsiniz.", "自動バックアップはオフです。PC の設定でオンにできます。",
        "自动备份已关闭。可在电脑的设置中开启。", "自動備份已關閉。可在電腦的設定中開啟。", "자동 백업이 꺼져 있습니다. PC 설정에서 켤 수 있습니다.", "النسخ التلقائي متوقف. يمكنك تشغيله من إعدادات الحاسوب.", "स्वचालित बैकअप बंद है। इसे PC की सेटिंग में चालू कर सकते हैं।"),
    "asv_show_all": (
        "All", "Alle", "Tous", "Todos", "Tutti", "Todos", "Alle", "Wszystkie", "Все", "Усі", "Hepsi", "すべて", "全部", "全部", "모두", "الكل", "सभी"),
    "asv_show_auto": (
        "Automatic", "Automatisch", "Automatiques", "Automáticas", "Automatici", "Automáticos", "Automatisch", "Automatyczne", "Автоматические", "Автоматичні", "Otomatik", "自動", "自动", "自動", "자동", "تلقائية", "स्वचालित"),
    "asv_show_hand": (
        "By hand", "Von Hand", "À la main", "A mano", "A mano", "À mão", "Met de hand", "Ręczne", "Вручную", "Вручну", "Elle", "手動", "手动", "手動", "수동", "يدوية", "हाथ से"),
    "ph_saves": (
        "Which phones may see the savegame backups", "Welche Handys die Spielstand-Sicherungen sehen dürfen", "Téléphones autorisés à voir les copies de sauvegardes", "Qué móviles pueden ver las copias de partidas", "Quali telefoni possono vedere i backup dei salvataggi", "Quais celulares podem ver os backups dos jogos salvos",
        "Welke telefoons de back-ups van savegames mogen zien", "Które telefony mogą widzieć kopie zapisów gier", "Каким телефонам видны копии сохранений", "Яким телефонам видно копії збережень", "Oyun kaydı yedeklerini hangi telefonlar görebilir", "セーブデータのバックアップを見られるスマホ",
        "哪些手机可以查看存档备份", "哪些手機可以查看存檔備份", "세이브 백업을 볼 수 있는 휴대폰", "أي الهواتف يمكنها رؤية نسخ ملفات الحفظ", "कौन से फ़ोन सेव गेम के बैकअप देख सकते हैं"),
    "ph_saves_hint": (
        "Only the names of the games and the date and size of the backups go to those phones, never a file. A phone that may control can also start a backup.", "An diese Handys gehen nur die Namen der Spiele sowie Datum und Größe der Sicherungen, nie eine Datei. Ein Handy, das steuern darf, kann auch eine Sicherung starten.",
        "Seuls les noms des jeux, la date et la taille des copies vont à ces téléphones, jamais un fichier. Un téléphone qui peut commander peut aussi lancer une copie.", "A esos móviles solo van los nombres de los juegos y la fecha y el tamaño de las copias, nunca un archivo. Un móvil que puede controlar también puede iniciar una copia.",
        "A quei telefoni vanno solo i nomi dei giochi e la data e la dimensione dei backup, mai un file. Un telefono che può comandare può anche avviare un backup.", "Para esses celulares vão só os nomes dos jogos e a data e o tamanho dos backups, nunca um arquivo. Um celular que pode controlar também pode iniciar um backup.",
        "Alleen de namen van de games en de datum en grootte van de back-ups gaan naar die telefoons, nooit een bestand. Een telefoon die mag bedienen kan ook een back-up starten.", "Na te telefony trafiają tylko nazwy gier oraz data i rozmiar kopii, nigdy plik. Telefon, który może sterować, może też uruchomić kopię.",
        "На эти телефоны передаются только названия игр, дата и размер копий, но никогда не сами файлы. Телефон с правом управления может и запустить копирование.", "На ці телефони передаються лише назви ігор, дата й розмір копій, але ніколи не самі файли. Телефон із правом керування може й запустити копіювання.",
        "Bu telefonlara yalnızca oyunların adları ile yedeklerin tarihi ve boyutu gider, asla bir dosya gitmez. Kontrol edebilen bir telefon yedekleme de başlatabilir.", "これらのスマホに送られるのはゲーム名とバックアップの日時とサイズだけで、ファイルは決して送られません。操作できるスマホはバックアップを開始することもできます。",
        "只会向这些手机发送游戏名称以及备份的日期和大小，绝不发送文件。可以控制的手机还能启动备份。", "只會向這些手機傳送遊戲名稱以及備份的日期和大小，絕不傳送檔案。可以控制的手機還能啟動備份。", "해당 휴대폰에는 게임 이름과 백업의 날짜 및 크기만 전송되며 파일은 절대 전송되지 않습니다. 제어할 수 있는 휴대폰은 백업을 시작할 수도 있습니다.",
        "لا يُرسل إلى تلك الهواتف سوى أسماء الألعاب وتاريخ النسخ وحجمها، ولا يُرسل أي ملف أبدًا. ويمكن لهاتف مسموح له بالتحكم أن يبدأ نسخة أيضًا.", "उन फ़ोन पर केवल गेम के नाम और बैकअप की तारीख़ और आकार जाते हैं, कभी कोई फ़ाइल नहीं। नियंत्रण वाला फ़ोन बैकअप शुरू भी कर सकता है।"),
    "ph_no_saves": (
        "This phone may not see the savegame backups.", "Dieses Handy darf die Spielstand-Sicherungen nicht sehen.", "Ce téléphone ne peut pas voir les copies de sauvegardes.", "Este móvil no puede ver las copias de partidas.", "Questo telefono non può vedere i backup dei salvataggi.", "Este celular não pode ver os backups dos jogos salvos.",
        "Deze telefoon mag de back-ups van savegames niet zien.", "Ten telefon nie może widzieć kopii zapisów gier.", "Этому телефону нельзя видеть копии сохранений.", "Цьому телефону не можна бачити копії збережень.", "Bu telefon oyun kaydı yedeklerini göremez.", "このスマホではセーブデータのバックアップを見られません。",
        "这部手机不能查看存档备份。", "這支手機不能查看存檔備份。", "이 휴대폰은 세이브 백업을 볼 수 없습니다.", "لا يُسمح لهذا الهاتف برؤية نسخ ملفات الحفظ.", "यह फ़ोन सेव गेम के बैकअप नहीं देख सकता।"),
}

TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
KEYS = tuple(_ROWS)
assert all(len(row) == len(LANGS) for row in _ROWS.values()), [k for k, row in _ROWS.items() if len(row) != len(LANGS)]
