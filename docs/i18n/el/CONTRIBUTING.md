# Συνεισφορά

> 🌍 [English](../../../.github/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [Português (BR)](../pt-BR/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [简体中文](../zh-CN/CONTRIBUTING.md) · [繁體中文](../zh-TW/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [বাংলা](../bn/CONTRIBUTING.md) · [اردو](../ur/CONTRIBUTING.md) · [Español (Latinoamérica)](../es-419/CONTRIBUTING.md) · [Português (Portugal)](../pt-PT/CONTRIBUTING.md) · [Bahasa Melayu](../ms/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Magyar](../hu/CONTRIBUTING.md) · [Română](../ro/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · **Ελληνικά** · [Български](../bg/CONTRIBUTING.md) · [Dansk](../da/CONTRIBUTING.md) · [Suomi](../fi/CONTRIBUTING.md) · [Norsk bokmål](../nb/CONTRIBUTING.md) · [Hrvatski](../hr/CONTRIBUTING.md) · [Slovenčina](../sk/CONTRIBUTING.md) · [Lietuvių](../lt/CONTRIBUTING.md) · [Slovenščina](../sl/CONTRIBUTING.md) · [Latviešu](../lv/CONTRIBUTING.md) · [Eesti](../et/CONTRIBUTING.md) · [Gaeilge](../ga/CONTRIBUTING.md)

> ℹ️ Αυτή είναι μετάφραση. Υπερισχύει η αγγλική έκδοση.

Ευχαριστούμε που θέλετε να βοηθήσετε! Κάθε αναφορά σφάλματος, ιδέα και μετάφραση είναι ευπρόσδεκτη.

## Αναφορά σφάλματος ή αίτημα λειτουργίας
1. Συμπληρώστε τη φόρμα: [Αναφορά σφάλματος](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) ή [Πρόταση ιδέας](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml). Δεν έχετε λογαριασμό GitHub; Γράψτε στο [support@rheinwolf.net](mailto:support@rheinwolf.net).
2. Πείτε μας ποιο πρόγραμμα (Python ή εφαρμογή κινητού), την έκδοση και το σύστημά σας.
3. Επισυνάψτε το `steam_idle.log` από το `Documents/Steam Idle Automation` αν μπορείτε – **αφαιρέστε πρώτα κλειδιά API, cookie και κωδικούς πρόσβασης.**

Τα προβλήματα ασφαλείας δεν μπαίνουν ποτέ σε κανονικό μήνυμα ή δημόσια ανάρτηση: δείτε το [SECURITY.md](SECURITY.md).

## Κάντε μια αλλαγή
Τα pull request σε αυτό το αποθετήριο είναι ανοιχτά μόνο στον συντηρητή, επειδή κάθε αριθμός pull request είναι αριθμός έκδοσης. Μπορείτε όμως να αλλάξετε τον κώδικα στο δικό σας αντίγραφο και να τον δείξετε:
1. Κάντε fork το αποθετήριο και δημιουργήστε έναν κλάδο από τον `main`.
2. Τρέξτε τις δοκιμές:
   - Python: `python -m unittest discover -s tests` (γράψτε νέες δοκιμές ως `unittest.TestCase`).
   - Εφαρμογή κινητού: `cd mobile/android-native && ./gradlew :app:testDebugUnitTest`.
3. Αναρτήστε τον σύνδεσμο προς τον κλάδο σας: [Έναρξη συζήτησης](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general).

## Κανόνες του έργου
- **Γλώσσα:** κώδικας, σχόλια και τεκμηρίωση στα αγγλικά. Κείμενα για τους χρήστες και τεκμηρίωση υπάρχουν και σε 40 μεταφράσεις (`docs/i18n/<lang>/`)· ενημερώστε τες κι αυτές ή γράψτε στην ανάρτησή σας ότι το χρειάζονται ακόμη.
- **Αριθμοί έκδοσης:** κάθε αλλαγή στον `main` είναι μία έκδοση, και ο αριθμός της είναι η σειρά της: η 306η είναι η 3.0.6, η 1648η είναι η 16.4.8. Το pull request έχει τον ίδιο αριθμό, γι’ αυτό ο συντηρητής το ανοίγει μόνο όταν έρθει η σειρά του.
- **Μόνο ο δικός σας λογαριασμός:** καμία λειτουργία για λογαριασμούς άλλων, για εξαπάτηση σε παιχνίδια πολλών παικτών ή για παράκαμψη του anti-cheat.
- **Τα επιτεύγματα μένουν ανενεργά από προεπιλογή.**
- **Κανένα μυστικό στο αποθετήριο:** μην ανεβάζετε ποτέ κλειδιά, cookie, κωδικούς πρόσβασης ή αρχεία υπογραφής.

## Κώδικας δεοντολογίας
Συμμετέχοντας, αποδέχεστε τον [Κώδικα δεοντολογίας](CODE_OF_CONDUCT.md).
