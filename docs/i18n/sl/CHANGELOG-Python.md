# Seznam sprememb – Steam Idle Automation (namizna aplikacija)

> 🌍 [English](../../CHANGELOG-Python.md) · Slovenščina

Različica, ki tukaj manjka, ne prinaša sprememb tega programa.

## [4.1.4] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Dodano – Demo različice ostanejo zunaj in imajo svoje polje
- **Aplikacije, orodja in demo različice ločeno:** vsaka skupina ima zdaj svoje polje povsod, kjer so se doslej izbirale skupaj. Demo različice so na začetku izklopljene, in ko jih kaj vklopi, se pojavi majhno opozorilo.
- **Pravo preverjanje:** kaj je demo različica, povedo podatki samega Steama, ne ime. Dokler so demo različice izklopljene, nobena ne dobi časa igranja, ne glede na to, kako bi se zagnala. Čakajo tudi naslovi, ki jih Steam ne prepozna, in vidite, koliko jih je.
- **Brezplačni paketi:** vsak paket se pred dodajanjem preveri, ali vsebuje demo različice.
- **Testi:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Popravljeno – Program ne zamrzne več
- **Nič več zastojev:** od v4.0.0 sta lahko živi vozel in nalaganje slik iger za vedno čakala drug na drugega. Okno je zamrznilo, procesor je tekel skoraj na 100 %, telefonska aplikacija pa je javila, da je računalnik brez povezave. Zdaj nobeden ne čaka drugega.
- **Ste vozel zaradi tega izklopili?** Lahko ga znova vklopite.
- **Testi:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Dodano – Kupi manjkajoče karte: dokončajte začete nabore in poglejte, kaj to prinese vaši ravni Steam
- **Dokončajte, kar ste začeli:** seznam zdaj pokaže samo, kar še manjka do naslednje značke vsakega nabora, zato od 22 kart na nabor ostane peščica. Število do izbrane ravni značke je oddaljeno en dotik.
- **Razvrstite po svoje:** najmanj manjkajočih kart, najcenejši, največ igrani ali po imenu, zdaj tudi na telefonu.
- **Kaj prinese:** stran pove, koliko značk in približno koliko denarja je treba za naslednjo raven Steam ter koliko XP dajo vsi odprti nabori skupaj. Popolni nabori in karte, ki jih lahko še dobite brezplačno, se štejejo posebej.
- **Testi:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Dodano – Živi vozel na pregledu
- **En pogled pove, kaj teče:** vsaka zagnana igra je svetlobna točka, ki potuje po jeklenih žicah, oranžna za ure in modra za dosežke. Zelena točka je na poti, medtem ko se dodajajo brezplačni paketi. Dokler kaj teče, se v prostoru ziba tudi sam vozel; ko nič ne teče, miruje kot hladno jeklo in ne porablja računske moči.
- **Novosti kot svetloba:** vsak nov dosežek enkrat pošlje skozi ves vozel moder obroč svetlobe, vsak nov brezplačni paket zelenega.
- **Vaša izbira:** v nastavitvah pod »Oblika« se vozel lahko premika, miruje ali je izklopljen. V majhnem oknu se preseli v ploščico »Zdaj teče«, zato seznam ne izgubi nobene vrstice.
- **Testi:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Popravljeno – Kupi manjkajoče karte: računalnik prebere cene vsakega nabora
- **Vsi, ne samo prvih deset:** računalnik zdaj po malem bere cene vseh ustreznih naborov, naj bo telefon odprt ali ne. Sprašuje dovolj počasi za Steam, zato dolg seznam traja nekaj ur, po ponovnem zagonu pa nadaljuje, kjer se je ustavil.
- **Stara cena ostane vidna, z datumom:** prej je po šestih urah izginila in se vrnila kot »cena neznana«. Košarica se še vedno nikoli ne polni s starimi cenami; računalnik najprej znova vpraša Steam.
- **Vidite, kako daleč je:** računalnik in telefon pokažeta na primer »120 od 507« in povesta, zakaj cena še manjka.
- **Testi:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Popravljeno – Okno ostane dosegljivo, ko se monitorji izklopijo in vklopijo
- **Spet na svojem mestu:** ko se monitorji izklopijo ali vklopijo, Windows okno vrže kamor koli. Približno tri sekunde po tem, ko se stvari umirijo, ga program vrne tja, kjer je bilo, na isti monitor.
- **Naslovna vrstica ostane na zaslonu:** nekatere strani so okno naredile višje od monitorja in raslo je navzgor, dokler naslovne vrstice ni mogel več doseči nihče. Zdaj tega ne more nobena stran več.
- **Držana tipka F11 šteje enkrat:** prej je do 31-krat na sekundo preklapljala med celozaslonskim načinom in oknom, opravilna vrstica pa je utripala zraven.
- **Testi:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Dodano – Dvanajst malenkosti iz starega okna je spet tu
- **Vpraša, preden zaboli:** »Počisti profil prijave« zdaj najprej vpraša. In če izbrišete katalog Steam, vprašanje vnaprej pove, da vnovično nalaganje traja približno pol ure.
- **Oglasi se:** če nastavitev ni mogoče shraniti, sporočilo ostane, dokler ne uspe, program pa poskusi znova vsako minuto. Dnevnik zdaj pove, kdaj gre tek v pripravljenost in zakaj zagon še čaka na cene ali čase prehoda.
- **Brezplačni paketi:** pod »Vrste« izklopite »Uporabi iskanje v trgovini Steam« in obdelal se bo samo vaš prilepljeni seznam SteamDB. Pod seznamom vidite, katere vrstice so na zaslonu.
- **Razlage in tipka:** namigi so spet na gumbih za zagon, pri varnostnih kopijah, v iskanju po trgovini in nad ikono ob uri. Tipka Delete igro odstrani z igralnega seznama, dnevnik pa spet zapiše več sprememb.
- **Testi:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Dodano – Sami določite, koliko naključnih paketov se preveri po zavrnitvi
- **Naključni paketi za preverjanje po zavrnitvi:** po zavrnitvi odloči 1, 2, 3, 5 ali 10 naključnih paketov ali toliko, kolikor jih je treba, dokler eden ne uspe. Začne se pri 2. Najdete ga pod »Nastavitve › Brezplačni paketi«.
- **Eno stikalo namesto treh:** »Dokler eden ne uspe« poskuša naprej tudi med premorom, v vedno daljših presledkih od 1 do 10 minut in vedno z drugim paketom. Nadomesti stari preizkus med premorom, njegov interval in samodejni preskok po neuspehih.
- **Testi:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Popravljeno – En zavrnjen paket ne zadržuje več vseh drugih brezplačnih paketov
- **Vrsta se spet premika:** če je Steam zavrnil paket, je program za razlog vprašal še drugič, pristal na strani za prijavo in to imel za Steamovo omejitev aktivacij. Zdaj šteje Steamov prvi odgovor. Po zavrnitvi odločita dva naključna paketa: če eden uspe, odpade samo zavrnjeni paket; če ne, program naredi premor. Vsako preverjanje izžreba druge.
- **Steamove lastne besede so spet tu:** paket pokaže, kaj je Steam v resnici rekel. Če manjka osnovni izdelek, gre paket takoj med »Preskočeno«, brez premora.
- **Testi:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Popravljeno – Celozaslonski način ima viden izhod, drugi zagon pa ne odpre drugega programa
- **Vrata s kljuko:** po F11 je gumb za povečanje samo preklapljal med celim zaslonom in povečanim oknom. Zdaj naslovna vrstica kaže »Zapusti celozaslonski način«. Ven vodijo tudi Esc, dvojni klik, gumb za povečanje in poteg naslovne vrstice, nazaj na prejšnjo velikost.
- **En je dovolj:** če program že teče, drug zagon njegovo okno postavi v ospredje, namesto da bi odprl drug program, ki iste igre zažene še enkrat. Če se ravno zapira, novi počaka. Dnevnik zdaj pove, kdo ga je zagnal in kako se okno spreminja.
- **Nič več krčenja:** okno, ki je bilo zaprto povečano, je z vsakim zagonom izgubilo približno 16 slikovnih pik. Zdaj velikost ohrani.
- **Testi:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Spremenjeno – Vsak seznam zapolni okno, kakršna koli je že velikost
- **Nič več mrtvega prostora:** vsak velik seznam zdaj sega do spodnjega roba, v času igranja, dosežkih, brezplačnih paketih in na vseh drugih straneh, pri vsaki velikosti okna. Doslej je višino za druge določala najbolj polna stran, pod njimi pa je ležala ledina.
- **Povečava ostane znotraj:** večje ali manjše spremeni samo vrstice, besedilo in slike. Okvir seznama se ne premakne. Vrstice še vedno niso nikoli prerezane na pol.
- **Tri možnosti manj:** enaka višina, kateri seznami si jo delijo in stalno število vrstic so izginili. Stare vrednosti v vaših nastavitvah nimajo več učinka.
- **Testi:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Popravljeno – Tihe posodobitve ohranijo bližnjico na namizju, neuspela namestitev to pove
- **Vaše namizje ostane, kakršno je:** ko namestitev za Windows teče brez okna, na primer iz skripta ali upravitelja paketov, posodobitev ne izbriše več bližnjice na namizju. Tudi tista, ki ste jo izbrisali sami, se ne vrne. Posodobitve iz samega programa te napake niso imele nikoli.
- **Neuspehu se reče neuspeh:** če namestitev ne deluje, se namestitev za Windows brez okna zdaj konča s kodo napake, namesto da bi javila uspeh. Okno namestitve v Linuxu naredi enako.

- **Testi:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Dodano – Kocka za pisave: druga pisava vsakih nekaj minut, ur, dni, tednov ali mesecev
- **Presenečenje po urniku:** z možnostjo »Naključno menjaj pisavo« pod »Pisave« okno izžreba novo pisavo vsakih 20 minut, vsake 3 dni ali enkrat na mesec, kakor želite. Izklopljeno, dokler ne vklopite.
- **Vaša pravila:** izberite, katere pisave sodelujejo (priložene, priljubljene, tiste na tem računalniku ali vse), katere vrste in ali se spremeni vse, samo naslovi ali vsak del posebej. Nobena pisava ne pride dvakrat, preden so bile na vrsti vse.
- **Vedno pot nazaj:** »Vrni mojo pisavo« v obvestilu, v meniju ob uri ali Ctrl+Shift+F takoj vrne vašo pisavo. Ti gumbi so vedno izpisani v običajni pisavi, tudi če je kocka izbrala hieroglife.
- **Ni v napoto:** sodelujejo samo pisave, ki znajo zapisati vaš jezik, iz interneta se nič ne nalaga, menjava pa počaka, medtem ko tipkate, drsite ali odgovarjate na vprašanje. Idlanje od tega ne opazi ničesar.
- **Pisave preizkusite s svojim besedilom:** pod »Pisave« se lahko vaše poskusno besedilo pokaže v vsaki vrstici seznama (»Tudi na seznamu«), s pripravljenimi vzorci za črke in dvojnike, kot sta 0 in O. Najboljše označite z zvezdico.
- **Lastni strani:** nastavitve se zdaj končajo s »Pisave« in pod njo »Jeziki«. Jeziki se pridobijo in odstranijo kar tam, brez dodatnega okna, narečja pa bodo dobila svoj seznam.

- **Testi:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Dodano – Jeziki in pisave živijo samo v svojih mapah
- **Vstavite in je tu:** datoteko jezika dajte v `languages` ali pisavo v `fonts` in po naslednjem zagonu jo lahko izberete. Izbrišite jo in je ni več. Ničesar drugega ni treba spreminjati.
- **Če kaj manjka, ni drame:** kar je pokvarjeno ali ga ni, se brez besed preskoči, samo dnevnik si to zapiše. Če izbrani jezik manjka, program govori angleško, sicer kateri koli jezik, ki ga najde; če manjka pisava, vzame običajno. Zažene se celo, če sta obe mapi prazni.
- **Vsaka datoteka govori zase:** datoteka jezika sama pove svoje ime, smer pisanja in zapis števil. Osrednjega seznama ni več, zato ena datoteka ne more spotakniti drugih.
- **Vaše datoteke ostanejo:** namestitev, posodobitve in prenosi jih pustijo pri miru. Če ste spremenili datoteko jezika iz programa, se vaša različica shrani v podatkovno mapo, preden jo posodobitev zamenja.
- **Naravnost v mapo:** »Upravljaj jezike« ima nov gumb »Odpri mapo«. Jeziki so zdaj po abecedi, angleščina je prva.

- **Testi:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Dodano – Razširitev brskalnika: tržne vrednosti na Steamovih straneh
- **Koliko je kaj vredno:** v iskanju po tržnici in v vašem inventarju majhen znak na vsakem predmetu pokaže, koliko bi zanj dobili po pristojbinah in koliko jih imate. Vrednosti prihajajo iz tega, kar program že ve, zato polna stran Steama ne stane nobenega vprašanja. »≈« označuje približno vrednost s seznama celotne tržnice.
- **Predmet, katerega stran je odprta:** cena, koliko dobite po pristojbinah, koliko jih imate, sprememba v 30 dneh in enem letu, razpon zadnjega leta in prodaja v zadnjih 24 urah.
- **Vaš inventar:** stran inventarja pokaže, koliko predmetov imate in koliko prinesejo po pristojbinah.
- **Značke:** na strani značke klik pridobi, koliko stanejo manjkajoče karte za naslednjo in za najvišjo raven. Naslednji gumb odpre Steamovo lastno nakupno stran s temi kartami.
- **Samo gleda:** razširitev nikoli ničesar ne kupi, proda ali potrdi, to naredite vi v Steamu. Vsak del je mogoče izklopiti, vi pa izberete, kateri znesek znaki kažejo in od katerega zneska naprej se pojavijo.

- **Testi:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Popravljeno – Jeziki ostanejo, odklopljene modifikacije niso izgubljene, programi se zaženejo zanesljivo
- **Pokvarjena datoteka jezika stopi na stran:** program potem vzame naslednjo dobro, namesto da bi kazal vrzeli. En neuspel prenos drugih ne zadržuje več, napaka se sporoči enkrat in ne vedno znova, odstranitev jezika, ki je na zaslonu, pa okna ne sesuje več.
- **»Programi za vaše igre« se ne zatakne:** program, ki se noče zagnati, drugih ne ustavi več, tisti, ki se ravno zapira, pa se za naslednjo igro zažene znova. Počiščena zgodovina ostane počiščena. V Linuxu se zaženejo tudi bližnjice in preprosti skripti.
- **Odklopljen pogon ni izginotje:** »Modifikacije iz Delavnice« vaših modifikacij ne razglasi več za izginule samo zato, ker manjka pogon. Ena modifikacija, ki ne gre noter ali je ni mogoče prebrati, kopiranja drugih ne konča več.
- **»Pisave« ne pozabi ničesar:** pisave z opuščajem v imenu delujejo, pisava na odklopljenem pogonu ostane izbrana, poln disk pa vas ne stane več seznama naloženih pisav.
- **Zasedena datoteka je samo zasedena:** če »Kup sramote«, »Dnevnik igranja«, »Prenosi v Steamu« ali zgodovina igranja svoje datoteke za trenutek ne morejo prebrati, na njeno mesto ne postavijo več starejše varnostne kopije. V Windows okno manj pogosto čaka, medtem ko se kaj shranjuje.

- **Testi:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Dodano – Izberite svojo pisavo: 60 priloženih, več kot 1.800 po želji
- **Vsakemu delu svoja pisava:** pod »Videz« → »Pisave« izberete, v čem so zapisani besedilo, naslovi, seznami in koda. Okno se spremeni takoj, en klik pa vrne običajno pisavo.
- **Seznam, ki je kos tisočem:** vsako ime je zapisano v svoji pisavi, še preden jo naložite. Iščite in filtrirajte po vrsti, izvoru in pisavi črk ter preizkusite svoj stavek v kateri koli velikosti.
- **Naložite samo, kar vam je všeč:** s programom pride 60 družin. Več kot 1.800 brezplačnih iz Google Fonts je mogoče naložiti posamezno z gumbom »Naloži«, vedno preverjene in z njihovo licenco.
- **Vaša zbirka:** z »Lastne mape« programu pokažete svoje mape s pisavami. Te se samo berejo, v njih se nič ne spremeni ali kopira.
- **Brez praznih kvadratkov:** česar pisava ne zna zapisati, na primer arabščine, hindijščine ali japonščine, zapiše druga primerna. Za 19 pisav so priložene majhne pisave Noto, če jih vaš sistem nima.

- **Testi:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Popravljeno – Opombe se nikoli ne prepišejo in noben zaganjalnik ne izgubi svojih iger
- **Nihče ne prepiše vaše opombe:** preden »Opombe o igrah« kaj shrani, pogleda, kaj je v datoteki zdaj. Če je opombo medtem spremenil drug računalnik ali telefon, program to pove in vaše besedilo ostane v oknu.
- **Zaprto pomeni shranjeno:** okno opombe se zapre šele, ko je opomba zares shranjena. Za trenutek zasedena datoteka ali drug račun Steam vas besedila ne stane več in nikoli ne pristane pri napačnem računu.
- **Opomniki štejejo pravilno:** spanje in spremenjena ura ne pokvarita več časa igranja, opomba, ki ste jo napisali na novo, pa se spet pokaže.
- **Ena pokvarjena datoteka ne ustavi nikogar:** če ima zaganjalnik datoteko, ki je ni mogoče prebrati, »Igre iz drugih trgovin« vseeno pokaže vse iz njegovih drugih datotek in ostalo ohrani od zadnjič. Doslej so lahko manjkale vse igre tega zaganjalnika.
- **Novo je samo novo:** zaganjalnik, prebran prvič, drugačen način primerjave ali drug računalnik z isto mapo ne prinese več sporočil o igrah, ki jih imate že leta.
- **Skrito ostane skrito:** skrita igra se v »Igre iz drugih trgovin« ne pojavi več, če prihaja samo iz družinske knjižnice ali se vaša knjižnica še nalaga. Ure so prikazane z decimalko, zato pol ure ni več »0 h«.

- **Testi:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Popravljeno – Steam Cloud se zares kopira, število igralcev pa ve, kaj je običajno
- **Kopije zares pridejo same:** kdor je »Shranjene igre v Steam Cloud« odprl vsakih nekaj dni, je samodejno kopiranje vedno znova odlagal. Po napaki, ustavitvi ali koncu programa pa se zdaj nadaljuje po nekaj urah ali ob naslednjem zagonu, ne šele čez več dni.
- **Ena pokvarjena stran ne ustavi nikogar:** če Steam ne more pokazati datotek ene igre, se vse druge vseeno kopirajo. In če Steam svojo stran prenovi, program ne trdi več, da ima popolno kopijo.
- **Dva računa, dve mapi:** če imata dva računa na enem računalniku isto igro, dobi vsak svojo mapo. Doslej je eden lahko shranjene igre drugega izrinil iz starejših različic.
- **Čudna imena, globoke mape:** datoteke s šumniki ali presledki v naslovu prispejo, prav tako zelo dolge poti v Windows.
- **Brez neskončnega čakanja:** omrežni pogon, ki nikoli ne odgovori, računalnika ne drži več prižganega. Igra, ki jo odprete, medtem ko je Steam še sredi odgovora, pa zdaj pokaže svoje datoteke namesto praznega seznama.
- **»Število igralcev« se uči, tudi če redko pogleda:** pri pogledu na pet dni ali redkeje običajno število ni bilo nikoli znano. Igre brez odgovora drugih ne zadržujejo več, igra, ki se zbudi z ničle, pa je na vrhu.
- **Izklopljeno pomeni izklopljeno:** če »Število igralcev« izklopite med pogledom, se takoj konča. Velike knjižnice med shranjevanjem ne ustavijo več okna in ob izhodu se nič ne izgubi.

- **Testi:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Popravljeno – Zagonske možnosti ostanejo cele, gesla skrita in noben DLC ni izpuščen
- **Gesla ostanejo na računalniku:** »Zagonske možnosti« jih za telefon zdaj skrije tudi, če so v enojnih narekovajih, za podpičjem ali v spletnem naslovu.
- **Dodajanje doda samo, kar manjka:** predloga z `-novid -nojoy` `-novid` ne doda več dvakrat. Spremenljivke, kot je `PROTON_LOG=1`, ostanejo čisto spredaj, sicer se igra ne bi zagnala.
- **Nič se ne izbriše po pomoti:** če urejate več iger z različnimi zagonskimi možnostmi in pri prazni vrstici pritisnete V redu, vse ostanejo, kakršne so. Odstranjevanje se ne dotakne več iger, ki tega nikoli niso imele.
- **Takoj pripravljeno:** zagonske možnosti se odprejo tudi, preden je knjižnica naložena. Kar spremenite v samem Steamu, se opazi, tudi medtem ko druga sprememba še čaka.
- **»DLC-ji vaših iger« na strežniku:** brez okna je stran vedno trdila, da ni povezave s Steamom. Zdaj vaše DLC-je pokaže tudi tam.
- **Vsak DLC šteje:** igre z več kot 500 DLC-ji so bile odrezane, Train Simulator jih ima skoraj 900. Pri tisočih znižanjih pa okno ne obstane več za nekaj sekund.
- **Brez lažnega preplaha:** če spremenite državo trgovine, se ne sporoči več vsak DLC kot novo znižanje. Možnost, ki jo spremenite med pogledom, ni več pozabljena.

- **Testi:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Popravljeno – Idlanje se po prenosu vedno vrne, »Ustavi vse« pa doseže vsako vprašanje Steamu
- **Umikanje se vedno konča:** če je mapa Steam nehala odgovarjati, na primer izklopljen omrežni pogon, je idlanje lahko ostalo ustavljeno za vedno. Zdaj vedno velja najdaljši čas, ki ste ga nastavili.
- **»Prenosi v Steamu« manj zamudi:** majhna posodobitev, ki se je začela in končala med dvema pogledoma, je zdaj na seznamu. Igre, ki jih prezrete, še vedno štejejo, ko program preverja, ali je Steam zaposlen, nazaj prestavljena ura pa hitrosti ne zmede več.
- **Možnosti delujejo takoj:** izklop opazovanja konča tudi umikanje in računalnika ne drži več budnega. Kako dolgo se seznam hrani, velja takoj, »Poglej zdaj« pa rezultat pokaže tudi, ko je opazovanje izklopljeno.
- **»Ustavi vse« doseže vse:** zdaj ustavi tudi vprašanja za »Ni več naprodaj«. Sprememba druge možnosti ne zažene več znova tistih za vašo raven Steam. Medtem ko menjate račune ali ste brez povezave, ostane trgovina pri miru.
- **»Ni več naprodaj« sprašuje manj:** če trgovina igro v odgovoru izpusti, se zanjo znova vpraša najprej čez eno uro namesto vsakih 30 sekund. Trgovina, ki pozna samo nekaj vaših iger, ne velja več za zamenjano.
- **Zapiski ostanejo:** če igra za kratek čas manjka v vaši knjižnici, se dan, ko je izginila iz trgovine, hrani 90 dni.

- **Testi:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Popravljeno – »Vitrina trofej« se polni brez načina za dosežke, »Kup sramote« pa pozna vaš pravi tempo
- **»Vitrina trofej« ne ostane več prazna:** poznala je samo igre, katerih dosežke je način za dosežke že preštel. Zdaj vpraša za vsako igro, za igre, ki ste jih igrali nedavno, pa znova ob vsakem pogledu.
- **Šteje tudi prvi:** prvi dosežek igre in vse v igri, ki ste jo pravkar začeli, se zdaj pojavi med najnovejšimi in v sporočilih. Prej je to veljalo samo za igre, ki so kakšnega že imele.
- **Manj lažnih preplahov:** zaradi ene same igre, o kateri Steam ne pove ničesar, vaš profil ni več videti zaseben. Prazna knjižnica ne izprazni več vitrine, igra s petdesetimi dosežki pri 0,0 % pa ne skrije več svojih drugih.
- **»Ustavi vse« ostane:** sprememba možnosti vprašanj Steamu ne zažene več znova. Kar je bilo prebrano pred ustavitvijo, se še sporoči.
- **»Kup sramote« loči račune:** če med branjem seznama spremenite SteamID, ure enega računa ne končajo več v zapiskih drugega.
- **Resničnejši tempo:** kar ste igrali na Steam Decku ali drugem računalniku, zdaj šteje za »Kup sramote«. Na novo vključene igre svoj čas prehoda dobijo takoj, čas, ki ga vtipkate med branjem seznama, pa se ne izgubi več.

- **Testi:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Popravljeno – »Sprosti prostor« in »Dnevnik igranja« povesta isto in nič ne gre brez vprašanja
- **Povsod iste prave ure:** »Sprosti prostor«, »Dnevnik igranja« in »Kaj naj igram danes?« idlanje zdaj odštejejo na enak način. Igra, ki se je idlala po nalaganju knjižnice, je imela prej premalo pravih ur ali pa je bila videti, kot da je bila pravkar igrana.
- **Najprej igrano, pozneje idlano:** Steam hrani samo zadnji datum. »Sprosti prostor« zdaj dnevnik vpraša, kdaj ste zares igrali, zato takšna igra ni več predlagana kot nedotaknjena.
- **Vedno najprej vprašanje:** oba seznama nameščenih iger zdaj vprašata, preden kaj pošljeta Steamu, tudi če obstaja varnostna kopija. Nepopolna kopija shranjene igre ne šteje več za kopijo. Steam potem še vedno vpraša sam.
- **»Ustavi vse« ostane:** odprta stran na telefonu branja ne zažene več takoj znova. Seznam, starejši od desetih minut, se prebere znova, ko ga pogledate, knjižnica, ki jo Steam pozna pod dvema imenoma, pa šteje enkrat.
- **Dnevnik** vaš račun najde, tudi če postane znan šele pozneje, prestare seje odstrani takoj in se napolni sam, ko je knjižnica naložena.
- **Telefoni:** telefon, ki neke strani ne sme videti, tudi njenih gumbov ne more več pritiskati. To velja za »Sprosti prostor«, »Dnevnik igranja«, shranjene igre, posnetke zaslona, raven Steam, preverjanje Steama, cene in seznam želja.

