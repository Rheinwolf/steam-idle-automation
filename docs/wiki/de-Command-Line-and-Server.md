# Kommandozeile & Server-Modus ⌨️

Starte, stoppe und beobachte alles per Textbefehl, oder lass das Programm ganz ohne Fenster laufen, zum Beispiel auf einem Heimserver. Steam muss dort laufen und angemeldet sein. Benutzen kann das nur dieser Computer mit deinem Benutzerkonto.

Stell dir das Fenster als Armaturenbrett eines Autos vor. Die Kommandozeile ist der Funkschlüssel, und der Server-Modus ist derselbe Motor ganz ohne Armaturenbrett.

> Nur das Python-Programm (ab 1.5.5), Windows, macOS und Linux. Einstellungen und Fortschritt sind dieselben wie im Fenster.

## Wo ist der Befehl?

*Einstellungen → Kommandozeile & Server-Modus* zeigt die genaue Zeile für deinen Computer. Allgemein:

| | Befehl |
|---|---|
| Windows (im Programmordner) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (aus dem Quellcode) | `python -m steam_idle.cli status` |

## Befehle

| Befehl | Was er macht |
|---|---|
| `steam-idle status` | zeigt, was läuft, wie weit es ist und wann es fertig wird |
| `steam-idle start playtime` | startet Spielzeit |
| `steam-idle start achievements --yes` | startet das Freischalten von Achievements, nur mit `--yes` |
| `steam-idle stop` | stoppt eine Funktion oder alles |
| `steam-idle game 220` | startet ein einzelnes Spiel oder stoppt es, wenn es läuft |
| `steam-idle slots 10` | lässt 10 Spiele gleichzeitig laufen |
| `steam-idle list` | listet die Spiele auf; auch `running`, `open`, `done`, `checked` |
| `steam-idle log` | zeigt die neuesten Protokollzeilen |
| `steam-idle remote on` | schaltet die Handy-Fernbedienung ein, zeigt Adresse, Code und QR-Code |
| `steam-idle relay show` | Handy-Fernbedienung unterwegs: auch `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-Code, der ein Handy von überall koppelt (`--no-qr`: nur der Link) |
| `steam-idle notify-test` | Testmeldung an Discord, Telegram, Home Assistant oder die eigene Adresse (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | listet die gekoppelten Handys; für ein einzelnes auch `role`, `rename` und `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | listet Einstellungen auf oder ändert eine |
| `steam-idle check` | prüft Steam, Anmeldung und Datenordner |
| `steam-idle quit` | beendet den Server-Modus und schließt seine Spiele sauber |

`--json` gibt die Antwort für Skripte aus, `--help` erklärt jeden Befehl.

## Rückgabewerte für Skripte

| Wert | Bedeutung |
|---|---|
| 0 | erledigt |
| 1 | abgelehnt, oder ein Fehler ist passiert |
| 2 | falscher Befehl |
| 3 | weder das Fenster noch der Server-Modus läuft |
| 4 | Steam ist nicht da oder niemand ist angemeldet |
| 5 | das Programm läuft schon |

## Server-Modus: ganz ohne Fenster

Steam muss auf diesem Computer offen und angemeldet sein. Dann:

```bash
steam-idle serve playtime
```

Alles andere kommt aus den Einstellungen; `steam-idle serve --help` listet die Optionen für einen einzelnen Lauf auf. Schließt sich Steam oder meldet es sich ab, pausiert der Server und macht danach von selbst weiter. *Strg+C* oder `steam-idle quit` beendet ihn sauber.

`steam-idle serve playtime --playlist "Name"` startet eine Playlist über ihren Namen. `paid` nimmt nur bezahlte Spiele, `library` die ganze Bibliothek. (2.0.8) `free` nimmt nur kostenlose Spiele, `free-first` und `paid-first` eine Sorte nach der anderen. `touch` spielt jedes Spiel kurz an. (3.0.3)

Unter Linux von selbst starten: Speichere das als `~/.config/systemd/user/steam-idle.service` und führe `systemctl --user enable --now steam-idle` aus.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Lade [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) herunter und starte mit `docker compose up -d`.
2. `docker compose logs` zeigt das Passwort für das Browserfenster.
3. Öffne `http://localhost:6080/vnc.html`, stimme der Installation von Steam zu und melde dich selbst an, mit „Angemeldet bleiben“. Das Programm nimmt dir diese Schritte nie ab und sieht dein Passwort nie.
4. Ab jetzt läuft es von selbst. Nachsehen mit `docker compose exec steam-idle steam-idle status`.
5. Aktualisieren: `docker compose pull && docker compose up -d`. Steam, Anmeldung und Fortschritt bleiben im Volume erhalten.

## Was nicht geht

- **Nicht mit einem echten Konto getestet:** Start, Steam-Fenster, Anmeldeseite und sauberes Beenden sind im Container getestet. Anmeldung und Idlen dort nicht, weil der Testrechner der Entwickler kein Steam-Konto hat.
- Ohne Steam geht nichts: Steam selbst muss laufen und angemeldet sein, auch auf einem Server. Manchmal will Steam eine neue Anmeldung, dann ist Schritt 3 wieder dran.
- Free Packages und Sammelkarten brauchen das Fenster, weil sie eine Anmeldung im Browser benutzen.
- Das Image braucht einen x86-64-Prozessor. Auf einem Raspberry Pi läuft es nicht.
- Steam baut seine eigene Sandbox, deshalb braucht der Container `seccomp=unconfined` (unter Ubuntu 24.04 auch `apparmor=unconfined`). Die Wände des Containers werden dadurch etwas dünner.

## Sicherheit

- Nur dieser Computer und dein Benutzerkonto können die Kommandozeile benutzen.
- Achievements freischalten braucht jedes Mal `--yes` und lässt sich in den Einstellungen ganz verbieten.
- Öffne Port 6080 niemals zum Internet: Wer hineinkommt, sitzt vor deinem Steam-Konto. Von einem anderen Computer aus nimm `ssh -L 6080:localhost:6080 user@server`.
- Schlüssel und Passwörter werden nie angezeigt. Gib sie mit `steam-idle config set KEY --stdin` ein, dann landen sie nicht im Befehlsverlauf.
