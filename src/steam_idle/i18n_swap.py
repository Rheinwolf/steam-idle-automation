"""Texts of the card swaps with friends (v5.0.3) in all 17 languages, merged into :data:`i18n.TEXTS`.

One text per line, in the order of ``KEYS``.
"""
from __future__ import annotations

KEYS = tuple("""
inv_view_swap sw_title sw_hint
sw_search sw_load_friends sw_add sw_options sw_go sw_copy sw_open
sw_col_person sw_col_swaps sw_col_read sw_col_give sw_col_get sw_col_difference
sw_state_new sw_state_ok sw_state_private sw_state_error sw_state_opened
sw_empty sw_note sw_none sw_why_new sw_why_private sw_why_error
sw_ask sw_copied sw_message sw_message_get sw_message_give
sw_link_hint sw_link_bad sw_link_other sw_add_yes sw_set_link
sw_again sw_profile sw_forget sw_remove sw_hide sw_skip_game sw_hidden sw_unhide
sw_no_key sw_loading_friends sw_friends_closed sw_friends_done sw_nobody sw_reading sw_done
swap_need swap_need_missing swap_need_even swap_fair swap_fair_missing swap_fair_even swap_fair_any
swap_keep swap_max swap_foil swap_skip_full swap_keep_theirs swap_max_loss swap_skip_games swap_remember_days
swap_most swap_login swap_fill swap_fill_hint swap_only swap_hours
cache_name_card_swaps cache_desc_card_swaps
""".split())

