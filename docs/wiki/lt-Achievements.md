# Pasiekimai 🏆

> Pasiekimai **iš pradžių išjungti**. Ar juos atrakinti, sprendžiate jūs – daugelis žaidėjų tai laiko sukčiavimu savo paties profilyje, o kai kurie žaidimai į tai reaguoja.

## Režimai

- **Tik pasiekimai:** programa pereina žaidimus su pasiekimais ir juos atrakina, neidlindama žaidimo laiko (5 sekundžių seansas žaidimui).
- **Žaidimo pasiekimų rodinys** (0.6.7): dešiniuoju mygtuku spustelėkite žaidimą › *Pasiekimai …* ir matysite visus pasiekimus su jų atrakinimo dažniu. Pavienius pasiekimus galite atrakinti arba **vėl užrakinti**.
- **Natūralus atrakinimas** (0.6.8): pirma dažniausi pasiekimai (pagal atrakinimo dažnį pasaulyje) su atsitiktine pauze tarp jų – atrodo kaip tikras žaidimas, o ne 50 trofėjų per vieną sekundę.

## Nustatymai

| Nustatymas | Reikšmė |
|---|---|
| Žaidimai vienu metu (`achievements_max_parallel`) | atskirai nuo žaidimo laiko, numatyta 1 |
| Daugiausia žaidimui (`achievements_max`) | `0` = visi |
| Pauzė tarp jų (`achievements_delay_seconds`) | sekundės tarp dviejų pasiekimų |
| Atsitiktinai iki (`achievements_delay_max_seconds`) | atrakinant natūraliai: atsitiktinė pauzė tarp abiejų reikšmių |
| Natūrali tvarka (`achievements_natural`) | pirma dažniausi |
| Tvarka (`achievements_order`) | pažanga, daugiausia ar mažiausiai pasiekimų, daugiausia atvirų, pavadinimas, atsitiktinai |

## Atrakinimo tempas kaip žaidžiant (1.5.4)

Pasiekimų režimui: eiliškumas ir pauzės seka tikrą perėjimą, o ne fiksuotą sekundžių skaičių. Kiekvienas žaidimas lieka atidarytas visą savo laiką ir laiko savo vietą. Skirta vieno žaidėjo pasiekimams jūsų paties paskyroje; išimčių sąrašas (kelių žaidėjų ir anti-cheat žaidimai) galioja toliau.

- **Tvarka ir pauzės pagal atrakinimo dažnį pasaulyje:** pirma dažni pasiekimai, ir kuo kitas retesnis, tuo ilgesnė pauzė. Nustatote valandas žaidimui arba vidutines minutes pasiekimui.
- **Arba kaip viešame draugo profilyje:** tokia pati tvarka ir pauzės kaip draugo atrakinimo laikuose, jei norite, greičiau. Pasiekimai, kurių draugas neturi, ir žaidimai, kurių profilis nerodo, seka pasaulio dažnį arba lieka užrakinti – kaip pasirinksite.
- **Iš pradžių išjungta, kiekvieną vertę galima keisti:** nauja nustatymų grupė *Atrakinimo tempas (kaip žaidžiant)* su atsitiktiniu nuokrypiu, trumpiausia bei ilgiausia pauze ir tiesiogine peržiūra (`ach_pace_*` faile `config.json`). Išimčių sąrašas galioja ir toliau, sustabdyta eiga vėliau tęsiasi, o Steam kaip visada rodo tikrąją atrakinimo datą.

## Atrakinimo tempas pagal tikrus profilius (2.5.4)

- **Keli profiliai:** šablonu gali būti iki penkių viešų profilių. Programa ima pirmą tinkamą arba tą, kuris turi daugiausia pasiekimų. Ji praleidžia profilius, kurie privatūs, turi per mažai atrakinimo laikų arba daugumą pasiekimų gavo tą pačią akimirką.
- **Pritaikoma jūsų laikui:** perimkite tvarką ir pauzes arba tik tvarką, o visą šabloną ištempkite ar suspauskite iki norimų valandų. Pasiekimai, kurių profilyje nėra, gali įsiterpti ten, kur tinka pagal atrakinimo dažnį pasaulyje. Jei norite, naktį niekas neatrakinama.
- **Peržiūra kiekvienam žaidimui:** „Tempo šablonas“ žaidimo pasiekimuose parodo tvarką, pauzę ir numatomą laiką, kol dar nieko neįvyko. Kiekvienas žaidimas gali turėti savo profilį.
- **Saugoma nedaug:** tik pasiekimų pavadinimai ir sekundės tarp jų, jokio vardo, jokio SteamID, jokios datos. Pristabdytas žaidimas tęsia su tuo pačiu šablonu, net be interneto (30 dienų, galima keisti, ištrinti galima podėlio puslapyje).

