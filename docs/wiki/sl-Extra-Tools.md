# Dodatna orodja

Poleg idlanja program prinaša majhno škatlo z orodjem. Večina je v **⚙ Nastavitvah** ali na zavihku **🎁 Brezplačni paketi**.

## 🃏 Zbirateljske karte (0.7.1)
Idla igre, ki še dajejo karte, in vsakih 20 minut preveri vašo stran značk (`cards_check_minutes`). Privzeto 4 igre hkrati (`cards_parallel`). Potrebuje prijavo za brezplačne pakete.

1.6.1: **Karte zbirajte v svojem vrstnem redu:** sedem vrstnih redov (najmanj kart, najmanj igrano, naključno …) in ogrevanje po želji, ki najprej hkrati poganja veliko iger, dokler ne morejo dajati kart.

### Vse odprte zbirateljske karte v enem zamahu, s sporočilom, ko karta prispe (3.0.4)

- **Ena za drugo:** gumb »Zbirateljske karte« ob seznamu časa igranja predela vse igre, ki še imajo karte. Igre pod 3 urami se najprej skupaj ogrejejo, potem vsaka teče sama do zadnje karte, se zapre in začne se naslednja. Z več igrami hkrati Steam skoraj ne daje kart.
- **Vidite, kdaj je karta tu:** vsaka igra pokaže, koliko kart je še ostalo in približno kdaj pride naslednja. Seznam hrani, kaj je prispelo, z imenom in časom, vaš telefon pa dobi sporočilo: za vsako karto, za vsako končano igro, samo na koncu ali nikoli. Aplikacija za telefon ima za to stran, ki obhod tudi zažene in ustavi.
- **Čas igranja in dosežki medtem čakajo** in potem nadaljujejo sami, zato v tem času ne nabirajo ur. Če tega ne želite, izklopite »Medtem začasno ustavi čas igranja in dosežke«; karte potem prihajajo počasneje.
- **Vaše številke ostanejo:** če ste število iger ali ogrevanje že prej spremenili, je izbrano »Moje številke«. Vsi drugi dobijo »V enem obhodu (priporočeno)« namesto štirih iger hkrati.

### Čuvaj kart (3.3.1)

- Nova igra pogosto prinese zbirateljske karte, ki jih nihče ne zbira, dokler kdo ne pritisne Zaženi. Čuvaj kart vsakih nekaj ur prebere stran z vašimi značkami in zbiranje zažene sam. Potrebuje spletno prijavo (sessionid in steamLoginSecure). Če ga ustavite ročno, pusti te igre pri miru, dokler ne pridejo nove karte.
- **Izklopljen, dokler ga ne želite:** izberite, kako pogosto pogleda, ali zbira ali vam samo pove, ali štejejo vse odprte karte ali samo nove, koliko jih mora čakati in ali ima tekoči čas igranja prednost.
- Karte potrebujejo več kot dve uri igranja, s tem pa pravica do vračila denarja ugasne. Ko je zaščita vračila vklopljena, čuvaj čaka; ročni zagon vedno vzame vsako igro.
- **Tudi v Androidu in na iPhonu:** stran z zbirateljskimi kartami pove, kdaj je računalnik nazadnje pogledal, kdaj pogleda znova in zakaj čaka. Tudi vse nastavitve so tam.

## 🛒 Inventar in tržnica (1.6.1)
- **Inventar in tržnica** (ob zbirateljskih kartah): vsi vaši predmeti Steam z najcenejšo ponudbo, kar dobite po Steamovih pristojbinah, njihovo vrednostjo v draguljih in tem, ali več prinese prodaja ali dragulji. Značke pokažejo, katere karte manjkajo in koliko stanejo. Vaše ponudbe se primerjajo z najcenejšo.
- **Manjkajoče karte pri botu za menjavo:** seznam značk pokaže, katere manjkajoče karte ima na zalogi bot strani SteamCardExchange. Odprite nabor in vsaka manjkajoča karta pokaže zalogo in ceno v kreditih. To se samo pokaže in poveže, program nikoli ne pošlje ponudbe za menjavo. Ena zahteva zajame vse igre in se hrani 6 ur. Izvede se samo, ko to želite, brez prijave in podatkov o računu. Filter, omejitve in samodejno poizvedovanje so nastavljivi (`market_trade_*`). (1.9.1)
- **Prodaja šele po vašem soglasju:** izklopljena je, dokler je ne dovolite. Potem vidite natančen seznam s cenami in ga potrdite, Steam pa v svoji aplikaciji za telefon vpraša še enkrat. En izvod vsakega predmeta in vse bleščeče karte ostanejo, dragi predmeti se ponudijo samo po eden naenkrat, obstaja dnevna omejitev, prodaja, katere odgovor se je izgubil, pa se nikoli ne ponovi.
- **Nastavljivo:** cenovno pravilo, najnižja cena, premori, omejitve in drugo (`market_*`, `cards_order`, `cards_warmup_*` v `config.json`). Preizkušeno z vzorčnimi podatki, še ne s pravo prodajo v Steamu.

### Več za karte in tržnico (1.8.9)
- **Najvišje nakupno naročilo:** inventar pokaže, koliko bi nekdo za predmet plačal prav zdaj. *Prodaj nakupnim naročilom* takoj proda po tej ceni, a šele od deleža najcenejše ponudbe, ki ga nastavite (privzeto 70 %).
- **Nove cene za lastne ponudbe:** program po vašem cenovnem pravilu izračuna nove cene in staro ter novo pokaže drugo ob drugi. Spremeni se samo, kar potrdite. Nastavite, kako daleč sme cena pasti, od katere starosti in od katere razlike se je dotakne.
- **Paketi kart:** nov zavihek pokaže, za katere igre lahko izdelate pakete, koliko draguljev stanejo in ali se to izplača. Pakete izdelajte in odprite kar tam, po predogledu in vašem soglasju. Ker ničesar od tega ni mogoče razveljaviti, je oboje izklopljeno, dokler ne dovolite.
- **Preizkušeno samo z vzorčnimi podatki:** nič od tega še ni bilo preizkušeno na pravem računu Steam. Začnite z enim poceni predmetom.
- **»Niste prijavljeni«, čeprav ste:** Steam za svoje strani skupnosti izda posebno prijavo. Program jo zdaj pridobi sam prek svojega prijavnega okna; prej je pošiljal prijavo trgovine, ki jo Steam tam zavrne. Zbiranje kart in štetje brezplačnih predmetov razprodaje v pomočniku za dogodke sta imela isti vzrok. Če program še nima shranjenega prijavnega okna, se prijavite še enkrat.

### Inventar kot lastna stran (1.9.3)
- **Vse v enem seznamu:** nova stran *Inventar* v glavnem oknu skupaj pokaže vse vaše inventarje Steam: karte, ozadja, emotikone, pakete kart in predmete vaših iger. Vsakega z vrednostjo po Steamovih pristojbinah, kot seznam ali sešteto po igrah, s filtri za igro, vrsto, stanje in ceno.
- **Izpraznite vse:** *Prodaj vse prikazano* ponudi, kar pusti vaš filter. Prej vidite vsak predmet, število kosov in koliko dobite po pristojbinah; brez vašega da se nič ne proda. Glede na račun Steam potem zahteva, da vsako ponudbo potrdite v njegovi aplikaciji za telefon. Program vam to pove, a tega ne more narediti namesto vas.
- **Priljubljeno ostane varno:** *Zaščiti / sprosti* predmet obvaruje pred prodajo, pretvorbo v dragulje ali odprtjem. *Nikoli ne prodaj predmetov te igre* izpusti celo igro. Predmeti nad ceno, ki jo nastavite (privzeto 2), se ponudijo samo po eden naenkrat.
- **Lastna pravila:** najnižja cena, izvodi, ki ostanejo, vrste, dnevne omejitve, premori, stolpci in dvojni klik se nastavijo kar na strani. Okno tržnice ohrani svoja, previdnejša pravila. Seznam je mogoče shraniti kot datoteko CSV.
- **Preizkušeno samo z vzorčnimi podatki:** nič od tega še ni bilo preizkušeno na pravem računu Steam. Začnite z enim poceni predmetom.

### Zgodovina cen vse tržnice (2.4.4)
- **»Zgodovina cen vse tržnice« (privzeto izklopljeno):** naloži, koliko je vsak od približno 460.000 predmetov stal, odkar obstaja: najprej vaši, počasi in brez vaše prijave. To traja približno šest do sedem tednov delovanja in zavzame približno pol gigabajta; program oboje izračuna pred začetkom. Nadaljuje po vsakem ponovnem zagonu, mogoče ga je začasno ustaviti in počaka, medtem ko se nalaga vaš inventar ali seznam tržnice. Obseg, vrstni red, obdobje, tempo in velikost so možnosti.
- **»Kako pogosto posodabljati«:** vaši predmeti (vsak dan) in vsa tržnica (vsakih 7 dni, prej 30) imajo zdaj vsak svoj interval, od dnevnega do letnega ali samo ročno. Preden se vsa tržnica začne nalagati vsak dan, vas program opozori s številkami: približno 14 GB prenosov na mesec.
- **Enkrat naloženo, zastonj nadaljevano:** potem vsaka posodobitev seznama tržnice doda novo ceno. Pogled tržnice ima stolpec za 30 dni, graf pa se odpre, ne da bi znova vprašal Steam.

### Odvečne zbirateljske karte menjajte s prijatelji (2.6.5)
- **»Menjava kart« v inventarju:** aplikacija vaše odvečne karte primerja z javnimi inventarji prijateljev in našteje menjave ena za ena, vedno iste igre in iste vrste. Druge ljudi lahko dodate z njihovo povezavo za menjavo.
- **Samo gleda:** aplikacija ponudbe nikoli ne pošlje, sprejme ali potrdi. Pokaže natančen seznam in v brskalniku odpre Steamovo stran za menjavo; ponudbo sestavite, pošljete in potrdite sami. Sporočilo za klepet je pripravljeno za kopiranje.
- **»Menjaj karte« v nastavitvah:** kaj sme dobiti vsak, koliko izvodov ostane, bleščeče karte, končane značke, cenovna meja, izpuščene igre in premor med dvema inventarjema. V ozkem oknu inventar zdaj namesto odrezanih zavihkov pokaže seznam.

### Seznam opazovanih s cenovnim alarmom za tržnico Steam (2.6.1)
- **»Seznam opazovanih« v inventarju:** predmete dodate z desnim klikom, iz svojega inventarja ali s celotne tržnice, ali s povezavo strani na tržnici. Za vsakega izberete najnižjo in najvišjo želeno ceno, rast ali padec v odstotkih, obdobje in lasten interval.
- **Samo pove:** alarm nikoli ničesar ne kupi ali proda in Steam vpraša brez vaše prijave. Zazvoni enkrat, je spet pripravljen, ko se cena vrne, in pride na računalnik in telefon. V tihih urah počaka, da minejo.
- **»Cenovni alarm« v nastavitvah:** kako pogosto preverja, katera cena šteje, koliko zaporednih preverjanj je potrebnih, opomniki, tihe ure in premor med dvema vprašanjema. Pri veliki obremenitvi se upočasni sam.

