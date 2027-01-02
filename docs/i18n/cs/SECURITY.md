# Bezpečnostní zásady

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · **Čeština** · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Toto je překlad. Závazná je anglická verze.

## Podporované verze
Bezpečnostní opravy dostává jen **nejnovější vydání**. Před nahlášením prosím aktualizujte – program na PC i aplikace v telefonu hledají aktualizace samy.

| Verze | Podporováno |
|---|---|
| Nejnovější vydání 3.x | ✅ |
| Starší vydání | ❌ |

## Nahlásit zranitelnost
**Kvůli bezpečnostním problémům prosím neotevírejte veřejné issue.**

1. Přejděte na [kartu Security](https://github.com/Rheinwolf/steam-idle-automation/security) a klikněte na **Report a vulnerability** (soukromé hlášení, vidí ho jen správce).
2. Popište, čeho se to týká (program, verze, systém), jak to zopakovat a co by útočník mohl udělat.
3. Nikdy nepřikládejte svůj skutečný klíč API, cookies Steamu ani hesla.

## Co se děje potom
- První odpověď dostanete do **7 dnů**.
- Potvrzené problémy se co nejdříve opraví v novém vydání, nejdřív ty vážné.
- Pokud chcete, budete uvedeni v seznamu změn.
- Než o problému promluvíte veřejně, dejte nám prosím přiměřený čas na jeho opravu.

## Zvlášť citlivé oblasti
- **Přihlašovací cookies Steamu** pro Free Packages (uložené ve Správci přihlašovacích údajů systému Windows).
- **Klíč Steam Web API** v `config.json`.
- **Ovládání z telefonu:** místní webový server, párovací kód, certifikát TLS a jeho připnutí.
- **Pracovní procesy**, které načítají `steam_api64.dll` / `steamclient64.dll`.
- **Kontrola aktualizací a instalátory.**

## Mimo rozsah
- Problémy, ke kterým je potřeba někdo, kdo už ovládá vaše PC nebo účet Windows.
- Vlastní pravidla nebo limity Steamu (například limit bezplatných licencí).
- Chyby ve Steamu, Windows nebo jiném softwaru, který nedodáváme.
