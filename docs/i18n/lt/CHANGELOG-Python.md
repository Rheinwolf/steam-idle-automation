# Pakeitimų sąrašas – Steam Idle Automation (kompiuterio programa)

> 🌍 [English](../../CHANGELOG-Python.md) · Lietuvių

Čia trūkstama versija šios programos pakeitimų neturi.

## [4.1.4] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Pridėta – Demonstracinės versijos lieka nuošalyje ir turi savo langelį
- **Programos, įrankiai ir demonstracinės versijos atskirai:** kiekviena grupė dabar turi savo langelį visur, kur anksčiau jos buvo renkamos kartu. Demonstracinės versijos iš pradžių išjungtos, o kai kas nors jas įjungia, pasirodo maža pastaba.
- **Tikras patikrinimas:** kas yra demonstracinė versija, sako paties Steam duomenys, o ne pavadinimas. Kol demonstracinės versijos išjungtos, nė viena negauna žaidimo laiko, kad ir kaip būtų paleista. Pavadinimai, kurių Steam neatpažįsta, taip pat laukia, ir matote, kiek jų yra.
- **Nemokami paketai:** kiekvienas paketas prieš pridedant patikrinamas, ar jame nėra demonstracinių versijų.
- **Testai:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Pataisyta – Programa nebeužstringa
- **Nebėra sąstingio:** nuo v4.0.0 gyvas mazgas ir žaidimų paveikslėlių įkėlimas galėjo amžinai laukti vienas kito. Langas užstrigdavo, procesorius dirbdavo beveik 100 %, o telefono programėlė sakydavo, kad kompiuteris neprisijungęs. Dabar nė vienas nelaukia kito.
- **Dėl to išjungėte mazgą?** Galite jį vėl įjungti.
- **Testai:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Pridėta – Pirkti trūkstamas korteles: užbaikite pradėtus rinkinius ir pažiūrėkite, ką tai duoda jūsų Steam lygiui
- **Užbaikite, ką pradėjote:** sąrašas dabar rodo tik tai, ko dar trūksta kitam kiekvieno rinkinio ženkliukui, todėl iš 22 rinkinio kortelių lieka sauja. Skaičius iki pasirinkto ženkliuko lygio – už vieno bakstelėjimo.
- **Rikiuokite savaip:** mažiausiai trūkstamų kortelių, pigiausi, daugiausia žaisti arba pagal pavadinimą, dabar ir telefone.
- **Ką tai duoda:** puslapis pasako, kiek ženkliukų ir maždaug kiek pinigų reikia kitam Steam lygiui ir kiek XP duoda visi atviri rinkiniai kartu. Pilni rinkiniai ir kortelės, kurios dar krenta nemokamai, skaičiuojami atskirai.
- **Testai:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Pridėta – Gyvas mazgas apžvalgoje
- **Vienas žvilgsnis parodo, kas veikia:** kiekvienas veikiantis žaidimas yra šviesos taškas, keliaujantis plieninėmis vielomis, oranžinis dėl valandų, mėlynas dėl pasiekimų. Žalias taškas kelyje, kol pridedami nemokami paketai. Kol kas nors veikia, erdvėje siūbuoja ir pats mazgas; kai niekas neveikia, jis stovi kaip šaltas plienas ir nenaudoja jokios skaičiavimo galios.
- **Naujienos kaip šviesa:** kiekvienas naujas pasiekimas kartą per visą mazgą paleidžia mėlyną šviesos žiedą, kiekvienas naujas nemokamas paketas – žalią.
- **Renkatės jūs:** nustatymuose, skiltyje „Dizainas“, mazgas gali judėti, stovėti arba būti išjungtas. Mažame lange jis persikelia į plytelę „Dabar veikia“, todėl sąrašas nepraranda nė vienos eilutės.
- **Testai:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Pataisyta – Pirkti trūkstamas korteles: kompiuteris skaito kiekvieno rinkinio kainas
- **Visi, ne tik pirmi dešimt:** kompiuteris dabar po truputį skaito visų tinkamų rinkinių kainas, nesvarbu, ar telefonas atidarytas. Steam jis klausia pakankamai lėtai, todėl ilgas sąrašas trunka kelias valandas, o paleistas iš naujo tęsia ten, kur sustojo.
- **Sena kaina lieka matoma, su data:** anksčiau po šešių valandų ji dingdavo ir grįždavo kaip „kaina nežinoma“. Krepšelis ir toliau niekada nepildomas senomis kainomis; kompiuteris pirma iš naujo paklausia Steam.
- **Matote, kiek pažengta:** kompiuteris ir telefonas rodo, pavyzdžiui, „120 iš 507“ ir pasako, kodėl kainos dar trūksta.
- **Testai:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Pataisyta – Langas lieka pasiekiamas, kai monitoriai išjungiami ir įjungiami
- **Vėl savo vietoje:** kai monitoriai išjungiami ar įjungiami, Windows langą nublokšia kur papuola. Praėjus maždaug trims sekundėms, kai viskas nurimsta, programa grąžina jį ten, kur buvo, į tą patį monitorių.
- **Antraštės juosta lieka ekrane:** kai kurie puslapiai langą padarydavo aukštesnį už monitorių, ir jis augo aukštyn, kol antraštės juostos niekas nebepasiekdavo. Dabar to negali joks puslapis.
- **Laikomas F11 skaičiuojamas kartą:** anksčiau iki 31 karto per sekundę buvo šokinėjama tarp viso ekrano ir lango, o užduočių juosta mirgėjo kartu.
- **Testai:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Pridėta – Grįžo dvylika senojo lango smulkmenų
- **Paklausia, kol dar neskauda:** „Ištrinti prisijungimo profilį“ dabar pirma paklausia. O jei trinate Steam katalogą, klausimas iš anksto pasako, kad jo įkėlimas iš naujo trunka apie pusvalandį.
- **Netyli:** jei nustatymų išsaugoti nepavyksta, pranešimas lieka, kol pavyks, o programa kas minutę bando vėl. Žurnalas dabar pasako, kada eiga pereina į budėjimą ir kodėl paleidimas dar laukia kainų ar perėjimo laikų.
- **Nemokami paketai:** dalyje „Rūšys“ išjunkite „Naudoti Steam parduotuvės paiešką“, ir bus apdorojamas tik jūsų įklijuotas SteamDB sąrašas. Po sąrašu matote, kurios eilutės dabar ekrane.
- **Paaiškinimai ir klavišas:** patarimai grįžo prie paleidimo mygtukų, atsarginių kopijų, parduotuvės paieškos ir virš piktogramos prie laikrodžio. Klavišas Delete išima žaidimą iš grojaraščio, o žurnalas vėl užrašo daugiau pakeitimų.
- **Testai:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Pridėta – Patys nustatote, kiek atsitiktinių paketų patikrinama po atsisakymo
- **Atsitiktiniai paketai patikrai po atsisakymo:** po atsisakymo sprendžia 1, 2, 3, 5 arba 10 atsitiktinių paketų, arba tiek, kiek reikia, kol vienas pavyks. Iš pradžių nustatyta 2. Rasite skiltyje „Nustatymai › Nemokami paketai“.
- **Vienas jungiklis vietoj trijų:** „Kol vienas pavyks“ bando toliau ir per pauzę, vis ilgesniais tarpais nuo 1 iki 10 minučių ir visada su kitu paketu. Jis pakeičia senąjį bandymą per pauzę, jo intervalą ir automatinį praleidimą po nesėkmių.
- **Testai:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Pataisyta – Vienas atmestas paketas nebestabdo visų kitų nemokamų paketų
- **Eilė vėl juda:** Steam atmetus paketą, programa antrą kartą klausė priežasties, patekdavo į prisijungimo puslapį ir palaikydavo tai Steam aktyvinimų riba. Dabar galioja pirmas Steam atsakymas. Po atsisakymo sprendžia du atsitiktiniai paketai: jei vienas praeina, atkrenta tik atmestas paketas; jei ne, programa daro pauzę. Kiekviena patikra traukia kitus.
- **Grįžo paties Steam žodžiai:** paketas rodo, ką Steam iš tikrųjų pasakė. Jei trūksta pagrindinio produkto, paketas iškart keliauja į „Praleista“, be pauzės.
- **Testai:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Pataisyta – Viso ekrano režimas turi matomą išėjimą, o antras paleidimas neatidaro antros programos
- **Durys su rankena:** po F11 didinimo mygtukas perjungdavo tik tarp viso ekrano ir išdidinto lango. Dabar antraštės juosta rodo „Išeiti iš viso ekrano“. Išeiti padeda ir Esc, dvigubas spustelėjimas, didinimo mygtukas bei antraštės juostos patraukimas – grįžtama į ankstesnį dydį.
- **Vienos pakanka:** jei programa jau veikia, kitas paleidimas iškelia jos langą į priekį, užuot atidaręs antrą programą, kuri tuos pačius žaidimus paleistų dar kartą. Jei ji kaip tik užsidaro, naujoji palaukia. Žurnalas dabar pasako, kas ją paleido ir kaip keičiasi langas.
- **Nebesitraukia:** išdidintas uždarytas langas kaskart paleidus prarasdavo apie 16 pikselių. Dabar jis savo dydį išlaiko.
- **Testai:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Pakeista – Kiekvienas sąrašas užpildo langą, kad ir koks jo dydis
- **Nebėra tuščios vietos:** kiekvienas didelis sąrašas dabar siekia apatinį kraštą – kortelėse „Žaidimo laikas“, „Pasiekimai“, „Nemokami paketai“ ir visuose kituose puslapiuose, esant bet kokiam lango dydžiui. Iki šiol pilniausias puslapis nustatydavo aukštį kitiems, o po jais plytėjo dirvonai.
- **Mastelis lieka viduje:** didinant ar mažinant keičiasi tik eilutės, tekstas ir paveikslėliai. Sąrašo rėmas nejuda. Eilutės ir toliau niekada neperkertamos pusiau.
- **Trimis parinktimis mažiau:** vienodo aukščio, jį turinčių sąrašų ir pastovaus eilučių skaičiaus nebėra. Senos vertės jūsų nustatymuose nebeturi jokio poveikio.
- **Testai:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Pataisyta – Tylūs naujinimai palieka darbalaukio nuorodą, o nepavykęs Setup tai pasako
- **Jūsų darbalaukis lieka toks, koks yra:** kai Windows Setup veikia be lango, pavyzdžiui, iš scenarijaus ar paketų tvarkytuvės, naujinimas nebeištrina darbalaukio nuorodos. Jūsų pačių ištrinta nuoroda irgi negrįžta. Naujinimai iš pačios programos šios klaidos niekada neturėjo.
- **Nesėkmė vadinama nesėkme:** jei įdiegti nepavyksta, Windows Setup be lango dabar baigiasi klaidos kodu, o ne praneša apie sėkmę. Tą patį daro ir Setup langas sistemoje Linux.

- **Testai:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Pridėta – Šriftų kauliukas: kitas šriftas kas kelias minutes, valandas, dienas, savaites ar mėnesius
- **Staigmena pagal tvarkaraštį:** įjungus „Keisti šriftą atsitiktinai“ skiltyje „Šriftai“, langas ištraukia naują šriftą kas 20 minučių, kas 3 dienas arba kartą per mėnesį – kaip norite. Kol neįjungsite, tai išjungta.
- **Jūsų taisyklės:** pasirinkite, kurie šriftai dalyvauja (pridedami, mėgstami, esantys šiame kompiuteryje ar visi), kokių rūšių ir ar keičiasi viskas, tik antraštės, ar kiekviena dalis atskirai. Joks šriftas nepasikartoja, kol savo eilės nesulaukė visi.
- **Visada yra kelias atgal:** „Sugrąžinti mano šriftą“ pranešime, prie laikrodžio esančiame meniu arba Ctrl+Shift+F iškart grąžina jūsų šriftą. Tie mygtukai visada rašomi įprastu šriftu, net jei kauliukas išrideno hieroglifus.
- **Netrukdo:** dalyvauja tik šriftai, mokantys rašyti jūsų kalba, iš interneto nieko neįkeliama, o keitimas palaukia, kol rašote, slenkate ar atsakote į klausimą. Idlinimas viso to nepastebi.
- **Išbandykite šriftus su savo tekstu:** skiltyje „Šriftai“ jūsų bandomasis tekstas gali būti rodomas kiekvienoje sąrašo eilutėje („Ir sąraše“), su paruoštais raidžių ir panašių ženklų, pavyzdžiui, 0 ir O, pavyzdžiais. Geriausius pažymėkite žvaigždute.
- **Atskiri puslapiai:** nustatymai dabar baigiasi puslapiu „Šriftai“, o po juo – „Kalbos“. Kalbos parsiunčiamos ir pašalinamos tiesiai ten, be dar vieno lango, o tarmės gaus savo sąrašą.

- **Testai:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Pridėta – Kalbos ir šriftai gyvena tik savo aplankuose
- **Įdėjote – ir yra:** įdėkite kalbos failą į `languages` arba šriftą į `fonts`, ir po kito paleidimo galėsite jį pasirinkti. Ištrinkite – ir jo nebėra. Nieko kito keisti nereikia.
- **Trūksta – ne tragedija:** kas sugadinta ar ko nėra, tyliai praleidžiama, tik žurnalas tai pasižymi. Jei trūksta pasirinktos kalbos, programa kalba angliškai, o jei ir jos nėra – bet kuria rasta; jei trūksta šrifto, imamas įprastas. Ji pasileidžia net tada, kai abu aplankai tušti.
- **Kiekvienas failas kalba už save:** kalbos failas pats pasako savo pavadinimą, rašymo kryptį ir skaičių formatą. Bendro sąrašo nebėra, todėl vienas failas negali pakišti kojos kitiems.
- **Jūsų pačių failai lieka:** Setup, naujinimai ir parsiuntimas jų neliečia. Jei pakeitėte programos kalbos failą, prieš naujinimui jį pakeičiant, jūsų variantas išsaugomas duomenų aplanke.
- **Tiesiai į aplanką:** „Tvarkyti kalbas“ turi naują mygtuką „Atidaryti aplanką“. Kalbos dabar išdėstytos pagal abėcėlę, o anglų yra pirma.

- **Testai:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Pridėta – Naršyklės plėtinys: turgaus vertės Steam puslapiuose
- **Kiek kas verta:** turgaus paieškoje ir jūsų inventoriuje mažas ženklas ant kiekvieno daikto rodo, kiek už jį gautumėte atskaičius mokesčius ir kiek jų turite. Vertės ateina iš to, ką programa jau žino, todėl pilnas puslapis Steam nekainuoja nė vieno klausimo. „≈“ žymi apytikrę vertę iš viso turgaus sąrašo.
- **Daiktas, kurio puslapis atidarytas:** kaina, kiek gaunate atskaičius mokesčius, kiek jų turite, pokytis per 30 dienų ir per metus, paskutinių metų ribos ir pardavimai per paskutines 24 valandas.
- **Jūsų inventorius:** inventoriaus puslapis rodo, kiek daiktų turite ir kiek jie duotų atskaičius mokesčius.
- **Ženkliukai:** ženkliuko puslapyje vienas spustelėjimas sužino, kiek kainuoja kitam lygiui ir aukščiausiam lygiui trūkstamos kortelės. Kitas mygtukas su tomis kortelėmis atidaro pačios Steam pirkimo puslapį.
- **Tik žiūri:** plėtinys niekada nieko neperka, neparduoda ir nepatvirtina – tai darote jūs platformoje Steam. Kiekvieną dalį galima išjungti, o jūs pasirenkate, kokią sumą ženklai rodo ir nuo kokios sumos jie atsiranda.

- **Testai:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Pataisyta – Kalbos lieka, atjungtos modifikacijos nedingsta, programos pasileidžia patikimai
- **Sugadintas kalbos failas pasitraukia į šalį:** programa tada ima kitą gerą, užuot rodžiusi spragas. Vienas nepavykęs siuntimas nebestabdo kitų, apie klaidą pranešama vieną kartą, o ne vis iš naujo, ir pašalinus ekrane rodomą kalbą langas nebenulūžta.
- **„Programos jūsų žaidimams“ neužstringa:** viena nepasileidžianti programa nebestabdo kitų, o kaip tik užsidaranti vėl pasileidžia su kitu žaidimu. Išvalyta istorija lieka išvalyta. Sistemoje Linux pasileidžia ir nuorodos bei paprasti scenarijai.
- **Atjungtas diskas – ne dingimas:** „Workshop modifikacijos“ nebepraneša, kad jūsų modifikacijos dingo, vien dėl to, kad trūksta disko. Viena netelpanti ar neperskaitoma modifikacija nebenutraukia kitų kopijavimo.
- **„Šriftai“ nieko nepamiršta:** šriftai su apostrofu pavadinime veikia, šriftas atjungtame diske lieka pasirinktas, o pilnas diskas nebeatima įkeltų šriftų sąrašo.
- **Naudojamas failas yra tik naudojamas:** jei „Gėdos krūva“, „Žaidimų dienoraštis“, „Steam atsisiuntimai“ ar žaidimo istorija akimirką negali perskaityti savo failo, į jo vietą nebededa senesnės kopijos. Sistemoje Windows langas rečiau laukia, kol kas nors išsaugoma.

- **Testai:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Pridėta – Pasirinkite šriftą: 60 pridedama, dar per 1 800 pagal poreikį
- **Kiekvienai daliai savas šriftas:** skiltyje „Išvaizda“ → „Šriftai“ pasirenkate, kuo rašomas tekstas, antraštės, sąrašai ir kodas. Langas pasikeičia iškart, o vienas spustelėjimas grąžina įprastą šriftą.
- **Sąrašas, susidorojantis su tūkstančiais:** kiekvienas pavadinimas parašytas savo šriftu dar prieš jį įkeliant. Ieškokite ir filtruokite pagal tipą, kilmę bei raštą ir išbandykite savo sakinį bet kokiu dydžiu.
- **Įkelkite tik tai, kas patinka:** 60 šeimų ateina su programa. Per 1 800 nemokamų iš Google Fonts galima įkelti po vieną mygtuku „Įkelti“, visada patikrintas ir su licencija.
- **Jūsų pačių rinkinys:** skiltyje „Savi aplankai“ parodote programai savo šriftų aplankus. Jie tik skaitomi, juose niekas nekeičiama ir nekopijuojama.
- **Jokių tuščių langelių:** ko šriftas parašyti nemoka, pavyzdžiui, arabiškai, hindi kalba ar japoniškai, parašo kitas tinkamas. 19 raštų ateina maži Noto šriftai, jei jūsų sistema jų neturi.

- **Testai:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Pataisyta – Pastabos niekada neperrašomos, ir joks paleidiklis nepraranda savo žaidimų
- **Niekas neperrašo jūsų pastabos:** prieš išsaugodamos „Žaidimų pastabos“ pasižiūri, kas faile yra dabar. Jei pastabą tuo metu pakeitė kitas kompiuteris ar jūsų telefonas, programa tai pasako, o jūsų tekstas lieka lange.
- **Uždaryta reiškia išsaugota:** pastabos langas užsidaro tik tada, kai pastaba tikrai įrašyta. Akimirką naudojamas failas ar kita Steam paskyra nebeatima teksto, ir jis niekada nepatenka į ne tą paskyrą.
- **Priminimai skaičiuoja teisingai:** miego režimas ir pakeistas laikrodis nebegadina žaidimo laiko, o perrašyta pastaba rodoma vėl.
- **Vienas sugadintas failas nieko nestabdo:** jei paleidiklis turi neperskaitomą failą, „Kitų parduotuvių žaidimai“ vis tiek rodo viską iš kitų jo failų, o likusius palieka iš praėjusio karto. Iki šiol galėjo trūkti visų to paleidiklio žaidimų.
- **Naujiena yra tik tai, kas nauja:** pirmą kartą skaitomas paleidiklis, kitas palyginimo būdas ar antras kompiuteris su tuo pačiu aplanku nebeatneša pranešimų apie žaidimus, kuriuos turite jau daug metų.
- **Paslėpta lieka paslėpta:** paslėptas žaidimas nebeatsiranda skiltyje „Kitų parduotuvių žaidimai“, kai jis ateina tik iš šeimos bibliotekos arba jūsų biblioteka dar įkeliama. Valandos rodomos su skaitmeniu po kablelio, todėl pusė valandos nebėra „0 val.“.

- **Testai:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Pataisyta – Steam Cloud tikrai kopijuojama, o žaidėjų skaičius žino, kas įprasta
- **Kopijos tikrai ateina pačios:** kas „Išsaugojimai Steam Cloud“ atidarydavo kas kelias dienas, tas vis atidėdavo automatinį kopijavimą. O po klaidos, sustabdymo ar programos pabaigos jis dabar tęsiasi po kelių valandų arba per kitą paleidimą, o ne tik po kelių dienų.
- **Vienas sugedęs puslapis nieko nestabdo:** jei Steam negali parodyti vieno žaidimo failų, visų kitų vis tiek nukopijuojami. O jei Steam savo puslapį perdarytų, programa nebetvirtina turinti pilną kopiją.
- **Dvi paskyros, du aplankai:** jei dvi to paties kompiuterio paskyros turi tą patį žaidimą, kiekviena gauna savo aplanką. Iki šiol viena galėjo išstumti kitos išsaugojimus iš senesnių versijų.
- **Keisti pavadinimai, gilūs aplankai:** failai su umliautais ar tarpais adrese ateina, kaip ir labai ilgi keliai sistemoje Windows.
- **Jokio begalinio laukimo:** niekada neatsakantis tinklo diskas nebelaiko kompiuterio įjungto. O žaidimas, kurį atidarote, kol Steam dar klausiama, dabar rodo savo failus, o ne tuščią sąrašą.
- **„Žaidėjų skaičius“ mokosi net retai žiūrėdamas:** žiūrint kas penkias dienas ar rečiau, įprastas skaičius niekada nebūdavo žinomas. Žaidimai be atsakymo nebestabdo visų kitų, o nuo nulio pabudęs žaidimas yra pačiame viršuje.
- **Išjungta reiškia išjungta:** jei „Žaidėjų skaičius“ išjungiate vidury žiūrėjimo, jis iškart baigiasi. Didelės bibliotekos nebestabdo lango, kol išsaugoma, ir išeinant niekas neprarandama.

- **Testai:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Pataisyta – Paleidimo parametrai lieka sveiki, slaptažodžiai lieka paslėpti, ir nė vienas DLC nepraleidžiamas
- **Slaptažodžiai lieka kompiuteryje:** „Paleidimo parametrai“ dabar juos telefonui paslepia ir tada, kai jie yra viengubose kabutėse, po kabliataškio ar žiniatinklio adrese.
- **Pridedama tik tai, ko trūksta:** šablonas su `-novid -nojoy` nebeprideda `-novid` antrą kartą. Kintamieji, tokie kaip `PROTON_LOG=1`, lieka pačiame priekyje, kitaip žaidimas nebūtų pasileidęs.
- **Nieko neištrinama per klaidą:** jei redaguojate kelis žaidimus su skirtingais paleidimo parametrais ir tuščioje eilutėje paspaudžiate OK, visi lieka tokie, kokie yra. Ką nors pašalinant nebeliečiami žaidimai, kurie to niekada neturėjo.
- **Paruošta iškart:** paleidimo parametrai atsidaro ir dar neįkėlus jūsų bibliotekos. Ką pakeičiate pačioje Steam, pastebima net tada, kai kitas pakeitimas dar laukia.
- **„Jūsų žaidimų DLC“ serveryje:** be lango puslapis visada sakydavo, kad ryšio su Steam nėra. Dabar jis ir ten rodo jūsų DLC.
- **Skaičiuojamas kiekvienas DLC:** žaidimai, turintys daugiau nei 500 DLC, būdavo nukerpami, o Train Simulator jų turi beveik 900. Ir esant tūkstančiams nuolaidų langas nebestovi kelias sekundes.
- **Jokio klaidingo pavojaus:** pakeitus parduotuvės šalį, nebe kiekvienas DLC skelbiamas kaip nauja nuolaida. Žiūrėjimo metu pakeista parinktis nebepamirštama.

- **Testai:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Pataisyta – Po siuntimo idlinimas visada grįžta, o „Sustabdyti viską“ pasiekia kiekvieną klausimą Steam
- **Vietos užleidimas visada baigiasi:** jei Steam aplankas nustodavo atsakyti, pavyzdžiui, išjungtas tinklo diskas, idlinimas galėjo likti pristabdytas amžinai. Dabar visada galioja jūsų nustatytas ilgiausias laikas.
- **„Steam atsisiuntimai“ praleidžia mažiau:** mažas naujinimas, prasidėjęs ir pasibaigęs tarp dviejų žiūrėjimų, dabar atsiranda sąraše. Jūsų ignoruojami žaidimai vis tiek skaičiuojami, kai programa tikrina, ar Steam užimta, o atgal atsuktas laikrodis nebepainioja greičio.
- **Parinktys veikia iškart:** išjungus stebėjimą baigiasi ir vietos užleidimas, o kompiuteris nebelaikomas pabudęs. Kiek laiko laikomas sąrašas, galioja iškart, o „Žiūrėti dabar“ rezultatą parodo net tada, kai stebėjimas išjungtas.
- **„Sustabdyti viską“ pasiekia viską:** dabar sustabdomi ir skilties „Nebeparduodami“ klausimai. Pakeitus kitą parinktį, nebepaleidžiami iš naujo klausimai apie jūsų Steam lygį. Kol keičiate paskyrą ar esate neprisijungę, parduotuvė paliekama ramybėje.
- **„Nebeparduodami“ klausia mažiau:** jei parduotuvė atsakyme praleidžia žaidimą, jo vėl klausiama anksčiausiai po valandos, o ne kas 30 sekundžių. Parduotuvė, žinanti tik kelis jūsų žaidimus, nebelaikoma pasikeitusia.
- **Pastabos lieka:** jei žaidimo jūsų bibliotekoje trumpam trūksta, diena, kai jis dingo iš parduotuvės, laikoma 90 dienų.

- **Testai:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Pataisyta – „Trofėjų spinta“ prisipildo ir be pasiekimų režimo, o „Gėdos krūva“ žino tikrąjį jūsų tempą
- **„Trofėjų spinta“ nebelieka tuščia:** ji žinojo tik žaidimus, kurių pasiekimus anksčiau buvo suskaičiavęs pasiekimų režimas. Dabar ji klausia apie kiekvieną žaidimą, o apie neseniai žaistus – per kiekvieną žiūrėjimą iš naujo.
- **Skaičiuojamas ir pirmasis:** pirmasis žaidimo pasiekimas ir viskas ką tik pradėtame žaidime dabar atsiranda tarp naujausių ir pranešimuose. Anksčiau taip buvo tik su žaidimais, kurie jau turėjo bent vieną.
- **Mažiau klaidingų pavojų:** vienas žaidimas, apie kurį Steam nieko nesako, nebeleidžia jūsų profiliui atrodyti privačiam. Tuščia biblioteka nebeištuština spintos, o penkiasdešimt pasiekimų su 0,0 % turintis žaidimas nebeslepia kitų savo pasiekimų.
- **„Sustabdyti viską“ galioja:** pakeitus parinktį, klausimai Steam nebepaleidžiami iš naujo. Apie tai, kas perskaityta prieš sustabdant, vis tiek pranešama.
- **„Gėdos krūva“ paskyras laiko atskirai:** jei pakeičiate SteamID, kol skaitomas sąrašas, vienos paskyros valandos nebepatenka į kitos užrašus.
- **Tikresnis tempas:** ką žaidėte su Steam Deck ar kitu kompiuteriu, dabar skaičiuojama ir skiltyje „Gėdos krūva“. Naujai įtraukti žaidimai savo perėjimo laiką gauna iškart, o laikas, kurį įrašote, kol skaitomas sąrašas, nebeprapuola.

