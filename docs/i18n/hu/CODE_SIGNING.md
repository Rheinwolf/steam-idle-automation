# Kódaláírási szabályzat

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · **Magyar** · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Ez egy fordítás. Az angol változat a mérvadó.

**Az ingyenes kódaláírást a [SignPath.io](https://about.signpath.io/) biztosítja, a tanúsítványt a [SignPath Foundation](https://signpath.org/).**

**Állapot:** a SignPath Foundationhöz benyújtott kérelem elbírálás alatt áll. Amíg el nem fogadják, a windowsos fájlok nincsenek aláírva.

## Mi kap aláírást

Csak olyan windowsos fájlok, amelyeket a GitHub Actions ennek a tárhelynek a saját forráskódjából épít: a hordozható Python `.exe` fájlok és a Setupok, valamint a közös Setup. Semmi sem kap aláírást, ami személyes számítógépen készült, és mások fájljait ez a projekt soha nem írja alá.

## Szerepek a csapatban

- **Fejlesztők és ellenőrök:** [Rheinwolf](https://github.com/Rheinwolf) (tulajdonos). Bárki más változtatását egyesítés előtt átnézzük.
- **Jóváhagyók:** [Rheinwolf](https://github.com/Rheinwolf). Minden aláírási kérelmet kézzel hagyunk jóvá.
- Mindenki, akinek hozzáférése van, többtényezős hitelesítést használ a GitHubon és a SignPathon.

## Adatvédelem

Ez a program semmilyen információt nem továbbít más hálózati rendszereknek, hacsak a felhasználó vagy a telepítést, illetve az üzemeltetést végző személy kifejezetten nem kéri. A Steammel (áruház, közösség, Web API) azért beszél, mert ez a dolga, az IsThereAnyDeallel (árak) és a GitHubbal (frissítéskeresés) pedig csak akkor, ha bekapcsolod. Nincs telemetria.

## Probléma jelentése

Találtál egy aláírt fájlt, amely olyat tesz, amit nem kellene? Kérjük, kövesd a [biztonsági szabályzatot](SECURITY.md).
