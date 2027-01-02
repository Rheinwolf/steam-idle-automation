# Pradžia

## Pirmasis paleidimas 4 žingsniais

1. **Paleiskite Steam** ir prisijunkite.
2. **Paleiskite Steam Idle Automation.** Jūsų paskyra randama savaime (`loginusers.vdf`), o biblioteka įkeliama iš vietinio Steam podėlio – API rakto nereikia.
3. **Bandymas:** spustelėkite **Bandyti (2 min.)**. Steam draugų sąraše dabar turėtumėte matyti, kad žaidžiate Spacewar (AppID 480, nemokamas Valve bandomasis žaidimas). Jei taip, viskas veikia.
4. **Paleidimas:** pasirinkite ⏱ **Žaidimo laikas** arba 🏆 **Pasiekimai** ir spustelėkite **▶ Paleisti**.

Langą galite uždaryti bet kada. Veikiantys žaidimai tvarkingai sustoja, o kitą kartą paleidus tęsiama nuo tos pačios vietos.

## Sąrankos asistentas: žingsnis po žingsnio per svarbiausius nustatymus (2.9.1)

- **Paleidus pirmą kartą** jis užduoda po vieną klausimą, devyniais trumpais žingsniais: kalba, Steam paskyra, žaidimo laikas, išvaizda, telefonas, DI, paveikslėliai ir ką daro lango uždarymas. Geri pasiūlymai jau parinkti arba pažymėti „rekomenduojama“.
- **Nieko neprivaloma:** „Praleisti“ jį uždaro bet kada, o viską vėliau galima pakeisti nustatymuose. Kas programą jau naudoja, tas netrukdomas. Jį bet kada vėl rasite nustatymuose, skiltyje „Bendra“.

## Kortelės

| Kortelė | Kas ten yra |
|---|---|
| 📊 Apžvalga | žaidimo laiko ir pasiekimų sąrašai, pažanga, likęs laikas, paleidimas ir sustabdymas |
| 🎁 Nemokami paketai | nemokamų paketų paieška ir ėmimas, norų sąrašas, raktai |
| ⚙ Nustatymai | viskas, ką galima keisti, ir įrankiai (išsaugojimai, vieta diske, kolekcijos …) |
| 📜 Žurnalas | ką programa dabar daro, žurnalo failas, žurnalo ribos |

## Su API raktu ar be jo?

| | be rakto (vietoje) | su raktu *(rekomenduojama)* |
|---|---|---|
| Diegyklė | nėra | nemokamas raktas, 1 minutė |
| Privatus profilis | veikia | *Game details* turi būti viešas |
| Žaidimo laikas | sinchronizuotas šiame kompiuteryje | tikslus debesies žaidimo laikas iš visų kompiuterių |
| Pasiekimų skaičiai | tik žaidimai, kuriuos Steam turi podėlyje | kiekvienas žaidimas, iškart |
| Idlinimas / atrakinimas | vienodai | vienodai |

**Kaip gauti raktą:** atidarykite <https://steamcommunity.com/dev/apikey>, prisijunkite, domenu įrašykite `localhost`, pažymėkite langelį, spustelėkite **Register**. 32 ženklų raktą nukopijuokite į *Nustatymai → API raktas* ir spustelėkite **Išsaugoti**. 17 skaitmenų SteamID64 užpildomas savaime.

> 🔐 Su raktu elkitės kaip su slaptažodžiu: niekada nerodykite jo pokalbyje ar ekrano kopijoje.

## Geri pirmieji nustatymai

- **Tikslinis žaidimo laikas:** kiek valandų turi pasiekti kiekvienas žaidimas (pvz., 26). Jau daugiau turintys žaidimai praleidžiami.
- **Žaidimai vienu metu:** iki 30 (Steam vienai paskyrai leidžia 32; programa 2 palieka jums).
- **Išimčių sąrašas:** žaidimus su apsauga nuo sukčiavimo palikite jame.

Kiekvieno lauko smulkmenos: [nustatymų žinynas](lt-Settings-Reference).

## Gyvas mazgas apžvalgoje (4.0.0)

- **Vienas žvilgsnis parodo, kas veikia:** kiekvienas veikiantis žaidimas yra šviesos taškas, keliaujantis plieninėmis vielomis, oranžinis dėl valandų, mėlynas dėl pasiekimų. Žalias taškas kelyje, kol pridedami nemokami paketai. Kol kas nors veikia, erdvėje siūbuoja ir pats mazgas; kai niekas neveikia, jis stovi kaip šaltas plienas ir nenaudoja jokios skaičiavimo galios.
- **Naujienos kaip šviesa:** kiekvienas naujas pasiekimas kartą per visą mazgą paleidžia mėlyną šviesos žiedą, kiekvienas naujas nemokamas paketas – žalią.
- **Renkatės jūs:** nustatymuose, skiltyje „Dizainas“, mazgas gali judėti, stovėti arba būti išjungtas. Mažame lange jis persikelia į plytelę „Dabar veikia“, todėl sąrašas nepraranda nė vienos eilutės.

## Naujasis langas veikia sklandžiai (2.0.7)

- **Dizainai ir puslapiai:** naujas dizainas nebesustabdo lango. Ką matote, pasikeičia iškart, visa kita – paskui. Puslapiai ir meniu atsidaro be lėtos animacijos, o didelės nustatymų grupės susidėlioja po truputį.
- **Bėganti šviesa:** lėta kometa dabar slysta tolygiai, o ne juda trūkčiodama.
- **Sąrašai:** visi veikiantys žaidimai žali. Spustelėjus tuščią vietą, žymėjimas panaikinamas, o sąrašui trumpėjant ar ilgėjant jis lieka prie savo žaidimo. Enter atidaro pažymėtą žaidimą, žaidimo meniu pasako, kai trūksta licencijos, o AppID kopijavimas patvirtinamas.
