# Nemokami paketai 🎁

Steam nuolat dovanoja žaidimus, DLC ir įrankius („nemokamos licencijos“). Programa juos suranda ir prideda prie jūsų paskyros – lyg kolekcininkas, einantis per parduotuvę ir paimantis kiekvieną nemokamą pavyzdį.

## Prisijungimas

Paėmimui reikia Steam parduotuvės prisijungimo (slapukai `sessionid` + `steamLoginSecure`).

1. Kortelė 🎁 → **🌐 Steam prisijungimas**. Atsidaro mažas naršyklės langas (Edge/Chrome/Brave).
2. Prisijunkite kaip įprastai (su Steam Guard). Langas užsidaro pats.
3. Slapukai laikomi faile `config.json`, visose sistemose užšifruoti AES-256-GCM (nuo 1.3.6; anksčiau sistemoje Windows jie buvo laikomi kredencialų tvarkytuvėje), niekada atviru tekstu. *Prisiminti mane* juos fone atnaujina kas 24 valandas.
4. **Nuo 1.2.7** prisijungimas išgyvena ir naujinimus bei paleidimus iš naujo: kai programa paleidžiama be slapukų, ji juos fone nuskaito iš mažosios naršyklės (ši išlaiko savo Steam prisijungimą). Prisijungimo lango uždarymas laikomas *atšaukimu*.
5. **Pratęsiama laiku:** likus iki trijų valandų iki Steam prisijungimo pabaigos, programa fone pasiima šviežią, nenutraukdama nemokamų paketų. Tam prisijungdami vieną kartą pažymėkite *Prisiminti mane*. Mažasis naršyklės langas dabar tinkamai uždaromas, todėl prisijungimas tikrai išsaugomas. **Laukia tik nemokami paketai:** jei vis dėlto reikia prisijungti iš naujo, žaidimo laikas ir pasiekimai veikia toliau. Prisijungus nemokami paketai tęsia nuo to paties paketo. Joks pranešimas nebestabdo visos programos. (2.0.0)

## Paieška ir filtrai

- Tipai: žaidimai, demonstracinės versijos (iš pradžių išjungta), DLC, programinė įranga, garso takeliai, modifikacijos.
- Tik su pasiekimais (įjungta), tik su kolekcinėmis kortelėmis, paieškos žodis.
- **Tik dovanojami** (`free_only_promos`): tik laikini −100 % pasiūlymai, be nuolat nemokamų žaidimų.
- **Tik norų sąrašas**, praleisti ignoruojamas programas, praleisti tai, ką turite.
- Įklijuokite SubID sąrašą iš **SteamDB**.

### Tikslus filtras nemokamiems paketams (1.5.1)

- **Filtruokite pagal įvertinimą, žymas ir kalbą:** nemokamus paketus galima susiaurinti pagal mažiausią įvertinimą (teigiamų apžvalgų dalis, mažiausias apžvalgų skaičius), norimas ir nenorimas žymas bei kalbas, jei norite, tik su visu įgarsinimu. DLC ir demonstracinėms versijoms be savo apžvalgų galioja pagrindinio žaidimo įvertinimas. Niekas neišmetama: atlaisvinkite filtrą, ir pavadinimai iškart grįžta.
- **Žaidimų bandymai yra atskiras tipas:** iš pradžių išjungtas. Prie atvirų bandymų prisijungiama tiesiogiai, uždarų prašoma tik jums leidus. Į Steam aktyvinimų ribą jie neįskaičiuojami.
- **Kol žaidžiate, ėmimas ilsisi:** kai veikia ne programos paleistas žaidimas, paketų ėmimas palaukia ir tęsiasi jums jį uždarius, jei norite, tik po kelių papildomų minučių. Iš pradžių įjungta.
- **Po naujinimo:** katalogas vieną kartą paklausia Steam visų pavadinimų kalbų (apie 25 minutes fone). Visos parinktys yra faile `config.json` (`free_*`).

### Nauji nemokami paketai tiesiai iš Steam (1.8.4)

