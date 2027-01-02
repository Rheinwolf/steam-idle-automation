"""Texts of the browser extension: writes ``integrations/browser-extension/_locales`` (v2.7.8).

    python packaging/browser_l10n.py

One line per language and text, in the order of ``KEYS``. Browsers pick the language on their own. No browser speaks a dialect (v3.6.9): those
go to ``lib/dialects.js`` and are chosen in the settings of the extension. Never edit the
``messages.json`` files by hand; ``tests/test_browser_extension.py`` notices.
"""
from __future__ import annotations

import json
from pathlib import Path

import languages

TARGET = Path(__file__).resolve().parent.parent / "integrations" / "browser-extension" / "_locales"
DIALECTS = TARGET.parent / "lib" / "dialects.js"

KEYS = """desc running waiting done excluded hours ach start stop free_wait free_done not_linked offline e_key e_locked
e_control e_excluded e_unknown e_failed e_code e_allow code code_help connect disconnect connected playtime start_all
stop_all active none eta reload settings o_where o_store o_community o_lists o_what o_progress o_button o_free o_adv
o_place p_page p_right p_left o_hide_done o_confirm o_refresh o_badge b_running b_open b_off o_signs s_all s_open sure
paused saved price low_ever low_seen low_now above o_price o_price_owned o_price_near
m_price m_net m_owned m_month m_year m_range m_sold m_pieces m_worth m_unpriced c_reading c_wait c_limit
c_login c_none c_read c_next c_all c_full c_nowhere c_list c_open
o_market o_market_signs o_inventory o_cards o_market_amount a_net a_price o_market_from
o_dialect""".split()

