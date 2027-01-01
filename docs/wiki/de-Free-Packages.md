# Free Packages 🎁

Steam verschenkt regelmäßig Spiele, DLCs und Tools („Gratis-Lizenzen“). Das Programm findet sie und fügt sie deinem Konto hinzu – wie ein Sammler, der durch den Laden geht und jede Gratis-Probe mitnimmt.

## Anmeldung

Zum Holen braucht es eine Steam-Store-Anmeldung (Cookies `sessionid` + `steamLoginSecure`).

1. Reiter 🎁 → **🌐 Steam-Login**. Ein kleines Browserfenster (Edge/Chrome/Brave) öffnet sich.
2. Ganz normal anmelden (mit Steam Guard). Das Fenster schließt sich von selbst.
3. Die Cookies liegen in `config.json`, auf jedem System mit AES-256-GCM verschlüsselt (seit 1.3.6; vorher unter Windows in der Anmeldeinformationsverwaltung), nie im Klartext. *Angemeldet bleiben* erneuert sie alle 24 Stunden im Hintergrund.
4. **Seit 1.2.7** übersteht die Anmeldung auch Updates und Neustarts: Startet das Programm ohne Cookies, liest es sie im Hintergrund aus dem Mini-Browser (der behält seine eigene Steam-Anmeldung). Das Login-Fenster schließen zählt als *abgebrochen*.
5. **Rechtzeitig erneuert:** Bis zu drei Stunden, bevor die Steam-Anmeldung abläuft, holt das Programm im Hintergrund eine frische, ohne Free Packages zu unterbrechen. Dafür beim Anmelden einmal *Angemeldet bleiben* anhaken. Das kleine Browserfenster wird jetzt sauber geschlossen, damit die Anmeldung wirklich erhalten bleibt. **Nur Free Packages wartet:** Musst du dich doch neu anmelden, laufen Spielzeit und Achievements weiter. Nach der Anmeldung macht Free Packages beim selben Paket weiter. Keine Meldung hält mehr das ganze Programm an. (2.0.0)

## Suche und Filter

- Arten: Spiele, Demos (standardmäßig aus), DLC, Software, Soundtracks, Mods.
- Nur mit Achievements (an), nur mit Sammelkarten, Suchbegriff.
- **Nur Verschenk-Aktionen** (`free_only_promos`): nur zeitlich begrenzte -100-%-Angebote, kein Free-to-play.
- **Nur Wunschliste**, Ignorierte überspringen, Besitz überspringen.
- Eine SubID-Liste von **SteamDB** einfügen.

### Feinfilter für Free Packages (1.5.1)

- **Nach Bewertung, Tags und Sprache filtern:** Free Packages lassen sich nach Mindestbewertung (Anteil positiver Bewertungen, Mindestanzahl), gewünschten und unerwünschten Tags sowie Sprachen eingrenzen, auf Wunsch nur mit voller Sprachausgabe. Bei DLC und Demos ohne eigene Bewertungen zählt die Bewertung des Basisspiels. Nichts wird weggeworfen: Filter lockern, und die Titel sind sofort wieder da.
- **Playtests sind eine eigene Art:** standardmäßig aus. Offenen Playtests tritt das Programm direkt bei, bei geschlossenen fragt es nur an, wenn du das erlaubst. Sie zählen nicht zu Steams Aktivierungslimit.
- **Einlösen pausiert, während du spielst:** läuft ein Spiel, das das Programm nicht gestartet hat, wartet das Einlösen und geht weiter, sobald du es schließt, auf Wunsch erst nach ein paar Extraminuten. Standardmäßig an.
- **Nach dem Update:** der Katalog fragt Steam einmalig nach den Sprachen aller Titel (etwa 25 Minuten im Hintergrund). Alle Optionen stehen in `config.json` (`free_*`).

### Neue Gratis-Pakete live von Steam (1.8.4)