- **Minutės vietoj kitos paieškos:** Steam veda viešą visko, kas keičiasi jos parduotuvėje, sąrašą. Dabar programa jį skaito kas penkias minutes, ir naujas nemokamas paketas atsiduria nemokamų paketų eilės pradžioje, prieš tūkstančius jau laukiančių. Iki šiol jis atsirasdavo tik dar kartą perėjus visą sąrašą.
- **Be prisijungimo:** sąrašas skaitomas anonimiškai, be jūsų paskyros, vardo ar slaptažodžio. Steam prisijungimo kaip ir anksčiau reikia tik paketams paimti.
- **Nemokama, bet dar neišleista:** tokie paketai įsimenami ir pridedami, kai pasirodo. Kas praleista, kol programa buvo uždaryta, pasivejama kitą kartą paleidus.
- **Ir Steam katalogas lieka šviežias:** tas pats sąrašas įvardija kiekvieną ką tik pasikeitusį žaidimą, DLC ir demonstracinę versiją. Įjungus Steam katalogą, programa juos susiranda parduotuvėje ir atsakymus įrašo tiesiai į podėlį: kainą, nuolaidą, išleidimo datą, apžvalgas, naujus pavadinimus. Įprastas katalogo atnaujinimas lieka įjungtas tam, ko Steam sąrašas nebeapima.
- **Sprendžiate jūs:** devynios parinktys naujame nemokamų paketų langelyje *Gyvai iš Steam*: kaip dažnai, kas eina į priekį, apie ką pranešama, ar radiniai imami iškart, net kai nemokami paketai neveikia (iš pradžių išjungta), ir kiek viskas atsimenama.

### Kiekvienas žaidimas atsiveda savo nemokamus DLC (2.4.6)

- **Pirma žaidimas, iškart po jo – DLC:** kaskart pridėjus žaidimą, programa paklausia Steam, kurie jo DLC nemokami, ir pastato juos kitus eilėje. Taigi pagrindinis žaidimas jau yra, ir „reikia pagrindinio žaidimo“ jiems nebenutinka.
- **Žaidimai, kuriuos jau turite:** jie pereinami fone ir vėl po 14 dienų. Kas randama, atsiranda sąraše su pasiekimų skaičiumi. Kas kainuoja, tas išmetama.
- **Nemokama, bet tik per Steam:** kai kurie nemokami DLC žiniatinklyje paketo neturi, todėl juos pridėti gali tik pati Steam. Sąrašas juos laiko skiltyje *praleista*, dešinysis mygtukas atidaro juos Steam, o jei prašote, programa tai daro pati.
- **Jūsų pasirinkimas:** devynios parinktys naujame langelyje *Nemokami jūsų žaidimų DLC*: kurie žaidimai, kas eina į priekį, kas pridedama be *Paleisti*, pranešimai ir kaip dažnai žiūrima iš naujo.

### „19 dar neįkelta“, nors viskas buvo vietoje (2.4.7)

- **Suskaičiuota teisingai:** tiesioginio srauto paketai ir nemokami DLC buvo sąraše, bet ne skaičiuje *įkelta*. Todėl puslapis prašydavo paketų, kurių joks spustelėjimas įkelti negalėjo. Dabar skaičiuojama viskas, kas yra sąraše, ir ko nors trūksta tik tada, kai paieška tikrai nebaigta.
- ***Įkelti VISUS* atsako:** kol būdavo pridedami paketai arba programa laukdavo Steam, spustelėjus nieko nepasirodydavo. Dabar rezultatą pasako trumpas pranešimas.

### Langas stovėjo, nors užimtas buvo tik fonas (2.5.3)

- **Nemokami paketai:** puslapis ilgą Steam paketų sąrašą vis iš naujo skaitydavo pačiame lange. Dabar tai vyksta fone ir tik tada, kai Steam sąrašą pakeitė.
- **Inventorius ir statistika:** kainos atskaičius mokesčius skaičiuojamos po vieną kartą kiekvienai kainai, o ne kiekvienai eilutei. Statistika skaičiuojama šalia lango.
- **Per naujinimą nedingsta nė vienas žaidimas:** jei Windows ar valymo įrankis ištuštindavo laikinąjį aplanką, pavienių žaidimų nebuvo galima perduoti naujai versijai. Dabar aplankas tiesiog sukuriamas iš naujo.
- **Žurnalas įvardija kaltininką:** jei langas neatsako ilgiau nei 1,5 sekundės, žurnalas pasižymi ir tai, kuri kita programos dalis buvo užimta.

## Patikrinimai prieš paimant (0.6.2)

Programa paklausia Steam, ką jau turite, kas yra jūsų norų ir ignoruojamų sąrašuose, ir praleidžia paketus, kurių Steam vis tiek neduotų (DLC be pagrindinio žaidimo, nėra parduotuvės puslapio). Taip taupomas laikas ir aktyvinimai.

