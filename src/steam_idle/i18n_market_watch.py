"""Texts of the watch list with its price alarm (v4.9.9) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of ``KEYS``.
"""
from __future__ import annotations

KEYS = tuple("""
mw_title mw_hint inv_view_watch mw_empty_hint mw_on mw_minutes mw_source mw_source_lowest mw_source_median
mw_confirm mw_rearm mw_more mw_repeat_hours mw_min_sold mw_quiet mw_quiet_do mw_quiet_later mw_quiet_drop
mw_new_title mw_drop mw_rise mw_days mw_once mw_below mw_above mw_own mw_log_most
mw_days_0 mw_days_1 mw_days_n
mw_st_off mw_st_empty mw_st_idle mw_st_running mw_wait_line mw_wait_net mw_held mw_pace mw_pace_slow
mw_msg_many mw_msg_below mw_msg_above mw_msg_change mw_msg_more mw_msg_unnamed mw_msg_test
mw_no_rule mw_look mw_add_link mw_add mw_edit mw_remove mw_from_now mw_turn_on mw_turn_off mw_open_list
mw_link_hint mw_link_bad mw_test mw_now mw_added mw_full mw_remove_ask
mw_col_price mw_col_change mw_col_rule mw_col_checked mw_col_alarm mw_state_on mw_state_off mw_state_rang mw_past mw_clear mh_wait_watch
""".split())

