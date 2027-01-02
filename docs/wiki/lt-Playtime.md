# Žaidimo laikas ⏱

## Žaidimo laikas sudedamas iš blokų atskirame puslapyje (3.1.7)

Planas sudarytas iš blokų, kurie eina vienas po kito. Kiekvienas blokas pasako, kurie žaidimai, kiek laiko ir kokia tvarka.

- **Kurie žaidimai?** Visi žaidimai / Pirkti žaidimai / Nemokami žaidimai
- **Kiek laiko?** Pastoviai: kol kiekvienas žaidimas turės … valandų / Atsitiktinai: kiekvienam žaidimui savo valandos nuo … iki … / Kiekvienam žaidimui … valandų, kad ir kiek turėtų / Kol kaina už valandą bus pakankamai maža / Kaina už valandą, žaidimams be kainos pastoviai / Tiek, kiek trunka užbaigti žaidimą / Tik kelios minutės, kad nė vienas neliktų „niekada nežaistas“ / Kol sustabdysiu
- **O tada?** Kitas blokas tik visiems baigus / Kitas blokas laisvas vietas naudoja iškart

- **Blokai vietoj ilgo nustatymų sąrašo:** kas veikia, kiek laiko ir kokia tvarka, dabar nustatoma pačiame žaidimo laiko puslapyje. Planą sudaro vienas po kito einantys blokai, pavyzdžiui: pirma mokami žaidimai iki 36–384 valandų, paskui kiekvienas nemokamas žaidimas iki 10 valandų. Galite turėti kelis planus ir juos perjungti.
- **Atsitiktinės valandos, kurios atrodo tikros:** kiekvienas žaidimas gauna savo tikslą tarp dviejų jūsų pasirinktų skaičių, nuo 1 minutės iki 1 milijono valandų. Jį ridena mažas neuroninis tinklas, išmokytas iš tikrų žaidimo laikų: dauguma žaidimų lieka arti apatinės ribos, keli tampa mėgstamiausiais. Jis pažįsta ir įprastą 4 623 žaidimų laiką. Viskas yra programoje, internete nieko neklausiama.
- **Nauja tvarka:** pirma didžiausia pažanga, skaičiuojant tikslo procentais.
- **Jūsų nustatymai persikelia patys:** pirmą kartą paleidus jie virsta planu, darančiu tą patį, kas iki šiol. Senasis failas lieka šalia kaip `config.before-plans.json`. Kiekviena Steam paskyra turi savo kauliukus.
- **Android ir iPhone:** tie patys blokai atidaromi iš programėlės žaidimo laiko puslapio.

## Atskirų žaidimų slėpimas kiekviename sąraše (3.2.2)

- **Iš akių:** spustelėkite žaidimą dešiniuoju mygtuku ir pasirinkite „Slėpti žaidimą“. Jis dingsta iš sąrašų, o kelias sekundes jį galima grąžinti vienu spustelėjimu. Eilutė po sąrašu sako, kiek žaidimų paslėpta, ir atidaro puslapį, kuriame slepiate ar rodote daug iškart.
- **Jis veikia toliau:** paslėptas žaidimas vis tiek idlinamas ir skaičiuojamas į sumas. Tuo jis skiriasi nuo išimčių sąrašo, kuris žaidimą sustabdo, bet toliau jį rodo.
- **Renkatės jūs:** slėpti tik kai kuriose vietose (žaidimo laikas ir pasiekimai; statistika, ataskaitos ir įrankiai; išsaugojimai, ekrano kopijos ir Workshop; telefonas, balsas ir DI), rodyti paslėptą žaidimą, kol jis veikia, paslėptų žaidimų visai neliesti arba išimti juos iš sumų. Kiekviena Steam paskyra turi savo paslėptus žaidimus.
- **Android ir iPhone:** bakstelėkite žaidimą, tada „Slėpti žaidimą“. Puslapis *Sąrašai* rodo, kiek jų paslėpta, ir grąžina vieną arba visus.

## Kaip tai veikia

Kiekvienam žaidimui programa paleidžia mažą nematomą pagalbinį procesą. Jis per pačios Steam biblioteką pasako Steam: „aš esu žaidimas 12345“ – Steam rodo žaidimą kaip *veikiantį* ir skaičiuoja žaidimo laiką. Tikras žaidimas niekada nepaleidžiamas, niekas neatsisiunčiama, žaidimas net neturi būti įdiegtas.

Kaip paltas ant kavinės kėdės: vieta laikoma užimta, nors niekas nevalgo.

## Kurie žaidimai veikia?

Eilėje yra visa jūsų biblioteka – pirkti žaidimai, nemokamos licencijos, įdiegtos programos ir įrankiai bei ranka pridėti AppID – **išskyrus**:

- žaidimus, jau pasiekusius **tikslinį žaidimo laiką**,
- žaidimus iš **išimčių sąrašo** (iš pradžių – su apsauga nuo sukčiavimo ir kelių žaidėjų),
- žaidimus, už kuriuos dar galima **susigrąžinti pinigus** (pinigų grąžinimo apsauga, žr. žemiau),
- žaidimus, kuriuos praleidote dešiniuoju mygtuku.

- **Kortelės virš žaidimo laiko sąrašo:** *Visi*, *Atviri*, *Baigti* ir *Praleisti*, kiekviena su žaidimų skaičiumi, kaip ir pasiekimų bei nemokamų paketų dalyse.
- **Visada gyvai:** tikslą pasiekęs žaidimas pats pereina iš *Atviri* į *Baigti*. Pasirinkta tvarka lieka, o žaidimo laikas ir pasiekimai prisimena kiekvienas savo kortelę.

## Tikslas ir ribos

| Nustatymas | Reikšmė |
|---|---|
| Tikslinis žaidimo laikas (`skip_above_hours`) | kiekvienas žaidimas veikia, kol surenka tiek valandų (ir ~6 minutes atsargos), tada sustoja. `0` = be tikslo |
| Valandos vienam žaidimui (`hours_per_game`) | vienos eigos viršutinė riba, `0` = be ribos |
| Žaidimai vienu metu (`max_parallel`) | 1–32, numatyta 30 |
| Tvarka (`playtime_order`) | pirma tie, kuriems liko mažiausiai valandų (numatyta), daugiausiai, pavadinimas A–Z / Z–A, atsitiktinai |
| Tikslo režimas (`target_mode`) | `hours` = vienas pastovus tikslas, `price` = kiekvienam žaidimui, kol jo **kaina už valandą** pasieks tikslą (nuo 0.8.3) |

