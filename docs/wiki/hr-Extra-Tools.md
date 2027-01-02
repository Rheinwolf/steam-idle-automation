# Dodatni alati

Uz idlanje program donosi i malu kutiju s alatom. Većina je pod **⚙ Postavke** ili na kartici **🎁 Besplatni paketi**.

## 🃏 Kolekcionarske kartice (0.7.1)
Idla igre koje još daju kartice i svakih 20 minuta provjerava tvoju stranicu znački (`cards_check_minutes`). Zadano 4 igre istodobno (`cards_parallel`). Treba prijavu iz Besplatnih paketa.

1.6.1: **Skupljaj kartice svojim redoslijedom:** sedam redoslijeda (najmanje preostalih kartica, najmanje igrano, nasumično …) i zagrijavanje po želji koje najprije pokreće mnogo igara usporedno dok njihove kartice ne mogu početi padati.

### Sve otvorene kolekcionarske kartice u jednom potezu, uz poruku kad kartica stigne (3.0.4)

- **Jedna za drugom:** gumb „Kolekcionarske kartice” uz popis vremena igranja obilazi sve igre koje još imaju kartice. Igre ispod 3 sata najprije se zajedno zagriju, zatim svaka radi sama do svoje zadnje kartice, zatvara se i počinje sljedeća. Uz nekoliko igara odjednom Steam jedva daje kartice.
- **Vidiš kad je kartica tu:** svaka igra pokazuje koliko je kartica preostalo i otprilike kada stiže sljedeća. Popis čuva što je stiglo, s nazivom i vremenom, a telefon dobiva poruku: za svaku karticu, za svaku gotovu igru, samo na kraju ili nikad. Telefonska aplikacija za to ima stranicu koja obilazak i pokreće i zaustavlja.
- **Vrijeme igranja i postignuća u međuvremenu čekaju** i zatim nastavljaju sami, pa za to vrijeme ne skupljaju sate. Ako to ne želiš, isključi „U međuvremenu pauziraj Vrijeme igranja i Postignuća”; kartice tada stižu sporije.
- **Tvoji brojevi ostaju:** ako je broj igara ili zagrijavanje prije bilo promijenjeno, odabrano je „Moji vlastiti brojevi”. Svi ostali dobivaju „U jednom obilasku (preporučeno)” umjesto četiri igre odjednom.

### Čuvar kartica (3.3.1)

- Nova igra često donosi kolekcionarske kartice, a nitko ih ne skuplja dok netko ne pritisne početak. Čuvar kartica svakih nekoliko sati čita tvoju stranicu znački i sam pokreće skupljanje. Treba web-prijavu (sessionid i steamLoginSecure). Ako ga zaustaviš ručno, te igre miruju dok ne stigne još kartica.
- **Isključeno dok ne poželiš:** biraš koliko često gleda, skuplja li ili samo javlja, broje li se sve otvorene kartice ili samo nove, koliko ih mora čekati i ima li vrijeme igranja koje radi prednost.
- Kartice trebaju više od dva sata igranja, a time prestaje pravo na povrat novca. Kad je zaštita povrata uključena, čuvar čeka; ručno pokretanje uvijek uzima svaku igru.
- **I na Androidu i iPhoneu:** stranica kolekcionarskih kartica kaže kada je računalo zadnji put gledalo, kada gleda opet i zašto čeka. I sve su postavke ondje.

## 🛒 Inventar i tržište (1.6.1)
- **Inventar i tržište** (uz kolekcionarske kartice): svi tvoji Steam predmeti s najjeftinijom ponudom, onim što dobivaš nakon Steamovih naknada, vrijednošću u draguljima i time donosi li više prodaja ili dragulji. Značke pokazuju koje kartice nedostaju i koliko stoje. Tvoje se ponude uspoređuju s najjeftinijom.
- **Kartice koje nedostaju kod bota za razmjenu:** popis znački pokazuje koje od kartica koje nedostaju ima bot SteamCardExchangea na zalihi. Otvori skup i svaka kartica koja nedostaje pokazuje zalihu i cijenu u kreditima. To se samo prikazuje i povezuje, aplikacija nikad ne šalje ponudu za razmjenu. Jedan upit obuhvaća sve igre i čuva se 6 sati. Pokreće se samo na tvoj zahtjev, bez prijave i podataka računa. Filtar, granice i automatsko traženje mogu se podesiti (`market_trade_*`). (1.9.1)
- **Prodaja tek nakon tvojeg da:** isključena je dok je ne dopustiš. Tada vidiš točan popis s cijenama i potvrđuješ ga, a Steam još jednom pita u svojoj telefonskoj aplikaciji. Jedan primjerak svakog predmeta i sve sjajne kartice ostaju, skupi predmeti nude se samo jedan po jedan, postoji dnevno ograničenje, a prodaja čiji se odgovor izgubio nikad se ne ponavlja.
- **Podesivo:** pravilo cijena, najniža cijena, stanke, ograničenja i drugo (`market_*`, `cards_order`, `cards_warmup_*` u `config.json`). Isprobano s oglednim podacima, a još ne s pravom prodajom na Steamu.

### Više za kartice i tržište (1.8.9)
- **Najviši nalog za kupnju:** inventar pokazuje koliko bi netko upravo sada platio za predmet. *Prodaj nalozima za kupnju …* prodaje odmah po toj cijeni, ali samo od udjela najjeftinije ponude koji postaviš (zadano 70 %).
- **Nove cijene za tvoje ponude:** program prema tvojem pravilu cijena računa nove cijene i pokazuje staru i novu jednu uz drugu. Mijenja se samo ono što potvrdiš. Ti postavljaš koliko cijena smije pasti te od koje se starosti i razlike dira.
- **Paketi kartica:** nova kartica pokazuje za koje igre možeš napraviti pakete, koliko dragulja stoje i isplati li se to. Pakete napravi i otvori odmah ondje, nakon pregleda i tvojeg da. Budući da se ni jedno ni drugo ne može poništiti, oboje je isključeno dok ne dopustiš.
- **Isprobano samo s oglednim podacima:** ništa od ovoga još nije isprobano na pravom Steam računu. Počni s jednim jeftinim predmetom.
- **„Nema prijave” iako je prijava tu:** Steam za stranice svoje zajednice izdaje zasebnu prijavu. Program je sada sam dohvaća kroz svoj prozor za prijavu; prije je slao prijavu trgovine, koju Steam ondje odbija. Isti su uzrok imali skupljanje kartica i broj besplatnih predmeta rasprodaje u pomoćniku za događanja. Ako program još nema spremljen prozor za prijavu, prijavi se još jednom.

### Inventar kao vlastita stranica (1.9.3)
- **Sve na jednom popisu:** nova stranica *Inventar* u glavnom prozoru pokazuje sve tvoje Steam inventare zajedno: kartice, pozadine, emotikone, pakete kartica i predmete tvojih igara. Svaki sa svojom vrijednošću nakon Steamovih naknada, kao popis ili zbrojeno po igri, s filtrima za igru, vrstu, stanje i cijenu.
- **Isprazni sve:** *Prodaj sve prikazano …* nudi sve što tvoj filtar ostavi. Prije toga vidiš svaki predmet, broj komada i što dobivaš nakon naknada; bez tvojeg da ništa se ne prodaje. Ovisno o računu, Steam zatim traži potvrdu svake ponude u svojoj telefonskoj aplikaciji. Program ti to kaže, ali ne može to učiniti umjesto tebe.
- **Omiljeno ostaje na sigurnom:** *Zaštiti / makni zaštitu* čuva predmet od prodaje, pretvaranja u dragulje i otvaranja. *Nikad ne prodaj predmete ove igre* izostavlja cijelu igru. Predmeti iznad cijene koju postaviš (zadano 2) nude se samo jedan po jedan.
- **Vlastita pravila:** najniža cijena, primjerci koji ostaju, vrste, dnevna ograničenja, stanke, stupci i dvostruki klik postavljaju se izravno na stranici. Prozor tržišta zadržava vlastita, opreznija pravila. Popis se može spremiti kao CSV datoteka.
- **Isprobano samo s oglednim podacima:** ništa od ovoga još nije isprobano na pravom Steam računu. Počni s jednim jeftinim predmetom.

### Povijest cijena cijelog tržišta (2.4.4)
- **„Povijest cijena cijelog tržišta” (zadano isključeno):** učitava koliko je svaki od oko 460.000 predmeta koštao otkad postoji: najprije tvoji predmeti, polako i bez tvoje prijave. Za to treba otprilike šest do sedam tjedana rada i oko pola gigabajta; program oboje izračuna prije početka. Nastavlja se nakon svakog pokretanja, može se pauzirati i čeka dok se učitava tvoj inventar ili popis tržišta. Opseg, redoslijed, razdoblje, tempo i veličina su opcije.
- **„Koliko često ažurirati”:** vlastiti predmeti (dnevno) i cijelo tržište (svakih 7 dana, prije 30) sada imaju svaki svoj razmak, od dnevnog do godišnjeg ili samo ručno. Prije nego što bi se cijelo tržište učitavalo svaki dan, program te upozori brojkama: oko 14 GB preuzimanja mjesečno.
- **Jednom učitano, besplatno nastavljeno:** nakon toga svako ažuriranje popisa tržišta dodaje novu cijenu. Prikaz tržišta ima stupac za 30 dana, a grafikon se otvara bez novog pitanja Steamu.

### Razmjena viška kolekcionarskih kartica s prijateljima (2.6.5)
- **„Razmjena kartica” u inventaru:** program uspoređuje tvoje suvišne kartice s javnim inventarima tvojih prijatelja i navodi razmjene jedna za jednu, uvijek iste igre i iste vrste. Druge ljude možeš dodati njihovom poveznicom za razmjenu.
- **Samo gleda:** program nikad ne šalje, ne prihvaća i ne potvrđuje ponudu. Pokazuje točan popis i u tvojem pregledniku otvara Steamovu stranicu za razmjenu; ponudu slažeš, šalješ i potvrđuješ ti. Poruka za chat spremna je za kopiranje.
- **„Razmijeni kartice” u postavkama:** što tko smije dobiti, koliko primjeraka ostaje, sjajne kartice, gotove značke, granica cijene, preskočene igre i stanka između dvaju inventara. U uskom prozoru inventar sada pokazuje popis umjesto odrezanih kartica.

