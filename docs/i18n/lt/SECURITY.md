# Saugumo politika

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · **Lietuvių** · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Tai vertimas. Galioja angliška versija.

## Palaikomos versijos
Saugumo pataisas gauna tik **naujausias leidimas**. Prieš pranešdami atsinaujinkite – kompiuterio programa ir telefono programėlė naujinimų ieško pačios.

| Versija | Palaikoma |
|---|---|
| Naujausias 3.x leidimas | ✅ |
| Senesni leidimai | ❌ |

## Pranešti apie pažeidžiamumą
**Dėl saugumo problemų neatidarykite viešo įrašo.**

1. Eikite į [Security kortelę](https://github.com/Rheinwolf/steam-idle-automation/security) ir spustelėkite **Report a vulnerability** (privatus pranešimas, jį mato tik prižiūrėtojas).
2. Aprašykite, ką tai liečia (programa, versija, sistema), kaip tai pakartoti ir ką galėtų padaryti užpuolikas.
3. Niekada nepridėkite savo tikro API rakto, Steam slapukų ar slaptažodžių.

## Kas vyksta toliau
- Pirmą atsakymą gaunate per **7 dienas**.
- Patvirtintos problemos kuo greičiau sutaisomos naujame leidime; rimtos – pirmiausia.
- Jei norite, pakeitimų sąraše paminimas jūsų vardas.
- Prieš kalbėdami apie problemą viešai, duokite mums pakankamai laiko ją sutaisyti.

## Ypač jautrios vietos
- Nemokamų paketų **Steam prisijungimo slapukai** (saugomi Windows kredencialų tvarkytuvėje).
- **Steam Web API raktas** faile `config.json`.
- **Valdymas telefonu:** vietinis žiniatinklio serveris, susiejimo kodas, TLS sertifikatas ir jo prisegimas.
- **Darbiniai procesai**, įkeliantys `steam_api64.dll` / `steamclient64.dll`.
- **Naujinimų patikra ir diegyklės.**

## Kas nepriklauso
- Problemos, kurioms reikia žmogaus, jau valdančio jūsų kompiuterį ar Windows paskyrą.
- Pačios Steam taisyklės ar ribos (pavyzdžiui, nemokamų licencijų riba).
- Steam, Windows ar kitos programinės įrangos, kurios mes neplatiname, klaidos.
