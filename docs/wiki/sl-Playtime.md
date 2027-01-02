# Čas igranja ⏱

## Čas igranja se sestavlja iz blokov, na lastni strani (3.1.7)

Načrt je sestavljen iz blokov, ki tečejo drug za drugim. Vsak blok pove, katere igre, kako dolgo in v katerem vrstnem redu.

- **Katere igre?** Vse igre / Plačane igre / Brezplačne igre
- **Kako dolgo?** Stalno: dokler nima vsaka igra … ur / Naključno: vsaka igra svoje ure od … do … / Vsaka igra … ur, ne glede na to, koliko jih ima / Dokler cena na uro ni dovolj nizka / Cena na uro, igre brez cene stalno / Kolikor traja, da se igra konča / Samo nekaj minut, da nobena ne ostane »nikoli igrana« / Dokler ne ustavim
- **In potem?** Naslednji blok šele, ko so vse končane / Naslednji blok prosta mesta uporabi takoj

- **Bloki namesto dolgega seznama nastavitev:** kaj teče, koliko časa in v katerem vrstnem redu, se zdaj nastavi kar na strani Čas igranja. Načrt je sestavljen iz blokov, ki tečejo drug za drugim, na primer: najprej plačljive igre do 36 do 384 ur, potem vsaka brezplačna igra do 10 ur. Imate lahko več načrtov in med njimi preklapljate.
- **Naključne ure, ki so videti resnične:** vsaka igra dobi svoj cilj med dvema številoma, ki ju izberete, od 1 minute do 1 milijona ur. Žreba ga majhna nevronska mreža, ki se je učila iz resničnih časov igranja: večina iger ostane blizu spodnje meje, nekaj jih postane priljubljenih. Pozna tudi običajni čas igranja 4.623 iger. Vse je v programu, na internetu se nič ne sprašuje.
- **Nov vrstni red:** največji napredek najprej, šteto v odstotkih cilja.
- **Vaše nastavitve se preselijo same:** prvi zagon jih spremeni v načrt, ki počne isto kot prej. Stara datoteka ostane poleg kot `config.before-plans.json`. Vsak račun Steam ima svojo kocko.
- **Android in iPhone:** isti bloki se odprejo s strani Čas igranja v aplikaciji.

## Skrijte posamezne igre v vseh seznamih (3.2.2)

- **Izpred oči:** igro kliknite z desno tipko in izberite »Skrij igro«. Izgine s seznamov in nekaj sekund jo en klik vrne. Vrstica pod seznamom pove, koliko iger je skritih, in odpre stran, kjer jih naenkrat skrijete ali pokažete več.
- **Teče naprej:** skrita igra se še vedno idla in še vedno šteje v skupnih vsotah. To je razlika do seznama izjem, ki igro ustavi, a jo še vedno kaže.
- **Vaša izbira:** skrijte samo na nekaterih mestih (čas igranja in dosežki; statistika, poročila in orodja; shranjene igre, posnetki zaslona in Delavnica; telefon, glas in UI), skrito igro pokažite, medtem ko teče, skrite igre pustite povsem pri miru ali jih vzemite iz skupnih vsot. Vsak račun Steam ima svoje skrite igre.
- **Android in iPhone:** dotaknite se igre, potem »Skrij igro«. Stran *Seznami* pokaže, koliko jih je skritih, in vrne eno ali vse.

## Kako deluje

Za vsako igro program zažene majhen nevidni pomožni proces. Ta Steamu prek Steamove lastne knjižnice pove »jaz sem igra 12345« – Steam igro kaže, kot da *teče*, in šteje čas igranja. Prava igra se nikoli ne zažene, nič se ne prenese, igra sploh ne potrebuje namestitve.

Kot plašč na stolu v kavarni: mesto šteje za zasedeno, čeprav nihče ne je.

## Katere igre tečejo?

V vrsti je vsa vaša knjižnica – kupljene igre, brezplačne licence, nameščene aplikacije in orodja ter ročno dodani AppID-ji – **brez**:

- iger, ki so že dosegle **ciljni čas igranja**,
- iger na **seznamu izjem** (privzeto zaščita proti goljufanju in večigralske igre),
- iger, za katere je še mogoče **vračilo** (zaščita vračila, glejte spodaj),
- iger, ki ste jih preskočili z desnim klikom.

- **Zavihki nad seznamom časa igranja:** *Vse*, *Odprto*, *Končano* in *Preskočeno*, vsak s svojim številom iger, tako kot pri dosežkih in brezplačnih paketih.
- **Vedno v živo:** igra, ki doseže cilj, se sama premakne iz *Odprto* v *Končano*. Izbrani vrstni red ostane, čas igranja in dosežki pa si zapomnijo vsak svoj zavihek.

## Cilj in omejitve

| Nastavitev | Pomen |
|---|---|
| Ciljni čas igranja (`skip_above_hours`) | vsaka igra teče, dokler nima toliko ur (in ~6 minut rezerve), nato se ustavi. `0` = brez cilja |
| Ur na igro (`hours_per_game`) | zgornja meja za en tek, `0` = brez omejitve |
| Iger hkrati (`max_parallel`) | 1–32, privzeto 30 |
| Vrstni red (`playtime_order`) | najmanj preostalih ur najprej (privzeto), največ preostalih, ime A–Ž / Ž–A, naključno |
| Vrsta cilja (`target_mode`) | `hours` = en stalen cilj, `price` = za vsako igro, dokler njena **cena na uro** ne doseže cilja (od 0.8.3) |

