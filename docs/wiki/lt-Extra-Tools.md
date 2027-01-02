# Papildomi įrankiai

Be idlinimo, programa turi ir mažą įrankių dėžę. Dauguma jų yra skiltyje **⚙ Nustatymai** arba kortelėje **🎁 Nemokami paketai**.

## 🃏 Kolekcinės kortelės (0.7.1)
Idlina žaidimus, kuriuose dar iškrenta kortelių, ir kas 20 minučių patikrina jūsų ženkliukų puslapį (`cards_check_minutes`). Numatyta po 4 žaidimus vienu metu (`cards_parallel`). Reikia nemokamų paketų prisijungimo.

1.6.1: **kortelių rinkimas jūsų tvarka:** septynios tvarkos (mažiausiai kortelių, mažiausiai žaisti, atsitiktinai …) ir nebūtinas apšilimas, kuris pirma daug žaidimų leidžia greta, kol jų kortelės gali iškristi.

### Visos dar neiškritusios kolekcinės kortelės vienu ypu ir pranešimas, kai kortelė atkeliauja (3.0.4)

- **Vienas po kito:** mygtukas „Kolekcinės kortelės“ šalia žaidimo laiko sąrašo pereina visus žaidimus, kurie dar turi kortelių. Žaidimai, turintys mažiau nei 3 valandas, pirma apšyla kartu, paskui kiekvienas veikia vienas iki paskutinės kortelės, uždaromas, ir pasileidžia kitas. Kai veikia keli žaidimai iškart, Steam kortelių beveik neduoda.
- **Matote, kada kortelė jau yra:** prie kiekvieno žaidimo rodoma, kiek kortelių liko ir maždaug kada ateis kita. Sąrašas saugo, kas atkeliavo, su pavadinimu ir laiku, o telefonas gauna pranešimą: apie kiekvieną kortelę, apie kiekvieną baigtą žaidimą, tik pabaigoje arba niekada. Telefono programėlėje tam yra puslapis, kuris apėjimą ir pradeda bei sustabdo.
- **Žaidimo laikas ir pasiekimai tuo metu palaukia** ir paskui tęsiasi patys, todėl per tą laiką valandų nerenka. Jei to nenorite, išjunkite „Tuo metu pristabdyti žaidimo laiką ir pasiekimus“; tada kortelės ateina lėčiau.
- **Jūsų skaičiai lieka:** jei anksčiau pakeitėte žaidimų skaičių ar apšilimą, pasirinkta „Mano skaičiai“. Visi kiti vietoj keturių žaidimų iškart gauna „Vienu apėjimu (rekomenduojama)“.

### Kortelių sargas (3.3.1)

- Naujas žaidimas dažnai atneša kolekcinių kortelių, ir niekas jų nerenka, kol kas nors nepaspaudžia „Paleisti“. Kortelių sargas kas kelias valandas perskaito jūsų ženkliukų puslapį ir pats pradeda rinkti. Jam reikia žiniatinklio prisijungimo (sessionid ir steamLoginSecure). Jei sustabdote ranka, tie žaidimai lieka ramybėje, kol atsiranda daugiau kortelių.
- **Išjungta, kol nenorite:** pasirinkite, kaip dažnai jis žiūri, ar renka, ar tik praneša, ar skaičiuojamos visos neišmestos kortelės, ar tik naujos, kiek jų turi laukti ir ar veikiantis žaidimo laikas eina pirmas.
- Kortelėms reikia daugiau nei dviejų valandų žaidimo laiko, o tai panaikina teisę atgauti pinigus. Kai pinigų grąžinimo apsauga įjungta, sargas laukia; paleidus ranka visada imami visi žaidimai.
- **Ir sistemoje Android bei iPhone:** kolekcinių kortelių puslapyje parašyta, kada kompiuteris žiūrėjo paskutinį kartą, kada žiūrės vėl ir kodėl laukia. Ten yra ir visi nustatymai.

## 🛒 Inventorius ir turgus (1.6.1)
- **Inventorius ir turgus** (šalia kolekcinių kortelių): visi jūsų Steam daiktai su pigiausiu pasiūlymu, tuo, ką gaunate po Steam mokesčių, verte brangakmeniais ir ar daugiau duoda pardavimas, ar brangakmeniai. Ženkliukai rodo, kurių kortelių trūksta ir kiek jos kainuoja. Jūsų pasiūlymai palyginami su pigiausiu.
- **Trūkstamos kortelės pas mainų botą:** ženkliukų sąrašas rodo, kurias trūkstamas korteles turi SteamCardExchange botas. Atidarykite rinkinį, ir prie kiekvienos trūkstamos kortelės matysite atsargas bei kainą kreditais. Tai tik rodoma ir susiejama nuorodomis, programa niekada nesiunčia mainų pasiūlymo. Viena užklausa apima visus žaidimus ir laikoma 6 valandas. Vyksta tik jums paprašius, be prisijungimo ir paskyros duomenų. Filtras, ribos ir automatinis ieškojimas nustatomi (`market_trade_*`). (1.9.1)
- **Parduodama tik jums sutikus:** išjungta, kol neleidžiate. Tada matote tikslų sąrašą su kainomis ir jį patvirtinate, o Steam dar kartą paklausia savo telefono programėlėje. Vienas kiekvieno daikto egzempliorius ir visos blizgančios kortelės lieka, brangūs daiktai siūlomi tik po vieną, yra dienos riba, o pardavimas, kurio atsakymas pasimetė, niekada nekartojamas.
- **Galima nustatyti:** kainos taisyklė, mažiausia kaina, pauzės, ribos ir kita (`market_*`, `cards_order`, `cards_warmup_*` faile `config.json`). Išbandyta su pavyzdiniais duomenimis, dar ne su tikru pardavimu platformoje Steam.

### Daugiau kortelėms ir turgui (1.8.9)
- **Didžiausias pirkimo užsakymas:** inventorius rodo, kiek kas nors už daiktą mokėtų dabar. *Parduoti pagal pirkimo užsakymus …* parduoda iškart už tą kainą, bet tik nuo jūsų nustatytos pigiausio pasiūlymo dalies (iš pradžių 70 %).
- **Naujos kainos jūsų pasiūlymams:** programa pagal jūsų kainos taisyklę apskaičiuoja naujas kainas ir parodo seną bei naują greta. Keičiama tik tai, ką patvirtinate. Nustatote, kiek kaina gali kristi, nuo kokio amžiaus ir nuo kokio skirtumo ji liečiama.
- **Kortelių pakeliai:** nauja kortelė rodo, kuriems žaidimams galite gaminti pakelius, kiek brangakmenių jie kainuoja ir ar tai apsimoka. Pakelius gaminate ir atidarote čia pat, po peržiūros ir jūsų sutikimo. Kadangi nei vieno, nei kito anuliuoti negalima, abu išjungti, kol jų neleidžiate.
- **Išbandyta tik su pavyzdiniais duomenimis:** tikroje Steam paskyroje to dar niekas nebandė. Pradėkite nuo vieno pigaus daikto.
- **„Neprisijungta“, nors esate prisijungę:** bendruomenės puslapiams Steam išduoda atskirą prisijungimą. Dabar programa jį pasiima pati per savo prisijungimo langą; anksčiau ji siuntė parduotuvės prisijungimą, kurio Steam ten nepriima. Dėl tos pačios priežasties neveikė kortelių rinkimas ir nemokamų išpardavimo daiktų skaičius renginių pagalbininke. Jei programa dar neturi išsaugoto prisijungimo lango, prisijunkite dar kartą.

### Inventorius kaip atskiras puslapis (1.9.3)
- **Viskas viename sąraše:** naujas pagrindinio lango puslapis *Inventorius* rodo visus jūsų Steam inventorius kartu: korteles, fonus, jaustukus, kortelių pakelius ir jūsų žaidimų daiktus. Kiekvieną su verte po Steam mokesčių, kaip sąrašą arba susumuotą pagal žaidimą, su filtrais pagal žaidimą, rūšį, būseną ir kainą.
- **Viską iššluoti:** *Parduoti viską, kas rodoma …* siūlo tai, ką palieka jūsų filtras. Prieš tai matote kiekvieną daiktą, vienetų skaičių ir kiek gausite po mokesčių; be jūsų sutikimo niekas neparduodama. Priklausomai nuo paskyros, Steam tada nori, kad kiekvieną pasiūlymą patvirtintumėte jos telefono programėlėje. Programa tai pasako, bet už jus padaryti negali.
- **Mylimiausi saugūs:** *Apsaugoti / nebesaugoti* neleidžia daikto parduoti, paversti brangakmeniais ar atidaryti. *Niekada neparduoti šio žaidimo daiktų* praleidžia visą žaidimą. Daiktai, brangesni už jūsų nustatytą kainą (iš pradžių 2), siūlomi tik po vieną.
- **Savos taisyklės:** mažiausia kaina, paliekami egzemplioriai, rūšys, dienos ribos, pauzės, stulpeliai ir dvigubas spustelėjimas nustatomi tiesiai puslapyje. Turgaus langas išlaiko savo atsargesnes taisykles. Sąrašą galima įrašyti kaip CSV failą.
- **Išbandyta tik su pavyzdiniais duomenimis:** tikroje Steam paskyroje to dar niekas nebandė. Pradėkite nuo vieno pigaus daikto.

### Viso turgaus kainų istorija (2.4.4)
- **„Viso turgaus kainų istorija“ (iš pradžių išjungta):** įkelia, kiek kiekvienas iš maždaug 460 000 daiktų kainavo nuo pat savo atsiradimo: pirma jūsų daiktus, lėtai ir be jūsų prisijungimo. Tai trunka maždaug nuo šešių iki septynių savaičių veikimo laiko ir užima apie pusę gigabaito; abu skaičius programa apskaičiuoja prieš pradėdama. Ji tęsia po kiekvieno paleidimo iš naujo, ją galima pristabdyti, ir ji palaukia, kol įkeliamas jūsų inventorius ar turgaus sąrašas. Apimtis, tvarka, laikotarpis, tempas ir dydis yra parinktys.
- **„Kaip dažnai atnaujinti“:** jūsų daiktai (kasdien) ir visas turgus (kas 7 dienas, anksčiau 30) dabar turi po savo intervalą – nuo kasdien iki kartą per metus arba tik ranka. Prieš visą turgų įkeliant kasdien, programa įspėja skaičiais: apie 14 GB siuntimo per mėnesį.
- **Įkelta vieną kartą, tęsiama nemokamai:** po to kiekvienas turgaus sąrašo atnaujinimas prideda naują kainą. Turgaus rodinys turi 30 dienų stulpelį, o diagrama atsidaro daugiau neklausiant Steam.

### Atliekamų kolekcinių kortelių mainai su draugais (2.6.5)
- **„Kortelių mainai“ inventoriuje:** programa palygina jūsų atliekamas korteles su viešais draugų inventoriais ir išvardija mainus vienas į vieną, visada to paties žaidimo ir tos pačios rūšies. Kitus žmones galite pridėti jų mainų nuoroda.
- **Ji tik žiūri:** programa niekada nesiunčia, nepriima ir nepatvirtina pasiūlymo. Ji parodo tikslų sąrašą ir jūsų naršyklėje atidaro Steam mainų puslapį; pasiūlymą sudarote, išsiunčiate ir patvirtinate jūs patys. Žinutė pokalbiui paruošta nukopijuoti.
- **„Mainytis kortelėmis“ nustatymuose:** ką gali gauti kiekvienas iš jūsų, kiek kopijų lieka, blizgančios kortelės, užbaigti ženkliukai, kainos riba, praleidžiami žaidimai ir pauzė tarp dviejų inventorių. Siaurame lange inventorius dabar rodo sąrašą, o ne nukirptas korteles.

### Stebimų sąrašas su kainų įspėjimu Steam turgui (2.6.1)
- **„Stebimų sąrašas“ inventoriuje:** daiktus į jį dedate dešiniuoju mygtuku iš savo inventoriaus ar viso turgaus arba turgaus puslapio nuoroda. Kiekvienam pasirenkate mažiausią ir didžiausią pageidaujamą kainą, kilimą ar kritimą procentais, laikotarpį ir savo intervalą.
- **Jis tik praneša:** įspėjimas niekada nieko neperka ir neparduoda, o Steam klausia be jūsų prisijungimo. Jis suskamba vieną kartą, vėl pasiruošia kainai sugrįžus ir ateina į kompiuterį bei telefoną. Tylos valandomis jis palaukia, kol jos baigsis.
- **„Kainų įspėjimas“ nustatymuose:** kaip dažnai tikrinama, kuri kaina skaičiuojama, kelių patikrų iš eilės reikia, priminimai, tylos valandos ir pauzė tarp dviejų klausimų. Esant didelei apkrovai jis sulėtėja pats.