- **Testai:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Pataisyta – „Atlaisvinti vietos“ ir „Žaidimų dienoraštis“ sako tą patį, ir niekas neišnyksta be klausimo
- **Visur tos pačios tikrosios valandos:** „Atlaisvinti vietos“, „Žaidimų dienoraštis“ ir „Ką šiandien žaisti?“ idlinimą dabar atima vienodai. Žaidimas, idlintas po to, kai įkelta biblioteka, anksčiau turėdavo per mažai tikrųjų valandų arba atrodydavo ką tik žaistas.
- **Pirma žaista, vėliau idlinta:** Steam saugo tik paskutinę datą. „Atlaisvinti vietos“ dabar paklausia dienoraščio, kada iš tikrųjų žaidėte, todėl toks žaidimas nebesiūlomas kaip nepaliestas.
- **Visada pirma klausimas:** abu įdiegtų žaidimų sąrašai dabar paklausia prieš ką nors siųsdami Steam, net jei yra kopija. Nepilna išsaugojimų kopija nebelaikoma kopija. Po to Steam vis tiek paklausia pati.
- **„Sustabdyti viską“ galioja:** telefone atidarytas puslapis skaitymo nebepaleidžia iš naujo. Senesnis nei dešimties minučių sąrašas perskaitomas iš naujo, kai į jį žiūrite, o biblioteka, kurią Steam žino dviem pavadinimais, skaičiuojama vieną kartą.
- **Dienoraštis** randa jūsų paskyrą, net jei ji paaiškėja tik vėliau, per senus seansus išmeta iškart ir prisipildo pats, kai tik įkelta biblioteka.
- **Telefonai:** telefonas, kuriam neleidžiama matyti puslapio, nebegali spausti ir jo mygtukų. Tai galioja skiltims „Atlaisvinti vietos“, „Žaidimų dienoraštis“, išsaugojimams, ekrano kopijoms, Steam lygiui, Steam patikrai, kainoms ir norų sąrašui.

- **Testai:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Pataisyta – Saugesnis ekrano kopijų kopijavimas ir švelnesnė Steam patikra
- **Niekas niekada nepakeičiama:** kopija įrašoma šalia savo vietos, palyginama su originalu ir tik tada gauna pavadinimą. Jei tą pačią akimirką kita programa ten padeda failą tokiu pavadinimu, lieka abu.
- **Vienas blogas paveikslėlis nieko nestabdo:** neperskaitoma ekrano kopija ar žaidimas, kurio aplankas nepriima failų, nebestabdo kitų žaidimų paveikslėlių. Pilnas diskas dabar įvardijamas kaip priežastis.
- **Aplankas:** „Vėl kopijuoti trūkstamas“ pirma įsitikina, kad aplankas pasiekiamas, ir tik tada ką nors pamiršta. Aplankas pačios Steam aplanko viduje atpažįstamas ir tada, kai jis vadinasi kitaip, pavyzdžiui, per nuorodą.
- **Steam patikra klausia švelniai:** tarp bet kurių dviejų užklausų yra pauzė. Jei Steam sako, kad per daug, tas adresas 15 minučių paliekamas ramybėje, net jei patikrą paleidžiate ranka.
- **Antras žvilgsnis** klausia tik to, kas kėlė abejonių, o ne visko iš naujo. Pusiaukelėje sustabdytas klausimas nebelaikomas ženklu „Steam kažką pakeitė“.
- **„Sustabdyti viską“** Steam patikrą laiko sustabdytą, net jei iškart po to pakeičiate vieną jos parinkčių.

- **Testai:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Pataisyta – Išsaugojimai, kurie lieka saugūs
- **Patikrinta, ir tik tada skaičiuojama:** kiekviena baigta kopija prieš ją pasiliekant dar kartą perskaitoma. Tuščia ar sugadinta nebelaikoma kopija, o neperskaityti failai įvardijami.
- **Grąžinama viskas arba nieko:** pirma patikrinama kopija, o jūsų išsaugojimai pakeičiami tik tada, kai paruoštas kiekvienas failas. Pilnas diskas nebepalieka jūsų su puse išsaugojimo.
- **Tvarkymas:** ką tik padaryta kopija visada lieka, nepilnos kopijos nebeišstumia pilnų, o dvi to paties kompiuterio Steam paskyros nebeišstumia viena kitos kopijų.
- **Išjungimas ir perkėlimas:** kompiuteris užmiega ar išsijungia tik tada, kai padaryta ką tik žaisto žaidimo kopija, o kol kopijų aplankas keliauja į kitą vietą, naujos kopijos palaukia.
- **„Sustabdyti viską“** dabar baigia ir ranka paleistą kopijavimą, užbaigus tą žaidimą, prie kurio jis yra. Sustabdytas žvilgsnis į jūsų Steam lygį po pusės minutės nebeprasideda iš naujo.
- **Pageidaujamos kainos:** apie dovanojamus žaidimus pranešama, prieš pirmą kainą nustatytas pageidavimas išlaiko savo vertę, o pakeitę šalį vėl sužinote apie pasiūlymus. Ilgi norų sąrašai mažiausią kainą gauna kiekvienam žaidimui.
- **Steam lygis:** jei Steam svetainėje prisijungta kita paskyra, jos kortelės nebesumaišomos su jūsų lygiu.

- **Testai:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Pataisyta – Sustabdyta lieka sustabdyta
- **Kortelių sargas:** žaidimai, kuriuos sustabdėte ranka arba mygtuku „Sustabdyti viską“, dabar tikrai ilsisi, kol atsiranda daugiau kortelių. Anksčiau sargas galėjo juos iškart vėl paleisti.
- **„Sustabdyti viską“ ir išėjimas** dabar baigia ir prarastų 100 % patikrą bei sumokėtų kainų skaitymą. Nutrauktas žvilgsnis vėliau pakartojamas, o ne laikomas atliktu, ir pranešimas apie pinigų grąžinimo terminą nebeprapuola.
- **Steam paskyros keitimas:** vienos paskyros sumokėtos kainos ir likusios kortelės neberodomos kitoje, o jūsų būsena draugams atstatoma prieš užsidarant Steam.
- **Pinigų grąžinimo apsauga:** jei kortelių sargas po paskyros keitimo tęsia, jis ir toliau neliečia žaidimų, kuriuos galite grąžinti.
- **Sąžiningas pranešimas:** jei kortelių sargas kai kuriuos žaidimus praleido, jis nebesako, kad surinktos visos kortelės.

- **Testai:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Pataisyta – Pardavimas nebenutraukiamas
- **Inventoriaus pardavimas:** kol jūsų daiktai keliami į turgų, kompiuteris lieka įjungtas, naujinimai palaukia, o išeinant pirma paklausiama. Prieš pakeičiant Steam paskyrą, pardavimas tvarkingai užbaigiamas.
- **Likęs pardavimo laikas:** jis stovi, kol pardavimą pristabdote arba turite pirma patvirtinti pasiūlymus. Anksčiau jis bėgdavo toliau.
- **Paslėpti žaidimai nepatenka į pranešimus:** naujienos ir prarasti 100 % jų nebemini, o skaičiai ant mygtukų sutampa su sąrašais.
- **Draugų pasiekimai:** valandas slepiantys draugai vėl skaitomi iki galo, todėl nauji pasiekimai pasirodo. Tuščias Steam atsakymas nebelaikomas „nėra pasiekimų“.
- **Naujienos:** seną įrašą galima vėl pažymėti neskaitytu, net jei įrašų tūkstančiai.

- **Testai:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Pataisyta – Pakeitimų sąrašas vėl rodo teisingus tekstus
- **Perėjus iš senos 5.x:** pakeitimų sąrašo langas rodydavo tekstus senesnių versijų, kurios kadaise turėjo tą patį numerį. Dabar programa tokius likučius pastebi pati ir įkelia teisingus tekstus. Automatiniai naujinimai dėl likusio įrašo taip pat nebelieka išjungti.
- **Užuomina „rodoma angliškai“** dabar atsiranda tik prie versijų, kuriose kas nors tikrai parašyta angliškai.
- **Naujas mygtukas „Ištrinti ir sudaryti iš naujo“** po versijų sąrašu: jis ištrina tik išsaugotus pakeitimų sąrašo tekstus ir įkelia juos iš naujo. Nustatymai ir žaidimo laikas neliečiami, o be interneto lieka senieji tekstai.
- **Testai:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Pridėta – Naršyklės plėtinys: kaina ir mažiausia kaina parduotuvės puslapiuose
- **Kaina ir mažiausia kaina:** dar neturimo žaidimo parduotuvės puslapyje langelis rodo šiandienos kainą, visų laikų mažiausią kainą su jos diena ir kiek jos skiriasi. Esant mažiausiai kainai jis nusidažo žaliai. Tam programos kainų nustatymuose reikia jūsų nemokamo IsThereAnyDeal rakto.
- **Be rakto:** langelis rodo mažiausią kainą, kurią matė pati programa, ir nuo kada ji stebi. Ji netvirtina, kad tai visų laikų mažiausia.
- **Galima reguliuoti:** išjunkite programoje arba plėtinyje, rodykite ir prie turimų žaidimų, pasirinkite, kiek arti mažiausios kainos langelis tampa žalias.
- **Valiutos:** kainos zlotais, frankais, Kanados doleriais ir daugeliu kitų dabar atpažįstamos kaip tokios, o ne palaikomos eurais ar JAV doleriais.
- **Testai:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Pataisyta – Žaidimo laiko planai nebeužstringa
- **Blokai su „Kaip nurodo grojaraštis“:** jei grojaraštis siekdavo kainos už valandą arba žaidimo perėjimo, blokas laukdavo amžinai ir niekas nepasileisdavo. Dabar jis veikia, o nustatymai rodo tinkamas parinktis.
- **Naujas tikslas galioja kiekvienam žaidimui:** padidinus valandas, pakeitus planą ar iš naujo metus kauliuką, jau baigti žaidimai likdavo „atlikti“. Dabar jie tęsia iki naujojo tikslo.
- **Senesnės telefono programėlės ir komandų eilutė:** keičiant valandas keičiasi tik valandos. Anksčiau blokas taip galėjo virsti kitos rūšies bloku.
- **Be lango (serveris):** iš telefono atėjęs planas, kurio tikslas yra kaina, savo kainas dabar įkelia iškart.
- **Pasivijimo skaičiuoklė:** priimamos Steam nuorodos, kuriose yra „=“.

- **Testai:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Saugumas – Saugumo radiniai patikrinti, spragos uždarytos
- **Aplankai (Linux):** santykinis kelias kintamajame `XDG_CONFIG_HOME` ar `XDG_DATA_HOME` dabar ignoruojamas, kaip sako standartas. Anksčiau nustatymai ir raktas galėjo atsidurti bet kuriame aplanke, iš kurio paleista programa.
- **Keliai iš išorės:** sistemos kintamųjų aplankai, Steam aplankas ir Steam biblioteka dabar pereina vieną bendrą patikrą, priimančią tik pilnus kelius. Jūsų duomenys lieka ten, kur yra.
- **Prisijungimo naršyklė (Linux, macOS):** prieš prisijungiant uždaroma tik likusi šios programos prisijungimo naršyklė. Anksčiau galėjo kliūti ir kitai programai, kurios komandoje yra panašus kelias.
- **AppImage:** komandų eilutė iš naujo pasileidžia tik iš tikro `.AppImage` failo.
- **Steam Deck įskiepis:** uždarytos dvi praneštos sudarymo įrankio spragos. Pats įskiepis nepakeistas.

- **Testai:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Pridėta – Vienodo dydžio sąrašai kiekviename režime ir tik pilnos eilutės
- **Vienas dydis:** žaidimo laiko, pasiekimų ir nemokamų paketų sąrašai dabar yra lygiai vienodo aukščio, todėl perjungiant niekas nešokinėja. Jei norite, tai galioja visiems puslapiams su dideliu sąrašu.
- **Užsifiksuojantis mastelis:** kiekvienas žingsnis rodo lygiai viena eilute daugiau arba mažiau, o eilutės užpildo sąrašą. Apačioje nė viena eilutė nebeperkertama pusiau, kad ir koks lango dydis.
- **Eilutė po eilutės:** slenkant visada sustojama ties pilna eilute, dabar ir patraukus slinkties juostą. Sąrašo pabaiga taip pat yra pilna eilutė.
- **Nustatoma vienoje vietoje:** *Nustatymai → Išvaizda → Sąrašų dydis ir pilnos eilutės*. Ten pasirenkate ir pastovų eilučių skaičių visiems režimams, eilutes vienam mastelio žingsniui bei eilutes vienam ratuko žingsniui.
- **Testai:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Pakeista – Reitingo medžiotojas: vietos ir valandos viename sąraše, o skaičių kortelės viršuje
- **Vienas sąrašas vietoj dviejų:** kitos vietos ir tikslai valandomis yra viename sąraše, surikiuotame pagal valandas. Kiekviena eilutė vietą ir valandas rodo greta. Prie tokio tikslo kaip 20 000 val. matote ir tai, į kurią vietą jis veda (≈ = apytikriai).
- **Lengviau skaityti skersai:** kas antra eilutė tonuota, o po pele esanti išsiskiria. *Nustatymai → Reitingo medžiotojas → Tonuoti vietų ir tikslų sąrašą* siūlo eilutes, stulpelius, abu arba nieko.
- **Pirma apžvalga:** kortelės su pavadinimais, visu žaidimo laiku, paskyros verte ir pasiekimais dabar yra virš reitingo medžiotojo. Tai galima išjungti (*Rodyti skaičių korteles virš reitingo medžiotojo*).
- **Geresnis įvertis:** greitas ar lėtas kilimas nebeiškraipo vietų netoli pirmojo šimtuko, o kiekviena eilutė naudoja virš sąrašo rodomą tempą.
- **Testai:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Pridėta – Sąrankos asistentas: žingsnis po žingsnio per svarbiausius nustatymus
- **Paleidus pirmą kartą** jis užduoda po vieną klausimą, devyniais trumpais žingsniais: kalba, Steam paskyra, žaidimo laikas, išvaizda, telefonas, DI, paveikslėliai ir ką daro lango uždarymas. Geri pasiūlymai jau parinkti arba pažymėti „rekomenduojama“.
- **Nieko neprivaloma:** „Praleisti“ jį uždaro bet kada, o viską vėliau galima pakeisti nustatymuose. Kas programą jau naudoja, tas netrukdomas. Jį bet kada vėl rasite nustatymuose, skiltyje „Bendra“.
- **Arabų kalba:** pasirinkimų apskritimai dabar yra dešinėje, o jų tekstas nebenukerpamas.
- **Testai:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Pakeista – Valdymas telefonu: viskas viename aiškiame puslapyje, su vienu QR kodu
- **Trys žingsniai iš viršaus į apačią:** įjunkite, pasirinkite, kur norite naudoti telefoną, susiekite. Jūsų susieti telefonai yra iškart žemiau. Visa, kas retai reikalinga, sudėta į „Išplėstiniai“.
- **„Tik namuose“ arba „Namuose ir kitur“:** Cloudflare nebėra antras pasaulis šalia jūsų Wi-Fi, jis prisideda prie jo. Namuose viskas ir toliau eina per Wi-Fi.
- **Vienas QR kodas vietoj dviejų:** puslapis visada rodo tą, kuris tinka jūsų pasirinkimui. Pasirinkę „Namuose ir kitur“, nuskaitote jį vieną kartą, o paskui telefonas tarp Wi-Fi ir pašto dėžutės persijungia pats.

## [2.8.8] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Pakeista – Reitingo medžiotojas: paprasti atgaliniai skaičiavimai, antras tikslas ir suma dienomis
- **Atgalinis skaičiavimas be plytelių:** laikas iki kito tikslo dabar rašomas kaip visas žaidimo laikas, viena paprasta eilute: 3 dienos · 21 val. · 47 min. · 49 s. Visa sritis kompaktiškesnė.
- **Du tikslai vienu metu:** šalia kito tikslo bėga antras atgalinis skaičiavimas iki tolimo – 100 000 valandų, jei nepakeisite (*Nustatymai → Reitingo medžiotojas → Antras tikslas šalia, valandomis*, 0 = išjungta). Siaurame lange abu stovi vienas po kitu.
- **Suma dienomis:** po visu žaidimo laiku matote „= iš viso 730,4 dienos“. Tai tas pats laikas, tik perskaičiuotas, nieko pridėti nereikia. Jei norite, jis išskaidomas į dienas, valandas, minutes ir sekundes arba išjungiamas (*Po visu žaidimo laiku jį perskaičiuoti dienomis*).
- **Testai:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Pridėta – Naršyklės plėtinys, Steam puslapiuose rodantis, kiek žaidimas čia pažengęs
- **Langelis žaidimo puslapyje:** parduotuvėje, bendruomenėje ir prie kolekcinių kortelių matote valandas, tikslą, pasiekimus ir ar žaidimas veikia. Vienas spustelėjimas jį paleidžia arba sustabdo. Jei jis yra jūsų nemokamų sąraše, langelis tai pasako.
- **Maži ženklai ant paveikslėlių:** paieškoje, sąrašuose ir pradžios puslapyje kiekvienas jūsų bibliotekos žaidimas rodo savo valandas. ▶ = veikia, ✓ = tikslas pasiektas.
- **Piktograma naršyklėje:** ji rodo, kiek žaidimų veikia. Spustelėkite ją, kad juos pamatytumėte, sustabdytumėte po vieną ir paleistumėte ar sustabdytumėte žaidimo laiką.
- **Kaip jį gauti:** Nustatymai → Naršyklės plėtinys → „Nustatyti plėtinį“ rodo tris žingsnius. Jis veikia naršyklėse Chrome, Edge, Brave, Opera, Vivaldi ir Firefox. Naršyklių parduotuvėse plėtinio dar nėra, todėl jį įkeliate iš aplanko; po programos naujinimo jis atsinaujina pats. Firefox uždaroma jį pamiršta.
- **Privatu:** jis kalbasi tik su to paties kompiuterio programa, savo raktu. Jis nemato nei slaptažodžių, nei jūsų Steam prisijungimo ir negali atrakinti pasiekimų. Jei norite, jis gali tik žiūrėti.
- **Testai:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Pataisyta – Setup nebepasiduoda dėl jau pasibaigusios programos
- **Likučiai Setup nesustabdo:** kartais Windows pasibaigusią programą laiko savo sąraše iki kito paleidimo iš naujo. Setup bandydavo ją uždaryti, negalėdavo ir sustodavo nieko nepakeitęs. Dabar jis pastebi, kad programa pasibaigė, ir tęsia.
- **Nesėkmė atrodo kaip nesėkmė:** paskutinis puslapis dabar rodo kryžiuką, sako „Nepavyko“, o ne „Atlikta“, nurodo priežastį ir ką daryti.
- **Trumpesni failų pavadinimai:** atsisiuntimų pavadinimuose nebėra „Python-Tkinter“. Jį išlaiko tik du naujinimo failai, nes jo ieško senesnės versijos. Leidimo puslapis juos rodo be jo.
- **Nauji diegimai** keliauja į aplanką „Steam Idle Automation“. Esami lieka ten, kur yra.
- **Testai:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Pataisyta – Vienas įrašas Windows užduočių juostoje ir meniu „Pradėti“
- **Nebėra likučių užduočių juostos nustatymuose:** tokie įrašai kaip „SteamIdleAutomation.exe.sia-old7“ pašalinami. Jie liko nuo senojo lango naujinimų. Kitų programų įrašai neliečiami.
- **Piktograma lieka įjungta:** jei ją įjungėte užduočių juostos nustatymuose ir Windows tai pamiršta, programa ją vėl įjungia. Jei ją išjungiate, ji lieka išjungta. Naujas nustatymas: „Palikti piktogramą įjungtą užduočių juostos nustatymuose“.
- **Viena nuoroda, pavadinta „Steam Idle Automation“:** nebėra „Python/Tkinter“ meniu „Pradėti“, darbalaukyje ir tarp „Įdiegtos programos“. Įdiegtos kopijos persivadina pačios. Pašalinate per „Įdiegtos programos“.
- **Testai:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Pataisyta – Susinaikinimo režimas kompiuteryje Mac
- **Mac atmintis grįžo:** raudonas įspėjimas ir žurnalas dabar ir sistemoje Mac rodo laisvą bei visą atmintį ir procesoriaus apkrovą. Anksčiau ten buvo tik brūkšnys, o riba „Avarinis stabdys“ niekada nesuveikdavo.
- **Po strigties:** programa dabar ir sistemoje Mac pastebi, ar iš naujo paleistas visas kompiuteris, ar nulūžo tik ji pati.
- **Testai:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Pridėta – Steam Replay metų apžvalgoje
- **Šeštas puslapis „Steam Replay“:** metų apžvalga dabar rodo ir tai, ką suskaičiavo pati Steam: valandas, žaidimus, pasiekimus, dienas iš eilės, valandas per mėnesį ir daugiausia žaistus žaidimus – greta to, ką užrašė programa.
- **Nieko apytikrio:** Steam skaičiuoja nuo sausio 1 d. iki gruodžio 14 d. visuose jūsų įrenginiuose, programa – tik tai, ką paleido šiame kompiuteryje. Puslapis tai pasako. Jei Steam skaičių neduoda, paaiškinama kodėl, o mygtukas atidaro Replay pačios Steam puslapyje.
- **Sąžininga pastaba:** skaitymas išbandytas su tikrais viešais Replay. Privačiam Replay reikia jūsų Steam prisijungimo arba Web API rakto; tai kol kas išbandyta tik su imituota Steam.
- **Testai:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Pataisyta – Neteisingos antraštės nustatymuose
- **Teisingi pavadinimai grįžo:** „Susieti telefonai“ vadinosi „Kainų istorija“, o „Steam prisijungimas telefonu“ – „Grojaraščiai“, kiekvienas su netinkamu paaiškinimu. Dvi programos dalys tą patį vidinį pavadinimą naudojo skirtingiems tekstams.
- **Nebegali pasikartoti:** naujas testas randa dukart naudojamus vidinius pavadinimus.
- **Susinaikinimo režimas:** uždarius raudoną įspėjimą, jo paleidimo raktas išmetamas iškart. Iki šiol jis galiojo, kol langas išblukdavo.
- **Testai:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Pridėta – Mainykitės atliekamomis kolekcinėmis kortelėmis su draugais
- **„Kortelių mainai“ inventoriuje:** programa palygina jūsų atliekamas korteles su viešais draugų inventoriais ir išvardija mainus vienas į vieną, visada to paties žaidimo ir tos pačios rūšies. Kitus žmones galite pridėti jų mainų nuoroda.
- **Ji tik žiūri:** programa niekada nesiunčia, nepriima ir nepatvirtina pasiūlymo. Ji parodo tikslų sąrašą ir jūsų naršyklėje atidaro Steam mainų puslapį; pasiūlymą sudarote, išsiunčiate ir patvirtinate jūs patys. Žinutė pokalbiui paruošta nukopijuoti.
- **„Mainytis kortelėmis“ nustatymuose:** ką gali gauti kiekvienas iš jūsų, kiek kopijų lieka, blizgančios kortelės, užbaigti ženkliukai, kainos riba, praleidžiami žaidimai ir pauzė tarp dviejų inventorių. Siaurame lange inventorius dabar rodo sąrašą, o ne nukirptas korteles.
- **Testai:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Pataisyta – Reta strigtis atidarant ar uždarant langą
- **Atmintis visada tvarkoma tinkamoje vietoje:** nuo 2.2.8 atmintį, kol langas atidarytas, tvarko tik tas procesas, kuris piešia langą. Paleidžiant ir uždarant tai dar galėjo daryti kitas ir išardyti ne savo langą. Dabar taisyklė galioja nuo pirmojo lango iki pačios pabaigos.
- **Kodėl tai svarbu naujinimams:** užsidarydama senoji versija viską perduoda naujajai. Strigtis tą akimirką galėjo perdavimą sustabdyti.
- **Testai:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Pridėta – Stebimų sąrašas su kainų įspėjimu Steam turgui
- **„Stebimų sąrašas“ inventoriuje:** daiktus į jį dedate dešiniuoju mygtuku iš savo inventoriaus ar viso turgaus arba turgaus puslapio nuoroda. Kiekvienam pasirenkate mažiausią ir didžiausią pageidaujamą kainą, kilimą ar kritimą procentais, laikotarpį ir savo intervalą.
- **Jis tik praneša:** įspėjimas niekada nieko neperka ir neparduoda, o Steam klausia be jūsų prisijungimo. Jis suskamba vieną kartą, vėl pasiruošia kainai sugrįžus ir ateina į kompiuterį bei telefoną. Tylos valandomis jis palaukia, kol jos baigsis.
- **„Kainų įspėjimas“ nustatymuose:** kaip dažnai tikrinama, kuri kaina skaičiuojama, kelių patikrų iš eilės reikia, priminimai, tylos valandos ir pauzė tarp dviejų klausimų. Esant didelei apkrovai jis sulėtėja pats.
- **Testai:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Pasiekimų rinkiniai su tikslais
- **Kortelė „Rinkiniai“:** dešiniuoju mygtuku spustelėkite žaidimą → pasiekimai → „Rinkiniai“. Kiekvienas naujinimas, DLC ar klasė, kurią Steam išvardija kaip rinkinį, gauna savo eilutę su juosta, kas dar liko ir kas nepasiekiama.
- **Tikslas kiekvienam rinkiniui:** 50 %, paprastas skaičius arba 0, kad rinkinys liktų ramybėje. „Atrakinti iki tikslo“ atrakina lygiai tiek, iš pradžių pirma dažniausius.
- **Eiga jo laikosi:** kai kiekvienas rinkinys pasiekia savo tikslą, žaidimas pažymimas baigtu, o jo vieta atitenka kitam. Naujas tikslas jį vėl atveria.
- **Ir ranka:** trūkstamo DLC ir archyvuoti pasiekimai pažymėti 🧩 ir praleidžiami, kai atrakinate patys, kaip jau darė eiga.
- **Sąžiningas rezultatas:** išsaugojusi programa pasižiūri dar kartą ir pasako, kiek Steam praleido, atmetė ar atėmė.
- **Testai:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Pridėta – Ne Steam žaidimų išsaugojimai, saugesni registro išsaugojimai
- **Ne Steam žaidimai:** kortelė *Išsaugojimai* dabar randa ir žaidimų, kuriuos patys pridėjote prie Steam, bei jūsų nurodytuose aplankuose esančių žaidimų išsaugojimus. Ji ieško jų Ludusavi duomenų bazėje (apie 2 700 žaidimų, kurių Steam nėra, ir tie, kurie yra dar ir kitur).
- **Savi žaidimai:** viskam, ko nežino joks sąrašas, įrašykite pavadinimą ir pasirinkite aplankus ar failus. Kopijavimas ir grąžinimas veikia kaip su kiekvienu kitu žaidimu. Ištisi diskai ir tokie aplankai kaip „Dokumentai“ nepriimami.
- **Registro išsaugojimai grąžinami saugiai:** prieš grąžinant dabar nukopijuojami ir esami registro raktai, o klausimas raktus išvardija. Rašomi tik tie raktai, kuriuos duomenų bazė priskiria šiam žaidimui; visa kita, kas yra kopijoje, lieka nuošaly. Jei kuri nors kopijos dalis sugadinta, nekeičiama visiškai nieko.
- **Nebėra pusinių verčių:** Unity žaidimai kai kuriuos skaičius saugo neįprasta forma, kurią kopijos perkirsdavo pusiau. Dabar jie išlaikomi baitas į baitą. Naujos parinktys: ir visų naudotojų raktai, palikti naujesnes vertes arba grąžinti tiksliai, dydžio riba. Sistemoje Linux per Proton veikiančių žaidimų registro išsaugojimai kol kas neapimami.
- **Testai:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Pataisyta – Langas stovėjo, nors užimtas buvo tik fonas
- **Nemokami paketai:** puslapis ilgą Steam paketų sąrašą vis iš naujo skaitydavo pačiame lange. Dabar tai vyksta fone ir tik tada, kai Steam sąrašą pakeitė.
- **Inventorius ir statistika:** kainos atskaičius mokesčius skaičiuojamos po vieną kartą kiekvienai kainai, o ne kiekvienai eilutei. Statistika skaičiuojama šalia lango.
- **Per naujinimą nedingsta nė vienas žaidimas:** jei Windows ar valymo įrankis ištuštindavo laikinąjį aplanką, pavienių žaidimų nebuvo galima perduoti naujai versijai. Dabar aplankas tiesiog sukuriamas iš naujo.
- **Žurnalas įvardija kaltininką:** jei langas neatsako ilgiau nei 1,5 sekundės, žurnalas pasižymi ir tai, kuri kita programos dalis buvo užimta.
- **Testai:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Pataisyta – „19 dar neįkelta“, nors viskas buvo vietoje
- **Suskaičiuota teisingai:** tiesioginio srauto paketai ir nemokami DLC buvo sąraše, bet ne skaičiuje *įkelta*. Todėl puslapis prašydavo paketų, kurių joks spustelėjimas įkelti negalėjo. Dabar skaičiuojama viskas, kas yra sąraše, ir ko nors trūksta tik tada, kai paieška tikrai nebaigta.
- ***Įkelti VISUS* atsako:** kol būdavo pridedami paketai arba programa laukdavo Steam, spustelėjus nieko nepasirodydavo. Dabar rezultatą pasako trumpas pranešimas.
- **Testai:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nauja – Kiekvienas žaidimas atsiveda savo nemokamus DLC
- **Pirma žaidimas, iškart po jo – DLC:** kaskart pridėjus žaidimą, programa paklausia Steam, kurie jo DLC nemokami, ir pastato juos kitus eilėje. Taigi pagrindinis žaidimas jau yra, ir „reikia pagrindinio žaidimo“ jiems nebenutinka.
- **Žaidimai, kuriuos jau turite:** jie pereinami fone ir vėl po 14 dienų. Kas randama, atsiranda sąraše su pasiekimų skaičiumi. Kas kainuoja, tas išmetama.
- **Nemokama, bet tik per Steam:** kai kurie nemokami DLC žiniatinklyje paketo neturi, todėl juos pridėti gali tik pati Steam. Sąrašas juos laiko skiltyje *praleista*, dešinysis mygtukas atidaro juos Steam, o jei prašote, programa tai daro pati.
- **Jūsų pasirinkimas:** devynios parinktys naujame langelyje *Nemokami jūsų žaidimų DLC*: kurie žaidimai, kas eina į priekį, kas pridedama be *Paleisti*, pranešimai ir kaip dažnai žiūrima iš naujo.
- **Testai:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Pataisyta – Užstrigo ties 244 iš 1001: likę priklauso DLC
- **Eiga juda toliau:** Steam neatrakina pasiekimų DLC, kurio jūsų paskyroje nėra, o programa vis tiek beldė į kiekvieną. Dabar ji pirma paklausia Steam, juos praleidžia, pažymi žaidimą baigtu, kai atlikta visa kita, ir jo vietą atiduoda kitam. Kūrėjo archyvuoti pasiekimai taip pat praleidžiami.
- **„Trūkstami DLC“:** mygtukas virš pasiekimų sąrašo rodo kiekvieną tokį DLC su žaidimu, pasiekimų skaičiumi ir kaina. Nemokamas vienu spustelėjimu atsidaro Steam; pati programa niekada nieko neperka ir neprideda.
- **Grįžta pats:** kai DLC yra paskyroje, praėjus 10 minučių po to, kai jį atidarėte Steam, arba po 7 dienų žaidimas vėl atviras. Visa tai galima reguliuoti arba išjungti.
- **Po atsisakymo – jokios pauzės:** jei Steam pasiekimą atmeta, programa prieš kitą nebelaukia.
- **Testai:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Pridėta – Viso turgaus kainų istorija
- **„Viso turgaus kainų istorija“ (iš pradžių išjungta):** įkelia, kiek kiekvienas iš maždaug 460 000 daiktų kainavo nuo pat savo atsiradimo: pirma jūsų daiktus, lėtai ir be jūsų prisijungimo. Tai trunka maždaug nuo šešių iki septynių savaičių veikimo laiko ir užima apie pusę gigabaito; abu skaičius programa apskaičiuoja prieš pradėdama. Ji tęsia po kiekvieno paleidimo iš naujo, ją galima pristabdyti, ir ji palaukia, kol įkeliamas jūsų inventorius ar turgaus sąrašas. Apimtis, tvarka, laikotarpis, tempas ir dydis yra parinktys.
- **„Kaip dažnai atnaujinti“:** jūsų daiktai (kasdien) ir visas turgus (kas 7 dienas, anksčiau 30) dabar turi po savo intervalą – nuo kasdien iki kartą per metus arba tik ranka. Prieš visą turgų įkeliant kasdien, programa įspėja skaičiais: apie 14 GB siuntimo per mėnesį.
- **Įkelta vieną kartą, tęsiama nemokamai:** po to kiekvienas turgaus sąrašo atnaujinimas prideda naują kainą. Turgaus rodinys turi 30 dienų stulpelį, o diagrama atsidaro daugiau neklausiant Steam.
- **Testai:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Pakeista – Visi podėlio nustatymai vienoje vietoje
- **Viskas skiltyje Nustatymai → „Podėlis ir Steam katalogas“:** inventoriaus, istorijos, turgaus kainų, žaidimų rinkinių, ProtonDB, perėjimo laiko, atrakinimo dažnio, šeimos, lyderių lentelių, ryšio patikrų ir paveikslėlių parinktys buvo išbarstytos po kitus puslapius ir langus. Jos persikėlė čia, surikiuotos pagal temas; visos jūsų vertės liko tokios, kokios buvo.
- **Greitai randama:** mygtukai viršuje šoka prie kiekvienos temos. Nustatymų paieška randa ir jūsų daiktų istoriją, o rezultatas veda tiesiai į jos vietą.
- **Istoriją lengviau įkelti:** šalia jos parinkčių yra mygtukai jai atidaryti, inventoriui perskaityti dabar ir kainų istorijoms įkelti. Senosiose vietose lieka mygtukas, vedantis į podėlio nustatymus.
- **Testai:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Pataisyta – Strigimai, kol įkeliamas inventorius
- **Nebestovi vietoje:** turint didelį inventorių langas galėjo vis sustoti kelioms sekundėms, kol buvo įkeliamos kainos ar kainų istorijos. Mūsų matavime su 1 137 eilutėmis sąrašas dabar užpildomas maždaug 14 kartų greičiau, o kol atidarytas kitas puslapis, neskaičiuojama nieko.
- **Steam turgus pasako, kodėl laukia:** jis stoja, kol jūsų inventorius klausia Steam, bet rodydavo tik „Steam klausiama, kurie žaidimai turi turgų“. Dabar jis pasako, kad laukia ir kad niekas neprarandama.
- **Po paleidimo iš naujo – iškart toliau:** jis tuoj pat tęsia nuo išsaugotos vietos ir nebeklausia žaidimų sąrašo iš naujo.
- **Testai:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Aiškesni nustatymai:** tai, kas vadinosi „Viską savaime įkelti iš naujo“, dabar vadinasi „Atnaujinti savaime“ – ir Steam turgui, ir rinkiniams. Atnaujinant ten niekas neištrinama. Žinutės „1 žaidimų daiktai“ taip pat nebėra. Turgaus kortelė pasako ir tai, kurį žaidimą skaito: ji pradeda nuo pačios Steam.
- **Testai:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Pridėta – Inventoriaus dienynas
- **Kiekvienas daiktas turi istoriją (iš pradžių išjungta):** įjungus, kaskart skaitant inventorių su data ir laiku užrašoma, kas nauja, ko nebėra, ko daugiau, ko mažiau, kas brangiau ar pigiau. Žaidimas, kurio inventoriaus Steam neatiduoda, nelaikomas dingusiu. Laiko iki įjungimo atkurti neįmanoma.
- **„Istorija“:** naujas rodinys išvardija visus pakeitimus; „Kas buvo tam tikrą dieną“ rodo, ką bet kurią dieną turėjote ir kiek tai tada buvo verta. Dešiniuoju mygtuku spustelėkite daiktą ir pasirinkite „Skaičius ir kaina laikui bėgant“ – pamatysite jo diagramą, sąrašą ir CSV eksportą.
- **Kiek laiko, pasirenkate jūs:** 3, 7, 14 ar 30 dienų, 3 ar 6 mėnesiai, 1 metai, viskas arba savas dienų skaičius; visiems daiktams arba vienam. Trumpinant laiką, prieš ištrinant senesnius įrašus paklausiama. Inventorius gali būti skaitomas savaime kas 24 valandas, todėl nepraleidžiama nė viena diena.
- **Diagramos** – kainų ir vertės – dabar siūlo ir 3, 7 bei 14 dienų ir 6 mėnesius.