**Kaina už valandą (0.8.3):** 0,49 € kainavęs žaidimas veikia, kol 0,49 € ÷ valandos suapvalėja iki 0,00 € → 98 val. Viršutinė riba (`price_max_hours`) neleidžia brangiems žaidimams reikalauti tūkstančių valandų. Kainų šaltiniai: įprasta Steam kaina, dabartinė kaina, visų laikų mažiausia kaina (IsThereAnyDeal, su savo nemokamu raktu) arba jūsų pačių kainos (dešinysis mygtukas › *Nustatyti savo kainą…* arba CSV importas).

**Sujungta (1.0.8):** `target_mode` = `combo` žaidimus su kaina idlina iki kainos už valandą tikslo, o viską be kainos (nemokamus žaidimus, programas, įrankius) – iki pastovaus tikslinio žaidimo laiko. Kai tikslinis žaidimo laikas 0, veikia tik žaidimai su kaina.

**Idlinti tiek, kiek žmonėms reikia žaidimui pereiti (1.6.4, `target_mode` = `beat`):** kiekvienas žaidimas veikia, kol surenka laiką, per kurį žmonės jį pereina: istorija, istorija su priedais arba 100 %. Tai tikslina procentai, papildomos valandos bei apatinė ir viršutinė ribos. Laikas imamas iš IGDB, Twitch žaidimų duomenų bazės, su jūsų nemokamu raktu, arba iš jūsų: dešiniuoju mygtuku spustelėkite žaidimą ar importuokite CSV failą. Jūsų laikai visada svarbesni. HowLongToBeat programoms savo laikų skaityti neleidžia, todėl meniu tik atidaro jos paiešką naršyklėje.

**Keitimas gyvai (1.0.8):** visas keturias tikslo rūšis (pastovus žaidimo laikas, be galo, kai abi reikšmės 0, kaina už valandą, sujungta) galima perjungti veikiant žaidimo laikui; programa pirma paklausia, o paskui iš naujo paleidžia tik tuos žaidimus, kurių likęs laikas keičiasi.

## Bendros vietos (žaidimo laikas + pasiekimai) (1.6.6)

Žaidimo laikas užpildo visas vietas. Kai laukia žaidimai su naujais pasiekimais, pristabdoma tiek žaidimo laiko žaidimų, kiek reikia, pasiekimai atrakinami, ir vieta grąžinama. Turi veikti abu režimai.

- **Iš pradžių išjungta, viską galima nustatyti:** vietų skaičių, kuris žaidimas užleidžia vietą (iš pradžių toliausiai nuo tikslo), nuo kiek laukiančių žaidimų, beveik baigtų žaidimų apsaugą, kaip greitai vieta grąžinama, ir atskirą ribą lėtoms atrakinimo eigoms. Keli pasiekimų žaidimai vienu metu pasiskolina tiek pat vietų. Pristabdyti žaidimai tęsia pirmi (`slot_share*` faile `config.json`).
- Jei laukiantis žaidimas pats idlinamas, jis naudoja savo vietą.
- Užimtos visos 32 vietos: jūsų pačių paleistas žaidimas žaidimo laiko neužrašo. Sumažinkite skaičių arba įjunkite pauzę, kol žaidžiate.

### Pasiekimams vietą užleidžia tinkamas žaidimas (2.2.7)

- **Beveik baigtas žaidimas nebelaukia:** kol žaidimo laikas skolina vietas pasiekimams, pauzę dabar visada daro toliausiai nuo tikslo esantis žaidimas. Paleidus iš naujo, pavyzdžiui, dėl naujinimo, žaidimas, kuriam liko kelios minutės, galėjo laukti, o tas, kuriam liko daug valandų, veikė toliau. Dabar jie susikeičia vietomis, o pristabdytas žaidimas tęsia pirmas, kai tik atsilaisvina vieta. Jūsų ranka paleisti žaidimai savo vietą išlaiko.
- **Pradinis nustatymas visiems:** *Toliausiai nuo tikslo* yra pradinis vietą užleidžiančio žaidimo pasirinkimas, taip pat ir įdiegus iš naujo. Jei nustatymuose pasirinkote kitą žaidimą ar kitą tvarką, viskas lieka kaip yra, ir niekas nekeičiama vietomis.

## Grojaraščiai ir tik mokami žaidimai (2.0.8)

Grojaraštyje telpa iki 32 mėgstamiausių. Juos paleidžia vienas mygtukas, ir jie veikia, kol sustabdysite. Steam vienu metu skaičiuoja ne daugiau kaip 32 žaidimus.

- **Grojaraščiai:** sudėkite iki 32 mėgstamų žaidimų į pavadintą sąrašą, paspauskite vieną mygtuką, ir jie veiks, kol sustabdysite. Sąrašų – kiek norite; dešiniuoju mygtuku spustelėję žaidimą pridedate jį į vieną jų.
- **Tik mokami žaidimai:** žaidimo laikui tada imami tik žaidimai, turintys kainą, iš Steam arba jūsų įvestą. Nemokami žaidimai, pavadinimai be kainos ir iš šeimos pasiskolinti žaidimai lieka nuošalyje.
- **Renkatės jūs:** užuot veikęs, kol sustabdysite, sąrašas gali eiti ir iki tam tikro valandų skaičiaus kiekvienam žaidimui. Tvarką, žaidimų skaičių vienu metu ir išimčių sąrašą galima nustatyti kiekvienam sąrašui. Perjungti galite ir žaidimams veikiant.
- **Kas veikia:** *Visa biblioteka* / *Tik mokami žaidimai* / *Grojaraščiai* → *Redaguoti grojaraščius …* → *Paleisti tai dabar*
- **Kiek laiko:**
  - kol sustabdysite
  - kol kiekvienas žaidimas turės X val.
  - X val. žaidimui, tada sustoti
  - tikslas iš nustatymų
