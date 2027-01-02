# Zusatz-Werkzeuge

Neben dem Idlen bringt das Programm einen kleinen Werkzeugkasten mit. Das meiste liegt in **⚙ Einstellungen** oder im Reiter **🎁 Free Packages**.

## 🃏 Sammelkarten (0.7.1)
Idlet Spiele, die noch Karten-Drops haben, und schaut alle 20 Minuten auf deine Abzeichen-Seite (`cards_check_minutes`). Standardmäßig 4 Spiele gleichzeitig (`cards_parallel`). Braucht den Free-Packages-Login.

1.6.1: **Karten in deiner Reihenfolge farmen:** sieben Reihenfolgen (wenigste Drops, am wenigsten gespielt, zufällig …) und auf Wunsch ein Aufwärmen, bei dem viele Spiele zuerst nebeneinander laufen, bis ihre Karten fallen können.

### Alle offenen Sammelkarten in einem Rutsch holen, mit Meldung, sobald eine Karte da ist (3.0.4)

- **Eins nach dem anderen:** Der Knopf „Sammelkarten“ neben der Spielzeit-Liste arbeitet alle Spiele ab, die noch Karten haben. Spiele unter 3 Stunden laufen sich erst gemeinsam warm, dann läuft jedes allein bis zu seiner letzten Karte, wird geschlossen, und das nächste startet. Bei mehreren Spielen gleichzeitig rückt Steam kaum Karten heraus.
- **Du siehst, wann eine Karte da ist:** Jedes Spiel zeigt, wie viele Karten fehlen und wann ungefähr die nächste kommt. Eine Liste merkt sich, was angekommen ist, mit Name und Uhrzeit, und dein Handy bekommt eine Meldung: bei jeder Karte, bei jedem fertigen Spiel, nur am Ende oder nie. Die Handy-App hat dafür eine Seite, die auch startet und stoppt.
- **Spielzeit und Achievements pausieren so lange** und laufen danach von selbst weiter, in dieser Zeit sammeln sie also keine Stunden. Wer das nicht möchte, schaltet „Spielzeit und Achievements so lange pausieren“ aus; die Karten kommen dann langsamer.
- **Deine eigenen Zahlen bleiben:** Hattest du die Anzahl der Spiele oder das Aufwärmen schon geändert, ist „Eigene Zahlen“ ausgewählt. Alle anderen bekommen „In einem Rutsch (empfohlen)“ statt vier Spielen gleichzeitig.

### Kartenwächter (3.3.1)

- Ein neues Spiel bringt oft Sammelkarten mit, und die liegen herum, bis jemand auf Start drückt. Der Kartenwächter liest alle paar Stunden deine Abzeichen-Seite und startet das Holen selbst. Dafür braucht es den Web-Login (sessionid und steamLoginSecure). Stoppst du von Hand, lässt er diese Spiele in Ruhe, bis neue Karten dazukommen.
- **Aus, bis du ihn willst:** Du wählst, wie oft er nachschaut, ob er holt oder nur Bescheid sagt, ob alle offenen Karten zählen oder nur neue, wie viele es mindestens sein müssen und ob laufende Spielzeit Vorrang hat.
- Karten brauchen oft mehr als zwei Stunden Spielzeit, und damit ist die Rückgabe weg. Ist der Refund-Schutz an, wartet der Wächter so lange. Ein Start von Hand nimmt immer alle Spiele.
- **Auch auf Android und iPhone:** Die Seite mit den Sammelkarten zeigt, wann der PC zuletzt nachgeschaut hat, wann er es wieder tut und worauf er wartet. Alle Einstellungen gibt es dort auch.

## 🛒 Inventar & Markt (1.6.1)
- **Inventar & Markt** (neben den Sammelkarten): alle deine Steam-Gegenstände mit dem günstigsten Angebot, dem Betrag nach Steams Gebühren, ihrem Edelstein-Wert und dem Hinweis, ob Verkaufen oder Edelsteine mehr bringt. Bei Abzeichen siehst du, welche Karten fehlen und was sie kosten. Deine eigenen Angebote werden mit dem günstigsten verglichen.
- **Fehlende Karten beim Tauschbot:** Die Abzeichen-Liste zeigt, welche fehlenden Karten der Bot von SteamCardExchange auf Lager hat. Öffnest du einen Satz, steht bei jeder fehlenden Karte der Bestand und der Preis in Guthaben. Das wird nur angezeigt und verlinkt, das Programm verschickt nie ein Tauschangebot. Eine Abfrage reicht für alle Spiele und gilt 6 Stunden. Sie läuft nur, wenn du sie willst, ohne Anmeldung und ohne Kontodaten. Filter, Grenzen und automatisches Nachsehen sind einstellbar (`market_trade_*`). (1.9.1)
- **Verkauft wird nur nach deinem Ja:** Es ist ausgeschaltet, bis du es erlaubst. Dann siehst du die genaue Liste mit Preisen und bestätigst sie, und Steam fragt noch einmal in der eigenen Handy-App. Ein Exemplar jedes Gegenstands und alle Glanzkarten bleiben, teure Sachen gehen nur einzeln, es gibt eine Tagesgrenze, und ein Verkauf ohne Antwort wird nie wiederholt.
- **Einstellbar:** Preisregel, niedrigster Preis, Pausen, Grenzen und mehr (`market_*`, `cards_order`, `cards_warmup_*` in `config.json`). Mit Beispieldaten getestet, noch nicht mit einem echten Verkauf bei Steam.

### Mehr für Karten und Markt (1.8.9)
- **Höchstes Kaufgebot:** Das Inventar zeigt, was jemand für einen Gegenstand sofort zahlen würde. *An Kaufgebote verkaufen* verkauft gleich zu diesem Preis, aber nur ab einem Anteil des günstigsten Angebots, den du festlegst (Standard 70 %).
- **Neue Preise für eigene Angebote:** Das Programm rechnet neue Preise nach deiner Preisregel aus und zeigt alt und neu nebeneinander. Geändert wird nur, was du bestätigst. Du legst fest, wie weit ein Preis fallen darf und ab welchem Alter und welchem Unterschied er angefasst wird.
- **Booster-Packs:** Ein neuer Reiter zeigt, für welche Spiele du Packs herstellen kannst, wie viele Edelsteine sie kosten und ob es sich lohnt. Herstellen und Öffnen geht direkt dort, nach Vorschau und deinem Ja. Weil sich beides nicht umkehren lässt, ist es aus, bis du es erlaubst.
- **Nur mit Beispieldaten getestet:** Nichts davon lief bisher an einem echten Steam-Konto. Fang mit einem billigen Gegenstand an.
- **„Nicht angemeldet“, obwohl du es bist:** Steam vergibt für seine Community-Seiten eine eigene Anmeldung. Das Programm holt sie sich jetzt selbst über sein Anmeldefenster; vorher schickte es die Anmeldung des Stores, die Steam dort ablehnt. Das Karten-Farmen und die Zählung der Sale-Gegenstände im Event-Helfer hatten dieselbe Ursache. Hat das Programm noch kein gespeichertes Anmeldefenster, melde dich einmal neu an.

### Inventar als eigener großer Reiter (1.9.3)
- **Alles in einer Liste:** Der neue Reiter *Inventar* im Hauptfenster zeigt alle deine Steam-Inventare zusammen: Karten, Hintergründe, Emoticons, Booster-Packs und die Gegenstände deiner Spiele. Jeweils mit dem Wert nach Steams Gebühren, als Liste oder je Spiel zusammengezählt, mit Filtern für Spiel, Art, Status und Preis.
- **Alles raus:** *Alles Angezeigte verkaufen* bietet an, was dein Filter übrig lässt. Vorher siehst du jeden Gegenstand, die Stückzahl und was du nach den Gebühren bekommst; ohne dein Ja wird nichts verkauft. Je nach Konto will Steam danach jedes Angebot in seiner Handy-App bestätigt haben. Das Programm sagt es dir, kann es dir aber nicht abnehmen.
- **Lieblingsstücke bleiben:** *Schützen / freigeben* bewahrt einen Gegenstand davor, verkauft, in Edelsteine verwandelt oder geöffnet zu werden. *Gegenstände dieses Spiels nie verkaufen* lässt ein ganzes Spiel aus. Was teurer ist als dein Grenzwert (Standard 2), wird nur einzeln angeboten.
- **Eigene Regeln:** Niedrigster Preis, Exemplare, die bleiben, Arten, Tagesgrenzen, Pausen, Spalten und Doppelklick stellst du direkt im Reiter ein. Das Markt-Fenster behält seine eigenen, vorsichtigeren Regeln. Die Liste lässt sich als CSV-Datei speichern.
- **Nur mit Beispieldaten getestet:** Nichts davon lief bisher an einem echten Steam-Konto. Fang mit einem billigen Gegenstand an.

### Der Preisverlauf des ganzen Markts (2.4.4)
- **„Preisverlauf des ganzen Markts“ (standardmäßig aus):** Lädt, was jeder der rund 460.000 Gegenstände gekostet hat, seit es ihn gibt: deine eigenen zuerst, langsam und ohne deine Anmeldung. Das braucht ungefähr sechs bis sieben Wochen Laufzeit und etwa ein halbes Gigabyte; beides rechnet das Programm vor dem Start aus. Es geht nach jedem Neustart weiter, lässt sich anhalten und wartet, solange dein Inventar oder die Marktliste lädt. Umfang, Reihenfolge, Zeitraum, Tempo und Größe sind einstellbar.
- **„Wie oft aktualisieren“:** Deine eigenen Gegenstände (täglich) und der ganze Markt (alle 7 Tage, vorher 30) haben jetzt je einen eigenen Abstand, von täglich bis jährlich oder nur von Hand. Bevor der ganze Markt jeden Tag geladen wird, warnt das Programm mit Zahlen: etwa 14 GB Download im Monat.
- **Einmal geladen, kostenlos fortgeschrieben:** Danach hängt jede Aktualisierung der Marktliste den neuen Preis an. Die Marktansicht hat eine 30-Tage-Spalte, und ein Diagramm öffnet sich, ohne Steam noch einmal zu fragen.

### Doppelte Sammelkarten mit Freunden tauschen (2.6.5)
- **„Kartentausch“ im Inventar:** Das Programm vergleicht deine doppelten Karten mit den öffentlichen Inventaren deiner Freunde und zeigt Tausche eins zu eins, immer gleiches Spiel und gleiche Art. Andere Leute fügst du mit ihrem Tauschlink hinzu.
- **Es schaut nur:** Das Programm verschickt, nimmt oder bestätigt nie ein Angebot. Es zeigt die genaue Liste und öffnet Steams Tauschseite im Browser; zusammenstellen, abschicken und bestätigen machst du selbst. Eine Nachricht für den Chat liegt zum Kopieren bereit.
- **„Karten tauschen“ in den Einstellungen:** Was jeder bekommen darf, wie viele Stück bleiben, Glanzkarten, fertige Abzeichen, Preisgrenze, ausgelassene Spiele und die Pause zwischen zwei Inventaren. In einem schmalen Fenster zeigt das Inventar jetzt eine Auswahlliste statt abgeschnittener Reiter.

### Eine Merkliste mit Preisalarm für den Steam-Markt (2.6.1)
- **„Merkliste“ im Inventar:** Gegenstände kommen per Rechtsklick darauf, aus deinem Inventar oder dem ganzen Markt, oder über den Link einer Marktseite. Für jeden stellst du Wunschpreise nach unten und oben, eine Änderung in Prozent, den Zeitraum und einen eigenen Abstand ein.
- **Er meldet nur:** Der Alarm kauft und verkauft nie etwas und fragt Steam ohne deine Anmeldung. Er meldet sich einmal, ist wieder scharf, wenn der Preis zurückgegangen ist, und kommt auf den PC und aufs Handy. In der Ruhezeit wartet er, bis sie vorbei ist.
- **„Preisalarm“ in den Einstellungen:** Wie oft geprüft wird, welcher Preis zählt, wie viele Prüfungen hintereinander nötig sind, Erinnerungen, Ruhezeit und die Pause zwischen zwei Fragen. Wird es Steam zu viel, wird er von selbst langsamer.

