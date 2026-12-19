# Contribuire

> 🌍 [English](../../../CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · **Italiano** · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md)

> ℹ️ Questa è una traduzione. Fa fede la versione inglese.

Grazie per voler aiutare! Ogni segnalazione di bug, idea, traduzione e pull request è benvenuta.

## Segnalare un bug o chiedere una funzione
1. Cerca prima tra le [issue esistenti](https://github.com/Rheinwolf/steam-idle-automation/issues).
2. Apri una nuova issue con il modulo **Bug report** o **Feature request**.
3. Indica il programma (Python/Tkinter, Flutter/Dart o app per telefono), la versione e il tuo sistema.
4. Allega se puoi `steam_idle.log` da `Documenti/Steam Idle Automation` – **rimuovi prima chiavi API, cookie e password.**

I problemi di sicurezza non vanno mai in una issue pubblica: vedi [SECURITY.md](SECURITY.md).

## Proporre una modifica
1. Fai un fork del repository e crea un branch da `main`.
2. Mantieni allineati i due programmi desktop: una funzione in `src/steam_idle/` di solito serve anche in `flutter_preview/lib/`.
3. Esegui i test:
   - Python: `python -m unittest discover -s tests` (nuovi test come `unittest.TestCase`).
   - Flutter: `cd flutter_preview && flutter test`.
   - App per telefono: `cd mobile && flutter test`.
4. Aggiungi una voce in `CHANGELOG-Python.md` / `CHANGELOG-Flutter.md` / `CHANGELOG-Mobile.md`.
5. Apri una pull request e compila il modello.

## Regole del progetto
- **Lingua:** codice, commenti e documentazione in inglese. Testi e documentazione esistono anche in 16 traduzioni (`docs/i18n/<lingua>/`); aggiornale o scrivi nella pull request che mancano ancora.
- **Numeri di versione:** un unico numero per tutti i programmi, nessuna parte a due cifre (dopo 3.2.9 viene 3.3.0). Le piccole correzioni aumentano solo l'ultima parte.
- **Solo il tuo account:** niente funzioni per account altrui, imbrogli nel multigiocatore o per aggirare l'anti-cheat.
- **Gli obiettivi restano disattivati per impostazione predefinita.**
- **Nessun segreto nel repository:** non fare mai commit di chiavi, cookie, password o file di firma.

## Codice di condotta
Partecipando accetti il [Codice di condotta](CODE_OF_CONDUCT.md).