## Prarasti 100 %: baigti žaidimai, gavę naujų pasiekimų (3.2.0)

Kūrėjas prideda pasiekimų žaidimui, kurį seniai užbaigėte, ir žaidimas tyliai nukrenta žemiau 100 %. Programa įsimena jūsų tobulus žaidimus, lygina juos su Steam ir praneša, kai taip nutinka. Su Web API raktu klausiama pačios Steam; be jo skaitomi tik šio kompiuterio Steam programos failai, todėl kai kurie pakeitimai pasirodo vėliau.

- **Programa saugo jūsų tobulus žaidimus:** kai kūrėjas prideda pasiekimų žaidimui, kurį seniai užbaigėte, arba kai kuriuos anuliuoja, žaidimas tyliai nukrenta žemiau 100 %. Dabar gaunate pranešimą, o sąrašas rodo, kuris tai žaidimas, kada tai nutiko ir kiek pasiekimų trūksta.
- **Atgal į 100 %:** pasirenkate, ar pasiekimų režimas tokius žaidimus ima iškart, palaukia kelias dienas, ar palieka juos jums. Mygtukas sąraše po klausimo perduoda vieną žaidimą arba visus.
- **Pataisyta:** kartą užbaigto žaidimo pasiekimų režimas daugiau niekada nebetikrino, todėl vėlesni pasiekimai likdavo užrakinti amžinai.
- **Viską galima nustatyti:** kaip dažnai žiūrima, apie ką pranešama ir nuo kiek naujų pasiekimų, Steam šeimos žaidimai, pranešimai kompiuteryje ir telefone.
- **Android ir iPhone:** tas pats sąrašas su tais pačiais mygtukais, pasiekimų puslapyje ir pirmame puslapyje, kai tik yra neužbaigtas žaidimas.

## Greičiausi 100 %, vadovų paieška ir pasiekimai laikui bėgant (1.6.5)