**Cena na uro (0.8.3):** igra, ki je stala 0,49 €, teče, dokler se 0,49 € ÷ ure ne zaokroži na 0,00 € → 98 h. Zgornja meja (`price_max_hours`) prepreči, da bi drage igre potrebovale na tisoče ur. Viri cen: običajna cena v Steamu, trenutna cena, doslej najnižja cena (IsThereAnyDeal, lasten brezplačen ključ) ali vaše lastne cene (desni klik › *Nastavi svojo ceno* ali uvoz CSV).

**Združeno (1.0.8):** `target_mode` = `combo` igre s ceno idla do cilja cene na uro, vse brez cene (brezplačne igre, aplikacije, orodja) pa do stalnega ciljnega časa igranja. Pri ciljnem času igranja 0 tečejo samo igre s ceno.

**Idlaj tako dolgo, kot ljudje potrebujejo, da končajo igro (1.6.4, `target_mode` = `beat`):** vsaka igra teče, dokler nima časa, ki ga ljudje potrebujejo zanjo: zgodba, zgodba z dodatki ali 100 %. Prilagodijo ga odstotek, dodatne ure ter spodnja in zgornja meja. Iz IGDB, Twitcheve zbirke podatkov o igrah, z vašim brezplačnim ključem, ali od vas: desni klik na igro ali uvoz datoteke CSV. Vaši lastni časi vedno prevladajo. HowLongToBeat programom ne dovoli brati svojih časov, zato desni klik samo odpre njegovo iskanje v brskalniku.

**Sprememba v živo (1.0.8):** vse štiri vrste cilja (stalen čas igranja, neskončno z obema vrednostma 0, cena na uro, združeno) je mogoče preklapljati, medtem ko čas igranja teče; program najprej vpraša in nato znova zažene samo tiste igre, ki se jim preostali čas spremeni.

## Skupna mesta (čas igranja + dosežki) (1.6.6)

Čas igranja zapolni vsa mesta. Ko čakajo igre z novimi dosežki, se začasno ustavi toliko iger za čas igranja, kolikor je potrebno, dosežki se odklenejo in mesto se vrne. Teči morata oba načina.

- **Privzeto izklopljeno, vse nastavljivo:** število mest, katera igra naredi prostor (privzeto tista, ki je najdlje od cilja), od koliko čakajočih iger naprej, zaščita skoraj končanih iger, kako hitro se mesto vrne in dodatna omejitev za počasne teke odklepanja. Več iger z dosežki hkrati si izposodi prav toliko mest. Začasno ustavljene igre nadaljujejo prve (`slot_share*` v `config.json`).
- Če se čakajoča igra idla sama, uporabi svoje mesto.
- Zasedenih je vseh 32 mest: igra, ki jo zaženete sami, ne beleži časa igranja. Znižajte število ali vklopite premor med svojim igranjem.

### Prostor za dosežke naredi prava igra (2.2.7)

- **Skoraj končana igra ne čaka več:** medtem ko čas igranja mesta posoja dosežkom, se zdaj vedno začasno ustavi igra, ki je najdlje od svojega cilja. Po ponovnem zagonu, na primer zaradi posodobitve, je lahko igra z nekaj preostalimi minutami čakala, medtem ko je tekla tista z mnogimi urami. Zdaj se zamenjata, začasno ustavljena igra pa nadaljuje prva, takoj ko se sprosti mesto. Igre, ki ste jih zagnali ročno, mesto obdržijo.
- **Privzeto za vse:** *Najdlje od svojega cilja* je privzeta izbira za igro, ki naredi prostor, tudi pri novih namestitvah. Če ste v nastavitvah izbrali drugo igro ali drug vrstni red, ostane tako in nič se ne zamenja.

## Igralni seznami in samo plačljive igre (2.0.8)

Igralni seznam sprejme do 32 priljubljenih iger. En gumb jih zažene in tečejo, dokler jih ne ustavite. Steam hkrati ne šteje več kot 32 iger.

- **Igralni seznami:** do 32 najljubših iger dajte na poimenovan seznam, pritisnite en gumb in tečejo, dokler jih ne ustavite. Seznamov je lahko, kolikor želite; desni klik na igro jo na enega doda.
- **Samo plačane igre:** čas igranja potem vzame samo igre, ki imajo ceno, v Steamu ali vneseno od vas. Brezplačne igre, naslovi brez cene in igre, izposojene iz družine, ostanejo zunaj.
- **Vaša izbira:** namesto da teče, dokler ga ne ustavite, gre lahko seznam tudi do določenega števila ur na igro. Vrstni red, število iger hkrati in seznam izjem je mogoče nastaviti za vsak seznam. Preklopite lahko, medtem ko igre tečejo.
- **Kaj teče:** *Celotna knjižnica* / *Samo plačane igre* / *Igralni seznami* → *Uredi igralne sezname …* → *Zaženi to zdaj*
- **Kako dolgo:**
  - dokler ne ustavite
  - dokler nima vsaka igra X h
  - X h na igro, nato ustavi
  - cilj iz nastavitev