### Pataisyta – Reta strigtis
- **Ieškant strigimo galėjo įvykti strigtis:** nuo v2.3.9 žurnalas užrašo, kur langas užstrigo. Ten žiūrint pusiau nupiešta lango dalis galėjo likti gyva per ilgai, ir programa galėjo nulūžti. Dabar ji tik skaito kartu.
- **Testai:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Pataisyta – Langas laukdavo podėlio
- **Pakeitimų sąrašas be pauzės:** jis visą laiką buvo podėlyje, bet atidarant reikėdavo laukti, kol kita programos dalis baigs išsaugoti didelį sąrašą, o netrukus po paleidimo tai galėjo trukti kelias sekundes. Dabar jis skaitomas šalia lango.
- **Skaitymas nebestovi eilėje po išsaugojimo:** tai galioja kiekvienam podėlio sąrašui, pavyzdžiui, kainoms, paketams ir bibliotekai.
- **Žurnalas pasako, kur užstrigo:** jei langas neatsako ilgiau nei 1,5 sekundės, žurnalas užrašo, ką jis darė.
- **Testai:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Pridėta – Inventorius atsimena viską
- **Turinys ir kainos lieka:** puslapis „Inventorius“ iškart atsidaro su tuo, ką žinojo paskutinį kartą, net be interneto ar neprisijungus. Senos kainos papilkėja, o ne dingsta. Pagal seną kainą niekada niekas neparduodama; pirma vėl paklausiama Steam.
- **„Kainų istorija“:** dešiniuoju mygtuku spustelėkite daiktą – pamatysite jo diagramą su parduotais vienetais, 30 dienų krypties stulpelį ir CSV eksportą. „Vertės kaita“ rodo, kiek jūsų inventorius buvo vertas diena po dienos.
- **„Visas turgus“ (iš pradžių išjungta):** įdeda į podėlį apie 460 000 daiktų su kaina bei pasiūlymais ir leidžia juose ieškoti. Klausia lėtai ir be jūsų prisijungimo, įsimena vietą, ir jį galima pristabdyti. Visos ribos yra parinktys.
- **Testai:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Pataisyta – Rasta kasdienio naudojimo žurnale
- **Naudojamas failas nebelaikomas sugadintu:** kai antivirusinė ar sinchronizavimo programa akimirką laikydavo nustatymų failą, programa grįždavo prie senesnės kopijos. Dabar ji trumpai palaukia ir perskaito failą dar kartą.
- **Žaidimai, kuriuos Steam atmeta:** be licencijos jūsų paskyroje jie kiekvienoje eigoje baigdavosi klaida. Jei Steam tokį žaidimą atmeta du kartus, nors yra prisijungusi, dabar jis kuriam laikui praleidžiamas ir vėliau vėl paklausiamas.
- **Inventorius ir turgus:** jei Steam bendruomenė nepažįsta jūsų prisijungimo, inventoriaus puslapis dabar rodo mygtuką, kuris jus ten nuveda. Be to, programa nebelaukia vis iš naujo iki 20 sekundžių.
- **Renginių pagalbininkas:** po paskutinio eilės žaidimo jis, prieš baigdamas dieną, palieka Steam akimirką išpardavimo daiktui pridėti.
- **Testai:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Pakeista – Tik vienas langas
- **Klasikinio lango nebėra:** jis buvo piešiamas su Tkinter, o šis strigčiojo. Kas jį naudojo, po naujinimo nieko nedarydamas gauna naują langą (Qt); nustatymai ir veikiantys žaidimai lieka. Atgal galite grįžti su senesnėmis versijomis naujinimo lange arba su atsisveikinimo leidimu.
- **Dabar ir naujame lange:** mygtukas nemokamam IsThereAnyDeal raktui, „32/32 pilna“ viršuje, užuomina, kai API rakto ilgis netinkamas, pranešimas, kai išsaugoti nepavyksta, ir daugiau žurnalo eilučių.
- **Reta strigtis iškart po paleidimo:** atmintis dabar tvarkoma tik tame procese, kuris piešia langą, ir niekada piešimo viduryje. Tai buvo labiausiai tikėtina priežastis.
- **Testai:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Pataisyta – Paketų paieška
- **Seni paketai dingsta:** kai paketų katalogas pirmą kartą tapdavo pilnas, paketų paieška galėjo toliau rodyti pasenusius paketus. Dabar jie dingsta iškart.
- **Testai:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Pataisyta
- **Nustatymai naujame lange:** po suskleistu bloku *Išplėstiniai* esančios parinktys dingdavo kartu su juo, pavyzdžiui, podėlių lentelė. Jos vėl matomos.

- **Testai:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Pridėta – Filtruokite žaidimo laiko sąrašą
- **Kortelės virš žaidimo laiko sąrašo:** *Visi*, *Atviri*, *Baigti* ir *Praleisti*, kiekviena su savo žaidimų skaičiumi, kaip jau yra prie pasiekimų ir nemokamų paketų. Ir klasikiniame, ir naujame lange.
- **Visada gyvai:** tikslą pasiekęs žaidimas pats pereina iš *Atviri* į *Baigti*. Pasirinkta tvarka lieka, o žaidimo laikas ir pasiekimai prisimena kiekvienas savo kortelę.
- **Testai:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Pridėta – Kompiuterio apšvietimas lango spalvomis
- **Prisijungia klaviatūra, pelė, ventiliatoriai ir atmintis:** jie rodo tas pačias judančias spalvas kaip lango bėganti šviesa, vienu ritmu. Lėta kometa slysta nuo lemputės prie lemputės, o ne šokinėja.
- **Du keliai, nieko diegti nereikia:** per OpenRGB, jei jį jau naudojate (įjunkite ten „SDK Server“), kitaip per Windows Dynamic Lighting, kuris veikia tik tada, kai langas yra priekyje.
- **Senasis apšvietimas grįžta:** kai jį išjungiate, kai programa užsidaro ir, po strigties, per kitą paleidimą. Spalvos niekada neįrašomos į įrenginių atmintį.
- **Iš pradžių išjungta, su daug parinkčių:** efektas, spalvos, kryptis, greitis, ryškumas, viena šviesa per visus įrenginius arba visas ratas kiekviename, tik kol veikia žaidimai, ir varnelė kiekvienam įrenginiui. Abiejuose languose.
- Bandomoji funkcija: su tikrais RGB įrenginiais dar neišbandyta. Ar jums veikia, ar ne, parašykite mums GitHub įraše.
- **Testai:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Patobulinta – Naujasis langas veikia sklandžiai
- **Dizainai ir puslapiai:** naujas dizainas nebesustabdo lango. Ką matote, pasikeičia iškart, visa kita – paskui. Puslapiai ir meniu atsidaro be lėtos animacijos, o didelės nustatymų grupės susidėlioja po truputį.
- **Bėganti šviesa:** lėta kometa dabar slysta tolygiai, o ne juda trūkčiodama.
- **Sąrašai:** visi veikiantys žaidimai žali. Spustelėjus tuščią vietą, žymėjimas panaikinamas, o sąrašui trumpėjant ar ilgėjant jis lieka prie savo žaidimo. Enter atidaro pažymėtą žaidimą, žaidimo meniu pasako, kai trūksta licencijos, o AppID kopijavimas patvirtinamas.
- **Testai:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Patobulinta – Pirma langas, visa kita paskui
- **Langas po paleidimo nebestringa:** paslėptas nustatymų puslapis būdavo išdėstomas kaskart paleidus ir blokavo langą tol, kol skaitoma biblioteka. Dabar tai vyksta atidarius puslapį. Bandyme su 8 sekundžių biblioteka ilgiausias strigimas sumažėjo nuo 8 sekundžių iki pusės sekundės (Linux).
- **Vienas po kito:** pirma eina veikiantys žaidimai ir apžvalga. Steam prisijungimas, Steam katalogas ir profilio patikra seka po vieną. Be to, biblioteka nebelaukia iki 20 sekundžių nematomos naršyklės, atnaujinančios prisijungimą. Galite pasirinkti *Viskas iškart* ir nustatyti pauzes skiltyje „Bendra“ (naujas langas) arba „Priedai“ (klasikinis langas).
- **Pataisyta – paleidimas prieš pat naujinimą prapuldavo:** jei paspausdavote „Paleisti“, o programa dėl naujinimo pasileisdavo iš naujo, kol biblioteka dar buvo skaitoma, nauja versija apie tai nežinojo. Dabar ji eigą paleidžia. Po naujinimo biblioteka perskaitoma vieną kartą, o ne du.
- **Pataisyta – uždarytas langas dabar tikrai baigiasi:** viename kompiuteryje uždarius klasikinį langą jo programa nematomai likdavo ir valandų valandas laikydavo 2 GB. Dabar ji baigiasi iškart po išsaugojimo, kaip ir naujas langas.
- **Testai:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Patobulinta – Ketvirtadalis atminties
- **Daug mažiau RAM:** su visu Steam katalogu (317 000 programų) langui reikėjo 1 393 MB, dabar – 331 MB (matuota sistemoje Linux).
- **Renkatės jūs:** skiltyje „Podėlis ir Steam katalogas“ yra *Automatiškai*, *Viskas atmintyje* ir *Tik aktyvioji dalis* (210 MB tame pačiame bandyme). *Automatiškai* viską laiko, kai įdiegta bent 24 GB RAM; ribą ir liekančių programų skaičių galima nustatyti. Pasirinkus *Tik aktyvioji dalis*, parduotuvės paieška su filtrais trunka kelias sekundes.
- **Lengvesni žaidimų procesai:** mažas kiekvieno žaidimo procesas nebeįkelia nustatymų. Kai vienu metu veikia 32 žaidimai, tai susideda.
- **Testai:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Pataisyta
- **Naujas langas ir serverio režimas:** atsakius „Taip“ į klausimą, ar baigti veikiantį serverio režimą, tik būdavo teigiama, kad jis baigtas. Dabar jis tikrai baigiasi.

## [2.0.1] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Pataisyta – Qt
- **Naujas langas (Qt) stringa daug rečiau:** foninis darbas dabar pasitraukia, kol langas piešia.
- **Testai:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Pridėta – Metų apžvalga
- **Jūsų kompiuterio asmens byla:** mygtukas *Metų apžvalga* statistikos puslapyje atidaro bylą su penkiais puslapiais: darbo laiko kortelė, pamainos, budėjimai, apdovanojimai, rekomendacija. Kiekvieną puslapį galima išsaugoti kaip paveikslėlį.
- **Tik tai, kas įrodyta:** ji skaičiuoja užrašytas eigas ir atrakinimo laikus iš Steam, nieko nespėlioja ir pasako, nuo kurios dienos yra duomenų. Paleista pirmą kartą ji perskaito senesnes eigas iš pačios programos žurnalo. Kai yra kelios Steam paskyros, tai praleidžiama, nes žurnalas nesako, kieno eiga tai buvo.
- **Šešios parinktys:** pavyzdžiui, žaidimų skaičius sąraše, žaidimų pavadinimų slėpimas arba paprasti sakiniai vietoj pamerkimo akimi.
- **Testai:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Pataisyta – Podėlių sąrašas
- Podėlių sąraše spustelėjus *Žymų pavadinimai* arba *Workshop pavadinimai ir versijos*, vėl rodoma, kam tas podėlis skirtas, o ne nieko.
- **Testai:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Pataisyta – Langas lieka savo monitoriuje
- **Po naujinimo, kol langas sumažintas:** paskui pagrindiniame monitoriuje galėdavo atsidaryti mažas langas. Dabar jis pirma pastatomas į savo vietą, o tik tada sumažinamas.
- **Perkeltas ar paslėptas:** išdidintas langas, perkeltas į kitą monitorių su Win + Shift + rodyklės klavišu, kitą kartą atsidaro ten, o prie laikrodžio paslėptas langas išlaiko paskutinę vietą.
- **Testai:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Pataisyta – Žaidimo laikas skaičiuojamas kartą
- **Po sustabdymo ar pauzės:** eiga nebepridedama prie valandų, kurias Steam jau atnaujino. Anksčiau tokie žaidimai būdavo palaikomi baigtais ir per kitą paleidimą praleidžiami, kol programa nepaleidžiama iš naujo.
- **Testai:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Pakeista – Tvarkingas naujas langas su masteliu
- **Kiekvienas darbas turi savo meniu įrašą:** *Žaidimo laikas*, *Pasiekimai* ir *Nemokami paketai* dabar yra greta, sugrupuoti į *Idlinimas*, *Žaidimai* ir *Rezultatai*. Meniu rodo jų pavadinimus ir kiek žaidimų veikia.
- **Perjungta reiškia perjungta:** spustelėjus *Pasiekimai*, senas žaidimo laiko sąrašas nebelieka stovėti, kol programa užimta. Paieškos laukeliai vėl yra virš savo stulpelių.
- **Mastelis:** sąrašus didinkite ar mažinkite mygtukais šalia paieškos, Ctrl + pelės ratuku arba Ctrl + ir Ctrl − (70–250 %). Padidinti galima ir visą langą (80–200 %, paleidus iš naujo).
- **Nustatymai kaip sistemoje Windows:** kompaktiški, viduryje ir suskirstyti į penkias sritis, o ne ištempti per visą ekraną. Naujinimai turi savo puslapį.
- **Testai:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nauja – Eilučių numeriai kiekviename žaidimų sąraše
- **Numeriai kairiajame krašte:** sąrašai *Žaidimo laikas* ir *Pasiekimai* dabar numeruoja eilutes, kaip jau darė nemokami paketai: paprasti skaičiai, slenkant rodantys, kurią sąrašo vietą matote. Po kiekvienos naujos tvarkos, kortelės ar paieškos jie vėl prasideda nuo 1.
- **Tik orientyras:** numeriai nieko nerikiuoja; tvarka ir toliau ateina iš meniu. Spustelėjus „#“ niekas nesikeičia, o virš jo nemokamuose paketuose buvusio nenaudingo paieškos laukelio nebėra.
- **Galima išjungti:** nauja abiejų langų nustatymų parinktis, saugoma kaip `row_numbers` faile `config.json`.
- **Testai:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