_BLOCKS = {
    "en": """
Card swaps
Swap cards
Compares your spare trading cards with those of your friends and shows swaps one for one: same game, same kind. The app only looks. It never sends, accepts or confirms an offer; you do that yourself on Steam's page.
Find swaps
Load friend list
Add person
Options
Open trade page
Copy message
To the card swaps
Person
Swaps
Read
You give
You get
Price difference
not read yet
read
inventory is private
could not be read
trade page was opened
Nobody here yet. "Find swaps" reads your friends' public inventories. You can add other people with their trade link.
Swaps that fit with {name}: {n}. Mark single ones to use only those.
With {name} nothing fits by your rules right now.
{name} has not been read yet. "Find swaps" does that.
{name} keeps the inventory private. Only {name} can change that in the Steam privacy settings.
Steam did not hand out the cards of {name}. Right-click to try again.
Swaps with {name}: {n}. Now Steam's trade page opens in your browser. Put these cards into the offer there, check both sides and send it yourself. The app sends nothing.
The message is in the clipboard. You can paste it into the Steam chat.
Hi {name}, shall we swap trading cards one for one?
You would get:
You would give me:
Trade link, profile link or SteamID
That is not a trade link, profile link or SteamID. Profile links with a chosen name do not work; the trade link always does.
This link belongs to somebody else.
Save
Enter trade link
Read again
Open Steam profile
Forget the opened offer
Remove from the list
Never ask this person
Skip this game
People who are never asked: {n}
Ask them again
The friend list needs your Steam Web API key (Settings → Account). Without it you can add people by their trade link.
Loading friend list …
Steam does not hand out your friend list. Is it public, and is the Web API key right? You can also add people by their trade link.
Friends loaded: {n}
There is nobody to compare with. Load your friend list or add a person.
Reading the cards of {name} ({n} of {total})
Inventories read: {people}. People with matching swaps: {some}. Swaps in total: {swaps}.
You get:
only cards you do not have (recommended)
also cards you have at least two fewer of
The other person gets:
only cards they do not have (recommended)
also cards they have at least two fewer of
any card
How many of each card you keep:
At most this many swaps per offer (0 = all):
Swap foil cards too (foil only for foil)
Leave out badges that are already at the highest level
How many of each card the other person keeps:
Your card may be worth at most this much more (0 = any amount):
Skip these games (AppIDs):
Set the cards of an opened offer aside for so many days (0 = no):
At most this many people per search (0 = all):
Read with your own login (also shows inventories open to friends only)
Name the cards in the link to the trade page
Steam itself ignores this. With the SteamDB browser extension the cards are placed into the offer right away.
Only list people with matching swaps
Cards of friends count as current for so many hours:
Cards of friends
Your friend list and the trading cards of the people you compared with.
""",
    "de": """
Kartentausch
Karten tauschen
Vergleicht deine doppelten Sammelkarten mit denen deiner Freunde und zeigt Tausche eins zu eins: gleiches Spiel, gleiche Art. Das Programm schaut nur. Es verschickt, nimmt oder bestätigt nie ein Angebot; das machst du selbst auf Steams Seite.
Tauschpaare suchen
Freundesliste laden
Person hinzufügen
Optionen
Tauschseite öffnen
Nachricht kopieren
Zum Kartentausch
Person
Tausche
Gelesen
Du gibst
Du bekommst
Preisunterschied
noch nicht gelesen
gelesen
Inventar ist privat
nicht lesbar
Tauschseite wurde geöffnet
Hier ist noch niemand. „Tauschpaare suchen“ liest die öffentlichen Inventare deiner Freunde. Andere Leute kannst du mit ihrem Tauschlink hinzufügen.
Passende Tausche mit {name}: {n}. Markiere einzelne, um nur diese zu nehmen.
Mit {name} passt nach deinen Regeln gerade nichts.
{name} wurde noch nicht gelesen. „Tauschpaare suchen“ erledigt das.
{name} hält das Inventar privat. Ändern kann das nur {name} in den Steam-Einstellungen zur Privatsphäre.
Steam hat die Karten von {name} nicht herausgegeben. Mit Rechtsklick geht es noch einmal.
Tausche mit {name}: {n}. Jetzt öffnet sich Steams Tauschseite im Browser. Lege dort diese Karten ins Angebot, prüfe beide Seiten und schicke es selbst ab. Das Programm verschickt nichts.
Die Nachricht liegt in der Zwischenablage. Du kannst sie im Steam-Chat einfügen.
Hi {name}, wollen wir Sammelkarten eins zu eins tauschen?
Du bekommst:
Du gibst mir:
Tauschlink, Profillink oder SteamID
Das ist kein Tauschlink, Profillink und keine SteamID. Profillinks mit Wunschnamen gehen nicht, der Tauschlink geht immer.
Dieser Link gehört zu jemand anderem.
Speichern
Tauschlink eintragen
Neu lesen
Steam-Profil öffnen
Geöffnetes Angebot vergessen
Aus der Liste nehmen
Diese Person nie fragen
Dieses Spiel auslassen
Personen, die nie gefragt werden: {n}
Wieder fragen
Für die Freundesliste braucht es deinen Steam-Web-API-Schlüssel (Einstellungen → Konto). Ohne ihn kannst du Leute über ihren Tauschlink hinzufügen.
Lade die Freundesliste …
Steam gibt deine Freundesliste nicht heraus. Ist sie öffentlich und der Web-API-Schlüssel richtig? Du kannst Leute auch über ihren Tauschlink hinzufügen.
Freunde geladen: {n}
Es gibt niemanden zum Vergleichen. Lade deine Freundesliste oder füge eine Person hinzu.
Lese die Karten von {name} ({n} von {total})
Gelesene Inventare: {people}. Personen mit passenden Tauschen: {some}. Tausche insgesamt: {swaps}.
Du bekommst:
nur Karten, die dir fehlen (empfohlen)
auch Karten, von denen du mindestens zwei weniger hast
Die andere Person bekommt:
nur Karten, die ihr fehlen (empfohlen)
auch Karten, von denen sie mindestens zwei weniger hat
irgendeine Karte
So viele Stück jeder Karte behältst du:
Höchstens so viele Tausche je Angebot (0 = alle):
Auch Glanzkarten tauschen (nur gegen Glanzkarten)
Abzeichen auslassen, die schon auf der höchsten Stufe sind
So viele Stück jeder Karte behält die andere Person:
Deine Karte darf höchstens so viel mehr wert sein (0 = egal):
Diese Spiele auslassen (AppIDs):
Karten eines geöffneten Angebots so viele Tage zurücklegen (0 = nein):
Höchstens so viele Personen je Suche (0 = alle):
Mit deiner Anmeldung lesen (zeigt auch Inventare nur für Freunde)
Karten im Link zur Tauschseite nennen
Steam selbst übergeht das. Mit der Browser-Erweiterung von SteamDB liegen die Karten gleich im Angebot.
Nur Personen mit passenden Tauschen zeigen
Karten von Freunden gelten so viele Stunden als aktuell:
Karten von Freunden
Deine Freundesliste und die Sammelkarten der Leute, mit denen du verglichen hast.
""",
    "fr": """
Échange de cartes
Échanger des cartes
Compare vos cartes en double avec celles de vos amis et montre les échanges un contre un : même jeu, même type. L'application ne fait que regarder. Elle n'envoie, n'accepte et ne confirme jamais d'offre ; vous le faites vous-même sur la page de Steam.
Chercher des échanges
Charger la liste d'amis
Ajouter une personne
Options
Ouvrir la page d'échange
Copier le message
Vers l'échange de cartes
Personne
Échanges
Lu il y a
Vous donnez
Vous recevez
Différence de prix
pas encore lu
lu
inventaire privé
illisible
page d'échange ouverte
Personne ici pour l'instant. « Chercher des échanges » lit les inventaires publics de vos amis. Vous pouvez ajouter d'autres personnes avec leur lien d'échange.
Échanges possibles avec {name} : {n}. Sélectionnez-en certains pour n'utiliser que ceux-là.
Avec {name}, rien ne correspond à vos règles pour l'instant.
{name} n'a pas encore été lu. « Chercher des échanges » s'en charge.
L'inventaire de {name} est privé. Seul {name} peut le changer dans les paramètres de confidentialité de Steam.
Steam n'a pas donné les cartes de {name}. Clic droit pour réessayer.
Échanges avec {name} : {n}. La page d'échange de Steam s'ouvre maintenant dans votre navigateur. Mettez-y ces cartes dans l'offre, vérifiez les deux côtés et envoyez-la vous-même. L'application n'envoie rien.
Le message est dans le presse-papiers. Vous pouvez le coller dans le chat Steam.
Salut {name}, on échange des cartes une contre une ?
Tu recevrais :
Tu me donnerais :
Lien d'échange, lien de profil ou SteamID
Ce n'est ni un lien d'échange, ni un lien de profil, ni un SteamID. Les liens de profil avec un nom choisi ne marchent pas ; le lien d'échange marche toujours.
Ce lien appartient à quelqu'un d'autre.
Enregistrer
Saisir le lien d'échange
Relire
Ouvrir le profil Steam
Oublier l'offre ouverte
Retirer de la liste
Ne jamais demander à cette personne
Ignorer ce jeu
Personnes jamais demandées : {n}
Leur redemander
La liste d'amis demande votre clé Web API Steam (Paramètres → Compte). Sans elle, vous pouvez ajouter des personnes avec leur lien d'échange.
Chargement de la liste d'amis …
Steam ne donne pas votre liste d'amis. Est-elle publique et la clé Web API est-elle juste ? Vous pouvez aussi ajouter des personnes avec leur lien d'échange.
Amis chargés : {n}
Il n'y a personne à comparer. Chargez votre liste d'amis ou ajoutez une personne.
Lecture des cartes de {name} ({n} sur {total})
Inventaires lus : {people}. Personnes avec des échanges possibles : {some}. Échanges en tout : {swaps}.
Vous recevez :
seulement des cartes que vous n'avez pas (recommandé)
aussi des cartes dont vous avez au moins deux de moins
L'autre personne reçoit :
seulement des cartes qu'elle n'a pas (recommandé)
aussi des cartes dont elle a au moins deux de moins
n'importe quelle carte
Exemplaires de chaque carte que vous gardez :
Nombre maximal d'échanges par offre (0 = tous) :
Échanger aussi les cartes brillantes (brillante contre brillante seulement)
Laisser de côté les badges déjà au niveau maximal
Exemplaires de chaque carte que l'autre personne garde :
Votre carte peut valoir au plus autant de plus (0 = peu importe) :
Ignorer ces jeux (AppID) :
Réserver les cartes d'une offre ouverte pendant tant de jours (0 = non) :
Nombre maximal de personnes par recherche (0 = toutes) :
Lire avec votre connexion (montre aussi les inventaires réservés aux amis)
Nommer les cartes dans le lien vers la page d'échange
Steam lui-même l'ignore. Avec l'extension de navigateur SteamDB, les cartes sont placées tout de suite dans l'offre.
Ne montrer que les personnes avec des échanges possibles
Les cartes des amis restent à jour pendant tant d'heures :
Cartes des amis
Votre liste d'amis et les cartes des personnes avec qui vous avez comparé.
""",
    "es": """
Cambio de cromos
Cambiar cromos
Compara tus cromos repetidos con los de tus amigos y muestra cambios uno por uno: mismo juego, mismo tipo. El programa solo mira. Nunca envía, acepta ni confirma una oferta; eso lo haces tú en la página de Steam.
Buscar cambios
Cargar lista de amigos
Añadir persona
Opciones
Abrir página de intercambio
Copiar mensaje
Ir al cambio de cromos
Persona
Cambios
Leído hace
Das
Recibes
Diferencia de precio
aún sin leer
leído
el inventario es privado
no se pudo leer
se abrió la página de intercambio
Aún no hay nadie. «Buscar cambios» lee los inventarios públicos de tus amigos. Puedes añadir a otras personas con su enlace de intercambio.
Cambios posibles con {name}: {n}. Marca algunos para usar solo esos.
Con {name} no encaja nada ahora mismo según tus reglas.
{name} aún no se ha leído. «Buscar cambios» lo hace.
{name} tiene el inventario en privado. Solo {name} puede cambiarlo en los ajustes de privacidad de Steam.
Steam no entregó los cromos de {name}. Haz clic derecho para intentarlo otra vez.
Cambios con {name}: {n}. Ahora se abre la página de intercambio de Steam en tu navegador. Pon allí estos cromos en la oferta, revisa los dos lados y envíala tú. El programa no envía nada.
El mensaje está en el portapapeles. Puedes pegarlo en el chat de Steam.
Hola, {name}, ¿cambiamos cromos uno por uno?
Tú recibirías:
Tú me darías:
Enlace de intercambio, enlace de perfil o SteamID
Eso no es un enlace de intercambio, un enlace de perfil ni un SteamID. Los enlaces de perfil con nombre elegido no sirven; el enlace de intercambio sirve siempre.
Este enlace es de otra persona.
Guardar
Introducir enlace de intercambio
Leer de nuevo
Abrir perfil de Steam
Olvidar la oferta abierta
Quitar de la lista
No preguntar nunca a esta persona
Omitir este juego
Personas a las que nunca se pregunta: {n}
Volver a preguntarles
La lista de amigos necesita tu clave Web API de Steam (Ajustes → Cuenta). Sin ella puedes añadir personas con su enlace de intercambio.
Cargando lista de amigos …
Steam no entrega tu lista de amigos. ¿Es pública y es correcta la clave Web API? También puedes añadir personas con su enlace de intercambio.
Amigos cargados: {n}
No hay nadie con quien comparar. Carga tu lista de amigos o añade una persona.
Leyendo los cromos de {name} ({n} de {total})
Inventarios leídos: {people}. Personas con cambios posibles: {some}. Cambios en total: {swaps}.
Recibes:
solo cromos que no tienes (recomendado)
también cromos de los que tienes al menos dos menos
La otra persona recibe:
solo cromos que no tiene (recomendado)
también cromos de los que tiene al menos dos menos
cualquier cromo
Cuántos de cada cromo te quedas:
Máximo de cambios por oferta (0 = todos):
Cambiar también cromos brillantes (solo brillante por brillante)
Omitir insignias que ya están al nivel máximo
Cuántos de cada cromo se queda la otra persona:
Tu cromo puede valer como máximo esto más (0 = da igual):
Omitir estos juegos (AppID):
Reservar los cromos de una oferta abierta tantos días (0 = no):
Máximo de personas por búsqueda (0 = todas):
Leer con tu sesión (muestra también inventarios solo para amigos)
Nombrar los cromos en el enlace a la página de intercambio
Steam en sí lo ignora. Con la extensión de navegador de SteamDB los cromos quedan puestos en la oferta al momento.
Mostrar solo personas con cambios posibles
Los cromos de amigos valen como actuales tantas horas:
Cromos de amigos
Tu lista de amigos y los cromos de las personas con las que has comparado.
""",
    "it": """
Scambio carte
Scambia carte
Confronta le tue carte doppie con quelle dei tuoi amici e mostra scambi uno a uno: stesso gioco, stesso tipo. Il programma guarda soltanto. Non invia, accetta o conferma mai un'offerta; lo fai tu sulla pagina di Steam.
Cerca scambi
Carica lista amici
Aggiungi persona
Opzioni
Apri pagina di scambio
Copia messaggio
Allo scambio carte
Persona
Scambi
Letto da
Dai
Ricevi
Differenza di prezzo
non ancora letto
letto
l'inventario è privato
non leggibile
pagina di scambio aperta
Qui non c'è ancora nessuno. «Cerca scambi» legge gli inventari pubblici dei tuoi amici. Puoi aggiungere altre persone con il loro link di scambio.
Scambi possibili con {name}: {n}. Selezionane alcuni per usare solo quelli.
Con {name} ora non c'è nulla che rispetti le tue regole.
{name} non è stato ancora letto. Ci pensa «Cerca scambi».
{name} tiene l'inventario privato. Solo {name} può cambiarlo nelle impostazioni sulla privacy di Steam.
Steam non ha fornito le carte di {name}. Clic destro per riprovare.
Scambi con {name}: {n}. Ora si apre la pagina di scambio di Steam nel browser. Metti lì queste carte nell'offerta, controlla entrambi i lati e inviala tu. Il programma non invia nulla.
Il messaggio è negli appunti. Puoi incollarlo nella chat di Steam.
Ciao {name}, scambiamo carte una a una?
Riceveresti:
Mi daresti:
Link di scambio, link del profilo o SteamID
Non è un link di scambio, un link del profilo o uno SteamID. I link del profilo con un nome scelto non funzionano; il link di scambio funziona sempre.
Questo link è di un'altra persona.
Salva
Inserisci link di scambio
Leggi di nuovo
Apri profilo Steam
Dimentica l'offerta aperta
Togli dalla lista
Non chiedere mai a questa persona
Salta questo gioco
Persone a cui non si chiede mai: {n}
Chiedi di nuovo a loro
La lista amici richiede la tua chiave Web API di Steam (Impostazioni → Account). Senza, puoi aggiungere persone con il loro link di scambio.
Carico la lista amici …
Steam non fornisce la tua lista amici. È pubblica e la chiave Web API è giusta? Puoi anche aggiungere persone con il loro link di scambio.
Amici caricati: {n}
Non c'è nessuno con cui confrontare. Carica la lista amici o aggiungi una persona.
Leggo le carte di {name} ({n} di {total})
Inventari letti: {people}. Persone con scambi possibili: {some}. Scambi in tutto: {swaps}.
Ricevi:
solo carte che non hai (consigliato)
anche carte di cui hai almeno due copie in meno
L'altra persona riceve:
solo carte che non ha (consigliato)
anche carte di cui ha almeno due copie in meno
qualsiasi carta
Quante copie di ogni carta tieni:
Massimo di scambi per offerta (0 = tutti):
Scambia anche carte foil (solo foil con foil)
Salta le medaglie già al livello massimo
Quante copie di ogni carta tiene l'altra persona:
La tua carta può valere al massimo questo in più (0 = non importa):
Salta questi giochi (AppID):
Riserva le carte di un'offerta aperta per tanti giorni (0 = no):
Massimo di persone per ricerca (0 = tutte):
Leggi con il tuo accesso (mostra anche gli inventari solo per amici)
Indica le carte nel link alla pagina di scambio
Steam da solo lo ignora. Con l'estensione per browser di SteamDB le carte finiscono subito nell'offerta.
Mostra solo persone con scambi possibili
Le carte degli amici valgono come attuali per tante ore:
Carte degli amici
La tua lista amici e le carte delle persone con cui hai confrontato.
""",
    "pt-BR": """
Troca de cartas
Trocar cartas
Compara suas cartas repetidas com as dos seus amigos e mostra trocas uma por uma: mesmo jogo, mesmo tipo. O programa só olha. Ele nunca envia, aceita ou confirma uma oferta; isso você faz na página do Steam.
Procurar trocas
Carregar lista de amigos
Adicionar pessoa
Opções
Abrir página de troca
Copiar mensagem
Para a troca de cartas
Pessoa
Trocas
Lido há
Você dá
Você recebe
Diferença de preço
ainda não lido
lido
o inventário é privado
não foi possível ler
página de troca aberta
Ainda não há ninguém aqui. "Procurar trocas" lê os inventários públicos dos seus amigos. Você pode adicionar outras pessoas com o link de troca delas.
Trocas possíveis com {name}: {n}. Marque algumas para usar só essas.
Com {name} nada combina com as suas regras agora.
{name} ainda não foi lido. "Procurar trocas" faz isso.
{name} mantém o inventário privado. Só {name} pode mudar isso nas configurações de privacidade do Steam.
O Steam não entregou as cartas de {name}. Clique com o botão direito para tentar de novo.
Trocas com {name}: {n}. Agora a página de troca do Steam abre no seu navegador. Coloque lá estas cartas na oferta, confira os dois lados e envie você mesmo. O programa não envia nada.
A mensagem está na área de transferência. Você pode colar no chat do Steam.
Oi {name}, vamos trocar cartas uma por uma?
Você receberia:
Você me daria:
Link de troca, link do perfil ou SteamID
Isso não é um link de troca, link do perfil nem SteamID. Links de perfil com nome escolhido não funcionam; o link de troca sempre funciona.
Este link é de outra pessoa.
Salvar
Informar link de troca
Ler de novo
Abrir perfil do Steam
Esquecer a oferta aberta
Tirar da lista
Nunca perguntar a esta pessoa
Pular este jogo
Pessoas que nunca são consultadas: {n}
Consultar de novo
A lista de amigos precisa da sua chave Web API do Steam (Configurações → Conta). Sem ela você pode adicionar pessoas pelo link de troca.
Carregando lista de amigos …
O Steam não entrega a sua lista de amigos. Ela é pública e a chave Web API está certa? Você também pode adicionar pessoas pelo link de troca.
Amigos carregados: {n}
Não há ninguém para comparar. Carregue sua lista de amigos ou adicione uma pessoa.
Lendo as cartas de {name} ({n} de {total})
Inventários lidos: {people}. Pessoas com trocas possíveis: {some}. Trocas no total: {swaps}.
Você recebe:
só cartas que você não tem (recomendado)
também cartas das quais você tem pelo menos duas a menos
A outra pessoa recebe:
só cartas que ela não tem (recomendado)
também cartas das quais ela tem pelo menos duas a menos
qualquer carta
Quantas de cada carta você guarda:
Máximo de trocas por oferta (0 = todas):
Trocar também cartas brilhantes (só brilhante por brilhante)
Pular insígnias que já estão no nível máximo
Quantas de cada carta a outra pessoa guarda:
Sua carta pode valer no máximo isto a mais (0 = tanto faz):
Pular estes jogos (AppIDs):
Reservar as cartas de uma oferta aberta por tantos dias (0 = não):
Máximo de pessoas por busca (0 = todas):
Ler com o seu login (mostra também inventários só para amigos)
Citar as cartas no link para a página de troca
O próprio Steam ignora isso. Com a extensão de navegador do SteamDB as cartas já entram na oferta.
Mostrar só pessoas com trocas possíveis
As cartas dos amigos valem como atuais por tantas horas:
Cartas dos amigos
Sua lista de amigos e as cartas das pessoas com quem você comparou.
""",
    "nl": """
Kaarten ruilen
Kaarten ruilen
Vergelijkt je dubbele ruilkaarten met die van je vrienden en toont ruilen één tegen één: zelfde spel, zelfde soort. Het programma kijkt alleen. Het verstuurt, accepteert of bevestigt nooit een aanbod; dat doe je zelf op de pagina van Steam.
Ruilen zoeken
Vriendenlijst laden
Persoon toevoegen
Opties
Ruilpagina openen
Bericht kopiëren
Naar kaarten ruilen
Persoon
Ruilen
Gelezen
Jij geeft
Jij krijgt
Prijsverschil
nog niet gelezen
gelezen
inventaris is privé
niet leesbaar
ruilpagina is geopend
Hier is nog niemand. "Ruilen zoeken" leest de openbare inventarissen van je vrienden. Andere mensen voeg je toe met hun ruillink.
Passende ruilen met {name}: {n}. Markeer losse ruilen om alleen die te gebruiken.
Met {name} past er volgens jouw regels nu niets.
{name} is nog niet gelezen. "Ruilen zoeken" doet dat.
{name} houdt de inventaris privé. Alleen {name} kan dat wijzigen in de privacy-instellingen van Steam.
Steam gaf de kaarten van {name} niet vrij. Klik met rechts om het opnieuw te proberen.
Ruilen met {name}: {n}. Nu opent de ruilpagina van Steam in je browser. Leg daar deze kaarten in het aanbod, controleer beide kanten en verstuur het zelf. Het programma verstuurt niets.
Het bericht staat op het klembord. Je kunt het in de Steam-chat plakken.
Hoi {name}, zullen we kaarten één tegen één ruilen?
Jij krijgt:
Jij geeft mij:
Ruillink, profiellink of SteamID
Dat is geen ruillink, profiellink of SteamID. Profiellinks met een gekozen naam werken niet; de ruillink werkt altijd.
Deze link is van iemand anders.
Opslaan
Ruillink invullen
Opnieuw lezen
Steam-profiel openen
Geopend aanbod vergeten
Uit de lijst halen
Deze persoon nooit vragen
Dit spel overslaan
Mensen die nooit worden gevraagd: {n}
Weer vragen
De vriendenlijst heeft je Steam Web API-sleutel nodig (Instellingen → Account). Zonder sleutel kun je mensen toevoegen met hun ruillink.
Vriendenlijst laden …
Steam geeft je vriendenlijst niet vrij. Is die openbaar en klopt de Web API-sleutel? Je kunt mensen ook toevoegen met hun ruillink.
Vrienden geladen: {n}
Er is niemand om mee te vergelijken. Laad je vriendenlijst of voeg een persoon toe.
Kaarten van {name} lezen ({n} van {total})
Gelezen inventarissen: {people}. Mensen met passende ruilen: {some}. Ruilen in totaal: {swaps}.
Jij krijgt:
alleen kaarten die je niet hebt (aanbevolen)
ook kaarten waarvan je er minstens twee minder hebt
De ander krijgt:
alleen kaarten die diegene niet heeft (aanbevolen)
ook kaarten waarvan diegene er minstens twee minder heeft
elke kaart
Hoeveel van elke kaart je houdt:
Hoogstens zoveel ruilen per aanbod (0 = alle):
Ook glanskaarten ruilen (alleen glans tegen glans)
Badges overslaan die al op het hoogste niveau zijn
Hoeveel van elke kaart de ander houdt:
Jouw kaart mag hoogstens zoveel meer waard zijn (0 = maakt niet uit):
Deze spellen overslaan (AppID's):
Kaarten van een geopend aanbod zoveel dagen vrijhouden (0 = nee):
Hoogstens zoveel mensen per zoekactie (0 = iedereen):
Lezen met je eigen login (toont ook inventarissen alleen voor vrienden)
Kaarten noemen in de link naar de ruilpagina
Steam zelf negeert dit. Met de browserextensie van SteamDB liggen de kaarten meteen in het aanbod.
Alleen mensen met passende ruilen tonen
Kaarten van vrienden gelden zoveel uur als actueel:
Kaarten van vrienden
Je vriendenlijst en de ruilkaarten van de mensen met wie je hebt vergeleken.
""",
    "pl": """
Wymiana kart
Wymiana kart
Porównuje twoje zdublowane karty z kartami znajomych i pokazuje wymiany jeden za jeden: ta sama gra, ten sam rodzaj. Program tylko patrzy. Nigdy nie wysyła, nie przyjmuje ani nie potwierdza oferty; robisz to samodzielnie na stronie Steam.
Szukaj wymian
Wczytaj listę znajomych
Dodaj osobę
Opcje
Otwórz stronę wymiany
Kopiuj wiadomość
Do wymiany kart
Osoba
Wymiany
Odczytano
Dajesz
Dostajesz
Różnica cen
jeszcze nie odczytano
odczytano
ekwipunek jest prywatny
nie udało się odczytać
otwarto stronę wymiany
Nikogo tu jeszcze nie ma. „Szukaj wymian” odczytuje publiczne ekwipunki znajomych. Inne osoby możesz dodać za pomocą ich linku wymiany.
Pasujące wymiany z {name}: {n}. Zaznacz wybrane, aby użyć tylko ich.
Z {name} nic teraz nie pasuje według twoich reguł.
{name}: jeszcze nie odczytano. Zrobi to „Szukaj wymian”.
{name} ma prywatny ekwipunek. Tylko {name} może to zmienić w ustawieniach prywatności Steam.
Steam nie udostępnił kart {name}. Kliknij prawym przyciskiem, aby spróbować ponownie.
Wymiany z {name}: {n}. Teraz w przeglądarce otworzy się strona wymiany Steam. Włóż tam te karty do oferty, sprawdź obie strony i wyślij ją samodzielnie. Program niczego nie wysyła.
Wiadomość jest w schowku. Możesz ją wkleić na czacie Steam.
Cześć {name}, wymienimy się kartami jeden za jeden?
Dostajesz:
Dajesz mi:
Link wymiany, link do profilu lub SteamID
To nie jest link wymiany, link do profilu ani SteamID. Linki do profilu z wybraną nazwą nie działają; link wymiany działa zawsze.
Ten link należy do kogoś innego.
Zapisz
Podaj link wymiany
Odczytaj ponownie
Otwórz profil Steam
Zapomnij otwartą ofertę
Usuń z listy
Nigdy nie pytaj tej osoby
Pomiń tę grę
Osoby, które nigdy nie są pytane: {n}
Pytaj je znowu
Lista znajomych wymaga klucza Steam Web API (Ustawienia → Konto). Bez niego możesz dodawać osoby za pomocą ich linku wymiany.
Wczytywanie listy znajomych …
Steam nie udostępnia twojej listy znajomych. Czy jest publiczna, a klucz Web API poprawny? Możesz też dodawać osoby za pomocą ich linku wymiany.
Wczytani znajomi: {n}
Nie ma z kim porównać. Wczytaj listę znajomych lub dodaj osobę.
Odczytywanie kart: {name} ({n} z {total})
Odczytane ekwipunki: {people}. Osoby z pasującymi wymianami: {some}. Wymiany łącznie: {swaps}.
Dostajesz:
tylko karty, których nie masz (zalecane)
także karty, których masz co najmniej dwie mniej
Druga osoba dostaje:
tylko karty, których nie ma (zalecane)
także karty, których ma co najmniej dwie mniej
dowolną kartę
Ile sztuk każdej karty zatrzymujesz:
Najwyżej tyle wymian w ofercie (0 = wszystkie):
Wymieniaj też karty foliowane (tylko foliowana za foliowaną)
Pomijaj odznaki, które mają już najwyższy poziom
Ile sztuk każdej karty zatrzymuje druga osoba:
Twoja karta może być warta najwyżej tyle więcej (0 = bez znaczenia):
Pomijaj te gry (AppID):
Rezerwuj karty z otwartej oferty na tyle dni (0 = nie):
Najwyżej tyle osób na wyszukiwanie (0 = wszystkie):
Czytaj z własnym logowaniem (pokazuje też ekwipunki tylko dla znajomych)
Podawaj karty w linku do strony wymiany
Sam Steam to ignoruje. Z rozszerzeniem SteamDB do przeglądarki karty od razu trafiają do oferty.
Pokazuj tylko osoby z pasującymi wymianami
Karty znajomych są aktualne przez tyle godzin:
Karty znajomych
Twoja lista znajomych i karty osób, z którymi porównano.
""",
    "ru": """
Обмен карточками
Обмен карточками
Сравнивает ваши лишние карточки с карточками друзей и показывает обмены один к одному: та же игра, тот же вид. Программа только смотрит. Она никогда не отправляет, не принимает и не подтверждает предложения; это вы делаете сами на странице Steam.
Искать обмены
Загрузить список друзей
Добавить человека
Настройки
Открыть страницу обмена
Копировать сообщение
К обмену карточками
Человек
Обмены
Прочитано
Вы отдаёте
Вы получаете
Разница в цене
ещё не прочитано
прочитано
инвентарь закрыт
не удалось прочитать
страница обмена открыта
Здесь пока никого нет. «Искать обмены» читает открытые инвентари ваших друзей. Других людей можно добавить по их ссылке на обмен.
Подходящих обменов с {name}: {n}. Отметьте отдельные, чтобы взять только их.
С {name} по вашим правилам сейчас ничего не подходит.
{name}: ещё не прочитано. Это делает «Искать обмены».
У {name} закрытый инвентарь. Изменить это может только {name} в настройках приватности Steam.
Steam не отдал карточки {name}. Щёлкните правой кнопкой, чтобы попробовать ещё раз.
Обменов с {name}: {n}. Сейчас в браузере откроется страница обмена Steam. Положите там эти карточки в предложение, проверьте обе стороны и отправьте его сами. Программа ничего не отправляет.
Сообщение в буфере обмена. Его можно вставить в чат Steam.
Привет, {name}! Обменяемся карточками один к одному?
Ты получишь:
Ты отдашь мне:
Ссылка на обмен, ссылка на профиль или SteamID
Это не ссылка на обмен, не ссылка на профиль и не SteamID. Ссылки на профиль с выбранным именем не подходят; ссылка на обмен подходит всегда.
Эта ссылка принадлежит другому человеку.
Сохранить
Указать ссылку на обмен
Прочитать заново
Открыть профиль Steam
Забыть открытое предложение
Убрать из списка
Никогда не спрашивать этого человека
Пропускать эту игру
Людей, которых никогда не спрашивают: {n}
Снова спрашивать их
Для списка друзей нужен ваш ключ Steam Web API (Настройки → Аккаунт). Без него людей можно добавлять по их ссылке на обмен.
Загрузка списка друзей …
Steam не отдаёт ваш список друзей. Он открыт, и ключ Web API верный? Людей можно добавить и по их ссылке на обмен.
Загружено друзей: {n}
Сравнивать не с кем. Загрузите список друзей или добавьте человека.
Чтение карточек {name} ({n} из {total})
Прочитано инвентарей: {people}. Людей с подходящими обменами: {some}. Всего обменов: {swaps}.
Вы получаете:
только карточки, которых у вас нет (рекомендуется)
также карточки, которых у вас хотя бы на две меньше
Другой человек получает:
только карточки, которых у него нет (рекомендуется)
также карточки, которых у него хотя бы на две меньше
любую карточку
Сколько штук каждой карточки вы оставляете:
Не больше обменов в предложении (0 = все):
Менять и металлические карточки (только на металлические)
Пропускать значки, которые уже на высшем уровне
Сколько штук каждой карточки остаётся у другого человека:
Ваша карточка может стоить дороже не более чем на (0 = неважно):
Пропускать эти игры (AppID):
Придерживать карточки открытого предложения столько дней (0 = нет):
Не больше людей за один поиск (0 = все):
Читать с вашим входом (видны и инвентари только для друзей)
Указывать карточки в ссылке на страницу обмена
Сам Steam это не учитывает. С браузерным расширением SteamDB карточки сразу попадают в предложение.
Показывать только людей с подходящими обменами
Карточки друзей считаются свежими столько часов:
Карточки друзей
Ваш список друзей и карточки людей, с которыми вы сравнивали.
""",
    "uk": """
Обмін картками
Обмін картками
Порівнює ваші зайві картки з картками друзів і показує обміни один до одного: та сама гра, той самий вид. Програма лише дивиться. Вона ніколи не надсилає, не приймає і не підтверджує пропозицій; це ви робите самі на сторінці Steam.
Шукати обміни
Завантажити список друзів
Додати людину
Параметри
Відкрити сторінку обміну
Копіювати повідомлення
До обміну картками
Людина
Обміни
Прочитано
Ви віддаєте
Ви отримуєте
Різниця в ціні
ще не прочитано
прочитано
інвентар закритий
не вдалося прочитати
сторінку обміну відкрито
Тут поки нікого немає. «Шукати обміни» читає відкриті інвентарі ваших друзів. Інших людей можна додати за їхнім посиланням на обмін.
Відповідних обмінів з {name}: {n}. Позначте окремі, щоб узяти лише їх.
З {name} за вашими правилами зараз нічого не підходить.
{name}: ще не прочитано. Це робить «Шукати обміни».
У {name} закритий інвентар. Змінити це може лише {name} у налаштуваннях приватності Steam.
Steam не віддав картки {name}. Клацніть правою кнопкою, щоб спробувати ще раз.
Обмінів з {name}: {n}. Зараз у браузері відкриється сторінка обміну Steam. Покладіть там ці картки в пропозицію, перевірте обидві сторони й надішліть її самі. Програма нічого не надсилає.
Повідомлення в буфері обміну. Його можна вставити в чат Steam.
Привіт, {name}! Обміняємося картками один до одного?
Ти отримаєш:
Ти віддаси мені:
Посилання на обмін, посилання на профіль або SteamID
Це не посилання на обмін, не посилання на профіль і не SteamID. Посилання на профіль з обраним ім'ям не підходять; посилання на обмін підходить завжди.
Це посилання належить іншій людині.
Зберегти
Вказати посилання на обмін
Прочитати знову
Відкрити профіль Steam
Забути відкриту пропозицію
Прибрати зі списку
Ніколи не питати цю людину
Пропускати цю гру
Людей, яких ніколи не питають: {n}
Знову питати їх
Для списку друзів потрібен ваш ключ Steam Web API (Налаштування → Обліковий запис). Без нього людей можна додавати за їхнім посиланням на обмін.
Завантаження списку друзів …
Steam не віддає ваш список друзів. Він відкритий, і ключ Web API правильний? Людей можна додати й за їхнім посиланням на обмін.
Завантажено друзів: {n}
Немає з ким порівнювати. Завантажте список друзів або додайте людину.
Читання карток {name} ({n} з {total})
Прочитано інвентарів: {people}. Людей з відповідними обмінами: {some}. Усього обмінів: {swaps}.
Ви отримуєте:
лише картки, яких у вас немає (рекомендовано)
також картки, яких у вас щонайменше на дві менше
Інша людина отримує:
лише картки, яких у неї немає (рекомендовано)
також картки, яких у неї щонайменше на дві менше
будь-яку картку
Скільки штук кожної картки ви залишаєте:
Не більше обмінів у пропозиції (0 = усі):
Міняти й металеві картки (лише на металеві)
Пропускати значки, які вже на найвищому рівні
Скільки штук кожної картки лишається в іншої людини:
Ваша картка може коштувати дорожче не більш як на (0 = байдуже):
Пропускати ці ігри (AppID):
Притримувати картки відкритої пропозиції стільки днів (0 = ні):
Не більше людей за один пошук (0 = усі):
Читати з вашим входом (видно й інвентарі лише для друзів)
Вказувати картки в посиланні на сторінку обміну
Сам Steam цього не враховує. З браузерним розширенням SteamDB картки одразу потрапляють у пропозицію.
Показувати лише людей з відповідними обмінами
Картки друзів вважаються свіжими стільки годин:
Картки друзів
Ваш список друзів і картки людей, з якими ви порівнювали.
""",
    "tr": """
Kart takası
Kart takası
Fazla kartlarını arkadaşlarının kartlarıyla karşılaştırır ve bire bir takasları gösterir: aynı oyun, aynı tür. Program yalnızca bakar. Hiçbir zaman teklif göndermez, kabul etmez veya onaylamaz; bunu Steam'in sayfasında kendin yaparsın.
Takas ara
Arkadaş listesini yükle
Kişi ekle
Seçenekler
Takas sayfasını aç
Mesajı kopyala
Kart takasına git
Kişi
Takaslar
Okundu
Verdiğin
Aldığın
Fiyat farkı
henüz okunmadı
okundu
envanter gizli
okunamadı
takas sayfası açıldı
Burada henüz kimse yok. "Takas ara" arkadaşlarının herkese açık envanterlerini okur. Başka kişileri takas bağlantılarıyla ekleyebilirsin.
{name} ile uyan takaslar: {n}. Yalnızca bazılarını kullanmak için onları işaretle.
Kurallarına göre şu anda {name} ile uyan bir şey yok.
{name} henüz okunmadı. Bunu "Takas ara" yapar.
{name} envanterini gizli tutuyor. Bunu Steam gizlilik ayarlarında yalnızca {name} değiştirebilir.
Steam {name} kartlarını vermedi. Yeniden denemek için sağ tıkla.
{name} ile takaslar: {n}. Şimdi tarayıcında Steam'in takas sayfası açılıyor. Bu kartları orada teklife koy, iki tarafı da kontrol et ve teklifi kendin gönder. Program hiçbir şey göndermez.
Mesaj panoda. Steam sohbetine yapıştırabilirsin.
Selam {name}, bire bir kart takası yapalım mı?
Senin alacağın:
Bana vereceğin:
Takas bağlantısı, profil bağlantısı veya SteamID
Bu bir takas bağlantısı, profil bağlantısı veya SteamID değil. Özel adlı profil bağlantıları çalışmaz; takas bağlantısı her zaman çalışır.
Bu bağlantı başka birine ait.
Kaydet
Takas bağlantısını gir
Yeniden oku
Steam profilini aç
Açılan teklifi unut
Listeden çıkar
Bu kişiye hiç sorma
Bu oyunu atla
Hiç sorulmayan kişiler: {n}
Onlara yeniden sor
Arkadaş listesi için Steam Web API anahtarın gerekir (Ayarlar → Hesap). Anahtar olmadan kişileri takas bağlantılarıyla ekleyebilirsin.
Arkadaş listesi yükleniyor …
Steam arkadaş listeni vermiyor. Liste herkese açık mı, Web API anahtarı doğru mu? Kişileri takas bağlantılarıyla da ekleyebilirsin.
Yüklenen arkadaşlar: {n}
Karşılaştırılacak kimse yok. Arkadaş listeni yükle veya bir kişi ekle.
{name} kartları okunuyor ({n}/{total})
Okunan envanterler: {people}. Uyan takası olan kişiler: {some}. Toplam takas: {swaps}.
Aldığın:
yalnızca sende olmayan kartlar (önerilen)
sende en az iki tane daha az olan kartlar da
Karşı tarafın aldığı:
yalnızca onda olmayan kartlar (önerilen)
onda en az iki tane daha az olan kartlar da
herhangi bir kart
Her karttan sende kalacak adet:
Teklif başına en çok bu kadar takas (0 = hepsi):
Parlak kartları da takas et (yalnızca parlak karşılığı parlak)
En üst seviyedeki rozetleri atla
Her karttan karşı tarafta kalacak adet:
Kartın en çok bu kadar daha değerli olabilir (0 = fark etmez):
Bu oyunları atla (AppID):
Açılan teklifin kartlarını bu kadar gün ayır (0 = hayır):
Arama başına en çok bu kadar kişi (0 = hepsi):
Kendi oturumunla oku (yalnızca arkadaşlara açık envanterleri de gösterir)
Kartları takas sayfasının bağlantısında belirt
Steam bunu dikkate almaz. SteamDB tarayıcı eklentisiyle kartlar hemen teklife yerleştirilir.
Yalnızca uyan takası olan kişileri göster
Arkadaş kartları bu kadar saat güncel sayılır:
Arkadaşların kartları
Arkadaş listen ve karşılaştırdığın kişilerin kartları.
""",
    "ja": """
カード交換
カードを交換
余っているトレーディングカードをフレンドのカードと比べ、同じゲーム・同じ種類どうしの 1 対 1 の交換を表示します。このアプリは見るだけです。オファーの送信、承認、確認は決して行いません。それは Steam のページで自分で行います。
交換を探す
フレンドリストを読み込む
人を追加
オプション
トレードページを開く
メッセージをコピー
カード交換へ
相手
交換数
読み込み
渡すカード
もらうカード
価格差
未読み込み
読み込み済み
インベントリは非公開
読み込めませんでした
トレードページを開きました
まだ誰もいません。「交換を探す」はフレンドの公開インベントリを読み込みます。ほかの人はトレードリンクで追加できます。
{name} と合う交換：{n}。一部だけ使うときは選択してください。
今のルールでは {name} と合うものがありません。
{name} はまだ読み込んでいません。「交換を探す」で読み込みます。
{name} のインベントリは非公開です。変更できるのは {name} 本人だけです（Steam のプライバシー設定）。
Steam から {name} のカードを取得できませんでした。右クリックでもう一度試せます。
{name} との交換：{n}。これからブラウザーで Steam のトレードページが開きます。そこでこれらのカードをオファーに入れ、両側を確かめて自分で送信してください。このアプリは何も送信しません。
メッセージをクリップボードにコピーしました。Steam チャットに貼り付けられます。
{name} さん、カードを 1 対 1 で交換しませんか？
受け取るカード：
こちらにもらうカード：
トレードリンク、プロフィールリンク、または SteamID
トレードリンク、プロフィールリンク、SteamID のいずれでもありません。カスタム名のプロフィールリンクは使えませんが、トレードリンクはいつでも使えます。
このリンクは別の人のものです。
保存
トレードリンクを入力
もう一度読み込む
Steam プロフィールを開く
開いたオファーを忘れる
リストから外す
この人には問い合わせない
このゲームを除外
問い合わせない人：{n}
また問い合わせる
フレンドリストには Steam Web API キーが必要です（設定 → アカウント）。キーがなくてもトレードリンクで人を追加できます。
フレンドリストを読み込み中 …
Steam からフレンドリストを取得できません。公開になっていて、Web API キーは正しいですか？トレードリンクで人を追加することもできます。
読み込んだフレンド：{n}
比べる相手がいません。フレンドリストを読み込むか、人を追加してください。
{name} のカードを読み込み中（{n} / {total}）
読み込んだインベントリ：{people}。合う交換がある人：{some}。交換の合計：{swaps}。
もらうカード：
持っていないカードだけ（推奨）
2 枚以上少ないカードも
相手がもらうカード：
相手が持っていないカードだけ（推奨）
相手が 2 枚以上少ないカードも
どのカードでも
各カードを手元に残す枚数：
1 つのオファーの最大交換数（0 = すべて）：
フォイルカードも交換する（フォイルどうしのみ）
すでに最高レベルのバッジを除外する
相手が各カードを残す枚数：
自分のカードが高くてもよい上限（0 = 問わない）：
除外するゲーム（AppID）：
開いたオファーのカードを確保する日数（0 = しない）：
1 回の検索の最大人数（0 = 全員）：
自分のログインで読み込む（フレンド限定のインベントリも表示）
トレードページのリンクにカードを含める
Steam 自体はこれを無視します。SteamDB のブラウザー拡張機能があれば、カードがすぐオファーに入ります。
合う交換がある人だけ表示
フレンドのカードを最新とみなす時間数：
フレンドのカード
フレンドリストと、比べた人のトレーディングカード。
""",
    "zh-CN": """
卡牌交换
交换卡牌
将你多余的集换式卡牌与好友的卡牌比较，列出一换一的交换：同一游戏、同一种类。本程序只查看，绝不发送、接受或确认报价；这些由你在 Steam 页面上自己完成。
查找交换
加载好友列表
添加用户
选项
打开交易页面
复制消息
前往卡牌交换
用户
交换
读取于
你给出
你得到
价格差
尚未读取
已读取
库存为私密
无法读取
已打开交易页面
这里还没有人。“查找交换”会读取好友的公开库存。其他人可以用他们的交易链接添加。
与 {name} 匹配的交换：{n}。选中个别项即可只用这些。
按你的规则，目前与 {name} 没有匹配。
尚未读取 {name}。点“查找交换”即可读取。
{name} 的库存为私密。只有 {name} 能在 Steam 隐私设置中更改。
Steam 没有提供 {name} 的卡牌。右键单击可重试。
与 {name} 的交换：{n}。现在浏览器会打开 Steam 的交易页面。请在那里把这些卡牌放入报价，核对双方后自己发送。本程序不会发送任何内容。
消息已复制到剪贴板，可以粘贴到 Steam 聊天中。
你好 {name}，要不要一换一交换卡牌？
你会得到：
你给我：
交易链接、个人资料链接或 SteamID
这不是交易链接、个人资料链接或 SteamID。带自定义名称的个人资料链接不可用；交易链接始终可用。
此链接属于其他人。
保存
输入交易链接
重新读取
打开 Steam 个人资料
忘记已打开的报价
从列表中移除
永不询问此人
跳过此游戏
永不询问的人数：{n}
重新询问他们
好友列表需要你的 Steam Web API 密钥（设置 → 账户）。没有密钥也可以用交易链接添加用户。
正在加载好友列表 …
Steam 没有提供你的好友列表。它是公开的吗？Web API 密钥正确吗？你也可以用交易链接添加用户。
已加载好友：{n}
没有可比较的人。请加载好友列表或添加用户。
正在读取 {name} 的卡牌（{n}/{total}）
已读取库存：{people}。有匹配交换的人数：{some}。交换总数：{swaps}。
你得到：
仅限你没有的卡牌（推荐）
也包括你至少少两张的卡牌
对方得到：
仅限对方没有的卡牌（推荐）
也包括对方至少少两张的卡牌
任意卡牌
每种卡牌你保留的张数：
每个报价最多交换数（0 = 全部）：
也交换闪亮卡牌（仅闪亮换闪亮）
跳过已达最高等级的徽章
每种卡牌对方保留的张数：
你的卡牌最多可以贵多少（0 = 不限）：
跳过这些游戏（AppID）：
已打开报价中的卡牌预留天数（0 = 否）：
每次查找最多人数（0 = 全部）：
使用你的登录读取（也显示仅好友可见的库存）
在交易页面链接中写明卡牌
Steam 本身会忽略它。安装 SteamDB 浏览器扩展后，卡牌会直接放入报价。
仅显示有匹配交换的人
好友卡牌在多少小时内视为最新：
好友的卡牌
你的好友列表，以及你比较过的用户的集换式卡牌。
""",
    "zh-TW": """
卡片交換
交換卡片
將你多餘的交換卡片與好友的卡片比較，列出一換一的交換：同一款遊戲、同一種類。本程式只查看，絕不傳送、接受或確認提案；這些由你在 Steam 頁面上自行完成。
尋找交換
載入好友清單
新增使用者
選項
開啟交易頁面
複製訊息
前往卡片交換
使用者
交換
讀取於
你給出
你得到
價格差
尚未讀取
已讀取
物品庫為私人
無法讀取
已開啟交易頁面
這裡還沒有人。「尋找交換」會讀取好友的公開物品庫。其他人可以用他們的交易連結新增。
與 {name} 相符的交換：{n}。選取個別項目即可只用這些。
依你的規則，目前與 {name} 沒有相符的交換。
尚未讀取 {name}。按「尋找交換」即可讀取。
{name} 的物品庫為私人。只有 {name} 能在 Steam 隱私設定中變更。
Steam 沒有提供 {name} 的卡片。按右鍵可重試。
與 {name} 的交換：{n}。現在瀏覽器會開啟 Steam 的交易頁面。請在那裡把這些卡片放入提案，核對雙方後自行送出。本程式不會傳送任何內容。
訊息已複製到剪貼簿，可以貼到 Steam 聊天中。
嗨 {name}，要不要一換一交換卡片？
你會得到：
你給我：
交易連結、個人檔案連結或 SteamID
這不是交易連結、個人檔案連結或 SteamID。含自訂名稱的個人檔案連結無法使用；交易連結永遠可用。
此連結屬於其他人。
儲存
輸入交易連結
重新讀取
開啟 Steam 個人檔案
忘記已開啟的提案
從清單移除
永不詢問此人
略過此遊戲
永不詢問的人數：{n}
重新詢問他們
好友清單需要你的 Steam Web API 金鑰（設定 → 帳戶）。沒有金鑰也可以用交易連結新增使用者。
正在載入好友清單 …
Steam 沒有提供你的好友清單。它是公開的嗎？Web API 金鑰正確嗎？你也可以用交易連結新增使用者。
已載入好友：{n}
沒有可比較的人。請載入好友清單或新增使用者。
正在讀取 {name} 的卡片（{n}/{total}）
已讀取物品庫：{people}。有相符交換的人數：{some}。交換總數：{swaps}。
你得到：
僅限你沒有的卡片（建議）
也包括你至少少兩張的卡片
對方得到：
僅限對方沒有的卡片（建議）
也包括對方至少少兩張的卡片
任何卡片
每種卡片你保留的張數：
每個提案最多交換數（0 = 全部）：
也交換閃亮卡片（僅閃亮換閃亮）
略過已達最高等級的徽章
每種卡片對方保留的張數：
你的卡片最多可以貴多少（0 = 不限）：
略過這些遊戲（AppID）：
已開啟提案中的卡片保留天數（0 = 否）：
每次尋找最多人數（0 = 全部）：
使用你的登入讀取（也顯示僅好友可見的物品庫）
在交易頁面連結中寫明卡片
Steam 本身會忽略它。安裝 SteamDB 瀏覽器擴充功能後，卡片會直接放入提案。
僅顯示有相符交換的人
好友卡片在多少小時內視為最新：
好友的卡片
你的好友清單，以及你比較過的使用者的交換卡片。
""",
    "ko": """
카드 교환
카드 교환
남는 트레이딩 카드를 친구의 카드와 비교해 일대일 교환을 보여 줍니다: 같은 게임, 같은 종류. 이 앱은 보기만 합니다. 제안을 보내거나 수락하거나 확인하지 않으며, 그것은 Steam 페이지에서 직접 합니다.
교환 찾기
친구 목록 불러오기
사람 추가
옵션
거래 페이지 열기
메시지 복사
카드 교환으로
사람
교환
읽음
주는 카드
받는 카드
가격 차이
아직 읽지 않음
읽음
인벤토리가 비공개임
읽을 수 없음
거래 페이지를 열었음
아직 아무도 없습니다. "교환 찾기"는 친구의 공개 인벤토리를 읽습니다. 다른 사람은 거래 링크로 추가할 수 있습니다.
{name} 님과 맞는 교환: {n}. 일부만 쓰려면 선택하세요.
지금 규칙으로는 {name} 님과 맞는 것이 없습니다.
{name} 님은 아직 읽지 않았습니다. "교환 찾기"로 읽습니다.
{name} 님의 인벤토리는 비공개입니다. Steam 개인정보 설정에서 {name} 님만 바꿀 수 있습니다.
Steam이 {name} 님의 카드를 내주지 않았습니다. 오른쪽 클릭으로 다시 시도하세요.
{name} 님과의 교환: {n}. 이제 브라우저에서 Steam 거래 페이지가 열립니다. 거기서 이 카드들을 제안에 넣고 양쪽을 확인한 뒤 직접 보내세요. 앱은 아무것도 보내지 않습니다.
메시지를 클립보드에 복사했습니다. Steam 채팅에 붙여넣을 수 있습니다.
안녕하세요 {name} 님, 카드를 일대일로 교환할까요?
받으실 카드:
저에게 주실 카드:
거래 링크, 프로필 링크 또는 SteamID
거래 링크, 프로필 링크, SteamID가 아닙니다. 사용자 지정 이름이 있는 프로필 링크는 쓸 수 없지만 거래 링크는 항상 됩니다.
이 링크는 다른 사람의 것입니다.
저장
거래 링크 입력
다시 읽기
Steam 프로필 열기
연 제안 잊기
목록에서 빼기
이 사람에게 묻지 않기
이 게임 건너뛰기
묻지 않는 사람: {n}
다시 묻기
친구 목록에는 Steam Web API 키가 필요합니다(설정 → 계정). 키가 없어도 거래 링크로 사람을 추가할 수 있습니다.
친구 목록을 불러오는 중 …
Steam이 친구 목록을 내주지 않습니다. 목록이 공개이고 Web API 키가 맞나요? 거래 링크로 사람을 추가할 수도 있습니다.
불러온 친구: {n}
비교할 사람이 없습니다. 친구 목록을 불러오거나 사람을 추가하세요.
{name} 님의 카드를 읽는 중({n}/{total})
읽은 인벤토리: {people}. 맞는 교환이 있는 사람: {some}. 전체 교환: {swaps}.
받는 카드:
없는 카드만(권장)
두 장 이상 적게 가진 카드도
상대가 받는 카드:
상대에게 없는 카드만(권장)
상대가 두 장 이상 적게 가진 카드도
아무 카드나
카드마다 남겨 둘 장수:
제안당 최대 교환 수(0 = 전부):
은박 카드도 교환(은박끼리만)
이미 최고 레벨인 배지는 건너뛰기
상대가 카드마다 남겨 둘 장수:
내 카드가 이만큼까지 더 비싸도 됨(0 = 상관없음):
건너뛸 게임(AppID):
연 제안의 카드를 이 일수만큼 비워 두기(0 = 안 함):
검색당 최대 인원(0 = 전부):
내 로그인으로 읽기(친구 전용 인벤토리도 표시)
거래 페이지 링크에 카드 넣기
Steam 자체는 이를 무시합니다. SteamDB 브라우저 확장 프로그램이 있으면 카드가 바로 제안에 들어갑니다.
맞는 교환이 있는 사람만 보기
친구 카드를 최신으로 보는 시간:
친구의 카드
내 친구 목록과 비교한 사람들의 트레이딩 카드.
""",
    "ar": """
تبادل البطاقات
تبادل البطاقات
يقارن بطاقاتك الزائدة ببطاقات أصدقائك ويعرض تبادلات واحدة بواحدة: اللعبة نفسها والنوع نفسه. البرنامج يعرض فقط. لا يرسل عرضًا ولا يقبله ولا يؤكده أبدًا؛ تفعل ذلك بنفسك على صفحة Steam.
البحث عن تبادلات
تحميل قائمة الأصدقاء
إضافة شخص
الخيارات
فتح صفحة التبادل
نسخ الرسالة
إلى تبادل البطاقات
الشخص
التبادلات
قُرئ قبل
تعطي
تحصل على
فرق السعر
لم يُقرأ بعد
تمت القراءة
المخزون خاص
تعذرت القراءة
فُتحت صفحة التبادل
لا يوجد أحد هنا بعد. يقرأ «البحث عن تبادلات» المخزونات العامة لأصدقائك. يمكنك إضافة آخرين برابط التبادل الخاص بهم.
التبادلات المناسبة مع {name}: {n}. حدّد بعضها لاستخدامها وحدها.
لا شيء يناسب قواعدك مع {name} حاليًا.
لم تُقرأ بطاقات {name} بعد. يقوم «البحث عن تبادلات» بذلك.
مخزون {name} خاص. لا يستطيع تغيير ذلك إلا {name} في إعدادات الخصوصية في Steam.
لم يقدّم Steam بطاقات {name}. انقر بالزر الأيمن للمحاولة مجددًا.
التبادلات مع {name}: {n}. ستُفتح الآن صفحة التبادل في Steam في متصفحك. ضع هذه البطاقات في العرض هناك، وراجع الطرفين، وأرسله بنفسك. البرنامج لا يرسل شيئًا.
الرسالة في الحافظة. يمكنك لصقها في دردشة Steam.
مرحبًا {name}، هل نتبادل البطاقات واحدة بواحدة؟
ستحصل على:
ستعطيني:
رابط التبادل أو رابط الملف الشخصي أو SteamID
هذا ليس رابط تبادل ولا رابط ملف شخصي ولا SteamID. روابط الملف الشخصي ذات الاسم المختار لا تعمل؛ رابط التبادل يعمل دائمًا.
هذا الرابط يخص شخصًا آخر.
حفظ
إدخال رابط التبادل
القراءة مجددًا
فتح ملف Steam الشخصي
نسيان العرض المفتوح
إزالة من القائمة
عدم سؤال هذا الشخص أبدًا
تخطي هذه اللعبة
أشخاص لا يُسألون أبدًا: {n}
سؤالهم مجددًا
تحتاج قائمة الأصدقاء إلى مفتاح Steam Web API الخاص بك (الإعدادات ← الحساب). بدونه يمكنك إضافة أشخاص برابط التبادل.
جارٍ تحميل قائمة الأصدقاء …
لا يقدّم Steam قائمة أصدقائك. هل هي عامة ومفتاح Web API صحيح؟ يمكنك أيضًا إضافة أشخاص برابط التبادل.
الأصدقاء المحمّلون: {n}
لا يوجد من تقارن معه. حمّل قائمة الأصدقاء أو أضف شخصًا.
قراءة بطاقات {name} ({n} من {total})
المخزونات المقروءة: {people}. أشخاص لديهم تبادلات مناسبة: {some}. مجموع التبادلات: {swaps}.
تحصل على:
البطاقات التي لا تملكها فقط (موصى به)
وأيضًا البطاقات التي لديك منها أقل باثنتين على الأقل
يحصل الطرف الآخر على:
البطاقات التي لا يملكها فقط (موصى به)
وأيضًا البطاقات التي لديه منها أقل باثنتين على الأقل
أي بطاقة
عدد النسخ التي تحتفظ بها من كل بطاقة:
أقصى عدد من التبادلات في العرض (0 = الكل):
تبادل البطاقات اللامعة أيضًا (لامعة بلامعة فقط)
تخطي الشارات التي بلغت أعلى مستوى
عدد النسخ التي يحتفظ بها الطرف الآخر من كل بطاقة:
يمكن أن تزيد قيمة بطاقتك بهذا القدر كحد أقصى (0 = لا يهم):
تخطي هذه الألعاب (AppID):
حجز بطاقات العرض المفتوح لهذا العدد من الأيام (0 = لا):
أقصى عدد من الأشخاص في كل بحث (0 = الكل):
القراءة بتسجيل دخولك (تظهر أيضًا المخزونات المتاحة للأصدقاء فقط)
ذكر البطاقات في رابط صفحة التبادل
يتجاهل Steam ذلك بنفسه. مع إضافة SteamDB للمتصفح توضع البطاقات في العرض مباشرة.
عرض الأشخاص ذوي التبادلات المناسبة فقط
تُعد بطاقات الأصدقاء حديثة لهذا العدد من الساعات:
بطاقات الأصدقاء
قائمة أصدقائك وبطاقات الأشخاص الذين قارنت معهم.
""",
    "hi": """
कार्ड की अदला-बदली
कार्ड बदलें
आपके अतिरिक्त ट्रेडिंग कार्ड की तुलना दोस्तों के कार्ड से करता है और एक के बदले एक अदला-बदली दिखाता है: वही गेम, वही प्रकार। प्रोग्राम सिर्फ देखता है। वह कभी कोई प्रस्ताव भेजता, स्वीकार या पुष्टि नहीं करता; यह आप खुद Steam के पेज पर करते हैं।
अदला-बदली खोजें
दोस्तों की सूची लोड करें
व्यक्ति जोड़ें
विकल्प
ट्रेड पेज खोलें
संदेश कॉपी करें
कार्ड की अदला-बदली पर जाएँ
व्यक्ति
अदला-बदली
पढ़ा गया
आप देते हैं
आपको मिलता है
कीमत का अंतर
अभी नहीं पढ़ा गया
पढ़ा गया
इन्वेंटरी निजी है
पढ़ा नहीं जा सका
ट्रेड पेज खोला गया
यहाँ अभी कोई नहीं है। "अदला-बदली खोजें" आपके दोस्तों की सार्वजनिक इन्वेंटरी पढ़ता है। दूसरे लोगों को उनके ट्रेड लिंक से जोड़ा जा सकता है।
{name} के साथ मेल खाती अदला-बदली: {n}। केवल कुछ लेने के लिए उन्हें चुनें।
आपके नियमों से अभी {name} के साथ कुछ मेल नहीं खाता।
{name} को अभी नहीं पढ़ा गया। "अदला-बदली खोजें" यह करता है।
{name} की इन्वेंटरी निजी है। इसे Steam की गोपनीयता सेटिंग में केवल {name} बदल सकते हैं।
Steam ने {name} के कार्ड नहीं दिए। फिर कोशिश करने के लिए राइट-क्लिक करें।
{name} के साथ अदला-बदली: {n}। अब ब्राउज़र में Steam का ट्रेड पेज खुलेगा। वहाँ ये कार्ड प्रस्ताव में रखें, दोनों ओर जाँचें और खुद भेजें। प्रोग्राम कुछ नहीं भेजता।
संदेश क्लिपबोर्ड में है। इसे Steam चैट में चिपका सकते हैं।
नमस्ते {name}, क्या हम एक के बदले एक कार्ड बदलें?
आपको मिलेगा:
आप मुझे देंगे:
ट्रेड लिंक, प्रोफ़ाइल लिंक या SteamID
यह ट्रेड लिंक, प्रोफ़ाइल लिंक या SteamID नहीं है। चुने हुए नाम वाले प्रोफ़ाइल लिंक काम नहीं करते; ट्रेड लिंक हमेशा काम करता है।
यह लिंक किसी और का है।
सहेजें
ट्रेड लिंक डालें
फिर से पढ़ें
Steam प्रोफ़ाइल खोलें
खोला गया प्रस्ताव भूल जाएँ
सूची से हटाएँ
इस व्यक्ति से कभी न पूछें
यह गेम छोड़ें
जिनसे कभी नहीं पूछा जाता: {n}
उनसे फिर पूछें
दोस्तों की सूची के लिए आपकी Steam Web API कुंजी चाहिए (सेटिंग → खाता)। इसके बिना लोगों को उनके ट्रेड लिंक से जोड़ सकते हैं।
दोस्तों की सूची लोड हो रही है …
Steam आपके दोस्तों की सूची नहीं देता। क्या वह सार्वजनिक है और Web API कुंजी सही है? लोगों को उनके ट्रेड लिंक से भी जोड़ सकते हैं।
लोड किए गए दोस्त: {n}
तुलना के लिए कोई नहीं है। दोस्तों की सूची लोड करें या व्यक्ति जोड़ें।
{name} के कार्ड पढ़े जा रहे हैं ({total} में से {n})
पढ़ी गई इन्वेंटरी: {people}। मेल खाती अदला-बदली वाले लोग: {some}। कुल अदला-बदली: {swaps}।
आपको मिलता है:
केवल वे कार्ड जो आपके पास नहीं हैं (अनुशंसित)
वे कार्ड भी जो आपके पास कम से कम दो कम हैं
दूसरे व्यक्ति को मिलता है:
केवल वे कार्ड जो उनके पास नहीं हैं (अनुशंसित)
वे कार्ड भी जो उनके पास कम से कम दो कम हैं
कोई भी कार्ड
हर कार्ड की कितनी प्रतियाँ आप रखते हैं:
प्रति प्रस्ताव अधिकतम अदला-बदली (0 = सभी):
फ़ॉइल कार्ड भी बदलें (केवल फ़ॉइल के बदले फ़ॉइल)
पहले से सबसे ऊँचे स्तर वाले बैज छोड़ें
हर कार्ड की कितनी प्रतियाँ दूसरा व्यक्ति रखता है:
आपका कार्ड अधिकतम इतना महँगा हो सकता है (0 = कोई सीमा नहीं):
ये गेम छोड़ें (AppID):
खोले गए प्रस्ताव के कार्ड इतने दिन अलग रखें (0 = नहीं):
प्रति खोज अधिकतम लोग (0 = सभी):
अपने लॉगिन से पढ़ें (केवल दोस्तों के लिए खुली इन्वेंटरी भी दिखती है)
ट्रेड पेज के लिंक में कार्ड लिखें
Steam खुद इसे अनदेखा करता है। SteamDB ब्राउज़र एक्सटेंशन के साथ कार्ड तुरंत प्रस्ताव में आ जाते हैं।
केवल मेल खाती अदला-बदली वाले लोग दिखाएँ
दोस्तों के कार्ड इतने घंटे ताज़ा माने जाते हैं:
दोस्तों के कार्ड
आपके दोस्तों की सूची और उन लोगों के कार्ड जिनसे आपने तुलना की।
""",
}


def _table(block: str) -> dict[str, str]:
    lines = block.strip().splitlines()
    if len(lines) != len(KEYS):
        raise ValueError(f"{len(lines)} texts for {len(KEYS)} keys")
    return dict(zip(KEYS, lines))


TEXTS: dict[str, dict[str, str]] = {lang: _table(block) for lang, block in _BLOCKS.items()}