- **Poganjaj tudi igre s seznama izjem:** Previdno: na tem seznamu so spletne igre z zaščito pred goljufanjem, na primer Counter-Strike 2. Ostanejo zunaj, razen če želite drugače.

## Brezplačne in plačljive igre se idlajo ene za drugimi, prvi seznam izberete vi (3.0.3)

- **Dve tabeli, ena nad drugo:** pod »Kaj teče« sta zdaj »Najprej brezplačne, nato plačane igre« in »Najprej plačane, nato brezplačne igre«. Vsaka vrsta ima svojo tabelo, nikoli se ne mešata. Spodnja se začne šele, ko je zgornja končana. Vrstni red po vaši izbiri, na primer najprej najbližje cilju, velja znotraj vsake tabele.
- **Samo ena vrsta:** nova je možnost »Samo brezplačne igre«, ob »Samo plačane igre«.
- **Vsako igro igrajte nekaj minut:** nobena igra ne ostane »nikoli igrano«. Vsaka teče, dokler nima 5 minut, potem se začne naslednja. Minute nastavite sami (1 do 600) pod Nastavitve → Čas igranja, deluje pa samo za brezplačne ali samo za plačljive igre ali za eno vrsto za drugo.
- **Takoj seznam, ki ga želite:** Nastavitve → Splošno → »Prvi seznam pogleda« določi, kateri zavihek je izbran, ko preklopite na čas igranja, dosežke ali brezplačne pakete. Začne se z »Vse«, izberite »Odprto« in nikoli več vam ne bo treba klikati tja. Vsak pogled je lahko drugačen, aplikacija za telefon pa sledi.
- **Vaša pravila:** izberite, kam sodijo igre brez cene in igre, izposojene iz družine, in ali sme spodnja tabela uporabiti mesta, ki jih zgornja pusti prazna. Črto med tabelama je mogoče vleči.

## Kaj naj igram danes? (2.8.0)

Kocka izbere nekaj iz vaše knjižnice, da se enkrat zares igrate, namesto da samo idlate. Kaj lahko pade, odločite vi.

- **Odloči kocka:** novi gumb na strani Čas igranja naključno izžreba od ene do šest iger in pokaže sliko, vaše ure, čas prehoda in ocene. Od tam igro igrate ali namestite, odprete stran v trgovini, jo idlate ali dodate na igralni seznam. »Nikoli več« igro izpusti za vedno.
- **Šteje samo resnično igranje:** čas, ki ga je ta program idlal, se odšteje. Zato igra s 100 idlanimi urami, ki je niste nikoli videli, še vedno velja za »nikoli zares igrano«.
- **Kocko obtežite vi:** nove, začete ali pozabljene igre, posamezno ali skupaj, žanr, čas prehoda, ocene, nameščene ali ne. Pod »Napredno« je, kaj pride pogosteje, kako dolgo se predlog ne ponovi, in lastni pogoji, kot so pri pravilih zbirk.
- **Dobro je vedeti:** časi prehoda potrebujejo vaš brezplačni ključ IGDB. Igre, ki jim manjkajo podrobnosti, sodelujejo samo na željo. Odšteti je mogoče samo idlanje, ki ga je zabeležil ta program, ne idlanja drugih orodij.

## Način samouničenja (2.6.6)

- **Vsa knjižnica naenkrat, zares:** *Čas igranja → Kaj teče → Način samouničenja* ali rdeči gumb na prvi strani aplikacije za telefon. Ognjeno rdeče opozorilo pokaže, koliko iger je to pri vas, »Zaženi« pa ostane zaklenjen vsaj 120 sekund, na računalniku in na telefonu. Čas meri računalnik sam.
- **Dnevnik, ki preživi sesutje:** vsaka vrstica gre naravnost na disk: vsaka igra, ki se zažene, ter vsako sekundo pomnilnik, procesor in ročice. Po sesutju program pokaže, kako dolgo je vaš računalnik preživel, koliko iger je teklo in katera je bila zadnja.
- **Varnostna mreža:** pred zagonom program kopira nastavitve, sezname in podatkovne zbirke. »Ustavi vse« vedno deluje, tudi s telefona. Način se po sesutju, ponovnem zagonu ali posodobitvi nikoli ne zažene ali nadaljuje sam in ne odklepa dosežkov.
- To ni simulacija. Vaš čas igranja se morda shrani, računalnik pa lahko zamrzne ali se sesuje z modrim zaslonom. Shranite vse in zaprite vse druge programe, PREDEN začnete. Znano je, da Steam šteje 32 iger hkrati. Ali jih šteje več, ni dokazano. Igre, ki ste jih izključili, si jih izposodili ali bi jih še lahko vrnili, ostanejo zunaj.

### Način samouničenja: nameščene igre zares in noben telefon ga ne sme zagnati (3.0.2)