- **Leisti ir žaidimus iš išimčių sąrašo:** Atsargiai: tame sąraše yra internetiniai žaidimai su apsauga nuo sukčiavimo, pvz., Counter-Strike 2. Jie lieka nuošalyje, nebent norite kitaip.

## Nemokami ir mokami žaidimai idlinami vieni po kitų, pirmą sąrašą renkatės patys (3.0.3)

- **Dvi lentelės viena virš kitos:** skiltyje „Kas veikia“ dabar yra „Pirmiausia nemokami žaidimai, tada mokami“ ir „Pirmiausia mokami žaidimai, tada nemokami“. Kiekviena rūšis turi savo lentelę, jos niekada nemaišomos. Apatinė prasideda tik tada, kai viršutinė baigta. Jūsų pasirinkta tvarka, pavyzdžiui, pirma arčiausiai tikslo, galioja kiekvienos lentelės viduje.
- **Tik viena rūšis:** nauja yra „Tik nemokami žaidimai“, šalia „Tik mokami žaidimai“.
- **Kiekvieną žaidimą pažaisti kelias minutes:** joks žaidimas nelieka „Niekada nežaista“. Kiekvienas veikia, kol surenka 5 minutes, tada pasileidžia kitas. Minutes (nuo 1 iki 600) nustatote patys skiltyje Nustatymai → Žaidimo laikas, ir tai veikia vien nemokamiems ar vien mokamiems žaidimams arba vienai rūšiai po kitos.
- **Iškart tas sąrašas, kurio norite:** Nustatymai → Bendra → „Pirmas rodinio sąrašas“ nusprendžia, kuri kortelė pasirinkta, kai pereinate į žaidimo laiką, pasiekimus ar nemokamus paketus. Iš pradžių tai „Visi“; pasirinkite „Atviri“, ir daugiau niekada nereikės perjungti. Kiekvienas rodinys gali būti kitoks, o telefono programėlė seka paskui.
- **Savos taisyklės:** pasirinkite, kur priklauso žaidimai be kainos ir iš šeimos pasiskolinti žaidimai, ir ar apatinė lentelė gali užimti viršutinės paliktas laisvas vietas. Liniją tarp lentelių galima tempti.

## Ką šiandien žaisti? (2.8.0)

Kauliukas ką nors parenka iš jūsų bibliotekos, kad bent kartą pažaistumėte, o ne tik idlintumėte. Kas gali iškristi, sprendžiate jūs.

- **Sprendžia kauliukas:** naujas mygtukas žaidimo laiko puslapyje atsitiktinai ištraukia nuo vieno iki šešių žaidimų ir parodo paveikslėlį, jūsų valandas, perėjimo laiką ir apžvalgas. Iš ten žaidžiate ar diegiate, atidarote parduotuvės puslapį, idlinate žaidimą arba dedate jį į grojaraštį. „Daugiau niekada“ žaidimą pašalina visam laikui.
- **Skaičiuojamas tik tikras žaidimas:** laikas, kurį ši programa idlino, atimamas. Todėl žaidimas su 100 idlintų valandų, kurio niekada nematėte, vis tiek laikomas „niekada tikrai nežaistu“.
- **Kauliuką užtaisote jūs:** nauji, pradėti ar pamiršti žaidimai, vienam ar kartu, žanras, perėjimo laikas, apžvalgos, įdiegta ar ne. Skiltyje „Išplėstiniai“ yra tai, kas iškrenta dažniau, kiek laiko pasiūlymas nekartojamas, ir savos sąlygos kaip kolekcijų taisyklėse.
- **Verta žinoti:** perėjimo laikams reikia jūsų pačių nemokamo IGDB rakto. Žaidimai, kurių duomenų trūksta, dalyvauja tik paprašius. Atimti galima tik šios programos užrašytą idlinimą, ne kitų įrankių.

## Susinaikinimo režimas (2.6.6)

- **Visa biblioteka vienu metu, iš tikrųjų:** *Žaidimo laikas → Kas veikia → Susinaikinimo režimas* arba raudonas mygtukas pirmame telefono programėlės puslapyje. Ugniai raudonas įspėjimas rodo, kiek žaidimų tai būtų jums, o „Paleisti“ lieka užrakinta bent 120 sekundžių, ir kompiuteryje, ir telefone. Laiką matuoja pats kompiuteris.
- **Žurnalas, kuris pergyvena avariją:** kiekviena eilutė keliauja tiesiai į diską: kiekvienas pasileidžiantis žaidimas ir kas sekundę atmintis, procesorius bei rodyklės. Po avarijos programa parodo, kiek jūsų kompiuteris išgyveno, kiek žaidimų veikė ir kuris buvo paskutinis.
- **Apsauginis tinklas:** prieš pradėdama programa nukopijuoja nustatymus, sąrašus ir duomenų bazes. „Sustabdyti viską“ veikia visada, ir iš telefono. Po avarijos, paleidimo iš naujo ar naujinimo režimas niekada pats neprasideda ir nesitęsia, ir jis neatrakina jokių pasiekimų.
- Tai ne simuliacija. Žaidimo laikas galbūt bus įrašytas, bet kompiuteris gali pakibti arba užlūžti su mėlynu ekranu. PRIEŠ pradėdami viską išsaugokite ir uždarykite visas kitas programas. Žinoma, kad Steam skaičiuoja 32 žaidimus vienu metu. Ar skaičiuoja daugiau, neįrodyta. Žaidimai, kuriuos įtraukėte į išimtis, pasiskolinote arba dar galite grąžinti, lieka nuošalyje.

### Susinaikinimo režimas: įdiegti žaidimai iš tikrųjų, ir joks telefonas negali jo paleisti (3.0.2)