### Popis za praćenje s alarmom za cijene na Steam tržištu (2.6.1)
- **„Popis praćenja” u inventaru:** predmete na njega stavljaš desnim klikom, iz svojeg inventara ili s cijelog tržišta, ili poveznicom na stranicu tržišta. Za svaki biraš najnižu i najvišu željenu cijenu, rast ili pad u postocima, vremensko razdoblje i vlastiti razmak.
- **Samo ti javlja:** alarm nikad ništa ne kupuje i ne prodaje i pita Steam bez tvoje prijave. Zvoni jednom, opet je spreman kad se cijena vrati i dolazi na računalo i telefon. Tijekom mirnih sati čeka dok ne prođu.
- **„Alarm za cijene” u postavkama:** koliko često provjerava, koja se cijena broji, koliko provjera zaredom treba, podsjetnici, mirni sati i stanka između dvaju pitanja. Pod velikim opterećenjem usporava sam.

### Inventar sve pamti (2.3.8)
- **Sadržaj i cijene ostaju:** stranica Inventar odmah se otvara s onim što je zadnje znala, i bez mreže ili prijave. Stare cijene posive umjesto da nestanu. Ništa se nikad ne prodaje po staroj cijeni; Steam se najprije ponovno pita.
- **„Povijest cijena”:** desni klik na predmet pokazuje grafikon s brojem prodanih komada, stupac s kretanjem u 30 dana i izvoz u CSV. „Vrijednost kroz vrijeme” pokazuje koliko je tvoj inventar vrijedio dan po dan.
- **„Cijelo tržište” (zadano isključeno):** stavlja oko 460.000 predmeta s cijenom i ponudama u međuspremnik i čini ih pretraživima. Pita polako i bez tvoje prijave, pamti svoje mjesto i može se pauzirati. Sva su ograničenja opcije.

### Dnevnik za inventar (2.4.0)
- **Svaki predmet ima povijest (zadano isključeno):** kad se uključi, svako čitanje inventara s datumom i vremenom bilježi što je novo, nestalo, više, manje, skuplje ili jeftinije. Igra čiji inventar Steam ne da ne broji se kao nestala. Vrijeme prije uključivanja ne može se nadoknaditi.
- **„Povijest”:** novi prikaz navodi sve promjene; „Što je bilo određenog dana” pokazuje što je koji dan bilo tvoje i koliko je tada vrijedilo. Desnim klikom na predmet i opcijom „Količina i cijena kroz vrijeme” dobivaš njegov grafikon, popis i izvoz u CSV.
- **Ti biraš koliko dugo:** 3, 7, 14 ili 30 dana, 3 ili 6 mjeseci, 1 godina, sve ili vlastiti broj dana; za sve predmete ili za jedan. Kraće razdoblje pita prije nego što se stariji unosi izbrišu. Inventar se može čitati sam svaka 24 sata, pa se ne propušta nijedan dan.
- **Grafikoni** cijena i vrijednosti sada nude i 3, 7 i 14 dana te 6 mjeseci.

### Prodaj cijeli inventar vlastitim tempom (3.2.5)

- **Tempo određuješ ti:** prije početka prodaje pregled pita koliko se često predmet stavlja u ponudu: svakih 5, 10, 15, 30 ili 60 sekundi ili bilo koji broj od 2 sekunde do 1 sata (zadano 10). Odmah pokazuje koliko sve traje i kada je gotovo.
- **Da Steam Guard stigne:** po želji nakon određenog broja predmeta napravi dulju stanku, čekaj dok je previše ponuda još nepotvrđeno i odaberi redoslijed (kao na popisu, najskuplje ili najjeftinije najprije, igra po igra). Potvrda ostaje na tebi, u Steam aplikaciji.
- **Pauza u svakom trenutku:** traka pokazuje što je u ponudi, kada slijedi sljedeći predmet i koliko još traje. Usred prodaje možeš pauzirati, nastaviti, zaustaviti ili promijeniti tempo. Što je već u ponudi, ostaje u ponudi.
- **Android i iPhone:** dok računalo prodaje, početna stranica pokazuje isto, s pauzom, zaustavljanjem i tempom. Telefon nikad ne pokreće prodaju i nikad je ne potvrđuje.

## 🧩 Kupnja kartica koje nedostaju (3.2.7)
Izračunava koliko ti još treba od svake kartice do odabrane razine značke i otvara Steamovu stranicu s upisanim točnim brojevima. Gumb tamo pritišćeš osobno; program nikad ništa ne kupuje.

- **Pravi broj svake kartice:** za značku razine 5 trebaš po pet komada. S 5 od 10 kartica dobivaš pet komada svake koja nedostaje i četiri svake koju već imaš. Dodatni primjerci i razine koje tvoja značka već ima oduzimaju se.
- **Jedan skup ili više odjednom:** skupove biraš ručno ili uzmeš prijedlog, na primjer samo započete skupove, samo igre s određenim brojem sati, samo toliko skupova ili samo do određenog budžeta. Skupovi s jednom vrlo skupom karticom mogu se izostaviti.
- Na Steamu provjeri cijene i tamo pritisni gumb. Steam postavlja naloge za kupnju i treba dovoljno novca u tvojem Steam novčaniku. Kupljene kartice ne mogu se tjedan dana prodati ni zamijeniti. Nalozi za kupnju koji su još otvoreni ovdje se ne broje.
- **Gdje je to:** gumb „Kupi kartice koje nedostaju” u inventaru, među besplatnim alatima i u prozoru *Inventar, značke i tržište*. „U košaru na Steamu” otvara Steamovu stranicu sa svime ispunjenim; ako ne stane na jednu stranicu, slijede jedna za drugom.
- **I na Androidu i iPhoneu:** „Kupi kartice koje nedostaju” u statistici i na stranici kolekcionarskih kartica. Računa računalo, a telefon otvara Steamovu stranicu u svojem pregledniku, gdje je potrebna prijava.
- **Sve, a ne samo prvih deset:** računalo sada malo-pomalo učitava cijene svih odgovarajućih skupova, bio telefon otvoren ili ne. Pita dovoljno polako za Steam, pa dugačak popis traje nekoliko sati, a nakon ponovnog pokretanja nastavlja gdje je stalo. (3.9.8)
- **Stara cijena ostaje vidljiva, s datumom:** prije je nakon šest sati nestajala i vraćala se kao „cijena nepoznata”. Košarica se i dalje nikad ne puni starim cijenama; računalo najprije ponovno pita Steam. (3.9.8)
- **Vidiš dokle je stiglo:** računalo i telefon pokazuju, na primjer, „120 od 507” i kažu zašto cijena još nedostaje. (3.9.8)
- **Dovrši što si započeo:** popis sada pokazuje samo ono što još nedostaje za sljedeću značku svakog skupa, pa od 22 kartice po skupu ostane pregršt. Broj do odabrane razine značke udaljen je jedan dodir. (4.0.1)
- **Poredaj po svome:** najmanje kartica koje nedostaju, najjeftinije, najviše igrano ili po nazivu, sada i na telefonu. (4.0.1)
- **Što donosi:** stranica kaže koliko znački i otprilike koliko novca treba za sljedeću Steam razinu te koliko XP-a daju svi otvoreni skupovi zajedno. Potpuni skupovi i kartice koje se još mogu dobiti besplatno broje se zasebno. (4.0.1)

## 🏅 Tvoja Steam razina i najjeftiniji put naviše (3.3.5)

- **Gdje stojiš:** prozor „Steam razina” na kartici Besplatni paketi pokazuje tvoju razinu, tvoj XP i koliko nedostaje. Kaže i odakle dolazi tvoj XP i što ti viša razina daje: više mjesta na popisu prijatelja, novi izlog svakih deset razina i češće pakete kartica.
- **Najjeftiniji put naviše:** odaberi sljedeću razinu, sljedeću punu deseticu ili vlastitu razinu. Program bira značke čije kartice koje nedostaju najmanje stoje, na početak stavlja one koje možeš napraviti besplatno karticama koje već imaš i zbraja cijenu.
- **Tvoja pravila:** ograničenje cijene za jednu razinu značke i jedno za sve zajedno, koliko visoko značka smije ići, sa sjajnim karticama ili bez njih. Igre koje ti još daju kartice izostavljaju se osim ako ih želiš.
- **Ništa se ne kupuje samo:** otvara se Steamova vlastita stranica s karticama koje nedostaju i ondje ti pritišćeš gumb. Prije sljedeće kupnje taj se skup ponovno čita, pa se ništa ne kupuje dvaput.
- **I na Androidu i iPhoneu:** stranica „Steam razina” u biblioteci pokazuje razinu, cilj i popis. Telefoni koji smiju upravljati računalom mogu dati da ponovno pita Steam i traži jeftinije skupove. Na računalu biraš koji je telefoni vide.
- Treba tvoj Steam Web API ključ i javan profil, a za put s karticama tvoju prijavu na Steamovoj web-stranici. Po želji program redovito gleda i javlja svaku novu razinu; to je isključeno dok ne uključiš.
- **Nema više praznog popisa bez riječi (3.7.5):** ako put do sljedeće razine ne nudi ništa, aplikacija za računalo i telefonska aplikacija sada kažu zašto i što pomaže, na primjer jer su tvoje značke gotove ili jer igre još daju besplatne kartice. Ako Steam opet preuredi stranicu, kažu i to.

## 🩺 Steam provjera primjećuje kad Steam nešto promijeni (3.3.7)

- **Što radi:** Steam ponekad preuredi svoje stranice bez ijedne riječi i tada neki popis u ovom programu ostane prazan. Prozor „Steam provjera” na kartici Besplatni paketi postavlja Steamu 26 pitanja koja program inače postavlja i za svako pokazuje je li odgovor očekivan i čemu služi.
- **Kaže ti što stvarno nije u redu:** je li Steam nešto promijenio, je li tvoja prijava istekla, ne prihvaća li se tvoj Web API ključ, je li tvoj profil privatan ili Steam na trenutak ne radi? Svaki redak ima objašnjenje običnim riječima i što možeš učiniti.
- **Izvještaj za kopiranje:** jedan gumb kopira rezultat kao tekst, pa popravak može početi na pravom mjestu. Ne sadrži ključ, naziv računa ni išta iz tvojih odgovora.
- **Po želji samo:** program redovito gleda i javlja kad Steam odgovara drukčije, i opet kad radi. Javlja se tek kad druga provjera pokaže isto, pa kratki zastoj ostaje tih. To je isključeno dok ne uključiš.
- **I na Androidu i iPhoneu:** stranica „Steam provjera” u biblioteci pokazuje svaki redak, najprije one koje treba pogledati. Telefoni koji smiju upravljati računalom mogu pokrenuti provjeru. Na računalu biraš koji je telefoni vide.
- Samo čita: ništa se ne kupuje, ne prodaje i ne mijenja. Pitanja koja trebaju tvoj ključ ili prijavu izostavljaju se kad ih nema, a svako možeš i isključiti.