### Das Inventar merkt sich alles (2.3.8)
- **Inhalt und Preise bleiben:** Die Inventar-Seite öffnet sofort mit dem letzten Stand, auch ohne Internet oder Anmeldung. Alte Preise werden grau statt zu verschwinden. Verkauft wird nie nach einem alten Preis; vorher wird Steam neu gefragt.
- **„Preisverlauf“:** Rechtsklick auf einen Gegenstand zeigt sein Diagramm mit verkauften Stückzahlen, dazu gibt es eine Spalte für den 30-Tage-Trend und den Export als CSV. „Wertverlauf“ zeigt, was dein Inventar Tag für Tag wert war.
- **„Ganzer Markt“ (standardmäßig aus):** Legt rund 460.000 Gegenstände mit Preis und Angeboten in den Cache und macht sie durchsuchbar. Gefragt wird langsam und ohne deine Anmeldung, die Stelle wird gemerkt, anhalten geht jederzeit. Alle Grenzen sind einstellbar.

### Ein Logbuch fürs Inventar (2.4.0)
- **Jeder Gegenstand hat einen Verlauf (standardmäßig aus):** Ist er an, notiert jedes Lesen des Inventars mit Datum und Uhrzeit, was neu, weg, mehr, weniger, teurer oder billiger ist. Gibt Steam das Inventar eines Spiels gerade nicht heraus, gilt es nicht als weg. Die Zeit vor dem Einschalten lässt sich nicht nachholen.
- **„Verlauf“:** Die neue Ansicht listet alle Änderungen auf; „Was an einem Tag da war“ zeigt, was du an einem beliebigen Tag hattest und was es damals wert war. Rechtsklick auf einen Gegenstand und „Anzahl und Preis im Verlauf“ zeigt sein Diagramm, die Liste und den Export als CSV.
- **Du bestimmst, wie lange:** 3, 7, 14 oder 30 Tage, 3 oder 6 Monate, 1 Jahr, alles oder eine eigene Anzahl Tage; für alle Gegenstände oder für einen einzelnen. Bei einer kürzeren Zeit wird gefragt, bevor ältere Einträge gelöscht werden. Das Inventar kann alle 24 Stunden von selbst gelesen werden, damit kein Tag fehlt.
- **Diagramme** für Preise und Wert bieten jetzt auch 3, 7 und 14 Tage und 6 Monate.

### Das ganze Inventar im eigenen Tempo verkaufen (3.2.5)

- **Du bestimmst das Tempo:** Vor dem Verkauf fragt die Vorschau, wie oft ein Teil eingestellt wird: alle 5, 10, 15, 30 oder 60 Sekunden oder jede Zahl von 2 Sekunden bis 1 Stunde (Standard 10). Du siehst sofort, wie lange alles dauert und wann es fertig ist.
- **Damit Steam Guard hinterherkommt:** Auf Wunsch gibt es nach einer Anzahl Teile eine längere Pause, das Programm wartet, solange zu viele Angebote unbestätigt sind, und du wählst die Reihenfolge (wie in der Liste, Teuerstes oder Billigstes zuerst, Spiel für Spiel). Bestätigen tust weiter du, in der Steam-App.
- **Jederzeit pausieren:** Eine Leiste zeigt, was eingestellt ist, wann das nächste Teil folgt und wie lange es noch dauert. Du kannst mittendrin pausieren, weitermachen, anhalten oder das Tempo ändern. Was schon eingestellt ist, bleibt eingestellt.
- **Android und iPhone:** Während der PC verkauft, zeigt die Startseite dasselbe mit Pause, Stopp und Tempo. Das Handy startet nie einen Verkauf und bestätigt auch keinen.

## 🧩 Fehlende Karten kaufen (3.2.7)
Rechnet aus, wie viele von jeder Karte dir bis zum gewählten Abzeichen-Level noch fehlen, und öffnet Steams Seite mit den richtigen Stückzahlen. Den Knopf dort drückst du selbst; das Programm kauft nie etwas.

- **Von jeder Karte die richtige Zahl:** Für ein Abzeichen der Stufe 5 brauchst du jede Karte fünfmal. Hast du 5 von 10 Karten, sind das je fünf von den fehlenden und je vier von denen, die du schon hast. Doppelte Karten und Stufen, die dein Abzeichen schon hat, werden abgezogen.
- **Ein Set oder viele auf einmal:** Wähle Sets von Hand oder nimm den Vorschlag, zum Beispiel nur angefangene Sets, nur Spiele ab so vielen Stunden, nur so viele Sets oder nur bis zu einem Budget. Sets mit einer sehr teuren Karte kannst du auslassen.
- Prüfe bei Steam die Preise und drücke dort den Knopf. Steam legt Kaufaufträge an und braucht genug Guthaben im Steam-Konto. Gekaufte Karten kannst du eine Woche lang nicht verkaufen oder tauschen. Noch offene Kaufaufträge sind hier nicht mitgezählt.
- **Wo du es findest:** Knopf „Fehlende Karten kaufen“ im Inventar, bei den Gratis-Werkzeugen und im Fenster *Inventar, Abzeichen und Markt*. „Bei Steam in den Korb“ öffnet Steams Seite fertig ausgefüllt; passt nicht alles auf eine Seite, kommen die Seiten nacheinander.
- **Auch auf Android und iPhone:** „Fehlende Karten kaufen“ in der Statistik und auf der Seite der Sammelkarten. Gerechnet wird am PC, das Handy öffnet Steams Seite in seinem Browser. Dort musst du angemeldet sein.
- **Alle, nicht nur die ersten zehn:** Der PC liest jetzt nach und nach die Preise aller passenden Sets ein, egal ob das Handy offen ist. Er fragt langsam genug für Steam, deshalb dauert eine lange Liste ein paar Stunden. Nach einem Neustart macht er dort weiter, wo er aufgehört hat. (3.9.8)
- **Ein alter Preis bleibt sichtbar, mit Datum:** Bisher verschwand er nach sechs Stunden und hieß wieder „Preis unbekannt“. Der Korb wird weiterhin nie nach alten Preisen gefüllt, vorher fragt der PC noch einmal bei Steam nach. (3.9.8)
- **Du siehst, wie weit es ist:** PC und Handy zeigen zum Beispiel „120 von 507“ und sagen, warum ein Preis noch fehlt. (3.9.8)
- **Erst fertig machen, was angefangen ist:** Die Liste zeigt jetzt nur noch, was dem nächsten Abzeichen jedes Sets fehlt. Aus 22 Karten je Set wird so eine Handvoll. Die Rechnung bis zum gewählten Abzeichen-Level ist einen Tipp entfernt. (4.0.1)
- **Sortieren, wie du willst:** wenigste fehlende Karten, günstigste, am meisten gespielt oder nach Name, jetzt auch am Handy. (4.0.1)
- **Was es bringt:** Die Seite sagt, wie viele Abzeichen und ungefähr wie viel Geld das nächste Steam-Level braucht und wie viele XP alle offenen Sets zusammen geben. Vollständige Sets und Karten, die noch gratis kommen, stehen extra da. (4.0.1)

## 🏅 Dein Steam-Level und der billigste Weg nach oben (3.3.5)

- **Wo du stehst:** Das Fenster „Steam-Level“ im Tab Free Packages zeigt dein Level, deine XP und wie viele noch fehlen. Es sagt auch, woher deine XP kommen und was ein höheres Level bringt: mehr Platz in der Freundesliste, alle zehn Level eine neue Vitrine und öfter Booster-Packs.
- **Der billigste Weg nach oben:** Wähle das nächste Level, den nächsten vollen Zehner oder ein eigenes Level. Das Programm sucht die Abzeichen aus, deren fehlende Karten am wenigsten kosten, nimmt zuerst die, die du mit vorhandenen Karten umsonst herstellen kannst, und rechnet den Preis zusammen.
- **Deine Regeln:** eine Preisgrenze für eine Abzeichen-Stufe und eine für alles zusammen, wie hoch ein Abzeichen werden darf, mit oder ohne Glanzkarten. Spiele, aus denen dir noch Karten zustehen, bleiben draußen, außer du willst sie dabeihaben.
- **Gekauft wird nichts von selbst:** Es öffnet sich Steams eigene Seite mit den fehlenden Karten, und den Knopf dort drückst du. Vor dem nächsten Kauf wird dieses Set neu gelesen, damit nichts doppelt gekauft wird.
- **Auch auf Android und iPhone:** Die Seite „Steam-Level“ in der Bibliothek zeigt Level, Ziel und Liste. Handys, die den PC steuern dürfen, können ihn neu bei Steam nachsehen und billigere Sets suchen lassen. Am PC wählst du, welche Handys das sehen.
- Dafür braucht es deinen Steam-Web-API-Schlüssel und ein öffentliches Profil, für den Weg über Karten auch deine Anmeldung bei Steams Webseite. Auf Wunsch sieht das Programm regelmäßig nach und meldet jedes neue Level; das ist aus, bis du es einschaltest.
- **Keine leere Liste ohne ein Wort mehr (3.7.5):** Gibt es auf dem Weg zum nächsten Level nichts zu holen, sagen Desktop-App und Handy-App jetzt, warum, und was hilft, zum Beispiel weil deine Abzeichen fertig sind oder Spiele noch gratis Karten abwerfen. Baut Steam die Seite noch einmal um, sagen sie auch das.

## 🩺 Der Steam-Check merkt, wenn Steam etwas umbaut (3.3.7)

- **Was er macht:** Steam baut seine Seiten manchmal um, ohne ein Wort zu sagen, und dann bleibt in diesem Programm eine Liste leer. Das Fenster „Steam-Check“ im Tab Free Packages stellt Steam die 26 Fragen, die das Programm sonst auch stellt, und zeigt bei jeder, ob die Antwort wie erwartet ist und wer sie braucht.
- **Er sagt dir, woran es wirklich liegt:** Hat Steam etwas umgebaut, ist deine Anmeldung abgelaufen, wird dein Web-API-Key nicht angenommen, ist dein Profil verborgen oder hat Steam gerade eine Störung? Zu jeder Zeile gibt es eine Erklärung in einfachen Worten und was du tun kannst.
- **Ein Bericht zum Kopieren:** Ein Knopf kopiert das Ergebnis als Text, damit eine Reparatur gleich an der richtigen Stelle anfängt. Darin steht kein Key, kein Kontoname und nichts aus deinen Antworten.
- **Auf Wunsch von selbst:** Das Programm sieht regelmäßig nach und meldet sich, wenn Steam anders antwortet, und noch einmal, wenn es wieder geht. Es meldet erst, wenn ein zweites Nachsehen dasselbe findet; ein kurzer Schluckauf bleibt still. Das ist aus, bis du es einschaltest.
- **Auch auf Android und iPhone:** Die Seite „Steam-Check“ in der Bibliothek zeigt jede Zeile, und was Aufmerksamkeit braucht, steht zuerst. Handys, die den PC steuern dürfen, können eine Prüfung starten. Am PC wählst du, welche Handys das sehen.
- Er liest nur: Es wird nichts gekauft, verkauft oder geändert. Fragen, die deinen Key oder deine Anmeldung brauchen, fallen weg, wenn beides fehlt, und jede lässt sich abwählen.