- **Dabar ir iš tikrųjų:** skiltyje „Susinaikinimo rūšis“ pasirenkate, kas pasileidžia: „Idlina visa biblioteka“ (kaip iki šiol), „Visi įdiegti žaidimai iš tikrųjų“ arba „Abu: įdiegti iš tikrųjų, likę idlina“. Tikri žaidimai atsidaro su langais, grafika ir garsu. Sustabdant jie uždaromi, prireikus jėga: neišsaugota eiga prarandama.
- **Joks telefonas negali jo paleisti, net administratoriaus:** taip yra iš pradžių. Vietoj raudono įspėjimo telefonas rodo žalią puslapį: „Uf, pasisekė! Šio režimo iš toli paleisti negalima. Jūsų kompiuteris gyvens toliau.“ Leisti tai gali tik kompiuteris, parinktimi „Telefonai gali paleisti šį režimą“. Sustabdyti galima visada.
- **Jei leidžiate, įspėja abu:** raudonas įspėjimas telefone liko toks pats. Jį rodo ir kompiuteris, su telefono pavadinimu, laikmačiu ir mygtuku „Nukenksminti“.
- „Iš tikrųjų“ reiškia: Steam paleidžia žaidimą taip, lyg būtumėte spustelėję „Žaisti“. Programos, įrankiai ir žaidimai, kuriems dar reikia naujinimo, lieka nuošalyje, kaip ir viskas, ką sulaiko apsaugos. Žaidimus, veikiančius per kitą paleidyklę, gali tekti uždaryti patiems.

## 33-iąjį žaidimą paleidžiate patys (1.9.9)

- **33-iąjį žaidimą paleidžiate patys:** Steam skaičiuoja daugiausia 32 žaidimus vienu metu. Jei idlinimas užima juos visus, o jūs paleidžiate dar vieną, dabar tai pasako Windows pranešimas, telefono programėlė ir žurnalas, nes kaip tik jūsų žaidimas gali negauti žaidimo laiko.
- **Užleisti vietą (nebūtina):** jei norite, toliausiai nuo tikslo esantis idlinamas žaidimas pasitraukia. Jis išlaiko savo valandas ir tęsia, kai tik uždarote savo žaidimą. Kuris žaidimas pasitraukia, nuo kiek žaidimų, kaip greitai ir kaip dažnai jums pranešama: viską galima nustatyti.
- Steam vienu metu skaičiuoja ne daugiau kaip 32 žaidimus, todėl jūsų žaidimas gali negauti žaidimo laiko. Veikiant žaidimui per visą ekraną, Windows pranešimus gali sulaikyti; tada juos rasite pranešimų centre.
- Įjungta „Pristabdyti, kol žaidžiu pats“: tada vis tiek pristabdomi visi idlinami žaidimai.

### Lieka 32 žaidimai, kai vieną paleidžiate patys (2.1.7)

- **Vieta atsiranda pati:** jei paleidžiate žaidimą, kai visos 32 vietos užimtos, toliausiai nuo tikslo esantis idlinamas žaidimas dabar pasitraukia pats, paprastai per kelias sekundes. Jūsų žaidimas ir idlinami žaidimai kartu vėl sudaro 32, ir sąrašas tai rodo. Uždarius jūsų žaidimą, idlinamas žaidimas tęsia su savo valandomis. Jei įjungta „Pristabdyti, kol žaidžiu pats“, kaip ir anksčiau pristabdomi visi idlinami žaidimai.
- **Jūsų nustatymai keliauja kartu:** iki šiol programa jums tik pranešdavo, nebent buvote tai pakeitę. Pirmą kartą paleidus, kiekvienas diegimas vieną kartą perjungiamas į vietos užleidimą. Jei jums užtenka pranešimo, nustatymuose pasirinkite *Tik pranešti*; tas pasirinkimas lieka.
- **Nebėra 33 po naujinimo:** paleidus iš naujo dėl naujinimo, žaidimo laikas dar veikiančio pasiekimų žaidimo vietą atiduodavo kitam žaidimui, todėl kurį laiką veikdavo 33. Per naujinimą toliau veikiantys žaidimai dabar savo vietas išlaiko.

## Žaidimai iš Steam šeimos (1.6.9)

- **Matykite, kieno tai žaidimas:** žaidimai, kuriuos jums skolina Steam šeima, dabar yra bibliotekoje su savininku. Lentelė rodo, kas kiek turi, dalijasi ir skolinasi bei kurių jūsų žaidimų šeima negali žaisti ir kodėl.
- **Pasiskolintų žaidimų idlinimas iš pradžių išjungtas:** veikiantis pasiskolintas žaidimas šeimoje užima egzempliorių. Įjungus programa neliečia žaidimų, kuriuos kiti žaidė per paskutines 14 dienų, nebent egzempliorius laisvas. Dienas, egzempliorius, žaidimų skaičių vienu metu ir praleidžiamus narius galima nustatyti, o pasiekimai turi atskirą jungiklį (`family_*` faile `config.json`).
- **Pasikeitęs elgesys:** įdiegti pasiskolinti žaidimai anksčiau nepastebimai veikdavo kartu. Dabar jie laukia, kol leisite. Paleisti vieną žaidimą ranka galima visada.
- **Tik skaitoma:** programa nieko nekviečia, nieko nešalina ir nieko netvirtina. Jai reikia Steam prisijungimo, o kas žaidžia dabar, Steam nesako. Kol kas išbandyta tik su imituotais atsakymais, ne su tikra šeima.
- Pasiekimai ir žaidimo laikas skaičiuojami jūsų paskyrai, ne savininkui. Nelieskite kelių žaidėjų žaidimų su apsauga nuo sukčiavimo: blokavimas už sukčiavimą paliečia ir savininką.
- Kopijos skaičiuojamos: jei šeima turi daugiau kopijų, nei neseniai žaidė kitų žmonių, viena yra laisva ir žaidimas gali veikti.

## Kol veikia

