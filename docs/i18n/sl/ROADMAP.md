# Načrt razvoja

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · **Slovenščina** · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Nazaj na prvo stran](README.md)

Vsaka različica in kaj je prinesla. Podrobnosti so v [seznamu sprememb](CHANGELOG.md).

| Različica | Vsebina | Stanje |
|---|---|---|
| 0.0.1 | Prvi commit: repozitorij s svojim README | ✅ |
| 0.0.2 | Ogrodje projekta, licenca, dokumentacija, prevodi | ✅ |
| 0.0.3 | Popravek: potek izdaje za repozitorij SHA-256 | ✅ |
| 0.0.4 | Delavec v ozadju (`steam_api64.dll` prek `ctypes`, več različic SDK, neobvezni dosežki) | ✅ |
| 0.0.5 | Vmesnik Tkinter, nalaganje knjižnice, filtri, čakalna vrsta, datoteka napredka, `start.bat` | ✅ |
| 0.0.6 | Sodoben temen vmesnik s pregledom v živo: tekoče igre, preostali čas, vrstice napredka | ✅ |
| 0.0.7 | Ciljni čas igranja: vsaka igra teče samo malo čez cilj, najkrajše najprej | ✅ |
| 0.0.8 | Način »Samo dosežki«: odklepanje dosežkov brez idlanja časa igranja | ✅ |
| 0.0.9 | Vsa knjižnica: brezplačne licence, nameščene aplikacije/orodja, lastni AppID-ji, filtri, napredek po vsej knjižnici | ✅ |
| 0.1.0 | Popolna lokalna knjižnica Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), samodejno `steam_api64.dll`, prenosna različica in namestitveni `.exe` | ✅ |
| 0.1.1 | Popravek: hitri preizkus izdaje za Windows v GitHub Actions | ✅ |
| 0.1.2 | Popravek: dosežki z DLL-ji Steam SDK 1.35–1.49 (prek ISteamClient) | ✅ |
| 0.1.3 | Tempo dosežkov (največ na igro + zamik v sekundah) in izbirna skupna podatkovna mapa (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Popoln pregled dosežkov (`unlocked / total`, vrstice napredka, odprte in končane igre, posodobitve v živo) | ✅ |
| 0.1.5 | Gumb za zagon, ki pozna trenutni način, predogled tempa dosežkov | ✅ |
| 0.1.6 | Ločeno število hkratnih iger za dosežke (`Games at once`, privzeto 1), neodvisno od idlanja časa igranja | ✅ |
| 0.1.7 | Neobvezni ključ API (takojšen lokalni način odjemalca Steam + primerjava prednosti in slabosti, hibridni način API ostane dejaven) | ✅ |
| 0.1.8 | Samodejno čiščenje Steamovih ostankov (prazen predpomnilnik senčilnikov in osiroteli register odstranjenih iger), nasvet v vmesniku in ponovni zagon Steama z enim klikom | ✅ |
| 0.1.9 | **🎁 Brezplačni paketi in samodejno zaporedje:** podrobno iskanje brezplačnih paketov in filtri (VSE / brez demo različic / dosežki / uvoz SteamDB) → prevzem (50/h, zanka v ozadju) → znova naloži → dosežki → čas igranja | ✅ |
| 0.2.0 | **🎁 Pregled brezplačnih paketov v živo in razvrstitev po največ dosežkih:** barvno označena tabela v živo s 6 stolpci, razvrstitev `🏆 Most Achievements first`, popravek seje CookieJar, `✔ Test session` in zanesljivo zaznavanje premora pri 50/h | ✅ |
| 0.2.1 | **🎁 Brezplačni paketi pod pregledom, pospravljene nastavitve in samodejno preverjanje premora:** strnjen prikaz brezplačnih paketov v pregledu (`⏱` / `🏆` / `🎁`), nastavitve seje in zaporedja premaknjene v Nastavitve, nastavljiv samodejni preizkus premora po 60 s in ponovni začetek od spredaj brez izgub | ✅ |
| 0.2.2 | **Skupna zaloga 32 mest, neodvisen zagon/ustavitev, `0 = off` / neskončni način in tok VSEH brezplačnih paketov v živo + predpomnilnik:** neodvisni teki za čas igranja / dosežke / brezplačne pakete z opozorilom `32/32`, odstranjeno staro potrditveno polje za dosežke v Dodatkih, tok v živo in predpomnilnik na disku `free_cache.json` za VSE brezplačne pakete brez meje skupine `x/50` | ✅ |
| 0.2.3 | **Učeča se ocena preostalega časa v vseh 3 načinih (`eta_stats.json`):** trajanje ter datum/ura konca pri času igranja, dosežkih in brezplačnih paketih (z učenjem večdnevnega ritma, zaščitenim pred izbruhi, ki je sčasoma vse natančnejše) + ocena iskanja v živo | ✅ |
| 0.2.4 | **Virtualizirane tabele za celoten katalog (`VirtualTable`, 60 FPS pri več kot 66.000 vrsticah):** odstranjena omejitev prikaza na 450 vrstic, zato je mogoče drseti po vsakem naloženem brezplačnem paketu, s stolpcem mesta `#` in kazalnikom obsega v živo (`Rows 1–18 of 66,122`), ter virtualizirane tabele za čas igranja/dosežke in shranjeno iskanje v `packageinfo.vdf` | ✅ |
| 0.2.5 | **Samodejno osveževanje (ob zagonu in v živo) + pripravljenost / način čuvaja:** knjižnico vedno osveži ob zagonu, med tekom v rednih presledkih (nastavljivo, privzeto 3 min) in samodejno, ko brezplačni paketi prevzamejo nove igre – končani teki za čas igranja/dosežke ostanejo v **⏸ Pripravljenost** in čakajo na nove igre do ročne ustavitve | ✅ |
| 0.2.6 | **Vzdržljiv 100 % pregledovalnik brezplačnih paketov:** potrpežljivo samodejno nadaljevanje po `HTTP 429` z odštevanjem v živo in prilagodljivim tempom, samodejni ponovni poskusi pri `5xx` / prekoračitvah časa / `IncompleteRead` in praznih straneh sredi kataloga, zato pregledi 10.000–66.000+ vnosov tečejo vse do 100 %, ne da bi se prej ustavili | ✅ |
| 0.2.7 | **Poudarjanje vrstic + povezave Steam z dvojnim klikom, popravek UTF-8 delavca in predvidljiv 100 % pregled:** klik poudari vrstico čez vse stolpce, dvojni klik (`Enter`) odpre njeno stran v trgovini Steam; popravljeno sesutje delavca zaradi `cp1252` pri imenih dosežkov v Unicode; predvidljiv pregled kataloga `Released_DESC` (brez približno 30 % podvojitev po ustreznosti) + nočno opozorilo o poteku seje, ki ne ustavlja | ✅ |
| 0.2.8 | **Vgrajena prijava v Steam z mini brskalnikom in samodejno podaljševanje seje na 24 h (`steam_login.py`):** okno brez okvirja `🌐 Steam Login` z enim klikom (Edge/Chrome/Brave) samodejno zajame in preveri `sessionid` + `steamLoginSecure` brez razvijalskih orodij F12, ob vklopljeni možnosti »Zapomni si me« pa piškotek tiho podaljšuje v ozadju vsakih 24 h | ✅ |
| 0.2.9 | **Popravek ponovnega zagona Edga v mini brskalniku v Windows 11:** odpravi prezgodnji preklic zaradi ponovnega zaganjalnika združljivostne plasti Edga (`--edge-skip-compat-layer-relaunch`), prek CDP spremlja, ali je brskalnik živ, se čisto zapre prek `Browser.close` brez osirotelih procesov in preusmeri na domačo stran trgovine Steam namesto na `/account/licenses/` | ✅ |
| 0.3.0 | **Nastavljivo neprekinjeno beleženje za iskanje napak (`debug_log.py`):** 3 izbirne ravni dnevniške datoteke (**Izklopljeno** / **Samo pomembno** / **Vse** s polno sledjo, vključno z `worker --debug`, HTTP/CDP/zalogo/prestrezanjem sesutij), ki dopisujejo v en neprekinjen `steam_idle.log` s prazno vrstico ob ponovnem zagonu, samodejno zakrivanje skrivnosti in hitra orodna vrstica v zavihku **📜 Dnevnik** | ✅ |
| 0.3.1 | **Samodejno preskakovanje po 3× z varovalko za premor in klikljivo okno s podrobnostmi:** posamezne brezplačne pakete, ki jih ni mogoče prevzeti ali so regijsko zaklenjeni, preskoči po 3 potrjenih zavrnitvah zunaj premora (preizkusi premora krožijo, da se nič ne zatakne), točne razloge shrani v `claimed_free.json` in naredi **`X skipped ↗`** pod **Dodano** klikljivo, s filtrom kategorij, iskanjem, povezavo do trgovine Steam in **↻ Poskusi znova** | ✅ |
| 0.3.2 | **Vedno vidni, večji drsniki z močnim kontrastom:** zagotovi najmanj 10 % višine ročice (`virtual_table.py`), da se pri seznamih s 25.000–100.000+ vrsticami nikoli ne skrči na 1 px, vse drsnike nadgradi v stalni jeklenomodri slog Steam, širok približno 19 px, z oprijemnimi črtami, jih postavi najprej, da niso nikoli odrezani, in zamenja samodejno skrivajoči se sistemski drsnik v zavihku Dnevnik | ✅ |
| 0.3.3 | **Meni z desnim klikom za ročno preskakovanje brezplačnih paketov:** z desnim klikom na vrstico paketa ga preskočite (ali to razveljavite), odprete njegovo stran v Steamu ali kopirate njegov AppID/SubID — velja takoj, tudi med dejavnim premorom, in se pokaže pod **👤 Ročno preskočeno** v klikljivem oknu **`X skipped ↗`** | ✅ |
| 0.3.4 | **Naključni preizkus po celotnem katalogu proti skupinam 3 ali več blokiranih:** preden po 3 zaporednih `HTTP 500` razglasi premor, preizkusi do 2 sveža naključna paketa iz celotnega kataloga — zanesljivo razreši zastoje tudi pri 10 ali več zaporednih regijsko zaklenjenih igrah na vrhu (naključni so tudi preizkusi premora) | ✅ |
| 0.3.5 | **Pospravljanje po neuspelih naključnih preizkusih in jasnejše barve tabele:** neuspeli naključni preizkusi se takoj vrnejo na `"waiting"` na svojem prvotnem mestu (brez obtičalih zelenih vrstic), vmesnik pa se posodablja brez tekmovanja; topla jantarna za potekajoče zahteve, zelena izključno za dodane pakete | ✅ |
| 0.3.6 | **Nastavljiv vrstni red odklepanja dosežkov in pregleda (7 načinov + premešanje v živo):** spustni meni z vrstnim redom v **🏆 Dosežki** in v nastavitvah (`Progress`, `Most achievements first`, `Fewest first`, `Most open first`, `Name A→Z`, `Name Z→A`, `Random + Reshuffle`) z razvrščanjem čakalne vrste v živo | ✅ |
| 0.3.7 | **Usklajenost tabele dosežkov in čakalne vrste 1:1 in vrnitev v vrsto z desnim klikom:** že preverjeni naslovi s strežniško zaščitenimi dosežki so urejeno pod `✔ checked (protected)` za resnično odprtimi igrami (brez skakanja ob zagonu/ustavitvi), z desnim klikom pa **↻ Znova preveri dosežke** | ✅ |
| 0.3.8 | **Stabilna izdaja za več platform (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 in ARM64):** polni Steamworks za macOS/Linux (`libsteam_api.dylib` Universal2/ARM64 in `libsteam_api.so` ELF64), mape Steam (vključno s Flatpak/Snap), izpiljen vmesnik za macOS/Linux, pakiranje `.dmg` / `.tar.gz` / `.deb` in potek CI/izdaje za 4 sisteme | ✅ |
| 0.3.9 | **Temna naslovna vrstica neaktivnih oken v Windows, čisti spustni meniji in zagon/prevzem posameznega vnosa z desnim klikom:** izvirna temna naslovna vrstica DWM v Windows 10/11, ki ostane temna tudi brez fokusa, brez obtičalega modrega poudarka besedila v spustnih poljih ter zagon in prevzem posamezne igre/paketa z desnim klikom v vseh 3 načinih (**⏱ Čas igranja**, **🏆 Dosežki**, **🎁 Brezplačni paketi**) | ✅ |
| 0.4.0 | Brezplačni paketi nove igre v živo potisnejo v čas igranja in dosežke | ✅ |
| 0.4.1 | Popravek: zapiranje povečanega okna ne klikne več skozi na okno za njim | ✅ |
| 0.4.2 | Nova izdaja: domorodni program za računalnik v Flutter/Dart | ✅ |
| 0.4.3 | Izdaja Flutter: vse funkcije programa Python ter regresijski testi | ✅ |
| 0.4.4 | Izdaja Flutter: vse nastavitve, predpomnilnik slik, popoln dnevnik za iskanje napak in namestitev za Windows | ✅ |
| 0.4.5 | Brezplačni paketi: statistika v živo, nastavitve iskanja na kraju samem, 8 vrstnih redov | ✅ |
| 0.4.6 | Popravljen seznam brezplačnih paketov: dosežki, razvrščanje, razlogi za premor, imena, AppID in izbira | ✅ |
| 0.4.7 | Flutter: nastavitve, ki so se samo shranjevale, zdaj res delujejo, varnostna vprašanja, »Pokaži seznam« in »Preizkusi sejo« | ✅ |
| 0.4.8 | Flutter: meniji z desnim klikom, celoten seznam preskočenih, razlage, lastna podatkovna mapa, vrstni red iskanja po trgovini | ✅ |
| 0.4.9 | Program Flutter v angleščini in nemščini s preklopom jezika | ✅ |
| 0.5.0 | Program Python: vrstni red seznama brezplačnih paketov, zavihki stanja in klikljive ploščice | ✅ |
| 0.5.1 | Igre, ki jih Steam zavrne, se med tekom za dosežke preskočijo | ✅ |
| 0.5.2 | Ločeni namestitvi za Python in Flutter, pravilne oznake različic | ✅ |
| 0.5.3 | Python/Tkinter in Flutter/Dart postaneta dva ločena programa | ✅ |
| 0.5.4 | Spet se najde vsa knjižnica (Steamov novi razdeljeni predpomnilnik appinfo) | ✅ |
| 0.5.5 | Vrstni red časa igranja (najprej najmanj preostalega časa) in zanesljiva ustavitev pri cilju | ✅ |
| 0.5.6 | En seznam v vrstnem redu zagona, zavihki dosežkov, prenosni Flutter kot en sam EXE | ✅ |
| 0.5.7 | 📱 Upravljanje s telefonom za oba programa | ✅ |
| 0.5.8 | Skupna namestitev za oba programa; vsaka namestitev je hkrati tudi posodobitev | ✅ |
| 0.5.9 | Iskalno polje v vsakem stolpcu tabele | ✅ |
| 0.6.0 | Resnična Steamova omejitev brezplačnih licenc, popravek HTTP 403, vseh 84 kod rezultatov | ✅ |
| 0.6.1 | Prenosne različice za Linux (AppImage) in macOS (ZIP) | ✅ |
| 0.6.2 | Igre v lasti iz računa Steam, preverjanje pred prevzemom, filtra za prezrte igre in seznam želja | ✅ |
| 0.6.3 | Zaščiteni dosežki se preskočijo, zaščita vračila | ✅ |
| 0.6.4 | Prijavni piškotki Steam so shranjeni v upravitelju poverilnic Windows | ✅ |
| 0.6.5 | 📱 Aplikacija za telefon za Android in iPhone | ✅ |
| 0.6.6 | Brezplačni paketi: samo darila, demo različice so res izklopljene | ✅ |
| 0.6.7 | Pogled dosežkov za vsako igro: odklepanje ali zaklepanje posameznih dosežkov | ✅ |
| 0.6.8 | Naravno odklepanje dosežkov: najpogostejši najprej, naključni premori | ✅ |
| 0.6.9 | Način čuvaja: časovno omejena darila prevzame samodejno | ✅ |
| 0.7.0 | Čiščenje brezplačnih licenc | ✅ |
| 0.7.1 | Zbiranje zbirateljskih kart | ✅ |
| 0.7.2 | Idlanje se začasno ustavi, medtem ko igrate sami | ✅ |
| 0.7.3 | Uporablja Steamov lastni steamclient64.dll | ✅ |
| 0.7.4 | Unovčenje več ključev Steam naenkrat | ✅ |
| 0.7.5 | Seznam želja in alarm za ponudbe | ✅ |
| 0.7.6 | Prostor na disku in namestitve | ✅ |
| 0.7.7 | Šifrirano upravljanje s telefonom (TLS s pripenjanjem potrdila) | ✅ |
| 0.7.8 | Upravitelj shranjenih iger | ✅ |
| 0.7.9 | Tekoče igre trenutnega teka ne pokažejo več dvakrat | ✅ |
| 0.8.0 | Neobvezno pospravljanje knjižnice, pametnejše čiščenje brezplačnih licenc | ✅ |
| 0.8.1 | Pametnejša večstopenjska ocena preostalega časa, ki se uči vašega ritma | ✅ |
| 0.8.2 | Potrdila iz preverjenih knjižnic (brez lastne kriptografije) | ✅ |
| 0.8.3 | Cilj idlanja »cena na uro« | ✅ |
| 0.8.4 | Preverjene posodobitve, varnejše upravljanje s telefonom, pregledani izsledki preverjanja kode | ✅ |
| 0.8.5 | Nadzorna plošča statistike z vrednostjo računa | ✅ |
| 0.8.6 | Standardi skupnosti, predloge in wiki v 17 jezikih | ✅ |
| 0.8.7 | Popoln wiki: 12 strani v 17 jezikih | ✅ |
| 0.8.8 | Wiki je za zdaj umaknjen | ✅ |
| 0.8.9 | Brezplačni paketi po izpadu interneta nadaljujejo | ✅ |
| 0.9.0 | Popoln wiki: 12 strani v 17 jezikih | ✅ |
| 0.9.1 | Samodejni zagon z računalnikom, nadaljevanje po ponovnem zagonu, alarm na telefonu ob izgubi povezave | ✅ |
| 0.9.2 | DLC-ji in modifikacije brez osnovne igre so prepoznani | ✅ |
| 0.9.3 | Najprej brezplačne osnovne igre, plačljive se preskočijo, popravljeno »Znova poskusi preskočene« | ✅ |
| 0.9.4 | Ponovni poskus zaščitenih dosežkov, okno za ponovno nalaganje brezplačnih paketov | ✅ |
| 0.9.5 | Predpomnilnik brezplačnih paketov se shrani berljivo (en vnos na vrstico) | ✅ |
| 0.9.6 | Ponovni poskus zaščitenih dosežkov iz menija v lastnem zavihku | ✅ |
| 0.9.7 | Pošteni števci med iskanjem, pogovorna okna se odprejo nad oknom programa | ✅ |
| 0.9.8 | Jasen razlog za vsako stran v trgovini brez brezplačne licence | ✅ |
| 0.9.9 | Namestitev najprej zapre tekoči program, ohrani bližnjico na namizju, videz Design Alpha | ✅ |
| 1.0.0 | Prepoznan zgodnji dostop, o omejitvi aktivacij odloča Steam | ✅ |
| 1.0.1 | Namestitev Design Alpha pokaže seznam kopiranih datotek v živo | ✅ |
| 1.0.2 | Shranjevanje, varno pred sesutjem, v obeh programih, preverjanje pred izdajo | ✅ |
| 1.0.3 | Paketi se prevzemajo v vrstnem redu, ki ga kaže seznam | ✅ |
| 1.0.4 | Vsaka izdaja zgradi natanko tisti commit, ki jo je sprožil | ✅ |
| 1.0.5 | Ob Steamovi omejitvi ni več napačnega »seja je potekla« | ✅ |
| 1.0.6 | Stran z nastavitvami v do treh stolpcih na širokih zaslonih | ✅ |
| 1.0.7 | Skupni preostali čas za vse tri načine | ✅ |
| 1.0.8 | Združeni cilj, spreminjanje cilja v živo med tekom | ✅ |
| 1.0.9 | Število dosežkov kot v profilu Steam (preklopljivo) | ✅ |
| 1.1.0 | 🤖 Pomočniki UI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … lahko program berejo in (neobvezno) upravljajo | ✅ |
| 1.1.1 | »Poveži Claude Desktop« najde novo podatkovno mapo programa Claude | ✅ |
| 1.1.2 | Teče naprej ob uri (ikona v vrstici s pregledom), zapomni si okno | ✅ |
| 1.1.3 | Preverjanje profila Steam je razloženo v nastavitvah in se lahko začne znova; popravljena številka profila | ✅ |
| 1.1.4 | Spet popoln načrt razvoja, vsaka izdaja postane deployment na GitHubu | ✅ |
| 1.1.5 | Windows .exe z lastnim zagonskim nalagalnikom in podrobnostmi datoteke (založnik Rheinwolf), manj lažnih alarmov Defenderja | ✅ |
| 1.1.6 | Vsaka izdaja dobi tudi svoj paket; stare izdaje so zabeležene kot deploymenti | ✅ |
| 1.1.7 | Vsaka datoteka JSON je berljiva in razvrščena A–Ž / 0–∞, novi vnosi se uvrstijo na svoje mesto | ✅ |
| 1.1.8 | Domorodni prenosi za Windows ARM64 za oba programa (delavec Steam ostane x64) | ✅ |
| 1.1.9 | Predpomnilnik celotnega kataloga Steam (posodobitev / ponovna gradnja) in lastna mapa predpomnilnika | ✅ |
| 1.2.0 | Katalog popiše vse aplikacije (demo različice, DLC-je, modifikacije …) s podrobnostmi iz trgovine in oknom statistike | ✅ |
| 1.2.1 | En skupni seznam sprememb: skupne spremembe so zapisane enkrat | ✅ |
| 1.2.2 | Seznanitev telefona šifrirana z Windows, enkratne kode, računalnik se spet najde, lastno geslo TOTP, začetni zaslon aplikacije | ✅ |
| 1.2.3 | Popravek Flutter: šifriranje starih nastavitev ne blokira več config.json | ✅ |
| 1.2.4 | Ena animirana namestitev Windows za oba programa (x64/ARM64), posamezne datoteke v enem ZIP | ✅ |
| 1.2.5 | Posodobitev v nekaj sekundah brez namestitve: prenos v ozadju, en klik, tekoče igre tečejo naprej | ✅ |
| 1.2.6 | Program Flutter za Linux in macOS, po ena namestitev za Linux (.run) in macOS (.dmg) | ✅ |
| 1.2.7 | Prijava v Steam preživi posodobitve, zapiranje prijavnega okna ne zatakne več gumba | ✅ |
| 1.2.8 | Preverjanje profila Steam spet zajame ves katalog (najprej števila, 429 upočasni) | ✅ |
| 1.2.9 | Steamov lastni steamclient64.dll je povsod privzet (DLL igre = možnost za iskanje napak) | ✅ |
| 1.3.0 | Vsak deployment navede svojo različico, brez vrzeli | ✅ |
| 1.3.1 | Vsi predpomnilniki v eni datoteki SQLite (steam_cache.db), upravljanje predpomnilnika v nastavitvah | ✅ |
| 1.3.2 | Popolna izdaja 1.3.1 za Windows (testi Flutter tudi v Windows) | ✅ |
| 1.3.3 | V obeh programih vedno najnovejši SQLite, različica je prikazana pri upravljanju predpomnilnika | ✅ |
| 1.3.4 | Upravljanje predpomnilnika v živo in pravilno, predpomnilnik brezplačnih paketov z vsemi vrstami | ✅ |
| 1.3.5 | Predogledna namestitev Windows za vsak pull request (preizkus pred izdajo) | ✅ |
| 1.3.6 | Šifriranje AES-256 vseh skrivnosti v vsakem sistemu + paket za prenos (Argon2id) | ✅ |
| 1.3.7 | Urejevalnik statistike in dosežkov (urejanje vrednosti kot SAM/SGI, varnostne kopije, 20 možnosti) | ✅ |
| 1.3.8 | Urniki idlanja: kdaj sme teči posamezna funkcija (pravila, po funkcijah, obdobje) | ✅ |
| 1.3.9 | Mesta shranjevanja zunaj Steam Clouda iz podatkovne zbirke Ludusavi | ✅ |
| 1.4.0 | Vmesnik Python v 17 jezikih, sledi jeziku sistema | ✅ |
| 1.4.1 | Urejevalnik shranjenih iger (JSON/INI/XML/plist/SQLite/register/hex, varnostna kopija pred vsako spremembo, 22 možnosti) | ✅ |
| 1.4.2 | Domorodna aplikacija za iPhone z Liquid Glass (iOS 26), nove ikone aplikacije, 26 možnosti videza | ✅ |
| 1.4.3 | Vmesnik Flutter v 17 jezikih, sledi jeziku sistema | ✅ |
| 1.4.4 | Popravek: okno Python je ob »Preveri posodobitve« zamrznilo | ✅ |
| 1.4.5 | Popravek: brezplačni paketi ne naštevajo več neizdanih iger (»Kmalu«) | ✅ |
| 1.4.6 | Predpomnilnik in katalog Steam na enem mestu, preverjanje profila se ne začne več znova pri knjižnici | ✅ |
| 1.4.7 | Lasten zavihek Shranjene igre: preiščite vso knjižnico, shranjene igre z enim klikom uredite, varnostno kopirajte ali odprite; desni klik → Uredi shranjeno igro | ✅ |
| 1.4.8 | Popravek: miškino kolesce je premikalo tudi okno za pogovornim oknom | ✅ |
| 1.4.9 | Zavihek za iskanje po trgovini: ves katalog Steam, filtri, pripravljena iskanja, skrivanje iger v lasti | ✅ |
| 1.5.0 | Okno za posodobitev pokaže skupne spremembe; posodobitev z enim klikom pri namestitvah za vse uporabnike | ✅ |
| 1.5.1 | Brezplačni paketi: natančen filter po ocenah, oznakah in jeziku, playtesti, premor med igranjem | ✅ |
| 1.5.2 | Idlanje se začasno ustavi, medtem ko igrate na drugi napravi (npr. Steam Deck) | ✅ |
| 1.5.3 | Zbirke se polnijo same po pravilih (demo različice, 100 %, žanr, oznake, ocene …), s predogledom in varnostno kopijo | ✅ |
| 1.5.4 | Tempo odklepanja kot pri prehodu: vrstni red in premori iz svetovnih deležev ali javnega profila prijatelja | ✅ |
| 1.5.5 | Ukazna vrstica in strežniški način brez okna ter slika Docker s Steamom | ✅ |
| 1.5.6 | Pomočniki UI tudi v programu Flutter; pravi vtičnik za Claude v vsaki izdaji; okno za povezavo z lučkami | ✅ |
| 1.5.7 | Shranjene igre z razumljivimi besedami, meni goljufij za 20 iger, modifikacije iz njihovih repozitorijev na GitHubu (samo igre brez povezave) | ✅ |
| 1.5.8 | Novo okno Python (Qt) z videzi, tekočo lučjo in gladkim drsenjem; klasično okno ostane na voljo | ✅ |
| 1.5.9 | Preklapljanje med lastnimi računi Steam brez gesla; vsak račun s svojimi seznami in nastavitvami | ✅ |
| 1.6.0 | Ena animirana namestitev za Linux: oba programa, x86_64 in ARM64 v eni sami datoteki | ✅ |
| 1.6.1 | Zbirateljske karte, inventar in tržnica skupnosti v enem oknu: cene, vrednosti v draguljih, manjkajoče karte, prodaja šele po vašem soglasju | ✅ |
| 1.6.2 | Pomočnik za dogodke Steam: kaj razprodaja ponuja brezplačno, kaj je še odprto, datumi in opomniki; vrsta za raziskovanje na zahtevo | ✅ |
| 1.6.3 | Upravljanje posnetkov zaslona (varnostno kopiranje, obnovitev, izvoz, dodajanje) in datotek Delavnice, vključno z ostanki odstranjenih iger | ✅ |
| 1.6.4 | Cilj idlanja »toliko, kolikor ljudje potrebujejo za prehod igre« (IGDB ali lastni časi) s stolpcem v knjižnici | ✅ |
| 1.6.5 | Najhitrejših 100 % v vaši knjižnici, iskanje vodnikov za vsak dosežek, graf vaših odklepanj skozi čas | ✅ |
| 1.6.6 | Prosta mesta za dosežke uporabi za čas igranja | ✅ |
| 1.6.7 | Program Flutter: uporaben takoj po posodobitvi, tekoče igre ostanejo vidne, okno se odpre na pravem zaslonu | ✅ |
| 1.6.8 | Manjkajoče slike iger dopolnjene iz Steama in SteamGridDB, slike v seznamu knjižnice Python | ✅ |
| 1.6.9 | Družina Steam: izposojene igre z lastnikom in previdnimi pravili za njihovo idlanje | ✅ |
| 1.7.0 | Vse nove funkcije preizkušene skupaj: popravljena skupna mesta, majhna okna in preostala nemška besedila | ✅ |
| 1.7.1 | Okno za posodobitev s celotnim seznamom sprememb v vašem jeziku; nedokončane izdaje se preskočijo | ✅ |
| 1.7.2 | Novo okno: gladko drsenje, filtri brez čakanja, slike se berejo vnaprej; igre ob menjavi okna tečejo naprej | ✅ |
| 1.7.3 | Namestitev posodobi program, medtem ko tečejo igre | ✅ |
| 1.7.4 | Po želji slike celotne trgovine Steam vnaprej: najprej izmerjena velikost, premor in nadaljevanje | ✅ |
| 1.7.5 | Igre brez licence štejejo za preverjene, namesto da bi za vedno ostale odprte | ✅ |
| 1.7.6 | Številke vrstic povsem levo v vsakem seznamu iger, samo kot pomoč med drsenjem | ✅ |
| 1.7.7 | Samodejne posodobitve: izklopljeno, samo nalaganje ali samodejna namestitev, z lastnimi časi iskanja in brez vprašanja sistema Windows | ✅ |
| 1.7.8 | Slike trgovine se spet nalagajo, potem ko je Steam preselil svoj strežnik slik, napake pa povedo pravi razlog | ✅ |
| 1.7.9 | Novo okno je urejeno in strnjeno: lastni vnosi v meniju, nastavitve na sredini, povečava za sezname in okno | ✅ |
| 1.8.0 | Samodejne posodobitve ne čakajo več na brezplačne pakete, ki potem nadaljujejo, kjer so ostali | ✅ |
| 1.8.1 | Brezplačni paketi po posodobitvi nadaljujejo tudi, če prijava v Steam ni shranjena | ✅ |
| 1.8.2 | Čas igranja se šteje enkrat: pravilne ure po posodobitvi, ustavitvi ali premoru | ✅ |
| 1.8.3 | Vse mape v enem pregledu: vsako premaknite na lastno mesto, varno kopirano in primerjano | ✅ |
| 1.8.4 | Novi brezplačni paketi prihajajo v živo s Steamovega seznama sprememb in gredo na začetek čakalne vrste | ✅ |
| 1.8.5 | Posodobitve se lahko napovejo potisno, namesto da bi jih program iskal; stalnega časa iskanja ni več | ✅ |
| 1.8.6 | Okno se po posodobitvi vrne povečano in na svojem zaslonu, tudi če je bilo pomanjšano | ✅ |
| 1.8.7 | Ikona ob uri je tam, dokler program teče | ✅ |
| 1.8.8 | Potisna sporočila na telefon, tudi ko je aplikacija zaprta, ter alarm, ko računalnik utihne | ✅ |
| 1.8.9 | Tržnica kart: najvišje nakupno naročilo, nove cene za lastne ponudbe, izdelava in odpiranje paketov kart, popravljena prijava v skupnost | ✅ |
| 1.9.0 | Čas prehoda, Steam Deck in ProtonDB v iskanju po trgovini in pravilih zbirk, predlogi »Osvojene« in »Opuščene« | ✅ |
| 1.9.1 | Značke pokažejo, katere manjkajoče karte ima na zalogi bot strani SteamCardExchange, s povezavo (ponudbe za menjavo se ne pošiljajo) | ✅ |
| 1.9.2 | Steam Deck: vtičnik Decky pokaže stanje idlanja v igralnem načinu in zažene ali ustavi računalnik | ✅ |
| 1.9.3 | Inventar kot glavna stran: filtrirajte, zaščitite in prodajte vse, česar nikoli ne uporabljate | ✅ |
| 1.9.4 | Alarmna žica: program sam opazi, ko Steam ne prišteva časa igranja ali kaže druge ure | ✅ |
| 1.9.5 | Lovec na mesta na strani statistike: skupni čas igranja, odštevanje v živo do naslednjega cilja, lasten naziv | ✅ |
| 1.9.6 | Vsako jutro poročilo na telefonu: ure, nove brezplačne igre, dosežki in napake od včeraj | ✅ |
| 1.9.7 | En gumb ustavi vse, drugi program tudi dokončno zapre | ✅ |
| 1.9.8 | Pregled leta: osebni spis vašega računalnika z urami, izmenami in delovnim spričevalom, samo iz zabeleženih podatkov | ✅ |
| 1.9.9 | Opozorilo, ko sami zaženete 33. igro; idlana igra lahko naredi prostor | ✅ |
| 2.0.0 | Prijava v Steam se pravočasno podaljša sama; če vseeno poteče, čakajo samo brezplačni paketi | ✅ |
| 2.0.1 | Lovec na mesta tudi v klasičnem oknu, povsod isti skupni čas igranja, Steamova omejitev razložena v vašem jeziku | ✅ |
| 2.0.2 | Veliko manj pomnilnika: katalog Steam je v RAM-u samo enkrat ali po želji samo njegov dejavni del | ✅ |
| 2.0.3 | Prijava v Steam s telefona: en dotik odpre aplikacijo Steam, brezplačni paketi nadaljujejo | ✅ |
| 2.0.4 | Hitrejši zagon programa Python: najprej okno, pregled in tekoče igre, ostalo drug za drugim | ✅ |
| 2.0.5 | Aplikacija za iPhone: vsaka kartica in vsaka igra odpre stran, oblikovanje iOS 27, dejavnost v živo, gradniki, Siri; enake strani v Androidu | ✅ |
| 2.0.6 | Aplikacija za iPhone se zdaj imenuje *Idle Remote*, demo brez računalnika, pripravljeno za TestFlight in AltStore PAL | ✅ |
| 2.0.7 | Gladko novo okno programa Python: videzi, strani in seznami se odzovejo takoj, tekoče igre so zelene | ✅ |
| 2.0.8 | Igralni seznami z do 32 najljubšimi igrami, ki tečejo, dokler jih ne ustavite, in način samo za plačljive igre | ✅ |
| 2.0.9 | Osvetlitev računalnika (RGB): tipkovnica, miška in ventilatorji kažejo tekočo luč okna | ✅ |
| 2.1.0 | Seznam časa igranja z zavihki Vse, Odprto, Končano in Preskočeno, vedno v živo | ✅ |
| 2.1.1 | Iskanje poceni paketov iger v trgovini s ceno na novo igro, označene igre pa gredo skupaj v košarico Steam | ✅ |
| 2.1.2 | Steam Ladder v lovcu na mesta: vaše mesto na svetu, v regiji in državi ter koga prehitite naslednjega | ✅ |
| 2.1.3 | Premikanje map: vrstica teče ves čas; okna se odprejo tam, kjer je program; celoten seznam sprememb na voljo brez povezave | ✅ |
| 2.1.4 | Ena shramba slik za vsa okna; seznam iger, seznam želja, inventar in cene so takoj po zagonu tu; vsi predpomnilniki v eni tabeli | ✅ |
| 2.1.5 | Povezava stare podatkovne mape po novi namestitvi Windows: prepoznana in združena, nič ni prepisano | ✅ |
| 2.1.6 | Upravljanje s telefonom zdoma brez VPN-ja: prek poštnega predala v lastnem brezplačnem računu Cloudflare; Tailscale ostane možnost z navodili po korakih | ✅ |
| 2.1.7 | Idlane igre same naredijo prostor, ko zaženete igro, zato ostane pri 32; po posodobitvi ni več 33 iger | ✅ |
| 2.1.8 | Dosežki se med tekom štejejo enkrat; čas igranja in vrstica stanja sledita odprtemu pogledu; klasično okno se izrisuje brez zatikanja | ✅ |
| 2.1.9 | Katalog paketov: vsi paketi v Steamu v podatkovni zbirki predpomnilnika, ki jo osvežuje Steamov seznam sprememb | ✅ |
| 2.2.0 | Okno seznama sprememb: nedokončane različice so označene in vsako starejšo različico je mogoče vrniti | ✅ |
| 2.2.1 | Tabela v zavihku Dosežki: knjižnica, brezplačni paketi in vse igre v Steamu, pri vsaki, kar šteje profil Steam | ✅ |
| 2.2.2 | Upravljanje s telefonom: seznam naslovov pove, kako se vključi Cloudflare in ali je nastavljen | ✅ |
| 2.2.3 | Upravljanje s telefonom: ena kartica za doma in zdoma, stalen naslov in katera pot je v uporabi | ✅ |
| 2.2.4 | Aplikacija za telefon: odpre se neposredno z glavnim računalnikom, pregled je mogoče izklopiti, prikazana je pot povezave | ✅ |
| 2.2.5 | Nov README: značke, ikona programa in slike | ✅ |
| 2.2.6 | Aplikacija za telefon: gumb ping z milisekundami do računalnika in nazaj, seznam sprememb z dotikom različice aplikacije | ✅ |
| 2.2.7 | Skupna mesta: začasno se ustavi igra, ki je najdlje od cilja, skoraj končana po ponovnem zagonu ne čaka več | ✅ |
| 2.2.8 | Eno okno za program za računalnik, in sicer Qt; klasično okno in program Flutter za računalnik dobita poslovilno izdajo | ✅ |
| 2.2.9 | En program za računalnik, 1. del: program Flutter se ne gradi več | ✅ |
| 2.3.0 | En program za računalnik, 2. del: izvorna koda je odstranjena | ✅ |
| 2.3.1 | En program za računalnik, 3. del: odstranjen je še preostanek | ✅ |
| 2.3.2 | En program za računalnik: programa Flutter ni več zraven, aplikaciji za telefon ostaneta | ✅ |
| 2.3.3 | Zgodovina pinga: vsaka meritev se shrani na računalniku, v obe smeri, in pokaže v aplikaciji za telefon | ✅ |
| 2.3.4 | Nove slike v README: en program za računalnik | ✅ |
| 2.3.5 | Posodobitve na očeh: gumbi v naslovni vrstici, obvestilo Windows z odštevanjem in kartica, medtem ko okna ni | ✅ |
| 2.3.6 | Napake iz vsakdanje rabe: datoteke v uporabi, igre, ki jih Steam zavrne, in prijava na tržnico | ✅ |
| 2.3.7 | Obvestila neposredno iz aplikacije za telefon, brez ntfy: v Androidu takoj, za iPhone pripravljeno | ✅ |
| 2.3.8 | Inventar shranjen za vedno: vsebina, cene, zgodovina cen in po želji vsa tržnica Steam | ✅ |
| 2.3.9 | Okno ne zamrzne več, ko odprete seznam sprememb | ✅ |
| 2.4.0 | Zgodovina vsakega predmeta v inventarju: koliko ste jih imeli, koliko je stal in kdaj | ✅ |
| 2.4.1 | Ostaneta samo še dve imeni: program za računalnik in aplikacija za telefon | ✅ |
| 2.4.2 | Okno ne zamrzne več, medtem ko se nalaga inventar; tržnica Steam pove, na kaj čaka | ✅ |
| 2.4.3 | Vse nastavitve predpomnilnika celotnega programa so urejeno na enem mestu v nastavitvah | ✅ |
| 2.4.4 | Po želji zgodovina cen vsakega predmeta na tržnici Steam ter ločeni intervali posodabljanja za lastne predmete in vso tržnico | ✅ |
| 2.4.5 | Dosežki manjkajočega DLC-ja ne ustavijo več teka, program pa pokaže, kateri DLC vsebuje ostale in koliko stane | ✅ |
| 2.4.6 | Brezplačni paketi za vsako igro poiščejo brezplačne DLC-je in jih dodajo takoj za njo | ✅ |
| 2.4.7 | Brezplačni paketi spet štejejo pravilno: nič več paketov »še ni naloženo«, ki so že na seznamu | ✅ |
| 2.4.8 | Aplikacija za telefon: dnevnik kot mini terminal | ✅ |
| 2.4.9 | Lovec na mesta: primerjava samo plačljivih iger, ure v živo na iPhonu | ✅ |
| 2.5.0 | Aplikacija za Android: zgrajena povsem na novo v videzu Pixel | ✅ |
| 2.5.1 | Izpad interneta: igre tečejo naprej, program potem primerja s Steamom, informacijska tabla na telefonu pa pokaže izid | ✅ |
| 2.5.2 | Aplikacija za Android se posodobi sama, tik ob seznamu sprememb; aplikacija za iPhone pove, ko je nova različica | ✅ |
| 2.5.3 | Manj zamrznitev: brezplačni paketi, inventar in statistika ne zadržujejo več okna | ✅ |
| 2.5.4 | Tempo odklepanja po resničnih profilih: več profilov, predogled po igrah, lasten profil za posamezno igro, mirne noči | ✅ |
| 2.5.5 | Shranjene igre iger, ki niso iz Steama, in varnejše kopije shranjenih iger v registru Windows | ✅ |
| 2.5.6 | Hiter zagon: okno se odpre, takoj ko je pregled pripravljen, druge strani sledijo v mirnem trenutku | ✅ |
| 2.5.7 | Upravljanje telefonov: seznam vseh seznanjenih telefonov, pravice za vsakega (samo ogled, upravljanje, skrbnik), odjava posameznih telefonov | ✅ |
| 2.5.8 | Sporočila med računalnikom in telefoni: posamezni in skupinski klepeti, šifrirani od konca do konca | ✅ |
| 2.5.9 | Nabori dosežkov z vrsticami in lastnim ciljem; ročno odklepanje preskoči, kar ni dosegljivo | ✅ |
| 2.6.0 | Novice v Discord, Telegram, Home Assistant ali na lasten naslov, vsak s svojim izborom sporočil in gumbom za preizkus | ✅ |
| 2.6.1 | Seznam opazovanih predmetov na tržnici Steam s cenovnim alarmom na računalniku in telefonu | ✅ |
| 2.6.2 | Nič več redkega sesutja, medtem ko se okno odpira ali zapira | ✅ |
| 2.6.3 | Aplikacija za iPhone: sporočila delujejo v demu in povedo, ko je Keychain zaprt | ✅ |
| 2.6.4 | Pokaže in sporoči brezplačne igre pri Epicu, GOG-u in Prime Gamingu, z datumom konca in povezavo do strani v trgovini | ✅ |
| 2.6.5 | Menjava odvečnih zbirateljskih kart s prijatelji ena za ena | ✅ |
| 2.6.6 | Način samouničenja: vsa knjižnica naenkrat | ✅ |
| 2.6.7 | Popravljeno: napačni naslovi v nastavitvah | ✅ |
| 2.6.8 | Pregled leta s stranjo Steam Replay: Steamove lastne številke ob številkah programa | ✅ |
| 2.6.9 | Popravljeno: način samouničenja na Macu | ✅ |
| 2.7.0 | Popravljeno: en vnos v opravilni vrstici in začetnem meniju Windows | ✅ |
| 2.7.1 | Popravljeno: namestitev ne obupa več zaradi programa, ki se je že končal | ✅ |
| 2.7.2 | Seznanitev telefona od kjer koli, prek mobilnih podatkov in z vklopljenim VPN-jem | ✅ |
| 2.7.3 | iPhone pokaže svoje ime, izbrane decimalke pa veljajo povsod | ✅ |
| 2.7.4 | Dnevnik na telefonu je v živo in tako dolg, kot želite | ✅ |
| 2.7.5 | Aplikacija za Android: nazaj na starejšo različico in novo ime | ✅ |
| 2.7.6 | Skupni čas igranja z do 20 decimalkami, razčlenjen do atosekund | ✅ |
| 2.7.7 | Pregled leta je zdaj tudi na telefonu | ✅ |
| 2.7.8 | Razširitev brskalnika, ki na Steamovih straneh pokaže, kako daleč je igra tukaj | ✅ |
| 2.7.9 | Računalnik med idlanjem ostane buden in gre lahko spat, ko je vse končano | ✅ |
| 2.8.0 | Kocka iz vaše knjižnice izbere, kaj igrate danes | ✅ |
| 2.8.1 | Koledar izidov pokaže, kdaj izidejo igre z vašega seznama želja | ✅ |
| 2.8.2 | Aplikacija za telefon: Android 7.0 spet doseže GitHub | ✅ |
| 2.8.3 | Aplikacija za telefon: dnevnik se med nalaganjem ne prekine več | ✅ |
| 2.8.4 | Lovec na mesta: preprosta odštevanja, drugi cilj in skupni čas v dnevih | ✅ |
| 2.8.5 | Izpade interneta odkljukajte, jih pozneje preverite in vidite vse naslove IP | ✅ |
| 2.8.6 | Alarmna žica: koliko manjka, zakaj in kako to odpraviti | ✅ |
| 2.8.7 | Aplikacija za telefon: telefoni Android pokažejo svoj model | ✅ |
| 2.8.8 | Telefon lahko doda drug telefon | ✅ |
| 2.8.9 | Upravljanje s telefonom: vse na eni pregledni strani, z eno kodo QR | ✅ |
| 2.9.0 | Aplikacija za Android: demo brez računalnika, pripravljena za Google Play | ✅ |
| 2.9.1 | Pomočnik za nastavitev: korak za korakom skozi najpomembnejše nastavitve | ✅ |
| 2.9.2 | Lovec na mesta: vsako naslednje mesto, tudi daleč pod prvimi 100 | ✅ |
| 2.9.3 | Aplikacija za telefon: dolge vrednosti ne stisnejo več besedila | ✅ |
| 2.9.4 | Seznam telefonov: kako stara je varnostna posodobitev Androida? | ✅ |
| 2.9.5 | Sporočila: enake nastavitve na vseh napravah | ✅ |
| 2.9.6 | Obvestila: eno sporočilo namesto 29 in urejenejše nastavitve | ✅ |
| 2.9.7 | Enake nastavitve na vseh napravah, ne samo v sporočilih | ✅ |
| 2.9.8 | Nastavitve programa na telefonu | ✅ |
| 2.9.9 | Aplikacija za telefon: demo se ne meša več z vašim pravim računalnikom | ✅ |
| 3.0.0 | Steam Ladder vprašajte znova z enim dotikom, na telefonu in na računalniku | ✅ |
| 3.0.1 | Lovec na mesta: mesta in ure v enem seznamu, kartice s številkami na vrhu | ✅ |
| 3.0.2 | Način samouničenja: nameščene igre zares in noben telefon ga ne sme zagnati | ✅ |
| 3.0.3 | Brezplačne in plačljive igre se idlajo ene za drugimi, prvi seznam izberete vi | ✅ |
| 3.0.4 | Vse odprte zbirateljske karte v enem zamahu, s sporočilom, ko karta prispe | ✅ |
| 3.0.5 | Enako veliki seznami v vsakem načinu in samo cele vrstice | ✅ |
| 3.0.6 | Ena številka za vsako spremembo ter stran za pomoč in stik | ✅ |
| 3.0.7 | Majhna zabava, ko vaš skupni čas igranja doseže cilj, na računalniku in na telefonu | ✅ |
| 3.0.8 | Računalo za dohitevanje za lestvico časa igranja posamezne igre | ✅ |
| 3.0.9 | Koliko elektrike stane idlanje | ✅ |
| 3.1.0 | Android: gradnik za začetni zaslon | ✅ |
| 3.1.1 | Povejte računalniku, kaj naj naredi: glasovni ukazi v aplikaciji za telefon | ✅ |
| 3.1.2 | Primerjajte svoj čas igranja s prijatelji v Steamu | ✅ |
| 3.1.3 | iPhone: gradnik dohiti Android | ✅ |
| 3.1.4 | Aplikaciji za Android in iPhone na isti ravni | ✅ |
| 3.1.5 | Nastavitve telefona v novem vrstnem redu, od začetka povsod enake | ✅ |
| 3.1.6 | Gumb za shranjevanje namesto takojšnjega spreminjanja vsega | ✅ |
| 3.1.7 | Čas igranja se sestavlja iz blokov, na lastni strani | ✅ |
| 3.1.8 | Varnostni izsledki preverjeni in vrzeli zaprte | ✅ |
| 3.1.9 | Popravki načrtov za čas igranja in aplikacij za telefon | ✅ |
| 3.2.0 | Izgubljenih 100 %: končane igre, ki so dobile nove dosežke | ✅ |
| 3.2.1 | Čas igranja primerjajte s prijatelji tudi na telefonu | ✅ |
| 3.2.2 | Skrijte posamezne igre v vseh seznamih | ✅ |
| 3.2.3 | Razširitev brskalnika: cena in najnižja cena na straneh trgovine | ✅ |
| 3.2.4 | Novice in popravki vaših lastnih iger | ✅ |
| 3.2.5 | Prodajte ves inventar s svojo hitrostjo | ✅ |
| 3.2.6 | Primerjajte svoje dosežke s prijatelji v Steamu | ✅ |
| 3.2.7 | Manjkajoče zbirateljske karte kupite v enem zavitku | ✅ |
| 3.2.8 | Popravki pri prodaji, prijateljih, novicah in skritih igrah | ✅ |
| 3.2.9 | Nevidno za prijatelje | ✅ |
| 3.3.0 | Plačane cene | ✅ |
| 3.3.1 | Čuvaj kart | ✅ |
| 3.3.2 | Popravki pri čuvaju kart, ustavljanju in menjavi računov | ✅ |
| 3.3.3 | Želene cene za vaš seznam želja | ✅ |
| 3.3.4 | Shranjene igre se varnostno kopirajo same | ✅ |
| 3.3.5 | Vaša raven Steam in najcenejša pot navzgor | ✅ |
| 3.3.6 | Varnejše kopije shranjenih iger, popravki želenih cen in ravni Steam | ✅ |
| 3.3.7 | Preverjanje Steama opazi, ko Steam kaj spremeni | ✅ |
| 3.3.8 | Posnetki zaslona se sami kopirajo v vašo mapo | ✅ |
| 3.3.9 | Varnejše kopije posnetkov zaslona in nežnejše preverjanje Steama | ✅ |
| 3.4.0 | Katere igre lahko gredo, ko je pogon poln | ✅ |
| 3.4.1 | Dnevnik tega, kar ste zares igrali | ✅ |
| 3.4.2 | »Sprosti prostor« in »Dnevnik igranja« povesta isto in nič ne gre brez vprašanja | ✅ |
| 3.4.3 | Vitrina trofej z vašimi najredkejšimi dosežki | ✅ |
| 3.4.4 | Predelajte svoj kup sramote | ✅ |
| 3.4.5 | »Vitrina trofej« se polni brez načina za dosežke, »Kup sramote« pa pozna vaš resnični tempo | ✅ |
| 3.4.6 | Prenosi v Steamu na en pogled | ✅ |
| 3.4.7 | Poglejte, katerih vaših iger ni več mogoče kupiti | ✅ |
| 3.4.8 | Idlanje se po prenosu vedno vrne, »Ustavi vse« pa doseže vsako vprašanje Steamu | ✅ |
| 3.4.9 | Poglejte, kateri DLC-ji manjkajo vašim igram in koliko stanejo | ✅ |
| 3.5.0 | Poglejte, spremenite in vrnite zagonske možnosti vseh svojih iger | ✅ |
| 3.5.1 | Zagonske možnosti ostanejo cele, gesla skrita in noben DLC ni izpuščen | ✅ |
| 3.5.2 | Koliko ljudi zdaj igra vaše igre | ✅ |
| 3.5.3 | Poglejte shranjene igre v svojem Steam Cloudu in jih kopirajte v računalnik | ✅ |
| 3.5.4 | Steam Cloud se zares kopira, število igralcev pa ve, kaj je običajno | ✅ |
| 3.5.5 | Lastne opombe, ocene in stanja za vsako igro | ✅ |
| 3.5.6 | Vaše igre iz drugih trgovin v primerjavi s Steamom | ✅ |
| 3.5.7 | Opombe se nikoli ne prepišejo in noben zaganjalnik ne izgubi svojih iger | ✅ |
| 3.5.8 | Programi, ki se začnejo in končajo z vašimi igrami | ✅ |
| 3.5.9 | Nadzorujte in shranite svoje modifikacije iz Delavnice | ✅ |
| 3.6.0 | Vsak jezik je svoja datoteka | ✅ |
| 3.6.1 | Izberite si pisavo: 60 priloženih, več kot 1.800 drugih na zahtevo | ✅ |
| 3.6.2 | Jeziki ostanejo, izključene modifikacije se ne izgubijo, programi se zanesljivo zaženejo | ✅ |
| 3.6.3 | Pet novih jezikov: indonezijščina, vietnamščina, tajščina, bengalščina in urdu | ✅ |
| 3.6.4 | Razširitev brskalnika: tržne vrednosti na Steamovih straneh | ✅ |
| 3.6.5 | Jeziki in pisave živijo samo v svojih mapah | ✅ |
| 3.6.6 | Kocka za pisave: druga pisava vsakih nekaj minut, ur, dni, tednov ali mesecev | ✅ |
| 3.6.7 | Igralni večer s prijatelji v Steamu | ✅ |
| 3.6.8 | Tihe posodobitve ohranijo bližnjico na namizju, neuspela namestitev to pove | ✅ |
| 3.6.9 | Tri narečja: bavarsko, spodnjenemško in švicarsko nemško | ✅ |
| 3.7.0 | Igralni večer pozna nove prijatelje, brskalnik sprašuje umirjeno, sistemi v narečju dobijo nemščino | ✅ |
| 3.7.1 | Vsa aplikacija za telefon v realnem času | ✅ |
| 3.7.2 | Oba časa na telefonu: za sedanje igre in z vsemi brezplačnimi paketi | ✅ |
| 3.7.3 | Prijava v Steam s telefonom spet deluje, z opozorilom, preden poteče | ✅ |
| 3.7.4 | Nova prva stran na GitHubu, berljiva na en pogled | ✅ |
| 3.7.5 | Raven Steam in zbirateljske karte spet najdejo vaše značke | ✅ |
| 3.7.6 | Vsak seznam zapolni okno, ne glede na velikost | ✅ |
| 3.7.7 | Celozaslonski način ima viden izhod, drugi zagon pa ne odpre drugega programa | ✅ |
| 3.7.8 | Nova pasica: neskončen vozel iz jeklene žice | ✅ |
| 3.7.9 | Značke na prvi strani so spet v redu | ✅ |
| 3.8.0 | Pasica se zdaj premika | ✅ |
| 3.8.1 | Narečja se z naslovne strani selijo v wiki | ✅ |
| 3.8.2 | Nov jezik: španščina (Latinska Amerika) | ✅ |
| 3.8.3 | En zavrnjen paket ne zadržuje več vseh drugih brezplačnih paketov | ✅ |
| 3.8.4 | Sami določite, koliko naključnih paketov se preveri po zavrnitvi | ✅ |
| 3.8.5 | Dvanajst malenkosti iz starega okna je spet tu | ✅ |
| 3.8.6 | Nov jezik: portugalščina (Portugalska) | ✅ |
| 3.8.7 | Nov jezik: malajščina | ✅ |
| 3.8.8 | Nov jezik: češčina | ✅ |
| 3.8.9 | Nov jezik: madžarščina | ✅ |
| 3.9.0 | Nov jezik: romunščina | ✅ |
| 3.9.1 | Nov jezik: švedščina | ✅ |
| 3.9.2 | Nov jezik: grščina | ✅ |
| 3.9.3 | Nov jezik: bolgarščina | ✅ |
| 3.9.4 | Okno ostane dosegljivo, ko se monitorji izklopijo in vklopijo | ✅ |
| 3.9.5 | Nov jezik: danščina | ✅ |
| 3.9.6 | Nov jezik: finščina | ✅ |
| 3.9.7 | Nov jezik: knjižna norveščina | ✅ |
| 3.9.8 | Kupi manjkajoče karte: računalnik prebere cene vsakega nabora | ✅ |
| 3.9.9 | Na iPhonu samo ena dejavnost v živo na računalnik | ✅ |
| 4.0.0 | Živi vozel na pregledu in nova ikona aplikacije | ✅ |
| 4.0.1 | Kupi manjkajoče karte: dokončajte začete nabore in poglejte, kaj to prinese vaši ravni Steam | ✅ |
| 4.0.2 | Aplikacija na telefonu sporoči nove različice | ✅ |
| 4.0.3 | Ob obračanju telefona se nič več ne izgubi | ✅ |
| 4.0.4 | 404: novih funkcij ni mogoče najti | ✅ |
| 4.0.5 | Program ne zamrzne več | ✅ |
| 4.0.6 | Demo različice ostanejo zunaj in imajo svoje polje | ✅ |
| 4.0.7 | Steam Ladder: stikalo za podpornike na Patreonu in celotna lestvica | ✅ |
| 4.0.8 | Nov jezik: hrvaščina | ✅ |
| 4.0.9 | Nov jezik: slovaščina | ✅ |
| 4.1.0 | Nov jezik: litovščina | ✅ |
| 4.1.1 | Nov jezik: slovenščina | ✅ |
| 4.1.2 | Nov jezik: latvijščina | ✅ |
| 4.1.3 | Nov jezik: estonščina | ✅ |
| 4.1.4 | Nov jezik: irščina | ✅ |
