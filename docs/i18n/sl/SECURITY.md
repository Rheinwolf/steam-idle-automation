# Varnostna politika

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · **Slovenščina** · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ To je prevod. Velja angleška različica.

## Podprte različice
Varnostne popravke dobi samo **najnovejša izdaja**. Pred prijavo posodobite – program za računalnik in aplikacija za telefon sama iščeta posodobitve.

| Različica | Podprto |
|---|---|
| Najnovejša izdaja 3.x | ✅ |
| Starejše izdaje | ❌ |

## Prijavite ranljivost
**Za varnostne težave ne odpirajte javne zadeve.**

1. Pojdite na [zavihek Security](https://github.com/Rheinwolf/steam-idle-automation/security) in kliknite **Report a vulnerability** (zasebna prijava, vidi jo samo vzdrževalec).
2. Opišite, kaj je prizadeto (program, različica, sistem), kako težavo ponoviti in kaj bi lahko storil napadalec.
3. Nikoli ne prilagajte svojega pravega ključa API, piškotkov Steam ali gesel.

## Kaj sledi
- Prvi odgovor dobite v **7 dneh**.
- Potrjene težave so čim prej odpravljene v novi izdaji, resne najprej.
- Če želite, ste navedeni v seznamu sprememb.
- Preden o težavi govorite javno, nam dajte razumen čas, da jo odpravimo.

## Posebej občutljiva področja
- **Prijavni piškotki Steam** za brezplačne pakete (shranjeni v upravitelju poverilnic Windows).
- **Spletni ključ API Steam** v `config.json`.
- **Upravljanje s telefonom:** lokalni spletni strežnik, koda za seznanitev, potrdilo TLS in njegovo pripenjanje.
- **Delovni procesi**, ki naložijo `steam_api64.dll` / `steamclient64.dll`.
- **Preverjanje posodobitev in namestitveni programi.**

## Izven obsega
- Težave, za katere mora nekdo že nadzorovati vaš računalnik ali račun Windows.
- Steamova lastna pravila ali omejitve (na primer omejitev brezplačnih licenc).
- Napake v Steamu, Windows ali drugi programski opremi, ki je ne prilagamo.
