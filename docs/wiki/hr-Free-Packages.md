# Besplatni paketi 🎁

Steam redovito besplatno dijeli igre, DLC-ove i alate („besplatne licencije”). Program ih pronalazi i dodaje na tvoj račun – kao kolekcionar koji ide kroz trgovinu i pokupi svaki besplatni uzorak.

## Prijava

Za preuzimanje treba prijava u Steam trgovinu (kolačići `sessionid` + `steamLoginSecure`).

1. Kartica 🎁 → **🌐 Steam prijava**. Otvara se mali prozor preglednika (Edge/Chrome/Brave).
2. Prijavi se kao i obično (uz Steam Guard). Prozor se sam zatvara.
3. Kolačići se spremaju u `config.json`, na svakom sustavu šifrirani s AES-256-GCM (od verzije 1.3.6; prije ih je Windows držao u Upravitelju vjerodajnica), nikad kao običan tekst. *Remember me* ih u pozadini obnavlja svaka 24 sata.
4. **Od verzije 1.2.7** prijava preživljava i ažuriranja i ponovna pokretanja: ako se program pokrene bez kolačića, u pozadini ih čita iz mini-preglednika (on čuva vlastitu Steam prijavu). Zatvaranje prozora za prijavu smatra se *otkazanim*.
5. **Obnovljena na vrijeme:** do tri sata prije isteka Steam prijave program u pozadini dohvaća novu, bez prekidanja besplatnih paketa. Za to pri prijavi jednom označi *Remember me*. Mali prozor preglednika sada se ispravno zatvara, pa se prijava stvarno čuva. **Čekaju samo Besplatni paketi:** ako se ipak moraš ponovno prijaviti, vrijeme igranja i postignuća rade dalje. Nakon prijave besplatni paketi nastavljaju s istim paketom. Nijedna poruka više ne zadržava cijeli program. (2.0.0)

## Pretraga i filtri

- Vrste: igre, demoverzije (zadano isključeno), DLC-ovi, softver, glazba, modovi.
- Samo s postignućima (uključeno), samo s kolekcionarskim karticama, pojam za pretragu.
- **Samo darovi** (`free_only_promos`): samo vremenski ograničene ponude od -100 %, bez free-to-play igara.
- **Samo popis želja**, preskoči zanemarene aplikacije, preskoči što već imaš.
- Zalijepi popis SubID-ova sa **SteamDB-a**.

### Fini filtar za besplatne pakete (1.5.1)

- **Filtriraj po ocjeni, oznakama i jeziku:** besplatni paketi mogu se suziti najnižom ocjenom (udio pozitivnih recenzija, najmanji broj recenzija), željenim i neželjenim oznakama te jezicima, po želji samo s potpunim zvukom. Za DLC i demoverzije bez vlastitih recenzija vrijedi ocjena osnovne igre. Ništa se ne baca: popusti filtar i naslovi su odmah opet tu.
- **Playtestovi su zasebna vrsta:** zadano su isključeni. Otvorenima se pristupa izravno, a zatvoreni se samo zatraže ako to dopustiš. Ne broje se u Steamovo ograničenje aktivacija.
- **Preuzimanje pauzira dok igraš:** kad radi igra koju program nije pokrenuo, preuzimanje čeka i nastavlja kad je zatvoriš, po želji tek nakon nekoliko dodatnih minuta. Zadano je uključeno.
- **Nakon ažuriranja:** katalog jednom pita Steam za jezike svih naslova (oko 25 minuta u pozadini). Sve su opcije u `config.json` (`free_*`).

### Novi besplatni paketi uživo sa Steama (1.8.4)