- Sąrašas rodo kiekvieną žaidimą su *valandos dabar / tikslas*, likusiu laiku ir būsena (veikia, laukia, baigtas).
- **Automatinis atnaujinimas** (numatyta kas 3 minutes) iš naujo įkelia biblioteką, todėl ką tik paimti žaidimai prisijungia savaime.
- **Budėjimas:** viską užbaigus, ne baigiama, o laukiama naujų žaidimų (`watch_for_new_games`).
- **Pauzė, kol žaidžiate** (0.7.2): jei patys paleidžiate tikrą žaidimą, idlinimas pristabdomas ir paskui tęsiamas.
- **Žaidimas kitame įrenginyje** (1.5.2): Idlinimas pristabdomas, kai žaidimas veikia jūsų Steam Deck, nešiojamajame ar antrame kompiuteryje, ir tęsiasi praėjus dviem minutėms po uždarymo. Šios programos idlinami žaidimai niekada neskaičiuojami, nors Steam juos irgi rodo kaip „žaidžiamus“.
- **Dešiniuoju mygtuku** spustelėjus žaidimą: paleisti tik jį, praleisti, atidaryti parduotuvės puslapį, kopijuoti AppID, nustatyti savo kainą.

## Įspėjamoji viela: stebėti žaidimo laiką (1.9.4)

- **Pastebi pati:** kas 10 minučių programa klausia Steam savo pačios valandų. Ji prabyla, kai dvi valandas nieko neprisideda, nors žaidimai veikia, kai praleidžiami atskiri žaidimai arba kai programa ir Steam skiriasi daugiau nei 3 valandomis. Pranešimas keliauja į žurnalą, kompiuterį ir telefoną, o paskui ateina ir žinia, kad viskas vėl gerai.
- **Beveik jokių netikrų pavojų:** Steam dažnai praneša vėlai. Todėl skaičiuojamas tik tikras veikimo laikas, pavojui reikia kelių patikrų iš eilės, pauzė, miegantis kompiuteris ar negauti Steam atsakymai laukimą pradeda iš naujo, o programa išmoksta, kiek Steam paprastai vėluoja.
- **Renkatės jūs:** visos ribos yra nustatymų skiltyje „Įspėjamoji viela“. Reikia Steam Web API rakto; iš šeimos pasiskolintų žaidimų patikrinti neįmanoma.

### Įspėjamoji viela: kiek trūksta, kodėl ir kaip sutaisyti (2.8.6)

- **Nebėra „kažkas ne taip“:** įspėjamoji viela įvardija kiekvieną paliestą žaidimą su valandomis programoje, valandomis platformoje Steam, skirtumu tarp jų ir laiku, nuo kada Steam nebeskaičiuoja. Po tuo – tikėtina priežastis, pavyzdžiui, interneto sutrikimas su laikais, kompiuteryje ir telefone.
- **Taisoma vienu bakstelėjimu:** „Paleisti žaidimą iš naujo“ užbaigia žaidimą, paleidžia jį vėl ir pasiveja trūkstamą laiką. Su „Taisyti savaime“ programa tai daro pati, daugiausia du kartus kiekvienam žaidimui; paskui pasako, kas dar padeda. Abu galima išjungti, o puslapis rodo, kas sutaisyta ir ar Steam vėl skaičiuoja.
- **Ankstesnis pavojaus signalas:** programos naujinimas nebepradeda laukimo iš naujo. Jau pasibaigusiam žaidimui signalui pakanka 30 trūkstamų minučių vietoj trijų valandų. Abi ribos yra nustatymuose.

## Interneto sutrikimas: veikti toliau, palyginti paskui (2.5.1)

- **Lieka rami:** dingus internetui programa tai pastebi, užuot skundusis. Žaidimai ir pasiekimai veikia toliau, laukia tik nemokami paketai. Kartą per minutę (galima keisti, 1–60) ji pažiūri, ar internetas grįžo.
- **Paskui – patikros sąrašas:** kai kompiuteris vėl prisijungia, programa palygina su Steam, ar atkeliavo žaidimo laikas ir pasiekimai, ir pasiveja, ko trūksta. Ji matuoja, o ne žada: Valve aprašo, kad pasiekimai nusiunčiami vėliau, bet apie žaidimo laiką nieko nesako.
- **Skelbimų lenta telefone:** kitą kartą atidarius telefono programėlę, virš jos vieną kartą pasirodo lenta: kiek kompiuterio nebuvo, kas veikė toliau ir kas atkeliavo. Pranešimas pasako, kai kompiuteris grįžta ir kuo baigėsi palyginimas.
- **Netikro pavojaus nebėra:** per sutrikimą programa savo pačios bandomąjį ryšį palaikydavo jūsų paleistu žaidimu („Spacewar“) ir kas minutę iš naujo paleisdavo kitą žaidimą.

### Interneto sutrikimus galima atžymėti, vėliau peržiūrėti, matyti visus IP adresus (2.8.5)

- **Pažymėta – vadinasi, dingo:** pranešimas apie sutrikimą turi mygtuką „Pažymėti kaip skaitytą“. Tada jis dingsta iš apžvalgos, kompiuteryje ir kiekviename telefone. Anksčiau jis likdavo visą dieną.
- **Sutrikimų istorija:** kompiuteris užsirašo, kada nebuvo interneto, kiek laiko ir ar paskui viskas pasiekė Steam. Kompiuteris ir telefonas tai rodo skiltyje „Internetas ir IP adresai“, su skaičiumi, bendru laiku ir ilgiausiu sutrikimu. Kiek tai saugoma, ar skaičiuojami trumpi sutrikimai ir ar apskritai rašoma, sprendžiate jūs (*Nustatymai → Podėlis*).
- **Kuris įrenginys turi kurį IP:** tas pats puslapis išvardija kompiuterio ir telefonų adresus: namų tinklas, mobilusis tinklas, VPN ir internete matomas adresas su šalimi. Bakstelėjus adresas nukopijuojamas. Adresas internete ateina iš Cloudflare; tai galite išjungti.

## Apsauga

- **Pinigų grąžinimo apsauga** (0.6.3): žaidimai, pirkti mažiau nei prieš 14 dienų **ir** žaisti mažiau nei 2 valandas, neliečiami, todėl idlinimas niekada neatima teisės susigrąžinti pinigus.
- **Išimčių sąrašas:** žaidimai su apsauga nuo sukčiavimo niekada nepaleidžiami.
- Steam vienai paskyrai leidžia 32 žaidimus vienu metu; programa šios ribos niekada neperžengia.

## Kompiuterio miegas (2.7.9)

