# Änderungsprotokoll – Steam Idle Automation (Desktop-App)

> 🌍 [English](../../CHANGELOG-Python.md) · Deutsch

Fehlt hier eine Version, hat sich an diesem Programm darin nichts geändert.

## [4.1.4] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Neu – Demos bleiben draußen und haben einen eigenen Haken
- **Apps, Werkzeuge und Demos einzeln:** Überall, wo man sie bisher zusammen gewählt hat, hat jedes jetzt einen eigenen Haken. Demos sind ab Werk aus, und ein kleiner Hinweis erscheint, sobald etwas sie einschaltet.
- **Eine echte Prüfung:** Was eine Demo ist, sagen Steams eigene Daten, nicht der Name. Solange Demos aus sind, bekommt keine Spielzeit, egal wie sie gestartet würde. Titel, die Steam nicht einordnet, warten ebenfalls, und du siehst, wie viele es sind.
- **Free Packages:** Jedes Paket wird vor dem Hinzufügen darauf geprüft, ob es eine Demo ist.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Behoben – Das Programm friert nicht mehr ein
- **Kein Stillstand mehr:** Seit v4.0.0 konnten der lebendige Knoten und das Laden der Spielbilder ewig aufeinander warten, wie zwei Leute an der Tür: „Nach Ihnen.“ Das Fenster fror ein, der Prozessor lief auf fast 100 %, und die Handy-App hielt den PC für offline. Jetzt wartet keiner mehr auf den anderen.
- **Knoten deswegen ausgeschaltet?** Du kannst ihn wieder einschalten.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Neu – Fehlende Karten kaufen: angefangene Sets fertig machen und sehen, was das fürs Steam-Level bringt
- **Erst fertig machen, was angefangen ist:** Die Liste zeigt jetzt nur noch, was dem nächsten Abzeichen jedes Sets fehlt. Aus 22 Karten je Set wird so eine Handvoll. Die Rechnung bis zum gewählten Abzeichen-Level ist einen Tipp entfernt.
- **Sortieren, wie du willst:** wenigste fehlende Karten, günstigste, am meisten gespielt oder nach Name, jetzt auch am Handy.
- **Was es bringt:** Die Seite sagt, wie viele Abzeichen und ungefähr wie viel Geld das nächste Steam-Level braucht und wie viele XP alle offenen Sets zusammen geben. Vollständige Sets und Karten, die noch gratis kommen, stehen extra da.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Neu – Lebendiger Knoten auf der Übersicht
- **Ein Blick zeigt, was läuft:** Jedes laufende Spiel ist ein Lichtpunkt, der durch die Stahldrähte wandert, orange für Stunden und blau für Achievements. Ein grüner Punkt ist unterwegs, solange Gratis-Pakete hinzugefügt werden. Läuft etwas, wiegt sich der Knoten selbst im Raum. Läuft nichts, steht er als kalter Stahl still und braucht keine Rechenleistung.
- **Neues als Licht:** Jedes neue Achievement schickt einen blauen Lichtring einmal durch den ganzen Knoten, jedes neue Gratis-Paket einen grünen.
- **Deine Wahl:** In den Einstellungen unter „Design“ kann der Knoten sich bewegen, stillstehen oder ganz aus sein. In einem kleinen Fenster rückt er in die Kachel „Läuft gerade“, damit die Liste keine Zeile verliert.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Behoben – Fehlende Karten kaufen: Der PC liest die Preise aller Sets ein
- **Alle, nicht nur die ersten zehn:** Der PC liest jetzt nach und nach die Preise aller passenden Sets ein, egal ob das Handy offen ist. Er fragt langsam genug für Steam, deshalb dauert eine lange Liste ein paar Stunden. Nach einem Neustart macht er dort weiter, wo er aufgehört hat.
- **Ein alter Preis bleibt sichtbar, mit Datum:** Bisher verschwand er nach sechs Stunden und hieß wieder „Preis unbekannt“. Der Korb wird weiterhin nie nach alten Preisen gefüllt, vorher fragt der PC noch einmal bei Steam nach.
- **Du siehst, wie weit es ist:** PC und Handy zeigen zum Beispiel „120 von 507“ und sagen, warum ein Preis noch fehlt.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Behoben – Das Fenster bleibt erreichbar, wenn Monitore aus- und angehen
- **Zurück an seinen Platz:** Gehen Monitore aus oder an, wirft Windows das Fenster durch die Gegend. Etwa drei Sekunden, nachdem Ruhe eingekehrt ist, stellt das Programm es wieder dorthin, wo es war, auf denselben Monitor.
- **Die Titelleiste bleibt auf dem Bildschirm:** Manche Seiten machten das Fenster höher als den Monitor, und es wuchs nach oben, bis niemand mehr an die Titelleiste kam. Das kann jetzt keine Seite mehr.
- **F11 festgehalten zählt einmal:** Vorher wechselte es bis zu 31-mal pro Sekunde zwischen Vollbild und Fenster, und die Taskleiste flackerte mit. Die Disco ist geschlossen.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Neu – Zwölf Kleinigkeiten aus dem alten Fenster sind zurück
- **Erst fragen, dann löschen:** „Login-Profil löschen“ fragt jetzt nach. Und wer den Steam-Katalog löscht, erfährt vorher, dass das Neuladen etwa eine halbe Stunde dauert.
- **Es macht den Mund auf:** Lassen sich die Einstellungen nicht speichern, bleibt eine Meldung stehen, bis es klappt, und das Programm versucht es jede Minute neu. Im Protokoll steht jetzt, wann ein Durchgang in Standby geht und warum ein Start noch auf Preise oder Durchspielzeiten wartet.
- **Free Packages:** Schaltest du unter „Typen“ den Punkt „Steam-Store-Suche nutzen“ aus, wird nur deine eingefügte SteamDB-Liste abgearbeitet. Unter der Liste steht, welche Zeilen du gerade siehst.
- **Erklärungen und eine Taste:** Die Hinweise an den Start-Knöpfen, zu den Sicherungen, in der Store-Suche und über dem Tray-Symbol sind zurück. Die Entf-Taste nimmt ein Spiel aus einer Spielzeitliste, und das Protokoll notiert wieder mehr Änderungen.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Neu – Du stellst ein, wie viele zufällige Pakete nach einer Ablehnung geprüft werden
- **Zufällige Pakete nach einer Ablehnung prüfen:** Nach einer Ablehnung entscheiden 1, 2, 3, 5 oder 10 zufällige Pakete oder so viele, bis eins klappt. Ab Werk sind es 2. Du findest es unter Einstellungen › Free Packages.
- **Ein Schalter statt drei:** „Bis eins klappt“ probiert auch in der Pause weiter, mit immer größerem Abstand von 1 bis 10 Minuten und jedes Mal mit einem anderen Paket. Das ersetzt den alten Test im Cooldown, seinen Abstand und das Auto-Überspringen ab Fehlern.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Behoben – Ein abgelehntes Paket hält nicht mehr alle anderen Gratis-Pakete auf
- **Die Schlange bewegt sich wieder:** Lehnte Steam ein Paket ab, fragte das Programm ein zweites Mal nach dem Grund, landete auf einer Login-Seite und hielt das für Steams Aktivierungslimit. Jetzt zählt Steams erste Antwort. Nach einer Ablehnung entscheiden zwei zufällige Pakete: Klappt eines, fliegt nur das abgelehnte raus, sonst macht das Programm Pause. Jede Prüfung zieht andere.
- **Steams eigene Worte sind zurück:** Am Paket steht, was Steam wirklich gesagt hat. Fehlt das Basisprodukt, wandert das Paket sofort zu „Übersprungen“, ohne Pause.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Behoben – Vollbild mit sichtbarem Ausgang, und ein zweiter Start öffnet kein zweites Programm
- **Eine Tür mit Klinke:** Nach F11 wechselte der Maximieren-Knopf nur zwischen Vollbild und maximiert. Jetzt steht in der Titelleiste „Vollbild verlassen“. Auch Esc, ein Doppelklick, der Maximieren-Knopf und Ziehen an der Titelleiste führen hinaus, zurück zur Größe von vorher.
- **Eins reicht:** Läuft das Programm schon, holt ein weiterer Start sein Fenster nach vorn, statt ein zweites Programm zu öffnen, das dieselben Spiele noch einmal startet. Schließt es sich gerade, wartet das neue. Im Log steht jetzt, wer es gestartet hat und wie sich das Fenster ändert.
- **Kein Eingehen mehr:** Ein maximiert geschlossenes Fenster verlor bei jedem Start rund 16 Pixel, wie ein Pulli in der Kochwäsche. Jetzt behält es seine Größe.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Geändert – Jede Liste füllt das Fenster, egal wie groß es ist
- **Kein Brachland mehr:** Jede große Liste reicht jetzt bis zum unteren Rand, in Spielzeit, Achievements, Free Packages und auf allen anderen Seiten, bei jeder Fenstergröße. Bisher gab die vollste Seite die Höhe für alle vor, und darunter lag der Platz brach.
- **Der Zoom bleibt im Rahmen:** Größer oder kleiner ändert nur Zeilen, Text und Bilder. Der Rahmen der Liste bewegt sich nicht. Halb abgeschnittene Zeilen gibt es weiterhin nicht.
- **Drei Optionen weniger:** Gleiche Höhe, welche Listen sie teilen und die feste Zeilenzahl sind weg. Alte Werte in deinen Einstellungen bewirken nichts mehr.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Behoben – Stille Updates behalten das Desktop-Symbol, ein gescheitertes Setup sagt es auch
- **Dein Desktop bleibt, wie er ist:** Läuft das Windows-Setup ohne Fenster, zum Beispiel aus einem Skript oder einem Paketmanager, löscht ein Update das Desktop-Symbol nicht mehr. Eines, das du selbst gelöscht hast, kommt auch nicht zurück. Updates aus dem Programm heraus hatten diesen Fehler nie.
- **Gescheitert heißt gescheitert:** Klappt die Installation nicht, endet das Windows-Setup ohne Fenster jetzt mit einem Fehlercode, statt Erfolg zu melden. Das Setup-Fenster unter Linux macht es genauso.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Neu – Der Schriften-Würfel: alle paar Minuten, Stunden, Tage, Wochen oder Monate eine andere Schrift
- **Überraschung nach Plan:** Mit „Schrift zufällig wechseln“ unter „Schriften“ würfelt das Fenster eine neue Schrift, alle 20 Minuten, alle 3 Tage oder einmal im Monat, wie du magst. Ab Werk ist das aus.
- **Deine Regeln:** Du bestimmst, welche Schriften mitmachen (mitgelieferte, Favoriten, die auf diesem PC oder alle), welche Arten, und ob alles wechselt, nur die Überschriften oder jeder Bereich für sich. Keine kommt zweimal, bevor alle dran waren.
- **Immer ein Weg zurück:** „Meine Schrift zurück“ im Hinweis, im Tray-Menü oder Strg+Umschalt+F holt deine Schrift sofort wieder. Diese Knöpfe stehen immer in der üblichen Schrift da, selbst wenn der Würfel Hieroglyphen erwischt.
- **Stört nicht:** Es machen nur Schriften mit, die deine Sprache schreiben können, aus dem Internet wird nichts geladen, und ein Wechsel wartet, solange du tippst, scrollst oder eine Frage beantwortest. Das Idlen merkt davon nichts.
- **Schriften mit eigenem Text testen:** Unter „Schriften“ kann dein Testtext in jeder Zeile der Liste stehen („Auch in der Liste“), dazu gibt es fertige Proben für Buchstaben und Verwechsler wie 0 und O. Die besten bekommen einen Stern.
- **Eigene Reiter:** Ganz am Ende der Einstellungen stehen jetzt „Schriften“ und darunter „Sprachen“. Sprachen holst und entfernst du direkt dort, ohne Extrafenster, und Dialekte bekommen eine eigene Liste.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Neu – Sprachen und Schriften hängen nur noch an ihren Ordnern
- **Reinlegen, und es ist da:** Leg eine Sprachdatei in `languages` oder eine Schrift in `fonts`, und du kannst sie nach dem nächsten Start auswählen. Lösch sie, und sie ist weg. Sonst muss nichts geändert werden.
- **Fehlt etwas, ist das kein Drama:** Kaputtes und Fehlendes wird wortlos übersprungen, nur das Protokoll notiert es. Fehlt die gewählte Sprache, spricht das Programm Englisch, sonst irgendeine, die es findet; fehlt die Schrift, nimmt es die Standardschrift. Es startet sogar, wenn beide Ordner leer sind.
- **Jede Datei spricht für sich selbst:** Eine Sprachdatei nennt ihren Namen, ihre Schreibrichtung und ihre Zahlenschreibweise. Die zentrale Liste ist weg, also bringt keine Datei mehr die anderen zu Fall.
- **Deine eigenen Dateien bleiben:** Setup, Updates und Nachladen lassen sie in Ruhe. Hast du eine Sprachdatei des Programms geändert, wird deine Fassung im Datenordner aufgehoben, bevor ein Update sie ersetzt.
- **Direkt in den Ordner:** „Sprachen verwalten“ hat den neuen Knopf „Ordner öffnen“. Die Sprachen stehen jetzt alphabetisch, Englisch zuerst.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Neu – Browser-Erweiterung: Marktwerte auf den Seiten von Steam
- **Was Dinge wert sind:** In der Marktsuche und in deinem Inventar zeigt eine kleine Marke auf jedem Gegenstand, was du nach Gebühren dafür bekommst und wie viele du hast. Die Werte stammen aus dem, was das Programm schon weiß, eine volle Seite kostet Steam also keine einzige Anfrage. „≈“ steht für einen ungefähren Wert aus der Liste des ganzen Marktes.
- **Der Gegenstand, dessen Seite offen ist:** Preis, dein Erlös nach Gebühren, wie viele du hast, die Veränderung über 30 Tage und ein Jahr, die Spanne des letzten Jahres und die Verkäufe der letzten 24 Stunden.
- **Dein Inventar:** Die Inventarseite zeigt, wie viele Gegenstände du hast und was sie nach Gebühren bringen.
- **Abzeichen:** Auf der Seite eines Abzeichens holt ein Klick, was die fehlenden Karten für die nächste und für die höchste Stufe kosten. Der nächste Knopf öffnet Steams eigene Kaufseite mit genau diesen Karten.
- **Nur schauen:** Die Erweiterung kauft, verkauft und bestätigt nie etwas, das machst du bei Steam. Jeder Teil lässt sich abschalten, und du wählst, welchen Betrag die Marken zeigen und ab welchem Betrag sie erscheinen.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Behoben – Sprachen bleiben, abgesteckte Mods gelten nicht als weg, Programme starten zuverlässig
- **Eine kaputte Sprachdatei macht Platz:** Das Programm nimmt dann die nächste gute, statt Lücken zu zeigen. Ein gescheiterter Download hält die anderen nicht mehr auf, ein Fehler wird einmal gemeldet und nicht immer wieder, und das Entfernen der gerade angezeigten Sprache bringt das Fenster nicht mehr zum Absturz.
- **„Programme zu deinen Spielen“ bleibt nicht hängen:** Ein Programm, das nicht starten will, hält die anderen nicht mehr auf, und eines, das sich gerade schließt, startet fürs nächste Spiel wieder. Ein geleerter Verlauf bleibt leer. Unter Linux starten auch Verknüpfungen und einfache Skripte.
- **Abgesteckt ist nicht verschwunden:** „Workshop-Mods“ meldet deine Mods nicht mehr als weg, nur weil ein Laufwerk fehlt. Eine Mod, die nicht mehr passt oder sich nicht lesen lässt, beendet das Kopieren der übrigen nicht mehr.
- **„Schriften“ vergisst nichts:** Schriften mit Apostroph im Namen funktionieren, eine Schrift auf einem abgesteckten Laufwerk bleibt ausgewählt, und eine volle Festplatte kostet dich nicht mehr die Liste der geladenen Schriften.
- **Belegt heißt nur belegt:** Können „Stapel der Schande“, „Spieltagebuch“, „Steam-Downloads“ oder der Spielverlauf ihre Datei kurz nicht lesen, setzen sie keine ältere Sicherung mehr an ihre Stelle. Unter Windows wartet das Fenster seltener, während etwas gespeichert wird.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Neu – Schrift nach Wahl: 60 dabei, über 1.800 weitere auf Klick
- **Jedem Teil seine Schrift:** Unter „Aussehen“ → „Schriften“ suchst du aus, womit Text, Überschriften, Listen und Code geschrieben werden. Das Fenster wechselt sofort, und ein Klick holt die übliche Schrift zurück.
- **Eine Liste, die Tausende verträgt:** Jeder Name steht in seiner eigenen Schrift da, schon vor dem Laden. Du kannst suchen, nach Art, Herkunft und Schreibweise filtern und einen eigenen Satz in jeder Größe ausprobieren.
- **Nur laden, was gefällt:** 60 Familien sind dabei. Über 1.800 freie von Google Fonts lassen sich mit „Laden“ einzeln holen, immer geprüft und mit ihrer Lizenz.
- **Deine eigene Sammlung:** Mit „Eigene Ordner“ zeigst du dem Programm deine Schriftordner. Sie werden nur gelesen, darin wird nichts geändert oder kopiert.
- **Keine leeren Kästchen:** Was eine Schrift nicht schreiben kann, etwa Arabisch, Hindi oder Japanisch, übernimmt eine passende andere. Für 19 Schreibweisen sind kleine Noto-Schriften dabei, falls dein System keine hat.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Behoben – Notizen werden nie überschrieben, und kein Launcher verliert seine Spiele
- **Niemand überschreibt deine Notiz:** Bevor „Merkzettel“ speichert, schaut er nach, was inzwischen in der Datei steht. Hat ein anderer PC oder dein Handy die Notiz geändert, sagt das Programm Bescheid und dein Text bleibt im Fenster stehen.
- **Zu heißt gespeichert:** Das Fenster einer Notiz schließt sich erst, wenn sie wirklich gesichert ist. Eine kurz belegte Datei oder ein anderes Steam-Konto kostet dich den Text nicht mehr, und er landet nie beim falschen Konto.
- **Erinnerungen zählen richtig:** Ruhezustand und verstellte Uhr verfälschen die Spielzeit nicht mehr, und eine umgeschriebene Notiz wird wieder gezeigt.
- **Eine kaputte Datei hält niemanden auf:** Ist bei einem Launcher eine Datei nicht lesbar, zeigt „Spiele aus anderen Läden“ trotzdem alles aus den anderen und behält den Rest vom letzten Mal. Bisher konnten alle Spiele dieses Launchers fehlen.
- **Nur Neues ist neu:** Ein zum ersten Mal gelesener Launcher, eine andere Art zu vergleichen oder ein zweiter PC mit demselben Ordner bringt keine Meldungen mehr über Spiele, die du seit Jahren hast.
- **Ausgeblendet bleibt ausgeblendet:** Ein ausgeblendetes Spiel taucht in „Spiele aus anderen Läden“ nicht mehr auf, wenn es nur aus der Familienbibliothek kommt oder deine Bibliothek noch lädt. Stunden haben jetzt eine Nachkommastelle, eine halbe Stunde ist also nicht mehr „0 h“.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Behoben – Die Steam-Cloud wird wirklich kopiert, und die Spielerzahlen wissen, was üblich ist
- **Kopien kommen wirklich von selbst:** Wer „Spielstände in der Steam-Cloud“ alle paar Tage öffnete, schob das automatische Kopieren immer weiter hinaus. Und nach einem Fehler, einem Stopp oder dem Programmende geht es jetzt nach ein paar Stunden oder beim nächsten Start weiter, nicht erst Tage später.
- **Eine kaputte Seite hält niemanden auf:** Kann Steam die Dateien eines Spiels nicht zeigen, werden alle anderen trotzdem kopiert. Und baut Steam seine Seite um, behauptet das Programm nicht mehr, die Kopie sei vollständig.
- **Zwei Konten, zwei Ordner:** Haben zwei Konten an einem PC dasselbe Spiel, bekommt jedes seinen eigenen Ordner. Bisher konnte eins die Spielstände des anderen aus den älteren Fassungen verdrängen.
- **Seltsame Namen, tiefe Ordner:** Dateien mit Umlauten oder Leerzeichen in der Adresse kommen an, sehr lange Pfade unter Windows auch.
- **Kein endloses Warten:** Ein Netzlaufwerk, das nie antwortet, hält den PC nicht mehr wach. Und ein Spiel, das du öffnest, während Steam noch gefragt wird, zeigt jetzt seine Dateien statt einer leeren Liste.
- **„Spielerzahlen“ lernt auch bei seltenem Nachsehen:** Bei einem Blick alle fünf Tage oder seltener wurde nie bekannt, was üblich ist. Spiele ohne Antwort halten nicht mehr alle anderen auf, und ein Spiel, das von null aufwacht, steht ganz oben.
- **Aus heißt aus:** Schaltest du „Spielerzahlen“ während des Nachsehens ab, ist sofort Schluss. Große Bibliotheken halten beim Speichern das Fenster nicht mehr an, und beim Beenden geht nichts verloren.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Behoben – Startoptionen bleiben heil, Passwörter verborgen, und kein DLC fehlt mehr
- **Passwörter bleiben am PC:** „Startoptionen“ schwärzt sie fürs Handy jetzt auch, wenn sie in einfachen Anführungszeichen, nach einem Semikolon oder in einer Internetadresse stehen.
- **Dazu kommt nur, was fehlt:** Eine Vorlage mit `-novid -nojoy` schreibt `-novid` nicht mehr doppelt hin. Variablen wie `PROTON_LOG=1` bleiben ganz vorn, sonst wäre das Spiel nicht gestartet.
- **Nichts wird aus Versehen gelöscht:** Bearbeitest du mehrere Spiele mit verschiedenen Startoptionen und drückst in der leeren Zeile auf OK, bleibt alles, wie es ist. Etwas herausnehmen lässt Spiele in Ruhe, die es nie hatten.
- **Sofort bereit:** Die Startoptionen öffnen sich auch, bevor deine Bibliothek geladen ist. Was du in Steam selbst änderst, fällt auch auf, während noch eine andere Änderung wartet.
- **„DLCs deiner Spiele“ auf einem Server:** Ohne Fenster hieß es dort immer, es gebe keine Verbindung zu Steam. Jetzt erscheinen deine DLCs auch da.
- **Jedes DLC zählt:** Spiele mit mehr als 500 DLCs wurden abgeschnitten, Train Simulator hat fast 900. Und bei Tausenden Angeboten steht das Fenster nicht mehr sekundenlang still.
- **Kein Fehlalarm:** Wechselst du das Land des Shops, wird nicht mehr jedes DLC als neues Angebot gemeldet. Eine Option, die du während des Nachsehens änderst, geht nicht mehr verloren.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Behoben – Das Idlen kommt nach einem Download immer zurück, und „Alles stoppen“ erreicht jede Frage an Steam
- **Platz machen endet immer:** Antwortete ein Steam-Ordner nicht mehr, etwa ein ausgeschaltetes Netzlaufwerk, konnte das Idlen für immer pausiert bleiben. Jetzt gilt die eingestellte Höchstdauer in jedem Fall.
- **„Steam-Downloads“ übersieht weniger:** Ein kleines Update, das zwischen zwei Blicken anfing und fertig wurde, steht jetzt in der Liste. Ignorierte Spiele zählen trotzdem mit, wenn das Programm prüft, ob Steam beschäftigt ist, und eine zurückgestellte Uhr bringt das Tempo nicht mehr durcheinander.
- **Optionen wirken sofort:** Schaltest du das Beobachten aus, endet auch das Platzmachen, und der PC wird dafür nicht mehr wach gehalten. Wie lange die Liste aufgehoben wird, gilt gleich, und „Jetzt nachsehen“ zeigt sein Ergebnis auch bei ausgeschaltetem Beobachten.
- **„Alles stoppen“ erreicht alles:** Auch die Fragen für „Nicht mehr zu kaufen“ hören jetzt auf. Eine andere geänderte Option startet die Fragen zu deinem Steam-Level nicht mehr neu. Während du das Konto wechselst oder offline bist, bleibt der Shop in Ruhe.
- **„Nicht mehr zu kaufen“ fragt weniger:** Lässt der Shop ein Spiel in seiner Antwort aus, wird frühestens nach einer Stunde wieder gefragt statt alle 30 Sekunden. Ein Shop, der nur wenige deiner Spiele kennt, gilt nicht mehr als umgebaut.
- **Notizen bleiben:** Fehlt ein Spiel kurz in deiner Bibliothek, bleibt der Tag, an dem es aus dem Shop verschwand, 90 Tage lang erhalten.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Behoben – „Trophäenschrank“ füllt sich ohne Achievements-Modus, und „Stapel der Schande“ kennt dein echtes Tempo
- **„Trophäenschrank“ bleibt nicht mehr leer:** Bisher kannte er nur Spiele, deren Achievements der Achievements-Modus vorher gezählt hatte. Jetzt fragt er nach jedem Spiel, und zuletzt gespielte Spiele fragt er bei jedem Nachsehen neu ab.
- **Auch das erste zählt:** Das erste Achievement eines Spiels und alles aus einem gerade begonnenen Spiel steht jetzt bei den neuesten und in den Meldungen. Vorher ging das nur bei Spielen, die schon eines hatten.
- **Weniger Fehlalarme:** Ein einzelnes Spiel, zu dem Steam nichts sagt, lässt dein Profil nicht mehr privat aussehen. Eine leere Bibliothek räumt den Schrank nicht mehr aus, und ein Spiel mit fünfzig Achievements bei 0,0 % versteckt seine übrigen nicht mehr.
- **„Alles stoppen“ gilt:** Eine geänderte Option startet die Fragen an Steam nicht mehr neu. Was vor dem Stopp gelesen wurde, wird trotzdem gemeldet.
- **„Stapel der Schande“ trennt die Konten:** Wechselst du die SteamID, während die Liste gelesen wird, landen die Stunden des einen Kontos nicht mehr in den Notizen des anderen.
- **Ein ehrlicheres Tempo:** Was du auf dem Steam Deck oder einem anderen PC gespielt hast, zählt jetzt für „Stapel der Schande“ mit. Neu aufgenommene Spiele bekommen ihre Durchspielzeit sofort, und eine Zeit, die du während des Lesens einträgst, geht nicht mehr verloren.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Behoben – „Platz schaffen“ und „Spieltagebuch“ sagen dasselbe, und nichts geht ohne Nachfrage
- **Überall dieselben echten Stunden:** „Platz schaffen“, „Spieltagebuch“ und „Was spiele ich heute?“ ziehen das Idlen jetzt auf dieselbe Weise ab. Ein Spiel, das seit dem Laden der Bibliothek geidlet wurde, hatte vorher zu wenige echte Stunden oder sah aus wie gerade gespielt.
- **Erst gespielt, dann geidlet:** Steam merkt sich nur das letzte Datum. „Platz schaffen“ fragt jetzt das Tagebuch, wann du wirklich gespielt hast. So ein Spiel wird nicht mehr als unberührt vorgeschlagen.
- **Immer erst eine Nachfrage:** Beide Listen der installierten Spiele fragen jetzt, bevor sie etwas an Steam geben, auch wenn es ein Backup gibt. Ein unvollständiges Spielstand-Backup zählt nicht mehr als Backup. Steam fragt danach weiterhin selbst.
- **„Alles stoppen“ gilt:** Eine offene Seite am Handy startet das Lesen nicht mehr sofort neu. Eine Liste, die älter als zehn Minuten ist, wird beim Ansehen neu gelesen, und eine Bibliothek, die Steam unter zwei Namen kennt, zählt einmal.
- **Das Tagebuch** findet dein Konto auch, wenn es erst später bekannt wird, lässt zu alte Sitzungen sofort weg und füllt sich, sobald die Bibliothek geladen ist.
- **Handys:** Ein Handy, das eine Seite nicht sehen darf, kann jetzt auch ihre Knöpfe nicht mehr drücken. Das gilt für „Platz schaffen“, „Spieltagebuch“, Spielstände, Screenshots, Steam-Level, Steam-Check, Kaufpreise und Wunschliste.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Behoben – Sicherere Screenshot-Kopien und ein rücksichtsvollerer Steam-Check
- **Nichts wird je ersetzt:** Eine Kopie wird neben ihrem Platz geschrieben, mit dem Original verglichen und bekommt erst dann ihren Namen. Legt ein anderes Programm im selben Moment eine Datei mit diesem Namen dorthin, bleiben beide.
- **Ein kaputtes Bild hält nichts auf:** Ein Screenshot, der sich nicht lesen lässt, oder ein Spiel, dessen Ordner keine Dateien annimmt, hält die Bilder der anderen Spiele nicht mehr auf. Eine volle Festplatte wird jetzt als Grund genannt.
- **Der Ordner:** „Fehlende noch einmal kopieren“ stellt erst sicher, dass der Ordner erreichbar ist, bevor es etwas vergisst. Ein Ordner innerhalb von Steams eigenem wird auch erkannt, wenn er anders heißt, zum Beispiel über eine Verknüpfung.
- **Der Steam-Check fragt rücksichtsvoll:** Zwischen zwei Anfragen liegt immer eine Pause. Sagt Steam, dass es zu viel wird, bleibt diese Adresse 15 Minuten in Ruhe, auch wenn du den Check von Hand startest.
- **Der zweite Blick** fragt nur noch das Zweifelhafte, nicht alles noch einmal. Eine Frage, die mittendrin abgebrochen wurde, zählt nicht mehr als „Steam hat etwas umgebaut“.
- **„Alles stoppen“** hält den Steam-Check auch dann an, wenn du gleich danach eine seiner Optionen änderst.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Behoben – Spielstände, die sicher bleiben
- **Erst geprüft, dann gezählt:** Jede fertige Sicherung wird noch einmal gelesen, bevor sie bleibt. Eine leere oder beschädigte geht nicht mehr als Sicherung durch, und nicht lesbare Dateien werden genannt.
- **Zurückspielen ganz oder gar nicht:** Die Sicherung wird zuerst geprüft, und deine Spielstände werden erst ersetzt, wenn jede Datei bereitliegt. Eine volle Festplatte hinterlässt keinen halben Spielstand mehr.
- **Aufräumen:** Die gerade gemachte Sicherung bleibt immer, unvollständige verdrängen keine vollständigen mehr, und zwei Steam-Konten an einem PC verdrängen sich nicht mehr gegenseitig.
- **Ausschalten und Umziehen:** Der PC geht erst schlafen oder aus, wenn das eben gespielte Spiel gesichert ist. Während der Ordner der Sicherungen umzieht, warten neue Sicherungen.
- **„Alles stoppen“** beendet jetzt auch eine von Hand gestartete Sicherung, nach dem Spiel, an dem sie gerade ist. Ein gestoppter Blick auf dein Steam-Level beginnt nicht mehr eine halbe Minute später von vorn.
- **Wunschpreise:** Verschenkte Spiele werden gemeldet, ein Wunsch vor dem ersten bekannten Preis behält seinen Wert, und nach einem Wechsel des Landes hörst du wieder von Angeboten. Lange Wunschlisten bekommen den Tiefstpreis für jedes Spiel.
- **Steam-Level:** Ist auf der Steam-Website ein anderes Konto angemeldet, werden dessen Karten nicht mehr mit deinem Level vermischt.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Behoben – Gestoppt bleibt gestoppt
- **Kartenwächter:** Spiele, die du von Hand oder mit „Alles stoppen“ angehalten hast, ruhen jetzt wirklich, bis neue Karten dazukommen. Vorher konnte der Wächter sie sofort wieder starten.
- **„Alles stoppen“ und Beenden** halten jetzt auch die Prüfung auf verlorene 100 % und das Lesen der Kaufpreise an. Ein abgebrochener Durchgang wird später nachgeholt, statt als erledigt zu gelten, und die Meldung zu einer Rückgabefrist geht nicht mehr verloren.
- **Wechsel des Steam-Kontos:** Kaufpreise und offene Karten des einen Kontos tauchen nicht mehr beim anderen auf, und dein Status bei Freunden wird zurückgestellt, bevor Steam schließt.
- **Schutz der Rückgabe:** Macht der Kartenwächter nach einem Kontowechsel weiter, lässt er Spiele, die du noch zurückgeben kannst, weiterhin in Ruhe.
- **Ehrliche Meldung:** Hat der Kartenwächter Spiele ausgelassen, behauptet er nicht mehr, alle Karten seien gesammelt.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Behoben – Ein Verkauf wird nicht mehr abgewürgt
- **Inventar verkaufen:** Solange deine Sachen eingestellt werden, bleibt der PC an, Updates warten, und beim Beenden kommt eine Rückfrage. Vor einem Wechsel des Steam-Kontos wird der Verkauf sauber beendet.
- **Restzeit beim Verkaufen:** Sie bleibt stehen, solange du den Verkauf anhältst oder erst Angebote bestätigen musst. Vorher lief sie einfach weiter ab.
- **Ausgeblendete Spiele bleiben aus den Meldungen heraus:** Neuigkeiten und verlorene 100 % nennen sie nicht mehr, und die Zahlen auf den Knöpfen passen zu den Listen.
- **Achievements von Freunden:** Freunde, die ihre Stunden verbergen, werden wieder vollständig gelesen, so tauchen neue Achievements auf. Eine leere Antwort von Steam zählt nicht mehr als „keine Achievements“.
- **Neuigkeiten:** Ein alter Beitrag lässt sich wieder auf ungelesen setzen, auch bei Tausenden von Beiträgen.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Behoben – Das Änderungsprotokoll zeigt wieder die richtigen Texte
- **Nach dem Umstieg von einer alten 5.x:** Das Fenster zeigte die Texte älterer Versionen, die früher dieselbe Nummer hatten. Das Programm erkennt solche Reste jetzt von selbst und lädt die richtigen Texte. Auch automatische Updates bleiben nicht mehr wegen einer alten Notiz ausgeschaltet.
- **Der Hinweis „steht auf Englisch da“** erscheint nur noch bei Versionen, bei denen wirklich etwas auf Englisch dasteht.
- **Neuer Knopf „Löschen und neu aufbauen“** unter der Versionsliste: Er löscht nur die gespeicherten Texte des Änderungsprotokolls und lädt sie neu. Einstellungen und Spielzeiten fasst er nicht an, und ohne Internet bleiben die alten Texte.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Neu – Browser-Erweiterung: Preis und Tiefstpreis auf Shop-Seiten
- **Preis und Tiefstpreis:** Auf der Shop-Seite eines Spiels, das du noch nicht hast, zeigt der Kasten den heutigen Preis, den Tiefstpreis aller Zeiten mit Datum und den Abstand dazwischen. Beim Tiefstpreis wird er grün. Dafür brauchst du deinen eigenen kostenlosen IsThereAnyDeal-Schlüssel in den Preis-Einstellungen des Programms.
- **Ohne Schlüssel:** Der Kasten zeigt den niedrigsten Preis, den das Programm selbst gesehen hat, und seit wann es hinschaut. Er behauptet nicht, dass es nie billiger war.
- **Einstellbar:** Im Programm oder in der Erweiterung abschalten, auch bei eigenen Spielen zeigen und festlegen, wie nah am Tiefstpreis der Kasten grün wird.
- **Währungen:** Preise in Zloty, Franken, kanadischen Dollar und vielen anderen werden jetzt richtig erkannt und nicht mehr für Euro oder US-Dollar gehalten.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Behoben – Spielzeit-Pläne bleiben nicht mehr hängen
- **Blöcke mit „Wie es in der Playlist steht“:** Hatte die Playlist einen Preis pro Stunde oder das Durchspielen als Ziel, wartete der Block ewig und nichts startete. Jetzt läuft er, und die Einstellungen zeigen die passenden Optionen.
- **Ein neues Ziel gilt für jedes Spiel:** Nach mehr Stunden, einem anderen Plan oder neuem Würfeln blieben Spiele, die schon durch waren, „fertig“. Jetzt laufen sie bis zum neuen Ziel weiter.
- **Ältere Handy-Apps und Kommandozeile:** Wer die Stunden ändert, ändert nur die Stunden. Vorher konnte daraus eine andere Art von Block werden.
- **Ohne Fenster (Server):** Ein Plan vom Handy mit einem Preis als Ziel lädt seine Preise jetzt sofort.
- **Aufholrechner:** Steam-Links mit einem „=“ darin werden angenommen.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Sicherheit – Sicherheitsmeldungen geprüft und Lücken geschlossen
- **Ordner (Linux):** Ein relativer Pfad in `XDG_CONFIG_HOME` oder `XDG_DATA_HOME` wird jetzt ignoriert, wie es der Standard verlangt. Vorher konnten Einstellungen und Schlüssel in dem Ordner landen, aus dem das Programm gerade gestartet wurde.
- **Pfade von außen:** Ordner aus Systemvariablen, der Steam-Ordner und die Steam-Bibliotheksdatei laufen jetzt durch eine gemeinsame Prüfung, die nur vollständige Pfade annimmt. Deine Daten bleiben, wo sie sind.
- **Anmelde-Browser (Linux, macOS):** Vor der Anmeldung wird nur noch ein übrig gebliebener Anmelde-Browser dieses Programms geschlossen. Vorher konnte es auch ein anderes Programm mit ähnlichem Pfad im Befehl treffen.
- **AppImage:** Die Kommandozeile startet sich nur noch aus einer echten `.AppImage`-Datei neu.
- **Steam-Deck-Plugin:** Zwei gemeldete Lücken in einem Bauwerkzeug sind geschlossen. Das Plugin selbst ist unverändert.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Neu – Listen in jedem Modus gleich groß, und nur noch ganze Zeilen
- **Eine Größe:** Die Listen von Spielzeit, Achievements und Free Packages sind jetzt genau gleich hoch, beim Umschalten springt nichts mehr. Auf Wunsch gilt das für alle Seiten mit großer Liste.
- **Zoom, der einrastet:** Jede Stufe zeigt genau eine Zeile mehr oder weniger, und die Zeilen füllen die Liste aus. Unten wird keine Zeile mehr halb abgeschnitten, egal wie groß das Fenster ist.
- **Zeile für Zeile:** Das Scrollen hält immer auf einer ganzen Zeile, jetzt auch nach dem Ziehen am Scrollbalken. Auch das Ende der Liste ist eine ganze Zeile.
- **An einer Stelle eingestellt:** *Einstellungen → Aussehen → Listengröße und Einrasten*. Dort wählst du auch eine feste Zeilenzahl für alle Modi, die Zeilen je Zoomstufe und die Zeilen je Mausrad-Raste.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Geändert – Ranglisten-Jäger: Plätze und Stunden in einer Liste, Zahlenkarten ganz oben
- **Eine Liste statt zwei:** Die nächsten Plätze und die Etappen in Stunden stehen in einer Liste, sortiert nach Stunden. Jede Zeile zeigt Platz und Stunden nebeneinander. Bei einer Etappe wie 20.000 h siehst du auch, auf welchen Platz sie dich bringt (≈ = geschätzt).
- **Leichter bis nach rechts zu lesen:** Jede zweite Zeile ist eingefärbt, und die Zeile unter der Maus hebt sich ab. *Einstellungen → Ranglisten-Jäger → Liste der Plätze und Etappen abwechselnd einfärben* bietet Zeilen, Spalten, beides oder nichts.
- **Die Übersicht zuerst:** Die Karten mit Titeln, Gesamtspielzeit, Kontowert und Achievements stehen jetzt über dem Ranglisten-Jäger. Das lässt sich abschalten (*Zahlenkarten über dem Ranglisten-Jäger zeigen*).
- **Bessere Schätzung:** Ein schneller oder langsamer Aufstieg verzerrt die Plätze kurz vor den Top 100 nicht mehr, und jede Zeile rechnet mit dem Tempo, das über der Liste steht.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Neu – Einrichtungsassistent: Schritt für Schritt durch die wichtigsten Einstellungen
- **Beim ersten Start** stellt er in neun kurzen Schritten eine Frage nach der anderen: Sprache, Steam-Konto, Spielzeit, Aussehen, Handy, KI, Bilder und was beim Schließen des Fensters passiert. Gute Vorschläge sind schon ausgewählt oder mit „empfohlen“ markiert.
- **Nichts ist Pflicht:** „Überspringen“ schließt ihn jederzeit, und alles lässt sich später in den Einstellungen ändern. Wer das Programm schon benutzt, wird nicht gestört. In den Einstellungen unter „Allgemein“ findest du ihn jederzeit wieder.
- **Arabisch:** Die Kreise von Auswahlen stehen jetzt rechts, und ihr Text wird nicht mehr abgeschnitten.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Geändert – Handy-Fernbedienung: alles auf einer übersichtlichen Seite, mit einem QR-Code
- **Drei Schritte von oben nach unten:** einschalten, aussuchen, wo du das Handy benutzen möchtest, koppeln. Direkt darunter stehen deine gekoppelten Handys. Alles Seltene liegt sortiert unter „Erweitert“.
- **„Nur zu Hause“ oder „Zu Hause und unterwegs“:** Cloudflare ist keine zweite Welt neben deinem WLAN mehr, sondern kommt obendrauf. Zu Hause läuft alles weiter über das WLAN.
- **Ein QR-Code statt zwei:** Die Seite zeigt immer den, der zu deiner Wahl passt. Bei „Zu Hause und unterwegs“ scannst du ihn einmal, danach wechselt das Handy von selbst zwischen WLAN und Postfach.

