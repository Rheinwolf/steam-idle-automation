# Popis promjena – Steam Idle Automation (Aplikacija za računalo)

> 🌍 [English](../../CHANGELOG-Python.md) · Hrvatski

Verzija koja ovdje nedostaje ne sadrži promjene ovog programa.

## [4.1.4] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Dodano – Demoverzije ostaju vani i imaju vlastitu kućicu
- **Aplikacije, alati i demoverzije odvojeno:** svatko sada ima vlastitu kućicu, svugdje gdje su se dosad birali zajedno. Demoverzije su u početku isključene, a kad ih nešto uključi, pojavi se mala napomena.
- **Prava provjera:** što je demoverzija, kažu podaci samog Steama, a ne naziv. Dok su demoverzije isključene, nijedna ne dobiva vrijeme igranja, kako god se pokrenula. I naslovi koje Steam ne prepoznaje čekaju, a ti vidiš koliko ih je.
- **Besplatni paketi:** svaki se paket prije dodavanja provjerava na demoverzije.
- **Testovi:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Ispravljeno – Program se više ne zamrzava
- **Nema više zastoja:** od v4.0.0 živi čvor i učitavanje slika igara mogli su zauvijek čekati jedno na drugo. Prozor se zamrznuo, procesor je radio na gotovo 100 %, a telefonska aplikacija javljala je da je računalo izvan mreže. Sada nijedno ne čeka drugo.
- **Čvor je zbog toga isključen?** Možeš ga opet uključiti.
- **Testovi:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Dodano – Kupi kartice koje nedostaju: dovrši započete skupove i vidi što to donosi tvojoj Steam razini
- **Dovrši što si započeo:** popis sada pokazuje samo ono što još nedostaje za sljedeću značku svakog skupa, pa od 22 kartice po skupu ostane pregršt. Broj do odabrane razine značke udaljen je jedan dodir.
- **Poredaj po svome:** najmanje kartica koje nedostaju, najjeftinije, najviše igrano ili po nazivu, sada i na telefonu.
- **Što donosi:** stranica kaže koliko znački i otprilike koliko novca treba za sljedeću Steam razinu te koliko XP-a daju svi otvoreni skupovi zajedno. Potpuni skupovi i kartice koje se još mogu dobiti besplatno broje se zasebno.
- **Testovi:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Dodano – Živi čvor na pregledu
- **Jedan pogled kaže što radi:** svaka pokrenuta igra je točka svjetla koja putuje čeličnim žicama, narančasta za sate i plava za postignuća. Zelena je na putu dok se dodaju besplatni paketi. Dok nešto radi, i sam se čvor njiše u prostoru; kad ništa ne radi, miruje kao hladan čelik i ne troši računalnu snagu.
- **Novosti kao svjetlo:** svako novo postignuće pošalje jednom kroz cijeli čvor plavi prsten svjetla, a svaki novi besplatni paket zeleni.
- **Tvoj izbor:** u postavkama pod „Dizajn” čvor se može kretati, mirovati ili biti isključen. U malom prozoru seli se u pločicu „Sada radi”, pa popis ne gubi nijedan redak.
- **Testovi:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Ispravljeno – Kupi kartice koje nedostaju: računalo učitava cijene svakog skupa
- **Sve, a ne samo prvih deset:** računalo sada malo-pomalo učitava cijene svih odgovarajućih skupova, bio telefon otvoren ili ne. Pita dovoljno polako za Steam, pa dugačak popis traje nekoliko sati, a nakon ponovnog pokretanja nastavlja gdje je stalo.
- **Stara cijena ostaje vidljiva, s datumom:** prije je nakon šest sati nestajala i vraćala se kao „cijena nepoznata”. Košarica se i dalje nikad ne puni starim cijenama; računalo najprije ponovno pita Steam.
- **Vidiš dokle je stiglo:** računalo i telefon pokazuju, na primjer, „120 od 507” i kažu zašto cijena još nedostaje.
- **Testovi:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Ispravljeno – Prozor ostaje nadohvat ruke kad se monitori isključuju i uključuju
- **Opet na svojem mjestu:** kad se monitori isključe ili uključe, Windows razbacuje prozor. Oko tri sekunde nakon što se sve smiri, program ga vraća tamo gdje je bio, na isti monitor.
- **Naslovna traka ostaje na zaslonu:** neke su stranice činile prozor višim od monitora, a rastao je prema gore, sve dok naslovnu traku više nitko nije mogao dohvatiti. To sada više ne može nijedna stranica.
- **Držanje tipke F11 broji se jednom:** prije se do 31 puta u sekundi izmjenjivao cijeli zaslon i prozor, a programska je traka treperila s njima.
- **Testovi:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Dodano – Vratilo se dvanaest sitnica iz starog prozora
- **Pita prije nego što zaboli:** „Izbriši profil prijave” sada najprije pita. A ako brišeš katalog Steama, pitanje unaprijed kaže da ponovno učitavanje traje oko pola sata.
- **Javlja se na vrijeme:** ako se postavke ne mogu spremiti, poruka ostaje dok ne uspije, a program svake minute pokušava ponovno. Zapisnik sada kaže kad prolaz prijeđe u pripravnost i zašto pokretanje još čeka cijene ili vremena prelaska.
- **Besplatni paketi:** isključi „Koristi pretraživanje Steam trgovine” pod „Vrste” i obrađuje se samo tvoj zalijepljeni SteamDB popis. Ispod popisa vidiš koji su reci na zaslonu.
- **Objašnjenja i tipka:** savjeti su se vratili na gumbe za pokretanje, kod sigurnosnih kopija, u Pretraživanje trgovine i iznad ikone kraj sata. Tipka Delete vadi igru s popisa za idlanje, a zapisnik opet bilježi više promjena.
- **Testovi:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Dodano – Ti određuješ koliko se nasumičnih paketa provjerava nakon odbijanja
- **Nasumični paketi za provjeru nakon odbijanja:** nakon odbijanja odlučuje 1, 2, 3, 5 ili 10 nasumičnih paketa, ili koliko ih treba dok jedan ne prođe. Početna je vrijednost 2. Nalazi se pod Postavke › Besplatni paketi.
- **Jedan prekidač umjesto tri:** „Dok jedan ne prođe” pokušava i tijekom stanke, sa sve duljim razmacima od 1 do 10 minuta i uvijek s drugim paketom. Zamjenjuje staru provjeru tijekom čekanja, njezin razmak i automatsko preskakanje nakon neuspjeha.
- **Testovi:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Ispravljeno – Jedan odbijeni paket više ne zadržava sve ostale besplatne pakete
- **Red se opet pomiče:** ako bi Steam odbio paket, program je drugi put pitao za razlog, završio na stranici za prijavu i to shvatio kao Steamovo ograničenje aktivacije. Sada se računa Steamov prvi odgovor. Nakon odbijanja odlučuju dva nasumična paketa: ako jedan prođe, ispada samo odbijeni paket; ako ne, program pauzira. Svaka provjera izvlači druge.
- **Vratile su se Steamove vlastite riječi:** paket pokazuje što je Steam stvarno rekao. Ako nedostaje osnovni proizvod, paket odmah prelazi u „Preskočeno”, bez stanke.
- **Testovi:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Ispravljeno – Cijeli zaslon ima vidljiv izlaz, a drugo pokretanje ne otvara drugi program
- **Vrata s kvakom:** nakon F11 gumb za maksimiziranje prebacivao je samo između cijelog zaslona i maksimiziranog prozora. Sada naslovna traka pokazuje „Izađi iz cijelog zaslona”. Van vode i Esc, dvostruki klik, gumb za maksimiziranje i povlačenje naslovne trake, natrag na prijašnju veličinu.
- **Jedan je dovoljan:** ako program već radi, još jedno pokretanje donosi njegov prozor u prvi plan umjesto da otvori drugi program koji iste igre pokreće još jednom. Ako se upravo zatvara, novi čeka. Zapisnik sada kaže tko ga je pokrenuo i kako se prozor mijenja.
- **Nema više smanjivanja:** prozor koji je zatvoren dok je bio maksimiziran pri svakom je pokretanju gubio oko 16 piksela. Sada zadržava svoju veličinu.
- **Testovi:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Promijenjeno – Svaki popis ispunjava prozor, koje god veličine bio
- **Nema više mrtvog prostora:** svaki veliki popis sada ide do donjeg ruba, na stranicama Vrijeme igranja, Postignuća, Besplatni paketi i svim ostalima, u svakoj veličini prozora. Dosad je najpunija stranica ostalima određivala visinu, a ispod njih je ležala pusta ledina.
- **Zumiranje ostaje unutra:** veće ili manje mijenja samo retke, tekst i slike. Okvir popisa se ne miče. Redci se i dalje nikad ne režu napola.
- **Tri opcije manje:** nestale su ista visina, izbor popisa koji je dijele i stalan broj redaka. Stare vrijednosti u tvojim postavkama više ništa ne rade.
- **Testovi:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Ispravljeno – Tiha ažuriranja čuvaju prečac na radnoj površini, a neuspjeli Setup to i kaže
- **Tvoja radna površina ostaje kakva jest:** kad Windows Setup radi bez prozora, na primjer iz skripte ili upravitelja paketa, ažuriranje više ne briše prečac na radnoj površini. Ne vraća se ni onaj koji ručno izbrišeš. Ažuriranja iz samog programa nikad nisu imala tu grešku.
- **Neuspjeh se zove neuspjeh:** ako instalacija ne uspije, Windows Setup bez prozora sada završava kodom pogreške umjesto da javi uspjeh. Isto radi i prozor Setupa na Linuxu.

- **Testovi:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Dodano – Kocka za fontove: drugi font svakih nekoliko minuta, sati, dana, tjedana ili mjeseci
- **Iznenađenje po rasporedu:** uz „Nasumično mijenjaj font” pod „Fontovi” prozor izvlači novi font svakih 20 minuta, svaka 3 dana ili jednom mjesečno, kako želiš. Isključeno je dok ne uključiš.
- **Tvoja pravila:** odaberi koji fontovi sudjeluju (uključeni, omiljeni, oni na ovom računalu ili svi), koje vrste i mijenja li se sve, samo naslovi ili svaki dio zasebno. Nijedan font ne dolazi dvaput prije nego što su svi došli na red.
- **Uvijek put natrag:** „Vrati moj font” u obavijesti, u izborniku ikone kraj sata ili Ctrl+Shift+F odmah vraća tvoj vlastiti font. Ti su gumbi uvijek ispisani uobičajenim fontom, čak i ako je kocka odabrala hijeroglife.
- **Ne smeta:** sudjeluju samo fontovi koji mogu ispisati tvoj jezik, ništa se ne učitava s interneta, a promjena čeka dok tipkaš, pomičeš ili odgovaraš na pitanje. Idlanje od toga ništa ne primjećuje.
- **Isprobaj fontove s vlastitim tekstom:** pod „Fontovi” se tvoj probni tekst može prikazati u svakom retku popisa („I na popisu”), s gotovim primjerima za slova i dvojnike poput 0 i O. Najbolje označi zvjezdicom.
- **Vlastite stranice:** postavke sada završavaju s „Fontovi” i, ispod toga, „Jezici”. Jezici se dohvaćaju i uklanjaju izravno ondje, bez dodatnog prozora, a dijalekti će dobiti vlastiti popis.

- **Testovi:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Dodano – Jezici i fontovi žive samo u svojim mapama
- **Ubaci i tu je:** stavi datoteku jezika u `languages` ili font u `fonts` i možeš ga odabrati nakon sljedećeg pokretanja. Izbriši ga i nestao je. Ništa drugo ne treba mijenjati.
- **Što nedostaje, nije drama:** što je pokvareno ili ga nema, preskače se bez riječi, samo zapisnik to zabilježi. Ako nedostaje odabrani jezik, program govori engleski ili bilo koji jezik koji nađe; ako nedostaje font, uzima standardni. Pokreće se čak i kad su obje mape prazne.
- **Svaka datoteka govori za sebe:** datoteka jezika sama kaže svoj naziv, smjer pisanja i oblik brojeva. Središnjeg popisa više nema, pa jedna datoteka ne može spotaknuti ostale.
- **Tvoje vlastite datoteke ostaju:** Setup, ažuriranja i dohvaćanje ostavljaju ih na miru. Ako datoteku jezika iz programa promijeniš, tvoja se verzija čuva u mapi s podacima prije nego što je ažuriranje zamijeni.
- **Ravno u mapu:** „Upravljaj jezicima” ima novi gumb za otvaranje mape. Jezici su sada poredani po abecedi, s engleskim na prvom mjestu.

- **Testovi:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Dodano – Proširenje preglednika: tržišne vrijednosti na Steamovim stranicama
- **Koliko stvari vrijede:** u pretrazi tržišta i u tvojem inventaru mala oznaka na svakom predmetu pokazuje koliko bi za njega bilo tvoje nakon naknada i koliko ih imaš. Vrijednosti dolaze iz onoga što program već zna, pa puna stranica Steam ne stoji nijedno pitanje. „≈” označava okvirnu vrijednost s popisa cijelog tržišta.
- **Predmet čija je stranica otvorena:** cijena, što dobivaš nakon naknada, koliko ih imaš, promjena u 30 dana i godinu, raspon zadnje godine i prodaje u zadnja 24 sata.
- **Tvoj inventar:** stranica inventara pokazuje koliko predmeta imaš i koliko donose nakon naknada.
- **Značke:** na stranici značke jedan klik dohvaća koliko stoje kartice koje nedostaju za sljedeću i za najvišu razinu. Sljedeći gumb otvara Steamovu stranicu za kupnju s tim karticama.
- **Samo gleda:** proširenje nikad ništa ne kupuje, ne prodaje i ne potvrđuje, to radiš ti na Steamu. Svaki se dio može isključiti, a ti biraš koji iznos oznake pokazuju i od kojeg se iznosa pojavljuju.

- **Testovi:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Ispravljeno – Jezici ostaju, odspojeni modovi nisu izgubljeni, programi se pouzdano pokreću
- **Pokvarena datoteka jezika miče se u stranu:** program tada uzima sljedeću ispravnu umjesto da pokazuje praznine. Jedno neuspjelo preuzimanje više ne zadržava ostala, pogreška se javlja jednom, a ne uvijek iznova, i uklanjanje jezika koji je na zaslonu više ne ruši prozor.
- **„Programi za tvoje igre” ne zapinju:** jedan program koji se ne pokreće više ne zaustavlja ostale, a onaj koji se upravo zatvara pokreće se ponovno za sljedeću igru. Izbrisana povijest ostaje izbrisana. Na Linuxu se pokreću i prečaci i jednostavne skripte.
- **Odspojen disk nije nestanak:** „Modovi iz Radionice” više ne javljaju da tvojih modova nema samo zato što nedostaje disk. Jedan mod koji ne stane ili se ne može pročitati više ne prekida kopiranje ostalih.
- **„Fontovi” ništa ne zaboravljaju:** fontovi s apostrofom u nazivu rade, font na odspojenom disku ostaje odabran, a pun disk više te ne stoji popisa preuzetih fontova.
- **Datoteka u uporabi samo je u uporabi:** ako „Gomila srama”, „Dnevnik igranja”, „Steamova preuzimanja” ili povijest igranja svoju datoteku na trenutak ne mogu pročitati, više na njezino mjesto ne stavljaju stariju kopiju. Na Windowsima prozor rjeđe čeka dok se nešto sprema.

- **Testovi:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Dodano – Odaberi svoj font: 60 uključenih, više od 1800 na zahtjev
- **Svakom dijelu vlastiti font:** pod „Izgled” → „Fontovi” biraš kojim se fontom pišu tekst, naslovi, popisi i kod. Prozor se mijenja odmah, a jedan klik vraća uobičajeni font.
- **Popis koji izlazi na kraj s tisućama:** svaki je naziv ispisan vlastitim fontom, i prije nego što ga preuzmeš. Traži i filtriraj po vrsti, podrijetlu i pismu te isprobaj vlastitu rečenicu u bilo kojoj veličini.
- **Preuzmi samo što ti se sviđa:** 60 obitelji dolazi s programom. Više od 1800 besplatnih s Google Fontsa može se preuzeti pojedinačno gumbom „Preuzmi”, uvijek provjereno i s licencom.
- **Tvoja vlastita zbirka:** s „Vlastite mape” programu pokažeš svoje mape s fontovima. Samo se čitaju, u njima se ništa ne mijenja i ne kopira.
- **Nema praznih kućica:** što font ne zna ispisati, poput arapskog, hindskog ili japanskog, ispisuje drugi prikladan. Za 19 pisama dolaze mali Noto fontovi ako ih tvoj sustav nema.

- **Testovi:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Ispravljeno – Bilješke se nikad ne prepisuju, a nijedan pokretač ne gubi svoje igre
- **Nitko ne prepisuje tvoju bilješku:** prije nego što „Bilješke o igrama” spreme, gledaju što je sada u datoteci. Ako ju je u međuvremenu promijenilo drugo računalo ili tvoj telefon, program to kaže, a tvoj tekst ostaje u prozoru.
- **Zatvoreno znači spremljeno:** prozor bilješke zatvara se tek kad je bilješka stvarno pohranjena. Datoteka koja je na trenutak u uporabi ili drugi Steam račun više te ne stoje teksta, a on nikad ne završi kod pogrešnog računa.
- **Podsjetnici broje ispravno:** spavanje i promijenjen sat više ne kvare vrijeme igranja, a bilješka koju prepraviš prikazuje se ponovno.
- **Jedna pokvarena datoteka nikoga ne zaustavlja:** ako pokretač ima datoteku koja se ne može pročitati, „Igre iz drugih trgovina” i dalje pokazuju sve iz njegovih ostalih datoteka i ostatak čuvaju od prošlog puta. Dosad su mogle nedostajati sve igre tog pokretača.
- **Novost je samo novost:** pokretač koji se čita prvi put, drugi način uspoređivanja ili drugo računalo s istom mapom više ne donose poruke o igrama koje imaš već godinama.
- **Skriveno ostaje skriveno:** skrivena igra više se ne pojavljuje u „Igre iz drugih trgovina” kad dolazi samo iz obiteljske biblioteke ili se tvoja biblioteka još učitava. Sati se prikazuju s decimalom, pa pola sata više nije „0 h”.

- **Testovi:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Ispravljeno – Steam Cloud se stvarno kopira, a brojevi igrača znaju što je uobičajeno
- **Kopije stvarno dolaze same:** tko je svakih nekoliko dana otvarao „Spremljene igre u Steam Cloudu”, stalno je odgađao automatsko kopiranje. A nakon pogreške, zaustavljanja ili zatvaranja programa sada se nastavlja nakon nekoliko sati ili pri sljedećem pokretanju, a ne tek nakon nekoliko dana.
- **Jedna pokvarena stranica nikoga ne zaustavlja:** ako Steam ne može pokazati datoteke jedne igre, sve se ostale svejedno kopiraju. A ako Steam preuredi svoju stranicu, program više ne tvrdi da ima potpunu kopiju.
- **Dva računa, dvije mape:** ako dva računa na istom računalu imaju istu igru, svaki dobiva vlastitu mapu. Dosad je jedan mogao istisnuti spremljene igre drugoga iz starijih verzija.
- **Neobični nazivi, duboke mape:** stižu datoteke s dijakritičkim znakovima ili razmacima u adresi, a isto tako i vrlo duge putanje na Windowsima.
- **Nema beskonačnog čekanja:** mrežni disk koji nikad ne odgovara više ne drži računalo uključenim. A igra koju otvoriš dok se Steam još pita sada pokazuje svoje datoteke umjesto praznog popisa.
- **„Brojevi igrača” uče i kad rijetko gledaju:** uz pogled svakih pet dana ili rjeđe uobičajeni broj nikad nije bio poznat. Igre bez odgovora više ne zadržavaju sve ostale, a igra koja se probudi s nule stoji na vrhu.
- **Isključeno znači isključeno:** ako „Brojevi igrača” isključiš tijekom pogleda, on odmah završava. Velike biblioteke pri spremanju više ne zaustavljaju prozor i ništa se ne gubi pri zatvaranju.

- **Testovi:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Ispravljeno – Opcije pokretanja ostaju cijele, lozinke skrivene, a nijedan DLC nije izostavljen
- **Lozinke ostaju na računalu:** „Opcije pokretanja” sada ih za telefon skrivaju i kad stoje u jednostrukim navodnicima, iza točke sa zarezom ili unutar web-adrese.
- **Dodavanje dodaje samo ono što nedostaje:** predložak s `-novid -nojoy` više ne stavlja `-novid` dvaput. Varijable poput `PROTON_LOG=1` ostaju na samom početku, inače se igra ne bi pokrenula.
- **Ništa se ne briše greškom:** ako urediš nekoliko igara s različitim opcijama pokretanja i na praznom retku pritisneš OK, sve ostaju kakve jesu. Izbacivanje više ne dira igre koje to nikad nisu imale.
- **Odmah spremno:** opcije pokretanja otvaraju se i prije nego što se tvoja biblioteka učita. Što promijeniš u samom Steamu, primijeti se i dok druga promjena još čeka.
- **„DLC-ovi tvojih igara” na poslužitelju:** bez prozora stranica je uvijek govorila da nema veze sa Steamom. Sada i ondje pokazuje tvoje DLC-ove.
- **Broji se svaki DLC:** igre s više od 500 DLC-ova bile su odrezane, a Train Simulator ih ima gotovo 900. Uz tisuće popusta prozor više ne stoji sekundama.
- **Nema lažne uzbune:** ako promijeniš zemlju trgovine, više se svaki DLC ne javlja kao novi popust. Opcija koju promijeniš tijekom pogleda više se ne zaboravlja.

- **Testovi:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Ispravljeno – Idlanje se nakon preuzimanja uvijek vraća, a „Zaustavi sve” doseže svako pitanje Steamu
- **Pravljenje mjesta uvijek završava:** ako bi Steamova mapa prestala odgovarati, na primjer isključeni mrežni disk, idlanje je moglo zauvijek ostati pauzirano. Sada uvijek vrijedi najdulje vrijeme koje postaviš.
- **„Steamova preuzimanja” propuštaju manje:** malo ažuriranje koje je počelo i završilo između dva pogleda sada se pojavljuje na popisu. Igre koje zanemaruješ i dalje se broje kad program provjerava je li Steam zauzet, a sat vraćen unatrag više ne zbunjuje brzinu.
- **Opcije djeluju odmah:** isključivanje nadzora završava i pravljenje mjesta i više ne drži računalo budnim. Koliko se dugo popis čuva, vrijedi odmah, a „Pogledaj sada” pokazuje rezultat i dok je nadzor isključen.
- **„Zaustavi sve” doseže sve:** sada zaustavlja i upite za „Više se ne prodaje”. Promjena neke druge opcije više ne pokreće ponovno one za tvoju Steam razinu. Dok mijenjaš račun ili si bez mreže, trgovina ostaje na miru.
- **„Više se ne prodaje” pita manje:** ako trgovina izostavi igru iz odgovora, za nju se ponovno pita najranije nakon sat vremena umjesto svakih 30 sekundi. Trgovina koja poznaje samo nekoliko tvojih igara više se ne smatra promijenjenom.
- **Bilješke ostaju:** ako igra nakratko nedostaje u tvojoj biblioteci, dan kad je nestala iz trgovine čuva se 90 dana.

- **Testovi:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Ispravljeno – „Ormar s trofejima” puni se i bez načina za postignuća, a „Gomila srama” zna tvoj stvarni tempo
- **„Ormar s trofejima” više ne ostaje prazan:** poznavao je samo igre čija je postignuća prije prebrojao način za postignuća. Sada pita za svaku igru, a za nedavno igrane pri svakom pogledu iznova.
- **Broji se i prvo:** prvo postignuće neke igre i sve u igri koju tek počinješ sada se pojavljuje među najnovijima i u porukama. Prije je to vrijedilo samo za igre koje su već imale neko.
- **Manje lažnih uzbuna:** jedna igra o kojoj Steam ništa ne kaže više ne čini da tvoj profil izgleda privatno. Prazna biblioteka više ne prazni ormar, a igra s pedeset postignuća na 0,0 % više ne skriva svoja ostala.
- **„Zaustavi sve” vrijedi i dalje:** promjena opcije više ne pokreće ponovno upite Steamu. Što je pročitano prije zaustavljanja, i dalje se javlja.
- **„Gomila srama” razdvaja račune:** ako promijeniš SteamID dok se popis čita, sati jednog računa više ne završavaju u bilješkama drugoga.
- **Točniji tempo:** ono što je igrano na Steam Decku ili drugom računalu sada se broji za „Gomila srama”. Novo uključene igre odmah dobivaju svoje vrijeme prelaska, a vrijeme koje upišeš dok se popis čita više se ne gubi.