- **Minute umjesto sljedeće pretrage:** Steam vodi javni popis svega što se mijenja u njegovoj trgovini. Program ga sada čita svakih pet minuta, a novi besplatni paket ide na početak reda u Besplatnim paketima, ispred tisuća koje već čekaju. Dosad se pojavljivao tek kad bi se cijeli popis ponovno pretražio.
- **Bez prijave:** popis se čita anonimno, bez tvojeg računa, imena i lozinke. Steam prijava potrebna je kao i prije samo za preuzimanje.
- **Besplatno, ali još nije izašlo:** takvi se paketi pamte i dodaju kad izađu. Što je propušteno dok je program bio zatvoren, nadoknađuje se pri sljedećem pokretanju.
- **I katalog Steama ostaje svjež:** isti popis navodi svaku igru, DLC i demoverziju koji su se upravo promijenili. Uz uključen katalog Steama program ih traži u trgovini i odgovore upisuje ravno u međuspremnik: cijenu, popust, datum izlaska, recenzije, nove naslove. Redovito ažuriranje kataloga ostaje za ono što Steamov popis više ne pokriva.
- **Ti odlučuješ:** devet opcija u novom okviru *Uživo sa Steama* u Besplatnim paketima: koliko često, što ide na početak, što se javlja, preuzimaju li se nalazi odmah i dok Besplatni paketi ne rade (zadano isključeno) i koliko se dugo sve pamti.

### Svaka igra donosi svoje besplatne DLC-ove (2.4.6)

- **Najprije igra, DLC-ovi odmah za njom:** kad god se doda igra, program pita Steam koji su njezini DLC-ovi besplatni i stavlja ih kao sljedeće u red. Tako je osnovna igra već tu i „treba osnovna igra” im se više ne događa.
- **Igre koje već imaš:** prolaze se u pozadini, pa ponovno nakon 14 dana. Što se pronađe, stoji na popisu s brojem postignuća. Sve što košta ispada.
- **Besplatno, ali samo preko Steama:** neki besplatni DLC-ovi nemaju paket na webu, pa ih može dodati samo sam Steam. Popis ih čuva pod *preskočeno*, desni klik otvara ih u Steamu, a po želji program to radi sam.
- **Tvoj izbor:** devet opcija u novom okviru *Besplatni DLC-ovi tvojih igara*: koje igre, što ide naprijed, što se dodaje bez *Pokreni*, poruke i koliko se često ponovno gleda.

### „19 još nije učitano”, iako je sve bilo tu (2.4.7)

- **Točno prebrojano:** paketi iz prijenosa uživo i besplatni DLC-ovi bili su na popisu, ali ne i u broju *Preuzeto*. Zato je stranica tražila pakete koje nijedan klik nije mogao učitati. Sada se broji sve s popisa, a nešto nedostaje samo dok pretraga stvarno nije gotova.
- ***Učitaj SVE* odgovara:** dok su se paketi dodavali ili je program čekao Steam, klik na to nije pokazivao baš ništa. Sada kratka poruka kaže rezultat.

### Prozor je stajao iako je bila zauzeta samo pozadina (2.5.3)

- **Besplatni paketi:** stranica je Steamov dugi popis paketa iznova čitala u samom prozoru. Sada se to događa u pozadini i samo kad Steam promijeni popis.
- **Inventar i statistika:** cijene nakon naknada računaju se jednom po cijeni umjesto jednom po retku. Statistika se broji izvan prozora.
- **Nijedna se igra ne gubi tijekom ažuriranja:** ako bi Windows ili alat za čišćenje ispraznio privremenu mapu, pojedine se igre nisu mogle predati novoj verziji. Mapa se sada jednostavno ponovno stvara.
- **Zapisnik imenuje krivca:** ako prozor ne odgovara dulje od 1,5 sekundi, zapisnik bilježi i koji je drugi dio programa bio zauzet.

## Provjere prije preuzimanja (0.6.2)

Program pita Steam što već imaš i što je na tvojem popisu želja i popisu zanemarenih te preskače pakete koje bi Steam ionako odbio (DLC bez osnovne igre, bez stranice trgovine). To štedi vrijeme i aktivacije.

