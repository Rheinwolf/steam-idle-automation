# Contribuții

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · **Română** · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Aceasta este o traducere. Versiunea în engleză este cea care contează.

Mulțumim că vrei să ajuți! Orice raport de eroare, idee și traducere este binevenită.

## Raportează o eroare sau cere o funcție
1. Completează formularul: [Raportează o eroare](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) sau [Propune o idee](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nu ai cont GitHub? Scrie la [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Spune-ne ce program (Python sau aplicația de telefon), versiunea și sistemul tău.
3. Dacă poți, atașează `steam_idle.log` din `Documents/Steam Idle Automation` – **scoate întâi cheile API, cookie-urile și parolele.**

Problemele de securitate nu se pun niciodată într-un mesaj obișnuit sau într-o postare publică: vezi [SECURITY.md](SECURITY.md).

## Fă o modificare
Pull request-urile din acest depozit sunt deschise doar pentru întreținător, pentru că fiecare număr de pull request este un număr de versiune. Poți totuși să schimbi codul în copia ta și să îl arăți:
1. Fă un fork al depozitului și creează o ramură din `main`.
2. Rulează testele:
   - Python: `python -m unittest discover -s tests` (scrie testele noi ca `unittest.TestCase`).
   - Aplicația de telefon: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Postează linkul către ramura ta: [Începe o discuție](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Regulile proiectului
- **Limbă:** cod, comentarii și documentație în engleză. Textele pentru utilizatori și documentația există și în 40 de traduceri (`docs/i18n/<lang>/`); actualizează-le te rog sau spune în postarea ta că mai este nevoie de asta.
- **Numere de versiune:** fiecare schimbare pe `main` este o versiune, iar numărul ei este poziția la numărat: a 306-a este 3.0.6, a 1648-a este 16.4.8. Pull request-ul are același număr, așa că întreținătorul îl deschide abia când îi vine rândul.
- **Doar propriul tău cont:** fără funcții pentru conturile altora, trișat în multiplayer sau ocolirea antitrișării.
- **Realizările rămân oprite implicit.**
- **Fără secrete în depozit:** nu pune niciodată în commit chei, cookie-uri, parole sau fișiere de semnare.

## Cod de conduită
Participând, ești de acord cu [Codul de conduită](CODE_OF_CONDUCT.md).