## 💖 Wunschliste und Schnäppchen-Alarm (0.7.5)
*Wunschliste …* im Free-Packages-Reiter: deine Wunschliste mit heutigen Preisen, Rabatten und Ende der Aktion. Der **Schnäppchen-Alarm** prüft alle N Stunden (`wishlist_check_hours`) und schreibt eine Log-Zeile, wenn ein Spiel deinen Mindestrabatt (`wishlist_min_discount`, Standard 50 %) oder deine Preisgrenze (`wishlist_max_price`) erreicht. Jeder Preis wird einmal gemeldet.

### Wunschpreise für deine Wunschliste (3.3.3)

- **Sag, was es kosten darf:** Jedes Spiel auf deiner Wunschliste kann seinen eigenen Preis bekommen, einen Mindestrabatt oder „nur beim Tiefstpreis“. Ist das erfüllt, hörst du davon. Alle anderen Spiele folgen deinen allgemeinen Regeln, und einzelne Spiele kannst du stumm schalten.
- **Ist das wirklich billig?** Die Liste zeigt neben dem heutigen Preis den Tiefstpreis. Mit deinem eigenen kostenlosen IsThereAnyDeal-Schlüssel ist das der niedrigste Preis, den es bei Steam je gab; ohne nimmt das Programm die Preise, die es selbst gesehen hat.
- **Einmal gesagt, und rechtzeitig:** eine Meldung am PC, am Handy und auf Wunsch bei Discord und Co., jedes Angebot nur einmal. Wenn du magst, erinnert dich das Programm auch ein paar Stunden, bevor ein Angebot endet. Bisher gab es nur eine Zeile im Protokoll. Gekauft wird nie etwas.
- **Auch auf Android und iPhone:** Die Seite „Wunschliste und Angebots-Alarm“ in der Bibliothek zeigt Preise, Tiefstpreise und das Ende der Angebote, mit Suche und Filtern. Handys, die den PC steuern dürfen, können dort Wunschpreise setzen. Am PC wählst du, welche Handys die Liste sehen, und das Handy speichert nichts.

## 📅 Erscheinungskalender (2.8.1)
Zeigt, wann die Spiele deiner Steam-Wunschliste erscheinen, und sagt dir vorher Bescheid. Bei manchen Spielen nennt Steam den genauen Tag, bei anderen nur Monat, Quartal oder Jahr; die stehen unter dem Monat, denn der Kalender erfindet keinen Tag. Eine Anmeldung ist nicht nötig, aber die Wunschliste muss öffentlich sein oder ein Web-API-Key eingetragen.

- **Die Wunschliste als Kalender:** *Free Packages → Erscheinungskalender* zeigt jedes Spiel mit Bild an dem Tag, an dem es erscheint, Monat für Monat oder als Liste mit Countdown. Ein Klick öffnet die Store-Seite.
- **Sagt rechtzeitig Bescheid:** Du bekommst eine Meldung am Tag davor, wenn ein Spiel erschienen ist, wenn ein Termin genannt und wenn er verschoben wird. Am PC, am Handy und auf Wunsch bei Discord und Co. Einzelne Spiele lassen sich stummschalten.
- **Erfindet keinen Tag:** Nennt Steam nur Monat, Quartal oder Jahr, steht das Spiel unter dem Monat und nicht an einem ausgedachten Datum.
- **Zum Mitnehmen:** Alle genauen Termine lassen sich als Kalenderdatei für Google Kalender, Outlook oder das Handy speichern. Eine Anmeldung ist nicht nötig, aber die Wunschliste muss öffentlich sein oder ein Web-API-Key eingetragen.

## 📰 Neuigkeiten deiner Spiele (3.2.4)
Patchnotes und Neuigkeiten der Hersteller deiner Spiele, so wie Steam sie veröffentlicht. Anmeldung und Schlüssel sind nicht nötig. Steam wird Spiel für Spiel gefragt: oft zu dem, was du spielst, selten zum Rest.

- **Eine Liste für alle deine Spiele:** Der Knopf „Neuigkeiten deiner Spiele“ auf der Seite *Statistik* zeigt Patchnotes und Ankündigungen der Spiele, die du besitzt, das Neueste zuerst. Nur Patchnotes, nur Ungelesenes, nur Spiele mit Stern oder mit Suche. Den Text liest du direkt in der App, auf Deutsch, wo die Entwickler ihn übersetzt haben. Ein Rechtsklick auf ein laufendes Spiel öffnet dessen eigene Neuigkeiten.
- **Sagt Bescheid, wenn du willst:** Gib deinen Lieblingsspielen einen Stern, dann bekommst du eine Meldung, sobald es etwas Neues gibt, am PC, am Handy und auf Wunsch bei Discord und Co. Mehrere Beiträge kommen gesammelt in einer Meldung.
- **Schonend für Steam:** ohne Anmeldung und ohne Schlüssel. Die App fragt Spiel für Spiel, höchstens 240-mal pro Stunde: oft für das, was du spielst, selten für den Rest. Bei einer großen Bibliothek dauert es ein bis zwei Tage, bis jedes Spiel einmal dran war. Wie oft und für welche Spiele, lässt sich einstellen.
- **Android und iPhone:** Dieselbe Liste öffnet sich in der App auf der Seite *Bibliothek*, und jede Spielseite führt zu ihren eigenen Neuigkeiten. Was du auf einem Gerät gelesen hast, gilt auf allen als gelesen.

## 🔑 Keys einlösen (0.7.4)
Viele Steam-Keys auf einmal einfügen; das Programm löst sie nacheinander ein und beachtet Steams Grenze. Die Ergebnisliste (`keys_redeemed.json`) speichert Keys nur **maskiert**.

## 💾 Spielstände (0.7.8)
Listet jedes Spiel mit Steam-Cloud-Spielständen auf diesem PC. Ausgewählte oder alle Spiele als ZIP sichern, die neuesten N pro Spiel behalten (`savegame_keep`), jede Sicherung wiederherstellen. Vor jedem Wiederherstellen werden die aktuellen Dateien zuerst gesichert. Spielstände auf einen anderen PC: Sicherungsordner kopieren, dort auswählen, wiederherstellen.

**Spielstände außerhalb der Steam Cloud (1.3.9):** Mit der Ludusavi-Datenbank (offenes Manifest, bei Bedarf geladen, im Cache, wöchentlich per ETag aktualisiert) findet das Fenster auch Spielstände in AppData, Dokumente, Spielordner und Registry. Jeder Ort wird übertragbar gespeichert (`<winAppData>/…`), daher klappt das Zurückspielen auch auf einem anderen PC. Optionen: welche Spiele, Spielstand-/Einstellungsorte, andere Systeme, Proton, Registry, Sicherheitsbremsen, weitere Spieleordner – Grundansicht plus „Erweitert“. Lizenz: Ludusavi Manifest MIT, Daten PCGamingWiki CC BY-NC-SA 3.0.

**Savegame-Editor (1.4.1):** *✏ Spielstand bearbeiten…* öffnet die Spielstand-Dateien des gewählten Spiels und ändert einzelne Werte: JSON, INI/CFG, XML, plist, SQLite, Unity-PlayerPrefs in der Registry und gzip/zlib-gepackte Spielstände im eigenen Format, alles andere als Hex (Suche nach Zahlen und Text, Bytes ändern). Geschrieben werden nur die geänderten Werte, der Rest bleibt Byte für Byte. Vor jedem Speichern wird die Datei nach `savegames/editor/<AppID>/` kopiert (*Rückgängig* holt sie zurück); hat das Spiel die Datei inzwischen geändert, wird nichts geschrieben. Spiel vorher schließen. 22 Optionen (`save_editor_*`).

**Neuer Hauptreiter *💾 Spielstände* (1.4.7):** jedes Spiel deiner Bibliothek in einer Liste, daneben die auf diesem PC gefundenen Spielstände (Steam-Cloud-Ordner und Ludusavi-Orte): Quelle, Dateien, Größe, letzte Änderung und die bisherigen Sicherungen. Suche nach Name oder AppID, zeige alle Spiele, nur die mit oder nur die ohne Spielstand, und sortiere nach Name, letzter Änderung, Größe oder AppID – egal, was gerade idlet. *✏ Spielstand bearbeiten…*, *💾 Jetzt sichern*, *📂 Ordner öffnen* und *Orte anzeigen* gelten für das gewählte Spiel; *📄 Beliebige Datei öffnen…* öffnet einen Spielstand, den die Suche nicht gefunden hat. Vorher lag der Editor vier Klicks tief unter *Einstellungen → Extras → Savegames*. *✏ Spielstand bearbeiten…* öffnet den Editor direkt für dieses Spiel, *🗂 Savegames …* öffnet das Sicherungsfenster mit dem Spiel schon ausgewählt. beim Öffnen des Reiters automatisch suchen, auch Spielstände von Spielen außerhalb der Bibliothek zeigen, Sicherungen anzeigen und was ein Doppelklick macht (bearbeiten, Orte zeigen, Ordner öffnen, sichern). Gespeichert in `config.json` (`savetab_*`).

**Spielstände im Klartext, Cheat-Menü und Mods (1.5.7):**
- **Geld statt Kauderwelsch:** Geld, Erfahrung, Kekse oder Orbs stehen als einfache Werte da, mit Schnellknöpfen (+1.000.000, ×10, Max) und fertigen Cheats wie „alles reparieren“ oder „alle Fähigkeiten“. Erste Spiele: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheats & Klartext:** Der neue Knopf im Reiter Spielstände zeigt auch die Codes, Konsolenbefehle und Startoptionen, die die Spiele selbst mitbringen (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, insgesamt 20 Spiele), und setzt einen fertigen Spielstand ein (Tomb Raider 2013, Just Cause 2).
- **Mods aus dem eigenen GitHub-Repository:** mit einem Klick installiert, aktualisiert und entfernt, zuerst das Buckshot Mod Menu. Ein Setup startet nur, wenn seine Prüfsumme zu der von GitHub passt.
- **Nur offline:** Online-Spiele und Spiele mit Anti-Cheat bleiben gesperrt. Jeder Spielstand wird vor einer Änderung gesichert und danach noch einmal gelesen. Die Truck-Werte sind mit echten Spielständen geprüft, aber noch nicht im laufenden Spiel. Optionen: `cheats_*` in `config.json`, auch eigene Spielbeschreibungen.

**Spielstände von Nicht-Steam-Spielen, sicherere Registry-Spielstände (2.5.5):**
- **Spiele, die nicht von Steam sind:** Der Reiter *Spielstände* findet jetzt auch Spielstände von Spielen, die du selbst in Steam eingetragen hast, und von Spielen in Ordnern, die du nennst. Er schlägt sie in der Ludusavi-Datenbank nach (rund 2.700 Spiele, die es nicht auf Steam gibt, dazu alle, die es auch anderswo gibt).
- **Eigene Spiele:** Für alles, was keine Liste kennt, gibst du einen Namen ein und wählst die Ordner oder Dateien. Sichern und Zurückholen gehen wie bei jedem anderen Spiel. Ganze Laufwerke und Ordner wie Dokumente werden abgelehnt.
- **Registry-Spielstände sicher zurückholen:** Vor dem Zurückholen werden jetzt auch die vorhandenen Registry-Schlüssel gesichert, und die Rückfrage nennt die Schlüssel. Geschrieben werden nur Schlüssel, die die Datenbank diesem Spiel zuordnet, alles andere in einer Sicherung bleibt draußen. Ist ein Teil der Sicherung kaputt, wird gar nichts geändert.
- **Keine halben Werte mehr:** Unity-Spiele speichern manche Zahlen in einer ungewöhnlichen Form, die Sicherungen bisher in der Mitte abschnitten. Jetzt bleiben sie Byte für Byte erhalten. Neue Optionen: auch Schlüssel für alle Nutzer, neuere Werte behalten oder genau zurückholen, Größengrenze. Registry-Spielstände von Spielen, die unter Linux über Proton laufen, sind noch nicht dabei.