- **Testi:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Popravljeno – Varnejše kopije posnetkov zaslona in nežnejše preverjanje Steama
- **Nič se nikoli ne zamenja:** kopija se zapiše ob svoje mesto, primerja z izvirnikom in šele potem dobi svoje ime. Če drug program v istem trenutku tja postavi datoteko s tem imenom, ostaneta obe.
- **Ena slaba slika ne ustavi ničesar:** posnetek zaslona, ki ga ni mogoče prebrati, ali igra, katere mapa zavrača datoteke, slik drugih iger ne zadržuje več. Poln pogon je zdaj naveden kot razlog.
- **Mapa:** »Manjkajoče kopiraj znova« se najprej prepriča, da je mapa dosegljiva, preden kar koli pozabi. Mapa znotraj Steamove se prepozna tudi, če ima drugo ime, na primer prek povezave.
- **Preverjanje Steama sprašuje nežno:** med vsakima dvema zahtevama je premor. Če Steam pravi, da je preveč, ostane ta naslov 15 minut pri miru, tudi če preverjanje zaženete ročno.
- **Drugi pogled** vpraša samo, kar je bilo dvomljivo, ne vsega znova. Vprašanje, ustavljeno na pol poti, ne šteje več za »Steam je nekaj spremenil«.
- **»Ustavi vse«** preverjanje Steama pusti ustavljeno, tudi če takoj zatem spremenite katero njegovih možnosti.

- **Testi:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Popravljeno – Shranjene igre, ki ostanejo varne
- **Preverjeno, preden šteje:** vsaka končana varnostna kopija se še enkrat prebere, preden ostane. Prazna ali poškodovana ne velja več za kopijo, datoteke, ki jih ni bilo mogoče prebrati, pa so navedene.
- **Obnovitev je vse ali nič:** kopija se najprej preveri, vaše shranjene igre pa se zamenjajo šele, ko so pripravljene vse datoteke. Poln disk vas ne pusti več s pol shranjene igre.
- **Pospravljanje:** pravkar narejena kopija vedno ostane, nepopolne kopije ne izrinejo več popolnih, dva računa Steam na enem računalniku pa ne več kopij drug drugega.
- **Izklop in selitev:** računalnik se uspava ali zaustavi šele, ko je igra, ki ste jo pravkar igrali, varnostno kopirana, in medtem ko se mapa varnostnih kopij seli drugam, nove kopije počakajo.
- **»Ustavi vse«** zdaj konča tudi varnostno kopijo, ki ste jo zagnali ročno, po igri, pri kateri je. Ustavljen pogled na vašo raven Steam se pol minute pozneje ne zažene več znova.
- **Želene cene:** podarjene igre se sporočijo, želja, nastavljena pred prvo ceno, obdrži vrednost, po menjavi države pa o ponudbah spet slišite. Dolgi seznami želja dobijo najnižjo ceno za vsako igro.
- **Raven Steam:** če je na Steamovi spletni strani prijavljen drug račun, se njegove karte ne mešajo več z vašo ravnjo.

- **Testi:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Popravljeno – Ustavljeno ostane ustavljeno
- **Čuvaj kart:** igre, ki ste jih ustavili ročno ali z »Ustavi vse«, zdaj zares počivajo, dokler ne pride več kart. Prej jih je čuvaj lahko takoj zagnal znova.
- **»Ustavi vse« in izhod** zdaj končata tudi preverjanje izgubljenih 100 % in branje plačanih cen. Prekinjen pogled se nadomesti pozneje, namesto da bi štel za opravljenega, sporočilo o roku za vračilo pa se ne izgubi več.
- **Menjava računa Steam:** plačane cene in odprte karte enega računa se v drugem ne pojavijo več, vaše stanje pri prijateljih pa se povrne, preden se Steam zapre.
- **Zaščita vračila:** če čuvaj kart po menjavi računa nadaljuje, še vedno pusti pri miru igre, ki jih lahko vrnete.
- **Pošteno sporočilo:** če je čuvaj kart katero igro izpustil, ne trdi več, da so zbrane vse karte.

- **Testi:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Popravljeno – Prodaja se ne prekine več
- **Prodaja inventarja:** medtem ko se vaše stvari dajejo v prodajo, računalnik ostane prižgan, posodobitve počakajo in izhod najprej vpraša. Preden menjate račun Steam, se prodaja pravilno konča.
- **Preostali čas prodaje:** stoji, medtem ko prodajo začasno ustavite ali morate najprej potrditi ponudbe. Prej je tekel naprej.
- **Skrite igre niso v sporočilih:** novice in izgubljenih 100 % jih ne omenjajo več, številke na gumbih pa se ujemajo s seznami.
- **Dosežki prijateljev:** prijatelji, ki skrivajo ure, se znova preberejo v celoti, zato se novi dosežki pokažejo. Prazen odgovor Steama ne šteje več za »brez dosežkov«.
- **Novice:** staro objavo je mogoče spet označiti kot neprebrano, tudi pri tisočih objavah.

- **Testi:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Popravljeno – Seznam sprememb spet kaže prava besedila
- **Po prehodu s stare 5.x:** okno seznama sprememb je kazalo besedila starejših različic, ki so nekoč imele isto številko. Program takšne ostanke zdaj opazi sam in naloži prava besedila. Zaradi starega zapisa tudi samodejne posodobitve ne ostanejo več izklopljene.
- **Opomba »prikazano v angleščini«** se zdaj pojavi samo pri različicah, kjer je kaj zares v angleščini.
- **Nov gumb »Izbriši in znova zgradi«** pod seznamom različic: izbriše samo shranjena besedila seznama sprememb in jih naloži znova. Nastavitve in časi igranja ostanejo nedotaknjeni, brez interneta pa stara besedila ostanejo.
- **Testi:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Dodano – Razširitev brskalnika: cena in najnižja cena na straneh trgovine
- **Cena in najnižja cena:** na strani igre, ki je še nimate, okvirček v trgovini pokaže današnjo ceno, najnižjo ceno doslej z njenim dnem in kako daleč sta si. Pri najnižji ceni pozeleni. Za to potrebujete lasten brezplačen ključ IsThereAnyDeal v nastavitvah cen v programu.
- **Brez ključa:** okvirček pokaže najnižjo ceno, ki jo je program videl sam, in od kdaj jo opazuje. Ne trdi, da je bila to najnižja doslej.
- **Nastavljivo:** izklopite v programu ali v razširitvi, pokažite tudi pri igrah, ki jih imate, in izberite, kako blizu najnižji ceni okvirček pozeleni.
- **Valute:** cene v zlotih, frankih, kanadskih dolarjih in mnogih drugih se zdaj prepoznajo kot takšne in ne veljajo več za evre ali ameriške dolarje.
- **Testi:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Popravljeno – Načrti časa igranja se ne zataknejo več
- **Bloki s »Kot pravi igralni seznam«:** če je bil cilj seznama cena na uro ali prehod igre, je blok čakal za vedno in nič se ni zagnalo. Zdaj teče, nastavitve pa kažejo ustrezne možnosti.
- **Nov cilj velja za vsako igro:** po zvišanju ur, menjavi načrta ali novem metu kocke so igre, ki so bile že končane, ostale »končane«. Zdaj nadaljujejo do novega cilja.
- **Starejše aplikacije za telefon in ukazna vrstica:** sprememba ur spremeni samo ure. Prej je blok lahko spremenila v drugo vrsto.
- **Brez okna (strežnik):** načrt s telefona s ceno kot ciljem zdaj svoje cene naloži takoj.
- **Računalo za dohitevanje:** sprejete so povezave Steam, v katerih je »=«.

- **Testi:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Varnost – Varnostne ugotovitve preverjene in vrzeli zaprte
- **Mape (Linux):** relativna pot v `XDG_CONFIG_HOME` ali `XDG_DATA_HOME` se zdaj prezre, kot določa standard. Prej so nastavitve in ključ lahko pristali v kateri koli mapi, iz katere je bil program zagnan.
- **Poti od zunaj:** mape iz sistemskih spremenljivk, mapa Steam in knjižnica Steam gredo zdaj skozi eno skupno preverjanje, ki sprejme samo polne poti. Vaši podatki ostanejo, kjer so.
- **Brskalnik za prijavo (Linux, macOS):** pred prijavo se zapre samo prijavni brskalnik, ki je ostal od tega programa. Prej je bil lahko zadet tudi drug program s podobno potjo v ukazu.
- **AppImage:** ukazna vrstica se sama znova zažene samo iz prave datoteke `.AppImage`.
- **Vtičnik za Steam Deck:** zaprti sta dve sporočeni vrzeli v orodju za gradnjo. Sam vtičnik je nespremenjen.

- **Testi:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Dodano – Enako veliki seznami v vseh načinih in samo cele vrstice
- **Ena velikost:** seznami časa igranja, dosežkov in brezplačnih paketov so zdaj natanko enako visoki, zato ob preklopu nič ne poskoči. Če želite, velja to za vse strani z velikim seznamom.
- **Povečava po korakih:** vsaka stopnja pokaže natanko eno vrstico več ali manj, vrstice pa zapolnijo seznam. Spodaj ni nobena vrstica več prerezana na pol, kakršno koli je že okno.
- **Vrstica za vrstico:** drsenje se vedno ustavi pri celi vrstici, zdaj tudi po vlečenju drsnika. Tudi konec seznama je cela vrstica.
- **Nastavljeno na enem mestu:** *Nastavitve → Videz → Velikost seznamov in cele vrstice*. Tam izberete tudi stalno število vrstic za vse načine, vrstice na stopnjo povečave in vrstice na premik koleščka.
- **Testi:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Spremenjeno – Lovec na mesta: mesta in ure na enem seznamu, kartice s številkami pa na vrhu
- **En seznam namesto dveh:** naslednja mesta in cilji v urah so na enem seznamu, razvrščeni po urah. Vsaka vrstica kaže mesto in ure drugo ob drugem. Pri cilju, kot je 20.000 h, vidite tudi, na katero mesto vodi (≈ = ocenjeno).
- **Lažje branje počez:** vsaka druga vrstica je osenčena, vrstica pod miško pa izstopa. *Nastavitve → Lovec na mesta → Senči seznam mest in ciljev* ponuja vrstice, stolpce, oboje ali nič.
- **Najprej pregled:** kartice z naslovi, skupnim časom igranja, vrednostjo računa in dosežki so zdaj nad Lovcem na mesta. To je mogoče izklopiti (*Nad Lovcem na mesta pokaži kartice s številkami*).
- **Boljša ocena:** hiter ali počasen vzpon ne popači več mest blizu prvih 100, vsaka vrstica pa uporablja tempo, prikazan nad seznamom.
- **Testi:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Dodano – Pomočnik za nastavitev: korak za korakom skozi najpomembnejše nastavitve
- **Ob prvem zagonu** vpraša po eno stvar naenkrat, v devetih kratkih korakih: jezik, račun Steam, čas igranja, videz, telefon, UI, slike in kaj naredi zapiranje okna. Dobri predlogi so že izbrani ali označeni s »priporočeno«.
- **Nič ni obvezno:** »Preskoči« ga kadar koli zapre, vse pa je mogoče pozneje spremeniti v nastavitvah. Kdor program že uporablja, ga ne zmoti. Kadar koli ga spet najdete v nastavitvah pod »Splošno«.
- **Arabščina:** krogci za izbiro so zdaj na desni, njihovo besedilo pa ni več odrezano.
- **Testi:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Spremenjeno – Upravljanje s telefonom: vse na eni jasni strani, z eno kodo QR
- **Trije koraki od zgoraj navzdol:** vklopite, izberite, kje želite telefon uporabljati, in ga seznanite. Takoj pod tem so seznanjeni telefoni. Vse redko je pospravljeno pod »Napredno«.
- **»Samo doma« ali »Doma in zdoma«:** Cloudflare ni več drug svet ob vašem omrežju Wi-Fi, ampak pride povrhu. Doma vse še naprej teče prek omrežja Wi-Fi.
- **Ena koda QR namesto dveh:** stran vedno pokaže tisto, ki ustreza vaši izbiri. Pri »Doma in zdoma« jo skenirate enkrat, potem telefon sam preklaplja med Wi-Fi in poštnim predalom.

## [2.8.8] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Spremenjeno – Lovec na mesta: preprosta odštevanja, drugi cilj in skupni čas v dnevih
- **Odštevanje brez ploščic:** čas do naslednjega cilja je zdaj zapisan kot skupni čas igranja, v eni preprosti vrstici: 3 dni · 21 h · 47 min · 49 s. Ves del je bolj strnjen.
- **Dva cilja hkrati:** ob naslednjem cilju teče drugo odštevanje do oddaljenega, 100.000 ur, če tega ne spremenite (*Nastavitve → Lovec na mesta → Drugi cilj ob njem, v urah*, 0 = izklopljeno). V ozkem oknu sta eno pod drugim.
- **Skupni čas v dnevih:** pod skupnim časom igranja piše »= skupaj 730,4 dne«. To je isti čas, samo pretvorjen, ničesar ni treba prišteti. Če želite, je razdeljen na dni, ure, minute in sekunde ali izklopljen (*Pod skupnim časom igranja ga pretvori v dni*).
- **Testi:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Dodano – Razširitev brskalnika, ki na Steamovih straneh pokaže, kako daleč je igra tukaj
- **Okvirček na strani igre:** v trgovini, v skupnosti in pri zbirateljskih kartah vidite ure, cilj, dosežke in ali igra teče. En klik jo zažene ali ustavi. Če je na vašem brezplačnem seznamu, okvirček to pove.
- **Majhni znaki na slikah:** v iskanju, na seznamih in na začetni strani vsaka igra iz vaše knjižnice nosi svoje ure. ▶ = teče, ✓ = cilj dosežen.
- **Ikona v brskalniku:** pokaže, koliko iger teče. Kliknite jo, da jih vidite, ustavite posamezne ter zaženete ali ustavite čas igranja.
- **Kako do nje:** Nastavitve → Razširitev brskalnika → »Nastavi razširitev« pokaže tri korake. Deluje v brskalnikih Chrome, Edge, Brave, Opera, Vivaldi in Firefox. Razširitve še ni v trgovinah brskalnikov, zato jo naložite iz mape; po posodobitvi programa se obnovi sama. Firefox jo ob zapiranju pozabi.
- **Zasebno:** pogovarja se samo s programom na istem računalniku, z lastnim ključem. Ne vidi ne gesel ne vaše prijave v Steam in ne more odklepati dosežkov. Če želite, sme samo gledati.
- **Testi:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Popravljeno – Namestitev ne obupa več zaradi programa, ki se je že končal
- **Ostanki namestitve ne ustavijo:** Windows včasih končan program obdrži na seznamu do naslednjega ponovnega zagona. Namestitev ga je poskusila zapreti, ni mogla in se je ustavila, ne da bi kaj spremenila. Zdaj opazi, da se je program končal, in nadaljuje.
- **Neuspeh je videti kot neuspeh:** zadnja stran zdaj pokaže križec, napiše »Ni uspelo« namesto »Končano« ter pove razlog in kaj storiti.
- **Krajša imena datotek:** prenosi nimajo več »Python-Tkinter« v imenu. Obdržita ga samo datoteki posodobitev, ker ga starejše različice iščejo. Stran izdaje ju pokaže brez njega.
- **Nove namestitve** gredo v mapo »Steam Idle Automation«. Obstoječe ostanejo, kjer so.
- **Testi:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Popravljeno – En vnos v opravilni vrstici in meniju Start sistema Windows
- **Nič več ostankov v nastavitvah opravilne vrstice:** vnosi, kot je »SteamIdleAutomation.exe.sia-old7«, so odstranjeni. Nastali so ob posodobitvah starega okna. Vnosi drugih programov ostanejo nedotaknjeni.
- **Ikona ostane vklopljena:** če ste jo vklopili v nastavitvah opravilne vrstice in Windows to pozabi, jo program vklopi znova. Če jo izklopite, ostane izklopljena. Nova nastavitev: »Ikona naj ostane vklopljena v nastavitvah opravilne vrstice«.
- **Ena bližnjica z imenom »Steam Idle Automation«:** nič več »Python/Tkinter« v meniju Start, na namizju in pod »Nameščene aplikacije«. Nameščene kopije se preimenujejo same. Odstranite jih prek »Nameščene aplikacije«.
- **Testi:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Popravljeno – Način samouničenja na Macu
- **Pomnilnik Maca je spet tu:** rdeče opozorilo in dnevnik zdaj tudi na Macu kažeta prost in skupni pomnilnik ter obremenitev procesorja. Prej je bila tam samo črtica, meja »Zasilna zavora« pa ni nikoli začela veljati.
- **Po sesutju:** aplikacija zdaj tudi na Macu opazi, ali se je znova zagnal ves računalnik ali pa se je sesula samo aplikacija.
- **Testi:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Dodano – Steam Replay v pregledu leta
- **Šesta stran, »Steam Replay«:** pregled leta zdaj pokaže tudi, kar je preštel Steam sam: ure, igre, dosežke, zaporedne dni, ure na mesec in največ igrane igre, ob tem, kar je zabeležila aplikacija.
- **Nič ocenjenega:** Steam šteje od 1. januarja do 14. decembra na vseh vaših napravah, aplikacija samo tisto, kar je zagnala na tem računalniku. Stran to pove. Če Steam ne da številk, izveste zakaj, gumb pa Replay odpre na Steamovi lastni strani.
- **Poštena opomba:** branje je bilo preizkušeno s pravimi javnimi pregledi Replay. Zasebni Replay potrebuje vašo prijavo v Steam ali vaš spletni ključ API; to je bilo doslej preizkušeno samo s posnemanim Steamom.
- **Testi:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Popravljeno – Napačni naslovi v nastavitvah
- **Prava imena so nazaj:** »Seznanjeni telefoni« se je imenovalo »Zgodovina cen«, »Prijava v Steam s telefonom« pa »Igralni seznami«, vsako z napačno razlago. Dva dela aplikacije sta za različni besedili uporabljala isto notranje ime.
- **Ne more se ponoviti:** nov test najde notranja imena, uporabljena dvakrat.
- **Način samouničenja:** ko zaprete rdeče opozorilo, se njegov ključ za zagon takoj zavrže. Doslej je veljal, dokler okno ni zbledelo.
- **Testi:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Dodano – Odvečne zbirateljske karte menjajte s prijatelji
- **»Menjava kart« v inventarju:** aplikacija vaše odvečne karte primerja z javnimi inventarji prijateljev in našteje menjave ena za ena, vedno iste igre in iste vrste. Druge ljudi lahko dodate z njihovo povezavo za menjavo.
- **Samo gleda:** aplikacija ponudbe nikoli ne pošlje, sprejme ali potrdi. Pokaže natančen seznam in v brskalniku odpre Steamovo stran za menjavo; ponudbo sestavite, pošljete in potrdite sami. Sporočilo za klepet je pripravljeno za kopiranje.
- **»Menjaj karte« v nastavitvah:** kaj sme dobiti vsak, koliko izvodov ostane, bleščeče karte, končane značke, cenovna meja, izpuščene igre in premor med dvema inventarjema. V ozkem oknu inventar zdaj namesto odrezanih zavihkov pokaže seznam.
- **Testi:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Popravljeno – Redko sesutje ob odpiranju ali zapiranju okna
- **Pomnilnik se vedno pospravi na pravem mestu:** od 2.2.8 pomnilnik, dokler je okno odprto, pospravlja samo nit, ki riše okno. Med zagonom in zapiranjem je to še vedno lahko naredila druga nit in razstavila okno, ki ni njeno. Zdaj pravilo velja od prvega okna do samega konca.
- **Zakaj je to pomembno za posodobitve:** medtem ko se stara različica zapira, predaja delo novi. Sesutje v tistem trenutku bi predajo lahko ustavilo.
- **Testi:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Dodano – Seznam opazovanih s cenovnim alarmom za tržnico Steam
- **»Seznam opazovanih« v inventarju:** predmete dodate z desnim klikom, iz svojega inventarja ali s celotne tržnice, ali s povezavo strani na tržnici. Za vsakega izberete najnižjo in najvišjo želeno ceno, rast ali padec v odstotkih, obdobje in lasten interval.
- **Samo pove:** alarm nikoli ničesar ne kupi ali proda in Steam vpraša brez vaše prijave. Zazvoni enkrat, je spet pripravljen, ko se cena vrne, in pride na računalnik in telefon. V tihih urah počaka, da minejo.
- **»Cenovni alarm« v nastavitvah:** kako pogosto preverja, katera cena šteje, koliko zaporednih preverjanj je potrebnih, opomniki, tihe ure in premor med dvema vprašanjema. Pri veliki obremenitvi se upočasni sam.
- **Testi:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Nabori dosežkov s cilji
- **Zavihek »Nabori«:** desni klik na igro → dosežki → »Nabori«. Vsaka posodobitev, DLC ali razred, ki ga Steam vodi kot nabor, dobi svojo vrstico s trakom, s tem, kaj še manjka, in s tem, kaj je nedosegljivo.
- **Cilj za vsak nabor:** 50 %, navadno število ali 0, da nabor pustite pri miru. »Odkleni do cilja« odklene natanko toliko, privzeto najprej najpogostejše.
- **Tek se tega drži:** ko je vsak nabor pri svojem cilju, je igra odkljukana in njeno mesto dobi naslednja. Nov cilj jo odpre znova.
- **Tudi ročno:** dosežki manjkajočega DLC-ja in arhivirani so označeni s 🧩 in izpuščeni, ko odklepate sami, kot je tek počel že prej.
- **Pošten rezultat:** program po shranjevanju pogleda še enkrat in pove, koliko jih je Steam izpustil, zavrnil ali vzel nazaj.
- **Testi:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Dodano – Shranjene igre za igre, ki niso iz Steama, varnejše shranjevanje v registru
- **Igre, ki niso iz Steama:** zavihek *Shranjene igre* zdaj najde tudi shranjene igre tistih, ki ste jih v Steam dodali sami, in iger v mapah, ki jih navedete. Poišče jih v podatkovni zbirki Ludusavi (približno 2.700 iger, ki jih ni v Steamu, in tiste, ki so tudi drugje).
- **Lastne igre:** za vse, česar ne pozna noben seznam, vpišite ime in izberite mape ali datoteke. Varnostno kopiranje in obnovitev delujeta kot pri vsaki drugi igri. Celi pogoni in mape, kot so Dokumenti, so zavrnjeni.
- **Varna obnovitev shranjenih iger v registru:** pred obnovitvijo se zdaj varnostno kopirajo tudi trenutni ključi registra, vprašanje pa jih našteje. Zapišejo se samo ključi, ki jih zbirka pripisuje tej igri; vse drugo v kopiji ostane zunaj. Če je kakšen del kopije pokvarjen, se ne spremeni prav nič.
- **Nič več polovičnih vrednosti:** igre Unity nekatera števila hranijo v nenavadni obliki, ki so jo kopije prej prerezale na pol. Zdaj se ohranijo bajt za bajtom. Nove možnosti: tudi ključi za vse uporabnike, obdržati novejše vrednosti ali obnoviti natančno, omejitev velikosti. Shranjene igre v registru pri igrah, ki v Linuxu tečejo prek Protona, še niso zajete.
- **Testi:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Popravljeno – Okno je obstalo, čeprav je bilo zaposleno samo ozadje
- **Brezplačni paketi:** stran je Steamov dolgi seznam paketov vedno znova brala kar v oknu. Zdaj se to zgodi v ozadju in samo, ko je Steam seznam spremenil.
- **Inventar in statistika:** cene po pristojbinah se izračunajo enkrat na ceno namesto enkrat na vrstico. Statistika se šteje zunaj okna.
- **Med posodobitvijo se ne izgubi nobena igra:** če je Windows ali čistilno orodje izpraznilo začasno mapo, posameznih iger ni bilo mogoče predati novi različici. Mapa se zdaj preprosto ustvari znova.
- **Dnevnik imenuje krivca:** če okno več kot 1,5 sekunde ne odgovori, dnevnik zapiše tudi, kateri drug del programa je bil zaposlen.
- **Testi:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Popravljeno – »19 še ni naloženih«, čeprav je bilo vse tu
- **Pravilno prešteto:** paketi iz toka v živo in brezplačni DLC-ji so bili na seznamu, ne pa v številu *naloženih*. Zato je stran prosila za pakete, ki jih ne bi mogel naložiti noben klik. Zdaj šteje vse na seznamu, manjka pa kaj samo, dokler iskanje zares ni končano.
- ***Naloži VSE* odgovori:** medtem ko so se paketi dodajali ali je program čakal na Steam, klik ni pokazal prav ničesar. Zdaj rezultat pove kratko sporočilo.
- **Testi:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Novo – Vsaka igra s seboj prinese svoje brezplačne DLC-je
- **Najprej igra, takoj za njo DLC-ji:** vsakič, ko je igra dodana, program Steam vpraša, kateri njeni DLC-ji so brezplačni, in jih postavi na naslednja mesta. Osnovna igra je tako že tu in »potrebuje osnovno igro« se jim ne zgodi več.
- **Igre, ki jih že imate:** pregledajo se v ozadju in znova po 14 dneh. Najdeno je na seznamu s številom dosežkov. Kar stane denar, odpade.
- **Brezplačno, a samo prek Steama:** nekateri brezplačni DLC-ji na spletu nimajo paketa, zato jih lahko doda samo Steam. Seznam jih hrani pod *Preskočeno*, desni klik jih odpre v Steamu, na željo pa program to naredi sam.
- **Vaša izbira:** devet možnosti v novem okvirju *Brezplačni DLC-ji vaših iger*: katere igre, kaj gre na začetek, kaj se doda brez *Zaženi*, sporočila in kako pogosto pogledati znova.
- **Testi:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Popravljeno – Obtičalo pri 244 od 1001: ostalo pripada DLC-ju
- **Tek gre naprej:** Steam ne odklene dosežkov DLC-ja, ki ni na vašem računu, program pa je vseeno potrkal pri vsakem. Zdaj Steam vpraša najprej, jih izpusti, igro odkljuka, ko je vse drugo opravljeno, in njeno mesto da naslednji. Izpuščeni so tudi dosežki, ki jih je razvijalec arhiviral.
- **»Manjkajoči DLC-ji«:** gumb nad seznamom dosežkov pokaže vsak takšen DLC z igro, številom dosežkov in ceno. Brezplačen se z enim klikom odpre v Steamu; program sam nikoli ničesar ne kupi ali doda.
- **Vrne se samo:** ko je DLC na računu, 10 minut po tem, ko ste ga odprli v Steamu, ali po 7 dneh je igra spet odprta. Vse to je mogoče prilagoditi ali izklopiti.
- **Brez premora po zavrnitvi:** če Steam dosežek zavrne, program pred naslednjim ne čaka več.
- **Testi:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Dodano – Zgodovina cen vse tržnice
- **»Zgodovina cen vse tržnice« (privzeto izklopljeno):** naloži, koliko je vsak od približno 460.000 predmetov stal, odkar obstaja: najprej vaši, počasi in brez vaše prijave. To traja približno šest do sedem tednov delovanja in zavzame približno pol gigabajta; program oboje izračuna pred začetkom. Nadaljuje po vsakem ponovnem zagonu, mogoče ga je začasno ustaviti in počaka, medtem ko se nalaga vaš inventar ali seznam tržnice. Obseg, vrstni red, obdobje, tempo in velikost so možnosti.
- **»Kako pogosto posodabljati«:** vaši predmeti (vsak dan) in vsa tržnica (vsakih 7 dni, prej 30) imajo zdaj vsak svoj interval, od dnevnega do letnega ali samo ročno. Preden se vsa tržnica začne nalagati vsak dan, vas program opozori s številkami: približno 14 GB prenosov na mesec.
- **Enkrat naloženo, zastonj nadaljevano:** potem vsaka posodobitev seznama tržnice doda novo ceno. Pogled tržnice ima stolpec za 30 dni, graf pa se odpre, ne da bi znova vprašal Steam.
- **Testi:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Spremenjeno – Vse nastavitve predpomnilnika na enem mestu
- **Vse pod Nastavitve → »Predpomnilnik in katalog Steam«:** možnosti za inventar, zgodovino, tržne cene, pakete iger, ProtonDB, čas prehoda, deleže dosežkov, družino, lestvice, pinge in slike so bile raztresene po drugih straneh in oknih. Preselile so se sem, razvrščene po temah; vse vaše vrednosti ostanejo, kot so bile.
- **Hitro najdeno:** gumbi na vrhu skočijo na vsako temo. »Išči po nastavitvah« najde tudi zgodovino vaših predmetov, zadetek pa vodi naravnost na svoje mesto.
- **Zgodovino je lažje naložiti:** ob njenih možnostih so gumbi, da jo odprete, zdaj preberete inventar in naložite zgodovine cen. Na starih mestih ostane gumb, ki vodi do nastavitev predpomnilnika.
- **Testi:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Popravljeno – Zamrznitve med nalaganjem inventarja
- **Nič več zastojev:** pri velikem inventarju je okno med nalaganjem cen ali zgodovin cen lahko vedno znova obstalo za nekaj sekund. Polnjenje seznama je v naši meritvi s 1.137 vrsticami zdaj približno 14-krat hitrejše, medtem ko je odprta druga stran, pa se ne računa nič.
- **Tržnica Steam pove, zakaj čaka:** medtem ko vaš inventar sprašuje Steam, počiva, a je kazala samo »Poizvedba pri Steamu, katere igre imajo tržnico«. Zdaj pove, da čaka in da ni nič izgubljeno.
- **Po ponovnem zagonu takoj naprej:** takoj nadaljuje na shranjenem mestu, ne da bi znova vprašala za seznam iger.
- **Testi:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Jasnejše nastavitve:** »Vse samodejno naloži znova« se za tržnico Steam in za komplete zdaj imenuje »Posodabljaj samodejno«. Posodobitev tam ničesar ne izbriše. Tudi »Predmeti 1 iger« je preteklost. Kartica tržnice poleg tega pove, katero igro ravno bere: začne s samim Steamom.
- **Testi:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Dodano – Dnevnik sprememb za inventar
- **Vsak predmet ima zgodovino (privzeto izklopljeno):** ko jo vklopite, vsako branje inventarja z datumom in uro zapiše, kaj je novo, izginilo, česa je več ali manj, kaj je dražje ali cenejše. Igra, katere inventarja Steam ne izda, ne šteje za izginulo. Časa pred vklopom ni mogoče nadoknaditi.
- **»Zgodovina«:** nov pogled našteje vse spremembe; »Kaj je bilo tu na določen dan« pokaže, kaj ste imeli na kateri koli dan in koliko je bilo takrat vredno. Predmet kliknite z desno tipko in izberite »Število in cena skozi čas« za njegov graf, seznam in izvoz CSV.
- **Kako dolgo, izberete vi:** 3, 7, 14 ali 30 dni, 3 ali 6 mesecev, 1 leto, vse ali lastno število dni; za vse predmete ali za posameznega. Krajše obdobje vpraša, preden izbriše starejše vnose. Inventar se lahko sam prebere vsakih 24 ur, zato se noben dan ne izpusti.
- **Grafi** cen in vrednosti zdaj ponujajo tudi 3, 7 in 14 dni ter 6 mesecev.

