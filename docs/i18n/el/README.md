<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 παιχνίδια ταυτόχρονα. Μηδέν κόπος." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · **Ελληνικά** · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Μαζέψτε χρόνο παιχνιδιού χωρίς να παίζετε

Αυτό το πρόγραμμα μαζεύει χρόνο παιχνιδιού για τα παιχνίδια σας στο Steam, **έως 32 ταυτόχρονα και χωρίς να ξεκινά ούτε ένα από αυτά**. Πατάτε Έναρξη, πάτε για καφέ, και η βιβλιοθήκη σας βγάζει τη δουλειά μόνη της.

Μαζί έρχονται επιτεύγματα, δωρεάν παιχνίδια, κάρτες ανταλλαγής, στατιστικά και μια εφαρμογή για το κινητό σας. Όλα ζουν σε ένα κανονικό παράθυρο: χωρίς τερματικό, χωρίς αρχεία ρυθμίσεων, χωρίς πτυχίο πληροφορικής.

**[⬇️ Λήψη](#λήψη)** · **[🚀 Πρώτα βήματα](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Διαβάστε το μία φορά πριν ξεκινήσετε**
>
> **Ποιος το έφτιαξε.** Όλον τον κώδικα τον γράφει μια AI (Claude), ούτε μία γραμμή δεν είναι δική μου. Οι ιδέες, οι λειτουργίες, ο σχεδιασμός και οι δοκιμές είναι δικά μου. Δεν ξέρω προγραμματισμό, και παρ’ όλα αυτά το απολαμβάνω αφάνταστα. Το λέω ανοιχτά, για να αποφασίσετε εσείς αν εμπιστεύεστε το πρόγραμμα. Όλος ο πηγαίος κώδικας είναι εδώ και μπορεί να τον ελέγξει οποιοσδήποτε.
>
> **Γιατί υπάρχει.** Πολλά παρόμοια εργαλεία είναι κυρίως κείμενο, τερματικό και αρχεία ρυθμίσεων. Ήθελα ένα περιβάλλον που το καταλαβαίνουν όλοι αμέσως, με τηλεχειρισμό από το κινητό και ό,τι πάει μαζί του.
>
> **Τι γνώμη έχει το Steam.** Καθόλου καλή. Η ενότητα 4 της [Συμφωνίας Συνδρομητή Steam](https://store.steampowered.com/subscriber_agreement/) απαγορεύει τα αυτοματοποιημένα προγράμματα και αναφέρει ως παράδειγμα τον ψεύτικο χρόνο παιχνιδιού. Η Valve μπορεί λοιπόν να περιορίσει ή να κλείσει έναν λογαριασμό, ακόμη και χωρίς προειδοποίηση. Και μεμονωμένα παιχνίδια μπορεί να έχουν δικούς τους κανόνες. Χρησιμοποιήστε λοιπόν το πρόγραμμα μόνο με τον **δικό σας** λογαριασμό και **ποτέ με παιχνίδια που έχουν προστασία anti-cheat**: εκεί μπορεί να οδηγήσει σε αποκλεισμό. Το ξεκλείδωμα επιτευγμάτων είναι ανενεργό από προεπιλογή.
>
> **Ευθύνη και άδεια.** Χρησιμοποιείτε το πρόγραμμα με δική σας ευθύνη, δεν υπάρχει εγγύηση. Ο πηγαίος κώδικας έχει [άδεια MIT](../../../LICENSE): μπορείτε να τον χρησιμοποιείτε, να τον αλλάζετε και να τον μοιράζεστε όσο το κείμενο της άδειας μένει μαζί του. Το έτοιμο πρόγραμμα υπολογιστή έχει άδεια GPLv3 λόγω της βιβλιοθήκης παραθύρων που περιέχει. Αυτό το έργο δεν συνδέεται με τη Valve Corporation. Το Steam και το λογότυπο Steam είναι εμπορικά σήματα της Valve Corporation.
>
> **Κάθε βοήθεια είναι ευπρόσδεκτη.** Επειδή δεν ξέρω προγραμματισμό, κάθε υπόδειξη μετρά διπλά: ένα σφάλμα, μια ιδέα ή μια αδέξια πρόταση, γιατί και τις μεταφράσεις τις γράφει η AI. Όλοι οι τρόποι είναι στην ενότητα [Κοινότητα](#κοινότητα).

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

## Λήψη

| Η συσκευή σας | Αυτό το αρχείο από τη [σελίδα εκδόσεων](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Μετά ξεκινήστε το Steam, ανοίξτε το πρόγραμμα και πατήστε **Δοκιμή (2 λεπτά)**. Αν το Steam δείχνει ένα παιχνίδι που τρέχει, όλα λειτουργούν, και το **▶ Έναρξη** κάνει τα υπόλοιπα. Το πρόγραμμα δεν ζητά ποτέ τον κωδικό πρόσβασής σας στο Steam.

📖 [Εγκατάσταση](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Installation)

# Τι μπορεί

<sub>Τα παιχνίδια, τα ονόματα και οι αριθμοί σε όλες τις εικόνες είναι επινοημένα.</sub>

## ⏱ Χρόνος παιχνιδιού

Εσείς ορίζετε τον στόχο, το πρόγραμμα δουλεύει τη λίστα: σταθερές ώρες, ο συνηθισμένος χρόνος για να τελειώσει ένα παιχνίδι, ή μέχρι να αξίζει την τιμή του. Αν ξεκινήσετε εσείς ένα παιχνίδι, κάνει χώρο.

<img src="../../screenshots/el/playtime.webp" alt="Χρόνος παιχνιδιού" width="100%">

📖 [Χρόνος παιχνιδιού](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Playtime)

## 🏆 Επιτεύγματα

Δείτε τι λείπει ακόμη από κάθε παιχνίδι, και ξεκλειδώστε το αν θέλετε. Τον ρυθμό και τη σειρά τα αποφασίζετε εσείς, αν θέλετε τόσο χαλαρά όσο οι πραγματικοί παίκτες αντί για όλα μέσα σε ένα δευτερόλεπτο.

<img src="../../screenshots/el/achievements.webp" alt="Επιτεύγματα" width="100%">

📖 [Επιτεύγματα](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Achievements)

## 🎁 Δωρεάν παιχνίδια και κάρτες ανταλλαγής

Βρίσκει δωρεάν πακέτα του Steam και τα αποκτά στο παρασκήνιο, μέσα στο όριο του Steam. Σας λέει για δωρεάν παιχνίδια στα Epic, GOG και Prime, και στην πορεία μαζεύει κάρτες ανταλλαγής, αν θέλετε.

<img src="../../screenshots/el/free-packages.webp" alt="Δωρεάν παιχνίδια και κάρτες ανταλλαγής" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Free-Packages)

## 📚 Στοίβα της ντροπής

Όλα όσα αγοράσατε και δεν αγγίξατε ποτέ, με τον χρόνο που θα θέλατε για να τα τελειώσετε. Μετρούν μόνο πραγματικές ώρες, το idling αφαιρείται. Το να κοροϊδεύετε τον εαυτό σας θα ήταν έτσι κι αλλιώς ανόητο.

<img src="../../screenshots/el/library.webp" alt="Στοίβα της ντροπής" width="100%">

## 🎲 Βραδιά παιχνιδιού

Σημειώστε ποιοι παίζουν απόψε και βλέπετε ποια παιχνίδια έχετε όλοι, σε ποιον λείπει τι και πόσο κοστίζει. Αν δεν συμφωνείτε, το πρόγραμμα ρίχνει κλήρο.

<img src="../../screenshots/el/friends.webp" alt="Βραδιά παιχνιδιού" width="100%">

## 📊 Στατιστικά

Ο συνολικός χρόνος παιχνιδιού σας, η κατάταξή σας και η μέρα που φτάνετε το επόμενο ορόσημο. Από εδώ ανοίγετε επίσης την ανασκόπηση της χρονιάς, το ημερολόγιο παιχνιδιού, τα DLC που λείπουν και πάνω από δώδεκα ακόμη εργαλεία.

<img src="../../screenshots/el/statistics.webp" alt="Στατιστικά" width="100%">

📖 [Επιπλέον εργαλεία](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Extra-Tools)

## 📱 Εφαρμογή Android

Δείτε και χειριστείτε τα όλα από τον καναπέ, στο σπίτι και εκτός σπιτιού, κρυπτογραφημένα και χωρίς λογαριασμό. Με widget, ειδοποιήσεις και την ανασκόπηση της χρονιάς· μπορεί να ενημερώνεται μόνη της.

<img src="../../screenshots/el/android.webp" alt="Εφαρμογή Android" width="100%">

📖 [Τηλεχειρισμός από κινητό](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Phone-Remote)

## 🍏 iPhone, iPad και Mac

**iPhone και iPad:** μια δική τους εφαρμογή με τη γυάλινη όψη της Apple και όλα όσα δείχνει η εφαρμογή Android, συν Siri και Live Activities. Δεν είναι στο App Store. Την εγκαθιστάτε με το [Sideloadly](https://sideloadly.io/) και το δωρεάν Apple ID σας· η Apple την αφήνει τότε να τρέχει 7 μέρες κάθε φορά, και το Sideloadly την ανανεώνει από τον υπολογιστή. Widget και πραγματικές ειδοποιήσεις push συνήθως μένουν ανενεργά με δωρεάν Apple ID.

<img src="../../screenshots/el/iphone.webp" alt="iPhone, iPad και Mac" width="100%">

**Mac:** το ίδιο πρόγραμμα όπως στα Windows, για Mac με Apple Silicon. Στην πρώτη έναρξη κάντε μία φορά δεξί κλικ και επιλέξτε **Άνοιγμα**, επειδή η Apple δεν γνωρίζει την εφαρμογή. Σε Mac το Steam δεν αποκαλύπτει ποιο παιχνίδι παίζετε εσείς, οπότε εκεί λείπουν οι λειτουργίες που το περιμένουν.

## 🧭 Επέκταση προγράμματος περιήγησης

Δείχνει κατευθείαν στις σελίδες του Steam πού βρίσκεται ένα παιχνίδι, τι αξίζει και αν τρέχει. Από εκεί μπορείτε και να το ξεκινήσετε ή να το σταματήσετε.

<img src="../../screenshots/el/browser.webp" alt="Επέκταση προγράμματος περιήγησης" width="100%">

## 🤖 Βοηθοί AI

Ρωτήστε το Claude, το ChatGPT ή άλλους: «Πού βρίσκεται η βιβλιοθήκη μου;» Διαβάζουν μόνο αφού το ενεργοποιήσετε, και χειρίζονται μόνο μετά από ένα δεύτερο ναι.

<img src="../../screenshots/el/assistants.webp" alt="Βοηθοί AI" width="100%">

📖 [Βοηθοί AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-AI-Assistants) · [Γραμμή εντολών και λειτουργία διακομιστή](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Command-Line-and-Server)

## 🎨 Εμφάνιση

Δέκα σχεδιασμοί ή δικά σας χρώματα, πάνω από 1.800 γραμματοσειρές, 41 γλώσσες και 3 διάλεκτοι. Μαζί και τα κάτω γερμανικά, επειδή μπορούσαμε.

<img src="../../screenshots/el/designs.webp" alt="Εμφάνιση" width="100%">

## 🔑 Χρειάζομαι κλειδί API;

Όχι. Χωρίς κλειδί το πρόγραμμα διαβάζει τη βιβλιοθήκη σας κατευθείαν από το Steam. Με το [δωρεάν κλειδί](https://steamcommunity.com/dev/apikey) γνωρίζει και τις ώρες από τις άλλες συσκευές σας, αν οι λεπτομέρειες παιχνιδιών σας είναι δημόσιες.

📖 [Με ή χωρίς κλειδί API;](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Getting-Started#με-ή-χωρίς-κλειδί-api) · [Δεδομένα και απόρρητο](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Data-and-Privacy)

# Πώς ξεκίνησαν όλα

Η πρώτη έκδοση ήταν ακριβώς μία γραμμή κειμένου. Αυτό έγινε στις 13 Δεκεμβρίου 2026.

**0.0.6 · Το πρώτο κανονικό παράθυρο** · 13 Δεκεμβρίου 2026

<img src="../../history/v0.0.6.webp" alt="Το πρώτο κανονικό παράθυρο" width="100%">

**0.6.5 · Η εφαρμογή κινητού** · 19 Δεκεμβρίου 2026

<img src="../../history/v0.6.5.webp" alt="Η εφαρμογή κινητού" width="100%">

**1.5.8 · Το νέο παράθυρο** · 22 Δεκεμβρίου 2026

<img src="../../history/v1.5.8.webp" alt="Το νέο παράθυρο" width="100%">

**3.6.8 · Μπαίνει και ο διακομιστής Discord** · 31 Δεκεμβρίου 2026

<img src="../../history/v3.6.8.webp" alt="Μπαίνει και ο διακομιστής Discord" width="100%">

**📜 [Όλη η ιστορία με όλες τις μεγάλες ενημερώσεις και εικόνες](HISTORY.md)** · [Χάρτης πορείας](ROADMAP.md) · [Αρχείο αλλαγών](CHANGELOG.md)

# Κοινότητα

**[💬 Μπείτε στον διακομιστή Discord](https://discord.gg/tMVYPW7TgJ)**: φόρουμ για ερωτήσεις, σφάλματα και επιθυμίες, και κάθε ενημέρωση στη γλώσσα σας.

| 🐞 [Αναφορά σφάλματος](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Πρόταση ιδέας](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Διόρθωση μετάφρασης](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Έναρξη συζήτησης](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Συχνές ερωτήσεις και επίλυση προβλημάτων](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-FAQ) | 🆘 [Βοήθεια και επικοινωνία](SUPPORT.md) |

Ισχύει ο [κώδικας συμπεριφοράς](CODE_OF_CONDUCT.md). Με δυο λόγια: να είστε καλοί.

# Για προγραμματιστές

| 🛠️ [Συνεισφορά](CONTRIBUTING.md) | 📘 [Οδηγός προγραμματιστή](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Developer-Guide) | 🔌 [API τηλεχειρισμού](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API προγράμματος περιήγησης](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Πολιτική ασφαλείας](SECURITY.md) |
| ✍️ [Πολιτική υπογραφής κώδικα](CODE_SIGNING.md) | ♿ [Προσβασιμότητα](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/el-Home) |

# Άδεια

[MIT](../../../LICENSE) – οι μεταφράσεις αυτής της σελίδας υπάρχουν για ευκολία· υπερισχύει η αγγλική έκδοση.

Το πακεταρισμένο πρόγραμμα Python περιέχει επίσης PySide6 (LGPLv3) και PySide6-Fluent-Widgets (GPLv3) και γι’ αυτό διανέμεται με τους όρους της GPLv3. Ο πηγαίος κώδικας σε αυτό το αποθετήριο μένει MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