- **Zdaj tudi zares:** pod »Vrsta samouničenja« izberete, kaj se zažene: »Idla se celotna knjižnica« (kot doslej), »Vse nameščene igre zares« ali »Oboje: nameščene zares, preostale se idlajo«. Prave igre se odprejo z okni, grafiko in zvokom. Ustavitev jih zapre, po potrebi na silo: neshranjen napredek je izgubljen.
- **Noben telefon ga ne sme zagnati, niti skrbniški:** tako je privzeto. Namesto rdečega opozorila telefon pokaže zeleno stran: »Uf, imeli ste srečo! Tega načina od daleč ne morete zagnati. Vaš računalnik živi naprej.« Dovoli ga lahko samo računalnik, z možnostjo »Telefoni smejo zagnati ta način«. Ustavitev vedno deluje.
- **Če ga dovolite, opozorita oba:** rdeče opozorilo na telefonu je ostalo, kot je bilo. Pokaže ga tudi računalnik, z imenom telefona, odštevanjem in gumbom »Razoroži«.
- »Zares« pomeni: Steam zažene igro, kot da bi kliknili Igraj. Programi, orodja in igre, ki še potrebujejo posodobitev, ostanejo zunaj, prav tako vse, kar zadržijo zaščite. Igre, ki tečejo prek drugega zaganjalnika, boste morda morali zapreti sami.

## Sami zaženete 33. igro (1.9.9)

- **Sami zaženete 33. igro:** Steam šteje največ 32 iger hkrati. Če jih idlanje uporablja vse in zaženete še eno, vam to zdaj povedo obvestilo Windows, aplikacija za telefon in dnevnik, ker vaša igra morda ne bi dobila časa igranja.
- **Naredi prostor (po želji):** če želite, se umakne idlana igra, ki je najdlje od svojega cilja. Ure obdrži in nadaljuje, takoj ko svojo igro zaprete. Katera igra gre, od koliko iger naprej, kako hitro in kako pogosto vam to pove: vse je nastavljivo.
- Steam šteje največ 32 iger hkrati, zato vaša igra morda ne dobi časa igranja. Windows lahko sporočila med celozaslonsko igro zadrži; potem jih najdete v središču za obvestila.
- »Premor, ko igro igram jaz« je vklopljen: takrat se tako ali tako ustavijo vse idlane igre.

### Ostane pri 32 igrah, ko katero zaženete sami (2.1.7)

- **Prostor sam od sebe:** če zaženete igro, medtem ko je zasedenih vseh 32 mest, se idlana igra, ki je najdlje od svojega cilja, zdaj umakne sama, običajno v nekaj sekundah. Vaša igra in idlane igre jih imajo skupaj spet 32 in seznam to pokaže. Ko svojo igro zaprete, idlana igra nadaljuje s svojimi urami. Če je vklopljen premor med vašim igranjem, se kot prej začasno ustavijo vse idlane igre.
- **Vaše nastavitve se preselijo:** doslej vam je program to samo povedal, če tega niste spremenili. Ob prvem zagonu vsaka namestitev enkrat preklopi na sproščanje prostora. Če imate raje samo sporočilo, v nastavitvah izberite *Samo me obvesti*; ta izbira potem ostane.
- **Nič več 33 po posodobitvi:** po ponovnem zagonu zaradi posodobitve je čas igranja mesto igre z dosežki, ki je še tekla, dal drugi igri, zato jih je nekaj časa teklo 33. Igre, ki tečejo skozi posodobitev, zdaj svoja mesta obdržijo.

## Igre iz družine Steam (1.6.9)

- **Poglejte, čigava je igra:** igre, ki vam jih posodi družina Steam, so zdaj v knjižnici z lastnikom. Tabela pokaže, kdo ima, deli in si izposoja koliko ter katerih vaših iger družina ne more igrati in zakaj.
- **Idlanje izposojenih iger je privzeto izklopljeno:** tekoča izposojena igra zasede izvod v družini. Ko je vklopljeno, program pusti pri miru igre, ki so jih drugi igrali v zadnjih 14 dneh, razen če je kakšen izvod prost. Dnevi, izvodi, igre hkrati in člani, ki jih izpustite, so nastavljivi, dosežki pa imajo svoje stikalo (`family_*` v `config.json`).
- **Spremenjeno vedenje:** izposojene igre, ki ste jih imeli nameščene, so prej neopazno tekle zraven. Zdaj čakajo, dokler tega ne dovolite. Ročni zagon posamezne igre vedno deluje.
- **Samo branje:** program nikogar ne povabi, nikogar ne odstrani in ničesar ne odobri. Potrebuje prijavo v Steam, Steam pa ne pove, kdo igra prav zdaj. Doslej preizkušeno samo s posnemanimi odgovori, ne s pravo družino.
- Dosežki in čas igranja štejejo za vaš račun, ne za lastnikovega. Igre za več igralcev z zaščito proti goljufanju pustite pri miru: prepoved zaradi goljufanja zadene tudi lastnika.
- Izvodi štejejo: če ima družina več izvodov, kot jih je drugih nedavno igralo, je eden prost in igra sme teči.

## Medtem ko teče

- Seznam pokaže vsako igro z *ure zdaj / cilj*, preostalim časom in stanjem (teče, čaka, končano).
- **Samodejno osveževanje** (privzeto vsake 3 minute) znova naloži knjižnico, zato se na novo prevzete igre pridružijo same.
- **Pripravljenost:** ko je vse končano, tek čaka na nove igre, namesto da bi se končal (`watch_for_new_games`).
- **Premor, medtem ko igrate** (0.7.2): če sami zaženete pravo igro, se idlanje začasno ustavi in potem nadaljuje.
- **Igranje v drugi napravi** (1.5.2): Idlanje se začasno ustavi, ko na vašem Steam Decku, prenosniku ali drugem računalniku teče igra, in se nadaljuje dve minuti po tem, ko jo zaprete. Igre, ki jih idla ta program, nikoli ne štejejo, čeprav jih tudi Steam kaže kot »igram«.
- **Desni klik** na igro: zaženi samo to, preskoči, odpri stran v trgovini, kopiraj AppID, nastavi svojo ceno.

