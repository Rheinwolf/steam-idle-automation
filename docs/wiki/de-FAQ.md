# FAQ und Fehlerhilfe

## Fragen

**Kann ich gebannt werden?**
Ja, das kann passieren. Der [Nutzungsvertrag von Steam](https://store.steampowered.com/subscriber_agreement/) verbietet in Abschnitt 4 automatisierte Programme und nennt vorgetäuschte Spielzeit ausdrücklich als Beispiel. Valve darf ein Konto deshalb einschränken oder schließen, auch ohne Vorwarnung. Auch einzelne Spiele können eigene Regeln haben. Benutze das Programm darum nur mit **deinem eigenen** Konto und **niemals mit Spielen, die einen Anti-Cheat-Schutz haben**: Dort kann es zu einer Sperre kommen. Das Freischalten von Achievements ist ab Werk ausgeschaltet.

**Muss das Spiel installiert sein?**
Nein. Nur *ein* installiertes Spiel ist nützlich, weil dessen `steam_api64.dll` ausgeliehen wird – und selbst das ist seit 0.7.3 nicht mehr nötig (Steams eigene `steamclient64.dll`).

**Kann ich nebenbei normal spielen?**
Ja. Seit 0.7.2 pausiert das Idlen, während du selbst spielst. Freunde sehen das geidlete Spiel evtl. als „spielt gerade“. Seit 1.5.2 auch, wenn du auf einem anderen Gerät spielst, z. B. auf dem Steam Deck.

**Kann ich mehrere Steam-Konten benutzen?**
Ja, seit 1.5.9: *Einstellungen → Steam-Konten* wechselt ohne Passwort zwischen Konten, die sich Steam schon gemerkt hat. Angemeldet ist immer nur ein Konto, also idlet auch immer nur eines.

**Warum 30 Spiele und nicht mehr?**
Steam erlaubt 32 gleichzeitig pro Konto. 30 lässt dir Luft.

**Muss der PC anbleiben?**
Ja, Spielzeit zählt nur, solange das Programm läuft. Jederzeit stoppen und weitermachen – der Fortschritt wird gespeichert.

**Das Flutter-Programm für den PC ist eingestellt**
Seine letzte Version ist v2.2.8 und bleibt auf [einer eigenen Seite](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8) verfügbar. Eine installierte Kopie läuft weiter, bekommt aber keine Updates mehr. Einstellungen und Fortschritt sind gemeinsam: Installiere das Programm aus diesem Release und mach einfach weiter. Die Handy-Apps bleiben und kommen mit jedem Release.

**Wo ist das Programm hin, als ich es geschlossen habe?**
Mit *X-Knopf des Fensters: Neben der Uhr weiterlaufen* idlet es weiter und sitzt als kleines Symbol im Infobereich unten rechts in der Taskleiste (evtl. hinter dem ^-Pfeil). Klick darauf zeigt die Übersicht, im Menü öffnest du das Fenster wieder oder *Beenden*. Umstellen unter *Einstellungen → Extras*.

**Ich habe einen Fehler / ein Sicherheitsproblem gefunden.**
Fehler: schreib uns, siehe [Hilfe und Kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/de/SUPPORT.md). Sicherheitsprobleme bitte vertraulich melden, siehe [Sicherheitsrichtlinie](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/de/SECURITY.md).

**Kann ich Claude, ChatGPT oder eine andere KI nach dem Stand fragen?**
Ja: *Einstellungen → KI-Assistenten (MCP)*, siehe [KI-Assistenten](de-AI-Assistants).

**Welche Sprachen spricht das Programm?**
Das Python-Programm spricht 17: Englisch, Deutsch, Französisch, Spanisch, Italienisch, Portugiesisch (Brasilien), Niederländisch, Polnisch, Russisch, Ukrainisch, Türkisch, Japanisch, Chinesisch (vereinfacht und traditionell), Koreanisch, Arabisch und Hindi (1.4.0). Mit *Einstellungen → Sprache: Auto / System* folgt es der Windows-Anzeigesprache und nimmt Englisch, wenn diese Sprache fehlt. Ein Wechsel gilt nach einem Neustart. **Jederzeit umentscheiden:** Unter „Einstellungen → Sprachen → Sprachen verwalten“ holst du weitere Sprachen mit einem Klick oder entfernst, was du nicht brauchst, ohne neues Setup und ohne Administrator. Eine gewählte Sprache, die fehlt, wird von selbst geholt; das lässt sich abschalten. (3.6.0) **35 Sprachen statt 17:** Das Programm spricht jetzt auch Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Die Apps für Android und iPhone und die Browser-Erweiterung ebenso, und jede Sprache hat ihre eigene README. (3.6.3) **Reinlegen, und es ist da:** Leg eine Sprachdatei in `languages` oder eine Schrift in `fonts`, und du kannst sie nach dem nächsten Start auswählen. Lösch sie, und sie ist weg. Sonst muss nichts geändert werden. (3.6.5)

## Probleme

| Problem | Lösung |
|---|---|
| Zwei Live-Aktivitäten auf dem iPhone, eine davon eingefroren | Die App einmal öffnen, dann verschwindet die alte. (3.9.9) |
| Fehlende Karten kaufen: Preis unbekannt | Der PC liest jetzt nach und nach die Preise aller passenden Sets ein, egal ob das Handy offen ist. Er fragt langsam genug für Steam, deshalb dauert eine lange Liste ein paar Stunden. Nach einem Neustart macht er dort weiter, wo er aufgehört hat. (3.9.8) |
| Das Fenster lässt sich nach dem Einschalten eines Monitors nicht verschieben | Es kommt nach etwa drei Sekunden von selbst zurück. Falls nicht: Esc, dann Windows + Pfeil links. (3.9.4) |
| Das Fenster bedeckt den ganzen Bildschirm | **Vollbild verlassen** – Zurück zum Fenster: dieser Knopf, F11, Esc, ein Doppelklick auf die Titelleiste oder an der Titelleiste ziehen. (3.7.7) |
| Test zeigt nichts in Steam | Läuft Steam und bist du angemeldet? Gleicher Windows-Benutzer? Im 📜-Protokoll nachsehen. |
| „Steam init failed“ (Exit-Code 3) | Steam läuft nicht, oder dieses Spiel lehnt ab (manche Spiele). Es wird übersprungen. |
| „DLL-Problem“ (Exit-Code 2) | Steams `steamclient64.dll` nicht gefunden → Steam-Ordner in den Einstellungen prüfen oder `steam_library` auf `game` stellen und irgendein kleines Steam-Spiel installieren. |
| Nur ~600 Spiele statt aller | Auf 0.5.4+ aktualisieren (Steams neue appinfo-Teildateien). API-Key für volle Genauigkeit eintragen. |
| Spielzeiten zu hoch angezeigt | Nur Anzeige – in 0.7.9 behoben. Steams eigene Zahl stimmt. |
| Free Packages: „rate limited“ | Steams Grenze (≈30 pro 90 Min.). Das Programm wartet von selbst. |
| Free Packages: HTTP 403 | Paket für dein Konto/deine Region gesperrt; wird übersprungen. Wenn *alle* scheitern: neu anmelden. |
| Login-Fenster schließt sofort | Edge/Chrome-Update; nochmal versuchen oder anderen Browser. |
| Fenster friert bei *Update suchen* ein (Python, 1.2.5–1.4.3) | Behoben in 1.4.4. 1.4.4 einmal mit dem Windows-Setup von der Release-Seite installieren (nicht über das Update-Fenster). |
| Steam-Profil-Prüfung fängt immer wieder bei meiner Bibliothek an | Behoben in 1.4.6: Antworten bleiben mindestens 7 Tage frisch. *Themes & Einstellungen → Cache & Steam-Katalog* ③ zeigt beide Etappen. |
| Zu hohe Achievement-Zahl während eines Laufs (Python, bis 2.1.7) | Behoben in 2.1.8. Die falsche Zahl wurde nur angezeigt, es wurde nichts zusätzlich freigeschaltet. |
| Cache „App-Details“ hat nur ein paar Dutzend Einträge | Normal: Er füllt sich nur bei Bedarf beim Einlösen von Free Packages, für Apps, die der Steam-Katalog nicht beantworten kann. |
| Handy verbindet nicht | Gleiches WLAN? Firewall erlaubt? Fernbedienung an? Richtige Adresse (nicht 127.0.0.1)? Unterwegs: *Unterwegs: über Cloudflare (ohne VPN)* / Tailscale. |
| Browser warnt wegen Zertifikat | Normal (selbst erstelltes Zertifikat). Einmal fortfahren. |
| Defender / SmartScreen / Virenscanner warnt („Trojaner“, „Wacatac“) | Ein Fehlalarm: das Programm ist nicht code-signiert und mit PyInstaller gepackt. Nur von der offiziellen Releases-Seite laden und die dort angezeigte SHA-256 vergleichen. Dann in der Windows-Sicherheit *Zulassen* und unter [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) melden (*Incorrectly detected*). |
| macOS: „App ist beschädigt“ | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logs

📜 Protokoll → *Log-Datei öffnen*. Stufe auf *Alles* stellen (`debug_log_level: all`), um jeden Schritt zu sehen. Geheimnisse werden automatisch versteckt, du kannst Log-Auszüge also mitschicken, siehe [Hilfe und Kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/de/SUPPORT.md).
