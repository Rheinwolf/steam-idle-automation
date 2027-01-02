# Telefonski daljinski upravljač 📱

Upravljaj programom na računalu s telefona – bez oblaka, bez računa. Telefon razgovara izravno s tvojim računalom.

## Dva načina

| | Stranica u pregledniku | Aplikacija za telefon |
|---|---|---|
| Instaliraj | ništa – otvori stranicu i dodaj je na početni zaslon | Android `.apk` / iPhone `.ipa` iz izdanja |
| Više računala | ne | da |
| Obavijesti u pozadini | ograničeno | da |

## Uključivanje (računalo)

*Postavke → Telefonski daljinski upravljač* (2.8.9)

**1. Uključi**

Gledaj ovaj program i upravljaj njime s telefona. Tri koraka i gotovo.

**2. Gdje želiš koristiti telefon?**

- **Samo kod kuće:** Telefon i računalo su na istom Wi-Fiju. Ništa drugo ne treba postavljati.
- **Kod kuće i u pokretu:** Kod kuće sve i dalje ide preko tvojeg Wi-Fija. U pokretu se dodaje tvoj vlastiti besplatni Cloudflare sandučić. Telefon uparuješ samo jednom, a on sam prebacuje između toga dvoga.

## Uparivanje (telefon)

### Samo kod kuće

1. Telefon mora biti na istom Wi-Fiju kao ovo računalo.  
2. Otvori telefonsku aplikaciju, dodirni „Dodaj računalo” i skeniraj ovaj QR kod. Bez aplikacije: skeniraj ga kamerom i otvori poveznicu u pregledniku.  
3. Ako Windows pita za vatrozid, dopusti pristup.  
To se radi samo jednom po telefonu.  

### Kod kuće i u pokretu

1. Otvori telefonsku aplikaciju. Nije važno gdje si, mogu i mobilni podaci i VPN.  
2. Dodirni „Dodaj računalo” i skeniraj ovaj QR kod.  
Dovoljno je jednom po telefonu. Poslije se prebacuje sam: kod kuće tvoj Wi-Fi, u pokretu tvoj sandučić.  
Kod ne pokazuj nikome drugom jer pušta telefon unutra.  

## Instalacija aplikacije