### Inventar si zapomni vse (2.3.8)
- **Vsebina in cene ostanejo:** stran Inventar se takoj odpre s tem, kar je vedela nazadnje, tudi brez povezave ali brez prijave. Stare cene posivijo, namesto da bi izginile. Po stari ceni se nikoli nič ne proda; Steam je prej vedno vprašan znova.
- **»Zgodovina cen«:** predmet kliknite z desno tipko za graf s prodanimi kosi, 30-dnevnim stolpcem trenda in izvozom CSV. »Vrednost skozi čas« pokaže, koliko je bil vaš inventar vreden dan za dnem.
- **»Vsa tržnica« (privzeto izklopljeno):** v predpomnilnik da približno 460.000 predmetov s ceno in ponudbami, da jih je mogoče iskati. Sprašuje počasi in brez vaše prijave, si zapomni mesto in jo je mogoče začasno ustaviti. Vse meje so možnosti.

### Dnevnik sprememb za inventar (2.4.0)
- **Vsak predmet ima zgodovino (privzeto izklopljeno):** ko jo vklopite, vsako branje inventarja z datumom in uro zapiše, kaj je novo, izginilo, česa je več ali manj, kaj je dražje ali cenejše. Igra, katere inventarja Steam ne izda, ne šteje za izginulo. Časa pred vklopom ni mogoče nadoknaditi.
- **»Zgodovina«:** nov pogled našteje vse spremembe; »Kaj je bilo tu na določen dan« pokaže, kaj ste imeli na kateri koli dan in koliko je bilo takrat vredno. Predmet kliknite z desno tipko in izberite »Število in cena skozi čas« za njegov graf, seznam in izvoz CSV.
- **Kako dolgo, izberete vi:** 3, 7, 14 ali 30 dni, 3 ali 6 mesecev, 1 leto, vse ali lastno število dni; za vse predmete ali za posameznega. Krajše obdobje vpraša, preden izbriše starejše vnose. Inventar se lahko sam prebere vsakih 24 ur, zato se noben dan ne izpusti.
- **Grafi** cen in vrednosti zdaj ponujajo tudi 3, 7 in 14 dni ter 6 mesecev.

### Prodajte ves inventar s svojo hitrostjo (3.2.5)

- **Hitrost določite vi:** pred začetkom prodaje predogled vpraša, kako pogosto naj se predmet ponudi: vsakih 5, 10, 15, 30 ali 60 sekund ali katero koli število od 2 sekund do 1 ure (privzeto 10). Takoj pokaže, koliko časa vse traja in kdaj je končano.
- **Da Steam Guard dohaja:** če želite, po določenem številu predmetov naredite daljši premor, počakajte, dokler je preveč ponudb še nepotrjenih, in izberite vrstni red (kot v seznamu, najdražje ali najcenejše najprej, igra za igro). Potrjevanje ostane pri vas, v aplikaciji Steam.
- **Kadar koli začasno ustavite:** vrstica pokaže, kaj je ponujeno, kdaj sledi naslednji predmet in koliko časa še traja. Sredi dela lahko začasno ustavite, nadaljujete, ustavite ali spremenite hitrost. Kar je že ponujeno, ostane ponujeno.
- **Android in iPhone:** medtem ko računalnik prodaja, začetna stran pokaže isto s premorom, ustavitvijo in hitrostjo. Telefon prodaje nikoli ne začne in nikoli ne potrdi.

## 🧩 Kupi manjkajoče karte (3.2.7)
Izračuna, koliko posameznih kart še potrebujete do izbrane ravni značke, in odpre stran Steama z že vpisanimi pravimi številkami. Gumb tam pritisnete sami; program nikoli ničesar ne kupi.

- **Pravo število vsake karte:** za značko 5. ravni potrebujete po pet vsake. Če imate 5 od 10 kart, dobite po pet vsake manjkajoče in po štiri vsake, ki jo že imate. Dodatni izvodi in ravni, ki jih vaša značka že ima, se odštejejo.
- **En nabor ali več naenkrat:** nabore izberite ročno ali sprejmite predlog, na primer samo nabore, ki ste jih začeli, samo igre z določenim številom ur, samo toliko naborov ali samo do proračuna. Nabore z eno zelo drago karto je mogoče izpustiti.
- V Steamu preverite cene in tam pritisnite gumb. Steam odda nakupna naročila in potrebuje dovolj denarja v vaši denarnici Steam. Kupljenih kart en teden ni mogoče prodati ali zamenjati. Še odprta nakupna naročila tukaj niso všteta.
- **Kje to najdete:** gumb »Kupi manjkajoče karte« v inventarju, med brezplačnimi orodji in v oknu *Inventar, značke in tržnica*. »V košarico pri Steamu« odpre Steamovo stran z vsem izpolnjenim; če ne gre na eno stran, si strani sledijo druga za drugo.
- **Tudi v Androidu in na iPhonu:** »Kupi manjkajoče karte« v statistiki in na strani zbirateljskih kart. Računa računalnik, telefon odpre Steamovo stran v svojem brskalniku, kjer morate biti prijavljeni.
- **Vsi, ne samo prvih deset:** računalnik zdaj po malem bere cene vseh ustreznih naborov, naj bo telefon odprt ali ne. Sprašuje dovolj počasi za Steam, zato dolg seznam traja nekaj ur, po ponovnem zagonu pa nadaljuje, kjer se je ustavil. (3.9.8)
- **Stara cena ostane vidna, z datumom:** prej je po šestih urah izginila in se vrnila kot »cena neznana«. Košarica se še vedno nikoli ne polni s starimi cenami; računalnik najprej znova vpraša Steam. (3.9.8)
- **Vidite, kako daleč je:** računalnik in telefon pokažeta na primer »120 od 507« in povesta, zakaj cena še manjka. (3.9.8)
- **Dokončajte, kar ste začeli:** seznam zdaj pokaže samo, kar še manjka do naslednje značke vsakega nabora, zato od 22 kart na nabor ostane peščica. Število do izbrane ravni značke je oddaljeno en dotik. (4.0.1)
- **Razvrstite po svoje:** najmanj manjkajočih kart, najcenejši, največ igrani ali po imenu, zdaj tudi na telefonu. (4.0.1)
- **Kaj prinese:** stran pove, koliko značk in približno koliko denarja je treba za naslednjo raven Steam ter koliko XP dajo vsi odprti nabori skupaj. Popolni nabori in karte, ki jih lahko še dobite brezplačno, se štejejo posebej. (4.0.1)

## 🏅 Vaša raven Steam in najcenejša pot navzgor (3.3.5)

- **Kje ste:** okno »Raven Steam« na zavihku Brezplačni paketi pokaže vašo raven, vaše XP in koliko jih manjka. Pove tudi, od kod so vaši XP in kaj vam prinese višja raven: več prostora na seznamu prijateljev, novo vitrino vsakih deset ravni in pogostejše pakete kart.
- **Najcenejša pot navzgor:** izberite naslednjo raven, naslednjo polno desetico ali lastno raven. Program izbere značke, katerih manjkajoče karte stanejo najmanj, na začetek postavi tiste, ki jih lahko s kartami, ki jih že imate, izdelate brezplačno, in sešteje ceno.
- **Vaša pravila:** cenovna omejitev za eno raven značke in ena za vse skupaj, kako visoko sme značka, z bleščečimi kartami ali brez njih. Igre, ki vam še dajejo karte, so izpuščene, razen če jih želite zraven.
- **Nič se ne kupi samo:** odpre se Steamova lastna stran z manjkajočimi kartami in gumb tam pritisnete vi. Pred naslednjim nakupom se ta nabor prebere znova, da se nič ne kupi dvakrat.
- **Tudi v Androidu in na iPhonu:** stran »Raven Steam« v knjižnici pokaže raven, cilj in seznam. Telefoni, ki smejo upravljati računalnik, lahko naročijo, naj znova vpraša Steam in poišče cenejše nabore. Na računalniku izberete, kateri telefoni jo vidijo.
- Potrebuje vaš spletni ključ API Steam in javen profil, za pot s kartami pa vašo prijavo na Steamovem spletnem mestu. Če želite, program redno pogleda in vam pove za vsako novo raven; to je izklopljeno, dokler ne vklopite.
- **Nič več praznega seznama brez besede (3.7.5):** če pot do naslednje ravni ne ponudi ničesar, program in aplikacija za telefon zdaj povesta, zakaj in kaj pomaga, na primer ker so vaše značke dokončane ali ker igre še dajejo brezplačne karte. Če Steam stran znova prezida, povesta tudi to.

## 🩺 Preverjanje Steama opazi, ko Steam kaj spremeni (3.3.7)

- **Kaj počne:** Steam svoje strani včasih predela brez besede in potem kakšen seznam v tem programu ostane prazen. Okno »Preverjanje Steama« na zavihku Brezplačni paketi Steamu postavi 26 vprašanj, ki jih program postavlja tudi sicer, in pri vsakem pokaže, ali je odgovor pričakovan in kaj ga potrebuje.
- **Pove vam, kaj je zares narobe:** je Steam kaj spremenil, je vaša prijava potekla, vaš spletni ključ API ni sprejet, je vaš profil zaseben ali Steam za trenutek ne dela? Vsaka vrstica ima razlago s preprostimi besedami in pove, kaj lahko naredite.
- **Poročilo za kopiranje:** en gumb izid kopira kot besedilo, da se popravilo lahko začne na pravem mestu. Ne vsebuje ključa, imena računa ali česar koli iz vaših odgovorov.
- **Samo od sebe, če želite:** program redno pogleda in vam pove, ko Steam odgovarja drugače, in znova, ko spet deluje. Oglasi se samo, če drugi pogled najde isto, zato kratko kolcanje ostane tiho. To je izklopljeno, dokler ne vklopite.
- **Tudi v Androidu in na iPhonu:** stran »Preverjanje Steama« v knjižnici pokaže vsako vrstico, najprej tisto, kar si je treba ogledati. Telefoni, ki smejo upravljati računalnik, lahko preverjanje zaženejo. Na računalniku izberete, kateri telefoni ga vidijo.
- Samo bere: nič se ne kupi, proda ali spremeni. Vprašanja, ki potrebujejo vaš ključ ali prijavo, so izpuščena, če ju ni, in vsako lahko odkljukate.

## 💖 Seznam želja in alarm za ponudbe (0.7.5)
*Seznam želja …* na zavihku Brezplačni paketi: vaš seznam želja z današnjimi cenami, popusti in koncem znižanja. **Alarm za ponudbe** preverja vsakih N ur (`wishlist_check_hours`) in zapiše vrstico v dnevnik, ko igra doseže vaš najmanjši popust (`wishlist_min_discount`, privzeto 50 %) ali cenovno mejo (`wishlist_max_price`). Vsaka cena se sporoči enkrat.

