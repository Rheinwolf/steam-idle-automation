# Wijzigingslogboek

> 🌍 [English](../../../CHANGELOG.md) · Nederlands

Wijzigingen die beide programma's betreffen staan hier **één keer**, nieuwste eerst. De twee programmalogboeken hieronder noemen alleen wat in dat programma alleen veranderde.

Steam Idle Automation bestaat uit twee zelfstandige programma's, elk met een eigen wijzigingslog:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### Gewijzigd – Eén gezamenlijk wijzigingslogboek
- Wijzigingen die beide programma's betreffen staan nu **één keer** in `CHANGELOG.md` en bovenaan de release-notes (*Nieuw in beide programma's*). De logboeken van Python en Flutter noemen alleen eigen wijzigingen en anders *Geen eigen wijzigingen*.

## [3.6.3] – 2026-12-20

### Toegevoegd – De catalogus indexeert alles op Steam, met een statistiekvenster
- **Elke app, elke soort:** de Steam-catalogus bevat nu games, demo's, DLC, mods, software, soundtracks, video's en hardware en bewaart van elk de winkelgegevens – soort, gratis of niet, prijs, korting, pakket, basisgame, demo, prestaties en ruilkaarten (`IStoreBrowseService/GetItems`, zonder sleutel, 200 apps per verzoek). Gegevens ouder dan een dag worden opnieuw opgehaald; demo's van een gamepagina komen ook in de catalogus.
- **Prestaties:** aantallen en de Steam-profielcontrole worden alleen nog gevraagd voor apps die echt prestaties hebben, zodat de volledige ronde veel korter wordt.
- **Free Packages** leest de basisgame en de betaald/gratis-controle eerst uit de catalogus en zet gratis kandidaten uit de catalogus die je nog niet hebt (0 € met pakket, free to play) in de lijst.
- **Catalogusstatistiek …:** een nieuw venster toont hoeveel apps van elke soort Steam heeft, hoeveel er nu gratis, free to play, weggegeven (100 % korting) of afgeprijsd zijn, hoeveel prestaties en ruilkaarten hebben, hoeveel daarvan van jou zijn en hoe ver de profielcontrole is.
- **Prestatiepotentieel:** het tabblad Prestaties toont nu ook hoeveel prestaties je zou hebben als elk free package ingewisseld en elke prestatie ontgrendeld is (*Potentieel …*: jouw prestaties, de free packages die je nog niet hebt, hun prestaties, het totaal, wat nog openstaat en de free packages met de meeste prestaties). Apps die je al hebt tellen één keer.
- **Tests:** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)