Kol kas nors veikia, kompiuteris pats neužmiega. Kai viskas baigta, jis, jei norite, gali eiti miegoti.

- **Jokio snaudulio:** kol veikia žaidimo laikas, pasiekimai, nemokami paketai ar kolekcinės kortelės, kompiuteris pats neužmiega. Ekranas išsijungti gali, o darbui pasibaigus kompiuteris gali miegoti kaip įprasta. Veikiant iš baterijos tai išjungta.
- **Skaičiuojasi ir pardavimas (3.2.8):** kol jūsų inventorius keliamas į turgų, kompiuteris taip pat neužmiega ir neišsijungia.
- **O paskui, jei norite, šviesos gęsta:** kai viskas baigta, kompiuteris gali užmigti, pereiti į hibernaciją arba išsijungti. Iš pradžių išjungta (*Nustatymai → Kompiuterio miegas*), o po vieno karto tai vėl išsijungia, nebent norite kaskart.
- **Niekas neprarandama:** pirma 10 minučių niekas neturi liesti pelės ir klaviatūros, paskui virš visko atsiradęs langas skaičiuoja atgal nuo 2 minučių: atšaukti, vėliau arba dabar. Jokia programa niekada neuždaroma jėga; jei kas nors neišsaugota, Windows paklausia, ir kompiuteris lieka įjungtas.
- **Atsižvelgia į kitus:** palaukia, kol žaidžiate, kol kita programa neleidžia kompiuteriui užmigti (filmas, siuntimas) ir, jei norite, tam tikromis valandomis. Jūsų pačių sustabdytos eigos nelaikomos baigtomis. Tai atšaukia ir „Sustabdyti viską“ telefone.
- **Verta žinoti:** užversti dangtį ar patiems pasirinkti miegą galima visada. Sistemoje Linux išjungimas veikia tik su GNOME ir KDE, nes kitos darbalaukio aplinkos pirma nepaklausia atvertų programų; macOS hibernacijos neturi.

## Nematoma draugams (3.2.9)

- Kol žaidimai idlina, Steam draugams rodo, kad esate neprisijungę. Paskui grįžta ankstesnė būsena. Profilyje tai nieko nekeičia: valandos ir neseniai žaisti žaidimai ten lieka matomi tiek, kiek leidžia jūsų privatumo nustatymai.
- **Pasislėpta dar prieš pirmą žaidimą:** pirma pakeičiama jūsų būsena, paskui ateina žaidimai. Po paskutinio žaidimo grįžta ankstesnė būsena, net jei programa tuo tarpu užstrigo ar buvo uždaryta.
- **Išjungta, kol neįjungiate:** *Nustatymai → Nematoma draugams*. Pasirenkate nematomą arba neprisijungusį, būseną po to, kuriems režimams ir kuriomis valandomis. Jūsų pačių pakeista būsena lieka.
- „Kaip anksčiau“ veikia tik tada, kai Steam pasako programai jūsų būseną. Jei ne, niekas neslepiama ir tai įrašoma į žurnalą. Pastovi būsena veikia visada.
- **Ir sistemoje Android bei iPhone:** žaidimo laiko ir pasiekimų puslapiai rodo, ar esate pasislėpę, o „Rodyti mane dabar“ arba „Vėl mane slėpti“ tai pakeičia šiai eigai. Visi nustatymai yra ir telefone.
- Kitaip pirmasis žaidimas laukia ne ilgiau kaip 12 sekundžių ir pasileidžia, net jei Steam nepadeda. (*Paleisti žaidimus tik tada, kai esu paslėptas*)

## Sumokėtos kainos (3.3.0)

- Skaito jūsų pačių Steam pirkimų istoriją, kad kaina už valandą būtų skaičiuojama pagal tai, ką iš tikrųjų sumokėjote. Tam reikia žiniatinklio prisijungimo (sessionid ir steamLoginSecure). Programa tik skaito: niekada nieko neperka ir negrąžina, o sąrašas lieka šiame kompiuteryje.
- **Kaina už valandą pagaliau skaičiuojama iš jūsų pinigų:** kainos šaltiniu pasirinkite „Kiek iš tikrųjų sumokėjau (pirkimų istorija)“, ir tikslui bei statistikai vietoj pilnos kainos imama tai, ką sumokėjote per išpardavimą. Jei programa neatpažįsta pavadinimo, vieną kartą pasakote, kuris tai žaidimas.
- Steam rodo tik viso krepšelio sumą. Programa ją padalija ir tokias kainas pažymi kaip spėjimą (≈).
- **Grąžinimai akiratyje:** Steam žaidimą priima atgal per 14 dienų ir žaidus mažiau nei 2 valandas. Sąrašas rodo paskutinę dieną, o programa praneša, kol dar ne vėlu arba kai toks žaidimas gerokai atpigo. Sprendžiate ir spustelite Steam jūs patys.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Sumokėtos kainos“ rodo sumas, pirkimus ir terminus, su paieška ir filtrais. Jį mato tik administratoriaus telefonai, nebent kompiuteryje pasirinkote kitaip, o telefonas nieko nesaugo.

## Kiek elektros kainuoja idlinimas (3.0.9)

- **Aiški suma vietoj nuojautos:** statistikos puslapis kompiuteryje ir puslapis *Žaidimo laikas* telefone rodo, kiek idlinimas kainuoja šiandien, per 7 dienas, šį mėnesį, šiemet ir iš viso. Jau užrašytos valandos irgi skaičiuojamos. Daug žaidimų vienu metu vis tiek yra vienas kompiuteris, todėl jo galia skaičiuojama tik kartą.
- **Įvertis, ir taip pažymėtas:** programa negali išmatuoti suvartojimo. Ji pradeda nuo įprastų verčių (60 W, 0,373 € už kWh) ir tai sako, kol neįvedate savųjų. Pakeitus vertę, praeitis perskaičiuojama.
- **Jei kompiuteris ir taip įjungtas:** tada skaičiuojami tik keli papildomi idlinimo vatai, visada arba jūsų pasirinktomis valandomis ir dienomis. Galima antra kaina naktiniam tarifui ir 30 valiutų.

## Vienas mygtukas sustabdo viską (1.9.7)