### Inventorius viską prisimena (2.3.8)
- **Turinys ir kainos lieka:** puslapis „Inventorius“ iškart atsidaro su tuo, ką žinojo paskutinį kartą, net be interneto ar neprisijungus. Senos kainos papilkėja, o ne dingsta. Pagal seną kainą niekada niekas neparduodama; pirma vėl paklausiama Steam.
- **„Kainų istorija“:** dešiniuoju mygtuku spustelėkite daiktą – pamatysite jo diagramą su parduotais vienetais, 30 dienų krypties stulpelį ir CSV eksportą. „Vertės kaita“ rodo, kiek jūsų inventorius buvo vertas diena po dienos.
- **„Visas turgus“ (iš pradžių išjungta):** įdeda į podėlį apie 460 000 daiktų su kaina bei pasiūlymais ir leidžia juose ieškoti. Klausia lėtai ir be jūsų prisijungimo, įsimena vietą, ir jį galima pristabdyti. Visos ribos yra parinktys.

### Inventoriaus žurnalas (2.4.0)
- **Kiekvienas daiktas turi istoriją (iš pradžių išjungta):** įjungus, kaskart skaitant inventorių su data ir laiku užrašoma, kas nauja, ko nebėra, ko daugiau, ko mažiau, kas brangiau ar pigiau. Žaidimas, kurio inventoriaus Steam neatiduoda, nelaikomas dingusiu. Laiko iki įjungimo atkurti neįmanoma.
- **„Istorija“:** naujas rodinys išvardija visus pakeitimus; „Kas buvo tam tikrą dieną“ rodo, ką bet kurią dieną turėjote ir kiek tai tada buvo verta. Dešiniuoju mygtuku spustelėkite daiktą ir pasirinkite „Skaičius ir kaina laikui bėgant“ – pamatysite jo diagramą, sąrašą ir CSV eksportą.
- **Kiek laiko, pasirenkate jūs:** 3, 7, 14 ar 30 dienų, 3 ar 6 mėnesiai, 1 metai, viskas arba savas dienų skaičius; visiems daiktams arba vienam. Trumpinant laiką, prieš ištrinant senesnius įrašus paklausiama. Inventorius gali būti skaitomas savaime kas 24 valandas, todėl nepraleidžiama nė viena diena.
- **Diagramos** – kainų ir vertės – dabar siūlo ir 3, 7 bei 14 dienų ir 6 mėnesius.

### Parduokite visą inventorių savo tempu (3.2.5)

- **Greitį nustatote jūs:** prieš prasidedant pardavimui peržiūroje klausiama, kaip dažnai pateikti daiktą: kas 5, 10, 15, 30 ar 60 sekundžių arba bet kokį skaičių nuo 2 sekundžių iki 1 valandos (iš pradžių 10). Iškart matote, kiek viskas užtruks ir kada bus baigta.
- **Kad Steam Guard spėtų:** jei norite, po tam tikro daiktų skaičiaus padaroma ilgesnė pertrauka, palaukiama, kol per daug pasiūlymų dar nepatvirtinta, ir pasirenkama tvarka (kaip sąraše, pirma brangiausi ar pigiausi, žaidimas po žaidimo). Patvirtinate vis tiek jūs, programėlėje Steam.
- **Pristabdykite bet kada:** juosta rodo, kas pateikta, kada eis kitas daiktas ir kiek dar truks. Galite pristabdyti, tęsti, sustabdyti arba pakeisti greitį viduryje. Kas jau pateikta, lieka pateikta.
- **Android ir iPhone:** kol kompiuteris parduoda, pradžios puslapis rodo tą patį su pauze, sustabdymu ir greičiu. Telefonas niekada nepradeda pardavimo ir niekada jo nepatvirtina.

## 🧩 Pirkite trūkstamas korteles (3.2.7)
Apskaičiuoja, kiek kiekvienos kortelės dar reikia iki pasirinkto ženkliuko lygio, ir atidaro Steam puslapį su jau įrašytais skaičiais. Mygtuką ten spaudžiate patys; programa niekada nieko neperka.

- **Tinkamas kiekvienos kortelės skaičius:** 5 lygio ženkliukui kiekvienos reikia penkių. Turėdami 5 iš 10 kortelių, gaunate po penkias kiekvienos trūkstamos ir po keturias kiekvienos turimos. Papildomi egzemplioriai ir jau turimi ženkliuko lygiai atimami.
- **Vienas rinkinys arba daug iškart:** rinkinius pasirinkite ranka arba priimkite pasiūlymą, pavyzdžiui, tik pradėti rinkiniai, tik žaidimai su tam tikru valandų skaičiumi, tik tiek rinkinių arba tik iki biudžeto. Rinkinius su viena labai brangia kortele galima praleisti.
- Steam puslapyje patikrinkite kainas ir paspauskite mygtuką. Steam pateikia pirkimo užsakymus, todėl jūsų Steam piniginėje turi pakakti pinigų. Pirktų kortelių savaitę negalima parduoti ar mainyti. Dar atviri pirkimo užsakymai čia neskaičiuojami.
- **Kur tai rasti:** mygtukas „Pirkti trūkstamas korteles“ inventoriuje, tarp nemokamų įrankių ir lange *Inventorius, ženkliukai ir turgus*. „Į Steam krepšelį“ atidaro Steam puslapį su viskuo užpildytu; jei netelpa į vieną puslapį, puslapiai eina vienas po kito.
- **Ir sistemoje Android bei iPhone:** „Pirkti trūkstamas korteles“ statistikoje ir kolekcinių kortelių puslapyje. Skaičiuoja kompiuteris, o telefonas atidaro Steam puslapį savo naršyklėje, kurioje turite būti prisijungę.
- **Visi, ne tik pirmi dešimt:** kompiuteris dabar po truputį skaito visų tinkamų rinkinių kainas, nesvarbu, ar telefonas atidarytas. Steam jis klausia pakankamai lėtai, todėl ilgas sąrašas trunka kelias valandas, o paleistas iš naujo tęsia ten, kur sustojo. (3.9.8)
- **Sena kaina lieka matoma, su data:** anksčiau po šešių valandų ji dingdavo ir grįždavo kaip „kaina nežinoma“. Krepšelis ir toliau niekada nepildomas senomis kainomis; kompiuteris pirma iš naujo paklausia Steam. (3.9.8)
- **Matote, kiek pažengta:** kompiuteris ir telefonas rodo, pavyzdžiui, „120 iš 507“ ir pasako, kodėl kainos dar trūksta. (3.9.8)
- **Užbaikite, ką pradėjote:** sąrašas dabar rodo tik tai, ko dar trūksta kitam kiekvieno rinkinio ženkliukui, todėl iš 22 rinkinio kortelių lieka sauja. Skaičius iki pasirinkto ženkliuko lygio – už vieno bakstelėjimo. (4.0.1)
- **Rikiuokite savaip:** mažiausiai trūkstamų kortelių, pigiausi, daugiausia žaisti arba pagal pavadinimą, dabar ir telefone. (4.0.1)
- **Ką tai duoda:** puslapis pasako, kiek ženkliukų ir maždaug kiek pinigų reikia kitam Steam lygiui ir kiek XP duoda visi atviri rinkiniai kartu. Pilni rinkiniai ir kortelės, kurios dar krenta nemokamai, skaičiuojami atskirai. (4.0.1)

## 🏅 Jūsų Steam lygis ir pigiausias kelias aukštyn (3.3.5)

- **Kur esate:** langas „Steam lygis“ kortelėje „Nemokami paketai“ rodo jūsų lygį, XP ir kiek dar trūksta. Jis taip pat pasako, iš kur jūsų XP ir ką duoda aukštesnis lygis: daugiau vietos draugų sąraše, naują vitriną kas dešimt lygių ir dažnesnius kortelių pakelius.
- **Pigiausias kelias aukštyn:** pasirinkite kitą lygį, kitą apvalią dešimtį arba savo lygį. Programa parenka ženkliukus, kurių trūkstamos kortelės kainuoja mažiausiai, pirmiausia pateikia tuos, kuriuos galite pagaminti nemokamai iš turimų kortelių, ir sudeda kainą.
- **Jūsų taisyklės:** kainos riba vienam ženkliuko lygiui ir viskam kartu, iki kokio lygio gali kilti ženkliukas, su blizgančiomis kortelėmis ar be jų. Žaidimai, iš kurių jums dar krenta kortelės, praleidžiami, nebent norite juos įtraukti.
- **Niekas neperkama savaime:** atsidaro pačios Steam puslapis su trūkstamomis kortelėmis, ir mygtuką paspaudžiate jūs. Prieš kitą pirkimą tas rinkinys perskaitomas iš naujo, todėl niekas neperkama du kartus.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Steam lygis“ rodo lygį, tikslą ir sąrašą. Telefonai, kuriems leista valdyti kompiuterį, gali liepti dar kartą paklausti Steam ir ieškoti pigesnių rinkinių. Kompiuteryje pasirenkate, kurie telefonai tai mato.
- Reikia jūsų Steam Web API rakto ir viešo profilio, o keliui su kortelėmis – prisijungimo Steam svetainėje. Jei norite, programa reguliariai pažiūri ir praneša apie kiekvieną naują lygį; tai išjungta, kol neįjungiate.
- **Nebėra tuščio sąrašo be žodžio (3.7.5):** jei kelias iki kito lygio nieko nesiūlo, kompiuterio programa ir telefono programėlė dabar pasako, kodėl ir kas padėtų, pavyzdžiui, kad ženkliukai jau užbaigti arba kad žaidimuose dar iškrenta nemokamų kortelių. Jei Steam puslapį vėl perstatys, jos pasakys ir tai.

## 🩺 Steam patikra pastebi, kai Steam ką nors pakeičia (3.3.7)

- **Ką ji daro:** Steam kartais perdaro savo puslapius nė žodžio netarusi, ir tada koks nors šios programos sąrašas lieka tuščias. Langas „Steam patikra“ kortelėje „Nemokami paketai“ užduoda Steam tuos 26 klausimus, kuriuos programa užduoda ir šiaip, ir prie kiekvieno parodo, ar atsakymas toks, kokio laukta, ir kam jo reikia.
- **Ji pasako, kas iš tikrųjų blogai:** ar Steam ką nors pakeitė, ar baigėsi jūsų prisijungimas, ar nepriimtas Web API raktas, ar jūsų profilis privatus, ar Steam tiesiog trumpam neveikia? Prie kiekvienos eilutės – paaiškinimas paprastais žodžiais ir tai, ką galite padaryti.
- **Ataskaita, kurią galima nukopijuoti:** vienas mygtukas rezultatą nukopijuoja kaip tekstą, kad taisyti būtų galima pradėti reikiamoje vietoje. Joje nėra nei rakto, nei paskyros pavadinimo, nei nieko iš jūsų atsakymų.
- **Jei norite, pati:** programa reguliariai pažiūri ir praneša, kai Steam atsako kitaip, ir dar kartą, kai vėl veikia. Ji prabyla tik tada, kai antras žvilgsnis randa tą patį, todėl trumpas žagtelėjimas lieka be garso. Tai išjungta, kol neįjungiate.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Steam patikra“ rodo kiekvieną eilutę, pirmiausia tas, kurias verta peržiūrėti. Telefonai, kuriems leista valdyti kompiuterį, gali pradėti patikrą. Kompiuteryje pasirenkate, kurie telefonai ją mato.
- Ji tik skaito: nieko neperkama, neparduodama ir nekeičiama. Klausimai, kuriems reikia jūsų rakto ar prisijungimo, praleidžiami, kai jų nėra, o kiekvieną galite atžymėti.

