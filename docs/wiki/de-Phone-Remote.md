# Handy-Fernbedienung 📱

Steuere das PC-Programm vom Handy aus – keine Cloud, kein Konto. Das Handy spricht direkt mit deinem PC.

## Zwei Wege

| | Browser-Seite | Handy-App |
|---|---|---|
| Installation | nichts – Seite öffnen, *Zum Home-Bildschirm* | Android-`.apk` / iPhone-`.ipa` aus dem Release |
| Mehrere PCs | nein | ja |
| Benachrichtigungen im Hintergrund | eingeschränkt | ja |

## Einschalten (PC)

*Einstellungen → Handy-Fernbedienung* (2.8.9)

**1. Einschalten**

Sieh und steuere dieses Programm vom Handy aus. Drei Schritte, dann bist du fertig.

**2. Wo möchtest du dein Handy benutzen?**

- **Nur zu Hause:** Handy und PC sind im selben WLAN. Mehr musst du nicht einrichten.
- **Zu Hause und unterwegs:** Zu Hause läuft alles weiter über dein WLAN. Unterwegs kommt dein eigenes, kostenloses Cloudflare-Postfach dazu. Du koppelst das Handy nur einmal, danach wechselt es von selbst.

## Koppeln (Handy)

### Nur zu Hause

1. Das Handy muss im selben WLAN sein wie dieser PC.  
2. Öffne die Handy-App, tippe auf „PC hinzufügen“ und scanne diesen QR-Code. Ohne App: mit der Kamera scannen und den Link im Browser öffnen.  
3. Fragt Windows nach der Firewall, klicke auf „Zugriff zulassen“.  
Das machst du je Handy nur einmal.  

### Zu Hause und unterwegs

1. Öffne die Handy-App. Wo du gerade bist, ist egal, auch mobile Daten und VPN stören nicht.  
2. Tippe auf „PC hinzufügen“ und scanne diesen QR-Code.  
Einmal je Handy genügt. Danach wechselt es von selbst: zu Hause dein WLAN, unterwegs dein Postfach.  
Zeig den Code sonst niemandem, denn er lässt ein Handy herein.  

