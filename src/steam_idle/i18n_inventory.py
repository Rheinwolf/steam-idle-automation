"""Texts of the Inventory tab (v4.3.6) in all 17 languages, merged into :data:`i18n.TEXTS`.

``KEYS`` names the lines of every language block, in the same order. Words that also stand in the market
window come from :mod:`i18n_market`. ``packaging/gen_market_texts.py`` writes the Flutter tables from here.
"""
from __future__ import annotations

KEYS = """inv_hint inv_need_login inv_to_login inv_view_items inv_view_games inv_view_sold
inv_card_sellable inv_card_value inv_card_shown inv_unpriced
inv_sell_all inv_sell_some inv_protect inv_never_game inv_nothing inv_allow_ask
inv_state_all inv_state_sellable inv_state_locked inv_state_protected inv_all_games inv_all_kinds
inv_low inv_high inv_twice inv_reset inv_rules inv_rules_hint
inv_opt_kinds inv_opt_fresh_hours inv_opt_autoload inv_opt_autoprice inv_opt_double inv_opt_skip_games
inv_opt_load_pause inv_opt_columns inv_double_market inv_double_protect inv_double_sell
inv_loading_game inv_failed inv_left inv_plan_phone mk_skip_protected inv_sold_summary inv_col_time
inv_col_total""".split()