## 💖 Popis želja i alarm za ponude (0.7.5)
*Popis želja …* na kartici Besplatni paketi: tvoj popis želja s današnjim cijenama, popustima i krajem rasprodaje. **Alarm za ponude** provjerava svakih N sati (`wishlist_check_hours`) i piše redak u zapisnik kad igra dosegne tvoj najmanji popust (`wishlist_min_discount`, zadano 50 %) ili granicu cijene (`wishlist_max_price`). Svaka se cijena javlja jednom.

### Željene cijene za tvoj popis želja (3.3.3)

- **Reci svoju cijenu:** svaka igra na tvojem popisu želja može dobiti vlastitu cijenu, najmanji popust ili „samo po najnižoj cijeni”. Kad se to ispuni, dobivaš poruku. Sve ostale igre prate tvoja opća pravila, a pojedine se mogu utišati.
- **Je li stvarno jeftino?** Popis uz današnju cijenu pokazuje najnižu. S tvojim vlastitim besplatnim ključem za IsThereAnyDeal to je najniža cijena koju je Steam ikad tražio; bez njega program koristi cijene koje je sam vidio.
- **Javljeno jednom i na vrijeme:** poruka na računalu, na telefonu i po želji na Discordu i slično, svaka ponuda jednom. Ako želiš, dobivaš i podsjetnik nekoliko sati prije kraja ponude. Dosad je postojao samo redak u zapisniku. Program nikad ništa ne kupuje.
- **I na Androidu i iPhoneu:** stranica „Popis želja i alarm za ponude” u biblioteci pokazuje cijene, najniže cijene i kraj ponude, s pretragom i filtrima. Telefoni koji smiju upravljati računalom ondje mogu postaviti željene cijene. Na računalu biraš koji telefoni vide popis, a telefon ništa ne čuva.

## 📅 Kalendar izlazaka (2.8.1)
Pokazuje kada izlaze igre s tvojeg Steam popisa želja i javlja prije nego što se to dogodi. Steam za neke igre navodi točan dan, za druge samo mjesec, tromjesečje ili godinu; te stoje ispod mjeseca jer kalendar nikad ne izmišlja dan. Prijava nije potrebna, ali popis želja mora biti javan ili mora biti upisan Web API ključ.

- **Tvoj popis želja kao kalendar:** *Besplatni paketi → Kalendar izlazaka* pokazuje svaku igru na dan izlaska, sa slikom, mjesec po mjesec ili kao popis s odbrojavanjem. Jedan klik otvara stranicu trgovine.
- **Javi na vrijeme:** dobivaš poruku dan prije, kad igra izađe, kad je datum objavljen i kad je pomaknut. Na računalu, na telefonu i po želji na Discordu i slično. Pojedine igre mogu se utišati.
- **Nikad ne izmišlja dan:** ako Steam navodi samo mjesec, kvartal ili godinu, igra stoji ispod mjeseca umjesto na izmišljenom danu.
- **Ponesi sa sobom:** svi točni dani mogu se spremiti kao datoteka kalendara za Google Kalendar, Outlook ili telefon. Prijava nije potrebna, ali popis želja mora biti javan ili upisan Web API ključ.

## 📰 Novosti tvojih igara (3.2.4)
Bilješke o ažuriranju i novosti od autora tvojih igara, onako kako ih Steam objavljuje. Ne treba ni prijava ni ključ. Steam se pita igru po igru: često za ono što igraš, rijetko za ostalo.

- **Jedan popis za sve tvoje igre:** gumb „Novosti o tvojim igrama” na stranici *Statistika* pokazuje bilješke o zakrpama i najave igara koje imaš, najnovije najprije. Samo bilješke o zakrpama, samo nepročitano, samo igre sa zvjezdicom ili pretraga. Tekst čitaš izravno u programu, na svojem jeziku ako su ga autori preveli. Desni klik na igru koja radi otvara njezine novosti.
- **Javlja kad ti to želiš:** daj omiljenim igrama zvjezdicu i dobivaš poruku kad se pojavi nešto novo, na računalu, na telefonu i po želji na Discordu i slično. Više objava skuplja se u jednu poruku.
- **Nježno prema Steamu:** bez prijave i bez ključa. Program pita igru po igru, najviše 240 puta na sat: često za ono što igraš, rijetko za ostalo. Uz veliku biblioteku treba dan ili dva dok svaka igra ne dođe jednom na red. Koliko često i za koje igre, može se postaviti.
- **Android i iPhone:** isti se popis otvara sa stranice *Biblioteka* u aplikaciji, a stranica svake igre vodi do njezinih novosti. Što pročitaš na jednom uređaju, pročitano je na svima.

## 🔑 Unovčavanje ključeva (0.7.4)
Zalijepi mnogo Steam ključeva odjednom; program ih unovčava jedan po jedan i poštuje Steamovo ograničenje. Popis rezultata (`keys_redeemed.json`) sprema ključeve samo **zamaskirano**.

## 💾 Spremljene igre (0.7.8)
Navodi svaku igru sa spremanjima Steam Clouda na ovom računalu. Sigurnosno kopiraj odabrane ili sve igre kao ZIP, zadrži najnovijih N po igri (`savegame_keep`), vrati bilo koju kopiju. Prije svakog vraćanja najprije se kopiraju trenutačne datoteke. Za prijenos na drugo računalo: kopiraj mapu sa sigurnosnim kopijama, odaberi je ondje, vrati.

**Mjesta spremanja izvan Steam Clouda (1.3.9):** s bazom Ludusavi (otvoreni manifest, preuzima se na zahtjev, pamti i tjedno ažurira putem ETag-a) prozor pronalazi spremljene igre i u AppData, Dokumentima, mapi igre i registru. Svako se mjesto sprema prenosivo (`<winAppData>/…`), pa vraćanje radi i na drugom računalu. Opcije: koje igre, mjesta spremanja/postavki, drugi sustavi, Proton, registar, sigurnosne kočnice, više mapa s igrama – osnovni prikaz i „Napredno”. Licencija: Ludusavi Manifest MIT, podaci PCGamingWiki CC BY-NC-SA 3.0.

**Uređivač spremljenih igara (1.4.1):** *✏ Uredi spremljenu igru…* otvara datoteke spremanja odabrane igre i mijenja pojedine vrijednosti: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs u registru i spremanja pakirana gzipom/zlibom u vlastitom obliku, sve ostalo kao hex (traženje brojeva i teksta, mijenjanje bajtova). Zapisuju se samo promijenjene vrijednosti, ostatak ostaje bajt po bajt isti. Prije svakog spremanja datoteka se kopira u `savegames/editor/<AppID>/` (*Poništi* je vraća); ako je igra u međuvremenu promijenila datoteku, ništa se ne zapisuje. Najprije zatvori igru. 22 opcije (`save_editor_*`).

**Nova glavna kartica *💾 Spremljene igre* (1.4.7):** svaka igra tvoje biblioteke na jednom popisu, a uz nju spremljene igre pronađene na ovom računalu (mape Steam Clouda i mjesta iz Ludusavija): izvor, datoteke, veličina, zadnja promjena i dosad napravljene kopije. Traži po nazivu ili AppID-u, prikaži sve igre, samo one sa spremljenima ili samo one bez njih i poredaj po nazivu, zadnjoj promjeni, veličini ili AppID-u – bez obzira na to što se idla. *✏ Uredi spremljenu igru…*, *💾 Napravi kopiju sada*, *📂 Otvori mapu* i *Prikaži mjesta* djeluju na odabranu igru; *📄 Otvori bilo koju datoteku…* otvara spremljenu igru koju pretraga nije našla. Prije je uređivač bio četiri klika duboko pod *Postavke → Dodaci → Spremljene igre*. *✏ Uredi spremljenu igru…* odmah otvara uređivač za tu igru, a *🗂 Spremljene igre …* prozor sa sigurnosnim kopijama s već odabranom igrom. Podesivo je automatsko traženje pri otvaranju kartice, prikaz spremljenih igara koje nisu u biblioteci, prikaz kopija i što radi dvostruki klik (uređivanje, prikaz mjesta, otvaranje mape, kopija). Sprema se u `config.json` (`savetab_*`).

**Spremljene igre običnim riječima, izbornik varalica i modovi (1.5.7):**
- **Novac umjesto besmislica:** novac, iskustvo, kolačići ili kugle prikazuju se kao obične vrijednosti s brzim gumbima (+1.000.000, ×10, Max) i gotovim varanjima poput „popravi sve” ili „sve vještine”. Prve igre: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Varanja i običan tekst:** ovaj novi gumb na kartici Spremljene igre navodi i kodove, konzolne naredbe i opcije pokretanja koje same igre imaju (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, ukupno 20 igara) i stavlja gotovu spremljenu igru na mjesto (Tomb Raider 2013, Just Cause 2).
- **Modovi iz vlastitog GitHub repozitorija:** instaliraju se, ažuriraju i uklanjaju jednim klikom, kao prvi Buckshot Mod Menu. Instalacijski program pokreće se samo kad se njegov kontrolni zbroj podudara s onim koji navodi GitHub.
- **Samo izvan mreže:** internetske igre i igre sa zaštitom od varanja ostaju zaključane. Svaka se spremljena igra prije promjene kopira i poslije ponovno čita. Vrijednosti za kamione provjerene su s pravim spremljenim igrama, ali još ne unutar pokrenute igre. Opcije: `cheats_*` u `config.json`, uključujući vlastite opise igara.

**Spremanja igara koje nisu sa Steama, sigurnija spremanja u registru (2.5.5):**
- **Igre koje nisu sa Steama:** kartica *Spremljene igre* sada pronalazi i spremljene igre naslova koje ručno dodaš u Steam i onih u mapama koje navedeš. Traži ih u bazi Ludusavi (oko 2700 igara kojih nema na Steamu, uz one koje postoje i drugdje).
- **Vlastite igre:** za sve što nijedan popis ne poznaje upiši naziv i odaberi mape ili datoteke. Kopiranje i vraćanje rade kao za svaku drugu igru. Cijeli diskovi i mape poput Dokumenata odbijaju se.
- **Spremanja iz registra sigurno se vraćaju:** prije vraćanja sada se kopiraju i postojeći ključevi registra, a pitanje ih navodi. Zapisuju se samo ključevi koje baza pripisuje ovoj igri; sve ostalo iz kopije ostaje vani. Ako je jedan dio kopije pokvaren, ne mijenja se baš ništa.
- **Nema više polovičnih vrijednosti:** Unity igre neke brojeve spremaju u neobičnom obliku koji su kopije prije rezale napola. Sada se čuvaju bajt po bajt. Nove opcije: i ključevi za sve korisnike, zadrži novije vrijednosti ili vrati točno, ograničenje veličine. Spremanja iz registra igara koje na Linuxu rade kroz Proton još nisu obuhvaćena.