### Spielstände sichern sich von selbst (3.3.4)

- **Spielen, aufhören, gesichert:** Wenn du ein Spiel beendest, kopiert das Programm seine Spielstände. Vorher vergleicht es sie mit der letzten Sicherung, damit nichts doppelt kopiert wird, wenn sich nichts geändert hat.
- **Es räumt selbst auf:** Je Spiel bleiben fünf automatische Sicherungen, oder so viele, wie du willst. Auch ein Höchstalter und eine Grenze für den Platz kannst du festlegen. Die neueste bleibt immer, und von Hand gemachte Sicherungen werden dabei nie gelöscht.
- **Deine Regeln:** alle Spiele, nur bestimmte oder alle außer bestimmten. Auf Wunsch wird auch beim Start eines Spiels gesichert oder alle paar Minuten, während du spielst. Der Knopf „Geändertes jetzt sichern“ erledigt es sofort für alle Spiele. Gemeldet wird nur, wenn etwas schiefging, nach jeder Sicherung oder nie.
- **Auch auf Android und iPhone:** Die Seite „Spielstände“ in der Bibliothek zeigt, welche Spiele Sicherungen haben, von wann und wie groß. Handys, die den PC steuern dürfen, können dort eine Sicherung starten. Auf das Handy kommt nie eine Datei, und zurückgespielt wird nur am PC.
- Das klappt, solange das Programm läuft, und bei Spielen, die du über Steam startest. Auf dem Mac verrät Steam nicht, welches Spiel läuft, dort gibt es deshalb nur den Knopf. Ab Werk ist alles aus, einschalten kannst du es in den Einstellungen.

## 💽 Speicherplatz & Installationen (0.7.6)
Jeder Steam-Bibliotheksordner mit freiem Platz, jedes installierte Spiel nach Größe und zuletzt gespielt, *Ordner öffnen*, *In Steam deinstallieren*. **Reste** (Shader-Cache, Workshop-Dateien, abgebrochene Downloads nicht mehr installierter Spiele) kommen nur in den **Papierkorb** – nie endgültig gelöscht, nie ein Spielordner.

### Welche Spiele weg können, wenn ein Laufwerk voll ist (3.4.0)

- **Idlen ist nicht Spielen:** Steam schreibt an jedes geidlete Spiel „zuletzt gespielt: heute“. Das Programm rechnet sein eigenes Idlen vorher heraus, und du siehst, was du wirklich seit Jahren nicht angefasst hast.
- **Nur so viele wie nötig:** Du sagst, wie viele GB frei sein sollen. Das Programm markiert gerade genug Spiele dafür, große und lange nicht gespielte zuerst, und zählt vorher mit, was Steam zu löschen vergessen hat.
- **Deinstallieren tut Steam:** Du wählst aus, Steam fragt bei jedem Spiel noch einmal nach. Die Liste zeigt, welche Spiele ein Spielstand-Backup haben, und ein Knopf legt fehlende vorher an. Zum Idlen muss kein Spiel installiert sein.
- **Deine Regeln:** warnen unter einer Anzahl GB oder einem Anteil des Laufwerks; zuerst die größten, die am längsten nicht gespielten oder die mit den wenigsten Stunden; kürzlich gespielte, neue und viel gespielte bleiben; einzelne Spiele und Laufwerke lassen sich ganz ausnehmen.
- **Auch auf Android und iPhone:** Die Seite „Platz schaffen“ in der Bibliothek zeigt jedes Laufwerk und dieselbe Liste. Handys, die den PC steuern dürfen, können ein Spiel schützen. Deinstallieren lässt sich vom Handy aus nichts.
- Die Liste steht im Fenster „Installation und Speicher“ im Reiter „Platz schaffen“. Die Meldung über ein fast volles Laufwerk ist aus, bis du sie in den Einstellungen unter „Platz schaffen auf vollen Laufwerken“ einschaltest. Herausrechnen lässt sich nur Idlen, das dieses Programm notiert hat.

## 🗂 Sammlungen aufräumen (0.8.0, optional)
Baut zusätzliche Steam-Sammlungen nach Regeln, die du ankreuzt: Genre, Spielzeit-Gruppen, installiert, Gratis-Lizenzen, 100 % Achievements. **Standardmäßig passiert nichts.** Deine eigenen Sammlungen werden nie angefasst – das Programm schreibt nur Sammlungen mit seinem eigenen Namens-Präfix (`SIA · `). Steam muss geschlossen sein; vorher wird eine Sicherung gemacht, *Sicherung wiederherstellen* macht es rückgängig.

### Sammlungen füllen sich nach Regeln von selbst (1.5.3)
- **„Alle Demos“, „alle mit 100 % Achievements“, „alles ab 90 % Bewertung“:** In *🏷 Sammlungen aufräumen* hält jede Regel eine Steam-Sammlung gefüllt – oder je eine pro Genre, Haupt-Tag, Bewertung, Art, Erscheinungsjahr oder Entwickler.
- **Vorlagen und Regel-Editor:** 16 fertige Regeln unter *Aus Vorlage* oder eigene aus 28 Bedingungen (Art, Genre, Tags, Bewertung, Achievements, Spielzeit, Preis, Steam Deck, eigene Sammlungen …), verknüpft mit „alle“ oder „mindestens eine“. Mindestgröße, „nur die besten 20“ und Ausnahmen stehen unter *Erweitert*; wie viele Spiele passen, steht live daneben.
- **Nichts ohne Vorschau und Backup:** Die Vorschau nennt jedes Spiel, das dazukommt (＋) oder rausfliegt (−), geschrieben werden nur geänderte Sammlungen, und das Backup wird vorher mit dem Original verglichen. Solange Store-Daten fehlen, ist das Schreiben gesperrt. Deine eigenen Sammlungen bleiben unberührt.
- **In den Sammlungs-Regeln (1.9.0):** Durchspielzeit, der davon gespielte Anteil, Tage seit dem letzten Spielen und ProtonDB sind neue Bedingungen. „Steam Deck geprüft und unter 10 Stunden“ ist damit eine einzige Regel. Neue Vorlagen sind unter anderem *Gemeistert* (100 % Achievements und länger gespielt, als das Durchspielen dauert) und *Abgebrochen* (angefangen, nicht fertig und monatelang nicht angerührt). ProtonDB wird Spiel für Spiel gefragt, und nur für Spiele, die alle anderen Bedingungen erfüllen. Antworten bleiben gespeichert. Solange eine Note fehlt, ist das Schreiben der Sammlungen gesperrt, damit kein Spiel aus Versehen herausfällt. Durchspielzeiten kommen von IGDB mit deinem eigenen kostenlosen Schlüssel oder aus selbst eingetragenen Zeiten.

## 🧹 Steam-Reste
Entfernt leere `shadercache`-Ordner und verwaiste Registry-Schlüssel deinstallierter Spiele (standardmäßig an, `cleanup_steam_leftovers`). Knöpfe *Steam-Reste jetzt aufräumen* und *Steam neu starten*.

## 👥 Steam-Konten (1.5.9)
- **Ein Klick statt Anmelden:** *Einstellungen → Steam-Konten* zeigt die Konten, die sich Steam auf diesem PC schon gemerkt hat. Das Programm stoppt, was läuft, schließt Steam, stellt das andere Konto ein und startet Steam neu. Passwörter werden nie gelesen, abgefragt oder gespeichert.
- **Jedes Konto behält seine Sachen:** erledigte Spiele, Verlauf der Free Packages, Spielzeit- und Achievement-Einstellungen, Ausschlüsse, Web-API-Key und Store-Login gehören zu einem Konto und sind beim Zurückwechseln wieder da. Du wählst, was getrennt bleibt. Wechselt das eine Programm, zieht das andere mit.
- **Nichts geht verloren:** Die beiden Steam-Einstellungen werden vor jedem Wechsel gesichert und bei einem Fehler zurückgelegt, ein durch einen Absturz unterbrochener Wechsel wird beim nächsten Start beendet, und danach prüft das Programm, wer wirklich angemeldet ist.
- **Nach dem Wechsel** startet standardmäßig nichts, auf Wunsch das, was vorher lief oder was auf diesem Konto zuletzt lief. Unter *Erweitert*: Wartezeiten, Anzahl der Sicherungen, Offline-Modus, Steam minimiert starten, Anmeldenamen anzeigen (`account_*` in `config.json`).
- Konto hinzufügen: in Steam „Account wechseln“ wählen (nicht „Abmelden“), einmal anmelden und „Angemeldet bleiben“ ankreuzen.

## 🎪 Steam-Events (1.6.2)
- **Was läuft und was noch offen ist:** *Einstellungen → Steam-Events* zeigt den aktuellen Steam-Sale, wie viele seiner Gratis-Gegenstände du schon hast, was heute erledigt wurde und die Termine der nächsten Sales, Festivals und des Next Fest.
- **Erst einmal nur erinnern:** Standardmäßig sagt das Programm nur Bescheid, auf diesem PC und auf dem Handy, und jede Meldung kommt einmal. Wenn du es erlaubst, geht es täglich deine Entdeckungsliste durch, aber nur solange der Sale dafür etwas gibt und mit einer Pause nach jedem Spiel. Den Gratis-Sticker des Tages nimmt es mit, falls der Sale einen hat.
- **Nie Geld, Punkte oder Stimmen:** Es wird nichts gekauft, es werden keine Punkte ausgegeben, und deine Stimme bei den Steam Awards bleibt deine. Spiele aus der Liste gelten danach als angesehen. Ändert Steam etwas, sagt das Programm das und hört auf, statt zu raten.
- **Viele Optionen** unter *Erweitert*: welche Liste, wie viele pro Tag, Pause, Uhrzeit, welche Meldungen, wie viele Tage vorher (`event_*` in `config.json`). Beide Programme teilen sich den Fortschritt, nichts passiert doppelt. Geprüft mit einem nachgebauten Steam; die Schritte mit Login liefen noch nicht auf einem echten Konto.
- Das Handy braucht die App ab Version 1.6.2 und zeigt die Meldung in der Sprache des PC-Programms. Der Helfer läuft in den Fenstern beider Programme, nicht im Server-Modus.

## 📸 Screenshots und Workshop-Dateien in einem Fenster (1.6.3)
- **Alle Screenshots dieses PCs:** nach Spiel sortiert, mit Vorschau, Suche, Filtern und Größe. Die Spielnamen kommen von deinem PC, das klappt also auch offline.
- **Löschen mit Netz und doppeltem Boden:** Steam muss geschlossen sein, das Programm fragt vorher, und jedes Bild landet in einer Sicherungs-ZIP. Ein Klick holt alles zurück, samt Eintrag in Steams Liste.
- **Exportieren und hinzufügen:** Bilder als ZIP oder Ordner mit lesbaren Namen speichern oder eigene PNG- und JPG-Bilder in Steams Screenshot-Liste legen. Das Programm lädt nichts hoch und veröffentlicht nichts, das machst du selbst in Steam.
- **Workshop:** jeder geladene Inhalt mit Name, Größe und Zustand: aktuell, neuere Version wartet, fehlt, aus dem Workshop entfernt. Reste nicht mehr installierter Spiele wandern nach einer Rückfrage in den Papierkorb.
- **Optionen:** `shots_*` und `workshop_*` in `config.json`. Bisher nur mit ausgedachten Steam-Ordnern getestet, nicht mit einem echten.

### Screenshots landen von selbst in deinem eigenen Ordner (3.3.8)

