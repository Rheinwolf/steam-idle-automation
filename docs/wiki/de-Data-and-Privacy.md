# Daten und Datenschutz

## Wo liegen meine Daten?

Standardmäßig in **`Dokumente/Steam Idle Automation`** – gemeinsam für alle Versionen. *Einstellungen → Datenordner* kann umstellen auf: neben dem Programm (portabel), den App-Daten-Ordner des Systems oder einen beliebigen Ordner. Vorhandene Dateien werden kopiert, nichts gelöscht.

## Dateien

| Datei | Inhalt |
|---|---|
| `config.json` | alle Einstellungen |
| `done.json` / `achievements_done.json` | fertige Spiele (damit du stoppen und weitermachen kannst) |
| `claimed_free.json` | geholte und übersprungene Gratis-Pakete, Aktivierungszähler |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Zwischenspeicher von Steam-Store-Daten; `free_cache.json` und `appdetails_cache.json` werden lesbar gespeichert, ein Eintrag pro Zeile (3.3.8) |
| `steam_catalog.json` (3.6.2) | alle Caches, in einem eigenen Ordner (Standard `<Datenordner>\cache`, in den Einstellungen änderbar); neu in 3.6.2: `steam_catalog.json` = jede App auf Steam mit ihrer Achievement-Zahl |
| `steam_cache.db` (3.7.4) | jeder Cache in einer SQLite-Datei im Cache-Ordner (Katalog, Profil-Prüfung, Free-Packages-Suche, Store-Details, Preise, Tags, Lizenzarten); die JSON-Caches oben werden einmal übernommen und danach gelöscht. *Einstellungen → Cache-Verwaltung*: aktualisieren, löschen, als JSON exportieren, nur Arbeitsspeicher |
| `store_pictures.db` (4.5.7) | Spielbilder (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (4.5.7) | Spieleliste, Steam-Familie, Wunschliste, Inventar, Marktpreise, Bestand des Tauschbots, Neueste Mod-Versionen |
| `ping_history` / `steam_cache.db` (4.7.2) | Ping-Verlauf. Wie lange Handy und PC für ihre Antworten gebraucht haben. Die Handy-App zeigt es an. Es gibt ihn nur hier: „Aktualisieren“ ändert nichts, und Löschen ist endgültig. |
| `net_history` / `steam_cache.db` (5.2.3) | Internet-Ausfälle: Beginn, Ende, Dauer und das Ergebnis des Vergleichs mit Steam. Es gibt sie nur hier, Löschen ist also endgültig. |
| `store_pictures.db` (4.1.7) | Bilder des ganzen Steam-Stores, nur wenn du sie eingeschaltet hast |
| `family.json` (4.1.2) | Steam-Familie: Mitglieder, geteilte Spiele, zuletzt gespielt |
| `changelog_cache` / `steam_cache.db` (4.5.6) | Änderungsprotokoll, von GitHub geladen |
| `steam_packages` / `steam_cache.db` (4.6.2) | Paket-Katalog: jedes Paket von Steam: Name, Preis, Inhalt, auch außerhalb des Stores. Aktualisieren fragt Preise und Änderungen ab und löscht nichts. |
| `price_history` / `steam_cache.db` (4.7.6) | Preisverläufe: was Gegenstände früher gekostet haben und was dein Inventar wert war. Aktualisieren markiert sie als alt, beim nächsten Ansehen wird Steam neu gefragt; verloren geht nichts. |
| `inventory_log` / `steam_cache.db` (4.7.8) | Verlauf des Inventars: Wie viele du von jedem Gegenstand wann hattest, mit Preisen. Es gibt ihn nur hier: „Aktualisieren“ ändert nichts, und Löschen ist endgültig. |
| `market_catalog` / `steam_cache.db` (4.7.6) | Steam-Markt: jeder Gegenstand des Steam-Markts mit Preis und Angeboten. Aktualisieren geht den Markt neu durch und löscht nichts. |
| `market_history.db` (4.8.2) | Preisverläufe des Markts: Was jeder Gegenstand auf dem Steam-Markt früher gekostet hat, in einer eigenen Datei (market_history.db). Aktualisieren lädt weiter, was noch fehlt. |
| `card_swaps` / `steam_cache.db` (5.0.3) | Deine Freundesliste und die Sammelkarten der Leute, mit denen du verglichen hast. |
| `market_watch.json` (4.9.9) | Merkliste / Preisalarm |
| `own_games.json` (4.1.5) | deine eigenen Spiele der letzten Minuten, damit das nächste Programm sie nicht für ein anderes Gerät hält |
| `eta_stats.json` | was die Zeitschätzung gelernt hat |
| `window_python.json` | wo das Fenster zuletzt war (Monitor, Position, Größe, maximiert/Vollbild) |
| `first_seen.json` | wann ein Spiel zuerst auftauchte (Rückerstattungs-Schutz) |
| `own_prices.json` | deine eigenen Preise (Ziel Preis pro Stunde) |
| `own_times.json` (4.0.7) | deine eigenen Durchspielzeiten |
| `rank_hunter.json` (4.3.8) | gemessene Gesamtspielzeit und die letzte Antwort von Steam Ladder |
| `free_watch.json`, `wishlist_alerts.json` | Gedächtnis von Wächter und Schnäppchen-Alarm |
| `release_calendar.json` (5.1.9) | Termine des Erscheinungskalenders, bereits Gemeldetes, stumme Spiele |
| `free_live.json` (4.2.7) | Live-Funde und noch nicht erschienene Gratis-Pakete (Steams Änderungsliste) |
| `phone_push.json` (4.3.1) | wartende Push-Meldungen, Zähler für heute und Zeitpunkt des Offline-Alarms |
| `morning_report.json` (4.3.9) | Foto deiner Bibliothek für den Guten-Morgen-Bericht und der letzte Bericht |
| `messenger.json`, `messenger_post.json` (4.9.6) | Messenger: Schlüssel und Chats dieses PCs, verschlüsselt, und versiegelte Briefe, die noch auf ihren Empfänger warten |
| `rgb_restore.json` (4.5.2) | Die alte PC-Beleuchtung, damit sie zurückkommen kann; nur da, solange das Programm sie steuert |
| `steam_login_profile/phone_login.json` (4.4.6) | Steam-Anmeldung übers Handy: Diese Anmeldung verschlüsselt merken und selbst erneuern |
| `keys_redeemed.json` | eingelöste Keys, **maskiert** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | Zertifikat der Handy-Fernbedienung |
| `steam_idle.log` (+ Teile) | Log-Datei |
| `self_destruct_….log` (5.0.4) | Selbstzerstörungsmodus: Absturz-Protokolle, eins je Lauf |
| `self_destruct_backup/` (5.0.4) | Selbstzerstörungsmodus: Kopien von Einstellungen, Listen und Datenbanken vor den letzten drei Starts |
| `accounts/` (4.0.2) | Listen und Einstellungen der gerade nicht benutzten Konten, ein Ordner je Konto, Geheimnisse verschlüsselt; in `steam_backup/` liegen die Sicherungen der Steam-Einstellungen. Das Umzugspaket enthält nur die Login-Daten des gerade benutzten Kontos |
| `version_backups/`, `version_back_*.json` (4.6.3) | Downgrade: Vor einem Downgrade Einstellungen und Listen kopieren |
| `screenshots/` (4.0.6) | Sicherungen gelöschter Screenshots (`shots_backup_dir` ändert den Ordner). Namen von Workshop-Inhalten werden ohne dein Konto bei Steam erfragt und zwischengespeichert |
| `control_….json` (3.9.8) | wie die Kommandozeile das laufende Programm findet (Port und Einmal-Schlüssel, nur für dich lesbar, wird beim Beenden gelöscht) |
| `savegames/`, `collections_backup/` | Sicherungen |
| `location.json` (pro Benutzer) | welcher Datenordner aktiv ist |

## Lesbare, sortierte Dateien (3.6.0)

Alle JSON-Dateien werden lesbar gespeichert, ein Eintrag pro Zeile, die Einträge sortiert von A bis Z und 0 bis unendlich (AppIDs nach Zahlenwert: 9, 10, 100). Ein neuer Eintrag, zum Beispiel ein neu geprüftes Spiel, landet an seinem Platz statt am Ende. Listen, deren Reihenfolge etwas bedeutet (Sammlungsregeln, Suchergebnisse, Zeitverläufe), behalten ihre Reihenfolge. Die Log-Datei wird nicht verändert.

## Sicheres Speichern und Wiederherstellen (3.4.5)

- Jede Datei wird zuerst in eine temporäre Datei mit eindeutigem Namen geschrieben, geprüft und erst dann ausgetauscht. Absturz, Stromausfall oder volle Festplatte lassen die vorige Fassung unangetastet.
- Vor jedem Speichern bleibt die letzte gute Fassung als `<Datei>.bak` erhalten (eine Kopie pro Datei). Ist eine Datei beim Start beschädigt, stellt das Programm sie automatisch aus `.bak` wieder her, behält die beschädigte als `<Datei>.corrupt` und sagt dir Bescheid.
- Schlägt das Speichern fehl (Festplatte voll, keine Schreibrechte), erscheint eine klare Meldung – es wird nie als gespeichert angezeigt.

## Was geht wohin

- Das Programm spricht **nur** mit Steam (Store, Community, Web API) und – wenn du es nutzt – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder und GitHub (Update-Prüfung).
- Wenn du für Updates Push wählst (4.2.8), auch mit ntfy.sh: Der Dienst sieht deine IP-Adresse und die Version des Programms. Mehr bekommt er vom Programm nicht.
- Keine Telemetrie, kein Konto bei uns, keine Cloud.
- Handy-Fernbedienung: Handy ↔ PC direkt, verschlüsselt.
- Handy-Fernbedienung unterwegs (4.5.9, nur wenn du sie einrichtest): Versiegelte Nachrichten laufen über dein eigenes Cloudflare-Konto. Cloudflare sieht Internetadressen, Zeit und Größe, aber nicht den Inhalt.
- Internet und IP-Adressen (5.2.3): Fragt Cloudflare, von welcher Adresse dieser PC kommt, und zwar nur, wenn jemand die Übersicht am PC oder Handy ansieht. Sonst wird nichts gesendet.
- Benachrichtigungen – direkt aus der Handy-App (4.7.5): Benachrichtigungen sind freiwillig. Die App fragt deinen PC selbst nach Neuigkeiten. Nur wenn du einen Push-Schlüssel von Apple in dein eigenes Cloudflare-Postfach legst, merkt sich dieses Postfach die Push-Adresse dieses iPhones, und Apple stellt eine kurze allgemeine Meldung zu; Spielnamen stehen nicht darin. Die eigene App ntfy ist ein anderer Weg mit deren Regeln.
- Messenger (4.9.6): Jede Nachricht wird auf dem Gerät des Absenders versiegelt und geht nur beim Empfänger wieder auf (HPKE mit X25519 und AES-256, unterschrieben mit Ed25519). Mitlesen kann weder Cloudflare noch, zwischen zwei Handys, der PC in der Mitte. Der PC sieht, wer wem wann schreibt und ungefähr wie viel. Cloudflare sieht nur, dass etwas vorbeikommt.
- Meldungen an Discord, Telegram, Home Assistant oder eine eigene Adresse (4.9.8, nur wenn du sie einrichtest): Die Meldung geht direkt von deinem PC dorthin. Discord und Telegram können sie lesen und sehen deine IP-Adresse. Spielnamen lassen sich weglassen.
- Gratis-Spiele bei Epic, GOG und Prime Gaming (5.0.2, abschaltbar): Die App liest öffentliche Seiten von Epic, GOG und Amazon, ohne Anmeldung und ohne Cookies. Die Läden sehen deine IP-Adresse; Epic und GOG bekommen dazu die zwei Buchstaben deines Landes.
- Steam Replay (5.0.6, abschaltbar): Öffnest du den Jahresrückblick, fragt die App Steam nach deinem Replay, mit deiner Steam-Anmeldung oder deinem Web-API-Key. Die Anfrage geht nur an Steam, und von der Antwort wird nichts gespeichert.

## Geheimnisse

- **Steam-Passwort:** nie gebraucht, nie gespeichert.
- **Alle anderen Geheimnisse** (API-Key, Handy-Kopplung, KI-Schlüssel, IsThereAnyDeal/SteamGridDB-Schlüssel, gemerkte Steam-Anmeldung): in `config.json`, mit AES-256-GCM verschlüsselt (`sia1:…`). Der Hauptschlüssel liegt im Tresor des Systems (Windows DPAPI, macOS-Schlüsselbund, Linux Secret Service) oder, ohne Tresor, in einer nur für dich lesbaren Schlüsseldatei (`master_key.json`). Das Log versteckt Keys, Cookies und Codes automatisch.
- **Neuer PC oder neues Konto (3.7.9):** *Einstellungen → Verschlüsselung & Umzug → Umzugspaket erstellen*, Passwort wählen, Datenordner und Paket kopieren, dann auf dem neuen PC *Umzugspaket importieren*.
- Teile `config.json` oder Screenshots der Einstellungen nicht.

## Alles löschen

Programm deinstallieren, dann `Dokumente/Steam Idle Automation` und den Ordner des Hauptschlüssels löschen: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus Schlüsselbund-Eintrag `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## In steam_cache.db hineinschauen (3.7.4)

`steam_cache.db` ist eine ganz normale SQLite-Datei, jedes SQLite-Programm kann sie öffnen. Gut geeignet ist der kostenlose [DB Browser for SQLite](https://sqlitebrowser.org):

1. DB Browser for SQLite installieren und *Datei → Datenbank schreibgeschützt öffnen…* wählen, dann `steam_cache.db` im Cache-Ordner auswählen (*Einstellungen → Cache-Ordner → Öffnen*). Schreibgeschützt ist auch bei laufender App sicher.
2. Reiter *Daten durchsuchen*, Tabelle `docs`: `doc` ist der Cache (zum Beispiel `steam_catalog`), `key` der Eintrag (oft eine AppID), `value` der Eintrag als JSON. In die Filterzeile über einer Spalte tippen, um zu suchen, zum Beispiel `steam_catalog` unter `doc` und `620` unter `key`.
3. Tabelle `doc_info` zeigt, wann jeder Cache zuletzt geändert wurde, Tabelle `meta` die Formatversion und den Zeitpunkt der letzten Aktualisierung jedes Caches.
4. Reiter *SQL ausführen* beantwortet Fragen, zum Beispiel `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Lieber eine einfache Datei? *Einstellungen → Cache-Verwaltung → Als JSON exportieren* schreibt den gewählten Cache nach `<Cache-Ordner>\export\<Cache>.json`. Die Datenbank nicht bearbeiten, während die App läuft.
