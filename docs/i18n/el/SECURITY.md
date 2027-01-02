# Πολιτική ασφαλείας

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · **Ελληνικά** · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Αυτή είναι μετάφραση. Υπερισχύει η αγγλική έκδοση.

## Υποστηριζόμενες εκδόσεις
Διορθώσεις ασφαλείας παίρνει μόνο η **τελευταία έκδοση**. Ενημερώστε πριν από μια αναφορά – το πρόγραμμα υπολογιστή και η εφαρμογή κινητού αναζητούν μόνα τους ενημερώσεις.

| Έκδοση | Υποστηρίζεται |
|---|---|
| Τελευταία έκδοση 3.x | ✅ |
| Παλιότερες εκδόσεις | ❌ |

## Αναφορά ευπάθειας
**Μην ανοίγετε δημόσιο issue για προβλήματα ασφαλείας.**

1. Πηγαίνετε στην [καρτέλα Security](https://github.com/Rheinwolf/steam-idle-automation/security) και πατήστε **Report a vulnerability** (ιδιωτική αναφορά, τη βλέπει μόνο ο συντηρητής).
2. Περιγράψτε τι επηρεάζεται (πρόγραμμα, έκδοση, σύστημα), πώς αναπαράγεται και τι θα μπορούσε να κάνει ένας επιτιθέμενος.
3. Μη συμπεριλάβετε ποτέ το πραγματικό σας κλειδί API, cookie του Steam ή κωδικούς πρόσβασης.

## Τι γίνεται μετά
- Παίρνετε μια πρώτη απάντηση μέσα σε **7 μέρες**.
- Τα επιβεβαιωμένα προβλήματα διορθώνονται σε νέα έκδοση το συντομότερο δυνατό· πρώτα τα σοβαρά.
- Αν θέλετε, αναφέρεστε στο αρχείο αλλαγών.
- Δώστε μας λογικό χρόνο να διορθώσουμε το πρόβλημα πριν μιλήσετε δημόσια για αυτό.

## Ιδιαίτερα ευαίσθητα σημεία
- **Cookie σύνδεσης Steam** για τα Free Packages (αποθηκευμένα στη Διαχείριση διαπιστευτηρίων των Windows).
- **Κλειδί Steam Web API** στο `config.json`.
- **Τηλεχειρισμός από κινητό:** τοπικός διακομιστής ιστού, κωδικός σύζευξης, πιστοποιητικό TLS και καρφίτσωμά του.
- **Διεργασίες** που φορτώνουν το `steam_api64.dll` / `steamclient64.dll`.
- **Έλεγχος ενημερώσεων και προγράμματα εγκατάστασης.**

## Εκτός πεδίου
- Προβλήματα που προϋποθέτουν κάποιον που ελέγχει ήδη τον υπολογιστή ή τον λογαριασμό σας Windows.
- Κανόνες ή όρια του ίδιου του Steam (για παράδειγμα το όριο δωρεάν αδειών).
- Σφάλματα στο Steam, στα Windows ή σε άλλο λογισμικό που δεν διανέμουμε εμείς.
