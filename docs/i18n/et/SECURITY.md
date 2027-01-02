# Turvapoliitika

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · **Eesti** · [Gaeilge](../ga/SECURITY.md)

> ℹ️ See on tõlge. Määrav on ingliskeelne versioon.

## Toetatud versioonid
Turvaparandusi saab ainult **uusim väljalase**. Palun värskendage enne teatamist – arvutiprogramm ja telefonirakendus otsivad värskendusi ise.

| Versioon | Toetatud |
|---|---|
| Uusim 3.x väljalase | ✅ |
| Vanemad väljalasked | ❌ |

## Teatage haavatavusest
**Palun ärge avage turvaprobleemide kohta avalikku issue’d.**

1. Minge [vahekaardile Security](https://github.com/Rheinwolf/steam-idle-automation/security) ja klõpsake **Report a vulnerability** (privaatne teade, seda näeb ainult haldaja).
2. Kirjeldage, mida see puudutab (programm, versioon, süsteem), kuidas seda korrata ja mida ründaja teha saaks.
3. Ärge kunagi lisage oma päris API võtit, Steami küpsiseid ega paroole.

## Mis saab edasi
- Esimese vastuse saate **7 päeva** jooksul.
- Kinnitatud probleemid parandatakse uues väljalaskes nii ruttu kui võimalik; tõsised enne.
- Soovi korral nimetatakse teid muudatuste logis.
- Palun andke meile probleemi parandamiseks mõistlik aeg, enne kui sellest avalikult räägite.

## Eriti tundlikud kohad
- **Steami sisselogimise küpsised** tasuta pakettide jaoks (hoitakse Windowsi mandaadihalduris).
- **Steami Web API võti** failis `config.json`.
- **Kaugjuhtimine telefonist:** kohalik veebiserver, sidumiskood, TLS sertifikaat ja selle kinnistamine.
- **Tööprotsessid**, mis laadivad `steam_api64.dll` / `steamclient64.dll`.
- **Värskenduste otsimine ja installiprogrammid.**

## Ei kuulu siia
- Probleemid, mille jaoks peab keegi juba teie arvutit või Windowsi kontot valitsema.
- Steami enda reeglid või piirangud (näiteks tasuta litsentside piirang).
- Vead Steamis, Windowsis või muus tarkvaras, mida meie ei levita.