## 💖 Norų sąrašas ir pasiūlymų įspėjimas (0.7.5)
*Norų sąrašas …* nemokamų paketų kortelėje: jūsų norų sąrašas su šios dienos kainomis, nuolaidomis ir išpardavimo pabaiga. **Pasiūlymų įspėjimas** tikrina kas N valandų (`wishlist_check_hours`) ir įrašo žurnalo eilutę, kai žaidimas pasiekia jūsų mažiausią nuolaidą (`wishlist_min_discount`, numatyta 50 %) ar kainos ribą (`wishlist_max_price`). Apie kiekvieną kainą pranešama vieną kartą.

### Pageidaujamos kainos jūsų norų sąrašui (3.3.3)

- **Pasakykite savo kainą:** kiekvienas norų sąrašo žaidimas gali turėti savo kainą, mažiausią nuolaidą arba „tik už mažiausią kainą“. Kai tai išsipildo, gaunate žinią. Visiems kitiems žaidimams galioja jūsų bendros taisyklės, o atskirus galima nutildyti.
- **Ar tikrai pigu?** Sąrašas šalia šiandienos kainos rodo mažiausią kainą. Su jūsų pačių nemokamu IsThereAnyDeal raktu tai mažiausia kaina, kokios Steam kada nors prašė; be jo programa naudoja kainas, kurias matė pati.
- **Pasakoma vieną kartą ir laiku:** pranešimas kompiuteryje, telefone ir, jei norite, Discord bei panašiai, apie kiekvieną pasiūlymą vieną kartą. Jei norite, gaunate ir priminimą likus kelioms valandoms iki pasiūlymo pabaigos. Iki šiol būdavo tik eilutė žurnale. Programa niekada nieko neperka.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Norų sąrašas ir nuolaidų įspėjimas“ rodo kainas, mažiausias kainas ir pasiūlymų pabaigą, su paieška ir filtrais. Telefonai, kuriems leista valdyti kompiuterį, gali ten nustatyti pageidaujamas kainas. Kompiuteryje pasirenkate, kurie telefonai mato sąrašą, o telefonas nieko nesaugo.

## 📅 Išleidimo kalendorius (2.8.1)
Rodo, kada pasirodo jūsų Steam norų sąrašo žaidimai, ir praneša iš anksto. Vieniems žaidimams Steam nurodo tikslią dieną, kitiems tik mėnesį, ketvirtį ar metus; šie yra po mėnesiu, nes dienos kalendorius niekada neišgalvoja. Prisijungti nereikia, bet norų sąrašas turi būti viešas arba įvestas Web API raktas.

- **Norų sąrašas kaip kalendorius:** *Nemokami paketai → Išleidimo kalendorius* rodo kiekvieną žaidimą jo pasirodymo dieną, su paveikslėliu, mėnuo po mėnesio arba kaip sąrašą su atgaliniu skaičiavimu. Vienas spustelėjimas atidaro parduotuvės puslapį.
- **Praneša laiku:** gaunate pranešimą dieną prieš, kai žaidimas pasirodo, kai paskelbiama data ir kai ji nukeliama. Kompiuteryje, telefone ir, jei norite, Discord bei panašiai. Atskirus žaidimus galima nutildyti.
- **Dienos niekada neišgalvojamos:** jei Steam nurodo tik mėnesį, ketvirtį ar metus, žaidimas rodomas po mėnesiu, o ne išgalvotą dieną.
- **Pasiimkite su savimi:** visas tikslias dienas galima išsaugoti kaip kalendoriaus failą programoms Google Calendar, Outlook ar telefonui. Prisijungti nereikia, bet norų sąrašas turi būti viešas arba įvestas Web API raktas.

## 📰 Jūsų žaidimų naujienos (3.2.4)
Pataisymų aprašai ir naujienos iš jūsų žaidimų kūrėjų, kaip juos skelbia Steam. Nei prisijungti, nei rakto nereikia. Steam klausiama žaidimas po žaidimo: dažnai apie tai, ką žaidžiate, retai apie visa kita.

- **Vienas sąrašas visiems žaidimams:** mygtukas „Jūsų žaidimų naujienos“ puslapyje *Statistika* rodo jūsų turimų žaidimų pataisų aprašymus ir pranešimus, naujausius viršuje. Tik pataisų aprašymai, tik neskaityti, tik žaidimai su žvaigždute arba paieška. Tekstą skaitote čia pat programoje, savo kalba, jei kūrėjai jį išvertė. Dešiniuoju mygtuku spustelėjus veikiantį žaidimą atsidaro jo paties naujienos.
- **Praneša, kai norite:** mėgstamiems žaidimams duokite žvaigždutę, ir gausite pranešimą, kai pasirodys kas nors nauja, kompiuteryje, telefone ir, jei norite, Discord bei panašiai. Keli įrašai surenkami į vieną pranešimą.
- **Steam neapkraunama:** be prisijungimo ir be rakto. Programa klausia žaidimas po žaidimo, ne daugiau kaip 240 kartų per valandą: dažnai apie tai, ką žaidžiate, retai apie visa kita. Didelei bibliotekai reikia dienos ar dviejų, kol apie kiekvieną žaidimą paklausiama kartą. Kaip dažnai ir apie kuriuos žaidimus, galima nustatyti.
- **Android ir iPhone:** tas pats sąrašas atidaromas iš programėlės puslapio *Biblioteka*, o kiekvieno žaidimo puslapis veda į jo naujienas. Kas perskaityta viename įrenginyje, perskaityta visuose.

## 🔑 Raktų panaudojimas (0.7.4)
Įklijuokite daug Steam raktų iškart; programa juos panaudoja po vieną ir paiso Steam ribos. Rezultatų sąrašas (`keys_redeemed.json`) raktus laiko tik **uždengtus**.

## 💾 Išsaugojimai (0.7.8)
Išvardija visus šio kompiuterio žaidimus su Steam Cloud išsaugojimais. Pasirinktų ar visų žaidimų atsargines kopijas darykite kaip ZIP, laikykite N naujausių kiekvienam žaidimui (`savegame_keep`), atkurkite bet kurią kopiją. Prieš kiekvieną atkūrimą pirma nukopijuojami dabartiniai failai. Norėdami perkelti išsaugojimus į kitą kompiuterį: nukopijuokite atsarginių kopijų aplanką, pasirinkite jį ten ir atkurkite.

**Išsaugojimų vietos be Steam Cloud (1.3.9):** su Ludusavi duomenų baze (atviras sąrašas, parsiunčiamas paprašius, laikomas podėlyje, kas savaitę atnaujinamas pagal ETag) langas randa ir išsaugojimus aplankuose AppData, Documents, žaidimo aplanke bei registre. Kiekviena vieta įrašoma perkeliamai (`<winAppData>/…`), todėl atkurti pavyksta ir kitame kompiuteryje. Parinktys: kurie žaidimai, išsaugojimų ar nustatymų vietos, kitos sistemos, Proton, registras, saugikliai, daugiau žaidimų aplankų – paprastas rodinys ir „Išplėstiniai“. Licencija: Ludusavi Manifest MIT, duomenys PCGamingWiki CC BY-NC-SA 3.0.

**Išsaugojimų rengyklė (1.4.1):** *✏ Redaguoti išsaugojimą…* atidaro pasirinkto žaidimo išsaugojimų failus ir keičia pavienes reikšmes: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs registre ir gzip/zlib supakuotus išsaugojimus jų pačių formatu, visa kita – šešioliktainiu rodiniu (skaičių ir teksto paieška, baitų keitimas). Įrašomos tik pakeistos reikšmės, visa kita lieka baitas į baitą. Prieš kiekvieną įrašymą failas nukopijuojamas į `savegames/editor/<AppID>/` (*Anuliuoti* jį sugrąžina); jei žaidimas tuo metu failą pakeitė, niekas neįrašoma. Pirma uždarykite žaidimą. 22 parinktys (`save_editor_*`).

**Nauja pagrindinė kortelė *💾 Išsaugojimai* (1.4.7):** visi jūsų bibliotekos žaidimai viename sąraše, šalia – šiame kompiuteryje rasti išsaugojimai (Steam Cloud aplankai ir Ludusavi vietos): šaltinis, failai, dydis, paskutinis pakeitimas ir jau padarytos kopijos. Ieškokite pagal pavadinimą ar AppID, rodykite visus žaidimus, tik turinčius išsaugojimų arba tik neturinčius, rikiuokite pagal pavadinimą, paskutinį pakeitimą, dydį ar AppID – nesvarbu, kas idlinama. *✏ Redaguoti išsaugojimą…*, *💾 Daryti atsarginę kopiją dabar*, *📂 Atidaryti aplanką* ir *Rodyti vietas* veikia pasirinktam žaidimui; *📄 Atidaryti bet kurį failą…* atidaro paieškos nerastą išsaugojimą. Anksčiau rengyklė slypėjo per keturis spustelėjimus, skiltyje *Nustatymai → Priedai → Išsaugojimai*. *✏ Redaguoti išsaugojimą…* iškart atidaro to žaidimo rengyklę, *🗂 Išsaugojimai …* – kopijų langą su jau pasirinktu žaidimu. Nustatoma: ieškoti savaime atidarius kortelę, rodyti ir bibliotekoje nesančių žaidimų išsaugojimus, rodyti kopijas ir ką daro dvigubas spustelėjimas (redaguoti, rodyti vietas, atidaryti aplanką, kopijuoti). Saugoma faile `config.json` (`savetab_*`).

**Išsaugojimai paprastais žodžiais, kodų meniu ir modifikacijos (1.5.7):**
- **Pinigai vietoj abrakadabros:** pinigai, patirtis, sausainiai ar sferos rodomi kaip aiškios vertės su greitaisiais mygtukais (+1 000 000, ×10, maks.) ir paruoštais kodais, tokiais kaip „viską sutaisyti“ ar „visi įgūdžiai“. Pirmieji žaidimai: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Kodai ir paprasta kalba:** šis naujas mygtukas išsaugojimų kortelėje išvardija ir pačiuose žaidimuose esančius kodus, konsolės komandas bei paleidimo parametrus (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, iš viso 20 žaidimų) ir įdeda paruoštą išsaugojimą (Tomb Raider 2013, Just Cause 2).
- **Modifikacijos iš jų pačių GitHub saugyklos:** įdiegiamos, atnaujinamos ir pašalinamos vienu spustelėjimu, pirmoji – Buckshot Mod Menu. Diegyklė paleidžiama tik tada, kai jos kontrolinė suma sutampa su GitHub nurodyta.
- **Tik be interneto:** internetiniai žaidimai ir žaidimai su anti-cheat lieka užrakinti. Prieš pakeitimą kiekvienas išsaugojimas nukopijuojamas, o paskui dar kartą perskaitomas. Sunkvežimių vertės patikrintos su tikrais išsaugojimais, bet dar ne veikiančiame žaidime. Parinktys: `cheats_*` faile `config.json`, galima pridėti ir savo žaidimų aprašymus.

**Ne iš Steam įsigytų žaidimų išsaugojimai, saugesni registro išsaugojimai (2.5.5):**
- **Ne Steam žaidimai:** kortelė *Išsaugojimai* dabar randa ir žaidimų, kuriuos patys pridėjote prie Steam, bei jūsų nurodytuose aplankuose esančių žaidimų išsaugojimus. Ji ieško jų Ludusavi duomenų bazėje (apie 2 700 žaidimų, kurių Steam nėra, ir tie, kurie yra dar ir kitur).
- **Savi žaidimai:** viskam, ko nežino joks sąrašas, įrašykite pavadinimą ir pasirinkite aplankus ar failus. Kopijavimas ir grąžinimas veikia kaip su kiekvienu kitu žaidimu. Ištisi diskai ir tokie aplankai kaip „Dokumentai“ nepriimami.
- **Registro išsaugojimai grąžinami saugiai:** prieš grąžinant dabar nukopijuojami ir esami registro raktai, o klausimas raktus išvardija. Rašomi tik tie raktai, kuriuos duomenų bazė priskiria šiam žaidimui; visa kita, kas yra kopijoje, lieka nuošaly. Jei kuri nors kopijos dalis sugadinta, nekeičiama visiškai nieko.
- **Nebėra pusinių verčių:** Unity žaidimai kai kuriuos skaičius saugo neįprasta forma, kurią kopijos perkirsdavo pusiau. Dabar jie išlaikomi baitas į baitą. Naujos parinktys: ir visų naudotojų raktai, palikti naujesnes vertes arba grąžinti tiksliai, dydžio riba. Sistemoje Linux per Proton veikiančių žaidimų registro išsaugojimai kol kas neapimami.