**DLC-ovi, glazba i modovi (0.9.2):** osnovna igra dolazi iz podataka Steam trgovine ili, kod modova zajednice, sa stranice trgovine. Steam takav paket bez osnovne igre odbija praznim HTTP 500; program tada provjerava trgovinu, trajno preskače paket (*treba osnovna igra …*) i ne smatra to znakom čekanja.

**Iz kataloga** (1.2.0): kad je uključeno spremanje cijelog kataloga Steama, osnovna igra i provjera plaćeno/besplatno najprije dolaze iz kataloga, a na popis se dodaju besplatne aplikacije iz kataloga koje još nemaš (0 € s paketom, free to play).

**Besplatni paketi: besplatne osnovne igre, plaćene igre, gumb za ponovni pokušaj (0.9.3):**

- **Najprije besplatna osnovna igra:** kad DLC treba osnovnu igru koja je i sama besplatna (besplatna za igranje ili poklonjena uz -100 %), program najprije dodaje nju, a zatim DLC, umjesto da DLC zauvijek preskoči. Neke besplatne igre (npr. *Simutrans*) mogu se dodati samo u Steam klijentu – tada to piše uz DLC, a stavka za dodavanje osnovne igre u Steamu u izborniku desnog klika otvara Steamov prozor za instaliranje (samo ga zatvori, igra ostaje u biblioteci).
- **Preskočeni se vraćaju sami:** DLC-ovi koji čekaju osnovnu igru vraćaju se na *Otvoreno* čim je osnovna igra u tvojoj biblioteci.
- **Plaćene se igre više ne pokušavaju:** Steamova „besplatna” pretraga navodi i igre na besplatnom vikendu ili probi (npr. *Battlefield 6* za 17,49 €). Sada se preskaču kao *košta* prije nego što program uopće potraži licenciju.
- **Gumb za ponovni pokušaj popravljen:** gumb za preskočene otvara izbornik: svi preskočeni paketi (osim onih koje već imaš i ručno preskočenih) ili jedna vrsta preskakanja, svaka sa svojim brojem. Prije je vraćao samo „odbijene” pakete, pa se činilo da ne radi ništa. Preskočeno jer košta ponovno se provjerava nakon tjedan dana.

**Ponovni pokušaj zaštićenih postignuća, pravo ponovno učitavanje Besplatnih paketa, isticanje retka (0.9.4):**

- **🔄 Učitaj ponovno stvarno počinje od nule:** kratak dijalog pita što obrisati: međuspremnik pretrage (popis, zbroj, brojevi postignuća), međuspremnik podataka o aplikacijama (cijene, osnovne igre), automatska preskakanja (košta, nedostaje osnovna igra, nema besplatnog paketa …) i, ako želiš, vlastita ručna preskakanja. Izbor se pamti. Već dodani naslovi uvijek ostaju. Brojači počinju od 0 i opet rastu dok se pretražuje cijela trgovina. *⚡ Učitaj SVE* naprotiv sve zadržava i samo nastavlja gdje je zadnja pretraga stala.
- **Oznaka retka nestaje:** klik bilo gdje izvan popisa (iznad njega, na gumb, na drugi popis) ili na prazan dio popisa sada uklanja označeni redak. Odabir iz izbornika desnog klika zadržava ga.

**Brojači tijekom pretrage, prozori na pravom monitoru (0.9.7):**

- **Brojači dok pretraga traje:** *Učitano / ukupno* pokazuje Steamov zbroj sa znakom *~* dok se ne učita svaka stranica (Steam ga samo procjenjuje), a *otvoreno* broji samo već učitane naslove – isti broj kao kartica *Otvoreno*, npr. *10.530 otvoreno · ~13.104 još nije učitano*. Prije su se kao otvoreni brojili i još neučitani naslovi (23.634 umjesto 10.530). Redak napretka glasi *Učitano: 11.600 / ~24.704*.
- **Prozori se otvaraju na pravom monitoru:** dodatni prozori (dijalog za ponovno učitavanje, povijest, čišćenje licencija …) i poruke otvaraju se u sredini prozora programa, na istom monitoru. Prije ih je Windows stavljao gore lijevo na glavni monitor – kad je program bio preko cijelog zaslona na drugom monitoru, to je izgledalo kao rušenje.

