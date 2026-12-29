# Spielzeit ⏱

## Spielzeit aus Bausteinen, auf ihrer eigenen Seite (3.1.7)

Ein Plan besteht aus Blöcken, die nacheinander laufen. Jeder Block sagt, welche Spiele, wie lange und in welcher Reihenfolge.

- **Welche Spiele?** Alle Spiele / Gekaufte Spiele / Gratis-Spiele
- **Wie lange?** Fest: bis jedes Spiel … Stunden hat / Zufällig: jedes Spiel eigene Stunden von … bis … / Jedes Spiel … Stunden, egal was es schon hat / Bis der Preis pro Stunde klein genug ist / Preis pro Stunde, Spiele ohne Preis fest / So lange, wie man zum Durchspielen braucht / Nur kurz anspielen, damit keins „nie gespielt“ bleibt / Bis ich stoppe
- **Und danach?** Nächster Block erst, wenn alle fertig sind / Nächster Block nutzt freie Plätze sofort

- **Blöcke statt einer langen Einstellungsliste:** Was läuft, wie lange und in welcher Reihenfolge, stellst du jetzt direkt auf der Spielzeit-Seite ein. Ein Plan besteht aus Blöcken, die nacheinander laufen, zum Beispiel: erst gekaufte Spiele auf 36 bis 384 Stunden, dann alle Gratis-Spiele bis 10 Stunden. Du kannst mehrere Pläne behalten und zwischen ihnen wechseln.
- **Zufällige Stunden, die echt aussehen:** Jedes Spiel bekommt sein eigenes Ziel zwischen zwei Zahlen, die du wählst, von 1 Minute bis 1 Million Stunden. Gewürfelt wird von einem kleinen neuronalen Netz, das echte Spielzeiten gelernt hat: Die meisten Spiele bleiben nahe am unteren Ende, wenige werden Lieblingsspiele. Es kennt auch die übliche Spielzeit von 4.623 Spielen. Alles steckt im Programm, im Internet wird nichts gefragt.
- **Neue Reihenfolge:** meister Fortschritt zuerst, gerechnet in Prozent vom Ziel.
- **Deine Einstellungen ziehen von selbst um:** Der erste Start macht daraus einen Plan, der dasselbe tut wie vorher. Die alte Datei bleibt als `config.before-plans.json` daneben liegen. Jedes Steam-Konto würfelt für sich.
- **Android und iPhone:** Dieselben Blöcke öffnest du dort auf der Spielzeit-Seite der App.

## Einzelne Spiele in allen Listen ausblenden (3.2.2)

- **Aus den Augen:** Klick ein Spiel mit rechts an und wähle „Spiel ausblenden“. Es verschwindet aus den Listen, und ein paar Sekunden lang holt es ein Klick zurück. Eine Zeile unter der Liste sagt, wie viele Spiele ausgeblendet sind, und öffnet eine Seite, auf der du viele auf einmal aus- oder einblendest.
- **Es läuft weiter:** Ein ausgeblendetes Spiel wird weiter geidlet und zählt weiter in den Summen. Das ist der Unterschied zur Ausschlussliste: Die hält ein Spiel an, zeigt es aber weiter.
- **Du entscheidest:** nur an manchen Stellen ausblenden (Spielzeit und Erfolge; Statistik, Berichte und Werkzeuge; Spielstände, Screenshots und Workshop; Handy, Sprache und KI), ein ausgeblendetes Spiel anzeigen, solange es läuft, ausgeblendete Spiele ganz in Ruhe lassen oder aus den Summen nehmen. Jedes Steam-Konto hat seine eigenen ausgeblendeten Spiele.
- **Android und iPhone:** Tipp ein Spiel an, dann „Spiel ausblenden“. Die Seite *Listen* zeigt, wie viele ausgeblendet sind, und holt eins oder alle zurück.

## So funktioniert es

Für jedes Spiel startet das Programm einen kleinen unsichtbaren Helfer-Prozess. Der Helfer sagt Steam über Steams eigene Bibliothek „Ich bin Spiel 12345“ – Steam zeigt das Spiel als *läuft* an und zählt Spielzeit. Das echte Spiel wird nie gestartet, nichts wird heruntergeladen, das Spiel muss nicht einmal installiert sein.

Wie eine Jacke auf dem Stuhl im Café: Der Platz gilt als besetzt, obwohl niemand isst.

## Welche Spiele laufen?

Die Warteschlange enthält deine ganze Bibliothek – gekaufte Spiele, Gratis-Lizenzen, installierte Apps/Tools und von Hand ergänzte AppIDs – **abzüglich**:

- Spiele, die die **Ziel-Spielzeit** schon erreicht haben,
- Spiele auf der **Ausschlussliste** (standardmäßig Anti-Cheat/Multiplayer),
- Spiele, die noch **erstattet** werden könnten (Rückerstattungs-Schutz, siehe unten),
- Spiele, die du per Rechtsklick übersprungen hast.

- **Reiter über der Spielzeit-Liste:** *Alle*, *Offen*, *Fertig* und *Übersprungen*, jeweils mit der Zahl der Spiele, genau wie bei Achievements und Free Packages.
- **Immer live:** Ein Spiel, das sein Ziel erreicht, wandert von selbst von *Offen* nach *Fertig*. Die gewählte Reihenfolge bleibt, und Spielzeit und Achievements merken sich jeweils ihren eigenen Reiter.

## Ziel und Grenzen

| Einstellung | Bedeutung |
|---|---|
| Ziel-Spielzeit (`skip_above_hours`) | jedes Spiel läuft, bis es so viele Stunden hat (plus ~6 Minuten Puffer), dann stoppt es. `0` = kein Ziel |
| Stunden pro Spiel (`hours_per_game`) | Obergrenze für einen Lauf, `0` = keine |
| Gleichzeitig (`max_parallel`) | 1–32, Standard 30 |
| Reihenfolge (`playtime_order`) | wenigste Reststunden zuerst (Standard), meiste, Name A–Z / Z–A, zufällig |
| Ziel-Art (`target_mode`) | `hours` = ein festes Ziel, `price` = pro Spiel, bis der **Preis pro Stunde** ein Ziel erreicht (seit 0.8.3) |