### Želene cene za vaš seznam želja (3.3.3)

- **Povejte svojo ceno:** vsaka igra na vašem seznamu želja lahko dobi lastno ceno, najmanjši popust ali »samo po najnižji ceni«. Ko je to izpolnjeno, izveste. Vse druge igre sledijo vašim splošnim pravilom, posamezne pa je mogoče utišati.
- **Je res poceni?** Seznam pokaže najnižjo ceno ob današnji ceni. Z vašim brezplačnim ključem IsThereAnyDeal je to najnižja cena, ki jo je Steam kdaj zahteval; brez njega program uporabi cene, ki jih je videl sam.
- **Povedano enkrat in pravočasno:** sporočilo na računalniku, telefonu in po želji v Discordu in podobnih, za vsako ponudbo enkrat. Če želite, dobite tudi opomnik nekaj ur pred koncem ponudbe. Doslej je bila samo vrstica v dnevniku. Program nikoli ničesar ne kupi.
- **Tudi v Androidu in na iPhonu:** stran »Seznam želja in alarm za ponudbe« v knjižnici pokaže cene, najnižje cene in konec ponudbe, z iskanjem in filtri. Telefoni, ki smejo upravljati računalnik, lahko tam nastavijo želene cene. Na računalniku izberete, kateri telefoni vidijo seznam, telefon pa ne hrani ničesar.

## 📅 Koledar izidov (2.8.1)
Pokaže, kdaj izidejo igre z vašega seznama želja v Steamu, in vam to pove vnaprej. Steam za nekatere igre navede natančen dan, za druge samo mesec, četrtletje ali leto; te so pod mesecem, saj si koledar dneva nikoli ne izmisli. Prijava ni potrebna, seznam želja pa mora biti javen ali pa vnesen spletni ključ API.

- **Vaš seznam želja kot koledar:** *Brezplačni paketi → Koledar izidov* pokaže vsako igro na dan, ko izide, s sliko, mesec za mesecem ali kot seznam z odštevanjem. En klik odpre stran v trgovini.
- **Pove vam pravočasno:** sporočilo dobite dan prej, ko igra izide, ko je datum napovedan in ko je prestavljen. Na računalniku, na telefonu in po želji v Discordu in podobnih. Posamezne igre je mogoče utišati.
- **Nikoli si ne izmisli dneva:** če Steam navede samo mesec, četrtletje ali leto, igra stoji pod mesecem namesto na izmišljenem dnevu.
- **Vzemite ga s seboj:** vse točne dneve je mogoče shraniti kot datoteko koledarja za Google Koledar, Outlook ali telefon. Prijava ni potrebna, seznam želja pa mora biti javen ali vnesen spletni ključ API.

## 📰 Novice o vaših igrah (3.2.4)
Popravki in novice ustvarjalcev vaših iger, kot jih objavi Steam. Prijava in ključ nista potrebna. Steam se sprašuje igro za igro: pogosto za tisto, kar igrate, redko za preostalo.

- **En seznam za vse vaše igre:** gumb »Novice vaših iger« na strani *Statistika* pokaže popravke in obvestila iger, ki jih imate, najnovejše najprej. Samo popravki, samo neprebrano, samo igre z zvezdico ali iskanje. Besedilo berete kar v programu, v svojem jeziku, kjer so ga ustvarjalci prevedli. Desni klik na tekočo igro odpre njene lastne novice.
- **Pove vam, kadar to želite:** svojim najljubšim igram dajte zvezdico in dobili boste sporočilo, ko se pojavi kaj novega, na računalniku, telefonu in po želji v Discordu in podobnih. Več objav se združi v eno sporočilo.
- **Nežno do Steama:** brez prijave in brez ključa. Program sprašuje igro za igro, največ 240-krat na uro: pogosto za to, kar igrate, redko za ostalo. Pri veliki knjižnici traja dan ali dva, da je vsaka igra enkrat vprašana. Nastaviti je mogoče, kako pogosto in za katere igre.
- **Android in iPhone:** isti seznam se odpre s strani *Knjižnica* v aplikaciji, vsaka stran igre pa vodi do svojih novic. Kar preberete na eni napravi, je prebrano na vseh.

## 🔑 Unovčevanje ključev (0.7.4)
Naenkrat prilepite veliko ključev Steam; program jih unovči drugega za drugim in upošteva Steamovo omejitev. Seznam izidov (`keys_redeemed.json`) ključe hrani samo **zakrite**.

## 💾 Shranjene igre (0.7.8)
Našteje vsako igro s shranjenimi igrami iz Steam Cloud na tem računalniku. Izbrane ali vse igre varnostno kopirajte kot ZIP, obdržite najnovejših N na igro (`savegame_keep`), obnovite poljubno varnostno kopijo. Pred vsako obnovitvijo se najprej varnostno kopirajo trenutne datoteke. Za selitev shranjenih iger na drug računalnik: kopirajte mapo varnostnih kopij, jo tam izberite in obnovite.

**Mesta shranjenih iger zunaj Steam Cloud (1.3.9):** z zbirko podatkov Ludusavi (odprti manifest, prenesen na zahtevo, v predpomnilniku, tedensko posodobljen po ETagu) okno najde shranjene igre tudi v AppData, Dokumentih, mapi igre in registru. Vsako mesto se shrani prenosljivo (`<winAppData>/…`), zato obnovitev deluje tudi na drugem računalniku. Možnosti: katere igre, mesta shranjevanja in nastavitev, drugi sistemi, Proton, register, varnostne zavore, več map z igrami – osnovni pogled in »Napredno«. Licenca: Ludusavi Manifest MIT, podatki PCGamingWiki CC BY-NC-SA 3.0.

**Urejevalnik shranjenih iger (1.4.1):** *✏ Uredi shranjeno igro…* odpre datoteke izbrane igre in spreminja posamezne vrednosti: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs v registru in z gzip/zlib stisnjene shranjene igre v njihovem zapisu, vse drugo šestnajstiško (iskanje številk in besedila, menjava bajtov). Zapišejo se samo spremenjene vrednosti, drugo ostane bajt za bajtom enako. Pred vsakim shranjevanjem se datoteka kopira v `savegames/editor/<AppID>/` (*Razveljavi* jo vrne); če je igra datoteko medtem spremenila, se ne zapiše nič. Igro prej zaprite. 22 možnosti (`save_editor_*`).

**Nov glavni zavihek *💾 Shranjene igre* (1.4.7):** vsaka igra vaše knjižnice na enem seznamu, ob njej shranjene igre, najdene na tem računalniku (mape Steam Cloud in mesta Ludusavi): vir, datoteke, velikost, zadnja sprememba in dosedanje varnostne kopije. Iščite po imenu ali AppID, pokažite vse igre, samo tiste s shranjenimi igrami ali samo tiste brez njih, in razvrstite po imenu, zadnji spremembi, velikosti ali AppID – ne glede na to, kaj se idla. *✏ Uredi shranjeno igro…*, *💾 Varnostno kopiraj zdaj*, *📂 Odpri mapo* in *Pokaži mesta* veljajo za izbrano igro; *📄 Odpri poljubno datoteko…* odpre shranjeno igro, ki je iskanje ni našlo. Prej je bil urejevalnik shranjenih iger štiri klike globoko pod *Nastavitve → Dodatki → Shranjene igre*. *✏ Uredi shranjeno igro…* takoj odpre urejevalnik za to igro, *🗂 Shranjene igre …* pa okno varnostnih kopij z že izbrano igro. Nastavljivo: samodejno iskanje ob odprtju zavihka, prikaz shranjenih iger za igre, ki jih ni v knjižnici, prikaz varnostnih kopij in kaj naredi dvojni klik (uredi, pokaži mesta, odpri mapo, varnostno kopiraj). Shranjeno v `config.json` (`savetab_*`).

**Shranjene igre z razumljivimi besedami, meni goljufij in modifikacije (1.5.7):**
- **Denar namesto čačk:** denar, izkušnje, piškotki ali krogle so prikazani kot navadne vrednosti s hitrimi gumbi (+1.000.000, ×10, največ) in pripravljenimi goljufijami, kot sta »popravi vse« ali »vse spretnosti«. Prve igre: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Goljufije in razumljivo besedilo:** ta novi gumb na zavihku Shranjene igre našteje tudi kode, konzolne ukaze in zagonske možnosti, ki jih imajo igre same (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, skupaj 20 iger), in na mesto postavi končano shranjeno igro (Tomb Raider 2013, Just Cause 2).
- **Modifikacije iz njihovih repozitorijev na GitHubu:** nameščene, posodobljene in odstranjene z enim klikom, prva je Buckshot Mod Menu. Namestitveni program se zažene samo, če se njegova kontrolna vsota ujema s tisto, ki jo navede GitHub.
- **Samo brez povezave:** spletne igre in igre z zaščito proti goljufanju ostanejo zaklenjene. Vsaka shranjena igra se pred spremembo varnostno kopira in potem znova prebere. Vrednosti pri tovornjakih so bile preverjene s pravimi shranjenimi igrami, v tekoči igri pa še ne. Možnosti: `cheats_*` v `config.json`, vključno z lastnimi opisi iger.

**Shranjene igre za igre, ki niso iz Steama, varnejše shranjevanje v registru (2.5.5):**
- **Igre, ki niso iz Steama:** zavihek *Shranjene igre* zdaj najde tudi shranjene igre tistih, ki ste jih v Steam dodali sami, in iger v mapah, ki jih navedete. Poišče jih v podatkovni zbirki Ludusavi (približno 2.700 iger, ki jih ni v Steamu, in tiste, ki so tudi drugje).
- **Lastne igre:** za vse, česar ne pozna noben seznam, vpišite ime in izberite mape ali datoteke. Varnostno kopiranje in obnovitev delujeta kot pri vsaki drugi igri. Celi pogoni in mape, kot so Dokumenti, so zavrnjeni.
- **Varna obnovitev shranjenih iger v registru:** pred obnovitvijo se zdaj varnostno kopirajo tudi trenutni ključi registra, vprašanje pa jih našteje. Zapišejo se samo ključi, ki jih zbirka pripisuje tej igri; vse drugo v kopiji ostane zunaj. Če je kakšen del kopije pokvarjen, se ne spremeni prav nič.
- **Nič več polovičnih vrednosti:** igre Unity nekatera števila hranijo v nenavadni obliki, ki so jo kopije prej prerezale na pol. Zdaj se ohranijo bajt za bajtom. Nove možnosti: tudi ključi za vse uporabnike, obdržati novejše vrednosti ali obnoviti natančno, omejitev velikosti. Shranjene igre v registru pri igrah, ki v Linuxu tečejo prek Protona, še niso zajete.