**DLC, garso takeliai ir modifikacijos (0.9.2):** pagrindinis žaidimas imamas iš Steam parduotuvės duomenų, o bendruomenės modifikacijoms – iš parduotuvės puslapio. Be pagrindinio žaidimo Steam tokį paketą atmeta tuščiu HTTP 500; programa tada patikrina parduotuvę, paketą praleidžia visam laikui (*reikia pagrindinio žaidimo …*) ir nelaiko to pauzės ženklu.

**Iš katalogo** (1.2.0): įjungus *Laikyti podėlyje visą Steam katalogą*, pagrindinis žaidimas ir patikra, ar mokama, pirmiausia imami iš katalogo, o dar neturimos nemokamos katalogo programos (0 € su paketu, nemokamai žaidžiamos) pridedamos prie sąrašo.

**Nemokami paketai: nemokami pagrindiniai žaidimai, mokami žaidimai, kartojimo mygtukas (0.9.3):**

- **Pirma nemokamas pagrindinis žaidimas:** kai DLC reikia pagrindinio žaidimo, kuris pats nemokamas (nemokamas žaisti arba dovanojamas su -100 %), programa pirma prideda pagrindinį žaidimą, o paskui DLC, užuot jį visam laikui praleidusi. Kai kuriuos nemokamus žaisti žaidimus (pvz., *Simutrans*) galima pridėti tik Steam programoje – tada prie DLC tai parašyta, o dešinysis mygtukas › *Pridėti pagrindinį žaidimą programoje Steam* atidaro Steam diegimo langą (tiesiog jį uždarykite, žaidimas lieka jūsų bibliotekoje).
- **Praleidimai grįžta patys:** pagrindinio žaidimo laukiantys DLC grįžta į *Atviri*, kai tik turite pagrindinį žaidimą.
- **Mokami žaidimai nebebandomi:** Steam „nemokamų“ paieška išvardija ir žaidimus su nemokamu savaitgaliu ar bandomuoju laikotarpiu (pvz., *Battlefield 6* už 17,49 €). Dabar jie praleidžiami kaip *kainuoja* dar prieš programai ieškant licencijos.
- **Kartojimo mygtukas pataisytas:** *Bandyti praleistus iš naujo ▾* atidaro meniu: visi praleisti paketai (išskyrus jau turimus ir praleistus ranka) arba viena praleidimo rūšis, prie kiekvienos – skaičius. Anksčiau jis grąžindavo tik „atmestus“ paketus, todėl atrodydavo, kad nieko nedaro. „Kainuoja“ praleidimai po savaitės tikrinami iš naujo.

**Apsaugotų pasiekimų kartojimas, tikras nemokamų paketų įkėlimas iš naujo, eilutės paryškinimas (0.9.4):**

- **🔄 Įkelti iš naujo tikrai pradeda nuo nulio:** trumpas langas paklausia, ką ištrinti: paieškos podėlį (sąrašą, bendrą skaičių, pasiekimų skaičius), programų duomenų podėlį (kainas, pagrindinius žaidimus), automatinius praleidimus (kainuoja, trūksta pagrindinio žaidimo, nėra nemokamo paketo …) ir, jei norite, jūsų pačių ranka praleistus. Pasirinkimas įsimenamas. Jau pridėti pavadinimai visada lieka. Skaitikliai prasideda nuo 0 ir vėl auga, kol peržiūrima visa parduotuvė. *⚡ Įkelti VISUS*, priešingai, viską palieka ir tik tęsia ten, kur sustojo paskutinė paieška.
- **Eilutės žymėjimas dingsta:** spustelėjus bet kur už sąrašo (virš jo, mygtuką, kitą sąrašą) arba tuščią sąrašo vietą, pažymėta eilutė dabar nebežymima. Pasirinkus įrašą dešiniojo mygtuko meniu, žymėjimas lieka.

**Skaitikliai ieškant, langai tinkamame monitoriuje (0.9.7):**

