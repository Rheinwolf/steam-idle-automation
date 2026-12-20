# Änderungsprotokoll

> 🌍 [English](../../../CHANGELOG.md) · Deutsch

Änderungen, die beide Programme betreffen, stehen hier **einmal**, die neueste zuerst. Die beiden Programm-Änderungsprotokolle unten nennen nur, was sich nur in diesem Programm geändert hat.

Steam Idle Automation besteht aus zwei eigenständigen Programmen. Jedes hat sein eigenes Änderungsprotokoll:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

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
- **Tests:** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)