**Preis pro Stunde (0.8.3):** Ein Spiel für 0,49 € läuft, bis 0,49 € ÷ Stunden auf 0,00 € gerundet ist → 98 h. Eine Obergrenze (`price_max_hours`) verhindert, dass teure Spiele Tausende Stunden brauchen. Preisquellen: normaler Steam-Preis, aktueller Preis, niedrigster Preis aller Zeiten (IsThereAnyDeal, eigener kostenloser Key) oder deine eigenen Preise (Rechtsklick › *Eigenen Preis festlegen* oder CSV-Import).

**Kombiniert (1.0.8):** `target_mode` = `combo` idlet Spiele mit Preis bis zum Preis-pro-Stunde-Ziel und alles ohne Preis (Gratisspiele, Apps, Tools) bis zur festen Ziel-Spielzeit. Bei Ziel-Spielzeit 0 laufen nur Spiele mit Preis.

**So lange idlen, wie man zum Durchspielen braucht (1.6.4, `target_mode` = `beat`):** Jedes Spiel läuft, bis es die Zeit hat, die man zum Durchspielen braucht: Story, Story mit Extras oder 100 %. Prozentwert, Zusatzstunden sowie Unter- und Obergrenze passen sie an. Von IGDB, der Spieledatenbank von Twitch, mit deinem eigenen kostenlosen Schlüssel, oder von dir: Rechtsklick auf ein Spiel oder CSV-Import. Eigene Zeiten gewinnen immer. HowLongToBeat lässt Programme seine Zeiten nicht auslesen, deshalb öffnet das Rechtsklick-Menü nur dessen Suche im Browser.

**Live umstellen (1.0.8):** Alle vier Ziel-Arten (feste Spielzeit, endlos mit beiden Werten 0, Preis pro Stunde, kombiniert) lassen sich umstellen, während Playtime läuft; das Programm fragt vorher nach und startet nur die laufenden Spiele neu, deren Restzeit sich ändert.

## Geteilte Plätze (Spielzeit + Achievements) (1.6.6)

Spielzeit belegt alle Plätze. Warten Spiele mit neuen Achievements, pausieren so viele Spielzeit-Spiele wie nötig, die Achievements werden freigeschaltet und der Platz geht zurück. Dafür müssen beide Modi laufen.

- **Standardmäßig aus, alles einstellbar:** Zahl der Plätze, welches Spiel Platz macht (Standard: das am weitesten vom Ziel entfernte), ab wie vielen wartenden Spielen, Schutz für fast fertige Spiele, wie schnell der Platz zurückgeht und eine eigene Grenze für langsame Freischaltungen. Mehrere Achievement-Spiele gleichzeitig leihen sich entsprechend viele Plätze. Pausierte Spiele laufen zuerst weiter (`slot_share*` in `config.json`).
- Läuft das wartende Spiel selbst gerade, nutzt es seinen eigenen Platz.
- Alle 32 Plätze sind belegt: Ein Spiel, das du selbst startest, zählt dann keine Spielzeit. Zahl senken oder die Pause beim Selberspielen einschalten.

### Das richtige Spiel macht Platz für Achievements (2.2.7)

- **Ein fast fertiges Spiel wartet nicht mehr:** Solange Spielzeit Plätze an Achievements verleiht, pausiert jetzt immer das Spiel, das am weitesten vom Ziel entfernt ist. Nach einem Neustart, zum Beispiel für ein Update, konnte ein Spiel mit wenigen Minuten Rest warten, während eins mit vielen Stunden Rest weiterlief. Jetzt tauschen die beiden, und das pausierte Spiel läuft als erstes weiter, sobald ein Platz frei ist. Von Hand gestartete Spiele behalten ihren Platz.
- **Der Standard für alle:** *Am weitesten vom Ziel entfernt* ist der Standard für das Spiel, das Platz macht, auch bei neuen Installationen. Hast du in den Einstellungen ein anderes Spiel oder eine andere Reihenfolge gewählt, bleibt das so, und es wird nichts getauscht.

## Playlists und nur bezahlte Spiele (2.0.8)

In eine Playlist passen bis zu 32 Lieblingsspiele. Ein Knopf startet sie, und sie laufen, bis du sie stoppst. Mehr als 32 Spiele gleichzeitig zählt Steam nicht.

- **Playlists:** Pack bis zu 32 Lieblingsspiele in eine Liste mit eigenem Namen, drück einen Knopf, und sie laufen, bis du sie stoppst. So viele Listen, wie du willst; ein Rechtsklick auf ein Spiel legt es in eine hinein.
- **Nur bezahlte Spiele:** Die Spielzeit nimmt dann nur Spiele, die einen Preis haben, bei Steam oder von dir eingetragen. Gratis-Spiele, Titel ohne Preis und aus der Familie geliehene Spiele bleiben draußen.
- **Du entscheidest:** Statt zu laufen, bis du stoppst, kann eine Liste auch bis zu einer Stundenzahl je Spiel gehen. Reihenfolge, Spiele gleichzeitig und Ausschlussliste sind je Liste einstellbar. Umschalten geht auch, während Spiele laufen.
- **Was läuft:** *Ganze Bibliothek* / *Nur bezahlte Spiele* / *Playlists* → *Playlists bearbeiten …* → *Das jetzt starten*
- **Wie lange:**
  - bis du stoppst
  - bis jedes Spiel X h hat
  - X h je Spiel, dann Schluss
  - Ziel aus den Einstellungen