TEXTS = {
    "en": """Shows on Steam's pages what Steam Idle Automation on your PC knows about a game, and starts or stops it.
Running
Waiting
Target reached
Left out
Hours
Achievements
Start
Stop
On your free list, not added yet
Added through your free list
Not connected yet. Click the extension's icon at the top of the browser.
The program does not answer. Is it open, and is the browser extension switched on in its settings?
The key is wrong. Copy the connection code from the program again.
Too many wrong keys. Wait a minute.
The program only lets the extension look. You can change that in its settings.
You have left this game out in the program.
The program does not have this game in its library.
That did not work. The program's log says more.
That is not a connection code. It looks like 8767:siab_…
The browser has not allowed the connection. Press “Connect” again and agree.
Connection code
In the program: Settings, “Browser extension”, “Copy”.
Connect
Disconnect
Connected with version $1
Playtime
Start all
Stop all
Running now
Nothing is running.
Done in
Reload library
Settings
Where
On game pages in the store
On community and trading card pages
Small signs on pictures in lists and in the search
What is shown
Progress bar
Button to start and stop
Whether the game is on the free list
Advanced
Place of the box
In the page
Bottom right corner
Bottom left corner
Hide the box when the target is reached
Ask before stopping
Ask the program every … seconds
Number on the icon
Running games
Games still open
None
Signs in lists for
All games
Games that are not done
Really stop?
Paused
Saved
Price
Lowest price
Lowest seen here since $1
At its lowest price right now
$1 above the lowest price
Price and lowest price in the store
Prices also for games you own
Highlight up to … % above the lowest price
On the market
You get after fees
You have
Last 30 days
Last year
Range over the last year
Sold in 24 hours
Items in your inventory
Worth after fees
Items without a price
The program is reading the cards …
Steam wants a break. It goes on in $1 min.
Steam wants a break. Try again in a few minutes.
The program is not signed in to Steam's website.
Steam lists no badge with cards for this game.
Get card prices
Missing for level $1
nothing, you have every card
Missing up to level $1
Cards nobody is selling right now
Missing cards
Open Steam's purchase page
Market value of the item whose page is open
Small signs with the value on market and inventory items
Value of your inventory on the inventory page
What the missing cards cost on badge pages
Amount on the signs
What you get after fees
What the buyer pays
Signs only from this amount on
Dialects""",
    "de": """Zeigt auf den Steam-Seiten, was Steam Idle Automation auf deinem PC über ein Spiel weiß, und startet oder stoppt es.
Läuft
Wartet
Ziel erreicht
Ausgeschlossen
Stunden
Achievements
Starten
Stoppen
Auf deiner Gratis-Liste, noch nicht hinzugefügt
Über deine Gratis-Liste hinzugefügt
Noch nicht verbunden. Klick oben im Browser auf das Symbol der Erweiterung.
Das Programm antwortet nicht. Ist es offen, und ist die Browser-Erweiterung in seinen Einstellungen an?
Der Schlüssel stimmt nicht. Kopiere den Verbindungscode noch einmal aus dem Programm.
Zu viele falsche Schlüssel. Warte eine Minute.
Das Programm lässt die Erweiterung nur zuschauen. Das kannst du in seinen Einstellungen ändern.
Du hast dieses Spiel im Programm ausgeschlossen.
Das Programm hat dieses Spiel nicht in seiner Bibliothek.
Das hat nicht geklappt. Im Protokoll des Programms steht mehr.
Das ist kein Verbindungscode. Er sieht so aus: 8767:siab_…
Der Browser hat die Verbindung nicht erlaubt. Drück noch einmal auf „Verbinden“ und stimme zu.
Verbindungscode
Im Programm: Einstellungen, „Browser-Erweiterung“, „Kopieren“.
Verbinden
Trennen
Verbunden mit Version $1
Spielzeit
Alle starten
Alle stoppen
Läuft gerade
Es läuft nichts.
Fertig in
Bibliothek neu laden
Einstellungen
Wo
Auf Spielseiten im Shop
Auf Community- und Sammelkarten-Seiten
Kleine Marken auf Bildern in Listen und in der Suche
Was gezeigt wird
Fortschrittsbalken
Knopf zum Starten und Stoppen
Ob das Spiel auf der Gratis-Liste steht
Erweitert
Platz des Kastens
In der Seite
Ecke unten rechts
Ecke unten links
Kasten ausblenden, wenn das Ziel erreicht ist
Vor dem Stoppen fragen
Das Programm alle … Sekunden fragen
Zahl am Symbol
Laufende Spiele
Noch offene Spiele
Keine
Marken in Listen für
Alle Spiele
Spiele, die nicht fertig sind
Wirklich stoppen?
Pausiert
Gespeichert
Preis
Tiefstpreis
Hier gesehener Tiefstpreis seit $1
Jetzt zum Tiefstpreis
$1 über dem Tiefstpreis
Preis und Tiefstpreis im Shop
Preise auch bei Spielen, die du besitzt
Hervorheben bis … % über dem Tiefstpreis
Auf dem Markt
Du bekommst nach Gebühren
Du hast
Letzte 30 Tage
Letztes Jahr
Spanne im letzten Jahr
In 24 Stunden verkauft
Gegenstände in deinem Inventar
Wert nach Gebühren
Gegenstände ohne Preis
Das Programm liest die Karten …
Steam will eine Pause. In $1 min geht es weiter.
Steam will eine Pause. Versuch es in ein paar Minuten noch einmal.
Das Programm ist auf der Steam-Website nicht angemeldet.
Zu diesem Spiel nennt Steam kein Abzeichen mit Karten.
Kartenpreise holen
Fehlt für Stufe $1
nichts, du hast alle Karten
Fehlt bis Stufe $1
Karten, die gerade niemand verkauft
Fehlende Karten
Kaufseite bei Steam öffnen
Marktwert des Gegenstands, dessen Seite offen ist
Kleine Marken mit dem Wert auf Gegenständen im Markt und im Inventar
Wert deines Inventars auf der Inventarseite
Was die fehlenden Karten kosten, auf Abzeichen-Seiten
Betrag auf den Marken
Was du nach Gebühren bekommst
Was der Käufer zahlt
Marken erst ab diesem Betrag
Dialekte""",
    "fr": """Montre sur les pages Steam ce que Steam Idle Automation sait d'un jeu sur votre PC, et le lance ou l'arrête.
En cours
En attente
Objectif atteint
Exclu
Heures
Succès
Lancer
Arrêter
Dans votre liste gratuite, pas encore ajouté
Ajouté grâce à votre liste gratuite
Pas encore connectée. Cliquez sur l'icône de l'extension en haut du navigateur.
Le programme ne répond pas. Est-il ouvert, et l'extension de navigateur est-elle activée dans ses paramètres ?
La clé est incorrecte. Copiez à nouveau le code de connexion depuis le programme.
Trop de clés incorrectes. Attendez une minute.
Le programme laisse l'extension regarder seulement. Vous pouvez changer cela dans ses paramètres.
Vous avez exclu ce jeu dans le programme.
Ce jeu n'est pas dans la bibliothèque du programme.
Cela n'a pas marché. Le journal du programme en dit plus.
Ce n'est pas un code de connexion. Il ressemble à 8767:siab_…
Le navigateur n'a pas autorisé la connexion. Cliquez encore sur « Connecter » et acceptez.
Code de connexion
Dans le programme : Paramètres, « Extension de navigateur », « Copier ».
Connecter
Déconnecter
Connectée à la version $1
Temps de jeu
Tout lancer
Tout arrêter
En cours
Rien ne tourne.
Fini dans
Recharger la bibliothèque
Paramètres
Où
Sur les pages de jeu du magasin
Sur les pages de la communauté et des cartes à échanger
Petites marques sur les images des listes et de la recherche
Ce qui est affiché
Barre de progression
Bouton pour lancer et arrêter
Si le jeu est dans la liste gratuite
Avancé
Place de l'encadré
Dans la page
Coin en bas à droite
Coin en bas à gauche
Masquer l'encadré quand l'objectif est atteint
Demander avant d'arrêter
Interroger le programme toutes les … secondes
Nombre sur l'icône
Jeux en cours
Jeux encore à faire
Aucun
Marques dans les listes pour
Tous les jeux
Jeux non terminés
Vraiment arrêter ?
En pause
Enregistré
Prix
Prix le plus bas
Le plus bas vu ici depuis le $1
Actuellement au prix le plus bas
$1 au-dessus du prix le plus bas
Prix et prix le plus bas dans le magasin
Prix aussi pour les jeux que vous possédez
Mettre en valeur jusqu'à … % au-dessus du prix le plus bas
Sur le marché
Vous recevez après frais
Vous en avez
30 derniers jours
Dernière année
Fourchette sur un an
Vendus en 24 heures
Objets dans votre inventaire
Valeur après frais
Objets sans prix
Le programme lit les cartes…
Steam demande une pause. Reprise dans $1 min.
Steam demande une pause. Réessayez dans quelques minutes.
Le programme n'est pas connecté au site de Steam.
Steam n'indique aucun badge à cartes pour ce jeu.
Obtenir les prix des cartes
Il manque pour le niveau $1
rien, vous avez toutes les cartes
Il manque jusqu'au niveau $1
Cartes que personne ne vend en ce moment
Cartes manquantes
Ouvrir la page d'achat de Steam
Valeur sur le marché de l'objet dont la page est ouverte
Petites marques avec la valeur sur les objets du marché et de l'inventaire
Valeur de votre inventaire sur la page de l'inventaire
Prix des cartes manquantes sur les pages de badges
Montant sur les marques
Ce que vous recevez après frais
Ce que paie l'acheteur
Marques seulement à partir de ce montant
Dialectes""",
    "es": """Muestra en las páginas de Steam lo que Steam Idle Automation sabe de un juego en tu PC, y lo inicia o detiene.
En marcha
En espera
Objetivo alcanzado
Excluido
Horas
Logros
Iniciar
Detener
En tu lista gratuita, aún sin añadir
Añadido por tu lista gratuita
Aún sin conectar. Haz clic en el icono de la extensión, arriba en el navegador.
El programa no responde. ¿Está abierto y tiene la extensión del navegador activada en sus ajustes?
La clave no es correcta. Copia otra vez el código de conexión del programa.
Demasiadas claves incorrectas. Espera un minuto.
El programa solo deja mirar a la extensión. Puedes cambiarlo en sus ajustes.
Has excluido este juego en el programa.
El programa no tiene este juego en su biblioteca.
No ha funcionado. El registro del programa dice más.
Eso no es un código de conexión. Se parece a 8767:siab_…
El navegador no ha permitido la conexión. Pulsa «Conectar» otra vez y acepta.
Código de conexión
En el programa: Ajustes, «Extensión del navegador», «Copiar».
Conectar
Desconectar
Conectada con la versión $1
Tiempo de juego
Iniciar todos
Detener todos
En marcha ahora
No hay nada en marcha.
Listo en
Recargar la biblioteca
Ajustes
Dónde
En las páginas de juegos de la tienda
En las páginas de la comunidad y de cromos
Pequeñas marcas en las imágenes de listas y búsqueda
Qué se muestra
Barra de progreso
Botón para iniciar y detener
Si el juego está en la lista gratuita
Avanzado
Lugar del cuadro
En la página
Esquina inferior derecha
Esquina inferior izquierda
Ocultar el cuadro al alcanzar el objetivo
Preguntar antes de detener
Consultar al programa cada … segundos
Número en el icono
Juegos en marcha
Juegos pendientes
Ninguno
Marcas en listas para
Todos los juegos
Juegos sin terminar
¿Detener de verdad?
En pausa
Guardado
Precio
Precio más bajo
El más bajo visto aquí desde el $1
Ahora a su precio más bajo
$1 por encima del precio más bajo
Precio y precio más bajo en la tienda
Precios también de los juegos que tienes
Resaltar hasta un … % por encima del precio más bajo
En el mercado
Recibes tras las comisiones
Tienes
Últimos 30 días
Último año
Rango en el último año
Vendidos en 24 horas
Artículos en tu inventario
Valor tras las comisiones
Artículos sin precio
El programa está leyendo los cromos…
Steam pide una pausa. Sigue en $1 min.
Steam pide una pausa. Inténtalo de nuevo en unos minutos.
El programa no ha iniciado sesión en la web de Steam.
Steam no indica ninguna insignia con cromos para este juego.
Obtener precios de los cromos
Falta para el nivel $1
nada, tienes todos los cromos
Falta hasta el nivel $1
Cromos que nadie vende ahora mismo
Cromos que faltan
Abrir la página de compra de Steam
Valor de mercado del artículo cuya página está abierta
Pequeñas marcas con el valor en los artículos del mercado y del inventario
Valor de tu inventario en la página del inventario
Lo que cuestan los cromos que faltan, en las páginas de insignias
Importe en las marcas
Lo que recibes tras las comisiones
Lo que paga el comprador
Marcas solo a partir de este importe
Dialectos""",
    "it": """Mostra sulle pagine di Steam cosa sa di un gioco Steam Idle Automation sul tuo PC, e lo avvia o lo ferma.
In corso
In attesa
Obiettivo raggiunto
Escluso
Ore
Achievement
Avvia
Ferma
Nella tua lista gratuita, non ancora aggiunto
Aggiunto dalla tua lista gratuita
Non ancora connessa. Fai clic sull'icona dell'estensione in alto nel browser.
Il programma non risponde. È aperto, e l'estensione del browser è attiva nelle sue impostazioni?
La chiave è sbagliata. Copia di nuovo il codice di connessione dal programma.
Troppe chiavi sbagliate. Aspetta un minuto.
Il programma lascia solo guardare l'estensione. Puoi cambiarlo nelle sue impostazioni.
Hai escluso questo gioco nel programma.
Il programma non ha questo gioco nella libreria.
Non ha funzionato. Il registro del programma dice di più.
Questo non è un codice di connessione. Assomiglia a 8767:siab_…
Il browser non ha permesso la connessione. Premi di nuovo «Connetti» e accetta.
Codice di connessione
Nel programma: Impostazioni, «Estensione del browser», «Copia».
Connetti
Disconnetti
Connessa alla versione $1
Tempo di gioco
Avvia tutti
Ferma tutti
In corso ora
Non c'è niente in corso.
Finito tra
Ricarica la libreria
Impostazioni
Dove
Sulle pagine dei giochi nel negozio
Sulle pagine della community e delle carte collezionabili
Piccoli segni sulle immagini di elenchi e ricerca
Cosa viene mostrato
Barra di avanzamento
Pulsante per avviare e fermare
Se il gioco è nella lista gratuita
Avanzate
Posizione del riquadro
Nella pagina
Angolo in basso a destra
Angolo in basso a sinistra
Nascondi il riquadro quando l'obiettivo è raggiunto
Chiedi prima di fermare
Chiedi al programma ogni … secondi
Numero sull'icona
Giochi in corso
Giochi ancora aperti
Nessuno
Segni negli elenchi per
Tutti i giochi
Giochi non finiti
Fermare davvero?
In pausa
Salvato
Prezzo
Prezzo più basso
Il più basso visto qui dal $1
Ora al prezzo più basso
$1 sopra il prezzo più basso
Prezzo e prezzo più basso nel negozio
Prezzi anche per i giochi che possiedi
Evidenzia fino al … % sopra il prezzo più basso
Sul mercato
Ricevi dopo le commissioni
Ne hai
Ultimi 30 giorni
Ultimo anno
Intervallo nell'ultimo anno
Venduti in 24 ore
Oggetti nel tuo inventario
Valore dopo le commissioni
Oggetti senza prezzo
Il programma sta leggendo le carte…
Steam vuole una pausa. Si continua tra $1 min.
Steam vuole una pausa. Riprova tra qualche minuto.
Il programma non ha eseguito l'accesso al sito di Steam.
Steam non indica medaglie con carte per questo gioco.
Ottieni i prezzi delle carte
Mancano per il livello $1
nulla, hai tutte le carte
Mancano fino al livello $1
Carte che nessuno vende al momento
Carte mancanti
Apri la pagina di acquisto di Steam
Valore di mercato dell'oggetto la cui pagina è aperta
Piccoli segni con il valore sugli oggetti del mercato e dell'inventario
Valore del tuo inventario nella pagina dell'inventario
Quanto costano le carte mancanti, nelle pagine delle medaglie
Importo sui segni
Quello che ricevi dopo le commissioni
Quello che paga chi compra
Segni solo a partire da questo importo
Dialetti""",
    "pt_BR": """Mostra nas páginas da Steam o que o Steam Idle Automation no seu PC sabe sobre um jogo, e o inicia ou para.
Em execução
Aguardando
Meta alcançada
Excluído
Horas
Conquistas
Iniciar
Parar
Na sua lista grátis, ainda não adicionado
Adicionado pela sua lista grátis
Ainda não conectada. Clique no ícone da extensão no topo do navegador.
O programa não responde. Ele está aberto, e a extensão do navegador está ligada nas configurações dele?
A chave está errada. Copie o código de conexão do programa de novo.
Chaves erradas demais. Espere um minuto.
O programa só deixa a extensão olhar. Você pode mudar isso nas configurações dele.
Você excluiu este jogo no programa.
O programa não tem este jogo na biblioteca.
Não funcionou. O registro do programa diz mais.
Isso não é um código de conexão. Ele se parece com 8767:siab_…
O navegador não permitiu a conexão. Clique em “Conectar” de novo e aceite.
Código de conexão
No programa: Configurações, “Extensão do navegador”, “Copiar”.
Conectar
Desconectar
Conectada à versão $1
Tempo de jogo
Iniciar todos
Parar todos
Em execução agora
Nada em execução.
Pronto em
Recarregar a biblioteca
Configurações
Onde
Nas páginas de jogos da loja
Nas páginas da comunidade e de cartas
Pequenas marcas nas imagens de listas e da busca
O que é mostrado
Barra de progresso
Botão para iniciar e parar
Se o jogo está na lista grátis
Avançado
Lugar da caixa
Na página
Canto inferior direito
Canto inferior esquerdo
Ocultar a caixa quando a meta for alcançada
Perguntar antes de parar
Consultar o programa a cada … segundos
Número no ícone
Jogos em execução
Jogos em aberto
Nenhum
Marcas nas listas para
Todos os jogos
Jogos não concluídos
Parar mesmo?
Pausado
Salvo
Preço
Menor preço
O menor visto aqui desde $1
Agora pelo menor preço
$1 acima do menor preço
Preço e menor preço na loja
Preços também dos jogos que você tem
Destacar até … % acima do menor preço
No mercado
Você recebe após as taxas
Você tem
Últimos 30 dias
Último ano
Faixa no último ano
Vendidos em 24 horas
Itens no seu inventário
Valor após as taxas
Itens sem preço
O programa está lendo as cartas…
A Steam quer uma pausa. Continua em $1 min.
A Steam quer uma pausa. Tente de novo em alguns minutos.
O programa não está conectado ao site da Steam.
A Steam não mostra insígnia com cartas para este jogo.
Buscar preços das cartas
Falta para o nível $1
nada, você tem todas as cartas
Falta até o nível $1
Cartas que ninguém está vendendo agora
Cartas que faltam
Abrir a página de compra da Steam
Valor de mercado do item cuja página está aberta
Pequenas marcas com o valor nos itens do mercado e do inventário
Valor do seu inventário na página do inventário
Quanto custam as cartas que faltam, nas páginas de insígnias
Valor nas marcas
O que você recebe após as taxas
O que o comprador paga
Marcas só a partir deste valor
Dialetos""",
    "nl": """Toont op de Steam-pagina's wat Steam Idle Automation op je pc over een game weet, en start of stopt hem.
Actief
Wacht
Doel bereikt
Uitgesloten
Uren
Prestaties
Starten
Stoppen
Op je gratis lijst, nog niet toegevoegd
Toegevoegd via je gratis lijst
Nog niet verbonden. Klik bovenaan in de browser op het pictogram van de extensie.
Het programma antwoordt niet. Is het open, en staat de browserextensie aan in de instellingen?
De sleutel klopt niet. Kopieer de verbindingscode opnieuw uit het programma.
Te veel verkeerde sleutels. Wacht een minuut.
Het programma laat de extensie alleen kijken. Dat kun je in de instellingen ervan wijzigen.
Je hebt deze game in het programma uitgesloten.
Het programma heeft deze game niet in de bibliotheek.
Dat is niet gelukt. In het logboek van het programma staat meer.
Dat is geen verbindingscode. Hij ziet eruit als 8767:siab_…
De browser heeft de verbinding niet toegestaan. Klik nog eens op “Verbinden” en ga akkoord.
Verbindingscode
In het programma: Instellingen, “Browserextensie”, “Kopiëren”.
Verbinden
Verbinding verbreken
Verbonden met versie $1
Speeltijd
Alles starten
Alles stoppen
Nu actief
Er is niets actief.
Klaar over
Bibliotheek opnieuw laden
Instellingen
Waar
Op gamepagina's in de winkel
Op community- en ruilkaartpagina's
Kleine tekens op plaatjes in lijsten en bij het zoeken
Wat wordt getoond
Voortgangsbalk
Knop om te starten en te stoppen
Of de game op de gratis lijst staat
Geavanceerd
Plaats van het vak
Op de pagina
Hoek rechtsonder
Hoek linksonder
Vak verbergen als het doel is bereikt
Vragen voor het stoppen
Het programma elke … seconden vragen
Getal op het pictogram
Actieve games
Nog openstaande games
Geen
Tekens in lijsten voor
Alle games
Games die niet klaar zijn
Echt stoppen?
Gepauzeerd
Opgeslagen
Prijs
Laagste prijs
Laagste hier gezien sinds $1
Nu voor de laagste prijs
$1 boven de laagste prijs
Prijs en laagste prijs in de winkel
Prijzen ook bij games die je bezit
Markeren tot … % boven de laagste prijs
Op de markt
Je krijgt na kosten
Je hebt
Laatste 30 dagen
Laatste jaar
Bereik in het laatste jaar
Verkocht in 24 uur
Voorwerpen in je inventaris
Waarde na kosten
Voorwerpen zonder prijs
Het programma leest de kaarten…
Steam wil een pauze. Over $1 min gaat het verder.
Steam wil een pauze. Probeer het over een paar minuten opnieuw.
Het programma is niet aangemeld op de website van Steam.
Steam noemt bij dit spel geen badge met kaarten.
Kaartprijzen ophalen
Nodig voor niveau $1
niets, je hebt alle kaarten
Nodig tot en met niveau $1
Kaarten die nu niemand verkoopt
Ontbrekende kaarten
Aankooppagina van Steam openen
Marktwaarde van het voorwerp waarvan de pagina open is
Kleine labels met de waarde op voorwerpen in de markt en de inventaris
Waarde van je inventaris op de inventarispagina
Wat de ontbrekende kaarten kosten, op badgepagina's
Bedrag op de labels
Wat je na kosten krijgt
Wat de koper betaalt
Labels pas vanaf dit bedrag
Dialecten""",
    "pl": """Pokazuje na stronach Steam, co Steam Idle Automation na Twoim komputerze wie o grze, i uruchamia ją lub zatrzymuje.
Działa
Czeka
Cel osiągnięty
Wykluczona
Godziny
Osiągnięcia
Uruchom
Zatrzymaj
Na Twojej darmowej liście, jeszcze nie dodana
Dodana przez Twoją darmową listę
Jeszcze nie połączono. Kliknij ikonę rozszerzenia na górze przeglądarki.
Program nie odpowiada. Czy jest otwarty i czy w jego ustawieniach włączono rozszerzenie przeglądarki?
Klucz jest błędny. Skopiuj kod połączenia z programu jeszcze raz.
Za dużo błędnych kluczy. Poczekaj minutę.
Program pozwala rozszerzeniu tylko patrzeć. Możesz to zmienić w jego ustawieniach.
Ta gra jest wykluczona w programie.
Program nie ma tej gry w bibliotece.
Nie udało się. Więcej jest w dzienniku programu.
To nie jest kod połączenia. Wygląda on tak: 8767:siab_…
Przeglądarka nie zezwoliła na połączenie. Naciśnij „Połącz” jeszcze raz i wyraź zgodę.
Kod połączenia
W programie: Ustawienia, „Rozszerzenie przeglądarki”, „Kopiuj”.
Połącz
Rozłącz
Połączono z wersją $1
Czas gry
Uruchom wszystkie
Zatrzymaj wszystkie
Teraz działa
Nic nie działa.
Gotowe za
Wczytaj bibliotekę ponownie
Ustawienia
Gdzie
Na stronach gier w sklepie
Na stronach społeczności i kart kolekcjonerskich
Małe znaczniki na obrazkach w listach i wyszukiwarce
Co jest pokazywane
Pasek postępu
Przycisk uruchamiania i zatrzymywania
Czy gra jest na darmowej liście
Zaawansowane
Miejsce ramki
Na stronie
Prawy dolny róg
Lewy dolny róg
Ukryj ramkę po osiągnięciu celu
Pytaj przed zatrzymaniem
Pytaj program co … sekund
Liczba na ikonie
Działające gry
Gry jeszcze otwarte
Brak
Znaczniki w listach dla
Wszystkich gier
Nieukończonych gier
Na pewno zatrzymać?
Wstrzymano
Zapisano
Cena
Najniższa cena
Najniższa widziana tutaj od $1
Teraz w najniższej cenie
$1 powyżej najniższej ceny
Cena i najniższa cena w sklepie
Ceny także dla gier, które masz
Wyróżniaj do … % powyżej najniższej ceny
Na rynku
Dostajesz po opłatach
Masz
Ostatnie 30 dni
Ostatni rok
Zakres w ostatnim roku
Sprzedane w 24 godziny
Przedmioty w twoim ekwipunku
Wartość po opłatach
Przedmioty bez ceny
Program czyta karty…
Steam chce przerwy. Dalej za $1 min.
Steam chce przerwy. Spróbuj ponownie za kilka minut.
Program nie jest zalogowany na stronie Steam.
Steam nie podaje dla tej gry odznaki z kartami.
Pobierz ceny kart
Brakuje do poziomu $1
niczego, masz wszystkie karty
Brakuje aż do poziomu $1
Karty, których nikt teraz nie sprzedaje
Brakujące karty
Otwórz stronę zakupu Steam
Wartość rynkowa przedmiotu, którego strona jest otwarta
Małe znaczniki z wartością na przedmiotach na rynku i w ekwipunku
Wartość twojego ekwipunku na stronie ekwipunku
Ile kosztują brakujące karty, na stronach odznak
Kwota na znacznikach
Ile dostajesz po opłatach
Ile płaci kupujący
Znaczniki dopiero od tej kwoty
Dialekty""",
    "ru": """Показывает на страницах Steam, что Steam Idle Automation на вашем ПК знает об игре, и запускает или останавливает её.
Запущена
Ждёт
Цель достигнута
Исключена
Часы
Достижения
Запустить
Остановить
В вашем бесплатном списке, ещё не добавлена
Добавлена через ваш бесплатный список
Ещё не подключено. Щёлкните значок расширения вверху браузера.
Программа не отвечает. Открыта ли она и включено ли расширение для браузера в её настройках?
Неверный ключ. Скопируйте код подключения из программы ещё раз.
Слишком много неверных ключей. Подождите минуту.
Программа разрешает расширению только смотреть. Это можно изменить в её настройках.
Вы исключили эту игру в программе.
В библиотеке программы нет этой игры.
Не получилось. Подробности в журнале программы.
Это не код подключения. Он выглядит так: 8767:siab_…
Браузер не разрешил подключение. Нажмите «Подключить» ещё раз и согласитесь.
Код подключения
В программе: Настройки, «Расширение для браузера», «Копировать».
Подключить
Отключить
Подключено к версии $1
Время в игре
Запустить все
Остановить все
Сейчас запущено
Ничего не запущено.
Готово через
Обновить библиотеку
Настройки
Где
На страницах игр в магазине
На страницах сообщества и коллекционных карточек
Маленькие метки на картинках в списках и поиске
Что показывать
Полоса прогресса
Кнопка запуска и остановки
Есть ли игра в бесплатном списке
Дополнительно
Место блока
На странице
Правый нижний угол
Левый нижний угол
Скрывать блок, когда цель достигнута
Спрашивать перед остановкой
Опрашивать программу каждые … секунд
Число на значке
Запущенные игры
Ещё не готовые игры
Нет
Метки в списках для
Всех игр
Незавершённых игр
Точно остановить?
Пауза
Сохранено
Цена
Самая низкая цена
Самая низкая, замеченная здесь с $1
Сейчас по самой низкой цене
на $1 выше самой низкой цены
Цена и самая низкая цена в магазине
Цены и для игр, которые у вас есть
Выделять до … % выше самой низкой цены
На торговой площадке
Вы получите после комиссии
У вас есть
За 30 дней
За год
Разброс за год
Продано за 24 часа
Предметов в вашем инвентаре
Стоимость после комиссии
Предметов без цены
Программа читает карточки…
Steam просит паузу. Продолжение через $1 мин.
Steam просит паузу. Попробуйте снова через несколько минут.
Программа не вошла на сайт Steam.
Steam не показывает для этой игры значка с карточками.
Узнать цены карточек
Не хватает до уровня $1
ничего, у вас есть все карточки
Не хватает вплоть до уровня $1
Карточки, которые сейчас никто не продаёт
Недостающие карточки
Открыть страницу покупки Steam
Рыночная стоимость предмета, страница которого открыта
Маленькие метки со стоимостью на предметах площадки и инвентаря
Стоимость вашего инвентаря на странице инвентаря
Сколько стоят недостающие карточки, на страницах значков
Сумма на метках
Сколько вы получите после комиссии
Сколько платит покупатель
Метки только от этой суммы
Диалекты""",
    "uk": """Показує на сторінках Steam, що Steam Idle Automation на вашому ПК знає про гру, і запускає або зупиняє її.
Запущена
Чекає
Ціль досягнута
Виключена
Години
Досягнення
Запустити
Зупинити
У вашому безкоштовному списку, ще не додана
Додана через ваш безкоштовний список
Ще не підключено. Клацніть значок розширення вгорі браузера.
Програма не відповідає. Чи вона відкрита і чи ввімкнено розширення для браузера в її налаштуваннях?
Неправильний ключ. Скопіюйте код підключення з програми ще раз.
Забагато неправильних ключів. Зачекайте хвилину.
Програма дозволяє розширенню лише дивитися. Це можна змінити в її налаштуваннях.
Ви виключили цю гру в програмі.
У бібліотеці програми немає цієї гри.
Не вийшло. Докладніше в журналі програми.
Це не код підключення. Він виглядає так: 8767:siab_…
Браузер не дозволив підключення. Натисніть «Підключити» ще раз і погодьтеся.
Код підключення
У програмі: Налаштування, «Розширення для браузера», «Копіювати».
Підключити
Відключити
Підключено до версії $1
Час у грі
Запустити всі
Зупинити всі
Зараз запущено
Нічого не запущено.
Готово через
Оновити бібліотеку
Налаштування
Де
На сторінках ігор у крамниці
На сторінках спільноти й колекційних карток
Маленькі позначки на картинках у списках і пошуку
Що показувати
Смуга прогресу
Кнопка запуску й зупинки
Чи є гра в безкоштовному списку
Додатково
Місце блока
На сторінці
Правий нижній кут
Лівий нижній кут
Ховати блок, коли ціль досягнута
Питати перед зупинкою
Опитувати програму кожні … секунд
Число на значку
Запущені ігри
Ще не готові ігри
Немає
Позначки в списках для
Усіх ігор
Незавершених ігор
Справді зупинити?
Пауза
Збережено
Ціна
Найнижча ціна
Найнижча, помічена тут з $1
Зараз за найнижчою ціною
на $1 вище за найнижчу ціну
Ціна та найнижча ціна в крамниці
Ціни й для ігор, які у вас є
Виділяти до … % вище за найнижчу ціну
На торговому майданчику
Ви отримаєте після комісії
У вас є
За 30 днів
За рік
Розкид за рік
Продано за 24 години
Предметів у вашому інвентарі
Вартість після комісії
Предметів без ціни
Програма читає картки…
Steam просить паузу. Продовження за $1 хв.
Steam просить паузу. Спробуйте знову за кілька хвилин.
Програма не увійшла на сайт Steam.
Steam не показує для цієї гри значка з картками.
Дізнатися ціни карток
Бракує до рівня $1
нічого, у вас є всі картки
Бракує аж до рівня $1
Картки, які зараз ніхто не продає
Відсутні картки
Відкрити сторінку покупки Steam
Ринкова вартість предмета, сторінку якого відкрито
Маленькі позначки з вартістю на предметах майданчика та інвентарю
Вартість вашого інвентарю на сторінці інвентарю
Скільки коштують відсутні картки, на сторінках значків
Сума на позначках
Скільки ви отримаєте після комісії
Скільки платить покупець
Позначки лише від цієї суми
Діалекти""",
    "tr": """Steam sayfalarında, PC'nizdeki Steam Idle Automation'ın bir oyun hakkında bildiklerini gösterir; oyunu başlatır veya durdurur.
Çalışıyor
Bekliyor
Hedefe ulaşıldı
Hariç tutuldu
Saat
Başarımlar
Başlat
Durdur
Ücretsiz listenizde, henüz eklenmedi
Ücretsiz listenizle eklendi
Henüz bağlı değil. Tarayıcının üstündeki uzantı simgesine tıklayın.
Program yanıt vermiyor. Açık mı ve ayarlarında tarayıcı uzantısı etkin mi?
Anahtar yanlış. Bağlantı kodunu programdan yeniden kopyalayın.
Çok fazla yanlış anahtar. Bir dakika bekleyin.
Program uzantının yalnızca bakmasına izin veriyor. Bunu programın ayarlarından değiştirebilirsiniz.
Bu oyunu programda hariç tuttunuz.
Bu oyun programın kütüphanesinde yok.
Olmadı. Programın günlüğünde daha fazlası yazıyor.
Bu bir bağlantı kodu değil. Şuna benzer: 8767:siab_…
Tarayıcı bağlantıya izin vermedi. Yeniden “Bağlan”a basıp onaylayın.
Bağlantı kodu
Programda: Ayarlar, “Tarayıcı uzantısı”, “Kopyala”.
Bağlan
Bağlantıyı kes
$1 sürümüne bağlı
Oynama süresi
Tümünü başlat
Tümünü durdur
Şu an çalışan
Hiçbir şey çalışmıyor.
Bitmesine
Kütüphaneyi yenile
Ayarlar
Nerede
Mağazadaki oyun sayfalarında
Topluluk ve takas kartı sayfalarında
Listelerde ve aramada resimlerin üstünde küçük işaretler
Ne gösterilsin
İlerleme çubuğu
Başlatma ve durdurma düğmesi
Oyunun ücretsiz listede olup olmadığı
Gelişmiş
Kutunun yeri
Sayfanın içinde
Sağ alt köşe
Sol alt köşe
Hedefe ulaşınca kutuyu gizle
Durdurmadan önce sor
Programa … saniyede bir sor
Simgedeki sayı
Çalışan oyunlar
Bitmemiş oyunlar
Yok
Listelerde işaret
Tüm oyunlar
Bitmemiş oyunlar
Gerçekten durdurulsun mu?
Duraklatıldı
Kaydedildi
Fiyat
En düşük fiyat
Burada görülen en düşük fiyat ($1 tarihinden beri)
Şu anda en düşük fiyatında
En düşük fiyatın $1 üzerinde
Mağazada fiyat ve en düşük fiyat
Sahip olduğunuz oyunlarda da fiyatlar
En düşük fiyatın en çok % … üzerindeyse vurgula
Pazarda
Kesintilerden sonra alacağın
Sende olan
Son 30 gün
Son bir yıl
Son bir yıldaki aralık
24 saatte satılan
Envanterindeki eşyalar
Kesintilerden sonraki değer
Fiyatı olmayan eşyalar
Program kartları okuyor…
Steam ara istiyor. $1 dk sonra devam edecek.
Steam ara istiyor. Birkaç dakika sonra yeniden dene.
Program Steam'in web sitesinde oturum açmamış.
Steam bu oyun için kartlı bir rozet göstermiyor.
Kart fiyatlarını al
Seviye $1 için eksik
hiçbir şey, bütün kartlar sende
Seviye $1 dahil eksik
Şu anda kimsenin satmadığı kartlar
Eksik kartlar
Steam'in satın alma sayfasını aç
Sayfası açık olan eşyanın pazar değeri
Pazardaki ve envanterdeki eşyalarda değeri gösteren küçük işaretler
Envanter sayfasında envanterinin değeri
Rozet sayfalarında eksik kartların fiyatı
İşaretlerdeki tutar
Kesintilerden sonra alacağın
Alıcının ödediği
İşaretler yalnızca bu tutardan itibaren
Lehçeler""",
    "ja": """PC の Steam Idle Automation が知っているゲームの状況を Steam のページに表示し、開始・停止もできます。
実行中
待機中
目標達成
除外中
時間
実績
開始
停止
無料リストにあり、まだ追加されていません
無料リストから追加済み
まだ接続されていません。ブラウザー上部の拡張機能のアイコンをクリックしてください。
プログラムが応答しません。起動していますか？設定でブラウザー拡張機能はオンですか？
キーが違います。プログラムから接続コードをもう一度コピーしてください。
間違ったキーが多すぎます。1 分待ってください。
プログラムは拡張機能に閲覧だけを許可しています。プログラムの設定で変更できます。
このゲームはプログラムで除外されています。
このゲームはプログラムのライブラリにありません。
うまくいきませんでした。詳しくはプログラムのログをご覧ください。
これは接続コードではありません。8767:siab_… のような形です
ブラウザーが接続を許可していません。もう一度「接続」を押して許可してください。
接続コード
プログラムの「設定」→「ブラウザー拡張機能」→「コピー」。
接続
切断
バージョン $1 に接続済み
プレイ時間
すべて開始
すべて停止
実行中のゲーム
何も実行されていません。
完了まで
ライブラリを再読み込み
設定
場所
ストアのゲームページ
コミュニティとトレーディングカードのページ
リストや検索の画像に小さな印
表示する内容
進行状況バー
開始・停止ボタン
無料リストにあるかどうか
詳細設定
ボックスの位置
ページ内
右下の隅
左下の隅
目標を達成したらボックスを隠す
停止する前に確認する
プログラムに問い合わせる間隔（秒）
アイコンの数字
実行中のゲーム
未完了のゲーム
なし
リストで印を付けるゲーム
すべてのゲーム
未完了のゲーム
本当に停止しますか？
一時停止中
保存しました
価格
過去最安値
ここで確認した最安値（$1 以降）
現在、過去最安値です
過去最安値より $1 高い
ストアで価格と過去最安値
所有しているゲームにも価格を表示
過去最安値の … % 増しまでを強調表示
マーケット価格
手数料を引いた受取額
所持数
過去30日
過去1年
過去1年の価格帯
24時間の販売数
インベントリのアイテム数
手数料を引いた価値
価格のないアイテム
プログラムがカードを読み込んでいます…
Steamが休憩を求めています。$1分後に再開します。
Steamが休憩を求めています。数分後にもう一度お試しください。
プログラムがSteamのウェブサイトにサインインしていません。
Steamにはこのゲームのカード付きバッジがありません。
カードの価格を取得
レベル$1に足りない分
なし、カードは全部そろっています
レベル$1までに足りない分
今は誰も売っていないカード
足りないカード
Steamの購入ページを開く
開いているページのアイテムの市場価値
マーケットとインベントリのアイテムに価値を示す小さな印
インベントリページにインベントリの価値
バッジページに足りないカードの費用
印に表示する金額
手数料を引いた受取額
購入者が払う金額
この金額以上だけに印を付ける
方言""",
    "zh_CN": """在 Steam 页面上显示你电脑中的 Steam Idle Automation 所掌握的游戏情况，并可启动或停止它。
运行中
等待中
已达目标
已排除
时长
成就
启动
停止
在你的免费列表中，尚未添加
已通过你的免费列表添加
尚未连接。请点击浏览器顶部的扩展图标。
程序没有响应。它打开了吗？其设置中的浏览器扩展是否已开启？
密钥不正确。请从程序中重新复制连接代码。
错误密钥太多。请等待一分钟。
程序只允许扩展查看。你可以在程序设置中更改。
你已在程序中排除此游戏。
程序的库中没有此游戏。
没有成功。程序日志中有更多信息。
这不是连接代码。它的样子是 8767:siab_…
浏览器未允许连接。请再次点击“连接”并同意。
连接代码
在程序中：设置，“浏览器扩展”，“复制”。
连接
断开
已连接到版本 $1
游戏时间
全部启动
全部停止
正在运行
没有正在运行的游戏。
剩余时间
重新加载库
设置
位置
商店的游戏页面
社区和集换式卡牌页面
列表和搜索图片上的小标记
显示内容
进度条
启动和停止按钮
游戏是否在免费列表中
高级
方框位置
页面内
右下角
左下角
达到目标后隐藏方框
停止前询问
每隔多少秒询问程序
图标上的数字
运行中的游戏
未完成的游戏
无
列表标记适用于
所有游戏
未完成的游戏
确定要停止吗？
已暂停
已保存
价格
历史最低价
自 $1 起在此见过的最低价
目前是历史最低价
比历史最低价高 $1
商店中的价格和历史最低价
已拥有的游戏也显示价格
高出历史最低价不超过 … % 时突出显示
市场价格
扣除手续费后你得到
你拥有
最近 30 天
最近一年
最近一年的价格区间
24 小时内售出
你库存中的物品
扣除手续费后的价值
没有价格的物品
程序正在读取卡牌……
Steam 需要休息一下，$1 分钟后继续。
Steam 需要休息一下，请几分钟后再试。
程序没有登录 Steam 网站。
Steam 没有列出这款游戏的卡牌徽章。
获取卡牌价格
升到 $1 级还缺
不缺，你已有全部卡牌
一直到 $1 级还缺
目前没有人出售的卡牌
缺少的卡牌
打开 Steam 的购买页面
当前打开页面的物品的市场价值
在市场和库存的物品上用小标记显示价值
在库存页面显示你的库存价值
在徽章页面显示缺少的卡牌要多少钱
标记上的金额
扣除手续费后你得到的
买家支付的
只在达到此金额时显示标记
方言""",
    "zh_TW": """在 Steam 頁面上顯示你電腦中的 Steam Idle Automation 所掌握的遊戲情況，並可啟動或停止它。
執行中
等待中
已達目標
已排除
時數
成就
啟動
停止
在你的免費清單中，尚未加入
已透過你的免費清單加入
尚未連線。請點擊瀏覽器頂端的擴充功能圖示。
程式沒有回應。它開啟了嗎？其設定中的瀏覽器擴充功能是否已開啟？
金鑰不正確。請從程式中重新複製連線代碼。
錯誤金鑰太多。請等待一分鐘。
程式只允許擴充功能查看。你可以在程式設定中更改。
你已在程式中排除此遊戲。
程式的收藏庫中沒有此遊戲。
沒有成功。程式記錄中有更多資訊。
這不是連線代碼。它的樣子是 8767:siab_…
瀏覽器未允許連線。請再次按下「連線」並同意。
連線代碼
在程式中：設定，「瀏覽器擴充功能」，「複製」。
連線
中斷連線
已連線到版本 $1
遊戲時間
全部啟動
全部停止
正在執行
沒有正在執行的遊戲。
剩餘時間
重新載入收藏庫
設定
位置
商店的遊戲頁面
社群和交換卡片頁面
清單和搜尋圖片上的小標記
顯示內容
進度列
啟動和停止按鈕
遊戲是否在免費清單中
進階
方框位置
頁面內
右下角
左下角
達到目標後隱藏方框
停止前詢問
每隔多少秒詢問程式
圖示上的數字
執行中的遊戲
未完成的遊戲
無
清單標記適用於
所有遊戲
未完成的遊戲
確定要停止嗎？
已暫停
已儲存
價格
歷史最低價
自 $1 起在此見過的最低價
目前是歷史最低價
比歷史最低價高 $1
商店中的價格和歷史最低價
已擁有的遊戲也顯示價格
高出歷史最低價不超過 … % 時醒目顯示
市集價格
扣除手續費後你得到
你擁有
最近 30 天
最近一年
最近一年的價格區間
24 小時內售出
你物品庫中的物品
扣除手續費後的價值
沒有價格的物品
程式正在讀取卡片……
Steam 需要休息一下，$1 分鐘後繼續。
Steam 需要休息一下，請幾分鐘後再試。
程式沒有登入 Steam 網站。
Steam 沒有列出這款遊戲的卡片徽章。
取得卡片價格
升到 $1 級還缺
不缺，你已有全部卡片
一直到 $1 級還缺
目前沒有人出售的卡片
缺少的卡片
開啟 Steam 的購買頁面
目前開啟頁面的物品的市場價值
在市集和物品庫的物品上用小標記顯示價值
在物品庫頁面顯示你的物品庫價值
在徽章頁面顯示缺少的卡片要多少錢
標記上的金額
扣除手續費後你得到的
買家支付的
只在達到此金額時顯示標記
方言""",
    "ko": """PC의 Steam Idle Automation이 게임에 대해 아는 내용을 Steam 페이지에 보여 주고, 게임을 시작하거나 중지합니다.
실행 중
대기 중
목표 달성
제외됨
시간
도전 과제
시작
중지
무료 목록에 있음, 아직 추가되지 않음
무료 목록으로 추가됨
아직 연결되지 않았습니다. 브라우저 위쪽의 확장 프로그램 아이콘을 클릭하세요.
프로그램이 응답하지 않습니다. 열려 있나요? 설정에서 브라우저 확장 프로그램이 켜져 있나요?
키가 잘못되었습니다. 프로그램에서 연결 코드를 다시 복사하세요.
잘못된 키가 너무 많습니다. 1분 기다리세요.
프로그램이 확장 프로그램에 보기만 허용합니다. 프로그램 설정에서 바꿀 수 있습니다.
프로그램에서 이 게임을 제외했습니다.
프로그램의 라이브러리에 이 게임이 없습니다.
실패했습니다. 프로그램 로그에 자세한 내용이 있습니다.
연결 코드가 아닙니다. 8767:siab_… 형태입니다
브라우저가 연결을 허용하지 않았습니다. ‘연결’을 다시 누르고 동의하세요.
연결 코드
프로그램에서: 설정, ‘브라우저 확장 프로그램’, ‘복사’.
연결
연결 해제
버전 $1에 연결됨
플레이 시간
모두 시작
모두 중지
지금 실행 중
실행 중인 게임이 없습니다.
완료까지
라이브러리 다시 불러오기
설정
위치
상점의 게임 페이지
커뮤니티 및 트레이딩 카드 페이지
목록과 검색의 그림에 작은 표시
표시할 내용
진행률 막대
시작 및 중지 버튼
무료 목록에 있는지 여부
고급
상자 위치
페이지 안
오른쪽 아래 모서리
왼쪽 아래 모서리
목표를 달성하면 상자 숨기기
중지하기 전에 묻기
프로그램에 묻는 간격(초)
아이콘의 숫자
실행 중인 게임
아직 남은 게임
없음
목록 표시 대상
모든 게임
끝나지 않은 게임
정말 중지할까요?
일시 중지됨
저장됨
가격
역대 최저가
$1부터 여기서 본 최저가
지금이 역대 최저가
역대 최저가보다 $1 비쌈
상점에서 가격과 역대 최저가
보유한 게임에도 가격 표시
역대 최저가보다 … % 높은 가격까지 강조
장터 가격
수수료를 뺀 수령액
보유 수
최근 30일
최근 1년
최근 1년 가격 범위
24시간 판매 수
내 보관함의 아이템 수
수수료를 뺀 가치
가격이 없는 아이템
프로그램이 카드를 읽는 중…
Steam이 잠시 쉬기를 원합니다. $1분 뒤에 계속합니다.
Steam이 잠시 쉬기를 원합니다. 몇 분 뒤에 다시 시도하세요.
프로그램이 Steam 웹사이트에 로그인되어 있지 않습니다.
Steam에 이 게임의 카드 배지가 없습니다.
카드 가격 가져오기
레벨 $1까지 부족한 카드
없음, 카드를 모두 가지고 있습니다
최대 레벨 $1까지 부족한 카드
지금 아무도 팔지 않는 카드
부족한 카드
Steam 구매 페이지 열기
열려 있는 페이지의 아이템 장터 가치
장터와 보관함 아이템에 가치를 보여 주는 작은 표시
보관함 페이지에 내 보관함의 가치
배지 페이지에 부족한 카드의 비용
표시에 보일 금액
수수료를 뺀 수령액
구매자가 내는 금액
이 금액부터만 표시
방언""",
    "ar": """تعرض على صفحات Steam ما يعرفه Steam Idle Automation على حاسوبك عن اللعبة، وتشغّلها أو توقفها.
تعمل
تنتظر
تحقق الهدف
مستبعدة
الساعات
الإنجازات
تشغيل
إيقاف
في قائمتك المجانية، لم تُضف بعد
أُضيفت عبر قائمتك المجانية
غير متصلة بعد. انقر أيقونة الإضافة أعلى المتصفح.
البرنامج لا يجيب. هل هو مفتوح، وهل إضافة المتصفح مفعّلة في إعداداته؟
المفتاح خاطئ. انسخ رمز الاتصال من البرنامج مرة أخرى.
مفاتيح خاطئة كثيرة. انتظر دقيقة.
يسمح البرنامج للإضافة بالمشاهدة فقط. يمكنك تغيير ذلك في إعداداته.
لقد استبعدت هذه اللعبة في البرنامج.
هذه اللعبة ليست في مكتبة البرنامج.
لم ينجح ذلك. سجل البرنامج يوضح المزيد.
هذا ليس رمز اتصال. شكله هكذا: 8767:siab_…
لم يسمح المتصفح بالاتصال. اضغط «اتصال» مرة أخرى ووافق.
رمز الاتصال
في البرنامج: الإعدادات، «إضافة المتصفح»، «نسخ».
اتصال
قطع الاتصال
متصلة بالإصدار $1
وقت اللعب
تشغيل الكل
إيقاف الكل
تعمل الآن
لا شيء يعمل.
تنتهي خلال
إعادة تحميل المكتبة
الإعدادات
أين
في صفحات الألعاب في المتجر
في صفحات المجتمع وبطاقات التبادل
علامات صغيرة على الصور في القوائم والبحث
ما يُعرض
شريط التقدم
زر التشغيل والإيقاف
هل اللعبة في القائمة المجانية
متقدم
مكان المربع
داخل الصفحة
الزاوية السفلية اليمنى
الزاوية السفلية اليسرى
إخفاء المربع عند تحقق الهدف
السؤال قبل الإيقاف
سؤال البرنامج كل … ثانية
الرقم على الأيقونة
الألعاب العاملة
الألعاب المتبقية
بلا
العلامات في القوائم لـ
كل الألعاب
الألعاب غير المنتهية
هل تريد الإيقاف حقًا؟
متوقف مؤقتًا
حُفظ
السعر
أدنى سعر
أدنى سعر شوهد هنا منذ $1
الآن بأدنى سعر
أعلى من أدنى سعر بمقدار $1
السعر وأدنى سعر في المتجر
الأسعار أيضًا للألعاب التي تملكها
تمييز حتى … % فوق أدنى سعر
في السوق
تحصل بعد الرسوم على
لديك
آخر 30 يومًا
آخر سنة
النطاق في آخر سنة
بيع خلال 24 ساعة
العناصر في مخزونك
القيمة بعد الرسوم
عناصر بلا سعر
البرنامج يقرأ البطاقات…
يريد Steam استراحة. نتابع بعد $1 دقيقة.
يريد Steam استراحة. حاول مرة أخرى بعد بضع دقائق.
البرنامج غير مسجل الدخول في موقع Steam.
لا يذكر Steam شارة ببطاقات لهذه اللعبة.
جلب أسعار البطاقات
الناقص للمستوى $1
لا شيء، لديك كل البطاقات
الناقص حتى المستوى $1
بطاقات لا يبيعها أحد الآن
البطاقات الناقصة
فتح صفحة الشراء في Steam
القيمة السوقية للعنصر المفتوحة صفحته
علامات صغيرة بالقيمة على عناصر السوق والمخزون
قيمة مخزونك في صفحة المخزون
تكلفة البطاقات الناقصة في صفحات الشارات
المبلغ على العلامات
ما تحصل عليه بعد الرسوم
ما يدفعه المشتري
العلامات بدءًا من هذا المبلغ فقط
اللهجات""",
    "hi": """Steam के पेजों पर दिखाता है कि आपके PC का Steam Idle Automation किसी गेम के बारे में क्या जानता है, और उसे शुरू या बंद करता है।
चल रहा है
इंतज़ार में
लक्ष्य पूरा
छोड़ा गया
घंटे
उपलब्धियाँ
शुरू करें
बंद करें
आपकी मुफ़्त सूची में, अभी जोड़ा नहीं गया
आपकी मुफ़्त सूची से जोड़ा गया
अभी कनेक्ट नहीं है। ब्राउज़र में ऊपर एक्सटेंशन के आइकन पर क्लिक करें।
प्रोग्राम जवाब नहीं दे रहा। क्या वह खुला है, और क्या उसकी सेटिंग में ब्राउज़र एक्सटेंशन चालू है?
कुंजी गलत है। प्रोग्राम से कनेक्शन कोड फिर से कॉपी करें।
बहुत सारी गलत कुंजियाँ। एक मिनट रुकें।
प्रोग्राम एक्सटेंशन को केवल देखने देता है। आप इसे उसकी सेटिंग में बदल सकते हैं।
आपने इस गेम को प्रोग्राम में छोड़ रखा है।
यह गेम प्रोग्राम की लाइब्रेरी में नहीं है।
यह नहीं हो पाया। प्रोग्राम के लॉग में और जानकारी है।
यह कनेक्शन कोड नहीं है। वह 8767:siab_… जैसा दिखता है
ब्राउज़र ने कनेक्शन की अनुमति नहीं दी। “कनेक्ट करें” फिर दबाएँ और सहमति दें।
कनेक्शन कोड
प्रोग्राम में: सेटिंग्स, “ब्राउज़र एक्सटेंशन”, “कॉपी करें”।
कनेक्ट करें
डिस्कनेक्ट करें
संस्करण $1 से कनेक्ट है
खेलने का समय
सभी शुरू करें
सभी बंद करें
अभी चल रहे हैं
कुछ नहीं चल रहा।
पूरा होने में
लाइब्रेरी फिर से लोड करें
सेटिंग्स
कहाँ
स्टोर के गेम पेजों पर
कम्युनिटी और ट्रेडिंग कार्ड पेजों पर
सूचियों और खोज में चित्रों पर छोटे निशान
क्या दिखाया जाए
प्रगति पट्टी
शुरू और बंद करने का बटन
गेम मुफ़्त सूची में है या नहीं
उन्नत
बॉक्स की जगह
पेज के अंदर
नीचे दायाँ कोना
नीचे बायाँ कोना
लक्ष्य पूरा होने पर बॉक्स छिपाएँ
बंद करने से पहले पूछें
हर … सेकंड में प्रोग्राम से पूछें
आइकन पर संख्या
चल रहे गेम
बाकी गेम
कोई नहीं
सूचियों में निशान
सभी गेम
अधूरे गेम
सच में बंद करें?
रुका हुआ
सहेजा गया
कीमत
सबसे कम कीमत
$1 से यहाँ देखी गई सबसे कम कीमत
अभी सबसे कम कीमत पर
सबसे कम कीमत से $1 ज़्यादा
स्टोर में कीमत और सबसे कम कीमत
आपके पास मौजूद गेम की भी कीमतें
सबसे कम कीमत से … % ऊपर तक हाइलाइट करें
मार्केट में
फ़ीस के बाद आपको मिलेगा
आपके पास हैं
पिछले 30 दिन
पिछला साल
पिछले साल की रेंज
24 घंटे में बिके
आपकी इन्वेंटरी में आइटम
फ़ीस के बाद कीमत
बिना कीमत वाले आइटम
प्रोग्राम कार्ड पढ़ रहा है…
Steam थोड़ा रुकना चाहता है। $1 मिनट में आगे बढ़ेगा।
Steam थोड़ा रुकना चाहता है। कुछ मिनट बाद फिर कोशिश करें।
प्रोग्राम Steam की वेबसाइट पर साइन इन नहीं है।
Steam इस गेम के लिए कार्ड वाला कोई बैज नहीं दिखाता।
कार्ड की कीमतें लाएँ
लेवल $1 के लिए कमी
कुछ नहीं, आपके पास सभी कार्ड हैं
लेवल $1 तक की कमी
कार्ड जो अभी कोई नहीं बेच रहा
कम पड़ रहे कार्ड
Steam का खरीद पेज खोलें
खुले पेज वाले आइटम की मार्केट कीमत
मार्केट और इन्वेंटरी के आइटम पर कीमत के छोटे निशान
इन्वेंटरी पेज पर आपकी इन्वेंटरी की कीमत
बैज पेज पर कम पड़ रहे कार्ड का खर्च
निशानों पर रकम
फ़ीस के बाद आपको जो मिलेगा
खरीदार जो देता है
निशान सिर्फ़ इस रकम से
बोलियाँ""",
    "id": """Menampilkan di Steam apa yang diketahui Steam Idle Automation di PC-mu tentang sebuah game, dan memulai atau menghentikannya.
Berjalan
Menunggu
Target tercapai
Dikecualikan
Jam
Pencapaian
Mulai
Hentikan
Ada di daftar gratismu, belum ditambahkan
Ditambahkan lewat daftar gratismu
Belum terhubung. Klik ikon ekstensi di bagian atas browser.
Program tidak menjawab. Apakah terbuka, dan apakah ekstensi browser aktif di pengaturannya?
Kuncinya salah. Salin lagi kode koneksi dari program.
Terlalu banyak kunci salah. Tunggu satu menit.
Program hanya mengizinkan ekstensi melihat. Kamu bisa mengubahnya di pengaturannya.
Kamu mengecualikan game ini di program.
Program tidak punya game ini di pustakanya.
Itu tidak berhasil. Log program menjelaskan lebih banyak.
Itu bukan kode koneksi. Bentuknya seperti 8767:siab_…
Browser belum mengizinkan koneksinya. Tekan “Hubungkan” lagi dan setujui.
Kode koneksi
Di program: Pengaturan, “Ekstensi browser”, “Salin”.
Hubungkan
Putuskan
Terhubung dengan versi $1
Waktu bermain
Mulai semua
Hentikan semua
Sedang berjalan
Tidak ada yang berjalan.
Selesai dalam
Muat ulang pustaka
Pengaturan
Di mana
Di halaman game di toko
Di halaman komunitas dan kartu trading
Tanda kecil pada gambar di daftar dan di pencarian
Yang ditampilkan
Batang kemajuan
Tombol untuk mulai dan berhenti
Apakah game ada di daftar gratis
Lanjutan
Tempat kotaknya
Di dalam halaman
Sudut kanan bawah
Sudut kiri bawah
Sembunyikan kotak saat target tercapai
Tanya sebelum menghentikan
Tanya program setiap … detik
Angka di ikon
Game yang berjalan
Game yang belum selesai
Tidak ada
Tanda di daftar untuk
Semua game
Game yang belum selesai
Yakin hentikan?
Dijeda
Tersimpan
Harga
Harga terendah
Terendah yang terlihat di sini sejak $1
Sekarang di harga terendahnya
$1 di atas harga terendah
Harga dan harga terendah di toko
Harga juga untuk game yang kamu miliki
Sorot sampai … % di atas harga terendah
Di pasar
Kamu terima setelah biaya
Kamu punya
30 hari terakhir
Setahun terakhir
Kisaran setahun terakhir
Terjual dalam 24 jam
Item di inventarismu
Nilai setelah biaya
Item tanpa harga
Program sedang membaca kartunya …
Steam minta jeda. Lanjut lagi dalam $1 mnt.
Steam minta jeda. Coba lagi beberapa menit lagi.
Program tidak masuk ke situs web Steam.
Steam tidak punya lencana dengan kartu untuk game ini.
Ambil harga kartu
Kurang untuk level $1
tidak ada, kamu punya semua kartunya
Kurang sampai level $1
Kartu yang saat ini tidak dijual siapa pun
Kartu yang kurang
Buka halaman pembelian Steam
Nilai pasar item yang halamannya terbuka
Tanda kecil berisi nilai pada item di pasar dan inventaris
Nilai inventarismu di halaman inventaris
Biaya kartu yang kurang di halaman lencana
Jumlah pada tanda
Yang kamu terima setelah biaya
Yang dibayar pembeli
Tanda hanya mulai dari jumlah ini
Dialek""",
    "vi": """Cho thấy trên trang Steam những gì Steam Idle Automation trên PC của bạn biết về một game, và chạy hoặc dừng nó.
Đang chạy
Đang chờ
Đã đạt mục tiêu
Bị loại trừ
Giờ
Thành tựu
Chạy
Dừng
Nằm trong danh sách miễn phí của bạn, chưa được thêm
Đã thêm qua danh sách miễn phí của bạn
Chưa kết nối. Hãy bấm vào biểu tượng của tiện ích ở phía trên trình duyệt.
Chương trình không trả lời. Nó có đang mở không, và tiện ích trình duyệt có được bật trong cài đặt của nó không?
Khóa sai. Hãy chép lại mã kết nối từ chương trình.
Quá nhiều khóa sai. Hãy chờ một phút.
Chương trình chỉ cho tiện ích xem. Bạn có thể đổi điều đó trong cài đặt của nó.
Bạn đã loại trừ game này trong chương trình.
Chương trình không có game này trong thư viện.
Không thành công. Nhật ký của chương trình nói rõ hơn.
Đó không phải mã kết nối. Nó trông giống 8767:siab_…
Trình duyệt không cho phép kết nối. Hãy bấm “Kết nối” lần nữa và đồng ý.
Mã kết nối
Trong chương trình: Cài đặt, “Tiện ích trình duyệt”, “Chép”.
Kết nối
Ngắt kết nối
Đã kết nối với phiên bản $1
Thời gian chơi
Chạy tất cả
Dừng tất cả
Đang chạy
Không có gì đang chạy.
Xong sau
Tải lại thư viện
Cài đặt
Ở đâu
Trên trang game trong cửa hàng
Trên trang cộng đồng và trang thẻ bài
Dấu nhỏ trên ảnh trong danh sách và khi tìm kiếm
Hiện những gì
Thanh tiến độ
Nút chạy và dừng
Game có nằm trong danh sách miễn phí không
Nâng cao
Vị trí của khung
Trong trang
Góc dưới bên phải
Góc dưới bên trái
Ẩn khung khi đã đạt mục tiêu
Hỏi trước khi dừng
Hỏi chương trình mỗi … giây
Con số trên biểu tượng
Game đang chạy
Game còn lại
Không có
Dấu trong danh sách cho
Mọi game
Game chưa xong
Thật sự dừng?
Tạm dừng
Đã lưu
Giá
Giá thấp nhất
Giá thấp nhất thấy ở đây từ $1
Hiện đang ở giá thấp nhất
cao hơn giá thấp nhất $1
Giá và giá thấp nhất trong cửa hàng
Cả giá của game bạn đã có
Tô nổi đến … % trên giá thấp nhất
Trên chợ
Bạn nhận sau phí
Bạn có
30 ngày gần nhất
Một năm qua
Khoảng giá trong một năm qua
Đã bán trong 24 giờ
Vật phẩm trong kho đồ của bạn
Giá trị sau phí
Vật phẩm chưa có giá
Chương trình đang đọc thẻ …
Steam cần nghỉ. Tiếp tục sau $1 phút.
Steam cần nghỉ. Hãy thử lại sau vài phút.
Chương trình chưa đăng nhập vào trang web Steam.
Steam không có huy hiệu kèm thẻ cho game này.
Lấy giá thẻ
Còn thiếu cho cấp $1
không thiếu gì, bạn có đủ thẻ
Còn thiếu đến cấp $1
Thẻ hiện không ai bán
Thẻ còn thiếu
Mở trang mua của Steam
Giá thị trường của vật phẩm có trang đang mở
Dấu nhỏ ghi giá trị trên vật phẩm ở chợ và trong kho đồ
Giá trị kho đồ của bạn trên trang kho đồ
Tiền mua thẻ còn thiếu trên trang huy hiệu
Số tiền trên dấu
Số bạn nhận sau phí
Số người mua trả
Chỉ hiện dấu từ số tiền này
Phương ngữ""",
    "th": """แสดงบนหน้าของ Steam ว่า Steam Idle Automation บนพีซีของคุณรู้อะไรเกี่ยวกับเกม และสั่งเริ่มหรือหยุดมัน
กำลังรัน
รออยู่
ถึงเป้าหมาย
เว้นไว้
ชั่วโมง
รางวัลความสำเร็จ
เริ่ม
หยุด
อยู่ในรายการฟรีของคุณ ยังไม่ได้เพิ่ม
เพิ่มผ่านรายการฟรีของคุณแล้ว
ยังไม่ได้เชื่อมต่อ คลิกไอคอนของส่วนขยายด้านบนของเบราว์เซอร์
โปรแกรมไม่ตอบ มันเปิดอยู่ไหม และเปิดส่วนขยายเบราว์เซอร์ไว้ในการตั้งค่าของมันหรือยัง?
คีย์ผิด คัดลอกรหัสเชื่อมต่อจากโปรแกรมอีกครั้ง
คีย์ผิดหลายครั้งเกินไป รอหนึ่งนาที
โปรแกรมให้ส่วนขยายดูได้อย่างเดียว เปลี่ยนได้ในการตั้งค่าของมัน
คุณเว้นเกมนี้ไว้ในโปรแกรม
โปรแกรมไม่มีเกมนี้ในคลังของมัน
ไม่สำเร็จ บันทึกของโปรแกรมบอกได้มากกว่านี้
นี่ไม่ใช่รหัสเชื่อมต่อ มันหน้าตาแบบ 8767:siab_…
เบราว์เซอร์ไม่อนุญาตการเชื่อมต่อ กด "เชื่อมต่อ" อีกครั้งแล้วตกลง
รหัสเชื่อมต่อ
ในโปรแกรม: การตั้งค่า, "ส่วนขยายเบราว์เซอร์", "คัดลอก"
เชื่อมต่อ
ตัดการเชื่อมต่อ
เชื่อมต่อกับเวอร์ชัน $1 แล้ว
เวลาเล่น
เริ่มทั้งหมด
หยุดทั้งหมด
กำลังรันอยู่ตอนนี้
ไม่มีอะไรรันอยู่
เสร็จในอีก
โหลดคลังใหม่
การตั้งค่า
ที่ไหน
บนหน้าเกมในร้านค้า
บนหน้าชุมชนและหน้าการ์ดสะสม
ป้ายเล็ก ๆ บนรูปในรายการและในการค้นหา
แสดงอะไรบ้าง
แถบความคืบหน้า
ปุ่มเริ่มและหยุด
เกมอยู่ในรายการฟรีหรือไม่
ขั้นสูง
ตำแหน่งของกล่อง
ในหน้า
มุมล่างขวา
มุมล่างซ้าย
ซ่อนกล่องเมื่อถึงเป้าหมาย
ถามก่อนหยุด
ถามโปรแกรมทุก … วินาที
ตัวเลขบนไอคอน
เกมที่รันอยู่
เกมที่ยังค้างอยู่
ไม่มี
ป้ายในรายการสำหรับ
ทุกเกม
เกมที่ยังไม่เสร็จ
หยุดจริง ๆ ไหม?
หยุดพักอยู่
บันทึกแล้ว
ราคา
ราคาต่ำสุด
ต่ำสุดที่เห็นที่นี่ตั้งแต่ $1
ตอนนี้อยู่ที่ราคาต่ำสุด
แพงกว่าราคาต่ำสุด $1
ราคาและราคาต่ำสุดในร้านค้า
ราคาสำหรับเกมที่คุณมีแล้วด้วย
เน้นเมื่อแพงกว่าราคาต่ำสุดไม่เกิน … %
ในตลาด
คุณได้รับหลังหักค่าธรรมเนียม
คุณมี
30 วันล่าสุด
ปีที่ผ่านมา
ช่วงราคาในปีที่ผ่านมา
ขายได้ใน 24 ชั่วโมง
ไอเทมในช่องเก็บของของคุณ
มูลค่าหลังหักค่าธรรมเนียม
ไอเทมที่ไม่มีราคา
โปรแกรมกำลังอ่านการ์ด …
Steam ขอพัก จะทำต่อในอีก $1 นาที
Steam ขอพัก ลองใหม่อีกครั้งในไม่กี่นาที
โปรแกรมยังไม่ได้เข้าสู่ระบบเว็บไซต์ Steam
Steam ไม่มีเหรียญตราที่ใช้การ์ดสำหรับเกมนี้
ดึงราคาการ์ด
ที่ขาดสำหรับเลเวล $1
ไม่ขาดเลย คุณมีการ์ดครบแล้ว
ที่ขาดจนถึงเลเวล $1
การ์ดที่ตอนนี้ไม่มีใครขาย
การ์ดที่ขาด
เปิดหน้าซื้อของ Steam
มูลค่าตลาดของไอเทมที่เปิดหน้าอยู่
ป้ายเล็กบอกมูลค่าบนไอเทมในตลาดและในช่องเก็บของ
มูลค่าช่องเก็บของของคุณบนหน้าช่องเก็บของ
ราคาการ์ดที่ขาดบนหน้าเหรียญตรา
จำนวนเงินบนป้าย
ที่คุณได้รับหลังหักค่าธรรมเนียม
ที่ผู้ซื้อจ่าย
แสดงป้ายตั้งแต่จำนวนเงินนี้ขึ้นไป
ภาษาถิ่น""",
    "bn": """আপনার পিসির Steam Idle Automation কোনো গেম সম্পর্কে যা জানে তা Steam-এর পাতায় দেখায়, আর গেমটি শুরু করে বা থামায়।
চলছে
অপেক্ষায়
লক্ষ্য পূরণ
বাদ দেওয়া
ঘণ্টা
অ্যাচিভমেন্ট
শুরু
থামান
আপনার ফ্রি তালিকায় আছে, এখনও যোগ হয়নি
আপনার ফ্রি তালিকা দিয়ে যোগ হয়েছে
এখনও যুক্ত নয়। ব্রাউজারের ওপরে এক্সটেনশনের আইকনে ক্লিক করুন।
প্রোগ্রাম উত্তর দিচ্ছে না। সেটি কি খোলা, আর তার সেটিংসে ব্রাউজার এক্সটেনশন কি চালু?
কী-টি ভুল। প্রোগ্রাম থেকে সংযোগের কোড আবার কপি করুন।
ভুল কী খুব বেশি হয়েছে। এক মিনিট অপেক্ষা করুন।
প্রোগ্রাম এক্সটেনশনকে শুধু দেখতে দেয়। তার সেটিংসে তা বদলাতে পারেন।
প্রোগ্রামে আপনি এই গেমটি বাদ দিয়েছেন।
প্রোগ্রামের লাইব্রেরিতে এই গেম নেই।
কাজ হয়নি। প্রোগ্রামের লগে আরও আছে।
এটি সংযোগের কোড নয়। দেখতে এমন হয়: 8767:siab_…
ব্রাউজার সংযোগের অনুমতি দেয়নি। আবার "যুক্ত করুন" চেপে সম্মতি দিন।
সংযোগ কোড
প্রোগ্রামে: সেটিংস, "ব্রাউজার এক্সটেনশন", "কপি করুন"।
যুক্ত করুন
সংযোগ কাটুন
সংস্করণ $1-এর সঙ্গে যুক্ত
খেলার সময়
সব শুরু করুন
সব থামান
এখন চলছে
কিছুই চলছে না।
শেষ হবে
লাইব্রেরি আবার লোড করুন
সেটিংস
কোথায়
স্টোরে গেমের পাতায়
কমিউনিটি ও ট্রেডিং কার্ডের পাতায়
তালিকা ও খোঁজের ছবিতে ছোট চিহ্ন
কী দেখানো হবে
অগ্রগতির বার
শুরু ও থামানোর বোতাম
গেমটি ফ্রি তালিকায় আছে কি না
উন্নত
বাক্সের জায়গা
পাতার ভেতরে
নিচে ডান কোণে
নিচে বাঁ কোণে
লক্ষ্য পূরণ হলে বাক্সটি লুকান
থামানোর আগে জিজ্ঞেস করুন
প্রতি … সেকেন্ডে প্রোগ্রামকে জিজ্ঞেস করুন
আইকনের সংখ্যা
চলমান গেম
এখনও বাকি গেম
কোনোটিই না
তালিকায় যাদের চিহ্ন থাকবে
সব গেম
শেষ হয়নি এমন গেম
সত্যিই থামাবেন?
বিরতিতে
সংরক্ষিত
দাম
সর্বনিম্ন দাম
$1 থেকে এখানে দেখা সর্বনিম্ন
এখন সর্বনিম্ন দামে আছে
সর্বনিম্ন দামের চেয়ে $1 বেশি
স্টোরে দাম ও সর্বনিম্ন দাম
আপনার আছে এমন গেমের দামও
সর্বনিম্ন দামের … % ওপর পর্যন্ত রঙিন করুন
মার্কেটে
ফি বাদে আপনি পাবেন
আপনার আছে
শেষ 30 দিন
গত এক বছর
গত এক বছরের দামের পরিসর
24 ঘণ্টায় বিক্রি
আপনার ইনভেন্টরির আইটেম
ফি বাদে মূল্য
দাম ছাড়া আইটেম
প্রোগ্রাম কার্ডগুলো পড়ছে …
Steam একটু বিরতি চায়। $1 মিনিট পরে আবার চলবে।
Steam একটু বিরতি চায়। কয়েক মিনিট পরে আবার চেষ্টা করুন।
প্রোগ্রাম Steam-এর ওয়েবসাইটে সাইন ইন করা নেই।
এই গেমের জন্য Steam-এ কার্ডের কোনো ব্যাজ নেই।
কার্ডের দাম আনুন
লেভেল $1-এর জন্য বাকি
কিছুই না, আপনার সব কার্ড আছে
লেভেল $1 পর্যন্ত বাকি
যে কার্ড এখন কেউ বিক্রি করছে না
না থাকা কার্ড
Steam-এর কেনার পাতা খুলুন
যে আইটেমের পাতা খোলা, তার বাজারমূল্য
মার্কেট ও ইনভেন্টরির আইটেমে মূল্যসহ ছোট চিহ্ন
ইনভেন্টরি পাতায় আপনার ইনভেন্টরির মূল্য
ব্যাজের পাতায় না থাকা কার্ডের খরচ
চিহ্নে যে অঙ্ক থাকবে
ফি বাদে আপনি যা পাবেন
ক্রেতা যা দেন
শুধু এই অঙ্ক থেকে চিহ্ন দেখান
উপভাষা""",
    "ur": """Steam کے صفحوں پر دکھاتا ہے کہ آپ کے PC کا Steam Idle Automation کسی گیم کے بارے میں کیا جانتا ہے، اور اسے شروع کرتا یا روکتا ہے۔
چل رہی ہے
انتظار میں
ہدف پورا
خارج
گھنٹے
اچیومنٹس
شروع
روکیں
آپ کی مفت فہرست پر، ابھی شامل نہیں
آپ کی مفت فہرست سے شامل ہوئی
ابھی جڑا نہیں۔ براؤزر میں اوپر ایکسٹینشن کے آئیکن پر کلک کریں۔
پروگرام جواب نہیں دیتا۔ کیا وہ کھلا ہے، اور کیا اس کی سیٹنگز میں براؤزر ایکسٹینشن آن ہے؟
کلید غلط ہے۔ پروگرام سے رابطے کا کوڈ پھر کاپی کریں۔
بہت زیادہ غلط کلیدیں۔ ایک منٹ انتظار کریں۔
پروگرام ایکسٹینشن کو صرف دیکھنے دیتا ہے۔ آپ یہ اس کی سیٹنگز میں بدل سکتے ہیں۔
آپ نے پروگرام میں اس گیم کو خارج کر رکھا ہے۔
یہ گیم پروگرام کی لائبریری میں نہیں۔
یہ نہیں ہو سکا۔ پروگرام کے لاگ میں تفصیل ہے۔
یہ رابطے کا کوڈ نہیں۔ وہ ایسا دکھتا ہے: 8767:siab_…
براؤزر نے رابطے کی اجازت نہیں دی۔ ”جوڑیں“ پھر دبائیں اور ہاں کہیں۔
کنکشن کوڈ
پروگرام میں: سیٹنگز، ”براؤزر ایکسٹینشن“، ”کاپی“۔
جوڑیں
الگ کریں
ورژن $1 سے جڑا ہوا
کھیل کا وقت
سب شروع کریں
سب روکیں
ابھی چل رہی
کچھ نہیں چل رہا۔
مکمل ہو گا
لائبریری دوبارہ لوڈ کریں
سیٹنگز
کہاں
اسٹور میں گیمز کے صفحوں پر
کمیونٹی اور ٹریڈنگ کارڈز کے صفحوں پر
فہرستوں اور تلاش میں تصویروں پر چھوٹے نشان
کیا دکھایا جائے
پیش رفت کی پٹی
شروع اور روکنے کا بٹن
گیم مفت فہرست پر ہے یا نہیں
ایڈوانسڈ
خانے کی جگہ
صفحے کے اندر
نیچے دائیں کونا
نیچے بائیں کونا
ہدف پورا ہونے پر خانہ چھپائے
روکنے سے پہلے پوچھے
پروگرام سے ہر … سیکنڈ بعد پوچھے
آئیکن پر نمبر
چلتی گیمز
باقی گیمز
کوئی نہیں
فہرستوں میں نشان کن کے لیے
تمام گیمز
جو گیمز مکمل نہیں
واقعی روکیں؟
وقفے پر
محفوظ ہو گیا
قیمت
سب سے کم قیمت
$1 سے یہاں دیکھی گئی سب سے کم
ابھی اپنی سب سے کم قیمت پر
سب سے کم قیمت سے $1 اوپر
اسٹور میں قیمت اور سب سے کم قیمت
اپنی گیمز کی قیمتیں بھی
سب سے کم قیمت سے … % اوپر تک نمایاں کرے
مارکیٹ میں
فیس کے بعد آپ کو ملیں گے
آپ کے پاس
آخری 30 دن
پچھلا سال
پچھلے سال کی قیمتوں کی حد
24 گھنٹوں میں فروخت
آپ کی انوینٹری میں چیزیں
فیس کے بعد مالیت
بغیر قیمت کی چیزیں
پروگرام کارڈز پڑھ رہا ہے …
Steam کو وقفہ چاہیے۔ $1 منٹ میں کام آگے بڑھے گا۔
Steam کو وقفہ چاہیے۔ چند منٹ بعد دوبارہ کوشش کریں۔
پروگرام Steam کی ویب سائٹ پر سائن ان نہیں ہے۔
اس گیم کے لیے Steam پر کارڈز والا کوئی بیج نہیں۔
کارڈز کی قیمتیں لائیں
لیول $1 کے لیے باقی
کچھ نہیں، آپ کے پاس تمام کارڈز ہیں
لیول $1 تک باقی
وہ کارڈز جو اس وقت کوئی نہیں بیچ رہا
باقی کارڈز
Steam کا خریداری کا صفحہ کھولیں
جس چیز کا صفحہ کھلا ہے اس کی مارکیٹ قیمت
مارکیٹ اور انوینٹری کی چیزوں پر مالیت والے چھوٹے نشان
انوینٹری کے صفحے پر آپ کی انوینٹری کی مالیت
بیج کے صفحات پر باقی کارڈز کی لاگت
نشانوں پر رقم
جو فیس کے بعد آپ کو ملے
جو خریدار ادا کرے
نشان صرف اس رقم سے اوپر
بولیاں""",
    "bar": """Zoagt auf de Steam-Seitn, wos Steam Idle Automation auf deim PC üba a Spui woaß, und start oda stoppt's.
Lafft
Wart
Zui dareicht
Ausgschlossn
Stund
Achievements
Startn
Stoppn
Auf deina Gratis-Listn, no ned dazuado
Üba dei Gratis-Listn dazuado
No ned vabundn. Klick obn im Browser auf des Symbol vo da Erweiterung.
Des Programm antwort ned. Is es offn, und is de Browser-Erweiterung in seine Einstellunga o?
Da Schlüssl stimmt ned. Kopier den Vabindungscode no amoi aus'm Programm.
Z'vui foische Schlüssl. Wart a Minutn.
Des Programm lasst de Erweiterung bloß zuaschaugn. Des kannst in seine Einstellunga ändern.
Du host des Spui im Programm ausgschlossn.
Des Programm hod des Spui ned in seina Bibliothek.
Des hod ned klappt. Im Protokoll vom Programm steht mehra.
Des is koa Vabindungscode. Er schaugt so aus: 8767:siab_…
Da Browser hod de Vabindung ned erlaubt. Druck no amoi auf „Vabindn“ und stimm zua.
Vabindungscode
Im Programm: Einstellunga, „Browser-Erweiterung“, „Kopiern“.
Vabindn
Trenna
Vabundn mid Version $1
Spuizeit
Olle startn
Olle stoppn
Lafft grod
Es lafft nix.
Fertig in
Bibliothek nei ladn
Einstellunga
Wo
Auf Spuiseitn im Shop
Auf Community- und Sammlkartn-Seitn
Kloane Markn auf Buidl in Listn und in da Suach
Wos zoagt werd
Fortschrittsboikn
Knopf zum Startn und Stoppn
Ob des Spui auf da Gratis-Listn steht
Erweitert
Platz vom Kastn
In da Seitn
Eck untn rechts
Eck untn links
Kastn ausblendn, wenn des Zui dareicht is
Vor'm Stoppn frogn
Des Programm olle … Sekundn frogn
Zoi am Symbol
Laffade Spui
No offne Spui
Koane
Markn in Listn fia
Olle Spui
Spui, de ned fertig san
Wirklich stoppn?
Pausiert
Gspeichert
Preis
Diafstpreis
Do gsengna Diafstpreis seit $1
Jetz zum Diafstpreis
$1 üba'm Diafstpreis
Preis und Diafstpreis im Shop
Preis aa bei Spui, de du host
Herausstreicha bis … % üba'm Diafstpreis
Auf'm Markt
Du kriagst noch de Gebührn
Host
Letzte 30 Dog
Letzts Johr
Spanne im letztn Johr
In 24 Stund vakafft
Gegnständ in deim Inventar
Wert noch Gebührn
Gegnständ ohne Preis
Des Programm liest de Kartn …
Steam mog a Pause. In $1 min geht's weida.
Steam mog a Pause. Probier's in a paar Minutn no amoi.
Des Programm is auf da Steam-Website ned ogmeidt.
Zu dem Spui nennt Steam koa Obzeichn mid Kartn.
Kartnpreis hoin
Feid fia Stufn $1
nix, du host olle Kartn
Feid bis Stufn $1
Kartn, de grod koana vakafft
Fehlende Kartn
Kaufseitn bei Steam aufmacha
Marktwert vom Gegnstand, wo de Seitn offn is
Kloane Markn mid'm Wert auf Gegnständ im Markt und im Inventar
Wert vo deim Inventar auf da Inventarseitn
Wos de fehladn Kartn kostn, auf Obzeichn-Seitn
Betrog auf de Markn
Wos du noch de Gebührn kriagst
Wos da Kaiffa zoit
Markn erst ob dem Betrog
Dialekte""",
    "nds": """Wiest op de Steam-Sieden, wat Steam Idle Automation op dien PC över en Speel weet, un start’t oder stoppt dat.
Löppt
Töövt
Teel tofaat
Utslaten
Stünnen
Achievements
Starten
Stoppen
Op dien Gratis-List, noch nich toföögt
Över dien Gratis-List toföögt
Noch nich verbunnen. Klick baven in’n Browser op dat Symbol vun de Verwiedern.
Dat Programm antert nich. Is dat apen, un is de Browser-Verwiedern in sien Instellungen an?
De Slötel stimmt nich. Koper den Verbinnen-Code nochmal ut dat Programm.
To veel verkehrte Slötels. Tööv een Minuut.
Dat Programm lett de Verwiedern blots tokieken. Dat kannst du in sien Instellungen ännern.
Du hest dit Speel in’t Programm utslaten.
Dat Programm hett dit Speel nich in sien Bibliothek.
Dat hett nich klappt. In’t Protokoll vun dat Programm steiht mehr.
Dat is keen Verbinnen-Code. He süht so ut: 8767:siab_…
De Browser hett de Verbinnen nich verlööft. Drück nochmal op „Verbinnen“ un stimm to.
Verbinnen-Code
In’t Programm: Instellungen, „Browser-Verwiedern“, „Koperen“.
Verbinnen
Trennen
Verbunnen mit Version $1
Speeltied
All starten
All stoppen
Löppt jüst
Dor löppt nix.
Fardig in
Bibliothek nieg laden
Instellungen
Woneem
Op Speelsieden in’n Shop
Op Community- un Sammelkoorten-Sieden
Lütte Marken op Biller in Listen un in de Söök
Wat wiest warrt
Vörankamen-Balken
Knoop to’n Starten un Stoppen
Wat dat Speel op de Gratis-List steiht
Mehr
Platz vun den Kasten
In de Siet
Eck ünnen rechts
Eck ünnen links
Kasten utblennen, wenn dat Teel tofaat is
Vör dat Stoppen fragen
Dat Programm all … Sekunnen fragen
Tall an’t Symbol
Spelen, de loopt
Noch apen Spelen
Keen
Marken in Listen för
All Spelen
Spelen, de nich fardig sünd
Würklich stoppen?
Maakt Paus
Spiekert
Pries
Siedst Pries
Siedst Pries, hier sehn siet $1
Nu to’n siedsten Pries
$1 över den siedsten Pries
Pries un siedst Pries in’n Shop
Priesen ok bi Spelen, de du al hest
Rutstrieken bet … % över den siedsten Pries
Op den Markt
Du kriggst na Geböhren
Du hest
Letzte 30 Daag
Letzt Johr
Vun-bet in’t letzte Johr
In 24 Stünnen verköfft
Saken in dien Inventar
Weert na Geböhren
Saken ahn Pries
Dat Programm leest de Koorten …
Steam will en Paus. In $1 min geiht dat wieder.
Steam will en Paus. Versöök dat in en poor Minuten nochmal.
Dat Programm is op de Steam-Websiet nich anmellt.
To dit Speel nöömt Steam keen Afteken mit Koorten.
Koortenpriesen halen
Fehlt för Stoop $1
nix, du hest all Koorten
Fehlt bet Stoop $1
Koorten, de jüst nüms verköfft
Fehlen Koorten
Koopsiet bi Steam opmaken
Marktweert vun dat Deel, vun dat de Siet apen is
Lütte Marken mit den Weert op Saken op den Markt un in’t Inventar
Weert vun dien Inventar op de Inventarsiet
Wat de fehlen Koorten kost, op Aftekensieden
Bedrag op de Marken
Wat du na Geböhren kriggst
Wat de Köper betahlt
Marken eerst af dissen Bedrag
Dialekten""",
    "gsw": """Zeigt uf de Steam-Siite, was Steam Idle Automation uf dim PC über es Spiel weiss, und startet oder stoppt s.
Lauft
Wartet
Ziil erreicht
Usgschlosse
Stunde
Achievements
Starte
Stoppe
Uf dinere Gratis-Lischte, no nöd dezuetaa
Über dini Gratis-Lischte dezuetaa
No nöd verbunde. Klick obe im Browser uf s Symbol vo de Erwiiterig.
S Programm antwortet nöd. Isch es offe, und isch d Browser-Erwiiterig i sine Iistellige aa?
De Schlüssel stimmt nöd. Kopier de Verbindigscode namal us em Programm.
Z vil falschi Schlüssel. Wart e Minute.
S Programm laat d Erwiiterig nume zueluege. Das chasch i sine Iistellige ändere.
Du häsch das Spiel im Programm usgschlosse.
S Programm hät das Spiel nöd i sinere Bibliothek.
Das hät nöd klappet. Im Protokoll vom Programm staat meh.
Das isch kein Verbindigscode. Er gseet so us: 8767:siab_…
De Browser hät d Verbindig nöd erlaubt. Druck namal uf „Verbinde“ und säg ja.
Verbindigscode
Im Programm: Iistellige, „Browser-Erwiiterig“, „Kopiere“.
Verbinde
Tränne
Verbunde mit Version $1
Spielziit
Alli starte
Alli stoppe
Lauft grad
Es lauft nüt.
Fertig i
Bibliothek neu lade
Iistellige
Wo
Uf Spielsiite im Shop
Uf Community- und Sammelcharte-Siite
Chliini Marke uf Bilder i Lischte und i de Suechi
Was aazeigt wird
Fortschrittsbalke
Chnopf zum Starte und Stoppe
Ob s Spiel uf de Gratis-Lischte staat
Erwiiteret
Platz vom Chaschte
I de Siite
Egge une rächts
Egge une links
Chaschte usblände, wänn s Ziil erreicht isch
Vor em Stoppe fröge
S Programm alli … Sekunde fröge
Zahl am Symbol
Laufendi Spiel
No offeni Spiel
Kei
Marke i Lischte für
Alli Spiel
Spiel, wo nöd fertig sind
Würkli stoppe?
Pausiert
Gspeicheret
Priis
Tüüfschtpriis
Da gseene Tüüfschtpriis sit $1
Jetzt zum Tüüfschtpriis
$1 über em Tüüfschtpriis
Priis und Tüüfschtpriis im Shop
Priis au bi Spiel, wo dir ghöred
Füreheebe bis … % über em Tüüfschtpriis
Uf em Märt
Du überchunnsch nach Gebüüre
Du häsch
Letschti 30 Täg
Letschts Jaar
Spanne im letschte Jaar
I 24 Stunde verchauft
Gägeständ i dim Inventar
Wärt nach Gebüüre
Gägeständ ohni Priis
S Programm list d Charte …
Steam wott e Pause. I $1 min gaat s wiiter.
Steam wott e Pause. Probier s i es paar Minute namal.
S Programm isch uf de Steam-Website nöd aagmäldet.
Zu dem Spiel nännt Steam kein Abzeiche mit Charte.
Chartepriis hole
Fählt für Stufe $1
nüt, du häsch alli Charte
Fählt bis Stufe $1
Charte, wo grad niemer verchauft
Fählendi Charte
Chaufsiite bi Steam uftue
Märtwärt vom Gägestand, wo sini Siite offe isch
Chliini Marke mit em Wärt uf Gägeständ im Märt und im Inventar
Wärt vo dim Inventar uf de Inventarsiite
Was di fählende Charte choschted, uf Abzeiche-Siite
Betrag uf de Marke
Was du nach Gebüüre überchunnsch
Was de Chäufer zalt
Marke erscht ab dem Betrag
Dialäkt""",
    "es_419": """Muestra en las páginas de Steam lo que Steam Idle Automation sabe de un juego en tu PC, y lo inicia o detiene.
En marcha
En espera
Objetivo alcanzado
Excluido
Horas
Logros
Iniciar
Detener
En tu lista gratuita, aún sin añadir
Añadido por tu lista gratuita
Aún sin conectar. Haz clic en el ícono de la extensión, arriba en el navegador.
El programa no responde. ¿Está abierto y tiene la extensión del navegador activada en sus ajustes?
La clave no es correcta. Copia otra vez el código de conexión del programa.
Demasiadas claves incorrectas. Espera un minuto.
El programa solo deja mirar a la extensión. Puedes cambiarlo en sus ajustes.
Excluiste este juego en el programa.
El programa no tiene este juego en su biblioteca.
No funcionó. El registro del programa dice más.
Eso no es un código de conexión. Se parece a 8767:siab_…
El navegador no permitió la conexión. Presiona “Conectar” otra vez y acepta.
Código de conexión
En el programa: Ajustes, “Extensión del navegador”, “Copiar”.
Conectar
Desconectar
Conectada con la versión $1
Tiempo de juego
Iniciar todos
Detener todos
En marcha ahora
No hay nada en marcha.
Listo en
Recargar la biblioteca
Ajustes
Dónde
En las páginas de juegos de la tienda
En las páginas de la comunidad y de tarjetas
Pequeñas marcas en las imágenes de listas y búsqueda
Qué se muestra
Barra de progreso
Botón para iniciar y detener
Si el juego está en la lista gratuita
Avanzado
Lugar del cuadro
En la página
Esquina inferior derecha
Esquina inferior izquierda
Ocultar el cuadro al alcanzar el objetivo
Preguntar antes de detener
Consultar al programa cada … segundos
Número en el ícono
Juegos en marcha
Juegos pendientes
Ninguno
Marcas en listas para
Todos los juegos
Juegos sin terminar
¿Detener de verdad?
En pausa
Guardado
Precio
Precio más bajo
El más bajo visto aquí desde el $1
Ahora a su precio más bajo
$1 por encima del precio más bajo
Precio y precio más bajo en la tienda
Precios también de los juegos que tienes
Resaltar hasta un … % por encima del precio más bajo
En el mercado
Recibes tras las comisiones
Tienes
Últimos 30 días
Último año
Rango en el último año
Vendidos en 24 horas
Artículos en tu inventario
Valor tras las comisiones
Artículos sin precio
El programa está leyendo las tarjetas…
Steam pide una pausa. Sigue en $1 min.
Steam pide una pausa. Inténtalo de nuevo en unos minutos.
El programa no inició sesión en la web de Steam.
Steam no indica ninguna insignia con tarjetas para este juego.
Obtener precios de las tarjetas
Falta para el nivel $1
nada, tienes todas las tarjetas
Falta hasta el nivel $1
Tarjetas que nadie vende ahora mismo
Tarjetas que faltan
Abrir la página de compra de Steam
Valor de mercado del artículo cuya página está abierta
Pequeñas marcas con el valor en los artículos del mercado y del inventario
Valor de tu inventario en la página del inventario
Lo que cuestan las tarjetas que faltan, en las páginas de insignias
Importe en las marcas
Lo que recibes tras las comisiones
Lo que paga el comprador
Marcas solo a partir de este importe
Dialectos""",
    "pt_PT": """Mostra nas páginas do Steam o que o Steam Idle Automation no seu PC sabe sobre um jogo, e inicia-o ou para.
Em execução
A esperar
Meta alcançada
Excluído
Horas
Proezas
Iniciar
Parar
Na sua lista grátis, ainda não adicionado
Adicionado pela sua lista grátis
Ainda não ligada. Clique no ícone da extensão no topo do navegador.
O programa não responde. Está aberto, e a extensão do navegador está ligada nas definições dele?
A chave está errada. Copie o código de ligação do programa de novo.
Demasiadas chaves erradas. Espere um minuto.
O programa só deixa a extensão olhar. Pode mudar isso nas definições dele.
Excluiu este jogo no programa.
O programa não tem este jogo na biblioteca.
Não funcionou. O registo do programa diz mais.
Isso não é um código de ligação. Ele parece-se com 8767:siab_…
O navegador não permitiu a ligação. Clique em “Ligar” de novo e aceite.
Código de ligação
No programa: Definições, “Extensão do navegador”, “Copiar”.
Ligar
Desligar
Ligada à versão $1
Tempo de jogo
Iniciar todos
Parar todos
Em execução agora
Nada em execução.
Pronto em
Recarregar a biblioteca
Definições
Onde
Nas páginas de jogos da loja
Nas páginas da comunidade e de cartas
Pequenas marcas nas imagens de listas e da pesquisa
O que é mostrado
Barra de progresso
Botão para iniciar e parar
Se o jogo está na lista grátis
Avançado
Lugar da caixa
Na página
Canto inferior direito
Canto inferior esquerdo
Ocultar a caixa quando a meta for alcançada
Perguntar antes de parar
Consultar o programa a cada … segundos
Número no ícone
Jogos em execução
Jogos em aberto
Nenhum
Marcas nas listas para
Todos os jogos
Jogos não concluídos
Parar mesmo?
Pausado
Guardado
Preço
Menor preço
O menor visto aqui desde $1
Agora pelo menor preço
$1 acima do menor preço
Preço e menor preço na loja
Preços também dos jogos que tem
Destacar até … % acima do menor preço
No mercado
Recebe após as taxas
Tem
Últimos 30 dias
Último ano
Faixa no último ano
Vendidos em 24 horas
Itens no seu inventário
Valor após as taxas
Itens sem preço
O programa está a ler as cartas…
O Steam quer uma pausa. Continua em $1 min.
O Steam quer uma pausa. Tente de novo em alguns minutos.
O programa não está ligado ao site do Steam.
O Steam não mostra medalha com cartas para este jogo.
Procurar preços das cartas
Falta para o nível $1
nada, tem todas as cartas
Falta até ao nível $1
Cartas que ninguém está a vender agora
Cartas que faltam
Abrir a página de compra do Steam
Valor de mercado do item cuja página está aberta
Pequenas marcas com o valor nos itens do mercado e do inventário
Valor do seu inventário na página do inventário
Quanto custam as cartas que faltam, nas páginas de medalhas
Valor nas marcas
O que recebe após as taxas
O que o comprador paga
Marcas só a partir deste valor
Dialetos""",
    "ms": """Memaparkan di Steam apa yang Steam Idle Automation di PC anda tahu tentang sesuatu permainan, dan memulakan atau menghentikannya.
Berjalan
Menunggu
Sasaran tercapai
Dikecualikan
Jam
Pencapaian
Mula
Hentikan
Ada dalam senarai percuma anda, belum ditambah
Ditambah melalui senarai percuma anda
Belum bersambung. Klik ikon pelanjutan di bahagian atas pelayar.
Program tidak menjawab. Adakah terbuka, dan adakah pelanjutan pelayar aktif dalam tetapannya?
Kuncinya salah. Salin lagi kod sambungan daripada program.
Terlalu banyak kunci salah. Tunggu satu minit.
Program hanya membenarkan pelanjutan melihat. Anda boleh mengubahnya dalam tetapannya.
Anda mengecualikan permainan ini dalam program.
Program tidak mempunyai permainan ini di pustakanya.
Itu tidak berjaya. Log program menjelaskan lebih banyak.
Itu bukan kod sambungan. Bentuknya seperti 8767:siab_…
Pelayar belum membenarkan sambungannya. Tekan “Sambungkan” lagi dan luluskan.
Kod sambungan
Dalam program: Tetapan, “Pelanjutan pelayar”, “Salin”.
Sambungkan
Putuskan
Bersambung dengan versi $1
Masa bermain
Mula semua
Hentikan semua
Sedang berjalan
Tiada yang berjalan.
Selesai dalam
Muat semula pustaka
Tetapan
Di mana
Di halaman permainan di gedung
Di halaman komuniti dan kad dagangan
Tanda kecil pada gambar dalam senarai dan di carian
Yang dipaparkan
Bar kemajuan
Butang untuk mula dan berhenti
Adakah permainan ada dalam senarai percuma
Lanjutan
Tempat kotaknya
Di dalam halaman
Sudut kanan bawah
Sudut kiri bawah
Sembunyikan kotak semasa sasaran tercapai
Tanya sebelum menghentikan
Tanya program setiap … saat
Angka di ikon
Permainan yang berjalan
Permainan yang belum selesai
Tiada
Tanda dalam senarai untuk
Semua permainan
Permainan yang belum selesai
Yakin hentikan?
Dijeda
Tersimpan
Harga
Harga terendah
Terendah yang kelihatan di sini sejak $1
Sekarang di harga terendahnya
$1 di atas harga terendah
Harga dan harga terendah di gedung
Harga juga untuk permainan yang anda miliki
Serlahkan hingga … % di atas harga terendah
Di pasaran
Anda terima selepas kos
Anda mempunyai
30 hari terakhir
Setahun terakhir
Julat setahun terakhir
Terjual dalam 24 jam
Item dalam inventori anda
Nilai selepas kos
Item tanpa harga
Program sedang membaca kadnya …
Steam minta jeda. Disambung lagi dalam $1 min.
Steam minta jeda. Cuba lagi beberapa minit lagi.
Program tidak masuk ke laman web Steam.
Steam tidak mempunyai lencana dengan kad untuk permainan ini.
Ambil harga kad
Kurang untuk tahap $1
tiada, anda mempunyai semua kadnya
Kurang hingga tahap $1
Kad yang sekarang tidak dijual siapa pun
Kad yang kurang
Buka halaman pembelian Steam
Nilai pasaran item yang halamannya terbuka
Tanda kecil mengandungi nilai pada item di pasaran dan inventori
Nilai inventori anda di halaman inventori
Kos kad yang kurang di halaman lencana
Jumlah pada tanda
Yang anda terima selepas kos
Yang dibayar pembeli
Tanda hanya bermula daripada jumlah ini
Dialek""",
    "cs": """Ukazuje na stránkách Steamu, co o hře ví Steam Idle Automation na vašem PC, a spouští ji nebo zastavuje.
Běží
Čeká
Cíl dosažen
Vyloučeno
Hodiny
Achievementy
Spustit
Zastavit
Na vašem seznamu zdarma, zatím nepřidáno
Přidáno přes váš seznam zdarma
Zatím nepřipojeno. Klikněte na ikonu rozšíření nahoře v prohlížeči.
Program neodpovídá. Je otevřený a je v jeho nastavení zapnuté rozšíření prohlížeče?
Klíč je špatný. Zkopírujte kód pro připojení z programu znovu.
Příliš mnoho špatných klíčů. Počkejte minutu.
Program dovoluje rozšíření jen se dívat. Změnit to můžete v jeho nastavení.
Tuto hru jste v programu vyloučili.
Program tuto hru ve své knihovně nemá.
Nepovedlo se. Víc řekne protokol programu.
To není kód pro připojení. Vypadá takto: 8767:siab_…
Prohlížeč připojení nepovolil. Stiskněte znovu „Připojit“ a souhlaste.
Kód připojení
V programu: Nastavení, „Rozšíření prohlížeče“, „Kopírovat“.
Připojit
Odpojit
Připojeno k verzi $1
Herní doba
Spustit vše
Zastavit vše
Právě běží
Nic neběží.
Hotovo za
Načíst knihovnu znovu
Nastavení
Kde
Na stránkách her v obchodě
Na stránkách komunity a sběratelských karet
Malé značky na obrázcích v seznamech a ve vyhledávání
Co se ukazuje
Ukazatel postupu
Tlačítko pro spuštění a zastavení
Zda je hra na seznamu zdarma
Pokročilé
Umístění rámečku
Ve stránce
Pravý dolní roh
Levý dolní roh
Skrýt rámeček, když je cíl dosažen
Před zastavením se zeptat
Ptát se programu každých … sekund
Číslo na ikoně
Běžící hry
Ještě otevřené hry
Žádné
Značky v seznamech pro
Všechny hry
Hry, které nejsou hotové
Opravdu zastavit?
Pozastaveno
Uloženo
Cena
Nejnižší cena
Nejnižší cena viděná tady od $1
Právě teď na nejnižší ceně
$1 nad nejnižší cenou
Cena a nejnižší cena v obchodě
Ceny i u her, které vlastníte
Zvýraznit do … % nad nejnižší cenou
Na trhu
Po poplatcích dostanete
Máte
Posledních 30 dní
Poslední rok
Rozpětí za poslední rok
Prodáno za 24 hodin
Předmětů ve vašem inventáři
Hodnota po poplatcích
Předměty bez ceny
Program načítá karty …
Steam chce přestávku. Pokračuje se za $1 min.
Steam chce přestávku. Zkuste to znovu za pár minut.
Program není přihlášený na webu Steamu.
Steam u této hry neuvádí žádný odznak s kartami.
Načíst ceny karet
Chybí do úrovně $1
nic, máte všechny karty
Chybí až do úrovně $1
Karty, které teď nikdo neprodává
Chybějící karty
Otevřít nákupní stránku Steamu
Tržní hodnota předmětu, jehož stránka je otevřená
Malé značky s hodnotou na předmětech na trhu a v inventáři
Hodnota vašeho inventáře na stránce inventáře
Kolik stojí chybějící karty na stránkách odznaků
Částka na značkách
Kolik dostanete po poplatcích
Kolik zaplatí kupující
Značky až od této částky
Nářečí""",
    "hu": """A Steam oldalain megmutatja, mit tud egy játékról a PC-den futó Steam Idle Automation, és elindítja vagy leállítja.
Fut
Vár
Cél elérve
Kihagyva
Óra
Teljesítmények
Indítás
Leállítás
Az ingyenes listádon, még nincs hozzáadva
Az ingyenes listádon át hozzáadva
Még nincs csatlakozás. Kattints a bővítmény ikonjára a böngésző tetején.
A program nem válaszol. Nyitva van, és a beállításaiban be van kapcsolva a böngészőbővítmény?
Rossz a kulcs. Másold ki újra a csatlakozási kódot a programból.
Túl sok rossz kulcs. Várj egy percet.
A program csak nézni engedi a bővítményt. Ezt a beállításaiban módosíthatod.
Ezt a játékot kihagytad a programban.
A program könyvtárában nincs meg ez a játék.
Ez nem sikerült. A program naplója többet mond.
Ez nem csatlakozási kód. Így néz ki: 8767:siab_…
A böngésző nem engedélyezte a kapcsolatot. Nyomd meg újra a „Csatlakozás” gombot, és egyezz bele.
Csatlakozási kód
A programban: Beállítások, „Böngészőbővítmény”, „Másolás”.
Csatlakozás
Leválasztás
Kapcsolódva a(z) $1 verzióhoz
Játékidő
Mind indítása
Mind leállítása
Most fut
Semmi sem fut.
Kész ennyi múlva
Könyvtár újratöltése
Beállítások
Hol
A játékok áruházi oldalain
A közösségi és játékkártya-oldalakon
Kis jelek a képeken, a listákban és a keresésben
Mi látszódjon
Folyamatjelző sáv
Gomb az indításhoz és leállításhoz
Hogy a játék rajta van-e az ingyenes listán
Speciális
A doboz helye
Az oldalon
Jobb alsó sarok
Bal alsó sarok
A doboz elrejtése, ha megvan a cél
Kérdezzen rá a leállítás előtt
A program megkérdezése ennyi másodpercenként
Szám az ikonon
Futó játékok
Még nyitott játékok
Nincs
Jelek a listákban ezekhez
Minden játék
A még nem kész játékok
Tényleg leállítod?
Szünetel
Elmentve
Ár
Legalacsonyabb ár
Az itt látott legalacsonyabb ár $1 óta
Most a legalacsonyabb árán kapható
$1 a legalacsonyabb ár fölött
Ár és legalacsonyabb ár az áruházban
Árak a már meglévő játékokhoz is
Kiemelés a legalacsonyabb ár fölött legfeljebb ennyi %-ig
A piacon
A díjak után ezt kapod
Neked van
Az utolsó 30 nap
Az elmúlt év
Ártartomány az elmúlt évben
Eladva 24 óra alatt
Tárgyak a raktáradban
Érték a díjak után
Ár nélküli tárgyak
A program beolvassa a kártyákat …
A Steam szünetet kér. Folytatás $1 perc múlva.
A Steam szünetet kér. Próbáld újra néhány perc múlva.
A program nincs bejelentkezve a Steam weboldalára.
A Steam ehhez a játékhoz nem sorol fel kártyás kitűzőt.
Kártyaárak lekérése
Hiányzik a(z) $1. szinthez
semmi, minden kártyád megvan
Hiányzik a(z) $1. szintig
Kártyák, amelyeket most senki sem árul
Hiányzó kártyák
A Steam vásárlási oldalának megnyitása
A megnyitott oldalú tárgy piaci értéke
Kis jelek az értékkel a piaci és raktári tárgyakon
A raktárad értéke a raktároldalon
A hiányzó kártyák ára a kitűzőoldalakon
A jeleken lévő összeg
Amit a díjak után kapsz
Amit a vevő fizet
Jelek csak ettől az összegtől
Nyelvjárások""",
    "ro": """Arată pe paginile Steam ce știe Steam Idle Automation de pe PC-ul tău despre un joc și îl pornește sau îl oprește.
Rulează
Așteaptă
Ținta este atinsă
Lăsat deoparte
Ore
Realizări
Pornește
Oprește
Pe lista ta gratuită, neadăugat încă
Adăugat prin lista ta gratuită
Neconectat încă. Dă clic pe pictograma extensiei din partea de sus a browserului.
Programul nu răspunde. Este deschis, iar extensia de browser este pornită în setările lui?
Cheia este greșită. Copiază din nou codul de conectare din program.
Prea multe chei greșite. Așteaptă un minut.
Programul lasă extensia doar să privească. Poți schimba asta în setările lui.
Ai lăsat deoparte acest joc în program.
Programul nu are acest joc în biblioteca lui.
Nu a mers. Jurnalul programului spune mai multe.
Acesta nu este un cod de conectare. Arată ca 8767:siab_…
Browserul nu a permis conexiunea. Apasă din nou „Conectează” și acceptă.
Cod de conectare
În program: Setări, „Extensie de browser”, „Copiază”.
Conectează
Deconectează
Conectat cu versiunea $1
Timp de joc
Pornește tot
Oprește tot
Rulează acum
Nu rulează nimic.
Gata peste
Reîncarcă biblioteca
Setări
Unde
Pe paginile jocurilor din magazin
Pe paginile comunității și ale cartonașelor
Semne mici pe imaginile din liste și din căutare
Ce se arată
Bară de progres
Buton de pornire și oprire
Dacă jocul este pe lista gratuită
Avansat
Locul casetei
În pagină
Colțul din dreapta jos
Colțul din stânga jos
Ascunde caseta când ținta este atinsă
Întreabă înainte de oprire
Întreabă programul la fiecare … secunde
Numărul de pe pictogramă
Jocuri pornite
Jocuri rămase
Niciunul
Semne în liste pentru
Toate jocurile
Jocurile care nu sunt gata
Chiar oprești?
Pe pauză
Salvat
Preț
Cel mai mic preț
Cel mai mic văzut aici din $1
Chiar acum la cel mai mic preț
Cu $1 peste cel mai mic preț
Prețul și cel mai mic preț în magazin
Prețuri și pentru jocurile pe care le ai
Evidențiază până la … % peste cel mai mic preț
Pe piață
Primești după taxe
Ai
Ultimele 30 de zile
Ultimul an
Interval în ultimul an
Vândute în 24 de ore
Obiecte în inventarul tău
Valoare după taxe
Obiecte fără preț
Programul citește cartonașele …
Steam vrea o pauză. Se continuă peste $1 min.
Steam vrea o pauză. Încearcă din nou peste câteva minute.
Programul nu este autentificat pe site-ul Steam.
Steam nu are pentru acest joc nicio insignă cu cartonașe.
Adu prețurile cartonașelor
Lipsesc pentru nivelul $1
nimic, ai toate cartonașele
Lipsesc până la nivelul $1
Cartonașe pe care nu le vinde nimeni acum
Cartonașe lipsă
Deschide pagina de cumpărare Steam
Valoarea de piață a obiectului a cărui pagină este deschisă
Semne mici cu valoarea pe obiectele din piață și din inventar
Valoarea inventarului tău pe pagina inventarului
Cât costă cartonașele lipsă, pe paginile insignelor
Suma de pe semne
Ce primești după taxe
Ce plătește cumpărătorul
Semne abia de la această sumă
Dialecte""",
    "sv": """Visar på Steams sidor vad Steam Idle Automation på din dator vet om ett spel, och startar eller stoppar det.
Körs
Väntar
Målet nått
Undantaget
Timmar
Prestationer
Starta
Stoppa
På din gratislista, inte tillagt än
Tillagt via din gratislista
Inte anslutet än. Klicka på tilläggets ikon högst upp i webbläsaren.
Programmet svarar inte. Är det öppet, och är webbläsartillägget påslaget i dess inställningar?
Nyckeln är fel. Kopiera anslutningskoden från programmet igen.
För många felaktiga nycklar. Vänta en minut.
Programmet låter bara tillägget titta. Du kan ändra det i dess inställningar.
Du har undantagit det här spelet i programmet.
Programmet har inte det här spelet i sitt bibliotek.
Det fungerade inte. Programmets logg säger mer.
Det är ingen anslutningskod. Den ser ut som 8767:siab_…
Webbläsaren har inte tillåtit anslutningen. Tryck på ”Anslut” igen och godkänn.
Anslutningskod
I programmet: Inställningar, ”Webbläsartillägg”, ”Kopiera”.
Anslut
Koppla från
Ansluten till version $1
Speltid
Starta alla
Stoppa alla
Körs nu
Inget körs.
Klart om
Läs in biblioteket igen
Inställningar
Var
På spelsidor i butiken
På gemenskaps- och samlarkortssidor
Små märken på bilder i listor och i sökningen
Vad som visas
Förloppsindikator
Knapp för att starta och stoppa
Om spelet finns på gratislistan
Avancerat
Rutans plats
På sidan
Nedre högra hörnet
Nedre vänstra hörnet
Dölj rutan när målet är nått
Fråga före stopp
Fråga programmet med … sekunders mellanrum
Siffra på ikonen
Spel som körs
Spel som återstår
Ingen
Märken i listor för
Alla spel
Spel som inte är klara
Verkligen stoppa?
Pausat
Sparat
Pris
Lägsta pris
Lägst sett här sedan $1
Till sitt lägsta pris just nu
$1 över det lägsta priset
Pris och lägsta pris i butiken
Priser även för spel du äger
Framhäv upp till … % över det lägsta priset
På marknaden
Du får efter avgifter
Du har
Senaste 30 dagarna
Senaste året
Spann under det senaste året
Sålda på 24 timmar
Föremål i ditt förråd
Värde efter avgifter
Föremål utan pris
Programmet läser korten …
Steam vill ha en paus. Det fortsätter om $1 min.
Steam vill ha en paus. Försök igen om några minuter.
Programmet är inte inloggat på Steams webbplats.
Steam listar inget märke med kort för det här spelet.
Hämta kortpriser
Saknas till nivå $1
inget, du har alla kort
Saknas upp till nivå $1
Kort som ingen säljer just nu
Kort som saknas
Öppna Steams köpsida
Marknadsvärdet på föremålet vars sida är öppen
Små märken med värdet på marknads- och förrådsföremål
Ditt förråds värde på förrådssidan
Vad de saknade korten kostar på märkessidor
Belopp på märkena
Vad du får efter avgifter
Vad köparen betalar
Märken bara från det här beloppet
Dialekter""",
    "el": """Δείχνει στις σελίδες του Steam τι ξέρει το Steam Idle Automation στον υπολογιστή σας για ένα παιχνίδι, και το ξεκινά ή το σταματά.
Τρέχει
Περιμένει
Ο στόχος επιτεύχθηκε
Εξαιρεμένο
Ώρες
Επιτεύγματα
Έναρξη
Διακοπή
Στη λίστα δωρεάν σας, δεν προστέθηκε ακόμη
Προστέθηκε μέσω της λίστας δωρεάν σας
Χωρίς σύνδεση ακόμη. Κάντε κλικ στο εικονίδιο της επέκτασης πάνω στο πρόγραμμα περιήγησης.
Το πρόγραμμα δεν απαντά. Είναι ανοιχτό, και είναι ενεργή η επέκταση προγράμματος περιήγησης στις ρυθμίσεις του;
Το κλειδί είναι λάθος. Αντιγράψτε ξανά τον κωδικό σύνδεσης από το πρόγραμμα.
Πάρα πολλά λάθος κλειδιά. Περιμένετε ένα λεπτό.
Το πρόγραμμα αφήνει την επέκταση μόνο να κοιτάζει. Αυτό αλλάζει στις ρυθμίσεις του.
Έχετε εξαιρέσει αυτό το παιχνίδι στο πρόγραμμα.
Το πρόγραμμα δεν έχει αυτό το παιχνίδι στη βιβλιοθήκη του.
Δεν πέτυχε. Η καταγραφή του προγράμματος λέει περισσότερα.
Αυτό δεν είναι κωδικός σύνδεσης. Μοιάζει με 8767:siab_…
Το πρόγραμμα περιήγησης δεν επέτρεψε τη σύνδεση. Πατήστε ξανά «Σύνδεση» και συμφωνήστε.
Κωδικός σύνδεσης
Στο πρόγραμμα: Ρυθμίσεις, «Επέκταση προγράμματος περιήγησης», «Αντιγραφή».
Σύνδεση
Αποσύνδεση
Σύνδεση με την έκδοση $1
Χρόνος παιχνιδιού
Έναρξη όλων
Διακοπή όλων
Τρέχουν τώρα
Δεν τρέχει τίποτα.
Έτοιμο σε
Νέα φόρτωση βιβλιοθήκης
Ρυθμίσεις
Πού
Σε σελίδες παιχνιδιών στο κατάστημα
Σε σελίδες κοινότητας και καρτών ανταλλαγής
Μικρές ενδείξεις σε εικόνες στις λίστες και στην αναζήτηση
Τι εμφανίζεται
Γραμμή προόδου
Κουμπί για έναρξη και διακοπή
Αν το παιχνίδι είναι στη λίστα δωρεάν
Για προχωρημένους
Θέση του πλαισίου
Μέσα στη σελίδα
Κάτω δεξιά γωνία
Κάτω αριστερή γωνία
Απόκρυψη του πλαισίου όταν επιτευχθεί ο στόχος
Ερώτηση πριν από τη διακοπή
Ερώτηση στο πρόγραμμα κάθε … δευτερόλεπτα
Αριθμός στο εικονίδιο
Παιχνίδια που τρέχουν
Παιχνίδια ακόμη ανοιχτά
Κανένας
Ενδείξεις στις λίστες για
Όλα τα παιχνίδια
Παιχνίδια που δεν τελείωσαν
Σίγουρα διακοπή;
Σε παύση
Αποθηκεύτηκε
Τιμή
Χαμηλότερη τιμή
Η χαμηλότερη που φάνηκε εδώ από $1
Τώρα στη χαμηλότερη τιμή του
$1 πάνω από τη χαμηλότερη τιμή
Τιμή και χαμηλότερη τιμή στο κατάστημα
Τιμές και για παιχνίδια που έχετε
Επισήμανση έως … % πάνω από τη χαμηλότερη τιμή
Στην αγορά
Παίρνετε μετά τις χρεώσεις
Έχετε
Τελευταίες 30 μέρες
Τελευταίος χρόνος
Εύρος τον τελευταίο χρόνο
Πωλήθηκαν σε 24 ώρες
Στοιχεία στα Αντικείμενά σας
Αξία μετά τις χρεώσεις
Στοιχεία χωρίς τιμή
Το πρόγραμμα διαβάζει τις κάρτες …
Το Steam θέλει διάλειμμα. Συνεχίζει σε $1 λεπτά.
Το Steam θέλει διάλειμμα. Δοκιμάστε ξανά σε λίγα λεπτά.
Το πρόγραμμα δεν είναι συνδεδεμένο στον ιστότοπο του Steam.
Το Steam δεν έχει έμβλημα με κάρτες για αυτό το παιχνίδι.
Λήψη τιμών καρτών
Λείπουν για το επίπεδο $1
τίποτα, έχετε όλες τις κάρτες
Λείπουν έως το επίπεδο $1
Κάρτες που δεν πουλά κανείς αυτή τη στιγμή
Κάρτες που λείπουν
Άνοιγμα της σελίδας αγοράς του Steam
Αγοραία αξία του αντικειμένου που η σελίδα του είναι ανοιχτή
Μικρές ενδείξεις με την αξία σε αντικείμενα της αγοράς και των Αντικειμένων
Αξία των Αντικειμένων σας στη σελίδα τους
Τι κοστίζουν οι κάρτες που λείπουν στις σελίδες εμβλημάτων
Ποσό στις ενδείξεις
Τι παίρνετε μετά τις χρεώσεις
Τι πληρώνει όποιος αγοράζει
Ενδείξεις μόνο από αυτό το ποσό και πάνω
Διάλεκτοι""",
    "bg": """Показва на страниците на Steam какво знае Steam Idle Automation на компютъра Ви за дадена игра и я пуска или спира.
Работи
Чака
Целта е достигната
Пропусната
Часове
Постижения
Пускане
Спиране
В безплатния Ви списък, още недобавена
Добавена чрез безплатния Ви списък
Още няма връзка. Щракнете върху иконата на разширението горе в браузъра.
Програмата не отговаря. Отворена ли е и включено ли е разширението за браузър в настройките ѝ?
Ключът е грешен. Копирайте отново кода за свързване от програмата.
Твърде много грешни ключове. Изчакайте минута.
Програмата позволява на разширението само да гледа. Можете да промените това в настройките ѝ.
Пропуснали сте тази игра в програмата.
Програмата няма тази игра в библиотеката си.
Това не се получи. Дневникът на програмата казва повече.
Това не е код за свързване. Той изглежда като 8767:siab_…
Браузърът не е разрешил връзката. Натиснете „Свързване“ отново и се съгласете.
Код за свързване
В програмата: „Настройки“, „Разширение за браузър“, „Копие“.
Свързване
Прекъсване на връзката
Свързано с версия $1
Игрово време
Пускане на всички
Спиране на всички
Работи в момента
Нищо не работи.
Готово след
Презареждане на библиотеката
Настройки
Къде
На страниците на игри в магазина
На страниците на общността и на картите за размяна
Малки знаци върху картинките в списъци и в търсенето
Какво се показва
Лента за напредъка
Бутон за пускане и спиране
Дали играта е в безплатния списък
Разширени
Място на карето
В страницата
Долен десен ъгъл
Долен ляв ъгъл
Скриване на карето, когато целта е достигната
Питане преди спиране
Запитване към програмата на всеки … секунди
Число върху иконата
Работещи игри
Още отворени игри
Без
Знаци в списъците за
Всички игри
Игри, които не са готови
Наистина ли да се спре?
На пауза
Запазено
Цена
Най-ниска цена
Най-ниската видяна тук от $1
В момента на най-ниската си цена
$1 над най-ниската цена
Цена и най-ниска цена в магазина
Цени и за игри, които притежавате
Открояване до … % над най-ниската цена
На пазара
Получавате след таксите
Имате
Последните 30 дни
Последната година
Диапазон през последната година
Продадени за 24 часа
Артикули в инвентара Ви
Стойност след таксите
Артикули без цена
Програмата чете картите …
Steam иска почивка. Продължава след $1 мин.
Steam иска почивка. Опитайте отново след няколко минути.
Програмата не е вписана в сайта на Steam.
Steam не посочва значка с карти за тази игра.
Вземане на цените на картите
Липсва за ниво $1
нищо, имате всички карти
Липсва до ниво $1
Карти, които никой не продава сега
Липсващи карти
Отваряне на страницата за покупка в Steam
Пазарна стойност на артикула, чиято страница е отворена
Малки знаци със стойността върху артикулите на пазара и в инвентара
Стойност на инвентара Ви на страницата с инвентара
Колко струват липсващите карти на страниците на значките
Сума върху знаците
Какво получавате след таксите
Какво плаща купувачът
Знаци едва от тази сума нагоре
Диалекти""",
    "da": """Viser på Steams sider, hvad Steam Idle Automation på din pc ved om et spil, og starter eller stopper det.
Kører
Venter
Målet nået
Udeladt
Timer
Præstationer
Start
Stop
På din gratisliste, ikke tilføjet endnu
Tilføjet via din gratisliste
Ikke forbundet endnu. Klik på udvidelsens ikon øverst i browseren.
Programmet svarer ikke. Er det åbent, og er browserudvidelsen slået til i dets indstillinger?
Nøglen er forkert. Kopiér forbindelseskoden fra programmet igen.
For mange forkerte nøgler. Vent et minut.
Programmet lader kun udvidelsen kigge. Det kan du ændre i dets indstillinger.
Du har udeladt dette spil i programmet.
Programmet har ikke dette spil i sit bibliotek.
Det virkede ikke. Programmets log siger mere.
Det er ikke en forbindelseskode. Den ser ud som 8767:siab_…
Browseren har ikke tilladt forbindelsen. Tryk på »Forbind« igen, og sig ja.
Forbindelseskode
I programmet: Indstillinger, »Browserudvidelse«, »Kopiér«.
Forbind
Afbryd forbindelsen
Forbundet med version $1
Spilletid
Start alle
Stop alle
Kører nu
Intet kører.
Færdig om
Genindlæs bibliotek
Indstillinger
Hvor
På spilsider i butikken
På fællesskabs- og byttekortsider
Små mærker på billeder i lister og i søgningen
Hvad der vises
Statuslinje
Knap til at starte og stoppe
Om spillet er på gratislisten
Avanceret
Boksens placering
På siden
Nederste højre hjørne
Nederste venstre hjørne
Skjul boksen, når målet er nået
Spørg, før der stoppes
Spørg programmet hvert … sekund
Tal på ikonet
Kørende spil
Spil, der stadig er åbne
Ingen
Mærker i lister for
Alle spil
Spil, der ikke er færdige
Stop virkelig?
På pause
Gemt
Pris
Laveste pris
Laveste set her siden $1
Til sin laveste pris lige nu
$1 over den laveste pris
Pris og laveste pris i butikken
Priser også for spil, du ejer
Fremhæv op til … % over den laveste pris
På markedet
Du får efter gebyrer
Du har
Seneste 30 dage
Seneste år
Spænd over det seneste år
Solgt på 24 timer
Genstande i dit lager
Værd efter gebyrer
Genstande uden pris
Programmet læser kortene …
Steam vil have en pause. Det går videre om $1 min.
Steam vil have en pause. Prøv igen om et par minutter.
Programmet er ikke logget på Steams websted.
Steam viser intet emblem med kort for dette spil.
Hent kortpriser
Mangler til niveau $1
intet, du har alle kort
Mangler op til niveau $1
Kort, som ingen sælger lige nu
Manglende kort
Åbn Steams købsside
Markedsværdien af den genstand, hvis side er åben
Små mærker med værdien på markeds- og lagergenstande
Dit lagers værdi på lagersiden
Hvad de manglende kort koster på emblemsider
Beløb på mærkerne
Hvad du får efter gebyrer
Hvad køberen betaler
Mærker kun fra dette beløb
Dialekter""",
    "fi": """Näyttää Steamin sivuilla, mitä tietokoneesi Steam Idle Automation tietää pelistä, ja käynnistää tai pysäyttää sen.
Käynnissä
Odottaa
Tavoite saavutettu
Jätetty pois
Tuntia
Saavutukset
Käynnistä
Pysäytä
Ilmaislistallasi, ei vielä lisätty
Lisätty ilmaislistasi kautta
Ei vielä yhteyttä. Napsauta laajennuksen kuvaketta selaimen yläreunassa.
Ohjelma ei vastaa. Onko se auki, ja onko selainlaajennus otettu käyttöön sen asetuksissa?
Avain on väärä. Kopioi yhteyskoodi ohjelmasta uudelleen.
Liian monta väärää avainta. Odota minuutti.
Ohjelma antaa laajennuksen vain katsella. Voit muuttaa sen ohjelman asetuksissa.
Olet jättänyt tämän pelin pois ohjelmassa.
Ohjelmalla ei ole tätä peliä kirjastossaan.
Se ei onnistunut. Ohjelman loki kertoo enemmän.
Se ei ole yhteyskoodi. Se näyttää tältä: 8767:siab_…
Selain ei ole sallinut yhteyttä. Paina ”Yhdistä” uudelleen ja hyväksy.
Yhteyskoodi
Ohjelmassa: Asetukset, ”Selainlaajennus”, ”Kopioi”.
Yhdistä
Katkaise yhteys
Yhteydessä versioon $1
Peliaika
Käynnistä kaikki
Pysäytä kaikki
Käynnissä nyt
Mitään ei ole käynnissä.
Valmis ajassa
Lataa kirjasto uudelleen
Asetukset
Missä
Kaupan pelisivuilla
Yhteisön ja keräilykorttien sivuilla
Pienet merkit kuvissa, luetteloissa ja haussa
Mitä näytetään
Edistymispalkki
Painike käynnistämiseen ja pysäyttämiseen
Onko peli ilmaislistalla
Lisäasetukset
Laatikon paikka
Sivulla
Oikea alakulma
Vasen alakulma
Piilota laatikko, kun tavoite on saavutettu
Kysy ennen pysäyttämistä
Kysy ohjelmalta … sekunnin välein
Luku kuvakkeessa
Käynnissä olevat pelit
Vielä avoinna olevat pelit
Ei mitään
Merkit luetteloissa
Kaikille peleille
Peleille, jotka eivät ole valmiita
Pysäytetäänkö varmasti?
Tauolla
Tallennettu
Hinta
Alin hinta
Alin täällä nähty alkaen $1
Juuri nyt alimmassa hinnassaan
$1 yli alimman hinnan
Hinta ja alin hinta kaupassa
Hinnat myös omistamillesi peleille
Korosta enintään … % yli alimman hinnan
Kauppapaikalla
Saat palkkioiden jälkeen
Sinulla on
Viimeiset 30 päivää
Viime vuosi
Vaihteluväli viime vuonna
Myyty 24 tunnissa
Esineitä tavaraluettelossasi
Arvo palkkioiden jälkeen
Esineitä ilman hintaa
Ohjelma lukee kortteja …
Steam haluaa tauon. Jatkuu $1 min kuluttua.
Steam haluaa tauon. Yritä muutaman minuutin kuluttua uudelleen.
Ohjelma ei ole kirjautunut Steamin verkkosivustolle.
Steam ei luettele tälle pelille korttimerkkiä.
Hae korttien hinnat
Puuttuu tasoon $1
ei mitään, sinulla on kaikki kortit
Puuttuu tasoon $1 asti
Kortit, joita kukaan ei juuri nyt myy
Puuttuvat kortit
Avaa Steamin ostosivu
Avoinna olevan esineen markkina-arvo
Pienet arvomerkit kauppapaikan ja tavaraluettelon esineissä
Tavaraluettelosi arvo tavaraluettelosivulla
Mitä puuttuvat kortit maksavat merkkisivuilla
Summa merkeissä
Mitä saat palkkioiden jälkeen
Mitä ostaja maksaa
Merkit vasta tästä summasta alkaen
Murteet""",
    "nb": """Viser på Steams sider hva Steam Idle Automation på PC-en din vet om et spill, og starter eller stopper det.
Kjører
Venter
Målet er nådd
Utelatt
Timer
Prestasjoner
Start
Stopp
På gratislisten din, ikke lagt til ennå
Lagt til gjennom gratislisten din
Ikke koblet til ennå. Klikk på utvidelsens ikon øverst i nettleseren.
Programmet svarer ikke. Er det åpent, og er nettleserutvidelsen slått på i innstillingene?
Nøkkelen er feil. Kopier tilkoblingskoden fra programmet på nytt.
For mange feil nøkler. Vent et minutt.
Programmet lar bare utvidelsen se. Du kan endre det i innstillingene.
Du har utelatt dette spillet i programmet.
Programmet har ikke dette spillet i biblioteket.
Det gikk ikke. Loggen i programmet sier mer.
Det er ikke en tilkoblingskode. Den ser ut som 8767:siab_…
Nettleseren har ikke tillatt forbindelsen. Trykk på «Koble til» igjen og godta.
Tilkoblingskode
I programmet: Innstillinger, «Nettleserutvidelse», «Kopi».
Koble til
Koble fra
Koblet til versjon $1
Spilletid
Start alle
Stopp alle
Kjører nå
Ingenting kjører.
Ferdig om
Last inn biblioteket på nytt
Innstillinger
Hvor
På spillsider i butikken
På fellesskaps- og samlekortsider
Små skilt på bilder i lister og i søket
Hva som vises
Fremdriftslinje
Knapp for å starte og stoppe
Om spillet er på gratislisten
Avansert
Plassering av boksen
I siden
Hjørnet nede til høyre
Hjørnet nede til venstre
Skjul boksen når målet er nådd
Spør før stopp
Spør programmet hvert … sekund
Tall på ikonet
Spill som kjører
Spill som fortsatt er åpne
Ingen
Skilt i lister for
Alle spill
Spill som ikke er ferdige
Virkelig stoppe?
På pause
Lagret
Pris
Laveste pris
Laveste sett her siden $1
Til laveste pris akkurat nå
$1 over den laveste prisen
Pris og laveste pris i butikken
Priser også for spill du eier
Fremhev opptil … % over den laveste prisen
På markedet
Du får etter gebyrer
Du har
Siste 30 dager
Siste år
Spenn det siste året
Solgt på 24 timer
Gjenstander i lageret ditt
Verdt etter gebyrer
Gjenstander uten pris
Programmet leser kortene …
Steam vil ha en pause. Det fortsetter om $1 min.
Steam vil ha en pause. Prøv igjen om noen minutter.
Programmet er ikke logget inn på Steams nettsted.
Steam viser ikke noe merke med kort for dette spillet.
Hent kortpriser
Mangler for nivå $1
ingenting, du har alle kortene
Mangler opp til nivå $1
Kort ingen selger akkurat nå
Kort som mangler
Åpne Steams kjøpsside
Markedsverdien av gjenstanden som siden viser
Små skilt med verdien på gjenstander i markedet og lageret
Verdien av lageret ditt på lagersiden
Hva de manglende kortene koster, på merkesider
Beløp på skiltene
Det du får etter gebyrer
Det kjøperen betaler
Skilt først fra dette beløpet
Dialekter""",
    "hr": """Na Steamovim stranicama prikazuje što Steam Idle Automation na tvojem računalu zna o igri te je pokreće ili zaustavlja.
Radi
Čeka
Cilj dosegnut
Izuzeto
Sati
Postignuća
Pokreni
Zaustavi
Na tvojem besplatnom popisu, još nije dodano
Dodano preko tvojeg besplatnog popisa
Još nije povezano. Klikni ikonu proširenja na vrhu preglednika.
Program ne odgovara. Je li otvoren i je li proširenje preglednika uključeno u njegovim postavkama?
Ključ je pogrešan. Ponovno kopiraj kod za povezivanje iz programa.
Previše pogrešnih ključeva. Pričekaj minutu.
Program proširenju dopušta samo gledanje. To možeš promijeniti u njegovim postavkama.
Ova je igra u programu izuzeta.
Program nema ovu igru u svojoj biblioteci.
To nije uspjelo. Zapisnik programa kaže više.
To nije kod za povezivanje. Izgleda kao 8767:siab_…
Preglednik nije dopustio vezu. Ponovno pritisni „Poveži” i pristani.
Kod za povezivanje
U programu: Postavke, „Proširenje preglednika”, „Kopiraj”.
Poveži
Prekini vezu
Povezano s verzijom $1
Vrijeme igranja
Pokreni sve
Zaustavi sve
Sada radi
Ništa ne radi.
Gotovo za
Ponovno učitaj biblioteku
Postavke
Gdje
Na stranicama igara u trgovini
Na stranicama zajednice i kolekcionarskih kartica
Mali znakovi na slikama u popisima i u pretrazi
Što se prikazuje
Traka napretka
Gumb za pokretanje i zaustavljanje
Je li igra na besplatnom popisu
Napredno
Mjesto okvira
Na stranici
Donji desni kut
Donji lijevi kut
Sakrij okvir kad je cilj dosegnut
Pitaj prije zaustavljanja
Pitaj program svakih … sekundi
Broj na ikoni
Igre koje rade
Još otvorene igre
Ništa
Znakovi u popisima za
Sve igre
Igre koje nisu gotove
Stvarno zaustaviti?
Pauzirano
Spremljeno
Cijena
Najniža cijena
Najniža cijena viđena ovdje od $1
Upravo sada po najnižoj cijeni
$1 iznad najniže cijene
Cijena i najniža cijena u trgovini
Cijene i za igre koje već imaš
Istakni do … % iznad najniže cijene
Na tržištu
Dobivaš nakon naknada
Imaš
Zadnjih 30 dana
Zadnja godina
Raspon u zadnjoj godini
Prodano u 24 sata
Predmeti u tvojem inventaru
Vrijednost nakon naknada
Predmeti bez cijene
Program čita kartice …
Steam želi stanku. Nastavlja se za $1 min.
Steam želi stanku. Pokušaj ponovno za nekoliko minuta.
Program nije prijavljen na Steamovu web-stranicu.
Steam za ovu igru ne navodi značku s karticama.
Dohvati cijene kartica
Nedostaje do razine $1
ništa, imaš svaku karticu
Nedostaje sve do razine $1
Kartice koje trenutačno nitko ne prodaje
Kartice koje nedostaju
Otvori Steamovu stranicu za kupnju
Tržišna vrijednost predmeta čija je stranica otvorena
Mali znakovi s vrijednošću na predmetima na tržištu i u inventaru
Vrijednost tvojeg inventara na stranici inventara
Cijena kartica koje nedostaju na stranicama znački
Iznos na znakovima
Što dobivaš nakon naknada
Što plaća kupac
Znakovi tek od ovog iznosa
Dijalekti""",
    "sk": """Ukazuje na stránkach Steamu, čo Steam Idle Automation na vašom PC vie o hre, a spúšťa ju alebo zastavuje.
Beží
Čaká
Cieľ dosiahnutý
Vylúčené
Hodiny
Achievementy
Spustiť
Zastaviť
Na vašom zozname bezplatných, ešte nepridané
Pridané cez váš zoznam bezplatných
Zatiaľ nepripojené. Kliknite na ikonu rozšírenia hore v prehliadači.
Program neodpovedá. Je otvorený a je v jeho nastaveniach zapnuté rozšírenie prehliadača?
Kľúč je nesprávny. Skopírujte z programu kód pripojenia znova.
Priveľa nesprávnych kľúčov. Počkajte minútu.
Program dovoľuje rozšíreniu len pozerať. Zmeniť to môžete v jeho nastaveniach.
Túto hru ste v programe vylúčili.
Program túto hru vo svojej knižnici nemá.
Nepodarilo sa. Viac hovorí protokol programu.
To nie je kód pripojenia. Vyzerá ako 8767:siab_…
Prehliadač pripojenie nepovolil. Stlačte znova „Pripojiť“ a súhlaste.
Kód pripojenia
V programe: Nastavenia, „Rozšírenie prehliadača“, „Kopírovať“.
Pripojiť
Odpojiť
Pripojené k verzii $1
Herný čas
Spustiť všetko
Zastaviť všetko
Práve beží
Nič nebeží.
Hotovo o
Načítať knižnicu znova
Nastavenia
Kde
Na stránkach hier v obchode
Na stránkach komunity a zberateľských kariet
Malé značky na obrázkoch v zoznamoch a pri hľadaní
Čo sa ukazuje
Pruh postupu
Tlačidlo na spustenie a zastavenie
Či je hra na zozname bezplatných
Rozšírené
Miesto rámčeka
Na stránke
Pravý dolný roh
Ľavý dolný roh
Skryť rámček, keď je cieľ dosiahnutý
Pred zastavením sa opýtať
Pýtať sa programu každých … sekúnd
Číslo na ikone
Bežiace hry
Ešte otvorené hry
Žiadne
Značky v zoznamoch pre
Všetky hry
Hry, ktoré nie sú hotové
Naozaj zastaviť?
Pozastavené
Uložené
Cena
Najnižšia cena
Najnižšia, aká tu bola od $1
Práve za najnižšiu cenu
$1 nad najnižšou cenou
Cena a najnižšia cena v obchode
Ceny aj pri hrách, ktoré máte
Zvýrazniť do … % nad najnižšou cenou
Na trhu
Po poplatkoch dostanete
Máte
Posledných 30 dní
Posledný rok
Rozpätie za posledný rok
Predané za 24 hodín
Predmety vo vašom inventári
Hodnota po poplatkoch
Predmety bez ceny
Program číta karty …
Steam chce prestávku. Pokračuje sa o $1 min.
Steam chce prestávku. Skúste to o niekoľko minút.
Program nie je prihlásený na webe Steamu.
Steam pri tejto hre neuvádza odznak s kartami.
Zistiť ceny kariet
Do úrovne $1 chýba
nič, máte každú kartu
Chýba až po úroveň $1
Karty, ktoré práve nikto nepredáva
Chýbajúce karty
Otvoriť nákupnú stránku Steamu
Trhová hodnota predmetu, ktorého stránka je otvorená
Malé značky s hodnotou na predmetoch na trhu a v inventári
Hodnota vášho inventára na stránke inventára
Koľko stoja chýbajúce karty na stránkach odznakov
Suma na značkách
Čo dostanete po poplatkoch
Čo zaplatí kupujúci
Značky až od tejto sumy
Nárečia""",
    "lt": """Steam puslapiuose rodo, ką apie žaidimą žino jūsų kompiuterio Steam Idle Automation, ir jį paleidžia arba sustabdo.
Veikia
Laukia
Tikslas pasiektas
Praleista
Valandos
Pasiekimai
Paleisti
Sustabdyti
Jūsų nemokamų sąraše, dar nepridėta
Pridėta per jūsų nemokamų sąrašą
Dar neprijungta. Spustelėkite plėtinio piktogramą naršyklės viršuje.
Programa neatsako. Ar ji atidaryta ir ar jos nustatymuose įjungtas naršyklės plėtinys?
Neteisingas raktas. Dar kartą nukopijuokite prisijungimo kodą iš programos.
Per daug neteisingų raktų. Palaukite minutę.
Programa leidžia plėtiniui tik žiūrėti. Tai galite pakeisti jos nustatymuose.
Šį žaidimą programoje praleidote.
Programos bibliotekoje šio žaidimo nėra.
Nepavyko. Daugiau pasako programos žurnalas.
Tai ne prisijungimo kodas. Jis atrodo taip: 8767:siab_…
Naršyklė neleido prisijungti. Dar kartą paspauskite „Prijungti“ ir sutikite.
Prisijungimo kodas
Programoje: „Nustatymai“, „Naršyklės plėtinys“, „Kopijuoti“.
Prijungti
Atjungti
Prijungta prie versijos $1
Žaidimo laikas
Paleisti viską
Sustabdyti viską
Dabar veikia
Niekas neveikia.
Baigs po
Įkelti biblioteką iš naujo
Nustatymai
Kur
Parduotuvės žaidimų puslapiuose
Bendruomenės ir kolekcinių kortelių puslapiuose
Maži ženklai ant paveikslėlių sąrašuose ir paieškoje
Kas rodoma
Eigos juosta
Paleidimo ir stabdymo mygtukas
Ar žaidimas yra nemokamų sąraše
Išplėstiniai
Langelio vieta
Puslapyje
Apatinis dešinys kampas
Apatinis kairys kampas
Slėpti langelį, kai tikslas pasiektas
Prieš sustabdant paklausti
Klausti programos kas … s
Skaičius ant piktogramos
Veikiantys žaidimai
Dar nebaigti žaidimai
Jokio
Ženklai sąrašuose
Visiems žaidimams
Nebaigtiems žaidimams
Tikrai sustabdyti?
Pristabdyta
Išsaugota
Kaina
Mažiausia kaina
Mažiausia čia matyta nuo $1
Dabar už mažiausią kainą
$1 daugiau už mažiausią kainą
Kaina ir mažiausia kaina parduotuvėje
Kainos ir prie turimų žaidimų
Paryškinti iki … % virš mažiausios kainos
Turguje
Gaunate atėmus mokesčius
Turite
Paskutinės 30 dienų
Paskutiniai metai
Ribos per paskutinius metus
Parduota per 24 valandas
Daiktų jūsų inventoriuje
Vertė atėmus mokesčius
Daiktų be kainos
Programa skaito korteles …
Steam prašo pertraukos. Tęsiama po $1 min.
Steam prašo pertraukos. Bandykite po kelių minučių.
Programa neprisijungusi Steam svetainėje.
Steam šiam žaidimui nerodo ženkliuko su kortelėmis.
Gauti kortelių kainas
Trūksta iki lygio $1
nieko, turite visas korteles
Trūksta iki pat lygio $1
Kortelės, kurių dabar niekas neparduoda
Trūkstamos kortelės
Atidaryti Steam pirkimo puslapį
Daikto, kurio puslapis atidarytas, vertė turguje
Maži ženklai su verte ant turgaus ir inventoriaus daiktų
Jūsų inventoriaus vertė inventoriaus puslapyje
Kiek kainuoja trūkstamos kortelės ženkliukų puslapiuose
Suma ant ženklų
Ką gaunate atėmus mokesčius
Ką moka pirkėjas
Ženklai tik nuo šios sumos
Tarmės""",
    "sl": """Na Steamovih straneh pokaže, kaj o igri ve Steam Idle Automation na vašem računalniku, in jo zažene ali ustavi.
Teče
Čaka
Cilj dosežen
Izpuščeno
Ure
Dosežki
Zaženi
Ustavi
Na vašem seznamu brezplačnih, še ni dodano
Dodano prek vašega seznama brezplačnih
Še ni povezano. Kliknite ikono razširitve na vrhu brskalnika.
Program ne odgovarja. Je odprt in je razširitev brskalnika vklopljena v njegovih nastavitvah?
Ključ je napačen. Iz programa znova kopirajte kodo za povezavo.
Preveč napačnih ključev. Počakajte minuto.
Program razširitvi dovoli samo gledati. To lahko spremenite v njegovih nastavitvah.
To igro ste v programu izpustili.
Program te igre nima v svoji knjižnici.
To ni uspelo. Dnevnik programa pove več.
To ni koda za povezavo. Videti je tako: 8767:siab_…
Brskalnik povezave ni dovolil. Znova pritisnite »Poveži« in se strinjajte.
Koda za povezavo
V programu: Nastavitve, »Razširitev brskalnika«, »Kopiraj«.
Poveži
Prekini povezavo
Povezano z različico $1
Čas igranja
Zaženi vse
Ustavi vse
Zdaj teče
Nič ne teče.
Končano čez
Znova naloži knjižnico
Nastavitve
Kje
Na straneh iger v trgovini
Na straneh skupnosti in zbirateljskih kart
Majhne oznake na slikah v seznamih in pri iskanju
Kaj se pokaže
Vrstica napredka
Gumb za zagon in ustavitev
Ali je igra na seznamu brezplačnih
Napredno
Mesto okvirja
Na strani
Spodnji desni kot
Spodnji levi kot
Skrij okvir, ko je cilj dosežen
Vprašaj pred ustavitvijo
Program vprašaj vsakih … sekund
Številka na ikoni
Tekoče igre
Še odprte igre
Nobena
Oznake v seznamih za
Vse igre
Igre, ki niso končane
Res ustaviti?
Začasno ustavljeno
Shranjeno
Cena
Najnižja cena
Najnižja, opažena tukaj od $1
Zdaj po najnižji ceni
$1 nad najnižjo ceno
Cena in najnižja cena v trgovini
Cene tudi pri igrah, ki jih že imate
Poudari do … % nad najnižjo ceno
Na tržnici
Po provizijah dobite
Imate
Zadnjih 30 dni
Zadnje leto
Razpon v zadnjem letu
Prodano v 24 urah
Predmeti v vašem inventarju
Vrednost po provizijah
Predmeti brez cene
Program bere karte …
Steam želi premor. Nadaljuje se čez $1 min.
Steam želi premor. Poskusite znova čez nekaj minut.
Program ni prijavljen na Steamovi spletni strani.
Steam za to igro ne navaja značke s kartami.
Naloži cene kart
Manjka za raven $1
nič, imate vse karte
Manjka do ravni $1
Karte, ki jih trenutno nihče ne prodaja
Manjkajoče karte
Odpri Steamovo stran za nakup
Tržna vrednost predmeta, katerega stran je odprta
Majhne oznake z vrednostjo na predmetih na tržnici in v inventarju
Vrednost vašega inventarja na strani inventarja
Koliko stanejo manjkajoče karte na straneh značk
Znesek na oznakah
Kar dobite po provizijah
Kar plača kupec
Oznake šele od tega zneska naprej
Narečja""",
    "lv": """Steam lapās rāda, ko par spēli zina Steam Idle Automation jūsu datorā, un sāk vai aptur to.
Darbojas
Gaida
Mērķis sasniegts
Izslēgta
Stundas
Sasniegumi
Sākt
Apturēt
Jūsu bezmaksas sarakstā, vēl nav pievienota
Pievienota caur jūsu bezmaksas sarakstu
Vēl nav savienots. Noklikšķiniet uz paplašinājuma ikonas pārlūka augšpusē.
Programma neatbild. Vai tā ir atvērta un vai tās iestatījumos ir ieslēgts pārlūka paplašinājums?
Atslēga ir nepareiza. Vēlreiz nokopējiet savienojuma kodu no programmas.
Par daudz nepareizu atslēgu. Pagaidiet minūti.
Programma paplašinājumam ļauj tikai skatīties. To var mainīt tās iestatījumos.
Šo spēli programmā esat izslēdzis.
Programmas bibliotēkā šīs spēles nav.
Tas neizdevās. Vairāk teikts programmas žurnālā.
Tas nav savienojuma kods. Tas izskatās šādi: 8767:siab_…
Pārlūks savienojumu nav atļāvis. Vēlreiz nospiediet “Savienot” un piekrītiet.
Savienojuma kods
Programmā: Iestatījumi, “Pārlūka paplašinājums”, “Kopēt”.
Savienot
Atvienot
Savienots ar versiju $1
Spēles laiks
Sākt visas
Apturēt visas
Pašlaik darbojas
Nekas nedarbojas.
Gatavs pēc
Pārlādēt bibliotēku
Iestatījumi
Kur
Spēļu lapās veikalā
Kopienas un kolekcijas kāršu lapās
Mazas zīmes uz attēliem sarakstos un meklēšanā
Ko rādīt
Progresa josla
Poga sākšanai un apturēšanai
Vai spēle ir bezmaksas sarakstā
Papildu
Lodziņa vieta
Lapā
Apakšējais labais stūris
Apakšējais kreisais stūris
Paslēpt lodziņu, kad mērķis ir sasniegts
Pirms apturēšanas pajautāt
Vaicāt programmai ik pēc … sekundēm
Skaitlis uz ikonas
Darbojošās spēles
Vēl atvērtās spēles
Nav
Zīmes sarakstos
Visām spēlēm
Spēlēm, kas nav pabeigtas
Tiešām apturēt?
Pauzē
Saglabāts
Cena
Zemākā cena
Zemākā šeit redzētā kopš $1
Tieši tagad par zemāko cenu
$1 virs zemākās cenas
Cena un zemākā cena veikalā
Cenas arī spēlēm, kas jums pieder
Izcelt līdz … % virs zemākās cenas
Tirgū
Pēc maksas atskaitīšanas saņemat
Jums ir
Pēdējās 30 dienas
Pēdējais gads
Diapazons pēdējā gadā
Pārdoti 24 stundās
Priekšmeti jūsu inventārā
Vērtība pēc maksas atskaitīšanas
Priekšmeti bez cenas
Programma nolasa kārtis …
Steam grib pauzi. Turpināsies pēc $1 min.
Steam grib pauzi. Mēģiniet vēlreiz pēc dažām minūtēm.
Programma nav pierakstījusies Steam tīmekļa vietnē.
Steam šai spēlei nerāda nozīmīti ar kārtīm.
Iegūt kāršu cenas
Trūkst $1. līmenim
nekas, jums ir visas kārtis
Trūkst līdz $1. līmenim
Kārtis, ko pašlaik neviens nepārdod
Trūkstošās kārtis
Atvērt Steam pirkuma lapu
Priekšmeta, kura lapa ir atvērta, tirgus vērtība
Mazas zīmes ar vērtību uz tirgus un inventāra priekšmetiem
Jūsu inventāra vērtība inventāra lapā
Cik maksā trūkstošās kārtis nozīmīšu lapās
Summa uz zīmēm
Ko saņemat pēc maksas atskaitīšanas
Ko maksā pircējs
Zīmes tikai no šīs summas
Dialekti""",
    "et": """Näitab Steami lehtedel, mida Steam Idle Automation teie arvutis mängust teab, ning käivitab või peatab selle.
Käib
Ootab
Siht käes
Välja jäetud
Tunnid
Saavutused
Käivita
Peata
Teie tasuta loendis, veel lisamata
Lisatud teie tasuta loendi kaudu
Veel ühendamata. Klõpsake brauseri ülaosas laienduse ikoonil.
Programm ei vasta. Kas see on avatud ja kas brauserilaiendus on selle sätetes sisse lülitatud?
Võti on vale. Kopeerige ühenduskood programmist uuesti.
Liiga palju valesid võtmeid. Oodake minut.
Programm lubab laiendusel ainult vaadata. Saate seda selle sätetes muuta.
Jätsite selle mängu programmis välja.
Programmi teegis seda mängu pole.
See ei õnnestunud. Programmi logi ütleb rohkem.
See pole ühenduskood. See näeb välja selline: 8767:siab_…
Brauser pole ühendust lubanud. Vajutage uuesti „Ühenda“ ja nõustuge.
Ühenduskood
Programmis: Sätted, „Brauserilaiendus“, „Kopeeri“.
Ühenda
Katkesta ühendus
Ühendatud versiooniga $1
Mänguaeg
Käivita kõik
Peata kõik
Mis käib
Midagi ei käi.
Valmis
Laadi teek uuesti
Sätted
Kus
Poe mängulehtedel
Kogukonna ja kogumiskaartide lehtedel
Väikesed märgised piltidel loendites ja otsingus
Mida näidatakse
Edenemisriba
Nupp käivitamiseks ja peatamiseks
Kas mäng on tasuta loendis
Täpsemalt
Kasti koht
Lehe sees
Alumine parem nurk
Alumine vasak nurk
Peida kast, kui siht on käes
Küsi enne peatamist
Küsi programmilt iga … sekundi järel
Arv ikoonil
Käivad mängud
Veel lõpetamata mängud
Mitte midagi
Märgised loendites
Kõik mängud
Mängud, mis pole valmis
Kas tõesti peatada?
Pausil
Salvestatud
Hind
Madalaim hind
Madalaim siin nähtud hind alates $1
Praegu madalaima hinnaga
$1 üle madalaima hinna
Hind ja madalaim hind poes
Hinnad ka mängudel, mis teil olemas on
Tõsta esile kuni … % üle madalaima hinna
Turul
Pärast tasusid saate
Teil on
Viimased 30 päeva
Viimane aasta
Vahemik viimase aasta jooksul
Müüdud 24 tunniga
Esemeid teie inventaris
Väärtus pärast tasusid
Hinnata esemeid
Programm loeb kaarte …
Steam tahab pausi. Jätkub $1 min pärast.
Steam tahab pausi. Proovige mõne minuti pärast uuesti.
Programm pole Steami veebilehele sisse logitud.
Steam ei loetle sellel mängul kaartidega märki.
Hangi kaartide hinnad
Tasemeks $1 on puudu
mitte midagi, teil on kõik kaardid
Puudu kuni tasemeni $1
Kaardid, mida praegu keegi ei müü
Puuduvad kaardid
Ava Steami ostuleht
Selle eseme turuväärtus, mille leht on avatud
Väikesed väärtusega märgised turu ja inventari esemetel
Inventari väärtus inventari lehel
Mida puuduvad kaardid maksavad, märkide lehtedel
Summa märgistel
Mis te pärast tasusid saate
Mis ostja maksab
Märgised alles alates sellest summast
Murded""",
    "ga": """Taispeánann ar leathanaigh Steam a bhfuil ar eolas ag Steam Idle Automation faoi chluiche, agus tosaíonn nó stopann é.
Ag rith
Ag fanacht
Sprioc sroichte
Fágtha ar lár
Uaireanta
Éachtaí
Tosaigh
Stop
Ar do liosta saor in aisce, gan cur leis fós
Curtha leis trí do liosta saor in aisce
Gan cheangal fós. Cliceáil deilbhín na heisínteachta ag barr an bhrabhsálaí.
Ní fhreagraíonn an clár. An bhfuil sé oscailte, agus an bhfuil an eisínteacht brabhsálaí air ina shocruithe?
Tá an eochair mícheart. Cóipeáil an cód ceangail ón gclár arís.
An iomarca eochracha míchearta. Fan nóiméad.
Ní ligeann an clár don eisínteacht ach féachaint. Is féidir leat é sin a athrú ina shocruithe.
D’fhág tú an cluiche seo ar lár sa chlár.
Níl an cluiche seo ag an gclár ina leabharlann.
Níor oibrigh sé sin. Insíonn loga an chláir níos mó.
Ní cód ceangail é sin. Tá cuma 8767:siab_… air
Níor cheadaigh an brabhsálaí an nasc. Brúigh “Ceangail” arís agus aontaigh.
Cód ceangail
Sa chlár: Socruithe, “Eisínteacht brabhsálaí”, “Cóip”.
Ceangail
Dícheangail
Ceangailte le leagan $1
Am imeartha
Tosaigh gach ceann
Stop gach ceann
Ag rith anois
Níl aon rud ag rith.
Déanta i gceann
Athlódáil an leabharlann
Socruithe
Cá háit
Ar leathanaigh chluichí sa siopa
Ar leathanaigh phobail agus chártaí trádála
Comharthaí beaga ar phictiúir i liostaí agus sa chuardach
Cad atá ar taispeáint
Barra dul chun cinn
Cnaipe chun tosú agus stopadh
An bhfuil an cluiche ar an liosta saor in aisce
Casta
Áit an bhosca
Sa leathanach
An cúinne ag bun ar dheis
An cúinne ag bun ar chlé
Folaigh an bosca nuair a shroichtear an sprioc
Fiafraigh roimh stopadh
Fiafraigh den chlár gach … soicind
Uimhir ar an deilbhín
Cluichí ag rith
Cluichí fós oscailte
Dada
Comharthaí i liostaí do
Gach cluiche
Cluichí nach bhfuil déanta
Stopadh i ndáiríre?
Ar sos
Sábháilte
Praghas
An praghas is ísle
An ceann is ísle a facthas anseo ó $1
Ag a phraghas is ísle faoi láthair
$1 os cionn an phraghais is ísle
Praghas agus an praghas is ísle sa siopa
Praghsanna do chluichí atá agat freisin
Aibhsigh suas go … % os cionn an phraghais is ísle
Ar an margadh
Faigheann tú tar éis táillí
Tá agat
Na 30 lá seo caite
An bhliain seo caite
Raon thar an mbliain seo caite
Díolta i 24 uair
Míreanna i d’fhardal
Luach tar éis táillí
Míreanna gan phraghas
Tá an clár ag léamh na gcártaí …
Teastaíonn sos ó Steam. Leantar ar aghaidh i gceann $1 nóim.
Teastaíonn sos ó Steam. Bain triail eile as i gceann cúpla nóiméad.
Níl an clár logáilte isteach ar shuíomh gréasáin Steam.
Ní liostaíonn Steam aon suaitheantas le cártaí don chluiche seo.
Faigh praghsanna na gcártaí
Ar iarraidh do leibhéal $1
dada, tá gach cárta agat
Ar iarraidh suas go leibhéal $1
Cártaí nach bhfuil duine ar bith ag díol faoi láthair
Cártaí ar iarraidh
Oscail leathanach ceannaigh Steam
Margadhluach na míre a bhfuil a leathanach oscailte
Comharthaí beaga leis an luach ar mhíreanna margaidh agus fardail
Luach d’fhardail ar leathanach an fhardail
Costas na gcártaí ar iarraidh ar leathanaigh suaitheantas
Méid ar na comharthaí
A bhfaigheann tú tar éis táillí
A n-íocann an ceannaitheoir
Comharthaí ón méid seo ar aghaidh amháin
Canúintí""",
}