### Spremljene igre koje se same kopiraju (3.3.4)

- **Igraj, prestani, sačuvano:** kad prestaneš igrati, program kopira spremljene igre. Najprije ih uspoređuje sa zadnjom kopijom, pa se ništa ne kopira dvaput ako se ništa nije promijenilo.
- **Sam pospremi za sobom:** ostaje pet automatskih kopija po igri ili koliko želiš. Možeš postaviti i starost i ograničenje prostora koji zauzimaju. Najnovija uvijek ostaje, a kopije napravljene ručno time se nikad ne brišu.
- **Tvoja pravila:** sve igre, samo neke ili sve osim nekih. Po želji kopira i kad igra počne ili svakih nekoliko minuta dok igraš. Gumb „Kopiraj što se promijenilo” to odmah radi za sve igre. Javlja se samo kad nešto pođe po zlu, nakon svake kopije ili nikad.
- **I na Androidu i iPhoneu:** stranica „Spremljene igre” u biblioteci pokazuje koje igre imaju kopije, otkad su i koliko su velike. Telefoni koji smiju upravljati računalom ondje mogu pokrenuti kopiranje. Nijedna datoteka nikad ne ide na telefon, a kopije se vraćaju samo na računalu.
- Radi dok je program pokrenut, za igre koje pokrećeš putem Steama. Na Macu Steam ne kaže koja igra radi, pa ondje radi samo gumb. Isključeno je dok ne uključiš u postavkama.

## 💽 Prostor na disku i instalacije (0.7.6)
Svaka mapa Steam biblioteke sa slobodnim prostorom, svaka instalirana igra po veličini i datumu zadnjeg igranja, *Otvori mapu*, *Deinstaliraj u Steamu …*. **Ostaci** (međuspremnik shadera, datoteke iz Radionice, napuštena preuzimanja igara kojih više nema) idu samo u **koš za smeće** – nikad se ne brišu zauvijek i nikad to nije mapa igre.

### Koje igre mogu otići kad je disk pun (3.4.0)

- **Idlanje nije igranje:** Steam na svaku igru koja je idlala piše „zadnji put igrano: danas”. Program najprije oduzima vlastito idlanje, pa vidiš što stvarno godinama nije dotaknuto.
- **Samo onoliko koliko treba:** ti kažeš koliko GB treba biti slobodno. Program označi upravo dovoljno igara za to, najprije velike koje dugo nisu igrane, a prije toga ubraja i ono što je Steam zaboravio izbrisati.
- **Deinstalira Steam:** ti biraš, a Steam za svaku igru još jednom pita. Popis pokazuje koje igre imaju kopiju spremljenih igara, a jedan gumb najprije napravi one koje nedostaju. Igra može idlati i bez instalacije.
- **Tvoja pravila:** upozorenje ispod određenog broja GB ili udjela diska; najprije predloži najveće, najduže neigrane ili najmanje igrane; nedavno igrane, nove i često igrane igre ostaju; pojedine igre i diskovi mogu se trajno izostaviti.
- **I na Androidu i iPhoneu:** stranica „Oslobodi prostor” u biblioteci pokazuje svaki disk i isti popis. Telefoni koji smiju upravljati računalom mogu zaštititi igru. S telefona se ništa ne može deinstalirati.
- Popis je u prozoru „Instalacija i prostor na disku” na kartici „Oslobodi prostor”. Poruka o gotovo punom disku isključena je dok je ne uključiš, pod „Oslobodi prostor na punim diskovima” u postavkama. Oduzeti se može samo idlanje koje je ovaj program zapisao.

## 🗂 Uredne zbirke (0.8.0, po želji)
Gradi dodatne Steam zbirke prema pravilima koja označiš: žanr, skupine vremena igranja, instalirano, besplatne licencije, 100 % postignuća. **Ništa se ne događa samo od sebe.** Tvoje vlastite zbirke nikad se ne diraju – program zapisuje samo zbirke s vlastitim prefiksom naziva (`SIA · `). Steam mora biti zatvoren; najprije se radi sigurnosna kopija, a *Vrati sigurnosnu kopiju …* sve poništava.

### Zbirke koje se same pune prema pravilima (1.5.3)
- **„Sve demoverzije”, „sve sa 100 % postignuća”, „sve s ocjenom 90 % ili više”:** u *🏷 Pospremi zbirke …* svako pravilo održava jednu Steam zbirku punom – ili po jednu za svaki žanr, glavnu oznaku, ocjenu, vrstu, godinu izlaska ili razvojnog programera.
- **Predlošci i uređivač pravila:** 16 gotovih pravila pod *Iz predloška* ili vlastita iz 28 uvjeta (vrsta, žanr, oznake, ocjena, postignuća, vrijeme igranja, cijena, Steam Deck, vlastite zbirke …), spojena sa „sve” ili „barem jedno”. Najmanja veličina, „samo najboljih 20” i iznimke nalaze se pod *Napredno*; broj igara koje odgovaraju prikazuje se uživo.
- **Ništa bez pretpregleda i kopije:** pretpregled imenuje svaku igru koja ulazi (＋) ili izlazi (−), zapisuju se samo promijenjene zbirke, a kopija se najprije uspoređuje s originalom. Dok podaci iz trgovine nedostaju, zapisivanje je zaključano. Tvoje vlastite zbirke nikad se ne diraju.
- **U pravilima zbirki (1.9.0):** vrijeme prelaska, koliki je dio toga odigran, dani od zadnjeg igranja i ProtonDB novi su uvjeti, pa je „provjereno za Steam Deck i ispod 10 sati” jedno pravilo. Među novim predlošcima su *Savladano* (100 % postignuća i igrano dulje nego što traje prelazak) i *Napušteno* (započeto, nedovršeno i mjesecima netaknuto). ProtonDB se pita za po jednu igru i samo za igre koje ispunjavaju sve ostale uvjete. Odgovori se čuvaju. Dok ocjena nedostaje, zapisivanje zbirki ostaje zaključano, pa nijedna igra ne ispadne greškom. Vremena prelaska dolaze iz IGDB-a s vlastitim besplatnim ključem ili iz vremena upisanih ručno.

## 🧹 Steamovi ostaci
Uklanja prazne mape `shadercache` i zaostale ključeve registra deinstaliranih igara (zadano uključeno, `cleanup_steam_leftovers`). Gumbi *Očisti ostatke Steama sada* i *Ponovno pokreni Steam*.

## 👥 Steam računi (1.5.9)
- **Jedan klik umjesto prijave:** *Postavke → Steam računi* navode račune koje Steam na ovom računalu već pamti. Program zaustavlja što radi, zatvara Steam, postavlja drugi račun i ponovno pokreće Steam. Lozinke se nikad ne čitaju, ne traže i ne spremaju.
- **Svaki račun zadržava svoje:** gotove igre, povijest besplatnih paketa, postavke vremena igranja i postignuća, izuzeci, Web API ključ i prijava u trgovinu pripadaju jednom računu i vraćaju se kad se i ti vratiš. Ti biraš što se drži odvojeno. Ako se jedan program prebaci, drugi ga slijedi.
- **Ništa se ne gubi:** dvije Steam postavke kopiraju se prije svake promjene i vraćaju ako nešto ne uspije, promjena prekinuta rušenjem dovršava se pri sljedećem pokretanju, a poslije program provjerava tko je stvarno prijavljen.
- **Nakon promjene** se prema zadanim postavkama ništa ne pokreće; po želji ono što je radilo prije ili što je zadnje radilo na tom računu. Pod *Napredno*: vremena čekanja, broj kopija, izvanmrežni način, pokretanje Steama minimiziranog, prikaz imena za prijavu (`account_*` u `config.json`).
- Dodaj račun: u Steamu odaberi „Promijeni račun” (ne „Odjava”), jednom se prijavi i označi „Zapamti me”.

## 🎪 Steam događanja (1.6.2)
- **Što traje i što je još otvoreno:** *Postavke → Steam događanja* pokazuju trenutačnu Steam rasprodaju, koliko njezinih besplatnih predmeta već imaš, što je danas obavljeno te datume sljedećih rasprodaja, festivala i Next Festa.
- **Najprije podsjetnik:** prema zadanim postavkama program ti samo javlja, na ovom računalu i na telefonu, a svaka poruka dolazi jednom. Ako dopustiš, svaki dan prolazi tvoj red za otkrivanje, ali samo dok rasprodaja za to nešto daje i sa stankom nakon svake igre. Uzima i besplatnu naljepnicu dana ako je rasprodaja ima.
- **Nikad novac, bodovi ili glasovi:** ništa se ne kupuje, bodovi se ne troše, a glas u Steam Awardsima ostaje tvoj. Igre iz reda poslije se broje kao pogledane. Ako Steam nešto promijeni, program to kaže i stane umjesto da nagađa.
- **Mnogo opcija** pod *Napredno*: koji red, koliko na dan, stanka, doba dana, koje poruke, koliko dana prije (`event_*` u `config.json`). Oba programa dijele napredak, pa se ništa ne radi dvaput. Provjereno sa simuliranim Steamom; koraci koji trebaju prijavu još nisu izvršeni na pravom računu.
- Telefonu treba aplikacija u verziji 1.6.2 i poruku pokazuje na jeziku programa za računalo. Pomoćnik radi u prozorima obaju programa, ne u načinu poslužitelja.

## 📸 Snimke zaslona i datoteke iz Radionice u jednom prozoru (1.6.3)
- **Svaka snimka zaslona na ovom računalu:** poredane po igri, s pretpregledom, pretragom, filtrima i veličinom. Nazivi igara dolaze s tvojeg računala, pa to radi i bez interneta.
- **Brisanje sa sigurnosnom mrežom:** Steam mora biti zatvoren, program najprije pita, a svaka slika ide u ZIP sa sigurnosnom kopijom. Jedan klik sve vraća, uključujući unos na Steamovu popisu.
- **Izvezi i dodaj:** spremi slike kao ZIP ili mapu s čitljivim nazivima ili vlastite PNG i JPG slike stavi na Steamov popis snimki zaslona. Program ništa ne šalje i ne objavljuje, to radiš ti u Steamu.
- **Radionica:** svaki preuzeti predmet s nazivom, veličinom i stanjem: ažurno, čeka novija verzija, nedostaje, uklonjeno iz Radionice. Ostaci igara koje više nisu instalirane nakon pitanja idu u koš za smeće.
- **Opcije:** `shots_*` i `workshop_*` u `config.json`. Dosad je isprobano samo s izmišljenim Steam mapama, a ne s pravom.

### Snimke zaslona koje se same kopiraju u tvoju mapu (3.3.8)