- **Sustabdyti viską:** vienu spustelėjimu užbaigia visą vykstantį darbą: žaidimus, pasiekimus, nemokamus paketus, kolekcines korteles, paieškas ir siuntimus. Programa lieka atidaryta, o savaiminiai paleidimai ilsisi, kol ką nors pradedate patys.
- **Sustabdyti viską ir išeiti:** viską tvarkingai užbaigia, išsaugo ir tada programą uždaro galutinai, su viskuo, kas fone. Kitaip nei X, ji niekada tiesiog nepersikelia prie laikrodžio.
- **Renkatės jūs:** kas sustabdoma, ar pirma klausiama, kiek ilsisi savaiminiai paleidimai ir kiek laiko žaidimai gauna užsidaryti. Abu mygtukai yra ir piktogramos prie laikrodžio meniu.

## 🏆 Reitingo medžiotojas (1.9.5)

- **Visas žaidimo laikas su tiesioginiu atgaliniu skaičiavimu:** statistikos puslapis sudeda visos jūsų bibliotekos valandas, be interneto, ir sekundės tikslumu skaičiuoja iki kito tikslo: 10 000, 20 000, 50 000 … arba kas 2 000 valandų, kaip norite. Skaičiavimas juda tik tada, kai žaidimai veikia.
- **Tikrasis jūsų tempas:** programa matuoja, kiek valandų per dieną iš tikrųjų susirenka, užuot tarusi, kad 32 žaidimai veikia visą parą. Jei jūsų tikslinis žaidimo laikas pasiekiamas dar prieš kitą tikslą, ji tai pasako. Priedo gaunate reitingo titulą, nuo „Naujokas“ iki „Laikrodžių valdovas“.
- **Jūsų vieta Steam Ladder (2.1.2):** su savo Steam Ladder raktu matote ir savo vietą pasaulyje, regione bei šalyje, taip pat ką ir kada aplenksite toliau. Be rakto visa kita veikia lygiai taip pat. Raktas gaunamas jūsų paskyroje svetainėje steamladder.com, laikomas užšifruotas ir daugiau niekur nekeliauja. Pati programa klausia kas 10 minučių (keičiama, 3.0.0), dažniau – tik mygtuku, o šalia skaičių yra nuoroda į steamladder.com.
- **Reitingo medžiotojas: kiekviena kita vieta, net toli už pirmojo šimto (2.9.2):** Pažanga kiekvieną dieną: programa įsimena jūsų vietą Steam Ladder kiekvieno žvilgsnio metu. Šalia šalies, regiono ir pasaulio matote, kiek vietų pakilote nuo vakar (arba nuo savaitės, mėnesio, paties pirmo žvilgsnio). Artimiausios vietos: lentelė rodo vietas tiesiai virš jūsiškės, kiek valandų joms reikia ir maždaug kada jas pasieksite. Žingsnį, eilučių skaičių ir palyginimą galima nustatyti, net iki kiekvienos atskiros vietos. Skaičiai vietoj vardų: Steam Ladder programai pasako tik geriausių 100 vardus. Žemesnių vietų valandos iš pradžių įvertinamos, o maždaug po dienos remiasi tikru jūsų kilimu. Kad jūsų vieta tikrai judėtų, prieš žvilgsnį programa prašo Steam Ladder iš naujo perskaityti jūsų profilį, ne dažniau kaip kas 4 valandas; tai galima išjungti.
- **Maža šventė, kai bendras žaidimo laikas pasiekia tikslą, kompiuteryje ir telefone (3.0.7):** 20 000 valandų būna tik kartą: kai jūsų bendras žaidimo laikas pasiekia tikslą, kompiuteris ir telefono programėlė tai pasako. Kiekvienas tikslas švenčiamas lygiai vieną kartą, net ir paleidus iš naujo. Jei jį pasiekėte ne seniau kaip 7 dienos iki šio naujinimo, šventė įvyksta pavėluotai. Ji nesipainioja po kojomis: mažas pranešimas su mygtuku „Rodyti paveikslėlį“, ir tiek. Jis palaukia, kol žaidžiate patys, o naktį – iki ryto. Paveikslėlis pasidalyti: jūsų valandos, dienos be pertraukos, data ir žaidimų skaičius, platus, kvadratinis ar stačias. Kompiuteryje jį išsaugote arba nukopijuojate, telefone juo pasidalijate. Iki tol jis lieka jūsų įrenginyje. Visi pasiekti tikslai saugomi skiltyje Pasiekti tikslai. Jūsų tikslai: 20 000 valandų – tik pradžia. Skiltyje Nustatymai → Reitingo medžiotojas → Šventė pasiekus tikslą įrašote tiek, kiek norite, net su pavadinimais, arba švenčiate atgalinio skaičiavimo tikslus. Galima nustatyti ir konfeti, tylos valandas, spalvas bei tai, kas bus paveikslėlyje.
- **Steam Ladder klausiama iš naujo vienu bakstelėjimu, telefone ir kompiuteryje (3.0.0):** Mygtukas tiesiai prie skaičių: „Klausti Steam Ladder iš naujo“ telefone yra po Iš viso valandų, o kompiuterio lange – po jūsų vietomis. Telefonas tai perduoda kompiuteriui, raktas lieka ten. Šalis, regionas ir pasaulis iškart: kas 10 minučių kompiuteris įkelia visus tris. Perjungiate juos prie artimiausių vietų, be naujo klausimo. Naujos valandos nustatytu laiku: 0, 4, 8, 12, 16 ir 20 valandą programa prašo Steam Ladder iš naujo perskaityti jūsų profilį. Jei atsisakoma, ji bando vėl kas minutę. Pirmą kartą laukiama artimiausio iš šių laikų. Abu intervalus galima nustatyti. Riba akiratyje: apačioje matote, kiek iš 1 000 užklausų per valandą ši programa išnaudojo ir nuo kada Steam Ladder gali perskaityti naujas valandas. Savo užklausas programa skaičiuoja pati, nes Steam Ladder to nesako. Gavusi „too many requests“, ji padaro valandos pauzę.
- **Pasivijimo skaičiuoklė žaidimo laiko reitingui (3.0.8):** Kada ką aplenksite: įrašykite kitų žaidėjų valandas, jei norite, kelių iškart. Programa parodo, kiek tai truks ir kurią dieną būsite priekyje: jei jie sustos, jei tęs kaip iki šiol ir jei žaidimas pas juos veiks visą parą. Jūsų valandos jau įrašytos. Nuoroda vietoj rašymo: įklijuokite nuorodą į viešą Steam profilį, ir kompiuteris valandas bei paskutinių dviejų savaičių tempą gaus iš pačios Steam. Įrašytoms valandoms programa tempą apskaičiuoja, kai tik po dienos jas įrašote dar kartą. Ji pasako ir „niekada“: žaidimas per dieną skaičiuoja daugiausia 24 valandas, todėl to, kas jį laiko įjungtą visą parą, pasivyti neįmanoma. Programa įspėja ir tada, kai jūsų tikslinis žaidimo laikas žaidimą sustabdytų dar prieš tai. Kur tai rasti: dešiniuoju mygtuku spustelėkite žaidimą žaidimo laiko sąraše → „Pasivyti lyderių lentelėje …“ arba mygtukas „Pasivijimo skaičiuoklė“ statistikos puslapyje. Telefonas rezultatą rodo žaidimo puslapyje. Atskirų žaidimų lentelių svetainėje steamladder.com programa neskaito; jas atidaro nuoroda.
- **Reitingo medžiotojas: vietos ir valandos viename sąraše, skaičių kortelės viršuje (3.0.1):** Vienas sąrašas vietoj dviejų: kitos vietos ir tikslai valandomis yra viename sąraše, surikiuotame pagal valandas. Kiekviena eilutė vietą ir valandas rodo greta. Prie tokio tikslo kaip 20 000 val. matote ir tai, į kurią vietą jis veda (≈ = apytikriai). Lengviau skaityti skersai: kas antra eilutė tonuota, o po pele esanti išsiskiria. Nustatymai → Reitingo medžiotojas → Tonuoti vietų ir tikslų sąrašą siūlo eilutes, stulpelius, abu arba nieko. Pirma apžvalga: kortelės su pavadinimais, visu žaidimo laiku, paskyros verte ir pasiekimais dabar yra virš reitingo medžiotojo. Tai galima išjungti (Rodyti skaičių korteles virš reitingo medžiotojo). Geresnis įvertis: greitas ar lėtas kilimas nebeiškraipo vietų netoli pirmojo šimtuko, o kiekviena eilutė naudoja virš sąrašo rodomą tempą.