### Shranjene igre se varnostno kopirajo same (3.3.4)

- **Igraj, nehaj, shranjeno:** ko nehate igrati igro, program kopira njene shranjene igre. Prej jih primerja z zadnjo varnostno kopijo, zato se nič ne kopira dvakrat, če se ni nič spremenilo.
- **Pospravlja za seboj:** za vsako igro ostane pet samodejnih varnostnih kopij ali kolikor želite. Nastavite lahko tudi starost in omejitev prostora, ki ga zasedejo. Najnovejša vedno ostane, varnostne kopije, ki ste jih naredili ročno, pa se s tem nikoli ne izbrišejo.
- **Vaša pravila:** vse igre, samo nekatere ali vse razen nekaterih. Če želite, varnostno kopira tudi ob zagonu igre ali vsakih nekaj minut med igranjem. Gumb »Varnostno kopiraj, kar se je spremenilo« to naredi takoj za vse igre. Slišite samo, ko gre kaj narobe, po vsaki varnostni kopiji ali nikoli.
- **Tudi v Androidu in na iPhonu:** stran »Shranjene igre« v knjižnici pokaže, katere igre imajo varnostne kopije, od kdaj in kako velike. Telefoni, ki smejo upravljati računalnik, lahko tam zaženejo varnostno kopiranje. Nobena datoteka nikoli ne gre na telefon, varnostne kopije pa se obnovijo samo na računalniku.
- Deluje, medtem ko program teče, za igre, ki jih zaženete prek Steama. Na Macu Steam ne pove, katera igra teče, zato tam deluje samo gumb. Izklopljeno je, dokler ne vklopite v nastavitvah.

## 💽 Prostor na disku in namestitve (0.7.6)
Vsaka mapa knjižnice Steam s prostim prostorom, vsaka nameščena igra po velikosti in datumu zadnjega igranja, *Odpri mapo*, *Odstrani v Steamu*. **Ostanki** (predpomnilnik senčilnikov, datoteke Delavnice, opuščeni prenosi iger, ki jih ni več) gredo samo v **koš** – nikoli izbrisani za vedno in nikoli mapa igre.

### Katere igre lahko gredo, ko je pogon poln (3.4.0)

- **Idlanje ni igranje:** Steam vsaki igri, ki je bila idlana, zapiše »nazadnje igrano: danes«. Program najprej odšteje svoje lastno idlanje, zato vidite, česa se zares že leta niste dotaknili.
- **Samo toliko, kolikor je treba:** poveste, koliko GB naj bo prostih. Program označi ravno dovolj iger za to, najprej velike, ki jih že dolgo niste igrali, pred tem pa prešteje, kar je Steam pozabil izbrisati.
- **Odstranjuje Steam:** vi izberete, Steam pri vsaki igri še enkrat vpraša. Seznam pokaže, katere igre imajo varnostno kopijo shranjene igre, en gumb pa prej naredi manjkajoče. Igro lahko idlate, ne da bi jo namestili.
- **Vaša pravila:** opozorilo pod določenim številom GB ali deležem pogona; najprej predlagane največje, najdlje neigrane ali najmanj igrane; pred kratkim igrane, nove in pogosto igrane igre ostanejo; posamezne igre in pogone je mogoče izpustiti za vedno.
- **Tudi v Androidu in na iPhonu:** stran »Sprosti prostor« v knjižnici pokaže vsak pogon in isti seznam. Telefoni, ki smejo upravljati računalnik, lahko igro zaščitijo. S telefona ni mogoče ničesar odstraniti.
- Seznam je v oknu »Namestitev in prostor na disku« na zavihku »Sprosti prostor«. Sporočilo o skoraj polnem pogonu je izklopljeno, dokler ga ne vklopite, pod »Sprosti prostor na polnih pogonih« v nastavitvah. Odšteti je mogoče samo idlanje, ki ga je ta program zapisal.

## 🗂 Urejanje zbirk (0.8.0, po želji)
Po pravilih, ki jih označite, gradi dodatne zbirke Steam: žanr, skupine po času igranja, nameščeno, brezplačne licence, 100 % dosežkov. **Privzeto se ne zgodi nič.** Vaših zbirk se nikoli ne dotakne – program piše samo zbirke s svojo predpono v imenu (`SIA · `). Steam mora biti zaprt; prej se naredi varnostna kopija, *Obnovi varnostno kopijo* vse razveljavi.

### Zbirke, ki se po pravilih polnijo same (1.5.3)
- **»Vse demo različice«, »vse s 100 % dosežkov«, »vse z oceno 90 % ali več«:** v *🏷 Uredi zbirke* vsako pravilo polni eno zbirko Steam – ali po eno za žanr, glavno oznako, oceno, vrsto, leto izida ali razvijalca.
- **Predloge in urejevalnik pravil:** 16 pripravljenih pravil pod *Iz predloge* ali vaša iz 28 pogojev (vrsta, žanr, oznake, ocena, dosežki, čas igranja, cena, Steam Deck, lastne zbirke …), povezana z »vse« ali »vsaj en«. Najmanjša velikost, »samo najboljših 20« in izjeme so pod *Napredno*; število ustreznih iger se kaže v živo.
- **Nič brez predogleda in varnostne kopije:** predogled našteje vsako igro, ki pride noter (＋) ali gre ven (−), zapišejo se samo spremenjene zbirke, varnostna kopija pa se prej primerja z izvirnikom. Dokler manjkajo podatki trgovine, je zapisovanje zaklenjeno. Vaše lastne zbirke ostanejo vedno nedotaknjene.
- **V pravilih zbirk (1.9.0):** čas prehoda, odigrani delež, dnevi od zadnjega igranja in ProtonDB so novi pogoji, zato je »preverjeno za Steam Deck in krajše od 10 ur« eno pravilo. Novi predlogi sta med drugim *Osvojene* (100 % dosežkov in igrano dlje, kot traja prehod) in *Opuščene* (začete, nedokončane in več mesecev nedotaknjene). ProtonDB se vpraša za eno igro naenkrat in samo za igre, ki izpolnijo vse druge pogoje. Odgovori se shranijo. Dokler kakšna ocena manjka, je pisanje zbirk zaklenjeno, zato nobena igra ne izpade pomotoma. Časi prehoda pridejo z IGDB z vašim brezplačnim ključem ali iz časov, ki ste jih vtipkali.

## 🧹 Ostanki Steama
Odstrani prazne mape `shadercache` in osirotele registrske ključe odstranjenih iger (privzeto vklopljeno, `cleanup_steam_leftovers`). Gumba *Zdaj počisti ostanke Steama* in *Znova zaženi Steam*.

## 👥 Računi Steam (1.5.9)
- **En klik namesto prijave:** *Nastavitve → Računi Steam* naštejejo račune, ki si jih Steam na tem računalniku že zapomni. Program ustavi, kar teče, zapre Steam, nastavi drugi račun in Steam znova zažene. Gesla se nikoli ne berejo, zahtevajo ali shranjujejo.
- **Vsak račun ohrani svoje:** končane igre, zgodovina brezplačnih paketov, nastavitve časa igranja in dosežkov, izjeme, spletni ključ API in prijava v trgovino pripadajo enemu računu in se vrnejo, ko se vrnete. Kaj je ločeno, izberete vi. Če preklopi en program, mu drugi sledi.
- **Nič se ne izgubi:** obe nastavitvi Steama se pred vsakim preklopom kopirata in vrneta, če kaj spodleti, preklop, ki ga prekine sesutje, se dokonča ob naslednjem zagonu, potem pa program preveri, kdo se je zares prijavil.
- **Po preklopu** se privzeto ne zažene nič; če želite, tisto, kar je teklo prej, ali tisto, kar je na tem računu teklo nazadnje. Pod *Napredno*: čakalni časi, število varnostnih kopij, način brez povezave, zagon Steama v pomanjšanem oknu, prikaz prijavnih imen (`account_*` v `config.json`).
- Dodajanje računa: v Steamu izberite »Zamenjaj račun« (ne »Odjava«), se enkrat prijavite in obkljukajte »Zapomni si me«.

## 🎪 Dogodki Steam (1.6.2)
- **Kaj poteka in kaj je še odprto:** *Nastavitve → Dogodki Steam* pokažejo trenutno razprodajo Steam, koliko njenih brezplačnih predmetov že imate, kaj je bilo narejeno danes in datume prihodnjih razprodaj, festivalov in Next Festa.
- **Najprej opomnik:** privzeto vam program samo pove, na tem računalniku in na telefonu, vsako sporočilo pa pride enkrat. Če dovolite, gre vsak dan skozi vašo vrsto za raziskovanje, a samo, dokler razprodaja za to kaj daje, in s premorom po vsaki igri. Vzame tudi brezplačno nalepko dneva, če jo razprodaja ima.
- **Nikoli denar, točke ali glasovi:** nič se ne kupi, nobene točke se ne porabijo in glas na nagradah Steam ostane vaš. Igre iz vrste potem veljajo za ogledane. Če Steam kaj spremeni, program to pove in se ustavi, namesto da bi ugibal.
- **Veliko možnosti** pod *Napredno*: katera vrsta, koliko na dan, premor, ura dneva, katera sporočila, koliko dni prej (`event_*` v `config.json`). Oba programa si delita napredek, zato se nič ne naredi dvakrat. Preverjeno s posnemanim Steamom; koraki, ki potrebujejo prijavo, na pravem računu še niso tekli.
- Telefon potrebuje različico aplikacije 1.6.2 in sporočilo pokaže v jeziku programa za računalnik. Pomočnik teče v oknih obeh programov, v strežniškem načinu ne.

## 📸 Posnetki zaslona in datoteke Delavnice v enem oknu (1.6.3)
- **Vsak posnetek zaslona na tem računalniku:** razvrščeni po igrah, s predogledom, iskanjem, filtri in velikostjo. Imena iger prihajajo z vašega računalnika, zato to deluje tudi brez povezave.
- **Brisanje z varnostno mrežo:** Steam mora biti zaprt, program prej vpraša in vsaka slika gre v varnostno kopijo ZIP. En klik vse vrne, tudi vnos na Steamovem seznamu.
- **Izvoz in dodajanje:** slike shranite kot ZIP ali mapo z berljivimi imeni ali svoje slike PNG in JPG dodajte na Steamov seznam posnetkov zaslona. Program ničesar ne naloži ali objavi, to storite sami v Steamu.
- **Delavnica:** vsak preneseni predmet z imenom, velikostjo in stanjem: posodobljen, čaka novejša različica, manjka, odstranjen iz Delavnice. Ostanki iger, ki niso več nameščene, gredo po vprašanju v koš.
- **Možnosti:** `shots_*` in `workshop_*` v `config.json`. Doslej preizkušeno samo z izmišljenimi mapami Steam, ne s pravo.

### Posnetki zaslona se sami kopirajo v vašo mapo (3.3.8)

