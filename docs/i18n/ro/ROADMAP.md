# Foaie de parcurs

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · **Română** · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Înapoi la pagina principală](README.md)

Fiecare versiune cu ce a adus. Detaliile sunt în [jurnalul modificărilor](CHANGELOG.md).

| Versiune | Conținut | Stare |
|---|---|---|
| 0.0.1 | Primul commit: depozitul cu README-ul lui | ✅ |
| 0.0.2 | Scheletul proiectului, licență, documentație, traduceri | ✅ |
| 0.0.3 | Reparație: fluxul de publicare pentru depozitul SHA-256 | ✅ |
| 0.0.4 | Proces de fundal (`steam_api64.dll` prin `ctypes`, mai multe versiuni SDK, realizări opționale) | ✅ |
| 0.0.5 | Interfață Tkinter, încărcarea bibliotecii, filtre, coadă, fișier de progres, `start.bat` | ✅ |
| 0.0.6 | Interfață modernă întunecată cu prezentare live: jocuri pornite, timp rămas, bare de progres | ✅ |
| 0.0.7 | Țintă de timp de joc: fiecare joc rulează doar până puțin peste țintă, întâi cele mai scurte | ✅ |
| 0.0.8 | Modul „Doar realizări”: deblochează realizări fără timp de joc în idle | ✅ |
| 0.0.9 | Biblioteca întreagă: licențe gratuite, aplicații/instrumente instalate, AppID-uri proprii, filtre, progres pe toată biblioteca | ✅ |
| 0.1.0 | Biblioteca Steam locală completă (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` automat, `.exe` portabil și cu instalator | ✅ |
| 0.1.1 | Reparație: testul rapid al versiunii Windows în GitHub Actions | ✅ |
| 0.1.2 | Reparație: realizări cu DLL-uri Steam SDK 1.35–1.49 (prin ISteamClient) | ✅ |
| 0.1.3 | Ritmul realizărilor (maximum pe joc + pauză în secunde) și folder de date comun la alegere (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Prezentare completă a realizărilor (`deblocate / total`, bare de progres, jocuri rămase și terminate, actualizare live) | ✅ |
| 0.1.5 | Buton de pornire care știe modul actual, previzualizarea ritmului realizărilor | ✅ |
| 0.1.6 | Număr separat de realizări în paralel (`Jocuri deodată`, implicit 1), independent de idle-ul pentru timp de joc | ✅ |
| 0.1.7 | Cheie API opțională (mod imediat prin clientul Steam local + comparație avantaje/dezavantaje, modul hibrid cu API rămâne activ) | ✅ |
| 0.1.8 | Curățare automată a resturilor Steam (cache de shadere gol și registru rămas de la jocuri dezinstalate), sfat în interfață și repornirea Steam dintr-un clic | ✅ |
| 0.1.9 | **🎁 Pachete gratuite și lanț automat:** căutare detaliată a pachetelor gratuite cu filtre (TOATE / Fără demo-uri / Realizări / import SteamDB) → Revendicare (buclă în fundal, 50/h) → Reîncărcare → Realizări → Timp de joc | ✅ |
| 0.2.0 | **🎁 Prezentare live a pachetelor gratuite și sortarea „cele mai multe realizări întâi”:** tabel live colorat cu 6 coloane, clasament `🏆 Întâi cele cu cele mai multe realizări`, reparație a sesiunii CookieJar, `✔ Testează sesiunea` și recunoaștere sigură a pauzei de așteptare la 50/h | ✅ |
| 0.2.1 | **🎁 Pachete gratuite în prezentarea generală, setări aranjate și test automat al pauzei:** vedere compactă a pachetelor gratuite în prezentarea generală (`⏱` / `🏆` / `🎁`), setările de sesiune și de lanț mutate la Setări, test automat configurabil la 60 s și repornire fără pierderi de la început | ✅ |
| 0.2.2 | **Rezervă comună de 32 de locuri, pornire/oprire independentă, `0 = oprit` / mod nesfârșit și flux live cu cache pentru TOATE pachetele gratuite:** rulări independente pentru timp de joc / realizări / pachete gratuite cu avertisment la `32/32`, caseta veche de realizări de la Extra eliminată, flux în timp real și cache pe disc `free_cache.json` pentru TOATE pachetele gratuite, fără limita de lot `x/50` | ✅ |
| 0.2.3 | **Estimare care învață în toate cele 3 moduri (`eta_stats.json`):** durată și dată/oră de finalizare la timp de joc, realizări și pachete gratuite (învață ritmul pe mai multe zile, protejat la vârfuri, și devine tot mai exactă) + estimare live a scanării | ✅ |
| 0.2.4 | **Tabele virtuale pentru tot catalogul (`VirtualTable`, 60 FPS la peste 66.000 de rânduri):** limita de 450 de rânduri afișate a fost eliminată, așa că fiecare pachet gratuit încărcat poate fi derulat, cu coloană de rang `#` și indicator live (`Rândurile 1–18 din 66.122`), plus tabele virtuale pentru timp de joc/realizări și căutare în `packageinfo.vdf` din cache | ✅ |
| 0.2.5 | **Reîmprospătare automată (la pornire și live) + mod de așteptare / supraveghere:** reîmprospătează biblioteca la fiecare pornire, periodic în timpul rulării (configurabil, implicit 3 min) și automat când Pachete gratuite revendică jocuri noi – rulările terminate de timp de joc/realizări rămân în **⏸ În așteptare** de jocuri noi, până la oprirea manuală | ✅ |
| 0.2.6 | **Scanare rezistentă, 100 % din pachetele gratuite:** continuare răbdătoare după `HTTP 429` cu numărătoare inversă live și ritm adaptiv, reîncercări automate la `5xx` / timpi expirați / `IncompleteRead` și pagini goale în mijlocul catalogului, ca scanările a 10.000–66.000+ de obiecte să meargă până la 100 % fără oprire timpurie | ✅ |
| 0.2.7 | **Evidențierea rândului + linkuri Steam la dublu clic, reparație UTF-8 în procesul de fundal și scanare deterministă 100 %:** un clic evidențiază rândul pe toate coloanele, iar dublu clic (`Enter`) deschide pagina lui din magazinul Steam; blocarea `cp1252` la nume Unicode de realizări reparată; scanare deterministă a catalogului cu `Released_DESC` (fără circa 30 % dubluri de relevanță) + avertisment de noapte care nu blochează, când expiră sesiunea | ✅ |
| 0.2.8 | **Autentificare Steam în mini-browser inclus și reînnoirea automată a sesiunii la 24 h (`steam_login.py`):** fereastra `🌐 Autentificare Steam` deschisă dintr-un clic (Edge/Chrome/Brave) preia și verifică automat `sessionid` + `steamLoginSecure` fără F12, plus reînnoire silențioasă în fundal la 24 h când este activ „Ține-mă minte” | ✅ |
| 0.2.9 | **Reparație pentru repornirea Edge în mini-browser pe Windows 11:** repară anularea prea timpurie cauzată de repornirea stratului de compatibilitate Edge (`--edge-skip-compat-layer-relaunch`), urmărește prin CDP dacă browserul trăiește, închide curat cu `Browser.close` fără procese orfane și duce la pagina principală a magazinului Steam în loc de `/account/licenses/` | ✅ |
| 0.3.0 | **Jurnal de depanare continuu și configurabil (`debug_log.py`):** 3 niveluri la alegere (**Oprit** / **Doar ce e important** / **Tot**, inclusiv `worker --debug`, HTTP/CDP/rezerva de locuri/blocări) într-un singur `steam_idle.log` continuu, cu rând gol la repornire, ascunderea automată a secretelor și bară rapidă în fila **📜 Jurnal** | ✅ |
| 0.3.1 | **Sărire automată după 3 refuzuri, sigură la pauză, și detalii la clic:** sare automat peste pachetele gratuite care nu pot fi revendicate / blocate regional după 3 refuzuri confirmate în afara pauzei (testele de pauză se rotesc, ca să nu stea nimic pe loc), păstrează motivul exact în `claimed_free.json` și face **`X sărite ↗`** de sub **Adăugate** apăsabil, cu filtru pe categorii, căutare, link spre magazinul Steam și **↻ Reîncearcă** | ✅ |
| 0.3.2 | **Bare de derulare mereu vizibile, mai mari și cu contrast puternic:** înălțimea minimă a cursorului este de 10 % (`virtual_table.py`), ca listele cu 25.000–100.000+ de rânduri să nu îl micșoreze la 1 px, toate barele devin permanente, de circa 19 px, în stilul albastru-oțel Steam cu linii de prindere, sunt așezate primele ca să nu fie tăiate, iar bara care se ascundea singură din fila Jurnal este înlocuită | ✅ |
| 0.3.3 | **Meniu la clic dreapta pentru sărirea manuală a pachetelor gratuite:** clic dreapta pe orice rând de pachet ca să sari peste el (sau să anulezi), să îi deschizi pagina Steam sau să îi copiezi AppID-ul/SubID-ul — se aplică live chiar și într-o pauză activă și apare la **👤 Sărite manual** în fereastra apăsabilă **`X sărite ↗`** | ✅ |
| 0.3.4 | **Probă aleatorie din tot catalogul împotriva blocurilor de 3+ refuzate:** înainte de a declara pauza după 3 `HTTP 500` la rând, testează până la 2 pachete noi alese la întâmplare din tot catalogul — iese curat din impas chiar și cu peste 10 jocuri blocate regional la rând în frunte (și face aleatorii și testele de pauză) | ✅ |
| 0.3.5 | **Curățarea probelor aleatorii eșuate și culori mai clare în tabel:** probele aleatorii și testele de pauză eșuate revin imediat la `"waiting"` pe locul lor inițial (fără rânduri verzi rămase agățate), cu actualizări fără conflicte; chihlimbar cald pentru cererile în curs, verde strict pentru pachetele adăugate | ✅ |
| 0.3.6 | **Ordine configurabilă la deblocare și în prezentarea realizărilor (7 moduri + reamestecare live):** listă de alegere în **🏆 Realizări** și la Setări (`Progres`, `Întâi cele mai multe realizări`, `Întâi cele mai puține`, `Întâi cele mai multe rămase`, `Nume A→Z`, `Nume Z→A`, `Aleatoriu + reamestecare`) cu resortare live a cozii | ✅ |
| 0.3.7 | **Tabelul de realizări și coada la fel 1:1, plus repunere în coadă la clic dreapta:** titlurile deja verificate cu realizări protejate de server apar ordonat ca `✔ verificat (protejat)` sub jocurile cu adevărat rămase (fără salturi la pornire/oprire), cu **↻ Verifică din nou realizările** la clic dreapta | ✅ |
| 0.3.8 | **Versiune stabilă pentru mai multe sisteme (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 și ARM64):** Steamworks complet pe macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 și `libsteam_api.so` ELF64), foldere Steam (inclusiv Flatpak/Snap), finisaje de interfață pe macOS/Linux, pachete `.dmg` / `.tar.gz` / `.deb` și lanț CI/publicare pe 4 sisteme | ✅ |
| 0.3.9 | **Bară de titlu întunecată și fără focus, liste de alegere curate și pornire/revendicare individuală la clic dreapta:** bara DWM nativă din Windows 10/11 rămâne întunecată și fără focus, gata cu textul albastru lipicios în listele de alegere, iar la clic dreapta pornești sau revendici un singur joc/pachet în toate cele 3 moduri (**⏱ Timp de joc**, **🏆 Realizări**, **🎁 Pachete gratuite**) | ✅ |
| 0.4.0 | Pachete gratuite împinge live jocurile noi în Timp de joc și Realizări | ✅ |
| 0.4.1 | Reparație: închiderea unei ferestre maximizate nu mai dă clic pe fereastra din spate | ✅ |
| 0.4.2 | Ediție nouă: aplicație nativă pentru PC în Flutter/Dart | ✅ |
| 0.4.3 | Ediția Flutter: toate funcțiile aplicației Python, plus teste de regresie | ✅ |
| 0.4.4 | Ediția Flutter: toate setările, cache de coperte, jurnal de depanare complet și un instalator Windows | ✅ |
| 0.4.5 | Pachete gratuite: statistici live, setările de scanare la locul lor, 8 feluri de sortare | ✅ |
| 0.4.6 | Lista de pachete gratuite reparată: realizări, sortare, motive de pauză, nume, AppID și selecție | ✅ |
| 0.4.7 | Flutter: setările care doar se salvau acum chiar funcționează, întrebări de siguranță, „Arată lista” și „Testează sesiunea” | ✅ |
| 0.4.8 | Flutter: meniuri la clic dreapta, listă completă a celor sărite, explicații, folder de date propriu, ordinea de scanare a magazinului | ✅ |
| 0.4.9 | Aplicația Flutter în engleză și germană, cu comutator de limbă | ✅ |
| 0.5.0 | Aplicația Python: ordinea listei de pachete gratuite, file de stare și căsuțe apăsabile | ✅ |
| 0.5.1 | Jocurile refuzate de Steam sunt sărite în timpul rulării realizărilor | ✅ |
| 0.5.2 | Instalatoare separate pentru Python și Flutter, etichete de versiune corecte | ✅ |
| 0.5.3 | Python/Tkinter și Flutter/Dart devin două programe separate | ✅ |
| 0.5.4 | Toată biblioteca este găsită din nou (noul cache appinfo împărțit de la Steam) | ✅ |
| 0.5.5 | Ordinea la timp de joc (întâi cel mai puțin timp rămas) și oprire sigură la țintă | ✅ |
| 0.5.6 | O singură listă în ordinea pornirii, file la realizări, Flutter portabil ca un singur EXE | ✅ |
| 0.5.7 | 📱 Telecomandă de pe telefon pentru ambele programe | ✅ |
| 0.5.8 | Setup comun pentru ambele programe; fiecare Setup este și actualizator | ✅ |
| 0.5.9 | O căsuță de căutare în fiecare coloană de tabel | ✅ |
| 0.6.0 | Limita reală de licențe gratuite de la Steam, reparație HTTP 403, toate cele 84 de coduri de rezultat | ✅ |
| 0.6.1 | Versiuni portabile pentru Linux (AppImage) și macOS (ZIP) | ✅ |
| 0.6.2 | Jocurile deținute din contul Steam, verificare înainte de revendicare, filtre pentru ignorate/lista de dorințe | ✅ |
| 0.6.3 | Realizările protejate sunt sărite, protecție la rambursare | ✅ |
| 0.6.4 | Cookie-urile de autentificare Steam păstrate în Managerul de acreditări Windows | ✅ |
| 0.6.5 | 📱 Aplicație de telefon pentru Android și iPhone | ✅ |
| 0.6.6 | Pachete gratuite: doar ce se dă gratis, demo-uri oprite cu adevărat | ✅ |
| 0.6.7 | Vederea realizărilor pentru fiecare joc: deblochează sau blochează realizări una câte una | ✅ |
| 0.6.8 | Deblocare naturală a realizărilor: întâi cele mai comune, pauze aleatorii | ✅ |
| 0.6.9 | Mod paznic: revendică automat cadourile limitate în timp | ✅ |
| 0.7.0 | Curăță licențele gratuite | ✅ |
| 0.7.1 | Adunarea cartonașelor de schimb | ✅ |
| 0.7.2 | Idle-ul ia pauză cât timp joci chiar tu | ✅ |
| 0.7.3 | Folosește chiar steamclient64.dll de la Steam | ✅ |
| 0.7.4 | Activează multe chei Steam deodată | ✅ |
| 0.7.5 | Listă de dorințe și alarmă de oferte | ✅ |
| 0.7.6 | Spațiu pe disc și instalări | ✅ |
| 0.7.7 | Telecomandă de pe telefon criptată (TLS cu fixarea certificatului) | ✅ |
| 0.7.8 | Manager de salvări | ✅ |
| 0.7.9 | Jocurile pornite nu mai arată rularea actuală de două ori | ✅ |
| 0.8.0 | Curățenie opțională în bibliotecă, curățare mai isteață a licențelor gratuite | ✅ |
| 0.8.1 | Estimare mai isteață în mai multe trepte a timpului rămas, care îți învață ritmul | ✅ |
| 0.8.2 | Certificate din biblioteci verificate (fără criptografie proprie) | ✅ |
| 0.8.3 | Ținta de idle „preț pe oră” | ✅ |
| 0.8.4 | Actualizări verificate, telecomandă mai sigură, scanarea codului analizată | ✅ |
| 0.8.5 | Panou de statistici cu valoarea contului | ✅ |
| 0.8.6 | Standarde de comunitate, șabloane și un wiki în 17 limbi | ✅ |
| 0.8.7 | Wiki complet: 12 pagini în 17 limbi | ✅ |
| 0.8.8 | Wiki retras deocamdată | ✅ |
| 0.8.9 | Pachete gratuite continuă după o cădere de internet | ✅ |
| 0.9.0 | Wiki complet: 12 pagini în 17 limbi | ✅ |
| 0.9.1 | Pornire automată odată cu PC-ul, continuare după o repornire, alarmă pe telefon când PC-ul este offline | ✅ |
| 0.9.2 | DLC-urile și modurile fără jocul de bază sunt recunoscute | ✅ |
| 0.9.3 | Întâi jocurile de bază gratuite, jocurile plătite sărite, „Reîncearcă cele sărite” reparat | ✅ |
| 0.9.4 | Reîncearcă realizările protejate, fereastră de reîncărcare la pachete gratuite | ✅ |
| 0.9.5 | Cache-ul pachetelor gratuite salvat citeț (câte o intrare pe rând) | ✅ |
| 0.9.6 | Reîncearcă realizările protejate dintr-un meniu în fila lor | ✅ |
| 0.9.7 | Contoare sincere în timpul căutării, ferestrele se deschid peste fereastra aplicației | ✅ |
| 0.9.8 | Un motiv clar pentru fiecare pagină din magazin fără licență gratuită | ✅ |
| 0.9.9 | Setup închide întâi programul pornit, păstrează scurtătura de pe desktop, aspect Design Alpha | ✅ |
| 1.0.0 | Accesul timpuriu este recunoscut, limita de activări o hotărăște Steam | ✅ |
| 1.0.1 | Setup-ul Design Alpha arată o listă live a fișierelor copiate | ✅ |
| 1.0.2 | Salvare rezistentă la blocări în ambele aplicații, poartă de publicare | ✅ |
| 1.0.3 | Pachetele sunt revendicate în ordinea arătată de listă | ✅ |
| 1.0.4 | Fiecare versiune construiește exact commit-ul care a pornit-o | ✅ |
| 1.0.5 | Fără „sesiune expirată” falsă la limita Steam | ✅ |
| 1.0.6 | Pagina de setări în până la trei coloane pe ecrane late | ✅ |
| 1.0.7 | Timp total rămas pentru toate cele trei moduri | ✅ |
| 1.0.8 | Țintă combinată, țintă schimbată live în timpul rulării | ✅ |
| 1.0.9 | Numărul de realizări ca în profilul Steam (comutabil) | ✅ |
| 1.1.0 | 🤖 Asistenți AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … pot citi și (opțional) controla programul | ✅ |
| 1.1.1 | „Conectează Claude Desktop” găsește noul folder de date Claude | ✅ |
| 1.1.2 | Rulează mai departe lângă ceas (pictogramă cu prezentare generală), ține minte fereastra | ✅ |
| 1.1.3 | Verificarea profilului Steam explicată în setări și poate începe de la capăt; numărul profilului reparat | ✅ |
| 1.1.4 | Foaia de parcurs din nou completă, fiecare versiune devine un deployment GitHub | ✅ |
| 1.1.5 | .exe pentru Windows cu încărcător propriu și detalii de fișier (editor Rheinwolf), mai puține alarme false Defender | ✅ |
| 1.1.6 | Fiecare versiune primește și pachetul ei; versiunile vechi notate ca deployment-uri | ✅ |
| 1.1.7 | Fiecare fișier JSON citeț și sortat A–Z / 0–∞, intrările noi puse la locul lor | ✅ |
| 1.1.8 | Descărcări native Windows ARM64 pentru ambele programe (procesul Steam rămâne x64) | ✅ |
| 1.1.9 | Tot catalogul Steam în cache (actualizare / reconstruire) și un folder de cache propriu | ✅ |
| 1.2.0 | Catalogul indexează fiecare aplicație (demo-uri, DLC, moduri …) cu detalii din magazin și o fereastră de statistici | ✅ |
| 1.2.1 | Un jurnal comun al modificărilor: schimbările comune scrise o singură dată | ✅ |
| 1.2.2 | Asocierea telefonului criptată cu Windows, coduri de unică folosință, PC-ul regăsit, parolă TOTP proprie, ecran de pornire al aplicației | ✅ |
| 1.2.3 | Reparație Flutter: criptarea setărilor vechi nu mai blochează config.json | ✅ |
| 1.2.4 | Un singur Setup Windows animat pentru ambele programe (x64/ARM64), fișierele individuale într-un ZIP | ✅ |
| 1.2.5 | Actualizare în câteva secunde, fără instalator: descărcare în fundal, un clic, jocurile pornite continuă | ✅ |
| 1.2.6 | Programul Flutter pe Linux și macOS, câte un Setup pentru Linux (.run) și macOS (.dmg) | ✅ |
| 1.2.7 | Autentificarea Steam supraviețuiește actualizărilor, închiderea ferestrei de autentificare nu mai blochează butonul | ✅ |
| 1.2.8 | Verificarea profilului Steam acoperă din nou tot catalogul (întâi numerele, 429 încetinește) | ✅ |
| 1.2.9 | steamclient64.dll de la Steam este peste tot standardul (DLL-ul jocului = opțiune de depanare) | ✅ |
| 1.3.0 | Fiecare deployment își numește versiunea, fără goluri | ✅ |
| 1.3.1 | Toate cache-urile într-un singur fișier SQLite (steam_cache.db), administrarea cache-ului în setări | ✅ |
| 1.3.2 | Versiunea Windows completă a 1.3.1 (testele Flutter și pe Windows) | ✅ |
| 1.3.3 | Mereu cel mai nou SQLite în ambele programe, versiunea afișată la administrarea cache-ului | ✅ |
| 1.3.4 | Administrarea cache-ului live și corectă, cache-ul pachetelor gratuite cu toate tipurile | ✅ |
| 1.3.5 | Setup Windows de probă pentru fiecare pull request (încearcă înainte de publicare) | ✅ |
| 1.3.6 | Criptare AES-256 a tuturor secretelor pe fiecare sistem + pachet de transfer (Argon2id) | ✅ |
| 1.3.7 | Editor de statistici și realizări (valori editate ca în SAM/SGI, copii de siguranță, 20 de opțiuni) | ✅ |
| 1.3.8 | Programe orare pentru idle: când are voie să ruleze fiecare funcție (reguli, pe funcție, interval de date) | ✅ |
| 1.3.9 | Locuri de salvare în afara Steam Cloud din baza de date Ludusavi | ✅ |
| 1.4.0 | Interfața Python în 17 limbi, urmează limba sistemului | ✅ |
| 1.4.1 | Editor de salvări (JSON/INI/XML/plist/SQLite/registru/hex, copie înainte de fiecare modificare, 22 de opțiuni) | ✅ |
| 1.4.2 | Aplicație nativă pentru iPhone cu Liquid Glass (iOS 26), pictograme noi, 26 de opțiuni de design | ✅ |
| 1.4.3 | Interfața Flutter în 17 limbi, urmează limba sistemului | ✅ |
| 1.4.4 | Reparație: fereastra Python se bloca la „Caută actualizări” | ✅ |
| 1.4.5 | Reparație: Pachete gratuite nu mai arată jocuri nelansate („În curând”) | ✅ |
| 1.4.6 | Cache și catalogul Steam într-un singur loc, verificarea profilului nu mai reîncepe de la bibliotecă | ✅ |
| 1.4.7 | Filă proprie Salvări: caută în toată biblioteca, editează, copiază sau deschide salvări dintr-un clic; clic dreapta → Editează salvarea | ✅ |
| 1.4.8 | Reparație: rotița mouse-ului derula și fereastra din spatele unui dialog | ✅ |
| 1.4.9 | Filă de căutare în magazin: tot catalogul Steam, filtre, căutări gata făcute, jocurile deținute ascunse | ✅ |
| 1.5.0 | Fereastra de actualizare arată schimbările comune; actualizare dintr-un clic la instalările pentru toți utilizatorii | ✅ |
| 1.5.1 | Pachete gratuite: filtru fin după notă, etichete și limbă, teste de joc, pauză cât timp joci | ✅ |
| 1.5.2 | Idle-ul ia pauză cât timp joci pe alt dispozitiv (de ex. Steam Deck) | ✅ |
| 1.5.3 | Colecțiile se umplu singure după reguli (demo-uri, 100 %, gen, etichete, notă …), cu previzualizare și copie de siguranță | ✅ |
| 1.5.4 | Ritm de deblocare ca o parcurgere: ordinea și pauzele din ratele mondiale sau din profilul public al unui prieten | ✅ |
| 1.5.5 | Linie de comandă și mod server fără fereastră, plus o imagine Docker cu Steam | ✅ |
| 1.5.6 | Asistenți AI și în programul Flutter; plugin Claude adevărat în fiecare versiune; fereastră de conectare cu lămpi | ✅ |
| 1.5.7 | Salvări în cuvinte clare, meniu de cheat-uri pentru 20 de jocuri, moduri din propriul lor depozit GitHub (doar jocuri offline) | ✅ |
| 1.5.8 | Fereastră Python nouă (Qt) cu designuri, lumină mișcătoare și derulare fluidă; fereastra clasică rămâne disponibilă | ✅ |
| 1.5.9 | Treci de la un cont Steam al tău la altul fără parolă; fiecare cont cu listele și setările lui | ✅ |
| 1.6.0 | Un singur Setup animat pentru Linux: ambele programe, x86_64 și ARM64 într-un singur fișier | ✅ |
| 1.6.1 | Cartonașe de schimb, inventar și piața comunitară într-o fereastră: prețuri, valori în geme, cartonașe lipsă, vânzare doar după un da de la tine | ✅ |
| 1.6.2 | Ajutor pentru evenimente Steam: ce dă reducerea gratuit, ce a mai rămas, date și mementouri; lista de descoperiri la cerere | ✅ |
| 1.6.3 | Administrarea capturilor de ecran (copiere, restaurare, export, adăugare) și a fișierelor din Atelier, inclusiv resturile jocurilor dezinstalate | ✅ |
| 1.6.4 | Ținta de idle „cât le trebuie oamenilor ca să termine jocul” (IGDB sau timpii tăi) cu o coloană în bibliotecă | ✅ |
| 1.6.5 | Cei mai rapizi 100 % din biblioteca ta, căutare de ghiduri pentru fiecare realizare, grafic al deblocărilor tale în timp | ✅ |
| 1.6.6 | Folosește locurile libere pentru realizări la timpul de joc | ✅ |
| 1.6.7 | Programul Flutter: utilizabil imediat după o actualizare, jocurile pornite rămân vizibile, fereastra se deschide pe monitorul potrivit | ✅ |
| 1.6.8 | Imagini de jocuri lipsă completate de la Steam și SteamGridDB, imagini în lista bibliotecii Python | ✅ |
| 1.6.9 | Familia Steam: jocuri împrumutate cu proprietarul lor și reguli prudente pentru idle | ✅ |
| 1.7.0 | Toate funcțiile noi testate împreună: locuri comune, ferestre mici și texte germane rămase, reparate | ✅ |
| 1.7.1 | Fereastra de actualizare cu tot jurnalul modificărilor în limba ta; versiunile neterminate sunt sărite | ✅ |
| 1.7.2 | Fereastra nouă: derulare fluidă, filtre fără așteptare, imagini citite din timp; jocurile rulează mai departe când schimbi fereastra | ✅ |
| 1.7.3 | Setup actualizează în timp ce rulează jocuri | ✅ |
| 1.7.4 | Imagini din tot magazinul Steam încărcate din timp, dacă vrei: întâi se măsoară mărimea, cu pauză și continuare | ✅ |
| 1.7.5 | Jocurile fără licență contează ca verificate în loc să rămână deschise pe veci | ✅ |
| 1.7.6 | Numere de rând la stânga în fiecare listă de jocuri, doar ca reper la derulare | ✅ |
| 1.7.7 | Actualizări automate: oprite, doar încărcate sau instalate singure, cu ore de căutare proprii și fără întrebarea Windows | ✅ |
| 1.7.8 | Imaginile din magazin se încarcă din nou după ce Steam și-a mutat serverul de imagini, iar erorile spun motivul real | ✅ |
| 1.7.9 | Fereastra nouă este ordonată și compactă: intrări de meniu proprii, setări centrate, zoom pentru liste și fereastră | ✅ |
| 1.8.0 | Actualizările automate nu mai așteaptă Pachete gratuite, care continuă apoi de unde a rămas | ✅ |
| 1.8.1 | Pachete gratuite continuă după o actualizare și când autentificarea Steam nu este salvată | ✅ |
| 1.8.2 | Timpul de joc este numărat o singură dată: ore corecte după o actualizare, o oprire sau o pauză | ✅ |
| 1.8.3 | Toate folderele într-o singură prezentare: mută-l pe fiecare la locul lui, copiat sigur și comparat | ✅ |
| 1.8.4 | Pachetele gratuite noi vin live din lista de schimbări Steam și merg în fruntea cozii | ✅ |
| 1.8.5 | Actualizările pot fi anunțate prin push în loc să fie căutate; ora fixă de căutare a dispărut | ✅ |
| 1.8.6 | După o actualizare, fereastra revine maximizată și pe monitorul ei, chiar dacă era minimizată | ✅ |
| 1.8.7 | Pictograma de lângă ceas este acolo cât timp rulează programul | ✅ |
| 1.8.8 | Mesaje push pe telefon, chiar și cu aplicația închisă, plus o alarmă când PC-ul amuțește | ✅ |
| 1.8.9 | Piața cartonașelor: cel mai mare ordin de cumpărare, prețuri noi pentru ofertele proprii, crearea și deschiderea pachetelor cu cartonașe, autentificarea în comunitate reparată | ✅ |
| 1.9.0 | Timp de parcurgere, Steam Deck și ProtonDB în căutarea din magazin și în regulile colecțiilor, șabloanele „Stăpânit” și „Abandonat” | ✅ |
| 1.9.1 | Insignele arată ce cartonașe lipsă are în stoc botul de la SteamCardExchange, cu link (nu se trimit oferte de schimb) | ✅ |
| 1.9.2 | Steam Deck: un plugin Decky arată starea idle în modul Joc și pornește sau oprește PC-ul | ✅ |
| 1.9.3 | Inventarul ca pagină principală: filtrează, protejează și vinde tot ce nu folosești niciodată | ✅ |
| 1.9.4 | Fir de alarmă: aplicația observă singură când Steam nu adaugă timp de joc sau arată alte ore | ✅ |
| 1.9.5 | Vânător de ranguri pe pagina de statistici: timp de joc total, numărătoare inversă live până la următorul obiectiv, titlu de rang propriu | ✅ |
| 1.9.6 | Un raport în fiecare dimineață pe telefon: ore, jocuri gratuite noi, realizări și erori de ieri încoace | ✅ |
| 1.9.7 | Un buton oprește totul, al doilea închide și programul de tot | ✅ |
| 1.9.8 | Retrospectiva anului: dosarul de personal al PC-ului tău cu ore, ture și o recomandare, doar din date înregistrate | ✅ |
| 1.9.9 | Mesaj când pornești tu al 33-lea joc; un joc în idle poate face loc | ✅ |
| 2.0.0 | Autentificarea Steam se reînnoiește la timp; dacă totuși expiră, așteaptă doar Pachete gratuite | ✅ |
| 2.0.1 | Vânătorul de ranguri și în fereastra clasică, un singur timp de joc total peste tot, limita Steam explicată în limba ta | ✅ |
| 2.0.2 | Mult mai puțină memorie: catalogul Steam stă în RAM o singură dată sau, dacă vrei, doar partea lui activă | ✅ |
| 2.0.3 | Autentificare la Steam de pe telefon: o atingere deschide aplicația Steam, Pachete gratuite continuă | ✅ |
| 2.0.4 | Pornire mai rapidă a programului Python: întâi fereastra, prezentarea generală și jocurile pornite, restul pe rând | ✅ |
| 2.0.5 | Aplicația pentru iPhone: fiecare card și fiecare joc deschide o pagină, design iOS 27, activitate live, widgeturi, Siri; aceleași pagini pe Android | ✅ |
| 2.0.6 | Aplicația pentru iPhone se numește acum *Idle Remote*, demo fără PC, pregătită pentru TestFlight și AltStore PAL | ✅ |
| 2.0.7 | Fereastră nouă și fluidă a programului Python: designurile, paginile și listele reacționează imediat, jocurile pornite sunt verzi | ✅ |
| 2.0.8 | Liste de redare cu până la 32 de jocuri preferate care rulează până le oprești și un mod doar pentru jocuri cumpărate | ✅ |
| 2.0.9 | Iluminarea PC-ului (RGB): tastatura, mouse-ul și ventilatoarele arată lumina mișcătoare a ferestrei | ✅ |
| 2.1.0 | Lista timpului de joc cu filele Toate, Rămase, Gata și Sărite, mereu live | ✅ |
| 2.1.1 | Căutare în magazin după pachete ieftine de jocuri, cu prețul pe joc nou, iar jocurile marcate merg împreună în coșul Steam | ✅ |
| 2.1.2 | Steam Ladder în vânătorul de ranguri: locul tău în lume, în regiune și în țară, și pe cine urmează să depășești | ✅ |
| 2.1.3 | Mutarea folderelor: bara merge tot timpul; ferestrele se deschid unde este programul; tot jurnalul modificărilor păstrat offline | ✅ |
| 2.1.4 | O singură bază de imagini pentru toate ferestrele; lista de jocuri, lista de dorințe, inventarul și prețurile apar imediat după pornire; toate cache-urile într-un tabel | ✅ |
| 2.1.5 | Conectează un folder de date vechi după un Windows nou: recunoscut și îmbinat, nimic suprascris | ✅ |
| 2.1.6 | Telecomanda de pe telefon pe drum, fără VPN: printr-o cutie poștală în propriul tău cont Cloudflare gratuit; Tailscale rămâne o opțiune, cu ajutor pas cu pas | ✅ |
| 2.1.7 | Jocurile în idle fac singure loc când pornești un joc, ca să rămână 32; fără 33 de jocuri după o actualizare | ✅ |
| 2.1.8 | Realizările sunt numărate o singură dată în timpul rulării; timpul de joc și rândul de stare urmează vederea deschisă; fereastra clasică se redesenează fără întârziere | ✅ |
| 2.1.9 | Catalog de pachete: fiecare pachet de pe Steam în baza de cache, ținut la zi de lista de schimbări Steam | ✅ |
| 2.2.0 | Fereastra jurnalului modificărilor: versiunile neterminate sunt marcate și orice versiune mai veche poate fi adusă înapoi | ✅ |
| 2.2.1 | Tabel în fila Realizări: biblioteca, pachetele gratuite și fiecare joc de pe Steam, fiecare cu ce numără profilul Steam | ✅ |
| 2.2.2 | Telecomanda de pe telefon: lista de adrese spune cum se potrivește Cloudflare și dacă este configurat | ✅ |
| 2.2.3 | Telecomanda de pe telefon: un singur card pentru acasă și pe drum, o adresă fixă și ce drum este folosit | ✅ |
| 2.2.4 | Aplicația de telefon: se deschide direct cu PC-ul principal, lista PC-urilor poate fi oprită, drumul conexiunii este afișat | ✅ |
| 2.2.5 | README nou: insigne, pictograma aplicației și imagini | ✅ |
| 2.2.6 | Aplicația de telefon: buton de ping cu milisecundele până la PC și înapoi, jurnalul modificărilor la atingerea versiunii aplicației | ✅ |
| 2.2.7 | Locuri comune: ia pauză jocul cel mai departe de ținta lui, unul aproape terminat nu mai așteaptă după o repornire | ✅ |
| 2.2.8 | O singură fereastră pentru programul de pe PC, cea Qt; fereastra clasică și programul Flutter pentru PC primesc o versiune de rămas-bun | ✅ |
| 2.2.9 | Un singur program pentru PC, partea 1: programul Flutter nu se mai construiește | ✅ |
| 2.3.0 | Un singur program pentru PC, partea 2: cod sursă eliminat | ✅ |
| 2.3.1 | Un singur program pentru PC, partea 3: restul este eliminat | ✅ |
| 2.3.2 | Un singur program pentru PC: programul Flutter nu mai este inclus, aplicațiile de telefon rămân | ✅ |
| 2.3.3 | Istoricul pingurilor: fiecare măsurătoare se păstrează pe PC, în ambele direcții, și se vede în aplicația de telefon | ✅ |
| 2.3.4 | Imagini noi în README: un singur program pentru PC | ✅ |
| 2.3.5 | Actualizări la vedere: butoane în bara de titlu, o notificare Windows cu numărătoare inversă și un card cât timp lipsește fereastra | ✅ |
| 2.3.6 | Defecțiuni din viața de zi cu zi: fișiere în uz, jocuri refuzate de Steam și autentificarea pe piață | ✅ |
| 2.3.7 | Notificări direct din aplicația de telefon, fără ntfy: imediat pe Android, pregătite pentru iPhone | ✅ |
| 2.3.8 | Inventarul păstrat definitiv: conținut, prețuri, istoricul prețurilor și, dacă vrei, toată piața Steam | ✅ |
| 2.3.9 | Fereastra nu mai îngheață când deschizi jurnalul modificărilor | ✅ |
| 2.4.0 | Istoricul fiecărui obiect din inventar: câte ai avut, cât a costat și când | ✅ |
| 2.4.1 | Au rămas doar două nume: aplicația pentru PC și aplicația de telefon | ✅ |
| 2.4.2 | Fereastra nu mai îngheață cât timp se încarcă inventarul; piața Steam spune ce așteaptă | ✅ |
| 2.4.3 | Toate setările de cache ale întregii aplicații stau ordonate într-un singur loc în setări | ✅ |
| 2.4.4 | Istoricul prețurilor pentru fiecare obiect de pe piața Steam, dacă vrei, și intervale separate pentru obiectele tale și pentru toată piața | ✅ |
| 2.4.5 | Realizările unui DLC lipsă nu mai blochează rularea, iar programul arată ce DLC ține restul și cât costă | ✅ |
| 2.4.6 | Pachete gratuite caută DLC-uri gratuite pentru fiecare joc și le adaugă imediat după el | ✅ |
| 2.4.7 | Pachete gratuite numără din nou corect: gata cu pachetele „neîncărcate încă” care sunt deja în listă | ✅ |
| 2.4.8 | Aplicația de telefon: jurnalul ca mini-terminal | ✅ |
| 2.4.9 | Vânător de ranguri: compară doar jocurile cumpărate, ore live pe iPhone | ✅ |
| 2.5.0 | Aplicația Android: reconstruită de la zero în aspectul Pixel | ✅ |
| 2.5.1 | Cădere de internet: jocurile rulează mai departe, apoi aplicația compară cu Steam, iar un panou pe telefon arată rezultatul | ✅ |
| 2.5.2 | Aplicația Android se actualizează singură, chiar lângă jurnalul modificărilor; aplicația pentru iPhone spune când există o versiune nouă | ✅ |
| 2.5.3 | Mai puține blocaje: pachetele gratuite, inventarul și statisticile nu mai țin fereastra pe loc | ✅ |
| 2.5.4 | Ritm de deblocare după profiluri reale: mai multe profiluri, previzualizare pe joc, profil propriu pe joc, nopți liniștite | ✅ |
| 2.5.5 | Salvări ale jocurilor care nu sunt de pe Steam și copii mai sigure ale salvărilor din registrul Windows | ✅ |
| 2.5.6 | Pornire rapidă: fereastra se deschide imediat ce prezentarea generală este gata, celelalte pagini urmează într-un moment liniștit | ✅ |
| 2.5.7 | Administrarea telefoanelor: o listă cu toate telefoanele asociate, drepturi pentru fiecare (doar privește, control, administrator), deconectarea unui singur telefon | ✅ |
| 2.5.8 | Mesagerie între PC și telefoane: conversații individuale și de grup, criptate cap la cap | ✅ |
| 2.5.9 | Seturi de realizări cu bare și un obiectiv propriu; deblocarea manuală sare peste ce nu se poate atinge | ✅ |
| 2.6.0 | Noutăți pe Discord, Telegram, Home Assistant sau la o adresă proprie, fiecare cu propria alegere de mesaje și un buton de test | ✅ |
| 2.6.1 | O listă de urmărire pentru obiecte de pe piața Steam, cu alarmă de preț pe PC și pe telefon | ✅ |
| 2.6.2 | Gata cu blocarea rară la deschiderea sau închiderea ferestrei | ✅ |
| 2.6.3 | Aplicația pentru iPhone: mesageria funcționează în demo și spune când portcheiul este închis | ✅ |
| 2.6.4 | Arată și anunță jocurile gratuite de la Epic, GOG și Prime Gaming, cu data de sfârșit și link spre pagina magazinului | ✅ |
| 2.6.5 | Schimbă cartonașele de schimb în plus unu la unu cu prietenii | ✅ |
| 2.6.6 | Modul autodistrugere: toată biblioteca deodată | ✅ |
| 2.6.7 | Reparat: titluri greșite în setări | ✅ |
| 2.6.8 | Retrospectiva anului cu o pagină Steam Replay: numerele Steam lângă cele ale aplicației | ✅ |
| 2.6.9 | Reparat: modul autodistrugere pe Mac | ✅ |
| 2.7.0 | Reparat: o singură intrare în bara de activități și în meniul Start din Windows | ✅ |
| 2.7.1 | Reparat: Setup nu mai renunță din cauza unui program care s-a încheiat deja | ✅ |
| 2.7.2 | Asociază un telefon de oriunde, prin date mobile și cu VPN pornit | ✅ |
| 2.7.3 | iPhone-ul își arată propriul nume, iar zecimalele alese de tine contează peste tot | ✅ |
| 2.7.4 | Jurnalul de pe telefon este live și oricât de lung vrei | ✅ |
| 2.7.5 | Aplicația Android: înapoi la o versiune mai veche și un nume nou | ✅ |
| 2.7.6 | Timp de joc total cu până la 20 de zecimale, împărțit până la attosecunde | ✅ |
| 2.7.7 | Retrospectiva anului este acum și pe telefon | ✅ |
| 2.7.8 | O extensie de browser care arată pe paginile Steam cât de departe este aici un joc | ✅ |
| 2.7.9 | PC-ul rămâne treaz în timpul idle-ului și poate adormi când totul este terminat | ✅ |
| 2.8.0 | Un zar alege din propria ta bibliotecă ce joci azi | ✅ |
| 2.8.1 | Un calendar al lansărilor arată când apar jocurile de pe lista ta de dorințe | ✅ |
| 2.8.2 | Aplicația de telefon: Android 7.0 ajunge din nou la GitHub | ✅ |
| 2.8.3 | Aplicația de telefon: jurnalul nu se mai întrerupe la încărcare | ✅ |
| 2.8.4 | Vânător de ranguri: numărători inverse simple, un al doilea obiectiv și totalul în zile | ✅ |
| 2.8.5 | Bifează căderile de internet, caută-le mai târziu și vezi toate adresele IP | ✅ |
| 2.8.6 | Fir de alarmă: cât lipsește, de ce și cum se repară | ✅ |
| 2.8.7 | Aplicația de telefon: telefoanele Android își arată modelul | ✅ |
| 2.8.8 | Un telefon poate aduce alt telefon | ✅ |
| 2.8.9 | Telecomanda de pe telefon: totul pe o pagină clară, cu un singur cod QR | ✅ |
| 2.9.0 | Aplicația Android: demo fără PC, gata pentru Google Play | ✅ |
| 2.9.1 | Asistent de configurare: pas cu pas prin cele mai importante setări | ✅ |
| 2.9.2 | Vânător de ranguri: fiecare loc următor, și mult sub primii 100 | ✅ |
| 2.9.3 | Aplicația de telefon: valorile lungi nu mai strivesc textul | ✅ |
| 2.9.4 | Lista telefoanelor: cât de veche este actualizarea de securitate Android? | ✅ |
| 2.9.5 | Mesagerie: aceleași setări pe toate dispozitivele | ✅ |
| 2.9.6 | Notificări: un mesaj în loc de 29 și setări mai ordonate | ✅ |
| 2.9.7 | Aceleași setări pe toate dispozitivele, nu doar în mesagerie | ✅ |
| 2.9.8 | Setările programului pe telefon | ✅ |
| 2.9.9 | Aplicația de telefon: demo-ul nu se mai amestecă cu PC-ul tău real | ✅ |
| 3.0.0 | Întreabă din nou Steam Ladder dintr-o atingere, pe telefon și pe PC | ✅ |
| 3.0.1 | Vânător de ranguri: locurile și orele într-o singură listă, iar cardurile cu numere sus | ✅ |
| 3.0.2 | Modul autodistrugere: jocurile instalate pe bune, și niciun telefon nu îl poate porni | ✅ |
| 3.0.3 | Jocurile gratuite și cele cumpărate intră în idle pe rând, iar tu alegi prima listă | ✅ |
| 3.0.4 | Toate cartonașele rămase dintr-o singură trecere, cu mesaj când a sosit un cartonaș | ✅ |
| 3.0.5 | Liste de aceeași mărime în fiecare mod și doar rânduri întregi | ✅ |
| 3.0.6 | Un număr pentru fiecare schimbare și o pagină pentru ajutor și contact | ✅ |
| 3.0.7 | O mică petrecere când timpul tău de joc total atinge un obiectiv, pe PC și pe telefon | ✅ |
| 3.0.8 | Calculator de recuperare pentru clasamentul timpului de joc al unui joc | ✅ |
| 3.0.9 | Cât costă idle-ul în curent | ✅ |
| 3.1.0 | Android: un widget pentru ecranul principal | ✅ |
| 3.1.1 | Spune-i PC-ului ce să facă: comenzi vocale în aplicația de telefon | ✅ |
| 3.1.2 | Compară-ți timpul de joc cu prietenii de pe Steam | ✅ |
| 3.1.3 | iPhone: widgetul ajunge din urmă Android | ✅ |
| 3.1.4 | Aplicațiile Android și iPhone la egalitate | ✅ |
| 3.1.5 | Setările telefonului într-o ordine nouă, la fel peste tot de la început | ✅ |
| 3.1.6 | Un buton Salvează în loc să se schimbe totul imediat | ✅ |
| 3.1.7 | Timpul de joc se construiește din blocuri, pe propria pagină | ✅ |
| 3.1.8 | Constatări de securitate verificate și goluri închise | ✅ |
| 3.1.9 | Reparații pentru planurile de timp de joc și aplicațiile de telefon | ✅ |
| 3.2.0 | 100 % pierdut: jocuri terminate care au primit realizări noi | ✅ |
| 3.2.1 | Compară-ți timpul de joc cu prietenii și pe telefon | ✅ |
| 3.2.2 | Ascunde jocuri individuale în fiecare listă | ✅ |
| 3.2.3 | Extensie de browser: prețul și cel mai mic preț pe paginile magazinului | ✅ |
| 3.2.4 | Noutăți și note de actualizare pentru propriile tale jocuri | ✅ |
| 3.2.5 | Vinde tot inventarul cu viteza ta | ✅ |
| 3.2.6 | Compară-ți realizările cu prietenii de pe Steam | ✅ |
| 3.2.7 | Cumpără cartonașele lipsă într-un singur pachet | ✅ |
| 3.2.8 | Reparații pentru vânzare, prieteni, noutăți și jocuri ascunse | ✅ |
| 3.2.9 | Invizibil pentru prieteni | ✅ |
| 3.3.0 | Prețuri plătite | ✅ |
| 3.3.1 | Paznicul cartonașelor | ✅ |
| 3.3.2 | Reparații pentru paznicul cartonașelor, oprire și schimbarea conturilor | ✅ |
| 3.3.3 | Prețuri dorite pentru lista ta de dorințe | ✅ |
| 3.3.4 | Salvări copiate automat | ✅ |
| 3.3.5 | Nivelul tău Steam și cel mai ieftin drum în sus | ✅ |
| 3.3.6 | Copii mai sigure ale salvărilor, reparații pentru prețurile dorite și nivelul Steam | ✅ |
| 3.3.7 | Verificarea Steam observă când Steam schimbă ceva | ✅ |
| 3.3.8 | Capturi de ecran copiate automat în propriul tău folder | ✅ |
| 3.3.9 | Copii mai sigure ale capturilor și o verificare Steam mai blândă | ✅ |
| 3.4.0 | Ce jocuri pot pleca atunci când o unitate este plină | ✅ |
| 3.4.1 | Un jurnal a ceea ce ai jucat cu adevărat | ✅ |
| 3.4.2 | „Fă loc” și „Jurnal de joc” spun același lucru și nimic nu pleacă fără întrebare | ✅ |
| 3.4.3 | O vitrină cu cele mai rare realizări ale tale | ✅ |
| 3.4.4 | Scapă de mormanul rușinii | ✅ |
| 3.4.5 | „Vitrină cu trofee” se umple fără modul realizări, iar „Mormanul rușinii” îți știe ritmul adevărat | ✅ |
| 3.4.6 | Descărcările Steam dintr-o privire | ✅ |
| 3.4.7 | Vezi care dintre jocurile tale nu mai pot fi cumpărate | ✅ |
| 3.4.8 | Idle-ul revine mereu după o descărcare, iar „Oprește totul” ajunge la fiecare întrebare către Steam | ✅ |
| 3.4.9 | Vezi ce DLC-uri le lipsesc jocurilor tale și cât costă | ✅ |
| 3.5.0 | Vezi, schimbă și recuperează opțiunile de lansare ale tuturor jocurilor tale | ✅ |
| 3.5.1 | Opțiunile de lansare rămân întregi, parolele rămân ascunse și niciun DLC nu este uitat | ✅ |
| 3.5.2 | Câți oameni joacă jocurile tale chiar acum | ✅ |
| 3.5.3 | Vezi salvările din Steam Cloud și copiază-le pe PC | ✅ |
| 3.5.4 | Steam Cloud este cu adevărat copiat, iar numărul de jucători știe ce este obișnuit | ✅ |
| 3.5.5 | Notițe, note și stări proprii pentru fiecare joc | ✅ |
| 3.5.6 | Jocurile tale din alte magazine, comparate cu Steam | ✅ |
| 3.5.7 | Notițele nu sunt niciodată suprascrise și niciun launcher nu își pierde jocurile | ✅ |
| 3.5.8 | Programe care pornesc și se încheie odată cu jocurile tale | ✅ |
| 3.5.9 | Urmărește și salvează modurile tale din Atelier | ✅ |
| 3.6.0 | Fiecare limbă este un fișier separat | ✅ |
| 3.6.1 | Alege-ți fontul: 60 incluse, peste 1.800 în plus la cerere | ✅ |
| 3.6.2 | Limbile rămân, modurile de pe unitățile deconectate nu se pierd, programele pornesc sigur | ✅ |
| 3.6.3 | Cinci limbi noi: indoneziană, vietnameză, thailandeză, bengaleză și urdu | ✅ |
| 3.6.4 | Extensie de browser: valori de piață pe paginile Steam | ✅ |
| 3.6.5 | Limbile și fonturile stau doar în folderele lor | ✅ |
| 3.6.6 | Zarul fonturilor: alt font la fiecare câteva minute, ore, zile, săptămâni sau luni | ✅ |
| 3.6.7 | O seară de jocuri cu prietenii de pe Steam | ✅ |
| 3.6.8 | Actualizările silențioase păstrează scurtătura de pe desktop, un Setup eșuat spune asta | ✅ |
| 3.6.9 | Trei dialecte: bavareză, germana de jos și germana elvețiană | ✅ |
| 3.7.0 | Seara de jocuri cunoaște prieteni noi, browserul întreabă calm, sistemele în dialect primesc germana | ✅ |
| 3.7.1 | Toată aplicația de telefon în timp real | ✅ |
| 3.7.2 | Ambii timpi pe telefon: pentru jocurile pe care le ai acum și cu toate pachetele gratuite | ✅ |
| 3.7.3 | Autentificarea Steam cu telefonul funcționează din nou, cu un avertisment înainte să expire | ✅ |
| 3.7.4 | O pagină principală nouă pe GitHub, care se citește dintr-o privire | ✅ |
| 3.7.5 | Nivelul Steam și cartonașele de schimb îți găsesc din nou insignele | ✅ |
| 3.7.6 | Fiecare listă umple fereastra, oricât de mare ar fi | ✅ |
| 3.7.7 | Ecranul complet are o ieșire vizibilă, iar o a doua pornire nu deschide un al doilea program | ✅ |
| 3.7.8 | Un banner nou: un nod nesfârșit din sârmă de oțel | ✅ |
| 3.7.9 | Insignele de pe pagina principală sunt din nou în ordine | ✅ |
| 3.8.0 | Bannerul se mișcă acum | ✅ |
| 3.8.1 | Dialectele se mută de pe prima pagină în wiki | ✅ |
| 3.8.2 | Limbă nouă: spaniolă (America Latină) | ✅ |
| 3.8.3 | Un pachet refuzat nu mai ține pe loc toate celelalte pachete gratuite | ✅ |
| 3.8.4 | Tu stabilești câte pachete aleatorii se verifică după un refuz | ✅ |
| 3.8.5 | Douăsprezece lucruri mici din fereastra veche au revenit | ✅ |
| 3.8.6 | Limbă nouă: portugheză (Portugalia) | ✅ |
| 3.8.7 | Limbă nouă: malaeză | ✅ |
| 3.8.8 | Limbă nouă: cehă | ✅ |
| 3.8.9 | Limbă nouă: maghiară | ✅ |
| 3.9.0 | Limbă nouă: română | ✅ |
| 3.9.1 | Limbă nouă: suedeză | ✅ |
| 3.9.2 | Limbă nouă: greacă | ✅ |
| 3.9.3 | Limbă nouă: bulgară | ✅ |
| 3.9.4 | Fereastra rămâne la îndemână când monitoarele se opresc și pornesc | ✅ |
| 3.9.5 | Limbă nouă: daneză | ✅ |
| 3.9.6 | Limbă nouă: finlandeză | ✅ |
| 3.9.7 | Limbă nouă: norvegiană bokmål | ✅ |
| 3.9.8 | Cumpără cartonașele lipsă: PC-ul citește prețurile tuturor seturilor | ✅ |
| 3.9.9 | O singură activitate live pentru fiecare PC pe iPhone | ✅ |
| 4.0.0 | Un nod viu în prezentarea generală și o pictogramă nouă | ✅ |
| 4.0.1 | Cumpără cartonașele lipsă: termină seturile începute și vezi ce aduc pentru nivelul tău Steam | ✅ |
| 4.0.2 | Aplicația de telefon anunță versiunile noi | ✅ |
| 4.0.3 | Rotirea telefonului nu mai pierde nimic | ✅ |
| 4.0.4 | 404: noutățile nu au fost găsite | ✅ |
| 4.0.5 | Programul nu se mai blochează | ✅ |
| 4.0.6 | Demo-urile rămân afară și au propria bifă | ✅ |
| 4.0.7 | Steam Ladder: un comutator pentru susținători și clasamentul întreg | ✅ |
| 4.0.8 | Limbă nouă: croată | ✅ |
| 4.0.9 | Limbă nouă: slovacă | ✅ |
| 4.1.0 | Limbă nouă: lituaniană | ✅ |
| 4.1.1 | Limbă nouă: slovenă | ✅ |
| 4.1.2 | Limbă nouă: letonă | ✅ |
| 4.1.3 | Limbă nouă: estonă | ✅ |
| 4.1.4 | Limbă nouă: irlandeză | ✅ |
