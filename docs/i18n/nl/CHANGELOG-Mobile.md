# Wijzigingslogboek – Steam Idle Remote (telefoon-app, Android + iPhone)

> 🌍 [English](../../../CHANGELOG-Mobile.md) · Nederlands

De telefoon-app heeft hetzelfde versienummer als de pc-programma's en wordt voor elke release opnieuw gebouwd. Ontbreekt een versie hier, dan is er aan de app niets veranderd.

## [3.0.8] – 2026-12-19

### Nieuw – De telefoon-app voor Android en iPhone
- **Eén app voor beide telefoons:** geschreven in Flutter (`mobile/`), zodat Android en iPhone altijd dezelfde functies en dezelfde versie hebben. Hij hergebruikt code van het Flutter-desktopprogramma (regels voor de koppelcode, API-versie, zoekregels).
- **Koppelen:** scan de QR-code van *Instellingen → Telefoon-afstandsbediening* of typ de link / het adres en de code. Meerdere pc's kunnen; adres, poort en code staan in de kluis van de telefoon (Android Keystore / iPhone-sleutelhanger).
- **Alles wat de web-afstandsbediening kan:** overzicht met voortgang en resterende tijd, starten/stoppen voor Speeltijd, Prestaties (met bevestiging) en Gratis pakketten, bibliotheek herladen, de lijsten met filters en zoeken (dezelfde regels als de pc-tabellen: `>20`, `!demo`, `a | b`, `5..10`), losse games met een tik starten/stoppen, games tegelijk, het logboek. Knoppen verschijnen alleen voor wat de pc aanbiedt.
- **Meldingen:** vraagt elke pc ongeveer elke 15 minuten op de achtergrond op en meldt voltooide of gestopte runs, games die hun doel bereikt hebben en nieuwe gratis pakketten.
- **17 talen**, de donkere Steam-look van de pc-programma's.
- **Downloads in elke release:** `…-Android.apk` (ondertekend met de projectsleutel, updates installeren over de oude versie) en `…-iOS-unsigned.ipa` (installeren met Sideloadly en je Apple ID).
- **Tests:** 18 tests, 3 daarvan tegen de echte Python-afstandsbedieningsserver (`mobile/tool/fake_pc.py`); ze vonden en repareerden een ontbrekende `Content-Length` bij opdrachten.
