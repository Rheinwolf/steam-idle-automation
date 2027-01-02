# Politica de securitate

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · **Română** · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Aceasta este o traducere. Versiunea în engleză este cea care contează.

## Versiuni susținute
Doar **cea mai nouă versiune** primește reparații de securitate. Actualizează te rog înainte de a raporta – programul de pe PC și aplicația de telefon caută singure actualizări.

| Versiune | Susținută |
|---|---|
| Cea mai nouă versiune 3.x | ✅ |
| Versiuni mai vechi | ❌ |

## Raportează o vulnerabilitate
**Nu deschide te rog o sesizare publică pentru probleme de securitate.**

1. Mergi la [fila Security](https://github.com/Rheinwolf/steam-idle-automation/security) și apasă **Report a vulnerability** (raport privat, îl vede doar întreținătorul).
2. Descrie ce este afectat (program, versiune, sistem), cum se reproduce și ce ar putea face un atacator.
3. Nu include niciodată cheia ta API reală, cookie-uri Steam sau parole.

## Ce urmează
- Primești un prim răspuns în **7 zile**.
- Problemele confirmate sunt reparate cât mai repede într-o versiune nouă; întâi cele grave.
- Dacă vrei, ești menționat în jurnalul modificărilor.
- Lasă-ne te rog un timp rezonabil ca să reparăm problema înainte să vorbești public despre ea.

## Zone deosebit de sensibile
- **Cookie-urile de autentificare Steam** pentru Pachete gratuite (păstrate în Managerul de acreditări Windows).
- **Cheia Steam Web API** din `config.json`.
- **Telecomanda de pe telefon:** server web local, cod de asociere, certificat TLS și fixarea lui.
- **Procesele de fundal** care încarcă `steam_api64.dll` / `steamclient64.dll`.
- **Căutarea actualizărilor și instalatoarele.**

## În afara domeniului
- Probleme care au nevoie de cineva care îți controlează deja PC-ul sau contul Windows.
- Regulile sau limitele proprii ale Steam (de exemplu limita licențelor gratuite).
- Erori din Steam, Windows sau alt software pe care nu îl livrăm.
