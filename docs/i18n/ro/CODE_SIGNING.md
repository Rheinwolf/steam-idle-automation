# Politica de semnare a codului

> 🌍 [English](../../CODE_SIGNING.md) · [Deutsch](../de/CODE_SIGNING.md) · [Français](../fr/CODE_SIGNING.md) · [Español](../es/CODE_SIGNING.md) · [Italiano](../it/CODE_SIGNING.md) · [Português (BR)](../pt-BR/CODE_SIGNING.md) · [Nederlands](../nl/CODE_SIGNING.md) · [Polski](../pl/CODE_SIGNING.md) · [Русский](../ru/CODE_SIGNING.md) · [Українська](../uk/CODE_SIGNING.md) · [Türkçe](../tr/CODE_SIGNING.md) · [日本語](../ja/CODE_SIGNING.md) · [简体中文](../zh-CN/CODE_SIGNING.md) · [繁體中文](../zh-TW/CODE_SIGNING.md) · [한국어](../ko/CODE_SIGNING.md) · [العربية](../ar/CODE_SIGNING.md) · [हिन्दी](../hi/CODE_SIGNING.md) · [Bahasa Indonesia](../id/CODE_SIGNING.md) · [Tiếng Việt](../vi/CODE_SIGNING.md) · [ไทย](../th/CODE_SIGNING.md) · [বাংলা](../bn/CODE_SIGNING.md) · [اردو](../ur/CODE_SIGNING.md) · [Español (Latinoamérica)](../es-419/CODE_SIGNING.md) · [Português (Portugal)](../pt-PT/CODE_SIGNING.md) · [Bahasa Melayu](../ms/CODE_SIGNING.md) · [Čeština](../cs/CODE_SIGNING.md) · [Magyar](../hu/CODE_SIGNING.md) · **Română** · [Svenska](../sv/CODE_SIGNING.md) · [Ελληνικά](../el/CODE_SIGNING.md) · [Български](../bg/CODE_SIGNING.md) · [Dansk](../da/CODE_SIGNING.md) · [Suomi](../fi/CODE_SIGNING.md) · [Norsk bokmål](../nb/CODE_SIGNING.md) · [Hrvatski](../hr/CODE_SIGNING.md) · [Slovenčina](../sk/CODE_SIGNING.md) · [Lietuvių](../lt/CODE_SIGNING.md) · [Slovenščina](../sl/CODE_SIGNING.md) · [Latviešu](../lv/CODE_SIGNING.md) · [Eesti](../et/CODE_SIGNING.md) · [Gaeilge](../ga/CODE_SIGNING.md)

> ℹ️ Aceasta este o traducere. Versiunea în engleză este cea care contează.

**Semnarea gratuită a codului este oferită de [SignPath.io](https://about.signpath.io/), certificatul de [SignPath Foundation](https://signpath.org/).**

**Stare:** cererea la SignPath Foundation este în curs. Până la aprobare, fișierele Windows nu sunt încă semnate.

## Ce se semnează

Doar fișiere Windows construite de GitHub Actions din propriul cod sursă al acestui depozit: fișierele portabile `.exe` Python și Setup-urile, precum și Setup-ul comun. Nimic construit pe un computer personal nu este semnat, iar fișierele făcute de alții nu sunt semnate niciodată de acest proiect.

## Roluri în echipă

- **Autori și recenzori:** [Rheinwolf](https://github.com/Rheinwolf) (proprietar). Modificările altora sunt verificate înainte de a fi integrate.
- **Aprobatori:** [Rheinwolf](https://github.com/Rheinwolf). Fiecare cerere de semnare este aprobată manual.
- Oricine are acces folosește autentificarea cu mai mulți factori pe GitHub și SignPath.

## Confidențialitate

Acest program nu transferă nicio informație către alte sisteme din rețea decât la cererea expresă a utilizatorului sau a persoanei care îl instalează ori îl operează. Vorbește cu Steam (magazin, comunitate, Web API), pentru că asta îi este treaba, și, doar dacă le pornești, cu IsThereAnyDeal (prețuri) și GitHub (căutarea actualizărilor). Fără telemetrie.

## Raportează o problemă

Ai găsit un fișier semnat care face ceva ce nu ar trebui? Urmează te rog [politica de securitate](SECURITY.md).
