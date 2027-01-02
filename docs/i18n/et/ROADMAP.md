# Teekaart

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · **Eesti** · [Gaeilge](../ga/ROADMAP.md)

[← Tagasi avalehele](README.md)

Iga versioon koos sellega, mida see tõi. Üksikasjad on [muudatuste logis](CHANGELOG.md).

| Versioon | Sisu | Olek |
|---|---|---|
| 0.0.1 | Esimene commit: hoidla koos README-ga | ✅ |
| 0.0.2 | Projekti karkass, litsents, dokumentatsioon, tõlked | ✅ |
| 0.0.3 | Parandus: väljalaske töövoog SHA-256 hoidla jaoks | ✅ |
| 0.0.4 | Taustaprotsess (`steam_api64.dll` läbi `ctypes`, mitu SDK versiooni, saavutused valikulised) | ✅ |
| 0.0.5 | Tkinteri kasutajaliides, teegi laadimine, filtrid, järjekord, edenemisfail, `start.bat` | ✅ |
| 0.0.6 | Moodne tume kasutajaliides reaalajas ülevaatega: käivad mängud, jäänud aeg, edenemisribad | ✅ |
| 0.0.7 | Sihtmänguaeg: iga mäng käib ainult napilt üle sihi, lühimad enne | ✅ |
| 0.0.8 | Režiim „Ainult saavutused“: saavutuste avamine ilma mänguaega idlemata | ✅ |
| 0.0.9 | Kogu teek: tasuta litsentsid, installitud rakendused/tööriistad, oma AppID-d, filtrid, kogu teegi edenemine | ✅ |
| 0.1.0 | Täielik kohalik Steami teek (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automaatne `steam_api64.dll`, kaasaskantav ja installiprogrammi `.exe` | ✅ |
| 0.1.1 | Parandus: Windowsi väljalaske suitsutest GitHub Actionsis | ✅ |
| 0.1.2 | Parandus: saavutused Steam SDK 1.35–1.49 DLL-idega (läbi ISteamClienti) | ✅ |
| 0.1.3 | Saavutuste tempo (suurim arv mängu kohta + viivitus sekundites) ja valitav ühine andmekaust (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Täielik saavutuste ülevaade (`unlocked / total`, edenemisribad, lõpetamata ja valmis mängud, värskendused reaalajas) | ✅ |
| 0.1.5 | Käivitusnupp, mis teab praegust režiimi, saavutuste tempo eelvaade | ✅ |
| 0.1.6 | Saavutustel eraldi samaaegsus (`Games at once`, vaikimisi 1), mänguaja idlemisest sõltumatu | ✅ |
| 0.1.7 | Valikuline API võti (kohene kohaliku Steami kliendi režiim + plusside ja miinuste võrdlus, hübriidne API-režiim jääb aktiivseks) | ✅ |
| 0.1.8 | Steami jääkide automaatne koristus (tühi varjundite vahemälu ja desinstallitud mängude orvuks jäänud registrikirjed), vihje kasutajaliideses ja Steami taaskäivitus ühe klõpsuga | ✅ |
| 0.1.9 | **🎁 Tasuta paketid ja automaatne töövoog:** põhjalik tasuta pakettide otsing ja filtrid (KÕIK / ilma demodeta / saavutused / SteamDB import) → lunasta (50/h taustal) → laadi uuesti → saavutused → mänguaeg | ✅ |
| 0.2.0 | **🎁 Tasuta pakettide reaalajas ülevaade ja järjestus saavutuste arvu järgi:** värvikoodidega 6-veeruline reaalajas tabel, järjestus `🏆 Most Achievements first`, CookieJari seansi parandus, `✔ Test session` ja usaldusväärne 50/h puhkeaja tuvastus | ✅ |
| 0.2.1 | **🎁 Tasuta paketid ülevaates, sätete korrastus ja puhkeaja automaatproov:** kompaktne tasuta pakettide vaade ülevaates (`⏱` / `🏆` / `🎁`), seansi ja töövoo sätted viidud sätetesse, seadistatav 60 s puhkeaja automaatproov ja kadudeta taaskäivitus algusest | ✅ |
| 0.2.2 | **Ühine 32 koha varu, sõltumatu käivitamine/peatamine, `0 = off` / lõputu režiim ning KÕIGI tasuta pakettide reaalajas voog + vahemälu:** sõltumatud mänguaja / saavutuste / tasuta pakettide käitused `32/32` hoiatusega, eemaldatud vana saavutuste märkeruut lisade alt, reaalajas voogesitus ja kettavahemälu `free_cache.json` KÕIGI tasuta pakettide jaoks ilma `x/50` piiranguta | ✅ |
| 0.2.3 | **Õppiv jäänud aja hinnang kõigis 3 režiimis (`eta_stats.json`):** kestus ning lõpu kuupäev/kellaaeg mänguajale, saavutustele ja tasuta pakettidele (purskekaitsega mitmepäevase rütmi õppimine, mis ajaga täpsemaks läheb) + skannimise jäänud aeg reaalajas | ✅ |
| 0.2.4 | **Virtualiseeritud kogu kataloogi tabelid (`VirtualTable`, 60 FPS enam kui 66 000 rea juures):** eemaldatud 450 rea kuvapiirang, nii et kerida saab iga laaditud tasuta paketini, `#` koha veeru ja reaalajas vahemiku näiduga (`Rows 1–18 of 66,122`), lisaks virtualiseeritud mänguaja/saavutuste tabelid ja vahemällu pandud `packageinfo.vdf` otsing | ✅ |
| 0.2.5 | **Automaatne värskendus (käivitamisel ja töö ajal) + ooterežiim / valvurirežiim:** värskendab teeki alati käivitamisel, regulaarselt töö ajal (seadistatav, vaikimisi 3 min) ja automaatselt, kui tasuta paketid uusi mänge lunastavad – lõpetanud mänguaja/saavutuste käitused jäävad olekusse **⏸ Ooterežiim** ja ootavad uusi mänge, kuni ise peatate | ✅ |
| 0.2.6 | **Vastupidav 100% tasuta pakettide skanner:** kannatlik automaatne jätkamine pärast `HTTP 429` reaalajas pöördloenduse ja kohanduva tempoga, automaatsed kordused `5xx` / ajalõppude / `IncompleteRead` ja kataloogi keskel olevate tühjade lehtede korral, nii et 10 000–66 000+ kirje skannimised jõuavad 100%-ni ega peatu liiga vara | ✅ |
| 0.2.7 | **Rea esiletõst + Steami lingid topeltklõpsuga, taustaprotsessi UTF-8 parandus ja kindel 100% skannimine:** klõps mis tahes real tõstab selle kõigis veergudes esile ja topeltklõps (`Enter`) avab selle Steami poelehe; parandatud `cp1252` krahh Unicode’iga saavutuste nimede korral; kindel `Released_DESC` kataloogi skannimine (ilma ~30% asjakohasuse duplikaatideta) + mittesegav hoiatus seansi öise aegumise eest | ✅ |
| 0.2.8 | **Sisseehitatud sisselogimine Steami minibrauseris ja automaatne 24 h seansi uuendamine (`steam_login.py`):** ühe klõpsu `🌐 Steam Login` raamita aken (Edge/Chrome/Brave) püüab ja kontrollib `sessionid` + `steamLoginSecure` automaatselt ilma F12 arendajatööriistadeta, lisaks vaikne 24 h küpsiste uuendamine taustal, kui „Remember me“ on sisse lülitatud | ✅ |
| 0.2.9 | **Minibrauseri parandus Windows 11 Edge’i taaskäivitumise jaoks:** parandab liiga varase katkestuse, mille põhjustas Edge’i ühilduvuskihi taaskäivitaja (`--edge-skip-compat-layer-relaunch`), jälgib brauseri elusolekut läbi CDP, sulgeb korralikult käsuga `Browser.close` ühegi orvuks jäänud protsessita ja suunab lehe `/account/licenses/` asemel Steami poe avalehele | ✅ |
| 0.3.0 | **Seadistatav pidev silumislogi (`debug_log.py`):** 3 valitavat logifaili taset (**Väljas** / **Ainult tähtis** / **Kõik** täieliku jäljega koos `worker --debug`, HTTP/CDP/varu/krahhi konksudega), kõik ühes pidevas failis `steam_idle.log`, taaskäivitused eraldatud tühja reaga, saladuste automaatne katmine ja kiire tööriistariba vahekaardil **📜 Logi** | ✅ |
| 0.3.1 | **Puhkeaja suhtes ohutu automaatne vahelejätmine pärast 3 korda ja klõpsatav vahele jäetute aken:** jätab üksikud lunastamatud / piirkonnalukuga tasuta paketid automaatselt vahele pärast 3 kinnitatud keeldumist, mis pole puhkeaeg (puhkeaja proovid vahelduvad, et miski kinni ei jääks), salvestab täpsed põhjused faili `claimed_free.json` ja teeb **`X skipped ↗`** sildi **Lisatud** all klõpsatavaks, koos kategooriafiltri, otsingu, Steami poe lingi ja nupuga **↻ Proovi uuesti** | ✅ |
| 0.3.2 | **Alati nähtavad, suuremad ja kontrastsed kerimisribad:** liuguril vähemalt 10% kõrgust (`virtual_table.py`), nii et 25 000–100 000+ rea loendites ei kahane see kunagi 1 px peale, kõik kerimisribad saavad püsiva ~19 px terassinise Steami stiili haardejoontega, need paigutatakse esimesena, et neid kunagi ära ei lõigataks, ja asendatakse logi vahekaardi ise peituv kerimisriba | ✅ |
| 0.3.3 | **Tasuta pakettide käsitsi vahelejätmine paremklõpsu menüüs:** paremklõps mis tahes paketi real jätab selle vahele (või võtab vahelejätmise tagasi), avab selle Steami lehe või kopeerib AppID/SubID — kehtib kohe ka puhkeaja ajal ja ilmub nimega **👤 Käsitsi vahele jäetud** klõpsatavas aknas **`X skipped ↗`** | ✅ |
| 0.3.4 | **Juhuslik kontrollproov kogu kataloogist 3+ blokeeritud paketi kogumike vastu:** enne kui 3 järjestikust `HTTP 500` kuulutatakse puhkeajaks, proovib see kuni 2 värsket juhuslikku paketti kogu kataloogist — murrab ummikud puhtalt ka siis, kui üleval on 10+ järjestikust piirkonnalukuga mängu (ja juhuslikuks muutuvad ka puhkeaja proovid) | ✅ |
| 0.3.5 | **Ebaõnnestunud juhuslike proovide koristus ja selgemad tabelivärvid:** ebaõnnestunud juhuslikud ja puhkeaja proovid lähevad kohe tagasi olekusse `"waiting"` oma algsel kohal (kinnijäänud rohelisi ridu pole) ja kasutajaliides uueneb võidujooksuta; soe merevaik pooleli päringutele, roheline ainult lisatud pakettidele | ✅ |
| 0.3.6 | **Seadistatav saavutuste avamise ja ülevaate järjekord (7 režiimi + segamine töö ajal):** järjekorra valik vahekaardil **🏆 Saavutused** ja sätetes (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`), järjekord sordib end töö ajal ümber | ✅ |
| 0.3.7 | **Saavutuste tabel ja järjekord klapivad 1:1, tagasi järjekorda paremklõpsuga:** juba kontrollitud nimetused, mille saavutusi server kaitseb, ilmuvad puhtalt `✔ checked (protected)` all päriselt lõpetamata mängudest allpool (käivitamisel/peatamisel ei hüppa midagi), paremklõpsuga **↻ Kontrolli saavutusi uuesti** | ✅ |
| 0.3.8 | **Stabiilne väljalase kõigile platvormidele (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 ja ARM64):** täielik macOS-i/Linuxi Steamworks (`libsteam_api.dylib` Universal2/ARM64 ja `libsteam_api.so` ELF64), Steami kaustad (ka Flatpak/Snap), macOS-i/Linuxi kasutajaliidese viimistlus, `.dmg` / `.tar.gz` / `.deb` paketid ja CI/väljalaske töövoog 4 süsteemile | ✅ |
| 0.3.9 | **Tume Windowsi tiitliriba ka fookuseta, puhtad rippmenüüd ja üksiku kirje käivitamine/lunastamine paremklõpsuga:** süsteemi enda tume Windows 10/11 DWM-i tiitliriba, mis jääb ka fookuseta tumedaks, rippmenüüdes pole enam kinnijäänud sinist tekstivalikut, ning üksiku mängu/paketi käivitamine ja lunastamine paremklõpsuga kõigis 3 režiimis (**⏱ Mänguaeg**, **🏆 Saavutused**, **🎁 Tasuta paketid**) | ✅ |
| 0.4.0 | Tasuta paketid lükkavad uued mängud töö ajal mänguaega ja saavutustesse | ✅ |
| 0.4.1 | Parandus: maksimeeritud akna sulgemine ei klõpsa enam läbi selle taga olevasse aknasse | ✅ |
| 0.4.2 | Uus väljaanne: natiivne Flutteri/Darti arvutirakendus | ✅ |
| 0.4.3 | Flutteri väljaanne: kõik Pythoni rakenduse funktsioonid, lisaks regressioonitestid | ✅ |
| 0.4.4 | Flutteri väljaanne: kõik sätted, kaanepiltide vahemälu, täielik silumislogi ja Windowsi installiprogramm | ✅ |
| 0.4.5 | Tasuta paketid: reaalajas statistika, skannimise sätted kohapeal, 8 järjestust | ✅ |
| 0.4.6 | Tasuta pakettide loend parandatud: saavutused, järjestus, pausi põhjused, nimed, AppID ja valik | ✅ |
| 0.4.7 | Flutter: sätted, mis enne ainult salvestati, töötavad nüüd päriselt, kinnitusküsimused, "Show list" ja "Test session" | ✅ |
| 0.4.8 | Flutter: paremklõpsu menüüd, täielik vahele jäetute loend, selgitused, oma andmekaust, poe skannimise järjekord | ✅ |
| 0.4.9 | Flutteri rakendus inglise ja saksa keeles koos keelevahetajaga | ✅ |
| 0.5.0 | Pythoni rakendus: tasuta pakettide loendi järjekord, oleku vahekaardid ja klõpsatavad paanid | ✅ |
| 0.5.1 | Mängud, millest Steam keeldub, jäetakse saavutuste käituses vahele | ✅ |
| 0.5.2 | Pythonil ja Flutteril eraldi installiprogrammid, õiged versioonisildid | ✅ |
| 0.5.3 | Python/Tkinterist ja Flutter/Dartist saab kaks eraldi programmi | ✅ |
| 0.5.4 | Kogu teek leitakse jälle üles (Steami uus jagatud appinfo vahemälu) | ✅ |
| 0.5.5 | Mänguaja järjekord (vähima jäänud ajaga enne) ja kindel peatumine sihi juures | ✅ |
| 0.5.6 | Üks loend käivitamise järjekorras, saavutuste vahekaardid, kaasaskantav Flutter ühe EXE-failina | ✅ |
| 0.5.7 | 📱 Kaugjuhtimine telefonist mõlemale programmile | ✅ |
| 0.5.8 | Ühine Setup mõlemale programmile; iga Setup on ühtlasi värskendaja | ✅ |
| 0.5.9 | Otsingukast igas tabeli veerus | ✅ |
| 0.6.0 | Steami tegelik tasuta litsentside piirang, HTTP 403 parandus, kõik 84 tulemuskoodi | ✅ |
| 0.6.1 | Kaasaskantavad versioonid Linuxile (AppImage) ja macOS-ile (ZIP) | ✅ |
| 0.6.2 | Olemasolevad mängud Steami kontost, kontroll enne lunastamist, eiramise/soovinimekirja filtrid | ✅ |
| 0.6.3 | Kaitstud saavutused jäetakse vahele, tagastuskaitse | ✅ |
| 0.6.4 | Steami sisselogimise küpsised hoitakse Windowsi mandaadihalduris | ✅ |
| 0.6.5 | 📱 Telefonirakendus Androidile ja iPhone’ile | ✅ |
| 0.6.6 | Tasuta paketid: ainult kingitused, demod päriselt väljas | ✅ |
| 0.6.7 | Iga mängu saavutuste vaade: üksikute saavutuste avamine või lukustamine | ✅ |
| 0.6.8 | Loomulik saavutuste avamine: levinumad enne, juhuslikud pausid | ✅ |
| 0.6.9 | Valvurirežiim: lunastab ajaliselt piiratud kingitused automaatselt | ✅ |
| 0.7.0 | Korista tasuta litsentsid | ✅ |
| 0.7.1 | Kogumiskaartide kogumine | ✅ |
| 0.7.2 | Idlemine jääb pausile, kui ise mängite | ✅ |
| 0.7.3 | Kasutab Steami enda faili steamclient64.dll | ✅ |
| 0.7.4 | Palju Steami tootekoode korraga lunastada | ✅ |
| 0.7.5 | Soovinimekiri ja pakkumiste alarm | ✅ |
| 0.7.6 | Kettaruum ja installimised | ✅ |
| 0.7.7 | Krüptitud kaugjuhtimine telefonist (TLS sertifikaadi kinnistamisega) | ✅ |
| 0.7.8 | Salvestuste haldur | ✅ |
| 0.7.9 | Käivad mängud ei näita enam praegust käitust kaks korda | ✅ |
| 0.8.0 | Valikuline teegi korrastus, nutikam tasuta litsentside koristus | ✅ |
| 0.8.1 | Nutikam mitmeastmeline jäänud aja hinnang, mis õpib teie rütmi | ✅ |
| 0.8.2 | Sertifikaadid järeleproovitud teekidest (oma krüptograafiat pole) | ✅ |
| 0.8.3 | Idlemise siht „tunnihind“ | ✅ |
| 0.8.4 | Kontrollitud värskendused, turvalisem kaugjuhtimine telefonist, koodi skannimine üle vaadatud | ✅ |
| 0.8.5 | Statistika ülevaade koos konto väärtusega | ✅ |
| 0.8.6 | Kogukonna standardid, mallid ja viki 17 keeles | ✅ |
| 0.8.7 | Täielik viki: 12 lehte 17 keeles | ✅ |
| 0.8.8 | Viki praeguseks tagasi võetud | ✅ |
| 0.8.9 | Tasuta paketid jätkavad pärast internetikatkestust | ✅ |
| 0.9.0 | Täielik viki: 12 lehte 17 keeles | ✅ |
| 0.9.1 | Automaatkäivitus koos arvutiga, jätkamine pärast taaskäivitust, telefoni võrguühenduseta alarm | ✅ |
| 0.9.2 | Põhimänguta DLC-d ja modid tuntakse ära | ✅ |
| 0.9.3 | Tasuta põhimängud enne, tasulised mängud vahele, „Retry skipped“ parandatud | ✅ |
| 0.9.4 | Kaitstud saavutuste uus proovimine, tasuta pakettide uuesti laadimise aken | ✅ |
| 0.9.5 | Tasuta pakettide vahemälu salvestatakse loetavalt (üks kirje rea kohta) | ✅ |
| 0.9.6 | Kaitstud saavutuste uus proovimine menüüst selle enda vahekaardil | ✅ |
| 0.9.7 | Ausad loendurid otsingu ajal, aknad avanevad rakenduse akna kohal | ✅ |
| 0.9.8 | Selge põhjus iga tasuta litsentsita poelehe kohta | ✅ |
| 0.9.9 | Setup sulgeb enne töötava programmi, hoiab töölaua otsetee alles, kujundus Alpha | ✅ |
| 1.0.0 | Varajane juurdepääs tuntakse ära, aktiveerimiste piirangu otsustab Steam | ✅ |
| 1.0.1 | Kujundusega Alpha Setup näitab kopeeritud failide loendit reaalajas | ✅ |
| 1.0.2 | Krahhikindel salvestamine mõlemas rakenduses, väljalaske värav | ✅ |
| 1.0.3 | Pakette lunastatakse samas järjekorras, mida loend näitab | ✅ |
| 1.0.4 | Iga väljalase ehitab täpselt selle commit’i, mis selle käivitas | ✅ |
| 1.0.5 | Steami piirangu juures enam valet teadet „seanss aegunud“ | ✅ |
| 1.0.6 | Sätete leht laiadel ekraanidel kuni kolmes veerus | ✅ |
| 1.0.7 | Kõigi kolme režiimi jäänud aeg kokku | ✅ |
| 1.0.8 | Kombineeritud siht, sihi muutmine käituse ajal | ✅ |
| 1.0.9 | Saavutuste arv nagu Steami profiilis (lülitatav) | ✅ |
| 1.1.0 | 🤖 AI-abilised (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … saavad programmi lugeda ja (soovi korral) juhtida | ✅ |
| 1.1.1 | „Connect Claude Desktop“ leiab Claude’i uue andmekausta | ✅ |
| 1.1.2 | Töötab edasi kella kõrval (salveikoon ülevaatega), jätab akna meelde | ✅ |
| 1.1.3 | Steami profiili kontroll sätetes lahti seletatud ja seda saab otsast alustada; profiili arv parandatud | ✅ |
| 1.1.4 | Jälle täielik teekaart, igast väljalaskest saab GitHubi juurutus | ✅ |
| 1.1.5 | Windowsi .exe oma alglaaduri ja failiandmetega (väljaandja Rheinwolf), vähem Defenderi valehäireid | ✅ |
| 1.1.6 | Iga väljalase saab ka oma paketi; vanad väljalasked juurutustena kirja pandud | ✅ |
| 1.1.7 | Iga JSON-fail loetav ja järjestatud A–Z / 0–∞, uued kirjed lähevad õigesse kohta | ✅ |
| 1.1.8 | Natiivsed Windows ARM64 allalaadimised mõlemale programmile (Steami taustaprotsess jääb x64) | ✅ |
| 1.1.9 | Kogu Steami kataloog vahemällu (värskenda / ehita uuesti) ja oma vahemälukaust | ✅ |
| 1.2.0 | Kataloog loetleb kõik rakendused (demod, DLC-d, modid …) koos poe üksikasjade ja statistikaaknaga | ✅ |
| 1.2.1 | Üks ühine muudatuste logi: ühised muudatused kirjas üks kord | ✅ |
| 1.2.2 | Telefoni sidumine Windowsiga krüptitud, ühekordsed koodid, arvuti leitakse uuesti, oma TOTP parool, rakenduse avakuva | ✅ |
| 1.2.3 | Flutteri parandus: vanade sätete krüptimine ei blokeeri enam faili config.json | ✅ |
| 1.2.4 | Üks animeeritud Windowsi Setup mõlemale programmile (x64/ARM64), üksikud failid ühes ZIP-is | ✅ |
| 1.2.5 | Värskendus sekunditega ilma installiprogrammita: allalaadimine taustal, üks klõps, käivad mängud käivad edasi | ✅ |
| 1.2.6 | Flutteri programm Linuxis ja macOS-is, kummalegi oma Setup: Linux (.run) ja macOS (.dmg) | ✅ |
| 1.2.7 | Steami sisselogimine elab värskendused üle, sisselogimisakna sulgemine ei ummista enam nuppu | ✅ |
| 1.2.8 | Steami profiili kontroll katab jälle kogu kataloogi (enne arvud, 429 võtab hoo maha) | ✅ |
| 1.2.9 | Steami enda steamclient64.dll on kõikjal vaikimisi (mängu DLL = silumisvalik) | ✅ |
| 1.3.0 | Iga juurutus nimetab oma versiooni, lünki enam pole | ✅ |
| 1.3.1 | Kõik vahemälud ühes SQLite’i failis (steam_cache.db), vahemälu haldus sätetes | ✅ |
| 1.3.2 | Versiooni 1.3.1 täielik Windowsi väljalase (Flutteri testid ka Windowsis) | ✅ |
| 1.3.3 | Mõlemas programmis alati uusim SQLite, versioon näha vahemälu halduses | ✅ |
| 1.3.4 | Vahemälu haldus reaalajas ja õige, tasuta pakettide vahemälus kõik liigid | ✅ |
| 1.3.5 | Windowsi Setupi eelvaade iga pull request’i jaoks (proovi enne väljalaset) | ✅ |
| 1.3.6 | Kõigi saladuste AES-256 krüptimine igas süsteemis + ülekandepakett (Argon2id) | ✅ |
| 1.3.7 | Statistika ja saavutuste redaktor (väärtuste muutmine nagu SAM-is/SGI-s, varukoopiad, 20 valikut) | ✅ |
| 1.3.8 | Idlemise ajakavad: millal iga funktsioon tohib käia (reeglid, funktsiooni kaupa, kuupäevavahemik) | ✅ |
| 1.3.9 | Salvestuskohad väljaspool Steami pilve Ludusavi andmebaasist | ✅ |
| 1.4.0 | Pythoni kasutajaliides 17 keeles, järgib süsteemi keelt | ✅ |
| 1.4.1 | Salvestuste redaktor (JSON/INI/XML/plist/SQLite/register/kuueteistkümnendvaade, varukoopia enne iga muudatust, 22 valikut) | ✅ |
| 1.4.2 | Natiivne iPhone’i rakendus Liquid Glassiga (iOS 26), uued rakenduseikoonid, 26 kujundusvalikut | ✅ |
| 1.4.3 | Flutteri kasutajaliides 17 keeles, järgib süsteemi keelt | ✅ |
| 1.4.4 | Parandus: Pythoni aken hangus käsu „Check for updates“ juures | ✅ |
| 1.4.5 | Parandus: tasuta paketid ei loetle enam ilmumata („Coming soon“) mänge | ✅ |
| 1.4.6 | Vahemälu ja Steami kataloog ühes kohas, profiili kontroll ei alga enam teegi juures otsast | ✅ |
| 1.4.7 | Oma vahekaart Salvestused: otsige kogu teegist, muutke, varundage või avage salvestusi ühe klõpsuga; paremklõps → muuda salvestust | ✅ |
| 1.4.8 | Parandus: hiireratas keris ka akna taga olevat põhiakent | ✅ |
| 1.4.9 | Poeotsingu vahekaart: kogu Steami kataloog, filtrid, valmis otsingud, olemasolevate mängude peitmine | ✅ |
| 1.5.0 | Värskendusaken näitab ühiseid muudatusi; ühe klõpsu värskendus kõigi kasutajate installidele | ✅ |
| 1.5.1 | Tasuta paketid: peen filter hinnangu, siltide ja keele järgi, mängutestid, paus, kuni mängite | ✅ |
| 1.5.2 | Idlemine jääb pausile, kui mängite teises seadmes (nt Steam Deckis) | ✅ |
| 1.5.3 | Kollektsioonid täituvad reeglite järgi ise (demod, 100%, žanr, sildid, hinnang …), eelvaate ja varukoopiaga | ✅ |
| 1.5.4 | Avamise tempo nagu läbimängimisel: järjekord ja pausid ülemaailmsetest määradest või sõbra avalikust profiilist | ✅ |
| 1.5.5 | Käsurida ja serverirežiim ilma aknata, lisaks Dockeri tõmmis koos Steamiga | ✅ |
| 1.5.6 | AI-abilised ka Flutteri programmis; päris Claude’i plugin igas väljalaskes; ühendamisaken tuledega | ✅ |
| 1.5.7 | Salvestused selges keeles, petukoodide menüü 20 mängule, modid nende endi GitHubi hoidlast (ainult võrguühenduseta mängud) | ✅ |
| 1.5.8 | Uus Pythoni aken (Qt) kujunduste, jooksva valguse ja sujuva kerimisega; klassikaline aken jääb saadavale | ✅ |
| 1.5.9 | Vahetage oma Steami kontode vahel paroolita; igal kontol oma loendid ja sätted | ✅ |
| 1.6.0 | Üks animeeritud Setup Linuxile: mõlemad programmid, x86_64 ja ARM64 ühes failis | ✅ |
| 1.6.1 | Kogumiskaardid, inventar ja kogukonna turg ühes aknas: hinnad, kalliskivide väärtused, puuduvad kaardid, müük ainult teie jah-sõnaga | ✅ |
| 1.6.2 | Steami sündmuste abiline: mida allahindlus tasuta annab, mis on veel tegemata, kuupäevad ja meeldetuletused; avastusjärjekord soovi korral | ✅ |
| 1.6.3 | Ekraanipiltide haldus (varundamine, taastamine, eksport, lisamine) ja Töökoja failid, ka desinstallitud mängude jäägid | ✅ |
| 1.6.4 | Idlemise siht „nii kaua, kui inimestel mängu läbimiseks kulub“ (IGDB või teie enda ajad) koos teegi veeruga | ✅ |
| 1.6.5 | Kiireimad 100% teie teegis, juhendite otsing iga saavutuse jaoks, graafik teie avamistest ajas | ✅ |
| 1.6.6 | Kasuta saavutuste vabu kohti mänguajaks | ✅ |
| 1.6.7 | Flutteri programm: kohe pärast värskendust kasutatav, käivad mängud jäävad nähtavaks, aken avaneb õigel monitoril | ✅ |
| 1.6.8 | Puuduvad mängupildid täidetakse Steamist ja SteamGridDB-st, pildid Pythoni teegiloendis | ✅ |
| 1.6.9 | Steami pere: laenatud mängud koos omanikuga ja ettevaatlikud reeglid nende idlemiseks | ✅ |
| 1.7.0 | Kõik uued funktsioonid koos testitud: ühised kohad, väikesed aknad ja üle jäänud saksakeelsed tekstid parandatud | ✅ |
| 1.7.1 | Värskendusaken kogu muudatuste logiga teie keeles; pooleli väljalasked jäetakse vahele | ✅ |
| 1.7.2 | Uus aken: sujuv kerimine, ootamiseta filtrid, pildid loetakse ette; mängud käivad aknavahetuse ajal edasi | ✅ |
| 1.7.3 | Setup värskendab mängude käimise ajal | ✅ |
| 1.7.4 | Soovi korral kogu Steami poe pildid ette laaditud: enne mõõdetakse suurus, paus ja jätkamine | ✅ |
| 1.7.5 | Litsentsita mängud loevad kontrollituks ega jää igavesti tegemata | ✅ |
| 1.7.6 | Reanumbrid iga mänguloendi vasakus servas, ainult kerimise abiks | ✅ |
| 1.7.7 | Automaatsed värskendused: väljas, ainult laadimine või ise installimine, oma otsinguaegadega ja Windowsi küsimuseta | ✅ |
| 1.7.8 | Poe pildid laadivad jälle, pärast seda kui Steam kolis oma pildiserverit, ja vead nimetavad tegelikku põhjust | ✅ |
| 1.7.9 | Uus aken on korras ja kompaktne: oma menüükirjed, keskele seatud sätted, suum loenditele ja aknale | ✅ |
| 1.8.0 | Automaatsed värskendused ei oota enam tasuta pakette; need jätkavad pärast sealt, kus pooleli jäid | ✅ |
| 1.8.1 | Tasuta paketid jätkavad pärast värskendust ka siis, kui Steami sisselogimine pole salvestatud | ✅ |
| 1.8.2 | Mänguaega arvestatakse üks kord: õiged tunnid pärast värskendust, peatamist või pausi | ✅ |
| 1.8.3 | Kõik kaustad ühes ülevaates: viige igaüks omaette kohta, turvaliselt kopeeritud ja võrreldud | ✅ |
| 1.8.4 | Uued tasuta paketid saabuvad Steami muudatuste loendist reaalajas ja lähevad järjekorra algusesse | ✅ |
| 1.8.5 | Värskendustest võib teatada tõuketeade, neid ei pea otsima; kindel otsinguaeg on kadunud | ✅ |
| 1.8.6 | Pärast värskendust tuleb aken tagasi maksimeeritult ja oma monitorile, ka siis, kui see oli minimeeritud | ✅ |
| 1.8.7 | Ikoon kella kõrval on olemas nii kaua, kui programm töötab | ✅ |
| 1.8.8 | Tõuketeated telefoni, ka siis, kui telefonirakendus on suletud, lisaks alarm, kui arvuti vait jääb | ✅ |
| 1.8.9 | Kaarditurg: kõrgeim ostupakkumine, uued hinnad enda pakkumistele, kaardipakkide valmistamine ja avamine, kogukonna sisselogimine parandatud | ✅ |
| 1.9.0 | Läbimisaeg, Steam Deck ja ProtonDB poeotsingus ja kollektsioonireeglites, mallid „Meisterdatud“ ja „Pooleli jäetud“ | ✅ |
| 1.9.1 | Märgid näitavad, millised puuduvad kaardid on SteamCardExchange’i botil laos, koos lingiga (vahetuspakkumisi ei saadeta) | ✅ |
| 1.9.2 | Steam Deck: Decky plugin näitab mängurežiimis idlemise olekut ning käivitab või peatab arvuti | ✅ |
| 1.9.3 | Inventar põhilehena: filtreerige, kaitske ja müüge kõik, mida kunagi ei kasuta | ✅ |
| 1.9.4 | Komistustraat: rakendus märkab ise, kui Steam ei lisa mänguaega või näitab teisi tunde | ✅ |
| 1.9.5 | Kohakütt statistika lehel: kogu mänguaeg, reaalajas pöördloendus järgmise eesmärgini, oma tiitel | ✅ |
| 1.9.6 | Igal hommikul aruanne telefonis: tunnid, uued tasuta mängud, saavutused ja vead eilsest alates | ✅ |
| 1.9.7 | Üks nupp peatab kõik, teine sulgeb ka programmi lõplikult | ✅ |
| 1.9.8 | Aasta ülevaade: teie arvuti isikutoimik tundide, vahetuste ja soovituskirjaga, ainult kirja pandud andmetest | ✅ |
| 1.9.9 | Teade, kui käivitate ise 33. mängu; idlev mäng võib ruumi teha | ✅ |
| 2.0.0 | Steami sisselogimine uueneb õigel ajal ise; kui see siiski aegub, ootavad ainult tasuta paketid | ✅ |
| 2.0.1 | Kohakütt ka klassikalises aknas, üks kogu mänguaeg kõikjal, Steami piirang teie keeles lahti seletatud | ✅ |
| 2.0.2 | Palju vähem mälu: Steami kataloog on RAM-is ainult üks kord või soovi korral ainult selle aktiivne osa | ✅ |
| 2.0.3 | Logige Steami sisse telefonist: üks puudutus avab Steami rakenduse, tasuta paketid jätkavad | ✅ |
| 2.0.4 | Pythoni programm käivitub kiiremini: enne aken, ülevaade ja käivad mängud, ülejäänu ükshaaval | ✅ |
| 2.0.5 | iPhone’i rakendus: iga kaart ja iga mäng avab lehe, iOS 27 kujundus, reaalajas tegevus, vidinad, Siri; samad lehed Androidis | ✅ |
| 2.0.6 | iPhone’i rakenduse nimi on nüüd *Idle Remote*, demo ilma arvutita, ette valmistatud TestFlighti ja AltStore PAL-i jaoks | ✅ |
| 2.0.7 | Pythoni programmi uus aken on sujuv: kujundused, lehed ja loendid reageerivad kohe, käivad mängud on rohelised | ✅ |
| 2.0.8 | Kuni 32 lemmikmängu esitusloendid, mis käivad, kuni need peatate, ja režiim ainult tasulistele mängudele | ✅ |
| 2.0.9 | Arvuti valgustus (RGB): klaviatuur, hiir ja ventilaatorid näitavad akna jooksvat valgust | ✅ |
| 2.1.0 | Mänguaja loend vahekaartidega Kõik, Tegemata, Valmis ja Vahele jäetud, alati reaalajas | ✅ |
| 2.1.1 | Poeotsing odavate mängukomplektide leidmiseks koos uue mängu hinnaga, ja märgitud mängud lähevad koos Steami ostukorvi | ✅ |
| 2.1.2 | Steam Ladder kohaküti juures: teie koht maailmas, piirkonnas ja riigis ning kellest järgmisena möödute | ✅ |
| 2.1.3 | Kaustade teisaldamine: riba liigub kogu aeg; hüpikaknad avanevad seal, kus on programm; kogu muudatuste logi hoitakse võrguühenduseta | ✅ |
| 2.1.4 | Üks pildihoidla kõigile akendele; mänguloend, soovinimekiri, inventar ja hinnad on pärast käivitumist kohe olemas; kõik vahemälud ühes tabelis | ✅ |
| 2.1.5 | Vana andmekausta ühendamine pärast uut Windowsi: tuntakse ära ja liidetakse, midagi ei kirjutata üle | ✅ |
| 2.1.6 | Kaugjuhtimine telefonist teel olles ilma VPN-ita: läbi postkasti teie enda tasuta Cloudflare’i kontol; Tailscale jääb valikuks koos samm-sammulise abiga | ✅ |
| 2.1.7 | Idlevad mängud teevad ise ruumi, kui käivitate mängu, nii et jääb 32; pärast värskendust pole enam 33 mängu | ✅ |
| 2.1.8 | Saavutusi loetakse käituse ajal üks kord; mänguaeg ja olekurida järgivad avatud vaadet; klassikaline aken joonistab end viivituseta | ✅ |
| 2.1.9 | Paketikataloog: iga Steami pakett vahemälu andmebaasis, värskena hoitud Steami muudatuste loendiga | ✅ |
| 2.2.0 | Muudatuste logi aken: pooleli versioonid on märgitud ja iga vanema versiooni saab tagasi tuua | ✅ |
| 2.2.1 | Tabel saavutuste vahekaardil: teek, tasuta paketid ja iga Steami mäng, igaühe juures see, mida Steami profiil arvestab | ✅ |
| 2.2.2 | Kaugjuhtimine telefonist: aadresside loend ütleb, kuidas Cloudflare siia sobib ja kas see on seadistatud | ✅ |
| 2.2.3 | Kaugjuhtimine telefonist: üks kaart kodu ja tee jaoks, kindel aadress ja see, millist teed kasutatakse | ✅ |
| 2.2.4 | Telefonirakendus: avaneb otse peaarvutiga, ülevaate saab välja lülitada, ühenduse tee on näha | ✅ |
| 2.2.5 | Uus README: märgised, rakenduse ikoon ja pildid | ✅ |
| 2.2.6 | Telefonirakendus: pinginupp millisekunditega arvutini ja tagasi, muudatuste logi rakenduse versiooni puudutamisel | ✅ |
| 2.2.7 | Ühised kohad: pausile jääb mäng, mis on sihist kõige kaugemal, peaaegu lõpetanu ei oota pärast taaskäivitust enam | ✅ |
| 2.2.8 | Üks aken arvutiprogrammile, Qt oma; klassikaline aken ja Flutteri arvutiprogramm saavad hüvastijätuväljalaske | ✅ |
| 2.2.9 | Üks arvutiprogramm, 1. osa: Flutteri programmi enam ei ehitata | ✅ |
| 2.3.0 | Üks arvutiprogramm, 2. osa: lähtekood eemaldatud | ✅ |
| 2.3.1 | Üks arvutiprogramm, 3. osa: ülejäänu eemaldatakse | ✅ |
| 2.3.2 | Üks arvutiprogramm: Flutteri programmi enam kaasas pole, telefonirakendused jäävad | ✅ |
| 2.3.3 | Pingide ajalugu: iga mõõtmine jääb arvutisse alles, mõlemas suunas, ja on näha telefonirakenduses | ✅ |
| 2.3.4 | Uued pildid README-s: üks arvutiprogramm | ✅ |
| 2.3.5 | Värskendused silme ees: nupud tiitliribal, Windowsi teavitus pöördloendusega ja kaart, kuni aken on ära | ✅ |
| 2.3.6 | Igapäevakasutuse vead: kasutuses failid, mängud, millest Steam keeldub, ja turule sisselogimine | ✅ |
| 2.3.7 | Teavitused otse telefonirakendusest, ilma ntfy-ta: Androidis kohe, iPhone’i jaoks ette valmistatud | ✅ |
| 2.3.8 | Inventar jääb päriselt alles: sisu, hinnad, hinnaajalugu ja soovi korral kogu Steami turg | ✅ |
| 2.3.9 | Aken ei hangu enam, kui avate muudatuste logi | ✅ |
| 2.4.0 | Iga inventari eseme ajalugu: mitu teil oli, mida see maksis ja millal | ✅ |
| 2.4.1 | Alles on ainult kaks nime: arvutirakendus ja telefonirakendus | ✅ |
| 2.4.2 | Aken ei hangu enam inventari laadimise ajal; Steami turg ütleb, mida see ootab | ✅ |
| 2.4.3 | Kogu rakenduse kõik vahemälu sätted on järjestatult ühes sätete kohas | ✅ |
| 2.4.4 | Soovi korral iga Steami turu eseme hinnaajalugu ning eraldi värskendusvahed teie esemetele ja kogu turule | ✅ |
| 2.4.5 | Puuduva DLC saavutused ei blokeeri enam käitust ja programm näitab, millises DLC-s ülejäänud on ja mis see maksab | ✅ |
| 2.4.6 | Tasuta paketid otsivad iga mängu tasuta DLC-sid ja lisavad need kohe mängu järel | ✅ |
| 2.4.7 | Tasuta paketid loevad jälle õigesti: enam pole pakette „veel laadimata“, mis on juba loendis | ✅ |
| 2.4.8 | Telefonirakendus: logi väikese terminalina | ✅ |
| 2.4.9 | Kohakütt: võrdle ainult tasulisi mänge, tunnid reaalajas iPhone’is | ✅ |
| 2.5.0 | Androidi rakendus: täiesti uuesti üles ehitatud Pixeli ilmes | ✅ |
| 2.5.1 | Internetikatkestus: mängud käivad edasi, pärast võrdleb rakendus Steamiga ja telefoni infotahvel näitab tulemust | ✅ |
| 2.5.2 | Androidi rakendus värskendab end ise, kohe muudatuste logi kõrval; iPhone’i rakendus ütleb, kui on uus versioon | ✅ |
| 2.5.3 | Vähem hangumisi: tasuta paketid, inventar ja statistika ei pea enam akent kinni | ✅ |
| 2.5.4 | Avamise tempo päris profiilide järgi: mitu profiili, eelvaade mängu kaupa, igal mängul oma profiil, vaiksed ööd | ✅ |
| 2.5.5 | Steamist mitte pärit mängude salvestused ja turvalisemad varukoopiad Windowsi registris olevatest salvestustest | ✅ |
| 2.5.6 | Kiire käivitus: aken avaneb kohe, kui ülevaade on valmis, teised lehed järgnevad vaiksel hetkel | ✅ |
| 2.5.7 | Telefonide haldus: kõigi seotud telefonide loend, igaühele õigused (ainult vaatamine, juhtimine, administraator), üksikute telefonide väljalogimine | ✅ |
| 2.5.8 | Sõnumside arvuti ja telefonide vahel: kahe- ja rühmavestlused, otspunktkrüptimisega | ✅ |
| 2.5.9 | Saavutuste rühmad ribade ja oma eesmärgiga; käsitsi avamine jätab kättesaamatu vahele | ✅ |
| 2.6.0 | Uudised Discordi, Telegrami, Home Assistanti või teie enda aadressile, igaühel oma teadete valik ja testinupp | ✅ |
| 2.6.1 | Steami turu esemete jälgimisloend hinnaalarmiga arvutis ja telefonis | ✅ |
| 2.6.2 | Enam pole harvaesinevat krahhi akna avamisel või sulgemisel | ✅ |
| 2.6.3 | iPhone’i rakendus: sõnumside töötab demos ja ütleb, kui võtmehoidla on suletud | ✅ |
| 2.6.4 | Näitab tasuta mänge Epicus, GOG-is ja Prime Gamingus ja teatab neist, lõppkuupäeva ja poelehe lingiga | ✅ |
| 2.6.5 | Vahetage üleliigseid kogumiskaarte sõpradega üks ühe vastu | ✅ |
| 2.6.6 | Enesehävituse režiim: kogu teek korraga | ✅ |
| 2.6.7 | Parandatud: valed pealkirjad sätetes | ✅ |
| 2.6.8 | Aasta ülevaade Steam Replay lehega: Steami enda arvud rakenduse omade kõrval | ✅ |
| 2.6.9 | Parandatud: enesehävituse režiim Macis | ✅ |
| 2.7.0 | Parandatud: üks kirje Windowsi tegumiribal ja menüüs Start | ✅ |
| 2.7.1 | Parandatud: Setup ei anna enam alla juba lõppenud programmi pärast | ✅ |
| 2.7.2 | Siduge telefon kust tahes, mobiilse andmesidega ja sisse lülitatud VPN-iga | ✅ |
| 2.7.3 | iPhone näitab oma nime ja teie valitud kümnendkohad kehtivad kõikjal | ✅ |
| 2.7.4 | Logi telefonis on reaalajas ja nii pikk, kui soovite | ✅ |
| 2.7.5 | Androidi rakendus: tagasi vanemale versioonile ja uus nimi | ✅ |
| 2.7.6 | Kogu mänguaeg kuni 20 kümnendkohaga, jagatuna attosekunditeni | ✅ |
| 2.7.7 | Aasta ülevaade on nüüd ka telefonis | ✅ |
| 2.7.8 | Brauserilaiendus, mis näitab Steami lehtedel, kui kaugel mäng siin on | ✅ |
| 2.7.9 | Arvuti jääb idlemise ajal ärkvele ja võib magama minna, kui kõik on valmis | ✅ |
| 2.8.0 | Täring valib teie enda teegist, mida täna mängite | ✅ |
| 2.8.1 | Ilmumiskalender näitab, millal teie soovinimekirja mängud välja tulevad | ✅ |
| 2.8.2 | Telefonirakendus: Android 7.0 jõuab jälle GitHubini | ✅ |
| 2.8.3 | Telefonirakendus: logi ei katke enam laadimise ajal | ✅ |
| 2.8.4 | Kohakütt: lihtsad pöördloendused, teine eesmärk ja koguaeg päevades | ✅ |
| 2.8.5 | Märkige internetikatkestused nähtuks, vaadake neid hiljem järele ja näete kõiki IP-aadresse | ✅ |
| 2.8.6 | Komistustraat: kui palju on puudu, miks ja kuidas seda parandada | ✅ |
| 2.8.7 | Telefonirakendus: Androidi telefonid näitavad oma mudelit | ✅ |
| 2.8.8 | Telefon saab teise telefoni kaasa võtta | ✅ |
| 2.8.9 | Kaugjuhtimine telefonist: kõik ühel selgel lehel, ühe QR-koodiga | ✅ |
| 2.9.0 | Androidi rakendus: demo ilma arvutita, valmis Google Play jaoks | ✅ |
| 2.9.1 | Seadistusabiline: samm-sammult läbi olulisimate sätete | ✅ |
| 2.9.2 | Kohakütt: iga järgmine koht, ka kaugel allpool esimest sadat | ✅ |
| 2.9.3 | Telefonirakendus: pikad väärtused ei suru teksti enam kokku | ✅ |
| 2.9.4 | Telefonide loend: kui vana on Androidi turvavärskendus? | ✅ |
| 2.9.5 | Sõnumside: samad sätted kõigis seadmetes | ✅ |
| 2.9.6 | Teavitused: üks teade 29 asemel ja korrastatumad sätted | ✅ |
| 2.9.7 | Samad sätted kõigis seadmetes, mitte ainult sõnumsides | ✅ |
| 2.9.8 | Programmi sätted telefonis | ✅ |
| 2.9.9 | Telefonirakendus: demo ei lähe enam päris arvutiga segi | ✅ |
| 3.0.0 | Küsige Steam Ladderilt ühe puudutusega uuesti, telefonis ja arvutis | ✅ |
| 3.0.1 | Kohakütt: kohad ja tunnid ühes loendis ning arvukaardid kõige peal | ✅ |
| 3.0.2 | Enesehävituse režiim: installitud mängud päriselt, ja ükski telefon ei tohi seda käivitada | ✅ |
| 3.0.3 | Tasuta ja tasulised mängud idlevad üksteise järel ja esimese loendi valite teie | ✅ |
| 3.0.4 | Kõik kogumata kaardid ühe hooga, koos teatega, kui kaart on saabunud | ✅ |
| 3.0.5 | Igas režiimis ühesuurused loendid ja ainult terved read | ✅ |
| 3.0.6 | Üks number igale muudatusele ning abi ja kontakti leht | ✅ |
| 3.0.7 | Väike pidu, kui teie kogu mänguaeg eesmärgini jõuab, arvutis ja telefonis | ✅ |
| 3.0.8 | Järelejõudmise kalkulaator mängu mänguaja edetabeli jaoks | ✅ |
| 3.0.9 | Mida idlemine elektrina maksab | ✅ |
| 3.1.0 | Android: vidin avakuvale | ✅ |
| 3.1.1 | Öelge arvutile, mida teha: häälkäsud telefonirakenduses | ✅ |
| 3.1.2 | Võrrelge oma mänguaega Steami sõpradega | ✅ |
| 3.1.3 | iPhone: vidin jõuab Androidile järele | ✅ |
| 3.1.4 | Androidi ja iPhone’i rakendused ühel tasemel | ✅ |
| 3.1.5 | Telefoni sätted uues järjekorras, kõikjal algusest peale samad | ✅ |
| 3.1.6 | Salvestamisnupp, et kõik ei muutuks kohe | ✅ |
| 3.1.7 | Mänguaeg ehitatakse plokkidest, omaette lehel | ✅ |
| 3.1.8 | Turvaleiud kontrollitud ja augud suletud | ✅ |
| 3.1.9 | Parandused mänguaja plaanidele ja telefonirakendustele | ✅ |
| 3.2.0 | Kaotatud 100%: lõpetatud mängud, mis said uusi saavutusi | ✅ |
| 3.2.1 | Võrrelge mänguaega sõpradega ka telefonis | ✅ |
| 3.2.2 | Peitke üksikuid mänge igas loendis | ✅ |
| 3.2.3 | Brauserilaiendus: hind ja madalaim hind poelehtedel | ✅ |
| 3.2.4 | Teie enda mängude uudised ja paigamärkmed | ✅ |
| 3.2.5 | Müüge kogu inventar oma kiirusega | ✅ |
| 3.2.6 | Võrrelge oma saavutusi Steami sõpradega | ✅ |
| 3.2.7 | Ostke puuduvad kogumiskaardid ühe pakina | ✅ |
| 3.2.8 | Parandused müügile, sõpradele, uudistele ja peidetud mängudele | ✅ |
| 3.2.9 | Sõpradele nähtamatu | ✅ |
| 3.3.0 | Makstud hinnad | ✅ |
| 3.3.1 | Kaardivalvur | ✅ |
| 3.3.2 | Parandused kaardivalvurile, peatamisele ja kontovahetusele | ✅ |
| 3.3.3 | Soovihinnad teie soovinimekirjale | ✅ |
| 3.3.4 | Salvestused varunduvad ise | ✅ |
| 3.3.5 | Teie Steami tase ja odavaim tee ülespoole | ✅ |
| 3.3.6 | Turvalisemad salvestuste varukoopiad, parandused soovihindadele ja Steami tasemele | ✅ |
| 3.3.7 | Steami kontroll märkab, kui Steam midagi muudab | ✅ |
| 3.3.8 | Ekraanipildid kopeeruvad ise teie enda kausta | ✅ |
| 3.3.9 | Turvalisemad ekraanipiltide koopiad ja leebem Steami kontroll | ✅ |
| 3.4.0 | Millised mängud võivad minna, kui ketas on täis | ✅ |
| 3.4.1 | Päevik sellest, mida päriselt mängisite | ✅ |
| 3.4.2 | „Tee ruumi“ ja „Mängupäevik“ ütlevad sama, ja midagi ei kao küsimata | ✅ |
| 3.4.3 | Trofeekapp teie haruldaseimate saavutustega | ✅ |
| 3.4.4 | Töötage oma häbihunnik läbi | ✅ |
| 3.4.5 | „Trofeekapp“ täitub ka ilma saavutuste režiimita ja „Häbihunnik“ teab teie tegelikku tempot | ✅ |
| 3.4.6 | Steami allalaadimised ühe pilguga | ✅ |
| 3.4.7 | Vaadake, milliseid teie mänge enam osta ei saa | ✅ |
| 3.4.8 | Idlemine tuleb pärast allalaadimist alati tagasi ja „Peata kõik“ jõuab iga Steamile esitatud küsimuseni | ✅ |
| 3.4.9 | Vaadake, millised DLC-d teie mängudel puuduvad ja mis need maksavad | ✅ |
| 3.5.0 | Vaadake, muutke ja taastage kõigi oma mängude käivitussuvandeid | ✅ |
| 3.5.1 | Käivitussuvandid jäävad terveks, paroolid peidetuks ja ükski DLC ei jää välja | ✅ |
| 3.5.2 | Kui palju inimesi teie mänge praegu mängib | ✅ |
| 3.5.3 | Vaadake oma salvestusi Steami pilves ja kopeerige need arvutisse | ✅ |
| 3.5.4 | Steami pilv kopeeritakse päriselt ja mängijate arvud teavad, mis on tavaline | ✅ |
| 3.5.5 | Teie enda märkmed, hinded ja olekud igale mängule | ✅ |
| 3.5.6 | Teie mängud teistest poodidest, võrreldes Steamiga | ✅ |
| 3.5.7 | Märkmeid ei kirjutata kunagi üle ja ükski käivitusprogramm ei kaota oma mänge | ✅ |
| 3.5.8 | Programmid, mis algavad ja lõpevad koos teie mängudega | ✅ |
| 3.5.9 | Valvake ja hoidke alles oma Töökoja mode | ✅ |
| 3.6.0 | Iga keel on omaette fail | ✅ |
| 3.6.1 | Valige oma font: 60 kaasas, soovi korral veel üle 1800 | ✅ |
| 3.6.2 | Keeled jäävad alles, lahti ühendatud modid ei kao, programmid käivituvad kindlalt | ✅ |
| 3.6.3 | Viis uut keelt: indoneesia, vietnami, tai, bengali ja urdu | ✅ |
| 3.6.4 | Brauserilaiendus: turuväärtused Steami lehtedel | ✅ |
| 3.6.5 | Keeled ja fondid elavad ainult oma kaustades | ✅ |
| 3.6.6 | Fonditäring: uus font iga mõne minuti, tunni, päeva, nädala või kuu järel | ✅ |
| 3.6.7 | Mänguõhtu teie Steami sõpradega | ✅ |
| 3.6.8 | Vaiksed värskendused hoiavad töölaua otsetee alles, ebaõnnestunud Setup ütleb seda | ✅ |
| 3.6.9 | Kolm murret: baieri, alamsaksa ja šveitsisaksa | ✅ |
| 3.7.0 | Mänguõhtu tunneb uusi sõpru, brauser küsib rahulikult, murdesüsteemid saavad saksa keele | ✅ |
| 3.7.1 | Kogu telefonirakendus reaalajas | ✅ |
| 3.7.2 | Mõlemad ajad telefonis: praeguste mängude jaoks ja koos kõigi tasuta pakettidega | ✅ |
| 3.7.3 | Steami sisselogimine telefoniga töötab jälle, hoiatusega enne selle lõppemist | ✅ |
| 3.7.4 | Uus avaleht GitHubis, ühe pilguga loetav | ✅ |
| 3.7.5 | Steami tase ja kogumiskaardid leiavad teie märgid jälle üles | ✅ |
| 3.7.6 | Iga loend täidab akna, ükskõik kui suur see on | ✅ |
| 3.7.7 | Täisekraanil on nähtav väljapääs ja teine käivitamine ei ava teist programmi | ✅ |
| 3.7.8 | Uus banner: lõputu sõlm terastraadist | ✅ |
| 3.7.9 | Märgised avalehel on jälle korras | ✅ |
| 3.8.0 | Banner liigub nüüd | ✅ |
| 3.8.1 | Murded kolivad avalehelt vikisse | ✅ |
| 3.8.2 | Uus keel: hispaania (Ladina-Ameerika) | ✅ |
| 3.8.3 | Üks tagasi lükatud pakett ei pea enam kinni kõiki teisi tasuta pakette | ✅ |
| 3.8.4 | Teie määrate, mitu juhuslikku paketti pärast keeldumist kontrollitakse | ✅ |
| 3.8.5 | Kaksteist pisiasja vanast aknast on tagasi | ✅ |
| 3.8.6 | Uus keel: portugali (Portugal) | ✅ |
| 3.8.7 | Uus keel: malai | ✅ |
| 3.8.8 | Uus keel: tšehhi | ✅ |
| 3.8.9 | Uus keel: ungari | ✅ |
| 3.9.0 | Uus keel: rumeenia | ✅ |
| 3.9.1 | Uus keel: rootsi | ✅ |
| 3.9.2 | Uus keel: kreeka | ✅ |
| 3.9.3 | Uus keel: bulgaaria | ✅ |
| 3.9.4 | Aken jääb käeulatusse, kui monitore välja ja sisse lülitatakse | ✅ |
| 3.9.5 | Uus keel: taani | ✅ |
| 3.9.6 | Uus keel: soome | ✅ |
| 3.9.7 | Uus keel: norra bokmål | ✅ |
| 3.9.8 | Osta puuduvad kaardid: arvuti loeb iga komplekti hinnad | ✅ |
| 3.9.9 | iPhone’is ainult üks reaalajas tegevus arvuti kohta | ✅ |
| 4.0.0 | Elav sõlm ülevaates ja uus rakenduse ikoon | ✅ |
| 4.0.1 | Osta puuduvad kaardid: täitke alustatud komplektid ja vaadake, mida see teie Steami tasemele annab | ✅ |
| 4.0.2 | Telefonirakendus annab uutest versioonidest teada | ✅ |
| 4.0.3 | Telefoni pööramisel ei lähe enam midagi kaduma | ✅ |
| 4.0.4 | 404: uusi funktsioone ei leitud | ✅ |
| 4.0.5 | Programm ei hangu enam | ✅ |
| 4.0.6 | Demod jäävad välja ja neil on oma ruut | ✅ |
| 4.0.7 | Steam Ladder: lüliti Patreoni toetajatele ja kogu edetabel | ✅ |
| 4.0.8 | Uus keel: horvaadi | ✅ |
| 4.0.9 | Uus keel: slovaki | ✅ |
| 4.1.0 | Uus keel: leedu | ✅ |
| 4.1.1 | Uus keel: sloveeni | ✅ |
| 4.1.2 | Uus keel: läti | ✅ |
| 4.1.3 | Uus keel: eesti | ✅ |
| 4.1.4 | Uus keel: iiri | ✅ |