- **Pritisnite F12, igrajte naprej, najdite ga:** Steam posnetke zaslona skriva v mapah s številkami namesto imen. Ko nehate igrati, program kopijo vsakega novega postavi v vašo mapo, z berljivim imenom, kot je »Half-Life 2 2026-12-28 21-04-10.jpg«, in z eno mapo za vsako igro.
- **Mimogrede kopija v vašem oblaku:** izberite mapo, ki jo usklajuje Proton Drive, OneDrive ali druga storitev, in slike pristanejo tudi tam. Program sam ne nalaga ničesar.
- **Vaši izvirniki ostanejo, kakršni so:** Steamova mapa se samo bere, v vaši mapi pa se nikoli nič ne izbriše ali zamenja. Slika, ki je že tam, se ne kopira dvakrat, in kopija, ki jo zavržete, se ne vrne.
- **Vaša pravila:** vse igre, samo nekatere ali vse razen nekaterih; razvrščeno po igri, letu ali mesecu; tudi slike, ki jih že imate, ali samo nove. Program na pogonu pusti prostor, 1000 MB, če ne izberete drugače, in se oglasi samo, ko gre kaj narobe.
- **Tudi v Androidu in na iPhonu:** stran »Posnetki zaslona« v knjižnici pokaže, koliko slik ima posamezna igra in koliko jih ima kopijo. Telefoni, ki smejo upravljati računalnik, lahko naročijo kopiranje novih. Majhni predogledi na telefonu so izklopljeni, dokler jih na računalniku ne dovolite, ker lahko posnetki zaslona kažejo klepete ali imena.
- Deluje, medtem ko program teče, in je izklopljeno, dokler ne vklopite, pod »Posnetke zaslona kopiraj samodejno« v nastavitvah ali v oknu »Posnetki zaslona in Delavnica«. Slike skritih iger so izpuščene, razen če jih želite.

## 🖼️ Slike celotne trgovine Steam vnaprej (1.7.4)
- **Vsa trgovina na vašem disku:** možnost v Nastavitvah slike vseh strani trgovine Steam naloži v eno datoteko. Iskanje po trgovini in brezplačni paketi potem slike pokažejo takoj, tudi brez interneta. Privzeto izklopljeno.
- **Velikost poznate pred začetkom:** program naloži nekaj pravih slik in pove, koliko prostora in časa potrebuje ostalo. Izmerjeno decembra 2026 za vso trgovino: približno 12 GB v običajni velikosti, 3 GB v majhni, 25 GB v veliki, več ur v ozadju.
- **Vaša izbira:** vsa trgovina, samo vaša knjižnica ali samo vaš seznam želja; igre, DLC-ji, demo različice in drugo; velikost slik, mapa, omejitev v GB, hitrost in ura dneva (`spic_*`). Medtem ko igrate sami, počiva.
- **Ustavite in nadaljujte:** začasno ustavite kadar koli, po ponovnem zagonu nadaljuje, kjer se je ustavilo. Oba programa si delita datoteko in iste slike nikoli ne naložita dvakrat. Brisanje vedno prej vpraša.
- **Več pomnilnika za slike:** 256 MB namesto 64, do 8 GB (`qt_pic_memory_mb`).

## 🗃️ Pregled leta (1.9.8)
- **Osebni spis vašega računalnika:** gumb *Pregled leta* na strani statistike odpre spis s petimi stranmi: Evidenca časa, Izmene, Naloge, Priznanja, Priporočilo. Vsako stran je mogoče shraniti kot sliko.
- **Samo dokazano:** šteje zabeležene teke in čase odklepanja iz Steama, ničesar ne ocenjuje in pove, od katerega dne obstajajo podatki. Ob prvem zagonu starejše teke prebere iz lastnega dnevnika programa. Pri več računih Steam to izpusti, ker dnevnik ne pove, čigav tek je bil.
- **Zapišeta oba programa:** katera igra je kdaj tekla in kdaj je bil prevzet brezplačni paket, se zdaj za vedno hrani v eni majhni datoteki na leto v podatkovni mapi (`play_history_2026.json`). Ostane na vašem računalniku.
- **Šest možnosti:** na primer število iger na seznamu, skrivanje imen iger ali preprosti stavki namesto pomežika.

**Steam Replay (2.6.8)**

- **Šesta stran, »Steam Replay«:** pregled leta zdaj pokaže tudi, kar je preštel Steam sam: ure, igre, dosežke, zaporedne dni, ure na mesec in največ igrane igre, ob tem, kar je zabeležila aplikacija.
- **Nič ocenjenega:** Steam šteje od 1. januarja do 14. decembra na vseh vaših napravah, aplikacija samo tisto, kar je zagnala na tem računalniku. Stran to pove. Če Steam ne da številk, izveste zakaj, gumb pa Replay odpre na Steamovi lastni strani.
- **Poštena opomba:** branje je bilo preizkušeno s pravimi javnimi pregledi Replay. Zasebni Replay potrebuje vašo prijavo v Steam ali vaš spletni ključ API; to je bilo doslej preizkušeno samo s posnemanim Steamom.

## 🏆 Vitrina trofej z vašimi najredkejšimi dosežki (3.4.3)

- **Najredkejši najprej:** Steam pokaže redkost dosežka samo pri vsaki igri posebej. »Vitrina trofej« odklenjene dosežke vse vaše knjižnice združi v en seznam, z deležem igralcev, ki imajo posameznega.
- **Točke:** čim redkejši, tem več: 1 točka za tisto, kar imajo vsi, 100 točk pri 1 %, 1000 točk pri 0,1 % in manj. Vidite tudi, koliko jih imate do 1 %, 5 %, 10 %, 25 % in 100 %.
- **Trije seznami:** dosežki, igre s točkami in njihovim najredkejšim dosežkom ter kar je bilo dodano nazadnje. Po njih lahko iščete in jih shranite kot tabelo CSV.
- **Brez pomoči tega programa, če želite:** stikalo »Samo igre brez pomoči tega programa« izpusti vsako igro, v kateri je tekel način za dosežke. Kar ostane, ste si zares prislužili.
- **Sporočilo za redkega, če želite:** izberete, od koliko odstotkov naprej in ali za vse igre ali samo za tiste brez pomoči. Izklopljeno, dokler ga ne vklopite.
- **Tudi v Androidu in na iPhonu:** stran »Vitrina trofej« v knjižnici pokaže iste sezname in stikalo. Telefon od tega ne shrani ničesar.
- Odprete jo z gumbom »Vitrina trofej« na strani »Statistika«. Potrebuje vaš spletni ključ API, »Podrobnosti iger« pa morajo biti v Steamu javne. Velika knjižnica se sprašuje po malem s premori; pozneje samo igre z novimi dosežki. Posamezne igre in tiste s tisoči dosežkov je mogoče izpustiti.

## 📚 Predelajte svoj kup sramote (3.4.4)

- **Kaj še čaka:** »Kup sramote« vso vašo knjižnico razvrsti v te skupine: Nikoli dotaknjeno, Igram, Obležalo, Končano, Osvojeno, Opuščeno, Nima konca.
- **Šteje samo tisto, kar ste zares igrali:** idlanje se odšteje in dosežki, ki jih je odklenil ta program, ne štejejo. Igra s 100 %, ki je ni nikoli nihče igral, ostane na kupu.
- **Kaj končati naslednje:** igre v vrstnem redu po vaši izbiri, vsaka s preostalim časom. Vidite tudi, koliko ur vzame ves kup in kdaj ga bo konec z vašim tempom.
- **Vaša beseda velja:** stanje in čas prehoda igre lahko nastavite ročno, izpustite posamezne igre in sezname shranite kot tabelo CSV.
- **Sporočila samo, če želite:** ko končate igro in enkrat na teden ali mesec, kako je s kupom. Oboje je izklopljeno, dokler ne vklopite.
- **Tudi v Androidu in na iPhonu:** stran »Kup sramote« v knjižnici pokaže iste sezname. Telefon s pravico upravljanja lahko tudi nastavi stanje igre. Telefon od tega ne shrani ničesar.
- Odprete ga z gumbom »Kup sramote« na strani »Statistika«. Steam za to ni ničesar vprašan. Časi prehoda prihajajo iz IGDB z vašim brezplačnim ključem ali od vas; brez njih še vedno pokaže, česa se niste nikoli dotaknili.

## 📥 Prenosi v Steamu na en pogled (3.4.6)

- **Kaj se prenaša, kaj čaka in zakaj:** »Prenosi v Steamu« pokažejo vsako igro, ki ni posodobljena, kako daleč je, hitrost in preostali čas, ter hranijo seznam končanega.
- **Idlanje ne zadržuje več vaših posodobitev:** če tega v Steamu ne dovolite, se med tekom igre nič ne prenaša, in za Steam je idlana igra tekoča igra. Z »Idlanje se umakne prenosom« se čas igranja, dosežki in zbirateljske karte začasno ustavijo, dokler ni vse preneseno, in potem nadaljujejo sami. To je izklopljeno, dokler ne vklopite; gumb »Umakni se zdaj« to naredi enkrat.
- **Računalnik zaradi tega ostane buden:** ne gre spat, dokler Steam ne konča. Kaj se zgodi potem, določite pod »Spanje računalnika«; če želite, ga lahko izklopijo tudi samo prenosi.
- **Sporočila samo, če želite:** za vsako končano igro ali enkrat, ko je vse tu, in ko Steam prenos zadržuje.
- **Tudi v Androidu in na iPhonu:** stran »Prenosi v Steamu« v knjižnici pokaže isto. Telefon s pravico upravljanja lahko idlanje umakne ali nadaljuje. Telefon od tega ne shrani ničesar.
- Odprete jih z gumbom »Prenosi v Steamu« na strani »Statistika«. Steamove datoteke se samo berejo, njegove nastavitve se nikoli ne spremenijo in Steam za to na spletu ni ničesar vprašan. Kako natančno sledi, je odvisno od tega, kako pogosto Steam te datoteke zapisuje.

## 🪦 Poglejte, katerih vaših iger ni več mogoče kupiti (3.4.7)

- **Kaj je izginilo iz trgovine:** »Ni več naprodaj« našteje igre iz vaše knjižnice, ki jih Steam ne prodaja več, v treh skupinah: Ne prodaja se več, Strani v trgovini ni več, Ni v vaši državi. Ostanejo vam in lahko jih igrate naprej.
- **Od kdaj:** Steam ne pove, kdaj je igra izginila. Zato program sam pogleda enkrat na dan in si dan zapiše. Pri vsem, česar ni bilo že pred prvim pogledom, seznam pravi »pred« tem dnem.
- **Brez lažnega preplaha:** igra šteje šele, če manjka tudi ob drugem pogledu 12 ur pozneje. Če trgovina trdi, da je naenkrat izginila večina vaših iger, se ne zapiše nič.
- **Sporočila samo, če želite:** ko igra izgine ali tudi ko se kakšna vrne. Opazovati je mogoče tudi vaš seznam želja, saj tega, kar izgine tam, v Steamu ni več mogoče kupiti. Oboje je izklopljeno, dokler ne vklopite.
- **Tudi v Androidu in na iPhonu:** stran »Ni več naprodaj« v knjižnici pokaže isti seznam. Telefon od tega ne shrani ničesar.
- Odprete ga z gumbom »Ni več naprodaj« na strani »Statistika«. Za vsakih 200 iger je potrebno eno vprašanje Steamu, brez ključa ali prijave. Demo različice, poskusne različice in orodja so izpuščeni, razen če jih želite videti. Seznam je mogoče shraniti kot tabelo CSV.

