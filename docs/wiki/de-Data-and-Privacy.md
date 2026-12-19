# Daten und Datenschutz

## Wo liegen meine Daten?

Standardmäßig in **`Dokumente/Steam Idle Automation`** – gemeinsam für beide Programme und alle Versionen. *Einstellungen → Datenordner* kann umstellen auf: neben dem Programm (portabel), den App-Daten-Ordner des Systems oder einen beliebigen Ordner. Vorhandene Dateien werden kopiert, nichts gelöscht.

## Dateien

| Datei | Inhalt |
|---|---|
| `config.json` | alle Einstellungen |
| `done.json` / `achievements_done.json` | fertige Spiele (damit du stoppen und weitermachen kannst) |
| `claimed_free.json` | geholte und übersprungene Gratis-Pakete, Aktivierungszähler |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Zwischenspeicher von Steam-Store-Daten; `free_cache.json` und `appdetails_cache.json` werden lesbar gespeichert, ein Eintrag pro Zeile (3.3.8) |
| `eta_stats.json` | was die Zeitschätzung gelernt hat |
| `first_seen.json` | wann ein Spiel zuerst auftauchte (Rückerstattungs-Schutz) |
| `own_prices.json` | deine eigenen Preise (Ziel Preis pro Stunde) |
| `free_watch.json`, `wishlist_alerts.json` | Gedächtnis von Wächter und Schnäppchen-Alarm |
| `keys_redeemed.json` | eingelöste Keys, **maskiert** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | Zertifikat der Handy-Fernbedienung |
| `steam_idle.log` (+ Teile) | Log-Datei |
| `savegames/`, `collections_backup/` | Sicherungen |
| `location.json` (pro Benutzer) | welcher Datenordner aktiv ist |

## Was geht wohin

- Das Programm spricht **nur** mit Steam (Store, Community, Web API) und – wenn du es nutzt – IsThereAnyDeal und GitHub (Update-Prüfung).
- Keine Telemetrie, kein Konto bei uns, keine Cloud.
- Handy-Fernbedienung: Handy ↔ PC direkt, verschlüsselt.

## Geheimnisse

- **Steam-Passwort:** nie gebraucht, nie gespeichert.
- **Store-Cookies:** unter Windows in der Anmeldeinformationsverwaltung; sonst nur in `config.json`, wenn *Angemeldet bleiben* an ist.
- **API-Key:** in `config.json`. Das Log versteckt Keys, Cookies und Codes automatisch.
- Teile `config.json` oder Screenshots der Einstellungen nicht.

## Alles löschen

Programm deinstallieren, dann `Dokumente/Steam Idle Automation` löschen. Unter Windows in der Anmeldeinformationsverwaltung den Eintrag `SteamIdleAutomation/FreePackagesCookies` entfernen.
