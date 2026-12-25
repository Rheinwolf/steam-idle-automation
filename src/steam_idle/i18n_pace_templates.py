"""Texts of the pace templates (v4.9.3): unlock pace after public Steam profiles, all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`.
"""
from __future__ import annotations

KEYS = tuple("""
pace_more pace_pick pace_pick_first pace_pick_most pace_take pace_take_both pace_take_order pace_stretch pace_stretch_speed
pace_stretch_total pace_missing_blend pace_min_cover pace_max_bulk pace_night pace_night_spread pace_keep_days pace_sec_cache
pace_cache_hint pace_kept pace_forget pace_view pace_view_hint pace_view_own pace_view_load pace_view_use pace_view_drop
pace_col_wait pace_col_due pace_col_from pace_from_profile pace_from_world pace_view_sum pace_view_none pace_view_off
pace_view_saved pace_view_dropped pace_err_no_data pace_err_few pace_err_bulk pace_tip
""".split())

_LINES = {
    "en": """
More profiles (separated by commas)
With several profiles:
take the first one that fits
take the one with the most achievements
Take from the profile:
order and pauses
only the order
Length of a game:
as in the profile, changed by the speed
stretch or shrink to the time set below
unlock in between, where the worldwide rate fits
Achievements with an unlock time the profile must have (%, 0 = any)
Pass over a profile if more came in one moment (%, 100 = never)
Unlock nothing at night
Go on at random up to … minutes after the night
Keep templates (days, 0 = ask Steam every time)
Unlock pace: templates from profiles
Only achievement names and the seconds between them are kept: no name, no SteamID, no date.
Games with a kept template: {n}
Delete templates
Pace template
This is how the app would unlock from now on. Looking changes nothing.
Own profile for this game
Show
Use for this game
Use the general profile
Pause
Expected
Source
profile
worldwide rate
{n} open achievements, {cover} % with an unlock time in profile {number}. Together about {time}.
No profile fits this game. This order comes from the worldwide rates.
The pace after a profile is switched off, so this template is not used yet. You find it in the settings under Achievements.
{name}: own profile for the unlock pace saved.
{name}: the general profile for the unlock pace counts again.
✖ This profile shows no achievements for this game.
✖ This profile has too few unlock times for this game.
✖ In this profile most achievements came in the same moment, so there is no pace to read.
Preview and own profile per game: open the achievements of a game and click “Pace template”.
""",
    "de": """
Weitere Profile (mit Komma getrennt)
Bei mehreren Profilen:
das erste nehmen, das passt
das mit den meisten Achievements nehmen
Aus dem Profil übernehmen:
Reihenfolge und Pausen
nur die Reihenfolge
Länge eines Spiels:
wie im Profil, geändert durch das Tempo
auf die unten eingestellte Zeit strecken oder stauchen
dazwischen freischalten, wo die weltweite Quote passt
So viele Achievements mit Uhrzeit muss das Profil haben (%, 0 = egal)
Profil übergehen, wenn mehr auf einmal kamen (%, 100 = nie)
Nachts nichts freischalten
Nach der Nacht zufällig bis zu … Minuten später weitermachen
Vorlagen behalten (Tage, 0 = Steam jedes Mal fragen)
Freischalt-Tempo: Vorlagen aus Profilen
Gespeichert werden nur die Achievement-Namen und die Sekunden dazwischen: kein Name, keine SteamID, kein Datum.
Spiele mit gespeicherter Vorlage: {n}
Vorlagen löschen
Tempo-Vorlage
So würde die App ab jetzt freischalten. Das Ansehen ändert nichts.
Eigenes Profil für dieses Spiel
Anzeigen
Für dieses Spiel nehmen
Allgemeines Profil nehmen
Pause
Voraussichtlich
Quelle
Profil
weltweite Quote
{n} offene Achievements, {cover} % mit Uhrzeit in Profil {number}. Zusammen etwa {time}.
Kein Profil passt zu diesem Spiel. Diese Reihenfolge kommt aus den weltweiten Quoten.
Das Tempo nach einem Profil ist ausgeschaltet, darum wird diese Vorlage noch nicht benutzt. Du findest es in den Einstellungen unter Achievements.
{name}: eigenes Profil für das Freischalt-Tempo gespeichert.
{name}: Für das Freischalt-Tempo gilt wieder das allgemeine Profil.
✖ Dieses Profil zeigt zu diesem Spiel keine Achievements.
✖ Dieses Profil hat zu diesem Spiel zu wenige Uhrzeiten.
✖ In diesem Profil kamen die meisten Achievements im selben Moment, daraus lässt sich kein Tempo ablesen.
Vorschau und eigenes Profil je Spiel: die Achievements eines Spiels öffnen und auf „Tempo-Vorlage“ klicken.
""",
    "fr": """
Autres profils (séparés par des virgules)
Avec plusieurs profils :
prendre le premier qui convient
prendre celui qui a le plus de succès
Reprendre du profil :
l'ordre et les pauses
seulement l'ordre
Durée d'un jeu :
comme dans le profil, modifiée par la vitesse
étirer ou réduire à la durée réglée ci-dessous
débloquer entre les autres, là où le taux mondial convient
Succès datés que le profil doit avoir (%, 0 = peu importe)
Ignorer un profil si davantage sont arrivés d'un coup (%, 100 = jamais)
Ne rien débloquer la nuit
Reprendre au hasard jusqu'à … minutes après la nuit
Garder les modèles (jours, 0 = demander à Steam à chaque fois)
Rythme de déblocage : modèles issus de profils
Seuls les noms des succès et les secondes entre eux sont gardés : ni nom, ni SteamID, ni date.
Jeux avec un modèle gardé : {n}
Supprimer les modèles
Modèle de rythme
Voici comment l'application débloquerait à partir de maintenant. Regarder ne change rien.
Profil propre à ce jeu
Afficher
Utiliser pour ce jeu
Utiliser le profil général
Pause
Prévu
Source
profil
taux mondial
{n} succès à débloquer, {cover} % datés dans le profil {number}. En tout environ {time}.
Aucun profil ne convient à ce jeu. Cet ordre vient des taux mondiaux.
Le rythme d'après un profil est désactivé, ce modèle n'est donc pas encore utilisé. Il se trouve dans les réglages, sous Succès.
{name} : profil propre enregistré pour le rythme de déblocage.
{name} : le profil général compte de nouveau pour le rythme de déblocage.
✖ Ce profil ne montre aucun succès pour ce jeu.
✖ Ce profil a trop peu de succès datés pour ce jeu.
✖ Dans ce profil, la plupart des succès sont arrivés au même moment : aucun rythme à en tirer.
Aperçu et profil propre à chaque jeu : ouvrez les succès d'un jeu et cliquez sur « Modèle de rythme ».
""",
    "es": """
Más perfiles (separados por comas)
Con varios perfiles:
usar el primero que encaje
usar el que tenga más logros
Tomar del perfil:
orden y pausas
solo el orden
Duración de un juego:
como en el perfil, cambiada por la velocidad
estirar o encoger al tiempo indicado abajo
desbloquear en medio, donde encaje el porcentaje mundial
Logros con hora que debe tener el perfil (%, 0 = da igual)
Descartar un perfil si llegaron más de golpe (%, 100 = nunca)
No desbloquear nada de noche
Seguir al azar hasta … minutos después de la noche
Guardar plantillas (días, 0 = preguntar a Steam cada vez)
Ritmo de desbloqueo: plantillas de perfiles
Solo se guardan los nombres de los logros y los segundos entre ellos: ni nombre, ni SteamID, ni fecha.
Juegos con plantilla guardada: {n}
Borrar plantillas
Plantilla de ritmo
Así desbloquearía la aplicación a partir de ahora. Mirar no cambia nada.
Perfil propio para este juego
Mostrar
Usar para este juego
Usar el perfil general
Pausa
Previsto
Origen
perfil
porcentaje mundial
{n} logros pendientes, {cover} % con hora en el perfil {number}. En total, unos {time}.
Ningún perfil encaja con este juego. Este orden sale de los porcentajes mundiales.
El ritmo según un perfil está desactivado, así que esta plantilla aún no se usa. Está en los ajustes, en Logros.
{name}: perfil propio guardado para el ritmo de desbloqueo.
{name}: vuelve a contar el perfil general para el ritmo de desbloqueo.
✖ Este perfil no muestra logros de este juego.
✖ Este perfil tiene muy pocos logros con hora en este juego.
✖ En este perfil la mayoría de los logros llegaron en el mismo momento, así que no hay ritmo que leer.
Vista previa y perfil propio por juego: abre los logros de un juego y pulsa «Plantilla de ritmo».
""",
    "it": """
Altri profili (separati da virgole)
Con più profili:
usare il primo adatto
usare quello con più achievement
Prendere dal profilo:
ordine e pause
solo l'ordine
Durata di un gioco:
come nel profilo, modificata dalla velocità
allungare o accorciare al tempo impostato sotto
sbloccare in mezzo, dove si adatta la percentuale mondiale
Achievement con orario che il profilo deve avere (%, 0 = indifferente)
Scartare un profilo se ne sono arrivati di più in una volta (%, 100 = mai)
Non sbloccare nulla di notte
Riprendere a caso fino a … minuti dopo la notte
Conservare i modelli (giorni, 0 = chiedere a Steam ogni volta)
Ritmo di sblocco: modelli dai profili
Si conservano solo i nomi degli achievement e i secondi tra l'uno e l'altro: nessun nome, nessuno SteamID, nessuna data.
Giochi con un modello conservato: {n}
Elimina i modelli
Modello di ritmo
Così l'app sbloccherebbe da adesso in poi. Guardare non cambia nulla.
Profilo proprio per questo gioco
Mostra
Usa per questo gioco
Usa il profilo generale
Pausa
Previsto
Origine
profilo
percentuale mondiale
{n} achievement aperti, {cover} % con orario nel profilo {number}. In tutto circa {time}.
Nessun profilo è adatto a questo gioco. Questo ordine viene dalle percentuali mondiali.
Il ritmo secondo un profilo è disattivato, quindi questo modello non è ancora usato. Si trova nelle impostazioni, sotto Achievement.
{name}: profilo proprio per il ritmo di sblocco salvato.
{name}: per il ritmo di sblocco vale di nuovo il profilo generale.
✖ Questo profilo non mostra achievement per questo gioco.
✖ Questo profilo ha troppo pochi orari per questo gioco.
✖ In questo profilo la maggior parte degli achievement è arrivata nello stesso momento, quindi non c'è un ritmo da leggere.
Anteprima e profilo proprio per gioco: apri gli achievement di un gioco e fai clic su «Modello di ritmo».
""",
    "pt-BR": """
Mais perfis (separados por vírgulas)
Com vários perfis:
usar o primeiro que servir
usar o que tiver mais conquistas
Aproveitar do perfil:
ordem e pausas
só a ordem
Duração de um jogo:
como no perfil, alterada pela velocidade
esticar ou encolher para o tempo definido abaixo
desbloquear no meio, onde a taxa mundial se encaixa
Conquistas com horário que o perfil precisa ter (%, 0 = tanto faz)
Ignorar um perfil se mais vieram de uma vez (%, 100 = nunca)
Não desbloquear nada à noite
Continuar ao acaso até … minutos depois da noite
Guardar modelos (dias, 0 = perguntar à Steam toda vez)
Ritmo de desbloqueio: modelos de perfis
Só ficam guardados os nomes das conquistas e os segundos entre elas: nenhum nome, nenhum SteamID, nenhuma data.
Jogos com modelo guardado: {n}
Excluir modelos
Modelo de ritmo
É assim que o aplicativo desbloquearia a partir de agora. Olhar não muda nada.
Perfil próprio para este jogo
Mostrar
Usar para este jogo
Usar o perfil geral
Pausa
Previsto
Origem
perfil
taxa mundial
{n} conquistas abertas, {cover} % com horário no perfil {number}. Ao todo, cerca de {time}.
Nenhum perfil serve para este jogo. Esta ordem vem das taxas mundiais.
O ritmo conforme um perfil está desligado, então este modelo ainda não é usado. Ele fica nas configurações, em Conquistas.
{name}: perfil próprio para o ritmo de desbloqueio salvo.
{name}: o perfil geral volta a valer para o ritmo de desbloqueio.
✖ Este perfil não mostra conquistas deste jogo.
✖ Este perfil tem poucos horários para este jogo.
✖ Neste perfil, a maioria das conquistas veio no mesmo momento, então não há ritmo para ler.
Prévia e perfil próprio por jogo: abra as conquistas de um jogo e clique em “Modelo de ritmo”.
""",
    "nl": """
Meer profielen (gescheiden door komma's)
Bij meerdere profielen:
het eerste nemen dat past
het profiel met de meeste achievements nemen
Uit het profiel overnemen:
volgorde en pauzes
alleen de volgorde
Lengte van een spel:
zoals in het profiel, aangepast door de snelheid
uitrekken of inkorten tot de tijd hieronder
ertussen ontgrendelen, waar het wereldwijde percentage past
Achievements met tijdstip die het profiel moet hebben (%, 0 = maakt niet uit)
Profiel overslaan als er meer tegelijk kwamen (%, 100 = nooit)
's Nachts niets ontgrendelen
Na de nacht willekeurig tot … minuten later doorgaan
Sjablonen bewaren (dagen, 0 = Steam elke keer vragen)
Ontgrendeltempo: sjablonen uit profielen
Alleen de namen van achievements en de seconden ertussen worden bewaard: geen naam, geen SteamID, geen datum.
Spellen met een bewaard sjabloon: {n}
Sjablonen verwijderen
Temposjabloon
Zo zou de app vanaf nu ontgrendelen. Kijken verandert niets.
Eigen profiel voor dit spel
Tonen
Voor dit spel gebruiken
Algemeen profiel gebruiken
Pauze
Verwacht
Bron
profiel
wereldwijd percentage
{n} open achievements, {cover} % met tijdstip in profiel {number}. Samen ongeveer {time}.
Geen profiel past bij dit spel. Deze volgorde komt uit de wereldwijde percentages.
Het tempo volgens een profiel staat uit, dus dit sjabloon wordt nog niet gebruikt. Je vindt het in de instellingen onder Achievements.
{name}: eigen profiel voor het ontgrendeltempo opgeslagen.
{name}: voor het ontgrendeltempo geldt weer het algemene profiel.
✖ Dit profiel toont geen achievements voor dit spel.
✖ Dit profiel heeft te weinig tijdstippen voor dit spel.
✖ In dit profiel kwamen de meeste achievements op hetzelfde moment, dus er valt geen tempo uit af te lezen.
Voorbeeld en eigen profiel per spel: open de achievements van een spel en klik op “Temposjabloon”.
""",
    "pl": """
Więcej profili (oddzielone przecinkami)
Przy kilku profilach:
weź pierwszy pasujący
weź ten z największą liczbą osiągnięć
Przejmij z profilu:
kolejność i przerwy
tylko kolejność
Długość gry:
jak w profilu, zmieniona przez tempo
rozciągnij lub skróć do czasu ustawionego niżej
odblokuj pomiędzy, gdzie pasuje wskaźnik światowy
Osiągnięcia z godziną, które profil musi mieć (%, 0 = dowolnie)
Pomiń profil, jeśli więcej przyszło naraz (%, 100 = nigdy)
W nocy nic nie odblokowuj
Po nocy wznów losowo do … minut później
Przechowuj szablony (dni, 0 = za każdym razem pytaj Steam)
Tempo odblokowywania: szablony z profili
Zapisywane są tylko nazwy osiągnięć i sekundy między nimi: bez nazwy, bez SteamID, bez daty.
Gry z zapisanym szablonem: {n}
Usuń szablony
Szablon tempa
Tak aplikacja odblokowywałaby od teraz. Samo oglądanie niczego nie zmienia.
Własny profil dla tej gry
Pokaż
Użyj dla tej gry
Użyj profilu ogólnego
Przerwa
Przewidywane
Źródło
profil
wskaźnik światowy
Otwarte osiągnięcia: {n}, {cover} % z godziną w profilu {number}. Razem około {time}.
Żaden profil nie pasuje do tej gry. Ta kolejność pochodzi ze wskaźników światowych.
Tempo według profilu jest wyłączone, więc ten szablon nie jest jeszcze używany. Znajdziesz je w ustawieniach, w dziale Osiągnięcia.
{name}: zapisano własny profil dla tempa odblokowywania.
{name}: dla tempa odblokowywania znów obowiązuje profil ogólny.
✖ Ten profil nie pokazuje osiągnięć w tej grze.
✖ Ten profil ma za mało godzin odblokowania w tej grze.
✖ W tym profilu większość osiągnięć przyszła w tej samej chwili, więc nie da się odczytać tempa.
Podgląd i własny profil dla gry: otwórz osiągnięcia gry i kliknij „Szablon tempa”.
""",
    "ru": """
Другие профили (через запятую)
Если профилей несколько:
брать первый подходящий
брать тот, где больше всего достижений
Взять из профиля:
порядок и паузы
только порядок
Длительность игры:
как в профиле, с учётом скорости
растянуть или сжать до времени, заданного ниже
открывать между другими, где подходит мировой процент
Сколько достижений с временем должно быть в профиле (%, 0 = неважно)
Пропустить профиль, если больше пришло разом (%, 100 = никогда)
Ночью ничего не открывать
После ночи продолжить случайно в течение … минут
Хранить шаблоны (дней, 0 = каждый раз спрашивать Steam)
Темп открытия: шаблоны из профилей
Хранятся только названия достижений и секунды между ними: ни имени, ни SteamID, ни даты.
Игр с сохранённым шаблоном: {n}
Удалить шаблоны
Шаблон темпа
Так приложение открывало бы достижения начиная с этого момента. Просмотр ничего не меняет.
Свой профиль для этой игры
Показать
Использовать для этой игры
Использовать общий профиль
Пауза
Ожидается
Источник
профиль
мировой процент
Закрытых достижений: {n}, {cover} % с временем в профиле {number}. Всего около {time}.
Ни один профиль не подходит к этой игре. Этот порядок взят из мировых процентов.
Темп по профилю выключен, поэтому шаблон пока не используется. Он находится в настройках, в разделе достижений.
{name}: свой профиль для темпа открытия сохранён.
{name}: для темпа открытия снова действует общий профиль.
✖ Этот профиль не показывает достижений в этой игре.
✖ В этом профиле слишком мало достижений с временем для этой игры.
✖ В этом профиле большинство достижений пришло в один момент, темпа по нему не определить.
Просмотр и свой профиль для игры: откройте достижения игры и нажмите «Шаблон темпа».
""",
    "uk": """
Інші профілі (через кому)
Якщо профілів кілька:
брати перший, що підходить
брати той, де найбільше досягнень
Узяти з профілю:
порядок і паузи
лише порядок
Тривалість гри:
як у профілі, з урахуванням швидкості
розтягнути або стиснути до часу, заданого нижче
відкривати між іншими, де підходить світовий відсоток
Скільки досягнень із часом має бути в профілі (%, 0 = неважливо)
Пропустити профіль, якщо більше прийшло разом (%, 100 = ніколи)
Уночі нічого не відкривати
Після ночі продовжити випадково протягом … хвилин
Зберігати шаблони (днів, 0 = щоразу питати Steam)
Темп відкриття: шаблони з профілів
Зберігаються лише назви досягнень і секунди між ними: ні імені, ні SteamID, ні дати.
Ігор зі збереженим шаблоном: {n}
Видалити шаблони
Шаблон темпу
Так застосунок відкривав би досягнення відтепер. Перегляд нічого не змінює.
Власний профіль для цієї гри
Показати
Використати для цієї гри
Використати загальний профіль
Пауза
Очікується
Джерело
профіль
світовий відсоток
Закритих досягнень: {n}, {cover} % із часом у профілі {number}. Разом близько {time}.
Жоден профіль не підходить до цієї гри. Цей порядок узято зі світових відсотків.
Темп за профілем вимкнено, тому шаблон поки не використовується. Він є в налаштуваннях, у розділі досягнень.
{name}: власний профіль для темпу відкриття збережено.
{name}: для темпу відкриття знову діє загальний профіль.
✖ Цей профіль не показує досягнень у цій грі.
✖ У цьому профілі замало досягнень із часом для цієї гри.
✖ У цьому профілі більшість досягнень прийшла в одну мить, темпу за ним не визначити.
Перегляд і власний профіль для гри: відкрийте досягнення гри й натисніть «Шаблон темпу».
""",
    "tr": """
Başka profiller (virgülle ayrılmış)
Birden çok profil varsa:
uyan ilk profili al
en çok başarımı olan profili al
Profilden al:
sıra ve aralar
yalnızca sıra
Bir oyunun süresi:
profildeki gibi, hıza göre değişir
aşağıda ayarlanan süreye uzat veya kısalt
araya, dünya oranının uyduğu yere koy
Profilde saati belli olması gereken başarımlar (%, 0 = fark etmez)
Daha fazlası bir anda geldiyse profili atla (%, 100 = asla)
Gece hiçbir şey açma
Geceden sonra rastgele en çok … dakika sonra devam et
Şablonları sakla (gün, 0 = her seferinde Steam'e sor)
Açma temposu: profillerden şablonlar
Yalnızca başarım adları ve aralarındaki saniyeler saklanır: isim yok, SteamID yok, tarih yok.
Saklanan şablonu olan oyunlar: {n}
Şablonları sil
Tempo şablonu
Uygulama bundan sonra böyle açardı. Bakmak hiçbir şeyi değiştirmez.
Bu oyun için ayrı profil
Göster
Bu oyun için kullan
Genel profili kullan
Ara
Beklenen
Kaynak
profil
dünya oranı
{n} açılmamış başarım, {number}. profilde %{cover} saati belli. Toplam yaklaşık {time}.
Hiçbir profil bu oyuna uymuyor. Bu sıra dünya oranlarından geliyor.
Profile göre tempo kapalı, bu yüzden bu şablon henüz kullanılmıyor. Ayarlarda Başarımlar altında bulursun.
{name}: açma temposu için ayrı profil kaydedildi.
{name}: açma temposu için yine genel profil geçerli.
✖ Bu profil bu oyun için başarım göstermiyor.
✖ Bu profilde bu oyun için çok az saat bilgisi var.
✖ Bu profilde başarımların çoğu aynı anda geldi, bundan tempo okunamaz.
Önizleme ve oyuna özel profil: bir oyunun başarımlarını aç ve “Tempo şablonu”na tıkla.
""",
    "ja": """
ほかのプロフィール（カンマ区切り）
プロフィールが複数ある場合：
最初に合うものを使う
実績が最も多いものを使う
プロフィールから取り入れる内容：
順番と間隔
順番だけ
1ゲームの長さ：
プロフィールどおり（速度で調整）
下で設定した時間に合わせて伸縮する
世界の解除率が合う位置に挟んで解除
プロフィールに必要な解除時刻つき実績の割合（%、0 = 問わない）
これより多くが一度に解除されたプロフィールは使わない（%、100 = 常に使う）
夜間は解除しない
夜が明けてから最大…分ランダムに遅らせて再開
テンプレートの保存期間（日、0 = 毎回 Steam に問い合わせる）
解除ペース：プロフィールのテンプレート
保存するのは実績名とその間の秒数だけです。名前、SteamID、日付は保存しません。
テンプレートを保存したゲーム：{n}
テンプレートを削除
ペースのテンプレート
今から解除する場合の流れです。見るだけでは何も変わりません。
このゲーム専用のプロフィール
表示
このゲームで使う
共通のプロフィールを使う
間隔
予定
出典
プロフィール
世界の解除率
未解除の実績 {n} 個、プロフィール {number} の {cover} % に解除時刻があります。合計で約 {time}。
このゲームに合うプロフィールがありません。この順番は世界の解除率によるものです。
プロフィールに沿ったペースがオフのため、このテンプレートはまだ使われません。設定の「実績」にあります。
{name}：解除ペース用の専用プロフィールを保存しました。
{name}：解除ペースに再び共通のプロフィールを使います。
✖ このプロフィールにはこのゲームの実績が表示されていません。
✖ このプロフィールにはこのゲームの解除時刻が少なすぎます。
✖ このプロフィールではほとんどの実績が同じ瞬間に解除されており、ペースを読み取れません。
プレビューとゲームごとのプロフィール：ゲームの実績を開いて「ペースのテンプレート」をクリックします。
""",
    "zh-CN": """
更多个人资料（用逗号分隔）
有多个个人资料时：
使用第一个合适的
使用成就最多的
从个人资料中采用：
顺序和间隔
仅顺序
每个游戏的时长：
与个人资料相同，按速度调整
拉长或缩短到下方设置的时间
插在中间，放到全球解锁率合适的位置
个人资料中至少要有解锁时间的成就（%，0 = 不限）
同一时刻解锁的超过此比例则跳过该个人资料（%，100 = 从不）
夜间不解锁
夜间结束后随机推迟最多 … 分钟再继续
保留模板（天，0 = 每次都询问 Steam）
解锁节奏：来自个人资料的模板
只保存成就名称和它们之间的秒数：不保存名字、SteamID 和日期。
已保存模板的游戏：{n}
删除模板
节奏模板
应用从现在起会这样解锁。查看不会改变任何内容。
此游戏专用的个人资料
显示
用于此游戏
使用通用个人资料
间隔
预计
来源
个人资料
全球解锁率
{n} 个未解锁成就，个人资料 {number} 中 {cover} % 有解锁时间。总共约 {time}。
没有适合此游戏的个人资料。此顺序来自全球解锁率。
按个人资料的节奏已关闭，因此尚未使用此模板。可在设置的“成就”中找到。
{name}：已保存解锁节奏的专用个人资料。
{name}：解锁节奏重新使用通用个人资料。
✖ 该个人资料没有显示此游戏的成就。
✖ 该个人资料中此游戏的解锁时间太少。
✖ 该个人资料中大多数成就在同一时刻解锁，无法读出节奏。
预览和每个游戏的专用个人资料：打开某个游戏的成就，然后点击“节奏模板”。
""",
    "zh-TW": """
更多個人檔案（以逗號分隔）
有多個個人檔案時：
使用第一個合適的
使用成就最多的
從個人檔案採用：
順序和間隔
僅順序
每個遊戲的時長：
與個人檔案相同，依速度調整
拉長或縮短到下方設定的時間
插在中間，放到全球解鎖率合適的位置
個人檔案中至少要有解鎖時間的成就（%，0 = 不限）
同一時刻解鎖的超過此比例則略過該個人檔案（%，100 = 從不）
夜間不解鎖
夜間結束後隨機延後最多 … 分鐘再繼續
保留範本（天，0 = 每次都詢問 Steam）
解鎖節奏：來自個人檔案的範本
只儲存成就名稱和它們之間的秒數：不儲存名字、SteamID 和日期。
已儲存範本的遊戲：{n}
刪除範本
節奏範本
應用程式從現在起會這樣解鎖。檢視不會改變任何內容。
此遊戲專用的個人檔案
顯示
用於此遊戲
使用通用個人檔案
間隔
預計
來源
個人檔案
全球解鎖率
{n} 個未解鎖成就，個人檔案 {number} 中 {cover} % 有解鎖時間。總共約 {time}。
沒有適合此遊戲的個人檔案。此順序來自全球解鎖率。
依個人檔案的節奏已關閉，因此尚未使用此範本。可在設定的「成就」中找到。
{name}：已儲存解鎖節奏的專用個人檔案。
{name}：解鎖節奏重新使用通用個人檔案。
✖ 該個人檔案沒有顯示此遊戲的成就。
✖ 該個人檔案中此遊戲的解鎖時間太少。
✖ 該個人檔案中大多數成就在同一時刻解鎖，無法讀出節奏。
預覽和每個遊戲的專用個人檔案：開啟某個遊戲的成就，然後點選「節奏範本」。
""",
    "ko": """
다른 프로필 (쉼표로 구분)
프로필이 여러 개일 때:
맞는 첫 번째 프로필 사용
도전 과제가 가장 많은 프로필 사용
프로필에서 가져올 것:
순서와 간격
순서만
게임 한 개의 길이:
프로필과 같게, 속도로 조절
아래에 설정한 시간에 맞춰 늘리거나 줄이기
전 세계 해제율이 맞는 자리에 끼워 넣어 해제
프로필에 해제 시각이 있어야 하는 도전 과제 (%, 0 = 상관없음)
이보다 많이 한꺼번에 해제된 프로필은 건너뛰기 (%, 100 = 안 함)
밤에는 해제하지 않기
밤이 끝난 뒤 무작위로 최대 …분 후에 계속
템플릿 보관 (일, 0 = 매번 Steam에 묻기)
해제 속도: 프로필 템플릿
도전 과제 이름과 그 사이의 초만 저장됩니다. 이름, SteamID, 날짜는 저장하지 않습니다.
템플릿이 저장된 게임: {n}
템플릿 삭제
속도 템플릿
지금부터 앱이 해제할 순서입니다. 보기만 해서는 아무것도 바뀌지 않습니다.
이 게임 전용 프로필
표시
이 게임에 사용
일반 프로필 사용
간격
예상
출처
프로필
전 세계 해제율
남은 도전 과제 {n}개, 프로필 {number}에서 {cover} %에 해제 시각이 있습니다. 모두 약 {time}.
이 게임에 맞는 프로필이 없습니다. 이 순서는 전 세계 해제율에서 나왔습니다.
프로필에 따른 속도가 꺼져 있어 이 템플릿은 아직 사용되지 않습니다. 설정의 도전 과제에서 찾을 수 있습니다.
{name}: 해제 속도용 전용 프로필을 저장했습니다.
{name}: 해제 속도에 다시 일반 프로필을 사용합니다.
✖ 이 프로필에는 이 게임의 도전 과제가 표시되지 않습니다.
✖ 이 프로필에는 이 게임의 해제 시각이 너무 적습니다.
✖ 이 프로필에서는 대부분의 도전 과제가 같은 순간에 해제되어 속도를 읽을 수 없습니다.
미리보기와 게임별 프로필: 게임의 도전 과제를 열고 ‘속도 템플릿’을 클릭하세요.
""",
    "ar": """
ملفات أخرى (مفصولة بفواصل)
عند وجود عدة ملفات:
استخدم أول ملف مناسب
استخدم الملف الذي فيه أكثر الإنجازات
خذ من الملف:
الترتيب والفواصل
الترتيب فقط
مدة اللعبة:
كما في الملف، معدّلة بالسرعة
مدّها أو قلّصها إلى الوقت المحدد أدناه
افتحها بين الأخرى حيث تناسب النسبة العالمية
الإنجازات ذات وقت الفتح التي يجب أن تكون في الملف (%، 0 = لا يهم)
تجاوز الملف إذا فُتح أكثر من ذلك دفعة واحدة (%، 100 = أبدًا)
لا تفتح شيئًا ليلًا
المتابعة عشوائيًا بعد الليل بما يصل إلى … دقيقة
الاحتفاظ بالقوالب (أيام، 0 = اسأل Steam كل مرة)
وتيرة الفتح: قوالب من الملفات
تُحفظ أسماء الإنجازات والثواني بينها فقط: لا اسم ولا SteamID ولا تاريخ.
ألعاب لها قالب محفوظ: {n}
حذف القوالب
قالب الوتيرة
هكذا سيفتح التطبيق الإنجازات من الآن. المشاهدة لا تغيّر شيئًا.
ملف خاص بهذه اللعبة
عرض
استخدمه لهذه اللعبة
استخدم الملف العام
الفاصل
المتوقع
المصدر
الملف
النسبة العالمية
{n} إنجازات متبقية، {cover} % منها لها وقت في الملف {number}. المجموع نحو {time}.
لا يوجد ملف يناسب هذه اللعبة. هذا الترتيب من النسب العالمية.
الوتيرة حسب ملف متوقفة، لذلك لا يُستخدم هذا القالب بعد. تجدها في الإعدادات ضمن الإنجازات.
{name}: تم حفظ ملف خاص لوتيرة الفتح.
{name}: عاد الملف العام ساريًا لوتيرة الفتح.
✖ لا يعرض هذا الملف أي إنجازات لهذه اللعبة.
✖ في هذا الملف أوقات فتح قليلة جدًا لهذه اللعبة.
✖ في هذا الملف جاءت معظم الإنجازات في اللحظة نفسها، فلا يمكن قراءة وتيرة منه.
المعاينة وملف خاص لكل لعبة: افتح إنجازات لعبة وانقر على «قالب الوتيرة».
""",
    "hi": """
और प्रोफ़ाइल (अल्पविराम से अलग)
कई प्रोफ़ाइल होने पर:
पहली उपयुक्त प्रोफ़ाइल लें
सबसे ज़्यादा उपलब्धियों वाली लें
प्रोफ़ाइल से लें:
क्रम और विराम
केवल क्रम
एक गेम की अवधि:
प्रोफ़ाइल जैसी, गति के अनुसार बदली हुई
नीचे तय समय तक खींचें या घटाएँ
बीच में अनलॉक करें, जहाँ विश्वव्यापी दर ठीक बैठे
प्रोफ़ाइल में अनलॉक समय वाली कितनी उपलब्धियाँ हों (%, 0 = कोई भी)
इससे ज़्यादा एक साथ मिली हों तो प्रोफ़ाइल छोड़ें (%, 100 = कभी नहीं)
रात में कुछ अनलॉक न करें
रात के बाद यादृच्छिक रूप से … मिनट तक बाद में जारी रखें
टेम्पलेट रखें (दिन, 0 = हर बार Steam से पूछें)
अनलॉक गति: प्रोफ़ाइल के टेम्पलेट
केवल उपलब्धियों के नाम और उनके बीच के सेकंड रखे जाते हैं: न नाम, न SteamID, न तारीख।
सहेजे टेम्पलेट वाले गेम: {n}
टेम्पलेट हटाएँ
गति टेम्पलेट
ऐप अब से इसी तरह अनलॉक करेगा। देखने से कुछ नहीं बदलता।
इस गेम के लिए अलग प्रोफ़ाइल
दिखाएँ
इस गेम के लिए इस्तेमाल करें
सामान्य प्रोफ़ाइल इस्तेमाल करें
विराम
अनुमानित
स्रोत
प्रोफ़ाइल
विश्वव्यापी दर
{n} बाकी उपलब्धियाँ, प्रोफ़ाइल {number} में {cover} % का समय है। कुल लगभग {time}।
इस गेम के लिए कोई प्रोफ़ाइल उपयुक्त नहीं। यह क्रम विश्वव्यापी दरों से है।
प्रोफ़ाइल के अनुसार गति बंद है, इसलिए यह टेम्पलेट अभी इस्तेमाल नहीं होता। यह सेटिंग में उपलब्धियों के अंतर्गत है।
{name}: अनलॉक गति के लिए अलग प्रोफ़ाइल सहेजी गई।
{name}: अनलॉक गति के लिए फिर सामान्य प्रोफ़ाइल मान्य है।
✖ यह प्रोफ़ाइल इस गेम की कोई उपलब्धि नहीं दिखाती।
✖ इस प्रोफ़ाइल में इस गेम के अनलॉक समय बहुत कम हैं।
✖ इस प्रोफ़ाइल में ज़्यादातर उपलब्धियाँ एक ही पल में मिलीं, इसलिए कोई गति नहीं पढ़ी जा सकती।
पूर्वावलोकन और हर गेम की अलग प्रोफ़ाइल: किसी गेम की उपलब्धियाँ खोलें और “गति टेम्पलेट” पर क्लिक करें।
""",
}

TEXTS = {lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _LINES.items()}
