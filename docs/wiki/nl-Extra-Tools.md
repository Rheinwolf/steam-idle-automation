# Extra hulpmiddelen

Naast idlen hebben beide programma's een kleine gereedschapskist, vooral in **⚙ Instellingen** of op het tabblad **🎁 Free Packages**.

## 🃏 Ruilkaarten (3.1.5)
Idlet games die nog kaarten laten vallen en controleert je badgepagina elke 20 minuten (`cards_check_minutes`). Standaard 4 games tegelijk (`cards_parallel`). Heeft de Free Packages-login nodig.

## 💖 Verlanglijst en koopjesalarm (3.1.9)
*Verlanglijst …* op het tabblad Free Packages: je verlanglijst met prijzen van vandaag, kortingen en einde van de actie. Het **koopjesalarm** kijkt elke N uur (`wishlist_check_hours`) en schrijft een logregel als een game je minimale korting (`wishlist_min_discount`, standaard 50 %) of prijsgrens (`wishlist_max_price`) haalt. Elke prijs wordt één keer gemeld.

## 🔑 Keys activeren (3.1.8)
Plak veel Steam-keys tegelijk; het programma activeert ze één voor één en houdt rekening met Steams limiet. De resultatenlijst (`keys_redeemed.json`) bewaart keys alleen **gemaskeerd**.

## 💾 Savegames (3.2.2)
Toont elke game met Steam Cloud-saves op deze pc. Maak een back-up van gekozen of alle games als ZIP, bewaar de nieuwste N per game (`savegame_keep`) en zet elke back-up terug. Vóór elk terugzetten worden de huidige bestanden eerst geback-upt. Naar een andere pc: kopieer de back-upmap, kies die daar, zet terug.

**Savegames buiten Steam Cloud (3.8.2):** met de Ludusavi-database (open manifest, op verzoek gedownload, in de cache, wekelijks via ETag bijgewerkt) vindt het venster ook saves in AppData, Documenten, de spelmap en het register. Elke locatie wordt overdraagbaar opgeslagen (`<winAppData>/…`). Opties: games, locaties, andere systemen, Proton, register, veiligheidsremmen – basisweergave plus „Geavanceerd”. Licentie: Ludusavi Manifest MIT, gegevens PCGamingWiki CC BY-NC-SA 3.0.

**Savegame-editor (3.8.4):** *✏ Savegame bewerken…* opent de savebestanden van het gekozen spel en wijzigt losse waarden: JSON, INI/CFG, XML, plist, SQLite, Unity-PlayerPrefs in het register en gzip/zlib-saves in hun eigen formaat, de rest als hex (zoeken naar getallen en tekst, bytes wijzigen). Alleen gewijzigde waarden worden geschreven, de rest blijft byte voor byte. Vóór elke keer opslaan wordt het bestand gekopieerd naar `savegames/editor/<AppID>/` (*Ongedaan maken* zet het terug); heeft het spel het bestand intussen gewijzigd, dan wordt er niets geschreven. Sluit eerst het spel. 22 opties (`save_editor_*`).

## 💽 Schijfruimte en installaties (3.2.0)
Elke Steam-bibliotheekmap met vrije ruimte, elke geïnstalleerde game op grootte en laatst gespeeld, *Map openen*, *Verwijderen in Steam*. **Restanten** (shader-cache, workshopbestanden, afgebroken downloads van verdwenen games) gaan alleen naar de **prullenbak** – nooit definitief verwijderd, nooit een gamemap.

## 🗂 Collecties opruimen (3.2.4, optioneel)
Maakt extra Steam-collecties volgens regels die je aanvinkt: genre, speeltijdgroepen, geïnstalleerd, gratis licenties, 100 % prestaties. **Standaard gebeurt er niets.** Je eigen collecties worden nooit aangeraakt – het programma schrijft alleen collecties met zijn eigen voorvoegsel (`SIA · `). Steam moet gesloten zijn; eerst wordt een back-up gemaakt, *Back-up terugzetten* maakt het ongedaan.

## 🧹 Steam-restanten
Verwijdert lege `shadercache`-mappen en verweesde registersleutels van verwijderde games (standaard aan, `cleanup_steam_leftovers`). Knoppen *Steam-restanten nu opruimen* en *Steam herstarten*.

## 🔎 Store zoeken (3.9.2)
Eigen hoofdtabblad na **📊 Statistieken**: doorzoekt offline de hele gecachte Steam-catalogus (~200.000 apps). Filters op soort, prijs, korting, achievements, recensies, releasedatum, platforms, Steam Deck, tags, categorieën, ontwikkelaar en uitgever – of een zoekregel als `trofeeën>=5000 prijs<=2`. **Games uit de bibliotheek verbergen** staat standaard aan. Voorinstellingen: *5000+ achievements*, *goedkoopste games voor de game-telling* (echte betaalde games, geen free-to-play, op prijs gesorteerd), *goed beoordeeld en goedkoop* en meer; eigen voorinstellingen opslaan. Kolommen, sortering en limiet onder *Weergaveopties*; export als CSV. De eerste keer haalt de catalogus de extra velden eenmalig op (ongeveer 25 minuten op de achtergrond).

## 🔎 Zoeken in elke kolom (3.0.2)
Elke tabel heeft een zoekveld per kolom: tekst, `!woord` (zonder), `>20`, `<5`, `5..10`, `a | b` (of).
