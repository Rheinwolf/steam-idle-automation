# Erste Schritte

## Der erste Start in 4 Schritten

1. **Steam starten** und anmelden.
2. **Steam Idle Automation starten.** Dein Konto wird automatisch gefunden (`loginusers.vdf`), die Bibliothek lädt aus Steams lokalem Zwischenspeicher – kein API-Key nötig.
3. **Testen:** **Test (2 Min.)** klicken. In deiner Steam-Freundesliste sollte jetzt „Spielt Spacewar“ stehen (AppID 480, Valves kostenloses Testspiel). Wenn ja, funktioniert alles.
4. **Starten:** ⏱ **Spielzeit** oder 🏆 **Achievements** wählen und **▶ Start** klicken.

Du kannst das Fenster jederzeit schließen. Laufende Spiele werden sauber beendet, und der nächste Start macht dort weiter, wo du aufgehört hast.

## Einrichtungsassistent: Schritt für Schritt durch die wichtigsten Einstellungen (2.9.1)

- **Beim ersten Start** stellt er in neun kurzen Schritten eine Frage nach der anderen: Sprache, Steam-Konto, Spielzeit, Aussehen, Handy, KI, Bilder und was beim Schließen des Fensters passiert. Gute Vorschläge sind schon ausgewählt oder mit „empfohlen“ markiert.
- **Nichts ist Pflicht:** „Überspringen“ schließt ihn jederzeit, und alles lässt sich später in den Einstellungen ändern. Wer das Programm schon benutzt, wird nicht gestört. In den Einstellungen unter „Allgemein“ findest du ihn jederzeit wieder.

## Die Reiter

| Reiter | Was dort ist |
|---|---|
| 📊 Übersicht | die Listen für Spielzeit und Achievements, Fortschritt, Restzeit, Start/Stopp |
| 🎁 Free Packages | Gratis-Pakete suchen und holen, Wunschliste, Keys |
| ⚙ Einstellungen | alles Einstellbare, plus Werkzeuge (Spielstände, Speicherplatz, Sammlungen …) |
| 📜 Protokoll | was das Programm gerade tut, Log-Datei, Log-Grenzen |

## Mit oder ohne API-Key?

| | ohne Key (lokal) | mit Key *(empfohlen)* |
|---|---|---|
| Einrichtung | keine | kostenloser Key, 1 Minute |
| Privates Profil | geht | *Spieldetails* müssen öffentlich sein |
| Spielzeiten | die auf diesem PC synchronisierten | exakte Cloud-Spielzeiten von allen PCs |
| Achievement-Zahlen | nur Spiele, die Steam zwischengespeichert hat | jedes Spiel, sofort |
| Idlen / Freischalten | identisch | identisch |

**Key holen:** <https://steamcommunity.com/dev/apikey> öffnen, anmelden, als Domain `localhost` eintragen, Haken setzen, **Registrieren** klicken. Den 32-stelligen Key in *Einstellungen → API-Key* kopieren, **Speichern** klicken. Deine 17-stellige SteamID64 wird von selbst eingetragen.

> 🔐 Behandle den Key wie ein Passwort: nie in einen Chat oder auf einen Screenshot.

## Gute erste Einstellungen

- **Ziel-Spielzeit:** wie viele Stunden jedes Spiel erreichen soll (z. B. 26). Spiele darüber werden übersprungen.
- **Gleichzeitig:** bis 30 (Steam erlaubt 32 pro Konto; das Programm lässt dir 2 frei).
- **Ausschlussliste:** die Anti-Cheat-Spiele drinlassen.

Details zu jedem Feld: [Einstellungen](de-Settings-Reference).

## Lebendiger Knoten auf der Übersicht (4.0.0)

- **Ein Blick zeigt, was läuft:** Jedes laufende Spiel ist ein Lichtpunkt, der durch die Stahldrähte wandert, orange für Stunden und blau für Achievements. Ein grüner Punkt ist unterwegs, solange Gratis-Pakete hinzugefügt werden. Läuft etwas, wiegt sich der Knoten selbst im Raum. Läuft nichts, steht er als kalter Stahl still und braucht keine Rechenleistung.
- **Neues als Licht:** Jedes neue Achievement schickt einen blauen Lichtring einmal durch den ganzen Knoten, jedes neue Gratis-Paket einen grünen.
- **Deine Wahl:** In den Einstellungen unter „Design“ kann der Knoten sich bewegen, stillstehen oder ganz aus sein. In einem kleinen Fenster rückt er in die Kachel „Läuft gerade“, damit die Liste keine Zeile verliert.

## Das neue Fenster läuft flüssig (2.0.7)

- **Designs und Seiten:** Ein neues Design friert das Fenster nicht mehr ein. Was du siehst, ändert sich sofort, der Rest folgt. Seiten und Menüs öffnen ohne langsame Animation, und große Gruppen von Einstellungen bauen sich nach und nach auf.
- **Umlauf-Licht:** Ein langsamer Komet gleitet jetzt gleichmäßig, statt zu ruckeln.
- **Listen:** Alle laufenden Spiele sind grün. Ein Klick ins Leere hebt die Markierung auf, und sie bleibt auf ihrem Spiel, wenn die Liste kürzer oder länger wird. Enter öffnet das markierte Spiel, das Spielmenü nennt eine fehlende Lizenz, und das Kopieren einer AppID wird bestätigt.
