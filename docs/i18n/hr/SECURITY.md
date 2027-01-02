# Sigurnosna politika

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · **Hrvatski** · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Ovo je prijevod. Mjerodavna je engleska verzija.

## Podržane verzije
Sigurnosne ispravke dobiva samo **najnovije izdanje**. Ažuriraj prije prijave – program za računalo i telefonska aplikacija sami traže ažuriranja.

| Verzija | Podržano |
|---|---|
| Najnovije izdanje 3.x | ✅ |
| Starija izdanja | ❌ |

## Prijavi ranjivost
**Za sigurnosne probleme ne otvaraj javnu prijavu.**

1. Idi na [karticu Security](https://github.com/Rheinwolf/steam-idle-automation/security) i klikni **Report a vulnerability** (privatna prijava, vidi je samo održavatelj).
2. Opiši što je pogođeno (program, verzija, sustav), kako se ponavlja i što bi napadač mogao učiniti.
3. Nikad ne prilaži svoj pravi API ključ, Steam kolačiće ni lozinke.

## Što slijedi
- Prvi odgovor dobivaš unutar **7 dana**.
- Potvrđeni se problemi ispravljaju u novom izdanju što prije; ozbiljni najprije.
- Ako želiš, navodimo te u popisu promjena.
- Daj nam razumno vrijeme da riješimo problem prije nego što o njemu javno govoriš.

## Posebno osjetljiva područja
- **Kolačići Steam prijave** za besplatne pakete (spremljeni u Upravitelju vjerodajnica sustava Windows).
- **Steam Web API ključ** u `config.json`.
- **Telefonski daljinski upravljač:** lokalni web-poslužitelj, kod za uparivanje, TLS certifikat i njegovo vezanje.
- **Radni procesi** koji učitavaju `steam_api64.dll` / `steamclient64.dll`.
- **Traženje ažuriranja i instalacijski programi.**

## Izvan opsega
- Problemi za koje je potreban netko tko već upravlja tvojim računalom ili Windows računom.
- Steamova vlastita pravila ili ograničenja (na primjer ograničenje besplatnih licencija).
- Greške u Steamu, Windowsima ili drugom softveru koji ne isporučujemo.