- **Minuten statt nächster Suchlauf:** Steam führt eine öffentliche Liste mit allem, was sich im Store ändert. Das Programm liest sie jetzt alle fünf Minuten, und ein neues Gratis-Paket kommt in Free Packages ganz nach vorn, vor die Tausenden, die schon warten. Bisher tauchte es erst auf, wenn die ganze Liste neu durchsucht wurde.
- **Ohne Anmeldung:** Die Liste wird anonym gelesen, ohne dein Konto, deinen Namen oder dein Passwort. Nur das Holen braucht wie bisher deinen Steam-Login.
- **Gratis, aber noch nicht erschienen:** Solche Pakete merkt sich das Programm und fügt sie hinzu, sobald sie erschienen sind. Was bei geschlossenem Programm passiert ist, wird beim nächsten Start nachgeholt.
- **Auch der Steam-Katalog bleibt frisch:** Dieselbe Liste nennt jedes Spiel, jeden DLC und jede Demo, die sich gerade geändert haben. Ist der Steam-Katalog eingeschaltet, schlägt das Programm sie im Store nach und schreibt die Antworten direkt in den Cache: Preis, Rabatt, Erscheinungsdatum, Bewertungen, neue Titel. Das normale Katalog-Update läuft weiter, für alles, was Steams Liste nicht mehr abdeckt.
- **Du entscheidest:** Neun Optionen im neuen Kasten *Live von Steam* in Free Packages: wie oft, was nach vorn kommt, was gemeldet wird, ob Funde sofort geholt werden, auch wenn Free Packages gerade nicht läuft (standardmäßig aus), und wie lange alles gemerkt bleibt.

### Jedes Spiel bringt seine Gratis-DLCs mit (2.4.6)

- **Erst das Spiel, direkt dahinter die DLCs:** Kommt ein Spiel dazu, fragt das Programm Steam, welche seiner DLCs gratis sind, und stellt sie als Nächste an. Das Basisspiel ist dann schon da, und „braucht das Basisspiel“ passiert bei ihnen nicht mehr.
- **Spiele, die du schon hast:** Sie werden im Hintergrund durchgesehen und nach 14 Tagen erneut. Funde stehen mit ihrer Zahl an Achievements in der Liste. Was Geld kostet, fliegt raus.
- **Gratis, aber nur über Steam:** Manche Gratis-DLCs haben im Web kein Paket, die kann nur Steam selbst hinzufügen. Sie stehen unter *Übersprungen*, ein Rechtsklick öffnet sie in Steam, und auf Wunsch macht das Programm das von selbst.
- **Du entscheidest:** Neun Optionen im neuen Kasten *Gratis-DLCs deiner Spiele*: welche Spiele, was nach vorn kommt, was ohne *Start* geholt wird, Meldungen und wie oft erneut geschaut wird.

### „19 noch nicht geladen“, obwohl alles da war (2.4.7)

- **Richtig gezählt:** Pakete aus dem Live-Datenstrom und Gratis-DLCs standen in der Liste, fehlten aber in der Zahl *Geladen*. Die Seite verlangte also nach Paketen, die kein Klick laden konnte. Jetzt zählt alles, was in der Liste steht, und es fehlt nur noch etwas, solange die Suche wirklich nicht fertig ist.
- ***ALLE laden* antwortet:** Während Pakete geholt wurden oder das Programm auf Steam wartete, zeigte ein Klick darauf gar nichts. Jetzt nennt eine kurze Meldung das Ergebnis.

### Das Fenster stand still, obwohl nur der Hintergrund arbeitete (2.5.3)

- **Free Packages:** Die Seite las Steams lange Paketliste immer wieder im Fenster selbst. Das passiert jetzt im Hintergrund und nur, wenn Steam die Liste geändert hat.
- **Inventar und Statistik:** Preise nach Gebühren werden einmal je Preis statt einmal je Zeile berechnet. Die Statistik wird neben dem Fenster gezählt.
- **Kein Spiel geht beim Update verloren:** Hatte Windows oder ein Aufräumprogramm den temporären Ordner geleert, konnten einzelne Spiele nicht an die neue Version übergeben werden. Der Ordner wird jetzt einfach neu angelegt.
- **Das Protokoll nennt den Schuldigen:** Antwortet das Fenster länger als 1,5 Sekunden nicht, steht im Protokoll auch, welcher andere Teil des Programms gerade beschäftigt war.

## Prüfungen vor dem Holen (0.6.2)

Das Programm fragt Steam, was du schon besitzt, was auf Wunsch- und Ignorierliste steht, und überspringt Pakete, die Steam ohnehin ablehnen würde (DLC ohne Hauptspiel, keine Store-Seite). Spart Zeit und Aktivierungen.

