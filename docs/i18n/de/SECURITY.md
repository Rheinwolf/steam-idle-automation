# Sicherheitsrichtlinie

> 🌍 [English](../../../.github/SECURITY.md) · **Deutsch** · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung.

## Unterstützte Versionen
Nur das **neueste Release** bekommt Sicherheitsupdates. Bitte aktualisiere vor einer Meldung – das PC-Programm und die Handy-App suchen selbst nach Updates.

| Version | Unterstützt |
|---|---|
| Neuestes 3.x-Release | ✅ |
| Ältere Releases | ❌ |

## Sicherheitslücke melden
**Bitte öffne für Sicherheitsprobleme kein öffentliches Issue.**

1. Geh auf den [Reiter Security](https://github.com/Rheinwolf/steam-idle-automation/security) und klick **Report a vulnerability** (private Meldung, nur der Maintainer sieht sie).
2. Beschreib, was betroffen ist (Programm, Version, System), wie man es nachstellt und was ein Angreifer tun könnte.
3. Schick nie deinen echten API-Schlüssel, Steam-Cookies oder Passwörter mit.

## Wie es weitergeht
- Du bekommst innerhalb von **7 Tagen** eine erste Antwort.
- Bestätigte Probleme werden so schnell wie möglich in einem neuen Release behoben, schwere zuerst.
- Wenn du möchtest, wirst du im Changelog genannt.
- Bitte gib uns angemessen Zeit für die Behebung, bevor du öffentlich darüber sprichst.

## Besonders sensible Bereiche
- **Steam-Login-Cookies** für Free Packages (in der Windows-Anmeldeinformationsverwaltung gespeichert).
- **Steam-Web-API-Schlüssel** in `config.json`.
- **Handy-Fernbedienung:** lokaler Webserver, Kopplungscode, TLS-Zertifikat und Pinning.
- **Worker-Prozesse**, die `steam_api64.dll` / `steamclient64.dll` laden.
- **Update-Prüfung und Installer.**

## Nicht abgedeckt
- Probleme, für die jemand deinen PC oder dein Windows-Konto schon kontrollieren muss.
- Steams eigene Regeln oder Grenzen (z. B. das Limit für Gratis-Lizenzen).
- Fehler in Steam, Windows oder anderer Software, die wir nicht mitliefern.
