# Közreműködés

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · **Magyar** · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [Ελληνικά](../el/CONTRIBUTING.md) · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Ez egy fordítás. Az angol változat a mérvadó.

Köszönjük, hogy segíteni szeretnél! Minden hibajelentést, ötletet és fordítást szívesen fogadunk.

## Hiba jelentése vagy funkció kérése
1. Töltsd ki az űrlapot: [Hiba jelentése](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) vagy [Ötlet javaslata](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Nincs GitHub-fiókod? Írj ide: [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Írd meg, melyik programról van szó (Python vagy telefonos alkalmazás), a verziót és a rendszeredet.
3. Ha tudod, csatold a `steam_idle.log` fájlt innen: `Documents/Steam Idle Automation` – **előtte töröld belőle az API-kulcsokat, sütiket és jelszavakat.**

Biztonsági problémák soha ne kerüljenek sima üzenetbe vagy nyilvános bejegyzésbe: lásd: [SECURITY.md](SECURITY.md).

## Változtatás készítése
Ebben a tárhelyben pull requestet csak a karbantartó nyithat, mert minden pull request száma egy verziószám. A kódot a saját másolatodban ettől még módosíthatod és megmutathatod:
1. Forkold a tárhelyet, és hozz létre egy ágat ebből: `main`.
2. Futtasd a teszteket:
   - Python: `python -m unittest discover -s tests` (az új teszteket `unittest.TestCase` formában írd).
   - Telefonos alkalmazás: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Küldd el az ágad hivatkozását: [Beszélgetés indítása](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## A projekt szabályai
- **Nyelv:** a kód, a megjegyzések és a dokumentáció angol. A felhasználóknak szóló szövegek és dokumentumok 40 fordításban is megvannak (`docs/i18n/<lang>/`); kérjük, frissítsd őket, vagy írd bele a bejegyzésedbe, hogy ez még hátravan.
- **Verziószámok:** minden változás a `main` ágon egy verzió, a száma pedig a sorszáma: a 306. a 3.0.6, az 1648. a 16.4.8. A pull request ugyanezt a számot kapja, ezért a karbantartó csak akkor nyitja meg, amikor az következik.
- **Csak a saját fiókod:** nincsenek funkciók mások fiókjaihoz, többjátékos csaláshoz vagy a csalásellenes védelem megkerüléséhez.
- **A teljesítmények alapból kikapcsolva maradnak.**
- **Nincsenek titkok a tárhelyben:** soha ne commitolj kulcsokat, sütiket, jelszavakat vagy aláírófájlokat.

## Magatartási kódex
A részvétellel elfogadod a [magatartási kódexet](CODE_OF_CONDUCT.md).