- **Skaitikliai, kol vyksta paieška:** *Įkelta / iš viso* Steam bendrą skaičių rodo su *~*, kol įkelti visi puslapiai (Steam jį tik apytikriai įvertina), o *atviri* skaičiuoja tik jau įkeltus pavadinimus – tą patį skaičių kaip kortelė *Atviri*, pvz., *atviri: 10 530 · dar neįkelta: ~13 104*. Anksčiau dar neįkelti pavadinimai būdavo laikomi atvirais (23 634 vietoj 10 530). Eigos eilutėje rašoma *Įkelta: 11 600 / ~24 704*.
- **Langai atsidaro tinkamame monitoriuje:** papildomi langai (įkėlimo iš naujo langas, istorija, licencijų tvarkymas …) ir pranešimai atsidaro programos lango viduryje, tame pačiame monitoriuje. Anksčiau Windows juos padėdavo pagrindinio monitoriaus kampe viršuje kairėje – kai programa per visą ekraną antrame monitoriuje, tai atrodydavo kaip strigtis.

**Aiški priežastis vietoj „nėra nemokamos SubID“ (0.9.8):**

- **Aiškios priežastys vietoj „nėra nemokamos SubID“:** kai parduotuvės puslapyje nėra ko pridėti, sąrašas dabar pasako, kodėl: *kainuoja (17,49€, -75%)* – žaidimams, kuriems tik taikoma nuolaida ar nemokamas savaitgalis, *ankstyva prieiga be pirkimo galimybės – naujiems žaidėjams nebeparduodama*, *pašalinta iš prekybos*, *dar neišleista (netrukus)*, *nemokamai žaisti galima tik per Steam programą* arba *parduotuvės puslapyje nėra pirkimo galimybės – pašalinta arba jūsų regione neparduodama*. Mokami pavadinimai patenka į grupę *kainuoja* ir po savaitės tikrinami iš naujo.
- Anksčiau praleisti įrašai savo seną tekstą išlaiko, kol panaudosite *Bandyti praleistus iš naujo*.

**Ankstyva prieiga, uždari bandymai, dėl ribos sprendžia Steam (1.0.0):**

- **Ankstyvoji prieiga dabar atpažįstama:** 0.9.8 apie Idle Medieval Tavern vis dar rašė „nėra nemokamo SubID“. Priežastis: kiekviename Steam parduotuvės puslapyje yra stiliaus taisyklė, minintis pirkimo langelį, net jei paties langelio puslapyje nėra, o patikra ją palaikydavo langeliu. Dabar skaičiuojamas tik tikras pirkimo langelis, todėl sąraše rašoma *ankstyvoji prieiga be galimybės pirkti – naujiems žaidėjams nebeparduodama*. Kai `/api/appdetails` apie programą nieko nežino (iš parduotuvės pašalinti žaidimai), perskaitomas ir pats parduotuvės puslapis, o ne rašoma „jūsų paskyrai parduotuvės puslapio nėra“.
- **Uždari bandymai:** Gridiron, NightSpawn ir panašūs puslapiai siūlo tik *Request access* – sąrašas dabar sako *uždaras bandymas – tik per „Request access“ parduotuvės puslapyje*.
- **Apie ribą sprendžia Steam, ne mūsų skaitiklis:** savas skaitiklis (maždaug 30 per 90 minučių) Steam ribą tik spėja; dėl ranka pridėtų paketų ir kitos programos jis gali nubėgti į priekį (rodė 32/30, nors pridėti ranka dar pavykdavo). Kai jis sako „pilna“, kitas paketas vis tiek pabandomas: jei Steam jį priima, nuo tol sprendžia Steam, kol pati praneša apie ribą; tik tada prasideda pauzė.

**Ėmimo tvarka = sąrašo tvarka (1.0.3):**

- **Pirma imamas matomas viršus:** kai parduotuvės skenavimas nustatytas „naujausi“, o sąrašas surikiuotas pagal pasiekimus, buvo imami naujausi pavadinimai (dažnai be žinomo pasiekimų skaičiaus, taigi toli sąrašo apačioje), o sąrašo viršus nejudėjo. Dabar paketai imami lygiai ta tvarka, kurią rodo sąrašas: viršutinis pavadinimas patikrinamas, pridedamas ir išeina iš sąrašo *Atviri*, tada pakyla kitas.

**Prisijungimo puslapis, nors esate prisijungę = aktyvinimų riba (1.0.5):**

- **Nebėra klaidingo „seansas pasibaigė“:** po maždaug 30 paėmimų per kelias minutes Steam į kitus atsakydavo nukreipdama į savo prisijungimo puslapį – nors pats prisijungimas buvo tvarkingas (patikra kaskart sakė *prisijungta*). Programa tai palaikydavo pasibaigusiu seansu, vis jį atnaujindavo ir galiausiai paprašydavo naujų slapukų. Dabar ji prisijungimą patikrina: prisijungta, bet nukreipta į prisijungimo puslapį = Steam aktyvinimų riba, todėl prasideda įprasta pauzė, o seansas paliekamas ramybėje.

