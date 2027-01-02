# Postignuća 🏆

> Postignuća su **zadano isključena**. Otključavanje je tvoja odluka – mnogi igrači to smatraju varanjem na vlastitom profilu, a neke igre na to reagiraju.

## Načini

- **Samo postignuća:** program prolazi kroz igre s postignućima i otključava ih bez idlanja vremena (sesija od 5 sekundi po igri).
- **Pregled postignuća po igri** (0.6.7): desni klik na igru › *Postignuća …* pokazuje svako postignuće s njegovim postotkom otključavanja. Otključaj ili **ponovno zaključaj** pojedina postignuća.
- **Prirodno otključavanje** (0.6.8): najprije najčešća postignuća (prema svjetskom postotku otključavanja) uz nasumičnu stanku između njih – izgleda kao prava igra, a ne 50 trofeja u jednoj sekundi.

## Postavke

| Postavka | Značenje |
|---|---|
| Igre istodobno (`achievements_max_parallel`) | odvojeno od vremena igranja, zadano 1 |
| Najviše po igri (`achievements_max`) | `0` = sve |
| Stanka između (`achievements_delay_seconds`) | sekunde između dvaju postignuća |
| Nasumično do (`achievements_delay_max_seconds`) | uz prirodno otključavanje: nasumična stanka između tih dviju vrijednosti |
| Prirodan redoslijed (`achievements_natural`) | česta prva |
| Redoslijed (`achievements_order`) | napredak, najviše/najmanje postignuća, najviše otvorenih, naziv, nasumično |

## Otključavanje tempom prelaska igre (1.5.4)

Za način Postignuća: redoslijed i stanke slijede pravi prelazak umjesto stalnog broja sekundi. Svaka igra ostaje otvorena cijelo svoje vrijeme i zadržava svoje mjesto. Namijenjeno postignućima za jednog igrača na vlastitom računu; popis izuzetaka (igre za više igrača i igre sa zaštitom od varanja) i dalje vrijedi.

- **Redoslijed i stanke prema svjetskim udjelima otključavanja:** najprije česta postignuća, a što je sljedeće rjeđe, stanka je dulja. Ti postavljaš sate po igri ili prosječne minute po postignuću.
- **Ili kao na javnom profilu prijatelja:** isti redoslijed i stanke kao u vremenima otključavanja prijatelja, po želji brže. Postignuća koja prijatelj nema i igre koje profil ne pokazuje prate svjetske udjele ili ostaju zaključane – po tvojem izboru.
- **Zadano isključeno, svaka vrijednost podesiva:** nova skupina postavki *Tempo otključavanja (kao pri prelasku)* s nasumičnim odstupanjem, najkraćom i najdužom stankom i pretpregledom uživo (`ach_pace_*` u `config.json`). Popis izuzetaka i dalje vrijedi, zaustavljeni prolaz nastavlja kasnije, a Steam kao i uvijek pokazuje stvarni datum otključavanja.

## Tempo otključavanja prema pravim profilima (2.5.4)

- **Više profila:** kao predložak može poslužiti do pet javnih profila. Program uzima prvi koji odgovara ili onaj s najviše postignuća. Preskače profile koji su privatni, imaju premalo vremena otključavanja ili su većinu postignuća dobili u istom trenutku.
- **Prilagođeno tvojem vremenu:** preuzmi redoslijed i stanke ili samo redoslijed, a cijeli predložak rastegni ili stisni na sate koje želiš. Postignuća kojih na profilu nema mogu ići između, ondje gdje odgovara njihov udio u svijetu. Na zahtjev se noću ništa ne otključava.
- **Pregled po igri:** „Predložak tempa” u postignućima igre pokazuje redoslijed, stanku i očekivano vrijeme prije nego što se išta dogodi. Svaka igra može imati vlastiti profil.
- **Čuva se malo:** samo nazivi postignuća i sekunde između njih, bez imena, bez SteamID-a, bez datuma. Pauzirana igra nastavlja s istim predloškom, i bez interneta (30 dana, podesivo, može se izbrisati na stranici međuspremnika).

