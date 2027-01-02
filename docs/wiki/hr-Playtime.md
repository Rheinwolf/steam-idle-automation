# Vrijeme igranja ⏱

## Vrijeme igranja slaže se od blokova, na vlastitoj stranici (3.1.7)

Plan se sastoji od blokova koji rade jedan za drugim. Svaki blok kaže koje igre, koliko dugo i kojim redom.

- **Koje igre?** Sve igre / Plaćene igre / Besplatne igre
- **Koliko dugo?** Stalno: dok svaka igra nema … sati / Nasumično: svaka igra svoje sate od … do … / Svaka igra … sati, koliko god već imala / Dok cijena po satu nije dovoljno niska / Cijena po satu, igre bez cijene stalno / Koliko treba da se igra prijeđe / Samo nekoliko minuta, da nijedna ne ostane „nikad igrano” / Dok je ne zaustavim
- **A onda?** Sljedeći blok tek kad su sve gotove / Sljedeći blok odmah koristi slobodna mjesta

- **Blokovi umjesto dugog popisa postavki:** što radi, koliko dugo i kojim redom, sada se postavlja na samoj stranici vremena igranja. Plan se sastoji od blokova koji idu jedan za drugim, na primjer: najprije plaćene igre do 36 do 384 sata, zatim svaka besplatna igra do 10 sati. Možeš čuvati više planova i prebacivati se među njima.
- **Nasumični sati koji izgledaju stvarno:** svaka igra dobiva vlastiti cilj između dva broja po tvojem izboru, od 1 minute do 1 milijuna sati. Izvlači ga mala neuronska mreža koja je učila iz stvarnih vremena igranja: većina igara ostaje blizu donje granice, a nekoliko ih postaje omiljeno. Zna i uobičajeno vrijeme igranja za 4623 igre. Sve je unutar programa, ništa se ne pita na internetu.
- **Novi redoslijed:** najprije najviše napretka, računato u postotku cilja.
- **Tvoje postavke sele se same:** prvo ih pokretanje pretvara u plan koji radi isto kao prije. Stara datoteka ostaje pokraj kao `config.before-plans.json`. Svaki Steam račun ima vlastitu kocku.
- **Android i iPhone:** isti se blokovi otvaraju sa stranice vremena igranja u aplikaciji.

## Sakrij pojedine igre na svakom popisu (3.2.2)

- **Daleko od očiju:** desnom tipkom klikni igru i odaberi „Sakrij igru”. Nestaje s popisa, a nekoliko sekundi jedan je klik vraća. Redak ispod popisa kaže koliko je igara skriveno i otvara stranicu na kojoj ih možeš sakriti ili prikazati mnogo odjednom.
- **I dalje radi:** skrivena igra i dalje idla i broji se u zbrojevima. To je razlika od popisa izuzetaka, koji igru zaustavlja, ali je i dalje pokazuje.
- **Tvoj izbor:** sakrij samo na nekim mjestima (vrijeme igranja i postignuća; statistika, izvještaji i alati; spremljene igre, snimke zaslona i Radionica; telefon, glas i AI), prikaži skrivenu igru dok radi, skrivene igre ostavi sasvim na miru ili ih izuzmi iz zbrojeva. Svaki Steam račun ima vlastite skrivene igre.
- **Android i iPhone:** dodirni igru, zatim „Sakrij igru”. Stranica *Popisi* pokazuje koliko ih je skriveno i vraća jednu ili sve.

## Kako to radi

Za svaku igru program pokreće mali nevidljivi pomoćni proces. Pomoćnik putem Steamove vlastite knjižnice Steamu kaže „ja sam igra 12345” – Steam igru prikazuje kao *pokrenutu* i broji vrijeme igranja. Prava igra nikad se ne pokreće, ništa se ne preuzima i igra čak ne mora biti instalirana.

Kao kaput na stolcu u kavani: mjesto se računa kao zauzeto iako nitko ne jede.

## Koje igre rade?

Red sadrži cijelu tvoju biblioteku – kupljene igre, besplatne licencije, instalirane aplikacije/alate i ručno dodane AppID-ove – **bez**:

- igara koje su već dosegnule **ciljno vrijeme igranja**,
- igara na **popisu izuzetaka** (zadano zaštita od varanja / igre za više igrača),
- igara za koje se još može dobiti **povrat novca** (zaštita povrata, vidi dolje),
- igara preskočenih desnim klikom.

- **Kartice iznad popisa vremena igranja:** *Sve*, *Otvoreno*, *Gotovo* i *Preskočeno*, svaka s brojem igara, kao kod postignuća i besplatnih paketa.
- **Uvijek uživo:** igra koja dosegne cilj sama prelazi s *Otvoreno* na *Gotovo*. Odabrani redoslijed ostaje, a Vrijeme igranja i Postignuća pamte svaka svoju karticu.

## Cilj i granice

| Postavka | Značenje |
|---|---|
| Ciljno vrijeme igranja (`skip_above_hours`) | svaka igra radi dok nema toliko sati (plus ~6 minuta rezerve), zatim staje. `0` = bez cilja |
| Sati po igri (`hours_per_game`) | gornja granica za jedan prolaz, `0` = bez granice |
| Igre istodobno (`max_parallel`) | 1–32, zadano 30 |
| Redoslijed (`playtime_order`) | najmanje preostalih sati prvo (zadano), najviše preostalih, naziv A–Z / Z–A, nasumično |
| Način cilja (`target_mode`) | `hours` = jedan stalni cilj, `price` = po igri dok njezina **cijena po satu** ne dosegne cilj (od 0.8.3) |