### Tik pirktų žaidimų palyginimas, gyvos valandos iPhone telefone (2.4.9)

- **Dvi sumos viena po kita:** reitingo medžiotojas dabar rodo lentelę su visa jūsų biblioteka ir tik su mokamais žaidimais: valandos, žaidimai, kas veikia, tempas ir kitas tikslas. Abi skaičiuoja kas sekundę.
- **Vienas jungiklis viskam:** antraštė, atgalinis skaičiavimas ir tikslų lentelė persijungia tarp *Viskas* ir *Tik mokami žaidimai*. Ar nebeparduodami žaidimai laikomi mokamais, sprendžiate jūs.
- **(2.7.3) Naujas sumos rodinys: „Steam skaičiuoja“.** Jis praleidžia žaidimus, kuriuos Steam dar tik pažįsta, kompiuteryje ir telefono programėlėse, su savo atgaliniu skaičiavimu ir tikslais. Telefone perjungiama bakstelėjus eilutę.
- **(2.7.6) Visas žaidimo laikas iki 20 skaitmenų po kablelio:** nuo ketvirto jis suskaidomas į valandas, minutes, sekundes, milisekundes ir taip toliau iki atosekundžių. Skaičiuoja gyvai, kompiuteryje ir telefono programėlėse.
- **Sąžiningai apie šį pokštą:** Steam skaičiuoja tik minutes, toliau skaičiuoja programa. Jos laikrodis baigiasi ties nanosekundėmis. Trys žingsniai žemiau yra grynas šou, ir nustatymas tai pasako.
- **(2.8.4) Atgalinis skaičiavimas be plytelių:** laikas iki kito tikslo dabar užrašomas kaip visas žaidimo laikas, viena paprasta eilute: 3 dienos · 21 val. · 47 min. · 49 s. Visa sritis glaustesnė.
- **(2.8.4) Du tikslai iš karto:** šalia kito tikslo eina antras atgalinis skaičiavimas iki tolimo, 100 000 valandų, jei nepakeisite (*Nustatymai → Reitingo medžiotojas → Antras tikslas šalia, valandomis*, 0 = išjungta). Siaurame lange jie stovi vienas po kitu.
- **(2.8.4) Suma dienomis:** po visu žaidimo laiku matote „= iš viso 730,4 dienos“. Tai tas pats laikas, tik perskaičiuotas, pridėti nieko nereikia. Jei norite, jis suskaidomas į dienas, valandas, minutes ir sekundes arba išjungiamas (*Po visu žaidimo laiku jį perskaičiuoti dienomis*).
- **iPhone programėlė:** bendros valandos rodomos su dviem skaitmenimis po kablelio ir skaičiuojamos tiesiogiai, su tuo pačiu mokamų žaidimų jungikliu.

## Likęs laikas (ETA)

Programa išmoksta, kaip greitai ji iš tikrųjų dirba ir kada jūsų kompiuteris paprastai įjungtas. Pabaiga yra tikra data. Užveskite pelę ant likusio laiko kortelės ir matysite, kaip jis apskaičiuotas.

**Bendras likęs laikas (visi režimai)** (1.0.7): juosta apžvalgos viršuje sujungia nemokamus paketus, pasiekimus ir žaidimo laiką. Jie veikia vienu metu, todėl bendras laikas yra akimirka, kai baigia lėčiausias režimas – *siauriausia vieta*, – o ne suma. Paimti žaidimai pirma atrakinami, paskui idlinami; pasiekimai ir žaidimo laikas dalijasi 32 Steam vietomis. Kai niekas neveikia, rodoma jūsų pažymėtų nemokamų paketų žingsnių prognozė.