## Izgubljenih 100 %: gotove igre koje su dobile nova postignuća (3.2.0)

Razvojni programer doda postignuća u davno završenu igru i ona tiho padne ispod 100 %. Program pamti tvoje savršene igre, uspoređuje ih sa Steamom i javlja kad se to dogodi. S Web API ključem pita se sam Steam; bez njega čitaju se samo datoteke klijenta Steam na ovom računalu, pa se neke promjene pokažu kasnije.

- **Program pazi na tvoje savršene igre:** kad razvojni programer doda postignuća igri koja je odavno gotova ili neka poništi, igra tiho padne ispod 100 %. Sada dobivaš poruku, a popis pokazuje koja je to bila igra, kada se dogodilo i koliko postignuća nedostaje.
- **Natrag na 100 %:** biraš hoće li način za postignuća takve igre uzeti odmah, pričekati nekoliko dana ili ih prepustiti tebi. Gumb na popisu predaje jednu igru ili sve, nakon pitanja.
- **Ispravljeno:** igru koja je jednom bila gotova način za postignuća više nikad nije pogledao, pa su kasnija postignuća zauvijek ostajala zaključana.
- **Sve se može podesiti:** koliko često gleda, što se javlja i od koliko novih postignuća, igre iz Steam obitelji, poruke na računalu i telefonu.
- **Android i iPhone:** isti popis s istim gumbima, na stranici Postignuća i na prvoj stranici čim je neka igra otvorena.

## Najbrže do 100 %, pretraga vodiča i postignuća kroz vrijeme (1.6.5)