**Cijena po satu (0.8.3):** igra koja je stajala 0,49 € radi dok se 0,49 € ÷ sati ne zaokruži na 0,00 € → 98 h. Gornja granica (`price_max_hours`) sprečava da skupim igrama trebaju tisuće sati. Izvori cijena: uobičajena Steam cijena, trenutačna cijena, najniža cijena ikad (IsThereAnyDeal, vlastiti besplatni ključ) ili vlastite cijene (desnim klikom na igru ili uvozom CSV-a).

**Kombinirano (1.0.8):** `target_mode` = `combo` idla igre s cijenom do cilja cijene po satu, a sve bez cijene (besplatne igre, aplikacije, alate) do stalnog ciljnog vremena igranja. Uz ciljno vrijeme 0 rade samo igre s cijenom.

**Idlaj koliko ljudima treba da završe igru (1.6.4, `target_mode` = `beat`):** svaka igra radi dok nema vrijeme koje ljudima treba da je završe: priča, priča s dodacima ili 100 %. Prilagođavaju ga postotak, dodatni sati te donja i gornja granica. Iz IGDB-a, Twitchove baze igara, s vlastitim besplatnim ključem, ili od tebe: desni klik na igru ili uvoz CSV datoteke. Tvoja vlastita vremena uvijek imaju prednost. HowLongToBeat programima ne dopušta čitanje svojih vremena, pa izbornik desnog klika samo otvara njegovu pretragu u pregledniku.

**Promjena uživo (1.0.8):** sve četiri vrste cilja (stalno vrijeme, beskonačno s obje vrijednosti 0, cijena po satu, kombinirano) mogu se mijenjati dok vrijeme igranja radi; program najprije pita, a zatim ponovno pokreće samo igre kojima se mijenja preostalo vrijeme.

## Zajednička mjesta (vrijeme igranja + postignuća) (1.6.6)

Vrijeme igranja puni svako mjesto. Kad čekaju igre s novim postignućima, pauzira se onoliko igara vremena igranja koliko treba, postignuća se otključavaju, a mjesto se vraća. Oba načina moraju raditi.

- **Zadano isključeno, sve se može podesiti:** broj mjesta, koja igra pravi mjesta (zadano ona najdalje od cilja), od koliko igara koje čekaju, zaštita gotovo završenih igara, koliko se brzo mjesto vraća i dodatno ograničenje za spore prolaze otključavanja. Nekoliko igara s postignućima odjednom posuđuje toliko mjesta. Pauzirane igre nastavljaju prve (`slot_share*` u `config.json`).
- Ako se igra koja čeka i sama idla, koristi vlastito mjesto.
- Sva 32 mjesta su zauzeta: igri koju ručno pokreneš ne bilježi se vrijeme igranja. Smanji broj ili uključi stanku dok igraš.

### Postignućima mjesta pravi prava igra (2.2.7)

- **Gotovo završena igra više ne čeka:** dok vrijeme igranja posuđuje mjesta postignućima, sada uvijek pauzira igra koja je najdalje od cilja. Nakon ponovnog pokretanja, na primjer zbog ažuriranja, igra s još nekoliko minuta mogla je čekati dok je ona s mnogo sati radila dalje. Sada se njih dvije zamijene, a pauzirana igra nastavlja prva čim se mjesto oslobodi. Igre koje pokreneš ručno zadržavaju svoje mjesto.
- **Zadano za sve:** *Najdalje od cilja* zadano je za igru koja pravi mjesta, i za nove instalacije. Ako je u postavkama odabrana druga igra ili drugi redoslijed, to ostaje kako jest i ništa se ne zamjenjuje.

## Popisi za idlanje i samo plaćene igre (2.0.8)

Popis za idlanje drži do 32 omiljene igre. Jedan ih gumb pokreće i rade dok ih ne zaustaviš. Steam istodobno broji najviše 32 igre.

- **Popisi za idlanje:** stavi do 32 omiljene igre na popis s nazivom, pritisni jedan gumb i rade dok ih ne zaustaviš. Popisa može biti koliko želiš; desni klik na igru dodaje je na jedan od njih.
- **Samo plaćene igre:** vrijeme igranja tada uzima samo igre koje imaju cijenu, na Steamu ili upisanu ručno. Besplatne igre, naslovi bez cijene i igre posuđene od obitelji ostaju vani.
- **Tvoj izbor:** umjesto da radi dok ga ne zaustaviš, popis može ići i do određenog broja sati po igri. Redoslijed, broj igara istodobno i popis izuzetaka mogu se postaviti za svaki popis. Možeš prebacivati i dok igre rade.
- **Što radi:** cijela biblioteka / samo plaćene igre / popisi za idlanje → uređivanje popisa → pokretanje odmah
- **Koliko dugo:**
  - dok je ne zaustaviš
  - dok svaka igra nema X h
  - X h po igri, zatim stop
  - cilj iz postavki