_LINES = {
    "en": """
Price alarm
Watches items on the Steam market and tells you when a wish price is reached. It only tells you: it never buys or sells anything. Steam is asked without your login.
Watch list
Nothing here yet. Right-click an item in your inventory or on the whole market, or add one by its link.
Check the prices of the watch list (recommended)
Check every … minutes:
Which price counts:
the cheapest offer
what it sold for in the last 24 hours (median)
Only ring after this many checks in a row:
Ready to ring again once the price has gone back by … %:
Ring again if the price moves another … % (0 = no):
Remind me every … hours while it lasts (0 = no):
Only ring if at least this many were sold in 24 hours:
Quiet hours: no alarm during this time
Alarms from the quiet hours:
tell me afterwards
only add them to the past alarms
New items on the list
Tell me when it falls by … % (0 = no):
Tell me when it rises by … % (0 = no):
The change counts within:
Ring only once, then switch off
Tell me when it costs at most (0 = no):
Tell me when it costs at least (0 = no):
Own interval in minutes (0 = as in the settings):
How many past alarms to keep:
since it was added
24 hours
{n} days
The price alarm is off.
Nothing on the watch list is waiting for a price.
Items being watched: {n}. Next check at {when}.
Checking {name} ({done} of {total})
Waiting: Steam has asked another part of the app for a break.
Steam is not answering. Next try at {when}.
Alarms waiting for the end of the quiet hours: {n}
Checking everything (items: {n}) takes about {time}.
That is longer than the interval, so each item has to wait a little.
Price alarm (items: {n})
{name}: {price} (you wanted at most {limit})
{name}: {price} (you wanted at least {limit})
{name}: {price} ({percent}, was {limit})
… and {n} more
Items with a price alarm: {n}
This is what a price alarm looks like. Nothing was bought or sold.
no alarm set
Check now
Add by link
Put on the watch list
Change alarm
Take off the watch list
Count the change from now
Switch alarm on
Switch alarm off
Open the watch list
Address of a market page (steamcommunity.com/market/listings/…)
That is not the address of a page on the Steam market.
Test message
Now: {price}
New on the watch list: {n}
The watch list is full. It has room for {n} items.
Take these items off the watch list? ({n})
Price
Change
Alarm at
Checked
Alarm
watching
off
rang
Past alarms
Clear past alarms
Waiting until the price alarm has finished checking.
""",
    "de": """
Preisalarm
Beobachtet Gegenstände auf dem Steam-Markt und meldet sich, wenn ein Wunschpreis erreicht ist. Er meldet nur: Gekauft oder verkauft wird nie etwas. Gefragt wird ohne deine Anmeldung.
Merkliste
Noch nichts da. Klicke einen Gegenstand im Inventar oder im ganzen Markt mit rechts an oder füge ihn per Link hinzu.
Preise der Merkliste prüfen (empfohlen)
Prüfen alle … Minuten:
Welcher Preis zählt:
das günstigste Angebot
wofür er in den letzten 24 Stunden verkauft wurde (Median)
Erst nach so vielen Prüfungen hintereinander melden:
Wieder scharf, sobald der Preis um … % zurückgegangen ist:
Noch einmal melden, wenn sich der Preis um weitere … % bewegt (0 = nein):
Alle … Stunden erinnern, solange es so bleibt (0 = nein):
Nur melden, wenn in 24 Stunden mindestens so viele verkauft wurden:
Ruhezeit: In dieser Zeit kommt kein Alarm
Alarme aus der Ruhezeit:
danach melden
nur bei den bisherigen Alarmen eintragen
Neue Gegenstände auf der Liste
Melden, wenn er um … % fällt (0 = nein):
Melden, wenn er um … % steigt (0 = nein):
Die Änderung zählt innerhalb von:
Nur einmal melden, dann ausschalten
Melden, wenn er höchstens so viel kostet (0 = nein):
Melden, wenn er mindestens so viel kostet (0 = nein):
Eigener Abstand in Minuten (0 = wie in den Einstellungen):
So viele bisherige Alarme aufheben:
seit er auf der Liste ist
24 Stunden
{n} Tage
Der Preisalarm ist aus.
Auf der Merkliste wartet nichts auf einen Preis.
Beobachtete Gegenstände: {n}. Nächste Prüfung um {when}.
Prüfe {name} ({done} von {total})
Wartet: Steam möchte von einem anderen Teil des Programms eine Pause.
Steam antwortet nicht. Nächster Versuch um {when}.
Alarme, die auf das Ende der Ruhezeit warten: {n}
Einmal alles prüfen (Gegenstände: {n}) dauert etwa {time}.
Das ist länger als der Abstand, jeder Gegenstand wartet also etwas länger.
Preisalarm (Gegenstände: {n})
{name}: {price} (dein Wunsch: höchstens {limit})
{name}: {price} (dein Wunsch: mindestens {limit})
{name}: {price} ({percent}, vorher {limit})
… und {n} weitere
Gegenstände mit Preisalarm: {n}
So sieht ein Preisalarm aus. Es wurde nichts gekauft oder verkauft.
kein Alarm eingestellt
Jetzt prüfen
Per Link hinzufügen
Auf die Merkliste
Alarm ändern
Von der Merkliste nehmen
Änderung ab jetzt zählen
Alarm einschalten
Alarm ausschalten
Merkliste öffnen
Adresse einer Marktseite (steamcommunity.com/market/listings/…)
Das ist nicht die Adresse einer Seite auf dem Steam-Markt.
Testmeldung
Jetzt: {price}
Neu auf der Merkliste: {n}
Die Merkliste ist voll. Es passen {n} Gegenstände darauf.
Diese Gegenstände von der Merkliste nehmen? ({n})
Preis
Änderung
Alarm bei
Geprüft
Alarm
wird beobachtet
aus
gemeldet
Bisherige Alarme
Bisherige Alarme löschen
Wartet, bis der Preisalarm fertig geprüft hat.
""",
    "fr": """
Alerte de prix
Surveille des objets du marché Steam et te prévient quand un prix souhaité est atteint. Elle ne fait que prévenir : rien n’est jamais acheté ni vendu. Steam est interrogé sans ta connexion.
Liste de suivi
Encore rien ici. Fais un clic droit sur un objet de ton inventaire ou de tout le marché, ou ajoute-le par son lien.
Vérifier les prix de la liste de suivi (conseillé)
Vérifier toutes les … minutes :
Quel prix compte :
l’offre la moins chère
le prix de vente des dernières 24 heures (médiane)
Prévenir seulement après autant de vérifications de suite :
Prête à nouveau quand le prix est revenu de … % :
Prévenir encore si le prix bouge de … % de plus (0 = non) :
Rappeler toutes les … heures tant que cela dure (0 = non) :
Prévenir seulement si au moins autant ont été vendus en 24 heures :
Heures calmes : aucune alerte pendant ce temps
Alertes des heures calmes :
me prévenir après
les noter seulement dans les alertes passées
Nouveaux objets de la liste
Prévenir quand il baisse de … % (0 = non) :
Prévenir quand il monte de … % (0 = non) :
La variation compte sur :
Prévenir une seule fois, puis désactiver
Prévenir quand il coûte au plus (0 = non) :
Prévenir quand il coûte au moins (0 = non) :
Intervalle propre en minutes (0 = comme dans les réglages) :
Nombre d’alertes passées à garder :
depuis l’ajout
24 heures
{n} jours
L’alerte de prix est désactivée.
Rien sur la liste de suivi n’attend un prix.
Objets surveillés : {n}. Prochaine vérification à {when}.
Vérification de {name} ({done} sur {total})
En attente : Steam a demandé une pause à une autre partie du programme.
Steam ne répond pas. Prochain essai à {when}.
Alertes qui attendent la fin des heures calmes : {n}
Tout vérifier (objets : {n}) prend environ {time}.
C’est plus long que l’intervalle, chaque objet attend donc un peu.
Alerte de prix (objets : {n})
{name} : {price} (tu voulais au plus {limit})
{name} : {price} (tu voulais au moins {limit})
{name} : {price} ({percent}, avant {limit})
… et {n} de plus
Objets avec une alerte de prix : {n}
Voilà à quoi ressemble une alerte de prix. Rien n’a été acheté ni vendu.
aucune alerte réglée
Vérifier maintenant
Ajouter par lien
Mettre sur la liste de suivi
Modifier l’alerte
Retirer de la liste de suivi
Compter la variation à partir de maintenant
Activer l’alerte
Désactiver l’alerte
Ouvrir la liste de suivi
Adresse d’une page du marché (steamcommunity.com/market/listings/…)
Ce n’est pas l’adresse d’une page du marché Steam.
Message d’essai
Maintenant : {price}
Nouveaux sur la liste de suivi : {n}
La liste de suivi est pleine. Elle peut contenir {n} objets.
Retirer ces objets de la liste de suivi ? ({n})
Prix
Variation
Alerte à
Vérifié
Alerte
surveillé
désactivé
signalé
Alertes passées
Effacer les alertes passées
Attend que l’alerte de prix ait fini de vérifier.
""",
    "es": """
Alarma de precio
Vigila artículos del mercado de Steam y te avisa cuando se alcanza un precio deseado. Solo avisa: nunca compra ni vende nada. Se pregunta a Steam sin tu sesión.
Lista de seguimiento
Aún no hay nada. Haz clic derecho en un artículo de tu inventario o de todo el mercado, o añádelo con su enlace.
Comprobar los precios de la lista de seguimiento (recomendado)
Comprobar cada … minutos:
Qué precio cuenta:
la oferta más barata
por cuánto se vendió en las últimas 24 horas (mediana)
Avisar solo tras tantas comprobaciones seguidas:
Lista de nuevo cuando el precio haya vuelto un … %:
Avisar otra vez si el precio se mueve otro … % (0 = no):
Recordar cada … horas mientras dure (0 = no):
Avisar solo si se vendieron al menos tantos en 24 horas:
Horas de silencio: sin alarmas en ese tiempo
Alarmas de las horas de silencio:
avisarme después
solo anotarlas en las alarmas anteriores
Artículos nuevos de la lista
Avisar cuando baje un … % (0 = no):
Avisar cuando suba un … % (0 = no):
El cambio cuenta dentro de:
Avisar una sola vez y luego desactivar
Avisar cuando cueste como máximo (0 = no):
Avisar cuando cueste como mínimo (0 = no):
Intervalo propio en minutos (0 = como en los ajustes):
Cuántas alarmas anteriores guardar:
desde que se añadió
24 horas
{n} días
La alarma de precio está desactivada.
Nada en la lista de seguimiento espera un precio.
Artículos vigilados: {n}. Próxima comprobación a las {when}.
Comprobando {name} ({done} de {total})
Esperando: Steam ha pedido una pausa a otra parte del programa.
Steam no responde. Próximo intento a las {when}.
Alarmas que esperan al final de las horas de silencio: {n}
Comprobarlo todo (artículos: {n}) tarda unos {time}.
Es más que el intervalo, así que cada artículo espera un poco.
Alarma de precio (artículos: {n})
{name}: {price} (querías como máximo {limit})
{name}: {price} (querías como mínimo {limit})
{name}: {price} ({percent}, antes {limit})
… y {n} más
Artículos con alarma de precio: {n}
Así se ve una alarma de precio. No se ha comprado ni vendido nada.
sin alarma
Comprobar ahora
Añadir con enlace
Poner en la lista de seguimiento
Cambiar alarma
Quitar de la lista de seguimiento
Contar el cambio desde ahora
Activar alarma
Desactivar alarma
Abrir la lista de seguimiento
Dirección de una página del mercado (steamcommunity.com/market/listings/…)
Esa no es la dirección de una página del mercado de Steam.
Mensaje de prueba
Ahora: {price}
Nuevos en la lista de seguimiento: {n}
La lista de seguimiento está llena. Caben {n} artículos.
¿Quitar estos artículos de la lista de seguimiento? ({n})
Precio
Cambio
Alarma en
Comprobado
Alarma
vigilando
desactivada
avisado
Alarmas anteriores
Borrar alarmas anteriores
Esperando a que la alarma de precio termine de comprobar.
""",
    "it": """
Avviso di prezzo
Tiene d’occhio gli oggetti del mercato di Steam e ti avvisa quando si raggiunge un prezzo desiderato. Avvisa soltanto: non compra e non vende mai nulla. Steam viene interrogato senza il tuo accesso.
Lista osservati
Ancora niente. Fai clic destro su un oggetto del tuo inventario o di tutto il mercato, oppure aggiungilo con il suo link.
Controlla i prezzi della lista osservati (consigliato)
Controlla ogni … minuti:
Quale prezzo conta:
l’offerta più economica
a quanto è stato venduto nelle ultime 24 ore (mediana)
Avvisa solo dopo così tanti controlli di fila:
Di nuovo pronto quando il prezzo è tornato indietro del … %:
Avvisa ancora se il prezzo si muove di un altro … % (0 = no):
Ricorda ogni … ore finché dura (0 = no):
Avvisa solo se in 24 ore ne sono stati venduti almeno:
Ore di silenzio: nessun avviso in questo periodo
Avvisi delle ore di silenzio:
avvisami dopo
annotali solo tra gli avvisi passati
Nuovi oggetti della lista
Avvisa quando scende del … % (0 = no):
Avvisa quando sale del … % (0 = no):
La variazione conta entro:
Avvisa una volta sola, poi disattiva
Avvisa quando costa al massimo (0 = no):
Avvisa quando costa almeno (0 = no):
Intervallo proprio in minuti (0 = come nelle impostazioni):
Quanti avvisi passati conservare:
da quando è in lista
24 ore
{n} giorni
L’avviso di prezzo è disattivato.
Niente nella lista osservati aspetta un prezzo.
Oggetti osservati: {n}. Prossimo controllo alle {when}.
Controllo {name} ({done} di {total})
In attesa: Steam ha chiesto una pausa a un’altra parte del programma.
Steam non risponde. Prossimo tentativo alle {when}.
Avvisi che aspettano la fine delle ore di silenzio: {n}
Controllare tutto (oggetti: {n}) richiede circa {time}.
È più lungo dell’intervallo, quindi ogni oggetto aspetta un po’.
Avviso di prezzo (oggetti: {n})
{name}: {price} (volevi al massimo {limit})
{name}: {price} (volevi almeno {limit})
{name}: {price} ({percent}, prima {limit})
… e altri {n}
Oggetti con avviso di prezzo: {n}
Un avviso di prezzo ha questo aspetto. Non è stato comprato né venduto nulla.
nessun avviso impostato
Controlla ora
Aggiungi con link
Metti nella lista osservati
Modifica avviso
Togli dalla lista osservati
Conta la variazione da adesso
Attiva avviso
Disattiva avviso
Apri la lista osservati
Indirizzo di una pagina del mercato (steamcommunity.com/market/listings/…)
Non è l’indirizzo di una pagina del mercato di Steam.
Messaggio di prova
Adesso: {price}
Nuovi nella lista osservati: {n}
La lista osservati è piena. Può contenere {n} oggetti.
Togliere questi oggetti dalla lista osservati? ({n})
Prezzo
Variazione
Avviso a
Controllato
Avviso
osservato
disattivato
avvisato
Avvisi passati
Cancella avvisi passati
In attesa che l’avviso di prezzo finisca il controllo.
""",
    "pt-BR": """
Alarme de preço
Observa itens do mercado da Steam e avisa quando um preço desejado é atingido. Ele só avisa: nunca compra nem vende nada. A Steam é consultada sem o seu login.
Lista de observação
Ainda não há nada aqui. Clique com o botão direito em um item do seu inventário ou de todo o mercado, ou adicione pelo link.
Verificar os preços da lista de observação (recomendado)
Verificar a cada … minutos:
Qual preço conta:
a oferta mais barata
por quanto foi vendido nas últimas 24 horas (mediana)
Avisar só depois de tantas verificações seguidas:
Pronto de novo quando o preço tiver voltado … %:
Avisar de novo se o preço mudar mais … % (0 = não):
Lembrar a cada … horas enquanto durar (0 = não):
Avisar só se pelo menos tantos foram vendidos em 24 horas:
Horas de silêncio: nenhum alarme nesse período
Alarmes das horas de silêncio:
avisar depois
só anotar nos alarmes anteriores
Novos itens da lista
Avisar quando cair … % (0 = não):
Avisar quando subir … % (0 = não):
A mudança conta dentro de:
Avisar só uma vez e depois desligar
Avisar quando custar no máximo (0 = não):
Avisar quando custar no mínimo (0 = não):
Intervalo próprio em minutos (0 = como nas configurações):
Quantos alarmes anteriores guardar:
desde que entrou na lista
24 horas
{n} dias
O alarme de preço está desligado.
Nada na lista de observação espera um preço.
Itens observados: {n}. Próxima verificação às {when}.
Verificando {name} ({done} de {total})
Esperando: a Steam pediu uma pausa a outra parte do programa.
A Steam não responde. Próxima tentativa às {when}.
Alarmes que esperam o fim das horas de silêncio: {n}
Verificar tudo (itens: {n}) leva cerca de {time}.
Isso é mais que o intervalo, então cada item espera um pouco.
Alarme de preço (itens: {n})
{name}: {price} (você queria no máximo {limit})
{name}: {price} (você queria no mínimo {limit})
{name}: {price} ({percent}, antes {limit})
… e mais {n}
Itens com alarme de preço: {n}
É assim que um alarme de preço aparece. Nada foi comprado nem vendido.
nenhum alarme definido
Verificar agora
Adicionar por link
Colocar na lista de observação
Alterar alarme
Tirar da lista de observação
Contar a mudança a partir de agora
Ligar alarme
Desligar alarme
Abrir a lista de observação
Endereço de uma página do mercado (steamcommunity.com/market/listings/…)
Esse não é o endereço de uma página do mercado da Steam.
Mensagem de teste
Agora: {price}
Novos na lista de observação: {n}
A lista de observação está cheia. Cabem {n} itens.
Tirar estes itens da lista de observação? ({n})
Preço
Mudança
Alarme em
Verificado
Alarme
observando
desligado
avisado
Alarmes anteriores
Apagar alarmes anteriores
Esperando o alarme de preço terminar de verificar.
""",
    "nl": """
Prijsalarm
Houdt voorwerpen op de Steam-markt in de gaten en meldt het als een gewenste prijs is bereikt. Het meldt alleen: er wordt nooit iets gekocht of verkocht. Steam wordt gevraagd zonder je aanmelding.
Volglijst
Nog niets hier. Klik met rechts op een voorwerp in je inventaris of op de hele markt, of voeg het toe met de link.
Prijzen van de volglijst controleren (aanbevolen)
Controleren elke … minuten:
Welke prijs telt:
het goedkoopste aanbod
waarvoor het in de laatste 24 uur is verkocht (mediaan)
Pas melden na zoveel controles achter elkaar:
Weer klaar zodra de prijs … % is teruggegaan:
Opnieuw melden als de prijs nog eens … % verandert (0 = nee):
Elke … uur herinneren zolang het duurt (0 = nee):
Alleen melden als er in 24 uur minstens zoveel zijn verkocht:
Stille uren: in deze tijd geen alarm
Alarmen uit de stille uren:
daarna melden
alleen bij de eerdere alarmen zetten
Nieuwe voorwerpen op de lijst
Melden als het … % daalt (0 = nee):
Melden als het … % stijgt (0 = nee):
De verandering telt binnen:
Maar één keer melden, dan uitschakelen
Melden als het hoogstens zoveel kost (0 = nee):
Melden als het minstens zoveel kost (0 = nee):
Eigen interval in minuten (0 = zoals in de instellingen):
Zoveel eerdere alarmen bewaren:
sinds het op de lijst staat
24 uur
{n} dagen
Het prijsalarm staat uit.
Niets op de volglijst wacht op een prijs.
Gevolgde voorwerpen: {n}. Volgende controle om {when}.
{name} controleren ({done} van {total})
Wacht: Steam vroeg een ander deel van het programma om een pauze.
Steam antwoordt niet. Volgende poging om {when}.
Alarmen die op het einde van de stille uren wachten: {n}
Alles controleren (voorwerpen: {n}) duurt ongeveer {time}.
Dat is langer dan het interval, dus elk voorwerp wacht iets langer.
Prijsalarm (voorwerpen: {n})
{name}: {price} (je wilde hoogstens {limit})
{name}: {price} (je wilde minstens {limit})
{name}: {price} ({percent}, was {limit})
… en nog {n}
Voorwerpen met prijsalarm: {n}
Zo ziet een prijsalarm eruit. Er is niets gekocht of verkocht.
geen alarm ingesteld
Nu controleren
Toevoegen met link
Op de volglijst zetten
Alarm wijzigen
Van de volglijst halen
Verandering vanaf nu tellen
Alarm inschakelen
Alarm uitschakelen
Volglijst openen
Adres van een marktpagina (steamcommunity.com/market/listings/…)
Dat is niet het adres van een pagina op de Steam-markt.
Testmelding
Nu: {price}
Nieuw op de volglijst: {n}
De volglijst is vol. Er passen {n} voorwerpen op.
Deze voorwerpen van de volglijst halen? ({n})
Prijs
Verandering
Alarm bij
Gecontroleerd
Alarm
wordt gevolgd
uit
gemeld
Eerdere alarmen
Eerdere alarmen wissen
Wacht tot het prijsalarm klaar is met controleren.
""",
    "pl": """
Alarm cenowy
Obserwuje przedmioty na rynku Steam i daje znać, gdy osiągną wymarzoną cenę. Tylko informuje: nigdy niczego nie kupuje ani nie sprzedaje. Pyta Steam bez twojego logowania.
Obserwowane
Jeszcze nic tu nie ma. Kliknij prawym przyciskiem przedmiot w ekwipunku lub na całym rynku albo dodaj go linkiem.
Sprawdzaj ceny obserwowanych przedmiotów (zalecane)
Sprawdzaj co … minut:
Która cena się liczy:
najtańsza oferta
za ile sprzedawano w ostatnich 24 godzinach (mediana)
Informuj dopiero po tylu sprawdzeniach z rzędu:
Gotowy ponownie, gdy cena cofnie się o … %:
Informuj znowu, gdy cena zmieni się o kolejne … % (0 = nie):
Przypominaj co … godzin, dopóki to trwa (0 = nie):
Informuj tylko, gdy w 24 godziny sprzedano co najmniej tyle sztuk:
Cisza: w tym czasie bez alarmów
Alarmy z czasu ciszy:
powiadom mnie później
tylko zapisz wśród wcześniejszych alarmów
Nowe przedmioty na liście
Informuj, gdy spadnie o … % (0 = nie):
Informuj, gdy wzrośnie o … % (0 = nie):
Zmiana liczy się w ciągu:
Informuj tylko raz, potem wyłącz
Informuj, gdy kosztuje najwyżej (0 = nie):
Informuj, gdy kosztuje co najmniej (0 = nie):
Własny odstęp w minutach (0 = jak w ustawieniach):
Ile wcześniejszych alarmów zachować:
od dodania do listy
24 godziny
{n} dni
Alarm cenowy jest wyłączony.
Nic na liście nie czeka na cenę.
Obserwowane przedmioty: {n}. Następne sprawdzenie o {when}.
Sprawdzam {name} ({done} z {total})
Czeka: Steam poprosił inną część programu o przerwę.
Steam nie odpowiada. Następna próba o {when}.
Alarmy czekające na koniec ciszy: {n}
Sprawdzenie wszystkiego (przedmioty: {n}) trwa około {time}.
To dłużej niż odstęp, więc każdy przedmiot trochę poczeka.
Alarm cenowy (przedmioty: {n})
{name}: {price} (chcesz najwyżej {limit})
{name}: {price} (chcesz co najmniej {limit})
{name}: {price} ({percent}, wcześniej {limit})
… i jeszcze {n}
Przedmioty z alarmem cenowym: {n}
Tak wygląda alarm cenowy. Niczego nie kupiono ani nie sprzedano.
brak alarmu
Sprawdź teraz
Dodaj linkiem
Dodaj do obserwowanych
Zmień alarm
Usuń z obserwowanych
Licz zmianę od teraz
Włącz alarm
Wyłącz alarm
Otwórz obserwowane
Adres strony rynku (steamcommunity.com/market/listings/…)
To nie jest adres strony na rynku Steam.
Wiadomość próbna
Teraz: {price}
Nowe wśród obserwowanych: {n}
Lista jest pełna. Mieści przedmiotów: {n}.
Usunąć te przedmioty z obserwowanych? ({n})
Cena
Zmiana
Alarm przy
Sprawdzono
Alarm
obserwowany
wyłączony
zgłoszono
Wcześniejsze alarmy
Wyczyść wcześniejsze alarmy
Czeka, aż alarm cenowy skończy sprawdzanie.
""",
    "ru": """
Ценовой сигнал
Следит за предметами на торговой площадке Steam и сообщает, когда достигнута желаемая цена. Только сообщает: ничего никогда не покупает и не продаёт. Запросы идут без вашего входа.
Список наблюдения
Здесь пока пусто. Щёлкните предмет в инвентаре или на всей площадке правой кнопкой либо добавьте его по ссылке.
Проверять цены в списке наблюдения (рекомендуется)
Проверять каждые … минут:
Какая цена считается:
самое дешёвое предложение
за сколько продавали последние 24 часа (медиана)
Сообщать только после стольких проверок подряд:
Снова готов, когда цена вернётся на … %:
Сообщить ещё раз, если цена сдвинется ещё на … % (0 = нет):
Напоминать каждые … часов, пока это длится (0 = нет):
Сообщать, только если за 24 часа продано не меньше:
Тихие часы: в это время без сигналов
Сигналы из тихих часов:
сообщить потом
только записать к прошлым сигналам
Новые предметы в списке
Сообщить, когда упадёт на … % (0 = нет):
Сообщить, когда вырастет на … % (0 = нет):
Изменение считается за:
Сообщить один раз и выключить
Сообщить, когда стоит не больше (0 = нет):
Сообщить, когда стоит не меньше (0 = нет):
Свой интервал в минутах (0 = как в настройках):
Сколько прошлых сигналов хранить:
время с добавления
24 часа
{n} дн.
Ценовой сигнал выключен.
В списке наблюдения ничего не ждёт цены.
Предметов под наблюдением: {n}. Следующая проверка в {when}.
Проверяю {name} ({done} из {total})
Ожидание: Steam попросил другую часть программы сделать паузу.
Steam не отвечает. Следующая попытка в {when}.
Сигналов ждут конца тихих часов: {n}
Проверка всего списка (предметов: {n}) занимает примерно {time}.
Это дольше интервала, поэтому каждый предмет немного подождёт.
Ценовой сигнал (предметов: {n})
{name}: {price} (вы хотели не больше {limit})
{name}: {price} (вы хотели не меньше {limit})
{name}: {price} ({percent}, было {limit})
… и ещё {n}
Предметов с ценовым сигналом: {n}
Так выглядит ценовой сигнал. Ничего не куплено и не продано.
сигнал не задан
Проверить сейчас
Добавить по ссылке
Добавить в список наблюдения
Изменить сигнал
Убрать из списка наблюдения
Считать изменение с этого момента
Включить сигнал
Выключить сигнал
Открыть список наблюдения
Адрес страницы площадки (steamcommunity.com/market/listings/…)
Это не адрес страницы торговой площадки Steam.
Пробное сообщение
Сейчас: {price}
Новых в списке наблюдения: {n}
Список наблюдения полон. В нём помещается предметов: {n}.
Убрать эти предметы из списка наблюдения? ({n})
Цена
Изменение
Сигнал при
Проверено
Сигнал
под наблюдением
выключен
сообщено
Прошлые сигналы
Очистить прошлые сигналы
Ожидание: ценовой сигнал заканчивает проверку.
""",
    "uk": """
Ціновий сигнал
Стежить за предметами на ринку Steam і повідомляє, коли досягнуто бажаної ціни. Лише повідомляє: нічого ніколи не купує і не продає. Запити йдуть без вашого входу.
Список спостереження
Тут поки порожньо. Клацніть предмет в інвентарі або на всьому ринку правою кнопкою чи додайте його за посиланням.
Перевіряти ціни у списку спостереження (рекомендовано)
Перевіряти кожні … хвилин:
Яка ціна рахується:
найдешевша пропозиція
за скільки продавали останні 24 години (медіана)
Повідомляти лише після стількох перевірок поспіль:
Знову готовий, коли ціна повернеться на … %:
Повідомити ще раз, якщо ціна зміниться ще на … % (0 = ні):
Нагадувати кожні … годин, поки це триває (0 = ні):
Повідомляти, лише якщо за 24 години продано щонайменше:
Тихі години: у цей час без сигналів
Сигнали з тихих годин:
повідомити потім
лише записати до минулих сигналів
Нові предмети у списку
Повідомити, коли впаде на … % (0 = ні):
Повідомити, коли зросте на … % (0 = ні):
Зміна рахується за:
Повідомити один раз і вимкнути
Повідомити, коли коштує не більше (0 = ні):
Повідомити, коли коштує не менше (0 = ні):
Власний інтервал у хвилинах (0 = як у налаштуваннях):
Скільки минулих сигналів зберігати:
час від додавання
24 години
{n} дн.
Ціновий сигнал вимкнено.
У списку спостереження ніщо не чекає на ціну.
Предметів під наглядом: {n}. Наступна перевірка о {when}.
Перевіряю {name} ({done} з {total})
Очікування: Steam попросив іншу частину програми зробити паузу.
Steam не відповідає. Наступна спроба о {when}.
Сигналів чекають кінця тихих годин: {n}
Перевірка всього списку (предметів: {n}) триває приблизно {time}.
Це довше за інтервал, тож кожен предмет трохи почекає.
Ціновий сигнал (предметів: {n})
{name}: {price} (ви хотіли не більше {limit})
{name}: {price} (ви хотіли не менше {limit})
{name}: {price} ({percent}, було {limit})
… і ще {n}
Предметів із ціновим сигналом: {n}
Такий вигляд має ціновий сигнал. Нічого не куплено і не продано.
сигнал не задано
Перевірити зараз
Додати за посиланням
Додати до списку спостереження
Змінити сигнал
Прибрати зі списку спостереження
Рахувати зміну відтепер
Увімкнути сигнал
Вимкнути сигнал
Відкрити список спостереження
Адреса сторінки ринку (steamcommunity.com/market/listings/…)
Це не адреса сторінки ринку Steam.
Пробне повідомлення
Зараз: {price}
Нових у списку спостереження: {n}
Список спостереження повний. У ньому вміщується предметів: {n}.
Прибрати ці предмети зі списку спостереження? ({n})
Ціна
Зміна
Сигнал при
Перевірено
Сигнал
під наглядом
вимкнено
повідомлено
Минулі сигнали
Очистити минулі сигнали
Очікування: ціновий сигнал завершує перевірку.
""",
    "tr": """
Fiyat alarmı
Steam pazarındaki eşyaları izler ve istediğin fiyata ulaşılınca haber verir. Yalnızca haber verir: hiçbir şey satın almaz ya da satmaz. Steam'e senin girişin olmadan sorulur.
İzleme listesi
Burada henüz bir şey yok. Envanterindeki ya da tüm pazardaki bir eşyaya sağ tıkla veya bağlantısıyla ekle.
İzleme listesindeki fiyatları denetle (önerilir)
Şu kadar dakikada bir denetle:
Hangi fiyat geçerli:
en ucuz teklif
son 24 saatte satıldığı fiyat (medyan)
Yalnızca art arda bu kadar denetimden sonra haber ver:
Fiyat bu kadar % geri dönünce yeniden hazır:
Fiyat bir bu kadar % daha değişirse yeniden haber ver (0 = hayır):
Sürdükçe şu kadar saatte bir hatırlat (0 = hayır):
Yalnızca 24 saatte en az bu kadar satıldıysa haber ver:
Sessiz saatler: bu sürede alarm yok
Sessiz saatlerdeki alarmlar:
sonra haber ver
yalnızca geçmiş alarmlara yaz
Listedeki yeni eşyalar
Bu kadar % düşünce haber ver (0 = hayır):
Bu kadar % yükselince haber ver (0 = hayır):
Değişim şu süre içinde sayılır:
Yalnızca bir kez haber ver, sonra kapat
En fazla bu fiyata düşünce haber ver (0 = hayır):
En az bu fiyata çıkınca haber ver (0 = hayır):
Dakika olarak kendi aralığı (0 = ayarlardaki gibi):
Saklanacak geçmiş alarm sayısı:
eklendiğinden beri
24 saat
{n} gün
Fiyat alarmı kapalı.
İzleme listesinde fiyat bekleyen bir şey yok.
İzlenen eşya: {n}. Sonraki denetim saat {when}.
{name} denetleniyor ({done} / {total})
Bekliyor: Steam, programın başka bir bölümünden mola istedi.
Steam yanıt vermiyor. Sonraki deneme saat {when}.
Sessiz saatlerin bitmesini bekleyen alarm: {n}
Hepsini denetlemek (eşya: {n}) yaklaşık {time} sürüyor.
Bu, aralıktan uzun; bu yüzden her eşya biraz bekler.
Fiyat alarmı (eşya: {n})
{name}: {price} (istediğin en fazla {limit})
{name}: {price} (istediğin en az {limit})
{name}: {price} ({percent}, önce {limit})
… ve {n} tane daha
Fiyat alarmı veren eşya: {n}
Fiyat alarmı böyle görünür. Hiçbir şey alınmadı ya da satılmadı.
alarm ayarlanmadı
Şimdi denetle
Bağlantıyla ekle
İzleme listesine ekle
Alarmı değiştir
İzleme listesinden çıkar
Değişimi şimdiden itibaren say
Alarmı aç
Alarmı kapat
İzleme listesini aç
Bir pazar sayfasının adresi (steamcommunity.com/market/listings/…)
Bu, Steam pazarındaki bir sayfanın adresi değil.
Deneme mesajı
Şimdi: {price}
İzleme listesine yeni eklenen: {n}
İzleme listesi dolu. {n} eşya sığar.
Bu eşyalar izleme listesinden çıkarılsın mı? ({n})
Fiyat
Değişim
Alarm sınırı
Denetlendi
Alarm
izleniyor
kapalı
haber verildi
Geçmiş alarmlar
Geçmiş alarmları sil
Fiyat alarmının denetimi bitirmesi bekleniyor.
""",
    "ja": """
価格アラーム
Steam マーケットのアイテムを見守り、希望の価格になったら知らせます。知らせるだけで、購入も販売も決して行いません。Steam にはログインなしで問い合わせます。
ウォッチリスト
まだ何もありません。インベントリまたはマーケット全体のアイテムを右クリックするか、リンクで追加してください。
ウォッチリストの価格を確認する（推奨）
確認する間隔（分）：
対象の価格：
最も安い出品
過去 24 時間の販売価格（中央値）
連続で何回確認できたら知らせるか：
価格が何 % 戻ったら再び知らせるか：
価格がさらに何 % 動いたらもう一度知らせるか（0 = なし）：
続いている間、何時間ごとに知らせるか（0 = なし）：
24 時間にこの数以上売れた場合だけ知らせる：
おやすみ時間：この間はアラームを出さない
おやすみ時間中のアラーム：
あとで知らせる
過去のアラームに記録するだけ
リストに新しく入れるアイテム
何 % 下がったら知らせるか（0 = なし）：
何 % 上がったら知らせるか（0 = なし）：
変動を数える期間：
一度だけ知らせてオフにする
この価格以下になったら知らせる（0 = なし）：
この価格以上になったら知らせる（0 = なし）：
個別の間隔（分、0 = 設定と同じ）：
残しておく過去のアラームの数：
追加してから
24 時間
{n} 日
価格アラームはオフです。
ウォッチリストに価格を待っているアイテムはありません。
見守り中のアイテム：{n}。次の確認は {when}。
{name} を確認中（{done} / {total}）
待機中：Steam がアプリの別の部分に休憩を求めています。
Steam が応答しません。次の試行は {when}。
おやすみ時間の終了を待つアラーム：{n}
すべての確認（アイテム：{n}）には約 {time} かかります。
設定した間隔より長いため、各アイテムは少し待ちます。
価格アラーム（アイテム：{n}）
{name}：{price}（希望：{limit} 以下）
{name}：{price}（希望：{limit} 以上）
{name}：{price}（{percent}、以前は {limit}）
… ほか {n} 件
価格アラームのあるアイテム：{n}
価格アラームはこのように表示されます。何も購入・販売していません。
アラームなし
今すぐ確認
リンクで追加
ウォッチリストに追加
アラームを変更
ウォッチリストから外す
今から変動を数え直す
アラームをオンにする
アラームをオフにする
ウォッチリストを開く
マーケットのページのアドレス（steamcommunity.com/market/listings/…）
Steam マーケットのページのアドレスではありません。
テストメッセージ
現在：{price}
ウォッチリストに追加：{n}
ウォッチリストがいっぱいです。入るのは {n} 個までです。
これらのアイテムをウォッチリストから外しますか？（{n}）
価格
変動
アラーム条件
確認
アラーム
見守り中
オフ
通知済み
過去のアラーム
過去のアラームを消去
価格アラームの確認が終わるのを待っています。
""",
    "zh-CN": """
价格提醒
关注 Steam 市场上的物品，并在达到您想要的价格时通知您。它只负责通知：绝不会买入或卖出任何东西。询问 Steam 时不使用您的登录。
关注列表
这里还没有内容。在库存或整个市场中右键单击物品，或通过链接添加。
检查关注列表的价格（推荐）
检查间隔（分钟）：
以哪个价格为准：
最便宜的报价
最近 24 小时的成交价（中位数）
连续检查到多少次才提醒：
价格回调多少 % 后重新待命：
价格再变动多少 % 时再次提醒（0 = 否）：
持续期间每隔几小时提醒一次（0 = 否）：
仅当 24 小时内至少售出这么多件时提醒：
安静时段：此期间不提醒
安静时段内的提醒：
之后通知我
只记入以往提醒
列表中的新物品
下跌多少 % 时通知（0 = 否）：
上涨多少 % 时通知（0 = 否）：
变动的计算范围：
只提醒一次，然后关闭
价格不高于此值时通知（0 = 否）：
价格不低于此值时通知（0 = 否）：
单独的间隔（分钟，0 = 与设置相同）：
保留多少条以往提醒：
自加入列表起
24 小时
{n} 天
价格提醒已关闭。
关注列表中没有等待价格的物品。
正在关注的物品：{n}。下次检查时间：{when}。
正在检查 {name}（{done} / {total}）
等待中：Steam 要求程序的另一部分暂停一下。
Steam 没有响应。下次尝试时间：{when}。
等待安静时段结束的提醒：{n}
全部检查一遍（物品：{n}）约需 {time}。
这比间隔更长，因此每件物品都要多等一会儿。
价格提醒（物品：{n}）
{name}：{price}（您想要不高于 {limit}）
{name}：{price}（您想要不低于 {limit}）
{name}：{price}（{percent}，之前为 {limit}）
… 还有 {n} 件
触发价格提醒的物品：{n}
价格提醒就是这个样子。没有买入或卖出任何东西。
未设置提醒
立即检查
通过链接添加
加入关注列表
更改提醒
移出关注列表
从现在起计算变动
打开提醒
关闭提醒
打开关注列表
市场页面的地址（steamcommunity.com/market/listings/…）
这不是 Steam 市场页面的地址。
测试消息
现在：{price}
新加入关注列表：{n}
关注列表已满，最多可放 {n} 件物品。
将这些物品移出关注列表？（{n}）
价格
变动
提醒条件
检查时间
提醒
关注中
已关闭
已提醒
以往提醒
清除以往提醒
等待价格提醒完成检查。
""",
    "zh-TW": """
價格提醒
關注 Steam 市集上的物品，並在達到您想要的價格時通知您。它只負責通知：絕不會買入或賣出任何東西。詢問 Steam 時不使用您的登入。
關注清單
這裡還沒有內容。在物品庫或整個市集中以右鍵點選物品，或透過連結加入。
檢查關注清單的價格（建議）
檢查間隔（分鐘）：
以哪個價格為準：
最便宜的報價
最近 24 小時的成交價（中位數）
連續檢查到多少次才提醒：
價格回調多少 % 後重新待命：
價格再變動多少 % 時再次提醒（0 = 否）：
持續期間每隔幾小時提醒一次（0 = 否）：
僅在 24 小時內至少售出這麼多件時提醒：
安靜時段：此期間不提醒
安靜時段內的提醒：
之後通知我
只記入以往提醒
清單中的新物品
下跌多少 % 時通知（0 = 否）：
上漲多少 % 時通知（0 = 否）：
變動的計算範圍：
只提醒一次，然後關閉
價格不高於此值時通知（0 = 否）：
價格不低於此值時通知（0 = 否）：
單獨的間隔（分鐘，0 = 與設定相同）：
保留多少筆以往提醒：
自加入清單起
24 小時
{n} 天
價格提醒已關閉。
關注清單中沒有等待價格的物品。
正在關注的物品：{n}。下次檢查時間：{when}。
正在檢查 {name}（{done} / {total}）
等待中：Steam 要求程式的另一部分暫停一下。
Steam 沒有回應。下次嘗試時間：{when}。
等待安靜時段結束的提醒：{n}
全部檢查一遍（物品：{n}）約需 {time}。
這比間隔更長，因此每件物品都要多等一會兒。
價格提醒（物品：{n}）
{name}：{price}（您想要不高於 {limit}）
{name}：{price}（您想要不低於 {limit}）
{name}：{price}（{percent}，之前為 {limit}）
… 還有 {n} 件
觸發價格提醒的物品：{n}
價格提醒就是這個樣子。沒有買入或賣出任何東西。
未設定提醒
立即檢查
透過連結加入
加入關注清單
變更提醒
移出關注清單
從現在起計算變動
開啟提醒
關閉提醒
開啟關注清單
市集頁面的網址（steamcommunity.com/market/listings/…）
這不是 Steam 市集頁面的網址。
測試訊息
現在：{price}
新加入關注清單：{n}
關注清單已滿，最多可放 {n} 件物品。
將這些物品移出關注清單？（{n}）
價格
變動
提醒條件
檢查時間
提醒
關注中
已關閉
已提醒
以往提醒
清除以往提醒
等待價格提醒完成檢查。
""",
    "ko": """
가격 알림
Steam 장터의 아이템을 지켜보다가 원하는 가격이 되면 알려 줍니다. 알려 주기만 하며, 아무것도 사거나 팔지 않습니다. Steam에는 로그인 없이 묻습니다.
관심 목록
아직 아무것도 없습니다. 보관함이나 전체 장터에서 아이템을 마우스 오른쪽 버튼으로 누르거나 링크로 추가하세요.
관심 목록의 가격 확인 (권장)
확인 간격(분):
기준 가격:
가장 싼 판매 가격
최근 24시간 동안 팔린 가격(중앙값)
연속으로 이만큼 확인된 뒤에만 알림:
가격이 이만큼(%) 되돌아오면 다시 준비:
가격이 이만큼(%) 더 움직이면 다시 알림 (0 = 안 함):
계속되는 동안 이 시간마다 다시 알림 (0 = 안 함):
24시간 동안 최소 이만큼 팔렸을 때만 알림:
방해 금지 시간: 이 시간에는 알림 없음
방해 금지 시간의 알림:
끝난 뒤에 알려 주기
지난 알림에만 기록
목록에 새로 넣는 아이템
이만큼(%) 내리면 알림 (0 = 안 함):
이만큼(%) 오르면 알림 (0 = 안 함):
변동을 계산하는 기간:
한 번만 알리고 끄기
가격이 이 값 이하이면 알림 (0 = 안 함):
가격이 이 값 이상이면 알림 (0 = 안 함):
개별 간격(분, 0 = 설정과 같게):
보관할 지난 알림 수:
추가한 뒤부터
24시간
{n}일
가격 알림이 꺼져 있습니다.
관심 목록에 가격을 기다리는 아이템이 없습니다.
지켜보는 아이템: {n}. 다음 확인: {when}.
{name} 확인 중 ({done}/{total})
대기 중: Steam이 프로그램의 다른 부분에 잠시 쉬어 달라고 했습니다.
Steam이 응답하지 않습니다. 다음 시도: {when}.
방해 금지 시간이 끝나기를 기다리는 알림: {n}
전체 확인(아이템: {n})에 약 {time} 걸립니다.
간격보다 길어서 각 아이템이 조금 더 기다립니다.
가격 알림 (아이템: {n})
{name}: {price} (원한 가격: {limit} 이하)
{name}: {price} (원한 가격: {limit} 이상)
{name}: {price} ({percent}, 이전 {limit})
… 외 {n}개
가격 알림이 울린 아이템: {n}
가격 알림은 이렇게 보입니다. 아무것도 사거나 팔지 않았습니다.
설정된 알림 없음
지금 확인
링크로 추가
관심 목록에 넣기
알림 변경
관심 목록에서 빼기
지금부터 변동 계산
알림 켜기
알림 끄기
관심 목록 열기
장터 페이지 주소 (steamcommunity.com/market/listings/…)
Steam 장터 페이지의 주소가 아닙니다.
시험 메시지
현재: {price}
관심 목록에 새로 추가: {n}
관심 목록이 가득 찼습니다. 아이템 {n}개까지 넣을 수 있습니다.
이 아이템을 관심 목록에서 뺄까요? ({n})
가격
변동
알림 조건
확인됨
알림
지켜보는 중
꺼짐
알림 완료
지난 알림
지난 알림 지우기
가격 알림의 확인이 끝나기를 기다리는 중입니다.
""",
    "ar": """
تنبيه السعر
يراقب عناصر سوق Steam ويخبرك عند بلوغ السعر الذي تريده. يخبرك فقط: لا يشتري ولا يبيع أي شيء أبدًا. يُسأل Steam دون تسجيل دخولك.
قائمة المراقبة
لا شيء هنا بعد. انقر بالزر الأيمن على عنصر في مخزونك أو في السوق بالكامل، أو أضفه برابطه.
فحص أسعار قائمة المراقبة (موصى به)
الفحص كل … دقيقة:
أي سعر يُحتسب:
أرخص عرض
سعر البيع خلال آخر 24 ساعة (الوسيط)
التنبيه فقط بعد هذا العدد من الفحوص المتتالية:
جاهز من جديد عندما يتراجع السعر بنسبة … %:
التنبيه مرة أخرى إذا تحرك السعر … % إضافية (0 = لا):
التذكير كل … ساعة ما دام الأمر مستمرًا (0 = لا):
التنبيه فقط إذا بيع هذا العدد على الأقل خلال 24 ساعة:
ساعات الهدوء: لا تنبيه خلال هذا الوقت
تنبيهات ساعات الهدوء:
أخبرني بعدها
سجّلها في التنبيهات السابقة فقط
العناصر الجديدة في القائمة
أخبرني عندما ينخفض بنسبة … % (0 = لا):
أخبرني عندما يرتفع بنسبة … % (0 = لا):
يُحتسب التغير خلال:
التنبيه مرة واحدة ثم الإيقاف
أخبرني عندما لا يزيد السعر على (0 = لا):
أخبرني عندما لا يقل السعر عن (0 = لا):
فترة خاصة بالدقائق (0 = كما في الإعدادات):
عدد التنبيهات السابقة المحفوظة:
منذ إضافته
24 ساعة
{n} يوم
تنبيه السعر متوقف.
لا شيء في قائمة المراقبة ينتظر سعرًا.
العناصر المراقَبة: {n}. الفحص التالي في {when}.
جارٍ فحص {name} ({done} من {total})
في الانتظار: طلب Steam استراحة من جزء آخر من البرنامج.
لا يستجيب Steam. المحاولة التالية في {when}.
تنبيهات تنتظر انتهاء ساعات الهدوء: {n}
فحص الكل (العناصر: {n}) يستغرق نحو {time}.
هذا أطول من الفترة، لذلك ينتظر كل عنصر قليلًا.
تنبيه السعر (العناصر: {n})
{name}: {price} (أردت {limit} كحد أقصى)
{name}: {price} (أردت {limit} كحد أدنى)
{name}: {price} ({percent}، كان {limit})
… و{n} أخرى
العناصر التي عليها تنبيه سعر: {n}
هكذا يبدو تنبيه السعر. لم يُشترَ أو يُبَع أي شيء.
لا يوجد تنبيه
افحص الآن
إضافة برابط
إضافة إلى قائمة المراقبة
تغيير التنبيه
إزالة من قائمة المراقبة
احتساب التغير من الآن
تشغيل التنبيه
إيقاف التنبيه
فتح قائمة المراقبة
عنوان صفحة في السوق (steamcommunity.com/market/listings/…)
هذا ليس عنوان صفحة في سوق Steam.
رسالة تجريبية
الآن: {price}
الجديد في قائمة المراقبة: {n}
قائمة المراقبة ممتلئة. تتسع لعدد {n} من العناصر.
إزالة هذه العناصر من قائمة المراقبة؟ ({n})
السعر
التغير
التنبيه عند
آخر فحص
التنبيه
قيد المراقبة
متوقف
تم التنبيه
التنبيهات السابقة
مسح التنبيهات السابقة
في انتظار انتهاء تنبيه السعر من الفحص.
""",
    "hi": """
कीमत अलार्म
Steam बाज़ार की वस्तुओं पर नज़र रखता है और मनचाही कीमत आने पर बताता है। यह केवल बताता है: कभी कुछ खरीदता या बेचता नहीं। Steam से आपके लॉगिन के बिना पूछा जाता है।
निगरानी सूची
यहाँ अभी कुछ नहीं है। अपनी इन्वेंटरी या पूरे बाज़ार में किसी वस्तु पर राइट-क्लिक करें या उसे लिंक से जोड़ें।
निगरानी सूची की कीमतें जाँचें (अनुशंसित)
हर … मिनट में जाँचें:
कौन सी कीमत मानी जाए:
सबसे सस्ता प्रस्ताव
पिछले 24 घंटों में जिस कीमत पर बिकी (माध्यिका)
लगातार इतनी जाँचों के बाद ही बताएँ:
कीमत … % वापस आने पर फिर तैयार:
कीमत और … % बदले तो फिर बताएँ (0 = नहीं):
जब तक ऐसा रहे हर … घंटे याद दिलाएँ (0 = नहीं):
तभी बताएँ जब 24 घंटों में कम से कम इतनी बिकी हों:
शांत समय: इस दौरान कोई अलार्म नहीं
शांत समय के अलार्म:
बाद में बताएँ
केवल पिछले अलार्म में लिखें
सूची की नई वस्तुएँ
… % गिरने पर बताएँ (0 = नहीं):
… % बढ़ने पर बताएँ (0 = नहीं):
बदलाव इस अवधि में गिना जाए:
केवल एक बार बताएँ, फिर बंद करें
कीमत अधिक से अधिक इतनी हो तो बताएँ (0 = नहीं):
कीमत कम से कम इतनी हो तो बताएँ (0 = नहीं):
अपना अंतराल मिनटों में (0 = सेटिंग्स जैसा):
कितने पिछले अलार्म रखें:
सूची में आने के बाद से
24 घंटे
{n} दिन
कीमत अलार्म बंद है।
निगरानी सूची में कोई वस्तु कीमत का इंतज़ार नहीं कर रही।
निगरानी में वस्तुएँ: {n}। अगली जाँच {when} पर।
{name} की जाँच ({total} में से {done})
इंतज़ार: Steam ने प्रोग्राम के दूसरे हिस्से से रुकने को कहा है।
Steam जवाब नहीं दे रहा। अगली कोशिश {when} पर।
शांत समय खत्म होने का इंतज़ार करते अलार्म: {n}
सब कुछ जाँचने (वस्तुएँ: {n}) में लगभग {time} लगता है।
यह अंतराल से लंबा है, इसलिए हर वस्तु को थोड़ा रुकना पड़ता है।
कीमत अलार्म (वस्तुएँ: {n})
{name}: {price} (आप अधिक से अधिक {limit} चाहते थे)
{name}: {price} (आप कम से कम {limit} चाहते थे)
{name}: {price} ({percent}, पहले {limit})
… और {n}
कीमत अलार्म वाली वस्तुएँ: {n}
कीमत अलार्म ऐसा दिखता है। कुछ खरीदा या बेचा नहीं गया।
कोई अलार्म नहीं
अभी जाँचें
लिंक से जोड़ें
निगरानी सूची में डालें
अलार्म बदलें
निगरानी सूची से हटाएँ
बदलाव अभी से गिनें
अलार्म चालू करें
अलार्म बंद करें
निगरानी सूची खोलें
बाज़ार के पेज का पता (steamcommunity.com/market/listings/…)
यह Steam बाज़ार के किसी पेज का पता नहीं है।
परीक्षण संदेश
अभी: {price}
निगरानी सूची में नई: {n}
निगरानी सूची भर गई है। इसमें {n} वस्तुएँ आती हैं।
इन वस्तुओं को निगरानी सूची से हटाएँ? ({n})
कीमत
बदलाव
अलार्म कब
जाँच
अलार्म
निगरानी में
बंद
बताया गया
पिछले अलार्म
पिछले अलार्म मिटाएँ
कीमत अलार्म की जाँच पूरी होने का इंतज़ार।
""",
}

SPANS = (3, 7, 14, 30, 90)


def _whole(block: str) -> dict[str, str]:
    texts = dict(zip(KEYS, block.strip().split("\n"), strict=True))
    texts.update({f"mw_days_{n}": texts["mw_days_n"].format(n=n) for n in SPANS})
    texts["mw_msg_one"] = texts["mw_title"]
    return texts


TEXTS = {lang: _whole(block) for lang, block in _LINES.items()}