## [2.8.8] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Geändert – Ranglisten-Jäger: schlichte Countdowns, ein zweites Ziel und die Gesamtzeit in Tagen
- **Countdown ohne Kacheln:** Die Zeit bis zur nächsten Etappe steht jetzt so da wie die Gesamtspielzeit, als eine schlichte Zeile: 3 Tage · 21 h · 47 min · 49 s. Der ganze Bereich ist kompakter.
- **Zwei Ziele auf einmal:** Neben der nächsten Etappe läuft ein zweiter Countdown zu einem fernen Ziel, 100.000 Stunden, wenn du nichts anderes einstellst (*Einstellungen → Ranglisten-Jäger → Zweites Ziel daneben, in Stunden*, 0 = aus). In einem schmalen Fenster stehen die beiden untereinander.
- **Die Gesamtzeit in Tagen:** Unter der Gesamtspielzeit steht „= insgesamt 730,4 Tage“. Das ist dieselbe Zeit umgerechnet, nichts zum Dazuzählen. Auf Wunsch wird sie in Tage, Stunden, Minuten und Sekunden aufgeteilt oder abgeschaltet (*Gesamtspielzeit darunter in Tage umrechnen*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Neu – Eine Browser-Erweiterung zeigt auf den Steam-Seiten, wie weit ein Spiel hier ist
- **Ein Kasten auf der Spielseite:** Im Shop, in der Community und bei den Sammelkarten siehst du Stunden, Ziel, Achievements und ob das Spiel gerade läuft. Ein Klick startet oder stoppt es. Steht es auf deiner Gratis-Liste, sagt der Kasten auch das.
- **Kleine Marken auf den Bildern:** In der Suche, in Listen und auf der Startseite trägt jedes Spiel deiner Bibliothek seine Stunden. ▶ = läuft, ✓ = Ziel erreicht.
- **Das Symbol im Browser:** Es zeigt, wie viele Spiele laufen. Ein Klick darauf zeigt sie dir, stoppt einzelne und startet oder stoppt die Spielzeit.
- **So bekommst du sie:** Einstellungen → Browser-Erweiterung → „Erweiterung einrichten“ zeigt die drei Schritte. Sie läuft in Chrome, Edge, Brave, Opera, Vivaldi und Firefox. In den Browser-Stores steht sie noch nicht, darum lädst du sie aus einem Ordner; nach einem Update des Programms erneuert sie sich selbst. Firefox vergisst sie beim Schließen.
- **Privat:** Sie spricht nur mit dem Programm auf demselben PC, mit eigenem Schlüssel. Sie sieht weder Passwörter noch deine Steam-Anmeldung und kann keine Achievements freischalten. Auf Wunsch darf sie nur zuschauen.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Behoben – Das Setup gibt nicht mehr wegen eines Programms auf, das längst beendet ist
- **Überreste halten das Setup nicht mehr auf:** Manchmal führt Windows ein beendetes Programm bis zum nächsten Neustart weiter in seiner Liste. Das Setup wollte es schließen, konnte nicht und brach ab, ohne etwas zu ändern. Jetzt merkt es, dass das Programm beendet ist, und macht weiter.
- **Ein Fehler sieht auch so aus:** Die letzte Seite zeigt jetzt ein Kreuz, sagt „Fehlgeschlagen“ statt „Fertig“ und nennt den Grund und was zu tun ist.
- **Kürzere Dateinamen:** In den Namen der Downloads steht kein „Python-Tkinter“ mehr. Nur die zwei Update-Dateien behalten es, weil ältere Versionen danach suchen. Die Release-Seite zeigt sie ohne den Zusatz.
- **Neue Installationen** kommen in den Ordner „Steam Idle Automation“. Bestehende bleiben, wo sie sind.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Behoben – Ein Eintrag in Taskleiste und Startmenü von Windows
- **Keine Überbleibsel mehr in den Taskleisten-Einstellungen:** Einträge wie „SteamIdleAutomation.exe.sia-old7“ werden entfernt. Sie stammten von Updates des alten Fensters. Einträge anderer Programme bleiben unberührt.
- **Das Symbol bleibt eingeschaltet:** Hast du es in den Taskleisten-Einstellungen eingeschaltet und Windows vergisst es, schaltet das Programm es wieder ein. Schaltest du es aus, bleibt es aus. Neue Einstellung: „Symbol in den Taskleisten-Einstellungen eingeschaltet lassen“.
- **Eine Verknüpfung namens „Steam Idle Automation“:** kein „Python/Tkinter“ mehr im Startmenü, auf dem Desktop und unter „Installierte Apps“. Installierte Programme benennen sich selbst um. Deinstalliert wird über „Installierte Apps“.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Behoben – Selbstzerstörungsmodus auf dem Mac
- **Der Speicher des Macs ist da:** Die rote Warnung und das Protokoll zeigen freien und gesamten Arbeitsspeicher und die Prozessorlast jetzt auch auf dem Mac. Bisher stand dort nur ein Strich, und die Grenze „Notbremse“ griff nie.
- **Nach einem Absturz:** Die App erkennt jetzt auch auf dem Mac, ob der ganze Rechner neu gestartet wurde oder nur die App abgestürzt war.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Neu – Steam Replay im Jahresrückblick
- **Ein sechstes Blatt, „Steam Replay“:** Der Jahresrückblick zeigt jetzt auch, was Steam selbst gezählt hat: Stunden, Spiele, Achievements, Tage am Stück, Stunden pro Monat und die meistgespielten Spiele, direkt neben den Aufzeichnungen der App.
- **Nichts geschätzt:** Steam zählt vom 1. Januar bis zum 14. Dezember auf allen deinen Geräten, die App nur, was sie auf diesem PC gestartet hat. Das steht auch auf dem Blatt. Liefert Steam keine Zahlen, steht dort der Grund, und ein Knopf öffnet den Replay auf der Seite von Steam.
- **Ehrlicher Hinweis:** Das Auslesen ist mit echten öffentlichen Replays getestet. Ein privater Replay braucht deine Steam-Anmeldung oder deinen Web-API-Key; das ist bisher nur mit einem nachgebauten Steam getestet.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Behoben – Falsche Überschriften in den Einstellungen
- **Die richtigen Namen sind zurück:** „Gekoppelte Handys“ hieß „Preisverlauf“ und „Steam-Anmeldung übers Handy“ hieß „Playlists“, jeweils mit der falschen Erklärung. Zwei Teile der App hatten denselben internen Namen für verschiedene Texte benutzt.
- **Passiert nicht noch einmal:** Ein neuer Test findet doppelt vergebene interne Namen.
- **Selbstzerstörungsmodus:** Schließt du die rote Warnung, ist ihr Startschlüssel sofort ungültig. Bisher galt er noch, bis das Fenster ausgeblendet war.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Neu – Doppelte Sammelkarten mit Freunden tauschen
- **„Kartentausch“ im Inventar:** Das Programm vergleicht deine doppelten Karten mit den öffentlichen Inventaren deiner Freunde und zeigt Tausche eins zu eins, immer gleiches Spiel und gleiche Art. Andere Leute fügst du mit ihrem Tauschlink hinzu.
- **Es schaut nur:** Das Programm verschickt, nimmt oder bestätigt nie ein Angebot. Es zeigt die genaue Liste und öffnet Steams Tauschseite im Browser; zusammenstellen, abschicken und bestätigen machst du selbst. Eine Nachricht für den Chat liegt zum Kopieren bereit.
- **„Karten tauschen“ in den Einstellungen:** Was jeder bekommen darf, wie viele Stück bleiben, Glanzkarten, fertige Abzeichen, Preisgrenze, ausgelassene Spiele und die Pause zwischen zwei Inventaren. In einem schmalen Fenster zeigt das Inventar jetzt eine Auswahlliste statt abgeschnittener Reiter.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Behoben – Seltener Absturz, während das Fenster auf- oder zugeht
- **Der Speicher wird immer an der richtigen Stelle aufgeräumt:** Seit 2.2.8 räumt bei offenem Fenster nur der Thread auf, der das Fenster zeichnet. Beim Starten und Beenden konnte das noch ein anderer Thread tun und dabei ein Fenster zerlegen, das ihm nicht gehört. Jetzt gilt die Regel vom ersten Fenster bis ganz zum Schluss.
- **Warum das für Updates wichtig ist:** Während die alte Version schließt, übergibt sie an die neue. Ein Absturz in diesem Moment hätte die Übergabe verhindern können.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Neu – Eine Merkliste mit Preisalarm für den Steam-Markt
- **„Merkliste“ im Inventar:** Gegenstände kommen per Rechtsklick darauf, aus deinem Inventar oder dem ganzen Markt, oder über den Link einer Marktseite. Für jeden stellst du Wunschpreise nach unten und oben, eine Änderung in Prozent, den Zeitraum und einen eigenen Abstand ein.
- **Er meldet nur:** Der Alarm kauft und verkauft nie etwas und fragt Steam ohne deine Anmeldung. Er meldet sich einmal, ist wieder scharf, wenn der Preis zurückgegangen ist, und kommt auf den PC und aufs Handy. In der Ruhezeit wartet er, bis sie vorbei ist.
- **„Preisalarm“ in den Einstellungen:** Wie oft geprüft wird, welcher Preis zählt, wie viele Prüfungen hintereinander nötig sind, Erinnerungen, Ruhezeit und die Pause zwischen zwei Fragen. Wird es Steam zu viel, wird er von selbst langsamer.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Achievement-Sets mit Zielen
- **Reiter „Sets“:** Rechtsklick auf ein Spiel → Achievements → „Sets“. Jedes Update, jedes DLC und jede Klasse, die Steam als Set führt, bekommt eine eigene Zeile mit Balken, dem, was noch fehlt, und dem, was unerreichbar ist.
- **Ein Ziel je Set:** 50%, eine feste Zahl oder 0, damit ein Set zu bleibt. „Bis zum Ziel freischalten“ schaltet genau so viel frei, standardmäßig die häufigsten zuerst.
- **Der Lauf hält sich daran:** Sind alle Sets am Ziel, wird das Spiel abgehakt und der Platz geht ans nächste. Ein neues Ziel öffnet es wieder.
- **Auch von Hand:** Achievements fehlender DLCs und archivierte sind mit 🧩 markiert und werden beim Freischalten von Hand ausgelassen, wie es der Lauf schon tat.
- **Ein ehrliches Ergebnis:** Nach dem Speichern sieht das Programm noch einmal nach und sagt, wie viele Steam ausgelassen, abgelehnt oder zurückgenommen hat.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Neu – Spielstände von Nicht-Steam-Spielen, sicherere Registry-Spielstände
- **Spiele, die nicht von Steam sind:** Der Reiter *Spielstände* findet jetzt auch Spielstände von Spielen, die du selbst in Steam eingetragen hast, und von Spielen in Ordnern, die du nennst. Er schlägt sie in der Ludusavi-Datenbank nach (rund 2.700 Spiele, die es nicht auf Steam gibt, dazu alle, die es auch anderswo gibt).
- **Eigene Spiele:** Für alles, was keine Liste kennt, gibst du einen Namen ein und wählst die Ordner oder Dateien. Sichern und Zurückholen gehen wie bei jedem anderen Spiel. Ganze Laufwerke und Ordner wie Dokumente werden abgelehnt.
- **Registry-Spielstände sicher zurückholen:** Vor dem Zurückholen werden jetzt auch die vorhandenen Registry-Schlüssel gesichert, und die Rückfrage nennt die Schlüssel. Geschrieben werden nur Schlüssel, die die Datenbank diesem Spiel zuordnet, alles andere in einer Sicherung bleibt draußen. Ist ein Teil der Sicherung kaputt, wird gar nichts geändert.
- **Keine halben Werte mehr:** Unity-Spiele speichern manche Zahlen in einer ungewöhnlichen Form, die Sicherungen bisher in der Mitte abschnitten. Jetzt bleiben sie Byte für Byte erhalten. Neue Optionen: auch Schlüssel für alle Nutzer, neuere Werte behalten oder genau zurückholen, Größengrenze. Registry-Spielstände von Spielen, die unter Linux über Proton laufen, sind noch nicht dabei.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Behoben – Das Fenster stand still, obwohl nur der Hintergrund arbeitete
- **Free Packages:** Die Seite las Steams lange Paketliste immer wieder im Fenster selbst. Das passiert jetzt im Hintergrund und nur, wenn Steam die Liste geändert hat.
- **Inventar und Statistik:** Preise nach Gebühren werden einmal je Preis statt einmal je Zeile berechnet. Die Statistik wird neben dem Fenster gezählt.
- **Kein Spiel geht beim Update verloren:** Hatte Windows oder ein Aufräumprogramm den temporären Ordner geleert, konnten einzelne Spiele nicht an die neue Version übergeben werden. Der Ordner wird jetzt einfach neu angelegt.
- **Das Protokoll nennt den Schuldigen:** Antwortet das Fenster länger als 1,5 Sekunden nicht, steht im Protokoll auch, welcher andere Teil des Programms gerade beschäftigt war.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Behoben – „19 noch nicht geladen“, obwohl alles da war
- **Richtig gezählt:** Pakete aus dem Live-Datenstrom und Gratis-DLCs standen in der Liste, fehlten aber in der Zahl *Geladen*. Die Seite verlangte also nach Paketen, die kein Klick laden konnte. Jetzt zählt alles, was in der Liste steht, und es fehlt nur noch etwas, solange die Suche wirklich nicht fertig ist.
- ***ALLE laden* antwortet:** Während Pakete geholt wurden oder das Programm auf Steam wartete, zeigte ein Klick darauf gar nichts. Jetzt nennt eine kurze Meldung das Ergebnis.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Neu – Jedes Spiel bringt seine Gratis-DLCs mit
- **Erst das Spiel, direkt dahinter die DLCs:** Kommt ein Spiel dazu, fragt das Programm Steam, welche seiner DLCs gratis sind, und stellt sie als Nächste an. Das Basisspiel ist dann schon da, und „braucht das Basisspiel“ passiert bei ihnen nicht mehr.
- **Spiele, die du schon hast:** Sie werden im Hintergrund durchgesehen und nach 14 Tagen erneut. Funde stehen mit ihrer Zahl an Achievements in der Liste. Was Geld kostet, fliegt raus.
- **Gratis, aber nur über Steam:** Manche Gratis-DLCs haben im Web kein Paket, die kann nur Steam selbst hinzufügen. Sie stehen unter *Übersprungen*, ein Rechtsklick öffnet sie in Steam, und auf Wunsch macht das Programm das von selbst.
- **Du entscheidest:** Neun Optionen im neuen Kasten *Gratis-DLCs deiner Spiele*: welche Spiele, was nach vorn kommt, was ohne *Start* geholt wird, Meldungen und wie oft erneut geschaut wird.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Behoben – Hänger bei 244 von 1001: Der Rest gehört zu einem DLC
- **Der Lauf geht weiter:** Achievements eines DLCs, das nicht auf deinem Konto ist, schaltet Steam nicht frei, und das Programm klopfte trotzdem bei jedem einzelnen an. Jetzt fragt es Steam vorher, lässt sie aus, hakt das Spiel ab, sobald alles andere frei ist, und gibt den Platz dem nächsten. Auch vom Entwickler archivierte Achievements werden ausgelassen.
- **„Fehlende DLCs“:** Ein Knopf über der Achievement-Liste zeigt jedes solche DLC mit Spiel, Zahl der Achievements und Preis. Ein kostenloses öffnet sich mit einem Klick in Steam; von selbst kauft oder holt das Programm nie etwas.
- **Kommt von selbst zurück:** Sobald das DLC auf dem Konto ist, 10 Minuten nachdem du es in Steam geöffnet hast oder nach 7 Tagen ist das Spiel wieder offen. Alles ist einstellbar und abschaltbar.
- **Keine Pause nach einer Ablehnung:** Lehnt Steam ein Achievement ab, wartet das Programm vor dem nächsten nicht mehr.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Neu – Der Preisverlauf des ganzen Markts
- **„Preisverlauf des ganzen Markts“ (standardmäßig aus):** Lädt, was jeder der rund 460.000 Gegenstände gekostet hat, seit es ihn gibt: deine eigenen zuerst, langsam und ohne deine Anmeldung. Das braucht ungefähr sechs bis sieben Wochen Laufzeit und etwa ein halbes Gigabyte; beides rechnet das Programm vor dem Start aus. Es geht nach jedem Neustart weiter, lässt sich anhalten und wartet, solange dein Inventar oder die Marktliste lädt. Umfang, Reihenfolge, Zeitraum, Tempo und Größe sind einstellbar.
- **„Wie oft aktualisieren“:** Deine eigenen Gegenstände (täglich) und der ganze Markt (alle 7 Tage, vorher 30) haben jetzt je einen eigenen Abstand, von täglich bis jährlich oder nur von Hand. Bevor der ganze Markt jeden Tag geladen wird, warnt das Programm mit Zahlen: etwa 14 GB Download im Monat.
- **Einmal geladen, kostenlos fortgeschrieben:** Danach hängt jede Aktualisierung der Marktliste den neuen Preis an. Die Marktansicht hat eine 30-Tage-Spalte, und ein Diagramm öffnet sich, ohne Steam noch einmal zu fragen.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Geändert – Alle Cache-Einstellungen an einer Stelle
- **Alles unter Einstellungen → „Cache & Steam-Katalog“:** Die Optionen für Inventar, Verlauf, Marktpreise, Spielepakete, ProtonDB, Durchspielzeit, Erfolgsquoten, Familie, Ranglisten, Pings und Bilder lagen verstreut auf anderen Seiten und in anderen Fenstern. Sie sind hierher umgezogen, nach Themen sortiert; alle deine Werte bleiben, wie sie waren.
- **Schnell gefunden:** Knöpfe oben springen zu jedem Thema. „Einstellung suchen“ findet auch den Verlauf deiner Gegenstände, und ein Treffer führt direkt an die richtige Stelle.
- **Der Verlauf lässt sich leichter laden:** Neben seinen Optionen stehen Knöpfe, um ihn anzusehen, das Inventar jetzt zu lesen und Preisverläufe zu laden. An den alten Stellen bleibt ein Knopf, der zu den Cache-Einstellungen führt.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Behoben – Hänger beim Laden des Inventars
- **Kein Stillstand mehr:** Bei einem großen Inventar konnte das Fenster immer wieder sekundenlang stehen, während Preise oder Preisverläufe geladen wurden. Die Liste füllt sich in unserer Messung mit 1.137 Zeilen jetzt etwa 14-mal so schnell, und solange eine andere Seite offen ist, wird gar nichts gerechnet.
- **Der Steam-Markt sagt, warum er wartet:** Er pausiert, solange dein Inventar bei Steam nachfragt, zeigte aber nur „Frage Steam, welche Spiele einen Markt haben“. Jetzt steht dort, dass er wartet und nichts verloren geht.
- **Nach einem Neustart direkt weiter:** Er macht sofort an der gemerkten Stelle weiter, ohne die Spieleliste noch einmal abzufragen.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Klarere Einstellungen:** „Von selbst alles neu laden“ heißt jetzt „Automatisch aktualisieren“, beim Steam-Markt und bei den Spielepaketen. Beim Steam-Markt wird dabei nichts gelöscht. Auch „aus 1 Spielen“ ist Geschichte. Die Markt-Karte sagt außerdem, welches Spiel sie gerade liest: Sie beginnt mit Steam selbst.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Neu – Ein Logbuch fürs Inventar
- **Jeder Gegenstand hat einen Verlauf (standardmäßig aus):** Ist er an, notiert jedes Lesen des Inventars mit Datum und Uhrzeit, was neu, weg, mehr, weniger, teurer oder billiger ist. Gibt Steam das Inventar eines Spiels gerade nicht heraus, gilt es nicht als weg. Die Zeit vor dem Einschalten lässt sich nicht nachholen.
- **„Verlauf“:** Die neue Ansicht listet alle Änderungen auf; „Was an einem Tag da war“ zeigt, was du an einem beliebigen Tag hattest und was es damals wert war. Rechtsklick auf einen Gegenstand und „Anzahl und Preis im Verlauf“ zeigt sein Diagramm, die Liste und den Export als CSV.
- **Du bestimmst, wie lange:** 3, 7, 14 oder 30 Tage, 3 oder 6 Monate, 1 Jahr, alles oder eine eigene Anzahl Tage; für alle Gegenstände oder für einen einzelnen. Bei einer kürzeren Zeit wird gefragt, bevor ältere Einträge gelöscht werden. Das Inventar kann alle 24 Stunden von selbst gelesen werden, damit kein Tag fehlt.
- **Diagramme** für Preise und Wert bieten jetzt auch 3, 7 und 14 Tage und 6 Monate.

### Behoben – Ein seltener Absturz
- **Die Suche nach einem Hänger konnte selbst abstürzen lassen:** Seit v2.3.9 notiert das Protokoll, wo das Fenster festhing. Beim Nachsehen konnte ein halb gezeichneter Teil des Fensters zu lange am Leben bleiben, und das Programm konnte abstürzen. Jetzt liest es nur noch mit.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Behoben – Das Fenster wartete auf den Cache
- **Changelog ohne Pause:** Er lag schon immer im Cache, aber beim Öffnen musste das Fenster warten, bis ein anderer Programmteil eine große Liste fertig gespeichert hatte. Kurz nach dem Start konnte das Sekunden dauern. Jetzt wird er neben dem Fenster gelesen.
- **Lesen steht nicht mehr hinter dem Speichern an:** Das gilt für alle Listen im Cache, zum Beispiel Preise, Pakete und Bibliothek.
- **Das Log sagt, wo es hakte:** Antwortet das Fenster länger als 1,5 Sekunden nicht, steht im Log, was es gerade tat.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Neu – Das Inventar merkt sich alles
- **Inhalt und Preise bleiben:** Die Inventar-Seite öffnet sofort mit dem letzten Stand, auch ohne Internet oder Anmeldung. Alte Preise werden grau statt zu verschwinden. Verkauft wird nie nach einem alten Preis; vorher wird Steam neu gefragt.
- **„Preisverlauf“:** Rechtsklick auf einen Gegenstand zeigt sein Diagramm mit verkauften Stückzahlen, dazu gibt es eine Spalte für den 30-Tage-Trend und den Export als CSV. „Wertverlauf“ zeigt, was dein Inventar Tag für Tag wert war.
- **„Ganzer Markt“ (standardmäßig aus):** Legt rund 460.000 Gegenstände mit Preis und Angeboten in den Cache und macht sie durchsuchbar. Gefragt wird langsam und ohne deine Anmeldung, die Stelle wird gemerkt, anhalten geht jederzeit. Alle Grenzen sind einstellbar.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Behoben – Im Log aus dem Alltag gefunden
- **Eine Datei in Benutzung gilt nicht mehr als beschädigt:** Hielt ein Virenscanner oder ein Sync-Programm eine Einstellungsdatei kurz fest, nahm das Programm die ältere Sicherungskopie. Jetzt wartet es kurz und liest die Datei noch einmal.
- **Spiele, die Steam ablehnt:** Ohne Lizenz auf deinem Konto scheiterten sie in jedem Lauf als Fehler. Lehnt Steam ein Spiel zweimal ab, obwohl es online ist, bleibt es jetzt eine Zeit lang außen vor und wird später wieder gefragt.
- **Inventar und Markt:** Kennt die Steam Community deine Anmeldung nicht, zeigt die Inventar-Seite jetzt den Knopf, der dich dorthin bringt. Außerdem wartet das Programm nicht mehr immer wieder bis zu 20 Sekunden.
- **Event-Helfer:** Nach dem letzten Spiel der Liste gibt er Steam einen Moment, um den Sale-Gegenstand gutzuschreiben, bevor er für den Tag aufhört.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Geändert – Nur noch ein Fenster
- **Das klassische Fenster ist weg:** Es wurde mit Tkinter gezeichnet und ruckelte. Wer es benutzt hat, bekommt nach dem Update ohne Zutun das neue Fenster (Qt); Einstellungen und laufende Spiele bleiben. Zurück geht es über die älteren Versionen im Update-Fenster oder mit dem Abschieds-Release.
- **Jetzt auch im neuen Fenster:** Ein Knopf für den kostenlosen IsThereAnyDeal-Key, „32/32 voll“ in der Kopfzeile, ein Hinweis bei einem API-Key mit falscher Länge, eine Meldung, wenn das Speichern scheitert, und mehr Zeilen im Log.
- **Seltener Absturz direkt nach dem Start:** Der Speicher wird jetzt nur noch in dem Thread aufgeräumt, der das Fenster zeichnet, nie mitten im Zeichnen. Das war die wahrscheinlichste Ursache.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Behoben – Paketsuche
- **Alte Pakete verschwinden:** War der Paket-Katalog zum ersten Mal vollständig, konnte die Paketsuche weiter veraltete Pakete zeigen. Jetzt verschwinden sie sofort.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Behoben
- **Einstellungen im neuen Fenster:** Optionen unterhalb eines zugeklappten Blocks *Erweitert* verschwanden mit ihm, zum Beispiel die Cache-Tabelle. Sie sind wieder zu sehen.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Neu – Spielzeit-Liste filtern
- **Reiter über der Spielzeit-Liste:** *Alle*, *Offen*, *Fertig* und *Übersprungen*, jeweils mit der Zahl der Spiele, genau wie bei Achievements und Free Packages. Im klassischen und im neuen Fenster.
- **Immer live:** Ein Spiel, das sein Ziel erreicht, wandert von selbst von *Offen* nach *Fertig*. Die gewählte Reihenfolge bleibt, und Spielzeit und Achievements merken sich jeweils ihren eigenen Reiter.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Neu – PC-Beleuchtung in den Farben des Fensters
- **Tastatur, Maus, Lüfter und Arbeitsspeicher machen mit:** Sie zeigen dieselben wandernden Farben wie der farbige Umlauf des Fensters, im selben Takt. Ein langsamer Komet gleitet von Lampe zu Lampe, statt zu springen.
- **Zwei Wege, nichts zu installieren:** über OpenRGB, wenn du es schon nutzt (dort den „SDK Server“ einschalten), sonst über Windows Dynamic Lighting, das nur wirkt, solange das Fenster vorne ist.
- **Die alte Beleuchtung kommt zurück:** beim Ausschalten, beim Beenden und nach einem Absturz beim nächsten Start. Die Farben werden nie in den Speicher der Geräte geschrieben.
- **Ab Werk aus, mit vielen Optionen:** Effekt, Farben, Richtung, Tempo, Helligkeit, ein Licht durch alle Geräte oder eine ganze Runde auf jedem, nur solange Spiele laufen, und ein Haken für jedes Gerät. In beiden Fenstern.
- Experimentell: noch nicht mit echten RGB-Geräten getestet. Ob es bei dir klappt oder nicht, schreib uns bitte ein GitHub-Issue.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Verbessert – Das neue Fenster läuft flüssig
- **Designs und Seiten:** Ein neues Design friert das Fenster nicht mehr ein. Was du siehst, ändert sich sofort, der Rest folgt. Seiten und Menüs öffnen ohne langsame Animation, und große Gruppen von Einstellungen bauen sich nach und nach auf.
- **Umlauf-Licht:** Ein langsamer Komet gleitet jetzt gleichmäßig, statt zu ruckeln.
- **Listen:** Alle laufenden Spiele sind grün. Ein Klick ins Leere hebt die Markierung auf, und sie bleibt auf ihrem Spiel, wenn die Liste kürzer oder länger wird. Enter öffnet das markierte Spiel, das Spielmenü nennt eine fehlende Lizenz, und das Kopieren einer AppID wird bestätigt.
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Verbessert – Erst das Fenster, dann der Rest
- **Das Fenster hängt nach dem Start nicht mehr:** Die unsichtbare Einstellungsseite wurde bei jedem Start komplett aufgebaut und blockierte das Fenster, solange die Bibliothek gelesen wurde. Das passiert jetzt erst, wenn du die Seite öffnest. Im Test mit einer 8-Sekunden-Bibliothek sank der längste Hänger von 8 Sekunden auf eine halbe (Linux).
- **Schön der Reihe nach:** Laufende Spiele und die Übersicht kommen zuerst. Steam-Anmeldung, Steam-Katalog und Profil-Prüfung folgen einzeln danach. Die Bibliothek wartet auch nicht mehr bis zu 20 Sekunden auf den unsichtbaren Browser, der die Anmeldung erneuert. Unter „Allgemein“ (neues Fenster) oder „Extras“ (klassisches Fenster) kannst du *Alles auf einmal* wählen und die Pausen einstellen.
- **Behoben – Ein Start kurz vor einem Update ging verloren:** Wer auf Start drückte, während die Bibliothek noch gelesen wurde und das Programm für ein Update neu startete, stand danach ohne Lauf da. Jetzt startet ihn die neue Version. Nach einem Update wird die Bibliothek außerdem nur noch einmal statt zweimal gelesen.
- **Behoben – das geschlossene Fenster endet jetzt wirklich:** Auf einem PC blieb das Programm des klassischen Fensters nach dem Schließen unsichtbar zurück und hielt stundenlang 2 GB reserviert. Es endet jetzt direkt nach dem Speichern, so wie das neue Fenster.
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Verbessert – Ein Viertel des Speichers
- **Viel weniger RAM:** Mit dem ganzen Steam-Katalog (317.000 Apps) brauchte das Fenster 1.393 MB, jetzt sind es 331 MB (gemessen unter Linux).
- **Du entscheidest:** Unter „Cache & Steam-Katalog“ gibt es *Automatisch*, *Alles im RAM* und *Nur der aktive Teil* (210 MB im selben Test). *Automatisch* behält ab 24 GB eingebautem RAM alles; die Grenze und die Zahl der Apps, die bleiben, sind einstellbar. Mit *Nur der aktive Teil* dauert eine Store-Suche mit Filtern ein paar Sekunden.
- **Leichtere Spiel-Prozesse:** Der kleine Prozess jedes Spiels lädt die Einstellungen nicht mehr mit. Bei 32 Spielen gleichzeitig läppert sich das.
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Behoben
- **Neues Fenster und Server-Modus:** Wer den laufenden Server-Modus mit „Ja“ beenden wollte, bekam nur die Meldung, er sei beendet. Jetzt endet er wirklich.

## [2.0.1] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Behoben – Qt
- **Das neue Fenster (Qt) hängt viel seltener:** Arbeit im Hintergrund macht jetzt Platz, solange das Fenster zeichnet.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Neu – Jahresrückblick
- **Die Personalakte deines PCs:** Der Knopf *Jahresrückblick* auf der Statistikseite öffnet eine Akte mit fünf Blättern: Stechkarte, Schichten, Einsätze, Ehrungen, Zeugnis. Jedes Blatt lässt sich als Bild speichern.
- **Nur Belegtes:** Gezählt werden aufgezeichnete Läufe und die Freischaltzeiten von Steam. Geschätzt wird nichts, und es steht dabei, ab welchem Tag es Daten gibt. Beim ersten Start liest das Programm ältere Läufe aus seinem eigenen Protokoll. Bei mehreren Steam-Konten lässt es das weg, weil im Protokoll nicht steht, wem ein Lauf gehört.
- **Sechs Optionen:** Zum Beispiel die Anzahl der Spiele auf der Liste, Spielnamen verbergen oder nüchterne Sätze statt Augenzwinkern.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Behoben – Cache-Liste
- Ein Klick auf *Tag-Namen* oder *Workshop-Namen und -Versionen* in der Cache-Liste zeigt wieder, wofür der Cache da ist, statt gar nichts.
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Behoben – Das Fenster bleibt auf seinem Monitor
- **Nach einem Update im minimierten Zustand:** Ein kleines Fenster konnte danach auf dem Hauptmonitor aufgehen. Es kommt jetzt erst an seinen Platz und wird dann minimiert.
- **Verschoben oder versteckt:** Ein maximiertes Fenster, das mit Win + Umschalt + Pfeiltaste auf einen anderen Monitor verschoben wurde, öffnet sich beim nächsten Mal dort. Ein neben der Uhr verstecktes Fenster behält seinen letzten Platz.
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Behoben – Spielzeit wird nur einmal gezählt
- **Nach Stopp oder Pause:** Ein Lauf wird nicht mehr auf Stunden aufgeschlagen, die Steam schon aktualisiert hat. Vorher galten solche Spiele als fertig und fehlten beim nächsten Start, bis das Programm neu gestartet wurde.
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Geändert – Ein aufgeräumtes neues Fenster mit Zoom
- **Jede Aufgabe hat ihren eigenen Menüeintrag:** *Spielzeit*, *Achievements* und *Free Packages* stehen jetzt gleichberechtigt nebeneinander, sortiert unter *Idlen*, *Spiele* und *Auswertung*. Das Menü zeigt seine Namen und wie viele Spiele laufen.
- **Umschalten schaltet wirklich um:** Nach einem Klick auf *Achievements* bleibt nicht mehr die alte Spielzeit-Liste stehen, während das Programm beschäftigt ist. Die Suchfelder stehen wieder genau über ihren Spalten.
- **Zoom:** Listen größer oder kleiner machen mit den Knöpfen neben der Suche, Strg + Mausrad oder Strg + und Strg − (70–250 %). Auch das ganze Fenster lässt sich vergrößern (80–200 %, nach einem Neustart).
- **Einstellungen wie bei Windows:** kompakt, in der Mitte und in fünf Bereiche sortiert, statt über den ganzen Bildschirm gezogen. Updates haben eine eigene Seite.
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Neu – Zeilennummern in jeder Spieleliste
- **Zahlen ganz links:** Die Listen *Spielzeit* und *Achievements* zählen ihre Zeilen jetzt mit, so wie es Free Packages schon konnte: schlichte Zahlen, die beim Scrollen zeigen, an welcher Stelle der Liste du gerade bist. Nach jeder neuen Reihenfolge, jedem Reiter und jeder Suche beginnt die Zählung wieder bei 1.
- **Reine Orientierung:** Die Zahlen sortieren nichts, die Reihenfolge kommt weiterhin aus dem Auswahlmenü. Ein Klick auf „#“ ändert nichts, und das nutzlose Suchfeld darüber bei Free Packages ist weg.
- **Abschaltbar:** neue Option in den Einstellungen beider Fenster, gespeichert als `row_numbers` in der `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Behoben – Das neue Fenster läuft flüssig und zeigt seine Listen
- **Filter zeigen ihre Spiele wieder:** *Offen*, *Fertig* und die anderen Filter bei Achievements blieben beim Anklicken leer. Bei *Free Packages*, der Speicherverwaltung und dem Markt steckte derselbe Fehler. Ein Wechsel dauert jetzt wenige Hundertstelsekunden.
- **Scrollen neu gebaut:** eine einzige Gleitbewegung, die dem Rad sofort folgt und auch dann nicht länger dauert, wenn das Programm beschäftigt ist. Touchpads und frei drehende Räder gleiten ebenfalls. Zeilen werden einmal gezeichnet und dann nur noch verschoben.
- **Bilder sind schon da:** Gespeicherte Bilder der ganzen Bibliothek kommen nach dem Start in den Arbeitsspeicher. Fehlende werden nebenbei von Steam geholt.
- **Spielzeit und Achievements wechseln sofort,** und eine langsame Antwort von Steam nach einem fehlgeschlagenen Spiel hält das Fenster nicht mehr auf.
- **Einstellbar:** Gefühl beim Gleiten, gezeichnete Zeilen, Vorauslesen, Vorabladen und Speicher für Bilder (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` in `config.json`).
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Behoben – Kleine Fenster
- **Neues Fenster:** In einem schmalen Fenster gehen Knopfreihen in einer zweiten Zeile weiter, die Filterleiste klappt ein, und Spielnamen bleiben lesbar, statt auf drei Buchstaben zu schrumpfen.
- **Klassisches Fenster:** Die Statuszeile unten und die Knöpfe des SteamDB-Imports waren aus dem Bild geschoben und sind wieder zu sehen. Knopfreihen gehen in einer zweiten Zeile weiter, und die Filter der *Free Packages* klappen in einem niedrigen Fenster auf eine Zeile zusammen (ein Klick auf den Titel öffnet sie).
- **Kommandozeile und Server:** Geänderte Familien- und Ziel-Einstellungen werden auch bemerkt, während die Bibliothek lädt.
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Geändert – Neues Fenster (Qt)
- **Flüssig und modern:** Das Programm öffnet sich mit einem neuen Fenster. Listen scrollen flüssig und bleiben auf ganzen Zeilen stehen, und es sieht auf Windows, macOS und Linux gleich aus. Alle Seiten und alle Optionen sind umgezogen.
- **Designs und Farbumlauf:** fertige Designs oder eigene Farben, dazu ein farbiges Licht, das um das Fenster, die Karten oder die Tabelle läuft. Alles ist einstellbar und abschaltbar.
- **Kein Grafik-Overlay:** Das Fenster zeichnet ohne Direct3D und OpenGL, deshalb bleiben MSI Afterburner und RivaTuner draußen.
- **Das klassische Fenster bleibt vorerst:** *Klassisches Fenster* unten links startet das Programm damit neu, *Neues Fenster (Qt)* in dessen Einstellungen führt zurück. Laufende Spiele laufen weiter.
- **Gut zu wissen:** Der Download ist größer, weil Qt mitgeliefert wird. Wo das neue Fenster nicht aufgeht (zum Beispiel auf macOS vor 14), öffnet sich von selbst das klassische.
- **Behoben – nach einer Pause:** Hatte das Programm pausiert, weil du selbst gespielt hast, ein anderes Gerät aktiv war oder ein Zeitplan es so wollte, endeten die pausierten Spiele direkt nach dem Neustart wieder und fielen aus dem Lauf. Jetzt laufen sie weiter.
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Behoben – Neustart nach einem Update
- **Das Fenster ist sofort bedienbar:** Store-Katalog und Preisliste werden im Hintergrund gelesen. Vorher konnte das Programm nach dem Start rund zehn Sekunden „reagiert nicht“ zeigen.
- **Laufende Spiele erscheinen nicht mehr als gestoppt:** bis die neue Version sie übernommen hat, steht dort „wird übernommen“. *Start* bleibt so lange gesperrt, damit kein Spiel doppelt läuft.
- **Richtiger Monitor:** ein maximiertes Fenster öffnet sich auf dem Monitor, auf dem es war, nicht auf dem Hauptmonitor.
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Neu – Kommandozeile & Server-Modus
- **Tippen statt klicken:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` und mehr steuern das laufende Programm, mit `--json` und Rückgabewerten für Skripte.
- **Server-Modus:** `steam-idle serve` läuft ganz ohne Fenster, mit denselben Einstellungen, Zeitplänen, Pausen, Handy-Fernbedienung und KI-Zugang. Er wartet auf Steam, pausiert, wenn Steam weg ist, und beendet sich sauber.
- **Docker-Image:** `ghcr.io/rheinwolf/steam-idle-automation:server` mit Steam und einem Browserfenster zum Anmelden. Anmelden musst du dich selbst. Anmeldung und Idlen im Container sind noch nicht mit einem echten Konto getestet.
- **Einstellbar:** neue Einstellungsgruppe *Kommandozeile & Server-Modus* (`cli_*`, `server_*` in `config.json`). Achievements brauchen jedes Mal `--yes`.
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Behoben – Mausrad scrollte zwei Fenster gleichzeitig
- **Nur das Fenster unter der Maus scrollt:** War der Reiter *Einstellungen* offen, scrollte das Mausrad in einem zweiten Fenster (Savegames, Achievements, Listen, jeder Dialog) auch die Einstellungsseite dahinter mit. Die Seite hörte auf jedes Mausrad-Ereignis des ganzen Programms. Jetzt scrollt sie nur noch, wenn die Maus über ihr selbst steht; ein Textfeld oder eine Liste in der Seite, die noch scrollen kann, behält das Mausrad, und eine Auswahlliste oder ein Zahlenfeld verschiebt beim Wertwechsel nicht mehr die Seite.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Behoben – Fenster fror bei „Update suchen“ ein
- **Kein Einfrieren mehr:** Wenn Windows dem Programm das Schreiben in den eigenen Ordner verbietet (meist eine Installation für alle Benutzer unter „Programme“), fror *Update suchen* – und die automatische Prüfung alle 6 Stunden – das ganze Fenster ein, sobald eine neue Version gefunden wurde. Die Spiele liefen im Hintergrund weiter, bis das Programm geschlossen wurde. Ursache war der Schreibtest des eingebauten Updaters: Windows antwortet „Zugriff verweigert“, und Pythons Funktion für temporäre Dateien hält das für „Name schon vergeben“ und probiert den nächsten Namen – bis zu rund zwei Milliarden Mal. Der Test schreibt jetzt eine einzige Probedatei und antwortet sofort.
- **Wichtig für 1.3.8–1.4.3:** 1.4.4 einmal mit der `…-Windows-Setup.exe` von der Release-Seite installieren; das Update-Fenster der alten Version würde wieder einfrieren.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Neu – Das Programm spricht 17 Sprachen
- **15 neue Sprachen:** Französisch, Spanisch, Italienisch, Portugiesisch (Brasilien), Niederländisch, Polnisch, Russisch, Ukrainisch, Türkisch, Japanisch, Chinesisch (vereinfacht), Chinesisch (traditionell), Koreanisch, Arabisch und Hindi kommen zu Englisch und Deutsch dazu – alle rund 1.530 Texte des Programms, mit denselben Platzhaltern (ein Test prüft jeden einzelnen).
- **Folgt der Systemsprache:** *Einstellungen → Sprache* steht anfangs auf *Auto / System* (empfohlen). Das Programm nimmt dann die Windows-Anzeigesprache (unter macOS/Linux die System-Locale) und fällt auf Englisch zurück, wenn diese Sprache nicht zu den 17 gehört. Jede Sprache lässt sich auch von Hand wählen; `config.json` speichert sie als `language` (leer = automatisch). Ein Wechsel gilt nach einem Neustart, und das Programm sagt das auch.
- **Zahlen und Steam-Texte passen dazu:** Sprachen, die 1,5 schreiben, bekommen ein Dezimalkomma, und Steam-Seiten und Achievement-Namen werden in der gewählten Sprache abgefragt (Hindi nimmt Englisch, weil Steam kein Hindi hat).
- Arabisch wird von links nach rechts angezeigt, weil Tkinter kein Rechts-nach-links-Layout kennt. Das Flutter-Programm spricht weiterhin Englisch und Deutsch.
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Keine eigenen Änderungen – siehe das [gemeinsame Änderungsprotokoll](CHANGELOG.md).
- **Tests:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Neu – Ganzen Steam-Katalog cachen, Caches in eigenem Ordner
- **Ganzer Steam-Katalog (optional, standardmäßig aus):** *Einstellungen → Ganzen Steam-Katalog cachen* lädt die App-Liste und die Achievement-Zahlen **aller Apps auf Steam** (Web-API-Key + SteamID64) und macht die Steam-Profil-Prüfung („Steam lernt dieses Spiel noch kennen“) für jedes Spiel mit Achievements – deine eigenen Spiele zuerst. Ein neues Spiel ist dann schon bekannt, wenn es ankommt. Gespeichert, sortiert 0 bis ∞, in `steam_catalog.json`.
- **Aktualisieren oder neu erstellen:** *Katalog aktualisieren* fragt nur neue und geänderte Apps ab (auch automatisch einmal am Tag); *Katalog neu erstellen …* löscht nach einer Rückfrage `steam_catalog.json` und `profile_features_cache.json` und fängt bei null an. Die erste komplette Profil-Prüfung dauert etwa zwei Tage im Hintergrund (eine Store-Seite alle 2,5 Sekunden), danach kommen nur noch neue Spiele dazu.
- **Free Packages** nutzt die Achievement-Zahlen des Katalogs und fragt Steam dafür nicht mehr.
- **Cache-Ordner:** alle Caches liegen jetzt in einem eigenen Ordner, getrennt von Einstellungen und Fortschritt – Standard `<Datenordner>\cache`, in den Einstellungen frei wählbar. Vorhandene Caches ziehen einmal dorthin um, nichts wird überschrieben oder neu geladen; App-Updates fassen sie nie an. Beide Programme nutzen denselben Ordner (`config.json`-Schlüssel `cache_dir`).
- **Tests:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Neu – Native Windows-ARM64-Downloads
- **Windows ARM64:** neue Downloads für ARM-Laptops (z. B. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Das Fenster läuft als nativer ARM64-Code statt in Windows' x64-Emulation.
- **Steam-Teil bleibt x64:** Valve liefert die Steam-Bibliothek (`steam_api64.dll`) nur für x64, und ein ARM64-Programm kann sie nicht laden. Darum bleibt der kleine Worker pro Spiel x64 und läuft in Windows' Emulation, genau wie Steam selbst auf ARM-Laptops. Er steckt als `steam_worker_x64.exe` im ARM64-Download.
- **Updates bleiben ARM64:** die ARM64-Version aktualisiert sich nur auf ARM64-Dateien, die x64-Version nimmt sie nie.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Geändert – Jede JSON-Datei ist lesbar und sortiert
- **Sortiert von A bis Z und 0 bis unendlich:** jede Datendatei, die das Programm schreibt (Einstellungen, Erledigt-Listen, Steam-Profil-Prüfung, Store-Caches, Preise …), listet ihre Einträge jetzt in Lesereihenfolge: Namen alphabetisch, AppIDs nach Zahlenwert (9 vor 10 vor 100). Ein neu geprüftes Spiel wird an seinem Platz einsortiert statt unten angehängt.
- **Überall lesbar:** alle JSON-Dateien nutzen jetzt das lesbare Layout mit einem Eintrag pro Zeile, keine ist mehr eine endlose Zeile. Die Log-Datei bleibt, wie sie ist.
- **Reihenfolge mit Bedeutung bleibt:** Listen, deren Reihenfolge etwas bedeutet (Sammlungsregeln, Suchreihenfolge, Zeitverläufe), behalten sie. AppID-Listen (Ausschlussliste, zusätzliche AppIDs, Pausen-Ausnahmen) werden sortiert gespeichert.
- **In beiden Apps gleich:** Python und Flutter schreiben exakt dieselbe Datei. Vorhandene Dateien werden beim nächsten Speichern sortiert.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Neu – Jedes Release hat ein Package
- **Packages für jedes Release:** der Workflow *Record a deployment* prüft jetzt auch, ob die Version ihr Package auf ghcr.io hat. Fehlt es, baut er es einmal aus dem Tag dieser Version und veröffentlicht es. Gefehlt hat nur 0.0.3, alle anderen Releases hatten schon eins.
- **Deployments für jedes Release:** alle 111 Releases von 0.0.3 bis 1.1.4 sind jetzt als GitHub-Deployments mit Link auf ihre Release-Seite eingetragen.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Geändert – Windows-.exe-Dateien sehen für Microsoft Defender nicht mehr wie Schadsoftware aus
- **Eigener Bootloader:** Die KI-Erkennung von Microsoft Defender hielt die Portable von v1.1.4 für einen „Trojaner“ – ein Fehlalarm. Ursache ist der fertige PyInstaller-Bootloader (der kleine Entpacker am Anfang der .exe), den tausende Schadprogramme Byte für Byte teilen. Jedes Release baut seinen Bootloader jetzt selbst aus dem Quellcode, und eine Prüfung stoppt das Release, falls doch wieder der fertige drin ist.
- **Datei-Infos:** jede Windows-.exe nennt jetzt Hersteller (Rheinwolf), Produkt, Version und Copyright (Rechtsklick → *Eigenschaften* → *Details*).
- **FAQ:** was zu tun ist, wenn Defender oder ein anderer Virenscanner das Programm meldet.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Neu – Vollständiger Fahrplan, jedes Release wird ein Deployment
- **Fahrplan wieder vollständig:** der Fahrplan im README (Englisch und alle 16 Übersetzungen) listet wieder jede veröffentlichte Version, von 0.0.2 bis 1.1.4. Ein neuer Test sorgt dafür, dass keine Version ohne ihre Fahrplan-Zeile erscheinen kann.
- **Deployments:** jedes fertige Release wird jetzt als GitHub-Deployment (Umgebung *release*) mit Link auf seine Release-Seite eingetragen – erst wenn alle Dateien hochgeladen sind. Ältere Versionen lassen sich mit dem neuen Workflow *Record a deployment* nachtragen.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Neu – Steam-Profil-Prüfung: in den Einstellungen erklärt + neu starten
- **Die Einstellungen zeigen die Prüfung:** unter *Wie das Steam-Profil* sagt eine Live-Zeile, wie weit sie ist (z. B. *1.514 von 2.600 Spielen geprüft – läuft, höchstens noch etwa 45 Min.*; danach: wie viele zählen, wie viele Steam weglässt, wie viele keine Store-Seite haben), dazu eine verständliche Erklärung, warum die Zahl als Schätzung beginnt und Spiel für Spiel genau wird.
- **Prüfung neu starten …** (mit Rückfrage) löscht `profile_features_cache.json` komplett samt Sicherungskopie und prüft alle Spiele neu – für den Fall, dass die Zahl komisch aussieht oder die Prüfung mit Fehlern abgebrochen ist. Eine noch laufende Prüfung stoppt und kann die alte Datei nicht zurückschreiben.
- **Behoben – Steam-Profil-Zahl zu hoch:** Die Abkürzungen „mehr als 100 Achievements“ und „Steam-Sammelkarten“ galten als „zählt fürs Profil“ – bei älteren Spielen falsch („18+“: 5.000 Achievements, „Deuterium Wars“: Karten, beide lässt Steam weg). Jetzt wird die Store-Seite jedes Spiels gelesen; alte Caches vergessen ihre „zählt“-Antworten einmalig und prüfen sie neu.
- **Tests:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Neu – Neben der Uhr weiterlaufen + Fenster-Gedächtnis
- **Was das X tut:** *Einstellungen → Extras → X-Knopf des Fensters*: jedes Mal fragen, neben der Uhr weiterlaufen oder beenden. Die Frage hat *Auswahl merken*.
- **Symbol neben der Uhr (Infobereich):** Linksklick = kleine Übersicht in den Farben der App (Spielzeit, Achievements, Free Packages mit Status, Fortschrittsbalken, Zahlen und Restzeit), Doppelklick = Fenster öffnen, Rechtsklick = Menü mit Status, *Fenster öffnen*, Spielzeit/Achievements starten/stoppen und *Beenden*. Der Tooltip zeigt eine Kurzfassung. Optional versteckt auch der Minimieren-Knopf dort. Spricht direkt mit Windows, keine Zusatzpakete.
- **Fenster-Gedächtnis:** Monitor, Position, Größe und maximiert/Vollbild (**F11**) kommen beim nächsten Start wieder. Fehlt der Monitor, öffnet sich das Fenster auf dem Hauptmonitor statt irgendwo außerhalb.
- **Autostart *minimiert*** landet neben der Uhr, wenn das Symbol benutzt wird.
- **Tests:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Behoben – *Claude Desktop verbinden* mit neueren Claude-Desktop-Versionen
- **Wieder die richtige Datei:** Neuere Claude-Desktop-Versionen sind mit ihren Daten nach `%LOCALAPPDATA%\Claude-Data\claude_<id>\` umgezogen. Der Knopf schrieb noch in den alten Ordner, in dem nur ein Umzugs-Hinweis liegt – Claude hat das Programm deshalb nie gesehen. Jetzt findet er den neuen Ordner (direkt oder über den Hinweis) und schreibt dorthin; nach dem Umzug bleiben die alten Ordner unangetastet.
- **„Verbunden“ stimmt wieder:** Ein alter Eintrag in einem Ordner, den Claude nicht mehr liest, zählt nicht mehr als verbunden.
- 🔒 Weiterhin nur Dateien namens `claude_desktop_config.json`, in einem Ordner `Claude` oder in einem Ordner `claude_<id>` direkt in `Claude-Data`. Aus dem Hinweis wird nur der Ordnername übernommen, nie ein Pfad.
- **Tests:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Neu – KI-Assistenten (MCP)
- **KI-Assistenten (MCP):** Das Programm spricht **MCP** (Model Context Protocol), den offenen Standard, den Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio und viele mehr verstehen. Eine Schnittstelle für jede KI – keine braucht eine eigene.
- *Einstellungen → KI-Assistenten (MCP) → KI-Assistenten erlauben.* Auf **Claude Desktop verbinden** klicken – oder **Andere KI-Apps…**, deine App wählen und den angezeigten Text kopieren.
- **Immer (nur lesen):** Stand aller drei Modi mit Restzeit · die großen Listen (Tausende Spiele) nach Name, Status, Fortschritt, Stunden oder offenen Achievements durchsuchen · Statistik einer Liste · ein Spiel überall finden · das Protokoll (Geheimnisse gefiltert) · Ereignisse (Lauf fertig, Ziel erreicht, Pakete dazu) · dieses Handbuch in 17 Sprachen.
- **Nur mit *Steuern erlauben*:** Spielzeit, Achievements und Free Packages starten/stoppen · Bibliothek neu laden · Spiele gleichzeitig · ein Spiel starten/stoppen. Achievements brauchen zusätzlich dein *Ja* im Chat: Die KI muss vorher fragen.
- 🔒 Lauscht **nur auf 127.0.0.1** – nichts in deinem Netzwerk oder im Internet kommt heran. Braucht einen **eigenen Schlüssel** (nicht den Handy-Code). 10 falsche Schlüssel sperren für eine Minute. *Neuer Schlüssel* trennt Apps, die die URL nutzen; über `--mcp` verbundene Apps holen sich den Schlüssel selbst aus dem Programm. Gibt nie den Steam-Web-API-Schlüssel, Login-Cookies, den Handy-Code oder dessen Geheimnis heraus. Protokollzeilen werden gefiltert.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Neu – Achievement-Zählung wie das Steam-Profil
- **Zwei Zählungen, jede einzeln an- und abschaltbar:** *Ganze Bibliothek* zählt jedes Achievement jedes Spiels, das du besitzt (wie bisher). *Wie das Steam-Profil* lässt die Spiele weg, auf deren Store-Seite "Steam is learning about this game" steht – Steam zählt sie in den Achievement- und Abgeschlossen-Zahlen des Profils nicht mit, deshalb zeigte das Profil weniger. Beide Schalter stehen in den Einstellungen neben *Natürlich freischalten*; *Warum zwei Zahlen?* erklärt es ausführlich.
- **So findet die App es heraus:** Mehr als 100 Achievements oder Steam-Sammelkarten zählen immer; sonst wird die Store-Seite einmal gelesen (eine Seite alle 2 Sekunden, damit Steam nicht blockt) und in `profile_features_cache.json` gemerkt (von beiden Programmen gemeinsam genutzt).
- **Tests:** 9 neue Tests (`test_profile_features.py`), insgesamt 579.

## [1.0.8] – 2026-12-20

### Neu – Kombiniertes Ziel: Kaufspiele nach Preis, alles andere nach Spielzeit
- **Neue Ziel-Art *Kombiniert*:** Spiele mit Preis laufen bis zu ihrem Preis-pro-Stunde-Ziel (zum Beispiel 0,00 €/h), Gratisspiele, Gratis-Lizenzen, Apps, Tools und Spiele ohne Preis bis zur festen Ziel-Spielzeit – beides in einem Durchlauf.
- **Sicherer Start:** Solange die Preise noch laden, startet nichts; bei Ziel-Spielzeit 0 laufen nur Spiele mit Preis.
- **Ziel während des Laufs umstellen:** Wechselst du zwischen fester Spielzeit, endlos, Preis pro Stunde und kombiniert (oder änderst Stunden oder das €/h-Ziel), während Playtime läuft, fragt das Programm jetzt erst nach. Nach einem Ja wird die Warteschlange neu aufgebaut, und laufende Spiele, deren Restzeit sich ändert, starten sofort mit der neuen Restzeit neu – die schon gelaufene Zeit zählt.
- **Tests:** 6 neue Tests (`test_price_target.py`, `test_live_retarget.py`), insgesamt 570.

## [1.0.7] – 2026-12-20

### Neu – Gesamt-Restzeit für alle drei Modi
- **Eine Fertig-Zeit für alles:** Ein neuer Streifen *Gesamt-Restzeit (alle Modi)* oben in der Übersicht sagt dir, wie lange es dauert, bis Free Packages alles geholt hat, alle Achievements freigeschaltet sind und jedes Spiel seine Ziel-Stunden erreicht hat. Die Modi laufen gleichzeitig, deshalb ist das nicht die Summe der drei ETAs, sondern der Moment, in dem der langsamste Modus fertig ist – der *Engpass*, der direkt neben dem Datum steht.
- **Bewusst parallel gerechnet:** Geholte Spiele kommen im gemessenen Free-Packages-Tempo an, ein Spiel mit Achievements wird erst freigeschaltet und danach geidlet, Achievements und Playtime behalten ihre eigenen Grenzen und teilen sich Steams 32 Plätze. Dein Tagesrhythmus macht aus der Laufzeit ein echtes Datum. Läuft noch nichts, zeigt es eine Vorschau der angehakten Free-Packages-Schritte. Mit der Maus darüber siehst du die Rechnung Schritt für Schritt.
- **Tests:** 13 neue Tests (`test_total_eta.py`, Testfälle gemeinsam mit dem Flutter-Programm), insgesamt 564.

## [1.0.6] – 2026-12-20

### Geändert – Die Einstellungsseite nutzt die Breite großer Bildschirme
- **Bis zu drei Spalten:** In einem breiten Fenster (ab etwa 2100 px, z. B. ein 32-Zoll-Bildschirm im Vollbild) zeigt der Reiter Einstellungen seine Gruppen in drei Spalten, ab etwa 1300 px in zwei, darunter wie bisher in einer. Welche Gruppe in welcher Spalte steht, ist fest, damit nichts herumspringt.
- **Zeilen brechen um statt abgeschnitten zu werden:** Reihen aus Knöpfen und Feldern, die nicht mehr in eine schmalere Spalte passen, gehen in der nächsten Zeile weiter, und lange Hinweistexte brechen an der Spaltenbreite um.
- **Tests:** 3 neue Tests (`test_settings_layout.py`), insgesamt 551.

## [1.0.5] – 2026-12-19

### Behoben – „Session abgelaufen“, obwohl du eingeloggt warst
- **Kein falsches „Session abgelaufen“ mehr:** Nach rund 30 Paketen in wenigen Minuten hat Steam die nächsten auf seine Login-Seite umgeleitet – obwohl der Login selbst in Ordnung war (die Prüfung sagte jedes Mal *eingeloggt*). Die App hielt das für eine abgelaufene Session, erneuerte sie immer wieder und verlangte am Ende neue Cookies. Jetzt prüft sie den Login: eingeloggt, aber trotzdem zur Login-Seite geschickt = Steams Aktivierungslimit, also startet der normale Cooldown und die Session bleibt unangetastet.

### Geändert – Free Packages holt nur noch Pakete
- **Keine Automatik-Pipeline mehr:** *Start* bei Free Packages holt jetzt nur noch Pakete – mit Cooldown und, wenn eingeschaltet, der Dauerlauf-Schleife, die nach dem Cooldown die nächsten Pakete holt. Die Schalter *Bibliothek aktualisieren*, *Achievements freischalten* und *Spielzeit idlen* sind weg: Achievements und Spielzeit startest du in ihren eigenen Tabs, und Free Packages übernimmt sie nicht mehr. Alte Einstellungen werden automatisch ausgeschaltet.
- **Tests:** 7 neue Tests (`test_login_redirect_limit.py`, `test_claim_only.py`), insgesamt 548.

## [1.0.4] – 2026-12-19

### Behoben – Jedes Release enthält genau seine eigene Version
- **Release baut den richtigen Stand:** Jeder Build-Schritt eines Releases holt jetzt genau den Commit, der es gestartet hat. Vorher nahm er den Stand, auf den `main` beim Start gerade zeigte. Ein währenddessen gemergter Pull Request konnte so unter der vorigen Versionsnummer landen, oder eine Version fiel aus (v1.0.0 bekam so keine Downloads).
- **Tests:** 3 neue Tests (`test_release_workflow.py`), insgesamt 541.

## [1.0.3] – 2026-12-19

### Behoben – Pakete werden in der Reihenfolge der Liste geholt
- **Die sichtbare Spitze kommt zuerst dran:** Mit *Store-Suche: neueste* und der Liste nach Achievements sortiert holte die App die neuesten Titel (oft ohne bekannte Achievement-Zahl, also weit unten in der Liste), während sich oben in der Liste nichts bewegte. Jetzt holt sie Pakete genau in der Reihenfolge, die die Liste zeigt: Der oberste Titel wird geprüft, hinzugefügt und verschwindet aus *Offen*, dann rückt der nächste nach.
- **Tests:** 3 neue Tests (`test_claim_follows_view.py`), insgesamt 538.

## [1.0.2] – 2026-12-19

### Behoben – Absturzsicheres Speichern, beide Programme gleichzeitig
- **Keine verlorenen oder halb geschriebenen Dateien mehr:** Jede Datendatei (Einstellungen, fertige Spiele, Gratis-Paket-Verlauf, Caches, Zertifikat der Handy-Fernbedienung …) wird in eine temporäre Datei mit eindeutigem Namen geschrieben, geprüft und erst dann ausgetauscht. Absturz, Stromausfall oder volle Festplatte lassen die vorige Fassung stehen.
- **Automatische Reparatur:** Die letzte gute Fassung bleibt als `<Datei>.bak`. Eine beschädigte Datei wird beim Start daraus wiederhergestellt, die beschädigte bleibt als `<Datei>.corrupt`, und das Programm sagt Bescheid.
- **Python und Flutter gleichzeitig:** Beim Speichern werden nur die geänderten Einstellungen geschrieben, Änderungen des anderen Programms bleiben erhalten (gleiche Einstellung: das spätere Speichern gewinnt); Listen fertiger Spiele werden zusammengeführt.
- **Fehlgeschlagenes Speichern wird angezeigt:** Volle Festplatte oder fehlende Schreibrechte ergeben jetzt eine klare Meldung statt eines stillen Fehlers.
- **Mehr Geheimnisse im Log verborgen:** Token und Kopplungscode der Handy-Fernbedienung sowie der IsThereAnyDeal-Schlüssel werden ebenfalls maskiert.
- **Release nur mit grünen Tests:** Ein Release wird erst gebaut, wenn alle Python- und Flutter-Tests bestanden sind.
- **Doku:** README-Einleitung, Banner und Überschriften in allen 17 Sprachen korrigiert; die Wiki-Seite *Daten und Datenschutz* erklärt das sichere Speichern.
- **Tests:** 35 neue Tests (sicheres Speichern, Einstellungs-Kompatibilität mit dem Flutter-Programm über gemeinsame Testdaten, Oberflächentexte, Setup-AppIds), insgesamt 535.

## [1.0.1] – 2026-12-19

### Geändert – Design-Alpha: Liste der kopierten Dateien statt Kreisel
- **Design-Alpha-Setup – Live-Dateiliste:** Auf der Installieren-Seite zeigt das Design-Alpha-Setup jetzt jede gerade kopierte Datei in einer mitlaufenden Liste, mit Zähler (*123 Dateien kopiert*). Der kreisende Komet ist weg. Das normale Setup bleibt unverändert.
- **Tests:** Setup-Tests angepasst, insgesamt 500.

## [1.0.0] – 2026-12-19

### Behoben – Early Access wurde nicht erkannt, falscher Cooldown
- **Early Access wird jetzt erkannt:** 0.9.8 schrieb bei Idle Medieval Tavern noch „no free SubID“. Der Grund: Jede Steam-Store-Seite enthält eine Stilregel, die den Kaufkasten erwähnt – auch wenn die Seite gar keinen Kaufkasten hat –, und die Prüfung hielt das für einen. Jetzt zählt nur ein echter Kaufkasten, die Liste sagt also *Early Access ohne Kaufoption – wird nicht mehr an neue Spieler verkauft*. Weiß `/api/appdetails` nichts über eine App (aus dem Store genommene Spiele), wird zusätzlich die Store-Seite selbst gelesen statt „keine Store-Seite für dein Konto“.
- **Geschlossene Playtests:** Gridiron, NightSpawn und ähnliche Seiten bieten nur *Zugang anfordern* – die Liste sagt jetzt *geschlossener Playtest – nur über „Zugang anfordern“ auf der Store-Seite*.
- **Steam entscheidet über das Limit, nicht unser Zähler:** Der eigene Zähler (etwa 30 pro 90 Minuten) schätzt Steams Limit nur; manuelles Hinzufügen und die andere App können ihn vorauslaufen lassen (er zeigte 32/30, während Hinzufügen von Hand noch klappte). Sagt er „voll“, wird das nächste Paket trotzdem versucht: Nimmt Steam es an, entscheidet ab dann Steam, bis es selbst das Limit meldet – erst dann beginnt der Cooldown.
- **Tests:** 8 neue Tests (`test_store_page_reason_real.py`), insgesamt 500.

## [0.9.9] – 2026-12-19

### Geändert – Schlaueres Setup, optional neuer Look
- **Laufendes Programm wird zuerst beendet:** Vor der Installation prüft das Windows-Setup, ob das Programm aus seinem Installationsordner läuft, und fragt, ob es beendet werden soll. Es schließt es zuerst sanft (wie mit dem X, damit das Idlen sauber stoppt) und hart, wenn es nach 6 Sekunden noch läuft. Portable-Kopien an anderen Orten laufen weiter.
- **Desktop-Symbol beim Update:** Ein Update zeigt jetzt den Haken *Desktop-Symbol behalten*, gesetzt, wenn das Symbol auf deinem Desktop liegt. Nimmst du ihn weg, wird das Symbol gelöscht. Das Combo-Setup macht das für beide Programme.
- **Design-Alpha:** ein zusätzliches Setup `…-Setup-Design-Alpha.exe` im neuen dunklen Look (Hintergrundbild, Willkommensseite, Einblenden, Animation beim Installieren). Es installiert genau dasselbe Programm.
- **Tests:** 5 neue Setup-Tests (`test_combo_installer.py`), insgesamt 492; der Windows-Probelauf prüft jetzt auch das Beenden und das Symbol.

## [0.9.8] – 2026-12-19

### Geändert – Ein klarer Grund für jeden Titel ohne Gratis-Lizenz
- **Klare Gründe statt „keine freie SubID“:** Bietet eine Store-Seite nichts zum Hinzufügen, sagt die Liste jetzt warum: *kostet Geld (17,49€, -75%)* bei Spielen, die nur reduziert sind oder ein Gratis-Wochenende haben, *Early Access ohne Kaufoption – wird nicht mehr an neue Spieler verkauft*, *aus dem Verkauf genommen*, *noch nicht erschienen (demnächst)*, *nur über den Steam-Client spielbar* oder *keine Kaufoption auf der Store-Seite – entfernt oder in deiner Region nicht verkauft*. Bezahltitel landen in der Gruppe *kostet Geld* und werden nach einer Woche neu geprüft. Schon früher übersprungene Einträge behalten ihren alten Text, bis du *Übersprungene erneut versuchen* nutzt.
- **Tests:** 10 neue Tests (`test_no_free_sub_reason.py`), insgesamt 487.

## [0.9.7] – 2026-12-19

### Behoben – Zähler während der Suche, Fenster auf dem richtigen Monitor
- **Zähler während der Suche:** *Geladen / Gesamt* zeigt Steams Gesamtzahl mit einem *~*, bis alle Seiten geladen sind (Steam schätzt sie nur), und *offen* zählt nur schon geladene Titel – dieselbe Zahl wie im Reiter *Offen*, z. B. *10.530 offen · ~13.104 noch nicht geladen*. Vorher zählten noch nicht geladene Titel als offen (23.634 statt 10.530). Die Fortschrittszeile lautet *Geladen: 11.600 / ~24.704*.
- **Fenster öffnen auf dem richtigen Monitor:** Zusatzfenster (Neu-laden-Abfrage, Verlauf, Lizenzen aufräumen …) und Meldungen öffnen mittig über dem Programmfenster, auf demselben Monitor. Vorher setzte Windows sie oben links auf den Hauptmonitor – lief das Programm im Vollbild auf einem zweiten Monitor, sah das wie ein Absturz aus.
- **Tests:** 8 neue Tests (`test_dialog_place_and_counts.py`), insgesamt 477.

## [0.9.6] – 2026-12-19

### Geändert – Geschützte Achievements erneut versuchen
- **Knopf umgezogen:** *Geschützte erneut versuchen* steht nicht mehr zwischen den Achievements-Reitern, wo er wie ein eigener Reiter aussah. Er erscheint nur noch im Reiter *Geprüft – geschützt*, mit Abstand und ohne Zahl: *🔁 Erneut versuchen ▾* öffnet ein Menü mit *Alle geschützten Titel (n)*. Ein einzelner Titel kommt per Rechtsklick › *🔁 Diesen geschützten Titel erneut versuchen* zurück nach *Offen*.
- **Tests:** 4 neue Tests (`test_retry_protected_menu.py`), insgesamt 469.

## [0.9.5] – 2026-12-19

### Geändert – Free-Packages-Cache ist lesbar
- **Lesbare Cache-Dateien:** `free_cache.json` (Free-Packages-Suche) und `appdetails_cache.json` (Preise, Basisspiele) werden jetzt als ordentliche Liste gespeichert: eingerückt, ein Eintrag pro Zeile, statt einer endlos langen Zeile. Du kannst sie in jedem Texteditor öffnen und nach unten scrollen. Vorhandene Dateien werden beim nächsten Speichern lesbar (jede Suche oder *🔄 Neu laden*). Das Programm liest beide Formen.
- **Tests:** 3 neue Tests (`test_readable_json.py`), insgesamt 465.

## [0.9.4] – 2026-12-19

### Neu – Geschützte Achievements erneut versuchen, echtes Neu laden bei Free Packages, Markierung
- **Geschützte erneut versuchen:** Die Achievements-Reiter haben einen neuen Knopf *🔁 Geschützte erneut versuchen (n)*, wie *Übersprungene erneut versuchen* bei Free Packages. Er schickt jeden Titel aus *Geprüft – geschützt* zurück nach *Offen*, und der nächste Achievements-Lauf prüft ihn noch einmal gegen Steams aktuelle Liste. Achievements, die Steam als geschützt markiert (nur der Server darf sie vergeben), kann trotzdem kein Tool freischalten – ein neuer Versuch hilft, wenn ein Spiel aktualisiert wurde oder vorher etwas schiefging.
- **🔄 Neu laden fängt wirklich bei null an:** Eine kurze Abfrage fragt, was gelöscht werden soll: Such-Cache (Liste, Gesamtzahl, Achievement-Zahlen), App-Details-Cache (Preise, Basisspiele), automatisch Übersprungene (kostet Geld, Basisspiel fehlt, kein Gratis-Paket …) und auf Wunsch deine selbst Übersprungenen. Die Auswahl wird gemerkt. Schon hinzugefügte Titel bleiben immer. Die Zähler starten bei 0 und wachsen wieder, während der ganze Store durchsucht wird. *⚡ ALLE laden* behält dagegen alles und macht nur dort weiter, wo die letzte Suche aufgehört hat.
- **Markierung verschwindet:** Ein Klick irgendwo außerhalb einer Liste (darüber, auf einen Knopf, in eine andere Liste) oder auf eine leere Stelle der Liste hebt die markierte Zeile jetzt auf. Ein Eintrag aus dem Rechtsklick-Menü behält sie.
- **Update-Fehler werden wieder angezeigt:** Schlug das Herunterladen eines Updates fehl, zeigt das Fenster jetzt die Fehlermeldung, statt still abzustürzen.
- **Tests:** 12 neue Tests (`test_retry_protected_reload.py`), insgesamt 462.

## [0.9.3] – 2026-12-19

### Behoben – Free Packages: kostenlose Basisspiele, Spiele mit Preis, Erneut-versuchen-Knopf
- **Kostenloses Basisspiel zuerst:** Braucht ein DLC ein Basisspiel, das selbst kostenlos ist (Free-to-Play oder -100-%-Aktion), holt das Programm zuerst das Basisspiel und dann den DLC, statt den DLC für immer zu überspringen. Manche Free-to-Play-Spiele (z. B. *Simutrans*) lassen sich nur im Steam-Client hinzufügen – dann steht das beim DLC, und Rechtsklick › *Basisspiel in Steam hinzufügen (Client)* öffnet Steams Installationsfenster (einfach schließen, das Spiel bleibt in der Bibliothek).
- **Übersprungenes kommt von selbst zurück:** DLCs, die auf ein Basisspiel warten, stehen wieder unter *Offen*, sobald du das Basisspiel besitzt.
- **Spiele mit Preis werden nicht mehr versucht:** Steams „Gratis“-Suche listet auch Spiele im Gratis-Wochenende oder als Testversion (z. B. *Battlefield 6* für 17,49 €). Sie werden jetzt als *Kostet Geld* übersprungen, bevor das Programm überhaupt nach einer Lizenz sucht.
- **Erneut-versuchen-Knopf repariert:** *Übersprungene erneut versuchen ▾* öffnet ein Menü: alle übersprungenen Pakete (außer bereits vorhandenen und manuell übersprungenen) oder eine Art von Überspringen, jeweils mit Anzahl. Vorher holte er nur „abgelehnte“ Pakete zurück und schien deshalb nichts zu tun. „Kostet Geld“ wird nach einer Woche erneut geprüft.
- **Tests:** 13 neue Tests (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Behoben – DLC und Mods ohne Hauptspiel
- **Hauptspiel wird richtig erkannt:** Community-Mods (z. B. *Turok 2: Rok Match*) werden jetzt auch geprüft – Steams Store-Daten nennen für sie kein Hauptspiel, also liest das Programm es von der Store-Seite. Ist Steams App-Details-Dienst ausgelastet (etwa 200 Abfragen pro 5 Minuten), wird stattdessen die Store-Seite gefragt; ein DLC rutscht so nicht mehr durch.
- **Ein nacktes HTTP 500 ist kein „möglicher Cooldown“ mehr:** Steam lehnt ein DLC ohne Hauptspiel mit einem leeren HTTP 500 ab. Das Programm prüft dann sofort den Store; fehlt das Hauptspiel, wird das Paket dauerhaft übersprungen (*needs the base game … – Steam refused the claim*) und zählt nicht für die Cooldown-Vermutung. Schickt Steam einen eigenen Satz, wird er wörtlich angezeigt.
- **Übersprungen bleibt übersprungen:** Als übersprungen gespeicherte Pakete tauchen nach *Alle abgelehnten erneut versuchen* nicht mehr mit altem *Fehler*-Etikett oben im Reiter *Offen* auf. Das Holen eines einzelnen Pakets von Hand nutzt dieselben Prüfungen.
- **Tests:** 13 neue Tests (`test_dlc_base_game.py`), insgesamt 437.

## [0.9.1] – 2026-12-19

### Neu – Mit dem PC starten und nach einem Neustart weitermachen
- **Autostart:** *Einstellungen › Mit dem PC starten* legt einen Anmelde-Eintrag für diese Version an (Windows-Registry *Run*, Linux-Autostart-Ordner, macOS-LaunchAgent; ohne Administratorrechte). Optionen: *danach weiter idlen* (an) wartet, bis Steam läuft, plus eine Schonfrist (60 s, einstellbar) und startet Spielzeit und/oder Achievements neu, wenn sie vor dem Neustart liefen; *minimiert* (an). Der Stopp-Knopf löscht den Merkzettel (`resume.json`, von beiden Versionen geteilt), Fenster schließen nicht – ein Stromausfall oder ein Neustart durch Windows-Update beendet lange Idle-Läufe also nicht mehr.
- **Tests:** 13 neue Tests (`test_autostart.py`), insgesamt 424.

## [0.9.0] – 2026-12-19

### Doku – Vollständiges Wiki
- **12 Wiki-Seiten in 17 Sprachen:** Installation, Erste Schritte, Spielzeit, Erfolge, Free Packages, Extra-Werkzeuge, Handy-Fernbedienung, Einstellungs-Referenz (jede Einstellung mit Standardwert), Daten und Datenschutz, FAQ und Fehlerhilfe, Entwickler-Leitfaden.
- **Immer aktuell:** jede Änderung an einer Funktion oder Einstellung aktualisiert das Wiki im selben Pull Request; ein neuer Test (`tests/test_wiki.py`) prüft, dass jede Seite in allen Sprachen existiert und die Wiki-Links funktionieren.
- **Am Programm selbst ändert sich nichts.**

## [0.8.9] – 2026-12-19

### Behoben – Free Packages machen nach einem Internetausfall weiter
- **Keine falschen Fehler mehr:** Fällt das Internet aus, werden Pakete nicht mehr als Fehler abgehakt („store page network error“). Das Programm merkt, dass Steam gar nicht erreichbar ist, zeigt „📡 Kein Internet 0:12:34“ und wartet.
- **Macht selbst weiter:** Es prüft alle 10–60 Sekunden und macht mit demselben Paket weiter, sobald die Verbindung zurück ist; das Protokoll sagt, wann sie weg war und wann sie wiederkam. Ein Ausfall zählt nicht mehr als Ablehnung durch Steam und kann so weder einen falschen Cooldown auslösen noch gute Pakete automatisch überspringen.
- **Store-Scan:** Ein Ausfall verbraucht nicht mehr die Wiederholungsversuche des Scans – er pausiert und läuft an derselben Stelle weiter.
- **Tests:** 10 neue Tests (`test_offline_resume.py`), insgesamt 406.

## [0.8.8] – 2026-12-19

### Doku – Wiki vorerst zurückgenommen
- **Kam zu früh:** Das Wiki aus v0.8.7 ist vorübergehend wieder draußen, damit v0.8.9 zuerst kommen kann. In v0.9.0 kehrt es vollständig zurück.
- **Am Programm selbst ändert sich nichts.**

## [0.8.7] – 2026-12-19

### Doku – Vollständiges Wiki
- **12 Wiki-Seiten in 17 Sprachen:** Installation, Erste Schritte, Spielzeit, Erfolge, Free Packages, Extra-Werkzeuge, Handy-Fernbedienung, Einstellungs-Referenz (jede Einstellung mit Standardwert), Daten und Datenschutz, FAQ und Fehlerhilfe, Entwickler-Leitfaden.
- **Immer aktuell:** jede Änderung an einer Funktion oder Einstellung aktualisiert das Wiki im selben Pull Request; ein neuer Test (`tests/test_wiki.py`) prüft, dass jede Seite in allen Sprachen existiert und die Wiki-Links funktionieren.
- **Am Programm selbst ändert sich nichts.**

## [0.8.6] – 2026-12-19

### Doku – Community-Standards und Wiki
- **Community-Dateien:** neuer Verhaltenskodex, Anleitung zum Mitmachen, Sicherheitsrichtlinie (wie man Lücken vertraulich meldet), Barrierefreiheits-Erklärung und Hilfe-Seite – alle in 17 Sprachen.
- **GitHub-Vorlagen:** Formulare für Fehlermeldungen und Funktionswünsche, ein Link für private Sicherheitsmeldungen und eine Pull-Request-Checkliste.
- **Wiki:** Startseite, Installation und FAQ in 17 Sprachen; die Seiten liegen in `docs/wiki/` und werden bei jedem Push automatisch ins GitHub-Wiki übernommen.
- **Am Programm ändert sich nichts.**

## [0.8.5] – 2026-12-19

### Neu – Statistik-Dashboard
- **Neue Seite „Statistik“:** Titel, gespielt vs. nie gestartet, Gesamtspielzeit, Durchschnitt und Median pro gespieltem Spiel, ein Diagramm zur Verteilung der Spielzeit und deine meistgespielten Spiele. Achievements: freigeschaltet von gesamt, perfekte Spiele, angefangene Spiele und durchschnittlicher Fortschritt.
- **Kontowert wie bei SteamDB:** Wert deiner Bibliothek zum Normalpreis, aktuellen Preis und Tiefstpreis aller Zeiten (IsThereAnyDeal-Schlüssel), Wert der nie gespielten Spiele, dein Gesamt-Preis pro Stunde, wie viele Spiele schon auf 0,00 €/h runden und zwei Listen: teuerste Stunden und Spiele fast bei 0,00 €/h. *Preise laden* holt Store-Preise ohne API-Key; eigene Preise gewinnen immer.
- **Tests:** 6 neue Tests (`test_stats_dashboard.py`), insgesamt 396.

## [0.8.4] – 2026-12-19

### Sicherheit – Sicherere Updates und Handy-Fernbedienung
- **Geprüfte Updates:** Der eingebaute Updater lädt nur noch per HTTPS von GitHub, prüft die SHA-256-Prüfsumme, die GitHub für jede Release-Datei veröffentlicht, und lehnt eine Datei ab, die nicht passt – bevor das Setup mit Adminrechten startet. Downloads landen jetzt in einem frischen, eigenen Temp-Ordner, und ein Dateiname kann nicht mehr aus ihm herauszeigen.
- **Handy-Fernbedienung:** Fehlerantworten enthalten keinen internen Fehlertext mehr (er konnte Ordnernamen auf dem PC verraten), und die Liste falscher Code-Versuche ist begrenzt, damit viele ratende Adressen nicht den Speicher füllen.
- **Code-Scan geprüft:** Alle 118 Funde von GitHubs Code-Scanning (CodeQL) wurden durchgesehen. Es sind Fehlalarme: Die „unkontrollierten“ Pfade stammen aus deinen eigenen Einstellungen, Umgebungsvariablen, Tests und Build-Skripten, und Programme werden immer ohne Shell gestartet. Der eine Fund, bei dem sich Härten lohnte, ist behoben: Der Ort der Linux-AppImage zählt nur noch, wenn er wirklich auf eine `.AppImage`-Datei zeigt.
- **Tests:** 6 neue Tests für den Update-Download (falsche Prüfsumme, fremde Server, Umleitungen, unsichere Dateinamen).

## [0.8.3] – 2026-12-19

### Neu – Idle-Ziel „Preis pro Stunde“
- **Neues Ziel pro Spiel:** Statt einer festen Ziel-Spielzeit kann jedes Spiel laufen, bis sein Preis pro Stunde ein Ziel erreicht (Einstellungen › Ziel). Standard 0,00 €: Das Spiel läuft, bis Preis ÷ Stunden gerundet 0,00 € ergibt (unter 0,005 €), z. B. 0,49 € → 98 Std., 1,79 € → 358 Std. Eine optionale Obergrenze bremst teure Spiele, die sonst tausende Stunden bräuchten. Gratisspiele und Spiele ohne Preis bleiben außen vor.
- **Vier Preisquellen:** Steam-Normalpreis (Standard), aktueller Preis mit Sale, Steam-Tiefstpreis aller Zeiten (IsThereAnyDeal, braucht deinen eigenen kostenlosen Schlüssel; ohne gilt der Normalpreis) oder nur deine eigenen Preise. Store-Preise kommen ohne API-Key und werden einen Tag in `prices_cache.json` gespeichert.
- **Eigene Preise:** Rechtsklick aufs Spiel › *Eigenen Preis eintragen* oder CSV importieren (`AppID;Preis` oder `Name;Preis`). Ein eigener Preis gewinnt immer und liegt in `own_prices.json`, die beide Programme teilen. Die Übersicht zeigt das eigene Ziel jedes Spiels (z. B. 12,3 / 98).
- **Tests:** 8 neue Tests (`test_price_target.py`), insgesamt 384.

## [0.8.2] – 2026-12-19

### Sicherheit – Zertifikate aus geprüften Bibliotheken
- **Keine eigene Kryptografie mehr:** Schlüssel und Zertifikat der Handy-Fernbedienung erzeugt jetzt das Paket `cryptography` (OpenSSL) statt unserer eigenen Kurvenrechnung.
- **Für dich ändert sich nichts:** dieselben Dateien, gekoppelte Handys funktionieren weiter, der Fingerabdruck ändert sich nur, wenn ohnehin ein neues Zertifikat fällig ist.
- **Start aus dem Quellcode:** `start.bat` / `start.sh` installieren `cryptography` selbst, wenn es fehlt; ohne läuft die Fernbedienung unverschlüsselt und meldet das im Protokoll.
- **Tests:** Zertifikat-Tests neu geschrieben (mit OpenSSL geprüft), insgesamt 376.

## [0.8.1] – 2026-12-19

### Geändert – Klügere Zeitschätzung (ETA)
- **Free Packages in Stufen:** Die Schätzung teilt die offene Liste jetzt in erwartete Claims und schnelle Übersprünge (gelernt aus deinen Läufen) und startet bei Steams echtem Limit von etwa 30 Lizenzen pro 90 Minuten (≈ 20 pro Stunde) statt bei der eigenen Zähler-Einstellung. Danach übernimmt dein gemessenes Tempo; neue Tage zählen mehr als alte.
- **Tagesrhythmus:** Das Programm lernt, zu welchen Stunden es wirklich läuft. Die Fertig-Zeit ist jetzt ein echtes Kalenderdatum statt „wenn der PC nie schläft“.
- **Erklärung per Mauszeiger:** Zeig auf eine ETA-Kachel und du siehst jede Stufe: offene Pakete, erwartete Claims und Übersprünge, gemessenes Tempo, reine Laufzeit, deinen Rhythmus und eine realistische Spanne (von – bis).
- **Spielzeit & Achievements:** Während Free Packages läuft, zeigt die Kachel auch die Zeit inklusive der Spiele, die noch nachkommen. Achievements lernen Startzeit und Sekunden pro Achievement aus fertigen Spielen (ein winziges lineares Modell – ein künstliches Neuron).
- **Gemeinsame Lerndatei:** Beide Programme lesen und schreiben jetzt dieselbe `eta_stats.json` (Version 2) und behalten die Daten des anderen.
- **Tests:** 5 neue Tests, 376 insgesamt.

## [0.8.0] – 2026-12-19

### Neu – Optionales Bibliothek-Aufräumen, klügeres Gratis-Lizenzen-Aufräumen
- **Sammlungen aufräumen (optional):** Ein neuer Knopf in den Einstellungen legt zusätzliche Steam-Sammlungen nach Regeln an, die du ankreuzt: Haupt-Genre im Store, Spielzeit (nie / unter 1 h / 1–10 h / über 10 h), auf diesem PC installiert, Gratis-Lizenzen / Apps und 100 % Achievements. Von selbst passiert nichts. Deine eigenen Sammlungen und Sortierungen werden nie angefasst: Die App schreibt und entfernt nur Sammlungen, die sie selbst angelegt hat (erkennbar am Namens-Präfix). Steam muss geschlossen sein, vor jedem Schreiben wird ein Backup angelegt, und *Backup wiederherstellen* spielt es zurück.
- **Gratis-Lizenzen-Aufräumen weiß, was in einem Paket steckt:** neue Spalten *Art* (Spiel, Demo, DLC, Software, Sonstiges) und *Achievements*, aus dem Steam-Store gelesen und 30 Tage zwischengespeichert, dazu ein Filter nach Art, z. B. nur *Demo*.
- **Spiele mit Achievements sind geschützt:** *Spiele mit Achievements schützen* ist standardmäßig an. Solche Lizenzen sind ausgegraut, lassen sich nicht markieren und werden beim Entfernen ausgelassen – Gratisspiele mit Erfolgen bleiben, Demos können weg.
- **Tests:** 12 neue Tests (`test_collections_tidy.py, test_license_cleanup.py`), insgesamt 371.

## [0.7.9] – 2026-12-19

### Behoben – Stunden laufender Spiele zu hoch angezeigt
- **Stunden laufender Spiele:** Während ein Spiel idlete, hat die Übersicht die ganze Laufzeit auf Steams Zahl draufgerechnet. Die Bibliothek wird aber alle paar Minuten neu geladen, und Steams Zahl enthält schon einen Teil des Laufs – der Lauf wurde also doppelt gezählt. Ein Spiel zeigte z. B. 30,8 / 26 Std., hatte in Wahrheit aber 25,9 Std., und es sah so aus, als würde der Ziel-Stopp nicht greifen. Der Stopp selbst war immer richtig (jedes Spiel läuft nur bis Ziel + 6 Min.). Jetzt zeigt die Liste *Stunden beim Start + gelaufene Zeit* (Steams Zahl gewinnt nur, wenn sie höher ist).
- **Tests:** 3 neue Tests (`test_live_hours.py`), insgesamt 348.

## [0.7.8] – 2026-12-19

### Neu – Spielstand-Manager
- **Spielstände:** Ein neuer Knopf in den Einstellungen listet jedes Spiel mit Steam-Cloud-Spielständen auf diesem PC (Dateien, Größe, letzte Änderung). Einzelne oder alle Spiele lassen sich als ZIP-Dateien in einen frei wählbaren Sicherungsordner sichern, die neuesten N pro Spiel bleiben, und jede Sicherung lässt sich zurückspielen. Zum Umzug auf einen anderen PC den Sicherungsordner kopieren, dort auswählen und zurückspielen. Beide Apps nutzen dasselbe ZIP-Format.
- **Sicheres Zurückspielen:** Vor jedem Zurückspielen wird der aktuelle Stand zuerst gesichert (diese Sicherheitskopien werden nie aufgeräumt), Dateien, die nicht in der Sicherung sind, bleiben liegen, unsichere Pfade in einer ZIP werden abgelehnt, und die App warnt, wenn Steam noch läuft.
- **Behoben:** Der Knopf *Öffnen* neben dem Datenordner zeigte seit v0.7.6 den Text des Speicher-Knopfs.
- **Tests:** 12 neue Tests (`test_savegames.py`), insgesamt 345.

## [0.7.7] – 2026-12-19

### Sicherheit – Verschlüsselte Handy-Fernbedienung
- **HTTPS mit eigenem PC-Zertifikat:** Die Handy-Fernbedienung läuft jetzt verschlüsselt (TLS). Das Programm erstellt beim ersten Start sein eigenes Zertifikat; beide Programme teilen es (`remote_tls_cert.pem` neben `config.json`).
- **Pinning:** Der QR-Code enthält den Fingerabdruck des Zertifikats. Die Handy-App akzeptiert nur dieses Zertifikat, also kann niemand im selben WLAN mitlesen oder sich als dein PC ausgeben. *Einstellungen → Handy-Fernbedienung* zeigt den Fingerabdruck.
- **Neues Zertifikat – du entscheidest:** *nie*, *bei jedem Programmstart* (Standard) oder *alle X Tage/Wochen*. Gekoppelte Handys übernehmen das neue selbst, abgesichert durch ein Geheimnis aus dem QR-Code – kein neuer Scan nötig.
- **Browser:** Die Web-Fernbedienung warnt einmal pro Zertifikat (selbst erstellt, nicht von einer Zertifizierungsstelle); das ist normal. Die Verschlüsselung lässt sich ausschalten.
- **Tests:** 11 neue Tests, insgesamt 344.

## [0.7.6] – 2026-12-19

### Neu – Speicher und Installationen
- **Speicher & Installationen:** Ein neuer Knopf in den Einstellungen öffnet ein Fenster mit jedem Steam-Bibliotheksordner (freier Platz und Füllbalken), jedem installierten Spiel nach Größe mit „zuletzt gespielt“, einem Knopf *Ordner öffnen* und *In Steam deinstallieren* (das Deinstallieren macht Steam).
- **Reste:** Shader-Cache und Workshop-Dateien von Spielen, die nicht mehr installiert sind, dazu abgebrochene Downloads und Temp-Ordner, jeweils mit Größe. Markierte Reste wandern nur in den Papierkorb (Windows-Papierkorb, macOS-Papierkorb, Linux-Papierkorb) – nie endgültig gelöscht und nie ein Spielordner.
- **Tests:** 7 neue Tests (`test_storage.py`), insgesamt 333.

## [0.7.5] – 2026-12-19

### Neu – Wunschliste und Angebots-Alarm
- **Wunschliste:** Ein neuer Knopf *Wunschliste …* im Reiter Free Packages zeigt deine Steam-Wunschliste mit heutigen Preisen, Rabatten und dem Ende jedes Angebots – größter Rabatt zuerst. Doppelklick öffnet die Store-Seite.
- **Angebots-Alarm:** Mindest-Rabatt (Standard 50 %) und/oder Preisgrenze sowie den Prüf-Abstand (Stunden, 0 = aus) einstellen. Neue Angebote landen einmal pro Preis im Protokoll; endet ein Angebot, wird das Spiel vergessen, damit das nächste wieder gemeldet wird (`wishlist_alerts.json`). Klappt ohne Free-Packages-Login – die Wunschliste muss öffentlich sein oder ein Web-API-Key eingetragen.
- **Tests:** 8 neue Tests (`test_wishlist.py`), insgesamt 326.

## [0.7.4] – 2026-12-19

### Neu – Viele Steam-Keys auf einmal einlösen
- **Keys einlösen:** Ein neuer Knopf *Keys einlösen …* im Reiter Free Packages öffnet ein Fenster. Beliebigen Text einfügen (Mail, Bundle-Seite, Liste) – die App findet jeden Steam-Key darin und löst ihn mit dem Free-Packages-Login nacheinander mit ein paar Sekunden Abstand in deinem Konto ein.
- Jeder Key zeigt sein Ergebnis (eingelöst, schon im Besitz, ungültig, schon benutzt, Basisspiel fehlt, Region gesperrt …). Erreicht Steam sein Stundenlimit, hält die App an und der Rest bleibt *wartend*. Die Verlaufsdatei `keys_redeemed.json` speichert Keys nur gekürzt (`ABCDE-*****-*****`).
- **Tests:** 8 neue Tests (`test_key_redeem.py`), insgesamt 318.

## [0.7.3] – 2026-12-19

### Neu – Steams eigene steamclient64.dll
- **Steams eigene Bibliothek:** Neben der `steam_api64.dll` eines Spiels kann die App jetzt über die `steamclient64.dll` des Steam-Clients selbst mit Steam reden (wie Steam Achievement Manager). Sie passt immer zu deiner Steam-Version und braucht überhaupt kein installiertes Spiel.
- *Automatisch* (Standard) nimmt weiter die `steam_api64.dll` eines Spiels und wechselt nur zu Steams eigener Bibliothek, wenn keine gefunden wird. *Immer Steams eigene* (Einstellungen) nimmt sie jedes Mal.
- **Tests:** 8 neue Tests (`test_steamclient.py`), insgesamt 310.

## [0.7.2] – 2026-12-19

### Neu – Pause, wenn du selbst spielst
- **Pause, wenn du selbst spielst:** Alle 10 Sekunden schaut die App, welche Steam-Apps laufen (Windows-Registry, unter Linux registry.vdf). Läuft ein Spiel, das die App nicht selbst gestartet hat, pausieren Spielzeit, Achievements und Karten-Farmen – ihre Spiele stoppen, und abgebrochene kommen mit der schon gelaufenen Zeit wieder vorne in die Warteschlange.
- Ist dein Spiel etwa 20 Sekunden zu, geht alles von selbst weiter. Tools, die immer laufen (Wallpaper Engine, SteamVR, Redistributables, Linux-Runtimes), zählen nicht; weitere AppIDs kommen unter *Zählt nicht als Spielen*. Standardmäßig an, in den Einstellungen abschaltbar.
- **Tests:** 8 neue Tests (`test_play_detect.py`), insgesamt 302.

## [0.7.1] – 2026-12-19

### Neu – Sammelkarten farmen
- **Sammelkarten farmen:** Ein neuer Knopf *Sammelkarten* in der Spielzeit-Ansicht liest deine Abzeichen-Seite auf steamcommunity.com (mit dem Login aus dem Reiter Free Packages) und listet jedes Spiel, das noch Karten-Drops übrig hat – die mit den wenigsten zuerst.
- *Farmen starten* lässt bis zu N dieser Spiele gleichzeitig laufen (Standard 4), liest die Abzeichen-Seite alle paar Minuten neu (Standard 20), stoppt Spiele ohne Drops und startet die nächsten, bis keine Drops mehr übrig sind. Ausgeschlossene Spiele bleiben außen vor; das Farmen teilt sich Steams 32-Spiele-Grenze mit den anderen Modi.
- **Tests:** 10 neue Tests (`test_card_farming.py`), insgesamt 294.

## [0.7.0] – 2026-12-19

### Neu – Gratis-Lizenzen aufräumen
- **Gratis-Lizenzen aufräumen:** Ein neuer Knopf *Gratis-Lizenzen aufräumen …* im Reiter Free Packages listet die Gratis-Lizenzen in deinem Steam-Konto, die Steam entfernen lässt – dieselbe Liste wie Steam › Konto › Lizenzen –, mit Suche und dem Filter *nur die von dieser App eingesammelten*.
- Zeilen markieren, bestätigen, und sie werden nacheinander mit kurzer Pause entfernt. Von selbst wird nichts entfernt. Entfernte Pakete sammelt weder der Free-Packages-Lauf noch der Wächter wieder ein; zurückholen geht nur, solange ein Paket noch gratis ist.
- **Tests:** 6 neue Tests (`test_license_cleanup.py`), insgesamt 289.

## [0.6.9] – 2026-12-19

### Neu – Wächter für Gratis-Aktionen
- **Wächter:** Eine neue Zeile im Reiter Free Packages fragt den Steam Store alle paar Stunden (du wählst wie oft, 0 = aus), welche Kaufspiele gerade zu 100 % reduziert sind – gratis zum Behalten –, und sammelt die neuen von selbst ein, solange die App offen ist. Free-to-play-Titel bleiben draußen.
- Er hält dein Aktivierungs-Limit ein, überspringt, was du besitzt, schon eingesammelt oder übersprungen hast, und meldet die Funde nur, wenn automatisches Einsammeln aus ist oder du nicht angemeldet bist. *Jetzt prüfen* startet ihn sofort; die Zeile zeigt nächste und letzte Prüfung. Standardmäßig aus; beide Apps teilen sich die Datei free_watch.json.
- **Tests:** 7 neue Tests (`test_free_watch.py`), insgesamt 283.

## [0.6.8] – 2026-12-19

### Neu – Achievements natürlich freischalten
- **Natürlich freischalten:** Ein neuer Schalter in den Einstellungen schaltet die häufigsten Achievements zuerst frei – sortiert danach, wie viele Spieler weltweit sie haben –, damit sich dein Profil so füllt wie bei einem echten Spieler statt in der internen Reihenfolge des Spiels.
- **Zufällige Pausen:** Neben *Abstand* gibt es jetzt ein Feld *bis*. Ist es größer als der Abstand, ist jede Pause zwischen zwei Achievements zufällig lang, irgendwo dazwischen (z. B. 5–30 Minuten). Vorschau und Sicherheitsabfrage sagen das. Beides ist standardmäßig aus; das bisherige Verhalten bleibt gleich.
- **Tests:** 4 neue Tests (`test_natural_unlock.py`), insgesamt 276.

## [0.6.7] – 2026-12-19

### Neu – Achievement-Ansicht pro Spiel (einzelne Achievements freischalten oder sperren)
- **Rechtsklick auf ein Spiel → Achievements anzeigen:** Ein Fenster listet alle Achievements dieses Spiels mit Zustand, Beschreibung, deinem Freischalt-Datum und wie viele Spieler weltweit es haben. Mit Suche und Filter *Alle / Freigeschaltet / Gesperrt*. Die Texte kommen in der Sprache deines Steam-Clients.
- **Genau das freischalten oder wieder sperren, was du markierst** – mit Sicherheitsabfrage, sofort bei Steam gespeichert. Wieder sperren (wie im Steam Achievement Manager) löscht auch das Freischalt-Datum. Geschützte 🔒 Achievements (nur der Server des Spiels darf sie ändern) werden ausgelassen. Die automatischen Läufe fassen Achievements weiterhin nie von selbst an.
- **So funktioniert's:** Der Worker hat zwei neue Modi, `--list-achievements` und `--unlock` / `--lock` mit Achievement-Namen; Steam zeigt das Spiel beim Lesen oder Speichern ein paar Sekunden als laufend.
- **Tests:** 8 neue Tests (`test_achievement_view.py`), insgesamt 272.

## [0.6.6] – 2026-12-19

### Neu – Free Packages: nur Gratis-Aktionen, Demos wirklich aus
- **Nur Gratis-Aktionen (−100 %):** Ein neuer Filter lässt Spiele weg, die sowieso immer kostenlos sind (Free to Play), und behält nur zeitlich begrenzte Gratis-Aktionen – die, die du nach dem Aktivieren für immer behältst. Die App fragt dafür direkt vor dem Aktivieren im Steam Store nach (Antworten eine Woche gespeichert in `appdetails_cache.json`).
- **Demos wirklich aus:** Ist *Demos* ausgeschaltet, werden Demos, die durch Steams Suche rutschen, jetzt auch an ihren Store-Daten erkannt und weggelassen. Beide Filter blenden Pakete nur aus und speichern nichts als übersprungen; abschalten bringt alles zurück.
- **Tests:** 5 neue Tests (`test_cost_filter.py`), insgesamt 264.

## [0.6.4] – 2026-12-19

### Sicherheit – Steam-Login-Cookies in der Windows-Anmeldeinformationsverwaltung
- **Keine Cookies mehr im Klartext:** Unter Windows liegen die zwei Steam-Cookies für Free Packages (`sessionid`, `steamLoginSecure`) jetzt in der Windows-Anmeldeinformationsverwaltung (*Systemsteuerung › Anmeldeinformationsverwaltung › Windows-Anmeldeinformationen*, Eintrag `SteamIdleAutomation/FreePackagesCookies`), verschlüsselt mit deinem Windows-Login. In `config.json` stehen nur noch leere Felder – ein kopierter oder synchronisierter Datenordner trägt deinen Steam-Login also nicht mehr mit sich herum.
- **Automatisch umgezogen:** Cookies, die eine ältere Version in `config.json` hinterlassen hat, wandern beim nächsten Start dorthin und werden aus der Datei gelöscht. Beide Programme teilen sich den Eintrag, einmal einloggen reicht. *Cookies speichern* ausschalten löscht ihn. macOS und Linux verhalten sich vorerst wie bisher.
- **Tests:** 7 neue Tests (`test_credstore.py`), insgesamt 259.

## [0.6.3] – 2026-12-19

### Neu – Geschützte Achievements und Refund-Schutz
- **Geschützte Achievements werden übersprungen:** Manche Achievements kann nur der Server des Spiels vergeben (Steam Achievement Manager nennt sie *geschützt*). Die App liest sie aus Steams lokalem Cache (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), versucht sie nicht mehr freizuschalten und zählt ein Spiel als fertig, wenn nur noch geschützte übrig sind. Die Liste zeigt sie als `🔒 n`.
- **Refund-Schutz:** Steam erstattet ein Spiel bis 14 Tage nach dem Kauf, wenn es unter 2 Stunden gespielt wurde. Spiele, die die App zum ersten Mal sieht, bleiben jetzt unangetastet, bis 14 Tage vorbei oder 2 Stunden erreicht sind – Idlen frisst dir also nie die Erstattung weg. Die App merkt sich, wann sie jedes Spiel zuerst gesehen hat (`first_seen.json`, gemeinsam für beide Programme); beim allerersten Start gilt jedes Spiel als alt, es wird also nichts zurückgehalten. Gratis-Lizenzen zählen nicht, und von Hand starten geht weiterhin. Einstellung: *Refund-Schutz* (an), Tage und Stunden einstellbar.
- **Tests:** 8 neue Tests (`test_refund_protected.py`), insgesamt 252.

## [0.6.2] – 2026-12-19

### Neu – Free Packages: Prüfungen vor dem Aktivieren
- **Besitz direkt vom Steam-Konto:** Eine Anfrage an Steam (`/dynamicstore/userdata`) liefert alle Apps und Pakete, die du besitzt, dazu Wunschliste und Ignorierliste. Was du schon hast, wird gar nicht erst versucht. Einstellung: *Besitz vom Steam-Konto* (an).
- **Vorab-Prüfung:** Vor dem Aktivieren fragt die App im Steam Store nach, ob das Paket ein DLC oder Soundtrack ist, dessen Basisspiel dir fehlt, oder ob es für deinen Account keine Store-Seite gibt (Regionssperre, entfernt). Solche Pakete werden sofort übersprungen und mit Grund gespeichert, sie kosten also keine der ~30 Aktivierungen pro 90 Minuten. Antworten werden eine Woche gemerkt (`appdetails_cache.json`). Einstellung: *Vorab-Prüfung* (an).
- **Neue Filter:** *Ignorierte weglassen* (an) und *Nur Wunschliste* (aus). Sie blenden Pakete nur aus und speichern nichts als übersprungen; abschalten bringt alles zurück.
- **Tests:** 9 neue Tests (`test_store_userdata.py`), insgesamt 244.

## [0.6.1] – 2026-12-19

### Neu – Portable-Versionen für Linux und macOS
- **Linux-AppImage:** Jedes Release hat jetzt `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` und `…-linux-arm64-Portable.AppImage` – eine Datei, `chmod +x`, Doppelklick. Es wird nichts installiert; `.tar.gz` und `.deb` bleiben wie bisher.
- **macOS-Portable-ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` enthält dieselbe ad-hoc signierte `SteamIdleAutomation.app` wie die `.dmg` plus eine kurze *First Launch*-Anleitung. Entpacken, ablegen wo du willst, starten (beim ersten Mal: Rechtsklick → *Öffnen*).
- **Datenordner neben der AppImage:** Eine AppImage läuft aus einem temporären Ordner, der sich bei jedem Start ändert. Das Programm nimmt jetzt den Ordner, in dem die `.AppImage`-Datei liegt, als eigenen Ordner – *Datenordner → Neben dem Programm* und eine danebengelegte `libsteam_api.so` funktionieren also.
- **In jedem Pull Request geprüft:** Ein neuer Check baut und testet die AppImage (x86_64 + ARM64) und das macOS-ZIP. 4 neue Tests (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Behoben – Free Packages: Steams echtes Limit und klare Fehlermeldungen
- **Keine Login-Schleife mehr:** HTTP 403 von Steam heißt jetzt *dieses Paket ist für deinen Account gesperrt* (Regionssperre oder eingestellt), nicht *abgemeldet*. Vorher ließ ein einziges solches Paket (z. B. SubID 105502) die App den Login tausendfach erneuern. Zusätzlich stoppt eine Notbremse die Pipeline nach 3 Session-Erneuerungen innerhalb von 10 Minuten.
- **Steams echtes Limit:** etwa 30 Gratis-Lizenzen pro 90 Minuten, nicht 50 pro Stunde. Die App zählt ihre Aktivierungen selbst mit (gemeinsam für beide Programme) und pausiert von sich aus, bevor Steam ablehnt. Einstellungen: *Steam-Limit: max. Aktivierungen* und *pro (Min.)*, 0 = aus, frei einstellbar. Neuinstallationen starten mit 30 / 90; bestehende Installationen behalten 50 / 60, bis du es änderst.
- **Alle 84 Steam-Ergebniscodes:** jede Antwort wird zuerst nach ihrer Nummer einsortiert (im Besitz, Limit, Basisspiel fehlt, nicht erhältlich, vorübergehend, Account), und die Hinweis-Spalte zeigt Steams Meldung in der App-Sprache – wortwörtlich, wenn Steam eine Fehlerseite schickt. Pakete, die ein Basisspiel brauchen oder regionsgesperrt sind, werden sofort übersprungen statt wiederholt.
- **Kleineres Protokoll:** ab 10 MB wird die Logdatei in `.1` umbenannt (höchstens 3 alte Dateien bleiben).
- **Log-Grenzen frei wählbar (Reiter Log):** Log bei beliebiger Größe teilen oder nie, beliebig viele alte Teile behalten (0 = alle, der älteste geht zuerst). Ein Hinweis erklärt, dass ohne Teilen nichts automatisch gelöscht wird und nur „Datei leeren“ Platz schafft. „Datei leeren“ löscht jetzt auch die alten Teile; die Log-Stufe ist aus den Einstellungen in den Log-Reiter gewandert.
- **Tests:** 21 neue Tests (`test_claim_limits.py`), insgesamt 231.

## [0.5.9] – 2026-12-18

### Neu – ein Suchfeld in jeder Spalte
- **Suche pro Spalte:** jede Tabelle hat jetzt eine Reihe Suchfelder direkt bei den Spaltenköpfen – in *Name*, *AppID*, *Spielzeit*, *Status* … tippen, und nur passende Zeilen bleiben. Mehrere Felder wirken zusammen.
- **Kleine Suchsprache:** normaler Text (Groß-/Kleinschreibung und Wortreihenfolge egal), `!demo` blendet Treffer aus, `>20`, `<5`, `>=`, `<=`, `=` und `5..10` vergleichen die erste Zahl der Zelle (Stunden, %, Achievements), `a | b` findet beides. *Esc* leert ein Feld; aktive Felder sind hervorgehoben.
- **Wo:** die Bibliotheks-Tabelle (⏱ Spielzeit / 🏆 Achievements) und die 🎁-Free-Packages-Tabelle. Laufende Spiele aktualisieren sich weiter, während ein Filter gesetzt ist; die Spalte *#* behält die Position in der ganzen Liste.
- **Tests:** 10 neue Tests (`test_column_filter.py`), insgesamt 209.

## [0.5.8] – 2026-12-18

### Neu – Kombi-Setup für Windows
- **Ein Setup für beide Programme:** das neue `SteamIdleAutomation-v…-Combo-Setup.exe` installiert Python/Tkinter und Flutter/Dart in einem Rutsch. Jedes Programm behält eigenen Namen, Ordner, Startmenü-Eintrag, Deinstaller und Update-Prüfung – das Kombi-Setup startet nur die zwei normalen Setups still nacheinander.
- **Auch der Updater:** erneut gestartet aktualisiert es die schon installierten Programme im bisherigen Ordner und für dieselben Benutzer. Die Seite *Bereit* zeigt, was passiert, z. B. *Update 0.5.7 → 0.5.8* oder *neu installieren*.
- **Auswahl:** beide sind angehakt; Haken weg beim Programm, das du nicht willst. Desktop-Symbole und *Nach der Installation starten* sind optional.
- **Jedes Setup ist auch der Updater:** das Python/Tkinter- und das Flutter/Dart-Setup erkennen jetzt eine vorhandene Installation und fragen nur noch das Nötige – keine Lizenz-, Ordner-, Startmenü- oder Aufgaben-Seiten mehr. Sie behalten Ordner, Verknüpfungen und Installationsart, schließen das laufende Programm und zeigen *Update 0.5.7 → 0.5.8*, bevor sie an Ort und Stelle aktualisieren. Einstellungen und Fortschritt bleiben.
- **In jedem Pull Request geprüft:** ein Windows-Test baut das Kombi-Setup mit Platzhalter-Setups, führt es zweimal aus (Installation, Update) und prüft auf zwei getrennte Programme in zwei Ordnern.

## [0.5.7] – 2026-12-18

### Neu – Handy-Fernbedienung
- **Steuern vom Handy:** *Einstellungen → Handy-Fernbedienung*. Einschalten, QR-Code scannen, und der Browser des Handys zeigt die Übersicht: Fortschritt, Restzeit, laufende Spiele und Start/Stopp für ⏱ Spielzeit, 🏆 Achievements und 🎁 Free Packages.
- **Wie eine App auf dem Home-Bildschirm:** iPhone *Teilen → Zum Home-Bildschirm*, Android *App installieren*. Dunkler Steam-Look, Englisch und Deutsch.
- **Listen und einzelne Spiele:** Spielzeit, Achievements und Free Packages mit Suche und Filtern; ein Spiel per Tipp starten oder stoppen; Zahl paralleler Spiele ändern; Protokoll lesen.
- **Meldungen:** Lauf gestartet, fertig oder gestoppt, Spiel hat sein Ziel erreicht, Pakete hinzugefügt.
- **Sicher:** standardmäßig aus. Jede Anfrage braucht den 8-stelligen Kopplungscode; 10 falsche Codes sperren die Adresse für eine Minute; *Neuer Code* trennt alle Handys. Achievements starten erst nach einer Bestätigung am Handy. Unterwegs: Tailscale.
- **Eine Fernsteuerung für beide Programme:** Python/Tkinter und Flutter/Dart liefern dieselbe Seite und dieselbe API.
- **Vorbereitet für eine native App:** dokumentierte, versionierte API (`docs/REMOTE_API.md`) mit Fähigkeiten-Liste, Ereignis-Feed für Push-Meldungen und einem QR-Format, das eine App lesen kann.
- **Tests:** 13 neue Tests (`test_remote_server.py`), insgesamt 191.

## [0.5.6] – 2026-12-18

### Behoben – Eine Liste in Start-Reihenfolge und Reiter für Achievements
- **Keine versteckten Spiele beim Start:** Mit Ziel-Spielzeit entscheiden nur Steams echte Stunden, was fertig ist. Spiele aus `done.json` eines früheren Laufs wurden als offen angezeigt, beim Start aber still übersprungen (z. B. 30 Spiele mit 25,x von 26 Std.).
- **Eine Liste, von oben nach unten:** In ⏱ Spielzeit teilen sich laufende, wartende und offene Spiele eine Liste in der gewählten Reihenfolge. Ein laufendes Spiel springt nicht mehr in einen Block oben, es steht dort, wo seine Stunden es hinstellen, und wandert live nach oben.
- **Achievements-Reiter:** *Alle / Offen / Fertig / Geprüft – geschützt / Übersprungen* über der Tabelle, wie bei Free Packages. Sie ersetzen das Extra-Fenster *Liste anzeigen*.
- **Free Packages:** Der Link *Übersprungen* öffnet den Reiter *Übersprungen* statt eines Extra-Fensters; *Abgelehnte erneut versuchen* sitzt neben den Reitern.
- **Tests:** insgesamt 178.

## [0.5.5] – 2026-12-18

### Neu & behoben – Spielzeit-Reihenfolge und zuverlässiger Stopp am Ziel
- **Reihenfolge für ⏱ Spielzeit:** neues Feld *Reihenfolge* über der Tabelle: *wenigste Restzeit zuerst* (Standard – die Spiele, die dem Ziel am nächsten sind, starten zuerst), *meiste Restzeit zuerst*, *Name A → Z / Z → A* und *zufällig* (mit *Neu mischen*). Es sortiert Tabelle und Start-Warteschlange gleich und wird als `playtime_order` gespeichert.
- **Wartende Spiele in echter Start-Reihenfolge:** Die Tabelle zeigte sie nach Name sortiert, dadurch wirkten die nächsten Spiele zufällig. Das nächste Spiel steht jetzt immer oben.
- **Neue Spiele halten die Reihenfolge:** Spiele, die die automatische Aktualisierung findet, reihen sich in die gewählte Reihenfolge ein, statt hinten angehängt zu werden.
- **Nie über das Ziel hinaus:** Wartende Spiele bekommen bei jeder Aktualisierung ihre frische Spielzeit. Ein Spiel, das anderswo Spielzeit bekommen hat, startet nicht mehr mit seiner alten, zu langen Restzeit. Spiele, die das Ziel schon erreicht haben, fliegen raus und werden nie gestartet.
- **Tests:** 12 neue Tests (`test_playtime_order.py`), insgesamt 175.

## [0.5.4] – 2026-12-18

### Behoben – die ganze Bibliothek wird wieder gefunden (1.500+ Titel statt ~600)
- **Neues Steam-Cache-Format:** Aktuelle Steam-Clients speichern die lokale App-Liste nicht mehr in einer Datei (`appcache/appinfo.vdf`), sondern in 256 kleinen Dateien (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Die App kannte dieses Format nicht, fand keine lokalen Titel und zeigte nur, was die Steam Web API liefert (rund 600 gekaufte und gespielte Spiele). Free-Lizenzen, ungespielte Free-to-play-Spiele, Tools und Software aus dem lokalen Steam-Client sind wieder da.
- Ältere Steam-Clients mit der einzelnen Datei funktionieren weiterhin.
- **Tests:** 2 neue Tests, insgesamt 163.

## [0.5.3] – 2026-12-18

### Neu – eigenes Programm mit eigenem Namen, eigenem Änderungsprotokoll und Update-Prüfung
- **Klarer Name überall:** Fenstertitel, Windows *Apps & Features*, Startmenü und Desktop-Verknüpfung heißen jetzt *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Alte Verknüpfungen „(Python)“ werden beim Update ersetzt.
- **Eigenes Änderungsprotokoll:** diese Datei. Das Flutter/Dart-Programm hat ein eigenes (`CHANGELOG-Flutter.md`).
- **Update-Prüfung:** Beim Start sucht die App nach einem neueren Release und zeigt nur die Änderungen dieses Programms. *Jetzt aktualisieren* lädt das eigene Setup und startet es; Portable-Kopien öffnen die Download-Seite. Einstellungen: *Beim Start nach einer neuen Version suchen* und *Jetzt nach Updates suchen*.
- **Neue Dateinamen:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests:** 7 neue Tests (`test_updater.py`), 161 insgesamt.

## [0.5.2] – 2026-12-16

### Behoben – saubere Windows-Pakete, echte Trophäen-Zahlen und die richtige Versionsnummer
- **Python und Flutter überschreiben sich nicht mehr:** Beide Windows-Installer nutzten dieselbe AppId, denselben Ordner und denselben Verknüpfungsnamen. Wer den einen installierte, ersetzte den anderen, und die Verknüpfung konnte die falsche App starten. Die Python-Ausgabe hat jetzt eine eigene AppId, einen eigenen Ordner und die Verknüpfung *Steam Idle Automation (Python)*; die Flutter-Ausgabe installiert sich als *Steam Idle Automation (Flutter)* und räumt alte Python-Reste aus ihrem Ordner.
- **Klare Dateinamen:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` und `…-Python-Portable.exe`.
- **Trophäen-Zahlen laden für die ganze Bibliothek:** Die Flutter-App fragte Steam für jedes Spiel einzeln (rund 1.800 Anfragen gleichzeitig); Steam bremste die meisten aus, und diese Spiele blieben auf *offen (?)*. Jetzt fragt sie wie die Python-App 100 Spiele pro Anfrage ab, wiederholt gebremste Anfragen mit Pause, und Spiele ohne Achievements (Dedicated Server, Tools) werden als solche erkannt.
- **Richtige Version überall:** Fenstertitel und Seitenleiste zeigten fest *v2.2* / *v2.3*; die Version kommt jetzt aus einer einzigen Stelle.
- **Tests:** 2 neue Flutter-Tests (`ach_counts_test.dart`), insgesamt 43.

## [0.5.0] – 2026-12-15

### Neu – Python-App: Listen-Sortierung, Status-Reiter und klickbare Kacheln bei Free Packages
- **Listen-Sortierung** mit denselben 8 Möglichkeiten wie in der Flutter-App: Achievements (meiste/wenigste zuerst), Name A–Z / Z–A, AppID (neueste/älteste zuerst), Status und Zufall. Sie sortiert nur das schon Geladene um – kein neuer Store-Scan.
- **Status-Reiter** über der Free-Packages-Tabelle: *Alle*, *Offen*, *Hinzugefügt* und *Übersprungen*, jeweils mit Anzahl.
- **Klickbare Kacheln:** *Treffer* zeigt alle, *Hinzugefügt* springt zu den hinzugefügten, *Restzeit* zu den offenen.
- **Eigene Store-Scan-Reihenfolge** (Relevanz, Neueste, Beste Bewertungen), gespeichert als `free_store_sort_by`. Alte Einstellungen werden automatisch übernommen, damit beide Apps `free_sort_by` gleich verstehen (Listen-Sortierung).
- **Speichern behält Einstellungen der anderen App:** Die Python-App wirft beim Speichern der `config.json` keine Schlüssel mehr weg, die nur die Flutter-App kennt.
- **Tests:** 8 neue Tests (`test_free_view.py`), insgesamt 154 Python-Tests.

## [0.4.1] – 2026-12-14

### Behoben
- **Durchklicken auf maximiertes Fenster dahinter beim Schließen (X) unter Windows 10/11 HiDPI & Multi-Monitor (`src/steam_idle/app.py`):**
  - Natives Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)`) vor `tk.Tk()` aktiviert und Fenstergröße sowie Tabellen-Zeilenhöhen sauber per `get_ui_scale()` skaliert. Dadurch wird der bekannte Windows-10/11-Hit-Test-Fehler bei gemischter Skalierung (z. B. 125 % + 100 %) behoben, bei dem ein Klick auf das **X** oben rechts das maximierte Fenster dahinter (z. B. den Browser) schließen konnte – zusätzlich wird die Oberfläche auf 4K/HiDPI-Displays gestochen scharf.
  - Re-Entry-Schutz (`_closing`) und um 50 ms verzögertes `root.destroy()` in `on_close()`, damit Windows den `WM_NCLBUTTONUP`-/Schließen-Zyklus sicher auf unserem Fenster abschließt, bevor das Fenster verschwindet.

## [0.4.0] – 2026-12-14

### Neu & verbessert
- **Echtzeit-Übergabe von Free Packages direkt an Spielzeit & Achievements (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Jedes erfolgreich hinzugefügte Paket aus dem **🎁 Free Packages**-Thread (Endlos-Pipeline, Cooldown-Frühprüfung oder Einzel-Hinzufügen per Rechtsklick) wird jetzt **sofort in Echtzeit (0 ms)** direkt in `self.games` sowie in beide Übersichtslisten (**⏱ Spielzeit** und **🏆 Achievements**), KPI-Zähler und ETAs übernommen – auch wenn beide Modi pausiert/idle sind, ohne auf manuelles Neuladen oder den Steam-Web-API-Cache zu warten.
  - Laufende **⏱ Spielzeit**- und **🏆 Achievements**-Scheduler erhalten das neue Spiel direkt in ihre Live-Warteschlange (inklusive aktiver Achievement-Sortierung); Scheduler im **⏸ Standby** wachen nach einer kurzen 2,5-Sekunden-Lizenz-Wartezeit automatisch auf, damit der lokale Steam-Client die neue Lizenz vor `SteamAPI_Init` empfangen hat.
  - `_merge_live_library()` schützt frisch in Echtzeit übergebene Spiele gegen verzögerte Steam-Web-API-Antworten, sodass kein neu hinzugefügtes Spiel wieder verschwindet; reine SubID-Importe planen automatisch eine Hintergrund-Aktualisierung ein.

## [0.3.9] – 2026-12-14

### Hinzugefügt & Verbessert
- **Dunkle Windows-10/11-Titelleiste (auch bei Fokusverlust) (`src/steam_idle/app.py`):** Native Windows-DWM-Attribute (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, Text- & Rahmenfarbe) für Hauptfenster und alle Dialoge – der obere Fensterrand wird beim Wegklicken nicht mehr weiß.
- **Saubere Dropdown-Auswahl ohne hängende Markierung (`src/steam_idle/app.py`):** `TCombobox`-Auswahlfarben ans dunkle Theme angepasst und Textmarkierung nach Auswahl automatisch entfernt.
- **Einzelnes Spiel / Paket direkt starten & hinzufügen in allen 3 Modi (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):** Rechtsklick unter **⏱ Spielzeit** (*▶ Dieses Spiel jetzt idlen*), **🏆 Achievements** (*🏆 Achievements für dieses Spiel jetzt freischalten* – startet sofort oder drängelt sich ganz nach vorne) und **🎁 Free Packages** (*➕ Paket jetzt einzeln hinzufügen*).

## [0.3.8] – 2026-12-14

### Hinzugefügt – Erstes stabiles Cross-Platform-Release (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 & ARM64)
- **Volle Unterstützung für macOS Apple Silicon (ARM64) & Linux (x86_64 + ARM64):**
  - **Plattformübergreifende Steamworks-Suche (`src/steam_idle/steamworks.py`):** Findet und validiert automatisch die passende Steamworks-Bibliothek – **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (inkl. `.app`- & Unity-`.bundle`-Strukturen) sowie **Linux** ELF64 (`x86_64` & `aarch64`) `libsteam_api.so`.
  - **Steam-Ordner, Speicherorte, Cleanup & Login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** Erkennt Steam automatisch unter **macOS** (`~/Library/Application Support/Steam`) und **Linux** (nativ, **Flatpak** & **Snap**), nutzt native OS-Konfigurationspfade, unterstützt **Steam neu starten** auch unter macOS/Linux und bereinigt isolierte Mini-Browser-Prozesse plattformübergreifend.
  - **macOS- & Linux-UI-Feinschliff (`virtual_table.py`, `app.py`, `start.sh`):** Nativer macOS-Rechtsklick (`<Button-2>` / `Ctrl+Klick`), flüssiges macOS-Trackpad- & Linux-X11-Scrollen, passende Systemschriften, PNG-Fenstericon sowie `start.sh`.
- **Automatisiertes Multi-Plattform-Packaging & 4-OS-CI (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/`):**
  - Generiert `icon.ico`, `icon.png` und Apple `icon.icns` (reines stdlib) und veröffentlicht bei jedem Release **8 Assets** über 4 native GitHub-Actions-Runner: Windows (`.exe` Portable & Setup), macOS ARM64 (`.dmg` mit ad-hoc signierter `.app`), Linux x86_64 & ARM64 (`.tar.gz` inkl. `install.sh` + `.deb`), Source-ZIP und GHCR-Package.

## [0.3.7] – 2026-12-14

### Behoben
- **Achievements-Tabelle & Start-Warteschlange stimmen jetzt 1:1 überein (kein Umspringen beim Starten) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Bisher wurden Spiele, die bereits in `achievements_done.json` standen, aber noch servergeschützte oder DLC-Erfolge übrig hatten (z. B. `244 / 1001`), vor dem Start weiter als **`○ offen`** ganz oben angezeigt – beim Starten übersprang der Scheduler sie dann, wodurch die Liste plötzlich auf andere Spiele sprang und bei Stopp wieder zurücksprang.
  - Diese bereits geprüften Titel erhalten nun den eigenen Status **`✔ geprüft (geschützt)`** (`ROW_CHECKED`) unterhalb der echt offenen Spiele, sodass Übersicht, KPI-Zähler und Start-Reihenfolge exakt übereinstimmen.
- **Rechtsklick-Kontextmenü in der Bibliotheks-Übersicht (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Per Rechtsklick auf ein geprüftes/fertiges Spiel unter **🏆 Achievements** lässt sich **↻ Erneut für Achievements prüfen** auswählen (entfernt es aus `achievements_done.json` und reiht es bei laufendem Scheduler sofort live wieder ein), zusätzlich zu **🌐 Steam-Store-Seite öffnen** und **📋 AppID kopieren**.

## [0.3.6] – 2026-12-14

### Hinzugefügt
- **Einstellbare Reihenfolge für Achievements-Übersicht & Freischaltung (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Neues **Reihenfolge**-Dropdown direkt über der **🏆 Achievements**-Tabelle (und synchronisiert in **Einstellungen → Extras**), dauerhaft als `achievements_order` in `config.json` gespeichert, mit **7 Sortiermodi**:
    - **📈 Fortschritt (fast fertig zuerst)** *(Standard)*
    - **🏆 Meiste Erfolge zuerst (meiste → wenigste)** – meiste Trophäen pro Spiel absteigend
    - **🏆 Wenigste Erfolge zuerst (wenigste → meiste)**
    - **🎯 Meiste offene Erfolge zuerst**
    - **🔤 Name (A → Z)** und **🔤 Name (Z → A)**
    - **🎲 Zufällig** – stabil ohne Flackern beim Aktualisieren, inkl. eigenem **🔀 Neu mischen**-Button
  - **Live-Umsortierung & exakte Synchronisation:** Eine Änderung (oder Klick auf **🔀 Neu mischen**) aktualisiert sofort Übersichtstabelle, Warteschlangen-Vorschau und eine **bereits laufende** Achievements-Warteschlange (`Scheduler.reorder_pending`), ohne laufende Spiele zu unterbrechen; neu erkannte Spiele sortieren sich automatisch an der passenden Stelle ein.

## [0.3.5] – 2026-12-14

### Behoben
- **Fehlgeschlagene Zufalls- & Cooldown-Probes kehren sofort auf ihren Originalplatz zurück (keine hängenden grünen Zeilen mehr) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Bisher setzten fehlgeschlagene Zufalls-Kontrolltests in `run_deep_sanity_probe()` den Status auf `CLAIM_CLAIMING` (grün oben angepinnt) und räumten ihn bei Fehlschlag nicht wieder auf, sodass sich abgelehnte Zufalls-Probes dauerhaft oben in der Liste stapelten.
  - Fehlgeschlagene Zufalls-Kontrolltests (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) sowie fehlgeschlagene Hintergrund-Cooldown-Probes setzen ihren Status jetzt sofort auf `waiting` zurück und springen wieder exakt an ihren ursprünglichen sortierten Platz (`○ Wartet`).
  - Eine Race-Condition zwischen Worker- und UI-Thread in `_upsert_free_row(..., update_state=False)` wurde behoben, und beim Neustart nach Cooldown oder Stoppen werden alle übrigen `CLAIM_CHECKING`-/ `CLAIM_CLAIMING`-Reste automatisch bereinigt.
- **Klarere Statusfarben in der Free-Packages-Tabelle (`src/steam_idle/app.py`):**
  - **Bernstein/Gelb (`#f0b429`)** markiert laufende Anfragen (`⏳ Prüfe…` / `▶ Füge hinzu…`), während **Grün (`#a4d007`)** ausschließlich für **tatsächlich hinzugefügte Pakete** (`✔ Hinzugefügt`) verwendet wird.

## [0.3.4] – 2026-12-14

### Verbessert
- **Zufälliger Gesamtlisten-Kontrolltest gegen Blöcke aus 3+ gesperrten Paketen (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Bevor nach 3 aufeinanderfolgenden Ablehnungen (`HTTP 500`) ein 50/Std.-Cooldown ausgerufen wird, testet der Claimer jetzt bis zu **2 frische Zufallspakete aus der gesamten offenen Liste** (bei jedem Versuch ein neues, noch nie getestetes Paket).
  - Klappt ein Zufallspaket (`CLAIM_OK`), ist 100 % bewiesen, dass **kein** Cooldown aktiv ist: Alle 3 blockierenden Pakete zählen sofort hoch (`1/3 → 2/3 → 3/3` = automatisch übersprungen) und der Lauf geht ohne falsche Cooldown-Pause weiter – selbst wenn 10+ regional/altersgesperrte Spiele direkt hintereinander ganz oben stehen (und sogar wenn Zufallstest #1 aus Pech ebenfalls ein gesperrtes Paket erwischt!).
  - Auch die Cooldown-Probes wählen ihre Testpakete jetzt zufällig aus dem gesamten offenen Katalog.
- **Saubere `debug_log.py`-Settings-Ausgabe:** Redaction-Regex verfeinert, sodass Platzhalter wie `free_sessionid=<set len=24>` nicht mehr doppelt ersetzt werden.

## [0.3.3] – 2026-12-14

### Hinzugefügt
- **Rechtsklick-Kontextmenü zum manuellen Überspringen bei Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Ein Rechtsklick auf eine beliebige Zeile in **🎁 Free Packages** markiert das Paket sofort und öffnet ein dunkles Steam-Kontextmenü mit **⏭ Paket überspringen** (bzw. **↻ Überspringen rückgängig machen**), **🌐 Steam-Store-Seite öffnen** und **📋 AppID / SubID kopieren**.
  - **Wirkt live – sogar während eines laufenden Cooldowns:** Ein Thread-sicheres Live-Overlay synchronisiert manuell übersprungene Pakete sofort in die aktive Pipeline und die Cooldown-Probes, ohne stoppen oder neu starten zu müssen.
  - **Eigene Kategorie „👤 Manuell übersprungen“ (`SKIP_CAT_MANUAL`):** Dauerhaft in `claimed_free.json` gespeichert, in der Haupttabelle klar als *Übersprungen – Manuell übersprungen* angezeigt und im klickbaren **`X übersprungen ↗`**-Fenster mit eigenem Filter & **↻ Erneut versuchen** sichtbar.

## [0.3.2] – 2026-12-14

### Verbessert
- **Dauerhaft sichtbare, größere & kontrastreiche Scrollbalken auch bei riesigen Listen (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Mindesthöhe von 10 % (`MIN_THUMB_FRACTION = 0.10`):** Selbst bei 25.000–100.000+ Einträgen in **🎁 Free Packages** bleibt der Anfasser immer ca. 35–45 px hoch und leicht greifbar statt auf 1–2 px zu schrumpfen – bei exakt linearer Navigation von Zeile 1 bis zum Ende.
  - **Breiter (~19 px), kontrastreicher Steam-Stil:** Stahlblauer Griff (`#5a84ab` mit 3 Griff-Linien, beim Darüberfahren/Ziehen helles `#7cc7f4` / `#66c0f4`) auf dunkler Schiene (`#12161d`), der niemals automatisch verschwindet oder im Hintergrund untergeht.
  - **Überall gegen Abschneiden geschützt:** Scrollbalken werden in allen Tabellen, Einstellungen und Dialogen vorrangig rechts verankert; im **📜 Protokoll**-Tab ersetzt dieselbe dauerhafte `ttk.Scrollbar` den automatisch ausblendenden Windows-Scrollbalken.

## [0.3.1] – 2026-12-14

### Hinzugefügt
- **Automatisches Überspringen nicht einlösbarer / regional gesperrter Free Packages nach 3 bestätigten Ablehnungen (`src/steam_idle/freepackages.py`):**
  - Wird ein einzelnes kostenloses Paket **3×** (einstellbar unter **Einstellungen → Free Packages → Auto-Überspringen ab Fehlern**, `0 = aus`) einzeln von Steam abgelehnt (z. B. `HTTP 500` wegen Regions- oder Altersbeschränkung), wird es automatisch übersprungen und in `claimed_free.json` vermerkt, damit es die Warteschlange nicht mehr blockiert.
  - **100 % Cooldown-sicher:** Fehlversuche werden **nur** gezählt, wenn danach im selben Lauf ein anderer Claim erfolgreich ist (`CLAIM_OK`), also garantiert kein 50/Std.-Cooldown aktiv ist – gültige Spiele während eines echten Cooldowns werden niemals fälschlich übersprungen. Zusätzlich rotieren die Cooldown-Probes an bereits fehlgeschlagenen Paketen vorbei.
- **Klickbares „X übersprungen ↗“ mit Detail-Dialog direkt unter „Hinzugefügt“ (`src/steam_idle/app.py`):**
  - Ein Klick auf **`X übersprungen ↗`** öffnet eine durchsuchbare Übersicht mit Kategorie-Filter (**✖ Abgelehnt (3×)**, **🔒 Basisspiel fehlt**, **– Keine freie SubID**, **● Bereits vorhanden**), genauem Grund/Detail und Zeitpunkt.
  - Enthält **Doppelklick / `Enter`** zum direkten Öffnen der Steam-Store-Seite sowie die Buttons **↻ Ausgewähltes erneut versuchen** und **↻ Alle abgelehnten erneut versuchen**.

## [0.3.0] – 2026-12-14

### Hinzugefügt
- **Einstellbares fortlaufendes Debug-Protokoll (`src/steam_idle/debug_log.py`):**
  - **Drei Log-Stufen** wählbar unter **Einstellungen → Extras** sowie direkt in der Schnell-Toolbar im **📜 Protokoll**-Tab (wirkt sofort und wird in `config.json` gespeichert):
    - **Aus (`off`):** Schreibt überhaupt nichts auf die Festplatte (es wird keine Log-Datei angelegt).
    - **Nur Wichtiges (`important`, Standard):** Protokolliert Sitzungsstart/-ende, Einstellungs- & Speicherort-Änderungen, Bibliotheks-Ladevorgänge, Start/Stop/Standby/Zusammenfassungen, Warnungen, Fehler sowie unbehandelte Abstürze.
    - **Komplett ALLES (`all`):** Vollständiges Diagnose-Log über alle Subsysteme (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login`-CDP, `free`-Store-HTTP/Retries/429/SubID/Claim/Cooldown-Tests, `cleanup`, `crash`/`tk`-Exception-Hooks).
  - **Eine fortlaufende Datei mit Leerzeilen bei jedem Neustart:** Alle Einträge werden fortlaufend an `steam_idle.log` angehängt (niemals überschrieben); jeder Neustart fügt **3 Leerzeilen** und ein klares Sitzungs-Banner (Version, PID, OS, Python, Log-Stufe, Datenordner) ein.
  - **Automatische Schwärzung von Geheimnissen:** Steam-Web-API-Keys, `sessionid`, `steamLoginSecure` und rohe Steam-Tokens werden vor dem Schreiben und Anzeigen immer automatisch durch `<REDACTED>` ersetzt.
  - **Erweiterter 📜 Protokoll-Tab:** Live-Level-Auswahl, optionale Checkbox **Debug-Details hier anzeigen**, Live-Dateipfad & Dateigröße sowie Ein-Klick-Buttons **📄 Log-Datei öffnen**, **📂 Ordner öffnen**, **🧹 Fenster leeren** und **🗑 Datei leeren**.

## [0.2.9] – 2026-12-14

### Behoben
- **Mini-Browser-Login Cookie-Übernahme mit Microsoft Edge unter Windows 11 (`src/steam_idle/steam_login.py`):**
  - Unter Windows 11 startete Edge per Compat-Layer einen Kindprozess (`--edge-skip-compat-layer-relaunch`) und beendete die Start-PID nach ~0,3 Sek., sodass der Login-Watcher fälschlich „abgebrochen“ meldete und die Cookies nach dem Login nicht mehr auslas.
  - Übergibt jetzt `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` und `--no-service-autorun`, prüft das offene Fenster direkt über CDP (`/json/list` & WebSocket), beendet die isolierte Instanz sauber per CDP `Browser.close` (ohne verwaiste Prozesse), bereinigt vor dem Start eventuell blockierende Altprozesse auf `steam_login_profile` und leitet statt auf `/account/licenses/` auf die normale Steam-Store-Startseite um, bevor sich das Fenster automatisch schließt.

## [0.2.8] – 2026-12-14

### Hinzugefügt
- **Integrierter Steam-Mini-Browser-Login & automatische 24-Std.-Session-Erneuerung (`src/steam_idle/steam_login.py`):**
  - **Ein-Klick-Button `🌐 Steam-Login`** direkt in **🎁 Free Packages** und unter **Einstellungen → Free Packages** – kein mühsames Fischen von `sessionid` und `steamLoginSecure` mehr über die Browser-DevTools (F12)!
  - Öffnet ein schlankes, rahmenloses Mini-Browser-Fenster (über Windows’ vorinstallierten Edge oder Chrome/Brave) direkt auf der offiziellen `store.steampowered.com/login/`-Seite mit eigenem isoliertem Profil (`Dokumente\Steam Idle Automation\steam_login_profile`). Unterstützt Passwort, Steam Guard und Steam-Mobile-QR-Code, liest & prüft beide Cookies lokal über CDP und schließt das Fenster automatisch nach dem Login.
  - **Automatische nächtliche 24-Std.-Cookie-Erneuerung:** Wenn du im Mini-Browser einmal „Angemeldet bleiben“ anhakst, erneuert die Free-Packages-Pipeline abgelaufene 24-Std.-Cookies nachts unsichtbar im Hintergrund (`--headless=new`) und läuft ohne Unterbrechung weiter. In den Einstellungen gibt es zudem **✖ Login-Profil löschen** zum sauberen Abmelden.

## [0.2.7] – 2026-12-14

### Hinzugefügt
- **Zeilenmarkierung per Klick & Doppelklick auf die Steam-Seite in allen Übersichten (`VirtualTable`):**
  - Ein Klick auf ein Paket/Spiel in **🎁 Free Packages**, **⏱ Spielzeit** oder **🏆 Achievements** markiert die gesamte Zeile durchgehend von links nach rechts (`#2e5c8a`) – die Markierung bleibt auch beim Scrollen und Live-Neusortieren fest an diesem Spiel.
  - Ein Doppelklick (oder `Enter`) öffnet direkt die passende Steam-Store-Seite im Browser (`store.steampowered.com/app/<AppID>/` bzw. `/sub/<SubID>/`).

### Behoben
- **Worker-Crash `UnicodeEncodeError: 'charmap'` in der gepackten `.exe` (`entry.py` & `worker.py`):** Erzwingt UTF-8 (`errors="replace"`) für `stdout`/`stderr`, ergänzt einen UTF-8-Buffer-Fallback in `say()` und fängt Worker-Fehler ab, sodass Unicode-/Emoji-Achievement-Namen nie wieder ein PyInstaller-Fehlerfenster auslösen.
- **Volle 100-%-Abdeckung beim Free-Packages-Scan (`29.082 / 29.082` statt `20.704 / 29.082`):** Nutzt für Relevanz-/Meiste-Achievements-Scans die deterministische Steam-Sortierung `Released_DESC` (beseitigt die ~15–35 % Seiten-Duplikate der Relevanz-Suche) und ergänzt alte unvollständige Cache-Einträge automatisch unter Erhalt aller gecachten Achievement-Zahlen.
- **Nicht-blockierende Session-Ablauf-Warnung über Nacht & automatischer `sessionid`-Refresh:** Prüft bei `CLAIM_AUTH_ERROR` einmalig `verify_session()`, um rotierte `sessionid`-Cookies automatisch aufzufrischen; läuft der ~24-Std.-Cookie über Nacht wirklich ab, erscheint eine klare Inline-Warnung statt eines blockierenden Popups, während Spielzeit & Achievements ungestört weiterlaufen.

## [0.2.6] – 2026-12-14

### Behoben
- **Free-Packages-Scan bricht nach ein paar Tausend Einträgen nicht mehr ab (`src/steam_idle/freepackages.py`):**
  - **Automatisches `HTTP 429`-Weiterlaufen mit Live-Countdown:** Steams Store-Suche drosselt nach ~20–30 Seiten für 1–3 Minuten (zuvor brach der Scan nach 30 Sek. Backoff ab). Der Scanner speichert den Cache sofort, drosselt sein Seitentempo adaptiv (`0,4 Sek.` Basis), wartet das Rate-Limit automatisch ab (`15 s → 30 s → 60 s …`) inkl. Live-Countdown in der Statuszeile und läuft nahtlos bis 100 % durch.
  - **Wiederherstellung bei `5xx`, `IncompleteRead` & leeren Zwischenseiten:** Fängt jetzt `http.client.HTTPException` ab, wiederholt transiente Netzwerk-/JSON-Fehler sowie leere Seiten mitten im Katalog automatisch (statt den Scan verfrüht als „komplett“ zu beenden) und verhindert lautlose Abbrüche im UI-Thread.

## [0.2.5] – 2026-12-14

### Hinzugefügt
- **Auto-Aktualisierung (Start & im Lauf) + Standby-/Pause-Modus für neue Spiele:**
  - **Immer aktuell beim Start:** Ein Klick auf **▶ Start** in **⏱ Spielzeit** oder **🏆 Achievements** lädt die Steam-Bibliothek ab sofort immer frisch neu (bei Achievements inkl. aktuellem Achievement-Stand), damit neu hinzugekommene Spiele sofort dabei sind.
  - **Live-Auto-Aktualisierung (`auto_refresh_minutes`, Standard `3 Min.`, `0 = aus`):** Während Spielzeit oder Achievements läuft bzw. im Standby wartet, aktualisiert sich die Bibliothek automatisch im Hintergrund (mit sauberem Delta-Merge ohne Doppelzählung) und reiht neu gefundene Spiele sofort ein.
  - **Sofort-Wecker durch Free Packages:** Sobald **🎁 Free Packages** neue Spiele hinzufügt, stößt ein gedrosselter Hintergrund-Refresh automatisch **🏆 Achievements** und **⏱ Spielzeit** an, damit neue Titel nahtlos entsperrt und geidlet werden.
  - **Standby-/Pause-Modus (`watch_for_new_games`, standardmäßig aktiv):** Sind alle offenen Spiele erledigt (oder beim Start aktuell keine offen), gehen Spielzeit und Achievements automatisch in **⏸ Standby** (amberfarbenes Badge + Live-Countdown bis zum nächsten Check) und warten auf neue Spiele, bis sie manuell per **■ Stop** beendet werden. Auch **Neu laden** funktioniert jetzt live während des Laufs.

## [0.2.4] – 2026-12-14

### Hinzugefügt
- **Virtualisierte Komplett-Tabellen (`src/steam_idle/virtual_table.py`) – ALLE Pakete flüssig mit 60 FPS scrollbar:**
  - **🎁 Free Packages:** Das alte 450-Zeilen-Anzeigelimit wurde vollständig entfernt. Jedes einzelne geladene und importierte Paket (10.000–66.000+ Einträge) liegt jetzt komplett in der scrollbaren Liste – sortiert nach Aktiv → alle Offenen/Wartenden → alle Hinzugefügten/Übersprungenen → alle Vorhandenen – inkl. neuer Rang-Spalte **`#`** und Live-Anzeige des sichtbaren Zeilenbereichs (`Zeilen 1–18 von 66,122`).
  - **⏱ Spielzeit & 🏆 Achievements:** Auch die Bibliotheks-Übersicht nutzt jetzt `VirtualTable`, sodass selbst Bibliotheken mit über 10.000 Spielen ohne Ruckler bleiben.
  - **Gecachter Besitz-Abgleich:** Lokale `packageinfo.vdf`-Besitzabfragen werden 30 Sek. zwischengespeichert (bei Bibliotheks-Reload zurückgesetzt), damit der Echtzeit-Stream von 66.000+ Paketen die Oberfläche nie ausbremst.

## [0.2.3] – 2026-12-14

### Hinzugefügt
- **Lernende ETA in allen 3 Modi (`src/steam_idle/eta.py` + persistente `eta_stats.json`):**
  - **⏱ Spielzeit:** Zeigt Restdauer und voraussichtlichen Fertig-Zeitpunkt (`Heute HH:MM`, `Morgen HH:MM`, Wochentag oder Datum) schon vor dem Start und live während des Laufs – inkl. gemeinsamem 32-Slot-Pool & Kalibrierung (oder `∞` im Endlos-Modus).
  - **🏆 Achievements:** Berechnet die ETA aus den offenen Achievements pro Spiel, dem eingestellten Abstand und dem gelernten Steam-Overhead pro Spiel – inkl. Tempo (`/Std.`) und Genauigkeitsstufe (`grob` → `lernend` → `präzise`).
  - **🎁 Free Packages:** Eigene **ETA (alle offen)**-Karte mit grober Startschätzung, Burst-Schutz für die ersten 90 Sekunden (50/Std.-Limit) und mehrtägiger Rhythmus-Kalibrierung in `Dokumente\Steam Idle Automation\eta_stats.json` (nach z. B. 2 Tagen Laufzeit extrem genau, bleibt auch nach Neustarts erhalten) + Live-**Scan-ETA** bei `⚡ ALLE laden`.

## [0.2.2] – 2026-12-13

### Hinzugefügt
- **Gemeinsamer 32-Slot-Steam-Pool (`SteamSlotPool`) & getrenntes Starten / Stoppen:**
  - **⏱ Spielzeit**, **🏆 Achievements** und **🎁 Free Packages** lassen sich jetzt völlig unabhängig voneinander starten und stoppen (inkl. gleichzeitigem Betrieb von Spielzeit + Achievements ohne doppelte AppIDs).
  - Live-Warnung in den Einstellungen und oben im Status-Badge bei `32 / 32` belegten Slots (z. B. `31 Spielzeit + 1 Achievements`), dass weitere echte Spiele auf Steam keine Spielzeit mehr speichern.
- **Max. Stunden pro Spiel auf `0 = aus` & Endlos-Modus:**
  - Bei `Max. Stunden pro Spiel = 0` greift nur noch die **Ziel-Spielzeit** (jedes Spiel läuft am Stück bis zum Ziel + 6 Min.).
  - Stehen beide Werte auf `0`, läuft der **Endlos-Modus (`∞`)** bis zum manuellen Stop – mit deutlichem Hinweis, dass dann nicht mehr automatisch gewechselt wird.
- **ALLE Free Packages in Echtzeit laden, live sortieren & lokal cachen (`Dokumente\Steam Idle Automation\free_cache.json`):**
  - Kein 250er-Limit und kein `Durchgang x/50` mehr: streamt **alle** passenden Pakete in 100er-Seiten live in die Übersicht, sortiert höhere Achievement-Treffer in Echtzeit an die Spitze, speichert alles im lokalen Cache (`⚡ ALLE laden` / `🔄 Neu laden`) und zeigt den Gesamtfortschritt über alle Pakete.

### Geändert
- **Alte Checkbox „Achievements freischalten“ aus Einstellungen → Extras entfernt:** Spielzeit-Idlen und Achievements sind jetzt 100 % sauber über ihre eigenen Reiter getrennt.

## [0.2.1] – 2026-12-13

### Hinzugefügt
- **Einstellbarer Cooldown-Auto-Test (`free_cooldown_probe_enabled`, Standard: alle 60 Sek.):**
  - Unter **Einstellungen → 🎁 Free Packages – Automatik-Pipeline & Cooldown** konfigurierbar: testet während des 50/Std.-Cooldowns regelmäßig mit dem ersten abgelehnten Spiel, ob Steams gleitendes Zeitfenster schon wieder frei ist (z. B. nach vorherigen Browser-/SteamDB-Hinzufügungen), statt unnötig 61 Minuten zu warten.
- **Verlustfreier Neustart von vorne nach Cooldown (`probe_cooldown_ready` & `rejected_items`):**
  - Jedes wegen Cooldown (oder aufeinanderfolgender HTTP-500-Ablehnungen) abgelehnte Spiel bleibt erhalten und wird nach Ende des Cooldowns wieder ganz von vorne in absteigender Achievement-Reihenfolge abgearbeitet – kein Titel bleibt draußen.

### Geändert
- **🎁 Free Packages als 3. Reiter unter Übersicht (`⏱ Spielzeit` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Aufgeräumte Haupt-Tabs (`Übersicht`, `Einstellungen`, `Protokoll`) sowie kompaktere Gesamtübersicht und Suchfilter, damit maximaler Platz für die 6-Spalten-Live-Tabelle bleibt.
- **Web-Session & Automatik-Pipeline in die Einstellungen verschoben:**
  - `sessionid` / `steamLoginSecure`, `✔ Session prüfen`, Cookie-Speicherung, Batch-/Cooldown-/Auto-Test-Optionen und Pipeline-Stufen liegen jetzt gesammelt unter **Einstellungen** (mit Ein-Klick-Sprungbutton **⚙ Session & Pipeline**).

## [0.2.0] – 2026-12-13

### Hinzugefügt
- **Detaillierte Live-Übersicht im Tab 🎁 Free Packages:**
  - Farbcodierte 6-Spalten-Tabelle (`Spiel / Paket`, `App / SubID`, `🏆 Achievements`, `Quelle`, `Status`, `Grund / Detail`) mit Live-Updates direkt in der Zeile (`○ Wartet` → `⏳ Prüfe…` → `▶ Füge hinzu…` → `✔ Hinzugefügt` / `● Vorhanden` / `⏸ Cooldown` / `– Übersprungen` / `✖ Fehler`), Fortschrittsbalken und deutlichem Cooldown-Banner.
- **Sortierung `🏆 Meiste Achievements zuerst` (Standard bei Achievement-Presets):**
  - Lädt in ~2 Sek. die exakte Achievement-Anzahl auch für noch nicht besessene Gratis-Spiele (`GetTopAchievementsForGames` per Batch bzw. öffentliche Global-API ohne Key) und sortiert strikt absteigend.
- **Button ✔ Session prüfen & automatische Vorab-Prüfung:** Prüft `sessionid` + `steamLoginSecure` gegen `store.steampowered.com/account/licenses/`, zeigt den eingeloggten Accountnamen an und übernimmt automatisch eine aktuelle `g_sessionID`.

### Behoben
- **Echtes `CookieJar` statt statischem Cookie-Header (behebt 302-Weiterleitungsschleife):** Steam-Store-Seiten liefern jetzt zuverlässig `200 OK` und jede eingeloggte F2P-Seite löst ihre echte `AddFreeLicense(subid)` auf.
- **Zuverlässige Cooldown-Erkennung (50/Std.-Limit):** Erkennt HTTP 429, `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, deutsche & englische Limit-Meldungen sowie 3 aufeinanderfolgende Ablehnungen (z. B. HTTP 500) als Cooldown – ohne abgelehnte Titel dauerhaft in `claimed_free.json` zu sperren.

## [0.1.9] – 2026-12-13

### Hinzugefügt
- **Tab 🎁 Free Packages & Automatik-Pipeline (läuft im Hintergrund durch – pausiert nie wie ein Browser-Tab):**
  - **Detaillierte Steam-Store-Suche & Filter:** Schnell-Presets (**📦 ALLE Pakete**, **🎮 Alle ohne Demos**, **🏆 Ohne Demos + Achievements**, **🎯 Nur Spiele + Achievements**), einzelne Typ-Häkchen (`Spiele`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), Optionen (`Nur mit Achievements`, `Nur mit Sammelkarten`, `Bereits besessene überspringen`), Suchbegriff, Sortierung und Live-Vorschau.
  - **SteamDB- / SubID-Import:** Script oder SubID-Liste von `https://steamdb.info/freepackages/` einfach einfügen – bereits besessene Pakete werden direkt über `appcache/packageinfo.vdf` (<10 ms) übersprungen.
  - **Automatik-Pipeline mit 50/Std.-Cooldown:** Verkettet **1. Free Packages hinzufügen → 2. Bibliothek aktualisieren → 3. Achievements freischalten → 4. Spielzeit idlen** inkl. optionaler **Dauerlauf-Schleife**; Web-Cookies bleiben standardmäßig nur im RAM (optional speicherbar, niemals im Log).

## [0.1.8] – 2026-12-13

### Hinzugefügt
- **Automatisches Aufräumen von Steam-Resten (`cleanup_steam_leftovers`, standardmäßig aktiv):**
  - Entfernt nach jedem beendeten **nicht installierten** Spiel (kein `appmanifest_<appid>.acf`) automatisch den leeren `steamapps/shadercache/<appid>`-Ordner (0 Dateien) und den verwaisten Registry-Key `HKCU\Software\Valve\Steam\Apps\<appid>` – echt installierte Spiele und nicht-leere Caches bleiben unberührt.
- **Ein-Klick-Wartung in den Einstellungen:**
  - **🧹 Steam-Reste jetzt aufräumen** bereinigt auch alle bereits vorhandenen leeren Shader-Cache-Ordner und verwaisten Registry-Einträge.
  - **🔄 Steam neu starten** startet Steam sauber neu (`steam.exe -shutdown` → Neustart ohne Ausloggen), um Steams RAM-Anzeige („installiert“) sofort zurückzusetzen.
- Klarer Hinweis auf der Übersicht, in den Einstellungen und im Log, dass nicht installierte Spiele 0 Bytes belegen und nach einem Steam-Neustart wieder normal auf „Installieren“ stehen.

### Geändert
- Worker setzen `SteamOverlayGameId` nicht mehr, sodass das Steam-Overlay den Hintergrundprozess nicht unnötig einhakt.

## [0.1.7] – 2026-12-13

### Hinzugefügt
- **Optionaler API-Key & SteamID64 (sofort startklar auch ohne Einrichtung):**
  - Bleibt der Steam-Web-API-Key leer, erkennt die App den aktiven Steam-Account automatisch aus `config/loginusers.vdf` (mit `userdata/`-Fallback), lädt die gesamte Bibliothek direkt aus dem lokalen Steam-Client-Cache und liest lokal gecachte Achievement-Stände per schnellem Skip-Parser aus `appcache/stats/*.bin` (<1 Sek.).
  - Ist ein API-Key eingetragen, bleibt er im **Hybrid-Modus** (Steam Web API + lokaler Cache) aktiv – für echte Cloud-Spielzeiten über alle Geräte und vollständige Achievement-Zahlen vorab.
- Live-Anzeige **Aktiver Modus** und ausführlicher Dialog **ℹ️ Vorteile & Nachteile** unter **Einstellungen → Steam-Konto (optional)** sowie eine Vergleichstabelle in `README.md`.

### Geändert
- Beim ersten Start wird ohne API-Key nicht mehr zwangsweise auf den Reiter „Einstellungen“ gesprungen – die Bibliothek lädt sofort lokal aus Steam.

## [0.1.6] – 2026-12-13

### Hinzugefügt
- Eigene Einstellung **Spiele gleichzeitig (1–32)** speziell für den Achievements-Modus (`achievements_max_parallel`, Standard: **1**), komplett unabhängig vom Parallel-Limit der Spielzeit.
- Live-Vorschau, Bestätigungsdialog und die Kachel **Läuft gerade** (`0 / 1` in der Achievements-Ansicht vs. `0 / 30` bei Spielzeit) zeigen jetzt das eigene Achievements-Limit an.

## [0.1.5] – 2026-12-13

### Behoben
- Ein Klick auf **Start** in der **🏆 Achievements**-Übersicht startet jetzt direkt den Achievements-Modus (statt auf Spielzeit zurückzuspringen), und der Knopf passt seine Beschriftung automatisch an (**▶ Start (Spielzeit)** / **▶ Start (Achievements)**).
- Live-Vorschau unter **Einstellungen → Achievement-Tempo** ergänzt, sodass sofort klar ist, was `Max. pro Spiel (0 = alle)` und `Abstand (Sek.)` bewirken.
- Im Spielzeit-Modus mit aktivierten Achievements werden Spiele ohne offene Achievements jetzt übersprungen, und servergeschützte Erfolge blockieren `achievements_done.json` nicht mehr dauerhaft.

## [0.1.4] – 2026-12-13

### Hinzugefügt
- Vollständige **Achievements-Gesamtübersicht** analog zur Stunden-Übersicht, direkt umschaltbar in der Übersicht (**⏱ Spielzeit** | **🏆 Achievements**):
  - Zeigt alle Spiele deiner Bibliothek – laufende oben, dann Spiele mit offenen Achievements (fast fertige zuerst), bereits fertige (100 %), Spiele ohne Achievements, ausgeschlossene und ausgefilterte Titel – jeweils mit `freigeschaltet / gesamt`, eigenem Fortschrittsbalken und Status.
  - Gesamtfortschrittsbalken für Achievements über die ganze Bibliothek (inkl. erledigter Spiele und Summe `freigeschaltet / gesamt`), automatisches Hintergrund-Laden per Steam-Batch-API (`GetTopAchievementsForGames`) und Live-Updates bei jedem freigeschalteten Achievement.
- **Liste anzeigen** passt sich jetzt dem aktiven Modus an (zeigt entweder die Spielzeit-Warteschlange oder alle Spiele mit offenen Achievements inkl. Restanzahl).

### Geändert
- **🏆 Nur Achievements** überspringt bereits zu 100 % fertige Spiele (sowie Titel mit 0 Achievements) jetzt automatisch ohne unnötige Worker-Starts, startet fast fertige Spiele zuerst und schaltet die Übersicht automatisch auf **🏆 Achievements**.

## [0.1.3] – 2026-12-13

### Hinzugefügt
- Einstellbares Achievement-Tempo (sowohl für **Nur Achievements** als auch beim Spielzeit-Idlen):
  - **Max. pro Spiel** (`--achievements-max`, `0 = alle`): begrenzt, wie viele Achievements pro Spiel in einem Durchgang freigeschaltet werden. Spiele mit noch offenen Achievements landen erst in `achievements_done.json`, wenn wirklich alle erledigt sind.
  - **Abstand (Sek.)** (`--achievements-delay`, `0 = sofort`): wartet eine einstellbare Anzahl Sekunden zwischen jedem einzelnen Achievement und ruft nach jedem einzelnen `StoreStats()` auf, sodass Steam getrennte Zeitstempel speichert – Stop reagiert trotzdem sofort.
- Auswählbarer gemeinsamer **Speicherort** in den Einstellungen (Standard: `Dokumente\Steam Idle Automation` – gemeinsam für Installer, Portable-`.exe` und Start aus dem Quellcode), umschaltbar zwischen **Dokumente (für alle Versionen)**, **Neben dem Programm (Portable)**, **AppData** und **Eigener Ordner…** inkl. **Wählen…** und **Öffnen**. Vorhandene `config.json` / `done.json` / `achievements_done.json` werden beim ersten Start automatisch übernommen, ohne die Originale zu löschen.

### Geändert
- Der Reiter „Einstellungen“ ist jetzt scrollbar, damit Speichern und Zurücksetzen auch bei kleineren Fenstern oder hoher Windows-Skalierung (DPI) immer erreichbar bleiben.

## [0.1.2] – 2026-12-13

### Behoben
- Achievements funktionieren jetzt auch mit `steam_api64.dll`-Kopien aus SDK 1.35–1.49, die weder `SteamAPI_SteamUserStats_v011` noch `SteamUserStats()` exportieren: Der Wrapper holt `ISteamUserStats` nun über `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` mit der exakt aus den DLL-Exporten erkannten ABI-Version (ohne Vtable-Fehlanpassung).
- `load_stats()` wartet jetzt, bis der tatsächliche Achievement-Status des Nutzers von Steam eingetroffen ist (nicht nur die Anzahl), wiederholt `StoreStats()` bei Bedarf einmal nach kurzem Callback-Pump und überspringt bei der automatischen DLL-Suche uralte Pre-1.24-DLLs ohne Flat-API.

## [0.1.1] – 2026-12-13

### Behoben
- Der Windows-Release-Workflow führt den Smoke-Test für die fertigen `.exe`-Dateien jetzt über `python packaging/build.py --smoke-test` (`subprocess.run`) statt über PowerShell aus, sodass Portable-`.exe` und Setup-`.exe` zuverlässig an GitHub Releases angehängt werden.

## [0.1.0] – 2026-12-13

### Hinzugefügt
- Lokaler Reader für den Steam-Client-Cache (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` und `userdata/<id>/config/localconfig.vdf`): findet kostenlose Lizenzen, ungespielte oder kaum gespielte Titel sowie besessene Apps/Werkzeuge, die die Steam Web API weglässt – inklusive echter lokaler Spielzeit und Achievement-Infos.
- Fertige Windows-Programme (`.exe`) – keine Python-Installation mehr nötig:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): einzelne eigenständige `.exe`, speichert Einstellungen, Fortschritt und Protokoll direkt neben sich.
  - **Installer** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno-Setup-Installer mit Startmenü-Eintrag, optionaler Desktop-Verknüpfung, Deinstaller und sauberer Ablage der Nutzerdaten in `%APPDATA%\Steam Idle Automation`.
- Automatische Suche nach `steam_api64.dll` in deinen installierten Steam-Spielen (bevorzugt eine moderne 64-Bit-DLL mit Achievement-Unterstützung; eine manuell neben dem Programm abgelegte DLL hat weiterhin Vorrang).
- App-Icon (`assets/icon.ico`), lokales Build-Skript (`packaging/build.py`) und automatische Windows-Builds in GitHub Actions.

### Geändert
- Gepackte `.exe`-Dateien starten Hintergrund-Worker per `--worker` statt `python -m steam_idle.worker`.
- Die Bibliotheks-Zusammenfassung im Protokoll zählt jetzt alle lokal gefundenen Apps und Werkzeuge, nicht nur die installierten.

## [0.0.9] – 2026-12-13

### Hinzugefügt
- Mehr Quellen: kostenlose Lizenzen (`include_free_sub`), noch nicht von Valve geprüfte Titel, alle in einem Steam-Bibliotheksordner installierten Apps/Werkzeuge/Programme und eigene AppIDs.
- Filter in der Übersicht: Spiele, Kostenlos, Apps & Werkzeuge, Eigene AppIDs, dazu eine Namenssuche. Geidlet wird nur, was durch die Filter kommt.
- Knopf 🔄 Neu laden; die Bibliothek lädt beim Öffnen des Fensters automatisch.

### Geändert
- Die Übersicht zeigt immer die ganze Bibliothek: Typ, Stunden (gespielt / Ziel), Fortschritt in Prozent und Status (läuft, wartet, offen, fertig, ausgeschlossen, ausgefiltert) für jeden Titel. Laufende Titel stehen oben.
- Der Gesamtfortschrittsbalken gilt jetzt für die ganze Bibliothek (ausgeschlossene und ausgefilterte Titel zählen nicht mit).

### Behoben
- Eine Fehlermeldung beim Laden der Bibliothek konnte das Fenster abstürzen lassen, statt angezeigt zu werden.

## [0.0.8] – 2026-12-13

### Hinzugefügt
- Knopf „🏆 Nur Achievements“: schaltet alle Achievements aller Spiele frei, die welche haben, ohne Spielzeit zu sammeln. Jedes Spiel ist nur wenige Sekunden offen, bis zur eingestellten Anzahl gleichzeitig. Die Ausschlussliste gilt weiter; Spiele ohne Achievements werden übersprungen.
- Eigene Fortschrittsdatei `achievements_done.json`; die Fertig-Liste zeigt die freigeschalteten Achievements pro Spiel, das Protokoll die Summe des Durchgangs.
- Worker-Option `--achievements-only`.

## [0.0.7] – 2026-12-13

### Geändert
- „Überspringen ab“ ist jetzt die **Ziel-Spielzeit**: Jedes Spiel läuft nur, bis es knapp über dem Ziel liegt (+6 Minuten Puffer), z. B. 12,5 Std. gespielt und Ziel 13 Std. → läuft 0,6 Std. „Stunden pro Spiel“ ist jetzt die Obergrenze für einen Durchgang.
- Die Warteschlange beginnt mit den Spielen, die dem Ziel am nächsten sind. Die Listenansicht zeigt, wie lange jedes Spiel läuft, und die Restzeit-Schätzung nutzt die Laufzeit jedes einzelnen Spiels.
- Ein Spiel, das von der Obergrenze abgeschnitten wird, gilt nicht als erledigt und wird beim nächsten Durchgang fortgesetzt.

## [0.0.6] – 2026-12-13

### Hinzugefügt
- Live-Übersicht: Tabelle der laufenden Spiele mit Status, Laufzeit, Restzeit und Fortschrittsbalken; Kacheln für laufend, wartend, fertig und Gesamt-Restzeit; Gesamtfortschrittsbalken; Listen „Als Nächstes“ und „In diesem Durchgang fertig“.
- Modernes dunkles Design mit Reitern (Übersicht, Einstellungen, Protokoll).

### Geändert
- Einstellungen sind gruppiert und erklärt; das Test-AppID-Feld ist klar als „nur für den Test-Knopf“ markiert, und die Übersicht sagt, dass Start die ganze Bibliothek automatisch lädt.

## [0.0.5] – 2026-12-13

### Hinzugefügt
- Grafische Oberfläche (`start.bat`): Felder für API-Key (versteckt), SteamID64, Stunden pro Spiel, Spiele gleichzeitig, Spielzeitgrenze, Ausschlussliste, Achievements und Sprache; Knöpfe Test, Liste anzeigen, Start, Stop und Erledigt-Liste zurücksetzen; Live-Log und Statuszeile.
- Laden der Bibliothek über `IPlayerService/GetOwnedGames` inklusive gespielter Free-to-play-Spiele, mit klaren Meldungen bei falschem Key oder privatem Profil.
- Warteschlange mit bis zu 32 Spielen gleichzeitig, überspringt erledigte, ausgeschlossene und lange gespielte Spiele; Fortschritt in `done.json`, Einstellungen in `config.json`.
- Geschätzte Gesamtdauer in der Listenansicht.
- Sauberes Beenden aller Spiele bei Stop und beim Schließen des Fensters.
- Logdateien `steam_idle.log` (Oberfläche) und `test_worker.log` (Testskript).

## [0.0.4] – 2026-12-13

### Hinzugefügt
- Hintergrund-Worker `steam_idle.worker`: meldet sich über `steam_api64.dll` (ctypes) mit der AppID eines Spiels bei Steam an, läuft eine festgelegte Zeit und beendet sich sauber.
- Unterstützung verschiedener SDK-Versionen (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 und der alte Zugriff; optionales `RequestCurrentStats`).
- Optionales Freischalten aller Achievements (`--achievements`, standardmäßig aus).
- Beenden per Stopp-Datei, Überwachung des Elternprozesses oder Strg+C.
- `test_worker.bat`: Doppelklick-Test mit AppID 480 (Spacewar) für 2 Minuten.
- Automatische Tests mit nachgebauten Steam-Bibliotheken und ein Test-Workflow.

## [0.0.3] – 2026-12-13

### Behoben
- Der Release-Workflow lädt den Code jetzt mit reinem git, weil `actions/checkout` keine SHA-256-Repositories unterstützt.

## [0.0.2] – 2026-12-13

### Hinzugefügt
- Projektgerüst: README, MIT-Lizenz, `.gitignore`, Änderungsprotokoll.
- Automatischer Release- und Paket-Workflow (GitHub Actions).
- Installationsanleitung und Fahrplan.
- Übersetzungen von README und Änderungsprotokoll in 16 Sprachen (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Hinzugefügt
- Erster Commit: das Repository mit seiner README.