- **Pokreći i igre s popisa izuzetaka:** Oprez: na tom su popisu online igre sa zaštitom od varanja, kao Counter-Strike 2. Ostaju vani ako ne želiš drukčije.

## Besplatne i plaćene igre idlaju jedne za drugima, a ti biraš prvi popis (3.0.3)

- **Dvije tablice, jedna iznad druge:** pod „Što radi” sada postoje „Najprije besplatne, zatim plaćene igre” i „Najprije plaćene, zatim besplatne igre”. Svaka vrsta ima vlastitu tablicu i nikad se ne miješaju. Donja počinje tek kad je gornja gotova. Odabrani redoslijed, na primjer najbliže cilju najprije, vrijedi unutar svake tablice.
- **Samo jedna vrsta:** novo je „Samo besplatne igre”, uz „Samo plaćene igre”.
- **Svaku igru igraj nekoliko minuta:** nijedna igra ne ostaje „Nikad igrano”. Svaka radi dok ne dobije 5 minuta, zatim počinje sljedeća. Minute postavljaš u Postavke → Vrijeme igranja (1 do 600), a to radi samo za besplatne ili plaćene igre ili za jednu vrstu nakon druge.
- **Popis koji želiš odmah:** Postavke → Općenito → „Prvi popis prikaza” odlučuje koja je kartica odabrana kad prijeđeš na Vrijeme igranja, Postignuća ili Besplatne pakete. Počinje sa „Sve”, a odaberi „Otvoreno” i više nikad ne klikaš. Svaki prikaz može biti drukčiji, a telefonska aplikacija to prati.
- **Tvoja vlastita pravila:** odaberi kamo pripadaju igre bez cijene i igre posuđene od obitelji te smije li donja tablica koristiti mjesta koja gornja ostavi praznima. Crta između tablica može se povlačiti.

## Što danas igram? (2.8.0)

Kocka bira nešto iz tvoje vlastite biblioteke, da jednom zaista igraš umjesto da samo idlaš. Ti odlučuješ što smije pasti.

- **Kocka odlučuje:** novi gumb na stranici vremena igranja nasumce izvlači jednu do šest igara i pokazuje sliku, vlastite sate, vrijeme prelaska i recenzije. Odande igraš ili instaliraš, otvaraš stranicu trgovine, daješ igri da idla ili je stavljaš na popis za idlanje. „Nikad više” igru trajno izbacuje.
- **Broji se samo stvarno igranje:** oduzima se vrijeme koje je ovaj program idlao. Zato se igra sa 100 sati idlanja koju tvoje oči nikad nisu vidjele i dalje broji kao „nikad zapravo igrana”.
- **Kocku namještaš ti:** nove, započete ili zaboravljene igre, same ili zajedno, žanr, vrijeme prelaska, recenzije, instalirano ili ne. Pod „Napredno” je što dolazi češće, koliko se dugo prijedlog ne ponavlja i vlastiti uvjeti poput onih u pravilima zbirki.
- **Dobro je znati:** vremena prelaska trebaju tvoj vlastiti besplatni ključ za IGDB. Igre kojima nedostaju podaci sudjeluju samo na zahtjev. Oduzeti se mogu samo prolazi idlanja koje je zabilježio ovaj program, ne i oni drugih alata.

## Način samouništenja (2.6.6)

- **Cijela biblioteka odjednom, stvarno:** *Vrijeme igranja → Što radi → Način samouništenja* ili crveni gumb na prvoj stranici telefonske aplikacije. Vatreno crveno upozorenje pokazuje koliko je to igara kod tebe, a „Pokreni” ostaje zaključano najmanje 120 sekundi, na računalu i na telefonu. Vrijeme mjeri samo računalo.
- **Zapisnik koji preživi rušenje:** svaki redak ide ravno na disk: svaka igra koja se pokrene te svake sekunde memorija, procesor i rukovatelji. Nakon rušenja program pokazuje koliko je dugo tvoje računalo izdržalo, koliko je igara radilo i koja je bila zadnja.
- **Sigurnosna mreža:** prije početka program kopira postavke, popise i baze podataka. „Zaustavi sve” uvijek radi, i s telefona. Način se nikad ne pokreće niti nastavlja sam nakon rušenja, ponovnog pokretanja ili ažuriranja i ne otključava postignuća.
- Ovo nije simulacija. Tvoje će vrijeme igranja možda biti spremljeno, ali računalo se može zamrznuti ili srušiti s plavim zaslonom. PRIJE početka sve spremi i zatvori sve ostale programe. Poznato je da Steam broji 32 igre odjednom. Broji li više, nije dokazano. Igre koje su izuzete, posuđene ili ih još možeš vratiti ostaju vani.

### Način samouništenja: instalirane igre stvarno, a nijedan telefon to ne smije pokrenuti (3.0.2)