### Išsaugojimai, kopijuojami savaime (3.3.4)

- **Žaidei, baigei, išsaugota:** baigus žaisti programa nukopijuoja žaidimo išsaugojimus. Pirma ji palygina juos su paskutine kopija, todėl niekas nekopijuojama dukart, jei niekas nepasikeitė.
- **Ji pati susitvarko:** lieka penkios savaiminės kiekvieno žaidimo kopijos arba tiek, kiek norite. Galite nustatyti ir amžių bei užimamos vietos ribą. Naujausia visada lieka, o jūsų ranka padarytos kopijos taip niekada netrinamos.
- **Jūsų taisyklės:** visi žaidimai, tik kai kurie arba visi, išskyrus kai kuriuos. Jei norite, kopijuojama ir žaidimui pasileidžiant arba kas kelias minutes žaidžiant. Mygtukas „Kopijuoti, kas pasikeitė“ tai padaro iškart visiems žaidimams. Apie tai išgirstate tik kai kas nors nepavyksta, po kiekvienos kopijos arba niekada.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Išsaugojimai“ rodo, kurie žaidimai turi kopijų, iš kada ir kokio dydžio. Telefonai, kuriems leista valdyti kompiuterį, gali ten pradėti kopijavimą. Joks failas niekada nekeliauja į telefoną, o kopijos sugrąžinamos tik kompiuteryje.
- Veikia, kol veikia programa, žaidimams, kuriuos paleidžiate per Steam. Sistemoje Mac Steam nesako, kuris žaidimas veikia, todėl ten veikia tik mygtukas. Išjungta, kol neįjungiate nustatymuose.

## 💽 Vieta diske ir diegimai (0.7.6)
Visi Steam bibliotekų aplankai su laisva vieta, visi įdiegti žaidimai pagal dydį ir paskutinio žaidimo datą, *atidaryti aplanką*, *Išdiegti programoje Steam …*. **Likučiai** (šešėliuoklių podėlis, Workshop failai, nutraukti dingusių žaidimų atsisiuntimai) keliauja tik į **šiukšlinę** – niekada neištrinami negrįžtamai, niekada neliečiamas žaidimo aplankas.

### Kuriuos žaidimus galima pašalinti, kai diskas pilnas (3.4.0)

- **Idlinti – ne žaisti:** Steam prie kiekvieno idlinto žaidimo rašo „paskutinį kartą žaista: šiandien“. Programa pirma atima savo pačios idlinimą, todėl matote, ko iš tikrųjų nelietėte metų metus.
- **Tik tiek, kiek reikia:** pasakote, kiek GB turi būti laisva. Programa pažymi būtent tiek žaidimų, kiek tam pakanka, pirmiausia didelius ir seniai nežaistus, o dar prieš tai įskaičiuoja tai, ką Steam pamiršo ištrinti.
- **Šalina pati Steam:** jūs pasirenkate, Steam dėl kiekvieno žaidimo paklausia dar kartą. Sąraše matyti, kurių žaidimų išsaugojimai turi kopiją, o vienas mygtukas pirma padaro trūkstamas. Žaidimą galite idlinti ir jo neįdiegę.
- **Jūsų taisyklės:** įspėti, kai lieka mažiau nei tam tikras GB skaičius ar disko dalis; pirma siūlyti didžiausius, seniausiai nežaistus ar mažiausiai žaistus; neseniai žaisti, nauji ir dažnai žaidžiami žaidimai lieka; atskirus žaidimus ir diskus galima praleisti visam laikui.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Atlaisvinti vietos“ rodo kiekvieną diską ir tą patį sąrašą. Telefonai, kuriems leista valdyti kompiuterį, gali žaidimą apsaugoti. Iš telefono nieko pašalinti negalima.
- Sąrašas yra lange „Diegimas ir vieta diske“, kortelėje „Atlaisvinti vietos“. Pranešimas apie beveik pilną diską išjungtas, kol jo neįjungiate nustatymuose, skiltyje „Atlaisvinti vietos pilnuose diskuose“. Atimti galima tik tą idlinimą, kurį ši programa užsirašė.

## 🗂 Kolekcijų tvarkymas (0.8.0, nebūtina)
Sukuria papildomas Steam kolekcijas pagal jūsų pažymėtas taisykles: žanras, žaidimo laiko grupės, įdiegta, nemokamos licencijos, 100 % pasiekimų. **Iš pradžių nevyksta nieko.** Jūsų pačių kolekcijos niekada neliečiamos – programa rašo tik kolekcijas su savo pavadinimo pradžia (`SIA · `). Steam turi būti uždaryta; pirma padaroma kopija, *Atkurti atsarginę kopiją …* viską anuliuoja.

### Kolekcijos, pačios pasipildančios pagal taisykles (1.5.3)
- **„Visos demonstracinės versijos“, „visi su 100 % pasiekimų“, „viskas, įvertinta 90 % ar geriau“:** lange *🏷 Tvarkyti kolekcijas …* kiekviena taisyklė pripildo vieną Steam kolekciją – arba po vieną kiekvienam žanrui, pagrindinei žymai, įvertinimui, tipui, išleidimo metams ar kūrėjui.
- **Šablonai ir taisyklių rengyklė:** 16 paruoštų taisyklių skiltyje *Iš šablono* arba savos iš 28 sąlygų (tipas, žanras, žymos, įvertinimas, pasiekimai, žaidimo laikas, kaina, Steam Deck, savos kolekcijos …), jungiamos „visos“ arba „bent viena iš jų“. Mažiausias dydis, „tik 20 geriausių“ ir išimtys yra skiltyje *Išplėstiniai*; tinkamų žaidimų skaičius rodomas gyvai.
- **Nieko be peržiūros ir kopijos:** peržiūra įvardija kiekvieną žaidimą, kuris ateina (＋) ar išeina (−), įrašomos tik pasikeitusios kolekcijos, o kopija pirma palyginama su originalu. Kol parduotuvės duomenų trūksta, rašymas užrakintas. Jūsų pačių kolekcijos niekada neliečiamos.
- **Kolekcijų taisyklėse (1.9.0):** perėjimo laikas, jau sužaista jo dalis, dienos nuo paskutinio žaidimo ir ProtonDB yra naujos sąlygos, todėl „Steam Deck patvirtinta ir trumpiau nei 10 valandų“ telpa į vieną taisyklę. Tarp naujų šablonų yra *Įveikta* (100 % pasiekimų ir žaista ilgiau, nei trunka perėjimas) bei *Mesti* (pradėta, nebaigta ir mėnesių mėnesius neliesta). ProtonDB klausiama po vieną žaidimą ir tik tų, kurie atitinka visas kitas sąlygas. Atsakymai išsaugomi. Kol kurio nors įvertinimo trūksta, kolekcijų rašymas lieka užrakintas, kad joks žaidimas neiškristų per klaidą. Perėjimo laikai ateina iš IGDB su jūsų nemokamu raktu arba iš jūsų pačių įrašytų laikų.

## 🧹 Steam likučiai
Pašalina tuščius `shadercache` aplankus ir našlaičius išdiegtų žaidimų registro raktus (iš pradžių įjungta, `cleanup_steam_leftovers`). Mygtukai *Išvalyti Steam likučius dabar* ir *Paleisti Steam iš naujo*.

## 👥 Steam paskyros (1.5.9)
- **Vienas spustelėjimas vietoj prisijungimo:** *Nustatymai → Steam paskyros* išvardija paskyras, kurias Steam šiame kompiuteryje jau prisimena. Programa sustabdo, kas veikia, uždaro Steam, nustato kitą paskyrą ir vėl paleidžia Steam. Slaptažodžiai niekada neskaitomi, neprašomi ir nesaugomi.
- **Kiekviena paskyra išlaiko savo dalykus:** užbaigti žaidimai, nemokamų paketų istorija, žaidimo laiko ir pasiekimų nustatymai, išimtys, Web API raktas ir parduotuvės prisijungimas priklauso vienai paskyrai ir grįžta, kai grįžtate jūs. Pasirenkate, kas laikoma atskirai. Jei paskyrą perjungia viena programa, kita seka paskui.
- **Niekas neprarandama:** prieš kiekvieną perjungimą abu Steam nustatymai nukopijuojami ir grąžinami, jei kas nors nepavyksta, avarijos nutrauktas perjungimas užbaigiamas kitą kartą paleidus, o paskui programa patikrina, kas iš tikrųjų prisijungė.
- **Perjungus** iš pradžių niekas nepasileidžia; jei norite – tai, kas veikė prieš tai, arba tai, kas toje paskyroje veikė paskutinį kartą. Skiltyje *Išplėstiniai*: laukimo laikai, kopijų skaičius, neprisijungus veikiantis režimas, sumažinta paleidžiama Steam, rodomi prisijungimo vardai (`account_*` faile `config.json`).
- Pridėkite paskyrą: programoje Steam pasirinkite „Keisti paskyrą“ (ne „Atsijungti“), vieną kartą prisijunkite ir pažymėkite „Prisiminti mane“.

## 🎪 Steam renginiai (1.6.2)
- **Kas vyksta ir kas dar laukia:** *Nustatymai → Steam renginiai* rodo dabartinį Steam išpardavimą, kiek jo nemokamų daiktų jau turite, kas padaryta šiandien ir artimiausių išpardavimų, festivalių bei Next Fest datas.
- **Pirmiausia – priminimas:** iš pradžių programa tik praneša, šiame kompiuteryje ir telefone, kiekvieną pranešimą vieną kartą. Jei leidžiate, ji kasdien pereina jūsų atradimų eilę, bet tik tada, kai išpardavimas už tai ką nors duoda, ir su pauze po kiekvieno žaidimo. Ji paima ir nemokamą dienos lipduką, jei išpardavimas tokį turi.
- **Niekada pinigų, taškų ar balsų:** nieko neperkama, taškai neleidžiami, o balsas Steam apdovanojimuose lieka jūsų. Eilės žaidimai paskui laikomi peržiūrėtais. Jei Steam ką nors pakeičia, programa tai pasako ir sustoja, užuot spėliojusi.
- **Daug parinkčių** skiltyje *Išplėstiniai*: kuri eilė, kiek per dieną, pauzė, paros laikas, kurie pranešimai, prieš kiek dienų (`event_*` faile `config.json`). Abi programos dalijasi pažanga, todėl niekas nedaroma du kartus. Patikrinta su imituota Steam; žingsniai, kuriems reikia prisijungimo, tikroje paskyroje dar neveikė.
- Telefonui reikia programėlės versijos 1.6.2, o pranešimą jis rodo kompiuterio programos kalba. Pagalbininkas veikia abiejų programų languose, bet ne serverio režimu.

## 📸 Ekrano kopijos ir Workshop failai viename lange (1.6.3)
- **Kiekviena ekrano kopija šiame kompiuteryje:** surikiuota pagal žaidimą, su peržiūra, paieška, filtrais ir dydžiu. Žaidimų pavadinimai ateina iš jūsų kompiuterio, todėl tai veikia ir be interneto.
- **Trinama su apsauga:** Steam turi būti uždaryta, programa pirma paklausia, o kiekvienas paveikslėlis patenka į atsarginį ZIP. Vienas spustelėjimas viską grąžina, kartu su įrašu Steam sąraše.
- **Eksportuoti ir pridėti:** išsaugokite paveikslėlius kaip ZIP arba aplanką su skaitomais pavadinimais arba įdėkite savo PNG ir JPG paveikslėlius į Steam ekrano kopijų sąrašą. Programa nieko neįkelia ir neskelbia, tai darote patys programoje Steam.
- **Workshop:** kiekvienas parsiųstas daiktas su pavadinimu, dydžiu ir būsena: naujausias, laukia naujesnė versija, trūksta, pašalintas iš Workshop. Nebeįdiegtų žaidimų likučiai po klausimo keliauja į šiukšlinę.
- **Parinktys:** `shots_*` ir `workshop_*` faile `config.json`. Kol kas išbandyta tik su išgalvotais Steam aplankais, ne su tikru.

### Ekrano kopijos pačios nukopijuojamos į jūsų aplanką (3.3.8)