- **F12 drücken, weiterspielen, wiederfinden:** Steam versteckt Screenshots in Ordnern, die nur Nummern als Namen haben. Wenn du ein Spiel beendest, legt das Programm von jedem neuen eine Kopie in deinen Ordner, mit lesbarem Namen wie „Half-Life 2 2026-12-28 21-04-10.jpg“ und einem Ordner je Spiel.
- **Nebenbei eine Sicherung in deiner Cloud:** Wähle einen Ordner, den Proton Drive, OneDrive oder ein anderer Dienst abgleicht, dann landen die Bilder auch dort. Das Programm selbst lädt nichts hoch.
- **Deine Originale bleiben, wie sie sind:** Steams Ordner wird nur gelesen, und in deinem Ordner wird nie etwas gelöscht oder ersetzt. Ein Bild, das schon da ist, wird nicht doppelt kopiert, und eine Kopie, die du wegwirfst, kommt nicht zurück.
- **Deine Regeln:** alle Spiele, nur bestimmte oder alle außer bestimmten; sortiert nach Spiel, Jahr oder Monat; auch die Bilder, die du schon hast, oder nur neue. Das Programm lässt Platz auf dem Laufwerk frei, ab Werk 1000 MB, und meldet sich nur, wenn etwas schiefgeht.
- **Auch auf Android und iPhone:** Die Seite „Screenshots“ in der Bibliothek zeigt, wie viele Bilder jedes Spiel hat und wie viele davon kopiert sind. Handys, die den PC steuern dürfen, können neue kopieren lassen. Kleine Vorschaubilder am Handy sind aus, bis du sie am PC erlaubst, denn auf Screenshots können Chats oder Namen zu sehen sein.
- Das klappt, solange das Programm läuft, und ist aus, bis du es einschaltest: in den Einstellungen unter „Screenshots automatisch kopieren“ oder im Fenster „Screenshots & Workshop“. Bilder ausgeblendeter Spiele bleiben außen vor, außer du willst sie.

## 🖼️ Bilder des ganzen Steam-Stores im Voraus (1.7.4)
- **Der ganze Store auf deiner Platte:** Eine Option in den Einstellungen lädt die Bilder aller Steam-Store-Seiten in eine einzige Datei. Store-Suche und Free Packages zeigen ihre Bilder dann sofort, auch ohne Internet. Ab Werk aus.
- **Du kennst die Größe vor dem Start:** Das Programm lädt ein paar echte Bilder und sagt, wie viel Platz und Zeit der Rest braucht. Gemessen im Dezember 2026 für den ganzen Store: etwa 12 GB in normaler Größe, 3 GB klein, 25 GB groß, mehrere Stunden im Hintergrund.
- **Du wählst aus:** ganzer Store, nur deine Bibliothek oder nur deine Wunschliste; Spiele, DLCs, Demos und mehr; Bildgröße, Ordner, Grenze in GB, Tempo und Uhrzeit (`spic_*`). Während du selbst spielst, macht es Pause.
- **Anhalten und weitermachen:** jederzeit anhalten, nach einem Neustart geht es dort weiter, wo es aufgehört hat. Beide Programme teilen sich die Datei und laden kein Bild doppelt. Vor dem Löschen wird immer gefragt.
- **Mehr Arbeitsspeicher für Bilder:** 256 MB statt 64, bis zu 8 GB (`qt_pic_memory_mb`).

## 🗃️ Jahresrückblick (1.9.8)
- **Die Personalakte deines PCs:** Der Knopf *Jahresrückblick* auf der Statistikseite öffnet eine Akte mit fünf Blättern: Stechkarte, Schichten, Einsätze, Ehrungen, Zeugnis. Jedes Blatt lässt sich als Bild speichern.
- **Nur Belegtes:** Gezählt werden aufgezeichnete Läufe und die Freischaltzeiten von Steam. Geschätzt wird nichts, und es steht dabei, ab welchem Tag es Daten gibt. Beim ersten Start liest das Programm ältere Läufe aus seinem eigenen Protokoll. Bei mehreren Steam-Konten lässt es das weg, weil im Protokoll nicht steht, wem ein Lauf gehört.
- **Beide Programme schreiben mit:** Welches Spiel wann lief und wann ein Gratis-Paket abgeholt wurde, bleibt jetzt dauerhaft erhalten: eine kleine Datei pro Jahr im Datenordner (`play_history_2026.json`). Sie bleibt auf deinem Computer.
- **Sechs Optionen:** Zum Beispiel die Anzahl der Spiele auf der Liste, Spielnamen verbergen oder nüchterne Sätze statt Augenzwinkern.

**Steam Replay (2.6.8)**

- **Ein sechstes Blatt, „Steam Replay“:** Der Jahresrückblick zeigt jetzt auch, was Steam selbst gezählt hat: Stunden, Spiele, Achievements, Tage am Stück, Stunden pro Monat und die meistgespielten Spiele, direkt neben den Aufzeichnungen der App.
- **Nichts geschätzt:** Steam zählt vom 1. Januar bis zum 14. Dezember auf allen deinen Geräten, die App nur, was sie auf diesem PC gestartet hat. Das steht auch auf dem Blatt. Liefert Steam keine Zahlen, steht dort der Grund, und ein Knopf öffnet den Replay auf der Seite von Steam.
- **Ehrlicher Hinweis:** Das Auslesen ist mit echten öffentlichen Replays getestet. Ein privater Replay braucht deine Steam-Anmeldung oder deinen Web-API-Key; das ist bisher nur mit einem nachgebauten Steam getestet.

## 🏆 Ein Trophäenschrank mit deinen seltensten Achievements (3.4.3)

- **Das Seltenste zuerst:** Steam zeigt nur Spiel für Spiel, wie selten ein Achievement ist. „Trophäenschrank“ stellt die freigeschalteten Achievements deiner ganzen Bibliothek in eine Liste, mit dem Anteil der Spieler, die jedes davon haben.
- **Punkte:** Je seltener, desto mehr: 1 Punkt für das, was jeder hat, 100 Punkte bei 1 %, 1000 Punkte bei 0,1 % und darunter. Dazu siehst du, wie viele du bis 1 %, 5 %, 10 %, 25 % und 100 % hast.
- **Drei Listen:** die Achievements, die Spiele mit ihren Punkten und ihrem seltensten Stück und was zuletzt dazugekommen ist. Du kannst sie durchsuchen und als CSV-Tabelle speichern.
- **Auf Wunsch ohne Hilfe dieses Programms:** Der Schalter „Nur Spiele ohne Hilfe dieses Programms“ lässt jedes Spiel weg, in dem der Achievements-Modus lief. Was übrig bleibt, hast du wirklich selbst geschafft.
- **Eine Meldung für ein seltenes Stück, wenn du magst:** Du wählst, ab wie viel Prozent, und ob für alle Spiele oder nur für die ohne Hilfe. Sie ist aus, bis du sie einschaltest.
- **Auch auf Android und iPhone:** Die Seite „Trophäenschrank“ in der Bibliothek zeigt dieselben Listen und den Schalter. Das Handy speichert nichts davon.
- Du öffnest ihn mit dem Knopf „Trophäenschrank“ auf der Seite „Statistik“. Er braucht deinen Web-API-Schlüssel, und die „Spieldetails“ müssen bei Steam öffentlich sein. Eine große Bibliothek wird Stück für Stück mit Pausen abgefragt, später nur noch Spiele mit neuen Achievements. Einzelne Spiele und solche mit Tausenden Achievements lassen sich weglassen.

## 📚 Den Stapel der Schande abarbeiten (3.4.4)

- **Was noch wartet:** „Stapel der Schande“ sortiert deine ganze Bibliothek in diese Gruppen: Nie angefasst, Spiele ich gerade, Liegen geblieben, Durchgespielt, Gemeistert, Aufgegeben, Endet nie.
- **Es zählt nur, was du wirklich gespielt hast:** Idlen ist abgezogen, und Achievements, die dieses Programm freigeschaltet hat, zählen nicht. Ein Spiel mit 100 %, das nie jemand gespielt hat, bleibt auf dem Stapel.
- **Was als Nächstes dran ist:** die Spiele in der Reihenfolge, die du wählst, jedes mit seiner Restzeit. Dazu siehst du, wie viele Stunden der ganze Stapel braucht und wann er bei deinem Tempo weg ist.
- **Dein Wort gilt:** Zustand und Durchspielzeit eines Spiels kannst du von Hand setzen, einzelne Spiele weglassen und die Listen als CSV-Tabelle speichern.
- **Meldungen nur, wenn du magst:** wenn du ein Spiel durch hast, und einmal pro Woche oder Monat, wie es um den Stapel steht. Beides ist aus, bis du es einschaltest.
- **Auch auf Android und iPhone:** Die Seite „Stapel der Schande“ in der Bibliothek zeigt dieselben Listen. Ein Handy, das steuern darf, kann auch den Zustand eines Spiels setzen. Das Handy speichert nichts davon.
- Du öffnest ihn mit dem Knopf „Stapel der Schande“ auf der Seite „Statistik“. Steam wird dafür nichts gefragt. Die Durchspielzeiten kommen mit deinem eigenen kostenlosen Schlüssel von IGDB oder von dir; auch ohne sie siehst du, was du nie angefasst hast.

## 📥 Steams Downloads im Blick (3.4.6)

- **Was lädt, was wartet und warum:** „Steam-Downloads“ zeigt jedes Spiel, das nicht aktuell ist, mit Fortschritt, Tempo und Restzeit, und führt eine Liste von dem, was fertig wurde.
- **Idlen blockiert deine Updates nicht mehr:** Solange du es in Steam nicht erlaubst, lädt es nicht, während ein Spiel läuft, und für Steam läuft ein geidletes Spiel. Mit „Idlen macht Platz für Downloads“ pausieren Spielzeit, Achievements und Sammelkarten, bis alles geladen ist, und machen dann von selbst weiter. Das ist aus, bis du es einschaltest; der Knopf „Jetzt Platz machen“ macht es einmal.
- **Der PC bleibt dafür wach:** Er schläft nicht ein, bevor Steam fertig ist. Was danach passiert, bestimmst du unter „PC-Schlaf“; auf Wunsch können auch Downloads allein ihn ausschalten.
- **Meldungen nur, wenn du magst:** für jedes fertige Spiel oder einmal, wenn alles da ist, und wenn Steam einen Download zurückhält.
- **Auch auf Android und iPhone:** Die Seite „Steam-Downloads“ in der Bibliothek zeigt dasselbe. Ein Handy, das steuern darf, kann das Idlen Platz machen oder weiterlaufen lassen. Das Handy speichert nichts davon.
- Du öffnest es mit dem Knopf „Steam-Downloads“ auf der Seite „Statistik“. Steams Dateien werden nur gelesen, seine Einstellungen nie geändert, und online wird Steam dafür nichts gefragt. Wie genau es mitkommt, hängt davon ab, wie oft Steam diese Dateien schreibt.

## 🪦 Sehen, welche deiner Spiele es nicht mehr zu kaufen gibt (3.4.7)

- **Was aus dem Shop verschwunden ist:** „Nicht mehr zu kaufen“ zeigt die Spiele deiner Bibliothek, die Steam nicht mehr verkauft, in drei Gruppen: Nicht mehr im Verkauf, Shopseite weg, Nicht in deinem Land. Du behältst sie und kannst weiterspielen.
- **Seit wann:** Steam sagt nicht, wann ein Spiel verschwunden ist. Deshalb schaut das Programm einmal am Tag von selbst nach und merkt sich den Tag. Bei allem, was schon vor dem ersten Blick weg war, steht „vor dem“ und dieser Tag.
- **Kein Fehlalarm:** Ein Spiel zählt erst, wenn es 12 Stunden später bei einem zweiten Blick immer noch fehlt. Behauptet der Shop, dass auf einmal die meisten deiner Spiele weg sind, wird nichts vermerkt.
- **Meldungen nur, wenn du magst:** wenn ein Spiel verschwindet, oder auch, wenn eines zurückkommt. Auch deine Wunschliste lässt sich beobachten, denn was dort verschwindet, kannst du bei Steam nicht mehr kaufen. Beides ist aus, bis du es einschaltest.
- **Auch auf Android und iPhone:** Die Seite „Nicht mehr zu kaufen“ in der Bibliothek zeigt dieselbe Liste. Das Handy speichert nichts davon.
- Du öffnest sie mit dem Knopf „Nicht mehr zu kaufen“ auf der Seite „Statistik“. Das kostet eine Anfrage an Steam je 200 Spiele, ohne Schlüssel und ohne Anmeldung. Demos, Testversionen und Werkzeuge bleiben draußen, außer du willst sie sehen. Die Liste lässt sich als CSV-Tabelle speichern.