- **Sada i stvarno:** pod „Vrsta samouništenja” biraš što se pokreće: „Cijela biblioteka idla” (kao prije), „Sve instalirane igre zaista” ili „Oboje: instalirane zaista, ostale idlaju”. Prave se igre otvaraju s prozorima, grafikom i zvukom. Zaustavljanje ih zatvara, po potrebi silom: napredak koji nije spremljen je izgubljen.
- **Nijedan telefon to ne smije pokrenuti, ni administratorski:** tako je zadano. Umjesto crvenog upozorenja telefon pokazuje zelenu stranicu: „Uh, koja sreća! Ovaj način ne možeš pokrenuti izdaleka. Tvoje računalo živi dalje.” Dopustiti to može samo računalo, s „Telefoni smiju pokrenuti ovaj način”. Zaustavljanje uvijek radi.
- **Ako to dopustiš, upozoravaju oboje:** crveno upozorenje na telefonu ostaje kakvo je bilo. Prikazuje ga i računalo, s nazivom telefona, odbrojavanjem i gumbom „Deaktiviraj bombu”.
- „Zaista” znači: Steam pokreće igru kao da je kliknuto na Igraj. Programi, alati i igre kojima još treba ažuriranje ostaju izvan toga, kao i sve što zaštite ne puštaju. Igre koje rade preko drugog pokretača možda ćeš morati zatvoriti ručno.

## 33. igru pokrećeš ručno (1.9.9)

- **33. igru pokrećeš ručno:** Steam broji najviše 32 igre odjednom. Ako ih idlanje koristi sve, a ti pokreneš još jednu, sada ti to kažu Windows obavijest, telefonska aplikacija i zapisnik jer tvoja igra možda ne dobiva vrijeme igranja.
- **Napravi mjesta (po želji):** ako želiš, makne se igra koja idla i najdalje je od cilja. Zadržava svoje sate i nastavlja čim zatvoriš svoju igru. Koja igra odlazi, od koliko igara, koliko brzo i koliko ti se često javlja: sve se može podesiti.
- Steam broji najviše 32 igre odjednom, pa tvoja igra možda ne dobije vrijeme igranja. Windows može zadržati poruke dok radi igra preko cijelog zaslona; tada su u centru za obavijesti.
- Uključeno je „Pauziraj dok ja igram neku igru”: tada se ionako pauziraju sve idlane igre.

### Ostaje na 32 igre kad jednu pokreneš ručno (2.1.7)

- **Mjesto samo od sebe:** ako pokreneš igru dok su zauzeta sva 32 mjesta, igra koja idla najdalje od cilja sada se sama makne, najčešće u nekoliko sekundi. Tvoja igra i igre koje idlaju opet su zajedno 32, i popis to pokazuje. Kad zatvoriš svoju igru, igra koja idla nastavlja sa svojim satima. Ako je uključeno pauziranje dok igraš, pauziraju sve kao i prije.
- **Tvoje postavke sele se s njim:** dosad ti je program to samo javio, osim ako je to promijenjeno. Pri prvom pokretanju svaka se instalacija jednom prebacuje na pravljenje mjesta. Ako ti je draža samo poruka, u postavkama odaberi *Samo mi javi*; taj izbor onda ostaje.
- **Nema 33 nakon ažuriranja:** nakon ponovnog pokretanja zbog ažuriranja vrijeme igranja davalo je mjesto igre s postignućima koja je još radila drugoj igri, pa su neko vrijeme radile 33. Igre koje nastavljaju kroz ažuriranje sada zadržavaju svoja mjesta.

## Igre iz Steam obitelji (1.6.9)

- **Vidi čija je igra:** igre koje ti posuđuje Steam obitelj sada se u biblioteci pojavljuju s vlasnikom. Tablica pokazuje tko koliko ima, dijeli i posuđuje te koje tvoje igre obitelj ne može igrati i zašto.
- **Idlanje posuđenih igara zadano je isključeno:** posuđena igra koja radi zauzima primjerak u obitelji. Kad je uključeno, program na miru ostavlja igre koje su drugi igrali u zadnjih 14 dana, osim ako je neki primjerak slobodan. Mogu se podesiti dani, primjerci, igre istodobno i članovi koje treba izostaviti, a postignuća imaju vlastiti prekidač (`family_*` u `config.json`).
- **Promijenjeno ponašanje:** instalirane posuđene igre prije su neprimjetno radile uz ostale. Sada čekaju dok to ne dopustiš. Ručno pokretanje pojedine igre uvijek radi.
- **Samo čita:** program nikoga ne poziva, nikoga ne uklanja i ništa ne odobrava. Treba Steam prijavu, a Steam ne kaže tko upravo igra. Dosad je isproban samo s oponašanim odgovorima, a ne s pravom obitelji.
- Postignuća i vrijeme igranja broje se tvojem računu, ne vlasnikovu. Ne diraj igre za više igrača sa zaštitom od varanja: zabrana zbog varanja pogađa i vlasnika.
- Primjerci se broje: ako obitelj ima više primjeraka nego što je drugih ljudi nedavno igralo, jedan je slobodan i igra smije raditi.

## Dok radi

- Popis pokazuje svaku igru sa *satima sada / ciljem*, preostalim vremenom i statusom (radi, čeka, gotovo).
- **Automatsko osvježavanje** (zadano svake 3 minute) ponovno učitava biblioteku, pa se novopreuzete igre automatski pridružuju.
- **Pripravnost:** kad je sve gotovo, program čeka nove igre umjesto da završi (`watch_for_new_games`).
- **Pauza dok igraš** (0.7.2): ako pokreneš pravu igru, idlanje pauzira i poslije se nastavlja.
- **Igranje na drugom uređaju** (1.5.2): Idlanje pauzira kad igra radi na tvojem Steam Decku, prijenosnom ili drugom računalu i nastavlja dvije minute nakon što je zatvoriš. Igre koje idla ovaj program nikad se ne broje, iako ih Steam također pokazuje kao „u igri”.
- **Desni klik** na igru: pokreni samo nju, preskoči, otvori stranicu trgovine, kopiraj AppID, postavi vlastitu cijenu.