- **Testai:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Pataisyta – Naujas langas veikia sklandžiai ir rodo savo sąrašus
- **Filtrai vėl rodo savo žaidimus:** spustelėjus pasiekimų filtrus *Atviri*, *Baigti* ir kitus, sąrašas likdavo tuščias. Tą pačią klaidą turėjo *Nemokami paketai*, vietos tvarkyklė ir turgus. Dabar keitimas trunka kelias šimtąsias sekundės dalis.
- **Slinkimas perdarytas:** vienas slydimas, iškart sekantis ratuką ir niekada neužtrunkantis ilgiau, kai programa užimta. Jutikliniai kilimėliai ir laisvai besisukantys ratukai taip pat slysta. Eilutės nupiešiamos vieną kartą ir paskui tik perstumiamos.
- **Paveikslėliai atsiranda anksčiau už jus:** išsaugoti visos bibliotekos paveikslėliai po paleidimo sudedami į atmintį. Trūkstami tyliai parsiunčiami iš Steam.
- **Žaidimo laikas ir pasiekimai persijungia iškart,** o lėtas Steam atsakymas po nepavykusio žaidimo nebesustabdo lango.
- **Galima reguliuoti:** slydimo pojūtį, nupieštas eilutes, skaitymą į priekį, siuntimą į priekį ir paveikslėlių atmintį (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` faile `config.json`).
- **Testai:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Pataisyta – Maži langai
- **Naujas langas:** siaurame lange mygtukų eilės tęsiasi antroje eilutėje, filtrų skydelis susiskleidžia, o žaidimų pavadinimai lieka įskaitomi, užuot susitraukę iki trijų raidžių.
- **Klasikinis langas:** apatinė būsenos eilutė ir SteamDB importo mygtukai buvo išstumti iš vaizdo, dabar jie vėl matomi. Mygtukų eilės tęsiasi antroje eilutėje, o *Nemokami paketai* filtrai žemame lange susiskleidžia į vieną eilutę (spustelėjus antraštę jie atsidaro).
- **Komandų eilutė ir serveris:** pakeisti šeimos ir tikslo nustatymai pastebimi ir tada, kai biblioteka dar įkeliama.
- **Testai:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Pakeista – Naujas langas (Qt)
- **Sklandus ir šiuolaikiškas:** programa atsidaro su nauju langu. Sąrašai slenka sklandžiai ir sustoja ties pilnomis eilutėmis, o sistemose Windows, macOS ir Linux jis atrodo vienodai. Persikėlė kiekvienas puslapis ir kiekviena parinktis.
- **Dizainai ir bėganti šviesa:** paruošti dizainai arba savos spalvos ir spalvota šviesa, bėganti aplink langą, korteles ar lentelę. Viską galima reguliuoti ir išjungti.
- **Be grafikos perdangos:** langas piešia be Direct3D ir OpenGL, todėl MSI Afterburner ir RivaTuner prie jo nelenda.
- **Klasikinis langas kol kas lieka:** *Klasikinis langas* apačioje kairėje paleidžia programą iš naujo su juo, o *Naujas langas (Qt)* jo nustatymuose veda atgal. Veikiantys žaidimai veikia toliau.
- **Verta žinoti:** atsisiuntimas didesnis, nes kartu ateina Qt. Kur naujas langas atsidaryti negali (pavyzdžiui, macOS senesnėje nei 14), savaime atsidaro klasikinis.
- **Pataisyta – po pauzės:** kai programa buvo sustojusi, nes žaidėte, buvo naudojamas kitas įrenginys arba taip sakė tvarkaraštis, pristabdyti žaidimai iškart po paleidimo iš naujo vėl baigdavosi ir iškrisdavo iš eigos. Dabar jie tęsia.
- **Testai:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Pataisyta – Paleidimas iš naujo po naujinimo
- **Langą galima naudoti iškart:** parduotuvės katalogas ir kainų sąrašas skaitomi fone. Anksčiau programa po paleidimo maždaug dešimt sekundžių galėjo rodyti „neatsako“.
- **Veikiantys žaidimai neberodomi kaip sustabdyti:** kol nauja versija jų neperėmė, rašoma „perimami“. Tiek laiko *Paleisti* lieka užrakintas, todėl nė vienas žaidimas neveikia dukart.
- **Tinkamas monitorius:** išdidintas langas atsidaro tame monitoriuje, kuriame buvo, o ne pagrindiniame.
- **Testai:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Pridėta – Komandų eilutė ir serverio režimas
- **Rašykite, užuot spaudę:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` ir kitos komandos valdo veikiančią programą, scenarijams – su `--json` ir išėjimo kodais.
- **Serverio režimas:** `steam-idle serve` veikia visai be lango, su tais pačiais nustatymais, tvarkaraščiais, pauzėmis, valdymu telefonu ir DI prieiga. Jis palaukia Steam, sustoja, kai Steam dingsta, ir tvarkingai baigiasi.
- **Docker atvaizdas:** `ghcr.io/rheinwolf/steam-idle-automation:server` su Steam ir naršyklės langu prisijungti. Prisijungiate patys. Prisijungimas ir idlinimas konteineryje su tikra paskyra dar neišbandyti.
- **Galima reguliuoti:** nauja nustatymų grupė *Komandų eilutė ir serverio režimas* (`cli_*`, `server_*` faile `config.json`). Pasiekimams kaskart reikia `--yes`.
- **Testai:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Pataisyta – Pelės ratukas slinko du langus iš karto
- **Slenka tik langas po pele:** kai buvo atidaryta kortelė *Nustatymai*, sukant pelės ratuką antrame lange (išsaugojimai, pasiekimai, sąrašai, bet koks dialogas) slinkdavo ir už jo esantis nustatymų puslapis. Jis klausėsi kiekvieno visos programos ratuko judesio. Dabar jis slenka tik tada, kai pelė yra virš paties puslapio; puslapyje esantis teksto laukas ar sąrašas, kuris dar gali slinkti, ratuką pasilieka sau, o išskleidžiamasis sąrašas ar skaičiaus laukelis, keičiantis jo vertei, puslapio nebejudina.
- **Testai:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Pataisyta – Paspaudus „Ieškoti naujinimų“, langas sustingdavo
- **Nebestingsta:** kai Windows neleidžia programai rašyti į savo aplanką (dažniausiai įdiegus visiems naudotojams aplanke Program Files), *Ieškoti naujinimų* – ir automatinė patikra kas 6 valandas – sustingdydavo visą langą, kai tik būdavo rasta nauja versija. Idlinami žaidimai fone veikė toliau, kol programa buvo uždaryta. Priežastis – įtaisytojo naujinimo rašymo bandymas: Windows atsako „prieiga uždrausta“, o Python laikinųjų failų funkcija tai supranta kaip „šis pavadinimas užimtas“ ir bando kitą – iki maždaug dviejų milijardų kartų. Dabar bandymas įrašo vieną paprastą failą ir atsako iškart.
- **Svarbu 1.3.8–1.4.3:** vieną kartą įdiekite 1.4.4 su `…-Windows-Setup.exe` iš leidimo puslapio; senosios versijos naujinimo langas vėl sustingtų.
- **Testai:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Pridėta – Programa kalba 17 kalbų
- **15 naujų kalbų:** prie anglų ir vokiečių prisijungia prancūzų, ispanų, italų, portugalų (Brazilija), nyderlandų, lenkų, rusų, ukrainiečių, turkų, japonų, kinų (supaprastinta), kinų (tradicinė), korėjiečių, arabų ir hindi – visi maždaug 1 530 programos tekstų su tomis pačiomis vietos žymomis (testas patikrina kiekvieną).
- **Seka sistemos kalbą:** *Nustatymai → Kalba* prasideda nuo *Auto / System* (rekomenduojama). Tada programa naudoja Windows rodymo kalbą (macOS/Linux – sistemos lokalę), o jei ta kalba nėra viena iš 17, grįžta prie anglų. Bet kurią kalbą galima pasirinkti ir ranka; `config.json` ją laiko kaip `language` (tuščia = automatiškai). Pakeitimas galioja paleidus iš naujo, ir programa tai pasako.
- **Dera skaičiai ir Steam tekstai:** 1,5 rašančios kalbos gauna dešimtainį kablelį, o Steam puslapių ir pasiekimų pavadinimų prašoma pasirinkta kalba (hindi naudoja anglų, nes Steam hindi kalbos neturi).
- Arabų kalba rodoma iš kairės į dešinę, nes Tkinter išdėstymo iš dešinės į kairę neturi. Flutter programa ir toliau kalba angliškai ir vokiškai.
- **Testai:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Atskirų pakeitimų nėra – žr. [bendrą pakeitimų sąrašą](CHANGELOG.md).
- **Testai:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Pridėta – Visas Steam katalogas podėlyje, podėliai atskirame aplanke
- **Visas Steam katalogas (nebūtina, iš pradžių išjungta):** *Nustatymai → Laikyti podėlyje visą Steam katalogą* įkelia programų sąrašą ir **kiekvienos Steam programos** pasiekimų skaičių (Web API raktas + SteamID64) ir vykdo Steam profilio patikrą („Steam dar susipažįsta su šiuo žaidimu“) kiekvienam žaidimui su pasiekimais – pirma jūsų žaidimams. Tada naujas žaidimas jau žinomas, kai tik atsiranda. Saugoma, surikiuota nuo 0 iki ∞, faile `steam_catalog.json`.
- **Atnaujinti arba sudaryti iš naujo:** *Atnaujinti katalogą* klausia tik naujų ir pasikeitusių programų (ir savaime kartą per dieną); *Kurti katalogą iš naujo …* paklausęs ištrina `steam_catalog.json` ir `profile_features_cache.json` ir pradeda nuo nulio. Pirmoji visa profilio patikra fone trunka apie dvi dienas (vienas parduotuvės puslapis kas 2,5 sekundės), paskui pridedami tik nauji žaidimai.
- **Nemokami paketai** naudoja katalogo pasiekimų skaičius ir nebeklausia jų Steam.
- **Podėlio aplankas:** kiekvienas podėlis dabar gyvena atskirame aplanke, atskirai nuo nustatymų ir pažangos – numatytasis `<data folder>\cache`, nustatymuose galima pasirinkti bet kurį kitą. Esami podėliai ten persikelia vieną kartą, niekas neperrašoma ir neįkeliama iš naujo; programos naujinimai jų niekada neliečia. Abi programos naudoja tą patį aplanką (`config.json` raktas `cache_dir`).
- **Testai:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Pridėta – Atsisiuntimai, skirti būtent Windows ARM64
- **Windows ARM64:** nauji atsisiuntimai ARM nešiojamiesiems kompiuteriams (pvz., Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Langas veikia kaip tikras ARM64 kodas, o ne Windows x64 emuliacijoje.
- **Steam dalis lieka x64:** Valve Steam biblioteką (`steam_api64.dll`) tiekia tik x64, o ARM64 programa jos įkelti negali. Todėl mažas kiekvieno žaidimo procesas lieka x64 ir veikia Windows emuliacijoje, kaip ir pati Steam ARM nešiojamuosiuose. Jis ateina ARM64 atsisiuntimo viduje kaip `steam_worker_x64.exe`.
- **Naujinimai lieka ARM64:** ARM64 versija naujinasi tik ARM64 failais, x64 versija jų niekada nesirenka.
- **Testai:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI abi programas sudaro tikrame Windows ARM64 kompiuteryje

## [1.1.7] – 2026-12-20

### Pakeista – Kiekvienas JSON failas įskaitomas ir surikiuotas
- **Nuo A iki Z, nuo 0 iki begalybės:** kiekvienas programos rašomas duomenų failas (nustatymai, baigtų žaidimų sąrašai, Steam profilio patikra, parduotuvės podėliai, kainos …) dabar įrašus išvardija skaitymo tvarka: pavadinimus pagal abėcėlę, AppID pagal vertę (9 prieš 10, 10 prieš 100). Naujai patikrintas žaidimas įdedamas į savo vietą, o ne pridedamas gale.
- **Įskaitoma visur:** visi JSON failai dabar naudoja įskaitomą išdėstymą, po vieną įrašą eilutėje, nė vienas nebėra viena begalinė eilutė. Žurnalo failas lieka toks, koks yra.
- **Prasminga tvarka lieka:** sąrašai, kurių tvarka svarbi (kolekcijų taisyklės, paieškos tvarka, laiko juostos), ją išlaiko. AppID sąrašai (išimčių sąrašas, papildomi AppID, pauzės išimtys) saugomi surikiuoti.
- **Abiejose programose vienodai:** Python ir Flutter rašo lygiai tokį patį failą. Esami failai surikiuojami kitą kartą juos išsaugant.
- **Testai:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` išplėsta

## [1.1.6] – 2026-12-20

### Pridėta – Kiekvienas leidimas turi paketą
- **Paketai kiekvienam leidimui:** darbo eiga *Record a deployment* dabar patikrina ir tai, ar versija turi savo paketą svetainėje ghcr.io. Jei jo trūksta, jis vieną kartą sudaromas iš tos versijos žymos ir paskelbiamas. Trūko tik 0.0.3; visi kiti leidimai jau turėjo.
- **Diegimai kiekvienam leidimui:** visi 111 leidimų, nuo 0.0.3 iki 1.1.4, dabar užrašyti kaip GitHub diegimai, vedantys į savo leidimo puslapį.
- **Testai:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Pakeista – Windows .exe failai Microsoft Defender nebeprimena kenkėjiškų programų
- **Savas paleidiklis:** Microsoft Defender mašininis mokymasis v1.1.4 Portable pavadino „Trojan“ – klaidingas pavojus. Priežastis – paruoštas PyInstaller paleidiklis (mažas išpakuotojas .exe pradžioje), kurį baitas į baitą turi tūkstančiai kenkėjiškų pavyzdžių. Kiekvienas leidimas dabar savo paleidiklį kompiliuoja iš pirminio kodo, o patikra leidimą sustabdo, jei vėl įslenka paruoštas.
- **Failo duomenys:** kiekvienas Windows .exe dabar nurodo leidėją (Rheinwolf), produktą, versiją ir autorių teises (dešinysis mygtukas → *Properties* → *Details*).
- **DUK:** ką daryti, kai apie programą įspėja Defender ar kita antivirusinė.
- **Testai:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Pridėta – Pilnas planas, kiekvienas leidimas tampa diegimu
- **Planas vėl pilnas:** README planas (anglų kalba ir visi 16 vertimų) vėl išvardija kiekvieną išleistą versiją nuo 0.0.2 iki 1.1.4. Naujas testas užtikrina, kad be plano eilutės neišeitų nė viena versija.
- **Diegimai:** kiekvienas baigtas leidimas dabar užrašomas kaip GitHub diegimas (aplinka *release*), vedantis į savo leidimo puslapį – tik tada, kai įkelti visi failai. Senesnes versijas galima užrašyti nauja darbo eiga *Record a deployment*.
- **Testai:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Pridėta – Steam profilio patikra: paaiškinta nustatymuose ir pradedama iš naujo
- **Nustatymai rodo patikrą:** skiltyje *Kaip Steam profilis* gyva eilutė sako, kiek ji pažengė (pvz., *patikrinta žaidimų 1 514 iš 2 600 – vyksta, liko ne daugiau kaip maždaug 45 min*; baigus: kiek skaičiuojama, kiek Steam praleidžia, kiek neturi parduotuvės puslapio), o paprastas paaiškinimas pasako, kodėl skaičius prasideda kaip apytikris ir tikslėja žaidimas po žaidimo.
- **Tikrinti iš naujo …** (pirma paklausia) visiškai ištrina `profile_features_cache.json` kartu su atsargine kopija ir patikrina kiekvieną žaidimą dar kartą – kai skaičius atrodo neteisingas arba patikra sustojo su klaidomis. Dar vykstanti patikra sustoja ir seno failo atgal įrašyti nebegali.
- **Pataisyta – per didelis Steam profilio skaičius:** trumpesni keliai „daugiau kaip 100 pasiekimų“ ir „Steam kolekcinės kortelės“ reiškė „skaičiuojama profilyje“ – senesniems žaidimams tai netiesa („18+“: 5 000 pasiekimų, „Deuterium Wars“: kortelės, abu Steam praleidžia). Dabar perskaitomas kiekvieno žaidimo parduotuvės puslapis; seni podėliai savo „skaičiuojama“ atsakymus vieną kartą pamiršta ir patikrina iš naujo.
- **Testai:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Pridėta – Veikti toliau prie laikrodžio ir lango atmintis
- **Ką daro X:** *Nustatymai → Papildomi → Lango mygtukas X*: kaskart klausti, veikti toliau prie laikrodžio arba išeiti. Klausime yra *Įsiminti pasirinkimą*.
- **Piktograma prie laikrodžio (pranešimų sritis):** kairysis spustelėjimas = maža apžvalga programos spalvomis (žaidimo laikas, pasiekimai, nemokami paketai su būsena, eigos juosta, skaičiais ir likusiu laiku), dvigubas spustelėjimas = atidaryti langą, dešinysis = meniu su būsena, *Atidaryti langą*, žaidimo laiko bei pasiekimų paleidimu ar sustabdymu ir *Išeiti*. Užuomina rodo vienos eilutės santrauką. Jei norite, ten slepia ir sumažinimo mygtukas. Su Windows kalbasi tiesiogiai, be papildomų paketų.
- **Lango atmintis:** monitorius, vieta, dydis ir išdidintas langas ar visas ekranas (**F11**) per kitą paleidimą grįžta. Jei to monitoriaus nebėra, langas atsidaro pagrindiniame monitoriuje, o ne už ekrano.
- **Automatinis paleidimas *sumažinta*** slepiasi prie laikrodžio, kai naudojama ta piktograma.
- **Testai:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Pataisyta – *Prijungti Claude Desktop* su naujesnėmis Claude Desktop versijomis
- **Vėl tinkamas failas:** naujesnės Claude Desktop versijos savo duomenis perkėlė į `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Mygtukas vis dar rašė į senąjį aplanką, kuriame likęs tik raštelis „persikėlė“, todėl Claude programos nematydavo. Dabar jis randa naująjį aplanką (tiesiogiai arba per raštelį) ir rašo ten; kai Claude jau persikėlusi, seni aplankai neliečiami.
- **„Prijungta“ sako tiesą:** senas įrašas aplanke, kurio Claude nebeskaito, nebelaikomas prijungtu.
- 🔒 Ir toliau tik failai pavadinimu `claude_desktop_config.json`, aplanke `Claude` arba aplanke `claude_<id>`, esančiame tiesiai `Claude-Data` viduje. Iš raštelio imamas tik aplanko pavadinimas, niekada ne kelias.
- **Testai:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Pridėta – DI asistentai (MCP)
- **DI asistentai (MCP):** programa kalba **MCP** (Model Context Protocol) – atviru standartu, kurį supranta Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ir daugelis kitų. Viena sąsaja kiekvienam DI – nė vienam nereikia atskiros.
- *Nustatymai → DI asistentai (MCP) → Leisti DI asistentus.* Spustelėkite **Prijungti Claude Desktop** – arba **Kitos DI programos…**, pasirinkite savo programą ir nukopijuokite rodomą tekstą.
- **Visada (tik skaityti):** visų trijų režimų būsena su likusiu laiku · paieška dideliuose sąrašuose (tūkstančiai žaidimų) pagal pavadinimą, būseną, pažangą, valandas ar likusius pasiekimus · sąrašo statistika · vienas žaidimas visur · žurnalas (paslaptys išfiltruotos) · įvykiai (eiga baigta, tikslas pasiektas, paketai pridėti) · šis vadovas 17 kalbų.
- **Tik su *Leisti valdyti*:** paleisti ar sustabdyti žaidimo laiką, pasiekimus ir nemokamus paketus · įkelti biblioteką iš naujo · žaidimų skaičius vienu metu · paleisti ar sustabdyti vieną žaidimą. Pasiekimams dar reikia jūsų *taip* pokalbyje: DI pirma turi paklausti.
- 🔒 Klausosi **tik adresu 127.0.0.1** – niekas iš jūsų tinklo ar interneto jo pasiekti negali. Reikia **savo rakto** (ne telefono kodo). 10 neteisingų raktų užrakina minutei. Niekada neatiduoda Steam Web API rakto, prisijungimo slapukų, telefono kodo ar jo paslapties. Žurnalo eilutės filtruojamos.
- **Testai:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Pridėta – Pasiekimų skaičius kaip Steam profilyje
- **Du skaičiai, kiekvieną galima įjungti ar išjungti:** *Visa biblioteka* sudeda visus kiekvieno turimo žaidimo pasiekimus (kaip anksčiau). *Kaip Steam profilis* praleidžia žaidimus, kurių parduotuvės puslapyje parašyta „Steam dar susipažįsta su šiuo žaidimu“ – Steam jų neįtraukia į profilio pasiekimų ir užbaigtų žaidimų skaičius, todėl profilis ir rodė mažiau. Abu jungikliai yra nustatymuose šalia *Atrakinti natūraliai*; *Kodėl du skaičiai?* viską paaiškina išsamiai.
- **Kaip programa tai sužino:** daugiau kaip 100 pasiekimų arba Steam kolekcinės kortelės visada skaičiuojasi; kitu atveju parduotuvės puslapis perskaitomas vieną kartą (po puslapį kas 2 sekundes, kad Steam niekada neužblokuotų) ir įsimenamas faile `profile_features_cache.json` (bendras abiem programoms).
- **Testai:** 9 nauji testai (`test_profile_features.py`), 579 iš viso.

## [1.0.8] – 2026-12-20

### Pridėta – Sujungtas tikslas: mokami žaidimai pagal kainą, visi kiti pagal žaidimo laiką
- **Naujas tikslo režimas *Sujungta*:** žaidimai su kaina idlinami iki jų kainos už valandą tikslo (pavyzdžiui, 0,00 €/val.), o nemokami žaidimai, nemokamos licencijos, programos, įrankiai ir žaidimai be kainos – iki pastovaus tikslinio žaidimo laiko; viskas viena eiga.
- **Saugi pradžia:** kol kainos dar įkeliamos, niekas nepasileidžia; kai tikslinis žaidimo laikas yra 0, idlinami tik žaidimai su kaina.
- **Keiskite tikslą vykstant eigai:** perjungiant tarp pastovaus žaidimo laiko, be galo, kainos už valandą ir sujungto tikslo (arba keičiant valandas ar €/val. tikslą), kol veikia žaidimo laikas, dabar pirma paklausiama. Atsakius „taip“, eilė sudaroma iš naujo, o veikiantys žaidimai, kurių likęs laikas keičiasi, iškart pasileidžia iš naujo su nauju likusiu laiku – jau praėjęs laikas skaičiuojamas.
- **Testai:** 6 nauji testai (`test_price_target.py`, `test_live_retarget.py`), 570 iš viso.

## [1.0.7] – 2026-12-20

### Pridėta – Bendras likęs laikas visiems trims režimams
- **Viena pabaiga viskam:** nauja juosta *Bendras likęs laikas (visi režimai)* apžvalgos viršuje pasako, po kiek laiko bus paimti visi nemokami paketai, atrakintas kiekvienas pasiekimas ir kiekvienas žaidimas pasieks tikslines valandas. Režimai veikia greta, todėl tai ne trijų laikų suma, o akimirka, kai baigia lėčiausias – jis įvardytas šalia datos.
- **Lygiagretu tyčia:** paimti žaidimai ateina išmatuotu nemokamų paketų greičiu, žaidimas su pasiekimais pirma atrakinamas, o paskui idlinamas, pasiekimai ir žaidimo laikas laikosi savo ribų ir dalijasi 32 Steam vietomis. Jūsų dienos ritmas veikimo laiką paverčia tikra data. Kai niekas neveikia, ji iš anksto parodo jūsų pažymėtus nemokamų paketų žingsnius. Užveskite pelę, ir pamatysite skaičiavimą žingsnis po žingsnio.
- **Testai:** 13 nauji testai (`test_total_eta.py`, atvejai, bendri su Flutter programa), 564 iš viso.

## [1.0.6] – 2026-12-20

### Pakeista – Nustatymų puslapis naudoja didelių ekranų plotį
- **Iki trijų stulpelių:** plačiame lange (nuo maždaug 2100 px, pvz., 32" ekrane per visą ekraną) nustatymų kortelė savo grupes rodo trimis stulpeliais, nuo maždaug 1300 px – dviem, o siauresniame – vienu, kaip anksčiau. Kuri grupė yra kuriame stulpelyje, nustatyta pastoviai, todėl niekas nešokinėja.
- **Eilutės perkeliamos, o ne nukerpamos:** mygtukų ir laukelių eilės, nebetelpančios į siauresnį stulpelį, tęsiasi kitoje eilutėje, o ilgi paaiškinimai laužomi pagal stulpelio plotį.
- **Testai:** 3 nauji testai (`test_settings_layout.py`), 551 iš viso.

## [1.0.5] – 2026-12-19

### Pataisyta – „seansas pasibaigė“, nors buvote prisijungę
- **Nebėra klaidingo „seansas pasibaigė“:** po maždaug 30 paėmimų per kelias minutes Steam į kitus atsakydavo nukreipdama į savo prisijungimo puslapį – nors pats prisijungimas buvo tvarkingas (patikra kaskart sakė *prisijungta*). Programa tai palaikydavo pasibaigusiu seansu, vis jį atnaujindavo ir galiausiai paprašydavo naujų slapukų. Dabar ji prisijungimą patikrina: prisijungta, bet nukreipta į prisijungimo puslapį = Steam aktyvinimų riba, todėl prasideda įprasta pauzė, o seansas paliekamas ramybėje.

### Pakeista – Nemokami paketai ima tik paketus
- **Nebėra automatinės grandinės:** nemokamų paketų *Paleisti* dabar tik ima paketus – su pauze ir, jei įjungta, nesibaigiančiu ratu, kuris po pauzės paima kitus paketus. Jungiklių *Įkelti biblioteką iš naujo*, *Atrakinti pasiekimus* ir *Idlinti žaidimo laiką* nebėra: pasiekimai ir žaidimo laikas paleidžiami savo kortelėse, ir nemokami paketai jų nebeperima. Seni nustatymai išjungiami savaime.
- **Testai:** 7 nauji testai (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 iš viso.

## [1.0.4] – 2026-12-19

### Pataisyta – Kiekviename leidime yra tiksliai jo versija
- **Leidimas sudaromas iš tinkamo įrašo:** kiekvienas leidimo sudarymo darbas dabar paima būtent tą įrašą, kuris jį paleido. Anksčiau darbas paimdavo tai, į ką pradžioje rodė `main`, todėl sudarymo metu sujungtas pull request galėjo atsidurti po ankstesniu versijos numeriu arba versija būdavo praleidžiama (v1.0.0 taip liko be atsisiuntimų).
- **Testai:** 3 nauji testai (`test_release_workflow.py`), 541 iš viso.

## [1.0.3] – 2026-12-19

### Pataisyta – paketai pridedami ta tvarka, kurią rodo sąrašas
- **Pirma imamas matomas viršus:** kai parduotuvės skenavimas nustatytas „naujausi“, o sąrašas surikiuotas pagal pasiekimus, buvo imami naujausi pavadinimai (dažnai be žinomo pasiekimų skaičiaus, taigi toli sąrašo apačioje), o sąrašo viršus nejudėjo. Dabar paketai imami lygiai ta tvarka, kurią rodo sąrašas: viršutinis pavadinimas patikrinamas, pridedamas ir išeina iš sąrašo *Atviri*, tada pakyla kitas.
- **Testai:** 3 nauji testai (`test_claim_follows_view.py`), 538 iš viso.

## [1.0.2] – 2026-12-19

### Pataisyta – Strigčių nebijantis išsaugojimas, abi programos vienu metu
- **Nebėra dingusių ar pusiau įrašytų failų:** kiekvienas duomenų failas (nustatymai, baigti žaidimai, nemokamų paketų istorija, podėliai, valdymo telefonu sertifikatas …) įrašomas į laikinąjį failą unikaliu pavadinimu, patikrinamas ir tik tada sukeičiamas. Po strigties, dingus elektrai ar pilnam diskui lieka ankstesnė versija.
- **Automatinis taisymas:** paskutinė gera versija lieka kaip `<file>.bak`. Sugadintas failas paleidžiant iš jos atkuriamas, sugadintasis laikomas kaip `<file>.corrupt`, ir programa tai praneša.
- **Python ir Flutter tuo pačiu metu:** išsaugant rašomi tik jūsų pakeisti nustatymai ir paliekama tai, ką tuo metu pakeitė kita programa (tas pats nustatymas: laimi vėlesnis išsaugojimas); baigtų žaidimų sąrašai sujungiami.
- **Nepavykęs išsaugojimas parodomas:** apie pilną diską ar trūkstamą rašymo teisę dabar aiškiai pranešama, o ne tylima.
- **Žurnale paslėpta daugiau paslapčių:** uždengiami ir valdymo telefonu prieigos raktas, susiejimo kodas bei IsThereAnyDeal raktas.
- **Leidimas tik su žaliais testais:** leidimas sudaromas tik tada, kai pavyko visi Python ir Flutter testai.
- **Dokumentacija:** README įžanga, reklamjuostė ir antraštės pataisytos visomis 17 kalbų; vikio puslapis *Duomenys ir privatumas* paaiškina saugų išsaugojimą.
- **Testai:** 35 nauji testai (saugus išsaugojimas, nustatymų suderinamumas su Flutter programa naudojant bendrus bandymų duomenis, sąsajos tekstai, Setup AppId), 535 iš viso.

## [1.0.1] – 2026-12-19

### Pakeista – Design Alpha: nukopijuotų failų sąrašas vietoj sukamo ženklo
- **Design Alpha Setup – gyvas failų sąrašas:** diegimo puslapyje Design Alpha Setup dabar rodo kiekvieną ką tik nukopijuotą failą kartu slenkančiame sąraše, su skaitikliu (*Nukopijuota failų: 123*). Ratu skriejančios kometos nebėra. Įprastas Setup nepakeistas.
- **Testai:** Setup testai atnaujinti, 500 iš viso.

## [1.0.0] – 2026-12-19

### Pataisyta – Neatpažinta ankstyvoji prieiga, klaidinga pauzė
- **Ankstyvoji prieiga dabar atpažįstama:** 0.9.8 apie Idle Medieval Tavern vis dar rašė „nėra nemokamo SubID“. Priežastis: kiekviename Steam parduotuvės puslapyje yra stiliaus taisyklė, minintis pirkimo langelį, net jei paties langelio puslapyje nėra, o patikra ją palaikydavo langeliu. Dabar skaičiuojamas tik tikras pirkimo langelis, todėl sąraše rašoma *ankstyvoji prieiga be galimybės pirkti – naujiems žaidėjams nebeparduodama*. Kai `/api/appdetails` apie programą nieko nežino (iš parduotuvės pašalinti žaidimai), perskaitomas ir pats parduotuvės puslapis, o ne rašoma „jūsų paskyrai parduotuvės puslapio nėra“.
- **Uždari bandymai:** Gridiron, NightSpawn ir panašūs puslapiai siūlo tik *Request access* – sąrašas dabar sako *uždaras bandymas – tik per „Request access“ parduotuvės puslapyje*.
- **Apie ribą sprendžia Steam, ne mūsų skaitiklis:** savas skaitiklis (maždaug 30 per 90 minučių) Steam ribą tik spėja; dėl ranka pridėtų paketų ir kitos programos jis gali nubėgti į priekį (rodė 32/30, nors pridėti ranka dar pavykdavo). Kai jis sako „pilna“, kitas paketas vis tiek pabandomas: jei Steam jį priima, nuo tol sprendžia Steam, kol pati praneša apie ribą; tik tada prasideda pauzė.
- **Testai:** 8 nauji testai (`test_store_page_reason_real.py`), 500 iš viso.

## [0.9.9] – 2026-12-19

### Pakeista – Protingesnis Setup, nebūtina nauja išvaizda
- **Veikianti programa pirma uždaroma:** prieš diegdamas Windows Setup patikrina, ar programa veikia iš savo diegimo aplanko, ir paklausia, ar ją uždaryti. Pirma uždaro švelniai (tarsi spustelėtumėte X, kad idlinimas sustotų tvarkingai), o jei po 6 sekundžių ji dar veikia – griežtai. Kitur esančios nešiojamos kopijos veikia toliau.
- **Darbalaukio nuoroda naujinant:** naujinimas dabar rodo langelį *Palikti nuorodą darbalaukyje*, pažymėtą, kai nuoroda yra jūsų darbalaukyje. Nuimkite žymėjimą, ir nuoroda pašalinama. Bendras abiejų programų Setup daro tą patį su abiem.
- **Design Alpha:** papildomas Setup `…-Setup-Design-Alpha.exe` su nauja tamsia išvaizda (fono paveikslėlis, pasisveikinimo puslapis, palaipsnis pasirodymas, animacija diegiant). Jis įdiegia lygiai tą pačią programą.
- **Testai:** 5 nauji Setup testai (`test_combo_installer.py`), 492 iš viso; Windows bandomasis paleidimas dabar patikrina ir uždarymą bei nuorodą.

## [0.9.8] – 2026-12-19

### Pakeista – Aiški priežastis kiekvienam pavadinimui be nemokamos licencijos
- **Aiškios priežastys vietoj „nėra nemokamo SubID“:** kai parduotuvės puslapis nesiūlo nieko, ką galima pridėti, sąrašas dabar pasako kodėl: *kainuoja (17,49 €, -75 %)* žaidimams, kurie tik nukainoti ar turi nemokamą savaitgalį, *ankstyvoji prieiga be galimybės pirkti – naujiems žaidėjams nebeparduodama*, *pašalinta iš prekybos*, *dar neišleista (netrukus)*, *nemokama žaisti tik per Steam programą* arba *parduotuvės puslapyje nėra galimybės pirkti – pašalinta arba jūsų regione neparduodama*. Mokami pavadinimai patenka į grupę *kainuoja* ir po savaitės tikrinami iš naujo. Anksčiau praleisti įrašai išlaiko seną tekstą, kol panaudosite *Bandyti praleistus iš naujo*.
- **Testai:** 10 nauji testai (`test_no_free_sub_reason.py`), 487 iš viso.

## [0.9.7] – 2026-12-19

### Pataisyta – Skaitikliai ieškant, langai tinkamame monitoriuje
- **Skaitikliai, kol vyksta paieška:** *Įkelta / iš viso* Steam bendrą skaičių rodo su *~*, kol įkelti visi puslapiai (Steam jį tik apytikriai įvertina), o *atviri* skaičiuoja tik jau įkeltus pavadinimus – tą patį skaičių kaip kortelė *Atviri*, pvz., *atviri: 10 530 · dar neįkelta: ~13 104*. Anksčiau dar neįkelti pavadinimai būdavo laikomi atvirais (23 634 vietoj 10 530). Eigos eilutėje rašoma *Įkelta: 11 600 / ~24 704*.
- **Langai atsidaro tinkamame monitoriuje:** papildomi langai (įkėlimo iš naujo langas, istorija, licencijų tvarkymas …) ir pranešimai atsidaro programos lango viduryje, tame pačiame monitoriuje. Anksčiau Windows juos padėdavo pagrindinio monitoriaus kampe viršuje kairėje – kai programa per visą ekraną antrame monitoriuje, tai atrodydavo kaip strigtis.
- **Testai:** 8 nauji testai (`test_dialog_place_and_counts.py`), 477 iš viso.

## [0.9.6] – 2026-12-19

### Pakeista – Bandyti apsaugotus pasiekimus iš naujo
- **Mygtukas perkeltas:** *Bandyti apsaugotus iš naujo* nebestovi tarp pasiekimų kortelių lyg dar viena kortelė. Jis atsiranda tik kortelėje *Patikrinti – apsaugoti*, atskirai ir be skaičiaus: *🔁 Bandyti iš naujo ▾* atidaro meniu su *Visi apsaugoti pavadinimai (n)*. Vieną pavadinimą į *Atviri* grąžina dešinysis mygtukas › *🔁 Bandyti šį apsaugotą pavadinimą iš naujo*.
- **Testai:** 4 nauji testai (`test_retry_protected_menu.py`), 469 iš viso.

## [0.9.5] – 2026-12-19

### Pakeista – Nemokamų paketų podėlis įskaitomas
- **Įskaitomi podėlio failai:** `free_cache.json` (nemokamų paketų paieška) ir `appdetails_cache.json` (kainos, pagrindiniai žaidimai) dabar saugomi kaip tvarkingas sąrašas: su įtraukomis, po vieną įrašą eilutėje, o ne viena begaline eilute. Galite juos atidaryti bet kuria teksto rengykle ir slinkti žemyn. Esami failai tampa įskaitomi kitą kartą juos išsaugant (bet kokia paieška arba *🔄 Įkelti iš naujo*). Programa skaito abu išdėstymus.
- **Testai:** 3 nauji testai (`test_readable_json.py`), 465 iš viso.

## [0.9.4] – 2026-12-19

### Pridėta – Bandyti apsaugotus pasiekimus iš naujo, tikras nemokamų paketų įkėlimas iš naujo, eilutės žymėjimas
- **Bandyti apsaugotus iš naujo:** pasiekimų kortelėse yra naujas mygtukas *🔁 Bandyti apsaugotus iš naujo (n)*, kaip *Bandyti praleistus iš naujo* nemokamuose paketuose. Jis kiekvieną pavadinimą iš *Patikrinti – apsaugoti* grąžina į *Atviri*, o kita pasiekimų eiga jį vėl palygina su dabartiniu Steam sąrašu. Pasiekimų, kuriuos Steam žymi kaip apsaugotus (tik per serverį), ir toliau negali atrakinti joks įrankis – kartojimas padeda, kai žaidimas atnaujintas arba anksčiau kas nors nepavyko.
- **🔄 Įkelti iš naujo tikrai pradeda nuo nulio:** trumpas langas paklausia, ką ištrinti: paieškos podėlį (sąrašą, bendrą skaičių, pasiekimų skaičius), programų duomenų podėlį (kainas, pagrindinius žaidimus), automatinius praleidimus (kainuoja, trūksta pagrindinio žaidimo, nėra nemokamo paketo …) ir, jei norite, jūsų pačių ranka praleistus. Pasirinkimas įsimenamas. Jau pridėti pavadinimai visada lieka. Skaitikliai prasideda nuo 0 ir vėl auga, kol peržiūrima visa parduotuvė. *⚡ Įkelti VISUS*, priešingai, viską palieka ir tik tęsia ten, kur sustojo paskutinė paieška.
- **Eilutės žymėjimas dingsta:** spustelėjus bet kur už sąrašo (virš jo, mygtuką, kitą sąrašą) arba tuščią sąrašo vietą, pažymėta eilutė dabar nebežymima. Pasirinkus įrašą dešiniojo mygtuko meniu, žymėjimas lieka.
- **Naujinimo klaidos vėl rodomos:** jei naujinimo parsiųsti nepavyksta, langas dabar rodo Steam Idle Automation klaidos pranešimą, o ne tyliai nulūžta.
- **Testai:** 12 nauji testai (`test_retry_protected_reload.py`), 462 iš viso.

## [0.9.3] – 2026-12-19

### Pataisyta – Nemokami paketai: nemokami pagrindiniai žaidimai, mokami žaidimai, kartojimo mygtukas
- **Pirma nemokamas pagrindinis žaidimas:** kai DLC reikia pagrindinio žaidimo, kuris pats nemokamas (nemokamas žaisti arba dovanojamas su -100 %), programa pirma prideda pagrindinį žaidimą, o paskui DLC, užuot jį visam laikui praleidusi. Kai kuriuos nemokamus žaisti žaidimus (pvz., *Simutrans*) galima pridėti tik Steam programoje – tada prie DLC tai parašyta, o dešinysis mygtukas › *Pridėti pagrindinį žaidimą programoje Steam* atidaro Steam diegimo langą (tiesiog jį uždarykite, žaidimas lieka jūsų bibliotekoje).
- **Praleidimai grįžta patys:** pagrindinio žaidimo laukiantys DLC grįžta į *Atviri*, kai tik turite pagrindinį žaidimą.
- **Mokami žaidimai nebebandomi:** Steam „nemokamų“ paieška išvardija ir žaidimus su nemokamu savaitgaliu ar bandomuoju laikotarpiu (pvz., *Battlefield 6* už 17,49 €). Dabar jie praleidžiami kaip *kainuoja* dar prieš programai ieškant licencijos.
- **Kartojimo mygtukas pataisytas:** *Bandyti praleistus iš naujo ▾* atidaro meniu: visi praleisti paketai (išskyrus jau turimus ir praleistus ranka) arba viena praleidimo rūšis, prie kiekvienos – skaičius. Anksčiau jis grąžindavo tik „atmestus“ paketus, todėl atrodydavo, kad nieko nedaro. „Kainuoja“ praleidimai po savaitės tikrinami iš naujo.
- **Testai:** 13 nauji testai (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Pataisyta – DLC ir modifikacijos be pagrindinio žaidimo
- **Pagrindinis žaidimas atpažįstamas teisingai:** dabar tikrinamos ir bendruomenės modifikacijos (pvz., *Turok 2: Rok Match*) – Steam parduotuvės duomenys jų pagrindinio žaidimo nenurodo, todėl programa jį perskaito iš parduotuvės puslapio. Kai Steam programų duomenų tarnyba užimta (maždaug 200 užklausų per 5 minutes), klausiama parduotuvės puslapio, todėl DLC nebeprasprūsta.
- **Plikas HTTP 500 nebėra „galima pauzė“:** DLC be pagrindinio žaidimo Steam atmeta tuščiu HTTP 500. Dabar programa iškart patikrina parduotuvę; jei pagrindinio žaidimo trūksta, paketas praleidžiamas visam laikui (*reikia pagrindinio žaidimo … – Steam paėmimą atmetė*) ir į pauzės spėjimą neįskaičiuojamas. Jei Steam atsiunčia savo sakinį, jis rodomas pažodžiui.
- **Praleista lieka praleista:** kaip praleisti išsaugoti paketai po *Bandyti visus atmestus iš naujo* nebeatsiranda kortelės *Atviri* viršuje su sena žyma *Klaida*. Ranka imant vieną paketą, atliekamos tos pačios patikros.
- **Testai:** 13 nauji testai (`test_dlc_base_game.py`), 437 iš viso.

## [0.9.1] – 2026-12-19

### Pridėta – Paleisti kartu su kompiuteriu ir tęsti po paleidimo iš naujo
- **Automatinis paleidimas:** *Nustatymai › Paleisti kartu su kompiuteriu* prideda šiai programai prisijungimo įrašą (Windows registras *Run*, Linux automatinio paleidimo aplankas, macOS LaunchAgent; administratoriaus teisių nereikia). Parinktys: *paskui idlinti toliau* (įjungta) palaukia, kol veikia Steam, ir dar atsargos laiko (60 s, galima keisti) ir iš naujo paleidžia žaidimo laiką ir (arba) pasiekimus, jei jie veikė prieš paleidžiant iš naujo; *sumažinta* (įjungta). Mygtukas „Sustabdyti“ užrašą ištrina (`resume.json`, bendras abiem programoms), o lango uždarymas – ne, todėl dingusi elektra ar Windows naujinimo paleidimas iš naujo ilgos idlinimo eigos nebenutraukia.
- **Testai:** 13 nauji testai (`test_autostart.py`), 424 iš viso.

## [0.9.0] – 2026-12-19

### Dokumentacija – Pilnas vikis
- **12 vikio puslapių 17 kalbų:** diegimas, pirmieji žingsniai, žaidimo laikas, pasiekimai, nemokami paketai, papildomi įrankiai, valdymas telefonu, nustatymų žinynas (kiekvienas nustatymas su numatytąja verte), duomenys ir privatumas, DUK ir trikčių šalinimas, kūrėjo vadovas.
- **Visada naujausias:** kiekvienas funkcijos ar nustatymo pakeitimas atnaujina vikį tame pačiame pull request; naujas testas (`tests/test_wiki.py`) patikrina, ar kiekvienas puslapis yra visomis kalbomis ir ar vikio nuorodos veikia.
- **Pačioje programoje niekas nesikeičia.**

## [0.8.9] – 2026-12-19

### Pataisyta – Nemokami paketai tęsia dingus ir grįžus internetui
- **Nebėra klaidingų klaidų:** dingus internetui paketai nebežymimi kaip nepavykę („parduotuvės puslapio tinklo klaida“). Programa pastebi, kad Steam visai nepasiekiama, rodo „📡 Nėra interneto 0:12:34“ ir laukia.
- **Tęsia pati:** ji tikrina kas 10–60 sekundžių ir, kai tik ryšys grįžta, tęsia nuo to paties paketo; žurnalas pasako, kada ryšys dingo ir kada grįžo. Ryšio dingimas nebelaikomas Steam atsisakymu, todėl negali nei apsimesti pauze, nei savaime praleisti gerų paketų.
- **Parduotuvės skenavimas:** dingęs ryšys nebeeikvoja skenavimo kartojimų – skenavimas sustoja ir tęsiasi ten, kur baigė.
- **Testai:** 10 nauji testai (`test_offline_resume.py`), 406 iš viso.

## [0.8.8] – 2026-12-19

### Dokumentacija – Vikis kol kas atsiimtas
- **Atėjo per anksti:** v0.8.7 vikis kol kas vėl išimtas, kad pirma galėtų išeiti v0.8.9. Visas jis grįš su v0.9.0.
- **Pačioje programoje niekas nesikeičia.**

## [0.8.7] – 2026-12-19

### Dokumentacija – Pilnas vikis
- **12 vikio puslapių 17 kalbų:** diegimas, pirmieji žingsniai, žaidimo laikas, pasiekimai, nemokami paketai, papildomi įrankiai, valdymas telefonu, nustatymų žinynas (kiekvienas nustatymas su numatytąja verte), duomenys ir privatumas, DUK ir trikčių šalinimas, kūrėjo vadovas.
- **Visada naujausias:** kiekvienas funkcijos ar nustatymo pakeitimas atnaujina vikį tame pačiame pull request; naujas testas (`tests/test_wiki.py`) patikrina, ar kiekvienas puslapis yra visomis kalbomis ir ar vikio nuorodos veikia.
- **Pačioje programoje niekas nesikeičia.**

## [0.8.6] – 2026-12-19

### Dokumentacija – Bendruomenės standartai ir vikis
- **Bendruomenės failai:** naujas elgesio kodeksas, prisidėjimo vadovas, saugumo taisyklės (kaip privačiai pranešti apie spragą), prieinamumo pareiškimas ir pagalbos puslapis – viskas 17 kalbų.
- **GitHub šablonai:** formos klaidoms ir funkcijų pageidavimams, nuoroda privatiems saugumo pranešimams ir pull request kontrolinis sąrašas.
- **Vikis:** pradinis puslapis, diegimas ir DUK 17 kalbų; puslapiai gyvena aplanke `docs/wiki/` ir kaskart išsiuntus savaime nukopijuojami į GitHub vikį.
- **Pačioje programoje niekas nesikeičia.**

## [0.8.5] – 2026-12-19

### Pridėta – Statistikos skydelis
- **Naujas puslapis „Statistika“:** pavadinimai, žaisti ir niekada nepaleisti, visas žaidimo laikas, vidurkis ir mediana vienam žaistam žaidimui, žaidimo laiko pasiskirstymo diagrama ir daugiausia žaisti žaidimai. Pasiekimai: atrakinta iš visų, tobuli žaidimai, pradėti žaidimai ir vidutinis užbaigimas.
- **Paskyros vertė kaip SteamDB:** jūsų bibliotekos vertė įprasta, dabartine ir visų laikų mažiausia kaina (IsThereAnyDeal raktas), niekada nežaistų žaidimų vertė, bendra kaina už valandą, kiek žaidimų jau suapvalinama iki 0,00 €/val., ir du sąrašai: brangiausios valandos bei žaidimai beveik ties 0,00 €/val. *Įkelti kainas* parduotuvės kainas paima be API rakto; savos kainos visada laimi.
- **Testai:** 6 nauji testai (`test_stats_dashboard.py`), 396 iš viso.

## [0.8.4] – 2026-12-19

### Saugumas – Saugesni naujinimai ir valdymas telefonu
- **Patikrinti naujinimai:** įtaisytasis naujinimas siunčiasi tik iš GitHub per HTTPS, patikrina SHA-256 kontrolinę sumą, kurią GitHub skelbia prie kiekvieno leidimo failo, ir nesutampantį failą atmeta – dar prieš Setup pasileidžiant administratoriaus teisėmis. Failai dabar siunčiami į naują privatų laikinąjį aplanką, o failo pavadinimas nebegali rodyti už jo ribų.
- **Valdymas telefonu:** klaidų atsakymuose nebėra vidinio klaidos teksto (jis galėjo išduoti kompiuterio aplankų pavadinimus), o neteisingo kodo bandymų sąrašas apribotas, todėl daugybė spėliojančių adresų negali užpildyti atminties.
- **Kodo patikra peržiūrėta:** peržiūrėti visi 118 GitHub kodo patikros (CodeQL) radinių. Tai klaidingi pavojai: „nekontroliuojami“ keliai ateina iš jūsų pačių nustatymų, aplinkos kintamųjų, testų bei sudarymo scenarijų, o programos visada paleidžiamos be apvalkalo. Vienas, kurį vertėjo sutvirtinti, pataisytas: Linux AppImage vieta priimama tik tada, kai ji tikrai rodo į `.AppImage` failą.
- **Testai:** 6 nauji naujinimo siuntimo testai (neteisinga kontrolinė suma, svetimi serveriai, nukreipimai, nesaugūs failų pavadinimai).

## [0.8.3] – 2026-12-19

### Pridėta – Idlinimo tikslas „kaina už valandą“
- **Naujas tikslas kiekvienam žaidimui:** vietoj vieno pastovaus tikslinio žaidimo laiko kiekvienas žaidimas gali veikti, kol jo kaina už valandą pasieks tikslą (Nustatymai › Tikslas). Numatytasis tikslas 0,00 €: žaidimas veikia, kol kaina ÷ valandos suapvalinama iki 0,00 € (mažiau kaip 0,005 €), pvz., 0,49 € → 98 val., 1,79 € → 358 val. Nebūtina viršutinė riba neleidžia brangiems žaidimams prašyti tūkstančių valandų. Nemokami žaidimai ir žaidimai be kainos praleidžiami.
- **Keturi kainų šaltiniai:** įprasta Steam kaina (numatytoji), dabartinė kaina su nuolaida, visų laikų mažiausia Steam kaina (IsThereAnyDeal, reikia jūsų nemokamo rakto; be jo naudojama įprasta kaina) arba tik jūsų savos kainos. Parduotuvės kainos ateina be API rakto ir dieną laikomos faile `prices_cache.json`.
- **Savos kainos:** dešiniuoju mygtuku spustelėkite žaidimą › *Nustatyti savo kainą* arba importuokite CSV (`AppID;price` arba `name;price`). Sava kaina visada laimi ir saugoma faile `own_prices.json`, bendrame abiem programoms. Apžvalga rodo kiekvieno žaidimo savą tikslą (pvz., 12,3 / 98).
- **Testai:** 8 nauji testai (`test_price_target.py`), 384 iš viso.

## [0.8.2] – 2026-12-19

### Saugumas – Sertifikatai iš patikrintų bibliotekų
- **Nebėra savos kriptografijos:** valdymo telefonu raktą ir sertifikatą dabar sukuria paketas `cryptography` (OpenSSL), o ne mūsų pačių kreivių matematika.
- **Jums niekas nesikeičia:** tie patys failai, susieti telefonai veikia toliau, piršto atspaudas pasikeičia tik tada, kai ir taip reikia naujo sertifikato.
- **Paleidžiant iš pirminio kodo:** `start.bat` / `start.sh` patys įdiegia `cryptography`, jei jo trūksta; be jo valdymas telefonu veikia nešifruotas ir žurnale tai pasako.
- **Testai:** sertifikatų testai perrašyti (patikrinti su OpenSSL), 376 iš viso.

## [0.8.1] – 2026-12-19

### Pakeista – Protingesni likusio laiko įverčiai
- **Nemokami paketai etapais:** įvertis dabar atvirą sąrašą padalija į tikėtinus paėmimus ir greitus praleidimus (išmokta iš jūsų eigų) ir pradeda nuo tikrosios Steam ribos – maždaug 30 licencijų per 90 minučių (≈ 20 per valandą), o ne nuo programos skaitiklio nustatymo. Paskui pereina prie jūsų išmatuoto greičio; paskutinės dienos sveria daugiau už senas.
- **Dienos ritmas:** programa išmoksta, kuriomis valandomis ji iš tikrųjų veikia. Pabaiga dabar yra tikra kalendoriaus data, o ne „jei kompiuteris niekada nemiegos“.
- **Paaiškinama užvedus pelę:** užveskite ant likusio laiko kortelės ir pamatysite kiekvieną etapą: atvirus paketus, tikėtinus paėmimus bei praleidimus, išmatuotą greitį, gryną veikimo laiką, jūsų ritmą ir tikrovišką intervalą (nuo – iki).
- **Žaidimo laikas ir pasiekimai:** kol veikia nemokami paketai, kortelė rodo ir kiek užtruks kartu su dar ateinančiais žaidimais. Pasiekimai iš baigtų žaidimų išmoksta paleidimo laiką ir sekundes vienam pasiekimui (mažytis tiesinis modelis – vienas dirbtinis neuronas).
- **Bendras mokymosi failas:** abi programos dabar skaito ir rašo tą patį `eta_stats.json` (2 versija) ir palieka viena kitos duomenis.
- **Testai:** 5 nauji testai, 376 iš viso.

## [0.8.0] – 2026-12-19

### Pridėta – Nebūtinas bibliotekos tvarkymas, protingesnis nemokamų licencijų valymas
- **Tvarkyti kolekcijas (nebūtina):** naujas nustatymų mygtukas sudaro papildomas Steam kolekcijas pagal jūsų pažymėtas taisykles: pagrindinį parduotuvės žanrą, žaidimo laiką (niekada / mažiau kaip 1 val. / 1–10 val. / daugiau kaip 10 val.), įdiegta šiame kompiuteryje, nemokamos licencijos ar programos ir 100 % pasiekimų. Savaime nevyksta niekas. Jūsų pačių kolekcijos ir tvarka niekada neliečiamos: programa rašo ir šalina tik pačios sukurtas kolekcijas (pažymėtas pavadinimo priešdėliu). Steam turi būti uždaryta, prieš kiekvieną rašymą padaroma kopija, o *Atkurti atsarginę kopiją* ją grąžina.
- **Nemokamų licencijų valymas žino, kas yra paketas:** naujas stulpelis *Rūšis* (žaidimas, demonstracinė versija, DLC, programinė įranga, kita) ir stulpelis *Pasiekimai*, perskaityti iš Steam parduotuvės ir laikomi podėlyje 30 dienų, bei rūšies filtras, pvz., tik *Demonstracinė versija*.
- **Žaidimai su pasiekimais apsaugoti:** *saugoti žaidimus su pasiekimais* iš pradžių įjungta. Tokios licencijos pilkos, jų negalima pasirinkti ir jos į šalinimą nepatenka, todėl nemokami žaidimai su pasiekimais lieka, o demonstracinės versijos gali iškeliauti.
- **Testai:** 12 nauji testai (`test_collections_tidy.py, test_license_cleanup.py`), 371 iš viso.

## [0.7.9] – 2026-12-19

### Pataisyta – Rodyta per daug veikiančių žaidimų valandų
- **Veikiančių žaidimų valandos:** kol žaidimas buvo idlinamas, apžvalga prie Steam skaičiaus pridėdavo visą eigos laiką. Bet biblioteka atnaujinama kas kelias minutes, ir Steam skaičiuje dalis eigos jau yra – taigi eiga būdavo suskaičiuota dukart. Žaidimas rodydavo, pvz., 30,8 / 26 val., nors iš tikrųjų turėjo 25,9 val., ir atrodydavo, kad sustojimas ties tikslu neveikia. Pats sustojimas visada buvo teisingas (kiekvienas žaidimas veikia tik iki tikslo + 6 min). Dabar sąrašas rodo *valandos pradžioje + veikimo laikas* (Steam skaičius laimi tik tada, kai yra didesnis).
- **Testai:** 3 nauji testai (`test_live_hours.py`), 348 iš viso.

## [0.7.8] – 2026-12-19

### Pridėta – Išsaugojimų tvarkyklė
- **Išsaugojimai:** naujas nustatymų mygtukas išvardija kiekvieną žaidimą, kurio Steam Cloud išsaugojimai yra šiame kompiuteryje (failai, dydis, paskutinis pakeitimas). Nukopijuokite pasirinktus arba visus žaidimus kaip ZIP failus į pasirinktą kopijų aplanką, laikykite po N naujausių kiekvienam žaidimui ir grąžinkite bet kurią kopiją. Norėdami išsaugojimus perkelti į kitą kompiuterį, nukopijuokite kopijų aplanką, pasirinkite jį ten ir grąžinkite. Abi programos naudoja tą patį ZIP formatą.
- **Saugus grąžinimas:** prieš kiekvieną grąžinimą pirma nukopijuojami dabartiniai failai (šios saugos kopijos niekada neišvalomos), kopijoje nesantys failai neliečiami, nesaugūs keliai ZIP viduje atmetami, o programa įspėja, jei Steam dar veikia.
- **Pataisyta:** mygtukas *Atidaryti* šalia duomenų aplanko nuo v0.7.6 rodė disko vietos mygtuko tekstą.
- **Testai:** 12 nauji testai (`test_savegames.py`), 345 iš viso.

## [0.7.7] – 2026-12-19

### Saugumas – Šifruotas valdymas telefonu
- **HTTPS su paties kompiuterio sertifikatu:** valdymas telefonu dabar veikia šifruotai (TLS). Per pirmą paleidimą programa sukuria savo sertifikatą; abi programos juo dalijasi (`remote_tls_cert.pem` šalia `config.json`).
- **Prisegimas:** QR kode yra sertifikato piršto atspaudas. Telefono programėlė priima tik tą sertifikatą, todėl niekas tame pačiame Wi-Fi negali klausytis ar apsimesti jūsų kompiuteriu. Piršto atspaudą rodo *Nustatymai → Valdymas telefonu*.
- **Naujas sertifikatas – renkatės jūs:** *niekada*, *kaskart paleidus programą* (numatyta) arba *kas X dienų ar savaičių*. Susieti telefonai naująjį perima patys, tai saugo paslaptis iš QR kodo – iš naujo nuskaityti nereikia.
- **Naršyklė:** valdymas žiniatinklyje prie kiekvieno sertifikato vieną kartą parodo įspėjimą (jis savadarbis, ne iš įstaigos); taip ir turi būti. Šifravimą galima išjungti.
- **Testai:** 11 nauji testai, 344 iš viso.

## [0.7.6] – 2026-12-19

### Pridėta – Disko vieta ir diegimai
- **Disko vieta ir diegimai:** naujas nustatymų mygtukas atidaro langą su kiekvienu Steam bibliotekos aplanku (laisva vieta ir užpildymo juosta), kiekvienu įdiegtu žaidimu pagal dydį su paskutinio žaidimo data, mygtukais *Atidaryti aplanką* ir *Išdiegti programoje Steam* (išdiegia pati Steam).
- **Likučiai:** nebeįdiegtų žaidimų šešėliuoklių podėlis ir Workshop failai, taip pat palikti siuntimai ir laikinieji aplankai su jų dydžiais. Pasirinkti likučiai keliauja tik į šiukšlinę (Windows, macOS, Linux) – niekada netrinami visam laikui ir niekada neliečiamas žaidimo aplankas.
- **Testai:** 7 nauji testai (`test_storage.py`), 333 iš viso.

## [0.7.5] – 2026-12-19

### Pridėta – Norų sąrašas ir nuolaidų įspėjimas
- **Norų sąrašas:** naujas mygtukas *Norų sąrašas …* kortelėje „Nemokami paketai“ rodo jūsų Steam norų sąrašą su šiandienos kainomis, nuolaidomis ir kiekvieno išpardavimo pabaiga – didžiausia nuolaida pirma. Dvigubas spustelėjimas atidaro parduotuvės puslapį.
- **Nuolaidų įspėjimas:** nustatykite mažiausią nuolaidą (numatyta 50 %) ir (arba) kainos ribą ir kaip dažnai tikrinti (valandomis, 0 = išjungta). Nauji pasiūlymai į žurnalą įrašomi po vieną kartą kiekvienai kainai; pasibaigus išpardavimui žaidimas pamirštamas, todėl apie kitą vėl pranešama (`wishlist_alerts.json`). Veikia be nemokamų paketų prisijungimo – norų sąrašas turi būti viešas arba įrašytas Web API raktas.
- **Testai:** 8 nauji testai (`test_wishlist.py`), 326 iš viso.

## [0.7.4] – 2026-12-19

### Pridėta – Panaudokite daug Steam raktų iš karto
- **Panaudoti raktus:** naujas mygtukas *Panaudoti raktus …* kortelėje „Nemokami paketai“ atidaro langą. Įklijuokite bet kokį tekstą (laišką, rinkinio puslapį, sąrašą) – programa jame randa kiekvieną Steam raktą ir panaudoja juos jūsų paskyroje vieną po kito, kas kelias sekundes, su nemokamų paketų prisijungimu.
- Prie kiekvieno rakto rodomas rezultatas (panaudotas, jau turite, netinkamas, jau išnaudotas, trūksta pagrindinio žaidimo, neprieinamas regione …). Pasiekus Steam valandos ribą programa sustoja, o likę lieka *laukia*. Istorijos failas `keys_redeemed.json` raktus laiko tik sutrumpintus (`ABCDE-*****-*****`).
- **Testai:** 8 nauji testai (`test_key_redeem.py`), 318 iš viso.

## [0.7.3] – 2026-12-19

### Pridėta – Pačios Steam steamclient64.dll
- **Pačios Steam biblioteka:** be žaidimo `steam_api64.dll`, programa dabar gali kalbėtis su Steam per pačios Steam programos `steamclient64.dll` (kaip Steam Achievement Manager). Ji visada atitinka jūsų Steam versiją ir jai nereikia nė vieno įdiegto žaidimo.
- *Automatiškai* (numatyta) ir toliau naudoja žaidimo `steam_api64.dll` ir prie Steam bibliotekos pereina tik tada, kai jokios neranda. *Visada pačios Steam* (nustatymuose) ją naudoja kaskart.
- **Testai:** 8 nauji testai (`test_steamclient.py`), 310 iš viso.

## [0.7.2] – 2026-12-19

### Pridėta – Pauzė, kol žaidžiate patys
- **Pauzė, kol žaidžiate patys:** kas 10 sekundžių programa pasižiūri, kurios Steam programos veikia (Windows registras, Linux registry.vdf). Kai veikia ne šios programos paleistas žaidimas, žaidimo laikas, pasiekimai ir kortelių rinkimas sustoja – jų žaidimai baigiasi, o nutraukti grįžta į eilės priekį su jau praėjusiu laiku.
- Kai jūsų žaidimas uždarytas maždaug 20 sekundžių, viskas tęsiasi savaime. Nuolat veikiantys įrankiai (Wallpaper Engine, SteamVR, pagalbiniai paketai, Linux vykdymo aplinkos) neskaičiuojami; kitus AppID pridėkite prie *Nelaikoma žaidimu*. Iš pradžių įjungta, galima išjungti nustatymuose.
- **Testai:** 8 nauji testai (`test_play_detect.py`), 302 iš viso.

## [0.7.1] – 2026-12-19

### Pridėta – Rinkite kolekcines korteles
- **Rinkite kolekcines korteles:** naujas mygtukas *Kolekcinės kortelės* žaidimo laiko rodinyje perskaito jūsų ženkliukų puslapį svetainėje steamcommunity.com (su prisijungimu iš kortelės „Nemokami paketai“) ir išvardija kiekvieną žaidimą, kuriame dar liko kortelių, pradedant nuo turinčių mažiausiai.
- *Pradėti rinkti* vienu metu idlina iki N šių žaidimų (numatyta 4), kas kelias minutes (numatyta 20) vėl pasižiūri į ženkliukų puslapį, sustabdo žaidimus, kurių kortelės surinktos, ir paleidžia kitus, kol kortelių nebelieka. Išimtys praleidžiamos; rinkimas su kitais režimais dalijasi Steam 32 žaidimų riba.
- **Testai:** 10 nauji testai (`test_card_farming.py`), 294 iš viso.

## [0.7.0] – 2026-12-19

### Pridėta – Tvarkykite nemokamas licencijas
- **Tvarkykite nemokamas licencijas:** naujas mygtukas *Tvarkyti nemokamas licencijas …* kortelėje „Nemokami paketai“ išvardija jūsų Steam paskyros nemokamas licencijas, kurias Steam leidžia pašalinti – tą patį sąrašą kaip Steam › Paskyra › Licencijos – su paieška ir filtru *tik paimtos šios programos*.
- Pasirinkite eilutes, patvirtinkite, ir jos pašalinamos po vieną su trumpa pauze. Savaime niekas nešalinama. Pašalintų paketų nebeima nei nemokamų paketų eiga, nei sargas; susigrąžinti galima tik tol, kol paketas nemokamas.
- **Testai:** 6 nauji testai (`test_license_cleanup.py`), 289 iš viso.

## [0.6.9] – 2026-12-19

### Pridėta – Riboto laiko dovanų sargas
- **Sargas:** nauja eilutė kortelėje „Nemokami paketai“ kas kelias valandas (kiek – pasirenkate jūs, 0 = išjungta) klausia Steam parduotuvės, kurie mokami žaidimai dabar nukainoti 100 % – pasilikti nemokamai – ir naujus paima savaime, kol programa atidaryta. Nemokami žaisti žaidimai praleidžiami.
- Jis laikosi jūsų aktyvinimų ribos, praleidžia, ką jau turite, paėmėte ar praleidote, ir tik praneša apie radinius, kai automatinis ėmimas išjungtas arba nesate prisijungę. *Tikrinti dabar* paleidžia iškart; eilutė rodo kitą ir paskutinę patikrą. Iš pradžių išjungta; abi programos dalijasi failu free_watch.json.
- **Testai:** 7 nauji testai (`test_free_watch.py`), 283 iš viso.

## [0.6.8] – 2026-12-19

### Pridėta – Natūralus pasiekimų atrakinimas
- **Atrakinti natūraliai:** naujas nustatymų jungiklis pirma atrakina dažniausius pasiekimus – surikiuotus pagal tai, kiek žaidėjų visame pasaulyje juos turi – todėl jūsų profilis pildosi taip, kaip tikro žaidėjo, o ne žaidimo vidine tvarka.
- **Atsitiktinės pauzės:** šalia *Tarpas* dabar yra laukelis *iki*. Kai jis didesnis už tarpą, kiekviena pauzė tarp dviejų pasiekimų yra atsitiktinio ilgio tarp jų (pvz., 5–30 minučių). Tai pasako peržiūra ir patvirtinimas. Abu iš pradžių išjungti; senasis elgesys lieka toks pat.
- **Testai:** 4 nauji testai (`test_natural_unlock.py`), 276 iš viso.

## [0.6.7] – 2026-12-19

### Pridėta – Kiekvieno žaidimo pasiekimų rodinys (atrakinkite arba užrakinkite po vieną)
- **Dešiniuoju mygtuku spustelėkite žaidimą → Rodyti pasiekimus:** langas išvardija kiekvieną to žaidimo pasiekimą su būsena, aprašymu, atrakinimo data ir kiek žaidėjų visame pasaulyje jį turi. Yra paieška ir filtras *Visi / Atrakinti / Užrakinti*. Tekstai ateina jūsų Steam programos kalba.
- **Atrakinkite arba vėl užrakinkite tiksliai tai, ką pasirinkote** – su patvirtinimu, Steam išsaugoma iškart. Vėl užrakinus (kaip Steam Achievement Manager) dingsta ir atrakinimo data. Apsaugoti 🔒 pasiekimai (juos keisti gali tik žaidimo serveris) praleidžiami. Automatinės eigos ir toliau pačios pasiekimų neužrakina.
- **Kaip tai veikia:** procesas turi du naujus režimus, `--list-achievements` ir `--unlock` / `--lock` su pasiekimų pavadinimais; kol skaito ar išsaugo, Steam kelias sekundes rodo žaidimą kaip veikiantį.
- **Testai:** 8 nauji testai (`test_achievement_view.py`), 272 iš viso.

## [0.6.6] – 2026-12-19

### Pridėta – Nemokami paketai: tik dovanojami, demonstracinės versijos tikrai išjungtos
- **Tik dovanojami (−100 %):** naujas filtras praleidžia visada nemokamus žaidimus (nemokamus žaisti) ir palieka tik riboto laiko dovanas – tas, kurios paimtos lieka jums visam laikui. Programa Steam parduotuvės paklausia prieš pat imdama (atsakymai savaitę laikomi faile `appdetails_cache.json`).
- **Demonstracinės versijos tikrai išjungtos:** išjungus *Demonstracinės versijos*, pro Steam paiešką prasmukusios dabar atpažįstamos pagal parduotuvės duomenis ir taip pat praleidžiamos. Abu filtrai paketus tik slepia ir niekada neįrašo kaip praleistų, todėl juos išjungus viskas grįžta.
- **Testai:** 5 nauji testai (`test_cost_filter.py`), 264 iš viso.

## [0.6.4] – 2026-12-19

### Saugumas – Steam prisijungimo slapukai Windows kredencialų tvarkytuvėje
- **Nebėra slapukų atviru tekstu:** sistemoje Windows du nemokamų paketų Steam slapukai (`sessionid`, `steamLoginSecure`) dabar gyvena Windows kredencialų tvarkytuvėje (*Valdymo skydas › Kredencialų tvarkytuvė › Windows kredencialai*, įrašas `SteamIdleAutomation/FreePackagesCookies`), užšifruoti jūsų Windows prisijungimu. `config.json` laiko tik tuščius laukelius, todėl nukopijuotas ar sinchronizuotas duomenų aplankas jūsų Steam prisijungimo nebeneša.
- **Perkeliama savaime:** senesnės versijos faile `config.json` palikti slapukai per kitą paleidimą perkeliami ten ir iš failo pašalinami. Abi programos įrašu dalijasi, todėl prisijungti užtenka vieną kartą. Išjungus slapukų išsaugojimą, įrašas ištrinamas. macOS ir Linux kol kas lieka prie senojo elgesio.
- **Testai:** 7 nauji testai (`test_credstore.py`), 259 iš viso.

## [0.6.3] – 2026-12-19

### Pridėta – Apsaugoti pasiekimai ir pinigų grąžinimo apsauga
- **Apsaugoti pasiekimai praleidžiami:** kai kuriuos pasiekimus gali suteikti tik paties žaidimo serveris (Steam Achievement Manager juos vadina *protected*). Programa juos perskaito iš vietinio Steam podėlio (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), nebebando jų atrakinti ir žaidimą laiko baigtu, kai lieka tik apsaugoti. Sąraše jie rodomi kaip `🔒 n`.
- **Pinigų grąžinimo apsauga:** Steam grąžina pinigus už žaidimą per 14 dienų nuo pirkimo, jei žaista mažiau kaip 2 valandas. Pirmą kartą pamatyti žaidimai dabar paliekami ramybėje, kol praeina 14 dienų arba pasiekiamos 2 valandos, todėl idlinimas niekada nesuvalgo jūsų grąžinimo termino. Programa įsimena, kada kiekvieną žaidimą pamatė pirmą kartą (`first_seen.json`, bendras abiem programoms); per patį pirmą paleidimą visi žaidimai laikomi senais, todėl niekas nesulaikoma. Nemokamos licencijos neskaičiuojamos, o žaidimą paleisti ranka galima ir toliau. Nustatymas: *Pinigų grąžinimo apsauga* (įjungta), dienas ir valandas galima keisti.
- **Testai:** 8 nauji testai (`test_refund_protected.py`), 252 iš viso.

## [0.6.2] – 2026-12-19

### Pridėta – Nemokami paketai: patikros prieš imant
- **Turimi žaidimai tiesiai iš jūsų Steam paskyros:** viena užklausa Steam (`/dynamicstore/userdata`) išvardija kiekvieną turimą programą ir paketą, taip pat jūsų norų bei ignoruojamų sąrašus. Jau turimi paketai nebebandomi. Nustatymas: *Turimi iš Steam paskyros* (įjungta).
- **Patikrinimas iš anksto:** prieš imdama programa paklausia Steam parduotuvės, ar paketas nėra DLC arba garso takelis, kurio pagrindinio žaidimo neturite, ir ar jūsų paskyrai yra parduotuvės puslapis (regiono ribojimas, pašalinta). Tokie iškart praleidžiami ir įrašomi su priežastimi, todėl nekainuoja nė vieno iš maždaug 30 aktyvinimų per 90 minučių. Atsakymai laikomi savaitę (`appdetails_cache.json`). Nustatymas: *Patikrinimas iš anksto* (įjungta).
- **Nauji filtrai:** *Praleisti ignoruojamus žaidimus* (įjungta) ir *Tik norų sąrašas* (išjungta). Jie paketus tik slepia ir neįrašo kaip praleistų, todėl juos išjungus viskas grįžta.
- **Testai:** 9 nauji testai (`test_store_userdata.py`), 244 iš viso.

## [0.6.1] – 2026-12-19

### Pridėta – Nešiojamos versijos sistemoms Linux ir macOS
- **Linux AppImage:** kiekviename leidime dabar yra `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` ir `…-linux-arm64-Portable.AppImage` – vienas failas, `chmod +x`, dvigubas spustelėjimas. Niekas neįdiegiama; `.tar.gz` ir `.deb` lieka kaip anksčiau.
- **macOS Portable ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` turi tą pačią ad hoc pasirašytą `SteamIdleAutomation.app` kaip `.dmg` ir trumpą raštelį apie pirmą paleidimą. Išskleiskite, laikykite kur norite, paleiskite (pirmą kartą: dešinysis mygtukas → *Open*).
- **Duomenų aplankas šalia AppImage:** AppImage veikia iš laikinojo aplanko, kuris kaskart paleidus keičiasi. Dabar programa savo aplanku laiko tą, kuriame yra `.AppImage` failas, todėl *Duomenų aplankas → Šalia programos* ir šalia padėtas `libsteam_api.so` veikia.
- **Tikrinama kiekviename pull request:** nauja patikra sudaro ir trumpai išbando AppImage (x86_64 + ARM64) bei macOS ZIP. 4 nauji testai (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Pataisyta – Nemokami paketai: tikroji Steam riba ir aiškūs klaidų pranešimai
- **Nebėra prisijungimo rato:** HTTP 403 iš Steam dabar reiškia *šis paketas jūsų paskyrai užblokuotas* (regiono ribojimas arba nebeteikiamas), o ne *atsijungta*. Anksčiau vienas toks paketas (pvz., SubID 105502) priversdavo programą prisijungimą atnaujinti tūkstančius kartų. Be to, avarinis stabdys sustabdo eigą po 3 seanso atnaujinimų per 10 minučių.
- **Tikroji Steam riba:** maždaug 30 nemokamų licencijų per 90 minučių, o ne 50 per valandą. Programa skaičiuoja savo aktyvinimus (bendrai abiejose programose) ir pati sustoja dar prieš Steam atsisakant. Nustatymai: *Steam riba: daugiausia aktyvinimų* ir *per (min)*, 0 = išjungta, laisvai keičiama. Nauji diegimai prasideda nuo 30 / 90; esami laikosi 50 / 60, kol pakeisite.
- **Visi 84 Steam rezultatų kodai:** kiekvienas atsakymas pirma skirstomas pagal numerį (turima, riba, trūksta pagrindinio žaidimo, neprieinama, laikina, paskyra), o pastabų stulpelis rodo Steam pranešimą programos kalba – pažodžiui, kai Steam atsiunčia klaidos puslapį. Paketai, kuriems reikia pagrindinio žaidimo arba kurie ribojami regione, iškart praleidžiami, o ne kartojami.
- **Mažesnis žurnalas:** viršijęs 10 MB žurnalo failas pervadinamas į `.1` (laikomi ne daugiau kaip 3 seni failai).
- **Jūsų pačių žurnalo ribos (žurnalo kortelė):** dalykite žurnalą ties bet kokiu dydžiu arba niekada, laikykite kiek norite senų dalių (0 = visas, seniausia dingsta pirma). Užuomina paaiškina, kad nedalijant niekas savaime neištrinama ir vietą atlaisvina tik „Išvalyti failą“. „Išvalyti failą“ dabar pašalina ir senas dalis; žurnalo lygis persikėlė iš nustatymų į žurnalo kortelę.
- **Testai:** 21 nauji testai (`test_claim_limits.py`), 231 iš viso.

## [0.5.9] – 2026-12-18

### Pridėta – paieškos laukelis kiekviename stulpelyje
- **Paieška stulpelyje:** kiekviena lentelė dabar turi paieškos laukelių eilę prie pat stulpelių antraščių – rašykite į *Pavadinimas*, *AppID*, *Žaidimo laikas*, *Būsena* …, ir liks tik atitinkančios eilutės. Keli laukeliai veikia kartu.
- **Maža paieškos kalba:** paprastas tekstas (didžiosios raidės ir žodžių tvarka nesvarbios), `!demo` slepia atitikmenis, `>20`, `<5`, `>=`, `<=`, `=` ir `5..10` lygina pirmą langelio skaičių (valandos, %, pasiekimai), `a | b` randa bet kurį. *Esc* laukelį ištuština; aktyvūs laukeliai paryškinti.
- **Kur:** bibliotekos lentelėje (⏱ Žaidimo laikas / 🏆 Pasiekimai) ir lentelėje 🎁 Nemokami paketai. Veikiantys žaidimai atsinaujina ir nustačius filtrą; stulpelis *#* rodo vietą visame sąraše.
- **Testai:** 10 nauji testai (`test_column_filter.py`), 209 iš viso.

## [0.5.8] – 2026-12-18

### Pridėta – Bendras Setup sistemai Windows
- **Vienas Setup abiem programoms:** naujasis `SteamIdleAutomation-v…-Combo-Setup.exe` vienu ypu įdiegia Python/Tkinter ir Flutter/Dart. Kiekviena programa ir toliau gauna savo pavadinimą, aplanką, meniu „Pradėti“ įrašą, šalinimo programą ir naujinimų patikrą – bendras Setup tik tyliai vieną po kito paleidžia du įprastus.
- **Jis ir naujina:** paleistas dar kartą jis atnaujina jau įdiegtas programas esamame aplanke ir tiems patiems naudotojams. Puslapis *Paruošta* rodo, kas vyks, pvz., *naujinimas 0.5.7 → 0.5.8* arba *naujas diegimas*.
- **Pasirinkite:** pažymėtos abi; nuimkite žymėjimą nuo tos, kurios nenorite. Darbalaukio piktogramos ir *Paleisti įdiegus* nebūtini.
- **Kiekvienas Setup ir naujina:** Python/Tkinter ir Flutter/Dart Setup dabar pastebi esamą diegimą ir klausia tik to, ko reikia – licencijos, aplanko, meniu „Pradėti“ ar užduočių puslapių nebėra. Jie palieka aplanką, nuorodas ir diegimo būdą, uždaro veikiančią programą ir prieš atnaujindami vietoje parodo *naujinimas 0.5.7 → 0.5.8*. Nustatymai ir pažanga lieka.
- **Tikrinama kiekviename pull request:** Windows testas sudaro bendrą Setup iš pakaitinių, paleidžia jį du kartus (diegimas, naujinimas) ir patikrina, ar yra dvi atskiros programos dviejuose aplankuose.

## [0.5.7] – 2026-12-18

### Pridėta – Valdymas telefonu
- **Valdykite telefonu:** *Nustatymai → Valdymas telefonu*. Įjunkite, nuskaitykite QR kodą, ir telefono naršyklė parodys apžvalgą: pažangą, likusį laiką, veikiančius žaidimus ir ⏱ Žaidimo laikas, 🏆 Pasiekimai bei 🎁 Nemokami paketai paleidimą ar sustabdymą.
- **Kaip programėlė pradžios ekrane:** iPhone *Share → Add to Home Screen*, Android *Install app*. Tamsi Steam išvaizda, anglų ir vokiečių kalbos.
- **Sąrašai ir atskiri žaidimai:** žaidimo laikas, pasiekimai ir nemokami paketai su paieška bei filtrais; paleiskite ar sustabdykite vieną žaidimą bakstelėdami; keiskite vienu metu veikiančių žaidimų skaičių; skaitykite žurnalą.
- **Pranešimai:** eiga pradėta, baigta ar sustabdyta, žaidimas pasiekė tikslą, pridėti paketai.
- **Saugu:** iš pradžių išjungta. Kiekvienai užklausai reikia 8 ženklų susiejimo kodo; 10 neteisingų kodų tą adresą užrakina minutei; *Naujas kodas* atjungia kiekvieną telefoną. Pasiekimai pradedami tik patvirtinus telefone. Ne namuose: Tailscale.
- **Vienas valdymas abiem programoms:** Python/Tkinter ir Flutter/Dart pateikia tą patį puslapį ir tą pačią API.
- **Paruošta tikrai programėlei:** aprašyta API su versijomis (`docs/REMOTE_API.md`), galimybių sąrašas, įvykių srautas tiesioginiams pranešimams ir programėlei suprantamas QR formatas.
- **Testai:** 13 nauji testai (`test_remote_server.py`), 191 iš viso.

## [0.5.6] – 2026-12-18

### Pataisyta – Vienas sąrašas paleidimo tvarka ir būsenos kortelės pasiekimams
- **Pradžioje nebėra paslėptų žaidimų:** esant tiksliniam žaidimo laikui, kas baigta, sprendžia tik tikrosios Steam valandos. Ankstesnės eigos faile `done.json` išvardyti žaidimai rodėsi kaip atviri, bet pradedant būdavo tyliai praleidžiami (pavyzdžiui, 30 žaidimų su 25,x iš 26 val.).
- **Vienas sąrašas iš viršaus į apačią:** dalyje ⏱ Žaidimo laikas veikiantys, laukiantys ir atviri žaidimai yra viename sąraše pasirinkta tvarka. Veikiantis žaidimas nebešoka į bloką viršuje; jis yra ten, kur jį pastato valandos, ir kyla tiesiogiai.
- **Pasiekimų kortelės:** *Visi / Atviri / Baigti / Patikrinti – apsaugoti / Praleisti* virš lentelės, kaip nemokamų paketų kortelės. Jos pakeičia atskirą langą *Rodyti sąrašą*.
- **Nemokami paketai:** nuoroda *Praleisti* atidaro kortelę *Praleisti*, o ne atskirą langą; *Bandyti atmestus iš naujo* yra šalia kortelių.
- **Testai:** 178 iš viso.

## [0.5.5] – 2026-12-18

### Pridėta ir pataisyta – Žaidimo laiko tvarka ir patikimas sustojimas ties tikslu
- **⏱ Žaidimo laikas tvarka:** naujas laukelis *Tvarka* virš lentelės: *pirmiausia tie, kuriems liko mažiausia* (numatyta – arčiausiai tikslo esantys žaidimai pradedami pirmi), *pirmiausia tie, kuriems liko daugiausia*, *pavadinimas A → Z / Z → A* ir *atsitiktinai* (su *Permaišyti*). Lentelė ir paleidimo eilė rikiuojamos vienodai, o pasirinkimas saugomas kaip `playtime_order`.
- **Laukiantys žaidimai rodomi tikra paleidimo tvarka:** lentelė juos išvardydavo pagal pavadinimą, todėl kiti žaidimai atrodydavo atsitiktiniai. Dabar kitas paleidžiamas žaidimas visada yra viršuje.
- **Nauji žaidimai laikosi tvarkos:** automatinio atnaujinimo rasti žaidimai įsiterpia į pasirinktą tvarką, o ne pridedami gale.
- **Niekada už tikslo:** laukiantys žaidimai kaskart atnaujinus gauna šviežią žaidimo laiką, todėl kitur žaistas žaidimas nebepaleidžiamas su senu, per ilgu likusiu laiku. Tikslą jau pasiekę žaidimai išmetami ir niekada nepaleidžiami.
- **Testai:** 12 nauji testai (`test_playtime_order.py`), 175 iš viso.

## [0.5.4] – 2026-12-18

### Pataisyta – vėl randama visa biblioteka (1 500+ pavadinimų vietoj ~600)
- **Naujas Steam podėlio formatas:** naujos Steam programos vietinį programų sąrašą laiko nebe viename faile (`appcache/appinfo.vdf`), o 256 mažuose failuose (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Programa šio formato nežinojo, vietinių pavadinimų nerasdavo ir rodydavo tik tai, ką grąžina Steam Web API (apie 600 turimų ir žaistų žaidimų). Nemokamos licencijos, nežaisti nemokami žaisti žaidimai, įrankiai ir programinė įranga iš vietinės Steam programos grįžo.
- Senesnės Steam programos su vienu failu veikia toliau.
- **Testai:** 2 nauji testai, 163 iš viso.

## [0.5.3] – 2026-12-18

### Pridėta – atskira programa su savo pavadinimu, pakeitimų sąrašu ir naujinimų patikra
- **Visur aiškus pavadinimas:** lango antraštėje, Windows *Apps & Features*, meniu „Pradėti“ ir darbalaukio nuorodoje dabar rašoma *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Senos nuorodos pavadinimu *(Python)* naujinant pakeičiamos.
- **Savas pakeitimų sąrašas:** šis failas. Flutter/Dart programa turi savo (`CHANGELOG-Flutter.md`).
- **Naujinimų patikra:** paleidžiama programa pasižiūri, ar yra naujesnis leidimas, ir rodo tik šios programos pakeitimus. *Atnaujinti dabar* parsiunčia ir paleidžia jos pačios Setup; nešiojamos kopijos atidaro atsisiuntimo puslapį. Nustatymai: *Paleidžiant ieškoti naujesnės versijos* ir *Ieškoti naujinimų dabar*.
- **Nauji failų pavadinimai:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testai:** 7 nauji testai (`test_updater.py`), 161 iš viso.

## [0.5.2] – 2026-12-16

### Pataisyta – tvarkingi Windows paketai, tikri pasiekimų skaičiai ir teisingas versijos numeris
- **Python ir Flutter nebeperrašo viena kitos:** abi Windows diegyklės naudojo tą patį AppId, aplanką ir nuorodos pavadinimą, todėl įdiegus vieną būdavo pakeičiama kita, o nuoroda galėjo paleisti ne tą programą. Python variantas dabar turi savo AppId, aplanką ir nuorodą *Steam Idle Automation (Python)*; Flutter variantas diegiamas kaip *Steam Idle Automation (Flutter)* ir iš savo aplanko pašalina senus Python likučius.
- **Aiškūs failų pavadinimai:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` ir `…-Python-Portable.exe`.
- **Pasiekimų skaičiai įkeliami visai bibliotekai:** Flutter programa klausė Steam po vieną kartą kiekvienam žaidimui (apie 1 800 užklausų iš karto); daugumą Steam pristabdydavo, ir tie žaidimai likdavo *atviri (?)*. Dabar ji prašo 100 žaidimų per užklausą, kaip Python programa, pristabdytas užklausas kartoja vis didesniais tarpais, o žaidimus be pasiekimų (skirtuosius serverius, įrankius) atpažįsta.
- **Visur teisinga versija:** lango antraštė ir šoninė juosta rodė pastovų *v2.2* / *v2.3*; dabar versija ateina iš vienos konstantos.
- **Testai:** 2 nauji Flutter testai (`ach_counts_test.dart`), 43 iš viso.

## [0.5.0] – 2026-12-15

### Pridėta – Python programa: sąrašo tvarka, būsenos kortelės ir spustelimos plytelės nemokamiems paketams
- **Sąrašo tvarka** su tais pačiais 8 pasirinkimais kaip Flutter programoje: pasiekimai (daugiausia/mažiausia pirma), pavadinimas A–Z / Z–A, AppID (naujausi/seniausi pirma), būsena ir atsitiktinai. Ji tik perrikiuoja tai, kas jau įkelta – be naujo parduotuvės skenavimo.
- **Būsenos kortelės** virš nemokamų paketų lentelės: *Visi*, *Atviri*, *Pridėti* ir *Praleisti*, kiekviena su savo skaičiumi.
- **Spustelimos plytelės:** *Atitikmenys* rodo viską, *Pridėta* šoka prie pridėtų, *Liko laiko* – prie atvirų.
- **Atskira parduotuvės skenavimo tvarka** (atitikimas, naujausi, geriausiai įvertinti) saugoma kaip `free_store_sort_by`. Seni nustatymai persikelia savaime, todėl abi programos `free_sort_by` dabar supranta vienodai (sąrašo tvarka).
- **Išsaugant lieka kitos programos nustatymai:** Python programa, išsaugodama `config.json`, nebeišmeta raktų, kuriuos žino tik Flutter programa.
- **Testai:** 8 nauji testai (`test_free_view.py`), 154 Python testų iš viso.

## [0.4.1] – 2026-12-14

### Pataisyta
- **Uždarant išdidintą langą spustelėjimas pataiko kiaurai Windows 10/11 HiDPI ir kelių monitorių sistemose (`src/steam_idle/app.py`):**
  - Prieš sukuriant `tk.Tk()` įjungtas tikras Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` su atsarginiu variantu), o lango matmenys ir lentelių eilučių aukštis tvarkingai pritaikomi per `get_ui_scale()`. Taip dingsta Windows 10/11 skirtingų DPI neatitikimas, dėl kurio spustelėjus išdidinto lango **X** viršuje dešinėje spustelėjimas galėjo pereiti kiaurai ir uždaryti už jo esantį išdidintą langą (pvz., naršyklę); be to, sąsaja 4K/HiDPI ekranuose tampa ryški.
  - Pridėta apsauga nuo pakartotinio įėjimo (`_closing`) ir 50 ms atidėtas `root.destroy()` funkcijoje `on_close()`, kad Windows `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` įvykių ratą visada užbaigtų mūsų lange prieš jį paslėpdama.

## [0.4.0] – 2026-12-14

### Pridėta ir patobulinta
- **Nemokami paketai → žaidimo laikas ir pasiekimai tikruoju laiku (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Kiekvienas **🎁 Nemokami paketai** gijos sėkmingai paimtas paketas – iš nenutrūkstamos eigos, ankstyvo pauzės pabaigos bandymo ar dešiniuoju mygtuku paimto vieno paketo – dabar **iškart, tikruoju laiku (0 ms)** patenka tiesiai į `self.games` ir į abi apžvalgos lenteles, **⏱ Žaidimo laikas** bei **🏆 Pasiekimai**, skaitiklius ir likusio laiko įverčius (net kai žaidimo laikas ir pasiekimai neveikia, nelaukiant įkėlimo iš naujo ar Steam Web API podėlio).
  - Veikiantys **⏱ Žaidimo laikas** ir **🏆 Pasiekimai** planuotojai ką tik paimtą žaidimą gauna tiesiai į savo eiles (laikydamiesi pasirinktos pasiekimų tvarkos); planuotojai, esantys **⏸ Budėjimas** būsenoje, savaime pabunda po trumpo 2,5 s tarpo, kad vietinė Steam programa naują licenciją užregistruotų dar prieš `SteamAPI_Init`.
  - `_merge_live_library()` ką tik gautus žaidimus išlaiko, kol vėluoja Steam Web API atsakymai, todėl ką tik paimtas žaidimas niekada nedingsta, o importavus vien SubID, fone savaime suplanuojamas bibliotekos suderinimas.

## [0.3.9] – 2026-12-14

### Pridėta ir patobulinta
- **Tamsi Windows 10/11 antraštės juosta, liekanti tamsi ir langui netekus dėmesio (`src/steam_idle/app.py`):**
  - Pagrindiniam langui ir kiekvienam dialogui (`tk.Toplevel`) pritaikyti tikri Windows DWM požymiai (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`), todėl nebėra ryškiai baltos viršutinės juostos, kai langas netenka dėmesio.
- **Tvarkingas pasirinkimas išskleidžiamuosiuose sąrašuose be įstrigusio mėlyno žymėjimo (`src/steam_idle/app.py`):**
  - `TCombobox` `selectbackground` / `selectforeground` suderinti su tamsiu laukelio dizainu, o teksto žymėjimas po `<<ComboboxSelected>>` savaime panaikinamas kiekviename išskleidžiamajame sąraše (pasiekimų tvarka, nemokamų paketų rikiavimas, nustatymai, derinimo lygis ir kt.).
- **Vieno įrašo paleidimas ir paėmimas dešiniuoju mygtuku visuose 3 režimuose (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Žaidimo laikas:** dešiniuoju mygtuku spustelėkite bet kurį žaidimą → **▶ Idlinti šį žaidimą dabar** (pradeda vieno žaidimo eigą arba per `enqueue_games(..., front=True)` iškelia jį į patį veikiančios eilės priekį).
  - **🏆 Pasiekimai:** dešiniuoju mygtuku spustelėkite bet kurį žaidimą → **🏆 Atrakinti šio žaidimo pasiekimus dabar** (pradeda iškart arba iškelia į veikiančios pasiekimų eilės priekį).
  - **🎁 Nemokami paketai:** dešiniuoju mygtuku spustelėkite bet kurį paketą → **➕ Paimti šį paketą dabar** (jei reikia, suranda SubID, paima tiesiai fone, atnaujina gyvą lentelę ir `claimed_free.json` bei pažadina veikiančius žaidimo laiką ir pasiekimus).

## [0.3.8] – 2026-12-14

### Pridėta – Pirmasis stabilus leidimas kelioms platformoms (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 ir ARM64)
- **Visiškas macOS Apple Silicon (ARM64) ir Linux (x86_64 + ARM64) palaikymas:**
  - **Steamworks paieška keliose platformose (`src/steam_idle/steamworks.py`):** savaime randa ir patikrina tikras Steamworks bibliotekas, atitinkančias operacinę sistemą ir procesoriaus architektūrą — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (tvarkingai leidžiasi į `.app` ir Unity `.bundle` medžius) ir **Linux** ELF64 (`x86_64` ir `aarch64`) `libsteam_api.so`.
  - **Steam aplankai, nustatymai ir valymas keliose platformose (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Savaime randa Steam sistemose **macOS** (`~/Library/Application Support/Steam`) ir **Linux** (įprastus `~/.steam/steam`, `~/.local/share/Steam`, taip pat **Flatpak** ir **Snap** diegimus).
    - Sistemai įprasti nustatymų keliai (`~/Library/Application Support/Steam Idle Automation` sistemoje macOS, `$XDG_CONFIG_HOME/steam-idle-automation` sistemoje Linux, macOS `.app` paketą suprantantis `app_dir()`).
    - Steam programos atpažinimas keliose platformose (`pgrep`) ir švelnus **Steam paleidimas iš naujo** sistemose macOS (`Steam.app`) ir Linux (įprastas ir Flatpak).
    - Išplėsta mažosios naršyklės Chromium/Chrome/Edge/Brave/Vivaldi paieška sistemose macOS ir Linux bei saugus pasenusių POSIX profilių valymas.
  - **macOS ir Linux Tkinter sąsajos šlifavimas (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Tikras macOS dešinysis spustelėjimas (`<Button-2>` ir `Ctrl+Click`), sklandus slinkimas macOS jutikliniu kilimėliu ir Linux X11 `<Button-4>`/`<Button-5>` pelės ratuku visur, sistemai tinkami šriftai, PNG langų piktogramos (`root.iconphoto`), nuo platformos nepriklausomi `dll_missing` pranešimai ir vykdomas `start.sh` paleidimui iš pirminio kodo.
- **Automatinis pakavimas kelioms platformoms ir CI 4 sistemose (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Piktogramų generatorius vien iš standartinės bibliotekos, sukuriantis `assets/icon.ico`, `assets/icon.png` (256×256) ir Apple `assets/icon.icns` (16–512 px).
  - Kiekvienas leidimas dabar sudaro, trumpai išbando ir paskelbia **8 failus** 4 tikruose GitHub Actions kompiuteriuose (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` ir `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc pasirašytas `.app` paketas + `Applications` nuoroda + pirmojo paleidimo raštelis)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (nešiojama + `install.sh` / `uninstall.sh` / `.desktop`) ir `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (nešiojama + `install.sh` / `uninstall.sh` / `.desktop`) ir `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Pirminio kodo ZIP ir GHCR paketas:** `steam-idle-automation-0.3.8.zip` ir `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Pataisyta
- **Pasiekimų lentelė ir paleidimo eilė dabar sutampa 1:1 (paspaudus „Paleisti“ niekas nešokinėja) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Anksčiau žaidimai, jau įrašyti faile `achievements_done.json`, bet dar turintys serverio apsaugotų ar DLC pasiekimų (pvz., `244 / 1001`), prieš paleidžiant vis tiek buvo rodomi kaip **`○ open`** lentelės **🏆 Pasiekimai** viršuje — o paleidus praleidžiami, todėl visas sąrašas peršokdavo prie visai kitų žaidimų, o sustabdžius – atgal.
  - Šie jau apdoroti pavadinimai dabar turi savo aiškią būseną **`✔ checked (protected)`** (`ROW_CHECKED`) iškart po tikrai atvirų, todėl prieš paleidžiant rodomos atviros eilutės 1:1 sutampa su `select_achievement_games()` (lygiai pasirinkta tvarka) ir niekada nešokinėja paleidžiant ar sustabdant, o rodiklių kortelė **Baigti** atitinka tikslų likusį skaičių.
- **Dešiniojo mygtuko meniu apžvalgos lentelėje (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Dešiniuoju mygtuku spustelėjus bet kurį **`✔ checked (protected)`** / **`✔ done`** žaidimą dalyje **🏆 Pasiekimai**, siūloma **↻ Iš naujo patikrinti pasiekimus** (pašalina jį iš `achievements_done.json` ir, jei pasiekimų eiga veikia, iškart įtraukia į eilę), taip pat **🌐 Atidaryti Steam parduotuvės puslapį** ir **📋 Kopijuoti AppID**.

## [0.3.6] – 2026-12-14

### Pridėta
- **Nustatoma pasiekimų atrakinimo ir apžvalgos tvarka (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Naujas išskleidžiamasis sąrašas **Tvarka** iškart virš lentelės **🏆 Pasiekimai** (suderintas su **Nustatymai → Priedai**), saugomas kaip `achievements_order` faile `config.json`, su **7 rikiavimo būdais**:
    - **📈 Pažanga (arčiausiai 100 %)** *(numatytoji)*
    - **🏆 Pirmiausia daugiausia pasiekimų (daug → mažai)** — nuo žaidimo, turinčio daugiausia trofėjų, iki turinčio mažiausiai
    - **🏆 Pirmiausia mažiausiai pasiekimų (mažai → daug)**
    - **🎯 Pirmiausia daugiausia atvirų pasiekimų**
    - **🔤 Pavadinimas (A → Z)** ir **🔤 Pavadinimas (Z → A)**
    - **🎲 Atsitiktinai** — atnaujinant nesikeičia, o atskiras mygtukas **🔀 Permaišyti** spustelėjus sukuria naują atsitiktinę tvarką
  - **Gyvas eilės perrikiavimas ir tikslus lentelės suderinimas:** pakeitus tvarką (arba spustelėjus **🔀 Permaišyti**), iškart atnaujinama apžvalgos lentelė, eilės peržiūros langas ir **šiuo metu veikianti** pasiekimų eilė (`Scheduler.reorder_pending`), nenutraukiant veikiančių žaidimų; ką tik paimti ar rasti žaidimai patys įsiterpia į pasirinktą tvarką, o laukiančios eilutės rodomos tikslia vykdymo tvarka.

## [0.3.5] – 2026-12-14

### Pataisyta
- **Nepavykę atsitiktiniai ir pauzės bandymai iškart grįžta į savo vietą (nebėra įstrigusių žalių eilučių) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Anksčiau atsitiktiniai bandymai funkcijoje `run_deep_sanity_probe()` siųsdavo `CLAIM_CLAIMING` (paketas žaliai prisegamas sąrašo **🎁 Nemokami paketai** viršuje) ir nepavykus jo niekada neatstatydavo, todėl atmesti bandymai per pauzių ratus visam laikui kaupdavosi sąrašo viršuje.
  - Nepavykę atsitiktiniai bandymai (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) ir nepavykę foniniai pauzės bandymai iš katalogo gilumos dabar iškart siunčia `"waiting"`, todėl kiekvienas atmestas paketas grįžta tiksliai į savo surikiuotą vietą (`○ Waiting`), o ne prisegamas viršuje.
  - Pašalintos proceso ir sąsajos lenktynės funkcijoje `_upsert_free_row(..., update_state=False)`, todėl eilėje laukiantis `CLAIM_CLAIMING` piešinys nebegali perrašyti būsenos, kurią procesas jau atstatė į `"waiting"`, o užsilikusios `CLAIM_CHECKING` / `CLAIM_CLAIMING` būsenos išvalomos paleidžiant po pauzės arba sustabdant eigą.
- **Aiškesnės būsenų spalvos nemokamų paketų lentelėje (`src/steam_idle/app.py`):**
  - **Šilta gintarinė (`#f0b429`)** dabar žymi vykstančias užklausas (`⏳ Checking…` / `▶ Adding…`), o **žalia (`#a4d007`)** skirta tik paketams, kurie **tikrai pridėti** (`✔ Added`) — vykstantys bandymai nebeatrodo kaip pridėti paketai.

## [0.3.4] – 2026-12-14

### Patobulinta
- **Atsitiktinis viso katalogo bandymas prieš 3 ir daugiau užblokuotų nemokamų paketų sankaupas (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Prieš pradėdama 50/h pauzę po 3 Steam atsisakymų iš eilės (`HTTP 500`), programa dabar išbando iki **2 naujų atsitiktinių paketų** iš **viso** likusio katalogo (kaskart parenkamas visai naujas, jau bandytas niekada nesikartoja).
  - Jei atsitiktinis paketas pavyksta (`CLAIM_OK`), 100 % įrodyta, kad Steam pauzės **nėra**: visos 3 nesėkmės iš eilės iškart įskaičiuojamos į savo 3× automatinio praleidimo ribą, o ėmimas tęsiasi be klaidingos pauzės — net jei katalogo viršuje iš eilės stovi 3, 10 ar daugiau regione ar pagal amžių ribojamų paketų (ir net jei pirmasis atsitiktinis bandymas nelaimingai pataiko į dar vieną užblokuotą!).
  - Automatiniai pauzės bandymai taip pat atsitiktinai renkasi iš viso laukiančio katalogo, todėl jokia sankaupa priekyje nebegali sutrukdyti anksti pastebėti pauzės pabaigos.
- **Tvarkingesnė `debug_log.py` nustatymų santrauka:** patikslinta `sessionid=` / `steamLoginSecure=` uždengimo taisyklė, todėl tokie jau uždengti įrašai kaip `free_sessionid=<set len=24>` neperrašomi dukart, o kiekviena tikra prisijungimo vertė ir toliau uždengiama.

## [0.3.3] – 2026-12-14

### Pridėta
- **Nemokamų paketų praleidimas ranka dešiniojo mygtuko meniu (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Dešiniuoju mygtuku spustelėjus bet kurią eilutę dalyje **🎁 Nemokami paketai**, ji iškart pažymima ir atsidaro tamsus Steam stiliaus meniu: **⏭ Praleisti paketą** (arba **↻ Atšaukti praleidimą**, jei jau praleistas), **🌐 Atidaryti Steam parduotuvės puslapį** ir **📋 Kopijuoti AppID / SubID**.
  - **Veikia gyvai net per pauzę:** gijoms saugus gyvas sluoksnis ranka padarytus praleidimus iškart perduoda veikiančiai nemokamų paketų eigai ar pauzės bandymų ratui, todėl įstrigęs paketas praleidžiamas jau kitu bandymu, nieko nesustabdant ir nepaleidžiant iš naujo.
  - **Atskira kategorija „👤 Praleista ranka“ (`SKIP_CAT_MANUAL`):** saugoma faile `claimed_free.json`, pagrindinėje lentelėje teisingai rodoma kaip *Praleista – praleista ranka* (ir paleidus iš naujo), o spustelimame lange **`X skipped ↗`** turi savo spalvą, kategoriją ir filtrą (su vieno spustelėjimo **↻ Bandyti pažymėtus iš naujo**).

## [0.3.2] – 2026-12-14

### Patobulinta
- **Visada matomos, didesnės, kontrastingos slinkties juostos milžiniškiems katalogams (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Mažiausias rankenėlės dydis 10 % (`MIN_THUMB_FRACTION = 0.10`):** net kai dalyje **🎁 Nemokami paketai** yra 25 000–100 000+ eilučių, tempiama slinkties rankenėlė lieka padoraus dydžio (~35–45 px), o ne susitraukia iki 1–2 px rėželio, ir tiesiškai apima visą sąrašą nuo 1 iki paskutinės eilutės.
  - **Pastovi, platesnė (~19 px), kontrastinga išvaizda:** plieno mėlynumo rankenėlė (`#5a84ab` su 3 brūkšneliais, užvedus ar tempiant šviesėja iki `#7cc7f4` / `#66c0f4`) ant tamsaus `#12161d` takelio — niekada nesusilieja su skydeliu ir nesislepia.
  - **Niekur nenukerpamas išdėstymas:** vertikalios slinkties juostos `VirtualTable`, nustatymuose, praleistų lange ir eilės languose dedamos pirmos (`side="right"`), o žurnalo kortelės pati pasislepianti `ScrolledText` juosta pakeista ta pačia pastovia `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Pridėta
- **Nepaimami ar regione ribojami nemokami paketai po 3 patvirtintų atsisakymų praleidžiami savaime (`src/steam_idle/freepackages.py`):**
  - Jei vienas nemokamas paketas atskirai **3 kartus** baigiasi Steam klaida (pvz., `HTTP 500` dėl regiono, amžiaus ribojimo ar sugadintos licencijos) (keičiama per `Auto-skip after failures`, `0 = off`, skiltyje **Nustatymai → Nemokami paketai**), jis savaime praleidžiamas ir įrašomas į `claimed_free.json`, todėl nebeužkemša eilės priekio.
  - **100 % saugu pauzės metu:** atsisakymai skaičiuojami **tik** tada, kai vėlesnis paėmimas toje pačioje eigoje pavyksta (`CLAIM_OK`) ir įrodo, kad Steam nėra 50/h pauzėje — per tikrą pauzę kartu atmesti geri paketai niekada klaidingai nepraleidžiami. Vieną kartą nepavykusių kartojimai saugiai įterpiami tarp veikiančių paketų, o pauzės bandymai apeina anksčiau nepavykusius, todėl joks sugedęs paketas nesutrukdo anksti pastebėti pauzės pabaigos.
- **Spustelimas išsamus langas „Praleista ↗“ po „Pridėta“ (`src/steam_idle/app.py`):**
  - Spustelėjus **`X skipped ↗`** iškart po kortele **Pridėta** dalyje **🎁 Nemokami paketai**, atsidaro apžvalga su paieška ir kategorijų filtru, išvardijanti **kiekvieną** praleistą paketą su AppID/SubID, kategorija (**✖ Atmesta (3×)**, **🔒 Reikia pagrindinio žaidimo**, **– Nėra nemokamos SubID**, **● Jau turima**), tikslia priežastimi ir laiku.
  - **Dvigubas spustelėjimas / `Enter`** atidaro paketo Steam parduotuvės puslapį, o mygtukai **↻ Bandyti pažymėtus iš naujo** ir **↻ Bandyti visus atmestus iš naujo** veikia vienu spustelėjimu.

## [0.3.0] – 2026-12-14

### Pridėta
- **Nustatomas nenutrūkstamas derinimo žurnalas (`src/steam_idle/debug_log.py`):**
  - **Trys žurnalo lygiai**, pasirenkami skiltyje **Nustatymai → Priedai** ir tiesiai **📜 Žurnalas** kortelės įrankių juostoje (galioja iškart ir saugoma faile `config.json`):
    - **Išjungta (`off`):** į diską nerašoma visiškai nieko (žurnalo failas nesukuriamas).
    - **Tik svarbu (`important`, numatyta):** užrašo seanso pradžią ir pabaigą, nustatymų bei saugojimo pakeitimus, bibliotekos įkėlimus, paleidimus, sustabdymus, budėjimą, santraukas, įspėjimus, klaidas ir nepagautas išimtis.
    - **Viskas (`all`):** pilnas diagnostikos pėdsakas per visas dalis (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` parduotuvės HTTP, kartojimai, 429, SubID, paėmimo ir pauzės bandymai, `cleanup`, `crash`/`tk` išimčių gaudyklės).
  - **Vienas nenutrūkstamas failas su tuščiomis eilutėmis tarp seansų:** viskas nuolat pridedama prie `steam_idle.log` (paleidus iš naujo niekada neperrašoma); kiekvienas naujas paleidimas įterpia **3 tuščias eilutes** ir aiškią seanso antraštę (versija, PID, sistema, Python, lygis, duomenų aplankas).
  - **Paslaptys uždengiamos savaime:** Steam Web API raktai, `sessionid`, `steamLoginSecure` ir pliki Steam prieigos raktai visada pašalinami (`<REDACTED>`) prieš rašant į diską ar rodant lange.
  - **Patobulinta 📜 Žurnalas kortelės įrankių juosta:** gyvas lygio perjungiklis, nebūtinas langelis **Rodyti derinimo smulkmenas čia** (kad `[DEBUG/...]` eilutes matytumėte lange), gyvas failo kelias ir dydis, mygtukai **📄 Atidaryti žurnalo failą**, **📂 Atidaryti aplanką**, **🧹 Išvalyti langą** ir **🗑 Išvalyti failą**.

## [0.2.9] – 2026-12-14

### Pataisyta
- **Mažosios naršyklės prisijungimo slapukų gavimas su Microsoft Edge sistemoje Windows 11 (`src/steam_idle/steam_login.py`):**
  - Sistemoje Windows 11 Edge suderinamumo sluoksnis paleisdavo antrinį procesą (`--edge-skip-compat-layer-relaunch`), o pradinis PID po ~0,3 s baigdavosi, todėl `capture_steam_login()` pranešdavo „atšaukta“, nors prisijungimo langas likdavo atidarytas, ir prisijungus slapukų niekada negaudavo.
  - Dabar perduodami `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` ir `--no-service-autorun`, ar mažoji naršyklė gyva, sekama per CDP (`/json/list` ir WebSocket), o ne pagal pradinį PID, atskiras egzempliorius švelniai uždaromas per CDP `Browser.close` (nelieka našlaičių procesų, slapukai tvarkingai įrašomi), prieš paleidžiant išvalomas pasenęs `steam_login_profile` užraktas, o prieš automatiškai užsidarant atidaromas įprastas Steam parduotuvės puslapis, ne `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Pridėta
- **Įtaisytas Steam prisijungimas mažojoje naršyklėje ir automatinis 24 val. seanso atnaujinimas (`src/steam_idle/steam_login.py`):**
  - **Mygtukas `🌐 Steam Login`** tiesiai dalyje **🎁 Nemokami paketai** ir skiltyje **Nustatymai → Nemokami paketai** – nebereikia ranka kapstyti `sessionid` ir `steamLoginSecure` naršyklės kūrėjo įrankiuose (F12)!
  - Atidaro švarų mažosios naršyklės langelį be rėmų (su Windows įdiegta Microsoft Edge arba Chrome/Brave) tiesiai oficialiame Valve puslapyje `store.steampowered.com/login/`, su atskiru profiliu (`Documents\Steam Idle Automation\steam_login_profile`). Veikia su slaptažodžiu, Steam Guard ir Steam Mobile QR kodu; abu slapukus gauna ir patikrina savaime tik vietiniu CDP ir pati užsidaro.
  - **Automatinis naktinis 24 valandų slapukų atnaujinimas:** mažojoje naršyklėje vieną kartą pažymėjus Steam langelį *„Remember me“*, nemokamų paketų eiga pasibaigusius 24 valandų `steamLoginSecure` raktus tyliai atnaujina fone (`--headless=new`) ir be pertraukos veikia visą parą. Nustatymuose yra mygtukas **✖ Ištrinti prisijungimo profilį**, kuriuo bet kada tvarkingai atsijungiate.

## [0.2.7] – 2026-12-14

### Pridėta
- **Visos eilutės žymėjimas ir dvigubas spustelėjimas į Steam parduotuvę visose apžvalgos lentelėse (`VirtualTable`):**
  - Spustelėjus bet kurią eilutę dalyje **🎁 Nemokami paketai**, **⏱ Žaidimo laikas** ar **🏆 Pasiekimai**, pažymima visa eilutė nuo krašto iki krašto (`#2e5c8a`), o žymėjimas lieka prie to paties žaidimo net slenkant ar gyvai perrikiuojant.
  - Dukart spustelėjus eilutę (arba paspaudus `Enter`), žaidimo ar paketo Steam parduotuvės puslapis atsidaro jūsų naršyklėje (`store.steampowered.com/app/<appid>/` arba `/sub/<subid>/`).

### Pataisyta
- **Proceso strigtis `UnicodeEncodeError: 'charmap'` supakuotame `.exe` (`entry.py` ir `worker.py`):** `stdout`/`stderr` priverstinai nustatyta UTF-8 su `errors="replace"`, funkcijai `say()` pridėtas atsarginis UTF-8 kelias, o `--worker` paleidimas apsaugotas, todėl ne lotyniški pasiekimų pavadinimai ar jaustukai niekada nebeiškviečia PyInstaller klaidos lango.
- **Visas 100 % nemokamų paketų katalogas (`29,082 / 29,082` vietoj `20,704 / 29,082`):** viso katalogo peržiūra pagal atitikimą ar daugiausia pasiekimų dabar eina pastovia Valve tvarka `Released_DESC` (dingsta ~15–35 % pasikartojimų tarp puslapių, kylančių iš besikeičiančios Steam atitikimo tvarkos), o nepilni seni podėlio įrašai papildomi savaime, išlaikant visus turimus pasiekimų skaičius.
- **Naktį pasibaigęs Steam seansas nieko nesustabdo, `sessionid` atnaujinamas savaime:** prieš sustodama ties `CLAIM_AUTH_ERROR`, `claim_free_license` dabar dar kartą patikrina `verify_session()`, kad atnaujintų pasikeitusius `sessionid` slapukus ar atmestų trumpą sutrikimą; jei slapukai per naktį tikrai pasibaigia (~24 val. Steam riba), nemokami paketai rodo įspėjimą būsenos eilutėje ir ženklelyje, o ne sustingdo langą iššokančiu pranešimu, ir žaidimo laikas bei pasiekimai veikia toliau.

## [0.2.6] – 2026-12-14

### Pataisyta
- **Nemokamų paketų skenavimas nebesustoja po kelių tūkstančių įrašų (`src/steam_idle/freepackages.py`):**
  - **Kantrus tęsimas po `HTTP 429` su gyvu atgaliniu skaičiavimu:** Valve parduotuvės paieška po ~20–30 greitų puslapių 1–3 minutėms riboja užklausas (anksčiau tai viršydavo 30 s laukimo ribą ir nutraukdavo skenavimą). Dabar podėlis išsaugomas iškart, puslapių tempas prisitaiko (pradžioje `0.4 s`, po 429 švelniai lėtėja), Valve riba išlaukiama savaime (`15 s → 30 s → 60 s …`) su gyvu skaičiavimu, ir skenavimas tęsiamas iki 100 % (arba kol pristabdysite ranka).
  - **Atsigavimas po trumpų tinklo klaidų, `IncompleteRead` ir tuščių puslapių katalogo viduryje:** dabar gaudoma `http.client.HTTPException` (pvz., `IncompleteRead`), `5xx`, pasibaigusio laiko ir nukirsto JSON atsakymai kartojami savaime, katalogo viduryje gauti tušti puslapiai kartojami, užuot skenavimą per anksti palaikius baigtu, o netikėtos išimtys pagaunamos sąsajos procese, todėl skenavimas niekada nesibaigia tyliai.

## [0.2.5] – 2026-12-14

### Pridėta
- **Automatinis atnaujinimas paleidžiant ir veikiant bei budėjimo režimas naujiems žaidimams:**
  - **Šviežia biblioteka paleidžiant:** spustelėjus **▶ Paleisti** dalyje **⏱ Žaidimo laikas** ar **🏆 Pasiekimai**, dabar visada pirma gaunama naujausia Steam biblioteka (pasiekimams – su naujausia pažanga), todėl ką tik pridėti žaidimai įtraukiami iškart.
  - **Gyvas periodinis atnaujinimas (`auto_refresh_minutes`, numatyta `3 min`, `0 = off`):** kol žaidimo laikas ar pasiekimai veikia arba budi, biblioteka fone atsinaujina savaime (pakeitimai sujungiami saugiai, todėl pažanga niekada neskaičiuojama dukart ir nešoka atgal), o rasti nauji žaidimai iškart stoja į veikiančias eiles.
  - **Nemokami paketai pažadina iškart:** kai **🎁 Nemokami paketai** paima naujų žaidimų, trumpai palūkėjęs foninis atnaujinimas pats pažadina **🏆 Pasiekimai** ir **⏱ Žaidimo laikas**, todėl nauji žaidimai be pertraukos atrakinami ir idlinami.
  - **Budėjimo režimas (`watch_for_new_games`, iš pradžių įjungtas):** kai žaidimo laikas ar pasiekimai užbaigia visus atvirus žaidimus (arba pradeda su 0 atvirų), jie lieka pasiruošę būsenoje **⏸ Budėjimas** (gintarinis ženklelis antraštėje + gyvas skaičiavimas iki kitos patikros) ir laukia naujų žaidimų, kol ranka spustelėsite **■ Sustabdyti**. **Įkelti iš naujo** dabar veikia ir vykstant eigai bei budint.

## [0.2.4] – 2026-12-14

### Pridėta
- **Virtualios viso katalogo lentelės (`src/steam_idle/virtual_table.py`) – VISUS paketus galima slinkti 60 FPS:**
  - **🎁 Nemokami paketai:** visiškai panaikinta senoji 450 eilučių rodymo riba (`active`/`pending`/`done` ribos). Kiekvienas įkeltas ir importuotas paketas (10 000–66 000+ įrašų) dabar yra slenkamame sąraše – veikiantys → visi atviri ir laukiantys → visi pridėti ir praleisti → visi jau turimi – su nauju vietos stulpeliu **`#`** ir gyvu matomų eilučių rodikliu (`Rows 1–18 of 66,122`).
  - **⏱ Žaidimo laikas ir 🏆 Pasiekimai:** bibliotekos apžvalgos lentelė taip pat remiasi `VirtualTable`, todėl ir 10 000+ pavadinimų biblioteka veikia sklandžiai.
  - **Greita turimų paketų paieška podėlyje:** vietinio Steam `packageinfo.vdf` duomenys apie turimus paketus laikomi podėlyje (30 s, iš naujo įkėlus biblioteką ištrinami), todėl tiesioginis 66 000+ paketų srautas niekada nesustabdo lango.

## [0.2.3] – 2026-12-14

### Pridėta
- **Prisitaikantis likęs laikas visuose 3 režimuose (`src/steam_idle/eta.py` + nuolatinis `eta_stats.json`):**
  - **⏱ Žaidimo laikas:** rodo likusią trukmę ir numatomą pabaigos datą bei laiką (`Today HH:MM`, `Tomorrow HH:MM`, savaitės dieną ar datą) ir prieš pradedant, ir gyvai veikiant, atsižvelgdamas į bendras 32 vietas ir išmatuotą procesų paleidimo laiką (arba `∞` begaliniame režime).
  - **🏆 Pasiekimai:** naudoja žinomą kiekvieno žaidimo likusių pasiekimų skaičių + nustatytą tarpą + išmoktą Steam programos laiką žaidimui ir rodo numatomą trukmę, pabaigą, žaidimų per valandą tempą bei tikslumo pakopą (`rough` → `learning` → `precise`).
  - **🎁 Nemokami paketai:** atskira rodiklių kortelė **Liko laiko (visi atviri)** su apytikriu įverčiu iškart pradžioje, apsauga nuo šuolių per pirmąsias 90 sekundžių ir empirinio Bayeso ritmu, kuris per valandas ir kelių dienų eigas tikslėja ir saugomas faile `Documents\Steam Idle Automation\eta_stats.json` (todėl po 2+ dienų veikimo įvertis ir paleidus iš naujo atspindi tikslų ilgalaikį ritmą), taip pat gyvas **skenavimo likęs laikas** vykstant `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Pridėta
- **Bendros 32 Steam vietos (`SteamSlotPool`) ir visiškai nepriklausomas paleidimas bei sustabdymas:**
  - **⏱ Žaidimo laikas**, **🏆 Pasiekimai** ir **🎁 Nemokami paketai** dabar paleidžiami ir sustabdomi visiškai nepriklausomai – sustabdžius vieną, kiti nebesustoja, o žaidimo laikas ir pasiekimai gali veikti vienu metu, dalydamiesi kieta Valve 32 procesų riba be AppID susidūrimų.
  - Gyvas **32 vietų įspėjimas** nustatymuose ir viršutiniame antraštės ženklelyje, kai bendra suma pasiekia `32 / 32` (pvz., `31 Playtime + 1 Achievements`): bet kuris dar paleistas tikras Steam žaidimas žaidimo laiko nebeskaičiuos.
- **Neribotos valandos vienam perėjimui (`hours_per_game = 0`) ir begalinis režimas:**
  - Nustačius **didžiausią valandų skaičių perėjimui** į `0`, perėjimo riba išjungiama ir galioja tik **Tikslinis žaidimo laikas** (kiekvienas žaidimas veikia tiesiai iki tikslo + 6 min).
  - Nustačius `0` ir **didžiausiam valandų skaičiui perėjimui**, ir **Tiksliniam žaidimo laikui**, idlinama be galo (`∞`), kol sustabdysite; nustatymai aiškiai įspėja, kad žaidimai savaime nebesikeis.
- **VISŲ nemokamų paketų įkėlimas tikruoju laiku + nuolatinis podėlis diske (`Documents\Steam Idle Automation\free_cache.json`):**
  - Perduoda **visus** tinkamus nemokamus paketus (be 250 įrašų ribos!) puslapiais po 100, tiesiogiai gaudamas pasiekimus ir čia pat lentelėje mažėjančiai perrikiuodamas, kai atkeliauja daugiau pasiekimų turintys pavadinimai; paleidus iš naujo ar pakeitus filtrą podėlis užpildo iškart, o skenavimą galima pristabdyti ir tęsti (`⚡ Load ALL` / `🔄 Rescan`).
  - Ėmimas dabar vyksta be pertraukos (`free_batch_size = 0` numatyta) tiesiai iš gyvai surikiuoto katalogo, kol plūsta nauji puslapiai, o `Batch x/50` pakeitė bendra visų tinkamų paketų eigos juosta.

### Pakeista
- **Senas langelis „Atrakinti pasiekimus“ pašalintas iš Nustatymai → Priedai:** žaidimo laiko idlinimas ir pasiekimų atrakinimas dabar 100 % atskirti savo apžvalgos rodiniuose.

## [0.2.1] – 2026-12-13

### Pridėta
- **Automatinis pauzės bandymas (`free_cooldown_probe_enabled`, numatyta kas 60 s):**
  - Nustatoma skiltyje **Nustatymai → 🎁 Nemokami paketai – automatinė eiga ir pauzė**: per slenkančią Valve 50 per valandą pauzę pirmasis atmestas paketas bandomas kas N sekundžių (numatyta 60 s). Jei vietų atsilaisvina anksčiau (pvz., anksčiau pridėjus paketų naršyklėje ar per SteamDB), ėmimas tęsiamas iškart, o ne laukiama visų 61 minutės.
- **Po pauzės be nuostolių vėl nuo pradžios (`probe_cooldown_ready` ir `rejected_items`):**
  - Kiekvienas per pauzę ar prieš pat ją atmestas paketas (dėl aiškios ribos ar kelių HTTP 500 iš eilės) išlaikomas ir pasibaigus pauzei bandomas nuo 0 vietos mažėjančia pasiekimų tvarka – nė vienas žaidimas nepaliekamas.

### Pakeista
- **🎁 Nemokami paketai persikėlė į apžvalgą kaip 3-iasis rodinys (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Tvarkingesnis viršutinis meniu (`Overview`, `Settings`, `Log`) ir glausta nemokamų paketų apžvalgos bei paieškos ir filtrų dalis, paliekanti kuo daugiau vietos gyvai 6 stulpelių lentelei.
- **Žiniatinklio seanso ir automatinės eigos nustatymai persikėlė į nustatymus:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, slapukų saugojimas, kiekio, pauzės ir tarpų ribos, automatinio bandymo intervalas ir eigos etapai dabar tvarkingai gyvena skiltyje **Nustatymai**, pasiekiami vienu spustelėjimu per **⚙ Seansas ir žingsniai**.

## [0.2.0] – 2026-12-13

### Pridėta
- **Išsami gyva apžvalga kortelėje 🎁 Nemokami paketai:**
  - Pilna 6 stulpelių spalvota apžvalgos lentelė (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), gyvai atsinaujinanti vietoje (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), su eigos juosta ir aiškiu pauzės atgaliniu skaičiavimu.
- **Rikiavimas 🏆 daugiausia pasiekimų pirma (`achievements_desc`, numatyta pasiekimų šablonams):**
  - Per ~2 s gauna tikslų neturimų nemokamų paketų pasiekimų skaičių (`IPlayerService/GetTopAchievementsForGames/v1` po 100 su API raktu arba lygiagrečiai viešą `GetGlobalAchievementPercentagesForApp/v2` be rakto) ir kandidatus rikiuoja griežtai mažėjančiai, todėl daugiausia pasiekimų turintys žaidimai paimami pirmi.
- **✔ Seanso bandymo mygtukas ir automatinė patikra paleidžiant (`verify_session`):** patvirtina jūsų `sessionid` + `steamLoginSecure` slapukus puslapyje `store.steampowered.com/account/licenses/`, rodo prisijungusios paskyros vardą ir savaime atnaujina `g_sessionID`.

### Pataisyta
- **CookieJar seansų valdymas (pataisytas 302 nukreipimų ratas, dėl kurio būdavo praleidžiami visi parduotuvės puslapiai):** `SteamWebSession` dabar naudoja tikrą `http.cookiejar.CookieJar`, todėl Steam `Set-Cookie` nukreipimai pavyksta, o kiekvienas prisijungus atidarytas nemokamo žaidimo parduotuvės puslapis duoda tikslų `AddFreeLicense(subid)`.
- **Tikslus Steam 50 per valandą pauzės atpažinimas:** pauze laiko HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, angliškus ir vokiškus ribojimo pranešimus bei 3 atsisakymus iš eilės (pvz., HTTP 500) – ir niekada visam laikui nepalaidoja ribotų ar nepavykusių įrašų faile `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Pridėta
- **Kortelė 🎁 Nemokami paketai ir automatinė eiga (nuolat veikia fone – niekada nesustoja kaip naršyklės kortelė):**
  - **Išsami nemokamų paketų paieška ir filtrai Steam parduotuvėje:**
    - Vieno spustelėjimo šablonai: **📦 VISI paketai** (~66 tūkst.+), **🎮 Viskas be demonstracinių versijų** (~29 tūkst.+), **🏆 Be demonstracinių versijų + pasiekimai** (~10 tūkst.+) ir **🎯 Žaidimai + pasiekimai** (~7,6 tūkst.+).
    - Smulkūs tipų langeliai (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), savybių filtrai (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), nebūtina paieška pagal raktažodį, rikiavimas (`Relevance`, `Newest first`, `Best rated`) ir gyva peržiūros lentelė.
  - **SteamDB / SubID importas:** įklijuokite SubID arba scenarijų iš `https://steamdb.info/freepackages/` – SubID tvarkingai ištraukiami, o jau turimi paketai praleidžiami tiesiai pagal `appcache/packageinfo.vdf` (<10 ms).
  - **Ribas gerbiantis `AddFreeLicense` paėmimas:** laikosi Valve 50 nemokamų paketų per valandą ribos, su nustatomu kiekiu (numatyta 45), pauze (numatyta 61 min.), tarpu tarp užklausų, HTTP 429 apdorojimu ir įrašymu į `claimed_free.json`.
  - **Visa automatinė eiga:** sklandžiai sujungia **1. Pridėti nemokamus paketus → 2. Įkelti biblioteką iš naujo → 3. Atrakinti pasiekimus → 4. Idlinti žaidimo laiką**, o nebūtinas **nuolatinis ratas** fone išlaukia valandos pauzę ir pats paima kitą partiją.
  - **Privatumą sauganti Steam žiniatinklio seanso tvarka:** `sessionid` ir `steamLoginSecure` iš pradžių lieka tik atmintyje (niekada nepatenka į žurnalą, niekada nerašomi į `config.json`, nebent pats naudotojas aiškiai įjungia *Save cookies*).

## [0.1.8] – 2026-12-13

### Pridėta
- **Automatinis Steam likučių valymas (`cleanup_steam_leftovers`, iš pradžių įjungtas):**
  - Procesui baigus **neįdiegtą** žaidimą (jokioje Steam bibliotekoje nėra `appmanifest_<appid>.acf`), programa pati sutvarko tuščią `steamapps/shadercache/<appid>` aplanką (0 failų) ir našlaitį registro raktą `HKCU\Software\Valve\Steam\Apps\<appid>`, kuriuos sukūrė Steam – tikrai įdiegti žaidimai ir netušti podėliai niekada neliečiami.
- **Vieno spustelėjimo Steam priežiūros mygtukai nustatymuose:**
  - **🧹 Išvalyti Steam likučius dabar** sutvarko anksčiau susikaupusius tuščius šešėliuoklių podėlio aplankus ir našlaičius registro raktus visose Steam bibliotekose.
  - **🔄 Paleisti Steam iš naujo** švelniai paleidžia Steam programą iš naujo (`steam.exe -shutdown` → paleidimas neatsijungus), kad iškart dingtų Steam atmintyje likęs klaidingas užrašas „įdiegta“.
- Aiškus patarimas (apžvalgoje, nustatymuose ir žurnale po eigos), paaiškinantis, kad neįdiegti žaidimai, laikinai Steam programoje rodomi kaip „įdiegti“, diske užima 0 baitų ir iškart susitvarko paleidus Steam iš naujo.

### Pakeista
- Procesai nebenustato `SteamOverlayGameId`, todėl Steam žaidimo sluoksnis be reikalo nesikabina prie foninio proceso be lango.

## [0.1.7] – 2026-12-13

### Pridėta
- **Nebūtinas API raktas ir SteamID64 (veikia iškart, be sąrankos):**
  - Neįvedus Steam Web API rakto, programa pati nustato aktyvią Steam paskyrą iš `config/loginusers.vdf` (atsargiai – iš `userdata/`), visą biblioteką įkelia tiesiai iš vietinio Steam podėlio, o vietoje laikomus pasiekimų skaičius skaito iš `appcache/stats/*.bin` greitu peršokančiu skaitytuvu (<1 s šimtams žaidimų).
  - Nustačius API raktą, jis lieka veikti **mišriu režimu** (Steam Web API + vietinis podėlis), todėl gaunate visą debesies žaidimo laiką iš visų įrenginių ir iškart 100 % pilnus pasiekimų skaičius.
- Gyvas užrašas **Veikiantis režimas** ir palyginimo langas **ℹ️ Privalumai ir trūkumai** skiltyje **Nustatymai → Steam paskyra (nebūtina)**, taip pat išsami palyginimo lentelė faile `README.md`.

### Pakeista
- Pirmą kartą paleidus be API rakto, nebeverčiama eiti į nustatymų kortelę – biblioteka iškart įkeliama iš vietinės Steam programos.

## [0.1.6] – 2026-12-13

### Pridėta
- Atskiras pasiekimų režimo nustatymas **Žaidimai vienu metu (1–32)** (`achievements_max_parallel`, numatyta: **1**), visiškai nepriklausomas nuo žaidimo laiko idlinimo lygiagrečių žaidimų ribos.
- Gyva tempo peržiūra, patvirtinimo langas ir kortelė **Dabar veikia** (`0 / 1` pasiekimų rodinyje ir `0 / 30` žaidimo laiko rodinyje) dabar atspindi atskirą pasiekimų ribą.

## [0.1.5] – 2026-12-13

### Pataisyta
- Spustelėjus **Paleisti**, kai atidaryta **🏆 Pasiekimai** apžvalga, dabar iškart paleidžiamas pasiekimų režimas (o ne grįžtama prie žaidimo laiko), ir mygtuko užrašas prisitaiko savaime (**▶ Paleisti (žaidimo laikas)** / **▶ Paleisti (pasiekimai)**).
- Skiltyje **Nustatymai → Pasiekimų tempas** pridėta gyva peržiūra paprastu tekstu, todėl `Max. per game (0 = all)` ir `Delay (sec.)` skirtumas aiškus iš pirmo žvilgsnio.
- Idlinant žaidimo laiką su įjungtais pasiekimais, statistika nebeklausiama žaidimams be atvirų pasiekimų, o serverio apsaugoti pasiekimai nebelaiko žaidimų amžinai nebaigtų.

## [0.1.4] – 2026-12-13

### Pridėta
- Pilna **pasiekimų apžvalga** šalia žaidimo laiko apžvalgos, perjungiama tiesiai kortelėje „Apžvalga“ (**⏱ Žaidimo laikas** | **🏆 Pasiekimai**):
  - Rodo kiekvieną bibliotekos pavadinimą – pirma veikiančius, tada žaidimus su atvirais pasiekimais (arčiausiai 100 % pirmi), baigtus (100 %), be pasiekimų, neįtrauktus ir nufiltruotus – su `unlocked / total`, kiekvieno žaidimo eigos juosta ir būsena.
  - Bendra pasiekimų pažangos juosta per visus skaičiuojamus žaidimus su pasiekimais, rodanti ir baigtus žaidimus, ir bendrą `unlocked / total` pasiekimų skaičių.
  - Automatinis foninis visos bibliotekos pasiekimų skaičių įkėlimas per Steam grupinę API (`IPlayerService/GetTopAchievementsForGames/v1/`), o lentelė ir pažanga atsinaujina gyvai, atsirakinus kiekvienam pasiekimui.
- **Rodyti sąrašą** dabar prisitaiko prie atidaryto apžvalgos režimo (rodo žaidimo laiko eilę arba žaidimus su atvirais pasiekimais ir likusiais skaičiais).

### Pakeista
- **🏆 Tik pasiekimai** savaime praleidžia žaidimus, kurių pasiekimai jau 100 % (ir turinčius 0 pasiekimų), nepaleisdamas nereikalingų procesų, pirmenybę teikia arčiausiai 100 % esantiems ir perjungia apžvalgą į **🏆 Pasiekimai**.

## [0.1.3] – 2026-12-13

### Pridėta
- Pasiekimų tempo nustatymai (ir režimui **Tik pasiekimai**, ir žaidimo laiko idlinimui):
  - **Daugiausia žaidimui** (`--achievements-max`, `0 = all`): riboja, kiek vieno žaidimo pasiekimų atrakinama per vieną eigą. Žaidimai, kuriems liko užrakintų pasiekimų, faile `achievements_done.json` nepažymimi baigtais, todėl kita eiga tvarkingai tęsia.
  - **Tarpas (sek.)** (`--achievements-delay`, `0 = instant`): tarp atrakinamų pasiekimų laukiama nustatytą sekundžių skaičių, o `StoreStats()` kviečiama po kiekvieno atrakinimo, todėl Steam įrašo skirtingą laiką, o sustabdymas vis tiek veikia iškart.
- Nustatymuose pasirenkamas bendras **Duomenų aplankas** (numatyta: `Documents\Steam Idle Automation` – bendras diegyklei, nešiojamam `.exe` ir paleidimui iš pirminio kodo), perjungiamas tarp **Documents (bendras)**, **Šalia programos (nešiojama)**, **AppData** ir **Savas aplankas…** su mygtukais **Naršyti…** ir **Atidaryti**. Esami `config.json` / `done.json` / `achievements_done.json` failai pirmą kartą paleidus importuojami savaime, neištrinant originalų.

### Pakeista
- Nustatymų kortelę dabar galima slinkti, todėl „Išsaugoti“ ir „Atkurti“ pasiekiami ir mažesniuose ekranuose ar esant dideliam Windows DPI masteliui.

## [0.1.2] – 2026-12-13

### Pataisyta
- Pasiekimai dabar veikia su SDK 1.35–1.49 `steam_api64.dll` kopijomis, kurios neeksportuoja `SteamAPI_SteamUserStats_v011` ar `SteamUserStats()`: `ISteamUserStats` gaunama per `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` su tikslia ABI versija, nustatyta iš DLL eksportų (taip išvengiama vtable neatitikimų).
- `load_stats()` dabar laukia, kol iš Steam tikrai gaunama naudotojo pasiekimų būsena (ne tik schemos skaičius), prireikus vieną kartą pakartoja `StoreStats()` po atgalinių iškvietimų, o automatinė DLL paieška praleidžia senovinius DLL iki 1.24 be plokščių pasiekimų eksportų.

## [0.1.1] – 2026-12-13

### Pataisyta
- Windows leidimo darbo eiga vykdomųjų failų trumpus bandymus dabar paleidžia per `python packaging/build.py --smoke-test` (`subprocess.run`), o ne per PowerShell, todėl nešiojamas `.exe` ir Setup `.exe` patikimai įkeliami į GitHub Releases.

## [0.1.0] – 2026-12-13

### Pridėta
- Vietinės Steam programos bibliotekos skaitytuvas (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` ir `userdata/<id>/config/localconfig.vdf`): randa nemokamas licencijas, mažai ar visai nežaistus žaidimus bei turimas programas ir įrankius, kurių Steam Web API nepateikia, kartu su tikru vietiniu žaidimo laiku ir pasiekimų žymomis.
- Paruoštos Windows programos – Python diegti nereikia:
  - **Nešiojama** (`SteamIdleAutomation-v0.1.0-portable.exe`): vienas savarankiškas `.exe`, nustatymus, pažangą ir žurnalus laikantis šalia savęs.
  - **Diegyklė** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup diegyklė su įrašu meniu „Pradėti“, nebūtina darbalaukio nuoroda, pašalinimo programa ir tvarkingu naudotojo duomenų laikymu aplanke `%APPDATA%\Steam Idle Automation`.
- Automatinė `steam_api64.dll` paieška jūsų įdiegtuose Steam žaidimuose (pirmenybė – šiuolaikiniam 64 bitų DLL su pasiekimų palaikymu; ranka šalia programos padėtas DLL vis tiek svarbesnis).
- Programos piktograma (`assets/icon.ico`), vietinis surinkimo scenarijus (`packaging/build.py`) ir automatinis Windows leidimų surinkimas su GitHub Actions.

### Pakeista
- Supakuotos programos foninius procesus paleidžia per `--worker`, o ne per `python -m steam_idle.worker`.
- Bibliotekos santrauka žurnale dabar skaičiuoja visas vietoje rastas programas ir įrankius, ne tik įdiegtus.

## [0.0.9] – 2026-12-13

### Pridėta
- Daugiau šaltinių: nemokamos licencijos (`include_free_sub`), Valve dar neperžiūrėti pavadinimai, kiekviena bet kuriame Steam bibliotekos aplanke įdiegta programa ar įrankis ir jūsų pačių AppID.
- Filtrai apžvalgoje: žaidimai, nemokami, programos ir įrankiai, savi AppID, taip pat paieška pagal pavadinimą. Idlinami tik filtrus atitinkantys pavadinimai.
- Mygtukas 🔄 Įkelti iš naujo; atidarius langą biblioteka įkeliama savaime.

### Pakeista
- Apžvalga visada rodo visą biblioteką: kiekvieno pavadinimo tipą, valandas (sužaista / tikslas), pažangą procentais ir būseną (veikia, laukia, atviras, baigtas, neįtrauktas, nufiltruotas). Veikiantys rodomi pirmi.
- Bendra eigos juosta dabar apima visą biblioteką (neįtraukti ir nufiltruoti pavadinimai neskaičiuojami).

### Pataisyta
- Klaidos pranešimas įkeliant biblioteką galėjo nulaužti langą, užuot buvęs parodytas.

## [0.0.8] – 2026-12-13

### Pridėta
- Mygtukas „🏆 Tik pasiekimai“: atrakina visus kiekvieno juos turinčio žaidimo pasiekimus, neidlindamas žaidimo laiko. Kiekvienas žaidimas atidarytas vos kelias sekundes, vienu metu – iki nustatyto skaičiaus. Išimčių sąrašas galioja; žaidimai be pasiekimų praleidžiami.
- Atskiras pažangos failas `achievements_done.json`; baigtųjų sąrašas rodo kiekvieno žaidimo atrakintus pasiekimus, o žurnalas – visos eigos sumą.
- Proceso parametras `--achievements-only`.

## [0.0.7] – 2026-12-13

### Pakeista
- „Praleisti žaidimus virš“ dabar yra **tikslinis žaidimo laikas**: kiekvienas žaidimas veikia tik tol, kol vos peržengia tikslą (+6 min. atsarga), pvz., sužaista 12,5 val., tikslas 13 val. → veikia 0,6 val. „Valandos žaidimui“ dabar yra vienos eigos viršutinė riba.
- Eilė prasideda arčiausiai tikslo esančiais žaidimais. Sąraše matyti, kiek laiko veiks kiekvienas žaidimas, o likęs laikas skaičiuojamas pagal kiekvieno žaidimo veikimo trukmę.
- Žaidimas, kurį nutraukė viršutinė riba, nepažymimas baigtu, todėl kita eiga jį tęsia.

## [0.0.6] – 2026-12-13

### Pridėta
- Gyva apžvalga: veikiančių žaidimų lentelė su būsena, veikimo ir likusiu laiku bei eigos juosta; kortelės veikiantiems, laukiantiems, baigtiems ir bendram likusiam laikui; bendra eigos juosta; sąrašai „Toliau eilėje“ ir „Baigta per šią eigą“.
- Šiuolaikiškas tamsus dizainas su kortelėmis (apžvalga, nustatymai, žurnalas).

### Pakeista
- Nustatymai sugrupuoti ir paaiškinti; bandomojo AppID laukas aiškiai pažymėtas kaip skirtas tik bandymo mygtukui, o apžvalgoje parašyta, kad „Paleisti“ pati įkelia visą biblioteką.

## [0.0.5] – 2026-12-13

### Pridėta
- Grafinė sąsaja (`start.bat`): laukai API raktui (paslėptas), SteamID64, valandoms žaidimui, žaidimams vienu metu, žaidimo laiko ribai, išimčių sąrašui, pasiekimams ir kalbai; mygtukai „Išbandyti“, „Rodyti sąrašą“, „Paleisti“, „Sustabdyti“ ir „Išvalyti baigtųjų sąrašą“; gyvas žurnalas ir būsenos eilutė.
- Bibliotekos įkėlimas per `IPlayerService/GetOwnedGames`, įskaitant žaistus nemokamus žaidimus, su aiškiais pranešimais apie neteisingą raktą ar privatų profilį.
- Eilė su iki 32 lygiagrečių žaidimų, praleidžianti baigtus, neįtrauktus ir ilgai žaistus; pažanga saugoma faile `done.json`, nustatymai – `config.json`.
- Apytikrė bendra trukmė sąrašo rodinyje.
- Tvarkingas visų žaidimų uždarymas sustabdžius ir uždarant langą.
- Žurnalo failai `steam_idle.log` (sąsaja) ir `test_worker.log` (bandomasis scenarijus).

## [0.0.4] – 2026-12-13

### Pridėta
- Foninis procesas `steam_idle.worker`: per `steam_api64.dll` (ctypes) prisistato Steam su žaidimo AppID, veikia nustatytą laiką ir tvarkingai užsidaro.
- Skirtingų SDK versijų palaikymas (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 ir senoji prieiga; nebūtina `RequestCurrentStats`).
- Nebūtinas visų pasiekimų atrakinimas (`--achievements`, iš pradžių išjungtas).
- Sustabdymas stabdymo failu, tėvinio proceso sargu arba Ctrl+C.
- `test_worker.bat`: bandymas dvigubu spustelėjimu su AppID 480 (Spacewar), 2 minutes.
- Automatiniai testai su netikromis Steam bibliotekomis ir testų darbo eiga.

## [0.0.3] – 2026-12-13

### Pataisyta
- Leidimo darbo eiga kodą dabar paima paprastu git, nes `actions/checkout` nepalaiko SHA-256 saugyklų.

## [0.0.2] – 2026-12-13

### Pridėta
- Projekto karkasas: README, MIT licencija, `.gitignore`, pakeitimų sąrašas.
- Automatinė leidimų ir paketų darbo eiga (GitHub Actions).
- Diegimo vadovas ir planas.
- README ir pakeitimų sąrašo vertimai į 16 kalbų (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Pridėta
- Pirmasis įrašas: saugykla su savo README.