## 🧩 Sehen, welche DLCs deinen Spielen fehlen und was sie kosten (3.4.9)

- **Was fehlt:** „DLCs deiner Spiele“ zeigt die DLCs deiner Spiele, die nicht auf deinem Konto sind, mit dem Preis von heute, dem Rabatt und dem Tag, an dem das Angebot endet. Umschalten kannst du zwischen: Alle fehlenden, Im Angebot, Gratis, Neu, Spiele.
- **Wie vollständig jedes Spiel ist:** Bei den Spielen steht, wie viele ihrer DLCs du hast und was die fehlenden zusammen kosten, heute und ohne Rabatt.
- **Es wird nicht geraten:** Was dir gehört, steht in Steams Lizenzliste auf diesem PC. Fehlt sie, sagt die Seite das, statt einfach alles als fehlend zu zeigen.
- **Meldungen nur, wenn du magst:** wenn für eines deiner Spiele ein neues DLC erscheint oder eines im Angebot ist, ab einem Rabatt und bis zu einem Preis deiner Wahl. Jedes Angebot wird einmal gemeldet. Aus, bis du es einschaltest.
- **Auch auf Android und iPhone:** Die Seite „DLCs deiner Spiele“ in der Bibliothek zeigt dieselben Listen. Das Handy speichert nichts davon.
- Du öffnest es mit dem Knopf „DLCs deiner Spiele“ auf der Seite „Statistik“. Es braucht eine Anfrage an Steam je 200 Spiele und je 200 DLCs, ohne Schlüssel und ohne Anmeldung. Das Programm kauft nie etwas: Ein Doppelklick öffnet nur die Shopseite. Die Listen lassen sich als CSV-Tabelle speichern.

## 🚀 Startoptionen aller Spiele sehen, ändern und zurückholen (3.5.0)

- **Alle in einer Liste:** Steam versteckt Startoptionen wie `-novid` in den Eigenschaften jedes einzelnen Spiels. „Startoptionen“ zeigt sie für deine ganze Bibliothek, mit Suche und als CSV-Tabelle.
- **Geändert wird nur, wenn Steam zu ist:** Steam schreibt seine Datei beim Beenden selbst und würde jede Änderung wieder überschreiben. Deshalb wartet eine Änderung und wird geschrieben, sobald Steam zu ist. Das Programm beendet Steam dafür nie und legt vorher eine Kopie der Datei an.
- **Es geht nichts mehr verloren:** Startoptionen liegen nicht in der Steam Cloud. Verschwinden sie auf diesem PC, zum Beispiel nach einer Neuinstallation von Steam, setzt „Verlorene zurückholen“ sie wieder ein. Das Programm merkt sich jede Änderung mit Tag.
- **Viele Spiele auf einmal:** Wähle mehrere Spiele aus, um etwas anzuhängen, etwas herauszunehmen oder eine eigene Vorlage zu nehmen. Was nach einem Versehen aussieht, wird markiert: ein offenes Anführungszeichen, ein doppeltes Wort, ein fehlendes `%command%`.
- **Auf Android und iPhone nur zum Lesen:** Eine Startoption kann jedes Programm starten, deshalb kann kein Handy eine ändern. Passwörter und Schlüssel darin schwärzt der PC, bevor er sie schickt.
- Du öffnest sie mit dem Knopf „Startoptionen“ auf der Seite „Statistik“. Steam wird nichts gefragt, alles passiert in einer Datei auf diesem PC.

## 👥 Wie viele Menschen deine Spiele gerade spielen (3.5.2)

- **Ein Blick in jede Lobby:** „Spielerzahlen“ zeigt für deine ganze Bibliothek, wie viele Menschen jedes Spiel in diesem Moment laufen haben, mit Suche, Filter und als CSV-Tabelle.
- **Von überfüllt bis ausgestorben:** Jedes Spiel verrät, wie lebendig es ist. Spiele ohne eine einzige Seele sind markiert, ebenso die, in denen dein idlender PC die ganze Community ist. Zählt Steam ein Spiel nicht, steht das da und keine Null.
- **Was üblich ist:** Steam verrät immer nur die aktuelle Zahl. Deshalb notiert das Programm den besten Wert jedes Tages und zeigt nach drei Tagen, ob mehr oder weniger Menschen spielen als sonst, dazu den höchsten Wert, den es gesehen hat.
- **Wenn ein Spiel aufwacht oder einschläft:** Auf Wunsch bekommst du eine Meldung, am PC, am Handy oder in Discord. Sie zählt erst, wenn ein zweiter Blick Stunden später dasselbe sagt, denn um vier Uhr morgens ist jedes Spiel still. Ab Werk aus.
- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filter, auch in der Demo. Ausgeblendete Spiele bleiben draußen.
- Du öffnest sie mit dem Knopf „Spielerzahlen“ auf der Seite „Statistik“. Es braucht weder Schlüssel noch Anmeldung. Steam antwortet je Anfrage nur für ein Spiel, deshalb wird eine große Bibliothek in Häppchen über den Tag verteilt abgefragt; wie oft und wie schnell, bestimmst du.

## ☁️ Spielstände in der Steam-Cloud ansehen und auf den PC sichern (3.5.3)

- **Ein Blick in die Wolke:** „Spielstände in der Steam-Cloud“ zeigt, für welche Spiele Steam Dateien von dir aufhebt, wie viele und wie groß, auch bei Spielen, die nicht installiert sind. Mit Suche, Filter und als CSV-Tabelle, dazu für jedes Spiel die Liste seiner Dateien.
- **Kopien für zu Hause:** Ein Knopf legt Kopien in einen Ordner auf deinem PC, jedes Spiel in seinen eigenen. Danach wird nur noch geholt, was neu oder geändert ist. Auf Wunsch macht das Programm das von selbst; ab Werk ist das aus.
- **Ältere Fassungen bleiben:** Ändert sich ein Spielstand, werden deine bisherigen Kopien aufgehoben, ab Werk drei je Datei. Was aus der Cloud verschwindet, bleibt auf deinem PC.
- **Es wird nur gelesen:** In der Cloud wird nichts geändert, gelöscht oder hochgeladen. Wird das Laufwerk zu voll, hört das Kopieren rechtzeitig auf und sagt Bescheid.
- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filter, auch in der Demo, und ein Knopf, mit dem der PC ein Spiel oder alle kopiert. Die Kopien landen immer auf dem PC, und Dateinamen sieht das Handy nicht.
- Du öffnest sie mit dem Knopf „Spielstände in der Steam-Cloud“ auf der Seite „Statistik“. Benutzt wird der Web-Login, den du schon für die Gratis-Pakete eingerichtet hast. Nachsehen kostet eine Anfrage an Steam, Kopieren eine weitere für jedes Spiel, bei dem es etwas Neues gibt.

## 📌 Eigene Notizen, Noten und Stand für jedes Spiel (3.5.5)

- **Wo war ich noch gleich?** „Merkzettel“ merkt sich zu jedem Spiel eine Notiz: wo du aufgehört hast, was als Nächstes kommt und welche Tür du nie wieder öffnen solltest. Mit Suche in Namen und Texten, Filtern, angehefteten Spielen ganz oben und als CSV-Tabelle.
- **Deine Note, dein Urteil:** fünf Sterne mit halben, 1 bis 10 oder 1 bis 100; die Skala lässt sich jederzeit wechseln, ohne dass etwas verloren geht. An derselben Stelle sagst du, ob ein Spiel fertig, pausiert oder abgebrochen ist, und „Stapel der Schande“ weiß es sofort. Eine Liste zeigt, was du durchgespielt, aber nie benotet hast.
- **Erinnerung im richtigen Moment:** Auf Wunsch erscheint die Notiz, wenn du ein Spiel startest, und am Ende wirst du gefragt, wo du aufgehört hast. Geidlete Spiele zählen nicht. Ab Werk aus.
- **Privat:** Die Notizen bleiben im Ordner des Programms. Steam sieht sie nie, sie stehen nicht im Protokoll, und Meldungen ans Handy sagen nur, dass es eine Notiz gibt, nicht was darin steht.
- **Auf Android und iPhone:** lesen, schreiben, benoten und anheften vom Sofa aus, auch in der Demo. Wurde die Notiz inzwischen am PC geändert, wird nichts überschrieben, sondern du erfährst es. Das Handy behält keine Kopie, und du bestimmst, welche Handys die Notizen sehen.
- Du öffnest ihn mit dem Knopf „Merkzettel“ auf der Seite „Statistik“ oder mit „Notiz und Note“ im Menü eines Spiels. Für Erinnerungen muss bekannt sein, welches Spiel läuft; wo Steam das nicht verrät, gehen die Notizen trotzdem.

## 🛍️ Deine Spiele aus anderen Läden, verglichen mit Steam (3.5.6)

- **Was gehört mir wo?** „Spiele aus anderen Läden“ listet auf, was du bei Epic, GOG und Amazon besitzt, gelesen aus Epic Games Launcher, GOG Galaxy, Heroic und Amazon Games. Hast du in GOG Galaxy Xbox, Ubisoft oder andere Konten verknüpft, sind deren Spiele auch dabei. Mit Suche, Filtern, deinen Stunden und als CSV-Tabelle.
- **Nicht doppelt kaufen:** Die Liste zeigt, was du auch auf Steam hast und was auf deiner Steam-Wunschliste steht, obwohl es dir woanders schon gehört.
- **Ehrlich bei Namen:** Verglichen wird nach Namen. Unterscheidet sich nur die Ausgabe, etwa „Ultimate Edition“, steht „wohl“ dabei, und Remaster bleiben eigene Spiele. Heißen zwei Spiele nur zufällig gleich, beendet ein Rechtsklick den Vergleich.
- **Auf Wunsch eine Meldung:** wenn du ein Spiel doppelt hast oder dir ein Wunsch woanders schon gehört. Ab Werk aus.
- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filtern, auch in der Demo. Ordner werden nie geschickt, ausgeblendete Spiele bleiben draußen, und du bestimmst, welche Handys sie sehen.
- Du öffnest es mit dem Knopf „Spiele aus anderen Läden“ auf der Seite „Statistik“. Gelesen werden nur Dateien, die die Launcher auf diesem PC ablegen: keine Anmeldung, kein Internet, und dort wird nichts verändert. Ein Launcher, der nicht installiert ist, wird einfach übersprungen.

## 🤝 Programme, die mit deinen Spielen starten und enden (3.5.8)

