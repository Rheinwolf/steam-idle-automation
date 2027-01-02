# Steam Idle Automation – Wiki

> 🌍 **Γλώσσες:** [English](Home) · [Deutsch](de-Home) · [Français](fr-Home) · [Español](es-Home) · [Italiano](it-Home) · [Português (BR)](pt-BR-Home) · [Nederlands](nl-Home) · [Polski](pl-Home) · [Русский](ru-Home) · [Українська](uk-Home) · [Türkçe](tr-Home) · [日本語](ja-Home) · [简体中文](zh-CN-Home) · [繁體中文](zh-TW-Home) · [한국어](ko-Home) · [العربية](ar-Home) · [हिन्दी](hi-Home) · [Bahasa Indonesia](id-Home) · [Tiếng Việt](vi-Home) · [ไทย](th-Home) · [বাংলা](bn-Home) · [اردو](ur-Home) · [Español (Latinoamérica)](es-419-Home) · [Português (Portugal)](pt-PT-Home) · [Bahasa Melayu](ms-Home) · [Čeština](cs-Home) · [Magyar](hu-Home) · [Română](ro-Home) · [Svenska](sv-Home) · **Ελληνικά** · [Български](bg-Home) · [Dansk](da-Home) · [Suomi](fi-Home) · [Norsk bokmål](nb-Home) · [Hrvatski](hr-Home) · [Slovenčina](sk-Home) · [Lietuvių](lt-Home) · [Slovenščina](sl-Home) · [Latviešu](lv-Home) · [Eesti](et-Home) · [Gaeilge](ga-Home)

Το Steam Idle Automation δουλεύει τη **δική σας** βιβλιοθήκη Steam: μαζεύει χρόνο παιχνιδιού, ξεκλειδώνει επιτεύγματα αν θέλετε, αποκτά δωρεάν πακέτα Steam και συλλέγει κάρτες ανταλλαγής – χωρίς να ξεκινά τα πραγματικά παιχνίδια. Το Steam βλέπει απλώς μια μικρή αόρατη βοηθητική διεργασία που «είναι» το παιχνίδι.

Σκεφτείτε το σαν έναν ευγενικό αντικαταστάτη: κάθεται στη θέση του παιχνιδιού ώστε να τρέχει το ρολόι, αλλά δεν αγγίζει ποτέ το ίδιο το παιχνίδι.

## Ποια σελίδα χρειάζομαι;

| Θέλω να … | Σελίδα |
|---|---|
| κατεβάσω και εγκαταστήσω το πρόγραμμα | [Εγκατάσταση](el-Installation) |
| ξεκινήσω για πρώτη φορά | [Πρώτα βήματα](el-Getting-Started) |
| μαζέψω χρόνο παιχνιδιού | [Χρόνος παιχνιδιού](el-Playtime) |
| ξεκλειδώσω επιτεύγματα | [Επιτεύγματα](el-Achievements) |
| αποκτήσω δωρεάν παιχνίδια και άδειες | [Free Packages](el-Free-Packages) |
| χρησιμοποιήσω κάρτες, λίστα επιθυμιών, κλειδιά, αποθηκεύσεις, χώρο στον δίσκο … | [Επιπλέον εργαλεία](el-Extra-Tools) |
| χειριστώ τον υπολογιστή από το κινητό μου | [Τηλεχειρισμός από κινητό](el-Phone-Remote) |
| δω την κατάσταση του idling στο Steam Deck μου | [Steam Deck](el-Phone-Remote#steam-deck-435) |
| ρωτήσω ή χειριστώ το πρόγραμμα από μια εφαρμογή AI (Claude, ChatGPT …) | [Βοηθοί AI (MCP)](el-AI-Assistants) |
| χρησιμοποιήσω εντολές με πληκτρολόγηση ή να το τρέξω σε διακομιστή χωρίς παράθυρο | [Γραμμή εντολών και λειτουργία διακομιστή](el-Command-Line-and-Server) |
| βρω μία ρύθμιση | [Κατάλογος ρυθμίσεων](el-Settings-Reference) |
| μάθω ποια αρχεία γράφει το πρόγραμμα | [Δεδομένα και απόρρητο](el-Data-and-Privacy) |
| λύσω ένα πρόβλημα | [Συχνές ερωτήσεις και αντιμετώπιση προβλημάτων](el-FAQ) |
| χτίσω ή αλλάξω τον κώδικα | [Οδηγός προγραμματιστή](el-Developer-Guide) |

## Ένα πρόγραμμα για τον υπολογιστή

Το Steam Idle Automation είναι **ένα πρόγραμμα** για Windows, macOS και Linux, με το ίδιο παράθυρο παντού.

**Το πρόγραμμα Flutter για τον υπολογιστή τελείωσε:** η τελευταία του έκδοση είναι η v2.2.8 και μένει διαθέσιμη σε [δική της σελίδα](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Ένα εγκατεστημένο αντίγραφο συνεχίζει να λειτουργεί αλλά δεν παίρνει άλλες ενημερώσεις. Ρυθμίσεις και πρόοδος είναι κοινές: εγκαταστήστε το πρόγραμμα από αυτή την έκδοση και συνεχίστε. Οι εφαρμογές κινητού μένουν και έρχονται με κάθε έκδοση.

## Σημαντικό

- Μόνο για τον **δικό σας** λογαριασμό Steam.
- Μην κάνετε ποτέ idle παιχνίδια με anti-cheat (CS2, Dota 2, PUBG, Rust …). Βρίσκονται από προεπιλογή στη λίστα εξαιρέσεων.
- Τα επιτεύγματα είναι **ανενεργά** από προεπιλογή.
- Το πρόγραμμα δεν χρειάζεται ποτέ τον κωδικό πρόσβασής σας στο Steam.

## Περισσότερα
- [README](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/el/README.md) – όλες οι λειτουργίες αναλυτικά
- [Λήψεις (τελευταία έκδοση)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
- [Κώδικας δεοντολογίας](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/el/CODE_OF_CONDUCT.md) · [Συνεισφορά](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/el/CONTRIBUTING.md) · [Πολιτική ασφαλείας](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/el/SECURITY.md) · [Προσβασιμότητα](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/el/ACCESSIBILITY.md) · [Υποστήριξη](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/el/SUPPORT.md)

*Αυτό το wiki βρίσκεται στο αποθετήριο, στο `docs/wiki/`, και δημοσιεύεται αυτόματα με κάθε αλλαγή. Τρέχουσα έκδοση: δείτε τις [Εκδόσεις](https://github.com/Rheinwolf/steam-idle-automation/releases).*
