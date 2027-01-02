# Upravljanje s telefonom 📱

Program na računalniku upravljajte s telefonom – brez oblaka, brez računa. Telefon govori neposredno z vašim računalnikom.

## Dva načina

| | Stran v brskalniku | Aplikacija za telefon |
|---|---|---|
| Namesti | nič – odprite stran, *Add to Home Screen* | Android `.apk` / iPhone `.ipa` iz izdaje |
| Več računalnikov | ne | da |
| Obvestila v ozadju | omejeno | da |

## Vklop (računalnik)

*Nastavitve → Upravljanje s telefonom* (2.8.9)

**1. Vklopite**

Ta program glejte in upravljajte s telefona. Trije koraki in konec.

**2. Kje želite uporabljati telefon?**

- **Samo doma:** Telefon in računalnik sta v istem omrežju Wi-Fi. Ničesar drugega ni treba nastaviti.
- **Doma in zdoma:** Doma vse teče naprej prek vašega omrežja Wi-Fi. Zdoma se doda vaš brezplačni poštni predal Cloudflare. Telefon seznanite samo enkrat in med obema preklaplja sam.

## Seznanitev (telefon)

### Samo doma

1. Telefon mora biti v istem omrežju Wi-Fi kot ta računalnik.  
2. Odprite aplikacijo na telefonu, dotaknite se »Dodaj računalnik« in skenirajte to kodo QR. Brez aplikacije: skenirajte jo s kamero in povezavo odprite v brskalniku.  
3. Če Windows vpraša o požarnem zidu, kliknite »Dovoli dostop«.  
To naredite samo enkrat na telefon.  

### Doma in zdoma

1. Odprite aplikacijo na telefonu. Ni pomembno, kje ste, mobilni podatki in VPN so v redu.  
2. Dotaknite se »Dodaj računalnik« in skenirajte to kodo QR.  
Enkrat na telefon je dovolj. Potem preklaplja sam: doma vaš Wi-Fi, zdoma vaš poštni predal.  
Kode ne pokažite nikomur drugemu, saj spusti telefon noter.  

## Namestitev aplikacije

