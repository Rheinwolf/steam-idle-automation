# Daten und Datenschutz

## Wo liegen meine Daten?

Standardmäßig in **`Dokumente/Steam Idle Automation`** – gemeinsam für alle Versionen. *Einstellungen → Datenordner* kann umstellen auf: neben dem Programm (portabel), den App-Daten-Ordner des Systems oder einen beliebigen Ordner. Vorhandene Dateien werden kopiert, nichts gelöscht.

## Dateien

| Datei | Inhalt |
|---|---|
| `config.json` | alle Einstellungen |
| `done.json` / `achievements_done.json` | fertige Spiele (damit du stoppen und weitermachen kannst) |
| `claimed_free.json` | geholte und übersprungene Gratis-Pakete, Aktivierungszähler |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Zwischenspeicher von Steam-Store-Daten; `free_cache.json` und `appdetails_cache.json` werden lesbar gespeichert, ein Eintrag pro Zeile (0.9.5) |
| `steam_catalog.json` (1.1.9) | alle Caches, in einem eigenen Ordner (Standard `<Datenordner>\cache`, in den Einstellungen änderbar); neu in 1.1.9: `steam_catalog.json` = jede App auf Steam mit ihrer Achievement-Zahl |
| `steam_cache.db` (1.3.1) | jeder Cache in einer SQLite-Datei im Cache-Ordner (Katalog, Profil-Prüfung, Free-Packages-Suche, Store-Details, Preise, Tags, Lizenzarten); die JSON-Caches oben werden einmal übernommen und danach gelöscht. *Einstellungen → Cache-Verwaltung*: aktualisieren, löschen, als JSON exportieren, nur Arbeitsspeicher |
| `store_pictures.db` (2.1.4) | Spielbilder (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Spieleliste, Steam-Familie, Wunschliste, Inventar, Marktpreise, Bestand des Tauschbots, Neueste Mod-Versionen |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping-Verlauf. Wie lange Handy und PC für ihre Antworten gebraucht haben. Die Handy-App zeigt es an. Es gibt ihn nur hier: „Aktualisieren“ ändert nichts, und Löschen ist endgültig. |
| `net_history` / `steam_cache.db` (2.8.5) | Internet-Ausfälle: Beginn, Ende, Dauer und das Ergebnis des Vergleichs mit Steam. Es gibt sie nur hier, Löschen ist also endgültig. |
| `store_pictures.db` (1.7.4) | Bilder des ganzen Steam-Stores, nur wenn du sie eingeschaltet hast |
| `family.json` (1.6.9) | Steam-Familie: Mitglieder, geteilte Spiele, zuletzt gespielt |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Änderungsprotokoll, von GitHub geladen |
| `steam_packages` / `steam_cache.db` (2.1.9) | Paket-Katalog: jedes Paket von Steam: Name, Preis, Inhalt, auch außerhalb des Stores. Aktualisieren fragt Preise und Änderungen ab und löscht nichts. |
| `price_history` / `steam_cache.db` (2.3.8) | Preisverläufe: was Gegenstände früher gekostet haben und was dein Inventar wert war. Aktualisieren markiert sie als alt, beim nächsten Ansehen wird Steam neu gefragt; verloren geht nichts. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Verlauf des Inventars: Wie viele du von jedem Gegenstand wann hattest, mit Preisen. Es gibt ihn nur hier: „Aktualisieren“ ändert nichts, und Löschen ist endgültig. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam-Markt: jeder Gegenstand des Steam-Markts mit Preis und Angeboten. Aktualisieren geht den Markt neu durch und löscht nichts. |
| `market_history.db` (2.4.4) | Preisverläufe des Markts: Was jeder Gegenstand auf dem Steam-Markt früher gekostet hat, in einer eigenen Datei (market_history.db). Aktualisieren lädt weiter, was noch fehlt. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Deine Freundesliste und die Sammelkarten der Leute, mit denen du verglichen hast. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Deine Freundesliste und die Stunden deiner Freunde in ihren Spielen, so wie Steam sie allen zeigt. Namen und Stunden deiner Freunde gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Das Handy speichert nichts davon. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Wie viele Achievements deine Freunde in ihren Spielen haben, so wie Steam sie allen zeigt. Namen deiner Freunde und ihre Achievements gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Steam zeigt beides ohnehin allen, und das Handy speichert nichts davon. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Deine gespeicherten Gruppen für den Spieleabend: ein Name und die SteamIDs der Freunde darin, dazu wer zuletzt angehakt war. Was der Shop zu einem Spiel sagt, wird ein paar Stunden aufgehoben. Es bleibt auf diesem PC. Namen deiner Freunde und welche Spiele sie haben gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Steam zeigt beides ohnehin allen, und das Handy speichert nichts davon. |
| `purchases.json` (3.3.0) | Deine Käufe bei Steam: Tag, Name, Preis und Nummer des Vorgangs, dazu welches Spiel du für einen Namen gewählt hast. Keine Zahlungsdaten. Es bleibt auf diesem PC. |
| `card_watch.json` (3.3.1) | Je Steam-Konto: wann der Kartenwächter zuletzt nachgeschaut hat, welche Spiele noch Karten hatten und welche du von Hand gestoppt hast. Es bleibt auf diesem PC. |
| `wish_prices.json` (3.3.3) | Je Steam-Konto: deine Wunschpreise, die Tiefstpreise der Spiele auf deiner Wunschliste und welche Angebote schon gemeldet wurden. Es bleibt auf diesem PC. |
| `steam_level.json` (3.3.5) | Je Steam-Konto: dein Level, deine XP Tag für Tag und wie viele Abzeichen du hast. Es bleibt auf diesem PC. |
| `steam_check.json` (3.3.7) | Was aus jeder Frage an Steam geworden ist, wie lange die Antwort dauerte, wann sie zuletzt in Ordnung war und für welches Steam-Konto. Nie, was in den Antworten steht. Es bleibt auf diesem PC. |
| `shot_guard.json` (3.3.8) | Welche Screenshots kopiert wurden, unter welchen Namen, und der Ordner jedes Spiels. Keine Bilder. Es bleibt auf diesem PC. |
| `room_guard.json` (3.4.0) | Welche Laufwerke als fast voll gemeldet wurden, und wann. Es bleibt auf diesem PC. |
| `play_diary.json` (3.4.1) | Welche Spiele du selbst gespielt hast, von wann bis wann. Es bleibt auf diesem PC; gekoppelte Handys können es ansehen, solange du das nicht abschaltest. |
| `trophies.json` (3.4.3) | Deine freigeschalteten Achievements mit Namen und Seltenheit, eine Liste je Steam-Konto. Sie bleibt auf diesem PC; gekoppelte Handys können sie ansehen, solange du das nicht abschaltest. |
| `shame_pile.json` (3.4.4) | Die Zustände, die du von Hand gesetzt hast, und wie hoch der Stapel an jedem Tag war, je Steam-Konto. Sie bleibt auf diesem PC; gekoppelte Handys können den Stapel ansehen, solange du das nicht abschaltest. |
| `gone_games.json` (3.4.7) | Was Steams Shop zuletzt zu jedem deiner Spiele gesagt hat, seit wann ein Spiel weg ist und die letzten Änderungen, je Steam-Konto. Sie bleibt auf diesem PC; gekoppelte Handys können die Liste ansehen, solange du das nicht abschaltest. |
| `addons.json` (3.4.9) | Die DLCs deiner Spiele, ihre letzten bekannten Preise, welche dir gehören und welche neu sind, je Steam-Konto. Das bleibt auf diesem PC; gekoppelte Handys dürfen die Listen ansehen, außer du schaltest das ab. |
| `launch_options.json` (3.5.0) | Steams Startoptionen, wie das Programm sie zuletzt gelesen hat, was noch aufs Schreiben wartet und die Änderungen des letzten Jahres, je Steam-Konto. Der Ordner `launch_backups` daneben enthält Kopien von Steams Datei von vor jedem Schreiben. Beides kann Passwörter enthalten, wenn du welche in eine Startoption geschrieben hast. Es bleibt auf diesem PC. |
| `players_now.json` (3.5.2) | Wie viele Menschen jedes deiner Spiele gespielt haben: die letzte Zahl, der beste Wert jedes Tages, der höchste gesehene Wert und die Meldungen dazu. Steam wird nur nach der Nummer eines Spiels gefragt, nie mit deinem Konto. |
| `cloud_saves.json` (3.5.3) | Welche deiner Spiele Dateien in der Steam-Cloud haben, wie viele und wie groß, und welche davon wann kopiert wurden. Die Kopien selbst liegen in dem Ordner, den du gewählt hast. Das Programm fragt Steams eigene Seite mit deinem Web-Login, sonst erfährt niemand davon. |
| `jotter.json` (3.5.5) | Was du zu jedem Spiel geschrieben hast, deine Note, ob es angeheftet ist und wann du es zuletzt geändert hast. Von gelöschten Notizen bleibt nur die Uhrzeit, damit eine ältere Kopie sie nicht zurückbringt. Nichts davon geht an Steam oder sonst wohin. |
| `other_shops.json` (3.5.6) | Die Spiele der anderen Läden, wie sie zuletzt gelesen wurden: Name, Laden, ob installiert, deine Stunden dort und welche Treffer schon gemeldet wurden. Keine Ordner und keine Zugangsdaten. Nichts davon geht an Steam, an die Läden oder sonst wohin. |
| `companions.json` (3.5.8) | Die Programme, die du hinzugefügt hast: Name, Datei, Startoptionen, Ordner, Spiele und was am Ende passiert, dazu der Verlauf der Starts und Enden. Bleibt auf diesem PC; Handys bekommen nur Namen und Zustände. |
| `mod_watch.json` (3.5.9) | Deine Workshop-Mods: Nummer, Name, Spiel, Größe, letzte Änderung, seit wann eine verschwunden ist und welche eine Kopie haben. Bleibt auf diesem PC; Steam wird nur mit den Nummern der Mods gefragt. Die Kopien liegen in dem Ordner, den du gewählt hast. |
| `languages/` (3.6.0) | Sprachen, die du nachgeholt hast. Das Programm lädt sie von GitHub. Eigene Sprachdateien kannst du auch dort hineinlegen, Updates lassen sie in Ruhe (3.6.5). |
| `downloads.json` (3.4.6) | Welche Spiele Steam geladen hat, mit Größe, Dauer und Tempo, ein Jahr lang, wenn du nichts anderes wählst. Sie bleibt auf diesem PC; gekoppelte Handys können sie ansehen, solange du das nicht abschaltest. |
| `friend_status.json` (3.2.9) | Dein Steam-Status von vor dem Lauf, je Steam-Konto, damit er auch nach einem Absturz zurückkommt. Er bleibt auf diesem PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Deine Abzeichen, die Karten darin und was die fehlenden auf dem Markt kosten. |
| `game_news` / `steam_cache.db` (3.2.4) | Titel und erste Worte der neuesten Beiträge zu deinen Spielen. Geleert füllt er sich von selbst wieder; Gelesen-Marken und Sterne bleiben. |
| `market_watch.json` (2.6.1) | Merkliste / Preisalarm |
| `own_games.json` (1.7.2) | deine eigenen Spiele der letzten Minuten, damit das nächste Programm sie nicht für ein anderes Gerät hält |
| `eta_stats.json` | was die Zeitschätzung gelernt hat |
| `window_python.json` | wo das Fenster zuletzt war (Monitor, Position, Größe, maximiert/Vollbild) |
| `first_seen.json` | wann ein Spiel zuerst auftauchte (Rückerstattungs-Schutz) |
| `own_prices.json` | deine eigenen Preise (Ziel Preis pro Stunde) |
| `own_times.json` (1.6.4) | deine eigenen Durchspielzeiten |
| `rank_hunter.json` (1.9.5) | gemessene Gesamtspielzeit und die letzte Antwort von Steam Ladder; dein Platz bei jedem Blick (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | Gedächtnis von Wächter und Schnäppchen-Alarm |
| `release_calendar.json` (2.8.1) | Termine des Erscheinungskalenders, bereits Gemeldetes, stumme Spiele |
| `news_marks.json` (3.2.4) | Neuigkeiten deiner Spiele: welche Beiträge du gelesen hast, Spiele mit Stern und ausgeblendete Spiele |
| `perfect_games.json` (3.2.0) | Spiele mit 100 % samt Zahl ihrer Achievements, und welche davon sie verloren haben |
| `free_live.json` (1.8.4) | Live-Funde und noch nicht erschienene Gratis-Pakete (Steams Änderungsliste) |
| `phone_push.json` (1.8.8) | wartende Push-Meldungen, Zähler für heute und Zeitpunkt des Offline-Alarms |
| `morning_report.json` (1.9.6) | Foto deiner Bibliothek für den Guten-Morgen-Bericht und der letzte Bericht |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: Schlüssel und Chats dieses PCs, verschlüsselt, und versiegelte Briefe, die noch auf ihren Empfänger warten |
| `rgb_restore.json` (2.0.9) | Die alte PC-Beleuchtung, damit sie zurückkommen kann; nur da, solange das Programm sie steuert |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam-Anmeldung übers Handy: Diese Anmeldung verschlüsselt merken und selbst erneuern |
| `keys_redeemed.json` | eingelöste Keys, **maskiert** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | Zertifikat der Handy-Fernbedienung |
| `steam_idle.log` (+ Teile) | Log-Datei |
| `self_destruct_….log` (2.6.6) | Selbstzerstörungsmodus: Absturz-Protokolle, eins je Lauf |
| `self_destruct_backup/` (2.6.6) | Selbstzerstörungsmodus: Kopien von Einstellungen, Listen und Datenbanken vor den letzten drei Starts |
| `accounts/` (1.5.9) | Listen und Einstellungen der gerade nicht benutzten Konten, ein Ordner je Konto, Geheimnisse verschlüsselt; in `steam_backup/` liegen die Sicherungen der Steam-Einstellungen. Das Umzugspaket enthält nur die Login-Daten des gerade benutzten Kontos |
| `version_backups/`, `version_back_*.json` (2.2.0) | Downgrade: Vor einem Downgrade Einstellungen und Listen kopieren |
| `screenshots/` (1.6.3) | Sicherungen gelöschter Screenshots (`shots_backup_dir` ändert den Ordner). Namen von Workshop-Inhalten werden ohne dein Konto bei Steam erfragt und zwischengespeichert |
| `control_….json` (1.5.5) | wie die Kommandozeile das laufende Programm findet (Port und Einmal-Schlüssel, nur für dich lesbar, wird beim Beenden gelöscht) |
| `savegames/`, `collections_backup/` | Sicherungen, auch die automatischen (3.3.4) |
| `location.json` (pro Benutzer) | welcher Datenordner aktiv ist |

## Lesbare, sortierte Dateien (1.1.7)

Alle JSON-Dateien werden lesbar gespeichert, ein Eintrag pro Zeile, die Einträge sortiert von A bis Z und 0 bis unendlich (AppIDs nach Zahlenwert: 9, 10, 100). Ein neuer Eintrag, zum Beispiel ein neu geprüftes Spiel, landet an seinem Platz statt am Ende. Listen, deren Reihenfolge etwas bedeutet (Sammlungsregeln, Suchergebnisse, Zeitverläufe), behalten ihre Reihenfolge. Die Log-Datei wird nicht verändert.

## Sicheres Speichern und Wiederherstellen (1.0.2)

- Jede Datei wird zuerst in eine temporäre Datei mit eindeutigem Namen geschrieben, geprüft und erst dann ausgetauscht. Absturz, Stromausfall oder volle Festplatte lassen die vorige Fassung unangetastet.
- Vor jedem Speichern bleibt die letzte gute Fassung als `<Datei>.bak` erhalten (eine Kopie pro Datei). Ist eine Datei beim Start beschädigt, stellt das Programm sie automatisch aus `.bak` wieder her, behält die beschädigte als `<Datei>.corrupt` und sagt dir Bescheid.
- Schlägt das Speichern fehl (Festplatte voll, keine Schreibrechte), erscheint eine klare Meldung – es wird nie als gespeichert angezeigt.

## Was geht wohin

- Das Programm spricht **nur** mit Steam (Store, Community, Web API) und – wenn du es nutzt – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder und GitHub (Update-Prüfung).
- Wenn du für Updates Push wählst (1.8.5), auch mit ntfy.sh: Der Dienst sieht deine IP-Adresse und die Version des Programms. Mehr bekommt er vom Programm nicht.
- Keine Telemetrie, kein Konto bei uns, keine Cloud.
- Handy-Fernbedienung: Handy ↔ PC direkt, verschlüsselt.
- Handy-Fernbedienung unterwegs (2.1.6, nur wenn du sie einrichtest): Versiegelte Nachrichten laufen über dein eigenes Cloudflare-Konto. Cloudflare sieht Internetadressen, Zeit und Größe, aber nicht den Inhalt.
- Internet und IP-Adressen (2.8.5): Fragt Cloudflare, von welcher Adresse dieser PC kommt, und zwar nur, wenn jemand die Übersicht am PC oder Handy ansieht. Sonst wird nichts gesendet.
- Benachrichtigungen – direkt aus der Handy-App (2.3.7): Benachrichtigungen sind freiwillig. Die App fragt deinen PC selbst nach Neuigkeiten. Nur wenn du einen Push-Schlüssel von Apple in dein eigenes Cloudflare-Postfach legst, merkt sich dieses Postfach die Push-Adresse dieses iPhones, und Apple stellt eine kurze allgemeine Meldung zu; Spielnamen stehen nicht darin. Die eigene App ntfy ist ein anderer Weg mit deren Regeln.
- Messenger (2.5.8): Jede Nachricht wird auf dem Gerät des Absenders versiegelt und geht nur beim Empfänger wieder auf (HPKE mit X25519 und AES-256, unterschrieben mit Ed25519). Mitlesen kann weder Cloudflare noch, zwischen zwei Handys, der PC in der Mitte. Der PC sieht, wer wem wann schreibt und ungefähr wie viel. Cloudflare sieht nur, dass etwas vorbeikommt.
- Die Einstellungen des Programms auf dem Handy (2.9.8): **Noch nur am PC:** Tabellen, Anmeldungen, Knöpfe, das Design und ein paar Dinge, mit denen du dich aussperren könntest. Passwörter und Schlüssel reisen nie mit, das Handy sieht nur, ob einer hinterlegt ist. Der Rest folgt nach und nach.
- Messenger (2.9.5): Bei gleichen Einstellungen auf allen Geräten sagen sich die beteiligten Geräte ihre Einstellungen, versiegelt wie jede Nachricht. Ohne ein Ja auf dem Gerät selbst macht keines mit. Wer mitmacht, kann aber auch für die anderen etwas ändern, zum Beispiel, wann alte Nachrichten gelöscht werden.
- Meldungen an Discord, Telegram, Home Assistant oder eine eigene Adresse (2.6.0, nur wenn du sie einrichtest): Die Meldung geht direkt von deinem PC dorthin. Discord und Telegram können sie lesen und sehen deine IP-Adresse. Spielnamen lassen sich weglassen.
- Gratis-Spiele bei Epic, GOG und Prime Gaming (2.6.4, abschaltbar): Die App liest öffentliche Seiten von Epic, GOG und Amazon, ohne Anmeldung und ohne Cookies. Die Läden sehen deine IP-Adresse; Epic und GOG bekommen dazu die zwei Buchstaben deines Landes.
- Steam Replay (2.6.8, abschaltbar): Öffnest du den Jahresrückblick, fragt die App Steam nach deinem Replay, mit deiner Steam-Anmeldung oder deinem Web-API-Key. Die Anfrage geht nur an Steam, und von der Antwort wird nichts gespeichert.
- Eine Schrift laden (3.6.1): Erst wenn du auf „Laden“ drückst, holt das Programm die Datei bei Google (fonts.gstatic.com, und fonts.google.com, falls sie umgezogen ist). Google sieht dann deine IP-Adresse und welche Schrift es ist. Ohne diesen Klick wird niemand gefragt.

## Geheimnisse

- **Steam-Passwort:** nie gebraucht, nie gespeichert.
- **Alle anderen Geheimnisse** (API-Key, Handy-Kopplung, KI-Schlüssel, IsThereAnyDeal/SteamGridDB-Schlüssel, gemerkte Steam-Anmeldung): in `config.json`, mit AES-256-GCM verschlüsselt (`sia1:…`). Der Hauptschlüssel liegt im Tresor des Systems (Windows DPAPI, macOS-Schlüsselbund, Linux Secret Service) oder, ohne Tresor, in einer nur für dich lesbaren Schlüsseldatei (`master_key.json`). Das Log versteckt Keys, Cookies und Codes automatisch.
- **Neuer PC oder neues Konto (1.3.6):** *Einstellungen → Verschlüsselung & Umzug → Umzugspaket erstellen*, Passwort wählen, Datenordner und Paket kopieren, dann auf dem neuen PC *Umzugspaket importieren*.
- Teile `config.json` oder Screenshots der Einstellungen nicht.

## Alles löschen

Programm deinstallieren, dann `Dokumente/Steam Idle Automation` und den Ordner des Hauptschlüssels löschen: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus Schlüsselbund-Eintrag `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## In steam_cache.db hineinschauen (1.3.1)

`steam_cache.db` ist eine ganz normale SQLite-Datei, jedes SQLite-Programm kann sie öffnen. Gut geeignet ist der kostenlose [DB Browser for SQLite](https://sqlitebrowser.org):

1. DB Browser for SQLite installieren und *Datei → Datenbank schreibgeschützt öffnen…* wählen, dann `steam_cache.db` im Cache-Ordner auswählen (*Einstellungen → Cache-Ordner → Öffnen*). Schreibgeschützt ist auch bei laufender App sicher.
2. Reiter *Daten durchsuchen*, Tabelle `docs`: `doc` ist der Cache (zum Beispiel `steam_catalog`), `key` der Eintrag (oft eine AppID), `value` der Eintrag als JSON. In die Filterzeile über einer Spalte tippen, um zu suchen, zum Beispiel `steam_catalog` unter `doc` und `620` unter `key`.
3. Tabelle `doc_info` zeigt, wann jeder Cache zuletzt geändert wurde, Tabelle `meta` die Formatversion und den Zeitpunkt der letzten Aktualisierung jedes Caches.
4. Reiter *SQL ausführen* beantwortet Fragen, zum Beispiel `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Lieber eine einfache Datei? *Einstellungen → Cache-Verwaltung → Als JSON exportieren* schreibt den gewählten Cache nach `<Cache-Ordner>\export\<Cache>.json`. Die Datenbank nicht bearbeiten, während die App läuft.