### Popravljeno – Redko sesutje
- **Iskanje zastoja je lahko povzročilo sesutje:** od v2.3.9 dnevnik zapiše, kje je okno obtičalo. Pogled tja je lahko na pol izrisan del okna predolgo ohranil pri življenju in program se je lahko sesul. Zdaj samo še bere zraven.
- **Testi:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Popravljeno – Okno je čakalo na predpomnilnik
- **Seznam sprememb brez premora:** ves čas je bil v predpomnilniku, a je moralo odpiranje čakati, da je drug del programa shranil velik seznam, kar je kmalu po zagonu lahko trajalo nekaj sekund. Zdaj se bere zunaj okna.
- **Branje ne stoji več v vrsti za shranjevanjem:** to velja za vsak seznam v predpomnilniku, na primer cene, pakete in knjižnico.
- **Dnevnik pove, kje se je zataknilo:** če okno več kot 1,5 sekunde ne odgovori, dnevnik zapiše, kaj je ravno počelo.
- **Testi:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Dodano – Inventar si zapomni vse
- **Vsebina in cene ostanejo:** stran Inventar se takoj odpre s tem, kar je vedela nazadnje, tudi brez povezave ali brez prijave. Stare cene posivijo, namesto da bi izginile. Po stari ceni se nikoli nič ne proda; Steam je prej vedno vprašan znova.
- **»Zgodovina cen«:** predmet kliknite z desno tipko za graf s prodanimi kosi, 30-dnevnim stolpcem trenda in izvozom CSV. »Vrednost skozi čas« pokaže, koliko je bil vaš inventar vreden dan za dnem.
- **»Vsa tržnica« (privzeto izklopljeno):** v predpomnilnik da približno 460.000 predmetov s ceno in ponudbami, da jih je mogoče iskati. Sprašuje počasi in brez vaše prijave, si zapomni mesto in jo je mogoče začasno ustaviti. Vse meje so možnosti.
- **Testi:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Popravljeno – Najdeno v dnevniku iz vsakdanje rabe
- **Zasedena datoteka ne velja več za poškodovano:** ko je protivirusni program ali program za sinhronizacijo za trenutek držal datoteko nastavitev, je program posegel po starejši varnostni kopiji. Zdaj malo počaka in datoteko prebere znova.
- **Igre, ki jih Steam zavrne:** brez licence na vašem računu so v vsakem teku spodletele kot napaka. Če Steam eno zavrne dvakrat, čeprav je povezan, je zdaj nekaj časa izpuščena, pozneje pa je vprašan znova.
- **Inventar in tržnica:** če skupnost Steam ne pozna vaše prijave, stran inventarja zdaj pokaže gumb, ki vas popelje do nje. Program poleg tega ne čaka več vedno znova do 20 sekund.
- **Pomočnik za dogodke:** po zadnji igri iz vrste da Steamu malo časa, da doda predmet razprodaje, preden za ta dan konča.
- **Testi:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Spremenjeno – Samo še eno okno
- **Klasičnega okna ni več:** narisano je bilo s Tkinterjem, ki je zatikal. Kdor ga je uporabljal, po posodobitvi brez truda dobi novo okno (Qt); nastavitve in tekoče igre ostanejo. Nazaj lahko greste s starejšimi različicami v oknu za posodobitev ali s poslovilno izdajo.
- **Zdaj tudi v novem oknu:** gumb za brezplačni ključ IsThereAnyDeal, »32/32 polno« na vrhu, opozorilo, ko ima ključ API napačno dolžino, sporočilo, ko shranjevanje spodleti, in več vrstic v dnevniku.
- **Redko sesutje takoj po zagonu:** pomnilnik se zdaj pospravlja samo v niti, ki riše okno, nikoli sredi risanja. To je bil najverjetnejši vzrok.
- **Testi:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Popravljeno – Iskanje paketov
- **Stari paketi izginejo:** ko je bil katalog paketov prvič popoln, je iskanje paketov lahko še naprej kazalo zastarele pakete. Zdaj izginejo takoj.
- **Testi:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Popravljeno
- **Nastavitve v novem oknu:** možnosti pod zloženim blokom *Napredno* so izginile skupaj z njim, na primer tabela predpomnilnikov. Spet so vidne.

- **Testi:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Dodano – Filtrirajte seznam časa igranja
- **Zavihki nad seznamom časa igranja:** *Vse*, *Odprto*, *Končano* in *Preskočeno*, vsak s številom iger, enako kot pri dosežkih in brezplačnih paketih. V klasičnem in novem oknu.
- **Vedno v živo:** igra, ki doseže cilj, se sama premakne iz *Odprto* v *Končano*. Izbrani vrstni red ostane, čas igranja in dosežki pa si zapomnijo vsak svoj zavihek.
- **Testi:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Dodano – Osvetlitev računalnika v barvah okna
- **Sodelujejo tipkovnica, miška, ventilatorji in pomnilnik:** kažejo iste premikajoče se barve kot tekoča luč okna, v istem taktu. Počasen komet drsi od lučke do lučke, namesto da bi skakal.
- **Dve poti, ničesar ni treba namestiti:** prek OpenRGB, če ga že uporabljate (tam vklopite »SDK Server«), sicer prek Windows Dynamic Lighting, ki deluje samo, ko je okno v ospredju.
- **Stara osvetlitev se vrne:** ko jo izklopite, ko se program zapre in, po sesutju, ob naslednjem zagonu. Barve se nikoli ne zapišejo v pomnilnik naprav.
- **Privzeto izklopljeno, z veliko možnostmi:** učinek, barve, smer, hitrost, svetlost, ena luč skozi vse naprave ali cel krog na vsaki, samo medtem ko igre tečejo, in kljukica za vsako napravo. V obeh oknih.
- Poskusno: s pravimi napravami RGB še ni preizkušeno. Če vam deluje ali ne, nam to povejte v prijavi na GitHubu.
- **Testi:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Izboljšano – Novo okno teče gladko
- **Videzi in strani:** nov videz okna ne zamrzne več. Kar vidite, se spremeni takoj, ostalo sledi. Strani in meniji se odprejo brez počasne animacije, velike skupine nastavitev pa se gradijo postopoma.
- **Tekoča luč:** počasen komet zdaj drsi enakomerno, namesto da bi se premikal sunkovito.
- **Seznami:** vse tekoče igre so zelene. Klik na prazen prostor počisti oznako, oznaka pa ostane na svoji igri, ko se seznam podaljša ali skrajša. Enter odpre označeno igro, meni igre pove, kdaj manjka licenca, kopiranje AppID pa je potrjeno.
- **Testi:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Izboljšano – Najprej okno, vse drugo pozneje
- **Okno po zagonu ne obvisi več:** skrita stran nastavitev se je prej postavila ob vsakem zagonu in okno blokirala, dokler se je brala knjižnica. Zdaj se to zgodi, ko stran odprete. V testu z 8-sekundno knjižnico je najdaljši zastoj padel z 8 sekund na pol sekunde (Linux).
- **Eno za drugim:** najprej pridejo tekoče igre in pregled. Prijava v Steam, katalog Steam in preverjanje profila sledijo drug za drugim. Knjižnica poleg tega ne čaka več do 20 sekund na nevidni brskalnik, ki obnavlja prijavo. Izberete lahko *Vse naenkrat* in premore nastavite pod »Splošno« (novo okno) ali »Dodatki« (klasično okno).
- **Popravljeno – zagon tik pred posodobitvijo se je izgubil:** če ste pritisnili Zaženi in se je program zaradi posodobitve znova zagnal, medtem ko se je knjižnica še brala, nova različica o tem ni vedela nič. Zdaj tek zažene. Po posodobitvi se knjižnica prebere enkrat namesto dvakrat.
- **Popravljeno – zaprto okno se zdaj zares konča:** na enem računalniku je program klasičnega okna po zaprtju nevidno ostal in ure dolgo zasedal 2 GB. Zdaj se konča takoj po shranjevanju, kot novo okno.
- **Testi:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Izboljšano – Četrtina pomnilnika
- **Veliko manj RAM-a:** s celotnim katalogom Steam (317.000 aplikacij) je okno potrebovalo 1.393 MB, zdaj 331 MB (izmerjeno v Linuxu).
- **Izbirate vi:** pod »Predpomnilnik in katalog Steam« so *Samodejno*, *Vse v RAM-u* in *Samo aktivni del* (210 MB v istem testu). *Samodejno* vse obdrži od 24 GB vgrajenega RAM-a naprej; mejo in število aplikacij, ki ostanejo, je mogoče nastaviti. Pri *Samo aktivni del* iskanje po trgovini s filtri traja nekaj sekund.
- **Lažji procesi iger:** majhen proces vsake igre ne naloži več nastavitev. Pri 32 igrah hkrati se to pozna.
- **Testi:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Popravljeno
- **Novo okno in strežniški način:** odgovor »Da« na vprašanje, ali končati tekoči strežniški način, je samo trdil, da se je končal. Zdaj se zares konča.

## [2.0.1] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Popravljeno – Qt
- **Novo okno (Qt) veliko redkeje obvisi:** delo v ozadju se zdaj umakne, medtem ko se okno riše.
- **Testi:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Dodano – Pregled leta
- **Osebni spis vašega računalnika:** gumb *Pregled leta* na strani statistike odpre spis s petimi stranmi: Evidenca časa, Izmene, Naloge, Priznanja, Priporočilo. Vsako stran je mogoče shraniti kot sliko.
- **Samo dokazano:** šteje zabeležene teke in čase odklepanja iz Steama, ničesar ne ocenjuje in pove, od katerega dne obstajajo podatki. Ob prvem zagonu starejše teke prebere iz lastnega dnevnika programa. Pri več računih Steam to izpusti, ker dnevnik ne pove, čigav tek je bil.
- **Šest možnosti:** na primer število iger na seznamu, skrivanje imen iger ali preprosti stavki namesto pomežika.
- **Testi:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Popravljeno – Seznam predpomnilnikov
- Klik na *Imena oznak* ali *Imena in različice v Delavnici* na seznamu predpomnilnikov spet pokaže, čemu predpomnilnik služi, namesto ničesar.
- **Testi:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Popravljeno – Okno ostane na svojem zaslonu
- **Po posodobitvi v pomanjšanem stanju:** na glavnem zaslonu se je potem lahko odprlo majhno okno. Zdaj je postavljeno na svoje mesto, preden je pomanjšano.
- **Premaknjeno ali skrito:** povečano okno, ki ste ga s tipkami Win + Shift + puščica premaknili na drug zaslon, se naslednjič odpre tam, okno, skrito ob uri, pa obdrži zadnje mesto.
- **Testi:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Popravljeno – Čas igranja se šteje enkrat
- **Po ustavitvi ali premoru:** tek se ne prišteje več uram, ki jih je Steam že posodobil. Prej so takšne igre veljale za končane in so bile ob naslednjem zagonu izpuščene, dokler se program ni znova zagnal.
- **Testi:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Spremenjeno – Urejeno novo okno s povečavo
- **Vsako opravilo ima svoj vnos v meniju:** *Čas igranja*, *Dosežki* in *Brezplačni paketi* so zdaj drug ob drugem, razvrščeni pod *Idlanje*, *Igre* in *Rezultati*. Meni kaže imena in koliko iger teče.
- **Preklop je preklop:** klik na *Dosežki* starega seznama časa igranja ne pusti več na zaslonu, medtem ko je program zaposlen. Iskalna polja so spet nad svojimi stolpci.
- **Povečava:** sezname povečate ali pomanjšate z gumbi ob iskanju, Ctrl + koleščkom miške ali Ctrl + in Ctrl − (70–250 %). Povečati je mogoče tudi celo okno (80–200 %, po ponovnem zagonu).
- **Nastavitve kot v Windows:** strnjene, na sredini in razvrščene v pet področij, namesto raztegnjene čez ves zaslon. Posodobitve imajo svojo stran.
- **Testi:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Novo – Številke vrstic na vsakem seznamu iger
- **Številke čisto na levi:** seznama *Čas igranja* in *Dosežki* zdaj štejeta vrstice, kot so jih že brezplačni paketi: navadne številke, ki med drsenjem pokažejo, katero mesto seznama gledate. Po vsakem novem vrstnem redu, zavihku ali iskanju se spet začnejo z 1.
- **Samo za orientacijo:** številke ničesar ne razvrščajo; vrstni red še vedno prihaja iz menija. Klik na »#« ne spremeni ničesar, iskalnega polja nad njim v brezplačnih paketih, ki ni bilo za nobeno rabo, pa ni več.
- **Mogoče izklopiti:** nova možnost v nastavitvah obeh oken, shranjena kot `row_numbers` v `config.json`.
- **Testi:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

