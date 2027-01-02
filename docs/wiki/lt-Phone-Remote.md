# Valdymas telefonu 📱

Valdykite kompiuterio programą telefonu – be debesies, be paskyros. Telefonas kalbasi tiesiai su jūsų kompiuteriu.

## Du būdai

| | Puslapis naršyklėje | Telefono programėlė |
|---|---|---|
| Įdiegti | nieko – atidarykite puslapį, *Add to Home Screen* | Android `.apk` / iPhone `.ipa` iš leidimo |
| Keli kompiuteriai | ne | taip |
| Pranešimai fone | ribotai | taip |

## Įjungimas (kompiuteryje)

*Nustatymai → Valdymas telefonu* (2.8.9)

**1. Įjunkite**

Matykite ir valdykite šią programą telefonu. Trys žingsniai, ir viskas.

**2. Kur norite naudoti telefoną?**

- **Tik namuose:** Telefonas ir kompiuteris yra tame pačiame Wi-Fi. Daugiau nieko nustatyti nereikia.
- **Namuose ir kitur:** Namuose viskas toliau eina per jūsų Wi-Fi. Kitur prisideda jūsų pačių nemokama Cloudflare pašto dėžutė. Telefoną susiejate tik vieną kartą, o tarp šių dviejų jis persijungia pats.

## Susiejimas (telefone)

### Tik namuose

1. Telefonas turi būti tame pačiame Wi-Fi kaip šis kompiuteris.  
2. Atidarykite telefono programėlę, bakstelėkite „Pridėti kompiuterį“ ir nuskenuokite šį QR kodą. Be programėlės: nuskenuokite jį kamera ir atidarykite nuorodą naršyklėje.  
3. Jei Windows klausia dėl užkardos, spustelėkite „Leisti prieigą“.  
Kiekvienam telefonui tai darote tik vieną kartą.  

### Namuose ir kitur

1. Atidarykite telefono programėlę. Nesvarbu, kur esate, tinka mobilieji duomenys ir VPN.  
2. Bakstelėkite „Pridėti kompiuterį“ ir nuskenuokite šį QR kodą.  
Kiekvienam telefonui pakanka vieno karto. Paskui jis persijungia pats: namuose – jūsų Wi-Fi, ne namuose – jūsų pašto dėžutė.  
Niekam kitam kodo nerodykite, nes jis įleidžia telefoną.  

## Programėlės diegimas