- **Android:** preuzmi `SteamIdleAutomation-vX.Y.Z-Android.apk`, otvori ga i jednom dopusti instalaciju nepoznatih aplikacija. Ažuriranja se instaliraju preko stare verzije.
- **iPhone:** preuzmi `…-iOS-unsigned.ipa` i instaliraj ga [Sideloadlyjem](https://sideloadly.io/) i svojim besplatnim Apple ID-om. Apple takvim aplikacijama dopušta 7 dana rada; Sideloadly ih obnavlja dok radi na računalu.

## Što možeš

Pregled s napretkom i preostalim vremenom; pokretanje/zaustavljanje vremena igranja, postignuća i besplatnih paketa; popisi s pretragom; pokretanje pojedinih igara; promjena broja igara istodobno; čitanje zapisnika; obavijesti (cilj dosegnut, paketi dodani, prolaz gotov). Postignuća se pokreću tek nakon potvrde na telefonu.

**Alarm kad je računalo nedostupno:** ako računalo nije dostupno 30 minuta (15–240, postavlja se po računalu), telefon te obavještava jednom i ponovno kad se računalo vrati.

## Sigurnost

- **Zadano isključeno.**
- Svaki upit treba kod za uparivanje; 10 pogrešnih kodova zaključava tu adresu na minutu. *Novi kod* odspaja sve telefone.
- **Šifrirano (0.7.7):** HTTPS s certifikatom koji računalo samo izrađuje. QR kod nosi njegov otisak, pa aplikacija prihvaća samo *tvoje* računalo (vezanje) – nitko na istom Wi-Fiju ne može prisluškivati. Od verzije 0.8.2 certifikat izrađuje provjerena knjižnica `cryptography`/OpenSSL.
- **Novi certifikat:** nikad / pri svakom pokretanju (zadano) / svakih X dana ili tjedana. Upareni telefoni sami ga preuzimaju.
- Preglednik upozorava jednom po certifikatu (izrađen je kod kuće) – to je očekivano.

## Ostaje upareno (1.2.2)

- Kod za uparivanje, lozinka za uparivanje, Steam API ključ, ključ za IsThereAnyDeal i AI ključ spremaju se **šifrirano** u `config.json` (Windows DPAPI – može ih otvoriti samo tvoj Windows račun na ovom računalu). Vrijednosti starijih verzija u običnom tekstu šifriraju se pri prvom pokretanju. Nakon ponovnog pokretanja aplikacije ili računala telefon se jednostavno opet poveže.
- Telefonska aplikacija drži svoja uparivanja u sigurnoj pohrani telefona (Keystore / Keychain).
- **Nova IP adresa?** Aplikacija u kućnoj mreži pita za svoje računalo (oznakom izvedenom iz lozinke za uparivanje) i sama preuzima novu adresu. iPhone: ručno instalirane aplikacije ne smiju slati takvu pretragu – novu adresu upiši jednom.

## Jednokratni kodovi (1.2.2)

- Aplikacija više ne šalje stalni kod, nego **jednokratni kod od 8 znamenki** (TOTP, RFC 6238, HMAC-SHA256) koji se mijenja svakih 30 sekundi i izvodi se iz lozinke za uparivanje. Uhvaćen kod pola minute poslije ne vrijedi ništa.
- Novo uparivanje dobiva nasumičnu **lozinku od 128 znakova**. *🔑 Lozinka za jednokratne kodove …* izrađuje novu ili prima tvoju (16–128 vidljivih znakova). Njezina promjena odspaja sve telefone – ponovno skeniraj QR kod.
- Satovi telefona i računala smiju se malo razlikovati; aplikacija to sama ispravlja. Stranica u pregledniku i dalje koristi kod za uparivanje.

## Postavke aplikacije (1.2.2)

Ikona zupčanika u aplikaciji: **Početni zaslon** – automatski (ravno na računalo kad se prikazuje samo jedno), uvijek pregled, zadnje otvoreno računalo ili jedno određeno. **Prikazana računala** – sakrij računala koja ne koristiš; ostaju uparena.

## Telefonska aplikacija: ravno na glavno računalo (2.2.4)

- **Pregled se može isključiti:** kad je isključen, aplikacija se uvijek otvara s tvojim glavnim računalom, a strelice gore lijevo nema. Tvoja druga računala i „Dodaj računalo” tada su na kartici Postavke. To je na vrhu postavki aplikacije, pod *Početni zaslon*, a ondje se bira i glavno računalo.
- **Put se pokazuje:** ispod naziva računala sada vidiš kako je telefon spojen: kućna mreža, Tailscale ili Cloudflare.

## Telefonska aplikacija: ping i popis promjena (2.2.6)

- **Gumb za ping:** na pregledu, ispod kartica. Pritisni ga, pričekaj, i pojave se milisekunde za cijeli put od telefona do računala i natrag, zajedno s putem kojim je išao. Dodir na karticu pokazuje zadnja mjerenja, što se mjeri i opcije.
- **Popis promjena u aplikaciji:** dodirni verziju aplikacije u postavkama: svaka verzija, najnovija najprije, na tvojem jeziku, s pretragom i oznakama za verziju na telefonu i na računalu. Kopija ostaje na telefonu, pa se može čitati i bez interneta.

## Telefonska aplikacija: povijest pinga (2.3.3)

- **Čuva se svaki ping:** računalo svako mjerenje upisuje u svoju bazu međuspremnika, a telefon odande učitava povijest, za dan, tjedan ili sve. Novi telefon ili ponovno instalirana aplikacija odmah pokazuju stara mjerenja. Na računalu to možeš isključiti ili postaviti koliko se dugo pingovi čuvaju.
- **Dva smjera:** od telefona do računala mjeri telefon, od računala do telefona računalo. Oba su putovi tamo i natrag jer bi vrijeme u jednom smjeru trebalo dva sata koja se slažu u milisekundu.

## Telefonska aplikacija: zapisnik kao mali terminal (2.4.8)

- **Učitavanje kao u hakerskom filmu:** otvori *Zapisnik* i pravi zapisnik računala projuri redak po redak. Svaki je redak stanja izmjeren: put do računala, šifriranje, koliko je brzo računalo odgovorilo i koliko je redaka stiglo, kao broj i u postocima.
- **Ostaje uživo:** novi se redci na dnu pojavljuju sami. Pomakni se gore za čitanje na miru, a jedan te dodir vraća na najnoviji redak. Cijeli se zapisnik može kopirati. Nakon ponovnog pokretanja programa računalo pokazuje i zadnje retke od prije.
- **Nema više „praznog” greškom:** stranica je govorila „Zapisnik je prazan” i dok se još učitavao ili računalo nije odgovaralo. Sada kaže što se događa i zašto. Na iPhoneu pozadina opet ispunjava cijelu širinu.
- **Sve se može podesiti:** brzina (ili bez predstave), jednom po posjetu ili svaki put, zelena, jantarna, bijela ili boja aplikacije, broj redaka, veličina fonta i prelamanje redaka.

### Zapisnik na telefonu je uživo i dug koliko želiš (2.7.4)

- **U stvarnom vremenu:** novi redak stoji na telefonu u trenutku kad ga računalo zapiše, i u pokretu preko tvojeg sandučića kod Cloudflarea. Dosad su svakih nekoliko sekundi stizali cijeli paketi redaka.
- **Koliko redaka želiš:** odaberi 100, 200, 500, 1000, 2000, 5000 ili sve iz datoteke zapisnika, odmah na vrhu stranice zapisnika. Sve projuri, pa je i golema datoteka brzo na zaslonu.
- **Cijela datoteka zapisnika:** telefon sada pokazuje što računalo piše u svoju datoteku zapisnika, a ne samo retke u prozoru programa. Možeš se vratiti na staro, a možeš birati i uživo, svakih 3, 5 ili 15 sekundi ili samo ručno.
- **Što je potrebno:** računalo i telefonska aplikacija od ove verzije. Uz starije računalo stranica nove retke traži svake 3 sekunde.

### Zapisnik se pri učitavanju više ne prekida (2.8.3)

- **Sve stvarno stigne:** uz „Sve” zapisnik je mogao stati nakon nekoliko tisuća redaka jer je jedan jedini izgubljeni odgovor prekidao cijelo učitavanje. Na mobilnim podacima, preko VPN-a ili sandučića kod Cloudflarea to se lako dogodi. Sada aplikacija sama ponovno pita i nastavlja točno od istog retka, bez praznina i bez ponavljanja.
- **Prilagođava se vezi:** dijelovi rastu na brzoj vezi i smanjuju se na lošoj. Ako veze nema dulje, sve dosad učitano ostaje, a zapisnik nastavlja sam čim se vrati ili s „Nastavi učitavati”. Za to nova mora biti samo telefonska aplikacija.

## Reci računalu što da radi: glasovne naredbe u telefonskoj aplikaciji (3.1.1)

- **Reci ili upiši:** gumb mikrofona na pregledu otvara stranicu. Rade „Pokreni Portal 2”, „Zaustavi sve” i „12 igara istodobno”, a računalo pronalazi igru i ako je naziv razumljen samo napola.
- **Najprije prikazano, zatim izvršeno:** vidiš što se čulo i što bi računalo učinilo, a izvršava to tek tvoj dodir. Po želji se izvršava nakon 3 sekunde ili pita samo kad nije sigurno. Otključavanje postignuća uvijek traži vlastiti dodir.
- **Nema nove usluge, nema troškova:** sluša prepoznavanje govora telefona, a rečenicu razumije tvoje računalo, na 41 jezika. Aplikacija za Android nema pristup mikrofonu; iPhone pita jednom.
- **iPhone: i sa Siri i Prečacima:** „Naredba za GAMING-PC” pita za rečenicu, ponavlja što je razumjela i zatim to učini.

## Android aplikacija: iznova izgrađena iz temelja u izgledu Pixela (2.5.0)

- **Googleovi vlastiti građevni elementi:** Android aplikacija sada koristi Googleov najnoviji dizajn, Material 3 Expressive: boje tvoje pozadine, velike brojeve, pokretne valove napretka i prave naslovnice igara. Izgleda i kreće se kao aplikacije na Pixelu.
- **Sve je opet tu:** prenesene su sve stranice, poruke i postavke, a uz njih i ukupni sati uživo s dvije decimale te pločica za brze postavke. Preuzimanje se smanjuje s 58 MB na manje od 4 MB.
- **Upari još jednom:** instaliraj je preko stare aplikacije i ponovno skeniraj QR kod svojeg računala. Aplikacija te podsjeća. Na računalu se ništa ne mijenja. Android 17 još pita smije li aplikacija razgovarati s uređajima u tvojoj kućnoj mreži.
- **Dvije prave aplikacije:** obje telefonske aplikacije sada su napisane na jeziku svojeg telefona, zajedničkog Flutter koda više nema. Dodatna iPhone datoteka za iOS stariji od 17 zato završava s v2.4.9.

## Godišnji pregled sada je i na telefonu (2.7.7)

- **Osobni dosje tvojeg računala, za listanje prstom:** naslovnica, evidencija rada, smjene, dužnosti, nagrade i radna preporuka, s istim brojkama kao u programu na računalu. I ovdje pada pečat, a možeš ga i osjetiti.
- **Sa Steam Replayem:** Steamove vlastite brojke stoje uz brojke tvojeg računala. Steam pita računalo, pa tvoja prijava ostaje na računalu.
- **Gdje to pronaći:** na stranici „Biblioteka” cijele godine, a oko Nove godine odmah na prvoj stranici telefonske aplikacije. Možeš pogledati i ranije godine.
- **Ovdje vrijedi što odabereš na računalu:** preuzimaju se skriveni nazivi, ozbiljna preporuka i stranica sa Steam Replayem. Računalo i telefonska aplikacija trebaju ovu ili noviju verziju.

## Ploča s podacima nakon prekida interneta (2.5.1)

- **Obavijesna ploča na telefonu:** kad sljedeći put otvoriš telefonsku aplikaciju, jednom preko nje leži ploča: koliko dugo računala nije bilo, što je radilo dalje i što je stiglo. Poruka ti kaže kad se računalo vrati i kako je usporedba završila.

### Označi prekide interneta kao viđene, potraži ih kasnije i vidi sve IP adrese (2.8.5)

- **Označeno znači nestalo:** obavijest o prekidu ima gumb „Označi kao pročitano”. Nakon toga nestaje s pregleda, na računalu i na svakom telefonu. Prije je ostajala cijeli dan.
- **Povijest prekida:** računalo zapisuje kada interneta nije bilo, koliko dugo i je li poslije sve stiglo na Steam. Računalo i telefon to pokazuju pod „Internet i IP adrese”, s brojem, ukupnim vremenom i najduljim prekidom. Koliko se dugo čuva, broje li se kratki prekidi i zapisuje li se uopće, odlučuješ ti (*Postavke → Međuspremnik*).
- **Koji uređaj ima koju IP adresu:** ista stranica navodi adrese računala i tvojih telefona: kućna mreža, mobilna mreža, VPN i adresa koju vidi internet, s njezinom zemljom. Dodir kopira adresu. Adresa na internetu dolazi od Cloudflarea; to možeš isključiti.
- **Cloudflare ostaje Cloudflare:** telefonska aplikacija ponekad je govorila „Kućna mreža” iako je bila spojena preko Cloudflarea. „Još nepoznato” uzimala je kao „kod kuće”. Sada pokazuje put kojim je zadnji odgovor stvarno stigao i ništa dok odgovora nema.

### Spoticaljka: koliko nedostaje, zašto i kako to popraviti (2.8.6)

- **Nema više „nešto nije u redu”:** spoticaljka navodi svaku pogođenu igru, sa satima u programu, satima na Steamu, razlikom između njih i vremenom otkad Steam više ne broji. Ispod stoji vjerojatni uzrok, na primjer prekid interneta sa svojim vremenima, na računalu i na telefonu.
- **Popravak jednim dodirom:** „Ponovno pokreni igru” završava igru, opet je pokreće i nadoknađuje vrijeme koje nedostaje. Uz „Popravi automatski” program to radi sam, najviše dvaput po igri; zatim kaže što još pomaže. Oboje se može isključiti, a stranica pokazuje što je popravljeno i broji li Steam opet.
- **Raniji alarm:** ažuriranje programa više ne započinje čekanje ispočetka. Za igru koja je već završila za alarm je dovoljno 30 minuta koje nedostaju umjesto tri sata. Oba su ograničenja u postavkama.

## Android aplikacija ažurira se sama (2.5.2)

- **Ažurira se sama (Android):** aplikacija na GitHubu traži novu verziju, preuzima je i instalira. Jednom joj dopusti instaliranje aplikacija; od Androida 12 nakon toga više ne pita. Stariji telefoni svaki put pokažu Androidovo pitanje. Gumb za trenutačno ažuriranje je na vrhu stranice „Što je novo”.
- **Kako ti odgovara:** instaliraj sam, preuzmi i pitaj, samo javi ili isključeno. Pod „Napredno”: koliko često traži, samo na Wi-Fiju, kada smije instalirati, samo dok se puni.
- **Provjereno prije instalacije:** aplikacija uspoređuje kontrolni zbroj datoteke s onim na GitHubu, a njezin potpis s vlastitim. Datoteka koja se ne podudara briše se.
- **iPhone:** Apple ne dopušta da se aplikacija instalirana s računala sama zamijeni. Aplikacija kaže kad postoji nova verzija i vodi do datoteke.

## Android aplikacija: natrag na stariju verziju i novi naziv (2.7.5)

- **Natrag na stariju verziju:** otvori stariju verziju u popisu promjena Android aplikacije i dodirni „Vrati na …”. Upozorenje kaže što može poći po zlu i što gubiš. „Nastavi” ostaje zaključano 10 sekundi. Aplikacija provjerava datoteku s GitHuba prije nego što je upotrijebi.
- **Od v2.7.5 sve ostaje:** te se verzije međusobno zamjenjuju u oba smjera, s tvojim uparenim računalima, postavkama i porukama. Aplikacija najprije zapiše tvoje postavke i pri povratku dopuni ono što je stara verzija izbacila.
- **Starije od v2.7.5:** Android to dopušta tek nakon deinstalacije, a ona briše uparena računala, postavke i poruke na telefonu. Aplikacija provjerenu datoteku stavlja u „Preuzimanja” i pokazuje preostala tri koraka. Na računalu se ništa ne mijenja.
- **Automatska ažuriranja poslije:** prema zadanim postavkama aplikacija samo javlja o novim verzijama, da se ne bi opet sama popela naviše. To biraš pod *Postavke aplikacije → Ažuriranja aplikacije → Napredno*.
- **Novo ime:** telefonska aplikacija sada se na Androidu i iPhoneu zove *SIA: Remote Control*, a ispod ikone kratko *SIA Remote*. SIA znači Steam Idle Automation. Tvoja uparena računala ostaju. Na iPhoneu puta natrag nema jer Apple to ne dopušta.

## Android: widget za početni zaslon (3.1.0)

- **Tvoje računalo na početnom zaslonu:** widget pokazuje napredak, preostalo vrijeme i igre koje rade s naslovnicama koje se pune bojom što su bliže cilju. Prilagođava se svojoj veličini, od uske trake do cijelog popisa. Dodir otvara odgovarajuću stranicu ili igru, jedan gumb ponovno pita, drugi pokreće ili zaustavlja. Widget postignuća može samo zaustaviti jer aplikacija pita prije nego što ijedno otključa.
- **Svaki widget s vlastitim postavkama:** koje računalo, vrijeme igranja, postignuća, besplatni paketi ili sve na prvi pogled, svijetlo ili tamno, prozirnost, veličina teksta, broj i redoslijed igara i još mnogo toga. Dodaj ga u postavkama aplikacije ili držanjem praznog mjesta na početnom zaslonu; od Androida 12 drži widget da ga promijeniš.
- **Nježno prema bateriji, i izvan kuće:** pita svakih 30 minuta (podesivo ili samo na dodir), pauzira kad je baterija slaba i radi i preko tvojeg sandučića kod Cloudflarea. Dok je aplikacija otvorena ili „Javi odmah” uključeno, jednostavno sluša. Ako računalo nije dostupno, zadnje brojke ostaju sa svojim vremenom. U demu pokazuje samo izmišljeno računalo.
- **Android: „Prikaži slike igara” može se isključiti:** tada ni aplikacija ni widget ne učitavaju slike sa Steama. Pravila privatnosti već su obećavala ovaj prekidač, ali dosad ga je imala samo iPhone aplikacija.

## iPhone: widget sustiže Android (3.1.3)

- **Velika verzija, preostalo vrijeme i gumbi:** widget sada postoji i kao velik, a na iPadu i kao vrlo velik, s popisom igara koje rade i čije se naslovnice pune bojom. Pokazuje preostalo vrijeme. Jedan gumb ponovno pita, drugi pokreće ili zaustavlja, oba bez otvaranja aplikacije. Postignuća se ondje mogu samo zaustaviti jer aplikacija pita prije nego što ijedno otključa.
- **Svaki widget s vlastitim postavkama:** drži ga i odaberi „Uredi widget”. Koje računalo, koje područje ili sve na prvi pogled, svijetlo ili tamno, boja, veličina teksta, broj i redoslijed igara, koliko često pita i još mnogo toga.
- **Sam pita računalo:** svakih 30 minuta ako ne odabereš drukčije, i preko tvojeg sandučića kod Cloudflarea. U načinu niske potrošnje pauzira. Ako računalo nije dostupno, zadnje brojke ostaju sa svojim vremenom.
- **Prazan widget kaže zašto:** dodir vodi na novu stranicu u aplikaciji s razlogom, uputama i pregledom. Datoteka za iPhone sada navodi ladicu koju dijele aplikacija i widgeti, pa je AltStore i SideStore mogu postaviti. Sa Sideloadlyjem i besplatnim Apple ID-om widget će vjerojatno i dalje ostati prazan.

## Postavke telefona u novom redoslijedu, od početka svugdje jednakom (3.1.5)

- **Sve postavke računala na jednom mjestu:** na samom dnu stranice računala u telefonskoj aplikaciji sada je stavka „Sve postavke računala”. Sadrži i stranicu dizajna računala, a odande rade i mnogi gumbi, na primjer nova provjera ili probna poruka. Što radi samo na računalu, poput unosa ključeva, prijave i brisanja, ondje je navedeno imenom umjesto da jednostavno nedostaje.
- **Svugdje iste postavke, uključeno od početka:** odmah iznad biraš dijeli li se što i što. Tvoje računalo i njegovi telefoni sada se sami usklađuju. Telefon to kaže jednom, a jedan dodir to poništava i vraća njegove vlastite postavke. Tko je već prije rekao ne, ostaje na miru.
- **Novi prekidač na računalu:** „Uključi telefone u sinkronizaciju” u postavkama telefonskog daljinskog upravljača, uključen od početka. Telefoni koji ne smiju mijenjati postavke izostavljaju se.
- **I dalje se nikad ne dijeli:** dizajn, boje i sve tajno. Ono čime bi telefon mogao zaključati sebe i dalje se mijenja samo na računalu.

## Android i iPhone aplikacije na istoj razini (3.1.4)

- **Android, bez otvaranja aplikacije:** napredak uživo može se ograničiti na vrijeme igranja, postignuća ili besplatne pakete, jednim gumbom zaustavlja sve i pokazuje odbrojavanje do sljedeće igre koja završava. Dugi pritisak na ikonu aplikacije nudi stanje, vrijeme igranja, besplatne pakete i zaustavljanje.
- **Android, u aplikaciji:** pokreni i zaustavi igru izravno s popisa, podijeli njezinu stranicu trgovine, filtriraj njezina postignuća i vidi kada je koje otključano. Nove postavke: koliko se često brojke osvježavaju, pitanje prije zaustavljanja, vibracija i skriveni pregled u izmjenjivaču aplikacija (Android 13 i noviji).
- **iPhone:** popisi se sami učitavaju dalje kad dođeš do kraja. Ako iOS blokira kameru ili obavijesti, aplikacija to sada kaže i vodi do prave postavke umjesto crne slike ili ničega.
- **U korak:** ove postavke sada putuju između Androida i iPhonea, uključujući i koje sate ljestvica broji. Boje i dizajn ostaju odvojeni na svakom uređaju. Što dopušta samo jedan sustav, ostaje ondje, na primjer samostalno ažuriranje na Androidu.

## Gumb Spremi umjesto trenutačne promjene svega (3.1.6)

- **Gumb Spremi:** postavke koje iznova slažu popis igara koje rade (minute po igri, cilj, redoslijed, izuzeci i drugo) sada čekaju dok ne pritisneš „Spremi”. Spremanje zaustavlja sve igre i ponovno ih pokreće s novim postavkama. Vrijeme koje su odradile se broji.
- **Android i iPhone:** iste postavke ondje imaju isti gumb. Više promjena ide na računalo zajedno.

## Usporedi postignuća (3.2.6)

- **I na Androidu i iPhoneu:** „Usporedi postignuća” na stranici statistike aplikacije i na stranici svake igre: ljestvica, jedan prijatelj i svako postignuće igre s datumom. Na računalu odlučuješ koji telefoni to smiju vidjeti (`remote_friend_achievements`): kao za sate, svi, oni s „Upravljanje”, samo administratorski telefoni ili nijedan. Putem je šifrirano, a telefon ništa od toga ne sprema.

## Cijela telefonska aplikacija u stvarnom vremenu (3.7.1)

- **Što se dogodi na računalu, odmah je na telefonu:** svaka stranica koja pokazuje nešto s tvojeg računala prati ga sama, do jednom u sekundi. To vrijedi za pregled, popise, statistiku, preuzimanja i sve ostale. Dosad je svaka stranica ponovno pitala svakih nekoliko sekundi.
- **Putuje samo ono što se promijenilo:** računalo čeka dok nešto ne bude drukčije i zatim šalje samo taj dio. Dok se ništa ne događa, ne šalje se gotovo ništa.
- **Besplatno i u pokretu:** preko tvojeg sandučića kod Cloudflarea aplikacija sada drži jednu otvorenu vezu dok je gledaš. Cloudflare dvadeset poruka na njoj broji kao jedan upit. I računalo broji: nakon mnogo sati u jednom danu šalje rjeđe, svakih 5, a kasnije svakih 30 sekundi, da besplatno ograničenje potraje.
- **Još jednom postavi sandučić:** otvorena veza treba njegovu novu verziju. Računalo ti to kaže, traje nekoliko klikova i nijedan telefon ne treba ponovno uparivati. Do tada aplikacija u pokretu pita svakih nekoliko sekundi, kao i prije.
- **Android i iPhone:** obje aplikacije to mogu. U postavkama aplikacije „Ažuriranje u stvarnom vremenu” nudi „Uvijek”, „Samo na izravnom putu” i „Isključeno”. Na pravom iPhoneu još nije isprobano.

## Večer igranja s tvojim Steam prijateljima (3.6.7)

- **Na Androidu i iPhoneu:** iste skupine, filtri i ždrijeb, i u demu. Na računalu odlučuješ koji telefoni to smiju vidjeti (`remote_night`): kao za sate, svi, oni s „Upravljanje”, samo administratorski telefoni ili nijedan. Imena putuju šifrirano, a telefon ništa od toga ne sprema.
- Imena tvojih prijatelja i koje igre imaju tada idu s ovog računala na telefon, uvijek šifriranom vezom. Steam oboje ionako pokazuje svima, a telefon ništa od toga ne sprema.

## Usporedi vrijeme igranja s prijateljima i na telefonu (3.2.1)

- **Android i iPhone:** usporedba s tvojim Steam prijateljima sada se otvara sa stranice statistike aplikacije: tvoje mjesto, tko je odmah iznad i ispod tebe, svi redom i svaka igra uz prijatelja koji ju je najviše igrao. Svi sati ili zadnja dva tjedna, s pretragom.
- **Jedan prijatelj:** dodirni ime da vidiš svaku igru koju oboje imate jednu uz drugu, sve ili samo one u kojima jedno od vas vodi. „Pročitaj ponovno” iznova pita Steam, preko računala.
- **Imena ostaju u tvojim rukama:** idu samo na uparene telefone i samo šifriranom vezom, a telefon ništa od toga ne sprema. Koji ih telefoni smiju vidjeti, postavlja se na računalu: svi, oni s „Upravljanje”, samo administratorski telefoni ili nijedan (`remote_friends`).

## Oba vremena na telefonu: za igre koje imaš sada i sa svim besplatnim paketima (3.7.2)

- **Poluvrijeme, ispričano pošteno:** dok besplatni paketi rade, stranica vremena igranja na telefonu pokazuje dva vremena, svako sa svojim postotkom, jednako za Android i iPhone: dok ne budu gotove igre koje imaš sada i dok ne bude gotovo sve što besplatni paketi još donose. Ispod piše koliko paketa još dolazi i kada bi sve trebalo završiti. Prikazuje to i stranica u pregledniku.
- **Jedna procjena za sve:** aplikacija za računalo, telefoni i stranica u pregledniku sada računaju s istim brojevima. Dosad telefoni nisu znali da besplatni paketi stalno dodaju igre ni da postignuća vremenu igranja uzimaju mjesta.

## Steam prijava telefonom opet radi, s upozorenjem prije isteka (3.7.3)

- **Steam želi vidjeti vlastitim očima:** Steam aplikacija više ne prihvaća poveznicu za prijavu koju otvori druga aplikacija, nego ustraje na skeniranju. Zato računalo sada prikazuje QR kod velik ispred svega, a telefonska aplikacija vodi do Steamova skenera, jednako na Androidu i iPhoneu. Ako je Steam aplikacija na drugom uređaju, telefon može sam prikazati kod.
- **Upozorenje prije nego što se svjetla ugase:** ako se prijava više ne može sama obnoviti, na primjer nakon novih Windowsa, računalo i telefon to kažu dok još radi, s brojem preostalih sati. Dosad je jednostavno stala dan kasnije. Oboje se može isključiti.

## Vrijeme igranja slaže se od blokova, na vlastitoj stranici (3.1.7)

- **Blokovi umjesto dugog popisa postavki:** što radi, koliko dugo i kojim redom, sada se postavlja na samoj stranici vremena igranja. Plan se sastoji od blokova koji idu jedan za drugim, na primjer: najprije plaćene igre do 36 do 384 sata, zatim svaka besplatna igra do 10 sati. Možeš čuvati više planova i prebacivati se među njima.
- **Android i iPhone:** isti se blokovi otvaraju sa stranice vremena igranja u aplikaciji.

## Čuvar kartica (3.3.1)

- **I na Androidu i iPhoneu:** stranica kolekcionarskih kartica kaže kada je računalo zadnji put gledalo, kada gleda opet i zašto čeka. I sve su postavke ondje.

## Pazi na svoje modove iz Radionice i sačuvaj ih (3.5.9)

- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrima, i u demu. Odande možeš pokrenuti novu provjeru ili kopiranje; datoteke uvijek ostaju na računalu, a mape se nikad ne šalju.
- Telefoni vide modove s njihovim stanjem i veličinom, nikad mapu ovog računala. Kopije uvijek završavaju na računalu. Skrivene igre ostaju skrivene.

## Programi koji počinju i završavaju s tvojim igrama (3.5.8)

- **Na Androidu i iPhoneu:** vidiš koji su programi otvoreni i što se zadnje dogodilo, i u demu, a svaki možeš uključiti ili isključiti. Telefon ne može ni dodati ni pokrenuti program i nikad ne vidi datoteku ni mapu.
- Telefon vidi nazive programa, jesu li otvoreni i što se zadnje dogodilo, nikad datoteku ni mapu. Telefoni koji smiju upravljati mogu program uključiti ili isključiti. Ne mogu ga ni dodati ni pokrenuti.

## Tvoje igre iz drugih trgovina, uspoređene sa Steamom (3.5.6)

- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrima, i u demu. Mape se nikad ne šalju, skrivene igre ostaju vani, a ti odlučuješ koji ga telefoni smiju vidjeti.
- Telefon dobiva nazive, trgovine, je li igra instalirana, tvoje sate i podudaranje sa Steamom. Mapu nikad ne dobiva. Skrivene igre ostaju vani.

## Vlastite bilješke, ocjene i stanja za svaku igru (3.5.5)

- **Na Androidu i iPhoneu:** čitaj, piši, ocjenjuj i prikvači s kauča, i u demu. Ako je bilješka u međuvremenu promijenjena na računalu, ništa se ne prepisuje, nego ti se to kaže. Telefon ne čuva kopiju, a ti odlučuješ koji telefoni smiju vidjeti bilješke.
- Telefon dobiva sve što pišeš, tvoje ocjene, stanja i sate, uvijek šifrirano. Ništa od toga ne zadržava. Telefoni koji smiju upravljati mogu i pisati. Skrivene igre ostaju vani.

## Pogledaj spremljene igre u svojem Steam Cloudu i kopiraj ih na računalo (3.5.3)

- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrom, i u demu, te gumb kojim računalo kopira jednu igru ili sve. Kopije uvijek završavaju na računalu, a telefon ne vidi nazive datoteka.
- Telefoni vide igre s brojem i veličinom njihovih datoteka, nikad nazive datoteka ni sadržaj. Kopije uvijek idu na računalo. Skrivene igre ostaju izvan toga.

## Koliko ljudi upravo sada igra tvoje igre (3.5.2)

- **Na Androidu i iPhoneu:** isti popis s pretragom i filtrom, i u demu. Skrivene igre ostaju vani.
- Telefon dobiva nazive tvojih igara, koliko ih ljudi igra i tvoje vlastite sate. Skrivene igre ostaju vani.

## Pogledaj, promijeni i vrati opcije pokretanja svih svojih igara (3.5.0)

- **Na Androidu i iPhoneu, samo za čitanje:** opcija pokretanja može pokrenuti bilo koji program, pa ih nijedan telefon ne može mijenjati. Lozinke i ključevi u njima zacrnjuju se prije nego što ih računalo pošalje.
- Samo za čitanje: opcije pokretanja mogu pokrenuti bilo koji program, zato se mijenjaju samo na računalu. Lozinke i ključevi u njima su zacrnjeni, skrivene igre ostaju vani.

## Pogledaj koji DLC-ovi tvojim igrama nedostaju i koliko stoje (3.4.9)

- **I na Androidu i iPhoneu:** stranica „DLC-ovi tvojih igara” u biblioteci pokazuje iste popise. Telefon ništa od toga ne sprema.
- Telefon dobiva nazive i cijene DLC-ova koji nedostaju te koliko DLC-ova imaš za svaku igru. Skrivene igre ostaju izvan toga.

## Pogledaj koje se od tvojih igara više ne mogu kupiti (3.4.7)

- **I na Androidu i iPhoneu:** stranica „Više se ne prodaje” u biblioteci pokazuje isti popis. Telefon ništa od toga ne sprema.
- Telefon dobiva nazive tih igara, otkad ih nema i tvoje sate u njima, na želju i one s popisa želja. Skrivene igre ostaju vani.

## Steamova preuzimanja na prvi pogled (3.4.6)

- **I na Androidu i iPhoneu:** stranica „Steamova preuzimanja” u biblioteci pokazuje isto. Telefon koji smije upravljati može idlanju reći da napravi mjesta ili nastavi. Telefon ništa od toga ne sprema.
- Telefon dobiva nazive i veličine onoga što Steam preuzima i što je preuzeo, brzinu i podatak pravi li idlanje mjesta. Bez mapa. Telefon koji smije upravljati može pustiti idlanje da napravi mjesta ili da se nastavi.

## Odradi svoju gomilu srama (3.4.4)

- **I na Androidu i iPhoneu:** stranica „Gomila srama” u biblioteci pokazuje iste popise. Telefon koji smije upravljati može i postaviti stanje igre. Telefon ništa od toga ne sprema.
- Telefon dobiva nazive tvojih igara s njihovim stanjem, tvoje vlastite sate, vrijeme prelaska i kada se zadnji put stvarno igralo. Može i postaviti stanje igre.

## Ormar s trofejima s tvojim najrjeđim postignućima (3.4.3)

- **I na Androidu i iPhoneu:** stranica „Ormar s trofejima” u biblioteci pokazuje iste popise i prekidač. Telefon ništa od toga ne sprema.
- Telefon dobiva nazive tvojih najrjeđih postignuća s njihovim igrama, bodove i zbrojeve. Skrivene igre ostaju vani.

## Dnevnik onoga što je stvarno igrano (3.4.1)

- **I na Androidu i iPhoneu:** stranica „Dnevnik igranja” u biblioteci pokazuje iste popise. Telefon ništa od toga ne čuva i ne može ništa izbrisati.
- Telefon dobiva podatke o tome kada se koja igra igrala i koliko dugo te stvarne sate tvoje biblioteke. S telefona se ništa ne može promijeniti ni izbrisati.

## Koje igre mogu otići kad je disk pun (3.4.0)

- **I na Androidu i iPhoneu:** stranica „Oslobodi prostor” u biblioteci pokazuje svaki disk i isti popis. Telefoni koji smiju upravljati računalom mogu zaštititi igru. S telefona se ništa ne može deinstalirati.
- Telefon dobiva kratki naziv svakog diska, njegov slobodan prostor te za svaku igru naziv, veličinu, vlastite sate, zadnje igranje i starost sigurnosne kopije spremljenih igara. Bez mapa. S telefona se ništa ne može deinstalirati.

## Snimke zaslona koje se same kopiraju u tvoju mapu (3.3.8)

- **I na Androidu i iPhoneu:** stranica „Snimke zaslona” u biblioteci pokazuje koliko slika ima svaka igra i koliko ih ima kopiju. Telefoni koji smiju upravljati računalom mogu dati kopirati nove. Mali pregledi na telefonu isključeni su dok ih ne dopustiš na računalu jer snimke zaslona mogu pokazivati razgovore ili imena.
- Na te telefone idu samo nazivi igara, brojevi, datumi i veličine. Telefon koji smije upravljati može i pokrenuti kopiranje novih slika.
- Isključeno dok to ne uključiš, jer snimke zaslona mogu pokazivati razgovore ili imena. Šalje se samo Steamov mali pretpregled, širok oko 200 piksela, šifriranom vezom i samo kad u aplikaciji otvoriš igru. Telefon ga ne sprema.

## Steam provjera primijeti kad Steam nešto promijeni (3.3.7)

- **I na Androidu i iPhoneu:** stranica „Steam provjera” u biblioteci pokazuje svaki redak, najprije one koje treba pogledati. Telefoni koji smiju upravljati računalom mogu pokrenuti provjeru. Na računalu biraš koji je telefoni vide.
- Stranica samo pokazuje koji su odgovori očekivani, nikad što u njima piše.

## Tvoja Steam razina i najjeftiniji put naviše (3.3.5)

- **I na Androidu i iPhoneu:** stranica „Steam razina” u biblioteci pokazuje razinu, cilj i popis. Telefoni koji smiju upravljati računalom mogu dati da ponovno pita Steam i traži jeftinije skupove. Na računalu biraš koji je telefoni vide.
- Na te telefone idu tvoja razina, tvoj XP i značke najjeftinijeg puta. Telefon koji smije upravljati može i zatražiti da računalo ponovno pita Steam.

## Spremljene igre koje se same kopiraju (3.3.4)

- **I na Androidu i iPhoneu:** stranica „Spremljene igre” u biblioteci pokazuje koje igre imaju kopije, otkad su i koliko su velike. Telefoni koji smiju upravljati računalom ondje mogu pokrenuti kopiranje. Nijedna datoteka nikad ne ide na telefon, a kopije se vraćaju samo na računalu.
- Na te telefone idu samo nazivi igara te datum i veličina kopija, nikad datoteka. Telefon koji smije upravljati može i pokrenuti izradu kopije.

## Željene cijene za tvoj popis želja (3.3.3)

- **I na Androidu i iPhoneu:** stranica „Popis želja i alarm za ponude” u biblioteci pokazuje cijene, najniže cijene i kraj ponude, s pretragom i filtrima. Telefoni koji smiju upravljati računalom ondje mogu postaviti željene cijene. Na računalu biraš koji telefoni vide popis, a telefon ništa ne čuva.
- Popis, njegove cijene i tvoje želje tada idu s ovog računala na te telefone, samo šifriranom vezom. Za promjenu želje treba telefon koji smije upravljati.

## Kupi kartice koje nedostaju (3.2.7)

- **I na Androidu i iPhoneu:** „Kupi kartice koje nedostaju” u statistici i na stranici kolekcionarskih kartica. Računa računalo, a telefon otvara Steamovu stranicu u svojem pregledniku, gdje je potrebna prijava.
- Na Steamu provjeri cijene i tamo pritisni gumb. Steam postavlja naloge za kupnju i treba dovoljno novca u tvojem Steam novčaniku. Kupljene kartice ne mogu se tjedan dana prodati ni zamijeniti. Nalozi za kupnju koji su još otvoreni ovdje se ne broje.
- **Sve, a ne samo prvih deset:** računalo sada malo-pomalo učitava cijene svih odgovarajućih skupova, bio telefon otvoren ili ne. Pita dovoljno polako za Steam, pa dugačak popis traje nekoliko sati, a nakon ponovnog pokretanja nastavlja gdje je stalo. (3.9.8)
- **Stara cijena ostaje vidljiva, s datumom:** prije je nakon šest sati nestajala i vraćala se kao „cijena nepoznata”. Košarica se i dalje nikad ne puni starim cijenama; računalo najprije ponovno pita Steam. (3.9.8)
- **Vidiš dokle je stiglo:** računalo i telefon pokazuju, na primjer, „120 od 507” i kažu zašto cijena još nedostaje. (3.9.8)
- **Dovrši što si započeo:** popis sada pokazuje samo ono što još nedostaje za sljedeću značku svakog skupa, pa od 22 kartice po skupu ostane pregršt. Broj do odabrane razine značke udaljen je jedan dodir. (4.0.1)
- **Poredaj po svome:** najmanje kartica koje nedostaju, najjeftinije, najviše igrano ili po nazivu, sada i na telefonu. (4.0.1)
- **Što donosi:** stranica kaže koliko znački i otprilike koliko novca treba za sljedeću Steam razinu te koliko XP-a daju svi otvoreni skupovi zajedno. Potpuni skupovi i kartice koje se još mogu dobiti besplatno broje se zasebno. (4.0.1)

## Nevidljivo prijateljima (3.2.9)

- **I na Androidu i iPhoneu:** stranice za vrijeme igranja i postignuća pokazuju je li status skriven, a „Pokaži me sada” ili „Sakrij me ponovno” mijenja to za ovaj prolaz. Sve su postavke i na telefonu.
- Dok se igre idlaju, Steam te prijateljima pokazuje kao offline. Poslije se vraća tvoj stari status. Na profilu se ništa ne mijenja: sati i nedavno igrane igre ondje ostaju vidljivi, kako dopuštaju tvoje postavke privatnosti.

## Plaćene cijene (3.3.0)

- **I na Androidu i iPhoneu:** stranica „Plaćene cijene” u biblioteci pokazuje zbrojeve, kupnje i rokove, s pretragom i filtrima. Vide je samo administratorski telefoni ako na računalu ne odabereš drukčije, a telefon ništa ne čuva.
- Što je kupljeno i koliko je tada stajalo ide s ovog računala na te telefone, samo šifriranom vezom. Podaci o plaćanju se ne čitaju i ne šalju.

## Prodaj cijeli inventar vlastitim tempom (3.2.5)

- **Android i iPhone:** dok računalo prodaje, početna stranica pokazuje isto, s pauzom, zaustavljanjem i tempom. Telefon nikad ne pokreće prodaju i nikad je ne potvrđuje.
- **Da Steam Guard stigne:** po želji nakon određenog broja predmeta napravi dulju stanku, čekaj dok je previše ponuda još nepotvrđeno i odaberi redoslijed (kao na popisu, najskuplje ili najjeftinije najprije, igra po igra). Potvrda ostaje na tebi, u Steam aplikaciji.

## Sakrij pojedine igre na svakom popisu (3.2.2)

- **Android i iPhone:** dodirni igru, zatim „Sakrij igru”. Stranica *Popisi* pokazuje koliko ih je skriveno i vraća jednu ili sve.
- **I dalje radi:** skrivena igra i dalje idla i broji se u zbrojevima. To je razlika od popisa izuzetaka, koji igru zaustavlja, ali je i dalje pokazuje.

## Android aplikacija: isprobaj je bez računala (2.9.0)

- **Demo:** *Isprobaj demo* na praznoj početnoj stranici (ili na dnu postavki aplikacije) otvara izmišljeno računalo s izmišljenim igrama. Svaka se stranica može otvoriti i koristiti, ništa se ne šalje. iPhone aplikacija to ima već neko vrijeme.
- **Što aplikacija radi, na jednom mjestu:** na dnu postavki aplikacije sada piše čemu aplikacija služi, što o tome kažu Steamova pravila, a ondje su i pravila privatnosti i izvorni kod.
- **Spremno za Google Play:** svako izdanje sada sadrži i datoteku za trgovinu (`Google-Play.aab`). Aplikacija u njoj nema vlastito ažuriranje jer to ondje radi Google Play. Aplikacija s GitHuba i dalje se ažurira sama.
- **U demu vidiš samo demo:** dok je otvoren, obavijesti, stalna poruka, pločica i widgeti govore samo o izmišljenom računalu. Tvoje pravo računalo i dalje idla, ali telefon o njemu ne javlja. Kad izađeš iz dema, sve se samo vraća, a vrijeme u demu ne broji se kao prekid. Ako demo ostaviš otvoren i odložiš telefon, tvoje se računalo opet javlja nakon otprilike sat vremena. (2.9.9)
- **Android: „Napredak uživo” gasi se odmah:** napredak u statusnoj traci znao je ostati do četiri minute nakon isključivanja jer je telefon još čekao odgovor računala. Sada nestaje odmah i ne vraća se, ni kad obavijesti isključiš i opet uključiš. Mala tiha poruka pripada opciji „Javi odmah”; Android je zahtijeva dok je veza otvorena. (2.9.9)

## Upravljaj telefonima: svaki telefon s vlastitim ključem i pravima (2.5.7)

- **Svaki telefon za sebe:** *Postavke → Telefonski daljinski upravljač* navodi sve uparene telefone s nazivom, uređajem, kada su zadnji put viđeni i kojim putem. Svaki se može zasebno preimenovati i odjaviti, ostali ostaju upareni.
- **Prava:** Samo gledanje, Upravljanje ili Administrator za svaki telefon. Ostalima smije upravljati samo administratorski telefon. Računalo provjerava prava pri svakom pojedinom upitu; aplikacija samo skriva što nije dopušteno.
- **Odjavljen znači vani, i u pokretu:** svaki telefon sada ima vlastiti ključ za računalo i za sandučić kod Cloudflarea. Dosad novi kod nije zatvarao sandučić starim telefonima. Računalo te moli da stariji sandučić još jednom postaviš; telefoni od toga ništa ne primjećuju.
- **Bez ponovnog uparivanja:** već upareni telefoni nastavljaju kao prije i s novom aplikacijom sami dohvaćaju svoj ključ. Odjavljeni telefon to ljubazno kaže i nudi ponovno uparivanje.
- **I bez prozora:** `steam-idle phones` radi isto u naredbenom retku, a administratorski telefon u telefonskoj aplikaciji.

## Postavke programa na telefonu (2.9.8)

- **Gotovo svaki prekidač, broj i izbor programa na računalu sada je na telefonu:** pod *Postavke → Postavke programa*, s istim stranicama kao u prozoru. Što promijeniš, na računalu vrijedi odmah, kod kuće i u pokretu.
- **Pronađi umjesto pomicanja:** jedna pretraga prolazi kroz sve stranice. Svaka postavka pokazuje što radi i što se preporučuje, a jedan dodir vraća preporuku.
- **Ti odlučuješ tko smije:** telefoni sa „Samo gledanje” samo gledaju. *Telefoni s pravom „Upravljanje” smiju mijenjati postavke programa* može se isključiti. Stranice o pristupu, prijavama i drugim uslugama uvijek trebaju administratorski telefon.
- **I dalje samo na računalu:** tablice, prijave, gumbi, dizajn i nekoliko stvari koje bi te mogle zaključati vani. Lozinke i ključevi nikad ne putuju, telefon vidi samo je li koji spremljen. Više slijedi korak po korak.

## Naziv ovog uređaja (2.7.3)

- **Nema više bezimenog „iPhonea”:** računalo sada samo pokazuje točan model, na primjer „iPhone 17 Pro”. Već upareni telefoni to jave kad sljedeći put dođu do računala, nitko se ne mora ponovno uparivati.
- **Naziv iz iPhone postavki:** Apple ga skriva od aplikacija. Aplikacija Prečaci smije ga pročitati i predati: *Postavke → Naziv ovog uređaja* u telefonskoj aplikaciji pokazuje četiri koraka. Uz automatizaciju ostaje sam ažuran.
- **Ili vlastiti naziv:** na istom mjestu možeš ga upisati ili uvijek prikazivati model. Naziv zadan na računalu ima prednost.

### Android telefoni pokazuju svoj model (2.8.7)

- **„Galaxy S24 Ultra” umjesto „SM-S928B”:** na popisu telefona Android telefon sada se sam pojavljuje pod nazivom modela pod kojim se prodaje. Aplikacija nosi više od 12.000 telefona i tableta s Googleova javnog popisa uređaja, ništa se ne traži na internetu.
- **Ti odlučuješ:** *Postavke aplikacije → Naziv ovog uređaja* nude model (preporučeno), naziv iz Android postavki ili vlastiti. Naziv zadan na računalu ima prednost.
- **Proizvođač ispred, ako želiš:** novi prekidač pretvara „Pixel 8” u „Google Pixel 8” i „iPhone 17 Pro” u „Apple iPhone 17 Pro”. Postoji na Androidu i iPhoneu, a u početku je isključen.
- **Bez ponovnog uparivanja:** već upareni telefoni to jave kad sljedeći put dođu do računala. Odsad javljaju i novi naziv ili novu verziju Androida.
- **iPhone: prekidač za proizvođača na vidljivom mjestu:** „Prikaži proizvođača ispred modela” sada je izravno u *Postavkama aplikacije*, a ne samo iza „Naziv ovog uređaja”. Kad se telefon predstavlja vlastitim nazivom, prekidač kaže da trenutačno ništa ne mijenja. To kaže i Android. (2.9.3)

## Messenger između računala i telefona, šifriran s kraja na kraj (2.5.8)

- **Pišite jedni drugima:** nova stranica *Messenger* šalje poruke s računala na telefon i natrag. Uz više telefona postoje pojedinačni razgovori i grupe, i od telefona do telefona. Kod kuće preko Wi-Fija, u pokretu preko tvojeg vlastitog sandučića kod Cloudflarea.
- **Šifrirano s kraja na kraj:** uređaj koji šalje pečati svaku poruku, a otvoriti je mogu samo oni koji primaju. Ne mogu je pročitati ni Cloudflare ni, između dva telefona, računalo u sredini. Stari se ključevi redovito bacaju, a odjavljeni telefon više ne dobiva nove poruke.
- **Strogo povjerljivo:** prekrij poruke dok ih netko ne dodirne, daj im da se unište nakon čitanja, usporedi sigurnosni broj od 60 znamenki ili uništi sve jednim gumbom.
- **Ti odlučuješ:** što obavijest odaje, vide li drugi da je nešto pročitano, koliko dugo poruke ostaju i koliko se često mijenjaju ključevi. U aplikaciji „Što je zaštićeno” kaže što je sigurno, a što nije.

**Što je zaštićeno**

- Svaka se poruka zapečati na uređaju koji je šalje i otvara se samo na onima koji je primaju (HPKE s X25519 i AES-256, potpisano s Ed25519). Ne može je pročitati ni Cloudflare, a između dvaju telefona ni računalo u sredini.
- Računalo vidi tko kome piše i kada, te otprilike koliko. Cloudflare vidi samo da nešto prolazi.
- Ključevi pisama redovito se mijenjaju i bacaju. Ono što netko danas snimi nekoliko se tjedana kasnije više ne može otvoriti, čak ni ukradenim uređajem.
- Nije zaštićeno: otključan ili zaražen uređaj, snimke zaslona, netko tko ti gleda preko ramena. Dok ne usporediš sigurnosni broj, prvi ključ prihvaća se na povjerenje. Buduća kvantna računala mogla bi otvoriti snimljena pisma.
- S istim postavkama na svim uređajima oni koji sudjeluju javljaju jedni drugima svoje postavke, zapečaćene kao i svaka poruka. Nitko ne sudjeluje bez pristanka na samom uređaju. Tko sudjeluje, može mijenjati postavke i drugima, na primjer kada se brišu stare poruke.
- Nijedan vanjski stručnjak nije provjerio ovaj Messenger. Za prave kodove za lansiranje i dalje koristi crveni telefon.

**Messenger: iste postavke na svim uređajima (2.9.5)**

- **Jedan prekidač, i svi se uređaji slažu:** uključi „Iste postavke na svim uređajima” u postavkama messengera. Promijeni nešto na jednom uređaju, na primjer koliko dugo poruke ostaju, i mijenja se na računalu i na svakom telefonu koji sudjeluje, jednako za pojedinačne i grupne razgovore.
- **Pita jednom, a zatim nikad više:** svaki drugi uređaj jednom pokaže pitanje i ondje se ništa ne mijenja dok ne kažeš da. Nakon toga ide samo, i u pokretu. Uređaj koji je bio isključen nadoknađuje kad se sljedeći put spoji na mrežu.
- **I grupe:** grupu možeš preimenovati i mijenjati tko je u njoj sa svakog uređaja koji sudjeluje, a ne samo s onog koji ju je napravio.
- **Ti odlučuješ što se dijeli:** pod „Što ovaj uređaj dijeli s ostalima” svaki uređaj može pojedine postavke zadržati za sebe ili u svakom trenutku opet izaći. Postavke putuju zapečaćene kao i svaka poruka. Svi uređaji trebaju ovu verziju.

**Iste postavke na svim uređajima, ne samo u messengeru (2.9.7)**

- **Jedna promjena, i vrijedi svugdje:** „Iste postavke na svim uređajima” sada ima vlastitu stranicu u postavkama računala i telefona. Osim messengera obuhvaća i o čemu dobivaš obavijesti, zapisnik, ping, popis promjena, ažuriranja, put do računala i drugo. Računalo sudjeluje postavkama koje ima zajedničke s telefonima.
- **Što ostaje na svakom uređaju:** dizajn, boje, veličine teksta, prijave, ključevi i mape nikad se ne dijele. Pod „Dijeli se iz ostalih postavki” svaki uređaj može izostaviti i cijele teme.
- **Već uključeno?** Tada svaki uređaj još jednom pita smiju li se priključiti i ostale postavke. Dok ne kažeš da, dijeli se samo messenger. Svi uređaji trebaju ovu verziju.

## Aplikacija za iPhone s Liquid Glassom (1.4.2)

- Od verzije 1.4.2 aplikacija za iPhone je izvorna (SwiftUI). Na **iOS-u 26** crta se Appleovim stilom *Liquid Glass*, na iOS-u 17–18 mliječnim staklom. `…-iOS-unsigned.ipa` instaliraj Sideloadlyjem kao i prije – uparena računala ostaju.
- **Postavke → Dizajn** biraju izgled (automatski, Liquid Glass, mliječno staklo, pune kartice), prozirno ili obično staklo, boju isticanja, pozadinu (polarna svjetlost, prijelaz boja, naslovnica igre, jednobojno), tamno/svijetlo i vibraciju. **Napredno** otvara zaobljenost kutova, razmake, stapanje, traku kartica i traku stanja (iOS 26), naslovnice, prsten ili traku, razmak osvježavanja, veličinu zapisnika i *Pitaj prije zaustavljanja*. Preporučene su vrijednosti označene.
- Ikona aplikacije prati početni zaslon: svijetla, tamna, obojena, a na iOS-u 26 prozirno ili obojeno staklo. iPhonei stariji od iOS-a 17 mogu koristiti klasičnu Flutter verziju (`…-iOS-Flutter-classic.ipa` u ZIP-u sa svim datotekama verzije v2.4.9, zadnja takva).

## iPhone aplikacija sa svakom pojedinosti i novim dizajnom (2.0.5)

- **Svaka se kartica otvara:** vrijeme igranja, postignuća, besplatni paketi, biblioteka, ukupno sati, spoticaljka i Steam događanja sada imaju vlastitu stranicu. Ima je i svaka igra, s cijenom, vremenom prelaska, ProtonDB-om i svojim postignućima. Tajna ostaju prekrivena dok ih ne dodirneš. Android aplikacija ima iste stranice.
- **Nov izgled za iOS 27:** naslovnice se odozdo pune bojom dok cilj nije dosegnut, velike brojke na prvi pogled kažu što se događa, a kartice i gumbi su Liquid Glass. Stariji iPhonei od iOS-a 17 dobivaju mutno staklo.
- **I izvan aplikacije:** Live Activity na zaključanom zaslonu i u Dynamic Islandu, widgeti, prekidači u Kontrolnom centru, Siri i Prečaci te vibracija. Sve se može isključiti ili podesiti u postavkama.
- **Iskrena napomena:** kad se instalira putem Sideloadlyja, widgeti će vjerojatno umjesto brojki pokazivati samo napomenu jer nepotpisanoj datoteci nedostaje Appleovo dopuštenje za zajedničku mapu. Dodaci su dosad radili samo u Appleovu simulatoru, a ne na pravom iPhoneu.

## iPhone aplikacija: ime, demo i AltStore (2.0.6)

- **Novo ime na iPhoneu:** aplikacija se sada zove *Idle Remote*. Nije službeni Valveov proizvod. Program na računalu i Android aplikacija zadržavaju svoja imena, a tvoja uparena računala ostaju.
- **Isprobaj je bez računala:** *Isprobaj demo* na početnom zaslonu ili pod *O aplikaciji* otvara svaku stranicu s izmišljenim računalom i izmišljenim igrama. Natpis to kaže, ništa ne ide na Steam, a jedna se sekunda broji kao jedna minuta.
- **TestFlight i AltStore PAL su pripremljeni, ali još nisu otvoreni.** Trebaju plaćeni Apple račun i Appleovu provjeru svake verzije. Dotad instaliraj putem Sideloadlyja kao i prije. AltStore PAL dostupan je samo u EU-u, Japanu i Brazilu.

## Obavijesti – izravno iz telefonske aplikacije (2.3.7)

- **Android: odmah, bez druge aplikacije:** telefonska aplikacija drži vlastitu vezu s računalom, kod kuće izravno, a u pokretu preko tvojeg sandučića. Android za to pokazuje malu tihu poruku koju možeš sakriti. Ti biraš što se javlja.
- **iPhone: pripremljeno, nije dovršeno:** pravi push treba plaćeni Apple račun za razvojne programere i ključ u tvojem vlastitom sandučiću kod Cloudflarea. Dotad iOS odlučuje kada aplikacija smije pogledati, pa poruka može kasniti.
- **Gumb za probu:** na računalu i u telefonskoj aplikaciji. Aplikacija ntfy ostaje kao drugi put, ali više nije potrebna.
- **Ako koristiš sandučić:** postavi ga još jednom na računalu, pa poruke i u pokretu stižu odmah. Telefoni ostaju upareni.

**Telefonska aplikacija javlja ti nove verzije (4.0.2)**

- **Telefon se javi kad izađe nova verzija:** poruka navodi verziju i u jednom retku kaže što je novo, na jeziku aplikacije. Dodir otvara popis promjena.
- **Bez nove poplave:** prva verzija javlja se odmah, a sve što slijedi u roku od šest sati dolazi zajedno u jednoj poruci. Može i jednom dnevno ili svaka zasebno, ili uopće ne.
- **Android i iPhone:** mogu to obje aplikacije. Bez Appleova pusha iOS odlučuje kada iPhone smije pogledati, pa poruka ondje može stići satima kasnije. Aplikacija to kaže pokraj prekidača.
- **Verziju pronalazi računalo:** program za računalo prosljeđuje je čim su datoteke gotove, čak i ako se upravo sam ažurirao. Za to mora biti uključeno njegovo vlastito traženje ažuriranja.

**Obavijesti: jedna poruka umjesto 29 i urednije postavke (2.9.6)**

- **Jedna poruka umjesto 29:** novi besplatni paketi i gotove igre skupljaju se i stižu zajedno, na primjer „Stigli su novi besplatni paketi: 29 💸”, s prvim nazivima ispod. Sada se broje i paketi koje program sam dodaje čim se pojave.
- **Najprije što, zatim kada:** stranica obavijesti u telefonskoj aplikaciji sada ovim redom pita o čemu želiš čuti i kada: čim se sve smiri, u stalnom razmaku, jednom dnevno ili odmah. „Kada” vrijedi za sve telefone ovog računala i može se promijeniti na telefonu i na računalu.
- **Za ljubitelje spama:** svaki paket kao zasebna poruka i dalje postoji, kao „Odmah, svaka pojedinačno (mnogo poruka)”. Samo više nije zadano.
- **ntfy se preselio u pozadinu:** dodatna aplikacija je sklopljena i bolje objašnjena. Na Androidu nikome ne treba, telefonska aplikacija javlja sama. Pomaže samo na iPhoneu ako poruke moraju stići odmah.

## Push na telefon (1.8.8)

Stiže na telefon i kad je aplikacija za telefon zatvorena ili nisi kod kuće. Poruke pokazuje besplatna aplikacija ntfy. Prolaze kroz njezin poslužitelj, koji ih može čitati i vidi internetsku adresu ovog računala.

1. Na telefon instaliraj besplatnu aplikaciju ntfy (App Store ili Google Play).
2. Ondje dodirni + i upiši naziv kanala koji je naveden ispod.
3. Pošalji test.

- **Kako to radi:** Apple ne dopušta push za aplikacije instalirane putem Sideloadlyja, pa poruke prima besplatna aplikacija *ntfy* (iPhone i Android). Uključi to, jednom upiši privatni kanal u ntfy i pošalji probu.
- **Alarm kad računalo utihne:** ako se računalo zamrzne ili ostane bez struje ili interneta, telefon zvoni nakon 30 minuta (podesivo). Alarm spreman čeka na poslužitelju, a računalo ga odgađa dokle god živi.
- **I s telefona:** telefonske aplikacije imaju novi odjeljak koji uključuje push, pokazuje i kopira kanal te šalje probu.
- **Ti odlučuješ:** zadano je isključeno jer poruke prolaze kroz poslužitelj ntfy. Mogu se postaviti i što se javlja, mirni sati, skupljanje, važnost, dnevno ograničenje, vlastiti poslužitelj i drugo, i u načinu poslužitelja bez prozora.
- ntfy.sh dopušta ograničen broj poruka po internetskoj adresi i danu. Iza VPN-a dijeliš ih s nepoznatima. S besplatnim ntfy računom i njegovim tokenom imaš vlastitu količinu.

## Jutarnji izvještaj (1.9.6)

Kratka poruka svako jutro: koliko je sati stiglo od zadnjeg izvještaja, nove besplatne igre, postignuća i greške. Ono što na telefon ide preko tuđeg push poslužitelja sadrži samo brojke, osim ako ondje dopustiš nazive igara.

- **Svako jutro na tvojem telefonu:** koliko je sati skupljeno od zadnjeg izvještaja i za koje igre, nove besplatne igre, postignuća, pogreške i što upravo radi. Izvještaj stiže u telefonsku aplikaciju, a i preko ntfyja ako su push poruke uključene.
- **Ništa se ne broji dvaput:** program pamti sliku tvoje biblioteke i uspoređuje je sljedećeg jutra. Zaustavljanja, pauze i ažuriranja u međuvremenu ništa ne mijenjaju.
- **Iz tvojeg doma odlazi malo:** što prolazi kroz poslužitelj ntfy, sadrži samo brojeve. Nazivi igara onamo idu samo ako to ručno uključiš.
- **Ti odlučuješ:** vrijeme i dane, što je u njemu, koliko naziva, koliko kasno još smije stići ako je računalo bilo isključeno, bez poruke kad se ništa nije dogodilo. Gumb pokazuje izvještaj u svakom trenutku.

## Steam prijava telefonom (2.0.3)

Kad Besplatni paketi trebaju novu prijavu, pokreće je jedan dodir u aplikaciji na telefonu. Računalo pokazuje QR kod, skeniraš ga službenom Steam aplikacijom i ondje odobriš. Nijedna lozinka ne prolazi kroz ovaj program. Treba šifrirani telefonski daljinski upravljač.

- **Pokreni na telefonu, skeniraj na računalu:** kad Steam prijava istekne, telefonska aplikacija pokazuje koje računalo pita. Jedan dodir i to računalo pokazuje QR kod, a ti ga skeniraš i odobriš u službenoj Steam aplikaciji, pa Besplatni paketi nastavljaju gdje su stali.
- **Tvoja lozinka ostaje kod Steama:** nikad ne prolazi kroz ovaj program. Poveznica putuje samo šifriranom vezom do tvojeg telefona, nikad preko ntfyja i nikad u zapisnik. Odobri samo ako upravo ti dodiruješ gumb.
- **Obnavlja se sama:** računalo odobrenu prijavu čuva šifriranu s AES-256 i obnavlja je bez preglednika. To možeš isključiti, a postaviti možeš i poruku na telefon, vrijeme čekanja i naziv koji Steam pokazuje.
- **Iskrena napomena:** traženje poveznice od Steama isprobano je stvarno. Sve nakon odobrenja dosad je isprobano samo sa simuliranim Steamom.

## Steam Deck (1.9.2)

Dodatak za [Decky Loader](https://decky.xyz/) pokazuje stanje idlanja u načinu igranja. Deck samo gleda i daje naredbe; samo idlanje i dalje se odvija na računalu.

1. **Nabavi Decky:** instaliraj Decky Loader u načinu radne površine, ako ga još nemaš.
2. **Učitaj dodatak:** i dalje u načinu radne površine iz izdanja preuzmi `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Ne raspakiravaj ga.
3. **Instaliraj:** natrag u načinu igranja pritisni tipku **…** → Decky (ikona utikača) → zupčanik. Pod *General* uključi *Developer mode*, zatim odaberi *Developer → Install Plugin from ZIP File → Browse*.
4. **Upari:** na računalu uključi Telefonski daljinski upravljač. U dodatku odaberi *Pretraži kućnu mrežu* ili upiši adresu, usporedi otisak s onim na računalu i upiši kod od 8 znakova.

- **Pokazuje:** vrijeme igranja, postignuća i besplatne pakete s napretkom i preostalim vremenom, igre koje sada rade i zašto je nešto pauzirano. Točka na ikoni to pokazuje na prvi pogled: zeleno = radi, žuto = čeka, sivo = isključeno, crveno = računalo nedostupno.
- **Poruke:** cilj dosegnut, sve završeno, paketi dodani, zaustavljeno; više pod *Postavke*, dodatne opcije pod *Napredno*.
- **Sigurnost:** isto šifriranje, provjera certifikata i jednokratni kodovi kao u telefonskoj aplikaciji. Uparivanje se na Decku sprema u datoteku koju može čitati samo korisnik Decka; sama datoteka nije šifrirana. *Novi kod* ili nova lozinka na računalu isključuju izgubljeni Deck.
- **Ažuriranja:** Decky sam ne ažurira dodatke iz ZIP datoteke. Novi ZIP instaliraj na isti način; uparivanje ostaje.
- **Iskreno:** dosad isprobano bez pravog Steam Decka. Iznenađenja su najvjerojatnija kod fokusa kontrolera, tipkovnice na zaslonu i stanja mirovanja.

## U pokretu

### Telefonski daljinski upravljač u pokretu (bez VPN-a) (2.1.6)

Do ovog računala dolaziš s bilo kojeg mjesta. Telefon i računalo sastaju se kod sandučića na tvojem besplatnom Cloudflare računu. Cloudflare samo nosi zapečaćena pisma: šifrirana su, a ključ imaju samo ovo računalo i tvoji upareni telefoni.

1. Na Cloudflareu izradi besplatan račun (ili koristi onaj koji imaš).
2. Otvori stranicu tokena. Sve je već ispunjeno: „Continue to summary”, zatim „Create Token” i kopiraj ga.
3. Zalijepi ga ovdje i postavi. Program token koristi jednom i ne čuva ga.
4. Zatim upari telefon QR kodom. Jednom je dovoljno, za kod kuće i u pokretu.

- **Dođi do računala odasvud:** telefon i računalo sastaju se kod malog sandučića na tvojem vlastitom besplatnom Cloudflare računu. Postavi ga jednom s nekoliko klikova u Postavkama, skupina Telefonski daljinski upravljač. Telefonske aplikacije put nauče same kad ih sljedeći put otvoriš kod kuće, bez novog QR koda. Kod kuće i dalje razgovaraju s računalom izravno.
- **Nitko ne čita:** svaka je poruka zapečaćena s AES-256 prije nego što napusti računalo ili telefon. Cloudflare nosi samo zatvorene omotnice. Na tvojem se usmjerivaču ne otvara nijedan port, a ti odlučuješ smije li telefon u pokretu upravljati, prijavljivati se na Steam i vidjeti zapisnik ili samo gledati.
- **Isprobano na pravom iPhoneu:** put preko Cloudflarea radi na mobilnim podacima, čak i kad su računalo i telefon svaki u svojem VPN-u (Proton VPN). VPN smije ostati uključen, na oba uređaja.
- **Jedna kartica umjesto dvije:** Wi-Fi kod kuće i Cloudflare u pokretu sada stoje zajedno, s jednostavnijim objašnjenjima. Kad je sandučić postavljen, njegovi koraci za postavljanje nestaju.
- **Adresa ostaje:** adresa u QR kodu se pamti. Druga se koristi tek kad je potvrdiš. To ne utječe na već uparene telefone.
- **Kojim putem ide?** Kartica pokazuje je li tvoj telefon upravo spojen preko Wi-Fija, Tailscalea ili Cloudflarea ili kada je zadnji put bio ondje. U sva tri prozora na računalu.
- Ovo se obično ostavlja kako jest. Druga adresa potrebna je samo za Tailscale ili drugu mrežu, a program pita prije promjene. Cloudflarea nema na ovom popisu jer telefon taj put nalazi sam. (2.2.3)

### Uparivanje telefona s bilo kojeg mjesta (2.7.2)

- **Kućna mreža nije potrebna:** *Postavke → Telefonski daljinski upravljač → Kod kuće i u pokretu* pokazuje QR kod. Skeniraj ga telefonskom aplikacijom, preko mobilnih podataka, na drugom Wi-Fiju ili uz uključen VPN. Dosad je telefon jednom morao biti na istom Wi-Fiju.
- **Pozivnica, a ne glavni ključ:** QR kod pušta jedan telefon, 10 minuta, i ne može ništa drugo. Oba se broja mogu postaviti. Zajednički kod za uparivanje nije u njemu. Telefon odmah dobiva vlastiti ključ, pa mu možeš dati prava i odjaviti ga kao svaki drugi.
- **VPN dobiva svoje ime:** kad računalo ne odgovara, a VPN je uključen, telefonska aplikacija to sada kaže i savjetuje što pomaže, umjesto samo „nije dostupno”.
- **Što je potrebno:** sandučić na tvojem vlastitom Cloudflare računu. Računalo ti kaže ako je tvoj prestar i treba ga još jednom postaviti.

### Jedan telefon može dovesti drugi (2.8.8)

- **Nitko ne mora biti kraj računala:** telefon koji je administrator pokazuje QR kod pod *Upravljaj telefonima → Upari drugi telefon*. Drugi ga telefon skenira ili ga pošalješ kao poveznicu. Radi odasvud, preko tvojeg vlastitog sandučića kod Cloudflarea.
- **Ti odlučuješ što novi smije:** samo gledanje ili upravljanje, koliko dugo QR kod vrijedi i koliko telefona pušta unutra. Nikad ne stvara administratora; to činiš poslije na popisu. Ako telefon koji poziva izgubi administratorska prava, njegov QR kod odmah prestaje vrijediti.
- **Što je potrebno:** ova verzija na računalu i na administratorskom telefonu te sandučić. Novi telefon treba verziju 2.7.2 ili noviju.

### Popis telefona: koliko je staro sigurnosno ažuriranje Androida? (2.9.4)

- **Stvarna starost Android telefona:** Pixeli uvijek kažu samo „Android 17”, i nakon velikih ažuriranja. Popis uparenih telefona na računalu sada pokazuje i datum sigurnosnog ažuriranja. Telefonska aplikacija šalje ga samo tvojem računalu, i ponovno nakon svakog ažuriranja.
- **Telefoni koji kasne upadaju u oči:** ako je ažuriranje starije od 90 dana, pokraj njega se pojavljuje ⚠. Broj dana možeš postaviti („Označi sigurnosna ažuriranja starija od toliko dana”) ili datum isključiti („Prikaži datum sigurnosnog ažuriranja za Android telefone”), oboje pod *Telefonski daljinski upravljač → Napredno*. Ovu verziju treba i aplikacija na telefonu.

### Drugi način: Tailscale (VPN)

Instaliraj [Tailscale](https://tailscale.com/) na računalo i telefon i koristi adresu označenu s *Tailscale* (100.x.x.x). Na usmjerivaču ne otvaraj nijedan port.

**Proton VPN i slični ovdje ne pomažu:** vode telefon na internet, a ne do tvojih uređaja, a Android istodobno pokreće samo jedan VPN. Tailscale (besplatan za privatnu upotrebu) povezuje tvoje uređaje izravno i šifrirano.

Za razvojne programere: API je opisan u [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Mala zabava kad tvoje ukupno vrijeme igranja dosegne cilj, na računalu i na telefonu (3.0.7)

- **20.000 sati događa se samo jednom:** kad tvoje ukupno vrijeme igranja dosegne cilj, računalo i telefonska aplikacija to kažu. Svaki se cilj slavi točno jednom, i nakon ponovnog pokretanja. Ako je dosegnut do 7 dana prije ovog ažuriranja, zabava se nadoknađuje.
- **Ne smeta:** mala poruka s gumbom „Prikaži sliku”, ništa više. Čeka dok igraš, a noću do jutra.
- **Slika za dijeljenje:** tvoji sati, dani bez prestanka, datum i broj igara, široko, kvadratno ili uspravno. Na računalu je spremiš ili kopiraš, na telefonu je dijeliš. Dok to ne učiniš, ostaje na tvojem uređaju. Svi dosegnuti ciljevi čuvaju se pod *Dosegnuti ciljevi*.