## App installieren

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` laden, öffnen, einmal *Unbekannte Apps installieren* erlauben. Updates installieren sich über die alte Version.
- **iPhone:** `…-iOS-unsigned.ipa` laden, mit [Sideloadly](https://sideloadly.io/) und deiner kostenlosen Apple-ID installieren. Apple lässt solche Apps 7 Tage laufen; Sideloadly erneuert sie, solange es auf dem PC läuft.

## Was du tun kannst

Übersicht mit Fortschritt und Restzeit; Spielzeit, Achievements und Free Packages starten/stoppen; Listen mit Suche; einzelne Spiele starten; Anzahl gleichzeitig ändern; Log lesen; Benachrichtigungen (Ziel erreicht, Pakete hinzugefügt, Lauf fertig). Achievements starten erst nach einer Bestätigung auf dem Handy.

**Offline-Alarm:** Ist ein PC 30 Minuten lang nicht erreichbar (15–240, pro PC einstellbar), meldet sich das Handy einmal, und noch einmal, wenn er wieder da ist.

## Sicherheit

- **Standardmäßig aus.**
- Jede Anfrage braucht den Kopplungscode; 10 falsche Codes sperren die Adresse für eine Minute. *Neuer Code* trennt alle Handys.
- **Verschlüsselt (0.7.7):** HTTPS mit einem Zertifikat, das der PC selbst erstellt. Der QR-Code enthält seinen Fingerabdruck, die App akzeptiert also nur *deinen* PC (Pinning) – niemand im selben WLAN kann mithören. Seit 0.8.2 wird das Zertifikat mit der bewährten Bibliothek `cryptography`/OpenSSL erstellt.
- **Neues Zertifikat:** nie / bei jedem Start (Standard) / alle X Tage oder Wochen. Gekoppelte Handys übernehmen es von selbst.
- Ein Browser warnt einmal pro Zertifikat (selbst erstellt) – das ist normal.

## Bleibt gekoppelt (1.2.2)

- Kopplungscode, Kopplungspasswort, Steam-API-Key, IsThereAnyDeal-Key und KI-Key liegen **verschlüsselt** in `config.json` (Windows-DPAPI – nur dein Windows-Konto auf diesem PC kann sie öffnen). Klartext älterer Versionen wird beim ersten Start verschlüsselt. Nach einem Neustart von App oder PC verbindet sich das Handy einfach wieder.
- Die Handy-App bewahrt ihre Kopplungen im sicheren Speicher des Handys auf (Keystore / Keychain).
- **Neue IP-Adresse?** Die App fragt im Heimnetz nach ihrem PC (über eine ID aus dem Kopplungspasswort) und übernimmt die neue Adresse selbst. iPhone: Per Sideloading installierte Apps dürfen diese Suche evtl. nicht senden – dann die neue Adresse einmal eintippen.

## Einmal-Codes (1.2.2)

- Die App schickt nicht mehr den festen Code, sondern einen **8-stelligen Einmal-Code** (TOTP, RFC 6238, HMAC-SHA256), der alle 30 Sekunden wechselt und aus dem Kopplungspasswort entsteht. Ein abgefangener Code ist eine halbe Minute später wertlos.
- Eine neue Kopplung bekommt ein zufälliges **128-stelliges Passwort**. *🔑 Passwort für Einmal-Codes …* erzeugt ein neues oder nimmt dein eigenes (16–128 sichtbare Zeichen). Eine Änderung trennt alle Handys – QR-Code neu scannen.
- Die Uhren von Handy und PC dürfen etwas abweichen; die App gleicht das selbst aus. Die Browser-Seite nutzt weiter den Kopplungscode.

## App-Einstellungen (1.2.2)

Zahnrad in der App: **Startbildschirm** – automatisch (direkt zum PC, wenn nur einer angezeigt wird), immer die Übersicht, der zuletzt geöffnete PC oder ein fester PC. **Angezeigte PCs** – PCs, die du nicht nutzt, ausblenden; sie bleiben gekoppelt.

## Handy-App: direkt zum Haupt-PC (2.2.4)

- **Die Übersicht lässt sich abschalten:** Ausgeschaltet öffnet die App immer direkt deinen Haupt-PC, und der Pfeil oben links verschwindet. Deine anderen PCs und „PC hinzufügen“ stehen dann im Reiter „Einstellungen“. Der Schalter steht ganz oben in den App-Einstellungen unter *Startbildschirm*, dort wählst du auch den Haupt-PC.
- **Der Weg wird angezeigt:** Unter dem Namen des PCs steht jetzt, worüber das Handy verbunden ist: Heimnetz, Tailscale oder Cloudflare.

## Handy-App: Ping und Änderungsliste (2.2.6)

- **Ping-Knopf:** In der Übersicht, unter den Karten. Drücken, warten, und schon stehen die Millisekunden für den ganzen Weg vom Handy zum PC und zurück da, samt dem Weg, den es genommen hat. Ein Tipp auf die Karte zeigt die letzten Messungen, was gemessen wird und die Optionen.
- **Änderungsliste in der App:** In den Einstellungen auf die App-Version tippen: alle Versionen, die neueste zuerst, in deiner Sprache, mit Suche und Markierung für die Version auf dem Handy und auf dem PC. Eine Kopie bleibt auf dem Handy, du kannst sie also auch ohne Internet lesen.

## Handy-App: Ping-Verlauf (2.3.3)

- **Jeder Ping wird aufgehoben:** Der PC schreibt jede Messung in seine Cache-Datenbank, und das Handy lädt den Verlauf von dort, für einen Tag, eine Woche oder alles. Ein neues Handy oder eine neu installierte App zeigt die alten Messungen sofort. Am PC lässt sich das abschalten oder einstellen, wie lange Pings bleiben.
- **Zwei Richtungen:** Handy zu PC stoppt das Handy, PC zu Handy stoppt der PC. Beides sind Hin- und Rückwege, denn für einen einzelnen Weg müssten zwei Uhren auf die Millisekunde gleich gehen.

## Handy-App: das Protokoll als Mini-Terminal (2.4.8)

- **Laden wie im Hackerfilm:** Öffne *Protokoll*, und das echte Protokoll des PCs rauscht Zeile für Zeile durch. Jede Statuszeile ist gemessen: der Weg zum PC, die Verschlüsselung, wie schnell der PC geantwortet hat und wie viele Zeilen schon da sind, als Zahl und in Prozent.
- **Bleibt live:** Neue Zeilen erscheinen unten von selbst. Zum Nachlesen einfach hochscrollen, ein Tipp bringt dich zurück zur neuesten Zeile. Das ganze Protokoll lässt sich kopieren. Nach einem Neustart des Programms zeigt der PC auch die letzten Zeilen von davor.
- **Kein falsches „leer“ mehr:** Die Seite sagte „Das Protokoll ist leer“, auch wenn sie noch lud oder der PC nicht antwortete. Jetzt steht da, was gerade passiert und woran es liegt. Auf dem iPhone füllt der Hintergrund außerdem wieder die ganze Breite.
- **Alles einstellbar:** Tempo (oder ganz ohne Show), einmal je Besuch oder jedes Mal, Grün, Bernstein, Weiß oder die Farbe der App, Zeilenzahl, Schriftgröße und Zeilenumbruch.

### Das Protokoll am Handy ist live und so lang, wie du willst (2.7.4)

- **In Echtzeit:** Eine neue Zeile steht in dem Moment auf dem Handy, in dem der PC sie schreibt, auch unterwegs über dein Cloudflare-Postfach. Bisher kamen alle paar Sekunden ganze Pakete von Zeilen auf einmal.
- **So viele Zeilen, wie du willst:** Wähle oben auf der Protokoll-Seite 100, 200, 500, 1000, 2000, 5000 oder alles aus der Logdatei. Alles rauscht durch, und auch eine riesige Datei steht schnell auf dem Bildschirm.
- **Die ganze Logdatei:** Das Handy zeigt jetzt, was der PC in seine Logdatei schreibt, nicht nur die Zeilen im Programmfenster. Du kannst zurückschalten und zwischen live, alle 3, 5 oder 15 Sekunden und nur von Hand wählen.
- **Was es braucht:** PC und Handy-App ab dieser Version. Bei einem älteren PC sieht die Seite alle 3 Sekunden nach neuen Zeilen.

### Das Protokoll bricht beim Laden nicht mehr ab (2.8.3)

- **Es kommt wirklich alles an:** Bei „Alle“ konnte das Protokoll nach ein paar tausend Zeilen stehen bleiben, weil eine einzige verlorene Antwort das ganze Laden beendete. Über Mobilfunk, ein VPN oder dein Cloudflare-Postfach passiert das leicht. Jetzt fragt die App von selbst noch einmal und macht an genau derselben Zeile weiter, ohne Lücke und ohne Doppeltes.
- **Es passt sich der Leitung an:** Bei schneller Verbindung werden die Stücke größer, bei schlechter kleiner. Bleibt die Verbindung länger weg, bleibt alles schon Geladene stehen, und es geht von selbst weiter, sobald sie wieder da ist, oder mit „Weiterladen“. Neu sein muss dafür nur die Handy-App.

## Sag deinem PC, was er tun soll: Sprachbefehle in der Handy-App (3.1.1)

- **Sagen oder tippen:** Ein Mikrofon-Knopf in der Übersicht öffnet die Seite. „Starte Portal 2“, „Stopp alles“ und „12 Spiele gleichzeitig“ klappen, und der PC findet das Spiel auch, wenn der Name nur halb verstanden wurde.
- **Erst zeigen, dann ausführen:** Du siehst, was gehört wurde und was der PC tun würde, und erst dein Tipp führt es aus. Auf Wunsch läuft es nach 3 Sekunden oder es wird nur bei Zweifeln gefragt. Erfolge freischalten braucht immer einen eigenen Tipp.
- **Kein neuer Dienst, keine Kosten:** Zuhören tut die Spracherkennung des Handys, den Satz versteht dein PC, in 40 Sprachen. Die Android-App bekommt keinen Zugriff auf das Mikrofon, das iPhone fragt einmal.
- **iPhone: auch mit Siri und Kurzbefehlen:** „Befehl für GAMING-PC“ fragt nach dem Satz, wiederholt, was verstanden wurde, und führt es dann aus.

## Android-App: von Grund auf neu im Pixel-Look (2.5.0)

- **Googles eigene Bausteine:** Die Android-App nutzt jetzt Googles neuestes Design, Material 3 Expressive: die Farben deines Hintergrundbilds, große Zahlen, bewegte Fortschrittswellen und echte Spielbilder. Sie sieht aus und bewegt sich wie die Apps auf einem Pixel.
- **Alles ist wieder da:** Jede Seite, Meldung und Einstellung ist mitgekommen, dazu die Gesamtstunden live mit zwei Nachkommastellen und eine Kachel für die Schnelleinstellungen. Der Download schrumpft von 58 MB auf unter 4 MB.
- **Einmal neu koppeln:** Installiere sie über die alte App und scanne den QR-Code deines PCs noch einmal. Die App erinnert dich daran. Am PC ändert sich nichts. Android 17 fragt außerdem, ob die App mit Geräten in deinem Heimnetz sprechen darf.
- **Zwei echte Apps:** Beide Handy-Apps sind jetzt in der Sprache ihres Handys geschrieben, der gemeinsame Flutter-Code ist weg. Die zusätzliche iPhone-Datei für iOS unter 17 endet deshalb mit v2.4.9.

## Den Jahresrückblick gibt es jetzt auch am Handy (2.7.7)

- **Die Personalakte deines PCs zum Durchwischen:** Deckblatt, Stechkarte, Schichten, Einsätze, Ehrungen und Arbeitszeugnis, mit denselben Zahlen wie in der Desktop-App. Auch der Stempel saust herunter, und du spürst ihn.
- **Mit Steam Replay:** Die Zahlen von Steam stehen neben denen deines PCs. Der PC fragt Steam, deine Anmeldung bleibt also auf dem PC.
- **Wo du ihn findest:** das ganze Jahr auf der Seite „Bibliothek“ und rund um Silvester gleich auf der ersten Seite der Handy-App. Auch frühere Jahre kannst du dir ansehen.
- **Was du am PC eingestellt hast, gilt auch hier:** versteckte Spielnamen, das nüchterne Zeugnis und die Seite mit Steam Replay werden übernommen. PC und Handy-App brauchen diese oder eine neuere Version.

## Info-Tafel nach einem Internet-Ausfall (2.5.1)

- **Info-Tafel auf dem Handy:** Beim nächsten Öffnen der Handy-App liegt einmal eine Tafel darüber: wie lange der PC weg war, was weiterlief und was angekommen ist. Eine Meldung sagt dir, wenn der PC zurück ist und wie der Vergleich ausging.

### Internet-Ausfälle abhaken, später nachsehen und alle IP-Adressen sehen (2.8.5)

- **Abgehakt heißt weg:** Die Meldung über einen Ausfall hat einen Knopf „Als gelesen markieren“. Danach verschwindet sie aus der Übersicht, am PC und auf jedem Handy. Vorher blieb sie einen ganzen Tag stehen.
- **Verlauf der Ausfälle:** Der PC schreibt auf, wann das Internet weg war, wie lange und ob danach bei Steam alles angekommen ist. PC und Handy zeigen das unter „Internet und IP-Adressen“, mit Anzahl, Gesamtdauer und dem längsten Ausfall. Wie lange er aufbewahrt wird, ob kurze Ausfälle zählen und ob überhaupt etwas gespeichert wird, bestimmst du (*Einstellungen → Cache*).
- **Welches Gerät hat welche IP:** Dieselbe Seite nennt die Adressen des PCs und deiner Handys: Heimnetz, Mobilfunk, VPN und die Adresse, die das Internet sieht, mit Land. Antippen kopiert. Die Adresse im Internet kommt von Cloudflare; das lässt sich abschalten.
- **Cloudflare bleibt Cloudflare:** Die Handy-App zeigte manchmal „Heimnetz“, obwohl sie über Cloudflare verbunden war. Sie hielt „noch nicht bekannt“ für „zu Hause“. Jetzt zeigt sie den Weg, den die letzte Antwort wirklich genommen hat, und gar nichts, solange es noch keine gab.

### Stolperdraht: wie viel fehlt, warum, und was hilft (2.8.6)

- **Schluss mit „irgendwas stimmt nicht“:** Der Stolperdraht nennt jedes betroffene Spiel, mit den Stunden in der App, den Stunden bei Steam, dem Versatz dazwischen und dem Zeitpunkt, seit dem Steam nicht mehr zählt. Darunter steht die wahrscheinliche Ursache, zum Beispiel ein Internet-Ausfall mit Uhrzeit, am PC und am Handy.
- **Reparieren mit einem Tipp:** „Spiel neu starten“ beendet das Spiel, startet es neu und holt die fehlende Zeit nach. Mit „Von selbst reparieren“ macht die App das allein, höchstens zweimal je Spiel; danach sagt sie, was sonst noch hilft. Beides lässt sich abschalten, und die Seite zeigt, was repariert wurde und ob Steam wieder zählt.
- **Früher Alarm:** Ein Update der App lässt das Warten nicht mehr von vorn beginnen. Bei einem schon beendeten Spiel reichen 30 fehlende Minuten für eine Meldung statt drei Stunden. Beide Grenzen stehen in den Einstellungen.

## Die Android-App aktualisiert sich selbst (2.5.2)

- **Updates von selbst (Android):** Die App sucht auf GitHub nach einer neuen Version, lädt sie und installiert sie. Erlaube ihr einmal, Apps zu installieren; ab Android 12 fragt sie danach nicht mehr. Auf älteren Handys fragt Android jedes Mal. Der Knopf für sofort steht ganz oben unter „Was ist neu“.
- **Wie du es magst:** Von selbst installieren, laden und fragen, nur Bescheid sagen oder aus. Unter „Erweitert“: wie oft sie nachsieht, nur im WLAN, wann sie installieren darf, nur beim Laden des Akkus.
- **Geprüft, bevor sie installiert:** Die App vergleicht die Prüfsumme der Datei mit der von GitHub und die Signatur mit ihrer eigenen. Passt etwas nicht, wird die Datei gelöscht.
- **iPhone:** Apple lässt nicht zu, dass sich eine vom Computer installierte App selbst ersetzt. Die App sagt, wenn es eine neue Version gibt, und führt zur Datei.

## Android-App: zurück zu einer älteren Version, und ein neuer Name (2.7.5)

- **Zurück zu einer älteren Version:** Öffne in der Änderungsliste der Android-App eine ältere Version und tippe auf „Downgrade auf …“. Eine Warnung sagt dir, was schiefgehen kann und was du verlierst. „Weiter“ bleibt 10 Sekunden gesperrt. Die App prüft die Datei von GitHub, bevor sie sie benutzt.
- **Ab v2.7.5 bleibt alles da:** Diese Versionen ersetzen sich in beide Richtungen, mit gekoppelten PCs, Einstellungen und Nachrichten. Die App schreibt sich deine Einstellungen vorher auf und ergänzt bei der Rückkehr, was die alte Version vergessen hat.
- **Älter als v2.7.5:** Das erlaubt Android nur nach dem Deinstallieren, und das löscht die gekoppelten PCs, Einstellungen und Nachrichten auf dem Handy. Die App legt die geprüfte Datei in „Downloads“ und zeigt die drei Schritte, die noch fehlen. Am PC ändert sich nichts.
- **Automatische Updates danach:** Von Haus aus sagt die App nur noch Bescheid, wenn es eine neue Version gibt, und klettert nicht von selbst wieder hoch. Einstellbar unter *App-Einstellungen → App-Updates → Erweitert*.
- **Neuer Name:** Die Handy-App heißt jetzt auf Android und iPhone *SIA: Remote Control*, unter dem Symbol kurz *SIA Remote*. SIA steht für Steam Idle Automation. Deine gekoppelten PCs bleiben. Auf dem iPhone gibt es den Weg zurück nicht, weil Apple ihn nicht erlaubt.

## Android: Widget für den Startbildschirm (3.1.0)

- **Dein PC auf dem Startbildschirm:** Das Widget zeigt Fortschritt, Restzeit und die laufenden Spiele mit Cover, das sich mit Farbe füllt, je näher das Ziel rückt. Es passt sich seiner Größe an, vom schmalen Streifen bis zur ganzen Liste. Antippen öffnet die passende Seite oder das Spiel, ein Knopf fragt neu nach, ein anderer startet oder stoppt. Erfolge kann das Widget nur stoppen, weil die App vor dem Freischalten nachfragt.
- **Jedes Widget mit eigenen Einstellungen:** welcher PC, Spielzeit, Erfolge, Gratis-Pakete oder alles auf einen Blick, hell oder dunkel, Durchsichtigkeit, Schriftgröße, Anzahl und Reihenfolge der Spiele und vieles mehr. Hinzufügen kannst du es in den App-Einstellungen oder indem du eine freie Stelle auf dem Startbildschirm gedrückt hältst; ab Android 12 änderst du es, indem du das Widget gedrückt hältst.
- **Schont den Akku, auch unterwegs:** Es fragt alle 30 Minuten (einstellbar, oder nur beim Antippen), pausiert bei schwachem Akku und geht auch über dein Cloudflare-Postfach. Solange die App oder „Sofort melden“ an ist, hört es einfach mit. Ist der PC nicht erreichbar, bleiben die letzten Zahlen mit ihrer Uhrzeit stehen. In der Demo zeigt es nur den erfundenen PC.
- **Android: „Spielbilder zeigen“ lässt sich abschalten:** Dann laden weder App noch Widget Bilder von Steam. Die Datenschutzerklärung versprach diesen Schalter schon, bisher hatte ihn aber nur die iPhone-App.

## iPhone: Das Widget zieht mit Android gleich (3.1.3)

- **Große Fassung, Restzeit und Knöpfe:** Das Widget gibt es jetzt auch in Groß, auf dem iPad sogar extragroß, mit einer Liste der laufenden Spiele, deren Cover sich mit Farbe füllen. Es zeigt die Restzeit. Ein Knopf fragt neu nach, ein anderer startet oder stoppt, beide ohne die App zu öffnen. Erfolge lassen sich dort nur stoppen, weil die App vor dem Freischalten nachfragt.
- **Jedes Widget mit eigenen Einstellungen:** gedrückt halten und „Widget bearbeiten“ wählen. Welcher PC, welcher Bereich oder alles auf einen Blick, hell oder dunkel, Farbe, Schriftgröße, Zahl und Reihenfolge der Spiele, wie oft es nachfragt und vieles mehr.
- **Es fragt den PC selbst:** alle 30 Minuten oder wie du es einstellst, auch über dein Cloudflare-Postfach. Im Stromsparmodus macht es Pause. Ist der PC nicht erreichbar, bleiben die letzten Zahlen mit ihrer Uhrzeit stehen.
- **Ein leeres Widget sagt, warum:** Antippen führt zu einer neuen Seite in der App mit dem Grund, einer Anleitung und einer Vorschau. Die iPhone-Datei nennt jetzt das gemeinsame Fach von App und Widgets, damit AltStore und SideStore es einrichten können. Mit Sideloadly und kostenloser Apple-ID bleibt das Widget wahrscheinlich weiter leer.

## Handy-Einstellungen neu geordnet, ab Werk überall gleich (3.1.5)

- **Alle PC-Einstellungen an einem Ort:** Ganz unten auf der Seite des PCs in der Handy-App steht jetzt der Eintrag „Alle PC-Einstellungen“. Dort liegt auch die Design-Seite des PCs, und viele Knöpfe gehen ebenfalls von dort, zum Beispiel eine neue Prüfung oder eine Testnachricht. Was nur am PC geht, etwa Schlüssel eintragen, anmelden und löschen, steht dort mit Namen, statt einfach zu fehlen.
- **Überall die gleichen Einstellungen, ab Werk an:** Direkt darüber wählst du, ob und was geteilt wird. Dein PC und seine Handys sind sich jetzt von selbst einig. Das Handy sagt es einmal, und ein Tipp macht es rückgängig und holt seine eigenen Einstellungen zurück. Wer früher Nein gesagt hat, bleibt in Ruhe.
- **Neuer Schalter am PC:** „Handys mit synchronisieren“ in den Einstellungen der Handy-Fernbedienung, ab Werk an. Handys, die keine Einstellungen ändern dürfen, bleiben außen vor.
- **Weiterhin nie geteilt:** Design, Farben und alles Geheime. Womit sich ein Handy selbst aussperren könnte, wird weiterhin nur am PC geändert.

## Android- und iPhone-App auf demselben Stand (3.1.4)

- **Android, ohne die App zu öffnen:** Der Live-Fortschritt lässt sich auf Spielzeit, Erfolge oder Gratis-Pakete eingrenzen, stoppt alles mit einem Knopf und zeigt einen Countdown bis zum nächsten fertigen Spiel. Langes Drücken auf das App-Symbol bietet Status, Spielzeit, Gratis-Pakete und Stoppen an.
- **Android, in der App:** ein Spiel direkt aus der Liste starten und stoppen, seine Shop-Seite teilen, seine Erfolge filtern und sehen, wann du sie freigeschaltet hast. Neue Einstellungen: wie oft sich die Zahlen erneuern, Rückfrage vor dem Stoppen, Vibration und eine verdeckte Vorschau in der App-Übersicht (ab Android 13).
- **iPhone:** Listen laden am Ende von selbst weiter. Sperrt iOS die Kamera oder die Mitteilungen, sagt die App das jetzt und führt zur richtigen Einstellung, statt ein schwarzes Bild oder gar nichts zu zeigen.
- **Im Gleichschritt:** Diese Einstellungen wandern jetzt zwischen Android und iPhone, auch die Wahl, welche Stunden für die Rangliste zählen. Farben und Design bleiben auf jedem Gerät eigen. Was nur ein System erlaubt, bleibt dort, zum Beispiel das Selbst-Update auf Android.

## Ein Speichern-Knopf, statt alles sofort zu ändern (3.1.6)

- **Speichern-Knopf:** Einstellungen, die die laufende Liste neu aufbauen (Minuten je Spiel, Ziel, Reihenfolge, Ausschlüsse und mehr), warten jetzt, bis du „Speichern“ drückst. Speichern stoppt alle laufenden Spiele und fängt mit den neuen Einstellungen neu an. Die gelaufene Zeit zählt.
- **Android und iPhone:** Dieselben Einstellungen haben dort denselben Knopf. Mehrere Änderungen gehen zusammen an den PC.

## Achievements vergleichen (3.2.6)

- **Auch auf Android und iPhone:** „Achievements vergleichen“ auf der Statistik-Seite der App und auf der Seite jedes Spiels: die Rangliste, ein Freund und jedes Achievement eines Spiels mit Datum. Welche Handys es sehen dürfen, bestimmst du am PC (`remote_friend_achievements`): wie bei den Stunden, alle, die mit „Steuern“, nur Admin-Handys oder keines. Unterwegs ist es verschlüsselt, und das Handy speichert nichts davon.

## Die ganze Handy-App in Echtzeit (3.7.1)

- **Was am PC passiert, steht sofort am Handy:** Jede Seite, die etwas von deinem PC zeigt, läuft von selbst mit, bis zu einmal pro Sekunde. Das gilt für die Übersicht, die Listen, die Statistik, die Downloads und alle anderen. Bisher fragte jede Seite alle paar Sekunden neu nach.
- **Nur Änderungen reisen:** Der PC wartet, bis etwas anders ist, und schickt dann nur diesen Teil. Solange nichts passiert, wird fast nichts gesendet.
- **Auch unterwegs kostenlos:** Über dein Cloudflare-Postfach hält die App jetzt eine Leitung offen, solange du hinschaust. Cloudflare zählt zwanzig Nachrichten darauf als eine Anfrage. Der PC zählt außerdem selbst mit: Nach vielen Stunden an einem Tag schickt er seltener, alle 5 und später alle 30 Sekunden, damit das Gratis-Limit reicht.
- **Postfach einmal neu einrichten:** Die offene Leitung braucht dessen neue Version. Der PC sagt dir Bescheid, es sind ein paar Klicks, und kein Handy muss neu gekoppelt werden. Bis dahin fragt die App unterwegs wie bisher alle paar Sekunden nach.
- **Android und iPhone:** Beide Apps können es. In den Einstellungen der App bietet „In Echtzeit aktualisieren“ die Wahl zwischen „Immer“, „Nur auf dem direkten Weg“ und „Aus“. Auf einem echten iPhone ist es noch nicht ausprobiert.

## Ein Spieleabend mit deinen Steam-Freunden (3.6.7)

- **Auf Android und iPhone:** dieselben Gruppen, Filter und dasselbe Los, auch in der Demo. Welche Handys es sehen dürfen, bestimmst du am PC (`remote_night`): wie bei den Stunden, alle, die mit „Steuern“, nur Admin-Handys oder keines. Die Namen reisen verschlüsselt, und das Handy speichert nichts davon.
- Namen deiner Freunde und welche Spiele sie haben gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Steam zeigt beides ohnehin allen, und das Handy speichert nichts davon.

## Spielzeit auch am Handy mit Freunden vergleichen (3.2.1)

- **Android und iPhone:** Der Vergleich mit deinen Steam-Freunden öffnet sich jetzt auf der Statistik-Seite der App: dein Platz, wer knapp über und unter dir liegt, alle der Reihe nach und jedes Spiel neben dem Freund, der es am meisten gespielt hat. Alle Stunden oder die letzten zwei Wochen, mit Suche.
- **Ein Freund:** Tippe auf einen Namen und du siehst jedes gemeinsame Spiel nebeneinander, alle oder nur die, bei denen einer von euch vorn liegt. „Neu lesen“ fragt über den PC bei Steam nach.
- **Die Namen bleiben in deiner Hand:** Sie gehen nur an gekoppelte Handys und nur über die verschlüsselte Leitung, und das Handy speichert nichts davon. Welche Handys sie sehen dürfen, stellst du am PC ein: alle, die mit „Steuern“, nur Admin-Handys oder keines (`remote_friends`).

## Beide Zeiten am Handy: für die jetzigen Spiele und mit allen Gratis-Paketen (3.7.2)

- **Halbzeit, aber ehrlich:** Solange Free Packages läuft, zeigt die Spielzeit-Seite am Handy zwei Zeiten, jede mit ihrem Prozentwert, auf Android und iPhone gleich: bis die jetzigen Spiele fertig sind, und bis auch alles fertig ist, was Free Packages noch nachlädt. Darunter steht, wie viele Pakete noch kommen und wann alles fertig sein dürfte. Die Browser-Seite zeigt es auch.
- **Eine Schätzung für alle:** Desktop-App, Handys und Browser-Seite rechnen jetzt mit denselben Zahlen. Bisher wussten die Handys nicht, dass Free Packages ständig Spiele nachlegt oder dass Achievements der Spielzeit Plätze wegnehmen.

## Steam-Anmeldung übers Handy geht wieder, mit Vorwarnung vor dem Ablaufen (3.7.3)

- **Steam will es mit eigenen Augen sehen:** Die Steam-App nimmt keinen Anmelde-Link mehr an, den eine andere App öffnet, sie besteht aufs Scannen. Darum zeigt der PC den QR-Code jetzt groß im Vordergrund, und die Handy-App führt zum Scanner von Steam, auf Android und iPhone gleich. Ist die Steam-App auf einem zweiten Gerät, kann das Handy den Code auch selbst zeigen.
- **Gewarnt, bevor das Licht ausgeht:** Kann sich die Anmeldung nicht mehr selbst erneuern, etwa nach einem neuen Windows, sagen PC und Handy Bescheid, solange sie noch gilt, samt den verbleibenden Stunden. Bisher blieb sie einen Tag später einfach stehen. Beides lässt sich abschalten.

## Spielzeit aus Bausteinen, auf ihrer eigenen Seite (3.1.7)

- **Blöcke statt einer langen Einstellungsliste:** Was läuft, wie lange und in welcher Reihenfolge, stellst du jetzt direkt auf der Spielzeit-Seite ein. Ein Plan besteht aus Blöcken, die nacheinander laufen, zum Beispiel: erst gekaufte Spiele auf 36 bis 384 Stunden, dann alle Gratis-Spiele bis 10 Stunden. Du kannst mehrere Pläne behalten und zwischen ihnen wechseln.
- **Android und iPhone:** Dieselben Blöcke öffnest du dort auf der Spielzeit-Seite der App.

## Kartenwächter (3.3.1)

- **Auch auf Android und iPhone:** Die Seite mit den Sammelkarten zeigt, wann der PC zuletzt nachgeschaut hat, wann er es wieder tut und worauf er wartet. Alle Einstellungen gibt es dort auch.

## Workshop-Mods beobachten und sichern (3.5.9)

- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filtern, auch in der Demo. Von dort kannst du neu nachsehen oder kopieren lassen; die Dateien bleiben immer auf dem PC, und Ordner werden nie gesendet.
- Handys sehen die Mods mit Stand und Größe, nie einen Ordner dieses PCs. Die Kopien landen immer auf dem PC. Ausgeblendete Spiele bleiben ausgeblendet.

## Programme, die mit deinen Spielen starten und enden (3.5.8)

- **Auf Android und iPhone:** Du siehst, welche Programme offen sind und was zuletzt passiert ist, auch in der Demo, und kannst jedes an- und ausschalten. Ein Handy kann kein Programm hinzufügen oder starten und sieht nie eine Datei oder einen Ordner.
- Das Handy sieht die Namen der Programme, ob sie offen sind und was zuletzt passiert ist, nie eine Datei oder einen Ordner. Handys, die steuern dürfen, können ein Programm an- und ausschalten. Hinzufügen oder starten können sie keins.

## Deine Spiele aus anderen Läden, verglichen mit Steam (3.5.6)

- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filtern, auch in der Demo. Ordner werden nie geschickt, ausgeblendete Spiele bleiben draußen, und du bestimmst, welche Handys sie sehen.
- Das Handy bekommt die Namen, die Läden, ob ein Spiel installiert ist, deine Stunden und den Treffer bei Steam. Ordner bekommt es nie. Ausgeblendete Spiele bleiben draußen.

## Eigene Notizen, Noten und Stand für jedes Spiel (3.5.5)

- **Auf Android und iPhone:** lesen, schreiben, benoten und anheften vom Sofa aus, auch in der Demo. Wurde die Notiz inzwischen am PC geändert, wird nichts überschrieben, sondern du erfährst es. Das Handy behält keine Kopie, und du bestimmst, welche Handys die Notizen sehen.
- Das Handy bekommt alles, was du geschrieben hast, dazu deine Noten, den Stand und deine Stunden, immer verschlüsselt. Es speichert nichts davon. Handys, die steuern dürfen, können auch schreiben. Ausgeblendete Spiele bleiben draußen.

## Spielstände in der Steam-Cloud ansehen und auf den PC sichern (3.5.3)

- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filter, auch in der Demo, und ein Knopf, mit dem der PC ein Spiel oder alle kopiert. Die Kopien landen immer auf dem PC, und Dateinamen sieht das Handy nicht.
- Handys sehen die Spiele mit Anzahl und Größe der Dateien, nie Dateinamen oder Inhalte. Die Kopien landen immer auf dem PC. Ausgeblendete Spiele bleiben draußen.

## Wie viele Menschen deine Spiele gerade spielen (3.5.2)

- **Auf Android und iPhone:** dieselbe Liste mit Suche und Filter, auch in der Demo. Ausgeblendete Spiele bleiben draußen.
- Das Handy bekommt die Namen deiner Spiele, wie viele sie gerade spielen und deine eigenen Stunden. Ausgeblendete Spiele bleiben draußen.

## Startoptionen aller Spiele sehen, ändern und zurückholen (3.5.0)

- **Auf Android und iPhone nur zum Lesen:** Eine Startoption kann jedes Programm starten, deshalb kann kein Handy eine ändern. Passwörter und Schlüssel darin schwärzt der PC, bevor er sie schickt.
- Nur zum Lesen: Startoptionen können jedes Programm starten, deshalb ändert man sie nur am PC. Passwörter und Schlüssel darin sind geschwärzt, ausgeblendete Spiele bleiben draußen.

## Sehen, welche DLCs deinen Spielen fehlen und was sie kosten (3.4.9)

- **Auch auf Android und iPhone:** Die Seite „DLCs deiner Spiele“ in der Bibliothek zeigt dieselben Listen. Das Handy speichert nichts davon.
- Das Handy bekommt die Namen und Preise der fehlenden DLCs und wie viele DLCs du je Spiel hast. Ausgeblendete Spiele bleiben draußen.

## Sehen, welche deiner Spiele es nicht mehr zu kaufen gibt (3.4.7)

- **Auch auf Android und iPhone:** Die Seite „Nicht mehr zu kaufen“ in der Bibliothek zeigt dieselbe Liste. Das Handy speichert nichts davon.
- Das Handy bekommt die Namen dieser Spiele, seit wann sie weg sind und deine Stunden darin, auf Wunsch auch die von deiner Wunschliste. Ausgeblendete Spiele bleiben draußen.

## Steams Downloads im Blick (3.4.6)

- **Auch auf Android und iPhone:** Die Seite „Steam-Downloads“ in der Bibliothek zeigt dasselbe. Ein Handy, das steuern darf, kann das Idlen Platz machen oder weiterlaufen lassen. Das Handy speichert nichts davon.
- Das Handy bekommt Namen und Größe von allem, was Steam lädt und geladen hat, das Tempo und ob das Idlen Platz macht. Keine Ordner. Ein Handy mit Steuerrecht kann das Idlen Platz machen oder weitergehen lassen.

## Den Stapel der Schande abarbeiten (3.4.4)

- **Auch auf Android und iPhone:** Die Seite „Stapel der Schande“ in der Bibliothek zeigt dieselben Listen. Ein Handy, das steuern darf, kann auch den Zustand eines Spiels setzen. Das Handy speichert nichts davon.
- Das Handy bekommt die Namen deiner Spiele mit ihrem Stand, deine eigenen Stunden, die Durchspielzeit und wann du zuletzt wirklich gespielt hast. Es kann auch den Stand eines Spiels setzen.

## Ein Trophäenschrank mit deinen seltensten Achievements (3.4.3)

- **Auch auf Android und iPhone:** Die Seite „Trophäenschrank“ in der Bibliothek zeigt dieselben Listen und den Schalter. Das Handy speichert nichts davon.
- Das Handy bekommt die Namen deiner seltensten Achievements samt Spiel, die Punkte und die Summen. Ausgeblendete Spiele bleiben draußen.

## Ein Tagebuch, was du wirklich gespielt hast (3.4.1)

- **Auch auf Android und iPhone:** Die Seite „Spieltagebuch“ in der Bibliothek zeigt dieselben Listen. Das Handy speichert nichts davon und kann nichts löschen.
- Das Handy bekommt, wann du welches Spiel wie lange gespielt hast, und die echten Stunden deiner Bibliothek. Vom Handy aus lässt sich nichts ändern oder löschen.

## Welche Spiele weg können, wenn ein Laufwerk voll ist (3.4.0)

- **Auch auf Android und iPhone:** Die Seite „Platz schaffen“ in der Bibliothek zeigt jedes Laufwerk und dieselbe Liste. Handys, die den PC steuern dürfen, können ein Spiel schützen. Deinstallieren lässt sich vom Handy aus nichts.
- Das Handy bekommt den kurzen Namen jedes Laufwerks, den freien Platz und je Spiel Name, Größe, eigene Stunden, letztes Spielen und Alter des Spielstand-Backups. Keine Ordner. Vom Handy aus lässt sich nichts deinstallieren.

## Screenshots landen von selbst in deinem eigenen Ordner (3.3.8)

- **Auch auf Android und iPhone:** Die Seite „Screenshots“ in der Bibliothek zeigt, wie viele Bilder jedes Spiel hat und wie viele davon kopiert sind. Handys, die den PC steuern dürfen, können neue kopieren lassen. Kleine Vorschaubilder am Handy sind aus, bis du sie am PC erlaubst, denn auf Screenshots können Chats oder Namen zu sehen sein.
- An diese Handys gehen nur die Namen der Spiele, Anzahl, Datum und Größe. Ein Handy, das steuern darf, kann neue Bilder auch kopieren lassen.
- Aus, bis du es einschaltest, denn auf Screenshots können Chats oder Namen zu sehen sein. Gesendet wird nur Steams kleine Vorschau, etwa 200 Pixel breit, über die verschlüsselte Leitung, und erst, wenn du in der App ein Spiel öffnest. Das Handy speichert sie nicht.

## Der Steam-Check merkt, wenn Steam etwas umbaut (3.3.7)

- **Auch auf Android und iPhone:** Die Seite „Steam-Check“ in der Bibliothek zeigt jede Zeile, und was Aufmerksamkeit braucht, steht zuerst. Handys, die den PC steuern dürfen, können eine Prüfung starten. Am PC wählst du, welche Handys das sehen.
- Die Seite zeigt nur, welche Antworten wie erwartet sind, nie, was darin steht.

## Dein Steam-Level und der billigste Weg nach oben (3.3.5)

- **Auch auf Android und iPhone:** Die Seite „Steam-Level“ in der Bibliothek zeigt Level, Ziel und Liste. Handys, die den PC steuern dürfen, können ihn neu bei Steam nachsehen und billigere Sets suchen lassen. Am PC wählst du, welche Handys das sehen.
- An diese Handys gehen dein Level, deine XP und die Abzeichen des billigsten Weges. Ein Handy, das steuern darf, kann den PC auch neu bei Steam nachsehen lassen.

## Spielstände sichern sich von selbst (3.3.4)

- **Auch auf Android und iPhone:** Die Seite „Spielstände“ in der Bibliothek zeigt, welche Spiele Sicherungen haben, von wann und wie groß. Handys, die den PC steuern dürfen, können dort eine Sicherung starten. Auf das Handy kommt nie eine Datei, und zurückgespielt wird nur am PC.
- An diese Handys gehen nur die Namen der Spiele sowie Datum und Größe der Sicherungen, nie eine Datei. Ein Handy, das steuern darf, kann auch eine Sicherung starten.

## Wunschpreise für deine Wunschliste (3.3.3)

- **Auch auf Android und iPhone:** Die Seite „Wunschliste und Angebots-Alarm“ in der Bibliothek zeigt Preise, Tiefstpreise und das Ende der Angebote, mit Suche und Filtern. Handys, die den PC steuern dürfen, können dort Wunschpreise setzen. Am PC wählst du, welche Handys die Liste sehen, und das Handy speichert nichts.
- Die Liste, ihre Preise und deine Wünsche gehen dann von diesem PC an diese Handys, nur über die verschlüsselte Leitung. Einen Wunsch ändern darf nur ein Handy, das steuern darf.

## Fehlende Karten kaufen (3.2.7)

- **Auch auf Android und iPhone:** „Fehlende Karten kaufen“ in der Statistik und auf der Seite der Sammelkarten. Gerechnet wird am PC, das Handy öffnet Steams Seite in seinem Browser. Dort musst du angemeldet sein.
- Prüfe bei Steam die Preise und drücke dort den Knopf. Steam legt Kaufaufträge an und braucht genug Guthaben im Steam-Konto. Gekaufte Karten kannst du eine Woche lang nicht verkaufen oder tauschen. Noch offene Kaufaufträge sind hier nicht mitgezählt.
- **Alle, nicht nur die ersten zehn:** Der PC liest jetzt nach und nach die Preise aller passenden Sets ein, egal ob das Handy offen ist. Er fragt langsam genug für Steam, deshalb dauert eine lange Liste ein paar Stunden. Nach einem Neustart macht er dort weiter, wo er aufgehört hat. (3.9.8)
- **Ein alter Preis bleibt sichtbar, mit Datum:** Bisher verschwand er nach sechs Stunden und hieß wieder „Preis unbekannt“. Der Korb wird weiterhin nie nach alten Preisen gefüllt, vorher fragt der PC noch einmal bei Steam nach. (3.9.8)
- **Du siehst, wie weit es ist:** PC und Handy zeigen zum Beispiel „120 von 507“ und sagen, warum ein Preis noch fehlt. (3.9.8)
- **Erst fertig machen, was angefangen ist:** Die Liste zeigt jetzt nur noch, was dem nächsten Abzeichen jedes Sets fehlt. Aus 22 Karten je Set wird so eine Handvoll. Die Rechnung bis zum gewählten Abzeichen-Level ist einen Tipp entfernt. (4.0.1)
- **Sortieren, wie du willst:** wenigste fehlende Karten, günstigste, am meisten gespielt oder nach Name, jetzt auch am Handy. (4.0.1)
- **Was es bringt:** Die Seite sagt, wie viele Abzeichen und ungefähr wie viel Geld das nächste Steam-Level braucht und wie viele XP alle offenen Sets zusammen geben. Vollständige Sets und Karten, die noch gratis kommen, stehen extra da. (4.0.1)

## Für Freunde unsichtbar (3.2.9)

- **Auch auf Android und iPhone:** Die Seiten für Spielzeit und Achievements zeigen, ob du verborgen bist, und „Jetzt zeigen“ oder „Wieder verbergen“ ändert es für diesen Lauf. Alle Einstellungen gibt es auch am Handy.
- Während Spiele idlen, zeigt Steam dich deinen Freunden als offline an. Danach kommt dein alter Status zurück. An deinem Profil ändert das nichts: Stunden und zuletzt gespielte Spiele bleiben dort sichtbar, so wie deine Privatsphäre-Einstellungen es erlauben.

## Bezahlte Preise (3.3.0)

- **Auch auf Android und iPhone:** Die Seite „Bezahlte Preise“ in der Bibliothek zeigt Summen, Käufe und Fristen, mit Suche und Filtern. Nur Admin-Handys sehen sie, solange du am PC nichts anderes wählst, und das Handy speichert nichts.
- Was du gekauft hast und was es gekostet hat, geht dann von diesem PC an diese Handys, nur über die verschlüsselte Leitung. Zahlungsdaten werden weder gelesen noch gesendet.

## Das ganze Inventar im eigenen Tempo verkaufen (3.2.5)

- **Android und iPhone:** Während der PC verkauft, zeigt die Startseite dasselbe mit Pause, Stopp und Tempo. Das Handy startet nie einen Verkauf und bestätigt auch keinen.
- **Damit Steam Guard hinterherkommt:** Auf Wunsch gibt es nach einer Anzahl Teile eine längere Pause, das Programm wartet, solange zu viele Angebote unbestätigt sind, und du wählst die Reihenfolge (wie in der Liste, Teuerstes oder Billigstes zuerst, Spiel für Spiel). Bestätigen tust weiter du, in der Steam-App.

## Einzelne Spiele in allen Listen ausblenden (3.2.2)

- **Android und iPhone:** Tipp ein Spiel an, dann „Spiel ausblenden“. Die Seite *Listen* zeigt, wie viele ausgeblendet sind, und holt eins oder alle zurück.
- **Es läuft weiter:** Ein ausgeblendetes Spiel wird weiter geidlet und zählt weiter in den Summen. Das ist der Unterschied zur Ausschlussliste: Die hält ein Spiel an, zeigt es aber weiter.

## Android-App: ohne PC ausprobieren (2.9.0)

- **Demo:** *Demo ausprobieren* auf der leeren Startseite (oder ganz unten in den App-Einstellungen) öffnet einen erfundenen PC mit erfundenen Spielen. Jede Seite lässt sich öffnen und bedienen, gesendet wird nichts. Die iPhone-App kann das schon länger.
- **Was die App tut, an einem Ort:** Ganz unten in den App-Einstellungen steht jetzt, wofür die App da ist, was Steams Regeln dazu sagen, dazu die Datenschutzerklärung und der Quellcode.
- **Bereit für Google Play:** Jedes Release enthält jetzt auch die Datei für den Store (`Google-Play.aab`). Die App darin hat keine eigene Update-Funktion, weil das dort Google Play übernimmt. Die App von GitHub aktualisiert sich weiter selbst.
- **In der Demo siehst du nur die Demo:** Solange sie offen ist, drehen sich Benachrichtigungen, die dauerhafte Meldung, die Kachel und die Widgets nur um den erfundenen PC. Dein echter PC idlet weiter, das Handy meldet nur nichts von ihm. Verlässt du die Demo, ist er von selbst wieder da, und die Zeit in der Demo zählt nicht als Ausfall. Lässt du die Demo offen und legst das Handy weg, meldet sich dein PC nach etwa einer Stunde wieder. (2.9.9)
- **Android: „Fortschritt live“ geht sofort aus:** Der Fortschritt in der Statusleiste blieb nach dem Ausschalten bis zu vier Minuten stehen, weil das Handy noch auf eine Antwort des PCs wartete. Jetzt verschwindet er gleich und bleibt weg, auch wenn du die Benachrichtigungen aus- und wieder einschaltest. Die kleine stumme Meldung gehört zu „Sofort melden“; Android verlangt sie, solange die Leitung offen ist. (2.9.9)

## Handys verwalten: jedes Handy mit eigenem Schlüssel und eigenen Rechten (2.5.7)

- **Jedes Handy für sich:** *Einstellungen → Handy-Fernbedienung* listet alle gekoppelten Handys mit Name, Gerät, wann sie zuletzt da waren und auf welchem Weg. Jedes lässt sich einzeln umbenennen und abmelden, die anderen bleiben gekoppelt.
- **Rechte:** Nur lesen, Steuern oder Admin, für jedes Handy. Nur ein Admin-Handy darf die anderen verwalten. Der PC prüft die Rechte bei jeder einzelnen Anfrage; die App blendet nur aus, was nicht erlaubt ist.
- **Abgemeldet heißt draußen, auch unterwegs:** Jedes Handy hat jetzt einen eigenen Schlüssel zum PC und zum Cloudflare-Postfach. Bisher hat ein neuer Code das Postfach für alte Handys nicht geschlossen. Ein älteres Postfach lässt der PC einmal neu einrichten, die Handys merken davon nichts.
- **Kein neues Koppeln:** Bereits gekoppelte Handys laufen weiter und holen sich ihren Schlüssel mit der neuen App von selbst. Ein abgemeldetes Handy sagt es freundlich und bietet neues Koppeln an.
- **Auch ohne Fenster:** `steam-idle phones` kann dasselbe auf der Kommandozeile, ein Admin-Handy in der Handy-App.

## Die Einstellungen des Programms auf dem Handy (2.9.8)

- **Fast jeder Schalter, jede Zahl und jede Auswahl des PC-Programms ist jetzt auf dem Handy:** unter *Einstellungen → Einstellungen des Programms*, mit denselben Seiten wie im Fenster. Was du änderst, gilt am PC sofort, zu Hause und unterwegs.
- **Suchen statt scrollen:** Eine Suche geht durch alle Seiten. Jede Einstellung sagt, was sie tut und was empfohlen ist, und ein Tipp holt die Empfehlung zurück.
- **Du bestimmst, wer darf:** Handys mit „Nur lesen“ schauen nur zu. *Handys mit „Steuern“ dürfen die Einstellungen des Programms ändern* lässt sich ausschalten. Seiten zu Zugriff, Anmeldungen und anderen Diensten brauchen immer ein Admin-Handy.
- **Noch nur am PC:** Tabellen, Anmeldungen, Knöpfe, das Design und ein paar Dinge, mit denen du dich aussperren könntest. Passwörter und Schlüssel reisen nie mit, das Handy sieht nur, ob einer hinterlegt ist. Der Rest folgt nach und nach.

## Name dieses Geräts (2.7.3)

- **Schluss mit dem namenlosen „iPhone“:** Der PC zeigt jetzt von selbst das genaue Modell, zum Beispiel „iPhone 17 Pro“. Schon gekoppelte Handys melden es, sobald sie den PC das nächste Mal erreichen, niemand muss neu koppeln.
- **Der Name aus den iPhone-Einstellungen:** Apple verrät ihn Apps nicht. Die App Kurzbefehle darf ihn lesen und weitergeben: *Einstellungen → Name dieses Geräts* in der Handy-App zeigt die vier Schritte. Mit einer Automation bleibt er von selbst aktuell.
- **Oder ein eigener Name:** An derselben Stelle lässt sich einer eintippen oder immer das Modell anzeigen. Ein Name, der am PC vergeben wurde, geht vor.

### Android-Handys zeigen ihr Modell (2.8.7)

- **„Galaxy S24 Ultra“ statt „SM-S928B“:** Ein Android-Handy steht in der Handy-Liste jetzt von selbst unter dem Modellnamen, unter dem es verkauft wird. Die App bringt dafür über 12.000 Handys und Tablets aus Googles öffentlicher Geräteliste mit, online nachgeschlagen wird nichts.
- **Du entscheidest:** *App-Einstellungen → Name dieses Geräts* bietet das Modell (empfohlen), den Namen aus den Android-Einstellungen oder einen eigenen. Ein Name, der am PC vergeben wurde, geht vor.
- **Auf Wunsch mit Hersteller:** Ein neuer Schalter macht aus „Pixel 8“ ein „Google Pixel 8“ und aus „iPhone 17 Pro“ ein „Apple iPhone 17 Pro“. Es gibt ihn auf Android und auf dem iPhone, anfangs ist er aus.
- **Kein neues Koppeln:** Schon gekoppelte Handys melden es, sobald sie den PC das nächste Mal erreichen. Ab jetzt melden sie auch einen neuen Namen oder eine neue Android-Version.
- **iPhone: Hersteller-Schalter ohne Versteckspiel:** „Hersteller vor dem Modell anzeigen“ steht jetzt direkt in den *App-Einstellungen*, nicht nur hinter „Name dieses Geräts“. Hat dein Handy einen eigenen Namen, sagt der Schalter dazu, dass er gerade nichts ändert. Android sagt das jetzt auch. (2.9.3)

## Messenger zwischen PC und Handys, Ende-zu-Ende verschlüsselt (2.5.8)

- **Schreibt euch:** Die neue Seite *Messenger* schickt Nachrichten vom PC zum Handy und zurück. Bei mehreren Handys gibt es Einzelchats und Gruppen, auch von Handy zu Handy. Zuhause übers WLAN, unterwegs über dein eigenes Cloudflare-Postfach.
- **Ende-zu-Ende verschlüsselt:** Das Gerät des Absenders versiegelt jede Nachricht, und nur die Empfänger bekommen sie auf. Mitlesen kann weder Cloudflare noch, zwischen zwei Handys, der PC in der Mitte. Alte Schlüssel werden regelmäßig weggeworfen, und ein abgemeldetes Handy bekommt keine neuen Nachrichten.
- **Streng geheim:** Nachrichten verdecken, bis jemand darauf tippt, sie nach dem Lesen zerstören lassen, eine 60-stellige Sicherheitsnummer vergleichen oder alles mit einem Knopf vernichten.
- **Du entscheidest:** Was eine Meldung verrät, ob andere sehen, dass du etwas gelesen hast, wie lange Nachrichten bleiben und wie oft die Schlüssel wechseln. „Was geschützt ist“ sagt in der App, was sicher ist und was nicht.

**Was geschützt ist**

- Jede Nachricht wird auf dem Gerät des Absenders versiegelt und geht nur beim Empfänger wieder auf (HPKE mit X25519 und AES-256, unterschrieben mit Ed25519). Mitlesen kann weder Cloudflare noch, zwischen zwei Handys, der PC in der Mitte.
- Der PC sieht, wer wem wann schreibt und ungefähr wie viel. Cloudflare sieht nur, dass etwas vorbeikommt.
- Die Briefschlüssel werden regelmäßig ersetzt und weggeworfen. Was heute jemand mitschneidet, geht nach ein paar Wochen nicht mehr auf, auch nicht mit einem gestohlenen Gerät.
- Nicht geschützt: ein entsperrtes oder verseuchtes Gerät, Screenshots, Leute, die dir über die Schulter schauen. Bis du die Sicherheitsnummer vergleichst, gilt der erste Schlüssel auf Vertrauen. Künftige Quantencomputer könnten mitgeschnittene Briefe öffnen.
- Bei gleichen Einstellungen auf allen Geräten sagen sich die beteiligten Geräte ihre Einstellungen, versiegelt wie jede Nachricht. Ohne ein Ja auf dem Gerät selbst macht keines mit. Wer mitmacht, kann aber auch für die anderen etwas ändern, zum Beispiel, wann alte Nachrichten gelöscht werden.
- Kein externer Fachmann hat diesen Messenger geprüft. Für echte Atomcodes bitte weiter das rote Telefon benutzen.

**Messenger: gleiche Einstellungen auf allen Geräten (2.9.5)**

- **Ein Schalter, und alle Geräte sind sich einig:** Schalte in den Messenger-Einstellungen „Gleiche Einstellungen auf allen Geräten“ ein. Änderst du auf einem Gerät etwas, zum Beispiel wie lange Nachrichten bleiben, ändert es sich auch am PC und auf jedem Handy, das mitmacht, bei Einzelchats genauso wie bei Gruppen.
- **Einmal gefragt, dann nie wieder:** Jedes andere Gerät zeigt die Frage einmal, und vor deinem Ja ändert sich dort nichts. Danach läuft es von selbst, auch unterwegs. Ein Gerät, das aus war, holt alles nach, sobald es wieder online ist.
- **Auch Gruppen:** Du kannst eine Gruppe von jedem beteiligten Gerät aus umbenennen und ändern, wer darin ist, nicht nur von dem, das sie angelegt hat.
- **Du entscheidest, was geteilt wird:** Unter „Was dieses Gerät mit den anderen teilt“ kann jedes Gerät einzelne Einstellungen für sich behalten oder jederzeit wieder aussteigen. Die Einstellungen reisen versiegelt wie jede Nachricht. Alle Geräte brauchen diese Version.

**Gleiche Einstellungen auf allen Geräten, nicht nur im Messenger (2.9.7)**

- **Einmal ändern, überall gilt es:** „Gleiche Einstellungen auf allen Geräten“ hat jetzt eine eigene Seite in den Einstellungen am PC und auf den Handys. Neben dem Messenger gehören dazu, worüber du benachrichtigt wirst, das Protokoll, der Ping, der Änderungsverlauf, Updates, der Weg zum PC und mehr. Der PC macht bei den Einstellungen mit, die er mit den Handys gemeinsam hat.
- **Was bei jedem Gerät bleibt:** Design, Farben, Schriftgrößen, Anmeldungen, Schlüssel und Ordner werden nie geteilt. Unter „Aus den übrigen Einstellungen geteilt“ kann jedes Gerät außerdem ganze Themen auslassen.
- **Schon eingeschaltet?** Dann fragt jedes Gerät noch einmal, ob auch die übrigen Einstellungen mitmachen dürfen. Bis zu deinem Ja wird nur der Messenger geteilt. Alle Geräte brauchen diese Version.

## iPhone-App mit Liquid Glass (1.4.2)

- Seit 1.4.2 ist die iPhone-App nativ (SwiftUI). Auf **iOS 26** erscheint sie in Apples *Liquid Glass*, auf iOS 17–18 in Milchglas. `…-iOS-unsigned.ipa` wie gewohnt mit Sideloadly installieren – die gekoppelten PCs bleiben.
- **Einstellungen → Design** wählt die Darstellung (automatisch, Liquid Glass, Milchglas, feste Karten), klares oder normales Glas, Akzentfarbe, Hintergrund (Polarlicht, Verlauf, Spielbild, einfarbig), dunkel/hell und Vibration. **Erweitert** klappt Eckenradius, Abstand, Verschmelzen, Tab-Leiste und Statusleiste (iOS 26), Spielbilder, Ring oder Balken, Aktualisierung, Protokollgröße und *vor dem Stoppen fragen* auf. Empfohlene Werte sind markiert.
- Das App-Symbol folgt dem Home-Bildschirm: hell, dunkel, getönt und auf iOS 26 klares oder getöntes Glas. iPhones unter iOS 17 können den klassischen Flutter-Build nutzen (`…-iOS-Flutter-classic.ipa` im All-Files-ZIP von v2.4.9, der letzte).

## iPhone-App mit allen Details und neuem Design (2.0.5)

- **Jede Karte lässt sich öffnen:** Spielzeit, Erfolge, Gratis-Pakete, Bibliothek, Gesamtstunden, Stolperdraht und Steam-Events haben jetzt je eine eigene Seite. Jedes Spiel auch, mit Preis, Durchspielzeit, ProtonDB und seinen Erfolgen. Geheime bleiben verdeckt, bis du sie antippst. Die Android-App hat dieselben Seiten.
- **Neues Aussehen für iOS 27:** Die Cover füllen sich von unten mit Farbe, bis das Ziel erreicht ist, große Zahlen zeigen auf einen Blick, was läuft, Karten und Knöpfe sind aus Liquid Glass. Ältere iPhones ab iOS 17 bekommen Milchglas.
- **Auch außerhalb der App:** Live-Aktivität auf dem Sperrbildschirm und in der Dynamic Island, Widgets, Schalter im Kontrollzentrum, Siri und Kurzbefehle sowie Vibration. Alles lässt sich in den Einstellungen abschalten oder anpassen.
- **Ehrlich gesagt:** Mit Sideloadly installiert zeigen die Widgets voraussichtlich nur einen Hinweis statt Zahlen, weil der unsignierten Datei Apples Freigabe für einen gemeinsamen Ordner fehlt. Die Extras liefen bisher nur in Apples Simulator, nicht auf einem echten iPhone.

## iPhone-App: Name, Demo und AltStore (2.0.6)

- **Neuer Name auf dem iPhone:** Die App heißt jetzt *Idle Remote*. Sie ist kein offizielles Produkt von Valve. PC-Programm und Android-App behalten ihre Namen, deine gekoppelten PCs bleiben.
- **Ausprobieren ohne PC:** *Demo ausprobieren* auf dem Startbildschirm oder unter *Über* öffnet alle Seiten mit einem ausgedachten PC und erfundenen Spielen. Ein Banner sagt das dazu, nichts geht an Steam, und eine Sekunde zählt als eine Minute.
- **TestFlight und AltStore PAL sind vorbereitet, aber noch nicht offen.** Dafür braucht es ein bezahltes Apple-Konto und Apples Prüfung jeder Version. Bis dahin wie bisher mit Sideloadly installieren. AltStore PAL gibt es nur in der EU, in Japan und Brasilien.

## Benachrichtigungen – direkt aus der Handy-App (2.3.7)

- **Android: sofort und ohne zweite App:** Die Handy-App hält ihre eigene Leitung zum PC, zu Hause direkt und unterwegs über dein eigenes Postfach. Android zeigt dafür eine kleine stumme Meldung, die du ausblenden kannst. Du wählst, was gemeldet wird.
- **iPhone: vorbereitet, noch nicht fertig:** Echter Push braucht ein bezahltes Apple-Entwicklerkonto und einen Schlüssel in deinem eigenen Cloudflare-Postfach. Bis dahin entscheidet iOS, wann die App nachsehen darf, eine Meldung kann also später kommen.
- **Testknopf:** Am PC und in der Handy-App. Die App ntfy bleibt als anderer Weg, wird aber nicht mehr gebraucht.
- **Wenn du das Postfach benutzt:** Richte es am PC einmal neu ein, dann kommen Meldungen auch unterwegs sofort. Die Handys bleiben gekoppelt.

**Die Handy-App meldet neue Versionen (4.0.2)**

- **Dein Handy meldet sich, wenn eine neue Version da ist:** Die Meldung nennt die Version und sagt in einer Zeile, was neu ist, in der Sprache der App. Ein Tipp öffnet die Neuerungen.
- **Keine neue Flut:** Die erste Version kommt sofort, alles, was in den nächsten sechs Stunden folgt, kommt zusammen in einer Meldung. Einmal am Tag oder jede einzeln geht auch, oder gar nicht.
- **Android und iPhone:** Beide Apps können es. Ohne Apples Push entscheidet iOS, wann ein iPhone nachsehen darf, dort kann die Meldung also Stunden später kommen. Die App sagt das gleich neben dem Schalter.
- **Dein PC findet die Version:** Die Desktop-App gibt sie weiter, sobald die Dateien fertig sind, auch wenn sie sich gerade selbst aktualisiert hat. Dafür muss dort die Suche nach Updates an sein.

**Benachrichtigungen: eine Meldung statt 29, und aufgeräumte Einstellungen (2.9.6)**

- **Eine Meldung statt 29:** Neue Gratis-Pakete und fertige Spiele werden gesammelt und kommen zusammen, zum Beispiel „29 neue Gratis-Pakete sind da 💸“, darunter die ersten Namen. Pakete, die das Programm von selbst holt, sobald sie auftauchen, werden jetzt auch mitgezählt.
- **Erst was, dann wann:** Die Benachrichtigungs-Seite der Handy-App fragt jetzt der Reihe nach, worüber du etwas hören willst und wann: sobald Ruhe ist, in festem Abstand, einmal am Tag oder sofort. Das „Wann“ gilt für alle Handys an diesem PC und lässt sich am Handy und am PC ändern.
- **Für Freunde von Spam:** Jedes Paket als eigene Meldung gibt es weiterhin, als „Sofort, jedes einzeln (viele Meldungen)“. Es ist nur nicht mehr der Standard.
- **ntfy ist nach hinten gerückt:** Die Zusatz-App ist eingeklappt und besser erklärt. Auf Android braucht sie niemand, die Handy-App meldet sich selbst. Sie hilft nur auf dem iPhone, wenn Meldungen sofort kommen müssen.

## Push aufs Handy (1.8.8)

Kommt auch an, wenn die Handy-App geschlossen ist oder du unterwegs bist. Die kostenlose App ntfy zeigt die Meldungen an. Sie laufen über deren Server, der sie lesen kann und die Internetadresse dieses PCs sieht.

1. Die kostenlose App ntfy auf dem Handy installieren (App Store oder Google Play).
2. Dort auf + tippen und den Kanalnamen von unten eingeben.
3. Einen Test schicken.

- **So geht es:** Apple erlaubt für Apps, die mit Sideloadly installiert wurden, keinen Push. Deshalb empfängt die kostenlose App *ntfy* (iPhone und Android) die Meldungen. Einschalten, den privaten Kanal einmal in ntfy eintragen, Test schicken.
- **Alarm, wenn der PC verstummt:** Hängt sich der PC auf oder verliert er Strom oder Internet, klingelt das Handy nach 30 Minuten (einstellbar). Der Alarm liegt auf dem Server bereit, und der PC schiebt ihn immer wieder nach hinten, solange er lebt.
- **Auch vom Handy aus:** Die Handy-Apps haben einen neuen Abschnitt, der Push einschaltet, den Kanal zeigt und kopiert und einen Test schickt.
- **Du entscheidest:** Standardmäßig aus, weil die Meldungen über den ntfy-Server laufen. Einstellbar sind unter anderem, was gemeldet wird, Ruhezeiten, Sammeln, Wichtigkeit, ein Tageslimit und ein eigener Server, auch im Server-Modus ohne Fenster.
- ntfy.sh erlaubt je Internetadresse und Tag nur eine begrenzte Zahl an Meldungen. Hinter einem VPN teilst du sie dir mit Fremden. Mit einem kostenlosen ntfy-Konto und dessen Token hast du dein eigenes Kontingent.

## Guten-Morgen-Bericht (1.9.6)

Jeden Morgen eine kurze Meldung: wie viele Stunden seit dem letzten Bericht dazukamen, neue Gratis-Spiele, Achievements und Fehler. Was über einen fremden Push-Server aufs Handy geht, enthält nur Zahlen, außer du erlaubst dort Spielnamen.

- **Jeden Morgen aufs Handy:** wie viele Stunden seit dem letzten Bericht dazukamen und bei welchen Spielen, neue Gratis-Spiele, Achievements, Fehler und was gerade läuft. Der Bericht kommt in der Handy-App an und zusätzlich über ntfy, wenn Push-Nachrichten eingeschaltet sind.
- **Nichts zählt doppelt:** Das Programm merkt sich ein Foto deiner Bibliothek und vergleicht am nächsten Morgen. Stopps, Pausen und Updates dazwischen ändern nichts.
- **Wenig verlässt dein Zuhause:** Was über den ntfy-Server läuft, enthält nur Zahlen. Spielnamen gehen nur dorthin, wenn du das selbst einschaltest.
- **Du bestimmst:** Uhrzeit und Tage, was drinsteht, wie viele Namen, wie spät er noch kommen darf, wenn der PC aus war, und keine Meldung, wenn nichts passiert ist. Ein Knopf zeigt den Bericht jederzeit.

## Steam-Anmeldung übers Handy (2.0.3)

Braucht Free Packages eine neue Anmeldung, startet ein Tipp in der Handy-App sie. Der PC zeigt einen QR-Code, du scannst ihn mit der offiziellen Steam-App und bestätigst dort. Kein Passwort läuft durch dieses Programm. Braucht die verschlüsselte Handy-Fernbedienung.

- **Am Handy starten, am PC scannen:** Ist die Steam-Anmeldung abgelaufen, zeigt die Handy-App, welcher PC fragt. Ein Tipp, und dieser PC zeigt einen QR-Code. Du scannst und bestätigst ihn in der offiziellen Steam-App, und Free Packages macht da weiter, wo es stehen geblieben ist.
- **Dein Passwort bleibt bei Steam:** Es läuft nie durch dieses Programm. Der Link geht nur über die verschlüsselte Verbindung ans Handy, nie über ntfy und nie ins Protokoll. Bestätige nur, wenn du gerade selbst getippt hast.
- **Erneuert sich selbst:** Der PC merkt sich die bestätigte Anmeldung verschlüsselt mit AES-256 und erneuert sie ohne Browser. Das lässt sich abschalten. Einstellbar sind auch die Meldung ans Handy, die Wartezeit und der Name, den Steam anzeigt.
- **Ehrlich gesagt:** Den Link bei Steam zu holen wurde echt getestet. Alles nach der Bestätigung lief bisher nur gegen ein nachgebautes Steam.

## Steam Deck (1.9.2)

Ein Plugin für [Decky Loader](https://decky.xyz/) zeigt den Idle-Status im Spielmodus. Das Deck schaut nur zu und gibt Befehle; geidlet wird weiter auf dem PC.

1. **Decky holen:** Installiere Decky Loader im Desktop-Modus, falls du es noch nicht hast.
2. **Plugin laden:** Lade, noch im Desktop-Modus, `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` aus dem Release. Nicht entpacken.
3. **Installieren:** Zurück im Spielmodus die Taste **…** drücken → Decky (Stecker) → Zahnrad. Unter *Allgemein* die *Entwickleroptionen* einschalten, dann *Entwickler → Installiere Erweiterung via ZIP Datei → Durchsuchen*.
4. **Koppeln:** Schalte am PC die Handy-Fernbedienung ein. Wähle im Plugin *Heimnetz durchsuchen* oder tippe die Adresse ein, vergleiche den Fingerabdruck mit dem am PC und tippe den 8-stelligen Code ein.

- **Zeigt:** Spielzeit, Achievements und Gratis-Pakete mit Fortschritt und Restzeit, die laufenden Spiele und warum etwas pausiert. Ein Punkt am Symbol sagt es auf einen Blick: grün = läuft, gelb = wartet, grau = aus, rot = PC nicht erreichbar.
- **Meldungen:** Ziel erreicht, alles fertig, Pakete hinzugefügt, gestoppt; mehr unter *Einstellungen*, weitere Optionen unter *Erweitert*.
- **Sicherheit:** dieselbe Verschlüsselung, Zertifikatsprüfung und dieselben Einmal-Codes wie bei der Handy-App. Die Kopplung liegt auf dem Deck in einer Datei, die nur der Benutzer des Decks lesen kann; die Datei selbst ist nicht verschlüsselt. *Neuer Code* oder ein neues Passwort am PC sperrt ein verlorenes Deck aus.
- **Updates:** Decky aktualisiert Plugins aus einer ZIP-Datei nicht von selbst. Installiere die neue ZIP genauso; die Kopplung bleibt.
- **Ehrlich gesagt:** Bisher ohne echtes Steam Deck getestet. Bedienung mit dem Controller, Bildschirmtastatur und Standby sind die wahrscheinlichsten Stellen für Überraschungen.

## Unterwegs

### Handy-Fernbedienung unterwegs (ohne VPN) (2.1.6)

Erreiche diesen PC von überall. Handy und PC treffen sich an einem Postfach in deinem eigenen, kostenlosen Cloudflare-Konto. Cloudflare trägt nur versiegelte Briefe: Sie sind verschlüsselt, und den Schlüssel haben nur dieser PC und deine gekoppelten Handys.

1. Lege bei Cloudflare ein kostenloses Konto an (oder nimm dein vorhandenes).
2. Öffne die Token-Seite. Dort ist schon alles ausgefüllt: „Continue to summary“, dann „Create Token“, und kopieren.
3. Hier einfügen und einrichten. Das Programm benutzt den Token einmal und speichert ihn nicht.
4. Kopple dann dein Handy mit dem QR-Code. Einmal genügt, für zu Hause und unterwegs.

- **Deinen PC von überall erreichen:** Handy und PC treffen sich an einem kleinen Postfach in deinem eigenen kostenlosen Cloudflare-Konto. Einmal mit wenigen Klicks einrichten, in den Einstellungen in der Gruppe Handy-Fernbedienung. Die Handy-Apps lernen den Weg von selbst, sobald du sie das nächste Mal zu Hause öffnest, ohne neuen QR-Code. Zu Hause reden sie weiter direkt mit dem PC.
- **Niemand liest mit:** Jede Nachricht wird mit AES-256 versiegelt, bevor sie PC oder Handy verlässt. Cloudflare trägt nur verschlossene Umschläge. In deinem Router wird kein Port geöffnet, und du entscheidest, ob das Handy unterwegs steuern, sich bei Steam anmelden und das Protokoll sehen darf oder nur zuschaut.
- **Mit echtem iPhone getestet:** Der Weg über Cloudflare klappt im Mobilfunknetz, sogar wenn PC und Handy jeweils in ihrem eigenen VPN stecken (Proton VPN). Ein VPN darf also auf beiden Geräten anbleiben.
- **Eine Karte statt zwei:** WLAN zu Hause und Cloudflare unterwegs stehen jetzt zusammen, mit einfacheren Erklärungen. Ist das Postfach eingerichtet, verschwinden die Schritte zum Einrichten.
- **Die Adresse bleibt:** Das Programm merkt sich die Adresse im QR-Code. Eine andere gilt erst, wenn du sie bestätigst. Bereits gekoppelte Handys sind davon nicht betroffen.
- **Worüber läuft es gerade?** Die Karte zeigt, ob dein Handy gerade über WLAN, Tailscale oder Cloudflare verbunden ist oder wann es zuletzt da war. In allen drei PC-Fenstern.
- Das lässt du normalerweise so. Eine andere Adresse brauchst du nur für Tailscale oder ein zweites Netz, und vor dem Wechsel fragt das Programm nach. Cloudflare steht nicht in der Liste, weil das Handy diesen Weg von selbst findet. (2.2.3)

### Handy von überall koppeln (2.7.2)

- **Kein Heimnetz nötig:** *Einstellungen → Handy-Fernbedienung → Zu Hause und unterwegs* zeigt einen QR-Code. Scanne ihn mit der Handy-App, über mobile Daten, in einem anderen WLAN oder mit eingeschaltetem VPN. Bisher musste ein Handy einmal im selben WLAN sein.
- **Eine Einladung, kein Generalschlüssel:** Der QR-Code lässt ein Handy herein, 10 Minuten lang, und kann sonst nichts. Beide Zahlen lassen sich einstellen. Der gemeinsame Kopplungscode steht nicht darin. Das Handy bekommt sofort einen eigenen Schlüssel, du kannst ihm also Rechte geben und es abmelden wie jedes andere.
- **Das VPN wird beim Namen genannt:** Antwortet der PC nicht und ist ein VPN an, sagt die Handy-App das jetzt und erklärt, was hilft, statt nur „nicht erreichbar“.
- **Was es braucht:** das Postfach in deinem eigenen Cloudflare-Konto. Ist deines zu alt und muss einmal neu eingerichtet werden, sagt es dir der PC.

### Ein Handy kann ein weiteres Handy koppeln (2.8.8)

- **Am PC muss niemand sitzen:** Ein Handy mit Admin-Rechten zeigt unter *Handys verwalten → Weiteres Handy koppeln* einen QR-Code. Das andere Handy scannt ihn, oder du schickst ihn als Link. Das geht von überall, über dein eigenes Cloudflare-Postfach.
- **Du bestimmst, was das neue darf:** nur lesen oder steuern, wie lange der QR-Code gilt und wie viele Handys er hereinlässt. Zum Admin macht er nie jemanden; das geht danach in der Liste. Verliert das einladende Handy seine Admin-Rechte, ist sein QR-Code sofort ungültig.
- **Was es braucht:** diese Version auf dem PC und auf dem Admin-Handy, dazu das Postfach. Das neue Handy braucht Version 2.7.2 oder neuer.

### Handy-Liste: Wie alt ist das Android-Sicherheitsupdate? (2.9.4)

- **Das wahre Alter eines Android-Handys:** Ein Pixel sagt immer nur „Android 17“, auch nach großen Updates. Die Liste der gekoppelten Handys am PC zeigt jetzt auch das Datum des Sicherheitsupdates. Die Handy-App schickt es nur an deinen PC, und nach jedem Update neu.
- **Update-Schlafmützen fallen auf:** Ist das Update älter als 90 Tage, steht ein ⚠ davor. Die Zahl der Tage kannst du einstellen („Sicherheitsupdates markieren, die älter als so viele Tage sind“) oder das Datum ganz ausschalten („Bei Android-Handys das Datum des Sicherheitsupdates anzeigen“), beides unter *Handy-Fernbedienung → Erweitert*. Auch die App auf dem Handy braucht diese Version.

### Der andere Weg: Tailscale (VPN)

[Tailscale](https://tailscale.com/) auf PC und Handy installieren und die mit *Tailscale* markierte Adresse (100.x.x.x) nehmen. Keinen Port im Router öffnen.

**Proton VPN & Co. helfen hier nicht:** Sie führen das Handy ins Internet, nicht zu deinen eigenen Geräten, und Android erlaubt nur ein VPN gleichzeitig. Tailscale (privat kostenlos) verbindet deine eigenen Geräte direkt und verschlüsselt.

Entwickler: Die API ist in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md) beschrieben.

## Kleine Feier, wenn deine Gesamtspielzeit ein Ziel erreicht, am PC und am Handy (3.0.7)

- **20.000 Stunden gibt es nur einmal:** Erreicht deine Gesamtspielzeit ein Ziel, sagen PC und Handy-App Bescheid. Jedes Ziel wird genau einmal gefeiert, auch nach einem Neustart. Lag es bis zu 7 Tage vor diesem Update, wird die Feier nachgeholt.
- **Sie stört nicht:** ein kleiner Hinweis mit dem Knopf „Bild zeigen“, mehr nicht. Er wartet, solange du selbst spielst, und nachts bis zum Morgen.
- **Ein Bild zum Teilen:** deine Stunden, die Tage am Stück, das Datum und die Zahl der Spiele, breit, quadratisch oder hochkant. Am PC speicherst oder kopierst du es, am Handy teilst du es. Bis dahin bleibt es auf deinem Gerät. Alle geschafften Ziele stehen unter *Erreichte Ziele*.