def messages(lang: str) -> bytes:
    lines = TEXTS[lang].split("\n")
    if len(lines) != len(KEYS):
        raise ValueError(f"{lang}: {len(lines)} texts, {len(KEYS)} keys")
    words = {"dir": "rtl" if lang in ("ar", "ur") else "ltr", **dict(zip(KEYS, lines))}
    return (json.dumps({k: {"message": v} for k, v in words.items()}, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


def in_browsers() -> list[str]:
    """The languages a browser picks on its own: all but the dialects."""
    return [lang for lang in TEXTS if lang not in languages.dialects()]


def dialects() -> bytes:
    """``of`` = the language that writes its numbers and dates."""
    about = {row["code"]: row for row in languages.catalog()}
    rows = {c: {"name": about[c]["name"], "of": about[c]["dialect_of"], "texts": dict(zip(KEYS, TEXTS[c].split("\n"), strict=True))}
            for c in languages.dialects() if c in TEXTS}
    text = "// Written by packaging/browser_l10n.py.\nexport const DIALECTS = " + json.dumps(rows, indent=1, ensure_ascii=False) + ";\n"
    return text.encode("utf-8")


def main() -> None:
    DIALECTS.write_bytes(dialects())
    for lang in in_browsers():
        path = TARGET / lang / "messages.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(messages(lang))


if __name__ == "__main__":
    main()