_BLOCKS = {
"en": """
All your Steam inventories in one place: cards, backgrounds, emoticons and the items of your games. Looking changes nothing; nothing is sold before you have confirmed the exact list.
To show your inventory the program needs your Steam login. You can log in under Free Packages.
Go to the login
Items
By game
Listed so far
Sellable
Worth after fees
Shown now
{n} without a price yet
Sell everything shown …
Sell selection …
Protect / unprotect
Never sell items of this game
Nothing that is shown can be sold with these rules.
Selling is switched off. Switch it on? You will still see the exact list first, and nothing is sold without your yes.
all
sellable
not sellable now
protected
All games
All kinds
You get at least
You get at most
Only what I have more than once
Reset the filter
Rules for selling
These rules only apply on this page. The market window keeps its own, more careful ones.
“Sell everything” includes
Before a sale, ask again for prices older than (hours)
Load the inventory when this page is opened
Get the prices right after loading
Double-click
Do not load the inventories of these games (AppIDs)
Pause between two inventories (seconds)
Columns
opens the item on the market
protects the item
sells the item …
Loading {name} ({n} of {total}) …
Steam did not hand out: {names}.
about {minutes} min left
Listing them takes about {minutes} min. Depending on your account, Steam then wants every listing confirmed in the Steam app on your phone (menu → Confirmations). Only then is it on the market, and the money comes when somebody buys it.
protected by you
{n} pieces listed so far, together {value} for you once they are sold.
Time
Together
""",
"de": """
Alle deine Steam-Inventare an einem Ort: Karten, Hintergründe, Emoticons und die Gegenstände deiner Spiele. Ansehen ändert nichts; verkauft wird erst, wenn du die genaue Liste bestätigt hast.
Um dein Inventar zu zeigen, braucht das Programm deine Steam-Anmeldung. Anmelden kannst du dich unter Free Packages.
Zur Anmeldung
Gegenstände
Nach Spiel
Bisher angeboten
Verkäuflich
Wert nach Gebühren
Gerade angezeigt
{n} noch ohne Preis
Alles Angezeigte verkaufen …
Auswahl verkaufen …
Schützen / freigeben
Gegenstände dieses Spiels nie verkaufen
Nichts von dem Angezeigten lässt sich mit diesen Regeln verkaufen.
Verkaufen ist ausgeschaltet. Einschalten? Du siehst trotzdem immer erst die genaue Liste, und ohne dein Ja wird nichts verkauft.
alle
verkäuflich
gerade nicht verkäuflich
geschützt
Alle Spiele
Alle Arten
Du bekommst mindestens
Du bekommst höchstens
Nur was ich mehrfach habe
Filter zurücksetzen
Regeln fürs Verkaufen
Diese Regeln gelten nur auf dieser Seite. Das Markt-Fenster behält seine eigenen, vorsichtigeren.
„Alles verkaufen“ umfasst
Vor einem Verkauf Preise neu holen, die älter sind als (Stunden)
Inventar laden, wenn diese Seite geöffnet wird
Preise gleich nach dem Laden holen
Doppelklick
Inventare dieser Spiele nicht laden (AppIDs)
Pause zwischen zwei Inventaren (Sekunden)
Spalten
öffnet den Gegenstand auf dem Markt
schützt den Gegenstand
verkauft den Gegenstand …
Lade {name} ({n} von {total}) …
Steam hat nicht herausgegeben: {names}.
noch etwa {minutes} Min.
Das Einstellen dauert etwa {minutes} Min. Je nach Konto will Steam danach jedes Angebot in der Steam-App auf deinem Handy bestätigt haben (Menü → Bestätigungen). Erst dann steht es auf dem Markt, und das Geld kommt, wenn es jemand kauft.
von dir geschützt
Bisher {n} Stück angeboten, zusammen {value} für dich, sobald sie verkauft sind.
Zeit
Zusammen
""",
"fr": """
Tous vos inventaires Steam au même endroit : cartes, arrière-plans, émoticônes et objets de vos jeux. Regarder ne change rien ; rien n'est vendu avant que vous ayez confirmé la liste exacte.
Pour afficher votre inventaire, le programme a besoin de votre connexion Steam. Vous pouvez vous connecter sous Free Packages.
Aller à la connexion
Objets
Par jeu
Mis en vente jusqu'ici
Vendables
Valeur après frais
Affichés actuellement
{n} encore sans prix
Vendre tout ce qui est affiché …
Vendre la sélection …
Protéger / libérer
Ne jamais vendre les objets de ce jeu
Rien de ce qui est affiché ne peut être vendu avec ces règles.
La vente est désactivée. L'activer ? Vous verrez toujours d'abord la liste exacte, et rien n'est vendu sans votre accord.
tous
vendables
non vendables pour l'instant
protégés
Tous les jeux
Tous les types
Vous recevez au moins
Vous recevez au plus
Seulement ce que j'ai en plusieurs exemplaires
Réinitialiser le filtre
Règles de vente
Ces règles ne valent que sur cette page. La fenêtre du marché garde les siennes, plus prudentes.
« Tout vendre » comprend
Avant une vente, redemander les prix plus vieux que (heures)
Charger l'inventaire à l'ouverture de cette page
Demander les prix juste après le chargement
Double-clic
Ne pas charger les inventaires de ces jeux (AppID)
Pause entre deux inventaires (secondes)
Colonnes
ouvre l'objet sur le marché
protège l'objet
vend l'objet …
Chargement de {name} ({n} sur {total}) …
Steam n'a pas communiqué : {names}.
encore environ {minutes} min
La mise en vente prend environ {minutes} min. Selon votre compte, Steam demande ensuite de confirmer chaque offre dans l'application Steam de votre téléphone (menu → Confirmations). Ce n'est qu'alors qu'elle est sur le marché, et l'argent arrive quand quelqu'un achète.
protégé par vous
{n} pièces mises en vente jusqu'ici, soit {value} pour vous une fois vendues.
Heure
Total
""",
"es": """
Todos tus inventarios de Steam en un solo lugar: cromos, fondos, emoticonos y los objetos de tus juegos. Mirar no cambia nada; no se vende nada hasta que confirmes la lista exacta.
Para mostrar tu inventario, el programa necesita tu inicio de sesión de Steam. Puedes iniciar sesión en Free Packages.
Ir al inicio de sesión
Objetos
Por juego
Puesto a la venta hasta ahora
Vendibles
Valor tras comisiones
Mostrado ahora
{n} aún sin precio
Vender todo lo mostrado …
Vender la selección …
Proteger / desproteger
No vender nunca objetos de este juego
Nada de lo mostrado se puede vender con estas reglas.
La venta está desactivada. ¿Activarla? Siempre verás primero la lista exacta y nada se vende sin tu sí.
todos
vendibles
no vendibles ahora
protegidos
Todos los juegos
Todos los tipos
Recibes como mínimo
Recibes como máximo
Solo lo que tengo repetido
Restablecer el filtro
Reglas de venta
Estas reglas solo valen en esta página. La ventana del mercado conserva las suyas, más prudentes.
«Vender todo» incluye
Antes de vender, volver a pedir precios de más de (horas)
Cargar el inventario al abrir esta página
Pedir los precios justo después de cargar
Doble clic
No cargar los inventarios de estos juegos (AppID)
Pausa entre dos inventarios (segundos)
Columnas
abre el objeto en el mercado
protege el objeto
vende el objeto …
Cargando {name} ({n} de {total}) …
Steam no entregó: {names}.
quedan unos {minutes} min
Ponerlos a la venta tarda unos {minutes} min. Según tu cuenta, Steam pide después confirmar cada oferta en la aplicación de Steam del móvil (menú → Confirmaciones). Solo entonces está en el mercado, y el dinero llega cuando alguien lo compra.
protegido por ti
{n} piezas puestas a la venta hasta ahora, en total {value} para ti cuando se vendan.
Hora
En total
""",
"it": """
Tutti i tuoi inventari di Steam in un unico posto: carte, sfondi, emoticon e gli oggetti dei tuoi giochi. Guardare non cambia nulla; non si vende nulla prima che tu abbia confermato l'elenco esatto.
Per mostrare l'inventario il programma ha bisogno del tuo accesso a Steam. Puoi accedere in Free Packages.
Vai all'accesso
Oggetti
Per gioco
Messi in vendita finora
Vendibili
Valore dopo le commissioni
Mostrati ora
{n} ancora senza prezzo
Vendi tutto ciò che è mostrato …
Vendi la selezione …
Proteggi / sblocca
Non vendere mai oggetti di questo gioco
Niente di ciò che è mostrato si può vendere con queste regole.
La vendita è disattivata. Attivarla? Vedrai comunque prima l'elenco esatto e nulla viene venduto senza il tuo sì.
tutti
vendibili
non vendibili ora
protetti
Tutti i giochi
Tutti i tipi
Ricevi almeno
Ricevi al massimo
Solo ciò che ho più volte
Reimposta il filtro
Regole di vendita
Queste regole valgono solo in questa pagina. La finestra del mercato mantiene le sue, più prudenti.
«Vendi tutto» comprende
Prima di una vendita, richiedi di nuovo i prezzi più vecchi di (ore)
Carica l'inventario all'apertura di questa pagina
Chiedi i prezzi subito dopo il caricamento
Doppio clic
Non caricare gli inventari di questi giochi (AppID)
Pausa tra due inventari (secondi)
Colonne
apre l'oggetto sul mercato
protegge l'oggetto
vende l'oggetto …
Carico {name} ({n} di {total}) …
Steam non ha fornito: {names}.
ancora circa {minutes} min
La messa in vendita richiede circa {minutes} min. A seconda dell'account, Steam chiede poi di confermare ogni offerta nell'app Steam del telefono (menu → Conferme). Solo allora è sul mercato, e il denaro arriva quando qualcuno compra.
protetto da te
{n} pezzi messi in vendita finora, in totale {value} per te quando saranno venduti.
Ora
In totale
""",
"pt-BR": """
Todos os seus inventários da Steam em um só lugar: cartas, planos de fundo, emoticons e os itens dos seus jogos. Olhar não muda nada; nada é vendido antes de você confirmar a lista exata.
Para mostrar seu inventário, o programa precisa do seu login da Steam. Você pode entrar em Free Packages.
Ir para o login
Itens
Por jogo
Anunciados até agora
Vendáveis
Valor após as taxas
Mostrados agora
{n} ainda sem preço
Vender tudo o que é mostrado …
Vender a seleção …
Proteger / desproteger
Nunca vender itens deste jogo
Nada do que é mostrado pode ser vendido com estas regras.
A venda está desativada. Ativar? Você sempre verá primeiro a lista exata, e nada é vendido sem o seu sim.
todos
vendáveis
não vendáveis agora
protegidos
Todos os jogos
Todos os tipos
Você recebe no mínimo
Você recebe no máximo
Só o que tenho repetido
Redefinir o filtro
Regras de venda
Estas regras valem só nesta página. A janela do mercado mantém as dela, mais cuidadosas.
“Vender tudo” inclui
Antes de vender, pedir de novo preços com mais de (horas)
Carregar o inventário ao abrir esta página
Buscar os preços logo após carregar
Clique duplo
Não carregar os inventários destes jogos (AppIDs)
Pausa entre dois inventários (segundos)
Colunas
abre o item no mercado
protege o item
vende o item …
Carregando {name} ({n} de {total}) …
A Steam não entregou: {names}.
faltam cerca de {minutes} min
Anunciar leva cerca de {minutes} min. Dependendo da sua conta, a Steam pede depois a confirmação de cada anúncio no aplicativo Steam do celular (menu → Confirmações). Só então ele está no mercado, e o dinheiro chega quando alguém compra.
protegido por você
{n} peças anunciadas até agora, ao todo {value} para você quando forem vendidas.
Hora
Ao todo
""",
"nl": """
Al je Steam-inventarissen op één plek: kaarten, achtergronden, emoticons en de items van je games. Kijken verandert niets; er wordt niets verkocht voordat je de exacte lijst hebt bevestigd.
Om je inventaris te tonen heeft het programma je Steam-aanmelding nodig. Aanmelden kan onder Free Packages.
Naar de aanmelding
Items
Per game
Tot nu toe aangeboden
Verkoopbaar
Waarde na kosten
Nu getoond
{n} nog zonder prijs
Alles wat getoond wordt verkopen …
Selectie verkopen …
Beschermen / vrijgeven
Items van deze game nooit verkopen
Niets van wat getoond wordt kan met deze regels worden verkocht.
Verkopen staat uit. Inschakelen? Je ziet altijd eerst de exacte lijst en zonder jouw ja wordt niets verkocht.
alle
verkoopbaar
nu niet verkoopbaar
beschermd
Alle games
Alle soorten
Je krijgt minstens
Je krijgt hoogstens
Alleen wat ik meermaals heb
Filter wissen
Regels voor het verkopen
Deze regels gelden alleen op deze pagina. Het marktvenster houdt zijn eigen, voorzichtigere regels.
“Alles verkopen” omvat
Vóór een verkoop prijzen opnieuw ophalen die ouder zijn dan (uren)
Inventaris laden wanneer deze pagina wordt geopend
Prijzen meteen na het laden ophalen
Dubbelklik
Inventarissen van deze games niet laden (AppID's)
Pauze tussen twee inventarissen (seconden)
Kolommen
opent het item op de markt
beschermt het item
verkoopt het item …
{name} laden ({n} van {total}) …
Steam gaf niet vrij: {names}.
nog ongeveer {minutes} min
Het aanbieden duurt ongeveer {minutes} min. Afhankelijk van je account wil Steam daarna elk aanbod bevestigd hebben in de Steam-app op je telefoon (menu → Bevestigingen). Pas dan staat het op de markt, en het geld komt wanneer iemand het koopt.
door jou beschermd
Tot nu toe {n} stuks aangeboden, samen {value} voor jou zodra ze verkocht zijn.
Tijd
Samen
""",
"pl": """
Wszystkie twoje ekwipunki Steam w jednym miejscu: karty, tła, emotikony i przedmioty z twoich gier. Oglądanie niczego nie zmienia; nic nie zostanie sprzedane, zanim nie potwierdzisz dokładnej listy.
Aby pokazać ekwipunek, program potrzebuje twojego logowania do Steam. Zalogować możesz się w Free Packages.
Przejdź do logowania
Przedmioty
Według gry
Wystawione dotąd
Do sprzedania
Wartość po opłatach
Teraz widoczne
{n} jeszcze bez ceny
Sprzedaj wszystko, co widać …
Sprzedaj zaznaczone …
Chroń / zdejmij ochronę
Nigdy nie sprzedawaj przedmiotów z tej gry
Niczego z widocznych rzeczy nie można sprzedać według tych zasad.
Sprzedaż jest wyłączona. Włączyć? I tak zawsze najpierw zobaczysz dokładną listę, a bez twojej zgody nic nie zostanie sprzedane.
wszystkie
do sprzedania
teraz nie do sprzedania
chronione
Wszystkie gry
Wszystkie rodzaje
Dostajesz co najmniej
Dostajesz co najwyżej
Tylko to, co mam wielokrotnie
Wyczyść filtr
Zasady sprzedaży
Te zasady obowiązują tylko na tej stronie. Okno rynku zachowuje własne, ostrożniejsze.
„Sprzedaj wszystko” obejmuje
Przed sprzedażą pobierz ponownie ceny starsze niż (godziny)
Wczytaj ekwipunek po otwarciu tej strony
Pobierz ceny zaraz po wczytaniu
Podwójne kliknięcie
Nie wczytuj ekwipunków tych gier (AppID)
Przerwa między dwoma ekwipunkami (sekundy)
Kolumny
otwiera przedmiot na rynku
chroni przedmiot
sprzedaje przedmiot …
Wczytuję {name} ({n} z {total}) …
Steam nie udostępnił: {names}.
jeszcze około {minutes} min
Wystawianie potrwa około {minutes} min. Zależnie od konta Steam chce potem potwierdzenia każdej oferty w aplikacji Steam na telefonie (menu → Potwierdzenia). Dopiero wtedy jest na rynku, a pieniądze przychodzą, gdy ktoś kupi.
chronione przez ciebie
Dotąd wystawiono {n} szt., razem {value} dla ciebie po sprzedaży.
Czas
Razem
""",
"ru": """
Все ваши инвентари Steam в одном месте: карточки, фоны, смайлики и предметы ваших игр. Просмотр ничего не меняет; ничего не продаётся, пока вы не подтвердите точный список.
Чтобы показать инвентарь, программе нужен ваш вход в Steam. Войти можно в разделе Free Packages.
Перейти ко входу
Предметы
По играм
Выставлено ранее
Можно продать
Стоимость после комиссий
Сейчас показано
{n} пока без цены
Продать всё показанное …
Продать выбранное …
Защитить / снять защиту
Никогда не продавать предметы этой игры
Ничего из показанного нельзя продать по этим правилам.
Продажа выключена. Включить? Вы всё равно сначала увидите точный список, и без вашего согласия ничего не продаётся.
все
можно продать
сейчас нельзя продать
защищённые
Все игры
Все виды
Вы получите не меньше
Вы получите не больше
Только то, чего у меня несколько
Сбросить фильтр
Правила продажи
Эти правила действуют только на этой странице. У окна рынка остаются свои, более осторожные.
«Продать всё» включает
Перед продажей заново запрашивать цены старше (часов)
Загружать инвентарь при открытии этой страницы
Запрашивать цены сразу после загрузки
Двойной щелчок
Не загружать инвентари этих игр (AppID)
Пауза между двумя инвентарями (секунды)
Столбцы
открывает предмет на рынке
защищает предмет
продаёт предмет …
Загружаю {name} ({n} из {total}) …
Steam не выдал: {names}.
осталось около {minutes} мин
Выставление займёт около {minutes} мин. В зависимости от аккаунта Steam затем просит подтвердить каждый лот в приложении Steam на телефоне (меню → Подтверждения). Только после этого он на рынке, а деньги приходят, когда его купят.
защищено вами
Выставлено {n} шт., всего {value} для вас после продажи.
Время
Всего
""",
"uk": """
Усі ваші інвентарі Steam в одному місці: картки, фони, смайлики та предмети ваших ігор. Перегляд нічого не змінює; нічого не продається, доки ви не підтвердите точний список.
Щоб показати інвентар, програмі потрібен ваш вхід у Steam. Увійти можна в розділі Free Packages.
Перейти до входу
Предмети
За грою
Виставлено раніше
Можна продати
Вартість після комісій
Зараз показано
{n} ще без ціни
Продати все показане …
Продати вибране …
Захистити / зняти захист
Ніколи не продавати предмети цієї гри
Нічого з показаного не можна продати за цими правилами.
Продаж вимкнено. Увімкнути? Ви все одно спершу побачите точний список, і без вашої згоди нічого не продається.
усі
можна продати
зараз не можна продати
захищені
Усі ігри
Усі види
Ви отримаєте щонайменше
Ви отримаєте щонайбільше
Лише те, чого маю кілька
Скинути фільтр
Правила продажу
Ці правила діють лише на цій сторінці. Вікно ринку зберігає власні, обережніші.
«Продати все» охоплює
Перед продажем знову запитувати ціни, старші за (годин)
Завантажувати інвентар під час відкриття цієї сторінки
Запитувати ціни одразу після завантаження
Подвійне клацання
Не завантажувати інвентарі цих ігор (AppID)
Пауза між двома інвентарями (секунди)
Стовпці
відкриває предмет на ринку
захищає предмет
продає предмет …
Завантажую {name} ({n} з {total}) …
Steam не видав: {names}.
лишилося близько {minutes} хв
Виставлення триватиме близько {minutes} хв. Залежно від акаунта Steam потім просить підтвердити кожен лот у застосунку Steam на телефоні (меню → Підтвердження). Лише тоді він на ринку, а гроші надходять, коли його куплять.
захищено вами
Виставлено {n} шт., разом {value} для вас після продажу.
Час
Разом
""",
"tr": """
Tüm Steam envanterlerin tek yerde: kartlar, arka planlar, ifadeler ve oyunlarının eşyaları. Bakmak hiçbir şeyi değiştirmez; sen tam listeyi onaylamadan hiçbir şey satılmaz.
Envanterini göstermek için programın Steam oturumuna ihtiyacı var. Free Packages altında oturum açabilirsin.
Oturum açmaya git
Eşyalar
Oyuna göre
Şimdiye kadar satışa konan
Satılabilir
Ücretlerden sonraki değer
Şu an gösterilen
{n} tanesi henüz fiyatsız
Gösterilen her şeyi sat …
Seçileni sat …
Koru / korumayı kaldır
Bu oyunun eşyalarını asla satma
Gösterilenlerin hiçbiri bu kurallarla satılamaz.
Satış kapalı. Açılsın mı? Yine de önce tam listeyi görürsün ve senin onayın olmadan hiçbir şey satılmaz.
tümü
satılabilir
şu an satılamaz
korunan
Tüm oyunlar
Tüm türler
Eline geçen en az
Eline geçen en çok
Yalnızca birden fazla olanlar
Filtreyi sıfırla
Satış kuralları
Bu kurallar yalnızca bu sayfada geçerlidir. Pazar penceresi kendi, daha temkinli kurallarını korur.
“Her şeyi sat” şunları içerir
Satıştan önce şundan eski fiyatları yeniden sor (saat)
Bu sayfa açılınca envanteri yükle
Yüklemeden hemen sonra fiyatları al
Çift tıklama
Bu oyunların envanterlerini yükleme (AppID)
İki envanter arasındaki bekleme (saniye)
Sütunlar
eşyayı pazarda açar
eşyayı korur
eşyayı satar …
{name} yükleniyor ({n}/{total}) …
Steam şunları vermedi: {names}.
yaklaşık {minutes} dk kaldı
Satışa koymak yaklaşık {minutes} dk sürer. Hesabına göre Steam ardından her ilanın telefonundaki Steam uygulamasında onaylanmasını ister (menü → Onaylar). Ancak o zaman pazara çıkar ve para, biri satın alınca gelir.
senin koruman altında
Şimdiye kadar {n} parça satışa kondu, satılınca sana toplam {value}.
Zaman
Toplam
""",
"ja": """
すべての Steam インベントリを一か所に：カード、背景、エモートアイコン、ゲームのアイテム。見るだけでは何も変わりません。正確な一覧を確認するまで何も売られません。
インベントリを表示するには Steam へのログインが必要です。Free Packages でログインできます。
ログインへ移動
アイテム
ゲーム別
これまでの出品
売却可能
手数料後の価値
現在の表示分
{n} 件はまだ価格なし
表示中のものをすべて売る …
選択したものを売る …
保護する / 解除する
このゲームのアイテムは売らない
表示中のものに、このルールで売れるものはありません。
売却はオフになっています。オンにしますか？ それでも必ず先に正確な一覧が表示され、あなたの同意なしには何も売られません。
すべて
売却可能
今は売却不可
保護中
すべてのゲーム
すべての種類
受取額の下限
受取額の上限
複数持っているものだけ
フィルターをリセット
売却のルール
このルールはこのページだけに適用されます。マーケット画面には、より慎重な独自のルールが残ります。
「すべて売る」に含めるもの
売る前に、これより古い価格を取り直す（時間）
このページを開いたらインベントリを読み込む
読み込み直後に価格を取得する
ダブルクリック
これらのゲームのインベントリを読み込まない（AppID）
インベントリ間の待ち時間（秒）
列
アイテムをマーケットで開く
アイテムを保護する
アイテムを売る …
{name} を読み込み中（{n}/{total}）…
Steam から取得できませんでした：{names}
残り約 {minutes} 分
出品には約 {minutes} 分かかります。アカウントによっては、その後 Steam がスマホの Steam アプリ（メニュー → 確認）で出品ごとの確認を求めます。確認後に初めてマーケットに並び、誰かが買うとお金が入ります。
あなたが保護中
これまでに {n} 個を出品、売れれば合計 {value} を受け取れます。
時刻
合計
""",
"zh-CN": """
所有 Steam 库存集中在一处：卡牌、背景、表情以及你游戏中的物品。查看不会改变任何东西；在你确认准确清单之前，不会出售任何物品。
要显示你的库存，程序需要你的 Steam 登录。你可以在 Free Packages 中登录。
前往登录
物品
按游戏
迄今已上架
可出售
扣费后价值
当前显示
{n} 个尚无价格
出售所有显示的物品 …
出售所选 …
保护 / 取消保护
永不出售此游戏的物品
按照这些规则，显示的物品都无法出售。
出售功能已关闭。要开启吗？你仍会先看到准确清单，未经你同意不会出售任何物品。
全部
可出售
目前不可出售
已保护
所有游戏
所有种类
你至少得到
你最多得到
仅显示我有多个的
重置筛选
出售规则
这些规则仅适用于此页面。市场窗口保留自己更谨慎的规则。
“全部出售”包括
出售前重新查询早于以下时长的价格（小时）
打开此页面时加载库存
加载后立即查询价格
双击
不加载这些游戏的库存（AppID）
两个库存之间的间隔（秒）
列
在市场中打开该物品
保护该物品
出售该物品 …
正在加载 {name}（{n}/{total}）…
Steam 未提供：{names}。
还需约 {minutes} 分钟
上架大约需要 {minutes} 分钟。视你的账户而定，Steam 随后会要求在手机的 Steam 应用中逐个确认（菜单 → 确认）。确认后才会出现在市场上，有人购买后钱才会到账。
由你保护
迄今已上架 {n} 件，售出后你共得 {value}。
时间
合计
""",
"zh-TW": """
所有 Steam 物品庫集中在一處：卡片、背景、表情符號以及你遊戲中的物品。查看不會改變任何東西；在你確認準確清單之前，不會出售任何物品。
要顯示你的物品庫，程式需要你的 Steam 登入。你可以在 Free Packages 中登入。
前往登入
物品
依遊戲
至今已上架
可出售
扣費後價值
目前顯示
{n} 個尚無價格
出售所有顯示的物品 …
出售所選 …
保護 / 取消保護
永不出售此遊戲的物品
按照這些規則，顯示的物品都無法出售。
出售功能已關閉。要開啟嗎？你仍會先看到準確清單，未經你同意不會出售任何物品。
全部
可出售
目前不可出售
已保護
所有遊戲
所有種類
你至少得到
你最多得到
僅顯示我有多個的
重設篩選
出售規則
這些規則僅適用於此頁面。市集視窗保留自己更謹慎的規則。
「全部出售」包括
出售前重新查詢早於以下時間的價格（小時）
開啟此頁面時載入物品庫
載入後立即查詢價格
按兩下
不載入這些遊戲的物品庫（AppID）
兩個物品庫之間的間隔（秒）
欄位
在市集中開啟該物品
保護該物品
出售該物品 …
正在載入 {name}（{n}/{total}）…
Steam 未提供：{names}。
還需約 {minutes} 分鐘
上架大約需要 {minutes} 分鐘。視你的帳戶而定，Steam 隨後會要求在手機的 Steam 應用程式中逐一確認（選單 → 確認）。確認後才會出現在市集上，有人購買後錢才會入帳。
由你保護
至今已上架 {n} 件，售出後你共得 {value}。
時間
合計
""",
"ko": """
모든 Steam 보관함을 한곳에: 카드, 배경, 이모티콘, 게임 아이템. 보기만 해서는 아무것도 바뀌지 않으며, 정확한 목록을 확인하기 전에는 아무것도 판매되지 않습니다.
보관함을 표시하려면 Steam 로그인이 필요합니다. Free Packages에서 로그인할 수 있습니다.
로그인으로 이동
아이템
게임별
지금까지 등록
판매 가능
수수료 후 가치
현재 표시
{n}개는 아직 가격 없음
표시된 것 모두 판매 …
선택 항목 판매 …
보호 / 보호 해제
이 게임의 아이템은 판매하지 않기
표시된 것 중 이 규칙으로 판매할 수 있는 것이 없습니다.
판매가 꺼져 있습니다. 켤까요? 그래도 항상 정확한 목록이 먼저 표시되며, 동의 없이는 아무것도 판매되지 않습니다.
전체
판매 가능
지금은 판매 불가
보호됨
모든 게임
모든 종류
받는 금액 최소
받는 금액 최대
여러 개 있는 것만
필터 초기화
판매 규칙
이 규칙은 이 페이지에만 적용됩니다. 장터 창은 더 신중한 자체 규칙을 유지합니다.
“모두 판매”에 포함
판매 전 이보다 오래된 가격 다시 조회 (시간)
이 페이지를 열 때 보관함 불러오기
불러온 직후 가격 조회
두 번 클릭
이 게임들의 보관함은 불러오지 않기 (AppID)
보관함 사이 대기 시간 (초)
열
장터에서 아이템 열기
아이템 보호
아이템 판매 …
{name} 불러오는 중 ({n}/{total}) …
Steam이 제공하지 않음: {names}.
약 {minutes}분 남음
등록하는 데 약 {minutes}분 걸립니다. 계정에 따라 Steam이 이후 휴대폰의 Steam 앱(메뉴 → 확인)에서 등록마다 확인을 요구합니다. 그 후에야 장터에 올라가며, 누군가 구매하면 돈이 들어옵니다.
직접 보호함
지금까지 {n}개 등록, 판매되면 총 {value}을(를) 받습니다.
시간
합계
""",
"ar": """
كل مخزونات Steam لديك في مكان واحد: البطاقات والخلفيات والرموز التعبيرية وعناصر ألعابك. المشاهدة لا تغيّر شيئًا، ولا يُباع شيء قبل أن تؤكد القائمة الدقيقة.
لعرض مخزونك يحتاج البرنامج إلى تسجيل دخولك إلى Steam. يمكنك تسجيل الدخول ضمن Free Packages.
الانتقال إلى تسجيل الدخول
العناصر
حسب اللعبة
المعروض حتى الآن
قابل للبيع
القيمة بعد الرسوم
المعروض الآن
{n} بلا سعر بعد
بيع كل المعروض …
بيع المحدد …
حماية / إلغاء الحماية
عدم بيع عناصر هذه اللعبة أبدًا
لا يمكن بيع أي شيء من المعروض بهذه القواعد.
البيع متوقف. هل تريد تفعيله؟ سترى دائمًا القائمة الدقيقة أولًا، ولا يُباع شيء دون موافقتك.
الكل
قابل للبيع
غير قابل للبيع الآن
محمي
كل الألعاب
كل الأنواع
تحصل على الأقل على
تحصل على الأكثر على
فقط ما لدي أكثر من مرة
إعادة ضبط المرشح
قواعد البيع
تسري هذه القواعد على هذه الصفحة فقط. تحتفظ نافذة السوق بقواعدها الأكثر حذرًا.
«بيع الكل» يشمل
قبل البيع، إعادة طلب الأسعار الأقدم من (ساعات)
تحميل المخزون عند فتح هذه الصفحة
جلب الأسعار مباشرة بعد التحميل
النقر المزدوج
عدم تحميل مخزونات هذه الألعاب (AppID)
الفاصل بين مخزونين (ثوانٍ)
الأعمدة
يفتح العنصر في السوق
يحمي العنصر
يبيع العنصر …
جارٍ تحميل {name} ({n} من {total}) …
لم يقدّم Steam: {names}.
يتبقى نحو {minutes} دقيقة
يستغرق العرض نحو {minutes} دقيقة. حسب حسابك، يطلب Steam بعدها تأكيد كل عرض في تطبيق Steam على هاتفك (القائمة ← التأكيدات). عندها فقط يظهر في السوق، ويصل المال عندما يشتريه أحد.
محمي من قبلك
عُرضت {n} قطعة حتى الآن، بمجموع {value} لك عند بيعها.
الوقت
المجموع
""",
"hi": """
आपकी सभी Steam इन्वेंटरी एक जगह: कार्ड, बैकग्राउंड, इमोटिकॉन और आपके गेम की वस्तुएँ। देखने से कुछ नहीं बदलता; जब तक आप सटीक सूची की पुष्टि नहीं करते, कुछ नहीं बिकता।
आपकी इन्वेंटरी दिखाने के लिए प्रोग्राम को आपका Steam लॉगिन चाहिए। आप Free Packages में लॉगिन कर सकते हैं।
लॉगिन पर जाएँ
वस्तुएँ
गेम के अनुसार
अब तक सूचीबद्ध
बेचने योग्य
शुल्क के बाद मूल्य
अभी दिखाया गया
{n} अभी बिना मूल्य के
दिखाई गई सभी चीज़ें बेचें …
चयन बेचें …
सुरक्षित करें / सुरक्षा हटाएँ
इस गेम की वस्तुएँ कभी न बेचें
इन नियमों से दिखाई गई कोई चीज़ नहीं बेची जा सकती।
बेचना बंद है। चालू करें? फिर भी आपको पहले सटीक सूची दिखेगी, और आपकी हाँ के बिना कुछ नहीं बिकता।
सभी
बेचने योग्य
अभी बेचने योग्य नहीं
सुरक्षित
सभी गेम
सभी प्रकार
आपको कम से कम मिले
आपको अधिक से अधिक मिले
केवल जो मेरे पास एक से अधिक हैं
फ़िल्टर रीसेट करें
बेचने के नियम
ये नियम केवल इस पेज पर लागू होते हैं। मार्केट विंडो अपने अधिक सतर्क नियम रखती है।
“सब बेचें” में शामिल
बेचने से पहले इससे पुराने मूल्य फिर पूछें (घंटे)
यह पेज खुलने पर इन्वेंटरी लोड करें
लोड होते ही मूल्य लाएँ
डबल-क्लिक
इन गेम की इन्वेंटरी लोड न करें (AppID)
दो इन्वेंटरी के बीच विराम (सेकंड)
कॉलम
वस्तु को मार्केट पर खोलता है
वस्तु को सुरक्षित करता है
वस्तु बेचता है …
{name} लोड हो रहा है ({n}/{total}) …
Steam ने नहीं दिया: {names}।
लगभग {minutes} मिनट शेष
सूचीबद्ध करने में लगभग {minutes} मिनट लगते हैं। आपके खाते के अनुसार Steam इसके बाद फ़ोन के Steam ऐप में हर लिस्टिंग की पुष्टि माँगता है (मेनू → पुष्टियाँ)। तभी वह मार्केट पर आती है, और पैसा तब मिलता है जब कोई उसे खरीदता है।
आपके द्वारा सुरक्षित
अब तक {n} नग सूचीबद्ध, बिकने पर आपको कुल {value}।
समय
कुल
""",
}


def _block(lang: str) -> dict[str, str]:
    lines = _BLOCKS[lang].strip("\n").split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"i18n_inventory: {lang} has {len(lines)} texts instead of {len(KEYS)}")
    return dict(zip(KEYS, lines))


TEXTS = {lang: _block(lang) for lang in _BLOCKS}