## 🧩 Poglejte, kateri DLC-ji manjkajo vašim igram in koliko stanejo (3.4.9)

- **Kaj manjka:** »DLC-ji vaših iger« našteje DLC-je vaših iger, ki niso na vašem računu, z današnjo ceno, popustom in dnem, ko se znižanje konča. Preklapljate lahko med: Vsi manjkajoči, Znižani, Brezplačni, Novi, Igre.
- **Kako popolna je posamezna igra:** igre pokažejo, koliko svojih DLC-jev imate in koliko manjkajoči stanejo skupaj, danes in brez popustov.
- **Ne ugiba:** kar imate, je v Steamovem seznamu licenc na tem računalniku. Če ta manjka, stran to pove, namesto da bi vse razglasila za manjkajoče.
- **Sporočila samo, če želite:** ko za katero od vaših iger izide nov DLC ali ko je kakšen znižan, od popusta in do cene, ki ju izberete. Vsaka ponudba je povedana enkrat. Izklopljeno, dokler ne vklopite.
- **Tudi v Androidu in na iPhonu:** stran »DLC-ji vaših iger« v knjižnici pokaže iste sezname. Telefon od tega ne shrani ničesar.
- Odprete jih z gumbom »DLC-ji vaših iger« na strani »Statistika«. Za vsakih 200 iger in vsakih 200 DLC-jev je potrebno eno vprašanje Steamu, brez ključa ali prijave. Program nikoli ničesar ne kupi: dvojni klik samo odpre stran v trgovini. Sezname je mogoče shraniti kot tabelo CSV.

## 🚀 Poglejte, spremenite in vrnite zagonske možnosti vseh svojih iger (3.5.0)

- **Vse v enem seznamu:** Steam zagonske možnosti, kot je `-novid`, skriva v lastnostih vsake posamezne igre. »Zagonske možnosti« jih pokažejo za vso vašo knjižnico, z iskanjem in kot tabela CSV.
- **Spremeni se samo, ko je Steam zaprt:** Steam svojo datoteko ob izhodu zapiše sam in bi vsako spremembo razveljavil. Zato sprememba čaka in se zapiše, takoj ko je Steam zaprt. Program Steama zaradi tega nikoli ne zapre in prej naredi kopijo datoteke.
- **Nič se več ne izgubi:** zagonske možnosti niso v Steam Cloudu. Če na tem računalniku izginejo, na primer po novi namestitvi Steama, jih »Vrni, kar se je izgubilo« postavi nazaj. Program si vsako spremembo zapiše z dnevom.
- **Veliko iger naenkrat:** izberite več iger in nekaj dodajte, nekaj odstranite ali uporabite lastno predlogo. Kar je videti kot spodrsljaj, je označeno: odprt narekovaj, podvojena beseda, manjkajoči `%command%`.
- **V Androidu in na iPhonu samo za branje:** zagonska možnost lahko zažene kateri koli program, zato je noben telefon ne more spremeniti. Gesla in ključi v njih so zakriti, preden jih računalnik pošlje.
- Odprete jih z gumbom »Zagonske možnosti« na strani »Statistika«. Steam ni ničesar vprašan, vse se zgodi v eni datoteki na tem računalniku.

## 👥 Koliko ljudi zdaj igra vaše igre (3.5.2)

- **Pogled v vsako predsobo:** »Število igralcev« za vso vašo knjižnico pokaže, koliko ljudi ima v tem trenutku zagnano posamezno igro, z iskanjem, filtrom in kot tabela CSV.
- **Od gneče do puščave:** vsaka igra pove, kako živa je. Igre brez žive duše so označene, prav tako tiste, v katerih je vsa skupnost vaš računalnik, ki idla. Če Steam igre ne šteje, to piše namesto ničle.
- **Kaj je običajno:** Steam vedno pove samo trenutno število. Program si zato zapiše najboljše število vsakega dne in po treh dneh pokaže, ali igra več ali manj ljudi kot običajno, in najvišje število, ki ga je videl.
- **Ko se igra zbudi ali zaspi:** če želite, dobite sporočilo na računalnik, telefon ali v Discord. Šteje šele, ko drugi pogled nekaj ur pozneje pove isto, saj je ob štirih zjutraj vsaka igra tiha. Izklopljeno, dokler ga ne vklopite.
- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtrom, tudi v demu. Skrite igre ostanejo zunaj.
- Odprete ga z gumbom »Število igralcev« na strani »Statistika«. Ne potrebujete ne ključa ne prijave. Steam na vsako vprašanje odgovori za eno igro, zato se velika knjižnica sprašuje v majhnih obrokih čez dan; kako pogosto in kako hitro, določite vi.

## ☁️ Poglejte shranjene igre v svojem Steam Cloudu in jih kopirajte v računalnik (3.5.3)

- **Pogled v oblak:** »Shranjene igre v Steam Cloud« pokaže, za katere igre Steam hrani vaše datoteke, koliko in kako velike, tudi za igre, ki niso nameščene. Z iskanjem, filtrom in kot tabela CSV, za vsako igro pa še seznam njenih datotek.
- **Kopije doma:** en gumb postavi kopije v mapo na vašem računalniku, vsako igro v svojo. Potem se prenesejo samo nove in spremenjene datoteke. Če želite, to program naredi sam; to je izklopljeno, dokler ne vklopite.
- **Starejše različice ostanejo:** ko se shranjena igra spremeni, se vaše prejšnje kopije ohranijo, privzeto tri za vsako datoteko. Kar izgine iz oblaka, ostane na vašem računalniku.
- **Samo bere:** v oblaku se nič ne spremeni, izbriše ali naloži. Če postane pogon preveč poln, se kopiranje pravočasno ustavi in vam to pove.
- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtrom, tudi v demu, in gumb, s katerim računalnik kopira eno igro ali vse. Kopije vedno pristanejo na računalniku, telefon pa ne vidi imen datotek.
- Odprete ga z gumbom »Shranjene igre v Steam Cloud« na strani »Statistika«. Uporablja spletno prijavo, ki ste jo že nastavili za brezplačne pakete. Gledanje stane eno vprašanje Steamu; kopiranje pa še eno za vsako igro s čim novim.

## 📌 Lastne opombe, ocene in stanja za vsako igro (3.5.5)

- **Kje sem že ostal?** »Opombe o igrah« za vsako igro hranijo opombo: kje ste se ustavili, kaj sledi, katerih vrat ne smete nikoli več odpreti. Z iskanjem po imenih in besedilih, filtri, pripetimi igrami na vrhu in kot tabela CSV.
- **Vaša ocena, vaša sodba:** pet zvezdic s polovičkami, 1 do 10 ali 1 do 100; lestvico lahko kadar koli zamenjate in nič se ne izgubi. Na istem mestu poveste, ali je igra končana, na čakanju ali opuščena, in »Kup sramote« to takoj ve. Seznam pokaže, kaj ste končali, a nikoli ocenili.
- **Opomnik ob pravem trenutku:** če želite, se opomba pokaže, ko zaženete igro, na koncu pa ste vprašani, kje ste se ustavili. Idlane igre ne štejejo. Izklopljeno, dokler ga ne vklopite.
- **Zasebno:** opombe ostanejo v mapi programa. Steam jih nikoli ne vidi, v dnevnik se ne zapišejo, sporočila na telefon pa povedo samo, da opomba obstaja, ne pa, kaj je v njej.
- **V Androidu in na iPhonu:** berite, pišite, ocenjujte in pripenjajte na kavču, tudi v demu. Če je bila opomba medtem spremenjena na računalniku, se nič ne prepiše; namesto tega vam to pove. Telefon ne hrani kopije, vi pa določite, kateri telefoni smejo videti opombe.
- Odprete jih z gumbom »Opombe o igrah« na strani »Statistika« ali z »Opomba in ocena« v meniju igre. Opomniki morajo vedeti, katera igra teče; kjer Steam tega ne pove, opombe vseeno delujejo.

## 🛍️ Vaše igre iz drugih trgovin v primerjavi s Steamom (3.5.6)

- **Kje imam kaj?** »Igre iz drugih trgovin« našteje, kar imate pri Epicu, GOG-u in Amazonu, prebrano iz Epic Games Launcherja, GOG Galaxy, Heroica in Amazon Games. Če ste v GOG Galaxy povezali Xbox, Ubisoft ali druge račune, so v njem tudi njihove igre. Z iskanjem, filtri, vašimi urami in kot tabela CSV.
- **Ne kupite dvakrat:** seznam označi, kar imate tudi v Steamu in kar je na vašem seznamu želja v Steamu, čeprav to že imate drugje.
- **Pošteno pri imenih:** primerjava gre po imenih. Če se razlikuje samo izdaja, na primer »Ultimate Edition«, piše »verjetno«, predelane izdaje pa ostanejo samostojne igre. Če si dve igri delita samo ime, desni klik konča primerjavo.
- **Sporočilo, če želite:** ko imate igro dvakrat ali ko željo že imate drugje. Izklopljeno, dokler ga ne vklopite.
- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtri, tudi v demu. Mape se nikoli ne pošiljajo, skrite igre ostanejo zunaj, vi pa določite, kateri telefoni ga smejo videti.
- Odprete ga z gumbom »Igre iz drugih trgovin« na strani »Statistika«. Berejo se samo datoteke, ki jih zaganjalniki hranijo na tem računalniku: brez prijave, brez interneta in nič se tam ne spremeni. Zaganjalnik, ki ni nameščen, se preprosto preskoči.

## 🤝 Programi, ki se začnejo in končajo z vašimi igrami (3.5.8)

- **Vaši pomočniki gredo z vami:** OBS, Discord, upravitelj modifikacij ali vaš lastni skript se zaženejo sami, ko začnete igrati, in se spet zaprejo, ko končate. Po igri sledi kratko čakanje, da sesutje ne podre vsega s seboj.
- **Za vsak program lasten načrt:** za vse igre, za vse razen nekaterih ali samo za določene; skupaj z igro ali po njej (dobro za varnostno kopijo); z zamikom, zagonskimi možnostmi, lastno mapo in pomanjšano (Windows).
- **Zapira vljudno:** pusti odprto, prosi za zaprtje ali po potrebi zapre na silo. Program, ki je tekel že prej, se nikoli ne zapre.
- **Šteje samo resnično igranje:** igre, ki se samo idlajo, ne zaženejo ničesar.
- **V Androidu in na iPhonu:** vidite, kateri programi so odprti in kaj se je nazadnje zgodilo, tudi v demu, in vsakega lahko vklopite ali izklopite. Telefon ne more ne dodati ne zagnati programa in nikoli ne vidi datoteke ali mape.
- Odprete jih z gumbom »Programi za vaše igre« na strani »Statistika«; »Zaženi s to igro« v meniju igre kakšnega hitro dodeli. Program, ki zahteva skrbniške pravice, se ne zažene; zgodovina to pove.

