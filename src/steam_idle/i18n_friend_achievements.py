"""Texts of the comparison of achievements with friends (v3.2.6) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of ``KEYS``. What the comparison of hours says as well comes from ``i18n_friend_hours``.
"""
from __future__ import annotations

KEYS = tuple("""
fa_title fa_hint fa_shared_hint
fa_col_unlocked fa_col_perfect fa_col_average fa_col_started fa_col_best
fa_by_unlocked fa_by_perfect fa_by_average fa_show fa_show_all fa_show_theirs fa_show_mine
fa_started fa_min_total fa_unplayed fa_secret fa_single fa_hours
fa_line_above fa_line_below fa_line_two fa_done fa_why_private fa_detail_hint
fa_col_achievement fa_col_text fa_col_rare fa_yes fa_loading fa_no_achievements fa_line_game fa_mine_closed
fa_has_all fa_has_theirs fa_has_mine fa_has_both fa_has_nobody
cache_name_friend_achievements cache_desc_friend_achievements
""".split())

_BLOCKS = {
    "en": """
Compare achievements
Your achievements next to those of your Steam friends: all together, friend by friend and game by game, down to the single achievement. The app only sees what Steam shows to everybody. What it reads stays on this PC; besides that, only your paired phones can show it.
Friends you hide, games you skip and the choice whether private friends are listed count here as well.
Unlocked
100 % games
Average
Started
Best friend here
unlocked achievements
games at 100 %
average completion
Show from one friend:
all games
your friend has more
you have more
Only games both have started
Games: only from so many achievements (0 = all):
Also ask about games without playtime (more questions to Steam)
Show the text of hidden achievements
If Steam only answers game by game: ask about at most so many games per friend (0 = none):
Achievements of friends count as current for so many hours:
Next above you: {name} (+{n}).
Next below you: {name} (−{n}).
Games in common: {n}. You have more achievements in {a}, {name} in {b}.
Friends with achievements: {n}. Without: {closed}.
{name} does not show achievements to everybody. Only {name} can change that, in the Steam privacy settings.
Double-click a game to see every single achievement.
Achievement
What to do
Worldwide
yes
Reading the achievements …
This game has no achievements.
Of {total} achievements you have {a} and {name} has {b}. Both have {both}.
Steam does not show your own ones: is your profile open for games?
all achievements
only your friend has it
only you have it
both have it
neither has it
Achievements of friends
How many achievements your friends have in their games, as Steam shows them to everybody.
""",
    "de": """
Achievements vergleichen
Deine Achievements neben denen deiner Steam-Freunde: alle zusammen, Freund für Freund und Spiel für Spiel, bis hin zum einzelnen Achievement. Die App sieht nur, was Steam allen zeigt. Was sie liest, bleibt auf diesem PC; außer ihm können es nur deine gekoppelten Handys anzeigen.
Ausgeblendete Freunde, ausgelassene Spiele und die Wahl, ob private Freunde in der Liste stehen, gelten auch hier.
Freigeschaltet
100-%-Spiele
Schnitt
Begonnen
Bester Freund hier
freigeschaltete Achievements
Spiele mit 100 %
durchschnittlicher Fortschritt
Bei einem Freund zeigen:
alle Spiele
dein Freund hat mehr
du hast mehr
Nur Spiele, die beide begonnen haben
Spiele: erst ab so vielen Achievements (0 = alle):
Auch nach Spielen ohne Spielzeit fragen (mehr Anfragen an Steam)
Text versteckter Achievements zeigen
Falls Steam nur Spiel für Spiel antwortet: höchstens nach so vielen Spielen je Freund fragen (0 = gar nicht):
Achievements von Freunden gelten so viele Stunden als aktuell:
Direkt über dir: {name} (+{n}).
Direkt unter dir: {name} (−{n}).
Gemeinsame Spiele: {n}. Mehr Achievements hast du in {a}, {name} in {b}.
Freunde mit Achievements: {n}. Ohne: {closed}.
{name} zeigt Achievements nicht allen. Ändern kann das nur {name} selbst, in den Privatsphäre-Einstellungen von Steam.
Ein Doppelklick auf ein Spiel zeigt jedes einzelne Achievement.
Achievement
Was zu tun ist
Weltweit
ja
Lese die Achievements …
Dieses Spiel hat keine Achievements.
Von {total} Achievements hast du {a} und {name} hat {b}. Beide haben {both}.
Deine eigenen zeigt Steam nicht: Ist dein Profil für Spiele offen?
alle Achievements
hat nur dein Freund
hast nur du
haben beide
hat keiner
Achievements von Freunden
Wie viele Achievements deine Freunde in ihren Spielen haben, so wie Steam sie allen zeigt.
""",
    "fr": """
Comparer les succès
Vos succès à côté de ceux de vos amis Steam : tous ensemble, ami par ami et jeu par jeu, jusqu'à chaque succès. L'application ne voit que ce que Steam montre à tout le monde. Ce qu'elle lit reste sur ce PC ; en dehors de lui, seuls vos téléphones associés peuvent l'afficher.
Les amis masqués, les jeux ignorés et le choix de lister ou non les amis privés comptent ici aussi.
Débloqués
Jeux à 100 %
Moyenne
Commencés
Meilleur ami ici
succès débloqués
jeux à 100 %
progression moyenne
Pour un ami, montrer :
tous les jeux
votre ami en a plus
vous en avez plus
Seulement les jeux commencés par les deux
Jeux : à partir de ce nombre de succès (0 = tous) :
Demander aussi les jeux sans temps de jeu (plus de requêtes à Steam)
Montrer le texte des succès cachés
Si Steam ne répond que jeu par jeu : au plus ce nombre de jeux par ami (0 = aucun) :
Les succès des amis restent valables pendant ce nombre d'heures :
Juste au-dessus de vous : {name} (+{n}).
Juste en dessous de vous : {name} (−{n}).
Jeux en commun : {n}. Vous avez plus de succès dans {a}, {name} dans {b}.
Amis avec succès : {n}. Sans : {closed}.
{name} ne montre pas ses succès à tout le monde. Seul {name} peut le changer, dans les paramètres de confidentialité de Steam.
Un double-clic sur un jeu montre chaque succès.
Succès
Ce qu'il faut faire
Dans le monde
oui
Lecture des succès …
Ce jeu n'a pas de succès.
Sur {total} succès, vous en avez {a} et {name} en a {b}. En commun : {both}.
Steam ne montre pas les vôtres : votre profil est-il ouvert pour les jeux ?
tous les succès
seulement votre ami
seulement vous
tous les deux
aucun des deux
Succès des amis
Combien de succès vos amis ont dans leurs jeux, tels que Steam les montre à tout le monde.
""",
    "es": """
Comparar logros
Tus logros junto a los de tus amigos de Steam: todos juntos, amigo por amigo y juego por juego, hasta cada logro. La aplicación solo ve lo que Steam muestra a todos. Lo que lee se queda en este PC; aparte de él, solo tus móviles vinculados pueden mostrarlo.
Los amigos ocultos, los juegos omitidos y la opción de mostrar amigos privados también valen aquí.
Desbloqueados
Juegos al 100 %
Media
Empezados
Mejor amigo aquí
logros desbloqueados
juegos al 100 %
progreso medio
De un amigo, mostrar:
todos los juegos
tu amigo tiene más
tú tienes más
Solo juegos que ambos han empezado
Juegos: solo a partir de estos logros (0 = todos):
Preguntar también por juegos sin tiempo de juego (más consultas a Steam)
Mostrar el texto de los logros ocultos
Si Steam solo responde juego por juego: como máximo estos juegos por amigo (0 = ninguno):
Los logros de amigos se consideran actuales durante estas horas:
Justo por encima de ti: {name} (+{n}).
Justo por debajo de ti: {name} (−{n}).
Juegos en común: {n}. Tú tienes más logros en {a}, {name} en {b}.
Amigos con logros: {n}. Sin logros: {closed}.
{name} no muestra sus logros a todos. Solo {name} puede cambiarlo, en los ajustes de privacidad de Steam.
Haz doble clic en un juego para ver cada logro.
Logro
Qué hay que hacer
En el mundo
sí
Leyendo los logros …
Este juego no tiene logros.
De {total} logros, tú tienes {a} y {name} tiene {b}. En común: {both}.
Steam no muestra los tuyos: ¿está abierto tu perfil para los juegos?
todos los logros
solo tu amigo
solo tú
ambos
ninguno de los dos
Logros de amigos
Cuántos logros tienen tus amigos en sus juegos, tal como Steam los muestra a todos.
""",
    "it": """
Confronta gli obiettivi
I tuoi obiettivi accanto a quelli dei tuoi amici di Steam: tutti insieme, amico per amico e gioco per gioco, fino al singolo obiettivo. L'app vede solo ciò che Steam mostra a tutti. Ciò che legge resta su questo PC; oltre al PC, solo i tuoi telefoni associati possono mostrarlo.
Gli amici nascosti, i giochi saltati e la scelta di elencare gli amici privati valgono anche qui.
Sbloccati
Giochi al 100 %
Media
Iniziati
Miglior amico qui
obiettivi sbloccati
giochi al 100 %
completamento medio
Di un amico, mostra:
tutti i giochi
il tuo amico ne ha di più
tu ne hai di più
Solo giochi iniziati da entrambi
Giochi: solo da questo numero di obiettivi (0 = tutti):
Chiedi anche dei giochi senza tempo di gioco (più richieste a Steam)
Mostra il testo degli obiettivi nascosti
Se Steam risponde solo gioco per gioco: al massimo questi giochi per amico (0 = nessuno):
Gli obiettivi degli amici valgono come attuali per queste ore:
Subito sopra di te: {name} (+{n}).
Subito sotto di te: {name} (−{n}).
Giochi in comune: {n}. Tu hai più obiettivi in {a}, {name} in {b}.
Amici con obiettivi: {n}. Senza: {closed}.
{name} non mostra a tutti gli obiettivi. Solo {name} può cambiarlo, nelle impostazioni sulla privacy di Steam.
Un doppio clic su un gioco mostra ogni singolo obiettivo.
Obiettivo
Cosa fare
Nel mondo
sì
Lettura degli obiettivi …
Questo gioco non ha obiettivi.
Su {total} obiettivi tu ne hai {a} e {name} ne ha {b}. In comune: {both}.
Steam non mostra i tuoi: il tuo profilo è aperto per i giochi?
tutti gli obiettivi
solo il tuo amico
solo tu
entrambi
nessuno dei due
Obiettivi degli amici
Quanti obiettivi hanno i tuoi amici nei loro giochi, così come Steam li mostra a tutti.
""",
    "pt-BR": """
Comparar conquistas
Suas conquistas ao lado das dos seus amigos do Steam: todas juntas, amigo por amigo e jogo por jogo, até cada conquista. O app só vê o que o Steam mostra a todos. O que ele lê fica neste PC; além dele, só os seus celulares pareados podem mostrar.
Amigos ocultos, jogos ignorados e a escolha de listar ou não amigos privados valem aqui também.
Desbloqueadas
Jogos com 100 %
Média
Começados
Melhor amigo aqui
conquistas desbloqueadas
jogos com 100 %
progresso médio
De um amigo, mostrar:
todos os jogos
seu amigo tem mais
você tem mais
Só jogos que os dois começaram
Jogos: só a partir de tantas conquistas (0 = todos):
Perguntar também por jogos sem tempo de jogo (mais consultas ao Steam)
Mostrar o texto das conquistas ocultas
Se o Steam só responder jogo por jogo: no máximo tantos jogos por amigo (0 = nenhum):
As conquistas de amigos valem como atuais por tantas horas:
Logo acima de você: {name} (+{n}).
Logo abaixo de você: {name} (−{n}).
Jogos em comum: {n}. Você tem mais conquistas em {a}, {name} em {b}.
Amigos com conquistas: {n}. Sem conquistas: {closed}.
{name} não mostra as conquistas a todos. Só {name} pode mudar isso, nas configurações de privacidade do Steam.
Um clique duplo em um jogo mostra cada conquista.
Conquista
O que fazer
No mundo
sim
Lendo as conquistas …
Este jogo não tem conquistas.
De {total} conquistas, você tem {a} e {name} tem {b}. Em comum: {both}.
O Steam não mostra as suas: seu perfil está aberto para jogos?
todas as conquistas
só seu amigo tem
só você tem
os dois têm
nenhum dos dois tem
Conquistas de amigos
Quantas conquistas seus amigos têm nos jogos deles, como o Steam mostra a todos.
""",
    "nl": """
Achievements vergelijken
Jouw achievements naast die van je Steam-vrienden: alles samen, vriend voor vriend en spel voor spel, tot op de losse achievement. De app ziet alleen wat Steam aan iedereen toont. Wat ze leest, blijft op deze pc; daarnaast kunnen alleen je gekoppelde telefoons het tonen.
Verborgen vrienden, overgeslagen spellen en de keuze om privévrienden te tonen gelden ook hier.
Ontgrendeld
100 %-spellen
Gemiddeld
Begonnen
Beste vriend hier
ontgrendelde achievements
spellen op 100 %
gemiddelde voortgang
Van één vriend tonen:
alle spellen
je vriend heeft er meer
jij hebt er meer
Alleen spellen die jullie allebei zijn begonnen
Spellen: pas vanaf zoveel achievements (0 = alle):
Ook vragen naar spellen zonder speeltijd (meer vragen aan Steam)
Tekst van verborgen achievements tonen
Als Steam alleen spel voor spel antwoordt: hoogstens zoveel spellen per vriend (0 = geen):
Achievements van vrienden gelden zoveel uur als actueel:
Vlak boven je: {name} (+{n}).
Vlak onder je: {name} (−{n}).
Gezamenlijke spellen: {n}. Jij hebt meer achievements in {a}, {name} in {b}.
Vrienden met achievements: {n}. Zonder: {closed}.
{name} toont achievements niet aan iedereen. Alleen {name} kan dat wijzigen, in de privacy-instellingen van Steam.
Dubbelklik op een spel om elke achievement te zien.
Achievement
Wat je moet doen
Wereldwijd
ja
Achievements worden gelezen …
Dit spel heeft geen achievements.
Van {total} achievements heb jij er {a} en {name} {b}. Allebei: {both}.
Steam toont die van jou niet: staat je profiel open voor spellen?
alle achievements
alleen je vriend heeft hem
alleen jij hebt hem
allebei
geen van beiden
Achievements van vrienden
Hoeveel achievements je vrienden in hun spellen hebben, zoals Steam ze aan iedereen toont.
""",
    "pl": """
Porównaj osiągnięcia
Twoje osiągnięcia obok osiągnięć znajomych ze Steam: wszystkie razem, znajomy po znajomym i gra po grze, aż do pojedynczego osiągnięcia. Aplikacja widzi tylko to, co Steam pokazuje wszystkim. To, co odczyta, zostaje na tym PC; poza nim mogą to pokazać tylko Twoje sparowane telefony.
Ukryci znajomi, pominięte gry i wybór, czy pokazywać prywatnych znajomych, obowiązują także tutaj.
Odblokowane
Gry na 100 %
Średnio
Rozpoczęte
Najlepszy znajomy
odblokowane osiągnięcia
gry na 100 %
średni postęp
U jednego znajomego pokaż:
wszystkie gry
znajomy ma więcej
Ty masz więcej
Tylko gry rozpoczęte przez oboje
Gry: dopiero od tylu osiągnięć (0 = wszystkie):
Pytaj też o gry bez czasu gry (więcej zapytań do Steam)
Pokazuj opis ukrytych osiągnięć
Jeśli Steam odpowiada tylko gra po grze: najwyżej tyle gier na znajomego (0 = wcale):
Osiągnięcia znajomych są aktualne przez tyle godzin:
Tuż nad Tobą: {name} (+{n}).
Tuż pod Tobą: {name} (−{n}).
Wspólne gry: {n}. Ty masz więcej osiągnięć w {a}, {name} w {b}.
Znajomi z osiągnięciami: {n}. Bez: {closed}.
{name} nie pokazuje osiągnięć wszystkim. Może to zmienić tylko {name}, w ustawieniach prywatności Steam.
Kliknij grę dwukrotnie, aby zobaczyć każde osiągnięcie.
Osiągnięcie
Co trzeba zrobić
Na świecie
tak
Wczytywanie osiągnięć …
Ta gra nie ma osiągnięć.
Osiągnięcia: {total}. Ty masz {a}, {name} ma {b}, wspólnych: {both}.
Steam nie pokazuje Twoich: czy Twój profil jest otwarty dla gier?
wszystkie osiągnięcia
ma tylko znajomy
masz tylko Ty
mają oboje
nie ma nikt z Was
Osiągnięcia znajomych
Ile osiągnięć mają znajomi w swoich grach, tak jak Steam pokazuje je wszystkim.
""",
    "ru": """
Сравнить достижения
Ваши достижения рядом с достижениями друзей из Steam: все вместе, по друзьям и по играм, вплоть до каждого достижения. Приложение видит только то, что Steam показывает всем. Всё прочитанное остаётся на этом ПК; кроме него, это могут показать только ваши сопряжённые телефоны.
Скрытые друзья, пропущенные игры и выбор, показывать ли закрытых друзей, действуют и здесь.
Открыто
Игры на 100 %
В среднем
Начато
Лучший друг здесь
открытые достижения
игры на 100 %
средний прогресс
Для одного друга показывать:
все игры
у друга больше
у вас больше
Только игры, начатые обоими
Игры: только от стольких достижений (0 = все):
Спрашивать и об играх без игрового времени (больше запросов к Steam)
Показывать текст скрытых достижений
Если Steam отвечает только по одной игре: не больше стольких игр на друга (0 = ни одной):
Достижения друзей считаются свежими столько часов:
Сразу над вами: {name} (+{n}).
Сразу под вами: {name} (−{n}).
Общих игр: {n}. У вас больше достижений в {a}, у {name} в {b}.
Друзей с достижениями: {n}. Без достижений: {closed}.
{name} не показывает достижения всем. Изменить это может только {name} в настройках приватности Steam.
Двойной щелчок по игре покажет каждое достижение.
Достижение
Что нужно сделать
В мире
да
Чтение достижений …
В этой игре нет достижений.
Всего достижений: {total}. У вас {a}, у {name} {b}, общих: {both}.
Ваши Steam не показывает: открыт ли ваш профиль для игр?
все достижения
только у друга
только у вас
у обоих
ни у кого из вас
Достижения друзей
Сколько достижений у ваших друзей в их играх, как их показывает всем Steam.
""",
    "uk": """
Порівняти досягнення
Ваші досягнення поруч із досягненнями друзів зі Steam: усі разом, за друзями та за іграми, аж до кожного досягнення. Програма бачить лише те, що Steam показує всім. Усе прочитане лишається на цьому ПК; крім нього, це можуть показати лише ваші спарені телефони.
Приховані друзі, пропущені ігри та вибір, чи показувати закритих друзів, діють і тут.
Відкрито
Ігри на 100 %
У середньому
Розпочато
Найкращий друг тут
відкриті досягнення
ігри на 100 %
середній поступ
Для одного друга показувати:
усі ігри
у друга більше
у вас більше
Лише ігри, які розпочали обоє
Ігри: лише від стількох досягнень (0 = усі):
Питати й про ігри без ігрового часу (більше запитів до Steam)
Показувати текст прихованих досягнень
Якщо Steam відповідає лише про одну гру: не більше стількох ігор на друга (0 = жодної):
Досягнення друзів вважаються свіжими стільки годин:
Одразу над вами: {name} (+{n}).
Одразу під вами: {name} (−{n}).
Спільних ігор: {n}. У вас більше досягнень у {a}, у {name} в {b}.
Друзів із досягненнями: {n}. Без досягнень: {closed}.
{name} не показує досягнення всім. Змінити це може лише {name} у налаштуваннях приватності Steam.
Подвійне клацання по грі покаже кожне досягнення.
Досягнення
Що треба зробити
У світі
так
Читання досягнень …
У цій грі немає досягнень.
Усього досягнень: {total}. У вас {a}, у {name} {b}, спільних: {both}.
Ваші Steam не показує: чи відкритий ваш профіль для ігор?
усі досягнення
лише в друга
лише у вас
в обох
ні в кого з вас
Досягнення друзів
Скільки досягнень мають ваші друзі у своїх іграх, як їх показує всім Steam.
""",
    "tr": """
Başarımları karşılaştır
Başarımların, Steam arkadaşlarınınkinin yanında: hepsi birlikte, arkadaş arkadaş ve oyun oyun, tek tek başarımlara kadar. Uygulama yalnızca Steam'in herkese gösterdiğini görür. Okuduğu her şey bu PC'de kalır; onun dışında yalnızca eşleştirilmiş telefonların gösterebilir.
Gizlediğin arkadaşlar, atladığın oyunlar ve gizli profillerin listelenip listelenmeyeceği burada da geçerlidir.
Açılan
%100 oyunlar
Ortalama
Başlanan
Buradaki en iyi arkadaş
açılan başarımlar
%100 olan oyunlar
ortalama ilerleme
Tek arkadaşta göster:
tüm oyunlar
arkadaşında daha fazla
sende daha fazla
Yalnızca ikinizin de başladığı oyunlar
Oyunlar: yalnızca bu kadar başarımdan itibaren (0 = hepsi):
Oynanmamış oyunları da sor (Steam'e daha çok istek)
Gizli başarımların metnini göster
Steam yalnızca oyun oyun yanıt verirse: arkadaş başına en fazla bu kadar oyun (0 = hiç):
Arkadaşların başarımları bu kadar saat güncel sayılır:
Hemen üstünde: {name} (+{n}).
Hemen altında: {name} (−{n}).
Ortak oyunlar: {n}. Senin başarımın {a} oyunda, {name} adlı kişininki {b} oyunda daha fazla.
Başarımları görünen arkadaşlar: {n}. Görünmeyen: {closed}.
{name} başarımlarını herkese göstermiyor. Bunu yalnızca {name}, Steam'in gizlilik ayarlarından değiştirebilir.
Her bir başarımı görmek için bir oyuna çift tıkla.
Başarım
Ne yapmalı
Dünya geneli
evet
Başarımlar okunuyor …
Bu oyunda başarım yok.
Toplam başarım: {total}. Sende {a}, {name} adlı kişide {b}, ortak: {both}.
Steam seninkileri göstermiyor: Profilin oyunlar için açık mı?
tüm başarımlar
yalnızca arkadaşında
yalnızca sende
ikinizde de
hiçbirinizde
Arkadaşların başarımları
Arkadaşlarının oyunlarında kaç başarımı olduğu, Steam'in herkese gösterdiği haliyle.
""",
    "ja": """
実績を比較
あなたの実績を Steam フレンドと並べて表示します。全体、フレンドごと、ゲームごと、さらに実績 1 つずつまで比べられます。アプリに見えるのは Steam が全員に公開している情報だけです。読み込んだ内容はこの PC に残り、ほかに表示できるのはペアリング済みのスマホだけです。
非表示にしたフレンド、除外したゲーム、非公開のフレンドを表示するかどうかの設定は、ここにも適用されます。
解除済み
100 % のゲーム
平均
開始済み
一番のフレンド
解除した実績
100 % のゲーム
平均達成率
1 人のフレンドで表示:
すべてのゲーム
フレンドのほうが多い
あなたのほうが多い
2 人とも始めたゲームだけ
ゲーム: 実績がこの数以上 (0 = すべて):
プレイ時間のないゲームも問い合わせる(Steam への問い合わせが増えます)
隠し実績の説明を表示する
Steam が 1 本ずつしか答えない場合: フレンドごとのゲーム数の上限 (0 = しない):
フレンドの実績を最新とみなす時間数:
すぐ上: {name}(+{n})。
すぐ下: {name}(−{n})。
共通のゲーム: {n}。実績が多いのは、あなたが {a} 本、{name} が {b} 本です。
実績が見えるフレンド: {n}。見えないフレンド: {closed}。
{name} は実績を全員には公開していません。変更できるのは {name} 本人だけです(Steam のプライバシー設定)。
ゲームをダブルクリックすると、実績を 1 つずつ確認できます。
実績
条件
全世界
はい
実績を読み込んでいます …
このゲームには実績がありません。
全 {total} 個のうち、あなたは {a} 個、{name} は {b} 個。2 人とも持っているのは {both} 個です。
あなた自身の実績を Steam が表示しません。プロフィールのゲーム情報は公開されていますか?
すべての実績
フレンドだけ
あなただけ
2 人とも
どちらもまだ
フレンドの実績
フレンドが各ゲームで解除した実績の数(Steam が全員に公開しているもの)。
""",
    "zh-CN": """
比较成就
把你的成就与 Steam 好友的放在一起看：总览、逐个好友、逐个游戏，直到每一项成就。应用只能看到 Steam 对所有人公开的内容。读取的内容留在这台电脑上；除此之外，只有您已配对的手机可以显示。
隐藏的好友、跳过的游戏以及是否列出私密好友的设置在这里同样有效。
已解锁
100 % 的游戏
平均
已开始
最佳好友
已解锁的成就
达到 100 % 的游戏
平均完成度
单个好友显示：
所有游戏
好友更多
你更多
只显示双方都已开始的游戏
游戏：至少有这么多成就（0 = 全部）：
也查询没有游戏时长的游戏（会向 Steam 发送更多请求）
显示隐藏成就的说明
如果 Steam 只能逐个游戏回答：每位好友最多查询的游戏数（0 = 不查询）：
好友成就在多少小时内视为最新：
紧挨在你前面：{name}（+{n}）。
紧挨在你后面：{name}（−{n}）。
共同的游戏：{n}。你成就更多的有 {a} 个，{name} 更多的有 {b} 个。
可见成就的好友：{n}。不可见：{closed}。
{name} 没有向所有人公开成就。只有 {name} 本人能在 Steam 隐私设置中更改。
双击游戏可查看每一项成就。
成就
要做什么
全球
是
正在读取成就 …
这个游戏没有成就。
共 {total} 项成就，你有 {a} 项，{name} 有 {b} 项，双方都有 {both} 项。
Steam 没有显示你自己的成就：你的个人资料是否公开了游戏详情？
所有成就
只有好友有
只有你有
双方都有
双方都没有
好友的成就
好友在各自游戏中的成就数量，即 Steam 对所有人公开的内容。
""",
    "zh-TW": """
比較成就
把你的成就與 Steam 好友的放在一起看：總覽、逐位好友、逐款遊戲，直到每一項成就。應用程式只看得到 Steam 對所有人公開的內容。讀取的內容留在這台電腦上；除此之外，只有您已配對的手機可以顯示。
隱藏的好友、略過的遊戲以及是否列出私人好友的設定在這裡同樣有效。
已解鎖
100 % 的遊戲
平均
已開始
最佳好友
已解鎖的成就
達到 100 % 的遊戲
平均完成度
單一好友顯示：
所有遊戲
好友較多
你較多
只顯示雙方都已開始的遊戲
遊戲：至少有這麼多成就（0 = 全部）：
也查詢沒有遊戲時數的遊戲（會向 Steam 送出更多請求）
顯示隱藏成就的說明
如果 Steam 只能逐款遊戲回答：每位好友最多查詢的遊戲數（0 = 不查詢）：
好友成就在多少小時內視為最新：
緊接在你前面：{name}（+{n}）。
緊接在你後面：{name}（−{n}）。
共同的遊戲：{n}。你成就較多的有 {a} 款，{name} 較多的有 {b} 款。
看得到成就的好友：{n}。看不到：{closed}。
{name} 沒有向所有人公開成就。只有 {name} 本人能在 Steam 隱私設定中變更。
按兩下遊戲可查看每一項成就。
成就
要做什麼
全球
是
正在讀取成就 …
這款遊戲沒有成就。
共 {total} 項成就，你有 {a} 項，{name} 有 {b} 項，雙方都有 {both} 項。
Steam 沒有顯示你自己的成就：你的個人檔案是否公開了遊戲資料？
所有成就
只有好友有
只有你有
雙方都有
雙方都沒有
好友的成就
好友在各自遊戲中的成就數量，即 Steam 對所有人公開的內容。
""",
    "ko": """
도전 과제 비교
내 도전 과제를 Steam 친구들과 나란히 보여 줍니다. 전체, 친구별, 게임별로, 도전 과제 하나하나까지 비교합니다. 앱은 Steam이 모두에게 공개하는 내용만 볼 수 있습니다. 읽은 내용은 이 PC에 남으며, 그 밖에는 페어링한 휴대폰에서만 볼 수 있습니다.
숨긴 친구, 건너뛴 게임, 비공개 친구를 표시할지에 대한 선택은 여기에도 적용됩니다.
달성
100 % 게임
평균
시작함
최고의 친구
달성한 도전 과제
100 % 게임
평균 달성률
친구 한 명에서 표시:
모든 게임
친구가 더 많음
내가 더 많음
둘 다 시작한 게임만
게임: 도전 과제가 이 수 이상 (0 = 모두):
플레이 시간이 없는 게임도 조회 (Steam 요청이 늘어남)
숨겨진 도전 과제의 설명 표시
Steam이 게임별로만 답할 경우: 친구당 최대 게임 수 (0 = 조회 안 함):
친구의 도전 과제를 최신으로 보는 시간(시간):
바로 위: {name} (+{n}).
바로 아래: {name} (−{n}).
공통 게임: {n}. 도전 과제가 더 많은 게임은 내가 {a}개, {name} 님이 {b}개입니다.
도전 과제가 보이는 친구: {n}. 보이지 않는 친구: {closed}.
{name} 님은 도전 과제를 모두에게 공개하지 않습니다. {name} 님만 Steam 개인정보 설정에서 바꿀 수 있습니다.
게임을 두 번 클릭하면 도전 과제를 하나씩 볼 수 있습니다.
도전 과제
할 일
전 세계
예
도전 과제를 읽는 중 …
이 게임에는 도전 과제가 없습니다.
전체 {total}개 중 나는 {a}개, {name} 님은 {b}개. 둘 다 달성: {both}개.
Steam이 내 도전 과제를 보여 주지 않습니다. 내 프로필의 게임 정보가 공개되어 있나요?
모든 도전 과제
친구만 달성
나만 달성
둘 다 달성
둘 다 미달성
친구의 도전 과제
친구들이 게임에서 달성한 도전 과제 수이며, Steam이 모두에게 공개하는 내용입니다.
""",
    "ar": """
مقارنة الإنجازات
إنجازاتك بجانب إنجازات أصدقائك على Steam: كلها معًا، وصديقًا صديقًا، ولعبة لعبة، وصولًا إلى كل إنجاز على حدة. لا يرى التطبيق إلا ما يعرضه Steam للجميع. وما يقرؤه يبقى على هذا الحاسوب، ولا يستطيع عرضه سواه إلا هواتفك المقترنة.
الأصدقاء المخفيون والألعاب المتجاوزة واختيار عرض الأصدقاء ذوي الملفات الخاصة تسري هنا أيضًا.
المفتوحة
ألعاب 100 %
المتوسط
المبدوءة
أفضل صديق هنا
الإنجازات المفتوحة
الألعاب المكتملة 100 %
متوسط الإكمال
عند صديق واحد اعرض:
كل الألعاب
لدى صديقك أكثر
لديك أكثر
فقط الألعاب التي بدأها كلاكما
الألعاب: فقط ابتداءً من هذا العدد من الإنجازات (0 = الكل):
اسأل أيضًا عن الألعاب التي بلا وقت لعب (طلبات أكثر إلى Steam)
اعرض نص الإنجازات المخفية
إذا كان Steam يجيب لعبة لعبة فقط: أقصى عدد من الألعاب لكل صديق (0 = لا شيء):
تُعد إنجازات الأصدقاء حديثة طوال هذا العدد من الساعات:
فوقك مباشرة: {name} (+{n}).
تحتك مباشرة: {name} (−{n}).
الألعاب المشتركة: {n}. إنجازاتك أكثر في {a}، وإنجازات {name} أكثر في {b}.
أصدقاء بإنجازات ظاهرة: {n}. من دونها: {closed}.
لا يعرض {name} الإنجازات للجميع. ولا يستطيع تغيير ذلك إلا {name} من إعدادات الخصوصية في Steam.
انقر نقرًا مزدوجًا على لعبة لترى كل إنجاز على حدة.
الإنجاز
المطلوب
عالميًا
نعم
جارٍ قراءة الإنجازات …
لا توجد إنجازات في هذه اللعبة.
من أصل {total} إنجازًا لديك {a} ولدى {name} {b}. المشترك: {both}.
لا يعرض Steam إنجازاتك أنت: هل ملفك مفتوح لتفاصيل الألعاب؟
كل الإنجازات
لدى صديقك فقط
لديك فقط
لدى كليكما
ليس لدى أي منكما
إنجازات الأصدقاء
عدد إنجازات أصدقائك في ألعابهم، كما يعرضها Steam للجميع.
""",
    "hi": """
उपलब्धियों की तुलना
आपकी उपलब्धियाँ आपके Steam दोस्तों की उपलब्धियों के साथ: सब एक साथ, दोस्त-दर-दोस्त और गेम-दर-गेम, हर एक उपलब्धि तक। ऐप को केवल वही दिखता है जो Steam सबको दिखाता है। जो पढ़ा जाता है, वह इसी PC पर रहता है; इसके अलावा केवल आपके जोड़े गए फ़ोन उसे दिखा सकते हैं।
छिपाए गए दोस्त, छोड़े गए गेम और निजी दोस्तों को सूची में रखने का चुनाव यहाँ भी लागू होता है।
अनलॉक
100 % गेम
औसत
शुरू किए
यहाँ सबसे आगे दोस्त
अनलॉक की गई उपलब्धियाँ
100 % वाले गेम
औसत प्रगति
एक दोस्त में दिखाएँ:
सभी गेम
दोस्त के पास ज़्यादा
आपके पास ज़्यादा
केवल वे गेम जो दोनों ने शुरू किए हैं
गेम: केवल इतनी उपलब्धियों से (0 = सभी):
बिना खेले गए गेम के बारे में भी पूछें (Steam से ज़्यादा अनुरोध)
छिपी उपलब्धियों का विवरण दिखाएँ
अगर Steam केवल एक-एक गेम का जवाब दे: हर दोस्त के लिए अधिकतम इतने गेम (0 = कोई नहीं):
दोस्तों की उपलब्धियाँ इतने घंटों तक ताज़ा मानी जाती हैं:
आपसे ठीक ऊपर: {name} (+{n})।
आपसे ठीक नीचे: {name} (−{n})।
साझा गेम: {n}। आपकी उपलब्धियाँ {a} में ज़्यादा हैं, {name} की {b} में।
उपलब्धियाँ दिखाने वाले दोस्त: {n}। न दिखाने वाले: {closed}।
{name} अपनी उपलब्धियाँ सबको नहीं दिखाते। इसे केवल {name} ही Steam की गोपनीयता सेटिंग्स में बदल सकते हैं।
हर उपलब्धि देखने के लिए किसी गेम पर डबल-क्लिक करें।
उपलब्धि
क्या करना है
दुनिया भर में
हाँ
उपलब्धियाँ पढ़ी जा रही हैं …
इस गेम में कोई उपलब्धि नहीं है।
{total} उपलब्धियों में से आपके पास {a} और {name} के पास {b} हैं। दोनों के पास: {both}।
Steam आपकी अपनी उपलब्धियाँ नहीं दिखाता: क्या आपकी प्रोफ़ाइल गेम के लिए खुली है?
सभी उपलब्धियाँ
केवल दोस्त के पास
केवल आपके पास
दोनों के पास
दोनों में से किसी के पास नहीं
दोस्तों की उपलब्धियाँ
आपके दोस्तों के पास उनके गेम में कितनी उपलब्धियाँ हैं, जैसे Steam उन्हें सबको दिखाता है।
""",
}

TEXTS: dict[str, dict[str, str]] = {
    lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _BLOCKS.items()}
