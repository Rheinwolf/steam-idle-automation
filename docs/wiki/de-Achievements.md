# Achievements 🏆

> Achievements sind **standardmäßig aus**. Sie freizuschalten ist deine Entscheidung – viele Spieler sehen es als Schummeln im eigenen Profil, und manche Spiele reagieren darauf.

## Modi

- **Nur Achievements:** Das Programm geht Spiele mit Achievements durch und schaltet sie frei, ohne Spielzeit zu idlen (5-Sekunden-Sitzung pro Spiel).
- **Achievement-Ansicht pro Spiel** (3.1.0): Rechtsklick auf ein Spiel › *Achievements …* zeigt jedes Achievement mit seiner Freischaltquote. Einzelne Achievements freischalten oder **wieder sperren**.
- **Natürlich freischalten** (3.1.1): die häufigsten Achievements zuerst (nach weltweiter Quote) mit zufälliger Pause dazwischen – sieht aus wie echtes Spielen statt 50 Trophäen in einer Sekunde.

## Einstellungen

| Einstellung | Bedeutung |
|---|---|
| Gleichzeitig (`achievements_max_parallel`) | getrennt von Spielzeit, Standard 1 |
| Maximal pro Spiel (`achievements_max`) | `0` = alle |
| Pause dazwischen (`achievements_delay_seconds`) | Sekunden zwischen zwei Achievements |
| Zufällig bis (`achievements_delay_max_seconds`) | beim natürlichen Freischalten: zufällige Pause zwischen beiden Werten |
| Natürliche Reihenfolge (`achievements_natural`) | häufige zuerst |
| Reihenfolge (`achievements_order`) | Fortschritt, meiste/wenigste Achievements, meiste offen, Name, zufällig |

## Freischalt-Tempo wie durchgespielt (3.9.7)

Für den Achievements-Modus: Reihenfolge und Pausen folgen einem echten Durchspielen statt einer festen Sekundenzahl. Jedes Spiel bleibt die ganze Zeit offen und belegt seinen Platz. Gedacht für Einzelspieler-Achievements auf deinem eigenen Konto; die Ausschlussliste (Multiplayer- und Anti-Cheat-Spiele) gilt weiterhin.

- **Reihenfolge und Pausen aus den weltweiten Freischaltquoten:** häufige Achievements zuerst, und je seltener das nächste ist, desto länger die Pause. Du gibst die Stunden pro Spiel oder die durchschnittlichen Minuten pro Achievement vor.
- **Oder wie im öffentlichen Profil eines Freundes:** dieselbe Reihenfolge und dieselben Pausen wie bei seinen Freischaltzeiten, auf Wunsch schneller. Achievements, die dem Freund fehlen, und Spiele, die das Profil nicht zeigt, folgen den weltweiten Quoten oder bleiben gesperrt – deine Wahl.
- **Standardmäßig aus, jeder Wert einstellbar:** neue Gruppe *Freischalt-Tempo (wie durchgespielt)* in den Einstellungen mit zufälliger Abweichung, kürzester und längster Pause und Live-Vorschau (`ach_pace_*` in `config.json`). Die Ausschlussliste gilt weiterhin, ein gestoppter Lauf geht später weiter, und Steam zeigt wie immer das echte Freischaltdatum.

## Freischalt-Tempo nach echten Profilen (4.9.2)

- **Mehrere Profile:** Bis zu fünf öffentliche Profile können als Vorlage dienen. Die App nimmt das erste, das passt, oder das mit den meisten Achievements. Sie übergeht Profile, die privat sind, zu wenige Uhrzeiten haben oder die meisten Achievements im selben Moment bekamen.
- **Passt zu deiner Zeit:** Übernimm Reihenfolge und Pausen oder nur die Reihenfolge, und strecke oder stauche die ganze Vorlage auf deine Wunschstunden. Achievements, die dem Profil fehlen, können dazwischen kommen, wo ihre weltweite Quote passt. Auf Wunsch wird nachts nichts freigeschaltet.
- **Vorschau je Spiel:** „Tempo-Vorlage“ in den Achievements eines Spiels zeigt Reihenfolge, Pause und voraussichtliche Zeit, bevor etwas passiert. Jedes Spiel kann sein eigenes Profil haben.
- **Wenig wird gespeichert:** Nur die Achievement-Namen und die Sekunden dazwischen, kein Name, keine SteamID, kein Datum. Ein pausiertes Spiel macht mit derselben Vorlage weiter, auch offline (30 Tage, einstellbar, auf der Cache-Seite löschbar).