## 🧩 Nadzorujte in shranite svoje modifikacije iz Delavnice (3.5.9)

- **Poglejte, kaj počnejo vaše modifikacije:** »Modifikacije iz Delavnice« našteje vsako modifikacijo iz Delavnice Steam na tem računalniku: katera ima posodobitev, katera je bila spremenjena, odkar ste nazadnje igrali, in katera je izginila iz Delavnice. Z iskanjem, filtri, velikostjo in kot tabela CSV.
- **Ohranite, kar bi se izgubilo:** ko avtor izbriše modifikacijo, jo Steam prej ali slej odstrani tudi z vašega računalnika. Po želji program vaše modifikacije prej kopira v mapo po vaši izbiri: vse, samo tiste za določene igre ali samo tiste, ki so pravkar izginile.
- **Pot nazaj po slabi posodobitvi:** ohranite do 20 starejših različic vsake modifikacije, za dan, ko posodobitev pokvari vašo shranjeno igro.
- **Brez lažnega preplaha:** izginula modifikacija je sporočena šele po drugem pogledu, in če Steam trdi, da je naenkrat izginilo več modifikacij in z njimi vse, kar jih imate, mu program ne verjame. Sporočila o izginulih modifikacijah ali posodobitvah so izklopljena, dokler jih ne vklopite.
- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtri, tudi v demu. Od tam lahko zaženete nov pregled ali kopiranje; datoteke vedno ostanejo na računalniku in mape se nikoli ne pošiljajo.
- Odprete ga z gumbom »Modifikacije iz Delavnice« na strani »Statistika«. Ne potrebujete ne ključa ne prijave. Program kopira samo tisto, kar je Steam že prenesel, in v Steamovih mapah ne spremeni ničesar.

## 📔 Dnevnik tega, kar ste zares igrali (3.4.1)

- **Brez idlanja:** Steam igranje in idlanje sešteje, zato njegove ure tu povedo malo. Dnevnik zabeleži vsako igro, ki teče, ne da bi jo zagnal ta program, z začetkom in koncem.
- **Vaše prave ure, od prvega dne:** seznam »Prave ure knjižnice« od Steamovih ur odšteje idlanje, za katero ta program ve, za vsako igro in za vso vašo knjižnico.
- **Štirje seznami in graf:** igre, dnevi, seje in prave ure, za danes, 7 dni, 30 dni, leto ali vse, ob enakem obdobju prej. Po njih lahko iščete in jih shranite kot tabelo CSV.
- **Vaša pravila:** seje, ki so prekratke ali tako dolge, da ste pozabili zapreti igro, ne štejejo; kratki premori sodijo k seji; prekrokana noč igranja lahko sodi k prejšnjemu večeru; posamezne igre ostanejo zunaj. Seje lahko izbrišete ali pustite, da se stare pozabijo.
- **Sporočila, če želite:** opomnik na premor, beseda, ko je dosežena vaša dnevna omejitev, in povzetek vsak teden ali mesec. Izklopljena so, dokler jih ne vklopite.
- **Tudi v Androidu in na iPhonu:** stran »Dnevnik igranja« v knjižnici pokaže iste sezname. Telefon od tega ne hrani ničesar in ne more ničesar izbrisati.
- Odprete ga z gumbom »Dnevnik igranja« na strani »Statistika«; možnosti so pod »Dnevnik igranja« v nastavitvah. Seje se beležijo v Windows in Linuxu, medtem ko program teče. Na Macu Steam ne pove, katera igra teče, zato tam delujejo samo prave ure. Idlanje iz časa, preden je program vodil zapiske, ni znano in šteje kot igranje.

## 👥 Primerjava s prijatelji (3.1.2)
Vaš čas igranja ob času prijateljev v Steamu: vse ure, zadnja dva tedna in vsaka igra, ki jo imate skupno. Program vidi samo tisto, kar Steam kaže vsem; zaprti profili so navedeni kot zasebni. Kar prebere, ostane na tem računalniku.

- **Trije pogledi:** »Prijatelji« vse našteje po urah, z vašim mestom in s tem, kdo je tik pred vami in za vami. »En prijatelj« vas postavi ob eno osebo, igro za igro. »Igra za igro« pokaže vaše mesto med vsemi prijatelji, ki imajo isto igro.
- **Isto pravilo za vse:** vaše ure so vprašane na enak način kot ure prijateljev, zato nihče nima prednosti. Medtem ko igre tečejo, vaše ure na seznamu rastejo.
- **Kje to najdete:** gumb »Primerjava s prijatelji« na strani *Statistika*. Program vpraša za enega prijatelja za drugim, največ enkrat na dan, če ne želite prej. Izpustiti je mogoče posamezne ljudi, prav tako posamezne igre.

## 🏅 Primerjava dosežkov (3.2.6)
Vaši dosežki ob dosežkih vaših prijateljev Steam: vsi skupaj, prijatelj za prijateljem in igra za igro, vse do posameznega dosežka. Program vidi samo, kar Steam kaže vsem. Kar prebere, ostane v tem računalniku; poleg njega lahko to pokažejo samo vaši seznanjeni telefoni.

- **Trije pogledi:** »Prijatelji« vse razvrsti po odklenjenih dosežkih, igrah s 100 % ali povprečni dokončanosti. »En prijatelj« vas postavi ob eno osebo, igro za igro, in lahko pokaže samo igre, pri katerih ima eden od vaju več. »Igra za igro« pokaže vaše mesto v vsaki igri in kdo ima največ.
- **Do posameznega dosežka:** dvokliknite igro in vidite vsak dosežek, kaj je treba narediti zanj, kako redek je po svetu in od kdaj ga kdo od vaju ima. Kar ima samo prijatelj, je prvo. Besedila skritih dosežkov ostanejo skrita, razen če jih želite videti.
- **Nežno do Steama:** eno vprašanje zajame do 100 iger, pozneje pa so znova vprašane samo igre z novim časom igranja, največ vsake tri dni, če ne želite prej. Nastaviti je mogoče premor, število prijateljev in starost.
- **Kje to najdete:** gumb »Primerjaj dosežke« na strani *Statistika*. Prijatelji in igre, ki ste jih izpustili iz primerjave ur, so izpuščeni tudi tukaj.
- **Tudi v Androidu in na iPhonu:** »Primerjaj dosežke« na strani statistike v aplikaciji in na strani vsake igre: lestvica, en prijatelj in vsak dosežek igre z datumom. Na računalniku določite, kateri telefoni to smejo videti (`remote_friend_achievements`): tako kot pri urah vsi, tisti s pravico »Upravljanje«, samo skrbniški telefoni ali nobeden. Na poti je šifrirano in telefon od tega ne shrani ničesar.

## 🎲 Igralni večer s prijatelji v Steamu (3.6.7)

- **Kaj lahko nocoj igramo vsi?** Odkljukajte, kdo je zraven, in »Igralni večer« pokaže igre za več igralcev vse skupine: kdo jih ima, koliko ur imate skupaj, ocene in ceno. Skupino shranite in naslednjič zadošča en klik.
- **Ne samo tisto, kar imajo vsi:** igre z Remote Play Together za vse vas potrebujejo en sam izvod. Navedene so tudi brezplačne igre in igre, ki manjkajo samo enemu, s tem, komu manjkajo in koliko stanejo. Program nikoli ničesar ne kupi.
- **Ukrojeno po vašem večeru:** po spletu, v sodelovanju, drug proti drugemu, na enem kavču ali v lokalnem omrežju; novo za vse ali vsem znano; po urah, ocenah, imenu ali ceni. Če se še vedno ne morete zediniti, odloči žreb, seznam pa gre kot besedilo v vaš klepet.
- **Nihče ni uganjen:** kdor v Steamu skriva svoje igre, je naveden, a ne štet. Trgovina je vprašana o igrah, nikoli o ljudeh. Steam ne pove, koliko ljudi gre v igro, zato poglejte stran v trgovini, preden jo vsi namestite.
- **V Androidu in na iPhonu:** iste skupine, filtri in žreb, tudi v demu. Na računalniku določite, kateri telefoni jo smejo videti (`remote_night`): tako kot pri urah vsi, tisti s pravico »Upravljanje«, samo skrbniški telefoni ali nobeden. Imena potujejo šifrirana in telefon ne shrani ničesar.
- Odprete jo z gumbom »Igralni večer« na strani »Statistika«. Uporablja vaš brezplačni spletni ključ API Steam. Ljudje in igre, ki ste jih izpustili iz primerjave s prijatelji, ostanejo zunaj tudi tukaj.

## 🔎 Iskanje po trgovini (1.4.9)
Lasten glavni zavihek za **📊 Statistiko**: brez povezave preišče ves katalog Steam v predpomnilniku (~200.000 aplikacij). Filtrirajte po vrsti, ceni, popustu, dosežkih, oceni, datumu izida, platformah, Steam Decku, oznakah, kategorijah, razvijalcu in založniku – ali vtipkajte iskalno vrstico, kot je `trophies>=5000 price<=2`. **Skrivanje iger v lasti** je privzeto vklopljeno. Pripravljena iskanja: *5000+ dosežkov*, *najcenejše igre za število iger* (prave plačljive igre, brez free to play, razvrščene po ceni), *dobro ocenjeno in poceni* in druga; shranite lahko svoja. Stolpci, razvrščanje in omejitev zadetkov so v *Možnostih prikaza*; izvoz kot CSV. Prvič katalog enkrat pridobi dodatna polja (približno 25 minut v ozadju).

**V iskanju po trgovini (1.9.0):** dva nova stolpca, *Čas prehoda* in *ProtonDB* (kako dobro igra teče v Linuxu in na Steam Decku). Oba je mogoče razvrščati, filtrirati v obrazcu in vtipkati v iskalno vrstico, na primer `deck:verified beat<=10` ali `proton:gold`. Gumb *Naloži čase prehoda in ProtonDB* vpraša za igre trenutnega iskanja.

