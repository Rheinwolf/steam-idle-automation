# Plan razvoja

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · **Hrvatski** · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Natrag na početnu stranicu](README.md)

Svaka verzija s onim što je donijela. Pojedinosti su u [popisu promjena](CHANGELOG.md).

| Verzija | Sadržaj | Stanje |
|---|---|---|
| 0.0.1 | Prvi commit: repozitorij sa svojim README-om | ✅ |
| 0.0.2 | Kostur projekta, licencija, dokumentacija, prijevodi | ✅ |
| 0.0.3 | Ispravak: tijek izdavanja za SHA-256 repozitorij | ✅ |
| 0.0.4 | Pozadinski proces (`steam_api64.dll` putem `ctypes`, više verzija SDK-a, postignuća po želji) | ✅ |
| 0.0.5 | Tkinter sučelje, učitavanje biblioteke, filtri, red čekanja, datoteka napretka, `start.bat` | ✅ |
| 0.0.6 | Moderno tamno sučelje s pregledom uživo: igre koje rade, preostalo vrijeme, trake napretka | ✅ |
| 0.0.7 | Ciljno vrijeme igranja: svaka igra radi samo dok malo ne prijeđe cilj, najkraće najprije | ✅ |
| 0.0.8 | Način „Samo postignuća”: otključavanje postignuća bez idlanja vremena igranja | ✅ |
| 0.0.9 | Cijela biblioteka: besplatne licencije, instalirane aplikacije/alati, vlastiti AppID-ovi, filtri, napredak cijele biblioteke | ✅ |
| 0.1.0 | Potpuna lokalna Steam biblioteka (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatski `steam_api64.dll`, prijenosni i instalacijski `.exe` | ✅ |
| 0.1.1 | Ispravak: brzi test Windows izdanja u GitHub Actionsu | ✅ |
| 0.1.2 | Ispravak: postignuća s DLL-ovima Steam SDK-a 1.35–1.49 (putem ISteamClient) | ✅ |
| 0.1.3 | Tempo postignuća (najviše po igri + razmak u sekundama) i odabir zajedničke mape podataka (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Potpuni pregled postignuća (`unlocked / total`, trake napretka, otvorene i gotove igre, ažuriranje uživo) | ✅ |
| 0.1.5 | Gumb za pokretanje koji zna trenutačni način, pregled tempa postignuća | ✅ |
| 0.1.6 | Zaseban broj istodobnih igara za postignuća (`Games at once`, zadano 1), neovisan o idlanju vremena igranja | ✅ |
| 0.1.7 | API ključ po želji (trenutačni način s lokalnim Steam klijentom + usporedba prednosti i mana, hibridni API način ostaje aktivan) | ✅ |
| 0.1.8 | Automatsko čišćenje Steamovih ostataka (prazan međuspremnik shadera i napušteni registar deinstaliranih igara), savjet u sučelju i ponovno pokretanje Steama jednim klikom | ✅ |
| 0.1.9 | **🎁 Besplatni paketi i automatski lanac:** Detaljna pretraga i filtri besplatnih paketa (SVE / bez demoverzija / postignuća / uvoz sa SteamDB-a) → preuzimanje (50/h u pozadini) → ponovno učitavanje → postignuća → vrijeme igranja | ✅ |
| 0.2.0 | **🎁 Pregled besplatnih paketa uživo i poredak po najviše postignuća:** Obojena tablica uživo sa 6 stupaca, poredak `🏆 Most Achievements first`, ispravak sesije CookieJar, `✔ Test session` i pouzdano prepoznavanje čekanja od 50/h | ✅ |
| 0.2.1 | **🎁 Besplatni paketi u Pregledu, pospremljene Postavke i automatska provjera čekanja:** Zbijen prikaz besplatnih paketa u Pregledu (`⏱` / `🏆` / `🎁`), postavke sesije i lanca premještene u Postavke, podesiva automatska provjera čekanja od 60 s i ponovni početak od prvog bez gubitka | ✅ |
| 0.2.2 | **Zajednička 32 mjesta, neovisno pokretanje i zaustavljanje, `0 = off` / beskonačni način te prijenos SVIH besplatnih paketa uživo + međuspremnik:** Neovisni prolazi za vrijeme igranja / postignuća / besplatne pakete s upozorenjem `32/32`, uklonjen stari potvrdni okvir za postignuća u dodacima, prijenos u stvarnom vremenu i međuspremnik `free_cache.json` na disku za SVE besplatne pakete bez ograničenja `x/50` | ✅ |
| 0.2.3 | **Prilagodljivo učenje preostalog vremena u sva 3 načina (`eta_stats.json`):** Trajanje te datum i vrijeme završetka za vrijeme igranja, postignuća i besplatne pakete (s učenjem višednevnog ritma zaštićenim od naglih skokova, koje s vremenom postaje točnije) + preostalo vrijeme pretraživanja uživo | ✅ |
| 0.2.4 | **Virtualizirane tablice cijelog kataloga (`VirtualTable`, 60 FPS za više od 66.000 redaka):** Uklonjeno ograničenje prikaza od 450 redaka, pa se može doći do svakog učitanog besplatnog paketa, sa stupcem mjesta `#` i pokazivačem raspona uživo (`Rows 1–18 of 66,122`), a uz to virtualizirane tablice vremena igranja i postignuća te pretraga `packageinfo.vdf` s međuspremnikom | ✅ |
| 0.2.5 | **Automatsko osvježavanje (pri pokretanju i uživo) + pripravnost / način promatranja:** Uvijek osvježava biblioteku pri pokretanju, povremeno tijekom rada (podesivo, zadano 3 min) i automatski kad besplatni paketi preuzmu nove igre – završeni prolazi za vrijeme igranja i postignuća ostaju u stanju **⏸ Pripravnost** i čekaju nove igre do ručnog zaustavljanja | ✅ |
| 0.2.6 | **Otporna pretraga besplatnih paketa do 100 %:** Strpljiv automatski nastavak nakon `HTTP 429` s odbrojavanjem uživo i prilagodljivim tempom, automatski ponovni pokušaji za `5xx` / istek vremena / `IncompleteRead` i prazne stranice usred kataloga, pa pretrage od 10.000 do više od 66.000 unosa idu sve do 100 % bez ranog prekida | ✅ |
| 0.2.7 | **Isticanje retka + Steam poveznice dvostrukim klikom, ispravak UTF-8 u procesu i determinističkih 100 %:** Klik ističe redak u svim stupcima, a dvostruki klik (`Enter`) otvara njegovu stranicu u Steam trgovini; ispravljeno rušenje `cp1252` zbog Unicode naziva postignuća; determinističko pretraživanje kataloga `Released_DESC` (bez oko 30 % duplikata po relevantnosti) + neometajuće upozorenje kad sesija noću istječe | ✅ |
| 0.2.8 | **Ugrađena Steam prijava u malom pregledniku i automatska obnova sesije svaka 24 h (`steam_login.py`):** Skočni prozor bez okvira `🌐 Steam Login` jednim klikom (Edge/Chrome/Brave) sam hvata i provjerava `sessionid` + `steamLoginSecure` bez razvojnih alata F12, a uz to tiha obnova kolačića u pozadini svaka 24 h kad je uključeno „Remember me” | ✅ |
| 0.2.9 | **Ispravak ponovnog pokretanja Edgea u malom pregledniku na Windowsima 11:** Ispravlja prerani prekid zbog Edgeova sloja kompatibilnosti (`--edge-skip-compat-layer-relaunch`), prati radi li preglednik putem CDP-a, uredno zatvara putem `Browser.close` bez zaostalih procesa i preusmjerava na početnu stranicu Steam trgovine umjesto `/account/licenses/` | ✅ |
| 0.3.0 | **Podesiv neprekidan zapisnik za otklanjanje grešaka (`debug_log.py`):** 3 razine zapisnika po izboru (**isključeno** / **samo važno** / **sve**, potpun trag uklj. `worker --debug`, HTTP/CDP/mjesta/rušenja) koje dopisuju u jedan neprekidan `steam_idle.log` s praznim retkom pri svakom pokretanju, automatsko prekrivanje tajni i brza traka s alatima na kartici **📜 Zapisnik** | ✅ |
| 0.3.1 | **Automatsko preskakanje nakon 3 pokušaja, sigurno tijekom čekanja, i prozor s preskočenim paketima:** Nakon 3 potvrđena odbijanja izvan čekanja automatski preskače pojedine nedostupne ili regionalno zaključane besplatne pakete (s izmjeničnim provjerama čekanja da ništa ne zapne), točne razloge čuva u `claimed_free.json`, a **`X skipped ↗`** pod **Dodano** može se kliknuti, s filtrom kategorija, pretragom, poveznicom na Steam trgovinu i **↻ Retry** | ✅ |
| 0.3.2 | **Uvijek vidljive, veće i kontrastnije trake za pomicanje:** Najmanja visina klizača od 10 % (`virtual_table.py`), pa se na popisima od 25.000 do više od 100.000 redaka nikad ne smanji na 1 px, sve trake za pomicanje u stalnom čeličnoplavom Steam stilu od oko 19 px s crtama za hvat, slažu se prve pa se nikad ne odrežu, a zamijenjena je i sustavska traka kartice zapisnika koja se sama skrivala | ✅ |
| 0.3.3 | **Ručno preskakanje desnim klikom za besplatne pakete:** Desni klik na bilo koji redak paketa preskače ga (ili poništava preskakanje), otvara njegovu Steam stranicu ili kopira njegov AppID/SubID — djeluje uživo i tijekom aktivnog čekanja, a prikazuje se pod **👤 Ručno preskočeno** u prozoru **`X skipped ↗`** | ✅ |
| 0.3.4 | **Nasumična provjera cijelog kataloga protiv 3 i više blokiranih zaredom:** Prije nego što nakon 3 uzastopna `HTTP 500` proglasi čekanje, isprobava do 2 nova nasumična paketa iz cijelog kataloga — čisto rješava zastoje čak i s više od 10 regionalno zaključanih igara zaredom na vrhu (a i provjere čekanja su nasumične) | ✅ |
| 0.3.5 | **Čišćenje neuspjelih nasumičnih provjera i jasnije boje tablice:** Neuspjele nasumične provjere i provjere čekanja odmah se vraćaju na `"waiting"` na svoje prvotno mjesto (bez zapelih zelenih redaka) uz ažuriranje sučelja bez sukoba; topla jantarna za zahtjeve u tijeku, zelena isključivo za dodane pakete | ✅ |
| 0.3.6 | **Podesiv redoslijed otključavanja i pregleda postignuća (7 načina + miješanje uživo):** Izbornik redoslijeda u **🏆 postignuća** i Postavkama (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) s preslagivanjem reda čekanja uživo | ✅ |
| 0.3.7 | **Usklađivanje 1:1 tablice postignuća i reda čekanja te ponovno stavljanje u red desnim klikom:** Već provjereni naslovi s postignućima zaštićenima na poslužitelju uredno stoje pod `✔ checked (protected)` ispod stvarno otvorenih igara (bez skakanja pri pokretanju i zaustavljanju), s desnim klikom **↻ Ponovno provjeri postignuća** | ✅ |
| 0.3.8 | **Stabilno izdanje za sve platforme (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 i ARM64):** Potpuni Steamworks za macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 i `libsteam_api.so` ELF64), Steam mape (uklj. Flatpak/Snap), dotjerano sučelje na macOS-u i Linuxu, pakiranje `.dmg` / `.tar.gz` / `.deb` te CI i izdavanje na 4 operacijska sustava | ✅ |
| 0.3.9 | **Tamna naslovna traka i kad prozor nije aktivan, čisti padajući izbornici te pokretanje/preuzimanje pojedinačno desnim klikom:** Sustavska tamna DWM naslovna traka na Windowsima 10/11 koja ostaje tamna i bez fokusa, bez zaostalog plavog isticanja teksta u izborniku, te pokretanje i preuzimanje jedne igre ili paketa desnim klikom u sva 3 načina (**⏱ Vrijeme igranja**, **🏆 postignuća**, **🎁 Besplatni paketi**) | ✅ |
| 0.4.0 | Besplatni paketi nove igre uživo predaju vremenu igranja i postignućima | ✅ |
| 0.4.1 | Ispravak: zatvaranje maksimiziranog prozora više ne klika kroz njega na prozor iza | ✅ |
| 0.4.2 | Novo izdanje: izvorna Flutter/Dart aplikacija za računalo | ✅ |
| 0.4.3 | Flutter izdanje: sve funkcije Python aplikacije, a uz to regresijski testovi | ✅ |
| 0.4.4 | Flutter izdanje: sve postavke, međuspremnik naslovnica, potpun zapisnik za otklanjanje grešaka i instalacijski program za Windows | ✅ |
| 0.4.5 | Besplatni paketi: statistika uživo, postavke pretraživanja na licu mjesta, 8 načina poretka | ✅ |
| 0.4.6 | Ispravljen popis besplatnih paketa: postignuća, poredak, razlozi pauze, nazivi, AppID i odabir | ✅ |
| 0.4.7 | Flutter: postavke koje su se samo spremale sada stvarno rade, sigurnosna pitanja, „Show list” i „Test session” | ✅ |
| 0.4.8 | Flutter: izbornici desnog klika, puni popis preskočenog, objašnjenja, vlastita mapa podataka, redoslijed pretraživanja trgovine | ✅ |
| 0.4.9 | Flutter aplikacija na engleskom i njemačkom s promjenom jezika | ✅ |
| 0.5.0 | Python aplikacija: redoslijed popisa besplatnih paketa, kartice stanja i pločice koje se mogu kliknuti | ✅ |
| 0.5.1 | Igre koje Steam odbija preskaču se tijekom prolaza za postignuća | ✅ |
| 0.5.2 | Zasebni instalacijski programi za Python i Flutter, ispravne oznake verzija | ✅ |
| 0.5.3 | Python/Tkinter i Flutter/Dart postaju dva zasebna programa | ✅ |
| 0.5.4 | Cijela se biblioteka opet pronalazi (Steamov novi podijeljeni međuspremnik appinfo) | ✅ |
| 0.5.5 | Redoslijed vremena igranja (najprije najmanje preostalog) i pouzdano zaustavljanje na cilju | ✅ |
| 0.5.6 | Jedan popis po redoslijedu pokretanja, kartice za postignuća, prijenosni Flutter kao jedan EXE | ✅ |
| 0.5.7 | 📱 Telefonski daljinski upravljač za oba programa | ✅ |
| 0.5.8 | Zajednički Setup za oba programa; svaki Setup služi i za ažuriranje | ✅ |
| 0.5.9 | Polje za pretragu u svakom stupcu tablice | ✅ |
| 0.6.0 | Steamovo stvarno ograničenje besplatnih licencija, ispravak HTTP 403, sva 84 koda rezultata | ✅ |
| 0.6.1 | Prijenosne verzije za Linux (AppImage) i macOS (ZIP) | ✅ |
| 0.6.2 | Igre u vlasništvu sa Steam računa, provjera prije preuzimanja, filtri za ignorirano i popis želja | ✅ |
| 0.6.3 | Zaštićena postignuća se preskaču, zaštita povrata novca | ✅ |
| 0.6.4 | Kolačići Steam prijave čuvaju se u Upravitelju vjerodajnica sustava Windows | ✅ |
| 0.6.5 | 📱 Telefonska aplikacija za Android i iPhone | ✅ |
| 0.6.6 | Besplatni paketi: samo pokloni, demoverzije stvarno isključene | ✅ |
| 0.6.7 | Prikaz postignuća za svaku igru: otključavanje ili zaključavanje pojedinih postignuća | ✅ |
| 0.6.8 | Prirodno otključavanje postignuća: najčešća najprije, nasumične stanke | ✅ |
| 0.6.9 | Način promatranja: sam preuzima vremenski ograničene poklone | ✅ |
| 0.7.0 | Počisti besplatne licence | ✅ |
| 0.7.1 | Skupljanje kolekcionarskih kartica | ✅ |
| 0.7.2 | Idlanje pauzira dok igraš | ✅ |
| 0.7.3 | Koristi Steamov vlastiti steamclient64.dll | ✅ |
| 0.7.4 | Aktiviranje mnogo Steam ključeva odjednom | ✅ |
| 0.7.5 | Popis želja i alarm za ponude | ✅ |
| 0.7.6 | Prostor na disku i instalacije | ✅ |
| 0.7.7 | Šifrirani telefonski daljinski upravljač (TLS s vezanim certifikatom) | ✅ |
| 0.7.8 | Upravljanje spremljenim igrama | ✅ |
| 0.7.9 | Igre koje rade više ne prikazuju trenutačni prolaz dvaput | ✅ |
| 0.8.0 | Pospremanje biblioteke po želji, pametnije čišćenje besplatnih licencija | ✅ |
| 0.8.1 | Pametnija višestupanjska procjena preostalog vremena koja uči tvoj ritam | ✅ |
| 0.8.2 | Certifikati iz provjerenih biblioteka (bez vlastite kriptografije) | ✅ |
| 0.8.3 | Cilj idlanja „cijena po satu” | ✅ |
| 0.8.4 | Provjerena ažuriranja, sigurniji telefonski daljinski upravljač, pregledani rezultati provjere koda | ✅ |
| 0.8.5 | Nadzorna ploča statistike s vrijednošću računa | ✅ |
| 0.8.6 | Standardi zajednice, predlošci i wiki na 17 jezika | ✅ |
| 0.8.7 | Potpuni wiki: 12 stranica na 17 jezika | ✅ |
| 0.8.8 | Wiki je zasad povučen | ✅ |
| 0.8.9 | Besplatni paketi nastavljaju nakon prekida interneta | ✅ |
| 0.9.0 | Potpuni wiki: 12 stranica na 17 jezika | ✅ |
| 0.9.1 | Pokretanje s računalom, nastavak nakon ponovnog pokretanja, alarm na telefonu kad računalo nema vezu | ✅ |
| 0.9.2 | Prepoznaju se DLC-ovi i modovi bez osnovne igre | ✅ |
| 0.9.3 | Besplatne osnovne igre najprije, plaćene igre se preskaču, ispravljeno „Retry skipped” | ✅ |
| 0.9.4 | Ponovni pokušaj za zaštićena postignuća, prozor za ponovno učitavanje besplatnih paketa | ✅ |
| 0.9.5 | Međuspremnik besplatnih paketa sprema se čitljivo (jedan unos po retku) | ✅ |
| 0.9.6 | Ponovni pokušaj za zaštićena postignuća iz izbornika na vlastitoj kartici | ✅ |
| 0.9.7 | Pošteni brojači tijekom pretraživanja, prozori se otvaraju iznad prozora programa | ✅ |
| 0.9.8 | Jasan razlog za svaku stranicu trgovine bez besplatne licencije | ✅ |
| 0.9.9 | Setup najprije zatvara program koji radi, zadržava prečac na radnoj površini, izgled Design Alpha | ✅ |
| 1.0.0 | Prepoznaje se rani pristup, o ograničenju aktivacija odlučuje Steam | ✅ |
| 1.0.1 | Design Alpha Setup prikazuje popis kopiranih datoteka uživo | ✅ |
| 1.0.2 | Spremanje otporno na rušenje u obje aplikacije, kontrola prije izdanja | ✅ |
| 1.0.3 | Paketi se preuzimaju redoslijedom koji popis prikazuje | ✅ |
| 1.0.4 | Svako izdanje gradi točno onaj commit koji ga je pokrenuo | ✅ |
| 1.0.5 | Nema više lažnog „session expired” na Steamovu ograničenju | ✅ |
| 1.0.6 | Stranica postavki u najviše tri stupca na širokim zaslonima | ✅ |
| 1.0.7 | Ukupno preostalo vrijeme za sva tri načina | ✅ |
| 1.0.8 | Spojeni cilj, promjena cilja uživo tijekom prolaza | ✅ |
| 1.0.9 | Broj postignuća kao na Steam profilu (može se prebaciti) | ✅ |
| 1.1.0 | 🤖 AI pomoćnici (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … mogu čitati program i (po želji) njime upravljati | ✅ |
| 1.1.1 | „Connect Claude Desktop” pronalazi novu mapu podataka programa Claude | ✅ |
| 1.1.2 | Nastavlja raditi kraj sata (ikona s pregledom), pamti prozor | ✅ |
| 1.1.3 | Provjera Steam profila objašnjena u postavkama i može krenuti ispočetka; ispravljen broj profila | ✅ |
| 1.1.4 | Opet potpun plan razvoja, svako izdanje postaje GitHub deployment | ✅ |
| 1.1.5 | Windows .exe s vlastitim bootloaderom i pojedinostima datoteke (izdavač Rheinwolf), manje lažnih uzbuna Defendera | ✅ |
| 1.1.6 | Svako izdanje dobiva i svoj paket; stara izdanja zabilježena kao deploymenti | ✅ |
| 1.1.7 | Svaka JSON datoteka čitljiva i poredana A–Z / 0–∞, novi unosi na svojem mjestu | ✅ |
| 1.1.8 | Izvorna preuzimanja za Windows ARM64 za oba programa (Steam proces ostaje x64) | ✅ |
| 1.1.9 | Cijeli Steam katalog u međuspremniku (ažuriranje / ponovna izgradnja) i vlastita mapa za međuspremnik | ✅ |
| 1.2.0 | Katalog popisuje svaku aplikaciju (demoverzije, DLC, modovi …) s podacima iz trgovine i prozorom statistike | ✅ |
| 1.2.1 | Jedan zajednički popis promjena: zajedničke promjene pišu se jednom | ✅ |
| 1.2.2 | Uparivanje telefona šifrirano Windowsima, jednokratni kodovi, računalo se opet pronalazi, vlastita TOTP lozinka, početni zaslon aplikacije | ✅ |
| 1.2.3 | Ispravak za Flutter: šifriranje starih postavki više ne blokira config.json | ✅ |
| 1.2.4 | Jedan animirani Windows Setup za oba programa (x64/ARM64), pojedinačne datoteke u jednom ZIP-u | ✅ |
| 1.2.5 | Ažuriranje u nekoliko sekundi bez instalacijskog programa: preuzimanje u pozadini, jedan klik, igre nastavljaju raditi | ✅ |
| 1.2.6 | Flutter program na Linuxu i macOS-u, po jedan Setup za Linux (.run) i macOS (.dmg) | ✅ |
| 1.2.7 | Steam prijava preživljava ažuriranja, zatvaranje prozora za prijavu više ne zaglavljuje gumb | ✅ |
| 1.2.8 | Provjera Steam profila opet obuhvaća cijeli katalog (najprije brojevi, 429 usporava) | ✅ |
| 1.2.9 | Steamov vlastiti steamclient64.dll svugdje je zadan (DLL igre = opcija za otklanjanje grešaka) | ✅ |
| 1.3.0 | Svaki deployment navodi svoju verziju, nema više praznina | ✅ |
| 1.3.1 | Svi međuspremnici u jednoj SQLite datoteci (steam_cache.db), upravljanje međuspremnikom u postavkama | ✅ |
| 1.3.2 | Potpuno Windows izdanje verzije 1.3.1 (Flutter testovi i na Windowsima) | ✅ |
| 1.3.3 | Uvijek najnoviji SQLite u oba programa, verzija vidljiva u upravljanju međuspremnikom | ✅ |
| 1.3.4 | Upravljanje međuspremnikom uživo i točno, međuspremnik besplatnih paketa sa svim vrstama | ✅ |
| 1.3.5 | Probni Windows Setup za svaki pull request (isprobaj prije izdanja) | ✅ |
| 1.3.6 | AES-256 šifriranje svih tajni na svakom sustavu + paket za prijenos (Argon2id) | ✅ |
| 1.3.7 | Uređivač statistike i postignuća (uređivanje vrijednosti kao SAM/SGI, sigurnosne kopije, 20 opcija) | ✅ |
| 1.3.8 | Rasporedi idlanja: kada koja funkcija smije raditi (pravila, po funkciji, razdoblje datuma) | ✅ |
| 1.3.9 | Mjesta spremanja izvan Steam Clouda iz baze Ludusavi | ✅ |
| 1.4.0 | Python sučelje na 17 jezika, prati jezik sustava | ✅ |
| 1.4.1 | Uređivač spremljenih igara (JSON/INI/XML/plist/SQLite/registar/hex, kopija prije svake promjene, 22 opcije) | ✅ |
| 1.4.2 | Izvorna iPhone aplikacija s Liquid Glassom (iOS 26), nove ikone aplikacije, 26 opcija dizajna | ✅ |
| 1.4.3 | Flutter sučelje na 17 jezika, prati jezik sustava | ✅ |
| 1.4.4 | Ispravak: Python prozor zamrzavao se na „Check for updates” | ✅ |
| 1.4.5 | Ispravak: besplatni paketi više ne navode neobjavljene igre („Coming soon”) | ✅ |
| 1.4.6 | Međuspremnik i Steam katalog na jednom mjestu, provjera profila više ne kreće ispočetka od biblioteke | ✅ |
| 1.4.7 | Vlastita kartica Spremljene igre: pretraži cijelu biblioteku, uredi, kopiraj ili otvori jednim klikom; desni klik → Uredi | ✅ |
| 1.4.8 | Ispravak: kotačić miša pomicao je i prozor iza prozora s porukom | ✅ |
| 1.4.9 | Kartica Pretraživanje trgovine: cijeli Steam katalog, filtri, predlošci, skrivanje igara u vlasništvu | ✅ |
| 1.5.0 | Prozor za ažuriranje prikazuje zajedničke promjene; ažuriranje jednim klikom za instalacije za sve korisnike | ✅ |
| 1.5.1 | Besplatni paketi: fini filtar po ocjeni, oznakama i jeziku, igraći testovi, pauza dok igraš | ✅ |
| 1.5.2 | Idlanje pauzira dok igraš na drugom uređaju (npr. Steam Deck) | ✅ |
| 1.5.3 | Zbirke se same pune po pravilima (demoverzije, 100 %, žanr, oznake, ocjena …), s pregledom i kopijom | ✅ |
| 1.5.4 | Tempo otključavanja kao pri pravom igranju: redoslijed i stanke prema svjetskim postocima ili javnom profilu prijatelja | ✅ |
| 1.5.5 | Naredbeni redak i način poslužitelja bez prozora, a uz to Docker slika sa Steamom | ✅ |
| 1.5.6 | AI pomoćnici i u Flutter programu; pravi Claude dodatak u svakom izdanju; prozor za povezivanje s lampicama | ✅ |
| 1.5.7 | Spremljene igre običnim riječima, izbornik varanja za 20 igara, modovi iz vlastitog GitHub repozitorija (samo igre bez mreže) | ✅ |
| 1.5.8 | Novi Python prozor (Qt) s dizajnima, trčećim svjetlom i glatkim pomicanjem; klasični prozor ostaje dostupan | ✅ |
| 1.5.9 | Prebacivanje između vlastitih Steam računa bez lozinke; svaki račun s vlastitim popisima i postavkama | ✅ |
| 1.6.0 | Jedan animirani Setup za Linux: oba programa, x86_64 i ARM64 u jednoj datoteci | ✅ |
| 1.6.1 | Kolekcionarske kartice, inventar i tržište zajednice u jednom prozoru: cijene, vrijednosti u draguljima, kartice koje nedostaju, prodaja tek nakon tvojeg pristanka | ✅ |
| 1.6.2 | Pomoćnik za Steam događanja: što rasprodaja daje besplatno, što je još otvoreno, datumi i podsjetnici; red otkrića na zahtjev | ✅ |
| 1.6.3 | Upravljanje snimkama zaslona (kopija, vraćanje, izvoz, dodavanje) i datotekama Radionice, uključujući ostatke deinstaliranih igara | ✅ |
| 1.6.4 | Cilj idlanja „koliko ljudima treba da prijeđu igru” (IGDB ili vlastita vremena) sa stupcem u biblioteci | ✅ |
| 1.6.5 | Najbržih 100 % u tvojoj biblioteci, pretraga vodiča za svako postignuće, grafikon tvojih otključavanja kroz vrijeme | ✅ |
| 1.6.6 | Koristi slobodna mjesta postignuća za vrijeme igranja | ✅ |
| 1.6.7 | Flutter program: upotrebljiv odmah nakon ažuriranja, igre koje rade ostaju vidljive, prozor se otvara na pravom monitoru | ✅ |
| 1.6.8 | Slike igara koje nedostaju nadopunjuju se sa Steama i SteamGridDB-a, slike na popisu Python biblioteke | ✅ |
| 1.6.9 | Steam obitelj: posuđene igre s vlasnikom i opreznim pravilima za njihovo idlanje | ✅ |
| 1.7.0 | Sve nove funkcije testirane zajedno: ispravljena zajednička mjesta, mali prozori i zaostali njemački tekstovi | ✅ |
| 1.7.1 | Prozor za ažuriranje s cijelim popisom promjena na tvojem jeziku; nedovršena izdanja se preskaču | ✅ |
| 1.7.2 | Novi prozor: glatko pomicanje, filtriranje bez čekanja, slike učitane unaprijed; igre nastavljaju raditi pri promjeni prozora | ✅ |
| 1.7.3 | Setup ažurira dok igre rade | ✅ |
| 1.7.4 | Po želji slike cijele Steam trgovine unaprijed: najprije se mjeri veličina, pauza i nastavak | ✅ |
| 1.7.5 | Igre bez licencije broje se kao provjerene umjesto da zauvijek ostanu otvorene | ✅ |
| 1.7.6 | Brojevi redaka krajnje lijevo na svakom popisu igara, samo kao orijentir pri pomicanju | ✅ |
| 1.7.7 | Automatska ažuriranja: isključeno, samo preuzimanje ili samostalna instalacija, s vlastitim vremenima traženja i bez pitanja Windowsa | ✅ |
| 1.7.8 | Slike iz trgovine opet se učitavaju nakon što je Steam preselio poslužitelj slika, a pogreške navode pravi razlog | ✅ |
| 1.7.9 | Novi je prozor posložen i zbijen: vlastite stavke izbornika, postavke u sredini, zumiranje popisa i prozora | ✅ |
| 1.8.0 | Automatska ažuriranja više ne čekaju besplatne pakete, koji poslije nastavljaju ondje gdje su stali | ✅ |
| 1.8.1 | Besplatni paketi nastavljaju nakon ažuriranja i kad Steam prijava nije spremljena | ✅ |
| 1.8.2 | Vrijeme igranja broji se jednom: točni sati nakon ažuriranja, zaustavljanja ili pauze | ✅ |
| 1.8.3 | Sve mape u jednom pregledu: svaku premjesti na vlastito mjesto, sigurno kopirano i uspoređeno | ✅ |
| 1.8.4 | Novi besplatni paketi stižu uživo sa Steamova popisa promjena i idu na početak reda čekanja | ✅ |
| 1.8.5 | Ažuriranja se mogu najaviti push porukom umjesto traženjem; fiksnog vremena traženja više nema | ✅ |
| 1.8.6 | Nakon ažuriranja prozor se vraća maksimiziran i na svojem monitoru, čak i ako je bio smanjen | ✅ |
| 1.8.7 | Ikona kraj sata je tu dok god program radi | ✅ |
| 1.8.8 | Push poruke na telefon čak i kad je aplikacija zatvorena, a uz to alarm kad računalo utihne | ✅ |
| 1.8.9 | Tržište kartica: najviši nalog za kupnju, nove cijene za vlastite ponude, izrada i otvaranje paketa kartica, popravljena prijava u zajednicu | ✅ |
| 1.9.0 | Vrijeme prelaska, Steam Deck i ProtonDB u pretrazi trgovine i pravilima zbirki, predlošci „Savladano” i „Napušteno” | ✅ |
| 1.9.1 | Značke pokazuju koje kartice koje nedostaju ima bot SteamCardExchangea, s poveznicom (ponude za razmjenu se ne šalju) | ✅ |
| 1.9.2 | Steam Deck: dodatak za Decky pokazuje stanje idlanja u načinu za igranje i pokreće ili zaustavlja računalo | ✅ |
| 1.9.3 | Inventar kao glavna stranica: filtriraj, zaštiti i prodaj sve što nikad ne koristiš | ✅ |
| 1.9.4 | Spoticaljka: program sam primijeti kad Steam ne dodaje vrijeme igranja ili pokazuje druge sate | ✅ |
| 1.9.5 | Lovac na ljestvice na stranici statistike: ukupno vrijeme igranja, odbrojavanje uživo do sljedećeg cilja, vlastita titula | ✅ |
| 1.9.6 | Svako jutro izvještaj na telefon: sati, nove besplatne igre, postignuća i pogreške od jučer | ✅ |
| 1.9.7 | Jedan gumb zaustavlja sve, drugi uz to i potpuno zatvara program | ✅ |
| 1.9.8 | Godišnji pregled: osobni dosje tvojeg računala sa satima, smjenama i radnom preporukom, samo iz zabilježenih podataka | ✅ |
| 1.9.9 | Obavijest kad ručno pokreneš 33. igru; igra koja idla može osloboditi mjesto | ✅ |
| 2.0.0 | Steam prijava se na vrijeme sama obnavlja; ako ipak istekne, čekaju samo besplatni paketi | ✅ |
| 2.0.1 | Lovac na ljestvice i u klasičnom prozoru, svugdje isto ukupno vrijeme igranja, Steamovo ograničenje objašnjeno na tvojem jeziku | ✅ |
| 2.0.2 | Mnogo manje memorije: Steam katalog je u RAM-u samo jednom ili, po želji, samo njegov aktivni dio | ✅ |
| 2.0.3 | Prijava na Steam s telefona: jedan dodir otvara Steam aplikaciju, a besplatni paketi nastavljaju | ✅ |
| 2.0.4 | Brže pokretanje Python programa: najprije prozor, pregled i igre koje rade, ostalo jedno po jedno | ✅ |
| 2.0.5 | iPhone aplikacija: svaka kartica i svaka igra otvaraju stranicu, dizajn iOS-a 27, aktivnost uživo, widgeti, Siri; iste stranice na Androidu | ✅ |
| 2.0.6 | iPhone aplikacija sada se zove *Idle Remote*, demo bez računala, pripremljena za TestFlight i AltStore PAL | ✅ |
| 2.0.7 | Glatki novi prozor Python programa: dizajni, stranice i popisi reagiraju odmah, igre koje rade su zelene | ✅ |
| 2.0.8 | Popisi za idlanje s najviše 32 omiljene igre koje rade dok ih ne zaustaviš i način samo za plaćene igre | ✅ |
| 2.0.9 | Rasvjeta računala (RGB): tipkovnica, miš i ventilatori prikazuju trčeće svjetlo prozora | ✅ |
| 2.1.0 | Popis vremena igranja s karticama Sve, Otvoreno, Gotovo i Preskočeno, uvijek uživo | ✅ |
| 2.1.1 | Pretraga trgovine za jeftine pakete igara s cijenom po novoj igri, a označene igre idu zajedno u Steam košaricu | ✅ |
| 2.1.2 | Steam Ladder u Lovcu na ljestvice: tvoje mjesto u svijetu, regiji i zemlji te koga sljedećeg prestižeš | ✅ |
| 2.1.3 | Premještanje mapa: traka se cijelo vrijeme kreće; skočni prozori otvaraju se ondje gdje je program; cijeli popis promjena dostupan bez mreže | ✅ |
| 2.1.4 | Jedno spremište slika za sve prozore; popis igara, popis želja, inventar i cijene tu su odmah nakon pokretanja; svi međuspremnici u jednoj tablici | ✅ |
| 2.1.5 | Povezivanje stare mape podataka nakon novih Windowsa: prepoznaje se i spaja, ništa se ne prepisuje | ✅ |
| 2.1.6 | Telefonski daljinski upravljač u pokretu bez VPN-a: preko sandučića na tvojem vlastitom besplatnom Cloudflare računu; Tailscale ostaje kao mogućnost s uputama korak po korak | ✅ |
| 2.1.7 | Igre koje idlaju same oslobađaju mjesto kad pokreneš igru, pa ostaje na 32; nema više 33 igre nakon ažuriranja | ✅ |
| 2.1.8 | Postignuća se tijekom prolaza broje jednom; vrijeme igranja i statusni redak prate otvoreni prikaz; klasični prozor crta se bez zastoja | ✅ |
| 2.1.9 | Katalog paketa: svaki paket na Steamu u bazi međuspremnika, ažuran putem Steamova popisa promjena | ✅ |
| 2.2.0 | Prozor s popisom promjena: nedovršene verzije su označene, a svaku stariju verziju moguće je vratiti | ✅ |
| 2.2.1 | Tablica na kartici Postignuća: biblioteka, besplatni paketi i svaka igra na Steamu, svaka s onim što Steam profil broji | ✅ |
| 2.2.2 | Telefonski daljinski upravljač: popis adresa kaže kako se Cloudflare uklapa i je li postavljen | ✅ |
| 2.2.3 | Telefonski daljinski upravljač: jedna kartica za kod kuće i u pokretu, stalna adresa i koji se put koristi | ✅ |
| 2.2.4 | Telefonska aplikacija: otvara se izravno s glavnim računalom, pregled se može isključiti, prikazuje se put veze | ✅ |
| 2.2.5 | Novi README: značke, ikona aplikacije i slike | ✅ |
| 2.2.6 | Telefonska aplikacija: gumb za ping s milisekundama do računala i natrag, popis promjena dodirom na verziju aplikacije | ✅ |
| 2.2.7 | Zajednička mjesta: pauzira igra najdalja od cilja, gotovo završena više ne čeka nakon ponovnog pokretanja | ✅ |
| 2.2.8 | Jedan prozor za program na računalu, onaj Qt; klasični prozor i Flutter program za računalo dobivaju oproštajno izdanje | ✅ |
| 2.2.9 | Jedan program za računalo, 1. dio: Flutter program više se ne gradi | ✅ |
| 2.3.0 | Jedan program za računalo, 2. dio: uklonjen izvorni kod | ✅ |
| 2.3.1 | Jedan program za računalo, 3. dio: uklonjen ostatak | ✅ |
| 2.3.2 | Jedan program za računalo: Flutter program više nije uključen, telefonske aplikacije ostaju | ✅ |
| 2.3.3 | Povijest pinga: svako mjerenje čuva se na računalu, u oba smjera, i prikazuje u telefonskoj aplikaciji | ✅ |
| 2.3.4 | Nove slike u README-u: jedan program za računalo | ✅ |
| 2.3.5 | Ažuriranja na vidljivom mjestu: gumbi u naslovnoj traci, obavijest sustava Windows s odbrojavanjem i kartica dok prozora nema | ✅ |
| 2.3.6 | Greške iz svakodnevne upotrebe: zauzete datoteke, igre koje Steam odbija i prijava na tržište | ✅ |
| 2.3.7 | Obavijesti izravno iz telefonske aplikacije, bez ntfyja: na Androidu odmah, za iPhone pripremljeno | ✅ |
| 2.3.8 | Inventar sačuvan zauvijek: sadržaj, cijene, povijest cijena, a po želji i cijelo Steam tržište | ✅ |
| 2.3.9 | Prozor se više ne zamrzava kad otvoriš popis promjena | ✅ |
| 2.4.0 | Povijest svakog predmeta u inventaru: koliko ih je bilo, koliko su stajali i kada | ✅ |
| 2.4.1 | Ostaju samo dva naziva: aplikacija za računalo i telefonska aplikacija | ✅ |
| 2.4.2 | Prozor se više ne zamrzava dok se inventar učitava; Steam tržište kaže na što čeka | ✅ |
| 2.4.3 | Sve postavke međuspremnika cijele aplikacije posložene na jednom mjestu u postavkama | ✅ |
| 2.4.4 | Po želji povijest cijena svakog predmeta na Steam tržištu i zasebni razmaci ažuriranja za vlastite predmete i cijelo tržište | ✅ |
| 2.4.5 | Postignuća DLC-a koji nedostaje više ne blokiraju prolaz, a program pokazuje koji DLC drži ostatak i koliko stoji | ✅ |
| 2.4.6 | Besplatni paketi traže besplatne DLC-ove svake igre i dodaju ih odmah iza nje | ✅ |
| 2.4.7 | Besplatni paketi opet broje točno: nema više paketa „još nije učitano” koji su već na popisu | ✅ |
| 2.4.8 | Telefonska aplikacija: zapisnik kao mali terminal | ✅ |
| 2.4.9 | Lovac na ljestvice: usporedba samo plaćenih igara, sati uživo na iPhoneu | ✅ |
| 2.5.0 | Android aplikacija: iznova izgrađena iz temelja u izgledu Pixela | ✅ |
| 2.5.1 | Prekid interneta: igre nastavljaju raditi, poslije program uspoređuje sa Steamom, a ploča na telefonu pokazuje rezultat | ✅ |
| 2.5.2 | Android aplikacija sama se ažurira, odmah uz popis promjena; iPhone aplikacija javlja kad ima nova verzija | ✅ |
| 2.5.3 | Manje zamrzavanja: besplatni paketi, inventar i statistika više ne zaustavljaju prozor | ✅ |
| 2.5.4 | Tempo otključavanja prema pravim profilima: više profila, pregled po igri, vlastiti profil po igri, mirne noći | ✅ |
| 2.5.5 | Spremljene igre koje nisu sa Steama i sigurnije kopije onih u registru sustava Windows | ✅ |
| 2.5.6 | Brzo pokretanje: prozor se otvara čim je pregled spreman, ostale stranice slijede u mirnom trenutku | ✅ |
| 2.5.7 | Upravljanje telefonima: popis svih uparenih telefona, prava za svaki (samo gledanje, upravljanje, administrator), odjava pojedinih telefona | ✅ |
| 2.5.8 | Messenger između računala i telefona: pojedinačni i grupni razgovori, šifrirani s kraja na kraj | ✅ |
| 2.5.9 | Kompleti postignuća s trakama i vlastitim ciljem; ručno otključavanje preskače ono što nije dostupno | ✅ |
| 2.6.0 | Novosti na Discord, Telegram, Home Assistant ili vlastitu adresu, svaka s vlastitim izborom poruka i gumbom za test | ✅ |
| 2.6.1 | Popis praćenja za predmete na Steam tržištu s alarmom cijene na računalu i telefonu | ✅ |
| 2.6.2 | Nema više rijetkog rušenja pri otvaranju ili zatvaranju prozora | ✅ |
| 2.6.3 | iPhone aplikacija: messenger radi u demu i javlja kad je privjesak ključeva zatvoren | ✅ |
| 2.6.4 | Prikazuje i javlja besplatne igre na Epicu, GOG-u i Prime Gamingu, s krajnjim datumom i poveznicom na stranicu trgovine | ✅ |
| 2.6.5 | Razmjena viška kolekcionarskih kartica s prijateljima jedna za jednu | ✅ |
| 2.6.6 | Način samouništenja: cijela biblioteka odjednom | ✅ |
| 2.6.7 | Ispravljeno: pogrešni naslovi u postavkama | ✅ |
| 2.6.8 | Godišnji pregled sa stranicom Steam Replay: Steamove vlastite brojke uz brojke programa | ✅ |
| 2.6.9 | Ispravljeno: način samouništenja na Macu | ✅ |
| 2.7.0 | Ispravljeno: jedna stavka na programskoj traci i u izborniku Start sustava Windows | ✅ |
| 2.7.1 | Ispravljeno: Setup više ne odustaje zbog programa koji je već završio | ✅ |
| 2.7.2 | Uparivanje telefona s bilo kojeg mjesta, mobilnim podacima i s uključenim VPN-om | ✅ |
| 2.7.3 | iPhone pokazuje vlastiti naziv, a odabrani broj decimala vrijedi svugdje | ✅ |
| 2.7.4 | Zapisnik na telefonu je uživo i dug koliko želiš | ✅ |
| 2.7.5 | Android aplikacija: natrag na stariju verziju i novi naziv | ✅ |
| 2.7.6 | Ukupno vrijeme igranja s najviše 20 decimala, raščlanjeno do atosekundi | ✅ |
| 2.7.7 | Godišnji pregled sada je i na telefonu | ✅ |
| 2.7.8 | Proširenje preglednika koje na Steamovim stranicama pokazuje dokle je igra ovdje stigla | ✅ |
| 2.7.9 | Računalo ostaje budno dok idla i može otići na spavanje kad je sve gotovo | ✅ |
| 2.8.0 | Kocka iz tvoje vlastite biblioteke bira što danas igraš | ✅ |
| 2.8.1 | Kalendar izlazaka pokazuje kada izlaze igre s tvojeg popisa želja | ✅ |
| 2.8.2 | Telefonska aplikacija: Android 7.0 opet dolazi do GitHuba | ✅ |
| 2.8.3 | Telefonska aplikacija: zapisnik se više ne prekida pri učitavanju | ✅ |
| 2.8.4 | Lovac na ljestvice: jednostavna odbrojavanja, drugi cilj i ukupno u danima | ✅ |
| 2.8.5 | Označi prekide interneta kao viđene, potraži ih kasnije i vidi sve IP adrese | ✅ |
| 2.8.6 | Spoticaljka: koliko nedostaje, zašto i kako to popraviti | ✅ |
| 2.8.7 | Telefonska aplikacija: Android telefoni pokazuju svoj model | ✅ |
| 2.8.8 | Jedan telefon može dovesti drugi | ✅ |
| 2.8.9 | Telefonski daljinski upravljač: sve na jednoj preglednoj stranici, s jednim QR kodom | ✅ |
| 2.9.0 | Android aplikacija: demo bez računala, spremno za Google Play | ✅ |
| 2.9.1 | Pomoćnik za postavljanje: korak po korak kroz najvažnije postavke | ✅ |
| 2.9.2 | Lovac na ljestvice: svako sljedeće mjesto, i daleko ispod prvih 100 | ✅ |
| 2.9.3 | Telefonska aplikacija: duge vrijednosti više ne gnječe tekst | ✅ |
| 2.9.4 | Popis telefona: koliko je staro sigurnosno ažuriranje Androida? | ✅ |
| 2.9.5 | Messenger: iste postavke na svim uređajima | ✅ |
| 2.9.6 | Obavijesti: jedna poruka umjesto 29 i urednije postavke | ✅ |
| 2.9.7 | Iste postavke na svim uređajima, ne samo u messengeru | ✅ |
| 2.9.8 | Postavke programa na telefonu | ✅ |
| 2.9.9 | Telefonska aplikacija: demo se više ne miješa s tvojim pravim računalom | ✅ |
| 3.0.0 | Steam Ladder ponovno pitan jednim dodirom, na telefonu i na računalu | ✅ |
| 3.0.1 | Lovac na ljestvice: mjesta i sati na jednom popisu, a kartice s brojkama na vrhu | ✅ |
| 3.0.2 | Način samouništenja: instalirane igre stvarno, a nijedan telefon to ne smije pokrenuti | ✅ |
| 3.0.3 | Besplatne i plaćene igre idlaju jedne za drugima, a ti biraš prvi popis | ✅ |
| 3.0.4 | Sve preostale kolekcionarske kartice u jednom naletu, s porukom kad kartica stigne | ✅ |
| 3.0.5 | Popisi jednake veličine u svakom načinu i samo cijeli redci | ✅ |
| 3.0.6 | Jedan broj za svaku promjenu i stranica za pomoć i kontakt | ✅ |
| 3.0.7 | Mala zabava kad tvoje ukupno vrijeme igranja dosegne cilj, na računalu i na telefonu | ✅ |
| 3.0.8 | Kalkulator sustizanja za ljestvicu vremena igranja pojedine igre | ✅ |
| 3.0.9 | Koliko idlanje stoji struje | ✅ |
| 3.1.0 | Android: widget za početni zaslon | ✅ |
| 3.1.1 | Reci računalu što da radi: glasovne naredbe u telefonskoj aplikaciji | ✅ |
| 3.1.2 | Usporedi svoje vrijeme igranja sa Steam prijateljima | ✅ |
| 3.1.3 | iPhone: widget sustiže Android | ✅ |
| 3.1.4 | Android i iPhone aplikacije na istoj razini | ✅ |
| 3.1.5 | Postavke telefona u novom redoslijedu, od početka svugdje jednakom | ✅ |
| 3.1.6 | Gumb Spremi umjesto trenutačne promjene svega | ✅ |
| 3.1.7 | Vrijeme igranja slaže se od blokova, na vlastitoj stranici | ✅ |
| 3.1.8 | Provjereni sigurnosni nalazi i zatvorene rupe | ✅ |
| 3.1.9 | Ispravci za planove vremena igranja i telefonske aplikacije | ✅ |
| 3.2.0 | Izgubljenih 100 %: gotove igre koje su dobile nova postignuća | ✅ |
| 3.2.1 | Usporedi vrijeme igranja s prijateljima i na telefonu | ✅ |
| 3.2.2 | Sakrij pojedine igre na svakom popisu | ✅ |
| 3.2.3 | Proširenje preglednika: cijena i najniža cijena na stranicama trgovine | ✅ |
| 3.2.4 | Novosti i bilješke o zakrpama tvojih vlastitih igara | ✅ |
| 3.2.5 | Prodaj cijeli inventar vlastitim tempom | ✅ |
| 3.2.6 | Usporedi svoja postignuća sa Steam prijateljima | ✅ |
| 3.2.7 | Kupi kolekcionarske kartice koje nedostaju kao jedan paket | ✅ |
| 3.2.8 | Ispravci za prodaju, prijatelje, novosti i skrivene igre | ✅ |
| 3.2.9 | Nevidljivo prijateljima | ✅ |
| 3.3.0 | Plaćene cijene | ✅ |
| 3.3.1 | Čuvar kartica | ✅ |
| 3.3.2 | Ispravci za čuvara kartica, zaustavljanje i promjenu računa | ✅ |
| 3.3.3 | Željene cijene za tvoj popis želja | ✅ |
| 3.3.4 | Spremljene igre kopiraju se same | ✅ |
| 3.3.5 | Tvoja Steam razina i najjeftiniji put naviše | ✅ |
| 3.3.6 | Sigurnije kopije spremljenih igara, ispravci za željene cijene i Steam razinu | ✅ |
| 3.3.7 | Steam provjera primijeti kad Steam nešto promijeni | ✅ |
| 3.3.8 | Snimke zaslona same se kopiraju u tvoju vlastitu mapu | ✅ |
| 3.3.9 | Sigurnije kopije snimki zaslona i nježnija Steam provjera | ✅ |
| 3.4.0 | Koje igre mogu otići kad je disk pun | ✅ |
| 3.4.1 | Dnevnik onoga što je stvarno igrano | ✅ |
| 3.4.2 | „Oslobodi prostor” i „Dnevnik igranja” kažu isto, a ništa ne odlazi bez pitanja | ✅ |
| 3.4.3 | Ormar s trofejima s tvojim najrjeđim postignućima | ✅ |
| 3.4.4 | Odradi svoju gomilu srama | ✅ |
| 3.4.5 | „Ormar s trofejima” puni se bez načina za postignuća, a „Gomila srama” zna tvoj stvarni tempo | ✅ |
| 3.4.6 | Steamova preuzimanja na prvi pogled | ✅ |
| 3.4.7 | Pogledaj koje se od tvojih igara više ne mogu kupiti | ✅ |
| 3.4.8 | Idlanje se uvijek vraća nakon preuzimanja, a „Zaustavi sve” dopire do svakog upita Steamu | ✅ |
| 3.4.9 | Pogledaj koji DLC-ovi tvojim igrama nedostaju i koliko stoje | ✅ |
| 3.5.0 | Pogledaj, promijeni i vrati opcije pokretanja svih svojih igara | ✅ |
| 3.5.1 | Opcije pokretanja ostaju cijele, lozinke ostaju skrivene i nijedan DLC nije izostavljen | ✅ |
| 3.5.2 | Koliko ljudi upravo sada igra tvoje igre | ✅ |
| 3.5.3 | Pogledaj spremljene igre u svojem Steam Cloudu i kopiraj ih na računalo | ✅ |
| 3.5.4 | Steam Cloud se stvarno kopira, a brojevi igrača znaju što je uobičajeno | ✅ |
| 3.5.5 | Vlastite bilješke, ocjene i stanja za svaku igru | ✅ |
| 3.5.6 | Tvoje igre iz drugih trgovina, uspoređene sa Steamom | ✅ |
| 3.5.7 | Bilješke se nikad ne prepisuju, a nijedan pokretač ne gubi svoje igre | ✅ |
| 3.5.8 | Programi koji počinju i završavaju s tvojim igrama | ✅ |
| 3.5.9 | Pazi na svoje modove iz Radionice i sačuvaj ih | ✅ |
| 3.6.0 | Svaki je jezik vlastita datoteka | ✅ |
| 3.6.1 | Odaberi font: 60 uključenih, više od 1800 dodatnih na zahtjev | ✅ |
| 3.6.2 | Jezici ostaju, modovi s isključenog diska nisu izgubljeni, programi se pouzdano pokreću | ✅ |
| 3.6.3 | Pet novih jezika: indonezijski, vijetnamski, tajlandski, bengalski i urdu | ✅ |
| 3.6.4 | Proširenje preglednika: tržišne vrijednosti na Steamovim stranicama | ✅ |
| 3.6.5 | Jezici i fontovi žive samo u svojim mapama | ✅ |
| 3.6.6 | Kocka za fontove: drugi font svakih nekoliko minuta, sati, dana, tjedana ili mjeseci | ✅ |
| 3.6.7 | Večer igranja s tvojim Steam prijateljima | ✅ |
| 3.6.8 | Tiha ažuriranja zadržavaju prečac na radnoj površini, neuspjeli Setup to i kaže | ✅ |
| 3.6.9 | Tri dijalekta: bavarski, donjonjemački i švicarski njemački | ✅ |
| 3.7.0 | Večer igranja poznaje nove prijatelje, preglednik mirno pita, sustavi na dijalektu dobivaju njemački | ✅ |
| 3.7.1 | Cijela telefonska aplikacija u stvarnom vremenu | ✅ |
| 3.7.2 | Oba vremena na telefonu: za igre koje imaš sada i sa svim besplatnim paketima | ✅ |
| 3.7.3 | Steam prijava telefonom opet radi, s upozorenjem prije isteka | ✅ |
| 3.7.4 | Nova naslovna stranica na GitHubu, čitljiva na prvi pogled | ✅ |
| 3.7.5 | Steam razina i kolekcionarske kartice opet pronalaze tvoje značke | ✅ |
| 3.7.6 | Svaki popis ispunjava prozor, bez obzira na veličinu | ✅ |
| 3.7.7 | Prikaz preko cijelog zaslona ima vidljiv izlaz, a drugo pokretanje ne otvara drugi program | ✅ |
| 3.7.8 | Novi natpis: beskrajni čvor od čelične žice | ✅ |
| 3.7.9 | Značke na naslovnoj stranici opet su u redu | ✅ |
| 3.8.0 | Natpis se sada pomiče | ✅ |
| 3.8.1 | Dijalekti sele s početne stranice u wiki | ✅ |
| 3.8.2 | Novi jezik: španjolski (Latinska Amerika) | ✅ |
| 3.8.3 | Jedan odbijeni paket više ne zadržava sve ostale besplatne pakete | ✅ |
| 3.8.4 | Ti određuješ koliko se nasumičnih paketa provjerava nakon odbijanja | ✅ |
| 3.8.5 | Vratilo se dvanaest sitnica iz starog prozora | ✅ |
| 3.8.6 | Novi jezik: portugalski (Portugal) | ✅ |
| 3.8.7 | Novi jezik: malajski | ✅ |
| 3.8.8 | Novi jezik: češki | ✅ |
| 3.8.9 | Novi jezik: mađarski | ✅ |
| 3.9.0 | Novi jezik: rumunjski | ✅ |
| 3.9.1 | Novi jezik: švedski | ✅ |
| 3.9.2 | Novi jezik: grčki | ✅ |
| 3.9.3 | Novi jezik: bugarski | ✅ |
| 3.9.4 | Prozor ostaje nadohvat ruke kad se monitori isključuju i uključuju | ✅ |
| 3.9.5 | Novi jezik: danski | ✅ |
| 3.9.6 | Novi jezik: finski | ✅ |
| 3.9.7 | Novi jezik: norveški bokmål | ✅ |
| 3.9.8 | Kupi kartice koje nedostaju: računalo učitava cijene svakog skupa | ✅ |
| 3.9.9 | Samo jedna aktivnost uživo po računalu na iPhoneu | ✅ |
| 4.0.0 | Živi čvor na pregledu i nova ikona aplikacije | ✅ |
| 4.0.1 | Kupi kartice koje nedostaju: dovrši započete skupove i vidi što to donosi tvojoj Steam razini | ✅ |
| 4.0.2 | Telefonska aplikacija javlja ti nove verzije | ✅ |
| 4.0.3 | Okretanje telefona više ništa ne gubi | ✅ |
| 4.0.4 | 404: nove funkcije nisu pronađene | ✅ |
| 4.0.5 | Program se više ne zamrzava | ✅ |
| 4.0.6 | Demoverzije ostaju vani i imaju vlastitu kućicu | ✅ |
| 4.0.7 | Steam Ladder: prekidač za Patreon podupiratelje i cijela ljestvica | ✅ |
| 4.0.8 | Novi jezik: hrvatski | ✅ |
| 4.0.9 | Novi jezik: slovački | ✅ |
| 4.1.0 | Novi jezik: litavski | ✅ |
| 4.1.1 | Novi jezik: slovenski | ✅ |
| 4.1.2 | Novi jezik: latvijski | ✅ |
| 4.1.3 | Novi jezik: estonski | ✅ |
| 4.1.4 | Novi jezik: irski | ✅ |
