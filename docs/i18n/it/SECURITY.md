# Politica di sicurezza

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · **Italiano** · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Questa è una traduzione. Fa fede la versione inglese.

## Versioni supportate
Solo l'**ultima release** riceve correzioni di sicurezza. Aggiorna prima di segnalare: il programma per PC e l'app per telefono cercano gli aggiornamenti da soli.

| Versione | Supportata |
|---|---|
| Ultima release 3.x | ✅ |
| Release più vecchie | ❌ |

## Segnalare una vulnerabilità
**Non aprire una issue pubblica per problemi di sicurezza.**

1. Vai nella [scheda Security](https://github.com/Rheinwolf/steam-idle-automation/security) e clicca **Report a vulnerability** (segnalazione privata, la vede solo il maintainer).
2. Descrivi cosa è coinvolto (programma, versione, sistema), come riprodurlo e cosa potrebbe fare un attaccante.
3. Non includere mai la tua vera chiave API, i cookie di Steam o le password.

## Cosa succede dopo
- Ricevi una prima risposta entro **7 giorni**.
- I problemi confermati vengono corretti al più presto in una nuova release, prima quelli gravi.
- Se vuoi, vieni citato nel registro delle modifiche.
- Concedici un tempo ragionevole per la correzione prima di parlarne pubblicamente.

## Aree particolarmente sensibili
- **Cookie di accesso a Steam** per i Free Packages (salvati in Gestione credenziali di Windows).
- **Chiave Steam Web API** in `config.json`.
- **Telecomando dal telefono:** server web locale, codice di abbinamento, certificato TLS e pinning.
- **Processi worker** che caricano `steam_api64.dll` / `steamclient64.dll`.
- **Controllo aggiornamenti e installer.**

## Fuori ambito
- Problemi che richiedono che qualcuno controlli già il tuo PC o il tuo account Windows.
- Regole o limiti di Steam stesso (per esempio il limite di licenze gratuite).
- Bug di Steam, Windows o altri software che non distribuiamo.