**DLC, Soundtracks und Mods (0.9.2):** Das Hauptspiel kommt aus Steams Store-Daten oder, bei Community-Mods, von der Store-Seite. Steam lehnt so ein Paket ohne Hauptspiel mit einem leeren HTTP 500 ab; das Programm prüft dann den Store, überspringt das Paket dauerhaft (*needs the base game …*) und wertet es nicht als Cooldown-Zeichen.

**Aus dem Katalog** (1.2.0): mit *Ganzen Steam-Katalog cachen* kommen Basisspiel und Kostenpflichtig/Kostenlos-Prüfung zuerst aus dem Katalog, und kostenlose Apps aus dem Katalog, die du noch nicht besitzt (0 € mit Paket, Free to Play), landen mit in der Liste.

**Free Packages: kostenlose Basisspiele, Spiele mit Preis, Erneut-versuchen-Knopf (0.9.3):**

- **Kostenloses Basisspiel zuerst:** Braucht ein DLC ein Basisspiel, das selbst kostenlos ist (Free-to-Play oder -100-%-Aktion), holt das Programm zuerst das Basisspiel und dann den DLC, statt den DLC für immer zu überspringen. Manche Free-to-Play-Spiele (z. B. *Simutrans*) lassen sich nur im Steam-Client hinzufügen – dann steht das beim DLC, und Rechtsklick › *Basisspiel in Steam hinzufügen (Client)* öffnet Steams Installationsfenster (einfach schließen, das Spiel bleibt in der Bibliothek).
- **Übersprungenes kommt von selbst zurück:** DLCs, die auf ein Basisspiel warten, stehen wieder unter *Offen*, sobald du das Basisspiel besitzt.
- **Spiele mit Preis werden nicht mehr versucht:** Steams „Gratis“-Suche listet auch Spiele im Gratis-Wochenende oder als Testversion (z. B. *Battlefield 6* für 17,49 €). Sie werden jetzt als *Kostet Geld* übersprungen, bevor das Programm überhaupt nach einer Lizenz sucht.
- **Erneut-versuchen-Knopf repariert:** *Übersprungene erneut versuchen ▾* öffnet ein Menü: alle übersprungenen Pakete (außer bereits vorhandenen und manuell übersprungenen) oder eine Art von Überspringen, jeweils mit Anzahl. Vorher holte er nur „abgelehnte“ Pakete zurück und schien deshalb nichts zu tun. „Kostet Geld“ wird nach einer Woche erneut geprüft.

**Geschützte Achievements erneut versuchen, echtes Neu laden bei Free Packages, Markierung (0.9.4):**

- **🔄 Neu laden fängt wirklich bei null an:** Eine kurze Abfrage fragt, was gelöscht werden soll: Such-Cache (Liste, Gesamtzahl, Achievement-Zahlen), App-Details-Cache (Preise, Basisspiele), automatisch Übersprungene (kostet Geld, Basisspiel fehlt, kein Gratis-Paket …) und auf Wunsch deine selbst Übersprungenen. Die Auswahl wird gemerkt. Schon hinzugefügte Titel bleiben immer. Die Zähler starten bei 0 und wachsen wieder, während der ganze Store durchsucht wird. *⚡ ALLE laden* behält dagegen alles und macht nur dort weiter, wo die letzte Suche aufgehört hat.
- **Markierung verschwindet:** Ein Klick irgendwo außerhalb einer Liste (darüber, auf einen Knopf, in eine andere Liste) oder auf eine leere Stelle der Liste hebt die markierte Zeile jetzt auf. Ein Eintrag aus dem Rechtsklick-Menü behält sie.

**Zähler während der Suche, Fenster auf dem richtigen Monitor (0.9.7):**