## Alarmna žica: nadzoruj čas igranja (1.9.4)

- **Opazi sam:** program vsakih 10 minut Steam vpraša za lastne ure. Oglasi se, ko se dve uri nič ne prišteje, čeprav igre tečejo, ko so posamezne igre izpuščene ali ko se program in Steam razlikujeta za več kot 3 ure. Sporočilo gre v dnevnik, na računalnik in telefon, sledi pa mu sporočilo, da je spet vse v redu.
- **Skoraj nobenih lažnih preplahov:** Steam pogosto poroča pozno. Zato šteje samo resnični čas teka, alarm potrebuje več zaporednih preverjanj, premor, speč računalnik ali manjkajoči Steamovi odgovori čakanje začnejo znova, program pa se nauči, kako pozen je Steam običajno.
- **Določate vi:** vse meje so v nastavitvah pod »Alarmna žica«. Potreben je ključ Steam Web API; izposojenih družinskih iger ni mogoče preveriti.

### Alarmna žica: koliko manjka, zakaj in kako to odpraviti (2.8.6)

- **Nič več »nekaj je narobe«:** alarmna žica imenuje vsako prizadeto igro, z urami v programu, urami v Steamu, razliko med njimi in časom, od kdaj Steam ne šteje več. Pod tem je verjetni vzrok, na primer izpad interneta s časi, na računalniku in na telefonu.
- **Popravilo z enim dotikom:** »Znova zaženi igro« igro konča, jo zažene znova in nadoknadi manjkajoči čas. S »Popravi samodejno« program to naredi sam, največ dvakrat za vsako igro; potem pove, kaj še pomaga. Oboje je mogoče izklopiti, stran pa pokaže, kaj je bilo popravljeno in ali Steam spet šteje.
- **Zgodnejši alarm:** posodobitev programa čakanja ne začne več od začetka. Pri igri, ki se je že končala, za alarm zadošča 30 manjkajočih minut namesto treh ur. Obe meji sta v nastavitvah.

## Izpad interneta: teci naprej, potem primerjaj (2.5.1)

- **Ohrani mirno kri:** ko internet izpade, program to opazi, namesto da bi se pritoževal. Igre in dosežki tečejo naprej, čakajo samo brezplačni paketi. Enkrat na minuto (nastavljivo, 1–60) pogleda, ali je internet spet tu.
- **Potem kontrolni seznam:** ko je računalnik spet povezan, program s Steamom primerja, ali so čas igranja in dosežki prispeli, in nadoknadi, kar manjka. Meri, namesto da bi obljubljal: Valve dokumentira, da se dosežki pošljejo pozneje, o času igranja pa ne pove ničesar.
- **Informacijska tabla na telefonu:** ko naslednjič odprete aplikacijo za telefon, čeznjo enkrat leži tabla: kako dolgo računalnika ni bilo, kaj je teklo naprej in kaj je prispelo. Sporočilo vam pove, kdaj je računalnik spet tu in kako se je primerjava končala.
- **Lažnega preplaha ni več:** med izpadom je program lastno poskusno povezavo imel za igro, ki ste jo zagnali (»Spacewar«), in vsako minuto znova zagnal drugo igro.

### Izpade interneta odkljukajte, jih pozneje preverite in vidite vse naslove IP (2.8.5)

- **Odkljukano pomeni stran:** obvestilo o izpadu ima gumb »Označi kot prebrano«. Potem izgine s pregleda, na računalniku in na vsakem telefonu. Prej je ostalo ves dan.
- **Zgodovina izpadov:** računalnik si zapiše, kdaj interneta ni bilo, koliko časa in ali je potem vse prispelo v Steam. Računalnik in telefon jo pokažeta pod »Internet in naslovi IP«, s številom, skupnim časom in najdaljšim izpadom. Kako dolgo se hrani, ali kratki izpadi štejejo in ali se sploh zapisuje, določite vi (*Nastavitve → Predpomnilnik*).
- **Katera naprava ima kateri IP:** ista stran našteje naslove računalnika in vaših telefonov: domače omrežje, mobilno omrežje, VPN in naslov, ki ga vidi internet, z državo. Dotik enega kopira. Naslov na internetu prihaja iz Cloudflara; to lahko izklopite.

## Zaščita

- **Zaščita vračila** (0.6.3): igre, kupljene pred manj kot 14 dnevi **in** igrane manj kot 2 uri, ostanejo pri miru, zato vas idlanje nikoli ne stane pravice do vračila.
- **Seznam izjem:** igre z zaščito proti goljufanju se nikoli ne zaženejo.
- Steam dovoli 32 iger hkrati na račun; program te meje nikoli ne preseže.

## Spanje računalnika (2.7.9)

Računalnik ne zaspi sam, dokler kaj teče. Ko je vse končano, lahko na željo zaspi.

