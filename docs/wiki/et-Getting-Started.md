# Esimesed sammud

## Esimene käivitamine 4 sammuga

1. **Käivitage Steam** ja logige sisse.
2. **Käivitage Steam Idle Automation.** Teie konto leitakse automaatselt (`loginusers.vdf`) ja teek laaditakse Steami kohalikust vahemälust – API võtit pole vaja.
3. **Test:** klõpsake **Test (2 min)**. Steami sõprade loendis peaksite nüüd nägema „Playing Spacewar“ (AppID 480, Valve’i tasuta testmäng). Kui jah, siis kõik töötab.
4. **Käivitamine:** valige ⏱ **Mänguaeg** või 🏆 **Saavutused** ja klõpsake **▶ Käivita**.

Akna võite sulgeda igal ajal. Käivad mängud lõpetatakse puhtalt ja järgmine käivitamine jätkab sealt, kus pooleli jäi.

## Seadistusabiline: samm-sammult läbi olulisimate sätete (2.9.1)

- **Esimesel käivitamisel** küsib see ühe küsimuse korraga, üheksas lühikeses sammus: keel, Steami konto, mänguaeg, välimus, telefon, AI, pildid ja mida akna sulgemine teeb. Head soovitused on juba valitud või märgitud „soovitatav“.
- **Midagi pole kohustuslik:** „Jäta vahele“ sulgeb selle igal ajal ja kõike saab hiljem sätetes muuta. Neid, kes programmi juba kasutavad, ei tülitata. Selle leiate igal ajal uuesti sätetest jaotisest „Üldine“.

## Vahekaardid

| Vahekaart | Mis seal on |
|---|---|
| 📊 Ülevaade | mänguaja ja saavutuste loendid, edenemine, järelejäänud aeg, käivitamine/peatamine |
| 🎁 Tasuta paketid | tasuta pakettide otsing ja lunastamine, soovinimekiri, tootekoodid |
| ⚙ Sätted | kõik seatav, lisaks tööriistad (salvestused, kettaruum, kollektsioonid …) |
| 📜 Logi | mida programm parajasti teeb, logifail, logi piirid |

## API võtmega või ilma?

| | ilma võtmeta (kohalik) | võtmega *(soovitatav)* |
|---|---|---|
| Installimine | pole | tasuta võti, 1 minut |
| Privaatne profiil | töötab | *Mängu üksikasjad* peavad olema avalikud |
| Mänguajad | need, mis on selles arvutis sünkroonitud | täpsed mänguajad pilvest kõigist arvutitest |
| Saavutuste arvud | ainult mängud, mis on Steami vahemälus | iga mäng, kohe |
| Idlemine / avamine | sama | sama |

**Võtme hankimine:** avage <https://steamcommunity.com/dev/apikey>, logige sisse, tippige domeeniks `localhost`, märkige ruut ja klõpsake **Register**. Kopeerige 32-märgiline võti kohta *Sätted → API võti* ja klõpsake **Salvesta**. Teie 17-kohaline SteamID64 täidetakse ise.

> 🔐 Hoidke võtit nagu parooli: ärge postitage seda kunagi vestlusse ega ekraanipildile.

## Head esimesed sätted

- **Sihtmänguaeg:** mitme tunnini iga mäng peaks jõudma (nt 26). Mängud, mis on juba üle selle, jäetakse vahele.
- **Mänge korraga:** kuni 30 (Steam lubab konto kohta 32; programm hoiab 2 teile vabana).
- **Välistusloend:** jätke pettusevastase kaitsega mängud sinna sisse.

Iga välja üksikasjad: [Sätete ülevaade](et-Settings-Reference).

## Elav sõlm ülevaates (4.0.0)

- **Üks pilk ütleb, mis käib:** iga käiv mäng on valguspunkt, mis rändab mööda terastraate, oranž tundide ja sinine saavutuste jaoks. Roheline punkt on teel, kui lisatakse tasuta pakette. Kuni midagi käib, õõtsub ruumis ka sõlm ise; kui midagi ei käi, seisab see paigal nagu külm teras ega kuluta arvutusvõimsust.
- **Uudised valgusena:** iga uus saavutus saadab sinise valgusrõnga üks kord läbi kogu sõlme, iga uus tasuta pakett rohelise.
- **Teie valik:** sätete jaotises „Kujundus“ saab sõlme panna liikuma, paigal seisma või välja lülitada. Väikeses aknas kolib see paanile „Mis käib“, nii et loend ei kaota ühtki rida.

## Uus aken töötab sujuvalt (2.0.7)

- **Kujundused ja lehed:** uus kujundus ei hanguta enam akent. Mida te näete, muutub kohe, ülejäänu järgneb. Lehed ja menüüd avanevad aeglase animatsioonita ning suured sätete rühmad ehitatakse jupikaupa üles.
- **Jooksev valgus:** aeglane komeet libiseb nüüd ühtlaselt, mitte ei liigu jõnksudega.
- **Loendid:** kõik käivad mängud on rohelised. Klõps tühjal kohal eemaldab märgistuse ja märgistus jääb oma mängu juurde, kui loend lüheneb või pikeneb. Enter avab märgitud mängu, mängu menüü ütleb, kui litsents puudub, ja AppID kopeerimist kinnitatakse.