- **Koja je igra gotovo dovršena?** *Najbrže do 100 % …* na pregledu i u statistici reda tvoje nedovršene igre po tome koliko još stoji na putu, prema svjetskim udjelima otključavanja postignuća koja ti još trebaju. Trud je broj bodova za usporedbu igara, a ne broj sati.
- **Vodič za svako postignuće:** *Potraži vodič* otvara pretragu upravo za to postignuće, na Steamu, Googleu, DuckDuckGou, Bingu, YouTubeu ili vlastitoj adresi.
- **Postignuća kroz vrijeme:** stupčasti grafikon u statistici pokazuje tvoja otključavanja po danu, tjednu, mjesecu ili godini, s najboljim danom i danima zaredom. Uz API ključ vremena dolaze sa Steama, a bez njega iz datoteka Steam klijenta na ovom računalu. Sve su opcije u postavkama (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Popisi

Kartice **Sve / Otvoreno / Gotovo / Provjereno / preskočeno**. *Provjereno* su igre u kojima se ništa nije moglo otključati (npr. postignuća zaštićena na poslužitelju).

- **Ponovni pokušaj zaštićenih:** kartice postignuća imaju nov gumb za ponovni pokušaj svih zaštićenih igara, kao gumb za preskočene u Besplatnim paketima. Svaki naslov iz *Provjereno* vraća u *Otvoreno*, a sljedeći prolaz postignuća provjerava ga prema Steamovu trenutačnom popisu. Postignuća koja Steam označi zaštićenima (samo poslužitelj) i dalje ne može otključati nijedan alat – ponovni pokušaj pomaže kad je igra ažurirana ili kad prije nešto nije uspjelo. (0.9.4) Od verzije 0.9.6 gumb *🔁 Pokušaj ponovno ▾* pojavljuje se samo na kartici *Provjereno*, odvojen i bez broja; njegov izbornik nudi sve zaštićene naslove, a pojedini se naslov ponovno pokušava desnim klikom.
- **Bez licencije:** nakon besplatnog vikenda, povrata novca ili posudbe igra ostaje na popisu, ali je Steam više ne pokreće. Takve se igre smatraju provjerenima umjesto da ne uspiju u svakom prolazu, a vraćaju se same čim su u tvojem vlasništvu. (1.7.5)
- **Prolaz ide dalje:** Steam ne otključava postignuća DLC-a kojeg nema na tvojem računu, a program je svejedno kucao na svako od njih. Sada najprije pita Steam, izostavlja ih, kvačicom završava igru kad je sve ostalo gotovo i njezino mjesto daje sljedećoj. Izostavljaju se i postignuća koja je razvojni programer arhivirao. (2.4.5)
- **„DLC-ovi koji nedostaju”:** gumb iznad popisa postignuća pokazuje svaki takav DLC s njegovom igrom, brojem postignuća i cijenom. Besplatan se otvara na Steamu jednim klikom; program sam nikad ništa ne kupuje ni ne dodaje. (2.4.5)
- **Vraća se samo:** kad je DLC na računu, 10 minuta nakon što ga otvoriš na Steamu ili nakon 7 dana igra je opet otvorena. Sve se to može podesiti ili isključiti. (2.4.5)
- **Nema stanke nakon odbijanja:** ako Steam odbije postignuće, program više ne čeka prije sljedećeg. (2.4.5)
- **Brojevi redaka:** broj krajnje lijevo pokazuje mjesto na popisu kako je upravo prikazan. Samo je orijentir pri pomicanju i ništa ne poredava; redoslijed dolazi iz izbornika. Može se isključiti u postavkama. (1.7.6)

## Zaštićena postignuća

Neke igre drže postignuća na svojim poslužiteljima. Program čita Steamovu shemu (`appcache/stats/UserGameStatsSchema_<id>.bin`) i preskače ih umjesto da ih pokušava uvijek iznova. Igre koje Steam odbije (npr. pogreška pri pokretanju) preskaču se u trenutačnom prolazu.

## Brojevi unaprijed

S API ključem odmah vidiš *otključano / ukupno* za svaku igru, a igre na 100 % automatski se preskaču. Bez ključa brojeve pokazuju samo igre koje Steam već ima u međuspremniku.

**Dva broja postignuća** (1.0.9): *Cijela biblioteka* broji svako postignuće svake igre koju imaš. *Kao Steam profil* izostavlja igre koje su u trgovini označene s „Steam uči o ovoj igri” – Steam ih ne broji u izlogu postignuća na profilu ni među završenim igrama. Svaki se uključuje ili isključuje u postavkama uz *prirodno otključavanje*. Prva provjera čita jednu stranicu trgovine svake 2 sekunde i zatim se pamti (`profile_features_cache.json`). Igre koje više nemaju stranicu trgovine ne mogu se provjeriti i broje se. Od verzije 1.1.3 postavke pokazuju dokle je provjera stigla (*provjereno x od y igara*), a *Pokreni provjeru ispočetka …* potpuno briše međuspremnik i ponovno provjerava svaku igru. Od verzije 1.1.3 čita se stranica trgovine svake igre; „više od 100 postignuća” ili kolekcionarske kartice ne dokazuju da se igra broji.

**Cijeli katalog Steama** (1.1.9): kad je uključeno spremanje cijelog kataloga Steama, aplikacija ne provjerava samo tvoju biblioteku nego svaku aplikaciju na Steamu – najprije tvoje igre, zatim ostatak. Nove su igre tada već poznate kad stignu. *Ažuriraj katalog* pita samo za nove i promijenjene aplikacije (i sam jednom dnevno), a *Ponovno izgradi katalog …* briše `steam_catalog.json` i `profile_features_cache.json` i počinje od nule. Prvi potpun prolaz traje oko dva dana u pozadini. Treba tvoj Web API ključ i SteamID64.

**Sve u katalogu** (1.2.0): katalog čuva i pojedinosti iz trgovine za svaku aplikaciju – vrstu (igra, demoverzija, DLC, mod, softver, glazba …), cijenu, popust i ima li postignuća ili kolekcionarske kartice. Brojevi postignuća i provjera Steam profila traže se samo za aplikacije s postignućima. *Statistika kataloga …* pokazuje zbrojeve.

**Provjera Steam profila opet obuhvaća cijeli katalog (najprije brojevi, 429 usporava)** (1.2.8): igre koje trgovina označi sa *Steam Achievements* provjeravaju se i dok im točan broj još nije poznat, a provjera uzima cijeli katalog čim su brojevi tu, umjesto da čeka pojedinosti iz trgovine.

**Potencijal postignuća** (1.2.0): kartica postignuća sada pokazuje i koliko bi postignuća moglo biti tvoje uz svaki preuzet besplatni paket i svako otključano postignuće u njemu (*Potencijal …*: tvoja postignuća, besplatni paketi koje još nemaš, njihova postignuća, ukupno, što je još otvoreno i besplatni paketi s najviše postignuća). Aplikacije koje već imaš broje se jednom.

**Tablica: što je moguće na cijelom Steamu** (2.2.1): **Sve na prvi pogled:** mala tablica na kartici postignuća ima tri retka: *Biblioteka*, *Sa svim besplatnim paketima* i *Sve igre na Steamu*. Svaki pokazuje igre, njihova postignuća, što već imaš i pod *Steam broji* dio koji se vidi na tvojem profilu. Svaki redak sadrži onaj iznad sebe. **Nema izmišljenih brojeva:** zadnjem retku treba spremljen katalog Steama; dok ga nema, to i piše umjesto nule. Dok ima neprovjerenih igara, *≥* znači „najmanje”. Igre koje se više ne prodaju izostavljene su, a napomena kaže koliko je to postignuća. **Podesivo:** gumb *Tablica* sklapa je, a stupci, igre koje se više ne prodaju i demoverzije mogu se mijenjati u postavkama. U niskom prozoru popis ima prednost, a klik na gumb svejedno pokazuje tablicu.

## Uređivač statistika i postignuća (1.3.7)

Desni klik na igru i stavka za uređivanje statistika (mijenjanje vrijednosti) otvaraju svaku statistiku igre: naziv, trenutačnu vrijednost, zadanu vrijednost i granice koje postavlja igra. Dodirni redak, upiši novu vrijednost (rade `1 000`, `1,5` i `1.5`) i pritisni *Spremi*. Prije nego što išta ode na Steam, program provjerava pravila igre: blokira se vrijednost ispod najmanje, iznad najveće ili niža nego prije kod statistike koja smije samo rasti; veći skok nego što igra dopušta po spremanju ili vrlo velika promjena pokazuje upozorenje. 🔒 označava zaštićene statistike (smije ih mijenjati samo poslužitelj igre), ⌀ prosječne vrijednosti (samo za čitanje).

Prije svakog spremanja stare vrijednosti odlaze u `stats_backups/<AppID>/` u mapi s podacima; *Sigurnosna kopija …* vraća ih. Potpuno vraćanje na početak (najprije ga uključi u postavkama) poništava svaku statistiku, po želji i svako postignuće – Steam to ne može vratiti. Sve su opcije pod *Postavke → Uređivač statistika i postignuća*; vidi [pregled postavki](hr-Settings-Reference).

## Skupovi postignuća s ciljevima (2.5.9)

- **Kartica „Skupovi”:** desni klik na igru → postignuća → „Skupovi”. Svako ažuriranje, DLC ili klasa koje Steam navodi kao skup dobiva vlastiti redak s trakom, onim što još nedostaje i onim što je nedostižno.
- **Cilj po skupu:** 50 %, običan broj ili 0 da skup ostaviš na miru. „Otključaj do cilja” otključava točno toliko, zadano najprije najčešća.
- **Prolaz se toga drži:** kad je svaki skup na svojem cilju, igra je obavljena, a njezino mjesto ide sljedećoj. Novi cilj ponovno je otvara.
- **I ručno:** postignuća DLC-a koji nedostaje i arhivirana označena su s 🧩 i izostavljaju se kad ručno otključavaš, kao što je prolaz već radio.
- **Iskren rezultat:** program nakon spremanja pogleda još jednom i kaže koliko ih je Steam izostavio, odbio ili vratio.