- **Android:** prenesite `SteamIdleAutomation-vX.Y.Z-Android.apk`, odprite ga in enkrat dovolite *Namestitev neznanih aplikacij*. Posodobitve se namestijo čez staro različico.
- **iPhone:** prenesite `…-iOS-unsigned.ipa`, namestite ga s [Sideloadly](https://sideloadly.io/) in svojim brezplačnim Apple ID. Apple takim aplikacijam dovoli teči 7 dni; Sideloadly jih podaljšuje, medtem ko teče na računalniku.

## Kaj lahko počnete

Pregled z napredkom in preostalim časom; zagon in ustavitev časa igranja, dosežkov in brezplačnih paketov; seznami z iskanjem; zagon posameznih iger; sprememba števila iger hkrati; branje dnevnika; obvestila (cilj dosežen, paketi dodani, tek končan). Dosežki se zaženejo šele po potrditvi na telefonu.

**Alarm ob nedosegljivosti:** če računalnik ni dosegljiv 30 minut (15–240, nastavljivo za vsak računalnik), vas telefon obvesti enkrat in še enkrat, ko je spet tu.

## Varnost

- **Privzeto izklopljeno.**
- Vsaka zahteva potrebuje kodo za seznanitev; 10 napačnih kod ta naslov zaklene za minuto. *Nova koda* odklopi vse telefone.
- **Šifrirano (0.7.7):** HTTPS s potrdilom, ki ga računalnik izdela sam. Koda QR nosi njegov prstni odtis, zato aplikacija sprejme samo *vaš* računalnik (pinning) – nihče v istem omrežju Wi-Fi ne more prisluškovati. Od 0.8.2 potrdilo izdela preverjena knjižnica `cryptography`/OpenSSL.
- **Novo potrdilo:** nikoli / ob vsakem zagonu (privzeto) / vsakih X dni ali tednov. Seznanjeni telefoni ga prevzamejo sami.
- Brskalnik opozori enkrat na potrdilo (doma narejeno) – to je pričakovano.

## Ostane seznanjen (1.2.2)

- Koda za seznanitev, geslo za seznanitev, ključ Steam API, ključ IsThereAnyDeal in ključ UI so v `config.json` shranjeni **šifrirano** (Windows DPAPI – odpre jih lahko samo vaš račun Windows na tem računalniku). Nešifrirane vrednosti starejših različic se šifrirajo ob prvem zagonu. Po vnovičnem zagonu aplikacije ali računalnika se telefon preprosto znova poveže.
- Aplikacija na telefonu svoje seznanitve hrani v varni shrambi telefona (Keystore / Keychain).
- **Nov naslov IP?** Aplikacija v domačem omrežju vpraša po svojem računalniku (z ID-jem, narejenim iz gesla za seznanitev) in nov naslov prevzame sama. iPhone: aplikacije, ki niso nameščene iz trgovine, takega iskanja morda ne smejo pošiljati – nov naslov enkrat vtipkajte.

## Enkratne kode (1.2.2)

- Aplikacija ne pošilja več stalne kode, ampak **8-mestno enkratno kodo** (TOTP, RFC 6238, HMAC-SHA256), ki se spremeni vsakih 30 sekund in nastane iz gesla za seznanitev. Koda, ki jo kdo prestreže, je pol minute pozneje brez vrednosti.
- Nova seznanitev dobi naključno **geslo s 128 znaki**. *🔑 Geslo za enkratne kode …* naredi novo ali sprejme vaše (16–128 vidnih znakov). Sprememba odklopi vse telefone – kodo QR skenirajte znova.
- Uri telefona in računalnika se lahko malo razlikujeta; aplikacija to popravi sama. Stran v brskalniku še naprej uporablja kodo za seznanitev.

## Nastavitve aplikacije (1.2.2)

Ikona zobnika v aplikaciji: **Začetni zaslon** – samodejno (naravnost na računalnik, če je prikazan samo eden), vedno pregled, nazadnje odprti računalnik ali en stalen računalnik. **Prikazani računalniki** – skrijte tiste, ki jih ne uporabljate; ostanejo seznanjeni.

## Aplikacija za telefon: naravnost do glavnega računalnika (2.2.4)

- **Pregled je mogoče izklopiti:** ko je izklopljen, se aplikacija vedno odpre z vašim glavnim računalnikom in puščice levo zgoraj ni več. Vaši drugi računalniki in »Dodaj računalnik« so potem na zavihku Nastavitve. Najdete ga na vrhu nastavitev aplikacije, pod *Začetni zaslon*, kjer se izbere tudi glavni računalnik.
- **Prikazana je pot:** pod imenom računalnika zdaj vidite, kako je telefon povezan: domače omrežje, Tailscale ali Cloudflare.

## Aplikacija za telefon: ping in seznam sprememb (2.2.6)

- **Gumb ping:** na pregledu, pod karticami. Pritisnite, počakajte in pokažejo se milisekunde za vso pot od telefona do računalnika in nazaj, skupaj s potjo, ki jo je ubral. Dotik kartice pokaže zadnje meritve, kaj se meri in možnosti.
- **Seznam sprememb v aplikaciji:** v nastavitvah se dotaknite različice aplikacije: vse različice, najnovejša najprej, v vašem jeziku, z iskanjem in oznakama za različico na telefonu in na računalniku. Kopija ostane na telefonu, zato jo je mogoče brati tudi brez interneta.

## Aplikacija za telefon: zgodovina pinga (2.3.3)

- **Vsak ping se shrani:** računalnik vsako meritev zapiše v svojo podatkovno zbirko predpomnilnika, telefon pa zgodovino naloži od tam, za dan, teden ali vse. Nov telefon ali znova nameščena aplikacija stare meritve pokaže takoj. Na računalniku lahko to izklopite ali nastavite, kako dolgo se pingi hranijo.
- **Dve smeri:** od telefona do računalnika meri telefon, od računalnika do telefona računalnik. Oboje je pot tja in nazaj, ker bi čas v eno smer potreboval dve uri, ki se ujemata na milisekundo.

## Aplikacija za telefon: dnevnik kot mini terminal (2.4.8)

- **Nalaganje kot v hekerskem filmu:** odprite *Dnevnik* in pravi dnevnik računalnika šviga mimo vrstico za vrstico. Vsaka vrstica stanja je izmerjena: pot do računalnika, šifriranje, kako hitro je računalnik odgovoril in koliko vrstic je že tu, kot število in v odstotkih.
- **Ostane v živo:** nove vrstice se na dnu pojavljajo same. Podrsajte navzgor, da v miru berete, in en dotik vas vrne na najnovejšo vrstico. Ves dnevnik je mogoče kopirati. Po ponovnem zagonu programa računalnik pokaže tudi zadnje vrstice od prej.
- **Nič več »prazno« po pomoti:** stran je pisala »Dnevnik je prazen«, tudi ko se je še nalagal ali računalnik ni odgovoril. Zdaj pove, kaj se dogaja in zakaj. Na iPhonu ozadje spet zapolni vso širino.
- **Vse nastavljivo:** hitrost (ali sploh brez predstave), enkrat na obisk ali vsakič, zelena, jantarna, bela ali barva aplikacije, število vrstic, velikost pisave in prelom vrstic.

### Dnevnik na telefonu je v živo in tako dolg, kot želite (2.7.4)

- **V realnem času:** nova vrstica je na telefonu v trenutku, ko jo računalnik zapiše, tudi na poti prek vašega poštnega predala Cloudflare. Doslej so vsakih nekaj sekund prihajali celi svežnji vrstic.
- **Kolikor vrstic želite:** izberite 100, 200, 500, 1000, 2000, 5000 ali vse iz datoteke dnevnika, kar na vrhu strani dnevnika. Vse šviga mimo in tudi ogromna datoteka je hitro na zaslonu.
- **Celotna datoteka dnevnika:** telefon zdaj kaže, kar računalnik piše v datoteko dnevnika, ne samo vrstic v oknu programa. Lahko preklopite nazaj in izberete v živo, vsake 3, 5 ali 15 sekund ali samo ročno.
- **Kaj potrebuje:** računalnik in aplikacijo za telefon od te različice naprej. S starejšim računalnikom stran išče nove vrstice vsake 3 sekunde.

### Dnevnik se med nalaganjem ne prekine več (2.8.3)

- **Vse zares prispe:** z možnostjo »Vse« se je dnevnik lahko ustavil po nekaj tisoč vrsticah, ker je en sam izgubljen odgovor končal celotno nalaganje. Na mobilnih podatkih, prek VPN-ja ali vašega poštnega predala Cloudflare se to hitro zgodi. Zdaj aplikacija sama vpraša znova in nadaljuje pri natanko isti vrstici, nič ne manjka in nič ni podvojeno.
- **Prilagaja se povezavi:** kosi pri hitri povezavi rastejo, pri slabi se manjšajo. Če povezave dlje časa ni, vse doslej naloženo ostane, dnevnik pa nadaljuje sam, takoj ko se vrne, ali z »Nadaljuj nalaganje«. Za to mora biti nova samo aplikacija za telefon.

## Povejte računalniku, kaj naj naredi: glasovni ukazi v aplikaciji za telefon (3.1.1)

- **Povejte ali vtipkajte:** gumb z mikrofonom na pregledu odpre stran. Delujejo »Zaženi Portal 2«, »Ustavi vse« in »12 iger hkrati«, računalnik pa igro najde tudi, če je bilo ime razumljeno samo napol.
- **Najprej pokazano, potem izvedeno:** vidite, kaj je bilo slišano in kaj bi računalnik naredil, in to izvede samo vaš dotik. Če želite, se izvede po 3 sekundah ali vpraša samo, kadar ni gotovo. Odklepanje dosežkov vedno potrebuje lasten dotik.
- **Nobene nove storitve, nobenih stroškov:** posluša prepoznavanje govora v telefonu, stavek razume vaš računalnik, v 39 jezikih. Aplikacija za Android ne dobi dostopa do mikrofona; iPhone vpraša enkrat.
- **iPhone: tudi s Siri in Bližnjicami:** »Ukaz za GAMING-PC« vpraša po stavku, ponovi, kar je razumel, in to potem naredi.

## Aplikacija za Android: zgrajena povsem na novo v videzu Pixel (2.5.0)

- **Googlovi lastni gradniki:** aplikacija za Android zdaj uporablja najnovejše Googlovo oblikovanje, Material 3 Expressive: barve vašega ozadja, velike številke, gibljive valove napredka in prave slike iger. Videti je in se premika kot aplikacije telefona Pixel.
- **Vse je spet tu:** preselila se je vsaka stran, sporočilo in nastavitev, zraven pa še skupno število ur v živo z dvema decimalkama in ploščica za hitre nastavitve. Prenos se skrči z 58 MB na manj kot 4 MB.
- **Seznanite še enkrat:** namestite jo čez staro aplikacijo in znova skenirajte kodo QR svojega računalnika. Aplikacija vas na to opomni. Na računalniku se nič ne spremeni. Android 17 vpraša tudi, ali se sme aplikacija pogovarjati z napravami v vašem domačem omrežju.
- **Dve pravi aplikaciji:** obe aplikaciji za telefon sta zdaj napisani v jeziku svojega telefona, skupne kode Flutter ni več. Dodatna datoteka za iPhone z iOS, starejšim od 17, se zato konča z v2.4.9.

## Pregled leta je zdaj tudi na telefonu (2.7.7)

- **Osebni spis vašega računalnika za listanje:** naslovnica, evidenca delovnega časa, izmene, naloge, priznanja in delovno spričevalo, z istimi številkami kot v programu za računalnik. Žig udari tudi tukaj in to začutite.
- **S Steam Replay:** Steamove lastne številke so ob številkah vašega računalnika. Steam vpraša računalnik, zato vaša prijava ostane na računalniku.
- **Kje ga najdete:** vse leto na strani »Knjižnica«, okoli novega leta pa kar na prvi strani aplikacije za telefon. Ozrete se lahko tudi na prejšnja leta.
- **Vaše izbire na računalniku veljajo tudi tukaj:** skrita imena, trezno spričevalo in stran s Steam Replay se prevzamejo. Računalnik in aplikacija za telefon potrebujeta to različico ali novejšo.

## Informacijska tabla po izpadu interneta (2.5.1)

- **Informacijska tabla na telefonu:** ko naslednjič odprete aplikacijo za telefon, čeznjo enkrat leži tabla: kako dolgo računalnika ni bilo, kaj je teklo naprej in kaj je prispelo. Sporočilo vam pove, kdaj je računalnik spet tu in kako se je primerjava končala.

### Izpade interneta odkljukajte, jih pozneje preverite in vidite vse naslove IP (2.8.5)

- **Odkljukano pomeni stran:** obvestilo o izpadu ima gumb »Označi kot prebrano«. Potem izgine s pregleda, na računalniku in na vsakem telefonu. Prej je ostalo ves dan.
- **Zgodovina izpadov:** računalnik si zapiše, kdaj interneta ni bilo, koliko časa in ali je potem vse prispelo v Steam. Računalnik in telefon jo pokažeta pod »Internet in naslovi IP«, s številom, skupnim časom in najdaljšim izpadom. Kako dolgo se hrani, ali kratki izpadi štejejo in ali se sploh zapisuje, določite vi (*Nastavitve → Predpomnilnik*).
- **Katera naprava ima kateri IP:** ista stran našteje naslove računalnika in vaših telefonov: domače omrežje, mobilno omrežje, VPN in naslov, ki ga vidi internet, z državo. Dotik enega kopira. Naslov na internetu prihaja iz Cloudflara; to lahko izklopite.
- **Cloudflare ostane Cloudflare:** aplikacija za telefon je včasih pisala »domače omrežje«, čeprav je bila povezana prek Cloudflara. »Še ni znano« je imela za »doma«. Zdaj pokaže pot, po kateri je zadnji odgovor zares prišel, in nič, dokler ga ni bilo.

### Alarmna žica: koliko manjka, zakaj in kako to odpraviti (2.8.6)

- **Nič več »nekaj je narobe«:** alarmna žica imenuje vsako prizadeto igro, z urami v programu, urami v Steamu, razliko med njimi in časom, od kdaj Steam ne šteje več. Pod tem je verjetni vzrok, na primer izpad interneta s časi, na računalniku in na telefonu.
- **Popravilo z enim dotikom:** »Znova zaženi igro« igro konča, jo zažene znova in nadoknadi manjkajoči čas. S »Popravi samodejno« program to naredi sam, največ dvakrat za vsako igro; potem pove, kaj še pomaga. Oboje je mogoče izklopiti, stran pa pokaže, kaj je bilo popravljeno in ali Steam spet šteje.
- **Zgodnejši alarm:** posodobitev programa čakanja ne začne več od začetka. Pri igri, ki se je že končala, za alarm zadošča 30 manjkajočih minut namesto treh ur. Obe meji sta v nastavitvah.

## Aplikacija za Android se posodobi sama (2.5.2)

- **Posodobitve same od sebe (Android):** aplikacija na GitHubu poišče novo različico, jo prenese in namesti. Enkrat ji dovolite nameščanje aplikacij; od Androida 12 naprej potem ne vpraša več. Starejši telefoni vsakič pokažejo Androidovo vprašanje. Gumb, ki to naredi takoj, je na vrhu »Kaj je novega«.
- **Kakor želite:** namesti sama, prenesi in vprašaj, samo povej ali izklopljeno. Pod »Napredno«: kako pogosto išče, samo prek Wi-Fi, kdaj sme nameščati, samo med polnjenjem.
- **Preverjeno pred namestitvijo:** aplikacija kontrolno vsoto datoteke primerja z GitHubovo in njen podpis s svojim. Datoteka, ki se ne ujema, se izbriše.
- **iPhone:** Apple aplikaciji, nameščeni z računalnika, ne dovoli, da bi zamenjala samo sebe. Aplikacija pove, ko je nova različica, in vodi do datoteke.

## Aplikacija za Android: nazaj na starejšo različico in novo ime (2.7.5)

- **Nazaj na starejšo različico:** v seznamu sprememb aplikacije za Android odprite starejšo različico in se dotaknite »Vrni na …«. Opozorilo pove, kaj gre lahko narobe in kaj izgubite. »Nadaljuj« ostane zaklenjen 10 sekund. Aplikacija datoteko z GitHuba preveri, preden jo uporabi.
- **Od v2.7.5 naprej ostane vse:** te različice se zamenjajo v obe smeri, s seznanjenimi računalniki, nastavitvami in sporočili. Aplikacija prej zapiše vaše nastavitve in ob vrnitvi dopolni, kar je stara različica opustila.
- **Starejše od v2.7.5:** Android to dovoli šele po odstranitvi, ta pa izbriše seznanjene računalnike, nastavitve in sporočila na telefonu. Aplikacija preverjeno datoteko postavi v »Prenosi« in pokaže tri preostale korake. Na računalniku se nič ne spremeni.
- **Samodejne posodobitve pozneje:** privzeto vam aplikacija o novih različicah samo pove, da ne spleza sama spet navzgor. To izberete pod *Nastavitve aplikacije → Posodobitve aplikacije → Napredno*.
- **Novo ime:** aplikacija za telefon se v Androidu in na iPhonu zdaj imenuje *SIA: Remote Control*, pod ikono na kratko *SIA Remote*. SIA pomeni Steam Idle Automation. Seznanjeni računalniki ostanejo. Poti nazaj na iPhonu ni, ker je Apple ne dovoli.

## Android: gradnik za začetni zaslon (3.1.0)

- **Vaš računalnik na začetnem zaslonu:** gradnik pokaže napredek, preostali čas in tekoče igre s slikami, ki se polnijo z barvo, čim bližje so cilju. Prilagodi se svoji velikosti, od ozkega traku do celega seznama. Dotik odpre ustrezno stran ali igro, en gumb vpraša znova, drugi zažene ali ustavi. Dosežke lahko gradnik samo ustavi, ker aplikacija vpraša, preden katerega odklene.
- **Vsak gradnik z lastnimi nastavitvami:** kateri računalnik, čas igranja, dosežki, brezplačni paketi ali vse na en pogled, svetlo ali temno, prosojnost, velikost besedila, število in vrstni red iger in še veliko več. Dodate ga v nastavitvah aplikacije ali tako, da pridržite prosto mesto na začetnem zaslonu; od Androida 12 naprej ga spremenite, če gradnik pridržite.
- **Varčen z baterijo, tudi zdoma:** sprašuje vsakih 30 minut (nastavljivo ali samo ob dotiku), pri skoraj prazni bateriji miruje in deluje tudi prek vašega poštnega predala Cloudflare. Medtem ko je vklopljena aplikacija ali »Sporoči takoj«, samo prisluškuje. Če računalnik ni dosegljiv, ostanejo zadnje številke s svojim časom. V demu kaže samo izmišljeni računalnik.
- **Android: »Pokaži slike iger« je mogoče izklopiti:** potem ne aplikacija ne gradnik ne nalagata slik iz Steama. Pravilnik o zasebnosti je to stikalo obljubljal že prej, a doslej ga je imela samo aplikacija za iPhone.

## iPhone: gradnik dohiti Android (3.1.3)

- **Velika različica, preostali čas in gumbi:** gradnik je zdaj na voljo tudi velik, na iPadu pa zelo velik, s seznamom tekočih iger, katerih slike se polnijo z barvo. Kaže preostali čas. En gumb vpraša znova, drugi zažene ali ustavi, oba brez odpiranja aplikacije. Dosežke je tam mogoče samo ustaviti, ker aplikacija vpraša, preden katerega odklene.
- **Vsak gradnik z lastnimi nastavitvami:** pridržite ga in izberite »Edit Widget«. Kateri računalnik, katero področje ali vse na en pogled, svetlo ali temno, barva, velikost besedila, število in vrstni red iger, kako pogosto sprašuje in še veliko več.
- **Računalnik vpraša sam:** vsakih 30 minut, če ne izberete drugače, tudi prek vašega poštnega predala Cloudflare. V načinu nizke porabe miruje. Če računalnik ni dosegljiv, ostanejo zadnje številke s svojim časom.
- **Prazen gradnik pove, zakaj:** dotik vodi na novo stran v aplikaciji z razlogom, navodili in predogledom. Datoteka za iPhone zdaj navede predal, ki si ga delijo aplikacija in gradniki, da ga lahko AltStore in SideStore nastavita. S Sideloadly in brezplačnim Apple ID-jem bo gradnik verjetno še vedno ostal prazen.

## Nastavitve telefona v novem vrstnem redu, od začetka povsod enake (3.1.5)

- **Vse nastavitve računalnika na enem mestu:** čisto na dnu strani računalnika v aplikaciji za telefon je zdaj vnos »Vse nastavitve računalnika«. Vsebuje tudi stran z videzom računalnika, od tam pa deluje tudi veliko gumbov, na primer novo preverjanje ali poskusno sporočilo. Kar deluje samo na računalniku, na primer vnos ključev, prijava in brisanje, je tam navedeno po imenu, namesto da bi preprosto manjkalo.
- **Povsod enake nastavitve, vklopljeno od začetka:** tik nad tem izberete, ali in kaj se deli. Vaš računalnik in njegovi telefoni se zdaj uskladijo sami. Telefon to enkrat pove, en dotik pa razveljavi in vrne njegove lastne nastavitve. Kdor je prej rekel ne, ima mir.
- **Novo stikalo na računalniku:** »V usklajevanje vključi telefone« v nastavitvah upravljanja s telefonom, vklopljeno od začetka. Telefoni, ki nastavitev ne smejo spreminjati, so izpuščeni.
- **Še vedno se nikoli ne deli:** videz, barve in vse skrivno. To, s čimer bi se telefon lahko sam zaklenil ven, se še vedno spreminja samo na računalniku.

## Aplikaciji za Android in iPhone na isti ravni (3.1.4)

- **Android, ne da bi odprli aplikacijo:** napredek v živo je mogoče omejiti na čas igranja, dosežke ali brezplačne pakete, z enim gumbom ustavi vse in pokaže odštevanje do naslednje igre, ki se konča. Če pridržite ikono aplikacije, ponudi stanje, čas igranja, brezplačne pakete in ustavitev.
- **Android, v aplikaciji:** zaženite in ustavite igro kar s seznama, delite njeno stran v trgovini, filtrirajte njene dosežke in poglejte, kdaj ste jih odklenili. Nove nastavitve: kako pogosto se osvežijo številke, vprašanje pred ustavitvijo, vibriranje in skrit predogled v preklopniku aplikacij (Android 13 in novejši).
- **iPhone:** seznami se nalagajo naprej sami, ko pridete do konca. Če iOS blokira kamero ali obvestila, aplikacija to zdaj pove in vodi do prave nastavitve, namesto da bi pokazala črno sliko ali nič.
- **V koraku:** te nastavitve zdaj potujejo med Androidom in iPhonom, vključno s tem, katere ure šteje lestvica. Barve in videz ostanejo na vsaki napravi ločeni. Kar dovoli samo en sistem, ostane tam, na primer samodejno posodabljanje v Androidu.

## Gumb za shranjevanje namesto takojšnjega spreminjanja vsega (3.1.6)

- **Gumb Shrani:** nastavitve, ki na novo sestavijo seznam tekočih iger (minute na igro, cilj, vrstni red, izjeme in drugo), zdaj počakajo, dokler ne pritisnete »Shrani«. Shranjevanje ustavi vse tekoče igre in začne znova z novimi nastavitvami. Čas, ko so tekle, šteje.
- **Android in iPhone:** iste nastavitve imajo tam isti gumb. Več sprememb gre v računalnik skupaj.

## Primerjaj dosežke (3.2.6)

- **Tudi v Androidu in na iPhonu:** »Primerjaj dosežke« na strani statistike v aplikaciji in na strani vsake igre: lestvica, en prijatelj in vsak dosežek igre z datumom. Na računalniku določite, kateri telefoni to smejo videti (`remote_friend_achievements`): tako kot pri urah vsi, tisti s pravico »Upravljanje«, samo skrbniški telefoni ali nobeden. Na poti je šifrirano in telefon od tega ne shrani ničesar.

## Vsa aplikacija za telefon v realnem času (3.7.1)

- **Kar se zgodi na računalniku, je takoj na telefonu:** vsaka stran, ki kaže kaj z vašega računalnika, sledi sama, do enkrat na sekundo. To velja za pregled, sezname, statistiko, prenose in vse druge. Doslej je vsaka stran znova vprašala vsakih nekaj sekund.
- **Potuje samo tisto, kar se je spremenilo:** računalnik počaka, da je kaj drugače, in potem pošlje samo ta del. Dokler se nič ne dogaja, se skoraj nič ne pošilja.
- **Brezplačno tudi na poti:** prek vašega poštnega predala Cloudflare aplikacija zdaj drži odprto eno linijo, dokler jo gledate. Cloudflare dvajset sporočil po njej šteje kot eno zahtevo. Šteje tudi računalnik: po mnogih urah v enem dnevu pošilja redkeje, vsakih 5 in pozneje vsakih 30 sekund, da brezplačna omejitev zadošča.
- **Poštni predal nastavite še enkrat:** odprta linija potrebuje njegovo novo različico. Računalnik vam to pove, potrebnih je nekaj klikov in nobenega telefona ni treba znova seznaniti. Do takrat aplikacija na poti sprašuje vsakih nekaj sekund, kot doslej.
- **Android in iPhone:** zmoreta obe aplikaciji. V nastavitvah aplikacije »Posodobitve v realnem času« ponuja »Vedno«, »Samo po neposredni poti« in »Izklopljeno«. Na pravem iPhonu še ni bilo preizkušeno.

## Igralni večer s prijatelji v Steamu (3.6.7)

- **V Androidu in na iPhonu:** iste skupine, filtri in žreb, tudi v demu. Na računalniku določite, kateri telefoni jo smejo videti (`remote_night`): tako kot pri urah vsi, tisti s pravico »Upravljanje«, samo skrbniški telefoni ali nobeden. Imena potujejo šifrirana in telefon ne shrani ničesar.
- Imena vaših prijateljev in katere igre imajo gredo nato s tega računalnika na telefon, vedno po šifrirani povezavi. Oboje Steam tako ali tako kaže vsem, telefon pa od tega ne shrani ničesar.

## Čas igranja primerjajte s prijatelji tudi na telefonu (3.2.1)

- **Android in iPhone:** primerjava s prijatelji v Steamu se zdaj odpre s strani statistike v aplikaciji: vaše mesto, kdo je tik nad vami in pod vami, vsi po vrsti in vsaka igra ob prijatelju, ki jo je največ igral. Vse ure ali zadnja dva tedna, z iskanjem.
- **En prijatelj:** dotaknite se imena in drug ob drugem vidite vse igre, ki jih imata oba, vse ali samo tiste, pri katerih eden od vaju vodi. »Znova preberi« prek računalnika na novo vpraša Steam.
- **Imena ostanejo v vaših rokah:** gredo samo na seznanjene telefone in samo po šifrirani liniji, telefon pa od tega ne shrani ničesar. Kateri telefoni jih smejo videti, nastavite na računalniku: vsi, tisti s pravico »Upravljanje«, samo skrbniški telefoni ali nobeden (`remote_friends`).

## Oba časa na telefonu: za sedanje igre in z vsemi brezplačnimi paketi (3.7.2)

- **Polčas, pošteno povedan:** medtem ko tečejo brezplačni paketi, stran Čas igranja na telefonu pokaže dva časa, vsakega s svojim odstotkom, v Androidu in na iPhonu enako: dokler niso končane igre, ki jih imate zdaj, in dokler ni končano vse, kar bodo brezplačni paketi še prinesli. Pod tem piše, koliko paketov še pride in kdaj naj bi bilo vse končano. Kaže ga tudi stran v brskalniku.
- **Ena ocena za vse:** program za računalnik, telefoni in stran v brskalniku zdaj računajo z istimi številkami. Doslej telefoni niso vedeli, da brezplačni paketi nenehno dodajajo igre ali da dosežki času igranja jemljejo mesta.

## Prijava v Steam s telefonom spet deluje, z opozorilom, preden poteče (3.7.3)

- **Steam hoče to videti na lastne oči:** aplikacija Steam ne sprejme več prijavne povezave, ki jo odpre druga aplikacija, in vztraja pri skeniranju. Zato računalnik zdaj kodo QR pokaže veliko pred vsem drugim, aplikacija za telefon pa vodi do Steamovega skenerja, v Androidu in na iPhonu enako. Če je aplikacija Steam na drugi napravi, lahko kodo pokaže telefon sam.
- **Opozorilo, preden ugasnejo luči:** če se prijava ne more več podaljšati sama, na primer po novi namestitvi Windows, računalnik in telefon to povesta, ko še deluje, s preostalimi urami. Doslej se je dan pozneje preprosto ustavila. Oboje je mogoče izklopiti.

## Čas igranja se sestavlja iz blokov, na lastni strani (3.1.7)

- **Bloki namesto dolgega seznama nastavitev:** kaj teče, koliko časa in v katerem vrstnem redu, se zdaj nastavi kar na strani Čas igranja. Načrt je sestavljen iz blokov, ki tečejo drug za drugim, na primer: najprej plačljive igre do 36 do 384 ur, potem vsaka brezplačna igra do 10 ur. Imate lahko več načrtov in med njimi preklapljate.
- **Android in iPhone:** isti bloki se odprejo s strani Čas igranja v aplikaciji.

## Čuvaj kart (3.3.1)

- **Tudi v Androidu in na iPhonu:** stran z zbirateljskimi kartami pove, kdaj je računalnik nazadnje pogledal, kdaj pogleda znova in zakaj čaka. Tudi vse nastavitve so tam.

## Nadzorujte in shranite svoje modifikacije iz Delavnice (3.5.9)

- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtri, tudi v demu. Od tam lahko zaženete nov pregled ali kopiranje; datoteke vedno ostanejo na računalniku in mape se nikoli ne pošiljajo.
- Telefoni vidijo modifikacije s stanjem in velikostjo, nikoli pa mape tega računalnika. Kopije so vedno na računalniku. Skrite igre ostanejo skrite.

## Programi, ki se začnejo in končajo z vašimi igrami (3.5.8)

- **V Androidu in na iPhonu:** vidite, kateri programi so odprti in kaj se je nazadnje zgodilo, tudi v demu, in vsakega lahko vklopite ali izklopite. Telefon ne more ne dodati ne zagnati programa in nikoli ne vidi datoteke ali mape.
- Telefon vidi imena programov, ali so odprti in kaj se je zgodilo nazadnje, nikoli pa datoteke ali mape. Telefoni, ki smejo upravljati, lahko program vklopijo ali izklopijo. Dodati ali zagnati ga ne morejo.

## Vaše igre iz drugih trgovin v primerjavi s Steamom (3.5.6)

- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtri, tudi v demu. Mape se nikoli ne pošiljajo, skrite igre ostanejo zunaj, vi pa določite, kateri telefoni ga smejo videti.
- Telefon dobi imena, trgovine, podatek, ali je igra nameščena, vaše ure in ujemanje s Steamom. Mape ne dobi nikoli. Skrite igre ostanejo zunaj.

## Lastne opombe, ocene in stanja za vsako igro (3.5.5)

- **V Androidu in na iPhonu:** berite, pišite, ocenjujte in pripenjajte na kavču, tudi v demu. Če je bila opomba medtem spremenjena na računalniku, se nič ne prepiše; namesto tega vam to pove. Telefon ne hrani kopije, vi pa določite, kateri telefoni smejo videti opombe.
- Telefon dobi vse, kar ste napisali, vaše ocene, stanja in vaše ure, vedno šifrirano. Ničesar od tega ne shrani. Telefoni, ki smejo upravljati, lahko tudi pišejo. Skrite igre ostanejo zunaj.

## Poglejte shranjene igre v svojem Steam Cloudu in jih kopirajte v računalnik (3.5.3)

- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtrom, tudi v demu, in gumb, s katerim računalnik kopira eno igro ali vse. Kopije vedno pristanejo na računalniku, telefon pa ne vidi imen datotek.
- Telefoni vidijo igre s številom in velikostjo datotek, nikoli pa imen ali vsebine datotek. Kopije gredo vedno na računalnik. Skrite igre ostanejo zunaj.

## Koliko ljudi zdaj igra vaše igre (3.5.2)

- **V Androidu in na iPhonu:** isti seznam z iskanjem in filtrom, tudi v demu. Skrite igre ostanejo zunaj.
- Telefon dobi imena vaših iger, koliko ljudi jih igra, in vaše ure. Skrite igre ostanejo zunaj.

## Poglejte, spremenite in vrnite zagonske možnosti vseh svojih iger (3.5.0)

- **V Androidu in na iPhonu samo za branje:** zagonska možnost lahko zažene kateri koli program, zato je noben telefon ne more spremeniti. Gesla in ključi v njih so zakriti, preden jih računalnik pošlje.
- Samo za branje: zagonske možnosti lahko zaženejo poljuben program, zato se spreminjajo samo na računalniku. Gesla in ključi v njih so počrnjeni, skrite igre ostanejo zunaj.

## Poglejte, kateri DLC-ji manjkajo vašim igram in koliko stanejo (3.4.9)

- **Tudi v Androidu in na iPhonu:** stran »DLC-ji vaših iger« v knjižnici pokaže iste sezname. Telefon od tega ne shrani ničesar.
- Telefon dobi imena in cene manjkajočih DLC-jev ter koliko DLC-jev imate pri posamezni igri. Skrite igre ostanejo zunaj.

## Poglejte, katerih vaših iger ni več mogoče kupiti (3.4.7)

- **Tudi v Androidu in na iPhonu:** stran »Ni več naprodaj« v knjižnici pokaže isti seznam. Telefon od tega ne shrani ničesar.
- Telefon dobi imena teh iger, od kdaj jih ni več in vaše ure v njih, na željo tudi tiste s seznama želja. Skrite igre ostanejo zunaj.

## Prenosi v Steamu na en pogled (3.4.6)

- **Tudi v Androidu in na iPhonu:** stran »Prenosi v Steamu« v knjižnici pokaže isto. Telefon s pravico upravljanja lahko idlanje umakne ali nadaljuje. Telefon od tega ne shrani ničesar.
- Telefon dobi imena in velikosti tega, kar Steam prenaša in je prenesel, hitrost in ali se idlanje umika. Map ne. Telefon, ki sme upravljati, lahko idlanje umakne ali nadaljuje.

## Predelajte svoj kup sramote (3.4.4)

- **Tudi v Androidu in na iPhonu:** stran »Kup sramote« v knjižnici pokaže iste sezname. Telefon s pravico upravljanja lahko tudi nastavi stanje igre. Telefon od tega ne shrani ničesar.
- Telefon dobi imena vaših iger z njihovim stanjem, vaše ure, čas prehoda in kdaj ste nazadnje res igrali. Nastavi lahko tudi stanje igre.

## Vitrina trofej z vašimi najredkejšimi dosežki (3.4.3)

- **Tudi v Androidu in na iPhonu:** stran »Vitrina trofej« v knjižnici pokaže iste sezname in stikalo. Telefon od tega ne shrani ničesar.
- Telefon dobi imena vaših najredkejših dosežkov z njihovimi igrami, točke in vsote. Skrite igre ostanejo zunaj.

## Dnevnik tega, kar ste zares igrali (3.4.1)

- **Tudi v Androidu in na iPhonu:** stran »Dnevnik igranja« v knjižnici pokaže iste sezname. Telefon od tega ne hrani ničesar in ne more ničesar izbrisati.
- Telefon izve, kdaj ste igrali katero igro in kako dolgo, ter prave ure vaše knjižnice. S telefona ni mogoče ničesar spremeniti ali izbrisati.

## Katere igre lahko gredo, ko je pogon poln (3.4.0)

- **Tudi v Androidu in na iPhonu:** stran »Sprosti prostor« v knjižnici pokaže vsak pogon in isti seznam. Telefoni, ki smejo upravljati računalnik, lahko igro zaščitijo. S telefona ni mogoče ničesar odstraniti.
- Telefon dobi kratko ime vsakega pogona, njegov prosti prostor ter ime, velikost, vaše ure, zadnje igranje in starost varnostne kopije shranjenih iger za vsako igro. Brez map. S telefona ni mogoče odstraniti ničesar.

## Posnetki zaslona se sami kopirajo v vašo mapo (3.3.8)

- **Tudi v Androidu in na iPhonu:** stran »Posnetki zaslona« v knjižnici pokaže, koliko slik ima posamezna igra in koliko jih ima kopijo. Telefoni, ki smejo upravljati računalnik, lahko naročijo kopiranje novih. Majhni predogledi na telefonu so izklopljeni, dokler jih na računalniku ne dovolite, ker lahko posnetki zaslona kažejo klepete ali imena.
- Na te telefone gredo samo imena iger, števila, datumi in velikosti. Telefon, ki sme upravljati, lahko tudi naroči kopiranje novih slik.
- Izklopljeno, dokler ne vklopite, saj lahko posnetki zaslona kažejo klepete ali imena. Pošlje se samo Steamov mali predogled, širok približno 200 pikslov, po šifrirani povezavi in samo, ko v aplikaciji odprete igro. Telefon ga ne shrani.

## Preverjanje Steama opazi, ko Steam kaj spremeni (3.3.7)

- **Tudi v Androidu in na iPhonu:** stran »Preverjanje Steama« v knjižnici pokaže vsako vrstico, najprej tisto, kar si je treba ogledati. Telefoni, ki smejo upravljati računalnik, lahko preverjanje zaženejo. Na računalniku izberete, kateri telefoni ga vidijo.
- Stran pokaže samo, kateri odgovori so po pričakovanjih, nikoli, kaj v njih piše.

## Vaša raven Steam in najcenejša pot navzgor (3.3.5)

- **Tudi v Androidu in na iPhonu:** stran »Raven Steam« v knjižnici pokaže raven, cilj in seznam. Telefoni, ki smejo upravljati računalnik, lahko naročijo, naj znova vpraša Steam in poišče cenejše nabore. Na računalniku izberete, kateri telefoni jo vidijo.
- Na te telefone gredo vaša raven, vaše točke XP in značke najcenejše poti. Telefon, ki sme upravljati, lahko tudi naroči računalniku, naj znova vpraša Steam.

## Shranjene igre se varnostno kopirajo same (3.3.4)

- **Tudi v Androidu in na iPhonu:** stran »Shranjene igre« v knjižnici pokaže, katere igre imajo varnostne kopije, od kdaj in kako velike. Telefoni, ki smejo upravljati računalnik, lahko tam zaženejo varnostno kopiranje. Nobena datoteka nikoli ne gre na telefon, varnostne kopije pa se obnovijo samo na računalniku.
- Na te telefone gredo samo imena iger ter datum in velikost varnostnih kopij, nikoli datoteka. Telefon, ki sme upravljati, lahko tudi začne varnostno kopiranje.

## Želene cene za vaš seznam želja (3.3.3)

- **Tudi v Androidu in na iPhonu:** stran »Seznam želja in alarm za ponudbe« v knjižnici pokaže cene, najnižje cene in konec ponudbe, z iskanjem in filtri. Telefoni, ki smejo upravljati računalnik, lahko tam nastavijo želene cene. Na računalniku izberete, kateri telefoni vidijo seznam, telefon pa ne hrani ničesar.
- Seznam, njegove cene in vaše želje gredo potem iz tega računalnika na te telefone, samo po šifrirani povezavi. Za spremembo želje je potreben telefon, ki sme upravljati.

## Kupi manjkajoče karte (3.2.7)

- **Tudi v Androidu in na iPhonu:** »Kupi manjkajoče karte« v statistiki in na strani zbirateljskih kart. Računa računalnik, telefon odpre Steamovo stran v svojem brskalniku, kjer morate biti prijavljeni.
- V Steamu preverite cene in tam pritisnite gumb. Steam odda nakupna naročila in potrebuje dovolj denarja v vaši denarnici Steam. Kupljenih kart en teden ni mogoče prodati ali zamenjati. Še odprta nakupna naročila tukaj niso všteta.
- **Vsi, ne samo prvih deset:** računalnik zdaj po malem bere cene vseh ustreznih naborov, naj bo telefon odprt ali ne. Sprašuje dovolj počasi za Steam, zato dolg seznam traja nekaj ur, po ponovnem zagonu pa nadaljuje, kjer se je ustavil. (3.9.8)
- **Stara cena ostane vidna, z datumom:** prej je po šestih urah izginila in se vrnila kot »cena neznana«. Košarica se še vedno nikoli ne polni s starimi cenami; računalnik najprej znova vpraša Steam. (3.9.8)
- **Vidite, kako daleč je:** računalnik in telefon pokažeta na primer »120 od 507« in povesta, zakaj cena še manjka. (3.9.8)
- **Dokončajte, kar ste začeli:** seznam zdaj pokaže samo, kar še manjka do naslednje značke vsakega nabora, zato od 22 kart na nabor ostane peščica. Število do izbrane ravni značke je oddaljeno en dotik. (4.0.1)
- **Razvrstite po svoje:** najmanj manjkajočih kart, najcenejši, največ igrani ali po imenu, zdaj tudi na telefonu. (4.0.1)
- **Kaj prinese:** stran pove, koliko značk in približno koliko denarja je treba za naslednjo raven Steam ter koliko XP dajo vsi odprti nabori skupaj. Popolni nabori in karte, ki jih lahko še dobite brezplačno, se štejejo posebej. (4.0.1)

## Nevidno za prijatelje (3.2.9)

- **Tudi v Androidu in na iPhonu:** strani za čas igranja in dosežke pokažeta, ali ste skriti, »Zdaj me pokaži« ali »Spet me skrij« pa to spremeni za ta tek. Tudi vse nastavitve so na telefonu.
- Medtem ko se igre idlajo, vas Steam prijateljem kaže kot nepovezane. Nato se vrne vaše staro stanje. Na vašem profilu to ne spremeni ničesar: ure in nedavno igrane igre tam ostanejo vidne, kot dovoljujejo vaše nastavitve zasebnosti.

## Plačane cene (3.3.0)

- **Tudi v Androidu in na iPhonu:** stran »Plačane cene« v knjižnici pokaže vsote, nakupe in roke, z iskanjem in filtri. Vidijo jo samo skrbniški telefoni, če na računalniku ne izberete drugače, telefon pa ne hrani ničesar.
- Kaj ste kupili in koliko je takrat stalo, gre iz tega računalnika na te telefone, samo po šifrirani povezavi. Podatki o plačilu se ne berejo in ne pošiljajo.

## Prodajte ves inventar s svojo hitrostjo (3.2.5)

- **Android in iPhone:** medtem ko računalnik prodaja, začetna stran pokaže isto s premorom, ustavitvijo in hitrostjo. Telefon prodaje nikoli ne začne in nikoli ne potrdi.
- **Da Steam Guard dohaja:** če želite, po določenem številu predmetov naredite daljši premor, počakajte, dokler je preveč ponudb še nepotrjenih, in izberite vrstni red (kot v seznamu, najdražje ali najcenejše najprej, igra za igro). Potrjevanje ostane pri vas, v aplikaciji Steam.

## Skrijte posamezne igre v vseh seznamih (3.2.2)

- **Android in iPhone:** dotaknite se igre, potem »Skrij igro«. Stran *Seznami* pokaže, koliko jih je skritih, in vrne eno ali vse.
- **Teče naprej:** skrita igra se še vedno idla in še vedno šteje v skupnih vsotah. To je razlika do seznama izjem, ki igro ustavi, a jo še vedno kaže.

## Aplikacija za Android: preizkusite jo brez računalnika (2.9.0)

- **Demo:** *Preizkusi demo* na prazni začetni strani (ali na dnu nastavitev aplikacije) odpre izmišljen računalnik z izmišljenimi igrami. Vsako stran je mogoče odpreti in uporabiti, nič se ne pošlje. Aplikacija za iPhone ima to že nekaj časa.
- **Kaj aplikacija počne, na enem mestu:** na dnu nastavitev aplikacije zdaj najdete, čemu je namenjena, kaj o tem pravijo Steamova pravila, pravilnik o zasebnosti in izvorno kodo.
- **Pripravljeno za Google Play:** vsaka izdaja zdaj vsebuje tudi datoteko za trgovino (`Google-Play.aab`). Aplikacija v njej nima lastnega posodabljanja, ker to tam počne Google Play. Aplikacija z GitHuba se posodablja sama kot doslej.
- **V demu vidite samo demo:** medtem ko je odprt, so obvestila, stalno sporočilo, ploščica in gradniki namenjeni samo izmišljenemu računalniku. Vaš pravi računalnik idla naprej, a telefon o njem ne poroča. Ko demo zapustite, se vrne sam, čas v demu pa ne šteje kot izpad. Če demo pustite odprt in telefon odložite, vaš računalnik spet poroča po približno eni uri. (2.9.9)
- **Android: »Napredek v živo« takoj ugasne:** napredek v vrstici stanja je po izklopu ostal do štiri minute, ker je telefon še čakal na odgovor računalnika. Zdaj takoj izgine in ostane izginul, tudi po izklopu in vklopu obvestil. Majhno tiho sporočilo sodi k »Sporoči takoj«; Android ga zahteva, dokler je linija odprta. (2.9.9)

## Upravljanje telefonov: vsak telefon s svojim ključem in pravicami (2.5.7)

- **Vsak telefon zase:** *Nastavitve → Upravljanje s telefonom* našteje vse seznanjene telefone z imenom, napravo, kdaj so bili nazadnje videni in po kateri poti. Vsakega je mogoče preimenovati in posebej odjaviti, drugi ostanejo seznanjeni.
- **Pravice:** Samo ogled, Upravljanje ali Skrbnik za vsak telefon. Druge sme upravljati samo skrbniški telefon. Računalnik pravice preveri pri vsaki posamezni zahtevi; aplikacija samo skrije, kar ni dovoljeno.
- **Odjavljen pomeni zunaj, tudi na poti:** vsak telefon ima zdaj svoj ključ do računalnika in do poštnega predala Cloudflare. Doslej nova koda poštnega predala starim telefonom ni zaprla. Računalnik vas prosi, da starejši poštni predal nastavite še enkrat; telefoni od tega ne opazijo ničesar.
- **Brez ponovne seznanitve:** že seznanjeni telefoni delujejo kot prej in si z novo aplikacijo ključ vzamejo sami. Telefon, ki je bil odjavljen, to prijazno pove in ponudi novo seznanitev.
- **Tudi brez okna:** `steam-idle phones` isto počne v ukazni vrstici, skrbniški telefon pa v aplikaciji za telefon.

## Nastavitve programa na telefonu (2.9.8)

- **Skoraj vsako stikalo, številka in izbira programa za računalnik je zdaj na telefonu:** pod *Nastavitve → Nastavitve programa*, z istimi stranmi kot v oknu. Kar spremenite, na računalniku velja takoj, doma in na poti.
- **Iskanje namesto drsenja:** eno iskanje gre skozi vse strani. Vsaka nastavitev pokaže, kaj počne in kaj je priporočeno, en dotik pa priporočilo vrne.
- **Kdo sme, določite vi:** telefoni s pravico »Samo ogled« samo gledajo. *Telefoni z »Upravljanje« smejo spreminjati nastavitve programa* je mogoče izklopiti. Strani o dostopu, prijavah in drugih storitvah vedno potrebujejo skrbniški telefon.
- **Še vedno samo na računalniku:** tabele, prijave, gumbi, videz in nekaj stvari, ki bi vas lahko zaklenile ven. Gesla in ključi nikoli ne potujejo, telefon vidi samo, ali je kakšen shranjen. Več sledi korak za korakom.

## Ime te naprave (2.7.3)

- **Nič več brezimnega »iPhone«:** računalnik zdaj sam pokaže točen model, na primer »iPhone 17 Pro«. Že seznanjeni telefoni ga sporočijo, ko naslednjič dosežejo računalnik, nikomur se ni treba seznaniti znova.
- **Ime iz nastavitev iPhona:** Apple ga pred aplikacijami skriva. Aplikacija Bližnjice ga sme prebrati in predati: *Nastavitve → Ime te naprave* v aplikaciji za telefon pokaže štiri korake. Z avtomatizacijo ostane samo od sebe posodobljeno.
- **Ali lastno ime:** na istem mestu ga lahko vtipkate ali vedno pokažete model. Ime, dano na računalniku, ima prednost.

### Telefoni Android pokažejo svoj model (2.8.7)

- **»Galaxy S24 Ultra« namesto »SM-S928B«:** na seznamu telefonov se telefon Android zdaj sam pokaže z imenom modela, pod katerim se prodaja. Aplikacija ima s seboj več kot 12.000 telefonov in tablic z Googlovega javnega seznama naprav, na spletu se nič ne išče.
- **Odločate vi:** *Nastavitve aplikacije → Ime te naprave* ponudi model (priporočeno), ime iz nastavitev Androida ali lastno ime. Ime, dano na računalniku, ima prednost.
- **Proizvajalec spredaj, če želite:** novo stikalo »Pixel 8« spremeni v »Google Pixel 8« in »iPhone 17 Pro« v »Apple iPhone 17 Pro«. Na voljo je v Androidu in na iPhonu, na začetku pa izklopljeno.
- **Brez ponovne seznanitve:** že seznanjeni telefoni to sporočijo, ko naslednjič dosežejo računalnik. Odslej sporočijo tudi novo ime ali novo različico Androida.
- **iPhone: stikalo za proizvajalca na očeh:** »Pred modelom pokaži proizvajalca« je zdaj kar v *Nastavitve aplikacije*, ne samo za »Ime te naprave«. Če ima vaš telefon lastno ime, stikalo pove, da trenutno ne spremeni ničesar. To pove tudi Android. (2.9.3)

## Sporočila med računalnikom in telefoni, šifrirana od konca do konca (2.5.8)

- **Pišite si:** nova stran *Sporočila* pošilja sporočila z računalnika na telefon in nazaj. Z več telefoni so na voljo posamezni klepeti in skupine, tudi s telefona na telefon. Doma prek Wi-Fi, na poti prek vašega lastnega poštnega predala Cloudflare.
- **Šifrirano od konca do konca:** naprava, ki pošilja, zapečati vsako sporočilo in odprejo ga lahko samo prejemne. Brati ga ne moreta ne Cloudflare ne, med dvema telefonoma, računalnik na sredini. Stari ključi se redno zavržejo, telefon, ki je bil odjavljen, pa novih sporočil ne dobi več.
- **Strogo zaupno:** zakrijte sporočila, dokler se jih kdo ne dotakne, pustite, da se po branju uničijo, primerjajte 60-mestno varnostno številko ali z enim gumbom uničite vse.
- **Določate vi:** kaj izda obvestilo, ali drugi vidijo, da ste nekaj prebrali, kako dolgo sporočila ostanejo in kako pogosto se menjajo ključi. V aplikaciji »Kaj je zaščiteno« pove, kaj je varno in kaj ne.

**Kaj je zaščiteno**

- Vsako sporočilo se zapečati v napravi, ki ga pošlje, in se odpre šele v tistih, ki ga prejmejo (HPKE z X25519 in AES-256, podpisano z Ed25519). Prebrati ga ne more ne Cloudflare ne, med dvema telefonoma, računalnik na sredi.
- Računalnik vidi, kdo komu piše, kdaj in približno koliko. Cloudflare vidi samo, da gre nekaj mimo.
- Ključi za pisma se redno menjajo in zavržejo. Kar kdo posname danes, čez nekaj tednov ni več mogoče odpreti, niti z ukradeno napravo.
- Ni zaščiteno: odklenjena ali okužena naprava, posnetki zaslona, nekdo, ki vam gleda čez ramo. Dokler ne primerjate varnostne številke, se prvemu ključu zaupa na besedo. Prihodnji kvantni računalniki bi posneta pisma lahko odprli.
- Pri enakih nastavitvah v vseh napravah si sodelujoče naprave svoje nastavitve sporočajo, zapečatene kot vsako sporočilo. Brez »da« na sami napravi ne sodeluje nobena. Sodelujoča naprava lahko nastavitve spremeni tudi drugim, na primer kdaj se brišejo stara sporočila.
- Teh Sporočil ni preveril noben zunanji strokovnjak. Za prave kode za izstrelitev še naprej uporabljajte rdeči telefon.

**Sporočila: enake nastavitve v vseh napravah (2.9.5)**

- **Eno stikalo in vse naprave so usklajene:** v nastavitvah sporočil vklopite »Enake nastavitve v vseh napravah«. Na eni napravi nekaj spremenite, na primer kako dolgo sporočila ostanejo, in spremeni se na računalniku ter na vsakem telefonu, ki sodeluje, v posameznih in skupinskih klepetih.
- **Vprašano enkrat, potem nikoli več:** vsaka druga naprava vprašanje pokaže enkrat in tam se nič ne spremeni, preden rečete da. Potem teče samo, tudi na poti. Naprava, ki je bila izklopljena, dohiti, ko je naslednjič povezana.
- **Tudi skupine:** skupino lahko preimenujete in spremenite, kdo je v njej, z vsake naprave, ki sodeluje, ne samo s tiste, ki jo je ustvarila.
- **Kaj se deli, določite vi:** pod »Kaj ta naprava deli z drugimi« lahko vsaka naprava posamezne nastavitve obdrži zase ali kadar koli spet izstopi. Nastavitve potujejo zapečatene kot vsako sporočilo. Vse naprave potrebujejo to različico.

**Enake nastavitve na vseh napravah, ne samo v sporočilih (2.9.7)**

- **Ena sprememba in velja povsod:** »Enake nastavitve v vseh napravah« imajo zdaj svojo stran v nastavitvah računalnika in telefonov. Poleg sporočil zajemajo, o čem ste obveščeni, dnevnik, ping, seznam sprememb, posodobitve, pot do računalnika in drugo. Računalnik se pridruži z nastavitvami, ki so mu s telefoni skupne.
- **Kaj ostane pri vsaki napravi:** videz, barve, velikosti besedila, prijave, ključi in mape se nikoli ne delijo. Pod »Deljeno iz drugih nastavitev« lahko vsaka naprava izpusti tudi cele teme.
- **Že vklopljeno?** Potem vsaka naprava še enkrat vpraša, ali se smejo pridružiti tudi druge nastavitve. Dokler ne rečete da, se delijo samo sporočila. Vse naprave potrebujejo to različico.

## Aplikacija za iPhone z Liquid Glass (1.4.2)

- Od 1.4.2 je aplikacija za iPhone domorodna (SwiftUI). V **iOS 26** je narisana v Applovem slogu *Liquid Glass*, v iOS 17–18 v mlečnem steklu. `…-iOS-unsigned.ipa` namestite s Sideloadly kot doslej – seznanjeni računalniki ostanejo.
- **Nastavitve → Videz** izbere videz (samodejno, Liquid Glass, mlečno steklo, polne kartice), prozorno ali običajno steklo, poudarno barvo, ozadje (polarni sij, preliv, naslovnica igre, enobarvno), temno/svetlo in vibriranje. **Napredno** razpre polmer vogalov, razmike, prelivanje oblik, vrstico zavihkov in vrstico stanja (iOS 26), naslovnice, obroč ali vrstico, interval osveževanja, velikost dnevnika, *vprašaj pred ustavitvijo*. Priporočene vrednosti so označene.
- Ikona aplikacije sledi začetnemu zaslonu: svetla, temna, obarvana, v iOS 26 pa iz prozornega ali obarvanega stekla. Telefoni iPhone, starejši od iOS 17, lahko uporabljajo klasično različico Flutter (`…-iOS-Flutter-classic.ipa` v ZIP-u z vsemi datotekami različice v2.4.9, zadnja).

## Aplikacija za iPhone z vsako podrobnostjo in novim videzom (2.0.5)

- **Vsaka kartica se odpre:** čas igranja, dosežki, brezplačni paketi, knjižnica, skupno število ur, alarmna žica in dogodki Steam imajo zdaj vsak svojo stran. Enako vsaka igra, s ceno, časom prehoda, ProtonDB in dosežki. Skrivni ostanejo zakriti, dokler se jih ne dotaknete. Aplikacija za Android ima iste strani.
- **Nov videz za iOS 27:** slike se od spodaj polnijo z barvo, dokler cilj ni dosežen, velike številke na en pogled povedo, kaj se dogaja, kartice in gumbi pa so iz Liquid Glass. Starejši iPhoni od iOS 17 naprej dobijo motno steklo.
- **Tudi zunaj aplikacije:** dejavnost v živo na zaklenjenem zaslonu in v Dynamic Island, gradniki, stikala v nadzornem središču, Siri in Bližnjice ter vibriranje. Vse je mogoče izklopiti ali prilagoditi v nastavitvah.
- **Poštena opomba:** če je aplikacija nameščena s Sideloadly, bodo gradniki verjetno pokazali samo namig namesto številk, ker nepodpisani datoteki manjka Applovo dovoljenje za skupno mapo. Dodatki so doslej tekli samo v Applovem simulatorju, ne na pravem iPhonu.

## Aplikacija za iPhone: ime, demo in AltStore (2.0.6)

- **Novo ime na iPhonu:** aplikacija se zdaj imenuje *Idle Remote*. Ni uradni izdelek podjetja Valve. Program za računalnik in aplikacija za Android ohranita svoji imeni, seznanjeni računalniki ostanejo.
- **Preizkusite jo brez računalnika:** *Preizkusi demo* na začetnem zaslonu ali pod *O aplikaciji* odpre vsako stran z izmišljenim računalnikom in izmišljenimi igrami. Pasica to pove, nič ne gre v Steam, ena sekunda pa šteje kot ena minuta.
- **TestFlight in AltStore PAL sta pripravljena, a še nista odprta.** Potrebujeta plačljiv račun Apple in Applovo preverjanje vsake različice. Do takrat nameščajte s Sideloadly kot prej. AltStore PAL je na voljo samo v EU, na Japonskem in v Braziliji.

## Obvestila – neposredno iz aplikacije za telefon (2.3.7)

- **Android: takoj, brez druge aplikacije:** aplikacija za telefon drži svojo linijo do računalnika, doma neposredno in na poti prek vašega lastnega poštnega predala. Android zanjo pokaže majhno tiho sporočilo, ki ga lahko skrijete. Kaj se sporoči, izberete vi.
- **iPhone: pripravljeno, ne končano:** prava potisna obvestila potrebujejo plačljiv račun razvijalca Apple in ključ v vašem poštnem predalu Cloudflare. Do takrat iOS odloča, kdaj sme aplikacija pogledati, zato lahko sporočilo zamuja.
- **Gumb za preizkus:** na računalniku in v aplikaciji za telefon. Aplikacija ntfy ostaja kot druga pot, a ni več potrebna.
- **Če uporabljate poštni predal:** na računalniku ga nastavite še enkrat, potem sporočila takoj prispejo tudi na poti. Telefoni ostanejo seznanjeni.

**Aplikacija na telefonu sporoči nove različice (4.0.2)**

- **Telefon se oglasi, ko izide nova različica:** sporočilo navede različico in v eni vrstici pove, kaj je novega, v jeziku aplikacije. Dotik odpre seznam sprememb.
- **Brez nove poplave:** prva različica se sporoči takoj, vse, kar sledi v šestih urah, pride skupaj v enem sporočilu. Mogoče je tudi enkrat na dan ali vsaka posebej, ali pa sploh ne.
- **Android in iPhone:** to znata obe aplikaciji. Brez Applovih potisnih obvestil iOS odloča, kdaj sme iPhone pogledati, zato lahko sporočilo tam zamudi več ur. Aplikacija to pove ob stikalu.
- **Različico najde vaš računalnik:** program na računalniku jo posreduje, takoj ko so datoteke pripravljene, tudi če se je pravkar sam posodobil. Za to mora biti vklopljeno njegovo lastno iskanje posodobitev.

**Obvestila: eno sporočilo namesto 29 in urejenejše nastavitve (2.9.6)**

- **Eno sporočilo namesto 29:** novi brezplačni paketi in končane igre se zberejo in prispejo skupaj, na primer »29 novih brezplačnih paketov je tu 💸«, s prvimi imeni spodaj. Zdaj se štejejo tudi paketi, ki jih program doda sam, takoj ko se pojavijo.
- **Najprej kaj, potem kdaj:** stran z obvestili v aplikaciji za telefon zdaj v tem vrstnem redu vpraša, o čem želite slišati in kdaj: takoj ko se umiri, v stalnem razmiku, enkrat na dan ali takoj. Možnost »Kdaj« velja za vse telefone tega računalnika in jo je mogoče spremeniti na telefonu in na računalniku.
- **Za ljubitelje neželene pošte:** vsak paket kot svoje sporočilo je še vedno na voljo, kot »Takoj, vsako posebej (veliko sporočil)«. Samo privzeto ni več.
- **ntfy se je umaknil v ozadje:** dodatna aplikacija je zložena in bolje razložena. V Androidu je ne potrebuje nihče, aplikacija za telefon poroča sama. Pomaga samo na iPhonu, če morajo sporočila prispeti takoj.

## Potisna obvestila na telefon (1.8.8)

Doseže telefon, tudi če je aplikacija na telefonu zaprta ali če niste doma. Sporočila kaže brezplačna aplikacija ntfy. Gredo prek njenega strežnika, ki jih lahko bere in vidi internetni naslov tega računalnika.

1. Na telefon namestite brezplačno aplikacijo ntfy (App Store ali Google Play).
2. Tam se dotaknite + in vnesite spodnje ime kanala.
3. Pošlji preizkus.

- **Kako deluje:** Apple aplikacijam, nameščenim s Sideloadly, ne dovoli potisnih obvestil, zato sporočila sprejema brezplačna aplikacija *ntfy* (iPhone in Android). Vklopite jih, v ntfy enkrat vnesite zasebni kanal, pošljite poskus.
- **Alarm, ko računalnik utihne:** če računalnik zamrzne ali ostane brez elektrike ali interneta, telefon po 30 minutah zazvoni (nastavljivo). Alarm čaka pripravljen na strežniku, računalnik pa ga odlaga, dokler živi.
- **Tudi s telefona:** aplikaciji za telefon imata nov razdelek, ki potisna sporočila vklopi, pokaže in kopira kanal ter pošlje poskus.
- **Določate vi:** privzeto izklopljeno, ker gredo sporočila skozi strežnik ntfy. Nastaviti je mogoče, kaj se sporoči, tihe ure, zbiranje, pomembnost, dnevno omejitev, lasten strežnik in drugo, tudi v strežniškem načinu brez okna.
- ntfy.sh dovoli omejeno število sporočil na internetni naslov in dan. Za VPN-jem si jih delite z neznanci. Z brezplačnim računom ntfy in njegovim žetonom imate svojo količino.

## Jutranje poročilo (1.9.6)

Kratko sporočilo vsako jutro: koliko ur je prišlo od zadnjega poročila, nove brezplačne igre, dosežki in napake. Kar gre na telefon prek tujega strežnika za potisna obvestila, vsebuje samo številke, razen če tam dovolite imena iger.

- **Vsako jutro na vašem telefonu:** koliko ur se je nabralo od zadnjega poročila in za katere igre, nove brezplačne igre, dosežki, napake in kaj teče prav zdaj. Poročilo prispe v aplikacijo za telefon in tudi prek ntfy, če so potisna sporočila vklopljena.
- **Nič se ne šteje dvakrat:** program si zapomni sliko vaše knjižnice in jo naslednje jutro primerja. Ustavitve, premori in posodobitve vmes ne spremenijo ničesar.
- **Malo zapusti vaš dom:** kar gre skozi strežnik ntfy, vsebuje samo številke. Imena iger gredo tja samo, če to vklopite sami.
- **Določate vi:** ura in dnevi, kaj je v njem, koliko imen, kako pozno še sme priti, če je bil računalnik izklopljen, brez sporočila, če se ni zgodilo nič. Gumb poročilo pokaže kadar koli.

## Prijava v Steam s telefonom (2.0.3)

Ko Brezplačni paketi potrebujejo novo prijavo, jo začne en dotik v aplikaciji na telefonu. Računalnik pokaže kodo QR, vi jo skenirate z uradno aplikacijo Steam in tam potrdite. Skozi ta program ne gre nobeno geslo. Potrebuje šifrirano upravljanje s telefonom.

- **Začnite na telefonu, skenirajte pri računalniku:** ko prijava v Steam poteče, aplikacija na telefonu pokaže, kateri računalnik sprašuje. En dotik in ta računalnik pokaže kodo QR, vi jo skenirate in potrdite v uradni aplikaciji Steam, brezplačni paketi pa nadaljujejo tam, kjer so se ustavili.
- **Vaše geslo ostane pri Steamu:** nikoli ne gre skozi ta program. Povezava potuje samo po šifrirani povezavi na vaš telefon, nikoli prek ntfy in nikoli v dnevnik. Odobrite samo, če ste se pravkar dotaknili sami.
- **Podaljša se sama:** računalnik odobreno prijavo hrani šifrirano z AES-256 in jo podaljša brez brskalnika. To lahko izklopite, nastavite pa tudi sporočilo na telefon, čakalni čas in ime, ki ga pokaže Steam.
- **Poštena opomba:** zahteva za povezavo pri Steamu je bila preizkušena zares. Vse po odobritvi je bilo doslej preizkušeno samo s posnemanim Steamom.

## Steam Deck (1.9.2)

Vtičnik za [Decky Loader](https://decky.xyz/) pokaže stanje idlanja v igralnem načinu. Deck samo gleda in daje ukaze; idlanje samo še vedno poteka na računalniku.

1. **Namestite Decky:** če ga še nimate, v namiznem načinu namestite Decky Loader.
2. **Prenesite vtičnik:** še vedno v namiznem načinu iz izdaje prenesite `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Ne razpakirajte ga.
3. **Namestitev:** spet v igralnem načinu pritisnite gumb **…** → Decky (ikona vtiča) → zobnik. Pod *General* vklopite *Developer mode*, nato izberite *Developer → Install Plugin from ZIP File → Browse*.
4. **Seznanitev:** na računalniku vklopite upravljanje s telefonom. V vtičniku izberite *Preišči domače omrežje* ali vtipkajte naslov, primerjajte prstni odtis s tistim na računalniku in vtipkajte kodo z 8 znaki.

- **Pokaže:** čas igranja, dosežke in brezplačne pakete z napredkom in preostalim časom, igre, ki zdaj tečejo, in zakaj je kaj začasno ustavljeno. Pika na ikoni to pove na prvi pogled: zelena = teče, rumena = čaka, siva = izklopljeno, rdeča = računalnik ni dosegljiv.
- **Sporočila:** cilj dosežen, vse končano, paketi dodani, ustavljeno; več pod *Nastavitve*, nadaljnje možnosti pod *Napredno*.
- **Varnost:** enako šifriranje, preverjanje potrdila in enkratne kode kot v aplikaciji za telefon. Seznanitev je na Decku shranjena v datoteki, ki jo lahko bere samo uporabnik Decka; sama datoteka ni šifrirana. *Nova koda* ali novo geslo na računalniku izgubljenemu Decku zapre vrata.
- **Posodobitve:** vtičnikov iz datoteke ZIP Decky ne posodablja sam. Nov ZIP namestite na enak način; seznanitev ostane.
- **Poštena opomba:** doslej preizkušeno brez pravega Steam Decka. Presenečenja so najverjetnejša pri fokusu kontrolerja, zaslonski tipkovnici in pripravljenosti.

## Zdoma

### Upravljanje s telefonom zdoma (brez VPN-ja) (2.1.6)

Dosezite ta računalnik od koderkoli. Telefon in računalnik se srečata pri poštnem predalu v vašem lastnem brezplačnem računu Cloudflare. Cloudflare prenaša samo zapečatena pisma: šifrirana so, ključ pa imajo samo ta računalnik in vaši seznanjeni telefoni.

1. Ustvarite brezplačen račun pri Cloudflaru (ali uporabite obstoječega).
2. Odpri stran z žetoni. Vse je že izpolnjeno: »Continue to summary«, nato »Create Token«, in ga kopirajte.
3. Prilepite ga sem in nastavite. Program žeton uporabi enkrat in ga ne obdrži.
4. Nato telefon seznanite s kodo QR. Enkrat je dovolj, za doma in zdoma.

- **Dosezite svoj računalnik od kjer koli:** telefon in računalnik se srečata pri majhnem poštnem predalu v vašem brezplačnem računu Cloudflare. Nastavite ga enkrat z nekaj kliki v Nastavitvah, skupina Upravljanje s telefonom. Aplikaciji za telefon se poti naučita sami, ko ju naslednjič odprete doma, brez nove kode QR. Doma se z računalnikom še naprej pogovarjata neposredno.
- **Nihče ne bere zraven:** vsako sporočilo je zapečateno z AES-256, preden zapusti računalnik ali telefon. Cloudflare prenaša samo zaprte ovojnice. V vašem usmerjevalniku se ne odpre nobena vrata, vi pa odločite, ali sme telefon na poti upravljati, se prijaviti v Steam in videti dnevnik ali samo gledati.
- **Preizkušeno na pravem iPhonu:** pot prek Cloudflara deluje na mobilnih podatkih, tudi če sta računalnik in telefon vsak v svojem VPN-ju (Proton VPN). VPN sme ostati vklopljen na obeh napravah.
- **Ena kartica namesto dveh:** Wi-Fi doma in Cloudflare na poti sta zdaj skupaj, s preprostejšimi razlagami. Ko je poštni predal nastavljen, koraki za njegovo nastavitev izginejo.
- **Naslov ostane:** naslov v kodi QR si program zapomni. Drug se uporabi šele, ko ga potrdite. Že seznanjenih telefonov to ne zadeva.
- **Katero pot uporablja?** Kartica pokaže, ali je vaš telefon trenutno povezan prek Wi-Fi, Tailscale ali Cloudflara oziroma kdaj je bil nazadnje tam. V vseh treh oknih na računalniku.
- To običajno pustite, kot je. Drug naslov je potreben samo za Tailscale ali drugo omrežje, program pa pred spremembo vpraša. Cloudflare ni na tem seznamu, ker telefon to pot najde sam. (2.2.3)

### Seznanitev telefona od koderkoli (2.7.2)

- **Domače omrežje ni potrebno:** *Nastavitve → Upravljanje s telefonom → Doma in zdoma* pokaže kodo QR. Skenirajte jo z aplikacijo na telefonu, prek mobilnih podatkov, v drugem omrežju Wi-Fi ali z vklopljenim VPN-jem. Doslej je moral biti telefon enkrat v istem omrežju Wi-Fi.
- **Povabilo, ne glavni ključ:** koda QR spusti noter en telefon, za 10 minut, in ne zmore ničesar drugega. Obe števili je mogoče nastaviti. Skupne kode za seznanitev v njej ni. Telefon takoj dobi svoj ključ, zato mu lahko date pravice in ga odjavite kot vsakega drugega.
- **VPN dobi svoje ime:** če računalnik ne odgovarja in je vklopljen VPN, aplikacija za telefon to zdaj pove in svetuje, kaj pomaga, namesto samo »ni dosegljiv«.
- **Kaj potrebuje:** poštni predal v vašem lastnem računu Cloudflare. Računalnik vam pove, če je vaš prestar in ga je treba nastaviti še enkrat.

### Telefon lahko doda drug telefon (2.8.8)

- **Nikomur ni treba biti za računalnikom:** telefon, ki je skrbnik, pod *Upravljaj telefone → Seznani še en telefon* pokaže kodo QR. Drugi telefon jo skenira ali pa jo pošljete kot povezavo. Deluje od kjer koli, prek vašega lastnega poštnega predala Cloudflare.
- **Kaj sme novi, določite vi:** samo ogled ali upravljanje, kako dolgo koda QR velja in koliko telefonov spusti noter. Skrbnika nikoli ne naredi; to storite pozneje na seznamu. Če telefon, ki vabi, izgubi skrbniške pravice, njegova koda QR takoj neha veljati.
- **Kaj potrebuje:** to različico na računalniku in na skrbniškem telefonu ter poštni predal. Novi telefon potrebuje različico 2.7.2 ali novejšo.

### Seznam telefonov: kako stara je varnostna posodobitev Androida? (2.9.4)

- **Prava starost telefona Android:** telefoni Pixel vedno povedo samo »Android 17«, tudi po velikih posodobitvah. Seznam seznanjenih telefonov na računalniku zdaj pokaže tudi datum varnostne posodobitve. Aplikacija za telefon ga pošlje samo vašemu računalniku in znova po vsaki posodobitvi.
- **Zamudni telefoni izstopajo:** če je posodobitev starejša od 90 dni, se ob njej pojavi ⚠. Število dni lahko nastavite (»Označi varnostne posodobitve, starejše od toliko dni«) ali datum izklopite (»Za telefone Android pokaži datum varnostne posodobitve«), oboje pod *Upravljanje s telefonom → Napredno*. Tudi aplikacija na telefonu potrebuje to različico.

### Druga pot: Tailscale (VPN)

Na računalnik in telefon namestite [Tailscale](https://tailscale.com/) in uporabite naslov z oznako *Tailscale* (100.x.x.x). V usmerjevalniku ne odpirajte vrat.

**Proton VPN in podobni tu ne pomagajo:** vaš telefon vodijo v internet, ne do vaših naprav, Android pa hkrati poganja samo en VPN. Tailscale (za zasebno rabo brezplačen) vaše naprave poveže neposredno in šifrirano.

Razvijalci: API je opisan v [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Majhna zabava, ko vaš skupni čas igranja doseže cilj, na računalniku in na telefonu (3.0.7)

- **20.000 ur se zgodi samo enkrat:** ko vaš skupni čas igranja doseže cilj, to povesta računalnik in aplikacija za telefon. Vsak cilj se proslavi natanko enkrat, tudi po ponovnem zagonu. Če ste ga presegli do 7 dni pred to posodobitvijo, se zabava nadoknadi.
- **Ni v napoto:** majhno obvestilo z gumbom »Pokaži sliko«, nič več. Počaka, medtem ko igrate sami, ponoči pa do jutra.
- **Slika za deljenje:** vaše ure, dnevi brez premora, datum in število iger, široka, kvadratna ali pokončna. Na računalniku jo shranite ali kopirate, na telefonu delite. Do takrat ostane na vaši napravi. Vsi doseženi cilji so shranjeni pod *Doseženi cilji*.
