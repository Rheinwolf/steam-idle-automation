# Brezplačni paketi 🎁

Steam redno podarja igre, DLC-je in orodja (»brezplačne licence«). Program jih najde in doda na vaš račun – kot zbiratelj, ki se sprehodi po trgovini in pobere vsak brezplačni vzorec.

## Prijava

Za prevzem je potrebna prijava v trgovino Steam (piškotka `sessionid` + `steamLoginSecure`).

1. Zavihek 🎁 → **🌐 Prijava v Steam**. Odpre se majhno okno brskalnika (Edge/Chrome/Brave).
2. Prijavite se kot običajno (vključno s Steam Guardom). Okno se zapre samo.
3. Piškotki so shranjeni v `config.json`, v vsakem sistemu šifrirani z AES-256-GCM (od 1.3.6; prej jih je Windows hranil v upravitelju poverilnic), nikoli kot navadno besedilo. *Zapomni si me* jih v ozadju obnavlja vsakih 24 ur.
4. **Od 1.2.7** prijava preživi tudi posodobitve in vnovične zagone: ko se program zažene brez piškotkov, jih v ozadju prebere iz mini brskalnika (ta hrani svojo prijavo v Steam). Zaprtje okna za prijavo šteje kot *preklicano*.
5. **Pravočasno podaljšana:** do tri ure, preden prijava v Steam poteče, program v ozadju pridobi svežo, ne da bi prekinil brezplačne pakete. Za to ob prijavi enkrat odkljukajte *Remember me*. Mini brskalnik se zdaj pravilno zapre, zato se prijava zares ohrani. **Čakajo samo brezplačni paketi:** če se vseeno morate prijaviti znova, čas igranja in dosežki tečejo naprej. Po prijavi brezplačni paketi nadaljujejo z istim paketom. Nobeno sporočilo ne ustavi več celotnega programa. (2.0.0)

## Iskanje in filtri

- Vrste: igre, demo različice (privzeto izklopljene), DLC-ji, programska oprema, glasbene podlage, modifikacije.
- Samo z dosežki (vklopljeno), samo z zbirateljskimi kartami, iskalni izraz.
- **Samo darila** (`free_only_promos`): samo časovno omejene ponudbe −100 %, brez iger free to play.
- **Samo seznam želja**, preskoči prezrte aplikacije, preskoči, kar že imate.
- Prilepite seznam SubID-jev s **SteamDB**.

### Podrobni filter za brezplačne pakete (1.5.1)

- **Filtrirajte po oceni, oznakah in jeziku:** brezplačne pakete je mogoče zožiti po najnižji oceni (delež pozitivnih ocen, najmanjše število ocen), želenih in neželenih oznakah ter jezikih, po želji samo s polnim zvokom. Pri DLC-jih in demo različicah brez lastnih ocen šteje ocena osnovne igre. Nič se ne zavrže: filter popustite in naslovi so takoj spet tu.
- **Playtesti so svoja vrsta:** privzeto izklopljeni. Odprtim playtestom se program pridruži takoj, za zaprte zaprosi samo, če to dovolite. V Steamovo omejitev aktivacij se ne štejejo.
- **Prevzemanje se med igranjem začasno ustavi:** ko teče igra, ki je ni zagnal program, prevzemanje počaka in nadaljuje, ko jo zaprete, po želji šele po nekaj dodatnih minutah. Privzeto vklopljeno.
- **Po posodobitvi:** katalog Steam enkrat vpraša za jezike vseh naslovov (približno 25 minut v ozadju). Vse možnosti so v `config.json` (`free_*`).

### Novi brezplačni paketi v živo iz Steama (1.8.4)