- **Paketi ob igrah v iskanju po trgovini:** vsak komplet in paket v Steamu (približno 49.500) s številom iger, koliko od njih je za vas novih, in ceno na novo igro. Vključena so pripravljena iskanja, kot sta *Najcenejše na igro* ali *Vse do 1 €*, filtri in razvrščanje. Prvo nalaganje traja približno deset minut, potem je seznam takoj tu. (2.1.1)
- **Označite in zberite:** odkljukajte igre in pakete na obeh seznamih, na primer vse po 49 centov, in *Daj v košarico* jih skupaj položi v vašo košarico Steam. Prej vidite seznam z današnjimi cenami. Kar imate, kar je že v košarici ali v označenem paketu, se izpusti.
- **Program nikoli ne plača:** samo napolni košarico. Nakup dokončate sami na Steamovi strani.
- **Poštena opomba:** nalaganje paketov in cen je bilo preizkušeno s pravim Steamom. Polnjenje košarice prijavljenega računa je bilo doslej preizkušeno samo s posnemanim Steamom.

- **Katalog paketov:** možnosti predpomnilnika imajo pod katalogom Steam nov blok. *V predpomnilnik shrani ves katalog paketov* Steam vpraša za vsako obstoječo številko paketa in odgovore hrani v `steam_cache.db`: ime, ceno, vsebino in popust vsega v trgovini ter kar Steam razkrije o paketih zunaj nje. O mnogih od teh Steam pove samo, da obstajajo. (2.1.9)
- **V vašem tempu:** zažene, začasno ustavi in osveži se ločeno od vsega drugega. Prvi prehod traja približno pet do šest ur; po premoru ali ponovnem zagonu se nadaljuje na istem mestu. Izklopljeno je, dokler ne vklopite, in izberete, koliko se naloži.
- **Sam ostane svež:** za pakete, ki jih navede Steamov seznam sprememb, program v nekaj minutah vpraša znova. Poleg tega so kratki prehodi po pravilu v tabeli predpomnilnikov in popoln prehod vsakih 30 dni. Osveževanje nikoli ničesar ne izbriše.
- **Vključeno iskanje paketov iger:** dokler je katalog vklopljen, iskanje paketov iger uporablja njegov seznam in ne nalaga več svojega.

## 🔎 Iskanje v vsakem stolpcu (0.5.9)
Vsaka tabela ima iskalno polje za vsak stolpec: besedilo, `!word` (brez), `>20`, `<5`, `5..10`, `a | b` (ali).

## Novice v Discord, Telegram in drugam (2.6.0)

Vse je izklopljeno, dokler ne vklopite, in uporabljate lastne račune; vmes ni nobene skupne storitve. Discord in Telegram lahko bereta, kar se pošlje tja. Naslovi in žetoni so shranjeni šifrirano in se nikoli ne pojavijo v dnevniku.

- **Še štirje kraji za novice:** Discord, Telegram, Home Assistant in kateri koli vaš webhook (n8n, Node-RED, Slack …). Tja gredo končane igre, ustavitve, brezplačni paketi, dogodki Steam, izpadi interneta in jutranje poročilo, tudi brez telefona.
- **Vsak uporablja svoj dostop:** vmes ni skupne storitve in vse je izklopljeno, dokler ne vklopite. Naslovi in žetoni so shranjeni šifrirano in v dnevniku počrnjeni.
- **Vsak kraj ima svoja pravila:** katera sporočila, z imeni iger ali brez, tiho ali ne. Tihe ure, zbiranje in dnevna omejitev veljajo za vse. Home Assistant in vaš lastni naslov lahko dobita tudi reden znak življenja.
- **Preizkusite, preden zaupate:** vsak kraj ima gumb za preizkus in s preprostimi besedami pove, kaj je narobe. Klepet v Telegramu se najde s pritiskom na gumb. Če ena storitev obvisi, druge in igre tečejo naprej.

### Discord

1. V Discordu: desni klik na vaš kanal → Edit Channel → Integrations → Webhooks → New Webhook.
2. Kopirajte URL webhooka in ga prilepite zgoraj.
3. Pošljite preizkus in nato vklopite.

### Telegram

1. V Telegramu napišite /newbot uporabniku @BotFather, izberite ime in žeton prilepite zgoraj.
2. Odprite svojega novega bota, dotaknite se Start in mu napišite karkoli.
3. Pritisnite »Poišči moj klepet«, pošljite preizkus in nato vklopite.

### Home Assistant

1. V Home Assistantu odprite svoj profil → Security → ustvarite dolgoživi dostopni žeton in ga prilepite zgoraj. Pot »webhook« ne potrebuje žetona, samo ID sprožilca webhook.
2. Pošljite preizkus in nato vklopite.
Kot dogodek (steam_idle_message) ali webhook: vaše avtomatizacije se lahko odzovejo na vrsto, naslov in besedilo.

### Vaš naslov (webhook)

Za vse drugo, kar sprejme webhook, na primer n8n, Node-RED, Slack, Mattermost ali lasten skript. Zunaj domačega omrežja se mora naslov začeti s https.

## 🌐 Razširitev brskalnika, ki na Steamovih straneh pokaže, kako daleč je igra tukaj (2.7.8)

- **Okvirček na strani igre:** v trgovini, v skupnosti in pri zbirateljskih kartah vidite ure, cilj, dosežke in ali igra teče. En klik jo zažene ali ustavi. Če je na vašem brezplačnem seznamu, okvirček to pove.
- **Majhni znaki na slikah:** v iskanju, na seznamih in na začetni strani vsaka igra iz vaše knjižnice nosi svoje ure. ▶ = teče, ✓ = cilj dosežen.
- **Cena in najnižja cena (3.2.3):** na strani trgovine za igro, ki je še nimate, okvirček pokaže današnjo ceno, doslej najnižjo ceno z njenim dnem in kako daleč sta narazen. Pri najnižji ceni postane zelen. Za to potrebujete svoj brezplačni ključ IsThereAnyDeal v nastavitvah cen programa.
- **Brez ključa:** okvirček pokaže najnižjo ceno, ki jo je program videl sam, in od kdaj jo opazuje. Ne trdi, da je bila to najnižja doslej.
- **Nastavljivo:** izklopite v programu ali v razširitvi, pokažite tudi pri igrah, ki jih imate, in izberite, kako blizu najnižji ceni okvirček pozeleni.
- **Koliko so stvari vredne (3.6.4):** v iskanju po tržnici in v vašem inventarju majhna oznaka na vsakem predmetu pokaže, koliko bi po provizijah dobili zanj in koliko jih imate. Vrednosti pridejo iz tega, kar program že ve, zato polna stran Steama ne stane niti enega vprašanja. »≈« označuje približno vrednost s seznama vse tržnice.
- **Predmet, katerega stran je odprta:** cena, koliko dobite po pristojbinah, koliko jih imate, sprememba v 30 dneh in enem letu, razpon zadnjega leta in prodaja v zadnjih 24 urah.
- **Vaš inventar:** stran inventarja pokaže, koliko predmetov imate in koliko prinesejo po pristojbinah.
- **Značke:** na strani značke klik pridobi, koliko stanejo manjkajoče karte za naslednjo in za najvišjo raven. Naslednji gumb odpre Steamovo lastno nakupno stran s temi kartami.
- **Samo gleda:** razširitev nikoli ničesar ne kupi, proda ali potrdi, to naredite vi v Steamu. Vsak del je mogoče izklopiti, vi pa izberete, kateri znesek znaki kažejo in od katerega zneska naprej se pojavijo.
- **Ikona v brskalniku:** pokaže, koliko iger teče. Kliknite jo, da jih vidite, ustavite posamezne ter zaženete ali ustavite čas igranja.
- **Kako do nje:** Nastavitve → Razširitev brskalnika → »Nastavi razširitev« pokaže tri korake. Deluje v brskalnikih Chrome, Edge, Brave, Opera, Vivaldi in Firefox. Razširitve še ni v trgovinah brskalnikov, zato jo naložite iz mape; po posodobitvi programa se obnovi sama. Firefox jo ob zapiranju pozabi.
- **Zasebno:** pogovarja se samo s programom na istem računalniku, z lastnim ključem. Ne vidi ne gesel ne vaše prijave v Steam in ne more odklepati dosežkov. Če želite, sme samo gledati.

## 🔤 Izberite si pisavo: 60 priloženih, več kot 1.800 drugih na zahtevo (3.6.1)

- **Vsakemu delu svoja pisava:** pod »Videz« → »Pisave« izberete, v čem so zapisani besedilo, naslovi, seznami in koda. Okno se spremeni takoj, en klik pa vrne običajno pisavo.
- **Seznam, ki je kos tisočem:** vsako ime je zapisano v svoji pisavi, še preden jo naložite. Iščite in filtrirajte po vrsti, izvoru in pisavi črk ter preizkusite svoj stavek v kateri koli velikosti.
- **Naložite samo, kar vam je všeč:** s programom pride 60 družin. Več kot 1.800 brezplačnih iz Google Fonts je mogoče naložiti posamezno z gumbom »Naloži«, vedno preverjene in z njihovo licenco.
- **Vaša zbirka:** z »Lastne mape« programu pokažete svoje mape s pisavami. Te se samo berejo, v njih se nič ne spremeni ali kopira.
- **Brez praznih kvadratkov:** česar pisava ne zna zapisati, na primer arabščine, hindijščine ali japonščine, zapiše druga primerna. Za 19 pisav so priložene majhne pisave Noto, če jih vaš sistem nima.

## 🎲 Kocka za pisave: druga pisava vsakih nekaj minut, ur, dni, tednov ali mesecev (3.6.6)

- **Presenečenje po urniku:** z možnostjo »Naključno menjaj pisavo« pod »Pisave« okno izžreba novo pisavo vsakih 20 minut, vsake 3 dni ali enkrat na mesec, kakor želite. Izklopljeno, dokler ne vklopite.
- **Vaša pravila:** izberite, katere pisave sodelujejo (priložene, priljubljene, tiste na tem računalniku ali vse), katere vrste in ali se spremeni vse, samo naslovi ali vsak del posebej. Nobena pisava ne pride dvakrat, preden so bile na vrsti vse.
- **Vedno pot nazaj:** »Vrni mojo pisavo« v obvestilu, v meniju ob uri ali Ctrl+Shift+F takoj vrne vašo pisavo. Ti gumbi so vedno izpisani v običajni pisavi, tudi če je kocka izbrala hieroglife.
- **Ni v napoto:** sodelujejo samo pisave, ki znajo zapisati vaš jezik, iz interneta se nič ne nalaga, menjava pa počaka, medtem ko tipkate, drsite ali odgovarjate na vprašanje. Idlanje od tega ne opazi ničesar.
- **Pisave preizkusite s svojim besedilom:** pod »Pisave« se lahko vaše poskusno besedilo pokaže v vsaki vrstici seznama (»Tudi na seznamu«), s pripravljenimi vzorci za črke in dvojnike, kot sta 0 in O. Najboljše označite z zvezdico.
- **Lastni strani:** nastavitve se zdaj končajo s »Pisave« in pod njo »Jeziki«. Jeziki se pridobijo in odstranijo kar tam, brez dodatnega okna, narečja pa bodo dobila svoj seznam.
