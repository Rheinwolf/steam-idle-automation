# Dosežki 🏆

> Dosežki so **privzeto izklopljeni**. O odklepanju odločate vi – številni igralci ga imajo za goljufanje v lastnem profilu, nekatere igre pa se nanj odzovejo.

## Načini

- **Samo dosežki:** program gre skozi igre z dosežki in jih odklepa brez idlanja časa igranja (seja 5 sekund na igro).
- **Pogled dosežkov posamezne igre** (0.6.7): desni klik na igro › *Dosežki …* pokaže vsak dosežek z deležem odklepov. Posamezne dosežke odklenite ali **znova zaklenite**.
- **Naravno odklepanje** (0.6.8): najprej najpogostejši dosežki (po svetovnem deležu odklepov) z naključnim premorom med njimi – videti je kot pravo igranje in ne 50 trofej v eni sekundi.

## Nastavitve

| Nastavitev | Pomen |
|---|---|
| Iger hkrati (`achievements_max_parallel`) | ločeno od časa igranja, privzeto 1 |
| Največ na igro (`achievements_max`) | `0` = vsi |
| Premor vmes (`achievements_delay_seconds`) | sekund med dvema dosežkoma |
| Naključno do (`achievements_delay_max_seconds`) | pri naravnem odklepanju: naključni premor med obema vrednostma |
| Naravni vrstni red (`achievements_natural`) | najprej pogosti |
| Vrstni red (`achievements_order`) | napredek, največ/najmanj dosežkov, največ odprtih, ime, naključno |

## Tempo odklepanja kot pri prehodu igre (1.5.4)

Za način za dosežke: vrstni red in premori sledijo resničnemu prehodu namesto stalnemu številu sekund. Vsaka igra ostane odprta ves svoj čas in obdrži svoje mesto. Namenjeno dosežkom za enega igralca na lastnem računu; seznam izjem (večigralske igre in igre z zaščito proti goljufanju) še vedno velja.

- **Vrstni red in premori iz svetovnih deležev odklepanja:** najprej pogosti dosežki, in čim redkejši je naslednji, tem daljši je premor. Nastavite ure na igro ali povprečne minute na dosežek.
- **Ali kot javni profil prijatelja:** enak vrstni red in premori kot v prijateljevih časih odklepanja, če želite, hitreje. Dosežki, ki jih prijatelj nima, in igre, ki jih profil ne kaže, sledijo svetovnim deležem ali ostanejo zaklenjeni – kakor izberete.
- **Privzeto izklopljeno, vsaka vrednost nastavljiva:** nova skupina nastavitev *Tempo odklepanja (kot pri prehodu)* z naključnim odstopanjem, najkrajšim in najdaljšim premorom in predogledom v živo (`ach_pace_*` v `config.json`). Seznam izjem še vedno velja, ustavljen tek se nadaljuje pozneje, Steam pa kot vedno pokaže resnični datum odklepa.

## Tempo odklepanja po resničnih profilih (2.5.4)

- **Več profilov:** kot predloga lahko služi do pet javnih profilov. Program vzame prvega, ki ustreza, ali tistega z največ dosežki. Preskoči profile, ki so zasebni, imajo premalo časov odklepanja ali so večino dosežkov dobili v istem trenutku.
- **Ustreza vašemu času:** prevzemite vrstni red in premore ali samo vrstni red ter vso predlogo raztegnite ali skrčite na želene ure. Dosežki, ki jih profil nima, gredo lahko vmes, kamor ustreza njihov svetovni delež. Na željo se ponoči nič ne odklene.
- **Predogled za vsako igro:** »Predloga tempa« pri dosežkih igre pokaže vrstni red, premor in pričakovani čas, preden se kar koli zgodi. Vsaka igra ima lahko svoj profil.
- **Shrani se malo:** samo imena dosežkov in sekunde med njimi, brez imena, brez SteamID, brez datuma. Začasno ustavljena igra nadaljuje z isto predlogo, tudi brez povezave (30 dni, nastavljivo, izbrisljivo na strani predpomnilnika).