- **Minute namesto naslednjega iskanja:** Steam vodi javen seznam vsega, kar se v trgovini spremeni. Program ga zdaj bere vsakih pet minut in nov brezplačen paket gre na začetek čakalne vrste v brezplačnih paketih, pred tisoče, ki že čakajo. Doslej se je pojavil šele, ko je bil ves seznam znova preiskan.
- **Brez prijave:** seznam se bere anonimno, brez vašega računa, imena ali gesla. Samo prevzem potrebuje vašo prijavo v Steam, kot prej.
- **Brezplačno, a še ni izšlo:** takšne pakete si program zapomni in jih doda, ko izidejo. Kar je bilo zamujeno, medtem ko je bil program zaprt, se nadoknadi ob naslednjem zagonu.
- **Svež ostane tudi katalog Steam:** isti seznam navede vsako igro, DLC in demo, ki so se pravkar spremenili. Pri vklopljenem katalogu Steam jih program poišče v trgovini in odgovore zapiše naravnost v predpomnilnik: ceno, popust, datum izida, ocene, nove naslove. Redna posodobitev kataloga ostane vklopljena za tisto, česar Steamov seznam ne zajema več.
- **Določate vi:** devet možnosti v novem okvirju *V živo iz Steama* v brezplačnih paketih: kako pogosto, kaj gre na začetek, kaj se sporoči, ali se najdbe prevzamejo takoj, tudi ko brezplačni paketi ne tečejo (privzeto izklopljeno), in kako dolgo se vse hrani.

### Vsaka igra s seboj prinese svoje brezplačne DLC-je (2.4.6)

- **Najprej igra, takoj za njo DLC-ji:** vsakič, ko je igra dodana, program Steam vpraša, kateri njeni DLC-ji so brezplačni, in jih postavi na naslednja mesta. Osnovna igra je tako že tu in »potrebuje osnovno igro« se jim ne zgodi več.
- **Igre, ki jih že imate:** pregledajo se v ozadju in znova po 14 dneh. Najdeno je na seznamu s številom dosežkov. Kar stane denar, odpade.
- **Brezplačno, a samo prek Steama:** nekateri brezplačni DLC-ji na spletu nimajo paketa, zato jih lahko doda samo Steam. Seznam jih hrani pod *Preskočeno*, desni klik jih odpre v Steamu, na željo pa program to naredi sam.
- **Vaša izbira:** devet možnosti v novem okvirju *Brezplačni DLC-ji vaših iger*: katere igre, kaj gre na začetek, kaj se doda brez *Zaženi*, sporočila in kako pogosto pogledati znova.

### »19 še ni naloženih«, čeprav je bilo vse tu (2.4.7)

- **Pravilno prešteto:** paketi iz toka v živo in brezplačni DLC-ji so bili na seznamu, ne pa v številu *naloženih*. Zato je stran prosila za pakete, ki jih ne bi mogel naložiti noben klik. Zdaj šteje vse na seznamu, manjka pa kaj samo, dokler iskanje zares ni končano.
- ***Naloži VSE* odgovori:** medtem ko so se paketi dodajali ali je program čakal na Steam, klik ni pokazal prav ničesar. Zdaj rezultat pove kratko sporočilo.

### Okno je obstalo, čeprav je bilo zaposleno samo ozadje (2.5.3)

- **Brezplačni paketi:** stran je Steamov dolgi seznam paketov vedno znova brala kar v oknu. Zdaj se to zgodi v ozadju in samo, ko je Steam seznam spremenil.
- **Inventar in statistika:** cene po pristojbinah se izračunajo enkrat na ceno namesto enkrat na vrstico. Statistika se šteje zunaj okna.
- **Med posodobitvijo se ne izgubi nobena igra:** če je Windows ali čistilno orodje izpraznilo začasno mapo, posameznih iger ni bilo mogoče predati novi različici. Mapa se zdaj preprosto ustvari znova.
- **Dnevnik imenuje krivca:** če okno več kot 1,5 sekunde ne odgovori, dnevnik zapiše tudi, kateri drug del programa je bil zaposlen.

## Preverjanja pred prevzemom (0.6.2)

Program Steam vpraša, kaj že imate ter kaj je na vašem seznamu želja in seznamu prezrtih, in preskoči pakete, ki bi jih Steam tako ali tako zavrnil (DLC brez osnovne igre, brez strani v trgovini). Prihrani čas in aktivacije.

