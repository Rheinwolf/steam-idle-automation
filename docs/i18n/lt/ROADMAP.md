# Planas

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · **Lietuvių** · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Atgal į pradžios puslapį](README.md)

Kiekviena versija ir tai, ką ji atnešė. Išsamiau – [pakeitimų sąraše](CHANGELOG.md).

| Versija | Turinys | Būsena |
|---|---|---|
| 0.0.1 | Pirmasis įrašas: saugykla su README | ✅ |
| 0.0.2 | Projekto karkasas, licencija, dokumentacija, vertimai | ✅ |
| 0.0.3 | Pataisyta: leidimo eiga SHA-256 saugyklai | ✅ |
| 0.0.4 | Fono procesas (`steam_api64.dll` per `ctypes`, kelios SDK versijos, pasiekimai pasirinktinai) | ✅ |
| 0.0.5 | Tkinter sąsaja, bibliotekos įkėlimas, filtrai, eilė, eigos failas, `start.bat` | ✅ |
| 0.0.6 | Šiuolaikiška tamsi sąsaja su tiesiogine apžvalga: veikiantys žaidimai, likęs laikas, eigos juostos | ✅ |
| 0.0.7 | Tikslinis žaidimo laikas: kiekvienas žaidimas veikia tik vos viršydamas tikslą, trumpiausias pirmas | ✅ |
| 0.0.8 | Režimas „Tik pasiekimai“: atrakinti pasiekimus neidlinant žaidimo laiko | ✅ |
| 0.0.9 | Visa biblioteka: nemokamos licencijos, įdiegtos programos ir įrankiai, savi AppID, filtrai, visos bibliotekos eiga | ✅ |
| 0.1.0 | Visa vietinė Steam biblioteka (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), savaiminė `steam_api64.dll`, Portable ir diegyklė `.exe` | ✅ |
| 0.1.1 | Pataisyta: Windows leidimo greitasis testas GitHub Actions | ✅ |
| 0.1.2 | Pataisyta: pasiekimai su Steam SDK 1.35–1.49 DLL (per ISteamClient) | ✅ |
| 0.1.3 | Pasiekimų tempas (daugiausia vienam žaidimui + pauzė sekundėmis) ir pasirenkamas bendras duomenų aplankas (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Visa pasiekimų apžvalga (`unlocked / total`, eigos juostos, nebaigti ir baigti žaidimai, tiesioginis atnaujinimas) | ✅ |
| 0.1.5 | Paleidimo mygtukas, žinantis dabartinį režimą, pasiekimų tempo peržiūra | ✅ |
| 0.1.6 | Atskiras pasiekimų skaičius vienu metu (`Games at once`, iš pradžių 1), nepriklausomas nuo žaidimo laiko idlinimo | ✅ |
| 0.1.7 | API raktas nebūtinas (akimirksnio vietinės Steam programos režimas + privalumų ir trūkumų palyginimas, mišrus API režimas lieka) | ✅ |
| 0.1.8 | Savaiminis Steam likučių valymas (tuščias šešėliuoklių podėlis ir našlaičiai registro įrašai po pašalintų žaidimų), patarimas sąsajoje ir Steam paleidimas iš naujo vienu spustelėjimu | ✅ |
| 0.1.9 | **🎁 Nemokami paketai ir savaiminė grandinė:** išsami nemokamų paketų paieška ir filtrai (VISI / be demonstracinių / pasiekimai / SteamDB importas) → pasiimti (50/val. fone) → įkelti iš naujo → pasiekimai → žaidimo laikas | ✅ |
| 0.2.0 | **🎁 Tiesioginė nemokamų paketų apžvalga ir rikiavimas pagal daugiausia pasiekimų:** 6 stulpelių spalvota tiesioginė lentelė, rikiavimas `🏆 Most Achievements first`, CookieJar seanso pataisa, `✔ Test session` ir patikimas 50/val. poilsio atpažinimas | ✅ |
| 0.2.1 | **🎁 Nemokami paketai apžvalgoje, nustatymų tvarka ir savaiminis poilsio tikrinimas:** glaustas nemokamų paketų rodinys apžvalgoje (`⏱` / `🏆` / `🎁`), seanso ir grandinės nustatymai perkelti į nustatymus, derinamas 60 s savaiminis poilsio bandymas ir paleidimas nuo pradžios nieko neprarandant | ✅ |
| 0.2.2 | **Bendros 32 vietos, atskiras paleidimas ir stabdymas, `0 = off` / begalinis režimas ir tiesioginis VISŲ nemokamų paketų srautas su podėliu:** atskiros žaidimo laiko / pasiekimų / nemokamų paketų eigos su `32/32` įspėjimu, pašalintas senas pasiekimų langelis prieduose, tiesioginis srautas tikruoju laiku ir podėlis diske `free_cache.json` VISIEMS nemokamiems paketams be `x/50` porcijos ribos | ✅ |
| 0.2.3 | **Besimokantis likusio laiko spėjimas visuose 3 režimuose (`eta_stats.json`):** trukmė ir pabaigos data bei laikas žaidimo laikui, pasiekimams ir nemokamiems paketams (kelių dienų ritmo mokymasis, apsaugotas nuo šuolių ir laikui bėgant vis tikslesnis) + tiesioginis likęs paieškos laikas | ✅ |
| 0.2.4 | **Virtualios viso katalogo lentelės (`VirtualTable`, 60 FPS su daugiau nei 66 000 eilučių):** pašalinta 450 eilučių rodymo riba, todėl galima slinkti per kiekvieną įkeltą nemokamą paketą su eilės stulpeliu `#` ir tiesioginiu ribų rodikliu (`Rows 1–18 of 66,122`), be to, virtualios žaidimo laiko ir pasiekimų lentelės bei `packageinfo.vdf` paieška podėlyje | ✅ |
| 0.2.5 | **Savaiminis atnaujinimas (paleidžiant ir veikiant) + budėjimo režimas:** biblioteka visada atnaujinama paleidžiant, reguliariai veikiant (derinama, iš pradžių kas 3 min.) ir savaime, kai nemokami paketai pasiima naujų žaidimų – baigtos žaidimo laiko ir pasiekimų eigos lieka **⏸ Budėjimas** būsenos ir laukia naujų žaidimų, kol sustabdysite patys | ✅ |
| 0.2.6 | **Atspari 100 % nemokamų paketų paieška:** kantrus savaiminis tęsimas po `HTTP 429` su tiesioginiu atgaliniu skaičiavimu ir prisitaikančiu tempu, savaiminiai kartojimai po `5xx` / laiko pabaigos / `IncompleteRead` ir tuščių puslapių katalogo viduryje, todėl 10 000–66 000 ir daugiau elementų paieška pasiekia 100 % nesustodama anksčiau | ✅ |
| 0.2.7 | **Eilutės paryškinimas + dvigubas spustelėjimas į Steam, UTF-8 pataisa fono procesui ir nuosekli 100 % paieška:** spustelėta eilutė paryškinama per visus stulpelius, o dvigubas spustelėjimas (`Enter`) atidaro jos Steam parduotuvės puslapį; pataisyta fono proceso `cp1252` strigtis dėl Unicode pasiekimų pavadinimų; nuosekli `Released_DESC` katalogo paieška (be ~30 % dublikatų pagal aktualumą) + netrukdantis įspėjimas apie per naktį pasibaigusį seansą | ✅ |
| 0.2.8 | **Įdėtas Steam prisijungimas mažojoje naršyklėje ir savaiminis seanso atnaujinimas kas 24 val. (`steam_login.py`):** vienu spustelėjimu atsidarantis `🌐 Steam Login` langas be rėmų (Edge/Chrome/Brave) savaime paima ir patikrina `sessionid` + `steamLoginSecure` be F12 DevTools, be to, tylus slapukų atnaujinimas fone kas 24 val., kai įjungta „Remember me“ | ✅ |
| 0.2.9 | **Mažosios naršyklės pataisa dėl Edge pasileidimo iš naujo sistemoje Windows 11:** pataiso per ankstyvą nutraukimą dėl Edge suderinamumo sluoksnio (`--edge-skip-compat-layer-relaunch`), per CDP seka, ar naršyklė gyva, tvarkingai uždaro per `Browser.close` be našlaičių procesų ir nukreipia į Steam parduotuvės pradžią, o ne į `/account/licenses/` | ✅ |
| 0.3.0 | **Derinamas nuolatinis derinimo žurnalas (`debug_log.py`):** 3 pasirenkami failo žurnalo lygiai (**Išjungta** / **Tik svarbu** / **Viskas** – visas pėdsakas su `worker --debug`, HTTP/CDP/vietų/strigčių kabliukais), rašantys į vieną ištisinį `steam_idle.log` su tuščia eilute po kiekvieno paleidimo, savaiminis paslapčių užtušavimas ir greita **📜 Žurnalas** kortelės įrankių juosta | ✅ |
| 0.3.1 | **Savaiminis praleidimas po 3 kartų, saugus per poilsį, ir spustelimas praleistųjų langas:** savaime praleidžia atskirus nepasiimamus ar regione užrakintus nemokamus paketus po 3 patvirtintų atmetimų ne dėl poilsio (poilsio bandymai keičiami, kad niekas nestrigtų), tikslias priežastis saugo faile `claimed_free.json` ir padaro **`X skipped ↗`** po **Pridėta** spustelimą, su kategorijų filtru, paieška, Steam parduotuvės nuoroda ir **↻ Bandyti dar kartą** | ✅ |
| 0.3.2 | **Visada matomos, didesnės, ryškios slinkties juostos:** rankenėlė ne mažesnė kaip 10 % aukščio (`virtual_table.py`), todėl 25 000–100 000 ir daugiau eilučių sąrašuose ji nebesusitraukia iki 1 px, visos slinkties juostos tampa nuolatinės, ~19 px, plieno mėlynumo Steam stiliaus su griebimo brūkšneliais, dedamos pirmos, kad nebūtų nukirptos, ir pakeičia pasislepiančią žurnalo kortelės juostą | ✅ |
| 0.3.3 | **Nemokamų paketų praleidimas ranka dešiniuoju mygtuku:** dešiniuoju mygtuku spustelėkite paketo eilutę, kad jį praleistumėte (arba tai anuliuotumėte), atidarytumėte jo Steam puslapį ar nukopijuotumėte AppID/SubID — veikia iškart, net per poilsį, ir matoma ties **👤 Praleista ranka** spustelimame **`X skipped ↗`** lange | ✅ |
| 0.3.4 | **Atsitiktinis viso katalogo bandymas prieš 3 ir daugiau užblokuotų iš eilės:** prieš skelbiant poilsį po 3 `HTTP 500` iš eilės, išbandomi iki 2 naujų atsitiktinių paketų iš viso katalogo — taip išeinama iš aklavietės net tada, kai viršuje yra daugiau nei 10 regione užrakintų žaidimų iš eilės (poilsio bandymai irgi parenkami atsitiktinai) | ✅ |
| 0.3.5 | **Nepavykusių atsitiktinių bandymų tvarkymas ir aiškesnės lentelės spalvos:** nepavykę atsitiktiniai ir poilsio bandymai iškart grąžinami į `"waiting"` savo pirmykštėje vietoje (be užstrigusių žalių eilučių), sąsaja atnaujinama be lenktynių; šilta gintaro spalva vykstančioms užklausoms, žalia – tik pridėtiems paketams | ✅ |
| 0.3.6 | **Derinama pasiekimų atrakinimo ir apžvalgos tvarka (7 būdai + permaišymas veikiant):** tvarkos sąrašas kortelėje **🏆 Pasiekimai** ir nustatymuose (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`), eilė perrikiuojama veikiant | ✅ |
| 0.3.7 | **Pasiekimų lentelė ir eilė sutampa 1:1, grąžinimas į eilę dešiniuoju mygtuku:** jau patikrinti žaidimai su serverio apsaugotais pasiekimais tvarkingai rodomi ties `✔ checked (protected)` po tikrai nebaigtais žaidimais (paleidus ar sustabdžius niekas nešokinėja), dešiniuoju mygtuku **↻ Iš naujo patikrinti pasiekimus** | ✅ |
| 0.3.8 | **Stabilus leidimas visoms sistemoms (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 ir ARM64):** visa Steamworks sistemoms macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 ir `libsteam_api.so` ELF64), Steam aplankai (ir Flatpak/Snap), macOS/Linux sąsajos pataisymai, `.dmg` / `.tar.gz` / `.deb` pakavimas ir CI/leidimų grandinė 4 sistemoms | ✅ |
| 0.3.9 | **Tamsi neaktyvaus Windows lango antraštė, tvarkingi sąrašai ir vieno elemento paleidimas dešiniuoju mygtuku:** sisteminė tamsi Windows 10/11 DWM antraštės juosta, kuri lieka tamsi ir langui neaktyviam, jokio užstringančio mėlyno teksto sąrašuose ir vieno žaidimo ar paketo paleidimas bei pasiėmimas dešiniuoju mygtuku visuose 3 režimuose (**⏱ Žaidimo laikas**, **🏆 Pasiekimai**, **🎁 Nemokami paketai**) | ✅ |
| 0.4.0 | Nemokami paketai naujus žaidimus veikdami perduoda žaidimo laikui ir pasiekimams | ✅ |
| 0.4.1 | Pataisyta: uždarant išdidintą langą nebespustelėjamas už jo esantis langas | ✅ |
| 0.4.2 | Naujas leidimas: savarankiška Flutter/Dart kompiuterio programa | ✅ |
| 0.4.3 | Flutter leidimas: visos Python programos funkcijos ir regresijos testai | ✅ |
| 0.4.4 | Flutter leidimas: visi nustatymai, viršelių podėlis, visas derinimo žurnalas ir Windows diegyklė | ✅ |
| 0.4.5 | Nemokami paketai: tiesioginė statistika, paieškos nustatymai vietoje, 8 rikiavimo tvarkos | ✅ |
| 0.4.6 | Pataisytas nemokamų paketų sąrašas: pasiekimai, rikiavimas, pauzių priežastys, pavadinimai, AppID ir žymėjimas | ✅ |
| 0.4.7 | Flutter: nustatymai, kurie buvo tik išsaugomi, dabar tikrai veikia, saugos klausimai, „Rodyti sąrašą“ ir „Patikrinti seansą“ | ✅ |
| 0.4.8 | Flutter: dešiniojo mygtuko meniu, visas praleistųjų sąrašas, paaiškinimai, savas duomenų aplankas, parduotuvės paieškos tvarka | ✅ |
| 0.4.9 | Flutter programa angliškai ir vokiškai su kalbos perjungikliu | ✅ |
| 0.5.0 | Python programa: nemokamų paketų sąrašo tvarka, būsenų kortelės ir spustelimos plytelės | ✅ |
| 0.5.1 | Žaidimai, kurių Steam neleidžia, pasiekimų eigoje praleidžiami | ✅ |
| 0.5.2 | Atskiros Python ir Flutter diegyklės, teisingi versijų užrašai | ✅ |
| 0.5.3 | Python/Tkinter ir Flutter/Dart tampa dviem atskiromis programomis | ✅ |
| 0.5.4 | Vėl randama visa biblioteka (naujas padalytas Steam appinfo podėlis) | ✅ |
| 0.5.5 | Žaidimo laiko tvarka (pirmiausia liko mažiausiai) ir patikimas sustojimas pasiekus tikslą | ✅ |
| 0.5.6 | Vienas sąrašas paleidimo tvarka, pasiekimų kortelės, Flutter Portable kaip vienas EXE | ✅ |
| 0.5.7 | 📱 Abiejų programų valdymas telefonu | ✅ |
| 0.5.8 | Bendras abiejų programų Setup; kiekvienas Setup kartu ir atnaujina | ✅ |
| 0.5.9 | Paieškos laukelis kiekviename lentelės stulpelyje | ✅ |
| 0.6.0 | Tikroji Steam nemokamų licencijų riba, HTTP 403 pataisa, visi 84 rezultatų kodai | ✅ |
| 0.6.1 | Portable versijos sistemoms Linux (AppImage) ir macOS (ZIP) | ✅ |
| 0.6.2 | Turimi žaidimai iš Steam paskyros, patikra prieš pasiimant, ignoruojamų ir norų sąrašo filtrai | ✅ |
| 0.6.3 | Apsaugoti pasiekimai praleidžiami, pinigų grąžinimo apsauga | ✅ |
| 0.6.4 | Steam prisijungimo slapukai laikomi Windows kredencialų tvarkytuvėje | ✅ |
| 0.6.5 | 📱 Telefono programėlė sistemai Android ir iPhone | ✅ |
| 0.6.6 | Nemokami paketai: tik dalijami žaidimai, demonstracinės versijos tikrai išjungtos | ✅ |
| 0.6.7 | Pasiekimų rodinys kiekvienam žaidimui: atrakinti ar užrakinti atskirus pasiekimus | ✅ |
| 0.6.8 | Natūralus pasiekimų atrakinimas: dažniausi pirmi, atsitiktinės pauzės | ✅ |
| 0.6.9 | Stebėtojo režimas: savaime pasiima laikinai dalijamus žaidimus | ✅ |
| 0.7.0 | Tvarkyti nemokamas licencijas | ✅ |
| 0.7.1 | Kolekcinių kortelių rinkimas | ✅ |
| 0.7.2 | Idlinimas pristabdomas, kol žaidžiate patys | ✅ |
| 0.7.3 | Naudojama pačios Steam steamclient64.dll | ✅ |
| 0.7.4 | Daugelio Steam raktų aktyvinimas iškart | ✅ |
| 0.7.5 | Norų sąrašas ir nuolaidų įspėjimas | ✅ |
| 0.7.6 | Vieta diske ir diegimai | ✅ |
| 0.7.7 | Užšifruotas valdymas telefonu (TLS su sertifikato prisegimu) | ✅ |
| 0.7.8 | Išsaugojimų tvarkytuvė | ✅ |
| 0.7.9 | Veikiantys žaidimai dabartinės eigos neberodo du kartus | ✅ |
| 0.8.0 | Pasirenkamas bibliotekos tvarkymas, sumanesnis nemokamų licencijų valymas | ✅ |
| 0.8.1 | Sumanesnis kelių pakopų likusio laiko spėjimas, besimokantis jūsų ritmo | ✅ |
| 0.8.2 | Sertifikatai iš patikrintų bibliotekų (jokios savos kriptografijos) | ✅ |
| 0.8.3 | Idlinimo tikslas „kaina už valandą“ | ✅ |
| 0.8.4 | Patikrinti naujinimai, saugesnis valdymas telefonu, peržiūrėta kodo patikra | ✅ |
| 0.8.5 | Statistikos skydelis su paskyros verte | ✅ |
| 0.8.6 | Bendruomenės standartai, šablonai ir wiki 17 kalbų | ✅ |
| 0.8.7 | Visa wiki: 12 puslapių 17 kalbų | ✅ |
| 0.8.8 | Wiki kol kas atšaukta | ✅ |
| 0.8.9 | Nemokami paketai tęsia po interneto sutrikimo | ✅ |
| 0.9.0 | Visa wiki: 12 puslapių 17 kalbų | ✅ |
| 0.9.1 | Paleidimas kartu su kompiuteriu, tęsimas po paleidimo iš naujo, signalas telefone dingus kompiuteriui | ✅ |
| 0.9.2 | Atpažįstami DLC ir modifikacijos be pagrindinio žaidimo | ✅ |
| 0.9.3 | Pirmiausia nemokami pagrindiniai žaidimai, mokami praleidžiami, pataisyta „Bandyti praleistus iš naujo“ | ✅ |
| 0.9.4 | Apsaugotų pasiekimų kartojimas, nemokamų paketų įkėlimo iš naujo langas | ✅ |
| 0.9.5 | Nemokamų paketų podėlis išsaugomas skaitomai (po vieną įrašą eilutėje) | ✅ |
| 0.9.6 | Apsaugotų pasiekimų kartojimas iš meniu atskiroje kortelėje | ✅ |
| 0.9.7 | Sąžiningi skaitikliai ieškant, langai atsidaro virš programos lango | ✅ |
| 0.9.8 | Aiški priežastis kiekvienam parduotuvės puslapiui be nemokamos licencijos | ✅ |
| 0.9.9 | Setup pirmiausia uždaro veikiančią programą, palieka darbalaukio nuorodą, Design Alpha išvaizda | ✅ |
| 1.0.0 | Atpažįstama ankstyvoji prieiga, dėl aktyvinimo ribos sprendžia Steam | ✅ |
| 1.0.1 | Design Alpha Setup rodo tiesioginį kopijuojamų failų sąrašą | ✅ |
| 1.0.2 | Strigtims atsparus išsaugojimas abiejose programose, leidimo vartai | ✅ |
| 1.0.3 | Paketai pasiimami tokia tvarka, kokią rodo sąrašas | ✅ |
| 1.0.4 | Kiekvienas leidimas sudaro tiksliai tą įrašą, kuris jį pradėjo | ✅ |
| 1.0.5 | Nebėra klaidingo „seansas baigėsi“ pasiekus Steam ribą | ✅ |
| 1.0.6 | Nustatymų puslapis plačiuose ekranuose iki trijų stulpelių | ✅ |
| 1.0.7 | Bendras likęs laikas visiems trims režimams | ✅ |
| 1.0.8 | Sudėtinis tikslas, tikslo keitimas veikiant | ✅ |
| 1.0.9 | Pasiekimų skaičius kaip Steam profilyje (perjungiama) | ✅ |
| 1.1.0 | 🤖 DI asistentai (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … gali skaityti ir (pasirinktinai) valdyti programą | ✅ |
| 1.1.1 | „Prijungti Claude Desktop“ randa naują Claude duomenų aplanką | ✅ |
| 1.1.2 | Toliau veikia prie laikrodžio (piktograma su apžvalga), prisimena langą | ✅ |
| 1.1.3 | Steam profilio patikra paaiškinta nustatymuose ir gali pradėti iš naujo; pataisytas profilio skaičius | ✅ |
| 1.1.4 | Vėl visas planas, kiekvienas leidimas tampa GitHub deployment | ✅ |
| 1.1.5 | Windows .exe su savu įkėlikliu ir failo duomenimis (leidėjas Rheinwolf), mažiau klaidingų Defender pavojaus signalų | ✅ |
| 1.1.6 | Kiekvienas leidimas gauna ir savo paketą; seni leidimai užregistruoti kaip deployment | ✅ |
| 1.1.7 | Kiekvienas JSON failas skaitomas ir surikiuotas A–Z / 0–∞, nauji įrašai dedami į savo vietą | ✅ |
| 1.1.8 | Abi programos tiesiogiai sistemai Windows ARM64 (Steam procesas lieka x64) | ✅ |
| 1.1.9 | Viso Steam katalogo podėlis (atnaujinti / sudaryti iš naujo) ir atskiras podėlio aplankas | ✅ |
| 1.2.0 | Katalogas apima kiekvieną programą (demonstracines versijas, DLC, modifikacijas …) su parduotuvės duomenimis ir statistikos langu | ✅ |
| 1.2.1 | Vienas bendras pakeitimų sąrašas: bendri pakeitimai rašomi vieną kartą | ✅ |
| 1.2.2 | Telefono susiejimas užšifruotas su Windows, vienkartiniai kodai, kompiuteris vėl randamas, savas TOTP slaptažodis, programėlės pradžios ekranas | ✅ |
| 1.2.3 | Flutter pataisa: senų nustatymų šifravimas nebeužrakina config.json | ✅ |
| 1.2.4 | Vienas animuotas Windows Setup abiem programoms (x64/ARM64), atskiri failai viename ZIP | ✅ |
| 1.2.5 | Naujinimas per kelias sekundes be diegyklės: parsiunčiama fone, vienas spustelėjimas, veikiantys žaidimai tęsia | ✅ |
| 1.2.6 | Flutter programa sistemose Linux ir macOS, po vieną Setup sistemoms Linux (.run) ir macOS (.dmg) | ✅ |
| 1.2.7 | Steam prisijungimas išlieka po naujinimų, uždarius prisijungimo langą mygtukas nebeužstringa | ✅ |
| 1.2.8 | Steam profilio patikra vėl apima visą katalogą (pirmiausia skaičiai, 429 sulėtina) | ✅ |
| 1.2.9 | Visur iš pradžių naudojama pačios Steam steamclient64.dll (žaidimo DLL = derinimo parinktis) | ✅ |
| 1.3.0 | Kiekvienas deployment nurodo savo versiją, spragų nebėra | ✅ |
| 1.3.1 | Visi podėliai viename SQLite faile (steam_cache.db), podėlio tvarkymas nustatymuose | ✅ |
| 1.3.2 | Visas 1.3.1 leidimas sistemai Windows (Flutter testai ir sistemoje Windows) | ✅ |
| 1.3.3 | Visada naujausia SQLite abiejose programose, versija rodoma tvarkant podėlį | ✅ |
| 1.3.4 | Podėlio tvarkymas tiesioginis ir teisingas, nemokamų paketų podėlis su visomis rūšimis | ✅ |
| 1.3.5 | Bandomasis Windows Setup kiekvienam pull request (išbandyti prieš leidimą) | ✅ |
| 1.3.6 | Visų paslapčių AES-256 šifravimas kiekvienoje sistemoje + perkėlimo paketas (Argon2id) | ✅ |
| 1.3.7 | Statistikos ir pasiekimų rengyklė (reikšmės keičiamos kaip SAM/SGI, atsarginės kopijos, 20 parinkčių) | ✅ |
| 1.3.8 | Idlinimo tvarkaraščiai: kada gali veikti kiekviena funkcija (taisyklės, pagal funkciją, datų intervalas) | ✅ |
| 1.3.9 | Išsaugojimų vietos už Steam Cloud ribų iš Ludusavi duomenų bazės | ✅ |
| 1.4.0 | Python sąsaja 17 kalbų, prisitaiko prie sistemos kalbos | ✅ |
| 1.4.1 | Išsaugojimų rengyklė (JSON/INI/XML/plist/SQLite/registras/hex, atsarginė kopija prieš kiekvieną pakeitimą, 22 parinktys) | ✅ |
| 1.4.2 | Savarankiška iPhone programėlė su Liquid Glass (iOS 26), naujos programėlės piktogramos, 26 dizaino parinktys | ✅ |
| 1.4.3 | Flutter sąsaja 17 kalbų, prisitaiko prie sistemos kalbos | ✅ |
| 1.4.4 | Pataisyta: Python langas užstrigdavo ties „Ieškoti naujinimų“ | ✅ |
| 1.4.5 | Pataisyta: nemokamuose paketuose nebėra neišleistų („Netrukus“) žaidimų | ✅ |
| 1.4.6 | Podėlis ir Steam katalogas vienoje vietoje, profilio patikra nebeprasideda iš naujo nuo bibliotekos | ✅ |
| 1.4.7 | Atskira kortelė „Išsaugojimai“: paieška visoje bibliotekoje, redagavimas, kopijavimas ar atidarymas vienu spustelėjimu; dešinysis mygtukas → redaguoti išsaugojimą | ✅ |
| 1.4.8 | Pataisyta: pelės ratukas slinko ir langą už dialogo | ✅ |
| 1.4.9 | Parduotuvės paieškos kortelė: visas Steam katalogas, filtrai, paruoštos paieškos, turimų žaidimų slėpimas | ✅ |
| 1.5.0 | Naujinimo langas rodo bendrus pakeitimus; naujinimas vienu spustelėjimu, kai įdiegta visiems naudotojams | ✅ |
| 1.5.1 | Nemokami paketai: smulkus filtras pagal įvertinimą, žymas ir kalbą, žaidimų bandymai, pauzė, kol žaidžiate | ✅ |
| 1.5.2 | Idlinimas pristabdomas, kol žaidžiate kitame įrenginyje (pvz., Steam Deck) | ✅ |
| 1.5.3 | Kolekcijos pildosi pačios pagal taisykles (demonstracinės versijos, 100 %, žanras, žymos, įvertinimas …), su peržiūra ir atsargine kopija | ✅ |
| 1.5.4 | Atrakinimo tempas kaip žaidžiant: eiliškumas ir pauzės pagal dažnį pasaulyje arba viešą draugo profilį | ✅ |
| 1.5.5 | Komandų eilutė ir serverio režimas be lango, taip pat Docker atvaizdas su Steam | ✅ |
| 1.5.6 | DI asistentai ir Flutter programoje; tikras Claude įskiepis kiekviename leidime; prijungimo langas su lemputėmis | ✅ |
| 1.5.7 | Išsaugojimai paprastais žodžiais, kodų meniu 20 žaidimų, modifikacijos iš jų pačių GitHub saugyklos (tik neprisijungus žaidžiami žaidimai) | ✅ |
| 1.5.8 | Naujas Python langas (Qt) su dizainais, bėgančia šviesa ir sklandžiu slinkimu; klasikinis langas lieka | ✅ |
| 1.5.9 | Persijungimas tarp savų Steam paskyrų be slaptažodžio; kiekviena paskyra su savo sąrašais ir nustatymais | ✅ |
| 1.6.0 | Vienas animuotas Setup sistemai Linux: abi programos, x86_64 ir ARM64 viename faile | ✅ |
| 1.6.1 | Kolekcinės kortelės, inventorius ir turgus viename lange: kainos, brangakmenių vertės, trūkstamos kortelės, parduodama tik jums sutikus | ✅ |
| 1.6.2 | Steam renginių pagalbininkas: ką išpardavimas dalija nemokamai, kas dar liko, datos ir priminimai; atradimų eilė, jei norite | ✅ |
| 1.6.3 | Ekrano kopijų tvarkymas (kopijuoti, sugrąžinti, eksportuoti, pridėti) ir Workshop failai, su pašalintų žaidimų likučiais | ✅ |
| 1.6.4 | Idlinimo tikslas „tiek, kiek žmonėms reikia žaidimui pereiti“ (IGDB arba savi laikai) su bibliotekos stulpeliu | ✅ |
| 1.6.5 | Greičiausi 100 % jūsų bibliotekoje, gidų paieška kiekvienam pasiekimui, atrakinimų diagrama laikui bėgant | ✅ |
| 1.6.6 | Laisvas pasiekimų vietas naudoti žaidimo laikui | ✅ |
| 1.6.7 | Flutter programa: po naujinimo iškart naudojama, veikiantys žaidimai lieka matomi, langas atsidaro tinkamame monitoriuje | ✅ |
| 1.6.8 | Trūkstami žaidimų paveikslėliai papildomi iš Steam ir SteamGridDB, paveikslėliai Python bibliotekos sąraše | ✅ |
| 1.6.9 | Steam šeima: pasiskolinti žaidimai su savininku ir atsargios jų idlinimo taisyklės | ✅ |
| 1.7.0 | Visos naujos funkcijos išbandytos kartu: pataisytos bendros vietos, maži langai ir likę vokiški tekstai | ✅ |
| 1.7.1 | Naujinimo langas su visu pakeitimų sąrašu jūsų kalba; nebaigti leidimai praleidžiami | ✅ |
| 1.7.2 | Naujas langas: sklandus slinkimas, filtrai be laukimo, paveikslėliai įkeliami iš anksto; keičiant langą žaidimai veikia toliau | ✅ |
| 1.7.3 | Setup atnaujina veikiant žaidimams | ✅ |
| 1.7.4 | Jei norite, visos Steam parduotuvės paveikslėliai iš anksto: pirmiausia išmatuojamas dydis, galima pristabdyti ir tęsti | ✅ |
| 1.7.5 | Žaidimai be licencijos laikomi patikrintais, o ne amžinai lieka atviri | ✅ |
| 1.7.6 | Eilučių numeriai kiekvieno žaidimų sąrašo kairiajame krašte, tik orientacijai slenkant | ✅ |
| 1.7.7 | Automatiniai naujinimai: išjungti, tik parsiųsti arba diegti savaime, su savais paieškos laikais ir be Windows klausimo | ✅ |
| 1.7.8 | Parduotuvės paveikslėliai vėl įkeliami Steam perkėlus paveikslėlių serverį, o klaidos nurodo tikrąją priežastį | ✅ |
| 1.7.9 | Naujas langas sutvarkytas ir glaustas: savi meniu įrašai, nustatymai per vidurį, sąrašų ir lango mastelis | ✅ |
| 1.8.0 | Automatiniai naujinimai nebelaukia nemokamų paketų, kurie paskui tęsia ten, kur sustojo | ✅ |
| 1.8.1 | Nemokami paketai po naujinimo tęsia ir tada, kai Steam prisijungimas neišsaugotas | ✅ |
| 1.8.2 | Žaidimo laikas skaičiuojamas vieną kartą: teisingos valandos po naujinimo, sustabdymo ar pauzės | ✅ |
| 1.8.3 | Visi aplankai vienoje apžvalgoje: kiekvieną galima perkelti į savo vietą, saugiai nukopijavus ir palyginus | ✅ |
| 1.8.4 | Nauji nemokami paketai ateina tiesiogiai iš Steam pakeitimų sąrašo ir stoja į eilės pradžią | ✅ |
| 1.8.5 | Apie naujinimus gali pranešti push, jų nebereikia ieškoti; fiksuoto paieškos laiko nebėra | ✅ |
| 1.8.6 | Po naujinimo langas grįžta išdidintas ir savo monitoriuje, net jei buvo sumažintas | ✅ |
| 1.8.7 | Piktograma prie laikrodžio yra tol, kol programa veikia | ✅ |
| 1.8.8 | Push pranešimai į telefoną net uždarius programėlę ir pavojaus signalas, kai kompiuteris nutyla | ✅ |
| 1.8.9 | Kortelių turgus: didžiausias pirkimo užsakymas, naujos savų pasiūlymų kainos, kortelių pakelių gaminimas ir atidarymas, pataisytas prisijungimas prie bendruomenės | ✅ |
| 1.9.0 | Perėjimo laikas, Steam Deck ir ProtonDB parduotuvės paieškoje ir kolekcijų taisyklėse, šablonai „Įveikta“ ir „Mesti“ | ✅ |
| 1.9.1 | Ženkliukai rodo, kurių trūkstamų kortelių turi SteamCardExchange botas, su nuoroda (mainų pasiūlymai nesiunčiami) | ✅ |
| 1.9.2 | Steam Deck: Decky įskiepis žaidimų režime rodo idlinimo būseną ir paleidžia arba sustabdo kompiuterį | ✅ |
| 1.9.3 | Inventorius kaip pagrindinis puslapis: filtruoti, apsaugoti ir parduoti viską, ko niekada nenaudojate | ✅ |
| 1.9.4 | Įspėjamoji viela: programa pati pastebi, kai Steam neprideda žaidimo laiko arba rodo kitas valandas | ✅ |
| 1.9.5 | Reitingo medžiotojas statistikos puslapyje: bendras žaidimo laikas, tiesioginis atgalinis skaičiavimas iki kito tikslo, savas titulas | ✅ |
| 1.9.6 | Kas rytą ataskaita telefone: valandos, nauji nemokami žaidimai, pasiekimai ir klaidos nuo vakar | ✅ |
| 1.9.7 | Vienas mygtukas sustabdo viską, antras dar ir visiškai uždaro programą | ✅ |
| 1.9.8 | Metų apžvalga: jūsų kompiuterio asmens byla su valandomis, pamainomis ir charakteristika, tik iš užrašytų duomenų | ✅ |
| 1.9.9 | Pranešimas, kai patys paleidžiate 33-ią žaidimą; idlinamas žaidimas gali užleisti vietą | ✅ |
| 2.0.0 | Steam prisijungimas laiku atsinaujina pats; jei vis dėlto baigiasi, laukia tik nemokami paketai | ✅ |
| 2.0.1 | Reitingo medžiotojas ir klasikiniame lange, visur vienas bendras žaidimo laikas, Steam riba paaiškinta jūsų kalba | ✅ |
| 2.0.2 | Gerokai mažiau atminties: Steam katalogas RAM yra tik kartą arba, jei norite, tik jo aktyvi dalis | ✅ |
| 2.0.3 | Steam prisijungimas telefonu: vienas bakstelėjimas atidaro programėlę Steam, nemokami paketai tęsia | ✅ |
| 2.0.4 | Greitesnė Python programos pradžia: pirmiausia langas, apžvalga ir veikiantys žaidimai, visa kita po vieną | ✅ |
| 2.0.5 | iPhone programėlė: kiekviena kortelė ir kiekvienas žaidimas atidaro puslapį, iOS 27 dizainas, Live Activity, valdikliai, Siri; tie patys puslapiai sistemoje Android | ✅ |
| 2.0.6 | iPhone programėlė dabar vadinasi *Idle Remote*, demonstracija be kompiuterio, paruošta TestFlight ir AltStore PAL | ✅ |
| 2.0.7 | Sklandus naujas Python programos langas: dizainai, puslapiai ir sąrašai reaguoja iškart, veikiantys žaidimai žali | ✅ |
| 2.0.8 | Iki 32 mėgstamiausių žaidimų grojaraščiai, veikiantys, kol juos sustabdysite, ir režimas tik mokamiems žaidimams | ✅ |
| 2.0.9 | Kompiuterio apšvietimas (RGB): klaviatūra, pelė ir ventiliatoriai rodo bėgančią lango šviesą | ✅ |
| 2.1.0 | Žaidimo laiko sąrašas su kortelėmis „Visi“, „Atviri“, „Baigti“ ir „Praleisti“, visada tiesioginis | ✅ |
| 2.1.1 | Pigių žaidimų paketų paieška parduotuvėje su kaina už naują žaidimą, o pažymėti žaidimai kartu keliauja į Steam krepšelį | ✅ |
| 2.1.2 | Steam Ladder reitingo medžiotojuje: jūsų vieta pasaulyje, regione ir šalyje bei ką aplenksite toliau | ✅ |
| 2.1.3 | Aplankų perkėlimas: juosta juda visą laiką; iššokantys langai atsidaro ten, kur programa; visas pakeitimų sąrašas saugomas vietoje | ✅ |
| 2.1.4 | Viena paveikslėlių saugykla visiems langams; žaidimų sąrašas, norų sąrašas, inventorius ir kainos yra iškart paleidus; visi podėliai vienoje lentelėje | ✅ |
| 2.1.5 | Seno duomenų aplanko prijungimas po naujos Windows: atpažįstamas ir sujungiamas, niekas neperrašoma | ✅ |
| 2.1.6 | Valdymas telefonu ne namuose be VPN: per pašto dėžutę jūsų pačių nemokamoje Cloudflare paskyroje; Tailscale lieka kaip galimybė su nuoseklia pagalba | ✅ |
| 2.1.7 | Idlinami žaidimai patys užleidžia vietą, kai paleidžiate žaidimą, todėl lieka 32; po naujinimo nebebūna 33 žaidimų | ✅ |
| 2.1.8 | Per eigą pasiekimai skaičiuojami vieną kartą; žaidimo laikas ir būsenos eilutė atitinka atvertą rodinį; klasikinis langas perpiešiamas nevėluojant | ✅ |
| 2.1.9 | Paketų katalogas: kiekvienas Steam paketas podėlio duomenų bazėje, atnaujinamas pagal Steam pakeitimų sąrašą | ✅ |
| 2.2.0 | Pakeitimų sąrašo langas: nebaigtos versijos pažymėtos, o kiekvieną senesnę galima susigrąžinti | ✅ |
| 2.2.1 | Lentelė kortelėje „Pasiekimai“: biblioteka, nemokami paketai ir visi Steam žaidimai, prie kiekvieno – kas skaičiuojama Steam profilyje | ✅ |
| 2.2.2 | Valdymas telefonu: adresų sąrašas paaiškina, kuo čia dėta Cloudflare ir ar ji nustatyta | ✅ |
| 2.2.3 | Valdymas telefonu: viena kortelė namams ir kelionei, pastovus adresas ir matyti, kuris kelias naudojamas | ✅ |
| 2.2.4 | Telefono programėlė: iškart atidaro pagrindinį kompiuterį, apžvalgą galima išjungti, rodomas ryšio kelias | ✅ |
| 2.2.5 | Naujas README: ženkleliai, programos piktograma ir paveikslėliai | ✅ |
| 2.2.6 | Telefono programėlė: ping mygtukas su milisekundėmis į kompiuterį ir atgal, pakeitimų sąrašas bakstelėjus programėlės versiją | ✅ |
| 2.2.7 | Bendros vietos: pauzę daro toliausiai nuo tikslo esantis žaidimas, beveik baigtas po paleidimo iš naujo nebelaukia | ✅ |
| 2.2.8 | Vienas kompiuterio programos langas – Qt; klasikinis langas ir kompiuterio Flutter programa gauna atsisveikinimo leidimą | ✅ |
| 2.2.9 | Viena kompiuterio programa, 1 dalis: Flutter programa nebekuriama | ✅ |
| 2.3.0 | Viena kompiuterio programa, 2 dalis: pašalintas pirminis kodas | ✅ |
| 2.3.1 | Viena kompiuterio programa, 3 dalis: pašalinti likučiai | ✅ |
| 2.3.2 | Viena kompiuterio programa: Flutter programos nebėra, telefono programėlės lieka | ✅ |
| 2.3.3 | Ping istorija: kiekvienas matavimas abiem kryptimis saugomas kompiuteryje ir rodomas telefono programėlėje | ✅ |
| 2.3.4 | Nauji README paveikslėliai: viena kompiuterio programa | ✅ |
| 2.3.5 | Naujinimai matomoje vietoje: mygtukai antraštės juostoje, Windows pranešimas su atgaliniu skaičiavimu ir kortelė, kol lango nėra | ✅ |
| 2.3.6 | Kasdienio naudojimo gedimai: užimti failai, Steam neleidžiami žaidimai ir turgaus prisijungimas | ✅ |
| 2.3.7 | Pranešimai tiesiai iš telefono programėlės, be ntfy: sistemoje Android iškart, iPhone paruošta | ✅ |
| 2.3.8 | Inventorius išsaugomas visam laikui: turinys, kainos, kainų istorija ir, jei norite, visas Steam turgus | ✅ |
| 2.3.9 | Atidarius pakeitimų sąrašą langas nebestringa | ✅ |
| 2.4.0 | Kiekvieno inventoriaus daikto istorija: kiek turėjote, kiek kainavo ir kada | ✅ |
| 2.4.1 | Lieka tik du pavadinimai: kompiuterio programa ir telefono programėlė | ✅ |
| 2.4.2 | Įkeliant inventorių langas nebestringa; Steam turgus pasako, ko laukia | ✅ |
| 2.4.3 | Visi programos podėlio nustatymai sutvarkyti vienoje nustatymų vietoje | ✅ |
| 2.4.4 | Jei norite, kiekvieno Steam turgaus daikto kainų istorija ir atskiri atnaujinimo dažniai saviems daiktams bei visam turgui | ✅ |
| 2.4.5 | Trūkstamo DLC pasiekimai nebestabdo eigos, o programa parodo, kuriame DLC yra likę ir kiek jis kainuoja | ✅ |
| 2.4.6 | Nemokami paketai ieško kiekvieno žaidimo nemokamų DLC ir prideda juos iškart po jo | ✅ |
| 2.4.7 | Nemokami paketai vėl skaičiuoja teisingai: nebėra „dar neįkeltų“ paketų, kurie jau yra sąraše | ✅ |
| 2.4.8 | Telefono programėlė: žurnalas kaip mažas terminalas | ✅ |
| 2.4.9 | Reitingo medžiotojas: lyginami tik mokami žaidimai, tiesioginės valandos iPhone | ✅ |
| 2.5.0 | Android programėlė: perdaryta nuo pamatų su Pixel išvaizda | ✅ |
| 2.5.1 | Dingus internetui žaidimai veikia toliau, paskui programa pasilygina su Steam, o lenta telefone parodo rezultatą | ✅ |
| 2.5.2 | Android programėlė atsinaujina pati, šalia pakeitimų sąrašo; iPhone programėlė praneša apie naują versiją | ✅ |
| 2.5.3 | Mažiau strigimų: nemokami paketai, inventorius ir statistika nebestabdo lango | ✅ |
| 2.5.4 | Atrakinimo tempas pagal tikrus profilius: keli profiliai, peržiūra kiekvienam žaidimui, savas profilis žaidimui, ramios naktys | ✅ |
| 2.5.5 | Ne Steam žaidimų išsaugojimai ir saugesnės išsaugojimų Windows registre kopijos | ✅ |
| 2.5.6 | Greita pradžia: langas atsidaro, kai tik paruošta apžvalga, kiti puslapiai atsiranda ramią akimirką | ✅ |
| 2.5.7 | Telefonų tvarkymas: visų susietų telefonų sąrašas, teisės kiekvienam (tik žiūrėti, valdyti, administratorius), atskirų telefonų atsiejimas | ✅ |
| 2.5.8 | Žinutės tarp kompiuterio ir telefonų: asmeniniai ir grupės pokalbiai, šifruojami nuo galo iki galo | ✅ |
| 2.5.9 | Pasiekimų rinkiniai su juostomis ir savu tikslu; atrakinant ranka praleidžiama tai, kas nepasiekiama | ✅ |
| 2.6.0 | Naujienos į Discord, Telegram, Home Assistant ar savą adresą, kiekvienam savas pranešimų pasirinkimas ir bandymo mygtukas | ✅ |
| 2.6.1 | Stebimų Steam turgaus daiktų sąrašas su kainų įspėjimu kompiuteryje ir telefone | ✅ |
| 2.6.2 | Nebėra retos strigties atidarant ar uždarant langą | ✅ |
| 2.6.3 | iPhone programėlė: žinutės veikia ir demonstracijoje, pranešama, kai raktų pakabukas užrakintas | ✅ |
| 2.6.4 | Rodo Epic, GOG ir Prime Gaming nemokamus žaidimus ir apie juos praneša, su pabaigos data ir parduotuvės nuoroda | ✅ |
| 2.6.5 | Atliekamų kolekcinių kortelių mainai su draugais, viena už vieną | ✅ |
| 2.6.6 | Susinaikinimo režimas: visa biblioteka iškart | ✅ |
| 2.6.7 | Pataisyta: neteisingos antraštės nustatymuose | ✅ |
| 2.6.8 | Metų apžvalga su Steam Replay puslapiu: pačios Steam skaičiai greta programos skaičių | ✅ |
| 2.6.9 | Pataisyta: susinaikinimo režimas Mac kompiuteryje | ✅ |
| 2.7.0 | Pataisyta: vienas įrašas Windows užduočių juostoje ir meniu „Pradėti“ | ✅ |
| 2.7.1 | Pataisyta: Setup nebepasiduoda dėl jau pasibaigusios programos | ✅ |
| 2.7.2 | Telefono susiejimas iš bet kur, per mobiliuosius duomenis ir įjungus VPN | ✅ |
| 2.7.3 | iPhone rodo savo paties pavadinimą, o pasirinkti skaitmenys po kablelio galioja visur | ✅ |
| 2.7.4 | Žurnalas telefone tiesioginis ir tokio ilgio, kokio norite | ✅ |
| 2.7.5 | Android programėlė: grįžimas į senesnę versiją ir naujas pavadinimas | ✅ |
| 2.7.6 | Bendras žaidimo laikas iki 20 skaitmenų po kablelio, suskaidytas iki atosekundžių | ✅ |
| 2.7.7 | Metų apžvalga dabar ir telefone | ✅ |
| 2.7.8 | Naršyklės plėtinys, Steam puslapiuose rodantis, kiek žaidimas pažengęs čia | ✅ |
| 2.7.9 | Kompiuteris idlindamas lieka budrus, o viską baigęs gali užmigti | ✅ |
| 2.8.0 | Kauliukas iš jūsų bibliotekos išrenka, ką žaisite šiandien | ✅ |
| 2.8.1 | Išleidimo kalendorius rodo, kada pasirodys jūsų norų sąrašo žaidimai | ✅ |
| 2.8.2 | Telefono programėlė: Android 7.0 vėl pasiekia GitHub | ✅ |
| 2.8.3 | Telefono programėlė: įkeliant žurnalas nebenutrūksta | ✅ |
| 2.8.4 | Reitingo medžiotojas: paprastas atgalinis skaičiavimas, antras tikslas ir bendras laikas dienomis | ✅ |
| 2.8.5 | Interneto sutrikimus galima atžymėti, vėliau peržiūrėti, matyti visus IP adresus | ✅ |
| 2.8.6 | Įspėjamoji viela: kiek trūksta, kodėl ir kaip sutaisyti | ✅ |
| 2.8.7 | Telefono programėlė: Android telefonai rodo savo modelį | ✅ |
| 2.8.8 | Telefonas gali įleisti kitą telefoną | ✅ |
| 2.8.9 | Valdymas telefonu: viskas viename aiškiame puslapyje, su vienu QR kodu | ✅ |
| 2.9.0 | Android programėlė: demonstracija be kompiuterio, paruošta Google Play | ✅ |
| 2.9.1 | Sąrankos asistentas: žingsnis po žingsnio per svarbiausius nustatymus | ✅ |
| 2.9.2 | Reitingo medžiotojas: kiekviena kita vieta, net toli už pirmojo šimto | ✅ |
| 2.9.3 | Telefono programėlė: ilgos reikšmės nebesuspaudžia teksto | ✅ |
| 2.9.4 | Telefonų sąrašas: ar senas Android saugos naujinimas? | ✅ |
| 2.9.5 | Žinutės: vienodi nustatymai visuose įrenginiuose | ✅ |
| 2.9.6 | Pranešimai: viena žinutė vietoj 29 ir tvarkingesni nustatymai | ✅ |
| 2.9.7 | Vienodi nustatymai visuose įrenginiuose, ne tik žinutėse | ✅ |
| 2.9.8 | Programos nustatymai telefone | ✅ |
| 2.9.9 | Telefono programėlė: demonstracija nebesimaišo su tikru kompiuteriu | ✅ |
| 3.0.0 | Steam Ladder klausiama iš naujo vienu bakstelėjimu, telefone ir kompiuteryje | ✅ |
| 3.0.1 | Reitingo medžiotojas: vietos ir valandos viename sąraše, skaičių kortelės viršuje | ✅ |
| 3.0.2 | Susinaikinimo režimas: įdiegti žaidimai iš tikrųjų, ir joks telefonas negali jo paleisti | ✅ |
| 3.0.3 | Nemokami ir mokami žaidimai idlinami vieni po kitų, pirmą sąrašą renkatės patys | ✅ |
| 3.0.4 | Visos dar negautos kolekcinės kortelės vienu ypu, su pranešimu, kai kortelė atkeliauja | ✅ |
| 3.0.5 | Vienodo dydžio sąrašai kiekviename režime ir tik visos eilutės | ✅ |
| 3.0.6 | Vienas numeris kiekvienam pakeitimui ir pagalbos bei kontaktų puslapis | ✅ |
| 3.0.7 | Maža šventė, kai bendras žaidimo laikas pasiekia tikslą, kompiuteryje ir telefone | ✅ |
| 3.0.8 | Pasivijimo skaičiuoklė žaidimo laiko reitingui | ✅ |
| 3.0.9 | Kiek elektros kainuoja idlinimas | ✅ |
| 3.1.0 | Android: pradžios ekrano valdiklis | ✅ |
| 3.1.1 | Pasakykite kompiuteriui, ką daryti: balso komandos telefono programėlėje | ✅ |
| 3.1.2 | Palyginkite žaidimo laiką su Steam draugais | ✅ |
| 3.1.3 | iPhone: valdiklis pasiveja Android | ✅ |
| 3.1.4 | Android ir iPhone programėlės lygiomis teisėmis | ✅ |
| 3.1.5 | Telefono nustatymai nauja tvarka, nuo pradžių visur vienoda | ✅ |
| 3.1.6 | Išsaugojimo mygtukas, kad ne viskas keistųsi iškart | ✅ |
| 3.1.7 | Žaidimo laikas sudedamas iš blokų atskirame puslapyje | ✅ |
| 3.1.8 | Patikrinti saugumo radiniai, užkamšytos spragos | ✅ |
| 3.1.9 | Žaidimo laiko planų ir telefono programėlių pataisymai | ✅ |
| 3.2.0 | Prarasti 100 %: užbaigti žaidimai, gavę naujų pasiekimų | ✅ |
| 3.2.1 | Žaidimo laiko palyginimas su draugais ir telefone | ✅ |
| 3.2.2 | Atskirų žaidimų slėpimas kiekviename sąraše | ✅ |
| 3.2.3 | Naršyklės plėtinys: kaina ir mažiausia kaina parduotuvės puslapiuose | ✅ |
| 3.2.4 | Jūsų žaidimų naujienos ir pataisų aprašai | ✅ |
| 3.2.5 | Viso inventoriaus pardavimas savo tempu | ✅ |
| 3.2.6 | Palyginkite pasiekimus su Steam draugais | ✅ |
| 3.2.7 | Trūkstamų kolekcinių kortelių pirkimas vienu siuntiniu | ✅ |
| 3.2.8 | Pardavimo, draugų, naujienų ir paslėptų žaidimų pataisymai | ✅ |
| 3.2.9 | Nematoma draugams | ✅ |
| 3.3.0 | Sumokėtos kainos | ✅ |
| 3.3.1 | Kortelių sargas | ✅ |
| 3.3.2 | Kortelių sargo, stabdymo ir paskyrų keitimo pataisymai | ✅ |
| 3.3.3 | Pageidaujamos kainos jūsų norų sąrašui | ✅ |
| 3.3.4 | Išsaugojimai kopijuojami patys | ✅ |
| 3.3.5 | Jūsų Steam lygis ir pigiausias kelias aukštyn | ✅ |
| 3.3.6 | Saugesnės išsaugojimų kopijos, pageidaujamų kainų ir Steam lygio pataisymai | ✅ |
| 3.3.7 | Steam patikra pastebi, kai Steam ką nors pakeičia | ✅ |
| 3.3.8 | Ekrano kopijos pačios kopijuojamos į jūsų aplanką | ✅ |
| 3.3.9 | Saugesnis ekrano kopijų kopijavimas ir švelnesnė Steam patikra | ✅ |
| 3.4.0 | Kuriuos žaidimus galima šalinti, kai diskas pilnas | ✅ |
| 3.4.1 | Dienoraštis, ką iš tikrųjų žaidėte | ✅ |
| 3.4.2 | „Atlaisvinti vietos“ ir „Žaidimų dienoraštis“ sako tą patį, ir niekas nedingsta be klausimo | ✅ |
| 3.4.3 | Trofėjų spinta su rečiausiais jūsų pasiekimais | ✅ |
| 3.4.4 | Įveikite savo gėdos krūvą | ✅ |
| 3.4.5 | „Trofėjų spinta“ pildosi be pasiekimų režimo, o „Gėdos krūva“ žino tikrą jūsų tempą | ✅ |
| 3.4.6 | Steam siuntimai vienu žvilgsniu | ✅ |
| 3.4.7 | Pamatykite, kurių jūsų žaidimų nebegalima nusipirkti | ✅ |
| 3.4.8 | Po siuntimo idlinimas visada grįžta, o „Sustabdyti viską“ pasiekia kiekvieną klausimą Steam | ✅ |
| 3.4.9 | Pamatykite, kurių DLC trūksta jūsų žaidimams ir kiek jie kainuoja | ✅ |
| 3.5.0 | Visų žaidimų paleidimo parametrai: peržiūrėti, keisti ir susigrąžinti | ✅ |
| 3.5.1 | Paleidimo parametrai lieka sveiki, slaptažodžiai paslėpti, ir nė vienas DLC nepraleidžiamas | ✅ |
| 3.5.2 | Kiek žmonių dabar žaidžia jūsų žaidimus | ✅ |
| 3.5.3 | Pamatykite išsaugojimus Steam Cloud ir nukopijuokite juos į kompiuterį | ✅ |
| 3.5.4 | Steam Cloud tikrai nukopijuojama, o žaidėjų skaičiai žino, kas įprasta | ✅ |
| 3.5.5 | Savos pastabos, įvertinimai ir būsenos kiekvienam žaidimui | ✅ |
| 3.5.6 | Jūsų žaidimai iš kitų parduotuvių, palyginti su Steam | ✅ |
| 3.5.7 | Pastabos niekada neperrašomos, ir nė viena paleidyklė nepraranda savo žaidimų | ✅ |
| 3.5.8 | Programos, kurios prasideda ir baigiasi kartu su jūsų žaidimais | ✅ |
| 3.5.9 | Stebėkite ir išsaugokite savo Workshop modifikacijas | ✅ |
| 3.6.0 | Kiekviena kalba – atskiras failas | ✅ |
| 3.6.1 | Pasirinkite šriftą: 60 pridėta, dar per 1 800 pagal poreikį | ✅ |
| 3.6.2 | Kalbos lieka, modifikacijos iš atjungto disko neprarandamos, programos pasileidžia patikimai | ✅ |
| 3.6.3 | Penkios naujos kalbos: indoneziečių, vietnamiečių, tajų, bengalų ir urdu | ✅ |
| 3.6.4 | Naršyklės plėtinys: turgaus vertės Steam puslapiuose | ✅ |
| 3.6.5 | Kalbos ir šriftai gyvena tik savo aplankuose | ✅ |
| 3.6.6 | Šriftų kauliukas: kitas šriftas kas kelias minutes, valandas, dienas, savaites ar mėnesius | ✅ |
| 3.6.7 | Žaidimų vakaras su Steam draugais | ✅ |
| 3.6.8 | Tylūs naujinimai palieka darbalaukio nuorodą, nepavykęs Setup tai pasako | ✅ |
| 3.6.9 | Trys tarmės: bavarų, žemaičių vokiečių ir šveicarų vokiečių | ✅ |
| 3.7.0 | Žaidimų vakaras pažįsta naujus draugus, naršyklė klausia ramiai, tarminės sistemos gauna vokiečių kalbą | ✅ |
| 3.7.1 | Visa telefono programėlė tikruoju laiku | ✅ |
| 3.7.2 | Abu laikai telefone: dabar turimiems žaidimams ir su visais nemokamais paketais | ✅ |
| 3.7.3 | Steam prisijungimas telefonu vėl veikia, su įspėjimu prieš jam baigiantis | ✅ |
| 3.7.4 | Naujas GitHub pradžios puslapis, suprantamas vienu žvilgsniu | ✅ |
| 3.7.5 | Steam lygis ir kolekcinės kortelės vėl randa jūsų ženkliukus | ✅ |
| 3.7.6 | Kiekvienas sąrašas užpildo langą, kad ir kokio jis dydžio | ✅ |
| 3.7.7 | Iš viso ekrano yra matomas išėjimas, o antras paleidimas neatidaro antros programos | ✅ |
| 3.7.8 | Naujas baneris: begalinis mazgas iš plieninės vielos | ✅ |
| 3.7.9 | Ženkleliai pradžios puslapyje vėl tvarkingi | ✅ |
| 3.8.0 | Antraštė dabar juda | ✅ |
| 3.8.1 | Tarmės keliasi iš pagrindinio puslapio į vikį | ✅ |
| 3.8.2 | Nauja kalba: ispanų (Lotynų Amerika) | ✅ |
| 3.8.3 | Vienas atmestas paketas nebestabdo visų kitų nemokamų paketų | ✅ |
| 3.8.4 | Patys nustatote, kiek atsitiktinių paketų patikrinama po atsisakymo | ✅ |
| 3.8.5 | Grįžo dvylika senojo lango smulkmenų | ✅ |
| 3.8.6 | Nauja kalba: portugalų (Portugalija) | ✅ |
| 3.8.7 | Nauja kalba: malajiečių | ✅ |
| 3.8.8 | Nauja kalba: čekų | ✅ |
| 3.8.9 | Nauja kalba: vengrų | ✅ |
| 3.9.0 | Nauja kalba: rumunų | ✅ |
| 3.9.1 | Nauja kalba: švedų | ✅ |
| 3.9.2 | Nauja kalba: graikų | ✅ |
| 3.9.3 | Nauja kalba: bulgarų | ✅ |
| 3.9.4 | Langas lieka pasiekiamas, kai monitoriai išjungiami ir įjungiami | ✅ |
| 3.9.5 | Nauja kalba: danų | ✅ |
| 3.9.6 | Nauja kalba: suomių | ✅ |
| 3.9.7 | Nauja kalba: norvegų bukmolas | ✅ |
| 3.9.8 | Pirkti trūkstamas korteles: kompiuteris skaito kiekvieno rinkinio kainas | ✅ |
| 3.9.9 | iPhone telefone tik viena Live Activity vienam kompiuteriui | ✅ |
| 4.0.0 | Gyvas mazgas apžvalgoje ir nauja programos piktograma | ✅ |
| 4.0.1 | Pirkti trūkstamas korteles: užbaikite pradėtus rinkinius ir pažiūrėkite, ką tai duoda jūsų Steam lygiui | ✅ |
| 4.0.2 | Telefono programėlė praneša apie naujas versijas | ✅ |
| 4.0.3 | Pasukus telefoną niekas nebedingsta | ✅ |
| 4.0.4 | 404: naujų funkcijų nerasta | ✅ |
| 4.0.5 | Programa nebeužstringa | ✅ |
| 4.0.6 | Demonstracinės versijos lieka nuošalyje ir turi savo langelį | ✅ |
| 4.0.7 | Steam Ladder: jungiklis Patreon rėmėjams ir visa lyderių lentelė | ✅ |
| 4.0.8 | Nauja kalba: kroatų | ✅ |
| 4.0.9 | Nauja kalba: slovakų | ✅ |
| 4.1.0 | Nauja kalba: lietuvių | ✅ |
| 4.1.1 | Nauja kalba: slovėnų | ✅ |
| 4.1.2 | Nauja kalba: latvių | ✅ |
| 4.1.3 | Nauja kalba: estų | ✅ |
| 4.1.4 | Nauja kalba: airių | ✅ |