- **Pritisni F12, igraj dalje, pronađi opet:** Steam snimke zaslona skriva u mapama s brojevima umjesto naziva. Kad prestaneš igrati, program kopiju svake nove stavi u tvoju mapu, s čitljivim nazivom poput „Half-Life 2 2026-12-28 21-04-10.jpg” i jednom mapom po igri.
- **Usput i kopija u tvojem oblaku:** odaberi mapu koju usklađuje Proton Drive, OneDrive ili druga usluga, pa slike završe i ondje. Sam program ništa ne šalje.
- **Tvoji originali ostaju kakvi jesu:** Steamova se mapa samo čita, a u tvojoj se mapi nikad ništa ne briše i ne zamjenjuje. Slika koja je već ondje ne kopira se dvaput, a kopija koju baciš ne vraća se.
- **Tvoja pravila:** sve igre, samo neke ili sve osim nekih; poredano po igri, godini ili mjesecu; i slike koje već imaš ili samo nove. Program na disku ostavlja mjesta, 1000 MB ako ne odabereš drukčije, i javlja se samo kad nešto pođe po zlu.
- **I na Androidu i iPhoneu:** stranica „Snimke zaslona” u biblioteci pokazuje koliko slika ima svaka igra i koliko ih ima kopiju. Telefoni koji smiju upravljati računalom mogu dati kopirati nove. Mali pregledi na telefonu isključeni su dok ih ne dopustiš na računalu jer snimke zaslona mogu pokazivati razgovore ili imena.
- Radi dok je program pokrenut i isključeno je dok ne uključiš, pod „Automatski kopiraj snimke zaslona” u postavkama ili u prozoru „Slike i Radionica”. Slike skrivenih igara su izostavljene osim ako ih želiš.

## 🖼️ Slike cijele Steam trgovine unaprijed (1.7.4)
- **Cijela trgovina na tvojem disku:** opcija u Postavkama učitava slike svih stranica Steam trgovine u jednu datoteku. Pretraživanje trgovine i Besplatni paketi tada svoje slike pokazuju odmah, i bez interneta. Zadano je isključeno.
- **Veličinu znaš prije početka:** program učita nekoliko pravih slika i kaže koliko prostora i vremena treba ostatak. Izmjereno u prosincu 2026. za cijelu trgovinu: oko 12 GB u normalnoj veličini, 3 GB maleno, 25 GB veliko, nekoliko sati u pozadini.
- **Tvoj izbor:** cijela trgovina, samo tvoja biblioteka ili samo tvoj popis želja; igre, DLC-ovi, demoverzije i drugo; veličina slika, mapa, ograničenje u GB, brzina i doba dana (`spic_*`). Dok igraš, pauzira.
- **Stani i nastavi:** pauziraj u svakom trenutku, nakon ponovnog pokretanja nastavlja gdje je stalo. Oba programa dijele datoteku i nikad istu sliku ne učitavaju dvaput. Brisanje uvijek najprije pita.
- **Više memorije za slike:** 256 MB umjesto 64, do 8 GB (`qt_pic_memory_mb`).

## 🗃️ Godišnji pregled (1.9.8)
- **Osobni dosje tvojeg računala:** gumb *Godišnji pregled* na stranici statistike otvara dosje s pet stranica: radni karton, smjene, zaduženja, priznanja, preporuka. Svaka se stranica može spremiti kao slika.
- **Samo dokazano:** broji zabilježene prolaze i vremena otključavanja sa Steama, ništa ne procjenjuje i kaže od kojeg dana ima podataka. Pri prvom pokretanju starije prolaze čita iz zapisnika programa. Uz više Steam računa to izostavlja jer zapisnik ne kaže čiji je prolaz bio.
- **Oba programa to zapisuju:** koja je igra kada radila i kada je preuzet besplatni paket sada se trajno čuva u jednoj maloj datoteci po godini u mapi s podacima (`play_history_2026.json`). Ostaje na tvojem računalu.
- **Šest opcija:** na primjer broj igara na popisu, skrivanje naziva igara ili obične rečenice umjesto namigivanja.

**Steam Replay (2.6.8)**

- **Šesta stranica, „Steam Replay”:** godišnji pregled sada pokazuje i što je izbrojao sam Steam: sate, igre, postignuća, dane zaredom, sate po mjesecu i najigranije igre, uz ono što je zabilježio program.
- **Ništa nije procijenjeno:** Steam broji od 1. siječnja do 14. prosinca na svim tvojim uređajima, a program samo ono što je pokrenuo na ovom računalu. Stranica to i kaže. Ako Steam ne da brojke, kaže ti zašto, a gumb otvara Replay na Steamovoj vlastitoj stranici.
- **Iskrena napomena:** čitanje je isprobano s pravim javnim Replayima. Privatni Replay treba tvoju Steam prijavu ili tvoj Web API ključ; to je dosad isprobano samo sa simuliranim Steamom.

## 🏆 Ormar s trofejima za tvoja najrjeđa postignuća (3.4.3)

- **Najrjeđa najprije:** Steam pokazuje koliko je postignuće rijetko samo igru po igru. „Ormar s trofejima” otključana postignuća cijele tvoje biblioteke stavlja na jedan popis, s udjelom igrača koji imaju svako od njih.
- **Bodovi:** što rjeđe, to više: 1 bod za ono što imaju svi, 100 bodova na 1 %, 1000 bodova na 0,1 % i niže. Vidiš i koliko ih imaš do 1 %, 5 %, 10 %, 25 % i 100 %.
- **Tri popisa:** postignuća, igre s bodovima i najrjeđim postignućem te ono što je nedavno dodano. Možeš ih pretraživati i spremiti kao CSV tablicu.
- **Po želji bez pomoći ovog programa:** prekidač „Samo igre bez pomoći ovog programa” izostavlja svaku igru u kojoj je radio način za postignuća. Ono što ostane stvarno je zasluženo.
- **Po želji poruka za rijetko:** biraš od koliko posto i za sve igre ili samo za one bez pomoći. Isključeno je dok ne uključiš.
- **I na Androidu i iPhoneu:** stranica „Ormar s trofejima” u biblioteci pokazuje iste popise i prekidač. Telefon ništa od toga ne sprema.
- Otvara se gumbom „Ormar s trofejima” na stranici „Statistika”. Treba tvoj Web API ključ, a „Game details” na Steamu mora biti javno. O velikoj se biblioteci pita malo-pomalo sa stankama; kasnije samo o igrama s novim postignućima. Pojedine igre i one s tisućama postignuća mogu se izostaviti.

## 📚 Smanji svoju gomilu srama (3.4.4)

- **Što još čeka:** „Gomila srama” cijelu tvoju biblioteku razvrstava u ove skupine: Nikad dotaknuto, Igra se, Ostalo ležati, Prijeđeno, Savladano, Odustalo se, Nikad ne završava.
- **Broji se samo ono što je stvarno igrano:** idlanje se oduzima, a postignuća koja je otključao ovaj program se ne broje. Igra sa 100 % koju nitko nikad nije igrao ostaje na gomili.
- **Što završiti sljedeće:** igre redoslijedom po tvojem izboru, svaka s preostalim vremenom. Vidiš i koliko sati traži cijela gomila i kada će je tvojim tempom nestati.
- **Tvoja riječ vrijedi:** stanje i vrijeme prelaska igre možeš postaviti ručno, izostaviti pojedine igre i spremiti popise kao CSV tablicu.
- **Poruke samo po želji:** kad prijeđeš igru te jednom tjedno ili mjesečno o stanju gomile. Oboje je isključeno dok ne uključiš.
- **I na Androidu i iPhoneu:** stranica „Gomila srama” u biblioteci pokazuje iste popise. Telefon koji smije upravljati može i postaviti stanje igre. Telefon ništa od toga ne sprema.
- Otvara se gumbom „Gomila srama” na stranici „Statistika”. Steam se za to ništa ne pita. Vremena prelaska dolaze s IGDB-a uz tvoj vlastiti besplatni ključ ili od tebe; bez njih i dalje pokazuje što nikad nije dotaknuto.

## 📥 Steamova preuzimanja na prvi pogled (3.4.6)

- **Što se učitava, što čeka i zašto:** „Steamova preuzimanja” pokazuju svaku igru koja nije ažurna, s time dokle je stigla, brzinom i preostalim vremenom, i vode popis onoga što je gotovo.
- **Idlanje više ne blokira tvoja ažuriranja:** ako to u Steamu nije dopušteno, on ne preuzima dok igra radi, a za Steam je igra koja idla igra koja radi. Uz „Idlanje pravi mjesta za preuzimanja” vrijeme igranja, postignuća i kolekcionarske kartice pauziraju dok se sve ne preuzme i zatim nastavljaju sami. Isključeno je dok ne uključiš; gumb „Napravi mjesta sada” to radi jednom.
- **Računalo radi toga ostaje budno:** ne odlazi na spavanje prije nego što je Steam gotov. Što slijedi, odlučuješ pod „Spavanje računala”; po želji ga mogu isključiti i sama preuzimanja.
- **Poruke samo po želji:** za svaku gotovu igru ili jednom kad je sve tu, te kad Steam zadržava neko preuzimanje.
- **I na Androidu i iPhoneu:** stranica „Steamova preuzimanja” u biblioteci pokazuje isto. Telefon koji smije upravljati može idlanju reći da napravi mjesta ili nastavi. Telefon ništa od toga ne sprema.
- Otvara se gumbom „Steamova preuzimanja” na stranici „Statistika”. Steamove se datoteke samo čitaju, njegove se postavke nikad ne mijenjaju i Steam se za to ništa ne pita preko interneta. Koliko je prikaz svjež, ovisi o tome koliko često Steam zapisuje te datoteke.

## 🪦 Pogledaj koje se tvoje igre više ne mogu kupiti (3.4.7)

- **Što je nestalo iz trgovine:** „Više se ne prodaje” navodi igre u tvojoj biblioteci koje Steam više ne prodaje, u tri skupine: Više se ne prodaje, Stranica trgovine nestala, Nije u tvojoj zemlji. Zadržavaš ih i možeš ih dalje igrati.
- **Otkad:** Steam ne kaže kada je igra nestala. Zato program jednom dnevno sam gleda i bilježi dan. Za sve što je nestalo prije prvog pogleda popis uz taj dan kaže „Prije”.
- **Bez lažne uzbune:** igra se broji tek kad nedostaje i pri drugoj provjeri 12 sati kasnije. Ako trgovina tvrdi da je većina tvojih igara odjednom nestala, ništa se ne bilježi.
- **Poruke samo po želji:** kad igra nestane ili i kad se neka vrati. Može se pratiti i tvoj popis želja jer što ondje nestane, na Steamu se više ne može kupiti. Oboje je isključeno dok ne uključiš.
- **I na Androidu i iPhoneu:** stranica „Više se ne prodaje” u biblioteci pokazuje isti popis. Telefon ništa od toga ne sprema.
- Otvara se gumbom „Više se ne prodaje” na stranici „Statistika”. Treba jedan upit Steamu za svakih 200 igara, bez ključa i prijave. Demoverzije, testne verzije i alati izostavljeni su osim ako ih želiš vidjeti. Popis se može spremiti kao CSV tablica.