- **Testovi:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Ispravljeno – „Oslobodi prostor” i „Dnevnik igranja” kažu isto i ništa ne odlazi bez pitanja
- **Svugdje isti stvarni sati:** „Oslobodi prostor”, „Dnevnik igranja” i „Što danas igram?” sada idlanje oduzimaju na isti način. Igra koja je idlala nakon učitavanja biblioteke prije je imala premalo stvarnih sati ili je izgledala kao da je upravo igrana.
- **Najprije igrano, poslije idlano:** Steam čuva samo zadnji datum. „Oslobodi prostor” sada pita dnevnik kada se stvarno igralo, pa se takva igra više ne predlaže kao nedotaknuta.
- **Uvijek najprije pitanje:** oba popisa instaliranih igara sada pitaju prije nego što išta pošalju Steamu, čak i ako postoji kopija. Nepotpuna kopija spremljene igre više se ne broji kao kopija. Steam poslije i dalje pita sam.
- **„Zaustavi sve” vrijedi i dalje:** otvorena stranica na telefonu više ne pokreće odmah ponovno čitanje. Popis stariji od deset minuta čita se ponovno kad ga pogledaš, a biblioteka koju Steam poznaje pod dva naziva broji se jednom.
- **Dnevnik** pronalazi tvoj račun i ako postane poznat tek kasnije, prestare sesije odmah izbacuje i puni se sam čim je biblioteka učitana.
- **Telefoni:** telefon koji ne smije vidjeti stranicu više ne može ni pritiskati njezine gumbe. To vrijedi za „Oslobodi prostor”, „Dnevnik igranja”, spremljene igre, snimke zaslona, Steam razinu, Steam provjeru, cijene i popis želja.

- **Testovi:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Ispravljeno – Sigurnije kopije snimki zaslona i nježnija Steam provjera
- **Ništa se nikad ne zamjenjuje:** kopija se zapisuje kraj svojeg mjesta, uspoređuje s originalom i tek tada dobiva naziv. Ako drugi program u istom trenutku ondje stavi datoteku s tim nazivom, obje ostaju.
- **Jedna loša slika ništa ne zaustavlja:** snimka zaslona koja se ne može pročitati ili igra čija mapa odbija datoteke više ne zadržava slike ostalih igara. Pun disk sada se navodi kao razlog.
- **Mapa:** „Ponovno kopiraj one koje nedostaju” najprije provjerava može li se do mape doći, a tek onda nešto zaboravlja. Mapa unutar Steamove vlastite prepoznaje se i kad ima drugi naziv, na primjer preko veze.
- **Steam provjera pita nježno:** između svaka dva upita postoji stanka. Ako Steam kaže da je previše, ta se adresa 15 minuta ostavlja na miru, čak i ako provjeru pokreneš ručno.
- **Drugi pogled** pita samo ono što je bilo dvojbeno, a ne sve ponovno. Pitanje prekinuto na pola više se ne broji kao „Steam je nešto promijenio”.
- **„Zaustavi sve”** drži Steam provjeru zaustavljenom i ako odmah poslije promijeniš neku njezinu opciju.

- **Testovi:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Ispravljeno – Spremljene igre koje ostaju na sigurnom
- **Provjereno prije nego što se broji:** svaka gotova kopija ponovno se čita prije nego što se zadrži. Prazna ili oštećena više ne prolazi kao kopija, a datoteke koje se nisu mogle pročitati navode se.
- **Vraćanje je sve ili ništa:** kopija se najprije provjerava, a tvoje spremljene igre zamjenjuju se tek kad je svaka datoteka spremna. Pun disk više te ne ostavlja s polovicom spremljene igre.
- **Pospremanje:** upravo napravljena kopija uvijek ostaje, nepotpune kopije više ne istiskuju potpune, a dva Steam računa na istom računalu ne istiskuju kopije jedan drugome.
- **Isključivanje i seljenje:** računalo odlazi na spavanje ili se isključuje tek kad je kopirana igra koja je upravo igrana, a dok se mapa s kopijama seli na drugo mjesto, nove kopije čekaju.
- **„Zaustavi sve”** sada završava i kopiranje pokrenuto ručno, nakon igre na kojoj je. Zaustavljen pogled na Steam razinu više ne počinje ponovno pola minute kasnije.
- **Željene cijene:** javljaju se i poklonjene igre, želja postavljena prije prve cijene zadržava vrijednost, a nakon promjene zemlje opet čuješ o ponudama. Dugi popisi želja dobivaju najnižu cijenu za svaku igru.
- **Steam razina:** ako je na Steamovoj web-stranici prijavljen drugi račun, njegove se kartice više ne miješaju s tvojom razinom.

- **Testovi:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Ispravljeno – Zaustavljeno ostaje zaustavljeno
- **Čuvar kartica:** igre koje zaustaviš ručno ili sa „Zaustavi sve” sada stvarno miruju dok ne dođe još kartica. Prije ih je čuvar mogao odmah ponovno pokrenuti.
- **„Zaustavi sve” i zatvaranje** sada završavaju i provjeru izgubljenih 100 % i čitanje plaćenih cijena. Prekinut pogled nadoknađuje se kasnije umjesto da se smatra obavljenim, a poruka o roku za povrat više se ne gubi.
- **Promjena Steam računa:** plaćene cijene i preostale kartice jednog računa više se ne pojavljuju u drugom, a tvoj se status kod prijatelja vraća prije nego što se Steam zatvori.
- **Zaštita povrata:** ako čuvar kartica nastavi nakon promjene računa, i dalje na miru ostavlja igre koje možeš vratiti.
- **Iskrena poruka:** ako je čuvar kartica izostavio neke igre, više ne kaže da su sve kartice skupljene.

- **Testovi:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Ispravljeno – Prodaja se više ne prekida
- **Prodaja inventara:** dok se tvoje stvari stavljaju u ponudu, računalo ostaje uključeno, ažuriranja čekaju, a zatvaranje najprije pita. Prije promjene Steam računa prodaja se uredno završava.
- **Preostalo vrijeme prodaje:** stoji dok prodaju pauziraš ili moraš najprije potvrditi ponude. Prije je i dalje otjecalo.
- **Skrivene igre ostaju izvan poruka:** novosti i izgubljenih 100 % više ih ne imenuju, a brojevi na gumbima slažu se s popisima.
- **Postignuća prijatelja:** prijatelji koji skrivaju svoje sate opet se čitaju u cijelosti, pa se nova postignuća pojavljuju. Prazan odgovor Steama više se ne broji kao „nema postignuća”.
- **Novosti:** stara se objava može vratiti na nepročitano, i uz tisuće objava.

- **Testovi:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Ispravljeno – Popis promjena opet pokazuje prave tekstove
- **Nakon prelaska sa stare verzije 5.x:** prozor popisa promjena pokazivao je tekstove starijih verzija koje su nekad imale isti broj. Program sada takve ostatke sam primijeti i učita prave tekstove. Ni automatska ažuriranja više ne ostaju isključena zbog zaostale bilješke.
- **Napomena da je tekst na engleskom** sada se pojavljuje samo kod verzija u kojima je nešto stvarno na engleskom.
- **Novi gumb „Izbriši i izgradi iznova”** ispod popisa verzija: briše samo spremljene tekstove popisa promjena i ponovno ih učitava. Postavke i vremena igranja se ne diraju, a bez interneta ostaju stari tekstovi.
- **Testovi:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Dodano – Proširenje preglednika: cijena i najniža cijena na stranicama trgovine
- **Cijena i najniža cijena:** na stranici trgovine igre koju još nemaš okvir pokazuje današnju cijenu, najnižu ikad s njezinim danom i koliko su udaljene. Na najnižoj cijeni postaje zelen. Za to treba tvoj vlastiti besplatni ključ za IsThereAnyDeal u postavkama cijena programa.
- **Bez ključa:** okvir pokazuje najnižu cijenu koju je program sam vidio i otkad gleda. Ne tvrdi da je to bila najniža ikad.
- **Podesivo:** isključi to u programu ili u proširenju, prikaži i za igre koje imaš i odaberi koliko blizu najniže cijene okvir postaje zelen.
- **Valute:** cijene u zlotima, francima, kanadskim dolarima i mnogim drugima sada se prepoznaju kao takve umjesto da se uzimaju za eure ili američke dolare.
- **Testovi:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Ispravljeno – Planovi vremena igranja više ne zapinju
- **Blokovi s „kako kaže popis za idlanje”:** ako je popis ciljao na cijenu po satu ili na prelazak igre, blok je zauvijek čekao i ništa se nije pokrenulo. Sada radi, a postavke pokazuju odgovarajuće opcije.
- **Novi cilj vrijedi za svaku igru:** nakon povećanja sati, promjene plana ili novog bacanja kocke igre koje su već bile gotove ostajale su na „Gotovo”. Sada nastavljaju do novog cilja.
- **Starije telefonske aplikacije i naredbeni redak:** promjena sati mijenja samo sate. Prije je blok mogla pretvoriti u drugu vrstu.
- **Bez prozora (poslužitelj):** plan s telefona kojem je cilj cijena sada odmah učitava svoje cijene.
- **Kalkulator sustizanja:** prihvaćaju se Steam poveznice sa znakom „=”.

- **Testovi:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Sigurnost – Sigurnosni nalazi provjereni i rupe zatvorene
- **Mape (Linux):** relativna putanja u `XDG_CONFIG_HOME` ili `XDG_DATA_HOME` sada se zanemaruje, kako standard i kaže. Prije su postavke i ključ mogli završiti u bilo kojoj mapi iz koje je program pokrenut.
- **Putanje izvana:** mape iz sistemskih varijabli, Steamova mapa i Steamova biblioteka sada prolaze jednu zajedničku provjeru koja prihvaća samo potpune putanje. Tvoji podaci ostaju gdje jesu.
- **Preglednik za prijavu (Linux, macOS):** prije prijave zatvara se samo zaostali preglednik za prijavu ovog programa. Prije je mogao biti pogođen i drugi program sa sličnom putanjom u naredbi.
- **AppImage:** naredbeni redak ponovno pokreće sebe samo iz prave `.AppImage` datoteke.
- **Dodatak za Steam Deck:** zatvorene su dvije prijavljene rupe u alatu za izgradnju. Sam je dodatak nepromijenjen.

- **Testovi:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Dodano – Popisi iste veličine u svakom načinu i samo cijeli redci
- **Jedna veličina:** popisi na stranicama Vrijeme igranja, Postignuća i Besplatni paketi sada imaju točno istu visinu, pa ništa ne skače kad ih mijenjaš. Po želji to vrijedi za sve stranice s velikim popisom.
- **Zumiranje koje sjeda na mjesto:** svaki korak pokazuje točno jedan redak više ili manje, a redci ispunjavaju popis. Na dnu se više nijedan redak ne reže napola, koje god veličine prozor bio.
- **Redak po redak:** pomicanje se uvijek zaustavlja na cijelom retku, sada i nakon povlačenja trake. I kraj popisa cijeli je redak.
- **Postavlja se na jednom mjestu:** *Postavke → Izgled → Veličina popisa i cijeli redci*. Ondje biraš i stalan broj redaka za sve načine, redaka po koraku zumiranja i redaka po zupcu kotačića.
- **Testovi:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Promijenjeno – Lovac na ljestvice: mjesta i sati na jednom popisu, kartice s brojevima na vrhu
- **Jedan popis umjesto dva:** sljedeća mjesta i ciljevi u satima stoje na jednom popisu, poredani po satima. Svaki redak pokazuje mjesto i sate jedno uz drugo. Kod cilja poput 20.000 h vidiš i na koje mjesto vodi (≈ = procjena).
- **Lakše čitanje po širini:** svaki je drugi redak osjenčan, a redak ispod miša se ističe. *Postavke → Lovac na ljestvice → Sjenčaj popis mjesta i etapa* nudi retke, stupce, oboje ili ništa.
- **Najprije pregled:** kartice s naslovima, ukupnim vremenom igranja, vrijednošću računa i postignućima sada stoje iznad Lovca na ljestvice. To se može isključiti (*Prikaži kartice s brojevima iznad Lovca na ljestvice*).
- **Bolja procjena:** brz ili spor uspon više ne iskrivljuje mjesta blizu prvih 100, a svaki redak koristi tempo prikazan iznad popisa.
- **Testovi:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Dodano – Pomoćnik za postavljanje: korak po korak kroz najvažnije postavke
- **Pri prvom pokretanju** postavlja jedno po jedno pitanje, u devet kratkih koraka: jezik, Steam račun, vrijeme igranja, izgled, telefon, AI, slike i što radi zatvaranje prozora. Dobri su prijedlozi već odabrani ili označeni s „preporučeno”.
- **Ništa nije obavezno:** „Preskoči” ga zatvara u svakom trenutku, a sve se kasnije može promijeniti u postavkama. Tko program već koristi, ostaje na miru. Uvijek ga opet možeš pronaći u postavkama pod „Općenito”.
- **Arapski:** kružići izbora sada stoje desno, a njihov tekst više nije odrezan.
- **Testovi:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Promijenjeno – Telefonski daljinski upravljač: sve na jednoj jasnoj stranici, s jednim QR kodom
- **Tri koraka odozgo prema dolje:** uključi, odaberi gdje želiš koristiti telefon, upari ga. Tvoji upareni telefoni stoje odmah ispod. Sve rijetko svrstano je pod „Napredno”.
- **„Samo kod kuće” ili „Kod kuće i u pokretu”:** Cloudflare više nije drugi svijet kraj tvojeg Wi-Fija, nego dolazi povrh njega. Kod kuće sve i dalje ide preko Wi-Fija.
- **Jedan QR kod umjesto dva:** stranica uvijek pokazuje onaj koji odgovara tvojem izboru. Uz „Kod kuće i u pokretu” skeniraš ga jednom, a telefon se zatim sam prebacuje između Wi-Fija i sandučića.

## [2.8.8] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Promijenjeno – Lovac na ljestvice: jednostavna odbrojavanja, drugi cilj i zbroj u danima
- **Odbrojavanje bez pločica:** vrijeme do sljedećeg cilja sada je ispisano kao ukupno vrijeme igranja, kao jedan jednostavan redak: 3 dana · 21 h · 47 min · 49 s. Cijelo je područje zbijenije.
- **Dva cilja odjednom:** uz sljedeći cilj teče i drugo odbrojavanje do dalekog, 100.000 sati ako ga ne promijeniš (*Postavke → Lovac na ljestvice → Drugi cilj pokraj njega, u satima*, 0 = isključeno). U uskom prozoru stoje jedan ispod drugog.
- **Zbroj u danima:** ispod ukupnog vremena igranja piše „= ukupno 730,4 dana”. To je isto vrijeme preračunato, ništa se ne zbraja. Po želji se dijeli na dane, sate, minute i sekunde ili se isključuje (*Ispod ukupnog vremena igranja preračunaj u dane*).
- **Testovi:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Dodano – Proširenje preglednika koje na Steamovim stranicama pokazuje dokle je igra ovdje stigla
- **Okvir na stranici igre:** u trgovini, u zajednici i kod kolekcionarskih kartica vidiš sate, cilj, postignuća i radi li igra. Jedan je klik pokreće ili zaustavlja. Ako je na tvojem popisu besplatnih, okvir to kaže.
- **Male oznake na slikama:** u pretrazi, na popisima i na početnoj stranici svaka igra tvoje biblioteke nosi svoje sate. ▶ = radi, ✓ = cilj dosegnut.
- **Ikona u pregledniku:** pokazuje koliko igara radi. Klikni je da ih vidiš, zaustaviš pojedine i pokreneš ili zaustaviš vrijeme igranja.
- **Kako doći do njega:** Postavke → Proširenje preglednika → „Postavi proširenje” pokazuje tri koraka. Radi u Chromeu, Edgeu, Braveu, Operi, Vivaldiju i Firefoxu. Proširenja još nema u trgovinama preglednika, pa ga učitavaš iz mape; nakon ažuriranja programa obnavlja se samo. Firefox ga zaboravlja pri zatvaranju.
- **Privatno:** razgovara samo s programom na istom računalu, vlastitim ključem. Ne vidi ni lozinke ni tvoju Steam prijavu i ne može otključavati postignuća. Po želji smije samo gledati.
- **Testovi:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Ispravljeno – Setup više ne odustaje zbog programa koji je već završio
- **Ostaci ne zaustavljaju Setup:** Windows ponekad završen program drži na svojem popisu do sljedećeg ponovnog pokretanja. Setup ga je pokušavao zatvoriti, nije mogao i stao bi bez ikakve promjene. Sada primijeti da je program završio i nastavlja.
- **Neuspjeh tako i izgleda:** zadnja stranica sada pokazuje križić, kaže „Nije uspjelo” umjesto „Gotovo”, navodi razlog i što učiniti.
- **Kraći nazivi datoteka:** preuzimanja više nemaju „Python-Tkinter” u nazivu. Zadržavaju ga samo dvije datoteke ažuriranja jer ga starije verzije traže. Stranica izdanja pokazuje ih bez njega.
- **Nove instalacije** idu u mapu „Steam Idle Automation”. Postojeće ostaju gdje jesu.
- **Testovi:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Ispravljeno – Jedan unos u programskoj traci i izborniku Start sustava Windows
- **Nema više ostataka u postavkama programske trake:** unosi poput „SteamIdleAutomation.exe.sia-old7” uklanjaju se. Došli su od ažuriranja starog prozora. Unosi drugih programa se ne diraju.
- **Ikona ostaje uključena:** ako je uključiš u postavkama programske trake, a Windows to zaboravi, program je opet uključi. Ako je isključiš, ostaje isključena. Nova postavka: „Drži ikonu uključenom u postavkama programske trake”.
- **Jedan prečac, po imenu „Steam Idle Automation”:** nema više „Python/Tkinter” u izborniku Start, na radnoj površini i pod „Instalirane aplikacije”. Instalirani primjerci sami se preimenuju. Deinstaliraš putem „Instalirane aplikacije”.
- **Testovi:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Ispravljeno – Način samouništenja na Macu
- **Memorija Maca je opet tu:** crveno upozorenje i zapisnik sada i na Macu pokazuju slobodnu i ukupnu memoriju te opterećenje procesora. Prije je ondje bila samo crtica, a ograničenje kočnice za nuždu nikad nije djelovalo.
- **Nakon rušenja:** program sada i na Macu primijeti je li ponovno pokrenuto cijelo računalo ili se srušio samo on.
- **Testovi:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Dodano – Steam Replay u godišnjem pregledu
- **Šesta stranica, „Steam Replay”:** godišnji pregled sada pokazuje i što je izbrojao sam Steam: sate, igre, postignuća, dane zaredom, sate po mjesecu i najigranije igre, uz ono što je zabilježio program.
- **Ništa nije procijenjeno:** Steam broji od 1. siječnja do 14. prosinca na svim tvojim uređajima, a program samo ono što je pokrenuo na ovom računalu. Stranica to i kaže. Ako Steam ne da brojke, kaže ti zašto, a gumb otvara Replay na Steamovoj vlastitoj stranici.
- **Iskrena napomena:** čitanje je isprobano s pravim javnim Replayima. Privatni Replay treba tvoju Steam prijavu ili tvoj Web API ključ; to je dosad isprobano samo sa simuliranim Steamom.
- **Testovi:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Ispravljeno – Pogrešni naslovi u postavkama
- **Pravi su nazivi opet tu:** „Upareni telefoni” zvali su se „Povijest cijena”, a „Steam prijava telefonom” zvala se „Popisi za idlanje”, oboje s pogrešnim objašnjenjem. Dva su dijela programa isti interni naziv koristila za različite tekstove.
- **Ne može se ponoviti:** novi test pronalazi interne nazive korištene dvaput.
- **Način samouništenja:** kad zatvoriš crveno upozorenje, njegov se ključ za pokretanje odmah baca. Dosad je vrijedio dok prozor ne bi izblijedio.
- **Testovi:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Dodano – Razmijeni suvišne kolekcionarske kartice s prijateljima
- **„Razmjena kartica” u inventaru:** program uspoređuje tvoje suvišne kartice s javnim inventarima tvojih prijatelja i navodi razmjene jedna za jednu, uvijek iste igre i iste vrste. Druge ljude možeš dodati njihovom poveznicom za razmjenu.
- **Samo gleda:** program nikad ne šalje, ne prihvaća i ne potvrđuje ponudu. Pokazuje točan popis i u tvojem pregledniku otvara Steamovu stranicu za razmjenu; ponudu slažeš, šalješ i potvrđuješ ti. Poruka za chat spremna je za kopiranje.
- **„Razmijeni kartice” u postavkama:** što tko smije dobiti, koliko primjeraka ostaje, sjajne kartice, gotove značke, granica cijene, preskočene igre i stanka između dvaju inventara. U uskom prozoru inventar sada pokazuje popis umjesto odrezanih kartica.
- **Testovi:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Ispravljeno – Rijetko rušenje pri otvaranju ili zatvaranju prozora
- **Memorija se posprema na pravom mjestu, uvijek:** od 2.2.8 dok je prozor otvoren memoriju posprema samo nit koja ga crta. Tijekom pokretanja i zatvaranja to je još mogla učiniti druga nit i rastaviti prozor koji nije njezin. Sada pravilo vrijedi od prvog prozora do samog kraja.
- **Zašto je to važno za ažuriranja:** dok se stara verzija zatvara, predaje posao novoj. Rušenje u tom trenutku moglo je prekinuti predaju.
- **Testovi:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Dodano – Popis praćenja s alarmom za cijene na Steam tržištu
- **„Popis praćenja” u inventaru:** predmete na njega stavljaš desnim klikom, iz svojeg inventara ili s cijelog tržišta, ili poveznicom na stranicu tržišta. Za svaki biraš najnižu i najvišu željenu cijenu, rast ili pad u postocima, vremensko razdoblje i vlastiti razmak.
- **Samo ti javlja:** alarm nikad ništa ne kupuje i ne prodaje i pita Steam bez tvoje prijave. Zvoni jednom, opet je spreman kad se cijena vrati i dolazi na računalo i telefon. Tijekom mirnih sati čeka dok ne prođu.
- **„Alarm za cijene” u postavkama:** koliko često provjerava, koja se cijena broji, koliko provjera zaredom treba, podsjetnici, mirni sati i stanka između dvaju pitanja. Pod velikim opterećenjem usporava sam.
- **Testovi:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Skupovi postignuća s ciljevima
- **Kartica „Skupovi”:** desni klik na igru → postignuća → „Skupovi”. Svako ažuriranje, DLC ili klasa koje Steam navodi kao skup dobiva vlastiti redak s trakom, onim što još nedostaje i onim što je nedostižno.
- **Cilj po skupu:** 50 %, običan broj ili 0 da skup ostaviš na miru. „Otključaj do cilja” otključava točno toliko, zadano najprije najčešća.
- **Prolaz se toga drži:** kad je svaki skup na svojem cilju, igra je obavljena, a njezino mjesto ide sljedećoj. Novi cilj ponovno je otvara.
- **I ručno:** postignuća DLC-a koji nedostaje i arhivirana označena su s 🧩 i izostavljaju se kad ručno otključavaš, kao što je prolaz već radio.
- **Iskren rezultat:** program nakon spremanja pogleda još jednom i kaže koliko ih je Steam izostavio, odbio ili vratio.
- **Testovi:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Dodano – Spremljene igre naslova koji nisu sa Steama, sigurnije spremanje registra
- **Igre koje nisu sa Steama:** kartica *Spremljene igre* sada pronalazi i spremljene igre naslova koje ručno dodaš u Steam i onih u mapama koje navedeš. Traži ih u bazi Ludusavi (oko 2700 igara kojih nema na Steamu, uz one koje postoje i drugdje).
- **Vlastite igre:** za sve što nijedan popis ne poznaje upiši naziv i odaberi mape ili datoteke. Kopiranje i vraćanje rade kao za svaku drugu igru. Cijeli diskovi i mape poput Dokumenata odbijaju se.
- **Spremanja iz registra sigurno se vraćaju:** prije vraćanja sada se kopiraju i postojeći ključevi registra, a pitanje ih navodi. Zapisuju se samo ključevi koje baza pripisuje ovoj igri; sve ostalo iz kopije ostaje vani. Ako je jedan dio kopije pokvaren, ne mijenja se baš ništa.
- **Nema više polovičnih vrijednosti:** Unity igre neke brojeve spremaju u neobičnom obliku koji su kopije prije rezale napola. Sada se čuvaju bajt po bajt. Nove opcije: i ključevi za sve korisnike, zadrži novije vrijednosti ili vrati točno, ograničenje veličine. Spremanja iz registra igara koje na Linuxu rade kroz Proton još nisu obuhvaćena.
- **Testovi:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Ispravljeno – Prozor je stajao iako je bila zauzeta samo pozadina
- **Besplatni paketi:** stranica je Steamov dugi popis paketa iznova čitala u samom prozoru. Sada se to događa u pozadini i samo kad Steam promijeni popis.
- **Inventar i statistika:** cijene nakon naknada računaju se jednom po cijeni umjesto jednom po retku. Statistika se broji izvan prozora.
- **Nijedna se igra ne gubi tijekom ažuriranja:** ako bi Windows ili alat za čišćenje ispraznio privremenu mapu, pojedine se igre nisu mogle predati novoj verziji. Mapa se sada jednostavno ponovno stvara.
- **Zapisnik imenuje krivca:** ako prozor ne odgovara dulje od 1,5 sekundi, zapisnik bilježi i koji je drugi dio programa bio zauzet.
- **Testovi:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Ispravljeno – „19 još nije učitano”, iako je sve bilo tu
- **Točno prebrojano:** paketi iz prijenosa uživo i besplatni DLC-ovi bili su na popisu, ali ne i u broju *Preuzeto*. Zato je stranica tražila pakete koje nijedan klik nije mogao učitati. Sada se broji sve s popisa, a nešto nedostaje samo dok pretraga stvarno nije gotova.
- ***Učitaj SVE* odgovara:** dok su se paketi dodavali ili je program čekao Steam, klik na to nije pokazivao baš ništa. Sada kratka poruka kaže rezultat.
- **Testovi:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Novo – Svaka igra donosi svoje besplatne DLC-ove
- **Najprije igra, DLC-ovi odmah za njom:** kad god se doda igra, program pita Steam koji su njezini DLC-ovi besplatni i stavlja ih kao sljedeće u red. Tako je osnovna igra već tu i „treba osnovna igra” im se više ne događa.
- **Igre koje već imaš:** prolaze se u pozadini, pa ponovno nakon 14 dana. Što se pronađe, stoji na popisu s brojem postignuća. Sve što košta ispada.
- **Besplatno, ali samo preko Steama:** neki besplatni DLC-ovi nemaju paket na webu, pa ih može dodati samo sam Steam. Popis ih čuva pod *preskočeno*, desni klik otvara ih u Steamu, a po želji program to radi sam.
- **Tvoj izbor:** devet opcija u novom okviru *Besplatni DLC-ovi tvojih igara*: koje igre, što ide naprijed, što se dodaje bez *Pokreni*, poruke i koliko se često ponovno gleda.
- **Testovi:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Ispravljeno – Zapelo na 244 od 1001: ostatak pripada DLC-u
- **Prolaz ide dalje:** Steam ne otključava postignuća DLC-a kojeg nema na tvojem računu, a program je svejedno kucao na vrata svakog od njih. Sada najprije pita Steam, izostavlja ih, igru označi gotovom kad je sve ostalo obavljeno i njezino mjesto daje sljedećoj. Izostavljaju se i postignuća koja je razvojni programer arhivirao.
- **„DLC-ovi koji nedostaju”:** gumb iznad popisa postignuća pokazuje svaki takav DLC s igrom, brojem postignuća i cijenom. Besplatan se jednim klikom otvara u Steamu; program nikad ništa ne kupuje i ne dodaje sam.
- **Vraća se sama:** kad je DLC na računu, 10 minuta nakon što ga otvoriš u Steamu ili nakon 7 dana igra je opet otvorena. Sve se to može podesiti ili isključiti.
- **Bez stanke nakon odbijanja:** ako Steam odbije neko postignuće, program više ne čeka prije sljedećeg.
- **Testovi:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Dodano – Povijest cijena cijelog tržišta
- **„Povijest cijena cijelog tržišta” (zadano isključeno):** učitava koliko je svaki od oko 460.000 predmeta koštao otkad postoji: najprije tvoji predmeti, polako i bez tvoje prijave. Za to treba otprilike šest do sedam tjedana rada i oko pola gigabajta; program oboje izračuna prije početka. Nastavlja se nakon svakog pokretanja, može se pauzirati i čeka dok se učitava tvoj inventar ili popis tržišta. Opseg, redoslijed, razdoblje, tempo i veličina su opcije.
- **„Koliko često ažurirati”:** vlastiti predmeti (dnevno) i cijelo tržište (svakih 7 dana, prije 30) sada imaju svaki svoj razmak, od dnevnog do godišnjeg ili samo ručno. Prije nego što bi se cijelo tržište učitavalo svaki dan, program te upozori brojkama: oko 14 GB preuzimanja mjesečno.
- **Jednom učitano, besplatno nastavljeno:** nakon toga svako ažuriranje popisa tržišta dodaje novu cijenu. Prikaz tržišta ima stupac za 30 dana, a grafikon se otvara bez novog pitanja Steamu.
- **Testovi:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Promijenjeno – Sve postavke međuspremnika na jednom mjestu
- **Sve pod Postavke → „Međuspremnik i katalog Steama”:** opcije za inventar, povijest, tržišne cijene, pakete igara, ProtonDB, vrijeme prelaska, udjele postignuća, obitelj, ljestvice, pingove i slike bile su razasute po drugim stranicama i prozorima. Preselile su se ovamo, poredane po temi; sve tvoje vrijednosti ostaju kakve su bile.
- **Brzo se pronađe:** gumbi na vrhu skaču na svaku temu. „Traži postavku” pronalazi i povijest tvojih predmeta, a pogodak vodi ravno na svoje mjesto.
- **Povijest se lakše učitava:** uz njezine opcije stoje gumbi za otvaranje, za trenutačno čitanje inventara i za učitavanje povijesti cijena. Na starim mjestima ostaje gumb koji vodi do postavki međuspremnika.
- **Testovi:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Ispravljeno – Zastoji dok se inventar učitava
- **Nema više stajanja:** uz velik inventar prozor je znao stati na nekoliko sekundi, iznova i iznova, dok su se učitavale cijene ili povijesti cijena. Punjenje popisa sada je u našem mjerenju s 1137 redaka oko 14 puta brže, a ništa se ne računa dok je otvorena druga stranica.
- **Steam tržište kaže zašto čeka:** pauzira dok tvoj inventar pita Steam, ali je pokazivalo samo „Steam se pita koje igre imaju tržište”. Sada kaže da čeka i da ništa nije izgubljeno.
- **Nakon pokretanja odmah dalje:** nastavlja odmah na spremljenom mjestu, bez novog pitanja za popis igara.
- **Testovi:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Jasnije postavke:** „Sve samo ponovno učitaj” sada se zove „Ažuriraj automatski”, za Steam tržište i za pakete. Ažuriranje ondje ništa ne briše. Povijest je i „Predmeti iz 1 igara”. Kartica tržišta kaže i koju igru čita: počinje od samog Steama.
- **Testovi:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Dodano – Dnevnik za inventar
- **Svaki predmet ima povijest (zadano isključeno):** kad se uključi, svako čitanje inventara s datumom i vremenom bilježi što je novo, nestalo, više, manje, skuplje ili jeftinije. Igra čiji inventar Steam ne da ne broji se kao nestala. Vrijeme prije uključivanja ne može se nadoknaditi.
- **„Povijest”:** novi prikaz navodi sve promjene; „Što je bilo određenog dana” pokazuje što je koji dan bilo tvoje i koliko je tada vrijedilo. Desnim klikom na predmet i opcijom „Količina i cijena kroz vrijeme” dobivaš njegov grafikon, popis i izvoz u CSV.
- **Ti biraš koliko dugo:** 3, 7, 14 ili 30 dana, 3 ili 6 mjeseci, 1 godina, sve ili vlastiti broj dana; za sve predmete ili za jedan. Kraće razdoblje pita prije nego što se stariji unosi izbrišu. Inventar se može čitati sam svaka 24 sata, pa se ne propušta nijedan dan.
- **Grafikoni** cijena i vrijednosti sada nude i 3, 7 i 14 dana te 6 mjeseci.