- **Deine Helfer kommen mit:** OBS, Discord, ein Mod-Manager oder dein eigenes Skript starten von selbst, wenn du zu spielen anfängst, und schließen sich wieder, wenn du fertig bist. Nach dem Spiel wird kurz gewartet, damit ein Absturz nicht gleich alles mitreißt.
- **Für jedes Programm ein eigener Plan:** für alle Spiele, alle außer einigen oder nur bestimmte; zusammen mit dem Spiel oder danach (gut für ein Backup); mit Verzögerung, Startoptionen, eigenem Ordner und minimiert (Windows).
- **Es schließt höflich:** offen lassen, zum Schließen auffordern oder notfalls erzwingen. Ein Programm, das vorher schon lief, wird nie geschlossen.
- **Nur echtes Spielen zählt:** Spiele, die bloß geidlet werden, starten nichts.
- **Auf Android und iPhone:** Du siehst, welche Programme offen sind und was zuletzt passiert ist, auch in der Demo, und kannst jedes an- und ausschalten. Ein Handy kann kein Programm hinzufügen oder starten und sieht nie eine Datei oder einen Ordner.
- Du öffnest es mit dem Knopf „Programme zu deinen Spielen“ auf der Seite „Statistik“; „Mit diesem Spiel starten“ im Menü eines Spiels ordnet schnell eins zu. Ein Programm, das Administratorrechte verlangt, wird nicht gestartet; im Verlauf steht es dann.

## 🧩 Workshop-Mods beobachten und sichern (3.5.9)

- **Sieh, was deine Mods treiben:** „Workshop-Mods“ listet jede Mod aus dem Steam-Workshop auf diesem PC auf: welche ein Update hat, welche sich seit dem letzten Spielen geändert hat und welche aus dem Workshop verschwunden ist. Mit Suche, Filtern, Größe und als CSV-Tabelle.
- **Behalte, was sonst weg wäre:** Löscht ein Autor eine Mod, entfernt Steam sie früher oder später auch von deinem PC. Auf Wunsch kopiert das Programm deine Mods vorher in einen Ordner deiner Wahl: alle, nur die bestimmter Spiele oder nur die gerade verschwundenen.
- **Der Weg zurück nach einem schlechten Update:** Hebe bis zu 20 ältere Fassungen je Mod auf, für den Tag, an dem ein Update deinen Spielstand zerlegt.
- **Kein Fehlalarm:** Eine verschwundene Mod wird erst nach einem zweiten Blick gemeldet, und behauptet Steam, mehrere Mods und damit alle, die du hast, seien auf einmal weg, glaubt das Programm es nicht. Meldungen über verschwundene Mods oder Updates sind aus, bis du sie einschaltest.
- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filtern, auch in der Demo. Von dort kannst du neu nachsehen oder kopieren lassen; die Dateien bleiben immer auf dem PC, und Ordner werden nie gesendet.
- Du öffnest es mit dem Knopf „Workshop-Mods“ auf der Seite „Statistik“. Es braucht keinen Schlüssel und keine Anmeldung. Das Programm kopiert nur, was Steam schon heruntergeladen hat, und ändert nichts in Steams Ordnern.

## 📔 Ein Tagebuch, was du wirklich gespielt hast (3.4.1)

- **Ohne das Idlen:** Steam wirft Spielen und Idlen in einen Topf, deshalb sagen seine Stunden hier wenig. Das Tagebuch notiert jedes Spiel, das läuft, ohne dass dieses Programm es gestartet hat, mit Anfang und Ende.
- **Deine echten Stunden, ab dem ersten Tag:** Die Liste „Echte Stunden der Bibliothek“ zieht das Idlen, von dem dieses Programm weiß, von Steams Stunden ab, für jedes Spiel und für deine ganze Bibliothek.
- **Vier Listen und ein Diagramm:** Spiele, Tage, Sitzungen und echte Stunden, für heute, 7 Tage, 30 Tage, ein Jahr oder alles, daneben der gleiche Zeitraum davor. Du kannst sie durchsuchen und als CSV-Tabelle speichern.
- **Deine Regeln:** Zu kurze Sitzungen zählen nicht, und so lange, dass du wohl das Schließen vergessen hast, auch nicht; kurze Pausen gehören zur Sitzung; eine lange Nacht kann zum Abend davor gehören; einzelne Spiele bleiben draußen. Sitzungen lassen sich löschen, alte auf Wunsch von selbst vergessen.
- **Meldungen, wenn du magst:** eine Erinnerung an die Pause, ein Hinweis, wenn deine Grenze für den Tag erreicht ist, und eine Zusammenfassung jede Woche oder jeden Monat. Sie sind aus, bis du sie einschaltest.
- **Auch auf Android und iPhone:** Die Seite „Spieltagebuch“ in der Bibliothek zeigt dieselben Listen. Das Handy speichert nichts davon und kann nichts löschen.
- Du öffnest es mit dem Knopf „Spieltagebuch“ auf der Seite „Statistik“; die Optionen stehen in den Einstellungen unter „Spieltagebuch“. Sitzungen werden unter Windows und Linux mitgeschrieben, solange das Programm läuft. Am Mac verrät Steam nicht, welches Spiel läuft, dort gehen nur die echten Stunden. Idlen aus der Zeit, bevor das Programm mitschrieb, ist nicht bekannt und zählt als gespielt.

## 👥 Mit Freunden vergleichen (3.1.2)
Deine Spielzeit neben der deiner Steam-Freunde: alle Stunden, die letzten zwei Wochen und jedes gemeinsame Spiel. Die App sieht nur, was Steam allen zeigt; geschlossene Profile stehen als privat in der Liste. Was sie liest, bleibt auf diesem PC.

- **Drei Ansichten:** „Freunde“ sortiert alle nach Stunden, mit deinem Platz und den Leuten direkt vor und hinter dir. „Ein Freund“ stellt dich Spiel für Spiel neben eine Person. „Spiel für Spiel“ zeigt deinen Platz unter allen Freunden, die dasselbe Spiel besitzen.
- **Gleiches Maß für alle:** Deine eigenen Stunden werden genauso abgefragt wie die deiner Freunde, niemand bekommt einen Vorsprung geschenkt. Solange Spiele laufen, wachsen deine Stunden in der Liste mit.
- **Wo du es findest:** Knopf „Mit Freunden vergleichen“ auf der Seite *Statistik*. Die App fragt einen Freund nach dem anderen ab, höchstens einmal am Tag, außer du willst es früher. Einzelne Leute und einzelne Spiele lassen sich ausnehmen.

## 🏅 Achievements vergleichen (3.2.6)
Deine Achievements neben denen deiner Steam-Freunde: alle zusammen, Freund für Freund und Spiel für Spiel, bis hin zum einzelnen Achievement. Die App sieht nur, was Steam allen zeigt. Was sie liest, bleibt auf diesem PC; außer ihm können es nur deine gekoppelten Handys anzeigen.

- **Drei Ansichten:** „Freunde“ sortiert alle nach freigeschalteten Achievements, nach Spielen mit 100 % oder nach durchschnittlichem Fortschritt. „Ein Freund“ stellt dich Spiel für Spiel neben eine Person und zeigt auf Wunsch nur Spiele, in denen einer von euch mehr hat. „Spiel für Spiel“ zeigt je Spiel deinen Platz und wer die meisten hat.
- **Bis zum einzelnen Achievement:** Ein Doppelklick auf ein Spiel zeigt jedes Achievement, was dafür zu tun ist, wie selten es weltweit ist und seit wann ihr es habt. Was nur dein Freund hat, steht oben. Texte versteckter Achievements bleiben verdeckt, bis du sie sehen willst.
- **Schonend für Steam:** Eine Anfrage deckt bis zu 100 Spiele ab, und später fragt die App nur noch nach Spielen mit neuer Spielzeit, höchstens alle drei Tage, außer du willst es früher. Pause, Zahl der Freunde und Alter sind einstellbar.
- **Wo du es findest:** Knopf „Achievements vergleichen“ auf der Seite *Statistik*. Freunde und Spiele, die du beim Stundenvergleich ausgelassen hast, fehlen auch hier.
- **Auch auf Android und iPhone:** „Achievements vergleichen“ auf der Statistik-Seite der App und auf der Seite jedes Spiels: die Rangliste, ein Freund und jedes Achievement eines Spiels mit Datum. Welche Handys es sehen dürfen, bestimmst du am PC (`remote_friend_achievements`): wie bei den Stunden, alle, die mit „Steuern“, nur Admin-Handys oder keines. Unterwegs ist es verschlüsselt, und das Handy speichert nichts davon.

## 🎲 Ein Spieleabend mit deinen Steam-Freunden (3.6.7)

- **Was können wir heute alle spielen?** Hake an, wer mitmacht, und „Spieleabend“ zeigt die Mehrspieler-Spiele der ganzen Runde: wer sie hat, wie viele Stunden ihr zusammen habt, die Bewertungen und den Preis. Speichere die Gruppe, dann reicht beim nächsten Mal ein Klick.
- **Nicht nur, was alle haben:** Bei Spielen mit Remote Play Together reicht ein Exemplar für alle. Gratis-Spiele und solche, die nur einem von euch fehlen, stehen auch in der Liste, mit Namen und Preis. Das Programm kauft nie etwas.
- **Passend zu eurem Abend:** online, Koop, gegeneinander, auf einem Sofa oder im lokalen Netzwerk; neu für alle oder allen bekannt; nach Stunden, Bewertungen, Name oder Preis. Könnt ihr euch trotzdem nicht einigen, entscheidet das Los, und die Liste wandert als Text in euren Chat.
- **Geraten wird nicht:** Wer seine Spiele bei Steam verbirgt, wird genannt, aber nicht mitgezählt. Der Shop wird nach Spielen gefragt, nie nach Personen. Steam verrät nicht, wie viele Leute in ein Spiel passen, also schau auf die Shopseite, bevor es alle installieren.
- **Auf Android und iPhone:** dieselben Gruppen, Filter und dasselbe Los, auch in der Demo. Welche Handys es sehen dürfen, bestimmst du am PC (`remote_night`): wie bei den Stunden, alle, die mit „Steuern“, nur Admin-Handys oder keines. Die Namen reisen verschlüsselt, und das Handy speichert nichts davon.
- Du öffnest ihn mit dem Knopf „Spieleabend“ auf der Seite „Statistik“. Er nutzt deinen kostenlosen Steam-Web-API-Schlüssel. Personen und Spiele, die du beim Vergleich mit Freunden auslässt, bleiben auch hier draußen.

## 🔎 Store-Suche (1.4.9)
Eigener Hauptreiter nach **📊 Statistik**: durchsucht den ganzen zwischengespeicherten Steam-Katalog (~200.000 Apps) offline. Filter nach Art, Preis, Rabatt, Achievements, Bewertung, Erscheinungsdatum, Plattformen, Steam Deck, Tags, Kategorien, Entwickler und Publisher – oder eine Suchzeile wie `trophäen>=5000 preis<=2`. **Spiele aus der Bibliothek ausblenden** ist standardmäßig an. Vorlagen: *5000+ Achievements*, *günstigste Spiele für den Game-Count* (echte Kaufspiele, kein Free-to-play, nach Preis sortiert), *gut bewertet und billig* u. a.; eigene speicherbar. Spalten, Sortierung und Trefferlimit unter *Anzeige-Optionen*; Export als CSV. Beim ersten Mal holt der Katalog die Zusatzfelder einmalig nach (ca. 25 Minuten im Hintergrund).

**In der Store-Suche (1.9.0):** zwei neue Spalten, *Durchspielzeit* und *ProtonDB* (wie gut ein Spiel unter Linux und auf dem Steam Deck läuft). Beide lassen sich sortieren, im Formular filtern und in die Suchzeile tippen, zum Beispiel `deck:verified beat<=10` oder `proton:gold`. Der Knopf *Durchspielzeiten und ProtonDB laden* fragt die Spiele der aktuellen Suche ab.