- **Zähler während der Suche:** *Geladen / Gesamt* zeigt Steams Gesamtzahl mit einem *~*, bis alle Seiten geladen sind (Steam schätzt sie nur), und *offen* zählt nur schon geladene Titel – dieselbe Zahl wie im Reiter *Offen*, z. B. *10.530 offen · ~13.104 noch nicht geladen*. Vorher zählten noch nicht geladene Titel als offen (23.634 statt 10.530). Die Fortschrittszeile lautet *Geladen: 11.600 / ~24.704*.
- **Fenster öffnen auf dem richtigen Monitor:** Zusatzfenster (Neu-laden-Abfrage, Verlauf, Lizenzen aufräumen …) und Meldungen öffnen mittig über dem Programmfenster, auf demselben Monitor. Vorher setzte Windows sie oben links auf den Hauptmonitor – lief das Programm im Vollbild auf einem zweiten Monitor, sah das wie ein Absturz aus.

**Ein klarer Grund statt „keine freie SubID“ (0.9.8):**

- **Klare Gründe statt „keine freie SubID“:** Bietet eine Store-Seite nichts zum Hinzufügen, sagt die Liste jetzt warum: *kostet Geld (17,49€, -75%)* bei Spielen, die nur reduziert sind oder ein Gratis-Wochenende haben, *Early Access ohne Kaufoption – wird nicht mehr an neue Spieler verkauft*, *aus dem Verkauf genommen*, *noch nicht erschienen (demnächst)*, *nur über den Steam-Client spielbar* oder *keine Kaufoption auf der Store-Seite – entfernt oder in deiner Region nicht verkauft*. Bezahltitel landen in der Gruppe *kostet Geld* und werden nach einer Woche neu geprüft.
- Schon früher übersprungene Einträge behalten ihren alten Text, bis du *Übersprungene erneut versuchen* nutzt.

**Early Access, geschlossene Playtests, Steam entscheidet über das Limit (1.0.0):**

- **Early Access wird jetzt erkannt:** 0.9.8 schrieb bei Idle Medieval Tavern noch „no free SubID“. Der Grund: Jede Steam-Store-Seite enthält eine Stilregel, die den Kaufkasten erwähnt – auch wenn die Seite gar keinen Kaufkasten hat –, und die Prüfung hielt das für einen. Jetzt zählt nur ein echter Kaufkasten, die Liste sagt also *Early Access ohne Kaufoption – wird nicht mehr an neue Spieler verkauft*. Weiß `/api/appdetails` nichts über eine App (aus dem Store genommene Spiele), wird zusätzlich die Store-Seite selbst gelesen statt „keine Store-Seite für dein Konto“.
- **Geschlossene Playtests:** Gridiron, NightSpawn und ähnliche Seiten bieten nur *Zugang anfordern* – die Liste sagt jetzt *geschlossener Playtest – nur über „Zugang anfordern“ auf der Store-Seite*.
- **Steam entscheidet über das Limit, nicht unser Zähler:** Der eigene Zähler (etwa 30 pro 90 Minuten) schätzt Steams Limit nur; manuelles Hinzufügen und die andere App können ihn vorauslaufen lassen (er zeigte 32/30, während Hinzufügen von Hand noch klappte). Sagt er „voll“, wird das nächste Paket trotzdem versucht: Nimmt Steam es an, entscheidet ab dann Steam, bis es selbst das Limit meldet – erst dann beginnt der Cooldown.

**Hol-Reihenfolge = Listen-Reihenfolge (1.0.3):**

- **Die sichtbare Spitze kommt zuerst dran:** Mit *Store-Suche: neueste* und der Liste nach Achievements sortiert holte die App die neuesten Titel (oft ohne bekannte Achievement-Zahl, also weit unten in der Liste), während sich oben in der Liste nichts bewegte. Jetzt holt sie Pakete genau in der Reihenfolge, die die Liste zeigt: Der oberste Titel wird geprüft, hinzugefügt und verschwindet aus *Offen*, dann rückt der nächste nach.

**Login-Seite trotz Login = Aktivierungslimit (1.0.5):**

- **Kein falsches „Session abgelaufen“ mehr:** Nach rund 30 Paketen in wenigen Minuten hat Steam die nächsten auf seine Login-Seite umgeleitet – obwohl der Login selbst in Ordnung war (die Prüfung sagte jedes Mal *eingeloggt*). Die App hielt das für eine abgelaufene Session, erneuerte sie immer wieder und verlangte am Ende neue Cookies. Jetzt prüft sie den Login: eingeloggt, aber trotzdem zur Login-Seite geschickt = Steams Aktivierungslimit, also startet der normale Cooldown und die Session bleibt unangetastet.

