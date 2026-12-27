# Contribuire

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · **Italiano** · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Questa è una traduzione. Fa fede la versione inglese.

Grazie per voler aiutare! Ogni segnalazione di bug, idea, traduzione e pull request è benvenuta.

## Segnalare un bug o chiedere una funzione
1. Scrivi a [support@rheinwolf.net](mailto:support@rheinwolf.net) cosa è successo o cosa desideri.
2. Indica il programma (Python o app per telefono), la versione e il tuo sistema.
3. Allega se puoi `steam_idle.log` da `Documenti/Steam Idle Automation` – **rimuovi prima chiavi API, cookie e password.**

I problemi di sicurezza non vanno mai in un messaggio normale o in una pull request pubblica: vedi [SECURITY.md](SECURITY.md).

## Proporre una modifica
1. Fai un fork del repository e crea un branch da `main`.
2. Esegui i test:
   - Python: `python -m unittest discover -s tests` (nuovi test come `unittest.TestCase`).
   - App per telefono: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Aggiungi una voce in `CHANGELOG.md` / `CHANGELOG-Python.md` / `CHANGELOG-Mobile.md`.
4. Apri una pull request e compila il modello.

## Regole del progetto
- **Lingua:** codice, commenti e documentazione in inglese. Testi e documentazione esistono anche in 16 traduzioni (`docs/i18n/<lingua>/`); aggiornale o scrivi nella pull request che mancano ancora.
- **Numeri di versione:** ogni modifica su `main` è una versione e il suo numero è il conteggio: la 306 è 3.0.6, la 1648 è 16.4.8. La pull request ha lo stesso numero, quindi aprila solo quando è la prossima.
- **Solo il tuo account:** niente funzioni per account altrui, imbrogli nel multigiocatore o per aggirare l'anti-cheat.
- **Gli obiettivi restano disattivati per impostazione predefinita.**
- **Nessun segreto nel repository:** non fare mai commit di chiavi, cookie, password o file di firma.

## Codice di condotta
Partecipando accetti il [Codice di condotta](CODE_OF_CONDUCT.md).