- **Auch Spiele von der Ausschlussliste laufen lassen:** Vorsicht: Auf dieser Liste stehen Online-Spiele mit Cheat-Schutz, zum Beispiel Counter-Strike 2. Sie bleiben draußen, solange du es nicht anders willst.

## Gratis- und Kaufspiele nacheinander idlen, und du wählst die erste Liste (3.0.3)

- **Zwei Tabellen übereinander:** Unter „Was läuft“ gibt es jetzt „Erst kostenlose, dann bezahlte Spiele“ und „Erst bezahlte, dann kostenlose Spiele“. Jede Sorte hat ihre eigene Tabelle, gemischt wird nie. Die untere startet erst, wenn die obere durch ist. Die gewählte Reihenfolge, zum Beispiel am nächsten am Ziel zuerst, gilt in jeder Tabelle.
- **Nur eine Sorte:** „Nur kostenlose Spiele“ ist neu, neben „Nur bezahlte Spiele“.
- **Jedes Spiel kurz anspielen:** Kein Spiel bleibt „nie gespielt“. Jedes läuft, bis es 5 Minuten hat, dann ist das nächste dran. Die Minuten stellst du selbst ein (1 bis 600) unter Einstellungen → Spielzeit, und es geht auch nur für kostenlose oder bezahlte Spiele oder eine Sorte nach der anderen.
- **Gleich die richtige Liste:** Einstellungen → Allgemein → „Welche Liste zuerst“ legt fest, welcher Reiter beim Wechsel zu Spielzeit, Achievements oder Gratis-Paketen ausgewählt ist. Ab Werk ist es „Alle“, mit „Offen“ entfällt das ewige Umschalten. Jede Ansicht darf abweichen, und die Handy-App macht mit.
- **Eigene Regeln:** Du bestimmst, wohin Spiele ohne Preis und aus der Familie geliehene Spiele gehören und ob die untere Tabelle Plätze nutzen darf, die die obere frei lässt. Die Linie zwischen den Tabellen lässt sich ziehen.

## Was spiele ich heute? (2.8.0)

Der Würfel sucht etwas aus deiner eigenen Bibliothek aus, damit du auch mal spielst statt nur zu idlen. Was fallen darf, bestimmst du.

- **Der Würfel entscheidet:** Der neue Knopf auf der Spielzeit-Seite zieht zufällig ein bis sechs Spiele und zeigt Bild, eigene Stunden, Durchspielzeit und Bewertungen. Von dort aus spielst oder installierst du, öffnest die Shop-Seite, idlest das Spiel oder legst es auf eine Playlist. „Nie wieder“ hält ein Spiel dauerhaft draußen.
- **Nur echtes Spielen zählt:** Die Zeit, die dieses Programm geidlet hat, wird abgezogen. Ein Spiel mit 100 geidleten Stunden, das du nie gesehen hast, gilt also weiter als „nie richtig gespielt“.
- **Du zinkst den Würfel:** neue, angefangene oder vergessene Spiele, allein oder zusammen, Genre, Durchspielzeit, Bewertungen, installiert oder nicht. Unter „Erweitert“ stehen dazu, was öfter fällt, wie lange ein Vorschlag nicht wiederkommt, und eigene Bedingungen wie bei den Sammlungs-Regeln.
- **Gut zu wissen:** Durchspielzeiten brauchen deinen eigenen kostenlosen IGDB-Schlüssel. Spiele, zu denen Angaben fehlen, machen nur auf Wunsch mit. Abziehen lassen sich nur Idle-Läufe, die dieses Programm aufgezeichnet hat, nicht die anderer Werkzeuge.

## Selbstzerstörungsmodus (2.6.6)

- **Die ganze Bibliothek auf einmal, und zwar in echt:** *Spielzeit → Was läuft → Selbstzerstörungsmodus* oder der rote Knopf auf der ersten Seite der Handy-App. Eine feuerrote Warnung zeigt, wie viele Spiele das bei dir sind, und „Starten“ bleibt mindestens 120 Sekunden gesperrt, am PC und am Handy. Die Zeit misst der PC selbst.
- **Ein Protokoll, das den Absturz überlebt:** Jede Zeile landet sofort auf der Festplatte: jedes gestartete Spiel, dazu jede Sekunde Arbeitsspeicher, Prozessor und Handles. Nach einem Absturz zeigt die App, wie lange dein PC durchgehalten hat, wie viele Spiele liefen und welches das letzte war.
- **Das Sicherheitsnetz:** Vor dem Start kopiert die App Einstellungen, Listen und Datenbanken. „Alles stoppen“ geht immer, auch vom Handy. Nach einem Absturz, Neustart oder Update startet der Modus nie von selbst und macht auch nicht weiter. Achievements schaltet er keine frei.
- Das ist kein Simulator. Deine Spielzeit wird womöglich gespeichert, aber der PC kann einfrieren oder mit einem Bluescreen abstürzen. Speichere alles und schließe alle anderen Programme, BEVOR du startest. Bekannt ist, dass Steam 32 Spiele gleichzeitig zählt. Ob es mehr zählt, ist nicht bewiesen. Ausgeschlossene, geliehene und noch erstattbare Spiele bleiben draußen.

### Selbstzerstörungsmodus: installierte Spiele in echt, und kein Handy darf ihn starten (3.0.2)

