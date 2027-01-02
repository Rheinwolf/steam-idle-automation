<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 giochi insieme. Zero fatica." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · **Italiano** · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Accumula tempo di gioco senza giocare

Questo programma accumula tempo di gioco per i tuoi giochi di Steam, **fino a 32 alla volta e senza avviarne nemmeno uno**. Fai clic su Avvia, vai a prenderti un caffè e la tua libreria va avanti da sola.

In più ci sono achievement, giochi gratis, carte collezionabili, statistiche e un'app per il telefono. Tutto in una vera finestra: niente terminale, niente file di configurazione, niente laurea in informatica.

**[⬇️ Scarica](#scarica)** · **[🚀 Primi passi](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Da leggere una volta prima di iniziare**
>
> **Chi l'ha costruito.** Tutto il codice lo scrive un'IA (Claude), nemmeno una riga è mia. Mie sono le idee, le funzioni, il design e le prove. Non so programmare, eppure mi diverto un mondo. Lo dico apertamente, così puoi decidere tu se fidarti del programma. Tutto il codice sorgente è qui e chiunque può controllarlo.
>
> **Perché esiste.** Molti strumenti simili sono soprattutto testo, terminale e file di configurazione. Io volevo un'interfaccia che tutti capiscono subito, con telecomando sul telefono e tutto il resto.
>
> **Che cosa ne pensa Steam.** Niente di buono. La sezione 4 del [Contratto di sottoscrizione a Steam](https://store.steampowered.com/subscriber_agreement/) vieta i programmi automatizzati e cita come esempio il tempo di gioco simulato. Valve può quindi limitare o chiudere un account, anche senza preavviso. Anche singoli giochi possono avere regole proprie. Usa perciò il programma solo con il **tuo** account e **mai con giochi che hanno una protezione anti-cheat**: lì può portare a un ban. Lo sblocco degli achievement è disattivato di serie.
>
> **Responsabilità e licenza.** Usi il programma a tuo rischio, senza alcuna garanzia. Il codice sorgente è sotto [licenza MIT](../../../LICENSE): puoi usarlo, modificarlo e condividerlo, purché il testo della licenza lo accompagni. Il programma per PC già pronto è sotto GPLv3 per via della libreria di finestre che contiene. Questo progetto non è affiliato a Valve Corporation. Steam e il logo di Steam sono marchi di Valve Corporation.
>
> **Ogni aiuto è benvenuto.** Siccome non so programmare, ogni segnalazione vale doppio: un errore, un'idea o una frase storta, perché anche le traduzioni le scrive l'IA. Tutti i modi sono in [Comunità](#comunità).

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-41-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

## Scarica

| Il tuo dispositivo | Questo file dalla [pagina delle versioni](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Poi avvia Steam, apri il programma e fai clic su **Test (2 min)**. Se Steam mostra un gioco in esecuzione, funziona tutto, e **▶ Avvia** pensa al resto. Il programma non ti chiede mai la password di Steam.

📖 [Installazione](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Installation)

# Che cosa sa fare

<sub>I giochi, i nomi e i numeri in tutte le immagini sono inventati.</sub>

## ⏱ Ore di gioco

Tu decidi l'obiettivo, il programma smaltisce la lista: ore fisse, il tempo che di solito serve per finire un gioco, oppure finché non è valso il suo prezzo. Se avvii tu un gioco, gli fa spazio.

<img src="../../../docs/screenshots/it/playtime.webp" alt="Ore di gioco" width="100%">

📖 [Ore di gioco](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Playtime)

## 🏆 Obiettivi

Guarda che cosa manca a ogni gioco e sbloccalo, se vuoi. Ritmo e ordine li decidi tu, volendo con la calma dei giocatori veri invece di tutto in un secondo.

<img src="../../../docs/screenshots/it/achievements.webp" alt="Obiettivi" width="100%">

📖 [Obiettivi](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Achievements)

## 🎁 Giochi gratis e carte collezionabili

Trova i pacchetti gratuiti di Steam e li prende in background, entro il limite di Steam. Ti segnala i giochi gratis su Epic, GOG e Prime e, se vuoi, raccoglie anche le carte collezionabili.

<img src="../../../docs/screenshots/it/free-packages.webp" alt="Giochi gratis e carte collezionabili" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Free-Packages)

## 📚 Pila della vergogna

Tutto quello che hai comprato e mai toccato, con il tempo che ti servirebbe per finirlo. Contano solo le ore vere, l'idling viene tolto. Barare con se stessi sarebbe comunque sciocco.

<img src="../../../docs/screenshots/it/library.webp" alt="Pila della vergogna" width="100%">

## 🎲 Serata giochi

Spunta chi gioca stasera e vedi quali giochi avete tutti, a chi manca che cosa e quanto costa. Se non vi mettete d'accordo, il programma tira a sorte.

<img src="../../../docs/screenshots/it/friends.webp" alt="Serata giochi" width="100%">

## 📊 Statistiche

Il tuo tempo di gioco totale, la tua posizione e il giorno in cui raggiungi il prossimo traguardo. Da qui apri anche il riepilogo dell'anno, il diario di gioco, i DLC mancanti e più di una dozzina di altri strumenti.

<img src="../../../docs/screenshots/it/statistics.webp" alt="Statistiche" width="100%">

📖 [Strumenti extra](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Extra-Tools)

## 📱 App per Android

Vedere e comandare tutto dal divano, a casa e fuori, cifrato e senza account. Con widget, notifiche e riepilogo dell'anno; sa aggiornarsi da sola.

<img src="../../../docs/screenshots/it/android.webp" alt="App per Android" width="100%">

📖 [Telecomando dal telefono](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Phone-Remote)

## 🍏 iPhone, iPad e Mac

**iPhone e iPad:** un'app tutta sua nello stile vetro di Apple, con tutto quello che mostra l'app per Android, più Siri e le Attività in tempo reale. Non è nell'App Store. La installi con [Sideloadly](https://sideloadly.io/) e il tuo ID Apple gratuito; Apple la lascia girare per 7 giorni alla volta e Sideloadly la rinnova dal PC. Con un ID Apple gratuito i widget e le vere notifiche push di solito restano spenti.

<img src="../../../docs/screenshots/it/iphone.webp" alt="iPhone, iPad e Mac" width="100%">

**Mac:** lo stesso programma di Windows, per i Mac con Apple Silicon. Al primo avvio fai una volta clic destro e scegli **Apri**, perché Apple non conosce l'app. Sul Mac Steam non rivela a quale gioco stai giocando tu, quindi lì mancano le funzioni che lo aspettano.

## 🧭 Estensione del browser

Mostra direttamente sulle pagine di Steam a che punto è un gioco, quanto vale e se è in esecuzione. Da lì puoi anche avviarlo e fermarlo.

<img src="../../../docs/screenshots/it/browser.webp" alt="Estensione del browser" width="100%">

## 🤖 Assistenti IA

Chiedi a Claude, ChatGPT o altri: «A che punto è la mia libreria?» Possono leggere solo quando lo attivi tu, e comandare solo con un secondo sì.

<img src="../../../docs/screenshots/it/assistants.webp" alt="Assistenti IA" width="100%">

📖 [Assistenti IA (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-AI-Assistants) · [Riga di comando e modalità server](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Command-Line-and-Server)

## 🎨 Aspetto

Dieci design o i tuoi colori, oltre 1.800 caratteri, 41 lingue e 3 dialetti. Basso tedesco compreso, perché si poteva.

<img src="../../../docs/screenshots/it/designs.webp" alt="Aspetto" width="100%">

## 🔑 Mi serve una chiave API?

No. Senza chiave il programma legge la tua libreria direttamente da Steam. Con la [chiave gratuita](https://steamcommunity.com/dev/apikey) conosce anche le ore degli altri tuoi dispositivi, se i dettagli dei tuoi giochi sono pubblici.

📖 [Con o senza chiave API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Getting-Started#con-o-senza-chiave-api) · [Dati e privacy](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Data-and-Privacy)

# Come è cominciato tutto

La prima versione era esattamente una riga di testo. Era il 13 dicembre 2026.

**0.0.6 · La prima vera finestra** · 13 dicembre 2026

<img src="../../../docs/history/v0.0.6.webp" alt="La prima vera finestra" width="100%">

**0.6.5 · L'app per il telefono** · 19 dicembre 2026

<img src="../../../docs/history/v0.6.5.webp" alt="L'app per il telefono" width="100%">

**1.5.8 · La nuova finestra** · 22 dicembre 2026

<img src="../../../docs/history/v1.5.8.webp" alt="La nuova finestra" width="100%">

**3.6.8 · Il server Discord racconta tutto** · 31 dicembre 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Il server Discord racconta tutto" width="100%">

**📜 [Tutta la storia con tutti i grandi aggiornamenti e le immagini](HISTORY.md)** · [Tabella di marcia](ROADMAP.md) · [Registro delle modifiche](CHANGELOG.md)

# Comunità

**[💬 Entra nel server Discord](https://discord.gg/tMVYPW7TgJ)**: forum per domande, errori e desideri, più ogni aggiornamento nella tua lingua.

| 🐞 [Segnala un bug](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Proponi un'idea](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Correggi una traduzione](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Avvia una discussione](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ e risoluzione problemi](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-FAQ) | 🆘 [Aiuto e contatti](SUPPORT.md) |

Vale il [codice di condotta](CODE_OF_CONDUCT.md). In breve: sii gentile.

# Per sviluppatori

| 🛠️ [Contribuire](CONTRIBUTING.md) | 📘 [Guida per sviluppatori](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Politica di sicurezza](SECURITY.md) |
| ✍️ [Politica di firma del codice](CODE_SIGNING.md) | ♿ [Accessibilità](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/it-Home) |

# Licenza

[MIT](../../../LICENSE) – solo il testo inglese della licenza è giuridicamente vincolante.

Il programma Python pronto contiene anche PySide6 (LGPLv3) e PySide6-Fluent-Widgets (GPLv3) e viene quindi distribuito secondo i termini della GPLv3. Il codice sorgente in questo repository resta MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Questa è una traduzione. Fa fede la versione inglese.</sub>
