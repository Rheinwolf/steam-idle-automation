# Handy-Fernbedienung 📱

Steuere das PC-Programm vom Handy aus – keine Cloud, kein Konto. Das Handy spricht direkt mit deinem PC.

## Zwei Wege

| | Browser-Seite | Handy-App |
|---|---|---|
| Installation | nichts – Seite öffnen, *Zum Home-Bildschirm* | Android-`.apk` / iPhone-`.ipa` aus dem Release |
| Mehrere PCs | nein | ja |
| Benachrichtigungen im Hintergrund | eingeschränkt | ja |

## Einschalten (PC)

*Einstellungen → Handy-Fernbedienung → Einschalten.* Ein **QR-Code**, ein **8-stelliger Kopplungscode** und die Adressen des PCs erscheinen. Beim ersten Mal unter Windows: die Firewall-Frage erlauben.

## Koppeln (Handy)

- **Browser:** QR-Code mit der Kamera scannen (gleiches WLAN).
- **App:** *PC hinzufügen → QR-Code scannen*.

## App installieren

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` laden, öffnen, einmal *Unbekannte Apps installieren* erlauben. Updates installieren sich über die alte Version.
- **iPhone:** `…-iOS-unsigned.ipa` laden, mit [Sideloadly](https://sideloadly.io/) und deiner kostenlosen Apple-ID installieren. Apple lässt solche Apps 7 Tage laufen; Sideloadly erneuert sie, solange es auf dem PC läuft.

## Was du tun kannst

Übersicht mit Fortschritt und Restzeit; Spielzeit, Achievements und Free Packages starten/stoppen; Listen mit Suche; einzelne Spiele starten; Anzahl gleichzeitig ändern; Log lesen; Benachrichtigungen (Ziel erreicht, Pakete hinzugefügt, Lauf fertig). Achievements starten erst nach einer Bestätigung auf dem Handy.

**Offline-Alarm:** Ist ein PC 30 Minuten lang nicht erreichbar (15–240, pro PC einstellbar), meldet sich das Handy einmal, und noch einmal, wenn er wieder da ist.

## Sicherheit

- **Standardmäßig aus.**
- Jede Anfrage braucht den Kopplungscode; 10 falsche Codes sperren die Adresse für eine Minute. *Neuer Code* trennt alle Handys.
- **Verschlüsselt (3.2.1):** HTTPS mit einem Zertifikat, das der PC selbst erstellt. Der QR-Code enthält seinen Fingerabdruck, die App akzeptiert also nur *deinen* PC (Pinning) – niemand im selben WLAN kann mithören. Seit 3.2.6 wird das Zertifikat mit der bewährten Bibliothek `cryptography`/OpenSSL erstellt.
- **Neues Zertifikat:** nie / bei jedem Start (Standard) / alle X Tage oder Wochen. Gekoppelte Handys übernehmen es von selbst.
- Ein Browser warnt einmal pro Zertifikat (selbst erstellt) – das ist normal.

## Unterwegs

[Tailscale](https://tailscale.com/) auf PC und Handy installieren und die mit *Tailscale* markierte Adresse (100.x.x.x) nehmen. Keinen Port im Router öffnen.

Entwickler: Die API ist in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md) beschrieben.