## Spoticaljka: nadzor vremena igranja (1.9.4)

- **Primijeti sam:** svakih 10 minuta program pita Steam za vlastite sate. Javlja se kad se dva sata ništa ne doda iako igre rade, kad su pojedine igre izostavljene ili kad se program i Steam razlikuju za više od 3 sata. Poruka ide u zapisnik, na računalo i na telefon, a poslije slijedi i znak da je sve opet u redu.
- **Gotovo bez lažnih uzbuna:** Steam često javlja kasno. Zato se broji samo stvarno vrijeme rada, za alarm treba nekoliko provjera zaredom, pauza, računalo koje spava ili odgovori Steama koji nedostaju ponovno započinju čekanje, a program uči koliko Steam obično kasni.
- **Tvoj izbor:** sve se granice nalaze u postavkama pod „Spoticaljka”. Treba Steam Web API ključ; igre posuđene od obitelji ne mogu se provjeriti.

### Spoticaljka: koliko nedostaje, zašto i kako to popraviti (2.8.6)

- **Nema više „nešto nije u redu”:** spoticaljka navodi svaku pogođenu igru, sa satima u programu, satima na Steamu, razlikom između njih i vremenom otkad Steam više ne broji. Ispod stoji vjerojatni uzrok, na primjer prekid interneta sa svojim vremenima, na računalu i na telefonu.
- **Popravak jednim dodirom:** „Ponovno pokreni igru” završava igru, opet je pokreće i nadoknađuje vrijeme koje nedostaje. Uz „Popravi automatski” program to radi sam, najviše dvaput po igri; zatim kaže što još pomaže. Oboje se može isključiti, a stranica pokazuje što je popravljeno i broji li Steam opet.
- **Raniji alarm:** ažuriranje programa više ne započinje čekanje ispočetka. Za igru koja je već završila za alarm je dovoljno 30 minuta koje nedostaju umjesto tri sata. Oba su ograničenja u postavkama.

## Prekid interneta: nastavi raditi, usporedi poslije (2.5.1)

- **Ostaje mirno:** kad internet nestane, program to primijeti umjesto da se žali. Igre i postignuća rade dalje, čekaju samo Besplatni paketi. Jednom u minuti (podesivo, 1–60) gleda je li se internet vratio.
- **Popis za provjeru poslije:** čim je računalo opet na mreži, program sa Steamom uspoređuje jesu li vrijeme igranja i postignuća stigli i nadoknađuje što nedostaje. Mjeri umjesto da obećava: Valve navodi da se postignuća šalju naknadno, ali o vremenu igranja ne kaže ništa.
- **Obavijesna ploča na telefonu:** kad sljedeći put otvoriš telefonsku aplikaciju, jednom preko nje leži ploča: koliko dugo računala nije bilo, što je radilo dalje i što je stiglo. Poruka ti kaže kad se računalo vrati i kako je usporedba završila.
- **Lažnog alarma više nema:** tijekom prekida program je vlastitu probnu vezu smatrao igrom koju pokrećeš ti („Spacewar”) i svake minute ponovno pokretao drugu igru.

### Označi prekide interneta kao viđene, potraži ih kasnije i vidi sve IP adrese (2.8.5)

- **Označeno znači nestalo:** obavijest o prekidu ima gumb „Označi kao pročitano”. Nakon toga nestaje s pregleda, na računalu i na svakom telefonu. Prije je ostajala cijeli dan.
- **Povijest prekida:** računalo zapisuje kada interneta nije bilo, koliko dugo i je li poslije sve stiglo na Steam. Računalo i telefon to pokazuju pod „Internet i IP adrese”, s brojem, ukupnim vremenom i najduljim prekidom. Koliko se dugo čuva, broje li se kratki prekidi i zapisuje li se uopće, odlučuješ ti (*Postavke → Međuspremnik*).
- **Koji uređaj ima koju IP adresu:** ista stranica navodi adrese računala i tvojih telefona: kućna mreža, mobilna mreža, VPN i adresa koju vidi internet, s njezinom zemljom. Dodir kopira adresu. Adresa na internetu dolazi od Cloudflarea; to možeš isključiti.

## Zaštita

- **Zaštita povrata novca** (0.6.3): igre kupljene prije manje od 14 dana **i** igrane manje od 2 sata ostavljaju se na miru, pa te idlanje nikad ne stoji prava na povrat.
- **Popis izuzetaka:** igre sa zaštitom od varanja nikad se ne pokreću.
- Steam dopušta 32 igre istodobno po računu; program to nikad ne prelazi.

## Spavanje računala (2.7.9)

Računalo ne zaspi samo od sebe dok nešto radi. Kad je sve gotovo, na želju može otići na spavanje.

