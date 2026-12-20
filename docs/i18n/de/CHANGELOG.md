# Änderungsprotokoll

> 🌍 [English](../../../CHANGELOG.md) · Deutsch

Änderungen, die beide Programme betreffen, stehen hier **einmal**, die neueste zuerst. Die beiden Programm-Änderungsprotokolle unten nennen nur, was sich nur in diesem Programm geändert hat.

Steam Idle Automation besteht aus zwei eigenständigen Programmen. Jedes hat sein eigenes Änderungsprotokoll:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.7] – 2026-12-20

### Neu – Ein animiertes Windows-Setup für beide Programme
- **Eine Datei statt vieler:** Die Release-Seite bietet jetzt ein `…-Windows-Setup.exe` für beide Programme. Es wählt x64 oder ARM64 selbst; du hakst das Python-Programm, das Flutter-Programm oder beide an, und für jedes zeigt es, ob neu installiert oder aktualisiert wird (Version vorher → nachher), den Ordner, ob es gerade läuft (es wird vorher geschlossen) und die Desktop-Verknüpfung.
- **Animiert:** ein drehendes 3D-Münzlogo, ein Polarlicht-Himmel mit Sternen über einem bewegten 3D-Gitter, Glaskarten, die sich zur Maus neigen, leuchtende Knöpfe, ein Fortschrittsring mit live kopierten Dateien und Konfetti am Ende. Kann das animierte Fenster nicht starten, öffnet sich stattdessen der klassische Setup-Assistent; stille Installationen (`/VERYSILENT`) nutzen immer den klassischen.
- **Einzeldateien in einer ZIP:** Die einzelnen Setups und Portable-Versionen aller Systeme stecken in `…-All-Files.zip` zusammen mit `SHA256SUMS.txt`. Auf der Release-Seite bleiben das Windows-Setup, die Handy-Apps, die ZIP und vier `…-Update.zip` für den eingebauten Updater.
- **Ältere Versionen:** Die Update-Prüfung von 3.6.6 und älter sucht die einzelnen Setups, die jetzt in der ZIP liegen – installiere 3.6.7 einmal von Hand mit dem neuen Windows-Setup.

## [3.6.5] – 2026-12-20

### Sicherheit – Kopplung verschlüsselt gespeichert, Einmal-Codes, der PC wird wiedergefunden
- **Verschlüsselte Geheimnisse (Windows):** Steam-Web-API-Key, Kopplungscode und -geheimnis der Handy-App, KI-Key und IsThereAnyDeal-Key stehen in `config.json` als `dpapi1:…`, verschlüsselt mit deiner Windows-Anmeldung (DPAPI, der Tresor, in dem auch Edge und Chrome Passwörter ablegen). Klartext älterer Versionen wird beim ersten Start verschlüsselt. Eine Kopie auf einem anderen PC oder Windows-Konto lässt sich nicht öffnen – dort einmal neu koppeln. Linux und macOS behalten Klartext.
- **Einmal-Codes:** Die Handy-App schickt jetzt einen Code, der sich alle 30 Sekunden ändert (TOTP nach RFC 6238, HMAC-SHA256, 8 Ziffern), statt des Kopplungscodes. Der PC nimmt den Code von jetzt ±30 Sekunden an und sagt dem Handy seine Uhrzeit, wenn die Uhren abweichen. Die Browser-Seite und ältere App-Versionen nutzen weiter den Kopplungscode.
- **Eigenes Passwort:** *Fernbedienung → Passwort für Einmal-Codes …* erzeugt ein neues Passwort mit 128 Zeichen oder übernimmt dein eigenes (16 bis 128 sichtbare Zeichen). Gekoppelte Handys scannen danach den QR-Code neu. Eine neue Kopplung (*Neuer Code*) bekommt automatisch so ein 128-stelliges Passwort.
- **Der PC wird wiedergefunden:** Bekommt der PC vom Router eine neue Adresse, fragt die Handy-App im Heimnetz nach (UDP-Rundruf auf dem Fernbedienungs-Port). Der PC antwortet nur mit einer aus dem Kopplungsgeheimnis berechneten Kennung, und die App merkt sich die neue Adresse selbst.
- Die Kopplung überstand Neustarts schon vorher (sie stand in `config.json`); jetzt liegt sie verschlüsselt und übersteht auch eine neue IP-Adresse.

## [3.6.4] – 2026-12-20

### Geändert – Ein gemeinsames Änderungsprotokoll
- Änderungen, die beide Programme betreffen, stehen jetzt **einmal** in `CHANGELOG.md` und oben in den Release-Notes (*Neu in beiden Programmen*). Die Python- und Flutter-Änderungsprotokolle nennen nur noch eigene Änderungen und sonst *Keine eigenen Änderungen*.

## [3.6.3] – 2026-12-20

### Neu – Der Katalog erfasst alles auf Steam, mit Statistik-Fenster
- **Jede App, jede Art:** der Steam-Katalog führt jetzt Spiele, Demos, DLC, Mods, Software, Soundtracks, Videos und Hardware und merkt sich zu jeder die Store-Angaben – Art, kostenlos oder nicht, Preis, Rabatt, Paket, Basisspiel, Demo, Achievements und Sammelkarten (`IStoreBrowseService/GetItems`, ohne Key, 200 Apps pro Anfrage). Angaben, die älter als einen Tag sind, werden neu geholt; Demos von einer Spielseite kommen mit in den Katalog.
- **Achievements:** Zahlen und Steam-Profil-Prüfung werden nur noch für Apps abgefragt, die wirklich Achievements haben – der komplette Durchlauf wird dadurch deutlich kürzer.
- **Free Packages** liest Basisspiel und Kostenpflichtig/Kostenlos-Prüfung zuerst aus dem Katalog und nimmt kostenlose Kandidaten aus dem Katalog, die du noch nicht besitzt (0 € mit Paket, Free to Play), in die Liste auf.
- **Katalog-Statistik …:** ein neues Fenster zeigt, wie viele Apps jeder Art Steam hat, wie viele gerade kostenlos, Free to Play, verschenkt (100 % Rabatt) oder reduziert sind, wie viele Achievements und Sammelkarten haben, wie viele davon dir gehören und wie weit die Profil-Prüfung ist.
- **Achievement-Potenzial:** der Achievements-Tab zeigt jetzt auch, wie viele Achievements du hättest, wenn alle Free Packages eingelöst und jedes Achievement darin freigeschaltet wäre (*Potenzial …*: deine Achievements, die Free Packages, die du noch nicht besitzt, deren Achievements, die Summe, was noch offen ist und die Free Packages mit den meisten Achievements). Apps, die du schon besitzt, zählen nur einmal.