- **Nič več dremanja:** dokler tečejo čas igranja, dosežki, brezplačni paketi ali zbirateljske karte, računalnik ne zaspi sam. Zaslon se še vedno lahko izklopi, in takoj ko je delo končano, sme računalnik spati kot običajno. Na bateriji je to izklopljeno.
- **Šteje tudi prodaja (3.2.8):** medtem ko se vaš inventar objavlja na tržnici, računalnik prav tako ne zaspi in se ne izklopi.
- **In potem ugasnemo luč, na željo:** ko je vse končano, gre lahko računalnik v spanje, mirovanje ali se zaustavi. Privzeto izklopljeno (*Nastavitve → Spanje računalnika*) in po enem kratu se spet izklopi samo, če tega ne želite vsakič.
- **Nič se ne izgubi:** najprej se 10 minut nihče ne sme dotakniti miške in tipkovnice, potem okno pred vsem drugim odšteva od 2 minut: prekliči, pozneje ali zdaj. Noben program ni nikoli zaprt na silo; če je kaj neshranjenega, Windows vpraša in računalnik ostane vklopljen.
- **Obzirno:** počaka, medtem ko igrate, medtem ko računalnik drži budnega drug program (film, prenos) in po želji ob določenih urah. Teki, ki ste jih ustavili sami, ne štejejo kot končani. Prekliče ga tudi »Ustavi vse« na telefonu.
- **Dobro je vedeti:** zapiranje pokrova ali spanje, ki ga izberete sami, vedno deluje. V Linuxu zaustavitev deluje samo v GNOME in KDE, ker druga namizja odprtih programov prej ne vprašajo; macOS nima mirovanja.

## Nevidno za prijatelje (3.2.9)

- Medtem ko se igre idlajo, vas Steam prijateljem kaže kot nepovezane. Nato se vrne vaše staro stanje. Na vašem profilu to ne spremeni ničesar: ure in nedavno igrane igre tam ostanejo vidne, kot dovoljujejo vaše nastavitve zasebnosti.
- **Skriti, preden se zažene prva igra:** najprej se spremeni vaše stanje, igre sledijo. Po zadnji igri se vrne vaše staro stanje, tudi če se je program vmes sesul ali je bil zaprt.
- **Izklopljeno, dokler ne vklopite:** *Nastavitve → Nevidno za prijatelje*. Izberete nevidno ali brez povezave, stanje pozneje, za katere načine in med katerimi urami. Stanje, ki ga spremenite sami, ostane.
- »Kot prej« deluje samo, če Steam programu pove vaše stanje. Če ga ne, se nič ne skrije in dnevnik to pove. Stalno stanje deluje vedno.
- **Tudi v Androidu in na iPhonu:** strani za čas igranja in dosežke pokažeta, ali ste skriti, »Zdaj me pokaži« ali »Spet me skrij« pa to spremeni za ta tek. Tudi vse nastavitve so na telefonu.
- Sicer prva igra počaka največ 12 sekund in se zažene tudi, če Steam ne sodeluje. (*Igre zaženi šele, ko sem skrit/-a*)

## Plačane cene (3.3.0)

- Iz Steama prebere vašo zgodovino nakupov, da cena na uro računa s tem, kar ste res plačali. Potrebuje spletno prijavo (sessionid in steamLoginSecure). Program samo bere: nikoli ničesar ne kupi ali vrne, seznam pa ostane v tem računalniku.
- **Cena na uro končno računa z vašim denarjem:** kot vir cen izberite »Kaj sem res plačal/-a (zgodovina nakupov)« in cilj ter statistika uporabita, kar ste plačali na razprodaji, namesto polne cene. Če program kakšnega imena ne prepozna, mu enkrat poveste, katera igra je to.
- Steam pokaže samo vsoto košarice. Program jo razdeli in take cene označi kot oceno (≈).
- **Vračila na očeh:** Steam igro vzame nazaj v 14 dneh in z manj kot 2 urama časa igranja. Seznam pokaže zadnji dan, program pa vas opozori, preden mine ali ko se je taka igra zelo pocenila. Odločite in v Steamu kliknete sami.
- **Tudi v Androidu in na iPhonu:** stran »Plačane cene« v knjižnici pokaže vsote, nakupe in roke, z iskanjem in filtri. Vidijo jo samo skrbniški telefoni, če na računalniku ne izberete drugače, telefon pa ne hrani ničesar.

## Koliko elektrike stane idlanje (3.0.9)

- **Jasen znesek namesto občutka:** stran statistike na računalniku in stran *Čas igranja* na telefonu pokažeta, koliko idlanje stane danes, v 7 dneh, ta mesec, letos in skupaj. Štejejo tudi že zabeležene ure. Veliko iger hkrati je še vedno en računalnik, zato se njegova moč šteje samo enkrat.
- **Ocena in kot taka označena:** program porabe ne more izmeriti. Začne s tipičnimi vrednostmi (60 W, 0,373 € na kWh) in to pove, dokler ne vnesete svojih. Če katero vrednost spremenite, se preteklost preračuna.
- **Če je računalnik tako ali tako vklopljen:** potem šteje samo nekaj dodatnih vatov idlanja, vedno ali ob urah in dneh, ki jih izberete. Mogoča je druga cena za nočno tarifo, na voljo pa je 30 valut.