## 🧩 Pogledaj koji DLC-ovi nedostaju tvojim igrama i koliko stoje (3.4.9)

- **Što nedostaje:** „DLC-ovi tvojih igara” navode DLC-ove tvojih igara kojih nema na tvojem računu, s današnjom cijenom, popustom i danom kad rasprodaja završava. Možeš birati između: Svi koji nedostaju, Na popustu, Besplatno, Novo, Igre.
- **Koliko je svaka igra potpuna:** igre pokazuju koliko njihovih DLC-ova imaš i koliko oni koji nedostaju stoje zajedno, danas i bez popusta.
- **Ne nagađa:** što imaš, piše u Steamovu popisu licencija na ovom računalu. Ako njega nema, stranica to kaže umjesto da tvrdi da sve nedostaje.
- **Poruke samo po želji:** kad za neku tvoju igru izađe novi DLC ili kad je neki na popustu, od popusta i do cijene po tvojem izboru. Svaka se ponuda javlja jednom. Isključeno dok ne uključiš.
- **I na Androidu i iPhoneu:** stranica „DLC-ovi tvojih igara” u biblioteci pokazuje iste popise. Telefon ništa od toga ne sprema.
- Otvara se gumbom „DLC-ovi tvojih igara” na stranici „Statistika”. Treba po jedan upit Steamu za svakih 200 igara i svakih 200 DLC-ova, bez ključa i prijave. Program nikad ništa ne kupuje: dvostruki klik samo otvara stranicu trgovine. Popisi se mogu spremiti kao CSV tablica.

## 🚀 Pogledaj, promijeni i vrati opcije pokretanja svih svojih igara (3.5.0)

- **Sve na jednom popisu:** Steam opcije pokretanja poput `-novid` skriva u svojstvima svake pojedine igre. „Opcije pokretanja” ih pokazuju za cijelu tvoju biblioteku, s pretragom i kao CSV tablica.
- **Mijenja se samo dok je Steam zatvoren:** Steam svoju datoteku sam zapisuje pri zatvaranju i poništio bi svaku promjenu. Zato promjena čeka i zapisuje se čim se Steam zatvori. Program zbog toga nikad ne zatvara Steam, a prije toga radi kopiju datoteke.
- **Ništa se više ne gubi:** opcije pokretanja nisu u Steam Cloudu. Ako na ovom računalu nestanu, na primjer nakon nove instalacije Steama, „Vrati izgubljeno” ih vraća. Program svaku promjenu bilježi s njezinim danom.
- **Mnogo igara odjednom:** odaberi nekoliko igara da nešto dodaš, izbaciš ili upotrijebiš vlastiti predložak. Ono što izgleda kao omaška je označeno: otvoreni navodnik, dvaput ista riječ, `%command%` koji nedostaje.
- **Na Androidu i iPhoneu, samo za čitanje:** opcija pokretanja može pokrenuti bilo koji program, pa ih nijedan telefon ne može mijenjati. Lozinke i ključevi u njima zacrnjuju se prije nego što ih računalo pošalje.
- Otvara se gumbom „Opcije pokretanja” na stranici „Statistika”. Steam se ništa ne pita, sve se događa u jednoj datoteci na ovom računalu.

## 👥 Koliko ljudi upravo igra tvoje igre (3.5.2)

- **Pogled u svako predvorje:** „Brojevi igrača” za cijelu tvoju biblioteku pokazuju kod koliko ljudi svaka igra u ovom trenutku radi, s pretragom, filtrom i kao CSV tablica.
- **Od gužve do pustoši:** svaka igra kaže koliko je živa. Igre bez ijedne žive duše su označene, a isto tako i one u kojima je tvoje računalo koje idla cijela zajednica. Ako Steam neku igru ne broji, to i piše umjesto nule.
- **Što je uobičajeno:** Steam uvijek kaže samo trenutačni broj. Zato program bilježi najbolji broj svakog dana i nakon tri dana pokazuje igra li više ili manje ljudi nego inače te najveći broj koji je vidio.
- **Kad se igra probudi ili zaspe:** po želji dobivaš poruku, na računalu, telefonu ili Discordu. Broji se tek kad druga provjera nekoliko sati kasnije kaže isto jer je u četiri ujutro svaka igra tiha. Isključeno dok ne uključiš.
- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrom, i u demu. Skrivene igre ostaju vani.
- Otvara se gumbom „Brojevi igrača” na stranici „Statistika”. Ne treba ni ključ ni prijavu. Steam na jedan upit odgovara za jednu igru, pa se velika biblioteka pita u malim obrocima raspoređenim kroz dan; koliko često i koliko brzo, odlučuješ ti.

## ☁️ Pogledaj spremljene igre u svojem Steam Cloudu i kopiraj ih na računalo (3.5.3)

- **Pogled u oblak:** „Spremljene igre u Steam Cloudu” pokazuje za koje igre Steam čuva tvoje datoteke, koliko ih je i koliko su velike, i za igre koje nisu instalirane. S pretragom, filtrom i kao CSV tablica, a za svaku igru i popis njezinih datoteka.
- **Kopije kod kuće:** jedan gumb stavlja kopije u mapu na tvojem računalu, svaku igru u vlastitu. Nakon toga dohvaćaju se samo nove i promijenjene datoteke. Po želji program to radi sam; to je isključeno dok ne uključiš.
- **Starije verzije ostaju:** kad se spremljena igra promijeni, tvoje se prethodne kopije čuvaju, prema zadanim postavkama tri od svake datoteke. Što nestane iz oblaka, ostaje na tvojem računalu.
- **Samo čita:** u oblaku se ništa ne mijenja, ne briše i ne šalje. Ako disk postane prepun, kopiranje na vrijeme stane i to ti kaže.
- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrom, i u demu, te gumb kojim računalo kopira jednu igru ili sve. Kopije uvijek završavaju na računalu, a telefon ne vidi nazive datoteka.
- Otvara se gumbom „Spremljene igre u Steam Cloudu” na stranici „Statistika”. Koristi web-prijavu koja je već postavljena za besplatne pakete. Pregled stoji jedan upit Steamu; kopiranje još jedan za svaku igru s nečim novim.

## 📌 Vlastite bilješke, ocjene i stanja za svaku igru (3.5.5)

- **Dokle je ono bilo?** „Bilješke o igrama” čuvaju bilješku za svaku igru: gdje je stalo, što slijedi, koja se vrata više nikad ne smiju otvoriti. S pretragom naziva i tekstova, filtrima, prikvačenim igrama na vrhu i kao CSV tablica.
- **Tvoja ocjena, tvoj sud:** pet zvjezdica s polovicama, 1 do 10 ili 1 do 100; ljestvicu možeš promijeniti u svakom trenutku i ništa se ne gubi. Na istom mjestu kažeš je li igra prijeđena, na čekanju ili napuštena, a „Gomila srama” to odmah zna. Popis pokazuje što je prijeđeno, a nikad ocijenjeno.
- **Podsjetnik u pravom trenutku:** po želji se bilješka pojavi kad pokreneš igru, a na kraju te pita gdje je stalo. Igre koje idlaju se ne broje. Isključeno dok ne uključiš.
- **Privatno:** bilješke ostaju u mapi programa. Steam ih nikad ne vidi, ne zapisuju se u zapisnik, a poruke na telefon kažu samo da bilješka postoji, ne i što u njoj piše.
- **Na Androidu i iPhoneu:** čitaj, piši, ocjenjuj i prikvači s kauča, i u demu. Ako je bilješka u međuvremenu promijenjena na računalu, ništa se ne prepisuje, nego ti se to kaže. Telefon ne čuva kopiju, a ti odlučuješ koji telefoni smiju vidjeti bilješke.
- Otvara se gumbom „Bilješke o igrama” na stranici „Statistika” ili s „Bilješka i ocjena …” u izborniku igre. Podsjetnici moraju znati koja igra radi; gdje Steam to ne kaže, bilješke svejedno rade.

## 🛍️ Tvoje igre iz drugih trgovina u usporedbi sa Steamom (3.5.6)

- **Gdje imam što?** „Igre iz drugih trgovina” navodi što imaš na Epicu, GOG-u i Amazonu, pročitano iz Epic Games Launchera, GOG Galaxyja, Heroica i Amazon Gamesa. Ako su u GOG Galaxyju povezani Xbox, Ubisoft ili drugi računi, tu su i njihove igre. S pretragom, filtrima, tvojim satima i kao CSV tablica.
- **Ne kupuj dvaput:** popis označava što imaš i na Steamu te što je na tvojem Steam popisu želja iako to već imaš drugdje.
- **Pošteno o nazivima:** usporedba ide po nazivima. Ako se razlikuje samo izdanje, na primjer „Ultimate Edition”, piše „vjerojatno”, a prerađena izdanja ostaju zasebne igre. Ako dvije igre dijele samo naziv, desni klik prekida usporedbu.
- **Poruka po želji:** kad neku igru imaš dvaput ili kad nešto sa svojeg popisa želja već imaš drugdje. Isključeno dok ne uključiš.
- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrima, i u demu. Mape se nikad ne šalju, skrivene igre ostaju vani, a ti odlučuješ koji ga telefoni smiju vidjeti.
- Otvara se gumbom „Igre iz drugih trgovina” na stranici „Statistika”. Čitaju se samo datoteke koje pokretači čuvaju na ovom računalu: bez prijave, bez interneta i ništa se ondje ne mijenja. Pokretač koji nije instaliran jednostavno se preskače.

## 🤝 Programi koji se pokreću i zatvaraju s tvojim igrama (3.5.8)

- **Tvoji pomoćnici dolaze s tobom:** OBS, Discord, upravitelj modova ili vlastita skripta sami se pokreću kad počneš igrati i zatvaraju kad završiš. Nakon igre slijedi kratko čekanje, da rušenje ne povuče sve za sobom.
- **Za svaki program vlastiti plan:** za sve igre, za sve osim nekih ili samo za određene; zajedno s igrom ili nakon nje (dobro za sigurnosnu kopiju); s odgodom, opcijama pokretanja, vlastitom mapom i smanjeno (Windows).
- **Zatvara uljudno:** ostavi otvoreno, zamoli za zatvaranje ili po potrebi zatvori silom. Program koji je radio već prije nikad se ne zatvara.
- **Broji se samo stvarno igranje:** igre koje samo idlaju ne pokreću ništa.
- **Na Androidu i iPhoneu:** vidiš koji su programi otvoreni i što se zadnje dogodilo, i u demu, a svaki možeš uključiti ili isključiti. Telefon ne može ni dodati ni pokrenuti program i nikad ne vidi datoteku ni mapu.
- Otvara se gumbom „Programi za tvoje igre” na stranici „Statistika”; „Pokreni s ovom igrom” u izborniku igre brzo dodjeljuje jedan. Program koji traži administratorska prava ne pokreće se; povijest to kaže.