- **Paspauskite F12, žaiskite toliau, raskite vėl:** Steam slepia ekrano kopijas aplankuose, kurių pavadinimai – skaičiai. Baigus žaisti, programa kiekvienos naujos kopiją įdeda į jūsų aplanką su skaitomu pavadinimu, pavyzdžiui, „Half-Life 2 2026-12-28 21-04-10.jpg“, ir atskiru aplanku kiekvienam žaidimui.
- **Pakeliui ir atsarginė kopija debesyje:** pasirinkite aplanką, kurį sinchronizuoja Proton Drive, OneDrive ar kita paslauga, ir paveikslėliai atsidurs ir ten. Pati programa nieko neįkelia.
- **Originalai lieka tokie, kokie yra:** Steam aplankas tik skaitomas, o jūsų aplanke niekada nieko netrinama ir nekeičiama. Jau esantis paveikslėlis nekopijuojamas antrą kartą, o jūsų išmesta kopija nebegrįžta.
- **Jūsų taisyklės:** visi žaidimai, tik kai kurie arba visi, išskyrus kai kuriuos; rikiuojama pagal žaidimą, metus ar mėnesį; ir jau turimi paveikslėliai, arba tik nauji. Programa palieka diske laisvos vietos, 1000 MB, jei nepasirinkote kitaip, ir prabyla tik tada, kai kas nors nepavyksta.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Ekrano kopijos“ rodo, kiek paveikslėlių turi kiekvienas žaidimas ir kiek jų nukopijuota. Telefonai, kuriems leista valdyti kompiuterį, gali liepti nukopijuoti naujus. Mažos peržiūros telefone išjungtos, kol jų neleidžiate kompiuteryje, nes ekrano kopijose gali matytis pokalbiai ar vardai.
- Veikia, kol veikia programa, ir yra išjungta, kol neįjungiate nustatymuose, skiltyje „Savaime kopijuoti ekrano kopijas“, arba lange „Ekrano kopijos ir Workshop“. Paslėptų žaidimų paveikslėliai praleidžiami, nebent jų norite.

## 🖼️ Visos Steam parduotuvės paveikslai iš anksto (1.7.4)
- **Visa parduotuvė jūsų diske:** nustatymų parinktis visų Steam parduotuvės puslapių paveikslėlius įkelia į vieną failą. Parduotuvės paieška ir nemokami paketai tada paveikslėlius rodo iškart, net be interneto. Iš pradžių išjungta.
- **Dydį žinote dar prieš pradėdami:** programa įkelia kelis tikrus paveikslėlius ir pasako, kiek vietos ir laiko reikės likusiems. Išmatuota 2026 m. gruodį visai parduotuvei: apie 12 GB įprastu dydžiu, 3 GB mažu, 25 GB dideliu, kelios valandos fone.
- **Renkatės jūs:** visa parduotuvė, tik jūsų biblioteka ar tik norų sąrašas; žaidimai, DLC, demonstracinės versijos ir kita; paveikslėlių dydis, aplankas, riba GB, greitis ir paros laikas (`spic_*`). Kol žaidžiate patys, daroma pauzė.
- **Sustabdyti ir tęsti:** pristabdykite bet kada, o paleidus iš naujo tęsiama ten, kur sustota. Abi programos dalijasi failu ir niekada neįkelia to paties paveikslėlio dukart. Prieš trinant visada paklausiama.
- **Daugiau atminties paveikslams:** 256 MB vietoj 64, iki 8 GB (`qt_pic_memory_mb`).

## 🗃️ Metų apžvalga (1.9.8)
- **Jūsų kompiuterio asmens byla:** mygtukas *Metų apžvalga* statistikos puslapyje atidaro bylą su penkiais puslapiais: darbo laiko kortelė, pamainos, budėjimai, apdovanojimai, rekomendacija. Kiekvieną puslapį galima išsaugoti kaip paveikslėlį.
- **Tik tai, kas įrodyta:** ji skaičiuoja užrašytas eigas ir atrakinimo laikus iš Steam, nieko nespėlioja ir pasako, nuo kurios dienos yra duomenų. Paleista pirmą kartą ji perskaito senesnes eigas iš pačios programos žurnalo. Kai yra kelios Steam paskyros, tai praleidžiama, nes žurnalas nesako, kieno eiga tai buvo.
- **Abi programos tai užrašo:** kada kuris žaidimas veikė ir kada paimtas nemokamas paketas, dabar visam laikui lieka viename mažame kiekvienų metų faile duomenų aplanke (`play_history_2026.json`). Jis lieka jūsų kompiuteryje.
- **Šešios parinktys:** pavyzdžiui, žaidimų skaičius sąraše, žaidimų pavadinimų slėpimas arba paprasti sakiniai vietoj pamerkimo akimi.

**Steam Replay (2.6.8)**

- **Šeštas puslapis „Steam Replay“:** metų apžvalga dabar rodo ir tai, ką suskaičiavo pati Steam: valandas, žaidimus, pasiekimus, dienas iš eilės, valandas per mėnesį ir daugiausia žaistus žaidimus – greta to, ką užrašė programa.
- **Nieko apytikrio:** Steam skaičiuoja nuo sausio 1 d. iki gruodžio 14 d. visuose jūsų įrenginiuose, programa – tik tai, ką paleido šiame kompiuteryje. Puslapis tai pasako. Jei Steam skaičių neduoda, paaiškinama kodėl, o mygtukas atidaro Replay pačios Steam puslapyje.
- **Sąžininga pastaba:** skaitymas išbandytas su tikrais viešais Replay. Privačiam Replay reikia jūsų Steam prisijungimo arba Web API rakto; tai kol kas išbandyta tik su imituota Steam.

## 🏆 Trofėjų spinta su rečiausiais jūsų pasiekimais (3.4.3)

- **Rečiausi pirmi:** Steam rodo, koks retas pasiekimas, tik kiekvienam žaidimui atskirai. „Trofėjų spinta“ visos jūsų bibliotekos atrakintus pasiekimus sudeda į vieną sąrašą su dalimi žaidėjų, kurie kiekvieną jų turi.
- **Taškai:** kuo rečiau, tuo daugiau: 1 taškas už tai, ką turi visi, 100 taškų ties 1 %, 1000 taškų ties 0,1 % ir mažiau. Taip pat matote, kiek jų turite iki 1 %, 5 %, 10 %, 25 % ir 100 %.
- **Trys sąrašai:** pasiekimai, žaidimai su jų taškais ir rečiausiu pasiekimu bei tai, kas pridėta neseniai. Juose galima ieškoti ir įrašyti juos kaip CSV lentelę.
- **Jei norite, be šios programos pagalbos:** jungiklis „Tik žaidimai be šios programos pagalbos“ praleidžia kiekvieną žaidimą, kuriame veikė pasiekimų režimas. Kas lieka, tą iš tikrųjų užsitarnavote.
- **Jei norite, pranešimas apie retą:** pasirenkate, nuo kiek procentų ir ar visiems žaidimams, ar tik tiems be pagalbos. Išjungta, kol neįjungiate.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Trofėjų spinta“ rodo tuos pačius sąrašus ir jungiklį. Telefonas nieko iš to nesaugo.
- Atidarote mygtuku „Trofėjų spinta“ puslapyje „Statistika“. Reikia jūsų Web API rakto, o „Žaidimų informacija“ platformoje Steam turi būti vieša. Apie didelę biblioteką klausiama po truputį su pauzėmis, vėliau – tik apie žaidimus su naujais pasiekimais. Atskirus žaidimus ir tuos su tūkstančiais pasiekimų galima praleisti.

## 📚 Mažinkite savo gėdos krūvą (3.4.4)

- **Kas dar laukia:** „Gėdos krūva“ surūšiuoja visą jūsų biblioteką į šias grupes: Nė karto neliesta, Žaidžiama, Numesta, Baigta, Įveikta, Mesta, Niekada nesibaigia.
- **Skaičiuojama tik tai, ką iš tikrųjų žaidėte:** idlinimas atimamas, o šios programos atrakinti pasiekimai neskaičiuojami. Žaidimas su 100 %, kurio niekas niekada nežaidė, lieka krūvoje.
- **Ką baigti toliau:** žaidimai jūsų pasirinkta tvarka, prie kiekvieno – likęs laikas. Taip pat matote, kiek valandų reikės visai krūvai ir kada jos nebeliks jūsų tempu.
- **Galioja jūsų žodis:** žaidimo būseną ir perėjimo laiką galite nustatyti ranka, atskirus žaidimus praleisti, o sąrašus įrašyti kaip CSV lentelę.
- **Pranešimai tik jei norite:** kai baigėte žaidimą ir kartą per savaitę ar mėnesį – kaip sekasi krūvai. Abu išjungti, kol jų neįjungiate.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Gėdos krūva“ rodo tuos pačius sąrašus. Telefonas, kuriam leista valdyti, gali nustatyti ir žaidimo būseną. Telefonas nieko iš to nesaugo.
- Atidarote mygtuku „Gėdos krūva“ puslapyje „Statistika“. Steam dėl to nieko neklausiama. Perėjimo laikai ateina iš IGDB su jūsų pačių nemokamu raktu arba iš jūsų; be jų vis tiek matote, ko niekada nelietėte.

## 📥 Steam atsisiuntimai iš pirmo žvilgsnio (3.4.6)

- **Kas siunčiama, kas laukia ir kodėl:** „Steam atsisiuntimai“ rodo kiekvieną neatnaujintą žaidimą: kiek pažengta, greitį ir likusį laiką, ir saugo sąrašą to, kas baigta.
- **Idlinimas nebestabdo jūsų naujinimų:** jei Steam to neleidote, ji nesiunčia, kol veikia žaidimas, o idlinamas žaidimas jai yra veikiantis. Su „Idlinimas užleidžia vietą atsisiuntimams“ žaidimo laikas, pasiekimai ir kolekcinės kortelės pristabdomi, kol viskas parsiųsta, o paskui tęsiasi patys. Išjungta, kol neįjungiate; mygtukas „Užleisti vietą dabar“ tai padaro vieną kartą.
- **Kompiuteris dėl to neužmiega:** jis neina miegoti, kol Steam nebaigė. Kas vyksta paskui, sprendžiate skiltyje „Kompiuterio miegas“; jei norite, jį išjungti gali ir vien atsisiuntimai.
- **Pranešimai tik jei norite:** apie kiekvieną baigtą žaidimą arba vieną kartą, kai viskas parsiųsta, ir kai Steam siuntimą sulaiko.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Steam atsisiuntimai“ rodo tą patį. Telefonas, kuriam leista valdyti, gali liepti idlinimui užleisti vietą arba tęsti. Telefonas nieko iš to nesaugo.
- Atidarote mygtuku „Steam atsisiuntimai“ puslapyje „Statistika“. Steam failai tik skaitomi, jos nustatymai niekada nekeičiami, ir internetu dėl to Steam nieko neklausiama. Kaip tiksliai tai sekama, priklauso nuo to, kaip dažnai Steam tuos failus rašo.

## 🪦 Pamatykite, kurių jūsų žaidimų nusipirkti nebegalima (3.4.7)

- **Kas dingo iš parduotuvės:** „Nebeparduodami“ išvardija jūsų bibliotekos žaidimus, kurių Steam nebeparduoda, trijose grupėse: Nebeparduodama, Parduotuvės puslapio nebėra, Ne jūsų šalyje. Jie lieka jūsų, ir galite žaisti toliau.
- **Nuo kada:** Steam nesako, kada žaidimas dingo. Todėl programa pati kartą per dieną pažiūri ir užsirašo dieną. Prie visko, ko nebebuvo jau iki pirmo žvilgsnio, sąraše prieš tą dieną parašyta „Anksčiau“.
- **Jokio netikro pavojaus:** žaidimas skaičiuojamas tik tada, kai jo nėra ir per antrą žvilgsnį po 12 valandų. Jei parduotuvė tvirtina, kad iškart dingo dauguma jūsų žaidimų, niekas neužrašoma.
- **Pranešimai tik jei norite:** kai žaidimas dingsta arba ir tada, kai sugrįžta. Galima stebėti ir jūsų norų sąrašą, nes kas dingsta ten, to iš Steam nebenusipirksite. Abu išjungti, kol jų neįjungiate.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Nebeparduodami“ rodo tą patį sąrašą. Telefonas nieko iš jo nesaugo.
- Atidarote mygtuku „Nebeparduodami“ puslapyje „Statistika“. Kiekvienam 200 žaidimų reikia vieno klausimo Steam, be rakto ir prisijungimo. Demonstracinės bei bandomosios versijos ir įrankiai praleidžiami, nebent norite juos matyti. Sąrašą galima įrašyti kaip CSV lentelę.

