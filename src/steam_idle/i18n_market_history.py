"""Texts of the price history of the whole market and of the updating rules (v4.8.2), all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`. The intervals are made at the end.
"""
from __future__ import annotations

KEYS = tuple("""
mh_title mh_hint mh_on mh_start mh_delete mh_delete_ask mh_ask mh_estimate mh_estimate_guess mh_now mh_running mh_ready
mh_complete mh_wait_listing mh_wait_inventory mh_wait_market mh_wait_no_list mh_wait_full mh_wait_no_room mh_stock
mh_scope_own mh_order mh_own_first mh_days mh_keep_days mh_min_offers mh_min_price mh_adapt mh_cap_gb upd_title upd_hint
inv_opt_update_days mkt_every mkt_cost mkt_cost_once mkt_daily_ask mh_measuring cache_name_market_history
cache_desc_market_history upd_never upd_once upd_1 upd_n mh_keep_0 mh_keep_n mkt_auto_all
""".split())

_LINES = {
    "en": """
Price history of the whole market
Loads what every item on the Steam market has cost since it exists, one item at a time. That takes weeks, but it goes on after every restart where it stopped. Your own items come first. It asks without your login and waits while your inventory or the market list is loading. The market list is needed for it.
Load the price history of every item
Load all price histories
Delete the histories
Delete all price histories of the market? Loading them again takes weeks. The history of your own inventory stays.
{estimate}\\n\\nIt runs in the background, only while the program is open, and you can pause it at any time. Start now?
{n} items, about {time} of running time, about {size} on the drive.
This is a guess: the market list is not complete yet and is loaded first.
Now: {name}
{done} of {total} histories ({percent} %), about {left} to go · one question every {pause} s
Ready to go on.
Complete. New prices come with every update of the market list.
Making the list of what is still missing …
Waiting until your inventory has finished loading.
Waiting until the market list has finished loading.
Waiting for the market list: nothing in it yet that fits these settings.
The size limit is reached. Raise it to go on.
Too little room on the drive.
{n} histories kept, {size}
only my own items
What comes first:
My own items before everything else
Ask Steam for a history again:
How much history to keep:
Only items with at least this many offers:
Only items from this price (US dollars):
Go slower by itself after "too many requests"
This file may grow to at most (GB):
How often to update
Your own items and the whole market have an interval each. Updating never deletes what is already there.
My items (contents and prices):
The whole market:
One pass is about {size} of download and {time}. With this interval that makes about {month} a month.
One pass is about {size} of download and {time}.
Update the whole market every day?\\n\\nThat is about {month} of download a month, and the program asks Steam for about {time} every day. The price histories have to wait during that time, and Steam may slow your connection down on its market. Every 7 days is recommended.
Counting …
Price histories of the market
What every item on the Steam market used to cost, in a file of its own (market_history.db). Refreshing goes on loading what is missing.
only by hand
once, then go on with the prices of the market list
every day
every {n} days
everything Steam knows
the last {n} days
Update the whole market by itself
""",
    "de": """
Preisverlauf des ganzen Markts
Lädt, was jeder Gegenstand auf dem Steam-Markt gekostet hat, seit es ihn gibt, einen nach dem anderen. Das dauert Wochen, geht aber nach jedem Neustart dort weiter, wo es aufgehört hat. Deine eigenen Gegenstände kommen zuerst. Gefragt wird ohne deine Anmeldung; solange dein Inventar oder die Marktliste lädt, wartet es. Die Marktliste ist dafür nötig.
Preisverlauf aller Gegenstände laden
Alle Preisverläufe laden
Verläufe löschen
Alle Preisverläufe des Markts löschen? Neu laden dauert Wochen. Der Verlauf deines eigenen Inventars bleibt.
{estimate}\\n\\nDas läuft im Hintergrund, nur solange das Programm offen ist, und du kannst es jederzeit anhalten. Jetzt starten?
{n} Gegenstände, etwa {time} Laufzeit, etwa {size} auf dem Laufwerk.
Das ist geschätzt: Die Marktliste ist noch nicht vollständig und wird zuerst geladen.
Gerade: {name}
{done} von {total} Verläufen ({percent} %), noch etwa {left} · eine Frage alle {pause} s
Bereit zum Weiterladen.
Vollständig. Neue Preise kommen mit jeder Aktualisierung der Marktliste dazu.
Stelle zusammen, was noch fehlt …
Wartet, bis dein Inventar fertig geladen ist.
Wartet, bis die Marktliste fertig geladen ist.
Wartet auf die Marktliste: Darin steht noch nichts, was zu diesen Einstellungen passt.
Die Größengrenze ist erreicht. Erhöhe sie, damit es weitergeht.
Zu wenig Platz auf dem Laufwerk.
{n} Verläufe gespeichert, {size}
nur meine eigenen Gegenstände
Was zuerst kommt:
Meine eigenen Gegenstände vor allem anderen
Steam erneut nach einem Verlauf fragen:
Wie viel Verlauf behalten:
Nur Gegenstände mit mindestens so vielen Angeboten:
Nur Gegenstände ab diesem Preis (US-Dollar):
Nach „zu viele Anfragen“ von selbst langsamer fragen
Diese Datei darf höchstens so groß werden (GB):
Wie oft aktualisieren
Deine eigenen Gegenstände und der ganze Markt haben je einen eigenen Abstand. Aktualisieren löscht nie, was schon da ist.
Meine Gegenstände (Inhalt und Preise):
Der ganze Markt:
Ein Durchlauf sind etwa {size} Download und {time}. Mit diesem Abstand macht das etwa {month} im Monat.
Ein Durchlauf sind etwa {size} Download und {time}.
Den ganzen Markt jeden Tag aktualisieren?\\n\\nDas sind etwa {month} Download im Monat, und das Programm fragt Steam jeden Tag etwa {time} lang. So lange müssen die Preisverläufe warten, und Steam kann deinen Anschluss auf dem Markt ausbremsen. Empfohlen sind alle 7 Tage.
Zähle …
Preisverläufe des Markts
Was jeder Gegenstand auf dem Steam-Markt früher gekostet hat, in einer eigenen Datei (market_history.db). Aktualisieren lädt weiter, was noch fehlt.
nur von Hand
einmal, danach mit den Preisen der Marktliste fortschreiben
jeden Tag
alle {n} Tage
alles, was Steam weiß
die letzten {n} Tage
Den ganzen Markt automatisch aktualisieren
""",
    "fr": """
Historique des prix de tout le marché
Charge ce que chaque objet du marché Steam a coûté depuis qu’il existe, un objet après l’autre. Cela prend des semaines, mais reprend là où c’était arrêté après chaque redémarrage. Tes propres objets passent en premier. Les questions se font sans ta connexion et attendent pendant que ton inventaire ou la liste du marché se charge. La liste du marché est nécessaire.
Charger l’historique des prix de tous les objets
Charger tous les historiques
Supprimer les historiques
Supprimer tous les historiques de prix du marché ? Les recharger prend des semaines. L’historique de ton propre inventaire reste.
{estimate}\\n\\nCela tourne en arrière-plan, seulement quand le programme est ouvert, et tu peux suspendre à tout moment. Démarrer maintenant ?
{n} objets, environ {time} de fonctionnement, environ {size} sur le disque.
C’est une estimation : la liste du marché n’est pas encore complète et sera chargée d’abord.
En ce moment : {name}
{done} historiques sur {total} ({percent} %), encore environ {left} · une question toutes les {pause} s
Prêt à continuer.
Complet. De nouveaux prix arrivent à chaque mise à jour de la liste du marché.
Préparation de la liste de ce qui manque …
Attend que ton inventaire ait fini de se charger.
Attend que la liste du marché ait fini de se charger.
Attend la liste du marché : elle ne contient encore rien qui corresponde à ces réglages.
La taille maximale est atteinte. Augmente-la pour continuer.
Pas assez de place sur le disque.
{n} historiques gardés, {size}
seulement mes propres objets
Ce qui passe en premier :
Mes propres objets avant tout le reste
Redemander un historique à Steam :
Durée d’historique à garder :
Seulement les objets avec au moins autant d’offres :
Seulement les objets à partir de ce prix (dollars US) :
Ralentir de soi-même après « trop de requêtes »
Taille maximale de ce fichier (Go) :
Fréquence des mises à jour
Tes propres objets et le marché entier ont chacun leur intervalle. Mettre à jour ne supprime jamais ce qui est déjà là.
Mes objets (contenu et prix) :
Tout le marché :
Un passage représente environ {size} à télécharger et {time}. Avec cet intervalle, cela fait environ {month} par mois.
Un passage représente environ {size} à télécharger et {time}.
Mettre à jour tout le marché chaque jour ?\\n\\nCela représente environ {month} à télécharger par mois, et le programme interroge Steam environ {time} chaque jour. Pendant ce temps, les historiques de prix doivent attendre, et Steam peut ralentir ta connexion sur son marché. Tous les 7 jours est recommandé.
Comptage …
Historiques des prix du marché
Ce que chaque objet du marché Steam coûtait auparavant, dans un fichier à part (market_history.db). Actualiser continue de charger ce qui manque.
seulement à la main
une fois, puis continuer avec les prix de la liste du marché
chaque jour
tous les {n} jours
tout ce que Steam connaît
les {n} derniers jours
Mettre à jour tout le marché automatiquement
""",
    "es": """
Historial de precios de todo el mercado
Carga lo que ha costado cada artículo del mercado de Steam desde que existe, uno tras otro. Tarda semanas, pero después de cada reinicio sigue donde lo dejó. Tus propios artículos van primero. Pregunta sin tu sesión y espera mientras se carga tu inventario o la lista del mercado. La lista del mercado es necesaria.
Cargar el historial de precios de todos los artículos
Cargar todos los historiales
Borrar los historiales
¿Borrar todos los historiales de precios del mercado? Volver a cargarlos lleva semanas. El historial de tu propio inventario se queda.
{estimate}\\n\\nFunciona en segundo plano, solo mientras el programa está abierto, y puedes pausarlo cuando quieras. ¿Empezar ahora?
{n} artículos, unas {time} de funcionamiento, unos {size} en el disco.
Es una estimación: la lista del mercado aún no está completa y se carga primero.
Ahora: {name}
{done} de {total} historiales ({percent} %), quedan unas {left} · una pregunta cada {pause} s
Listo para continuar.
Completo. Con cada actualización de la lista del mercado llegan precios nuevos.
Preparando la lista de lo que falta …
Espera a que termine de cargarse tu inventario.
Espera a que termine de cargarse la lista del mercado.
Espera la lista del mercado: todavía no contiene nada que encaje con estos ajustes.
Se ha alcanzado el tamaño máximo. Auméntalo para continuar.
Muy poco espacio en el disco.
{n} historiales guardados, {size}
solo mis propios artículos
Qué va primero:
Mis propios artículos antes que todo lo demás
Volver a pedir un historial a Steam:
Cuánto historial conservar:
Solo artículos con al menos estas ofertas:
Solo artículos a partir de este precio (dólares):
Ir más despacio por sí solo tras «demasiadas solicitudes»
Tamaño máximo de este archivo (GB):
Con qué frecuencia actualizar
Tus propios artículos y el mercado entero tienen cada uno su intervalo. Actualizar nunca borra lo que ya hay.
Mis artículos (contenido y precios):
Todo el mercado:
Una pasada son unos {size} de descarga y {time}. Con este intervalo son unos {month} al mes.
Una pasada son unos {size} de descarga y {time}.
¿Actualizar todo el mercado cada día?\\n\\nSon unos {month} de descarga al mes, y el programa pregunta a Steam durante unas {time} cada día. Mientras tanto los historiales de precios tienen que esperar, y Steam puede frenar tu conexión en su mercado. Se recomienda cada 7 días.
Contando …
Historiales de precios del mercado
Lo que costaba antes cada artículo del mercado de Steam, en un archivo propio (market_history.db). Actualizar sigue cargando lo que falta.
solo a mano
una vez, después continuar con los precios de la lista del mercado
cada día
cada {n} días
todo lo que Steam sabe
los últimos {n} días
Actualizar todo el mercado automáticamente
""",
    "it": """
Andamento dei prezzi di tutto il mercato
Carica quanto è costato ogni oggetto del mercato di Steam da quando esiste, uno dopo l’altro. Ci vogliono settimane, ma dopo ogni riavvio riprende da dove si era fermato. I tuoi oggetti vengono prima. Chiede senza il tuo accesso e aspetta mentre si carica il tuo inventario o l’elenco del mercato. L’elenco del mercato è necessario.
Carica l’andamento dei prezzi di tutti gli oggetti
Carica tutti gli andamenti
Elimina gli andamenti
Eliminare tutti gli andamenti dei prezzi del mercato? Ricaricarli richiede settimane. L’andamento del tuo inventario resta.
{estimate}\\n\\nFunziona in background, solo mentre il programma è aperto, e puoi metterlo in pausa in qualsiasi momento. Iniziare ora?
{n} oggetti, circa {time} di funzionamento, circa {size} sul disco.
È una stima: l’elenco del mercato non è ancora completo e viene caricato prima.
Ora: {name}
{done} andamenti su {total} ({percent} %), ancora circa {left} · una domanda ogni {pause} s
Pronto a continuare.
Completo. A ogni aggiornamento dell’elenco del mercato arrivano nuovi prezzi.
Preparo l’elenco di ciò che manca …
Aspetta che il tuo inventario finisca di caricarsi.
Aspetta che l’elenco del mercato finisca di caricarsi.
Aspetta l’elenco del mercato: non contiene ancora nulla che corrisponda a queste impostazioni.
La dimensione massima è raggiunta. Aumentala per continuare.
Troppo poco spazio sul disco.
{n} andamenti conservati, {size}
solo i miei oggetti
Cosa viene prima:
I miei oggetti prima di tutto il resto
Chiedere di nuovo un andamento a Steam:
Quanto andamento conservare:
Solo oggetti con almeno queste offerte:
Solo oggetti a partire da questo prezzo (dollari USA):
Rallentare da solo dopo «troppe richieste»
Dimensione massima di questo file (GB):
Ogni quanto aggiornare
I tuoi oggetti e l’intero mercato hanno ciascuno il proprio intervallo. L’aggiornamento non elimina mai ciò che c’è già.
I miei oggetti (contenuto e prezzi):
Tutto il mercato:
Un passaggio è circa {size} di download e {time}. Con questo intervallo fanno circa {month} al mese.
Un passaggio è circa {size} di download e {time}.
Aggiornare tutto il mercato ogni giorno?\\n\\nSono circa {month} di download al mese, e il programma interroga Steam per circa {time} ogni giorno. Nel frattempo gli andamenti dei prezzi devono aspettare, e Steam può rallentare la tua connessione sul suo mercato. Si consigliano 7 giorni.
Conteggio …
Andamenti dei prezzi del mercato
Quanto costava prima ogni oggetto del mercato di Steam, in un file a parte (market_history.db). Aggiornare continua a caricare ciò che manca.
solo a mano
una volta, poi continuare con i prezzi dell’elenco del mercato
ogni giorno
ogni {n} giorni
tutto ciò che Steam conosce
gli ultimi {n} giorni
Aggiornare tutto il mercato automaticamente
""",
    "pt-BR": """
Histórico de preços de todo o mercado
Carrega quanto cada item do mercado da Steam custou desde que existe, um de cada vez. Leva semanas, mas depois de cada reinício continua de onde parou. Os seus próprios itens vêm primeiro. Pergunta sem o seu login e espera enquanto o seu inventário ou a lista do mercado carrega. A lista do mercado é necessária.
Carregar o histórico de preços de todos os itens
Carregar todos os históricos
Excluir os históricos
Excluir todos os históricos de preços do mercado? Carregar de novo leva semanas. O histórico do seu próprio inventário fica.
{estimate}\\n\\nIsso roda em segundo plano, só enquanto o programa está aberto, e você pode pausar a qualquer momento. Começar agora?
{n} itens, cerca de {time} de execução, cerca de {size} no disco.
É uma estimativa: a lista do mercado ainda não está completa e é carregada primeiro.
Agora: {name}
{done} de {total} históricos ({percent} %), faltam cerca de {left} · uma pergunta a cada {pause} s
Pronto para continuar.
Completo. Novos preços chegam a cada atualização da lista do mercado.
Montando a lista do que ainda falta …
Esperando o seu inventário terminar de carregar.
Esperando a lista do mercado terminar de carregar.
Esperando a lista do mercado: ainda não há nada nela que combine com estas configurações.
O tamanho máximo foi atingido. Aumente-o para continuar.
Pouco espaço no disco.
{n} históricos guardados, {size}
só os meus próprios itens
O que vem primeiro:
Os meus próprios itens antes de todo o resto
Perguntar de novo à Steam por um histórico:
Quanto histórico guardar:
Só itens com pelo menos esta quantidade de ofertas:
Só itens a partir deste preço (dólares):
Ficar mais lento sozinho depois de “muitas solicitações”
Tamanho máximo deste arquivo (GB):
Com que frequência atualizar
Os seus próprios itens e o mercado inteiro têm um intervalo cada. Atualizar nunca exclui o que já existe.
Meus itens (conteúdo e preços):
Todo o mercado:
Uma passagem são cerca de {size} de download e {time}. Com este intervalo, dá cerca de {month} por mês.
Uma passagem são cerca de {size} de download e {time}.
Atualizar todo o mercado todos os dias?\\n\\nSão cerca de {month} de download por mês, e o programa pergunta à Steam por cerca de {time} todos os dias. Nesse tempo os históricos de preços precisam esperar, e a Steam pode desacelerar a sua conexão no mercado. O recomendado é a cada 7 dias.
Contando …
Históricos de preços do mercado
Quanto cada item do mercado da Steam custava antes, em um arquivo próprio (market_history.db). Atualizar continua carregando o que falta.
só manualmente
uma vez, depois continuar com os preços da lista do mercado
todos os dias
a cada {n} dias
tudo o que a Steam sabe
os últimos {n} dias
Atualizar todo o mercado automaticamente
""",
    "nl": """
Prijsverloop van de hele markt
Laadt wat elk voorwerp op de Steam-markt heeft gekost sinds het bestaat, een voor een. Dat duurt weken, maar gaat na elke herstart verder waar het gebleven was. Je eigen voorwerpen komen eerst. Er wordt zonder je aanmelding gevraagd, en er wordt gewacht zolang je inventaris of de marktlijst laadt. De marktlijst is ervoor nodig.
Prijsverloop van alle voorwerpen laden
Alle prijsverlopen laden
Verlopen verwijderen
Alle prijsverlopen van de markt verwijderen? Opnieuw laden duurt weken. Het verloop van je eigen inventaris blijft.
{estimate}\\n\\nDit loopt op de achtergrond, alleen zolang het programma open is, en je kunt altijd pauzeren. Nu starten?
{n} voorwerpen, ongeveer {time} looptijd, ongeveer {size} op de schijf.
Dit is een schatting: de marktlijst is nog niet compleet en wordt eerst geladen.
Nu: {name}
{done} van {total} verlopen ({percent} %), nog ongeveer {left} · één vraag per {pause} s
Klaar om verder te gaan.
Compleet. Bij elke update van de marktlijst komen er nieuwe prijzen bij.
Lijst maken van wat nog ontbreekt …
Wacht tot je inventaris klaar is met laden.
Wacht tot de marktlijst klaar is met laden.
Wacht op de marktlijst: er staat nog niets in dat bij deze instellingen past.
De maximale grootte is bereikt. Verhoog die om verder te gaan.
Te weinig ruimte op de schijf.
{n} verlopen bewaard, {size}
alleen mijn eigen voorwerpen
Wat eerst komt:
Mijn eigen voorwerpen vóór al het andere
Steam opnieuw om een verloop vragen:
Hoeveel verloop bewaren:
Alleen voorwerpen met minstens zoveel aanbiedingen:
Alleen voorwerpen vanaf deze prijs (US-dollar):
Na ‘te veel verzoeken’ vanzelf langzamer vragen
Dit bestand mag hoogstens zo groot worden (GB):
Hoe vaak bijwerken
Je eigen voorwerpen en de hele markt hebben elk een eigen interval. Bijwerken verwijdert nooit wat er al is.
Mijn voorwerpen (inhoud en prijzen):
De hele markt:
Eén ronde is ongeveer {size} download en {time}. Met dit interval is dat ongeveer {month} per maand.
Eén ronde is ongeveer {size} download en {time}.
De hele markt elke dag bijwerken?\\n\\nDat is ongeveer {month} download per maand, en het programma bevraagt Steam elke dag ongeveer {time}. Zolang moeten de prijsverlopen wachten, en Steam kan je verbinding op de markt afremmen. Elke 7 dagen wordt aangeraden.
Tellen …
Prijsverlopen van de markt
Wat elk voorwerp op de Steam-markt vroeger kostte, in een eigen bestand (market_history.db). Vernieuwen laadt verder wat nog ontbreekt.
alleen met de hand
één keer, daarna aanvullen met de prijzen van de marktlijst
elke dag
elke {n} dagen
alles wat Steam weet
de laatste {n} dagen
De hele markt automatisch bijwerken
""",
    "pl": """
Historia cen całego rynku
Wczytuje, ile kosztował każdy przedmiot na rynku Steam, odkąd istnieje, jeden po drugim. Trwa to tygodnie, ale po każdym ponownym uruchomieniu idzie dalej od miejsca przerwania. Twoje przedmioty są pierwsze. Program pyta bez twojego logowania i czeka, gdy wczytuje się ekwipunek albo lista rynku. Lista rynku jest do tego potrzebna.
Wczytuj historię cen wszystkich przedmiotów
Wczytaj wszystkie historie cen
Usuń historie
Usunąć wszystkie historie cen rynku? Ponowne wczytanie trwa tygodnie. Historia twojego ekwipunku zostaje.
{estimate}\\n\\nDziała to w tle, tylko gdy program jest otwarty, i w każdej chwili możesz to wstrzymać. Zacząć teraz?
Przedmioty: {n}, około {time} działania, około {size} na dysku.
To szacunek: lista rynku nie jest jeszcze pełna i zostanie wczytana najpierw.
Teraz: {name}
{done} z {total} historii ({percent} %), zostało około {left} · jedno pytanie co {pause} s
Gotowe do dalszego wczytywania.
Komplet. Nowe ceny przychodzą z każdą aktualizacją listy rynku.
Układanie listy brakujących …
Czeka, aż twój ekwipunek się wczyta.
Czeka, aż lista rynku się wczyta.
Czeka na listę rynku: nie ma w niej jeszcze nic, co pasuje do tych ustawień.
Osiągnięto limit rozmiaru. Zwiększ go, aby iść dalej.
Za mało miejsca na dysku.
Zapisane historie: {n}, {size}
tylko moje przedmioty
Co najpierw:
Moje przedmioty przed całą resztą
Ponowne pytanie Steam o historię:
Ile historii zachować:
Tylko przedmioty z co najmniej tyloma ofertami:
Tylko przedmioty od tej ceny (dolary USA):
Samoczynnie zwalniaj po „zbyt wielu żądaniach”
Największy rozmiar tego pliku (GB):
Jak często aktualizować
Twoje przedmioty i cały rynek mają osobne odstępy. Aktualizacja nigdy nie usuwa tego, co już jest.
Moje przedmioty (zawartość i ceny):
Cały rynek:
Jedno przejście to około {size} pobierania i {time}. Przy tym odstępie daje to około {month} miesięcznie.
Jedno przejście to około {size} pobierania i {time}.
Aktualizować cały rynek codziennie?\\n\\nTo około {month} pobierania miesięcznie, a program pyta Steam codziennie przez około {time}. W tym czasie historie cen muszą czekać, a Steam może spowolnić twoje łącze na rynku. Zalecane jest co 7 dni.
Liczenie …
Historie cen rynku
Ile kosztował dawniej każdy przedmiot na rynku Steam, w osobnym pliku (market_history.db). Odświeżanie wczytuje dalej to, czego brakuje.
tylko ręcznie
raz, potem uzupełniać cenami z listy rynku
codziennie
co {n} dni
wszystko, co wie Steam
ostatnie {n} dni
Automatycznie aktualizuj cały rynek
""",
    "ru": """
История цен всей торговой площадки
Загружает, сколько стоил каждый предмет на торговой площадке Steam с момента появления, один за другим. Это занимает недели, но после каждого перезапуска продолжается с места остановки. Ваши предметы идут первыми. Запросы идут без вашего входа и ждут, пока загружается инвентарь или список площадки. Список площадки для этого нужен.
Загружать историю цен всех предметов
Загрузить все истории цен
Удалить истории
Удалить все истории цен площадки? Загрузка заново займёт недели. История вашего инвентаря останется.
{estimate}\\n\\nЭто работает в фоне, только пока программа открыта, и в любой момент можно приостановить. Начать сейчас?
Предметов: {n}, примерно {time} работы, примерно {size} на диске.
Это оценка: список площадки ещё не полон и загружается первым.
Сейчас: {name}
{done} из {total} историй ({percent} %), осталось примерно {left} · один запрос в {pause} с
Готово продолжать.
Всё загружено. Новые цены приходят с каждым обновлением списка площадки.
Составляется список недостающего …
Ждёт, пока загрузится ваш инвентарь.
Ждёт, пока загрузится список площадки.
Ждёт список площадки: в нём пока нет ничего подходящего под эти настройки.
Достигнут предел размера. Увеличьте его, чтобы продолжить.
Слишком мало места на диске.
Сохранено историй: {n}, {size}
только мои предметы
Что идёт первым:
Мои предметы раньше всего остального
Снова спрашивать Steam об истории:
Сколько истории хранить:
Только предметы, у которых предложений не меньше:
Только предметы от этой цены (доллары США):
Самостоятельно замедляться после «слишком много запросов»
Наибольший размер этого файла (ГБ):
Как часто обновлять
У ваших предметов и у всей площадки свои интервалы. Обновление никогда не удаляет то, что уже есть.
Мои предметы (содержимое и цены):
Вся площадка:
Один проход: примерно {size} загрузки и {time}. С этим интервалом выходит примерно {month} в месяц.
Один проход: примерно {size} загрузки и {time}.
Обновлять всю площадку каждый день?\\n\\nЭто примерно {month} загрузки в месяц, и программа каждый день опрашивает Steam около {time}. Всё это время истории цен ждут, а Steam может замедлить ваше подключение на площадке. Рекомендуется раз в 7 дней.
Подсчёт …
Истории цен площадки
Сколько раньше стоил каждый предмет на торговой площадке Steam, в отдельном файле (market_history.db). Обновление продолжает загружать недостающее.
только вручную
один раз, затем дополнять ценами из списка площадки
каждый день
каждые {n} дн.
всё, что знает Steam
последние {n} дн.
Обновлять всю площадку автоматически
""",
    "uk": """
Історія цін усього ринку
Завантажує, скільки коштував кожен предмет на ринку Steam, відколи він існує, один за одним. Це триває тижні, але після кожного перезапуску йде далі з місця зупинки. Ваші предмети йдуть першими. Запити йдуть без вашого входу й чекають, поки завантажується інвентар або список ринку. Список ринку для цього потрібен.
Завантажувати історію цін усіх предметів
Завантажити всі історії цін
Видалити історії
Видалити всі історії цін ринку? Завантажити знову триватиме тижні. Історія вашого інвентаря залишиться.
{estimate}\\n\\nЦе працює у фоні, лише поки програма відкрита, і будь-коли можна призупинити. Почати зараз?
Предметів: {n}, приблизно {time} роботи, приблизно {size} на диску.
Це оцінка: список ринку ще не повний і завантажується першим.
Зараз: {name}
{done} з {total} історій ({percent} %), залишилося приблизно {left} · один запит на {pause} с
Готово продовжувати.
Усе завантажено. Нові ціни надходять з кожним оновленням списку ринку.
Складається список того, чого бракує …
Чекає, поки завантажиться ваш інвентар.
Чекає, поки завантажиться список ринку.
Чекає на список ринку: у ньому ще немає нічого, що підходить під ці налаштування.
Досягнуто межі розміру. Збільште її, щоб продовжити.
Замало місця на диску.
Збережено історій: {n}, {size}
лише мої предмети
Що йде першим:
Мої предмети раніше за все інше
Знову питати Steam про історію:
Скільки історії зберігати:
Лише предмети, у яких пропозицій не менше:
Лише предмети від цієї ціни (долари США):
Самостійно сповільнюватися після «забагато запитів»
Найбільший розмір цього файлу (ГБ):
Як часто оновлювати
Ваші предмети й увесь ринок мають власні інтервали. Оновлення ніколи не видаляє те, що вже є.
Мої предмети (вміст і ціни):
Увесь ринок:
Один прохід: приблизно {size} завантаження і {time}. З цим інтервалом виходить приблизно {month} на місяць.
Один прохід: приблизно {size} завантаження і {time}.
Оновлювати весь ринок щодня?\\n\\nЦе приблизно {month} завантаження на місяць, і програма щодня опитує Steam близько {time}. Увесь цей час історії цін чекають, а Steam може сповільнити ваше з’єднання на ринку. Рекомендовано раз на 7 днів.
Підрахунок …
Історії цін ринку
Скільки раніше коштував кожен предмет на ринку Steam, в окремому файлі (market_history.db). Оновлення далі завантажує те, чого бракує.
лише вручну
один раз, потім доповнювати цінами зі списку ринку
щодня
кожні {n} дн.
усе, що знає Steam
останні {n} дн.
Оновлювати весь ринок автоматично
""",
    "tr": """
Tüm pazarın fiyat geçmişi
Steam pazarındaki her eşyanın var olduğundan beri ne kadar tuttuğunu tek tek yükler. Bu haftalar sürer ama her yeniden başlatmada kaldığı yerden devam eder. Önce kendi eşyaların gelir. Oturumun olmadan sorar ve envanterin ya da pazar listesi yüklenirken bekler. Bunun için pazar listesi gerekir.
Tüm eşyaların fiyat geçmişini yükle
Tüm fiyat geçmişlerini yükle
Geçmişleri sil
Pazarın tüm fiyat geçmişleri silinsin mi? Yeniden yüklemek haftalar sürer. Kendi envanterinin geçmişi kalır.
{estimate}\\n\\nArka planda, yalnızca program açıkken çalışır ve istediğin zaman duraklatabilirsin. Şimdi başlasın mı?
{n} eşya, yaklaşık {time} çalışma süresi, diskte yaklaşık {size}.
Bu bir tahmin: pazar listesi henüz tamam değil ve önce o yüklenir.
Şu an: {name}
{total} geçmişten {done} tanesi (%{percent}), yaklaşık {left} kaldı · her {pause} saniyede bir soru
Devam etmeye hazır.
Tamamlandı. Pazar listesinin her güncellemesiyle yeni fiyatlar gelir.
Eksiklerin listesi hazırlanıyor …
Envanterinin yüklenmesi bitene kadar bekliyor.
Pazar listesinin yüklenmesi bitene kadar bekliyor.
Pazar listesi bekleniyor: içinde henüz bu ayarlara uyan bir şey yok.
Boyut sınırına ulaşıldı. Devam etmek için artır.
Diskte çok az yer var.
{n} geçmiş saklandı, {size}
yalnızca kendi eşyalarım
Önce ne gelsin:
Kendi eşyalarım her şeyden önce
Bir geçmiş Steam’e yeniden sorulsun:
Ne kadar geçmiş saklansın:
Yalnızca en az bu kadar teklifi olan eşyalar:
Yalnızca bu fiyattan başlayan eşyalar (ABD doları):
“Çok fazla istek” sonrasında kendiliğinden yavaşla
Bu dosya en fazla bu kadar büyüsün (GB):
Ne sıklıkla güncellensin
Kendi eşyalarının ve tüm pazarın ayrı aralıkları var. Güncelleme var olanı asla silmez.
Eşyalarım (içerik ve fiyatlar):
Tüm pazar:
Bir tur yaklaşık {size} indirme ve {time} demek. Bu aralıkla ayda yaklaşık {month} eder.
Bir tur yaklaşık {size} indirme ve {time} demek.
Tüm pazar her gün güncellensin mi?\\n\\nBu ayda yaklaşık {month} indirme demek ve program Steam’e her gün yaklaşık {time} boyunca soru sorar. Bu sürede fiyat geçmişleri beklemek zorunda kalır ve Steam pazarda bağlantını yavaşlatabilir. 7 günde bir önerilir.
Sayılıyor …
Pazarın fiyat geçmişleri
Steam pazarındaki her eşyanın eskiden ne kadar tuttuğu, ayrı bir dosyada (market_history.db). Yenilemek eksikleri yüklemeye devam eder.
yalnızca elle
bir kez, sonra pazar listesinin fiyatlarıyla sürdür
her gün
{n} günde bir
Steam’in bildiği her şey
son {n} gün
Tüm pazarı otomatik güncelle
""",
    "ja": """
マーケット全体の価格履歴
Steamマーケットのすべてのアイテムについて、登場してからの価格を1つずつ読み込みます。数週間かかりますが、再起動しても止まったところから続きます。自分のアイテムが最初です。ログイン情報は使わず、インベントリやマーケット一覧の読み込み中は待ちます。マーケット一覧が必要です。
すべてのアイテムの価格履歴を読み込む
すべての価格履歴を読み込む
履歴を削除
マーケットの価格履歴をすべて削除しますか？再読み込みには数週間かかります。自分のインベントリの履歴は残ります。
{estimate}\\n\\nプログラムを開いている間だけバックグラウンドで動き、いつでも一時停止できます。今すぐ始めますか？
{n}個のアイテム、稼働時間は約{time}、ディスク使用量は約{size}。
これは見積もりです。マーケット一覧がまだ完全ではないため、先に読み込みます。
現在: {name}
{total}件中{done}件（{percent} %）、残り約{left}・{pause}秒ごとに1回
続ける準備ができています。
完了しました。マーケット一覧を更新するたびに新しい価格が加わります。
足りないものの一覧を作成中 …
インベントリの読み込みが終わるのを待っています。
マーケット一覧の読み込みが終わるのを待っています。
マーケット一覧を待っています。この設定に合うものがまだありません。
サイズの上限に達しました。続けるには上限を上げてください。
ディスクの空きが足りません。
保存済みの履歴 {n}件、{size}
自分のアイテムだけ
最初に読み込むもの:
自分のアイテムを何よりも先に
履歴をSteamにもう一度問い合わせる:
保存する履歴の長さ:
出品数がこれ以上のアイテムだけ:
この価格以上のアイテムだけ（米ドル）:
「リクエストが多すぎます」の後は自動で遅くする
このファイルの最大サイズ（GB）:
更新の頻度
自分のアイテムとマーケット全体に、それぞれ間隔があります。更新しても既にあるものは消えません。
自分のアイテム（内容と価格）:
マーケット全体:
1回の巡回は約{size}のダウンロードと{time}です。この間隔では月に約{month}になります。
1回の巡回は約{size}のダウンロードと{time}です。
マーケット全体を毎日更新しますか？\\n\\n月に約{month}のダウンロードになり、毎日約{time}Steamに問い合わせます。その間、価格履歴は待つことになり、Steamがマーケットで接続を制限することがあります。7日ごとをおすすめします。
集計中 …
マーケットの価格履歴
Steamマーケットの各アイテムの過去の価格。専用のファイル（market_history.db）にあります。更新すると足りないものを続けて読み込みます。
手動のみ
1回だけ、その後はマーケット一覧の価格で継続
毎日
{n}日ごと
Steamにあるすべて
直近{n}日
マーケット全体を自動で更新
""",
    "zh-CN": """
整个市场的价格历史
逐个加载 Steam 市场上每件物品自出现以来的价格。这需要数周，但每次重启后都会从停下的地方继续。你自己的物品优先。查询不使用你的登录信息；在加载你的库存或市场列表时会等待。需要先有市场列表。
加载所有物品的价格历史
加载全部价格历史
删除历史
删除市场的全部价格历史吗？重新加载需要数周。你自己库存的历史会保留。
{estimate}\\n\\n它在后台运行，仅在程序打开时进行，你可以随时暂停。现在开始吗？
{n} 件物品，约需运行 {time}，约占磁盘 {size}。
这是估计值：市场列表尚不完整，会先加载它。
当前：{name}
{total} 份历史中的 {done} 份（{percent} %），约剩 {left} · 每 {pause} 秒一次查询
可以继续。
已全部加载。每次更新市场列表都会带来新的价格。
正在整理还缺少的内容 …
正在等待你的库存加载完成。
正在等待市场列表加载完成。
正在等待市场列表：其中还没有符合这些设置的物品。
已达到大小上限。提高上限即可继续。
磁盘空间太少。
已保存 {n} 份历史，{size}
仅我自己的物品
优先顺序：
我自己的物品优先于其他一切
再次向 Steam 查询历史：
保留多少历史：
仅限至少有这么多报价的物品：
仅限不低于此价格的物品（美元）：
出现“请求过多”后自动放慢
此文件的最大大小（GB）：
更新频率
你自己的物品和整个市场各有自己的间隔。更新绝不会删除已有内容。
我的物品（内容和价格）：
整个市场：
每轮约下载 {size}，用时 {time}。按此间隔每月约 {month}。
每轮约下载 {size}，用时 {time}。
每天更新整个市场吗？\\n\\n每月约下载 {month}，程序每天要向 Steam 查询约 {time}。在此期间价格历史必须等待，Steam 也可能在市场上限制你的连接。建议每 7 天一次。
正在统计 …
市场的价格历史
Steam 市场上每件物品过去的价格，保存在单独的文件中（market_history.db）。刷新会继续加载缺少的部分。
仅手动
一次，之后用市场列表的价格续写
每天
每 {n} 天
Steam 所知的全部
最近 {n} 天
自动更新整个市场
""",
    "zh-TW": """
整個市場的價格歷史
逐一載入 Steam 市場上每件物品自出現以來的價格。這需要數週，但每次重新啟動後都會從停下的地方繼續。你自己的物品優先。查詢不使用你的登入資訊；在載入你的物品庫或市場清單時會等待。需要先有市場清單。
載入所有物品的價格歷史
載入全部價格歷史
刪除歷史
要刪除市場的全部價格歷史嗎？重新載入需要數週。你自己物品庫的歷史會保留。
{estimate}\\n\\n它在背景執行，僅在程式開啟時進行，你可以隨時暫停。現在開始嗎？
{n} 件物品，約需執行 {time}，約占磁碟 {size}。
這是估計值：市場清單尚未完整，會先載入它。
目前：{name}
{total} 份歷史中的 {done} 份（{percent} %），約剩 {left} · 每 {pause} 秒一次查詢
可以繼續。
已全部載入。每次更新市場清單都會帶來新的價格。
正在整理還缺少的內容 …
正在等待你的物品庫載入完成。
正在等待市場清單載入完成。
正在等待市場清單：其中還沒有符合這些設定的物品。
已達到大小上限。提高上限即可繼續。
磁碟空間太少。
已儲存 {n} 份歷史，{size}
僅我自己的物品
優先順序：
我自己的物品優先於其他一切
再次向 Steam 查詢歷史：
保留多少歷史：
僅限至少有這麼多報價的物品：
僅限不低於此價格的物品（美元）：
出現「請求過多」後自動放慢
此檔案的最大大小（GB）：
更新頻率
你自己的物品和整個市場各有自己的間隔。更新絕不會刪除已有內容。
我的物品（內容和價格）：
整個市場：
每輪約下載 {size}，用時 {time}。按此間隔每月約 {month}。
每輪約下載 {size}，用時 {time}。
每天更新整個市場嗎？\\n\\n每月約下載 {month}，程式每天要向 Steam 查詢約 {time}。在此期間價格歷史必須等待，Steam 也可能在市場上限制你的連線。建議每 7 天一次。
正在統計 …
市場的價格歷史
Steam 市場上每件物品過去的價格，儲存在單獨的檔案中（market_history.db）。重新整理會繼續載入缺少的部分。
僅手動
一次，之後用市場清單的價格續寫
每天
每 {n} 天
Steam 所知的全部
最近 {n} 天
自動更新整個市場
""",
    "ko": """
전체 시장의 가격 기록
Steam 시장의 모든 아이템이 생긴 뒤로 얼마였는지 하나씩 불러옵니다. 몇 주가 걸리지만 다시 시작할 때마다 멈춘 곳에서 이어집니다. 내 아이템이 먼저입니다. 로그인 없이 묻고, 보관함이나 시장 목록을 불러오는 동안은 기다립니다. 시장 목록이 필요합니다.
모든 아이템의 가격 기록 불러오기
모든 가격 기록 불러오기
기록 삭제
시장의 가격 기록을 모두 삭제할까요? 다시 불러오려면 몇 주가 걸립니다. 내 보관함의 기록은 남습니다.
{estimate}\\n\\n프로그램이 열려 있는 동안에만 백그라운드에서 실행되며 언제든 일시 정지할 수 있습니다. 지금 시작할까요?
아이템 {n}개, 약 {time} 실행, 디스크 약 {size}.
이것은 추정치입니다. 시장 목록이 아직 완전하지 않아 먼저 불러옵니다.
현재: {name}
기록 {total}개 중 {done}개({percent} %), 약 {left} 남음 · {pause}초마다 질문 1번
계속할 준비가 되었습니다.
완료되었습니다. 시장 목록을 업데이트할 때마다 새 가격이 추가됩니다.
아직 없는 항목의 목록을 만드는 중 …
보관함을 다 불러올 때까지 기다리는 중입니다.
시장 목록을 다 불러올 때까지 기다리는 중입니다.
시장 목록을 기다리는 중입니다. 이 설정에 맞는 항목이 아직 없습니다.
크기 한도에 도달했습니다. 계속하려면 한도를 올리세요.
디스크 공간이 너무 적습니다.
기록 {n}개 보관됨, {size}
내 아이템만
먼저 불러올 것:
내 아이템을 무엇보다 먼저
Steam에 기록을 다시 묻기:
보관할 기록의 길이:
판매 등록이 이만큼 이상인 아이템만:
이 가격 이상인 아이템만(미국 달러):
“요청이 너무 많음” 이후 자동으로 느리게
이 파일의 최대 크기(GB):
업데이트 주기
내 아이템과 전체 시장에 각각 주기가 있습니다. 업데이트는 이미 있는 것을 절대 삭제하지 않습니다.
내 아이템(내용과 가격):
전체 시장:
한 번 도는 데 약 {size} 다운로드와 {time}이 듭니다. 이 주기라면 한 달에 약 {month}입니다.
한 번 도는 데 약 {size} 다운로드와 {time}이 듭니다.
전체 시장을 매일 업데이트할까요?\\n\\n한 달에 약 {month}를 다운로드하며 프로그램이 매일 약 {time} 동안 Steam에 묻습니다. 그동안 가격 기록은 기다려야 하고, Steam이 시장에서 연결을 늦출 수 있습니다. 7일마다를 권장합니다.
세는 중 …
시장의 가격 기록
Steam 시장의 모든 아이템이 예전에 얼마였는지, 별도 파일(market_history.db)에 보관합니다. 새로 고치면 없는 것을 이어서 불러옵니다.
직접 할 때만
한 번, 이후 시장 목록의 가격으로 이어 가기
매일
{n}일마다
Steam이 아는 모든 것
최근 {n}일
전체 시장을 자동으로 업데이트
""",
    "ar": """
سجل أسعار السوق بالكامل
يحمّل سعر كل عنصر في سوق Steam منذ ظهوره، واحدًا تلو الآخر. يستغرق ذلك أسابيع، لكنه يتابع بعد كل إعادة تشغيل من حيث توقف. عناصرك تأتي أولًا. يسأل دون تسجيل دخولك وينتظر أثناء تحميل مخزونك أو قائمة السوق. قائمة السوق ضرورية لذلك.
تحميل سجل أسعار جميع العناصر
تحميل كل سجلات الأسعار
حذف السجلات
هل تريد حذف كل سجلات أسعار السوق؟ إعادة تحميلها تستغرق أسابيع. يبقى سجل مخزونك أنت.
{estimate}\\n\\nيعمل ذلك في الخلفية فقط أثناء فتح البرنامج، ويمكنك إيقافه مؤقتًا في أي وقت. هل تبدأ الآن؟
{n} عنصر، نحو {time} من التشغيل، ونحو {size} على القرص.
هذا تقدير: قائمة السوق لم تكتمل بعد وستُحمَّل أولًا.
الآن: {name}
{done} من {total} سجل ({percent} %)، يتبقى نحو {left} · سؤال واحد كل {pause} ث
جاهز للمتابعة.
اكتمل. تصل أسعار جديدة مع كل تحديث لقائمة السوق.
يجري إعداد قائمة ما ينقص …
ينتظر حتى يكتمل تحميل مخزونك.
ينتظر حتى يكتمل تحميل قائمة السوق.
ينتظر قائمة السوق: لا يوجد فيها بعد ما يناسب هذه الإعدادات.
تم بلوغ الحد الأقصى للحجم. ارفعه للمتابعة.
المساحة على القرص قليلة جدًا.
{n} سجل محفوظ، {size}
عناصري فقط
ما يأتي أولًا:
عناصري قبل كل شيء آخر
سؤال Steam عن السجل مرة أخرى:
مقدار السجل المحفوظ:
فقط العناصر التي لها هذا العدد من العروض على الأقل:
فقط العناصر بدءًا من هذا السعر (دولار أمريكي):
التباطؤ تلقائيًا بعد "طلبات كثيرة جدًا"
أقصى حجم لهذا الملف (غيغابايت):
عدد مرات التحديث
لعناصرك وللسوق بالكامل فترة خاصة بكل منهما. التحديث لا يحذف أبدًا ما هو موجود.
عناصري (المحتوى والأسعار):
السوق بالكامل:
الجولة الواحدة نحو {size} من التنزيل و{time}. بهذه الفترة يكون ذلك نحو {month} في الشهر.
الجولة الواحدة نحو {size} من التنزيل و{time}.
هل تريد تحديث السوق بالكامل كل يوم؟\\n\\nهذا نحو {month} من التنزيل في الشهر، ويسأل البرنامج Steam نحو {time} كل يوم. خلال ذلك تنتظر سجلات الأسعار، وقد يبطئ Steam اتصالك في السوق. يُنصح بكل 7 أيام.
يجري العد …
سجلات أسعار السوق
كم كان سعر كل عنصر في سوق Steam سابقًا، في ملف خاص (market_history.db). التحديث يتابع تحميل ما ينقص.
يدويًا فقط
مرة واحدة، ثم المتابعة بأسعار قائمة السوق
كل يوم
كل {n} يومًا
كل ما يعرفه Steam
آخر {n} يومًا
تحديث السوق بالكامل تلقائيًا
""",
    "hi": """
पूरे बाज़ार का कीमत इतिहास
Steam बाज़ार की हर वस्तु जब से मौजूद है तब से कितने की रही, यह एक-एक करके लोड करता है। इसमें हफ़्ते लगते हैं, लेकिन हर रीस्टार्ट के बाद वहीं से आगे चलता है जहाँ रुका था। आपकी अपनी वस्तुएँ पहले आती हैं। यह आपके लॉगिन के बिना पूछता है और आपकी इन्वेंटरी या बाज़ार की सूची लोड होने तक रुकता है। इसके लिए बाज़ार की सूची ज़रूरी है।
हर वस्तु का कीमत इतिहास लोड करें
सभी कीमत इतिहास लोड करें
इतिहास हटाएँ
बाज़ार के सभी कीमत इतिहास हटाएँ? फिर से लोड करने में हफ़्ते लगते हैं। आपकी अपनी इन्वेंटरी का इतिहास बना रहता है।
{estimate}\\n\\nयह बैकग्राउंड में चलता है, केवल जब तक प्रोग्राम खुला है, और आप इसे कभी भी रोक सकते हैं। अभी शुरू करें?
{n} वस्तुएँ, लगभग {time} चलने का समय, डिस्क पर लगभग {size}।
यह अनुमान है: बाज़ार की सूची अभी पूरी नहीं है और पहले लोड होगी।
अभी: {name}
{total} में से {done} इतिहास ({percent} %), लगभग {left} बाकी · हर {pause} सेकंड में एक सवाल
आगे बढ़ने के लिए तैयार।
पूरा हो गया। बाज़ार की सूची के हर अपडेट के साथ नई कीमतें आती हैं।
जो अभी नहीं है उसकी सूची बन रही है …
आपकी इन्वेंटरी लोड होने का इंतज़ार है।
बाज़ार की सूची लोड होने का इंतज़ार है।
बाज़ार की सूची का इंतज़ार है: उसमें अभी इन सेटिंग से मेल खाने वाला कुछ नहीं है।
आकार की सीमा पूरी हो गई। आगे बढ़ने के लिए इसे बढ़ाएँ।
डिस्क पर बहुत कम जगह है।
{n} इतिहास सहेजे गए, {size}
केवल मेरी अपनी वस्तुएँ
पहले क्या आए:
मेरी अपनी वस्तुएँ बाकी सब से पहले
Steam से इतिहास फिर से पूछें:
कितना इतिहास रखें:
केवल वे वस्तुएँ जिनके कम से कम इतने प्रस्ताव हों:
केवल इस कीमत से शुरू होने वाली वस्तुएँ (अमेरिकी डॉलर):
"बहुत ज़्यादा अनुरोध" के बाद अपने आप धीमा हो
यह फ़ाइल अधिकतम इतनी बड़ी हो सकती है (GB):
कितनी बार अपडेट करें
आपकी अपनी वस्तुओं और पूरे बाज़ार का अलग-अलग अंतराल है। अपडेट करने से मौजूद चीज़ें कभी नहीं हटतीं।
मेरी वस्तुएँ (सामग्री और कीमतें):
पूरा बाज़ार:
एक दौर लगभग {size} डाउनलोड और {time} का है। इस अंतराल पर महीने में लगभग {month} होता है।
एक दौर लगभग {size} डाउनलोड और {time} का है।
पूरा बाज़ार हर दिन अपडेट करें?\\n\\nयह महीने में लगभग {month} डाउनलोड है, और प्रोग्राम हर दिन लगभग {time} तक Steam से पूछता है। उतने समय कीमत इतिहास को रुकना पड़ता है, और Steam बाज़ार पर आपका कनेक्शन धीमा कर सकता है। हर 7 दिन की सलाह है।
गिनती हो रही है …
बाज़ार के कीमत इतिहास
Steam बाज़ार की हर वस्तु पहले कितने की थी, एक अलग फ़ाइल में (market_history.db)। रीफ़्रेश करने पर जो नहीं है वह लोड होता रहता है।
केवल हाथ से
एक बार, फिर बाज़ार की सूची की कीमतों से आगे बढ़ाएँ
हर दिन
हर {n} दिन
जो कुछ Steam जानता है
पिछले {n} दिन
पूरा बाज़ार अपने आप अपडेट करें
""",
}

INTERVALS = (3, 7, 14, 30, 60, 90, 180, 365)
KEPT_DAYS = (30, 90, 180, 365, 1825)


def _whole(block: str) -> dict[str, str]:
    texts = {k: v.replace("\\n", "\n") for k, v in zip(KEYS, block.strip().split("\n"), strict=True)}
    texts.update({f"upd_{n}": texts["upd_n"].format(n=n) for n in INTERVALS})
    texts.update({f"mh_keep_{n}": texts["mh_keep_n"].format(n=n) for n in KEPT_DAYS})
    return texts


TEXTS = {lang: _whole(block) for lang, block in _LINES.items()}
