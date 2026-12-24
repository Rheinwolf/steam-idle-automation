# FAQ und Fehlerhilfe

## Fragen

**Kann ich gebannt werden?**
Idlen ist für Steam dasselbe wie ein Spiel, das im Hintergrund läuft. Valves VAC richtet sich gegen Cheaten in Multiplayer-Spielen – deshalb sind Anti-Cheat-Spiele standardmäßig ausgeschlossen. Achievements freischalten kann gegen die Regeln einzelner Spiele verstoßen. Nur mit deinem eigenen Konto, auf eigenes Risiko.

**Muss das Spiel installiert sein?**
Nein. Nur *ein* installiertes Spiel ist nützlich, weil dessen `steam_api64.dll` ausgeliehen wird – und selbst das ist seit 3.1.7 nicht mehr nötig (Steams eigene `steamclient64.dll`).

**Kann ich nebenbei normal spielen?**
Ja. Seit 3.1.6 pausiert das Idlen, während du selbst spielst. Freunde sehen das geidlete Spiel evtl. als „spielt gerade“. Seit 3.9.5 auch, wenn du auf einem anderen Gerät spielst, z. B. auf dem Steam Deck.

**Kann ich mehrere Steam-Konten benutzen?**
Ja, seit 4.0.2: *Einstellungen → Steam-Konten* wechselt ohne Passwort zwischen Konten, die sich Steam schon gemerkt hat. Angemeldet ist immer nur ein Konto, also idlet auch immer nur eines.

**Warum 30 Spiele und nicht mehr?**
Steam erlaubt 32 gleichzeitig pro Konto. 30 lässt dir Luft.

**Muss der PC anbleiben?**
Ja, Spielzeit zählt nur, solange das Programm läuft. Jederzeit stoppen und weitermachen – der Fortschritt wird gespeichert.

**Das Flutter-Programm für den PC ist eingestellt**
Seine letzte Version ist v4.7.0 und bleibt auf [einer eigenen Seite](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app) verfügbar. Eine installierte Kopie läuft weiter, bekommt aber keine Updates mehr. Einstellungen und Fortschritt sind gemeinsam: Installiere das Programm aus diesem Release und mach einfach weiter. Die Handy-Apps bleiben und kommen mit jedem Release.

**Wo ist das Programm hin, als ich es geschlossen habe?**
Mit *X-Knopf des Fensters: Neben der Uhr weiterlaufen* idlet es weiter und sitzt als kleines Symbol im Infobereich unten rechts in der Taskleiste (evtl. hinter dem ^-Pfeil). Klick darauf zeigt die Übersicht, im Menü öffnest du das Fenster wieder oder *Beenden*. Umstellen unter *Einstellungen → Extras*.

**Ich habe einen Fehler / ein Sicherheitsproblem gefunden.**
Fehler: öffne ein [Issue](https://github.com/Rheinwolf/steam-idle-automation/issues/new/choose). Sicherheitsprobleme bitte vertraulich melden, siehe [Sicherheitsrichtlinie](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/de/SECURITY.md).

**Kann ich Claude, ChatGPT oder eine andere KI nach dem Stand fragen?**
Ja: *Einstellungen → KI-Assistenten (MCP)*, siehe [KI-Assistenten](de-AI-Assistants).

**Welche Sprachen spricht das Programm?**
Das Python-Programm spricht 17: Englisch, Deutsch, Französisch, Spanisch, Italienisch, Portugiesisch (Brasilien), Niederländisch, Polnisch, Russisch, Ukrainisch, Türkisch, Japanisch, Chinesisch (vereinfacht und traditionell), Koreanisch, Arabisch und Hindi (3.8.3). Mit *Einstellungen → Sprache: Auto / System* folgt es der Windows-Anzeigesprache und nimmt Englisch, wenn diese Sprache fehlt. Ein Wechsel gilt nach einem Neustart.

## Probleme

| Problem | Lösung |
|---|---|
| Test zeigt nichts in Steam | Läuft Steam und bist du angemeldet? Gleicher Windows-Benutzer? Im 📜-Protokoll nachsehen. |
| „Steam init failed“ (Exit-Code 3) | Steam läuft nicht, oder dieses Spiel lehnt ab (manche Spiele). Es wird übersprungen. |
| „DLL-Problem“ (Exit-Code 2) | Steams `steamclient64.dll` nicht gefunden → Steam-Ordner in den Einstellungen prüfen oder `steam_library` auf `game` stellen und irgendein kleines Steam-Spiel installieren. |
| Nur ~600 Spiele statt aller | Auf 2.8.1+ aktualisieren (Steams neue appinfo-Teildateien). API-Key für volle Genauigkeit eintragen. |
| Spielzeiten zu hoch angezeigt | Nur Anzeige – in 3.2.3 behoben. Steams eigene Zahl stimmt. |
| Free Packages: „rate limited“ | Steams Grenze (≈30 pro 90 Min.). Das Programm wartet von selbst. |
| Free Packages: HTTP 403 | Paket für dein Konto/deine Region gesperrt; wird übersprungen. Wenn *alle* scheitern: neu anmelden. |
| Login-Fenster schließt sofort | Edge/Chrome-Update; nochmal versuchen oder anderen Browser. |
| Fenster friert bei *Update suchen* ein (Python, 3.6.8–3.8.6) | Behoben in 3.8.7. 3.8.7 einmal mit dem Windows-Setup von der Release-Seite installieren (nicht über das Update-Fenster). |
| Steam-Profil-Prüfung fängt immer wieder bei meiner Bibliothek an | Behoben in 3.8.9: Antworten bleiben mindestens 7 Tage frisch. *Themes & Einstellungen → Cache & Steam-Katalog* ③ zeigt beide Etappen. |
| Zu hohe Achievement-Zahl während eines Laufs (Python, bis 4.6.0) | Behoben in 4.6.1. Die falsche Zahl wurde nur angezeigt, es wurde nichts zusätzlich freigeschaltet. |
| Cache „App-Details“ hat nur ein paar Dutzend Einträge | Normal: Er füllt sich nur bei Bedarf beim Einlösen von Free Packages, für Apps, die der Steam-Katalog nicht beantworten kann. |
| Handy verbindet nicht | Gleiches WLAN? Firewall erlaubt? Fernbedienung an? Richtige Adresse (nicht 127.0.0.1)? Unterwegs: *Unterwegs: über Cloudflare (ohne VPN)* / Tailscale. |
| Browser warnt wegen Zertifikat | Normal (selbst erstelltes Zertifikat). Einmal fortfahren. |
| Defender / SmartScreen / Virenscanner warnt („Trojaner“, „Wacatac“) | Ein Fehlalarm: das Programm ist nicht code-signiert und mit PyInstaller gepackt. Nur von der offiziellen Releases-Seite laden und die dort angezeigte SHA-256 vergleichen. Dann in der Windows-Sicherheit *Zulassen* und unter [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) melden (*Incorrectly detected*). |
| macOS: „App ist beschädigt“ | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logs

📜 Protokoll → *Log-Datei öffnen*. Stufe auf *Alles* stellen (`debug_log_level: all`), um jeden Schritt zu sehen. Geheimnisse werden automatisch versteckt, du kannst Log-Auszüge also in einem [Issue](https://github.com/Rheinwolf/steam-idle-automation/issues) teilen.