## 🧩 Pamatykite, kurių DLC trūksta jūsų žaidimams ir kiek jie kainuoja (3.4.9)

- **Ko trūksta:** „Jūsų žaidimų DLC“ išvardija jūsų žaidimų DLC, kurių nėra jūsų paskyroje, su šiandienos kaina, nuolaida ir išpardavimo pabaigos diena. Galite perjungti: Visi trūkstami, Su nuolaida, Nemokami, Nauji, Žaidimai.
- **Kiek pilnas kiekvienas žaidimas:** prie žaidimų rodoma, kiek jų DLC turite ir kiek visi trūkstami kainuoja kartu, šiandien ir be nuolaidų.
- **Ji nespėlioja:** ką turite, parašyta Steam licencijų sąraše šiame kompiuteryje. Jei jo trūksta, puslapis tai pasako, užuot viską vadinęs trūkstamu.
- **Pranešimai tik jei norite:** kai kuriam nors jūsų žaidimui pasirodo naujas DLC arba kai kuris nors parduodamas su nuolaida, nuo jūsų pasirinktos nuolaidos ir iki jūsų pasirinktos kainos. Apie kiekvieną pasiūlymą pranešama vieną kartą. Išjungta, kol neįjungiate.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Jūsų žaidimų DLC“ rodo tuos pačius sąrašus. Telefonas nieko iš jų nesaugo.
- Atidarote mygtuku „Jūsų žaidimų DLC“ puslapyje „Statistika“. Kiekvienam 200 žaidimų ir kiekvienam 200 DLC reikia vieno klausimo Steam, be rakto ir prisijungimo. Programa niekada nieko neperka: dukart spustelėjus tik atidaromas parduotuvės puslapis. Sąrašus galima įrašyti kaip CSV lentelę.

## 🚀 Matykite, keiskite ir susigrąžinkite visų žaidimų paleidimo parametrus (3.5.0)

- **Viskas viename sąraše:** Steam slepia paleidimo parametrus, tokius kaip `-novid`, kiekvieno atskiro žaidimo savybėse. „Paleidimo parametrai“ rodo juos visai jūsų bibliotekai, su paieška ir kaip CSV lentelė.
- **Keičiama tik tada, kai Steam uždaryta:** išeidama Steam pati rašo savo failą ir anuliuotų kiekvieną pakeitimą. Todėl pakeitimas laukia ir įrašomas, kai tik Steam uždaroma. Programa dėl to Steam niekada neuždaro, o pirmiausia padaro failo kopiją.
- **Niekas nebeprarandama:** paleidimo parametrų Steam Cloud nėra. Jei šiame kompiuteryje jie dingsta, pavyzdžiui, iš naujo įdiegus Steam, „Sugrąžinti dingusius“ juos grąžina. Kiekvieną pakeitimą programa užsirašo su data.
- **Daug žaidimų iškart:** pažymėkite kelis žaidimus, kad ką nors pridėtumėte, išimtumėte ar pritaikytumėte savo šabloną. Kas panašu į apsirikimą, pažymima: neuždarytos kabutės, dukart parašytas žodis, trūkstamas `%command%`.
- **Sistemoje Android ir iPhone – tik skaityti:** paleidimo parametras gali paleisti bet kurią programą, todėl joks telefonas negali jų keisti. Slaptažodžiai ir raktai juose užtušuojami, prieš kompiuteriui juos siunčiant.
- Atidarote mygtuku „Paleidimo parametrai“ puslapyje „Statistika“. Steam nieko neklausiama, viskas vyksta viename faile šiame kompiuteryje.

## 👥 Kiek žmonių dabar žaidžia jūsų žaidimus (3.5.2)

- **Žvilgsnis į kiekvieną fojė:** „Žaidėjų skaičius“ visai jūsų bibliotekai rodo, kiek žmonių šią akimirką įjungę kiekvieną žaidimą, su paieška, filtru ir kaip CSV lentelė.
- **Nuo spūsties iki dykumos:** prie kiekvieno žaidimo parašyta, kiek jis gyvas. Žaidimai be nė vienos gyvos sielos pažymėti, taip pat ir tie, kuriuose visa bendruomenė yra jūsų idlinantis kompiuteris. Jei Steam žaidimo neskaičiuoja, tai ir parašoma, o ne rodomas nulis.
- **Kas įprasta:** Steam visada pasako tik dabartinį skaičių. Todėl programa užsirašo geriausią kiekvienos dienos skaičių ir po trijų dienų parodo, ar žaidžia daugiau, ar mažiau žmonių nei paprastai, bei didžiausią matytą skaičių.
- **Kai žaidimas pabunda ar užmiega:** jei norite, gaunate pranešimą kompiuteryje, telefone ar Discord. Jis galioja tik tada, kai antras žvilgsnis po kelių valandų sako tą patį, nes ketvirtą ryto tylu kiekviename žaidime. Išjungta, kol neįjungiate.
- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtru, taip pat demonstracijoje. Paslėpti žaidimai nerodomi.
- Atidarote mygtuku „Žaidėjų skaičius“ puslapyje „Statistika“. Nereikia nei rakto, nei prisijungimo. Steam į vieną klausimą atsako apie vieną žaidimą, todėl apie didelę biblioteką klausiama mažomis porcijomis per visą dieną; kaip dažnai ir kaip greitai, sprendžiate jūs.

## ☁️ Matykite išsaugojimus savo Steam Cloud ir kopijuokite juos į kompiuterį (3.5.3)

- **Žvilgsnis į debesį:** „Išsaugojimai Steam Cloud“ rodo, kurių žaidimų jūsų failus Steam laiko, kiek jų ir kokio dydžio, net ir neįdiegtų žaidimų. Su paieška, filtru ir kaip CSV lentelė, o prie kiekvieno žaidimo – jo failų sąrašas.
- **Kopijos namuose:** vienas mygtukas sudeda kopijas į aplanką jūsų kompiuteryje, kiekvieno žaidimo atskirai. Paskui parsiunčiami tik nauji ir pakeisti failai. Jei norite, programa tai daro pati; išjungta, kol neįjungiate.
- **Senesnės versijos lieka:** pasikeitus išsaugojimui ankstesnės kopijos išlieka, iš pradžių po tris kiekvieno failo. Kas dingsta iš debesies, lieka jūsų kompiuteryje.
- **Ji tik skaito:** debesyje nieko nekeičiama, netrinama ir neįkeliama. Jei diskas per daug prisipildo, kopijavimas laiku sustoja ir apie tai praneša.
- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtru, taip pat demonstracijoje, ir mygtukas, liepiantis kompiuteriui nukopijuoti vieną žaidimą arba visus. Kopijos visada lieka kompiuteryje, o failų pavadinimų telefonas nemato.
- Atidarote mygtuku „Išsaugojimai Steam Cloud“ puslapyje „Statistika“. Naudojamas prisijungimas svetainėje, kurį jau nustatėte nemokamiems paketams. Pažiūrėti kainuoja vieną klausimą Steam; kopijuoti – dar po vieną kiekvienam žaidimui, kuriame yra kas nors nauja.

## 📌 Jūsų pastabos, įvertinimai ir būsenos kiekvienam žaidimui (3.5.5)

- **Kur aš buvau sustojęs?** „Žaidimų pastabos“ saugo kiekvieno žaidimo pastabą: kur sustojote, kas toliau, kurių durų daugiau niekada neatidaryti. Su paieška pavadinimuose ir tekstuose, filtrais, prisegtais žaidimais viršuje ir kaip CSV lentelė.
- **Jūsų įvertinimas, jūsų nuosprendis:** penkios žvaigždutės su pusėmis, nuo 1 iki 10 arba nuo 1 iki 100; skalę galite keisti bet kada, ir niekas neprarandama. Ten pat nurodote, ar žaidimas baigtas, atidėtas ar mestas, ir „Gėdos krūva“ tai iškart žino. Sąrašas rodo, ką baigėte, bet niekada neįvertinote.
- **Priminimas tinkamą akimirką:** jei norite, pastaba pasirodo paleidus žaidimą, o pabaigoje paklausiama, kur sustojote. Idlinami žaidimai neskaičiuojami. Išjungta, kol neįjungiate.
- **Privačiai:** pastabos lieka programos aplanke. Steam jų niekada nemato, į žurnalą jos nerašomos, o pranešimai telefone tik pasako, kad pastaba yra, bet ne kas joje.
- **Sistemoje Android ir iPhone:** skaitykite, rašykite, vertinkite ir prisekite ant sofos, taip pat demonstracijoje. Jei tuo tarpu pastaba pakeista kompiuteryje, niekas neperrašoma; jums apie tai pranešama. Telefonas kopijos nesaugo, o kurie telefonai gali matyti pastabas, sprendžiate jūs.
- Atidarote mygtuku „Žaidimų pastabos“ puslapyje „Statistika“ arba „Pastaba ir įvertinimas“ žaidimo meniu. Priminimams reikia žinoti, kuris žaidimas veikia; kur Steam to nepasako, pastabos vis tiek veikia.

## 🛍️ Jūsų žaidimai iš kitų parduotuvių, palyginti su Steam (3.5.6)

- **Kur ką turiu?** „Kitų parduotuvių žaidimai“ rodo, ką turite Epic, GOG ir Amazon, perskaityta iš Epic Games Launcher, GOG Galaxy, Heroic ir Amazon Games. Jei GOG Galaxy susiejote Xbox, Ubisoft ar kitas paskyras, ten yra ir jų žaidimai. Su paieška, filtrais, jūsų valandomis ir kaip CSV lentelė.
- **Nepirkite du kartus:** sąraše pažymėta, ką turite ir platformoje Steam ir kas yra jūsų Steam norų sąraše, nors jau turite kitur.
- **Sąžiningai dėl pavadinimų:** lyginama pagal pavadinimus. Jei skiriasi tik leidimas, pavyzdžiui, „Ultimate Edition“, rašoma „tikriausiai“, o perdirbti leidimai lieka atskirais žaidimais. Jei sutampa tik dviejų žaidimų pavadinimas, palyginimą nutraukia dešinysis mygtukas.
- **Jei norite – pranešimas:** kai žaidimą turite du kartus arba norą jau turite kitur. Išjungta, kol neįjungiate.
- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtrais, taip pat demonstracijoje. Aplankai niekada nesiunčiami, paslėpti žaidimai nerodomi, o kurie telefonai gali tai matyti, sprendžiate jūs.
- Atidarote mygtuku „Kitų parduotuvių žaidimai“ puslapyje „Statistika“. Skaitomi tik failai, kuriuos paleidyklės laiko šiame kompiuteryje: jokio prisijungimo, jokio interneto, ir ten nieko nekeičiama. Neįdiegta paleidyklė tiesiog praleidžiama.

## 🤝 Programos, pasileidžiančios ir užsidarančios kartu su jūsų žaidimais (3.5.8)

- **Pagalbininkai eina kartu:** OBS, Discord, modifikacijų tvarkytuvė ar jūsų pačių scenarijus pasileidžia patys, kai pradedate žaisti, ir užsidaro, kai baigiate. Po žaidimo trumpai palaukiama, kad strigtis nenusineštų visko.
- **Kiekvienai programai savas planas:** visiems žaidimams, visiems, išskyrus kai kuriuos, arba tik tam tikriems; kartu su žaidimu arba po jo (tinka atsarginei kopijai); su delsa, paleidimo parametrais, savu aplanku ir sumažinta (Windows).
- **Ji uždaro mandagiai:** palikti atidarytą, paprašyti užsidaryti arba prireikus uždaryti jėga. Programa, kuri veikė jau anksčiau, niekada neuždaroma.
- **Skaičiuojamas tik tikras žaidimas:** žaidimai, kurie tik idlinami, nieko nepaleidžia.
- **Sistemoje Android ir iPhone:** matote, kurios programos atidarytos ir kas nutiko paskiausiai, taip pat demonstracijoje, ir kiekvieną galite įjungti arba išjungti. Telefonas negali nei pridėti, nei paleisti programos ir niekada nemato jokio failo ar aplanko.
- Atidarote mygtuku „Programos jūsų žaidimams“ puslapyje „Statistika“; „Paleisti su šiuo žaidimu“ žaidimo meniu greitai priskiria programą. Administratoriaus teisių prašanti programa nepaleidžiama; tai parašoma istorijoje.

