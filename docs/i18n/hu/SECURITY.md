# Biztonsági szabályzat

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · **Magyar** · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Ez egy fordítás. Az angol változat a mérvadó.

## Támogatott verziók
Biztonsági javítást csak a **legújabb kiadás** kap. Kérjük, jelentés előtt frissíts – a PC-s program és a telefonos alkalmazás magától keresi a frissítéseket.

| Verzió | Támogatott |
|---|---|
| Legújabb 3.x kiadás | ✅ |
| Régebbi kiadások | ❌ |

## Sebezhetőség jelentése
**Kérjük, biztonsági problémához ne nyiss nyilvános bejegyzést.**

1. Menj a [Security lapra](https://github.com/Rheinwolf/steam-idle-automation/security), és kattints ide: **Report a vulnerability** (bizalmas jelentés, csak a karbantartó látja).
2. Írd le, mi érintett (program, verzió, rendszer), hogyan idézhető elő, és mit tehetne egy támadó.
3. Soha ne írd bele a valódi API-kulcsodat, Steam-sütijeidet vagy jelszavaidat.

## Mi történik ezután
- Az első választ **7 napon** belül megkapod.
- A megerősített problémákat a lehető leghamarabb új kiadásban javítjuk; a súlyosakat elsőként.
- Ha szeretnéd, megemlítünk a változásnaplóban.
- Kérjük, adj elegendő időt a javításra, mielőtt nyilvánosan beszélsz a problémáról.

## Különösen érzékeny területek
- **Steam-bejelentkezési sütik** a Free Packageshez (a Windows Hitelesítőadat-kezelőben tárolva).
- **Steam webes API-kulcs** a `config.json` fájlban.
- **Telefonos távirányító:** helyi webkiszolgáló, párosítókód, TLS-tanúsítvány és annak rögzítése.
- **Munkásfolyamatok**, amelyek ezeket töltik be: `steam_api64.dll` / `steamclient64.dll`.
- **Frissítéskeresés és telepítők.**

## Nem tartozik ide
- Olyan problémák, amelyekhez valakinek már eleve irányítania kell a PC-det vagy a Windows-fiókodat.
- A Steam saját szabályai vagy korlátai (például az ingyenes licencek korlátja).
- A Steam, a Windows vagy más, nem általunk szállított szoftver hibái.