**DLC-ji, glasbene podlage in modifikacije (0.9.2):** osnovna igra pride iz podatkov trgovine Steam, pri modifikacijah skupnosti pa s strani v trgovini. Brez osnovne igre Steam tak paket zavrne s praznim HTTP 500; program nato preveri trgovino, paket trajno preskoči (*potrebuje osnovno igro …*) in tega ne šteje za znak premora.

**Iz kataloga** (1.2.0): če je vklopljeno *V predpomnilnik shrani ves katalog Steam*, osnovna igra in preverjanje plačljivo/brezplačno najprej prideta iz kataloga, brezplačne aplikacije iz kataloga, ki jih še nimate (0 € s paketom, free to play), pa se dodajo na seznam.

**Brezplačni paketi: brezplačne osnovne igre, plačljive igre, gumb za ponovitev (0.9.3):**

- **Najprej brezplačna osnovna igra:** ko DLC potrebuje osnovno igro, ki je tudi sama brezplačna (free to play ali podarjena z -100 %), program najprej doda osnovno igro in potem DLC, namesto da bi DLC za vedno preskočil. Nekatere igre free to play (npr. *Simutrans*) je mogoče dodati samo v odjemalcu Steam – potem DLC to pove, desni klik › *Dodaj osnovno igro v Steamu (odjemalec)* pa odpre Steamovo okno za namestitev (samo zaprite ga, igra ostane v vaši knjižnici).
- **Preskočeni se vrnejo sami:** DLC-ji, ki čakajo na osnovno igro, se vrnejo v *Odprto*, takoj ko osnovno igro imate.
- **Plačljive igre se ne poskušajo več:** Steamovo iskanje »brezplačno« našteje tudi igre z brezplačnim koncem tedna ali preizkusom (npr. *Battlefield 6* za 17,49 €). Zdaj so preskočene kot *Stane denar*, še preden program sploh išče licenco.
- **Popravljen gumb za ponovni poskus:** *Znova poskusi preskočene ▾* odpre meni: vse preskočene pakete (razen tistih, ki jih že imate, in ročno preskočenih) ali eno vrsto preskoka, vsako s svojim številom. Prej je vrnil samo »zavrnjene« pakete, zato je bilo videti, kot da ne naredi ničesar. Preskoki »Stane denar« se čez teden dni preverijo znova.

**Ponovitev zaščitenih dosežkov, pravo vnovično nalaganje brezplačnih paketov, poudarjena vrstica (0.9.4):**

- **🔄 Naloži znova zares začne iz nič:** kratko pogovorno okno vpraša, kaj počistiti: predpomnilnik iskanja (seznam, skupno število, števila dosežkov), predpomnilnik podrobnosti aplikacij (cene, osnovne igre), samodejne preskoke (stane denar, manjka osnovna igra, ni brezplačnega paketa …) in, če želite, lastne ročne preskoke. Izbira se zapomni. Že dodani naslovi vedno ostanejo. Števci se začnejo pri 0 in spet rastejo, medtem ko se preiskuje vsa trgovina. *⚡ Naloži VSE* nasprotno vse obdrži in samo nadaljuje, kjer se je zadnje iskanje ustavilo.
- **Oznaka vrstice izgine:** klik kamor koli zunaj seznama (nad njim, na gumb, na drug seznam) ali na prazen del seznama zdaj odstrani označeno vrstico. Izbira iz menija desnega klika jo obdrži.

**Števci med iskanjem, okna na pravem monitorju (0.9.7):**