- **Nema više drijemanja:** dok rade vrijeme igranja, postignuća, besplatni paketi ili kolekcionarske kartice, računalo ne zaspi samo. Zaslon se i dalje smije ugasiti, a čim posao završi, računalo smije spavati kao inače. Na bateriji je to isključeno.
- **Broji se i prodaja (3.2.8):** dok se tvoj inventar stavlja na tržište, računalo ne odlazi na spavanje niti se samo gasi.
- **A zatim gašenje svjetla, na zahtjev:** kad je sve gotovo, računalo može spavati, hibernirati ili se isključiti. Zadano je isključeno (*Postavke → Spavanje računala*), a nakon jednog puta samo se opet isključi osim ako to želiš svaki put.
- **Ništa se ne gubi:** najprije nitko ne smije dirati miš i tipkovnicu 10 minuta, zatim prozor ispred svega odbrojava od 2 minute: odustani, kasnije ili sada. Nijedan program nikad se ne zatvara silom; ako nešto nije spremljeno, Windows pita, a računalo ostaje uključeno.
- **Obzirno:** čeka dok igraš, dok drugi program drži računalo budnim (film, preuzimanje) i po želji u određenim satima. Prolazi koje ručno zaustaviš ne broje se kao gotovi. I „Zaustavi sve” na telefonu to otkazuje.
- **Dobro je znati:** zatvaranje poklopca ili ručno odabrano spavanje uvijek radi. Na Linuxu isključivanje radi samo na GNOME-u i KDE-u jer druge radne površine najprije ne pitaju otvorene programe; macOS nema hibernaciju.

## Nevidljivo prijateljima (3.2.9)

- Dok se igre idlaju, Steam te prijateljima pokazuje kao offline. Poslije se vraća tvoj stari status. Na profilu se ništa ne mijenja: sati i nedavno igrane igre ondje ostaju vidljivi, kako dopuštaju tvoje postavke privatnosti.
- **Skriveno prije prve igre:** najprije se mijenja tvoj status, a igre slijede. Nakon zadnje igre vraća se stari status, čak i ako se program u međuvremenu srušio ili zatvorio.
- **Isključeno dok ne uključiš:** *Postavke → Nevidljivo prijateljima*. Biraš nevidljivo ili izvan mreže, status poslije, za koje načine i između kojih sati. Status koji promijeniš ručno ostaje.
- „Kao prije” radi samo ako Steam programu kaže tvoj status. Ako ne kaže, ništa se ne skriva i to piše u zapisniku. Stalni status radi uvijek.
- **I na Androidu i iPhoneu:** stranice za vrijeme igranja i postignuća pokazuju je li status skriven, a „Pokaži me sada” ili „Sakrij me ponovno” mijenja to za ovaj prolaz. Sve su postavke i na telefonu.
- Inače prva igra čeka najviše 12 sekundi i pokreće se čak i ako Steam ne surađuje. (*Pokreni igre tek kad me skrije*)

## Plaćene cijene (3.3.0)

- Čita tvoju povijest kupnji sa Steama, pa cijena po satu računa s onim što je stvarno plaćeno. Treba web-prijavu (sessionid i steamLoginSecure). Program samo čita: nikad ništa ne kupuje i ne vraća, a popis ostaje na ovom računalu.
- **Cijena po satu napokon računa s tvojim novcem:** odaberi „Što je stvarno plaćeno (povijest kupnji)” kao izvor cijene, pa cilj i statistika koriste ono što je plaćeno na rasprodaji umjesto pune cijene. Ako program ne prepozna neki naziv, jednom mu kažeš koja je to igra.
- Steam pokazuje samo zbroj košarice. Program ga dijeli i takve cijene označava kao procjenu (≈).
- **Povrati na oku:** Steam vraća novac za igru unutar 14 dana i s manje od 2 sata igranja. Popis pokazuje zadnji dan, a program javlja prije nego što prođe ili kad takva igra jako pojeftini. Odlučuješ i klikaš na Steamu ti.
- **I na Androidu i iPhoneu:** stranica „Plaćene cijene” u biblioteci pokazuje zbrojeve, kupnje i rokove, s pretragom i filtrima. Vide je samo administratorski telefoni ako na računalu ne odabereš drukčije, a telefon ništa ne čuva.

## Koliko idlanje stoji struje (3.0.9)

- **Jasan iznos umjesto osjećaja:** stranica statistike na računalu i stranica *Vrijeme igranja* na telefonu pokazuju koliko idlanje stoji danas, u 7 dana, ovaj mjesec, ovu godinu i ukupno. Broje se i već zabilježeni sati. Mnogo igara odjednom i dalje je jedno računalo, pa se njegova snaga računa samo jednom.
- **Procjena, i tako označena:** program ne može izmjeriti potrošnju. Počinje s tipičnim vrijednostima (60 W, 0,373 € po kWh) i to kaže dok ne upišeš svoje. Ako promijeniš vrijednost, prošlost se ponovno izračunava.
- **Ako je računalo ionako uključeno:** tada se računa samo nekoliko dodatnih vata idlanja, uvijek ili u sate i dane koje odabereš. Moguća je i druga cijena za noćnu tarifu te 30 valuta.

## Jedan gumb zaustavlja sve (1.9.7)

