"""Texts of "Buy missing cards" (v3.2.7), one line per text in the order of ``KEYS``."""
from __future__ import annotations

KEYS = tuple("""
buy_title buy_btn buy_hint buy_level buy_foil buy_min_have buy_min_share buy_min_hours buy_max_sets buy_order buy_order_fewest buy_order_cheap
buy_order_name buy_max_card buy_max_set buy_budget buy_skip_drops buy_again_days buy_per_page buy_hours buy_load buy_prices buy_cart buy_next
buy_col_need buy_col_cost buy_col_owned buy_sum buy_picked buy_never buy_reading buy_none buy_nothing buy_confirm buy_yes buy_pages buy_note
buy_opened buy_state_new buy_state_ready buy_state_short buy_state_opened buy_gone buy_library cache_name_card_buy cache_desc_card_buy
""".split())

_BLOCKS = {
    "en": """
Buy missing cards
Buy missing cards …
Works out how many of each card you still need up to the badge level you chose, and opens Steam's page with the right numbers filled in. You press the button there yourself; the program never buys anything.
Collect cards up to this badge level:
Foil badges, too (expensive)
Only sets with at least this many different cards (0 = also sets never started):
Only sets that are complete to at least this percentage:
Only games with at least this many hours:
This many sets in one go (0 = all):
Which sets come first:
fewest missing cards
cheapest
by name
Leave out sets with a card dearer than this (0 = no limit):
Leave out sets that cost more than this in total (0 = no limit):
Do not go above this amount in one go (0 = no limit):
Leave out games that still drop cards for free
Do not suggest a set again for this many days after opening it at Steam:
Different cards on one Steam page:
Cards and prices count as current for this many hours:
Read my badges
Work out prices
Into the basket at Steam
Open next page ({n} of {total})
To buy
About
You have
Matching sets: {sets}. Suggested: {n} sets, {pieces} cards, about {cost}.
Selected: {n} sets, {pieces} cards, about {cost}.
Not read yet. The program looks at your badges first and asks for prices only where you want them.
Reading cards and prices: {done} of {total} …
No set matches these settings.
Nobody is selling the missing cards of these sets right now.
Open Steam's page with {pieces} cards from {n} sets for about {cost}?
Open at Steam
That is more than fits on one page. There are {n} pages, one after the other.
At Steam, check the prices and press the button there. Steam places buy orders and needs enough money in your Steam Wallet. Cards you buy cannot be sold or traded for a week. Buy orders that are still open are not counted here.
Steam is open in the browser. Whether you buy is up to you.
price unknown
ready
not for sale: {n}
opened on {date}
not for sale
Please load your library first: without it, the hours of your games are unknown.
Missing cards
Your badges, the cards in them and what the missing ones cost on the market.
""",
    "de": """
Fehlende Karten kaufen
Fehlende Karten kaufen …
Rechnet aus, wie viele von jeder Karte dir bis zum gewählten Abzeichen-Level noch fehlen, und öffnet Steams Seite mit den richtigen Stückzahlen. Den Knopf dort drückst du selbst; das Programm kauft nie etwas.
Karten sammeln bis zu diesem Abzeichen-Level:
Auch Glanzabzeichen (teuer)
Nur Sets mit mindestens so vielen verschiedenen Karten (0 = auch nie begonnene):
Nur Sets, die mindestens zu so viel Prozent voll sind:
Nur Spiele mit mindestens so vielen Stunden:
So viele Sets auf einmal (0 = alle):
Welche Sets zuerst kommen:
wenigste fehlende Karten
günstigste
nach Name
Sets auslassen, in denen eine Karte mehr kostet als (0 = egal):
Sets auslassen, die insgesamt mehr kosten als (0 = egal):
Auf einmal nicht mehr ausgeben als (0 = egal):
Spiele auslassen, die noch gratis Karten abwerfen
Ein bei Steam geöffnetes Set so viele Tage nicht wieder vorschlagen:
Verschiedene Karten auf einer Steam-Seite:
Karten und Preise gelten so viele Stunden als aktuell:
Meine Abzeichen einlesen
Preise ausrechnen
Bei Steam in den Korb
Nächste Seite öffnen ({n} von {total})
Zu kaufen
Ungefähr
Du hast
Passende Sets: {sets}. Vorschlag: {n} Sets, {pieces} Karten, etwa {cost}.
Ausgewählt: {n} Sets, {pieces} Karten, etwa {cost}.
Noch nicht eingelesen. Das Programm schaut sich zuerst deine Abzeichen an und fragt nur dort nach Preisen, wo du willst.
Lese Karten und Preise: {done} von {total} …
Kein Set passt zu diesen Einstellungen.
Die fehlenden Karten dieser Sets verkauft gerade niemand.
Steams Seite mit {pieces} Karten aus {n} Sets für etwa {cost} öffnen?
Bei Steam öffnen
Das passt nicht auf eine Seite. Es werden {n} Seiten, eine nach der anderen.
Prüfe bei Steam die Preise und drücke dort den Knopf. Steam legt Kaufaufträge an und braucht genug Guthaben im Steam-Konto. Gekaufte Karten kannst du eine Woche lang nicht verkaufen oder tauschen. Noch offene Kaufaufträge sind hier nicht mitgezählt.
Steam ist im Browser offen. Ob du kaufst, entscheidest du.
Preis unbekannt
bereit
nicht im Angebot: {n}
geöffnet am {date}
nicht im Angebot
Bitte zuerst deine Bibliothek laden: Ohne sie sind die Stunden deiner Spiele unbekannt.
Fehlende Karten
Deine Abzeichen, die Karten darin und was die fehlenden auf dem Markt kosten.
""",
    "fr": """
Acheter les cartes manquantes
Acheter les cartes manquantes …
Calcule combien d'exemplaires de chaque carte il vous manque jusqu'au niveau de badge choisi et ouvre la page de Steam avec les bonnes quantités. C'est vous qui appuyez sur le bouton là-bas ; le programme n'achète jamais rien.
Réunir les cartes jusqu'à ce niveau de badge :
Aussi les badges brillants (chers)
Seulement les séries avec au moins ce nombre de cartes différentes (0 = aussi celles jamais commencées) :
Seulement les séries complètes à au moins ce pourcentage :
Seulement les jeux avec au moins ce nombre d'heures :
Nombre de séries en une fois (0 = toutes) :
Quelles séries d'abord :
le moins de cartes manquantes
les moins chères
par nom
Écarter les séries dont une carte coûte plus de (0 = sans limite) :
Écarter les séries qui coûtent plus au total que (0 = sans limite) :
Ne pas dépasser ce montant en une fois (0 = sans limite) :
Écarter les jeux qui donnent encore des cartes gratuites
Ne plus proposer une série ouverte chez Steam pendant ce nombre de jours :
Cartes différentes sur une page Steam :
Cartes et prix sont considérés à jour pendant ce nombre d'heures :
Lire mes badges
Calculer les prix
Dans le panier chez Steam
Ouvrir la page suivante ({n} sur {total})
À acheter
Environ
Vous avez
Séries correspondantes : {sets}. Proposition : {n} séries, {pieces} cartes, environ {cost}.
Sélection : {n} séries, {pieces} cartes, environ {cost}.
Pas encore lu. Le programme regarde d'abord vos badges et ne demande les prix que là où vous le voulez.
Lecture des cartes et des prix : {done} sur {total} …
Aucune série ne correspond à ces réglages.
Personne ne vend les cartes manquantes de ces séries en ce moment.
Ouvrir la page de Steam avec {pieces} cartes de {n} séries pour environ {cost} ?
Ouvrir chez Steam
Cela ne tient pas sur une page. Il y aura {n} pages, l'une après l'autre.
Chez Steam, vérifiez les prix puis appuyez sur le bouton. Steam place des ordres d'achat et il faut assez d'argent dans votre porte-monnaie Steam. Les cartes achetées ne peuvent être ni vendues ni échangées pendant une semaine. Les ordres d'achat encore ouverts ne sont pas comptés ici.
Steam est ouvert dans le navigateur. L'achat dépend de vous.
prix inconnu
prêt
pas en vente : {n}
ouvert le {date}
pas en vente
Chargez d'abord votre bibliothèque : sans elle, les heures de vos jeux sont inconnues.
Cartes manquantes
Vos badges, leurs cartes et le prix des cartes manquantes sur le marché.
""",
    "es": """
Comprar los cromos que faltan
Comprar los cromos que faltan …
Calcula cuántos cromos de cada tipo te faltan hasta el nivel de insignia elegido y abre la página de Steam con las cantidades correctas. El botón de allí lo pulsas tú; el programa nunca compra nada.
Reunir cromos hasta este nivel de insignia:
También insignias brillantes (caras)
Solo colecciones con al menos esta cantidad de cromos distintos (0 = también las no empezadas):
Solo colecciones completas al menos en este porcentaje:
Solo juegos con al menos estas horas:
Colecciones de una vez (0 = todas):
Qué colecciones van primero:
menos cromos por conseguir
las más baratas
por nombre
Omitir colecciones con un cromo más caro que (0 = sin límite):
Omitir colecciones que cuesten en total más de (0 = sin límite):
No superar este importe de una vez (0 = sin límite):
Omitir juegos que aún dan cromos gratis
No volver a proponer una colección abierta en Steam durante estos días:
Cromos distintos en una página de Steam:
Cromos y precios se consideran actuales durante estas horas:
Leer mis insignias
Calcular precios
A la cesta en Steam
Abrir la página siguiente ({n} de {total})
A comprar
Aprox.
Tienes
Colecciones que encajan: {sets}. Propuesta: {n} colecciones, {pieces} cromos, unos {cost}.
Seleccionado: {n} colecciones, {pieces} cromos, unos {cost}.
Aún sin leer. El programa mira primero tus insignias y solo pregunta precios donde tú quieras.
Leyendo cromos y precios: {done} de {total} …
Ninguna colección encaja con estos ajustes.
Ahora mismo nadie vende los cromos que faltan de estas colecciones.
¿Abrir la página de Steam con {pieces} cromos de {n} colecciones por unos {cost}?
Abrir en Steam
No cabe en una sola página. Serán {n} páginas, una tras otra.
En Steam, revisa los precios y pulsa allí el botón. Steam crea órdenes de compra y necesita saldo suficiente en tu cartera de Steam. Los cromos comprados no se pueden vender ni intercambiar durante una semana. Las órdenes de compra aún abiertas no se cuentan aquí.
Steam está abierto en el navegador. Comprar o no lo decides tú.
precio desconocido
listo
sin ofertas: {n}
abierto el {date}
sin ofertas
Carga primero tu biblioteca: sin ella no se conocen las horas de tus juegos.
Cromos que faltan
Tus insignias, sus cromos y lo que cuestan en el mercado los que faltan.
""",
    "it": """
Compra le carte mancanti
Compra le carte mancanti …
Calcola quante copie di ogni carta ti mancano fino al livello di medaglia scelto e apre la pagina di Steam con le quantità giuste. Il pulsante lì lo premi tu; il programma non compra mai nulla.
Raccogli carte fino a questo livello di medaglia:
Anche medaglie brillanti (costose)
Solo set con almeno questo numero di carte diverse (0 = anche quelli mai iniziati):
Solo set completi almeno a questa percentuale:
Solo giochi con almeno queste ore:
Quanti set in una volta (0 = tutti):
Quali set per primi:
meno carte mancanti
più economici
per nome
Escludi i set con una carta più cara di (0 = nessun limite):
Escludi i set che costano in totale più di (0 = nessun limite):
Non superare questo importo in una volta (0 = nessun limite):
Escludi i giochi che danno ancora carte gratis
Non riproporre un set aperto su Steam per questi giorni:
Carte diverse in una pagina di Steam:
Carte e prezzi valgono come aggiornati per queste ore:
Leggi le mie medaglie
Calcola i prezzi
Nel carrello su Steam
Apri la pagina successiva ({n} di {total})
Da comprare
Circa
Possiedi
Set adatti: {sets}. Proposta: {n} set, {pieces} carte, circa {cost}.
Selezionati: {n} set, {pieces} carte, circa {cost}.
Non ancora letto. Il programma guarda prima le tue medaglie e chiede i prezzi solo dove vuoi tu.
Lettura di carte e prezzi: {done} di {total} …
Nessun set corrisponde a queste impostazioni.
Al momento nessuno vende le carte mancanti di questi set.
Aprire la pagina di Steam con {pieces} carte di {n} set per circa {cost}?
Apri su Steam
Non entra in una sola pagina. Saranno {n} pagine, una dopo l'altra.
Su Steam controlla i prezzi e premi lì il pulsante. Steam crea ordini di acquisto e serve abbastanza credito nel Portafoglio di Steam. Le carte comprate non si possono vendere né scambiare per una settimana. Gli ordini di acquisto ancora aperti qui non sono contati.
Steam è aperto nel browser. Se comprare lo decidi tu.
prezzo sconosciuto
pronto
non in vendita: {n}
aperto il {date}
non in vendita
Carica prima la tua libreria: senza, le ore dei tuoi giochi non sono note.
Carte mancanti
Le tue medaglie, le loro carte e quanto costano sul mercato quelle mancanti.
""",
    "pt-BR": """
Comprar cartas que faltam
Comprar cartas que faltam …
Calcula quantas de cada carta ainda faltam até o nível de insígnia escolhido e abre a página do Steam com as quantidades certas. Quem aperta o botão lá é você; o programa nunca compra nada.
Juntar cartas até este nível de insígnia:
Também insígnias brilhantes (caras)
Só conjuntos com pelo menos esta quantidade de cartas diferentes (0 = também os nunca iniciados):
Só conjuntos completos em pelo menos esta porcentagem:
Só jogos com pelo menos estas horas:
Conjuntos de uma vez (0 = todos):
Quais conjuntos vêm primeiro:
menos cartas faltando
mais baratos
por nome
Deixar de fora conjuntos com uma carta mais cara que (0 = sem limite):
Deixar de fora conjuntos que custem no total mais que (0 = sem limite):
Não passar deste valor de uma vez (0 = sem limite):
Deixar de fora jogos que ainda dão cartas de graça
Não sugerir de novo um conjunto aberto no Steam por estes dias:
Cartas diferentes em uma página do Steam:
Cartas e preços valem como atuais por estas horas:
Ler minhas insígnias
Calcular preços
Para o carrinho no Steam
Abrir a próxima página ({n} de {total})
A comprar
Cerca de
Você tem
Conjuntos que servem: {sets}. Sugestão: {n} conjuntos, {pieces} cartas, cerca de {cost}.
Selecionados: {n} conjuntos, {pieces} cartas, cerca de {cost}.
Ainda não lido. O programa olha primeiro suas insígnias e só pergunta preços onde você quiser.
Lendo cartas e preços: {done} de {total} …
Nenhum conjunto combina com estas configurações.
Ninguém está vendendo as cartas que faltam destes conjuntos agora.
Abrir a página do Steam com {pieces} cartas de {n} conjuntos por cerca de {cost}?
Abrir no Steam
Não cabe em uma página. Serão {n} páginas, uma após a outra.
No Steam, confira os preços e aperte o botão lá. O Steam cria ordens de compra e precisa de saldo suficiente na sua Carteira Steam. As cartas compradas não podem ser vendidas nem trocadas por uma semana. Ordens de compra ainda abertas não são contadas aqui.
O Steam está aberto no navegador. Comprar ou não é com você.
preço desconhecido
pronto
sem oferta: {n}
aberto em {date}
sem oferta
Carregue primeiro sua biblioteca: sem ela, as horas dos seus jogos são desconhecidas.
Cartas que faltam
Suas insígnias, as cartas delas e quanto custam no mercado as que faltam.
""",
    "nl": """
Ontbrekende kaarten kopen
Ontbrekende kaarten kopen …
Rekent uit hoeveel je van elke kaart nog mist tot het gekozen badge-level en opent de Steam-pagina met de juiste aantallen. Op de knop daar druk je zelf; het programma koopt nooit iets.
Kaarten verzamelen tot dit badge-level:
Ook glimmende badges (duur)
Alleen sets met minstens zoveel verschillende kaarten (0 = ook nooit begonnen sets):
Alleen sets die voor minstens dit percentage compleet zijn:
Alleen games met minstens zoveel uren:
Zoveel sets in één keer (0 = alle):
Welke sets eerst:
minste ontbrekende kaarten
goedkoopste
op naam
Sets overslaan met een kaart die duurder is dan (0 = geen limiet):
Sets overslaan die in totaal meer kosten dan (0 = geen limiet):
In één keer niet boven dit bedrag gaan (0 = geen limiet):
Games overslaan die nog gratis kaarten geven
Een bij Steam geopende set zoveel dagen niet opnieuw voorstellen:
Verschillende kaarten op één Steam-pagina:
Kaarten en prijzen gelden zoveel uren als actueel:
Mijn badges inlezen
Prijzen uitrekenen
Bij Steam in het mandje
Volgende pagina openen ({n} van {total})
Te kopen
Ongeveer
Je hebt
Passende sets: {sets}. Voorstel: {n} sets, {pieces} kaarten, ongeveer {cost}.
Geselecteerd: {n} sets, {pieces} kaarten, ongeveer {cost}.
Nog niet ingelezen. Het programma bekijkt eerst je badges en vraagt alleen prijzen op waar jij dat wilt.
Kaarten en prijzen lezen: {done} van {total} …
Geen set past bij deze instellingen.
Niemand verkoopt nu de ontbrekende kaarten van deze sets.
De Steam-pagina met {pieces} kaarten uit {n} sets voor ongeveer {cost} openen?
Openen bij Steam
Dat past niet op één pagina. Het worden {n} pagina's, na elkaar.
Controleer bij Steam de prijzen en druk daar op de knop. Steam plaatst kooporders en heeft genoeg saldo in je Steam Wallet nodig. Gekochte kaarten kun je een week lang niet verkopen of ruilen. Kooporders die nog openstaan zijn hier niet meegeteld.
Steam staat open in de browser. Of je koopt, bepaal je zelf.
prijs onbekend
klaar
niet te koop: {n}
geopend op {date}
niet te koop
Laad eerst je bibliotheek: zonder is het aantal uren van je games onbekend.
Ontbrekende kaarten
Je badges, de kaarten daarin en wat de ontbrekende op de markt kosten.
""",
    "pl": """
Kup brakujące karty
Kup brakujące karty …
Oblicza, ilu sztuk każdej karty brakuje ci do wybranego poziomu odznaki, i otwiera stronę Steam z właściwymi liczbami. Przycisk na niej naciskasz samodzielnie; program nigdy niczego nie kupuje.
Zbieraj karty do tego poziomu odznaki:
Także odznaki foliowane (drogie)
Tylko zestawy z co najmniej tyloma różnymi kartami (0 = także nigdy nierozpoczęte):
Tylko zestawy kompletne co najmniej w tylu procentach:
Tylko gry z co najmniej tyloma godzinami:
Tyle zestawów naraz (0 = wszystkie):
Które zestawy najpierw:
najmniej brakujących kart
najtańsze
według nazwy
Pomijaj zestawy z kartą droższą niż (0 = bez limitu):
Pomijaj zestawy kosztujące łącznie więcej niż (0 = bez limitu):
Nie przekraczaj tej kwoty za jednym razem (0 = bez limitu):
Pomijaj gry, z których wciąż wypadają darmowe karty
Nie proponuj zestawu otwartego w Steam ponownie przez tyle dni:
Różne karty na jednej stronie Steam:
Karty i ceny uchodzą za aktualne przez tyle godzin:
Wczytaj moje odznaki
Oblicz ceny
Do koszyka w Steam
Otwórz następną stronę ({n} z {total})
Do kupienia
Około
Masz
Pasujące zestawy: {sets}. Propozycja: zestawy: {n}, karty: {pieces}, około {cost}.
Wybrano: zestawy: {n}, karty: {pieces}, około {cost}.
Jeszcze nie wczytano. Program najpierw ogląda twoje odznaki, a o ceny pyta tylko tam, gdzie chcesz.
Wczytywanie kart i cen: {done} z {total} …
Żaden zestaw nie pasuje do tych ustawień.
Nikt teraz nie sprzedaje brakujących kart z tych zestawów.
Otworzyć stronę Steam (karty: {pieces}, zestawy: {n}) za około {cost}?
Otwórz w Steam
To nie mieści się na jednej stronie. Liczba stron: {n}, jedna po drugiej.
W Steam sprawdź ceny i naciśnij tam przycisk. Steam składa zlecenia kupna i potrzebuje wystarczających środków w portfelu Steam. Kupionych kart nie można przez tydzień sprzedać ani wymienić. Otwarte zlecenia kupna nie są tu wliczone.
Steam jest otwarty w przeglądarce. O zakupie decydujesz ty.
cena nieznana
gotowe
brak ofert: {n}
otwarto {date}
brak ofert
Najpierw wczytaj bibliotekę: bez niej godziny w grach są nieznane.
Brakujące karty
Twoje odznaki, karty w nich i ceny brakujących kart na rynku.
""",
    "ru": """
Купить недостающие карточки
Купить недостающие карточки …
Считает, сколько каждой карточки не хватает до выбранного уровня значка, и открывает страницу Steam с нужными количествами. Кнопку там нажимаете вы сами; программа никогда ничего не покупает.
Собирать карточки до этого уровня значка:
Также металлические значки (дорого)
Только наборы, где есть не меньше стольких разных карточек (0 = и не начатые):
Только наборы, собранные не менее чем на столько процентов:
Только игры, где наиграно не меньше стольких часов:
Столько наборов за раз (0 = все):
Какие наборы сначала:
меньше всего не хватает
самые дешёвые
по названию
Пропускать наборы, где есть карточка дороже (0 = без предела):
Пропускать наборы, которые в сумме дороже (0 = без предела):
Не тратить за раз больше (0 = без предела):
Пропускать игры, где карточки ещё выпадают бесплатно
Не предлагать снова набор, открытый в Steam, столько дней:
Разных карточек на одной странице Steam:
Карточки и цены считаются свежими столько часов:
Прочитать мои значки
Рассчитать цены
В корзину в Steam
Открыть следующую страницу ({n} из {total})
Купить
Примерно
У вас
Подходящих наборов: {sets}. Предложение: наборов {n}, карточек {pieces}, примерно {cost}.
Выбрано: наборов {n}, карточек {pieces}, примерно {cost}.
Ещё не прочитано. Сначала программа смотрит ваши значки, а цены спрашивает только там, где вы хотите.
Читаю карточки и цены: {done} из {total} …
Ни один набор не подходит под эти настройки.
Недостающие карточки этих наборов сейчас никто не продаёт.
Открыть страницу Steam (карточек: {pieces}, наборов: {n}) примерно за {cost}?
Открыть в Steam
На одну страницу не помещается. Страниц будет {n}, одна за другой.
Проверьте в Steam цены и нажмите там кнопку. Steam создаёт запросы на покупку, и в кошельке Steam должно хватать денег. Купленные карточки нельзя продать или обменять неделю. Ещё открытые запросы на покупку здесь не учтены.
Steam открыт в браузере. Покупать или нет, решаете вы.
цена неизвестна
готово
нет в продаже: {n}
открыто {date}
нет в продаже
Сначала загрузите библиотеку: без неё часы в играх неизвестны.
Недостающие карточки
Ваши значки, карточки в них и цены недостающих на рынке.
""",
    "uk": """
Купити відсутні картки
Купити відсутні картки …
Рахує, скільки кожної картки бракує до вибраного рівня значка, і відкриває сторінку Steam з правильними кількостями. Кнопку там натискаєте ви самі; програма ніколи нічого не купує.
Збирати картки до цього рівня значка:
Також металеві значки (дорого)
Лише набори, де є щонайменше стільки різних карток (0 = і не розпочаті):
Лише набори, зібрані щонайменше на стільки відсотків:
Лише ігри, де награно щонайменше стільки годин:
Стільки наборів за раз (0 = усі):
Які набори спершу:
найменше бракує
найдешевші
за назвою
Пропускати набори, де є картка дорожча за (0 = без межі):
Пропускати набори, що разом дорожчі за (0 = без межі):
Не витрачати за раз більше ніж (0 = без межі):
Пропускати ігри, де картки ще випадають безкоштовно
Не пропонувати знову набір, відкритий у Steam, стільки днів:
Різних карток на одній сторінці Steam:
Картки та ціни вважаються свіжими стільки годин:
Прочитати мої значки
Порахувати ціни
До кошика у Steam
Відкрити наступну сторінку ({n} з {total})
Купити
Приблизно
У вас
Відповідних наборів: {sets}. Пропозиція: наборів {n}, карток {pieces}, приблизно {cost}.
Вибрано: наборів {n}, карток {pieces}, приблизно {cost}.
Ще не прочитано. Спершу програма дивиться ваші значки, а ціни питає лише там, де ви хочете.
Читаю картки та ціни: {done} з {total} …
Жоден набір не відповідає цим налаштуванням.
Відсутні картки цих наборів зараз ніхто не продає.
Відкрити сторінку Steam (карток: {pieces}, наборів: {n}) приблизно за {cost}?
Відкрити у Steam
На одну сторінку не вміщається. Сторінок буде {n}, одна за одною.
Перевірте у Steam ціни й натисніть там кнопку. Steam створює запити на купівлю, і в гаманці Steam має вистачати грошей. Куплені картки не можна продати чи обміняти тиждень. Ще відкриті запити на купівлю тут не враховано.
Steam відкрито в браузері. Купувати чи ні, вирішуєте ви.
ціна невідома
готово
немає у продажу: {n}
відкрито {date}
немає у продажу
Спершу завантажте бібліотеку: без неї години в іграх невідомі.
Відсутні картки
Ваші значки, картки в них і ціни відсутніх на ринку.
""",
    "tr": """
Eksik kartları satın al
Eksik kartları satın al …
Seçtiğiniz rozet seviyesine kadar her karttan kaç tane eksik olduğunu hesaplar ve Steam sayfasını doğru adetlerle açar. Oradaki düğmeye siz basarsınız; program asla bir şey satın almaz.
Bu rozet seviyesine kadar kart topla:
Parlak rozetler de (pahalı)
Yalnızca en az bu kadar farklı kartı olan setler (0 = hiç başlanmamışlar da):
Yalnızca en az bu yüzdede tamamlanmış setler:
Yalnızca en az bu kadar saat oynanmış oyunlar:
Bir seferde bu kadar set (0 = tümü):
Önce hangi setler:
en az eksik kart
en ucuz
ada göre
İçinde bundan pahalı kart olan setleri atla (0 = sınır yok):
Toplamı bundan pahalı setleri atla (0 = sınır yok):
Bir seferde bu tutarı aşma (0 = sınır yok):
Hâlâ ücretsiz kart düşüren oyunları atla
Steam'de açılan bir seti bu kadar gün yeniden önerme:
Bir Steam sayfasındaki farklı kart sayısı:
Kartlar ve fiyatlar bu kadar saat güncel sayılır:
Rozetlerimi oku
Fiyatları hesapla
Steam'de sepete
Sonraki sayfayı aç ({n} / {total})
Alınacak
Yaklaşık
Sizde
Uyan setler: {sets}. Öneri: {n} set, {pieces} kart, yaklaşık {cost}.
Seçilen: {n} set, {pieces} kart, yaklaşık {cost}.
Henüz okunmadı. Program önce rozetlerinize bakar ve yalnızca istediğiniz yerde fiyat sorar.
Kartlar ve fiyatlar okunuyor: {done} / {total} …
Bu ayarlara uyan set yok.
Bu setlerin eksik kartlarını şu anda kimse satmıyor.
Steam sayfası {n} setten {pieces} kartla, yaklaşık {cost} için açılsın mı?
Steam'de aç
Bu tek sayfaya sığmıyor. Art arda {n} sayfa olacak.
Steam'de fiyatları kontrol edin ve oradaki düğmeye basın. Steam satın alma emirleri oluşturur ve Steam Cüzdanınızda yeterli bakiye gerekir. Aldığınız kartlar bir hafta satılamaz veya takas edilemez. Hâlâ açık satın alma emirleri burada sayılmaz.
Steam tarayıcıda açık. Satın alıp almamak size kalmış.
fiyat bilinmiyor
hazır
satışta yok: {n}
{date} tarihinde açıldı
satışta yok
Lütfen önce kütüphanenizi yükleyin: onsuz oyunlarınızın saatleri bilinmez.
Eksik kartlar
Rozetleriniz, içindeki kartlar ve eksiklerin pazardaki fiyatı.
""",
    "ja": """
足りないカードを買う
足りないカードを買う …
選んだバッジレベルまでに各カードがあと何枚必要かを計算し、正しい枚数を入れた Steam のページを開きます。そこでボタンを押すのはあなたです。プログラムが購入することはありません。
このバッジレベルまでカードを集める：
Foil バッジも含める（高価）
この種類数以上のカードを持つセットだけ（0 = 未着手も含む）：
この割合（%）以上そろったセットだけ：
この時間以上プレイしたゲームだけ：
一度に扱うセット数（0 = すべて）：
先に選ぶセット：
足りないカードが少ない順
安い順
名前順
これより高いカードを含むセットを除く（0 = 制限なし）：
合計がこれより高いセットを除く（0 = 制限なし）：
一度の合計をこの額までにする（0 = 制限なし）：
まだ無料でカードが出るゲームを除く
Steam で開いたセットを再び提案しない日数：
Steam の 1 ページに載せるカードの種類数：
カードと価格を最新とみなす時間：
バッジを読み込む
価格を計算
Steam のカートへ
次のページを開く（{n} / {total}）
購入枚数
およそ
所持
該当セット：{sets}。提案：{n} セット、{pieces} 枚、約 {cost}。
選択中：{n} セット、{pieces} 枚、約 {cost}。
まだ読み込んでいません。まずバッジを確認し、価格は必要なところだけ問い合わせます。
カードと価格を読み込み中：{done} / {total} …
この設定に合うセットはありません。
これらのセットの足りないカードは現在誰も出品していません。
{n} セット、{pieces} 枚、約 {cost} の Steam ページを開きますか？
Steam で開く
1 ページに収まりません。{n} ページを順番に開きます。
Steam で価格を確認し、そこのボタンを押してください。Steam は買い注文を出すため、Steam ウォレットに十分な残高が必要です。買ったカードは 1 週間、売却もトレードもできません。まだ成立していない買い注文はここでは数えません。
ブラウザーで Steam を開きました。購入するかどうかはあなた次第です。
価格不明
準備完了
出品なし：{n}
{date} に開いた
出品なし
先にライブラリを読み込んでください。ないとゲームの時間がわかりません。
足りないカード
あなたのバッジ、その中のカード、足りないカードの市場価格。
""",
    "zh-CN": """
购买缺少的卡牌
购买缺少的卡牌 …
计算到所选徽章等级为止每张卡牌还缺多少，并打开已填好数量的 Steam 页面。那里的按钮由你自己按；本程序绝不会购买任何东西。
收集卡牌到此徽章等级：
也包括闪亮徽章（较贵）
仅限至少有这么多种卡牌的套组（0 = 也包括从未开始的）：
仅限完成度至少达到此百分比的套组：
仅限至少玩过这么多小时的游戏：
一次处理的套组数（0 = 全部）：
优先选择的套组：
缺少的卡牌最少
最便宜
按名称
排除含有单价高于此值的卡牌的套组（0 = 不限）：
排除总价高于此值的套组（0 = 不限）：
一次花费不超过（0 = 不限）：
排除仍会免费掉落卡牌的游戏
在 Steam 打开过的套组在这么多天内不再推荐：
每个 Steam 页面上的卡牌种类数：
卡牌和价格在这么多小时内视为最新：
读取我的徽章
计算价格
放入 Steam 购物篮
打开下一页（{n} / {total}）
需购买
约
已有
符合的套组：{sets}。推荐：{n} 套，{pieces} 张，约 {cost}。
已选择：{n} 套，{pieces} 张，约 {cost}。
尚未读取。程序会先查看你的徽章，只在你需要的地方查询价格。
正在读取卡牌和价格：{done} / {total} …
没有套组符合这些设置。
目前没有人出售这些套组缺少的卡牌。
打开 Steam 页面：{n} 套共 {pieces} 张卡牌，约 {cost}？
在 Steam 打开
一页放不下。将分成 {n} 页，依次打开。
请在 Steam 核对价格，然后按那里的按钮。Steam 会创建订购单，你的 Steam 钱包需要有足够余额。买到的卡牌一周内不能出售或交易。尚未成交的订购单未计算在内。
Steam 已在浏览器中打开。是否购买由你决定。
价格未知
就绪
无人出售：{n}
于 {date} 打开
无人出售
请先加载你的游戏库：否则无法得知游戏时长。
缺少的卡牌
你的徽章、其中的卡牌以及缺少的卡牌在市场上的价格。
""",
    "zh-TW": """
購買缺少的卡片
購買缺少的卡片 …
計算到所選徽章等級為止每張卡片還缺多少，並開啟已填好數量的 Steam 頁面。那裡的按鈕由你自己按；本程式絕不會購買任何東西。
收集卡片到此徽章等級：
也包括閃亮徽章（較貴）
僅限至少有這麼多種卡片的套組（0 = 也包括從未開始的）：
僅限完成度至少達到此百分比的套組：
僅限至少玩過這麼多小時的遊戲：
一次處理的套組數（0 = 全部）：
優先選擇的套組：
缺少的卡片最少
最便宜
依名稱
排除含有單價高於此值的卡片的套組（0 = 不限）：
排除總價高於此值的套組（0 = 不限）：
一次花費不超過（0 = 不限）：
排除仍會免費掉落卡片的遊戲
在 Steam 開啟過的套組在這麼多天內不再推薦：
每個 Steam 頁面上的卡片種類數：
卡片和價格在這麼多小時內視為最新：
讀取我的徽章
計算價格
放入 Steam 購物籃
開啟下一頁（{n} / {total}）
需購買
約
已有
符合的套組：{sets}。推薦：{n} 套，{pieces} 張，約 {cost}。
已選擇：{n} 套，{pieces} 張，約 {cost}。
尚未讀取。程式會先查看你的徽章，只在你需要的地方查詢價格。
正在讀取卡片和價格：{done} / {total} …
沒有套組符合這些設定。
目前沒有人出售這些套組缺少的卡片。
開啟 Steam 頁面：{n} 套共 {pieces} 張卡片，約 {cost}？
在 Steam 開啟
一頁放不下。將分成 {n} 頁，依次開啟。
請在 Steam 核對價格，然後按那裡的按鈕。Steam 會建立訂購單，你的 Steam 錢包需要有足夠餘額。買到的卡片一週內不能出售或交易。尚未成交的訂購單未計算在內。
Steam 已在瀏覽器中開啟。是否購買由你決定。
價格未知
就緒
無人出售：{n}
於 {date} 開啟
無人出售
請先載入你的遊戲庫：否則無法得知遊戲時數。
缺少的卡片
你的徽章、其中的卡片以及缺少的卡片在市場上的價格。
""",
    "ko": """
부족한 카드 구매
부족한 카드 구매 …
선택한 배지 레벨까지 카드마다 몇 장이 더 필요한지 계산하고, 알맞은 수량이 채워진 Steam 페이지를 엽니다. 그곳의 버튼은 직접 누릅니다. 프로그램은 절대 아무것도 구매하지 않습니다.
이 배지 레벨까지 카드 모으기:
은박 배지도 포함(비쌈)
서로 다른 카드가 이만큼 이상 있는 세트만(0 = 시작하지 않은 세트도):
이 비율(%) 이상 완성된 세트만:
이 시간 이상 플레이한 게임만:
한 번에 처리할 세트 수(0 = 모두):
먼저 고를 세트:
부족한 카드가 적은 순
저렴한 순
이름순
이보다 비싼 카드가 있는 세트 제외(0 = 제한 없음):
합계가 이보다 비싼 세트 제외(0 = 제한 없음):
한 번에 이 금액을 넘지 않기(0 = 제한 없음):
아직 카드가 무료로 나오는 게임 제외
Steam에서 연 세트를 다시 제안하지 않을 일수:
Steam 한 페이지에 넣을 카드 종류 수:
카드와 가격을 최신으로 볼 시간:
내 배지 읽기
가격 계산
Steam 장바구니로
다음 페이지 열기({n} / {total})
구매할 수
약
보유
해당 세트: {sets}. 제안: {n}세트, 카드 {pieces}장, 약 {cost}.
선택됨: {n}세트, 카드 {pieces}장, 약 {cost}.
아직 읽지 않았습니다. 먼저 배지를 살펴보고, 가격은 원하는 곳만 묻습니다.
카드와 가격을 읽는 중: {done} / {total} …
이 설정에 맞는 세트가 없습니다.
지금 이 세트들의 부족한 카드를 파는 사람이 없습니다.
{n}세트, 카드 {pieces}장, 약 {cost}의 Steam 페이지를 열까요?
Steam에서 열기
한 페이지에 다 들어가지 않습니다. {n}페이지를 차례로 엽니다.
Steam에서 가격을 확인하고 그곳의 버튼을 누르세요. Steam은 구매 주문을 넣으므로 Steam 지갑에 충분한 잔액이 필요합니다. 구매한 카드는 일주일 동안 판매하거나 거래할 수 없습니다. 아직 체결되지 않은 구매 주문은 여기서 세지 않습니다.
브라우저에 Steam이 열렸습니다. 구매 여부는 직접 결정하세요.
가격 모름
준비됨
판매 없음: {n}
{date}에 열었음
판매 없음
먼저 라이브러리를 불러오세요. 없으면 게임 시간을 알 수 없습니다.
부족한 카드
내 배지, 그 안의 카드, 부족한 카드의 장터 가격.
""",
    "ar": """
شراء البطاقات الناقصة
شراء البطاقات الناقصة …
يحسب كم ينقصك من كل بطاقة حتى مستوى الشارة الذي اخترته، ويفتح صفحة Steam بالكميات الصحيحة. أنت من يضغط الزر هناك؛ البرنامج لا يشتري شيئًا أبدًا.
جمع البطاقات حتى مستوى الشارة هذا:
الشارات اللامعة أيضًا (غالية)
فقط المجموعات التي فيها هذا العدد من البطاقات المختلفة على الأقل (0 = حتى التي لم تبدأ):
فقط المجموعات المكتملة بهذه النسبة المئوية على الأقل:
فقط الألعاب التي لُعبت هذا العدد من الساعات على الأقل:
عدد المجموعات في المرة الواحدة (0 = الكل):
أي المجموعات أولًا:
الأقل بطاقات ناقصة
الأرخص
حسب الاسم
استبعاد المجموعات التي فيها بطاقة أغلى من (0 = بلا حد):
استبعاد المجموعات التي يزيد مجموعها على (0 = بلا حد):
عدم تجاوز هذا المبلغ في المرة الواحدة (0 = بلا حد):
استبعاد الألعاب التي ما زالت تمنح بطاقات مجانية
عدم اقتراح مجموعة فُتحت في Steam مجددًا لهذا العدد من الأيام:
عدد البطاقات المختلفة في صفحة Steam واحدة:
تُعد البطاقات والأسعار حديثة لهذا العدد من الساعات:
قراءة شاراتي
حساب الأسعار
إلى السلة في Steam
فتح الصفحة التالية ({n} من {total})
للشراء
تقريبًا
لديك
المجموعات المطابقة: {sets}. الاقتراح: المجموعات {n}، البطاقات {pieces}، نحو {cost}.
المحدد: المجموعات {n}، البطاقات {pieces}، نحو {cost}.
لم تُقرأ بعد. ينظر البرنامج أولًا إلى شاراتك ولا يسأل عن الأسعار إلا حيث تريد.
قراءة البطاقات والأسعار: {done} من {total} …
لا توجد مجموعة تطابق هذه الإعدادات.
لا أحد يبيع البطاقات الناقصة لهذه المجموعات الآن.
فتح صفحة Steam (البطاقات: {pieces}، المجموعات: {n}) بنحو {cost}؟
فتح في Steam
لا يتسع ذلك في صفحة واحدة. عدد الصفحات {n}، واحدة تلو الأخرى.
تحقق من الأسعار في Steam ثم اضغط الزر هناك. ينشئ Steam طلبات شراء ويحتاج إلى رصيد كافٍ في محفظة Steam. لا يمكن بيع البطاقات المشتراة أو مبادلتها لمدة أسبوع. طلبات الشراء التي ما زالت مفتوحة غير محسوبة هنا.
‏Steam مفتوح في المتصفح. قرار الشراء لك.
السعر غير معروف
جاهز
غير معروضة: {n}
فُتحت في {date}
غير معروضة
يرجى تحميل مكتبتك أولًا: بدونها تكون ساعات ألعابك غير معروفة.
البطاقات الناقصة
شاراتك والبطاقات فيها وأسعار الناقصة في السوق.
""",
    "hi": """
कम पड़ रहे कार्ड ख़रीदें
कम पड़ रहे कार्ड ख़रीदें …
हिसाब लगाता है कि चुने गए बैज लेवल तक हर कार्ड के कितने और चाहिए, और सही संख्या भरकर Steam का पेज खोलता है। वहाँ बटन आप ख़ुद दबाते हैं; प्रोग्राम कभी कुछ नहीं ख़रीदता।
इस बैज लेवल तक कार्ड जमा करें:
फ़ॉइल बैज भी (महँगे)
केवल वे सेट जिनमें कम से कम इतने अलग कार्ड हों (0 = कभी शुरू न किए गए भी):
केवल वे सेट जो कम से कम इतने प्रतिशत पूरे हों:
केवल वे गेम जो कम से कम इतने घंटे खेले गए हों:
एक बार में इतने सेट (0 = सभी):
कौन से सेट पहले:
सबसे कम कार्ड बाक़ी
सबसे सस्ते
नाम के अनुसार
वे सेट छोड़ें जिनमें कोई कार्ड इससे महँगा हो (0 = कोई सीमा नहीं):
वे सेट छोड़ें जो कुल मिलाकर इससे महँगे हों (0 = कोई सीमा नहीं):
एक बार में इस रक़म से ऊपर न जाएँ (0 = कोई सीमा नहीं):
वे गेम छोड़ें जिनसे अब भी मुफ़्त कार्ड मिलते हैं
Steam पर खोला गया सेट इतने दिन फिर न सुझाएँ:
Steam के एक पेज पर अलग-अलग कार्ड:
कार्ड और दाम इतने घंटों तक ताज़ा माने जाते हैं:
मेरे बैज पढ़ें
दाम का हिसाब लगाएँ
Steam की टोकरी में
अगला पेज खोलें ({n} / {total})
ख़रीदने हैं
लगभग
आपके पास
मेल खाते सेट: {sets}। सुझाव: {n} सेट, {pieces} कार्ड, लगभग {cost}।
चुने गए: {n} सेट, {pieces} कार्ड, लगभग {cost}।
अभी तक नहीं पढ़ा गया। प्रोग्राम पहले आपके बैज देखता है और दाम केवल वहीं पूछता है जहाँ आप चाहें।
कार्ड और दाम पढ़े जा रहे हैं: {done} / {total} …
कोई सेट इन सेटिंग्स से मेल नहीं खाता।
इन सेटों के बाक़ी कार्ड अभी कोई नहीं बेच रहा।
{n} सेट के {pieces} कार्ड के साथ लगभग {cost} का Steam पेज खोलें?
Steam पर खोलें
यह एक पेज पर नहीं आता। एक के बाद एक {n} पेज होंगे।
Steam पर दाम जाँचें और वहाँ का बटन दबाएँ। Steam ख़रीद ऑर्डर बनाता है और आपके Steam Wallet में पर्याप्त पैसे चाहिए। ख़रीदे गए कार्ड एक हफ़्ते तक बेचे या बदले नहीं जा सकते। अभी खुले ख़रीद ऑर्डर यहाँ नहीं गिने जाते।
Steam ब्राउज़र में खुला है। ख़रीदना है या नहीं, यह आप तय करते हैं।
दाम अज्ञात
तैयार
बिक्री में नहीं: {n}
{date} को खोला गया
बिक्री में नहीं
पहले अपनी लाइब्रेरी लोड करें: उसके बिना आपके गेम के घंटे पता नहीं।
कम पड़ रहे कार्ड
आपके बैज, उनके कार्ड और बाक़ी कार्डों का मार्केट में दाम।
""",
}

TEXTS: dict[str, dict[str, str]] = {
    lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _BLOCKS.items()}
