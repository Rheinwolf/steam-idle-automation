# Drošības politika

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · **Latviešu** · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Šis ir tulkojums. Noteicošā ir angļu versija.

## Atbalstītās versijas
Drošības labojumus saņem tikai **jaunākais laidiens**. Lūdzu, pirms ziņošanas atjauniniet – datora programma un tālruņa lietotne atjauninājumus meklē pašas.

| Versija | Atbalstīts |
|---|---|
| Jaunākais 3.x laidiens | ✅ |
| Vecāki laidieni | ❌ |

## Ziņot par ievainojamību
**Lūdzu, drošības problēmām neatveriet publisku pieteikumu.**

1. Dodieties uz [cilni Security](https://github.com/Rheinwolf/steam-idle-automation/security) un noklikšķiniet uz **Report a vulnerability** (privāts ziņojums, to redz tikai uzturētājs).
2. Aprakstiet, kas ir skarts (programma, versija, sistēma), kā to atkārtot un ko uzbrucējs varētu izdarīt.
3. Nekad nepievienojiet savu īsto API atslēgu, Steam sīkfailus vai paroles.

## Kas notiek tālāk
- Pirmo atbildi saņemat **7 dienu** laikā.
- Apstiprinātas problēmas pēc iespējas ātrāk tiek izlabotas jaunā laidienā; nopietnas – vispirms.
- Ja vēlaties, jūs pieminēs izmaiņu žurnālā.
- Lūdzu, pirms runājat par problēmu publiski, dodiet mums saprātīgu laiku to izlabot.

## Īpaši jutīgas vietas
- **Steam pierakstīšanās sīkfaili** bezmaksas pakotnēm (glabājas Windows akreditācijas datu pārvaldniekā).
- **Steam Web API atslēga** failā `config.json`.
- **Tālvadība no tālruņa:** vietējais tīmekļa serveris, savienošanas kods, TLS sertifikāts un tā piesaiste.
- **Fona procesi**, kas ielādē `steam_api64.dll` / `steamclient64.dll`.
- **Atjauninājumu pārbaude un instalētāji.**

## Ārpus tvēruma
- Problēmas, kurām vajag kādu, kas jau pārvalda jūsu datoru vai Windows kontu.
- Paša Steam noteikumi vai ierobežojumi (piemēram, bezmaksas licenču ierobežojums).
- Kļūdas programmās Steam, Windows vai citā programmatūrā, ko mēs neizplatām.