- **Android:** atsisiųskite `SteamIdleAutomation-vX.Y.Z-Android.apk`, atidarykite, vieną kartą leiskite *diegti nežinomas programas*. Naujinimai diegiami ant senos versijos.
- **iPhone:** atsisiųskite `…-iOS-unsigned.ipa`, diekite su [Sideloadly](https://sideloadly.io/) ir savo nemokamu Apple ID. Apple tokioms programėlėms leidžia veikti 7 dienas; Sideloadly jas pratęsia, kol veikia kompiuteryje.

## Ką galite daryti

Apžvalga su pažanga ir likusiu laiku; žaidimo laiko, pasiekimų ir nemokamų paketų paleidimas ir sustabdymas; sąrašai su paieška; pavienių žaidimų paleidimas; žaidimų vienu metu keitimas; žurnalo skaitymas; pranešimai (tikslas pasiektas, paketai pridėti, eiga baigta). Pasiekimai paleidžiami tik patvirtinus telefone.

**Dingusio kompiuterio įspėjimas:** jei kompiuteris nepasiekiamas 30 minučių (15–240, nustatoma kiekvienam kompiuteriui), telefonas praneša vieną kartą, ir dar kartą, kai jis grįžta.

## Saugumas

- **Iš pradžių išjungta.**
- Kiekvienai užklausai reikia susiejimo kodo; 10 neteisingų kodų tą adresą užrakina minutei. *Naujas kodas* atjungia visus telefonus.
- **Šifruota (0.7.7):** HTTPS su sertifikatu, kurį kompiuteris sukuria pats. QR kode yra jo atspaudas, todėl programėlė priima tik *jūsų* kompiuterį – niekas tame pačiame Wi-Fi klausytis negali. Nuo 0.8.2 sertifikatą kuria patikrinta `cryptography`/OpenSSL biblioteka.
- **Naujas sertifikatas:** niekada / kaskart paleidus (numatyta) / kas X dienų ar savaičių. Susieti telefonai jį perima patys.
- Naršyklė dėl kiekvieno (pačių sukurto) sertifikato įspėja vieną kartą – taip ir turi būti.

## Lieka susieta (1.2.2)

- Susiejimo kodas, susiejimo slaptažodis, Steam API raktas, IsThereAnyDeal raktas ir DI raktas faile `config.json` laikomi **užšifruoti** (Windows DPAPI – atverti gali tik jūsų Windows paskyra šiame kompiuteryje). Atviros senesnių versijų reikšmės užšifruojamos pirmą kartą paleidus. Iš naujo paleidus programą ar kompiuterį, telefonas tiesiog vėl prisijungia.
- Telefono programėlė susiejimus laiko saugioje telefono saugykloje (Keystore / Keychain).
- **Naujas IP adresas?** Programėlė namų tinkle paklausia savo kompiuterio (pagal ID, sudarytą iš susiejimo slaptažodžio) ir naują adresą perima pati. iPhone: ne per parduotuvę įdiegtos programėlės tokios paieškos siųsti negali – vieną kartą įveskite naują adresą.

## Vienkartiniai kodai (1.2.2)

- Programėlė siunčia nebe pastovų kodą, o **8 skaitmenų vienkartinį kodą** (TOTP, RFC 6238, HMAC-SHA256), kuris keičiasi kas 30 sekundžių ir sudaromas iš susiejimo slaptažodžio. Kieno nors nugirstas kodas po pusės minutės nieko nebevertas.
- Naujas susiejimas gauna atsitiktinį **128 ženklų slaptažodį**. *🔑 Vienkartinių kodų slaptažodis …* sukuria naują arba paima jūsų (16–128 matomi ženklai). Jį pakeitus atjungiami visi telefonai – QR kodą nuskenuokite iš naujo.
- Telefono ir kompiuterio laikrodžiai gali truputį skirtis; programėlė tai pataiso pati. Puslapis naršyklėje ir toliau naudoja susiejimo kodą.

## Programėlės nustatymai (1.2.2)

Krumpliaračio piktograma programėlėje: **Pradžios ekranas** – automatiškai (iškart kompiuteris, jei rodomas tik vienas), visada apžvalga, paskutinis atidarytas kompiuteris ar vienas nustatytas. **Rodomi kompiuteriai** – paslėpkite nenaudojamus; jie lieka susieti.

## Telefono programėlė: tiesiai į pagrindinį kompiuterį (2.2.4)

- **Apžvalgą galima išjungti:** tada programėlė visada atsidaro su pagrindiniu kompiuteriu, o rodyklės viršuje kairėje nebėra. Kiti jūsų kompiuteriai ir „Pridėti kompiuterį“ tuomet yra nustatymų kortelėje. Tai rasite programėlės nustatymų viršuje, skiltyje *Pradžios ekranas*; ten pasirenkamas ir pagrindinis kompiuteris.
- **Rodomas kelias:** po kompiuterio pavadinimu dabar matote, kaip telefonas prijungtas: namų tinklas, Tailscale ar Cloudflare.

## Telefono programėlė: pingas ir pakeitimų sąrašas (2.2.6)

- **Pingo mygtukas:** apžvalgoje, po kortelėmis. Paspauskite, palaukite, ir pasirodys viso kelio iš telefono į kompiuterį ir atgal milisekundės bei kelias, kuriuo eita. Bakstelėjus kortelę matomi paskutiniai matavimai, kas matuojama ir parinktys.
- **Pakeitimų sąrašas programėlėje:** nustatymuose bakstelėkite programėlės versiją: visos versijos, naujausios viršuje, jūsų kalba, su paieška ir žymomis prie telefone bei kompiuteryje esančios versijos. Kopija lieka telefone, todėl skaityti galima ir be interneto.

## Telefono programėlė: pingo istorija (2.3.3)

- **Išsaugomas kiekvienas pingas:** kompiuteris kiekvieną matavimą įrašo į savo podėlio duomenų bazę, o telefonas iš ten įkelia dienos, savaitės ar visą istoriją. Naujas telefonas ar iš naujo įdiegta programėlė senus matavimus rodo iškart. Kompiuteryje tai galite išjungti arba nustatyti, kiek pingai saugomi.
- **Dvi kryptys:** kelią iš telefono į kompiuterį matuoja telefonas, o iš kompiuterio į telefoną – kompiuteris. Abu yra kelias pirmyn ir atgal, nes vienos krypties laikui reikėtų dviejų laikrodžių, sutampančių milisekundės tikslumu.

## Telefono programėlė: žurnalas kaip mažas terminalas (2.4.8)

- **Įkeliama kaip filme apie įsilaužėlius:** atidarykite *Žurnalas*, ir tikras kompiuterio žurnalas pralekia eilutė po eilutės. Kiekviena būsenos eilutė išmatuota: kelias iki kompiuterio, šifravimas, kaip greitai kompiuteris atsakė ir kiek eilučių jau yra, skaičiumi ir procentais.
- **Lieka gyvas:** naujos eilutės apačioje atsiranda pačios. Slinkite aukštyn, kad ramiai paskaitytumėte, o vienas bakstelėjimas grąžina prie naujausios eilutės. Visą žurnalą galima nukopijuoti. Paleidus programą iš naujo, kompiuteris rodo ir paskutines eilutes iš anksčiau.
- **Nebėra klaidingo „tuščia“:** puslapis sakydavo, kad žurnalas tuščias, net kai dar buvo įkeliamas arba kompiuteris neatsakė. Dabar jis pasako, kas vyksta ir kodėl. iPhone fonas taip pat vėl užpildo visą plotį.
- **Viską galima nustatyti:** greitis (arba visai be šou), kartą per apsilankymą ar kaskart, žalia, gintarinė, balta ar programėlės spalva, eilučių skaičius, šrifto dydis ir eilučių laužymas.

### Žurnalas telefone tiesioginis ir tokio ilgio, kokio norite (2.7.4)

- **Tikruoju laiku:** nauja eilutė telefone atsiranda tą akimirką, kai kompiuteris ją parašo, taip pat ne namuose per jūsų Cloudflare pašto dėžutę. Iki šiol kas kelias sekundes ateidavo ištisi eilučių pluoštai.
- **Tiek eilučių, kiek norite:** pasirinkite 100, 200, 500, 1000, 2000, 5000 arba viską, kas yra žurnalo faile, tiesiai žurnalo puslapio viršuje. Viskas pralekia, ir net milžiniškas failas greitai atsiduria ekrane.
- **Visas žurnalo failas:** telefonas dabar rodo tai, ką kompiuteris rašo į savo žurnalo failą, ne tik programos lango eilutes. Galite perjungti atgal ir pasirinkti: tiesiogiai, kas 3, 5 ar 15 sekundžių arba tik ranka.
- **Ko reikia:** kompiuterio ir telefono programėlės nuo šios versijos. Su senesniu kompiuteriu puslapis naujų eilučių ieško kas 3 sekundes.

### Įkeliamas žurnalas nebenutrūksta (2.8.3)

- **Tikrai atkeliauja viskas:** pasirinkus „Visos“ žurnalas galėjo sustoti po kelių tūkstančių eilučių, nes vienas prarastas atsakymas užbaigdavo visą įkėlimą. Mobiliajame ryšyje, per VPN ar jūsų Cloudflare pašto dėžutę tai nutinka lengvai. Dabar programėlė pati klausia dar kartą ir tęsia lygiai nuo tos pačios eilutės, nieko nepraleisdama ir nieko nekartodama.
- **Prisitaiko prie ryšio:** greitam ryšiui dalys didėja, prastam mažėja. Jei ryšio nėra ilgiau, viskas, kas jau įkelta, lieka, o žurnalas tęsiasi pats, kai tik ryšys grįžta, arba mygtuku „Įkelti toliau“. Nauja tam turi būti tik telefono programėlė.

## Pasakykite kompiuteriui, ką daryti: balso komandos telefono programėlėje (3.1.1)

- **Sakykite arba rašykite:** puslapį atidaro mikrofono mygtukas apžvalgoje. Veikia „Paleisk Portal 2“, „Sustabdyk viską“ ir „12 žaidimų vienu metu“, o kompiuteris randa žaidimą, net jei pavadinimas suprastas tik pusiau.
- **Pirma parodoma, paskui vykdoma:** matote, kas išgirsta ir ką kompiuteris darytų, ir tik jūsų bakstelėjimas tai įvykdo. Jei norite, tai įvyksta po 3 sekundžių arba klausiama tik abejojant. Pasiekimams atrakinti visada reikia atskiro bakstelėjimo.
- **Jokios naujos paslaugos, jokių išlaidų:** klausosi telefono kalbos atpažinimas, sakinį supranta jūsų kompiuteris, 41 kalbomis. Android programėlė prieigos prie mikrofono negauna; iPhone paklausia vieną kartą.
- **iPhone: ir su Siri bei „Shortcuts“:** „Komanda kompiuteriui GAMING-PC“ paklausia sakinio, pakartoja, ką suprato, ir tada tai padaro.

## Android programėlė: perdaryta nuo pamatų su Pixel išvaizda (2.5.0)

- **Pačios Google kaladėlės:** Android programėlė dabar naudoja naujausią Google dizainą Material 3 Expressive: jūsų ekrano fono spalvos, dideli skaičiai, judančios eigos bangos ir tikri žaidimų viršeliai. Ji atrodo ir juda kaip Pixel telefono programėlės.
- **Viskas vėl čia:** persikėlė kiekvienas puslapis, pranešimas ir nustatymas, be to, yra bendros valandos tiesiogiai su dviem skaitmenimis po kablelio ir plytelė sparčiuosiuose nustatymuose. Atsisiuntimas susitraukė nuo 58 MB iki mažiau nei 4 MB.
- **Susiekite dar kartą:** įdiekite ant senosios programėlės ir dar kartą nuskaitykite kompiuterio QR kodą. Programėlė tai primins. Kompiuteryje niekas nesikeičia. Android 17 dar paklausia, ar programėlė gali kalbėtis su namų tinklo įrenginiais.
- **Dvi tikros programėlės:** abi telefono programėlės dabar parašytos savo telefono kalba, bendro Flutter kodo nebėra. Todėl papildomas iPhone failas senesnei nei 17 iOS versijai baigiasi su v2.4.9.

## Metų apžvalga dabar ir telefone (2.7.7)

- **Jūsų kompiuterio asmens byla, kurią galima versti pirštu:** viršelis, darbo laiko kortelė, pamainos, pareigos, apdovanojimai ir rekomendacinis laiškas, su tais pačiais skaičiais kaip kompiuterio programoje. Antspaudas trinkteli ir čia, ir tai jausite.
- **Su Steam Replay:** pačios Steam skaičiai stovi šalia jūsų kompiuterio skaičių. Steam klausia kompiuteris, todėl jūsų prisijungimas lieka kompiuteryje.
- **Kur tai rasti:** puslapyje „Biblioteka“ ištisus metus, o apie Naujuosius – tiesiai pirmame telefono programėlės puslapyje. Galite pažvelgti ir į ankstesnius metus.
- **Čia galioja tai, ką pasirinkote kompiuteryje:** perimami paslėpti pavadinimai, rimtasis laiškas ir puslapis su Steam Replay. Kompiuteriui ir telefono programėlei reikia šios arba naujesnės versijos.

## Informacinė lenta po interneto dingimo (2.5.1)

- **Skelbimų lenta telefone:** kitą kartą atidarius telefono programėlę, virš jos vieną kartą pasirodo lenta: kiek kompiuterio nebuvo, kas veikė toliau ir kas atkeliavo. Pranešimas pasako, kai kompiuteris grįžta ir kuo baigėsi palyginimas.

### Interneto sutrikimus galima atžymėti, vėliau peržiūrėti, matyti visus IP adresus (2.8.5)

- **Pažymėta – vadinasi, dingo:** pranešimas apie sutrikimą turi mygtuką „Pažymėti kaip skaitytą“. Tada jis dingsta iš apžvalgos, kompiuteryje ir kiekviename telefone. Anksčiau jis likdavo visą dieną.
- **Sutrikimų istorija:** kompiuteris užsirašo, kada nebuvo interneto, kiek laiko ir ar paskui viskas pasiekė Steam. Kompiuteris ir telefonas tai rodo skiltyje „Internetas ir IP adresai“, su skaičiumi, bendru laiku ir ilgiausiu sutrikimu. Kiek tai saugoma, ar skaičiuojami trumpi sutrikimai ir ar apskritai rašoma, sprendžiate jūs (*Nustatymai → Podėlis*).
- **Kuris įrenginys turi kurį IP:** tas pats puslapis išvardija kompiuterio ir telefonų adresus: namų tinklas, mobilusis tinklas, VPN ir internete matomas adresas su šalimi. Bakstelėjus adresas nukopijuojamas. Adresas internete ateina iš Cloudflare; tai galite išjungti.
- **Cloudflare lieka Cloudflare:** telefono programėlė kartais sakydavo „Namų tinklas“, nors buvo prisijungusi per Cloudflare. „Dar nežinomas“ ji palaikydavo „namuose“. Dabar ji rodo kelią, kuriuo iš tikrųjų atėjo paskutinis atsakymas, o kol jo nebuvo – nieko.

### Įspėjamoji viela: kiek trūksta, kodėl ir kaip sutaisyti (2.8.6)

- **Nebėra „kažkas ne taip“:** įspėjamoji viela įvardija kiekvieną paliestą žaidimą su valandomis programoje, valandomis platformoje Steam, skirtumu tarp jų ir laiku, nuo kada Steam nebeskaičiuoja. Po tuo – tikėtina priežastis, pavyzdžiui, interneto sutrikimas su laikais, kompiuteryje ir telefone.
- **Taisoma vienu bakstelėjimu:** „Paleisti žaidimą iš naujo“ užbaigia žaidimą, paleidžia jį vėl ir pasiveja trūkstamą laiką. Su „Taisyti savaime“ programa tai daro pati, daugiausia du kartus kiekvienam žaidimui; paskui pasako, kas dar padeda. Abu galima išjungti, o puslapis rodo, kas sutaisyta ir ar Steam vėl skaičiuoja.
- **Ankstesnis pavojaus signalas:** programos naujinimas nebepradeda laukimo iš naujo. Jau pasibaigusiam žaidimui signalui pakanka 30 trūkstamų minučių vietoj trijų valandų. Abi ribos yra nustatymuose.

## Android programėlė atsinaujina pati (2.5.2)

- **Naujinasi pati (Android):** programėlė ieško naujos versijos GitHub, ją parsiunčia ir įdiegia. Vieną kartą leiskite jai diegti programėles; nuo Android 12 ji paskui nebeklausia. Senesni telefonai kaskart rodo Android klausimą. Mygtukas, kad tai įvyktų iškart, yra „Kas nauja“ viršuje.
- **Kaip jums patinka:** įdiegti savaime, parsiųsti ir paklausti, tik pranešti arba išjungta. Skiltyje „Išplėstiniai“: kaip dažnai ieškoma, tik per Wi-Fi, kada leidžiama diegti, tik įkraunant.
- **Patikrina prieš diegdama:** programėlė palygina failo kontrolinę sumą su GitHub nurodyta, o jo parašą – su savuoju. Nesutampantis failas ištrinamas.
- **iPhone:** Apple neleidžia iš kompiuterio įdiegtai programėlei pakeisti pačios savęs. Programėlė pasako, kai yra nauja versija, ir nuveda prie failo.

## Android programėlė: grįžimas į senesnę versiją ir naujas pavadinimas (2.7.5)

- **Atgal į senesnę versiją:** Android programėlės pakeitimų sąraše atidarykite senesnę versiją ir bakstelėkite „Grįžti į …“. Įspėjimas pasako, kas gali nepavykti ir ką prarandate. „Tęsti“ 10 sekundžių lieka užrakinta. Prieš naudodama failą iš GitHub, programėlė jį patikrina.
- **Nuo v2.7.5 viskas lieka:** šios versijos keičia viena kitą abiem kryptimis, su susietais kompiuteriais, nustatymais ir žinutėmis. Programėlė pirma užsirašo jūsų nustatymus, o grįžus papildo tai, ką senoji versija išmetė.
- **Senesnės nei v2.7.5:** Android tai leidžia tik pašalinus programėlę, o tai ištrina telefone susietus kompiuterius, nustatymus ir žinutes. Programėlė patikrintą failą įdeda į atsisiuntimų aplanką ir parodo tris likusius žingsnius. Kompiuteryje niekas nesikeičia.
- **Savaiminiai naujinimai paskui:** iš pradžių programėlė apie naujas versijas tik praneša, kad pati vėl neužliptų aukštyn. Tai pasirenkate skiltyje *Programėlės nustatymai → Programėlės naujinimai → Išplėstiniai*.
- **Naujas pavadinimas:** telefono programėlė sistemose Android ir iPhone dabar vadinasi *SIA: Remote Control*, po piktograma trumpai *SIA Remote*. SIA reiškia Steam Idle Automation. Susieti kompiuteriai lieka. iPhone kelio atgal nėra, nes Apple to neleidžia.

## Android: pradžios ekrano valdiklis (3.1.0)

- **Jūsų kompiuteris pradžios ekrane:** valdiklis rodo eigą, likusį laiką ir veikiančius žaidimus su viršeliais, kurie prisipildo spalvos artėdami prie tikslo. Jis prisitaiko prie savo dydžio, nuo siauros juostelės iki viso sąrašo. Bakstelėjus atidaromas atitinkamas puslapis ar žaidimas, vienas mygtukas klausia iš naujo, kitas paleidžia arba sustabdo. Pasiekimus valdiklis gali tik sustabdyti, nes prieš juos atrakindama programėlė paklausia.
- **Kiekvienas valdiklis su savo nustatymais:** kuris kompiuteris, žaidimo laikas, pasiekimai, nemokami paketai ar viskas vienu žvilgsniu, šviesus ar tamsus, skaidrumas, teksto dydis, žaidimų skaičius ir tvarka bei daug daugiau. Pridėkite jį programėlės nustatymuose arba palaikę pirštą ant laisvos pradžios ekrano vietos; nuo Android 12 jį pakeisite palaikę patį valdiklį.
- **Tausoja bateriją, veikia ir ne namuose:** klausia kas 30 minučių (galima keisti arba tik bakstelėjus), ilsisi, kai baterija senka, ir veikia per jūsų Cloudflare pašto dėžutę. Kol atidaryta programėlė arba įjungta „Pranešti iškart“, jis tiesiog klausosi kartu. Jei kompiuteris nepasiekiamas, lieka paskutiniai skaičiai su jų laiku. Demonstracijoje rodomas tik išgalvotas kompiuteris.
- **Android: „Rodyti žaidimų viršelius“ galima išjungti:** tada nei programėlė, nei valdiklis neįkelia paveikslėlių iš Steam. Privatumo politika šį jungiklį jau žadėjo, bet iki šiol jį turėjo tik iPhone programėlė.

## iPhone: valdiklis pasiveja Android (3.1.3)

- **Didelis variantas, likęs laikas ir mygtukai:** valdiklis dabar būna ir didelis, o iPad – ir ypač didelis, su veikiančių žaidimų sąrašu, kurių viršeliai prisipildo spalvos. Jis rodo likusį laiką. Vienas mygtukas klausia iš naujo, kitas paleidžia arba sustabdo, abu neatidarę programėlės. Pasiekimus ten galima tik sustabdyti, nes prieš juos atrakindama programėlė paklausia.
- **Kiekvienas valdiklis su savo nustatymais:** palaikykite jį pirštu ir pasirinkite jo redagavimą. Kuris kompiuteris, kuri sritis ar viskas vienu žvilgsniu, šviesus ar tamsus, spalva, teksto dydis, žaidimų skaičius ir tvarka, kaip dažnai klausiama ir daug daugiau.
- **Jis pats klausia kompiuterio:** kas 30 minučių, jei nepasirinkote kitaip, taip pat per jūsų Cloudflare pašto dėžutę. Veikiant energijos taupymo režimui jis ilsisi. Jei kompiuteris nepasiekiamas, lieka paskutiniai skaičiai su jų laiku.
- **Tuščias valdiklis pasako kodėl:** bakstelėjus atidaromas naujas programėlės puslapis su priežastimi, instrukcija ir peržiūra. iPhone failas dabar įvardija stalčių, kuriuo dalijasi programėlė ir valdikliai, kad AltStore ir SideStore galėtų jį sukurti. Su Sideloadly ir nemokamu Apple ID valdiklis tikriausiai vis tiek liks tuščias.

## Telefono nustatymai nauja tvarka, nuo pradžių visur vienoda (3.1.5)

- **Visi kompiuterio nustatymai vienoje vietoje:** telefono programėlėje, pačioje kompiuterio puslapio apačioje, dabar yra įrašas „Visi kompiuterio nustatymai“. Jame yra ir kompiuterio dizaino puslapis, o daug mygtukų veikia ir iš ten, pavyzdžiui, nauja patikra ar bandomasis pranešimas. Kas veikia tik kompiuteryje, pavyzdžiui, raktų įvedimas, prisijungimas ir trynimas, ten išvardyta, o ne tiesiog dingę.
- **Visur tie patys nustatymai, įjungta nuo pradžių:** iškart virš to pasirenkate, ar ir kas bendrinama. Jūsų kompiuteris ir jo telefonai dabar susitaria patys. Telefonas apie tai pasako vieną kartą, o vienas bakstelėjimas tai atšaukia ir grąžina jo paties nustatymus. Kas anksčiau pasakė „ne“, tas paliekamas ramybėje.
- **Naujas jungiklis kompiuteryje:** „Sinchronizuoti ir telefonus“ valdymo telefonu nustatymuose, įjungtas nuo pradžių. Telefonai, kuriems neleista keisti nustatymų, praleidžiami.
- **Ir toliau niekada nebendrinama:** dizainas, spalvos ir viskas, kas slapta. Tai, kuo telefonas galėtų užrakinti pats save lauke, ir toliau keičiama tik kompiuteryje.

## Android ir iPhone programėlės lygiomis teisėmis (3.1.4)

- **Android, neatidarius programėlės:** tiesioginę eigą galima apriboti žaidimo laiku, pasiekimais ar nemokamais paketais, ji viską sustabdo vienu mygtuku ir rodo atgalinį skaičiavimą iki artimiausio užbaigiamo žaidimo. Palaikius programėlės piktogramą siūloma būsena, žaidimo laikas, nemokami paketai ir sustabdymas.
- **Android, programėlėje:** paleiskite ir sustabdykite žaidimą tiesiai iš sąrašo, dalykitės jo parduotuvės puslapiu, filtruokite jo pasiekimus ir matykite, kada juos atrakinote. Nauji nustatymai: kaip dažnai atnaujinami skaičiai, klausimas prieš sustabdant, vibracija ir paslėpta peržiūra programėlių perjungiklyje (nuo Android 13).
- **iPhone:** pasiekus sąrašo galą jis įkeliamas toliau savaime. Jei iOS blokuoja kamerą ar pranešimus, programėlė dabar tai pasako ir nuveda prie reikiamo nustatymo, užuot rodžiusi juodą vaizdą ar nieko.
- **Koja kojon:** šie nustatymai dabar keliauja tarp Android ir iPhone, taip pat ir tai, kurios valandos skaičiuojamos reitinge. Spalvos ir dizainas lieka kiekvieno įrenginio savi. Kas leidžiama tik vienoje sistemoje, ten ir lieka, pavyzdžiui, savarankiškas naujinimas sistemoje Android.

## Išsaugojimo mygtukas, kad ne viskas keistųsi iškart (3.1.6)

- **Išsaugojimo mygtukas:** nustatymai, dėl kurių veikiantis sąrašas sudaromas iš naujo (minutės žaidimui, tikslas, tvarka, išimtys ir kita), dabar laukia, kol paspausite „Išsaugoti“. Išsaugant sustabdomi visi veikiantys žaidimai, ir pradedama iš naujo su naujais nustatymais. Laikas, kurį jie veikė, įskaitomas.
- **Android ir iPhone:** tie patys nustatymai ten turi tą patį mygtuką. Keli pakeitimai į kompiuterį keliauja kartu.

## Palyginti pasiekimus (3.2.6)

- **Ir sistemoje Android bei iPhone:** „Palyginti pasiekimus“ programėlės statistikos puslapyje ir kiekvieno žaidimo puslapyje: lentelė, vienas draugas ir kiekvienas žaidimo pasiekimas su data. Kurie telefonai gali tai matyti, sprendžiate kompiuteryje (`remote_friend_achievements`): kaip ir valandoms – visi, turintys teisę „Valdyti“, tik administratoriaus telefonai arba nė vienas. Pakeliui viskas užšifruota, ir telefonas nieko iš to nesaugo.

## Visa telefono programėlė tikruoju laiku (3.7.1)

- **Kas nutinka kompiuteryje, iškart yra telefone:** kiekvienas puslapis, rodantis ką nors iš kompiuterio, atsinaujina pats, iki karto per sekundę. Tai galioja apžvalgai, sąrašams, statistikai, siuntimams ir visiems kitiems. Iki šiol kiekvienas puslapis klausdavo kas kelias sekundes.
- **Keliauja tik tai, kas pasikeitė:** kompiuteris laukia, kol kas nors pasikeis, ir siunčia tik tą dalį. Kol nieko nevyksta, beveik nieko nesiunčiama.
- **Nemokamai ir ne namuose:** per jūsų Cloudflare pašto dėžutę programėlė dabar laiko vieną atvirą ryšį, kol į ją žiūrite. Cloudflare dvidešimt žinučių juo skaičiuoja kaip vieną užklausą. Kompiuteris irgi skaičiuoja: po daugelio valandų per dieną jis siunčia rečiau, kas 5, vėliau kas 30 sekundžių, kad užtektų nemokamos ribos.
- **Dar kartą nustatykite pašto dėžutę:** atviram ryšiui reikia naujos jos versijos. Kompiuteris jums tai pasakys, užteks kelių spustelėjimų, ir nė vieno telefono nereikia susieti iš naujo. Iki tol programėlė ne namuose klausia kas kelias sekundes, kaip anksčiau.
- **Android ir iPhone:** tai moka abi programėlės. Programėlės nustatymuose „Atnaujinti tikruoju laiku“ siūlo „Visada“, „Tik tiesioginiu keliu“ ir „Išjungta“. Su tikru iPhone tai dar neišbandyta.

## Žaidimų vakaras su Steam draugais (3.6.7)

- **Sistemoje Android ir iPhone:** tos pačios grupės, filtrai ir burtai, taip pat demonstracijoje. Kurie telefonai gali tai matyti, sprendžiate kompiuteryje (`remote_night`): kaip ir valandoms – visi, turintys teisę „Valdyti“, tik administratoriaus telefonai arba nė vienas. Vardai keliauja užšifruoti, ir telefonas nieko iš jų nesaugo.
- Jūsų draugų vardai ir kokius žaidimus jie turi tada keliauja iš šio kompiuterio į telefoną, visada šifruotu ryšiu. Steam abu dalykus ir taip rodo visiems, o telefonas nieko iš to nesaugo.

## Žaidimo laiko palyginimas su draugais ir telefone (3.2.1)

- **Android ir iPhone:** palyginimas su jūsų Steam draugais dabar atidaromas iš programėlės statistikos puslapio: jūsų vieta, kas yra iškart virš jūsų ir po jumis, visi iš eilės ir kiekvienas žaidimas šalia draugo, kuris jį žaidė daugiausia. Visos valandos arba paskutinės dvi savaitės, su paieška.
- **Vienas draugas:** bakstelėkite vardą ir pamatysite kiekvieną abiejų turimą žaidimą vieną šalia kito, visus arba tik tuos, kuriuose vienas iš jūsų pirmauja. „Skaityti iš naujo“ per kompiuterį dar kartą paklausia Steam.
- **Vardai lieka jūsų rankose:** jie keliauja tik į susietus telefonus ir tik užšifruotu ryšiu, o telefonas nieko iš jų nesaugo. Kurie telefonai gali juos matyti, nustatoma kompiuteryje: visi, turintys teisę „Valdyti“, tik administratoriaus telefonai arba nė vienas (`remote_friends`).

## Abu laikai telefone: dabar turimiems žaidimams ir su visais nemokamais paketais (3.7.2)

- **Kėlinys, papasakotas sąžiningai:** kol veikia nemokami paketai, telefono puslapis „Žaidimo laikas“ rodo du laikus, kiekvieną su procentais, tiek sistemoje Android, tiek iPhone: kol bus baigti dabar turimi žaidimai ir kol bus baigta viskas, ką dar atneš nemokami paketai. Žemiau parašyta, kiek paketų dar laukia ir kada viskas turėtų būti baigta. Tai rodo ir naršyklės puslapis.
- **Vienas spėjimas visiems:** kompiuterio programa, telefonai ir naršyklės puslapis dabar skaičiuoja tais pačiais skaičiais. Iki šiol telefonai nežinojo, kad nemokami paketai vis prideda žaidimų ar kad pasiekimai atima vietų iš žaidimo laiko.

## Steam prisijungimas telefonu vėl veikia, su įspėjimu prieš jam baigiantis (3.7.3)

- **Steam nori pamatyti savo akimis:** programėlė Steam nebepriima prisijungimo nuorodos, kurią atidaro kita programėlė, ji reikalauja nuskaityti. Todėl kompiuteris dabar rodo didelį QR kodą virš visko, o telefono programėlė nuveda prie Steam skaitytuvo, tiek sistemoje Android, tiek iPhone. Jei programėlė Steam yra antrame įrenginyje, kodą gali parodyti pats telefonas.
- **Įspėjama, kol dar neužgeso šviesa:** jei prisijungimas nebegali atsinaujinti pats, pavyzdžiui, po naujos Windows, kompiuteris ir telefonas tai pasako, kol jis dar veikia, ir nurodo likusias valandas. Iki šiol jis tiesiog nustodavo veikti po dienos. Abu įspėjimus galima išjungti.

## Žaidimo laikas sudedamas iš blokų atskirame puslapyje (3.1.7)

- **Blokai vietoj ilgo nustatymų sąrašo:** kas veikia, kiek laiko ir kokia tvarka, dabar nustatoma pačiame žaidimo laiko puslapyje. Planą sudaro vienas po kito einantys blokai, pavyzdžiui: pirma mokami žaidimai iki 36–384 valandų, paskui kiekvienas nemokamas žaidimas iki 10 valandų. Galite turėti kelis planus ir juos perjungti.
- **Android ir iPhone:** tie patys blokai atidaromi iš programėlės žaidimo laiko puslapio.

## Kortelių sargas (3.3.1)

- **Ir sistemoje Android bei iPhone:** kolekcinių kortelių puslapyje parašyta, kada kompiuteris žiūrėjo paskutinį kartą, kada žiūrės vėl ir kodėl laukia. Ten yra ir visi nustatymai.

## Stebėkite ir išsaugokite savo Workshop modifikacijas (3.5.9)

- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtrais, taip pat demonstracijoje. Iš ten galite paleisti naują žvilgsnį ar kopijavimą; failai visada lieka kompiuteryje, aplankai niekada nesiunčiami.
- Telefonai mato modifikacijas su būsena ir dydžiu, bet niekada šio kompiuterio aplanko. Kopijos visada atsiduria kompiuteryje. Paslėpti žaidimai lieka paslėpti.

## Programos, kurios prasideda ir baigiasi kartu su jūsų žaidimais (3.5.8)

- **Sistemoje Android ir iPhone:** matote, kurios programos atidarytos ir kas nutiko paskiausiai, taip pat demonstracijoje, ir kiekvieną galite įjungti arba išjungti. Telefonas negali nei pridėti, nei paleisti programos ir niekada nemato jokio failo ar aplanko.
- Telefonas mato programų pavadinimus, ar jos atidarytos ir kas įvyko paskutinį kartą, bet niekada failo ar aplanko. Telefonai, kuriems leista valdyti, gali programą įjungti arba išjungti. Pridėti ar paleisti jos negali.

## Jūsų žaidimai iš kitų parduotuvių, palyginti su Steam (3.5.6)

- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtrais, taip pat demonstracijoje. Aplankai niekada nesiunčiami, paslėpti žaidimai nerodomi, o kurie telefonai gali tai matyti, sprendžiate jūs.
- Telefonas gauna pavadinimus, parduotuves, ar žaidimas įdiegtas, jūsų valandas ir atitikimą su Steam. Aplanko jis niekada negauna. Paslėpti žaidimai neperduodami.

## Savos pastabos, įvertinimai ir būsenos kiekvienam žaidimui (3.5.5)

- **Sistemoje Android ir iPhone:** skaitykite, rašykite, vertinkite ir prisekite ant sofos, taip pat demonstracijoje. Jei tuo tarpu pastaba pakeista kompiuteryje, niekas neperrašoma; jums apie tai pranešama. Telefonas kopijos nesaugo, o kurie telefonai gali matyti pastabas, sprendžiate jūs.
- Telefonas gauna viską, ką parašėte, įvertinimus, būsenas ir valandas, visada užšifruotai. Nieko iš to jis nesaugo. Telefonai, kuriems leista valdyti, gali ir rašyti. Paslėpti žaidimai neperduodami.

## Pamatykite išsaugojimus Steam Cloud ir nukopijuokite juos į kompiuterį (3.5.3)

- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtru, taip pat demonstracijoje, ir mygtukas, liepiantis kompiuteriui nukopijuoti vieną žaidimą arba visus. Kopijos visada lieka kompiuteryje, o failų pavadinimų telefonas nemato.
- Telefonai mato žaidimus su jų failų skaičiumi ir dydžiu, bet niekada nemato failų pavadinimų ar turinio. Kopijos visada keliauja į kompiuterį. Paslėpti žaidimai lieka nuošalyje.

## Kiek žmonių dabar žaidžia jūsų žaidimus (3.5.2)

- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtru, taip pat demonstracijoje. Paslėpti žaidimai nerodomi.
- Telefonas gauna jūsų žaidimų pavadinimus, kiek žmonių juos žaidžia, ir jūsų pačių valandas. Paslėpti žaidimai neperduodami.

## Visų žaidimų paleidimo parametrai: peržiūrėti, keisti ir susigrąžinti (3.5.0)

- **Sistemoje Android ir iPhone – tik skaityti:** paleidimo parametras gali paleisti bet kurią programą, todėl joks telefonas negali jų keisti. Slaptažodžiai ir raktai juose užtušuojami, prieš kompiuteriui juos siunčiant.
- Tik skaityti: paleidimo parametrai gali paleisti bet kokią programą, todėl jie keičiami tik kompiuteryje. Juose esantys slaptažodžiai ir raktai užtušuojami, paslėpti žaidimai neperduodami.

## Pamatykite, kurių DLC trūksta jūsų žaidimams ir kiek jie kainuoja (3.4.9)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Jūsų žaidimų DLC“ rodo tuos pačius sąrašus. Telefonas nieko iš jų nesaugo.
- Telefonas gauna trūkstamų DLC pavadinimus bei kainas ir tai, kiek kiekvieno žaidimo DLC turite. Paslėpti žaidimai lieka nuošalyje.

## Pamatykite, kurių jūsų žaidimų nebegalima nusipirkti (3.4.7)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Nebeparduodami“ rodo tą patį sąrašą. Telefonas nieko iš jo nesaugo.
- Telefonas gauna šių žaidimų pavadinimus, nuo kada jų nebėra ir jūsų valandas juose, jei norite – ir norų sąrašo žaidimus. Paslėpti žaidimai neperduodami.

## Steam siuntimai vienu žvilgsniu (3.4.6)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Steam atsisiuntimai“ rodo tą patį. Telefonas, kuriam leista valdyti, gali liepti idlinimui užleisti vietą arba tęsti. Telefonas nieko iš to nesaugo.
- Telefonas gauna to, ką Steam siunčiasi ir atsisiuntė, pavadinimus bei dydžius, greitį ir ar idlinimas užleidžia vietą. Jokių aplankų. Telefonas, kuriam leista valdyti, gali liepti idlinimui užleisti vietą arba tęsti.

## Įveikite savo gėdos krūvą (3.4.4)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Gėdos krūva“ rodo tuos pačius sąrašus. Telefonas, kuriam leista valdyti, gali nustatyti ir žaidimo būseną. Telefonas nieko iš to nesaugo.
- Telefonas gauna jūsų žaidimų pavadinimus su būsena, jūsų pačių valandas, perėjimo laiką ir tai, kada paskutinį kartą iš tikrųjų žaidėte. Jis gali ir nustatyti žaidimo būseną.

## Trofėjų spinta su rečiausiais jūsų pasiekimais (3.4.3)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Trofėjų spinta“ rodo tuos pačius sąrašus ir jungiklį. Telefonas nieko iš to nesaugo.
- Telefonas gauna jūsų rečiausių pasiekimų pavadinimus su žaidimais, taškus ir sumas. Paslėpti žaidimai nerodomi.

## Dienoraštis, ką iš tikrųjų žaidėte (3.4.1)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Žaidimų dienoraštis“ rodo tuos pačius sąrašus. Telefonas nieko iš jų nesaugo ir nieko negali ištrinti.
- Telefonas gauna, kada, kurį žaidimą ir kiek laiko žaidėte, bei tikras jūsų bibliotekos valandas. Iš telefono nieko negalima pakeisti ar ištrinti.

## Kuriuos žaidimus galima pašalinti, kai diskas pilnas (3.4.0)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Atlaisvinti vietos“ rodo kiekvieną diską ir tą patį sąrašą. Telefonai, kuriems leista valdyti kompiuterį, gali žaidimą apsaugoti. Iš telefono nieko pašalinti negalima.
- Telefonas gauna trumpą kiekvieno disko pavadinimą, laisvą vietą ir kiekvieno žaidimo pavadinimą, dydį, jūsų valandas, paskutinį žaidimą bei išsaugojimo atsarginės kopijos amžių. Jokių aplankų. Telefonu nieko pašalinti negalima.

## Ekrano kopijos pačios nukopijuojamos į jūsų aplanką (3.3.8)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Ekrano kopijos“ rodo, kiek paveikslėlių turi kiekvienas žaidimas ir kiek jų nukopijuota. Telefonai, kuriems leista valdyti kompiuterį, gali liepti nukopijuoti naujus. Mažos peržiūros telefone išjungtos, kol jų neleidžiate kompiuteryje, nes ekrano kopijose gali matytis pokalbiai ar vardai.
- Į tuos telefonus keliauja tik žaidimų pavadinimai, skaičiai, datos ir dydžiai. Telefonas, kuriam leista valdyti, gali ir liepti nukopijuoti naujas.
- Išjungta, kol neįjungiate, nes ekrano kopijose gali būti pokalbių ar vardų. Siunčiama tik maža Steam peržiūra, maždaug 200 pikselių pločio, užšifruota linija ir tik tada, kai programėlėje atidarote žaidimą. Telefonas jos nesaugo.

## Steam patikra pastebi, kai Steam ką nors pakeičia (3.3.7)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Steam patikra“ rodo kiekvieną eilutę, pirmiausia tas, kurias verta peržiūrėti. Telefonai, kuriems leista valdyti kompiuterį, gali pradėti patikrą. Kompiuteryje pasirenkate, kurie telefonai ją mato.
- Puslapis rodo tik tai, kurie atsakymai tokie, kokių tikimasi, ir niekada – kas juose parašyta.

## Jūsų Steam lygis ir pigiausias kelias aukštyn (3.3.5)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Steam lygis“ rodo lygį, tikslą ir sąrašą. Telefonai, kuriems leista valdyti kompiuterį, gali liepti dar kartą paklausti Steam ir ieškoti pigesnių rinkinių. Kompiuteryje pasirenkate, kurie telefonai tai mato.
- Į tuos telefonus keliauja jūsų lygis, XP ir pigiausio kelio ženkliukai. Telefonas, kuriam leista valdyti, gali ir liepti kompiuteriui vėl paklausti Steam.

## Išsaugojimai, kopijuojami savaime (3.3.4)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Išsaugojimai“ rodo, kurie žaidimai turi kopijų, iš kada ir kokio dydžio. Telefonai, kuriems leista valdyti kompiuterį, gali ten pradėti kopijavimą. Joks failas niekada nekeliauja į telefoną, o kopijos sugrąžinamos tik kompiuteryje.
- Į tuos telefonus keliauja tik žaidimų pavadinimai ir kopijų data bei dydis, niekada pats failas. Telefonas, kuriam leista valdyti, gali ir pradėti kopiją.

## Pageidaujamos kainos jūsų norų sąrašui (3.3.3)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Norų sąrašas ir nuolaidų įspėjimas“ rodo kainas, mažiausias kainas ir pasiūlymų pabaigą, su paieška ir filtrais. Telefonai, kuriems leista valdyti kompiuterį, gali ten nustatyti pageidaujamas kainas. Kompiuteryje pasirenkate, kurie telefonai mato sąrašą, o telefonas nieko nesaugo.
- Tada sąrašas, jo kainos ir jūsų pageidavimai keliauja iš šio kompiuterio į tuos telefonus, tik užšifruotu ryšiu. Pageidavimui pakeisti reikia telefono, kuriam leista valdyti.

## Pirkti trūkstamas korteles (3.2.7)

- **Ir sistemoje Android bei iPhone:** „Pirkti trūkstamas korteles“ statistikoje ir kolekcinių kortelių puslapyje. Skaičiuoja kompiuteris, o telefonas atidaro Steam puslapį savo naršyklėje, kurioje turite būti prisijungę.
- Steam puslapyje patikrinkite kainas ir paspauskite mygtuką. Steam pateikia pirkimo užsakymus, todėl jūsų Steam piniginėje turi pakakti pinigų. Pirktų kortelių savaitę negalima parduoti ar mainyti. Dar atviri pirkimo užsakymai čia neskaičiuojami.
- **Visi, ne tik pirmi dešimt:** kompiuteris dabar po truputį skaito visų tinkamų rinkinių kainas, nesvarbu, ar telefonas atidarytas. Steam jis klausia pakankamai lėtai, todėl ilgas sąrašas trunka kelias valandas, o paleistas iš naujo tęsia ten, kur sustojo. (3.9.8)
- **Sena kaina lieka matoma, su data:** anksčiau po šešių valandų ji dingdavo ir grįždavo kaip „kaina nežinoma“. Krepšelis ir toliau niekada nepildomas senomis kainomis; kompiuteris pirma iš naujo paklausia Steam. (3.9.8)
- **Matote, kiek pažengta:** kompiuteris ir telefonas rodo, pavyzdžiui, „120 iš 507“ ir pasako, kodėl kainos dar trūksta. (3.9.8)
- **Užbaikite, ką pradėjote:** sąrašas dabar rodo tik tai, ko dar trūksta kitam kiekvieno rinkinio ženkliukui, todėl iš 22 rinkinio kortelių lieka sauja. Skaičius iki pasirinkto ženkliuko lygio – už vieno bakstelėjimo. (4.0.1)
- **Rikiuokite savaip:** mažiausiai trūkstamų kortelių, pigiausi, daugiausia žaisti arba pagal pavadinimą, dabar ir telefone. (4.0.1)
- **Ką tai duoda:** puslapis pasako, kiek ženkliukų ir maždaug kiek pinigų reikia kitam Steam lygiui ir kiek XP duoda visi atviri rinkiniai kartu. Pilni rinkiniai ir kortelės, kurios dar krenta nemokamai, skaičiuojami atskirai. (4.0.1)

## Nematoma draugams (3.2.9)

- **Ir sistemoje Android bei iPhone:** žaidimo laiko ir pasiekimų puslapiai rodo, ar esate pasislėpę, o „Rodyti mane dabar“ arba „Vėl mane slėpti“ tai pakeičia šiai eigai. Visi nustatymai yra ir telefone.
- Kol žaidimai idlina, Steam draugams rodo, kad esate neprisijungę. Paskui grįžta ankstesnė būsena. Profilyje tai nieko nekeičia: valandos ir neseniai žaisti žaidimai ten lieka matomi tiek, kiek leidžia jūsų privatumo nustatymai.

## Sumokėtos kainos (3.3.0)

- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Sumokėtos kainos“ rodo sumas, pirkimus ir terminus, su paieška ir filtrais. Jį mato tik administratoriaus telefonai, nebent kompiuteryje pasirinkote kitaip, o telefonas nieko nesaugo.
- Ką pirkote ir kiek tai tada kainavo, iš šio kompiuterio keliauja į tuos telefonus, tik užšifruota linija. Mokėjimo duomenys neskaitomi ir nesiunčiami.

## Parduokite visą inventorių savo tempu (3.2.5)

- **Android ir iPhone:** kol kompiuteris parduoda, pradžios puslapis rodo tą patį su pauze, sustabdymu ir greičiu. Telefonas niekada nepradeda pardavimo ir niekada jo nepatvirtina.
- **Kad Steam Guard spėtų:** jei norite, po tam tikro daiktų skaičiaus padaroma ilgesnė pertrauka, palaukiama, kol per daug pasiūlymų dar nepatvirtinta, ir pasirenkama tvarka (kaip sąraše, pirma brangiausi ar pigiausi, žaidimas po žaidimo). Patvirtinate vis tiek jūs, programėlėje Steam.

## Atskirų žaidimų slėpimas kiekviename sąraše (3.2.2)

- **Android ir iPhone:** bakstelėkite žaidimą, tada „Slėpti žaidimą“. Puslapis *Sąrašai* rodo, kiek jų paslėpta, ir grąžina vieną arba visus.
- **Jis veikia toliau:** paslėptas žaidimas vis tiek idlinamas ir skaičiuojamas į sumas. Tuo jis skiriasi nuo išimčių sąrašo, kuris žaidimą sustabdo, bet toliau jį rodo.

## Android programėlė: išbandykite ją be kompiuterio (2.9.0)

- **Demonstracija:** *Išbandyti demonstraciją* tuščiame pradžios puslapyje (arba programėlės nustatymų apačioje) atidaro išgalvotą kompiuterį su išgalvotais žaidimais. Kiekvieną puslapį galima atidaryti ir naudoti, niekas nesiunčiama. iPhone programėlė tai turi jau kurį laiką.
- **Ką programėlė daro, vienoje vietoje:** programėlės nustatymų apačioje dabar rasite, kam ji skirta, ką apie tai sako Steam taisyklės, privatumo politiką ir pirminį kodą.
- **Paruošta Google Play:** kiekviename leidime dabar yra ir failas parduotuvei (`Google-Play.aab`). Jame esanti programėlė neturi savo naujinimo, nes ten tuo rūpinasi Google Play. Programėlė iš GitHub ir toliau atsinaujina pati.
- **Demonstracijoje matote tik demonstraciją:** kol ji atidaryta, pranešimai, nuolatinis pranešimas, plytelė ir valdikliai kalba tik apie išgalvotą kompiuterį. Tikrasis kompiuteris idlina toliau, bet telefonas apie jį nepraneša. Išėjus iš demonstracijos jis grįžta pats, o demonstracijoje praleistas laikas nelaikomas sutrikimu. Jei paliekate demonstraciją atidarytą ir padedate telefoną, kompiuteris vėl atsiliepia maždaug po valandos. (2.9.9)
- **Android: „Eiga tiesiogiai“ išsijungia iškart:** išjungus eiga būsenos juostoje likdavo dar iki keturių minučių, nes telefonas vis dar laukdavo kompiuterio atsakymo. Dabar ji dingsta iškart ir nebegrįžta, net išjungus ir vėl įjungus pranešimus. Mažas tylus pranešimas priklauso „Pranešti iškart“; Android jo reikalauja, kol ryšys atviras. (2.9.9)

## Telefonų tvarkymas: kiekvienas telefonas su savo raktu ir teisėmis (2.5.7)

- **Kiekvienas telefonas atskirai:** *Nustatymai → Valdymas telefonu* išvardija visus susietus telefonus su pavadinimu, įrenginiu, kada jie matyti paskutinį kartą ir kuriuo keliu. Kiekvieną galima pervadinti ir atsieti atskirai, kiti lieka susieti.
- **Teisės:** „Tik žiūrėti“, „Valdyti“ arba „Administratorius“ kiekvienam telefonui. Kitus gali tvarkyti tik administratoriaus telefonas. Teises kompiuteris tikrina kiekvienai užklausai; programėlė tik paslepia, kas neleidžiama.
- **Atsietas – vadinasi, lauke, ir ne namuose:** kiekvienas telefonas dabar turi savo raktą ir kompiuteriui, ir Cloudflare pašto dėžutei. Iki šiol naujas kodas pašto dėžutės seniems telefonams neuždarydavo. Kompiuteris prašo senesnę pašto dėžutę nustatyti dar kartą; telefonai to nepastebi.
- **Nereikia sieti iš naujo:** jau susieti telefonai veikia kaip anksčiau ir su nauja programėle patys pasiima savo raktą. Atsietas telefonas tai mandagiai pasako ir pasiūlo susieti iš naujo.
- **Ir be lango:** `steam-idle phones` tą patį daro komandų eilutėje, o administratoriaus telefonas – telefono programėlėje.

## Programos nustatymai telefone (2.9.8)

- **Beveik kiekvienas kompiuterio programos jungiklis, skaičius ir pasirinkimas dabar yra telefone:** skiltyje *Nustatymai → Programos nustatymai*, su tais pačiais puslapiais kaip lange. Ką pakeičiate, kompiuteryje galioja iškart, namuose ir kitur.
- **Rasti, o ne slinkti:** viena paieška pereina visus puslapius. Prie kiekvieno nustatymo parašyta, ką jis daro ir kas rekomenduojama, o vienas bakstelėjimas rekomendaciją grąžina.
- **Kam leisti, sprendžiate jūs:** telefonai su teise „Tik žiūrėti“ tik žiūri. *Programos nustatymus gali keisti telefonai su teise „Valdyti“* galima išjungti. Puslapiams apie prieigą, prisijungimus ir kitas paslaugas visada reikia administratoriaus telefono.
- **Dar tik kompiuteryje:** lentelės, prisijungimai, mygtukai, dizainas ir keli dalykai, kurie galėtų jus palikti už durų. Slaptažodžiai ir raktai niekada nekeliauja, telefonas mato tik tai, ar jie įrašyti. Toliau – žingsnis po žingsnio.

## Šio įrenginio pavadinimas (2.7.3)

- **Nebėra bevardžio „iPhone“:** kompiuteris dabar pats rodo tikslų modelį, pavyzdžiui, „iPhone 17 Pro“. Jau susieti telefonai jį praneša, kai kitą kartą pasiekia kompiuterį, niekam nereikia sieti iš naujo.
- **Vardas iš iPhone nustatymų:** Apple jį nuo programėlių slepia. Programėlė Shortcuts jį skaityti ir perduoti gali: *Nustatymai → Šio įrenginio pavadinimas* telefono programėlėje parodo keturis žingsnius. Su automatizacija jis atsinaujina pats.
- **Arba jūsų sugalvotas vardas:** toje pačioje vietoje galite jį įrašyti arba visada rodyti modelį. Kompiuteryje suteiktas pavadinimas svarbesnis.

### Android telefonai rodo savo modelį (2.8.7)

- **„Galaxy S24 Ultra“ vietoj „SM-S928B“:** telefonų sąraše Android telefonas dabar pats rodomas tuo modelio pavadinimu, kuriuo parduodamas. Programėlė atsineša daugiau nei 12 000 telefonų ir planšečių iš viešo Google įrenginių sąrašo, internete niekas neieškoma.
- **Sprendžiate jūs:** *Programėlės nustatymai → Šio įrenginio pavadinimas* siūlo modelį (rekomenduojama), pavadinimą iš Android nustatymų arba savo paties. Kompiuteryje suteiktas pavadinimas svarbesnis.
- **Jei norite, gamintojas priekyje:** naujas jungiklis „Pixel 8“ paverčia „Google Pixel 8“, o „iPhone 17 Pro“ – „Apple iPhone 17 Pro“. Jis yra ir sistemoje Android, ir iPhone, iš pradžių išjungtas.
- **Nereikia sieti iš naujo:** jau susieti telefonai modelį praneša, kai kitą kartą pasiekia kompiuterį. Nuo šiol jie praneša ir naują pavadinimą ar naują Android versiją.
- **iPhone: gamintojo jungiklis matomoje vietoje:** „Prieš modelį rodyti gamintoją“ dabar yra tiesiai *Programėlės nustatymuose*, ne tik už „Šio įrenginio pavadinimas“. Kai telefonas vadinamas savo vardu, jungiklis pasako, kad šiuo metu nieko nekeičia. Android tai irgi pasako. (2.9.3)

## Žinutės tarp kompiuterio ir telefonų, visiškai užšifruotos (2.5.8)

- **Rašykite vieni kitiems:** naujas puslapis *Žinutės* siunčia žinutes iš kompiuterio į telefoną ir atgal. Kai telefonų keli, yra pavienių pokalbių ir grupių, taip pat iš telefono į telefoną. Namuose per Wi-Fi, kitur per jūsų pačių Cloudflare pašto dėžutę.
- **Šifruojama nuo galo iki galo:** siunčiantis įrenginys užantspauduoja kiekvieną žinutę, ir atverti ją gali tik gaunantieji. Jos negali perskaityti nei Cloudflare, nei, tarp dviejų telefonų, viduryje esantis kompiuteris. Seni raktai reguliariai išmetami, o atsietas telefonas naujų žinučių negauna.
- **Visiškai slapta:** uždenkite žinutes, kol jų niekas nebakstelėjo, leiskite joms susinaikinti perskaičius, palyginkite 60 skaitmenų saugumo numerį arba viską sunaikinkite vienu mygtuku.
- **Sprendžiate jūs:** ką išduoda pranešimas, ar kiti mato, kad ką nors perskaitėte, kiek laiko lieka žinutės ir kaip dažnai keičiasi raktai. Programoje skiltis „Kas apsaugota“ sako, kas saugu, o kas ne.

**Kas apsaugota**

- Kiekviena žinutė užantspauduojama siunčiančiame įrenginyje ir atsidaro tik gaunančiuosiuose (HPKE su X25519 ir AES-256, pasirašyta Ed25519). Jos negali perskaityti nei Cloudflare, nei, tarp dviejų telefonų, viduryje esantis kompiuteris.
- Kompiuteris mato, kas kam ir kada rašo ir maždaug kiek. Cloudflare mato tik tai, kad kažkas praeina pro šalį.
- Laiškų raktai reguliariai keičiami ir išmetami. To, ką kas nors įrašys šiandien, po kelių savaičių atidaryti nebegalės, net su pavogtu įrenginiu.
- Neapsaugota: atrakintas ar užkrėstas įrenginys, ekrano nuotraukos, kas nors, žiūrintis per petį. Kol nepalyginate saugos numerio, pirmuoju raktu tenka pasitikėti. Ateities kvantiniai kompiuteriai įrašytus laiškus galėtų atidaryti.
- Kai visuose įrenginiuose nustatymai vienodi, dalyvaujantys įrenginiai praneša vieni kitiems savo nustatymus, užantspauduotus kaip kiekviena žinutė. Niekas nedalyvauja be sutikimo pačiame įrenginyje. Dalyvaujantis gali keisti nustatymus ir kitiems, pavyzdžiui, kada trinamos senos žinutės.
- Šios žinučių programos netikrino joks nepriklausomas ekspertas. Tikriems raketų paleidimo kodams ir toliau naudokite raudonąjį telefoną.

**Žinutės: vienodi nustatymai visuose įrenginiuose (2.9.5)**

- **Vienas jungiklis, ir visi įrenginiai sutaria:** žinučių nustatymuose įjunkite „Vienodi nustatymai visuose įrenginiuose“. Ką nors pakeitus viename įrenginyje, pavyzdžiui, kiek laiko lieka žinutės, tai pasikeičia kompiuteryje ir kiekviename dalyvaujančiame telefone, tiek pokalbiuose dviese, tiek grupėse.
- **Paklausiama kartą, daugiau niekada:** kiekvienas kitas įrenginys klausimą parodo vieną kartą, ir kol nesutinkate, ten niekas nesikeičia. Paskui viskas vyksta savaime, taip pat ne namuose. Išjungtas įrenginys pasiveja, kai kitą kartą prisijungia.
- **Ir grupės:** pervadinti grupę ir keisti jos narius galite iš kiekvieno dalyvaujančio įrenginio, ne tik iš to, kuris ją sukūrė.
- **Kas bendrinama, sprendžiate jūs:** skiltyje „Kuo šis įrenginys dalijasi su kitais“ kiekvienas įrenginys gali atskirus nustatymus pasilikti sau arba bet kada vėl pasitraukti. Nustatymai keliauja užantspauduoti kaip kiekviena žinutė. Šios versijos reikia visuose įrenginiuose.

**Vienodi nustatymai visuose įrenginiuose, ne tik žinutėse (2.9.7)**

- **Vienas pakeitimas galioja visur:** „Vienodi nustatymai visuose įrenginiuose“ dabar turi savo puslapį kompiuterio ir telefonų nustatymuose. Be žinučių programos, tai apima, apie ką jums pranešama, žurnalą, pingą, pakeitimų sąrašą, naujinimus, kelią iki kompiuterio ir kita. Kompiuteris prisijungia su nustatymais, kuriuos turi bendrus su telefonais.
- **Kas lieka kiekviename įrenginyje:** dizainas, spalvos, tekstų dydžiai, prisijungimai, raktai ir aplankai niekada nebendrinami. Skiltyje „Dalijamasi iš kitų nustatymų“ kiekvienas įrenginys gali praleisti ir ištisas temas.
- **Jau įjungta?** Tada kiekvienas įrenginys dar kartą paklaus, ar prisidės ir kiti nustatymai. Kol nesutinkate, bendrinama tik žinučių programa. Šios versijos reikia visuose įrenginiuose.

## iPhone programėlė su Liquid Glass (1.4.2)

- Nuo 1.4.2 iPhone programėlė yra tikra (SwiftUI). Sistemoje **iOS 26** ji piešiama Apple *Liquid Glass*, iOS 17–18 – matiniu stiklu. `…-iOS-unsigned.ipa` diekite su Sideloadly kaip anksčiau – susieti kompiuteriai lieka.
- **Nustatymai → Dizainas** parenka išvaizdą (automatiškai, Liquid Glass, matinis stiklas, vientisos kortelės), skaidrų ar paprastą stiklą, akcento spalvą, foną (pašvaistė, perėjimas, žaidimo viršelis, vienspalvis), tamsų ar šviesų vaizdą ir vibraciją. **Išplėstiniai** išskleidžia kampų spindulį, tarpus, susiliejimą, kortelių ir būsenos juostas (iOS 26), viršelius, žiedą ar juostą, atnaujinimo intervalą, žurnalo dydį, *prieš sustabdant paklausti*. Rekomenduojamos reikšmės pažymėtos.
- Programėlės piktograma prisitaiko prie pradžios ekrano: šviesi, tamsi, tonuota, o sistemoje iOS 26 – skaidraus ar tonuoto stiklo. Senesni nei iOS 17 iPhone gali naudoti klasikinę Flutter versiją (`…-iOS-Flutter-classic.ipa` v2.4.9 visų failų ZIP archyve, paskutinė).

## iPhone programėlė su visomis smulkmenomis ir nauju dizainu (2.0.5)

- **Kiekviena kortelė atsidaro:** žaidimo laikas, pasiekimai, nemokami paketai, biblioteka, bendros valandos, įspėjamoji viela ir Steam renginiai dabar turi savo puslapius. Taip pat ir kiekvienas žaidimas, su kaina, perėjimo laiku, ProtonDB ir pasiekimais. Slapti lieka uždengti, kol jų nebakstelite. Android programėlė turi tuos pačius puslapius.
- **Nauja išvaizda iOS 27:** viršeliai nuo apačios prisipildo spalvos, kol pasiekiamas tikslas, dideli skaičiai iškart pasako, kas vyksta, o kortelės ir mygtukai yra Liquid Glass. Senesni iPhone nuo iOS 17 gauna matinį stiklą.
- **Ir už programėlės ribų:** Live Activity užrakto ekrane ir Dynamic Island, valdikliai, jungikliai valdymo centre, Siri ir Shortcuts bei vibracija. Viską galima išjungti ar pritaikyti nustatymuose.
- **Sąžininga pastaba:** įdiegus su Sideloadly, valdikliai vietoj skaičių tikriausiai rodys tik užuominą, nes nepasirašytam failui trūksta Apple leidimo bendram aplankui. Kol kas priedai veikė tik Apple simuliatoriuje, ne tikrame iPhone.

## iPhone programėlė: pavadinimas, demonstracija ir AltStore (2.0.6)

- **Naujas pavadinimas iPhone:** programėlė dabar vadinasi *Idle Remote*. Tai nėra oficialus Valve produktas. Kompiuterio programa ir Android programėlė savo pavadinimus išlaiko, o susieti kompiuteriai lieka.
- **Išbandykite be kompiuterio:** *Išbandyti demonstraciją* pradžios ekrane arba skiltyje *Apie* atidaro kiekvieną puslapį su išgalvotu kompiuteriu ir išgalvotais žaidimais. Juosta tai pasako, į Steam niekas nekeliauja, o viena sekundė skaičiuojama kaip minutė.
- **TestFlight ir AltStore PAL paruošti, bet dar neatidaryti.** Jiems reikia mokamos Apple paskyros ir Apple patikros kiekvienai versijai. Iki tol diekite su Sideloadly kaip anksčiau. AltStore PAL veikia tik ES, Japonijoje ir Brazilijoje.

## Pranešimai tiesiai iš telefono programėlės (2.3.7)

- **Android: iškart, be antros programėlės:** telefono programėlė palaiko savo ryšį su kompiuteriu, namuose tiesiogiai, o kitur per jūsų pačių pašto dėžutę. Android dėl to rodo mažą tylų pranešimą, kurį galite paslėpti. Apie ką pranešama, pasirenkate jūs.
- **iPhone: paruošta, bet nebaigta:** tikriems tiesioginiams pranešimams reikia mokamos Apple kūrėjo paskyros ir rakto jūsų pačių Cloudflare pašto dėžutėje. Iki tol, kada programėlė gali pažiūrėti, sprendžia iOS, todėl pranešimas gali vėluoti.
- **Bandymo mygtukas:** kompiuteryje ir telefono programėlėje. Programėlė ntfy lieka kaip kitas kelias, bet nebėra būtina.
- **Jei naudojate pašto dėžutę:** kompiuteryje nustatykite ją dar kartą, ir pranešimai iškart ateis ir ne namuose. Telefonai lieka susieti.

**Telefono programėlė praneša apie naujas versijas (4.0.2)**

- **Telefonas praneša, kai išeina nauja versija:** pranešime nurodoma versija ir viena eilute pasakoma, kas nauja, programėlės kalba. Bakstelėjus atidaromas pakeitimų sąrašas.
- **Jokio naujo potvynio:** apie pirmą versiją pranešama iškart, o viskas, kas pasirodo per šešias valandas, ateina kartu viename pranešime. Galima ir kartą per dieną, ir kiekvieną atskirai, arba visai ne.
- **Android ir iPhone:** tai moka abi programėlės. Be Apple tiesioginių pranešimų iOS sprendžia, kada iPhone gali pasižiūrėti, todėl ten pranešimas gali vėluoti kelias valandas. Programėlė tai pasako šalia jungiklio.
- **Versiją randa jūsų kompiuteris:** kompiuterio programa ją perduoda, kai tik failai paruošti, net jei ką tik pati atsinaujino. Tam turi būti įjungta jos pačios naujinimų paieška.

**Pranešimai: viena žinutė vietoj 29 ir tvarkingesni nustatymai (2.9.6)**

- **Vienas pranešimas vietoj 29:** nauji nemokami paketai ir baigti žaidimai surenkami ir ateina kartu, pavyzdžiui, „Atsirado 29 nauji nemokami paketai 💸“, o po tuo – pirmieji pavadinimai. Paketai, kuriuos programa prideda pati, vos jiems pasirodžius, dabar irgi skaičiuojami.
- **Pirma kas, paskui kada:** telefono programėlės pranešimų puslapis dabar iš eilės klausia, apie ką norite žinoti ir kada: kai tik nurimsta, kas nustatytą laiką, kartą per dieną ar iškart. „Kada“ galioja visiems šio kompiuterio telefonams ir keičiama tiek telefone, tiek kompiuteryje.
- **Šlamšto mėgėjams:** kiekvienas paketas atskiru pranešimu niekur nedingo, tai „Iškart, kiekvieną atskirai (daug pranešimų)“. Tik tai nebėra pradinis nustatymas.
- **ntfy persikėlė į galą:** papildoma programėlė suskleista ir geriau paaiškinta. Sistemoje Android jos nereikia niekam, telefono programėlė praneša pati. Ji padeda tik iPhone, jei pranešimai turi ateiti iškart.

## Pranešimai į telefoną (1.8.8)

Pasiekia telefoną net tada, kai telefono programėlė uždaryta arba esate ne namie. Pranešimus rodo nemokama programėlė ntfy. Jie eina per jos serverį, kuris gali juos skaityti ir mato šio kompiuterio interneto adresą.

1. Telefone įdiekite nemokamą programėlę ntfy (App Store arba Google Play).
2. Bakstelėkite ten + ir įveskite žemiau esantį kanalo pavadinimą.
3. Siųsti bandomąjį.

- **Kaip tai veikia:** su Sideloadly įdiegtoms programėlėms Apple tiesioginių pranešimų neleidžia, todėl juos priima nemokama programėlė *ntfy* (iPhone ir Android). Įjunkite, vieną kartą įrašykite privatų kanalą programėlėje ntfy, išsiųskite bandomąjį.
- **Pavojaus signalas, kai kompiuteris nutyla:** jei kompiuteris užstringa, dingsta elektra ar internetas, telefonas suskamba po 30 minučių (galima keisti). Signalas guli paruoštas serveryje, o kompiuteris, kol gyvas, jį vis atideda.
- **Ir iš telefono:** telefono programėlėse yra nauja skiltis, kuri įjungia tiesioginius pranešimus, rodo bei nukopijuoja kanalą ir išsiunčia bandomąjį.
- **Sprendžiate jūs:** iš pradžių išjungta, nes pranešimai eina per ntfy serverį. Apie ką pranešama, tylos valandas, surinkimą, svarbą, dienos ribą, savo serverį ir kita galima nustatyti, taip pat ir serverio režime be lango.
- ntfy.sh leidžia ribotą pranešimų skaičių vienam interneto adresui per dieną. Naudodami VPN juo dalijatės su nepažįstamaisiais. Su nemokama ntfy paskyra ir jos prieigos raktu turite savo normą.

## Labo ryto ataskaita (1.9.6)

Trumpa žinutė kas rytą: kiek valandų prisidėjo nuo paskutinės ataskaitos, nauji nemokami žaidimai, pasiekimai ir klaidos. Tai, kas į telefoną eina per svetimą pranešimų serverį, turi tik skaičius, nebent ten leidžiate žaidimų pavadinimus.

- **Kiekvieną rytą telefone:** kiek valandų prisidėjo nuo paskutinės ataskaitos ir kuriems žaidimams, nauji nemokami žaidimai, pasiekimai, klaidos ir kas veikia dabar. Ataskaita ateina į telefono programėlę, o jei įjungti pranešimai į telefoną, ir per ntfy.
- **Niekas neskaičiuojama du kartus:** programa įsimena jūsų bibliotekos vaizdą ir kitą rytą jį palygina. Sustabdymai, pauzės ir naujinimai tarp jų nieko nekeičia.
- **Iš namų iškeliauja mažai:** tai, kas eina per ntfy serverį, yra tik skaičiai. Žaidimų pavadinimai ten keliauja tik jums patiems tai įjungus.
- **Sprendžiate jūs:** laikas ir dienos, kas joje yra, kiek pavadinimų, kaip vėlai ji dar gali ateiti, jei kompiuteris buvo išjungtas, ir jokio pranešimo, kai nieko neįvyko. Mygtukas ataskaitą parodo bet kada.

## Steam prisijungimas telefonu (2.0.3)

Kai „Nemokamiems paketams“ reikia naujo prisijungimo, jį pradeda vienas bakstelėjimas telefono programėlėje. Kompiuteris parodo QR kodą, jūs jį nuskaitote oficialia Steam programėle ir ten patvirtinate. Per šią programą nekeliauja joks slaptažodis. Reikia užšifruoto valdymo telefonu.

- **Pradėkite telefone, nuskenuokite prie kompiuterio:** pasibaigus Steam prisijungimui, telefono programėlė rodo, kuris kompiuteris klausia. Vienas bakstelėjimas, ir tas kompiuteris parodo QR kodą, jūs jį nuskenuojate bei patvirtinate oficialioje Steam programėlėje, o nemokami paketai tęsia nuo ten, kur sustojo.
- **Jūsų slaptažodis lieka Steam:** per šią programą jis niekada nekeliauja. Nuoroda eina tik užšifruotu ryšiu į jūsų telefoną, niekada per ntfy ir niekada į žurnalą. Tvirtinkite tik tada, kai ką tik bakstelėjote patys.
- **Pratęsia save pats:** patvirtintą prisijungimą kompiuteris laiko užšifruotą AES-256 ir pratęsia be naršyklės. Tai galite išjungti, taip pat nustatyti pranešimą telefonui, laukimo laiką ir pavadinimą, kurį rodo Steam.
- **Sąžininga pastaba:** nuorodos prašymas iš Steam išbandytas iš tikrųjų. Viskas po patvirtinimo kol kas išbandyta tik su imituota Steam.

## Steam Deck (1.9.2)

[Decky Loader](https://decky.xyz/) įskiepis rodo idlinimo būseną žaidimų režimu. Deck tik žiūri ir duoda komandas; pats idlinimas vis tiek vyksta kompiuteryje.

1. **Decky:** jei dar neturite, darbalaukio režimu įdiekite Decky Loader.
2. **Įskiepio atsisiuntimas:** vis dar darbalaukio režimu atsisiųskite `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` iš leidimo. Neišpakuokite.
3. **Diegimas:** grįžę į žaidimų režimą, paspauskite mygtuką **…** → Decky (kištuko piktograma) → krumpliaratis. Skiltyje *General* įjunkite *Developer mode*, tada pasirinkite *Developer → Install Plugin from ZIP File → Browse*.
4. **Susiejimas:** kompiuteryje įjunkite valdymą telefonu. Įskiepyje pasirinkite *Ieškoti namų tinkle* arba įveskite adresą, palyginkite atspaudą su rodomu kompiuteryje ir įveskite 8 ženklų kodą.

- **Rodo:** žaidimo laiką, pasiekimus ir nemokamus paketus su pažanga bei likusiu laiku, dabar veikiančius žaidimus ir kodėl kas nors pristabdyta. Taškas ant piktogramos tai parodo iš pirmo žvilgsnio: žalias = veikia, geltonas = laukia, pilkas = išjungta, raudonas = kompiuteris nepasiekiamas.
- **Pranešimai:** tikslas pasiektas, viskas baigta, paketai pridėti, sustabdyta; daugiau – skiltyje *Nustatymai*, kitos parinktys – *Išplėstiniai*.
- **Saugumas:** tas pats šifravimas, sertifikato patikra ir vienkartiniai kodai kaip telefono programėlėje. Susiejimas laikomas Deck faile, kurį skaityti gali tik Deck naudotojas; pats failas neužšifruotas. *Naujas kodas* ar naujas slaptažodis kompiuteryje pamestą Deck užrakina lauke.
- **Naujinimai:** iš ZIP failo įdiegtų įskiepių Decky pats neatnaujina. Naują ZIP įdiekite taip pat; susiejimas lieka.
- **Sąžininga pastaba:** kol kas išbandyta be tikro Steam Deck. Staigmenų labiausiai tikėtina dėl valdiklio žymeklio, ekrano klaviatūros ir miego režimo.

## Ne namuose

### Valdymas telefonu ne namuose (be VPN) (2.1.6)

Pasiekite šį kompiuterį iš bet kur. Telefonas ir kompiuteris susitinka prie pašto dėžutės jūsų pačių nemokamoje Cloudflare paskyroje. Cloudflare tik nešioja užantspauduotus laiškus: jie užšifruoti, o raktą turi tik šis kompiuteris ir jūsų susieti telefonai.

1. Susikurkite nemokamą Cloudflare paskyrą (arba naudokite turimą).
2. Atidaryti prieigos rakto puslapį. Viskas jau užpildyta: „Continue to summary“, tada „Create Token“, ir nukopijuokite jį.
3. Įklijuokite čia ir nustatykite. Programa prieigos raktą panaudoja vieną kartą ir jo nepasilieka.
4. Tada susiekite telefoną QR kodu. Pakanka vieno karto – ir namams, ir kitur.

- **Pasiekite kompiuterį iš bet kur:** telefonas ir kompiuteris susitinka prie mažos pašto dėžutės jūsų pačių nemokamoje Cloudflare paskyroje. Vieną kartą keliais spustelėjimais nustatykite ją nustatymuose, grupėje „Valdymas telefonu“. Telefono programėlės kelią sužino pačios, kai kitą kartą jas atidarote namuose, be naujo QR kodo. Namuose jos su kompiuteriu ir toliau kalbasi tiesiogiai.
- **Niekas neskaito per petį:** kiekviena žinutė užantspauduojama AES-256, prieš palikdama kompiuterį ar telefoną. Cloudflare tik nešioja užklijuotus vokus. Jūsų maršruto parinktuve neatidaromas joks prievadas, o ar telefonas ne namuose gali valdyti, prisijungti prie Steam ir matyti žurnalą, ar tik žiūrėti, sprendžiate jūs.
- **Išbandyta su tikru iPhone:** kelias per Cloudflare veikia mobiliajame ryšyje, net kai kompiuteris ir telefonas yra kiekvienas savo VPN (Proton VPN). VPN gali likti įjungtas abiejuose įrenginiuose.
- **Viena kortelė vietoj dviejų:** Wi-Fi namuose ir Cloudflare kitur dabar stovi kartu, su paprastesniais paaiškinimais. Nustačius pašto dėžutę, jos nustatymo žingsniai dingsta.
- **Adresas lieka:** QR kode esantis adresas įsimenamas. Kitas naudojamas tik jums patvirtinus. Jau susietų telefonų tai neliečia.
- **Kuriuo keliu jis eina?** Kortelė rodo, ar jūsų telefonas dabar prijungtas per Wi-Fi, Tailscale ar Cloudflare, arba kada jis ten buvo paskutinį kartą. Visuose trijuose kompiuterio languose.
- Paprastai palikite, kaip yra. Kito adreso reikia tik Tailscale ar antram tinklui, ir prieš keisdama programa paklausia. Cloudflare šiame sąraše nėra, nes tą kelią telefonas randa pats. (2.2.3)

### Telefono susiejimas iš bet kur (2.7.2)

- **Namų tinklo nereikia:** *Nustatymai → Valdymas telefonu → Namuose ir kitur* rodo QR kodą. Nuskenuokite jį telefono programėle per mobiliuosius duomenis, kitame Wi-Fi ar įjungę VPN. Iki šiol telefonas bent kartą turėjo būti tame pačiame Wi-Fi.
- **Kvietimas, o ne visraktis:** QR kodas įleidžia vieną telefoną, galioja 10 minučių ir daugiau nieko negali. Abu skaičius galima nustatyti. Bendro susiejimo kodo jame nėra. Telefonas iškart gauna savo raktą, todėl jam galite suteikti teises ir jį atsieti kaip bet kurį kitą.
- **VPN vadinamas vardu:** kai kompiuteris neatsako, o VPN įjungtas, telefono programėlė dabar tai pasako ir nurodo, kas padeda, o ne tik „nepasiekiama“.
- **Ko reikia:** pašto dėžutės jūsų pačių Cloudflare paskyroje. Kompiuteris pasako, jei jūsiškė per sena ir ją reikia nustatyti dar kartą.

### Telefonas gali įleisti kitą telefoną (2.8.8)

- **Niekam nereikia būti prie kompiuterio:** administratoriaus telefonas rodo QR kodą skiltyje *Tvarkyti telefonus → Susieti dar vieną telefoną*. Kitas telefonas jį nuskaito, arba siunčiate jį kaip nuorodą. Veikia iš bet kur, per jūsų pačių Cloudflare pašto dėžutę.
- **Ką naujasis gali, sprendžiate jūs:** tik žiūrėti ar valdyti, kiek QR kodas galioja ir kiek telefonų įleidžia. Administratoriumi jis niekada nepadaro; tai padarote paskui sąraše. Jei kviečiantis telefonas netenka administratoriaus teisių, jo QR kodas iškart nebegalioja.
- **Ko reikia:** šios versijos kompiuteryje ir administratoriaus telefone bei pašto dėžutės. Naujam telefonui reikia 2.7.2 arba vėlesnės versijos.

### Telefonų sąrašas: ar senas Android saugos naujinimas? (2.9.4)

- **Tikrasis Android telefono amžius:** Pixel visada sako tik „Android 17“, net po didelių naujinimų. Kompiuterio susietų telefonų sąrašas dabar rodo ir saugos naujinimo datą. Telefono programėlė ją siunčia tik į jūsų kompiuterį ir vėl po kiekvieno naujinimo.
- **Atsilikę telefonai krinta į akis:** jei naujinimas senesnis nei 90 dienų, šalia atsiranda ⚠. Dienų skaičių galite nustatyti („Pažymėti saugos naujinimus, senesnius nei tiek dienų“) arba datą išjungti („Rodyti Android telefonų saugos naujinimo datą“), abu skiltyje *Valdymas telefonu → Išplėstiniai*. Šios versijos reikia ir programėlei telefone.

### Kitas kelias: Tailscale (VPN)

Kompiuteryje ir telefone įdiekite [Tailscale](https://tailscale.com/) ir naudokite *Tailscale* pažymėtą adresą (100.x.x.x). Neatidarykite prievado maršrutizatoriuje.

**Proton VPN ir panašūs čia nepadeda:** jie veda jūsų telefoną į internetą, o ne prie jūsų įrenginių, be to, Android vienu metu leidžia tik vieną VPN. Tailscale (asmeniniam naudojimui nemokama) sujungia jūsų įrenginius tiesiogiai ir šifruotai.

Kūrėjams: API aprašyta čia: [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Maža šventė, kai bendras žaidimo laikas pasiekia tikslą, kompiuteryje ir telefone (3.0.7)

- **20 000 valandų būna tik kartą:** kai jūsų bendras žaidimo laikas pasiekia tikslą, kompiuteris ir telefono programėlė tai pasako. Kiekvienas tikslas švenčiamas lygiai vieną kartą, net ir paleidus iš naujo. Jei jį pasiekėte ne seniau kaip 7 dienos iki šio naujinimo, šventė įvyksta pavėluotai.
- **Ji nesipainioja po kojomis:** mažas pranešimas su mygtuku „Rodyti paveikslėlį“, ir tiek. Jis palaukia, kol žaidžiate patys, o naktį – iki ryto.
- **Paveikslėlis pasidalyti:** jūsų valandos, dienos be pertraukos, data ir žaidimų skaičius, platus, kvadratinis ar stačias. Kompiuteryje jį išsaugote arba nukopijuojate, telefone juo pasidalijate. Iki tol jis lieka jūsų įrenginyje. Visi pasiekti tikslai saugomi skiltyje *Pasiekti tikslai*.