## Izgubljenih 100 %: končane igre, ki so dobile nove dosežke (3.2.0)

Razvijalec igri, ki ste jo končali že davno, doda dosežke in igra tiho pade pod 100 %. Program si zapomni vaše popolne igre, jih primerja s Steamom in vam pove, ko se to zgodi. S spletnim ključem API vpraša sam Steam; brez njega bere samo datoteke odjemalca Steam v tem računalniku, zato se nekatere spremembe pokažejo pozneje.

- **Program pazi na vaše popolne igre:** ko razvijalec igri, ki ste jo že zdavnaj končali, doda dosežke ali jih nekaj ponastavi, igra tiho pade pod 100 %. Zdaj dobite sporočilo, seznam pa pokaže, katera igra je to, kdaj se je zgodilo in koliko dosežkov manjka.
- **Nazaj na 100 %:** izberete, ali način za dosežke take igre vzame takoj, počaka nekaj dni ali jih prepusti vam. Gumb v seznamu po vprašanju preda eno igro ali vse.
- **Popravljeno:** igre, ki je bila enkrat končana, način za dosežke ni nikoli več pogledal, zato so poznejši dosežki za vedno ostali zaklenjeni.
- **Vse nastavljivo:** kako pogosto pogleda, kaj se sporoči in od koliko novih dosežkov naprej, igre iz družine Steam, sporočila na računalniku in telefonu.
- **Android in iPhone:** isti seznam z istimi gumbi, na strani Dosežki in na prvi strani, takoj ko je katera igra odprta.

## Najhitrejših 100 %, iskanje vodnikov in dosežki skozi čas (1.6.5)

