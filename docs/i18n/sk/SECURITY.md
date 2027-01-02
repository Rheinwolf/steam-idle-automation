# Bezpečnostné zásady

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · **Slovenčina** · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Toto je preklad. Záväzná je anglická verzia.

## Podporované verzie
Bezpečnostné opravy dostáva len **najnovšie vydanie**. Pred nahlásením, prosím, aktualizujte – program pre PC aj aplikácia v telefóne hľadajú aktualizácie samy.

| Verzia | Podporované |
|---|---|
| Najnovšie vydanie 3.x | ✅ |
| Staršie vydania | ❌ |

## Nahlásiť zraniteľnosť
**Pri bezpečnostných problémoch, prosím, neotvárajte verejné issue.**

1. Prejdite na [kartu Security](https://github.com/Rheinwolf/steam-idle-automation/security) a kliknite na **Report a vulnerability** (súkromné hlásenie, vidí ho len správca).
2. Opíšte, čoho sa to týka (program, verzia, systém), ako to zopakovať a čo by útočník mohol urobiť.
3. Nikdy neuvádzajte svoj skutočný kľúč API, súbory cookie Steamu ani heslá.

## Čo bude ďalej
- Prvú odpoveď dostanete do **7 dní**.
- Potvrdené problémy sa čo najskôr opravia v novom vydaní; vážne ako prvé.
- Ak chcete, budete uvedení v zozname zmien.
- Skôr než o probléme budete hovoriť verejne, dajte nám, prosím, primeraný čas na opravu.

## Obzvlášť citlivé oblasti
- **Súbory cookie prihlásenia do Steamu** pre bezplatné balíky (uložené v Správcovi poverení Windows).
- **Kľúč Steam Web API** v `config.json`.
- **Ovládanie z telefónu:** miestny webový server, párovací kód, certifikát TLS a jeho pripnutie.
- **Pracovné procesy**, ktoré načítavajú `steam_api64.dll` / `steamclient64.dll`.
- **Hľadanie aktualizácií a inštalátory.**

## Mimo rozsahu
- Problémy, na ktoré treba niekoho, kto už ovláda vaše PC alebo účet Windows.
- Vlastné pravidlá alebo limity Steamu (napríklad limit bezplatných licencií).
- Chyby v Steame, Windows alebo inom softvéri, ktorý nedodávame.