## Schnellste 100 %, Anleitungssuche und Achievements im Zeitverlauf (4.0.8)

- **Welches Spiel ist fast fertig?** *Schnellste 100 % …* in der Übersicht und in der Statistik sortiert deine unfertigen Spiele danach, wie viel noch im Weg steht, berechnet aus den weltweiten Freischaltquoten der Achievements, die dir noch fehlen. Der Aufwand ist eine Punktzahl zum Vergleichen, keine Stundenzahl.
- **Eine Anleitung zu jedem Achievement:** *Anleitung suchen* öffnet eine Suche nach genau diesem Achievement, bei Steam, Google, DuckDuckGo, Bing, YouTube oder unter einer eigenen Adresse.
- **Achievements im Zeitverlauf:** ein Balkendiagramm in der Statistik zeigt deine Freischaltungen pro Tag, Woche, Monat oder Jahr, mit bestem Tag und Tagen in Folge. Mit API-Key kommen die Zeiten von Steam, ohne aus den Dateien des Steam-Clients auf diesem PC. Alle Optionen stehen in den Einstellungen (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listen

Reiter **Alle / Offen / Fertig / Geprüft / Übersprungen**. *Geprüft* sind Spiele, bei denen nichts freigeschaltet werden konnte (z. B. servergeschützte Achievements).

- **Geschützte erneut versuchen:** Die Achievements-Reiter haben einen neuen Knopf *🔁 Geschützte erneut versuchen (n)*, wie *Übersprungene erneut versuchen* bei Free Packages. Er schickt jeden Titel aus *Geprüft* zurück nach *Offen*, und der nächste Achievements-Lauf prüft ihn noch einmal gegen Steams aktuelle Liste. Achievements, die Steam als geschützt markiert (nur der Server darf sie vergeben), kann trotzdem kein Tool freischalten – ein neuer Versuch hilft, wenn ein Spiel aktualisiert wurde oder vorher etwas schiefging. (3.3.7) Seit 3.3.9 erscheint der Knopf *🔁 Erneut versuchen ▾* nur im Reiter *Geprüft*, mit Abstand und ohne Zahl; sein Menü bietet alle geschützten Titel, ein einzelner Titel geht per Rechtsklick.
- **Keine Lizenz:** Nach einem Gratis-Wochenende, einer Rückgabe oder einer Leihgabe bleibt das Spiel in der Liste, aber Steam startet es nicht mehr. Solche Spiele gelten als geprüft, statt in jedem Lauf zu scheitern, und kommen von selbst zurück, sobald du sie besitzt. (4.1.8)
- **Der Lauf geht weiter:** Achievements eines DLCs, das nicht auf deinem Konto ist, schaltet Steam nicht frei, und das Programm klopfte trotzdem bei jedem einzelnen an. Jetzt fragt es Steam vorher, lässt sie aus, hakt das Spiel ab, sobald alles andere frei ist, und gibt den Platz dem nächsten. Auch vom Entwickler archivierte Achievements werden ausgelassen. (4.8.3)
- **„Fehlende DLCs“:** Ein Knopf über der Achievement-Liste zeigt jedes solche DLC mit Spiel, Zahl der Achievements und Preis. Ein kostenloses öffnet sich mit einem Klick in Steam; von selbst kauft oder holt das Programm nie etwas. (4.8.3)
- **Kommt von selbst zurück:** Sobald das DLC auf dem Konto ist, 10 Minuten nachdem du es in Steam geöffnet hast oder nach 7 Tagen ist das Spiel wieder offen. Alles ist einstellbar und abschaltbar. (4.8.3)
- **Keine Pause nach einer Ablehnung:** Lehnt Steam ein Achievement ab, wartet das Programm vor dem nächsten nicht mehr. (4.8.3)
- **Zeilennummern:** Die Zahl ganz links zeigt die Stelle in der gerade angezeigten Liste. Sie dient nur der Orientierung beim Scrollen und sortiert nichts; die Reihenfolge kommt aus dem Auswahlmenü. In den Einstellungen abschaltbar. (4.1.9)

## Geschützte Achievements

Manche Spiele halten Achievements auf ihren Servern. Das Programm liest Steams Schema (`appcache/stats/UserGameStatsSchema_<id>.bin`) und überspringt sie, statt es immer wieder zu versuchen. Spiele, die Steam ablehnt (z. B. Init-Fehler), werden für den aktuellen Durchlauf übersprungen.

## Zahlen vorab

Mit API-Key siehst du *freigeschaltet / gesamt* für jedes Spiel sofort, und Spiele mit 100 % werden automatisch übersprungen. Ohne Key zeigen nur Spiele Zahlen, die Steam schon zwischengespeichert hat.

**Zwei Achievement-Zählungen** (3.5.2): *Ganze Bibliothek* zählt jedes Achievement jedes Spiels, das du besitzt. *Wie das Steam-Profil* lässt Spiele weg, die im Store mit "Steam is learning about this game" markiert sind – die zählt Steam in der Achievement-Vitrine und bei den abgeschlossenen Spielen nicht mit. Jede Zählung ist in den Einstellungen neben *Natürlich freischalten* einzeln an- und abschaltbar. Die erste Prüfung liest eine Store-Seite alle 2 Sekunden und wird dann gemerkt (`profile_features_cache.json`). Spiele ohne Store-Seite lassen sich nicht prüfen und werden mitgezählt. Seit 3.5.6 zeigen die Einstellungen, wie weit diese Prüfung ist (*x von y Spielen geprüft*), und *Prüfung neu starten …* löscht den Cache komplett und prüft alle Spiele neu. Seit 3.5.6 wird die Store-Seite jedes Spiels gelesen; „mehr als 100 Achievements“ oder Sammelkarten beweisen nicht, dass ein Spiel zählt.

**Ganzer Steam-Katalog** (3.6.2): Mit *Ganzen Steam-Katalog cachen* prüft die App nicht nur deine Bibliothek, sondern jede App auf Steam – deine eigenen Spiele zuerst, dann der Rest. Neue Spiele sind dann schon bekannt, wenn sie ankommen. *Katalog aktualisieren* fragt nur neue und geänderte Apps ab (auch von selbst einmal am Tag), *Katalog neu erstellen …* löscht `steam_catalog.json` und `profile_features_cache.json` und fängt bei null an. Der erste komplette Durchlauf dauert etwa zwei Tage im Hintergrund. Braucht Web-API-Key und SteamID64.

**Alles im Katalog** (3.6.3): der Katalog merkt sich auch die Store-Angaben jeder App – Art (Spiel, Demo, DLC, Mod, Software, Soundtrack …), Preis, Rabatt und ob sie Achievements oder Sammelkarten hat. Achievement-Zahlen und Steam-Profil-Prüfung werden nur für Apps mit Achievements abgefragt. *Katalog-Statistik …* zeigt die Summen.

**Steam-Profil-Prüfung umfasst wieder den ganzen Katalog (Zahlen zuerst, 429 bremst)** (3.7.1): Spiele, die im Store *Steam-Errungenschaften* haben, werden auch geprüft, solange ihre genaue Anzahl noch fehlt, und die Prüfung nimmt den ganzen Katalog auf, sobald die Zahlen da sind, statt auf die Store-Details zu warten.

**Achievement-Potenzial** (3.6.3): der Achievements-Tab zeigt jetzt auch, wie viele Achievements du hättest, wenn alle Free Packages eingelöst und jedes Achievement darin freigeschaltet wäre (*Potenzial …*: deine Achievements, die Free Packages, die du noch nicht besitzt, deren Achievements, die Summe, was noch offen ist und die Free Packages mit den meisten Achievements). Apps, die du schon besitzt, zählen nur einmal.

**Tabelle: was auf ganz Steam möglich ist** (4.6.4): **Alles auf einen Blick:** Eine kleine Tabelle im Achievements-Reiter hat drei Zeilen: *Bibliothek*, *Mit allen Free Packages* und *Alle Spiele auf Steam*. Jede zeigt die Spiele, ihre Achievements, was du davon schon hast, und unter *Zählt für Steam* den Teil, der in deinem Profil auftaucht. Jede Zeile enthält die darüber. **Keine erfundenen Zahlen:** Die letzte Zeile braucht den gecachten Steam-Katalog; bis dahin steht das dort, statt einer Null. Solange Spiele ungeprüft sind, heißt *≥* „mindestens“. Spiele, die es nicht mehr zu kaufen gibt, bleiben draußen, und ein Hinweis nennt, wie viele Achievements das sind. **Einstellbar:** Der Knopf *Tabelle* klappt sie weg; Spalten, nicht mehr verkaufte Spiele und Demos lassen sich in den Einstellungen umschalten. In einem niedrigen Fenster geht die Liste vor, ein Klick auf den Knopf zeigt die Tabelle trotzdem.

## Statistik- & Achievement-Editor (3.8.0)

Rechtsklick auf ein Spiel → *Statistiken bearbeiten (Werte ändern) …* öffnet alle Statistiken des Spiels: Name, aktueller Wert, Standardwert und die Grenzen, die das Spiel vorgibt. Zeile antippen, neuen Wert eintippen (`1 000`, `1,5` und `1.5` funktionieren) und *Speichern* drücken. Bevor etwas zu Steam geht, prüft das Programm die Regeln des Spiels: unter dem Minimum, über dem Maximum oder kleiner als vorher bei einer Statistik, die nur steigen darf, wird gesperrt; ein größerer Sprung als das Spiel pro Speichern erlaubt oder eine sehr große Änderung zeigt eine Warnung. 🔒 markiert geschützte Statistiken (nur der Server des Spiels darf sie ändern), ⌀ Durchschnittswerte (nur lesbar).

Vor jedem Speichern landen die alten Werte in `stats_backups/<AppID>/` im Datenordner; *Sicherung …* holt sie zurück. *Alles zurücksetzen …* (vorher in den Einstellungen einschalten) setzt jede Statistik zurück, auf Wunsch auch jedes Achievement – das kann Steam nicht rückgängig machen. Alle Optionen stehen unter *Einstellungen → Statistik- & Achievement-Editor*; siehe die [Einstellungs-Referenz](de-Settings-Reference).

## Achievement-Sets mit Zielen (4.9.7)

- **Reiter „Sets“:** Rechtsklick auf ein Spiel → Achievements → „Sets“. Jedes Update, jedes DLC und jede Klasse, die Steam als Set führt, bekommt eine eigene Zeile mit Balken, dem, was noch fehlt, und dem, was unerreichbar ist.
- **Ein Ziel je Set:** 50%, eine feste Zahl oder 0, damit ein Set zu bleibt. „Bis zum Ziel freischalten“ schaltet genau so viel frei, standardmäßig die häufigsten zuerst.
- **Der Lauf hält sich daran:** Sind alle Sets am Ziel, wird das Spiel abgehakt und der Platz geht ans nächste. Ein neues Ziel öffnet es wieder.
- **Auch von Hand:** Achievements fehlender DLCs und archivierte sind mit 🧩 markiert und werden beim Freischalten von Hand ausgelassen, wie es der Lauf schon tat.
- **Ein ehrliches Ergebnis:** Nach dem Speichern sieht das Programm noch einmal nach und sagt, wie viele Steam ausgelassen, abgelehnt oder zurückgenommen hat.