## En gumb ustavi vse (1.9.7)

- **Ustavi vse:** z enim klikom konča vse tekoče delo: igre, dosežke, brezplačne pakete, zbirateljske karte, iskanja in prenose. Program ostane odprt, samodejni zagoni pa počivajo, dokler sami česa ne zaženete.
- **Ustavi vse in zapri:** vse čisto konča, shrani in potem program dokončno zapre, z vsem v ozadju. Za razliko od X se nikoli samo ne umakne k uri.
- **Vaša izbira:** kaj se ustavi, ali prej vpraša, kako dolgo samodejni zagoni počivajo in koliko časa imajo igre za zapiranje. Oba gumba sta tudi v meniju ikone ob uri.

## 🏆 Lovec na mesta (1.9.5)

- **Skupni čas igranja z odštevanjem v živo:** stran statistike brez povezave sešteje ure vse vaše knjižnice in do sekunde odšteva do naslednjega cilja: 10.000, 20.000, 50.000 … ali enega vsakih 2.000 ur, kakor želite. Odštevanje se premika samo, medtem ko igre tečejo.
- **Vaš resnični tempo:** program izmeri, koliko ur na dan se zares nabere, namesto da bi predpostavil 32 iger noč in dan. Če bo vaš ciljni čas igranja dosežen pred naslednjim ciljem, to pove. Zraven je naziv, od »Novinec« do »Gospodar ur«.
- **Vaše mesto na Steam Ladder (2.1.2):** z lastnim ključem Steam Ladder vidite tudi svoje mesto na svetu, v regiji in državi ter koga in kdaj prehitite naslednjega. Brez ključa vse drugo deluje enako. Ključ dobite v svojem računu na steamladder.com, shranjen je šifrirano in ne gre nikamor drugam. Program sam vpraša vsakih 10 minut (nastavljivo, 3.0.0), pogosteje samo z gumbom, ob številkah pa je povezava na steamladder.com.
- **Lovec na mesta: vsako naslednje mesto, tudi daleč pod prvimi 100 (2.9.2):** Napredek vsak dan: program si ob vsakem pogledu zapomni vaše mesto na Steam Ladder. Ob državi, regiji in svetu vidite, koliko mest ste pridobili od prejšnjega dne (ali tedna, meseca, čisto prvega pogleda). Naslednja mesta: tabela pokaže mesta tik nad vašim, koliko ur stanejo in približno kdaj pridete tja. Nastaviti je mogoče korake, število vrstic in primerjavo, vse do vsakega posameznega mesta. Številke namesto imen: Steam Ladder programu pove samo imena najboljših 100. Ure za mesta pod njimi so najprej ocenjene in po približno enem dnevu sledijo vašemu resničnemu vzponu. Da se vaše mesto zares premika, program pred pogledom prosi Steam Ladder, naj znova prebere vaš profil, največ vsake 4 ure; to je mogoče izklopiti.
- **Majhna zabava, ko vaš skupni čas igranja doseže cilj, na računalniku in na telefonu (3.0.7):** 20.000 ur se zgodi samo enkrat: ko vaš skupni čas igranja doseže cilj, to povesta računalnik in aplikacija za telefon. Vsak cilj se proslavi natanko enkrat, tudi po ponovnem zagonu. Če ste ga presegli do 7 dni pred to posodobitvijo, se zabava nadoknadi. Ni v napoto: majhno obvestilo z gumbom »Pokaži sliko«, nič več. Počaka, medtem ko igrate sami, ponoči pa do jutra. Slika za deljenje: vaše ure, dnevi brez premora, datum in število iger, široka, kvadratna ali pokončna. Na računalniku jo shranite ali kopirate, na telefonu delite. Do takrat ostane na vaši napravi. Vsi doseženi cilji so shranjeni pod Doseženi cilji. Vaši cilji: 20.000 ur je samo začetek. Pod Nastavitve → Lovec na mesta → Zabava ob cilju jih vnesete, kolikor želite, tudi z imeni, ali proslavite cilje odštevanja. Nastaviti je mogoče tudi konfete, tihe ure, barve in kaj je na sliki.
- **Steam Ladder vprašajte znova z enim dotikom, na telefonu in na računalniku (3.0.0):** Gumb kar ob številkah: »Steam Ladder vprašaj znova« je na telefonu pod Skupno ur in v oknu na računalniku pod vašimi mesti. Telefon to preda računalniku, ključ ostane tam. Država, regija in svet naenkrat: računalnik vsakih 10 minut naloži vse tri. Med njimi preklapljate pri naslednjih mestih, brez novega vprašanja. Nove ure ob stalnih časih: ob 0., 4., 8., 12., 16. in 20. uri program prosi Steam Ladder, naj znova prebere vaš profil. Če zavrne, program poskusi znova vsako minuto. Prvič počaka na naslednjega od teh časov. Oba intervala je mogoče nastaviti. Omejitev na očeh: na dnu vidite, koliko od 1.000 zahtev na uro je porabil ta program in od kdaj lahko Steam Ladder prebere nove ure. Program šteje svoje zahteve, ker Steam Ladder tega ne pove. Po »preveč zahtevah« za eno uro počiva.
- **Računalo za dohitevanje za lestvico časa igranja posamezne igre (3.0.8):** Kdaj koga prehitite: vtipkajte ure drugih igralcev, če želite, več naenkrat. Program pokaže, koliko časa traja in kateri dan ste spredaj: če nehajo, če nadaljujejo kot doslej in če jim teče ves čas. Vaše ure so že tam. Povezava namesto tipkanja: prilepite povezavo do javnega profila Steam in računalnik ure ter tempo zadnjih dveh tednov dobi iz Steama samega. Pri vtipkanih urah program izračuna tempo, takoj ko jih dan pozneje vtipkate znova. Pove tudi »nikoli«: igra šteje največ 24 ur na dan, zato nikogar, ki mu teče neprekinjeno, ni mogoče dohiteti. Program vas opozori tudi, če bi vaš ciljni čas igranja igro ustavil že prej. Kje to najdete: igro na seznamu časa igranja kliknite z desno tipko → »Dohiti na lestvici …« ali uporabite gumb »Računalo za dohitevanje« na strani statistike. Telefon izid pokaže na strani igre. Program lestvic posameznih iger na steamladder.com ne bere; odpre jih povezava.
- **Lovec na mesta: mesta in ure v enem seznamu, kartice s številkami na vrhu (3.0.1):** En seznam namesto dveh: naslednja mesta in cilji v urah so na enem seznamu, razvrščeni po urah. Vsaka vrstica kaže mesto in ure drugo ob drugem. Pri cilju, kot je 20.000 h, vidite tudi, na katero mesto vodi (≈ = ocenjeno). Lažje branje počez: vsaka druga vrstica je osenčena, vrstica pod miško pa izstopa. Nastavitve → Lovec na mesta → Senči seznam mest in ciljev ponuja vrstice, stolpce, oboje ali nič. Najprej pregled: kartice z naslovi, skupnim časom igranja, vrednostjo računa in dosežki so zdaj nad Lovcem na mesta. To je mogoče izklopiti (Nad Lovcem na mesta pokaži kartice s številkami). Boljša ocena: hiter ali počasen vzpon ne popači več mest blizu prvih 100, vsaka vrstica pa uporablja tempo, prikazan nad seznamom.