### Ispravljeno – Rijetko rušenje
- **Traženje zastoja moglo je izazvati rušenje:** od v2.3.9 zapisnik bilježi gdje je prozor zapeo. To je gledanje moglo predugo održavati na životu napola nacrtan dio prozora, pa se program mogao srušiti. Sada samo čita.
- **Testovi:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Ispravljeno – Prozor je čekao međuspremnik
- **Popis promjena bez stanke:** cijelo je vrijeme bio u međuspremniku, ali je otvaranje moralo čekati da drugi dio programa završi spremanje velikog popisa, što je ubrzo nakon pokretanja moglo trajati sekundama. Sada se čita izvan prozora.
- **Čitanje više ne stoji u redu iza spremanja:** to vrijedi za svaki popis u međuspremniku, na primjer cijene, pakete i biblioteku.
- **Zapisnik kaže gdje je zapelo:** ako prozor ne odgovara dulje od 1,5 sekundi, zapisnik bilježi što je upravo radio.
- **Testovi:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Dodano – Inventar pamti sve
- **Sadržaj i cijene ostaju:** stranica Inventar odmah se otvara s onim što je zadnje znala, i bez mreže ili prijave. Stare cijene posive umjesto da nestanu. Ništa se nikad ne prodaje po staroj cijeni; Steam se najprije ponovno pita.
- **„Povijest cijena”:** desni klik na predmet pokazuje grafikon s brojem prodanih komada, stupac s kretanjem u 30 dana i izvoz u CSV. „Vrijednost kroz vrijeme” pokazuje koliko je tvoj inventar vrijedio dan po dan.
- **„Cijelo tržište” (zadano isključeno):** stavlja oko 460.000 predmeta s cijenom i ponudama u međuspremnik i čini ih pretraživima. Pita polako i bez tvoje prijave, pamti svoje mjesto i može se pauzirati. Sva su ograničenja opcije.
- **Testovi:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Ispravljeno – Pronađeno u zapisniku svakodnevice
- **Datoteka u uporabi više se ne smatra oštećenom:** kad bi antivirus ili program za sinkronizaciju na trenutak držao datoteku postavki, program se vraćao na stariju kopiju. Sada kratko pričeka i ponovno pročita datoteku.
- **Igre koje Steam odbija:** bez licencije na tvojem računu u svakom su prolazu završavale kao pogreška. Ako Steam neku odbije dvaput iako je na mreži, sada se neko vrijeme izostavlja i kasnije se ponovno pita.
- **Inventar i tržište:** ako Steam zajednica ne poznaje tvoju prijavu, stranica inventara sada pokazuje gumb koji te do nje vodi. Program više ne čeka ni uvijek iznova do 20 sekundi.
- **Pomoćnik za događanja:** nakon zadnje igre u redu daje Steamu trenutak da doda predmet rasprodaje prije nego što za taj dan stane.
- **Testovi:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Promijenjeno – Samo jedan prozor
- **Klasičnog prozora više nema:** crtao ga je Tkinter, koji je zastajkivao. Tko ga je koristio, nakon ažuriranja bez ikakva truda dobiva novi prozor (Qt); postavke i pokrenute igre ostaju. Natrag možeš starijim verzijama u prozoru za ažuriranje ili oproštajnim izdanjem.
- **Sada i u novom prozoru:** gumb za besplatni ključ za IsThereAnyDeal, „32/32 PUNO” na vrhu, napomena kad API ključ ima pogrešnu duljinu, poruka kad spremanje ne uspije i više redaka u zapisniku.
- **Rijetko rušenje odmah nakon pokretanja:** memorija se sada posprema samo u niti koja crta prozor, nikad usred crtanja. To je bio najvjerojatniji uzrok.
- **Testovi:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Ispravljeno – Pretraga paketa
- **Stari paketi odlaze:** kad je katalog paketa prvi put bio potpun, pretraga paketa mogla je i dalje pokazivati zastarjele pakete. Sada odmah nestaju.
- **Testovi:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Ispravljeno
- **Postavke u novom prozoru:** opcije ispod sklopljenog bloka *Napredno* nestajale su s njim, na primjer tablica međuspremnika. Opet su vidljive.

- **Testovi:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Dodano – Filtriraj popis vremena igranja
- **Kartice iznad popisa vremena igranja:** *Sve*, *Otvoreno*, *Gotovo* i *preskočeno*, svaka sa svojim brojem igara, baš kao kod postignuća i besplatnih paketa. U klasičnom i novom prozoru.
- **Uvijek uživo:** igra koja dosegne cilj sama prelazi s *Otvoreno* na *Gotovo*. Odabrani redoslijed ostaje, a Vrijeme igranja i Postignuća pamte svaka svoju karticu.
- **Testovi:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Dodano – Rasvjeta računala u bojama prozora
- **Tipkovnica, miš, ventilatori i memorija sudjeluju:** pokazuju iste pokretne boje kao trčeće svjetlo prozora, u istom ritmu. Spor komet klizi od lampice do lampice umjesto da skače.
- **Dva puta, ništa za instalirati:** preko OpenRGB-a ako ga već koristiš (ondje uključi „SDK Server”), inače preko Dynamic Lightinga u Windowsima, koji radi samo dok je prozor u prvom planu.
- **Stara se rasvjeta vraća:** kad je isključiš, kad se program zatvori i, nakon rušenja, pri sljedećem pokretanju. Boje se nikad ne zapisuju u memoriju uređaja.
- **Zadano isključeno, s mnogo opcija:** učinak, boje, smjer, brzina, svjetlina, jedno svjetlo kroz sve uređaje ili puni krug na svakom, samo dok igre rade i kvačica za svaki uređaj. U oba prozora.
- Eksperimentalno: još nije testirano s pravim RGB uređajima. Radi li ti ili ne, javi nam u GitHub prijavi.
- **Testovi:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Poboljšano – Novi prozor radi glatko
- **Dizajni i stranice:** novi dizajn više ne zamrzava prozor. Što vidiš, mijenja se odmah, ostalo slijedi. Stranice i izbornici otvaraju se bez spore animacije, a velike skupine postavki slažu se malo-pomalo.
- **Trčeće svjetlo:** spor komet sada klizi ravnomjerno umjesto da se trza.
- **Popisi:** sve igre koje rade su zelene. Klik na prazno mjesto uklanja oznaku, a oznaka ostaje na svojoj igri kad se popis skrati ili produlji. Enter otvara označenu igru, izbornik igre kaže kad nedostaje licencija, a kopiranje AppID-a potvrđuje se porukom.
- **Testovi:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Poboljšano – Najprije prozor, sve ostalo poslije
- **Prozor više ne visi nakon pokretanja:** skrivena stranica postavki prije se slagala pri svakom pokretanju i blokirala prozor dok se čitala biblioteka. Sada se to događa kad otvoriš stranicu. U testu s bibliotekom od 8 sekundi najdulji je zastoj pao s 8 sekundi na pola sekunde (Linux).
- **Jedno za drugim:** najprije dolaze igre koje rade i pregled. Steam prijava, katalog Steama i provjera profila slijede redom. Biblioteka više ne čeka ni do 20 sekundi na nevidljivi preglednik koji obnavlja prijavu. Možeš odabrati *Sve odjednom* i postaviti stanke pod „Općenito” (novi prozor) ili „Dodaci” (klasični prozor).
- **Ispravljeno – pokretanje neposredno prije ažuriranja gubilo se:** ako bi se nakon pritiska na Pokreni program ponovno pokrenuo zbog ažuriranja dok se biblioteka još čitala, nova verzija za to nije znala. Sada pokreće prolaz. Nakon ažuriranja biblioteka se čita jednom umjesto dvaput.
- **Ispravljeno – zatvoren prozor sada stvarno završava:** na jednom je računalu program klasičnog prozora nakon zatvaranja nevidljivo ostajao i satima držao 2 GB. Sada završava odmah nakon spremanja, kao i novi prozor.
- **Testovi:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Poboljšano – Četvrtina memorije
- **Mnogo manje RAM-a:** s cijelim katalogom Steama (317.000 aplikacija) prozoru je trebalo 1393 MB, sada 331 MB (izmjereno na Linuxu).
- **Ti biraš:** pod „Međuspremnik i katalog Steama” postoje *Automatski*, *Sve u RAM-u* i *Samo aktivni dio* (210 MB u istom testu). *Automatski* od 24 GB ugrađenog RAM-a naviše zadržava sve; granica i broj aplikacija koje ostaju mogu se postaviti. Uz *Samo aktivni dio* pretraga trgovine s filtrima traje nekoliko sekundi.
- **Lakši procesi igara:** mali proces svake igre više ne učitava postavke. Uz 32 igre istodobno to se zbroji.
- **Testovi:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Ispravljeno
- **Novi prozor i način poslužitelja:** odgovor „Da” na pitanje o završetku pokrenutog načina poslužitelja samo je tvrdio da je završio. Sada stvarno završava.

## [2.0.1] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Ispravljeno – Qt
- **Novi prozor (Qt) mnogo rjeđe zapinje:** pozadinski posao sada se miče u stranu dok prozor crta.
- **Testovi:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Dodano – Godišnji pregled
- **Osobni dosje tvojeg računala:** gumb *Godišnji pregled* na stranici statistike otvara dosje s pet stranica: radni karton, smjene, zaduženja, priznanja, preporuka. Svaka se stranica može spremiti kao slika.
- **Samo dokazano:** broji zabilježene prolaze i vremena otključavanja sa Steama, ništa ne procjenjuje i kaže od kojeg dana ima podataka. Pri prvom pokretanju starije prolaze čita iz zapisnika programa. Uz više Steam računa to izostavlja jer zapisnik ne kaže čiji je prolaz bio.
- **Šest opcija:** na primjer broj igara na popisu, skrivanje naziva igara ili obične rečenice umjesto namigivanja.
- **Testovi:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Ispravljeno – Popis međuspremnika
- Klik na *Nazivi oznaka* ili *Nazivi i verzije iz Radionice* na popisu međuspremnika opet pokazuje čemu međuspremnik služi, umjesto ničega.
- **Testovi:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Ispravljeno – Prozor ostaje na svojem monitoru
- **Nakon ažuriranja u smanjenom stanju:** poslije se mali prozor mogao otvoriti na glavnom monitoru. Sada se prije smanjivanja stavlja na svoje mjesto.
- **Pomaknut ili skriven:** maksimiziran prozor premješten na drugi monitor s Win + Shift + strelica sljedeći se put ondje i otvara, a prozor skriven kraj sata zadržava zadnje mjesto.
- **Testovi:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Ispravljeno – Vrijeme igranja broji se jednom
- **Nakon zaustavljanja ili pauze:** prolaz se više ne dodaje satima koje je Steam već ažurirao. Prije su se takve igre smatrale gotovima i pri sljedećem pokretanju izostavljale, sve do ponovnog pokretanja programa.
- **Testovi:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Promijenjeno – Uredan novi prozor sa zumiranjem
- **Svaki posao ima vlastitu stavku izbornika:** *Vrijeme igranja*, *Postignuća* i *Besplatni paketi* sada stoje jedno uz drugo, razvrstani pod *Idlanje*, *igre* i *Rezultati*. Izbornik pokazuje svoje nazive i koliko igara radi.
- **Prebacivanje je prebacivanje:** klik na *Postignuća* više ne ostavlja stari popis vremena igranja dok je program zauzet. Polja za pretragu opet stoje iznad svojih stupaca.
- **Zumiranje:** povećaj ili smanji popise gumbima uz pretragu, s Ctrl + kotačić miša ili Ctrl + i Ctrl − (70–250 %). Može se povećati i cijeli prozor (80–200 %, nakon ponovnog pokretanja).
- **Postavke kao u Windowsima:** zbijene, u sredini i razvrstane u pet područja umjesto razvučene preko cijelog zaslona. Ažuriranja imaju vlastitu stranicu.
- **Testovi:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Novo – Brojevi redaka na svakom popisu igara
- **Brojevi sasvim lijevo:** popisi *Vrijeme igranja* i *Postignuća* sada broje svoje retke, kao što su to Besplatni paketi već radili: obični brojevi koji pri pomicanju pokazuju koje mjesto popisa gledaš. Nakon svakog novog redoslijeda, kartice ili pretrage opet počinju od 1.
- **Samo orijentir:** brojevi ništa ne poredavaju; redoslijed i dalje dolazi iz izbornika. Klik na „#” ništa ne mijenja, a beskorisno polje za pretragu iznad njega u Besplatnim paketima je nestalo.
- **Može se isključiti:** nova opcija u postavkama obaju prozora, sprema se kao `row_numbers` u `config.json`.
- **Testovi:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