- **Katera igra je skoraj končana?** *Najhitrejših 100 % …* na pregledu in v statistiki vaše nedokončane igre razvrsti po tem, koliko je še na poti, po svetovnih deležih odklepanja dosežkov, ki jih še potrebujete. Trud je število točk za primerjavo iger, ne število ur.
- **Vodnik za vsak dosežek:** *Poišči vodnik* odpre iskanje natanko za ta dosežek, v Steamu, Googlu, DuckDuckGo, Bingu, na YouTubu ali na vašem naslovu.
- **Dosežki skozi čas:** stolpični graf v statistiki pokaže vaše odklepe na dan, teden, mesec ali leto, z najboljšim dnem in številom zaporednih dni. S ključem API časi prihajajo iz Steama, brez njega iz datotek odjemalca Steam na tem računalniku. Vse možnosti so v nastavitvah (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Seznami

Zavihki **Vse / Odprto / Končano / Preverjeno / Preskočeno**. *Preverjeno* so igre, pri katerih ni bilo mogoče odkleniti ničesar (npr. dosežki, zaščiteni s strežnikom).

- **Znova poskusi zaščitene:** zavihki dosežkov imajo nov gumb *🔁 Znova poskusi zaščitene (n)*, kot *Znova poskusi preskočene* pri brezplačnih paketih. Vsak naslov iz *Preverjeno* pošlje nazaj na *Odprto*, naslednji tek dosežkov pa ga znova preveri po Steamovem trenutnem seznamu. Dosežkov, ki jih Steam označi za zaščitene (samo strežnik), še vedno ne more odkleniti nobeno orodje – nov poskus pomaga, če je bila igra posodobljena ali je prej kaj spodletelo. (0.9.4) Od 0.9.6 se gumb *🔁 Poskusi znova ▾* pokaže samo na zavihku *Preverjeno*, ločeno in brez številke; njegov meni ponudi vse zaščitene naslove, posamezen naslov pa se znova poskusi z desnim klikom.
- **Brez licence:** Po brezplačnem koncu tedna, vračilu ali izposoji igra ostane na seznamu, vendar je Steam ne zažene več. Take igre štejejo za preverjene, namesto da bi v vsakem teku spodletele, in se vrnejo same, ko jih imate. (1.7.5)
- **Tek gre naprej:** Steam ne odklene dosežkov DLC-ja, ki ga na vašem računu ni, program pa je kljub temu trkal pri vsakem. Zdaj najprej vpraša Steam, jih izpusti, igro odkljuka, ko je vse drugo končano, in njeno mesto prepusti naslednji. Izpuščeni so tudi dosežki, ki jih je razvijalec arhiviral. (2.4.5)
- **»Manjkajoči DLC-ji«:** gumb nad seznamom dosežkov pokaže vsak tak DLC z njegovo igro, številom dosežkov in ceno. Brezplačnega z enim klikom odprete v Steamu; program sam nikoli ničesar ne kupi in ne doda. (2.4.5)
- **Vrne se sama:** ko je DLC na računu, 10 minut po tem, ko ste ga odprli v Steamu, ali po 7 dneh je igra spet odprta. Vse to je mogoče prilagoditi ali izklopiti. (2.4.5)
- **Brez premora po zavrnitvi:** če Steam dosežek zavrne, program pred naslednjim ne čaka več. (2.4.5)
- **Številke vrstic:** številka čisto levo kaže mesto na seznamu, kakor je prikazan prav zdaj. Je samo v pomoč pri drsenju in ničesar ne razvršča; vrstni red določa meni. V nastavitvah jo je mogoče izklopiti. (1.7.6)

## Zaščiteni dosežki

Nekatere igre hranijo dosežke na svojih strežnikih. Program prebere Steamovo shemo (`appcache/stats/UserGameStatsSchema_<id>.bin`) in jih preskoči, namesto da bi poskušal znova in znova. Igre, ki jih Steam zavrne (npr. napaka pri zagonu), so v trenutnem teku preskočene.

## Števila vnaprej

S ključem API vidite *odklenjeno / skupaj* za vsako igro takoj, igre s 100 % pa so samodejno preskočene. Brez ključa števila kažejo samo igre, ki jih ima Steam že v predpomnilniku.

**Dve števili dosežkov** (1.0.9): *Celotna knjižnica* šteje vsak dosežek vsake vaše igre. *Kot profil Steam* izpusti igre, ki imajo v trgovini oznako »Steam is learning about this game« – teh Steam v vitrini dosežkov in med končanimi igrami v profilu ne šteje. Vsako vklopite ali izklopite v nastavitvah ob *Naravnem odklepanju*. Prvo preverjanje vsaki 2 sekundi prebere eno stran trgovine in si jo nato zapomni (`profile_features_cache.json`). Iger, ki strani v trgovini nimajo več, ni mogoče preveriti in se štejejo. Od 1.1.3 nastavitve kažejo, kako daleč je to preverjanje (*preverjenih x od y iger*), *Začni preverjanje znova …* pa predpomnilnik povsem izbriše in vsako igro preveri na novo. Od 1.1.3 se prebere stran vsake igre v trgovini; »več kot 100 dosežkov« ali zbirateljske karte ne dokazujejo, da igra šteje.

**Ves katalog Steam** (1.1.9): z vklopljeno možnostjo *V predpomnilnik shrani ves katalog Steam* program ne preverja samo vaše knjižnice, ampak vsako aplikacijo v Steamu – najprej vaše igre, nato vse druge. Nove igre so tako že znane, ko pridejo. *Posodobi katalog* vpraša samo za nove in spremenjene aplikacije (enkrat na dan tudi sam), *Znova zgradi katalog …* izbriše `steam_catalog.json` in `profile_features_cache.json` ter začne iz nič. Prvi polni tek v ozadju traja približno dva dni. Potrebuje vaš spletni ključ API in SteamID64.

**Vse v katalogu** (1.2.0): katalog hrani tudi podatke trgovine za vsako aplikacijo – vrsto (igra, demo, DLC, modifikacija, programska oprema, glasbena podlaga …), ceno, popust in ali ima dosežke ali zbirateljske karte. Za števila dosežkov in preverjanje po profilu Steam se vpraša samo pri aplikacijah z dosežki. *Statistika kataloga …* pokaže skupna števila.

**Preverjanje po profilu Steam spet zajame ves katalog (najprej števila, 429 upočasni)** (1.2.8): igre, ki jih trgovina označi s *Steam Achievements*, se preverijo tudi, ko njihovo točno število še ni znano, preverjanje pa ves katalog zajame takoj, ko so števila tu, namesto da bi čakalo na podatke trgovine.

**Potencial dosežkov** (1.2.0): zavihek dosežkov zdaj pokaže tudi, koliko dosežkov bi lahko imeli, če bi prevzeli vsak brezplačni paket in v njem odklenili vsak dosežek (*Potencial …*: vaši dosežki, brezplačni paketi, ki jih še nimate, njihovi dosežki, skupno število, kaj je še odprto, in brezplačni paketi z največ dosežki). Aplikacije, ki jih že imate, se štejejo enkrat.

**Tabela: kaj je mogoče v vsem Steamu** (2.2.1): **Vse na en pogled:** majhna tabela na zavihku dosežkov ima tri vrstice: *Knjižnica*, *Z vsemi brezplačnimi paketi* in *Vse igre na Steamu*. Vsaka pokaže igre, njihove dosežke, kaj že imate, in pod *Steam šteje* delež, ki se pokaže v vašem profilu. Vsaka vrstica vsebuje tisto nad sabo. **Brez izmišljenih številk:** zadnja vrstica potrebuje katalog Steam v predpomnilniku; do takrat to pove, namesto da bi kazala ničlo. Dokler igre niso preverjene, *≥* pomeni »najmanj«. Igre, ki niso več naprodaj, so izpuščene, opomba pa pove, koliko dosežkov je to. **Nastavljivo:** gumb *Tabela* jo zloži, stolpce, igre, ki niso več naprodaj, in demo različice pa preklopite v nastavitvah. V nizkem oknu ima prednost seznam, klik na gumb pa tabelo vseeno pokaže.

## Urejevalnik statistike in dosežkov (1.3.7)

Desni klik na igro → *Uredi statistiko (spremeni vrednosti) …* odpre vsako statistiko igre: ime, trenutno vrednost, privzeto vrednost in meje, ki jih določa igra. Kliknite vrstico, vtipkajte novo vrednost (`1 000`, `1,5` in `1.5` delujejo) in pritisnite *Shrani*. Preden gre kar koli v Steam, program preveri pravila igre: pod najmanjšo vrednostjo, nad največjo ali manj kot prej pri statistiki, ki lahko samo raste, je blokirano; večji skok, kot ga igra dovoli na shranjevanje, ali zelo velika sprememba pokaže opozorilo. 🔒 označuje zaščiteno statistiko (spremeni jo lahko samo strežnik igre), ⌀ povprečja (samo branje).

Pred vsakim shranjevanjem gredo stare vrednosti v `stats_backups/<AppID>/` v podatkovni mapi; *Varnostna kopija …* jih vrne. *Ponastavi vse …* (prej vklopite v nastavitvah) ponastavi vso statistiko, po želji tudi vse dosežke – tega Steam ne more razveljaviti. Vse možnosti so v *Nastavitve → Urejevalnik statistike in dosežkov*; glejte [pregled nastavitev](sl-Settings-Reference).

## Nabori dosežkov s cilji (2.5.9)

- **Zavihek »Nabori«:** desni klik na igro → dosežki → »Nabori«. Vsaka posodobitev, DLC ali razred, ki ga Steam vodi kot nabor, dobi svojo vrstico s trakom, s tem, kaj še manjka, in s tem, kaj je nedosegljivo.
- **Cilj za vsak nabor:** 50 %, navadno število ali 0, da nabor pustite pri miru. »Odkleni do cilja« odklene natanko toliko, privzeto najprej najpogostejše.
- **Tek se tega drži:** ko je vsak nabor pri svojem cilju, je igra odkljukana in njeno mesto dobi naslednja. Nov cilj jo odpre znova.
- **Tudi ročno:** dosežki manjkajočega DLC-ja in arhivirani so označeni s 🧩 in izpuščeni, ko odklepate sami, kot je tek počel že prej.
- **Pošten rezultat:** program po shranjevanju pogleda še enkrat in pove, koliko jih je Steam izpustil, zavrnil ali vzel nazaj.