- **Testi:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Popravljeno – Novo okno je tekoče in kaže svoje sezname
- **Filtri spet kažejo svoje igre:** *Odprto*, *Končano* in drugi filtri pri dosežkih so ob kliku ostali prazni. Enako napako so imeli *Brezplačni paketi*, upravljanje prostora in tržnica. Menjava zdaj traja nekaj stotink sekunde.
- **Drsenje na novo:** eno samo drsenje, ki koleščku sledi takoj in nikoli ne traja dlje, ko je program zaposlen. Gladko drsijo tudi sledilne ploščice in prosto vrteči se koleščki. Vrstice se narišejo enkrat in potem samo premikajo.
- **Slike so tam pred vami:** shranjene slike celotne knjižnice se po zagonu preberejo v pomnilnik. Manjkajoče se tiho pridobijo iz Steama.
- **Čas igranja in dosežki preklopijo takoj,** počasen odgovor Steama po neuspeli igri pa okna ne zadržuje več.
- **Nastavljivo:** občutek drsenja, narisane vrstice, branje vnaprej, nalaganje vnaprej in pomnilnik za slike (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` v `config.json`).
- **Testi:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Popravljeno – Majhna okna
- **Novo okno:** v ozkem oknu se vrste gumbov nadaljujejo v drugi vrstici, plošča s filtri se zloži, imena iger pa ostanejo berljiva, namesto da bi se skrčila na tri črke.
- **Klasično okno:** vrstica stanja na dnu in gumbi uvoza SteamDB so bili izrinjeni iz slike in so spet vidni. Vrste gumbov se nadaljujejo v drugi vrstici, filtri *Brezplačnih paketov* pa se v nizkem oknu zložijo v eno vrstico (klik na naslov jih odpre).
- **Ukazna vrstica in strežnik:** spremenjene nastavitve družine in ciljev se opazijo tudi, medtem ko se knjižnica nalaga.
- **Testi:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Spremenjeno – Novo okno (Qt)
- **Tekoče in sodobno:** program se odpre z novim oknom. Seznami gladko drsijo in se ustavijo pri celih vrsticah, v Windows, macOS in Linuxu pa je videti enako. Preselile so se vse strani in vse možnosti.
- **Videzi in tekoča luč:** pripravljeni videzi ali lastne barve in barvna luč, ki teče okoli okna, kartic ali tabele. Vse je nastavljivo in ga je mogoče izklopiti.
- **Brez grafičnega prekrivanja:** okno riše brez Direct3D in OpenGL, zato se MSI Afterburner in RivaTuner vanj ne vmešavata.
- **Klasično okno za zdaj ostane:** *Klasično okno* spodaj levo program znova zažene z njim, *Novo okno (Qt)* v njegovih nastavitvah pa vodi nazaj. Tekoče igre tečejo naprej.
- **Dobro je vedeti:** prenos je večji, ker je priložen Qt. Kjer se novo okno ne more odpreti (na primer v macOS pred 14), se samo odpre klasično.
- **Popravljeno – po premoru:** če se je program začasno ustavil, ker ste igrali, ker je bila v uporabi druga naprava ali ker je tako rekel urnik, so se začasno ustavljene igre takoj po ponovnem zagonu spet končale in izpadle iz teka. Zdaj nadaljujejo.
- **Testi:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Popravljeno – Ponovni zagon po posodobitvi
- **Okno je uporabno takoj:** katalog trgovine in cenik se bereta v ozadju. Prej je program po zagonu lahko približno deset sekund kazal »se ne odziva«.
- **Tekoče igre niso več prikazane kot ustavljene:** dokler jih nova različica ne prevzame, piše »se prevzema«. *Zaženi* ostane toliko časa zaklenjen, zato nobena igra ne teče dvakrat.
- **Pravi zaslon:** povečano okno se odpre na zaslonu, na katerem je bilo, ne na glavnem.
- **Testi:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Dodano – Ukazna vrstica in strežniški način
- **Tipkajte namesto klikanja:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` in drugi ukazi upravljajo tekoči program, z `--json` in izhodnimi kodami za skripte.
- **Strežniški način:** `steam-idle serve` teče brez okna, z enakimi nastavitvami, urniki, premori, upravljanjem s telefonom in dostopom za UI. Počaka na Steam, se začasno ustavi, ko Steama ni, in se čisto konča.
- **Slika Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` s Steamom in oknom brskalnika za prijavo. Prijavite se sami. Prijava in idlanje v vsebniku še nista preizkušena s pravim računom.
- **Nastavljivo:** nova skupina nastavitev *Ukazna vrstica in strežniški način* (`cli_*`, `server_*` v `config.json`). Dosežki vsakič potrebujejo `--yes`.
- **Testi:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Popravljeno – Kolešček miške je drsel v dveh oknih hkrati
- **Drsi samo okno pod miško:** pri odprtem zavihku *Nastavitve* je vrtenje koleščka v drugem oknu (shranjene igre, dosežki, seznami, katero koli pogovorno okno) premikalo tudi stran nastavitev za njim. Stran nastavitev je poslušala vsak dogodek koleščka v vsem programu. Zdaj drsi samo, ko je miška nad samo stranjo; besedilno polje ali seznam na strani, ki še lahko drsi, kolešček obdrži, spustni seznam ali številsko polje pa strani ne premika več, medtem ko se spreminja njuna vrednost.
- **Testi:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Popravljeno – Okno je zamrznilo pri »Preveri posodobitve«
- **Nič več zamrznitve:** kadar Windows programu ne dovoli pisati v lastno mapo (običajno pri namestitvi za vse uporabnike v Program Files), je *Preveri posodobitve* – in samodejno preverjanje vsakih 6 ur – zamrznilo celo okno, takoj ko je bila najdena nova različica. Idlane igre so v ozadju tekle naprej, dokler program ni bil zaprt. Vzrok je bil test zapisovanja pri vgrajenem posodabljanju: Windows odgovori »access denied«, Pythonova funkcija za začasne datoteke pa to razume kot »to ime je zasedeno« in poskusi naslednje – do približno dve milijardi krat. Test zdaj zapiše eno preprosto poskusno datoteko in odgovori takoj.
- **Pomembno za 1.3.8–1.4.3:** 1.4.4 enkrat namestite z `…-Windows-Setup.exe` s strani izdaje; okno za posodobitev stare različice bi spet zamrznilo.
- **Testi:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Dodano – Program govori 17 jezikov
- **15 novih jezikov:** angleščini in nemščini se pridružijo francoščina, španščina, italijanščina, portugalščina (Brazilija), nizozemščina, poljščina, ruščina, ukrajinščina, turščina, japonščina, kitajščina (poenostavljena), kitajščina (tradicionalna), korejščina, arabščina in hindijščina – vseh približno 1.530 besedil programa, z enakimi označbami mest (test preveri vsako).
- **Sledi jeziku sistema:** *Nastavitve → Jezik* se začne z *Auto / System* (priporočeno). Program potem uporabi prikazni jezik sistema Windows (v macOS/Linuxu nastavitev sistema), in če ta ni med 17 jeziki, angleščino. Vsak jezik je mogoče izbrati tudi ročno; `config.json` ga hrani kot `language` (prazno = samodejno). Sprememba velja po ponovnem zagonu in program to pove.
- **Ujemajo se številke in besedila iz Steama:** jeziki, ki pišejo 1,5, dobijo decimalno vejico, strani Steam in imena dosežkov pa se zahtevajo v izbranem jeziku (hindijščina uporablja angleščino, ker je Steam nima).
- Arabščina je prikazana od leve proti desni, ker Tkinter nima postavitve od desne proti levi. Program Flutter še vedno govori angleško in nemško.
- **Testi:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Brez posameznih sprememb – glejte [skupni seznam sprememb](CHANGELOG.md).
- **Testi:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Dodano – Ves katalog Steam v predpomnilniku, predpomnilniki v svoji mapi
- **Ves katalog Steam (po želji, privzeto izklopljeno):** *Nastavitve → V predpomnilnik shrani ves katalog Steam* naloži seznam aplikacij in števila dosežkov **vseh aplikacij v Steamu** (spletni ključ API + SteamID64) in za vsako igro z dosežki izvede preverjanje profila Steam (»Steam is learning about this game«) – najprej za vaše. Nova igra je potem znana že ob prihodu. Shranjeno, razvrščeno od 0 do ∞, v `steam_catalog.json`.
- **Posodobite ali zgradite znova:** *Posodobi katalog* vpraša samo za nove in spremenjene aplikacije (tudi samodejno enkrat na dan); *Znova zgradi katalog …* po vprašanju izbriše `steam_catalog.json` in `profile_features_cache.json` ter začne iz nič. Prvo popolno preverjanje profila v ozadju traja približno dva dni (ena stran trgovine na 2,5 sekunde), potem se dodajajo samo nove igre.
- **Brezplačni paketi** znova uporabijo števila dosežkov iz kataloga in zanje Steama ne sprašujejo več.
- **Mapa predpomnilnika:** vsak predpomnilnik je zdaj v svoji mapi, ločen od nastavitev in napredka – privzeto `<data folder>\cache`, v nastavitvah je mogoče izbrati katero koli drugo mapo. Obstoječi predpomnilniki se tja preselijo enkrat, nič se ne prepiše ali naloži znova; posodobitve programa se jih nikoli ne dotaknejo. Oba programa uporabljata isto mapo (`config.json`, ključ `cache_dir`).
- **Testi:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Dodano – Domorodni prenosi za Windows ARM64
- **Windows ARM64:** novi prenosi za prenosnike ARM (npr. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Okno teče kot domorodna koda ARM64 namesto v posnemanju x64 sistema Windows.
- **Del za Steam ostane x64:** Valve knjižnico Steam (`steam_api64.dll`) ponuja samo za x64, program ARM64 pa je ne more naložiti. Zato majhen proces za vsako igro ostane x64 in teče v posnemanju sistema Windows, enako kot sam Steam na prenosnikih ARM. V prenosu ARM64 je priložen kot `steam_worker_x64.exe`.
- **Posodobitve ostanejo ARM64:** različica ARM64 se posodobi samo z datotekami ARM64, različica x64 jih nikoli ne izbere.
- **Testi:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI oba programa zgradi na pravem računalniku z Windows ARM64

## [1.1.7] – 2026-12-20

### Spremenjeno – Vsaka datoteka JSON je berljiva in razvrščena
- **Razvrščeno od A do Ž, od 0 do neskončno:** vsaka podatkovna datoteka, ki jo zapiše program (nastavitve, seznami končanih iger, preverjanje profila Steam, predpomnilniki trgovine, cene …), zdaj vnose našteje v bralnem vrstnem redu: imena po abecedi, AppID po vrednosti (9 pred 10 pred 100). Na novo preverjena igra gre na svoje mesto, namesto da bi bila dodana na koncu.
- **Povsod berljivo:** vse datoteke JSON zdaj uporabljajo berljivo postavitev z enim vnosom na vrstico, nobena ni več ena neskončna vrstica. Datoteka dnevnika ostane, kakršna je.
- **Vrstni red, ki kaj pomeni, ostane:** seznami, pri katerih je vrstni red pomemben (pravila zbirk, vrstni red iskanja, časovnice), ga obdržijo. Seznami AppID (seznam izjem, dodatni AppID, izjeme za premor) se shranijo razvrščeni.
- **Enako v obeh programih:** Python in Flutter zapišeta popolnoma isto datoteko. Obstoječe datoteke se razvrstijo ob naslednjem shranjevanju.
- **Testi:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` razširjeno

## [1.1.6] – 2026-12-20

### Dodano – Vsaka izdaja ima paket
- **Paketi za vsako izdajo:** potek dela *Record a deployment* zdaj preveri tudi, ali ima različica svoj paket na ghcr.io. Če manjka, ga enkrat zgradi iz oznake te različice in objavi. Manjkal je samo 0.0.3; vse druge izdaje so ga že imele.
- **Deploymenti za vsako izdajo:** vseh 111 izdaj, od 0.0.3 do 1.1.4, je zdaj zabeleženih kot deploymenti GitHub, ki vodijo na stran svoje izdaje.
- **Testi:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Spremenjeno – Datoteke .exe za Windows Microsoft Defenderju niso več videti kot zlonamerna programska oprema
- **Lasten zagonski nalagalnik:** strojno učenje Microsoft Defenderja je prenosno različico v1.1.4 imenovalo »Trojan« – lažni preplah. Vzrok je vnaprej pripravljeni nalagalnik PyInstaller (majhen razpakirnik na začetku .exe), ki ga bajt za bajtom deli na tisoče zlonamernih vzorcev. Vsaka izdaja zdaj prevede svojega iz izvorne kode, preverjanje pa izdajo ustavi, če se prikrade nazaj običajni.
- **Podrobnosti datoteke:** vsaka .exe za Windows zdaj navede založnika (Rheinwolf), izdelek, različico in avtorske pravice (desni klik → *Lastnosti* → *Podrobnosti*).
- **Pogosta vprašanja:** kaj storiti, če Defender ali drug protivirusni program prijavi program.
- **Testi:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Dodano – Popoln načrt razvoja, vsaka izdaja postane deployment
- **Načrt razvoja spet popoln:** načrt razvoja v README (angleščina in vseh 16 prevodov) spet našteje vsako izdano različico, od 0.0.2 do 1.1.4. Nov test zagotovi, da nobena različica ne more iziti brez svoje vrstice v načrtu.
- **Deploymenti:** vsaka končana izdaja se zdaj zabeleži kot deployment GitHub (okolje *release*), ki vodi na stran svoje izdaje – šele ko so naložene vse datoteke. Starejše različice je mogoče zabeležiti z novim potekom dela *Record a deployment*.
- **Testi:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Dodano – Preverjanje profila Steam: razloženo v nastavitvah + začetek znova
- **Nastavitve pokažejo preverjanje:** pod *Kot profil Steam* vrstica v živo pove, kako daleč je (npr. *preverjenih 1.514 od 2.600 iger – teče, še največ približno 45 min*; na koncu: koliko jih šteje, koliko jih Steam izpusti, koliko jih nima strani v trgovini), in preprosto razloži, zakaj se številka začne kot ocena in z vsako igro postane natančnejša.
- **Začni preverjanje znova …** (prej vpraša) popolnoma izbriše `profile_features_cache.json`, skupaj z varnostno kopijo, in vsako igro preveri znova – za primere, ko je številka videti napačna ali se je preverjanje ustavilo z napakami. Preverjanje, ki še teče, se ustavi in stare datoteke ne more zapisati nazaj.
- **Popravljeno – previsoka številka profila Steam:** bližnjici »več kot 100 dosežkov« in »zbirateljske karte Steam« sta šteli kot »šteje na profilu« – pri starejših igrah napačno (»18+«: 5.000 dosežkov, »Deuterium Wars«: karte, Steam obe izpusti). Zdaj se prebere stran vsake igre v trgovini; stari predpomnilniki svoje odgovore »šteje« enkrat pozabijo in jih preverijo znova.
- **Testi:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Dodano – Tek naprej ob uri + spomin okna
- **Kaj naredi X:** *Nastavitve → Dodatki → Gumb X okna*: vsakič vprašaj, teci naprej ob uri ali končaj. Vprašanje ima *Zapomni si mojo izbiro*.
- **Ikona ob uri (območje za obvestila):** levi klik = majhen pregled v barvah programa (čas igranja, dosežki, brezplačni paketi s stanjem, vrstico napredka, številkami in preostalim časom), dvojni klik = odpri okno, desni klik = meni s stanjem, *Odpri okno*, zagon/ustavitev časa igranja in dosežkov ter *Izhod*. Namig pokaže povzetek v eni vrstici. Po želji se tja skrije tudi gumb za pomanjšanje. Z Windows govori neposredno, brez dodatnih paketov.
- **Spomin okna:** zaslon, položaj, velikost in povečano/celozaslonsko (**F11**) se vrnejo ob naslednjem zagonu. Če tega zaslona ni več, se okno odpre na glavnem namesto zunaj vidnega polja.
- **Samodejni zagon *pomanjšano*** gre ob uro, če je ikona v uporabi.
- **Testi:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Popravljeno – *Poveži Claude Desktop* z novejšimi različicami Claude Desktop
- **Spet prava datoteka:** novejše različice Claude Desktop so podatke preselile v `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Gumb je še vedno pisal v staro mapo, kjer je ostalo samo obvestilo o selitvi, zato Claude programa ni nikoli videl. Zdaj najde novo mapo (neposredno ali prek obvestila) in piše tja; ko se je Claude preselil, stare mape pusti pri miru.
- **»Povezano« govori resnico:** star vnos v mapi, ki je Claude ne bere več, ne šteje več za povezanega.
- 🔒 Še vedno samo datoteke z imenom `claude_desktop_config.json`, v mapi `Claude` ali v mapi `claude_<id>` neposredno v `Claude-Data`. Iz obvestila se vzame samo ime mape, nikoli pot.
- **Testi:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Dodano – Pomočniki UI (MCP)
- **Pomočniki UI (MCP):** program govori **MCP** (Model Context Protocol), odprti standard, ki ga razumejo Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio in mnogi drugi. En vmesnik za vsako UI – nobena ne potrebuje svojega.
- *Nastavitve → Pomočniki UI (MCP) → Dovoli pomočnike UI.* Kliknite **Poveži Claude Desktop** – ali **Drugi programi UI…**, izberite svoj program in kopirajte prikazano besedilo.
- **Vedno (samo branje):** stanje vseh treh načinov s preostalim časom · iskanje po velikih seznamih (na tisoče iger) po imenu, stanju, napredku, urah ali odprtih dosežkih · statistika seznama · iskanje ene igre povsod · dnevnik (skrivnosti filtrirane) · dogodki (tek končan, cilj dosežen, paketi dodani) · ta priročnik v 17 jezikih.
- **Samo z možnostjo *Dovoli upravljanje*:** zagon/ustavitev časa igranja, dosežkov in brezplačnih paketov · ponovno nalaganje knjižnice · iger hkrati · zagon/ustavitev posamezne igre. Dosežki dodatno potrebujejo vaš *da* v klepetu: UI mora najprej vprašati.
- 🔒 Posluša **samo na 127.0.0.1** – nič v vašem omrežju ali internetu ga ne more doseči. Potrebuje **lasten ključ** (ne kode za telefon). 10 napačnih ključev ga zaklene za eno minuto. Spletnega ključa API Steam, prijavnih piškotkov, kode za telefon ali njene skrivnosti nikoli ne izda. Vrstice dnevnika so filtrirane.
- **Testi:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Dodano – Število dosežkov kot v profilu Steam
- **Dve števili, vsako je mogoče vklopiti ali izklopiti:** *Celotna knjižnica* sešteje vse dosežke vsake igre, ki jo imate (kot prej). *Kot profil Steam* izpusti igre, na katerih strani v trgovini piše »Steam is learning about this game« – Steam jih ne šteje v dosežke in dokončane igre na profilu, zato je profil kazal manj. Obe stikali sta v nastavitvah ob *Naravno odklepanje*; *Zakaj dve številki?* to podrobno razloži.
- **Kako program to ugotovi:** več kot 100 dosežkov ali zbirateljske karte Steam vedno šteje; sicer se stran v trgovini prebere enkrat (ena stran na 2 sekundi, da Steam nikoli ne blokira) in zapomni v `profile_features_cache.json` (skupno obema programoma).
- **Testi:** 9 novih testov (`test_profile_features.py`), 579 skupaj.

## [1.0.8] – 2026-12-20

### Dodano – Združeni cilj: plačljive igre po ceni, vse drugo po času igranja
- **Nov ciljni način *Združeno*:** igre s ceno se idlajo, dokler ne dosežejo cilja cene na uro (na primer 0,00 €/h), brezplačne igre, brezplačne licence, aplikacije, orodja in igre brez cene pa do stalnega ciljnega časa igranja – oboje v enem teku.
- **Varen začetek:** dokler se cene še nalagajo, se nič ne zažene; pri ciljnem času igranja 0 se idlajo samo igre s ceno.
- **Sprememba cilja med tekom:** preklop med stalnim časom, brez konca, ceno na uro in združenim (ali sprememba ur ali cilja €/h) med tekom časa igranja zdaj najprej vpraša. Po pritrdilnem odgovoru se vrsta zgradi znova, tekoče igre, katerih preostali čas se spremeni, pa se takoj znova zaženejo z novim – čas, ki so ga že odtekle, šteje.
- **Testi:** 6 novih testov (`test_price_target.py`, `test_live_retarget.py`), 570 skupaj.

## [1.0.7] – 2026-12-20

### Dodano – Skupni predvideni konec za vse tri načine
- **En čas konca za vse:** nova vrstica *Skupni predvideni konec (vsi načini)* na vrhu pregleda pove, koliko časa traja, da brezplačni paketi prevzamejo vse, da je odklenjen vsak dosežek in da vsaka igra doseže ciljne ure. Načini tečejo drug ob drugem, zato to ni vsota treh časov, ampak trenutek, ko konča najpočasnejši – *ozko grlo*, navedeno takoj ob datumu.
- **Namenoma vzporedno:** prevzete igre prihajajo z izmerjeno hitrostjo brezplačnih paketov, igra z dosežki se najprej odklene in potem idla, dosežki in čas igranja pa obdržijo svoje omejitve in si delijo Steamovih 32 mest. Vaš dnevni ritem čas delovanja spremeni v pravi datum. Ko nič ne teče, pokaže predogled za korake brezplačnih paketov, ki ste jih označili. Z miško se ustavite na njej za izračun korak za korakom.
- **Testi:** 13 novih testov (`test_total_eta.py`, primeri, skupni s programom Flutter), 564 skupaj.

## [1.0.6] – 2026-12-20

### Spremenjeno – stran Nastavitve izkoristi širino velikih zaslonov
- **Do trije stolpci:** v širokem oknu (od približno 2100 slikovnih pik, npr. 32-palčni zaslon čez ves zaslon) zavihek Nastavitve svoje skupine pokaže v treh stolpcih, od približno 1300 v dveh, pod tem v enem kot prej. Katera skupina je v katerem stolpcu, je stalno, zato nič ne skače naokoli.
- **Vrstice se prelomijo, namesto da bi bile odrezane:** vrste gumbov in polj, ki v ožji stolpec ne gredo več, se nadaljujejo v naslednji vrstici, dolga pojasnila pa se prelomijo na širino stolpca.
- **Testi:** 3 novih testov (`test_settings_layout.py`), 551 skupaj.

## [1.0.5] – 2026-12-19

### Popravljeno – »seja je potekla«, čeprav ste bili prijavljeni
- **Nič več napačnega »seja je potekla«:** po približno 30 prevzemih v nekaj minutah je Steam na naslednje odgovoril s pošiljanjem na svojo prijavno stran – sama prijava pa je bila v redu (preverjanje je vsakič reklo *prijavljeni*). Program je to imel za poteklo sejo, jo vedno znova obnavljal in na koncu prosil za nove piškotke. Zdaj preveri prijavo: prijavljeni, a poslani na prijavno stran = Steamova omejitev aktivacij, zato se začne običajni premor, seja pa ostane pri miru.

### Spremenjeno – Brezplačni paketi samo prevzemajo pakete
- **Nič več samodejnega zaporedja:** *Zaženi* v brezplačnih paketih zdaj samo prevzema pakete – s premorom in, če je vklopljena, neskončno zanko, ki po premoru pridobi naslednje. Stikal *Znova naloži knjižnico*, *Odklepaj dosežke* in *Idlaj čas igranja* ni več: dosežki in čas igranja se zaženejo na svojih zavihkih, brezplačni paketi pa jih ne prevzamejo več. Stare nastavitve se izklopijo samodejno.
- **Testi:** 7 novih testov (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 skupaj.

## [1.0.4] – 2026-12-19

### Popravljeno – Vsaka izdaja vsebuje natanko svojo različico
- **Izdaja zgradi pravi commit:** vsako opravilo gradnje izdaje zdaj prevzame natanko commit, ki jo je sprožil. Prej je opravilo vzelo tisto, na kar je ob začetku kazal `main`, zato je pull request, združen med gradnjo, lahko pristal pod prejšnjo številko različice ali pa je bila različica preskočena (v1.0.0 je tako ostala brez prenosov).
- **Testi:** 3 novih testov (`test_release_workflow.py`), 541 skupaj.

## [1.0.3] – 2026-12-19

### Popravljeno – paketi se dodajajo v vrstnem redu s seznama
- **Najprej vidni vrh:** pri *Store scan: newest* in seznamu, razvrščenem po dosežkih, so se prevzemali najnovejši naslovi (pogosto brez znanega števila dosežkov, torej daleč spodaj), vrh seznama pa se ni nikoli premaknil. Zdaj se paketi prevzemajo natanko v vrstnem redu s seznama: naslov na vrhu se preveri, doda in zapusti seznam *Odprto*, potem se pomakne gor naslednji.
- **Testi:** 3 novih testov (`test_claim_follows_view.py`), 538 skupaj.

## [1.0.2] – 2026-12-19

### Popravljeno – Shranjevanje, varno pred sesutjem, oba programa hkrati
- **Nič več izgubljenih ali na pol zapisanih datotek:** vsaka podatkovna datoteka (nastavitve, končane igre, zgodovina brezplačnih paketov, predpomnilniki, potrdilo upravljanja s telefonom …) se zapiše v začasno datoteko z edinstvenim imenom, preveri in šele potem postavi na mesto. Ob sesutju, izpadu elektrike ali polnem disku ostane prejšnja različica.
- **Samodejno popravilo:** zadnja dobra različica ostane kot `<file>.bak`. Poškodovana datoteka se ob zagonu obnovi iz nje, poškodovana ostane kot `<file>.corrupt`, program pa vam to pove.
- **Python in Flutter hkrati:** shranjevanje zapiše samo nastavitve, ki ste jih spremenili, in ohrani, kar je medtem spremenil drugi program (ista nastavitev: zmaga poznejše shranjevanje); seznami končanih iger se združijo.
- **Neuspelo shranjevanje se pokaže:** poln disk ali manjkajoče dovoljenje za pisanje zdaj prinese jasno sporočilo namesto tihega neuspeha.
- **V dnevniku je skritih več skrivnosti:** zakriti so tudi žeton in koda za seznanitev telefona ter ključ IsThereAnyDeal.
- **Izdaja samo z zelenimi testi:** izdaja se zgradi šele, ko so uspešni vsi testi Python in Flutter.
- **Dokumentacija:** uvod README, pasica in naslovi so popravljeni v vseh 17 jezikih; stran wiki *Podatki in zasebnost* razloži varno shranjevanje.
- **Testi:** 35 novih testov (varno shranjevanje, združljivost nastavitev s programom Flutter na skupnih testnih podatkih, besedila vmesnika, AppId namestitev), 535 skupaj.

## [1.0.1] – 2026-12-19

### Spremenjeno – Design Alpha: seznam kopiranih datotek namesto vrtavke
- **Namestitev Design Alpha – seznam datotek v živo:** na strani nameščanja Design Alpha zdaj pokaže vsako pravkar kopirano datoteko, na seznamu, ki drsi zraven, s števcem (*Kopiranih datotek: 123*). Krožečega kometa ni več. Običajna namestitev je nespremenjena.
- **Testi:** testi namestitve posodobljeni, 500 skupaj.

## [1.0.0] – 2026-12-19

### Popravljeno – Zgodnji dostop ni bil prepoznan, napačen premor
- **Zgodnji dostop je zdaj prepoznan:** 0.9.8 je pri Idle Medieval Tavern še vedno pisala »ni brezplačnega SubID«. Razlog: vsaka stran trgovine Steam vsebuje slogovno pravilo, ki omenja okvirček za nakup, tudi če ga stran sploh nima, preverjanje pa ga je imelo za pravega. Zdaj šteje samo pravi, zato na seznamu piše *zgodnji dostop brez možnosti nakupa – ni več v prodaji za nove igralce*. Če `/api/appdetails` o aplikaciji ne ve ničesar (umaknjene igre), se prebere tudi sama stran trgovine, namesto da bi pisalo »za vaš račun ni strani v trgovini«.
- **Zaprti playtesti:** Gridiron, NightSpawn in podobne strani ponujajo samo *Request access* – na seznamu zdaj piše *zaprti playtest – samo prek »Request access« na strani trgovine*.
- **O omejitvi odloča Steam, ne naš števec:** lastni števec (približno 30 na 90 minut) Steamovo omejitev samo ugiba; ročno dodajanje in drugi program ga lahko prehitita (kazal je 32/30, čeprav je ročno dodajanje še delovalo). Ko pravi »polno«, se naslednji paket vseeno poskusi: če ga Steam sprejme, odslej odloča Steam, dokler omejitve ne sporoči sam; šele potem se začne premor.
- **Testi:** 8 novih testov (`test_store_page_reason_real.py`), 500 skupaj.

## [0.9.9] – 2026-12-19

### Spremenjeno – Pametnejša namestitev, nov videz po želji
- **Tekoči program se najprej zapre:** pred nameščanjem namestitev za Windows preveri, ali program teče iz namestitvene mape, in vpraša, ali naj ga zapre. Najprej ga zapre nežno (kot s klikom na X, zato se idlanje čisto ustavi), če po 6 sekundah še teče, pa odločno. Prenosne kopije drugje tečejo naprej.
- **Bližnjica na namizju ob posodobitvi:** posodobitev zdaj pokaže polje *Obdrži bližnjico na namizju*, označeno, kadar je bližnjica na namizju. Odstranite kljukico in bližnjica se odstrani. Skupna namestitev naredi enako za oba programa.
- **Design Alpha:** dodatna namestitev `…-Setup-Design-Alpha.exe` v novem temnem videzu (slika v ozadju, pozdravna stran, postopen prikaz, animacija med nameščanjem). Namesti popolnoma isti program.
- **Testi:** 5 novih testov namestitve (`test_combo_installer.py`), 492 skupaj; poskusni tek v Windows zdaj preveri tudi zapiranje in bližnjico.

## [0.9.8] – 2026-12-19

### Spremenjeno – Jasen razlog za vsak naslov brez brezplačne licence
- **Jasni razlogi namesto »ni brezplačnega SubID«:** ko stran trgovine ne ponuja ničesar za dodajanje, seznam zdaj pove, zakaj: *stane denar (17,49 €, -75 %)* za igre, ki so samo znižane ali imajo brezplačen konec tedna, *zgodnji dostop brez možnosti nakupa – ni več v prodaji za nove igralce*, *umaknjeno iz prodaje*, *še ni izšlo (kmalu)*, *brezplačno igranje samo prek odjemalca Steam* ali *na strani trgovine ni možnosti nakupa – umaknjeno ali ni v prodaji v vaši regiji*. Plačljivi naslovi pristanejo v skupini *stane denar* in se čez teden dni preverijo znova. Prej preskočeni vnosi obdržijo staro besedilo, dokler ne uporabite *Znova poskusi preskočene*.
- **Testi:** 10 novih testov (`test_no_free_sub_reason.py`), 487 skupaj.

## [0.9.7] – 2026-12-19

### Popravljeno – Števci med iskanjem, okna na pravem zaslonu
- **Števci med tekom iskanja:** *Naloženo / skupaj* pokaže Steamovo skupno število z znakom *~*, dokler niso naložene vse strani (Steam ga samo ocenjuje), *odprtih* pa šteje samo že naložene naslove – enako število kot zavihek *Odprto*, npr. *odprtih 10.530 · še nenaloženih ~13.104*. Prej so še nenaloženi naslovi šteli za odprte (23.634 namesto 10.530). Vrstica napredka se glasi *Naloženo: 11.600 / ~24.704*.
- **Okna se odprejo na pravem zaslonu:** dodatna okna (pogovorno okno za ponovno nalaganje, zgodovina, čiščenje licenc …) in sporočila se odprejo na sredini nad oknom programa, na istem zaslonu. Prej jih je Windows postavil zgoraj levo na glavni zaslon – pri programu čez ves drugi zaslon je bilo to videti kot sesutje.
- **Testi:** 8 novih testov (`test_dialog_place_and_counts.py`), 477 skupaj.

## [0.9.6] – 2026-12-19

### Spremenjeno – Znova poskusite zaščitene dosežke
- **Gumb za ponovni poskus se je preselil:** *Znova poskusi zaščitene* ni več med zavihki dosežkov kot dodaten zavihek. Pojavi se samo na zavihku *Preverjeno – zaščiteno*, posebej in brez številke: *🔁 Poskusi znova ▾* odpre meni z *Vsi zaščiteni naslovi (n)*. Posamezen naslov se v *Odprto* vrne z desnim klikom › *🔁 Znova poskusi ta zaščiteni naslov*.
- **Testi:** 4 novih testov (`test_retry_protected_menu.py`), 469 skupaj.

## [0.9.5] – 2026-12-19

### Spremenjeno – Predpomnilnik brezplačnih paketov je berljiv
- **Berljive datoteke predpomnilnika:** `free_cache.json` (iskanje brezplačnih paketov) in `appdetails_cache.json` (cene, osnovne igre) se zdaj shranita kot urejen seznam: z zamiki, en vnos na vrstico, namesto ene neskončne vrstice. Odprete ju lahko v katerem koli urejevalniku besedil in se pomikate navzdol. Obstoječe datoteke postanejo berljive ob naslednjem shranjevanju (vsako iskanje ali *🔄 Naloži znova*). Program bere obe postavitvi.
- **Testi:** 3 novih testov (`test_readable_json.py`), 465 skupaj.

## [0.9.4] – 2026-12-19

### Dodano – Ponovni poskus za zaščitene dosežke, pravo ponovno nalaganje brezplačnih paketov, označevanje vrstic
- **Znova poskusi zaščitene:** zavihki dosežkov imajo nov gumb *🔁 Znova poskusi zaščitene (n)*, kot *Znova poskusi preskočene* v brezplačnih paketih. Vsak naslov iz *Preverjeno – zaščiteno* pošlje nazaj v *Odprto*, naslednji tek dosežkov pa ga znova preveri po Steamovem trenutnem seznamu. Dosežkov, ki jih Steam označi kot zaščitene (samo strežnik), še vedno ne more odkleniti nobeno orodje – ponovni poskus pomaga, če je bila igra posodobljena ali je prej kaj spodletelo.
- **🔄 Naloži znova zares začne iz nič:** kratko pogovorno okno vpraša, kaj počistiti: predpomnilnik iskanja (seznam, skupno število, števila dosežkov), predpomnilnik podrobnosti aplikacij (cene, osnovne igre), samodejne preskoke (stane denar, manjka osnovna igra, ni brezplačnega paketa …) in, če želite, lastne ročne preskoke. Izbira se zapomni. Že dodani naslovi vedno ostanejo. Števci se začnejo pri 0 in spet rastejo, medtem ko se preiskuje vsa trgovina. *⚡ Naloži VSE* nasprotno vse obdrži in samo nadaljuje, kjer se je zadnje iskanje ustavilo.
- **Oznaka vrstice izgine:** klik kamor koli zunaj seznama (nad njim, na gumb, na drug seznam) ali na prazen del seznama zdaj odstrani označeno vrstico. Izbira iz menija desnega klika jo obdrži.
- **Napake posodobitve so spet prikazane:** če je prenos posodobitve spodletel, okno zdaj pokaže sporočilo o napaki programa Steam Idle Automation, namesto da bi se tiho sesulo.
- **Testi:** 12 novih testov (`test_retry_protected_reload.py`), 462 skupaj.

## [0.9.3] – 2026-12-19

### Popravljeno – Brezplačni paketi: brezplačne osnovne igre, plačljive igre, gumb za ponovni poskus
- **Najprej brezplačna osnovna igra:** ko DLC potrebuje osnovno igro, ki je tudi sama brezplačna (free to play ali podarjena z -100 %), program najprej doda osnovno igro in potem DLC, namesto da bi DLC za vedno preskočil. Nekatere igre free to play (npr. *Simutrans*) je mogoče dodati samo v odjemalcu Steam – potem DLC to pove, desni klik › *Dodaj osnovno igro v Steamu (odjemalec)* pa odpre Steamovo okno za namestitev (samo zaprite ga, igra ostane v vaši knjižnici).
- **Preskočeni se vrnejo sami:** DLC-ji, ki čakajo na osnovno igro, se vrnejo v *Odprto*, takoj ko osnovno igro imate.
- **Plačljive igre se ne poskušajo več:** Steamovo iskanje »brezplačno« našteje tudi igre z brezplačnim koncem tedna ali preizkusom (npr. *Battlefield 6* za 17,49 €). Zdaj so preskočene kot *Stane denar*, še preden program sploh išče licenco.
- **Popravljen gumb za ponovni poskus:** *Znova poskusi preskočene ▾* odpre meni: vse preskočene pakete (razen tistih, ki jih že imate, in ročno preskočenih) ali eno vrsto preskoka, vsako s svojim številom. Prej je vrnil samo »zavrnjene« pakete, zato je bilo videti, kot da ne naredi ničesar. Preskoki »Stane denar« se čez teden dni preverijo znova.
- **Testi:** 13 novih testov (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Popravljeno – DLC-ji in modifikacije brez osnovne igre
- **Osnovna igra se pravilno zazna:** zdaj se preverijo tudi modifikacije skupnosti (npr. *Turok 2: Rok Match*) – Steamovi podatki trgovine zanje ne navajajo osnovne igre, zato jo program prebere s strani trgovine. Ko je Steamova storitev s podrobnostmi aplikacij zasedena (približno 200 zahtev na 5 minut), se namesto nje vpraša stran trgovine, zato se noben DLC ne izmuzne več.
- **Goli HTTP 500 ni več »možen premor«:** Steam DLC brez osnovne igre zavrne s praznim HTTP 500. Program zdaj takoj preveri trgovino; če osnovna igra manjka, je paket preskočen za vedno (*potrebuje osnovno igro … – Steam je prevzem zavrnil*) in ne šteje k ugibanju premora. Če Steam pošlje svoj stavek, je prikazan dobesedno.
- **Preskočeno ostane preskočeno:** paketi, shranjeni kot preskočeni, se po *Znova poskusi vse zavrnjene* ne pojavijo več na vrhu zavihka *Odprto* s staro oznako *Napaka*. Ročni prevzem posameznega paketa uporablja ista preverjanja.
- **Testi:** 13 novih testov (`test_dlc_base_game.py`), 437 skupaj.

## [0.9.1] – 2026-12-19

### Dodano – Zagon z računalnikom in nadaljevanje po ponovnem zagonu
- **Samodejni zagon:** *Nastavitve › Zaženi z računalnikom* doda vnos ob prijavi za to izdajo (Windows register *Run*, v Linuxu mapa za samodejni zagon, v macOS LaunchAgent; brez skrbniških pravic). Možnosti: *nato idlaj naprej* (vklopljeno) počaka, da Steam teče, in še dodaten čas (60 s, nastavljivo), potem pa znova zažene čas igranja in/ali dosežke, če so tekli pred ponovnim zagonom; *pomanjšano* (vklopljeno). Gumb Ustavi zapis počisti (`resume.json`, skupen obema izdajama); zapiranje okna ga ne, zato izpad elektrike ali ponovni zagon zaradi posodobitve Windows dolgega teka ne konča več.
- **Testi:** 13 novih testov (`test_autostart.py`), 424 skupaj.

## [0.9.0] – 2026-12-19

### Dokumentacija – Popolna wiki
- **12 strani wiki v 17 jezikih:** namestitev, prvi koraki, čas igranja, dosežki, brezplačni paketi, dodatna orodja, upravljanje s telefonom, pregled nastavitev (vsaka nastavitev s privzeto vrednostjo), podatki in zasebnost, pogosta vprašanja in odpravljanje težav, priročnik za razvijalce.
- **Vedno sveža:** vsaka sprememba funkcije ali nastavitve v istem pull requestu posodobi wiki; nov test (`tests/test_wiki.py`) preveri, da vsaka stran obstaja v vseh jezikih in da povezave wiki delujejo.
- **V samem programu se nič ne spremeni.**

## [0.8.9] – 2026-12-19

### Popravljeno – Brezplačni paketi po izpadu interneta nadaljujejo
- **Nič več lažnih napak:** ko internet izpade, paketi niso več označeni kot neuspeli (»omrežna napaka strani trgovine«). Program opazi, da Steama sploh ni mogoče doseči, pokaže »📡 Ni interneta 0:12:34« in počaka.
- **Nadaljuje sam:** preverja vsakih 10–60 sekund in nadaljuje z istim paketom, takoj ko je povezava spet tu; dnevnik pove, kdaj je izginila in kdaj se je vrnila. Izpad ne šteje več za Steamovo zavrnitev, zato ne more niti ponarediti premora niti samodejno preskočiti dobrih paketov.
- **Preiskovanje trgovine:** izpad ne porabi več poskusov, ki jih ima iskanje – začasno se ustavi in nadaljuje, kjer je obstalo.
- **Testi:** 10 novih testov (`test_offline_resume.py`), 406 skupaj.

## [0.8.8] – 2026-12-19

### Dokumentacija – Wiki je za zdaj umaknjena
- **Prišla je prezgodaj:** wiki iz v0.8.7 je za zdaj spet umaknjena, da lahko najprej pride v0.8.9. Popolna se vrne v v0.9.0.
- **V samem programu se nič ne spremeni.**

## [0.8.7] – 2026-12-19

### Dokumentacija – Popolna wiki
- **12 strani wiki v 17 jezikih:** namestitev, prvi koraki, čas igranja, dosežki, brezplačni paketi, dodatna orodja, upravljanje s telefonom, pregled nastavitev (vsaka nastavitev s privzeto vrednostjo), podatki in zasebnost, pogosta vprašanja in odpravljanje težav, priročnik za razvijalce.
- **Vedno sveža:** vsaka sprememba funkcije ali nastavitve v istem pull requestu posodobi wiki; nov test (`tests/test_wiki.py`) preveri, da vsaka stran obstaja v vseh jezikih in da povezave wiki delujejo.
- **V samem programu se nič ne spremeni.**

## [0.8.6] – 2026-12-19

### Dokumentacija – Pravila skupnosti in wiki
- **Datoteke skupnosti:** nov kodeks ravnanja, vodnik za sodelovanje, varnostna politika (kako zasebno prijaviti ranljivost), izjava o dostopnosti in stran za podporo – vse v 17 jezikih.
- **Predloge GitHub:** obrazca za prijavo napak in predloge funkcij, povezava za zasebne varnostne prijave in kontrolni seznam za pull request.
- **Wiki:** domača stran, namestitev in pogosta vprašanja v 17 jezikih; strani so v `docs/wiki/` in se ob vsakem pushu samodejno kopirajo v wiki na GitHubu.
- **V samem programu se nič ne spremeni.**

## [0.8.5] – 2026-12-19

### Dodano – Nadzorna plošča statistike
- **Nova stran Statistika:** naslovi, igrani in nikoli zagnani, skupni čas igranja, povprečje in mediana na igrano igro, graf porazdelitve časa igranja in vaše najbolj igrane igre. Dosežki: odklenjeni od vseh, popolne igre, začete igre in povprečna dokončanost.
- **Vrednost računa kot na SteamDB:** vrednost vaše knjižnice po redni, trenutni in najnižji ceni doslej (ključ IsThereAnyDeal), vrednost iger, ki jih niste nikoli igrali, vaša skupna cena na uro, koliko iger se že zaokroži na 0,00 €/h, in dva seznama: najdražje ure in igre skoraj pri 0,00 €/h. *Naloži cene* cene trgovine pridobi brez ključa API; lastne cene imajo vedno prednost.
- **Testi:** 6 novih testov (`test_stats_dashboard.py`), 396 skupaj.

## [0.8.4] – 2026-12-19

### Varnost – Varnejše posodobitve in upravljanje s telefonom
- **Preverjene posodobitve:** vgrajeno posodabljanje prenaša samo z GitHuba prek HTTPS, preveri kontrolno vsoto SHA-256, ki jo GitHub objavi za vsako datoteko izdaje, in zavrne datoteko, ki se ne ujema – preden se namestitev zažene s skrbniškimi pravicami. Prenosi gredo zdaj v svežo zasebno začasno mapo, ime datoteke pa ne more več kazati iz nje.
- **Upravljanje s telefonom:** odgovori z napako ne vsebujejo več notranjega besedila napake (lahko bi razkrilo imena map na računalniku), seznam poskusov z napačno kodo pa je omejen, zato veliko naslovov, ki ugibajo, ne more napolniti pomnilnika.
- **Pregled kode preverjen:** pregledanih je bilo vseh 118 ugotovitev pregleda kode na GitHubu (CodeQL). So lažni preplahi: »nenadzorovane« poti prihajajo iz vaših nastavitev, okoljskih spremenljivk, testov in gradbenih skriptov, programi pa se vedno zaženejo brez lupine. Edina, ki jo je bilo vredno utrditi, je popravljena: mesto Linux AppImage velja za zaupanja vredno samo, če zares kaže na datoteko `.AppImage`.
- **Testi:** 6 novih testov za prenos posodobitev (napačna kontrolna vsota, tuji strežniki, preusmeritve, nevarna imena datotek).

## [0.8.3] – 2026-12-19

### Dodano – Cilj idlanja »cena na uro«
- **Nov cilj za vsako igro:** namesto enega stalnega ciljnega časa lahko vsaka igra teče, dokler njena cena na uro ne doseže cilja (Nastavitve › Cilj). Privzeti cilj 0,00 €: igra teče, dokler se cena ÷ ure ne zaokroži na 0,00 € (pod 0,005 €), npr. 0,49 € → 98 h, 1,79 € → 358 h. Zgornja meja po želji prepreči, da bi drage igre potrebovale na tisoče ur. Brezplačne igre in igre brez cene so izpuščene.
- **Štirje viri cen:** običajna cena v Steamu (privzeto), trenutna cena s popustom, najnižja cena v Steamu doslej (IsThereAnyDeal, potrebuje vaš brezplačni ključ; brez njega se uporabi običajna) ali samo vaše cene. Cene trgovine prihajajo brez ključa API in so en dan v predpomnilniku `prices_cache.json`.
- **Lastne cene:** desni klik na igro › *Nastavi svojo ceno* ali uvoz CSV (`AppID;price` ali `name;price`). Lastna cena ima vedno prednost in je shranjena v `own_prices.json`, skupno obema programoma. Pregled pokaže lasten cilj vsake igre (npr. 12,3 / 98).
- **Testi:** 8 novih testov (`test_price_target.py`), 384 skupaj.

## [0.8.2] – 2026-12-19

### Varnost – Potrdila iz preverjenih knjižnic
- **Nič več lastne kriptografije:** ključ in potrdilo za upravljanje s telefonom zdaj izdela paket `cryptography` (OpenSSL) namesto naše lastne matematike krivulj.
- **Za vas se nič ne spremeni:** iste datoteke, seznanjeni telefoni delujejo naprej, prstni odtis se spremeni samo, ko je tako ali tako na vrsti novo potrdilo.
- **Zagon iz izvorne kode:** `start.bat` / `start.sh` sama namestita `cryptography`, če manjka; brez njega upravljanje teče nešifrirano in to pove v dnevniku.
- **Testi:** testi potrdil napisani na novo (preverjeno z OpenSSL), 376 skupaj.

## [0.8.1] – 2026-12-19

### Spremenjeno – Pametnejše ocene časa
- **Brezplačni paketi po stopnjah:** ocena zdaj odprti seznam razdeli na pričakovane prevzeme in hitre preskoke (naučeno iz vaših tekov) in izhaja iz Steamove prave omejitve približno 30 licenc na 90 minut (≈ 20 na uro) namesto iz nastavitve lastnega števca. Potem preklopi na vašo izmerjeno hitrost; zadnji dnevi štejejo več kot stari.
- **Dnevni ritem:** program se nauči, v katerih urah zares teče. Čas konca je zdaj pravi datum v koledarju namesto »če računalnik nikoli ne spi«.
- **Razloženo ob postanku miške:** pokažite na kartico z oceno in vidite vsako stopnjo: odprte pakete, pričakovane prevzeme in preskoke, izmerjeno hitrost, čisti čas delovanja, vaš ritem in realen razpon (od – do).
- **Čas igranja in dosežki:** medtem ko tečejo brezplačni paketi, kartica pokaže tudi, koliko traja skupaj z igrami, ki še prihajajo. Dosežki se iz končanih iger naučijo zagonskega časa in sekund na dosežek (majcen linearni model – en umetni nevron).
- **Skupna datoteka za učenje:** oba programa zdaj bereta in pišeta isto `eta_stats.json` (različica 2) in ohranita podatke drug drugega.
- **Testi:** 5 novih testov, 376 skupaj.

## [0.8.0] – 2026-12-19

### Dodano – Pospravljanje knjižnice po želji, pametnejše čiščenje brezplačnih licenc
- **Uredi zbirke (po želji):** nov gumb v nastavitvah po pravilih, ki jih označite, zgradi dodatne zbirke Steam: glavni žanr trgovine, čas igranja (nikoli / pod 1 h / 1–10 h / nad 10 h), nameščeno na tem računalniku, brezplačne licence / aplikacije in 100 % dosežkov. Privzeto se ne zgodi nič. Vaše zbirke in razvrstitev ostanejo vedno nedotaknjene: program zapisuje in odstranjuje samo zbirke, ki jih je ustvaril sam (označene s predpono imena). Steam mora biti zaprt, vsak zapis prej naredi varnostno kopijo, *Obnovi varnostno kopijo* pa jo vrne.
- **Čiščenje brezplačnih licenc ve, kaj je paket:** nova stolpca *Vrsta* (igra, demo, DLC, programska oprema, drugo) in *Dosežki*, prebrana iz trgovine Steam in 30 dni v predpomnilniku, ter filter vrste, npr. samo *Demo*.
- **Igre z dosežki so zaščitene:** *zaščiti igre z dosežki* je privzeto vklopljeno. Takšne licence so sive, ni jih mogoče izbrati in so izpuščene pri odstranjevanju, zato brezplačne igre z dosežki ostanejo, demo različice pa lahko gredo.
- **Testi:** 12 novih testov (`test_collections_tidy.py, test_license_cleanup.py`), 371 skupaj.

## [0.7.9] – 2026-12-19

### Popravljeno – Previsoke ure tekočih iger
- **Ure tekočih iger:** medtem ko se je igra idlala, je pregled k Steamovi številki prištel ves čas teka. Knjižnica pa se osveži vsakih nekaj minut in Steamova številka že vsebuje del teka – zato je bil tek štet dvakrat. Igra je kazala npr. 30,8 / 26 h, čeprav jih je v resnici imela 25,9, in videti je bilo, kot da ustavitev pri cilju ne deluje. Sama ustavitev je bila vedno pravilna (vsaka igra teče samo do cilja + 6 min). Zdaj seznam kaže *ure ob zagonu + čas teka* (Steamova številka zmaga samo, če je višja).
- **Testi:** 3 novih testov (`test_live_hours.py`), 348 skupaj.

## [0.7.8] – 2026-12-19

### Dodano – Upravitelj shranjenih iger
- **Shranjene igre:** nov gumb v nastavitvah našteje vsako igro s shranjenimi igrami Steam Cloud na tem računalniku (datoteke, velikost, zadnja sprememba). Izbrane ali vse varnostno kopirajte kot datoteke ZIP v mapo po vaši izbiri, obdržite najnovejših N na igro in obnovite katero koli kopijo. Za selitev na drug računalnik kopirajte mapo varnostnih kopij, jo tam izberite in obnovite. Oba programa uporabljata isti zapis ZIP.
- **Varna obnovitev:** pred vsako obnovitvijo se najprej kopirajo trenutne datoteke (te varnostne kopije se nikoli ne redčijo), datoteke, ki jih v kopiji ni, ostanejo pri miru, nevarne poti v ZIP-u so zavrnjene, program pa opozori, če Steam še teče.
- **Popravljeno:** gumb *Odpri* ob podatkovni mapi je od v0.7.6 kazal besedilo gumba za prostor na disku.
- **Testi:** 12 novih testov (`test_savegames.py`), 345 skupaj.

## [0.7.7] – 2026-12-19

### Varnost – Šifrirano upravljanje s telefonom
- **HTTPS z lastnim potrdilom računalnika:** upravljanje s telefonom zdaj teče šifrirano (TLS). Program ob prvem zagonu izdela lastno potrdilo; oba programa si ga delita (`remote_tls_cert.pem` ob `config.json`).
- **Pripetje:** koda QR nosi prstni odtis potrdila. Aplikacija za telefon sprejme samo to potrdilo, zato nihče v istem omrežju Wi-Fi ne more prisluškovati ali se izdajati za vaš računalnik. *Nastavitve → Upravljanje s telefonom* pokaže prstni odtis.
- **Novo potrdilo – izbirate vi:** *nikoli*, *ob vsakem zagonu programa* (privzeto) ali *vsakih X dni/tednov*. Seznanjeni telefoni novega prevzamejo sami, zavarovano s skrivnostjo iz kode QR – novo skeniranje ni potrebno.
- **Brskalnik:** spletni daljinec za vsako potrdilo enkrat pokaže opozorilo (izdelano doma, ne pri overitelju); to je pričakovano. Šifriranje je mogoče izklopiti.
- **Testi:** 11 novih testov, 344 skupaj.

## [0.7.6] – 2026-12-19

### Dodano – Prostor na disku in namestitve
- **Prostor na disku in namestitve:** nov gumb v nastavitvah odpre okno z vsemi mapami knjižnic Steam (prost prostor in trak zasedenosti), vsemi nameščenimi igrami po velikosti z datumom zadnjega igranja, gumbom *Odpri mapo* in gumbom *Odstrani v Steamu* (odstrani jo Steam).
- **Ostanki:** predpomnilnik senčilnikov in datoteke Delavnice iger, ki niso več nameščene, ter opuščeni prenosi in začasne mape, z velikostmi. Izbrani ostanki gredo samo v koš (koš Windows, macOS ali Linux) – nikoli izbrisani za vedno in nikoli mapa igre.
- **Testi:** 7 novih testov (`test_storage.py`), 333 skupaj.

## [0.7.5] – 2026-12-19

### Dodano – Seznam želja in alarm za ponudbe
- **Seznam želja:** nov gumb *Seznam želja …* na zavihku Brezplačni paketi pokaže vaš seznam želja v Steamu z današnjimi cenami, popusti in koncem vsakega znižanja – največji popust je prvi. Dvojni klik odpre stran v trgovini.
- **Alarm za ponudbe:** nastavite najmanjši popust (privzeto 50 %) in/ali cenovno mejo ter kako pogosto preverjati (ure, 0 = izklopljeno). Nove ponudbe se v dnevnik zapišejo enkrat na ceno; ko se znižanje konča, je igra pozabljena, zato se naslednje spet sporoči (`wishlist_alerts.json`). Deluje brez prijave za brezplačne pakete – seznam želja mora biti javen ali pa vnesen spletni ključ API.
- **Testi:** 8 novih testov (`test_wishlist.py`), 326 skupaj.

## [0.7.4] – 2026-12-19

### Dodano – Unovčite veliko ključev Steam naenkrat
- **Unovči ključe:** nov gumb *Unovči ključe …* na zavihku Brezplačni paketi odpre okno. Prilepite poljubno besedilo (sporočilo, stran kompleta, seznam) – program v njem najde vsak ključ Steam in jih drugega za drugim, na nekaj sekund, unovči na vašem računu s prijavo za brezplačne pakete.
- Vsak ključ pokaže svoj izid (unovčen, že imate, neveljaven, že uporabljen, manjka osnovna igra, regijsko zaklenjen …). Ko je dosežena Steamova urna omejitev, se program ustavi, ostali pa ostanejo *čaka*. Datoteka zgodovine `keys_redeemed.json` ključe hrani samo skrajšane (`ABCDE-*****-*****`).
- **Testi:** 8 novih testov (`test_key_redeem.py`), 318 skupaj.

## [0.7.3] – 2026-12-19

### Dodano – Steamov lastni steamclient64.dll
- **Steamova lastna knjižnica:** poleg `steam_api64.dll` posamezne igre lahko program zdaj s Steamom govori prek `steamclient64.dll` samega odjemalca Steam (tako dela tudi Steam Achievement Manager). Vedno ustreza vaši različici Steama in ne potrebuje nobene nameščene igre.
- *Samodejno* (privzeto) še naprej uporablja `steam_api64.dll` kakšne igre in na Steamovo lastno knjižnico preklopi samo, če ne najde nobene. *Vedno Steamova* (nastavitve) jo uporabi vsakič.
- **Testi:** 8 novih testov (`test_steamclient.py`), 310 skupaj.

## [0.7.2] – 2026-12-19

### Dodano – Premor, medtem ko igrate sami
- **Premor, medtem ko igrate sami:** program vsakih 10 sekund pogleda, katere aplikacije Steam tečejo (register Windows, registry.vdf v Linuxu). Ko teče igra, ki je ni zagnal ta program, se čas igranja, dosežki in zbiranje kart začasno ustavijo – njihove igre se ustavijo, prekinjene pa se s časom, ki so ga že odtekle, vrnejo na začetek vrste.
- Ko je vaša igra zaprta približno 20 sekund, gre vse samo naprej. Orodja, ki vedno tečejo (Wallpaper Engine, SteamVR, redistributables, izvajalna okolja za Linux), ne štejejo; dodatne AppID vpišite pod *Ne šteje kot igranje*. Privzeto vklopljeno, v nastavitvah je mogoče izklopiti.
- **Testi:** 8 novih testov (`test_play_detect.py`), 302 skupaj.

## [0.7.1] – 2026-12-19

### Dodano – Zbiranje zbirateljskih kart
- **Zbiranje zbirateljskih kart:** nov gumb *Zbirateljske karte* v pogledu časa igranja prebere vašo stran značk na steamcommunity.com (s prijavo z zavihka Brezplačni paketi) in našteje vsako igro, ki ji je ostala še kakšna karta, tiste z najmanj kartami najprej.
- *Začni zbirati* idla do N teh iger hkrati (privzeto 4), vsakih nekaj minut (privzeto 20) znova pogleda stran značk, ustavi igre, ki nimajo več kart, in zažene naslednje, dokler kart ne zmanjka. Igre s seznama izjem so izpuščene; zbiranje si Steamovo omejitev 32 iger deli z drugimi načini.
- **Testi:** 10 novih testov (`test_card_farming.py`), 294 skupaj.

## [0.7.0] – 2026-12-19

### Dodano – Čiščenje brezplačnih licenc
- **Čiščenje brezplačnih licenc:** nov gumb *Počisti brezplačne licence …* na zavihku Brezplačni paketi našteje brezplačne licence na vašem računu Steam, ki jih Steam dovoli odstraniti – isti seznam kot Steam › Račun › Licence – z iskanjem in filtrom *samo tiste, ki jih je prevzel ta program*.
- Izberite vrstice, potrdite in s kratkim premorom se odstranijo druga za drugo. Nič se ne odstrani samo od sebe. Tek brezplačnih paketov ali čuvaj odstranjenih paketov ne prevzameta znova; nazaj jih dobite samo, dokler so še brezplačni.
- **Testi:** 6 novih testov (`test_license_cleanup.py`), 289 skupaj.

## [0.6.9] – 2026-12-19

### Dodano – Čuvaj za časovno omejena darila
- **Čuvaj:** nova vrstica na zavihku Brezplačni paketi vsakih nekaj ur (število izberete vi, 0 = izklopljeno) trgovino Steam vpraša, katere plačljive igre so prav zdaj znižane za 100 % – brezplačno za vedno – in nove prevzame sama, dokler je program odprt. Naslovi free to play so izpuščeni.
- Upošteva vašo omejitev aktivacij, preskoči, kar že imate, ste prevzeli ali preskočili, in najdbe samo sporoči, kadar je samodejno prevzemanje izklopljeno ali niste prijavljeni. *Preveri zdaj* ga zažene takoj; vrstica kaže naslednje in zadnje preverjanje. Privzeto izklopljeno; oba programa si delita datoteko free_watch.json.
- **Testi:** 7 novih testov (`test_free_watch.py`), 283 skupaj.

## [0.6.8] – 2026-12-19

### Dodano – Naravno odklepanje dosežkov
- **Naravno odklepanje:** novo stikalo v nastavitvah najprej odklene najpogostejše dosežke – razvrščene po tem, koliko igralcev po svetu jih ima – zato se vaš profil polni kot pri pravem igralcu, ne v notranjem vrstnem redu igre.
- **Naključni premori:** ob polju *Zamik* je zdaj še polje *do*. Ko je večje od zamika, je vsak premor med dvema dosežkoma naključno dolg med njima (npr. 5–30 minut). Predogled in potrditev to povesta. Oboje je privzeto izklopljeno; staro vedenje ostane enako.
- **Testi:** 4 novih testov (`test_natural_unlock.py`), 276 skupaj.

## [0.6.7] – 2026-12-19

### Dodano – Pogled dosežkov za vsako igro (odklenite ali zaklenite posamezne dosežke)
- **Desni klik na igro → Pokaži dosežke:** okno našteje vse dosežke te igre s stanjem, opisom, datumom odklepa in številom igralcev po svetu, ki ga imajo. Vključena sta iskanje in filter *Vsi / Odklenjeni / Zaklenjeni*. Besedila so v jeziku vašega odjemalca Steam.
- **Odklenite ali znova zaklenite natanko izbrano** – s potrditvijo, takoj shranjeno v Steamu. Ponovni zaklep (kot v Steam Achievement Managerju) odstrani tudi datum odklepa. Zaščiteni dosežki 🔒 (spremeni jih lahko samo strežnik igre) so izpuščeni. Samodejni teki se dosežkov še vedno nikoli ne dotaknejo sami od sebe.
- **Kako deluje:** proces ima dva nova načina, `--list-achievements` in `--unlock` / `--lock` z imeni dosežkov; Steam igro med branjem ali shranjevanjem nekaj sekund kaže kot tekočo.
- **Testi:** 8 novih testov (`test_achievement_view.py`), 272 skupaj.

## [0.6.6] – 2026-12-19

### Dodano – Brezplačni paketi: samo darila, demo različice zares izklopljene
- **Samo darila (−100 %):** nov filter izpusti igre, ki so vedno brezplačne (free to play), in obdrži samo časovno omejena darila – tista, ki po prevzemu ostanejo za vedno. Program trgovino Steam vpraša tik pred prevzemom (odgovori so teden dni v predpomnilniku `appdetails_cache.json`).
- **Demo različice zares izklopljene:** pri izklopljenem filtru *Demo različice* se zdaj po podrobnostih trgovine prepoznajo in izpustijo tudi tiste, ki se izmuznejo skozi Steamovo iskanje. Oba filtra pakete samo skrijeta in jih nikoli ne shranita kot preskočene, zato se z izklopom vse vrne.
- **Testi:** 5 novih testov (`test_cost_filter.py`), 264 skupaj.

## [0.6.4] – 2026-12-19

### Varnost – Prijavni piškotki Steam v upravitelju poverilnic Windows
- **Nič več piškotkov v berljivem besedilu:** v Windows sta piškotka Steam za brezplačne pakete (`sessionid`, `steamLoginSecure`) zdaj v upravitelju poverilnic (*Nadzorna plošča › Upravitelj poverilnic › Poverilnice sistema Windows*, vnos `SteamIdleAutomation/FreePackagesCookies`), šifrirana z vašo prijavo v Windows. `config.json` hrani samo prazni polji, zato kopirana ali sinhronizirana podatkovna mapa vaše prijave v Steam ne nosi več s seboj.
- **Preseljeno samodejno:** piškotki, ki jih je starejša različica pustila v `config.json`, se ob naslednjem zagonu preselijo tja in odstranijo iz datoteke. Oba programa si delita vnos, zato zadošča ena prijava. Izklop možnosti *Shrani piškotke* ga izbriše. macOS in Linux za zdaj ohranita staro vedenje.
- **Testi:** 7 novih testov (`test_credstore.py`), 259 skupaj.

## [0.6.3] – 2026-12-19

### Dodano – Zaščiteni dosežki in zaščita vračila
- **Zaščiteni dosežki so preskočeni:** nekatere dosežke lahko podeli samo strežnik igre (Steam Achievement Manager jih imenuje *protected*). Program jih prebere iz krajevnega predpomnilnika Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), jih ne poskuša več odkleniti in igro šteje za končano, ko ostanejo samo še zaščiteni. Seznam jih kaže kot `🔒 n`.
- **Zaščita vračila:** Steam vrne denar za igro v 14 dneh po nakupu, če je igrana manj kot 2 uri. Igre, ki jih program vidi prvič, zdaj ostanejo pri miru, dokler ne mine 14 dni ali nista doseženi 2 uri, zato idlanje nikoli ne poje vašega roka za vračilo. Program si zapomni, kdaj je vsako igro videl prvič (`first_seen.json`, skupno obema programoma); ob čisto prvem zagonu vsaka igra šteje za staro, zato se nič ne zadrži. Brezplačne licence ne štejejo, ročni zagon igre pa še vedno deluje. Nastavitev: *Zaščita vračila* (vklopljena), dnevi in ure so nastavljivi.
- **Testi:** 8 novih testov (`test_refund_protected.py`), 252 skupaj.

## [0.6.2] – 2026-12-19

### Dodano – Brezplačni paketi: preverjanja pred prevzemom
- **Igre, ki jih imate, naravnost iz računa Steam:** ena zahteva Steamu (`/dynamicstore/userdata`) našteje vse aplikacije in pakete, ki jih imate, ter vaš seznam želja in prezrtih. Paketi, ki jih že imate, se niti ne poskusijo več. Nastavitev: *Lastništvo iz računa Steam* (vklopljeno).
- **Predhodno preverjanje:** program pred prevzemom vpraša trgovino Steam, ali je paket DLC ali glasbena podlaga, katere osnovne igre nimate, ali za vaš račun nima strani v trgovini (regijski zaklep, umaknjeno). Takšni so takoj preskočeni in shranjeni z razlogom, zato ne stanejo nobene od približno 30 aktivacij na 90 minut. Odgovori so teden dni v predpomnilniku (`appdetails_cache.json`). Nastavitev: *Predhodno preverjanje* (vklopljeno).
- **Nova filtra:** *Izpusti prezrte igre* (vklopljen) in *Samo s seznama želja* (izklopljen). Pakete samo skrijeta in jih ne shranita kot preskočene, zato se z izklopom vse vrne.
- **Testi:** 9 novih testov (`test_store_userdata.py`), 244 skupaj.

## [0.6.1] – 2026-12-19

### Dodano – Prenosne različice za Linux in macOS
- **Linux AppImage:** vsaka izdaja ima zdaj `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` in `…-linux-arm64-Portable.AppImage` – ena datoteka, `chmod +x`, dvojni klik. Nič se ne namesti; `.tar.gz` in `.deb` ostaneta kot prej.
- **Prenosni ZIP za macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` vsebuje isti, ad hoc podpisani `SteamIdleAutomation.app` kot `.dmg` in kratko navodilo *First Launch*. Razpakirajte, hranite kjer koli, zaženite (prvič: desni klik → *Odpri*).
- **Mapa s podatki ob AppImage:** AppImage teče iz začasne mape, ki se ob vsakem zagonu spremeni. Program zdaj za svojo mapo uporabi tisto, v kateri je datoteka `.AppImage`, zato delujeta *Mapa s podatki → Ob programu* in `libsteam_api.so`, postavljen ob njo.
- **Preverjeno v vsakem pull requestu:** novo preverjanje zgradi in na hitro preizkusi AppImage (x86_64 + ARM64) in ZIP za macOS. 4 novi testi (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Popravljeno – Brezplačni paketi: Steamova prava omejitev in jasna sporočila o napakah
- **Nič več zanke ponovnih prijav:** HTTP 403 iz Steama zdaj pomeni *ta paket je za vaš račun blokiran* (regijski zaklep ali umaknjen), ne *odjavljeni*. Prej je program zaradi enega samega takšnega paketa (npr. SubID 105502) prijavo obnovil na tisočkrat. Zasilna zavora poleg tega zaporedje ustavi po 3 obnovah seje v 10 minutah.
- **Steamova prava omejitev:** približno 30 brezplačnih licenc na 90 minut, ne 50 na uro. Program šteje lastne aktivacije (skupno obema programoma) in se sam začasno ustavi, preden Steam zavrne. Nastavitvi: *Omejitev Steama: največ aktivacij* in *na (min)*, 0 = izklopljeno, prosto nastavljivo. Nove namestitve začnejo s 30 / 90; obstoječe ohranijo 50 / 60, dokler tega ne spremenite.
- **Vseh 84 Steamovih kod rezultata:** vsak odgovor se najprej razvrsti po številki (že imate, omejitev, manjka osnovna igra, ni na voljo, začasno, račun), stolpec z opombo pa Steamovo sporočilo pokaže v jeziku programa – dobesedno, kadar Steam pošlje stran z napako. Paketi, ki potrebujejo osnovno igro ali so regijsko zaklenjeni, so takoj preskočeni, namesto da bi se poskušali znova.
- **Manjši dnevnik:** nad 10 MB se datoteka dnevnika preimenuje v `.1` (ostanejo največ 3 stare datoteke).
- **Omejitve dnevnika po vaši izbiri (zavihek Dnevnik):** dnevnik razdelite pri kateri koli velikosti ali nikoli, obdržite poljubno število starih delov (0 = vse, najstarejši gre prvi). Pojasnilo pove, da se brez delitve nič ne izbriše samodejno in prostor sprosti samo »Počisti datoteko«. »Počisti datoteko« zdaj odstrani tudi stare dele; raven dnevnika se je iz nastavitev preselila na zavihek Dnevnik.
- **Testi:** 21 novih testov (`test_claim_limits.py`), 231 skupaj.

## [0.5.9] – 2026-12-18

### Dodano – iskalno polje v vsakem stolpcu
- **Iskanje po stolpcih:** vsaka tabela ima zdaj vrsto iskalnih polj čisto ob naslovih stolpcev – tipkajte v *Ime*, *AppID*, *Čas igranja*, *Stanje* … in ostanejo samo ustrezne vrstice. Več polj deluje skupaj.
- **Majhen iskalni jezik:** navadno besedilo (velike in male črke ter vrstni red besed niso pomembni), `!demo` skrije zadetke, `>20`, `<5`, `>=`, `<=`, `=` in `5..10` primerjajo prvo številko v celici (ure, %, dosežki), `a | b` najde eno ali drugo. *Esc* polje izprazni; dejavna polja so poudarjena.
- **Kje:** tabela knjižnice (⏱ Čas igranja / 🏆 Dosežki) in tabela 🎁 Brezplačni paketi. Tekoče igre se pri nastavljenem filtru posodabljajo naprej; stolpec *#* ohrani mesto s celotnega seznama.
- **Testi:** 10 novih testov (`test_column_filter.py`), 209 skupaj.

## [0.5.8] – 2026-12-18

### Dodano – Skupna namestitev za Windows
- **Ena namestitev za oba programa:** nova `SteamIdleAutomation-v…-Combo-Setup.exe` v enem zamahu namesti Python/Tkinter in Flutter/Dart. Vsak program še vedno dobi svoje ime, mapo, vnos v meniju Start, odstranjevalnik in preverjanje posodobitev – skupna namestitev samo tiho zažene obe običajni drugo za drugo.
- **Tudi posodabljalnik:** ob ponovnem zagonu posodobi programe, ki so že nameščeni, v njihovi mapi in za iste uporabnike. Stran *Pripravljeno* pokaže, kaj se bo zgodilo, npr. *posodobitev 0.5.7 → 0.5.8* ali *nova namestitev*.
- **Izberite:** označena sta oba; odstranite kljukico pri tistem, ki ga ne želite. Ikone na namizju in *Zaženi po namestitvi* so po želji.
- **Vsaka namestitev je tudi posodabljalnik:** namestitvi Python/Tkinter in Flutter/Dart zdaj opazita obstoječo namestitev in vprašata samo potrebno – brez ponovnih strani z licenco, mapo, menijem Start ali opravili. Ohranita mapo, bližnjice in način namestitve, zapreta tekoči program in pred posodobitvijo na mestu pokažeta *posodobitev 0.5.7 → 0.5.8*. Nastavitve in napredek ostanejo.
- **Preverjeno v vsakem pull requestu:** test v Windows zgradi skupno namestitev z nadomestnima namestitvama, jo zažene dvakrat (namestitev, posodobitev) in preveri, da sta dva ločena programa v dveh mapah.

## [0.5.7] – 2026-12-18

### Dodano – Upravljanje s telefonom
- **Upravljanje s telefona:** *Nastavitve → Upravljanje s telefonom*. Vklopite ga, skenirajte kodo QR in brskalnik telefona pokaže pregled: napredek, preostali čas, tekoče igre ter zagon/ustavitev za ⏱ Čas igranja, 🏆 Dosežke in 🎁 Brezplačne pakete.
- **Kot aplikacija na začetnem zaslonu:** iPhone *Deli → Dodaj na začetni zaslon*, Android *Namesti aplikacijo*. Temen videz Steam, angleščina in nemščina.
- **Seznami in posamezne igre:** čas igranja, dosežki in brezplačni paketi z iskanjem in filtri; eno igro zaženete ali ustavite z dotikom; spremenite število iger hkrati; berete dnevnik.
- **Obvestila:** tek začet, končan ali ustavljen, igra je dosegla cilj, paketi dodani.
- **Varno:** privzeto izklopljeno. Vsaka zahteva potrebuje 8-mestno kodo za seznanitev; 10 napačnih kod ta naslov zaklene za eno minuto; *Nova koda* odklopi vse telefone. Dosežki se začnejo šele po potrditvi na telefonu. Na poti: Tailscale.
- **En daljinec za oba programa:** Python/Tkinter in Flutter/Dart ponujata isto stran in isti API.
- **Pripravljeno na domorodno aplikacijo:** dokumentiran API z različicami (`docs/REMOTE_API.md`) s seznamom zmožnosti, virom dogodkov za potisna obvestila in obliko QR, ki jo aplikacija zna prebrati.
- **Testi:** 13 novih testov (`test_remote_server.py`), 191 skupaj.

## [0.5.6] – 2026-12-18

### Popravljeno – En seznam v vrstnem redu zagona in zavihki stanja za dosežke
- **Nič več skritih iger ob začetku:** pri ciljnem času igranja o tem, kaj je končano, odločajo samo Steamove prave ure. Igre, ki so bile od prejšnjega teka v `done.json`, so bile prikazane kot odprte, ob začetku pa tiho preskočene (na primer 30 iger pri 25,x od 26 h).
- **En seznam, od zgoraj navzdol:** v ⏱ Času igranja si tekoče, čakajoče in odprte igre delijo en seznam v izbranem vrstnem redu. Tekoča igra ne skoči več v blok na vrhu; stoji, kamor jo postavijo njene ure, in se v živo vzpenja.
- **Zavihki dosežkov:** *Vse / Odprto / Končano / Preverjeno – zaščiteno / Preskočeno* nad tabelo, kot zavihki brezplačnih paketov. Nadomestijo ločeno okno *Pokaži seznam*.
- **Brezplačni paketi:** povezava *Preskočeno* odpre zavihek *Preskočeno* namesto ločenega okna; *Znova poskusi zavrnjene* je ob zavihkih.
- **Testi:** 178 skupaj.

## [0.5.5] – 2026-12-18

### Dodano in popravljeno – Vrstni red časa igranja in zanesljiva ustavitev pri cilju
- **Vrstni red za ⏱ Čas igranja:** novo polje *Vrstni red* nad tabelo: *najprej najmanj preostalega časa* (privzeto – najprej začnejo igre, ki so najbližje cilju), *najprej največ preostalega časa*, *ime A → Ž / Ž → A* in *naključno* (s *Premešaj znova*). Tabelo in vrsto za zagon razvrsti enako in se shrani kot `playtime_order`.
- **Čakajoče igre so v pravem vrstnem redu zagona:** tabela jih je naštevala po imenu, zato so bile naslednje igre videti naključne. Naslednja igra je zdaj vedno na vrhu.
- **Nove igre ohranijo vrstni red:** igre, ki jih najde samodejno osveževanje, gredo na svoje mesto v izbranem vrstnem redu, namesto da bi bile dodane na koncu.
- **Nikoli čez cilj:** čakajoče igre ob vsakem osveževanju dobijo svež čas igranja, zato se igra, ki je ure dobila drugje, ne zažene več s starim, predolgim preostalim časom. Igre, ki so cilj že dosegle, izpadejo in se nikoli ne zaženejo.
- **Testi:** 12 novih testov (`test_playtime_order.py`), 175 skupaj.

## [0.5.4] – 2026-12-18

### Popravljeno – spet se najde vsa knjižnica (več kot 1.500 naslovov namesto približno 600)
- **Nov zapis predpomnilnika Steam:** novejši odjemalci Steam krajevnega seznama aplikacij ne hranijo več v eni datoteki (`appcache/appinfo.vdf`), ampak v 256 majhnih (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Program tega zapisa ni poznal, ni našel krajevnih naslovov in je kazal samo, kar vrne spletni API Steam (približno 600 kupljenih in igranih iger). Brezplačne licence, neigrane igre free to play, orodja in programska oprema iz krajevnega odjemalca Steam so spet tu.
- Starejši odjemalci Steam z eno datoteko delujejo naprej.
- **Testi:** 2 novih testov, 163 skupaj.

## [0.5.3] – 2026-12-18

### Dodano – lasten program z lastnim imenom, seznamom sprememb in preverjanjem posodobitev
- **Povsod jasno ime:** naslov okna, Windows *Aplikacije in funkcije*, meni Start in bližnjica na namizju se zdaj glasijo *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Stare bližnjice z imenom *(Python)* se ob posodobitvi zamenjajo.
- **Lasten seznam sprememb:** ta datoteka. Program Flutter/Dart ima svojega (`CHANGELOG-Flutter.md`).
- **Preverjanje posodobitev:** program ob zagonu poišče novejšo izdajo in pokaže samo spremembe tega programa. *Posodobi zdaj* prenese in zažene njegovo namestitev; prenosne kopije odprejo stran za prenos. Nastavitvi: *Ob zagonu preveri, ali je na voljo novejša različica* in *Zdaj preveri posodobitve*.
- **Nova imena datotek:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testi:** 7 novih testov (`test_updater.py`), 161 skupaj.

## [0.5.2] – 2026-12-16

### Popravljeno – čisti paketi za Windows, prava števila dosežkov in prava številka različice
- **Python in Flutter se ne prepisujeta več:** obe namestitvi za Windows sta uporabljali isti AppId, mapo in ime bližnjice, zato je ena zamenjala drugo, bližnjica pa je lahko zagnala napačen program. Izdaja Python ima zdaj svoj AppId, mapo in bližnjico *Steam Idle Automation (Python)*; izdaja Flutter se namesti kot *Steam Idle Automation (Flutter)* in iz svoje mape odstrani stare ostanke Pythona.
- **Jasna imena datotek:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` in `…-Python-Portable.exe`.
- **Števila dosežkov se naložijo za vso knjižnico:** program Flutter je Steam vprašal enkrat na igro (približno 1.800 zahtev naenkrat); Steam jih je večino upočasnil in te igre so ostale *odprto (?)*. Zdaj kot program Python vpraša za 100 iger na zahtevo, upočasnjene zahteve ponovi z naraščajočim zamikom, igre brez dosežkov (namenski strežniki, orodja) pa kot takšne prepozna.
- **Povsod prava različica:** naslov okna in stranska vrstica sta kazala stalno *v2.2* / *v2.3*; različica zdaj prihaja iz ene konstante.
- **Testi:** 2 novih testov Flutter (`ach_counts_test.dart`), 43 skupaj.

## [0.5.0] – 2026-12-15

### Dodano – Program Python: vrstni red seznama, zavihki stanja in klikljive ploščice za brezplačne pakete
- **Vrstni red seznama** z istimi 8 izbirami kot program Flutter: dosežki (najprej največ/najmanj), ime A–Ž / Ž–A, AppID (najprej najnovejši/najstarejši), stanje in naključno. Razvrsti samo, kar je že naloženo – brez novega preiskovanja trgovine.
- **Zavihki stanja** nad tabelo brezplačnih paketov: *Vse*, *Odprto*, *Dodano* in *Preskočeno*, vsak s svojim številom.
- **Klikljive ploščice:** *Zadetki* pokažejo vse, *Dodano* skoči na dodane, *Preostali čas* na odprte.
- **Ločen vrstni red preiskovanja trgovine** (ustreznost, najnovejše, najboljše ocene), shranjen kot `free_store_sort_by`. Stare nastavitve se preselijo samodejno, zato oba programa `free_sort_by` zdaj bereta enako (vrstni red seznama).
- **Shranjevanje ohrani nastavitve drugega programa:** program Python ob shranjevanju `config.json` ne izpusti več ključev, ki jih pozna samo program Flutter.
- **Testi:** 8 novih testov (`test_free_view.py`), 154 testov Python skupaj.

## [0.4.1] – 2026-12-14

### Popravljeno
- **Klik skozi gumb za zapiranje povečanega okna v Windows 10/11 pri HiDPI in več zaslonih (`src/steam_idle/app.py`):**
  - Pred ustvarjanjem `tk.Tk()` je vklopljena domorodna podpora Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` z nadomestno potjo), geometrija okna in višine vrstic tabele pa se čisto prilagodijo prek `get_ui_scale()`. To odpravi neskladje zaznavanja klikov pri mešanih DPI v Windows 10/11, zaradi katerega je klik na **X** zgoraj desno v povečanem oknu lahko šel skozi in zaprl povečano okno za njim (npr. brskalnik), vmesnik pa je na zaslonih 4K/HiDPI oster.
  - Dodana sta zaščita pred ponovnim vstopom (`_closing`) in za 50 ms odložen `root.destroy()` v `on_close()`, da Windows dogodkovni krog `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` vedno konča na našem oknu, preden ga odstrani.

## [0.4.0] – 2026-12-14

### Dodano in izboljšano
- **Brezplačni paketi v realnem času v živo v čas igranja in dosežke (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Vsak paket, ki ga nit **🎁 Brezplačni paketi** uspešno prevzame – iz neprekinjenega zaporedja, zgodnjega preizkusa konca premora ali posameznega prevzema z desnim klikom – gre zdaj **takoj, v realnem času (0 ms)** neposredno v `self.games` ter v pregledni tabeli, števce KPI in predvidene čase za **⏱ Čas igranja** in **🏆 Dosežke** (tudi ko čas igranja/dosežki mirujejo, brez čakanja na ročno nalaganje ali predpomnilnik spletnega API-ja Steam).
  - Tekoča razporejevalnika **⏱ Čas igranja** in **🏆 Dosežki** na novo prevzeto igro dobita neposredno v živo vrsto (ob upoštevanju dejavnega vrstnega reda dosežkov); mirujoča razporejevalnika v stanju **⏸ Pripravljenost** se zbudita samodejno po kratkem zamiku 2,5 s za ureditev licence, da krajevni odjemalec Steam novo licenco zabeleži pred `SteamAPI_Init`.
  - `_merge_live_library()` sveže dodane igre ohrani tudi ob zamujajočih odgovorih spletnega API-ja Steam, zato na novo prevzeta igra nikoli ne utripne in izgine, uvozi samo s SubID pa samodejno sprožijo uskladitev knjižnice v ozadju.

## [0.3.9] – 2026-12-14

### Dodano in izboljšano
- **Temna naslovna vrstica Windows 10/11, ki ostane temna tudi brez fokusa (`src/steam_idle/app.py`):**
  - Na glavnem oknu in vsakem pogovornem oknu (`tk.Toplevel`) so uporabljeni domorodni atributi Windows DWM (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`), zato ob izgubi fokusa ni več svetlo bele vrstice na vrhu.
- **Čista izbira v spustnih seznamih brez trdovratne modre oznake (`src/steam_idle/app.py`):**
  - `selectbackground` / `selectforeground` pri `TCombobox` sta prilagojena temnemu videzu polj, izbira besedila pa se po `<<ComboboxSelected>>` samodejno počisti v vsakem spustnem seznamu (vrstni red dosežkov, razvrstitev brezplačnih paketov, nastavitve, raven Debug itd.).
- **Zagon in prevzem posameznega vnosa z desnim klikom v vseh 3 načinih (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Čas igranja:** desni klik na poljubno igro → **▶ Zdaj idlaj to igro** (začne tek samo s to igro ali jo prek `enqueue_games(..., front=True)` postavi čisto na začetek dejavne vrste časa igranja).
  - **🏆 Dosežki:** desni klik na poljubno igro → **🏆 Zdaj odkleni dosežke te igre** (začne takoj ali jo postavi na začetek dejavne vrste dosežkov).
  - **🎁 Brezplačni paketi:** desni klik na poljuben paket → **➕ Prevzemi ta paket zdaj** (po potrebi poišče SubID, prevzame neposredno v ozadju, posodobi živo tabelo in `claimed_free.json` ter zbudi tekoči čas igranja/dosežke).

## [0.3.8] – 2026-12-14

### Dodano – Prva stabilna izdaja za več platform (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 in ARM64)
- **Polna podpora za macOS Apple Silicon (ARM64) in Linux (x86_64 + ARM64):**
  - **Iskanje Steamworks na vseh platformah (`src/steam_idle/steamworks.py`):** samodejno najde in preveri domorodne knjižnice Steamworks, ki ustrezajo sistemu in arhitekturi procesorja – **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (čisto se spusti v drevesi `.app` in Unity `.bundle`) in **Linux** ELF64 (`x86_64` in `aarch64`) `libsteam_api.so`.
  - **Mape Steam, nastavitve in čiščenje na vseh platformah (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Steam samodejno zazna v **macOS** (`~/Library/Application Support/Steam`) in **Linuxu** (domorodni `~/.steam/steam`, `~/.local/share/Steam` ter namestitvi **Flatpak** in **Snap**).
    - Poti nastavitev po navadah sistema (`~/Library/Application Support/Steam Idle Automation` v macOS, `$XDG_CONFIG_HOME/steam-idle-automation` v Linuxu, `app_dir()`, ki v macOS pozna paket `.app`).
    - Zaznavanje odjemalca Steam na vseh platformah (`pgrep`) in obziren **Znova zaženi Steam** v macOS (`Steam.app`) in Linuxu (domorodni in Flatpak).
    - Razširjeno iskanje mini brskalnika v macOS in Linuxu (Chromium/Chrome/Edge/Brave/Vivaldi) in varno čiščenje zastarelih profilov v sistemih POSIX.
  - **Dodelan vmesnik Tkinter v macOS in Linuxu (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Domorodni desni klik v macOS (`<Button-2>` in `Ctrl+Click`), gladko drsenje s sledilno ploščico v macOS in s kolescem v Linuxu X11 (`<Button-4>`/`<Button-5>`) povsod, sistemu primerne pisave, ikone oken PNG (`root.iconphoto`), sporočila `dll_missing`, ki niso vezana na sistem, in izvedljiv zaganjalnik iz izvorne kode `start.sh`.
- **Samodejno pakiranje za več platform in CI na 4 sistemih (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Generator ikon samo s standardno knjižnico, ki naredi `assets/icon.ico`, `assets/icon.png` (256×256) in Applovo `assets/icon.icns` (16–512 px).
  - Vsaka izdaja zdaj zgradi, na hitro preizkusi in objavi **8 datotek** na 4 domorodnih strežnikih GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` in `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc podpisan paket `.app` + simbolna povezava `Applications` + navodilo za prvi zagon)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (prenosno + `install.sh` / `uninstall.sh` / `.desktop`) in `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (prenosno + `install.sh` / `uninstall.sh` / `.desktop`) in `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP izvorne kode in paket GHCR:** `steam-idle-automation-0.3.8.zip` in `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Popravljeno
- **Tabela dosežkov in vrsta za zagon se zdaj ujemata 1 : 1 (brez skokov ob kliku na Zaženi) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Prej so bile igre, ki so že v `achievements_done.json` in so imele še preostale dosežke, zaščitene s strežnikom, ali dosežke DLC-jev (npr. `244 / 1001`), pred klikom na Zaženi še vedno prikazane kot **`○ open`** na vrhu tabele **🏆 Dosežki** – ob kliku na Zaženi pa preskočene, zato je ves seznam skočil na povsem druge igre in ob Ustavi spet nazaj.
  - Ti že obdelani naslovi zdaj dobijo svoje jasno stanje **`✔ checked (protected)`** (`ROW_CHECKED`) tik pod res odprtimi naslovi, zato se odprte vrstice, prikazane pred zagonom, 1 : 1 ujemajo z `select_achievement_games()` (v natanko izbranem vrstnem redu) in ob zagonu ali ustavitvi nikoli ne skočijo, ploščica **Končano** pa se ujema s točnim preostalim številom.
- **Priročni meni z desnim klikom v pregledni tabeli (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Desni klik na poljubno igro s stanjem **`✔ checked (protected)`** / **`✔ done`** v **🏆 Dosežkih** ponudi **↻ Znova preveri dosežke** (odstrani jo iz `achievements_done.json` in jo v živo postavi v vrsto, če tek dosežkov deluje), poleg tega pa **🌐 Odpri stran v trgovini Steam** in **📋 Kopiraj AppID**.

## [0.3.6] – 2026-12-14

### Dodano
- **Nastavljiv vrstni red odklepanja in pregleda dosežkov (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nov spustni seznam **Vrstni red** tik nad tabelo **🏆 Dosežki** (in usklajen v **Nastavitve → Dodatki**), shranjen kot `achievements_order` v `config.json`, podpira **7 načinov razvrščanja**:
    - **📈 Napredek (najbližje 100 %)** *(privzeto)*
    - **🏆 Najprej največ dosežkov (veliko → malo)** – od največ dosežkov na igro do najmanj
    - **🏆 Najprej najmanj dosežkov (malo → veliko)**
    - **🎯 Najprej največ odprtih dosežkov**
    - **🔤 Ime (A → Ž)** in **🔤 Ime (Ž → A)**
    - **🎲 Naključno** – ob osveževanju ostane enako, z lastnim gumbom **🔀 Znova premešaj**, ki ob kliku naredi nov naključni vrstni red
  - **Preurejanje vrste v živo in natančno ujemanje tabele:** sprememba vrstnega reda (ali klik na **🔀 Znova premešaj**) takoj posodobi pregledno tabelo, pogovorno okno s predogledom vrste in vsako **pravkar tekočo** vrsto dosežkov (`Scheduler.reorder_pending`), ne da bi prekinila dejavne igre; na novo prevzete ali najdene igre se same uvrstijo v izbrani vrstni red, čakajoče vrstice pa so prikazane v natančnem vrstnem redu izvedbe.

## [0.3.5] – 2026-12-14

### Popravljeno
- **Neuspeli naključni preizkusi in preizkusi premora se takoj vrnejo na prvotno mesto (brez obtičalih zelenih vrstic) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Prej so naključni preizkusi v `run_deep_sanity_probe()` oddali `CLAIM_CLAIMING` (ki paket zeleno pripne na vrh seznama **🎁 Brezplačni paketi**) in tega ob neuspehu niso nikoli ponastavili, zato so se zavrnjeni naključni preizkusi skozi kroge premorov trajno kopičili na vrhu seznama.
  - Neuspeli naključni preizkusi (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) in neuspeli preizkusi premora v ozadju iz globine kataloga zdaj takoj oddajo `"waiting"`, zato se vsak zavrnjeni paket vrne točno na prvotno razvrščeno mesto (`○ Waiting`), ne da bi bil pripet na vrh.
  - Odpravljeno tekmovanje med delovno nitjo in vmesnikom v `_upsert_free_row(..., update_state=False)`, zato čakajoče risanje `CLAIM_CLAIMING` ne more več prepisati stanja, ki ga je delovna nit že vrnila na `"waiting"`; poleg tega se ob novem začetku po premoru ali ob ustavitvi zaporedja počistijo vsa zaostala stanja `CLAIM_CHECKING` / `CLAIM_CLAIMING`.
- **Jasnejše barve stanja v tabeli brezplačnih paketov (`src/steam_idle/app.py`):**
  - **Topla jantarna (`#f0b429`)** se zdaj uporablja za zahteve na poti (`⏳ Checking…` / `▶ Adding…`), **zelena (`#a4d007`)** pa je strogo pridržana za pakete, ki so bili **res dodani** (`✔ Added`) – tako preizkusi na poti niso več videti kot dodani paketi.

## [0.3.4] – 2026-12-14

### Izboljšano
- **Naključni preizkus po vsem katalogu proti gručam 3 ali več blokiranih brezplačnih paketov (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Pred začetkom premora zaradi 50 na uro po 3 zaporednih zavrnitvah Steama (`HTTP 500`) prevzemnik zdaj preizkusi do **2 sveža naključna paketa** iz **vsega** preostalega kataloga (ob vsakem poskusu čisto nov naključni paket, nikoli že poskušenega).
  - Če naključni paket uspe (`CLAIM_OK`), je 100-odstotno dokazano, da Steam **ni** v premoru: vse 3 zaporedne zavrnitve se takoj štejejo k meji 3× za samodejni preskok in prevzemanje se nadaljuje brez lažnega premora – tudi kadar 3, 10 ali več regijsko ali starostno zaklenjenih paketov stoji drug za drugim čisto na vrhu kataloga (in celo če naključni preizkus št. 1 po smoli zadene še en blokiran vnos!).
  - Tudi samodejni preizkusi premora naključno vzorčijo ves preostali katalog, zato nobena gruča na začetku ne more zavreti zgodnjega zaznavanja konca premora.
- **Čistejši povzetek nastavitev v `debug_log.py`:** izpopolnjen regularni izraz za zakrivanje `sessionid=` / `steamLoginSecure=`, da se že očiščeni nadomestki, kot je `free_sessionid=<set len=24>`, ne prepišejo dvakrat, vsaka prava poverilnica pa je še vedno zakrita.

## [0.3.3] – 2026-12-14

### Dodano
- **Ročni preskok brezplačnih paketov v priročnem meniju z desnim klikom (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Desni klik na poljubno vrstico v **🎁 Brezplačnih paketih** jo takoj izbere in odpre temen priročni meni v slogu Steama z možnostmi **⏭ Preskoči paket** (ali **↻ Razveljavi preskok**, če je že preskočen), **🌐 Odpri stran v trgovini Steam** in **📋 Kopiraj AppID / SubID**.
  - **Deluje v živo tudi med dejavnim premorom:** za niti varna živa plast ročne preskoke prenese neposredno v tekoče zaporedje brezplačnih paketov ali zanko preizkusov premora, zato je obtičali paket preskočen že ob naslednjem preizkusu, brez ustavitve ali novega zagona.
  - **Lastna kategorija »👤 Ročno preskočeno« (`SKIP_CAT_MANUAL`):** shranjena v `claimed_free.json`, v glavni tabeli pravilno prikazana kot *Preskočeno – ročno preskočeno* (tudi po novem zagonu) in našteta pod svojo barvno kategorijo in filtrom v klikljivem oknu s podrobnostmi **`X skipped ↗`** (z **↻ Znova poskusi izbrane** z enim klikom).

## [0.3.2] – 2026-12-14

### Izboljšano
- **Vedno vidni, večji in kontrastni drsniki za orjaške kataloge (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Ročaj velik najmanj 10 % (`MIN_THUMB_FRACTION = 0.10`):** tudi pri 25.000–100.000+ vrsticah v **🎁 Brezplačnih paketih** ročaj drsnika ostane prijetno velik (približno 35–45 px visok), namesto da bi se skrčil na mikroskopskih 1–2 px, hkrati pa linearno zajema ves seznam od vrstice št. 1 do čisto zadnje.
  - **Stalen, širši (približno 19 px) in kontrasten videz:** jekleno moder ročaj (`#5a84ab` s 3 črtami za oprijem, ki se ob prehodu ali vlečenju posvetli v `#7cc7f4` / `#66c0f4`) na temni progi `#12161d` – nikoli se ne zlije s podlago in se ne skrije sam.
  - **Povsod postavitev brez odrezanih drsnikov:** navpični drsniki se v `VirtualTable`, nastavitvah, oknu preskočenih in oknih vrst postavijo najprej (`side="right"`), domorodni samoskrivajoči se drsnik `ScrolledText` na zavihku Dnevnik pa je zamenjan z istim stalnim `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Dodano
- **Samodejni preskok neprevzemljivih ali regijsko zaklenjenih brezplačnih paketov po 3 potrjenih zavrnitvah (`src/steam_idle/freepackages.py`):**
  - Če posamezen brezplačni paket zaradi napake Steama (npr. `HTTP 500` zaradi regijske omejitve, starostne zapore ali pokvarjene licence) sam ne uspe **3-krat** (nastavljivo prek `Auto-skip after failures`, `0 = off` v **Nastavitve → Brezplačni paketi**), je samodejno preskočen in shranjen v `claimed_free.json`, zato ne zapira več začetka vrste.
  - **100-odstotno varno med premorom:** števec zavrnitev se poveča **samo**, ko v istem teku pozneje uspe drug prevzem (`CLAIM_OK`), kar dokaže, da Steam ni v premoru zaradi 50 na uro – veljavni paketi, ki so bili med pravim premorom zavrnjeni skupaj, niso nikoli pomotoma preskočeni. Ponovni poskusi posameznih neuspehov se varno prepletajo z delujočimi paketi, preizkusi premora pa se premikajo mimo že neuspelih vnosov, zato noben pokvarjen paket ne more zavreti zgodnjega zaznavanja konca premora.
- **Klikljivo okno s podrobnostmi »Preskočeno ↗« pod »Dodano« (`src/steam_idle/app.py`):**
  - Klik na **`X skipped ↗`** tik pod ploščico **Dodano** v **🎁 Brezplačnih paketih** odpre pregled z iskanjem in filtrom po kategorijah, ki našteje **vsak** preskočeni paket z njegovim AppID/SubID, kategorijo (**✖ Zavrnjeno (3×)**, **🔒 Potrebna osn. igra**, **– Ni brezplačnega SubID**, **● Že v lasti**), točnim razlogom in časom.
  - Vključuje **dvojni klik / `Enter`** za odprtje strani paketa v trgovini Steam ter gumba **↻ Znova poskusi izbrane** in **↻ Znova poskusi vse zavrnjene** z enim klikom.

## [0.3.0] – 2026-12-14

### Dodano
- **Nastavljivo neprekinjeno beleženje za odpravljanje napak (`src/steam_idle/debug_log.py`):**
  - **Tri ravni dnevnika**, ki jih izberete v **Nastavitve → Dodatki** in neposredno v orodni vrstici zavihka **📜 Dnevnik** (velja takoj in se shrani v `config.json`):
    - **Izklopljeno (`off`):** na disk ne zapiše čisto ničesar (datoteka dnevnika sploh ne nastane).
    - **Samo pomembno (`important`, privzeto):** zabeleži začetek in konec seje, spremembe nastavitev in shranjevanja, nalaganja knjižnice, zagone, ustavitve, pripravljenost in povzetke, opozorila, napake in neulovljene izjeme.
    - **Vse (`all`):** celotna diagnostična sled skozi vse dele (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` HTTP trgovine, ponovitve, 429, SubID, prevzemi in preizkusi premora, `cleanup`, lovilci izjem `crash`/`tk`).
  - **Ena neprekinjena datoteka s praznimi vrsticami med sejami:** vsi zapisi se zaporedoma dodajajo v `steam_idle.log` (ob novem zagonu se nikoli ne prepiše); vsak nov zagon vstavi **3 prazne vrstice** in jasno glavo seje (različica, PID, sistem, Python, raven, podatkovna mapa).
  - **Samodejno zakrivanje skrivnosti:** ključi spletnega API-ja Steam, `sessionid`, `steamLoginSecure` in surovi žetoni Steam se pred zapisom na disk ali prikazom v vmesniku vedno zakrijejo (`<REDACTED>`).
  - **Nadgrajena orodna vrstica zavihka 📜 Dnevnik:** preklop ravni v živo, neobvezno potrditveno polje **Tukaj pokaži podrobnosti za odpravljanje napak** (za spremljanje sledi `[DEBUG/...]` v oknu), živ prikaz poti in velikosti datoteke ter gumbi **📄 Odpri datoteko dnevnika**, **📂 Odpri mapo**, **🧹 Počisti okno** in **🗑 Počisti datoteko**.

## [0.2.9] – 2026-12-14

### Popravljeno
- **Zajem piškotkov pri prijavi v mini brskalniku z Microsoft Edgem v Windows 11 (`src/steam_idle/steam_login.py`):**
  - V Windows 11 je zaganjalnik združljivostne plasti Edga ustvaril podrejeni proces (`--edge-skip-compat-layer-relaunch`) in prvotni PID po približno 0,3 s končal, zato je `capture_steam_login()` sporočil »preklicano«, čeprav je prijavno okno ostalo odprto, in piškotkov po prijavi ni nikoli zajel.
  - Zdaj poda `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` in `--no-service-autorun`, življenje mini brskalnika spremlja prek CDP (`/json/list` in WebSocket), namesto da bi zaupal PID-u zaganjalnika, ločeni primerek obzirno zapre prek CDP `Browser.close` (brez osirotelih procesov in s čisto zapisanimi piškotki), pred zagonom počisti zastarelo zaklepanje `steam_login_profile` in pred samodejnim zaprtjem odpre običajno začetno stran trgovine Steam namesto `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Dodano
- **Vgrajena prijava v Steam z mini brskalnikom in samodejno podaljšanje 24-urne seje (`src/steam_idle/steam_login.py`):**
  - **Gumb `🌐 Steam Login` z enim klikom** neposredno v **🎁 Brezplačnih paketih** in pod **Nastavitve → Brezplačni paketi** – nič več ročnega brskanja za `sessionid` in `steamLoginSecure` v razvijalskih orodjih brskalnika (F12)!
  - Odpre čisto okence mini brskalnika brez robov (z Microsoft Edgem, ki je v Windows že nameščen, ali s Chromom/Bravom) neposredno na Valvovi uradni strani `store.steampowered.com/login/` z ločenim profilom (`Documents\Steam Idle Automation\steam_login_profile`). Deluje z geslom, Steam Guardom in kodo QR mobilne aplikacije Steam; oba piškotka samodejno zajame in preveri prek CDP, dostopnega samo krajevno, in mini brskalnik zapre sam.
  - **Samodejno nočno podaljšanje 24-urnega piškotka:** ko v mini brskalniku enkrat označite Steamovo polje *»Remember me«*, zaporedje brezplačnih paketov potekle 24-urne žetone `steamLoginSecure` samodejno in tiho podaljša v ozadju (`--headless=new`) ter teče 24/7 brez prekinitve. V nastavitvah je gumb **✖ Počisti profil prijave** za čisto odjavo kadar koli.

## [0.2.7] – 2026-12-14

### Dodano
- **Poudarjanje cele vrstice in povezava do trgovine Steam z dvojnim klikom v vseh preglednih tabelah (`VirtualTable`):**
  - Klik na poljubno vrstico v **🎁 Brezplačnih paketih**, **⏱ Času igranja** ali **🏆 Dosežkih** poudari celo vrstico od leve proti desni (`#2e5c8a`), izbira pa ostane prilepljena na natanko to igro tudi med drsenjem ali preurejanjem v živo.
  - Dvojni klik na vrstico (ali tipka `Enter`) odpre stran igre ali paketa v trgovini Steam neposredno v brskalniku (`store.steampowered.com/app/<appid>/` ali `/sub/<subid>/`).

### Popravljeno
- **Sesutje procesa `UnicodeEncodeError: 'charmap'` v zapakiranem `.exe` (`entry.py` in `worker.py`):** vsiljen UTF-8 z `errors="replace"` na `stdout`/`stderr`, dodana nadomestna pot z medpomnilnikom UTF-8 v `say()` in zavarovan zagon `--worker`, zato imena dosežkov z nelatiničnimi znaki ali emojiji nikoli več ne sprožijo okna z izjemo PyInstallerja.
- **Popolna, 100-odstotna pokritost kataloga brezplačnih paketov (`29,082 / 29,082` namesto `20,704 / 29,082`):** listanje po vsem katalogu pri preiskovanju po ustreznosti in največ dosežkih je preklopljeno na Valvov deterministični vrstni red `Released_DESC` (odpravi približno 15–35 % dvojnikov med stranmi zaradi premikajočega se Steamovega kazala ustreznosti), nepopolni stari vnosi predpomnilnika pa se samodejno nadgradijo, pri čemer ostanejo vsa shranjena števila dosežkov.
- **Nočni potek seje Steam, ki ne blokira, in samodejno osveževanje `sessionid`:** pred ustavitvijo zaradi `CLAIM_AUTH_ERROR` `claim_free_license` zdaj enkrat znova preveri `verify_session()`, da osveži zamenjane piškotke `sessionid` ali izključi prehodne motnje; če piškotki ponoči res potečejo (Steamova omejitev približno 24 h), brezplačni paketi pokažejo opozorilo v vrstici stanja in znački, namesto da bi vmesnik zamrznili s pogovornim oknom, čas igranja in dosežki pa tečejo naprej.

## [0.2.6] – 2026-12-14

### Popravljeno
- **Preiskovanje brezplačnih paketov se ne ustavi več po nekaj tisoč vnosih (`src/steam_idle/freepackages.py`):**
  - **Potrpežljivo samodejno nadaljevanje ob `HTTP 429` z odštevanjem v živo:** Valvovo iskanje po trgovini hitre zahteve po približno 20–30 straneh za 1–3 minute omeji (kar je prej preseglo mejo zamika 30 s in preiskovanje prekinilo). Zdaj se predpomnilnik takoj shrani, tempo strani se prilagodljivo upočasni (osnova `0.4 s`, po 429 previdno počasneje), Valvova omejitev se samodejno prečaka (`15 s → 30 s → 60 s …`) z odštevanjem v živo in preiskovanje se gladko nadaljuje do 100 % (ali do ročnega premora).
  - **Okrevanje po prehodnih omrežnih napakah, `IncompleteRead` in praznih straneh sredi kataloga:** zdaj ujame `http.client.HTTPException` (npr. `IncompleteRead`), samodejno ponovi odgovore `5xx`, s potekom časa ali z odrezanim JSON-om, ponovi prazne strani, prejete sredi kataloga, namesto da bi preiskovanje prezgodaj razglasil za končano, in v niti vmesnika ujame vsako nepričakovano izjemo, zato se preiskovanje nikoli ne konča potihem.

## [0.2.5] – 2026-12-14

### Dodano
- **Samodejno osveževanje ob zagonu in med tekom ter pripravljenost za nove igre:**
  - **Sveža knjižnica ob zagonu:** klik na **▶ Zaženi** v **⏱ Času igranja** ali **🏆 Dosežkih** zdaj vedno najprej prinese najnovejšo knjižnico Steam (pri dosežkih tudi svež napredek dosežkov), zato so na novo dodane igre takoj upoštevane.
  - **Redno samodejno osveževanje v živo (`auto_refresh_minutes`, privzeto `3 min`, `0 = off`):** medtem ko čas igranja ali dosežki tečejo ali so v pripravljenosti, se knjižnica samodejno osvežuje v ozadju (z varnim združevanjem razlik, zato se napredek nikoli ne šteje dvakrat in ne utripa nazaj), na novo najdene igre pa gredo takoj v vrsto tekočih razporejevalnikov.
  - **Takojšnje prebujanje z brezplačnimi paketi:** ko **🎁 Brezplačni paketi** prevzamejo nove igre, umirjeno osveževanje v ozadju samodejno zbudi **🏆 Dosežke** in **⏱ Čas igranja**, zato se nove igre brez prehoda odklepajo in idlajo.
  - **Način pripravljenosti (`watch_for_new_games`, privzeto vklopljen):** ko čas igranja ali dosežki končajo vse odprte igre (ali začnejo z 0 odprtimi), ostanejo v **⏸ Pripravljenosti** (jantarna značka v glavi + odštevanje do naslednjega preverjanja v živo) in čakajo na nove igre, dokler ročno ne kliknete **■ Ustavi**. **Znova naloži** zdaj deluje tudi v živo med teki in pripravljenostjo.

## [0.2.4] – 2026-12-14

### Dodano
- **Navidezne tabele za ves katalog (`src/steam_idle/virtual_table.py`) – po VSEH paketih drsite s 60 sličicami na sekundo:**
  - **🎁 Brezplačni paketi:** stara omejitev prikaza na 450 vrstic (meje `active`/`pending`/`done`) je povsem odstranjena. Vsak naložen in uvožen paket (10.000–66.000+ vnosov) je zdaj v drsnem seznamu – v vrstnem redu dejavni → vsi odprti/čakajoči → vsi dodani/preskočeni → vsi že v lasti – z novim stolpcem mesta **`#`** in živim prikazom vidnega obsega (`Rows 1–18 of 66,122`).
  - **⏱ Čas igranja in 🏆 Dosežki:** tudi pregledna tabela knjižnice zdaj stoji na `VirtualTable`, zato knjižnice z več kot 10.000 naslovi tečejo gladko in brez zatikanja.
  - **Hitro predpomnjeno preverjanje lastništva:** krajevno preverjanje lastništva iz Steamove datoteke `packageinfo.vdf` je predpomnjeno (veljavnost 30 s, razveljavi se ob novem nalaganju knjižnice), zato pretakanje več kot 66.000 paketov v realnem času nikoli ne zaustavi niti vmesnika.

## [0.2.3] – 2026-12-14

### Dodano
- **Prilagodljiv predvideni konec v vseh 3 načinih (`src/steam_idle/eta.py` + trajna `eta_stats.json`):**
  - **⏱ Čas igranja:** preostalo trajanje ter pričakovani datum in uro konca (`Today HH:MM`, `Tomorrow HH:MM`, dan v tednu ali datum) pokaže že vnaprej in v živo med tekom, ob upoštevanju skupnih 32 mest in umerjenega dodatnega časa procesov (ali `∞` v neskončnem načinu).
  - **🏆 Dosežki:** iz znanega števila odprtih dosežkov na igro, nastavljenega zamika in naučenega dodatnega časa odjemalca Steam na igro pokaže ocenjeno trajanje, čas konca, število iger na uro in stopnjo natančnosti (`rough` → `learning` → `precise`).
  - **🎁 Brezplačni paketi:** lastna ploščica **Predvideni konec (vse odprto)** s takojšnjo grobo oceno ob začetku, zaščito pred sunkom v prvih 90 sekundah okna 50 na uro in prilagajanjem ritma po empiričnem Bayesu skozi ure in večdnevne teke, shranjenim v `Documents\Steam Idle Automation\eta_stats.json` (tako po 2 ali več dneh teka predvideni konec tudi po novih zagonih odraža vaš resnični dolgoročni ritem), ter **predvideni konec preiskovanja** v živo med `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Dodano
- **Skupnih 32 mest Steama (`SteamSlotPool`) in povsem neodvisen zagon / ustavitev:**
  - **⏱ Čas igranja**, **🏆 Dosežke** in **🎁 Brezplačne pakete** je zdaj mogoče zagnati in ustaviti povsem neodvisno – ustavitev enega ne ustavi več drugih, čas igranja in dosežki pa lahko tečejo hkrati ter si brez navzkrižja AppID delijo Valvovo trdo omejitev 32 procesov.
  - Živo **opozorilo o 32 mestih** v nastavitvah in v znački v glavi, kadar skupna razdelitev doseže `32 / 32` (npr. `31 Playtime + 1 Achievements`): opozori, da se nobeni dodatni pravi igri, zagnani v Steamu, čas igranja ne bo štel.
- **Neomejene ure na prehod (`hours_per_game = 0`) in neskončni način:**
  - Če **Največ ur na prehod** nastavite na `0`, omejitev na prehod odpade in velja samo še **Ciljni čas igranja** (vsaka igra teče naravnost do cilja + 6 min).
  - Če na `0` nastavite **Največ ur na prehod** in **Ciljni čas igranja**, se vklopi neskončno idlanje (`∞`) do ustavitve, z jasnim opozorilom v nastavitvah, da se igre ne bodo samodejno menjavale.
- **Naložite VSE brezplačne pakete v realnem času + trajni predpomnilnik na disku (`Documents\Steam Idle Automation\free_cache.json`):**
  - Pretaka **vse** ustrezne brezplačne pakete (brez omejitve 250 vnosov!) po straneh s 100 vnosi, sproti pridobiva dosežke in tabelo v živo padajoče preureja, ko prihajajo naslovi z več dosežki, ob novem zagonu ali menjavi filtra takoj napolni iz predpomnilnika ter podpira premor in nadaljevanje (`⚡ Load ALL` / `🔄 Rescan`).
  - Prevzemanje zdaj teče neprekinjeno (`free_batch_size = 0` privzeto) naravnost iz v živo razvrščenega kataloga, medtem ko prihajajo nove strani, in `Batch x/50` nadomesti s skupnim trakom napredka čez vse ustrezne pakete.

### Spremenjeno
- **Staro potrditveno polje »Odkleni dosežke« je odstranjeno iz Nastavitve → Dodatki:** idlanje časa igranja in odklepanje dosežkov sta zdaj 100-odstotno čisto ločena s svojima pogledoma v pregledu.

## [0.2.1] – 2026-12-13

### Dodano
- **Samodejni preizkus premora (`free_cooldown_probe_enabled`, privzeto vsakih 60 s):**
  - Nastavljivo pod **Nastavitve → 🎁 Brezplačni paketi – samodejno zaporedje in premor**: med Valvovim drsečim premorom 50 na uro prvi zavrnjeni paket preizkusi vsakih N sekund (privzeto 60 s). Če se mesta sprostijo prej (npr. po prejšnjem dodajanju paketov v brskalniku ali na SteamDB), se prevzemanje takoj nadaljuje, namesto da bi čakalo polnih 61 minut.
- **Nadaljevanje od začetka po premoru brez izgub (`probe_cooldown_ready` in `rejected_items`):**
  - Vsak paket, zavrnjen med premorom ali tik pred njim (zaradi izrecne omejitve ali zaporednih zavrnitev HTTP 500), se ohrani in po koncu premora poskusi znova od indeksa 0 v padajočem vrstnem redu dosežkov – nobena igra nikoli ne ostane zadaj.

### Spremenjeno
- **🎁 Brezplačni paketi so se preselili v pregled kot 3. pogled (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Čistejša glavna navigacija (`Overview`, `Settings`, `Log`) ter eleganten, strnjen pregled brezplačnih paketov z iskanjem in filtri, ki pusti kar največ prostora za živo tabelo s 6 stolpci.
- **Nastavitve spletne seje in samodejnega zaporedja so preseljene v nastavitve:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, shranjevanje piškotkov, omejitve serije, premora in zamika, razmik samodejnih preizkusov in stopnje zaporedja so zdaj pregledno pod **Nastavitve**, dosegljive z enim klikom prek **⚙ Seja in zaporedje**.

## [0.2.0] – 2026-12-13

### Dodano
- **Podroben živ pregled na zavihku 🎁 Brezplačni paketi:**
  - Polna barvno označena pregledna tabela s 6 stolpci (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), ki se posodablja v živo na mestu (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), s trakom napredka serije in dobro vidno pasico z odštevanjem premora.
- **🏆 Razvrščanje najprej največ dosežkov (`achievements_desc`, privzeto pri predlogah z dosežki):**
  - Točno skupno število dosežkov za brezplačne pakete, ki jih nimate, pridobi v približno 2 s (`IPlayerService/GetTopAchievementsForGames/v1` po 100 s ključem API ali vzporedno javni `GetGlobalAchievementPercentagesForApp/v2` brez ključa) in kandidate razvrsti strogo padajoče, zato so igre z največ dosežki prevzete prve.
- **Gumb ✔ Preizkusi sejo in samodejno preverjanje ob zagonu (`verify_session`):** vaša piškotka `sessionid` + `steamLoginSecure` potrdi na `store.steampowered.com/account/licenses/`, pokaže ime prijavljenega računa in samodejno osveži `g_sessionID`.

### Popravljeno
- **Ravnanje s sejo prek CookieJar (odpravi zanko preusmeritev 302, zaradi katere so bile vse strani trgovine preskočene):** `SteamWebSession` zdaj uporablja pravi `http.cookiejar.CookieJar`, zato Steamove preusmeritve s `Set-Cookie` čisto uspejo in vsaka stran igre free to play ob prijavi najde svoj točni `AddFreeLicense(subid)`.
- **Natančno zaznavanje Steamovega premora 50 na uro:** kot premor prepozna HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, angleška in nemška sporočila o omejitvi ter 3 zaporedne zavrnitve (npr. HTTP 500) – in omejenih ali neuspelih vnosov nikoli ne pokoplje trajno v `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Dodano
- **Zavihek 🎁 Brezplačni paketi in samodejno zaporedje (neprekinjeno teče v ozadju – nikoli se ne ustavi kot zavihek brskalnika):**
  - **Podrobno iskanje brezplačnih paketov v trgovini Steam s filtri:**
    - Predloge z enim klikom: **📦 VSI paketi** (~66 tisoč+), **🎮 Vse brez demo različic** (~29 tisoč+), **🏆 Brez demo različic + dosežki** (~10 tisoč+) in **🎯 Igre + dosežki** (~7,6 tisoč+).
    - Natančna potrditvena polja za vrste (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filtri lastnosti (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), neobvezno iskanje po ključni besedi, razvrščanje (`Relevance`, `Newest first`, `Best rated`) in živa tabela predogleda.
  - **Uvoz s SteamDB / po SubID:** prilepite SubID-je ali skript s strani `https://steamdb.info/freepackages/` – čisto izlušči SubID-je in pakete, ki jih že imate, preskoči neposredno prek `appcache/packageinfo.vdf` (<10 ms).
  - **Prevzemnik `AddFreeLicense`, ki pozna omejitev:** upošteva Valvovo omejitev 50 brezplačnih paketov na uro, z nastavljivo velikostjo serije (privzeto 45), premorom (privzeto 61 min), zamikom zahtev, obravnavo HTTP 429 in shranjevanjem v `claimed_free.json`.
  - **Samodejno zaporedje od začetka do konca:** brez prehoda poveže **1. Dodaj brezplačne pakete → 2. Znova naloži knjižnico → 3. Odkleni dosežke → 4. Idlaj čas igranja**, po želji v **neprekinjeni zanki**, ki urni premor prečaka v ozadju in samodejno prevzame naslednjo serijo.
  - **Spletna seja Steam z zasebnostjo na prvem mestu:** `sessionid` in `steamLoginSecure` privzeto ostaneta samo v RAM-u (nikoli v dnevniku in nikoli zapisana v `config.json`, razen če izrecno vklopite *Shrani piškotke*).

## [0.1.8] – 2026-12-13

### Dodano
- **Samodejno čiščenje ostankov Steama (`cleanup_steam_leftovers`, privzeto vklopljeno):**
  - Ko proces konča z **nenameščeno** igro (brez `appmanifest_<appid>.acf` v kateri koli knjižnici Steam), program samodejno počisti prazno ogrodje mape `steamapps/shadercache/<appid>` (0 datotek) in osiroteli registrski ključ `HKCU\Software\Valve\Steam\Apps\<appid>`, ki ga je ustvaril Steam – zares nameščenih iger in nepraznih predpomnilnikov se nikoli ne dotakne.
- **Gumba za vzdrževanje Steama z enim klikom v nastavitvah:**
  - **🧹 Zdaj počisti ostanke Steama** počisti prej nabrane prazne mape predpomnilnika senčilnikov in osirotele registrske ključe v vseh knjižnicah Steam.
  - **🔄 Znova zaženi Steam** obzirno znova zažene odjemalca Steam (`steam.exe -shutdown` → nov zagon brez odjave) in takoj odpravi Steamovo muho, da igre v pomnilniku kaže kot »nameščene«.
- Jasen namig v vmesniku (v pregledu, v nastavitvah in v dnevniku po teku), ki pojasni, da nenameščene igre, ki so v Steamu začasno videti kot »nameščene«, na disku zasedejo 0 bajtov in se takoj po novem zagonu Steama ponastavijo.

### Spremenjeno
- Procesi ne nastavljajo več `SteamOverlayGameId`, zato se Steamov prekrivni sloj ne pripenja po nepotrebnem na proces v ozadju brez okna.

## [0.1.7] – 2026-12-13

### Dodano
- **Neobvezna ključ API in SteamID64 (deluje takoj, brez nastavitev):**
  - Če ključ spletnega API-ja Steam ni vnesen, program dejavni račun Steam samodejno zazna iz `config/loginusers.vdf` (nadomestno iz `userdata/`), vso knjižnico naloži neposredno iz krajevnega predpomnilnika odjemalca Steam in krajevno shranjena števila dosežkov prebere iz `appcache/stats/*.bin` s hitrim preskočnim razčlenjevalnikom (<1 s za več sto iger).
  - Če je ključ API nastavljen, ostane dejaven v **hibridnem načinu** (spletni API Steam + krajevni predpomnilnik) za polne čase igranja iz oblaka z vseh naprav in 100-odstotno popolna števila dosežkov že vnaprej.
- Živ prikaz **Dejavni način** in primerjalno okno **ℹ️ Prednosti in slabosti** pod **Nastavitve → Račun Steam (neobvezno)** ter podrobna primerjalna tabela v `README.md`.

### Spremenjeno
- Prvi zagon ne vsili več zavihka Nastavitve, če ključ API ni nastavljen – knjižnica se takoj naloži iz krajevnega odjemalca Steam.

## [0.1.6] – 2026-12-13

### Dodano
- Ločena nastavitev **Iger hkrati (1–32)** za način za dosežke (`achievements_max_parallel`, privzeto: **1**), povsem neodvisna od omejitve hkratnih iger pri idlanju časa igranja.
- Živi predogled tempa, potrditveno okno in ploščica **Zdaj teče** (`0 / 1` v pogledu dosežkov in `0 / 30` v pogledu časa igranja) zdaj kažejo lastno omejitev za dosežke.

## [0.1.5] – 2026-12-13

### Popravljeno
- Klik na **Zaženi** v pregledu **🏆 Dosežki** zdaj neposredno začne način za dosežke (namesto da bi preklopil nazaj na čas igranja), napis na gumbu pa se samodejno prilagodi (**▶ Zaženi (čas igranja)** / **▶ Zaženi (dosežki)**).
- Dodan je živ predogled z navadnim besedilom pod **Nastavitve → Tempo dosežkov**, zato je razlika med `Max. per game (0 = all)` in `Delay (sec.)` jasna na prvi pogled.
- Idlanje časa igranja z vklopljenimi dosežki zdaj ne poizveduje več po statistiki pri igrah brez odprtih dosežkov, dosežki, zaščiteni s strežnikom, pa iger ne držijo več za vedno nedokončanih.

## [0.1.4] – 2026-12-13

### Dodano
- Popoln **pregled dosežkov** ob pregledu časa igranja, s preklopom neposredno na zavihku Pregled (**⏱ Čas igranja** | **🏆 Dosežki**):
  - Pokaže vsak naslov v vaši knjižnici – najprej tekoče igre, nato igre z odprtimi dosežki (najprej najbližje 100 %), končane igre (100 %), igre brez dosežkov, izvzete in filtrirane naslove – z `unlocked / total`, trakom napredka za vsako igro in stanjem.
  - Skupni trak napredka dosežkov čez vse štete igre z dosežki, ki pokaže končane igre in skupno `unlocked / total` dosežkov.
  - Samodejno nalaganje števil dosežkov za vso knjižnico v ozadju prek Steamovega API-ja za več iger naenkrat (`IPlayerService/GetTopAchievementsForGames/v1/`) ter živo posodabljanje tabele in napredka ob vsakem odklenjenem dosežku.
- **Pokaži seznam** se zdaj prilagodi dejavnemu pogledu (pokaže vrsto časa igranja ali igre z odprtimi dosežki in njihovim preostalim številom).

### Spremenjeno
- **🏆 Samo dosežki** samodejno preskoči igre, ki imajo že 100 % dosežkov (in igre z 0 dosežki), brez nepotrebnega zaganjanja procesov, prednost da igram, ki so najbližje 100 %, in pregled preklopi na **🏆 Dosežke**.

## [0.1.3] – 2026-12-13

### Dodano
- Nastavitve tempa dosežkov (za **Samo dosežki** in za idlanje časa igranja):
  - **Največ na igro** (`--achievements-max`, `0 = all`): omeji, koliko dosežkov se v enem teku odklene na igro. Igre s preostalimi zaklenjenimi dosežki v `achievements_done.json` niso označene kot končane, zato jih naslednji tek čisto nadaljuje.
  - **Zamik (s)** (`--achievements-delay`, `0 = instant`): med posameznimi dosežki počaka nastavljivo število sekund in po vsakem odklepu pokliče `StoreStats()`, zato Steam zabeleži različne čase, Ustavi pa se še vedno odzove takoj.
- V nastavitvah je mogoče izbrati skupno **mapo s podatki** (privzeto: `Documents\Steam Idle Automation` – skupna za namestitev, prenosni `.exe` in zagon iz izvorne kode), s preklopom med **Dokumenti (skupno)**, **Ob programu (prenosno)**, **AppData** in **Lastna mapa…** ter gumboma **Prebrskaj…** in **Odpri**. Obstoječe datoteke `config.json` / `done.json` / `achievements_done.json` se ob prvem zagonu samodejno uvozijo, izvirniki pa ostanejo.

### Spremenjeno
- Zavihek Nastavitve se zdaj drsi, zato sta Shrani in Ponastavi dosegljiva tudi na manjših zaslonih ali pri veliki povečavi DPI v Windows.

## [0.1.2] – 2026-12-13

### Popravljeno
- Dosežki zdaj delujejo tudi s kopijami `steam_api64.dll` iz SDK 1.35–1.49, ki ne izvažajo `SteamAPI_SteamUserStats_v011` ali `SteamUserStats()`: ovojnica `ISteamUserStats` zdaj dobi prek `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` z natančno različico ABI, zaznano iz izvozov DLL-ja (kar prepreči neskladja tabel vtable).
- `load_stats()` zdaj počaka, da stanje dosežkov uporabnika res pride iz Steama (ne samo število iz sheme), po potrebi po obdelavi povratnih klicev enkrat ponovi `StoreStats()` in pri samodejnem iskanju preskoči prastare DLL-je izpred 1.24 brez ploskih izvozov za dosežke.

## [0.1.1] – 2026-12-13

### Popravljeno
- Potek dela za izdaje v Windows zdaj hitre preizkuse izvedljivih datotek zažene prek `python packaging/build.py --smoke-test` (`subprocess.run`) namesto prek PowerShella, zato se prenosni `.exe` in namestitveni `.exe` zanesljivo naložita v GitHub Releases.

## [0.1.0] – 2026-12-13

### Dodano
- Bralnik krajevne knjižnice odjemalca Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` in `userdata/<id>/config/localconfig.vdf`): najde brezplačne licence, malo igrane ali neigrane igre ter aplikacije in orodja v lasti, ki jih spletni API Steam izpusti, skupaj z njihovim resničnim krajevnim časom igranja in oznakami dosežkov.
- Izvedljivi datoteki za Windows, pripravljeni za uporabo – namestitev Pythona ni potrebna:
  - **Prenosno** (`SteamIdleAutomation-v0.1.0-portable.exe`): en sam samostojen `.exe`, ki nastavitve, napredek in dnevnike hrani tik ob sebi.
  - **Namestitev** (`SteamIdleAutomation-v0.1.0-setup.exe`): namestitev Inno Setup z vnosom v meniju Start, neobvezno bližnjico na namizju, odstranjevalnikom in čisto shrambo uporabniških podatkov v `%APPDATA%\Steam Idle Automation`.
- Samodejno iskanje `steam_api64.dll` v vaših nameščenih igrah Steam (prednost ima sodoben 64-bitni DLL s podporo za dosežke; DLL, ki ga ročno postavite ob program, ima še vedno prednost pred vsem).
- Ikona programa (`assets/icon.ico`), krajevni skript za gradnjo (`packaging/build.py`) in samodejne gradnje izdaj za Windows v GitHub Actions.

### Spremenjeno
- Zapakirani izvedljivi programi procese v ozadju poganjajo prek `--worker` namesto `python -m steam_idle.worker`.
- Povzetek knjižnice v dnevniku zdaj šteje vse krajevno najdene aplikacije in orodja, ne samo nameščenih.

## [0.0.9] – 2026-12-13

### Dodano
- Več virov: brezplačne licence (`include_free_sub`), naslovi, ki jih Valve še ni pregledal, vsaka aplikacija, orodje in program, nameščen v kateri koli mapi knjižnice Steam, in vaši lastni AppID-ji.
- Filtri v pregledu: Igre, Brezplačno, Aplikacije in orodja, Lastni AppID-ji ter iskanje po imenu. Idlajo se samo naslovi, ki ustrezajo filtrom.
- Gumb 🔄 Znova naloži; knjižnica se samodejno naloži, ko se okno odpre.

### Spremenjeno
- Pregled vedno pokaže vso knjižnico: vrsto, ure (igrano / cilj), napredek v odstotkih in stanje (teče, čaka, odprto, končano, izvzeto, filtrirano) za vsak naslov. Tekoči naslovi so našteti prvi.
- Skupni trak napredka zdaj zajema vso knjižnico (izvzeti in filtrirani naslovi ne štejejo).

### Popravljeno
- Sporočilo o napaki pri nalaganju knjižnice je lahko sesulo okno, namesto da bi se prikazalo.

## [0.0.8] – 2026-12-13

### Dodano
- Gumb »🏆 Samo dosežki«: odklene vse dosežke vsake igre, ki jih ima, brez idlanja časa igranja. Vsaka igra je odprta samo nekaj sekund, največ nastavljeno število hkrati. Seznam izjem še vedno velja; igre brez dosežkov so preskočene.
- Ločena datoteka napredka `achievements_done.json`; seznam končanih pokaže odklenjene dosežke na igro, dnevnik pa skupno število za tek.
- Možnost procesa `--achievements-only`.

## [0.0.7] – 2026-12-13

### Spremenjeno
- »Preskoči igre nad« je zdaj **ciljni čas igranja**: vsaka igra teče samo, dokler ni tik čez cilj (+6 minut rezerve), npr. igrano 12,5 h in cilj 13 h → teče 0,6 h. »Ur na igro« je zdaj zgornja meja za en tek.
- Vrsta začne z igrami, ki so najbližje cilju. Seznam pokaže, kako dolgo bo tekla posamezna igra, ocena preostalega časa pa uporablja lasten čas teka vsake igre.
- Igra, ki jo zgornja meja prekine, ni označena kot končana, zato jo naslednji tek nadaljuje.

## [0.0.6] – 2026-12-13

### Dodano
- Živ pregled: tabela tekočih iger s stanjem, časom teka, preostalim časom in trakom napredka; ploščice za tekoče, čakajoče, končane in skupni preostali čas; skupni trak napredka; seznama »Naslednje na vrsti« in »Končano v tem teku«.
- Sodoben temen videz z zavihki (Pregled, Nastavitve, Dnevnik).

### Spremenjeno
- Nastavitve so razvrščene v skupine in pojasnjene; polje za preizkusni AppID je jasno označeno, da velja samo za gumb Preizkusi, pregled pa pove, da Zaženi samodejno naloži vso knjižnico.

## [0.0.5] – 2026-12-13

### Dodano
- Grafični vmesnik (`start.bat`): polja za ključ API (skrit), SteamID64, ure na igro, število iger hkrati, omejitev časa igranja, seznam izjem, dosežke in jezik; gumbi Preizkusi, Pokaži seznam, Zaženi, Ustavi in Ponastavi seznam končanih; živ dnevnik in vrstica stanja.
- Nalaganje knjižnice prek `IPlayerService/GetOwnedGames`, vključno z igranimi igrami free to play, z jasnimi sporočili ob napačnem ključu ali zasebnem profilu.
- Vrsta z do 32 hkratnimi igrami, ki preskoči končane, izvzete in dolgo igrane igre; napredek se shrani v `done.json`, nastavitve v `config.json`.
- Ocenjeno skupno trajanje v seznamu.
- Čista zaustavitev vseh iger ob Ustavi in ko se okno zapre.
- Datoteki dnevnika `steam_idle.log` (vmesnik) in `test_worker.log` (preizkusni skript).

## [0.0.4] – 2026-12-13

### Dodano
- Proces v ozadju `steam_idle.worker`: pri Steamu se prek `steam_api64.dll` (ctypes) prijavi z AppID igre, teče nastavljen čas in se čisto konča.
- Podpora za različne različice SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 in stari dostop; neobvezni `RequestCurrentStats`).
- Neobvezno odklepanje vseh dosežkov (`--achievements`, privzeto izklopljeno).
- Ustavitev prek datoteke za ustavitev, nadzora nadrejenega procesa ali Ctrl+C.
- `test_worker.bat`: preizkus z dvojnim klikom z AppID 480 (Spacewar) za 2 minuti.
- Samodejni testi z lažnimi knjižnicami Steam in potek dela za teste.

## [0.0.3] – 2026-12-13

### Popravljeno
- Potek dela za izdaje kodo zdaj prevzame z navadnim gitom, ker `actions/checkout` ne podpira repozitorijev SHA-256.

## [0.0.2] – 2026-12-13

### Dodano
- Ogrodje projekta: README, licenca MIT, `.gitignore`, seznam sprememb.
- Samodejni potek dela za izdaje in pakete (GitHub Actions).
- Navodila za namestitev in načrt razvoja.
- Prevodi datoteke README in seznama sprememb v 16 jezikov (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Dodano
- Prva objava: repozitorij s svojim README.