### Primerjava samo plačanih iger, ure v živo na iPhonu (2.4.9)

- **Dve vsoti ena pod drugo:** lovec na mesta zdaj pokaže tabelo z vso vašo knjižnico in samo s plačljivimi igrami: ure, igre, kaj teče, tempo in naslednji cilj. Obe štejeta vsako sekundo.
- **Eno stikalo za vse:** naslov, odštevanje in tabela ciljev preklapljajo med *Vse* in *Samo plačane igre*. Ali igre, ki niso več naprodaj, štejejo kot plačljive, določite vi.
- **(2.7.3) Nov pogled na vsoto: »Steam šteje«.** Izpusti igre, ki jih Steam šele spoznava, na računalniku in v aplikacijah za telefon, s svojim odštevanjem in svojimi cilji. Na telefonu preklopite z dotikom vrstice.
- **(2.7.6) Skupni čas igranja z do 20 decimalkami:** od četrte naprej se razdeli na ure, minute, sekunde, milisekunde in tako naprej vse do atosekund. Šteje v živo, na računalniku in v aplikacijah za telefon.
- **Pošteno glede šale:** Steam šteje samo minute, program šteje od tam naprej. Njegova ura se konča pri nanosekundah. Trije koraki pod tem so čista predstava in nastavitev to tudi pove.
- **(2.8.4) Odštevanje brez ploščic:** čas do naslednjega cilja je zdaj zapisan kot skupni čas igranja, v eni preprosti vrstici: 3 dni · 21 h · 47 min · 49 s. Ves del je bolj strnjen.
- **(2.8.4) Dva cilja hkrati:** poleg naslednjega cilja teče drugo odštevanje do oddaljenega, 100.000 ur, če ga ne spremenite (*Nastavitve → Lovec na mesta → Drugi cilj ob njem, v urah*, 0 = izklopljeno). V ozkem oknu sta eno pod drugim.
- **(2.8.4) Vsota v dnevih:** pod skupnim časom igranja piše »= skupaj 730,4 dneva«. To je isti čas, le preračunan, ničesar ni treba prišteti. Po želji se razdeli na dni, ure, minute in sekunde ali izklopi (*Pod skupnim časom igranja ga pretvori v dni*).
- **Aplikacija za iPhone:** skupno število ur pokaže dve decimalki in šteje v živo, z istim stikalom za plačljive igre.

## Predvideni čas (ETA)

Program se nauči, kako hitro v resnici dela in kdaj je vaš računalnik običajno vklopljen. Predvideni konec je pravi datum. Z miško se postavite na kartico ETA in videli boste, kako je izračunan.

**Skupni ETA (vsi načini)** (1.0.7): trak na vrhu pregleda združi brezplačne pakete, dosežke in čas igranja. Tečejo drug ob drugem, zato je skupni čas trenutek, ko konča najpočasnejši način – *ozko grlo* –, ne vsota. Prevzete igre se najprej odklenejo in nato idlajo; dosežki in čas igranja si delijo Steamovih 32 mest. Ko ne teče nič, pokaže predogled korakov brezplačnih paketov, ki ste jih obkljukali.