- **Jetzt auch in echt:** Unter „Art der Selbstzerstörung“ wählst du, was startet: „Die ganze Bibliothek im Idle“ (wie bisher), „Alle installierten Spiele in echt“ oder „Beides: Installierte in echt, der Rest im Idle“. Echte Spiele öffnen sich mit Fenster, Grafik und Ton. Beim Stoppen werden sie geschlossen, notfalls mit Gewalt: Nicht gespeicherter Fortschritt ist weg.
- **Kein Handy darf ihn starten, auch kein Admin-Handy:** So ist es ab Werk. Statt der roten Warnung zeigt das Handy eine grüne Seite: „Puh, Glück gehabt! Du kannst diesen Modus nicht aus der Ferne starten. Dein PC lebt weiter.“ Erlauben kann es nur der PC, mit „Handys dürfen diesen Modus starten“. Stoppen geht immer.
- **Wenn du es erlaubst, warnen beide:** Die rote Warnung am Handy bleibt, wie sie war. Auch der PC zeigt sie, mit dem Namen des Handys, dem Timer und dem Knopf „Entschärfen“.
- „In echt“ heißt: Steam startet das Spiel, als hättest du auf Spielen geklickt. Programme, Werkzeuge und Spiele, die noch ein Update brauchen, bleiben draußen, ebenso alles, was die Schutzregeln aussperren. Spiele, die über einen anderen Launcher laufen, musst du eventuell selbst schließen.

## Du startest selbst ein 33. Spiel (1.9.9)

- **Du startest selbst ein 33. Spiel:** Steam zählt höchstens 32 Spiele gleichzeitig. Belegt das Idlen alle und du startest noch eins, sagen dir das jetzt eine Windows-Benachrichtigung, die Handy-App und das Protokoll, denn dein eigenes Spiel bekommt dann womöglich keine Spielzeit.
- **Platz machen (optional):** Auf Wunsch macht das Idle-Spiel Platz, das am weitesten von seinem Ziel entfernt ist. Es behält seine Stunden und läuft weiter, sobald du dein Spiel schließt. Welches Spiel geht, ab wie vielen Spielen, wie schnell und wie oft du Bescheid bekommst: alles einstellbar.
- Steam zählt höchstens 32 Spiele gleichzeitig, dein eigenes Spiel bekommt dann womöglich keine Spielzeit. Bei Vollbildspielen kann Windows Meldungen zurückhalten, du findest sie dann im Benachrichtigungscenter.
- „Pausieren, während ich selbst spiele“ ist an: Dann pausieren ohnehin alle Idle-Spiele.

### Es bleibt bei 32 Spielen, wenn du selbst eins startest (2.1.7)

- **Platz ganz von selbst:** Startest du ein Spiel, während alle 32 Plätze belegt sind, macht das am weitesten vom Ziel entfernte Idle-Spiel jetzt von selbst Platz, meist nach wenigen Sekunden. Dein Spiel und die Idle-Spiele sind zusammen wieder 32, und die Liste zeigt es. Schließt du dein Spiel, läuft das Idle-Spiel mit seinen Stunden weiter. Ist „Pausieren, während ich selbst spiele“ an, pausieren wie bisher alle Idle-Spiele.
- **Deine Einstellung zieht mit um:** Bisher hat das Programm nur Bescheid gesagt, außer du hattest es umgestellt. Beim ersten Start wird jede Installation einmal auf Platz machen umgestellt. Willst du nur die Meldung, wähle in den Einstellungen *Nur melden*; diese Wahl bleibt dann.
- **Keine 33 nach einem Update:** Nach dem Neustart für ein Update vergab Spielzeit den Platz eines noch laufenden Achievement-Spiels an ein anderes Spiel, eine Zeit lang liefen 33. Spiele, die ein Update überdauern, behalten jetzt ihren Platz.

## Spiele aus der Steam-Familie (1.6.9)

- **Sehen, wem ein Spiel gehört:** Spiele, die deine Steam-Familie dir leiht, stehen jetzt mit ihrem Besitzer in der Bibliothek. Eine Tabelle zeigt, wer wie viel besitzt, teilt und leiht und welche deiner Spiele die Familie warum nicht spielen kann.
- **Geliehene Spiele idlen ist ab Werk aus:** Ein laufendes geliehenes Spiel belegt ein Exemplar der Familie. Eingeschaltet lässt das Programm Spiele in Ruhe, die andere in den letzten 14 Tagen gespielt haben, außer es ist ein Exemplar frei. Tage, Exemplare, Spiele gleichzeitig und ausgenommene Mitglieder sind einstellbar, Achievements haben einen eigenen Schalter (`family_*` in `config.json`).
- **Geändertes Verhalten:** Installierte geliehene Spiele liefen bisher unbemerkt mit. Jetzt warten sie, bis du es erlaubst. Ein einzelnes Spiel von Hand starten geht immer.
- **Nur lesen:** Das Programm lädt niemanden ein, entfernt niemanden und genehmigt nichts. Es braucht den Steam-Login, und Steam verrät nicht, wer gerade spielt. Bisher nur mit nachgestellten Antworten getestet, nicht mit einer echten Familie.
- Achievements und Spielzeit zählen für dein Konto, nicht für den Besitzer. Lass Mehrspieler-Spiele mit Anti-Cheat in Ruhe: Eine Cheat-Sperre trifft auch den Besitzer.
- Es zählen die Exemplare: Besitzt die Familie mehr davon, als andere zuletzt gespielt haben, ist eines frei und das Spiel darf laufen.

## Während es läuft

- Die Liste zeigt jedes Spiel mit *Stunden jetzt / Ziel*, Restzeit und Status (läuft, wartet, fertig).
- **Auto-Aktualisierung** (standardmäßig alle 3 Minuten) lädt die Bibliothek neu, neu geholte Spiele kommen automatisch dazu.
- **Bereitschaft:** Wenn alles fertig ist, wartet der Lauf auf neue Spiele, statt zu enden (`watch_for_new_games`).
- **Pause beim Selberspielen** (0.7.2): Startest du selbst ein echtes Spiel, pausiert das Idlen und läuft danach weiter.
- **Spielen auf einem anderen Gerät** (1.5.2): Das Idlen pausiert, wenn ein Spiel auf deinem Steam Deck, Laptop oder Zweit-PC läuft, und geht zwei Minuten nach dem Schließen weiter. Spiele, die dieses Programm selbst idlet, zählen nie, obwohl Steam sie auch als „spielt gerade“ anzeigt.
- **Rechtsklick** auf ein Spiel: nur dieses starten, überspringen, Store-Seite öffnen, AppID kopieren, eigenen Preis festlegen.