- **Testovi:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Ispravljeno – Novi je prozor gladak i pokazuje svoje popise
- **Filtri opet pokazuju svoje igre:** *Otvoreno*, *Gotovo* i ostali filtri kod postignuća nakon klika su ostajali prazni. *Besplatni paketi*, upravitelj pohrane i tržište imali su istu grešku. Promjena sada traje nekoliko stotinki.
- **Pomicanje izgrađeno iznova:** jedno klizanje koje odmah slijedi kotačić i nikad ne traje dulje kad je program zauzet. Kližu i dodirne podloge i kotačići koji se slobodno vrte. Redci se crtaju jednom, a zatim samo pomiču.
- **Slike su tu prije tebe:** spremljene slike cijele biblioteke nakon pokretanja čitaju se u memoriju. One koje nedostaju tiho se dohvaćaju sa Steama.
- **Vrijeme igranja i Postignuća izmjenjuju se odmah,** a spor odgovor Steama nakon neuspjele igre više ne zadržava prozor.
- **Podesivo:** osjećaj klizanja, nacrtani redci, čitanje unaprijed, dohvaćanje unaprijed i memorija za slike (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` u `config.json`).
- **Testovi:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Ispravljeno – Mali prozori
- **Novi prozor:** u uskom prozoru redovi gumba nastavljaju se u drugom retku, ploča s filtrima se sklapa, a nazivi igara ostaju čitljivi umjesto da se skupe na tri slova.
- **Klasični prozor:** statusni redak na dnu i gumbi za uvoz iz SteamDB-a bili su istisnuti iz slike i opet su vidljivi. Redovi gumba nastavljaju se u drugom retku, a filtri kod *Besplatnih paketa* u niskom se prozoru sklapaju u jedan redak (klik na naslov ih otvara).
- **Naredbeni redak i poslužitelj:** promijenjene postavke obitelji i cilja primjećuju se i dok se biblioteka učitava.
- **Testovi:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Promijenjeno – Novi prozor (Qt)
- **Gladak i moderan:** program se otvara s novim prozorom. Popisi se glatko pomiču i zaustavljaju na cijelim recima, a izgleda jednako na Windowsima, macOS-u i Linuxu. Preselile su se sve stranice i sve opcije.
- **Dizajni i trčeće svjetlo:** gotovi dizajni ili vlastite boje i obojeno svjetlo koje trči oko prozora, kartica ili tablice. Sve je podesivo i može se isključiti.
- **Bez grafičkog sloja:** prozor crta bez Direct3D-a i OpenGL-a, pa se MSI Afterburner i RivaTuner ne miješaju.
- **Klasični prozor zasad ostaje:** *Klasični prozor* dolje lijevo ponovno pokreće program s njim, a *Novi prozor (Qt)* u njegovim postavkama vodi natrag. Pokrenute igre rade dalje.
- **Dobro je znati:** preuzimanje je veće jer s njim dolazi Qt. Gdje se novi prozor ne može otvoriti (na primjer na macOS-u prije verzije 14), klasični se otvara sam.
- **Ispravljeno – nakon pauze:** kad je program pauzirao jer se igralo, jer je bio u uporabi drugi uređaj ili je tako rekao raspored, pauzirane su igre odmah nakon nastavka opet završavale i ispadale iz prolaza. Sada nastavljaju.
- **Testovi:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Ispravljeno – Ponovno pokretanje nakon ažuriranja
- **Prozor se može odmah koristiti:** katalog trgovine i popis cijena čitaju se u pozadini. Prije je program nakon pokretanja oko deset sekundi mogao pokazivati „ne reagira”.
- **Igre koje rade više se ne prikazuju kao zaustavljene:** dok ih nova verzija ne preuzme, piše „preuzima se”. *Pokreni* toliko dugo ostaje zaključan, pa nijedna igra ne radi dvaput.
- **Pravi monitor:** maksimiziran prozor otvara se na monitoru na kojem je bio, a ne na glavnom.
- **Testovi:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Dodano – Naredbeni redak i način poslužitelja
- **Tipkaj umjesto da klikaš:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` i drugo upravljaju pokrenutim programom, uz `--json` i izlazne kodove za skripte.
- **Način poslužitelja:** `steam-idle serve` radi bez ikakvog prozora, s istim postavkama, rasporedima, pauzama, telefonskim daljinskim upravljačem i AI pristupom. Čeka Steam, pauzira kad ga nema i uredno staje.
- **Docker slika:** `ghcr.io/rheinwolf/steam-idle-automation:server` sa Steamom i prozorom preglednika za prijavu. Prijavljuješ se ti. Prijava i idlanje u kontejneru još nisu isprobani s pravim računom.
- **Podesivo:** nova skupina postavki *Naredbeni redak i način poslužitelja* (`cli_*`, `server_*` u `config.json`). Postignuća svaki put trebaju `--yes`.
- **Testovi:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Ispravljeno – Kotačić miša pomicao je dva prozora odjednom
- **Pomiče se samo prozor ispod miša:** dok je kartica *Postavke* bila otvorena, okretanje kotačića u drugom prozoru (spremljene igre, postignuća, popisi, bilo koji dijalog) pomicalo je i stranicu postavki iza njega. Stranica postavki slušala je svaki pokret kotačića u cijelom programu. Sada se pomiče samo kad je miš iznad same stranice; tekstno polje ili popis na stranici koji se još može pomicati zadržava kotačić, a padajući popis ili brojčano polje više ne miču stranicu dok im se vrijednost mijenja.
- **Testovi:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Ispravljeno – Prozor se smrzavao na „Traži ažuriranja”
- **Nema više smrzavanja:** kad Windows programu ne da pisati u vlastitu mapu (obično kod instalacije za sve korisnike u Program Files), *Traži ažuriranja* – i automatska provjera svakih 6 sati – smrzavalo je cijeli prozor čim bi se pronašla nova verzija. Igre su u pozadini nastavljale idlati dok se program ne bi zatvorio. Uzrok je bila provjera pisanja u ugrađenom ažuriranju: Windows odgovara „pristup odbijen”, a Pythonova funkcija za privremene datoteke to čita kao „taj je naziv zauzet” i pokušava sa sljedećim – do otprilike dvije milijarde puta. Provjera sada zapiše jednu običnu probnu datoteku i odmah odgovara.
- **Važno za 1.3.8–1.4.3:** verziju 1.4.4 jednom instaliraj s `…-Windows-Setup.exe` sa stranice izdanja; prozor za ažuriranje stare verzije opet bi se smrznuo.
- **Testovi:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Dodano – Program govori 17 jezika
- **15 novih jezika:** francuski, španjolski, talijanski, portugalski (Brazil), nizozemski, poljski, ruski, ukrajinski, turski, japanski, kineski (pojednostavljeni), kineski (tradicionalni), korejski, arapski i hindski pridružuju se engleskom i njemačkom – svih otprilike 1530 tekstova programa, s istim rezerviranim mjestima (test provjerava svaki).
- **Slijedi jezik sustava:** *Postavke → Jezik* počinje na *Auto / sustav* (preporučeno). Program tada koristi jezik prikaza Windowsa (na macOS-u/Linuxu jezik sustava), a ako taj jezik nije jedan od 17, vraća se na engleski. Svaki se jezik može odabrati i ručno; `config.json` čuva ga kao `language` (prazno = automatski). Promjena vrijedi nakon ponovnog pokretanja, a program to i kaže.
- **Brojevi i Steamovi tekstovi se slažu:** jezici koji pišu 1,5 dobivaju decimalni zarez, a Steamove stranice i nazivi postignuća traže se na odabranom jeziku (hindski koristi engleski jer Steam nema hindski).
- Arapski se prikazuje slijeva nadesno jer Tkinter nema raspored zdesna nalijevo. Flutter program i dalje govori engleski i njemački.
- **Testovi:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Nema zasebnih promjena – vidi [zajednički popis promjena](CHANGELOG.md).
- **Testovi:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Dodano – Cijeli katalog Steama u međuspremniku, međuspremnici u vlastitoj mapi
- **Cijeli katalog Steama (po želji, zadano isključeno):** *Postavke → Spremi cijeli katalog Steama* učitava popis aplikacija i brojeve postignuća **svake aplikacije na Steamu** (Web API ključ + SteamID64) i provodi provjeru Steam profila („Steam još upoznaje ovu igru”) za svaku igru s postignućima – najprije za tvoje. Nova je igra tada već poznata kad stigne. Sprema se, poredano od 0 do ∞, u `steam_catalog.json`.
- **Ažuriraj ili izgradi iznova:** *Ažuriraj katalog* pita samo za nove i promijenjene aplikacije (i automatski jednom dnevno); *Ponovno izgradi katalog …* nakon pitanja briše `steam_catalog.json` i `profile_features_cache.json` i počinje od nule. Prva puna provjera profila u pozadini traje oko dva dana (jedna stranica trgovine svake 2,5 sekunde), a poslije se dodaju samo nove igre.
- **Besplatni paketi** koriste brojeve postignuća iz kataloga i za njih više ne pitaju Steam.
- **Mapa međuspremnika:** svaki međuspremnik sada živi u vlastitoj mapi, odvojeno od postavki i napretka – zadano `<data folder>\cache`, a u postavkama se može odabrati bilo koja druga mapa. Postojeći se međuspremnici jednom sele onamo, ništa se ne prepisuje i ne učitava ponovno; ažuriranja programa nikad ih ne diraju. Oba programa koriste istu mapu (ključ `cache_dir` u `config.json`).
- **Testovi:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Dodano – Izvorna preuzimanja za Windows ARM64
- **Windows ARM64:** nova preuzimanja za ARM prijenosnike (npr. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Prozor radi kao izvorni ARM64 kod umjesto u x64 emulaciji Windowsa.
- **Steamov dio ostaje x64:** Valve isporučuje Steamovu biblioteku (`steam_api64.dll`) samo za x64, a ARM64 program je ne može učitati. Zato mali radni proces svake igre ostaje x64 i radi u emulaciji Windowsa, baš kao i sam Steam na ARM prijenosnicima. Dolazi unutar ARM64 preuzimanja kao `steam_worker_x64.exe`.
- **Ažuriranja ostaju ARM64:** ARM64 verzija ažurira se samo na ARM64 datoteke, a x64 verzija nikad ih ne uzima.
- **Testovi:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI gradi oba programa na pravom Windows ARM64 računalu

## [1.1.7] – 2026-12-20

### Promijenjeno – Svaka je JSON datoteka čitljiva i poredana
- **Poredano od A do Ž, od 0 do beskonačno:** svaka datoteka s podacima koju program zapisuje (postavke, popisi gotovih igara, provjera Steam profila, međuspremnici trgovine, cijene …) sada navodi unose redoslijedom za čitanje: nazive abecedno, AppID-ove po vrijednosti (9 prije 10 prije 100). Novoprovjerena igra slaže se na svoje mjesto umjesto da se dodaje na kraj.
- **Čitljivo svugdje:** sve JSON datoteke sada imaju čitljiv raspored s jednim unosom po retku, nijedna više nije jedan beskrajni redak. Datoteka zapisnika ostaje kakva jest.
- **Redoslijed koji nešto znači ostaje:** popisi kojima je redoslijed važan (pravila zbirki, redoslijed pretrage, vremenske crte) zadržavaju ga. Popisi AppID-ova (popis izuzetaka, dodatni AppID-ovi, iznimke za pauzu) spremaju se poredani.
- **Jednako u objema aplikacijama:** Python i Flutter zapisuju potpuno istu datoteku. Postojeće datoteke poredaju se pri sljedećem spremanju.
- **Testovi:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` prošireno

## [1.1.6] – 2026-12-20

### Dodano – Svako izdanje ima paket
- **Paketi za svako izdanje:** radni tijek *Record a deployment* sada provjerava i ima li verzija svoj paket na ghcr.io. Ako nedostaje, jednom ga gradi iz oznake te verzije i objavljuje. Nedostajao je samo 0.0.3; sva ostala izdanja već su ga imala.
- **Deployment za svako izdanje:** svih 111 izdanja, od 0.0.3 do 1.1.4, sada je zabilježeno kao GitHub deployment koji vodi na svoju stranicu izdanja.
- **Testovi:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Promijenjeno – Windows .exe datoteke Microsoft Defenderu više ne izgledaju kao zlonamjerni softver
- **Vlastiti bootloader:** strojno učenje Microsoft Defendera prenosivu verziju v1.1.4 nazvalo je „trojancem” – lažna uzbuna. Uzrok je gotovi PyInstallerov bootloader (mali raspakirivač na početku .exe datoteke), koji tisuće uzoraka zlonamjernog softvera dijele bajt po bajt. Svako izdanje sada prevodi vlastiti bootloader iz izvornog koda, a provjera zaustavlja izdanje ako se gotovi opet uvuče.
- **Podaci o datoteci:** svaka Windows .exe datoteka sada navodi izdavača (Rheinwolf), proizvod, verziju i autorska prava (desni klik → *Svojstva* → *Detalji*).
- **Česta pitanja:** što učiniti kad Defender ili drugi antivirus prijavi program.
- **Testovi:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Dodano – Potpun plan razvoja, svako izdanje postaje deployment
- **Plan razvoja opet potpun:** plan razvoja u README-u (engleski i svih 16 prijevoda) opet navodi svaku objavljenu verziju, od 0.0.2 do 1.1.4. Novi test pazi da nijedna verzija ne može izaći bez svojeg retka.
- **Deploymenti:** svako dovršeno izdanje sada se bilježi kao GitHub deployment (okolina *release*) koji vodi na svoju stranicu izdanja – tek kad su sve datoteke poslane. Starije verzije mogu se zabilježiti novim radnim tijekom *Record a deployment*.
- **Testovi:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Dodano – Provjera Steam profila: objašnjena u postavkama + početak ispočetka
- **Postavke pokazuju provjeru:** pod *Kao Steam profil* redak uživo kaže dokle je stigla (npr. *provjereno 1514 od 2600 igara – radi, još najviše oko 45 min*; na kraju: koliko ih se broji, koliko ih Steam izostavlja, koliko ih nema stranicu trgovine), uz jednostavno objašnjenje zašto broj počinje kao procjena i postaje točan igru po igru.
- **Pokreni provjeru ispočetka …** (najprije pita) potpuno briše `profile_features_cache.json`, zajedno s kopijom, i ponovno provjerava svaku igru – za slučaj da broj izgleda krivo ili je provjera stala s pogreškama. Provjera koja još traje staje i ne može vratiti staru datoteku.
- **Ispravljeno – previsok broj za Steam profil:** prečice „više od 100 postignuća” i „Steamove kolekcionarske kartice” brojile su se kao „broji se na profilu” – pogrešno za starije igre („18+”: 5000 postignuća, „Deuterium Wars”: kartice, obje Steam izostavlja). Sada se čita stranica trgovine svake igre; stari međuspremnici jednom zaboravljaju svoje odgovore „broji se” i provjeravaju ih ponovno.
- **Testovi:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Dodano – Nastavi raditi kraj sata + pamćenje prozora
- **Što radi X:** *Postavke → Dodaci → gumb X prozora*: svaki put pitaj, nastavi raditi kraj sata ili zatvori. Pitanje ima opciju da se izbor zapamti.
- **Ikona kraj sata (područje obavijesti):** lijevi klik = mali pregled u bojama programa (Vrijeme igranja, Postignuća, Besplatni paketi sa stanjem, trakom napretka, brojevima i preostalim vremenom), dvostruki klik = otvori prozor, desni klik = izbornik sa stanjem, *Otvori prozor*, pokretanjem/zaustavljanjem vremena igranja i postignuća i *Zatvori program*. Opis ikone pokazuje sažetak u jednom retku. Po želji se onamo skriva i gumb za smanjivanje. Razgovara izravno s Windowsima, bez dodatnih paketa.
- **Pamćenje prozora:** monitor, položaj, veličina i maksimizirano/cijeli zaslon (**F11**) vraćaju se pri sljedećem pokretanju. Ako tog monitora više nema, prozor se otvara na glavnom umjesto izvan zaslona.
- **Automatsko pokretanje *minimizirano*** ide kraj sata kad se ikona koristi.
- **Testovi:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Ispravljeno – *Poveži Claude Desktop* s novijim verzijama Claude Desktopa
- **Opet prava datoteka:** novije verzije Claude Desktopa preselile su svoje podatke u `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Gumb je i dalje pisao u staru mapu, u kojoj je ostala samo bilješka o preseljenju, pa Claude program nikad nije vidio. Sada pronalazi novu mapu (izravno ili preko bilješke) i piše onamo; kad se Claude preseli, stare se mape ostavljaju na miru.
- **„Povezano” govori istinu:** stari unos u mapi koju Claude više ne čita više se ne smatra povezanim.
- 🔒 I dalje samo datoteke naziva `claude_desktop_config.json`, u mapi `Claude` ili u mapi `claude_<id>` izravno unutar `Claude-Data`. Iz bilješke se uzima samo naziv mape, nikad putanja.
- **Testovi:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Dodano – AI pomoćnici (MCP)
- **AI pomoćnici (MCP):** program govori **MCP** (Model Context Protocol), otvoreni standard koji razumiju Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio i mnogi drugi. Jedno sučelje za svaki AI – nijednom ne treba vlastito.
- *Postavke → AI pomoćnici (MCP) → dopusti AI pomoćnike.* Klikni **Poveži Claude Desktop** – ili **Druge AI aplikacije…**, odaberi svoju i kopiraj prikazani tekst.
- **Uvijek (samo čitanje):** stanje svih triju načina s preostalim vremenom · pretraga velikih popisa (tisuće igara) po nazivu, stanju, napretku, satima ili otvorenim postignućima · statistika popisa · pronalazak jedne igre svugdje · zapisnik (tajne filtrirane) · događaji (prolaz gotov, cilj dosegnut, paketi dodani) · ovaj priručnik na 17 jezika.
- **Samo uz dopušteno upravljanje:** pokretanje/zaustavljanje vremena igranja, postignuća i besplatnih paketa · ponovno učitavanje biblioteke · broj igara istodobno · pokretanje/zaustavljanje jedne igre. Postignuća uz to trebaju tvoje *Da* u razgovoru: AI mora najprije pitati.
- 🔒 Sluša **samo na 127.0.0.1** – ništa na tvojoj mreži ili internetu ne može do njega. Treba **vlastiti ključ** (ne telefonski kod). 10 pogrešnih ključeva zaključava ga na minutu. Nikad ne predaje Steam Web API ključ, kolačiće prijave, telefonski kod ni njegovu tajnu. Redci zapisnika se filtriraju.
- **Testovi:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Dodano – Broj postignuća kao na Steam profilu
- **Dva broja, svaki se može uključiti ili isključiti:** *Cijela biblioteka* zbraja sva postignuća svih tvojih igara (kao prije). *Kao Steam profil* izostavlja igre na čijoj stranici trgovine piše „Steam is learning about this game” – Steam ih ne broji u postignuća i prijeđene igre na profilu, pa je profil pokazivao manje. Oba su prekidača u postavkama uz prirodno otključavanje; *Zašto dva broja?* objašnjava to podrobno.
- **Kako program to saznaje:** više od 100 postignuća ili Steamove kolekcionarske kartice uvijek se broje; inače se stranica trgovine čita jednom (jedna stranica svake 2 sekunde, da Steam nikad ne blokira) i pamti u `profile_features_cache.json` (zajedničko obama programima).
- **Testovi:** 9 novih testova (`test_profile_features.py`), 579 ukupno.

## [1.0.8] – 2026-12-20

### Dodano – Kombinirani cilj: plaćene igre po cijeni, sve ostalo po vremenu igranja
- **Novi način cilja *Kombinirano*:** igre s cijenom idlaju do svojeg cilja cijene po satu (na primjer 0,00 €/h), a besplatne igre, besplatne licencije, aplikacije, alati i igre bez cijene do zadanog ciljnog vremena igranja – oboje u jednom prolazu.
- **Siguran početak:** dok se cijene još učitavaju, ništa se ne pokreće; uz ciljno vrijeme 0 idlaju samo igre s cijenom.
- **Promijeni cilj tijekom prolaza:** prebacivanje između zadanog vremena, beskonačnog, cijene po satu i kombiniranog (ili promjena sati ili cilja €/h) dok Vrijeme igranja radi sada najprije pita. Nakon potvrde red se slaže iznova, a igre kojima se preostalo vrijeme mijenja odmah se ponovno pokreću s novim preostalim vremenom – već odrađeno vrijeme se broji.
- **Testovi:** 6 novih testova (`test_price_target.py`, `test_live_retarget.py`), 570 ukupno.

## [1.0.7] – 2026-12-20

### Dodano – Ukupni kraj za sva tri načina
- **Jedan završetak za sve:** nova traka *Ukupni kraj (svi načini)* na vrhu pregleda kaže koliko traje dok Besplatni paketi ne preuzmu sve, dok se ne otključa svako postignuće i dok svaka igra ne dosegne ciljne sate. Načini rade usporedno, pa to nije zbroj triju završetaka, nego trenutak kad je gotov najsporiji – *usko grlo*, navedeno odmah uz datum.
- **Namjerno usporedno:** preuzete igre stižu izmjerenom brzinom Besplatnih paketa, igra s postignućima najprije se otključava, a poslije idla, a Postignuća i Vrijeme igranja zadržavaju svoje granice i dijele Steamova 32 mjesta. Tvoj dnevni ritam vrijeme rada pretvara u pravi datum. Dok ništa ne radi, unaprijed prikazuje označene korake Besplatnih paketa. Prijeđi mišem za izračun korak po korak.
- **Testovi:** 13 novih testova (`test_total_eta.py`, slučajeva zajedničkih s Flutter programom), 564 ukupno.

## [1.0.6] – 2026-12-20

### Promijenjeno – stranica postavki koristi širinu velikih zaslona
- **Do tri stupca:** u širokom prozoru (od oko 2100 px, npr. zaslon od 32" preko cijelog zaslona) kartica Postavke svoje skupine pokazuje u tri stupca, od oko 1300 px u dva, ispod toga u jednom kao prije. Koja skupina stoji u kojem stupcu, čvrsto je određeno, pa ništa ne skače.
- **Redci se lome umjesto da se režu:** redovi gumba i polja koji više ne stanu u uži stupac nastavljaju se u sljedećem retku, a dugi savjeti lome se prema širini stupca.
- **Testovi:** 3 novih testova (`test_settings_layout.py`), 551 ukupno.

## [1.0.5] – 2026-12-19

### Ispravljeno – „sesija istekla” unatoč valjanoj prijavi
- **Nema više lažnog „sesija istekla”:** nakon otprilike 30 preuzimanja u nekoliko minuta Steam je na sljedeća odgovarao slanjem na stranicu za prijavu – a sama je prijava bila u redu (provjera je to svaki put potvrdila). Program je to shvaćao kao isteklu sesiju, uvijek je iznova obnavljao i na kraju tražio nove kolačiće. Sada provjerava prijavu: valjana prijava, a ipak slanje na stranicu za prijavu = Steamovo ograničenje aktivacija, pa počinje uobičajeno čekanje, a sesija se ostavlja na miru.

### Promijenjeno – Besplatni paketi samo preuzimaju pakete
- **Nema više automatskog lanca:** *Pokreni* kod Besplatnih paketa sada samo preuzima pakete – uz čekanje i, ako je uključena, beskonačnu petlju koja nakon čekanja dohvaća sljedeće. Nestali su prekidači *Ponovno učitaj biblioteku*, za otključavanje postignuća i za idlanje vremena: Postignuća i Vrijeme igranja pokreću se na svojim karticama, a Besplatni paketi ih više ne preuzimaju. Stare se postavke automatski isključuju.
- **Testovi:** 7 novih testova (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 ukupno.

## [1.0.4] – 2026-12-19

### Ispravljeno – Svako izdanje sadrži točno svoju verziju
- **Izdanje gradi pravi commit:** svaki posao izgradnje izdanja sada preuzima točno onaj commit koji ga je pokrenuo. Prije je posao uzimao ono na što je `main` pokazivao pri njegovu pokretanju, pa je pull request spojen tijekom izgradnje mogao završiti pod prijašnjim brojem verzije ili bi se neka verzija preskočila (tako je v1.0.0 ostao bez preuzimanja).
- **Testovi:** 3 novih testova (`test_release_workflow.py`), 541 ukupno.

## [1.0.3] – 2026-12-19

### Ispravljeno – paketi se dodaju redoslijedom koji popis pokazuje
- **Najprije se uzima vidljivi vrh:** uz pretragu trgovine *najnovije* i popis poredan po postignućima program je uzimao najnovije naslove (često bez poznatog broja postignuća, dakle daleko dolje na popisu), a vrh popisa nikad se nije micao. Sada pakete uzima točno redoslijedom koji popis pokazuje: naslov na vrhu provjerava se, dodaje i napušta popis *Otvoreno*, a zatim se pomiče sljedeći.
- **Testovi:** 3 novih testova (`test_claim_follows_view.py`), 538 ukupno.

## [1.0.2] – 2026-12-19

### Ispravljeno – Spremanje otporno na rušenja, oba programa odjednom
- **Nema više izgubljenih ili napola zapisanih datoteka:** svaka datoteka s podacima (postavke, gotove igre, povijest besplatnih paketa, međuspremnici, certifikat telefonskog daljinskog upravljača …) zapisuje se u privremenu datoteku jedinstvenog naziva, provjerava i tek tada zamjenjuje. Pri rušenju, nestanku struje ili punom disku ostaje prijašnja verzija.
- **Automatski popravak:** zadnja dobra verzija ostaje kao `<file>.bak`. Oštećena se datoteka pri pokretanju vraća iz nje, oštećena se čuva kao `<file>.corrupt`, a program ti to kaže.
- **Python i Flutter istodobno:** spremanje zapisuje samo postavke koje promijeniš i čuva ono što je drugi program u međuvremenu promijenio (ista postavka: pobjeđuje kasnije spremanje); popisi gotovih igara se spajaju.
- **Neuspjela spremanja se prikazuju:** pun disk ili nedostatak prava pisanja sada daje jasnu poruku umjesto tihog neuspjeha.
- **Više tajni skriveno u zapisniku:** maskiraju se i token i kod za uparivanje telefonskog daljinskog upravljača te ključ za IsThereAnyDeal.
- **Izdanje samo uz zelene testove:** izdanje se gradi tek nakon što prođu svi Python i Flutter testovi.
- **Dokumentacija:** uvod, natpis i naslovi README-a ispravljeni na svih 17 jezika; wiki *Podaci i privatnost* objašnjava sigurno spremanje.
- **Testovi:** 35 novih testova (sigurno spremanje, usklađenost postavki s Flutter programom na zajedničkim testnim podacima, tekstovi sučelja, AppId-ovi Setupa), 535 ukupno.

## [1.0.1] – 2026-12-19

### Promijenjeno – Design Alpha: popis kopiranih datoteka umjesto vrtuljka
- **Design Alpha Setup – popis datoteka uživo:** na stranici instaliranja Design Alpha Setup sada pokazuje svaku datoteku koju je upravo kopirao, na popisu koji se pomiče, s brojačem (*kopirano datoteka: 123*). Kružeći komet je nestao. Obični Setup je nepromijenjen.
- **Testovi:** testovi Setupa ažurirani, 500 ukupno.

## [1.0.0] – 2026-12-19

### Ispravljeno – Rani pristup nije se prepoznavao, pogrešno čekanje
- **Rani pristup sada se prepoznaje:** 0.9.8 je za Idle Medieval Tavern još pisao „nema besplatnog SubID-a”. Razlog: svaka stranica Steam trgovine nosi stilsko pravilo koje spominje okvir za kupnju, čak i kad ga stranica uopće nema, a provjera ga je uzela za pravi. Sada se broji samo pravi okvir za kupnju, pa popis kaže *rani pristup bez mogućnosti kupnje – novim igračima se više ne prodaje*. Kad `/api/appdetails` ne zna ništa o aplikaciji (povučene igre), čita se i sama stranica trgovine umjesto „nema stranice trgovine za tvoj račun”.
- **Zatvorena testiranja:** Gridiron, NightSpawn i slične stranice nude samo *Request access* – popis sada kaže *zatvoreno testiranje – samo putem „Request access” na stranici trgovine*.
- **O ograničenju odlučuje Steam, ne naš brojač:** vlastiti brojač (oko 30 u 90 minuta) Steamovo ograničenje samo nagađa; ručna dodavanja i druga aplikacija mogu ga pogurati naprijed (pokazivao je 32/30 dok je ručno dodavanje još radilo). Kad kaže „puno”, sljedeći se paket svejedno pokušava: ako ga Steam prihvati, od tada odlučuje Steam dok sam ne javi ograničenje; tek tada počinje čekanje.
- **Testovi:** 8 novih testova (`test_store_page_reason_real.py`), 500 ukupno.

## [0.9.9] – 2026-12-19

### Promijenjeno – Pametniji Setup, novi izgled po želji
- **Pokrenut program najprije se zatvara:** prije instaliranja Windows Setup provjerava radi li program iz svoje instalacijske mape i pita treba li ga zatvoriti. Najprije ga zatvara nježno (kao klikom na X, pa idlanje uredno staje), a čvrsto ako nakon 6 sekundi još radi. Prenosivi primjerci drugdje rade dalje.
- **Prečac na radnoj površini pri ažuriranju:** ažuriranje sada pokazuje kućicu *Zadrži prečac na radnoj površini*, označenu kad je prečac ondje. Makni kvačicu i prečac se uklanja. Zajednički Setup isto radi za oba programa.
- **Design Alpha:** dodatni Setup `…-Setup-Design-Alpha.exe` u novom tamnom izgledu (pozadinska slika, stranica dobrodošlice, postupno pojavljivanje, animacija tijekom instaliranja). Instalira potpuno isti program.
- **Testovi:** 5 novih testova Setupa (`test_combo_installer.py`), 492 ukupno; probni rad na Windowsima sada provjerava i zatvaranje i prečac.

## [0.9.8] – 2026-12-19

### Promijenjeno – Jasan razlog za svaki naslov bez besplatne licencije
- **Jasni razlozi umjesto „nema besplatnog SubID-a”:** kad stranica trgovine ne nudi ništa za dodati, popis sada kaže zašto: *košta (17,49€, -75%)* za igre koje su samo snižene ili na besplatnom vikendu, *rani pristup bez mogućnosti kupnje – novim igračima se više ne prodaje*, *povučeno iz prodaje*, *još nije izašlo (uskoro)*, *besplatno za igranje samo putem Steam klijenta* ili *nema mogućnosti kupnje na stranici trgovine – povučeno ili se ne prodaje u tvojoj regiji*. Plaćeni naslovi idu u skupinu *košta* i nakon tjedan dana ponovno se provjeravaju. Prije preskočeni unosi zadržavaju stari tekst dok ponovno ne pokušaš preskočene.
- **Testovi:** 10 novih testova (`test_no_free_sub_reason.py`), 487 ukupno.

## [0.9.7] – 2026-12-19

### Ispravljeno – Brojači tijekom pretrage, prozori na pravom monitoru
- **Brojači dok pretraga traje:** *Učitano / ukupno* pokazuje Steamov zbroj sa znakom *~* dok se ne učita svaka stranica (Steam ga samo procjenjuje), a *otvoreno* broji samo već učitane naslove – isti broj kao kartica *Otvoreno*, npr. *10.530 otvoreno · ~13.104 još nije učitano*. Prije su se kao otvoreni brojili i još neučitani naslovi (23.634 umjesto 10.530). Redak napretka glasi *Učitano: 11.600 / ~24.704*.
- **Prozori se otvaraju na pravom monitoru:** dodatni prozori (dijalog za ponovno učitavanje, povijest, čišćenje licencija …) i poruke otvaraju se u sredini prozora programa, na istom monitoru. Prije ih je Windows stavljao gore lijevo na glavni monitor – kad je program bio preko cijelog zaslona na drugom monitoru, to je izgledalo kao rušenje.
- **Testovi:** 8 novih testova (`test_dialog_place_and_counts.py`), 477 ukupno.

## [0.9.6] – 2026-12-19

### Promijenjeno – Ponovni pokušaj zaštićenih postignuća
- **Gumb za ponovni pokušaj premješten:** više ne stoji između kartica postignuća kao dodatna kartica. Pojavljuje se samo na kartici *provjereno – zaštićeno*, odvojen i bez broja: *🔁 Pokušaj ponovno ▾* otvara izbornik sa svim zaštićenim naslovima. Pojedini se naslov vraća na *Otvoreno* desnim klikom › *🔁 Pokušaj ponovno ovaj zaštićeni naslov*.
- **Testovi:** 4 novih testova (`test_retry_protected_menu.py`), 469 ukupno.

## [0.9.5] – 2026-12-19

### Promijenjeno – Međuspremnik besplatnih paketa je čitljiv
- **Čitljive datoteke međuspremnika:** `free_cache.json` (pretraga besplatnih paketa) i `appdetails_cache.json` (cijene, osnovne igre) sada se spremaju kao uredan popis: uvučeno, jedan unos po retku, umjesto jednog beskrajnog retka. Možeš ih otvoriti u bilo kojem uređivaču teksta i pomicati prema dolje. Postojeće datoteke postaju čitljive pri sljedećem spremanju (bilo koja pretraga ili *🔄 Učitaj ponovno*). Program čita oba rasporeda.
- **Testovi:** 3 novih testova (`test_readable_json.py`), 465 ukupno.

## [0.9.4] – 2026-12-19

### Dodano – Ponovni pokušaj zaštićenih postignuća, pravo ponovno učitavanje besplatnih paketa, označavanje retka
- **Ponovni pokušaj zaštićenih:** kartice postignuća imaju novi gumb za zaštićena, kao što ga Besplatni paketi imaju za preskočene. Svaki naslov iz *provjereno – zaštićeno* vraća na *Otvoreno*, a sljedeći prolaz ponovno ga uspoređuje sa Steamovim trenutačnim popisom. Postignuća koja Steam označava zaštićenima (samo na poslužitelju) i dalje ne može otključati nijedan alat – ponovni pokušaj pomaže kad je igra ažurirana ili je prije nešto zapelo.
- **🔄 Učitaj ponovno stvarno počinje od nule:** kratak dijalog pita što obrisati: međuspremnik pretrage (popis, zbroj, brojevi postignuća), međuspremnik podataka o aplikacijama (cijene, osnovne igre), automatska preskakanja (košta, nedostaje osnovna igra, nema besplatnog paketa …) i, ako želiš, vlastita ručna preskakanja. Izbor se pamti. Već dodani naslovi uvijek ostaju. Brojači počinju od 0 i opet rastu dok se pretražuje cijela trgovina. *⚡ Učitaj SVE* naprotiv sve zadržava i samo nastavlja gdje je zadnja pretraga stala.
- **Oznaka retka nestaje:** klik bilo gdje izvan popisa (iznad njega, na gumb, na drugi popis) ili na prazan dio popisa sada uklanja označeni redak. Odabir iz izbornika desnog klika zadržava ga.
- **Pogreške ažuriranja opet se prikazuju:** ako preuzimanje ažuriranja nije uspjelo, prozor sada pokazuje poruku o pogrešci programa Steam Idle Automation umjesto da se tiho sruši.
- **Testovi:** 12 novih testova (`test_retry_protected_reload.py`), 462 ukupno.

## [0.9.3] – 2026-12-19

### Ispravljeno – Besplatni paketi: besplatne osnovne igre, plaćene igre, gumb za ponovni pokušaj
- **Najprije besplatna osnovna igra:** kad DLC treba osnovnu igru koja je i sama besplatna (besplatna za igranje ili poklonjena uz -100 %), program najprije dodaje nju, a zatim DLC, umjesto da DLC zauvijek preskoči. Neke besplatne igre (npr. *Simutrans*) mogu se dodati samo u Steam klijentu – tada to piše uz DLC, a stavka za dodavanje osnovne igre u Steamu u izborniku desnog klika otvara Steamov prozor za instaliranje (samo ga zatvori, igra ostaje u biblioteci).
- **Preskočeni se vraćaju sami:** DLC-ovi koji čekaju osnovnu igru vraćaju se na *Otvoreno* čim je osnovna igra u tvojoj biblioteci.
- **Plaćene se igre više ne pokušavaju:** Steamova „besplatna” pretraga navodi i igre na besplatnom vikendu ili probi (npr. *Battlefield 6* za 17,49 €). Sada se preskaču kao *košta* prije nego što program uopće potraži licenciju.
- **Gumb za ponovni pokušaj popravljen:** gumb za preskočene otvara izbornik: svi preskočeni paketi (osim onih koje već imaš i ručno preskočenih) ili jedna vrsta preskakanja, svaka sa svojim brojem. Prije je vraćao samo „odbijene” pakete, pa se činilo da ne radi ništa. Preskočeno jer košta ponovno se provjerava nakon tjedan dana.
- **Testovi:** 13 novih testova (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Ispravljeno – DLC i modovi bez svoje osnovne igre
- **Osnovna igra ispravno prepoznata:** sada se provjeravaju i modovi zajednice (npr. *Turok 2: Rok Match*) – Steamovi podaci iz trgovine za njih ne navode osnovnu igru, pa je program čita sa stranice trgovine. Kad je Steamova usluga s podacima o aplikacijama zauzeta (oko 200 upita u 5 minuta), pita se stranica trgovine, pa se nijedan DLC više ne provuče.
- **Goli HTTP 500 više nije „moguće čekanje”:** Steam DLC bez osnovne igre odbija praznim HTTP 500. Program sada odmah provjerava trgovinu; ako osnovna igra nedostaje, paket se trajno preskače (*treba osnovna igra … – Steam je odbio preuzimanje*) i ne ulazi u procjenu čekanja. Ako Steam pošalje vlastitu rečenicu, prikazuje se od riječi do riječi.
- **Preskočeno ostaje preskočeno:** paketi spremljeni kao preskočeni nakon ponovnog pokušaja svih odbijenih više se ne pojavljuju na vrhu kartice *Otvoreno* sa starom oznakom pogreške. Ručno preuzimanje jednog paketa koristi iste provjere.
- **Testovi:** 13 novih testova (`test_dlc_base_game.py`), 437 ukupno.

## [0.9.1] – 2026-12-19

### Dodano – Pokreni s računalom i nastavi nakon ponovnog pokretanja
- **Automatsko pokretanje:** opcija za pokretanje s računalom u *Postavkama* dodaje unos pri prijavi za ovo izdanje (ključ *Run* u registru Windowsa, mapa autostart na Linuxu, LaunchAgent na macOS-u; bez administratorskih prava). Opcije: *zatim nastavi idlati* (uključeno) čeka dok Steam ne radi i još malo pričeka (60 s, podesivo) pa ponovno pokreće Vrijeme igranja i/ili Postignuća ako su radili prije ponovnog pokretanja; *minimizirano* (uključeno). Gumb za zaustavljanje briše bilješku (`resume.json`, zajedničku obama izdanjima); zatvaranje prozora ne, pa nestanak struje ili ponovno pokretanje zbog ažuriranja Windowsa više ne završava dugo idlanje.
- **Testovi:** 13 novih testova (`test_autostart.py`), 424 ukupno.

## [0.9.0] – 2026-12-19

### Dokumentacija – Potpun wiki
- **12 wiki stranica na 17 jezika:** instalacija, prvi koraci, vrijeme igranja, postignuća, besplatni paketi, dodatni alati, telefonski daljinski upravljač, pregled postavki (svaka postavka sa zadanom vrijednošću), podaci i privatnost, česta pitanja i rješavanje problema, vodič za razvojne programere.
- **Uvijek aktualno:** svaka promjena funkcije ili postavke ažurira wiki u istom pull requestu; novi test (`tests/test_wiki.py`) provjerava postoji li svaka stranica na svim jezicima i rade li wiki poveznice.
- **U samom programu ništa se ne mijenja.**

## [0.8.9] – 2026-12-19

### Ispravljeno – Besplatni paketi nastavljaju nakon prekida interneta
- **Nema više lažnih pogrešaka:** kad internet padne, paketi se više ne označavaju neuspjelima („mrežna pogreška stranice trgovine”). Program primijeti da Steam uopće nije dostupan, pokaže „📡 Nema interneta 0:12:34” i čeka.
- **Nastavlja sam:** provjerava svakih 10–60 sekundi i nastavlja s istim paketom čim se veza vrati; zapisnik kaže kad je nestala i kad se vratila. Prekid se više ne broji kao Steamovo odbijanje, pa ne može ni glumiti čekanje ni automatski preskočiti dobre pakete.
- **Pretraga trgovine:** prekid više ne troši zalihu ponovnih pokušaja – pretraga pauzira i nastavlja gdje je stala.
- **Testovi:** 10 novih testova (`test_offline_resume.py`), 406 ukupno.

## [0.8.8] – 2026-12-19

### Dokumentacija – Wiki zasad povučen
- **Došao je prerano:** wiki iz v0.8.7 zasad je opet vani, da v0.8.9 može izaći prvi. Vraća se potpun u v0.9.0.
- **U samom programu ništa se ne mijenja.**

## [0.8.7] – 2026-12-19

### Dokumentacija – Potpun wiki
- **12 wiki stranica na 17 jezika:** instalacija, prvi koraci, vrijeme igranja, postignuća, besplatni paketi, dodatni alati, telefonski daljinski upravljač, pregled postavki (svaka postavka sa zadanom vrijednošću), podaci i privatnost, česta pitanja i rješavanje problema, vodič za razvojne programere.
- **Uvijek aktualno:** svaka promjena funkcije ili postavke ažurira wiki u istom pull requestu; novi test (`tests/test_wiki.py`) provjerava postoji li svaka stranica na svim jezicima i rade li wiki poveznice.
- **U samom programu ništa se ne mijenja.**

## [0.8.6] – 2026-12-19

### Dokumentacija – Standardi zajednice i wiki
- **Datoteke zajednice:** novi kodeks ponašanja, vodič za doprinose, sigurnosna pravila (kako privatno prijaviti ranjivost), izjava o pristupačnosti i stranica za podršku – sve na 17 jezika.
- **GitHub predlošci:** obrasci za prijave grešaka i želje, poveznica za privatne sigurnosne prijave i kontrolni popis za pull request.
- **Wiki:** početna stranica, instalacija i česta pitanja na 17 jezika; stranice žive u `docs/wiki/` i pri svakom pushu automatski se kopiraju u GitHub wiki.
- **U samom programu ništa se ne mijenja.**

## [0.8.5] – 2026-12-19

### Dodano – Nadzorna ploča sa statistikom
- **Nova stranica Statistika:** naslovi, igrano naspram nikad pokrenutog, ukupno vrijeme igranja, prosjek i medijan po igranoj igri, grafikon raspodjele vremena i tvoje najigranije igre. Postignuća: otključano od ukupnog, savršene igre, započete igre i prosječna dovršenost.
- **Vrijednost računa kao na SteamDB-u:** vrijednost tvoje biblioteke po redovnoj, trenutačnoj i najnižoj cijeni ikad (ključ za IsThereAnyDeal), vrijednost igara koje nikad nisu igrane, ukupna cijena po satu, koliko se igara već zaokružuje na 0,00 €/h i dva popisa: najskuplji sati i igre gotovo na 0,00 €/h. *Učitaj cijene* dohvaća cijene iz trgovine bez API ključa; vlastite cijene uvijek imaju prednost.
- **Testovi:** 6 novih testova (`test_stats_dashboard.py`), 396 ukupno.

## [0.8.4] – 2026-12-19

### Sigurnost – Sigurnija ažuriranja i telefonski daljinski upravljač
- **Provjerena ažuriranja:** ugrađeno ažuriranje preuzima samo s GitHuba preko HTTPS-a, provjerava kontrolni zbroj SHA-256 koji GitHub objavljuje za svaku datoteku izdanja i odbija datoteku koja se ne slaže – prije nego što se Setup pokrene s administratorskim pravima. Preuzimanja sada idu u novu privatnu privremenu mapu, a naziv datoteke više ne može pokazivati izvan nje.
- **Telefonski daljinski upravljač:** odgovori s pogreškom više ne sadrže unutarnji tekst pogreške (mogao je otkriti nazive mapa na računalu), a popis pokušaja s pogrešnim kodom ograničen je, pa mnoge adrese koje nagađaju ne mogu napuniti memoriju.
- **Pregled koda provjeren:** pregledano je svih 118 nalaza GitHubova skeniranja koda (CodeQL). To su lažne uzbune: „nekontrolirane” putanje dolaze iz tvojih vlastitih postavki, varijabli okoline, testova i skripti za izgradnju, a programi se uvijek pokreću bez ljuske. Jedini koji je vrijedilo učvrstiti je popravljen: mjestu Linux AppImagea vjeruje se samo ako stvarno pokazuje na `.AppImage` datoteku.
- **Testovi:** 6 novih testova za preuzimanje ažuriranja (pogrešan kontrolni zbroj, tuđa računala, preusmjeravanja, nesigurni nazivi datoteka).

## [0.8.3] – 2026-12-19

### Dodano – Cilj idlanja „cijena po satu”
- **Novi cilj po igri:** umjesto jednog zadanog vremena igranja svaka igra može raditi dok njezina cijena po satu ne dosegne cilj (Postavke › cilj). Zadani cilj 0,00 €: igra radi dok se cijena ÷ sati ne zaokruži na 0,00 € (ispod 0,005 €), npr. 0,49 € → 98 h, 1,79 € → 358 h. Gornja granica po želji sprečava da skupe igre trebaju tisuće sati. Besplatne igre i igre bez cijene se izostavljaju.
- **Četiri izvora cijena:** redovna Steam cijena (zadano), trenutačna cijena s popustom, najniža Steam cijena ikad (IsThereAnyDeal, treba tvoj vlastiti besplatni ključ; bez njega se koristi redovna cijena) ili samo vlastite cijene. Cijene iz trgovine dolaze bez API ključa i dan se čuvaju u `prices_cache.json`.
- **Vlastite cijene:** desni klik na igru i upis vlastite cijene ili uvoz CSV datoteke (`AppID;price` ili `name;price`). Vlastita cijena uvijek ima prednost i sprema se u `own_prices.json`, zajedničko obama programima. Pregled pokazuje vlastiti cilj svake igre (npr. 12,3 / 98).
- **Testovi:** 8 novih testova (`test_price_target.py`), 384 ukupno.

## [0.8.2] – 2026-12-19

### Sigurnost – Certifikati iz provjerenih knjižnica
- **Nema više vlastite kriptografije:** ključ i certifikat telefonskog daljinskog upravljača sada izrađuje paket `cryptography` (OpenSSL) umjesto naše vlastite matematike krivulja.
- **Za tebe se ništa ne mijenja:** iste datoteke, upareni telefoni rade dalje, otisak se mijenja samo kad je ionako vrijeme za novi certifikat.
- **Pokretanje iz izvornog koda:** `start.bat` / `start.sh` sami instaliraju `cryptography` ako nedostaje; bez njega daljinski upravljač radi nešifrirano i to kaže u zapisniku.
- **Testovi:** testovi certifikata napisani iznova (provjereno OpenSSL-om), 376 ukupno.

## [0.8.1] – 2026-12-19

### Promijenjeno – Pametnije procjene vremena (kraj)
- **Besplatni paketi u fazama:** procjena sada dijeli otvoreni popis na očekivana preuzimanja i brza preskakanja (naučeno iz tvojih prolaza) i polazi od Steamova stvarnog ograničenja od oko 30 licencija u 90 minuta (≈ 20 na sat) umjesto od vlastitog brojača programa. Zatim prelazi na tvoju izmjerenu brzinu; noviji dani broje se više od starih.
- **Dnevni ritam:** program uči u kojim satima stvarno radi. Kraj je sada pravi kalendarski datum umjesto „ako računalo nikad ne spava”.
- **Objašnjeno pri prelasku mišem:** pokaži na karticu s krajem i vidiš svaku fazu: otvorene pakete, očekivana preuzimanja i preskakanja, izmjerenu brzinu, čisto vrijeme rada, svoj ritam i realan raspon (od – do).
- **Vrijeme igranja i Postignuća:** dok Besplatni paketi rade, kartica pokazuje i koliko traje zajedno s igrama koje još dolaze. Postignuća iz gotovih igara uče vrijeme pokretanja i sekunde po postignuću (sićušan linearni model – jedan umjetni neuron).
- **Zajednička datoteka učenja:** oba programa sada čitaju i pišu isti `eta_stats.json` (verzija 2) i čuvaju podatke onog drugog.
- **Testovi:** 5 novih testova, 376 ukupno.

## [0.8.0] – 2026-12-19

### Dodano – Pospremanje biblioteke po želji, pametnije čišćenje besplatnih licencija
- **Pospremi zbirke (po želji):** novi gumb u postavkama slaže dodatne Steam zbirke prema pravilima koja označiš: glavni žanr u trgovini, vrijeme igranja (nikad / ispod 1 h / 1–10 h / više od 10 h), instalirano na ovom računalu, besplatne licencije / aplikacije i 100 % postignuća. Zadano se ne događa ništa. Tvoje vlastite zbirke i redoslijed nikad se ne diraju: program piše i uklanja samo zbirke koje je sam napravio (označene prefiksom u nazivu). Steam mora biti zatvoren, svako pisanje najprije radi kopiju, a *Vrati sigurnosnu kopiju* je vraća.
- **Čišćenje besplatnih licencija zna što je paket:** novi stupci *Vrsta* (igra, demoverzija, DLC, softver, drugo) i *Postignuća*, pročitani iz Steam trgovine i čuvani 30 dana, uz filtar po vrsti, npr. samo *Demoverzija*.
- **Igre s postignućima su zaštićene:** *zaštiti igre s postignućima* zadano je uključeno. Takve su licencije posivljene, ne mogu se odabrati i izostavljaju se iz uklanjanja, pa besplatne igre s postignućima ostaju, a demoverzije mogu otići.
- **Testovi:** 12 novih testova (`test_collections_tidy.py, test_license_cleanup.py`), 371 ukupno.

## [0.7.9] – 2026-12-19

### Ispravljeno – Previsoki sati igara koje rade
- **Sati igara koje rade:** dok je igra idlala, pregled je cijelo vrijeme rada zbrajao sa Steamovim brojem. No biblioteka se osvježava svakih nekoliko minuta, a Steamov broj već sadrži dio prolaza – pa se prolaz brojio dvaput. Igra je npr. pokazivala 30,8 / 26 h, a zapravo je imala 25,9 h, i izgledalo je kao da zaustavljanje na cilju ne radi. Samo je zaustavljanje uvijek bilo točno (svaka igra radi samo do cilja + 6 min). Sada popis pokazuje *sati na početku + odrađeno vrijeme* (Steamov broj pobjeđuje samo kad je viši).
- **Testovi:** 3 novih testova (`test_live_hours.py`), 348 ukupno.

## [0.7.8] – 2026-12-19

### Dodano – Upravitelj spremljenih igara
- **Spremljene igre:** novi gumb u postavkama navodi svaku igru sa spremanjima iz Steam Clouda na ovom računalu (datoteke, veličina, zadnja promjena). Odabrane ili sve igre kopiraj kao ZIP datoteke u mapu po izboru, zadrži najnovijih N po igri i vrati bilo koju kopiju. Za selidbu na drugo računalo prenesi mapu s kopijama, odaberi je ondje i vrati. Oba programa koriste isti ZIP format.
- **Sigurno vraćanje:** prije svakog vraćanja najprije se kopiraju trenutačne datoteke (te se sigurnosne kopije nikad ne brišu), datoteke kojih nema u kopiji ostaju na miru, nesigurne putanje u ZIP-u se odbijaju, a program upozorava kad Steam još radi.
- **Ispravljeno:** gumb za otvaranje kraj mape s podacima od v0.7.6 pokazivao je tekst gumba za prostor na disku.
- **Testovi:** 12 novih testova (`test_savegames.py`), 345 ukupno.

## [0.7.7] – 2026-12-19

### Sigurnost – Šifriran telefonski daljinski upravljač
- **HTTPS s vlastitim certifikatom računala:** telefonski daljinski upravljač sada radi šifrirano (TLS). Program pri prvom pokretanju izrađuje vlastiti certifikat; dijele ga oba programa (`remote_tls_cert.pem` uz `config.json`).
- **Vezanje uz certifikat:** QR kod nosi otisak certifikata. Telefonska aplikacija prihvaća samo taj certifikat, pa nitko na istom Wi-Fiju ne može prisluškivati ni glumiti tvoje računalo. *Postavke → Telefonski daljinski upravljač* pokazuje otisak.
- **Novi certifikat – ti biraš:** *nikad*, *pri svakom pokretanju programa* (zadano) ili svakih X dana/tjedana. Upareni telefoni sami preuzimaju novi, zaštićeno tajnom iz QR koda – bez novog skeniranja.
- **Preglednik:** web-upravljač pokazuje jednokratno upozorenje po certifikatu (izrađen kod kuće, ne od ovlaštenog tijela); to je očekivano. Šifriranje se može isključiti.
- **Testovi:** 11 novih testova, 344 ukupno.

## [0.7.6] – 2026-12-19

### Dodano – Prostor na disku i instalacije
- **Prostor na disku i instalacije:** novi gumb u postavkama otvara prozor sa svakom mapom Steam biblioteke (slobodan prostor i traka popunjenosti), svakom instaliranom igrom po veličini s datumom zadnjeg igranja te gumbima *otvori mapu* i *Deinstaliraj u Steamu …* (deinstalira Steam).
- **Ostaci:** međuspremnik shadera i datoteke Radionice igara koje više nisu instalirane, uz napuštena preuzimanja i privremene mape, s veličinama. Odabrani ostaci idu samo u koš za smeće (koš Windowsa, smeće na macOS-u i Linuxu) – nikad se ne brišu zauvijek, a mapa igre nikad se ne dira.
- **Testovi:** 7 novih testova (`test_storage.py`), 333 ukupno.

## [0.7.5] – 2026-12-19

### Dodano – Popis želja i alarm za popuste
- **Popis želja:** novi gumb *Popis želja …* na kartici Besplatni paketi pokazuje tvoj Steam popis želja s današnjim cijenama, popustima i krajem svake rasprodaje – najveći popust prvi. Dvostruki klik otvara stranicu trgovine.
- **Alarm za popuste:** postavi najmanji popust (zadano 50 %) i/ili granicu cijene i koliko se često provjerava (sati, 0 = isključeno). Novi popusti upisuju se u zapisnik jednom po cijeni; kad rasprodaja završi, igra se zaboravlja, pa se sljedeća opet javlja (`wishlist_alerts.json`). Radi bez prijave za Besplatne pakete – popis želja mora biti javan ili upisan Web API ključ.
- **Testovi:** 8 novih testova (`test_wishlist.py`), 326 ukupno.

## [0.7.4] – 2026-12-19

### Dodano – Iskoristi mnogo Steam ključeva odjednom
- **Iskoristi ključeve:** novi gumb *Iskoristi ključeve …* na kartici Besplatni paketi otvara prozor. Zalijepi bilo koji tekst (poruku, stranicu paketa, popis) – program u njemu pronalazi svaki Steam ključ i iskorištava ih na tvojem računu jedan za drugim, s razmakom od nekoliko sekundi, prijavom za Besplatne pakete.
- Svaki ključ pokazuje rezultat (iskorišten, već u vlasništvu, nevažeći, već upotrijebljen, nedostaje osnovna igra, zaključano po regiji …). Kad se dosegne Steamovo satno ograničenje, program staje, a ostali ostaju na *čeka*. Datoteka povijesti `keys_redeemed.json` ključeve čuva samo skraćene (`ABCDE-*****-*****`).
- **Testovi:** 8 novih testova (`test_key_redeem.py`), 318 ukupno.

## [0.7.3] – 2026-12-19

### Dodano – Steamov vlastiti steamclient64.dll
- **Steamova vlastita biblioteka:** osim preko `steam_api64.dll` neke igre, program sada sa Steamom može razgovarati preko `steamclient64.dll` samog Steam klijenta (kao što to radi Steam Achievement Manager). Uvijek odgovara tvojoj verziji Steama i ne treba nijednu instaliranu igru.
- *Automatski* (zadano) i dalje koristi `steam_api64.dll` neke igre i prelazi na Steamovu vlastitu biblioteku samo kad nijedan nije pronađen. Druga opcija u postavkama uvijek koristi Steamovu vlastitu.
- **Testovi:** 8 novih testova (`test_steamclient.py`), 310 ukupno.

## [0.7.2] – 2026-12-19

### Dodano – Pauza dok igraš
- **Pauza dok igraš:** program svakih 10 sekundi gleda koje Steam aplikacije rade (registar Windowsa, registry.vdf na Linuxu). Kad radi igra koju nije pokrenuo ovaj program, Vrijeme igranja, Postignuća i Skupljanje kartica pauziraju – njihove igre staju, a prekinute se s već odrađenim vremenom vraćaju na početak reda.
- Kad je tvoja igra zatvorena oko 20 sekundi, sve samo ide dalje. Alati koji uvijek rade (Wallpaper Engine, SteamVR, redistributables, Linux runtime) ne broje se; dodatne AppID-ove upiši pod *Ne broji se kao igranje*. Zadano uključeno, može se isključiti u postavkama.
- **Testovi:** 8 novih testova (`test_play_detect.py`), 302 ukupno.

## [0.7.1] – 2026-12-19

### Dodano – Skupljanje kolekcionarskih kartica
- **Skupljanje kolekcionarskih kartica:** novi gumb za kartice u prikazu Vrijeme igranja čita tvoju stranicu znački na steamcommunity.com (prijavom s kartice Besplatni paketi) i navodi svaku igru koja još ispušta kartice, one s najmanje preostalih prve.
- *Pokreni skupljanje* idla do N tih igara istodobno (zadano 4), svakih nekoliko minuta (zadano 20) ponovno gleda stranicu znački, zaustavlja igre koje su ispustile sve i pokreće sljedeće dok više ničega nema. Izuzete igre se izostavljaju; skupljanje s ostalim načinima dijeli Steamovo ograničenje od 32 igre.
- **Testovi:** 10 novih testova (`test_card_farming.py`), 294 ukupno.

## [0.7.0] – 2026-12-19

### Dodano – Čišćenje besplatnih licencija
- **Čišćenje besplatnih licencija:** novi gumb *Počisti besplatne licence* na kartici Besplatni paketi navodi besplatne licencije na tvojem Steam računu koje Steam dopušta ukloniti – isti popis kao Steam › račun › licencije – uz pretragu i filtar *samo one koje je preuzela ova aplikacija*.
- Odaberi retke, potvrdi i uklanjaju se jedna po jedna s kratkom stankom. Ništa se ne uklanja samo od sebe. Uklonjene pakete Besplatni paketi i čuvar više ne preuzimaju; vratiti neki možeš samo dok je još besplatan.
- **Testovi:** 6 novih testova (`test_license_cleanup.py`), 289 ukupno.

## [0.6.9] – 2026-12-19

### Dodano – Čuvar vremenski ograničenih poklona
- **Čuvar:** novi redak na kartici Besplatni paketi svakih nekoliko sati (biraš koliko, 0 = isključeno) pita Steam trgovinu koje su plaćene igre upravo snižene 100 % – besplatne zauvijek – i nove sam preuzima dok je program otvoren. Igre besplatne za igranje se izostavljaju.
- Poštuje tvoje ograničenje aktivacija, preskače ono što već imaš, što je preuzeto ili preskočeno, a pronađeno samo javlja kad je automatsko preuzimanje isključeno ili nema prijave. *Provjeri sada* pokreće ga odmah; redak pokazuje sljedeću i zadnju provjeru. Zadano isključeno; oba programa dijele datoteku free_watch.json.
- **Testovi:** 7 novih testova (`test_free_watch.py`), 283 ukupno.

## [0.6.8] – 2026-12-19

### Dodano – Prirodno otključavanje postignuća
- **Otključavaj prirodno:** novi prekidač u postavkama najprije otključava najčešća postignuća – poredana po tome koliko ih igrača na svijetu ima – pa se tvoj profil puni kao kod stvarnog igrača, a ne unutarnjim redoslijedom igre.
- **Nasumične stanke:** uz stanku sada postoji i polje za gornju granicu. Kad je veće od stanke, svaka stanka između dvaju postignuća ima nasumičnu duljinu između njih (npr. 5–30 minuta). Pretpregled i potvrda to kažu. Oboje je zadano isključeno; staro ponašanje ostaje isto.
- **Testovi:** 4 novih testova (`test_natural_unlock.py`), 276 ukupno.

## [0.6.7] – 2026-12-19

### Dodano – Prikaz postignuća za svaku igru (otključaj ili zaključaj pojedina)
- **Desni klik na igru i prikaz postignuća:** prozor navodi svako postignuće te igre sa stanjem, opisom, datumom otključavanja i time koliko ga igrača na svijetu ima. Uz pretragu i filtar za sva, otključana i zaključana. Tekstovi dolaze na jeziku tvojeg Steam klijenta.
- **Otključaj ili ponovno zaključaj točno ono što odabereš** – uz potvrdu, odmah spremljeno na Steamu. Ponovno zaključavanje (kao u Steam Achievement Manageru) uklanja i datum otključavanja. Zaštićena 🔒 postignuća (smije ih mijenjati samo poslužitelj igre) se izostavljaju. Automatski prolazi i dalje sami nikad ne diraju pojedinačna postignuća.
- **Kako radi:** radni proces ima dva nova načina, `--list-achievements` i `--unlock` / `--lock` s nazivima postignuća; Steam nekoliko sekundi pokazuje da igra radi dok se čita ili sprema.
- **Testovi:** 8 novih testova (`test_achievement_view.py`), 272 ukupno.

## [0.6.6] – 2026-12-19

### Dodano – Besplatni paketi: samo pokloni, demoverzije stvarno isključene
- **Samo pokloni (−100 %):** novi filtar izostavlja igre koje su uvijek besplatne (besplatne za igranje) i zadržava samo vremenski ograničene poklone – one koji nakon preuzimanja ostaju zauvijek. Program pita Steam trgovinu neposredno prije preuzimanja (odgovori se tjedan dana čuvaju u `appdetails_cache.json`).
- **Demoverzije stvarno isključene:** kad su *Demoverzije* isključene, one koje se provuku kroz Steamovu pretragu sada se prepoznaju po podacima iz trgovine i također izostavljaju. Oba filtra samo skrivaju pakete i nikad ih ne spremaju kao preskočene, pa se isključivanjem sve vraća.
- **Testovi:** 5 novih testova (`test_cost_filter.py`), 264 ukupno.

## [0.6.4] – 2026-12-19

### Sigurnost – Kolačići Steam prijave u Upravitelju vjerodajnica sustava Windows
- **Nema više kolačića u običnom tekstu:** na Windowsima dva Steam kolačića za Besplatne pakete (`sessionid`, `steamLoginSecure`) sada žive u Upravitelju vjerodajnica sustava Windows (*Upravljačka ploča › Upravitelj vjerodajnica › Vjerodajnice sustava Windows*, unos `SteamIdleAutomation/FreePackagesCookies`), šifrirani tvojom Windows prijavom. `config.json` zadržava samo prazna polja, pa kopirana ili sinkronizirana mapa s podacima više ne nosi tvoju Steam prijavu.
- **Preseljeno automatski:** kolačići koje je starija verzija ostavila u `config.json` pri sljedećem se pokretanju sele onamo i uklanjaju iz datoteke. Oba programa dijele unos, pa je dovoljna jedna prijava. Isključivanje spremanja kolačića briše ga. macOS i Linux zasad zadržavaju staro ponašanje.
- **Testovi:** 7 novih testova (`test_credstore.py`), 259 ukupno.

## [0.6.3] – 2026-12-19

### Dodano – Zaštićena postignuća i zaštita povrata
- **Zaštićena postignuća se preskaču:** neka postignuća može dodijeliti samo vlastiti poslužitelj igre (Steam Achievement Manager zove ih *protected*). Program ih čita iz Steamova lokalnog međuspremnika (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), više ih ne pokušava otključati i igru smatra gotovom kad ostanu samo zaštićena. Popis ih pokazuje kao `🔒 n`.
- **Zaštita povrata:** Steam vraća novac za igru unutar 14 dana od kupnje uz manje od 2 odigrana sata. Igre koje program vidi prvi put sada se ostavljaju na miru dok ne prođe 14 dana ili se ne dosegnu 2 sata, pa idlanje nikad ne pojede tvoj rok za povrat. Program pamti kad je koju igru prvi put vidio (`first_seen.json`, zajedničko obama programima); pri prvom pokretanju svaka se igra smatra starom, pa se ništa ne zadržava. Besplatne licencije se ne broje, a ručno pokretanje igre i dalje radi. Postavka za zaštitu povrata je uključena, dani i sati su podesivi.
- **Testovi:** 8 novih testova (`test_refund_protected.py`), 252 ukupno.

## [0.6.2] – 2026-12-19

### Dodano – Besplatni paketi: provjere prije preuzimanja
- **Igre koje imaš, ravno s tvojeg Steam računa:** jedan upit Steamu (`/dynamicstore/userdata`) navodi svaku aplikaciju i paket u tvojem vlasništvu, uz popis želja i popis zanemarenih. Paketi koje već imaš više se i ne pokušavaju. Postavka je zadano uključena.
- **Prethodna provjera:** prije preuzimanja program pita Steam trgovinu je li paket DLC ili glazba iz igre kojoj nemaš osnovnu igru ili nema stranicu trgovine za tvoj račun (zaključano po regiji, uklonjeno). Takvi se odmah preskaču i spremaju s razlogom, pa ne troše nijednu od ~30 aktivacija u 90 minuta. Odgovori se čuvaju tjedan dana (`appdetails_cache.json`). Postavka je zadano uključena.
- **Novi filtri:** *Izostavi zanemarene igre* (uključeno) i *Samo popis želja* (isključeno). Samo skrivaju pakete i ne spremaju ih kao preskočene, pa se isključivanjem sve vraća.
- **Testovi:** 9 novih testova (`test_store_userdata.py`), 244 ukupno.

## [0.6.1] – 2026-12-19

### Dodano – Prenosive verzije za Linux i macOS
- **Linux AppImage:** svako izdanje sada ima `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` i `…-linux-arm64-Portable.AppImage` – jedna datoteka, `chmod +x`, dvostruki klik. Ništa se ne instalira; `.tar.gz` i `.deb` ostaju kao prije.
- **macOS prenosivi ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` sadrži isti ad hoc potpisani `SteamIdleAutomation.app` kao `.dmg`, uz kratku bilješku *First Launch*. Raspakiraj, drži ga gdje želiš, pokreni (prvi put: desni klik → *Otvori*).
- **Mapa s podacima uz AppImage:** AppImage radi iz privremene mape koja se mijenja pri svakom pokretanju. Program sada mapu u kojoj je `.AppImage` datoteka koristi kao vlastitu, pa radi opcija *Mapa s podacima* uz program i `libsteam_api.so` stavljen kraj njega.
- **Provjereno u svakom pull requestu:** nova provjera gradi i ukratko iskušava AppImage (x86_64 + ARM64) i macOS ZIP. 4 nova testa (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Ispravljeno – Besplatni paketi: Steamovo stvarno ograničenje i jasne poruke o pogreškama
- **Nema više petlje ponovnih prijava:** HTTP 403 sa Steama sada znači *ovaj je paket blokiran za tvoj račun* (regija ili povučen), a ne *odjavljeno*. Prije je jedan takav paket (npr. SubID 105502) tjerao program da prijavu obnovi tisućama puta. Kočnica za nuždu uz to zaustavlja lanac nakon 3 obnove sesije unutar 10 minuta.
- **Steamovo stvarno ograničenje:** oko 30 besplatnih licencija u 90 minuta, a ne 50 na sat. Program broji vlastite aktivacije (zajedničko obama programima) i sam pauzira prije nego što Steam odbije. Postavke: *Ograničenje Steama: najviše aktivacija* i razdoblje u minutama, 0 = isključeno, slobodno podesivo. Nove instalacije počinju s 30 / 90; postojeće zadržavaju 50 / 60 dok ih ne promijeniš.
- **Sva 84 Steamova koda rezultata:** svaki se odgovor najprije razvrstava po broju (u vlasništvu, ograničenje, nedostaje osnovna igra, nedostupno, privremeno, račun), a stupac s napomenom pokazuje Steamovu poruku na jeziku programa – od riječi do riječi kad Steam pošalje stranicu s pogreškom. Paketi koji trebaju osnovnu igru ili su zaključani po regiji odmah se preskaču umjesto da se pokušavaju ponovno.
- **Manji zapisnik:** iznad 10 MB datoteka zapisnika preimenuje se u `.1` (čuvaju se najviše 3 stare).
- **Ograničenja zapisnika po tvojem izboru (kartica Zapisnik):** dijeli ga pri bilo kojoj veličini ili nikad, čuvaj bilo koji broj starih dijelova (0 = sve, najstariji odlazi prvi). Savjet objašnjava da se bez dijeljenja ništa ne briše automatski i da prostor oslobađa samo pražnjenje datoteke. Ono sada uklanja i stare dijelove; razina zapisnika preselila se iz postavki na karticu Zapisnik.
- **Testovi:** 21 novih testova (`test_claim_limits.py`), 231 ukupno.

## [0.5.9] – 2026-12-18

### Dodano – polje za pretragu u svakom stupcu
- **Pretraga po stupcu:** svaka tablica sada ima red polja za pretragu odmah kod naslova stupaca – upiši u *Naziv*, *AppID*, *Vrijeme igranja*, *Status* … i ostaju samo odgovarajući redci. Više polja radi zajedno.
- **Mali jezik pretrage:** običan tekst (velika i mala slova i red riječi nisu važni), `!demo` skriva pogotke, `>20`, `<5`, `>=`, `<=`, `=` i `5..10` uspoređuju prvi broj u ćeliji (sati, %, postignuća), `a | b` pronalazi bilo što od toga. *Esc* prazni polje; aktivna su polja istaknuta.
- **Gdje:** tablica biblioteke (⏱ Vrijeme igranja / 🏆 Postignuća) i tablica 🎁 Besplatni paketi. Igre koje rade i dalje se ažuriraju dok je filtar postavljen; stupac *#* zadržava mjesto na punom popisu.
- **Testovi:** 10 novih testova (`test_column_filter.py`), 209 ukupno.

## [0.5.8] – 2026-12-18

### Dodano – Zajednički Setup za Windows
- **Jedan Setup za oba programa:** novi `SteamIdleAutomation-v…-Combo-Setup.exe` instalira Python/Tkinter i Flutter/Dart odjednom. Svaki program i dalje dobiva vlastiti naziv, mapu, stavku u izborniku Start, deinstalaciju i provjeru ažuriranja – zajednički Setup samo tiho pokreće dva obična Setupa jedan za drugim.
- **Ujedno i ažuriranje:** kad se pokrene ponovno, ažurira već instalirane programe u njihovoj postojećoj mapi i za iste korisnike. Stranica prije instaliranja pokazuje što će se dogoditi, npr. *ažuriranje 0.5.7 → 0.5.8* ili *nova instalacija*.
- **Biraj:** oba su označena; makni kvačicu s onoga koji ne želiš. Ikone na radnoj površini i pokretanje nakon instaliranja su po želji.
- **Svaki Setup ujedno ažurira:** Setupi za Python/Tkinter i Flutter/Dart sada primijete postojeću instalaciju i pitaju samo ono što treba – bez ponovnih stranica za licenciju, mapu, izbornik Start ili zadatke. Zadržavaju mapu, prečace i način instalacije, zatvaraju pokrenut program i prije ažuriranja na mjestu pokazuju *Ažuriranje 0.5.7 → 0.5.8*. Postavke i napredak ostaju.
- **Provjereno u svakom pull requestu:** test na Windowsima gradi zajednički Setup sa zamjenskim Setupima, pokreće ga dvaput (instalacija, ažuriranje) i provjerava jesu li nastala dva odvojena programa u dvije mape.

## [0.5.7] – 2026-12-18

### Dodano – Telefonski daljinski upravljač
- **Upravljaj telefonom:** *Postavke → Telefonski daljinski upravljač*. Uključi ga, skeniraj QR kod i preglednik telefona pokazuje pregled: napredak, preostalo vrijeme, igre koje rade i pokretanje/zaustavljanje za ⏱ Vrijeme igranja, 🏆 Postignuća i 🎁 Besplatni paketi.
- **Kao aplikacija na početnom zaslonu:** iPhone *Dijeli → Dodaj na početni zaslon*, Android *Instaliraj aplikaciju*. Taman Steam izgled, engleski i njemački.
- **Popisi i pojedine igre:** Vrijeme igranja, Postignuća i Besplatni paketi s pretragom i filtrima; pokreni ili zaustavi jednu igru dodirom; promijeni broj istodobnih igara; čitaj zapisnik.
- **Obavijesti:** prolaz pokrenut, gotov ili zaustavljen, igra dosegnula cilj, paketi dodani.
- **Sigurno:** zadano isključeno. Svaki upit treba kod za uparivanje od 8 znakova; 10 pogrešnih kodova zaključava tu adresu na minutu; *Novi kod* odspaja svaki telefon. Postignuća se pokreću tek nakon potvrde na telefonu. U pokretu: Tailscale.
- **Jedan upravljač za oba programa:** Python/Tkinter i Flutter/Dart poslužuju istu stranicu i isti API.
- **Spremno za izvornu aplikaciju:** dokumentiran API s verzijama (`docs/REMOTE_API.md`) s popisom mogućnosti, tokom događaja za push-obavijesti i QR formatom koji aplikacija može čitati.
- **Testovi:** 13 novih testova (`test_remote_server.py`), 191 ukupno.

## [0.5.6] – 2026-12-18

### Ispravljeno – Jedan popis po redoslijedu pokretanja i kartice stanja za postignuća
- **Nema skrivenih igara pri pokretanju:** uz ciljno vrijeme igranja samo Steamovi stvarni sati odlučuju što je gotovo. Igre iz ranijeg prolaza navedene u `done.json` prikazivale su se kao otvorene, ali su se pri pokretanju tiho preskakale (na primjer 30 igara na 25,x od 26 h).
- **Jedan popis, odrađuje se odozgo prema dolje:** kod ⏱ Vremena igranja igre koje rade, čekaju i otvorene dijele jedan popis u odabranom redoslijedu. Igra koja radi više ne skače u blok na vrhu; stoji gdje je njezini sati stavljaju i penje se uživo.
- **Kartice postignuća:** *Sve / Otvoreno / Gotovo / provjereno – zaštićeno / preskočeno* iznad tablice, kao kartice Besplatnih paketa. Zamjenjuju zaseban prozor *Prikaži popis*.
- **Besplatni paketi:** poveznica *preskočeno* otvara istoimenu karticu umjesto zasebnog prozora; gumb za ponovni pokušaj odbijenih stoji uz kartice.
- **Testovi:** 178 ukupno.

## [0.5.5] – 2026-12-18

### Dodano i ispravljeno – Redoslijed vremena igranja i pouzdano zaustavljanje na cilju
- **Redoslijed za ⏱ Vrijeme igranja:** novo polje za redoslijed iznad tablice: *Najmanje preostalog vremena prvo* (zadano – igre najbliže cilju kreću prve), *Najviše preostalog vremena prvo*, *naziv A → Z / Z → A* i *nasumično* (uz ponovno miješanje). Jednako poredava tablicu i red za pokretanje i sprema se kao `playtime_order`.
- **Igre koje čekaju prikazuju se stvarnim redoslijedom pokretanja:** tablica ih je navodila po nazivu, pa su sljedeće igre izgledale nasumično. Sljedeća igra za pokretanje sada je uvijek na vrhu.
- **Nove igre drže redoslijed:** igre pronađene automatskim osvježavanjem slažu se u odabrani redoslijed umjesto da se dodaju na kraj.
- **Nikad preko cilja:** igre koje čekaju pri svakom osvježavanju dobivaju svježe vrijeme igranja, pa se igra koja je vrijeme skupila drugdje ne pokreće ponovno sa starim, predugim preostalim vremenom. Igre koje su već dosegnule cilj ispadaju i nikad se ne pokreću.
- **Testovi:** 12 novih testova (`test_playtime_order.py`), 175 ukupno.

## [0.5.4] – 2026-12-18

### Ispravljeno – opet se pronalazi cijela biblioteka (više od 1500 naslova umjesto ~600)
- **Novi format Steamova međuspremnika:** noviji Steam klijenti lokalni popis aplikacija više ne drže u jednoj datoteci (`appcache/appinfo.vdf`), nego u 256 malih (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Program taj format nije poznavao, nije pronalazio lokalne naslove i pokazivao je samo ono što vraća Steam Web API (oko 600 kupljenih i igranih igara). Besplatne licencije, neigrane besplatne igre, alati i softver iz lokalnog Steam klijenta opet su tu.
- Stariji Steam klijenti s jednom datotekom rade i dalje.
- **Testovi:** 2 novih testova, 163 ukupno.

## [0.5.3] – 2026-12-18

### Dodano – vlastiti program s vlastitim nazivom, popisom promjena i provjerom ažuriranja
- **Jasan naziv svugdje:** naslov prozora, *Aplikacije i značajke* u Windowsima, izbornik Start i prečac na radnoj površini sada glase *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Stari prečaci naziva *(Python)* zamjenjuju se pri ažuriranju.
- **Vlastiti popis promjena:** ova datoteka. Flutter/Dart program ima svoj (`CHANGELOG-Flutter.md`).
- **Provjera ažuriranja:** pri pokretanju program traži novije izdanje i pokazuje samo promjene ovog programa. *Ažuriraj sada* preuzima i pokreće vlastiti Setup; prenosivi primjerci otvaraju stranicu za preuzimanje. U postavkama: provjera novije verzije pri pokretanju i gumb za provjeru odmah.
- **Novi nazivi datoteka:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testovi:** 7 novih testova (`test_updater.py`), 161 ukupno.

## [0.5.2] – 2026-12-16

### Ispravljeno – uredni Windows paketi, stvarni brojevi postignuća i pravi broj verzije
- **Python i Flutter više se ne prepisuju međusobno:** oba su Windows instalacijska programa koristila isti AppId, mapu i naziv prečaca, pa je instaliranje jednoga zamjenjivalo drugi, a prečac je mogao pokrenuti krivu aplikaciju. Python izdanje sada ima vlastiti AppId, mapu i prečac *Steam Idle Automation (Python)*; Flutter izdanje instalira se kao *Steam Idle Automation (Flutter)* i iz svoje mape uklanja stare Python ostatke.
- **Jasni nazivi datoteka:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` i `…-Python-Portable.exe`.
- **Brojevi postignuća učitavaju se za cijelu biblioteku:** Flutter aplikacija pitala je Steam jednom po igri (oko 1800 upita odjednom); Steam je većinu prigušio, a te su igre ostajale *otvoreno (?)*. Sada traži 100 igara po upitu kao Python aplikacija, prigušene upite ponavlja sa sve duljom stankom, a igre bez postignuća (namjenski poslužitelji, alati) prepoznaju se kao takve.
- **Ispravna verzija svugdje:** naslov prozora i bočna traka pokazivali su nepromjenjivo *v2.2* / *v2.3*; verzija sada dolazi iz jedne konstante.
- **Testovi:** 2 novih Flutter testova (`ach_counts_test.dart`), 43 ukupno.

## [0.5.0] – 2026-12-15

### Dodano – Python aplikacija: redoslijed popisa, kartice stanja i pločice na klik za Besplatne pakete
- **Redoslijed popisa** s istih 8 izbora kao u Flutter aplikaciji: postignuća (najviše/najmanje prvo), naziv A–Z / Z–A, AppID (najnoviji/najstariji prvo), status i nasumično. Samo ponovno poredava već učitano – bez nove pretrage trgovine.
- **Kartice stanja** iznad tablice Besplatnih paketa: *Sve*, *Otvoreno*, *Dodano* i *preskočeno*, svaka sa svojim brojem.
- **Pločice na klik:** pogoci pokazuju sve, *Dodano* skače na dodane, *Preostalo vrijeme* na otvorene.
- **Zaseban redoslijed pretrage trgovine** (relevantnost, najnovije, najbolje recenzije) sprema se kao `free_store_sort_by`. Stare se postavke sele automatski, pa oba programa `free_sort_by` sada čitaju jednako (redoslijed popisa).
- **Spremanje čuva postavke druge aplikacije:** Python aplikacija pri spremanju `config.json` više ne odbacuje ključeve koje poznaje samo Flutter aplikacija.
- **Testovi:** 8 novih testova (`test_free_view.py`), 154 Python testova ukupno.

## [0.4.1] – 2026-12-14

### Ispravljeno
- **Klik koji prolazi kroz gumb za zatvaranje maksimiziranog prozora na Windowsima 10/11 s HiDPI-jem i više monitora (`src/steam_idle/app.py`):**
  - Uključena izvorna Windows podrška **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` s rezervom) prije stvaranja `tk.Tk()`, a geometrija prozora i visine redaka tablica uredno se skaliraju putem `get_ui_scale()`. Time nestaje nesklad pri miješanom DPI-ju na Windowsima 10/11 zbog kojeg je klik na gumb **X** gore desno u maksimiziranom prozoru mogao proći kroz njega i zatvoriti maksimizirani prozor iza (npr. preglednik), a sučelje je uz to oštro na 4K/HiDPI zaslonima.
  - Dodana zaštita od ponovnog ulaska (`_closing`) i `root.destroy()` odgođen 50 ms u `on_close()`, da Windows uvijek dovrši ciklus događaja `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` na našem prozoru prije nego što ga ukloni.

## [0.4.0] – 2026-12-14

### Dodano i poboljšano
- **Besplatni paketi → vrijeme igranja i postignuća, prosljeđivanje u stvarnom vremenu (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Svaki paket koji nit **🎁 Besplatni paketi** uspješno preuzme — iz neprekidnog niza, rane probe za vrijeme čekanja ili pojedinačnog preuzimanja desnim klikom — sada se **odmah, u stvarnom vremenu (0 ms)** prosljeđuje izravno u `self.games` i u obje pregledne tablice **⏱ Vrijeme igranja** i **🏆 Postignuća**, brojače KPI i krajeve (i kad Vrijeme igranja/Postignuća miruju, bez čekanja na ručno učitavanje ili Steamov Web API međuspremnik).
  - Pokrenuti raspoređivači **⏱ Vremena igranja** i **🏆 Postignuća** novopreuzetu igru dobivaju izravno u svoje redove uživo (uz poštovanje odabranog redoslijeda postignuća); raspoređivači u stanju **⏸ Pripravnost** bude se sami nakon kratke odgode od 2,5 s, da lokalni Steam klijent stigne zabilježiti novu licenciju prije `SteamAPI_Init`.
  - `_merge_live_library()` čuva upravo proslijeđene igre i kad odgovori Steam Web API-ja kasne, pa novopreuzeta igra nikad ne zatreperi i nestane, a uvozi samo po SubID-u automatski zakazuju usklađivanje biblioteke u pozadini.

## [0.3.9] – 2026-12-14

### Dodano i poboljšano
- **Tamna naslovna traka na Windowsima 10/11 koja ostaje tamna i kad prozor nije aktivan (`src/steam_idle/app.py`):**
  - Izvorni Windows DWM atributi (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) primijenjeni su na glavni prozor i svaki dijalog (`tk.Toplevel`), pa svijetla bijela traka više ne iskače kad prozor izgubi fokus.
- **Čist odabir u padajućim popisima bez ljepljive plave oznake (`src/steam_idle/app.py`):**
  - `selectbackground` / `selectforeground` za `TCombobox` usklađeni su s tamnom temom polja, a odabir teksta automatski se briše nakon `<<ComboboxSelected>>` u svakom padajućem popisu (redoslijed postignuća, redoslijed Besplatnih paketa, Postavke, razina zapisnika itd.).
- **Pokretanje i preuzimanje pojedine stavke desnim klikom u sva 3 načina (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Vrijeme igranja:** desni klik na bilo koju igru → **▶ Idlaj ovu igru sada** (pokreće prolaz s jednom igrom ili je stavlja na sam početak aktivnog reda vremena igranja putem `enqueue_games(..., front=True)`).
  - **🏆 Postignuća:** desni klik na bilo koju igru → **🏆 Otključaj postignuća ove igre sada** (počinje odmah ili je stavlja na početak aktivnog reda postignuća).
  - **🎁 Besplatni paketi:** desni klik na bilo koji paket → **➕ Preuzmi ovaj paket sada** (po potrebi pronalazi SubID, preuzima izravno u pozadini, ažurira tablicu uživo i `claimed_free.json` i budi pokrenuta Vrijeme igranja/Postignuća).

## [0.3.8] – 2026-12-14

### Dodano – Prvo stabilno višeplatformsko izdanje (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 i ARM64)
- **Puna podrška za macOS Apple Silicon (ARM64) i Linux (x86_64 + ARM64):**
  - **Traženje Steamworksa na svim platformama (`src/steam_idle/steamworks.py`):** automatski pronalazi i provjerava izvorne Steamworks biblioteke koje odgovaraju sustavu i arhitekturi procesora — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (uredno ulazi u `.app` i Unity `.bundle` stabla) i **Linux** ELF64 (`x86_64` i `aarch64`) `libsteam_api.so`.
  - **Steamove mape, postavke i čišćenje na svim platformama (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Automatski pronalazi Steam na **macOS-u** (`~/Library/Application Support/Steam`) i **Linuxu** (izvorne `~/.steam/steam`, `~/.local/share/Steam` te instalacije **Flatpak** i **Snap**).
    - Izvorne putanje postavki po sustavu (`~/Library/Application Support/Steam Idle Automation` na macOS-u, `$XDG_CONFIG_HOME/steam-idle-automation` na Linuxu, `app_dir()` koji poznaje macOS `.app` pakete).
    - Prepoznavanje Steam klijenta na svim platformama (`pgrep`) i uredno **ponovno pokretanje Steama** na macOS-u (`Steam.app`) i Linuxu (izvorno i Flatpak).
    - Prošireno traženje Chromiuma/Chromea/Edgea/Bravea/Vivaldija za mini-preglednik na macOS-u i Linuxu i sigurno POSIX čišćenje zaostalih profila.
  - **Dotjerano Tkinter sučelje na macOS-u i Linuxu (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Izvorni desni klik na macOS-u (`<Button-2>` i `Ctrl+Click`), glatko pomicanje dodirnom pločicom na macOS-u i kotačićem `<Button-4>`/`<Button-5>` na Linuxu X11 svugdje, fontovi prikladni sustavu, PNG ikone prozora (`root.iconphoto`), poruke `dll_missing` neovisne o platformi i izvršni pokretač `start.sh` iz izvornog koda.
- **Automatsko pakiranje za više platformi i CI na 4 sustava (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Generator ikona samo sa standardnom knjižnicom izrađuje `assets/icon.ico`, `assets/icon.png` (256×256) i Appleov `assets/icon.icns` (16–512 px).
  - Svako izdanje sada gradi, ukratko iskušava i objavljuje **8 datoteka** na 4 izvorna GitHub Actions računala (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` i `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc potpisan `.app` paket + veza na `Applications` + bilješka za prvo pokretanje)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (prenosivo + `install.sh` / `uninstall.sh` / `.desktop`) i `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (prenosivo + `install.sh` / `uninstall.sh` / `.desktop`) i `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP izvornog koda i GHCR paket:** `steam-idle-automation-0.3.8.zip` i `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Ispravljeno
- **Tablica postignuća i red za pokretanje sada se podudaraju 1:1 (bez skakanja pri kliku na Pokreni) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Prije su se igre već zapisane u `achievements_done.json` kojima su ostala postignuća zaštićena na poslužitelju ili iz DLC-a (npr. `244 / 1001`) prije klika na Pokreni i dalje prikazivale kao **`○ open`** na vrhu tablice **🏆 Postignuća** — a pri kliku na Pokreni preskakale, pa bi cijeli popis skočio na posve druge igre i pri zaustavljanju opet natrag.
  - Ti već obrađeni naslovi sada imaju vlastito jasno stanje **`✔ checked (protected)`** (`ROW_CHECKED`) odmah ispod stvarno otvorenih, pa otvoreni redci prije pokretanja odgovaraju `select_achievement_games()` 1:1 (točno u odabranom redoslijedu) i nikad ne skaču pri pokretanju ili zaustavljanju, a KPI kartica **Gotovo** odgovara točnom preostalom broju.
- **Izbornik desnog klika u preglednoj tablici (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Desni klik na igru sa stanjem **`✔ checked (protected)`** / **`✔ done`** kod **🏆 Postignuća** nudi **↻ Ponovno provjeri postignuća** (uklanja je iz `achievements_done.json` i uživo stavlja u red ako Postignuća rade), uz **🌐 Otvori stranicu u Steam trgovini** i kopiranje AppID-a.

## [0.3.6] – 2026-12-14

### Dodano
- **Podesiv redoslijed otključavanja i pregleda postignuća (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Novi padajući popis za redoslijed odmah iznad tablice **🏆 Postignuća** (usklađen s **Postavke → Dodaci**), spremljen kao `achievements_order` u `config.json`, sa **7 načina poretka**:
    - **📈 Napredak (najbliže 100 %)** *(zadano)*
    - **🏆 Najviše postignuća prvo (mnogo → malo)** — od najvećeg ukupnog broja trofeja po igri prema najmanjem
    - **🏆 Najmanje postignuća prvo (malo → mnogo)**
    - **🎯 Najviše otvorenih postignuća prvo**
    - **🔤 Naziv (A → Ž)** i **🔤 Naziv (Ž → A)**
    - **🎲 Nasumično** — postojano pri osvježavanju, uz zaseban gumb **🔀 Promiješaj ponovno** koji na klik stvara novi nasumičan redoslijed
  - **Preslagivanje reda uživo i točno usklađena tablica:** promjena redoslijeda (ili klik na **🔀 Promiješaj ponovno**) odmah ažurira preglednu tablicu, pretpregled reda i **trenutačni** red postignuća (`Scheduler.reorder_pending`) bez prekidanja aktivnih igara; novopreuzete/pronađene igre same se slažu u odabrani redoslijed, a redci na čekanju prikazuju se točnim redoslijedom izvođenja.

## [0.3.5] – 2026-12-14

### Ispravljeno
- **Neuspjele nasumične kontrolne probe i probe za vrijeme čekanja odmah se vraćaju na izvorno mjesto (nema zaglavljenih zelenih redaka) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Prije su nasumične kontrolne probe u `run_deep_sanity_probe()` slale `CLAIM_CLAIMING` (paket bi se zeleno pričvrstio na vrh popisa **🎁 Besplatni paketi**) i to pri neuspjehu nikad nisu poništavale, pa su se odbijene nasumične probe kroz cikluse čekanja trajno gomilale na vrhu popisa.
  - Neuspjele nasumične kontrolne probe (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) i neuspjele pozadinske probe iz dubine kataloga sada odmah šalju `"waiting"`, pa se svaka odbijena proba vraća točno na svoje izvorno mjesto (`○ Waiting`), a ne ostaje na vrhu.
  - Uklonjena je utrka između radne niti i sučelja u `_upsert_free_row(..., update_state=False)`, pa crtanje `CLAIM_CLAIMING` iz reda više nikad ne može prepisati stanje koje je radna nit već vratila na `"waiting"`, a zaostala stanja `CLAIM_CHECKING` / `CLAIM_CLAIMING` brišu se pri nastavku nakon čekanja ili zaustavljanju.
- **Jasnije boje stanja u tablici Besplatnih paketa (`src/steam_idle/app.py`):**
  - **Topla jantarna (`#f0b429`)** sada označava zahtjeve u tijeku (`⏳ Checking…` / `▶ Adding…`), a **zelena (`#a4d007`)** isključivo pakete koji su **stvarno dodani** (`✔ Added`) — tako probe u tijeku više ne izgledaju kao dodani paketi.

## [0.3.4] – 2026-12-14

### Poboljšano
- **Nasumična kontrolna proba po cijelom katalogu protiv nakupina od 3 ili više blokiranih besplatnih paketa (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Prije ulaska u čekanje od 50/h nakon 3 uzastopna Steamova odbijanja (`HTTP 500`) program sada isproba do **2 nova nasumična paketa** iz **cijelog** preostalog kataloga (pri svakom pokušaju potpuno nov nasumičan paket, nikad isti dvaput).
  - Ako nasumičan paket uspije (`CLAIM_OK`), 100 % je dokazano da Steam **nije** u čekanju: sva 3 uzastopna neuspjeha odmah se broje prema granici 3× za automatsko preskakanje i preuzimanje ide dalje bez lažnog čekanja — čak i kad 3, 10 ili više paketa zaključanih po regiji ili dobi stoji jedan za drugim na samom vrhu kataloga (i kad prva nasumična proba nesretno pogodi još jedan blokiran!).
  - I automatske probe za vrijeme čekanja uzimaju uzorke nasumično iz cijelog preostalog kataloga, pa nikakva nakupina na početku ne može zadržati rano otkrivanje kraja čekanja.
- **Uredniji sažetak postavki iz `debug_log.py`:** dotjeran regularni izraz za skrivanje `sessionid=` / `steamLoginSecure=`, pa se već očišćene oznake poput `free_sessionid=<set len=24>` ne prepisuju dvaput, a svaka stvarna vjerodajnica i dalje se skriva.

## [0.3.3] – 2026-12-14

### Dodano
- **Ručno preskakanje Besplatnih paketa u izborniku desnog klika (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Desni klik na bilo koji redak kod **🎁 Besplatnih paketa** odmah ga odabire i otvara taman izbornik u stilu Steama s **⏭ Preskoči paket** (ili poništavanjem ako je već preskočen), **🌐 Otvori stranicu u Steam trgovini** i **📋 Kopiraj AppID / SubID**.
  - **Radi uživo i tijekom čekanja:** sloj siguran za niti ručna preskakanja prenosi izravno u svaki pokrenut niz Besplatnih paketa / petlju proba, pa se zapeo paket preskače već pri sljedećoj probi, bez zaustavljanja i ponovnog pokretanja.
  - **Zasebna kategorija „👤 Ručno preskočeno” (`SKIP_CAT_MANUAL`):** čuva se u `claimed_free.json`, u glavnoj se tablici točno prikazuje kao ručno preskočeno (i nakon ponovnog pokretanja) i navodi pod vlastitom obojenom kategorijom i filtrom u dijalogu preskočenih na klik **`X skipped ↗`** (uz **↻ Pokušaj odabrano ponovno** jednim klikom).

## [0.3.2] – 2026-12-14

### Poboljšano
- **Uvijek vidljive, veće i kontrastne trake za pomicanje za goleme kataloge (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Najmanja veličina ručke 10 % (`MIN_THUMB_FRACTION = 0.10`):** i uz 25.000–100.000+ redaka kod **🎁 Besplatnih paketa** ručka trake ostaje velikodušna (~35–45 px visine) umjesto da se skupi na mikroskopskih 1–2 px, a cijeli popis linearno pokriva od retka #1 do samog zadnjeg.
  - **Stalan, širi (~19 px) i kontrastan izgled:** čeličnoplava ručka (`#5a84ab` s 3 crte za hvatanje, pri prelasku/povlačenju svjetlija `#7cc7f4` / `#66c0f4`) na tamnoj traci `#12161d` — nikad se ne stapa s pločom i ne skriva se sama.
  - **Raspored koji se nigdje ne reže:** okomite trake slažu se prve (`side="right"`) u `VirtualTable`, postavkama, dijalogu preskočenih i dijalozima reda, a izvorna samoskrivajuća traka `ScrolledText` na kartici Zapisnik zamijenjena je istom stalnom `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Dodano
- **Automatsko preskakanje nedostupnih / regionalno zaključanih besplatnih paketa nakon 3 potvrđena odbijanja (`src/steam_idle/freepackages.py`):**
  - Ako jedan besplatan paket sam za sebe **3 puta** ne uspije sa Steamovom pogreškom (npr. `HTTP 500` zbog regionalnog ograničenja, dobne granice ili pokvarene licencije) (podesivo putem `Auto-skip after failures`, `0 = off`, u **Postavke → Besplatni paketi**), automatski se preskače i sprema u `claimed_free.json`, pa više ne blokira početak reda.
  - **100 % sigurno pri čekanju:** odbijanja se broje **samo** kad u istom prolazu sljedeće preuzimanje uspije (`CLAIM_OK`), što dokazuje da Steam nije u čekanju od 50/h — valjani paketi odbijeni zajedno tijekom pravog čekanja nikad se krivo ne preskaču. Ponovni pokušaji pojedinačnih neuspjeha sigurno se izmjenjuju s ispravnim paketima, a probe se pomiču dalje od prije neuspjelih, pa nijedan pokvaren paket ne može zadržati rano otkrivanje kraja čekanja.
- **Dijalog s pojedinostima na klik „preskočeno ↗” ispod „Dodano” (`src/steam_idle/app.py`):**
  - Klik na **`X skipped ↗`** odmah ispod kartice **Dodano** kod **🎁 Besplatnih paketa** otvara pregled s pretragom i filtrom po kategoriji koji navodi **svaki** preskočen paket s AppID-om/SubID-om, kategorijom (**✖ Odbijeno (3×)**, **🔒 treba osnovna igra**, **– Nema besplatnog SubID-a**, **● Već u vlasništvu**), točnim razlogom i vremenom.
  - Uz **dvostruki klik / `Enter`** za stranicu paketa u Steam trgovini i gumbe **↻ Pokušaj odabrano ponovno** i **↻ Pokušaj sve odbijene ponovno**.

## [0.3.0] – 2026-12-14

### Dodano
- **Podesivo neprekidno zapisivanje (`src/steam_idle/debug_log.py`):**
  - **Tri razine zapisnika**, birljive u **Postavke → Dodaci** i izravno na alatnoj traci kartice **📜 Zapisnik** (djeluje odmah i čuva se u `config.json`):
    - **Isključeno (`off`):** na disk ne piše baš ništa (datoteka zapisnika uopće ne nastaje).
    - **Samo važno (`important`, zadano):** bilježi početak i kraj sesije, promjene postavki/pohrane, učitavanja biblioteke, pokretanja/zaustavljanja/pripravnost/sažetke, upozorenja, pogreške i neuhvaćene iznimke.
    - **Sve (`all`):** potpun dijagnostički trag kroz svaki podsustav (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` HTTP trgovine/ponovni pokušaji/429/SubID/preuzimanje/probe, `cleanup`, `crash`/`tk` kuke za iznimke).
  - **Jedna neprekidna datoteka s praznim recima između sesija:** svi se zapisi neprekidno dodaju u `steam_idle.log` (nikad se ne prepisuje pri pokretanju); svako novo pokretanje umeće **3 prazna retka** i jasno zaglavlje sesije (verzija, PID, sustav, Python, razina, mapa s podacima).
  - **Automatsko skrivanje tajni:** Steam Web API ključevi, `sessionid`, `steamLoginSecure` i sirovi Steam tokeni uvijek se čiste (`<REDACTED>`) prije pisanja na disk ili prikaza u sučelju.
  - **Bolja alatna traka kartice 📜 Zapisnik:** prebacivanje razine uživo, kućica **Prikaži debug pojedinosti ovdje** po želji (za praćenje tragova `[DEBUG/...]` u prozoru), putanja i veličina datoteke uživo te gumbi **📄 Otvori datoteku zapisnika**, **📂 Otvori mapu**, **🧹 Isprazni prozor** i **🗑 Isprazni datoteku**.

## [0.2.9] – 2026-12-14

### Ispravljeno
- **Hvatanje kolačića prijave u mini-pregledniku s Microsoft Edgeom na Windowsima 11 (`src/steam_idle/steam_login.py`):**
  - Na Windowsima 11 Edgeov je pokretač sloja kompatibilnosti stvarao podređeni proces (`--edge-skip-compat-layer-relaunch`), a početni PID završavao nakon ~0,3 s, pa je `capture_steam_login()` javljao prekid dok je prozor za prijavu ostajao otvoren i kolačići se nakon prijave nikad nisu uhvatili.
  - Sada prosljeđuje `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` i `--no-service-autorun`, prati život mini-preglednika putem CDP-a (`/json/list` i WebSocket) umjesto da vjeruje početnom PID-u, izoliranu instancu uredno zatvara s CDP `Browser.close` (bez siročadi među procesima i s uredno zapisanim kolačićima), prije pokretanja uklanja zaostalu bravu `steam_login_profile` i prije automatskog zatvaranja otvara običnu početnu stranicu Steam trgovine umjesto `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Dodano
- **Ugrađena Steam prijava u mini-pregledniku i automatska obnova sesije svaka 24 h (`src/steam_idle/steam_login.py`):**
  - **Gumb `🌐 Steam Login` jednim klikom** izravno kod **🎁 Besplatnih paketa** i pod **Postavke → Besplatni paketi** – nema više ručnog kopanja za `sessionid` i `steamLoginSecure` u alatima preglednika (F12)!
  - Otvara čist mini-preglednik bez okvira (s unaprijed instaliranim Microsoft Edgeom ili Chromeom/Braveom) izravno na Valveovoj službenoj stranici `store.steampowered.com/login/` s izoliranim profilom (`Documents\Steam Idle Automation\steam_login_profile`). Radi s lozinkom, Steam Guardom i QR kodom aplikacije Steam Mobile; oba kolačića hvata i provjerava automatski putem CDP-a samo na localhostu i mini-preglednik zatvara sam.
  - **Automatska noćna obnova kolačića nakon 24 sata:** kad u mini-pregledniku jednom označiš Steamovu kućicu *„Remember me”*, Besplatni paketi istekle 24-satne tokene `steamLoginSecure` tiho obnavljaju u pozadini (`--headless=new`) i rade 24/7 bez prekida. Uz gumb **✖ Izbriši profil prijave** u postavkama za urednu odjavu u svakom trenutku.

## [0.2.7] – 2026-12-14

### Dodano
- **Označavanje cijelog retka i dvostruki klik za Steam trgovinu u svim preglednim tablicama (`VirtualTable`):**
  - Klik na bilo koji redak kod **🎁 Besplatnih paketa**, **⏱ Vremena igranja** ili **🏆 Postignuća** ističe cijeli redak slijeva nadesno (`#2e5c8a`) i drži oznaku zalijepljenu za točno tu igru, i pri pomicanju i pri preslagivanju uživo.
  - Dvostruki klik na redak (ili `Enter`) otvara stranicu igre ili paketa u Steam trgovini izravno u tvojem pregledniku (`store.steampowered.com/app/<appid>/` ili `/sub/<subid>/`).

### Ispravljeno
- **Rušenje radnog procesa `UnicodeEncodeError: 'charmap'` u zapakiranom `.exe` (`entry.py` i `worker.py`):** nametnut UTF-8 s `errors="replace"` na `stdout`/`stderr`, dodana UTF-8 rezerva u `say()` i zaštićeno pokretanje `--worker`, pa nazivi postignuća s nelatiničnim znakovima ili emojijima više nikad ne izbacuju prozor PyInstallerove iznimke.
- **Potpuna pokrivenost kataloga besplatnih paketa od 100 % (`29,082 / 29,082` umjesto `20,704 / 29,082`):** listanje cijelog kataloga kod pretraga po relevantnosti / najviše postignuća prebačeno je na Valveov deterministički redoslijed `Released_DESC` (nestaje ~15–35 % duplikata među stranicama iz Steamova pomičnog indeksa relevantnosti), a nepotpuni stari unosi međuspremnika automatski se nadopunjuju uz očuvanje svih spremljenih brojeva postignuća.
- **Noćni istek Steam sesije koji ne blokira i automatsko osvježavanje `sessionid`:** prije zaustavljanja na `CLAIM_AUTH_ERROR` `claim_free_license` sada jednom ponovno provjerava `verify_session()`, da osvježi zamijenjene kolačiće `sessionid` ili isključi prolazne smetnje; ako kolačići noću stvarno isteknu (Steamova granica od ~24 h), Besplatni paketi pokazuju upozorenje u retku stanja umjesto da sučelje zamrznu skočnim prozorom, a Vrijeme igranja i Postignuća rade dalje.

## [0.2.6] – 2026-12-14

### Ispravljeno
- **Pretraga besplatnih paketa više ne staje nakon nekoliko tisuća stavki (`src/steam_idle/freepackages.py`):**
  - **Strpljiv automatski nastavak nakon `HTTP 429` s odbrojavanjem uživo:** Valveova pretraga trgovine nakon ~20–30 stranica ograničava brze upite na 1–3 minute (što je prije prelazilo gornju granicu čekanja od 30 s i prekidalo pretragu). Pretraga sada odmah sprema međuspremnik, prilagodljivo usporava ritam stranica (osnova `0.4 s`, nakon 429 nježno sporije), sama pričeka Valveovo ograničenje (`15 s → 30 s → 60 s …`) uz odbrojavanje uživo i glatko nastavlja do 100 % (ili ručne pauze).
  - **Oporavak od prolaznih mrežnih smetnji, `IncompleteRead` i praznih stranica usred kataloga:** sada hvata `http.client.HTTPException` (npr. `IncompleteRead`), automatski ponavlja odgovore `5xx` / istek vremena / odrezan JSON, ponavlja prazne stranice primljene usred kataloga umjesto da pretragu prerano proglasi gotovom i u radnoj niti sučelja hvata svaku neočekivanu iznimku, pa pretrage nikad ne završavaju tiho.

## [0.2.5] – 2026-12-14

### Dodano
- **Automatsko osvježavanje pri pokretanju i tijekom rada + pripravnost / praćenje novih igara:**
  - **Svježa biblioteka pri pokretanju:** klik na **▶ Pokreni** kod **⏱ Vremena igranja** ili **🏆 Postignuća** sada uvijek najprije dohvaća tvoju najnoviju Steam biblioteku (uz aktualan napredak za Postignuća), pa se novododane igre odmah uzimaju u obzir.
  - **Periodično automatsko osvježavanje uživo (`auto_refresh_minutes`, zadano `3 min`, `0 = off`):** dok su Vrijeme igranja ili Postignuća aktivni ili u pripravnosti, biblioteka se sama osvježava u pozadini (uz sigurno spajanje razlika, pa se napredak nikad ne broji dvaput i ne treperi unatrag), a novootkrivene igre odmah idu u red pokrenutih raspoređivača.
  - **Trenutačno buđenje iz Besplatnih paketa:** kad **🎁 Besplatni paketi** preuzmu nove igre, odgođeno osvježavanje u pozadini automatski budi **🏆 Postignuća** i **⏱ Vrijeme igranja**, pa se nove igre glatko otključavaju i idlaju.
  - **Pripravnost / pauza (`watch_for_new_games`, zadano uključeno):** kad Vrijeme igranja ili Postignuća završe sve otvorene igre (ili počnu s 0 otvorenih), ostaju spremni u stanju **⏸ Pripravnost** (jantarna oznaka u zaglavlju + odbrojavanje do sljedeće provjere) i čekaju nove igre dok ručno ne klikneš **■ Zaustavi**. Gumb **Ponovno učitaj** sada radi i uživo tijekom prolaza i pripravnosti.

## [0.2.4] – 2026-12-14

### Dodano
- **Virtualizirane tablice cijelog kataloga (`src/steam_idle/virtual_table.py`) – SVI se paketi pomiču uz 60 FPS:**
  - **🎁 Besplatni paketi:** potpuno uklonjena stara granica prikaza od 450 redaka (granice `active`/`pending`/`done`). Svaki učitan i uvezen paket (10.000–66.000+ unosa) sada je na pomičnom popisu – poredano aktivni → svi otvoreni/na čekanju → svi dodani/preskočeni → svi koje već imaš – uz novi stupac mjesta **`#`** i prikaz raspona uživo (`Rows 1–18 of 66,122`).
  - **⏱ Vrijeme igranja i 🏆 Postignuća:** i pregledna tablica biblioteke sada radi na `VirtualTable`, pa biblioteke s 10.000+ naslova teku glatko bez zastajkivanja.
  - **Brza provjera vlasništva iz međuspremnika:** lokalne provjere vlasništva u Steamovoj datoteci `packageinfo.vdf` čuvaju se (TTL 30 s, poništava se pri učitavanju biblioteke), pa prijenos 66.000+ paketa u stvarnom vremenu nikad ne zadržava nit sučelja.

## [0.2.3] – 2026-12-14

### Dodano
- **Prilagodljiv kraj u sva 3 načina (`src/steam_idle/eta.py` + trajni `eta_stats.json`):**
  - **⏱ Vrijeme igranja:** pokazuje preostalo trajanje i očekivani datum/vrijeme završetka (`Today HH:MM`, `Tomorrow HH:MM`, dan u tjednu ili datum) i unaprijed i uživo tijekom rada, uz zajednička 32 mjesta i izmjereni dodatni trošak radnih procesa (ili `∞` u beskonačnom načinu).
  - **🏆 Postignuća:** koristi poznat broj otvorenih postignuća po igri + postavljenu stanku + naučeni dodatni trošak Steam klijenta po igri i pokazuje procijenjeno trajanje, vrijeme završetka, igara na sat i stupanj točnosti (`rough` → `learning` → `precise`).
  - **🎁 Besplatni paketi:** zasebna KPI kartica **Kraj (sve otvoreno)** s grubom procjenom odmah na početku, zaštitom od naleta tijekom prvih 90 sekundi prozora od 50/h i empirijsko-Bayesovim približavanjem ritmu kroz sate i višednevne prolaze, spremljenim u `Documents\Steam Idle Automation\eta_stats.json` (pa nakon 2+ dana rada kraj odražava tvoj točan dugoročni ritam i nakon ponovnih pokretanja), uz **kraj pretrage** uživo tijekom `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Dodano
- **Zajednička Steamova zaliha od 32 mjesta (`SteamSlotPool`) i potpuno neovisno pokretanje / zaustavljanje:**
  - **⏱ Vrijeme igranja**, **🏆 Postignuća** i **🎁 Besplatni paketi** sada se mogu pokretati i zaustavljati potpuno neovisno – zaustavljanje jednoga više ne zaustavlja ostale, a Vrijeme igranja i Postignuća mogu raditi istodobno i dijeliti Valveovu čvrstu granicu od 32 procesa bez sudara AppID-ova.
  - **Upozorenje o 32 mjesta** uživo u postavkama i u gornjoj oznaci kad god zajednička raspodjela dosegne `32 / 32` (npr. `31 Playtime + 1 Achievements`): svakoj dodatno pokrenutoj stvarnoj igri na Steamu vrijeme se neće bilježiti.
- **Neograničeni sati po prolazu (`hours_per_game = 0`) i beskonačni način:**
  - Ako **najviše sati po prolazu** staviš na `0`, gornja granica prolaza se isključuje i vrijedi samo **ciljno vrijeme igranja** (svaka igra radi ravno do cilja + 6 min).
  - Ako **najviše sati po prolazu** i **ciljno vrijeme igranja** staviš na `0`, idla se beskonačno (`∞`) dok ne zaustaviš, uz jasno upozorenje u postavkama da se igre neće automatski izmjenjivati.
- **Učitaj SVE besplatne pakete u stvarnom vremenu + trajan međuspremnik na disku (`Documents\Steam Idle Automation\free_cache.json`):**
  - Prenosi **sve** odgovarajuće besplatne pakete (bez granice od 250 stavki!) u stranicama po 100, s dohvaćanjem postignuća uživo, silaznim preslagivanjem izravno u tablici kako stižu naslovi s više postignuća, trenutačnim punjenjem iz međuspremnika pri pokretanju/promjeni filtra i mogućnošću pauze/nastavka (`⚡ Load ALL` / `🔄 Rescan`).
  - Preuzimanje sada teče neprekidno (`free_batch_size = 0`, zadano) ravno iz kataloga poredanog uživo dok stižu nove stranice, a `Batch x/50` zamjenjuje ukupna traka napretka za sve odgovarajuće pakete.

### Promijenjeno
- **Uklonjena stara kućica za otključavanje postignuća iz Postavke → Dodaci:** idlanje vremena i otključavanje postignuća sada su 100 % uredno razdvojeni vlastitim potprikazima u pregledu.

## [0.2.1] – 2026-12-13

### Dodano
- **Automatska proba za vrijeme čekanja (`free_cooldown_probe_enabled`, zadano svakih 60 s):**
  - Podesivo pod **Postavke → 🎁 Besplatni paketi**: tijekom Valveova pomičnog čekanja od 50 na sat svakih N sekundi (zadano 60 s) iskušava prvi odbijeni paket. Ako se mjesta oslobode ranije (npr. jer su paketi prije dodani u pregledniku ili putem SteamDB-a), preuzimanje se odmah nastavlja umjesto da čeka pune 61 minutu.
- **Nastavak od početka bez gubitaka nakon čekanja (`probe_cooldown_ready` i `rejected_items`):**
  - Svaki paket odbijen tijekom ili neposredno prije čekanja (izričitim ograničenjem ili uzastopnim HTTP 500 odbijanjima) čuva se i nakon čekanja ponovno pokušava od indeksa 0, silazno po postignućima – nijedna igra nikad ne ostaje za nama.

### Promijenjeno
- **🎁 Besplatni paketi preseljeni u pregled kao 3. potprikaz (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Urednija glavna navigacija (`Overview`, `Settings`, `Log`) i vitak, zbijen pregled Besplatnih paketa s pretragom i filtrima, koji tablici uživo sa 6 stupaca ostavlja najviše mjesta.
- **Postavke web-sesije i automatskog lanca preseljene u Postavke:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, spremanje kolačića, granice serije/čekanja/stanke, razmak automatske probe i faze lanca sada uredno žive pod **Postavke**, dostupne jednim klikom putem **⚙ Sesija i lanac**.

## [0.2.0] – 2026-12-13

### Dodano
- **Podroban pregled uživo na kartici 🎁 Besplatni paketi:**
  - Puna obojena pregledna tablica sa 6 stupaca (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`) koja se ažurira uživo na mjestu (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), uz traku napretka serije i istaknut natpis s odbrojavanjem čekanja.
- **🏆 Redoslijed s najviše postignuća prvo (`achievements_desc`, zadano za predloške s postignućima):**
  - Dohvaća točan ukupan broj postignuća za besplatne pakete koje još nemaš za ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` u serijama po 100 s API ključem ili usporedno javni `GetGlobalAchievementPercentagesForApp/v2` bez ključa) i kandidate slaže strogo silazno, pa se igre s najviše postignuća preuzimaju prve.
- **Gumb ✔ za provjeru sesije i automatska provjera pri pokretanju (`verify_session`):** provjerava tvoje kolačiće `sessionid` + `steamLoginSecure` na `store.steampowered.com/account/licenses/`, pokazuje naziv prijavljenog računa i automatski osvježava `g_sessionID`.

### Ispravljeno
- **Sesija s pravim CookieJarom (popravlja petlju preusmjeravanja 302 zbog koje su se preskakale sve stranice trgovine):** `SteamWebSession` sada koristi pravi `http.cookiejar.CookieJar`, pa Steamova `Set-Cookie` preusmjeravanja uredno uspijevaju, a svaka stranica besplatne igre uz prijavu daje svoj točan `AddFreeLicense(subid)`.
- **Točno prepoznavanje Steamova čekanja od 50 na sat:** kao čekanje prepoznaje HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, engleske i njemačke poruke o ograničenju i 3 uzastopna odbijanja (npr. HTTP 500) – i nikad trajno ne zakopava ograničene ili neuspjele stavke u `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Dodano
- **Kartica 🎁 Besplatni paketi i automatski lanac (radi neprekidno u pozadini – nikad ne pauzira kao kartica preglednika):**
  - **Podrobna pretraga besplatnih paketa u Steam trgovini s filtrima:**
    - Predlošci jednim klikom: **📦 SVI paketi** (~66k+), **🎮 Sve bez demoverzija** (~29k+), **🏆 Bez demoverzija + postignuća** (~10k+) i **🎯 Igre + postignuća** (~7,6k+).
    - Pojedinačne kućice za vrste (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filtri svojstava (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), pretraga po riječi po želji, redoslijed (`Relevance`, `Newest first`, `Best rated`) i tablica pretpregleda uživo.
  - **Uvoz iz SteamDB-a / po SubID-u:** zalijepi SubID-ove ili skriptu s `https://steamdb.info/freepackages/` – uredno izdvaja SubID-ove i pakete koje već imaš preskače izravno putem `appcache/packageinfo.vdf` (<10 ms).
  - **Preuzimanje `AddFreeLicense` koje poštuje ograničenje:** drži se Valveove granice od 50 besplatnih paketa na sat, s podesivom veličinom serije (zadano 45), čekanjem (zadano 61 min), razmakom upita, obradom HTTP 429 i spremanjem u `claimed_free.json`.
  - **Automatski lanac od početka do kraja:** glatko povezuje **1. dodaj besplatne pakete → 2. ponovno učitaj biblioteku → 3. otključaj postignuća → 4. idlaj vrijeme igranja**, uz **neprekidnu petlju** po želji koja u pozadini pričeka satno ograničenje i sama uzima sljedeću seriju.
  - **Steam web-sesija s privatnošću na prvom mjestu:** `sessionid` i `steamLoginSecure` zadano ostaju samo u RAM-u (nikad u zapisniku, nikad u `config.json` osim ako izričito ne uključiš spremanje kolačića).

## [0.1.8] – 2026-12-13

### Dodano
- **Automatsko čišćenje Steamovih ostataka (`cleanup_steam_leftovers`, zadano uključeno):**
  - Kad radni proces završi **neinstaliranu** igru (bez `appmanifest_<appid>.acf` u bilo kojoj Steam biblioteci), program automatski čisti praznu kosturnu mapu `steamapps/shadercache/<appid>` (0 datoteka) i zaostali ključ registra `HKCU\Software\Valve\Steam\Apps\<appid>` koji je napravio Steam – stvarno instalirane igre i međuspremnici koji nisu prazni nikad se ne diraju.
- **Gumbi za održavanje Steama jednim klikom u postavkama:**
  - **🧹 Očisti ostatke Steama sada** uklanja sve prije nakupljene prazne mape međuspremnika shadera i zaostale ključeve registra u svim Steam bibliotekama.
  - **🔄 Ponovno pokreni Steam** uredno ponovno pokreće Steam klijent (`steam.exe -shutdown` → novo pokretanje bez odjave), da odmah nestane Steamova čudna oznaka „instalirano” iz memorije.
- Jasan savjet (na pregledu, u postavkama i u zapisniku nakon prolaza) objašnjava da neinstalirane igre koje Steam privremeno prikazuje kao „instalirane” zauzimaju 0 bajtova na disku i nestaju čim se Steam ponovno pokrene.

### Promijenjeno
- Radni procesi više ne postavljaju `SteamOverlayGameId`, pa se Steamov sloj preko igre ne kači bez potrebe na nevidljiv pozadinski proces.

## [0.1.7] – 2026-12-13

### Dodano
- **API ključ i SteamID64 po želji (radi odmah, bez postavljanja):**
  - Kad Steam Web API ključ nije upisan, program automatski prepoznaje aktivan Steam račun iz `config/loginusers.vdf` (s rezervom `userdata/`), cijelu biblioteku učitava izravno iz lokalnog međuspremnika Steam klijenta, a lokalno spremljene brojeve postignuća čita iz `appcache/stats/*.bin` brzim čitačem (<1 s za stotine igara).
  - Kad je API ključ postavljen, ostaje aktivan u **hibridnom načinu** (Steam Web API + lokalni međuspremnik) za sva vremena igranja iz oblaka na svim uređajima i 100 % potpune brojeve postignuća unaprijed.
- Oznaka **Aktivan način** uživo i dijalog usporedbe **ℹ️ Prednosti i nedostaci** pod **Postavke → Steam račun (po želji)**, uz podrobnu usporednu tablicu u `README.md`.

### Promijenjeno
- Prvo pokretanje bez API ključa više ne otvara nametljivo karticu Postavke – biblioteka se odmah učitava iz lokalnog Steam klijenta.

## [0.1.6] – 2026-12-13

### Dodano
- Zasebna postavka **igara istodobno (1–32)** za način Postignuća (`achievements_max_parallel`, zadano: **1**), potpuno neovisna o broju usporednih igara kod idlanja vremena.
- Pretpregled tempa uživo, dijalog potvrde i kartica **Sada radi** (`0 / 1` kod postignuća naspram `0 / 30` kod vremena igranja) sada odražavaju zasebnu granicu za postignuća.

## [0.1.5] – 2026-12-13

### Ispravljeno
- Klik na **Pokreni** dok je otvoren pregled **🏆 Postignuća** sada izravno pokreće način Postignuća (umjesto povratka na Vrijeme igranja), a natpis gumba prilagođava se sam (**▶ Pokreni (Vrijeme igranja)** / **▶ Pokreni (Postignuća)**).
- Dodan pretpregled običnim riječima uživo pod **Postavke → Tempo postignuća**, pa je `Max. per game (0 = all)` naspram `Delay (sec.)` jasno na prvi pogled.
- Idlanje vremena s uključenim postignućima više ne traži statistiku igara bez otvorenih postignuća, a postignuća zaštićena na poslužitelju više ne drže igre zauvijek nedovršenima.

## [0.1.4] – 2026-12-13

### Dodano
- Potpun **pregled postignuća** uz pregled vremena igranja, prebacuje se izravno na kartici Pregled (**⏱ Vrijeme igranja** | **🏆 Postignuća**):
  - Pokazuje svaki naslov tvoje biblioteke – najprije igre koje rade, zatim igre s otvorenim postignućima (najbliže 100 % prve), gotove igre (100 %), igre bez postignuća, izuzete i filtrirane – s `unlocked / total`, trakom napretka po igri i statusom.
  - Ukupna traka napretka postignuća za sve igre s postignućima koje se broje pokazuje i gotove igre i ukupan broj postignuća `unlocked / total`.
  - Automatsko učitavanje brojeva postignuća za cijelu biblioteku u pozadini putem Steamova skupnog API-ja (`IPlayerService/GetTopAchievementsForGames/v1/`), uz ažuriranje tablice i napretka uživo sa svakim otključanim postignućem.
- **Prikaži popis** sada se prilagođava aktivnom pregledu (pokazuje red vremena igranja ili igre s otvorenim postignućima i preostalim brojevima).

### Promijenjeno
- **🏆 Samo postignuća** automatski preskače igre koje su već na 100 % postignuća (i igre s 0 postignuća) bez pokretanja nepotrebnih radnih procesa, daje prednost igrama najbližima 100 % i prebacuje pregled na **🏆 Postignuća**.

## [0.1.3] – 2026-12-13

### Dodano
- Postavke tempa postignuća (i za **Samo postignuća** i za idlanje vremena):
  - **Najviše po igri** (`--achievements-max`, `0 = all`): ograniči koliko se postignuća po igri otključava u jednom prolazu. Igre s preostalim zaključanim postignućima ne označavaju se gotovima u `achievements_done.json`, pa sljedeći prolaz uredno nastavlja.
  - **Razmak (s)** (`--achievements-delay`, `0 = instant`): čekaj podesiv broj sekundi između otključanih postignuća i nakon svakog pojedinačnog pozovi `StoreStats()`, pa Steam bilježi različita vremena, a zaustavljanje i dalje reagira odmah.
- Birljiva zajednička **Mapa s podacima** u postavkama (zadano: `Documents\Steam Idle Automation` – zajedničko instaliranoj verziji, prenosivom `.exe` i pokretanju iz izvornog koda), s izborom između dokumenata (zajedničko), **Kraj programa (prijenosno)**, **AppData** i **Vlastita mapa…**, uz gumbe **Pregledaj…** i za otvaranje. Postojeće datoteke `config.json` / `done.json` / `achievements_done.json` pri prvom se pokretanju automatski uvoze bez brisanja izvornika.

### Promijenjeno
- Kartica Postavke sada se može pomicati, pa su spremanje i vraćanje na zadano dostupni i na manjim zaslonima ili uz veliko DPI skaliranje Windowsa.

## [0.1.2] – 2026-12-13

### Ispravljeno
- Postignuća sada rade s primjercima `steam_api64.dll` iz SDK-a 1.35–1.49 koji ne izvoze `SteamAPI_SteamUserStats_v011` ni `SteamUserStats()`: omotač sada `ISteamUserStats` dobiva putem `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats`, s točnom ABI verzijom prepoznatom iz izvoza DLL-a (čime se sprečava nesklad vtable tablica).
- `load_stats()` sada čeka dok stanje postignuća stvarno ne stigne sa Steama (ne samo broj iz sheme), po potrebi nakon obrade povratnih poziva još jednom pokušava `StoreStats()` i pri automatskom traženju preskače prastare DLL-ove prije 1.24 bez plosnatih izvoza za postignuća.

## [0.1.1] – 2026-12-13

### Ispravljeno
- Radni tijek izdanja za Windows brze provjere programa sada pokreće putem `python packaging/build.py --smoke-test` (`subprocess.run`) umjesto PowerShella, pa se prenosivi `.exe` i Setup `.exe` pouzdano šalju na GitHub Releases.

## [0.1.0] – 2026-12-13

### Dodano
- Čitač lokalne biblioteke Steam klijenta (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` i `userdata/<id>/config/localconfig.vdf`): pronalazi besplatne licencije, malo igrane ili neigrane igre i aplikacije/alate koje Steamov Web API izostavlja, zajedno s njihovim stvarnim lokalnim vremenom igranja i oznakama postignuća.
- Gotovi programi za Windows – bez instaliranja Pythona:
  - **Prenosivo** (`SteamIdleAutomation-v0.1.0-portable.exe`): jedan samostalan `.exe` koji postavke, napredak i zapisnike sprema odmah kraj sebe.
  - **Instalacijski program** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup sa stavkom u izborniku Start, prečacem na radnoj površini po želji, deinstalacijom i urednim spremanjem podataka u `%APPDATA%\Steam Idle Automation`.
- Automatsko traženje `steam_api64.dll` u tvojim instaliranim Steam igrama (prednost ima noviji 64-bitni DLL s podrškom za postignuća; ručno stavljen DLL kraj programa i dalje je prvi).
- Ikona programa (`assets/icon.ico`), lokalna skripta za izgradnju (`packaging/build.py`) i automatska izgradnja izdanja za Windows u GitHub Actionsu.

### Promijenjeno
- Zapakirani programi pozadinske radne procese pokreću putem `--worker` umjesto `python -m steam_idle.worker`.
- Sažetak biblioteke u zapisniku sada broji sve lokalno pronađene aplikacije i alate, ne samo instalirane.

## [0.0.9] – 2026-12-13

### Dodano
- Više izvora: besplatne licencije (`include_free_sub`), naslovi koje Valve još nije pregledao, svaka aplikacija/alat/softver instaliran u bilo kojoj mapi Steam biblioteke i vlastiti AppID-ovi.
- Filtri u pregledu: igre, besplatno, aplikacije i alati, vlastiti AppID-ovi, uz pretragu po nazivu. Idlaju samo naslovi koji prođu filtre.
- Gumb 🔄 za ponovno učitavanje; biblioteka se učitava automatski kad se prozor otvori.

### Promijenjeno
- Pregled uvijek pokazuje cijelu biblioteku: vrstu, sate (odigrano / cilj), napredak u postocima i status (radi, čeka, otvoreno, gotovo, izuzeto, filtrirano) za svaki naslov. Naslovi koji rade navedeni su prvi.
- Ukupna traka napretka sada obuhvaća cijelu biblioteku (izuzeti i filtrirani naslovi se ne broje).

### Ispravljeno
- Poruka o pogrešci pri učitavanju biblioteke mogla je srušiti prozor umjesto da se prikaže.

## [0.0.8] – 2026-12-13

### Dodano
- Gumb „🏆 Samo postignuća”: otključava sva postignuća svake igre koja ih ima, bez idlanja vremena. Svaka je igra otvorena samo nekoliko sekundi, do zadanog broja istodobno. Popis izuzetaka i dalje vrijedi; igre bez postignuća se preskaču.
- Zasebna datoteka napretka `achievements_done.json`; popis gotovih pokazuje otključana postignuća po igri, a zapisnik zbroj za prolaz.
- Opcija radnog procesa `--achievements-only`.

## [0.0.7] – 2026-12-13

### Promijenjeno
- Granica iznad koje su se igre preskakale sada je **ciljno vrijeme igranja**: svaka igra radi samo dok malo ne prijeđe cilj (+6 minuta rezerve), npr. 12,5 h odigrano i cilj 13 h → radi 0,6 h. „sati po igri” sada su gornja granica za jedan prolaz.
- Red počinje od igara najbližih cilju. Prikaz popisa pokazuje koliko će svaka igra raditi, a procjena preostalog vremena koristi vlastito vrijeme svake igre.
- Igra prekinuta gornjom granicom ne označava se gotovom, pa je sljedeći prolaz nastavlja.

## [0.0.6] – 2026-12-13

### Dodano
- Pregled uživo: tablica igara koje rade sa statusom, odrađenim vremenom, preostalim vremenom i trakom napretka; kartice za one koje rade, čekaju, gotove i ukupno preostalo vrijeme; ukupna traka napretka; popisi „Sljedeće” i „Završeno u ovom prolazu”.
- Moderan taman dizajn s karticama (Pregled, Postavke, Zapisnik).

### Promijenjeno
- Postavke su grupirane i objašnjene; polje za probni AppID jasno je označeno samo za gumb za provjeru, a pregled kaže da Pokreni automatski učitava cijelu biblioteku.

## [0.0.5] – 2026-12-13

### Dodano
- Grafičko sučelje (`start.bat`): polja za API ključ (skriven), SteamID64, sate po igri, igre istodobno, granicu vremena igranja, popis izuzetaka, postignuća i jezik; gumbi za provjeru, prikaz popisa, pokretanje, zaustavljanje i brisanje popisa gotovih; zapisnik uživo i redak stanja.
- Učitavanje biblioteke putem `IPlayerService/GetOwnedGames`, uključujući igrane besplatne igre, s jasnim porukama za pogrešan ključ ili privatan profil.
- Red s do 32 usporedne igre koji preskače gotove, izuzete i dugo igrane; napredak se sprema u `done.json`, postavke u `config.json`.
- Procijenjeno ukupno trajanje u prikazu popisa.
- Uredno zatvaranje svih igara pri zaustavljanju i pri zatvaranju prozora.
- Datoteke zapisnika `steam_idle.log` (sučelje) i `test_worker.log` (probna skripta).

## [0.0.4] – 2026-12-13

### Dodano
- Pozadinski radni proces `steam_idle.worker`: prijavljuje se Steamu pod AppID-om igre putem `steam_api64.dll` (ctypes), radi zadano vrijeme i uredno se zatvara.
- Podrška za razne verzije SDK-a (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 i stari pristupnik; `RequestCurrentStats` po želji).
- Otključavanje svih postignuća po želji (`--achievements`, zadano isključeno).
- Zaustavljanje datotekom za zaustavljanje, nadzorom nadređenog procesa ili s Ctrl+C.
- `test_worker.bat`: proba dvostrukim klikom s AppID-om 480 (Spacewar) u trajanju od 2 minute.
- Automatski testovi s lažnim Steam bibliotekama i radni tijek za testove.

## [0.0.3] – 2026-12-13

### Ispravljeno
- Radni tijek izdanja kod sada preuzima običnim gitom jer `actions/checkout` ne podržava SHA-256 repozitorije.

## [0.0.2] – 2026-12-13

### Dodano
- Kostur projekta: README, licencija MIT, `.gitignore`, popis promjena.
- Automatski radni tijek za izdanja i pakete (GitHub Actions).
- Upute za instalaciju i plan razvoja.
- Prijevodi README-a i popisa promjena na 16 jezika (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Dodano
- Prvi commit: repozitorij sa svojim README-om.