## Steam riba

Steam leidžia maždaug **30 aktyvinimų per 90 minučių** (slenkantis langas). Programa juos skaičiuoja pati (`free_window_limit` / `free_window_minutes`, keičiama) ir per pauzę (numatyta 91 minutė) laukia, užuot daužiusi Steam duris.

## Klaidų paaiškinimai

Kiekvienas Steam atsakymas (visi 84 pirkimo rezultatų kodai) rodomas paprastais žodžiais, sugrupuotas (riba, jau turima, regiono užraktas, …). **HTTP 403 esant galiojančiam prisijungimui** = šis paketas užblokuotas, jis praleidžiamas. Jei paketas atmetamas, sprendžia atsitiktiniai kiti (`free_random_checks`, numatyta 2): jei vienas praeina, atmestas paketas praleidžiamas, kitaip programa daro pauzę. Ranka: dešinysis mygtukas › *Praleisti* / *Bandyti iš naujo*.

**Nėra interneto (0.8.9):** jei Steam visai nepasiekiama, tai nelaikoma atsisakymu. Programa rodo *Nėra interneto*, laukia, kol ryšys grįš, ir tada bando tą patį paketą. Todėl ryšio dingimas niekada nesukelia pauzės ar automatinio praleidimo.

## Tik ėmimas (nuo 1.0.5)

*Paleisti* tik ima paketus. Įjungus nuolatinį ratą (`pipeline_loop`), po pauzės kiti paketai imami savaime. Pasiekimai ir žaidimo laikas paleidžiami atskirai, savo kortelėse; ankstesnė automatinė grandinė (biblioteka iš naujo → pasiekimai → žaidimo laikas) pašalinta 1.0.5.

## Sargas (0.6.9)

Kas N valandų tikrina, ar yra naujų dovanų (`free_watch_hours`, 0 = išjungta), ir jas paima (arba tik praneša).

## Tvarkyti nemokamas licencijas (0.7.0)

Išvardija jūsų paskyros nemokamas licencijas su tipu (žaidimas, demonstracinė versija, DLC, programinė įranga) ir pasiekimais. Pašalinkite nereikalingas (pvz., visas demonstracines versijas). **Žaidimai su pasiekimais apsaugoti** iš pat pradžių.

**Kodėl nemokami paketai staiga rodė ~29 000 įrašų, o ne ~24 700?** Iki 1.4.4 viso Steam katalogas pridėdavo apie 4 600 paskelbtų, bet neišleistų (*Netrukus*) žaidimų, kuriuos Steam vadina nemokamais. Demonstracinių versijų nepridėta. Nuo 1.4.5 jie lieka podėlyje ir pasirodo tik išleisti.

## Nemokami žaidimai kitose parduotuvėse (2.6.4)

Žiūri, ką dovanoja Epic, GOG ir Prime Gaming, ir jums praneša. Šiose parduotuvėse prisijungti nereikia, ir niekas už jus nepaimama: mygtukas atidaro parduotuvės puslapį, visa kita – jūsų. Prime reikia mokamos Amazon Prime narystės, o pabaigos datos Amazon nenurodo.

- **Vienas sąrašas trims parduotuvėms:** *Nemokami paketai → Epic, GOG, Prime* rodo, ką dabar dovanoja Epic, GOG ir Prime Gaming, iki kada ir kas paskelbta. Vienas spustelėjimas atidaro parduotuvės puslapį.
- **Praneša laiku:** apie naujus nemokamus žaidimus pranešama kompiuteryje, telefone ir, jei norite, Discord bei panašiai. Skiltyje „Išplėstiniai“ galite pridėti priminimą prieš pabaigą ir paskelbtus žaidimus. Ką pažymite kaip atliktą, daugiau niekada neminima.
- **Jokio prisijungimo, jokio pasiėmimo:** programa tik skaito viešus parduotuvių puslapius. Pasiimti žaidimą lieka jūsų darbas; laikykite ją draugu, kuris šaukia „nemokama pica“, bet namo jos neparneša.
- **Sąžiningai apie Prime:** Amazon nurodo tik dieną, kada žaidimas prasideda, bet niekada pabaigos, todėl sąraše parašyta „pabaiga nenurodyta“. Prime žaidimams reikia mokamos Amazon Prime narystės.