## Stolperdraht: Spielzeit überwachen (1.9.4)

- **Merkt es selbst:** Alle 10 Minuten fragt die App Steam nach dessen eigenen Stunden. Sie meldet sich, wenn trotz laufender Spiele zwei Stunden lang nichts dazukommt, wenn einzelne Spiele leer ausgehen oder wenn App und Steam mehr als 3 Stunden auseinanderliegen. Die Meldung kommt ins Protokoll, auf den PC und aufs Handy, danach folgt die Entwarnung.
- **Kaum Fehlalarme:** Steam meldet oft verspätet. Deshalb zählt nur echte Laufzeit, eine Meldung braucht mehrere auffällige Prüfungen in Folge, nach einer Pause, einem schlafenden PC oder ausbleibenden Antworten von Steam beginnt das Warten neu, und die App lernt, wie spät Steam sonst dran ist.
- **Deine Wahl:** Alle Grenzen stehen in den Einstellungen unter „Stolperdraht“. Nötig ist der Steam-Web-API-Schlüssel; geliehene Familienspiele lassen sich nicht prüfen.

### Stolperdraht: wie viel fehlt, warum, und was hilft (2.8.6)

- **Schluss mit „irgendwas stimmt nicht“:** Der Stolperdraht nennt jedes betroffene Spiel, mit den Stunden in der App, den Stunden bei Steam, dem Versatz dazwischen und dem Zeitpunkt, seit dem Steam nicht mehr zählt. Darunter steht die wahrscheinliche Ursache, zum Beispiel ein Internet-Ausfall mit Uhrzeit, am PC und am Handy.
- **Reparieren mit einem Tipp:** „Spiel neu starten“ beendet das Spiel, startet es neu und holt die fehlende Zeit nach. Mit „Von selbst reparieren“ macht die App das allein, höchstens zweimal je Spiel; danach sagt sie, was sonst noch hilft. Beides lässt sich abschalten, und die Seite zeigt, was repariert wurde und ob Steam wieder zählt.
- **Früher Alarm:** Ein Update der App lässt das Warten nicht mehr von vorn beginnen. Bei einem schon beendeten Spiel reichen 30 fehlende Minuten für eine Meldung statt drei Stunden. Beide Grenzen stehen in den Einstellungen.

## Internet-Ausfall: weiterlaufen, danach vergleichen (2.5.1)

- **Bleibt ruhig:** Fällt das Internet aus, erkennt die App das, statt zu meckern. Spiele und Achievements laufen weiter, nur Free Packages wartet. Einmal pro Minute (einstellbar, 1–60) schaut sie nach, ob das Internet wieder da ist.
- **Checkliste danach:** Ist der PC wieder online, vergleicht die App mit Steam, ob Spielzeit und Achievements angekommen sind, und holt nach, was fehlt. Sie misst, statt zu versprechen: Valve dokumentiert, dass Achievements nachgereicht werden, sagt zur Spielzeit aber nichts.
- **Info-Tafel auf dem Handy:** Beim nächsten Öffnen der Handy-App liegt einmal eine Tafel darüber: wie lange der PC weg war, was weiterlief und was angekommen ist. Eine Meldung sagt dir, wenn der PC zurück ist und wie der Vergleich ausging.
- **Fehlalarm weg:** Während eines Ausfalls hielt die App ihre eigene Testverbindung für ein Spiel, das du gestartet hast („Spacewar“), und startete jede Minute ein anderes Spiel neu.

### Internet-Ausfälle abhaken, später nachsehen und alle IP-Adressen sehen (2.8.5)

- **Abgehakt heißt weg:** Die Meldung über einen Ausfall hat einen Knopf „Als gelesen markieren“. Danach verschwindet sie aus der Übersicht, am PC und auf jedem Handy. Vorher blieb sie einen ganzen Tag stehen.
- **Verlauf der Ausfälle:** Der PC schreibt auf, wann das Internet weg war, wie lange und ob danach bei Steam alles angekommen ist. PC und Handy zeigen das unter „Internet und IP-Adressen“, mit Anzahl, Gesamtdauer und dem längsten Ausfall. Wie lange er aufbewahrt wird, ob kurze Ausfälle zählen und ob überhaupt etwas gespeichert wird, bestimmst du (*Einstellungen → Cache*).
- **Welches Gerät hat welche IP:** Dieselbe Seite nennt die Adressen des PCs und deiner Handys: Heimnetz, Mobilfunk, VPN und die Adresse, die das Internet sieht, mit Land. Antippen kopiert. Die Adresse im Internet kommt von Cloudflare; das lässt sich abschalten.

## Schutz

- **Rückerstattungs-Schutz** (0.6.3): Spiele, die vor weniger als 14 Tagen gekauft **und** weniger als 2 Stunden gespielt wurden, bleiben unangetastet – Idlen kostet dich nie dein Rückgaberecht.
- **Ausschlussliste:** Anti-Cheat-Spiele werden nie gestartet.
- Steam erlaubt 32 Spiele gleichzeitig pro Konto; das Programm geht nie darüber.

## PC-Schlaf (2.7.9)

Der PC schläft nicht von allein ein, solange etwas läuft. Ist alles fertig, geht er auf Wunsch schlafen.