**Jasan razlog umjesto „nema besplatnog SubID-a” (0.9.8):**

- **Jasni razlozi umjesto „nema besplatnog SubID-a”:** kad stranica trgovine ne nudi ništa za dodavanje, popis sada kaže zašto: *košta novac (17,49 €, -75 %)* za igre koje su samo snižene ili imaju besplatan vikend, *rani pristup bez mogućnosti kupnje – novim igračima više se ne prodaje*, *povučeno iz prodaje*, *još nije izašlo (uskoro)*, *free to play samo putem Steam klijenta* ili *na stranici trgovine nema mogućnosti kupnje – uklonjeno ili se ne prodaje u tvojoj regiji*. Plaćeni naslovi idu u skupinu *Košta novac* i ponovno se provjeravaju nakon tjedan dana.
- Prije preskočeni unosi zadržavaju stari tekst dok ne upotrijebiš *↻ Pokušaj preskočene ponovno ▾*.

**Rani pristup, zatvorena testiranja, o ograničenju odlučuje Steam (1.0.0):**

- **Rani pristup sada se prepoznaje:** 0.9.8 je za Idle Medieval Tavern još pisao „nema besplatnog SubID-a”. Razlog: svaka stranica Steam trgovine nosi stilsko pravilo koje spominje okvir za kupnju, čak i kad ga stranica uopće nema, a provjera ga je uzela za pravi. Sada se broji samo pravi okvir za kupnju, pa popis kaže *rani pristup bez mogućnosti kupnje – novim igračima se više ne prodaje*. Kad `/api/appdetails` ne zna ništa o aplikaciji (povučene igre), čita se i sama stranica trgovine umjesto „nema stranice trgovine za tvoj račun”.
- **Zatvorena testiranja:** Gridiron, NightSpawn i slične stranice nude samo *Request access* – popis sada kaže *zatvoreno testiranje – samo putem „Request access” na stranici trgovine*.
- **O ograničenju odlučuje Steam, ne naš brojač:** vlastiti brojač (oko 30 u 90 minuta) Steamovo ograničenje samo nagađa; ručna dodavanja i druga aplikacija mogu ga pogurati naprijed (pokazivao je 32/30 dok je ručno dodavanje još radilo). Kad kaže „puno”, sljedeći se paket svejedno pokušava: ako ga Steam prihvati, od tada odlučuje Steam dok sam ne javi ograničenje; tek tada počinje čekanje.

**Redoslijed preuzimanja = redoslijed popisa (1.0.3):**

- **Najprije se uzima vidljivi vrh:** uz pretragu trgovine *najnovije* i popis poredan po postignućima program je uzimao najnovije naslove (često bez poznatog broja postignuća, dakle daleko dolje na popisu), a vrh popisa nikad se nije micao. Sada pakete uzima točno redoslijedom koji popis pokazuje: naslov na vrhu provjerava se, dodaje i napušta popis *Otvoreno*, a zatim se pomiče sljedeći.

**Stranica za prijavu unatoč prijavi = ograničenje aktivacija (1.0.5):**

- **Nema više lažnog „sesija istekla”:** nakon otprilike 30 preuzimanja u nekoliko minuta Steam je na sljedeća odgovarao slanjem na stranicu za prijavu – a sama je prijava bila u redu (provjera je to svaki put potvrdila). Program je to shvaćao kao isteklu sesiju, uvijek je iznova obnavljao i na kraju tražio nove kolačiće. Sada provjerava prijavu: valjana prijava, a ipak slanje na stranicu za prijavu = Steamovo ograničenje aktivacija, pa počinje uobičajeno čekanje, a sesija se ostavlja na miru.

