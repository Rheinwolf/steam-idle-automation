# Ceļvedis

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · **Latviešu** · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Atpakaļ uz sākumlapu](README.md)

Katra versija un tas, ko tā atnesa. Sīkāk [izmaiņu žurnālā](CHANGELOG.md).

| Versija | Saturs | Statuss |
|---|---|---|
| 0.0.1 | Pirmais ieraksts: repozitorijs ar README | ✅ |
| 0.0.2 | Projekta karkass, licence, dokumentācija, tulkojumi | ✅ |
| 0.0.3 | Labojums: laidienu darbplūsma SHA-256 repozitorijam | ✅ |
| 0.0.4 | Fona process (`steam_api64.dll` caur `ctypes`, vairākas SDK versijas, pēc izvēles sasniegumi) | ✅ |
| 0.0.5 | Tkinter saskarne, bibliotēkas ielāde, filtri, rinda, progresa fails, `start.bat` | ✅ |
| 0.0.6 | Moderna tumša saskarne ar tiešraides pārskatu: darbojošās spēles, atlikušais laiks, progresa joslas | ✅ |
| 0.0.7 | Mērķa spēles laiks: katra spēle darbojas tikai mazliet pāri mērķim, vispirms īsākās | ✅ |
| 0.0.8 | Režīms “Tikai sasniegumi”: atbloķē sasniegumus, neidlojot spēles laiku | ✅ |
| 0.0.9 | Visa bibliotēka: bezmaksas licences, instalētās programmas/rīki, savi AppID, filtri, progress visai bibliotēkai | ✅ |
| 0.1.0 | Pilna lokālā Steam bibliotēka (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automātiska `steam_api64.dll`, Portable un instalētāja `.exe` | ✅ |
| 0.1.1 | Labojums: Windows laidiena ātrais tests GitHub Actions | ✅ |
| 0.1.2 | Labojums: sasniegumi ar Steam SDK 1.35–1.49 DLL (caur ISteamClient) | ✅ |
| 0.1.3 | Sasniegumu temps (maksimums spēlei + aizkave sekundēs) un izvēlama kopīga datu mape (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Pilns sasniegumu pārskats (`unlocked / total`, progresa joslas, atvērtās un pabeigtās spēles, atjaunināšana tiešraidē) | ✅ |
| 0.1.5 | Sākšanas poga, kas zina pašreizējo režīmu, sasniegumu tempa priekšskatījums | ✅ |
| 0.1.6 | Atsevišķs vienlaicīgums sasniegumiem (`Games at once`, noklusējums 1), neatkarīgs no spēles laika idlošanas | ✅ |
| 0.1.7 | API atslēga pēc izvēles (tūlītējs lokālā Steam klienta režīms + plusu/mīnusu salīdzinājums, hibrīdais API režīms paliek) | ✅ |
| 0.1.8 | Automātiska Steam pārpalikumu tīrīšana (tukša ēnotāju kešatmiņa un atinstalētu spēļu pamestie reģistra ieraksti), padoms saskarnē un Steam restartēšana ar vienu klikšķi | ✅ |
| 0.1.9 | **🎁 Bezmaksas pakotnes un automātiskā norise:** detalizēta bezmaksas pakotņu meklēšana un filtri (VISAS / bez demoversijām / sasniegumi / SteamDB imports) → aktivizēt (50/h fonā) → pārlādēt → sasniegumi → spēles laiks | ✅ |
| 0.2.0 | **🎁 Bezmaksas pakotņu tiešraides pārskats un kārtošana pēc sasniegumu skaita:** krāsaina 6 kolonnu tiešraides tabula, kārtošana `🏆 Most Achievements first`, CookieJar sesijas labojums, `✔ Test session` un uzticama 50/h atpūtas noteikšana | ✅ |
| 0.2.1 | **🎁 Bezmaksas pakotnes pārskatā, sakārtoti iestatījumi un atpūtas pašpārbaude:** kompakts bezmaksas pakotņu skats pārskatā (`⏱` / `🏆` / `🎁`), sesijas un norises iestatījumi pārcelti uz iestatījumiem, iestatāma 60 s atpūtas pašpārbaude un restartēšana no sākuma bez zudumiem | ✅ |
| 0.2.2 | **Kopīgs 32 vietu krājums, neatkarīga sākšana/apturēšana, `0 = off` / bezgalīgs režīms un VISU bezmaksas pakotņu tiešraides plūsma + kešatmiņa:** neatkarīgas spēles laika / sasniegumu / bezmaksas pakotņu izpildes ar `32/32` brīdinājumu, noņemta vecā sasniegumu izvēles rūtiņa sadaļā “Papildu”, plūsma reāllaikā un `free_cache.json` diska kešatmiņa VISĀM bezmaksas pakotnēm bez `x/50` ierobežojuma | ✅ |
| 0.2.3 | **Atlikušā laika aplēse, kas mācās, visos 3 režīmos (`eta_stats.json`):** ilgums un beigu datums/laiks spēles laikam, sasniegumiem un bezmaksas pakotnēm (apgūst vairāku dienu ritmu, pasargāta no lēcieniem, ar laiku precīzāka) + skenēšanas atlikušais laiks tiešraidē | ✅ |
| 0.2.4 | **Virtualizētas visa kataloga tabulas (`VirtualTable`, 60 FPS vairāk nekā 66 000 rindu):** noņemts 450 rindu ierobežojums, tāpēc ritināt var katru ielādēto bezmaksas pakotni, ar `#` ranga kolonnu un diapazona rādītāju tiešraidē (`Rows 1–18 of 66,122`), virtualizētas arī spēles laika/sasniegumu tabulas un kešota `packageinfo.vdf` uzmeklēšana | ✅ |
| 0.2.5 | **Automātiska atsvaidzināšana (sākot un darbības laikā) + gaidstāve / sarga režīms:** bibliotēka vienmēr tiek atsvaidzināta, sākot, regulāri darbības laikā (iestatāms, noklusējums 3 min) un automātiski, kad bezmaksas pakotnes aktivizē jaunas spēles – pabeigtas spēles laika/sasniegumu izpildes paliek **⏸ Gaidstāve** stāvoklī un gaida jaunas spēles, līdz apturat pats | ✅ |
| 0.2.6 | **Izturīgs 100 % bezmaksas pakotņu skeneris:** pacietīga automātiska atsākšana pēc `HTTP 429` ar atpakaļskaitīšanu tiešraidē un pielāgotu tempu, automātiski atkārtojumi pie `5xx` / noildzes / `IncompleteRead` un tukšām lapām kataloga vidū, tāpēc 10 000–66 000+ vienumu skenēšana tiek līdz pat 100 %, neapstājoties pāragri | ✅ |
| 0.2.7 | **Rindas izcelšana + Steam saites ar dubultklikšķi, UTF-8 labojums fona procesā un noteikta 100 % skenēšana:** klikšķis uz jebkuras rindas izceļ to visās kolonnās, dubultklikšķis (`Enter`) atver tās Steam veikala lapu; salabota `cp1252` avārija pie Unicode sasniegumu nosaukumiem; noteikta `Released_DESC` kataloga skenēšana (bez ~30 % atbilstības dublikātu) + netraucējošs brīdinājums par sesijas beigšanos pa nakti | ✅ |
| 0.2.8 | **Iebūvēta pierakstīšanās Steam mini pārlūkā un automātiska 24 h sesijas atjaunošana (`steam_login.py`):** viena klikšķa `🌐 Steam Login` logs bez rāmja (Edge/Chrome/Brave) automātiski paņem un pārbauda `sessionid` + `steamLoginSecure` bez F12 izstrādātāja rīkiem, kā arī klusa 24 h sīkfailu atjaunošana fonā, ja ir ieslēgts "Remember me" | ✅ |
| 0.2.9 | **Mini pārlūka labojums Windows 11 Edge atkārtotai palaišanai:** novērš pāragru atcelšanu, ko izraisīja Edge saderības slāņa palaidējs (`--edge-skip-compat-layer-relaunch`), pārlūka darbību uzrauga caur CDP, kārtīgi aizver ar `Browser.close` bez pamestiem procesiem un pāradresē uz Steam veikala sākumlapu, nevis `/account/licenses/` | ✅ |
| 0.3.0 | **Iestatāms nepārtraukts atkļūdošanas žurnāls (`debug_log.py`):** 3 izvēlami žurnāla līmeņi (**Izslēgts** / **Tikai svarīgais** / **Viss** pilna izsekošana kopā ar `worker --debug`, HTTP/CDP/krājuma/avāriju āķiem), viss vienā nepārtrauktā `steam_idle.log` ar tukšu rindu pie restartēšanas, automātiska noslēpumu aizklāšana un ātra rīkjosla cilnē **📜 Žurnāls** | ✅ |
| 0.3.1 | **Automātiska izlaišana pēc 3 reizēm, droša atpūtas laikā, un klikšķināms izlaisto logs:** automātiski izlaiž atsevišķas neaktivizējamas / reģionā bloķētas bezmaksas pakotnes pēc 3 apstiprinātiem atteikumiem, kas nav atpūta (atpūtas pārbaudes mainās, lai nekas neiestrēgtu), saglabā precīzus iemeslus failā `claimed_free.json` un padara **`X skipped ↗`** zem **Pievienota** klikšķināmu, ar kategoriju filtru, meklēšanu, Steam veikala saiti un **↻ Mēģināt vēlreiz** | ✅ |
| 0.3.2 | **Vienmēr redzamas, lielākas, kontrastainas ritjoslas:** slīdnim vismaz 10 % augstuma (`virtual_table.py`), tāpēc 25 000–100 000+ rindu sarakstos tas nekad nesarūk līdz 1 px, visas ritjoslas kļūst par pastāvīgām ~19 px tēraudzilām Steam stila joslām ar satvēriena līnijām, tās tiek izvietotas pirmās, lai nekad netiktu nogrieztas, un tiek aizstāta žurnāla cilnes ritjosla, kas pati slēpās | ✅ |
| 0.3.3 | **Bezmaksas pakotņu izlaišana ar roku labā klikšķa izvēlnē:** labais klikšķis uz jebkuras pakotnes rindas ļauj to izlaist (vai izlaišanu atsaukt), atvērt tās Steam lapu vai kopēt AppID/SubID — stājas spēkā uzreiz, pat atpūtas laikā, un parādās pie **👤 Izlaista ar roku** klikšķināmajā logā **`X skipped ↗`** | ✅ |
| 0.3.4 | **Nejauša pārbaude visā katalogā pret 3+ bloķētu pakotņu kopām:** pirms 3 secīgus `HTTP 500` pasludina par atpūtu, izmēģina līdz 2 svaigām nejaušām pakotnēm no visa kataloga — tīri pārrauj strupceļus pat tad, ja augšā ir 10+ secīgas reģionā bloķētas spēles (un nejaušas ir arī atpūtas pārbaudes) | ✅ |
| 0.3.5 | **Neizdevušos nejaušo pārbaužu satīrīšana un skaidrākas tabulas krāsas:** neizdevušās nejaušās un atpūtas pārbaudes uzreiz atgriežas uz `"waiting"` savā sākotnējā vietā (nav iestrēgušu zaļu rindu), un saskarne atjauninās bez sacensības; silts dzintars iesāktiem pieprasījumiem, zaļš tikai pievienotām pakotnēm | ✅ |
| 0.3.6 | **Iestatāma sasniegumu atbloķēšanas un pārskata secība (7 veidi + pārjaukšana darbības laikā):** secības saraksts cilnē **🏆 Sasniegumi** un iestatījumos (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`), rinda pārkārtojas darbības laikā | ✅ |
| 0.3.7 | **Sasniegumu tabula un rinda sakrīt 1:1, atgriešana rindā ar labo klikšķi:** jau pārbaudītie nosaukumi ar servera aizsargātiem sasniegumiem kārtīgi parādās pie `✔ checked (protected)` zem tiešām atvērtajām spēlēm (sākot/apturot nekas nelēkā), ar labo klikšķi **↻ Vēlreiz pārbaudīt sasniegumus** | ✅ |
| 0.3.8 | **Stabils laidiens visām platformām (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 un ARM64):** pilns macOS/Linux Steamworks (`libsteam_api.dylib` Universal2/ARM64 un `libsteam_api.so` ELF64), Steam mapes (arī Flatpak/Snap), macOS/Linux saskarnes uzlabojumi, `.dmg` / `.tar.gz` / `.deb` pakotnes un CI/laidienu norise 4 sistēmām | ✅ |
| 0.3.9 | **Tumša Windows virsraksta josla arī bez fokusa, tīri izvēlņu saraksti un viena vienuma sākšana/aktivizēšana ar labo klikšķi:** sistēmas tumšā Windows 10/11 DWM virsraksta josla, kas paliek tumša arī bez fokusa, vairs nav pielipuša zila teksta iezīmējuma sarakstos, un atsevišķas spēles/pakotnes sākšana un aktivizēšana ar labo klikšķi visos 3 režīmos (**⏱ Spēles laiks**, **🏆 Sasniegumi**, **🎁 Bezmaksas pakotnes**) | ✅ |
| 0.4.0 | Bezmaksas pakotnes jaunas spēles darbības laikā nodod spēles laikam un sasniegumiem | ✅ |
| 0.4.1 | Labojums: aizverot maksimizētu logu, klikšķis vairs neiziet cauri uz logu aiz tā | ✅ |
| 0.4.2 | Jauns izdevums: īsta Flutter/Dart datora programma | ✅ |
| 0.4.3 | Flutter izdevums: visas Python programmas funkcijas un regresijas testi | ✅ |
| 0.4.4 | Flutter izdevums: visi iestatījumi, vāku kešatmiņa, pilns atkļūdošanas žurnāls un Windows instalētājs | ✅ |
| 0.4.5 | Bezmaksas pakotnes: statistika tiešraidē, skenēšanas iestatījumi uz vietas, 8 kārtošanas secības | ✅ |
| 0.4.6 | Salabots bezmaksas pakotņu saraksts: sasniegumi, kārtošana, pauzes iemesli, nosaukumi, AppID un izvēle | ✅ |
| 0.4.7 | Flutter: iestatījumi, kas līdz šim tikai saglabājās, tagad tiešām darbojas, drošības jautājumi, "Rādīt sarakstu" un "Test session" | ✅ |
| 0.4.8 | Flutter: labā klikšķa izvēlnes, pilns izlaisto saraksts, paskaidrojumi, sava datu mape, veikala skenēšanas secība | ✅ |
| 0.4.9 | Flutter programma angļu un vācu valodā ar valodas pārslēdzēju | ✅ |
| 0.5.0 | Python programma: bezmaksas pakotņu saraksta secība, statusa cilnes un klikšķināmas flīzes | ✅ |
| 0.5.1 | Spēles, ko Steam atsaka, sasniegumu izpildē tiek izlaistas | ✅ |
| 0.5.2 | Atsevišķi instalētāji Python un Flutter programmai, pareizi versiju apzīmējumi | ✅ |
| 0.5.3 | Python/Tkinter un Flutter/Dart kļūst par divām atsevišķām programmām | ✅ |
| 0.5.4 | Atkal tiek atrasta visa bibliotēka (Steam jaunā dalītā appinfo kešatmiņa) | ✅ |
| 0.5.5 | Spēles laika secība (vispirms mazākais atlikušais laiks) un uzticama apstāšanās pie mērķa | ✅ |
| 0.5.6 | Viens saraksts sākšanas secībā, sasniegumu cilnes, Flutter Portable kā viens EXE fails | ✅ |
| 0.5.7 | 📱 Tālvadība no tālruņa abām programmām | ✅ |
| 0.5.8 | Kopīgs instalētājs abām programmām; katrs instalētājs ir arī atjauninātājs | ✅ |
| 0.5.9 | Meklēšanas lauks katrā tabulas kolonnā | ✅ |
| 0.6.0 | Steam īstais bezmaksas licenču ierobežojums, HTTP 403 labojums, visi 84 rezultātu kodi | ✅ |
| 0.6.1 | Pārnēsājamas versijas sistēmām Linux (AppImage) un macOS (ZIP) | ✅ |
| 0.6.2 | Piederošās spēles no Steam konta, pārbaude pirms aktivizēšanas, izņēmumu/vēlmju saraksta filtri | ✅ |
| 0.6.3 | Aizsargāti sasniegumi tiek izlaisti, atdošanas aizsardzība | ✅ |
| 0.6.4 | Steam pierakstīšanās sīkfaili glabājas Windows akreditācijas datu pārvaldniekā | ✅ |
| 0.6.5 | 📱 Tālruņa lietotne sistēmām Android un iPhone | ✅ |
| 0.6.6 | Bezmaksas pakotnes: tikai akcijas, demoversijas tiešām izslēgtas | ✅ |
| 0.6.7 | Sasniegumu skats katrai spēlei: atbloķēt vai bloķēt atsevišķus sasniegumus | ✅ |
| 0.6.8 | Dabiska sasniegumu atbloķēšana: vispirms biežākie, nejaušas pauzes | ✅ |
| 0.6.9 | Sarga režīms: automātiski aktivizē ierobežota laika akcijas | ✅ |
| 0.7.0 | Tīrīt bezmaksas licences | ✅ |
| 0.7.1 | Kolekcijas kāršu vākšana | ✅ |
| 0.7.2 | Idlošana ietur pauzi, kamēr spēlējat pats | ✅ |
| 0.7.3 | Izmanto paša Steam steamclient64.dll | ✅ |
| 0.7.4 | Daudzu Steam atslēgu aktivizēšana uzreiz | ✅ |
| 0.7.5 | Vēlmju saraksts un piedāvājumu signāls | ✅ |
| 0.7.6 | Diska vieta un instalācijas | ✅ |
| 0.7.7 | Šifrēta tālvadība no tālruņa (TLS ar sertifikāta piesaisti) | ✅ |
| 0.7.8 | Saglabājumu pārvaldnieks | ✅ |
| 0.7.9 | Darbojošās spēles vairs nerāda pašreizējo izpildi divreiz | ✅ |
| 0.8.0 | Bibliotēkas sakārtošana pēc izvēles, gudrāka bezmaksas licenču tīrīšana | ✅ |
| 0.8.1 | Gudrāka vairākpakāpju atlikušā laika aplēse, kas apgūst jūsu ritmu | ✅ |
| 0.8.2 | Sertifikāti no pārbaudītām bibliotēkām (bez pašu kriptogrāfijas) | ✅ |
| 0.8.3 | Idlošanas mērķis "cena par stundu" | ✅ |
| 0.8.4 | Pārbaudīti atjauninājumi, drošāka tālvadība no tālruņa, izskatīta koda skenēšana | ✅ |
| 0.8.5 | Statistikas panelis ar konta vērtību | ✅ |
| 0.8.6 | Kopienas standarti, veidnes un wiki 17 valodās | ✅ |
| 0.8.7 | Pilns wiki: 12 lapas 17 valodās | ✅ |
| 0.8.8 | Wiki pagaidām atsaukts | ✅ |
| 0.8.9 | Bezmaksas pakotnes pēc interneta pārtraukuma turpina | ✅ |
| 0.9.0 | Pilns wiki: 12 lapas 17 valodās | ✅ |
| 0.9.1 | Automātiska palaišana kopā ar datoru, turpināšana pēc restartēšanas, trauksme tālrunī par datoru bezsaistē | ✅ |
| 0.9.2 | Tiek atpazīti DLC un modifikācijas bez pamatspēles | ✅ |
| 0.9.3 | Vispirms bezmaksas pamatspēles, maksas spēles izlaistas, salabots "Mēģināt izlaistās vēlreiz" | ✅ |
| 0.9.4 | Mēģināt aizsargātos sasniegumus vēlreiz, bezmaksas pakotņu pārlādes logs | ✅ |
| 0.9.5 | Bezmaksas pakotņu kešatmiņa tiek saglabāta salasāmi (viens ieraksts rindā) | ✅ |
| 0.9.6 | Aizsargātos sasniegumus mēģināt vēlreiz no izvēlnes savā cilnē | ✅ |
| 0.9.7 | Godīgi skaitītāji meklēšanas laikā, dialogi atveras virs programmas loga | ✅ |
| 0.9.8 | Skaidrs iemesls katrai veikala lapai bez bezmaksas licences | ✅ |
| 0.9.9 | Instalētājs vispirms aizver darbojošos programmu, patur darbvirsmas īsceļu, Design Alpha izskats | ✅ |
| 1.0.0 | Atpazīta agrīnā piekļuve, par aktivizēšanas ierobežojumu lemj Steam | ✅ |
| 1.0.1 | Design Alpha instalētājs rāda nokopēto failu sarakstu tiešraidē | ✅ |
| 1.0.2 | Pret avārijām droša saglabāšana abās programmās, laidienu vārti | ✅ |
| 1.0.3 | Pakotnes tiek aktivizētas saraksta rādītajā secībā | ✅ |
| 1.0.4 | Katrs laidiens būvē tieši to ierakstu, kas to sāka | ✅ |
| 1.0.5 | Steam ierobežojuma dēļ vairs nav maldīga "sesija beigusies" | ✅ |
| 1.0.6 | Iestatījumu lapa platos ekrānos līdz trim kolonnām | ✅ |
| 1.0.7 | Kopējais atlikušais laiks visiem trim režīmiem | ✅ |
| 1.0.8 | Apvienots mērķis, mērķa maiņa darbības laikā | ✅ |
| 1.0.9 | Sasniegumu skaits kā Steam profilā (pārslēdzams) | ✅ |
| 1.1.0 | 🤖 MI palīgi (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … var lasīt un (pēc izvēles) vadīt programmu | ✅ |
| 1.1.1 | "Savienot Claude Desktop" atrod jauno Claude datu mapi | ✅ |
| 1.1.2 | Turpina darboties blakus pulkstenim (teknes ikona ar pārskatu), atceras logu | ✅ |
| 1.1.3 | Steam profila pārbaude iestatījumos ir paskaidrota un var sākties no jauna; salabots profila skaitlis | ✅ |
| 1.1.4 | Atkal pilns ceļvedis, katrs laidiens kļūst par GitHub izvietojumu | ✅ |
| 1.1.5 | Windows .exe ar savu sāknētāju un faila datiem (izdevējs Rheinwolf), mazāk maldīgu Defender trauksmju | ✅ |
| 1.1.6 | Katrs laidiens saņem arī savu pakotni; vecie laidieni ierakstīti kā izvietojumi | ✅ |
| 1.1.7 | Katrs JSON fails ir salasāms un sakārtots A–Z / 0–∞, jauni ieraksti nonāk īstajā vietā | ✅ |
| 1.1.8 | Windows ARM64 lejupielādes abām programmām (Steam fona process paliek x64) | ✅ |
| 1.1.9 | Visa Steam kataloga kešatmiņa (atjaunināt / izveidot no jauna) un sava kešatmiņas mape | ✅ |
| 1.2.0 | Katalogs indeksē katru programmu (demoversijas, DLC, modifikācijas …) ar veikala datiem un statistikas logu | ✅ |
| 1.2.1 | Viens kopīgs izmaiņu žurnāls: kopīgas izmaiņas ierakstītas vienreiz | ✅ |
| 1.2.2 | Tālruņa savienošana šifrēta ar Windows, vienreizēji kodi, dators atkal tiek atrasts, sava TOTP parole, lietotnes sākuma ekrāns | ✅ |
| 1.2.3 | Flutter labojums: vecu iestatījumu šifrēšana vairs nebloķē config.json | ✅ |
| 1.2.4 | Viens animēts Windows instalētājs abām programmām (x64/ARM64), atsevišķie faili vienā ZIP | ✅ |
| 1.2.5 | Atjaunināšana sekundēs bez instalētāja: lejupielāde fonā, viens klikšķis, darbojošās spēles turpinās | ✅ |
| 1.2.6 | Flutter programma sistēmās Linux un macOS, katrai savs instalētājs: Linux (.run) un macOS (.dmg) | ✅ |
| 1.2.7 | Steam pierakstīšanās pārdzīvo atjauninājumus, pierakstīšanās loga aizvēršana vairs nebloķē pogu | ✅ |
| 1.2.8 | Steam profila pārbaude atkal aptver visu katalogu (vispirms skaits, 429 palēnina) | ✅ |
| 1.2.9 | Paša Steam steamclient64.dll visur ir noklusējums (spēles DLL = atkļūdošanas opcija) | ✅ |
| 1.3.0 | Katrs izvietojums nosauc savu versiju, robu vairs nav | ✅ |
| 1.3.1 | Visas kešatmiņas vienā SQLite failā (steam_cache.db), kešatmiņas pārvaldība iestatījumos | ✅ |
| 1.3.2 | Pilns 1.3.1 Windows laidiens (Flutter testi arī sistēmā Windows) | ✅ |
| 1.3.3 | Abās programmās vienmēr jaunākais SQLite, versija redzama kešatmiņas pārvaldībā | ✅ |
| 1.3.4 | Kešatmiņas pārvaldība tiešraidē un pareiza, bezmaksas pakotņu kešatmiņa ar visiem veidiem | ✅ |
| 1.3.5 | Windows instalētāja priekšskatījums katram izmaiņu pieprasījumam (izmēģināt pirms laidiena) | ✅ |
| 1.3.6 | Visu noslēpumu AES-256 šifrēšana katrā sistēmā + pārcelšanās pakotne (Argon2id) | ✅ |
| 1.3.7 | Statistikas un sasniegumu redaktors (mainīt vērtības kā SAM/SGI, rezerves kopijas, 20 opcijas) | ✅ |
| 1.3.8 | Idlošanas grafiki: kad kura funkcija drīkst darboties (kārtulas, katrai funkcijai, datumu diapazons) | ✅ |
| 1.3.9 | Saglabājumu vietas ārpus Steam mākoņa no Ludusavi datubāzes | ✅ |
| 1.4.0 | Python saskarne 17 valodās, seko sistēmas valodai | ✅ |
| 1.4.1 | Saglabājumu redaktors (JSON/INI/XML/plist/SQLite/reģistrs/hex, rezerves kopija pirms katras izmaiņas, 22 opcijas) | ✅ |
| 1.4.2 | Īsta iPhone lietotne ar Liquid Glass (iOS 26), jaunas lietotņu ikonas, 26 dizaina opcijas | ✅ |
| 1.4.3 | Flutter saskarne 17 valodās, seko sistēmas valodai | ✅ |
| 1.4.4 | Labojums: Python logs sastinga pie "Meklēt atjauninājumus" | ✅ |
| 1.4.5 | Labojums: bezmaksas pakotnēs vairs nav neizdotu ("Coming soon") spēļu | ✅ |
| 1.4.6 | Kešatmiņa un Steam katalogs vienuviet, profila pārbaude vairs nesākas no jauna ar bibliotēku | ✅ |
| 1.4.7 | Sava saglabājumu cilne: pārmeklēt visu bibliotēku, rediģēt, dublēt vai atvērt saglabājumus ar vienu klikšķi; labais klikšķis → rediģēt saglabājumu | ✅ |
| 1.4.8 | Labojums: peles ritenītis ritināja arī logu aiz dialoga | ✅ |
| 1.4.9 | Veikala meklēšanas cilne: viss Steam katalogs, filtri, veidnes, piederošo spēļu slēpšana | ✅ |
| 1.5.0 | Atjaunināšanas logs rāda kopīgās izmaiņas; viena klikšķa atjaunināšana instalācijām visiem lietotājiem | ✅ |
| 1.5.1 | Bezmaksas pakotnes: smalks filtrs pēc vērtējuma, birkām un valodas, izmēģinājuma spēles, pauze, kamēr spēlējat | ✅ |
| 1.5.2 | Idlošana ietur pauzi, kamēr spēlējat citā ierīcē (piemēram, Steam Deck) | ✅ |
| 1.5.3 | Kolekcijas piepildās pašas pēc kārtulām (demoversijas, 100 %, žanrs, birkas, vērtējums …), ar priekšskatījumu un rezerves kopiju | ✅ |
| 1.5.4 | Atbloķēšanas temps kā īstā spēlēšanā: secība un pauzes no pasaules rādītājiem vai drauga publiskā profila | ✅ |
| 1.5.5 | Komandrinda un servera režīms bez loga, kā arī Docker attēls ar Steam | ✅ |
| 1.5.6 | MI palīgi arī Flutter programmā; īsts Claude spraudnis katrā laidienā; savienošanas logs ar lampiņām | ✅ |
| 1.5.7 | Saglabājumi vienkāršiem vārdiem, kodu izvēlne 20 spēlēm, modifikācijas no to pašu GitHub repozitorijiem (tikai bezsaistes spēles) | ✅ |
| 1.5.8 | Jauns Python logs (Qt) ar dizainiem, skrejošo gaismu un plūstošu ritināšanu; klasiskais logs paliek pieejams | ✅ |
| 1.5.9 | Pārslēgšanās starp saviem Steam kontiem bez paroles; katram kontam savi saraksti un iestatījumi | ✅ |
| 1.6.0 | Viens animēts instalētājs sistēmai Linux: abas programmas, x86_64 un ARM64 vienā failā | ✅ |
| 1.6.1 | Kolekcijas kārtis, inventārs un kopienas tirgus vienā logā: cenas, dārgakmeņu vērtības, trūkstošās kārtis, pārdošana tikai pēc jūsu “jā” | ✅ |
| 1.6.2 | Steam pasākumu palīgs: ko izpārdošana dod bez maksas, kas vēl ir atvērts, datumi un atgādinājumi; atklājumu rinda pēc pieprasījuma | ✅ |
| 1.6.3 | Pārvaldīt ekrānuzņēmumus (dublēt, atjaunot, eksportēt, pievienot) un darbnīcas failus, arī atinstalētu spēļu pārpalikumus | ✅ |
| 1.6.4 | Idlošanas mērķis “tik ilgi, cik cilvēkiem vajag, lai spēli izietu” (IGDB vai savi laiki) ar bibliotēkas kolonnu | ✅ |
| 1.6.5 | Ātrākie 100 % jūsu bibliotēkā, ceļvežu meklēšana katram sasniegumam, jūsu atbloķējumu diagramma laika gaitā | ✅ |
| 1.6.6 | Brīvās sasniegumu vietas izmantot spēles laikam | ✅ |
| 1.6.7 | Flutter programma: lietojama uzreiz pēc atjaunināšanas, darbojošās spēles paliek redzamas, logs atveras pareizajā monitorā | ✅ |
| 1.6.8 | Trūkstošie spēļu attēli papildināti no Steam un SteamGridDB, attēli Python bibliotēkas sarakstā | ✅ |
| 1.6.9 | Steam ģimene: aizņemtas spēles ar to īpašnieku un piesardzīgi noteikumi to idlošanai | ✅ |
| 1.7.0 | Visas jaunās funkcijas pārbaudītas kopā: salabotas kopīgās vietas, mazi logi un palikušie vācu teksti | ✅ |
| 1.7.1 | Atjaunināšanas logs ar visu izmaiņu žurnālu jūsu valodā; nepabeigti laidieni tiek izlaisti | ✅ |
| 1.7.2 | Jaunais logs: plūstoša ritināšana, filtri bez gaidīšanas, attēli nolasīti uz priekšu; spēles darbojas tālāk, kad maināt logu | ✅ |
| 1.7.3 | Instalētājs atjaunina, kamēr spēles darbojas | ✅ |
| 1.7.4 | Visa Steam veikala attēli iepriekš, ja gribat: vispirms izmērīts lielums, pauze un turpināšana | ✅ |
| 1.7.5 | Spēles bez licences skaitās pārbaudītas, nevis mūžīgi atvērtas | ✅ |
| 1.7.6 | Rindu numuri katra spēļu saraksta kreisajā malā, tikai orientieris ritināšanai | ✅ |
| 1.7.7 | Automātiski atjauninājumi: izslēgti, tikai lejupielādēt vai instalēt pašiem, ar saviem meklēšanas laikiem un bez Windows jautājuma | ✅ |
| 1.7.8 | Veikala attēli atkal ielādējas pēc tam, kad Steam pārcēla attēlu serveri, un kļūdas nosauc īsto iemeslu | ✅ |
| 1.7.9 | Jaunais logs ir sakārtots un kompakts: savi izvēlnes ieraksti, centrēti iestatījumi, tālummaiņa sarakstiem un logam | ✅ |
| 1.8.0 | Automātiski atjauninājumi vairs negaida bezmaksas pakotnes, kas pēc tam turpina no tās pašas vietas | ✅ |
| 1.8.1 | Bezmaksas pakotnes pēc atjauninājuma turpina arī tad, ja Steam pierakstīšanās nav saglabāta | ✅ |
| 1.8.2 | Spēles laiks tiek skaitīts vienreiz: pareizas stundas pēc atjauninājuma, apturēšanas vai pauzes | ✅ |
| 1.8.3 | Visas mapes vienā pārskatā: katru var pārcelt uz savu vietu, droši nokopētu un salīdzinātu | ✅ |
| 1.8.4 | Jaunas bezmaksas pakotnes ierodas tiešraidē no Steam izmaiņu saraksta un nonāk rindas priekšgalā | ✅ |
| 1.8.5 | Par atjauninājumiem var paziņot ar push, nevis tos meklēt; noteiktais meklēšanas laiks ir prom | ✅ |
| 1.8.6 | Pēc atjauninājuma logs atgriežas maksimizēts un savā monitorā, pat ja bija minimizēts | ✅ |
| 1.8.7 | Ikona blakus pulkstenim ir tur, kamēr programma darbojas | ✅ |
| 1.8.8 | Push ziņojumi uz tālruni arī tad, kad tālruņa lietotne ir aizvērta, un trauksme, kad dators apklust | ✅ |
| 1.8.9 | Kāršu tirgus: augstākais pirkšanas pieprasījums, jaunas cenas saviem piedāvājumiem, kāršu paku izgatavošana un atvēršana, salabota pierakstīšanās kopienā | ✅ |
| 1.9.0 | Iziešanas laiks, Steam Deck un ProtonDB veikala meklēšanā un kolekciju kārtulās, veidnes “Pilnībā apgūtas” un “Pamestas” | ✅ |
| 1.9.1 | Nozīmītes rāda, kuras trūkstošās kārtis ir SteamCardExchange bota krājumā, ar saiti (maiņas piedāvājumi netiek sūtīti) | ✅ |
| 1.9.2 | Steam Deck: Decky spraudnis spēļu režīmā rāda idlošanas stāvokli un palaiž vai aptur datoru | ✅ |
| 1.9.3 | Inventārs kā galvenā lapa: filtrējiet, aizsargājiet un pārdodiet visu, ko nekad nelietojat | ✅ |
| 1.9.4 | Signālstieple: programma pati pamana, ja Steam nepieskaita spēles laiku vai rāda citas stundas | ✅ |
| 1.9.5 | Rangu mednieks statistikas lapā: kopējais spēles laiks, atpakaļskaitīšana līdz nākamajam mērķim tiešraidē, savs ranga tituls | ✅ |
| 1.9.6 | Katru rītu ziņojums tālrunī: stundas, jaunas bezmaksas spēles, sasniegumi un kļūdas kopš vakardienas | ✅ |
| 1.9.7 | Viena poga aptur visu, otra arī pavisam aizver programmu | ✅ |
| 1.9.8 | Gada pārskats: jūsu datora personāllieta ar stundām, maiņām un ieteikuma vēstuli, tikai no pierakstītiem datiem | ✅ |
| 1.9.9 | Brīdinājums, kad pats palaižat 33. spēli; idlojoša spēle var atbrīvot vietu | ✅ |
| 2.0.0 | Steam pierakstīšanās atjaunojas laikus; ja tā tomēr beidzas, gaida tikai bezmaksas pakotnes | ✅ |
| 2.0.1 | Rangu mednieks arī klasiskajā logā, visur viens kopējais spēles laiks, Steam ierobežojums paskaidrots jūsu valodā | ✅ |
| 2.0.2 | Daudz mazāk atmiņas: Steam katalogs RAM glabājas tikai vienreiz vai, ja gribat, tikai tā aktīvā daļa | ✅ |
| 2.0.3 | Pierakstīšanās Steam no tālruņa: viens pieskāriens atver Steam lietotni, bezmaksas pakotnes turpina | ✅ |
| 2.0.4 | Ātrāka Python programmas palaišana: vispirms logs, pārskats un darbojošās spēles, pārējais pa vienam | ✅ |
| 2.0.5 | iPhone lietotne: katra kartīte un katra spēle atver lapu, iOS 27 dizains, Live Activity, logrīki, Siri; tādas pašas lapas sistēmā Android | ✅ |
| 2.0.6 | iPhone lietotni tagad sauc *Idle Remote*, demo bez datora, sagatavota TestFlight un AltStore PAL | ✅ |
| 2.0.7 | Plūstošs jaunais Python programmas logs: dizaini, lapas un saraksti reaģē uzreiz, darbojošās spēles ir zaļas | ✅ |
| 2.0.8 | Spēlēšanas saraksti ar līdz 32 mīļākajām spēlēm, kas darbojas, līdz tās apturat, un režīms tikai maksas spēlēm | ✅ |
| 2.0.9 | Datora apgaismojums (RGB): tastatūra, pele un ventilatori rāda loga skrejošo gaismu | ✅ |
| 2.1.0 | Spēles laika saraksts ar cilnēm Visas, Atvērtās, Pabeigtās un Izlaistās, vienmēr tiešraidē | ✅ |
| 2.1.1 | Lētu spēļu paku meklēšana veikalā ar cenu par jaunu spēli, un atzīmētās spēles kopā nonāk Steam grozā | ✅ |
| 2.1.2 | Steam Ladder rangu medniekā: jūsu vieta pasaulē, reģionā un valstī un kuru apdzīsiet nākamo | ✅ |
| 2.1.3 | Mapju pārcelšana: josla kustas visu laiku; uznirstošie logi atveras tur, kur ir programma; viss izmaiņu žurnāls pieejams bezsaistē | ✅ |
| 2.1.4 | Viena attēlu krātuve visiem logiem; spēļu saraksts, vēlmju saraksts, inventārs un cenas ir klāt uzreiz pēc palaišanas; visas kešatmiņas vienā tabulā | ✅ |
| 2.1.5 | Vecas datu mapes pievienošana pēc jaunas Windows instalēšanas: atpazīta un apvienota, nekas nav pārrakstīts | ✅ |
| 2.1.6 | Tālvadība no tālruņa ceļā bez VPN: caur pastkasti jūsu paša bezmaksas Cloudflare kontā; Tailscale paliek kā iespēja ar palīdzību soli pa solim | ✅ |
| 2.1.7 | Idlojošas spēles pašas atbrīvo vietu, kad palaižat spēli, tāpēc paliek 32; pēc atjauninājuma vairs nav 33 spēļu | ✅ |
| 2.1.8 | Sasniegumi izpildes laikā tiek skaitīti vienreiz; spēles laiks un statusa rinda seko atvērtajam skatam; klasiskais logs pārzīmējas bez aizķeršanās | ✅ |
| 2.1.9 | Pakotņu katalogs: katra Steam pakotne kešatmiņas datubāzē, svaiga pēc Steam izmaiņu saraksta | ✅ |
| 2.2.0 | Izmaiņu žurnāla logs: nepabeigtās versijas ir atzīmētas, un katru vecāku versiju var dabūt atpakaļ | ✅ |
| 2.2.1 | Tabula sasniegumu cilnē: bibliotēka, bezmaksas pakotnes un katra Steam spēle, katra ar to, ko skaita Steam profils | ✅ |
| 2.2.2 | Tālvadība no tālruņa: adrešu saraksts pasaka, kā iederas Cloudflare un vai tas ir iestatīts | ✅ |
| 2.2.3 | Tālvadība no tālruņa: viena kartīte mājām un ceļam, nemainīga adrese un tas, kurš ceļš tiek izmantots | ✅ |
| 2.2.4 | Tālruņa lietotne: uzreiz atveras ar galveno datoru, pārskatu var izslēgt, redzams savienojuma ceļš | ✅ |
| 2.2.5 | Jauns README: nozīmītes, programmas ikona un attēli | ✅ |
| 2.2.6 | Tālruņa lietotne: ping poga ar milisekundēm līdz datoram un atpakaļ, izmaiņu žurnāls, pieskaroties lietotnes versijai | ✅ |
| 2.2.7 | Kopīgās vietas: pauzi ietur spēle, kas ir vistālāk no mērķa, gandrīz pabeigta pēc restartēšanas vairs negaida | ✅ |
| 2.2.8 | Viens logs datora programmai, Qt logs; klasiskais logs un Flutter programma datoram saņem atvadu laidienu | ✅ |
| 2.2.9 | Viena programma datoram, 1. daļa: Flutter programma vairs netiek būvēta | ✅ |
| 2.3.0 | Viena programma datoram, 2. daļa: pirmkods noņemts | ✅ |
| 2.3.1 | Viena programma datoram, 3. daļa: pārējais noņemts | ✅ |
| 2.3.2 | Viena programma datoram: Flutter programmas vairs nav komplektā, tālruņa lietotnes paliek | ✅ |
| 2.3.3 | Ping vēsture: katrs mērījums tiek glabāts datorā, abos virzienos, un parādīts tālruņa lietotnē | ✅ |
| 2.3.4 | Jauni attēli README failā: viena programma datoram | ✅ |
| 2.3.5 | Atjauninājumi redzamā vietā: pogas virsraksta joslā, Windows paziņojums ar atpakaļskaitīšanu un kartīte, kamēr logs ir prom | ✅ |
| 2.3.6 | Ikdienas kļūdas: izmantoti faili, spēles, ko Steam atsaka, un pierakstīšanās tirgū | ✅ |
| 2.3.7 | Paziņojumi tieši no tālruņa lietotnes, bez ntfy: sistēmā Android uzreiz, iPhone sagatavots | ✅ |
| 2.3.8 | Inventārs glabāts pastāvīgi: saturs, cenas, cenu vēsture un, ja gribat, viss Steam tirgus | ✅ |
| 2.3.9 | Logs vairs nesastingst, atverot izmaiņu žurnālu | ✅ |
| 2.4.0 | Katra inventāra priekšmeta vēsture: cik jums bija, cik tas maksāja un kad | ✅ |
| 2.4.1 | Palikuši tikai divi nosaukumi: datora programma un tālruņa lietotne | ✅ |
| 2.4.2 | Logs vairs nesastingst, kamēr ielādējas inventārs; Steam tirgus pasaka, ko tas gaida | ✅ |
| 2.4.3 | Visi programmas kešatmiņas iestatījumi sakārtoti vienuviet | ✅ |
| 2.4.4 | Ja gribat, katra Steam tirgus priekšmeta cenu vēsture, un atsevišķi atjaunināšanas intervāli saviem priekšmetiem un visam tirgum | ✅ |
| 2.4.5 | Trūkstoša DLC sasniegumi vairs neaptur izpildi, un programma rāda, kurā DLC ir pārējie un cik tas maksā | ✅ |
| 2.4.6 | Bezmaksas pakotnes meklē bezmaksas DLC katrai spēlei un pievieno tos uzreiz pēc tās | ✅ |
| 2.4.7 | Bezmaksas pakotnes atkal skaita pareizi: vairs nav “vēl neielādētu” pakotņu, kas jau ir sarakstā | ✅ |
| 2.4.8 | Tālruņa lietotne: žurnāls kā mazs terminālis | ✅ |
| 2.4.9 | Rangu mednieks: salīdzināt tikai maksas spēles, stundas tiešraidē iPhone ekrānā | ✅ |
| 2.5.0 | Android lietotne: no pamatiem pārbūvēta Pixel izskatā | ✅ |
| 2.5.1 | Interneta pārtraukums: spēles darbojas tālāk, pēc tam programma salīdzina ar Steam, un informācijas dēlis tālrunī rāda rezultātu | ✅ |
| 2.5.2 | Android lietotne atjaunina sevi pati, tieši blakus izmaiņu žurnālam; iPhone lietotne pasaka, kad ir jauna versija | ✅ |
| 2.5.3 | Mazāk sastingšanas: bezmaksas pakotnes, inventārs un statistika vairs neaizkavē logu | ✅ |
| 2.5.4 | Atbloķēšanas temps pēc īstiem profiliem: vairāki profili, priekšskatījums katrai spēlei, savs profils katrai spēlei, klusas naktis | ✅ |
| 2.5.5 | Saglabājumi spēlēm, kas nav no Steam, un drošākas Windows reģistrā glabātu saglabājumu rezerves kopijas | ✅ |
| 2.5.6 | Ātra palaišana: logs atveras, tiklīdz pārskats ir gatavs, pārējās lapas seko mierīgā brīdī | ✅ |
| 2.5.7 | Tālruņu pārvaldība: visu savienoto tālruņu saraksts, katram savas tiesības (tikai skatīties, vadīt, administrators), atsevišķu tālruņu izrakstīšana | ✅ |
| 2.5.8 | Ziņapmaiņa starp datoru un tālruņiem: privātas un grupu sarakstes, pilnībā šifrētas no gala līdz galam | ✅ |
| 2.5.9 | Sasniegumu kopas ar joslām un savu mērķi; atbloķēšana ar roku izlaiž to, kas nav sasniedzams | ✅ |
| 2.6.0 | Ziņojumi uz Discord, Telegram, Home Assistant vai savu adresi, katram sava ziņojumu izvēle un testa poga | ✅ |
| 2.6.1 | Novērojumu saraksts Steam tirgus priekšmetiem ar cenas signālu datorā un tālrunī | ✅ |
| 2.6.2 | Vairs nav retas avārijas, kad logs atveras vai aizveras | ✅ |
| 2.6.3 | iPhone lietotne: ziņapmaiņa darbojas demo režīmā un pasaka, ja atslēgu saišķis ir aizvērts | ✅ |
| 2.6.4 | Rāda bezmaksas spēles veikalos Epic, GOG un Prime Gaming un ziņo par tām, ar beigu datumu un saiti uz veikala lapu | ✅ |
| 2.6.5 | Liekas kolekcijas kārtis mainīt ar draugiem vienu pret vienu | ✅ |
| 2.6.6 | Pašiznīcināšanās režīms: visa bibliotēka uzreiz | ✅ |
| 2.6.7 | Labots: nepareizi virsraksti iestatījumos | ✅ |
| 2.6.8 | Gada pārskats ar Steam Replay lapu: paša Steam skaitļi blakus programmas skaitļiem | ✅ |
| 2.6.9 | Labots: pašiznīcināšanās režīms Mac datorā | ✅ |
| 2.7.0 | Labots: viens ieraksts Windows uzdevumjoslā un sākuma izvēlnē | ✅ |
| 2.7.1 | Labots: instalētājs vairs nepadodas programmas dēļ, kas jau ir beigusies | ✅ |
| 2.7.2 | Savienojiet tālruni no jebkurienes, caur mobilajiem datiem un ar ieslēgtu VPN | ✅ |
| 2.7.3 | iPhone rāda savu nosaukumu, un jūsu izvēlētās decimālzīmes ir spēkā visur | ✅ |
| 2.7.4 | Žurnāls tālrunī ir tiešraidē un tik garš, cik gribat | ✅ |
| 2.7.5 | Android lietotne: atpakaļ uz vecāku versiju, un jauns nosaukums | ✅ |
| 2.7.6 | Kopējais spēles laiks ar līdz 20 decimālzīmēm, sadalīts līdz pat atosekundēm | ✅ |
| 2.7.7 | Gada pārskats tagad ir arī tālrunī | ✅ |
| 2.7.8 | Pārlūka paplašinājums, kas Steam lapās rāda, cik tālu spēle šeit ir | ✅ |
| 2.7.9 | Dators paliek nomodā, kamēr idlo, un var iemigt, kad viss ir pabeigts | ✅ |
| 2.8.0 | Kauliņš no jūsu pašu bibliotēkas izvēlas, ko šodien spēlēsiet | ✅ |
| 2.8.1 | Iznākšanas kalendārs rāda, kad iznāk jūsu vēlmju saraksta spēles | ✅ |
| 2.8.2 | Tālruņa lietotne: Android 7.0 atkal sasniedz GitHub | ✅ |
| 2.8.3 | Tālruņa lietotne: žurnāls ielādes laikā vairs nepārtrūkst | ✅ |
| 2.8.4 | Rangu mednieks: vienkārša atpakaļskaitīšana, otrs mērķis un kopsumma dienās | ✅ |
| 2.8.5 | Atzīmējiet interneta pārtraukumus kā izlasītus, uzmeklējiet tos vēlāk un redziet visas IP adreses | ✅ |
| 2.8.6 | Signālstieple: cik trūkst, kāpēc un kā to salabot | ✅ |
| 2.8.7 | Tālruņa lietotne: Android tālruņi rāda savu modeli | ✅ |
| 2.8.8 | Tālrunis var pievienot citu tālruni | ✅ |
| 2.8.9 | Tālvadība no tālruņa: viss vienā pārskatāmā lapā, ar vienu QR kodu | ✅ |
| 2.9.0 | Android lietotne: demo bez datora, gatava Google Play veikalam | ✅ |
| 2.9.1 | Iestatīšanas palīgs: soli pa solim cauri svarīgākajiem iestatījumiem | ✅ |
| 2.9.2 | Rangu mednieks: katra nākamā vieta, arī tālu zem pirmā simta | ✅ |
| 2.9.3 | Tālruņa lietotne: garas vērtības vairs nesaspiež tekstu | ✅ |
| 2.9.4 | Tālruņu saraksts: cik vecs ir Android drošības atjauninājums? | ✅ |
| 2.9.5 | Ziņapmaiņa: vienādi iestatījumi visās ierīcēs | ✅ |
| 2.9.6 | Paziņojumi: viens ziņojums 29 vietā un kārtīgāki iestatījumi | ✅ |
| 2.9.7 | Vienādi iestatījumi visās ierīcēs, ne tikai ziņapmaiņā | ✅ |
| 2.9.8 | Programmas iestatījumi tālrunī | ✅ |
| 2.9.9 | Tālruņa lietotne: demo vairs nesajaucas ar jūsu īsto datoru | ✅ |
| 3.0.0 | Steam Ladder pavaicāt vēlreiz ar vienu pieskārienu, tālrunī un datorā | ✅ |
| 3.0.1 | Rangu mednieks: vietas un stundas vienā sarakstā un skaitļu kartītes augšā | ✅ |
| 3.0.2 | Pašiznīcināšanās režīms: instalētās spēles pa īstam, un neviens tālrunis to nedrīkst sākt | ✅ |
| 3.0.3 | Bezmaksas un maksas spēles idlo viena aiz otras, un pirmo sarakstu izvēlaties jūs | ✅ |
| 3.0.4 | Visas atvērtās kolekcijas kārtis vienā piegājienā, ar ziņojumu, kad kārts ir atnākusi | ✅ |
| 3.0.5 | Vienāda lieluma saraksti katrā režīmā un tikai veselas rindas | ✅ |
| 3.0.6 | Viens numurs katrai izmaiņai un lapa palīdzībai un saziņai | ✅ |
| 3.0.7 | Mazas svinības, kad kopējais spēles laiks sasniedz mērķi, datorā un tālrunī | ✅ |
| 3.0.8 | Panākšanas kalkulators spēles laika rangam vienā spēlē | ✅ |
| 3.0.9 | Cik idlošana maksā elektrībā | ✅ |
| 3.1.0 | Android: logrīks sākuma ekrānam | ✅ |
| 3.1.1 | Pasakiet datoram, kas jādara: balss komandas tālruņa lietotnē | ✅ |
| 3.1.2 | Salīdziniet savu spēles laiku ar Steam draugiem | ✅ |
| 3.1.3 | iPhone: logrīks panāk Android | ✅ |
| 3.1.4 | Android un iPhone lietotnes vienā līmenī | ✅ |
| 3.1.5 | Tālruņa iestatījumi jaunā secībā, no paša sākuma visur vienādi | ✅ |
| 3.1.6 | Saglabāšanas poga, nevis visa maiņa uzreiz | ✅ |
| 3.1.7 | Spēles laiks tiek salikts no blokiem, savā lapā | ✅ |
| 3.1.8 | Drošības atradumi pārbaudīti un robi aizvērti | ✅ |
| 3.1.9 | Labojumi spēles laika plāniem un tālruņa lietotnēm | ✅ |
| 3.2.0 | Zaudētie 100 %: pabeigtas spēles, kas dabūja jaunus sasniegumus | ✅ |
| 3.2.1 | Salīdziniet spēles laiku ar draugiem arī tālrunī | ✅ |
| 3.2.2 | Paslēpiet atsevišķas spēles katrā sarakstā | ✅ |
| 3.2.3 | Pārlūka paplašinājums: cena un zemākā cena veikala lapās | ✅ |
| 3.2.4 | Jūsu pašu spēļu jaunumi un ielāpu piezīmes | ✅ |
| 3.2.5 | Pārdodiet visu inventāru savā tempā | ✅ |
| 3.2.6 | Salīdziniet savus sasniegumus ar Steam draugiem | ✅ |
| 3.2.7 | Pērciet trūkstošās kolekcijas kārtis vienā sūtījumā | ✅ |
| 3.2.8 | Labojumi pārdošanai, draugiem, jaunumiem un paslēptajām spēlēm | ✅ |
| 3.2.9 | Neredzams draugiem | ✅ |
| 3.3.0 | Samaksātās cenas | ✅ |
| 3.3.1 | Kāršu sargs | ✅ |
| 3.3.2 | Labojumi kāršu sargam, apturēšanai un kontu maiņai | ✅ |
| 3.3.3 | Vēlmes cenas jūsu vēlmju sarakstam | ✅ |
| 3.3.4 | Saglabājumi dublējas paši | ✅ |
| 3.3.5 | Jūsu Steam līmenis un lētākais ceļš augšup | ✅ |
| 3.3.6 | Drošākas saglabājumu rezerves kopijas, labojumi vēlmes cenām un Steam līmenim | ✅ |
| 3.3.7 | Steam pārbaude pamana, kad Steam kaut ko maina | ✅ |
| 3.3.8 | Ekrānuzņēmumi paši tiek kopēti jūsu mapē | ✅ |
| 3.3.9 | Drošākas ekrānuzņēmumu kopijas un saudzīgāka Steam pārbaude | ✅ |
| 3.4.0 | Kuras spēles var iet, kad disks ir pilns | ✅ |
| 3.4.1 | Dienasgrāmata par to, ko tiešām spēlējāt | ✅ |
| 3.4.2 | “Atbrīvot vietu” un “Spēļu dienasgrāmata” saka vienu un to pašu, un nekas nepazūd bez jautājuma | ✅ |
| 3.4.3 | Trofeju skapis ar jūsu retākajiem sasniegumiem | ✅ |
| 3.4.4 | Nostrādājiet savu kauna kaudzi | ✅ |
| 3.4.5 | “Trofeju skapis” piepildās arī bez sasniegumu režīma, un “Kauna kaudze” zina jūsu īsto tempu | ✅ |
| 3.4.6 | Steam lejupielādes vienā skatienā | ✅ |
| 3.4.7 | Redziet, kuras no jūsu spēlēm vairs nevar nopirkt | ✅ |
| 3.4.8 | Idlošana pēc lejupielādes vienmēr atgriežas, un “Apturēt visu” aptver katru vaicājumu Steam | ✅ |
| 3.4.9 | Redziet, kuru DLC jūsu spēlēm trūkst un cik tie maksā | ✅ |
| 3.5.0 | Skatiet, mainiet un atgūstiet visu savu spēļu palaišanas opcijas | ✅ |
| 3.5.1 | Palaišanas opcijas paliek veselas, paroles paliek paslēptas, un neviens DLC nav aizmirsts | ✅ |
| 3.5.2 | Cik cilvēku šobrīd spēlē jūsu spēles | ✅ |
| 3.5.3 | Skatiet saglabājumus savā Steam mākonī un kopējiet tos uz datoru | ✅ |
| 3.5.4 | Steam mākonis tiek kopēts pa īstam, un spēlētāju skaits zina, kas ir ierasts | ✅ |
| 3.5.5 | Savas piezīmes, vērtējumi un stāvokļi katrai spēlei | ✅ |
| 3.5.6 | Jūsu spēles no citiem veikaliem, salīdzinātas ar Steam | ✅ |
| 3.5.7 | Piezīmes nekad netiek pārrakstītas, un neviens palaidējs nezaudē savas spēles | ✅ |
| 3.5.8 | Programmas, kas sākas un beidzas kopā ar jūsu spēlēm | ✅ |
| 3.5.9 | Uzraugiet un saglabājiet savas darbnīcas modifikācijas | ✅ |
| 3.6.0 | Katra valoda ir savs fails | ✅ |
| 3.6.1 | Izvēlieties fontu: 60 komplektā, vēl vairāk nekā 1800 pēc pieprasījuma | ✅ |
| 3.6.2 | Valodas paliek, atvienotas modifikācijas nepazūd, programmas palaižas uzticami | ✅ |
| 3.6.3 | Piecas jaunas valodas: indonēziešu, vjetnamiešu, taju, bengāļu un urdu | ✅ |
| 3.6.4 | Pārlūka paplašinājums: tirgus vērtības Steam lapās | ✅ |
| 3.6.5 | Valodas un fonti dzīvo tikai savās mapēs | ✅ |
| 3.6.6 | Fontu kauliņš: cits fonts ik pēc dažām minūtēm, stundām, dienām, nedēļām vai mēnešiem | ✅ |
| 3.6.7 | Spēļu vakars ar Steam draugiem | ✅ |
| 3.6.8 | Klusi atjauninājumi patur darbvirsmas īsceļu, un neizdevies instalētājs to pasaka | ✅ |
| 3.6.9 | Trīs dialekti: bavāriešu, lejasvācu un Šveices vācu | ✅ |
| 3.7.0 | Spēļu vakars pazīst jaunus draugus, pārlūks jautā mierīgi, dialektu sistēmas saņem vācu valodu | ✅ |
| 3.7.1 | Visa tālruņa lietotne reāllaikā | ✅ |
| 3.7.2 | Abi laiki tālrunī: spēlēm, kas jums ir tagad, un kopā ar visām bezmaksas pakotnēm | ✅ |
| 3.7.3 | Steam pierakstīšanās ar tālruni atkal darbojas, ar brīdinājumu, pirms tā beidzas | ✅ |
| 3.7.4 | Jauna sākumlapa vietnē GitHub, saprotama vienā skatienā | ✅ |
| 3.7.5 | Steam līmenis un kolekcijas kārtis atkal atrod jūsu nozīmītes | ✅ |
| 3.7.6 | Katrs saraksts aizpilda logu, lai cik liels tas būtu | ✅ |
| 3.7.7 | Pilnekrānam ir redzama izeja, un otrā palaišana neatver otru programmu | ✅ |
| 3.7.8 | Jauns reklāmkarogs: bezgalīgs tērauda stieples mezgls | ✅ |
| 3.7.9 | Nozīmītes sākumlapā atkal ir kārtībā | ✅ |
| 3.8.0 | Reklāmkarogs tagad kustas | ✅ |
| 3.8.1 | Dialekti no sākumlapas pārceļas uz viki | ✅ |
| 3.8.2 | Jauna valoda: spāņu (Latīņamerika) | ✅ |
| 3.8.3 | Viena noraidīta pakotne vairs neaiztur visas pārējās bezmaksas pakotnes | ✅ |
| 3.8.4 | Jūs nosakāt, cik nejaušu pakotņu tiek pārbaudīts pēc noraidījuma | ✅ |
| 3.8.5 | Divpadsmit sīkumi no vecā loga ir atpakaļ | ✅ |
| 3.8.6 | Jauna valoda: portugāļu (Portugāle) | ✅ |
| 3.8.7 | Jauna valoda: malajiešu | ✅ |
| 3.8.8 | Jauna valoda: čehu | ✅ |
| 3.8.9 | Jauna valoda: ungāru | ✅ |
| 3.9.0 | Jauna valoda: rumāņu | ✅ |
| 3.9.1 | Jauna valoda: zviedru | ✅ |
| 3.9.2 | Jauna valoda: grieķu | ✅ |
| 3.9.3 | Jauna valoda: bulgāru | ✅ |
| 3.9.4 | Logs paliek sasniedzams, kad monitorus izslēdz un ieslēdz | ✅ |
| 3.9.5 | Jauna valoda: dāņu | ✅ |
| 3.9.6 | Jauna valoda: somu | ✅ |
| 3.9.7 | Jauna valoda: norvēģu bukmols | ✅ |
| 3.9.8 | Pirkt trūkstošās kārtis: dators nolasa katra komplekta cenas | ✅ |
| 3.9.9 | iPhone tālrunī tikai viena Live Activity katram datoram | ✅ |
| 4.0.0 | Dzīvais mezgls pārskatā un jauna lietotnes ikona | ✅ |
| 4.0.1 | Pirkt trūkstošās kārtis: pabeidziet iesāktos komplektus un redziet, ko tas dod jūsu Steam līmenim | ✅ |
| 4.0.2 | Tālruņa lietotne paziņo par jaunām versijām | ✅ |
| 4.0.3 | Pagriežot tālruni, vairs nekas nepazūd | ✅ |
| 4.0.4 | 404: jaunās funkcijas nav atrastas | ✅ |
| 4.0.5 | Programma vairs nesastingst | ✅ |
| 4.0.6 | Demoversijas paliek ārpusē, un tām ir sava rūtiņa | ✅ |
| 4.0.7 | Steam Ladder: slēdzis Patreon atbalstītājiem un viss rangs | ✅ |
| 4.0.8 | Jauna valoda: horvātu | ✅ |
| 4.0.9 | Jauna valoda: slovāku | ✅ |
| 4.1.0 | Jauna valoda: lietuviešu | ✅ |
| 4.1.1 | Jauna valoda: slovēņu | ✅ |
| 4.1.2 | Jauna valoda: latviešu | ✅ |
| 4.1.3 | Jauna valoda: igauņu | ✅ |
| 4.1.4 | Jauna valoda: īru | ✅ |