- **Kein Einnicken mehr:** Solange Spielzeit, Achievements, Free Packages oder Sammelkarten laufen, schläft der PC nicht von allein ein. Der Bildschirm darf trotzdem ausgehen, und sobald die Arbeit endet, darf der PC wie gewohnt schlafen. Im Akkubetrieb ist das aus.
- **Ein Verkauf zählt auch (3.2.8):** Solange dein Inventar auf dem Markt eingestellt wird, schläft der PC ebenfalls nicht ein und schaltet sich nicht aus.
- **Und danach auf Wunsch Licht aus:** Ist alles fertig, kann der PC Energie sparen, in den Ruhezustand gehen oder herunterfahren. Standardmäßig aus (*Einstellungen → PC-Schlaf*), und nach einem Mal schaltet es sich selbst wieder ab, außer du willst es jedes Mal.
- **Nichts geht verloren:** Erst darf 10 Minuten lang niemand Maus und Tastatur anfassen, dann zählt ein Fenster vor allen anderen 2 Minuten herunter: abbrechen, später oder jetzt. Kein Programm wird erzwungen geschlossen; ist etwas ungespeichert, fragt Windows nach und der PC bleibt an.
- **Rücksichtsvoll:** Es wartet, solange du spielst, solange ein anderes Programm den PC wach hält (Film, Download) und auf Wunsch auf bestimmte Uhrzeiten. Was du selbst gestoppt hast, zählt nicht als fertig. „Alles stoppen“ am Handy bricht es ebenfalls ab.
- **Gut zu wissen:** Deckel zu oder selbst auf Energie sparen klicken geht immer. Unter Linux klappt das Herunterfahren nur mit GNOME und KDE, weil andere Oberflächen offene Programme vorher nicht fragen; macOS kennt keinen Ruhezustand.

## Für Freunde unsichtbar (3.2.9)

- Während Spiele idlen, zeigt Steam dich deinen Freunden als offline an. Danach kommt dein alter Status zurück. An deinem Profil ändert das nichts: Stunden und zuletzt gespielte Spiele bleiben dort sichtbar, so wie deine Privatsphäre-Einstellungen es erlauben.
- **Verborgen, bevor das erste Spiel startet:** Erst wechselt dein Status, dann kommen die Spiele. Nach dem letzten Spiel kommt dein alter Status zurück, auch wenn das Programm zwischendurch abgestürzt ist oder beendet wurde.
- **Aus, bis du es einschaltest:** *Einstellungen → Für Freunde unsichtbar*. Du wählst unsichtbar oder offline, den Status danach, für welche Modi und zwischen welchen Uhrzeiten. Änderst du deinen Status selbst, bleibt er so.
- „Wie vorher“ klappt nur, wenn Steam dem Programm deinen Status verrät. Tut es das nicht, wird nichts verborgen und das Protokoll sagt es dir. Ein fester Status geht immer.
- **Auch auf Android und iPhone:** Die Seiten für Spielzeit und Achievements zeigen, ob du verborgen bist, und „Jetzt zeigen“ oder „Wieder verbergen“ ändert es für diesen Lauf. Alle Einstellungen gibt es auch am Handy.
- Sonst wartet das erste Spiel höchstens 12 Sekunden und startet auch dann, wenn Steam nicht mitspielt. (*Spiele erst starten, wenn ich verborgen bin*)

## Bezahlte Preise (3.3.0)

- Liest deine eigene Kaufhistorie bei Steam, damit der Preis pro Stunde mit dem rechnet, was du wirklich bezahlt hast. Dafür braucht es den Web-Login (sessionid und steamLoginSecure). Das Programm liest nur: Es kauft nichts, gibt nichts zurück, und die Liste bleibt auf diesem PC.
- **Der Preis pro Stunde rechnet endlich mit deinem Geld:** Wähle „Was ich wirklich bezahlt habe (Kaufhistorie)“ als Preisquelle, dann nehmen Ziel und Statistik das, was du im Sale bezahlt hast, statt des vollen Preises. Erkennt das Programm einen Namen nicht, sagst du ihm einmal, welches Spiel es ist.
- Steam zeigt für einen Warenkorb nur die Summe. Das Programm teilt sie auf und markiert solche Preise als Schätzung (≈).
- **Rückgaben im Blick:** Steam nimmt ein Spiel innerhalb von 14 Tagen und mit weniger als 2 Stunden Spielzeit zurück. Die Liste zeigt den letzten Tag, und das Programm meldet sich, bevor er vorbei ist oder wenn so ein Spiel deutlich billiger wurde. Entscheiden und klicken tust du selbst bei Steam.
- **Auch auf Android und iPhone:** Die Seite „Bezahlte Preise“ in der Bibliothek zeigt Summen, Käufe und Fristen, mit Suche und Filtern. Nur Admin-Handys sehen sie, solange du am PC nichts anderes wählst, und das Handy speichert nichts.

## Was das Idlen an Strom kostet (3.0.9)

- **Ein schlichter Betrag statt Bauchgefühl:** Die Statistik-Seite am PC und die Seite *Spielzeit* am Handy zeigen, was das Idlen heute, in 7 Tagen, diesen Monat, dieses Jahr und insgesamt kostet. Schon erfasste Stunden zählen mit. Viele Spiele gleichzeitig sind trotzdem nur ein PC, sein Strom wird also nur einmal gezählt.
- **Eine Schätzung, und so steht es auch da:** Das Programm kann den Verbrauch nicht messen. Es beginnt mit typischen Werten (60 W, 0,373 € pro kWh) und sagt das dazu, bis du deine eigenen einträgst. Änderst du einen Wert, wird die Vergangenheit neu gerechnet.
- **Wenn der PC sowieso an ist:** Dann zählen nur die paar Watt, die das Idlen zusätzlich braucht, immer oder zu den Uhrzeiten und Tagen, die du auswählst. Ein zweiter Preis für Nachtstrom geht auch, dazu 30 Währungen.

## Ein Knopf stoppt alles (1.9.7)