## 🧩 Prati i spremi svoje modove iz Radionice (3.5.9)

- **Pogledaj što tvoji modovi rade:** „Modovi iz Radionice” navodi svaki mod iz Steam Radionice na ovom računalu: koji ima ažuriranje, koji je promijenjen od zadnjeg igranja i koji je nestao iz Radionice. S pretragom, filtrima, veličinom i kao CSV tablica.
- **Sačuvaj ono što bi nestalo:** kad autor izbriše mod, Steam ga prije ili kasnije ukloni i s tvojeg računala. Po želji program tvoje modove najprije kopira u mapu po tvojem izboru: sve, samo one za određene igre ili samo one koji su upravo nestali.
- **Put natrag nakon lošeg ažuriranja:** čuvaj do 20 starijih verzija svakog moda, za dan kad ažuriranje pokvari tvoju spremljenu igru.
- **Bez lažne uzbune:** nestali se mod javlja tek nakon druge provjere, a ako Steam tvrdi da je nekoliko modova, i to svi koje imaš, nestalo odjednom, program mu ne vjeruje. Poruke o nestalim modovima ili ažuriranjima isključene su dok ih ne uključiš.
- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrima, i u demu. Odande možeš pokrenuti novu provjeru ili kopiranje; datoteke uvijek ostaju na računalu, a mape se nikad ne šalju.
- Otvara se gumbom „Modovi iz Radionice” na stranici „Statistika”. Ne treba ni ključ ni prijavu. Program samo kopira ono što je Steam već preuzeo i ništa ne mijenja u Steamovim mapama.

## 📔 Dnevnik onoga što se stvarno igralo (3.4.1)

- **Bez idlanja:** Steam zbraja igranje i idlanje, pa njegovi sati ovdje malo govore. Dnevnik bilježi svaku igru koja radi a da je nije pokrenuo ovaj program, s početkom i krajem.
- **Tvoji stvarni sati, od prvog dana:** popis „Stvarni sati biblioteke” od Steamovih sati oduzima idlanje za koje ovaj program zna, za svaku igru i za cijelu biblioteku.
- **Četiri popisa i grafikon:** igre, dani, sesije i stvarni sati, za danas, 7 dana, 30 dana, godinu ili sve, uz isto razdoblje prije. Možeš ih pretraživati i spremiti kao CSV tablicu.
- **Tvoja pravila:** prekratke sesije ili toliko duge da je igra očito ostala otvorena ne broje se; kratke stanke pripadaju sesiji; noć igranja može pripadati večeri prije; pojedine igre ostaju vani. Sesije možeš brisati ili dati da se stare zaborave.
- **Po želji poruke:** podsjetnik na stanku, riječ kad je dosegnuto dnevno ograničenje i sažetak svaki tjedan ili mjesec. Isključene su dok ih ne uključiš.
- **I na Androidu i iPhoneu:** stranica „Dnevnik igranja” u biblioteci pokazuje iste popise. Telefon ništa od toga ne čuva i ne može ništa izbrisati.
- Otvara se gumbom „Dnevnik igranja” na stranici „Statistika”; opcije su pod „Dnevnik igranja” u postavkama. Sesije se bilježe na Windowsima i Linuxu dok program radi. Na Macu Steam ne kaže koja igra radi, pa ondje rade samo stvarni sati. Idlanje iz vremena prije nego što je program vodio bilješke nije poznato i računa se kao odigrano.

## 👥 Usporedba s prijateljima (3.1.2)
Tvoje vrijeme igranja uz vrijeme tvojih Steam prijatelja: svi sati, zadnja dva tjedna i svaka zajednička igra. Program vidi samo ono što Steam pokazuje svima; zatvoreni profili navedeni su kao privatni. Što pročita, ostaje na ovom računalu.

- **Tri prikaza:** „Prijatelji” sve redaju po satima, s tvojim mjestom i onima odmah ispred i iza tebe. „Jedan prijatelj” stavlja te uz jednu osobu, igru po igru. „igra po igra” pokazuje tvoje mjesto među svim prijateljima koji imaju istu igru.
- **Isto pravilo za sve:** tvoji se sati pitaju na isti način kao i sati tvojih prijatelja, pa nitko nema prednost. Dok igre rade, tvoji sati na popisu i dalje rastu.
- **Gdje to pronaći:** gumb „Usporedi s prijateljima” na stranici *Statistika*. Program pita za jednog prijatelja za drugim, najviše jednom dnevno ako ne želiš prije. Pojedini ljudi mogu se izostaviti, a pojedine igre također.

## 🏅 Usporedba postignuća (3.2.6)
Tvoja postignuća uz ona tvojih prijatelja na Steamu: sva zajedno, prijatelj po prijatelj i igra po igra, sve do pojedinog postignuća. Aplikacija vidi samo ono što Steam pokazuje svima. Što pročita, ostaje na ovom računalu; osim toga mogu to prikazati samo tvoji upareni telefoni.

- **Tri prikaza:** „Prijatelji” sve redaju po otključanim postignućima, igrama na 100 % ili prosječnoj dovršenosti. „Jedan prijatelj” stavlja te uz jednu osobu, igru po igru, i može pokazati samo igre u kojima jedno od vas ima više. „igra po igra” pokazuje tvoje mjesto u svakoj igri i tko ima najviše.
- **Sve do pojedinog postignuća:** dvaput klikni igru da vidiš svako postignuće, što za njega treba učiniti, koliko je rijetko u svijetu i otkad ga svatko od vas ima. Najprije dolazi ono što ima samo tvoj prijatelj. Tekstovi skrivenih postignuća ostaju skriveni osim ako ih želiš vidjeti.
- **Nježno prema Steamu:** jedan upit pokriva do 100 igara, a kasnije se ponovno pita samo za igre s novim vremenom igranja, najčešće svaka tri dana ako ne želiš prije. Stanka, broj prijatelja i starost mogu se postaviti.
- **Gdje je to:** gumb „Usporedi postignuća” na stranici *Statistika*. Prijatelji i igre izostavljeni iz usporedbe sati izostavljeni su i ovdje.
- **I na Androidu i iPhoneu:** „Usporedi postignuća” na stranici statistike aplikacije i na stranici svake igre: ljestvica, jedan prijatelj i svako postignuće igre s datumom. Na računalu odlučuješ koji telefoni to smiju vidjeti (`remote_friend_achievements`): kao za sate, svi, oni s „Upravljanje”, samo administratorski telefoni ili nijedan. Putem je šifrirano, a telefon ništa od toga ne sprema.

## 🎲 Večer igranja s prijateljima sa Steama (3.6.7)

- **Što večeras možemo igrati svi zajedno?** Označi tko sudjeluje, a „Večer igranja” prikazuje igre za više igrača cijele skupine: tko ih ima, koliko sati imate zajedno, recenzije i cijenu. Spremi skupinu i sljedeći put dovoljan je jedan klik.
- **Ne samo ono što imaju svi:** igre s Remote Play Togetherom trebaju samo jedan primjerak za sve vas. Navedene su i besplatne igre i igre koje nedostaju samo jednoj osobi, s time kome nedostaju i koliko stoje. Program nikad ništa ne kupuje.
- **Skrojeno za tvoju večer:** na mreži, zajedno, jedni protiv drugih, na istom kauču ili u lokalnoj mreži; novo za sve ili svima poznato; po satima, recenzijama, nazivu ili cijeni. Ako se i dalje ne možete dogovoriti, odlučuje ždrijeb, a popis ide u vaš razgovor kao tekst.
- **Nikoga se ne nagađa:** tko na Steamu skriva svoje igre, naveden je, ali se ne broji. Trgovinu se pita o igrama, nikad o ljudima. Steam ne kaže koliko ljudi stane u igru, pa pogledajte stranicu trgovine prije nego što je svi instalirate.
- **Na Androidu i iPhoneu:** iste skupine, filtri i ždrijeb, i u demu. Na računalu odlučuješ koji telefoni to smiju vidjeti (`remote_night`): kao za sate, svi, oni s „Upravljanje”, samo administratorski telefoni ili nijedan. Imena putuju šifrirano, a telefon ništa od toga ne sprema.
- Otvara se gumbom „Večer igranja” na stranici „Statistika”. Koristi tvoj besplatni Steam Web API ključ. Ljudi i igre izostavljeni iz usporedbe s prijateljima ostaju i ovdje vani.

## 🔎 Pretraživanje trgovine (1.4.9)
Vlastita glavna kartica iza **📊 Statistika**: pretražuje cijeli spremljeni katalog Steama (~200.000 aplikacija) bez interneta. Filtriraj po vrsti, cijeni, popustu, postignućima, ocjeni, datumu izlaska, platformama, Steam Decku, oznakama, kategorijama, razvojnom programeru i izdavaču – ili upiši redak za pretragu poput `trophies>=5000 price<=2`. **Skrivanje igara koje već imaš** zadano je uključeno. Predlošci: *5000+ postignuća*, *najjeftinije igre za broj igara* (prave plaćene igre, ne free-to-play, poredane po cijeni), *dobro ocijenjeno i jeftino* i drugi; spremi i vlastite. Stupci, redoslijed i granica rezultata nalaze se u opcijama prikaza; izvoz kao CSV. Prvi put katalog jednom dohvaća dodatna polja (oko 25 minuta u pozadini).

**U pretraživanju trgovine (1.9.0):** dva nova stupca, *Vrijeme prelaska* i *ProtonDB* (koliko dobro igra radi na Linuxu i Steam Decku). Oba se mogu poredati, filtrirati u obrascu i upisati u redak za pretragu, na primjer `deck:verified beat<=10` ili `proton:gold`. Gumb *Učitaj vremena prelaska i ProtonDB* pita za igre trenutačne pretrage.