- **Pakete neben Spiele in der Store-Suche:** jedes Bundle und Paket auf Steam (rund 49.500) mit der Zahl der Spiele, wie viele davon für dich neu sind, und dem Preis pro neuem Spiel. Dazu fertige Suchen wie *Am billigsten pro Spiel* oder *Alles bis 1 €*, Filter und Sortierung. Das erste Laden dauert ungefähr zehn Minuten, danach ist die Liste sofort da. (2.1.1)
- **Markieren und einsammeln:** Spiele und Pakete in beiden Listen ankreuzen, zum Beispiel alle für 49 Cent, und *In den Warenkorb legen* legt sie zusammen in deinen Steam-Warenkorb. Vorher siehst du die Liste mit den heutigen Preisen. Was du schon hast, was schon im Warenkorb liegt oder in einem markierten Paket steckt, bleibt weg.
- **Das Programm bezahlt nie:** Es füllt nur den Warenkorb. Den Kauf schließt du selbst auf der Seite von Steam ab.
- **Ehrlicher Hinweis:** Das Laden der Pakete und Preise ist mit dem echten Steam getestet. Das Füllen des Warenkorbs mit einem angemeldeten Konto ist bisher nur mit einem nachgebauten Steam getestet.

- **Paket-Katalog:** In den Cache-Optionen gibt es unter dem Steam-Katalog einen neuen Block. *Gesamten Paket-Katalog cachen* fragt Steam nach jeder Paketnummer, die es gibt, und legt die Antworten in `steam_cache.db`: Name, Preis, Inhalt und Rabatt von allem im Store, dazu das, was Steam über Pakete außerhalb des Stores verrät. Bei vielen davon sagt Steam nur, dass es sie gibt. (2.1.9)
- **In deinem Tempo:** Du startest, pausierst und aktualisierst ihn getrennt von allem anderen. Der erste Durchlauf dauert etwa fünf bis sechs Stunden; nach einer Pause oder einem Neustart geht es an derselben Stelle weiter. Er ist aus, bis du ihn einschaltest, und du wählst, wie viel geladen wird.
- **Bleibt von selbst frisch:** Pakete, die Steams Änderungsliste nennt, werden innerhalb von Minuten neu abgefragt. Dazu kommen kurze Durchläufe nach der Regel in der Cache-Tabelle und alle 30 Tage ein kompletter. Aktualisieren löscht nie etwas.
- **Paketsuche inklusive:** Solange der Katalog an ist, nimmt die Paketsuche seine Liste und lädt keine eigene mehr.

## 🔎 Suche in jeder Spalte (0.5.9)
Jede Tabelle hat ein Suchfeld pro Spalte: Text, `!wort` (ohne), `>20`, `<5`, `5..10`, `a | b` (oder).

## Meldungen an Discord, Telegram und mehr (2.6.0)

Alles ist aus, bis du es einschaltest, und du nutzt deine eigenen Zugänge; dazwischen sitzt kein gemeinsamer Dienst. Discord und Telegram können lesen, was dort ankommt. Adressen und Tokens werden verschlüsselt gespeichert und stehen nie im Protokoll.

- **Vier neue Orte für Meldungen:** Discord, Telegram, Home Assistant und jeder eigene Webhook (n8n, Node-RED, Slack …). Fertige Spiele, Stopps, Gratis-Pakete, Steam-Events, Internet-Ausfälle und der Guten-Morgen-Bericht kommen dort an, auch ohne Handy.
- **Jeder nutzt seine eigenen Zugänge:** Es sitzt kein gemeinsamer Dienst dazwischen, und alles ist aus, bis du es einschaltest. Adressen und Tokens werden verschlüsselt gespeichert und im Protokoll geschwärzt.
- **Jeder Ort hat eigene Regeln:** welche Meldungen, mit oder ohne Spielnamen, lautlos oder nicht. Ruhezeit, Sammeln und Tageslimit gelten für alle. Home Assistant und die eigene Adresse können zusätzlich regelmäßig ein Lebenszeichen bekommen.
- **Erst testen, dann vertrauen:** Jeder Ort hat einen Testknopf und sagt in klaren Worten, was nicht stimmt. Den Telegram-Chat findet die App auf Knopfdruck. Hängt ein Dienst, laufen die anderen und die Spiele weiter.

### Discord

1. In Discord: Rechtsklick auf deinen Kanal → Kanal bearbeiten → Integrationen → Webhooks → Neuer Webhook.
2. Webhook-URL kopieren und oben einfügen.
3. Test schicken, dann einschalten.

### Telegram

1. In Telegram an @BotFather „/newbot“ schreiben, einen Namen aussuchen und das Token oben einfügen.
2. Deinen neuen Bot öffnen, auf Start tippen und ihm irgendetwas schreiben.
3. „Meinen Chat finden“ drücken, Test schicken, dann einschalten.

### Home Assistant

1. In Home Assistant dein Profil öffnen → Sicherheit → langlebiges Zugriffstoken erstellen und oben einfügen. Der Weg „Webhook“ braucht kein Token, nur die ID des Webhook-Auslösers.
2. Test schicken, dann einschalten.
Als Ereignis (steam_idle_message) oder Webhook können deine Automationen auf kind, title und text reagieren.

### Eigene Adresse (Webhook)

Für alles andere, was einen Webhook annimmt, zum Beispiel n8n, Node-RED, Slack, Mattermost oder ein eigenes Skript. Außerhalb deines Heimnetzes muss die Adresse mit https beginnen.

## 🌐 Eine Browser-Erweiterung zeigt auf den Steam-Seiten, wie weit ein Spiel hier ist (2.7.8)

- **Ein Kasten auf der Spielseite:** Im Shop, in der Community und bei den Sammelkarten siehst du Stunden, Ziel, Achievements und ob das Spiel gerade läuft. Ein Klick startet oder stoppt es. Steht es auf deiner Gratis-Liste, sagt der Kasten auch das.
- **Kleine Marken auf den Bildern:** In der Suche, in Listen und auf der Startseite trägt jedes Spiel deiner Bibliothek seine Stunden. ▶ = läuft, ✓ = Ziel erreicht.
- **Preis und Tiefstpreis (3.2.3):** Auf der Shop-Seite eines Spiels, das du noch nicht hast, zeigt der Kasten den heutigen Preis, den Tiefstpreis aller Zeiten mit Datum und den Abstand dazwischen. Beim Tiefstpreis wird er grün. Dafür brauchst du deinen eigenen kostenlosen IsThereAnyDeal-Schlüssel in den Preis-Einstellungen des Programms.
- **Ohne Schlüssel:** Der Kasten zeigt den niedrigsten Preis, den das Programm selbst gesehen hat, und seit wann es hinschaut. Er behauptet nicht, dass es nie billiger war.
- **Einstellbar:** Im Programm oder in der Erweiterung abschalten, auch bei eigenen Spielen zeigen und festlegen, wie nah am Tiefstpreis der Kasten grün wird.
- **Was Dinge wert sind (3.6.4):** In der Marktsuche und in deinem Inventar zeigt eine kleine Marke auf jedem Gegenstand, was du nach Gebühren dafür bekommst und wie viele du hast. Die Werte stammen aus dem, was das Programm schon weiß, eine volle Seite kostet Steam also keine einzige Anfrage. „≈“ steht für einen ungefähren Wert aus der Liste des ganzen Marktes.
- **Der Gegenstand, dessen Seite offen ist:** Preis, dein Erlös nach Gebühren, wie viele du hast, die Veränderung über 30 Tage und ein Jahr, die Spanne des letzten Jahres und die Verkäufe der letzten 24 Stunden.
- **Dein Inventar:** Die Inventarseite zeigt, wie viele Gegenstände du hast und was sie nach Gebühren bringen.
- **Abzeichen:** Auf der Seite eines Abzeichens holt ein Klick, was die fehlenden Karten für die nächste und für die höchste Stufe kosten. Der nächste Knopf öffnet Steams eigene Kaufseite mit genau diesen Karten.
- **Nur schauen:** Die Erweiterung kauft, verkauft und bestätigt nie etwas, das machst du bei Steam. Jeder Teil lässt sich abschalten, und du wählst, welchen Betrag die Marken zeigen und ab welchem Betrag sie erscheinen.
- **Das Symbol im Browser:** Es zeigt, wie viele Spiele laufen. Ein Klick darauf zeigt sie dir, stoppt einzelne und startet oder stoppt die Spielzeit.
- **So bekommst du sie:** Einstellungen → Browser-Erweiterung → „Erweiterung einrichten“ zeigt die drei Schritte. Sie läuft in Chrome, Edge, Brave, Opera, Vivaldi und Firefox. In den Browser-Stores steht sie noch nicht, darum lädst du sie aus einem Ordner; nach einem Update des Programms erneuert sie sich selbst. Firefox vergisst sie beim Schließen.
- **Privat:** Sie spricht nur mit dem Programm auf demselben PC, mit eigenem Schlüssel. Sie sieht weder Passwörter noch deine Steam-Anmeldung und kann keine Achievements freischalten. Auf Wunsch darf sie nur zuschauen.

## 🔤 Schrift nach Wahl: 60 dabei, über 1.800 weitere auf Klick (3.6.1)

- **Jedem Teil seine Schrift:** Unter „Aussehen“ → „Schriften“ suchst du aus, womit Text, Überschriften, Listen und Code geschrieben werden. Das Fenster wechselt sofort, und ein Klick holt die übliche Schrift zurück.
- **Eine Liste, die Tausende verträgt:** Jeder Name steht in seiner eigenen Schrift da, schon vor dem Laden. Du kannst suchen, nach Art, Herkunft und Schreibweise filtern und einen eigenen Satz in jeder Größe ausprobieren.
- **Nur laden, was gefällt:** 60 Familien sind dabei. Über 1.800 freie von Google Fonts lassen sich mit „Laden“ einzeln holen, immer geprüft und mit ihrer Lizenz.
- **Deine eigene Sammlung:** Mit „Eigene Ordner“ zeigst du dem Programm deine Schriftordner. Sie werden nur gelesen, darin wird nichts geändert oder kopiert.
- **Keine leeren Kästchen:** Was eine Schrift nicht schreiben kann, etwa Arabisch, Hindi oder Japanisch, übernimmt eine passende andere. Für 19 Schreibweisen sind kleine Noto-Schriften dabei, falls dein System keine hat.

## 🎲 Der Schriften-Würfel: alle paar Minuten, Stunden, Tage, Wochen oder Monate eine andere Schrift (3.6.6)

- **Überraschung nach Plan:** Mit „Schrift zufällig wechseln“ unter „Schriften“ würfelt das Fenster eine neue Schrift, alle 20 Minuten, alle 3 Tage oder einmal im Monat, wie du magst. Ab Werk ist das aus.
- **Deine Regeln:** Du bestimmst, welche Schriften mitmachen (mitgelieferte, Favoriten, die auf diesem PC oder alle), welche Arten, und ob alles wechselt, nur die Überschriften oder jeder Bereich für sich. Keine kommt zweimal, bevor alle dran waren.
- **Immer ein Weg zurück:** „Meine Schrift zurück“ im Hinweis, im Tray-Menü oder Strg+Umschalt+F holt deine Schrift sofort wieder. Diese Knöpfe stehen immer in der üblichen Schrift da, selbst wenn der Würfel Hieroglyphen erwischt.
- **Stört nicht:** Es machen nur Schriften mit, die deine Sprache schreiben können, aus dem Internet wird nichts geladen, und ein Wechsel wartet, solange du tippst, scrollst oder eine Frage beantwortest. Das Idlen merkt davon nichts.
- **Schriften mit eigenem Text testen:** Unter „Schriften“ kann dein Testtext in jeder Zeile der Liste stehen („Auch in der Liste“), dazu gibt es fertige Proben für Buchstaben und Verwechsler wie 0 und O. Die besten bekommen einen Stern.
- **Eigene Reiter:** Ganz am Ende der Einstellungen stehen jetzt „Schriften“ und darunter „Sprachen“. Sprachen holst und entfernst du direkt dort, ohne Extrafenster, und Dialekte bekommen eine eigene Liste.