- **Alles stoppen:** beendet mit einem Klick alle laufenden Arbeiten: Spiele, Achievements, Free Packages, Sammelkarten, Suchläufe und Downloads. Das Programm bleibt offen, und automatische Starts ruhen, bis du selbst etwas startest.
- **Alles stoppen und beenden:** beendet alles sauber, speichert und schließt danach das Programm wirklich, samt allem im Hintergrund. Anders als das X verschwindet es nie bloß neben die Uhr.
- **Deine Wahl:** was gestoppt wird, ob vorher gefragt wird, wie lange automatische Starts ruhen und wie viel Zeit Spiele zum Schließen bekommen. Beide Knöpfe stehen auch im Menü des Symbols neben der Uhr.

## 🏆 Ranglisten-Jäger (1.9.5)

- **Gesamtspielzeit mit laufendem Countdown:** Die Statistikseite zählt offline die Stunden deiner ganzen Bibliothek zusammen und zeigt auf die Sekunde, wie lange es bis zum nächsten Ziel dauert: 10.000, 20.000, 50.000 … oder alle 2.000 Stunden eines, ganz wie du willst. Der Countdown läuft nur, solange Spiele laufen.
- **Dein echtes Tempo:** Das Programm misst, wie viele Stunden am Tag wirklich zusammenkommen, statt einfach mit 32 Spielen rund um die Uhr zu rechnen. Ist dein Spielzeit-Ziel schon vor dem nächsten Meilenstein erreicht, sagt es das. Dazu gibt es einen Rang-Titel, von „Frischling“ bis „Herr der Uhren“.
- **Dein Platz bei Steam Ladder (2.1.2):** Mit einem eigenen Steam-Ladder-Schlüssel siehst du auch deinen Rang in Welt, Region und Land und wen du als Nächstes wann überholst. Ohne Schlüssel funktioniert alles andere genauso. Der Schlüssel kommt aus deinem Konto auf steamladder.com, wird verschlüsselt gespeichert und geht sonst nirgendwohin. Von selbst fragt das Programm alle 10 Minuten (einstellbar, 3.0.0), öfter nur per Knopf, und neben den Zahlen steht ein Link zu steamladder.com.
- **Ranglisten-Jäger: jeder nächste Platz, auch weit unter den Top 100 (2.9.2):** Jeden Tag ein Fortschritt: Die App merkt sich bei jedem Blick deinen Platz bei Steam Ladder. Neben Land, Region und Welt steht, wie viele Plätze du seit dem Vortag gewonnen hast (oder seit einer Woche, einem Monat, dem allerersten Blick). Die nächsten Plätze: Eine Tabelle zeigt die Plätze direkt über dir, wie viele Stunden sie kosten und wann du ungefähr dort bist. Schritte, Zeilenzahl und Vergleich sind einstellbar, bis hin zu jedem einzelnen Platz. Nummern statt Namen: Steam Ladder nennt der App nur die besten 100 beim Namen. Die Stunden für die Plätze darunter sind anfangs geschätzt und richten sich nach etwa einem Tag nach deinem echten Aufstieg. Damit sich dein Platz wirklich bewegt, bittet die App Steam Ladder vor einem Blick, dein Profil neu einzulesen, höchstens alle 4 Stunden; das lässt sich abschalten.
- **Kleine Feier, wenn deine Gesamtspielzeit ein Ziel erreicht, am PC und am Handy (3.0.7):** 20.000 Stunden gibt es nur einmal: Erreicht deine Gesamtspielzeit ein Ziel, sagen PC und Handy-App Bescheid. Jedes Ziel wird genau einmal gefeiert, auch nach einem Neustart. Lag es bis zu 7 Tage vor diesem Update, wird die Feier nachgeholt. Sie stört nicht: ein kleiner Hinweis mit dem Knopf „Bild zeigen“, mehr nicht. Er wartet, solange du selbst spielst, und nachts bis zum Morgen. Ein Bild zum Teilen: deine Stunden, die Tage am Stück, das Datum und die Zahl der Spiele, breit, quadratisch oder hochkant. Am PC speicherst oder kopierst du es, am Handy teilst du es. Bis dahin bleibt es auf deinem Gerät. Alle geschafften Ziele stehen unter Erreichte Ziele. Deine Ziele: 20.000 Stunden sind nur der Anfang. Unter Einstellungen → Ranglisten-Jäger → Feier bei einem Ziel trägst du beliebig viele ein, auch mit Namen, oder feierst die Etappen des Countdowns. Konfetti, Ruhezeit, Farben und der Inhalt des Bildes sind ebenfalls einstellbar.
- **Steam Ladder mit einem Tipp neu abfragen, am Handy und am PC (3.0.0):** Ein Knopf direkt bei den Zahlen: „Steam Ladder neu abfragen“ steht am Handy unter Gesamtstunden und im PC-Fenster unter deinen Plätzen. Das Handy reicht den Auftrag an den PC weiter, der Schlüssel bleibt dort. Land, Region und Welt auf einmal: Alle 10 Minuten lädt der PC alle drei. Bei den nächsten Plätzen schaltest du zwischen ihnen um, ohne neue Anfrage. Neue Stunden zu festen Uhrzeiten: Um 0, 4, 8, 12, 16 und 20 Uhr bittet die App Steam Ladder, dein Profil neu einzulesen. Lehnt es ab, versucht sie es jede Minute erneut. Das erste Mal wartet auf die nächste dieser Uhrzeiten. Beide Abstände sind einstellbar. Das Limit im Blick: Unten steht, wie viele der 1.000 Anfragen pro Stunde diese App verbraucht hat und ab wann Steam Ladder neue Stunden einlesen kann. Die App zählt ihre eigenen Anfragen, weil Steam Ladder nichts dazu sagt. Nach „zu viele Anfragen“ macht sie eine Stunde Pause.
- **Aufholrechner für die Spielzeit-Rangliste eines Spiels (3.0.8):** Wann überholst du wen: Trag die Stunden anderer Spieler ein, gern mehrere auf einmal. Die App zeigt, wie lange es dauert und an welchem Tag du vorn liegst: wenn der andere aufhört, wenn er so weitermacht und wenn er 24/7 läuft. Deine eigenen Stunden stehen schon da. Link statt Tippen: Füg den Link zu einem öffentlichen Steam-Profil ein, dann holt der PC die Stunden und das Tempo der letzten zwei Wochen direkt von Steam. Bei eingetippten Stunden rechnet die App das Tempo aus, sobald du sie einen Tag später noch einmal einträgst. Sie sagt auch „nie“: Ein Spiel zählt höchstens 24 Stunden am Tag, wer rund um die Uhr läuft, ist also nicht einzuholen. Die App warnt auch, wenn deine Ziel-Spielzeit das Spiel vorher stoppen würde. Wo du ihn findest: Rechtsklick auf ein Spiel in der Spielzeit-Liste → „In der Rangliste aufholen …“, oder der Knopf „Aufholrechner“ auf der Statistikseite. Das Handy zeigt das Ergebnis auf der Seite des Spiels. Die Ranglisten einzelner Spiele auf steamladder.com liest die App nicht aus, ein Link öffnet sie.
- **Ranglisten-Jäger: Plätze und Stunden in einer Liste, Zahlenkarten ganz oben (3.0.1):** Eine Liste statt zwei: Die nächsten Plätze und die Etappen in Stunden stehen in einer Liste, sortiert nach Stunden. Jede Zeile zeigt Platz und Stunden nebeneinander. Bei einer Etappe wie 20.000 h siehst du auch, auf welchen Platz sie dich bringt (≈ = geschätzt). Leichter bis nach rechts zu lesen: Jede zweite Zeile ist eingefärbt, und die Zeile unter der Maus hebt sich ab. Einstellungen → Ranglisten-Jäger → Liste der Plätze und Etappen abwechselnd einfärben bietet Zeilen, Spalten, beides oder nichts. Die Übersicht zuerst: Die Karten mit Titeln, Gesamtspielzeit, Kontowert und Achievements stehen jetzt über dem Ranglisten-Jäger. Das lässt sich abschalten (Zahlenkarten über dem Ranglisten-Jäger zeigen). Bessere Schätzung: Ein schneller oder langsamer Aufstieg verzerrt die Plätze kurz vor den Top 100 nicht mehr, und jede Zeile rechnet mit dem Tempo, das über der Liste steht.