- **Zaustavi sve:** jednim klikom završava sav posao koji radi: igre, postignuća, besplatne pakete, kolekcionarske kartice, pretrage i preuzimanja. Program ostaje otvoren, a automatska pokretanja miruju dok nešto ne pokreneš ručno.
- **Zaustavi sve i zatvori:** sve uredno završava, sprema i zatim potpuno zatvara program, sa svime u pozadini. Za razliku od X-a, nikad se samo ne preseli kraj sata.
- **Tvoj izbor:** što se zaustavlja, pita li najprije, koliko dugo automatska pokretanja miruju i koliko vremena igre dobivaju za zatvaranje. Oba su gumba i u izborniku ikone kraj sata.

## 🏆 Lovac na ljestvice (1.9.5)

- **Ukupno vrijeme igranja s odbrojavanjem uživo:** stranica statistike zbraja sate cijele tvoje biblioteke, bez interneta, i u sekundu odbrojava do sljedećeg cilja: 10.000, 20.000, 50.000 … ili jedan svakih 2000 sati, kako želiš. Odbrojavanje se pomiče samo dok igre rade.
- **Tvoj stvarni tempo:** program mjeri koliko se sati na dan stvarno skupi umjesto da pretpostavlja 32 igre bez prestanka. Ako se tvoje ciljno vrijeme igranja dosegne prije sljedećeg cilja, to i kaže. Uz to dolazi titula, od „Novopečeni” do „Gospodar satova”.
- **Tvoje mjesto na Steam Ladderu (2.1.2):** s vlastitim ključem za Steam Ladder vidiš i svoje mjesto u svijetu, regiji i zemlji te koga i kada sljedećeg prestižeš. Bez ključa sve ostalo radi jednako. Ključ dolazi s tvojeg računa na steamladder.com, sprema se šifrirano i ne ide nikamo drugamo. Program sam pita svakih 10 minuta (podesivo, 3.0.0), češće samo gumbom, a uz brojeve stoji poveznica na steamladder.com.
- **Lovac na ljestvice: svako sljedeće mjesto, i daleko ispod prvih 100 (2.9.2):** Napredak svaki dan: program pri svakom pogledu pamti tvoje mjesto na Steam Ladderu. Uz zemlju, regiju i svijet vidiš koliko si mjesta bolje nego dan prije (ili prije tjedan, mjesec ili pri prvom pogledu). Sljedeća mjesta: tablica pokazuje mjesta odmah iznad tvojeg, koliko sati traže i otprilike kada stižeš onamo. Koraci, broj redaka i usporedba mogu se postaviti, sve do svakog pojedinog mjesta. Brojevi umjesto imena: Steam Ladder programu kaže samo imena najboljih 100. Sati za mjesta ispod najprije se procjenjuju, a nakon otprilike jednog dana prate tvoj stvarni uspon. Da bi se tvoje mjesto stvarno pomicalo, program prije pogleda traži od Steam Laddera da ponovno pročita tvoj profil, najviše svaka 4 sata; to se može isključiti.
- **Mala zabava kad tvoje ukupno vrijeme igranja dosegne cilj, na računalu i na telefonu (3.0.7):** 20.000 sati događa se samo jednom: kad tvoje ukupno vrijeme igranja dosegne cilj, računalo i telefonska aplikacija to kažu. Svaki se cilj slavi točno jednom, i nakon ponovnog pokretanja. Ako je dosegnut do 7 dana prije ovog ažuriranja, zabava se nadoknađuje. Ne smeta: mala poruka s gumbom „Prikaži sliku”, ništa više. Čeka dok igraš, a noću do jutra. Slika za dijeljenje: tvoji sati, dani bez prestanka, datum i broj igara, široko, kvadratno ili uspravno. Na računalu je spremiš ili kopiraš, na telefonu je dijeliš. Dok to ne učiniš, ostaje na tvojem uređaju. Svi dosegnuti ciljevi čuvaju se pod Dosegnuti ciljevi. Tvoji ciljevi: 20.000 sati samo je početak. Pod Postavke → Lovac na ljestvice → Slavlje kod cilja upiši ih koliko želiš, i s nazivima, ili slavi ciljeve odbrojavanja. Mogu se postaviti i konfeti, mirni sati, boje i što je na slici.
- **Steam Ladder ponovno pitan jednim dodirom, na telefonu i na računalu (3.0.0):** Gumb odmah uz brojke: „Ponovno pitaj Steam Ladder” na telefonu je pod Ukupno sati, a u prozoru na računalu ispod tvojih mjesta. Telefon to predaje računalu, ključ ostaje ondje. Zemlja, regija i svijet odjednom: svakih 10 minuta računalo učitava sva tri. Prebacuješ se među njima kod sljedećih mjesta, bez novog upita. Novi sati u stalna vremena: u 0, 4, 8, 12, 16 i 20 sati program traži od Steam Laddera da ponovno pročita tvoj profil. Ako odbije, program pokušava ponovno svake minute. Prvi put čeka sljedeće od tih vremena. Oba se razmaka mogu postaviti. Ograničenje na oku: na dnu vidiš koliko je od 1000 upita na sat ovaj program potrošio i otkad Steam Ladder može čitati nove sate. Program broji vlastite upite jer Steam Ladder to ne kaže. Nakon „too many requests” pauzira sat vremena.
- **Kalkulator sustizanja za ljestvicu vremena igranja pojedine igre (3.0.8):** Kada koga prestižeš: upiši sate drugih igrača, po želji nekoliko odjednom. Program pokazuje koliko traje i kojeg si dana ispred: ako stanu, ako nastave kao dosad i ako igra kod njih radi bez prestanka. Tvoji su vlastiti sati već ondje. Poveznica umjesto tipkanja: zalijepi poveznicu na javni Steam profil, pa računalo sate i tempo zadnja dva tjedna dobiva od samog Steama. Za upisane sate program izračunava tempo čim ih dan kasnije upišeš ponovno. Kaže i „nikad”: igra se broji najviše 24 sata na dan, pa se nikoga kod koga radi bez prestanka ne može sustići. Program te upozorava i kad bi tvoje ciljno vrijeme igranja zaustavilo igru prije toga. Gdje to pronaći: desni klik na igru na popisu vremena igranja → „Sustigni na ljestvici …” ili gumb „Kalkulator sustizanja” na stranici statistike. Telefon rezultat pokazuje na stranici igre. Program ne čita ljestvice pojedinih igara na steamladder.com; otvara ih poveznica.
- **Lovac na ljestvice: mjesta i sati na jednom popisu, a kartice s brojkama na vrhu (3.0.1):** Jedan popis umjesto dva: sljedeća mjesta i ciljevi u satima stoje na jednom popisu, poredani po satima. Svaki redak pokazuje mjesto i sate jedno uz drugo. Kod cilja poput 20.000 h vidiš i na koje mjesto vodi (≈ = procjena). Lakše čitanje po širini: svaki je drugi redak osjenčan, a redak ispod miša se ističe. Postavke → Lovac na ljestvice → Sjenčaj popis mjesta i etapa nudi retke, stupce, oboje ili ništa. Najprije pregled: kartice s naslovima, ukupnim vremenom igranja, vrijednošću računa i postignućima sada stoje iznad Lovca na ljestvice. To se može isključiti (Prikaži kartice s brojevima iznad Lovca na ljestvice). Bolja procjena: brz ili spor uspon više ne iskrivljuje mjesta blizu prvih 100, a svaki redak koristi tempo prikazan iznad popisa.