- **Kuris žaidimas beveik baigtas?** *Greičiausi 100 % …* apžvalgoje ir statistikoje išrikiuoja neužbaigtus žaidimus pagal tai, kiek dar liko kelyje, remdamasi jums dar reikalingų pasiekimų atrakinimo dažniu pasaulyje. Pastangos yra taškų skaičius žaidimams palyginti, ne valandų skaičius.
- **Vadovas kiekvienam pasiekimui:** *Ieškoti vadovo* atidaro būtent šio pasiekimo paiešką svetainėse Steam, Google, DuckDuckGo, Bing, YouTube arba jūsų pačių adresu.
- **Pasiekimai laikui bėgant:** stulpelinė diagrama statistikoje rodo, kiek atrakinate per dieną, savaitę, mėnesį ar metus, su geriausia diena ir dienomis iš eilės. Su API raktu laikai ateina iš Steam, be jo – iš šiame kompiuteryje esančios programos Steam failų. Visos parinktys yra nustatymuose (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Sąrašai

Kortelės **Visi / Atviri / Baigti / Patikrinti / Praleisti**. *Patikrinti* – tai žaidimai, kuriuose nieko nepavyko atrakinti (pvz., serverio apsaugoti pasiekimai).

- **Bandyti apsaugotus iš naujo:** pasiekimų kortelėse yra naujas mygtukas *🔁 Bandyti apsaugotus iš naujo (n)*, toks kaip nemokamų paketų *Bandyti praleistus iš naujo*. Jis visus pavadinimus iš *Patikrinti* grąžina į *Atviri*, o kita pasiekimų eiga juos dar kartą patikrina pagal dabartinį Steam sąrašą. Pasiekimų, kuriuos Steam pažymi kaip apsaugotus (tik serverio), vis tiek neatrakins joks įrankis – kartoti verta, kai žaidimas atnaujintas ar anksčiau kas nors nepavyko. (0.9.4) Nuo 0.9.6 mygtukas *🔁 Bandyti iš naujo ▾* rodomas tik kortelėje *Patikrinti*, atskirai ir be skaičiaus; jo meniu siūlo visus apsaugotus pavadinimus, o vienas pavadinimas kartojamas dešiniuoju mygtuku.
- **Nėra licencijos:** po nemokamo savaitgalio, pinigų grąžinimo ar paskolos žaidimas lieka sąraše, bet Steam jo nebepaleidžia. Tokie žaidimai laikomi patikrintais, o ne žlunga per kiekvieną eigą, ir patys sugrįžta, kai juos turite. (1.7.5)
- **Eiga juda toliau:** Steam neatrakina DLC, kurio jūsų paskyroje nėra, pasiekimų, o programa vis tiek belsdavosi į kiekvieną. Dabar ji pirma paklausia Steam, tokius palieka nuošalyje, užbaigus visa kita pažymi žaidimą ir užleidžia vietą kitam. Paliekami ir kūrėjo archyvuoti pasiekimai. (2.4.5)
- **„Trūkstami DLC“:** mygtukas virš pasiekimų sąrašo rodo kiekvieną tokį DLC su jo žaidimu, pasiekimų skaičiumi ir kaina. Nemokamas programoje Steam atsidaro vienu spustelėjimu; pati programa niekada nieko neperka ir neprideda. (2.4.5)
- **Sugrįžta pats:** kai DLC atsiranda paskyroje, praėjus 10 minučių po to, kai jį atidarėte programoje Steam, arba po 7 dienų žaidimas vėl atviras. Visa tai galima keisti ar išjungti. (2.4.5)
- **Jokios pauzės po atsisakymo:** jei Steam pasiekimą atmeta, programa prieš kitą nebelaukia. (2.4.5)
- **Eilučių numeriai:** skaičius pačioje kairėje rodo vietą sąraše taip, kaip jis rodomas dabar. Jis tik padeda orientuotis slenkant ir nieko nerikiuoja; tvarka renkamasi meniu. Galima išjungti nustatymuose. (1.7.6)

## Apsaugoti pasiekimai

Kai kurie žaidimai pasiekimus laiko savo serveriuose. Programa perskaito Steam schemą (`appcache/stats/UserGameStatsSchema_<id>.bin`) ir juos praleidžia, užuot bandžiusi vėl ir vėl. Žaidimai, kurių Steam nepaleidžia (pvz., paleidimo klaida), praleidžiami iki eigos pabaigos.

## Skaičiai iš anksto

Su API raktu iškart matote kiekvieno žaidimo *atrakinta / iš viso*, o 100 % žaidimai praleidžiami savaime. Be rakto skaičius rodo tik žaidimai, kuriuos Steam jau turi podėlyje.

**Du pasiekimų skaičiai** (1.0.9): *Visa biblioteka* skaičiuoja kiekvieną visų jūsų turimų žaidimų pasiekimą. *Kaip Steam profilis* praleidžia žaidimus, parduotuvėje pažymėtus „Steam is learning about this game“ – jų Steam neskaičiuoja profilio pasiekimų vitrinoje ir tarp užbaigtų žaidimų. Kiekvieną įjunkite ar išjunkite nustatymuose šalia *Atrakinti natūraliai*. Pirmoji patikra skaito po vieną parduotuvės puslapį kas 2 sekundes ir paskui įsimenama (`profile_features_cache.json`). Žaidimų, kurie parduotuvės puslapio nebeturi, patikrinti neįmanoma, todėl jie skaičiuojami. Nuo 1.1.3 nustatymai rodo, kiek patikra pasistūmėjusi (*patikrinta žaidimų: x iš y*), o *Tikrinti iš naujo …* visą podėlį ištrina ir patikrina kiekvieną žaidimą iš naujo. Nuo 1.1.3 skaitomas kiekvieno žaidimo parduotuvės puslapis; „daugiau kaip 100 pasiekimų“ ar kolekcinės kortelės neįrodo, kad žaidimas skaičiuojamas.

**Visas Steam katalogas** (1.1.9): įjungus *Laikyti podėlyje visą Steam katalogą*, programa tikrina ne tik jūsų biblioteką, bet ir kiekvieną Steam programą – pirma jūsų žaidimus, paskui likusius. Nauji žaidimai tada jau žinomi, kai jie atsiranda. *Atnaujinti katalogą* klausia tik naujų ir pasikeitusių programų (kartą per dieną ir savaime), *Kurti katalogą iš naujo …* ištrina `steam_catalog.json` ir `profile_features_cache.json` bei pradeda nuo nulio. Pirmas pilnas perėjimas fone trunka maždaug dvi dienas. Reikia jūsų Web API rakto ir SteamID64.

**Viskas kataloge** (1.2.0): kataloge laikomi ir kiekvienos programos parduotuvės duomenys – rūšis (žaidimas, demonstracinė versija, DLC, modifikacija, programinė įranga, garso takelis …), kaina, nuolaida ir tai, ar ji turi pasiekimų ar kolekcinių kortelių. Pasiekimų skaičių ir Steam profilio patikros klausiama tik programoms su pasiekimais. *Katalogo statistika …* rodo sumas.

**Steam profilio patikra vėl apima visą katalogą (pirma skaičiai, 429 sulėtina)** (1.2.8): žaidimai, kuriuos parduotuvė žymi *Steam Achievements*, tikrinami net kol tikslus jų skaičius dar nežinomas, o visą katalogą patikra apima, kai tik atkeliauja skaičiai, nelaukdama parduotuvės duomenų.

**Pasiekimų potencialas** (1.2.0): pasiekimų kortelė dabar rodo ir tai, kiek pasiekimų galėtumėte turėti, paėmę visus nemokamus paketus ir atrakinę visus jų pasiekimus (*Potencialas …*: jūsų pasiekimai, dar neturimi nemokami paketai, jų pasiekimai, suma, kas dar neatrakinta ir nemokami paketai, turintys daugiausia pasiekimų). Jau turimos programos skaičiuojamos vieną kartą.

**Lentelė: kas įmanoma visame Steam** (2.2.1): **Viskas iš pirmo žvilgsnio:** maža lentelė pasiekimų kortelėje turi tris eilutes: *Biblioteka*, *Su visais nemokamais paketais* ir *Visi Steam žaidimai*. Kiekviena rodo žaidimus, jų pasiekimus, ką jau turite, o po *Steam skaičiuoja* – dalį, matomą jūsų profilyje. Kiekvienoje eilutėje yra ir tai, kas aukščiau. **Jokių išgalvotų skaičių:** paskutinei eilutei reikia Steam katalogo podėlyje; iki tol ji tai ir parašo, o ne rodo nulį. Kol yra nepatikrintų žaidimų, *≥* reiškia „bent“. Nebeparduodami žaidimai praleidžiami, o pastaba pasako, kiek tai pasiekimų. **Keičiama:** mygtukas *Lentelė* ją suskleidžia, o stulpelius, nebeparduodamus žaidimus ir demonstracines versijas galima perjungti nustatymuose. Žemame lange pirmas eina sąrašas, bet spustelėjus mygtuką lentelė vis tiek parodoma.

## Statistikos ir pasiekimų rengyklė (1.3.7)

Dešiniuoju mygtuku spustelėkite žaidimą → *Pasiekimai ir statistika (atrakinti, užrakinti, keisti reikšmes) …*, ir atsivers visi žaidimo rodikliai: pavadinimas, dabartinė ir numatytoji reikšmė bei žaidimo nustatytos ribos. Spustelėkite eilutę, įrašykite naują reikšmę (tinka ir `1 000`, ir `1,5`, ir `1.5`) ir paspauskite *Išsaugoti*. Prieš ką nors siųsdama Steam, programa patikrina žaidimo taisykles: mažesnė už minimumą, didesnė už maksimumą ar sumažinta tik didėti galinčio rodiklio reikšmė blokuojama; didesnis šuolis, nei žaidimas leidžia vienu įrašymu, ar labai didelis pakeitimas sukelia įspėjimą. 🔒 žymi apsaugotus rodiklius (keisti gali tik žaidimo serveris), ⌀ – vidurkius (tik skaityti).

Prieš kiekvieną įrašymą senos reikšmės patenka į `stats_backups/<AppID>/` duomenų aplanke; *Atsarginė kopija …* jas sugrąžina. *Viską atkurti …* (pirma įjunkite nustatymuose) atkuria visus rodiklius, pasirinktinai ir visus pasiekimus – to Steam anuliuoti negali. Visos parinktys yra skiltyje *Nustatymai → Statistikos ir pasiekimų rengyklė*; žr. [nustatymų žinyną](lt-Settings-Reference).

## Pasiekimų rinkiniai su tikslais (2.5.9)

- **Kortelė „Rinkiniai“:** dešiniuoju mygtuku spustelėkite žaidimą → pasiekimai → „Rinkiniai“. Kiekvienas naujinimas, DLC ar klasė, kurią Steam išvardija kaip rinkinį, gauna savo eilutę su juosta, kas dar liko ir kas nepasiekiama.
- **Tikslas kiekvienam rinkiniui:** 50 %, paprastas skaičius arba 0, kad rinkinys liktų ramybėje. „Atrakinti iki tikslo“ atrakina lygiai tiek, iš pradžių pirma dažniausius.
- **Eiga jo laikosi:** kai kiekvienas rinkinys pasiekia savo tikslą, žaidimas pažymimas baigtu, o jo vieta atitenka kitam. Naujas tikslas jį vėl atveria.
- **Ir ranka:** trūkstamo DLC ir archyvuoti pasiekimai pažymėti 🧩 ir praleidžiami, kai atrakinate patys, kaip jau darė eiga.
- **Sąžiningas rezultatas:** išsaugojusi programa pasižiūri dar kartą ir pasako, kiek Steam praleido, atmetė ar atėmė.