## 🧩 Stebėkite ir išsaugokite savo Workshop modifikacijas (3.5.9)

- **Pamatykite, ką veikia jūsų modifikacijos:** „Workshop modifikacijos“ rodo kiekvieną Steam Workshop modifikaciją šiame kompiuteryje: kuri turi naujinimą, kuri pakeista nuo tada, kai paskutinį kartą žaidėte, ir kuri dingo iš Workshop. Su paieška, filtrais, dydžiu ir kaip CSV lentelė.
- **Išsaugokite, kas būtų prarasta:** kai autorius ištrina modifikaciją, Steam anksčiau ar vėliau ją pašalina ir iš jūsų kompiuterio. Jei norite, programa modifikacijas pirma nukopijuoja į pasirinktą aplanką: visas, tik tam tikrų žaidimų arba tik ką tik dingusias.
- **Kelias atgal po blogo naujinimo:** pasilikite iki 20 senesnių kiekvienos modifikacijos versijų tai dienai, kai naujinimas sugadins išsaugojimą.
- **Jokio netikro pavojaus:** apie dingusią modifikaciją pranešama tik po antro žvilgsnio, o jei Steam tvirtina, kad iškart dingo kelios, ir dar visos jūsų turimos, programa netiki. Pranešimai apie dingusias modifikacijas ar naujinimus išjungti, kol jų neįjungiate.
- **Sistemoje Android ir iPhone:** tas pats sąrašas su paieška ir filtrais, taip pat demonstracijoje. Iš ten galite paleisti naują žvilgsnį ar kopijavimą; failai visada lieka kompiuteryje, aplankai niekada nesiunčiami.
- Atidarote mygtuku „Workshop modifikacijos“ puslapyje „Statistika“. Nereikia nei rakto, nei prisijungimo. Programa tik kopijuoja tai, ką Steam jau parsiuntė, ir Steam aplankuose nieko nekeičia.

## 📔 Dienoraštis apie tai, ką iš tikrųjų žaidėte (3.4.1)

- **Be idlinimo:** Steam sudeda žaidimą ir idlinimą, todėl jos valandos čia mažai ką sako. Dienoraštis užrašo kiekvieną žaidimą, kuris veikia ne šios programos paleistas, su pradžia ir pabaiga.
- **Tikros jūsų valandos nuo pirmos dienos:** sąrašas „Tikros bibliotekos valandos“ iš Steam valandų atima šiai programai žinomą idlinimą, kiekvienam žaidimui ir visai bibliotekai.
- **Keturi sąrašai ir diagrama:** žaidimai, dienos, seansai ir tikros valandos – šiandienos, 7 dienų, 30 dienų, metų ar visko, šalia tokio pat ankstesnio laikotarpio. Juose galima ieškoti ir įrašyti juos kaip CSV lentelę.
- **Jūsų taisyklės:** per trumpi seansai arba tokie ilgi, kad pamiršote uždaryti žaidimą, neskaičiuojami; trumpos pertraukos priklauso seansui; žaidimo naktis gali priklausyti ankstesniam vakarui; atskiri žaidimai lieka nuošalyje. Seansus galite ištrinti arba leisti senus pamiršti.
- **Jei norite, pranešimai:** priminimas apie pertrauką, žodis, kai pasiekta jūsų dienos riba, ir santrauka kas savaitę ar mėnesį. Jie išjungti, kol jų neįjungiate.
- **Ir sistemoje Android bei iPhone:** bibliotekos puslapis „Žaidimų dienoraštis“ rodo tuos pačius sąrašus. Telefonas nieko iš jų nesaugo ir nieko negali ištrinti.
- Atidarote mygtuku „Žaidimų dienoraštis“ puslapyje „Statistika“; parinktys yra nustatymuose, skiltyje „Žaidimų dienoraštis“. Seansai užrašomi sistemose Windows ir Linux, kol programa veikia. Sistemoje Mac Steam nesako, kuris žaidimas veikia, todėl ten veikia tik tikros valandos. Idlinimas iš laikų, kai programa dar nerašė užrašų, nežinomas ir laikomas žaidimu.

## 👥 Palyginimas su draugais (3.1.2)
Jūsų žaidimo laikas šalia Steam draugų laiko: visos valandos, paskutinės dvi savaitės ir kiekvienas bendras žaidimas. Programa mato tik tai, ką Steam rodo visiems; uždari profiliai išvardyti kaip privatūs. Kas perskaityta, lieka šiame kompiuteryje.

- **Trys rodiniai:** „Draugai“ išvardija visus pagal valandas, su jūsų vieta ir tuo, kas yra iškart prieš jus ir už jūsų. „Vienas draugas“ pastato jus šalia vieno žmogaus, žaidimas po žaidimo. „Žaidimas po žaidimo“ rodo jūsų vietą tarp visų draugų, turinčių tą patį žaidimą.
- **Visiems ta pati taisyklė:** jūsų valandų klausiama taip pat kaip ir draugų, todėl niekas negauna pranašumo. Kol žaidimai veikia, jūsų valandos sąraše auga toliau.
- **Kur tai rasti:** mygtukas „Palyginti su draugais“ puslapyje *Statistika*. Programa klausia apie vieną draugą po kito, ne dažniau kaip kartą per dieną, nebent norite greičiau. Galima praleisti atskirus žmones ir atskirus žaidimus.

## 🏅 Pasiekimų palyginimas (3.2.6)
Jūsų pasiekimai šalia Steam draugų pasiekimų: visi kartu, draugas po draugo ir žaidimas po žaidimo, iki atskiro pasiekimo. Programa mato tik tai, ką Steam rodo visiems. Tai, ką ji perskaito, lieka šiame kompiuteryje; be to, rodyti tai gali tik jūsų susieti telefonai.

- **Trys rodiniai:** „Draugai“ išrikiuoja visus pagal atrakintus pasiekimus, žaidimus su 100 % arba vidutinį užbaigtumą. „Vienas draugas“ pastato jus šalia vieno žmogaus, žaidimas po žaidimo, ir gali rodyti tik žaidimus, kuriuose kuris nors iš jūsų turi daugiau. „Žaidimas po žaidimo“ rodo jūsų vietą kiekviename žaidime ir kas turi daugiausia.
- **Iki vieno vienintelio pasiekimo:** dukart spustelėję žaidimą matote kiekvieną pasiekimą, ką dėl jo reikia padaryti, koks jis retas pasaulyje ir nuo kada kiekvienas iš jūsų jį turi. Kas yra tik pas jūsų draugą, rodoma pirma. Paslėptų pasiekimų tekstai lieka paslėpti, nebent norite juos matyti.
- **Steam neapkraunama:** vienas klausimas apima iki 100 žaidimų, o vėliau iš naujo klausiama tik apie žaidimus su nauju žaidimo laiku, ne dažniau kaip kas tris dienas, nebent norite greičiau. Pauzę, draugų skaičių ir amžių galima nustatyti.
- **Kur tai rasti:** mygtukas „Palyginti pasiekimus“ puslapyje *Statistika*. Draugai ir žaidimai, kuriuos praleidote lygindami valandas, praleidžiami ir čia.
- **Ir sistemoje Android bei iPhone:** „Palyginti pasiekimus“ programėlės statistikos puslapyje ir kiekvieno žaidimo puslapyje: lentelė, vienas draugas ir kiekvienas žaidimo pasiekimas su data. Kurie telefonai gali tai matyti, sprendžiate kompiuteryje (`remote_friend_achievements`): kaip ir valandoms – visi, turintys teisę „Valdyti“, tik administratoriaus telefonai arba nė vienas. Pakeliui viskas užšifruota, ir telefonas nieko iš to nesaugo.

## 🎲 Žaidimų vakaras su Steam draugais (3.6.7)

- **Ką šįvakar galime žaisti visi?** Pažymėkite, kas dalyvauja, ir „Žaidimų vakaras“ parodys visos grupės kelių žaidėjų žaidimus: kas juos turi, kiek valandų turite kartu, apžvalgas ir kainą. Išsaugokite grupę, ir kitą kartą pakaks vieno spustelėjimo.
- **Ne tik tai, ką turi visi:** žaidimams su Remote Play Together visiems jums pakanka vienos kopijos. Rodomi ir nemokami žaidimai bei tie, kurių trūksta tik vienam iš jūsų, su tuo, kam trūksta ir kiek kainuoja. Programa niekada nieko neperka.
- **Pritaikyta jūsų vakarui:** internetu, kartu, vieni prieš kitus, ant vienos sofos ar vietiniame tinkle; nauja visiems ar visiems pažįstama; pagal valandas, apžvalgas, pavadinimą ar kainą. Jei vis tiek nesutariate, sprendžia burtai, o sąrašas kaip tekstas keliauja į jūsų pokalbį.
- **Apie nieką nespėliojama:** kas Steam slepia savo žaidimus, paminimas, bet neskaičiuojamas. Parduotuvės klausiama apie žaidimus, niekada apie žmones. Kiek žmonių telpa į žaidimą, Steam nesako, todėl prieš visiems diegiant pažiūrėkite parduotuvės puslapį.
- **Sistemoje Android ir iPhone:** tos pačios grupės, filtrai ir burtai, taip pat demonstracijoje. Kurie telefonai gali tai matyti, sprendžiate kompiuteryje (`remote_night`): kaip ir valandoms – visi, turintys teisę „Valdyti“, tik administratoriaus telefonai arba nė vienas. Vardai keliauja užšifruoti, ir telefonas nieko iš jų nesaugo.
- Atidarote mygtuku „Žaidimų vakaras“ puslapyje „Statistika“. Naudojamas jūsų nemokamas Steam Web API raktas. Žmonės ir žaidimai, kuriuos praleidote lygindamiesi su draugais, nerodomi ir čia.

## 🔎 Parduotuvės paieška (1.4.9)
Atskira pagrindinė kortelė po **📊 Statistika**: be interneto ieško visame podėlyje laikomame Steam kataloge (~200 000 programų). Filtruokite pagal tipą, kainą, nuolaidą, pasiekimus, apžvalgų įvertinimą, išleidimo datą, platformas, Steam Deck, žymas, kategorijas, kūrėją ir leidėją – arba įrašykite paieškos eilutę, pavyzdžiui, `trophies>=5000 price<=2`. **Slėpti turimus žaidimus** iš pradžių įjungta. Šablonai: *5000+ pasiekimų*, *pigiausi žaidimai žaidimų skaičiui* (tikri mokami žaidimai, be nemokamų, pagal kainą), *gerai įvertinti ir pigūs* ir kiti; įrašykite ir savų. Stulpeliai, rikiavimas ir rezultatų riba yra rodymo parinktyse; eksportuojama kaip CSV. Pirmą kartą katalogas papildomus laukus parsiunčia vienu kartu (apie 25 minutes fone).

**Parduotuvės paieškoje (1.9.0):** du nauji stulpeliai – *Perėjimo laikas* ir *ProtonDB* (kaip gerai žaidimas veikia Linux ir Steam Deck). Abu galima rikiuoti, filtruoti formoje ir rašyti į paieškos eilutę, pavyzdžiui, `deck:verified beat<=10` arba `proton:gold`. Mygtukas *Įkelti perėjimo laikus ir ProtonDB* klausia dabartinės paieškos žaidimų.