- **Števci med tekom iskanja:** *Naloženo / skupaj* pokaže Steamovo skupno število z znakom *~*, dokler niso naložene vse strani (Steam ga samo ocenjuje), *odprtih* pa šteje samo že naložene naslove – enako število kot zavihek *Odprto*, npr. *odprtih 10.530 · še nenaloženih ~13.104*. Prej so še nenaloženi naslovi šteli za odprte (23.634 namesto 10.530). Vrstica napredka se glasi *Naloženo: 11.600 / ~24.704*.
- **Okna se odprejo na pravem zaslonu:** dodatna okna (pogovorno okno za ponovno nalaganje, zgodovina, čiščenje licenc …) in sporočila se odprejo na sredini nad oknom programa, na istem zaslonu. Prej jih je Windows postavil zgoraj levo na glavni zaslon – pri programu čez ves drugi zaslon je bilo to videti kot sesutje.

**Jasen razlog namesto »ni brezplačnega SubID« (0.9.8):**

- **Jasni razlogi namesto »ni brezplačnega SubID«:** ko stran v trgovini ne ponuja ničesar za dodati, seznam zdaj pove, zakaj: *stane denar (17,49€, -75%)* pri igrah, ki so samo znižane ali na brezplačnem vikendu, *zgodnji dostop brez možnosti nakupa – novim igralcem se ne prodaja več*, *umaknjeno iz prodaje*, *še ni izšlo (kmalu)*, *brezplačno igranje samo prek odjemalca Steam* ali *na strani trgovine ni možnosti nakupa – umaknjeno ali se v vaši regiji ne prodaja*. Plačljivi naslovi pristanejo v skupini *stane denar* in se po enem tednu znova preverijo.
- Prej preskočeni vnosi obdržijo staro besedilo, dokler ne uporabite *Znova poskusi preskočene*.

**Zgodnji dostop, zaprti preizkusi, o omejitvi odloča Steam (1.0.0):**

- **Zgodnji dostop je zdaj prepoznan:** 0.9.8 je pri Idle Medieval Tavern še vedno pisala »ni brezplačnega SubID«. Razlog: vsaka stran trgovine Steam vsebuje slogovno pravilo, ki omenja okvirček za nakup, tudi če ga stran sploh nima, preverjanje pa ga je imelo za pravega. Zdaj šteje samo pravi, zato na seznamu piše *zgodnji dostop brez možnosti nakupa – ni več v prodaji za nove igralce*. Če `/api/appdetails` o aplikaciji ne ve ničesar (umaknjene igre), se prebere tudi sama stran trgovine, namesto da bi pisalo »za vaš račun ni strani v trgovini«.
- **Zaprti playtesti:** Gridiron, NightSpawn in podobne strani ponujajo samo *Request access* – na seznamu zdaj piše *zaprti playtest – samo prek »Request access« na strani trgovine*.
- **O omejitvi odloča Steam, ne naš števec:** lastni števec (približno 30 na 90 minut) Steamovo omejitev samo ugiba; ročno dodajanje in drugi program ga lahko prehitita (kazal je 32/30, čeprav je ročno dodajanje še delovalo). Ko pravi »polno«, se naslednji paket vseeno poskusi: če ga Steam sprejme, odslej odloča Steam, dokler omejitve ne sporoči sam; šele potem se začne premor.

**Vrstni red prevzemanja = vrstni red seznama (1.0.3):**

- **Najprej vidni vrh:** pri *Store scan: newest* in seznamu, razvrščenem po dosežkih, so se prevzemali najnovejši naslovi (pogosto brez znanega števila dosežkov, torej daleč spodaj), vrh seznama pa se ni nikoli premaknil. Zdaj se paketi prevzemajo natanko v vrstnem redu s seznama: naslov na vrhu se preveri, doda in zapusti seznam *Odprto*, potem se pomakne gor naslednji.

**Stran za prijavo, čeprav ste prijavljeni = omejitev aktivacij (1.0.5):**

- **Nič več napačnega »seja je potekla«:** po približno 30 prevzemih v nekaj minutah je Steam na naslednje odgovoril s pošiljanjem na svojo prijavno stran – sama prijava pa je bila v redu (preverjanje je vsakič reklo *prijavljeni*). Program je to imel za poteklo sejo, jo vedno znova obnavljal in na koncu prosil za nove piškotke. Zdaj preveri prijavo: prijavljeni, a poslani na prijavno stran = Steamova omejitev aktivacij, zato se začne običajni premor, seja pa ostane pri miru.