## Steamovo ograničenje

Steam dopušta oko **30 aktivacija u 90 minuta** (pomični prozor). Program ih sam broji (`free_window_limit` / `free_window_minutes`, podesivo) i tijekom čekanja (zadano 91 minuta) miruje umjesto da zasipa Steam upitima.

## Objašnjene pogreške

Svaki Steamov odgovor (sva 84 koda ishoda kupnje) prikazuje se običnim riječima, po skupinama (ograničenje, već u vlasništvu, regionalna blokada, …). **HTTP 403 uz valjanu prijavu** = ovaj je paket blokiran i preskače se. Ako je paket odbijen, odlučuju nasumični drugi (`free_random_checks`, zadano 2): ako jedan prođe, odbijeni se paket preskače, inače program pauzira. Desni klik › *Preskoči* / *Pokušaj ponovno* za ručno upravljanje.

**Nema interneta (0.8.9):** ako Steam uopće nije dostupan, to se ne broji kao odbijanje. Program pokazuje *nema interneta*, čeka povratak veze i zatim ponovno pokušava isti paket. Zato prekidi nikad ne pokreću čekanje ni automatsko preskakanje.

## Samo preuzimanje (od 1.0.5)

*Pokreni* samo preuzima pakete. Uz uključenu beskonačnu petlju (`pipeline_loop`) sljedeći se paketi nakon čekanja dohvaćaju automatski. Postignuća i Vrijeme igranja pokreću se zasebno na vlastitim karticama; nekadašnji automatski lanac (ponovno učitavanje biblioteke → postignuća → vrijeme igranja) uklonjen je u 1.0.5.

## Čuvar (0.6.9)

Svakih N sati traži nove darove (`free_watch_hours`, 0 = isključeno) i preuzima ih (ili ih samo javlja).

## Počisti besplatne licence (0.7.0)

Navodi besplatne licencije na tvojem računu s vrstom (igra, demoverzija, DLC, softver) i postignućima. Ukloni one koje ne želiš (npr. sve demoverzije). **Igre s postignućima zadano su zaštićene.**

**Zašto su Besplatni paketi odjednom pokazivali ~29.000 unosa umjesto ~24.700?** Do verzije 1.4.4 katalog cijelog Steama dodavao je oko 4600 najavljenih, ali neobjavljenih igara (*Uskoro*) koje Steam naziva besplatnima. Demoverzije nisu dodavane. Od verzije 1.4.5 ostaju u međuspremniku i pojavljuju se tek kad izađu.

## Besplatne igre u drugim trgovinama (2.6.4)

Gleda što poklanjaju Epic, GOG i Prime Gaming i javlja ti. Prijava u te trgovine nije potrebna i ništa se ne preuzima umjesto tebe: gumb otvara stranicu trgovine, ostalo je na tebi. Prime treba plaćeno članstvo Amazon Prime, a Amazon ne navodi datum kraja.

- **Jedan popis za tri trgovine:** *Besplatni paketi → Epic, GOG, Prime* pokazuje što Epic, GOG i Prime Gaming upravo poklanjaju, do kada i što je najavljeno. Jedan klik otvara stranicu trgovine.
- **Javi na vrijeme:** nove besplatne igre javljaju se na računalu, na telefonu i po želji na Discordu i slično. Pod „Napredno” možeš dodati podsjetnik prije kraja i najavljene igre. Što označiš kao riješeno, više se nikad ne spominje.
- **Bez prijave, bez preuzimanja umjesto tebe:** program čita samo javne stranice trgovina. Po igru i dalje ideš ti; zamisli ga kao prijatelja koji viče „besplatna pizza”, ali ti je ne nosi kući.
- **Iskreno o Primeu:** Amazon navodi samo dan kad igra počinje, nikad kraj, pa na popisu piše „kraj nije naveden”. Igre s Primea traže plaćeno članstvo Amazon Prime.