### Nur bezahlte Spiele vergleichen, Stunden live auf dem iPhone (2.4.9)

- **Zwei Summen untereinander:** Der Ranglisten-Jäger zeigt jetzt eine Tabelle mit der ganzen Bibliothek und mit nur den bezahlten Spielen: Stunden, Spiele, was gerade läuft, Tempo und die nächste Etappe. Beide zählen jede Sekunde mit.
- **Ein Umschalter für alles:** Große Zahl, Countdown und die Tabelle der Etappen wechseln zwischen *Gesamt* und *Nur bezahlte Spiele*. Ob nicht mehr verkaufte Spiele als bezahlt zählen, entscheidest du.
- **(2.7.3) Neue Ansicht der Gesamtspielzeit: „Zählt für Steam“.** Sie lässt die Spiele weg, die Steam noch kennenlernt, am PC und in den Handy-Apps, mit eigenem Countdown und eigenen Etappen. Am Handy wechselt ein Tipp auf die Zeile.
- **(2.7.6) Gesamtspielzeit mit bis zu 20 Nachkommastellen:** Ab der vierten wird sie in Stunden, Minuten, Sekunden, Millisekunden usw. bis zur Attosekunde aufgeteilt. Sie zählt live, am PC und in den Handy-Apps.
- **Ehrlich beim Spaß:** Steam zählt nur Minuten, ab da zählt das Programm weiter. Seine Uhr endet bei Nanosekunden. Die drei Stufen darunter sind reine Show, und das steht auch in der Einstellung.
- **(2.8.4) Countdown ohne Kacheln:** Die Zeit bis zur nächsten Etappe steht jetzt so da wie die Gesamtspielzeit, als eine schlichte Zeile: 3 Tage · 21 h · 47 min · 49 s. Der ganze Bereich ist kompakter.
- **(2.8.4) Zwei Ziele auf einmal:** Neben der nächsten Etappe läuft ein zweiter Countdown zu einem fernen Ziel, 100.000 Stunden, wenn du nichts anderes einstellst (*Einstellungen → Ranglisten-Jäger → Zweites Ziel daneben, in Stunden*, 0 = aus). In einem schmalen Fenster stehen die beiden untereinander.
- **(2.8.4) Die Gesamtzeit in Tagen:** Unter der Gesamtspielzeit steht „= insgesamt 730,4 Tage“. Das ist dieselbe Zeit umgerechnet, nichts zum Dazuzählen. Auf Wunsch wird sie in Tage, Stunden, Minuten und Sekunden aufgeteilt oder abgeschaltet (*Gesamtspielzeit darunter in Tage umrechnen*).
- **iPhone-App:** Die Gesamtstunden haben zwei Nachkommastellen und zählen live, mit demselben Umschalter für bezahlte Spiele.

## Geschätzte Zeit (ETA)

Das Programm lernt, wie schnell es wirklich arbeitet und wann dein PC meist an ist. Die Fertig-Zeit ist ein echtes Datum. Fahr mit der Maus über die ETA-Kachel, um die Rechnung zu sehen.

**Gesamt-Restzeit (alle Modi)** (1.0.7): Der Streifen oben in der Übersicht fasst Free Packages, Achievements und Playtime zusammen. Sie laufen gleichzeitig, deshalb ist die Gesamtzeit der Moment, in dem der langsamste Modus – der *Engpass* – fertig ist, nicht die Summe. Geholte Spiele werden erst freigeschaltet und danach geidlet; Achievements und Playtime teilen sich Steams 32 Plätze. Läuft noch nichts, zeigt er eine Vorschau der angehakten Free-Packages-Schritte.