## Steams Grenze

Steam erlaubt etwa **30 Aktivierungen pro 90 Minuten** (gleitendes Fenster). Das Programm zählt selbst mit (`free_window_limit` / `free_window_minutes`, einstellbar) und wartet in der Pause (Standard 91 Minuten), statt Steam zu bombardieren.

## Fehler erklärt

Jede Steam-Antwort (alle 84 Kaufergebnis-Codes) wird in Klartext gezeigt, gruppiert (Grenze, schon im Besitz, Regionssperre, …). **HTTP 403 bei gültigem Login** = dieses Paket ist gesperrt, es wird übersprungen. Wird ein Paket abgelehnt, entscheiden zufällige andere (`free_random_checks`, ab Werk 2): Klappt eines, wird das abgelehnte übersprungen, sonst macht das Programm Pause. Rechtsklick › *Überspringen* / *Erneut versuchen* von Hand.

**Kein Internet (0.8.9):** Ist Steam gar nicht erreichbar, zählt das nicht als Ablehnung. Das Programm zeigt *Kein Internet*, wartet, bis die Verbindung zurück ist, und versucht dann dasselbe Paket erneut. Ausfälle lösen deshalb nie eine Pause oder ein automatisches Überspringen aus.

## Nur Pakete holen (seit 1.0.5)

*Start* holt nur Pakete. Mit eingeschalteter Dauerlauf-Schleife (`pipeline_loop`) werden nach dem Cooldown automatisch die nächsten Pakete geholt. Achievements und Spielzeit startest du getrennt in ihren eigenen Tabs; die frühere Automatik-Kette (Bibliothek neu laden → Achievements → Spielzeit) wurde in 1.0.5 entfernt.

## Wächter (0.6.9)

Prüft alle N Stunden auf neue Verschenk-Aktionen (`free_watch_hours`, 0 = aus) und holt sie (oder meldet sie nur).

## Gratis-Lizenzen aufräumen (0.7.0)

Listet die Gratis-Lizenzen deines Kontos mit Art (Spiel, Demo, DLC, Software) und Achievements. Entferne, was du nicht willst (z. B. alle Demos). **Spiele mit Achievements sind standardmäßig geschützt.**

**Warum zeigte Free Packages plötzlich ~29.000 statt ~24.700 Einträge?** Bis 1.4.4 übernahm der Gesamt-Steam-Katalog rund 4.600 angekündigte, aber unveröffentlichte (*Demnächst verfügbar*) Spiele, die Steam kostenlos nennt. Demos waren nicht dabei. Seit 1.4.5 bleiben sie im Cache und erscheinen erst, wenn sie veröffentlicht sind.

## Gratis-Spiele anderer Läden (2.6.4)

Schaut nach, was Epic, GOG und Prime Gaming gerade verschenken, und sagt es dir. Dafür ist keine Anmeldung bei diesen Läden nötig, und es wird nichts für dich abgeholt: Der Knopf öffnet die Laden-Seite, den Rest machst du. Prime braucht eine bezahlte Amazon-Prime-Mitgliedschaft, und Amazon nennt kein Ablaufdatum.

- **Eine Liste für drei Läden:** *Free Packages → Epic, GOG, Prime* zeigt, was Epic, GOG und Prime Gaming gerade verschenken, bis wann, und was angekündigt ist. Ein Klick öffnet die Laden-Seite.
- **Sagt rechtzeitig Bescheid:** Neue Gratis-Spiele werden am PC, auf dem Handy und auf Wunsch bei Discord und Co. gemeldet. Unter „Erweitert“ gibt es dazu eine Erinnerung vor dem Ende und angekündigte Spiele. Was du abhakst, wird nie wieder erwähnt.
- **Keine Anmeldung, kein Abholen:** Die App liest nur öffentliche Seiten der Läden. Das Spiel holst du selbst; sie ist der Kumpel, der „Gratis-Pizza!“ ruft, sie dir aber nicht nach Hause trägt.
- **Ehrlich bei Prime:** Amazon nennt nur den Tag, an dem ein Spiel beginnt, nie das Ende. Deshalb steht dort „Ende nicht genannt“. Prime-Spiele brauchen eine bezahlte Amazon-Prime-Mitgliedschaft.