## Steamova omejitev

Steam dovoli približno **30 aktivacij v 90 minutah** (drseče okno). Program jih šteje sam (`free_window_limit` / `free_window_minutes`, nastavljivo) in med premorom (privzeto 91 minut) čaka, namesto da bi razbijal po Steamovih vratih.

## Pojasnjene napake

Vsak Steamov odgovor (vseh 84 kod izida nakupa) je prikazan z razumljivimi besedami in razvrščen v skupine (omejitev, že v lasti, regijska zapora, …). **HTTP 403 pri veljavni prijavi** = ta paket je blokiran in se preskoči. Če je paket zavrnjen, odločijo naključni drugi (`free_random_checks`, privzeto 2): če eden uspe, se zavrnjeni paket preskoči, sicer program naredi premor. Ročno: desni klik › *Preskoči* / *Poskusi znova*.

**Ni interneta (0.8.9):** če Steam sploh ni dosegljiv, to ne šteje kot zavrnitev. Program pokaže *Ni interneta*, počaka, da se povezava vrne, in nato znova poskusi isti paket. Izpadi zato nikoli ne sprožijo premora ali samodejnega preskoka.

## Samo prevzemanje (od 1.0.5)

*Zaženi* samo prevzema pakete. Z vklopljeno neskončno zanko (`pipeline_loop`) se naslednji paketi po premoru vzamejo samodejno. Dosežki in čas igranja se zaženejo ločeno, vsak na svojem zavihku; prejšnja samodejna veriga (znova naloži knjižnico → dosežki → čas igranja) je bila odstranjena v 1.0.5.

## Čuvaj (0.6.9)

Vsakih N ur preveri, ali so nova darila (`free_watch_hours`, 0 = izklopljeno), in jih prevzame (ali samo sporoči).

## Čiščenje brezplačnih licenc (0.7.0)

Našteje brezplačne licence na vašem računu z vrsto (igra, demo, DLC, programska oprema) in dosežki. Odstranite tiste, ki jih ne želite (npr. vse demo različice). **Igre z dosežki so zaščitene** že privzeto.

**Zakaj so brezplačni paketi nenadoma kazali ~29.000 vnosov namesto ~24.700?** Do 1.4.4 je katalog vsega Steama dodal približno 4.600 napovedanih, a še neizdanih (*Kmalu*) iger, ki jih Steam označuje kot brezplačne. Demo različice niso bile dodane. Od 1.4.5 ostanejo v predpomnilniku in se pokažejo šele, ko izidejo.

## Brezplačne igre v drugih trgovinah (2.6.4)

Pogleda, kaj podarjajo Epic, GOG in Prime Gaming, in vam to pove. Prijava v te trgovine ni potrebna in nič se ne prevzame namesto vas: gumb odpre stran trgovine, preostalo je vaše. Prime potrebuje plačano članstvo Amazon Prime, Amazon pa ne navede končnega datuma.

- **En seznam za tri trgovine:** *Brezplačni paketi → Epic, GOG, Prime* pokaže, kaj Epic, GOG in Prime Gaming trenutno podarjajo, do kdaj in kaj je napovedano. En klik odpre stran v trgovini.
- **Pove vam pravočasno:** nove brezplačne igre se sporočijo na računalniku, na telefonu in po želji v Discordu in podobnih. Pod »Napredno« lahko dodate opomnik pred koncem in napovedane igre. Kar odkljukate, se nikoli več ne omeni.
- **Brez prijave, brez prevzemanja:** program bere samo javne strani trgovin. Prevzem igre ostane vaša naloga; predstavljajte si ga kot prijatelja, ki zavpije »zastonj pica«, a vam je ne prinese domov.
- **Pošteno glede Prime:** Amazon navede samo dan, ko se igra začne, nikoli konca, zato na seznamu piše »konec ni naveden«. Igre Prime potrebujejo plačljivo članstvo Amazon Prime.