- **Paketi uz igre u pretraživanju trgovine:** svaki komplet i paket na Steamu (oko 49.500) s brojem igara, koliko ih je za tebe novih i cijenom po novoj igri. Gotove pretrage poput *Najjeftinije po igri* ili *Sve do 1 €*, zajedno s filtrima i redoslijedom. Prvo učitavanje traje desetak minuta, a zatim je popis odmah tu. (2.1.1)
- **Označi i skupi:** označi igre i pakete na oba popisa, na primjer sve od 49 centi, a *Stavi u košaricu…* ih zajedno stavlja u tvoju Steam košaricu. Prije toga vidiš popis s današnjim cijenama. Izostavlja se ono što imaš, što je već u košarici ili u označenom paketu.
- **Program nikad ne plaća:** samo puni košaricu. Kupnju dovršavaš ti na Steamovoj stranici.
- **Iskrena napomena:** učitavanje paketa i cijena isprobano je s pravim Steamom. Punjenje košarice prijavljenog računa dosad je isprobano samo sa simuliranim Steamom.

- **Katalog paketa:** opcije međuspremnika imaju nov blok ispod kataloga Steama. *Spremi cijeli katalog paketa u međuspremnik* pita Steam za svaki postojeći broj paketa i odgovore čuva u `steam_cache.db`: naziv, cijenu, sadržaj i popust svega u trgovini, uz ono što Steam otkriva o paketima izvan nje. Za mnoge od njih Steam kaže samo da postoje. (2.1.9)
- **Tvojim tempom:** pokrećeš ga, pauziraš i osvježavaš odvojeno od svega ostalog. Prvi prolaz traje otprilike pet do šest sati; nakon stanke ili ponovnog pokretanja nastavlja na istom mjestu. Isključen je dok ga ne uključiš, a ti biraš koliko se učitava.
- **Sam ostaje svjež:** za pakete koje navede Steamov popis promjena ponovno se pita u roku od nekoliko minuta. Uz to postoje kratki prolazi prema pravilu u tablici međuspremnika i potpuni svakih 30 dana. Osvježavanje nikad ništa ne briše.
- **I pretraga paketa:** dok je katalog uključen, pretraga paketa koristi njegov popis i više ne učitava vlastiti.

## 🔎 Pretraga u svakom stupcu (0.5.9)
Svaka tablica ima polje za pretragu po stupcu: tekst, `!word` (bez), `>20`, `<5`, `5..10`, `a | b` (ili).

## Novosti na Discord, Telegram i drugamo (2.6.0)

Sve je isključeno dok to ne uključiš, a koristiš vlastite račune; između nema zajedničke usluge. Discord i Telegram mogu čitati što se ondje šalje. Adrese i tokeni spremaju se šifrirani i nikad se ne pojavljuju u zapisniku.

- **Još četiri mjesta za novosti:** Discord, Telegram, Home Assistant i bilo koji vlastiti webhook (n8n, Node-RED, Slack …). Onamo idu gotove igre, zaustavljanja, besplatni paketi, Steam događanja, prekidi interneta i jutarnji izvještaj, i bez telefona.
- **Svatko koristi vlastiti pristup:** između nema zajedničke usluge i sve je isključeno dok ne uključiš. Adrese i tokeni spremaju se šifrirano i zacrnjeni su u zapisniku.
- **Svako mjesto ima vlastita pravila:** koje poruke, s nazivima igara ili bez njih, tiho ili ne. Mirni sati, skupljanje i dnevno ograničenje vrijede za sva. Home Assistant i tvoja vlastita adresa mogu dobivati i redovit znak života.
- **Isprobaj prije nego što se pouzdaš:** svako mjesto ima gumb za probu i običnim riječima kaže što nije u redu. Telegram razgovor pronalazi se pritiskom na gumb. Ako jedna usluga zapne, ostale i igre nastavljaju.

### Discord

1. Na Discordu: desni klik na kanal → Uredi kanal → Integracije → Webhookovi → Novi webhook.
2. Kopiraj URL webhooka i zalijepi ga gore.
3. Pošalji probu, zatim uključi.

### Telegram

1. Na Telegramu napiši /newbot botu @BotFather, odaberi ime i token zalijepi gore.
2. Otvori svojeg novog bota, dodirni Start i napiši mu bilo što.
3. Pritisni „Nađi moj chat”, pošalji probu, zatim uključi.

### Home Assistant

1. U Home Assistantu otvori svoj profil → Sigurnost → izradi dugotrajni pristupni token i zalijepi ga gore. Načinu „webhook” ne treba token, samo ID okidača webhooka.
2. Pošalji probu, zatim uključi.
Kao događaj (steam_idle_message) ili webhook: tvoje automatizacije mogu reagirati na vrstu, naslov i tekst.

### Tvoja vlastita adresa (webhook)

Za sve ostalo što prima webhook, npr. n8n, Node-RED, Slack, Mattermost ili vlastitu skriptu. Izvan kućne mreže adresa mora početi s https.

## 🌐 Proširenje preglednika koje na Steamovim stranicama pokazuje dokle je igra ovdje stigla (2.7.8)

- **Okvir na stranici igre:** u trgovini, u zajednici i kod kolekcionarskih kartica vidiš sate, cilj, postignuća i radi li igra. Jedan je klik pokreće ili zaustavlja. Ako je na tvojem popisu besplatnih, okvir to kaže.
- **Male oznake na slikama:** u pretrazi, na popisima i na početnoj stranici svaka igra tvoje biblioteke nosi svoje sate. ▶ = radi, ✓ = cilj dosegnut.
- **Cijena i najniža cijena (3.2.3):** na stranici trgovine igre koju još nemaš okvir pokazuje današnju cijenu, najnižu cijenu ikad s datumom i koliko su udaljene. Na najnižoj cijeni pozeleni. Za to treba tvoj besplatni ključ za IsThereAnyDeal u postavkama cijena programa.
- **Bez ključa:** okvir pokazuje najnižu cijenu koju je program sam vidio i otkad gleda. Ne tvrdi da je to bila najniža ikad.
- **Podesivo:** isključi to u programu ili u proširenju, prikaži i za igre koje imaš i odaberi koliko blizu najniže cijene okvir postaje zelen.
- **Koliko što vrijedi (3.6.4):** u pretrazi tržišta i u tvojem inventaru mala oznaka na svakom predmetu pokazuje koliko bi se za njega dobilo nakon naknada i koliko ih imaš. Vrijednosti dolaze iz onoga što program već zna, pa puna stranica Steam ne stoji nijedno pitanje. „≈” označava grubu vrijednost s popisa cijelog tržišta.
- **Predmet čija je stranica otvorena:** cijena, što dobivaš nakon naknada, koliko ih imaš, promjena u 30 dana i godinu, raspon zadnje godine i prodaje u zadnja 24 sata.
- **Tvoj inventar:** stranica inventara pokazuje koliko predmeta imaš i koliko donose nakon naknada.
- **Značke:** na stranici značke jedan klik dohvaća koliko stoje kartice koje nedostaju za sljedeću i za najvišu razinu. Sljedeći gumb otvara Steamovu stranicu za kupnju s tim karticama.
- **Samo gleda:** proširenje nikad ništa ne kupuje, ne prodaje i ne potvrđuje, to radiš ti na Steamu. Svaki se dio može isključiti, a ti biraš koji iznos oznake pokazuju i od kojeg se iznosa pojavljuju.
- **Ikona u pregledniku:** pokazuje koliko igara radi. Klikni je da ih vidiš, zaustaviš pojedine i pokreneš ili zaustaviš vrijeme igranja.
- **Kako doći do njega:** Postavke → Proširenje preglednika → „Postavi proširenje” pokazuje tri koraka. Radi u Chromeu, Edgeu, Braveu, Operi, Vivaldiju i Firefoxu. Proširenja još nema u trgovinama preglednika, pa ga učitavaš iz mape; nakon ažuriranja programa obnavlja se samo. Firefox ga zaboravlja pri zatvaranju.
- **Privatno:** razgovara samo s programom na istom računalu, vlastitim ključem. Ne vidi ni lozinke ni tvoju Steam prijavu i ne može otključavati postignuća. Po želji smije samo gledati.

## 🔤 Odaberi font: 60 uključenih, više od 1800 dodatnih na zahtjev (3.6.1)

- **Svakom dijelu vlastiti font:** pod „Izgled” → „Fontovi” biraš kojim se fontom pišu tekst, naslovi, popisi i kod. Prozor se mijenja odmah, a jedan klik vraća uobičajeni font.
- **Popis koji izlazi na kraj s tisućama:** svaki je naziv ispisan vlastitim fontom, i prije nego što ga preuzmeš. Traži i filtriraj po vrsti, podrijetlu i pismu te isprobaj vlastitu rečenicu u bilo kojoj veličini.
- **Preuzmi samo što ti se sviđa:** 60 obitelji dolazi s programom. Više od 1800 besplatnih s Google Fontsa može se preuzeti pojedinačno gumbom „Preuzmi”, uvijek provjereno i s licencom.
- **Tvoja vlastita zbirka:** s „Vlastite mape” programu pokažeš svoje mape s fontovima. Samo se čitaju, u njima se ništa ne mijenja i ne kopira.
- **Nema praznih kućica:** što font ne zna ispisati, poput arapskog, hindskog ili japanskog, ispisuje drugi prikladan. Za 19 pisama dolaze mali Noto fontovi ako ih tvoj sustav nema.

## 🎲 Kocka za fontove: drugi font svakih nekoliko minuta, sati, dana, tjedana ili mjeseci (3.6.6)

- **Iznenađenje po rasporedu:** uz „Nasumično mijenjaj font” pod „Fontovi” prozor izvlači novi font svakih 20 minuta, svaka 3 dana ili jednom mjesečno, kako želiš. Isključeno je dok ne uključiš.
- **Tvoja pravila:** odaberi koji fontovi sudjeluju (uključeni, omiljeni, oni na ovom računalu ili svi), koje vrste i mijenja li se sve, samo naslovi ili svaki dio zasebno. Nijedan font ne dolazi dvaput prije nego što su svi došli na red.
- **Uvijek put natrag:** „Vrati moj font” u obavijesti, u izborniku ikone kraj sata ili Ctrl+Shift+F odmah vraća tvoj vlastiti font. Ti su gumbi uvijek ispisani uobičajenim fontom, čak i ako je kocka odabrala hijeroglife.
- **Ne smeta:** sudjeluju samo fontovi koji mogu ispisati tvoj jezik, ništa se ne učitava s interneta, a promjena čeka dok tipkaš, pomičeš ili odgovaraš na pitanje. Idlanje od toga ništa ne primjećuje.
- **Isprobaj fontove s vlastitim tekstom:** pod „Fontovi” se tvoj probni tekst može prikazati u svakom retku popisa („I na popisu”), s gotovim primjerima za slova i dvojnike poput 0 i O. Najbolje označi zvjezdicom.
- **Vlastite stranice:** postavke sada završavaju s „Fontovi” i, ispod toga, „Jezici”. Jezici se dohvaćaju i uklanjaju izravno ondje, bez dodatnog prozora, a dijalekti će dobiti vlastiti popis.
