"""Texts of the inventory's logbook (v4.7.8), all 17 languages.

One line per text, in the order of :data:`KEYS`; merged into :data:`i18n.TEXTS`.
"""
from __future__ import annotations

from .i18n_price_cache import TEXTS as _PRICES

KEYS = tuple("""
inv_view_log inv_log inv_log_hint inv_opt_log_keep inv_opt_log_own_days inv_opt_log_counts inv_opt_log_prices
inv_opt_log_step inv_opt_log_auto_hours inv_opt_log_auto_prices il_keep_off il_keep_own il_span_90 il_span_180 il_span_365
il_step_change il_step_hour il_step_day il_title il_mode_changes il_mode_day il_show_all il_show_counts il_show_prices
il_ev_start il_ev_new il_ev_more il_ev_less il_ev_gone il_ev_price il_col_what il_col_step il_switch_on il_off il_off_one
il_wait il_none il_since il_count il_day il_day_none il_keep_this il_like_all il_numbers il_shorter_ask
cache_name_inventory_log cache_desc_inventory_log
""".split())

_LINES = {
    "en": """
History
History of every item
Writes down how many of each item you had and what it cost, with date and time. Right-click an item to see its history or to keep it for longer or shorter.
How long to keep it
Own number of days (older entries are deleted)
Write down when the number of pieces changes
Write down when the price changes
How closely to follow prices
Read the inventory by itself every … hours (0 = only when you press Load)
Ask for the prices as well then (one question per item)
Off
Own number of days
3 months
6 months
1 year
Every change
At most once an hour
At most once a day
Number and price over time
What has changed
What was there on a day
Number and price
Only the number
Only the price
First entry
New
More
Fewer
Gone
Price
What happened
From → to
Keep the history of all items
Nothing is written down yet. Once switched on, every reading of the inventory notes what is new, gone, more, fewer, dearer or cheaper. The past before that cannot be made up for.
The history of this item is switched off. Choose above how long it should be kept.
Switched on. The first entry comes with the next reading of the inventory.
Nothing changed in this time.
Written down since {date}, last reading {time}
Changes: {n}
Different items: {lines} · pieces: {pieces} · worth at the prices of that time: {value}
Nothing was written down on this day.
Keep this item
Like all others ({value})
Now: {n} · most: {high} · fewest: {low} · last known price: {price} · since {date}
From now on only the last {n} days are kept. Entries go back to {date}; everything older is deleted for good. Go on?
History of the inventory
How many of each item you had and when, with prices. It only exists here, so "Refresh" changes nothing and deleting it is final.
""",
    "de": """
Verlauf
Verlauf je Gegenstand
Schreibt mit Datum und Uhrzeit auf, wie viele du von jedem Gegenstand hattest und was er gekostet hat. Rechtsklick auf einen Gegenstand zeigt seinen Verlauf; dort kannst du ihn auch länger oder kürzer aufheben.
Wie lange aufheben
Eigene Anzahl Tage (ältere Einträge werden gelöscht)
Aufschreiben, wenn sich die Stückzahl ändert
Aufschreiben, wenn sich der Preis ändert
Wie genau Preise verfolgt werden
Inventar von selbst alle … Stunden lesen (0 = nur, wenn du auf Laden drückst)
Dann auch die Preise abfragen (eine Frage je Gegenstand)
Aus
Eigene Anzahl Tage
3 Monate
6 Monate
1 Jahr
Jede Änderung
Höchstens einmal pro Stunde
Höchstens einmal am Tag
Anzahl und Preis im Verlauf
Was sich geändert hat
Was an einem Tag da war
Anzahl und Preis
Nur die Anzahl
Nur der Preis
Erster Eintrag
Neu
Mehr
Weniger
Weg
Preis
Was passiert ist
Von → auf
Verlauf aller Gegenstände aufheben
Noch wird nichts aufgeschrieben. Ist es an, notiert jedes Lesen des Inventars, was neu, weg, mehr, weniger, teurer oder billiger ist. Die Zeit davor lässt sich nicht nachholen.
Der Verlauf dieses Gegenstands ist aus. Wähle oben, wie lange er aufgehoben werden soll.
Eingeschaltet. Der erste Eintrag kommt mit dem nächsten Lesen des Inventars.
In dieser Zeit hat sich nichts geändert.
Aufgeschrieben seit {date}, zuletzt gelesen {time}
Änderungen: {n}
Verschiedene Gegenstände: {lines} · Stück: {pieces} · Wert zu den damaligen Preisen: {value}
An diesem Tag wurde nichts aufgeschrieben.
Diesen Gegenstand aufheben
Wie alle anderen ({value})
Jetzt: {n} · höchstens: {high} · mindestens: {low} · letzter bekannter Preis: {price} · seit {date}
Ab jetzt werden nur die letzten {n} Tage aufgehoben. Die Einträge reichen bis {date} zurück; alles Ältere wird endgültig gelöscht. Weiter?
Verlauf des Inventars
Wie viele du von jedem Gegenstand wann hattest, mit Preisen. Es gibt ihn nur hier: „Aktualisieren“ ändert nichts, und Löschen ist endgültig.
""",
    "fr": """
Historique
Historique de chaque objet
Note avec date et heure combien vous aviez de chaque objet et ce qu'il coûtait. Un clic droit sur un objet montre son historique ; vous pouvez aussi y choisir de le garder plus ou moins longtemps.
Durée de conservation
Nombre de jours au choix (les entrées plus anciennes sont supprimées)
Noter quand la quantité change
Noter quand le prix change
Finesse du suivi des prix
Lire l'inventaire tout seul toutes les … heures (0 = seulement avec Charger)
Demander aussi les prix à ce moment (une question par objet)
Désactivé
Nombre de jours au choix
3 mois
6 mois
1 an
Chaque changement
Au plus une fois par heure
Au plus une fois par jour
Quantité et prix dans le temps
Ce qui a changé
Ce qu'il y avait un jour donné
Quantité et prix
Seulement la quantité
Seulement le prix
Première entrée
Nouveau
Plus
Moins
Parti
Prix
Ce qui s'est passé
De → à
Garder l'historique de tous les objets
Rien n'est encore noté. Une fois activé, chaque lecture de l'inventaire note ce qui est nouveau, parti, en plus, en moins, plus cher ou moins cher. La période d'avant ne peut pas être rattrapée.
L'historique de cet objet est désactivé. Choisissez ci-dessus combien de temps le garder.
Activé. La première entrée viendra avec la prochaine lecture de l'inventaire.
Rien n'a changé pendant cette période.
Noté depuis le {date}, dernière lecture {time}
Changements : {n}
Objets différents : {lines} · pièces : {pieces} · valeur aux prix de l'époque : {value}
Rien n'a été noté ce jour-là.
Garder cet objet
Comme tous les autres ({value})
Maintenant : {n} · maximum : {high} · minimum : {low} · dernier prix connu : {price} · depuis le {date}
Désormais, seuls les {n} derniers jours sont gardés. Les entrées remontent au {date} ; tout ce qui est plus ancien est supprimé définitivement. Continuer ?
Historique de l'inventaire
Combien vous aviez de chaque objet et quand, avec les prix. Il n'existe qu'ici : « Actualiser » ne change rien et la suppression est définitive.
""",
    "es": """
Historial
Historial de cada objeto
Anota con fecha y hora cuántos tenías de cada objeto y cuánto costaba. Haz clic derecho en un objeto para ver su historial o guardarlo más o menos tiempo.
Cuánto tiempo guardarlo
Número de días propio (las entradas más antiguas se borran)
Anotar cuando cambia la cantidad
Anotar cuando cambia el precio
Con qué detalle seguir los precios
Leer el inventario solo cada … horas (0 = solo al pulsar Cargar)
Preguntar entonces también los precios (una pregunta por objeto)
Desactivado
Número de días propio
3 meses
6 meses
1 año
Cada cambio
Como máximo una vez por hora
Como máximo una vez al día
Cantidad y precio en el tiempo
Qué ha cambiado
Qué había un día
Cantidad y precio
Solo la cantidad
Solo el precio
Primera entrada
Nuevo
Más
Menos
Ya no está
Precio
Qué pasó
De → a
Guardar el historial de todos los objetos
Todavía no se anota nada. Una vez activado, cada lectura del inventario anota qué es nuevo, qué ya no está, qué hay de más o de menos y qué es más caro o más barato. Lo anterior no se puede recuperar.
El historial de este objeto está desactivado. Elige arriba cuánto tiempo guardarlo.
Activado. La primera entrada llegará con la próxima lectura del inventario.
Nada cambió en este tiempo.
Anotado desde el {date}, última lectura {time}
Cambios: {n}
Objetos distintos: {lines} · piezas: {pieces} · valor a los precios de entonces: {value}
Ese día no se anotó nada.
Guardar este objeto
Como todos los demás ({value})
Ahora: {n} · máximo: {high} · mínimo: {low} · último precio conocido: {price} · desde el {date}
A partir de ahora solo se guardan los últimos {n} días. Las entradas llegan hasta el {date}; todo lo anterior se borra para siempre. ¿Continuar?
Historial del inventario
Cuántos tenías de cada objeto y cuándo, con precios. Solo existe aquí: «Actualizar» no cambia nada y borrarlo es definitivo.
""",
    "it": """
Cronologia
Cronologia di ogni oggetto
Annota con data e ora quanti ne avevi di ogni oggetto e quanto costava. Fai clic destro su un oggetto per vederne la cronologia o conservarla più o meno a lungo.
Per quanto conservarla
Numero di giorni a scelta (le voci più vecchie vengono eliminate)
Annota quando cambia la quantità
Annota quando cambia il prezzo
Con quanta precisione seguire i prezzi
Leggi l'inventario da solo ogni … ore (0 = solo premendo Carica)
Chiedi allora anche i prezzi (una domanda per oggetto)
Disattivata
Numero di giorni a scelta
3 mesi
6 mesi
1 anno
Ogni cambiamento
Al massimo una volta all'ora
Al massimo una volta al giorno
Quantità e prezzo nel tempo
Che cosa è cambiato
Che cosa c'era un certo giorno
Quantità e prezzo
Solo la quantità
Solo il prezzo
Prima voce
Nuovo
Di più
Di meno
Sparito
Prezzo
Che cosa è successo
Da → a
Conserva la cronologia di tutti gli oggetti
Non viene ancora annotato nulla. Una volta attivata, ogni lettura dell'inventario annota che cosa è nuovo, sparito, di più, di meno, più caro o più economico. Il periodo precedente non si può recuperare.
La cronologia di questo oggetto è disattivata. Scegli sopra per quanto conservarla.
Attivata. La prima voce arriverà con la prossima lettura dell'inventario.
In questo periodo non è cambiato nulla.
Annotato dal {date}, ultima lettura {time}
Cambiamenti: {n}
Oggetti diversi: {lines} · pezzi: {pieces} · valore ai prezzi di allora: {value}
Quel giorno non è stato annotato nulla.
Conserva questo oggetto
Come tutti gli altri ({value})
Ora: {n} · massimo: {high} · minimo: {low} · ultimo prezzo noto: {price} · dal {date}
Da ora si conservano solo gli ultimi {n} giorni. Le voci risalgono al {date}; tutto ciò che è più vecchio viene eliminato per sempre. Continuare?
Cronologia dell'inventario
Quanti ne avevi di ogni oggetto e quando, con i prezzi. Esiste solo qui: «Aggiorna» non cambia nulla e l'eliminazione è definitiva.
""",
    "pt-BR": """
Histórico
Histórico de cada item
Anota com data e hora quantos você tinha de cada item e quanto custava. Clique com o botão direito em um item para ver o histórico dele ou guardá-lo por mais ou menos tempo.
Por quanto tempo guardar
Número próprio de dias (entradas mais antigas são apagadas)
Anotar quando a quantidade mudar
Anotar quando o preço mudar
Com que detalhe acompanhar os preços
Ler o inventário sozinho a cada … horas (0 = só ao clicar em Carregar)
Perguntar também os preços nessa hora (uma pergunta por item)
Desligado
Número próprio de dias
3 meses
6 meses
1 ano
Cada mudança
No máximo uma vez por hora
No máximo uma vez por dia
Quantidade e preço ao longo do tempo
O que mudou
O que havia em um dia
Quantidade e preço
Só a quantidade
Só o preço
Primeira entrada
Novo
Mais
Menos
Sumiu
Preço
O que aconteceu
De → para
Guardar o histórico de todos os itens
Nada é anotado ainda. Depois de ligado, cada leitura do inventário anota o que é novo, sumiu, aumentou, diminuiu, ficou mais caro ou mais barato. O período anterior não pode ser recuperado.
O histórico deste item está desligado. Escolha acima por quanto tempo guardá-lo.
Ligado. A primeira entrada vem com a próxima leitura do inventário.
Nada mudou neste período.
Anotado desde {date}, última leitura {time}
Mudanças: {n}
Itens diferentes: {lines} · peças: {pieces} · valor aos preços da época: {value}
Nada foi anotado nesse dia.
Guardar este item
Como todos os outros ({value})
Agora: {n} · máximo: {high} · mínimo: {low} · último preço conhecido: {price} · desde {date}
A partir de agora só os últimos {n} dias são guardados. As entradas vão até {date}; tudo o que for mais antigo é apagado de vez. Continuar?
Histórico do inventário
Quantos você tinha de cada item e quando, com preços. Só existe aqui: “Atualizar” não muda nada e apagar é definitivo.
""",
    "nl": """
Verloop
Verloop per item
Noteert met datum en tijd hoeveel je van elk item had en wat het kostte. Klik met rechts op een item om het verloop te zien of het langer of korter te bewaren.
Hoe lang bewaren
Eigen aantal dagen (oudere regels worden verwijderd)
Noteren wanneer het aantal verandert
Noteren wanneer de prijs verandert
Hoe nauwkeurig prijzen worden gevolgd
Inventaris vanzelf elke … uur lezen (0 = alleen als je op Laden drukt)
Dan ook de prijzen opvragen (één vraag per item)
Uit
Eigen aantal dagen
3 maanden
6 maanden
1 jaar
Elke verandering
Hoogstens één keer per uur
Hoogstens één keer per dag
Aantal en prijs in de tijd
Wat er veranderd is
Wat er op een dag was
Aantal en prijs
Alleen het aantal
Alleen de prijs
Eerste regel
Nieuw
Meer
Minder
Weg
Prijs
Wat er gebeurde
Van → naar
Verloop van alle items bewaren
Er wordt nog niets genoteerd. Eenmaal aan noteert elke lezing van de inventaris wat nieuw, weg, meer, minder, duurder of goedkoper is. De tijd daarvoor is niet in te halen.
Het verloop van dit item staat uit. Kies hierboven hoe lang het bewaard moet worden.
Ingeschakeld. De eerste regel komt met de volgende lezing van de inventaris.
In deze tijd veranderde er niets.
Genoteerd sinds {date}, laatst gelezen {time}
Veranderingen: {n}
Verschillende items: {lines} · stuks: {pieces} · waarde tegen de prijzen van toen: {value}
Op deze dag is niets genoteerd.
Dit item bewaren
Zoals alle andere ({value})
Nu: {n} · hoogste: {high} · laagste: {low} · laatst bekende prijs: {price} · sinds {date}
Vanaf nu worden alleen de laatste {n} dagen bewaard. De regels gaan terug tot {date}; alles wat ouder is, wordt voorgoed verwijderd. Doorgaan?
Verloop van de inventaris
Hoeveel je van elk item had en wanneer, met prijzen. Het bestaat alleen hier: ‘Vernieuwen’ verandert niets en verwijderen is definitief.
""",
    "pl": """
Historia
Historia każdego przedmiotu
Zapisuje z datą i godziną, ile sztuk każdego przedmiotu było i ile kosztował. Kliknij przedmiot prawym przyciskiem, aby zobaczyć jego historię albo przechowywać ją dłużej lub krócej.
Jak długo przechowywać
Własna liczba dni (starsze wpisy są usuwane)
Zapisuj, gdy zmieni się liczba sztuk
Zapisuj, gdy zmieni się cena
Jak dokładnie śledzić ceny
Czytaj ekwipunek samoczynnie co … godzin (0 = tylko po kliknięciu Wczytaj)
Pytaj wtedy także o ceny (jedno pytanie na przedmiot)
Wyłączone
Własna liczba dni
3 miesiące
6 miesięcy
1 rok
Każda zmiana
Najwyżej raz na godzinę
Najwyżej raz dziennie
Liczba i cena w czasie
Co się zmieniło
Co było danego dnia
Liczba i cena
Tylko liczba
Tylko cena
Pierwszy wpis
Nowe
Więcej
Mniej
Zniknęło
Cena
Co się stało
Z → na
Przechowuj historię wszystkich przedmiotów
Nic nie jest jeszcze zapisywane. Po włączeniu każde wczytanie ekwipunku zapisze, co jest nowe, co zniknęło, czego jest więcej lub mniej i co podrożało lub staniało. Wcześniejszego czasu nie da się odtworzyć.
Historia tego przedmiotu jest wyłączona. Wybierz powyżej, jak długo ją przechowywać.
Włączone. Pierwszy wpis pojawi się przy następnym wczytaniu ekwipunku.
W tym czasie nic się nie zmieniło.
Zapisywane od {date}, ostatni odczyt {time}
Zmiany: {n}
Różne przedmioty: {lines} · sztuki: {pieces} · wartość po ówczesnych cenach: {value}
Tego dnia nic nie zapisano.
Przechowuj ten przedmiot
Jak wszystkie inne ({value})
Teraz: {n} · najwięcej: {high} · najmniej: {low} · ostatnia znana cena: {price} · od {date}
Od teraz przechowywane będą tylko ostatnie dni: {n}. Wpisy sięgają {date}; wszystko starsze zostanie trwale usunięte. Kontynuować?
Historia ekwipunku
Ile sztuk każdego przedmiotu było i kiedy, wraz z cenami. Istnieje tylko tutaj: „Odśwież” nic nie zmienia, a usunięcie jest ostateczne.
""",
    "ru": """
История
История каждого предмета
Записывает с датой и временем, сколько было каждого предмета и сколько он стоил. Щёлкните предмет правой кнопкой, чтобы увидеть его историю или хранить её дольше или меньше.
Как долго хранить
Своё число дней (более старые записи удаляются)
Записывать, когда меняется количество
Записывать, когда меняется цена
Насколько подробно следить за ценами
Читать инвентарь самостоятельно каждые … ч (0 = только по кнопке «Загрузить»)
Тогда спрашивать и цены (один запрос на предмет)
Выключено
Своё число дней
3 месяца
6 месяцев
1 год
Каждое изменение
Не чаще раза в час
Не чаще раза в день
Количество и цена по времени
Что изменилось
Что было в определённый день
Количество и цена
Только количество
Только цена
Первая запись
Новое
Больше
Меньше
Исчезло
Цена
Что произошло
Было → стало
Хранить историю всех предметов
Пока ничего не записывается. После включения каждое чтение инвентаря отмечает, что появилось, исчезло, прибавилось, убавилось, подорожало или подешевело. Прошлое до этого восстановить нельзя.
История этого предмета выключена. Выберите выше, как долго её хранить.
Включено. Первая запись появится при следующем чтении инвентаря.
За это время ничего не изменилось.
Записывается с {date}, последнее чтение {time}
Изменения: {n}
Разных предметов: {lines} · штук: {pieces} · стоимость по тогдашним ценам: {value}
В этот день ничего не было записано.
Хранить этот предмет
Как все остальные ({value})
Сейчас: {n} · больше всего: {high} · меньше всего: {low} · последняя известная цена: {price} · с {date}
Теперь хранятся только последние дни: {n}. Записи начинаются с {date}; всё более старое будет удалено навсегда. Продолжить?
История инвентаря
Сколько и когда было каждого предмета, с ценами. Она есть только здесь: «Обновить» ничего не меняет, а удаление окончательно.
""",
    "uk": """
Історія
Історія кожного предмета
Записує з датою й часом, скільки було кожного предмета та скільки він коштував. Клацніть предмет правою кнопкою, щоб побачити його історію або зберігати її довше чи менше.
Як довго зберігати
Власна кількість днів (старіші записи видаляються)
Записувати, коли змінюється кількість
Записувати, коли змінюється ціна
Наскільки докладно стежити за цінами
Читати інвентар самостійно кожні … год (0 = лише кнопкою «Завантажити»)
Тоді питати й ціни (один запит на предмет)
Вимкнено
Власна кількість днів
3 місяці
6 місяців
1 рік
Кожна зміна
Не частіше ніж раз на годину
Не частіше ніж раз на день
Кількість і ціна в часі
Що змінилося
Що було певного дня
Кількість і ціна
Лише кількість
Лише ціна
Перший запис
Нове
Більше
Менше
Зникло
Ціна
Що сталося
Було → стало
Зберігати історію всіх предметів
Поки нічого не записується. Після ввімкнення кожне читання інвентарю позначає, що з’явилося, зникло, додалося, зменшилося, подорожчало чи подешевшало. Минуле до цього відновити не можна.
Історію цього предмета вимкнено. Виберіть вище, як довго її зберігати.
Увімкнено. Перший запис з’явиться під час наступного читання інвентарю.
За цей час нічого не змінилося.
Записується з {date}, останнє читання {time}
Зміни: {n}
Різних предметів: {lines} · штук: {pieces} · вартість за тодішніми цінами: {value}
Цього дня нічого не записано.
Зберігати цей предмет
Як усі інші ({value})
Зараз: {n} · найбільше: {high} · найменше: {low} · остання відома ціна: {price} · з {date}
Відтепер зберігаються лише останні дні: {n}. Записи починаються з {date}; усе старіше буде видалено назавжди. Продовжити?
Історія інвентарю
Скільки й коли було кожного предмета, з цінами. Вона є лише тут: «Оновити» нічого не змінює, а видалення остаточне.
""",
    "tr": """
Geçmiş
Her eşyanın geçmişi
Her eşyadan kaç tane olduğunu ve fiyatını tarih ve saatle yazar. Geçmişini görmek ya da daha uzun veya kısa saklamak için bir eşyaya sağ tıkla.
Ne kadar saklansın
Kendi gün sayın (daha eski kayıtlar silinir)
Adet değişince yaz
Fiyat değişince yaz
Fiyatlar ne kadar yakından izlensin
Envanteri kendiliğinden … saatte bir oku (0 = yalnızca Yükle’ye basınca)
O zaman fiyatları da sor (eşya başına bir soru)
Kapalı
Kendi gün sayın
3 ay
6 ay
1 yıl
Her değişiklik
En çok saatte bir
En çok günde bir
Zaman içinde adet ve fiyat
Neler değişti
Bir günde neler vardı
Adet ve fiyat
Yalnızca adet
Yalnızca fiyat
İlk kayıt
Yeni
Arttı
Azaldı
Gitti
Fiyat
Ne oldu
Önce → sonra
Tüm eşyaların geçmişini sakla
Henüz hiçbir şey yazılmıyor. Açıldığında envanterin her okunuşu neyin yeni, giden, artan, azalan, pahalanan ya da ucuzlayan olduğunu yazar. Öncesi sonradan tamamlanamaz.
Bu eşyanın geçmişi kapalı. Ne kadar saklanacağını yukarıdan seç.
Açıldı. İlk kayıt envanterin bir sonraki okunuşunda gelir.
Bu sürede hiçbir şey değişmedi.
{date} tarihinden beri yazılıyor, son okuma {time}
Değişiklikler: {n}
Farklı eşya: {lines} · adet: {pieces} · o günkü fiyatlarla değeri: {value}
O gün hiçbir şey yazılmadı.
Bu eşyayı sakla
Diğerleri gibi ({value})
Şimdi: {n} · en çok: {high} · en az: {low} · bilinen son fiyat: {price} · {date} tarihinden beri
Artık yalnızca son {n} gün saklanacak. Kayıtlar {date} tarihine kadar gidiyor; daha eski her şey kalıcı olarak silinir. Devam edilsin mi?
Envanterin geçmişi
Her eşyadan ne zaman kaç tane olduğu, fiyatlarıyla. Yalnızca burada var: “Yenile” hiçbir şeyi değiştirmez, silme ise kalıcıdır.
""",
    "ja": """
履歴
アイテムごとの履歴
各アイテムをいくつ持っていて、いくらだったかを日時つきで記録します。アイテムを右クリックすると履歴が見られ、保存期間を長くも短くもできます。
保存する期間
自分で決める日数（それより古い記録は削除されます）
個数が変わったら記録する
価格が変わったら記録する
価格をどれだけ細かく追うか
インベントリを自動で読み込む間隔（時間、0 = 「読み込む」を押したときだけ）
そのとき価格も問い合わせる（アイテムごとに 1 回）
オフ
自分で決める日数
3 か月
6 か月
1 年
変化のたびに
多くても 1 時間に 1 回
多くても 1 日に 1 回
個数と価格の推移
変わったもの
ある日にあったもの
個数と価格
個数だけ
価格だけ
最初の記録
新規
増えた
減った
なくなった
価格
何があったか
前 → 後
すべてのアイテムの履歴を保存する
まだ何も記録されていません。オンにすると、インベントリを読み込むたびに、増えたもの、なくなったもの、個数や価格の変化を記録します。それより前のことは後から補えません。
このアイテムの履歴はオフです。上で保存する期間を選んでください。
オンになりました。最初の記録は次にインベントリを読み込んだときに作られます。
この期間に変化はありませんでした。
{date} から記録中、最後の読み込み {time}
変化：{n}
アイテムの種類：{lines} · 個数：{pieces} · 当時の価格での価値：{value}
この日の記録はありません。
このアイテムの保存
ほかと同じ（{value}）
現在：{n} · 最多：{high} · 最少：{low} · 最後にわかった価格：{price} · {date} から
これからは直近 {n} 日分だけを保存します。記録は {date} までさかのぼります。それより古いものは完全に削除されます。続けますか？
インベントリの履歴
各アイテムをいつ、いくつ持っていたかと、その価格。ここにしかないため、「更新」では何も変わらず、削除すると元に戻せません。
""",
    "zh-CN": """
历史
每件物品的历史
按日期和时间记下每件物品有多少、价格是多少。右键点击物品可查看它的历史，也可以让它保存得更久或更短。
保存多久
自定天数（更早的记录会被删除）
数量变化时记录
价格变化时记录
价格跟踪的细致程度
每隔多少小时自动读取库存（0 = 仅在按“加载”时）
同时也询问价格（每件物品询问一次）
关闭
自定天数
3 个月
6 个月
1 年
每次变化
最多每小时一次
最多每天一次
数量和价格的变化
有哪些变化
某一天有什么
数量和价格
仅数量
仅价格
首次记录
新增
变多
变少
没了
价格
发生了什么
从 → 到
保存所有物品的历史
目前还没有记录。开启后，每次读取库存都会记下哪些新增、没了、变多、变少、涨价或降价。之前的情况无法补上。
此物品的历史已关闭。请在上方选择保存多久。
已开启。下次读取库存时会产生第一条记录。
这段时间没有变化。
自 {date} 起记录，上次读取 {time}
变化：{n}
不同物品：{lines} · 件数：{pieces} · 按当时价格的价值：{value}
这一天没有记录。
保存此物品
与其他物品相同（{value}）
现在：{n} · 最多：{high} · 最少：{low} · 最后已知价格：{price} · 自 {date} 起
从现在起只保存最近 {n} 天。记录可追溯到 {date}；更早的内容会被永久删除。继续吗？
库存历史
每件物品在什么时候有多少，以及价格。它只存在于这里：“刷新”不会改变任何内容，删除后无法恢复。
""",
    "zh-TW": """
歷史
每件物品的歷史
依日期和時間記下每件物品有多少、價格是多少。在物品上按右鍵可檢視它的歷史，也可以讓它保存得更久或更短。
保存多久
自訂天數（更早的記錄會被刪除）
數量變化時記錄
價格變化時記錄
價格追蹤的細緻程度
每隔多少小時自動讀取物品庫（0 = 僅在按「載入」時）
同時也詢問價格（每件物品詢問一次）
關閉
自訂天數
3 個月
6 個月
1 年
每次變化
最多每小時一次
最多每天一次
數量和價格的變化
有哪些變化
某一天有什麼
數量和價格
僅數量
僅價格
首次記錄
新增
變多
變少
沒了
價格
發生了什麼
從 → 到
保存所有物品的歷史
目前還沒有記錄。開啟後，每次讀取物品庫都會記下哪些新增、沒了、變多、變少、漲價或降價。之前的情況無法補上。
此物品的歷史已關閉。請在上方選擇保存多久。
已開啟。下次讀取物品庫時會產生第一筆記錄。
這段時間沒有變化。
自 {date} 起記錄，上次讀取 {time}
變化：{n}
不同物品：{lines} · 件數：{pieces} · 依當時價格的價值：{value}
這一天沒有記錄。
保存此物品
與其他物品相同（{value}）
現在：{n} · 最多：{high} · 最少：{low} · 最後已知價格：{price} · 自 {date} 起
從現在起只保存最近 {n} 天。記錄可追溯到 {date}；更早的內容會被永久刪除。要繼續嗎？
物品庫歷史
每件物品在什麼時候有多少，以及價格。它只存在於這裡：「重新整理」不會改變任何內容，刪除後無法復原。
""",
    "ko": """
기록
아이템별 기록
각 아이템이 몇 개 있었고 얼마였는지 날짜와 시간과 함께 적어 둡니다. 아이템을 마우스 오른쪽 버튼으로 클릭하면 기록을 보거나 더 오래 또는 더 짧게 보관할 수 있습니다.
보관 기간
직접 정한 일수(더 오래된 기록은 삭제됨)
개수가 바뀌면 기록
가격이 바뀌면 기록
가격을 얼마나 자세히 따라갈지
보관함을 자동으로 읽는 간격(시간, 0 = 불러오기를 누를 때만)
그때 가격도 물어보기(아이템당 질문 1번)
끔
직접 정한 일수
3개월
6개월
1년
바뀔 때마다
많아도 한 시간에 한 번
많아도 하루에 한 번
개수와 가격의 변화
바뀐 것
어느 날에 있었던 것
개수와 가격
개수만
가격만
첫 기록
새로 생김
늘어남
줄어듦
없어짐
가격
무슨 일이 있었나
이전 → 이후
모든 아이템의 기록 보관
아직 아무것도 기록하지 않습니다. 켜면 보관함을 읽을 때마다 새로 생긴 것, 없어진 것, 늘거나 줄어든 것, 비싸지거나 싸진 것을 적어 둡니다. 그 이전은 나중에 채울 수 없습니다.
이 아이템의 기록은 꺼져 있습니다. 위에서 보관 기간을 고르세요.
켜졌습니다. 첫 기록은 다음에 보관함을 읽을 때 생깁니다.
이 기간에는 바뀐 것이 없습니다.
{date}부터 기록 중, 마지막으로 읽은 시각 {time}
변화: {n}
서로 다른 아이템: {lines} · 개수: {pieces} · 당시 가격으로 본 가치: {value}
이날은 기록이 없습니다.
이 아이템 보관
다른 아이템과 같게({value})
지금: {n} · 최대: {high} · 최소: {low} · 마지막으로 알려진 가격: {price} · {date}부터
이제부터 최근 {n}일만 보관합니다. 기록은 {date}까지 거슬러 올라가며, 더 오래된 것은 완전히 삭제됩니다. 계속할까요?
보관함 기록
각 아이템이 언제 몇 개 있었는지와 가격입니다. 여기에만 있으므로 “새로 고침”은 아무것도 바꾸지 않고, 삭제하면 되돌릴 수 없습니다.
""",
    "ar": """
السجل
سجل كل عنصر
يدوّن بالتاريخ والوقت كم كان لديك من كل عنصر وكم كان سعره. انقر بالزر الأيمن على عنصر لرؤية سجله أو لحفظه مدة أطول أو أقصر.
مدة الحفظ
عدد أيام من اختيارك (تُحذف القيود الأقدم)
التدوين عند تغيّر العدد
التدوين عند تغيّر السعر
مدى دقة متابعة الأسعار
قراءة المخزون تلقائيًا كل … ساعة (0 = فقط عند الضغط على «تحميل»)
السؤال عن الأسعار أيضًا حينها (سؤال واحد لكل عنصر)
متوقف
عدد أيام من اختيارك
3 أشهر
6 أشهر
سنة واحدة
كل تغيير
مرة في الساعة على الأكثر
مرة في اليوم على الأكثر
العدد والسعر عبر الزمن
ما الذي تغيّر
ما كان موجودًا في يوم معيّن
العدد والسعر
العدد فقط
السعر فقط
أول قيد
جديد
أكثر
أقل
اختفى
السعر
ما الذي حدث
قبل ← بعد
حفظ سجل كل العناصر
لا يُدوَّن شيء بعد. عند التشغيل تدوّن كل قراءة للمخزون ما هو جديد وما اختفى وما زاد أو نقص وما غلا أو رخص. ولا يمكن تعويض ما قبل ذلك.
سجل هذا العنصر متوقف. اختر في الأعلى مدة حفظه.
تم التشغيل. يأتي أول قيد مع القراءة التالية للمخزون.
لم يتغيّر شيء في هذه المدة.
التدوين منذ {date}، آخر قراءة {time}
التغييرات: {n}
عناصر مختلفة: {lines} · القطع: {pieces} · القيمة بأسعار ذلك الوقت: {value}
لم يُدوَّن شيء في هذا اليوم.
حفظ هذا العنصر
مثل البقية ({value})
الآن: {n} · الأكثر: {high} · الأقل: {low} · آخر سعر معروف: {price} · منذ {date}
من الآن يُحفظ آخر {n} يومًا فقط. تعود القيود إلى {date}، وكل ما هو أقدم يُحذف نهائيًا. هل تريد المتابعة؟
سجل المخزون
كم كان لديك من كل عنصر ومتى، مع الأسعار. لا يوجد إلا هنا: «تحديث» لا يغيّر شيئًا والحذف نهائي.
""",
    "hi": """
इतिहास
हर वस्तु का इतिहास
तारीख और समय के साथ लिखता है कि हर वस्तु कितनी थी और उसकी कीमत क्या थी। किसी वस्तु पर राइट-क्लिक करके उसका इतिहास देखें या उसे ज़्यादा या कम समय तक रखें।
कितने समय तक रखें
अपने दिनों की संख्या (पुरानी प्रविष्टियाँ हटा दी जाती हैं)
संख्या बदलने पर लिखें
कीमत बदलने पर लिखें
कीमतों पर कितनी बारीकी से नज़र रखें
इन्वेंटरी को अपने आप हर … घंटे में पढ़ें (0 = केवल “लोड करें” दबाने पर)
तब कीमतें भी पूछें (हर वस्तु के लिए एक सवाल)
बंद
अपने दिनों की संख्या
3 महीने
6 महीने
1 साल
हर बदलाव
ज़्यादा से ज़्यादा घंटे में एक बार
ज़्यादा से ज़्यादा दिन में एक बार
समय के साथ संख्या और कीमत
क्या बदला
किसी दिन क्या था
संख्या और कीमत
केवल संख्या
केवल कीमत
पहली प्रविष्टि
नया
ज़्यादा
कम
चला गया
कीमत
क्या हुआ
पहले → बाद में
सभी वस्तुओं का इतिहास रखें
अभी कुछ नहीं लिखा जाता। चालू होने पर इन्वेंटरी को हर बार पढ़ते समय लिखा जाता है कि क्या नया है, क्या चला गया, क्या बढ़ा या घटा और क्या महँगा या सस्ता हुआ। उससे पहले का समय बाद में नहीं जोड़ा जा सकता।
इस वस्तु का इतिहास बंद है। ऊपर चुनें कि उसे कितने समय तक रखना है।
चालू हो गया। पहली प्रविष्टि इन्वेंटरी को अगली बार पढ़ने पर आएगी।
इस समय में कुछ नहीं बदला।
{date} से लिखा जा रहा है, पिछली बार पढ़ा {time}
बदलाव: {n}
अलग-अलग वस्तुएँ: {lines} · नग: {pieces} · उस समय की कीमतों पर मूल्य: {value}
इस दिन कुछ नहीं लिखा गया।
इस वस्तु को रखें
बाकी सब जैसा ({value})
अभी: {n} · सबसे ज़्यादा: {high} · सबसे कम: {low} · आख़िरी ज्ञात कीमत: {price} · {date} से
अब से केवल पिछले {n} दिन रखे जाएँगे। प्रविष्टियाँ {date} तक जाती हैं; उससे पुराना सब कुछ हमेशा के लिए हटा दिया जाएगा। जारी रखें?
इन्वेंटरी का इतिहास
हर वस्तु कब कितनी थी, कीमतों सहित। यह केवल यहीं है: “रीफ़्रेश” से कुछ नहीं बदलता और हटाना अंतिम है।
""",
}

TEXTS = {lang: dict(zip(KEYS, block.strip().split("\n"), strict=True)) for lang, block in _LINES.items()}
for _lang, _texts in TEXTS.items():         # 3, 7, 14 and 30 days: the words the charts already have
    _texts.update({f"il_span_{n}": _PRICES[_lang]["ph_span"].format(n=n) for n in (3, 7, 14, 30)})