### Usporedba samo plaćenih igara, sati uživo na iPhoneu (2.4.9)

- **Dva zbroja jedan ispod drugog:** Lovac na ljestvice sada pokazuje tablicu s cijelom tvojom bibliotekom i samo s plaćenim igrama: sati, igre, što radi, tempo i sljedeći cilj. Oboje broji svake sekunde.
- **Jedan prekidač za sve:** naslov, odbrojavanje i tablica ciljeva prebacuju se između *Sve* i *Samo plaćene igre*. Broje li se igre koje se više ne prodaju kao plaćene, odlučuješ ti.
- **(2.7.3) Novi pogled na ukupno: „Steam broji”.** Izostavlja igre o kojima Steam još uči, na računalu i u telefonskim aplikacijama, s vlastitim odbrojavanjem i ciljevima. Na telefonu dodirni redak za promjenu.
- **(2.7.6) Ukupno vrijeme igranja s do 20 decimala:** od četvrte nadalje dijeli se na sate, minute, sekunde, milisekunde i tako sve do atosekundi. Broji uživo, na računalu i u telefonskim aplikacijama.
- **Iskreno o šali:** Steam broji samo minute, a program odande broji dalje. Njegov sat završava na nanosekundama. Tri koraka ispod toga čista su predstava, i postavka to kaže.
- **(2.8.4) Odbrojavanje bez pločica:** vrijeme do sljedećeg cilja sada piše kao ukupno vrijeme igranja, u jednom običnom retku: 3 dana · 21 h · 47 min · 49 s. Cijelo je područje zbijenije.
- **(2.8.4) Dva cilja odjednom:** uz sljedeći cilj drugo odbrojavanje teče do dalekoga, 100.000 sati ako ga ne promijeniš (*Postavke → Lovac na ljestvice → Drugi cilj pokraj njega, u satima*, 0 = isključeno). U uskom prozoru stoje jedno ispod drugoga.
- **(2.8.4) Ukupno u danima:** ispod ukupnog vremena igranja piše „= 730,4 dana ukupno”. To je isto vrijeme preračunato, ništa se ne zbraja. Po želji se dijeli na dane, sate, minute i sekunde ili isključuje (*Ispod ukupnog vremena igranja preračunaj u dane*).
- **iPhone aplikacija:** ukupni sati pokazuju dvije decimale i broje uživo, s istim prekidačem za plaćene igre.

## Procijenjeno vrijeme (kraj)

Program uči koliko brzo stvarno radi i kad je tvoje računalo obično uključeno. Kraj je pravi datum. Prijeđi mišem preko kartice s krajem i vidiš kako je izračunat.

**Ukupan kraj (svi načini)** (1.0.7): traka na vrhu pregleda spaja Besplatne pakete, Postignuća i Vrijeme igranja. Rade usporedno, pa je ukupno trenutak kad je gotov najsporiji način – *usko grlo* –, a ne zbroj. Preuzete se igre najprije otključavaju, a zatim idlaju; Postignuća i Vrijeme igranja dijele Steamova 32 mjesta. Kad ništa ne radi, pokazuje pretpregled koraka Besplatnih paketa koje označiš.
