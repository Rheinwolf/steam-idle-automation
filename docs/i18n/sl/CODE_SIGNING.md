# Pravila podpisovanja kode

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · [Română](../ro/CODE_SIGNING.md) · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · **Slovenščina** · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ To je prevod. Velja angleška različica.

**Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).**

**Stanje:** prijava pri SignPath Foundation je v obravnavi. Dokler ni odobrena, datoteke za Windows še niso podpisane.

## Kaj se podpisuje

Samo datoteke za Windows, ki jih GitHub Actions zgradi iz lastne izvorne kode tega repozitorija: prenosne datoteke Python `.exe`, namestitve in kombinirana namestitev. Nič, kar je zgrajeno na osebnem računalniku, ni podpisano, in datotek, ki so jih naredili drugi, ta projekt nikoli ne podpiše.

## Vloge v ekipi

- **Prispevajo in pregledujejo:** [Rheinwolf](https://github.com/Rheinwolf) (lastnik). Spremembe vseh drugih so pred združitvijo pregledane.
- **Odobrava:** [Rheinwolf](https://github.com/Rheinwolf). Vsaka zahteva za podpis je odobrena ročno.
- Vsi z dostopom na GitHubu in SignPathu uporabljajo večstopenjsko preverjanje pristnosti.

## Zasebnost

Ta program ne prenaša nobenih podatkov v druge omrežne sisteme, razen če to izrecno zahteva uporabnik oziroma oseba, ki ga namesti ali upravlja. Pogovarja se s Steamom (trgovina, skupnost, spletni API), ker je to njegova naloga, in samo če ju vklopite, z IsThereAnyDeal (cene) in GitHubom (preverjanje posodobitev). Brez telemetrije.

## Prijavite težavo

Ste našli podpisano datoteko, ki počne nekaj, česar ne bi smela? Ravnajte po [varnostni politiki](SECURITY.md).