- **Paketai šalia žaidimų parduotuvės paieškoje:** visi Steam rinkiniai ir paketai (apie 49 500) su žaidimų skaičiumi, kiek iš jų jums nauji, ir naujo žaidimo kaina. Yra paruoštų paieškų, tokių kaip *Pigiausi pagal žaidimo kainą* ar *Viskas iki 1 €*, taip pat filtrai ir rikiavimas. Pirmas įkėlimas trunka apie dešimt minučių, paskui sąrašas pasirodo iškart. (2.1.1)
- **Žymėkite ir rinkite:** abiejuose sąrašuose pažymėkite žaidimus ir rinkinius, pavyzdžiui, visus po 49 centus, o *Dėti į krepšelį…* juos kartu sudės į jūsų Steam krepšelį. Prieš tai matote sąrašą su šiandienos kainomis. Kas jau jūsų, kas jau krepšelyje ar pažymėtame rinkinyje, praleidžiama.
- **Programa niekada nemoka:** ji tik pripildo krepšelį. Pirkimą užbaigiate patys Steam puslapyje.
- **Sąžininga pastaba:** rinkinių ir kainų įkėlimas išbandytas su tikra Steam. Prisijungusios paskyros krepšelio pildymas kol kas išbandytas tik su imituota Steam.

- **Paketų katalogas:** podėlio parinktyse po Steam katalogu yra naujas blokas. *Laikyti podėlyje visą paketų katalogą* klausia Steam apie kiekvieną esamą paketo numerį ir atsakymus laiko faile `steam_cache.db`: visko, kas yra parduotuvėje, pavadinimą, kainą, turinį ir nuolaidą, taip pat tai, ką Steam atskleidžia apie paketus ne parduotuvėje. Apie daugelį jų Steam pasako tik tiek, kad jie yra. (2.1.9)
- **Jūsų tempu:** pradedate, pristabdote ir atnaujinate jį atskirai nuo viso kito. Pirmas perėjimas trunka maždaug penkias–šešias valandas; po pauzės ar paleidus iš naujo tęsiama toje pačioje vietoje. Išjungta, kol neįjungiate, o kiek įkeliama, pasirenkate jūs.
- **Lieka šviežias pats:** apie paketus, kuriuos nurodo Steam pakeitimų sąrašas, per kelias minutes paklausiama iš naujo. Be to, yra trumpi perėjimai pagal podėlio lentelės taisyklę ir vienas pilnas kas 30 dienų. Atnaujinant niekada nieko netrinama.
- **Ir rinkinių paieška:** kol katalogas įjungtas, rinkinių paieška naudoja jo sąrašą ir savo nebeįkelia.

## 🔎 Paieška kiekviename stulpelyje (0.5.9)
Kiekviena lentelė virš kiekvieno stulpelio turi paieškos langelį: tekstas, `!word` (be jo), `>20`, `<5`, `5..10`, `a | b` (arba).

## Naujienos į Discord, Telegram ir kitur (2.6.0)

Viskas išjungta, kol neįjungiate, ir naudojate savo paskyras; tarpe nėra jokios bendros paslaugos. Discord ir Telegram gali skaityti, kas ten siunčiama. Adresai ir prieigos raktai saugomi užšifruoti ir žurnale niekada nerodomi.

- **Dar keturios vietos naujienoms:** Discord, Telegram, Home Assistant ir bet kuris jūsų webhook (n8n, Node-RED, Slack …). Ten keliauja baigti žaidimai, sustabdymai, nemokami paketai, Steam renginiai, interneto sutrikimai ir ryto ataskaita, net ir be telefono.
- **Kiekvienas naudoja savo prieigą:** tarp jūsų nėra jokios bendros paslaugos, ir viskas išjungta, kol neįjungiate. Adresai ir prieigos raktai saugomi užšifruoti, o žurnale užtušuojami.
- **Kiekviena vieta turi savo taisykles:** kurie pranešimai, su žaidimų pavadinimais ar be jų, tyliai ar ne. Tylos valandos, surinkimas ir dienos riba galioja visoms. Home Assistant ir jūsų adresas gali gauti ir reguliarų gyvybės ženklą.
- **Išbandykite prieš pasitikėdami:** kiekviena vieta turi bandymo mygtuką ir paprastais žodžiais pasako, kas blogai. Telegram pokalbis surandamas vienu mygtuko paspaudimu. Jei viena paslauga užstringa, kitos ir žaidimai tęsia.

### Discord

1. Programoje Discord: dešiniuoju mygtuku spustelėkite savo kanalą → Edit Channel → Integrations → Webhooks → New Webhook.
2. Nukopijuokite webhook URL ir įklijuokite aukščiau.
3. Išsiųskite bandomąjį pranešimą, tada įjunkite.

### Telegram

1. Programoje Telegram parašykite /newbot naudotojui @BotFather, pasirinkite vardą ir prieigos raktą įklijuokite aukščiau.
2. Atidarykite savo naująjį botą, bakstelėkite Start ir ką nors jam parašykite.
3. Paspauskite „Rasti mano pokalbį“, išsiųskite bandomąjį pranešimą, tada įjunkite.

### Home Assistant

1. Programoje Home Assistant atidarykite savo profilį → Security → sukurkite ilgalaikį prieigos raktą ir įklijuokite jį aukščiau. Būdui „webhook“ prieigos rakto nereikia, tik webhook paleidiklio ID.
2. Išsiųskite bandomąjį pranešimą, tada įjunkite.
Kaip į įvykį (steam_idle_message) ar webhook, jūsų automatikos gali reaguoti į rūšį, antraštę ir tekstą.

### Jūsų adresas (webhook)

Visam kitam, kas priima webhook, pvz., n8n, Node-RED, Slack, Mattermost ar jūsų pačių scenarijui. Už namų tinklo ribų adresas turi prasidėti https.

## 🌐 Naršyklės plėtinys, Steam puslapiuose rodantis, kiek žaidimas čia pasistūmėjęs (2.7.8)

- **Langelis žaidimo puslapyje:** parduotuvėje, bendruomenėje ir prie kolekcinių kortelių matote valandas, tikslą, pasiekimus ir ar žaidimas veikia. Vienas spustelėjimas jį paleidžia arba sustabdo. Jei jis yra jūsų nemokamų sąraše, langelis tai pasako.
- **Maži ženklai ant paveikslėlių:** paieškoje, sąrašuose ir pradžios puslapyje kiekvienas jūsų bibliotekos žaidimas rodo savo valandas. ▶ = veikia, ✓ = tikslas pasiektas.
- **Kaina ir mažiausia kaina (3.2.3):** dar neturimo žaidimo parduotuvės puslapyje langelis rodo šios dienos kainą, visų laikų mažiausią kainą su jos diena ir kiek jos skiriasi. Esant mažiausiai kainai jis tampa žalias. Tam reikia jūsų nemokamo IsThereAnyDeal rakto programos kainų nustatymuose.
- **Be rakto:** langelis rodo mažiausią kainą, kurią matė pati programa, ir nuo kada ji stebi. Ji netvirtina, kad tai visų laikų mažiausia.
- **Galima reguliuoti:** išjunkite programoje arba plėtinyje, rodykite ir prie turimų žaidimų, pasirinkite, kiek arti mažiausios kainos langelis tampa žalias.
- **Kiek kas verta (3.6.4):** turgaus paieškoje ir jūsų inventoriuje mažas ženklas ant kiekvieno daikto rodo, kiek už jį gautumėte atskaičius mokesčius ir kiek jų turite. Reikšmės imamos iš to, ką programa jau žino, todėl pilnas puslapis Steam nekainuoja nė vieno klausimo. „≈“ žymi apytikrę vertę iš viso turgaus sąrašo.
- **Daiktas, kurio puslapis atidarytas:** kaina, kiek gaunate atskaičius mokesčius, kiek jų turite, pokytis per 30 dienų ir per metus, paskutinių metų ribos ir pardavimai per paskutines 24 valandas.
- **Jūsų inventorius:** inventoriaus puslapis rodo, kiek daiktų turite ir kiek jie duotų atskaičius mokesčius.
- **Ženkliukai:** ženkliuko puslapyje vienas spustelėjimas sužino, kiek kainuoja kitam lygiui ir aukščiausiam lygiui trūkstamos kortelės. Kitas mygtukas su tomis kortelėmis atidaro pačios Steam pirkimo puslapį.
- **Tik žiūri:** plėtinys niekada nieko neperka, neparduoda ir nepatvirtina – tai darote jūs platformoje Steam. Kiekvieną dalį galima išjungti, o jūs pasirenkate, kokią sumą ženklai rodo ir nuo kokios sumos jie atsiranda.
- **Piktograma naršyklėje:** ji rodo, kiek žaidimų veikia. Spustelėkite ją, kad juos pamatytumėte, sustabdytumėte po vieną ir paleistumėte ar sustabdytumėte žaidimo laiką.
- **Kaip jį gauti:** Nustatymai → Naršyklės plėtinys → „Nustatyti plėtinį“ rodo tris žingsnius. Jis veikia naršyklėse Chrome, Edge, Brave, Opera, Vivaldi ir Firefox. Naršyklių parduotuvėse plėtinio dar nėra, todėl jį įkeliate iš aplanko; po programos naujinimo jis atsinaujina pats. Firefox uždaroma jį pamiršta.
- **Privatu:** jis kalbasi tik su to paties kompiuterio programa, savo raktu. Jis nemato nei slaptažodžių, nei jūsų Steam prisijungimo ir negali atrakinti pasiekimų. Jei norite, jis gali tik žiūrėti.

## 🔤 Pasirinkite šriftą: 60 pridėtų, dar per 1 800 paprašius (3.6.1)

- **Kiekvienai daliai savas šriftas:** skiltyje „Išvaizda“ → „Šriftai“ pasirenkate, kuo rašomas tekstas, antraštės, sąrašai ir kodas. Langas pasikeičia iškart, o vienas spustelėjimas grąžina įprastą šriftą.
- **Sąrašas, susidorojantis su tūkstančiais:** kiekvienas pavadinimas parašytas savo šriftu dar prieš jį įkeliant. Ieškokite ir filtruokite pagal tipą, kilmę bei raštą ir išbandykite savo sakinį bet kokiu dydžiu.
- **Įkelkite tik tai, kas patinka:** 60 šeimų ateina su programa. Per 1 800 nemokamų iš Google Fonts galima įkelti po vieną mygtuku „Įkelti“, visada patikrintas ir su licencija.
- **Jūsų pačių rinkinys:** skiltyje „Savi aplankai“ parodote programai savo šriftų aplankus. Jie tik skaitomi, juose niekas nekeičiama ir nekopijuojama.
- **Jokių tuščių langelių:** ko šriftas parašyti nemoka, pavyzdžiui, arabiškai, hindi kalba ar japoniškai, parašo kitas tinkamas. 19 raštų ateina maži Noto šriftai, jei jūsų sistema jų neturi.

## 🎲 Šriftų kauliukas: kitas šriftas kas kelias minutes, valandas, dienas, savaites ar mėnesius (3.6.6)

- **Staigmena pagal tvarkaraštį:** įjungus „Keisti šriftą atsitiktinai“ skiltyje „Šriftai“, langas ištraukia naują šriftą kas 20 minučių, kas 3 dienas arba kartą per mėnesį – kaip norite. Kol neįjungsite, tai išjungta.
- **Jūsų taisyklės:** pasirinkite, kurie šriftai dalyvauja (pridedami, mėgstami, esantys šiame kompiuteryje ar visi), kokių rūšių ir ar keičiasi viskas, tik antraštės, ar kiekviena dalis atskirai. Joks šriftas nepasikartoja, kol savo eilės nesulaukė visi.
- **Visada yra kelias atgal:** „Sugrąžinti mano šriftą“ pranešime, prie laikrodžio esančiame meniu arba Ctrl+Shift+F iškart grąžina jūsų šriftą. Tie mygtukai visada rašomi įprastu šriftu, net jei kauliukas išrideno hieroglifus.
- **Netrukdo:** dalyvauja tik šriftai, mokantys rašyti jūsų kalba, iš interneto nieko neįkeliama, o keitimas palaukia, kol rašote, slenkate ar atsakote į klausimą. Idlinimas viso to nepastebi.
- **Išbandykite šriftus su savo tekstu:** skiltyje „Šriftai“ jūsų bandomasis tekstas gali būti rodomas kiekvienoje sąrašo eilutėje („Ir sąraše“), su paruoštais raidžių ir panašių ženklų, pavyzdžiui, 0 ir O, pavyzdžiais. Geriausius pažymėkite žvaigždute.
- **Atskiri puslapiai:** nustatymai dabar baigiasi puslapiu „Šriftai“, o po juo – „Kalbos“. Kalbos parsiunčiamos ir pašalinamos tiesiai ten, be dar vieno lango, o tarmės gaus savo sąrašą.
